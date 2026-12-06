# Graph Immersion

Area `PaperLib.Combinatorics.GraphImmersion` of DeepMind's PaperLib: 7 modules, 432 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 106 | Graph Immersions: Weak, Strong, and Totally Odd Immersions |
| `Biclique` | 39 | Biclique and Split-Biclique Immersions, Conjectures, and Critical-Complement Lifting |
| `Clique` | 105 | Clique Immersions, Missing-Edge Assembly, Join Gluing, and Coloring Bounds |
| `Conjectures` | 42 | Open Conjectures in Graph Immersion and Clique Minor Theory |
| `Cutwidth` | 44 | Multigraph Edge-Degree, Cutwidth, Pathwidth Comparison, and Canonical Families |
| `FourCycleFree` | 34 | Induced `4`-Cycle-Free Graphs and Quiroz's Clique Immersion Theorem |
| `Multigraph` | 62 | Finite Loopless Multigraphs, Multigraph Immersions, Edge Lifting, and Quotient Poset |

### Graph Immersions: Weak, Strong, and Totally Odd Immersions

`PaperLib.Combinatorics.GraphImmersion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Basic.lean) · 106 public theorems · 10 definitions · 969 lines

Foundational theory of graph immersions on canonical `SimpleGraph` carriers:

1. **Models and relations**: weak (`IsImmersion` / `HasImmersion`), strong (`IsStrongImmersion` / `HasStrongImmersion`), totally odd (`IsTotallyOddImmersion` / `HasTotallyOddImmersion`), and strong totally odd (`IsStrongTotallyOddImmersion` / `HasStrongTotallyOddImmersion`) immersions, with `_def`, `_iff`, `.injective`, `Quot.out` symmetrization (`of_unsymmetrized`), hierarchy implications, and edgeless-pattern `@[simp]` lemmas.
2. **Monotonicity, functoriality, and topological-minor bridge**: `mono`, `mono_left`, `Copy` / `IsContained` / `refl`, `mapHom`, `comapHom`, `Iso` congruences, and `IsTopologicalMinorModel.isStrongImmersion` / `IsTopologicalMinor.hasStrongImmersion`.
3. **Neighborhood, degree, and cardinality bounds with witnesses**: `IsImmersion.neighborSetEmbedding`, `encard_neighborSet_le`, `ncard_neighborSet_le`, `degree_le`, `HasImmersion.card_le`, and nontrivial separation witnesses on `pathGraph 3` and `cycleGraph 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsImmersion`, `IsImmersion.injective`, `IsStrongImmersion`, `IsStrongImmersion.injective`, `IsTotallyOddImmersion`, `IsTotallyOddImmersion.injective`, `IsStrongTotallyOddImmersion`, `IsStrongTotallyOddImmersion.injective`, `HasImmersion`, `HasStrongImmersion`, `HasTotallyOddImmersion`, `HasStrongTotallyOddImmersion`, `IsImmersion.of_unsymmetrized`, `IsStrongImmersion.of_unsymmetrized`, `IsTotallyOddImmersion.of_unsymmetrized`, `IsStrongTotallyOddImmersion.of_unsymmetrized`, `IsStrongTotallyOddImmersion.isStrongImmersion`, `IsStrongTotallyOddImmersion.isTotallyOddImmersion`, `IsStrongImmersion.isImmersion`, `IsTotallyOddImmersion.isImmersion`, `IsStrongTotallyOddImmersion.isImmersion`, `HasStrongTotallyOddImmersion.hasStrongImmersion`, `HasStrongTotallyOddImmersion.hasTotallyOddImmersion`, `HasStrongImmersion.hasImmersion`, `HasTotallyOddImmersion.hasImmersion`, `HasStrongTotallyOddImmersion.hasImmersion`, `IsImmersion.mapHom`, `IsStrongImmersion.mapHom`, `IsTotallyOddImmersion.mapHom`, `IsStrongTotallyOddImmersion.mapHom`, `HasImmersion.mapHom`, `HasStrongImmersion.mapHom`, `HasTotallyOddImmersion.mapHom`, `HasStrongTotallyOddImmersion.mapHom`, `IsImmersion.comapHom`, `IsStrongImmersion.comapHom`, `IsTotallyOddImmersion.comapHom`, `IsStrongTotallyOddImmersion.comapHom`, `HasImmersion.comapHom`, `HasStrongImmersion.comapHom` …

**Literature-linked results**

- *theorem, close match* — Proves hierarchy implications among weak, strong, and totally odd immersions, bridges from topological minors, subgraph monotonicity and isomorphism congruences, and vertex, edge, and degree lower bounds. (106 declarations; Robertson & Seymour 2010; DeVos, Dvořák, Fox et al. 2014; Wollan 2015; Marx & Wollan 2014)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Robertson & Seymour 2010](https://doi.org/10.1016/j.jctb.2009.07.003), *Graph minors XXIII. Nash-Williams' immersion conjecture*; [Lescure & Meyniel 1988](https://doi.org/10.1016/s0167-5060(08)70470-9), *On a Problem upon Configurations Contained in Graphs with Given Chromatic Number*; [Abu-Khzam & Langston 2003](https://doi.org/10.1007/3-540-45071-8_40), *Graph Coloring and the Immersion Order*; [DeVos, Dvořák, Fox et al. 2014](https://doi.org/10.1007/s00493-014-2806-z), *A minimum degree condition forcing complete graph immersion*; [Wollan 2015](https://doi.org/10.1016/j.jctb.2014.07.003), *The structure of graphs not admitting a fixed immersion*; [Marx & Wollan 2014](https://doi.org/10.1137/130924056), *Immersions in Highly Edge Connected Graphs*


### Biclique and Split-Biclique Immersions, Conjectures, and Critical-Complement Lifting

`PaperLib.Combinatorics.GraphImmersion.Biclique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Biclique.lean) · 39 public theorems · 9 definitions · 1,243 lines

