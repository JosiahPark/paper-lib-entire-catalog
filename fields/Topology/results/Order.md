# Order

Area `PaperLib.Topology.Order` of DeepMind's PaperLib: 24 modules, 827 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AronszajnContinuum` | 30 | Aronszajn Continua and ZFC Construction from an Aronszajn Tree |
| `CompleteSemilattice` | 16 | Complete Semilattices, Lawson Compactness, and the Flat Countable Domain |
| `DedekindCompletion` | 59 | Dedekind Completion Topology, Subspace Order Criteria, and First Countability of LOTS |
| `FrechetLSpace` | 27 | Fréchet $\mathcal{L}$-Spaces and Ordered $\mathcal{L}$-Metric Spaces |
| `GeneralizedOrderedSpace` | 65 | Generalized Ordered Spaces, Cantor Cut Maps, and Tkachuk--Wilson's Theorem |
| `Hypercontinuous` | 24 | Hypercontinuous Preorders, $C$-Space Order Topologies, and Irreducible Closed Sets |
| `IntervalTopology` | 60 | Frink's Interval Topology and the Frink–Birkhoff Lattice Compactness Theorem |
| `LinearContinuum` | 53 | Linear Continua, Haar--König Compactness, and the Lexicographic Unit Square |
| `LongLine` | 55 | The Closed Long Ray and the Long Line |
| `LowerScottSpectrum` | 13 | Spatial Frames, Scott Sobriety Permanence, and Countable Open-Set Frames |
| `LowerSetOrdinal` | 42 | Covering Properties of Linearly and Well-Ordered Lower-Set Topologies |
| `LowerSpectral` | 53 | Sobriety and Priestley Spectrality of the Lower Topology |
| `Nachbin` | 44 | Nachbin's Theory of Compact Ordered Spaces and Priestley Cube Characterizations |
| `PelegNachbin` | 7 | Peleg–Debreu and Nachbin Continuous Order Representations |
| `ScottExponential` | 27 | Scott Exponentials, Complete Distributivity, and Scott-Closed Sub-dcpos |
| `ScottLawson` | 44 | Scott and Lawson Topologies on Continuous and Algebraic Posets |
| `SoberMonotoneConvergence` | 8 | Sober Spaces as Monotone Convergence Spaces and Core-Compact Scott Products |
| `SorgenfreyLine` | 44 | The Sorgenfrey Line |
| `SorgenfreyPlane` | 5 | Hereditary Normality of the Sorgenfrey Line and Non-Normality of the Sorgenfrey Plane |
| `SuslinLine/Basic` | 17 | Cardinal Invariants, Interval Decompositions, and Kunen Reductions of Suslin Lines |
| `SuslinLine/Defs` | 60 | Aronszajn Lines, Suslin Lines, Left-Separated Spaces, and Hereditary Lindelöfness |
| `WebSpace/Basic` | 14 | Continuous Meet-Semilattices, Locally Compact Open Frames, and Finite Web Spaces |
| `WebSpace/Defs` | 20 | $\kappa$-Meets, $\kappa$-Web Spaces, and $\kappa$-Meet-Subsemilattice Bases |
| `WellOrderedSet` | 40 | Well-Ordered Subsets of Linearly Ordered Spaces |

### Aronszajn Continua and ZFC Construction from an Aronszajn Tree

`PaperLib.Topology.Order.AronszajnContinuum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/AronszajnContinuum.lean) · 30 public theorems · 10 definitions · 1,460 lines

Defines Aronszajn continua (`TopologicalSpace.IsAronszajnContinuum`), connects compact connected Suslin lines to Aronszajn continua, and gives a ZFC construction of an Aronszajn continuum without separable nonempty open intervals from the $\mathbb{Z}$-valued Aronszajn subtree `Order.aronszajnIntSubtree`:

1. **Definition and structural API (`TopologicalSpace.IsAronszajnContinuum`)**: An Aronszajn continuum is a nondegenerate compact connected linearly ordered topological space (`OrderTopology L`, `CompactSpace L`, `ConnectedSpace L`, `Nontrivial L`) that is first-countable, has weight $\aleph_1$, and has the property that the closure of every countable subset is second-countable. From this we deduce linear continuity, dense ordering, non-separability, and the absence of $\omega_1$ and $\omega_1^*$ order embeddings.
2. **Countable-jumps second-countability criterion and Suslin continuum bridge**: Every linearly ordered topological space containing a countable dense subset and only countably many jumps $(a, b)$ with $(a, b) = \emptyset$ is second-countable (`OrderTopology.secondCountableTopology_of_countable_dense_countable_jumps`). Consequently, every compact connected nontrivial Suslin line is an Aronszajn continuum (`TopologicalSpace.IsSuslinLine.isAronszajnContinuum`).
3. **ZFC construction (`TopologicalSpace.AronszajnIntLine`, `TopologicalSpace.AronszajnContinuum`)**: Ordering `Order.aronszajnIntSubtree` lexicographically after shifting values away from $0$ and padding with $0$ produces a densely ordered, endpoint-free Aronszajn line (`TopologicalSpace.AronszajnIntLine`) with no separable nonempty open intervals. Its Dedekind completion `TopologicalSpace.AronszajnContinuum` is a ZFC Aronszajn continuum with no separable nonempty open intervals (`TopologicalSpace.exists_aronszajnContinuum_noSeparableIoo`), contrasting with `unitInterval` and `ℝ`.

**Main declarations**

- **Aronszajn continua**: `TopologicalSpace.IsAronszajnContinuum`, `TopologicalSpace.isAronszajnContinuum_def`, `TopologicalSpace.isAronszajnContinuum_iff`, `TopologicalSpace.IsAronszajnContinuum.orderTopology`, `TopologicalSpace.IsAronszajnContinuum.compactSpace`, `TopologicalSpace.IsAronszajnContinuum.connectedSpace`, `TopologicalSpace.IsAronszajnContinuum.nontrivial`, `TopologicalSpace.IsAronszajnContinuum.firstCountableTopology`, `TopologicalSpace.IsAronszajnContinuum.topologicalWeight_eq_aleph_one`, `TopologicalSpace.IsAronszajnContinuum.secondCountableTopology_closure_of_countable`, `TopologicalSpace.IsAronszajnContinuum.isLinearContinuum`, `TopologicalSpace.IsAronszajnContinuum.denselyOrdered`, `TopologicalSpace.IsAronszajnContinuum.not_separableSpace`, `TopologicalSpace.IsAronszajnContinuum.isEmpty_omega1_embedding`, `TopologicalSpace.IsAronszajnContinuum.isEmpty_omega1_dual_embedding`.
- **Second-countability and Suslin bridge**: `OrderTopology.secondCountableTopology_of_countable_dense_countable_jumps`, `TopologicalSpace.IsSuslinLine.secondCountableTopology_closure_of_countable`, `TopologicalSpace.IsSuslinLine.isAronszajnContinuum`.
- **ZFC Aronszajn line and continuum**: `TopologicalSpace.AronszajnIntLine`, `TopologicalSpace.isAronszajnLine_aronszajnIntLine`, `TopologicalSpace.mk_aronszajnIntLine`, `TopologicalSpace.not_separableSpace_Ioo_aronszajnIntLine`, `TopologicalSpace.AronszajnContinuum`, `TopologicalSpace.isAronszajnContinuum_aronszajnContinuum`, `TopologicalSpace.not_separableSpace_Ioo_aronszajnContinuum`, `TopologicalSpace.exists_aronszajnContinuum`, `TopologicalSpace.exists_aronszajnContinuum_noSeparableIoo`, `TopologicalSpace.not_isAronszajnContinuum_unitInterval`, `TopologicalSpace.not_isAronszajnContinuum_real`.

**Literature-linked results**

- *theorem, exact match* — Proves that every compact connected nontrivial Suslin line is an Aronszajn continuum and establishes in ZFC the existence of an Aronszajn continuum with no separable nonempty open intervals. (7 declarations; Todorčević 1984; Kunen 1980; Jech 2003)

**Sources**: [Todorčević 1984](https://doi.org/10.1016/b978-0-444-86580-9.50009-4), *Trees and Linearly Ordered Sets*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Complete Semilattices, Lawson Compactness, and the Flat Countable Domain

`PaperLib.Topology.Order.CompleteSemilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/CompleteSemilattice.lean) · 16 public theorems · 3 definitions · 417 lines

This module develops complete semilattices (`Order.IsCompleteSemilattice`, i.e., bounded-complete directed-complete preorders), proves compactness and $T_1$ separation of the Lawson topology on every complete semilattice via Alexander's subbasis theorem, and constructs the flat countably infinite domain `Order.FlatNat` as a nontrivial continuous complete semilattice without binary joins that separates continuity from hypercontinuity.

**Main definitions**

- `Order.IsCompleteSemilattice`: typeclass mixin on preorders asserting directed completeness (`Order.IsDirectedComplete`) and existence of greatest lower bounds for all nonempty subsets.
- `Order.nonemptyInf`: chosen greatest lower bound of a nonempty subset in a complete semilattice.
- `Order.FlatNat`: flat countably infinite domain $\{\bot\} \cup \{e_n \mid n \in \mathbb{N}\}$.

**Main results**

- `Order.isCompleteSemilattice_iff`, `Order.isGLB_nonemptyInf`, `Order.instIsCompleteSemilatticeOfCompleteLattice`, `Order.IsCompleteSemilattice.exists_isLUB_of_bddAbove`: basic API and bounded-above suprema for complete semilattices.
- `Topology.IsLawson.compactSpace_of_isCompleteSemilattice`, `Topology.IsLawson.compact_and_t1_of_isCompleteSemilattice`, `Topology.WithLawson.instIsCompleteSemilattice`, `Topology.WithLawson.compactSpace_of_isCompleteSemilattice`: Lawson compactness and $T_1$ separation of complete semilattices.
- `Order.FlatNat.instPartialOrder`, `Order.FlatNat.instNontrivial`, `Order.FlatNat.instCompleteSemilattice`, `Order.FlatNat.isCompactElement`, `Order.FlatNat.instIsContinuousPreorder`, `Order.FlatNat.not_bddAbove_pair`, `Order.FlatNat.not_bddAbove_pair_elem`, `Order.FlatNat.not_upperBelow_elem`, `Order.FlatNat.not_isHypercontinuous`, `Topology.not_isCSpace_withUpper_flatNat`, `Topology.WithLawson.compact_and_t1_flatNat`: concrete non-lattice complete semilattice separating `Order.IsContinuousPreorder` from `Order.IsHypercontinuous` and illustrating Lawson compactness beyond complete lattices.

**Literature-linked results**

- *theorem, exact match* — Proves bounded completeness and unconditional Lawson compactness and T1 separation of complete semilattices, and shows that FlatNat is a continuous complete semilattice failing hypercontinuity. (6 declarations; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Dedekind Completion Topology, Subspace Order Criteria, and First Countability of LOTS

`PaperLib.Topology.Order.DedekindCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/DedekindCompletion.lean) · 59 public theorems · 6 definitions · 959 lines

Reusable order-topological infrastructure for linearly ordered topological spaces (LOTS), subspaces of LOTS, and Mathlib's canonical Dedekind--MacNeille completion `DedekindCut`:

1. Setwise strict order (`Set.LtSet`), comparability of disjoint convex sets, and open separation.
2. Exact subspace order topology criterion `OrderTopology.orderTopology_subtype_iff`, sufficient criteria for closed subspaces of conditionally complete LOTS and dense subspaces of densely ordered LOTS, counterexamples refuting folklore claims, and dense invariance of cellularity, the Suslin property, and separability.
3. Scoped order topology on `DedekindCut X` (`DedekindCutTopology`), embedding and density of `DedekindCut.principal`, dense-order equivalence, and cardinal-invariant preservation.
4. Universe-polymorphic `Ordinal.omega1ToTypeIso`, TFAE first-countability characterization for Dedekind-complete LOTS (`OrderTopology.firstCountableTopology_dedekindComplete_dense_tfae`), Suslin first countability, and sharpness witnesses on $\mathbb{R}$, $\omega_1$, and $\omega_1+1$.

**Public declarations** (extracted from source; the module docstring lists none)

`LtSet`, `OrdConnected.ltSet_or_ltSet_of_disjoint`, `exists_nonempty_open_ltSet_of_pair`, `ltSet_Iio_Ioi_real`, `not_ltSet_Ioo_real`, `OrderTopology.orderTopology_subtype_iff`, `IsClosed.orderTopology_subtype_of_isLUB`, `IsClosed.orderTopology_subtype`, `Dense.denselyOrdered_subtype`, `Dense.orderTopology_subtype`, `OrderTopology.not_orderTopology_subtype_closed_rat`, `OrderTopology.not_orderTopology_subtype_denselyOrdered_real`, `OrderTopology.not_orderTopology_subtype_dense_denselyOrdered`, `Dense.cellularity_subtype`, `Dense.hasSuslinProperty_subtype_iff`, `Dense.separableSpace_of_subtype`, `Dense.separableSpace_subtype_iff`, `isEmbedding_principal`, `dense_range_principal`, `not_dense_range_principal_empty`, `denselyOrdered_iff`, `cellularity_eq`, `hasSuslinProperty_iff`, `separableSpace_iff`, `liftToTypeIso`, `omega1ToTypeIso`, `isEmpty_omega1_embedding_iff`, `isEmpty_omega1_dual_embedding_iff`, `isEmpty_omega1_embedding_of_dense`, `isEmpty_omega1_dual_embedding_of_dense`, `isEmpty_omega1_embedding_of_firstCountableTopology`, `isEmpty_omega1_dual_embedding_of_firstCountableTopology`, `firstCountableTopology_of_no_omega1_embedding_self`, `firstCountableTopology_dedekindComplete_dense_tfae`, `firstCountableTopology_completeLinearOrder_dense_tfae`, `firstCountableTopology_dedekindComplete_dense_tfae_zero`, `_root_.DedekindCut.firstCountableTopology_iff_no_omega1_embedding`, `firstCountableTopology_of_no_omega1_embedding`, `isEmpty_omega1_embedding_of_hasSuslinProperty`, `isEmpty_omega1_dual_embedding_of_hasSuslinProperty` …

**Literature-linked results**

- *theorem, exact match* — Proves the exact subspace order-topology criterion, embedding and cardinal-invariant preservation for DedekindCut, and the equivalence between first countability of Dedekind-complete dense LOTS and absence of omega_1 and omega_1^* embeddings. (10 declarations; Lutzer 1971; Engelking 1989; Jech 2003)

**Sources**: [Lutzer 1971](https://openalex.org/W1552993027), *On generalized ordered spaces*; Engelking 1989, *General Topology*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Willard 2004, *General topology*


### Fréchet $\mathcal{L}$-Spaces and Ordered $\mathcal{L}$-Metric Spaces

`PaperLib.Topology.Order.FrechetLSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/FrechetLSpace.lean) · 27 public theorems · 8 definitions · 346 lines

