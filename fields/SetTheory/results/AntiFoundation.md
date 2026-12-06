# Anti Foundation

Area `PaperLib.SetTheory.AntiFoundation` of DeepMind's PaperLib: 13 modules, 629 public theorems, 251 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClassModels` | 22 | Definable Class Models, Rieger's Theorem, and $\omega$-Standardness |
| `ClassicalAxioms` | 80 | Classical Anti-Foundation Axioms, Root Extensions, and Maximum Bisimulation |
| `Combinators` | 89 | Internal Relations, Bijections, Class Relativization, and Uniform Definability Combinators |
| `GraphExternalization` | 38 | Graph Externalization, Class-Model Absoluteness, and Transitive Rieger Classes |
| `GraphPictures` | 55 | Canonical Pictures, Exact Pictures, Graph Extensionality, and Well-Founded Copies |
| `Graphs` | 85 | Accessible Pointed Graphs, Descendant Subgraphs, and Graph Isomorphisms |
| `Ordinals/Omega` | 35 | Least Inductive Set $\omega^V$, Internal $\omega$-Induction, and $\omega$-Recursion |
| `Ordinals/Recursion` | 23 | Internal von Neumann Ordinals, Transfinite Induction, and Transfinite Recursion |
| `Ordinals/TransitiveClosure` | 15 | Internal Transitive Closure in $\mathrm{ZFC}^-$ Models |
| `Ordinals/WellFounded` | 46 | Cumulative Hierarchy, Well-Founded Kernel $\mathbf{WF}(\emptyset)$, and Scott's Trick |
| `Ordinals/WellOrdering` | 17 | Zermelo's Well-Ordering Theorem and Ordinal Collapse |
| `TreeUnfolding` | 26 | Tree Unfoldings, Tree Equivalence, and Scott's Anti-Foundation Axiom |
| `ZFCMinus` | 98 | First-Order $\mathrm{ZFC}^-$ Theory, Definability Combinators, and Internal Set Operations |

### Definable Class Models, Rieger's Theorem, and $\omega$-Standardness

`PaperLib.SetTheory.AntiFoundation.ClassModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/ClassModels.lean) · 22 public theorems · 13 definitions · 1,021 lines

This module develops Rieger's class-model theorem (1957) and $\omega$-standardness of full definable class models inside any model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Definable class structures and Rieger's theorem**: `classDom`, `IsRiegerClass`, `classChildren`, `realizeClassSet`, `IsRiegerClass.nonempty`, and `IsRiegerClass.model_zfcMinusTheory`.
2. **Internal set operations and $\omega$-standardness of Rieger class models**: `emptySet_classModel`, `pairSet_classModel`, `singletonSet_classModel`, `succSet_classModel`, `unionSet_classModel`, `riegerOmegaEquiv`, `riegerOmegaEquiv_zero`, `riegerOmegaEquiv_succ`, and `riegerOmegaEquiv_mem_iff`.

**Main declarations**

- `FirstOrder.Language.classDom`, `IsRiegerClass`, `classChildren`, `realizeClassSet`, `IsRiegerClass.nonempty`, `IsRiegerClass.model_zfcMinusTheory`.
- `FirstOrder.Language.emptySet_classModel`, `pairSet_classModel`, `singletonSet_classModel`, `succSet_classModel`, `unionSet_classModel`.
- `FirstOrder.Language.riegerOmegaEquiv`, `riegerOmegaEquiv_zero`, `riegerOmegaEquiv_succ`, `riegerOmegaEquiv_mem_iff`.

**Literature-linked results**

- *theorem, exact match* — Rieger class-model predicate (extensionality, set-likeness, subset realization), ambient-class transfer operators, and internal omega equivalence. (5 declarations; Rieger 1957; Aczel 1988)
- *theorem, exact match* — Class model satisfaction of ZFC- (Pairing, Union, Powerset, Infinity, Choice, Separation, Replacement) and isomorphism properties of internal omega. (4 declarations; Rieger 1957; Aczel 1988)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Rieger 1957](https://doi.org/10.21136/cmj.1957.100254), *A contribution to Gödel's axiomatic set theory, I*


### Classical Anti-Foundation Axioms, Root Extensions, and Maximum Bisimulation

`PaperLib.SetTheory.AntiFoundation.ClassicalAxioms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/ClassicalAxioms.lean) · 80 public theorems · 37 definitions · 1,466 lines

This module develops semantic and internal graph relations, regularity, bisimulations, parameterized anti-foundation axioms $\mathrm{AFA}^\sim$, syntactic sentence/formula combinators for formula-defined graph relations, and the anti-foundation axioms of Boffa, Forti–Honsell, and Aczel inside any model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Semantic graph relations and parameterized $\mathrm{AFA}^\sim$**: `IsGraphRel`, `IsRegularGraphRel`, `IsGraphSimExt`, `IsQuasiSimExt`, `IsAFASim₁`, `IsAFASim₂`, `IsAFASim`, `isNormalAFA_of_isAFASim`, and `IsBisimGraphRel`.
2. **Internal set-level relations on sets of APGs**: `IsRegularRelOn`, `IsBisimRelOn`, `IsRelSimExtOn`, and their universe-free `BoundedFormula` and `UniformFODef` combinators.
3. **Syntactic combinators for formula-defined graph relations**: `semGraphRel`, `BoundedFormula.isGraphSimExtB`, `BoundedFormula.isQuasiSimExtB`, `isGraphRelSentence`, `isRegularGraphRelSentence`, `isBisimGraphRelSentence`, `afaSim1Sentence`, `afaSim2Sentence`, and `afaSimSentence`.
4. **Classical anti-foundation axioms and canonical bisimulations**: `BA1`, `FAFA`, root extensions `rootExt` ($G^*$) and `starIso` ($\cong^*$), and the maximum bisimulation `maxBisim` ($\equiv_{\mathrm{M}}$) and `AFA`.

