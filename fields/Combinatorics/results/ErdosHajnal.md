# Erdos Hajnal

Area `PaperLib.Combinatorics.ErdosHajnal` of DeepMind's PaperLib: 5 modules, 226 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 94 | Foundations of Erdős–Hajnal Theory: Homogeneous Numbers, Cographs, and Virality |
| `Closures` | 84 | Vertex Substitution, Attachment Closures, and the Escape Criterion |
| `KleitmanWinston` | 9 | Independent-Set Counts and the Kleitman–Winston Container Bound |
| `Rodl` | 2 | Rödl's Theorem via Iterative Sparse Bipartite Splitting |
| `Virality` | 37 | Virality and the Polynomial Rödl Property |

### Foundations of Erdős–Hajnal Theory: Homogeneous Numbers, Cographs, and Virality

`PaperLib.Combinatorics.ErdosHajnal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ErdosHajnal/Basic.lean) · 94 public theorems · 11 definitions · 1,035 lines

Flags: states conjecture(s)

Reusable Layer-3 foundations of Erdős–Hajnal theory on canonical Mathlib `SimpleGraph` carriers: homogeneous number $\kappa(G) = \max(\alpha(G), \omega(G))$, induced-subgraph freeness and labelled copy counts $\mathrm{ind}_H(G)$, the class-level and single-graph Erdős–Hajnal properties, the open Erdős–Hajnal Conjecture, the sharp cograph bound $|V(G)| \le \kappa(G)^2$, $\varepsilon$-sparsity, $\varepsilon$-restrictedness, the polynomial Rödl property, Nguyen–Scott–Seymour virality, and nontrivial positive and negative witnesses.

**Main declarations**

- `SimpleGraph.homogNum`, `SimpleGraph.homogNum_compl`, `SimpleGraph.homogNum_eq_zero_iff`, `SimpleGraph.homogNum_pos`, `SimpleGraph.homogNum_le_indepNum_mul_cliqueNum`, `SimpleGraph.indepNum_congr`, `SimpleGraph.indepNum_sum`, `SimpleGraph.Embedding.indepNum_le`, `SimpleGraph.homogNum_congr`, `SimpleGraph.compl_induce`, `SimpleGraph.homogNum_induce_le`.
- `SimpleGraph.IsInducedSubgraphFree`, `SimpleGraph.indCopyCount`, `SimpleGraph.indCopyCount_compl`.
- `SimpleGraph.HasErdosHajnalProperty`, `SimpleGraph.hasErdosHajnalProperty_def`, `SimpleGraph.HasErdosHajnalProperty.mono`, `SimpleGraph.hasErdosHajnalProperty_compl_iff`, `SimpleGraph.hasErdosHajnalProperty_iff_exists_pow_bound`, `SimpleGraph.ErdosHajnalConjecture`, `SimpleGraph.erdosHajnalConjecture_def`.
- `SimpleGraph.HasErdosHajnalGraph`, `SimpleGraph.card_le_homogNum_sq_of_isCograph`, `SimpleGraph.rpow_half_le_homogNum_of_isCograph`, `SimpleGraph.exists_isCograph_homogNum_eq`, `SimpleGraph.not_rpow_le_homogNum_of_isCograph_of_half_lt`, `SimpleGraph.hasErdosHajnalGraph_pathGraph_four`.
- `SimpleGraph.IsEpsSparse`, `SimpleGraph.isEpsSparse_of_subsingleton`, `SimpleGraph.isEpsSparse_induce_singleton`, `SimpleGraph.IsEpsRestricted`, `SimpleGraph.natCard_le_mul_indepNum_of_degree_le`, `SimpleGraph.HasPolyRodl`, `SimpleGraph.rpow_inv_two_mul_add_one_le_homogNum_of_polyRodl`, `SimpleGraph.hasErdosHajnalProperty_of_polyRodl`, `SimpleGraph.IsViral`, `SimpleGraph.isViral_compl_iff`, `SimpleGraph.isViral_imp_hasErdosHajnalGraph`.
- `SimpleGraph.not_hasErdosHajnalProperty_univ`, `SimpleGraph.not_isViral_of_isEmpty`, `SimpleGraph.isViral_top_fin_two`, `SimpleGraph.isViral_bot_fin_two`, `SimpleGraph.not_isEpsRestricted_cycleGraph_five`, `SimpleGraph.homogNum_pathGraph_four`, `SimpleGraph.homogNum_cycleGraph_five`.

**Literature-linked results**

- *conjecture, exact match* — The open Erdős-Hajnal conjecture asserting that for every finite graph H, H-free graphs contain polynomial-size cliques or independent sets. (1 declaration; Erdős & Hajnal 1989; Chudnovsky 2013)
- *theorem, close match* — Complement symmetries, sharp square-root homogeneous-set bound for cographs and four-vertex paths, and implications from virality and polynomial Rödl to the Erdős-Hajnal property. (94 declarations; Erdős & Hajnal 1989; Chudnovsky 2013; Corneil, Lerchs & Stewart Burlingham 1981)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Erdős & Hajnal 1989](https://doi.org/10.1016/0166-218x(89)90045-0), *Ramsey-type theorems*; [Chudnovsky 2013](https://doi.org/10.1002/jgt.21730), *The Erdős-Hajnal Conjecture - A Survey*; [Fox & Sudakov 2008](https://doi.org/10.1016/j.aim.2008.07.009), *Induced Ramsey-type theorems*; [Corneil, Lerchs & Stewart Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*


### Vertex Substitution, Attachment Closures, and the Escape Criterion

`PaperLib.Combinatorics.ErdosHajnal.Closures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ErdosHajnal/Closures.lean) · 84 public theorems · 13 definitions · 1,121 lines

