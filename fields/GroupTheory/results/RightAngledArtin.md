# Right Angled Artin

Area `PaperLib.GroupTheory.RightAngledArtin` of DeepMind's PaperLib: 14 modules, 476 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BestvinaBrady` | 39 | Bestvina--Brady Subgroups, Dicks--Leary Presentations, and Non-Finite-Presentability of $H_{C_4}$ |
| `BlockDecomposition` | 12 | Root Elements and Connected-Component Block Decomposition |
| `Centralizer` | 9 | Servatius's Centralizer Theorem in Right-Angled Artin Groups |
| `ConjugacyInvariance` | 6 | Conjugacy Invariance and Power Stability of Cyclically Reduced Elements |
| `ConjugacyReduction` | 2 | Conjugation Dichotomy for Cyclically Reduced Syllable Words |
| `CyclicallyReduced` | 33 | Cyclically Reduced Normal Forms in Right-Angled Artin Groups |
| `DistantBraid` | 70 | Distant-Generator Braid Graphs and Right-Angled Artin Homomorphisms into Artin Braid Groups |
| `Functoriality` | 65 | Functoriality, Universal Presentation, Duality, and Finiteness of Right-Angled Artin Groups |
| `NormalForm` | 88 | Normal Form, Parabolic Splittings, Centralizers, and Centers of Right-Angled Artin Groups |
| `OuterAut/Basic` | 69 | Elementary Automorphisms and Pure Symmetric Subgroups of Right-Angled Artin Groups |
| `OuterAut/DayWade` | 15 | The Day--Wade Characterization of Right-Angled Artin `PSO(A(Γ))` |
| `OuterAut/SupportGraph` | 42 | SIL-Pairs, Support Graphs, and the Day--Wade Graph of a Right-Angled Artin Group |
| `OuterAut/WadeBruck` | 20 | Wade--Brück Finite-Index Criterion and Quotient Structure of Pure Symmetric Outer Automorphisms |
| `TraceMonoid` | 6 | Trace-Monoid Structure on Syllable Shuffle Equivalence |

### Bestvina--Brady Subgroups, Dicks--Leary Presentations, and Non-Finite-Presentability of $H_{C_4}$

`PaperLib.GroupTheory.RightAngledArtin.BestvinaBrady` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/BestvinaBrady.lean) · 39 public theorems · 34 definitions · 1,463 lines

Given a simple graph `Γ : SimpleGraph V`, the canonical diagonal character `SimpleGraph.RightAngledArtinGroup.canonicalChar Γ : Γ.RightAngledArtinGroup →* Multiplicative ℤ` sends every standard generator `Γ.raagGen v` to `Multiplicative.ofAdd 1`. Its kernel `SimpleGraph.RightAngledArtinGroup.bestvinaBradySubgroup Γ` is the *Bestvina--Brady subgroup* $H_\Gamma = \ker(\chi_\Gamma) \trianglelefteq A(\Gamma)$.

**Main declarations**