This module defines Fréchet $\mathcal{L}$-spaces (`FrechetLSpace`) via convergent sequences and a limit operator closed under constant sequences and subsequences, together with upward, downward, and two-sided order-regularity predicates (`FrechetLSpace.IsOrderedLUpSpace`, `FrechetLSpace.IsOrderedLDownSpace`, `FrechetLSpace.IsOrderedLSpace`), the induced Fréchet $\mathcal{L}$-space of a metric space (`FrechetLSpace.ofMetricSpace`), and the corresponding ordered $\mathcal{L}$-metric space typeclasses (`Metric.IsOrderedLDownMetricSpace`, `Metric.IsOrderedLUpMetricSpace`) bridged to `IsRegularOrderedSpace` and `OrderClosedTopology`.

**Public declarations** (extracted from source; the module docstring lists none)

`FrechetLSpace`, `SeqTendsto`, `seqTendsto_iff`, `seqTendsto_def`, `SeqTendsto.unique`, `seqTendsto_const`, `SeqTendsto.comp_strictMono`, `SeqTendsto.add_const`, `ofMetricSpace`, `seqTendsto_ofMetricSpace_iff`, `IsOrderedLSpace`, `isOrderedLSpace_iff`, `isOrderedLSpace_def`, `IsOrderedLSpace.nonempty`, `IsOrderedLDownSpace`, `isOrderedLDownSpace_iff`, `isOrderedLDownSpace_def`, `IsOrderedLDownSpace.nonempty`, `IsOrderedLUpSpace`, `isOrderedLUpSpace_iff`, `isOrderedLUpSpace_def`, `IsOrderedLUpSpace.nonempty`, `IsOrderedLSpace.isOrderedLDownSpace`, `IsOrderedLSpace.isOrderedLUpSpace`, `isOrderedLDownSpace_iff_succ`, `isOrderedLUpSpace_iff_succ`, `isOrderedLSpace_ofMetricSpace`, `IsOrderedLDownMetricSpace`, `IsOrderedLUpMetricSpace`, `IsOrderedLDownMetricSpace.nonempty'`, `IsOrderedLUpMetricSpace.nonempty'`, `isOrderedLDownMetricSpace_iff_ofMetricSpace`, `isOrderedLUpMetricSpace_iff_ofMetricSpace`, `isOrderedLUpMetricSpace_iff_isRegularOrderedSpace`, `isOrderedLDownMetricSpace_iff_isRegularOrderedSpace_orderDual`

**Literature-linked results**

- *theorem, close match* — Establishes uniqueness of sequential limits in Frechet L-spaces, agreement with metric convergence, and equivalence between ordered L-metric spaces and regular ordered metric spaces. (4 declarations; Fréchet 1906; Nachbin 1965; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Nachbin 1965](https://openalex.org/W2062990109), *Topology and order*; [Fréchet 1906](https://doi.org/10.1007/bf03018603), *Sur quelques points du calcul fonctionnel*


### Generalized Ordered Spaces, Cantor Cut Maps, and Tkachuk--Wilson's Theorem

`PaperLib.Topology.Order.GeneralizedOrderedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/GeneralizedOrderedSpace.lean) · 65 public theorems · 8 definitions · 1,144 lines

Flags: 1 formalization caveat

Reusable infrastructure for generalized ordered spaces (GO spaces) and functional countability:

1. Order-topology type synonym `OrderTopology.WithOrderTopology` with canonical order isomorphisms `toWithOrderTopology` / `ofWithOrderTopology`, continuity criterion, and homeomorphism witness.
2. Lutzer--Nagata definition `TopologicalSpace.IsGeneralizedOrderedSpace`, basis characterization, heredity under simultaneous order and topological embeddings (`subtype`), and the universe-preserving Lutzer--Čech embedding theorem into a LOTS `L ⊆ X ×ₗ Fin 3`.
3. Separation consequences (`T5Space` down to `T1Space`), GO-to-LOTS reduction for functional countability (including complements of the diagonal `(X × X) \ Δ_X`), DCCC, and countable extent.
4. Guarded Cantor cut map `OrderTopology.cantorCutMap` with `[0, 1]`-range, monotonicity, strict separation, and continuity via dense order-valued rays.
5. Condensation lemma in $\mathbb{R}$ and absence of order-embedded copies of uncountable subsets of $\mathbb{R}$ in functionally countable GO spaces and LOTS.
6. Tkachuk--Wilson Theorem 3.10 (every countable subset of a functionally countable GO space has countable closure; separable functionally countable GO spaces are countable) and `[Nontrivial]` witnesses (including `SorgenfreyLine`, showing GO spaces strictly generalize LOTS).

**Main declarations**

- `OrderTopology.WithOrderTopology`, `OrderTopology.toWithOrderTopology`, `OrderTopology.ofWithOrderTopology`, `OrderTopology.continuous_toWithOrderTopology_iff`, `OrderTopology.continuous_toWithOrderTopology_of_isOpen_rays`, `OrderTopology.homeomorphWithOrderTopology`
- `TopologicalSpace.IsGeneralizedOrderedSpace`, `isGeneralizedOrderedSpace_def`, `isGeneralizedOrderedSpace_iff`, `isGeneralizedOrderedSpace_iff_isTopologicalBasis_ordConnected`, `IsGeneralizedOrderedSpace.of_orderTopology`, `.of_orderEmbedding_isEmbedding`, `.subtype`, `.exists_orderEmbedding_isEmbedding`, `isGeneralizedOrderedSpace_iff_exists_orderEmbedding_isEmbedding`
- `IsGeneralizedOrderedSpace.t5Space` through `.t1Space`, `.continuous_toWithOrderTopology`, `.isFunctionallyCountable_withOrderTopology`, `.isFunctionallyCountable_compl_diagonal_withOrderTopology`, `.hasDiscreteCCC`, `.hasCountableExtent`
- `OrderTopology.cantorCutMap`, `cantorCutMap_def`, `cantorCutMap_eq_zero_of_forall_lt`, `cantorCutMap_eq_sSup_of_exists_le`, `cantorCutMap_mem_Icc`, `monotone_cantorCutMap`, `le_cantorCutMap_of_le`, `cantorCutMap_le_of_le`, `cantorCutMap_apply_mem`, `strictMonoOn_cantorCutMap`, `continuous_cantorCutMap_of_isOpen_rays`, `continuous_cantorCutMap`, `continuous_cantorCutMap_of_isGeneralizedOrderedSpace`
- `OrderTopology.exists_dense_countable_subset_of_uncountable_real`, `IsFunctionallyCountable.isEmpty_orderEmbedding_real_of_not_countable`, `IsFunctionallyCountable.isEmpty_orderEmbedding_from_real_of_not_countable`, `OrderTopology.isEmpty_orderEmbedding_real_of_isFunctionallyCountable`, `OrderTopology.isEmpty_orderEmbedding_from_real_of_isFunctionallyCountable`
- `IsGeneralizedOrderedSpace.countable_closure_of_countable`, `IsGeneralizedOrderedSpace.countable_of_separableSpace_of_isFunctionallyCountable`, `OrderTopology.countable_closure_of_countable`, `OrderTopology.countable_of_separableSpace_of_isFunctionallyCountable`
- `isGeneralizedOrderedSpace_sorgenfreyLine`, `not_orderTopology_sorgenfreyLine`, `isGeneralizedOrderedSpace_real`, `not_isGeneralizedOrderedSpace_indiscrete_bool`, `OrderTopology.cantorCutMap_ratIoo_real_eq`, `countable_closure_rat_Ioi_zero`

**Literature-linked results**

- *theorem, close match* — Proves the Lutzer-Cech characterization of GO-spaces as order-topological subspaces of LOTS, complete normality (T5), continuity of Cantor cut maps, and countability of closures of countable subsets (hence countability of separable spaces) for functionally countable GO-spaces. (8 declarations; Lutzer 1971; Heath & Lutzer 1974; Ghadermazi, Karamzadeh & Namdari 2013; Engelking 1989)

**Sources**: [Lutzer 1971](https://openalex.org/W1552993027), *On generalized ordered spaces*; Engelking 1989, *General Topology*; [Heath & Lutzer 1974](https://doi.org/10.2140/pjm.1974.55.419), *Dugundji extension theorems for linearly ordered spaces*; [Ghadermazi, Karamzadeh & Namdari 2013](https://doi.org/10.4171/rsmup/129-4), *On the Functionally Countable Subalgebra of C(X)*


### Hypercontinuous Preorders, $C$-Space Order Topologies, and Irreducible Closed Sets

`PaperLib.Topology.Order.Hypercontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/Hypercontinuous.lean) · 24 public theorems · 2 definitions · 577 lines

This module builds on canonical $C$-spaces `TopologicalSpace.IsCSpace` (imported from `PaperLib.Topology.DomainTopology.CSpace`) to establish retract permanence of $C$-spaces and their principal-upper specialization characterization, introduce the upper-topology approximation relation (`Order.UpperBelow`) and hypercontinuous preorders (`Order.IsHypercontinuous`), prove the $C$-space characterizations of continuous and hypercontinuous posets via the Scott and upper topologies alongside the GHK equivalence `Order.isHypercontinuous_tfae`, and establish the four-way equivalence between irreducibility of closed sets, join-primality in `TopologicalSpace.Closeds`, and meet-primality in `TopologicalSpace.Opens`.

**Main declarations**

