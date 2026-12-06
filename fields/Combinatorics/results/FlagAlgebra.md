# Flag Algebra

Area `PaperLib.Combinatorics.FlagAlgebra` of DeepMind's PaperLib: 8 modules, 388 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 22 | Flag Algebras: Quotient Algebra and Commutative `ℝ`-Algebra Structure |
| `Basic` | 91 | Flag Algebras: Flags, Densities, and Chain Rules |
| `Inducibility` | 61 | Pippenger--Golumbic Graph Inducibility |
| `PositiveHom` | 35 | Flag Algebras: Positive Homomorphisms, Compact Topology, and Razborov's Limit Characterization |
| `RandomExtension` | 20 | Flag Algebras: Downward Positivity, Random Extensions, and Cauchy–Schwarz |
| `SemiInducibility` | 52 | Red-Blue Graph Semi-Inducibility and Fixed-Density Profiles |
| `Sym2Reflection` | 87 | Flag Algebras: Computable `Sym2` Reflection and Rational $LDL^\top$ Certificates |
| `Unlabel` | 20 | Flag Algebras: Unlabeling Operator and Finite-Graph Averaging |

### Flag Algebras: Quotient Algebra and Commutative `ℝ`-Algebra Structure

`PaperLib.Combinatorics.FlagAlgebra.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/Algebra.lean) · 22 public theorems · 11 definitions · 1,061 lines

Algebraic formulation of Razborov's flag algebras: the formal linear space of `σ`-flags modulo chain-rule relations `FlagAlg σ`, its commutative unital `ℝ`-algebra structure `flagMul`, and finite-level injectivity `ofFlag_injective`.

**Main declarations**

- Quotient space and universal property: `FlagAlgebra.FormalFlag`, `FlagAlgebra.FormalFlagVec`, `FlagAlgebra.ofFormal`, `FlagAlgebra.flagKernelGen`, `FlagAlgebra.flagKernel`, `FlagAlgebra.FlagAlg`, `FlagAlgebra.ofFlag`, `FlagAlgebra.ofFlag_eq_sum_density`, `FlagAlgebra.FlagAlg.lift`, `FlagAlgebra.FlagAlg.lift_ofFlag`, `FlagAlgebra.FlagAlg.linearMap_ext`, `FlagAlgebra.FlagAlg.exists_rep_level`, `FlagAlgebra.FlagAlg.density_typeFlagClass`, `FlagAlgebra.ofFlag_ne_zero`, `FlagAlgebra.ofFlag_injective`.
- Commutative `ℝ`-algebra structure: `FlagAlgebra.flagMul`, `FlagAlgebra.flagMul_ofFlag`, `FlagAlgebra.flagMul_comm`, `FlagAlgebra.one_flagMul`, `FlagAlgebra.flagMul_one`, `FlagAlgebra.flagMul_assoc`, `FlagAlgebra.instCommRingFlagAlg`, `FlagAlgebra.instAlgebraFlagAlg`, `FlagAlgebra.ofFlag_mul_ofFlag`, `FlagAlgebra.instNontrivialFlagAlg`.

**Literature-linked results**

- *theorem, exact match* — Proves well-definedness, commutativity, associativity, unitality, and universal quotient properties of Razborov's flag algebra FlagAlg σ together with finite-level injectivity. (22 declarations; Razborov 2007; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Flag Algebras: Flags, Densities, and Chain Rules

`PaperLib.Combinatorics.FlagAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/Basic.lean) · 91 public theorems · 42 definitions · 1,414 lines

Flags: 2 formalization caveats

Foundational combinatorics of Razborov's flag algebras for finite simple graphs: types $\sigma$ on $\mathrm{Fin}\, k$, $\sigma$-flags and isomorphism classes $\mathcal{F}^\sigma_n$, induced subflags, subflag densities $P(F, G)$, pair densities $P(F_1, F_2; G)$, partition of unity, density and pair chain rules, and the product-versus-pair discrepancy bound.

**Main declarations**

