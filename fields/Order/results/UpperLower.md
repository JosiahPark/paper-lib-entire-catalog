# Upper Lower

Area `PaperLib.Order.UpperLower` of DeepMind's PaperLib: 23 modules, 1,453 public theorems, 220 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Antichain` | 121 | The Lattice of Antichains, Well-Founded Generator Duality, and Maximal Antichains |
| `AntichainPolynomial` | 61 | Univariate, Multivariate, and Fiber-Refined Antichain Polynomials of Finite Preorders |
| `CompactKernel` | 25 | Compact Topological Kernels and Chain-Upper-Bounded Kernels |
| `CompactPoset` | 138 | Compact Posets, Maximal Cones, Strict Depth, Antichain Width, and Alpha/Beta Reductions |
| `ConnectedPoset` | 17 | Schmeidler's Completeness Theorem for Connected Ordered Spaces |
| `Covering` | 32 | Covering Relations, Maximal Chains, and Composition Series of Lower Sets |
| `Decomposition` | 108 | Coproducts, Lexicographic Sums, Relative Subsets, and Series–Parallel Enumeration |
| `DesignProblem` | 55 | Monotone Co-Design Problems, Implementations, Queries, and Intervals |
| `Dilworth` | 43 | Dilworth's Chain-Partition Theorem, Antichain-Width Duality, and Hitting Sets |
| `Filtering` | 105 | Filtering Subsets and Principal Filtering Subsets |
| `FinitaryPoset` | 72 | Finitary Posets, Finite Covering Relations, and Finite Lower Sets |
| `FiniteLowerSet` | 57 | Finite Order Ideals (Finite Lower Sets) of a Poset |
| `FiniteScottTopology` | 3 | Finite Preorder Scott Topology and Alexandrov Upper Sets |
| `Functoriality` | 109 | Pullbacks, Kan Extensions, Free Completions, and Bounded Morphisms on Lower and Upper Sets |
| `HierarchicalPoset` | 45 | Hierarchical Finite Posets, Rank Bridges, and Closure Layer Decompositions |
| `InfiniteDilworth` | 25 | Infinite Dilworth Theorem via Compactness |
| `KlymPoset` | 53 | Height Layers, KLYM Posets, and Sperner Posets |
| `MaxAntichain` | 55 | Inclusion-Maximal Antichains and Behrendt's Maximal-Antichain Lattice |
| `MaxSizeAntichain` | 79 | Maximum-Sized Antichain Lattices, Koh Representation, and Irreducible Polarity |
| `NoetherianPoset` | 134 | Birkhoff Poset Ideals, Noetherian Posets, Dual Well-Quasi-Ordering, and Finite Posets |
| `PosetIdealLattice` | 43 | Complete Lattice Structure, Disjointness, Meets, and Functoriality on Birkhoff Poset Ideals |
| `PowerdomainPreorder` | 47 | Hoare and Smyth Powerdomain Preorders on Subsets of a Preordered Set |
| `UpperSetSigma` | 26 | Upper-Set $\sigma$-Algebras on Preorders and Posets |

### The Lattice of Antichains, Well-Founded Generator Duality, and Maximal Antichains

`PaperLib.Order.UpperLower.Antichain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Antichain.lean) · 121 public theorems · 15 definitions · 1,069 lines

This module develops the bundled carrier `Order.Antichain α` of antichains of an ordered type `α`, its downward domination order, its unconditional join-semilattice structure on arbitrary partially ordered sets, its completely distributive lattice structure and generator dualities with lower and upper sets under ascending and descending chain conditions, and the hull-cover characterization and Zorn extension theorem for inclusion-maximal antichains:

1. **Bundled antichains and downward domination (`\label{def:antichain-domination-order}`)** — `Order.Antichain α` packages subsets `s : Set α` satisfying `IsAntichain (· ≤ ·) s` with a `SetLike` interface, `Order.Antichain.singleton`, order-dual equivalence `Order.Antichain.dual`, and functorial transport `Order.Antichain.map` / `Order.Antichain.mapOrderIso`. On any preorder, `A ≤ B ↔ ∀ a ∈ A, ∃ b ∈ B, a ≤ b` defines a preorder with least element `⊥ = ∅` satisfying `A ≤ B ↔ (A : Set α) ⊆ lowerClosure B ↔ lowerClosure (A : Set α) ≤ lowerClosure (B : Set α)`.
2. **Unconditional poset, lower-closure embedding, join-semilattice, and infimum failure (`\label{thm:antichain-poset-and-semilattice-sup}`)** — On an arbitrary partially ordered set (with no finiteness or chain condition), downward domination is antisymmetric, `{x : α | Maximal (· ∈ lowerClosure (A : Set α)) x} = A`, `A ↦ lowerClosure (A : Set α)` forms an order embedding `Order.Antichain.lowerClosureEmbedding : Order.Antichain α ↪o LowerSet α`, and `A ⊔ B := {x : α | Maximal (· ∈ (A : Set α) ∪ B) x}` makes `Order.Antichain α` a bounded-below join-semilattice satisfying `lowerClosure (A ⊔ B : Set α) = lowerClosure A ⊔ lowerClosure B`. Without `[WellFoundedGT α]`, binary infima can fail: on the nontrivial poset `Order.Antichain.NatBelowTwo := ℕ ⊕ₗ Order.Antichain.DiscreteTwo`, the two top singletons admit no greatest lower bound (`Order.Antichain.not_exists_isGLB_natBelowTwo`).
3. **Well-founded generator dualities (`\label{thm:antichain-well-founded-duality}`)** — `LowerSet.maximalAntichain` and `UpperSet.minimalAntichain` extract maximal and minimal antichains. Under `[WellFoundedGT α]`, every lower set is the lower closure of a unique antichain, yielding `Order.Antichain.lowerClosureOrderIso : Order.Antichain α ≃o LowerSet α` and `Order.Antichain.upperSetComplOrderIso : Order.Antichain α ≃o UpperSet α` and equipping `Order.Antichain α` with a diamond-free `CompletelyDistribLattice` structure. Dually, `[WellFoundedLT α]` yields `UpperSet.minimalAntichainEquiv` and `Order.Antichain.dualUpperClosureOrderIso : (Order.Antichain αᵒᵈ)ᵒᵈ ≃o UpperSet α`. On finite posets, `Nat.card (Order.Antichain α) = Nat.card (LowerSet α) = Nat.card (UpperSet α)` (`= 6` on `Bool × Bool`).
4. **Maximal antichain hull covers and Zorn (`\label{thm:maximal-antichain-hull-cover}`)** — On any preorder, `IsMaxAntichain (· ≤ ·) s` holds iff `s` is an antichain with `(upperClosure s : Set α) ∪ lowerClosure s = univ`, and every antichain extends to a maximal antichain (`IsAntichain.exists_subset_isMaxAntichain`). On any poset, antichains are order-convex (`Order.Antichain.ordConnected`) with `(upperClosure s : Set α) ∩ lowerClosure s = s` (`IsAntichain.upperClosure_inter_lowerClosure`), witnessed on `Bool × Bool`.

**Main declarations**

- `Order.Antichain`, `Order.Antichain.singleton`, `Order.Antichain.dual`, `Order.Antichain.map`, `Order.Antichain.mapOrderIso`
- `Order.Antichain.le_iff`, `Order.Antichain.le_iff_subset_lowerClosure`, `Order.Antichain.lowerClosure_le_lowerClosure_iff`
- `Order.Antichain.maximal_mem_lowerClosure`, `Order.Antichain.lowerClosureEmbedding`, `Order.Antichain.exists_le_maximal_union`, `Order.Antichain.lowerClosure_sup`
- `Order.Antichain.DiscreteTwo`, `Order.Antichain.NatBelowTwo`, `Order.Antichain.not_exists_isGLB_natBelowTwo`
- `LowerSet.maximalAntichain`, `UpperSet.minimalAntichain`, `LowerSet.lowerClosure_maximalAntichain`, `LowerSet.maximalAntichain_lowerClosure`, `LowerSet.existsUnique_antichain_lowerClosure_eq`
- `Order.Antichain.lowerClosureOrderIso`, `Order.Antichain.upperSetComplOrderIso`
- `UpperSet.upperClosure_minimalAntichain`, `UpperSet.minimalAntichain_upperClosure`, `UpperSet.existsUnique_antichain_upperClosure_eq`, `UpperSet.minimalAntichainEquiv`, `Order.Antichain.dualUpperClosureOrderIso`
- `Order.Antichain.natCard_eq_natCard_lowerSet`, `Order.Antichain.natCard_eq_natCard_upperSet`, `Order.Antichain.natCard_bool_prod_bool`
- `isMaxAntichain_iff_upperClosure_union_lowerClosure`, `isMaxAntichain_iff_compl_upperClosure_le_lowerClosure`, `IsAntichain.exists_subset_isMaxAntichain`, `Order.Antichain.ordConnected`, `IsAntichain.upperClosure_inter_lowerClosure`, `IsMaxAntichain.boolProdOffDiag`, `IsAntichain.not_isMaxAntichain_singleton_true_false`

**Literature-linked results**

- *theorem, close match* — Unconditional join-semilattice structure on Antichain alpha, failure of binary meets without chain conditions, completely distributive lattice and generator dualities under ACC/DCC, and Zorn extension to inclusion-maximal antichains. (138 declarations; Dilworth 1950; Birkhoff 1937; Freese 1974; Grillet 1969)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Freese 1974](https://doi.org/10.1016/s0012-365x(74)80022-1), *An application of Dilworth's lattice of maximal antichains*; [Grillet 1969](https://doi.org/10.4064/fm-65-2-157-167), *Maximal chains and antichains*


### Univariate, Multivariate, and Fiber-Refined Antichain Polynomials of Finite Preorders

`PaperLib.Order.UpperLower.AntichainPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/AntichainPolynomial.lean) · 61 public theorems · 7 definitions · 991 lines

Domain-agnostic theory of antichain generating polynomials for finite preorders and partially ordered sets, built on `Order.antichainFinset` (`PaperLib.Combinatorics.OrderPolytope.Basic`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.OrderIso.antichainFinsetEquiv`: equivalence between `Order.antichainFinset P` and `Order.antichainFinset Q` induced by an order isomorphism `P ≃o Q`.
- `PaperLib.Order.antichainFinsetOrderDualEquiv`: cardinality-preserving equivalence between `Order.antichainFinset Pᵒᵈ` and `Order.antichainFinset P`.
- `PaperLib.Order.antichainPoly`: the univariate antichain generating polynomial `∑ S ∈ Order.antichainFinset P, X ^ S.card` over a semiring `R`.
- `PaperLib.Order.finProdAntichainCardEquiv`: explicit bijection between `r`-element antichains of `Fin n × Fin k` and pairs of `r`-element subsets of `Fin n` and `Fin k`.
- `PaperLib.Order.mvAntichainPoly`: the multivariate antichain polynomial `∑ S ∈ Order.antichainFinset P, ∏ p ∈ S, X p` in `MvPolynomial P R`.
- `PaperLib.Order.fiberAntichainPoly`: the `π`-fiber-refined antichain polynomial `MvPolynomial.rename π (mvAntichainPoly R P)` for a fiber map `π : P → ι`.

**Main results**

- `PaperLib.Order.posetWidth_eq_antichainWidth`, `PaperLib.Order.antichainWidth_orderDual`: equality of preorder and poset antichain widths and dual invariance.
- `PaperLib.Order.coeff_antichainPoly`, `PaperLib.Order.eval_one_antichainPoly`, `PaperLib.Order.map_antichainPoly`, `PaperLib.OrderIso.antichainPoly_eq`, `PaperLib.Order.antichainPoly_orderDual`: coefficient, evaluation, base-change, and invariance properties of `PaperLib.Order.antichainPoly`.
- `PaperLib.Order.natDegree_antichainPoly_eq_posetWidth`, `PaperLib.Order.natDegree_antichainPoly_eq_antichainWidth`, `PaperLib.Order.coeff_antichainPoly_pos`: exact degree equalities over characteristic-zero semirings and strict positivity of coefficients up to width.
- `PaperLib.Order.antichainPoly_of_isEmpty`, `PaperLib.Order.antichainPoly_of_linearOrder`, `PaperLib.Order.antichainPoly_fin`, `PaperLib.Order.antichainPoly_fin_prod`, `PaperLib.Order.card_antichainFinset_fin_prod`, `PaperLib.Order.antichainWidth_fin_prod`: closed-form evaluations for empty preorders, finite chains, and two-chain rectangular grids.
- `PaperLib.Order.fiberAntichainPoly_eq_sum_prod`, `PaperLib.Order.fiberAntichainPoly_fin_two_eq_sum`, `PaperLib.Order.aeval_const_X_mvAntichainPoly`, `PaperLib.Order.aeval_const_X_fiberAntichainPoly`, `PaperLib.OrderIso.rename_mvAntichainPoly`, `PaperLib.OrderIso.fiberAntichainPoly_eq`, `PaperLib.Order.fiberAntichainPoly_orderDual`: expansions, diagonal specializations, and isomorphism/duality invariance for multivariate and fiber-refined antichain polynomials.
- `PaperLib.Order.antichainPoly_fin_two_prod_fin_two_ne_fin_four`, `PaperLib.Order.fiberAntichainPoly_fst_fin_two_prod_fin_two`, `PaperLib.Order.natDegree_antichainPoly_zmod_two_fin_two_lt`: separation benchmarks and characteristic-zero sharpness.

**Literature-linked results**

- *theorem, close match* — Coefficient, evaluation, and degree = antichainWidth formulas for antichain polynomials, disjoint-sum multiplication, lexicographic-sum addition, and chain-product Vandermonde formulas. (61 declarations; Stanley 2012; Engel 1997; Birkhoff 1937)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Compact Topological Kernels and Chain-Upper-Bounded Kernels

`PaperLib.Order.UpperLower.CompactKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/CompactKernel.lean) · 25 public theorems · 2 definitions · 398 lines