Flags: states conjecture(s)

This module develops reusable theory for biclique (`completeBipartiteGraph`) and split-biclique (`splitBiclique`) immersions, the Woodall–Seymour and Split-Biclique Immersion conjectures, and Gallai critical-complement lifting for graphs with independence number at most `2` under standard Lean axioms:

1. **Split-biclique graphs and conjectures (`def:gi_bic_split_conjectures`)**:
- `SimpleGraph.splitBiclique`: the split-biclique graph $K_{m,n}^m$ on `Fin m ⊕ Fin n` with a clique on the left `Fin m`, an independent set on the right `Fin n`, and all cross-edges.
- `SimpleGraph.WoodallSeymourConjecture` and `SimpleGraph.SplitBicliqueImmersionConjecture`, with `_def`, `@[simp, grind =] _iff_fin`, universe-polymorphic `_iff` / elimination APIs, and conditional implications from `SimpleGraph.HadwigerConjecture` and `SimpleGraph.VergaraChiConjecture`.
2. **Biclique immersion combinators and unconditional $\ell = 1$ cases (`prop:gi_bic_combinators`)**:
- Symmetry `completeBipartiteGraphSymmIso` ($K_{a,b} \simeq_g K_{b,a}$) and `HasImmersion.completeBipartiteGraph_symm` / `hasImmersion_completeBipartiteGraph_comm`.
- Order antitonicity `HasImmersion.completeBipartiteGraph_anti_le`, clique-to-split-biclique and clique-to-biclique specializations, and complete-join gluing `hasImmersion_completeBipartiteGraph_add_of_isCompleteBetween`.
- Elementary degree lower bound `chromaticNumber_toNat_sub_one_le_maxDegree` and unconditional $\ell = 1$ verifications of both conjectures (`hasMinor_completeBipartiteGraph_one_sub_one`, `hasStrongTotallyOddImmersion_splitBiclique_one_sub_one`, etc.).
3. **Gallai critical-complement lifting (`thm:gi_bic_vergara_lifting`)**:
- `SimpleGraph.vergaraChiConjecture_iff_vergaraNConjecture` (Vergara's equivalence, weak),
- `SimpleGraph.strongVergaraChiConjecture_iff_strongVergaraNConjecture` (strong Vergara equivalence),
- `SimpleGraph.forall_indepNum_le_two_hasCliqueMinor_chromaticNumber_iff` (Plummer–Stiebitz–Toft equivalence for $\alpha \le 2$),
- `SimpleGraph.hasImmersion_completeBipartiteGraph_chromaticNumber_of_forall_ceil_half` (biclique $n$-to-$\chi$ lifting principle).
4. **Nontrivial benchmarks and sharpness witnesses (`rem:gi_bic_witnesses`)**:
- `splitBiclique 2 2` vs `K₄` separation, $\ell = 1$ join witness on `cycleGraph 5`, and `cycleGraph 5` sharpness for Woodall–Seymour / split-biclique parameters.

**Main declarations**

- `SimpleGraph.splitBiclique`, `SimpleGraph.splitBiclique_def`, `SimpleGraph.splitBiclique_adj`, `SimpleGraph.completeBipartiteGraph_le_splitBiclique`, `SimpleGraph.splitBiclique_le_top`, `SimpleGraph.splitBicliqueOneIsoCompleteBipartite`.
- `SimpleGraph.WoodallSeymourConjecture`, `SimpleGraph.SplitBicliqueImmersionConjecture`, `SimpleGraph.HadwigerConjecture.woodallSeymourConjecture`, `SimpleGraph.VergaraChiConjecture.splitBicliqueImmersionConjecture`.
- `SimpleGraph.completeBipartiteGraphSymmIso`, `SimpleGraph.HasImmersion.completeBipartiteGraph_symm`, `SimpleGraph.hasImmersion_completeBipartiteGraph_comm`, `SimpleGraph.HasImmersion.completeBipartiteGraph_anti_le`, `SimpleGraph.HasCliqueImmersion.hasImmersion_splitBiclique`, `SimpleGraph.HasCliqueImmersion.hasImmersion_completeBipartiteGraph`, `SimpleGraph.hasImmersion_completeBipartiteGraph_add_of_isCompleteBetween`.
- `SimpleGraph.chromaticNumber_toNat_sub_one_le_maxDegree`, `SimpleGraph.hasStrongTotallyOddImmersion_splitBiclique_one_sub_one`, `SimpleGraph.hasMinor_completeBipartiteGraph_one_sub_one`.
- `SimpleGraph.vergaraChiConjecture_iff_vergaraNConjecture`, `SimpleGraph.strongVergaraChiConjecture_iff_strongVergaraNConjecture`, `SimpleGraph.forall_indepNum_le_two_hasCliqueMinor_chromaticNumber_iff`, `SimpleGraph.hasImmersion_completeBipartiteGraph_chromaticNumber_of_forall_ceil_half`.

**Literature-linked results**

- *conjecture, exact match* — Open Woodall-Seymour conjecture asserting that every finite simple graph G with s + t = chi(G) + 1 and s, t >= 1 contains the complete bipartite graph K_{s, t} as a minor (assuming no vertex has degree |V| - 1 when s, t >= 2). (1 declaration; Woodall 2001; Böhme, Kawarabayashi, Maharry & Mohar 2008)
- *conjecture, close match* — Open split-biclique immersion conjecture in the clique-immersion coloring hierarchy relating chromatic number and immersions of split-biclique graphs K_{m, n}^m. (1 declaration; Lescure & Meyniel 1988; Abu-Khzam & Langston 2003; Plummer, Stiebitz & Toft 2003)
- *theorem, close match* — Establishes split-biclique and biclique immersion combinators, conditional implications from Hadwiger's and Vergara's conjectures, equivalences between chi-form and n-form alpha(G) = 2 immersion conjectures, and Gallai critical-complement lifting. (39 declarations; Woodall 2001; Böhme, Kawarabayashi, Maharry & Mohar 2008; Plummer, Stiebitz & Toft 2003; DeVos, Dvořák, Fox et al. 2014)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Böhme, Kawarabayashi, Maharry & Mohar 2008](https://doi.org/10.1016/j.jctb.2008.07.006), *Linear connectivity forces large complete bipartite minors*; [Plummer, Stiebitz & Toft 2003](https://doi.org/10.7151/dmgt.1206), *On a special case of Hadwiger's conjecture*; [Woodall 2001](https://doi.org/10.1017/cbo9780511721328.012), *List colourings of graphs*; [Lescure & Meyniel 1988](https://doi.org/10.1016/s0167-5060(08)70470-9), *On a Problem upon Configurations Contained in Graphs with Given Chromatic Number*; [Abu-Khzam & Langston 2003](https://doi.org/10.1007/3-540-45071-8_40), *Graph Coloring and the Immersion Order*; [DeVos, Dvořák, Fox et al. 2014](https://doi.org/10.1007/s00493-014-2806-z), *A minimum degree condition forcing complete graph immersion*


### Clique Immersions, Missing-Edge Assembly, Join Gluing, and Coloring Bounds

`PaperLib.Combinatorics.GraphImmersion.Clique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Clique.lean) · 105 public theorems · 14 definitions · 1,049 lines

Specializes graph immersions to complete pattern graphs $K_k$ and branch sets $B \subseteq V$:

1. **Clique immersions and branch sets**: `HasCliqueImmersion`, `HasStrongCliqueImmersion`, `HasTotallyOddCliqueImmersion`, `HasStrongTotallyOddCliqueImmersion` and their `On` branch-set variants, with `_def`, `_iff`, hierarchy, `anti_le`, `subset`, base cases, `of_isClique`, `of_isNClique`, `of_le_cliqueNum`, `card_le`, `mono`, `mapHom`, `of_induce`, `Iso` congruences, and `has*CliqueImmersion_iff_exists_finset` / `_card` / `_ncard`.
2. **Missing-edge walk assembly**: `hasStrongCliqueImmersionOn_of_missing_edges*` and `hasStrongTotallyOddCliqueImmersionOn_of_missing_edges*` (unsymmetrized and symmetrized).
3. **Complete-join gluing**: `has*CliqueImmersion_add_of_isCompleteBetween` combining clique immersions on disjoint subsets joined completely in $G$.
4. **Chromatic–independence bounds and witnesses**: `card_le_indepNum_mul_toNat_chromaticNumber`, `ceilDiv_indepNum_le_toNat_chromaticNumber`, `half_card_add_one_le_toNat_chromaticNumber_of_indepNum_le_two`, and nontrivial witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`HasCliqueImmersion`, `HasStrongCliqueImmersion`, `HasTotallyOddCliqueImmersion`, `HasStrongTotallyOddCliqueImmersion`, `HasCliqueImmersionOn`, `HasStrongCliqueImmersionOn`, `HasTotallyOddCliqueImmersionOn`, `HasStrongTotallyOddCliqueImmersionOn`, `HasStrongTotallyOddCliqueImmersion.hasStrongCliqueImmersion`, `HasStrongTotallyOddCliqueImmersion.hasTotallyOddCliqueImmersion`, `HasStrongTotallyOddCliqueImmersion.hasCliqueImmersion`, `HasStrongCliqueImmersion.hasCliqueImmersion`, `HasTotallyOddCliqueImmersion.hasCliqueImmersion`, `HasStrongTotallyOddCliqueImmersionOn.hasStrongCliqueImmersionOn`, `HasStrongTotallyOddCliqueImmersionOn.hasTotallyOddCliqueImmersionOn`, `HasStrongTotallyOddCliqueImmersionOn.hasCliqueImmersionOn`, `HasStrongCliqueImmersionOn.hasCliqueImmersionOn`, `HasTotallyOddCliqueImmersionOn.hasCliqueImmersionOn`, `HasCliqueImmersion.anti_le`, `HasStrongCliqueImmersion.anti_le`, `HasTotallyOddCliqueImmersion.anti_le`, `HasStrongTotallyOddCliqueImmersion.anti_le`, `HasCliqueImmersionOn.subset`, `HasStrongCliqueImmersionOn.subset`, `HasTotallyOddCliqueImmersionOn.subset`, `HasStrongTotallyOddCliqueImmersionOn.subset`, `HasStrongTotallyOddCliqueImmersionOn.of_isClique`, `HasStrongCliqueImmersionOn.of_isClique`, `HasCliqueImmersionOn.of_isClique`, `HasStrongTotallyOddCliqueImmersion.of_isNClique`, `HasStrongCliqueImmersion.of_isNClique`, `HasCliqueImmersion.of_isNClique`, `HasStrongTotallyOddCliqueImmersion.of_le_cliqueNum`, `HasStrongCliqueImmersion.of_le_cliqueNum`, `HasCliqueImmersion.of_le_cliqueNum`, `HasCliqueImmersion.card_le`, `HasCliqueImmersion.mono`, `HasStrongCliqueImmersion.mono`, `HasTotallyOddCliqueImmersion.mono`, `HasStrongTotallyOddCliqueImmersion.mono` …

**Literature-linked results**

- *theorem, close match* — Proves clique-immersion hierarchy and monotonicity laws, missing-edge walk assembly on nearly complete branch sets, complete-join gluing across disjoint vertex sets, and chromatic-independence bounds. (105 declarations; DeVos, Dvořák, Fox et al. 2014; DeVos, Kawarabayashi, Mohar & Okamura 2010; Plummer, Stiebitz & Toft 2003; Wollan 2015)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lescure & Meyniel 1988](https://doi.org/10.1016/s0167-5060(08)70470-9), *On a Problem upon Configurations Contained in Graphs with Given Chromatic Number*; [Abu-Khzam & Langston 2003](https://doi.org/10.1007/3-540-45071-8_40), *Graph Coloring and the Immersion Order*; [DeVos, Dvořák, Fox et al. 2014](https://doi.org/10.1007/s00493-014-2806-z), *A minimum degree condition forcing complete graph immersion*; [DeVos, Kawarabayashi, Mohar & Okamura 2010](https://doi.org/10.26493/1855-3974.112.b74), *Immersing small complete graphs*; [Plummer, Stiebitz & Toft 2003](https://doi.org/10.7151/dmgt.1206), *On a special case of Hadwiger's conjecture*; [Wollan 2015](https://doi.org/10.1016/j.jctb.2014.07.003), *The structure of graphs not admitting a fixed immersion*


### Open Conjectures in Graph Immersion and Clique Minor Theory

`PaperLib.Combinatorics.GraphImmersion.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Conjectures.lean) · 42 public theorems · 7 definitions · 640 lines