- `TopologicalSpace.IsCSpace.of_retract`, `TopologicalSpace.isCSpace_iff_exists_mem_interior_Ici`: retract permanence and specialization principal-upper-set characterization for `TopologicalSpace.IsCSpace`.
- `Topology.scott_le_upper`, `Order.UpperBelow`, `Order.upperBelow_def`, `Order.upperBelow_iff`, `Order.UpperBelow.le`, `Order.UpperBelow.mono`, `Order.UpperBelow.wayBelow`, `Order.IsHypercontinuous`, `Order.isHypercontinuous_iff`, `Order.IsHypercontinuous.toIsContinuousPreorder`: upper-topology comparison, upper-below approximation $x \prec y$, and hypercontinuous preorders.
- `Topology.IsScott.wayBelow_of_mem_interior_Ici`, `Topology.IsScott.isCSpace_iff_isContinuousPreorder`, `Topology.WithScott.isCSpace_iff_isContinuousPreorder`, `Topology.IsUpper.isCSpace_iff_isHypercontinuous`, `Topology.WithUpper.isCSpace_iff_isHypercontinuous`, `Order.isHypercontinuous_tfae`: topological characterizations of continuous and hypercontinuous posets.
- `TopologicalSpace.isIrreducible_isClosed_tfae`, `TopologicalSpace.Closeds.isIrreducible_tfae`: equivalence between irreducibility of a closed set, `SupPrime` in `Closeds X`, `InfPrime` of its complement in `Opens X`, and the nonempty open-intersection property.
- `Order.isHypercontinuous_of_completeLinearOrder`, `Order.isHypercontinuous_unitInterval`, `Order.isHypercontinuous_bool`, `Order.isHypercontinuous_set_nat`, `Topology.isCSpace_withUpper_unitInterval`, `Topology.not_isCSpace_cofinite_nat`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves retract permanence of C-spaces, characterizes continuous posets as posets whose Scott space is a C-space and hypercontinuous posets as posets whose upper topology is a C-space, and proves the equivalence between irreducible closed sets and prime closed/open elements. (7 declarations; Gierz & Lawson 1981; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz & Lawson 1981](https://doi.org/10.1216/rmj-1981-11-2-271), *Generalized continuous and hypercontinuous lattices*


### Frink's Interval Topology and the Frink–Birkhoff Lattice Compactness Theorem

`PaperLib.Topology.Order.IntervalTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/IntervalTopology.lean) · 60 public theorems · 13 definitions · 986 lines

This module introduces Frink's interval topology (`Topology.interval`) on preorders, develops its subbasis, topological basis, closed-ray, continuity, self-duality, separation, and order/Lawson comparison properties, proves the Frink–Birkhoff lattice compactness theorem characterizing completeness of lattices by compactness of their interval topology, and constructs sharp `[Nontrivial]` counterexamples showing both that the lattice hypothesis cannot be weakened to a partial order (`Order.CrownFour`) and that the interval topology on an infinite-width complete modular lattice (`ModularM`) fails Hausdorff separation and order-closedness.

**Main declarations**

- `Topology.interval`, `Topology.interval_def`, `Topology.IsInterval`, `Topology.isInterval_iff`, `Topology.IsInterval.topology_eq`, `Topology.WithInterval`, `Topology.WithInterval.homeomorph`, `Topology.WithInterval.toDualHomeomorph`, `Topology.IsInterval.intervalBasis`: Frink's interval topology `Topology.lower α ⊓ Topology.upper α`, mixin predicate, type synonym, dual homeomorphism, and finite-ray complement basis.
- `Topology.interval_eq_generateFrom`, `Topology.IsInterval.isTopologicalBasis`, `Topology.IsInterval.instClosedIciTopology`, `Topology.IsInterval.instClosedIicTopology`, `Topology.IsInterval.isClosed_Icc`, `Topology.IsInterval.isClosed_upperClosure_of_finite`, `Topology.IsInterval.isClosed_lowerClosure_of_finite`, `Topology.IsInterval.continuous_iff`, `OrderIso.toHomeomorphOfIsInterval`, `Topology.interval_orderDual`, `OrderDual.instIsInterval`, `Topology.isInterval_orderDual_iff`, `Topology.IsInterval.toT1Space`, `Topology.interval_le_lower`, `Topology.interval_le_upper`, `Topology.lawson_le_interval`, `Topology.interval_eq_preorderTopology`, `Topology.isInterval_iff_orderTopology`, `Topology.IsInterval.toOrderTopology`, `Topology.lawson_eq_interval_of_completeLinearOrder`: subbasis, basis, closed rays, continuity, self-duality, $T_1$ separation, and comparisons.
- `Topology.IsInterval.compactSpace`, `Topology.WithInterval.instCompactSpace`, `Topology.IsInterval.exists_isLUB_of_compactSpace`, `Topology.IsInterval.exists_isGLB_of_compactSpace`, `Topology.IsInterval.compactSpace_tfae`, `Topology.IsInterval.compactSpace_iff_forall_exists_isLUB`, `Topology.IsInterval.exists_completeLattice_of_compactSpace`: Frink's compactness theorem (1942) and the Birkhoff–Frink lattice completeness characterization.
- `Order.CrownFour`, `Order.instDecidableEqCrownFour`, `Order.CrownFour.not_exists_isLUB_pair`, `Order.CrownFour.not_exists_isGLB_pair`, `Topology.exists_compact_isInterval_partialOrder_not_forall_exists_isLUB`, `ModularM.sSupSet`, `ModularM.instCompleteLattice`, `ModularM.finite_compl_of_isOpen_withInterval`, `ModularM.isOpen_withInterval_iff`, `ModularM.interval_eq_cofinite`, `ModularM.instIrreducibleSpaceWithInterval`, `ModularM.not_t2Space_withInterval`, `ModularM.not_orderClosedTopology_withInterval`, `ModularM.not_t2Space_withInterval_nat`, `ModularM.not_orderClosedTopology_withInterval_nat`, `Topology.exists_completeLattice_compact_isInterval_not_t2Space_not_orderClosedTopology`: sharp `[Nontrivial]` counterexamples on the 4-crown poset and infinite-width `ModularM`.

**Literature-linked results**

- *theorem, exact match* — Proves agreement of the interval topology with the order topology on linear orders, proves the Frink-Birkhoff theorem that a lattice is complete iff its interval topology is compact, and exhibits poset and modular-lattice sharpness counterexamples. (7 declarations; Frink 1942; Birkhoff 1940; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Frink 1942](https://doi.org/10.1090/s0002-9947-1942-0006496-x), *Topology in Lattices*


### Linear Continua, Haar--König Compactness, and the Lexicographic Unit Square

`PaperLib.Topology.Order.LinearContinuum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/LinearContinuum.lean) · 53 public theorems · 9 definitions · 884 lines

This module develops the intrinsic order-theoretic and topological theory of linear continua and linearly ordered topological spaces (`OrderTopology`):

1. **Linear continua (`Order.IsLinearContinuum`)**: `Prop`-valued mixin class on a `LinearOrder` combining dense order (`DenselyOrdered`) and the least upper bound property for nonempty bounded-above subsets, together with greatest lower bounds, `OrderDual` symmetry, automatic synthesis from `[ConditionallyCompleteLinearOrder α] [DenselyOrdered α]`, invariance under order isomorphisms, and the lexicographic unit square `[0, 1] ×ₗ [0, 1]` (`TopologicalSpace.LexUnitSquare`).
2. **Interval compactness and conditional completeness**: on any linearly ordered topological space, `CompactIccSpace α` is equivalent (`OrderTopology.compactIccSpace_tfae`) to conditional least upper bounds and to conditional greatest lower bounds.
3. **Haar--König compactness theorem (1910)**: on any linearly ordered topological space (including empty orders without extra nonemptiness assumptions), `CompactSpace α` is equivalent (`OrderTopology.compactSpace_tfae`) to unconditional least upper bounds when nonempty, unconditional greatest lower bounds when nonempty, interval compactness combined with global extrema when nonempty, and existence of a compatible `CompleteLinearOrder α` structure when nonempty (`OrderTopology.exists_completeLinearOrder_of_compactSpace`).
4. **Munkres--Birkhoff connectedness theorem**: on any linearly ordered topological space, `PreconnectedSpace α` is equivalent (`OrderTopology.preconnectedSpace_tfae`) to `Order.IsLinearContinuum α`, to `DenselyOrdered α ∧ CompactIccSpace α`, and to preconnectedness of all order-connected subsets or all closed intervals, yielding `Order.IsLinearContinuum.isPreconnected_iff_ordConnected`.
5. **Lexicographic unit square and separation witnesses**: `TopologicalSpace.LexUnitSquare` is a nontrivial compact connected completely normal (`T5Space`) first-countable linear continuum that is neither separable, second-countable, nor metrizable, complemented by separation witnesses on `ℚ` (densely ordered without compact closed intervals) and `ℤ` (compact closed intervals without dense order).

**Main declarations**

- `Order.IsLinearContinuum`, `Order.isLinearContinuum_iff`, `Order.IsLinearContinuum.exists_isGLB`, `OrderIso.isLinearContinuum_iff`: linear continua, greatest lower bounds, duality, and order-isomorphism invariance.
- `TopologicalSpace.LexUnitSquare`, `TopologicalSpace.LexUnitSquare.orderDualIso`: the lexicographic unit square `[0, 1] ×ₗ [0, 1]` with its order topology and order-reversing self-duality involution.
- `CompactIccSpace.exists_isLUB`, `CompactIccSpace.exists_isGLB`, `OrderTopology.compactIccSpace_of_forall_bddAbove_exists_isLUB`, `OrderTopology.compactIccSpace_of_forall_bddBelow_exists_isGLB`, `OrderTopology.compactIccSpace_tfae`: equivalence of compact closed intervals and conditional completeness.
- `OrderTopology.compactSpace_tfae`, `OrderTopology.compactSpace_iff_forall_exists_isLUB`, `OrderTopology.compactSpace_iff_forall_exists_isGLB`, `OrderTopology.exists_completeLinearOrder_of_compactSpace`: Haar--König compactness theorem.
- `Order.IsLinearContinuum.toCompactIccSpace`, `OrderTopology.isLinearContinuum_of_preconnectedSpace`, `OrderTopology.preconnectedSpace_tfae`, `OrderTopology.preconnectedSpace_iff_isLinearContinuum`, `Order.IsLinearContinuum.toPreconnectedSpace`, `OrderTopology.connectedSpace_iff_nonempty_and_isLinearContinuum`, `Order.IsLinearContinuum.isPreconnected_iff_ordConnected`: Munkres--Birkhoff connectedness theorem.
- `TopologicalSpace.LexUnitSquare.not_separableSpace`, `TopologicalSpace.LexUnitSquare.not_secondCountableTopology`, `TopologicalSpace.LexUnitSquare.not_metrizableSpace`, `Rat.not_isCompact_Icc_zero_one`, `Rat.not_compactIccSpace`, `Rat.not_isLinearContinuum`, `Rat.not_preconnectedSpace`, `Int.not_denselyOrdered_int`, `Int.not_isLinearContinuum`, `Int.not_preconnectedSpace`, `TopologicalSpace.exists_nontrivial_compact_connected_orderTopology_not_metrizableSpace`, `Order.exists_nontrivial_isLinearContinuum`, `Order.exists_nontrivial_not_isLinearContinuum`: separation and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Haar-Konig theorem that a LOTS is compact iff every subset has a least upper bound, proves that a nonempty LOTS is connected iff it is a linear continuum, and verifies that the lexicographic unit square is compact and connected but not metrizable. (7 declarations; Haar & König 1911; Munkres 2000; Engelking 1989)

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Haar & König 1911](https://doi.org/10.1515/crll.1911.139.16), *Über einfach geordnete Mengen*


### The Closed Long Ray and the Long Line

`PaperLib.Topology.Order.LongLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/LongLine.lean) · 55 public theorems · 12 definitions · 842 lines

This module constructs and develops the **Closed Long Ray** $\mathbb{L}_{\ge 0} = \omega_1 \times_{\mathrm{lex}} [0, 1)$ (`PaperLib.TopologicalSpace.ClosedLongRay`) and the **Long Line** $\mathbb{L}$ (`PaperLib.TopologicalSpace.LongLine`, formed as the topological double of $\mathbb{L}_{\ge 0}$ along its origin), together with their order-theoretic, separation, compactness, cardinal-weight, and non-metrizability properties, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Closed Long Ray (`PaperLib.TopologicalSpace.ClosedLongRay`)**: lexicographic linear order with bottom element `⊥`, no top element, dense order, conditional least upper bounds, linear continuum (`Order.IsLinearContinuum`), compact closed intervals (`CompactIccSpace`), complete normality (`T5Space`), local compactness (`LocallyCompactSpace`), connectedness (`ConnectedSpace`), `ℵ₀`-longness (`Order.IsKappaLong ℵ₀`), and the `ω`-cpo property (`Order.IsOmegaCpo`).
2. **Initial-segment homeomorphism and compact weight of $\mathbb{L}_{\ge 0}$**: every closed initial interval `Set.Icc ⊥ x` with `⊥ < x` is order-isomorphic and homeomorphic to `Set.Icc (0 : ℝ) 1`, hence second-countable; consequently every compact subset of `ClosedLongRay` is second-countable, `compactWeight ClosedLongRay = ℵ₀`, and `ClosedLongRay` is pseudocompact, while failing compactness, separability, second countability, and metrizability.
3. **Long Line (`PaperLib.TopologicalSpace.LongLine`)**: topological double of `ClosedLongRay` along `{⊥}`, inheriting `T₁`–`T₄` (`T35Space`), local compactness (`LocallyCompactSpace`), and connectedness (`ConnectedSpace`), with a proper compact-covering and $k$-covering quotient map `LongLine.quotientMap : C(ClosedLongRay ⊕ ClosedLongRay, LongLine)`, fold and swap API, countable compact weight `compactWeight LongLine = ℵ₀`, and pseudocompactness, while failing compactness, separability, second countability, and metrizability.

**Main definitions**

- `PaperLib.TopologicalSpace.ClosedLongRay`, `ClosedLongRay.mk`, `ClosedLongRay.fst`, `ClosedLongRay.snd`: the closed long ray $\omega_1 \times_{\mathrm{lex}} [0, 1)$ and its constructor and coordinate projections.
- `PaperLib.TopologicalSpace.LongLine`, `LongLine.inl`, `LongLine.inr`, `LongLine.origin`, `LongLine.fold`, `LongLine.swap`, `LongLine.quotientMap`: the long line $\mathbb{L}$, its two sheet inclusions, glued origin, fold retraction, sheet swap, and quotient map.

**Main results**

- `ClosedLongRay.forall_bddAbove_exists_isLUB`, `ClosedLongRay.instIsLinearContinuum`, `ClosedLongRay.instCompactIccSpace`, `ClosedLongRay.instT5Space`, `ClosedLongRay.instLocallyCompactSpace`, `ClosedLongRay.instConnectedSpace`, `ClosedLongRay.isKappaLong_aleph0`, `ClosedLongRay.isOmegaCpo`: order completeness, linear continuum structure, separation, local compactness, connectedness, and $\omega$-cpo property.
- `ClosedLongRay.exists_orderIso_Icc_zero_one`, `ClosedLongRay.exists_homeomorph_Icc_zero_one`, `ClosedLongRay.secondCountableTopology_Icc_bot`, `ClosedLongRay.secondCountableTopology_of_isCompact`, `ClosedLongRay.compactWeight_eq_aleph0`, `ClosedLongRay.isPseudocompact`: initial-segment isomorphism to `[0, 1]`, countable compact weight, and pseudocompactness of `ClosedLongRay`.
- `LongLine.isProperMap_quotientMap`, `LongLine.isCompactCoveringMap_quotientMap`, `LongLine.isKCoveringMap_quotientMap`, `LongLine.instT4Space`, `LongLine.instT35Space`, `LongLine.instLocallyCompactSpace`, `LongLine.instConnectedSpace`, `LongLine.compactWeight_eq_aleph0`, `LongLine.isPseudocompact`: properness, separation, local compactness, connectedness, countable compact weight, and pseudocompactness of `LongLine`.
- `ClosedLongRay.not_compactSpace`, `ClosedLongRay.not_separableSpace`, `ClosedLongRay.not_secondCountableTopology`, `ClosedLongRay.not_metrizableSpace`, `LongLine.not_compactSpace`, `LongLine.not_separableSpace`, `LongLine.not_secondCountableTopology`, `LongLine.not_metrizableSpace`: non-compactness, non-separability, non-second-countability, and non-metrizability of both spaces.

**Literature-linked results**

- *theorem, exact match* — Proves that closed initial intervals of the closed long ray are homeomorphic to [0,1] and that both the closed long ray and the long line are pseudocompact with second-countable compact subsets while failing compactness, separability, and metrizability. (9 declarations; Steen & Seebach 1978; Munkres 2000; Engelking 1989)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Spatial Frames, Scott Sobriety Permanence, and Countable Open-Set Frames

`PaperLib.Topology.Order.LowerScottSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/LowerScottSpectrum.lean) · 13 public theorems · 1 definitions · 412 lines

