# Mekler Group

Area `PaperLib.GroupTheory.MeklerGroup` of DeepMind's PaperLib: 6 modules, 299 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | Commutators, Center, Nilpotency, and Word Decomposition in Mekler Groups |
| `Centralizer` | 39 | Hodges's Commutation Criterion and Centralizer Dimension Bounds in Mekler Groups |
| `Defs` | 110 | Alternating Non-Edge Cocycle and the Baer–Lazard Mekler Group |
| `Functoriality` | 38 | Functoriality of Mekler Groups under Graph Isomorphisms and Automorphisms |
| `NiceGraph` | 45 | Mekler-Nice Graphs, Common Neighbor Sets, and Complement Connectivity |
| `VertexLike` | 23 | Characterization of Vertex-Like Elements and Group-Theoretic Graph Recovery |

### Commutators, Center, Nilpotency, and Word Decomposition in Mekler Groups

`PaperLib.GroupTheory.MeklerGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/Basic.lean) · 44 public theorems · 3 definitions · 663 lines

This module establishes the fundamental algebraic structure of Mekler's group $H_p(\Gamma)$ associated to a simple graph $\Gamma = (V, E)$: the commutator formula over an odd prime $p$ and the encoding of graph adjacency via commutation of canonical vertex generators; nilpotency of class at most $2$ for arbitrary modulus $p$ and exact identification of the derived subgroup and center under the distinct non-neighbor (or Mekler-nice) condition; canonical multiplicative group isomorphisms identifying $\mathrm{Abelianization}(H_p(\Gamma))$, $Z(H_p(\Gamma))$, and $H_p(\Gamma) / Z(H_p(\Gamma))$ with elementary abelian $p$-groups of finitely supported functions; and the normal-form word decomposition of group elements in terms of vertex generators, implying that $\{x_v \mid v \in V\}$ generates $H_p(\Gamma)$ for odd primes $p$.

**Main declarations**

- `SimpleGraph.MeklerGroup.commutatorElement_eq`, `SimpleGraph.MeklerGroup.commute_iff`, `SimpleGraph.MeklerGroup.commute_tfae`, `SimpleGraph.MeklerGroup.commute_gen_gen_iff`: Exact cocycle commutator formula, general commutation criteria, and vertex-generator adjacency encoding in $H_p(\Gamma)$ for odd prime $p$.
- `SimpleGraph.MeklerGroup.commutator_eq_ker_abelianizationHom`, `SimpleGraph.MeklerGroup.instIsNilpotent`, `SimpleGraph.MeklerGroup.nilpotencyClass_le_two`, `SimpleGraph.MeklerGroup.nilpotencyClass_eq_two`, `SimpleGraph.MeklerGroup.center_eq_commutator`: Nilpotency of class at most $2$ (and exact class $2$ when $\Gamma$ has distinct non-adjacent vertices) and equality $Z(H_p(\Gamma)) = [H_p(\Gamma), H_p(\Gamma)] = \ker(\pi_{\mathrm{ab}})$.
- `SimpleGraph.MeklerGroup.abelianizationMulEquiv`, `SimpleGraph.MeklerGroup.centerMulEquiv`, `SimpleGraph.MeklerGroup.quotientCenterMulEquiv`: Canonical multiplicative group isomorphisms identifying $\mathrm{Abelianization}(H_p(\Gamma))$, $Z(H_p(\Gamma))$, and $H_p(\Gamma) / Z(H_p(\Gamma))$ with elementary abelian $p$-groups of finitely supported functions on $V$ and $\mathrm{NonEdgePair}(\Gamma)$.
- `SimpleGraph.MeklerGroup.exists_eq_ofFn_gen_pow_prod_mul_center`, `SimpleGraph.MeklerGroup.closure_range_gen`: Normal-form word decomposition over canonical residue exponents $0 < c_i < p$ and generation of $H_p(\Gamma)$ by $\{x_v \mid v \in V\}$.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*


### Hodges's Commutation Criterion and Centralizer Dimension Bounds in Mekler Groups

`PaperLib.GroupTheory.MeklerGroup.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/Centralizer.lean) · 39 public theorems · 4 definitions · 674 lines