Layer-3 Erdős–Hajnal closure machinery on `SimpleGraph`: vertex substitution $H_1[v_0 \leftarrow H_2]$ (`SimpleGraph.substGraph`), extension-fiber copy counting, viral substitution closure (Alon–Pach–Solymosi / Fox–Nguyen–Scott–Seymour), isolated/universal vertex and cograph virality, attachment closure operators $\mathcal{J}(\mathcal{B})$ (`InJClosure`) and $\mathcal{H}(\mathcal{B})$ (`InHClosure`), structural decomposition, the prime/degree escape criterion, tree primality, and escaping path and spider tree families.

**Main declarations**

- `SimpleGraph.substGraph`, `SimpleGraph.compl_substGraph`, `SimpleGraph.natCard_substGraph_vert`, `SimpleGraph.isModule_substGraph_inr`, `SimpleGraph.not_isPrimeGraph_substGraph`, `SimpleGraph.substFiber`, `SimpleGraph.indCopyCount_eq_sum_substFiber`, `SimpleGraph.indCopyCount_substGraph_eq_sum`.
- `SimpleGraph.IsViral.substGraph`, `SimpleGraph.HasErdosHajnalGraph.substGraph`, `SimpleGraph.hasErdosHajnalGraph_substGraph_of_isViral`, `SimpleGraph.isViral_of_unique`, `SimpleGraph.isViral_of_isolated_vertex`, `SimpleGraph.isViral_of_universal_vertex`, `SimpleGraph.IsViral.sum`, `SimpleGraph.IsViral.join`, `SimpleGraph.IsCograph.isViral`.
- `SimpleGraph.InJClosure`, `SimpleGraph.InHClosure`, `SimpleGraph.inJClosure_decomp`, `SimpleGraph.inJClosure_idem`, `SimpleGraph.inHClosure_compl_iff`, `SimpleGraph.IsCograph.inHClosure`, `SimpleGraph.not_inJClosure_of_isPrimeGraph`, `SimpleGraph.not_inJClosure_compl_of_isPrimeGraph`, `SimpleGraph.not_inHClosure_of_order_le`, `SimpleGraph.IsTree.isPrimeGraph_iff_no_twin_leaves`, `SimpleGraph.isPrimeGraph_pathGraph_iff`, `SimpleGraph.spiderGraph`, `SimpleGraph.isTree_spiderGraph`, `SimpleGraph.isPrimeGraph_spiderGraph`, `SimpleGraph.not_inHClosure_pathGraph`, `SimpleGraph.not_inHClosure_spiderGraph_one_two`.