This module characterizes spatial complete lattices (`Order.IsSpatial`) via order isomorphisms to open-set lattices `TopologicalSpace.Opens X`, proves closure of `Order.IsSpatial` under order isomorphisms, binary products, and indexed products, characterizes `QuasiSober (Topology.WithScott P)` via unique generic points for nonempty irreducible closed sets, establishes the criterion deducing Scott sobriety of a complete lattice from joint continuity of binary join, proves universe-polymorphic permanence of Scott sobriety under Scott-continuous retracts and order isomorphisms (plus compactly generated complete lattices), and shows that for every countable topological space `X₀`, `TopologicalSpace.Opens (ULift.{u, v} X₀)` is a spatial frame of cardinality at most `Cardinal.continuum` order-isomorphic to `TopologicalSpace.Opens X₀` and preserving Scott sobriety.

**Main declarations**

- `PaperLib.Order.IsSpatial.of_orderIso`, `PaperLib.Order.isSpatial_iff_exists_orderIso_opens`, `PaperLib.Order.IsSpatial.instProd`, `PaperLib.Order.IsSpatial.instPi`: open-set lattice characterization and permanence of `Order.IsSpatial` under order isomorphisms, binary products, and indexed products.
- `PaperLib.Topology.WithScott.quasiSober_iff_existsUnique_closure_singleton`: equivalence of `QuasiSober (Topology.WithScott P)` with unique generic points on partial orders.
- `PaperLib.Topology.IsScott.quasiSober_of_continuous_sup`, `PaperLib.Topology.IsScott.quasiSober_of_scott_prod_eq`, `PaperLib.Topology.WithScott.quasiSober_of_isScottRetract`, `PaperLib.Topology.WithScott.quasiSober_of_orderIso`, `PaperLib.Topology.WithScott.quasiSober_of_isCompactlyGenerated`: Scott sobriety from jointly continuous binary join and binary Scott-product topology equality, universe-polymorphic permanence under Scott-continuous retracts and order isomorphisms, and Scott sobriety of algebraic complete lattices.
- `PaperLib.TopologicalSpace.Opens.orderIsoOfHomeomorph`, `PaperLib.TopologicalSpace.Opens.cardinalMk_le_continuum`, `PaperLib.TopologicalSpace.Opens.ulift_isSpatial_and_cardinalMk_le_continuum`, `PaperLib.Topology.WithScott.quasiSober_opens_ulift_iff`: homeomorphism-induced order isomorphisms on open-set frames, the continuum cardinality bound for countable spaces, and universe-polymorphic lifting of countable open-set frames preserving spatiality, the continuum bound, and Scott sobriety.

**Literature-linked results**

- *theorem, exact match* — Proves the open-set lattice characterization and product closure of spatial frames and establishes Scott sobriety from continuous binary join, Scott-product topology equality, Scott-continuous retractions, order isomorphisms, and compact generation. (10 declarations; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013; Vickers 1989)
- *theorem, related* — Proves homeomorphism invariance of open-set frames, the continuum cardinality bound for countable topological spaces, and universe-polymorphic lifting preserving spatiality, the continuum bound, and Scott sobriety. (4 declarations; Goubault-Larrecq 2013; Vickers 1989)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Vickers 1989, *Topology via Logic*


### Covering Properties of Linearly and Well-Ordered Lower-Set Topologies

`PaperLib.Topology.Order.LowerSetOrdinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/LowerSetOrdinal.lean) · 42 public theorems · 0 definitions · 690 lines

This module develops the order-theoretic and covering-property theory of lower-set topologies (`Topology.IsLowerSet` and `Topology.WithLowerSet`) on linearly ordered and well-ordered types, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Order-theoretic and cardinality instances** (`Nontrivial`, `PartialOrder`, `LinearOrder`, `WellFoundedLT`, `NoMaxOrder`, `OrderBot`, `Countable`, `Uncountable`) and `@[scoped simp]` bridges (`toLowerSet_lt_iff`, `ofLowerSet_lt_iff`, `toLowerSet_bot`, `ofLowerSet_bot`, `typeLT_withLowerSet`) on `Topology.WithLowerSet α`.
2. **Open-set trichotomy and well-order classification**: inclusion comparability (`Topology.IsLowerSet.subset_or_subset_of_isOpen`) and star comparability (`Topology.IsLowerSet.star_sdiff_eq_empty_of_le`) on linearly ordered lower-set spaces, and the exact classification of open sets on well-ordered lower-set spaces as `Set.univ` or unique principal initial segments `Set.Iio b` (`Order.isLowerSet_iff_eq_univ_or_exists_eq_Iio`, `Topology.IsLowerSet.isOpen_iff_eq_univ_or_exists_eq_Iio`, `Topology.IsLowerSet.existsUnique_eq_Iio_of_isOpen_ne_univ`).
3. **Finite initial segments**: order-type bound `≤ ω` and countability for well-orders with finite initial segments (`Order.type_le_omega0_of_wellFoundedLT_finite_Iio`, `Order.countable_of_wellFoundedLT_finite_Iio`).
4. **Collapse of cover classes**: equality `omegaOpenCovers α = properOpenCovers α` and `largeOpenCovers α = properOpenCovers α` on nonempty linearly ordered lower-set spaces, emptiness of `properOpenCovers α` under `OrderTop`, and canonical $\omega$-open covers `Set.range Set.Iio` under `NoMaxOrder`.
5. **Exact cofinality dichotomy for open $\gamma$-covers**: on well-ordered lower-set spaces, every open $\gamma$-cover is countable (`Topology.IsLowerSet.countable_of_mem_gammaOpenCovers`), no countable proper open cover exists when $\aleph_0 < \mathrm{cof}(\mathrm{typeLT}\,\alpha)$ (`Topology.IsLowerSet.not_mem_properOpenCovers_of_countable_of_aleph0_lt_cof`), and `(gammaOpenCovers α).Nonempty ↔ (Ordinal.type (α := α) (· < ·)).cof = Cardinal.aleph0` (`Topology.IsLowerSet.nonempty_gammaOpenCovers_iff_cof_eq_aleph0`), verified via fundamental sequences together with benchmark examples on `ℕ`, `(Ordinal.omega Ordinal.omega0).ToType`, `(Ordinal.omega 1).ToType`, and `Set.Iio (Ordinal.omega 1)`.

**Main definitions**

- `Topology.WithLowerSet.instNontrivial`, `Topology.WithLowerSet.instPartialOrder`, `Topology.WithLowerSet.instLinearOrder`, `Topology.WithLowerSet.instWellFoundedLT`, `Topology.WithLowerSet.instNoMaxOrder`, `Topology.WithLowerSet.instOrderBot`, `Topology.WithLowerSet.instCountable`, `Topology.WithLowerSet.instUncountable`: scoped order-theoretic and cardinality instances transported to `Topology.WithLowerSet α`.

**Main results**

- `Topology.WithLowerSet.toLowerSet_lt_iff`, `Topology.WithLowerSet.ofLowerSet_lt_iff`, `Topology.WithLowerSet.toLowerSet_bot`, `Topology.WithLowerSet.ofLowerSet_bot`, `Topology.WithLowerSet.typeLT_withLowerSet`: `@[scoped simp]` order and ordinal-type bridges on `Topology.WithLowerSet α`.
- `Topology.IsLowerSet.subset_or_subset_of_isOpen`, `Topology.IsLowerSet.star_sdiff_eq_empty_of_le`, `Order.isLowerSet_iff_eq_univ_or_exists_eq_Iio`, `Topology.IsLowerSet.isOpen_iff_eq_univ_or_exists_eq_Iio`, `Topology.IsLowerSet.existsUnique_eq_Iio_of_isOpen_ne_univ`: open-set comparability and classification of opens in linearly and well-ordered lower-set topologies.
- `Order.type_le_omega0_of_wellFoundedLT_finite_Iio`, `Order.countable_of_wellFoundedLT_finite_Iio`: order-type and countability bounds for well-orders with finite initial segments.
- `Topology.IsLowerSet.properOpenCovers_eq_empty_of_orderTop`, `Topology.IsLowerSet.isOmegaCover_of_mem_properOpenCovers`, `Topology.IsLowerSet.isLargeCover_of_mem_properOpenCovers`, `Topology.IsLowerSet.omegaOpenCovers_eq_properOpenCovers`, `Topology.IsLowerSet.largeOpenCovers_eq_properOpenCovers`, `Topology.IsLowerSet.range_Iio_mem_omegaOpenCovers`, `Topology.IsLowerSet.nonempty_omegaOpenCovers_of_noMaxOrder`: collapse of proper, large, and $\omega$-open covers on linearly ordered lower-set spaces.
- `Order.nonempty_of_one_lt_cof`, `Order.noMaxOrder_of_one_lt_cof`, `Order.nonempty_of_aleph0_lt_cof`, `Order.noMaxOrder_of_aleph0_lt_cof`, `Topology.IsLowerSet.countable_of_mem_gammaOpenCovers`, `Topology.IsLowerSet.not_mem_properOpenCovers_of_countable_of_aleph0_lt_cof`, `Topology.IsLowerSet.not_mem_gammaOpenCovers_of_aleph0_lt_cof`, `Topology.IsLowerSet.gammaOpenCovers_eq_empty_of_aleph0_lt_cof`, `Topology.IsLowerSet.nonempty_omegaOpenCovers_of_aleph0_lt_cof`, `Topology.IsLowerSet.exists_mem_gammaOpenCovers_of_cof_eq_aleph0`, `Topology.IsLowerSet.nonempty_gammaOpenCovers_iff_cof_eq_aleph0`: cofinality dichotomy for open $\gamma$-covers on well-ordered lower-set spaces.
- `Topology.WithLowerSet.exists_mem_gammaOpenCovers_withLowerSet_nat`, `Topology.WithLowerSet.uncountable_and_nonempty_gammaOpenCovers_withLowerSet_omega_omega0`, `Topology.WithLowerSet.nontrivial_withLowerSet_omega_one`, `Topology.WithLowerSet.noMaxOrder_withLowerSet_omega_one`, `Topology.WithLowerSet.uncountable_withLowerSet_omega_one`, `Topology.WithLowerSet.nonempty_omegaOpenCovers_withLowerSet_omega_one`, `Topology.WithLowerSet.gammaOpenCovers_withLowerSet_omega_one`, `Topology.WithLowerSet.nontrivial_withLowerSet_Iio_omega_one`, `Topology.WithLowerSet.noMaxOrder_withLowerSet_Iio_omega_one`, `Topology.WithLowerSet.uncountable_withLowerSet_Iio_omega_one`, `Topology.WithLowerSet.nonempty_omegaOpenCovers_withLowerSet_Iio_omega_one`, `Topology.WithLowerSet.gammaOpenCovers_withLowerSet_Iio_omega_one`: concrete instantiations on `ℕ`, $\omega_\omega$, and $\omega_1$.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; Engelking 1989, *General Topology*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Sobriety and Priestley Spectrality of the Lower Topology

`PaperLib.Topology.Order.LowerSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/LowerSpectral.lean) · 53 public theorems · 1 definitions · 751 lines

This module develops Harris's closed-subbasis intersection criterion for irreducible closed sets, order-theoretic instances and bridge lemmas on `Topology.WithLower`, specialization and bounded quasi-compactness of the lower topology (`Topology.IsLower`), unconditional sobriety of complete lattices in the lower topology, equivalence between compact lattice elements and quasi-compact subbasic opens, and Priestley's spectrality theorem for algebraic complete lattices in the lower topology, together with specializations to submodule and ideal lattices and sharpness witnesses on `Set Bool`, `ℕ`, `ℤ`, and `Set.Icc (0 : ℝ) 1`.

**Main declarations**