- Types, flags, quotients, induced subflags: `FlagAlgebra.emptyType`, `FlagAlgebra.Flag`, `FlagAlgebra.Flag.ofGraph`, `FlagAlgebra.typeFlag`, `FlagAlgebra.Flag.Iso`, `FlagAlgebra.Flag.IsIso`, `FlagAlgebra.Flag.isoSetoid`, `FlagAlgebra.FlagClass`, `FlagAlgebra.typeFlagClass`, `FlagAlgebra.Flag.unlabeled`, `FlagAlgebra.Flag.induce`, `FlagAlgebra.Flag.toFlagClass`, `FlagAlgebra.Flag.induceClass`.
- Subflag matching, counts, densities, chain rule: `FlagAlgebra.Flag.Matches`, `FlagAlgebra.subflagCount`, `FlagAlgebra.subflagDensity`, `FlagAlgebra.FlagClass.densityIn`, `FlagAlgebra.FlagClass.density`, `FlagAlgebra.FlagClass.sum_density_eq_one`, `FlagAlgebra.FlagClass.density_eq_sum_mul`.
- Pair counts, densities, chain rules, discrepancy: `FlagAlgebra.disjointPairs`, `FlagAlgebra.pairCount`, `FlagAlgebra.pairDensity`, `FlagAlgebra.FlagClass.pairDensity`, `FlagAlgebra.FlagClass.pairDensity_comm`, `FlagAlgebra.FlagClass.pairDensity_typeFlag_left`, `FlagAlgebra.FlagClass.pairDensity_typeFlag_right`, `FlagAlgebra.FlagClass.pairDensity_eq_sum_mul`, `FlagAlgebra.FlagClass.abs_density_mul_sub_pairDensity_le`, `FlagAlgebra.sum_density_mul_pairDensity_succ`.
- Non-vacuity and separation witnesses ($k = 0, 1$): `FlagAlgebra.singleVertexType`, `FlagAlgebra.edgeFlagOne`, `FlagAlgebra.nonEdgeFlagOne`, `FlagAlgebra.isolatedRootFlag`, `FlagAlgebra.edgeFlagEmpty`, `FlagAlgebra.nonEdgeFlagEmpty`.

**Literature-linked results**

- *theorem, exact match* — Proves partition-of-unity identities, single-flag and pair-density chain rules, isomorphism invariance, and O(1 / |V|) product-versus-pair density discrepancy bounds. (91 declarations; Razborov 2007; Razborov 2008; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Pippenger--Golumbic Graph Inducibility

`PaperLib.Combinatorics.FlagAlgebra.Inducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/Inducibility.lean) · 61 public theorems · 8 definitions · 796 lines

Flags: 2 formalization caveats

This module develops Pippenger--Golumbic (1975) graph inducibility theory for finite simple graphs. For finite graphs `H` on `U` and `G` on `V`, `SimpleGraph.inducedSubgraphCount H G` counts the `|U|`-element subsets `S ⊆ V` with `G.induce S ≃g H`, and `SimpleGraph.inducedSubgraphDensity H G` normalizes by `|V|.choose |U|`. Double counting over `m`-element subsets gives exact averaging identities, proving `SimpleGraph.maxInducedDensity H` is antitone on `Set.Ici |U|` and hence converges to `SimpleGraph.inducibility H`. We also formalize complement invariance, `SimpleGraph.IsSelfComplementary`, asymptotic criteria, exact values for `⊤`/`⊥`, and concrete separation witnesses (`pathGraph 4`, `⊤` on `Fin 4`, and `pathGraph 3`).

**Main declarations**

- `SimpleGraph.inducedSubgraphCount`, `SimpleGraph.inducedSubgraphDensity`: induced copy count and density of `H` in `G`.
- `SimpleGraph.sum_inducedSubgraphCount_induce_powersetCard`, `SimpleGraph.sum_inducedSubgraphDensity_induce_powersetCard`, `SimpleGraph.sum_inducedSubgraphDensity_induce_fin_succ`: `m`-subset and `(n + 1)`-to-`n` averaging identities.
- `SimpleGraph.maxInducedCount`, `SimpleGraph.maxInducedDensity`, `SimpleGraph.maxInducedDensity_succ_le`, `SimpleGraph.antitoneOn_maxInducedDensity`, `SimpleGraph.inducibility`, `SimpleGraph.tendsto_maxInducedDensity_inducibility`: extremal density, Pippenger--Golumbic monotonicity, and inducibility limit.
- `SimpleGraph.inducibility_compl`, `SimpleGraph.inducibility_top`, `SimpleGraph.inducibility_bot`, `SimpleGraph.le_inducibility_of_seq`, `SimpleGraph.inducibility_le_of_eventually`: invariance, exact values, and asymptotic bounds.
- `SimpleGraph.IsSelfComplementary`, `SimpleGraph.IsSelfComplementary.inducedSubgraphDensity_compl_eq`, `SimpleGraph.isSelfComplementary_pathGraph_four`, `SimpleGraph.not_isSelfComplementary_top_fin_four`, `SimpleGraph.inducibility_pathGraph_three_le`, `SimpleGraph.inducibility_pathGraph_three_lt_one`: self-complementarity and witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves subset double-counting chain rules, monotonicity of maxInducedDensity in n, Pippenger-Golumbic limit convergence to inducibility, complement invariance, and exact inducibilities of cliques and empty graphs. (61 declarations; Pippenger & Golumbic 1975; Hatami, Hirst & Norine 2014; Brown & Sidorenko 1994; Razborov 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Pippenger & Golumbic 1975](https://doi.org/10.1016/0095-8956(75)90084-2), *The inducibility of graphs*; [Hatami, Hirst & Norine 2014](https://doi.org/10.1016/j.jctb.2014.06.005), *The inducibility of blow-up graphs*; [Brown & Sidorenko 1994](https://doi.org/10.1002/jgt.3190180610), *The inducibility of complete bipartite graphs*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*


### Flag Algebras: Positive Homomorphisms, Compact Topology, and Razborov's Limit Characterization

`PaperLib.Combinatorics.FlagAlgebra.PositiveHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/PositiveHom.lean) · 35 public theorems · 10 definitions · 974 lines