- In namespace `SimpleGraph.RightAngledArtinGroup`:
- `canonicalChar`, `canonicalChar_surjective`, `bestvinaBradySubgroup`, `edgeElem`, `edgeElem_mem_bestvinaBradySubgroup`, `instNontrivialBestvinaBradySubgroup`: canonical character, Bestvina--Brady subgroup, and edge generators.
- `walkCycleWord`, `dicksLearyCycleRelators`, `dicksLearyCycleEquiv`, `fg_bestvinaBradySubgroup_of_connected`: Dicks--Leary infinite cycle presentation and finite generation for connected graphs.
- `dicksLearyTriangleRelators`, `dicksLearyTriangleEquiv`, `isFinitelyPresented_bestvinaBradySubgroup_of_isRelSimplyConnected`: Dicks--Leary triangle presentation and finite presentability for triangle-simply-connected graphs.
- `fg_bestvinaBradySubgroup_cycleGraph_four`, `not_isFinitelyPresented_bestvinaBradySubgroup_cycleGraph_four`, `isRelSimplyConnected_top`, `isFinitelyPresented_bestvinaBradySubgroup_top`, `isFinitelyPresented_bestvinaBradySubgroup_top_fin_three`, `nontrivial_bestvinaBradySubgroup_top_fin_three`, `nontrivial_bestvinaBradySubgroup_cycleGraph_four`: Stallings/Bestvina--Brady non-finite-presentability of $H_{C_4}$ and concrete witnesses.
- * (`\label{sec:raag-bestvina-brady}`):
- `\label{def:raag-bb-defs}`: `canonicalChar`, `bestvinaBradySubgroup`, `edgeElem`, `walkCycleWord`, `dicksLearyCycleRelators`, `dicksLearyTriangleRelators`.
- `\label{thm:raag-bb-dicks-leary}`: `dicksLearyCycleEquiv`, `fg_bestvinaBradySubgroup_of_connected`, `dicksLearyTriangleEquiv`, `isFinitelyPresented_bestvinaBradySubgroup_of_isRelSimplyConnected`, `fg_bestvinaBradySubgroup_cycleGraph_four`, `not_isFinitelyPresented_bestvinaBradySubgroup_cycleGraph_four`, `isFinitelyPresented_bestvinaBradySubgroup_top`, `isFinitelyPresented_bestvinaBradySubgroup_top_fin_three` (following M. Bestvina and N. Brady, *Morse theory and finiteness properties of groups*, Invent. Math. 129 (1997), 445--470, and W. Dicks and I. J. Leary, *Presentations for subgroups of Artin groups*, Proc. Amer. Math. Soc. 127 (1999), 343--348).

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Bestvina & Brady 1997](https://doi.org/10.1007/s002220050168), *Morse theory and finiteness properties of groups*; [Dicks & Leary 1999](https://doi.org/10.1090/s0002-9939-99-04873-x), *Presentations for subgroups of Artin groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*


### Root Elements and Connected-Component Block Decomposition

`PaperLib.GroupTheory.RightAngledArtin.BlockDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/BlockDecomposition.lean) · 12 public theorems · 1 definitions · 477 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module defines root elements (`IsRootElement`) in `Γ.RightAngledArtinGroup`, proves abelianization criteria and invariance under inversion and conjugation, partitions the support of any element into connected components of the complement graph `Γᶜ` (`complComponents_partition`), and establishes the commuting root-block decomposition for cyclically reduced elements (`blockDecomposition_of_isCyclicallyReduced`).

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.IsRootElement`, `SimpleGraph.RightAngledArtinGroup.isRootElement_iff`, `SimpleGraph.RightAngledArtinGroup.IsRootElement.ne_one`, `SimpleGraph.RightAngledArtinGroup.IsRootElement.zpow_eq_one_or_neg_one`, `SimpleGraph.RightAngledArtinGroup.IsRootElement.inv`, `SimpleGraph.RightAngledArtinGroup.IsRootElement.conj`, `SimpleGraph.RightAngledArtinGroup.isRootElement_of_toFinsuppInt_eq_one_or_neg_one`, `SimpleGraph.RightAngledArtinGroup.isRootElement_raagGen`, `SimpleGraph.RightAngledArtinGroup.commute_of_support_adj`, `SimpleGraph.RightAngledArtinGroup.complComponents_partition`, `SimpleGraph.RightAngledArtinGroup.blockDecomposition_of_isCyclicallyReduced`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Wise 2012](https://doi.org/10.1090/cbms/117), *From Riches to Raags: 3-Manifolds, Right-Angled Artin Groups, and Cubical Geometry*


### Servatius's Centralizer Theorem in Right-Angled Artin Groups

`PaperLib.GroupTheory.RightAngledArtin.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/Centralizer.lean) · 9 public theorems · 7 definitions · 1,336 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module establishes Servatius's (1989) centralizer theorem in `Γ.RightAngledArtinGroup`:

- the commuting-vertex set `centralizerVerts Γ g` (`Z(g)`),
- Servatius's centralizer theorem for cyclically reduced elements (`centralizer_eq_closure_sup_parabolicSubgroup`, `centralizerEquivProd`, `centralizerEquivProd_symm_apply`),
- conjugation reduction to arbitrary elements (`centralizer_conj_equiv`, `exists_centralizer_equiv_prod`),
- the single-block and disjoint-clique corollaries (`centralizer_eq_zpowers_sup_parabolicSubgroup`, `centralizerSingleBlockEquivProd`, `centralizer_clique_mul_clique`), and
- necessity and positive witnesses on `⊥ : SimpleGraph (Fin 2)`, `pathGraph 4`, and `starGraph (2 : Fin 3)`.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.centralizerVerts`
- `SimpleGraph.RightAngledArtinGroup.mem_centralizerVerts_iff`
- `SimpleGraph.RightAngledArtinGroup.centralizer_eq_closure_sup_parabolicSubgroup`
- `SimpleGraph.RightAngledArtinGroup.centralizerEquivProd`
- `SimpleGraph.RightAngledArtinGroup.centralizerEquivProd_symm_apply`
- `SimpleGraph.RightAngledArtinGroup.centralizerConjEquiv`
- `SimpleGraph.RightAngledArtinGroup.exists_centralizer_equiv_prod`
- `SimpleGraph.RightAngledArtinGroup.centralizer_eq_zpowers_sup_parabolicSubgroup`
- `SimpleGraph.RightAngledArtinGroup.centralizerSingleBlockEquivProd`
- `SimpleGraph.RightAngledArtinGroup.centralizer_clique_mul_clique`
- `SimpleGraph.RightAngledArtinGroup.\ raagGen_mem_centralizer_zpow_notMem_zpowers_sup_parabolicSubgroup`
- `SimpleGraph.RightAngledArtinGroup.centralizer_pathGraphFour_witness`
- `SimpleGraph.RightAngledArtinGroup.centralizer_starGraph_fin3_witness`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Davis & Januszkiewicz 2000](https://doi.org/10.1016/s0022-4049(99)00175-9), *Right-angled Artin groups are commensurable with right-angled Coxeter groups*


### Conjugacy Invariance and Power Stability of Cyclically Reduced Elements

`PaperLib.GroupTheory.RightAngledArtin.ConjugacyInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/ConjugacyInvariance.lean) · 6 public theorems · 2 definitions · 506 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module proves that conjugating a cyclically reduced element in `Γ.RightAngledArtinGroup` never decreases its syllable length, characterizes cyclically reduced elements via syllable-length minimization over their conjugacy classes, proves conjugacy invariance of syllable length and vertex support on cyclically reduced elements, and proves that any element with a cyclically reduced nonzero power is itself cyclically reduced.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.syllableLength_le_conj`, `SimpleGraph.RightAngledArtinGroup.isCyclicallyReduced_iff_forall_le_syllableLength_conj`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.syllableLength_eq_of_isConj`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.support_eq_of_isConj`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.conj_decomp_of_syllableLength_le`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.of_zpow`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Crisp & Wiest 2004](https://doi.org/10.2140/agt.2004.4.439), *Embeddings of graph braid and surface groups in right-angled Artin groups and braid groups*


### Conjugation Dichotomy for Cyclically Reduced Syllable Words

`PaperLib.GroupTheory.RightAngledArtin.ConjugacyReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/ConjugacyReduction.lean) · 2 public theorems · 3 definitions · 1,300 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module establishes the structural peeling-or-length-increase dichotomy for conjugating a cyclically `Γ`-reduced syllable word `W` by a nonempty `Γ`-reduced syllable word `Wh`: either some front-admissible syllable of `Wh` commutes with `W` or cyclically rotates `W`, or the front-admissible clique of `Wh` blocks all cancellation and strictly increases syllable length.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.commute_raagGen_zpow_evalSyllableWord`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReducedSyllableWord.conj_peel_or_syllableLength_gt`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*


### Cyclically Reduced Normal Forms in Right-Angled Artin Groups

`PaperLib.GroupTheory.RightAngledArtin.CyclicallyReduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/CyclicallyReduced.lean) · 33 public theorems · 5 definitions · 1,339 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module develops cyclically reduced syllable words and elements in `Γ.RightAngledArtinGroup`, proves conjugation to a cyclically reduced representative, and establishes support and syllable-length laws for nonzero powers.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReducedSyllableWord`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReducedSyllableWord.append_singleton_of_cons`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReducedSyllableWord.cons_of_append_singleton`, `SimpleGraph.RightAngledArtinGroup.exists_conj_isCyclicallyReduced`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.pow`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.zpow`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.support_pow`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.support_zpow`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.syllableLength_pow_eq_mul_iff`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReduced.syllableLength_pow`, `SimpleGraph.RightAngledArtinGroup.IsCyclicallyReducedSyllableWord.shuffle_cons_of_pow`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Wise 2012](https://doi.org/10.1090/cbms/117), *From Riches to Raags: 3-Manifolds, Right-Angled Artin Groups, and Cubical Geometry*


### Distant-Generator Braid Graphs and Right-Angled Artin Homomorphisms into Artin Braid Groups

`PaperLib.GroupTheory.RightAngledArtin.DistantBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/DistantBraid.lean) · 70 public theorems · 14 definitions · 895 lines