This module establishes existence theorems for kernels of order relations and partial orders on compact topological spaces and chain-upper-bounded partially ordered sets, extending `PaperLib.Order.UpperLower.CompactPoset`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Relation-parametric maximal sets (`Order.relMaximalElements`)**: for any binary relation `r : α → α → Prop` and subset `s : Set α`, the efficient set `{x ∈ s | ∀ y ∈ s, r y x → y = x}` coincides with `Order.maximalElements s` when `r y x` is `x ≤ y` on a partial order, and satisfies the localization inclusion `relMaximalElements r (s ∩ u) ⊆ relMaximalElements r s ∩ u` for transitive relations and upward-closed sections `u = {y | r y a}`.
2. **White's compact topological kernel theorem**: on a compact subset `s` of a topological space whose upper cones `{y ∈ s | r y x}` are closed in the subspace topology of `s`, every reflexive, transitive, antisymmetric relation `r` admits an `r`-maximal element dominating any given `x ∈ s` (`Order.exists_mem_relMaximalElements_of_isCompact_subtype`, `Order.exists_mem_maximalElements_of_isCompact`). In particular, any compact topological space with closed principal upper cones (`IsClosed (Set.Ici x)`) or `[OrderClosedTopology P]` is a compact poset (`Order.isCompactPoset_of_isClosed_Ici`), and every compact subset of a product order such as `Fin m → ℝ` admits Pareto-efficient upper bounds.
3. **Zorn chain-upper-bounded kernel theorem**: on any partially ordered set `P`, if every nonempty chain inside `s : Set P` admits an upper bound in `s`, then every `x ∈ s` lies below an element of `Order.maximalElements s` (`Order.exists_mem_maximalElements_of_chain_bddAbove`, `Order.isCompactPoset_of_chain_bddAbove`).
4. **Sharpness and non-vacuity witnesses**: explicit finite and real witnesses demonstrating the necessity of reflexivity (empty relation on `Unit`), transitivity (directed `3`-cycle on `Fin 3`), antisymmetry (total relation on `Bool`), and compactness (`Set.Ico (0 : ℝ) 1`), alongside a nontrivial Pareto-efficient witness in `Fin 2 → ℝ`.

**Main definitions**

- `Order.relMaximalElements`: the set of `r`-maximal (efficient) elements of a subset `s : Set α` for a binary relation `r : α → α → Prop`.
- `Order.cycleFinThree`: reflexive directed `3`-cycle relation on `Fin 3`, witnessing sharpness of transitivity.

**Main results**

- `Order.relMaximalElements_ge_eq_maximalElements`, `Order.relMaximalElements_inter_upper_subset`, `Order.maximalElements_inter_Ici_subset`: bridge to `Order.maximalElements` and localization to upper sections.
- `Order.exists_mem_relMaximalElements_of_isCompact_subtype`, `Order.exists_mem_relMaximalElements_of_isCompact`, `Order.exists_mem_relMaximalElements_compactSpace`, `Order.exists_mem_maximalElements_of_isCompact_subtype`, `Order.exists_mem_maximalElements_of_isCompact`, `Order.exists_mem_maximalElements_of_isCompact_orderClosed`, `Order.isCompactPoset_of_isClosed_Ici`, `Order.isCompactPoset_of_orderClosedTopology`: White's compact topological kernel theorem and compact-poset specializations.
- `Order.exists_mem_maximalElements_of_chain_bddAbove`, `Order.isCompactPoset_of_chain_bddAbove`: Zorn kernel theorem for chain-upper-bounded subsets and posets.
- `Order.not_exists_mem_relMaximalElements_empty_rel`, `Order.relMaximalElements_cycle_fin_three`, `Order.relMaximalElements_total_bool`, `Order.maximalElements_Ico_real_eq_empty`, `Order.maximalElements_fin_two_triangle_witness`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Compact topological existence of relation-maximal elements, compact-poset theorems for compact spaces with closed principal upper sets or order-closed topologies, and Zorn chain-bounded kernels. (25 declarations; White 1977; Schmeidler 1971; Gierz, Hofmann, Keimel et al. 1980; Jech 2003)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [White 1977](https://doi.org/10.2307/1913288), *Kernels of Preference Structures*; [Schmeidler 1971](https://doi.org/10.2307/1913353), *A Condition for the Completeness of Partial Preference Relations*


### Compact Posets, Maximal Cones, Strict Depth, Antichain Width, and Alpha/Beta Reductions

`PaperLib.Order.UpperLower.CompactPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/CompactPoset.lean) · 138 public theorems · 21 definitions · 1,255 lines

Reusable order-theoretic infrastructure for maximal elements, maximal cones above a point, compact posets, strict point depth and antichain width bridged to `PaperLib.Order.Heyting.PosetComb`, immediate successors (`CovBy`), quotient-order $\alpha$- and $\beta$-reductions (Bezhanishvili 2006, Def. 3.1.4), and Bezhanishvili's finite factorization step for non-injective pseudo-epimorphisms.

**Main declarations**

- `Order.maximalElements`, `Order.maxElements`, `Order.maximalAbove`, `Order.IsCompactPoset`, `Order.instIsCompactPosetOfWellFoundedGT`, `Order.isCompactPoset_of_finite`, `OrderIso.isCompactPoset_iff`, `PseudoEpimorphism.map_isMax`, `PseudoEpimorphism.image_maximalAbove_subset`, `PseudoEpimorphism.image_maximalAbove`, `PseudoEpimorphism.image_maxElements`, `PseudoEpimorphism.isCompactPoset_of_surjective`.
- `Order.strictPointDepth`, `Order.strictPointDepth_add_one`, `Order.strictPointDepth_eq_sub_one`, `Order.strictPointDepth_eq_zero_iff_isMax`, `Order.posetDepth_eq_sup_strictPointDepth_add_one`, `Order.antichainWidth`, `Order.antichainWidth_le_iff`, `Order.card_le_antichainWidth`, `Order.exists_isAntichain_card_eq_antichainWidth`, `OrderIso.antichainWidth_eq`.
- `Order.immediateSucc`, `Order.mem_immediateSucc_iff_covBy`, `Order.nonempty_immediateSucc_iff_not_isMax`, `Order.immediateSucc_upperClosure_eq_Ioi`, `Order.immediateSucc_eq_iff_Ioi_eq`, `Order.immediateSucc_eq_singleton_iff`.
- `Order.IsAlphaPair`, `Order.IsBetaPair`, `Order.alphaRetract`, `Order.BetaQuot`, `Order.betaQuotMap`, `Order.IsAlphaReduction`, `Order.IsBetaReduction`, `Order.IsAlphaPair.factor`, `Order.IsBetaPair.factor`, `Order.IsAlphaPair.orderIsoOfIdentifiesPair`, `Order.IsBetaPair.orderIsoOfIdentifiesPair`, `PseudoEpimorphism.exists_alpha_or_beta_pair_of_not_injective`, `PseudoEpimorphism.exists_alpha_or_beta_pair_nonMax_of_not_injective_of_injOn_maxElements`, `Order.no_alphaPair_iff_forall_immediateSucc_nontrivial`, `Order.no_nonMax_betaPair_iff_forall_immediateSucc_ne`, `Order.forall_injective_of_injOn_maxElements_iff_no_pairs`.

**Literature-linked results**

- *theorem, close match* — Compact-poset preservation of maximal cones under pseudo-epimorphisms, strict point depth and antichain-width identities, and immediate-successor covering characterizations. (67 declarations; Bezhanishvili 2006; Davey & Priestley 2002; Dilworth 1950)
- *theorem, exact match* — Quotient partial order and universal factorization laws for alpha- and beta-reductions, and Bezhanishvili's finite factorization theorem extracting an alpha- or beta-pair in any non-injective pseudo-epimorphism. (75 declarations; Bezhanishvili 2006; Blackburn, de Rijke & Venema 2001)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Bezhanishvili 2006](https://openalex.org/W1553743666), *Lattices of intermediate and cylindric modal logics*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Schmeidler's Completeness Theorem for Connected Ordered Spaces

`PaperLib.Order.UpperLower.ConnectedPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/ConnectedPoset.lean) · 17 public theorems · 0 definitions · 482 lines

This module formalizes David Schmeidler's topological completeness theorem (1971) for preorders and partial orders on connected topological spaces: if `X` is a preconnected topological space equipped with a preorder whose principal weak cones `Set.Ici x` and `Set.Iic x` are closed and whose principal strict cones `Set.Ioi x` and `Set.Iio x` are open for every `x : X`, and if the strict relation is nonempty (`∃ a b : X, a < b`), then the preorder is total (`Std.Total (α := X) (· ≤ ·)`).

**Main results**

- `Order.Ici_union_Iic_eq_Ioi_union_Iio`: whenever `a < b` in a preorder, `Set.Ici a ∪ Set.Iic b = Set.Ioi a ∪ Set.Iio b`.
- `Order.isClopen_Ici_union_Iic`, `Order.Ici_union_Iic_eq_univ_of_lt`: for any `a < b` under the closed/open cone hypotheses on a preconnected space, `Set.Ici a ∪ Set.Iic b = Set.univ`.
- `Order.Ioi_eq_of_incomparable`, `Order.Iio_eq_of_incomparable`: incomparable elements share the exact same strict upper and strict lower cones.
- `Order.total_of_isPreconnected_of_isClosed_Ici_Iic`, `Order.total_of_preconnectedSpace_of_closedIci_closedIic`, `Order.total_of_preconnectedSpace_of_orderClosedTopology`, `Order.total_of_connectedSpace_of_closedIci_closedIic`, `Order.total_of_connectedSpace_of_orderClosedTopology`: Schmeidler's completeness theorem for spaces with `IsPreconnected (Set.univ : Set X)`, `PreconnectedSpace`, or `ConnectedSpace`, equipped with closed weak cones (`ClosedIciTopology` / `ClosedIicTopology` or `OrderClosedTopology`).
- `Order.indiscrete_or_total_of_isPreconnected_preorder`, `Order.discrete_or_total_of_isPreconnected_partialOrder`: dichotomous corollaries showing that on a preconnected space with closed weak cones and open strict cones, a preorder is either symmetric (`x ≤ y → y ≤ x`) or total, and a partial order is either trivial (`x ≤ y → x = y`) or total.
- `Order.total_real_of_schmeidler`, `Order.exists_disconnected_nonTotal_closed_open_cones`, `Order.not_isOpen_Ioi_prod_real`, `Order.exists_nonClosed_Ici_nonTotal_open_cones_real`, `Order.exists_trivial_partialOrder_real_not_total`: positive and sharpness examples showing the necessity of each hypothesis.

**Literature-linked results**

- *theorem, exact match* — Schmeidler's completeness theorem: on a preconnected space, any preorder with closed principal weak cones, open principal strict cones, and a strict comparison is total, together with sharpness counterexamples. (17 declarations; Schmeidler 1971; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Schmeidler 1971](https://doi.org/10.2307/1913353), *A Condition for the Completeness of Partial Preference Relations*


### Covering Relations, Maximal Chains, and Composition Series of Lower Sets