Flags: states conjecture(s)

This module defines canonical Layer-3 `Prop` statements for the central open conjectures relating chromatic number, independence number, clique minors, and clique immersions, following the `RiemannHypothesis` pattern (`PaperLib/CONJECTURES.md` — strictly (under standard Lean axioms) `Prop` predicates, never `megatheorem` or `axiom`), together with their universe-polymorphic characterizations, (under standard Lean axioms) conditional implications, and unconditional tightness/sharpness witnesses on $C_5$:

1. **Canonical open conjectures**:
- `SimpleGraph.HadwigerConjecture`: every finite graph $G$ contains a $K_{\chi(G)}$-minor.
- `SimpleGraph.LescureMeynielProblem`: every finite graph $G$ contains a strong $K_{\chi(G)}$-immersion.
- `SimpleGraph.AbuKhzamLangstonConjecture`: every finite graph $G$ contains a $K_{\chi(G)}$-immersion.
- `SimpleGraph.VergaraChiConjecture`, `SimpleGraph.StrongVergaraChiConjecture`: every finite graph $G$ with $\alpha(G) = 2$ contains a (strong) $K_{\chi(G)}$-immersion.
- `SimpleGraph.VergaraNConjecture`, `SimpleGraph.StrongVergaraNConjecture`: every finite graph $G$ on $n$ vertices with $\alpha(G) = 2$ contains a (strong) $K_{\lceil n/2 \rceil}$-immersion. Each conjecture is equipped with `_def`, `@[simp, grind =] _iff_fin`, universe-polymorphic `_iff.{u}`, and universe-polymorphic elimination lemmas.
2. **Unmarked (under standard Lean axioms) conditional implications**: the full implication lattice among the conjectures (`LescureMeynielProblem.abuKhzamLangstonConjecture`, `LescureMeynielProblem.strongVergaraChiConjecture`, `AbuKhzamLangstonConjecture.vergaraChiConjecture`, `StrongVergaraChiConjecture.vergaraChiConjecture`, `StrongVergaraNConjecture.vergaraNConjecture`, `HadwigerConjecture.hasCliqueMinor_ceilDiv_indepNum`, `VergaraChiConjecture.vergaraNConjecture`, `StrongVergaraChiConjecture.strongVergaraNConjecture`), together with the equivalence between $\alpha(G) = 2$ and $\alpha(G) \le 2$ for Vergara's conjectures.
3. **Unconditional witnesses on $C_5$**: exact computation $\alpha(C_5) = 2$ and $\chi(C_5) = 3$, together with an explicit strong totally odd $K_3$-immersion, a $K_3$-minor, and a sharpness obstruction showing $C_5$ has no $K_4$-immersion.

