# Random Key Graph

Area `PaperLib.Probability.RandomKeyGraph` of DeepMind's PaperLib: 7 modules, 117 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IsolatedNodes` | 11 | Isolated Vertices and the First/Second Moment Zero–One Law in Random Key Graphs |
| `KeyRingLaw` | 34 | Uniform Key-Ring Laws and Random Key Graphs |
| `MediumCuts` | 8 | Medium-Range Geometric Envelope and Cut Asymptotics in Random Key Graphs |
| `RatioAsymptotics` | 16 | Binomial-Ratio Bounds, Edge-Probability Asymptotics, and Scaling Reduction |
| `SmallCuts` | 10 | Combinatorial Inequalities and Small-Range Cut Asymptotics in Random Key Graphs |
| `TreeCutBounds` | 27 | Spanning-Tree Probabilities, Cut-Isolation Conditioning, and Union Bounds in Random Key Graphs |
| `ZeroOneLaw` | 11 | Large-Range Cut Bounds and the Yağan–Makowski Connectivity Zero–One Law |

### Isolated Vertices and the First/Second Moment Zero–One Law in Random Key Graphs

`PaperLib.Probability.RandomKeyGraph.IsolatedNodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/IsolatedNodes.lean) · 11 public theorems · 1 definitions · 783 lines

This module establishes the exact first-moment and negative-correlation second-moment bounds on the count of isolated vertices in uniform random key graphs $\mathbb{K}(\mathrm{Fin}\,n, \mathrm{Fin}\,P_n, K_n)$, proving the **Zero–One Law for the Absence of Isolated Vertices** and the resulting **Zero-Law for Connectivity**:

1. **Absence of isolated vertices and connectivity decomposition** (`SimpleGraph.HasNoIsolatedVertices`, `SimpleGraph.Connected.hasNoIsolatedVertices`, `SimpleGraph.randomKeyGraphMeasure_real_connected_le_hasNoIsolatedVertices`, `SimpleGraph.one_sub_randomKeyGraphMeasure_real_connected_eq`): on $|V| \ge 2$, every connected graph has no isolated vertices, splitting $1 - \mathbb{P}[\mathrm{Connected}]$ into $\mathbb{P}[\neg\mathrm{Connected} \wedge \mathrm{HasNoIsolatedVertices}] + (1 - \mathbb{P}[\mathrm{HasNoIsolatedVertices}])$.
2. **Exact single-vertex and pair-isolation bounds & Paley–Zygmund inequality** (`SimpleGraph.randomKeyGraphMeasure_real_vertexDegree_eq_zero`, `SimpleGraph.randomKeyGraphMeasure_real_vertexDegree_eq_zero_pair_le`, `SimpleGraph.one_sub_randomKeyGraphMeasure_real_hasNoIsolatedVertices_bounds`): proves $\mathbb{P}[\deg(v) = 0] = q(K, |W|)^{|V| - 1}$, negative correlation $\mathbb{P}[\deg(u) = 0 \wedge \deg(v) = 0] \le q(K, |W|)^{2 |V| - 3}$ ($u \ne v$), and the two-sided first/second-moment sandwich for $1 - \mathbb{P}[\mathrm{HasNoIsolatedVertices}]$.
3. **Zero–one law for absence of isolated vertices and zero-law for connectivity** (`SimpleGraph.tendsto_randomKeyGraphMeasure_hasNoIsolatedVertices_one`, `SimpleGraph.tendsto_randomKeyGraphMeasure_hasNoIsolatedVertices_zero`, `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_zero`): proves both directions for all key-ring scalings $1 \le K_n \le P_n$ as $\alpha_n \to \pm\infty$.

**Main declarations**

- `SimpleGraph.HasNoIsolatedVertices`, `SimpleGraph.Connected.hasNoIsolatedVertices`.
- `SimpleGraph.randomKeyGraphMeasure_real_connected_le_hasNoIsolatedVertices`, `SimpleGraph.one_sub_randomKeyGraphMeasure_real_connected_eq`.
- `SimpleGraph.randomKeyGraphMeasure_real_vertexDegree_eq_zero`, `SimpleGraph.randomKeyGraphMeasure_real_vertexDegree_eq_zero_pair_le`, `SimpleGraph.one_sub_randomKeyGraphMeasure_real_hasNoIsolatedVertices_bounds`.
- `SimpleGraph.tendsto_randomKeyGraphMeasure_hasNoIsolatedVertices_one`, `SimpleGraph.tendsto_randomKeyGraphMeasure_hasNoIsolatedVertices_zero`, `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for isolated-vertex indicators and first/second-moment zero-one laws in random key graphs. (11 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Karoński, Scheinerman & Singer-Cohen 1999)

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*


