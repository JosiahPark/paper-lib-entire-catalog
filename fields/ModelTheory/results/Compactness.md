# Compactness

Area `PaperLib.ModelTheory.Compactness` of DeepMind's PaperLib: 4 modules, 206 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaifmanSaturationInterop/GaifmanHomCompactness` | 61 | Relational Graph Expansion, Gaifman Locality, Homomorphism Compactness, and Saturation Bridges |
| `GraphDBCQHomPreservInterop/ChandraMerlinBridge` | 81 | Binary Relational Realization of Graph Databases and the Chandra–Merlin Containment Bridge |
| `RadoSelectionKonigBeth/RadoMalcevLefschetz` | 36 | Rado's Selection Lemma, Infinite Hall's Theorem, Mal'cev's Local Theorems, and Lefschetz Transfer |
| `RobinsonCraigBethInterp/RobinsonCraigBeth` | 28 | Robinson's Joint Consistency, Craig Interpolation, and Beth Definability |

### Relational Graph Expansion, Gaifman Locality, Homomorphism Compactness, and Saturation Bridges

`PaperLib.ModelTheory.Compactness.GaifmanSaturationInterop.GaifmanHomCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Compactness/GaifmanSaturationInterop/GaifmanHomCompactness.lean) · 61 public theorems · 12 definitions · 1,403 lines

This module develops cross-stack interoperability bridges connecting relational graph expansion (`FirstOrder.Language.graphLanguage`, `FirstOrder.Language.graphExpansion`, `FirstOrder.Language.BoundedFormulaInf.relationalize`) and `L_{ω₁,ω}`-fragments (`FirstOrder.Language.Fragment`, `FirstOrder.Language.Fragment.negationClosure`, `FirstOrder.Language.AElementary`) with Gaifman graphs and metric balls (`PaperLib.FirstOrder.Language.gaifmanGraph`, `PaperLib.FirstOrder.Language.gaifmanBall`), partial homomorphisms and homomorphism compactness (`PaperLib.FirstOrder.Language.PartialHom`), $\lambda$-saturated back-and-forth constructions (`FirstOrder.Language.IsLambdaSaturated.bfStep`), and Karp's infinitary equivalence theorem (`TauCeti.IsTupleBFSystem`, `TauCeti.PotentialIso`, `TauCeti.InfEquivW`, `TauCeti.InfEquivAt`).

**Main definitions**

- `termDepth`, `termHasVar`, `homGraphExpansionEquiv`, `embeddingToGraphExpansion`, `equivToGraphExpansion`, `graphExpansionGaifmanIso`, `relationalizeSet`, `preimageRelationalize`, `homOfCompatiblePartialHom`, `elemEquivTupleSet`.

**Main results**

- **Graph expansion and Gaifman locality**: `graphExpansion_gaifmanGraph_adj_iff`, `gaifmanGraph_le_graphExpansion`, `graphExpansion_gaifmanGraph_eq_of_isRelational`, `graphExpansion_edist_le`, `gaifmanBall_subset_graphExpansion`, `graphExpansion_funMap_edist_le_one`, `graphExpansion_edist_term_realize_le_termDepth`, `term_realize_mem_graphExpansion_gaifmanBall` (in `PaperLib.ModelTheory.InfinitaryGaifmanInterop`).
- **Relationalization and fragment closure**: `relationalize_preserves_fragmentClosure`, `relationalize_preserves_negationClosure`, `relationsIn_subset_of_mem_generated_relationalizeSet`, `functionsIn_eq_empty_of_mem_generated_relationalizeSet`, `aElementary_of_embeddingToGraphExpansion`, `aElementary_preimageRelationalize_of_embedding`, `aElementary_equivToGraphExpansion`.
- **Partial homomorphisms and compactness**: `hom_edist_gaifmanGraph_le`, `partialHom_edist_le`, `partialHom_preserves_gaifmanBall_radius`, `partialHom_restrict_preserves_gaifmanBall_radius`, `hom_preserves_gaifmanBall_radius`, `exists_hom_of_finite_graphExpansion_partialHom`, `exists_hom_extending_partialHom_of_finite`, `exists_hom_of_gaifmanTupleBall_partialHom`.
- **$\lambda$-Saturation and Karp equivalence**: `exists_aut_bfStep_eq`, `lambdaSaturated_bfStep_preserves_infinitary`, `lambdaSaturated_bfStep_preserves_boundedFormulaInf`, `lambdaSaturated_bfSeq_preserves_infinitary`, `isTupleBFSystem_elemEquivTupleSet`, `potentialIso_of_isLambdaSaturated`, `infEquivW_of_isLambdaSaturated`, `infEquivAt_of_isLambdaSaturated`, `nonempty_equiv_of_countable_isLambdaSaturated`.

**Literature-linked results**

- *theorem, close match* — Gaifman graphs and metric balls under relational graph expansion, term-depth ball bounds, contraction of Gaifman distances under homomorphisms, and global homomorphism compactness from local Gaifman-ball partial homomorphisms. (10 declarations; Gaifman 1982)
- *theorem, close match* — Infinitary L_{ω₁,ω} relationalization, λ-saturated back-and-forth systems, potential isomorphism, and Karp's infinitary equivalence theorem. (9 declarations; Karp 1964)

**Sources**: [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Binary Relational Realization of Graph Databases and the Chandra–Merlin Containment Bridge

`PaperLib.ModelTheory.Compactness.GraphDBCQHomPreservInterop.ChandraMerlinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Compactness/GraphDBCQHomPreservInterop/ChandraMerlinBridge.lean) · 81 public theorems · 26 definitions · 1,384 lines