**Main declarations**

- `FirstOrder.Language.IsGraphRel`, `IsRegularGraphRel`, `IsGraphSimExt`, `IsQuasiSimExt`, `IsAFASim₁`, `IsAFASim₂`, `IsAFASim`, `IsBisimGraphRel`.
- `FirstOrder.Language.IsRegularRelOn`, `IsBisimRelOn`, `IsRelSimExtOn`.
- `FirstOrder.Language.semGraphRel`, `isGraphRelSentence`, `isRegularGraphRelSentence`, `isBisimGraphRelSentence`, `afaSim1Sentence`, `afaSim2Sentence`, `afaSimSentence`.
- `FirstOrder.Language.BA1`, `ba1Sentence`, `FAFA`, `fafaSentence`.
- `FirstOrder.Language.rootExt`, `starIso`, `maxBisim`, `AFA`, `afaSentence`.

**Literature-linked results**

- *theorem, exact match* — Regular graph equivalence relations, sim-extensional APGs, bisimulation relations, and parameterized anti-foundation axioms AFA~_1, AFA~_2, and AFA~. (7 declarations; Forti & Honsell 1983; Aczel 1988)
- *theorem, exact match* — Aczel's Anti-Foundation Axiom (every APG has a unique decoration) and the maximal bisimulation relation on APGs. (3 declarations; Aczel 1988)
- *theorem, exact match* — Boffa's axiom BA1, Finsler's anti-foundation axiom FAFA, root extensionalization, and star-isomorphism. (6 declarations; Forti & Honsell 1983; Aczel 1988; Barwise & Moss 1996)
- *theorem, exact match* — Normality derived from parameterized AFA~ and FAFA, and regularity/bisimulation closure of maximal bisimulation. (4 declarations; Aczel 1988; Forti & Honsell 1983)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Barwise & Moss 1996](https://zbmath.org/0865.03002), *Vicious Circles: On the Mathematics of Non-Wellfounded Phenomena*; [Forti & Honsell 1983](https://openalex.org/W1814429312), *Set theory with free construction principles*


### Internal Relations, Bijections, Class Relativization, and Uniform Definability Combinators

`PaperLib.SetTheory.AntiFoundation.Combinators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Combinators.lean) · 89 public theorems · 27 definitions · 1,086 lines

Extends `PaperLib.SetTheory.AntiFoundation.ZFCMinus` with:

1. **Internal relations, bijections, and foundation-free fresh elements**: `isMapInto_ext`, `IsReflOnRel`, `IsSymmOnRel`, `IsTransOnRel`, `IsEquivOnRel`, `IsInjOn`, `IsSurjOnto`, `IsBijInto`, Separation-built inverse `invFn` (`exists_inv_isBijInto`), and Russell's foundation-free `freshElem` (`freshElem_not_setMem`).
2. **Syntactic `BoundedFormula` combinators**: `letExistsB`, `substFormula1`, `letCoordB`, `isInterSetB`, `isSdiffSetB`, `isFreshElemB`, `isCartProdB`, `isRelOnB`, `isReflOnRelB`, `isSymmOnRelB`, `isTransOnRelB`, `isEquivOnRelB`, `isInjOnB`, `isSurjOntoB`, `isBijIntoB`.
3. **Syntactic class relativization**: `BoundedFormula.relativizeSet`, `Formula.relativizeSentence`, `classSetStructure`, `BoundedFormula.realize_relativizeSet`, and `Formula.realize_relativizeSentence_iff`.
4. **Extended `UniformFODef` combinators**: `relabel`, `of_eq`, `of_mem`, `or`, `iff`, `bdEx`, `bdAll`, `eq_emptySet`–`eq_cartProd`, `isFn`–`isBijInto`, `isSubset`, `mem_kuratowskiPair`, `letUnique₁`, and `relativize`.
5. **Concrete witnesses on `ZFSet`**: positive and negative checks on `ZFSet.model_zfcMinusTheory`.

**Main declarations**

- `FirstOrder.Language.isFn_iff`, `isMapInto_iff`, `isRelOn_iff`, `fnApp_eq_empty_of_not_exists`, `isMapInto_ext`, `IsEquivOnRel`, `IsBijInto`, `invFn`, `exists_inv_isBijInto`, `freshElem`, `freshElem_not_setMem`.
- `FirstOrder.Language.BoundedFormula.isFreshElemB`, `isCartProdB`, `isRelOnB`, `isEquivOnRelB`, `isBijIntoB`, `letExistsB`, `substFormula1`, `letCoordB`.
- `FirstOrder.Language.BoundedFormula.relativizeSet`, `Formula.relativizeSentence`, `classSetStructure`, `BoundedFormula.realize_relativizeSet`, `Formula.realize_relativizeSentence_iff`.
- `FirstOrder.Language.UniformFODef.relabel`, `of_eq`, `of_mem`, `or`, `iff`, `bdEx`, `bdAll`, `eq_freshElem`, `eq_cartProd`, `isEquivOnRel`, `isBijInto`, `letUnique₁`, `relativize`.

**Literature-linked results**

- *theorem, exact match* — Internal equivalence relations, bijections, inverse functions, fresh element witnessing non-universality, and class relativization. (10 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Off-domain default property of internal fnApp, inverse bijection theorem, freshness lemma, and relativization satisfaction equivalence. (4 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Graph Externalization, Class-Model Absoluteness, and Transitive Rieger Classes

`PaperLib.SetTheory.AntiFoundation.GraphExternalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/GraphExternalization.lean) · 38 public theorems · 14 definitions · 1,343 lines