**Main declarations**

- `SimpleGraph.HadwigerConjecture`, `SimpleGraph.LescureMeynielProblem`, `SimpleGraph.AbuKhzamLangstonConjecture`, `SimpleGraph.VergaraChiConjecture`, `SimpleGraph.StrongVergaraChiConjecture`, `SimpleGraph.VergaraNConjecture`, `SimpleGraph.StrongVergaraNConjecture` with `_def`, `_iff_fin`, `_iff`, and elimination lemmas.
- `SimpleGraph.LescureMeynielProblem.abuKhzamLangstonConjecture`, `SimpleGraph.LescureMeynielProblem.strongVergaraChiConjecture`, `SimpleGraph.AbuKhzamLangstonConjecture.vergaraChiConjecture`, `SimpleGraph.StrongVergaraChiConjecture.vergaraChiConjecture`, `SimpleGraph.StrongVergaraNConjecture.vergaraNConjecture`, `SimpleGraph.HadwigerConjecture.hasCliqueMinor_ceilDiv_indepNum`, `SimpleGraph.VergaraChiConjecture.vergaraNConjecture`, `SimpleGraph.StrongVergaraChiConjecture.strongVergaraNConjecture`: proved in Lean with standard axioms, conditional implications.
- `SimpleGraph.indepNum_cycleGraph_five`, `SimpleGraph.hasStrongTotallyOddCliqueImmersion_cycleGraph_five`, `SimpleGraph.hasCliqueMinor_cycleGraph_five`, `SimpleGraph.not_hasCliqueImmersion_cycleGraph_five_four`: unconditional $C_5$ tightness and sharpness witnesses.