Positive algebra homomorphisms $\mathrm{Hom}^+(\mathcal{A}^\sigma, \mathbb{R})$ on Razborov's flag algebra $\mathcal{A}^\sigma$, their compact Hausdorff second-countable profile topology, Razborov's bijective correspondence between positive homomorphisms and limits of convergent $\sigma$-flag sequences, and the semantic non-negativity cone and preorder on $\mathcal{A}^\sigma$, proved under standard Lean axioms.

**Main declarations**

- Positive homomorphisms and simplex bounds: `FlagAlgebra.PositiveHom`, `FlagAlgebra.PositiveHom.instFunLike`, `FlagAlgebra.PositiveHom.instRingHomClass`, `FlagAlgebra.PositiveHom.instAlgHomClass`, `FlagAlgebra.PositiveHom.ext`, `FlagAlgebra.PositiveHom.map_ofFlag_nonneg`, `FlagAlgebra.PositiveHom.sum_map_ofFlag_eq_one`, `FlagAlgebra.PositiveHom.map_ofFlag_le_one`, `FlagAlgebra.PositiveHom.map_ofFlag_mem_Icc`.
- Compact Hausdorff second-countable topology and evaluation algebra homomorphism: `FlagAlgebra.PositiveHom.toProfile`, `FlagAlgebra.PositiveHom.toProfile_injective`, `FlagAlgebra.isClosed_range_toProfile`, `FlagAlgebra.instTopologicalSpacePositiveHom`, `FlagAlgebra.instT2SpacePositiveHom`, `FlagAlgebra.instCompactSpacePositiveHom`, `FlagAlgebra.instSecondCountableTopologyPositiveHom`, `FlagAlgebra.PositiveHom.evalAlgHom`, `FlagAlgebra.evalAlgHom_range_separatesPoints`.
- Convergent flag sequences and Razborov's characterization: `FlagAlgebra.FlagSeq`, `FlagAlgebra.FlagSeq.Increases`, `FlagAlgebra.FlagSeq.flagDensitySeq`, `FlagAlgebra.FlagSeq.ConvergesTo`, `FlagAlgebra.flagSeq_limit_mem_positiveHom`, `FlagAlgebra.positiveHom_as_flagSeq_limit`, `FlagAlgebra.exists_convergent_subseq`.
- Semantic cone, semantic preorder, and semidefinite quadratic forms: `FlagAlgebra.semanticCone`, `FlagAlgebra.instLEFlagAlg`, `FlagAlgebra.instPreorderFlagAlg`, `FlagAlgebra.ofFlag_mem_semanticCone`, `FlagAlgebra.sq_mem_semanticCone`, `FlagAlgebra.add_mem_semanticCone`, `FlagAlgebra.smul_mem_semanticCone`, `FlagAlgebra.mul_mem_semanticCone`, `FlagAlgebra.quadraticForm_mem_semanticCone`.
- Non-vacuity and separation witnesses: `FlagAlgebra.instNonemptyPositiveHom`, `FlagAlgebra.neg_one_notMem_semanticCone`, `FlagAlgebra.exists_ne_positiveHom_emptyType`.