Flags: 1 formalization caveat

Develops Rieger's (1957) and Aczel's (1988) graph externalization `extGraph` from a Rieger class model `M := classDom V dom` into `(V : Type u) [Language.set.Structure V]` modeling `zfcMinusTheory`:

1. **Sentence relativization bridge**: `isRiegerClass_models_sentence`.
2. **Graph externalization**: `extGraph`, vertex/edge/child/parent transfer, `extGraph_inj`, and first-order definability `foDefOn_extGraph`.
3. **Absoluteness**: `reachableInGraph_extGraph_iff`, `isAPG_extGraph_iff`, `extGraph_descSubgraph`, `isGraphIso_extGraph_iff`, `approxRel_extGraph_iff`, `isGraphExt_extGraph_iff`, `isGraphIsoExt_extGraph_iff`, `starIso_extGraph_iff`, `extDescRel`, `intDescRel`, and `maxBisim_extGraph_iff`.
4. **Transitive Rieger classes and `ZFSet` witnesses**: `IsTransitiveRiegerClass`, `extGraph_eq_val_of_isTransitiveRiegerClass`, `isTransitiveRiegerClass_wfDomFormula`, and `zfset_graphExternalization_witnesses`.

**Public declarations** (extracted from source; the module docstring lists none)

`isRiegerClass_models_sentence`, `extGraph`, `not_isDirectedGraph_emptySet`, `extGraph_of_not_isDirectedGraph`, `isDirectedGraph_extGraph_iff`, `graphVert_extGraph`, `graphPoint_extGraph`, `setMem_graphVert_extGraph_iff`, `val_setMem_graphVert_extGraph_iff`, `setMem_graphEdge_extGraph_iff`, `kuratowskiPair_mem_graphEdge_extGraph_iff`, `graphChildren_extGraph`, `hasParent_extGraph_iff`, `hasParentlessPoint_extGraph_iff`, `extGraph_inj`, `foDefOn_extGraph`, `reachableInGraph_extGraph_iff`, `isAPG_extGraph_iff`, `extGraph_descSubgraph`, `isGraphIso_extGraph_iff`, `approxRel_extGraph_iff`, `isGraphExt_extGraph_iff`, `isGraphIsoExt_extGraph_iff`, `starIso_extGraph_iff`, `extDescRel`, `extDescRel_isRelOn`, `kuratowskiPair_mem_extDescRel_iff`, `intDescRel`, `intDescRel_isRelOn`, `kuratowskiPair_mem_intDescRel_iff`, `isRegularRelOn_extDescRel_iff`, `isBisimRelOn_extDescRel_iff`, `isRelSimExtOn_extDescRel_iff`, `maxBisim_extGraph_iff`, `IsTransitiveRiegerClass`, `isTransitiveRiegerClass_iff`, `IsTransitiveRiegerClass.isRiegerClass`, `IsTransitiveRiegerClass.mem_dom`, `IsTransitiveRiegerClass.mem_iff`, `extGraph_eq_val_of_isTransitiveRiegerClass` …

**Literature-linked results**

