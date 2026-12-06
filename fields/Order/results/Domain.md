# Domain

Area `PaperLib.Order.Domain` of DeepMind's PaperLib: 36 modules, 1,796 public theorems, 390 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebraic` | 34 | Algebraic Preorders, Ideal Completions, and Scott-Continuous Retracts |
| `AuxiliaryRelation` | 75 | Auxiliary Relations and Approximation Operators on Posets |
| `Basis` | 24 | Domain Bases, Interpolation, L-Domains, and Domain Categories |
| `BifiniteDomain` | 85 | Algebraic Scott Domains, Plotkin Bifinite Domains, Bilimits, and Hofmann–Mislove Duality |
| `ChainComplete` | 16 | Chain-Complete Posets and Markowsky's Theorem |
| `ChainCompletion` | 87 | Markowsky's Chain Completion of a Partially Ordered Set |
| `ChainContinuous` | 23 | Chain-Below Approximation, Chain-Continuous Posets, and Cofinality Comparisons |
| `CommutativeValuationMonad` | 75 | The Commutative Valuation Monad on Dcpos |
| `ConeLimits` | 64 | Equalizers, Completeness, and Coproducts of Positive Cones |
| `ConeProduct` | 76 | Linear Map Cones, Binary and Small Products, and Separate $\omega$-Continuity |
| `ContinuousDomainTopology` | 58 | Way-Below Relation, Scott Topology, Continuous Domains, and Cartesian Closedness |
| `CountableContinuous` | 4 | Algebraicity of Countable Continuous Domains and Complete Lattices |
| `DirectedFiltration` | 21 | Continuous Well-Ordered Filtrations of Infinite Directed Preorders |
| `FixedPoint` | 69 | Countable Chain Completeness, Fixed Points, and Order Stability |
| `HofmannMislove` | 99 | Continuous Lattices, Lawson Compactness, and the Hofmann–Mislove Theorem |
| `Hypercontinuous` | 23 | Hypercontinuous Lattices and Stone Duality for Quasicontinuous Spectra |
| `IdealCompletion` | 42 | Ideal Completion, Principal Order Embeddings, and Canonical Scott-Continuous Lifting |
| `Kegelspitze` | 109 | Kegelspitzen and Continuous Kegelspitzen |
| `KegelspitzeConvexSum` | 22 | Finite and Countable Subconvex Sums in Kegelspitzen |
| `LiftDcpo` | 76 | The Lift Monad on Directed-Complete Posets and Strict Scott-Continuous Maps |
| `LocalDcpo` | 12 | Local Directed-Complete Posets and Local Domains |
| `LowerApprox` | 16 | Lower Approximation Topologies on Partially Ordered Sets |
| `MeetContinuous` | 28 | Meet-Continuous Preorders, L-DCPOs, and Countable Scott Test Families |
| `OmegaCpo` | 44 | $\kappa$-Long Posets, $\omega$-CPOs, and Eventual Stabilization |
| `PositiveCone` | 120 | Positive Cones and $\omega$-Continuous Linear Maps |
| `Quasialgebraic` | 16 | Quasialgebraic Domains, Heckmann--Keimel Representation, and Quasicontinuous Frames |
| `Quasicontinuous` | 31 | Quasicontinuous and Meet-Continuous Posets and Rudin's Lemma |
| `RoundedIdealCompletion` | 51 | Continuous and Algebraic Dcpos, Domain Bases, and Rounded Ideal Completions |
| `ScottClosedApprox` | 32 | Scott-Closed Approximation on Lower-Set Lattices |
| `ScottInduction` | 31 | Scott Induction and Admissible Subsets on Omega-Chain-Complete Domains |
| `SeqChainComplete` | 19 | Sequentially Chain-Complete Posets and Kleene's Fixed-Point Theorem |
| `SubprobValuation` | 73 | Discrete Distributions, Subprobability Valuations, and Choquet Integration |
| `SubprobValuationMonad` | 41 | The Subprobability Valuation Monad on Dcpos |
| `TarskiKantorovich` | 86 | Countable Chain Completeness and the Tarski–Kantorovich Fixed-Point Principle |
| `WayBelowInterpolation` | 63 | Way-Below Interpolation, Scott Continuity, and Continuous Domains |
| `WeakWayBelow` | 51 | Weak Way-Below Relation, Exact Posets, Weak Domains, and the WWB Topology |

### Algebraic Preorders, Ideal Completions, and Scott-Continuous Retracts

`PaperLib.Order.Domain.Algebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Algebraic.lean) · 34 public theorems · 2 definitions · 623 lines

This module develops algebraic preorders (`Order.IsAlgebraicPreorder`), their characterization via compact interpolation in continuous preorders (Gierz et al. Proposition I-4.3), invariance under order isomorphisms, sufficiency from compactly generated complete lattices and `WellFoundedGT` preorders, Scott-continuous retracts (`Order.IsScottRetract`) together with their topological realizations in the Scott topology (`Topology.IsScott`), the algebraic ideal completion `Order.Ideal P` of an arbitrary preorder with the Gierz et al. Theorem I-4.17 retract theorem for continuous dcpos (`Order.Ideal.isScottRetract_of_isContinuousPreorder`), and `[Nontrivial]` separating witnesses including the real unit interval `unitInterval`.

**Main declarations**

- `Order.IsAlgebraicPreorder`: mixin class asserting that in a preorder `P`, every element `a` is a least upper bound of a nonempty directed family of compact elements way below `a`, with `@[simp, grind =]` unfolding `Order.isAlgebraicPreorder_iff`, section-equality lemmas `Order.compact_wayBelow_eq_compact_le` and `Order.compact_wayBelow_eq_wayBelow_self`, equivalent characterizations `Order.isAlgebraicPreorder_iff_compact_le` and `Order.isAlgebraicPreorder_iff_wayBelow_self`, and continuity bridge `Order.IsAlgebraicPreorder.isContinuousPreorder`.
- `Order.isAlgebraicPreorder_iff_exists_isCompactElement_between`: a continuous preorder is algebraic if and only if every pair `WayBelow x y` admits a compact element `k` with `x ≤ k ≤ y`.
- `Order.IsAlgebraicPreorder.of_orderIso`, `Order.isAlgebraicPreorder_iff_of_orderIso`, `Order.isAlgebraicPreorder_of_isCompactlyGenerated`, `Order.isDirectedComplete_of_wellFoundedGT`, `Order.isAlgebraicPreorder_of_wellFoundedGT`: order-isomorphism invariance and sufficient criteria for directed completeness and algebraicity.
- `Order.IsScottRetract`: predicate asserting `Q` is a Scott-continuous retract of `P`, with `Order.isScottRetract_def`, `Order.isScottRetract_iff`, `Order.IsScottRetract.refl`, `Order.IsScottRetract.trans`, `Order.IsScottRetract.exists_injective`, `Order.IsScottRetract.exists_surjective`, `Order.IsScottRetract.countable`, `Order.IsScottRetract.not_of_countable_of_uncountable`, and `Order.IsScottRetract.isDirectedComplete`.
- `Topology.IsScott.isScottRetract_iff_exists_continuousMap`, `Topology.IsScott.isScottRetract_iff_exists_continuousMap_withScott`: topological characterizations of Scott-continuous retracts via bundled continuous maps.
- `Order.Ideal.instIsDirectedComplete`, `Order.Ideal.isCompactElement_principal_of_preorder`, `Order.Ideal.isCompactElement_iff_exists_principal_of_preorder`, `Order.Ideal.instIsAlgebraicPreorder`, `Order.Ideal.isScottRetract_of_isContinuousPreorder`: directed completeness and algebraicity of `Order.Ideal P` for any preorder `P`, and the canonical Scott-continuous retraction from `Order.Ideal P` onto any continuous dcpo `P`.
- `unitInterval.wayBelow_iff`, `unitInterval.isCompactElement_iff`, `unitInterval.not_isAlgebraicPreorder`, `unitInterval.not_countable`: exact characterization of `Order.WayBelow` and `IsCompactElement` on `unitInterval`, failure of algebraicity, and uncountability.
- `Order.isAlgebraicPreorder_bool`, `Order.isAlgebraicPreorder_nat`, `Order.isAlgebraicPreorder_set_nat`, `Order.exists_isDirectedComplete_isContinuousPreorder_not_isAlgebraicPreorder`: `[Nontrivial]` positive and negative witnesses separating algebraic from continuous dcpos.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Abramsky & Jung 1994, *Domain Theory*


### Auxiliary Relations and Approximation Operators on Posets

`PaperLib.Order.Domain.AuxiliaryRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/AuxiliaryRelation.lean) · 75 public theorems · 12 definitions · 877 lines

This module develops the general theory of auxiliary relations (`Order.IsAuxiliaryRel`, `Order.AuxRel`), pre-approximating and approximating relations (`Order.IsPreApproxRel`, `Order.IsApproxRel`), interpolation (`Order.IsInterpolatingRel`), rough-set-inspired lower and upper approximation operators (`Order.lowerApprox`, `Order.upperApprox`), their adjunction and partition properties, and the characterization of interpolation via idempotence on upper and lower sets.

**Main declarations**

- `Order.IsAuxiliaryRel`, `Order.IsPreApproxRel`, `Order.IsApproxRel`, `Order.IsInterpolatingRel`: auxiliary, pre-approximating, approximating, and interpolating binary relations on a poset `P`, with lower and upper $\prec$-sections `Order.auxLowerSection` ($s_\prec(x)$) and `Order.auxUpperSection` ($s_\succ(x)$), complete-lattice structure on `Order.AuxRel P`, and instances for `(· ≤ ·)` and `Order.WayBelow`.
- `Order.isContinuousPreorder_of_exists_directed_subset_wayBelow`: basis lemma for continuous posets.
- `Order.wayBelow_le_of_isApproxRel`, `Order.isContinuousPreorder_iff_wayBelow_smallest_approx`: minimality of `Order.WayBelow` among approximating auxiliary relations and its characterization of continuous posets.
- `Order.lowerApprox`, `Order.upperApprox`: lower and upper approximation operators $A^{\downarrow \prec}$ and $A^{\uparrow \prec}$ with full simplification, monotonicity, inclusion, emptiness, intersection/union preservation, Galois-connection (adjunction), partition, and relation-order lattice homomorphism APIs.
- `Order.isInterpolatingRel_iff_lowerApprox_idempotent`, `Order.isInterpolatingRel_iff_upperApprox_idempotent`, `Order.isInterpolatingRel_iff_isClosureOperator_upperApprox`, `Order.isInterpolatingRel_iff_isKernelOperator_lowerApprox`: characterization of interpolation via idempotence / closure / kernel operators on upper and lower sets.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Domain Bases, Interpolation, L-Domains, and Domain Categories

`PaperLib.Order.Domain.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Basis.lean) · 24 public theorems · 15 definitions · 398 lines

This module develops the theory of domain-theoretic bases (`Order.IsDomainBasis`), the Abramsky--Jung finite-set basis interpolation law (`Order.IsDomainBasis.exists_between_finset`), pointed and unpointed L-domains (`Order.IsLDomain`, `Order.IsUnpointedLDomain`), and the categories of continuous domains, algebraic domains, pointed domains, and pointed algebraic domains (`Order.DomainCat`, `Order.AlgebraicDomainCat`, `Order.PointedDomainCat`, `Order.PointedAlgebraicDomainCat`) as full subcategories of `Order.DcpoCat`.

**Main declarations**

- `Order.WayBelow.trans`, `Order.WayBelow.of_le_of_isCompactElement`: transitivity of `Order.WayBelow` and compact-element comparison in preorders.
- `Order.isDomainBasis_iff_exists_directed_subset`, `Order.IsDomainBasis.isContinuousPreorder`, `Order.IsContinuousPreorder.isDomainBasis_univ`, `Order.IsAlgebraicPreorder.isDomainBasis_compact`, `Order.IsDomainBasis.subset_compact`, `Order.IsDomainBasis.exists_between_finset`: basis characterizations, universal and compact bases, inclusion of compact elements in every basis, and finite-set basis interpolation.
- `Order.IsUnpointedLDomain`, `Order.IsLDomain`: L-domains in the unpointed (Gierz et al.) and pointed (Jung) conventions, with `@[simp, grind =]` characterizations and separating `[Nontrivial]` witnesses (`Bool`, `Set ℕ`, and the incomparable pair in `Bool × Bool`).
- `Order.continuousDcpoProperty`, `Order.DomainCat`, `Order.algebraicDomainProperty`, `Order.AlgebraicDomainCat`, `Order.pointedDomainProperty`, `Order.PointedDomainCat`, `Order.algebraicPointedDomainProperty`, `Order.PointedAlgebraicDomainCat`: universe-polymorphic categories of domains and Scott-continuous functions.

**Sources**: Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Riehl 2017, *Category theory in context*; Abramsky & Jung 1994, *Domain Theory*


### Algebraic Scott Domains, Plotkin Bifinite Domains, Bilimits, and Hofmann–Mislove Duality

`PaperLib.Order.Domain.BifiniteDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/BifiniteDomain.lean) · 85 public theorems · 39 definitions · 1,481 lines

Flags: 1 formalization caveat

This module formalizes four pillars of domain theory under standard Lean axioms:

1. Algebraic Scott domains (`PaperLib.Order.BifiniteDomain.IsAlgebraicScottDomain`), compact-element characterization, Plotkin bifinite / SFP domains (`PaperLib.Order.BifiniteDomain.IsBifiniteDomain`), and the 5-element pointed two-hats witness `PaperLib.Order.BifiniteDomain.TwoHats`.
2. Step functions (`PaperLib.Order.BifiniteDomain.stepHom`, `PaperLib.Order.BifiniteDomain.finStepSup`), density and compactness in `ScottContinuousHom D E`, and Cartesian closedness (`PaperLib.Order.BifiniteDomain.scottDomain_cartesianClosed_stepFunction`).
3. Embedding–projection pairs (`PaperLib.Order.BifiniteDomain.EmbeddingProjectionPair`), directed ep-diagrams (`PaperLib.Order.BifiniteDomain.EPDiagram`), bilimits (`PaperLib.Order.BifiniteDomain.EPBilimit`), Scott's limit–colimit coincidence, recursive domain equations via locally continuous ep-endofunctors, and Scott's nontrivial `D_∞ ≃o [D_∞ → D_∞]`.
4. Hofmann–Mislove duality (`PaperLib.Order.BifiniteDomain.hofmannMisloveProperOrderIso`, `PaperLib.Order.BifiniteDomain.hofmannMislove_scottOpenFilter_compactSat`, `PaperLib.Order.BifiniteDomain.hofmannMislove_continuousDomain`) over canonical `PaperLib.Order.HofmannMislove.ScottOpenFilter`, `TopologicalSpace.IsCompactSaturated`, and `TopologicalSpace.SmythPower`, with witnesses on `WithScott Bool` and `WithScott (Set ℕ)`.