On `n` strands, elementary Artin half-twists `BraidGroup.sigma i` and `BraidGroup.sigma j` (`i, j : Fin (n - 1)`) have disjoint geometric supports whenever `1 < |(i : ℤ) - (j : ℤ)|` and commute in `TauCeti.BraidGroup n`, whereas consecutive generators share a strand and satisfy the length-`3` Yang--Baxter braid relation. Encoding distant commutation as a simple graph `TauCeti.BraidGroup.distantGraph n` on `Fin (n - 1)` produces canonical homomorphisms from its Right-Angled Artin Group `(distantGraph n).RightAngledArtinGroup` into `BraidGroup n` and, for even exponents, into the pure braid subgroup `BraidGroup.pureSubgroup n`.

**Main declarations**

- `TauCeti.BraidGroup.distantGraph`, `TauCeti.BraidGroup.distantRaagPowHom`, `TauCeti.BraidGroup.distantRaagHom`: distant-generator simple graph on `Fin (n - 1)` and uniform power homomorphisms `(distantGraph n).RightAngledArtinGroup →* BraidGroup n`.
- `TauCeti.BraidGroup.distantIndexingGraphHom`, `TauCeti.BraidGroup.distantIndexingHom`, `TauCeti.BraidGroup.distantIndexingPowHom`: graph homomorphisms and pullback RAAG homomorphisms into `BraidGroup n` induced by distant indexings `ν : V → Fin (n - 1)`.
- `TauCeti.BraidGroup.distantGraph_eq_bot_iff`, `TauCeti.BraidGroup.distantGraph_eq_top_iff`, `TauCeti.BraidGroup.distantGraphCastAddEmbedding`, `TauCeti.BraidGroup.distantGraphNatAddEmbedding`, `TauCeti.BraidGroup.distantRaagPowHom_comp_mapHom_castAdd`, `TauCeti.BraidGroup.distantRaagPowHom_comp_mapHom_natAdd`: strand-count regimes and bottom/top strand-inclusion intertwining.
- `TauCeti.BraidGroup.abelianizationEquivInt`, `TauCeti.BraidGroup.subsingleton_of_le_one`, `TauCeti.BraidGroup.isEmpty_abelianization_mulEquiv_int_of_le_one`: writhe abelianization isomorphism `Abelianization (BraidGroup n) ≃* Multiplicative ℤ` for `2 ≤ n` and sharpness at `n ≤ 1`.
- `TauCeti.BraidGroup.range_distantRaagPowHom_le_pureSubgroup_iff`, `TauCeti.BraidGroup.distantRaagEquivTwo`, `TauCeti.BraidGroup.exists_ne_distantRaagHom_eq_of_three_le`, `TauCeti.BraidGroup.distantRaagHom_injective_iff`: pure-braid image parity criterion and exact `n ≤ 2` injectivity threshold for `distantRaagHom n`.
- `TauCeti.BraidGroup.universalVerts_distantGraph_four`, `TauCeti.BraidGroup.commute_distantGraph_four_raagGen_zero_two`, `TauCeti.BraidGroup.not_commute_distantGraph_four_raagGen_zero_one`, `TauCeti.BraidGroup.distantRaagFourEquivCoprod`: four-strand partial-commutativity invariants and `ℤ² ∗ ℤ` decomposition.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Crisp & Wiest 2004](https://doi.org/10.2140/agt.2004.4.439), *Embeddings of graph braid and surface groups in right-angled Artin groups and braid groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*


### Functoriality, Universal Presentation, Duality, and Finiteness of Right-Angled Artin Groups

`PaperLib.GroupTheory.RightAngledArtin.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/Functoriality.lean) · 65 public theorems · 16 definitions · 1,023 lines

Given simple graphs `Γ : SimpleGraph V` and `Δ : SimpleGraph W`, this file develops the explicit edge-commutator presentation and universal homomorphism bijection for the Right-Angled Artin Group `Γ.RightAngledArtinGroup`, covariant functoriality along graph homomorphisms, split-retract injectivity along graph embeddings, surjectivity along spanning-subgraph inclusions, and group isomorphisms along graph isomorphisms.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.commutatorRelators`, `SimpleGraph.RightAngledArtinGroup.presentedGroupEquiv`, `SimpleGraph.RightAngledArtinGroup.homEquiv`, `SimpleGraph.RightAngledArtinGroup.existsUnique_raagLift`: edge-commutator presentation and universal bijection `(Γ.RightAngledArtinGroup →* H) ≃ {f : V → H // ∀ ⦃u v⦄, Γ.Adj u v → Commute (f u) (f v)}`.
- `SimpleGraph.RightAngledArtinGroup.mapHom`, `SimpleGraph.RightAngledArtinGroup.retractOfEmbedding`, `SimpleGraph.RightAngledArtinGroup.mapHom_toHom_injective`, `SimpleGraph.RightAngledArtinGroup.monoHom`, `SimpleGraph.RightAngledArtinGroup.monoHom_surjective`, `SimpleGraph.RightAngledArtinGroup.mapEquiv`: covariant functoriality on `→g`, split-retract injectivity on `↪g`, surjectivity on `≤`, and induced multiplicative equivalences on `≃g`.
- `SimpleGraph.RightAngledArtinGroup.commGroupTop`, `SimpleGraph.RightAngledArtinGroup.topEquivAbelianizationFreeGroup`, `SimpleGraph.RightAngledArtinGroup.abelianizationFreeGroupEquivFinsupp`, `SimpleGraph.RightAngledArtinGroup.commute_raagGen_iff`, `SimpleGraph.RightAngledArtinGroup.isMulCommutative_iff`: complete-graph commutativity, explicit abelianization chain to `Multiplicative (V →₀ ℤ)` coherent with `SimpleGraph.completeRightAngledArtinEquiv`, exact generator commutation, and abelian characterization.
- `SimpleGraph.RightAngledArtinGroup.instIsFinitelyPresented`, `SimpleGraph.RightAngledArtinGroup.instGroupFG`, `SimpleGraph.RightAngledArtinGroup.fg_iff_finite`, `SimpleGraph.RightAngledArtinGroup.isFinitelyPresented_iff_finite`, `SimpleGraph.RightAngledArtinGroup.finite_tfae`: equivalence of `Finite V`, `Group.FG`, and `Group.IsFinitelyPresented`, together with concrete positive and negative witnesses.
- `SimpleGraph.RightAngledArtinGroup.sumEquivCoprod`, `SimpleGraph.RightAngledArtinGroup.joinEquivProd`: coproduct--product duality for disjoint sums and joins (`SimpleGraph.join`, with complement duality `SimpleGraph.compl_join`, symmetry `SimpleGraph.Iso.joinComm`, and inclusions `SimpleGraph.Embedding.joinInl`, `SimpleGraph.Embedding.joinInr`) of simple graphs.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Davis & Januszkiewicz 2000](https://doi.org/10.1016/s0022-4049(99)00175-9), *Right-angled Artin groups are commensurable with right-angled Coxeter groups*


### Normal Form, Parabolic Splittings, Centralizers, and Centers of Right-Angled Artin Groups

`PaperLib.GroupTheory.RightAngledArtin.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/NormalForm.lean) · 88 public theorems · 29 definitions · 1,166 lines

For `Γ : SimpleGraph V` on any vertex type `V`, this module realizes `Γ.RightAngledArtinGroup` canonically as `Γ.GraphProduct (fun _ : V ↦ Multiplicative ℤ)`, develops Green's reduced syllable normal form with `syllableLength` and `support`, studies `parabolicSubgroup`, `closedStarEquivProd`, `amalgamEquiv`, and unconditional torsion-freeness, and proves Servatius's generator-power centralizer theorem together with the universal-vertex characterization of `Subgroup.center`.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.Syllable`, `SimpleGraph.RightAngledArtinGroup.pairProj`, `SimpleGraph.RightAngledArtinGroup.graphProductEquiv`, `SimpleGraph.RightAngledArtinGroup.evalSyllableWord`, `SimpleGraph.RightAngledArtinGroup.SyllableShuffleEquiv`, `SimpleGraph.RightAngledArtinGroup.IsReducedSyllableWord`, `SimpleGraph.RightAngledArtinGroup.syllableLength`, `SimpleGraph.RightAngledArtinGroup.support`, `SimpleGraph.RightAngledArtinGroup.parabolicSubgroup`, `SimpleGraph.RightAngledArtinGroup.closedStarEquivProd`, `SimpleGraph.RightAngledArtinGroup.vertexLinkDiagram`, `SimpleGraph.RightAngledArtinGroup.amalgamEquiv`, `SimpleGraph.RightAngledArtinGroup.instIsMulTorsionFree`, `SimpleGraph.RightAngledArtinGroup.commute_raagGen_zpow_iff`, `SimpleGraph.RightAngledArtinGroup.centralizer_raagGen_zpow`, `SimpleGraph.RightAngledArtinGroup.centralizerRaagGenZpowEquivProd`, `SimpleGraph.RightAngledArtinGroup.center_eq_parabolicSubgroup_universalVerts`, `SimpleGraph.RightAngledArtinGroup.centerEquivFinsupp`, `SimpleGraph.RightAngledArtinGroup.center_eq_bot_iff`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Wise 2012](https://doi.org/10.1090/cbms/117), *From Riches to Raags: 3-Manifolds, Right-Angled Artin Groups, and Cubical Geometry*


### Elementary Automorphisms and Pure Symmetric Subgroups of Right-Angled Artin Groups

`PaperLib.GroupTheory.RightAngledArtin.OuterAut.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/OuterAut/Basic.lean) · 69 public theorems · 18 definitions · 971 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module introduces the closed star `closedStar Γ v`, deleted star `deletedStar Γ v`, elementary automorphisms of `Γ.RightAngledArtinGroup` (generator inversions via `SimpleGraph.inversionAction`, graph automorphisms `graphAutHom`, left and right transvections `leftTransvection` and `rightTransvection`, and partial conjugations `partialConj`), and the pure symmetric automorphism and outer automorphism subgroups `pureSymmetricAutSubgroup Γ` ($\mathrm{PSA}(A(\Gamma))$) and `pureSymmetricOuterSubgroup Γ` ($\mathrm{PSO}(A(\Gamma))$).

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.closedStar`, `SimpleGraph.RightAngledArtinGroup.deletedStar`, `SimpleGraph.RightAngledArtinGroup.deletedStarComponent`, `SimpleGraph.RightAngledArtinGroup.deletedStarComponentSet`: closed stars, deleted stars, and connected components of `Γ - st(v)`.
- `SimpleGraph.RightAngledArtinGroup.generatorInversion`, `SimpleGraph.RightAngledArtinGroup.graphAutHom`, `SimpleGraph.RightAngledArtinGroup.leftTransvection`, `SimpleGraph.RightAngledArtinGroup.rightTransvection`, `SimpleGraph.RightAngledArtinGroup.partialConj`: elementary automorphisms of `A(Γ)`.
- `SimpleGraph.RightAngledArtinGroup.pureSymmetricAutSubgroup`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup`, `SimpleGraph.RightAngledArtinGroup.index_pureSymmetricOuterSubgroup_eq`: pure symmetric subgroups `PSA(A(Γ))` and `PSO(A(Γ))` with equal indices in `Aut(A(Γ))` and `Out(A(Γ))`.
- `SimpleGraph.RightAngledArtinGroup.abelianizationRepr`, `SimpleGraph.RightAngledArtinGroup.outAbelianizationRepr`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricAutSubgroup_le_ker_abelianizationRepr`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_le_ker_outAbelianizationRepr`: abelianization representation and trivial action of `PSA(A(Γ))` / `PSO(A(Γ))`.
- `SimpleGraph.RightAngledArtinGroup.graphAutZModAction`, `SimpleGraph.RightAngledArtinGroup.InversionGraphAutSemidirect`, `SimpleGraph.RightAngledArtinGroup.inversionGraphAutHom`, `SimpleGraph.RightAngledArtinGroup.inversionGraphAutOutHom`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterCongr`: normalization, semidirect product embedding, trivial intersection with `PSA` / `PSO`, and graph-isomorphism functoriality.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*; [Charney & Vogtmann 2009](https://doi.org/10.1112/blms/bdn108), *Finiteness properties of automorphism groups of right-angled Artin groups*


### The Day--Wade Characterization of Right-Angled Artin `PSO(A(Γ))`

`PaperLib.GroupTheory.RightAngledArtin.OuterAut.DayWade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/OuterAut/DayWade.lean) · 15 public theorems · 10 definitions · 905 lines

For a finite simple graph `Γ : SimpleGraph V`, Day and Wade completely characterized when the pure symmetric outer automorphism group `PSO(A(Γ))` (`pureSymmetricOuterSubgroup Γ`) is itself isomorphic to a right-angled Artin group, showing that this occurs precisely when every support graph `S_v^Γ` (`supportGraph Γ v`) is acyclic, in which case `PSO(A(Γ)) ≃* A(Θ(Γ))` for the Day--Wade graph `dayWadeGraph Γ`.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.dayWade_pureSymmetricOuter_isRaag_iff_and_equiv`: Day--Wade Theorem 5.12.
- `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_isRaag_iff`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_equiv_dayWade`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_equiv_of_dayWade_iso`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_bot_fin3_equiv_freeGroup`, `SimpleGraph.RightAngledArtinGroup.not_exists_raag_equiv_pureSymmetricOuterSubgroup_bot_fin4`: immediate consequences.
- `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroup_top_eq_bot`, `SimpleGraph.RightAngledArtinGroup.pureSymmetricOuterSubgroupTopEquivDayWade`: complete-graph base case.
- `SimpleGraph.RightAngledArtinGroup.infiniteP5Join`, `SimpleGraph.RightAngledArtinGroup.isAcyclic_supportGraph_infiniteP5Join`, `SimpleGraph.RightAngledArtinGroup.dayWadeGraphInfiniteP5JoinEquivTopNat`, `SimpleGraph.RightAngledArtinGroup.countable_dayWade_raag_infiniteP5Join`, `SimpleGraph.RightAngledArtinGroup.not_countable_pureSymmetricOuterSubgroup_infiniteP5Join`, and `isEmpty_pureSymmetricOuterSubgroup_infiniteP5Join_equiv_dayWade`: finiteness-sharpness counterexample.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Day & Wade 2018](https://doi.org/10.4171/ggd/442), *Subspace arrangements, BNS invariants, and pure symmetric outer automorphisms of right-angled Artin groups*; [Charney & Vogtmann 2009](https://doi.org/10.1112/blms/bdn108), *Finiteness properties of automorphism groups of right-angled Artin groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*


### SIL-Pairs, Support Graphs, and the Day--Wade Graph of a Right-Angled Artin Group

`PaperLib.GroupTheory.RightAngledArtin.OuterAut.SupportGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/OuterAut/SupportGraph.lean) · 42 public theorems · 14 definitions · 968 lines

Flags: 1 formalization caveat

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module introduces:

- separating intersections of links (`linkIntersectionCompl` and `IsSILPair`),
- support graphs `supportGraph Γ v` ($S_v^\Gamma$) and their component counts `supportGraphComponentCount Γ v` ($N(v)$),
- the Day--Wade graph `dayWadeGraph Γ` ($\Theta(\Gamma)$) on `DayWadeVertex Γ`, together with graph-isomorphism transport `supportGraphCongr` and `dayWadeGraphCongr`.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.linkIntersectionCompl`, `SimpleGraph.RightAngledArtinGroup.IsSILPair`, `SimpleGraph.RightAngledArtinGroup.isSILPair_iff_exists_common_deletedStarComponentSet`: SIL-pairs and their characterization as nonadjacent vertex pairs sharing a deleted-star component.
- `SimpleGraph.RightAngledArtinGroup.supportGraph`, `SimpleGraph.RightAngledArtinGroup.supportGraphComponentCount`, `SimpleGraph.RightAngledArtinGroup.supportGraphCongr`: support graph `S_v^Γ`, connected component count `N(v)`, and isomorphism transport.
- `SimpleGraph.RightAngledArtinGroup.DayWadeVertex`, `SimpleGraph.RightAngledArtinGroup.IsDayWadeSILObstruction`, `SimpleGraph.RightAngledArtinGroup.dayWadeGraph`, `SimpleGraph.RightAngledArtinGroup.dayWadeGraphCongr`: Day--Wade graph `Θ(Γ)` with Type I and Type II vertices, together with graph-isomorphism invariance.
- `SimpleGraph.RightAngledArtinGroup.isEmpty_deletedStar_top`, `SimpleGraph.RightAngledArtinGroup.isEmpty_dayWadeVertex_top`, `SimpleGraph.RightAngledArtinGroup.supportGraph_bot_fin3_equiv_top_fin2`, `SimpleGraph.RightAngledArtinGroup.isAcyclic_supportGraph_bot_fin3`, `SimpleGraph.RightAngledArtinGroup.dayWadeGraph_bot_fin3_equiv_bot_fin3`, `SimpleGraph.RightAngledArtinGroup.supportGraph_bot_fin4_equiv_top_fin3`, `SimpleGraph.RightAngledArtinGroup.not_isAcyclic_supportGraph_bot_fin4`: benchmarks for complete graphs, `bot_3`, and `bot_4`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Day & Wade 2018](https://doi.org/10.4171/ggd/442), *Subspace arrangements, BNS invariants, and pure symmetric outer automorphisms of right-angled Artin groups*; [Charney & Vogtmann 2009](https://doi.org/10.1112/blms/bdn108), *Finiteness properties of automorphism groups of right-angled Artin groups*


### Wade--Brück Finite-Index Criterion and Quotient Structure of Pure Symmetric Outer Automorphisms

`PaperLib.GroupTheory.RightAngledArtin.OuterAut.WadeBruck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/OuterAut/WadeBruck.lean) · 20 public theorems · 7 definitions · 1,214 lines