`PaperLib.Order.UpperLower.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Covering.lean) · 32 public theorems · 4 definitions · 423 lines

This module develops covering relations and finite-length composition series in the distributive lattice `LowerSet P` of lower sets of a partially ordered set `P`:

1. **Erasing a maximal element (`LowerSet.eraseMax`)**: for any partially ordered set `P`, lower set `I : LowerSet P`, and maximal element `t` of `I`, the difference `(I : Set P) \ {t}` forms a lower set `LowerSet.eraseMax I ht` satisfying the principal-ideal join and meet identities (`LowerSet.eraseMax_sup_Iic`, `LowerSet.eraseMax_inf_Iic`) and the unconditional covering relation `LowerSet.eraseMax_covBy`. Under `[WellFoundedGT P]` (and in particular `[Finite P]`), covering relations in `LowerSet P` are characterized precisely as deleting a maximal element (`LowerSet.covBy_iff_of_wellFoundedGT`, `LowerSet.covBy_iff`).
2. **Prefix chains and composition series of `LowerSet P`**: every linear extension `e : Fin (Fintype.card P) ≃ P` (`Order.exists_linearExtension`) of a finite poset `P` induces a strict covering chain `LowerSet.prefixChain` from `⊥` to `⊤` whose `k`-th step adjoins the maximal element `e k` (`LowerSet.maximal_apply_mem_prefixChain_succ`, `LowerSet.prefixChain_castSucc_eq_eraseMax`, `LowerSet.prefixChain_covBy`), packaged both as an existential maximal chain (`LowerSet.exists_maximalChain`) and as a `CompositionSeries (LowerSet P)` of length `Fintype.card P` (`LowerSet.prefixCompositionSeries`, `LowerSet.exists_compositionSeries`). By the Jordan–Hölder theorem on `LowerSet P`, every composition series from `⊥` to `⊤` has length `Fintype.card P` (`LowerSet.length_eq_card_of_compositionSeries`).
3. **Concrete `[Nontrivial]` witnesses**: positive covering steps, explicit length-`4` composition series, and a negative non-covering witness `¬ (⊥ : LowerSet (Bool × Bool)) ⋖ ⊤` on the nontrivial four-element diamond poset `Bool × Bool`.

**Main declarations**

- `LowerSet.eraseMax`, `LowerSet.eraseMax_def`, `LowerSet.coe_eraseMax`, `LowerSet.mem_eraseMax_iff`, `LowerSet.eraseMax_le`, `LowerSet.eraseMax_lt`: lower set obtained by deleting a maximal element from a lower set.
- `LowerSet.maximal_self_mem_Iic`, `LowerSet.eraseMax_Iic_eq_Iio`, `LowerSet.eraseMax_sup_Iic`, `LowerSet.eraseMax_inf_Iic`: principal-ideal join and meet identities for maximal-element deletion.
- `LowerSet.eraseMax_covBy`, `LowerSet.covBy_iff_of_wellFoundedGT`, `LowerSet.covBy_iff`: covering-relation characterization in `LowerSet P`.
- `LowerSet.prefixChain`, `LowerSet.prefixChain_def`, `LowerSet.mem_prefixChain_iff`, `LowerSet.prefixChain_zero`, `LowerSet.prefixChain_last`, `LowerSet.maximal_apply_mem_prefixChain_succ`, `LowerSet.prefixChain_castSucc_eq_eraseMax`, `LowerSet.prefixChain_covBy`: prefix lower-set chain attached to a linear extension.
- `LowerSet.prefixCompositionSeries`, `LowerSet.prefixCompositionSeries_def`, `LowerSet.prefixCompositionSeries_length`, `LowerSet.prefixCompositionSeries_apply`, `LowerSet.prefixCompositionSeries_head`, `LowerSet.prefixCompositionSeries_last`: `CompositionSeries (LowerSet P)` induced by a linear extension.
- `Order.exists_linearExtension`, `LowerSet.exists_maximalChain`, `LowerSet.exists_compositionSeries`, `LowerSet.length_eq_card_of_compositionSeries`: existence of linear extensions, maximal chains, and Jordan–Hölder length equality for `LowerSet P`.
- `LowerSet.natCard_boolProd`, `LowerSet.boolProd_covBy_witness`, `LowerSet.not_covBy_bot_top_boolProd`, `LowerSet.boolProd_compositionSeries_length`: concrete `[Nontrivial]` witnesses on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Characterization of covering relations in LowerSet P via singleton maximal-element differences, existence of linear extensions, and length = |P| for composition series of LowerSet P. (32 declarations; Stanley 2012; Birkhoff 1937; Davey & Priestley 2002)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Coproducts, Lexicographic Sums, Relative Subsets, and Series–Parallel Enumeration

`PaperLib.Order.UpperLower.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Decomposition.lean) · 108 public theorems · 19 definitions · 1,074 lines

Order and lattice decompositions of `LowerSet` and `UpperSet` on disjoint unions, lexicographic sums, pointed extensions, finite chains, and relative subsets, with Stanley's series–parallel enumeration formulas and the linear-order characterization of `Order.Ideal` and `Order.PFilter`.

**Main declarations**

- `LowerSet.sumOrderIso`, `UpperSet.sumOrderIso`, `LowerSet.sigmaOrderIso`, `UpperSet.sigmaOrderIso`
- `LowerSet.sumLexOrderIso`, `LowerSet.sumLexOrderIsoRight`, `UpperSet.sumLexOrderIso`, `UpperSet.sumLexOrderIsoLeft`, `LowerSet.withBotOrderIso`, `LowerSet.withTopOrderIso`, `UpperSet.withBotOrderIso`, `UpperSet.withTopOrderIso`, `LowerSet.finOrderIso`, `UpperSet.finOrderIso`
- `LowerSet.natCard_eq_natCard_upperSet`, `LowerSet.natCard_sum`, `UpperSet.natCard_sum`, `LowerSet.natCard_sigma`, `UpperSet.natCard_sigma`, `LowerSet.natCard_sumLex_add_one`, `UpperSet.natCard_sumLex_add_one`, `LowerSet.natCard_withBot`, `LowerSet.natCard_withTop`, `UpperSet.natCard_withBot`, `UpperSet.natCard_withTop`, `LowerSet.natCard_fin`, `UpperSet.natCard_fin`, `LowerSet.natCard_finTwo_sum_sumLex_finTwo`
- `RelLowerSet.orderIsoSubtype`, `RelUpperSet.orderIsoSubtype`, `RelLowerSet.instCompleteLattice`, `RelLowerSet.instCompletelyDistribLattice`, `RelUpperSet.instCompleteLattice`, `RelUpperSet.instCompletelyDistribLattice`
- `Order.isIdeal_iff_isLowerSet_and_nonempty`, `Order.isPFilter_iff_isUpperSet_and_nonempty`, `Order.Ideal.orderIsoLowerSetNeBot`, `Order.PFilter.orderIsoUpperSetNeTop`, `Order.boolProdLowerSetWitness`, `Order.not_isIdeal_boolProdLowerSetWitness`, `Order.exists_nontrivial_isLowerSet_nonempty_not_isIdeal`

**Literature-linked results**

- *theorem, close match* — Explicit carrier formulas, Stanley's series--parallel cardinality identities |J(P + Q)| = |J(P)| * |J(Q)| and |J(P oplus Q)| = |J(P)| + |J(Q)| - 1, and linear-order characterizations of ideals and filters. (125 declarations; Stanley 2012; Davey & Priestley 2002; Birkhoff 1937)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Monotone Co-Design Problems, Implementations, Queries, and Intervals

`PaperLib.Order.UpperLower.DesignProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/DesignProblem.lean) · 55 public theorems · 18 definitions · 647 lines

This module formalizes the order-theoretic foundations of monotone co-design:

- `Order.DesignProblem F R`: monotone design problems from functionality poset `F` to resource poset `R` as subsets of `F × R` that are downward closed in `F` and upward closed in `R` (equivalently, upper sets of $F^{\mathrm{op}} \times R$), ordered by inclusion (`CompleteLattice`).
- Composition operations on design problems: identity `Order.DesignProblem.id`, series `Order.DesignProblem.series`, parallel `Order.DesignProblem.parallel`, feedback/trace `Order.DesignProblem.trace`, union (`⊔`, `⨆`), and intersection (`⊓`, `⨅`), together with monotonicity and algebraic laws.
- `Order.MDPI I F R`: monotone design problems with implementations `I`, providing map `prov` and requiring map `reqs`, with principal upper-set realization `Order.MDPI.toDesignProblem` and existential feasibility characterization `Order.MDPI.mem_toDesignProblem_iff`.
- Feasibility queries `Order.DesignProblem.minResources` and `Order.DesignProblem.maxFunctionalities` into upper sets.
- `Order.IntervalDP F R`: interval design problems $[\mathrm{dp}_{\mathrm{L}}, \mathrm{dp}_{\mathrm{U}}]$ with lifted composition operations and canonical embedding `Order.IntervalDP.ofDP`.

**Main definitions**

- `Order.DesignProblem`, `Order.DesignProblem.orderIsoUpperSetDual`: monotone design problems and their canonical order isomorphism with `(UpperSet (Fᵒᵈ × R))ᵒᵈ`.
- `Order.DesignProblem.id`, `Order.DesignProblem.series`, `Order.DesignProblem.parallel`, `Order.DesignProblem.trace`: identity, series, parallel, and feedback trace operations.
- `Order.DesignProblem.minResources`, `Order.DesignProblem.maxFunctionalities`: resource and functionality feasibility queries.
- `Order.MDPI`, `Order.MDPI.principal`, `Order.MDPI.toDesignProblem`: monotone design problems with implementations and their induced design problems.
- `Order.IntervalDP`, `Order.IntervalDP.ofDP`, `Order.IntervalDP.series`, `Order.IntervalDP.parallel`, `Order.IntervalDP.trace`, `Order.IntervalDP.union`, `Order.IntervalDP.inter`: interval design problems and lifted operations.

**Main results**

- `Order.DesignProblem.instCompleteLatticeDesignProblem`: complete-lattice structure on `Order.DesignProblem F R` under inclusion.
- `Order.DesignProblem.series_mono`, `Order.DesignProblem.series_assoc`, `Order.DesignProblem.series_id_left`, `Order.DesignProblem.series_id_right`, `Order.DesignProblem.parallel_mono`, `Order.DesignProblem.trace_mono`: monotonicity, unitality, and associativity laws for composition operators.
- `Order.DesignProblem.maxFunctionalities_antitone`: antitonicity of the functionality query into `UpperSet Fᵒᵈ`.
- `Order.MDPI.mem_toDesignProblem_iff`: existential feasibility characterization for MDPIs.
- `Order.IntervalDP.ofDP_series`, `Order.IntervalDP.ofDP_parallel`, `Order.IntervalDP.ofDP_trace`, `Order.IntervalDP.ofDP_union`, `Order.IntervalDP.ofDP_inter`: commutation of the diagonal embedding with lifted interval operations.

**Literature-linked results**

- *theorem, exact match* — Complete-lattice structure, associativity, unitality, and monotonicity of series, parallel, and trace composition on monotone design problems and interval design problems. (56 declarations; Censi 2015; Fong & Spivak 2019)

**Sources**: [Fong & Spivak 2019](https://doi.org/10.1017/9781108668804), *An Invitation to Applied Category Theory: Seven Sketches in Compositionality*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Censi 2015](https://doi.org/10.48550/arxiv.1512.08055), *A Mathematical Theory of Co-Design*


### Dilworth's Chain-Partition Theorem, Antichain-Width Duality, and Hitting Sets

`PaperLib.Order.UpperLower.Dilworth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Dilworth.lean) · 43 public theorems · 5 definitions · 765 lines

Flags: 1 formalization caveat

Chain covers, chain partitions, minimum chain-cover number (`Order.minChainCover`), weak antichain--chain-cover duality, Galvin's (1995) inductive proof of Dilworth's chain-partition theorem on arbitrary finite subsets of a partially ordered set, global antichain-width duality on finite partial orders bridged to `Order.antichainWidth` and `Order.HasBoundedAntichainWidth`, and the hitting-set corollary for families of nonempty finite sets.

**Main declarations**

- `Order.IsChainCover`, `Order.IsChainPartition`, `Order.HasChainCover`, `Order.HasChainPartition`, `Order.minChainCover`: finite chain covers, pairwise-disjoint nonempty chain partitions, bounded chain-cover/partition predicates, and minimum chain-cover cardinality.
- `Order.IsChainCover.exists_isChainPartition`, `Order.hasChainCover_iff_hasChainPartition`, `OrderIso.hasChainCover_iff`, `OrderIso.hasChainPartition_iff`, `OrderIso.minChainCover_eq`, `Order.card_le_card_of_isChainCover`, `Order.antichainWidth_le_card_of_isChainCover`, `Order.antichainWidth_le_minChainCover`: cover-to-partition refinement, order-isomorphism invariance, and weak duality.
- `Finset.exists_chain_partition_of_forall_antichain_le`: Dilworth's chain-partition theorem on any finite subset `s : Finset P` of an arbitrary partial order (no `[Fintype P]` assumption), proved by Galvin's induction on `s.card`.
- `Order.exists_chain_partition_of_hasBoundedAntichainWidth`, `Order.exists_chain_partition_card_eq_antichainWidth`, `Order.hasChainCover_iff_antichainWidth_le`, `Order.hasChainPartition_iff_antichainWidth_le`, `Order.minChainCover_eq_antichainWidth`: global Dilworth duality on finite partial orders.
- `Finset.exists_hitting_set_of_forall_antichain_le`, `Finset.exists_subset_hitting_set_of_forall_antichain_le`: hitting-set corollaries for finite families of nonempty finite sets with bounded inclusion-antichain cardinality.

**Literature-linked results**