**Main definitions**

- `PaperLib.Order.BifiniteDomain.IsAlgebraicScottDomain`, `PaperLib.Order.BifiniteDomain.IsFiniteProjection`, `PaperLib.Order.BifiniteDomain.HasFiniteProjectionBasis`, `PaperLib.Order.BifiniteDomain.IsBifiniteDomain`, `PaperLib.Order.BifiniteDomain.TwoHats`: algebraic Scott domains, finite projection bases, Plotkin bifinite (SFP) domains, and the 5-element pointed two-hats witness.
- `PaperLib.Order.BifiniteDomain.stepFunction`, `PaperLib.Order.BifiniteDomain.stepHom`, `PaperLib.Order.BifiniteDomain.IsConsistentStepFinset`, `PaperLib.Order.BifiniteDomain.finStepSup`, `PaperLib.Order.BifiniteDomain.stepApproximants`: single-step homomorphisms and finite consistent step joins.
- `PaperLib.Order.BifiniteDomain.EmbeddingProjectionPair`, `PaperLib.Order.BifiniteDomain.EPDiagram`, `PaperLib.Order.BifiniteDomain.EPBilimit`, `PaperLib.Order.BifiniteDomain.PointedDcpo`, `PaperLib.Order.BifiniteDomain.LocallyContinuousEPFunctor`, `PaperLib.Order.BifiniteDomain.iterBilimit`, `PaperLib.Order.BifiniteDomain.lambekBilimitOrderIso`, `PaperLib.Order.BifiniteDomain.selfArrowEPFunctor`: embedding–projection pairs, bilimits, locally continuous ep-endofunctors, and Scott's reflexive domain construction.
- `PaperLib.Order.BifiniteDomain.hofmannMisloveProperOrderIso`: order isomorphism between proper canonical Scott-open filters on `Opens X` and `Specialization (SmythPower X)`.

**Main results**

- `PaperLib.Order.BifiniteDomain.IsAlgebraicScottDomain.isBifiniteDomain`, `PaperLib.Order.BifiniteDomain.exists_isBifiniteDomain_not_isAlgebraicScottDomain`: every algebraic Scott domain is bifinite, strictly separated by `TwoHats`.
- `PaperLib.Order.BifiniteDomain.isLUB_stepApproximants`, `PaperLib.Order.BifiniteDomain.isCompactElement_scottContinuousHom_iff`, `PaperLib.Order.BifiniteDomain.scottDomain_cartesianClosed_stepFunction`: step-function density, compact-element characterization, and Cartesian closedness of algebraic Scott domains.
- `PaperLib.Order.BifiniteDomain.EPBilimit.isLUB_embed_comp_proj`, `PaperLib.Order.BifiniteDomain.EPBilimit.bilimit_colimit_universal`, `PaperLib.Order.BifiniteDomain.EPBilimit.isAlgebraicScottDomain_epBilimit`, `PaperLib.Order.BifiniteDomain.embeddingProjectionPair_bilimit_dcpo`, `PaperLib.Order.BifiniteDomain.nontrivial_scottDInfinity`: Scott's limit–colimit coincidence, Lambek bilimit isomorphism, and nontrivial reflexive domain `D_∞`.
- `PaperLib.Order.BifiniteDomain.hofmannMislove_scottOpenFilter_compactSat`, `PaperLib.Order.BifiniteDomain.hofmannMislove_continuousDomain`, `PaperLib.Order.BifiniteDomain.hofmannMislove_withScott_bool`, `PaperLib.Order.BifiniteDomain.hofmannMislove_withScott_set_nat`: Hofmann–Mislove duality for quasi-sober spaces and continuous domains.

**Literature-linked results**

- *theorem, close match* — Compactness characterizations, Cartesian closedness of algebraic Scott domains via Scott-continuous step functions, and Lambek fixed-point isomorphism for Scott's D-infinity domain. (6 declarations; Scott 1972)
- *theorem, exact match* — Every algebraic Scott domain is bifinite, while TwoHats witnesses a finite bifinite domain that is not bounded-complete and hence not an algebraic Scott domain. (4 declarations; Plotkin 1976)
- *theorem, close match* — Hofmann-Mislove theorem instantiated on continuous and algebraic Scott domains. (2 declarations; Hofmann & Mislove 1981)

**Sources**: [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous Lattices and Domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Scott 1972](https://doi.org/10.1007/bfb0073967), *Continuous lattices*; [Plotkin 1976](https://doi.org/10.1137/0205035), *A Powerdomain Construction*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*


### Chain-Complete Posets and Markowsky's Theorem

`PaperLib.Order.Domain.ChainComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ChainComplete.lean) · 16 public theorems · 3 definitions · 480 lines

This module develops chain-complete preorders (`Order.IsChainComplete`), Markowsky's theorem showing that every chain-complete partial order is directed-complete (`Order.isDirectedComplete_of_isChainComplete`), and the Scott-closedness characterization on directed-complete partial orders: a lower set is closed under directed suprema (equivalently, Scott closed) if and only if it is closed under suprema of nonempty chains (`Order.dirSupClosed_iff_chainSupClosed`, `Topology.IsScott.isClosed_iff_isLowerSet_and_chainSupClosed`).

**Main declarations**

- `Order.IsChainComplete`: mixin class asserting that every nonempty chain in a preorder admits a least upper bound, with unfolding characterization `Order.isChainComplete_iff`, `Order.chainSup`, `Order.isLUB_chainSup`, transfer across `OrderIso`, instances from `Order.IsDirectedComplete` (and hence `CompleteLattice`), and `[Nontrivial]` positive (`Set ℕ`) and negative (`ℕ`) witnesses.
- `Order.ChainSupClosed`: predicate asserting that a subset of a preorder contains every least upper bound of any of its nonempty chains, with `Order.chainSupClosed_def`, `Order.chainSupClosed_iff`, and `Order.DirSupClosed.chainSupClosed`.
- `Order.exists_monotone_cofinal_of_countable_directedOn`: every countable nonempty directed subset of a preorder contains a monotone `ℕ`-indexed cofinal sequence.
- `Order.isDirectedComplete_of_isChainComplete`: **Markowsky's Theorem** — every chain-complete partial order is directed-complete (`Order.IsDirectedComplete`), using the initial-segment cardinality bound `Cardinal.card_Iio_ord_toType_lt`.
- `Order.isDirectedComplete_iff_isChainComplete`: equivalence of directed completeness and chain completeness on partial orders.
- `Order.dirSupClosed_iff_chainSupClosed`: on a directed-complete partial order, a lower set is `DirSupClosed` if and only if it is `Order.ChainSupClosed`.
- `Topology.IsScott.isClosed_iff_isLowerSet_and_chainSupClosed`: on a directed-complete partial order equipped with the Scott topology, a subset is closed if and only if it is a lower set closed under suprema of nonempty chains.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*


### Markowsky's Chain Completion of a Partially Ordered Set

`PaperLib.Order.Domain.ChainCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ChainCompletion.lean) · 87 public theorems · 13 definitions · 1,193 lines

This module constructs Markowsky's chain completion (`Order.ChainCompletion`) of an arbitrary partial order `P`, establishes its universal property with respect to chain-supremum-preserving maps into chain-complete partial orders (`Order.ChainCompletion.lift`, `Order.ChainCompletion.existsUnique_chainSupPreserving`), characterizes when elements of the completion reduce to principal lower sets and $\omega$-chain ideals (`Order.HasChainClosedIdeals`), constructs the explicit order isomorphism `Order.chainCompletionRatIccOrderIsoRealIcc : Order.ChainCompletion ↥(Set.Icc (0 : ℚ) 1) ≃o` `Set.Icc (0 : ℝ) 1`, and exhibits an explicit countable partial order (`Order.SplitSupChainPoset`) witnessing the sharpness of `Order.HasChainClosedIdeals` for Markowsky's cofinality property. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.chainClosure`: Markowsky's closure operator on `Set P` sending `A` to the smallest chain-supremum-closed lower set containing `A`.
- `Order.ChainSupPreserving`: predicate for maps between preorders preserving existing least upper bounds of nonempty chains.
- `Order.IsInChainCompletion`, `Order.ChainCompletion`, `Order.toChainCompletion`: inductively generated chain-closed lower sets, Markowsky's chain completion of a partial order `P`, and the canonical order embedding `P ↪o Order.ChainCompletion P`.
- `Order.ChainCompletion.lift`, `Order.ChainCompletion.orderIsoSelf`: universal chain-supremum-preserving extension to `Order.ChainCompletion P` and canonical isomorphism `Order.ChainCompletion P ≃o P` when `[Order.IsChainComplete P]`.
- `Order.HasChainClosedIdeals`: property that every monotone `ℕ`-sequence without least upper bound in `P` generates a chain-supremum-closed lower set.
- `Order.ratIccToRealIcc`, `Order.chainCompletionRatIccOrderIsoRealIcc`: canonical inclusion and explicit order isomorphism between `Order.ChainCompletion ↥(Set.Icc (0 : ℚ) 1)` and `Set.Icc (0 : ℝ) 1`.
- `Order.SplitSupChainPoset`, `Order.SplitSupChainPoset.Le`, `Order.SplitSupChainPoset.equivSum`: explicit countable poset witnessing the failure of `Order.HasChainClosedIdeals` and Markowsky's cofinality property.

**Main results**

- `Order.isLowerSet_chainClosure`, `Order.chainSupClosed_chainClosure`, `Order.chainClosure_eq_self_iff`, `Order.chainClosure_Iic`, `Order.chainClosure_eq_Iic_of_isLUB`: closure API and principal evaluations of `Order.chainClosure`.
- `Order.ChainSupPreserving.monotone`, `Order.scottContinuous_iff_chainSupPreserving`: automatic monotonicity of chain-supremum-preserving maps and equivalence with `ScottContinuous` on chain-complete partial orders.
- `Order.ChainCompletion.isLUB_of_isChain`, `Order.ChainCompletion.instIsChainComplete`, `Order.ChainCompletion.instIsDirectedComplete`, `Order.isLUB_image_toChainCompletion_of_isLUB`: chain-completeness, directed-completeness, and join-preservation for `Order.ChainCompletion P`.
- `Order.ChainCompletion.existsUnique_chainSupPreserving`, `Order.isChainComplete_of_countable_of_omegaComplete`, `Order.isDirectedComplete_of_countable_of_omegaComplete`: universal property of `Order.ChainCompletion P` and countable $\omega$-completeness sufficiency.
- `Order.hasChainClosedIdeals_iff_forall_monotone_exists_le`, `Order.HasChainClosedIdeals.eq_toChainCompletion_or_exists_monotone`, `Order.HasChainClosedIdeals.exists_monotone_isLUB_toChainCompletion`: equivalence with Markowsky's cofinality property and countable structure theorem.
- `LinearOrder.hasChainClosedIdeals`, `Order.hasChainClosedIdeals_of_omegaComplete`, `Order.isChainComplete_of_wellFoundedGT`, `Order.hasChainClosedIdeals_of_wellFoundedGT`: sufficient conditions for `Order.HasChainClosedIdeals`.
- `Order.coe_chainCompletionRatIccOrderIsoRealIcc_toChainCompletion`, `Order.mem_chainCompletionRatIccOrderIsoRealIcc_symm_toSet_iff`: explicit evaluation and inverse cut formula for `Order.chainCompletionRatIccOrderIsoRealIcc`.
- `Order.not_hasChainClosedIdeals_splitSupChainPoset`, `Order.exists_monotone_not_exists_le_splitSupChainPoset`: sharpness counterexamples on `Order.SplitSupChainPoset`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*; [Markowsky & Rosen 1976](https://doi.org/10.1147/rd.202.0138), *Bases for Chain-complete Posets*


### Chain-Below Approximation, Chain-Continuous Posets, and Cofinality Comparisons

`PaperLib.Order.Domain.ChainContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ChainContinuous.lean) · 23 public theorems · 6 definitions · 459 lines

This module develops chain-based approximation (`Order.ChainBelow`) on preorders and directed-complete partial orders, chain-continuous and strongly chain-continuous preorders (`Order.IsChainContinuous`, `Order.IsStronglyChainContinuous`), domain bases and countable bases (`Order.IsDomainBasis`, `Order.HasCountableBasis`), cofinality regularity and mismatch lemmas for posets admitting a cofinal chain, cofinality comparison lemmas on chain-continuous posets, and

**Main declarations**

- its relational powers, with `_def`, `_iff`, `@[simp]` power equations, auxiliary properties, and diagonal coincidence on dcpos `Order.chainBelow_self_iff_wayBelow_self`.
- `Order.IsChainIdeal`, `Order.IsDomainBasis`, `Order.IsChainContinuous`, `Order.IsStronglyChainContinuous`, `Order.HasCountableBasis`: chain-generated ideals, domain bases, and chain-continuity classes with `_def` and `@[simp, grind =]` `_iff` characterizations.
- `Order.cof_eq_one_or_isRegular_of_exists_cofinal_chain`, `Order.bddAbove_of_cof_ne_of_exists_cofinal_chain`: cofinality regularity and mismatch lemmas for nonempty posets admitting a cofinal chain. posets. precontinuity predicates, their coincidence on countable preorders `Order.chainBelow_iff_wayBelow_of_countable`), and `[Nontrivial]` positive (`Bool`) and negative (`WithTop (ℕ ⊕ Unit)`) witnesses.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*


### The Commutative Valuation Monad on Dcpos

`PaperLib.Order.Domain.CommutativeValuationMonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/CommutativeValuationMonad.lean) · 75 public theorems · 23 definitions · 1,321 lines

Develops the tensorial strength, costrength, double-integral product valuations, and simple-valuation Fubini theorem for `DcpoSubprobValuation`, and constructs the minimal commutative valuation submonad `Order.MValuation` (Jia–Mislove–Zamdzhiev 2021) as the smallest directed-supremum-closed subset containing all simple valuations. Proves the induction principle, the Fubini theorem (`Order.mValuation_fubini`), closure under Kleisli extension and tensorial strength, and commutativity of the strong monad `Order.mValuationMonad` (`Order.mValuation_comm`). All proofs use standard Lean axioms only.

**Main declarations**

- `Order.subprobValuationStrength`, `Order.subprobValuationCostrength`, `Order.SubprobValuation.prodValuationLeft`, `Order.SubprobValuation.prodValuationRight`, `Order.SubprobValuation.prodValuationLeft_eq_prodValuationRight_of_simple`: tensorial strength, double integrals, and Fubini for simple valuations.
- `Order.MValuationCarrier`, `Order.MValuation`, `Order.MValuation.induction`, `Order.MValuation.instIsDirectedComplete`, `Order.MValuation.instKegelspitze`, `Order.MValuation.kleisliExtend`, `Order.mValuationFunctor`, `Order.mValuationMonad`, `Order.mValuationStrength`, `Order.mValuationCostrength`, `Order.mValuationDstLeft`, `Order.mValuationDstRight`, `Order.mValuation_fubini`, `Order.mValuation_comm`: the commutative valuation monad `MValuation` and its Fubini and commutativity theorems.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Keimel & Plotkin 2017](https://doi.org/10.23638/lmcs-13(1:2)2017), *Mixed powerdomains for probability and nondeterminism*; [Alvarez-Manilla, Jung & Keimel 2004](https://doi.org/10.1016/j.tcs.2004.06.021), *The probabilistic powerdomain for stably compact spaces*


### Equalizers, Completeness, and Coproducts of Positive Cones

`PaperLib.Order.Domain.ConeLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ConeLimits.lean) · 64 public theorems · 16 definitions · 1,289 lines