### Uniform Key-Ring Laws and Random Key Graphs

`PaperLib.Probability.RandomKeyGraph.KeyRingLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/KeyRingLaw.lean) · 34 public theorems · 8 definitions · 986 lines

Flags: 1 formalization caveat

This module develops the measure-theoretic and combinatorial foundations of **uniform random key graphs** (also known as uniform random intersection graphs) $\mathbb{K}(V, W, K)$ on a finite vertex type $V$ over a finite key pool $W$ with deterministic key-ring size $K$:

1. **Uniform key-ring and assignment measures** (`ProbabilityTheory.keyRingLaw`, `ProbabilityTheory.keyRingAssignmentMeasure`): each vertex independently draws a uniformly distributed $K$-element subset of $W$ without replacement (`powersetCard K Finset.univ`), equipped with exact singleton, disjointness, and subset-containment probabilities.
2. **Key-ring intersection graph and canonical law** (`SimpleGraph.keyRingGraph`, `SimpleGraph.randomKeyGraphMeasure`, `SimpleGraph.keyRingDisjointProb`): builds on `PaperLib.SimpleGraph.intersectionGraph`, proving exact marginal edge non-adjacency probability $q(K, |W|) = \binom{|W| - K}{K} / \binom{|W|}{K}$, complete-graph collapse when $|W| < 2 K$, exact $\mathrm{Binomial}(|V| - 1, 1 - q(K, |W|))$ vertex degree law, and exact single-key ($K = 1$) connectivity probability $|W|^{-(|V| - 1)}$.
3. **Permutation symmetry and monotone key-ring coupling** (`SimpleGraph.map_equiv_randomKeyGraphMeasure`, `SimpleGraph.randomKeyGraphMeasure_real_mono_of_isUpperSet`): vertex-relabelling invariance and coupled uniform-permutation realization proving stochastic monotonicity of upward-closed graph properties (such as `SimpleGraph.Connected`) in the key-ring size $K$.

**Main declarations**

- `ProbabilityTheory.keyRingLaw`, `ProbabilityTheory.keyRingAssignmentMeasure`, `ProbabilityTheory.keyRingLaw_real_disjoint`, `ProbabilityTheory.keyRingLaw_real_disjoint_ite`, `ProbabilityTheory.keyRingLaw_real_subset`.
- `SimpleGraph.keyRingGraph`, `SimpleGraph.randomKeyGraphMeasure`, `SimpleGraph.keyRingDisjointProb`, `SimpleGraph.keyRingEdgeUnitProb`, `SimpleGraph.randomKeyGraphMeasure_real_adj_of_ne`, `SimpleGraph.randomKeyGraphMeasure_real_top_of_lt`.
- `SimpleGraph.hasLaw_vertexDegree_randomKeyGraphMeasure`: exact binomial degree distribution.
- `SimpleGraph.randomKeyGraphMeasure_real_connected_one`: exact connectivity probability at $K = 1$.
- `SimpleGraph.map_equiv_randomKeyGraphMeasure`, `SimpleGraph.randomKeyGraphMeasure_real_mono_of_isUpperSet`: symmetry and monotone coupling.
- `SimpleGraph.randomKeyGraph_nontrivial_witness`: concrete `[Nontrivial]` separation witness.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for uniform K-subset key-ring laws, vertex exchangeability, and edge disjointness probabilities in random key graphs. (35 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Godehardt & Jaworski 2003; Karoński, Scheinerman & Singer-Cohen 1999)

**Sources**: [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*; [Godehardt & Jaworski 2003](https://doi.org/10.1007/978-3-642-55721-7_8), *Two Models of Random Intersection Graphs for Classification*


### Medium-Range Geometric Envelope and Cut Asymptotics in Random Key Graphs

`PaperLib.Probability.RandomKeyGraph.MediumCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/MediumCuts.lean) · 8 public theorems · 2 definitions · 977 lines