- `IsClosed.eq_sInter_sUnion_of_closedSubbasis`, `IsIrreducible.exists_subset_of_finite_biUnion_isClosed`, `IsIrreducible.eq_sInter_of_closedSubbasis`, `Topology.WithLower.closedSubbasis_reducible_ssubset_sInter_set_bool`: closed-subbasis representation of closed sets, finite closed union lemma for irreducible sets, Harris's closed-subbasis intersection criterion for nonempty irreducible closed sets, and the `[Nontrivial]` reducible counterexample on `Topology.WithLower (Set Bool)`.
- `Topology.WithLower.instNontrivial`, `Topology.WithLower.instLE`, `Topology.WithLower.instOrderBot`, `Topology.WithLower.instOrderTop`, `Topology.WithLower.instBoundedOrder`, `Topology.WithLower.instSemilatticeSup`, `Topology.WithLower.instSemilatticeInf`, `Topology.WithLower.instLattice`, `Topology.WithLower.instCompleteLattice`, `Topology.WithLower.instCompleteLinearOrder`, `Topology.WithLower.instIsCompactlyGenerated`: order-theoretic and compact-generation instances on `Topology.WithLower α`, paired with `@[simp]` bridge lemmas for `⊥`, `⊤`, `⊔`, `⊓`, `sSup`, `sInf`, and `IsCompactElement`.
- `Topology.IsLower.specializes_iff_le`, `Topology.IsLower.isGenericPoint_Ici`, `Topology.IsLower.isIrreducible_Ici`, `Topology.IsLower.eq_univ_of_isOpen_of_top_mem`, `Topology.IsLower.compactSpace`, `Topology.WithLower.not_compactSpace_nat`: specialization order, irreducible principal upper cones, quasi-compactness under `OrderTop`, and non-compactness of `Topology.WithLower ℕ`.
- `Topology.IsLower.sInf_mem_of_isIrreducible_isClosed`, `Topology.IsLower.eq_Ici_sInf_of_isIrreducible_isClosed`, `Topology.IsLower.isGenericPoint_sInf_of_isIrreducible_isClosed`, `Topology.IsLower.existsUnique_isGenericPoint_of_isIrreducible_isClosed`, `Topology.IsLower.quasiSober`, `Topology.WithLower.isIrreducible_univ_int`, `Topology.WithLower.not_quasiSober_int`: unconditional complete-lattice sobriety in the lower topology with unique generic point `sInf C`, and failure of quasi-sobriety on `Topology.WithLower ℤ`.
- `Topology.IsLower.isCompact_compl_upperClosure_of_forall_isCompactElement`, `Topology.IsLower.isCompact_compl_Ici_iff_isCompactElement`: quasi-compactness of basic open complements of finite upper closures of compact elements and exact equivalence between `IsCompact (Set.Ici k)ᶜ` and `IsCompactElement k`.
- `Topology.IsLower.compactLowerBasis`, `Topology.IsLower.isTopologicalBasis_compactLowerBasis`, `Topology.IsLower.prespectralSpace`, `Topology.IsLower.quasiSeparatedSpace`, `Topology.IsLower.spectralSpace`, `Submodule.spectralSpace_withLower`, `Ideal.spectralSpace_withLower`: Priestley's lower-topology spectrality theorem on algebraic complete lattices and its specialization to submodule and left-ideal lattices over arbitrary semirings.
- `Order.isCompactElement_unitInterval_iff`, `Order.not_isCompactlyGenerated_unitInterval`, `Topology.WithLower.isOpen_and_isCompact_unitInterval_iff`, `Topology.WithLower.quasiSeparatedSpace_unitInterval`, `Topology.WithLower.not_prespectralSpace_unitInterval`, `Topology.WithLower.not_spectralSpace_unitInterval`: sharpness on `Set.Icc (0 : ℝ) 1` showing that a nontrivial quasi-compact, $T_0$, sober, quasi-separated complete linear order in the lower topology can fail both prespectrality and spectrality when algebraicity is omitted.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional compactness and sobriety of complete lattices in the lower topology, Priestley's theorem that every algebraic complete lattice (including submodule and ideal lattices) is a spectral space in its lower topology, and non-spectrality of [0,1]. (9 declarations; Priestley 1994; Hochster 1969; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Priestley 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44135.x), *Intrinsic Spectral Topologies*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Nachbin's Theory of Compact Ordered Spaces and Priestley Cube Characterizations

`PaperLib.Topology.Order.Nachbin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/Nachbin.lean) · 44 public theorems · 4 definitions · 824 lines

This module develops Leopoldo Nachbin's separation, compact-hull, and monotone Urysohn theory for preordered topological spaces alongside Hilary Priestley's zero-dimensional cube characterizations and separating counterexamples.

**Main declarations**

- `Order.IsNormallyOrderedSpace`, `Order.isNormallyOrderedSpace_iff`: Nachbin's ordered normality mixin class asserting that disjoint closed lower and closed upper subsets admit disjoint open lower and open upper neighborhoods, with `OrderDual` symmetry, invariance under homeomorphic order isomorphisms, and equivalence with `NormalSpace` under the equality order (`∀ x y, x ≤ y ↔ x = y`).
- `PriestleySpace.evalBool`, `PriestleySpace.evalBool_apply`, `PriestleySpace.continuous_evalBool`, `PriestleySpace.monotone_evalBool`: canonical evaluation map into the boolean cube `ContinuousOrderHom α Bool → Bool`.
- `orderClosedTopology_iff_nhds_disjoint`, `orderClosedTopology_iff_disjoint_upperClosure_left`, `orderClosedTopology_iff_disjoint_upperClosure_lowerClosure`, `orderClosedTopology_tfae`, `PriestleySpace.toOrderClosedTopology`: Nachbin's pointwise neighborhood and hull-disjointness characterizations of `OrderClosedTopology`, unconditional deduction from `PriestleySpace`, and permanence of `OrderClosedTopology` and `PriestleySpace` under products, `OrderDual`, discrete topologies, and order-reflecting topological embeddings.
- `IsCompact.isClosed_upperClosure`, `IsCompact.isClosed_lowerClosure`, `IsCompact.isClosed_upperClosure_inter_lowerClosure`, `Order.instIsNormallyOrderedSpaceOfCompactSpace`: Nachbin's fundamental compact-hull closure theorem and compact ordered normality theorem on arbitrary preordered spaces.
- `Order.isNormallyOrderedSpace_iff_exists_isOpen_isClosed_lower`, `Order.IsNormallyOrderedSpace.exists_continuousOrderHom_Icc`, `Order.isNormallyOrderedSpace_iff_monotone_urysohn`, `Order.isNormallyOrderedSpace_tfae`, `Order.IsNormallyOrderedSpace.exists_continuous_monotone_Icc`, `Order.orderClosedTopology_of_forall_continuousOrderHom_Icc`, `Order.exists_continuousOrderHom_Icc_one_zero_of_not_le`, `Order.orderClosedTopology_iff_forall_continuousOrderHom_Icc`: open-closed lower interpolation, Nachbin's monotone Urysohn lemma, and Nachbin's compact order-separation theorem.
- `PriestleySpace.tfae_of_compactSpace`: five-way equivalence characterizing compact Priestley spaces via clopen upper separation, `ContinuousOrderHom α Bool` separation, closed order-embedding of `PriestleySpace.evalBool`, and order-embedding into a boolean power `ι → Bool`.
- `Order.not_priestleySpace_unitInterval`, `Order.instIsNormallyOrderedSpaceWithUpperSet`, `Order.not_orderClosedTopology_withUpperSet_fin_two`, `Order.FinThreeOverlap`, `Order.FinThreeOverlap.equivFin`, `Order.FinThreeOverlap.not_isNormallyOrderedSpace`: nontrivial separation witnesses distinguishing compact Priestley spaces (`ℕ → Bool`), compact order-closed non-Priestley spaces (`Set.Icc (0 : ℝ) 1`), normally ordered non-order-closed spaces (`Topology.WithUpperSet (Fin 2)`), and non-normally-ordered discrete-order spaces.

**Literature-linked results**

- *theorem, exact match* — Proves Nachbin's compact-hull closure theorem, ordered normality of compact order-closed spaces, Nachbin's monotone Urysohn theorem, and Priestley's characterization of compact Priestley spaces via embeddings into Boolean cubes. (8 declarations; Nachbin 1965; Priestley 1970; Davey & Priestley 2002)

**Sources**: [Nachbin 1965](https://openalex.org/W2062990109), *Topology and order*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*


### Peleg–Debreu and Nachbin Continuous Order Representations

`PaperLib.Topology.Order.PelegNachbin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/PelegNachbin.lean) · 7 public theorems · 3 definitions · 571 lines

This module establishes continuous real-valued strict order representation theorems and compact order-density vacuity results, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Countable order-dense subsets (`Order.IsOrderDenseSub`)**: definition and characterization of countable order-dense subsets for strict relations, together with the rational witness `Order.isOrderDenseSub_rat` on `ℝ` and vacuity of closed order-dense strict partial orders on compact topological spaces (`Order.empty_of_isClosed_strictOrder_orderDense_compact` and `Order.empty_of_isClosed_strictOrder_isOrderDenseSub_compact`).
2. **Peleg–Debreu continuous strict representation (`Order.peleg_debreu_continuous_strictMono`)**: existence of a continuous strictly `r`-monotone real-valued function on any topological space equipped with a strict partial order having open lower contours, spaciousness `closure {z | r z x} ⊆ {z | r z y}` whenever `r x y`, and a countable order-dense subset.
3. **Nachbin compact representation (`Order.nachbin_debreu_continuous_strictMono`)**: existence of a continuous strictly monotone real-valued function on any second-countable compact partially ordered space with an order-closed topology, proved via Nachbin's monotone Urysohn separation theorem.

**Main declarations**

- `Order.IsOrderDenseSub`, `Order.isOrderDenseSub_def`, `Order.isOrderDenseSub_iff`, `Order.isOrderDenseSub_rat`
- `Order.empty_of_isClosed_strictOrder_orderDense_compact`, `Order.empty_of_isClosed_strictOrder_isOrderDenseSub_compact`
- `Order.peleg_debreu_continuous_strictMono`
- `Order.nachbin_debreu_continuous_strictMono`

**Literature-linked results**

- *theorem, exact match* — Proves Peleg's continuous strictly monotone real representation theorem for spacious open-lower-contour strict partial orders with countable order-dense subsets and Nachbin's representation theorem on second-countable compact order-closed spaces. (3 declarations; Peleg 1970; Nachbin 1965)

**Sources**: [Nachbin 1965](https://openalex.org/W2062990109), *Topology and order*; [Peleg 1970](https://doi.org/10.2307/1909243), *Utility Functions for Partially Ordered Topological Spaces*


### Scott Exponentials, Complete Distributivity, and Scott-Closed Sub-dcpos

`PaperLib.Topology.Order.ScottExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/ScottExponential.lean) · 27 public theorems · 3 definitions · 841 lines

This module develops four foundational pillars of domain theory and point-free topology under standard Lean axioms:

1. **Scott opens of powersets (Sierpiński power $\Sigma^G$)**: the canonical order isomorphism `Order.powersetScottOpensOrderIso G` between upward-closed families of finite subsets `LowerSet (Finset G)ᵒᵈ` and the frame of Scott-open subsets `TopologicalSpace.Opens (Topology.WithScott (Set G))`.
2. **Scott quotient maps between dcpos**: `Topology.WithScott.isQuotientMap_of_surjective_scottContinuous`, showing that a surjective Scott-continuous join-semilattice homomorphism between directed-complete join-semilattices is a topological quotient map for the Scott topologies.
3. **Constructive complete distributivity and Vickers' continuity criterion**: the totally-below relation `Order.TotallyBelow` ($x \lll y$), the completely distributive lattice typeclass `Order.IsCompletelyDistributive`, the constructive proof that the frame of Scott opens of any continuous complete lattice is completely distributive (`Order.IsContinuousPreorder.isCompletelyDistributive_scottOpens`), preservation under sup-lattice retractions of frame embeddings (`Order.IsCompletelyDistributive.of_frameHom_suplatticeRetract`), and the converse continuity criterion (`Order.IsContinuousPreorder.of_scottOpens_completeDistrib`).
4. **Scott-closed subsets of continuous dcpos**: heredity of directed-completeness (`Order.IsDirectedComplete.subtype_of_isClosed`), heredity of continuity (`Order.IsContinuousPreorder.subtype_of_isClosed`), and coincidence of the subspace Scott topology with the intrinsic Scott topology on Scott-closed subsets (`Topology.WithScott.subtypeTopology_eq_scott_of_isClosed`).

**Main declarations**

- `Order.powersetScottOpensOrderIso`, `Order.powersetScottOpensOrderIso_apply`, `Order.powersetScottOpensOrderIso_symm_apply`: canonical order isomorphism `LowerSet (Finset G)ᵒᵈ ≃o TopologicalSpace.Opens (Topology.WithScott (Set G))`.
- `Topology.WithScott.isQuotientMap_of_surjective_scottContinuous`: topological quotient property of surjective Scott-continuous join-semilattice homomorphisms between directed-complete join-semilattices.
- `Order.TotallyBelow`, `Order.totallyBelow_def`, `Order.totallyBelow_iff`, `Order.TotallyBelow.le`, `Order.TotallyBelow.wayBelow`, `Order.TotallyBelow.mono`: the point-free totally-below relation $x \lll y$ on complete lattices.
- `Order.IsCompletelyDistributive`, `Order.isCompletelyDistributive_iff`, `Order.IsCompletelyDistributive.toIsContinuousPreorder`, `Order.IsContinuousPreorder.isCompletelyDistributive_scottOpens`, `Order.IsCompletelyDistributive.of_frameHom_suplatticeRetract`, `Order.IsContinuousPreorder.of_scottOpens_completeDistrib`: constructive complete distributivity of frames of Scott opens, invariance under sup-lattice retracts of frame homomorphisms, and Vickers' characterization of continuous complete lattices.
- `Order.IsDirectedComplete.subtype_of_isClosed`, `Order.IsContinuousPreorder.subtype_of_isClosed`, `Topology.WithScott.subtypeTopology_eq_scott_of_isClosed`: Scott-closed sub-dcpo permanence, continuity inheritance, and Scott subspace topology coincidence.
- `Order.totallyBelow_true_true`, `Order.not_totallyBelow_bot_bot`, `Order.isCompletelyDistributive_bool`, `Order.isCompletelyDistributive_set_nat`, `Order.isCompletelyDistributive_scottOpens_set_nat`, `Order.nonempty_powersetScottOpensOrderIso_nat`, `Topology.WithScott.isQuotientMap_evenPreimage_set_nat`, `Order.isDirectedComplete_Iic_true_bool`, `Order.isContinuousPreorder_Iic_true_bool`: non-vacuity and sharpness witnesses on `Bool`, `Set ℕ`, and `Set.Iic true`.

**Literature-linked results**

- *theorem, exact match* — Proves Vickers' equivalence between continuity of a complete lattice and complete distributivity of its frame of Scott opens, quotientness of surjective Scott-continuous join-semilattice maps, and heredity of continuity and Scott topology on Scott-closed subsets. (7 declarations; Vickers 1989; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013)

**Sources**: Vickers 1989, *Topology via Logic*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Scott and Lawson Topologies on Continuous and Algebraic Posets

`PaperLib.Topology.Order.ScottLawson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/ScottLawson.lean) · 44 public theorems · 3 definitions · 833 lines