**Literature-linked results**

- *theorem, exact match* — Proves compact Hausdorff second-countability of PositiveHom σ, Razborov's bijective correspondence between positive homomorphisms and limits of convergent σ-flag sequences, and semantic Nullstellensatz positivity. (35 declarations; Razborov 2007; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Flag Algebras: Downward Positivity, Random Extensions, and Cauchy–Schwarz

`PaperLib.Combinatorics.FlagAlgebra.RandomExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/RandomExtension.lean) · 20 public theorems · 3 definitions · 875 lines

Develops Razborov's downward unlabeling theory and random type-extension probability measures connecting $\mathcal{A}^\sigma$ to $\mathcal{A}^0$ under standard Lean axioms: Borel measurability and Bochner integrability on `PositiveHom σ`, the unlabeled type class `typeUnlabelClass σ` and degenerate vanishing, downward preservation of `semanticCone σ` (`unlabel_mem_semanticCone`, `unlabel_nonneg`, `unlabel_mono`), existence and uniqueness of Razborov's random extension measure `randomExtension σ φ₀ hσ : ProbabilityMeasure (PositiveHom σ)` via Stone–Weierstrass density and Riesz–Markov–Kakutani representation (plus `randomExtension_emptyType`), and the downward Cauchy–Schwarz inequalities (`sq_unlabel_mul_le`, `sq_unlabel_le`) with strictness and non-Dirac dispersion witnesses over `singleVertexType`.

**Main declarations**

- `FlagAlgebra.instMeasurableSpacePositiveHom`, `FlagAlgebra.instBorelSpacePositiveHom`, `FlagAlgebra.measurable_eval_positiveHom`, `FlagAlgebra.integrable_eval_positiveHom`.
- `FlagAlgebra.typeUnlabelClass`, `FlagAlgebra.unlabel_one`, `FlagAlgebra.map_unlabel_one_pos_iff`, `FlagAlgebra.map_unlabel_eq_zero_of_map_typeUnlabelClass_eq_zero`.
- `FlagAlgebra.unlabel_mem_semanticCone`, `FlagAlgebra.unlabel_nonneg`, `FlagAlgebra.unlabel_mono`.
- `FlagAlgebra.exists_probMeasure_extend_emptyType_positiveHom`, `FlagAlgebra.probMeasure_extend_unique`, `FlagAlgebra.randomExtension`, `FlagAlgebra.integral_randomExtension`, `FlagAlgebra.randomExtension_eq_of_integral_eq`, `FlagAlgebra.map_typeUnlabelClass_emptyType_pos`, `FlagAlgebra.randomExtension_emptyType`.
- `FlagAlgebra.sq_unlabel_mul_le`, `FlagAlgebra.sq_unlabel_le`, `FlagAlgebra.exists_positiveHom_strict_sq_unlabel_lt`, `FlagAlgebra.sq_unlabel_edgeFlagOne_ne`.

**Literature-linked results**

- *theorem, exact match* — Proves Borel measurability and Bochner integrability of evaluation functionals, existence and uniqueness of the random type-extension measure, downward preservation of semantic positivity, and Razborov's Cauchy-Schwarz inequality for squares. (20 declarations; Razborov 2007; Razborov 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*


### Red-Blue Graph Semi-Inducibility and Fixed-Density Profiles

`PaperLib.Combinatorics.FlagAlgebra.SemiInducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/SemiInducibility.lean) · 52 public theorems · 23 definitions · 1,245 lines

Flags: 2 formalization caveats

This module develops red-blue graph semi-inducibility and fixed-edge-density asymptotic extremal profiles for finite simple graphs. A red-blue graph `H : SimpleGraph.RedBlueGraph U` consists of two edge-disjoint simple graphs `H.red` (required adjacencies) and `H.blue` (forbidden adjacencies) on `U`. An injective map `φ : U ↪ V` is a semi-induced copy of `H` in `G : SimpleGraph V` (`SimpleGraph.IsSemiInducedCopy H G φ`) if `φ` maps `H.red`-edges to edges of `G` and `H.blue`-edges to non-edges of `G`. Normalizing the injective copy count `SimpleGraph.semiInducedCount H G` by `|V| ^ |U|` gives `SimpleGraph.semiInducedDensity H G`.

**Main declarations**