Flags: 2 formalization caveats

This module establishes the uniform geometric upper bound and asymptotic vanishing of medium-range (`R + 1 ≤ r ≤ keyCutCutoff n K_n P_n`) cut sums for strongly admissible random key graph scalings with diverging deviation sequence and linear key-pool growth `P_n ≥ σ * n`:

1. **Medium-cut parameters**: `SimpleGraph.mediumCutConstC`, `SimpleGraph.mediumCutConstB`, and parameter existence `SimpleGraph.exists_mediumCut_param`.
2. **Uniform geometric key-union bound**: `SimpleGraph.medium_cut_keyUnion_le_pow` bounds `n.choose r * ℙ[|keyUnion (prefixVertFinset n r)| ≤ ⌊λ r K⌋₊] ≤ (mediumCutConstB λ σ K) ^ r`.
3. **Medium-cut sum vanishing**: `SimpleGraph.tendsto_keySize_atTop_of_linear_pool`, `SimpleGraph.tendsto_medium_cut_connected_sum_zero`, `SimpleGraph.tendsto_medium_cut_keyUnion_sum_zero`, and `SimpleGraph.tendsto_medium_cuts_sum_zero`.

**Main declarations**

- `SimpleGraph.mediumCutConstC`, `SimpleGraph.mediumCutConstB`, `SimpleGraph.exists_mediumCut_param`.
- `SimpleGraph.medium_cut_keyUnion_le_pow`.
- `SimpleGraph.tendsto_keySize_atTop_of_linear_pool`, `SimpleGraph.tendsto_medium_cut_connected_sum_zero`, `SimpleGraph.tendsto_medium_cut_keyUnion_sum_zero`, `SimpleGraph.tendsto_medium_cuts_sum_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for medium-range geometric envelopes and cut-probability asymptotics in random key graphs. (8 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Bloznelis 2013)

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*; [Bloznelis 2013](https://doi.org/10.1214/12-aap874), *Degree and clustering coefficient in sparse random intersection graphs*


### Binomial-Ratio Bounds, Edge-Probability Asymptotics, and Scaling Reduction

`PaperLib.Probability.RandomKeyGraph.RatioAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/RatioAsymptotics.lean) · 16 public theorems · 4 definitions · 702 lines

Flags: 1 formalization caveat

This module develops the combinatorial binomial-ratio estimates, asymptotic edge-probability equivalences, and strong-admissibility truncation reduction for uniform random key graphs:

1. **Falling-factorial binomial-ratio inequalities** (`SimpleGraph.choose_sub_div_choose_bounds`, `SimpleGraph.choose_div_choose_le_pow`, `SimpleGraph.choose_sub_two_mul_div_choose_le_sq`, `SimpleGraph.one_sub_keyRingDisjointProb_bounds`): proves $(1 - L / (P - K))^K \le \binom{P - L}{K} / \binom{P}{K} \le (1 - L / P)^K \le e^{-K L / P}$, subset-containment ratio upper bound $\binom{x}{K} / \binom{P}{K} \le (x / P)^K$, negative correlation $\binom{P - 2K}{K} / \binom{P}{K} \le q(K, P)^2$, and the sandwich $1 - e^{-K^2 / P} \le 1 - q(K, P) \le K^2 / (P - K)$.
2. **Key-ring scalings and asymptotic edge-probability equivalence** (`SimpleGraph.IsKeyScaling`, `SimpleGraph.keyDeviationSeq`, `SimpleGraph.IsAdmissibleKeyScaling`, `SimpleGraph.IsStronglyAdmissibleKeyScaling`, `SimpleGraph.tendsto_keyRingDisjointProb_one_iff`, `SimpleGraph.tendsto_one_sub_keyRingDisjointProb_div`): proves $q(K_n, P_n) \to 1 \iff K_n^2 / P_n \to 0$ and the asymptotic equivalence $1 - q(K_n, P_n) \sim K_n^2 / P_n$.
3. **Truncation reduction to strongly admissible scalings** (`SimpleGraph.exists_stronglyAdmissibleKeyScaling_le`): given any admissible scaling $(K_n, P_n)$ with $P_n \ge \sigma n$ ($\sigma > 0$) and $\alpha_n \to +\infty$, constructs an admissible scaling $(\tilde K_n, P_n)$ with $\tilde K_n \le K_n$, $\tilde \alpha_n \to +\infty$, and $\tilde \alpha_n = o(n)$.

