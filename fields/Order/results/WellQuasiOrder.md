# Well Quasi Order

Area `PaperLib.Order.WellQuasiOrder` of DeepMind's PaperLib: 16 modules, 798 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | Good and Bad Sequences, Closure Operations, and Nash-Williams Minimal Bad Sequences |
| `DimensionPolynomial` | 57 | Partitioned Dickson–Kolchin–KLMP Dimension Polynomials |
| `ForbiddenBasis` | 41 | Minimal Obstructions and Robertson–Seymour Forbidden Bases |
| `Higman` | 57 | Dominated Subwords, Injective Word Domination, and Higman's Lemma |
| `Kruskal` | 61 | Finite Labeled Rose Trees and Kruskal's Tree Theorem |
| `KruskalTerm` | 35 | Higman Word Posets, Schmidt's Maximal Order Type Bound, and Ranked Kruskal Terms |
| `MaximalOrderAlgebra` | 4 | Maximal Order Types under Disjoint Sums and Cartesian Products |
| `MaximalOrderType` | 42 | Maximal Order Types of Well-Quasi-Orders and the De Jongh–Parikh Attainment Theorem |
| `MultisetDickson` | 24 | Dickson's Lemma for Finite-Alphabet Multisets |
| `NeumannSum` | 16 | Neumann's Finite-Multiplicity Lemma for Well-Ordered Sums |
| `Normed` | 50 | Normed Well-Quasi-Orders, Powerset Extensions, Strong Reflections, and Length Functions |
| `OmegaIdeal` | 58 | Cone Removal, Dickson $\omega$-Ideal Decomposition, and Sequential Compactness |
| `OmegaVector` | 115 | Extended Natural Vectors, Downward $\omega$-Ideals, and Threshold Instantiation |
| `RadoJancar` | 69 | Infinite Dilworth, Smyth Domination, Rado's Structure, and Jančar's $\omega^2$-WQO Theorem |
| `TreeEdgeWqo` | 77 | Rooted Tree Forests, Edge Contraction, and the Geelen–Gerards–Whittle Tree Lemma |
| `TreePoset` | 55 | Kruskal Embeddings for Finite Rooted Tree Posets and Pointed Tree-Like Preorders |

### Good and Bad Sequences, Closure Operations, and Nash-Williams Minimal Bad Sequences

`PaperLib.Order.WellQuasiOrder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/Basic.lean) · 37 public theorems · 2 definitions · 424 lines

This module develops foundational sequence characterizations, functorial and finite-index closure operations, Ramsey chain extraction for arbitrary binary relations, and Nash-Williams minimal bad sequence extraction on top of `WellQuasiOrdered` and `WellQuasiOrderedLE` from `Mathlib.Order.WellQuasiOrder`:

1. **Good and bad sequences**: `Order.IsGoodSeq` for `≤`-equipped types and `Order.IsBadSeq` for arbitrary binary relations, their characterizations of `WellQuasiOrderedLE` and `WellQuasiOrdered`, behavior along strictly monotone reindexings, monotone maps, and order embeddings/isomorphisms, together with `[Nontrivial]` positive and negative witnesses on `ℕ` and `ℕᵒᵈ`.
2. **Functorial, Ramsey, product, and disjoint-union closure**: coarsening (`WellQuasiOrdered.mono`), relational pullbacks (`WellQuasiOrdered.onFun`, `RelEmbedding.wellQuasiOrdered`, `OrderEmbedding.wellQuasiOrderedLE`, `Subtype.instWellQuasiOrderedLE`), Ramsey strictly monotone chain extraction (`WellQuasiOrdered.exists_strictMono_subseq`) without reflexivity or transitivity assumptions, unconditional product and disjoint-sum closure (`WellQuasiOrdered.prod_rel`, `WellQuasiOrdered.sumLiftRel`), and `WellQuasiOrderedLE` closure for finite-factor products, `Sum`, and finite `Sigma` families.
3. **Nash-Williams minimal bad sequences**: `Order.exists_minimal_isBadSeq` along any well-founded comparison relation and its `ℕ`-valued measure specialization `Order.exists_minimal_measure_isBadSeq`.

**Main declarations**

- `Order.IsGoodSeq`, `Order.isGoodSeq_iff`, `Order.isGoodSeq_const`, `Order.IsGoodSeq.of_comp_strictMono`, `Monotone.isGoodSeq_comp`, `OrderEmbedding.isGoodSeq_comp_iff`, `OrderIso.isGoodSeq_comp_iff`, `Order.wellQuasiOrderedLE_iff_forall_isGoodSeq`, `Order.IsGoodSeq.of_wellQuasiOrderedLE`, `Order.IsGoodSeq.of_finite`, `Nat.isGoodSeq`, `Order.IsGoodSeq.of_monotone_surjective`, `Order.isGoodSeq_id_nat`, `Order.exists_nontrivial_isGoodSeq`, `Order.not_isGoodSeq_toDual_nat`, `Order.exists_nontrivial_not_isGoodSeq`, `Order.not_wellQuasiOrderedLE_orderDual_nat`: good sequences and `[Nontrivial]` witnesses.
- `Order.IsBadSeq`, `Order.isBadSeq_iff`, `Order.isBadSeq_le_iff_not_isGoodSeq`, `Order.IsBadSeq.comp_strictMono`, `Order.wellQuasiOrdered_iff_not_exists_isBadSeq`, `Order.isBadSeq_gt_id_nat`, `Order.exists_nontrivial_isBadSeq`, `Order.not_isBadSeq_le_id_nat`, `Order.exists_nontrivial_not_isBadSeq`: bad sequences and `[Nontrivial]` witnesses.
- `OrderEmbedding.wellQuasiOrderedLE`, `Subtype.instWellQuasiOrderedLE`, `WellQuasiOrdered.mono`, `WellQuasiOrdered.onFun`, `RelEmbedding.wellQuasiOrdered`: functorial and pullback closure.
- `WellQuasiOrdered.exists_strictMono_subseq`, `WellQuasiOrdered.prod_rel`, `WellQuasiOrdered.sumLiftRel`, `Order.exists_lt_fst_eq_and_snd_le_of_finite`, `Prod.isGoodSeq_of_finite_left`, `Prod.wellQuasiOrderedLE_of_finite_left`, `Prod.wellQuasiOrderedLE_of_finite_right`, `Sum.instWellQuasiOrderedLE`, `Sigma.instWellQuasiOrderedLE`: Ramsey chain extraction and product/sum/sigma closure.
- `Order.exists_minimal_isBadSeq`, `Order.exists_minimal_measure_isBadSeq`: Nash-Williams minimal bad sequence lemmas.

**Literature-linked results**

- *theorem, exact match* — Proves the characterizations of well-quasi-orders via good/bad sequences, Ramsey strictly monotone subsequence extraction, product and disjoint-union closure, and Nash-Williams minimal bad sequence extraction. (7 declarations; Nash-Williams 1963)

**Sources**: [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Kruskal 1972](https://doi.org/10.1016/0097-3165(72)90063-5), *The theory of well-quasi-ordering: A frequently discovered concept*


### Partitioned Dickson–Kolchin–KLMP Dimension Polynomials

`PaperLib.Order.WellQuasiOrder.DimensionPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/DimensionPolynomial.lean) · 57 public theorems · 10 definitions · 1,416 lines

Given finite variable and block index types `σ` and `τ` together with a partition map `part : σ → τ`, this module develops the combinatorial and algebraic theory of multivariate dimension polynomials associated to subsets `A : Set (σ → ℕ)`:

1. **Partitioned avoiding multi-indices and box counting**: for `A : Set (σ → ℕ)`, the avoiding set `Order.avoidingMultiIndices A = (upperClosure A : Set (σ → ℕ))ᶜ` is downward-closed with finite minimal obstruction basis `Order.minimalObstructions (Order.avoidingMultiIndices A)` by Dickson's lemma (`Pi.wellQuasiOrderedLE`). Inside the partitioned box `Order.boundedMultiIndices part r`, the cardinality is `∏ j, (r j + blockCard part j).choose (blockCard part j)`, and the avoiding count `Order.avoidingCount part A r` depends only on `Order.avoidingMultiIndices A` and agrees with that of any forbidden basis `F`.
2. **Explicit inclusion–exclusion dimension polynomial (`Order.dimensionPolyIE`)**: for any finite `F : Finset (σ → ℕ)`, `Order.dimensionPolyIE part F : MvPolynomial τ ℚ` is an alternating sum of products of shifted binomial polynomials, lies in `MvPolynomial.mvIntValuedInt τ`, has coordinate degree at most `Order.blockCard part j` in `X j` and total degree at most `Fintype.card σ`, and evaluates at `Nat.cast ∘ r` to `Order.avoidingCount part F r` whenever `∀ j, Order.blockSup part F j ≤ r j`.
3. **Existence, uniqueness, degree, and vanishing (`Order.dimensionPoly`, `Order.existsUnique_dimensionPoly`, `Order.dimensionPoly_spec`)**: taking `F` to be the finite antichain of minimal obstructions produces the canonical multivariate dimension polynomial `Order.dimensionPoly part A`, uniquely determined by eventual agreement with `Order.avoidingCount part A r`. Under `[Nonempty σ]`, its total degree equals `Fintype.card σ` iff `A = ∅`, and it vanishes identically iff `(0 : σ → ℕ) ∈ A`.
4. **Examples and sharpness of hypotheses**: concrete computations on `Fin 2` and `Fin 3 → Fin 2`, together with a `Fin 0` example showing that `[Nonempty σ]` cannot be dropped from the maximal-degree characterization.

**Main declarations**