This module bridges edge-labelled directed graph databases (`ModelTheory.GraphDatabase`) with binary relational instances (`PaperLib.RelModelTheory.RelInstance`) and conjunctive queries (`RelModelTheory.CQ`, `RelModelTheory.BCQ`) under standard Lean axioms.

**Main definitions**

- Binary realization: `graphRelSignature`, `undirectedRelSignature`, `graphDatabaseToRelInstance`, `undirectedGraphToRelInstance`, `graphDatabaseEquivBinaryRelInstance`, `graphHomEquivRelInstanceHom`.
- Containment relations and canonical graph DBs: `BCQContained`, `FiniteBCQContained`, `BCQEquiv`, `CQContained`, `bcqCanonicalGraphDB`.
- Chain queries and concrete structures: `chainVertexTerm`, `chainStepAtom`, `chainPathCQ`, `chainPathBCQ`, `triangleBCQ`, `edgeBCQ`, `selfLoopBCQ`, `triangleGraphDB`, `directedPath3GraphDB`.

**Main results**

- `graphDatabase_asBinaryRelSignature_simp`, `graphHomEquivRelInstanceHom_id`, `graphHomEquivRelInstanceHom_comp`, `graphHom_nonempty_iff_relInstanceHom_nonempty`.
- `chandraMerlin_canonicalDB_bcqContainment_iff`, `chandraMerlin_canonicalDB_bcqContainment_ulift_iff`, `chandraMerlin_canonicalDB_finiteBCQContainment_iff`, `chandraMerlin_canonicalDB_bcqEquiv_iff`, `chandraMerlin_canonicalDB_cqContainment_iff`, `bcq_satisfies_graphDB_iff_nonempty_graphHom`, `chandraMerlin_graphDB_bcqContainment_iff`.
- `graphDB_fixedLengthPath_asChainCQ`, `graphDB_pathInLang_singleton_asChainCQ`, `graphDB_fixedLengthPath_asChainBCQ`.

**Literature-linked results**