**Main declarations**

- `SimpleGraph.choose_sub_div_choose_bounds`, `SimpleGraph.choose_sub_div_choose_le_exp`, `SimpleGraph.choose_div_choose_le_pow`, `SimpleGraph.choose_sub_two_mul_div_choose_le_sq`.
- `SimpleGraph.one_sub_keyRingDisjointProb_bounds`.
- `SimpleGraph.IsKeyScaling`, `SimpleGraph.keyDeviationSeq`, `SimpleGraph.IsAdmissibleKeyScaling`, `SimpleGraph.IsStronglyAdmissibleKeyScaling`.
- `SimpleGraph.tendsto_keyRingDisjointProb_one_iff`, `SimpleGraph.tendsto_one_sub_keyRingDisjointProb_div`, `SimpleGraph.eventually_one_sub_keyRingDisjointProb_bounds`.
- `SimpleGraph.exists_stronglyAdmissibleKeyScaling_le`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for binomial-ratio inequalities, edge-probability asymptotics, and admissible scaling reductions for random key graphs. (16 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Godehardt & Jaworski 2003; Bloznelis 2013)

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Godehardt & Jaworski 2003](https://doi.org/10.1007/978-3-642-55721-7_8), *Two Models of Random Intersection Graphs for Classification*; [Bloznelis 2013](https://doi.org/10.1214/12-aap874), *Degree and clustering coefficient in sparse random intersection graphs*


### Combinatorial Inequalities and Small-Range Cut Asymptotics in Random Key Graphs

`PaperLib.Probability.RandomKeyGraph.SmallCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/SmallCuts.lean) · 10 public theorems · 1 definitions · 697 lines

Flags: 1 formalization caveat

This module establishes elementary binomial and convexity estimates together with the asymptotic vanishing of small-component (`2 ≤ r ≤ R`) cut sums and divergence of the cutoff sequence `keyCutCutoff` for strongly admissible random key graph scalings:

1. **Elementary combinatorial and convexity inequalities**:
- `SimpleGraph.choose_le_exp_mul_div_pow`: `n.choose r ≤ (exp 1 * n / r) ^ r` (`1 ≤ r`);
- `SimpleGraph.choose_mono_of_le_half`: unimodality `m.choose a ≤ m.choose b` (`a ≤ b ≤ m / 2`);
- `SimpleGraph.sum_choose_le_two_pow`: `∑ r ∈ s, n.choose r ≤ 2 ^ n` when `s ⊆ [0, n]`;
- `SimpleGraph.add_rpow_le_two_rpow_sub_one_mul`: `(x + y) ^ p ≤ 2 ^ (p - 1) * (x ^ p + y ^ p)` for `0 ≤ x`, `0 ≤ y`, and `1 ≤ p`.
2. **Cutoff divergence and fixed-size component limits (`2 ≤ r ≤ R`)**: `SimpleGraph.keyCutCutoff n K P = min (P / K - 1) (n / 2)` diverges to `+∞`, and both pieces of the two-piece threshold bound at `x = ⌊(1 + ε) K_n⌋₊` (`0 < ε < 1 / 2`) tend to `0` for each fixed `r ≥ 2`, yielding `SimpleGraph.tendsto_small_cuts_sum_zero`.

**Main declarations**

- `SimpleGraph.choose_le_exp_mul_div_pow`, `SimpleGraph.choose_mono_of_le_half`, `SimpleGraph.sum_choose_le_two_pow`, `SimpleGraph.add_rpow_le_two_rpow_sub_one_mul`.
- `SimpleGraph.tendsto_rpow_neg_mul_log_add_keyDeviationSeq_decay`.
- `SimpleGraph.keyCutCutoff`, `SimpleGraph.tendsto_keyCutCutoff_atTop`.
- `SimpleGraph.tendsto_fixed_cut_connected_piece_zero`, `SimpleGraph.tendsto_fixed_cut_keyUnion_piece_zero`, `SimpleGraph.tendsto_small_cuts_sum_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for key-union size bounds and small-range isolated-component union bounds in random key graphs. (10 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Karoński, Scheinerman & Singer-Cohen 1999)

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*


### Spanning-Tree Probabilities, Cut-Isolation Conditioning, and Union Bounds in Random Key Graphs

`PaperLib.Probability.RandomKeyGraph.TreeCutBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/TreeCutBounds.lean) · 27 public theorems · 6 definitions · 1,048 lines

This module develops the combinatorial and probabilistic cut machinery controlling disconnected configurations without isolated vertices in a uniform random key graph $\mathbb{K}(V, W, K)$:

1. **Key-ring unions and isolated-component events**:
- `SimpleGraph.keyUnion s ω`: union $\bigcup_{u \in s} S_u(\omega)$ of key rings across `s`;
- `SimpleGraph.inducedConnectedEvent s`: induced connectivity of `(keyRingGraph ω).induce s`;
- `SimpleGraph.cutIsolatedEvent s`: key disjointness between `s` and `V \ s`;
- `SimpleGraph.isolatedComponentEvent s`: `inducedConnectedEvent s ∩ cutIsolatedEvent s`;
- `SimpleGraph.prefixVertFinset n r`: canonical `r`-element prefix `{0, …, r - 1}` of `Fin n`.
2. **Component extraction and symmetric cut union bound**: every disconnected graph without isolated vertices on `n ≥ 2` vertices possesses a connected isolated vertex subset `s` with `2 ≤ |s| ≤ n / 2`, yielding a binomial-weighted cut union bound over `2 ≤ r ≤ n / 2`.
3. **Exact spanning-tree probability and Cayley union bound**: leaf-deletion induction proves `(randomKeyGraphMeasure U W K).real {G | T ≤ G} = (1 - q(K, |W|))^{|U| - 1}` for every tree `T`, and summing over Cayley's `|U|^{|U| - 2}` labeled spanning trees gives `(randomKeyGraphMeasure U W K).real {G | G.Connected} ≤ |U|^{|U| - 2} (1 - q(K, |W|))^{|U| - 1}`.
4. **Conditional cut-isolation and two-piece key-union decomposition**: conditioning on `(ω u)_{u ∈ s}` bounds both `ℙ[|⋃_{u ∈ s} ω u| ≤ x] ≤ |W|.choose x * (x / |W|)^{|s| * K}` and the two-piece threshold estimate splitting at `x`.

**Main declarations**

- `SimpleGraph.keyUnion`, `SimpleGraph.inducedConnectedEvent`, `SimpleGraph.cutIsolatedEvent`, `SimpleGraph.isolatedComponentEvent`, `SimpleGraph.prefixVertFinset`.
- `SimpleGraph.randomKeyGraphMeasure_real_not_connected_inter_hasNoIsolatedVertices_le`.
- `SimpleGraph.randomKeyGraphMeasure_real_tree_le`, `SimpleGraph.randomKeyGraphMeasure_real_connected_le_cayley`, `SimpleGraph.keyRingAssignmentMeasure_real_inducedConnectedEvent_le_cayley`.
- `SimpleGraph.keyRingAssignmentMeasure_real_isolatedComponentEvent_inter_le`, `SimpleGraph.keyRingAssignmentMeasure_real_card_keyUnion_le`, `SimpleGraph.keyRingAssignmentMeasure_real_isolatedComponentEvent_le_two_piece`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for Cayley spanning-tree union bounds and cut-isolation conditioning for isolated components in random key graphs. (27 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Karoński, Scheinerman & Singer-Cohen 1999)

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Godehardt & Jaworski 2003](https://doi.org/10.1007/978-3-642-55721-7_8), *Two Models of Random Intersection Graphs for Classification*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*


### Large-Range Cut Bounds and the Yağan–Makowski Connectivity Zero–One Law

`PaperLib.Probability.RandomKeyGraph.ZeroOneLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomKeyGraph/ZeroOneLaw.lean) · 11 public theorems · 1 definitions · 766 lines