This module constructs equalizers and coproducts in the category of $\omega$-complete positive cones `Order.PositiveConeCat` (in the sense of Selinger and Ehrhard--Pagani--Tasson):

1. **Equalizers and completeness**: For any parallel pair `f g : ConeHom P Q`, the subcone `Order.ConeEqualizer f g` of elements `x : P` with `f x = g x` inherits a positive cone structure, its inclusion `Order.ConeEqualizer.incl` reflects the partial order, and `Order.PositiveConeCat.equalizerFork` is a limiting fork. Together with `Order.ConePi` products, this yields `CategoryTheory.Limits.HasEqualizers` and `CategoryTheory.Limits.HasLimits` on `Order.PositiveConeCat`.
2. **Coproducts**: For any family of positive cones `P : I → Type u`, `Order.ConeSum P` consists of families `x : ∀ i, P i` with summable coordinate norms `∑' i, coneNorm (x i) < ∞`. Every element of `Order.ConeSum P` has countable support, enabling canonical summation `Order.coneSumEval` of families of cone-linear maps with uniformly bounded operator norms and exhibiting `Order.ConeSum` as the categorical coproduct in `Order.PositiveConeCat` (`CategoryTheory.Limits.HasCoproducts`).
3. **Hom-coproduct-product isomorphism**: Explicit mutually inverse cone morphisms `Order.coneLinearMapSumToPi` and `Order.coneLinearMapPiToSum` establishing `ConeLinearMap (ConeSum P) Q ≅ ConePi (fun i ↦ ConeLinearMap (P i) Q)` and the dual-cone isomorphism `Order.coneDualSumIsoPi`.
4. **Non-vacuity witnesses**: Explicit nonzero norm-positive witnesses in `Order.ConeEqualizer` and `Order.ConeSum Bool (fun _ ↦ unitCone.{u})`.

**Public declarations** (extracted from source; the module docstring lists none)

`isOmegaContinuous_coneNorm`, `coneNorm_sum_le`, `ConeEqualizer`, `ext`, `zero_val`, `add_val`, `nsmul_val`, `smul_val`, `le_iff`, `coneNorm_eq`, `isLUB_of_isLUB_val`, `isLUB_iff`, `incl`, `incl_apply`, `incl_injective`, `incl_reflects_le`, `incl_le_iff`, `lift`, `lift_apply`, `incl_comp_lift`, `eq_lift_of_incl_comp_eq`, `equalizerFork`, `equalizerFork_pt`, `equalizerFork_ι`, `isLimitEqualizerFork`, `equalizerFork_reflects_le`, `reflects_le_of_isLimitFork`, `ConeSum`, `ext`, `mk'`, `mk'_toFun`, `zero_toFun`, `add_toFun`, `nsmul_toFun`, `smul_toFun`, `le_iff`, `coneNorm_def`, `coneNorm_apply_le`, `sum_coneNorm_le`, `countable_support` …

**Sources**: Riehl 2017, *Category theory in context*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Ehrhard, Pagani & Tasson 2017](https://doi.org/10.1145/3158147), *Measurable cones and stable, measurable functions: a model for probabilistic higher-order programming*; [Bonsall 1958](https://doi.org/10.1112/plms/s3-8.1.53), *Linear Operators in Complete Positive Cones*


### Linear Map Cones, Binary and Small Products, and Separate $\omega$-Continuity

`PaperLib.Order.Domain.ConeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ConeProduct.lean) · 76 public theorems · 12 definitions · 1,496 lines

Flags: 1 formalization caveat

This module develops the structural theory of $\omega$-complete positive cones beyond the basic definitions: $\omega$-continuity of inverses of bijective linear $\omega$-continuous maps, $\omega$-continuity of addition, scalar multiplication, and monotone cone differences, automatic norm-boundedness of cone-linear maps (`Order.IsConeLinear.isConeBounded_unitBall`), the positive cone structure on `Order.ConeLinearMap P Q` and `Order.ConeDual P`, operator norm bounds for isomorphisms (`Order.PositiveConeCat.coneNorm_iso_eq_one`), unique transport of positive cone structures along bijections (`Order.existsUnique_positiveCone_of_equiv`), binary products (`Order.ConeProd`), separate $\omega$-continuity (`Order.isOmegaContinuous_of_separate`), and small $\ell^\infty$-type products (`Order.ConePi`) witnessing `CategoryTheory.Limits.HasProducts` in `Order.PositiveConeCat`.

**Public declarations** (extracted from source; the module docstring lists none)

`isConeLinear_inv_of_bijective`, `isOmegaContinuous_inv_of_bijective`, `ConeLinearMap.symm`, `ConeLinearMap.symm_apply`, `ConeLinearMap.apply_symm_apply`, `ConeLinearMap.symm_apply_apply`, `isOmegaContinuous_add_prod`, `isOmegaContinuous_smul_prod`, `isOmegaContinuous_prod_mk`, `IsOmegaContinuous.add`, `IsOmegaContinuous.smul_of_isOmegaContinuous`, `IsOmegaContinuous.const_smul`, `isOmegaContinuous_coneSub_on`, `isOmegaContinuous_coneSub`, `IsConeLinear.isConeBounded_unitBall`, `IsConeLinear.opNorm`, `IsConeLinear.opNorm_def`, `IsConeLinear.bddAbove_coneNorm_unitBall`, `IsConeLinear.opNorm_le_of_forall_unitBall`, `IsConeLinear.coneNorm_apply_le`, `add_apply`, `nsmul_apply`, `smul_apply`, `le_iff`, `coneNorm_eq_opNorm`, `coneNorm_def`, `coneNorm_apply_le`, `coneNorm_le_of_forall_unitBall`, `isLUB_of_forall_isLUB`, `isLUB_iff`, `coneNorm_coneDual_eq`, `ConeHom.coneNorm_toConeLinearMap_le`, `coneNorm_inv_ge_inv_coneNorm`, `PositiveConeCat.coneNorm_iso_eq_one`, `PositiveCone.ofEquiv`, `existsUnique_positiveCone_of_equiv`, `ConeProd`, `ext`, `fst_zero`, `snd_zero` …

**Sources**: Riehl 2017, *Category theory in context*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Ehrhard, Pagani & Tasson 2017](https://doi.org/10.1145/3158147), *Measurable cones and stable, measurable functions: a model for probabilistic higher-order programming*; [Bonsall 1958](https://doi.org/10.1112/plms/s3-8.1.53), *Linear Operators in Complete Positive Cones*


### Way-Below Relation, Scott Topology, Continuous Domains, and Cartesian Closedness

`PaperLib.Order.Domain.ContinuousDomainTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ContinuousDomainTopology.lean) · 58 public theorems · 12 definitions · 1,079 lines

This module develops the order-theoretic and topological theory of directed-complete partial orders (dcpos), the Scott topology, cartesian closedness of the category of dcpos on the canonical `Order.ScottContinuousHom` carrier, Dana Scott's way-below relation `Order.WayBelow`, continuous and algebraic dcpos, their topological properties (local compactness, sobriety, and the Baire category property), and the ideal-completion universal property and representation theorem for algebraic dcpos, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.ContinuousDomain.instPreorderScottContinuousHom`, `PaperLib.Order.ContinuousDomain.instPartialOrderScottContinuousHom`, `PaperLib.Order.ContinuousDomain.directedSupHom`, `PaperLib.Order.ContinuousDomain.instIsDirectedCompleteScottContinuousHom`: scoped pointwise dcpo structure on `Order.ScottContinuousHom D E`.
- `PaperLib.Order.ContinuousDomain.scottContinuousHomEquivContinuousMap`, `PaperLib.Order.ContinuousDomain.scottEval`, `PaperLib.Order.ContinuousDomain.scottCurry`, `PaperLib.Order.ContinuousDomain.scottUncurry`, `PaperLib.Order.ContinuousDomain.scottContinuousCurryOrderIso`: Scott-topology equivalence, evaluation, currying/uncurrying, and exponential order isomorphism in `DCPO`.
- `PaperLib.Order.ContinuousDomain.WayBelowRel`, `PaperLib.Order.ContinuousDomain.IsContinuousDcpo`, `PaperLib.Order.ContinuousDomain.IsAlgebraicDcpo`: way-below abbreviation and continuous/algebraic dcpo predicates.
- `PaperLib.Order.ContinuousDomain.idealExtension`, `PaperLib.Order.ContinuousDomain.algebraicDcpoOrderIsoIdealCompletion`: universal extension out of `Order.Ideal Q` and representation isomorphism for algebraic dcpos.
- `PaperLib.Order.ContinuousDomain.boolAndScottHom`: concrete Scott-continuous conjunction on `Bool × Bool`.

**Main results**

- **Scott topology & directed suprema**: `scottTopology_continuous_iff_scottContinuous`, `scottContinuous_iff_monotone_and_directedSup`, `scottTopology_continuous_iff_directedSup`, `scottContinuous_map_directedSup`, `scottContinuous_iff_map_directedSup`, `scott_isOpen_iff`, `scott_isClosed_iff`, `scott_closure_singleton`, `scott_le_iff_mem_closure_singleton`.
- **Separate vs. joint continuity & cartesian closedness**: `scottContinuous_prod_iff_separate`, `directedSup_scottContinuousHom_apply`, `scottContinuous_eval_at`, `scottEval_scottCurry`, `scottCurry_unique`.
- **Way-below interpolation & order-iso invariance**: `wayBelow_map_iff`, `wayBelow_interpolation_property`, `wayBelow_finset_interpolation`, `isAlgebraicDcpo_to_isContinuousDcpo`, `isContinuousDcpo_of_orderIso`, `isContinuousDcpo_iff_of_orderIso`, `isAlgebraicDcpo_of_orderIso`.
- **Topological properties of continuous dcpos**: `isCompact_Ici_scott`, `locallyCompactSpace_of_isContinuousDcpo`, `quasiSober_of_isContinuousDcpo`, `baireSpace_of_isContinuousDcpo`.
- **Ideal completion & algebraic representation**: `idealCompletion_universal_extension`, `mem_algebraicDcpoOrderIsoIdealCompletion_iff`, `algebraicDcpoOrderIsoIdealCompletion_symm_apply`.
- **Concrete non-vacuity and separation witnesses**: `isAlgebraicDcpo_set_nat`, `isContinuousDcpo_set_nat`, `wayBelow_set_nat_iff`, `isContinuousDcpo_unitInterval`, `not_isAlgebraicDcpo_unitInterval`, `exists_isContinuousDcpo_not_isAlgebraicDcpo`, `baireSpace_withScott_unitInterval`, `locallyCompactSpace_withScott_set_nat`, `isAlgebraicDcpo_bool`, `isContinuousDcpo_bool`, `boolAndScottHom_apply`.

**Literature-linked results**

- *theorem, close match* — Equivalence of Scott continuity with directed-join preservation, separate vs joint continuity, Cartesian closedness universal property, local compactness, quasi-sobriety, Baire property, and universal ideal extension. (9 declarations; Scott 1972)

**Sources**: [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous Lattices and Domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Scott 1972](https://doi.org/10.1007/bfb0073967), *Continuous lattices*


### Algebraicity of Countable Continuous Domains and Complete Lattices

`PaperLib.Order.Domain.CountableContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/CountableContinuous.lean) · 4 public theorems · 4 definitions · 271 lines

Under standard Lean axioms, this module proves the theorem of Jia, Li, and Luan (2025, *"Separating continuous domains from algebraic domains"*): in any countable continuous directed-complete poset `P`, whenever `x ≪ y`, there exists a compact element `k : P` interpolating `x ≤ k ≤ y` (`Order.exists_isCompactElement_between_of_countable`). Consequently, every countable continuous complete lattice is compactly generated (`Order.isCompactlyGenerated_of_countable_isContinuousPreorder`).

**Main results**

- `Order.exists_isCompactElement_between_of_countable`: in a countable continuous directed-complete poset `P`, if `Order.WayBelow x y`, then there exists a compact element `k : P` with `x ≤ k` and `k ≤ y`.
- `Order.isCompactlyGenerated_of_countable_isContinuousPreorder`: every countable continuous complete lattice is compactly generated (`IsCompactlyGenerated L`).
- `Order.isCompactlyGenerated_bool`, `Order.isCompactlyGenerated_fin_three`: non-vacuity witnesses on `Bool` and `Fin 3`.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; Abramsky & Jung 1994, *Domain Theory*


### Continuous Well-Ordered Filtrations of Infinite Directed Preorders

`PaperLib.Order.Domain.DirectedFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/DirectedFiltration.lean) · 21 public theorems · 16 definitions · 655 lines

This module proves that every infinite directed preorder `I` of cardinality `λ = #I` (`ℵ₀ ≤ #I`, whether regular or singular) admits a continuous well-ordered filtration by nonempty directed subsets of cardinalities strictly smaller than `#I`, indexed by the initial ordinal `(#I).ord.ToType`, together with the finite directed greatest-element companion and finite obstruction characterizing existence of such filtrations. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.DirectedFiltration`: bundled continuous well-ordered filtration of a preorder `I` by nonempty directed subsets of cardinality `< #I`, with instances on `Idx` and `carrier k` and `OrderIso` pushforward (`PaperLib.Order.DirectedFiltration.mapOrderIso`).
- `PaperLib.Order.directedFiltration`, `PaperLib.Order.directedFiltrationIdxIso`: canonical initial-ordinal filtration of an infinite directed preorder `I` indexed by `(#I).ord.ToType`.
- `PaperLib.Order.natProdDirectedFiltration`, `PaperLib.Order.setNatDirectedFiltration`: canonical filtrations on `ℕ × ℕ` and `Set ℕ`.

**Main results**