- `Order.blockCard`, `Order.sum_blockCard`: block sizes of a partition `part : σ → τ`.
- `Order.avoidingMultiIndices`, `Order.finite_minimalObstructions_avoiding`: downward-closed avoiding locus and finiteness of its minimal obstruction basis.
- `Order.boundedMultiIndices`, `Order.boundedMultiIndicesEquiv`, `Order.ncard_boundedMultiIndices`: partitioned multi-index simplex box and its stars-and-bars cardinality.
- `Order.avoidingCount`, `Order.avoidingCount_eq_avoidingCount_minimalObstructions`: partitioned avoiding multi-index counting function and invariance under replacing `A` by a forbidden basis.
- `Order.blockSup`, `Order.dimensionPolyIE`, `Order.avoidingCount_eq_eval_dimensionPolyIE`: explicit inclusion–exclusion dimension polynomial for a finite forbidden basis.
- `Order.dimensionPoly`, `Order.existsUnique_dimensionPoly`, `Order.dimensionPoly_spec`: canonical existence, uniqueness, integrality, degree bounds, maximal-degree criterion, and vanishing characterization.

**Literature-linked results**

- *theorem, exact match* — Proves Dickson finiteness of minimal obstructions, integer-valuedness and degree bounds of the dimension polynomial, eventual exact agreement with avoidingCount, and uniqueness of the partitioned Dickson–Kolchin–KLMP dimension polynomial. (10 declarations; Kondratieva, Levin, Mikhalev & Pankratiev 1999)

**Sources**: [Kondratieva, Levin, Mikhalev & Pankratiev 1999](https://doi.org/10.1007/978-94-017-1257-6), *Differential and Difference Dimension Polynomials*; [Dickson 1913](https://doi.org/10.2307/2370405), *Finiteness of the Odd Perfect and Primitive Abundant Numbers with n Distinct Prime Factors*


### Minimal Obstructions and Robertson–Seymour Forbidden Bases

`PaperLib.Order.WellQuasiOrder.ForbiddenBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/ForbiddenBasis.lean) · 41 public theorems · 3 definitions · 446 lines

This module develops the order-theoretic theory of minimal obstructions and forbidden bases for subsets of preordered and partially ordered types, culminating in the Robertson–Seymour finite obstruction basis characterization in well-quasi-ordered preorders and canonical uniqueness of antichain forbidden bases in partial orders:

1. Minimal obstructions (`Order.IsMinimalObstruction`, `Order.minimalObstructions`) on types equipped with `<`, their preorder characterizations via `<` and `Minimal (· ∉ C)`, and invariance under order isomorphisms (`OrderIso.isMinimalObstruction_preimage_iff`, `OrderIso.preimage_minimalObstructions`, `OrderIso.isMinimalObstruction_image_iff`, `OrderIso.image_minimalObstructions`).
2. Forbidden bases (`Order.IsForbiddenBasis`) on types equipped with `≤`, equivalence in preorders with the complement `(upperClosure F : Set Q)ᶜ` (`Order.isForbiddenBasis_iff_eq_compl_upperClosure`), downward closure (`Order.IsForbiddenBasis.isLowerSet`), and invariance under order isomorphisms (`OrderIso.isForbiddenBasis_preimage_iff`, `OrderIso.isForbiddenBasis_image_iff`).
3. The Robertson–Seymour finite forbidden-basis theorem in well-quasi-ordered preorders (`Order.isForbiddenBasis_minimalObstructions`, `Order.finite_of_subset_minimalObstructions`, `Order.finite_minimalObstructions`, `Order.exists_finite_subset_minimalObstructions_isForbiddenBasis`, `Order.isLowerSet_iff_exists_finite_isForbiddenBasis`), canonical antichain uniqueness in partial orders (`Order.IsForbiddenBasis.eq_minimalObstructions_of_isAntichain`), and explicit `[Nontrivial]` positive and negative witnesses on `ℕ`.

**Main declarations**

- `Order.IsMinimalObstruction`, `Order.minimalObstructions`: minimal obstructions for a subset `C ⊆ Q` and the set of all minimal obstructions of `C`.
- `Order.IsForbiddenBasis`, `Order.isForbiddenBasis_iff_eq_compl_upperClosure`: forbidden bases `F ⊆ Cᶜ` characterizing membership in `C` by the absence of `x ∈ F` with `x ≤ y`, and their identification with complements of upper closures in preorders.
- `Order.isForbiddenBasis_minimalObstructions`, `Order.finite_of_subset_minimalObstructions`, `Order.finite_minimalObstructions`: minimal obstructions form a forbidden basis under `WellFoundedLT`, and pairwise non-equivalent subsets of minimal obstructions are finite under `WellQuasiOrderedLE`.
- `Order.exists_finite_subset_minimalObstructions_isForbiddenBasis`, `Order.isLowerSet_iff_exists_finite_isForbiddenBasis`: in any well-quasi-ordered preorder, a subset is a lower set if and only if it admits a finite forbidden basis (which may be chosen inside `Order.minimalObstructions C`).
- `Order.IsForbiddenBasis.eq_minimalObstructions_of_isAntichain`: in a partial order, every antichain forbidden basis for `C` equals `Order.minimalObstructions C`.

**Literature-linked results**

- *theorem, exact match* — Proves that in a well-quasi-ordered preorder, a subset is downward-closed iff it has a finite forbidden basis, the minimal obstructions form a finite forbidden basis, and in a partial order any antichain forbidden basis uniquely equals minimalObstructions. (6 declarations; Robertson & Seymour 2004)

**Sources**: [Robertson & Seymour 2004](https://doi.org/10.1016/j.jctb.2004.08.001), *Graph Minors. XX. Wagner's conjecture*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Dominated Subwords, Injective Word Domination, and Higman's Lemma

`PaperLib.Order.WellQuasiOrder.Higman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/Higman.lean) · 57 public theorems · 2 definitions · 801 lines

This module develops the scattered dominated subword relation `Order.DominatedSubword` and the injective word domination relation `Order.InjectiveWordDom` on finite words `List α` for arbitrary binary relations `r : α → α → Prop`, culminating in an unconditional proof of **Higman's Lemma** (`WellQuasiOrdered.dominatedSubword`) via Nash-Williams minimal bad sequences without reflexivity or transitivity hypotheses on `r`:

1. **Dominated subwords and injective word domination**: `Order.DominatedSubword` generated by empty, right-skip, and head-matching rules (bridged to Mathlib's `List.SublistForall₂` via `Order.dominatedSubword_iff_sublistForall₂`), `Order.InjectiveWordDom` via position embeddings `Fin u.length ↪ Fin v.length`, and `[Nontrivial]` positive, negative, and strict-separation witnesses over `(ℕ, ≤)`.
2. **Structural, functorial, and sublist properties**: boundary and head-tail recurrences, singleton characterization, length bounds and equal-length `List.Forall₂` characterization, concatenation and reversal laws, relation monotonicity, `List.map` functoriality and `RelEmbedding` reflection, and equivalence with `List.Sublist` at equality.
3. **Index-embedding characterizations and order structure**: equivalences of `Order.DominatedSubword` with `StrictMono` maps and `OrderEmbedding`s `Fin u.length ↪o Fin v.length`, comparison with `Order.InjectiveWordDom`, and lifting of `Std.Refl`, `IsTrans`, `IsPreorder`, `Std.Antisymm`, and `IsPartialOrder`.
4. **Higman's Lemma and consequences**: `WellQuasiOrdered.dominatedSubword` and `WellQuasiOrdered.sublistForall₂` for arbitrary `WellQuasiOrdered` relations, ordered-alphabet and finite-alphabet (`List.Sublist`) specializations, monotone sublist chain extraction, `WellQuasiOrdered.injectiveWordDom`, and `Order.IsGoodSeq` transfer along subword-monotone maps.

**Main declarations**

- `Order.DominatedSubword`, `Order.dominatedSubword_def`, `Order.InjectiveWordDom`, `Order.injectiveWordDom_iff`, `Order.dominatedSubword_le_nat_witness`, `Order.exists_nontrivial_dominatedSubword`, `Order.not_dominatedSubword_le_nat_witness`, `Order.exists_nontrivial_not_dominatedSubword`, `Order.injectiveWordDom_and_not_dominatedSubword_le_nat`, `Order.exists_nontrivial_injectiveWordDom`, `Order.not_injectiveWordDom_le_nat_witness`, `Order.exists_nontrivial_not_injectiveWordDom`: dominated subword and injective word domination relations with `[Nontrivial]` separation witnesses.
- `Order.dominatedSubword_nil_left`, `Order.dominatedSubword_nil_right_iff`, `Order.dominatedSubword_cons_cons_iff`, `Order.dominatedSubword_singleton_left_iff`, `Order.DominatedSubword.exists_mem_right`, `Order.DominatedSubword.length_le`, `Order.DominatedSubword.forall₂_of_length_le`, `List.Forall₂.dominatedSubword`, `Order.forall₂_iff_dominatedSubword_and_length_eq`, `Order.DominatedSubword.le_append_left`, `Order.DominatedSubword.le_append_right`, `Order.DominatedSubword.append`, `Order.dominatedSubword_append_left`, `Order.dominatedSubword_append_right`, `Order.DominatedSubword.reverse`, `Order.dominatedSubword_reverse_iff`, `Order.DominatedSubword.mono`, `Order.DominatedSubword.map`, `Order.DominatedSubword.of_map`, `Order.dominatedSubword_map_iff`, `Order.dominatedSubword_eq_iff_sublist`, `List.Sublist.dominatedSubword`, `Order.dominatedSubword_iff_sublistForall₂`, `Order.injectiveWordDom_nil_left`, `Order.injectiveWordDom_nil_right_iff`, `Order.InjectiveWordDom.length_le`, `Order.InjectiveWordDom.mono`, `Order.InjectiveWordDom.map`, `Order.injectiveWordDom_map_iff`, `Order.injectiveWordDom_ofFn_iff`: structural, functorial, and sublist API.
- `Order.dominatedSubword_iff_exists_strictMono`, `Order.dominatedSubword_iff_exists_orderEmbedding`, `Order.DominatedSubword.injectiveWordDom`, `Order.DominatedSubword.refl`, `Order.instStdReflDominatedSubword`, `Order.DominatedSubword.trans_of_mem_right`, `Order.DominatedSubword.trans`, `Order.instIsTransDominatedSubword`, `Order.instIsPreorderDominatedSubword`, `Order.DominatedSubword.antisymm`, `Order.instStdAntisymmDominatedSubword`, `Order.instIsPartialOrderDominatedSubword`, `Order.InjectiveWordDom.refl`, `Order.instStdReflInjectiveWordDom`, `Order.InjectiveWordDom.trans`, `Order.instIsTransInjectiveWordDom`, `Order.instIsPreorderInjectiveWordDom`: index-embedding equivalences and lifted relational order instances.
- `WellQuasiOrdered.dominatedSubword`, `WellQuasiOrdered.sublistForall₂`, `Order.wellQuasiOrdered_dominatedSubword_le`, `List.wellQuasiOrdered_sublist`, `List.exists_monotone_sublist_subseq`, `WellQuasiOrdered.injectiveWordDom`, `Order.wellQuasiOrdered_injectiveWordDom_le`, `WellQuasiOrdered.isGoodSeq_comp_of_dominatedSubword`: Higman's Lemma and its corollaries.

**Literature-linked results**

- *theorem, exact match* — Proves order-embedding characterizations of dominated subwords, equivalence with Mathlib's List.SublistForall₂, Higman's lemma for DominatedSubword, SublistForall₂, and InjectiveWordDom, and Higman's sublist theorem over finite alphabets. (9 declarations; Higman 1952)

**Sources**: [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*


### Finite Labeled Rose Trees and Kruskal's Tree Theorem

`PaperLib.Order.WellQuasiOrder.Kruskal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/Kruskal.lean) · 61 public theorems · 7 definitions · 703 lines

This module develops finite ordered labeled rose trees `Order.RoseTree α`, the homeomorphic tree embedding relation `Order.TreeEmbed r`, and the root-preserving tree embedding relation `Order.RootTreeEmbed r` for arbitrary binary relations `r : α → α → Prop`, culminating in an unconditional proof of **Kruskal's Tree Theorem** (`WellQuasiOrdered.treeEmbed` and `WellQuasiOrdered.rootTreeEmbed`) via Nash-Williams minimal bad sequences and Higman's Lemma without reflexivity or transitivity assumptions on `r`:

1. **Finite labeled rose trees**: `Order.RoseTree` generated inductively by `RoseTree.node`, root label and immediate child-list projections (`RoseTree.label`, `RoseTree.children`), node count (`RoseTree.size`) with positivity and strict decrease on children, functorial label maps (`RoseTree.map`), and `[Nonempty α]` nonemptiness and nontriviality instances.
2. **Homeomorphic and root-preserving tree embeddings**: `Order.TreeEmbed` generated by the immediate-child `subtree` rule and the root-matching `branch` rule over `Order.DominatedSubword (Order.TreeEmbed r)`, together with `Order.RootTreeEmbed`, one-step unfolding equivalences, and size monotonicity (`TreeEmbed.size_le`, `RootTreeEmbed.size_le`).
3. **Functoriality, order structure, and separation witnesses**: relation monotonicity, functoriality under `RoseTree.map`, `RelEmbedding` reflection (`Order.treeEmbed_map_iff`, `Order.rootTreeEmbed_map_iff`), lifting of `Std.Refl`, `IsTrans`, `IsPreorder`, `Std.Antisymm`, and `IsPartialOrder` to both `Order.TreeEmbed` and `Order.RootTreeEmbed`, and `[Nontrivial]` positive, negative, and strict-separation witnesses over `(ℕ, ≤)`.
4. **Kruskal's Tree Theorem and consequences**: `WellQuasiOrdered.treeEmbed` and `WellQuasiOrdered.rootTreeEmbed` for arbitrary `WellQuasiOrdered` relations, specializations to `WellQuasiOrderedLE` and `[Finite α]` label sets, monotone tree subsequence extraction over well-quasi-ordered preorders, and `Order.IsGoodSeq` transfer along tree-embedding-monotone maps.

**Main declarations**

- `Order.RoseTree`, `Order.RoseTree.induction_on`, `Order.RoseTree.label`, `Order.RoseTree.label_node`, `Order.RoseTree.children`, `Order.RoseTree.children_node`, `Order.RoseTree.node_label_children`, `Order.RoseTree.ext`, `Order.RoseTree.ext_iff`, `Order.RoseTree.size`, `Order.RoseTree.size_def`, `Order.RoseTree.size_node`, `Order.RoseTree.one_le_size`, `Order.RoseTree.size_pos`, `Order.RoseTree.size_ne_zero`, `Order.RoseTree.size_lt_node_of_mem`, `Order.RoseTree.size_lt_of_mem_children`, `Order.RoseTree.map`, `Order.RoseTree.map_def`, `Order.RoseTree.map_node`, `Order.RoseTree.label_map`, `Order.RoseTree.children_map`, `Order.RoseTree.size_map`, `Order.RoseTree.map_id`, `Order.RoseTree.map_id_eq`, `Order.RoseTree.map_map`, `Order.RoseTree.map_comp`, `Order.RoseTree.instInhabited`, `Order.RoseTree.instNonempty`, `Order.RoseTree.instNontrivial`: finite labeled rose trees, size, and functorial API.
- `Order.TreeEmbed`, `Order.treeEmbed_def`, `Order.RootTreeEmbed`, `Order.rootTreeEmbed_iff`, `Order.RootTreeEmbed.treeEmbed`, `Order.treeEmbed_iff`, `Order.treeEmbed_node_right_iff`, `Order.treeEmbed_node_nil_right_iff`, `Order.TreeEmbed.size_le`, `Order.RootTreeEmbed.size_le`, `Order.TreeEmbed.rootTreeEmbed_of_size_le`: homeomorphic and root-preserving tree embeddings and size monotonicity.
- `Order.TreeEmbed.mono`, `Order.RootTreeEmbed.mono`, `Order.TreeEmbed.map`, `Order.RootTreeEmbed.map`, `Order.treeEmbed_map_iff`, `Order.rootTreeEmbed_map_iff`, `Order.RootTreeEmbed.refl`, `Order.instStdReflRootTreeEmbed`, `Order.TreeEmbed.refl`, `Order.instStdReflTreeEmbed`, `Order.TreeEmbed.trans`, `Order.instIsTransTreeEmbed`, `Order.instIsPreorderTreeEmbed`, `Order.RootTreeEmbed.trans`, `Order.instIsTransRootTreeEmbed`, `Order.instIsPreorderRootTreeEmbed`, `Order.TreeEmbed.antisymm`, `Order.instStdAntisymmTreeEmbed`, `Order.instIsPartialOrderTreeEmbed`, `Order.RootTreeEmbed.antisymm`, `Order.instStdAntisymmRootTreeEmbed`, `Order.instIsPartialOrderRootTreeEmbed`, `Order.treeEmbed_le_nat_witness`, `Order.exists_nontrivial_treeEmbed`, `Order.not_treeEmbed_le_nat_witness`, `Order.exists_nontrivial_not_treeEmbed`, `Order.rootTreeEmbed_le_nat_witness`, `Order.exists_nontrivial_rootTreeEmbed`, `Order.treeEmbed_and_not_rootTreeEmbed_le_nat`, `Order.exists_nontrivial_not_rootTreeEmbed`: functoriality, lifted relational order instances, and `[Nontrivial]` separation witnesses.
- `WellQuasiOrdered.treeEmbed`, `WellQuasiOrdered.rootTreeEmbed`, `Order.wellQuasiOrdered_treeEmbed_le`, `Order.wellQuasiOrdered_rootTreeEmbed_le`, `Order.wellQuasiOrdered_treeEmbed_eq`, `Order.wellQuasiOrdered_rootTreeEmbed_eq`, `Order.exists_monotone_treeEmbed_subseq`, `Order.exists_monotone_rootTreeEmbed_subseq`, `WellQuasiOrdered.isGoodSeq_comp_of_treeEmbed`, `WellQuasiOrdered.isGoodSeq_comp_of_rootTreeEmbed`: Kruskal's Tree Theorem and its corollaries.

**Literature-linked results**

- *theorem, exact match* — Proves Kruskal's tree theorem for both homeomorphic and root-preserving tree embeddings over arbitrary well-quasi-ordered relations (and finite-alphabet equality labels), together with monotone subsequence extraction. (8 declarations; Kruskal 1960)

**Sources**: [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*


### Higman Word Posets, Schmidt's Maximal Order Type Bound, and Ranked Kruskal Terms

`PaperLib.Order.WellQuasiOrder.KruskalTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/KruskalTerm.lean) · 35 public theorems · 21 definitions · 989 lines

This module develops the order-theoretic carrier `Order.HigmanWord W` for scattered dominated subwords, proves Diana Schmidt's upper bound on the maximal order type of `Order.HigmanWord W`, and constructs ranked first-order Kruskal term algebras `Order.KruskalTerm W` together with their rose tree order embeddings and unary Higman-word decomposition under standard Lean axioms:

1. **Higman word posets (`Order.HigmanWord`)**: type wrapper over `List W` equipped with the scattered dominated subword order `Order.DominatedSubword (· ≤ ·)`, canonical list equivalence `Order.HigmanWord.ofList`, lifted `Preorder`, `PartialOrder`, and `WellQuasiOrderedLE` instances, functorial order embeddings and order isomorphisms, and exact maximal order type evaluations on empty (`1`) and singleton (`ω`) alphabets.
2. **Schmidt's maximal order type bound**: elementary transfinite and structural induction proof of `Order.maximalOrderType_higmanWord_le`, showing that for every well-quasi-ordered partially ordered set `W`, $$o(\mathrm{HigmanWord}(W)) \le \omega^{\omega^{o(W) + 1}}.$$
3. **Ranked Kruskal terms (`Order.KruskalTerm`)**: inductive term algebra over an arity-indexed family `W : Fin (n + 1) → Type u`, homeomorphic subterm-and-congruence embedding `Order.KruskalTerm.Embed`, injective order-reflecting encoding `Order.KruskalTerm.toRoseTree` into `Order.RoseTree (Σ k : Fin (n + 1), W k)`, lifted `Preorder`, `PartialOrder`, and `WellQuasiOrderedLE` instances via Kruskal's tree theorem, the unary ($n = 1$) order isomorphism `Order.kruskalTermOneOrderIso` ($T(W_0, W_1) \simeq_o \mathrm{HigmanWord}(W_1) \times W_0$), and non-vacuity and separation witnesses.

**Main declarations**

- `Order.HigmanWord`, `Order.HigmanWord.ext`, `Order.HigmanWord.ext_iff`, `Order.HigmanWord.ofList`, `Order.HigmanWord.toList_ofList`, `Order.HigmanWord.ofList_toList`, `Order.HigmanWord.ofList_symm_apply`, `Order.HigmanWord.instInhabited`, `Order.HigmanWord.instUnique`, `Order.HigmanWord.instNontrivial`, `Order.HigmanWord.instLE`, `Order.HigmanWord.le_iff_dominatedSubword`, `Order.HigmanWord.ofList_le_ofList_iff`, `Order.HigmanWord.nil_le`, `Order.HigmanWord.le_nil_iff`, `Order.HigmanWord.cons_le_cons_iff`, `Order.HigmanWord.singleton_le_iff`, `Order.HigmanWord.length_le_of_le`, `Order.HigmanWord.instPreorder`, `Order.HigmanWord.instPartialOrder`, `Order.HigmanWord.instWellQuasiOrderedLE`, `Order.HigmanWord.mapOrderEmbedding`, `Order.HigmanWord.mapOrderIso`.
- `Order.maximalOrderType_higmanWord_of_isEmpty`, `Order.maximalOrderType_higmanWord_pempty`, `Order.maximalOrderType_higmanWord_of_unique`, `Order.maximalOrderType_higmanWord_punit`, `Order.maximalOrderType_higmanWord_le`.
- `Order.KruskalTerm`, `Order.KruskalTerm.arity`, `Order.KruskalTerm.arity_app`, `Order.KruskalTerm.size`, `Order.KruskalTerm.size_app`, `Order.KruskalTerm.size_pos`, `Order.KruskalTerm.size_arg_lt`, `Order.KruskalTerm.Embed`, `Order.KruskalTerm.instLE`, `Order.KruskalTerm.le_iff_embed`, `Order.KruskalTerm.embed_app_iff`, `Order.KruskalTerm.app_le_app_iff`, `Order.KruskalTerm.app_zero_le_app_zero_iff`.
- `Order.KruskalTerm.toRoseTree`, `Order.KruskalTerm.toRoseTree_app`, `Order.KruskalTerm.toRoseTree_injective`, `Order.KruskalTerm.embed_iff_treeEmbed_toRoseTree`, `Order.KruskalTerm.le_iff_treeEmbed_toRoseTree`, `Order.KruskalTerm.toRoseTreeRelEmbedding`, `Order.KruskalTerm.instPreorder`, `Order.KruskalTerm.instPartialOrder`, `Order.KruskalTerm.instWellQuasiOrderedLE`, `Order.KruskalTerm.toRoseTreeOrderEmbedding`, `Order.KruskalTerm.pairLE`, `Order.KruskalTerm.instLEPair`, `Order.KruskalTerm.instPreorderPair`, `Order.KruskalTerm.instPartialOrderPair`, `Order.KruskalTerm.instWellQuasiOrderedLEPair`.
- `Order.kruskalTermOneOrderIso`, `Order.maximalOrderType_kruskalTerm_one`, `Order.maximalOrderType_kruskalTerm_one_le`, `Order.higmanWord_le_nat_witness`, `Order.not_higmanWord_le_nat_witness`, `Order.kruskalTerm_subterm_le_witness`, `Order.kruskalTerm_cong_le_witness`, `Order.not_kruskalTerm_le_witness`, `Order.exists_nontrivial_kruskalTerm_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves Diana Schmidt's maximal order type upper bound o(HigmanWord W) ≤ ω^{ω^{o(W)+1}}, exact evaluations on empty and singleton alphabets, order-isomorphic identification of unary Kruskal terms with Higman words, and WQO transfer via rose-tree embeddings. (7 declarations; Schmidt 2020)

**Sources**: [Schmidt 2020](https://doi.org/10.1007/978-3-030-30229-0_13), *Well-Partial Orderings and their Maximal Order Types*; [de Jongh & Parikh 1977](https://doi.org/10.1016/1385-7258(77)90067-1), *Well-partial orderings and hierarchies*; [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*


### Maximal Order Types under Disjoint Sums and Cartesian Products

`PaperLib.Order.WellQuasiOrder.MaximalOrderAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/MaximalOrderAlgebra.lean) · 4 public theorems · 7 definitions · 967 lines