Flags: 1 formalization caveat

This module completes the large-component (`keyCutCutoff n K_n P_n + 1 ≤ r ≤ n / 2`) cut estimates and assembles the full connectivity zero–one law for uniform random key graphs $\mathbb{K}(\mathrm{Fin}\,n, \mathrm{Fin}\,P_n, K_n)$:

1. **Large-range cut bounds and limits**:
- `SimpleGraph.largeCutFactor μ = √μ * (exp 1 / μ) ^ μ` and parameter existence `SimpleGraph.exists_largeCut_param`;
- `SimpleGraph.large_cut_keyUnion_sum_le`: uniform exponential bound `≤ (2 * exp (-K^2 / (2 P))) ^ n * (largeCutFactor μ) ^ P`;
- `SimpleGraph.tendsto_large_cut_keyUnion_sum_zero`, `SimpleGraph.tendsto_large_cut_connected_sum_zero`, and `SimpleGraph.tendsto_large_cuts_sum_zero`.
2. **Connectivity zero–one laws**:
- `SimpleGraph.tendsto_not_connected_inter_hasNoIsolatedVertices_zero`: vanishing of `ℙ[¬ Connected ∧ HasNoIsolatedVertices]` for strongly admissible scalings with `α_n → +∞` and `P_n ≥ σ * n`;
- `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_one` and `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_zero_one`: the **Yağan–Makowski Connectivity Zero–One Law**;
- `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_one_key`: single-key (`K = 1`) connectivity dichotomy;
- `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_blackburn_gerke`: multiplicative threshold corollary when `n K_n^2 / (P_n log n) → c ≠ 1`.