- *theorem, exact match* — Equivalence of chain covers and chain partitions, Galvin's inductive proof of Dilworth's theorem, minChainCover P = antichainWidth P on finite posets, and hitting-set corollaries. (43 declarations; Dilworth 1950; Galvin 1994; Davey & Priestley 2002; Stanley 2012)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Galvin 1994](https://doi.org/10.1080/00029890.1994.11996954), *A Proof of Dilworth's Chain Decomposition Theorem*


### Filtering Subsets and Principal Filtering Subsets

`PaperLib.Order.UpperLower.Filtering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Filtering.lean) · 105 public theorems · 6 definitions · 847 lines

This module develops the general order-theoretic theory of filtering subsets and principal filtering subsets on types equipped with `≤`, preorders, partial orders, meet-semilattices, and linear orders, bridging directly to Mathlib's `IsUpperSet`, `DirectedOn`, `Set.Ici`, `Order.IsPFilter`, and `Order.IsIdeal`:

1. **Filtering subsets (`\label{def:filtering-and-principal-subsets}`, `\label{prop:filtering-subset-properties}`)**: `_root_.IsFilteringSubset` on `[LE α]` as upward closure `(FS1)` (`IsUpperSet F`) and downward directedness `(FS2)` (`DirectedOn (· ≥ ·) F`), with `IsFilteringSubset.toUpperSet`, `isFilteringSubset_empty`, `isFilteringSubset_univ_iff`, `isFilteringSubset_univ_iff_isCodirectedOrder`, `OrderIso` transport, directed unions (`IsFilteringSubset.sUnion`, `IsFilteringSubset.sUnion_of_isChain`, `IsFilteringSubset.iUnion`), duality with `Order.IsIdeal` via `OrderDual`, bridges to `Order.IsPFilter` and `Order.PFilter` (`isFilteringSubset_iff_empty_or_isPFilter`, `Order.PFilter.isFilteringSubset`, `IsFilteringSubset.toPFilter`), meet-semilattice characterization, and the linear-order equivalence with arbitrary upper sets (`isFilteringSubset_iff_isUpperSet`, `IsFilteringSubset.orderIsoUpperSetDual`).
2. **Principal filtering subsets and finiteness / well-foundedness criteria (`\label{thm:principal-filtering-and-specializations}`)**: `_root_.IsPrincipalFilteringSubset` (`∃ a, F = Set.Ici a`), `IsLeast` characterizations, uniqueness of generators on partial orders (`IsPrincipalFilteringSubset.existsUnique`), principality of finite nonempty filtering subsets (`IsFilteringSubset.isPrincipalFilteringSubset_of_finite`) and nonempty filtering subsets in well-founded preorders (`IsFilteringSubset.isPrincipalFilteringSubset_of_wellFoundedLT`), and non-principality of `Set.univ` in preorders without minimal elements (`not_isPrincipalFilteringSubset_univ_of_noMinOrder`).
3. **Nontrivial separation witnesses (`\label{ex:filtering-separation-witnesses}`)**: explicit positive and negative witnesses on `Bool`, `Bool × Bool` (`Order.boolProdUpperSetWitness`), `ℤ`, and `ℕ` (`isFilteringSubset_nat_iff`).

**Main declarations**

- `IsFilteringSubset`, `isFilteringSubset_def`, `isFilteringSubset_iff`, `isFilteringSubset_iff_forall`, `IsFilteringSubset.isUpperSet`, `IsFilteringSubset.mem_of_le`, `IsFilteringSubset.directedOn`, `IsFilteringSubset.exists_le`, `IsFilteringSubset.toUpperSet`
- `isFilteringSubset_empty`, `isFilteringSubset_univ_iff`, `isFilteringSubset_univ_iff_isCodirectedOrder`, `isFilteringSubset_univ`, `IsFilteringSubset.preimage_orderIso`, `IsFilteringSubset.image_orderIso`, `isFilteringSubset_preimage_orderIso_iff`, `isFilteringSubset_image_orderIso_iff`, `IsFilteringSubset.sUnion`, `IsFilteringSubset.sUnion_of_isChain`, `IsFilteringSubset.iUnion`
- `isFilteringSubset_preimage_ofDual_iff`, `isFilteringSubset_preimage_toDual_iff`, `isFilteringSubset_toDual_iff`, `Order.isIdeal_iff_isFilteringSubset_preimage_ofDual`, `Order.isIdeal_preimage_ofDual_iff_isFilteringSubset`, `Order.isIdeal_iff_isFilteringSubset_preimage_toDual`, `Order.isIdeal_preimage_toDual_iff_isFilteringSubset`, `isFilteringSubset_iff_empty_or_isIdeal_preimage_ofDual`, `isFilteringSubset_iff_empty_or_isIdeal_preimage_toDual`, `Order.Ideal.isFilteringSubset_preimage_ofDual`, `Order.Ideal.isFilteringSubset_preimage_toDual`
- `isFilteringSubset_Ici`, `isFilteringSubset_upperClosure_iff`, `IsFilteringSubset.upperClosure_image_orderHom`, `IsFilteringSubset.eq_univ_of_isBot_mem`, `IsFilteringSubset.eq_univ_of_bot_mem`, `isFilteringSubset_and_nonempty_iff_isPFilter`, `isFilteringSubset_iff_empty_or_isPFilter`, `Order.IsPFilter.isFilteringSubset`, `Order.PFilter.isFilteringSubset`, `IsFilteringSubset.toPFilter`, `isFilteringSubset_singleton_iff`, `not_isFilteringSubset_singleton_bot`, `isFilteringSubset_iff_isUpperSet_and_inf_mem`, `IsFilteringSubset.inter`, `isFilteringSubset_iff_isUpperSet`, `IsFilteringSubset.union`, `IsFilteringSubset.sInter`, `IsFilteringSubset.orderIsoUpperSetDual`
- `IsPrincipalFilteringSubset`, `isPrincipalFilteringSubset_def`, `isPrincipalFilteringSubset_iff`, `isPrincipalFilteringSubset_Ici`, `isPrincipalFilteringSubset_univ_iff`, `isPrincipalFilteringSubset_univ`, `IsPrincipalFilteringSubset.preimage_orderIso`, `IsPrincipalFilteringSubset.image_orderIso`, `isPrincipalFilteringSubset_preimage_orderIso_iff`, `isPrincipalFilteringSubset_image_orderIso_iff`, `IsPrincipalFilteringSubset.nonempty`, `IsPrincipalFilteringSubset.isFilteringSubset`, `IsPrincipalFilteringSubset.isPFilter`, `not_isPrincipalFilteringSubset_empty`, `isPrincipalFilteringSubset_iff_isUpperSet_and_exists_isLeast`, `IsFilteringSubset.isPrincipalFilteringSubset_iff_exists_isLeast`, `isPrincipalFilteringSubset_iff_isFilteringSubset_and_exists_isLeast`, `Order.PFilter.isPrincipalFilteringSubset_iff`, `IsFilteringSubset.exists_le_finset`, `IsFilteringSubset.isPrincipalFilteringSubset_of_finite`, `isFilteringSubset_iff_empty_or_principal_of_finite`, `IsFilteringSubset.isPrincipalFilteringSubset_of_nonempty`, `isFilteringSubset_iff_empty_or_principal`, `IsFilteringSubset.isPrincipalFilteringSubset_of_wellFoundedLT`, `isFilteringSubset_iff_empty_or_principal_of_wellFoundedLT`, `not_isPrincipalFilteringSubset_univ_of_noMinOrder`, `IsPrincipalFilteringSubset.existsUnique`, `IsPrincipalFilteringSubset.eq_of_isLeast`
- `isPrincipalFilteringSubset_singleton_true_bool`, `isFilteringSubset_singleton_true_bool`, `isPrincipalFilteringSubset_univ_bool`, `isFilteringSubset_univ_bool`, `not_isFilteringSubset_singleton_false_bool`, `Order.boolProdUpperSetWitness`, `Order.not_isFilteringSubset_boolProdUpperSetWitness`, `Order.exists_nontrivial_isUpperSet_nonempty_not_isFilteringSubset`, `isFilteringSubset_univ_int`, `not_isPrincipalFilteringSubset_univ_int`, `exists_nontrivial_isFilteringSubset_nonempty_not_principal_int`, `isFilteringSubset_nat_iff`, `isPrincipalFilteringSubset_Ici_one_nat`, `not_isFilteringSubset_singleton_zero_nat`

**Literature-linked results**

- *theorem, close match* — Directed-union closure, order-duality with ideals, meet-closure characterization on meet-semilattices, coincidence with upper sets on linear orders, and principal filter uniqueness on posets. (105 declarations; Davey & Priestley 2002; Grätzer 2011; Gierz, Hofmann, Keimel et al. 1980; Birkhoff 1940)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Finitary Posets, Finite Covering Relations, and Finite Lower Sets

`PaperLib.Order.UpperLower.FinitaryPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/FinitaryPoset.lean) · 72 public theorems · 7 definitions · 847 lines

This module develops the order-theoretic theory of **finitary posets** (preorders and partially ordered sets in which every principal closed downset `{q | q ≤ p}` is finite) and **finite covering relations** (posets in which every element has finitely many lower covers and/or finitely many upper covers), following Stanley (*Enumerative Combinatorics*, Vol. 1, Section 3.4) and Fomin (*Duality of graded graphs*, 1994, Section 2). All public declarations live in `namespace PaperLib` (`PaperLib.Order.*`, `PaperLib.OrderEmbedding.*`, `PaperLib.OrderIso.*`, `PaperLib.Prod.*`, and `PaperLib.FinLowerSet.*`) and are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finitary posets, finite covers, and chain conditions**: `PaperLib.Order.IsFinitaryPoset`, `PaperLib.Order.HasFiniteLowerCovers`, `PaperLib.Order.HasFiniteUpperCovers`, `PaperLib.Order.HasFiniteCovers`, and `PaperLib.Order.HasNoBoundedInfiniteAscendingChain`, together with bridges to `LocallyFiniteOrderBot`, `LocallyFiniteOrder`, `WellFoundedLT`, `_root_.Order.HasNoInfiniteDescendingChain`, and `OrderDual` duality for covering finiteness.
2. **Chain-condition characterization of finitary posets**: under `PaperLib.Order.HasFiniteLowerCovers P` (and in particular under `PaperLib.Order.HasFiniteCovers P`) on a partial order `P`, `PaperLib.Order.IsFinitaryPoset P` holds if and only if `P` has neither an infinite strictly descending chain nor a bounded infinite strictly ascending chain (`PaperLib.Order.HasFiniteLowerCovers.isFinitaryPoset_iff`, `PaperLib.Order.HasFiniteCovers.isFinitaryPoset_iff`), together with invariance under `OrderIso` and heredity under `OrderEmbedding`.
3. **Finite covers on `FinLowerSet P`**: `FinLowerSet P` is unconditionally finitary (`PaperLib.FinLowerSet.isFinitaryPoset`) and has finite lower covers (`PaperLib.FinLowerSet.hasFiniteLowerCovers`). When `P` is a finitary partial order with finite upper covers and finitely many minimal elements, every `I : FinLowerSet P` has finitely many insertion points (`PaperLib.FinLowerSet.finite_isInsertionPoint_of_isFinitaryPoset`), so `FinLowerSet P` has finite upper covers (`PaperLib.FinLowerSet.hasFiniteUpperCovers_of_isFinitaryPoset`) and finite covers (`PaperLib.FinLowerSet.hasFiniteCovers_of_isFinitaryPoset`).
4. **Canonical constructions and sharpness separations**: closure under products (`PaperLib.Prod.isFinitaryPoset`, `PaperLib.Prod.hasFiniteLowerCovers`, `PaperLib.Prod.hasFiniteUpperCovers`, `PaperLib.Prod.hasFiniteCovers`), positive results on `ℕ`, `ℕ × ℕ`, and `FinLowerSet (ℕ × ℕ)`, and separation results distinguishing every hypothesis via `WithBot (Order.DiscreteAntichain ℕ)`, `FinLowerSet (Order.DiscreteAntichain ℕ)`, `WithTop ℕ`, and `ℕᵒᵈ`.

**Main definitions**

- `PaperLib.Order.IsFinitaryPoset`: predicate asserting `(Set.Iic p).Finite` for all `p : P`.
- `PaperLib.Order.HasFiniteLowerCovers`, `PaperLib.Order.HasFiniteUpperCovers`, `PaperLib.Order.HasFiniteCovers`: finite lower, upper, and two-sided covering predicates.
- `PaperLib.Order.HasNoBoundedInfiniteAscendingChain`: absence of strictly increasing sequences strictly bounded above.
- `PaperLib.Order.IsFinitaryPoset.toLocallyFiniteOrderBot`, `PaperLib.Order.IsFinitaryPoset.locallyFiniteOrder`: interval structures from finitary preorders.

**Main results**

- `PaperLib.Order.isFinitaryPoset_iff_nonempty_locallyFiniteOrderBot`, `PaperLib.Order.IsFinitaryPoset.wellFoundedLT`, `PaperLib.Order.IsFinitaryPoset.hasFiniteLowerCovers`, `PaperLib.Order.IsFinitaryPoset.hasNoInfiniteDescendingChain`, `PaperLib.Order.IsFinitaryPoset.hasNoBoundedInfiniteAscendingChain`, `PaperLib.Order.hasNoBoundedInfiniteAscendingChain_iff_forall_wellFoundedGT_Iio`: basic interval, covering, and chain-condition properties of finitary posets.
- `PaperLib.Order.hasFiniteLowerCovers_dual_iff`, `PaperLib.Order.hasFiniteUpperCovers_dual_iff`, `PaperLib.Order.hasFiniteCovers_dual_iff`: `OrderDual` covering duality.
- `PaperLib.Order.HasFiniteLowerCovers.isFinitaryPoset_iff`, `PaperLib.Order.HasFiniteCovers.isFinitaryPoset_iff`: chain-condition characterization of finitary posets with finite lower covers.
- `PaperLib.OrderEmbedding.isFinitaryPoset`, `PaperLib.OrderIso.isFinitaryPoset_iff`, `PaperLib.OrderIso.hasFiniteLowerCovers_iff`, `PaperLib.OrderIso.hasFiniteUpperCovers_iff`, `PaperLib.OrderIso.hasFiniteCovers_iff`, `PaperLib.Prod.isFinitaryPoset`, `PaperLib.Prod.hasFiniteLowerCovers`, `PaperLib.Prod.hasFiniteUpperCovers`, `PaperLib.Prod.hasFiniteCovers`: functoriality and product closure.
- `PaperLib.FinLowerSet.isFinitaryPoset`, `PaperLib.FinLowerSet.hasFiniteLowerCovers`, `PaperLib.FinLowerSet.finite_isInsertionPoint_of_isFinitaryPoset`, `PaperLib.FinLowerSet.hasFiniteUpperCovers_of_isFinitaryPoset`, `PaperLib.FinLowerSet.hasFiniteCovers_of_isFinitaryPoset`: finite covering degrees on `FinLowerSet P`.
- `PaperLib.Order.isFinitaryPoset_nat`, `PaperLib.Order.hasFiniteCovers_nat`, `PaperLib.Order.isFinitaryPoset_natProd`, `PaperLib.Order.hasFiniteCovers_natProd`, `PaperLib.FinLowerSet.hasFiniteCovers_natProd`, `PaperLib.Order.isFinitaryPoset_withBot_discreteAntichain_nat`, `PaperLib.Order.not_hasFiniteUpperCovers_withBot_discreteAntichain_nat`, `PaperLib.FinLowerSet.not_hasFiniteUpperCovers_discreteAntichain_nat`, `PaperLib.Order.hasFiniteCovers_withTop_nat`, `PaperLib.Order.not_hasNoBoundedInfiniteAscendingChain_withTop_nat`, `PaperLib.Order.not_isFinitaryPoset_withTop_nat`, `PaperLib.Order.hasFiniteCovers_orderDual_nat`, `PaperLib.Order.hasNoBoundedInfiniteAscendingChain_orderDual_nat`, `PaperLib.Order.not_hasNoInfiniteDescendingChain_orderDual_nat`, `PaperLib.Order.not_isFinitaryPoset_orderDual_nat`: canonical positive and separation results.