This module develops the abelianized centralizer submodule and dimension theory of Mekler's group $H_p(\Gamma)$ associated to a simple graph $\Gamma = (V, E)$: the $(\mathbb{Z}/p\mathbb{Z})$-submodule $W_\Gamma(a) = \ker(\omega_\Gamma(a.\mathrm{ab}, -))$ of $V \to_0 \mathbb{Z}/p\mathbb{Z}$, the canonical centralizer projection $\rho_a : C_{H_p(\Gamma)}(a) \to W_\Gamma(a)$, and its quotient isomorphism $\bar{\rho}_a : C_{H_p(\Gamma)}(a) / (Z(H_p(\Gamma)) \cap C_{H_p(\Gamma)}(a)) \xrightarrow{\sim} W_\Gamma(a)$; the $(\mathbb{Z}/p\mathbb{Z})$-linear triple evaluation map $\varepsilon_{u_0, v_1, w_0}$; Hodges's commutation criterion characterizing $W_\Gamma(a)$ and $C_{H_p(\Gamma)}(a)$ via common neighbor sets $T_\Gamma(\mathrm{supp}(a))$, connected components of the induced complement graph $\Gamma^c|_{\mathrm{supp}(a)}$, and closed vertex neighborhoods $\{v\} \cup N_\Gamma(v)$; and the exact dimension formulas and uniform upper bounds for $W_\Gamma(a)$ over $\mathbb{Z}/p\mathbb{Z}$ across infinite-degree singleton support, finite-degree singleton support, and support length $> 1$ in Mekler-nice graphs.

**Main declarations**

- `SimpleGraph.MeklerGroup.centralizerAbSubmodule`, `SimpleGraph.MeklerGroup.centralizerAbHom`, `SimpleGraph.MeklerGroup.centralizerQuotientCenterMulEquiv`: The abelianized centralizer submodule $W_\Gamma(a) = \ker(\omega_\Gamma(a.\mathrm{ab}, -)) \le (V \to_0 \mathbb{Z}/p\mathbb{Z})$, the surjective homomorphism $\rho_a : C_{H_p(\Gamma)}(a) \to \mathrm{Multiplicative}(W_\Gamma(a))$, and the quotient group isomorphism $C_{H_p(\Gamma)}(a) / (Z(H_p(\Gamma)) \cap C_{H_p(\Gamma)}(a)) \simeq^* \mathrm{Multiplicative}(W_\Gamma(a))$.
- `SimpleGraph.MeklerGroup.evalTripleLinear`: The $(\mathbb{Z}/p\mathbb{Z})$-linear triple evaluation map $x \mapsto (x(u_0), x(v_1), x(w_0))$.
- `SimpleGraph.MeklerGroup.mem_centralizer_singleton_iff`, `SimpleGraph.MeklerGroup.mem_commonNeighborsSet_of_mem_centralizerAbSubmodule`, `SimpleGraph.MeklerGroup.ab_mul_eq_of_mem_centralizerAbSubmodule_of_complConnectedIn`, `SimpleGraph.MeklerGroup.centralizerAbSubmodule_eq_supported_of_ab_eq_single`, `SimpleGraph.MeklerGroup.commute_gen_pow_mul_center_iff`: Hodges's commutation criterion on centralizer membership, common neighbors outside $\mathrm{supp}(a)$, constant ratios on $\Gamma^c|_{\mathrm{supp}(a)}$-components, and singleton-support closed neighborhoods.
- `SimpleGraph.MeklerGroup.not_module_finite_centralizerAbSubmodule_of_infinite_neighborSet`, `SimpleGraph.MeklerGroup.exists_linearIndependent_centralizerAbSubmodule_of_infinite_neighborSet`, `SimpleGraph.MeklerGroup.finrank_centralizerAbSubmodule_vertexLike`, `SimpleGraph.MeklerGroup.exists_injective_evalTripleLinear_of_one_lt_supportLength`, `SimpleGraph.MeklerGroup.finrank_centralizerAbSubmodule_le_three_of_one_lt_supportLength`, `SimpleGraph.MeklerGroup.finrank_centralizerAbSubmodule_le_max`: Infinite-degree non-finiteness, finite-degree exact dimension $|N_\Gamma(v)| + 1$, uniform bound $\le 3$ for $\ell(a) > 1$ in Mekler-nice graphs, and combined uniform bound $\le \max(3, n_0 + 1)$.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Chernikov & Hempel 2019](https://doi.org/10.1007/s11856-019-1836-z), *Mekler's construction and generalized stability*


### Alternating Non-Edge Cocycle and the Baer–Lazard Mekler Group

`PaperLib.GroupTheory.MeklerGroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/Defs.lean) · 110 public theorems · 15 definitions · 920 lines

This module constructs the alternating $(\mathbb{Z}/p\mathbb{Z})$-bilinear non-edge cocycle $\omega_\Gamma$ associated to a simple graph $\Gamma = (V, E)$ and defines Mekler's group $H_p(\Gamma)$ via the Baer–Lazard group law on finitely supported functions, together with its $p$-group and exponent properties, canonical vertex and central commutator generators, abelianization and center-inclusion homomorphisms, vertex support and support length, and vertex-like elements.

**Main declarations**

- `SimpleGraph.NonEdgePair`, `SimpleGraph.nonEdgePairEquivComplEdgeSet`, `SimpleGraph.mkNonEdgePair`: unordered non-edge pairs and complement edge-set equivalence.
- `SimpleGraph.orientedCross`, `SimpleGraph.nonEdgeCocycle`, `SimpleGraph.nonEdgeCocycleBilin`: `WellOrderingRel`-oriented cross-product and alternating non-edge cocycle $\omega_\Gamma$.
- `SimpleGraph.MeklerGroup`, `SimpleGraph.MeklerGroup.equivProd`, `SimpleGraph.MeklerGroup.instGroup`, `SimpleGraph.MeklerGroup.mul_comm_of_not_coprime`, `SimpleGraph.MeklerGroup.npow_eq`, `SimpleGraph.MeklerGroup.zpow_eq`, `SimpleGraph.MeklerGroup.isPGroup`, `SimpleGraph.MeklerGroup.exponent_dvd`, `SimpleGraph.MeklerGroup.exponent_eq`: Mekler's group $H_p(\Gamma)$, product equivalence, group and power laws, $p$-group, and exponent API.
- `SimpleGraph.MeklerGroup.gen`, `SimpleGraph.MeklerGroup.commGen`, `SimpleGraph.MeklerGroup.abelianizationHom`, `SimpleGraph.MeklerGroup.centerInclusionHom`: canonical vertex/commutator generators and abelianization/center-inclusion homomorphisms.
- `SimpleGraph.MeklerGroup.support`, `SimpleGraph.MeklerGroup.supportLength`: vertex support and support length.
- `SimpleGraph.MeklerGroup.IsVertexLike`, `SimpleGraph.MeklerGroup.isVertexLike_iff_exists_lt`, `SimpleGraph.MeklerGroup.gen_isVertexLike`, `SimpleGraph.MeklerGroup.ab_eq_zero_of_mem_center`, `SimpleGraph.MeklerGroup.not_isVertexLike_of_ab_eq_zero`: vertex-like elements, central vanishing, and nontrivial separation witnesses in $H_3(C_5)$.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*


### Functoriality of Mekler Groups under Graph Isomorphisms and Automorphisms

`PaperLib.GroupTheory.MeklerGroup.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/Functoriality.lean) · 38 public theorems · 5 definitions · 423 lines