This module develops directed-complete preorders (`Order.IsDirectedComplete`), way-below upper cones (`Order.wayBelowIoi`), the Gierz way-below interpolation property, canonical Scott-open bases on continuous preorders, the Hoffmann--Lawson sobriety theorem for continuous directed-complete posets, compact saturated sets in the Scott topology, and the compactness, Hausdorffness, and Priestley structure of the Lawson topology on complete, continuous, and algebraic lattices.

**Main declarations**

- `Order.wayBelowIoi`: the way-below upper cone `{y : P | Order.WayBelow x y}` of `x : P`, with upper-set, antitonicity, compact-element collapse (`Order.wayBelowIoi_eq_Ici_of_isCompactElement`), and order-inclusion (`Order.wayBelowIoi_subset_Ici`) laws.
- `Order.IsDirectedComplete`, `Order.directedSup`: directed-completeness mixin on preorders stating that every nonempty upward-directed subset admits a least upper bound, with complete-lattice, product (`Prod`, `Pi`), `PUnit`, and order-isomorphism permanence, and `[Nontrivial]` positive (`Set ℕ`, `Set.Icc (0 : ℝ) 1`) and negative (`ℕ`, `ℚ`) witnesses.
- `Order.WayBelow.le_of_preorder`, `Order.WayBelow.exists_between`, `Order.instIsContinuousPreorderOfCompleteLinearOrder`, `Nat.isCompactElement`, `Nat.instIsContinuousPreorder`: preorder-general inequality `WayBelow x y → x ≤ y`, the Gierz way-below interpolation theorem on continuous preorders, and continuity of complete linear orders and `ℕ`.
- `Topology.IsScott.isOpen_wayBelowIoi`, `Topology.IsScott.isTopologicalBasis_wayBelowIoi`, `Topology.IsScott.nhds_hasBasis_wayBelowIoi`, `Topology.IsScott.isOpen_iff_wayBelow`: Scott-openness of way-below cones, topological and neighborhood filter bases, and open-set characterization on continuous preorders.
- `Topology.IsScott.exists_unique_isGenericPoint_of_isIrreducible_isClosed`, `Topology.IsScott.quasiSober`, `Topology.IsScott.sInter_isOpen_superset_eq_of_isUpperSet`, `Topology.IsScott.exists_subset_of_directed_isCompact_isUpperSet`, `Topology.IsScott.isCompact_sInter_of_directed_isCompact_isUpperSet`, `Topology.not_quasiSober_withScott_nat`: the Hoffmann--Lawson sobriety theorem for continuous directed-complete posets, Scott-open neighborhood intersection for upper sets, Hofmann--Mislove well-filteredness and filtered compactness stability for compact upper sets, and the `[Nontrivial]` non-sober witness `Topology.WithScott ℕ`.
- `Topology.IsLawson.compactSpace`, `Topology.WithLawson.instCompactSpace`: unconditional Lawson compactness of complete lattices via Alexander's subbasis theorem.
- `Topology.IsLawson.orderClosedTopology`, `Topology.IsLawson.t2Space`, `Topology.IsLawson.normalSpace`, `Topology.IsLawson.isNormallyOrderedSpace`, `Topology.IsLawson.compact_t2_normal_normallyOrdered`, `Topology.IsLawson.compact_t2_normal`: Lawson order-closedness, Hausdorffness on continuous posets, and topological + Nachbin ordered normality on continuous complete lattices.
- `Topology.IsLawson.isClopen_Ici_of_isCompactElement`, `Topology.IsLawson.priestleySpace_of_isCompactlyGenerated`, `Topology.IsLawson.totallySeparatedSpace_of_isCompactlyGenerated`: clopenness of principal upper sets of compact elements and Priestley / total-disconnectedness structure on algebraic lattices.
- `Topology.lawson_eq_preorder_topology`, `Topology.instIsLawsonOfCompleteLinearOrder`, `Topology.WithLawson.connectedSpace_unitInterval`, `Topology.WithLawson.not_priestleySpace_unitInterval`, `Topology.WithLawson.priestleySpace_set_nat`, `Topology.WithLawson.totallySeparatedSpace_set_nat`: coincidence of the Lawson and order topologies on complete linear orders and `[Nontrivial]` witnesses contrasting `Set.Icc (0 : ℝ) 1` and `Set ℕ`.

**Literature-linked results**

- *theorem, exact match* — Proves way-below interpolation on continuous preorders, the Hoffmann-Lawson sobriety theorem for continuous dcpos, filtered intersection compactness in the Scott topology, compactness/Hausdorffness/ordered normality of the Lawson topology on continuous lattices, and Priestley zero-dimensionality on algebraic lattices. (9 declarations; Gierz, Hofmann, Keimel et al. 1980; Scott 1972; Hoffmann 1979; Goubault-Larrecq 2013)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Scott 1972](https://doi.org/10.1007/bfb0073967), *Continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Hoffmann 1979](https://doi.org/10.1007/bf02194315), *Sobrification of partially ordered sets*


### Sober Spaces as Monotone Convergence Spaces and Core-Compact Scott Products

`PaperLib.Topology.Order.SoberMonotoneConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/SoberMonotoneConvergence.lean) · 8 public theorems · 1 definitions · 404 lines

This module establishes two foundational results connecting sobriety, the specialization order, and Scott topologies on products of directed-complete posets:

1. **Sober spaces as monotone convergence spaces** (Gierz et al., *Continuous Lattices and Domains*, Exercise O-5.15): every sober space (`[QuasiSober X] [T0Space X]`) is directed-complete in its specialization order (`Topology.quasiSober_isDirectedComplete`), every open set is Scott-open (`Topology.IsOpen.isScottOpen_of_quasiSober`), every closed set is closed under directed suprema (`Topology.IsClosed.dirSupClosed_of_quasiSober`) and equals the lower closure of its maximal elements (`Topology.IsClosed.eq_lowerClosure_maximals_of_quasiSober`), every $T_0$ topology refines the upper topology of its specialization order (`Topology.upper_le_of_t0Space`), and the specialization order of a $T_1$ space is discrete (`Topology.specializationOrder_eq_discrete_of_t1Space`).
2. **Core-compactness of posets and Scott products** (Gierz et al., Exercise II-4.26; Jia, 2018, Theorem 2.5.7): for a partial order `L : Type u`, core-compactness of `Topology.WithScott L` is equivalent to the Scott topology on `S × L` coinciding with the product of the Scott topologies on `S` and `L` for all dcpos `S : Type u`, for all complete lattices `S : Type u`, and for `S = TopologicalSpace.Opens (Topology.WithScott L)` (`Topology.IsScott.isContinuousPreorder_opens_tfae`), together with a non-vacuity witness on `Bool` (`Topology.WithScott.coreCompactSpace_bool`).

**Main declarations**

- `Topology.quasiSober_isDirectedComplete`: every sober space (`[QuasiSober X] [T0Space X]`) is directed-complete in its specialization order `specializationOrder X`.
- `Topology.IsOpen.isScottOpen_of_quasiSober`: every open set in a sober space is Scott-open with respect to `specializationOrder X`.
- `Topology.IsClosed.dirSupClosed_of_quasiSober`: every closed set in a sober space is closed under nonempty directed suprema in `specializationOrder X`.
- `Topology.IsClosed.eq_lowerClosure_maximals_of_quasiSober`: every closed subset `C` of a sober space equals the lower closure of `{m | Maximal (· ∈ C) m}` in `specializationOrder X`.
- `Topology.upper_le_of_t0Space`: on any $T_0$ space `X`, the upper topology of `specializationOrder X` is coarser than or equal to the topology of `X`.
- `Topology.specializationOrder_eq_discrete_of_t1Space`: on any $T_1$ space `X`, the specialization order is discrete (`(specializationOrder X).le x y ↔ x = y`).
- `Topology.IsScott.isContinuousPreorder_opens_tfae`: four-way equivalence characterizing core-compactness of `Topology.WithScott L` for a partial order `L : Type u` via coincidence of the Scott topology on `S × L` with the product of Scott topologies.
- `Topology.WithScott.coreCompactSpace_bool`: non-vacuity witness on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves that every sober space is a dcpo under specialization with Scott-open opens and maximal-generated closed sets, and proves that core-compactness of WithScott L is equivalent to Scott(S x L) = Scott(S) x Scott(L) across dcpos and complete lattices S. (7 declarations; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013; Hoffmann 1979; Vickers 1989)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Vickers 1989, *Topology via Logic*; [Hoffmann 1979](https://doi.org/10.1007/bf02194315), *Sobrification of partially ordered sets*


### The Sorgenfrey Line

`PaperLib.Topology.Order.SorgenfreyLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/SorgenfreyLine.lean) · 44 public theorems · 5 definitions · 535 lines

This module constructs the Sorgenfrey line (`TopologicalSpace.SorgenfreyLine`), i.e., the real line $\mathbb{R}$ equipped with its standard additive group and linear order structures together with the lower-limit topology generated by half-open intervals $[a, b)$ ($a < b$). We establish its topological basis, clopenness of half-open intervals and rays, neighborhood bases, closures of open intervals, strict fineness over the Euclidean real line, separation and countability properties (first-countable, separable, zero-dimensional, submetrizable, $T_2$, $T_1$, regular, completely regular, Tychonoff $T_{3\frac{1}{2}}$, semiregular, $T_{\frac{1}{2} 3}$, functionally Hausdorff, totally disconnected, and neither second-countable nor metrizable), and prove that addition is jointly continuous while negation is discontinuous, so the Sorgenfrey line is a commutative paratopological group that fails to be a topological group.

**Main declarations**

- `TopologicalSpace.SorgenfreyLine`, `TopologicalSpace.SorgenfreyLine.ofReal`, `TopologicalSpace.SorgenfreyLine.equivReal`, `TopologicalSpace.SorgenfreyLine.instAddCommGroup`, `TopologicalSpace.SorgenfreyLine.instLinearOrder`, `TopologicalSpace.SorgenfreyLine.instIsOrderedAddMonoid`: carrier type, canonical bijection with $\mathbb{R}$, and term-mode additive group and ordered group instances with `@[simp]` evaluation API.
- `TopologicalSpace.SorgenfreyLine.sorgenfreyBasis`, `TopologicalSpace.SorgenfreyLine.instTopologicalSpace`, `TopologicalSpace.SorgenfreyLine.isTopologicalBasis_sorgenfreyBasis`, `TopologicalSpace.SorgenfreyLine.isOpen_Ico`, `TopologicalSpace.SorgenfreyLine.isClosed_Ico`, `TopologicalSpace.SorgenfreyLine.isClopen_Ico`, `TopologicalSpace.SorgenfreyLine.isOpen_iff_forall_exists_Ico`, `TopologicalSpace.SorgenfreyLine.mem_nhds_iff_exists_Ico`, `TopologicalSpace.SorgenfreyLine.hasBasis_nhds_Ico`, `TopologicalSpace.SorgenfreyLine.hasBasis_nhds_Ico_nat`, `TopologicalSpace.SorgenfreyLine.closure_Ioo`, `TopologicalSpace.SorgenfreyLine.left_mem_closure_Ioo`, `TopologicalSpace.SorgenfreyLine.continuous_toReal`, `TopologicalSpace.SorgenfreyLine.not_continuous_ofReal`: lower-limit topology, basis, clopen intervals, neighborhood bases, open-interval closures, and comparison with the Euclidean topology on $\mathbb{R}$.
- `TopologicalSpace.SorgenfreyLine.instFirstCountableTopology`, `TopologicalSpace.SorgenfreyLine.instSeparableSpace`, `TopologicalSpace.SorgenfreyLine.instZeroDimensionalSpace`, `TopologicalSpace.SorgenfreyLine.instT2Space`, `TopologicalSpace.SorgenfreyLine.instT1Space`, `TopologicalSpace.SorgenfreyLine.instRegularSpace`, `TopologicalSpace.SorgenfreyLine.instCompletelyRegularSpace`, `TopologicalSpace.SorgenfreyLine.instT35Space`, `TopologicalSpace.SorgenfreyLine.instIsSemiregularSpace`, `TopologicalSpace.SorgenfreyLine.instIsSemiregularT1Space`, `TopologicalSpace.SorgenfreyLine.isSubmetrizableSpace`, `TopologicalSpace.SorgenfreyLine.isFunctionallyHausdorff`, `TopologicalSpace.SorgenfreyLine.instTotallyDisconnectedSpace`, `TopologicalSpace.SorgenfreyLine.not_secondCountableTopology`, `TopologicalSpace.SorgenfreyLine.not_metrizableSpace`: countability, separation, zero-dimensionality, and non-metrizability of the Sorgenfrey line.
- `TopologicalSpace.SorgenfreyLine.instContinuousAdd`, `TopologicalSpace.SorgenfreyLine.not_continuous_neg`, `TopologicalSpace.SorgenfreyLine.not_isTopologicalAddGroup`: joint continuity of addition and discontinuity of negation on `SorgenfreyLine`.