- *theorem, exact match* — Sentence preservation into Rieger class models and transitive Rieger class verification for the well-founded class WF. (2 declarations; Rieger 1957; Kunen 1980)
- *theorem, exact match* — Externalization map ext_M(x) lifting internal directed pointed graphs in M to ambient graphs in V, descendant relation translations, and transitive Rieger classes. (4 declarations; Aczel 1988; Rieger 1957)
- *theorem, exact match* — Reflection and preservation of APG status, graph isomorphism, bisimulation approximation, extensionality, and maximal bisimulation under extGraph. (8 declarations; Aczel 1988)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Rieger 1957](https://doi.org/10.21136/cmj.1957.100254), *A contribution to Gödel's axiomatic set theory, I*


### Canonical Pictures, Exact Pictures, Graph Extensionality, and Well-Founded Copies

`PaperLib.SetTheory.AntiFoundation.GraphPictures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/GraphPictures.lean) · 55 public theorems · 20 definitions · 1,219 lines

This module develops graph isomorphism formulas, pushforwards along internal bijections, well-founded copies of arbitrary APGs, canonical set pictures $G_X$, exact pictures, extensionality, the child-subgraph relation $\approx$, $\cong$-extensionality, and normality inside any model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Syntactic graph isomorphism formulas**: `BoundedFormula.isGraphIsoFunB`, `BoundedFormula.isGraphIsoB`, `UniformFODef.isGraphIsoFun`, `UniformFODef.isGraphIso`.
2. **Pushforward graphs and well-founded copies**: `mapGraph`, `isGraphIsoFun_mapGraph`, `isAPG_mapGraph`, `isGraphIso_mapGraph`, and `exists_wf_iso_apg`.
3. **Canonical pictures and exact pictures**: `canonicalPic` ($G_X$), `graphChildren_canonicalPic`, `isAPG_canonicalPic`, `descSubgraph_canonicalPic`, `isGraphExt_canonicalPic`, `IsExactPicOf`, `IsExactPic`, `isExactPic_isGraphExt`.
4. **Extensionality, $\approx$, and normality**: `IsGraphExt`, `approxRel` ($\approx$), `approxRel_refl`, `approxRel_symm`, `approxRel_trans`, `isGraphExt_iff_approxExt`, `IsGraphIsoExt`, `IsNormalAFA`, `isNormalAFA_iff_canonicalPic_inj`.
5. **Universe-free formulas and `ZFSet` witnesses**: `eqCanonicalPicB`, `isExactPicOfB`, `isExactPicB`, `approxRelB`, `isGraphExtB`, `isGraphIsoExtB`, `isNormalAFASentence`, and `zfset_graphPictures_witnesses`.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.isGraphIsoFunB`, `isGraphIsoB`, `eqCanonicalPicB`, `isExactPicOfB`, `isExactPicB`, `approxRelB`, `isGraphExtB`, `isGraphIsoExtB`.
- `FirstOrder.Language.mapGraph`, `exists_wf_iso_apg`.
- `FirstOrder.Language.canonicalPic`, `isAPG_canonicalPic`, `descSubgraph_canonicalPic`, `IsExactPicOf`, `IsExactPic`, `isExactPic_isGraphExt`.
- `FirstOrder.Language.IsGraphExt`, `approxRel`, `isGraphExt_iff_approxExt`, `IsGraphIsoExt`, `IsNormalAFA`, `isNormalAFA_iff_canonicalPic_inj`, `isNormalAFASentence`.

**Literature-linked results**

- *theorem, exact match* — Aczel's canonical set picture, exact pictures, graph extensionality, bisimulation approximation relation, and Normal AFA. (9 declarations; Aczel 1988; Barwise & Moss 1996)
- *theorem, exact match* — Well-founded graph representation theorem, exactness/extensionality of canonicalPic, Mostowski-style equivalence, and injectivity characterization of Normal AFA. (6 declarations; Aczel 1988; McLarty 1993)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Barwise & Moss 1996](https://zbmath.org/0865.03002), *Vicious Circles: On the Mathematics of Non-Wellfounded Phenomena*; [McLarty 1993](https://doi.org/10.1007/bf01049179), *Anti-foundation and self-reference*


### Accessible Pointed Graphs, Descendant Subgraphs, and Graph Isomorphisms

`PaperLib.SetTheory.AntiFoundation.Graphs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Graphs.lean) · 85 public theorems · 34 definitions · 1,438 lines

Flags: 3 formalization caveats

This module develops internal accessible pointed directed graphs (APGs) inside any first-order model `(V : Type u) [Language.set.Structure V]` of `FirstOrder.Language.zfcMinusTheory` (valid without the Axiom of Foundation and in arbitrary, possibly $\omega$-nonstandard models):

1. **Directed pointed graphs, children, and internal paths**: `mkGraph`, `IsDirectedGraph`, `graphVert`, `graphEdge`, `graphPoint`, `graphChildren`, `HasParent`, `HasParentlessPoint`, `IsGraphPath`, `ReachableInGraph`.
2. **Universe-free syntactic graph formulas**: `BoundedFormula` builders (`memOmegaSetB`, `isTransitiveSetB1`, `eqTrclB`, `eqGraphVertB`, `eqGraphEdgeB`, `eqGraphPointB`, `isDirectedGraphB`, `eqGraphChildrenB`, `hasParentB`, `isGraphPathB`, `reachableInGraphB`, `isAPGB`, `eqDescSubgraphB`).
3. **APGs and descendant subgraphs**: `IsAPG`, `descSubgraph` ($G[a]$), `isAPG_descSubgraph`, `descSubgraph_point`, `descSubgraph_descSubgraph`, `descSubgraph_inj`, and `descSubgraphSet` ($G[G]$).
4. **Graph isomorphisms**: `IsGraphIsoFun`, `IsGraphIso` ($G \cong G'$), `isGraphIso_refl`, `isGraphIso_symm`, `isGraphIso_trans`, and `isGraphIso_descSubgraph`.
5. **Concrete `ZFSet` witnesses**: positive and negative sanity checks on `ZFSet.model_zfcMinusTheory`.

**Main declarations**

- `FirstOrder.Language.mkGraph`, `IsDirectedGraph`, `graphVert`, `graphEdge`, `graphPoint`, `graphChildren`, `HasParent`, `HasParentlessPoint`, `IsGraphPath`, `ReachableInGraph`, `IsAPG`.
- `FirstOrder.Language.descSubgraph`, `isAPG_descSubgraph`, `descSubgraph_point`, `descSubgraph_descSubgraph`, `descSubgraph_inj`, `descSubgraphSet`.
- `FirstOrder.Language.IsGraphIsoFun`, `IsGraphIso`, `isGraphIso_refl`, `isGraphIso_symm`, `isGraphIso_trans`, `isGraphIso_descSubgraph`.
- `FirstOrder.Language.BoundedFormula.isAPGB`, `eqDescSubgraphB`.

**Literature-linked results**

- *theorem, exact match* — Internal pointed graphs, reachability, Aczel's accessible pointed graphs (APGs), descendant subgraphs G[a], and graph isomorphisms. (12 declarations; Aczel 1988)
- *theorem, exact match* — Totalized triple projection defaults, APG closure and functoriality of descendant subgraphs, and isomorphism preservation. (7 declarations; Aczel 1988)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Barwise & Moss 1996](https://zbmath.org/0865.03002), *Vicious Circles: On the Mathematics of Non-Wellfounded Phenomena*


### Least Inductive Set $\omega^V$, Internal $\omega$-Induction, and $\omega$-Recursion

`PaperLib.SetTheory.AntiFoundation.Ordinals.Omega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Ordinals/Omega.lean) · 35 public theorems · 5 definitions · 969 lines