**Literature-linked results**

- *conjecture, exact match* — Hadwiger's conjecture asserting that every finite simple graph G contains the complete graph K_{chi(G)} as a minor. (1 declaration; Robertson, Seymour & Thomas 1993; Bollobás, Catlin & Erdős 1980)
- *conjecture, exact match* — Open problem of Lescure and Meyniel asking whether every finite simple graph G contains a strong immersion of K_{chi(G)}. (1 declaration; Lescure & Meyniel 1988; DeVos, Kawarabayashi, Mohar & Okamura 2010)
- *conjecture, exact match* — Open conjecture of Abu-Khzam and Langston asserting that every finite simple graph G contains a weak immersion of K_{chi(G)}. (1 declaration; Abu-Khzam & Langston 2003; DeVos, Dvořák, Fox et al. 2014)
- *conjecture, close match* — Open clique-immersion conjecture for graphs of independence number at most 2 asserting that every finite simple graph G with alpha(G) &lt;= 2 contains a weak immersion of K_{chi(G)}. (1 declaration; Plummer, Stiebitz & Toft 2003; Abu-Khzam & Langston 2003; DeVos, Dvořák, Fox et al. 2014)
- *conjecture, close match* — Strong clique-immersion conjecture for graphs of independence number at most 2 asserting that every finite simple graph G with alpha(G) &lt;= 2 contains a strong immersion of K_{chi(G)}. (1 declaration; Plummer, Stiebitz & Toft 2003; Lescure & Meyniel 1988; DeVos, Kawarabayashi, Mohar & Okamura 2010)
- *conjecture, close match* — Order-form open clique-immersion conjecture asserting that every finite simple graph G on n vertices with alpha(G) &lt;= 2 contains a weak immersion of K_{ceil(n/2)}. (1 declaration; Plummer, Stiebitz & Toft 2003; Abu-Khzam & Langston 2003; DeVos, Dvořák, Fox et al. 2014)
- *conjecture, close match* — Order-form strong clique-immersion conjecture asserting that every finite simple graph G on n vertices with alpha(G) &lt;= 2 contains a strong immersion of K_{ceil(n/2)}. (1 declaration; Plummer, Stiebitz & Toft 2003; Lescure & Meyniel 1988; DeVos, Kawarabayashi, Mohar & Okamura 2010)
- *theorem, close match* — Proves universe-polymorphic characterizations, conditional implications linking Hadwiger's conjecture, the Lescure-Meyniel problem, the Abu-Khzam-Langston conjecture, and the alpha(G) &lt;= 2 clique-immersion conjectures, and tightness on C_5. (42 declarations; Robertson, Seymour & Thomas 1993; Lescure & Meyniel 1988; Abu-Khzam & Langston 2003; Plummer, Stiebitz & Toft 2003)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Robertson, Seymour & Thomas 1993](https://doi.org/10.1007/bf01202354), *Hadwiger's conjecture for K6-free graphs*; [Bollobás, Catlin & Erdős 1980](https://doi.org/10.1016/s0195-6698(80)80001-1), *Hadwiger's Conjecture is True for Almost Every Graph*; [Lescure & Meyniel 1988](https://doi.org/10.1016/s0167-5060(08)70470-9), *On a Problem upon Configurations Contained in Graphs with Given Chromatic Number*; [DeVos, Kawarabayashi, Mohar & Okamura 2010](https://doi.org/10.26493/1855-3974.112.b74), *Immersing small complete graphs*; [Abu-Khzam & Langston 2003](https://doi.org/10.1007/3-540-45071-8_40), *Graph Coloring and the Immersion Order*; [DeVos, Dvořák, Fox et al. 2014](https://doi.org/10.1007/s00493-014-2806-z), *A minimum degree condition forcing complete graph immersion*; [Plummer, Stiebitz & Toft 2003](https://doi.org/10.7151/dmgt.1206), *On a special case of Hadwiger's conjecture*


### Multigraph Edge-Degree, Cutwidth, Pathwidth Comparison, and Canonical Families

`PaperLib.Combinatorics.GraphImmersion.Cutwidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Cutwidth.lean) · 44 public theorems · 9 definitions · 801 lines

Flags: 2 formalization caveats

Develops edge-degree (`Graph.edgeDegree`), cutwidth (`Graph.HasCutwidthLe`, `Graph.cutwidth`), simple-graph pathwidth bounds, and canonical multigraph families on `Graph α β` and `Graph.FinLooplessGraph`:

1. **Edge-degree (`Graph.edgeDegree`)**: `Δᵉ(G) = sSup {G.incidenceCount v | v ∈ V(G)}`, `edgeDegree_le_iff`, isomorphism invariance (`Iso.edgeDegree_eq`), immersion monotonicity (`HasImmersion.edgeDegree_le`), and equality with `SimpleGraph.maxDegree` under `Graph.ofSimpleGraph`.
2. **Cutwidth (`Graph.HasCutwidthLe`, `Graph.cutwidth`)**: prefix cut sets `Graph.prefixCutSet`, cutwidth existence, isomorphism invariance (`Iso.cutwidth_eq`), immersion monotonicity (`HasImmersion.cutwidth_le`), and the loopless inequality `G.edgeDegree ≤ 2 * G.cutwidth`.
3. **Simple-graph pathwidth bridge**: `G.pathwidth ≤ (Graph.ofSimpleGraph G).cutwidth` and `(Graph.ofSimpleGraph G).cutwidth ≤ (G.pathwidth + 1) * G.maxDegree`.
4. **Canonical multigraph families and witnesses**: `Graph.bananaFinGraph` (`θ_k`), `Graph.starGraph` / `Graph.starFinGraph` (`K_{1,k}`), exact formulas for `edgeDegree` and `cutwidth`, sharpness of `edgeDegree ≤ 2 * cutwidth` on `starFinGraph (2 * m)`, incomparability of `starFinGraph 2` and `bananaFinGraph 2`, and concrete edge lifting.

**Main declarations**

- `Graph.edgeDegree`, `Graph.edgeDegree_le_iff`, `Graph.Iso.edgeDegree_eq`, `Graph.HasImmersion.edgeDegree_le`, `Graph.edgeDegree_ofSimpleGraph`.
- `Graph.prefixCutSet`, `Graph.HasCutwidthLe`, `Graph.cutwidth`, `Graph.Iso.cutwidth_eq`, `Graph.HasImmersion.cutwidth_le`, `Graph.edgeDegree_le_two_mul_cutwidth`.
- `SimpleGraph.pathwidth_le_cutwidth_ofSimpleGraph`, `SimpleGraph.cutwidth_ofSimpleGraph_le_pathwidth_add_one_mul_maxDegree`.
- `Graph.bananaFinGraph`, `Graph.edgeDegree_bananaFinGraph`, `Graph.cutwidth_bananaFinGraph`, `Graph.bananaFinGraph_hasImmersion_iff`.
- `Graph.starGraph`, `Graph.starFinGraph`, `Graph.edgeDegree_starGraph`, `Graph.cutwidth_starGraph`, `Graph.edgeDegree_starFinGraph_two_mul`, `Graph.incomparable_starFinGraph_two_bananaFinGraph_two`, `Graph.exists_liftEdges_starFinGraph_two`.

**Literature-linked results**

- *theorem, close match* — Establishes isomorphism invariance and immersion monotonicity of edge-degree and cutwidth, the bound edgeDegree &lt;= 2 * cutwidth, comparison with simple-graph pathwidth, and exact evaluations on banana and star multigraphs. (44 declarations; Chudnovsky, Fradkin & Seymour 2011; Wollan 2015; Marx & Wollan 2014; Robertson & Seymour 2010)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chudnovsky, Fradkin & Seymour 2011](https://doi.org/10.1016/j.jctb.2011.05.001), *Tournament immersion and cutwidth*; [Wollan 2015](https://doi.org/10.1016/j.jctb.2014.07.003), *The structure of graphs not admitting a fixed immersion*; [Marx & Wollan 2014](https://doi.org/10.1137/130924056), *Immersions in Highly Edge Connected Graphs*; [Robertson & Seymour 2010](https://doi.org/10.1016/j.jctb.2009.07.003), *Graph minors XXIII. Nash-Williams' immersion conjecture*


### Induced `4`-Cycle-Free Graphs and Quiroz's Clique Immersion Theorem

`PaperLib.Combinatorics.GraphImmersion.FourCycleFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/FourCycleFree.lean) · 34 public theorems · 3 definitions · 1,206 lines