**Literature-linked results**

- *theorem, exact match* — Well-foundedness and interval finiteness of finitary posets, König-type equivalence between finitary posets and finite lower covers without infinite descending or bounded ascending chains, and closure under products and sums. (72 declarations; Stanley 2012; Fomin 1994; Davey & Priestley 2002)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Fomin 1994](https://doi.org/10.1023/a:1022412010826), *Duality of Graded Graphs*


### Finite Order Ideals (Finite Lower Sets) of a Poset

`PaperLib.Order.UpperLower.FiniteLowerSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/FiniteLowerSet.lean) · 57 public theorems · 10 definitions · 517 lines

This module develops the bundled carrier `Order.FiniteLowerSet P` of finite order ideals (finite lower sets $J_f(P)$) of a partially ordered set $P$:

1. **Carrier, `SetLike` interface, and distributive lattice structure**: `Order.FiniteLowerSet P` packages a `LowerSet P` together with finiteness of its underlying carrier set, equipped with `SetLike`, inclusion partial order, binary joins and meets via union and intersection (`DistribLattice`), least element `⊥` (`OrderBot`), finite joins (`Finset.sup`), local finiteness (`LocallyFiniteOrder`), well-founded strict inclusion (`WellFoundedLT`), and canonical order isomorphisms onto `{I : LowerSet P // (I : Set P).Finite}` and onto `LowerSet P` when `P` is finite.
2. **Functorial transport and principal finite order ideals**: Order isomorphisms $e : P \simeq_{\mathrm{o}} Q$ induce order isomorphisms `Order.FiniteLowerSet.map e : Order.FiniteLowerSet P ≃o Order.FiniteLowerSet Q`. Under `[LocallyFiniteOrderBot P]`, principal lower sets `Order.FiniteLowerSet.Iic p` form finite order ideals embedding order-isomorphically into `Order.FiniteLowerSet P`.
3. **Join-irreducible characterization and poset recovery**: In any poset $P$ with `[LocallyFiniteOrderBot P]`, the join-irreducible elements (`SupIrred`) of `Order.FiniteLowerSet P` are precisely the principal finite lower sets `Iic p` (`Order.FiniteLowerSet.supIrred_iff_exists_Iic`), yielding the canonical poset recovery isomorphism `Order.FiniteLowerSet.supIrredFiniteLowerSetOrderIso : P ≃o {I // SupIrred I}`.
4. **Nontriviality, infinitude, and the `ℕ` example**: Under `[LocallyFiniteOrderBot P]`, `Order.FiniteLowerSet P` is nontrivial whenever `P` is nonempty (`Order.FiniteLowerSet.instNontrivial`) and infinite whenever `P` is an infinite poset (`Order.FiniteLowerSet.instInfinite`). On `ℕ`, `Order.FiniteLowerSet.exists_nontrivial_finiteLowerSet_nat` records that `[Iic 0, Iic 1]` has cardinality `2` and `SupIrred (Iic 1)`.

**Main definitions**

- `Order.FiniteLowerSet`, `Order.FiniteLowerSet.ofSet`, `Order.FiniteLowerSet.orderIsoSubtype`, `Order.FiniteLowerSet.orderIsoLowerSetOfFinite`, `Order.FiniteLowerSet.map`, `Order.FiniteLowerSet.IicOfFinite`, `Order.FiniteLowerSet.Iic`, `Order.FiniteLowerSet.eraseMaximal`, `Order.FiniteLowerSet.supIrredOrderEmbedding`, `Order.FiniteLowerSet.supIrredFiniteLowerSetOrderIso`

**Main results**

- `Order.FiniteLowerSet.instSetLike`, `Order.FiniteLowerSet.instPartialOrder`, `Order.FiniteLowerSet.instDistribLattice`, `Order.FiniteLowerSet.instOrderBot`, `Order.FiniteLowerSet.instLocallyFiniteOrder`, `Order.FiniteLowerSet.instWellFoundedLT`, `Order.FiniteLowerSet.instNontrivial`, `Order.FiniteLowerSet.instInfinite`
- `Order.FiniteLowerSet.supIrred_Iic`, `Order.FiniteLowerSet.supIrred_iff_exists_Iic`, `Order.FiniteLowerSet.supIrredOrderEmbedding_surjective`, `Order.FiniteLowerSet.exists_nontrivial_finiteLowerSet_nat`

**Literature-linked results**

- *theorem, exact match* — Bounded-below locally finite distributive lattice structure on FiniteLowerSet P, characterization of join-irreducible elements as principal ideals Iic p, and poset recovery for finitary posets. (66 declarations; Stanley 2012; Birkhoff 1937; Fomin 1994; Davey & Priestley 2002)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Fomin 1994](https://doi.org/10.1023/a:1022412010826), *Duality of Graded Graphs*


### Finite Preorder Scott Topology and Alexandrov Upper Sets

`PaperLib.Order.UpperLower.FiniteScottTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/FiniteScottTopology.lean) · 3 public theorems · 0 definitions · 92 lines

This module develops the relationship between the Scott topology `Topology.scott X Set.univ` and the Alexandrov upper-set topology `Topology.upperSet X` on finite preorders `X`: every finite directed subset admits a greatest element inside itself, so every upper set is automatically Scott-open, the principal upper sets `Set.Ici x` form a topological basis, and Scott-continuous maps coincide with monotone maps.

**Main results**

- `Topology.scott_eq_upperSet_of_finite`: on any finite preorder `X`, `Topology.scott X Set.univ = Topology.upperSet X`.
- `Topology.isTopologicalBasis_Ici_scott_of_finite`: the principal upper sets `Set.Ici x` form a topological basis of `Topology.scott X Set.univ`.
- `Topology.continuous_scott_iff_monotone_of_finite`: continuity between finite preorders with their Scott topologies is equivalent to monotonicity.

**Literature-linked results**

- *theorem, exact match* — Equality of the Scott topology and Alexandrov upper-set topology on finite preorders, principal-upset topological basis, and equivalence of Scott continuity and monotonicity. (4 declarations; Gierz, Hofmann, Keimel et al. 1980; Abramsky 1991; Davey & Priestley 2002)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Abramsky 1991](https://doi.org/10.1016/0168-0072(91)90065-t), *Domain theory in logical form*


### Pullbacks, Kan Extensions, Free Completions, and Bounded Morphisms on Lower and Upper Sets

`PaperLib.Order.UpperLower.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/Functoriality.lean) · 109 public theorems · 20 definitions · 967 lines

Contravariant complete-lattice pullbacks, covariant left and right order-theoretic Kan extensions, free join-completion and meet-completion universal properties, and Kripke–Esakia downward fibration characterizations of Heyting preservation on `LowerSet` and `UpperSet`:

1. **Pullbacks and injectivity–surjectivity duality**: `CompleteLatticeHom` preimage pullbacks `LowerSet.comap` and `UpperSet.comap`, complementation intertwining, antitonicity, `map` compatibility, and 3-way `List.TFAE` characterizations of surjectivity and injectivity.
2. **Adjoint triples and De Morgan duality**: Kan pushforwards `LowerSet.existsMap`, `LowerSet.forallMap`, `UpperSet.forallMap`, `UpperSet.existsMap`, Galois connections, De Morgan duality, and order-reflecting retractions / Galois (co)insertions.
3. **Free complete completions**: principal-cone maps `LowerSet.iicOrderHom` and `UpperSet.iciOrderHom`, Kan lifts `LowerSet.liftSup` and `UpperSet.liftInf`, nerves `LowerSet.nerve` and `UpperSet.coNerve`, and `sSupHomOrderIso` / `sInfHomOrderIso`.
4. **Heyting implication and downward fibrations**: pointwise formulas `LowerSet.mem_himp_iff` and `LowerSet.mem_compl_iff_forall`, lax inclusion `LowerSet.comap_himp_le`, preorder criterion `LowerSet.forall_comap_himp_eq_iff`, 5-way poset `LowerSet.comap_heyting_tfae`, `LowerSet.comapHeytingHom`, and `[Nontrivial]` witnesses on `ℤ × ℤ` and `Fin 2 →o Fin 3`.

**Main declarations**

- `CompleteLatticeHom.instPartialOrder`: pointwise partial order on `CompleteLatticeHom`.
- `LowerSet.comap`, `UpperSet.comap`, `LowerSet.comap_surjective_tfae`, `LowerSet.comap_injective_tfae`, `LowerSet.comap_injective_iff`, `UpperSet.comap_injective_iff`: contravariant complete-lattice pullbacks and injectivity–surjectivity characterizations.
- `LowerSet.existsMap`, `LowerSet.forallMap`, `UpperSet.forallMap`, `UpperSet.existsMap`, `LowerSet.gc_existsMap_comap`, `LowerSet.gc_comap_forallMap`, `UpperSet.gc_forallMap_comap`, `UpperSet.gc_comap_existsMap`, `LowerSet.gciExistsMapComap`, `LowerSet.giComapForallMap`, `UpperSet.gciForallMapComap`, `UpperSet.giComapExistsMap`: Kan extensions and adjoint triples.
- `LowerSet.iicOrderHom`, `LowerSet.liftSup`, `LowerSet.nerve`, `LowerSet.sSupHomOrderIso`, `UpperSet.iciOrderHom`, `UpperSet.liftInf`, `UpperSet.coNerve`, `UpperSet.sInfHomOrderIso`: free complete join-completion and meet-completion universal properties.
- `LowerSet.mem_himp_iff`, `LowerSet.mem_compl_iff_forall`, `LowerSet.comap_himp_le`, `LowerSet.forall_comap_himp_eq_iff`, `LowerSet.comap_heyting_tfae`, `LowerSet.comapHeytingHom`, `Relation.fibration_orderHom_fst`, `LowerSet.finTwoToFinThreeStep`, `LowerSet.not_fibration_finTwoToFinThreeStep`, `LowerSet.exists_comap_himp_ne_finTwoToFinThreeStep`: Heyting implication and downward fibrations.

**Literature-linked results**

- *theorem, close match* — Injectivity--surjectivity duality for lower/upper-set pullbacks, adjoint triples existsMap -| comap -| forallMap, and universal properties of LowerSet as free join-completion and UpperSet as free meet-completion. (102 declarations; Davey & Priestley 2002; Gierz, Hofmann, Keimel et al. 1980; Riehl 2017)
- *theorem, exact match* — Kripke--Esakia characterization: preimage pullback on LowerSet preserves Heyting implication if and only if the underlying monotone map is a downward fibration (p-morphism). (8 declarations; Blackburn, de Rijke & Venema 2001; Bezhanishvili 2006; Davey & Priestley 2002)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Riehl 2017, *Category theory in context*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Bezhanishvili 2006](https://openalex.org/W1553743666), *Lattices of intermediate and cylindric modal logics*


### Hierarchical Finite Posets, Rank Bridges, and Closure Layer Decompositions

`PaperLib.Order.UpperLower.HierarchicalPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/HierarchicalPoset.lean) · 45 public theorems · 1 definitions · 898 lines

Reusable order-theoretic infrastructure for finite posets equipped with the chain-rank stratification (`Order.strictPointHeight`, `Order.heightLayer`, `Order.posetDepth`) and the class of **hierarchical finite posets** (`Order.IsHierarchicalPoset`), where comparability holds across consecutive height layers (equivalently, strictly lower height implies strict order). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Order.IsHierarchicalPoset`: typeclass for finite posets in which every element of `Order.heightLayer P h` precedes every element of `Order.heightLayer P (h + 1)`.

**Main results**

- **Rank and depth bridges**: `Order.strictPointHeight_add_one_eq_sSup_chain`, `Order.strictPointHeight_toDual_eq_strictPointDepth`, `Order.posetDepth_orderDual`, `Order.posetDepth_eq_sup_strictPointHeight_add_one`, `Order.strictPointHeight_lt_posetDepth`, `Order.heightLayer_eq_empty_of_posetDepth_le`, `Order.biUnion_range_posetDepth_heightLayer_eq_univ`, `Order.strictPointHeight_chain_apply`, `Order.heightLayer_nonempty_of_lt_posetDepth`, `Order.exists_mem_heightLayer_zero_le`.
- **Peeling the minimal layer**: `Order.strictPointHeight_subtype_pos`, `Order.mem_heightLayer_subtype_pos_iff`, `Order.map_subtype_heightLayer_subtype_pos`, `Order.heightLayer_subtype_pos`, `Order.card_heightLayer_subtype_pos`, `Order.posetDepth_subtype_pos`.
- **Hierarchical posets**: `Order.isHierarchicalPoset_def`, `Order.isHierarchicalPoset_iff`, `Order.IsHierarchicalPoset.le_of_strictPointHeight_lt`, `Order.IsHierarchicalPoset.lt_of_strictPointHeight_lt`, `Order.IsHierarchicalPoset.lt_iff_strictPointHeight_lt`, `Order.isHierarchicalPoset_iff_forall_strictPointHeight_lt`.
- **Closure layer decompositions**: `Order.IsHierarchicalPoset.mem_lowerClosure_iff`, `Order.IsHierarchicalPoset.mem_upperClosure_iff`, `Order.IsHierarchicalPoset.coe_lowerClosure_eq`, `Order.IsHierarchicalPoset.natCard_lowerClosure_eq`, `Order.IsHierarchicalPoset.lowerClosure_finset_eq`, `Order.IsHierarchicalPoset.card_lowerClosure_finset`, `Order.IsHierarchicalPoset.coe_upperClosure_eq`, `Order.IsHierarchicalPoset.natCard_upperClosure_eq`, `Order.IsHierarchicalPoset.upperClosure_finset_eq`, `Order.IsHierarchicalPoset.card_upperClosure_finset`.
- **Duality and invariance**: `Order.IsHierarchicalPoset.strictPointHeight_toDual`, `Order.IsHierarchicalPoset.toDual_mem_heightLayer_orderDual_iff`, `Order.IsHierarchicalPoset.card_heightLayer_orderDual`, `Order.IsHierarchicalPoset.instOrderDual`, `Order.isHierarchicalPoset_orderDual_iff`, `Order.IsHierarchicalPoset.subtype_pos`, `Order.isHierarchicalPoset_of_layerZero_of_subtype_pos`, `OrderIso.isHierarchicalPoset_iff`.
- **KLYM transfer and witnesses**: `Order.IsHierarchicalPoset.toIsKlymPoset`, `Order.IsHierarchicalPoset.of_linearOrder`, `Order.isHierarchicalPoset_bool_prod`, `Order.isHierarchicalPoset_withBot_fin_two`, `Order.isHierarchicalPoset_withBot_unit_sum_unit`, `Order.not_isHierarchicalPoset_bool_sum_unit`.

**Literature-linked results**

- *theorem, close match* — Duality between strictPointHeight and strictPointDepth, partition into height layers, equivalence x &lt; y &lt;-> strictPointHeight x &lt; strictPointHeight y on hierarchical posets, and explicit layer-union formulas for lower and upper closures. (46 declarations; Stanley 2012; Engel 1997; Davey & Priestley 2002)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Infinite Dilworth Theorem via Compactness

`PaperLib.Order.UpperLower.InfiniteDilworth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/InfiniteDilworth.lean) · 25 public theorems · 0 definitions · 408 lines

Arbitrary-cardinality (infinite) version of Dilworth's chain-partition theorem, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) via Tychonoff compactness of `P → Fin w` applied to finite subposets partitioned by `Finset.exists_chain_partition_of_forall_antichain_le`. Includes weak duality for chain colorings and finite chain coverings, equivalence with `Order.HasBoundedAntichainWidth`, indexed and unindexed chain-partition formulations, order-isomorphism invariance, and positive/negative witnesses on infinite and finite partial orders.

**Main results**

- `Order.HasBoundedAntichainWidth.mono`, `Order.hasBoundedAntichainWidth_zero_iff_isEmpty`, `Order.pos_of_hasBoundedAntichainWidth_of_nonempty`, `OrderIso.hasBoundedAntichainWidth_iff`, `Order.HasBoundedAntichainWidth.finite_of_isAntichain`, `Order.HasBoundedAntichainWidth.ncard_le_of_isAntichain`, `Order.hasBoundedAntichainWidth_iff_forall_set`: monotonicity, empty/nonempty boundary characterizations, order-isomorphism invariance, and arbitrary-subset antichain finiteness and cardinality bounds.
- `Order.card_le_of_chain_coloring`, `Order.hasBoundedAntichainWidth_of_chain_coloring`, `Order.card_le_of_chain_family`, `Order.hasBoundedAntichainWidth_of_chain_family`: weak duality between finite antichains and finite chain colorings or chain coverings.
- `Order.exists_chain_coloring_of_hasBoundedAntichainWidth`, `Order.hasBoundedAntichainWidth_iff_exists_chain_coloring`: Dilworth's chain-coloring theorem for arbitrary (possibly infinite) partial orders of bounded antichain width.
- `Order.exists_chain_family_of_hasBoundedAntichainWidth`, `Order.hasBoundedAntichainWidth_iff_exists_chain_family`, `Order.exists_chain_set_partition_of_hasBoundedAntichainWidth`: indexed and unindexed pairwise-disjoint chain-partition formulations of the infinite Dilworth theorem.
- `Order.exists_chain_coloring_int_sum_int`, `Order.hasBoundedAntichainWidth_int_sum_int`, `Order.exists_chain_family_int_sum_int`, `Order.not_hasBoundedAntichainWidth_int_sum_int_one`, `Order.not_exists_chain_coloring_int_sum_int_one`, `Order.not_exists_chain_coloring_of_antichain_fin_succ`, `Order.not_exists_chain_coloring_bool_prod_one`, `Order.not_hasBoundedAntichainWidth_nat_prod_dual`, `Order.not_exists_chain_coloring_nat_prod_dual`: positive infinite width-2 witness on `ℤ ⊕ ℤ` and negative/sharpness witnesses on `ℤ ⊕ ℤ`, `Bool × Bool`, and `ℕ × ℕᵒᵈ`.

**Literature-linked results**

- *theorem, exact match* — De Bruijn--Erdos compactness proof of the infinite Dilworth theorem: a poset of antichain width &lt;= w decomposes into at most w chains, with coloring and partition formulations. (25 declarations; de Bruijn & Erdős 1951; Dilworth 1950; Engel 1997)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [de Bruijn & Erdős 1951](https://doi.org/10.1016/s1385-7258(51)50053-7), *A Colour Problem for Infinite Graphs and a Problem in the Theory of Relations*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Height Layers, KLYM Posets, and Sperner Posets

`PaperLib.Order.UpperLower.KlymPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/KlymPoset.lean) · 53 public theorems · 8 definitions · 1,227 lines