This module develops the internal natural numbers $\omega^V$, internal $\omega$-induction, internal $\omega$-recursion, and internal dependent choice inside an arbitrary first-order model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory` (valid in arbitrary, possibly $\omega$-nonstandard models):

1. **Transitive and inductive sets**: `IsTransitiveSet`, `IsInductiveSet`, `UniformFODef` definability, and basic closure properties.
2. **Least inductive set $\omega^V$ and internal $\omega$-induction**: `omegaSet`, `omegaSet_induction`, `UniformFODef.eq_omegaSet`, `UniformFODef.mem_omegaSet`, `omegaSet_zero_or_succ`, `isTransitiveSet_omegaSet`, `mem_omegaSet_isTransitiveSet`, `mem_omegaSet_notMem_self`, `mem_omegaSet_trichotomy`, `exists_min_omegaSet`, and `natEmbed`.
3. **Internal $\omega$-recursion and dependent choice**: `IsOmegaApprox`, `exists_omegaSeq_of_formula` (via finite $n$-step approximations and Replacement), `exists_omegaSeq_of_map`, and `exists_omega_chain_of_total`.

**Main declarations**

- `FirstOrder.Language.FODefOn.letUnique₁`, `FirstOrder.Language.FODefOn.snoc₃`.
- `FirstOrder.Language.IsTransitiveSet`, `IsInductiveSet`, `omegaSet`, `omegaSet_induction`, `UniformFODef.eq_omegaSet`, `UniformFODef.mem_omegaSet`, `omegaSet_zero_or_succ`, `isTransitiveSet_omegaSet`, `mem_omegaSet_isTransitiveSet`, `mem_omegaSet_notMem_self`, `mem_omegaSet_trichotomy`, `exists_min_omegaSet`, `natEmbed`.
- `FirstOrder.Language.IsOmegaApprox`, `exists_omegaSeq_of_formula`, `exists_omegaSeq_of_map`, `exists_omega_chain_of_total`.

**Literature-linked results**

- *theorem, exact match* — Internal transitive sets, inductive sets, minimal inductive set omega, external nat embedding, and finite omega-approximations. (5 declarations; Kunen 1980; Enderton 1977)
- *theorem, exact match* — Inductiveness, Peano induction, trichotomy, well-ordering on omega, and the first-order omega-recursion theorem. (7 declarations; Kunen 1980; Enderton 1977)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Enderton 1977, *Elements of set theory*


### Internal von Neumann Ordinals, Transfinite Induction, and Transfinite Recursion

`PaperLib.SetTheory.AntiFoundation.Ordinals.Recursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Ordinals/Recursion.lean) · 23 public theorems · 6 definitions · 833 lines

Flags: 2 formalization caveats