- `PaperLib.Order.exists_greatest_of_finite_directed`, `PaperLib.Order.exists_mem_le_of_finite_directedOn`: every finite nonempty directed preorder (or finite nonempty directed subset) admits a greatest element.
- `PaperLib.Order.DirectedFiltration.continuous_biUnion`, `PaperLib.Order.DirectedFiltration.exists_subset_of_finite`, `PaperLib.Order.DirectedFiltration.exists_finset_subset`, `PaperLib.Order.DirectedFiltration.infinite`, `PaperLib.Order.isEmpty_directedFiltration_of_finite`: bounded-union continuity, finite-subset absorption, and infinitude obstruction for directed filtrations.
- `PaperLib.Order.directedFiltration_stage_spec`, `PaperLib.Order.exists_directedFiltration`, `PaperLib.Order.nonempty_directedFiltration_iff`, `PaperLib.Order.exists_directed_filtration_ord`: stage specification and existence equivalence for continuous well-ordered directed filtrations across all infinite directed preorders.
- `PaperLib.Order.finite_carrier_natProdDirectedFiltration`, `PaperLib.Order.exists_directedFiltration_aleph_omega_prod_nat`, `PaperLib.Order.exists_greatest_fin3_prod`: countable, singular-cardinal (`ℵ_ω`), and finite sharpness results.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Countable Chain Completeness, Fixed Points, and Order Stability

`PaperLib.Order.Domain.FixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/FixedPoint.lean) · 69 public theorems · 8 definitions · 742 lines

This module develops monotone sequential order convergence (`Order.MonotoneTendsto`), countable ($\omega$-) chain completeness (`Order.IsOmegaChainComplete`), countable Dedekind ($\sigma$-) completeness (`Order.IsCountablyDedekindComplete`), $\omega$-order continuity (`Order.IsOmegaContinuous`), the Pataraia, Abian--Brown, and Kleene fixed-point theorems on partial orders, and upward, downward, and global order stability (`Order.IsUpwardStable`, `Order.IsDownwardStable`, `Order.IsOrderStable`) for self-maps.

**Main declarations**

- `Order.MonotoneTendsto`: monotone sequential convergence $u_n \uparrow x$, with `Order.MonotoneTendsto.unique`, `Order.monotoneTendsto_const`, `Order.MonotoneTendsto.add`, `Order.monotoneTendsto_add_iff`, and `Order.monotoneTendsto_of_monotone_tendsto`.
- `Order.IsOmegaChainComplete`, `Order.omegaSup`: $\omega$-chain completeness mixin, instance from `Order.IsChainComplete`, `Set.Ici` / `Set.Icc` instances, and `OrderBot` chain characterization `Order.forall_isChain_exists_isLUB_iff_isChainComplete`.
- `Order.IsCountablyDedekindComplete`: Dedekind $\sigma$-completeness mixin, instances from `ConditionallyCompleteLattice` and `PaperLib.Order.IsDedekindCompletePoset`, bounded monotone convergence `Order.exists_monotoneTendsto_of_monotone_bddAbove`, and `ℝ` / `ℚ` witnesses.
- `Order.IsOmegaContinuous`: $\omega$-order continuity, automatic monotonicity `Order.IsOmegaContinuous.monotone`, `Order.isOmegaContinuous_iff_isLUB`, algebraic and `Set.Ici` / `Set.Icc` restriction closure, and separation from monotonicity on `[0, 1]`.
- `Order.exists_isLeast_fixedPoints_of_isDirectedComplete`, `Order.exists_isLeast_fixedPoints_of_isChainComplete`, `Order.nonempty_fixedPoints_of_isChainComplete`, `Order.exists_fixedPoint_of_le_of_isOmegaContinuous`, `Order.exists_isLeast_fixedPoints_of_isOmegaContinuous`, `Order.nonempty_fixedPoints_of_isOmegaContinuous`: Pataraia, Abian--Brown, and Kleene fixed-point theorems.
- `Order.IsUpwardStable`, `Order.IsDownwardStable`, `Order.IsOrderStable`: order stability notions, `Order.isOrderStable_of_tendsto_iterate`, uniqueness-to-stability criteria `Order.isOrderStable_of_subsingleton_fixedPoints_of_isChainComplete` and `Order.isOrderStable_of_subsingleton_fixedPoints_of_isOmegaContinuous`, and `ℝ` witnesses.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Abian & Brown 1961](https://doi.org/10.4153/cjm-1961-007-5), *A Theorem on Partially Ordered Sets, With Applications to Fixed Point Theorems*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*


### Continuous Lattices, Lawson Compactness, and the Hofmann–Mislove Theorem

`PaperLib.Order.Domain.HofmannMislove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/HofmannMislove.lean) · 99 public theorems · 19 definitions · 1,381 lines

Develops four central results of continuous lattice and domain theory under standard Lean axioms: round and Scott-open filters, strong way-below interpolation and complete distributivity of Scott opens, Lawson compactness and joint continuity of meets on continuous lattices, and the Hofmann–Mislove duality between Scott-open filters and compact saturated subsets in quasi-sober spaces.

**Main definitions**

- `PaperLib.Order.HofmannMislove.IsRoundFilter`, `PaperLib.Order.HofmannMislove.IsScottOpenFilter`, `PaperLib.Order.HofmannMislove.ScottOpenFilter`: round filters, Scott-open filters, and bundled Scott-open filters on a preorder.
- `PaperLib.Order.HofmannMislove.completelyDistribLatticeScottOpens`: compatible `CompletelyDistribLattice` structure on Scott opens of a continuous complete lattice.
- `PaperLib.Order.HofmannMislove.scottOpenFilterOfCompactSaturated`, `PaperLib.Order.HofmannMislove.compactSaturatedKernel`: open-neighborhood filters of compact saturated subsets and kernels of Scott-open filters on `TopologicalSpace.Opens X`.
- `PaperLib.Order.HofmannMislove.hofmannMisloveOrderIso`, `PaperLib.Order.HofmannMislove.hofmannMisloveProperOrderIso`: order isomorphisms between (proper) Scott-open filters on `Opens X` and (nonempty) compact saturated subsets of a quasi-sober space `X`.

**Main results**

- `PaperLib.Order.HofmannMislove.isRoundFilter_iff_isScottOpenFilter`, `PaperLib.Order.HofmannMislove.exists_scottOpenFilter_mem_subset_of_isOpen`, `PaperLib.Order.HofmannMislove.isCSpace_withScott_of_isContinuousPreorder`, `PaperLib.Order.HofmannMislove.wayBelow_interpolation_completelyDist_scottOpen`: equivalence of round and Scott-open filters, descending way-below filter local bases, the $c$-space property, and complete distributivity of Scott opens on continuous preorders and lattices.
- `PaperLib.Order.HofmannMislove.continuousInf_of_isLawson_isContinuousPreorder`, `PaperLib.Order.HofmannMislove.lawsonTopology_continuousLattice_compactHausd`: meet-continuity and joint Lawson continuity of meets on continuous complete lattices.
- `PaperLib.Order.HofmannMislove.mem_filter_iff_compactSaturatedKernel_subset`, `PaperLib.Order.HofmannMislove.hofmannMislove_scottOpenFilter_soberCompactBij`, `PaperLib.Order.HofmannMislove.hofmannMislove_withScott_of_isContinuousDcpo`: the Hofmann–Mislove theorem for quasi-sober spaces and continuous dcpos.
- `PaperLib.Order.HofmannMislove.exists_nontrivial_completeLattice_not_continuousInf_withLawson`, `PaperLib.Order.HofmannMislove.not_hofmannMislove_withScott_nat`: concrete nontrivial sharpness witnesses refuting Lawson meet continuity without continuity and Hofmann–Mislove without sobriety.

**Literature-linked results**

- *theorem, exact match* — Complete distributivity of Scott-open sets, joint continuity of meets, and compact Hausdorffness of the Lawson topology on continuous lattices. (4 declarations; Hofmann & Lawson 1978)
- *theorem, broader than source* — General complete distributivity framework originating in Raney (1960) instantiated on Scott-open sets. (1 declaration; Raney 1960)
- *theorem, exact match* — Equivalence of round and Scott-open filters on continuous preorders, C-space property, and the Hofmann-Mislove theorem with failure witness on ℕ. (5 declarations; Hofmann & Mislove 1981; Keimel & Paseka 1994)

**Sources**: [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous Lattices and Domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Hofmann & Lawson 1978](https://doi.org/10.1090/s0002-9947-1978-0515540-7), *The Spectral Theory of Distributive Continuous Lattices*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0120171-3), *Tight Galois Connections and Complete Distributivity*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Keimel & Paseka 1994](https://doi.org/10.1090/s0002-9939-1994-1195723-0), *A Direct Proof of the Hofmann-Mislove Theorem*


### Hypercontinuous Lattices and Stone Duality for Quasicontinuous Spectra

`PaperLib.Order.Domain.Hypercontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Hypercontinuous.lean) · 23 public theorems · 2 definitions · 692 lines

This module develops the theory of hypercontinuous complete lattices in the sense of Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott, together with Stone duality characterizing hypercontinuous spatial frames via quasicontinuous localic spectra and spatiality of algebraic frames. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Order.UpperWayBelow`: the upper-topology way-below relation `y ∈ interior[upper L] (Ici x)`.
- `Order.IsHypercontinuousLattice`: typeclass of complete lattices in which every element is the supremum of all elements upper-topology way-below it.

**Main results**

- `Order.upperWayBelow_iff_exists_finset`, `Order.UpperWayBelow.le`, `Order.UpperWayBelow.wayBelow`, `Order.UpperWayBelow.mono`, `Order.bot_upperWayBelow`, `Order.UpperWayBelow.sup_left`, `OrderIso.upperWayBelow_iff`: finite-lower-closure characterization and basic API for `Order.UpperWayBelow`.
- `Order.isHypercontinuousLattice_iff`, `Order.IsHypercontinuousLattice.toIsContinuousPreorder`, `OrderIso.isHypercontinuousLattice_iff`: characterization, continuity, and order-isomorphism invariance for hypercontinuous complete lattices.
- `TopologicalSpace.Opens.upperWayBelow_iff`, `Order.isHypercontinuousLattice_opens_iff_of_quasiSober`, `Order.IsHypercontinuousLattice.isQuasicontinuousPreorder_pt`, `Order.isHypercontinuousLattice_iff_isQuasicontinuousPreorder_pt`: open-set frame characterization and Stone duality with quasicontinuous spectra.
- `Order.isSpatial_of_isCompactlyGenerated`: spatiality of compactly generated frames.
- `Order.isHypercontinuousLattice_of_finite`, `Order.isHypercontinuousLattice_bool`, `Order.isHypercontinuousLattice_fin_three`, `Order.isQuasicontinuousPreorder_pt_bool`, `Order.isQuasicontinuousPreorder_pt_fin_three`: hypercontinuity of finite complete lattices and examples on finite frames and their localic spectra.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Gierz & Lawson 1981](https://doi.org/10.1216/rmj-1981-11-2-271), *Generalized continuous and hypercontinuous lattices*


### Ideal Completion, Principal Order Embeddings, and Canonical Scott-Continuous Lifting

`PaperLib.Order.Domain.IdealCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/IdealCompletion.lean) · 42 public theorems · 4 definitions · 466 lines

This module develops the directed-complete partial order (dcpo) and complete-lattice structure of order ideals `Order.Ideal P`, the principal ideal order embedding, and the canonical Scott-continuous ideal lifting `Order.Ideal.map` of monotone maps:

- **Join-semilattice ideals and principal order embedding**: characterization of `Order.IsIdeal` on join-semilattices (`Order.isIdeal_iff_nonempty_lower_supClosed`), the principal ideal order embedding `Order.Ideal.principalOrderEmbedding` (`P ↪o Order.Ideal P`), order/equality/strict order characterizations on principal ideals, and `Order.Ideal.nontrivial`.
- **Directed-completeness and supremum union formulas**: the union ideal `Order.Ideal.sUnionIdeal` of any nonempty upward-directed family of ideals, its `IsLUB` property, the `Order.IsDirectedComplete (Order.Ideal P)` instance, complete-lattice `sSup`/`iSup` union identities on bounded-below join-semilattices, and `Order.Ideal.span` formulas for joining arbitrary subsets and singletons to an ideal.
- **Canonical Scott-continuous lifting**: `Order.Ideal.map f hf` sending `I` to `{y | ∃ x ∈ I, y ≤ f x}`, monotonicity (`Order.Ideal.mapOrderHom`), functoriality (`map_id`, `map_comp`, `map_iterate`), principal-ideal extension `Order.Ideal.map_principal`, unconditional Scott-continuity (`Order.Ideal.scottContinuous_map`) and $\omega$-Scott-continuity (`Order.Ideal.ωScottContinuous_map`), inflationarity and fixed-point characterization when `f` is progressive (`∀ x, x ≤ f x`), non-fixity of principal ideals when `x < f x`, and concrete `[Nontrivial]` positive (`Nat.succ`) and negative (`const 0`) benchmarks on `Order.Ideal ℕ`.

**Main declarations**

- `Order.isIdeal_iff_nonempty_lower_supClosed`: binary-join characterization of `Order.IsIdeal` on a join-semilattice.
- `Order.Ideal.principalOrderEmbedding`, `Order.Ideal.principal_le_principal_iff`, `Order.Ideal.principal_eq_principal_iff`, `Order.Ideal.principal_lt_principal_iff`, `Order.Ideal.nontrivial`: order embedding $\eta_P : P \hookrightarrow \mathrm{Idl}(P)$.
- `Order.Ideal.sUnionIdeal`, `Order.Ideal.isLUB_sUnionIdeal`, `Order.Ideal.instIsDirectedComplete`, `Order.Ideal.sSup_eq_sUnionIdeal_of_directedOn`, `Order.Ideal.coe_sSup_of_directedOn`, `Order.Ideal.mem_sSup_of_directedOn`, `Order.Ideal.coe_iSup_of_directed`, `Order.Ideal.mem_iSup_of_directed`, `Order.Ideal.coe_iSup_principal_of_monotone`, `Order.Ideal.mem_iSup_principal_of_monotone`, `Order.Ideal.span_union_singleton`, `Order.Ideal.span_union_eq_sup_biSup`: directed unions, dcpo structure, and `span` formulas.
- `Order.Ideal.map`, `Order.Ideal.mapOrderHom`, `Order.Ideal.scottContinuous_map`, `Order.Ideal.ωScottContinuous_map`, `Order.Ideal.le_map_of_inflationary`, `Order.Ideal.isInflationaryOperator_map`, `Order.Ideal.map_eq_self_iff_of_inflationary`, `Order.Ideal.map_principal_ne_self_of_lt`: canonical ideal lifting and its domain-theoretic API.
- `Order.Ideal.isInflationaryOperator_map_natSucc`, `Order.Ideal.scottContinuous_map_natSucc`, `Order.Ideal.map_natSucc_principal_ne_self`, `Order.Ideal.map_natSucc_eq_self_iff`, `Order.Ideal.scottContinuous_map_const_zero`, `Order.Ideal.not_isInflationaryOperator_map_const_zero`: separating `[Nontrivial]` benchmarks on `Order.Ideal ℕ`.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Abramsky & Jung 1994, *Domain Theory*


### Kegelspitzen and Continuous Kegelspitzen

`PaperLib.Order.Domain.Kegelspitze` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Kegelspitze.lean) · 109 public theorems · 31 definitions · 995 lines

Foundational theory of pointed barycentric algebras, Kegelspitzen, and continuous Kegelspitzen (Keimel–Plotkin 2017): closed-interval convex combinations `PaperLib.BarycentricAlgebra.convComb`, pointed barycentric algebras (`Order.PointedBarycentricAlgebra`) and scalar multiplication `smulUnit`, Kegelspitzen (`Order.Kegelspitze`), continuous Kegelspitzen (`Order.ContinuousKegelspitze`), morphisms, equivalences, concrete categories (`Order.KegelspitzeCat`, `Order.ContinuousKegelspitzeCat`), and canonical instances on `Set.Icc (0 : ℝ) 1`, indexed products `∀ i, K i`, and `Order.ScottContinuousHom D K`. All proofs use standard Lean axioms only.

**Main declarations**

- `PaperLib.BarycentricAlgebra.convComb`, `convComb_def`, `convComb_of_mem_Ioo`, `convComb_one`, `convComb_zero`, `convComb_self`, `convComb_symm`, `convComb_assoc`, `convComb_entropic`, `convComb_ofModule`, `convComb_unitInterval`, `convComb_pi_apply`, `PaperLib.BarycentricHom.map_convComb`.
- `Order.PointedBarycentricAlgebra`, `Order.PointedBarycentricAlgebra.smulUnit`, `Order.PointedBarycentricHom`, `Order.PointedBarycentricEquiv`.
- `Order.Kegelspitze`, `Order.Kegelspitze.bot_le`, `Order.ContinuousKegelspitze`, `Order.KegelspitzeHom`, `Order.KegelspitzeEquiv`, `Order.KegelspitzeCat`, `Order.ContinuousKegelspitzeCat`, `Order.instContinuousKegelspitzeUnitInterval`, `Order.instKegelspitzePi`, `Order.instKegelspitzeScottContinuousHom`.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Keimel & Plotkin 2017](https://doi.org/10.23638/lmcs-13(1:2)2017), *Mixed powerdomains for probability and nondeterminism*


### Finite and Countable Subconvex Sums in Kegelspitzen

`PaperLib.Order.Domain.KegelspitzeConvexSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/KegelspitzeConvexSum.lean) · 22 public theorems · 4 definitions · 708 lines