**Literature-linked results**

- *theorem, close match* — Closure of virality and the Erdős-Hajnal property under vertex substitution and leaf attachment, cograph virality, and prime-graph escape criteria for paths and spiders. (84 declarations; Alon, Pach & Solymosi 2001; Chudnovsky 2013; Chudnovsky & Safra 2008)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Alon, Pach & Solymosi 2001](https://doi.org/10.1007/s004930100016), *Ramsey-type Theorems with Forbidden Subgraphs*; [Chudnovsky 2013](https://doi.org/10.1002/jgt.21730), *The Erdős-Hajnal Conjecture - A Survey*; [Corneil, Lerchs & Stewart Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*; [Chudnovsky & Safra 2008](https://doi.org/10.1016/j.jctb.2008.02.005), *The Erdős-Hajnal conjecture for bull-free graphs*


### Independent-Set Counts and the Kleitman–Winston Container Bound

`PaperLib.Combinatorics.ErdosHajnal.KleitmanWinston` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ErdosHajnal/KleitmanWinston.lean) · 9 public theorems · 3 definitions · 338 lines

Reusable Layer-3 combinatorics defining the independent-set count $i_k(G)$ on canonical Mathlib `SimpleGraph` carriers and proving the Kleitman–Winston container upper bound for graphs whose large induced subgraphs always contain a high-degree vertex.

**Main declarations**

- `SimpleGraph.indepSetCount`, `SimpleGraph.indepSetCount_def`, `SimpleGraph.indepSetCount_eq_card_indepSetFinset`, `SimpleGraph.indepSetCount_zero`, `SimpleGraph.indepSetCount_le_choose`, `SimpleGraph.Iso.indepSetCount_eq`.
- `SimpleGraph.kleitman_winston_container_bound`: Kleitman–Winston container bound $i_k(G) \le \sum_{j = 0}^{\min(r, k)} \binom{n}{j} \binom{m}{k - j}$ for $r = \lfloor \delta^{-1} \ln(n / m) \rfloor + 1$.
- `SimpleGraph.kleitman_winston_of_not_isEpsSparse`: direct formulation from absence of $\delta$-sparse induced subgraphs on at least $m$ vertices.
- Nontrivial witnesses: `SimpleGraph.indepSetCount_top_fin_two`, `SimpleGraph.indepSetCount_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Kleitman-Winston container upper bound on k-vertex independent sets in graphs without large sparse induced subgraphs. (9 declarations; Kleitman & Winston 1982; Fox & Sudakov 2008)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Kleitman & Winston 1982](https://doi.org/10.1016/0012-365x(82)90204-7), *On the number of graphs without 4-cycles*; [Fox & Sudakov 2008](https://doi.org/10.1016/j.aim.2008.07.009), *Induced Ramsey-type theorems*


### Rödl's Theorem via Iterative Sparse Bipartite Splitting

`PaperLib.Combinatorics.ErdosHajnal.Rodl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ErdosHajnal/Rodl.lean) · 2 public theorems · 2 definitions · 659 lines

Reusable Layer-3 proof of Rödl's universal $\varepsilon$-restricted subgraph theorem completely from first principles via iterative sparse bipartite splitting (without regularity lemmas).

**Main declarations**

- `SimpleGraph.rodl_theorem_uniform`: for every natural number $h$ and every $\xi > 0$, there exists $\delta = \delta(h, \xi) > 0$ such that every finite graph $G$ omitting a fixed $h$-vertex induced subgraph $H$ contains a $\xi$-restricted subset $S \subseteq V(G)$ with $|S| \ge \delta |V(G)|$.
- `SimpleGraph.rodl_theorem`: single-graph specialization for an arbitrary finite graph `H`.