- *theorem, close match* — Binary relational realization of edge-labelled graph databases and the Chandra–Merlin homomorphism theorem (Chandra and Merlin 1977) characterizing conjunctive query evaluation, equivalence, and finite/unrestricted containment via canonical-database homomorphisms. (15 declarations; Libkin 2004)
- *theorem, close match* — Canonical conjunctive query homomorphisms, coincidence of finite-instance and unrestricted conjunctive query containment, chain path queries on directed graphs, and strict homomorphism-containment witnesses. (6 declarations; Atserias, Dawar & Kolaitis 2006)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Atserias, Dawar & Kolaitis 2006](https://doi.org/10.1145/1131342.1131344), *On preservation under homomorphisms and unions of conjunctive queries*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Rado's Selection Lemma, Infinite Hall's Theorem, Mal'cev's Local Theorems, and Lefschetz Transfer

`PaperLib.ModelTheory.Compactness.RadoSelectionKonigBeth.RadoMalcevLefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Compactness/RadoSelectionKonigBeth/RadoMalcevLefschetz.lean) · 36 public theorems · 4 definitions · 1,432 lines

This module develops four interconnected compactness and transfer principles in combinatorics, group theory, graph theory, and first-order model theory of fields under standard Lean axioms:

1. **Rado's selection lemma**: `radoSelectionLemma_finiteChoice_global`, together with an explicit Tychonoff product-compactness proof (`radoSelectionLemma_finiteChoice_tychonoff`), an ultrafilter compactness proof (`radoSelectionLemma_finiteChoice_ultrafilter`), a `Set.Finite` variant (`radoSelectionLemma_setFinite`), and a sharp counterexample showing that finiteness of the fiber sets cannot be dropped (`radoSelectionLemma_infinite_counterexample`).
2. **Marshall Hall's infinite marriage theorem**: `hallMarriage_infiniteLocallyFinite_rado`, derived directly from `radoSelectionLemma_finiteChoice_global` and finite Hall's theorem, with a `Set.Finite` variant (`hallMarriage_setFinite_rado`) and a sharpness counterexample when one fiber is infinite (`hallMarriage_infinite_counterexample`).
3. **Mal'cev's local theorems**: linear embeddability of groups in fixed degree `n` (`malcevLocalTheorem_groupLinearEmbed` across arbitrary field universes via `Subfield.closure`, `Countable.toSmall`, and `Filter.Product` ultraproducts, with characteristic-`0` and prime-`p` specializations plus a counterexample when the degree `n` is not fixed), left- and bi-orderability (`malcevLocalTheorem_groupOrderable`, `malcevLocalTheorem_groupBiOrderable`), de Bruijn–Erdős graph colorability (`deBruijnErdos_colorable_iff_finset`, `chromaticNumber_eq_iSup_finset`), Cayley graph local colorability (`malcevLocal_cayleyColorable_iff_fg`, `malcevLocal_cayleyColorable_iff_fg_sub`) and Mycielskian chromatic bounds (`chromaticNumber_mycielskian`).
4. **Robinson–Lefschetz transfer principle**: `lefschetzPrinciple_charZeroACF_transfer` as a five-way `List.TFAE` equivalence between truth in `ℂ`, `Theory.ACF 0`, all algebraically closed fields of characteristic `0`, all sufficiently large prime-characteristic theories `Theory.ACF p`, and infinitely many primes `p`, together with Ax–Grothendieck polynomial endomorphism transfer corollaries on `ℂ` and sharpness counterexamples for dropping algebraically closedness or cofiniteness of primes.

**Main definitions**

- `radoCounterexampleFiber`, `radoCounterexampleChoice`, `hallCounterexampleFamily`.
- `existsSqAddOneEqZeroSentence`, `existsTwoMulEqOneSentence`.

**Main results**

- `radoSelectionLemma_finiteChoice_global`, `radoSelectionLemma_finiteChoice_tychonoff`, `radoSelectionLemma_finiteChoice_ultrafilter`, `radoSelectionLemma_setFinite`, `radoSelectionLemma_infinite_counterexample`.
- `hallMarriage_infiniteLocallyFinite_rado`, `hallMarriage_setFinite_rado`, `hallMarriage_infinite_counterexample`.
- `malcevLocalTheorem_groupLinearEmbed`, `malcevLocalTheorem_groupLinearEmbed_sameUniv`, `malcevLocalTheorem_groupLinearEmbed_charZero`, `malcevLocalTheorem_groupLinearEmbed_charP`, `malcevLocalTheorem_groupLinearEmbed_unboundedDegree_counterexample`, `malcevLocalTheorem_groupOrderable`, `malcevLocalTheorem_groupBiOrderable`.
- `deBruijnErdos_colorable_iff_finset`, `chromaticNumber_eq_iSup_finset`, `malcevLocal_cayleyColorable_iff_fg`, `malcevLocal_cayleyColorable_iff_fg_sub`, `chromaticNumber_mycielskian`, `exists_countable_cliqueFree_three_not_colorable`.
- `lefschetzPrinciple_charZeroACF_transfer`, `axGrothendieck_zeroLocus_complex_via_lefschetz`, `axGrothendieck_complex_via_lefschetz`.

**Literature-linked results**

- *theorem, exact match* — Rado's selection lemma for finite-fiber set systems via Tychonoff product compactness and ultrafilters, together with sharpness when fibers are infinite. (5 declarations; Rado 1949)
- *theorem, exact match* — Marshall Hall's infinite marriage theorem for locally finite set families and sharpness counterexample for a single infinite fiber. (3 declarations; Hall 1948)
- *theorem, close match* — Mal'cev's local theorem (Mal'cev 1940) characterizing linear embeddability of groups into GL_n(F) in fixed degree n (and in characteristic 0 or p) via finitely generated subgroups, plus unbounded-degree sharpness. (5 declarations; Wehrfritz 1973)
- *theorem, exact match* — De Bruijn–Erdős k-colorability compactness theorem for infinite graphs and local k-colorability of Cayley graphs. (4 declarations; de Bruijn & Erdős 1951)
- *theorem, exact match* — Mycielski's triangle-free graph construction raising chromatic number by 1 at each step and yielding countable triangle-free graphs of infinite chromatic number. (4 declarations; Mycielski 1955)
- *theorem, close match* — Robinson–Lefschetz transfer principle between ℂ, ACF_0, and ACF_p for large primes p, with application to the Ax–Grothendieck injective-implies-surjective polynomial endomorphism theorem. (3 declarations; Ax 1968)
- *theorem, close match* — Mal'cev's local theorems for left-orderable and bi-orderable groups and the first-order Lefschetz principle for algebraically closed fields. (3 declarations; Hodges 1993)

**Sources**: [Rado 1949](https://doi.org/10.4153/cjm-1949-031-1), *Axiomatic Treatment of Rank in Infinite Sets*; [Hall 1948](https://doi.org/10.1090/s0002-9904-1948-09098-x), *Distinct representatives of subsets*; [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*; [de Bruijn & Erdős 1951](https://doi.org/10.1016/s1385-7258(51)50053-7), *A Colour Problem for Infinite Graphs and a Problem in the Theory of Relations*; [Mycielski 1955](https://doi.org/10.4064/cm-3-2-161-162), *Sur le coloriage des graphes*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Robinson's Joint Consistency, Craig Interpolation, and Beth Definability

`PaperLib.ModelTheory.Compactness.RobinsonCraigBethInterp.RobinsonCraigBeth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Compactness/RobinsonCraigBethInterp/RobinsonCraigBeth.lean) · 28 public theorems · 16 definitions · 1,395 lines