This module constructs the canonical functorial action of graph isomorphisms $\phi : \Gamma \simeq_g \Gamma'$ and graph automorphisms $\phi \in \mathrm{Aut}(\Gamma)$ on Mekler's Baer–Lazard group $H_p(\Gamma)$. Twisting central non-edge coordinates by the orientation sign $\varepsilon_\phi(u, v) \in \{\pm 1\} \subseteq \mathbb{Z}/p\mathbb{Z}$ intertwines $\omega_\Gamma$ with $\omega_{\Gamma'}$ and makes $\Gamma \mapsto H_p(\Gamma)$ functorial on simple graphs and their isomorphisms.

**Main declarations**

- `SimpleGraph.MeklerGroup.isoSign`: Orientation sign $\varepsilon_\pi(u, v) \in \mathbb{Z}/p\mathbb{Z}$ comparing `WellOrderingRel` along a vertex bijection $\pi : V \simeq V'$.
- `SimpleGraph.MeklerGroup.isoMapNonEdgePair`: Bijection $\mathrm{NonEdgePair}(\Gamma) \simeq \mathrm{NonEdgePair}(\Gamma')$ induced by $\phi : \Gamma \simeq_g \Gamma'$.
- `SimpleGraph.MeklerGroup.mapCentral`: Signed pushforward $\phi_\sharp$ on central coordinates intertwining $\omega_\Gamma$ with $\omega_{\Gamma'}$.
- `SimpleGraph.MeklerGroup.mapIso`: Canonical group isomorphism $\hat{\phi} : H_p(\Gamma) \simeq^* H_p(\Gamma')$ induced by $\phi : \Gamma \simeq_g \Gamma'$.
- `SimpleGraph.MeklerGroup.mapAut`: Canonical group homomorphism $\mathrm{Aut}(\Gamma) \to \mathrm{Aut}(H_p(\Gamma))$.
- `SimpleGraph.MeklerGroup.support_mapIso`, `SimpleGraph.MeklerGroup.supportLength_mapIso`, `SimpleGraph.MeklerGroup.isVertexLike_mapIso_iff`: Equivariance of vertex support and invariance of support length and vertex-like elements under `mapIso`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Chernikov & Hempel 2019](https://doi.org/10.1007/s11856-019-1836-z), *Mekler's construction and generalized stability*


### Mekler-Nice Graphs, Common Neighbor Sets, and Complement Connectivity

`PaperLib.GroupTheory.MeklerGroup.NiceGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/NiceGraph.lean) · 45 public theorems · 3 definitions · 473 lines

This module defines Mekler-nice simple graphs (`SimpleGraph.IsMeklerNice`), the common neighbor set $T_\Gamma(S)$ of a vertex subset (`SimpleGraph.commonNeighborsSet`), and connectivity in the induced complement graph $\Gamma^c|_S$ (`SimpleGraph.ComplConnectedIn`), together with their fundamental structural combinatorics and non-vacuity witnesses.

**Main declarations**

- `SimpleGraph.IsMeklerNice`: A simple graph $\Gamma = (V, E)$ is nice in the sense of Mekler if $V$ has at least two distinct vertices, for every $u \ne v$ there exists $w \notin \{u, v\}$ adjacent to $u$ and not adjacent to $v$, $\Gamma$ is triangle-free, and any two distinct vertices have at most one common neighbor (no $4$-cycles).
- `SimpleGraph.commonNeighborsSet`: The set $T_\Gamma(S) = \{w \in V \mid \forall u \in S,\, \Gamma.\mathrm{Adj}\,w\,u\}$ of common neighbors in $\Gamma$ of a vertex subset $S \subseteq V$.
- `SimpleGraph.ComplConnectedIn`: Equivalence closure on a subset $S \subseteq V$ of the non-adjacency relation $\{(x, y) \in S \times S \mid \neg \Gamma.\mathrm{Adj}\,x\,y\}$, characterizing connectivity in $\Gamma^c|_S$.
- `SimpleGraph.Iso.isMeklerNice_iff`: Invariance of Mekler niceness under graph isomorphisms.
- `SimpleGraph.complConnectedIn_iff_reachable_compl_induce`: Equivalence between `SimpleGraph.ComplConnectedIn` on $S$ and `SimpleGraph.Reachable` in $\Gamma^c|_S$.
- `SimpleGraph.IsMeklerNice.complConnectedIn_of_not_complConnectedIn`: Any induced complement subgraph $\Gamma^c|_S$ of a Mekler-nice graph has at most two connected components.
- `SimpleGraph.cycleGraph_five_isMeklerNice`: Concrete witness that the $5$-cycle graph $C_5$ is Mekler-nice.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Chernikov & Hempel 2019](https://doi.org/10.1007/s11856-019-1836-z), *Mekler's construction and generalized stability*


### Characterization of Vertex-Like Elements and Group-Theoretic Graph Recovery

`PaperLib.GroupTheory.MeklerGroup.VertexLike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MeklerGroup/VertexLike.lean) · 23 public theorems · 0 definitions · 647 lines

This module establishes the group-theoretic characterizations of vertex-like elements in Mekler's group $H_p(\Gamma)$ over an odd prime $p$ and recovers the underlying graph $\Gamma = (V, E)$ from the pure group structure of $H_p(\Gamma)$. Specifically, we prove:

1. Over a graph where every vertex admits a distinct non-neighbor, an element $g \in H_p(\Gamma)$ is vertex-like if and only if $g.\mathrm{ab} = \mathrm{single}(v, \alpha)$ for some $v \in V$ and $\alpha \in (\mathbb{Z}/p\mathbb{Z}) \setminus \{0\}$, if and only if $\ell(g) = 1$; in particular, no vertex-like element is central and $1$ is not vertex-like.
2. Over a Mekler-nice graph $\Gamma$, any element $a \in H_p(\Gamma)$ with $\ell(a) > 1$ has $\omega_\Gamma$-isotropic abelianized centralizer submodule $W_\Gamma(a)$ (for every prime $p$) and hence an abelian centralizer $C_{H_p(\Gamma)}(a)$ (for odd prime $p$).
3. Hodges's characterization over a Mekler-nice graph: $g \in H_p(\Gamma)$ is vertex-like if and only if $g \notin Z(H_p(\Gamma))$ and $C_{H_p(\Gamma)}(g)$ is non-abelian.
4. Finite-degree dimension threshold ($n_0 \ge 3$): when all vertex neighborhoods in a Mekler-nice graph are finite of cardinality at least $n_0 \ge 3$, a non-central element $g$ is vertex-like if and only if $\dim_{\mathbb{Z}/p\mathbb{Z}} W_\Gamma(g) \ge n_0 + 1$.
5. First-order power-product criterion for $(\mathbb{Z}/p\mathbb{Z})$-linear independence of $d$ vectors in $W_\Gamma(g)$ via $d$ commuting elements with no nontrivial central power product.
6. Five-way equivalence (`List.TFAE`) characterizing infinite-degree vertex-like elements over a Mekler-nice graph with finite vertex degrees bounded above by $n_0$.
7. Group-theoretic recovery of vertex equality $u = v$ and graph adjacency $\Gamma.\mathrm{Adj}\,u\,v$ from central coset power relations and commutation of vertex-like elements, together with concrete witnesses in $H_3(C_5)$.

**Main declarations**

- `SimpleGraph.MeklerGroup.isVertexLike_iff_exists_ab_eq_single`, `SimpleGraph.MeklerGroup.isVertexLike_iff_supportLength_eq_one`, `SimpleGraph.MeklerGroup.not_mem_center_of_isVertexLike`, `SimpleGraph.MeklerGroup.not_isVertexLike_one`: Abelianization and support-length-$1$ criteria for vertex-like elements and disjointness from $Z(H_p(\Gamma))$.
- `SimpleGraph.MeklerGroup.nonEdgeCocycle_eq_zero_of_one_lt_supportLength`, `SimpleGraph.MeklerGroup.commute_of_mem_centralizer_of_one_lt_supportLength`: Vanishing of $\omega_\Gamma$ on $W_\Gamma(a)$ and commutativity of $C_{H_p(\Gamma)}(a)$ when $\ell(a) > 1$ in a Mekler-nice graph.
- `SimpleGraph.MeklerGroup.isVertexLike_iff_nonabelian_centralizer`, `SimpleGraph.MeklerGroup.isVertexLike_iff_le_finrank_centralizerAbSubmodule`: Hodges's non-abelian centralizer characterization and finite-degree dimension threshold ($n_0 \ge 3$).
- `SimpleGraph.MeklerGroup.exists_linearIndependent_centralizerAbSubmodule_iff`: Power-product criterion for $(\mathbb{Z}/p\mathbb{Z})$-linear independence in $W_\Gamma(g)$.
- `SimpleGraph.MeklerGroup.exists_infinite_neighborSet_vertexLike_iff_not_finite_centralizer`, `SimpleGraph.MeklerGroup.exists_infinite_neighborSet_vertexLike_iff_not_finrank_le_max`, `SimpleGraph.MeklerGroup.exists_infinite_neighborSet_vertexLike_iff_exists_linearIndependent`, `SimpleGraph.MeklerGroup.exists_infinite_neighborSet_vertexLike_iff_exists_commute_prod`, `SimpleGraph.MeklerGroup.exists_infinite_neighborSet_vertexLike_tfae`: Five-way equivalence for infinite-degree vertex-like elements.
- `SimpleGraph.MeklerGroup.vertexLike_same_vertex_iff`, `SimpleGraph.MeklerGroup.vertexLike_same_vertex_iff_exists_lt`, `SimpleGraph.MeklerGroup.vertexLike_adj_iff`, `SimpleGraph.MeklerGroup.vertexLike_adj_iff_forall_lt`: Group-theoretic recovery of vertex equality and graph adjacency on vertex-like elements.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*; [Chernikov & Hempel 2019](https://doi.org/10.1007/s11856-019-1836-z), *Mekler's construction and generalized stability*