Finite subconvex sums `Order.PointedBarycentricAlgebra.finConvexSum` in pointed barycentric algebras and countable subconvex sums `Order.Kegelspitze.countableConvexSum` in Kegelspitzen: inductive unfolding lemmas, permutation invariance, linearity under `PointedBarycentricHom` and `KegelspitzeHom`, evaluation in `Set.Icc (0 : ℝ) 1`, and Scott continuity of `finConvexSum` in argument tuples. All proofs use standard Lean axioms only.

**Main definitions**

- `Order.PointedBarycentricAlgebra.finConvexSum`: recursive finite subconvex combination `∑ i, r i · a i` in a pointed barycentric algebra for weights `r : Fin n → Set.Icc (0 : ℝ) 1` with `∑ i, (r i : ℝ) ≤ 1`.
- `Order.Kegelspitze.partialConvexSum`: the `n`-th finite partial sum of a countable subconvex combination in a Kegelspitze.
- `Order.Kegelspitze.countableConvexSum`: countable subconvex sum `∑' i, r i · a i` in a Kegelspitze, defined as the directed supremum of its finite partial sums.

**Main results**

- `Order.PointedBarycentricAlgebra.finConvexSum_zero`, `finConvexSum_succ`, `finConvexSum_one`, `finConvexSum_two`, `finConvexSum_map`, `finConvexSum_congr`, `finConvexSum_perm`, `finConvexSum_unitInterval`: inductive unfolding, functoriality, congruence, permutation invariance, and unit-interval evaluation of finite subconvex sums.
- `Order.Kegelspitze.scottContinuous_finConvexSum`: Scott continuity of `finConvexSum` in the value tuple.
- `Order.Kegelspitze.partialConvexSum_mono`, `isLUB_countableConvexSum`, `partialConvexSum_le_countableConvexSum`, `countableConvexSum_le_iff`, `countableConvexSum_unitInterval`: monotonicity of partial sums, least-upper-bound characterizations, and unit-interval evaluation of countable subconvex sums.
- `Order.KegelspitzeHom.map_finConvexSum`, `Order.KegelspitzeHom.map_countableConvexSum`: preservation of finite and countable subconvex sums by Kegelspitze morphisms.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Keimel & Plotkin 2017](https://doi.org/10.23638/lmcs-13(1:2)2017), *Mixed powerdomains for probability and nondeterminism*


### The Lift Monad on Directed-Complete Posets and Strict Scott-Continuous Maps

`PaperLib.Order.Domain.LiftDcpo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/LiftDcpo.lean) · 76 public theorems · 20 definitions · 1,162 lines

This module develops the domain-theoretic lift monad $\mathcal{T} = (-)_{\perp}$ on the category of directed-complete partial orders `Order.DcpoCat` and its Kleisli equivalence with the category of pointed dcpos and strict Scott-continuous maps `Order.PointedDcpoCat`:

1. **Lifted dcpo `WithBot D`**: adjoining a least element `⊥` to a dcpo `D` preserves directed completeness (`Order.instIsDirectedCompleteWithBot`), the canonical embedding `(↑) : D → WithBot D` is Scott-continuous (`Order.withBot_scottContinuous_coe`), and any Scott-continuous map `f : ScottContinuousHom D E` bounded below by `b : E` extends uniquely to a Scott-continuous map `Order.withBotLiftScott b f hb` sending `⊥ ↦ b` and `↑d ↦ f d`.
2. **Strict Scott-continuous maps and `Order.PointedDcpoCat`**: bundled bottom-preserving Scott-continuous maps between pointed preorders (`Order.StrictScottContinuousHom`), pointwise partial order, bottom element, directed completeness when the codomain is a pointed dcpo, and the concrete, poset-enriched category `Order.PointedDcpoCat.{u}` ($\mathbf{DCPO}_{\perp!}$).
3. **The lift monad and Kleisli equivalence**: the endofunctor `Order.liftFunctor` on `Order.DcpoCat.{u}`, its monad structure `Order.liftMonad`, and the equivalence of categories `Order.kleisliLiftEquiv : CategoryTheory.Kleisli Order.liftMonad ≌ Order.PointedDcpoCat.{u}`.
4. **Non-degeneracy witness**: explicit separation of `⊥` and `↑PUnit.unit` in `WithBot PUnit`.

**Main definitions**

- `Order.withBotLiftScott`: universal Scott-continuous extension `WithBot D → E` of a Scott-continuous map bounded below by `b : E`.
- `Order.StrictScottContinuousHom`, `Order.StrictScottContinuousHom.id`, `Order.StrictScottContinuousHom.comp`: bundled strict (bottom-preserving) Scott-continuous maps between pointed preorders.
- `Order.PointedDcpoCat`, `Order.PointedDcpoCat.of`, `Order.PointedDcpoCat.Hom`, `Order.PointedDcpoCat.ofHom`, `Order.PointedDcpoCat.isoMk`: the concrete order-enriched category of pointed dcpos and strict Scott-continuous maps.
- `Order.liftExtend`, `Order.liftFunctor`, `Order.liftMonad`: Kleisli extension, the lift endofunctor, and the lift monad on `Order.DcpoCat.{u}`.
- `Order.withBotNonBotOrderIso`, `Order.withBotSubtypeNeOrderIso`: canonical order isomorphisms between lifted posets and non-bottom sub-posets.
- `Order.kleisliToPointedDcpo`, `Order.pointedDcpoToKleisli`, `Order.kleisliLiftUnitIso`, `Order.kleisliLiftCounitIso`, `Order.kleisliLiftEquiv`: comparison functors, unit/counit natural isomorphisms, and the Kleisli equivalence `CategoryTheory.Kleisli Order.liftMonad ≌ Order.PointedDcpoCat.{u}`.

**Main results**

- `Order.withBot_isLUB_coe`, `Order.withBot_isLUB_coe_iff`, `Order.withBot_isLUB_bot`: characterizations of least upper bounds in `WithBot D`.
- `Order.instIsDirectedCompleteWithBot`, `Order.withBot_scottContinuous_coe`, `Order.scottContinuous_withBot_recBotCoe`, `Order.withBotLiftScott_unique`: directed completeness of `WithBot D`, Scott-continuity of `(↑)`, and uniqueness of `withBotLiftScott`.
- `Order.instIsDirectedCompleteStrictScottContinuousHom`, `Order.instOrderEnrichedCategoryPointedDcpoCat`, `Order.pointedDcpoCat_homLE_iff`: directed completeness of `StrictScottContinuousHom P Q` and poset enrichment of `Order.PointedDcpoCat`.
- `Order.liftExtend_id`, `Order.liftExtend_comp`, `Order.liftMonad_assoc`, `Order.liftMonad_left_unit`, `Order.liftMonad_right_unit`: Kleisli extension and monad laws.
- `Order.instIsDirectedCompleteSubtypeNeBot`, `Order.scottContinuous_subtypeVal_neBot`: directed completeness and Scott-continuity of the non-bottom sub-dcpo `{x : P // x ≠ ⊥}`.
- `Order.liftMonad_nontrivial_punit`, `Order.nontrivial_withBot_punit`: nontriviality of the lifted terminal poset `WithBot PUnit`.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky & Jung 1994, *Domain Theory*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Local Directed-Complete Posets and Local Domains

`PaperLib.Order.Domain.LocalDcpo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/LocalDcpo.lean) · 12 public theorems · 3 definitions · 361 lines

Under standard Lean axioms, this module introduces unpointed *locally directed-complete preorders* (`Order.IsLocalDirectedComplete`, called *local dcpos* when the order is antisymmetric) and *local domains* (`Order.IsLocalDomain`), extending Mislove's domain theory of bounded-above directed subsets on top of `Order.IsDirectedComplete` and `Order.IsContinuousPreorder`.

**Main definitions**

- `Order.IsLocalDirectedComplete`: mixin class asserting that every nonempty upward-directed bounded-above subset admits a least upper bound.
- `Order.localDirectedSup`: chosen least upper bound of a nonempty upward-directed bounded-above subset in a locally directed-complete preorder.
- `Order.IsLocalDomain`: unpointed local domain mixin combining `Order.IsLocalDirectedComplete` and `Order.IsContinuousPreorder`.

**Main results**

- `Order.isLocalDirectedComplete_iff`, `Order.isLUB_localDirectedSup`, `Order.existsUnique_isLUB_of_bddAbove`: unfolding characterization, least-upper-bound property, and uniqueness in partial orders.
- `Order.instIsLocalDirectedCompleteOfIsDirectedComplete`, `Order.instIsLocalDirectedCompleteOfConditionallyCompleteLattice`, `Order.instIsLocalDirectedCompleteProd`, `Order.instIsLocalDirectedCompletePi`, `Order.IsLocalDirectedComplete.of_orderIso`, `Order.isLocalDirectedComplete_iff_of_orderIso`: permanence from directed-complete preorders, conditionally complete lattices, binary and indexed products, and order isomorphisms.
- `Order.isLocalDomain_iff`, `Order.instIsLocalDomainOfDirectedCompleteOfContinuous`, `Order.IsLocalDomain.of_orderIso`, `Order.isLocalDomain_iff_of_orderIso`: characterization, inheritance from continuous dcpos, and invariance under order isomorphism.
- `Order.isLocalDirectedComplete_nat`, `Order.isLocalDomain_nat`, `Order.not_isLocalDirectedComplete_rat`, `Order.not_isLocalDomain_rat`: positive and negative `[Nontrivial]` separating benchmarks (`ℕ` is a local domain that is not a dcpo, whereas `ℚ` fails local directed completeness).

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Abramsky & Jung 1994, *Domain Theory*


### Lower Approximation Topologies on Partially Ordered Sets

`PaperLib.Order.Domain.LowerApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/LowerApprox.lean) · 16 public theorems · 3 definitions · 330 lines

This module defines the lower approximation topology `Topology.lowerApproxTopology` ($\mu^\prec$) on a poset `P` equipped with a pre-approximating auxiliary relation `r` (`Order.IsPreApproxRel r`), whose open sets are the $\prec$-open subsets (`Topology.IsLowerApproxOpen r U`: upper sets fixed by the lower approximation set operator `Order.lowerApprox r` from `PaperLib.Order.Domain.AuxiliaryRelation`).

**Main definitions**

- `Topology.IsLowerApproxOpen`: $\prec$-open sets ($U$ is an upper set with `Order.lowerApprox r U = U`).
- `Topology.lowerApproxTopology`: the $\mu^\prec$-topology on `P` generated by a pre-approximating auxiliary relation (with transparent compatibility alias `Topology.lowerApprox`).

**Main results**

- `Topology.isOpen_scott_of_isLowerApproxOpen_wayBelow`: every $\ll$-open subset is Scott open.
- `Topology.isOpen_lowerApproxTopology_iff`, `Topology.isOpen_lowerApproxTopology_iff_lowerApprox_eq`, `Topology.interior_lowerApproxTopology_eq_lowerApprox_of_isInterpolatingRel`: direct bridges between `Topology.lowerApproxTopology` and the set operator `Order.lowerApprox`.
- `Topology.inacc_auxLowerSection_of_isLowerApproxOpen`, `Topology.isLowerApproxOpen_iff_inacc_auxLowerSection`: characterization of $\prec$-open sets via inaccessibility by existing suprema of $s_\prec(x)$.
- `Topology.lowerApprox_le_scott`: for approximating `r`, `Topology.lowerApproxTopology` is finer than the Scott topology (`lowerApproxTopology hr.toIsPreApproxRel ≤ scott P univ`).
- `Topology.isClosed_lowerApprox_iff`: characterization of $\mu^\prec$-closed sets.
- `Topology.specializes_lowerApprox_iff`: order compatibility (`y ⤳ x ↔ x ≤ y`) for approximating `r`.
- `Topology.lowerApprox_wayBelow_eq_scott`: on continuous posets, $\mu^\ll$ equals the Scott topology.
- `Topology.interior_lowerApprox_subset_lowerApprox`, `Topology.upperApprox_subset_closure_lowerApprox`, `Topology.scott_lowerApprox_chain`: comparison between Scott interior/closure, $\mu^\prec$ interior/closure, and lower/upper approximations.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Meet-Continuous Preorders, L-DCPOs, and Countable Scott Test Families

`PaperLib.Order.Domain.MeetContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/MeetContinuous.lean) · 28 public theorems · 6 definitions · 780 lines

This module develops meet-continuous directed-complete preorders (`Order.IsMeetContinuousDcpo`), locally complete directed-complete partial orders (`Order.IsLDcpo`, where every principal lower set `Set.Iic r` is a complete lattice), complete Scott test families (`Order.IsCompleteScottTestFamily`), and the Miao--Xi--Li--Zhao countable Scott-test product criterion (`Topology.IsScott.scott_prod_eq_of_isCompleteScottTestFamily`). All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.IsMeetContinuousDcpo`: mixin class on a directed-complete preorder asserting that whenever `x ≤ u` for a least upper bound `u` of a nonempty directed subset `D`, `x` lies in the Scott closure of `Set.Iic x ∩ (lowerClosure D : Set P)`.
- `Order.IsLDcpo`: mixin class extending `Order.IsDirectedComplete` on a partial order by requiring every principal lower set `Set.Iic r` to admit all least upper bounds.
- `Order.IsLDcpo.completeLatticeIic`: induced `CompleteLattice` structure on `Set.Iic r` in an L-dcpo, agreeing with the ambient subtype partial order.
- `Order.IsCompleteScottTestFamily`: predicate on a family `𝒟 : Set (Set P)` of nonempty directed sets characterizing Scott openness of upper sets via inaccessibility on `𝒟`.

**Main results**

- `Order.isMeetContinuousDcpo_iff`, `Order.IsMeetContinuousDcpo.mem_closure_withScott_iff`, `Order.IsMeetContinuousDcpo.mem_closure_of_isScott`: unfolding and neighborhood/closure characterizations of meet continuity.
- `Order.IsMeetContinuousDcpo.of_isContinuousPreorder`, `Order.IsMeetContinuousDcpo.of_orderIso`, `Order.isMeetContinuousDcpo_iff_of_orderIso`, `Order.IsMeetContinuousDcpo.prod`, `Order.isMeetContinuousDcpo_set_nat`: continuity implication, order-isomorphism invariance, binary product closure, and nontrivial witness `Set ℕ`.
- `Order.isLDcpo_iff`, `Order.IsLDcpo.completeLatticeIic_toPartialOrder`, `Order.IsLDcpo.isLUB_sSup_completeLatticeIic`, `Order.isLDcpo_iff_nonempty_completeLattice`: structural characterizations of L-dcpos via complete-lattice principal ideals.
- `Order.IsLDcpo.instOfCompleteLattice`, `Order.IsLDcpo.instPUnit`, `Order.IsLDcpo.instProd`, `Order.IsLDcpo.instPi`, `Order.IsLDcpo.of_orderIso`, `Order.isLDcpo_iff_of_orderIso`: permanence across complete lattices, `PUnit`, `Prod`, `Pi`, and order isomorphisms.
- `Order.isLDcpo_set_nat`, `Order.not_isLDcpo_nat`, `Order.isDirectedComplete_nonpos_int`, `Order.isMeetContinuousDcpo_nonpos_int`, `Order.isLUB_nonempty_Iic_nonpos_int`, `Order.not_isLDcpo_nonpos_int`: positive and negative separating witnesses on `Set ℕ`, `ℕ`, and `Set.Iic (0 : ℤ)`.
- `Order.isCompleteScottTestFamily_iff`, `Order.isCompleteScottTestFamily_def`, `Order.IsCompleteScottTestFamily.nonempty_mem`, `Order.IsCompleteScottTestFamily.directedOn_mem`, `Order.IsCompleteScottTestFamily.isOpen_iff_of_isUpperSet`, `Order.IsCompleteScottTestFamily.insert_singleton`, `Order.isCompleteScottTestFamily_directed`: basic API, singleton enlargement, and maximal complete Scott test family.
- `Topology.IsScott.scott_prod_eq_of_isCompleteScottTestFamily`: if two partial orders admit countable complete Scott test families, then the Scott topology on their product coincides with the product of their Scott topologies.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### $\kappa$-Long Posets, $\omega$-CPOs, and Eventual Stabilization

`PaperLib.Order.Domain.OmegaCpo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/OmegaCpo.lean) · 44 public theorems · 2 definitions · 913 lines

This module develops $\kappa$-long ordered sets (`Order.IsKappaLong`), $\omega$-complete preorders (`Order.IsOmegaCpo`), their structural closure and order-isomorphism invariance, exact cofinality characterizations for ordinal initial segments `Set.Iio δ` (including the first uncountable ordinal `(Cardinal.aleph 1).ord`), monotone and antitone stabilization of real-valued functions on $\aleph_0$-long preorders, and sequential-continuity stabilization for maps from an $\aleph_0$-long $\omega$-cpo into a metrizable space.

**Main declarations**

- `Order.IsKappaLong`: predicate asserting that every subset $C \subseteq P$ of lifted cardinality at most $\kappa$ is bounded above, with `Order.isKappaLong_def`, `Order.isKappaLong_iff`, `Order.IsKappaLong.bddAbove`, `Order.isKappaLong_lift_iff`, `Order.IsKappaLong.mono`, `Order.IsKappaLong.nonempty`, `Order.IsKappaLong.isDirectedOrder`, `Order.isKappaLong_aleph0_iff_isCountablyDirected`, `Order.IsKappaLong.isCountablyDirected`, `OrderIso.isKappaLong_iff`, `Pi.isKappaLong`, and `OrderTop.isKappaLong`.
- `Order.IsOmegaCpo`: predicate asserting that every monotone `ℕ`-indexed sequence in a preorder admits a least upper bound, with `Order.isOmegaCpo_def`, `Order.isOmegaCpo_iff`, `Order.IsOmegaCpo.exists_isLUB_of_monotone`, `OrderIso.isOmegaCpo_iff`, `Pi.isOmegaCpo`, `CompleteLattice.isOmegaCpo`, and `Order.isKappaLong_aleph0_of_isDirectedOrder_of_isOmegaCpo`.
- `Order.isKappaLong_Iio_of_lt_cof`, `Order.isKappaLong_Iio_of_lt_orderCof`, `Order.isKappaLong_Iio_iff`, `Order.isOmegaCpo_Iio_of_aleph0_lt_cof`, `Order.isOmegaCpo_Iio_succ`, `Order.isOmegaCpo_Iio_iff`, `Order.isKappaLong_aleph0_Iio_ord_aleph_one`, `Order.isOmegaCpo_Iio_ord_aleph_one`: $\kappa$-longness and $\omega$-completeness on ordinal initial segments `Set.Iio δ` and on `(Cardinal.aleph 1).ord`.
- `Order.IsKappaLong.bddAbove_range_of_monotone_real`, `Order.IsKappaLong.bddBelow_range_of_antitone_real`, `Order.IsKappaLong.exists_forall_eq_of_monotone_real`, `Order.IsKappaLong.exists_forall_eq_of_antitone_real`: automatic boundedness and eventual stabilization of monotone and antitone real-valued functions on $\aleph_0$-long preorders.
- `Order.exists_forall_eq_of_tendsto_isLUB`: eventual stabilization of sequentially continuous maps from an $\aleph_0$-long $\omega$-cpo into a metrizable topological space.
- `Order.isKappaLong_Icc_real`, `Order.isOmegaCpo_Icc_real`, `Order.exists_isKappaLong_aleph0_isOmegaCpo_nontrivial`, `Order.not_isKappaLong_aleph0_nat`, `Order.not_isOmegaCpo_nat`, `Order.not_isKappaLong_aleph0_Iio_one_real`, `Order.not_isOmegaCpo_Iio_one_real`, `Order.not_isKappaLong_aleph0_Iio_omega0`, `Order.not_isOmegaCpo_Iio_omega0`, `Order.exists_monotone_real_bounded_not_eventually_const_nat`, `Order.exists_not_eventually_const_of_isKappaLong_not_isOmegaCpo`, `Order.exists_not_eventually_const_of_not_metrizableSpace`: nontrivial positive and sharpness witnesses.

**Sources**: Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Positive Cones and $\omega$-Continuous Linear Maps

`PaperLib.Order.Domain.PositiveCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/PositiveCone.lean) · 120 public theorems · 28 definitions · 1,244 lines