This module develops internal von Neumann ordinals and internal transfinite induction and recursion inside any first-order model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory` (without assuming the Axiom of Foundation):

1. **Internal von Neumann ordinals**: `IsOrdinal` (transitivity, strict linear ordering by `∈ₛ`, and minimal elements for nonempty internal subsets), `UniformFODef.isOrdinal`, `isOrdinal_emptySet`, `isOrdinal_omegaSet`, `IsOrdinal.notMem_self`, `IsOrdinal.mem_isOrdinal`, `isOrdinal_succSet`, `ordinal_trichotomy`, `isOrdinal_sUnionSet`, `exists_min_ordinal_of_FODef`, `exists_unique_min_ordinal_of_FODef`, and `ordinal_induction`.
2. **Function restrictions and domain predicate**: `IsFnOn`, `UniformFODef.isFnOn`, `restrictFn`, and `UniformFODef.eq_restrictFn`.
3. **Internal transfinite recursion**: `IsOrdRecApprox`, `exists_unique_ordRecApprox`, `ordRecApprox`, `ordRec`, `ordRec_spec`, `ordRec_eq_iff`, and `UniformFODef.isOrdinal_and_eq_ordRec`.

**Main declarations**

- `FirstOrder.Language.IsOrdinal`, `isOrdinal_iff`, `UniformFODef.isOrdinal`.
- `FirstOrder.Language.isOrdinal_emptySet`, `isOrdinal_omegaSet`, `IsOrdinal.notMem_self`, `IsOrdinal.mem_isOrdinal`, `isOrdinal_succSet`, `ordinal_trichotomy`, `isOrdinal_sUnionSet`, `exists_min_ordinal_of_FODef`, `exists_unique_min_ordinal_of_FODef`, `ordinal_induction`.
- `FirstOrder.Language.IsFnOn`, `restrictFn`, `IsOrdRecApprox`, `exists_unique_ordRecApprox`, `ordRecApprox`, `ordRec`, `ordRec_spec`, `ordRec_eq_iff`, `UniformFODef.isOrdinal_and_eq_ordRec`.

**Literature-linked results**

- *theorem, exact match* — Von Neumann ordinals, internal function restriction, and transfinite recursion approximations/values. (6 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Ordinal trichotomy, least-ordinal principle, transfinite induction, and existence-uniqueness for internal transfinite recursion. (5 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Internal Transitive Closure in $\mathrm{ZFC}^-$ Models

`PaperLib.SetTheory.AntiFoundation.Ordinals.TransitiveClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Ordinals/TransitiveClosure.lean) · 15 public theorems · 2 definitions · 309 lines

This module constructs internal transitive closures $\mathrm{trcl}(x)$ in any first-order model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory` via internal $\omega$-recursion (valid even in $\omega$-nonstandard models):

- `trclSeq`, `trclSeq_spec`, `trclSeq_isFn`, `fnApp_trclSeq_zero`, `fnApp_trclSeq_succ`: the iterated-union $\omega$-sequence $h_x(\emptyset^V) = x$, $h_x(S^V(n)) = \bigcup^V h_x(n)$.
- `trcl`, `mem_trcl_iff`, `subset_trcl`, `isTransitiveSet_trcl`, `trcl_min_of_isTransitiveSet`, `trcl_eq_self_of_isTransitiveSet`, `trcl_trcl`, `trcl_emptySet`.
- `UniformFODef.eq_trcl`, `mem_trcl_iff_mem_or`, `trcl_eq_union`, and `trcl_singletonSet`.

**Main declarations**

- `FirstOrder.Language.trclSeq`, `FirstOrder.Language.trcl`, `FirstOrder.Language.UniformFODef.eq_trcl`.
- `FirstOrder.Language.subset_trcl`, `FirstOrder.Language.isTransitiveSet_trcl`, `FirstOrder.Language.trcl_min_of_isTransitiveSet`, `FirstOrder.Language.mem_trcl_iff_mem_or`, `FirstOrder.Language.trcl_eq_union`, `FirstOrder.Language.trcl_singletonSet`.

**Literature-linked results**

- *theorem, exact match* — Finite-iteration union sequence and transitive closure operator trcl(x) inside V. (2 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Minimality of transitive closure trcl(x) among transitive supersets and characterization trcl(x) = x cup bigcup_{y in x} trcl(y). (3 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Cumulative Hierarchy, Well-Founded Kernel $\mathbf{WF}(\emptyset)$, and Scott's Trick

`PaperLib.SetTheory.AntiFoundation.Ordinals.WellFounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Ordinals/WellFounded.lean) · 46 public theorems · 9 definitions · 1,251 lines

Flags: 1 formalization caveat

This module develops the internal cumulative hierarchy $(V_\alpha)_{\alpha \in \mathrm{Ord}^V}$, the well-founded kernel $\mathbf{WF}(\emptyset)$, minimal ordinal rank, Scott's trick, the inner model $(\mathbf{WF}(\emptyset), \in_V) \models \mathrm{ZFC}$ (including Foundation), and concrete `ZFSet` sanity checks inside any first-order model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Cumulative hierarchy `wfStage`**: `wfStage`, `mem_wfStage_iff`, `wfStage_zero`, `wfStage_succ`, `mem_wfStage_succ_iff`, `wfStage_limit`, `isTransitiveSet_wfStage`, `wfStage_mono_of_mem`, `wfStage_mem_of_mem`, `ordinal_subset_wfStage`, `ordinal_mem_wfStage_succ`, and `UniformFODef.isOrdinal_and_eq_wfStage`.
2. **Well-founded kernel `IsWF`, `wfRank`, and Scott's trick**: `IsWF`, `UniformFODef.isWF`, closure properties under internal set operations, `wfRank`, `wfRank_isOrdinal`, `mem_wfStage_iff_wfRank_lt`, `mem_wfStage_succ_iff_wfRank_le`, `wfRank_lt_of_mem`, `wfRank_eq_sUnion_succ`, `UniformFODef.isWF_and_eq_wfRank`, `isWF_of_subset_isWF`, `isWF_foundation`, and `exists_scottMinRankSet_of_FODef`.
3. **Inner model $(\mathbf{WF}(\emptyset), \in_V) \models \mathrm{ZFC}$**: `wfDomFormula`, `wfDom`, `isWF_model_zfcMinusTheory`, `foundationSentence`, and `isWF_model_foundationSentence`.
4. **Concrete `ZFSet` witnesses**: positive and negative checks on `ZFSet.model_zfcMinusTheory`.