- `SimpleGraph.RedBlueGraph`, `SimpleGraph.RedBlueGraph.compl`, `SimpleGraph.RedBlueGraph.ofSimpleGraph`, `SimpleGraph.RedBlueGraph.Iso`: red-blue pattern graphs, complementation, embedding of simple graphs, and isomorphisms.
- `SimpleGraph.IsSemiInducedCopy`, `SimpleGraph.semiInducedCount`, `SimpleGraph.semiInducedDensity`: semi-induced copy predicate, injective copy count, and normalized semi-induced density with `[0, 1]` bounds, complement invariance, and isomorphism invariance.
- `SimpleGraph.edgeDensityNormalized`, `SimpleGraph.tendsto_edgeDensityNormalized_iff_two_mul_div_sq`, `SimpleGraph.tendsto_edgeDensityNormalized_iff_sum_degree`: normalized edge density and its asymptotic equivalences with `2 * |E(G)| / |V|^2` and `(∑ v, deg v) / |V|^2`.
- `SimpleGraph.IsSemiInducedGood`, `SimpleGraph.semiInducedLimit`, `SimpleGraph.semiInducedLimitSet`, `SimpleGraph.upperSemiInducibility`, `SimpleGraph.lowerSemiInducibility`: convergent graph sequences, fixed-density limit sets, nonemptiness on `[0, 1]`, and upper/lower semi-inducibility profiles.
- `SimpleGraph.redBlueStar`, `SimpleGraph.semiInducedStar21`, `SimpleGraph.semiInducedCount_star21_eq_sum`, `SimpleGraph.semiInducedCount_star21_eq_sum_int`: red-blue stars and exact cubic degree formula for `semiInducedStar21`.
- Concrete witnesses on `Fin 4`: `SimpleGraph.semiInducedCount_star21_top_fin_four`, `SimpleGraph.semiInducedCount_star21_bot_fin_four`, and `SimpleGraph.semiInducedCount_star21_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Proves [0, 1] bounds and complement/isomorphism invariance of semi-induced densities, nonemptiness of fixed-density limit sets on [0, 1], and exact cubic vertex-degree formulas for the 4-vertex (2, 1) red-blue star. (52 declarations; Pippenger & Golumbic 1975; Hatami, Hirst & Norine 2014; Lovász & Szegedy 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Pippenger & Golumbic 1975](https://doi.org/10.1016/0095-8956(75)90084-2), *The inducibility of graphs*; [Hatami, Hirst & Norine 2014](https://doi.org/10.1016/j.jctb.2014.06.005), *The inducibility of blow-up graphs*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*


### Flag Algebras: Computable `Sym2` Reflection and Rational $LDL^\top$ Certificates

`PaperLib.Combinatorics.FlagAlgebra.Sym2Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/Sym2Reflection.lean) · 87 public theorems · 43 definitions · 1,164 lines

Flags: 3 formalization caveats

Computable combinatorial reflection carriers and rational evaluators for Razborov's flag algebras on finite simple graphs, together with a rational $LDL^\top$ positive-semidefiniteness certificate bridge for `Matrix.PosSemidef`, proved under standard Lean axioms.

**Main declarations**