This module defines the foundational carriers and basic structural theory of $\omega$-complete positive cones (in the sense of Selinger and Ehrhard--Pagani--Tasson), together with their $\omega$-continuous linear maps, dual linear functionals, norm-contractive morphisms, and the category of positive cones. All results are universe-polymorphic and proved under standard Lean axioms.

**Main declarations**

- `Order.Precone`: cancellative zero-sum-free $\mathbb{R}_{\ge 0}$-semimodules equipped with the canonical additive partial order $a \le b \iff \exists c,\, b = a + c$, with unique subtraction `Order.Precone.coneSub` and constructor `Order.Precone.ofAddCommMonoid`.
- `Order.PositiveCone`: precones equipped with a positively homogeneous, subadditive, monotone cone norm `Order.PositiveCone.coneNorm` whose unit ball `Order.unitBall` is $\omega$-chain complete; includes `Order.IsConeBounded`, `Order.IsOrderBounded`, `Order.coneSup`, `Order.IsOmegaClosed`, and bridges `Order.isOmegaContinuous_cone_iff`, `Order.isOmegaContinuous_omegaClosed_iff`, `Order.instOrderBotUnitBall`, and `Order.instIsOmegaChainCompleteUnitBall` to `PaperLib.Order.Domain.FixedPoint`.
- `Order.IsConeLinear`, `Order.ConeLinearMap`, `Order.ConeDual`, `Order.coneDualNorm`: $\mathbb{R}_{\ge 0}$-linear $\omega$-continuous maps between positive cones and the dual cone norm on functionals into $\mathbb{R}_{\ge 0}$.
- `Order.ConeHom`, `Order.PositiveConeCat`: norm-contractive $\omega$-continuous linear morphisms and the category of positive cones.
- `Order.instPositiveConeNNReal`, `Order.ZeroCone`, `Order.ULiftCone`, `Order.unitCone`, `Order.zeroCone`: canonical universe-polymorphic instances and non-degenerate witnesses.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Riehl 2017, *Category theory in context*; [Ehrhard, Pagani & Tasson 2017](https://doi.org/10.1145/3158147), *Measurable cones and stable, measurable functions: a model for probabilistic higher-order programming*; [Bonsall 1958](https://doi.org/10.1112/plms/s3-8.1.53), *Linear Operators in Complete Positive Cones*


### Quasialgebraic Domains, Heckmann--Keimel Representation, and Quasicontinuous Frames

`PaperLib.Order.Domain.Quasialgebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Quasialgebraic.lean) · 16 public theorems · 3 definitions · 641 lines

This module develops quasialgebraic preorders (`Order.IsQuasialgebraic`), the poset of nonempty finitely generated upper sets (`Order.FinsetUpperSet`), Heckmann and Keimel's representation theorem characterizing quasicontinuous directed-complete posets via continuity of `Order.FinsetUpperSet P` (`Order.isQuasicontinuous_iff_isContinuousPreorder_finsetUpper`), and continuity of quasicontinuous frames (`Order.isContinuousPreorder_of_isQuasicontinuous_of_frame`).

**Main declarations**

- `Order.IsQuasialgebraic`, `Order.isQuasialgebraic_iff`, `Order.IsQuasialgebraic.toIsQuasicontinuous`, `Order.isQuasialgebraic_of_isCompactlyGenerated`, `OrderIso.isQuasialgebraic_iff`, `OrderIso.isQuasicontinuous_iff`: quasialgebraic preorders, bridges from compactly generated lattices and to quasicontinuous preorders, and order-isomorphism invariance.
- `Order.exists_smythPreorder_of_setWayBelow`: Smyth-cofinality lemma on directed-complete posets.
- `Order.FinsetUpperSet`, `Order.FinsetUpperSet.ofFinset`, `Order.FinsetUpperSet.ofFinset_def`, `Order.FinsetUpperSet.carrier_ofFinset`, `Order.FinsetUpperSet.le_iff`, `Order.FinsetUpperSet.ofFinset_le_ofFinset_iff`, `Order.setWayBelow_iff_wayBelow_finsetUpper`, `Order.isQuasicontinuous_iff_isContinuousPreorder_finsetUpper`: Heckmann--Keimel's characterization of quasicontinuous dcpos via `Order.FinsetUpperSet P`.
- `Order.isContinuousPreorder_of_isQuasicontinuous_of_frame`: every quasicontinuous frame is a continuous complete lattice.
- `Topology.IsScott.mem_interior_upperClosure_of_setWayBelow`: Scott-interior membership from `Order.SetWayBelow`.
- `Order.isQuasialgebraic_bool`, `Order.isQuasialgebraic_fin_three`: non-vacuity witnesses on `Bool` and `Fin 3`.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*


### Quasicontinuous and Meet-Continuous Posets and Rudin's Lemma

`PaperLib.Order.Domain.Quasicontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/Quasicontinuous.lean) · 31 public theorems · 5 definitions · 1,294 lines

This module develops the finite-subset way-below relation `Order.SetWayBelow` ($F \ll G$), the order-theoretic Rudin lemma (`Order.exists_directedOn_inter_of_filtered_finite`), quasicontinuous preorders (`Order.IsQuasicontinuous`), the Scott-openness of `{z | SetWayBelow F {z}}` on quasicontinuous preorders (`Topology.IsScott.isOpen_setOf_setWayBelow`), meet-continuous preorders (`Order.IsMeetContinuous`) with their meet-semilattice distributive characterization (`Order.isMeetContinuous_iff_isLUB_inf`), and the Gierz--Lawson theorem proving that every meet-continuous quasicontinuous dcpo is a continuous dcpo (`Order.isContinuousPreorder_of_isQuasicontinuous_of_isMeetContinuous`), together with `[Nontrivial]` separating witnesses.

**Main declarations**