This module formalizes Wagon's structural classification of `{K₃, 2K₂}`-free complements and Quiroz's theorem (2021) showing that every finite induced `4`-cycle-free simple graph `G` with `α(G) ≤ 2` contains a strong totally odd `K_{⌈|V|/2⌉}`-immersion, all proved under standard Lean axioms.

**Main declarations**

- `SimpleGraph.IsC5BlowupJoinPartition`: universal-join `C₅`-blow-up supergraph partition `(Z, W)` of `G`, together with its projection, cyclic-shift, and lower-cardinality lemmas.
- `SimpleGraph.exists_disjoint_isClique_union_eq_univ_of_colorable_two_compl`, `SimpleGraph.half_card_add_one_le_cliqueNum_of_colorable_two_compl`: clique-cover and clique-number consequences of a `2`-colorable complement.
- `SimpleGraph.colorable_two_compl_or_exists_isC5BlowupJoinPartition`: Wagon's dichotomy showing every finite graph `G` with `G.indepNum ≤ 2` and `¬ G.HasInducedCycle 4` either has `2`-colorable complement or admits a universal-join `C₅`-blow-up partition.
- `SimpleGraph.cyclic_five_capacity_or_adjacent_clique`: cyclic `5`-tuple capacity routing lemma.
- `SimpleGraph.hasStrongTotallyOddCliqueImmersion_of_indepNum_le_two_of_not_hasInducedCycle_four`, `SimpleGraph.hasStrongCliqueImmersion_of_indepNum_le_two_of_not_hasInducedCycle_four`, `SimpleGraph.hasCliqueImmersion_of_indepNum_le_two_of_not_hasInducedCycle_four`, and their `Nat.card` variants over `[Finite V]`: Quiroz's theorem for strong totally odd, strong, and weak `K_{⌈|V|/2⌉}`-immersions.
- Concrete examples and sharpness of hypotheses on `cycleGraph 5`, `wheelGraph 5`, `⊥` on `Fin 5`, and `cycleGraph 4`.