This module formalizes elementary amalgamation via alternating elementary chains, Robinson's joint consistency theorem, Craig's first-order interpolation theorem, Beth's definability theorem, and Padoa's automorphism non-definability criterion in arbitrary single-sorted first-order languages without countability hypotheses, under standard Lean axioms.

**Main definitions**

- `ImplicitlyDefinesRel`, `ExplicitlyDefinesRel`.

**Main results**

- Elementary amalgamation: `exists_elementaryEmbedding_of_elementarilyEquivalent`, `exists_elementaryAmalgamation_step`, `exists_jointExpansion_of_elementarilyEquivalent`.
- Robinson joint consistency: `robinsonJointConsistency_compactness_thm`, `robinsonJointConsistency_of_subset`, `robinsonJointConsistency_noSeparator`, `robinsonJointConsistency_symbols`, `robinsonJointConsistency_symbols_of_complete`.
- Craig interpolation: `craigInterpolation_theory_inconsistent_sumLanguage`, `craigInterpolation_theory_sumLanguage`, `craigInterpolation_inconsistent_sumLanguage`, `craigInterpolation_sumLanguage`, `craigInterpolation_inconsistent_commonLang`, `craigInterpolation_firstOrder_commonLang`, `craigInterpolation_theory`.
- Beth definability and Padoa's method: `bethDefinability_implicitIffExplicit`, `ImplicitlyDefinesRel.relMap_iff`, `not_implicitlyDefinesRel_of_automorphism`, `not_explicitlyDefinesRel_of_automorphism`.

**Literature-linked results**

- *theorem, exact match* — Robinson's joint consistency theorem proved via elementary amalgamation chains and compactness over arbitrary single-sorted languages, together with derivation of Beth definability and completeness sharpness. (9 declarations; Robinson 1956)
- *theorem, exact match* — Craig's first-order interpolation theorem for sentences and theories in disjoint-sum and common-symbol formulations. (7 declarations; Craig 1957)
- *theorem, exact match* — Beth's definability theorem equating implicit and explicit first-order relation definability, together with Padoa's automorphism method for non-definability. (7 declarations; Beth 1953)

**Sources**: [Robinson 1956](https://doi.org/10.1016/s1385-7258(56)50008-x), *A Result on Consistency and its Application to the Theory of Definition*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