- `Order.SetWayBelow`: finite/subset way-below relation `F ≪ G` asserting that every nonempty directed subset admitting a least upper bound above some element of `G` meets `↑F`, with `_def`, `_iff`, monotonicity, singleton reduction to `Order.WayBelow`, finite-subset union/interpolation, and Scott-interior sufficiency.
- `Order.exists_directedOn_inter_of_filtered_finite`: **Order-Theoretic Rudin Lemma** — for any filtered family `ℱ` of nonempty finite subsets (under upward-closure inclusion) and any lower set `C` meeting every `↑F`, there exists a nonempty directed subset `D ⊆ C ∩ ⋃₀ ℱ` meeting every `↑F` for `F ∈ ℱ`.
- `Order.IsQuasicontinuous`, `Order.isQuasicontinuous_iff`: quasicontinuous preorders and their interpolation theorem `Order.IsQuasicontinuous.exists_between`.
- `Topology.IsScott.isOpen_setOf_setWayBelow`, `Topology.IsScott.isTopologicalBasis_setOf_setWayBelow`: Scott-openness of `{z | SetWayBelow F {z}}` and the Scott-topology basis of upper closures of finite sets `↑F ≪ {x}` on quasicontinuous preorders.
- `Order.IsMeetContinuous`, `Order.isMeetContinuous_iff`, `Order.isMeetContinuous_iff_isLUB_inf`: meet-continuous preorders and the distributive equivalence `x ⊓ ⨆ D = ⨆ d ∈ D, x ⊓ d` on meet-semilattice dcpos.
- `Order.isContinuousPreorder_of_isQuasicontinuous_of_isMeetContinuous`, `Order.isContinuousPreorder_iff_isQuasicontinuous_of_isMeetContinuous`: a meet-continuous dcpo is continuous if and only if it is quasicontinuous.
- `Nat.instIsQuasicontinuous`, `Nat.instIsMeetContinuous`, `Order.DoubleChainDcpo`: `[Nontrivial]` positive witness (`ℕ`) and negative witness (the double-chain dcpo `Order.DoubleChainDcpo` which is quasicontinuous and locally finitary compact in its Scott topology, yet fails both meet-continuity and continuity).

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Venugopalan 1990](https://doi.org/10.1007/bf02573390), *Quasicontinuous posets*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Xu & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107080), *On topological Rudin's lemma, well-filtered spaces and sober spaces*


### Continuous and Algebraic Dcpos, Domain Bases, and Rounded Ideal Completions

`PaperLib.Order.Domain.RoundedIdealCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/RoundedIdealCompletion.lean) · 51 public theorems · 8 definitions · 856 lines

This module develops foundational domain theory for continuous and algebraic directed-complete posets (dcpos), domain-theoretic bases, the Scott topology on posets and dcpos, Kuratowski finiteness in powerset and Sierpiński domains, and rounded ideal completions of abstract bases.

**Main definitions**

- `PaperLib.Order.IsSemidirected`, `PaperLib.Order.semidirectedSup`: semidirected subsets and their directed suprema in pointed dcpos.
- `PaperLib.Order.IsKuratowskiFinite`, `PaperLib.Order.Sierpinski`: Kuratowski finiteness for subsets and the Sierpiński domain `Set Unit`.
- `PaperLib.Order.IsAbstractBasis`, `PaperLib.Order.RoundedIdeal`, `PaperLib.Order.RoundedIdeal.dirSup`, `PaperLib.Order.RoundedIdeal.principal`: abstract bases and their rounded ideal completions.

**Main results**

- **Semidirected subsets and pointed dcpos**: `PaperLib.Order.directedOn_insert_bot`, `PaperLib.Order.isLUB_semidirectedSup`, and `PaperLib.Order.isDirectedComplete_and_orderBot_iff_semidirected`, characterizing pointed dcpos as posets in which every semidirected subset admits a least upper bound.
- **Way-below characterizations and monotonicity**: `PaperLib.Order.wayBelow_iff_directedSup`, `PaperLib.Order.le_wayBelow_trans`, and `PaperLib.Order.wayBelow_le_trans`.
- **Scott topology on preorders and dcpos**: `PaperLib.Topology.isClosed_scott_iff`, `PaperLib.Topology.isOpen_scott_iff`, `PaperLib.Topology.isClosed_Iic_scott`, `PaperLib.Topology.isOpen_wayBelowIoi_scott`, `PaperLib.Topology.isTopologicalBasis_wayBelowIoi_scott`, and `PaperLib.Topology.isClosed_compl_of_isOpen_scott`.
- **Domain bases of continuous and algebraic posets**: `PaperLib.Order.isContinuousPreorder_iff_exists_isDomainBasis`, `PaperLib.Order.isAlgebraicPreorder_iff_exists_compact_basis`, `PaperLib.Topology.isTopologicalBasis_wayBelowIoi_of_isDomainBasis`, `PaperLib.Topology.exists_isTopologicalBasis_scott_not_isDomainBasis` (showing that a Scott-topological basis of way-below upper cones need not arise from a domain basis when a compact element is omitted), `PaperLib.Order.isDomainBasis_inter_nonempty_of_isOpen`, `PaperLib.Order.isDomainBasis_scott_closure_eq_univ`, `PaperLib.Order.IsDomainBasis.exists_between`, `PaperLib.Order.le_iff_forall_wayBelow`, and `PaperLib.Order.le_iff_forall_wayBelow_basis`.
- **Kuratowski finiteness, powerset domain, and Sierpiński domain**: `PaperLib.Order.isCompactElement_set_iff_isKuratowskiFinite`, `PaperLib.Order.set_isAlgebraicPreorder`, and `PaperLib.Order.sierpinski_isCompactElement_iff`.
- **Abstract bases and rounded ideal completions**: `PaperLib.Order.RoundedIdeal.instIsDirectedComplete`, `PaperLib.Order.RoundedIdeal.isDomainBasis_range_principal`, `PaperLib.Order.RoundedIdeal.isContinuousPreorder`, `PaperLib.Order.RoundedIdeal.isAlgebraicPreorder_of_reflexive`, `PaperLib.Order.RoundedIdeal.isCompactElement_iff_of_reflexive`, `PaperLib.Order.isAbstractBasis_wayBelow`, and `PaperLib.Order.RoundedIdeal.isScottRetract_wayBelow`.

**Literature-linked results**

- *theorem, exact match* — Basis characterizations of continuous and algebraic preorders, openness of way-above cones in the Scott topology, and continuity/retract properties of rounded ideal completions. (9 declarations; Gierz, Hofmann, Keimel et al. 1980)
- *theorem, close match* — Characterization of compact elements of powersets as finite sets and compact elements of the Sierpinski space. (2 declarations; Scott 1972)

**Sources**: [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous Lattices and Domains*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Scott 1972](https://doi.org/10.1007/bfb0073967), *Continuous lattices*


### Scott-Closed Approximation on Lower-Set Lattices

`PaperLib.Order.Domain.ScottClosedApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ScottClosedApprox.lean) · 32 public theorems · 4 definitions · 564 lines

This module develops Scott-closed approximation relations on complete lattices under standard Lean axioms — both Erné's all-Scott-closed convention (`Order.ScottClosedBelow`, $\prec_M$) and Ho–Zhao's nonempty Scott-closed convention (`Order.Beneath`, $\prec_M^+$) — together with the corresponding continuity notions (`Order.IsScottClosedContinuous`, `Order.IsCContinuous`).

**Main definitions**

- `Order.ScottClosedBelow`, `Order.Beneath`: the Scott-closed approximation relations $\prec_M$ (all Scott-closed test sets) and $\prec_M^+$ (nonempty Scott-closed test sets) on a complete lattice, with unfolding, topological closedness, auxiliary (`le`, `mono`, `trans`), and Scott-closed lower-section lemmas.
- `Order.IsScottClosedContinuous`, `Order.IsCContinuous`: continuity classes for `ScottClosedBelow` and `Beneath`, with unfolding equivalences.

**Main results**

- `Order.beneath_iff_scottClosedBelow_or_eq_bot`: `Beneath a b ↔ ScottClosedBelow a b ∨ (a = ⊥ ∧ b = ⊥)`.
- `Order.isCContinuous_iff_isScottClosedContinuous`, `Order.exists_between_beneath_iff_scottClosedBelow`: equivalence of $C$-continuity and Scott-closed continuity, and equivalence of interpolation at nonzero left endpoints.
- `LowerSet.isCompactElement_lowerClosure_of_finite`, `LowerSet.instIsCompactlyGenerated`, `LowerSet.instHasCountableBasis`: compactness of finitely generated lower sets `lowerClosure s`, algebraicity of `LowerSet Q`, and countable domain basis when `Q` is countable.
- `PaperLib.LowerSet.scottClosedBelow_iff_forall_finite_bddAbove`: `ScottClosedBelow A E` holds iff every finite subset of `A` has an upper bound in `E`.
- `PaperLib.LowerSet.isScottClosedContinuous`, `PaperLib.LowerSet.isCContinuous`: every lower-set lattice `LowerSet Q` is Scott-closed continuous and $C$-continuous.
- `Order.not_isScottClosedContinuous_opens_cantor`, `Order.not_isCContinuous_opens_cantor`: `[Nontrivial]` counterexample showing that `TopologicalSpace.Opens (ℕ → Bool)` is neither Scott-closed continuous nor $C$-continuous.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Scott Induction and Admissible Subsets on Omega-Chain-Complete Domains

`PaperLib.Order.Domain.ScottInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/ScottInduction.lean) · 31 public theorems · 3 definitions · 442 lines

This module develops Scott-admissible (inclusive / chain-closed and pointed) subsets, Kleene's least fixpoint `PaperLib.Order.Domain.kleeneLfp` on omega-chain-complete partial orders with a bottom element, the abstract **Scott induction principle** (`PaperLib.Order.Domain.scott_induction`), closure properties of admissible subsets, and pointwise lifts to arbitrary dependent product domains `(i : ι) → D i` (providing multi-dimensional Scott induction `PaperLib.Order.Domain.scott_induction_pi`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.Domain.IsScottAdmissible`: pointedness and chain-closure predicate for subsets of a preordered space with `⊥`, with closure under intersections, strict `ω`-continuous preimages, `Set.Iic`, and inequalities/equalities.
- `PaperLib.Order.Domain.kleeneLfp`: explicit Kleene least fixpoint `omegaSup (fun n ↦ f^[n] ⊥)` of an `ω`-continuous endomap `f`.

**Main results**

- `PaperLib.Order.Domain.scott_induction`, `PaperLib.Order.Domain.mem_of_isLeast_fixedPoints_of_isScottAdmissible`: abstract Scott induction principles.
- `PaperLib.Order.Domain.instIsOmegaChainCompletePi`, `PaperLib.Order.Domain.scott_induction_pi`: pointwise `ω`-chain completeness and multi-dimensional Scott induction on dependent products.
- `PaperLib.Order.Domain.not_isScottAdmissible_finite_set_nat`, `PaperLib.Order.Domain.not_mem_scott_induction_without_bot`, `PaperLib.Order.Domain.scott_induction_even_set_nat_example`: counterexamples and application example on `Set ℕ`.

**Sources**: Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*


### Sequentially Chain-Complete Posets and Kleene's Fixed-Point Theorem

`PaperLib.Order.Domain.SeqChainComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/SeqChainComplete.lean) · 19 public theorems · 4 definitions · 363 lines

This module develops sequential chain completeness (`Order.IsSeqChainComplete`), sequential order continuity (`Order.IsSeqOrderContinuous`), Kleene's fixed-point theorem on sequentially chain-complete partial orders (`Order.exists_mem_fixedPoints_of_isSeqOrderContinuous`), and pre-fixed-point induction (`Order.le_prefixed_of_monotone_of_isLUB_iterate`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Order.IsSeqChainComplete`: mixin class asserting that every monotone `ℕ`-indexed sequence admits a least upper bound, with chosen supremum `Order.seqChainSup`, characterizations `Order.isSeqChainComplete_def` and `Order.isSeqChainComplete_iff`, `Order.isLUB_seqChainSup`, and bridges from `Order.IsChainComplete`, `OmegaCompletePartialOrder`, and `OrderIso`.
- `Order.IsSeqOrderContinuous`: predicate asserting that a self-map preserves least upper bounds of monotone `ℕ`-indexed sequences, with `Order.isSeqOrderContinuous_def` and `Order.isSeqOrderContinuous_iff`.
- `Order.stepUnitInterval`: monotone threshold step map on `unitInterval` separating monotonicity from sequential order continuity.

**Main results**

- `Order.IsSeqOrderContinuous.monotone`, `Order.isSeqOrderContinuous_id`, `Order.IsSeqOrderContinuous.comp`: monotonicity and closure properties of sequential order continuity.
- `Order.mem_fixedPoints_of_isSeqOrderContinuous`, `Order.le_prefixed_of_monotone_of_isLUB_iterate`, `Order.isLeast_fixedPoints_Ici_of_monotone_of_isLUB_iterate`, `Order.exists_mem_fixedPoints_of_isSeqOrderContinuous`: Kleene's fixed-point theorem and pre-fixed-point induction on sequentially chain-complete partial orders.
- `Order.isSeqChainComplete_unitInterval`, `Order.not_isSeqChainComplete_nat`, `Order.monotone_stepUnitInterval`, `Order.not_isSeqOrderContinuous_stepUnitInterval`: separating `[Nontrivial]` witnesses.

**Sources**: Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Abramsky, Gabbay & Maibaum 1994, *Handbook of Logic in Computer Science, Vol. 3: Semantic Structures*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*


### Discrete Distributions, Subprobability Valuations, and Choquet Integration

`PaperLib.Order.Domain.SubprobValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/SubprobValuation.lean) · 73 public theorems · 16 definitions · 1,364 lines

Foundational theory of discrete dcpos (`Order.DiscreteDcpo`), discrete subprobability distributions (`Order.DiscreteSubprobDist`), continuous subprobability valuations on topological spaces (`Order.SubprobValuation`) and on dcpos equipped with the Scott topology (`Order.DcpoSubprobValuation`), simple valuations (`Order.SubprobValuation.IsSimpleValuation`), and Choquet integration of lower semicontinuous `[0, 1]`-valued maps (`Order.SubprobValuation.choquetIntegral`). All proofs use standard Lean axioms only.

**Main declarations**

- `Order.DiscreteDcpo`, `Order.DiscreteDcpo.equiv`, `Order.discreteDcpoFunctor`: discrete dcpos with equality order, directed-completeness, continuity, and the functor `Type u ⥤ Order.DcpoCat`.
- `Order.DiscreteSubprobDist`, `Order.DiscreteSubprobDist.zero`, `Order.DiscreteSubprobDist.dirac`: discrete subprobability distributions with pointwise `PartialOrder`, `IsDirectedComplete`, and `Kegelspitze` instances.
- `Order.SubprobValuation`, `Order.SubprobValuation.zero`, `Order.SubprobValuation.dirac`, `Order.SubprobValuation.finSum`, `Order.SubprobValuation.IsSimpleValuation`, `Order.DcpoSubprobValuation`: subprobability valuations with pointwise `Kegelspitze` structure and finite subconvex combinations of point masses.
- `Order.SubprobValuation.choquetIntegral`, `Order.SubprobValuation.choquetIntegral_zero`, `Order.SubprobValuation.choquetIntegral_dirac`, `Order.SubprobValuation.choquetIntegral_convComb`, `Order.SubprobValuation.choquetIntegral_mono_left`, `Order.SubprobValuation.choquetIntegral_mono_right`, `Order.SubprobValuation.scottContinuous_choquetIntegral_left`, `Order.SubprobValuation.scottContinuous_choquetIntegral_right`, `Order.SubprobValuation.choquetIntegralScott`: Choquet integration and its linearity, monotonicity, and separate Scott-continuity in both the valuation and the integrand.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Alvarez-Manilla, Jung & Keimel 2004](https://doi.org/10.1016/j.tcs.2004.06.021), *The probabilistic powerdomain for stably compact spaces*; [Keimel & Plotkin 2017](https://doi.org/10.23638/lmcs-13(1:2)2017), *Mixed powerdomains for probability and nondeterminism*


### The Subprobability Valuation Monad on Dcpos

`PaperLib.Order.Domain.SubprobValuationMonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/SubprobValuationMonad.lean) · 41 public theorems · 9 definitions · 1,354 lines