**Literature-linked results**

- *theorem, exact match* — Proves clopenness of [a, b), submetrizability, failure of second countability and metrizability, and discontinuity of additive negation showing R_l is a paratopological group but not a topological group. (7 declarations; Sorgenfrey 1947; van Douwen & Pfeffer 1979; Heath & Michael 1971; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Sorgenfrey 1947](https://doi.org/10.1090/s0002-9904-1947-08858-3), *On the topological product of paracompact spaces*; [van Douwen & Pfeffer 1979](https://doi.org/10.2140/pjm.1979.81.371), *Some properties of the Sorgenfrey line and related spaces*; [Heath & Michael 1971](https://openalex.org/W2732247486), *A property of the Sorgenfrey line*


### Hereditary Normality of the Sorgenfrey Line and Non-Normality of the Sorgenfrey Plane

`PaperLib.Topology.Order.SorgenfreyPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/SorgenfreyPlane.lean) · 5 public theorems · 1 definitions · 237 lines

This module establishes the classical separation and covering properties of the Sorgenfrey line $\mathbb{R}_{\ell}$ (`TopologicalSpace.SorgenfreyLine`) and its square $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$:

- `TopologicalSpace.SorgenfreyLine` is hereditarily Lindelöf (`HereditarilyLindelofSpace`),
- `TopologicalSpace.SorgenfreyLine` is completely (hereditarily) normal (`CompletelyNormalSpace`) and hence a $T_5$-space (`T5Space`),
- the Sorgenfrey plane `TopologicalSpace.SorgenfreyLine × TopologicalSpace.SorgenfreyLine` is not normal (`¬ NormalSpace`), established via Jones's cardinality argument along the closed discrete anti-diagonal $\{(x, -x) \mid x \in \mathbb{R}\}$.

**Main declarations**

- `TopologicalSpace.SorgenfreyLine.instHereditarilyLindelofSpace`: `HereditarilyLindelofSpace` instance on `TopologicalSpace.SorgenfreyLine`.
- `TopologicalSpace.SorgenfreyLine.instCompletelyNormalSpace`, `TopologicalSpace.SorgenfreyLine.instT5Space`: `CompletelyNormalSpace` and `T5Space` instances on `TopologicalSpace.SorgenfreyLine`.
- `TopologicalSpace.SorgenfreyLine.antiDiagonal`, `TopologicalSpace.SorgenfreyLine.isClosed_antiDiagonal`, `TopologicalSpace.SorgenfreyLine.isClosed_of_subset_antiDiagonal`, `TopologicalSpace.SorgenfreyLine.not_normalSpace_prod`: the closed discrete anti-diagonal and non-normality of `TopologicalSpace.SorgenfreyLine × TopologicalSpace.SorgenfreyLine`.

**Literature-linked results**

- *theorem, exact match* — Proves closedness and discreteness of the anti-diagonal in R_l x R_l and deduces via Jones's cardinality argument that the Sorgenfrey plane is not normal. (3 declarations; Sorgenfrey 1947; Jones 1937; Engelking 1989; Munkres 2000)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Sorgenfrey 1947](https://doi.org/10.1090/s0002-9904-1947-08858-3), *On the topological product of paracompact spaces*; [Jones 1937](https://doi.org/10.1090/s0002-9904-1937-06622-5), *Concerning normal and completely normal spaces*


### Cardinal Invariants, Interval Decompositions, and Kunen Reductions of Suslin Lines

`PaperLib.Topology.Order.SuslinLine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/SuslinLine/Basic.lean) · 17 public theorems · 2 definitions · 922 lines

Reusable structure theory for linearly ordered topological spaces (LOTS) with the Suslin property and for Suslin lines:

1. **Bennett--Lutzer cardinal inequalities**: $\aleph_0 \le c(X)$ for infinite Hausdorff spaces, $d(X) \le c(X)^+$ for all LOTS (giving $d(X) \le \aleph_1$ under `HasSuslinProperty X` and $d(X) = \aleph_1$ for Suslin lines), and $w(X) \le \max(\aleph_0, d(X))$ with $w(X) = d(X)$ for densely ordered LOTS (giving $w(X) \le \aleph_1$, $w(X) = \aleph_1$, and an $\omega_1$-indexed topological basis of nonempty open sets for densely ordered Suslin lines).
2. **Countable open-interval decomposition**: in any densely ordered endpoint-free ccc LOTS, every nonempty open order-connected subset is a countable union of open intervals $(a_n, b_n)$ with endpoints inside the set.
3. **Kunen's Suslin-line reductions (under standard Lean axioms, formalized under standard Lean axioms, from `IsSuslinLine Y`)**: a nontrivial, densely ordered, endpoint-free Suslin line with no separable nonempty open intervals; a left-separated densely ordered endpoint-free Suslin line with no separable nonempty open intervals; and a nontrivial connected Suslin line via `DedekindCut`.
4. **Concrete `[Nontrivial]` non-vacuity witnesses on $\mathbb{Q}$ and $\mathbb{R}$**.

**Public declarations** (extracted from source; the module docstring lists none)

`aleph0_le_cellularity`, `topologicalDensity_le_succ_cellularity`, `topologicalDensity_le_aleph_one_of_hasSuslinProperty`, `topologicalWeight_le_max_aleph0_topologicalDensity`, `topologicalWeight_eq_topologicalDensity`, `topologicalWeight_le_aleph_one_of_hasSuslinProperty`, `exists_iUnion_Ioo_eq_of_isOpen_ordConnected`, `IsSuslinLine.topologicalDensity_eq_aleph_one`, `IsSuslinLine.topologicalWeight_eq_aleph_one`, `IsSuslinLine.exists_isTopologicalBasis_aleph_one`, `IsSuslinLine.exists_denselyOrdered_noEndpoints_noSeparableIoo`, `IsSuslinLine.exists_leftSeparated_denselyOrdered_noSeparableIoo`, `IsSuslinLine.exists_connectedSpace`, `topologicalWeight_eq_topologicalDensity_rat`, `topologicalWeight_eq_topologicalDensity_real`, `exists_iUnion_Ioo_eq_Ioi_zero_rat`, `exists_iUnion_Ioo_eq_Ioi_zero_real`

**Literature-linked results**

- *theorem, exact match* — Proves d(X) &lt;= c(X)^+ and w(X) = d(X) = aleph_1 on densely ordered Suslin lines, countable open-interval decompositions of open convex sets, and Kunen's reductions producing nowhere-separable, left-separated, and connected Suslin lines from any Suslin line. (8 declarations; Kunen 1980; Jech 2003; Todorčević 1984; Juhász 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Todorčević 1984](https://doi.org/10.1016/b978-0-444-86580-9.50009-4), *Trees and Linearly Ordered Sets*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*


### Aronszajn Lines, Suslin Lines, Left-Separated Spaces, and Hereditary Lindelöfness

`PaperLib.Topology.Order.SuslinLine.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/SuslinLine/Defs.lean) · 60 public theorems · 3 definitions · 820 lines

Reusable infrastructure for order-topological set theory:

1. **Aronszajn lines** (`Order.IsAronszajnLine`): uncountable linear orders embedding neither $\omega_1$, $\omega_1^{\mathrm{op}}$, nor any uncountable subset of $\mathbb{R}$, with unfolding APIs, universe-polymorphic $\omega_1$-embedding helpers, equivalence with banning embeddings of uncountable subsets into $\mathbb{R}$, order-isomorphism and dual invariance, and negative witnesses on $\mathbb{Q}$, $\mathbb{R}$, and $\omega_1$.
2. **Suslin lines** (`TopologicalSpace.IsSuslinLine`): LOTS with `HasSuslinProperty` that are not separable, with uncountability, first countability, absence of $\omega_1$ and $\omega_1^{\mathrm{op}}$ copies, invariance under order isomorphisms, dense subspaces of densely ordered LOTS, `DedekindCut`, and order duals, bridge to `Order.IsAronszajnLine`, and negative witnesses.
3. **Left-separated spaces** (`TopologicalSpace.IsLeftSeparatedSpace`): exact dual of `TopologicalSpace.IsRightSeparatedSpace`, including homeomorphism invariance, exact equivalence with `IsLeftSeparatedSeq`, the weight bound $\#X \le w(X)$, closure bounds for countable subsets when $\#X \le \aleph_1$, subspace heredity at equal cardinality (hence for uncountable subspaces when $\#X \le \aleph_1$), countably infinite $T_1$ spaces, and positive/negative witnesses on $\mathbb{N}$, $\mathbb{Q}$, `Bool`, and $\mathbb{R}$ (under standard Lean axioms, via König's theorem).
4. **Hereditary Lindelöfness of ccc LOTS**: every LOTS with `HasSuslinProperty` is hereditarily Lindelöf (`OrderTopology.exists_countable_subcover_of_hasSuslinProperty`, `lindelofSpace_subtype_of_hasSuslinProperty`, `hereditaryLindelofDegree_le_aleph0_of_hasSuslinProperty`), with sharpness witness $\omega_1$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAronszajnLine`, `isAronszajnLine_iff_omega1_univ`, `isEmpty_real_subset_embedding_iff`, `isAronszajnLine_iff_no_embedding_real`, `_root_.OrderIso.isAronszajnLine_iff`, `isAronszajnLine_orderDual_iff`, `not_isAronszajnLine_rat`, `not_isAronszajnLine_real`, `not_isAronszajnLine_omega1`, `IsSuslinLine`, `IsSuslinLine.uncountable`, `IsSuslinLine.firstCountableTopology`, `IsSuslinLine.isEmpty_omega1_embedding`, `IsSuslinLine.isEmpty_omega1_dual_embedding`, `_root_.OrderIso.isSuslinLine_iff`, `_root_.Dense.isSuslinLine_subtype_iff`, `_root_.Dense.isSuslinLine_subtype`, `_root_.DedekindCut.isSuslinLine_iff`, `isSuslinLine_orderDual_iff`, `IsSuslinLine.isAronszajnLine_of_isEmpty_real_embedding`, `not_isSuslinLine_rat`, `not_isSuslinLine_real`, `not_isSuslinLine_omega1`, `IsLeftSeparatedSpace`, `IsLeftSeparatedSpace.infinite`, `IsLeftSeparatedSpace.exists_equiv_card`, `_root_.Homeomorph.isLeftSeparatedSpace_iff`, `isLeftSeparatedSpace_iff_exists_isLeftSeparatedSeq`, `IsLeftSeparatedSpace.mk_le_topologicalWeight`, `IsLeftSeparatedSpace.exists_closure_subset_initial_of_countable`, `IsLeftSeparatedSpace.countable_closure_of_countable_of_card_le_aleph_one`, `IsLeftSeparatedSpace.subtype_of_card_eq`, `IsLeftSeparatedSpace.subtype_of_uncountable_of_card_le_aleph_one`, `IsLeftSeparatedSpace.of_countable_infinite`, `isLeftSeparatedSpace_nat`, `isLeftSeparatedSpace_rat`, `not_isLeftSeparatedSpace_bool`, `not_isLeftSeparatedSpace_real`, `exists_countable_subcover_of_hasSuslinProperty`, `isLindelof_of_hasSuslinProperty` …

**Literature-linked results**