**Literature-linked results**

- *theorem, close match* — Proves Wagon's structural dichotomy for {K_3, 2K_2}-free complements and deduces that every finite induced 4-cycle-free simple graph on n vertices with alpha(G) &lt;= 2 contains a strong totally odd K_{ceil(n/2)}-immersion. (34 declarations; Wagon 1980; Plummer, Stiebitz & Toft 2003; DeVos, Dvořák, Fox et al. 2014; Lescure & Meyniel 1988)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wagon 1980](https://doi.org/10.1016/0095-8956(80)90093-3), *A bound on the chromatic number of graphs without certain induced subgraphs*; [Plummer, Stiebitz & Toft 2003](https://doi.org/10.7151/dmgt.1206), *On a special case of Hadwiger's conjecture*; [DeVos, Dvořák, Fox et al. 2014](https://doi.org/10.1007/s00493-014-2806-z), *A minimum degree condition forcing complete graph immersion*; [Lescure & Meyniel 1988](https://doi.org/10.1016/s0167-5060(08)70470-9), *On a Problem upon Configurations Contained in Graphs with Given Chromatic Number*


### Finite Loopless Multigraphs, Multigraph Immersions, Edge Lifting, and Quotient Poset

`PaperLib.Combinatorics.GraphImmersion.Multigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphImmersion/Multigraph.lean) · 62 public theorems · 22 definitions · 1,019 lines

Develops multigraph immersion theory on Mathlib's `Graph α β`, canonical finite loopless skeletons `Graph.FinLooplessGraph`, single edge-lifting, and the quotient poset `Graph.FinLooplessGraphIso`:

1. **Canonical finite loopless skeletons (`Graph.FinLooplessGraph`)**: bundles `(numVerts, numEdges, graph)` with full vertex/edge sets and looplessness, `Countable`, extensionality, and canonical skeletonization `Graph.toFinLooplessGraph` + `Graph.isoToFinLooplessGraph`.
2. **Multigraph immersions (`Graph.IsImmersion`, `Graph.HasImmersion`)**: injective branch-vertex maps with unoriented pairwise edge-disjoint trails (equivalent to simple paths via `isImmersion_iff_exists_isPath`), preorder laws, subgraph/homomorphism/iso functoriality, single edge-lifting `Graph.liftEdges`, and `Graph.ofSimpleGraph` equivalence.
3. **Monotonicity, finite antisymmetry, and `Graph.FinLooplessGraphIso`**: `Nat.card` vertex/edge bounds, `incidenceCount` monotonicity, `HasImmersion.nonempty_iso`, and the countable nontrivial well-founded partial order `Graph.FinLooplessGraphIso`.
4. **Simple-graph skeleton embedding (`Graph.ofSimpleGraphFin`)**: canonical embedding of `SimpleGraph (Fin n)` into `Graph.FinLooplessGraph` preserving immersion.

**Main declarations**

- `Graph.FinLooplessGraph`, `Graph.toFinLooplessGraph`, `Graph.isoToFinLooplessGraph`, `Graph.FinLooplessGraphIso`, `Graph.toFinLooplessGraphIso`.
- `Graph.IsImmersion`, `Graph.HasImmersion`, `Graph.isImmersion_iff_exists_isPath`, `Graph.liftEdges`, `Graph.hasImmersion_liftEdges`, `Graph.hasImmersion_ofSimpleGraph_iff`.
- `Graph.HasImmersion.natCard_vertexSet_le`, `Graph.HasImmersion.natCard_edgeSet_le`, `Graph.IsImmersion.incidenceCount_le`, `Graph.HasImmersion.nonempty_iso`.
- `Graph.simpleToFinGraph`, `Graph.ofSimpleGraphFin`, `Graph.isoOfSimpleGraphFin`, `Graph.hasImmersion_ofSimpleGraphFin_iff`.

**Literature-linked results**

- *theorem, close match* — Establishes trail-to-path equivalence for multigraph immersions, preorder and quotient partial-order laws on finite loopless multigraph isomorphism classes, immersion preservation under edge-lifting, and compatibility with SimpleGraph. (62 declarations; Robertson & Seymour 2010; Wollan 2015; Marx & Wollan 2014; Chudnovsky, Fradkin & Seymour 2011)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Robertson & Seymour 2010](https://doi.org/10.1016/j.jctb.2009.07.003), *Graph minors XXIII. Nash-Williams' immersion conjecture*; [Wollan 2015](https://doi.org/10.1016/j.jctb.2014.07.003), *The structure of graphs not admitting a fixed immersion*; [Marx & Wollan 2014](https://doi.org/10.1137/130924056), *Immersions in Highly Edge Connected Graphs*; [Chudnovsky, Fradkin & Seymour 2011](https://doi.org/10.1016/j.jctb.2011.05.001), *Tournament immersion and cutwidth*