Strict point height (`Order.strictPointHeight`), strict-height antichain layers (`Order.heightLayer`), maximum height-layer cardinality (`Order.maxHeightLayerCard`), Sperner posets (`Order.IsSpernerPoset`) and Kleitman–Lubell–Yamamoto–Meshalkin (KLYM) posets (`Order.IsKlymPoset`, Daykin–Frankl 1983), the automorphism-transitive layer and full-height chain criterion (`Order.isKlymPoset_of_exists_chain_of_forall_exists_orderIso`), subadditivity of antichain width across finite subposet unions (`Order.antichainWidth_subtype_le_add`, `Order.antichainWidth_subtype_le_sum_biUnion`), the Boolean hypercube specialization (`Finset α`), and strict separation witnesses (`IsKlymPoset ⊊ IsSpernerPoset ⊊ PartialOrder`).

**Main declarations**

- `Order.strictPointHeight`, `Order.strictPointHeight_eq_strictPointDepth_toDual`, `Order.le_strictPointHeight_of_strictMono`, `Order.exists_strictMono_lt_strictPointHeight`, `Order.strictPointHeight_eq_iff`, `Order.strictPointHeight_eq_zero_iff_isMin`, `Order.strictPointHeight_monotone`, `Order.strictPointHeight_strict_mono`, `Order.strictPointHeight_lt_card`, `Order.strictPointHeight_le_card`, `OrderIso.strictPointHeight_apply`, `Order.strictPointHeight_inl`, `Order.strictPointHeight_inr`: strict point height, duality with `Order.strictPointDepth`, chain attainment, monotonicity, and invariance under order isomorphisms and disjoint-union inclusions.
- `Order.heightLayer`, `Order.isAntichain_heightLayer`, `Order.disjoint_heightLayer`, `Order.biUnion_range_heightLayer_eq_univ`, `Order.heightLayer_eq_empty_of_card_le`, `Order.card_heightLayer_strictPointHeight_pos`, `Order.card_heightLayer_le_antichainWidth`, `OrderIso.card_heightLayer_eq`, `Order.maxHeightLayerCard`, `Order.card_heightLayer_le_maxHeightLayerCard`, `Order.maxHeightLayerCard_le_antichainWidth`, `Order.exists_heightLayer_card_eq_maxHeightLayerCard`, `OrderIso.maxHeightLayerCard_eq`: strict-height antichain layers and maximum layer cardinality.
- `Order.IsSpernerPoset`, `Order.antichainWidth_eq_maxHeightLayerCard`, `OrderIso.isSpernerPoset_iff`, `Order.IsKlymPoset`, `OrderIso.isKlymPoset_iff`, `Order.IsKlymPoset.sum_inv_card_heightLayer_le_one_of_semifield`, `Order.IsKlymPoset.sum_card_inter_heightLayer_div_le_one`, `Order.antichainWidth_eq_maxHeightLayerCard_of_isKlymPoset`, `Order.IsKlymPoset.toIsSpernerPoset`: Sperner and KLYM poset classes, semifield and slice-density transfers, and proof that every KLYM poset is a Sperner poset.
- `Order.isKlymPoset_of_exists_chain_of_forall_exists_orderIso`: automorphism-transitive height layers together with a chain hitting every nonempty height layer imply `Order.IsKlymPoset`.
- `Order.antichainWidth_subtype_le_add`, `Order.antichainWidth_subtype_le_sum_biUnion`: subadditivity of `Order.antichainWidth` across binary and indexed finite subposet unions.
- `Finset.strictPointHeight_eq_card`, `Finset.heightLayer_eq_powersetCard_univ`, `Finset.card_heightLayer_eq_choose`, `Finset.maxHeightLayerCard_eq_choose_half`, `Finset.instIsKlymPoset`, `Finset.antichainWidth_eq_choose_half`: Boolean lattice height layers, KLYM instance, and Sperner's theorem for `Order.antichainWidth (Finset α)`.
- `Order.isKlymPoset_bool_prod`, `Order.isSpernerPoset_bool_sum_unit`, `Order.not_isKlymPoset_bool_sum_unit`, `Order.not_isSpernerPoset_withBot_sum_withTop_two`: automorphism-criterion witness and nontrivial separation witnesses for `IsKlymPoset ⊊ IsSpernerPoset ⊊ PartialOrder`.

**Literature-linked results**

- *theorem, exact match* — Height-layer antichain partition, KLYM implies Sperner (antichainWidth = maxHeightLayerCard), Lubell--Stanley automorphism-transitive full-height chain criterion for KLYM posets, and finite-chain Sperner/KLYM instances. (55 declarations; Engel 1997; Lubell 1966; Kleitman 1971; Stanley 1982)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Kleitman 1971](https://doi.org/10.1016/0012-365x(71)90006-9), *Maximal sized antichains in partial orders*; [Stanley 1982](https://doi.org/10.1016/0097-3165(82)90017-6), *Some aspects of groups acting on finite posets*


### Inclusion-Maximal Antichains and Behrendt's Maximal-Antichain Lattice

`PaperLib.Order.UpperLower.MaxAntichain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/MaxAntichain.lean) · 55 public theorems · 8 definitions · 705 lines

This module develops `PaperLib.Order.MaxAntichain P` (inclusion-maximal antichains of an ordered type `P`), downward domination, transport along order isomorphisms, boundedness from `OrderBot`/`OrderTop`, Behrendt's (1988) lattice theorem for finite posets, meet/join subset criteria, and a non-distributivity witness on `Set (Fin 3)`. (Mathlib orders `UpperSet P` by reverse inclusion, so `A ≤ B ↔ upperClosure A ≤ upperClosure B` and `upperClosure (A ⊔ B) = upperClosure A ⊔ upperClosure B`.)

**Main definitions**

- `PaperLib.Order.MaxAntichain`: bundled inclusion-maximal antichains of a type `P` equipped with `≤`, with `SetLike` coercion and `OrderBot`/`OrderTop`/`BoundedOrder` instances.
- `PaperLib.Order.MaxAntichain.ofIsMaxAntichain`: constructor from `IsMaxAntichain (· ≤ ·) s`.
- `PaperLib.Order.MaxAntichain.toAntichain`: forgetful embedding into `_root_.Order.Antichain P`.
- `PaperLib.Order.MaxAntichain.map`, `PaperLib.Order.MaxAntichain.mapOrderIso`: equivalence and order-isomorphism transport along `P ≃o Q`.
- `PaperLib.Order.MaxAntichain.instLattice`: Behrendt's lattice structure on `PaperLib.Order.MaxAntichain P` for finite posets `P`.
- `PaperLib.Order.setFinThreePair0`, `PaperLib.Order.setFinThreePair1`, `PaperLib.Order.setFinThreePair2`: two-element maximal antichains in `Set (Fin 3)`.

**Main results**

- `PaperLib.OrderIso.isMaxAntichain_image`, `PaperLib.OrderIso.isMaxAntichain_preimage`: preservation and reflection of inclusion-maximal antichains along order isomorphisms.
- `PaperLib.Order.MaxAntichain.toAntichain_injective`, `PaperLib.Order.MaxAntichain.nonempty_carrier`, `PaperLib.Order.MaxAntichain.le_iff_forall_exists_le`, `PaperLib.Order.MaxAntichain.le_iff_lowerClosure_le`, `PaperLib.Order.MaxAntichain.le_iff_upperClosure_le`, `PaperLib.Order.MaxAntichain.le_iff_upperClosure_subset`: symmetry of downward/upward domination and lower/upper closure characterizations.
- `PaperLib.Order.MaxAntichain.lowerClosure_maximal_inter_lowerClosure`, `PaperLib.Order.MaxAntichain.isMaxAntichain_maximal_inter_lowerClosure`, `PaperLib.Order.MaxAntichain.upperClosure_minimal_inter_upperClosure`, `PaperLib.Order.MaxAntichain.isMaxAntichain_minimal_inter_upperClosure`, `PaperLib.Order.MaxAntichain.lowerClosure_inf`, `PaperLib.Order.MaxAntichain.upperClosure_sup`, `PaperLib.Order.MaxAntichain.coe_upperClosure_sup`, `PaperLib.Order.MaxAntichain.subset_inf_of_subset_lowerClosure`, `PaperLib.Order.MaxAntichain.subset_sup_of_subset_upperClosure`: Behrendt's lattice meet/join constructions and meet/join subset criteria on finite posets.
- `PaperLib.Order.not_distrib_maxAntichain_set_fin_three`: non-distributivity of `PaperLib.Order.MaxAntichain (Set (Fin 3))`.

**Literature-linked results**

- *theorem, close match* — Partial order and lower/upper-closure characterizations on PaperLib.Order.MaxAntichain P, finite bounded lattice structure via minimal elements of intersected upper closures, and non-distributivity on Set (Fin 3). (64 declarations; Freese 1974; Reuter 1991; Grillet 1969; Duffus, Sands, Sauer & Woodrow 1991)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Freese 1974](https://doi.org/10.1016/s0012-365x(74)80022-1), *An application of Dilworth's lattice of maximal antichains*; [Reuter 1991](https://doi.org/10.1016/0012-365x(91)90016-u), *The jump number and the lattice of maximal antichains*; [Grillet 1969](https://doi.org/10.4064/fm-65-2-157-167), *Maximal chains and antichains*; [Duffus, Sands, Sauer & Woodrow 1991](https://doi.org/10.1016/0097-3165(91)90009-6), *Two-colouring all two-element maximal antichains*


### Maximum-Sized Antichain Lattices, Koh Representation, and Irreducible Polarity

`PaperLib.Order.UpperLower.MaxSizeAntichain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/MaxSizeAntichain.lean) · 79 public theorems · 24 definitions · 1,338 lines