- *theorem, exact match* — Establishes uncountability, first countability, Dedekind-cut invariance, and hereditary Lindelofness of Suslin lines, bridges Suslin lines without uncountable real suborders to Aronszajn lines, and proves |X| &lt;= w(X) for left-separated spaces. (9 declarations; Kunen 1980; Jech 2003; Todorčević 1984; Juhász 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Todorčević 1984](https://doi.org/10.1016/b978-0-444-86580-9.50009-4), *Trees and Linearly Ordered Sets*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*


### Continuous Meet-Semilattices, Locally Compact Open Frames, and Finite Web Spaces

`PaperLib.Topology.Order.WebSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/WebSpace/Basic.lean) · 14 public theorems · 2 definitions · 460 lines

This module develops the topological and order-theoretic bridges connecting continuous binary specialization meets, local compactness of open-set frames, finite-index $\kappa$-distributivity, and $\kappa$-web spaces:

- `PaperLib.TopologicalSpace.iterMeet`: iterated left-associated specialization meet of $n + 1$ points induced by a binary meet operation $\mu : Y \times Y \to Y$, together with continuity (`PaperLib.TopologicalSpace.continuous_iterMeet`), idempotence on constant tuples in $T_0$ spaces (`PaperLib.TopologicalSpace.iterMeet_const`), lower bounds in `Specialization Y` (`PaperLib.TopologicalSpace.iterMeet_le`), and local open-neighborhood stability (`PaperLib.TopologicalSpace.exists_isOpen_iterMeet_subset`).
- `PaperLib.TopologicalSpace.Opens.wayBelow_interior_of_isCompact`, `PaperLib.TopologicalSpace.Opens.isContinuousPreorder_of_forall_compact_nhd`, and `PaperLib.TopologicalSpace.Opens.isContinuousPreorder_of_locallyCompactSpace`: compact-inclusion criterion for the way-below relation in `Opens Y` and continuity of the open-set frame `Opens Y` on every locally compact space.
- `PaperLib.TopologicalSpace.Opens.isKappaDistributive_of_continuous_meet` and `PaperLib.TopologicalSpace.isKappaWebSpace_of_continuous_meet`: every $T_0$ space whose specialization order admits a continuous binary meet operation has a $\kappa$-distributive open-set frame `Opens Y` and is a $\kappa$-web space for every integer $\kappa \ge 2$.
- Concrete witnesses: for every integer $\kappa \ge 2$, the upper-set space `Topology.WithUpperSet Bool` is a $\kappa$-web space (`PaperLib.TopologicalSpace.isKappaWebSpace_withUpperSet_bool`) and its open-set frame is $\kappa$-distributive (`PaperLib.TopologicalSpace.isKappaDistributive_opens_withUpperSet_bool`); conversely, `ℝ` is not a $3$-web space (`PaperLib.TopologicalSpace.not_isKappaWebSpace_three_real`).

**Main declarations**

- `PaperLib.TopologicalSpace.iterMeet`, `PaperLib.TopologicalSpace.iterMeet_zero`, `PaperLib.TopologicalSpace.iterMeet_succ`, `PaperLib.TopologicalSpace.continuous_iterMeet`, `PaperLib.TopologicalSpace.iterMeet_const`, `PaperLib.TopologicalSpace.iterMeet_le`, `PaperLib.TopologicalSpace.exists_isOpen_iterMeet_subset`
- `PaperLib.TopologicalSpace.Opens.wayBelow_interior_of_isCompact`, `PaperLib.TopologicalSpace.Opens.isContinuousPreorder_of_forall_compact_nhd`, `PaperLib.TopologicalSpace.Opens.isContinuousPreorder_of_locallyCompactSpace`
- `PaperLib.TopologicalSpace.Opens.isKappaDistributive_of_continuous_meet`, `PaperLib.TopologicalSpace.isKappaWebSpace_of_continuous_meet`
- `PaperLib.TopologicalSpace.isKappaWebSpace_withUpperSet_bool`, `PaperLib.TopologicalSpace.isKappaDistributive_opens_withUpperSet_bool`, `PaperLib.TopologicalSpace.not_isKappaWebSpace_three_real`

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### $\kappa$-Meets, $\kappa$-Web Spaces, and $\kappa$-Meet-Subsemilattice Bases

`PaperLib.Topology.Order.WebSpace.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/WebSpace/Defs.lean) · 20 public theorems · 6 definitions · 357 lines

This module defines the order-theoretic and topological primitives for $\kappa$-web spaces and neighborhood bases of $\kappa$-meet-subsemilattices, following Ern\'e's cardinal-parameterized distributivity and web-space framework:

- `PaperLib.Order.HasKappaMeets`: existence of greatest lower bounds for all subsets of cardinality strictly smaller than $\kappa : \mathrm{WithTop}\ \mathrm{Cardinal}$, together with downward monotonicity in $\kappa$ (`PaperLib.Order.hasKappaMeets_of_le`) and sufficiency of a greatest element and binary meets for all $\kappa \le \aleph_0$ (`PaperLib.Order.hasKappaMeets_of_isTop_of_binary`).
- `PaperLib.TopologicalSpace.specLowerBounds`: the specialization lower-bound locus $A^\downarrow$ of all points $y \in Y$ specializing below every $a \in A$ in `Specialization Y`.
- `PaperLib.TopologicalSpace.IsKappaWebSpace`: $\kappa$-web spaces, where every neighborhood $U$ of $x$ admits a subneighborhood $V$ such that every subset $A$ with $x \in A \subseteq V$ and $|A| < \kappa$ has a specialization lower bound in $U$, together with downward monotonicity (`PaperLib.TopologicalSpace.IsKappaWebSpace.of_le`) and the universal $2$-web property (`PaperLib.TopologicalSpace.isKappaWebSpace_two`).
- `PaperLib.TopologicalSpace.IsWideWebSpace`: wide web spaces, defined as $\aleph_0$-web spaces, together with the finite-subset characterization (`PaperLib.TopologicalSpace.isWideWebSpace_iff`).
- `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice` and `PaperLib.TopologicalSpace.HasKappaMeetSubsemilatticeBasis`: subsets closed under meets of $< \kappa$ elements in the ambient specialization preorder, closure under binary and nonempty finite meets for $3 \le \kappa$ (`PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice.closed_binary_meet`, `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice.closed_finset_meet`), and neighborhood bases thereof.

**Main declarations**

- `PaperLib.Order.HasKappaMeets`, `PaperLib.Order.hasKappaMeets_def`, `PaperLib.Order.hasKappaMeets_iff`, `PaperLib.Order.hasKappaMeets_of_le`, `PaperLib.Order.hasKappaMeets_of_isTop_of_binary`
- `PaperLib.TopologicalSpace.specLowerBounds`, `PaperLib.TopologicalSpace.specLowerBounds_def`, `PaperLib.TopologicalSpace.mem_specLowerBounds_iff`, `PaperLib.TopologicalSpace.specLowerBounds_antitone`, `PaperLib.TopologicalSpace.mem_specLowerBounds_singleton`
- `PaperLib.TopologicalSpace.IsKappaWebSpace`, `PaperLib.TopologicalSpace.isKappaWebSpace_iff`, `PaperLib.TopologicalSpace.IsKappaWebSpace.of_le`, `PaperLib.TopologicalSpace.isKappaWebSpace_two`
- `PaperLib.TopologicalSpace.IsWideWebSpace`, `PaperLib.TopologicalSpace.instIsKappaWebSpaceAleph0`, `PaperLib.TopologicalSpace.isWideWebSpace_iff`, `PaperLib.TopologicalSpace.isWideWebSpace_iff_isKappaWebSpace_aleph0`
- `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice`, `PaperLib.TopologicalSpace.isKappaMeetSubsemilattice_def`, `PaperLib.TopologicalSpace.isKappaMeetSubsemilattice_iff`, `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice.of_le`, `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice.closed_binary_meet`, `PaperLib.TopologicalSpace.IsKappaMeetSubsemilattice.closed_finset_meet`
- `PaperLib.TopologicalSpace.HasKappaMeetSubsemilatticeBasis`, `PaperLib.TopologicalSpace.hasKappaMeetSubsemilatticeBasis_iff`, `PaperLib.TopologicalSpace.HasKappaMeetSubsemilatticeBasis.of_le`

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*


### Well-Ordered Subsets of Linearly Ordered Spaces

`PaperLib.Topology.Order.WellOrderedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Order/WellOrderedSet.lean) · 40 public theorems · 3 definitions · 439 lines

This module develops the order-theoretic, topological, and measure-theoretic structure of well-ordered subsets (`Set.IsWF`) of linearly ordered spaces:

1. **Order well-ordering and strict upper successors**: on a linear order `α`, any well-founded subset `s : Set α` induces a well-order on the subtype `s` (`Set.IsWF.wellFoundedLT_subtype`, `Set.IsWF.isWellOrder_subtype`). Every upper slice `s ∩ (a, ∞)` is again well-founded (`Set.IsWF.upperSlice`), yielding a canonical least strict successor `Set.IsWF.strictSucc` whenever `s ∩ (a, ∞)` is nonempty, separated from `s` by a disjoint open gap `(a, hs.strictSucc hne)` (`Set.IsWF.disjoint_Ioo_strictSucc`). Distinct elements of `s` with nonempty upper slices have pairwise disjoint successor gap intervals (`Set.IsWF.disjoint_Ioo_strictSucc_of_ne`), while at most one element of `s` has empty strict upper slice (`Set.subsingleton_maximalSlice`).
2. **Countability in second-countable and separable dense order topologies**: every well-ordered subset of a second-countable linearly ordered topological space is countable (`Set.IsWF.countable`), and consequently every well-ordered subset of a separable densely ordered space with the order topology is countable (`Set.IsWF.countable_of_separableSpace`).
3. **Nowhere density in nontrivial densely ordered spaces**: in any nontrivial densely ordered linearly ordered space equipped with the order topology (without any countability or metrizability assumption), every well-ordered subset is nowhere dense (`Set.IsWF.isNowhereDense`), and dually every co-well-founded subset is nowhere dense (`Set.WellFoundedOn.isNowhereDense_gt`).
4. **Atomless and absolutely continuous measure zero**: in a second-countable (or separable dense) linearly ordered space with the order topology, every well-ordered subset has measure zero under any measure vanishing on singletons (`Set.IsWF.measure_zero`, `Set.IsWF.measure_zero_of_separableSpace`) and under any measure absolutely continuous with respect to such a measure (`Set.IsWF.measure_zero_of_absolutelyContinuous`, `Set.IsWF.measure_zero_of_absolutelyContinuous_of_separableSpace`).
5. **Sharpness and counterexamples**: concrete examples in `OrderTopology` showing that nontriviality (`OrderTopology.unitUniv_isWF_and_not_isNowhereDense`) and dense ordering (`OrderTopology.intNonneg_isWF_and_not_isNowhereDense`) are essential for nowhere density, that infinite well-ordered subsets of `ℝ` need not be closed (`OrderTopology.negReciprocalSet`, `OrderTopology.zero_mem_closure_diff_negReciprocalSet`), and that countable nowhere-dense subsets of `ℝ` need not be well-ordered (`OrderTopology.posReciprocalSet`, `OrderTopology.posReciprocalSet_countable_isNowhereDense_not_isWF`).

**Main declarations**

- `Set.IsWF.wellFoundedLT_subtype`, `Set.IsWF.isWellOrder_subtype`, `Set.IsWF.upperSlice`: subtype well-ordering and hereditary well-foundedness of strict upper slices.
- `Set.IsWF.strictSucc`, `Set.IsWF.strictSucc_def`, `Set.IsWF.strictSucc_mem`, `Set.IsWF.lt_strictSucc`, `Set.IsWF.strictSucc_le_of_lt`, `Set.IsWF.lt_strictSucc_iff_le`, `Set.IsWF.le_strictSucc_iff`, `Set.IsWF.strictSucc_eq_iff`, `Set.IsWF.disjoint_Ioo_strictSucc`, `Set.IsWF.disjoint_Ioo_strictSucc_of_ne`, `Set.subsingleton_maximalSlice`: least strict upper successor and pairwise disjoint open-gap decomposition.
- `Set.IsWF.countable`, `Set.IsWF.countable_of_separableSpace`: countability of well-ordered subsets in second-countable and separable dense order topologies.
- `Set.IsWF.isNowhereDense`, `Set.WellFoundedOn.isNowhereDense_gt`: nowhere density of well-ordered and co-well-founded subsets in nontrivial densely ordered order topologies.
- `Set.IsWF.measure_zero`, `Set.IsWF.measure_zero_of_absolutelyContinuous`, `Set.IsWF.measure_zero_of_separableSpace`, `Set.IsWF.measure_zero_of_absolutelyContinuous_of_separableSpace`: vanishing of atomless and absolutely continuous measures on well-ordered subsets.
- `OrderTopology.unitUniv_isWF_and_not_isNowhereDense`, `OrderTopology.intNonneg_isWF_and_not_isNowhereDense`, `OrderTopology.negReciprocalSet`, `OrderTopology.negReciprocalSet_def`, `OrderTopology.mem_negReciprocalSet`, `OrderTopology.mem_negReciprocalSet_iff`, `OrderTopology.negReciprocal_mem_negReciprocalSet`, `OrderTopology.negReciprocalSet_infinite`, `OrderTopology.negReciprocalSet_isWF`, `OrderTopology.negReciprocalSet_countable`, `OrderTopology.negReciprocalSet_isNowhereDense`, `OrderTopology.zero_mem_closure_diff_negReciprocalSet`, `OrderTopology.posReciprocalSet`, `OrderTopology.posReciprocalSet_def`, `OrderTopology.mem_posReciprocalSet`, `OrderTopology.mem_posReciprocalSet_iff`, `OrderTopology.posReciprocal_mem_posReciprocalSet`, `OrderTopology.posReciprocalSet_countable`, `OrderTopology.posReciprocalSet_isNowhereDense`, `OrderTopology.not_isWF_posReciprocalSet`, `OrderTopology.posReciprocalSet_countable_isNowhereDense_not_isWF`: hypothesis-sharpness examples and counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves pairwise disjointness of successor gap intervals, countability of well-ordered subsets in second-countable and separable dense LOTS, nowhere density in nontrivial densely ordered LOTS, and measure zero under atomless Borel measures. (6 declarations; Engelking 1989; Jech 2003; Bogachev 2007)

**Sources**: Engelking 1989, *General Topology*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