For a simple graph `Γ : SimpleGraph V` on an arbitrary vertex type `V`, this module proves the Wade--Brück finite-index criterion and exact quotient semidirect product theorem for the pure symmetric outer automorphism group `PSO(A(Γ)) ≤ Out(A(Γ))` (Wade--Brück, *Glasgow Math. J.* 65 (2023), 573--581, Appendix A), strictly under standard Lean axioms directly from Servatius's centralizer theorem (`PaperLib.GroupTheory.RightAngledArtin.Centralizer`), block decomposition, cyclically reduced normal forms, and conjugacy invariance.

**Main declarations**

- `SimpleGraph.RightAngledArtinGroup.HasNoTransvections`, `SimpleGraph.RightAngledArtinGroup.hasNoTransvections_def`, `SimpleGraph.RightAngledArtinGroup.hasNoTransvections_iff`, `SimpleGraph.RightAngledArtinGroup.HasNoTransvections.congr`: the no-transvections predicate and isomorphism invariance.
- `SimpleGraph.RightAngledArtinGroup.aut_eq_mul_pureSymmetricAutSubgroup`, `SimpleGraph.RightAngledArtinGroup.normal_pureSymmetricAutSubgroup_of_hasNoTransvections`, `SimpleGraph.RightAngledArtinGroup.normal_pureSymmetricOuterSubgroup_of_hasNoTransvections`: semidirect-product factorization and normality of `PSA(A(Γ))` and `PSO(A(Γ))`.
- `SimpleGraph.RightAngledArtinGroup.quotientPureSymmetricOuterEquivSemidirect`, `SimpleGraph.RightAngledArtinGroup.quotientPureSymmetricOuterEquivZModOfSubsingletonAut`, `SimpleGraph.RightAngledArtinGroup.index_pureSymmetricOuterSubgroup_of_hasNoTransvections`, `SimpleGraph.RightAngledArtinGroup.index_pureSymmetricOuterSubgroup_of_subsingleton_aut`, `SimpleGraph.RightAngledArtinGroup.finiteIndex_pureSymmetricOuterSubgroup_of_hasNoTransvections`: exact quotient isomorphisms and index formulas under `HasNoTransvections Γ`.
- `SimpleGraph.RightAngledArtinGroup.\ not_finiteIndex_pureSymmetricOuterSubgroup_of_exists_transvection`, `SimpleGraph.RightAngledArtinGroup.\ index_pureSymmetricOuterSubgroup_eq_zero_of_exists_transvection`, `SimpleGraph.RightAngledArtinGroup.finiteIndex_pureSymmetricOuterSubgroup_iff_hasNoTransvections`: transvection infinite-index converse and finite-index characterization.
- `SimpleGraph.RightAngledArtinGroup.infiniteC5Union`, `SimpleGraph.RightAngledArtinGroup.hasNoTransvections_infiniteC5Union`, `SimpleGraph.RightAngledArtinGroup.not_finiteIndex_pureSymmetricOuterSubgroup_infiniteC5Union`: sharpness counterexample showing finiteness of `V` is necessary.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Wade & Brück 2023](https://doi.org/10.1017/s0017089523000149), *A note on virtual duality and automorphism groups of right-angled Artin groups*; [Charney & Vogtmann 2009](https://doi.org/10.1112/blms/bdn108), *Finiteness properties of automorphism groups of right-angled Artin groups*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*


### Trace-Monoid Structure on Syllable Shuffle Equivalence

`PaperLib.GroupTheory.RightAngledArtin.TraceMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/RightAngledArtin/TraceMonoid.lean) · 6 public theorems · 1 definitions · 778 lines

For a simple graph `Γ : SimpleGraph V`, this module establishes the trace-monoid theory of `SyllableShuffleEquiv Γ` on `List (Syllable V)`:

- pair-projection characterization (`SyllableShuffleEquiv.iff_pairProj_eq`),
- Levi's splitting lemma (`SyllableShuffleEquiv.levi`),
- Fine–Wilf cancellation and commutation of powers (`SyllableShuffleEquiv.eq_of_replicate_eq`, `SyllableShuffleEquiv.comm_of_pow_eq`),
- Duboc's commutation theorem for connected complement-graph support (`SyllableShuffleEquiv.duboc_comm_of_connected`), and
- bounded-prefix reduction when multiplying by powers of a connected cyclically reduced word.

**Public declarations** (extracted from source; the module docstring lists none)

`SyllableShuffleEquiv.iff_pairProj_eq`, `SyllableShuffleEquiv.eq_of_replicate_eq`, `SyllableShuffleEquiv.comm_of_pow_eq`, `SyllableShuffleEquiv.levi`, `SyllableShuffleEquiv.duboc_comm_of_connected`, `reduce_left_mul_pow`

**Sources**: [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; Baader & Nipkow 1998, *Term Rewriting and All That*; [Duboc 1985](https://doi.org/10.1016/0020-0190(85)90121-8), *Some properties of commutation in free partially commutative monoids*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*