This module builds on `PaperLib.Order.WellQuasiOrder.MaximalOrderType` to establish the algebraic calculus of maximal order types for well-quasi-ordered partially ordered sets under standard Lean axioms:

1. **Disjoint sums and finite indexed sums**: the De Jongh–Parikh disjoint sum theorem `Order.maximalOrderType_sum` ($o(X \oplus Y) = o(X) \# o(Y)$) and its finite indexed specialization `Order.maximalOrderType_sigma_fin`.
2. **Cartesian products and finite indexed products**: the De Jongh–Parikh Cartesian product theorem `Order.maximalOrderType_prod` ($o(X \times Y) = o(X) \otimes o(Y)$) and its finite indexed specialization `Order.maximalOrderType_pi_fin`.

**Main declarations**

- `Order.maximalOrderType_sum`, `Order.maximalOrderType_sigma_fin`, `Order.maximalOrderType_prod`, `Order.maximalOrderType_pi_fin`.

**Literature-linked results**

- *theorem, exact match* — Proves the De Jongh–Parikh disjoint-sum theorem o(X ⊕ Y) = o(X) # o(Y), Cartesian-product theorem o(X × Y) = o(X) ⊗ o(Y), and their finite indexed Sigma/Pi specializations. (4 declarations; de Jongh & Parikh 1977)

**Sources**: [de Jongh & Parikh 1977](https://doi.org/10.1016/1385-7258(77)90067-1), *Well-partial orderings and hierarchies*; [Schmidt 2020](https://doi.org/10.1007/978-3-030-30229-0_13), *Well-Partial Orderings and their Maximal Order Types*


### Maximal Order Types of Well-Quasi-Orders and the De Jongh–Parikh Attainment Theorem

`PaperLib.Order.WellQuasiOrder.MaximalOrderType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/MaximalOrderType.lean) · 42 public theorems · 7 definitions · 1,423 lines

This module develops the ordinal invariant theory of well-quasi-ordered partially ordered sets on canonical `Ordinal.{u}` and `PartialOrder` carriers under standard Lean axioms (see `PaperLib.Order.WellQuasiOrder.MaximalOrderAlgebra` and `PaperLib.Order.WellQuasiOrder.KruskalTerm` for the disjoint sum, Cartesian product, Schmidt Higman upper bound, and ranked Kruskal term results):

1. **Linear extensions and Higman's linearization characterization**: `Order.IsLinearExtension`, `Order.IsLinearExtension.typeLT`, Szpilrajn existence (`Order.exists_isLinearExtension`), extension of injective order-reflecting maps (`Order.exists_isLinearExtension_strictMono`), and the equivalence between `WellQuasiOrderedLE` and well-foundedness of all linear extensions (`Order.wellQuasiOrderedLE_iff_forall_wellFoundedLT_linearExtension`, `Order.wellQuasiOrderedLE_iff_forall_wellFoundedLT_antisymmetrization`).
2. **Maximal order types and functorial bounds**: `Order.maximalOrderType` ($o(X)$), invariance under order isomorphisms, exact evaluation on well-orders, monotonicity under injective `≤`-reflecting maps, order embeddings, and subsets, order-type bounds along monotone maps, the Carruth–Hessenberg union bound (`Ordinal.typeLT_union_le_nadd`, `Order.maximalOrderType_union_le_nadd`), finite indexed union bounds, and lower-set lexicographic gluing (`Order.exists_isLinearExtension_typeLT_eq_add_of_isLowerSet`).
3. **Hessenberg arithmetic helpers**: `Ordinal.nadd_omega0_opow_eq_add`, `Ordinal.nmul_lt_omega0_opow_omega0_opow`, and `Ordinal.lt_nadd_iff_exists`.
4. **The de Jongh–Parikh attainment theorem**: Radó–Milner chain extraction in well-quasi-orders of regular infinite cardinality (`Order.exists_isChain_card_eq_of_isRegular`), existence of a linear extension attaining $o(X)$ (`Order.exists_isLinearExtension_typeLT_eq_maximalOrderType`), cardinality equality `Order.card_maximalOrderType`, lower-set residual bounds, the residual recursion formula `Order.maximalOrderType_eq_iSup_compl_Ici`, and the leading-term lower-set decomposition `Order.exists_isLowerSet_maximalOrderType_split`.

**Main declarations**

- `Order.IsLinearExtension`, `Order.isLinearExtension_def`, `Order.isLinearExtension_iff`, `Order.IsLinearExtension.le_of_le`, `Order.IsLinearExtension.lt_of_lt`, `Order.exists_isLinearExtension`, `Order.instNonemptyIsLinearExtension`, `Order.IsLinearExtension.eq_self`.
- `Order.IsLinearExtension.wellFoundedLT`, `Order.IsLinearExtension.isWellOrder`, `Order.exists_isLinearExtension_strictMono`, `Order.wellQuasiOrderedLE_iff_forall_wellFoundedLT_linearExtension`, `Order.wellQuasiOrderedLE_iff_forall_wellFoundedLT_antisymmetrization`.
- `Order.IsLinearExtension.typeLT`, `Order.maximalOrderType`, `Order.maximalOrderType_def`, `Order.IsLinearExtension.typeLT_le_maximalOrderType`, `Order.maximalOrderType_le_iff`, `Order.lt_maximalOrderType_iff`, `Order.maximalOrderType_of_isEmpty`, `Order.maximalOrderType_eq_zero_iff`, `Order.maximalOrderType_pos_iff`, `Order.maximalOrderType_of_linearOrder`, `Order.maximalOrderType_congr`, `Order.wellQuasiOrderedLE_of_le_imp`, `Order.maximalOrderType_le_of_injective_le_imp`, `Order.maximalOrderType_le_of_orderEmbedding`, `Order.maximalOrderType_subset_le`, `Order.wellFoundedLT_of_monotone_surjective`, `Order.typeLT_le_maximalOrderType_of_monotone_surjective`, `Order.wellFoundedLT_subset_of_monotone`, `Order.typeLT_subset_le_maximalOrderType_of_monotone`, `Ordinal.typeLT_union_le_nadd`, `Order.maximalOrderType_union_le_nadd`, `Order.maximalOrderType_biUnion_finset_le_naddList`, `Order.exists_isLinearExtension_typeLT_eq_add_of_isLowerSet`.
- `Ordinal.nadd_omega0_opow_eq_add`, `Ordinal.nmul_lt_omega0_opow_omega0_opow`, `Ordinal.lt_nadd_iff_exists`.
- `Order.exists_isChain_card_eq_of_isRegular`, `Order.exists_isLinearExtension_typeLT_eq_maximalOrderType`, `Order.card_maximalOrderType`, `Order.add_maximalOrderType_compl_le_of_isLowerSet`, `Order.maximalOrderType_compl_Ici_lt`, `Order.maximalOrderType_eq_iSup_compl_Ici`, `Order.exists_isLowerSet_maximalOrderType_split`.

**Literature-linked results**

- *theorem, exact match* — Proves Szpilrajn's extension theorem and existence of strict-monotone linear extensions for injective order-reflecting maps. (2 declarations; Szpilrajn 1930)
- *theorem, exact match* — Proves Higman's linearization characterization: a partial order or preorder is well-quasi-ordered iff every linear extension is well-founded. (2 declarations; Higman 1952)
- *theorem, exact match* — Proves the Carruth–Hessenberg natural-sum union bound for well-order types and maximal order types. (3 declarations; Carruth 1942)
- *theorem, exact match* — Proves the De Jongh–Parikh attainment theorem (every WQO poset has a linear extension of order type equal to its maximal order type), the supremum identity over complements of principal upper cones, and the lower-set splitting lemma. (4 declarations; de Jongh & Parikh 1977)

**Sources**: [de Jongh & Parikh 1977](https://doi.org/10.1016/1385-7258(77)90067-1), *Well-partial orderings and hierarchies*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; [Carruth 1942](https://doi.org/10.1090/s0002-9904-1942-07649-x), *Arithmetic of ordinals with applications to the theory of ordered Abelian groups*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*


### Dickson's Lemma for Finite-Alphabet Multisets

`PaperLib.Order.WellQuasiOrder.MultisetDickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/MultisetDickson.lean) · 24 public theorems · 1 definitions · 333 lines

This module develops Dickson's Lemma and basic well-quasi-order and well-foundedness theory for `Multiset α` under the submultiset partial order `≤`:

1. **Multiplicity order embedding**: `Multiset.countOrderEmbedding` embeds `Multiset α` order-isomorphically onto its image in `α → ℕ` via `m ↦ fun a ↦ m.count a`, accompanied by its unfolding equation `Multiset.countOrderEmbedding_def`, evaluation lemma `Multiset.countOrderEmbedding_apply`, and additive compatibility (`Multiset.countOrderEmbedding_zero`, `Multiset.countOrderEmbedding_add`).
2. **Dickson's Lemma for finite alphabets**: when `[Finite α]`, `Multiset α` is well-quasi-ordered (`Multiset.wellQuasiOrderedLE`, exposed as a theorem rather than a global instance), every sequence is good (`Multiset.isGoodSeq`, `Multiset.exists_le_of_seq`) and admits a monotone subsequence (`Multiset.exists_monotone_subseq`), every infinite subset contains a strictly comparable pair (`Multiset.exists_le_of_infinite`), and every `≤`-antichain is finite (`Multiset.finite_of_isAntichain`).
3. **Minimal finite bases and upper sets**: for any `S : Set (Multiset α)`, the set of `≤`-minimal elements of `S` is an antichain (`Multiset.isAntichain_setOf_minimal`), hence finite when `[Finite α]` (`Multiset.finite_setOf_minimal`), yielding Dickson's finite minimal basis theorem (`Multiset.exists_finite_minimal_basis`, `Multiset.exists_finite_antichain_basis`) and finite generation of upper sets (`Multiset.isUpperSet_iff_exists_finset_iUnion_Ici`).
4. **Monotonicity and strict submultiset well-foundedness**: strict decrease under subtraction (`Multiset.sub_lt_self_iff`, `Multiset.sub_lt_self_of_nonempty`), additive decomposition of strict inclusion (`Multiset.lt_iff_exists_add_ne_zero`), and well-foundedness of `<` (`Multiset.strictSubmultiset_wellFounded`).
5. **Non-vacuity and sharpness witnesses**: an explicit 3-element `≤`-antichain in `Multiset (Fin 2)` (`Multiset.exists_nontrivial_dickson_antichain`), together with the infinite antichain `fun n : ℕ ↦ ({n} : Multiset ℕ)` (`Multiset.isAntichain_range_singleton_nat`, `Multiset.exists_infinite_antichain_nat`, `Multiset.not_isGoodSeq_singleton_nat`, `Multiset.not_wellQuasiOrderedLE_nat`) proving that `[Finite α]` cannot be dropped.

**Main declarations**

- `Multiset.countOrderEmbedding`, `Multiset.countOrderEmbedding_def`, `Multiset.countOrderEmbedding_apply`, `Multiset.countOrderEmbedding_zero`, `Multiset.countOrderEmbedding_add`: multiplicity order embedding into `α → ℕ` and API.
- `Multiset.wellQuasiOrderedLE`, `Multiset.isGoodSeq`, `Multiset.exists_le_of_seq`, `Multiset.exists_monotone_subseq`, `Multiset.exists_le_of_infinite`, `Multiset.finite_of_isAntichain`: Dickson's Lemma for `Multiset α` over finite alphabets.
- `Multiset.isAntichain_setOf_minimal`, `Multiset.finite_setOf_minimal`, `Multiset.exists_finite_minimal_basis`, `Multiset.exists_finite_antichain_basis`, `Multiset.isUpperSet_iff_exists_finset_iUnion_Ici`: Dickson's finite minimal basis theorem.
- `Multiset.sub_lt_self_iff`, `Multiset.sub_lt_self_of_nonempty`, `Multiset.lt_iff_exists_add_ne_zero`, `Multiset.strictSubmultiset_wellFounded`: monotonicity and well-foundedness helpers.
- `Multiset.exists_nontrivial_dickson_antichain`, `Multiset.isAntichain_range_singleton_nat`, `Multiset.exists_infinite_antichain_nat`, `Multiset.not_isGoodSeq_singleton_nat`, `Multiset.not_wellQuasiOrderedLE_nat`: finite antichain and infinite-alphabet counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves Dickson's lemma for finite-alphabet multisets (well-quasi-ordering, good sequences, monotone subsequences, finite antichains, finite minimal bases, and upper-set finite generation), well-foundedness of strict submultiset inclusion, and sharpness over infinite alphabets. (9 declarations; Dickson 1913)

**Sources**: [Dickson 1913](https://doi.org/10.2307/2370405), *Finiteness of the Odd Perfect and Primitive Abundant Numbers with n Distinct Prime Factors*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


### Neumann's Finite-Multiplicity Lemma for Well-Ordered Sums

`PaperLib.Order.WellQuasiOrder.NeumannSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/NeumannSum.lean) · 16 public theorems · 1 definitions · 341 lines

This module establishes B. H. Neumann's combinatorial finite-multiplicity theorem (1949) for additive submonoid closures and finite sum representations in ordered cancellative commutative additive monoids, together with its reverse-well-ordered dual for strictly negative subsets.

**Main results**

- `Set.eq_of_sublistForall₂_sum_eq_of_pos`, `Set.isAntichain_sublistForall₂_sum_eq_of_pos`: list-sum strict equality and antichain property under `List.SublistForall₂ (· ≤ ·)`.
- `Set.IsPWO.finite_list_sum_eq`, `Set.IsPWO.finite_multiset_sum_eq`, `Set.IsPWO.finite_finsupp_sum_eq`, `Set.IsWF.finite_list_sum_eq_of_pos`, `Set.IsWF.finite_multiset_sum_eq_of_pos`, `Set.IsWF.finite_finsupp_sum_eq_of_pos`: Neumann's finite-multiplicity theorem for partially well-ordered and well-ordered positive sets.
- `Set.PartiallyWellOrderedOn.addSubmonoid_closure_ge_of_nonpos`, `Set.WellFoundedOn.addSubmonoid_closure_gt_of_nonpos`, `Set.PartiallyWellOrderedOn.finite_list_sum_eq_of_neg`, `Set.PartiallyWellOrderedOn.finite_multiset_sum_eq_of_neg`, `Set.PartiallyWellOrderedOn.finite_finsupp_sum_eq_of_neg`, `Set.WellFoundedOn.finite_list_sum_eq_of_neg`, `Set.WellFoundedOn.finite_multiset_sum_eq_of_neg`, `Set.WellFoundedOn.finite_finsupp_sum_eq_of_neg`: reverse-well-ordered negative dual.

**Literature-linked results**

- *theorem, exact match* — Proves Neumann's finite-multiplicity lemma for ordered list sums, multiset sums, and finitely supported linear combinations over strictly positive partially well-ordered or well-founded sets, together with the reverse-well-ordered strictly negative dual. (16 declarations; Neumann 1949)

**Sources**: [Neumann 1949](https://doi.org/10.1090/s0002-9947-1949-0032593-5), *On Ordered Division Rings*


### Normed Well-Quasi-Orders, Powerset Extensions, Strong Reflections, and Length Functions

`PaperLib.Order.WellQuasiOrder.Normed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/Normed.lean) · 50 public theorems · 17 definitions · 785 lines

This module develops the general theory of normed quasi-orders (`Order.NormedQuasiOrder`), normed well-quasi-orders (`Order.IsNormedWQO`), product and disjoint-union constructions, finite majoring and minoring powerset extensions (`Order.MajoringFinset`, `Order.MinoringFinset`), order reflections and norm-decreasing strong reflections (`Order.IsReflection`, `Order.IsStrongReflection`), normed order isomorphisms (`Order.NormedOrderIso`), control functions (`Order.IsControlFunction`), finite controlled bad sequences (`Order.IsControlledBadList`), König finiteness of controlled bad sequences, and maximum bad-sequence length and norm functions (`Order.badSeqLength`, `Order.badSeqMaxNorm`).

**Main declarations**

- `Order.NormedQuasiOrder`, `Order.IsNormedWQO`: preorders equipped with a proper natural-valued norm whose sublevel sets `{q | norm q ≤ n}` are all finite, and their well-quasi-ordered specialization.
- `Nat.instNormedQuasiOrder`, `Prod.instNormedQuasiOrder`, `Pi.instNormedQuasiOrder`, `Sum.instNormedQuasiOrder`, `Sigma.instNormedQuasiOrder`: standard natural, $\ell^\infty$-product, and disjoint-union normed quasi-order instances, together with `WellQuasiOrderedLE` preservation (including Dickson's lemma `Pi.instWellQuasiOrderedLE`).
- `Order.MajoringFinset`, `Order.MinoringFinset`, `Order.powerNorm`: finite powerset extensions under the Hoare majoring order ($B \subseteq {\downarrow} C$) and Smyth minoring order ($C \subseteq {\uparrow} B$) equipped with the maximum-cardinality-and-element norm, together with well-quasi-ordering of `Order.MajoringFinset` via Higman's lemma and disjoint-sum preservation for `Order.MinoringFinset`.
- `Order.IsReflection`, `Order.IsStrongReflection`, `Order.NormedOrderIso`: order-reflecting maps, norm-decreasing strong reflections, and norm-preserving order isomorphisms, with functorial lifting across products, sums, majoring finsets, and minoring finsets.
- `Order.IsControlFunction`, `Order.IsBadList`, `Order.IsControlledBadList`, `Order.badSeqLength`, `Order.badSeqMaxNorm`: $(f, t)$-controlled finite bad sequences, König finiteness `Order.finite_isControlledBadList`, exact evaluation `Order.badSeqLength_nat` on $\mathbb{N}$, norm bound `Order.badSeqMaxNorm_le_iterate`, and length monotonicity under strong reflections `Order.IsStrongReflection.badSeqLength_le`.

**Literature-linked results**

- *theorem, exact match* — Proves closure of normed WQOs under products, finite Pis, majoring powersets, and reflections, König finiteness of controlled bad lists, attainment and monotonicity of the bad-sequence length function, and strong-reflection length comparison. (10 declarations; Schmitz & Schnoebelen 2011)

**Sources**: [Schmitz & Schnoebelen 2011](https://doi.org/10.1007/978-3-642-22012-8_35), *Multiply-Recursive Upper Bounds with Higman’s Lemma*; [Figueira, Figueira, Schmitz & Schnoebelen 2011](https://doi.org/10.1109/lics.2011.39), *Ackermannian and Primitive-Recursive Bounds with Dickson's Lemma*


### Cone Removal, Dickson $\omega$-Ideal Decomposition, and Sequential Compactness

`PaperLib.Order.WellQuasiOrder.OmegaIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/OmegaIdeal.lean) · 58 public theorems · 7 definitions · 908 lines

This module completes the theory of extended natural vectors $S \to \mathrm{WithTop}\,\mathbb{N}$ ($\mathbb{N}_\omega^S$) and downward $\omega$-ideals begun in `PaperLib.Order.WellQuasiOrder.OmegaVector`:

1. **Caps, cone removal, and fibered lower sets**: `Order.singleCoordCap`, `Order.coneDiffGenerators`, `Order.IsFirstCoordLowerSet`, `Order.IsIrredundantFiberedBasis`, upper-cone complement, cone removal, and `Order.pairwiseInfOmegaVec`.
2. **Dickson $\omega$-ideal decomposition and antichain uniqueness**: finite $\omega$-ideal decomposition on `[Finite S]`, antichain reduction on arbitrary $S$, canonical antichain uniqueness on `[Finite S]`, and $A$-fibered irredundant decompositions and uniqueness.
3. **Noetherian stabilization and sequential compactness**: finite stabilization of antitone lower-set and fibered lower-set chains, `Order.TendstoWithTopNat`, `Order.TendstoOmegaVec`, subsequence compactness of $\mathbb{N}_\omega^S$, and limit closure of lower sets.

**Main declarations**

- `Order.singleCoordCap`, `Order.coneDiffGenerators`, `Order.pairwiseInfOmegaVec`: caps $\chi_{s, k}$, cone-difference generators $\Delta(v, u)$, and meet families $B_1 \sqcap B_2$.
- `Order.IsFirstCoordLowerSet`, `Order.IsIrredundantFiberedBasis`: first-coordinate lower sets in $P \times A$ and irredundant fibered bases in $\mathbb{N}_\omega^S \times A$.
- `Order.compl_Ici_eq_biUnion_omegaIdeal_singleCoordCap`, `Order.omegaIdeal_sdiff_Ici_eq_biUnion_coneDiffGenerators`, `Order.biUnion_omegaIdeal_inter_biUnion_omegaIdeal`: cone removal and binary intersections.
- `Order.isLowerSet_iff_exists_finset_omegaIdeal`, `Order.exists_subset_isAntichain_biUnion_omegaIdeal_eq`, `Order.eq_of_isAntichain_of_biUnion_omegaIdeal_eq`, `Order.isFirstCoordLowerSet_iff_exists_finset_fiberedOmegaIdeal`, `Order.eq_of_isIrredundantFiberedBasis_of_biUnion_eq`: Dickson decomposition and uniqueness.
- `Order.exists_forall_ge_eq_iInter_of_antitone_isLowerSet`, `Order.exists_forall_ge_eq_of_antitone_isFirstCoordLowerSet`: Noetherian chain stabilization.
- `Order.TendstoWithTopNat`, `Order.TendstoOmegaVec`, `Order.exists_strictMono_tendstoWithTopNat`, `Order.exists_strictMono_tendstoOmegaVec`, `Order.TendstoOmegaVec.omegaIdeal_subset_of_isLowerSet`: sequential compactness and limits.

**Literature-linked results**

- *theorem, exact match* — Proves cone removal, Dickson's finite ω-ideal decomposition theorem and canonical antichain uniqueness for lower sets and fibered lower sets, Noetherian stabilization of antitone chains, and sequential compactness of ℕ_ω^S. (10 declarations; Finkel & Goubault-Larrecq 2020)

**Sources**: [Finkel & Goubault-Larrecq 2020](https://doi.org/10.1017/s0960129520000195), *Forward analysis for WSTS, part I: completions*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Extended Natural Vectors, Downward $\omega$-Ideals, and Threshold Instantiation

`PaperLib.Order.WellQuasiOrder.OmegaVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/OmegaVector.lean) · 115 public theorems · 15 definitions · 863 lines

This module develops the order-theoretic calculus of extended natural vectors $S \to \mathrm{WithTop}\,\mathbb{N}$ ($\mathbb{N}_\omega^S$), downward $\omega$-ideals in $\mathbb{N}^S$ and $(\mathbb{N}^S) \times A$, and uniform and partial threshold instantiation:

1. **Extended natural vectors and bounded $\mathbb{N}_\omega$-configurations**: the canonical order embedding `Order.toOmegaVec : (S → ℕ) ↪o (S → WithTop ℕ)`, infinite and finite coordinate supports (`Order.topCoords`, `Order.finCoords`), $m$-bounded extended vectors (`Order.IsBoundedOmegaVec`), and the explicit coordinatewise equivalence `Order.boundedOmegaVecEquiv` onto `S → Fin (m + 2)` yielding exact cardinality $(m + 2)^{\lvert S \rvert}$ (`Order.natCard_subtype_isBoundedOmegaVec`, `Order.card_subtype_isBoundedOmegaVec`, `Order.card_boundedOmegaVecFinset`).
2. **Downward $\omega$-ideals and threshold instantiation**: downward $\omega$-ideals `Order.omegaIdeal` in $S \to \mathbb{N}$, extended downward $\omega$-ideals `Order.extendedOmegaIdeal` in $S \to \mathrm{WithTop}\,\mathbb{N}$, fibered ideals `Order.fiberedOmegaIdeal` and `Order.fiberedExtendedOmegaIdeal`, lower-set, nonemptiness, directedness, intersection, pullback, and order-reflecting inclusion and equality theorems, uniform and partial threshold instantiation (`Order.instantiateTop`, `Order.instantiateTopOn`, `Order.maxFinCoord`), single-threshold inclusion testing at `Order.maxFinCoord v₂ + 1`, and join-irreducibility of $\omega$-ideals under finite unions.

**Main declarations**

- `Order.toOmegaVec`, `Order.topCoords`, `Order.finCoords`: canonical order embedding of `S → ℕ` into `S → WithTop ℕ` and coordinate supports of `⊤` and finite entries.
- `Order.IsBoundedOmegaVec`, `Order.boundedWithTopEquivFin`, `Order.boundedOmegaVecEquiv`, `Order.natCard_subtype_isBoundedOmegaVec`, `Order.fintypeBoundedOmegaVec`, `Order.boundedOmegaVecFinset`: $\{0, \dots, m, \omega\}$-vectors, canonical bijection with `S → Fin (m + 2)`, and exact finite enumeration of cardinality `(m + 2) ^ Nat.card S` / `(m + 2) ^ Fintype.card S`.
- `Order.omegaIdeal`, `Order.extendedOmegaIdeal`, `Order.fiberedOmegaIdeal`, `Order.fiberedExtendedOmegaIdeal`: downward $\omega$-ideals in `S → ℕ` and `S → WithTop ℕ`, together with their $A$-fibered counterparts.
- `Order.instantiateTop`, `Order.instantiateTopOn`, `Order.maxFinCoord`: uniform and subset-restricted instantiation of `⊤`-coordinates and maximum finite coordinate bound.
- `Order.omegaIdeal_subset_omegaIdeal_iff`, `Order.le_iff_instantiateTop_maxFinCoord_succ_mem`, `Order.omegaIdeal_subset_iff_instantiateTop_maxFinCoord_succ_mem`, `Order.omegaIdeal_eq_iUnion_Iic_instantiateTop`, `Order.omegaIdeal_subset_biUnion_iff`: order-reflection, single-threshold characterization, principal-cone exhaustion, and join-irreducibility of downward $\omega$-ideals.

**Literature-linked results**

- *theorem, close match* — Proves exact cardinality (m + 2)^|S| of m-bounded ω-vectors, order-reflection and directedness of ω-ideals, and threshold-instantiation criteria for inclusion and order comparison of ω-ideals. (8 declarations; Finkel & Goubault-Larrecq 2020)

**Sources**: [Finkel & Goubault-Larrecq 2020](https://doi.org/10.1017/s0960129520000195), *Forward analysis for WSTS, part I: completions*; [Finkel & Goubault-Larrecq 2012](https://doi.org/10.2168/lmcs-8(3:28)2012), *Forward Analysis for WSTS, Part II: Complete WSTS*


### Infinite Dilworth, Smyth Domination, Rado's Structure, and Jančar's $\omega^2$-WQO Theorem

`PaperLib.Order.WellQuasiOrder.RadoJancar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/RadoJancar.lean) · 69 public theorems · 8 definitions · 1,197 lines

This module develops four interconnected pillars of infinitary order and well-quasi-order theory:

1. **Infinite Dilworth's theorem**: Combining finite Dilworth chain partitions (`Finset.exists_chain_partition_of_forall_antichain_le`) with Tychonoff compactness on `P → Fin w` (discrete `Fin w`), every partial order of bounded finite antichain width `w` admits a chain coloring (`Order.exists_chain_coloring_of_forall_antichain_le`) and a finite chain partition (`Order.exists_chain_partition_of_forall_antichain_le`), yielding the exact finite-width min--max duality `Order.hasFiniteAntichainWidth_iff_exists_chain_partition` (including `w = 0`).
2. **Countability in countable WQO preorders**: Using Robertson--Seymour finite forbidden bases (`Order.isLowerSet_iff_exists_finite_isForbiddenBasis`), countable WQO preorders have only countably many lower sets, upper sets, and ideals (`Order.countable_lowerSet_of_wellQuasiOrderedLE`, `Order.countable_upperSet_of_wellQuasiOrderedLE`, `Order.countable_ideal_of_wellQuasiOrderedLE`).
3. **Smyth / upward-domination quasi-order**: `Order.SmythLE X Y` (`∀ y ∈ Y, ∃ x ∈ X, x ≤ y`) with upper-closure/complement characterizations (`Order.smythLE_iff_upperClosure_subset`, `Order.smythLE_iff_compl_upperClosure_subset`), antisymmetry on antichains (`Order.eq_of_isAntichain_of_smythLE_of_smythLE`), and embedding pullback.
4. **Rado's poset and Jančar's $\omega^2$-WQO theorem**: Rado's partial order `Order.RadoPoset` (`{(i, j) ∈ ℕ × ℕ | i < j}`), proof that `Order.RadoPoset` is WQO (`Order.wellQuasiOrderedLE_radoPoset`) yet has an infinite ideal antichain (`Order.isAntichain_radoIdeal`), `Order.IsOmegaTwoWQO`, finite ideal decomposition of lower sets (`Order.exists_finset_ideal_eq_lowerSet`), finite-tuple Infinite Ramsey (`Order.exists_strictMono_ramsey_fin`), and Jančar's four-way equivalence (`Order.tfae_isOmegaTwoWQO`).

**Main declarations**

- `Order.HasFiniteAntichainWidth`, `Order.card_le_ncard_of_chain_cover`, `Order.exists_chain_coloring_of_forall_antichain_le`, `Order.exists_chain_partition_of_forall_antichain_le`, `Order.hasFiniteAntichainWidth_iff_exists_chain_partition`
- `Order.countable_lowerSet_of_wellQuasiOrderedLE`, `Order.countable_upperSet_of_wellQuasiOrderedLE`, `Order.countable_ideal_of_wellQuasiOrderedLE`
- `Order.SmythLE`, `Order.smythLE_iff_upperClosure_subset`, `Order.smythLE_iff_compl_upperClosure_subset`, `Order.eq_of_isAntichain_of_smythLE_of_smythLE`, `OrderEmbedding.wellQuasiOrdered_smythLE`
- `Order.RadoPoset`, `Order.wellQuasiOrderedLE_radoPoset`, `Order.radoIdeal`, `Order.isAntichain_radoIdeal`, `Order.not_wellQuasiOrderedLE_ideal_radoPoset`, `Order.not_wellQuasiOrderedLE_lowerSet_radoPoset`, `Order.not_wellQuasiOrdered_smythLE_radoPoset`
- `Order.IsOmegaTwoWQO`, `OrderIso.isOmegaTwoWQO_iff`, `OrderEmbedding.isOmegaTwoWQO`, `Order.exists_finset_ideal_eq_lowerSet`, `Order.wellQuasiOrderedLE_ideal_iff_wellQuasiOrderedLE_lowerSet`, `Order.wellQuasiOrdered_smythLE_iff_wellQuasiOrderedLE_lowerSet`, `Order.exists_strictMono_ramsey_fin`, `Order.wellQuasiOrdered_smythLE_iff_isOmegaTwoWQO`, `Order.wellQuasiOrderedLE_lowerSet_iff_isOmegaTwoWQO`, `Order.tfae_isOmegaTwoWQO`

**Literature-linked results**

- *theorem, exact match* — Proves infinite Dilworth's theorem via compactness: every partial order of finite antichain width w admits a w-chain partition, establishing exact min-max duality between antichain width and chain cover size. (3 declarations; Dilworth 1950)
- *theorem, exact match* — Proves that Rado's poset is well-quasi-ordered while its ideals, lower sets, and Smyth powerset ordering fail to be well-quasi-ordered. (5 declarations; Rado 1954)
- *theorem, exact match* — Proves Jančar's theorem: a preorder is ω^2-WQO iff its Smyth powerset preorder, its lower-set poset, and its ideal poset are well-quasi-ordered (and proves finite ideal decomposition of lower sets in WQO preorders). (5 declarations; Jančar 1999)

**Sources**: [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Rado 1954](https://doi.org/10.1112/s0025579300000565), *Partial well‐ordering of sets of vectors*; [Jančar 1999](https://zbmath.org/0998.06002), *A note on well quasi-orderings for powersets*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Rooted Tree Forests, Edge Contraction, and the Geelen–Gerards–Whittle Tree Lemma

`PaperLib.Order.WellQuasiOrder.TreeEdgeWqo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/TreeEdgeWqo.lean) · 77 public theorems · 26 definitions · 1,438 lines

This module develops rooted tree forests over arbitrary element types together with an unconditional proof of the Geelen–Gerards–Whittle tree well-quasi-ordering lemma:

1. **Rooted tree forests (`Order.RootedTreeForest`)**: a partial parent map `parent : E → Option E` (where `none` designates a root) that is well-founded both upward toward roots (`wf_up`, ruling out cycles and infinite upward paths) and downward toward leaves (`wf_down`, ruling out infinite descending branches). Includes automatic finite construction (`RootedTreeForest.ofFinite`), disjoint union (`RootedTreeForest.sigma`), equivalence transport (`RootedTreeForest.congrEquiv`), child/root/ancestor relations (`IsChild`, `children`, `IsRoot`, `IsAncestor`, `IsStrictAncestor`), and well-foundedness of strict descendant chains (`wellFounded_flip_isStrictAncestor`).
2. **Edge-set deletion / contraction (`Order.RootedTreeForest.delete`)**: removing a subset `K : Set E` by walking each surviving element upward via `wf_up` (`nearestKeep`) to its nearest ancestor outside `K`, preserving both `wf_up` and `wf_down` and containing all surviving children (`children_sdiff_subset`).
3. **Constructors from finite rose trees and simple-graph trees**: path-indexed node and edge forests (`ofRoseTreeForest`, `ofRoseTreeForestEdges`) over arbitrary index types `ι → RoseTree α` with `TreeEmbed` ancestry monotonicity (`treeEmbed_of_isAncestor_ofRoseTreeForest`), together with finite simple-graph tree constructors rooted at a vertex (`ofSimpleGraphTree`, `ofSimpleGraphTreeEdges`) or at a chosen root edge (`ofSimpleGraphTreeRootEdge`).
4. **Antichain extraction and the Geelen–Gerards–Whittle tree lemma (`Order.IsAntichain`, `Order.exists_antichain_children_wqo`, `Order.lem_lem_trees`)**: every `r`-bad sequence without infinite strictly descending `r`-chains admits a pairwise incomparable `r`-antichain subsequence (`exists_strictMono_isAntichain_of_isBadSeq`); consequently, any rooted tree forest equipped with an ancestry-monotone transitive relation `r` having no infinite strictly descending sequence either is well-quasi-ordered or admits an `r`-antichain `f : ℕ → E` whose union of children `⋃ n, F.children (f n)` is well-quasi-ordered (and constant under any finite-range weight `w : E → ℕ`).
5. **Concrete examples**: an infinite well-quasi-ordered monotone rose-tree forest (`exists_wqo_roseTree_forest`) and a non-well-quasi-ordered two-level forest on `Fin 2 × ℕ` (`twoLevelForest`, `exists_nonWqo_rootedTreeForest_lem_lem_trees_witness`) realizing an antichain of roots with an infinite well-quasi-ordered family of children.

**Main declarations**

- `Order.RootedTreeForest`, `Order.RootedTreeForest.ofFinite`, `Order.RootedTreeForest.sigma`, `Order.RootedTreeForest.congrEquiv`, `Order.RootedTreeForest.IsChild`, `Order.RootedTreeForest.children`, `Order.RootedTreeForest.IsRoot`, `Order.RootedTreeForest.IsAncestor`, `Order.RootedTreeForest.IsStrictAncestor`, `Order.RootedTreeForest.wellFounded_isStrictAncestor`, `Order.RootedTreeForest.wellFounded_flip_isStrictAncestor`.
- `Order.RootedTreeForest.nearestKeep`, `Order.RootedTreeForest.delete`, `Order.RootedTreeForest.mem_children_delete_of_mem_children`, `Order.RootedTreeForest.children_sdiff_subset`.
- `Order.RoseTree.subtreeAt?`, `Order.RoseTreeForestPos`, `Order.RootedTreeForest.ofRoseTreeForest`, `Order.RootedTreeForest.treeEmbed_of_isAncestor_ofRoseTreeForest`, `Order.RoseTreeForestEdge`, `Order.RootedTreeForest.ofRoseTreeForestEdges`, `Order.RootedTreeForest.ofSimpleGraphTree`, `Order.RootedTreeForest.ofSimpleGraphTreeEdges`, `Order.RootedTreeForest.ofSimpleGraphTreeRootEdge`.
- `Order.IsAntichain`, `Order.exists_strictMono_isAntichain_of_isBadSeq`, `Order.exists_strictMono_isAntichain_of_wellFounded`, `Order.exists_antichain_children_wqo`, `Order.lem_lem_trees`, `Order.lem_lem_trees_of_bdd`, `Order.lem_lem_trees_of_finite_image`.
- `Order.monotoneRoseTreeFamily`, `Order.monotoneRoseTreeForest_wellQuasiOrdered`, `Order.exists_wqo_roseTree_forest`, `Order.twoLevelForest`, `Order.twoLevelRel`, `Order.twoLevelWeight`, `Order.exists_nonWqo_rootedTreeForest_lem_lem_trees_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves the Geelen–Gerards–Whittle (2002) tree well-quasi-ordering lemma (lem_lem_trees) and its bounded and finite-image specializations, together with rose-tree forest WQO and sharpness witnesses. (6 declarations; Geelen, Gerards & Whittle 2002)

**Sources**: [Geelen, Gerards & Whittle 2002](https://doi.org/10.1006/jctb.2001.2082), *Branch-Width and Well-Quasi-Ordering in Matroids and Graphs*; [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*


### Kruskal Embeddings for Finite Rooted Tree Posets and Pointed Tree-Like Preorders

`PaperLib.Order.WellQuasiOrder.TreePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellQuasiOrder/TreePoset.lean) · 55 public theorems · 7 definitions · 849 lines

This module transfers Kruskal's Tree Theorem from ordered syntax trees (`Order.RoseTree`) to abstract finite rooted tree posets (`PartialOrder P`, `OrderBot P`, `Finite P`, `Order.IsForestPoset P`) and finite pointed tree-like preorders (`Preorder W`, `Finite W`, `Order.IsForestPoset W` with a least root `w₀`), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Immediate-cover upper cones, cardinality decrease, and antisymmetrization**: hereditary forest structure on principal upper cones `Set.Ici u` (`Order.IsForestPoset.Ici`), uniqueness and pairwise disjointness of upper cones over immediate covers `a ⋖ u` (`Order.IsForestPoset.eq_of_covBy_of_le`, `Order.IsForestPoset.disjoint_Ici_of_covBy`, `Order.IsForestPoset.pairwiseDisjoint_Ici_covBy`), unique immediate-cover ancestors and non-bottom cone partition in finite forest posets (`Order.IsForestPoset.existsUnique_covBy_le_of_lt`, `Order.IsForestPoset.botCover`, `Order.IsForestPoset.setOf_ne_bot_eq_biUnion_Ici`), strict cardinality decrease on proper upper cones (`Order.natCard_Ici_lt_of_bot_lt`, `Order.card_Ici_lt_of_bot_lt`), and equivalence of `Order.IsForestPoset` with the `Antisymmetrization` quotient on preorders (`Order.isForestPoset_antisymmetrization_iff`, `Order.antisymmetrizationOrderBot`).
2. **Cardinality-fueled rose-tree encoding and cone-glued order embeddings**: canonical immediate-cover enumeration (`Order.botCoversEquiv`), fueled and canonical rose-tree encodings (`Order.treePosetToRoseTreeAux`, `Order.treePosetToRoseTree`) with fuel stabilization and recursive unfolding (`Order.treePosetToRoseTreeAux_eq_of_natCard_le`, `Order.treePosetToRoseTree_eq_node`), and root-preserving cone-glued maps and order embeddings (`Order.coneGlueMap`, `Order.coneGlueOrderEmbedding`).
3. **Order-embedding reconstruction and Kruskal's theorem for finite rooted tree posets**: order-embedding reconstruction from `Order.RootTreeEmbed` and `Order.TreeEmbed` (`Order.exists_root_orderEmbedding_of_rootTreeEmbed`, `Order.exists_orderEmbedding_of_treeEmbed`) and Kruskal's WQO theorem for sequences of labeled finite rooted tree posets (`Order.exists_orderEmbedding_bot_of_isForestPoset`, `Order.exists_orderEmbedding_bot_le_of_isForestPoset`, `Order.exists_orderEmbedding_bot_eq_of_isForestPoset`).
4. **Pointed tree-like preorder Kruskal theorem and `[Nontrivial]` witnesses**: root-preserving order-embedding extraction for infinite sequences of labeled finite pointed forest preorders (`Order.exists_root_orderEmbedding_of_isForestPoset`, `Order.exists_root_orderEmbedding_le_of_isForestPoset`, `Order.exists_root_orderEmbedding_eq_of_isForestPoset`) via antisymmetrization and injective word domination on punctured equivalence-class fibers, together with `[Nontrivial]` witnesses.

**Main definitions**

- `Order.IsForestPoset.botCover`: canonical immediate cover of `⊥` below a non-bottom element in a finite rooted tree poset.
- `Order.antisymmetrizationOrderBot`: `OrderBot` structure on `Antisymmetrization W (· ≤ ·)` induced by a least root `w₀ : W`.
- `Order.botCoversEquiv`: canonical finite enumeration of immediate covers of `⊥`.
- `Order.treePosetToRoseTreeAux`, `Order.treePosetToRoseTree`: cardinality-fueled and canonical rose-tree encodings of labeled finite rooted posets.
- `Order.coneGlueMap`, `Order.coneGlueOrderEmbedding`: root-preserving cone-glued map and order embedding assembled from an injection on immediate covers of `⊥` and upper-cone order embeddings.

**Main results**

- `Order.IsForestPoset.Ici`, `Order.IsForestPoset.pairwiseDisjoint_Ici_covBy`, `Order.IsForestPoset.existsUnique_covBy_le_of_lt`, `Order.IsForestPoset.setOf_ne_bot_eq_biUnion_Ici`, `Order.natCard_Ici_lt_of_bot_lt`, `Order.isForestPoset_antisymmetrization_iff`, `Order.toAntisymmetrization_le_of_forall_le`: upper-cone decomposition, strict cardinality decrease, and antisymmetrization of forest preorders.
- `Order.treePosetToRoseTreeAux_eq_of_natCard_le`, `Order.treePosetToRoseTree_eq_node`, `Order.coneGlueMap_le_iff`: fuel stabilization, recursive unfolding, and cone-gluing order embedding characterization.
- `Order.exists_root_orderEmbedding_of_rootTreeEmbed`, `Order.exists_orderEmbedding_of_treeEmbed`: order-embedding reconstruction from rose-tree embeddings.
- `Order.exists_orderEmbedding_bot_of_isForestPoset`, `Order.exists_orderEmbedding_bot_le_of_isForestPoset`, `Order.exists_orderEmbedding_bot_eq_of_isForestPoset`: Kruskal's WQO theorem for finite rooted tree posets.
- `Order.exists_root_orderEmbedding_of_isForestPoset`, `Order.exists_root_orderEmbedding_le_of_isForestPoset`, `Order.exists_root_orderEmbedding_eq_of_isForestPoset`: Kruskal's WQO theorem for finite pointed tree-like preorders.

**Literature-linked results**

- *theorem, close match* — Proves Kruskal's WQO theorem for finite rooted tree posets and pointed tree-like preorders (yielding order embeddings and root-preserving order embeddings from rose-tree embeddings). (8 declarations; Kruskal 1960)

**Sources**: [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*; [Laver 1976](https://doi.org/10.1017/s030500410005204x), *Well-quasi-orderings and sets of finite sequences*