**Main declarations**

- `FirstOrder.Language.wfStage`, `mem_wfStage_iff`, `wfStage_zero`, `wfStage_succ`, `wfStage_limit`, `isTransitiveSet_wfStage`, `wfStage_mono_of_mem`, `wfStage_mem_of_mem`, `ordinal_subset_wfStage`, `UniformFODef.isOrdinal_and_eq_wfStage`.
- `FirstOrder.Language.IsWF`, `UniformFODef.isWF`, `wfRank`, `wfRank_isOrdinal`, `mem_wfStage_iff_wfRank_lt`, `mem_wfStage_succ_iff_wfRank_le`, `wfRank_lt_of_mem`, `wfRank_eq_sUnion_succ`, `isWF_foundation`, `exists_scottMinRankSet_of_FODef`.
- `FirstOrder.Language.wfDomFormula`, `wfDom`, `isWF_model_zfcMinusTheory`, `foundationSentence`, `isWF_model_foundationSentence`.

**Literature-linked results**

- *theorem, exact match* — Cumulative hierarchy stages V_alpha, well-founded sets WF = union_alpha V_alpha, rank function, and Axiom of Foundation. (7 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Recursion equations for V_alpha, ordinal rank properties, Scott's trick minimal-rank definable cut, and proof that WF |= ZFC. (9 declarations; Kunen 1980; Jech 2003; Aczel 1988)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*


### Zermelo's Well-Ordering Theorem and Ordinal Collapse

`PaperLib.SetTheory.AntiFoundation.Ordinals.WellOrdering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/Ordinals/WellOrdering.lean) · 17 public theorems · 8 definitions · 1,130 lines

This module formalizes internal strict well-orderings, order isomorphisms, Zermelo's 1908 well-ordering theorem via $c$-chains, ordinal rigidity, and ordinal collapse inside any first-order model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Internal strict well-orderings and order isomorphisms**: `IsStrictWellOrder`, `IsOrderIso`, `epsRel`, `isStrictWellOrder_epsRel`, `isOrderIso_epsRel_iff`, `UniformFODef.isStrictWellOrder`, `UniformFODef.eq_epsRel`, and `UniformFODef.isOrderIso`.
2. **Zermelo's well-ordering theorem**: `predSet`, `UniformFODef.eq_predSet`, `IsCChain`, `zermelo_wellOrdering` (via comparability of $c$-chains along their common initial segment).
3. **Ordinal rigidity and ordinal collapse**: `restrictRel`, `compFn`, `ordinal_rigidity`, `ordinal_collapse`, and `exists_bij_ordinal`.

**Main declarations**

- `FirstOrder.Language.IsStrictWellOrder`, `IsOrderIso`, `epsRel`, `UniformFODef.isStrictWellOrder`, `UniformFODef.isOrderIso`.
- `FirstOrder.Language.zermelo_wellOrdering`.
- `FirstOrder.Language.ordinal_rigidity`, `ordinal_collapse`, `exists_bij_ordinal`.

**Literature-linked results**

- *theorem, exact match* — Internal strict well-orders, order isomorphisms, epsilon-order on ordinals, initial segments, and function composition. (6 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Zermelo's well-ordering theorem, rigidity of ordinals under order isomorphism, Mostowski collapse of well-orders, and bijection to an ordinal. (4 declarations; Kunen 1980; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Sierpiński 1958, *Cardinal and Ordinal Numbers*


### Tree Unfoldings, Tree Equivalence, and Scott's Anti-Foundation Axiom

`PaperLib.SetTheory.AntiFoundation.TreeUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/TreeUnfolding.lean) · 26 public theorems · 17 definitions · 1,472 lines

Develops tree unfoldings $G^t$, tree equivalence $\cong^t$, and Scott's anti-foundation axiom $\mathrm{SAFA}$ inside any model `(V : Type u) [Language.set.Structure V]` of `zfcMinusTheory`:

1. **Rooted paths & tree unfoldings**: `IsRootedGraphPath`, `treeUnfold` ($G^t$), `treeUnfold_def`, `isAPG_treeUnfold`, `hasParentlessPoint_treeUnfold`, and `isGraphIso_descSubgraph_treeUnfold`.
2. **Tree equivalence (`treeIso`, $\cong^t$)**: `isRegularGraphRel_treeIso`, `isBisimGraphRel_treeIso`, and `maxBisim_of_treeIso`.
3. **Syntactic formulas & $\mathrm{SAFA}$**: `BoundedFormula.isRootedGraphPathB`, `BoundedFormula.eqTreeUnfoldB`, `BoundedFormula.treeIsoB`, `UniformFODef.isRootedGraphPath`, `UniformFODef.eq_treeUnfold`, `UniformFODef.treeIso`, `SAFA`, `safaSentence`, `isNormalAFA_of_safa`, and `zfset_treeUnfold_witnesses`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRootedGraphPath`, `isRootedGraphPath_iff`, `isRootedGraphPath_iff_exists_endpoint`, `isRootedGraphPath_kuratowskiPair_iff`, `isRootedGraphPathB`, `realize_isRootedGraphPathB`, `isTreeUnfoldEdgePairB`, `realize_isTreeUnfoldEdgePairB`, `treeUnfold`, `treeUnfold_def`, `graphPoint_treeUnfold`, `setMem_graphVert_treeUnfold_iff`, `kuratowskiPair_mem_graphEdge_treeUnfold_iff`, `isDirectedGraph_treeUnfold`, `isAPG_treeUnfold`, `hasParentlessPoint_treeUnfold`, `isGraphIso_descSubgraph_treeUnfold`, `treeIso`, `treeIso_iff`, `isRegularGraphRel_treeIso`, `isBisimGraphRel_treeIso`, `eqTreeUnfoldB`, `realize_eqTreeUnfoldB`, `treeIsoB`, `realize_treeIsoB`, `UniformFODef.isRootedGraphPath`, `UniformFODef.eq_treeUnfold`, `UniformFODef.treeIso`, `maxBisim_of_treeIso`, `SAFA`, `safa_iff`, `isNormalAFA_of_safa`, `safaSentence`, `realize_safaSentence`, `zfset_treeUnfold_witnesses`

**Literature-linked results**

- *theorem, exact match* — Rooted paths, tree unfolding of APGs, tree-unfolding isomorphism equivalence, and Scott's Anti-Foundation Axiom SAFA. (5 declarations; Forti & Honsell 1983; Aczel 1988; Barwise & Moss 1996)
- *theorem, exact match* — Preservation of APG property under tree unfolding, bisimulation regularity of treeIso, and derivation of Normal AFA from SAFA. (6 declarations; Forti & Honsell 1983; Aczel 1988)

**Sources**: [Aczel 1988](https://openalex.org/W1561011284), *Non-well-founded sets*; [Barwise & Moss 1996](https://zbmath.org/0865.03002), *Vicious Circles: On the Mathematics of Non-Wellfounded Phenomena*; [Forti & Honsell 1983](https://openalex.org/W1814429312), *Set theory with free construction principles*


### First-Order $\mathrm{ZFC}^-$ Theory, Definability Combinators, and Internal Set Operations

`PaperLib.SetTheory.AntiFoundation.ZFCMinus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/AntiFoundation/ZFCMinus.lean) · 98 public theorems · 59 definitions · 1,415 lines

Flags: 1 formalization caveat

This module defines the first-order theory `FirstOrder.Language.zfcMinusTheory` ($\mathrm{ZFC}$ without Foundation) in `FirstOrder.Language.set` ($\mathcal{L}_\in$), proves that `ZFSet.{u}` and every second-order `SetTheory.SatisfiesZFMinus` + `SetTheory.SatisfiesAC` universe model `zfcMinusTheory`, develops bound-variable reindexing and uniform/parameterized first-order definability combinators (`FirstOrder.Language.UniformFODef`, `FirstOrder.Language.FODefOn`), and constructs internal set-forming operations (empty set, unordered pairs, unions, powersets, definable separation, definable replacement, Kuratowski pairs, Cartesian products, and functions) in any model `V ⊨ zfcMinusTheory`.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.reindexBound`, `FirstOrder.Language.BoundedFormula.realize_reindexBound`: bound-variable reindexing on `Language.set.BoundedFormula`.
- `FirstOrder.Language.zfcMinusTheory`, `FirstOrder.Language.mk_model_zfcMinusTheory`: first-order $\mathrm{ZFC}^-$ theory in `Language.set` (Extensionality, Empty Set, Pairing, Union, Powerset, Infinity, first-order Separation, first-order Replacement, and Choice) and its direct model constructor.
- `FirstOrder.Language.UniformFODef`, `FirstOrder.Language.FODefOn`: parameter-free and parameterized first-order definability combinators over `zfcMinusTheory`.
- `FirstOrder.Language.emptySet`, `pairSet`, `singletonSet`, `sUnionSet`, `unionSet`, `interSet`, `sdiffSet`, `succSet`, `powersetSet`, `sepFormulaSet`, `imageFormulaSet`, `kuratowskiPair`, `cartProd`, `IsFn`, `IsMapInto`, `IsRelOn`, `fnApp`: internal set operations inside any `V ⊨ zfcMinusTheory`.
- `FirstOrder.Language.BoundedFormula.bdAllB`, `bdExB`, `plug1`, `plug2`, `plug3`, `isEmptyB`, `isSubsetB`, `isPairSetB`, `isSuccB`, `isSUnionB`, `isUnionB`, `isPowersetB`, `isTripleB`, `isAppliedB`, `isFnB`, `isMapIntoB`: parameterized syntactic formula combinators.
- `ZFSet.model_zfcMinusTheory`: `ZFSet.{u} ⊨ zfcMinusTheory`.

**Literature-linked results**

- *theorem, exact match* — ZFC- axiom schema (without Foundation), internal set-theoretic constructors, totalized function application, and first-order definability wrappers. (9 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Kuratowski ordered-pair injectivity and Mathlib ZFSet instantiation as a first-order model of zfcMinusTheory. (3 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