Develops separate-to-joint Scott-continuity and the sub-dcpo (`DirSupClosed`) API, finite averaging linearity and change of variables for Choquet integration, and the Kleisli extension, functoriality, and monad structure of the continuous subprobability valuation monad `DcpoSubprobValuation` on `Order.DcpoCat`. All proofs use standard Lean axioms only.

**Main declarations**

- `Order.scottContinuous_prod_iff`, `Order.dirSupClosed_preimage`, `Order.dirSupClosed_eqLocus`, `Order.isDirectedComplete_of_dirSupClosed`, `Order.scottContinuous_subtypeVal_of_dirSupClosed`, `Order.scottContinuous_subtypeMk_of_val`: separate-to-joint Scott-continuity and sub-dcpo (`DirSupClosed`) API.
- `Order.SubprobValuation.indicatorOpen`, `Order.SubprobValuation.choquetIntegral_indicatorOpen`, `Order.SubprobValuation.choquetIntegral_avg`, `Order.SubprobValuation.choquetIntegral_midpoint`: indicator identity and finite averaging linearity of Choquet integration.
- `Order.SubprobValuation.diracHom`, `Order.SubprobValuation.kleisliExtend`, `Order.SubprobValuation.kleisliExtend_dirac`, `Order.SubprobValuation.kleisliExtend_unit`, `Order.SubprobValuation.kleisliExtend_comp`, `Order.SubprobValuation.map`, `Order.SubprobValuation.join`, `Order.subprobValuationFunctor`, `Order.subprobValuationMonad`: the probabilistic subprobability valuation monad on `Order.DcpoCat`.

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Alvarez-Manilla, Jung & Keimel 2004](https://doi.org/10.1016/j.tcs.2004.06.021), *The probabilistic powerdomain for stably compact spaces*; [Keimel & Plotkin 2017](https://doi.org/10.23638/lmcs-13(1:2)2017), *Mixed powerdomains for probability and nondeterminism*


### Countable Chain Completeness and the Tarski–Kantorovich Fixed-Point Principle

`PaperLib.Order.Domain.TarskiKantorovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/TarskiKantorovich.lean) · 86 public theorems · 14 definitions · 909 lines

This module develops countable chain completeness (`Order.IsCountableChainComplete`), sequential infimum completeness (`Order.IsSeqInfComplete`), equivalence of countable chain completeness with `Order.IsOmegaCpo` (`PaperLib.Order.Domain.OmegaCpo`), countable-chain continuity (`Order.IsCountableChainContinuous`), sequential supremum and infimum continuity (`Order.IsSeqSupContinuous`, `Order.IsSeqInfContinuous`), the Tarski–Kantorovich fixed-point principle above a post-fixed seed (and its dual greatest-fixed-point principle below a pre-fixed seed), and the Jachymski–Gajek–Pokarowski finite-fibre characterization of $\supseteq$-continuity for direct image operators on power sets.

**Main declarations**

- `Order.IsCountableChainComplete`, `Order.IsSeqInfComplete`: mixin classes for suprema of nonempty countable chains and infima of antitone sequences, bridging to `Order.IsOmegaCpo`, `Order.isCountableChainComplete_iff_isOmegaCpo`, `Order.countableChainSup`, `Order.seqSup`, `Order.seqInf`, instances from `Order.IsChainComplete`, `CompleteLattice`, and `OmegaCompletePartialOrder`, and `Order.IsOmegaCpo.toOmegaCompletePartialOrder`.
- `Order.IsCountableChainContinuous`, `Order.IsSeqSupContinuous`, `Order.IsSeqInfContinuous`: predicates for preservation of suprema of nonempty countable chains and monotone sequences (and infima of antitone sequences), with `Order.IsCountableChainContinuous.monotone`, `Order.IsCountableChainContinuous.of_scottContinuous`, `Order.IsSeqSupContinuous.of_scottContinuous`, `Order.isCountableChainContinuous_iff_isSeqSupContinuous`, and `Order.isSeqSupContinuous_iff_ωScottContinuous`.
- `Order.monotone_iterate_of_le_map`, `Order.isFixedPt_of_isLUB_iterate`, `Order.isLeast_prefixedPoint_of_isLUB_iterate`, `Order.isLeast_fixedPoint_of_isLUB_iterate`, `Order.iterateSup`, `Order.isFixedPt_iterateSup`, `Order.isLeast_prefixedPoint_iterateSup`, `Order.isLeast_fixedPoint_iterateSup`, `Order.isLeast_fixedPoint_of_isCountableChainContinuous`: **Tarski–Kantorovich Fixed-Point Principle** on partial orders.
- `Order.antitone_iterate_of_map_le`, `Order.isGreatest_fixedPoint_of_antitone_isGLB`, `Order.iterateInf`, `Order.isFixedPt_iterateInf`, `Order.isGreatest_postfixedPoint_iterateInf`, `Order.isGreatest_fixedPoint_of_isSeqInfContinuous`: dual antitone / greatest-fixed-point Tarski–Kantorovich theorems below a pre-fixed seed `F a ≤ a`.
- `Set.forall_antitone_image_iInter_eq_iff_finite_preimage`, `Set.isSeqInfContinuous_image_iff_finite_preimage`, `Set.isCountableChainContinuous_orderDual_image_iff_finite_preimage`: **Jachymski–Gajek–Pokarowski Theorem** characterizing preservation of decreasing countable intersections (equivalently $\supseteq$-continuity) of `A ↦ f '' A` by finiteness of fibres.
- Concrete nontrivial positive and negative benchmark witnesses on `Set.Iio (Cardinal.aleph 1).ord`, `Set ℕ`, and `WithTop ℕ`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; [Cousot & Cousot 1979](https://doi.org/10.2140/pjm.1979.82.43), *Constructive versions of Tarski’s fixed point theorems*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*


### Way-Below Interpolation, Scott Continuity, and Continuous Domains

`PaperLib.Order.Domain.WayBelowInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/WayBelowInterpolation.lean) · 63 public theorems · 12 definitions · 1,377 lines

This module develops continuous domain theory over directed-complete partial orders (dcpos) using standard Lean axioms: strong way-below interpolation, Scott-open bases, characterizations of Scott continuity, complete distributivity of Scott opens, completely prime filters and their Hofmann--Mislove correspondence, and explicit continuous non-algebraic real-interval domains.

**Main definitions**

- `PaperLib.Order.WayBelowInterpolation.wayBelowOpen`: basic Scott-open way-below upper set.
- `PaperLib.Order.WayBelowInterpolation.completelyDistribLatticeScottOpens`: explicit `CompletelyDistribLattice` structure on `Opens (Topology.WithScott D)`.
- `PaperLib.Order.WayBelowInterpolation.pointCompletelyPrimeFilter` and `PaperLib.Order.WayBelowInterpolation.pointScottOpenFilter`: principal point neighborhood filters.
- `PaperLib.Order.WayBelowInterpolation.completelyPrimeFilterOrderIso` and `PaperLib.Order.WayBelowInterpolation.localePointOrderIso`: canonical order isomorphisms identifying a continuous dcpo `D` with the completely prime filters and locale points of its Scott-open frame.

**Main results**

- `PaperLib.Order.WayBelowInterpolation.wayBelow_continuousDcpo_interpolation`: binary, finite-set, ascending/descending countable-chain, and round-filter Urysohn interpolation.
- `PaperLib.Order.WayBelowInterpolation.isTopologicalBasis_wayBelowIoi_domainBasis`: open basis theorem for arbitrary domain bases in the Scott topology.
- `PaperLib.Order.WayBelowInterpolation.scottContinuous_iff_wayBelow_filteredLift`, `PaperLib.Order.WayBelowInterpolation.scottContinuous_iff_doubleBasis_filteredLift`, and `PaperLib.Order.WayBelowInterpolation.scottContinuous_iff_preimage_wayBelowIoi`: characterizations of `ScottContinuous` maps on continuous partial orders.
- `PaperLib.Order.WayBelowInterpolation.isCompletelyDistributive_scottOpens`, `PaperLib.Order.WayBelowInterpolation.wayBelow_scottOpens_iff_exists_isCompactSaturated`, and `PaperLib.Order.WayBelowInterpolation.isCompletelyPrimeFilter_scottOpenFilter_iff_kernel`: complete distributivity, way-below characterization, and Hofmann--Mislove kernel equivalence for `Opens (Topology.WithScott D)`.
- `PaperLib.Order.WayBelowInterpolation.isContinuousPreorder_nonemptyInterval_real_od`, `PaperLib.Order.WayBelowInterpolation.not_isAlgebraicPreorder_nonemptyInterval_real_od`, `PaperLib.Order.WayBelowInterpolation.isContinuousPreorder_nonemptyInterval_Icc_od`, and `PaperLib.Order.WayBelowInterpolation.isCompactElement_nonemptyInterval_Icc_od_iff`: unpointed and pointed continuous non-algebraic real-interval domains.

**Literature-linked results**

- *theorem, close match* — Strong interpolation properties for way-below, complete distributivity and spatiality of Scott opens, and the continuous non-algebraic real-interval domain witness. (8 declarations; Hofmann & Lawson 1978)
- *theorem, close match* — Characterization of completely prime Scott-open filters in terms of irreducible/singleton compact saturated kernels. (2 declarations; Hofmann & Mislove 1981; Johnstone 1982)

**Sources**: [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous Lattices and Domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Hofmann & Lawson 1978](https://doi.org/10.1090/s0002-9947-1978-0515540-7), *The Spectral Theory of Distributive Continuous Lattices*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; Johnstone 1982, *Stone Spaces*


### Weak Way-Below Relation, Exact Posets, Weak Domains, and the WWB Topology

`PaperLib.Order.Domain.WeakWayBelow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/WeakWayBelow.lean) · 51 public theorems · 9 definitions · 999 lines

Under standard Lean axioms, this module develops the weak way-below relation `PaperLib.Order.WeakWayBelow` ($x \ll_w y$, testing only against nonempty upward-directed subsets whose least upper bound is $y$ itself), its lower and upper cones `PaperLib.Order.weakWayBelowIio` ($\twoheaddownarrow_w x$) and `PaperLib.Order.weakWayBelowIoi` ($\twoheaduparrow_w x$), Mushburn's basic properties (`PaperLib.Order.WayBelow.weakWayBelow`, `PaperLib.Order.WeakWayBelow.le`, `PaperLib.Order.WeakWayBelow.mono_left`, `PaperLib.Order.bot_weakWayBelow`), coincidence with `Order.WayBelow` on continuous preorders (`PaperLib.Order.weakWayBelow_iff_wayBelow_of_isContinuousPreorder`), and the Coecke–Martin characterization (`PaperLib.Order.weakWayBelow_iff_wayBelow_iff_trans_right`).

**Main definitions**

- `PaperLib.Order.WeakWayBelow`, `PaperLib.Order.weakWayBelowIio`, `PaperLib.Order.weakWayBelowIoi`: the weak way-below relation $x \ll_w y$ and its lower and upper cones.
- `PaperLib.Order.IsExact`, `PaperLib.Order.IsWeaklyIncreasing`, `PaperLib.Order.IsWeakDomain`: exact preorders, preorders with weakly increasing $\ll_w$, and weak domains.
- `PaperLib.Topology.wwbBasis`, `PaperLib.Topology.wwb`, `PaperLib.Topology.HasWWBTopology`: the weak way-below (WWB) topology and its canonical upper-cone subbasis.

**Main results**

- `PaperLib.Order.WayBelow.weakWayBelow`, `PaperLib.Order.WeakWayBelow.le`, `PaperLib.Order.WeakWayBelow.mono_left`, `PaperLib.Order.bot_weakWayBelow`: Mushburn's basic laws for $\ll_w$.
- `PaperLib.Order.weakWayBelow_iff_wayBelow_of_isContinuousPreorder`, `PaperLib.Order.weakWayBelow_iff_wayBelow_iff_trans_right`: coincidence of $\ll_w$ and $\ll$ on continuous preorders and Coecke–Martin's right-monotonicity characterization.
- `PaperLib.Order.isExact_iff_exists_directedOn_subset_weakWayBelowIio`, `PaperLib.Order.WeakWayBelow.exists_between`: Shen–Wu–Zhao's directed-subset characterization of exact preorders and interpolation of $\ll_w$.
- `PaperLib.Topology.hasWWBTopology_of_isExact`, `PaperLib.Topology.isOpen_iff_wwb_of_isExact`, `PaperLib.Topology.wwb_le_scott_of_isExact`, `PaperLib.Topology.isOpen_wwb_of_isOpen_scott_of_isExact`, `PaperLib.Topology.wwb_eq_scott_of_isContinuousPreorder`: Mushburn's basis theorem, openness characterization, comparison with the Scott topology, and equality on continuous preorders.
- `PaperLib.Order.wayBelow_of_weakWayBelow_of_scottClosure`, `PaperLib.Order.isContinuousPreorder_of_exact_weaklyIncreasing_scottClosure`: the Shen–Wu–Zhao continuity recovery theorem from Scott-closure meet-continuity.
- `[Nontrivial]` separation witnesses: `PaperLib.Order.isWeakDomain_bool`, `PaperLib.Topology.hasWWBTopology_bool`, `PaperLib.Order.not_isWeakDomain_nat`, `PaperLib.Order.not_isExact_withTop_nat_sum_nat`, `PaperLib.Order.isWeakDomain_punctured_bool_mul_withTop_nat`, `PaperLib.Topology.wwb_lt_scott_punctured_bool_mul_withTop_nat`, `PaperLib.Order.isExact_withTop_punctured`, and `PaperLib.Order.not_isWeaklyIncreasing_withTop_punctured`.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