**Literature-linked results**

- *theorem, exact match* — Rödl's theorem establishing linear-size epsilon-restricted induced subgraphs in finite graphs forbidding a fixed induced subgraph. (2 declarations; Rödl 1986; Fox & Sudakov 2008)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Rödl 1986](https://doi.org/10.1016/0012-365x(86)90076-2), *On universality of graphs with uniformly distributed edges*; [Fox & Sudakov 2008](https://doi.org/10.1016/j.aim.2008.07.009), *Induced Ramsey-type theorems*


### Virality and the Polynomial Rödl Property

`PaperLib.Combinatorics.ErdosHajnal.Virality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ErdosHajnal/Virality.lean) · 37 public theorems · 6 definitions · 964 lines

This file formalizes the Bucić–Fox–Pham equivalence between the Erdős–Hajnal property, the polynomial Rödl property, and virality (Nguyen–Scott–Seymour) for finite families of nonempty finite graphs and for single nonempty finite graphs.

**Main declarations**

- `SimpleGraph.HasErdosHajnalFamily`: the Erdős–Hajnal property for a family of forbidden induced subgraphs.
- `SimpleGraph.HasPolyRodlFamily`: the polynomial Rödl property for a family of forbidden induced subgraphs.
- `SimpleGraph.IsViralFamily`: virality (Nguyen–Scott–Seymour) for a family of forbidden induced subgraphs.
- `SimpleGraph.hasErdosHajnalFamily_congr`, `SimpleGraph.hasPolyRodlFamily_congr`, `SimpleGraph.isViralFamily_congr`: family isomorphism invariance.
- `SimpleGraph.IsViralFamily.hasPolyRodlFamily`, `SimpleGraph.HasPolyRodlFamily.hasErdosHajnalFamily`: direct implications for families.
- `SimpleGraph.HasErdosHajnalFamily.isViralFamily`: the Bucić–Fox–Pham converse proving that every finite family of nonempty finite graphs with the Erdős–Hajnal property is viral, via the Kleitman–Winston container bound and double counting over $s$-vertex subsets.
- `SimpleGraph.hasErdosHajnalFamily_iff_hasPolyRodlFamily`, `SimpleGraph.hasPolyRodlFamily_iff_isViralFamily`, `SimpleGraph.hasErdosHajnalFamily_iff_isViralFamily`: the full three-way equivalence for finite families of nonempty finite graphs.
- `SimpleGraph.hasErdosHajnalGraph_iff_hasPolyRodl`, `SimpleGraph.hasPolyRodl_iff_isViral`, `SimpleGraph.hasErdosHajnalGraph_iff_isViral`: single-graph equivalence (`thm:eh_viral_iff_poly_rodl`).
- `SimpleGraph.hasPolyRodl_pathGraph_four`, `SimpleGraph.isViral_pathGraph_four`: corollaries for $P_4$, together with positive/negative `[Nontrivial]` witnesses and sharpness witnesses for `[Nonempty W₀]`.

**Literature-linked results**

- *theorem, close match* — Equivalence between the Erdős-Hajnal property, the polynomial Rödl property, and virality for nonempty finite graphs and finite families via Kleitman-Winston containers. (37 declarations; Fox & Sudakov 2008; Kleitman & Winston 1982; Chudnovsky 2013)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Fox & Sudakov 2008](https://doi.org/10.1016/j.aim.2008.07.009), *Induced Ramsey-type theorems*; [Chudnovsky 2013](https://doi.org/10.1002/jgt.21730), *The Erdős-Hajnal Conjecture - A Survey*; [Erdős & Hajnal 1989](https://doi.org/10.1016/0166-218x(89)90045-0), *Ramsey-type theorems*; [Kleitman & Winston 1982](https://doi.org/10.1016/0012-365x(82)90204-7), *On the number of graphs without 4-cycles*