This module develops the Dilworth–Freese bounded distributive lattice of maximum-sized antichains of a finite partially ordered set, Koh's (1983) chain-decomposition poset construction representing every finite distributive lattice as the lattice of maximum-sized antichains of an explicit poset, chain-height and irreducible-cardinality formulas for finite distributive lattices, Markowsky's (1980) join/meet-irreducible polarity reconstruction for arbitrary finite bounded lattices, and concrete separation witnesses between inclusion-maximal and maximum-sized antichains.

**Main declarations**

- `Order.IsMaxSizeAntichain`, `Order.isMaxSizeAntichain_iff_ncard_eq_antichainWidth`, `OrderIso.isMaxSizeAntichain_image`, `Order.IsMaxSizeAntichain.isMaxAntichain`
- `Order.MaxSizeAntichain`, `Order.MaxSizeAntichain.toAntichain`, `Order.MaxSizeAntichain.mapOrderIso`, `Order.MaxSizeAntichain.existsUnique_mem_inter_of_isChainPartition`, `Order.MaxSizeAntichain.le_iff_forall_isChainPartition`
- `Order.MaxSizeAntichain.isMaxSizeAntichain_maximal_union`, `Order.MaxSizeAntichain.isMaxSizeAntichain_minimal_union`, `Order.MaxSizeAntichain.instLattice`, `Order.MaxSizeAntichain.instDistribLattice`, `Order.MaxSizeAntichain.instBoundedOrder`, `Order.MaxSizeAntichain.coe_sup`, `Order.MaxSizeAntichain.coe_inf`
- `Order.KohPoset`, `Order.antichainWidth_kohPoset`, `Order.kohLowerSetOrderIso`, `Order.kohOrderIso`, `Order.exists_poset_orderIso_maxSizeAntichain`, `Order.exists_maxSizeAntichain_orderIso_of_distribLattice`
- `Order.chainHeight_univ_eq_natCard_supIrred_add_one`, `Order.natCard_supIrred_eq_natCard_infIrred`, `Order.markowskyUpper`, `Order.markowskyPolar`, `Order.markowskyLowerPolar`, `Order.IsMarkowskyClosed`, `Order.markowskyOrderIso`, `Order.isMarkowskyClosed_iff_isUpperSet`
- `Order.isMaxAntichain_set_fin_three_pair`, `Order.antichainWidth_set_fin_three`, `Order.not_isMaxSizeAntichain_set_fin_three_pair`, `Order.isMaxSizeAntichain_set_fin_three_singletons`

**Literature-linked results**

- *theorem, exact match* — Minimum chain-partition transversal theorem and Dilworth--Freese bounded distributive lattice structure on maximum-sized antichains of a finite poset via pairwise min/max. (58 declarations; Dilworth 1950; Freese 1974; Greene 1976)
- *theorem, exact match* — Koh's theorem representing every finite distributive lattice as the lattice of maximum-sized antichains of an explicit poset built from a chain partition of its join-irreducibles. (13 declarations; Koh 1983)
- *theorem, exact match* — Antitone Galois polarity between join- and meet-irreducibles and Markowsky's reconstruction theorem for arbitrary finite bounded lattices. (22 declarations; Markowsky 1980; Grätzer 2011)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Freese 1974](https://doi.org/10.1016/s0012-365x(74)80022-1), *An application of Dilworth's lattice of maximal antichains*; [Koh 1983](https://doi.org/10.1007/bf01194515), *On the lattice of maximum-sized antichains of a finite poset*; [Markowsky 1980](https://doi.org/10.1007/bf02483096), *The representation of posets and lattices by sets*; [Greene 1976](https://doi.org/10.1016/0097-3165(76)90078-9), *Some partitions associated with a partially ordered set*


### Birkhoff Poset Ideals, Noetherian Posets, Dual Well-Quasi-Ordering, and Finite Posets

`PaperLib.Order.UpperLower.NoetherianPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/NoetherianPoset.lean) · 134 public theorems · 18 definitions · 1,211 lines

This module develops the general order-theoretic theory of bundled Birkhoff poset ideals (`Order.PosetIdeal P`, i.e., nonempty lower sets without any upward-directedness requirement, distinct from Mathlib's upward-directed `Order.Ideal P`), Noetherian preorders and posets (`Order.IsNoetherianPoset P`), equivalences with finite generation, dual well-quasi-ordering, elementwise chain conditions plus finite antichains, and descending subsequence extraction, behavior under functorial operations and order refinements, the characterization of finite partially ordered sets via both chain conditions on ideals, and `[Nontrivial]` separation witnesses:

1. **Bundled Birkhoff poset ideals (`\label{def:poset-ideal-and-noetherian-poset}`, `\label{prop:poset-ideal-lattice-and-principal}`)** — `Order.PosetIdeal P` packages a bundled `LowerSet P` together with nonemptiness, equipped with `SetLike`, inclusion `PartialOrder`, `SemilatticeSup`, nonempty indexed joins `Order.PosetIdeal.iSup`, principal ideals `Order.PosetIdeal.principal` (`Order.PosetIdeal.principalOrderEmbedding`), finite generation (`Order.PosetIdeal.spanFinset`, `Order.PosetIdeal.IsFG`), bridges to `Order.Ideal`, and canonical order embeddings/isomorphisms `Order.PosetIdeal.toLowerSetOrderEmbedding`, `Order.PosetIdeal.orderIsoLowerSetNeBot`, `Order.PosetIdeal.withBotOrderIsoLowerSet`, and `LowerSet.dualOrderIso`.
2. **Noetherian posets and six-way equivalences (`\label{thm:noetherian-poset-equivalences}`)** — `Order.IsNoetherianPoset P` (`WellFoundedGT (Order.PosetIdeal P)`) is proved equivalent on any preorder to `WellFoundedGT (LowerSet P)`, to finite generation of all poset ideals / lower sets, to `WellQuasiOrderedLE Pᵒᵈ`, to `WellFoundedGT P` together with finiteness of all antichains, and to descending subsequence extraction (`∀ x : ℕ → P, ∃ ν : ℕ → ℕ, StrictMono ν ∧ ∀ i < j, x (ν j) ≤ x (ν i)`), specializing on partial orders to finite maximal-antichain generation and on linear orders to `WellFoundedGT P`.
3. **Functoriality, product/sum closure, and order refinement (`\label{prop:noetherian-poset-functoriality-and-refinement}`)** — Preservation of `Order.IsNoetherianPoset` along finite carriers, order embeddings, order isomorphisms, subtypes, surjective monotone maps, products, finite `Pi` types, disjoint sums, and order refinements `≤₁ → ≤₂` (`Order.PosetIdeal.mapOfLEImp`, `Order.IsNoetherianPoset.of_le_imp`, `Order.IsNoetherianPoset.of_lt_imp_le`, `Order.IsNoetherianPoset.wellFoundedGT_of_le_imp`, `Order.IsNoetherianPoset.exists_maximal_of_le_imp`).
4. **Both chain conditions on ideals characterize finite posets (`\label{thm:poset-ideal-both-chain-conditions-finite}`)** — On any partially ordered set `P`, `WellFoundedGT (Order.PosetIdeal P) ∧ WellFoundedLT (Order.PosetIdeal P)`, `WellFoundedGT (LowerSet P) ∧ WellFoundedLT (LowerSet P)`, and `Order.IsNoetherianPoset P ∧ Order.IsNoetherianPoset Pᵒᵈ` are all equivalent to `Finite P`.
5. **Nontrivial witnesses and sharpness counterexamples (`\label{ex:noetherian-poset-witnesses}`)** — Positive and negative witnesses on `ℕᵒᵈ`, `ℕ`, `Bool`, `Bool × Bool`, and the discrete antichain `Order.DiscreteAntichain α` (separating `WellFoundedGT P` and `WellFoundedLT P` from `Order.IsNoetherianPoset P` and refuting refinement preservation of `WellFoundedGT` without ideal Noetherianity).

**Main declarations**

- `Order.PosetIdeal`, `Order.PosetIdeal.ofSet`, `Order.Ideal.toPosetIdeal`, `Order.PosetIdeal.orderIsoIdeal`
- `Order.PosetIdeal.toLowerSetOrderEmbedding`, `Order.PosetIdeal.orderIsoLowerSetNeBot`, `Order.PosetIdeal.withBotOrderIsoLowerSet`, `LowerSet.dualOrderIso`, `Order.PosetIdeal.wellFoundedGT_iff_wellFoundedGT_lowerSet`, `Order.PosetIdeal.wellFoundedLT_iff_wellFoundedLT_lowerSet`
- `Order.PosetIdeal.iSup`, `Order.PosetIdeal.principal`, `Order.PosetIdeal.principalOrderEmbedding`, `Order.PosetIdeal.spanFinset`, `Order.PosetIdeal.IsFG`
- `Order.IsNoetherianPoset`, `Order.isNoetherianPoset_iff`, `Order.isNoetherianPoset_iff_wellFoundedGT_lowerSet`, `Order.isNoetherianPoset_iff_forall_isFG`, `Order.isNoetherianPoset_iff_forall_lowerSet_fg`, `Order.isNoetherianPoset_iff_wellQuasiOrderedLE_dual`, `Order.isNoetherianPoset_iff_wellFoundedGT_and_antichain_finite`, `Order.isNoetherianPoset_iff_forall_seq_exists_strictMono_antitone`, `Order.IsNoetherianPoset.exists_strictMono_antitone`
- `OrderEmbedding.isNoetherianPoset`, `OrderIso.isNoetherianPoset_iff`, `Subtype.instIsNoetherianPoset`, `Prod.instIsNoetherianPoset`, `Sum.instIsNoetherianPoset`, `Pi.instIsNoetherianPoset`, `Order.PosetIdeal.mapOfLEImp`, `Order.IsNoetherianPoset.of_le_imp`, `Order.IsNoetherianPoset.of_lt_imp_le`, `Order.IsNoetherianPoset.wellFoundedGT_of_le_imp`, `Order.IsNoetherianPoset.exists_maximal_of_le_imp`
- `Order.isNoetherianPoset_dual_iff_wellFoundedLT_posetIdeal`, `Order.isNoetherianPoset_and_dual_iff_finite`, `Order.PosetIdeal.wellFoundedGT_and_wellFoundedLT_iff_finite`, `LowerSet.wellFoundedGT_and_wellFoundedLT_iff_finite`
- `Order.DiscreteAntichain`, `Order.DiscreteAntichain.isNoetherianPoset_iff_finite`, `Order.not_isNoetherianPoset_discreteAntichain_nat`, `Order.exists_nontrivial_wellFoundedGT_not_isNoetherianPoset`, `Order.DiscreteAntichain.le_imp_nat_not_wellFoundedGT`

**Literature-linked results**

- *theorem, exact match* — Higman's theorem equating ACC on lower sets / poset ideals, finite generation of every poset ideal, dual well-quasi-ordering, absence of infinite ascending chains and infinite antichains, and descending subsequence extraction, plus product/sum/refinement closure. (154 declarations; Higman 1952; Nash-Williams 1963; Birkhoff 1940; Davey & Priestley 2002)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*


### Complete Lattice Structure, Disjointness, Meets, and Functoriality on Birkhoff Poset Ideals

`PaperLib.Order.UpperLower.PosetIdealLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/PosetIdealLattice.lean) · 43 public theorems · 1 definitions · 476 lines