- Computable finite graphs in `SimpleGraph`: `SimpleGraph.Sym2Graph`, `SimpleGraph.Sym2Graph.toSimpleGraph`, `SimpleGraph.Sym2Graph.toSimpleGraph_adj`, `SimpleGraph.instDecidableRelSym2GraphAdj`, `SimpleGraph.Sym2Graph.ofSimpleGraph`, `SimpleGraph.Sym2Graph.toSimpleGraph_ofSimpleGraph`, `SimpleGraph.Sym2Graph.ofSimpleGraph_toSimpleGraph`, `SimpleGraph.Sym2Graph.equivSimpleGraph`.
- Computable $\sigma$-flags and quotients in `FlagAlgebra`: `FlagAlgebra.Sym2FlagType`, `FlagAlgebra.Sym2LabeledGraph`, `FlagAlgebra.Sym2LabeledGraph.toFlag`, `FlagAlgebra.Sym2LabeledGraph.ofFlag`, `FlagAlgebra.Sym2LabeledGraph.unlabeled`, `FlagAlgebra.Sym2LabeledGraph.induce`, `FlagAlgebra.Sym2LabeledGraph.IsIso`, `FlagAlgebra.instDecidableSym2LabeledGraphIsIso`, `FlagAlgebra.Sym2LabeledGraph.isoSetoid`, `FlagAlgebra.Sym2Flag`, `FlagAlgebra.Sym2Flag.toFlagClass`, `FlagAlgebra.Sym2Flag.toFlagClass_injective`, `FlagAlgebra.Sym2Flag.toFlagClass_surjective`, `FlagAlgebra.Sym2Flag.toFlagClassEquiv`.
- Computable rational evaluators and adequacy bridges: `FlagAlgebra.sym2SubflagCount`, `FlagAlgebra.sym2SubflagDensity`, `FlagAlgebra.subflagDensity_toFlag_eq`, `FlagAlgebra.sym2PairCount`, `FlagAlgebra.sym2PairDensity`, `FlagAlgebra.pairDensity_toFlag_eq`, `FlagAlgebra.sym2UnlabelCount`, `FlagAlgebra.sym2UnlabelProb`, `FlagAlgebra.unlabelProb_toFlag_eq`, `FlagAlgebra.Sym2Flag.density`, `FlagAlgebra.Sym2Flag.density_toFlagClass_eq`, `FlagAlgebra.Sym2Flag.pairDensity`, `FlagAlgebra.Sym2Flag.pairDensity_toFlagClass_eq`, `FlagAlgebra.Sym2Flag.unlabelProb`, `FlagAlgebra.Sym2Flag.unlabelProb_toFlagClass_eq`.
- Rational $LDL^\top$ positive-semidefiniteness certificate in `Matrix`: `Matrix.PosSemidef.of_rat_LDLt`.
- Kernel-verified non-vacuity and separation witnesses: `FlagAlgebra.emptySym2FlagType`, `FlagAlgebra.singleVertexSym2Type`, `FlagAlgebra.sym2EdgeFlagOne`, `FlagAlgebra.sym2NonEdgeFlagOne`, `FlagAlgebra.sym2IsolatedRootFlag`, `FlagAlgebra.sym2CherryFlagEmpty`, `FlagAlgebra.sym2EdgeFlagEmpty`.

**Literature-linked results**

- *theorem, close match* — Proves adequacy equivalences between computable rational Sym2 evaluators and Prop-valued SimpleGraph flag densities, together with soundness of rational LDLᵀ positive-semidefiniteness certificates. (87 declarations; Baber & Talbot 2010; Razborov 2007; Razborov 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Baber & Talbot 2010](https://doi.org/10.1017/s0963548310000222), *Hypergraphs Do Jump*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*


### Flag Algebras: Unlabeling Operator and Finite-Graph Averaging

`PaperLib.Combinatorics.FlagAlgebra.Unlabel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlagAlgebra/Unlabel.lean) · 20 public theorems · 8 definitions · 793 lines

Defines Razborov's linear unlabeling operator `unlabel : FlagAlg σ →ₗ[ℝ] FlagAlg emptyType`, its combinatorial unlabeling probability `unlabelProb`, the exact finite-graph averaging identity `unlabelProb_mul_density_eq`, and the identity law `unlabel_emptyType`.

**Main declarations**

- `FlagAlgebra.Flag.IsTypeEmbed`, `FlagAlgebra.Flag.unlabelGraph`, `FlagAlgebra.FlagClass.unlabelClass`
- `FlagAlgebra.unlabelCount`, `FlagAlgebra.unlabelCount_pos`, `FlagAlgebra.unlabelProb`, `FlagAlgebra.unlabelProb_pos`, `FlagAlgebra.FlagClass.unlabelProb`, `FlagAlgebra.FlagClass.unlabelProb_pos`, `FlagAlgebra.unlabelOfFlag`
- `FlagAlgebra.unlabelProb_mul_density_eq`, `FlagAlgebra.unlabel`, `FlagAlgebra.unlabel_ofFlag`, `FlagAlgebra.unlabel_unique`, `FlagAlgebra.unlabel_emptyType`
- `FlagAlgebra.unlabelProb_edgeFlagOne`, `FlagAlgebra.unlabelProb_nonEdgeFlagOne`, `FlagAlgebra.unlabelProb_isolatedRootFlag`

**Literature-linked results**

- *theorem, exact match* — Proves positivity and isomorphism invariance of unlabeling probabilities, well-definedness of ⟦·⟧_σ modulo chain-rule relations, the exact finite-graph averaging identity, and triviality on the empty type. (20 declarations; Razborov 2007; Razborov 2008)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Razborov 2007](https://doi.org/10.2178/jsl/1203350785), *Flag algebras*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*