**Main declarations**

- `SimpleGraph.largeCutFactor`, `SimpleGraph.exists_largeCut_param`, `SimpleGraph.large_cut_keyUnion_sum_le`.
- `SimpleGraph.tendsto_large_cut_keyUnion_sum_zero`, `SimpleGraph.tendsto_large_cut_connected_sum_zero`, `SimpleGraph.tendsto_large_cuts_sum_zero`.
- `SimpleGraph.tendsto_not_connected_inter_hasNoIsolatedVertices_zero`.
- `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_one`, `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_zero_one`, `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_one_key`, `SimpleGraph.tendsto_randomKeyGraphMeasure_connected_blackburn_gerke`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and theorems for large-cut decay bounds and the connectivity zero-one law for random key graphs. (11 declarations; Yağan & Makowski 2008; Rybarczyk 2011; Karoński, Scheinerman & Singer-Cohen 1999; Bloznelis 2013)

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Yağan & Makowski 2008](https://doi.org/10.1109/isit.2008.4595045), *On the random graph induced by a random key predistribution scheme under full visibility*; [Rybarczyk 2011](https://doi.org/10.1016/j.disc.2011.05.029), *Diameter, connectivity, and phase transition of the uniform random intersection graph*; [Karoński, Scheinerman & Singer-Cohen 1999](https://doi.org/10.1017/s0963548398003459), *On Random Intersection Graphs: The Subgraph Problem*; [Bloznelis 2013](https://doi.org/10.1214/12-aap874), *Degree and clustering coefficient in sparse random intersection graphs*