Flags: 1 formalization caveat

This module extends the join-semilattice and order-theoretic foundations of `Order.PosetIdeal` from `PaperLib.Order.UpperLower.NoetherianPoset` to a complete lattice when the underlying preorder has a least element `⊥`, establishes principal-ideal characterizations of disjointness and greatest lower bounds, constructs the covariant pushforward `Order.PosetIdeal.mapMonotone` along monotone maps, and records separating witnesses on `Bool × Bool`.

**Main definitions**

- `Order.PosetIdeal.instMin`, `Order.PosetIdeal.instSemilatticeInf`, `Order.PosetIdeal.instInfSet`: binary and arbitrary intersections on `Order.PosetIdeal P` when `P` has a least element `⊥`.
- `Order.PosetIdeal.instSupSet`, `Order.PosetIdeal.instCompleteLattice`: arbitrary suprema `Set.Iic ⊥ ∪ ⋃ I ∈ S, (I : Set P)` and the resulting complete lattice structure extending `instSemilatticeSup`, `instOrderTop`, and `instOrderBot` without typeclass diamonds.
- `Order.PosetIdeal.mapMonotone`: covariant pushforward `PosetIdeal P →o PosetIdeal Q` along a monotone map `f : P → Q`, sending `I` to `⋃ i ∈ I, Set.Iic (f i)`.

**Main results**

- `Order.PosetIdeal.bot_mem`, `Order.PosetIdeal.coe_inf`, `Order.PosetIdeal.coe_sInf`, `Order.PosetIdeal.coe_iInf`, `Order.PosetIdeal.coe_sSup`, `Order.PosetIdeal.coe_sSup_of_nonempty`, `Order.PosetIdeal.iSup_eq_posetIdeal_iSup`, `Order.PosetIdeal.coe_iSup_lattice`: carrier, membership, and `LowerSet` formulas for binary and arbitrary meets and joins on bounded-below preorders, identifying nonempty indexed joins with `Order.PosetIdeal.iSup`.
- `Order.PosetIdeal.disjoint_principal_iff`, `Order.PosetIdeal.principal_inf`, `Order.PosetIdeal.isGLB_iff_coe_principal_eq_biInter`, `Order.PosetIdeal.isGLB_iff_principal_eq_sInf`, `Order.PosetIdeal.isGLB_range_iff_principal_eq_iInf`: principal-ideal characterizations of order-theoretic disjointness, binary meets, and arbitrary greatest lower bounds.
- `Order.PosetIdeal.mapMonotone_principal`, `Order.PosetIdeal.mapMonotone_id`, `Order.PosetIdeal.mapMonotone_comp`, `Order.PosetIdeal.mapMonotone_sup`, `Order.PosetIdeal.mapMonotone_iSup`, `Order.PosetIdeal.mapMonotone_mono`: functoriality, principal-ideal preservation, join preservation, and pointwise monotonicity of `mapMonotone`.
- `Order.PosetIdeal.nonempty_completeLattice_boolProd`, `Order.PosetIdeal.disjoint_principal_boolProd`, `Order.PosetIdeal.principal_inf_boolProd`, `Order.PosetIdeal.not_mem_sup_principal_boolProd`, `Order.PosetIdeal.principal_sup_ne_boolProd`: positive and negative witnesses on `Bool × Bool` illustrating disjointness, meet preservation, and failure of binary join preservation for principal ideals.

**Literature-linked results**

- *theorem, close match* — Complete-lattice intersections and unions on Order.PosetIdeal P under [OrderBot P], principal-ideal GLB criteria, and join/finite-generation preservation under mapMonotone. (48 declarations; Birkhoff 1940; Birkhoff 1937; Higman 1952; Davey & Priestley 2002)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*


### Hoare and Smyth Powerdomain Preorders on Subsets of a Preordered Set

`PaperLib.Order.UpperLower.PowerdomainPreorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/PowerdomainPreorder.lean) · 47 public theorems · 22 definitions · 691 lines

Flags: 2 formalization caveats

This module develops the enhancement (Hoare) and degradation (Smyth) preorders on subsets of a preordered set `(α : Type*) [Preorder α]`, their lower-closure and upper-closure characterizations, order-preserving image and intersection maps, complete-lattice supremum and infimum functionals, mixed-closure absorption identities, and quotient poset isomorphisms via antisymmetrization. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Enhancement and degradation preorders (`Order.EnhGe`, `Order.DegGe`)**: for subsets `S T : Set α`, `Order.EnhGe S T` holds when every `t ∈ T` is bounded above by some `s ∈ S` (equivalently, `Nonempty (Order.Enhancement S T)`), and `Order.DegGe S T` holds when every `s ∈ S` is bounded below by some `t ∈ T` (equivalently, `Nonempty (Order.Degradation S T)`). Bundled as type synonyms `Order.EnhSet α` and `Order.DegSet α`, these form `Preorder`s whose relations are characterized by `lowerClosure T ≤ lowerClosure S` and `upperClosure T ≤ upperClosure S` (`Order.enhGe_iff_lowerClosure_le`, `Order.degGe_iff_upperClosure_le`, noting that `UpperSet α` is ordered by reverse inclusion).
2. **Functoriality, intersections, and complete-lattice optimizations**: order-preserving maps `(α, ≤) →o (β, ≤)` induce monotone maps on `EnhSet` and `DegSet` (`Order.EnhSet.image_monotone`, `Order.DegSet.image_monotone`), intersection with an upper set (resp. lower set) is monotone on `EnhSet` (resp. `DegSet`), and the complete-lattice optimization functionals `Order.sSupOn f W S = sSup (f '' (S ∩ W))` and `Order.sInfOn f W S = sInf (f '' (S ∩ W))` are monotone on `EnhSet` (when `f` is monotone on an upper set `W`) and monotone on `DegSet` (when `f` is monotone on a lower set `W`).
3. **Mixed-closure absorption identities**: for arbitrary subsets `S T : Set α`, `lowerClosure ((upperClosure S : Set α) ∩ lowerClosure T)` equals `lowerClosure ((upperClosure S : Set α) ∩ T)`, and dually `upperClosure ((lowerClosure S : Set α) ∩ upperClosure T)` equals `upperClosure ((lowerClosure S : Set α) ∩ T)`.
4. **Preorder first isomorphism theorem and quotient poset isomorphisms**: for any order-preserving and order-reflecting map `φ : α →o β` (`∀ ⦃a a'⦄, φ a ≤ φ a' → a ≤ a'`), the kernel `φ.kernelRel` coincides with `AntisymmRel (· ≤ ·)`, equipping `φ.KernelQuotient` with the domain-induced partial order `[a] ≤ [a'] ↔ a ≤ a'` (`OrderHom.kernelQuotientPartialOrder`) that is canonically order-isomorphic to `Antisymmetrization (Set.range φ) (· ≤ ·)` (`OrderHom.kernelAntisymmetrizationIsoRange`, `OrderHom.antisymmetrizationIsoRange`, and `OrderHom.antisymmetrizationIsoRangeOfPartialOrder`). Specializing to `lowerClosure` and `upperClosure` yields canonical order isomorphisms `Antisymmetrization (Order.EnhSet α) (· ≤ ·) ≃o LowerSet α` and `Antisymmetrization (Order.DegSet α) (· ≤ ·) ≃o UpperSet α`.

**Main definitions**

- `Order.Enhancement`, `Order.Degradation`, `Order.EnhGe`, `Order.DegGe`: enhancement and degradation functions and powerdomain relations on `Set α`.
- `Order.EnhSet`, `Order.DegSet`, `Order.toEnhSet`, `Order.toDegSet`, `Order.EnhSet.instPreorder`, `Order.DegSet.instPreorder`: type synonyms equipping `Set α` with the enhancement (Hoare) and degradation (Smyth) preorders.
- `Order.EnhSet.lowerClosureHom`, `Order.DegSet.upperClosureHom`: lower-closure and upper-closure order homomorphisms.
- `Order.sSupOn`, `Order.sInfOn`: restricted complete-lattice supremum and infimum functionals.
- `OrderHom.kernelRel`, `OrderHom.kernelSetoid`, `OrderHom.KernelQuotient`, `OrderHom.toKernelQuotient`, `OrderHom.kernelQuotientPartialOrder`: kernel quotient and domain-induced partial order for order-preserving, order-reflecting maps.

**Main results**

- `Order.enhGe_iff_nonempty_enhancement`, `Order.degGe_iff_nonempty_degradation`: equivalence between enhancement/degradation domination and existence of witnessing maps.
- `Order.enhGe_iff_lowerClosure_le`, `Order.degGe_iff_upperClosure_le`: closure characterizations of the Hoare and Smyth preorders.
- `Order.EnhSet.image_monotone`, `Order.DegSet.image_monotone`, `Order.EnhSet.inter_upperSet_monotone`, `Order.DegSet.inter_lowerSet_monotone`: monotonicity of direct images and upper/lower-set intersections.
- `Order.EnhSet.monotone_sSupOn`, `Order.DegSet.monotone_sInfOn`: monotonicity of restricted complete-lattice supremum and infimum functionals.
- `Order.lowerClosure_upperClosure_inter_lowerClosure`, `Order.upperClosure_lowerClosure_inter_upperClosure`: mixed-closure absorption identities.
- `OrderHom.kernelAntisymmetrizationIsoRange`, `OrderHom.antisymmetrizationIsoRange`, `OrderHom.antisymmetrizationIsoRangeOfPartialOrder`, `Order.EnhSet.antisymmetrizationIsoLowerSet`, `Order.DegSet.antisymmetrizationIsoUpperSet`: preorder first isomorphism theorem and powerdomain quotient poset isomorphisms.

**Literature-linked results**

- *theorem, close match* — Lower-closure and upper-closure characterizations of Hoare and Smyth preorders, mixed-closure absorption, monotonicity of restricted EReal suprema/infima, and quotient order isomorphisms Antisymmetrization (EnhSet alpha) ~=o LowerSet alpha and Antisymmetrization (DegSet alpha) ~=o UpperSet alpha. (49 declarations; Gierz, Hofmann, Keimel et al. 1980; Abramsky 1991; Davey & Priestley 2002)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Abramsky 1991](https://doi.org/10.1016/0168-0072(91)90065-t), *Domain theory in logical form*


### Upper-Set $\sigma$-Algebras on Preorders and Posets

`PaperLib.Order.UpperLower.UpperSetSigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/UpperLower/UpperSetSigma.lean) · 26 public theorems · 4 definitions · 483 lines

This module equips any preorder or partial order $P$ with the $\sigma$-algebra `MeasurableSpace.upperSet P` generated by its upper sets, develops its functorial and point-separation API for probability distributions, and establishes both the countable-poset product coincidence and the Euclidean uncountable separation theorem.

**Main declarations**

- `MeasurableSpace.upperSet`: the $\sigma$-algebra on a preorder generated by `IsUpperSet` subsets.
- `MeasurableSpace.upperSet_def`, `MeasurableSpace.measurableSet_upperSet_of_isUpperSet`, `MeasurableSpace.upperSet_le_iff`, `Monotone.measurable_upperSet`: generating characterization and measurability of monotone maps.
- `MeasurableSpace.measurableSet_upperSet_Ici`, `MeasurableSpace.measurableSet_upperSet_Ioi`, `MeasurableSpace.measurableSet_upperSet_singleton`: measurability of principal rays and singletons in any partial order.
- `ProbabilityTheory.upperSetDirac`, `ProbabilityTheory.upperSetDirac_injective`, `ProbabilityTheory.measurable_upperSetDirac`, `ProbabilityTheory.upperSetPushforward`, `ProbabilityTheory.upperSetPushforward_dirac`, `ProbabilityTheory.upperSetPushforward_comp`: canonical Dirac embedding of a partial order into probability distributions over its upper-set $\sigma$-algebra and monotone pushforward functoriality.
- `MeasurableSpace.prod_upperSet_le_upperSet_prod`, `MeasurableSpace.upperSet_prod_eq_prod_upperSet_of_countable`, `MeasurableSpace.upperSet_prod_eq_prod_upperSet_of_finite`: comparison and countable/finite coincidence between `upperSet (P × Q)` and `upperSet P ⊗ upperSet Q`.
- `MeasurableSpace.not_measurableSet_prod_of_separating_family`, `MeasurableSpace.exists_isUpperSet_not_measurable_prod_real`, `MeasurableSpace.upperSet_real_prod_ne_prod_upperSet`, `MeasurableSpace.exists_isUpperSet_not_measurable_prod_nnreal`, `MeasurableSpace.upperSet_nnreal_prod_ne_prod_upperSet`: general cardinality obstruction and strict product $\sigma$-algebra separation on $\mathbb{R} \times \mathbb{R}$ and $\mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0}$.

**Literature-linked results**

- *theorem, close match* — Measurability of monotone maps, coincidence of upperSet (P x Q) with the product sigma-algebra on countable preorders, and strict separation on R x R and R>=0 x R>=0 via continuum-sized separating families of anti-diagonal upper sets. (26 declarations; Kamae, Krengel & O'Brien 1977; Halmos 1950)

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kamae, Krengel & O'Brien 1977](https://doi.org/10.1214/aop/1176995659), *Stochastic Inequalities on Partially Ordered Spaces*


