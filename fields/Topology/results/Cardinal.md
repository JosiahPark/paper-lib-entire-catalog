# Cardinal

Area `PaperLib.Topology.Cardinal` of DeepMind's PaperLib: 31 modules, 1,265 public theorems, 173 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymmetricSplitInterval` | 74 | The Asymmetric Split Unit Interval and Its Topological Invariants |
| `BaloghMooreMrowka` | 10 | Balogh's $\omega_1$-Sequence Theorem and the Moore–Mrówka Problem under $\mathrm{PFA}$ |
| `CechPospisil` | 32 | The Čech–Pospíšil Theorem and Cardinality of Compact Topological Groups |
| `ClosedFilter` | 70 | Closed Filters, $\omega_1$-Relation Sequences, and Countable-Tightness Subspaces |
| `CompactSneider` | 21 | Diagonal Degree and Šneider's Compactness Theorems |
| `CompactSpread` | 20 | Scattered Compacta, Exponential Spread Bounds, Šapirovskiĭ, and Strong $S$-Spaces |
| `CompactWeight` | 66 | Engelking Weight, Compact Weight, $k$-Covering Maps, and Tightness of $C(C, K)$ |
| `ConvergentFreeSeq` | 21 | Convergent Free $\omega_1$-Sequences and Balogh's $\mathrm{PFA}$ Sequentiality Corollaries |
| `Defs` | 39 | Countable Tightness, Topological Networks, and the Suslin Property |
| `EfimovSupport` | 5 | Shanin's $\Delta$-System Lemma and Efimov's Coordinate Support Theorem |
| `Extent` | 62 | Topological Extent and the Alexandrov Duplicate |
| `ForcedCover` | 11 | Boolean-Valued Cover Mixing, Compact Interval Separation, and Regressive Fibers on $\omega_1$ |
| `ForcedGroundTopology` | 47 | Boolean-Valued Ground-Base Compactness and Forced Ground Embeddings of $\omega_1$ |
| `Homogeneous` | 13 | Cardinality Homogeneous Topological Spaces |
| `IrreducibleMap` | 38 | Small Images, Irreducible Maps, and Preservation of Cardinal Invariants |
| `LocalPiBase/Chains` | 5 | Kania's Chain-Refinement Theorem, Pointwise Regularity, and Countable Obstruction |
| `LocalPiBase/CrowdedFilterSpace` | 38 | Crowded Rational-Replacement Filter Spaces |
| `LocalPiBase/Defs` | 91 | Local $\pi$-Bases, Local $\pi$-Characters, Crowded Spaces, and Carlson's Inequality |
| `LocalPiBase/FilterSpace` | 63 | One-Point Filter Spaces, Trace Preservation, Extensions, and Sum Lemmas |
| `ModelDowCompactum` | 37 | Relativized Internal Topologies and Dow Compacta in Transitive $\mathrm{ZFC}$ Models |
| `OmegaOneFree` | 50 | $\omega_1$-Free Spaces, Initial $\omega_1$-Compactness, and Sequential Cardinality Bounds |
| `Pondiczery` | 9 | The Hewitt–Marczewski–Pondiczery Theorem |
| `ProductSuslin` | 18 | The Suslin Property of Arbitrary Cartesian Products |
| `ProductWeightCellularity` | 78 | Cardinal Invariants of Products and One-Point Compactifications |
| `SeparatedSeq` | 38 | Hereditary Cardinal Invariants, Separated Sequences, and Erdős–Rado |
| `SetPiCharacter` | 30 | Subset $\pi$-Bases and Subset $\pi$-Character |
| `SplitInterval` | 50 | S-Spaces, Strong S-Spaces, and Alexandroff's Double-Arrow Split Interval |
| `Spread` | 55 | Topological Spread, Topological Independence, and Separated Sequences |
| `Tightness` | 82 | Topological Cardinal Characteristics, Tightness, and Lindelöf Invariants |
| `TychonoffEmbedding` | 21 | Sharp Cellularity Formulas, Product Weight Bounds, and Tychonoff Cube Embeddings |
| `WeakLindelof` | 71 | Weak Lindelöf Degree, Density Tightness, Cardinal Bridges, and Sorgenfrey Covers |

### The Asymmetric Split Unit Interval and Its Topological Invariants

`PaperLib.Topology.Cardinal.AsymmetricSplitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/AsymmetricSplitInterval.lean) · 74 public theorems · 7 definitions · 712 lines

Flags: 1 formalization caveat

This module constructs the *asymmetric split unit interval* (or asymmetric arrow space) $\widehat{I} = \{t- : t \in (0, 1]\} \cup \{t+ : t \in [0, 1]\}$ (`TopologicalSpace.SplitUnitInterval`), obtained by doubling each $t \in (0, 1]$ into a left point $t-$ and a right point $t+$ while retaining only $0+$ at $0$. We equip $\widehat{I}$ with its lexicographic complete linear order ($\bot = 0+$, $\top = 1+$) and order topology, identify $\widehat{I}$ order-isomorphically and homeomorphically with $(\bot, \top] \subseteq S$ in `TopologicalSpace.SplitInterval`, establish clopen interval bases and endpoint limits, prove zero-dimensionality, separability, first-countability, density of right points, discontinuity of $t \mapsto t+$, and non-metrizability, and define the natural left-limit extension `TopologicalSpace.SplitUnitInterval.extend` of functions $[0, 1] \to E$ to $\widehat{I}$.

**Main declarations**

- `TopologicalSpace.SplitUnitInterval`, `SplitUnitInterval.rightPt`, `SplitUnitInterval.leftPt`, `SplitUnitInterval.toLexPair`: carrier, point embeddings, and lexicographic coordinate map.
- `SplitUnitInterval.instLinearOrder`, `SplitUnitInterval.instBoundedOrder`, `SplitUnitInterval.exists_isLUB`, `SplitUnitInterval.instCompleteLinearOrder`, `SplitUnitInterval.instTopologicalSpace`, `SplitUnitInterval.instOrderTopology`: complete linear order and order topology on $\widehat{I}$.
- `SplitUnitInterval.orderIsoIoiBot`, `SplitUnitInterval.homeomorphIoiBot`: canonical order isomorphism and homeomorphism $\widehat{I} \simeq (\bot, \top]$ into `TopologicalSpace.SplitInterval`.
- `SplitUnitInterval.hasBasis_nhds_leftPt`, `SplitUnitInterval.hasBasis_nhds_rightPt_of_lt_one`, `SplitUnitInterval.tendsto_rightPt_nhdsGT`, `SplitUnitInterval.tendsto_rightPt_nhdsLT`, `SplitUnitInterval.tendsto_leftPt_nhds_rightPt_zero`, `SplitUnitInterval.nhds_rightPt_one`: clopen interval bases and endpoint convergence.
- `SplitUnitInterval.instZeroDimensionalSpace`, `SplitUnitInterval.instSeparableSpace`, `SplitUnitInterval.instFirstCountableTopology`, `SplitUnitInterval.denseRange_rightPt`, `SplitUnitInterval.not_continuous_rightPt`, `SplitUnitInterval.induced_rightPt_ne`, `TopologicalSpace.not_secondCountableTopology_splitUnitInterval`, `TopologicalSpace.not_pseudoMetrizableSpace_splitUnitInterval`, `TopologicalSpace.not_metrizableSpace_splitUnitInterval`, `SplitUnitInterval.extend`, `SplitUnitInterval.range_extend_eq`: topological invariants and natural left-limit extension.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Roitman 1984](https://doi.org/10.1016/b978-0-444-86580-9.50010-0), *Basic S and L*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Balogh's $\omega_1$-Sequence Theorem and the Moore–Mrówka Problem under $\mathrm{PFA}$

`PaperLib.Topology.Cardinal.BaloghMooreMrowka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/BaloghMooreMrowka.lean) · 10 public theorems · 6 definitions · 1,279 lines

Flags: 8 results depend on megatheorems

This module derives Zoltán Balogh's increasing $\omega_1$-sequence theorem under the Proper Forcing Axiom (`Forcing.ProperForcingAxiom`) as a `@[megatheorem_corollary]` (`TopologicalSpace.balogh_exists_increasingOmegaOneSeq_of_pfa`) from the unified Dow–Balogh proper two-step cover-escaping $\omega_1$-injection pillar (`PaperLib.Topology.Cardinal.dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping`) together with Fodor's pressing-down lemma on $\omega_1$ (`PaperLib.Topology.Cardinal.exists_unbounded_fiber_of_regressive_omegaOne`), and proves Balogh's positive resolution of the Moore–Mrówka problem (`TopologicalSpace.balogh_sequentialSpace_of_isCountablyTight_of_pfa`: every compact Hausdorff space of countable tightness is sequential under $\mathrm{PFA}$) as a `@[megatheorem_corollary]`.

**Main declarations**

- `TopologicalSpace.balogh_exists_increasingOmegaOneSeq_of_pfa`: Balogh's increasing $\omega_1$-sequence theorem under `Forcing.ProperForcingAxiom`, derived as a `@[megatheorem_corollary]` from `PaperLib.Topology.Cardinal.dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping`.
- `TopologicalSpace.balogh_exists_increasingOmegaOneSeq_of_isClosedFilterBase`, `TopologicalSpace.isClosed_of_isCountablyCompact_of_isCountablyTight_of_pfa`, `TopologicalSpace.exists_isCountablyGenerated_nhds_of_isCountablyTight_of_pfa`, `TopologicalSpace.seqCompactSpace_of_isCountablyTight_of_pfa`, `TopologicalSpace.balogh_sequentialSpace_of_isCountablyTight_of_pfa`, `TopologicalSpace.isCountablyTight_iff_sequentialSpace_of_pfa`: `@[megatheorem_corollary]` consequences under `Forcing.ProperForcingAxiom`.
- `TopologicalSpace.isCountablyTight_and_sequentialSpace_of_firstCountableTopology`, `TopologicalSpace.exists_t2_isCountablyTight_not_compactSpace_not_sequentialSpace`, `TopologicalSpace.exists_t1_freeClosedFilter_not_countablyCompact_no_omegaOneSeq`: unmarked base case and hypothesis-sharpness counterexamples under standard Lean axioms.

**Sources**: Engelking 1989, *General Topology*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6), *On Compact Hausdorff Spaces of Countable Tightness*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*; [Vaughan 1984](https://doi.org/10.1016/b978-0-444-86580-9.50015-x), *Countably Compact and Sequentially Compact Spaces*


### The Čech–Pospíšil Theorem and Cardinality of Compact Topological Groups

`PaperLib.Topology.Cardinal.CechPospisil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/CechPospisil.lean) · 32 public theorems · 3 definitions · 949 lines

This module establishes the **Čech–Pospíšil theorem** (1938) on the cardinality of compact Hausdorff spaces of large local character ($2^\kappa \le \#K$ whenever $\kappa \ge \aleph_0$ and $\kappa \le \chi(x, K)$ for all $x \in K$), together with homeomorphism and topological-homogeneity invariance of character, compact Hausdorff character–pseudocharacter equality $\chi(x, K) \le \max(\aleph_0, \psi(x, K))$, **Comfort's weight and cardinality theorems** for compact topological groups ($w(G) \le \max(\aleph_0, \chi(1, G))$, and for infinite compact Hausdorff groups $\aleph_0 \le \chi(1, G) = \chi(G) = w(G)$, $\#G = 2^{w(G)}$, $\aleph_0 < \mathrm{cf}(\mathrm{ord}(\#G))$, and $\#G \neq \aleph_\omega$, in both multiplicative and `@[to_additive]` additive forms), and domain-authentic positive and sharpness witnesses on `Circle`, $\mathbb{N} \to \mathrm{ZMod}\,2$, $\bigoplus_{\alpha < \mathrm{ord}(\aleph_\omega)} \mathrm{ZMod}\,2$, and `OnePoint ℕ`.

**Main declarations**

- `Homeomorph.pointCharacter_eq`, `Homeomorph.spaceCharacter_eq`, `TopologicalSpace.pointCharacter_eq_of_isTopologicallyHomogeneous`, `TopologicalSpace.spaceCharacter_eq_pointCharacter_of_isTopologicallyHomogeneous`, `TopologicalSpace.aleph0_le_pointCharacter_of_t1_not_isOpen_singleton`, `TopologicalSpace.not_isOpen_singleton_of_compact_homogeneous_infinite`, `TopologicalSpace.aleph0_le_pointCharacter_of_compact_homogeneous_infinite`: homeomorphism invariance, homogeneity constancy, and non-isolated lower bounds for local character.
- `TopologicalSpace.pointCharacter_le_max_aleph0_of_biInter_eq_singleton`, `TopologicalSpace.pointCharacter_le_max_aleph0_pointPseudocharacter`, `TopologicalSpace.pointCharacter_eq_pointPseudocharacter_of_not_isOpen_singleton`: compact Hausdorff character–pseudocharacter bounds and equality at non-isolated points.
- `TopologicalSpace.cech_pospisil_cardinalMk_ge`, `TopologicalSpace.continuum_le_cardinalMk_of_compact_not_isOpen_singleton`, `TopologicalSpace.two_power_spaceCharacter_le_cardinalMk_of_compact_homogeneous`: the Čech–Pospíšil theorem and its crowded and homogeneous specializations.
- `TopologicalSpace.topologicalWeight_le_max_aleph0_pointCharacter_one_of_compact_group`, `TopologicalSpace.topologicalWeight_eq_pointCharacter_one_of_compact_group`, `TopologicalSpace.topologicalWeight_eq_spaceCharacter_of_compact_group`, `TopologicalSpace.aleph0_le_topologicalWeight_of_compact_group`, `TopologicalSpace.cardinalMk_eq_two_power_topologicalWeight_of_compact_group`, `TopologicalSpace.exists_cardinalMk_eq_two_power_of_compact_group`, `TopologicalSpace.aleph0_lt_cof_cardinalMk_of_compact_group`, `TopologicalSpace.cardinalMk_ne_aleph_omega_of_compact_group`, `TopologicalSpace.not_bijective_compact_group_of_cardinalMk_eq_aleph_omega` (plus `@[to_additive]` counterparts): Comfort's weight, character, exponential cardinality, cofinality, and $\aleph_\omega$-exclusion theorems for compact topological groups.
- `TopologicalSpace.topologicalWeight_circle`, `TopologicalSpace.cardinalMk_circle`, `TopologicalSpace.topologicalWeight_fun_nat_zmod_two`, `TopologicalSpace.cardinalMk_fun_nat_zmod_two`, `TopologicalSpace.cardinalMk_finsupp_aleph_omega_zmod_two`, `TopologicalSpace.not_exists_compact_t2_addGroup_finsupp_aleph_omega_zmod_two`, `TopologicalSpace.spaceCharacter_onePoint_nat_eq_aleph0`, `TopologicalSpace.cardinalMk_onePoint_nat_lt_continuum`: `Circle`, Cantor-group, $\aleph_\omega$-group, and `OnePoint ℕ` sharpness witnesses.

**Sources**: Engelking 1989, *General Topology*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Čech & Pospíšil 1938](https://zbmath.org/?q=an:0019.08903), *I. Sur les espaces compacts. II. Sur les caractères des points dans les espaces L*; [Comfort 1984](https://doi.org/10.1016/b978-0-444-86580-9.50027-6), *Topological Groups*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Closed Filters, $\omega_1$-Relation Sequences, and Countable-Tightness Subspaces

`PaperLib.Topology.Cardinal.ClosedFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ClosedFilter.lean) · 70 public theorems · 16 definitions · 986 lines

This module develops closed filters and free closed filters (`TopologicalSpace.IsClosedFilter`, `TopologicalSpace.IsFreeClosedFilter`), closed-filter bases and generated closed filters (`TopologicalSpace.IsClosedFilterBase`, `TopologicalSpace.closedFilterOfBase`), $\mathcal{F}$-small sets and $\mathcal{F}$-small-valued binary relations (`TopologicalSpace.IsFilterSmall`, `TopologicalSpace.relSlice`, `TopologicalSpace.IsFilterSmallValued`), and injective increasing $\omega_1$-sequences (`TopologicalSpace.IsIncreasingOmegaOneSeq`). It also establishes initial segment countability and countable boundedness in $\omega_1$, the closed-set characterization of `TopologicalSpace.IsCountablyTight`, countable compactness of countably closed subspaces of compact spaces, the order-topological witness `TopologicalSpace.OrdinalOmegaOne` on $\omega_1$, and sharpness counterexamples on countable spaces and free-ultrafilter extensions of $\mathbb{N}$.

**Main declarations**

- `TopologicalSpace.IsClosedFilter`, `TopologicalSpace.IsFreeClosedFilter`, `TopologicalSpace.IsClosedFilterBase`, `TopologicalSpace.closedFilterOfBase`, `TopologicalSpace.not_isFreeClosedFilter_of_compactSpace`: closed filters, closed-filter bases, and the finite-intersection obstruction to free closed filters on compact spaces.
- `TopologicalSpace.IsFilterSmall`, `TopologicalSpace.relSlice`, `TopologicalSpace.IsFilterSmallValued`, `TopologicalSpace.IsIncreasingOmegaOneSeq`: $\mathcal{F}$-small sets, vertical relation slices, and increasing $\omega_1$-sequences.
- `TopologicalSpace.succ_lt_omega_one`, `TopologicalSpace.countable_Iio_omega_one`, `TopologicalSpace.countable_Iic_omega_one`, `TopologicalSpace.exists_lt_omega_one_of_countable`, `TopologicalSpace.exists_upperBound_omega_one_of_countable`, `TopologicalSpace.isCountablyTight_iff_forall_isClosed_of_countable_closure_subset`, `TopologicalSpace.isCountablyCompact_of_countable_closure_subset`, `TopologicalSpace.countablyCompactSpace_subtype_of_countable_closure_subset`, `TopologicalSpace.isCountablyTight_of_countable`, `TopologicalSpace.isCountablyTight_of_sequentialSpace`, `TopologicalSpace.isCountablyTightFor_of_sequentialSpace`: cofinality of $\omega_1$, countable-tightness characterizations, and countably compact subspaces of compact spaces.
- `TopologicalSpace.OrdinalOmegaOne`, `TopologicalSpace.ordinalOmegaOneTailFilter`, `TopologicalSpace.isFreeClosedFilter_ordinalOmegaOneTailFilter`, `TopologicalSpace.isIncreasingOmegaOneSeq_ordinalOmegaOne`, `TopologicalSpace.not_exists_isIncreasingOmegaOneSeq_of_countable`, `TopologicalSpace.not_exists_isIncreasingOmegaOneSeq_univ`, `TopologicalSpace.ultrafilterOptionTopology`, `TopologicalSpace.t2Space_ultrafilterOptionTopology`, `TopologicalSpace.isCountablyTight_ultrafilterOptionTopology`, `TopologicalSpace.not_compactSpace_ultrafilterOptionTopology`, `TopologicalSpace.not_sequentialSpace_ultrafilterOptionTopology`: under standard Lean axioms $\omega_1$ model and hypothesis-sharpness counterexamples.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6), *On Compact Hausdorff Spaces of Countable Tightness*; [Vaughan 1984](https://doi.org/10.1016/b978-0-444-86580-9.50015-x), *Countably Compact and Sequentially Compact Spaces*


### Diagonal Degree and Šneider's Compactness Theorems

`PaperLib.Topology.Cardinal.CompactSneider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/CompactSneider.lean) · 21 public theorems · 1 definitions · 500 lines

Flags: 1 formalization caveat

This module introduces the *diagonal degree* (diagonal number) $\Delta(X)$ (`TopologicalSpace.diagonalDegree`) via the family `TopologicalSpace.openDiagonalNhds X` of open neighborhoods of the diagonal $\Delta_X \subseteq X \times X$ from `PaperLib.Topology.Metrizable.Submetrizable`, together with explicit `BddBelow` and `Nonempty` guards on the defining cardinal set, minimal-family attainment, the characterization $\Delta(X) \le \aleph_0 \leftrightarrow$ `TopologicalSpace.HasGDeltaDiagonal X` for $T_1$ spaces, and the nontrivial bound $\Delta(\mathbb{R}) \le \aleph_0$.

**Main declarations**

- `TopologicalSpace.diagonalDegree`, `TopologicalSpace.diagonalDegree_def`, `TopologicalSpace.bddBelow_diagonalDegree_set`, `TopologicalSpace.nonempty_diagonalDegree_set`, `TopologicalSpace.diagonalDegree_le_of_sInter_eq_biInter`, `TopologicalSpace.diagonalDegree_le_of_sInter_eq_diagonal`, `TopologicalSpace.exists_diagonal_family_card_eq`: the diagonal degree $\Delta(X)$ and its defining-set guards and attainment.
- `TopologicalSpace.hasGDeltaDiagonal_iff_diagonalDegree_le_aleph0`, `TopologicalSpace.diagonalDegree_real_le_aleph0`: cardinal characterization of $G_\delta$-diagonals in $T_1$ spaces against `TopologicalSpace.HasGDeltaDiagonal` and its witness on $\mathbb{R}$.
- `TopologicalSpace.topologicalWeight_le_max_aleph0_networkWeight`, `TopologicalSpace.topologicalWeight_eq_networkWeight`, `TopologicalSpace.topologicalWeight_le_mk`: compact Hausdorff weight-network bounds.
- `TopologicalSpace.topologicalWeight_le_max_aleph0_diagonalDegree`, `TopologicalSpace.diagonalDegree_le_max_aleph0_topologicalWeight`, `TopologicalSpace.aleph0_le_diagonalDegree`, `TopologicalSpace.diagonalDegree_eq_topologicalWeight`, `TopologicalSpace.secondCountableTopology_of_hasGDeltaDiagonal`, `TopologicalSpace.metrizableSpace_of_hasGDeltaDiagonal`: Šneider's diagonal-weight equality and metrization theorem.
- `TopologicalSpace.topologicalWeight_prod_self_eq`, `TopologicalSpace.diagonalDegree_le_hereditaryLindelofDegree_prod_self`, `TopologicalSpace.hereditaryLindelofDegree_prod_self_eq_topologicalWeight`, `TopologicalSpace.aleph0_lt_hereditaryLindelofDegree_prod_self_of_not_metrizable`: square weight, hereditary Lindelöf degree of $K \times K$, and the uncountable $hl(K \times K)$ criterion for nonmetrizable compacta.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Scattered Compacta, Exponential Spread Bounds, Šapirovskiĭ, and Strong $S$-Spaces

`PaperLib.Topology.Cardinal.CompactSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/CompactSpread.lean) · 20 public theorems · 2 definitions · 1,123 lines

This module develops cardinal-invariant inequalities on scattered spaces, $T_2$/$T_3$ spaces, and compact Hausdorff spaces $K$:

1. **Monk's scattered compact Hausdorff equalities**: every scattered $T_1$ space $X$ satisfies $\#X \le hl(X)$, and every scattered compact Hausdorff space $K$ satisfies $hl(K) = w(K) = \#K$.
2. **Hajnal–Juhász–Hodel exponential spread and cardinality bounds**: for every $T_3$ space $X$, $hd(X) \le 2^{s(X)}$ and $hl(X) \le 2^{s(X)}$ (via `Cardinal.erdos_rado_pair_two`); for every $T_2$ space $X$, $\#X \le 2^{hl(X)}$; and for every compact Hausdorff space $K$, $t(K) \le s(K)$ and $w(K) \le 2^{s(K)}$ (Hodel's theorem).
3. **Šapirovskiĭ's compact density and hereditary-density theorems**: every open family in a space with $s(X) \le \kappa$ reduces to a $\le \kappa$ subfamily plus the closure of a $\le \kappa$ subset, yielding $d(K) \le s(K)^+$ and $hd(K) \le s(K)^+$ for every compact Hausdorff space $K$.
4. **Juhász–Szentmiklóssy square-spread bounds**: for every compact Hausdorff space $K$, $d(K) \le s(K \times K)$, $hd(K) \le s(K \times K)$, $hd(\mathrm{Fin}\,n \to K) \le s(\mathrm{Fin}\,(2 n) \to K)$, and $hd(\mathbb{N} \to K) \le \sup_{n \in \mathbb{N}} s(\mathrm{Fin}\,n \to K)$.
5. **Strong $S$-space characterizations**: $X$ is a strong $S$-space if and only if $X$ is $T_3$, $hd(\mathbb{N} \to X) \le \aleph_0$, and $\aleph_0 < hl(X)$; and if $K$ is a nonmetrizable compact Hausdorff space with $s(\mathrm{Fin}\,n \to K) \le \aleph_0$ for all $n \in \mathbb{N}$, then $K \times K$ is a strong $S$-space.

**Main declarations**

- `TopologicalSpace.card_le_hereditaryLindelofDegree_of_isScatteredSpace`, `TopologicalSpace.hereditaryLindelofDegree_eq_mk_of_isScatteredSpace`, `TopologicalSpace.topologicalWeight_eq_mk_of_isScatteredSpace`, `TopologicalSpace.hereditaryLindelofDegree_eq_topologicalWeight_of_isScatteredSpace`: Monk's cardinal equalities on scattered $T_1$ spaces and scattered compact Hausdorff spaces.
- `TopologicalSpace.hereditaryDensity_le_two_pow_topologicalSpread`, `TopologicalSpace.hereditaryLindelofDegree_le_two_pow_topologicalSpread`, `TopologicalSpace.card_le_two_pow_hereditaryLindelofDegree`, `TopologicalSpace.topologicalTightness_le_topologicalSpread`, `TopologicalSpace.topologicalTightness_le_max_aleph0_topologicalSpread`, `TopologicalSpace.topologicalWeight_le_two_pow_topologicalSpread`: Hajnal–Juhász–Hodel exponential spread, cardinality, tightness, and weight bounds.
- `TopologicalSpace.exists_sUnion_subset_closure_of_topologicalSpread_le`, `TopologicalSpace.topologicalDensity_le_succ_topologicalSpread`, `TopologicalSpace.hereditaryDensity_le_succ_topologicalSpread`: Šapirovskiĭ's open-family reduction and compact density and hereditary-density bounds $d(K) \le hd(K) \le s(K)^+$.
- `TopologicalSpace.topologicalDensity_le_topologicalSpread_prod`, `TopologicalSpace.hereditaryDensity_le_topologicalSpread_prod`, `TopologicalSpace.hereditaryDensity_fin_pi_le_topologicalSpread_double`, `TopologicalSpace.hereditaryDensity_fun_nat_le_iSup_topologicalSpread_fin`, `TopologicalSpace.hereditaryDensity_fun_nat_le_max_aleph0_iSup_topologicalSpread_fin`: Juhász–Szentmiklóssy square-spread and finite/countable-power hereditary density bounds.
- `TopologicalSpace.isStrongSSpace_iff_hereditaryDensity_fun_nat`, `TopologicalSpace.isStrongSSpace_prod_self_of_not_metrizable`: countable-power characterization of strong $S$-spaces and the compact-square strong $S$-space criterion.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; [Hajnal & Juhász 1967](https://doi.org/10.1016/s1385-7258(67)50048-3), *Discrete Subspaces of Topological Spaces*; [Hajnal & Juhász 1969](https://doi.org/10.1016/1385-7258(69)90022-5), *Discrete subspaces of topological spaces, II*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Roitman 1984](https://doi.org/10.1016/b978-0-444-86580-9.50010-0), *Basic S and L*


### Engelking Weight, Compact Weight, $k$-Covering Maps, and Tightness of $C(C, K)$

`PaperLib.Topology.Cardinal.CompactWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/CompactWeight.lean) · 66 public theorems · 3 definitions · 1,206 lines

This module develops the *Engelking weight* $w_{\aleph_0}(X) = \max(\aleph_0, w(X))$ (`TopologicalSpace.engelkingWeight`), the *compact weight* $kw(X) = \sup_{K \in \mathcal{K}(X)} w_{\aleph_0}(K)$ (`TopologicalSpace.compactWeight`), uniformity bases on compact Hausdorff spaces bounded by the Engelking weight (Engelking 8.3.13), character and tightness bounds on $C(C, K)$ for compact $C$ and compact Hausdorff $K$ (Engelking 8.2.7), $k$-covering maps (`Topology.IsKCoveringMap`) and weight/compact-weight monotonicity under continuous surjections and continuous $k$-covering maps (Engelking 3.3.7), and coproduct and product bounds for compact weight (including Engelking 2.3.13) alongside concrete witnesses on $\mathbb{R}$, discrete $\mathbb{R}$, and $\{0, 1\}^{\omega_1}$.

**Main declarations**

- `TopologicalSpace.engelkingWeight`, `TopologicalSpace.engelkingWeight_def`, `TopologicalSpace.aleph0_le_engelkingWeight`, `TopologicalSpace.topologicalWeight_le_engelkingWeight`, `TopologicalSpace.engelkingWeight_eq_topologicalWeight`, `TopologicalSpace.engelkingWeight_eq_aleph0_of_secondCountableTopology`, `TopologicalSpace.engelkingWeight_eq_aleph0_of_finite`, `TopologicalSpace.lift_engelkingWeight_le_of_isEmbedding`, `TopologicalSpace.engelkingWeight_le_of_isEmbedding`, `Homeomorph.lift_engelkingWeight_eq`, `Homeomorph.engelkingWeight_eq`: the Engelking weight $\max(\aleph_0, w(X))$ and its embedding and homeomorphism properties.
- `TopologicalSpace.compactWeight`, `TopologicalSpace.bddAbove_range_engelkingWeight_compacts`, `TopologicalSpace.compactWeight_def`, `TopologicalSpace.aleph0_le_compactWeight`, `TopologicalSpace.compactWeight_le_engelkingWeight`, `TopologicalSpace.engelkingWeight_le_compactWeight_of_isCompact`, `TopologicalSpace.compactWeight_le_iff`, `TopologicalSpace.lift_compactWeight_le_of_isEmbedding`, `TopologicalSpace.compactWeight_le_of_isEmbedding`, `Homeomorph.lift_compactWeight_eq`, `Homeomorph.compactWeight_eq`, `TopologicalSpace.compactWeight_eq_aleph0_of_secondCountableTopology`, `TopologicalSpace.compactWeight_le_aleph0_of_forall_isCompact_secondCountable`, `TopologicalSpace.compactWeight_eq_engelkingWeight_of_compactSpace`: the compact weight $kw(X)$ and its basic characterizations.
- `UniformSpace.exists_basis_uniformity_card_le_engelkingWeight`, `UniformSpace.spaceCharacter_le_of_hasBasis_uniformity`, `ContinuousMap.spaceCharacter_le_engelkingWeight_of_compactSpace`, `ContinuousMap.spaceCharacter_le_engelkingWeight_of_compactSpace'`, `ContinuousMap.topologicalTightness_le_engelkingWeight_of_compactSpace`, `ContinuousMap.topologicalTightness_le_engelkingWeight_of_compactSpace'`, `ContinuousMap.isCountablyTight_of_compactSpace_of_secondCountableTopology`: uniformity bases of compact Hausdorff spaces and character/tightness bounds on $C(C, K)$.
- `Topology.IsKCoveringMap`, `Topology.isKCoveringMap_def`, `Topology.isKCoveringMap_iff`, `Topology.IsKCoveringMap.surjective`, `Topology.IsKCoveringMap.id`, `Topology.IsKCoveringMap.comp`, `Topology.IsKCoveringMap.of_isCompactCoveringMap`, `Topology.IsKCoveringMap.isCompactCoveringMap`, `Topology.IsKCoveringMap.iff_isCompactCoveringMap`, `Homeomorph.isKCoveringMap`, `TopologicalSpace.engelkingWeight_le_of_continuous_surjective_of_compactSpace`, `TopologicalSpace.engelkingWeight_le_of_continuous_surjective_of_compactSpace'`, `TopologicalSpace.compactWeight_le_of_isKCoveringMap`, `TopologicalSpace.compactWeight_le_of_isKCoveringMap'`: $k$-covering maps and image-weight bounds for compacta and $k$-covering maps.
- `TopologicalSpace.compactWeight_sigma`, `TopologicalSpace.compactWeight_sigma'`, `TopologicalSpace.topologicalWeight_pi_le`, `TopologicalSpace.topologicalWeight_pi_le'`, `TopologicalSpace.le_compactWeight_pi`, `TopologicalSpace.le_compactWeight_pi'`, `TopologicalSpace.compactWeight_pi_le`, `TopologicalSpace.compactWeight_pi_le'`, `TopologicalSpace.compactWeight_prod_le`, `TopologicalSpace.compactWeight_prod_le'`, `TopologicalSpace.le_compactWeight_prod_left`, `TopologicalSpace.le_compactWeight_prod_left'`, `TopologicalSpace.le_compactWeight_prod_right`, `TopologicalSpace.le_compactWeight_prod_right'`, `TopologicalSpace.compactWeight_prod_eq`, `TopologicalSpace.compactWeight_prod_eq'`, `TopologicalSpace.lift_mk_le_engelkingWeight_pi`, `TopologicalSpace.lift_mk_le_compactWeight_pi`: coproduct and product bounds for weight and compact weight.
- `TopologicalSpace.compactWeight_real`, `TopologicalSpace.compactWeight_pi_bool_omega1`, `TopologicalSpace.aleph0_lt_compactWeight_pi_bool_omega1`, `Topology.not_isKCoveringMap_discreteToReal`, `TopologicalSpace.compactWeight_discrete_real_lt_engelkingWeight`: concrete witnesses and sharpness counterexamples.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Convergent Free $\omega_1$-Sequences and Balogh's $\mathrm{PFA}$ Sequentiality Corollaries

`PaperLib.Topology.Cardinal.ConvergentFreeSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ConvergentFreeSeq.lean) · 21 public theorems · 3 definitions · 1,424 lines

Flags: 3 results depend on megatheorems

This module provides the local $\pi$-character predicate, a complete proof under standard Lean axioms of Juhász–Szentmiklóssy's convergent free sequence theorem (and its $\omega_1$-free countable-tightness corollary), base cases, and hypothesis-sharpness counterexamples, together with the `@[megatheorem_corollary]` consequences obtained by combining this theorem with Balogh's $\mathrm{PFA}$ sequentiality theorem (proved in `PaperLib.Topology.Cardinal.BaloghMooreMrowka`):

1. **Standard Lean axioms base cases, countable-$\pi$-character partial result, and sharpness**:
- Local $\pi$-character (`TopologicalSpace.HasCountablePiCharacterAt`): existence of a countable family of nonempty open subsets refining every open neighborhood of a point.
- Standard Lean axioms countable-$\pi$-character limit-set theorem (`TopologicalSpace.exists_convergent_isFreeSequence_of_hasCountablePiCharacterAt_limitSet`): if a free $\omega_1$-sequence $y$ in a compact Hausdorff space $X$ has a point $q$ in its limit set $L = \bigcap_\alpha \overline{y([\alpha, \omega_1))}$ with countable $\pi$-character in $L$, then $X$ admits a free $\omega_1$-sequence converging to $q$.
- Standard Lean axioms base case for Juhász–Szentmiklóssy: `OnePoint (Ordinal.omega 1 : Ordinal.{u}).ToType` has uncountable tightness and admits a convergent free $\omega_1$-sequence (`α ↦ (Ordinal.omegaOneSucc α : OnePoint ω₁)` tending to `OnePoint.infty`).
- Standard Lean axioms non-compact sharpness counterexample for Juhász–Szentmiklóssy: `TopologicalSpace.omegaTwoOnePointTopology` on `Option (Ordinal.omega 2 : Ordinal.{u}).ToType` (isolated points on $\omega_2$ and open neighborhoods of `none` with complement of size at most $\aleph_1$) is Hausdorff and regular, fails countable tightness, and is $\omega_1$-free (hence contains no convergent free $\omega_1$-sequence).
- Standard Lean axioms base case for Balogh: every first-countable space (and concretely `[0, 1] ⊆ ℝ`) is sequential under standard Lean axioms.
- Standard Lean axioms sharpness counterexample for Balogh: `OnePoint (Ordinal.omega 1 : Ordinal.{u}).ToType` is compact Hausdorff, fails countable tightness, and is not sequential.
2. **Juhász–Szentmiklóssy convergent free sequence theorem (proved under standard Lean axioms)**:
- `TopologicalSpace.juhaszSzentmiklossy_exists_convergent_isFreeSequence`: every compact Hausdorff space of uncountable tightness admits a convergent free $\omega_1$-sequence (Juhász–Szentmiklóssy, 1992), proved via Arhangel'skiĭ's free-sequence extraction, the countable-$\pi$-character limit-set theorem, Šapirovskiĭ's continuous map onto $\{0, 1\}^{\omega_1}$ from a closed subset without points of countable $\pi$-character, and an irreducible lift using Hewitt–Marczewski–Pondiczery separability of $\{0, 1\}^{\omega_1}$.
- `TopologicalSpace.isCountablyTight_of_isOmegaOneFree`: every compact Hausdorff $\omega_1$-free space has countable tightness.
3. **Standard `@[megatheorem_corollary]` consequences** (combining the Juhász–Szentmiklóssy theorem with `TopologicalSpace.balogh_sequentialSpace_of_isCountablyTight_of_pfa` from `PaperLib.Topology.Cardinal.BaloghMooreMrowka`):
- `TopologicalSpace.sequentialSpace_of_isOmegaOneFree_of_pfa`: under $\mathrm{PFA}$, every compact Hausdorff $\omega_1$-free space is sequential.
- `TopologicalSpace.card_le_continuum_of_isCountablyTight_of_pfa` and `TopologicalSpace.card_le_continuum_of_isOmegaOneFree_of_pfa`: under $\mathrm{PFA}$, every separable compact Hausdorff space that is countably tight (or $\omega_1$-free) has cardinality at most $\mathfrak{c}$.

**Main declarations**

- `TopologicalSpace.HasCountablePiCharacterAt`, `TopologicalSpace.hasCountablePiCharacterAt_def`, `TopologicalSpace.hasCountablePiCharacterAt_iff`
- `TopologicalSpace.exists_convergent_isFreeSequence_of_hasCountablePiCharacterAt_limitSet`
- `TopologicalSpace.isFreeSequence_succ_onePoint_omegaOne`, `TopologicalSpace.not_isCountablyTight_onePoint_omegaOne`, `TopologicalSpace.not_isCountablyTight_and_exists_convergent_isFreeSequence_onePoint_omegaOne`
- `TopologicalSpace.omegaTwoOnePointTopology`, `TopologicalSpace.isOpen_omegaTwoOnePointTopology_iff`, `TopologicalSpace.isClosed_omegaTwoOnePointTopology_iff`, `TopologicalSpace.t2Space_omegaTwoOnePointTopology`, `TopologicalSpace.regularSpace_omegaTwoOnePointTopology`, `TopologicalSpace.not_isCountablyTight_omegaTwoOnePointTopology`, `TopologicalSpace.isOmegaOneFree_omegaTwoOnePointTopology`, `TopologicalSpace.not_exists_convergent_isFreeSequence_omegaTwoOnePointTopology`
- `TopologicalSpace.sequentialSpace_of_firstCountableTopology`, `TopologicalSpace.sequentialSpace_unitInterval`, `TopologicalSpace.not_sequentialSpace_onePoint_omegaOne`
- `TopologicalSpace.juhaszSzentmiklossy_exists_convergent_isFreeSequence`
- `TopologicalSpace.isCountablyTight_of_isOmegaOneFree`, `TopologicalSpace.sequentialSpace_of_isOmegaOneFree_of_pfa`, `TopologicalSpace.card_le_continuum_of_isCountablyTight_of_pfa`, `TopologicalSpace.card_le_continuum_of_isOmegaOneFree_of_pfa`

**Sources**: [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*; [Juhász & Szentmiklóssy 1992](https://doi.org/10.1090/s0002-9939-1992-1137223-8), *Convergent Free Sequences in Compact Spaces*; [Juhász 1984](https://doi.org/10.1016/b978-0-444-86580-9.50005-7), *Cardinal Functions II*; [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6), *On Compact Hausdorff Spaces of Countable Tightness*


### Countable Tightness, Topological Networks, and the Suslin Property

`PaperLib.Topology.Cardinal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Defs.lean) · 39 public theorems · 5 definitions · 456 lines

This module develops countable tightness (`TopologicalSpace.IsCountablyTight`, `TopologicalSpace.IsCountablyTightFor`), topological networks (`TopologicalSpace.IsTopologicalNetwork`), and the Suslin property $c(X) \le \aleph_0$ (`TopologicalSpace.HasSuslinProperty`), together with preservation under inducing maps, homeomorphisms, and subspaces, sufficient conditions from countability axioms, open-network and union characterizations of `TopologicalSpace.IsTopologicalBasis`, continuous-surjection monotonicity of $c$ and $\hat{c}$, and `TopologicalSpace.fortissimoSetNatTopology` alongside domain-authentic witnesses on $\mathbb{R}$ and $\mathcal{P}(\mathbb{N})$.

**Main declarations**

- `TopologicalSpace.IsCountablyTight`, `TopologicalSpace.IsCountablyTightFor`, `Topology.IsInducing.isCountablyTight`, `Homeomorph.isCountablyTight_iff`, `TopologicalSpace.isCountablyTight_subtype`, `TopologicalSpace.isCountablyTightFor_subtype`, `TopologicalSpace.isCountablyTight_of_frechetUrysohnSpace`, `TopologicalSpace.isCountablyTight_of_firstCountableTopology`, `TopologicalSpace.isCountablyTight_of_secondCountableTopology`: countable tightness and its hereditary and countability properties.
- `TopologicalSpace.IsTopologicalNetwork`, `TopologicalSpace.IsTopologicalBasis.isTopologicalNetwork`, `TopologicalSpace.isTopologicalBasis_iff_isOpen_and_isTopologicalNetwork`, `TopologicalSpace.isTopologicalNetwork_iff_sUnion_eq`, `TopologicalSpace.isTopologicalBasis_iff_isOpen_and_sUnion_eq`, `Homeomorph.isTopologicalNetwork_image`, `Homeomorph.isTopologicalNetwork_image_iff`: topological networks, open-network and union characterizations of bases, and homeomorphism transfer.
- `TopologicalSpace.HasSuslinProperty`, `TopologicalSpace.isCellularFamily_preimage_of_continuous_surjective`, `TopologicalSpace.cellularity_le_of_continuous_surjective`, `TopologicalSpace.cellularityHat_le_of_continuous_surjective`, `TopologicalSpace.HasSuslinProperty.of_continuous_surjective`, `Homeomorph.hasSuslinProperty_iff`, `TopologicalSpace.HasSuslinProperty.of_secondCountableTopology`: the Suslin property and continuous-surjection monotonicity of cellularity invariants.
- `TopologicalSpace.fortissimoSetNatTopology`, `TopologicalSpace.not_isCountablyTightFor_fortissimoSetNatTopology`, `TopologicalSpace.not_isCountablyTight_fortissimoSetNatTopology`, `TopologicalSpace.not_hasSuslinProperty_fortissimoSetNatTopology`, `TopologicalSpace.isCountablyTight_real`, `TopologicalSpace.isTopologicalNetwork_opens_real`, `TopologicalSpace.not_isTopologicalNetwork_singleton_Ioo_real`, `TopologicalSpace.hasSuslinProperty_real`: Fortissimo counterexample on $\mathcal{P}(\mathbb{N})$ and nontrivial positive and negative witnesses on $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Shanin's $\Delta$-System Lemma and Efimov's Coordinate Support Theorem

`PaperLib.Topology.Cardinal.EfimovSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/EfimovSupport.lean) · 5 public theorems · 0 definitions · 486 lines

This module proves Shanin's generalized $\Delta$-system lemma for arbitrary regular uncountable cardinals $\kappa > \aleph_0$ and Efimov's coordinate support theorem (1965): in an arbitrary product $\prod_{a \in A} F_a$ of second-countable topological spaces, every closed subset $P$ that is locally $\lambda$-supported for an infinite cardinal $\lambda \ge \aleph_0$ (for example, any closed $G_\lambda$-subset of a product of compact second-countable spaces) admits a global coordinate support $B \subseteq A$ with $\#B \le \lambda$ satisfying $\pi_B^{-1}(\pi_B(P)) = P$. We also include the companion finite-support theorem for clopen subsets of products of compact spaces and a non-degenerate witness on the uncountable Cantor cube `Set ℕ → Bool`. All results are proved under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.exists_deltaSystem_of_isRegular`: Shanin's $\Delta$-system lemma for regular uncountable cardinals $\kappa > \aleph_0$.
- `TopologicalSpace.exists_card_le_support_of_isClosed_locally_supported`: Efimov's coordinate support theorem for closed locally $\lambda$-supported subsets of products of second-countable spaces.
- `TopologicalSpace.exists_card_le_preimage_image_domRestrict_eq`: projection-preimage characterization $\pi_B^{-1}(\pi_B(P)) = P$ with $\#B \le \lambda$.
- `TopologicalSpace.exists_finite_support_of_isClopen`: finite coordinate support for clopen subsets of products of compact spaces.
- `TopologicalSpace.exists_nontrivial_efimov_support_witness`: non-degenerate witness on the uncountable Cantor cube `Set ℕ → Bool`.

**Sources**: Engelking 1989, *General Topology*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Engelking 1965](https://doi.org/10.4064/fm-57-3-287-304), *Cartesian products and dyadic spaces*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Topological Extent and the Alexandrov Duplicate

`PaperLib.Topology.Cardinal.Extent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Extent.lean) · 62 public theorems · 6 definitions · 745 lines

Flags: 1 formalization caveat

This module develops the topological *extent* $e(X)$ (`TopologicalSpace.topologicalExtent`) and the *Alexandrov duplicate* $A(X)$ (`TopologicalSpace.AlexandrovDuplicate`) of a topological space $X$, establishing the fundamental connection between countable extent of $X$ and set star-Lindelöfness of $A(X)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `TopologicalSpace.topologicalExtent`: the topological extent $e(X)$, defined as the supremum of the cardinalities of closed discrete subspaces of $X$.
- `TopologicalSpace.AlexandrovDuplicate`, `TopologicalSpace.AlexandrovDuplicate.inl`, `TopologicalSpace.AlexandrovDuplicate.inr`, `TopologicalSpace.AlexandrovDuplicate.proj`, `TopologicalSpace.instTopologicalSpaceAlexandrovDuplicate`: the Alexandrov duplicate $A(X) = X \times \{0, 1\}$ with isolated second copy and canonical projection $\pi : A(X) \to X$.

**Main results**

- `TopologicalSpace.topologicalExtent_le_iff`, `TopologicalSpace.topologicalExtent_eq_zero_iff`, `TopologicalSpace.topologicalExtent_le_topologicalSpread`, `TopologicalSpace.topologicalExtent_le_cardinalMk`, `TopologicalSpace.topologicalExtent_eq_card_of_discreteTopology`: threshold characterization, empty-space and discrete-space formulas, and the bounds $e(X) \le s(X)$ and $e(X) \le \#X$.
- `Topology.IsClosedEmbedding.topologicalExtent_le`, `IsClosed.topologicalExtent_subtype_le`, `Homeomorph.topologicalExtent_eq`: monotonicity under closed embeddings and homeomorphism invariance.
- `TopologicalSpace.topologicalExtent_le_aleph0_iff_hasCountableExtent`, `TopologicalSpace.topologicalExtent_lt_aleph_one_iff_hasCountableExtent`, `TopologicalSpace.HasCountableExtent.of_countablyCompactSpace`, `TopologicalSpace.topologicalExtent_lt_aleph_one_of_countablyCompactSpace`: equivalences $e(X) \le \aleph_0 \iff e(X) < \aleph_1 \iff \mathrm{HasCountableExtent}(X)$ and the countable extent bound for countably compact spaces.
- `TopologicalSpace.isOpen_alexandrovDuplicate_iff`, `TopologicalSpace.isClopen_image_inr_of_isClosed_discrete`, `TopologicalSpace.continuous_proj`, `TopologicalSpace.isClosedMap_proj`, `TopologicalSpace.t1Space_alexandrovDuplicate`, `TopologicalSpace.t2Space_alexandrovDuplicate`, `TopologicalSpace.countablyCompactSpace_alexandrovDuplicate`: open-set characterization, clopenness of $D \times \{1\}$ for closed discrete $D \subseteq X$, closed continuous projection, and preservation of $T_1$, $T_2$, and countable compactness.
- `TopologicalSpace.hasCountableExtent_of_isSetStarLindelofSpace_alexandrovDuplicate`, `TopologicalSpace.topologicalExtent_lt_aleph_one_of_isSetStarLindelofSpace_alexandrovDuplicate`, `TopologicalSpace.hasCountableExtent_of_isSetStronglyStarLindelofSpace_alexandrovDuplicate`, `TopologicalSpace.isSetStarLindelofSpace_of_alexandrovDuplicate`, `TopologicalSpace.isSetStronglyStarLindelofSpace_of_alexandrovDuplicate`: set star-Lindelöfness of $A(X)$ forces $e(X) < \aleph_1$ and projects onto $X$, with sharpness witnesses on discrete $\mathbb{R}$ and the first uncountable ordinal $\Omega_0$.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Vaughan 1984](https://doi.org/10.1016/b978-0-444-86580-9.50015-x), *Countably Compact and Sequentially Compact Spaces*


### Boolean-Valued Cover Mixing, Compact Interval Separation, and Regressive Fibers on $\omega_1$

`PaperLib.Topology.Cardinal.ForcedCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ForcedCover.lean) · 11 public theorems · 2 definitions · 765 lines

This module provides standard Lean axioms infrastructure in complete Boolean algebras and on the countable ordinal space `(Ordinal.omega 1 : Ordinal.{u}).ToType` supporting the unified Dow–Balogh two-step proper forcing theory:

1. **Order-neighborhood dichotomy and Boolean compactness of closed intervals in $\omega_1$**:
- `PaperLib.Topology.Cardinal.mem_open_omegaOne_cases`: every point $\delta$ in an open subset $W \subseteq \omega_1$ is either minimal or admits $\gamma < \delta$ with $(\gamma, \delta] \subseteq W$.
- `PaperLib.Topology.Cardinal.bvCompact_Icc_omegaOne` and `PaperLib.Topology.Cardinal.bvCompact_Iic_omegaOne`: absolute Boolean compactness of closed intervals $[a, \delta]$ and $[0, \delta]$ under any ground-base continuous Boolean-valued map $e : \omega_1 \to X \to B$.
2. **Maximal-principle mixing for non-compact ground-open covers**:
- `PaperLib.Topology.Cardinal.exists_open_cover_of_bvCompact_eq_bot`: in any complete Boolean algebra $B$, whenever the Boolean compactness truth value of a ground space $X$ equals $\bot$, a maximal antichain mixing construction yields a single ground-open cover $u : \mathcal{P}(X) \to B$ with cover value $\top$ and finite-subcover value $\bot$.
3. **Automatic Hausdorff topological embedding of cover-escaping forced injections**:
- `PaperLib.Topology.Cardinal.exists_subspace_open_of_continuousInj_escaping`: every forced continuous injective $u$-escaping map $e : \omega_1 \to X \to B$ into a Hausdorff ground space $X$ satisfies Boolean subspace-openness for every open subset $V \subseteq \omega_1$.
4. **Fodor's unbounded-fiber theorem on $\omega_1$**:
- `PaperLib.Topology.Cardinal.exists_unbounded_fiber_of_regressive_omegaOne`: every regressive function on non-minimal elements of $\omega_1$ admits an unbounded fiber.

**Main results**

- `PaperLib.Topology.Cardinal.mem_open_omegaOne_cases`
- `PaperLib.Topology.Cardinal.bvCompact_Icc_omegaOne`
- `PaperLib.Topology.Cardinal.bvCompact_Iic_omegaOne`
- `PaperLib.Topology.Cardinal.exists_open_cover_of_bvCompact_eq_bot`
- `PaperLib.Topology.Cardinal.exists_subspace_open_of_continuousInj_escaping`
- `PaperLib.Topology.Cardinal.exists_unbounded_fiber_of_regressive_omegaOne`

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; Engelking 1989, *General Topology*; [Dow 1988](https://zbmath.org/?q=an:0696.03024), *An introduction to applications of elementary submodels to topology*; [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6), *On Compact Hausdorff Spaces of Countable Tightness*


### Boolean-Valued Ground-Base Compactness and Forced Ground Embeddings of $\omega_1$

`PaperLib.Topology.Cardinal.ForcedGroundTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ForcedGroundTopology.lean) · 47 public theorems · 16 definitions · 1,494 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Given a ground topological space $(X, \tau)$ and a complete Boolean algebra $B$ (such as the regular open algebra $\mathrm{RO}(P)$ of a forcing preorder $P$), the ground topology $\tau$ serves as an open base for the canonical extension topology on $X$ in the Boolean-valued extension $V^B$. This module develops Boolean-valued compactness, countable compactness, ground-base topological embeddings, principal-cone restriction on $\mathrm{RO}(P)$, standard Lean axioms preservation and separation theorems, the unified Dow–Balogh proper two-step cover-escaping continuous-injection pillar, and Dow's proper two-step $\omega_1$-embedding corollary:

1. **Boolean-valued compactness, countable compactness, and ground embeddings**:
- `Forcing.bvOpenCover`, `Forcing.bvHasFiniteSubcover`, `Forcing.bvIsCompact`, and `Forcing.IsForcedCompact`: Boolean truth values for ground-base open covers, finite subcovers, and forced compactness.
- `Forcing.bvMemBasicOpen`, `Forcing.bvCountableExtensionCover`, `Forcing.bvCountableHasFiniteSubcover`, `Forcing.bvIsCountablyCompact`, and `Forcing.IsForcedCountablyCompact`: Boolean truth values for countable covers by extension-open sets (unions of ground-open sets) and forced countable compactness.
- `Forcing.IsForcedGroundEmbedding` and `Forcing.bvGroundFun`: Boolean-valued topological embeddings between ground spaces with extension topologies generated by ground opens, and canonical lifting of ground embeddings (`Forcing.IsForcedGroundEmbedding.of_isEmbedding`).
2. **Principal-cone Boolean restriction on $\mathrm{RO}(P)$**:
- `Forcing.resRegularOpen` and `Forcing.extRegularOpen`: the surjective complete Boolean algebra homomorphism $\mathrm{RO}(P) \twoheadrightarrow \mathrm{RO}(\{p \in P : p \le p_0\})$ and its canonical right inverse, preserving `bvIsCompact` and `bvIsCountablyCompact` and annihilating elements disjoint from `toRegularOpen p₀`.
3. **Standard Lean axioms preservation, transfinite $\omega_1$-separation, base cases, and sharpness**:
- Trivial forcing equivalences (`Forcing.isForcedCompact_punit_iff`, `Forcing.bvIsCompact_punit_eq_bot_iff`) over `PUnit`.
- Preservation of countable compactness under $\omega$-distributive and $\omega$-closed forcing (`Forcing.IsForcedCountablyCompact.of_isOmegaDistributive`, `Forcing.IsForcedCountablyCompact.of_isOmegaClosed`).
- Absolute Boolean compactness of closed initial segments $[0, \alpha]$ in $\omega_1$ and ground-open regular separation (`Forcing.exists_ground_open_sep_Iic_of_isForcedGroundEmbedding`).
- Standard Lean axioms base cases (`Forcing.exists_proper_twoStep_groundEmbedding_omegaOne_punit`, `PaperLib.Topology.Cardinal.exists_proper_twoStep_continuousInj_omegaOne_escaping_punit`) on $X = \omega_1$ over $P = \mathrm{PUnit}$, and sharpness counterexamples (`Forcing.not_exists_isForcedGroundEmbedding_omegaOne_of_secondCountable`, `Forcing.not_exists_isForcedGroundEmbedding_omegaOne_unitInterval`, `Forcing.not_exists_isForcedGroundEmbedding_omegaOne_nat`).
4. **Unified Dow–Balogh `megatheorem` pillar and derived `@[megatheorem_corollary]` theorems**:
- `PaperLib.Topology.Cardinal.dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping`: the unified Dow–Balogh proper two-step forcing theorem producing a forced continuous injection $\omega_1 \to X$ escaping any forced ground-open cover without finite subcover in a ground regular Hausdorff space forced countably compact by $P$.
- `Forcing.dow_exists_proper_twoStep_groundEmbedding_omegaOne`: Dow's theorem (1988) derived via cover mixing and automatic Hausdorff subspace-openness from the unified pillar.
- `Forcing.exists_proper_groundEmbedding_omegaOne_of_not_isForcedCompact`: localization to a condition witnessing non-compactness when $X$ is forced countably compact and not forced compact.

**Megatheorems (literature results taken as axioms)**

- `dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping` — Unified Dow–Balogh Proper Two-Step Cover-Escaping $\omega_1$-Injection Theorem [Dow 1988; Balogh 1989]

**Main declarations**

- `Forcing.bvOpenCover`, `Forcing.bvHasFiniteSubcover`, `Forcing.bvIsCompact`, `Forcing.IsForcedCompact`
- `Forcing.bvMemBasicOpen`, `Forcing.bvCountableExtensionCover`, `Forcing.bvCountableHasFiniteSubcover`, `Forcing.bvIsCountablyCompact`, `Forcing.IsForcedCountablyCompact`
- `Forcing.IsForcedGroundEmbedding`, `Forcing.bvGroundFun`, `Forcing.IsForcedGroundEmbedding.of_isEmbedding`
- `Forcing.resRegularOpen`, `Forcing.extRegularOpen`, `Forcing.resRegularOpen_bvIsCompact`, `Forcing.resRegularOpen_bvIsCountablyCompact`
- `Forcing.isForcedCompact_punit_iff`, `Forcing.bvIsCompact_punit_eq_bot_iff`, `Forcing.IsForcedCountablyCompact.of_isOmegaDistributive`, `Forcing.IsForcedCountablyCompact.of_isOmegaClosed`, `Forcing.exists_ground_open_sep_Iic_of_isForcedGroundEmbedding`
- `Forcing.exists_proper_twoStep_groundEmbedding_omegaOne_punit`, `Forcing.not_exists_isForcedGroundEmbedding_omegaOne_of_secondCountable`, `Forcing.not_exists_isForcedGroundEmbedding_omegaOne_unitInterval`, `Forcing.not_exists_isForcedGroundEmbedding_omegaOne_nat`
- `PaperLib.Topology.Cardinal.exists_proper_twoStep_continuousInj_omegaOne_escaping_punit`, `PaperLib.Topology.Cardinal.dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping`
- `Forcing.dow_exists_proper_twoStep_groundEmbedding_omegaOne`, `Forcing.exists_proper_groundEmbedding_omegaOne_of_not_isForcedCompact`

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; Engelking 1989, *General Topology*; [Dow 1988](https://zbmath.org/?q=an:0696.03024), *An introduction to applications of elementary submodels to topology*; [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6), *On Compact Hausdorff Spaces of Countable Tightness*; [Dow 1998](https://doi.org/10.1016/s0166-8641(97)00075-8), *The topology of elementary submodels*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*


### Cardinality Homogeneous Topological Spaces

`PaperLib.Topology.Cardinal.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Homogeneous.lean) · 13 public theorems · 1 definitions · 274 lines

A topological space $X$ is *cardinality homogeneous* (`PaperLib.TopologicalSpace.IsCardinalityHomogeneous`) if every nonempty open subset $U \subseteq X$ satisfies $\#U = \#X$.

**Main definitions**

- `PaperLib.TopologicalSpace.IsCardinalityHomogeneous`: predicate asserting that every nonempty open subset of $X$ has cardinality $\#X$.

**Main results**

- `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.of_subsingleton`, `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.of_isOpen`, `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.infinite_of_nontrivial_t1Space`: subsingleton spaces, open-subset heredity, and infinitude of nontrivial $T_1$ spaces.
- `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.mk_ball_eq`, `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.mk_eball_eq`: cardinalities of positive-radius open balls in pseudometric and pseudoemetric spaces.
- `PaperLib.TopologicalSpace.IsCardinalityHomogeneous.of_homeomorph`, `PaperLib.Homeomorph.isCardinalityHomogeneous_iff`: transfer and invariance of cardinality homogeneity under homeomorphisms.
- `PaperLib.TopologicalSpace.isCardinalityHomogeneous_of_continuousSMul_real`: every topological space with continuous addition and a continuous `ℝ`-module action is cardinality homogeneous.
- `PaperLib.TopologicalSpace.isCardinalityHomogeneous_real`, `PaperLib.TopologicalSpace.not_isCardinalityHomogeneous_bool`: concrete results on $\mathbb{R}$ and `Bool`.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*


### Small Images, Irreducible Maps, and Preservation of Cardinal Invariants

`PaperLib.Topology.Cardinal.IrreducibleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/IrreducibleMap.lean) · 38 public theorems · 3 definitions · 562 lines

This module defines the *small image* (or fiber interior) $f^\#(U) = (f(U^{\mathrm{c}}))^{\mathrm{c}}$ (`TopologicalSpace.smallImage`) of a subset $U \subseteq K$ along a map $f : K \to X$ and *irreducible continuous surjections* (`TopologicalSpace.IsIrreducibleMap`), constructs the non-injective irreducible gluing witness `TopologicalSpace.gluedIntervalMap` on $[0, 1] \sqcup [1, 2] \to [0, 2]$ alongside non-tautology witnesses on $[0, 1]$, proves that irreducible continuous surjections from compact spaces onto Hausdorff spaces preserve cellularity $c$, $\hat{c}$, $\pi$-weight $\pi w$, $\sigma$-disjoint $\pi$-bases, and perfect normality, proves closure of irreducible maps under binary and arbitrary indexed products, and establishes the Suslin property $c(K) \le \aleph_0$ for compact perfectly normal spaces.

**Main declarations**

- `TopologicalSpace.smallImage`, `TopologicalSpace.mem_smallImage_iff`, `TopologicalSpace.smallImage_univ`, `TopologicalSpace.smallImage_inter`, `TopologicalSpace.smallImage_mono`, `TopologicalSpace.preimage_smallImage_subset`, `TopologicalSpace.disjoint_smallImage_of_surjective`: the small image (fiber interior) $f^\#(U)$ and its set-theoretic calculus.
- `TopologicalSpace.IsIrreducibleMap`, `Homeomorph.isIrreducibleMap`, `TopologicalSpace.isIrreducibleMap_id`, `TopologicalSpace.gluedIntervalMap`, `TopologicalSpace.not_injective_gluedIntervalMap`, `TopologicalSpace.isIrreducibleMap_gluedIntervalMap`, `TopologicalSpace.not_isIrreducibleMap_const_Icc`, `TopologicalSpace.not_isIrreducibleMap_fst_Icc`: irreducible continuous surjections, the non-injective glued interval witness, and non-tautology counterexamples.
- `IsClosedMap.isOpen_smallImage`, `TopologicalSpace.IsIrreducibleMap.isOpen_smallImage`, `TopologicalSpace.IsIrreducibleMap.nonempty_smallImage`, `TopologicalSpace.IsIrreducibleMap.isCellularFamily_smallImage`, `TopologicalSpace.IsIrreducibleMap.isPiBase_smallImage`, `TopologicalSpace.IsIrreducibleMap.isPiBase_preimage`, `TopologicalSpace.IsIrreducibleMap.hasSigmaDisjointPiBase_iff`, `TopologicalSpace.IsIrreducibleMap.cellularity_eq`, `TopologicalSpace.IsIrreducibleMap.cellularityHat_eq`, `TopologicalSpace.IsIrreducibleMap.piWeight_eq`: preservation of $\pi$-bases, $\sigma$-disjoint $\pi$-bases, cellularity, $\hat{c}$, and $\pi$-weight under irreducible maps from compact spaces onto Hausdorff spaces.
- `TopologicalSpace.IsIrreducibleMap.prodMap`, `TopologicalSpace.isIrreducibleMap_piMap`, `TopologicalSpace.IsIrreducibleMap.piMap`: closure of irreducible continuous surjections under binary Cartesian products, arbitrary dependent indexed products, and indexed powers.
- `TopologicalSpace.perfectlyNormalSpace_of_continuous_surjective`, `TopologicalSpace.IsIrreducibleMap.perfectlyNormalSpace`, `TopologicalSpace.cellularity_le_aleph0_of_compactSpace_perfectlyNormalSpace`, `TopologicalSpace.hasSuslinProperty_of_compactSpace_perfectlyNormalSpace`: transfer of perfect normality along continuous surjections from compact spaces onto Hausdorff spaces and the Suslin property for compact perfectly normal spaces.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Kania's Chain-Refinement Theorem, Pointwise Regularity, and Countable Obstruction

`PaperLib.Topology.Cardinal.LocalPiBase.Chains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/LocalPiBase/Chains.lean) · 5 public theorems · 0 definitions · 342 lines

This module proves Kania's chain-refinement theorem: every inclusion-chain local $\pi$-base at a point $p \in X$ has a coinitial subfamily enumerated as a strictly decreasing transfinite sequence of length at most $\max(\aleph_0, \#X)$ and at most the cardinality of the original family. As consequences, whenever `HasDecreasingLocalPiBaseAt p` holds, `decreasingPiCharacterAt p` is regular (equal to $\aleph_0$ or a regular uncountable cardinal) and satisfies $\pi\chi_d(p, X) \le \max(\aleph_0, \#X)$, and no countable space with $\pi\chi_c(p, X) > \aleph_0$ admits a decreasing local $\pi$-base at $p$.

**Main results**

- `PaperLib.TopologicalSpace.exists_strictAnti_isLocalPiBaseAt_of_isChain`: Kania's chain-refinement theorem extracting a strictly decreasing coinitial transfinite sequence of length at most $\max(\aleph_0, \#X)$ and at most $\#\mathcal{B}$.
- `PaperLib.TopologicalSpace.decreasingPiCharacterAt_le_max_aleph0_mk`: pointwise cardinality bound $\pi\chi_d(p, X) \le \max(\aleph_0, \#X)$ when `HasDecreasingLocalPiBaseAt p` holds.
- `PaperLib.TopologicalSpace.isRegular_decreasingPiCharacterAt`, `PaperLib.TopologicalSpace.decreasingPiCharacterAt_eq_aleph0_or_gt_and_isRegular`: pointwise regularity of $\pi\chi_d(p, X)$ (either $\aleph_0$ or a regular uncountable cardinal).
- `PaperLib.TopologicalSpace.not_hasDecreasingLocalPiBaseAt_of_countable`: obstruction showing that a countable space with $\pi\chi_c(p, X) > \aleph_0$ admits no decreasing local $\pi$-base at $p$.

**Literature-linked results**

- *theorem, close match* — Coinitial strictly decreasing well-ordered refinement of chain local π-bases and regularity of the decreasing local π-character. (4 declarations; Hodel 1984; Arhangel'skii, Just, Rezniczenko & Szeptycki 2000)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii, Just, Rezniczenko & Szeptycki 2000](https://doi.org/10.1016/s0166-8641(98)00136-9), *Sharp bases and weakly uniform bases versus point-countable bases*


### Crowded Rational-Replacement Filter Spaces

`PaperLib.Topology.Cardinal.LocalPiBase.CrowdedFilterSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/LocalPiBase/CrowdedFilterSpace.lean) · 38 public theorems · 8 definitions · 694 lines

This module formalizes the crowded rational-replacement space $Y(\mathcal{F})$ (`PaperLib.TopologicalSpace.CrowdedFilterSpace F`) obtained by replacing each isolated point $s \in S$ of the one-point filter space $X(\mathcal{F})$ with a disjoint copy $\mathbb{Q}_s$ of the rationals. For every free filter $\mathcal{F}$ on $S$, $Y(\mathcal{F})$ is a crowded, zero-dimensional, Hausdorff, Tychonoff space of cardinality $\#S$ whose distinguished point `pt` matches all four local $\pi$-characters, existence of a decreasing local $\pi$-base, and $r$-linked local $\pi$-base cardinality bounds of `FilterSpace.pt`, while every point inside a rational fiber $\mathbb{Q}_s$ admits a decreasing local $\pi$-base and has all four $\pi$-characters equal to $\aleph_0$.

**Main definitions**

- `PaperLib.TopologicalSpace.CrowdedFilterSpace`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.pt`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.of`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.supp`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.liftSet`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.nbhd`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.instTopologicalSpace`: carrier type, support map, and rational-fiber topology on $Y(\mathcal{F})$.

**Main results**

- `PaperLib.TopologicalSpace.CrowdedFilterSpace.card_eq_mk`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.t2Space`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.zeroDimensionalSpace`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.t35Space`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.isCrowdedSpace`: cardinality $\#S$, separation axioms, zero-dimensionality, and crowdedness for free $\mathcal{F}$.
- `PaperLib.TopologicalSpace.CrowdedFilterSpace.piCharacterAt_pt_eq`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.linkedPiCharacterAt_pt_eq`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.centeredPiCharacterAt_pt_eq`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.hasDecreasingLocalPiBaseAt_pt_iff`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.decreasingPiCharacterAt_pt_eq`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.exists_rLinked_localPiBaseAt_pt_iff`, `PaperLib.TopologicalSpace.CrowdedFilterSpace.piCharactersAt_of`: invariance of all four local $\pi$-characters and $r$-linked bases at `pt`, and value $\aleph_0$ at all rational fiber points.

**Literature-linked results**

- *theorem, close match* — Zero-dimensional Tychonoff crowdedness of Y(F) and exact preservation of local π-character invariants at the non-isolated filter point. (6 declarations; Hodel 1984)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Local $\pi$-Bases, Local $\pi$-Characters, Crowded Spaces, and Carlson's Inequality

`PaperLib.Topology.Cardinal.LocalPiBase.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/LocalPiBase/Defs.lean) · 91 public theorems · 14 definitions · 1,174 lines

Flags: 4 formalization caveats

This module introduces local $\pi$-bases at a point (`PaperLib.TopologicalSpace.IsLocalPiBaseAt`), existence of decreasing local $\pi$-bases (`PaperLib.TopologicalSpace.HasDecreasingLocalPiBaseAt`, `PaperLib.TopologicalSpace.HasDecreasingLocalPiBase`), the pointwise and global local $\pi$-character invariants—ordinary $\pi\chi$, linked $\pi\chi_l$, centered $\pi\chi_c$, and decreasing $\pi\chi_d$—non-isolated point sets (`PaperLib.TopologicalSpace.nonIsolatedPoints`) and crowded spaces (`PaperLib.TopologicalSpace.IsCrowdedSpace`), invariance along open embeddings and disjoint unions (`Sigma`), and Carlson's inequality $\pi\chi_c(X) \le 2^{\pi\chi(X)}$.

**Main definitions**

- `PaperLib.TopologicalSpace.IsLocalPiBaseAt`, `PaperLib.TopologicalSpace.HasDecreasingLocalPiBaseAt`, `PaperLib.TopologicalSpace.HasDecreasingLocalPiBase`: local $\pi$-bases and existence of inclusion-chain local $\pi$-bases.
- `PaperLib.TopologicalSpace.piCharacterAt`, `PaperLib.TopologicalSpace.linkedPiCharacterAt`, `PaperLib.TopologicalSpace.centeredPiCharacterAt`, `PaperLib.TopologicalSpace.decreasingPiCharacterAt`, `PaperLib.TopologicalSpace.piCharacter`, `PaperLib.TopologicalSpace.linkedPiCharacter`, `PaperLib.TopologicalSpace.centeredPiCharacter`, `PaperLib.TopologicalSpace.decreasingPiCharacter`: pointwise and global $\pi$-character invariants with explicit `BddBelow`, `Nonempty`, and `BddAbove` guards.
- `PaperLib.TopologicalSpace.nonIsolatedPoints`, `PaperLib.TopologicalSpace.IsCrowdedSpace`, `PaperLib.TopologicalSpace.nonIsolatedPointsSigmaEquiv`: non-isolated points and crowded spaces.

**Main results**

- `PaperLib.TopologicalSpace.piCharacterAt_eq_aleph0_of_isOpen_singleton`: exact evaluation $\aleph_0$ at isolated points.
- `PaperLib.Topology.IsOpenEmbedding.piCharacterAt_eq`, `PaperLib.Topology.IsOpenEmbedding.linkedPiCharacterAt_eq`, `PaperLib.Topology.IsOpenEmbedding.centeredPiCharacterAt_eq`, `PaperLib.Topology.IsOpenEmbedding.hasDecreasingLocalPiBaseAt_iff`, `PaperLib.Topology.IsOpenEmbedding.decreasingPiCharacterAt_eq`, `PaperLib.Topology.IsOpenEmbedding.exists_rLinked_localPiBaseAt_iff`, `PaperLib.TopologicalSpace.piCharacter_sigma`, `PaperLib.TopologicalSpace.linkedPiCharacter_sigma`, `PaperLib.TopologicalSpace.centeredPiCharacter_sigma`, `PaperLib.TopologicalSpace.decreasingPiCharacter_sigma`, `PaperLib.TopologicalSpace.instZeroDimensionalSpaceSigma`: open-embedding and `Sigma` disjoint-union invariance.
- `PaperLib.TopologicalSpace.centeredPiCharacterAt_le_two_pow`, `PaperLib.TopologicalSpace.centeredPiCharacter_le_two_pow`: Carlson's inequality $\pi\chi_c(p, X) \le 2^{\pi\chi(p, X)}$ and $\pi\chi_c(X) \le 2^{\pi\chi(X)}$.
- `PaperLib.TopologicalSpace.piCharacterAt_real`, `PaperLib.TopologicalSpace.isCrowdedSpace_real`, `PaperLib.TopologicalSpace.not_isCrowdedSpace_nat`, `PaperLib.TopologicalSpace.nonIsolatedPoints_discrete`: evaluations on $\mathbb{R}$, $\mathbb{N}$, and discrete spaces.

**Literature-linked results**

- *theorem, exact match* — Invariance of local π-character under open embeddings, disjoint-sum supremum formula, and countability of πχ(x, ℝ). (4 declarations; Hodel 1984)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii, Just, Rezniczenko & Szeptycki 2000](https://doi.org/10.1016/s0166-8641(98)00136-9), *Sharp bases and weakly uniform bases versus point-countable bases*


### One-Point Filter Spaces, Trace Preservation, Extensions, and Sum Lemmas

`PaperLib.Topology.Cardinal.LocalPiBase.FilterSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/LocalPiBase/FilterSpace.lean) · 63 public theorems · 10 definitions · 1,351 lines

This module constructs the one-point filter space $X(\mathcal{F}) = S \cup \{p\}$ (`PaperLib.TopologicalSpace.FilterSpace F`) for any filter $\mathcal{F}$ on $S$, establishes its topological properties when $\mathcal{F}$ is free (Hausdorff, zero-dimensional, Tychonoff, cardinality $\#S$, unique non-isolated point $p$, and all four $\pi$-characters equal to $\aleph_0$ at every isolated point), proves the trace correspondence for local $\pi$-bases, the filter-extension formula for centered local $\pi$-character, the binary and finite filter-sum character formulas, the linked local $\pi$-character bounds for ultrafilter sums, and the exact local $\pi$-characters of uniform ultrafilter spaces.

**Main definitions**

- `PaperLib.TopologicalSpace.FilterSpace`, `PaperLib.TopologicalSpace.FilterSpace.pt`, `PaperLib.TopologicalSpace.FilterSpace.of`, `PaperLib.TopologicalSpace.FilterSpace.trace`, `PaperLib.TopologicalSpace.FilterSpace.nbhd`, `PaperLib.TopologicalSpace.FilterSpace.instTopologicalSpace`: one-point filter space and its topology.

**Main results**

- `PaperLib.TopologicalSpace.FilterSpace.t2Space`, `PaperLib.TopologicalSpace.FilterSpace.zeroDimensionalSpace`, `PaperLib.TopologicalSpace.FilterSpace.t35Space`, `PaperLib.TopologicalSpace.FilterSpace.card_nonIsolatedPoints_eq_one`: separation, zero-dimensionality, and unique non-isolated point for free filters.
- `PaperLib.TopologicalSpace.FilterSpace.isLocalPiBaseAt_pt_iff_trace_isCoinitial`, `PaperLib.TopologicalSpace.FilterSpace.infinite_biInter_trace_of_isCentered`: trace preservation for linkedness, $r$-linkedness, centeredness, chains, and infinite trace intersections.
- `PaperLib.TopologicalSpace.FilterSpace.centeredPiCharacterAt_pt_eq_sInf_character`: exact expression $\pi\chi_c(p, X(\mathcal{F})) = \min\{\chi(\mathcal{G}) : \mathcal{G} \ge_{\mathrm{set}} \mathcal{F} \text{ proper}\}$.
- `PaperLib.TopologicalSpace.FilterSpace.piCharacterAt_pt_sum`, `PaperLib.TopologicalSpace.FilterSpace.centeredPiCharacterAt_pt_sum`, `PaperLib.TopologicalSpace.FilterSpace.hasDecreasingLocalPiBaseAt_pt_sum_iff`, `PaperLib.TopologicalSpace.FilterSpace.decreasingPiCharacterAt_pt_sum_of_both`, `PaperLib.TopologicalSpace.FilterSpace.piCharacterAt_pt_iSup`, `PaperLib.TopologicalSpace.FilterSpace.centeredPiCharacterAt_pt_iSup`, `PaperLib.TopologicalSpace.FilterSpace.hasDecreasingLocalPiBaseAt_pt_iSup_iff`, `PaperLib.TopologicalSpace.FilterSpace.decreasingPiCharacterAt_pt_iSup`: binary and finite sum formulas.
- `PaperLib.TopologicalSpace.FilterSpace.le_linkedPiCharacterAt_pt_ultrafilter_sum`, `PaperLib.TopologicalSpace.FilterSpace.linkedPiCharacterAt_pt_ultrafilter_sum_le`: linked local $\pi$-character bounds for $\mathcal{U} \oplus \mathcal{F}$.
- `PaperLib.TopologicalSpace.FilterSpace.piCharactersAt_pt_ultrafilter`: exact local $\pi$-characters and absence of decreasing local $\pi$-bases for $X(\mathcal{U})$.

**Literature-linked results**

- *theorem, close match* — Identification of centered and decreasing local π-characters of X(F) with filter character and coinitiality, and collapse of π-character variants for ultrafilters. (3 declarations; Hodel 1984)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Relativized Internal Topologies and Dow Compacta in Transitive $\mathrm{ZFC}$ Models

`PaperLib.Topology.Cardinal.ModelDowCompactum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ModelDowCompactum.lean) · 37 public theorems · 13 definitions · 924 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

standard Lean axioms relativized general topology inside an arbitrary transitive class `M : ZFClass.{u}` and canonical relative-consistency infrastructure for Dow compacta under $\mathrm{MA} + (\mathfrak{c} = \aleph_2)$, built on `PaperLib.SetTheory.IteratedProperForcing.ModelForcing.ForcingAxioms` and `PaperLib.SetTheory.IteratedProperForcing.SolovayTennenbaum.ModelCombinatorics`:

1. **Relativized internal topology in a transitive class `M : ZFClass.{u}`**:
- `ZFClass.IsModelTopology`, `ZFClass.IsModelCompactSub`, `ZFClass.IsModelCompact`, `ZFClass.IsModelHausdorff`, `ZFClass.IsModelCountablyTight`, `ZFClass.IsModelFirstCountableAt`, `ZFClass.IsModelFirstCountable`, `ZFClass.IsModelOmegaOneFree`, `ZFClass.IsModelDenseSubspace`, `ZFClass.IsModelFirstCountableSubspace`, `ZFClass.IsModelInitiallyOmegaOneCompactSubspace`, and `ZFClass.IsModelDowCompactum`, each paired with its `_def` and `@[simp, grind =]` / `@[grind =]` `_iff` API.
2. **Internal topological deductions, base cases, and sharpness (unmarked, standard axioms)**:
- Ambient finite intersections `ZFClass.modelInterIn` (`ZFClass.modelInterIn_def`, `ZFClass.mem_modelInterIn_iff`, `ZFClass.modelInterIn_empty`, `ZFClass.modelInterIn_insert`, `ZFClass.IsZFModel.modelInterIn_mem_of_isModelFinite`), first-order disjointness `ZFClass.isDef_disjoint`, closed-subset compactness `ZFClass.IsZFModel.isModelCompactSub_of_compl_open`, separation of points from compact subsets `ZFClass.IsZFModel.exists_disjoint_open_point_compact`, internal regularity of compact Hausdorff spaces `ZFClass.IsZFModel.exists_open_closure_subset_of_compact_hausdorff`, and dense-subspace local character transfer `ZFClass.IsZFModel.isModelFirstCountableAt_of_dense_subspace`.
- Base-case and hypothesis-sharpness witnesses: the discrete one-point space `{∅}` in `Set.univ` satisfies `IsModelTopology`, `IsModelCompact`, `IsModelHausdorff`, `IsModelCountablyTight`, `IsModelFirstCountable`, and `IsModelOmegaOneFree` (`ZFClass.isModelTopology_singleton_univ_base`), while `∅ : ZFClass.{u}` is not a $\mathrm{ZFC}$ model and admits no generic extension modeling $\mathrm{ZFC}$ (`ZFClass.not_isZFCModel_empty_and_genericExtension_sharpness`).
3. **Canonical $\mathrm{ZFC}$ megatheorem pillar and `@[megatheorem_corollary]` realization**:
- `ZFClass.dow_exists_ma_continuum_aleph_two_dowCompactum` (Dow 2016, *Topology Appl.* 197, 75–101, Corollary 5.5): over any transitive $\mathrm{ZFC} + \mathrm{GCH}$ model `M`, there exists an $M$-proper forcing poset in `M` whose generic extensions $M[G]$ model $(\mathfrak{c} = \aleph_2) + \mathrm{MA}$ and contain an internal Dow compactum.
- `ZFClass.exists_countable_ma_continuum_aleph_two_dowCompactum`: countable transitive $\mathrm{ZFC}$ model realization obtained under standard Lean axioms by reflecting $L$ to a countable transitive elementary submodel modeling $\mathrm{ZFC} + \mathrm{GCH}$ and taking a generic filter via countable Rasiowa–Sikorski.

**Megatheorems (literature results taken as axioms)**

- `dow_exists_ma_continuum_aleph_two_dowCompactum` — Dow's Relative Consistency of a Dow Compactum [Dow 2016]

**Main declarations**

- `ZFClass.IsModelTopology`, `ZFClass.IsModelCompactSub`, `ZFClass.IsModelCompact`, `ZFClass.IsModelHausdorff`, `ZFClass.IsModelCountablyTight`, `ZFClass.IsModelFirstCountableAt`, `ZFClass.IsModelFirstCountable`, `ZFClass.IsModelOmegaOneFree`, `ZFClass.IsModelDenseSubspace`, `ZFClass.IsModelFirstCountableSubspace`, `ZFClass.IsModelInitiallyOmegaOneCompactSubspace`, `ZFClass.IsModelDowCompactum`.
- `ZFClass.modelInterIn`, `ZFClass.modelInterIn_def`, `ZFClass.mem_modelInterIn_iff`, `ZFClass.modelInterIn_empty`, `ZFClass.modelInterIn_insert`, `ZFClass.IsZFModel.modelInterIn_mem_of_isModelFinite`, `ZFClass.isDef_disjoint`, `ZFClass.IsZFModel.isModelCompactSub_of_compl_open`, `ZFClass.IsZFModel.exists_disjoint_open_point_compact`, `ZFClass.IsZFModel.exists_open_closure_subset_of_compact_hausdorff`, `ZFClass.IsZFModel.isModelFirstCountableAt_of_dense_subspace`.
- `ZFClass.isModelTopology_singleton_univ_base`, `ZFClass.not_isZFCModel_empty_and_genericExtension_sharpness`.
- `ZFClass.dow_exists_ma_continuum_aleph_two_dowCompactum`, `ZFClass.exists_countable_ma_continuum_aleph_two_dowCompactum`.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Dow 2016](https://doi.org/10.1016/j.topol.2015.10.016), *Generalized side-conditions and Moore–Mrówka*


### $\omega_1$-Free Spaces, Initial $\omega_1$-Compactness, and Sequential Cardinality Bounds

`PaperLib.Topology.Cardinal.OmegaOneFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/OmegaOneFree.lean) · 50 public theorems · 4 definitions · 1,002 lines

This module develops reusable cardinal-topological infrastructure on countable ordinals `(Ordinal.omega 1 : Ordinal.{v}).ToType`, converging $\omega_1$-sequences, $\omega_1$-free spaces, initial $\omega_1$-compactness, local character in compact Hausdorff spaces, and sequential closure cardinality bounds under standard Lean axioms:

1. **Universe-polymorphic countable-ordinal API**: the canonical order isomorphism `Ordinal.omegaOneToTypeOrderIso.{v, w}` between `(Ordinal.omega 1 : Ordinal.{v}).ToType` and `(Ordinal.omega 1 : Ordinal.{w}).ToType`, countable initial segments and strict upper bounds for countable subsets, cofinal strictly monotone enumerations of uncountable subsets, and the order successor `Ordinal.omegaOneSucc`.
2. **Converging $\omega_1$-sequences and $\omega_1$-free spaces**: injectivity of free sequences on linear orders (`TopologicalSpace.IsFreeSequence.injective`), open-neighborhood and regular closure characterizations of $\omega_1$-convergence (`TopologicalSpace.tendsto_omegaOne_nhds_iff`, `TopologicalSpace.tendsto_omegaOne_nhds_iff_closure`), $\omega_1$-free spaces (`TopologicalSpace.IsOmegaOneFree`), embedding and homeomorphism invariance, cofinal injective extraction in $T_1$ spaces (`TopologicalSpace.exists_strictMono_injective_tendsto_omegaOne`, `TopologicalSpace.isOmegaOneFree_iff_eventually_eq`), first-countability obstructions (`TopologicalSpace.IsOmegaOneFree.of_firstCountableTopology`), and positive and negative witnesses on $\mathbb{R}$ and `OnePoint`.
3. **Initial $\omega_1$-compactness and local character**: initial $\omega_1$-compactness (`TopologicalSpace.IsInitiallyOmegaOneCompact`), countable compactness, decreasing $\omega_1$-intersections of nonempty closed sets, complete accumulation points of $\omega_1$-sequences, local character transfer from dense subspaces in regular spaces, equivalence of countable character and countable pseudocharacter in compact Hausdorff spaces, and the continuum cardinality bound `#X ≤ 𝔠` for separable sequential Hausdorff spaces (`TopologicalSpace.card_le_continuum_of_sequentialSpace`).

**Main declarations**

- `Ordinal.omegaOneToTypeOrderIso`, `Ordinal.nonempty_omegaOneToType`, `Ordinal.mk_omegaOneToType`, `Ordinal.countable_Iio_omegaOneToType`, `Ordinal.countable_Iic_omegaOneToType`, `Ordinal.exists_gt_of_countable_omegaOneToType`, `Ordinal.countable_iff_bddAbove_omegaOneToType`, `Ordinal.not_countable_Ici_omegaOneToType`, `Ordinal.omegaOneSucc`, `Ordinal.exists_strictMono_omegaOneToType_of_not_countable`, `Ordinal.tendsto_atTop_of_strictMono_omegaOneToType`
- `TopologicalSpace.IsFreeSequence.injective`, `TopologicalSpace.IsFreeSequence.comp_strictMono`, `TopologicalSpace.tendsto_omegaOne_nhds_iff`, `TopologicalSpace.tendsto_omegaOne_nhds_iff_closure`, `TopologicalSpace.iInter_closure_Ici_eq_singleton_of_tendsto_omegaOne`
- `TopologicalSpace.IsOmegaOneFree`, `TopologicalSpace.isOmegaOneFree_iff_univ`, `Topology.IsEmbedding.isOmegaOneFree`, `Homeomorph.isOmegaOneFree_iff`, `TopologicalSpace.isOmegaOneFree_subtype`, `TopologicalSpace.exists_strictMono_injective_tendsto_omegaOne`, `TopologicalSpace.isOmegaOneFree_iff_eventually_eq`, `TopologicalSpace.IsOmegaOneFree.of_firstCountableTopology`, `TopologicalSpace.isOmegaOneFree_real`, `TopologicalSpace.not_isOmegaOneFree_onePoint_omegaOne`
- `TopologicalSpace.IsInitiallyOmegaOneCompact`, `TopologicalSpace.isInitiallyOmegaOneCompact_iff_omegaOne`, `TopologicalSpace.isInitiallyOmegaOneCompact_iff_isOpenCover`, `TopologicalSpace.IsInitiallyOmegaOneCompact.countablyCompactSpace`, `TopologicalSpace.IsInitiallyOmegaOneCompact.nonempty_iInter_of_antitone_isClosed`, `TopologicalSpace.IsInitiallyOmegaOneCompact.exists_uncountable_nhds_omegaOne`, `TopologicalSpace.isCountablyGenerated_nhds_of_dense_subtype`, `TopologicalSpace.isCountablyGenerated_nhds_iff_exists_isOpen_iInter_eq_singleton`, `TopologicalSpace.card_closure_le_continuum_of_sequentialSpace`, `TopologicalSpace.card_le_continuum_of_sequentialSpace`

**Sources**: [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*; [Juhász & Szentmiklóssy 1992](https://doi.org/10.1090/s0002-9939-1992-1137223-8), *Convergent Free Sequences in Compact Spaces*; [Stephenson 1984](https://doi.org/10.1016/b978-0-444-86580-9.50016-1), *Initially κ-Compact and Related Spaces*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### The Hewitt–Marczewski–Pondiczery Theorem

`PaperLib.Topology.Cardinal.Pondiczery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Pondiczery.lean) · 9 public theorems · 1 definitions · 218 lines

This module proves the **Hewitt–Marczewski–Pondiczery theorem** and its converse on the separability of topological product spaces:

1. For every index type `ι` with `#ι ≤ Cardinal.continuum`, the discrete natural-number power `ι → ℕ` is separable (`TopologicalSpace.separableSpace_pi_nat_of_card_le_continuum`), proved by embedding `ι` into `ℝ` and encoding finite families of pairwise disjoint rational open intervals with prescribed values in `ℕ`.
2. Any product `∀ i, X i` of separable topological spaces indexed by `#ι ≤ Cardinal.continuum` is separable (`TopologicalSpace.separableSpace_pi_of_card_le_continuum`), with specializations to `#ι = Cardinal.continuum`, constant-fiber powers `ι → Y`, `ℝ → Y`, and `ℝ → ℝ`.
3. Conversely, if `∀ i, X i` is separable and every factor `X i` is a nontrivial Hausdorff space, then `#ι ≤ Cardinal.continuum` (`TopologicalSpace.card_le_continuum_of_separableSpace_pi`), yielding the exact characterization `TopologicalSpace.separableSpace_pi_iff_card_le_continuum` and the concrete sharpness witness `TopologicalSpace.not_separableSpace_set_real_fun_bool` on `Set ℝ → Bool`.

**Main declarations**

- `TopologicalSpace.separableSpace_pi_nat_of_card_le_continuum`: `SeparableSpace (ι → ℕ)` whenever `#ι ≤ Cardinal.continuum`.
- `TopologicalSpace.separableSpace_pi_of_card_le_continuum`: the Hewitt–Marczewski–Pondiczery theorem for arbitrary products of separable spaces over index types with `#ι ≤ Cardinal.continuum`.
- `TopologicalSpace.separableSpace_pi_of_card_eq_continuum`: specialization of the Hewitt–Marczewski–Pondiczery theorem to `#ι = Cardinal.continuum`.
- `TopologicalSpace.separableSpace_fun_of_card_le_continuum`: separability of function powers `ι → Y` for separable `Y` and `#ι ≤ Cardinal.continuum`.
- `TopologicalSpace.separableSpace_fun_real`, `TopologicalSpace.separableSpace_real_fun_real`: separability of `ℝ → Y` (for separable `Y`) and `ℝ → ℝ`.
- `TopologicalSpace.card_le_continuum_of_separableSpace_pi`: converse bound `#ι ≤ Cardinal.continuum` for separable products of nontrivial Hausdorff spaces.
- `TopologicalSpace.separableSpace_pi_iff_card_le_continuum`: exact equivalence `SeparableSpace (∀ i, X i) ↔ #ι ≤ Cardinal.continuum` for nontrivial separable Hausdorff factors.
- `TopologicalSpace.not_separableSpace_set_real_fun_bool`: sharpness witness `¬ SeparableSpace (Set ℝ → Bool)`.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Pondiczery 1944](https://doi.org/10.1215/s0012-7094-44-01171-3), *Power problems in abstract spaces*; [Hewitt 1946](https://doi.org/10.1090/s0002-9904-1946-08613-9), *A remark on density characters*; [Marczewski 1947](https://doi.org/10.4064/fm-34-1-278-287), *On a problem of S. Ulam concerning Cartesian products*


### The Suslin Property of Arbitrary Cartesian Products

`PaperLib.Topology.Cardinal.ProductSuslin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ProductSuslin.lean) · 18 public theorems · 0 definitions · 356 lines

This module establishes the countable-cellular-family characterization of the Suslin property `TopologicalSpace.HasSuslinProperty` ($c(X) \le \aleph_0$), deduces the Suslin property for separable topological spaces, and proves the **Marczewski–Kunen Product Cellularity Criterion** (Kunen, *Set Theory*, Theorem II.1.9) and **Marczewski's Product Suslin Theorem** via Shanin's indexed uncountable $\Delta$-system lemma (`Finset.exists_uncountable_pairwise_inter_eq`):

1. **Separability and cellular families**: a space satisfies `TopologicalSpace.HasSuslinProperty` if and only if every cellular family in $X$ is countable, and every separable space satisfies `TopologicalSpace.HasSuslinProperty`.
2. **Marczewski–Kunen finite-subproduct reduction**: an arbitrary Tychonoff product $\prod_{i \in \iota} Z_i$ satisfies `TopologicalSpace.HasSuslinProperty` whenever every finite subproduct $\prod_{i \in s} Z_i$ ($s \subseteq \iota$ finite) does; when every factor $Z_i$ is nonempty, the converse holds for both individual factors and finite subproducts.
3. **Marczewski's arbitrary-product theorem**: any Tychonoff product $\prod_{i \in \iota} Z_i$ of separable topological spaces satisfies `TopologicalSpace.HasSuslinProperty`.
4. **Sharpness and nontriviality witnesses**: every real power $I \to \mathbb{R}$ satisfies `TopologicalSpace.HasSuslinProperty`, including $\mathbb{R} \to \mathbb{R}$ (which fails first and second countability) and $\mathcal{P}(\mathcal{P}(\mathbb{N})) \to \mathbb{R}$ (which fails separability under standard Lean axioms); conversely, discrete spaces satisfy `TopologicalSpace.HasSuslinProperty` if and only if they are countable, so any product of nonempty spaces containing an uncountable discrete factor (such as $\mathcal{P}(\mathbb{N})$ with the discrete topology $\bot$) fails `TopologicalSpace.HasSuslinProperty`.

**Main declarations**

- `TopologicalSpace.hasSuslinProperty_iff_forall_isCellularFamily_countable`, `TopologicalSpace.HasSuslinProperty.countable_of_isCellularFamily`, `TopologicalSpace.HasSuslinProperty.of_separableSpace`: countable-cellular characterization of $c(X) \le \aleph_0$ and separability sufficiency.
- `TopologicalSpace.HasSuslinProperty.pi_of_forall_finset`, `TopologicalSpace.HasSuslinProperty.of_pi`, `TopologicalSpace.hasSuslinProperty_pi_iff_forall_finset`: the Marczewski–Kunen product cellularity criterion reducing arbitrary Tychonoff products to finite subproducts.
- `TopologicalSpace.HasSuslinProperty.pi_of_separableSpace`: Marczewski's theorem that arbitrary products of separable spaces satisfy the Suslin property.
- `TopologicalSpace.hasSuslinProperty_iff_countable_of_discreteTopology`, `TopologicalSpace.not_hasSuslinProperty_of_discreteTopology_of_not_countable`, `TopologicalSpace.not_hasSuslinProperty_pi_of_discreteTopology_of_not_countable`: discrete-space characterization and uncountable-discrete-factor refutation on products.
- `TopologicalSpace.hasSuslinProperty_pi_real`, `TopologicalSpace.hasSuslinProperty_real_pi_real`, `TopologicalSpace.not_firstCountableTopology_real_pi_real`, `TopologicalSpace.not_secondCountableTopology_real_pi_real`, `TopologicalSpace.hasSuslinProperty_set_set_nat_pi_real`, `TopologicalSpace.not_separableSpace_set_set_nat_pi_real`, `TopologicalSpace.not_hasSuslinProperty_bot_set_nat`, `TopologicalSpace.not_hasSuslinProperty_nat_pi_bot_set_nat`: positive and negative sharpness witnesses on $\mathbb{R}^{\mathbb{R}}$, $\mathbb{R}^{\mathcal{P}(\mathcal{P}(\mathbb{N}))}$, and discrete $\mathcal{P}(\mathbb{N})$ powers.

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory: An Introduction to Independence Proofs*; Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Marczewski 1947](https://doi.org/10.4064/fm-34-1-278-287), *On a problem of S. Ulam concerning Cartesian products*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Cardinal Invariants of Products and One-Point Compactifications

`PaperLib.Topology.Cardinal.ProductWeightCellularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ProductWeightCellularity.lean) · 78 public theorems · 8 definitions · 862 lines

This module develops global topological cardinal invariants—the $\pi$-weight $\pi w(X)$ (`TopologicalSpace.piWeight`), topological weight $w(X)$ (`TopologicalSpace.topologicalWeight`), topological density $d(X)$ (`TopologicalSpace.topologicalDensity`), cellularity $c(X)$ (`TopologicalSpace.cellularity`), and the strict cellularity bound $\hat{c}(X)$ (`TopologicalSpace.cellularityHat`)—on arbitrary real powers $S \to \mathbb{R}$, countable powers $\mathbb{N} \to X$, finite powers $\mathrm{Fin}\,n \to X$, and Alexandroff one-point compactifications `OnePoint α`, together with canonical product homeomorphisms, diagonal embeddings, and infinite tail projections.

**Main declarations**

- `TopologicalSpace.listNatPiCylinder`, `TopologicalSpace.finNatPiCylinder`, `TopologicalSpace.listRealCylinder`: finite-list and prefix cylinder subsets in $\mathbb{N} \to X$ and $S \to \mathbb{R}$.
- `TopologicalSpace.topologicalWeight_le_of_isEmbedding`, `TopologicalSpace.topologicalWeight_pi_real_le_max_aleph0`: embedding monotonicity of topological weight and the product bound $w(S \to \mathbb{R}) \le \max(\aleph_0, \#S)$.
- `TopologicalSpace.aleph0_le_topologicalDensity`, `TopologicalSpace.aleph0_le_piWeight`, `TopologicalSpace.piWeight_le_aleph0_of_secondCountableTopology`, `TopologicalSpace.hasSigmaDisjointPiBase_of_piWeight_le_aleph0`: infinite $T_1$ lower bounds and countable $\pi$-weight criteria for $\sigma$-disjoint $\pi$-bases.
- `TopologicalSpace.piWeight_le_of_continuous_isOpenMap_surjective`, `TopologicalSpace.piWeight_le_piWeight_fun_nat`, `TopologicalSpace.piWeight_fun_nat_le_max_aleph0`, `TopologicalSpace.piWeight_fun_nat_eq_of_aleph0_le`, `TopologicalSpace.piWeight_fun_nat_eq`, `TopologicalSpace.piWeight_fun_nat_eq_of_subsingleton`: behavior of $\pi$-weight under continuous open surjections and on countable powers $\mathbb{N} \to X$.
- `TopologicalSpace.card_lt_cellularityHat_of_isCellularFamily`, `TopologicalSpace.cellularityHat_le_cellularityHat_fun_nat`, `TopologicalSpace.cellularityHat_prod_le_cellularityHat_fun_nat`, `TopologicalSpace.mk_lt_cellularityHat_onePoint`, `TopologicalSpace.piWeight_onePoint_of_infinite`: structural bounds on $\hat{c}(X)$ and exact cardinal invariants of `OnePoint α` for discrete spaces $\alpha$.
- `TopologicalSpace.exists_member_card_gt_of_hasSigmaDisjointPiBase_of_lt_piWeight`, `TopologicalSpace.exists_member_card_ge_of_hasSigmaDisjointPiBase_of_lt_piWeight`, `TopologicalSpace.exists_member_card_ge_of_hasSigmaDisjointPiBase_of_lt_cof`, `TopologicalSpace.separableSpace_of_hasSigmaDisjointPiBase_of_cellularity_le_aleph0`, `TopologicalSpace.HasSuslinProperty.separableSpace_of_hasSigmaDisjointPiBase`: cofinality bounds for countable unions forming a $\pi$-base of $\mathbb{N} \to X$, and separability of Suslin spaces admitting a $\sigma$-disjoint $\pi$-base.
- `TopologicalSpace.natConsHomeomorph`, `TopologicalSpace.natPairEmb`, `TopologicalSpace.infiniteTailCompl`, `TopologicalSpace.infiniteTailSeq`, `TopologicalSpace.infiniteTailProj`, `TopologicalSpace.isEmbedding_const_pi`: head-tail splitting homeomorphism, diagonal embeddings, and continuous open surjective tail projections on infinite products.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Hereditary Cardinal Invariants, Separated Sequences, and Erdős–Rado

`PaperLib.Topology.Cardinal.SeparatedSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/SeparatedSeq.lean) · 38 public theorems · 3 definitions · 853 lines

This module develops embedding and homeomorphism monotonicity for $hd(X)$, $l(X)$, $hl(X)$, and $nw(X)$; the Hajnal–Juhász separated-sequence characterizations of $hd(X)$ and $hl(X)$ together with the separation-free bounds $s(X) \le hd(X)$ and $s(X) \le hl(X)$; union subadditivity of $s$, $hd$, and $hl$ and the countable-power formula $hd(\mathbb{N} \to Z) = \sup_{n \in \mathbb{N}} hd(\mathrm{Fin}\,n \to Z)$ for nonempty $T_1$ spaces; the two-color Erdős–Rado pair partition theorem `Cardinal.erdos_rado_pair_two`; and concrete evaluations and counterexamples on $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.hereditaryDensity_le_iff`, `TopologicalSpace.hereditaryLindelofDegree_le_iff`, `Topology.IsEmbedding.hereditaryDensity_le`, `Topology.IsEmbedding.hereditaryLindelofDegree_le`, `Homeomorph.lindelofDegree_eq`, `Homeomorph.hereditaryDensity_eq`, `Homeomorph.hereditaryLindelofDegree_eq`, `Homeomorph.networkWeight_eq`: embedding, homeomorphism, subspace, and weight APIs for $hd$, $l$, $hl$, and $nw$.
- `TopologicalSpace.topologicalSpread_le_hereditaryDensity`, `TopologicalSpace.topologicalSpread_le_hereditaryLindelofDegree`, `TopologicalSpace.card_le_hereditaryDensity_of_isLeftSeparatedSeq`, `TopologicalSpace.card_le_hereditaryLindelofDegree_of_isRightSeparatedSeq`, `TopologicalSpace.card_le_hereditaryLindelofDegree_of_isRightSeparatedSpace`, `TopologicalSpace.hereditaryDensity_eq_sSup_leftSeparatedSeq`, `TopologicalSpace.hereditaryLindelofDegree_eq_sSup_rightSeparatedSeq`: Hajnal–Juhász separated-sequence characterizations of $hd$ and $hl$ and spread bounds.
- `TopologicalSpace.topologicalSpread_iUnion_le`, `TopologicalSpace.hereditaryDensity_iUnion_le`, `TopologicalSpace.hereditaryLindelofDegree_iUnion_le`, `TopologicalSpace.hereditaryDensity_fun_nat_eq_iSup_fin`: union subadditivity and countable-power hereditary density.
- `Cardinal.erdos_rado_pair_two`, `TopologicalSpace.hereditaryDensity_real`, `TopologicalSpace.hereditaryLindelofDegree_real`, `TopologicalSpace.not_isRightSeparatedSpace_real`: Erdős–Rado pair partition theorem and concrete witnesses on $\mathbb{R}$.

**Sources**: [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; Engelking 1989, *General Topology*; [Hajnal & Juhász 1967](https://doi.org/10.1016/s1385-7258(67)50048-3), *Discrete Subspaces of Topological Spaces*; [Hajnal & Juhász 1969](https://doi.org/10.1016/1385-7258(69)90022-5), *Discrete subspaces of topological spaces, II*; [Erdős & Rado 1956](https://doi.org/10.1090/s0002-9904-1956-10036-0), *A partition calculus in set theory*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Subset $\pi$-Bases and Subset $\pi$-Character

`PaperLib.Topology.Cardinal.SetPiCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/SetPiCharacter.lean) · 30 public theorems · 2 definitions · 700 lines

Flags: 1 formalization caveat

This module develops subset $\pi$-bases (`TopologicalSpace.IsSetPiBase`) and the subset $\pi$-character $\pi\chi(F, X)$ (`TopologicalSpace.setPiCharacter`) of a subset $F \subseteq X$ in a topological space $X$ under standard Lean axioms, proves monotonicity under subset inclusion, invariance under homeomorphisms, and bounds along continuous closed surjections and irreducible continuous surjections, establishes the compact-Hausdorff $G_\lambda$-avoidance implication and Mednikov's $G_\lambda$-avoidance characterization on Cartesian products of first-countable compact Hausdorff spaces, and provides sharpness and evaluation witnesses on Alexandroff one-point compactifications, Cantor cubes $A \to \mathrm{Bool}$, and the middle-thirds Cantor set.

**Main declarations**

- `TopologicalSpace.IsSetPiBase`, `TopologicalSpace.isSetPiBase_def`, `TopologicalSpace.isSetPiBase_iff`, `TopologicalSpace.IsSetPiBase.isOpen`, `TopologicalSpace.IsSetPiBase.nonempty`, `TopologicalSpace.IsSetPiBase.exists_subset`, `TopologicalSpace.IsSetPiBase.mono_set`, `TopologicalSpace.not_isSetPiBase_empty`, `TopologicalSpace.isSetPiBase_image_homeomorph`, `TopologicalSpace.isSetPiBase_image_homeomorph_iff`: subset $\pi$-bases and their basic API.
- `TopologicalSpace.setPiCharacter`, `TopologicalSpace.setPiCharacter_def`, `TopologicalSpace.bddBelow_setPiCharacter_set`, `TopologicalSpace.nonempty_setPiCharacter_set`, `TopologicalSpace.setPiCharacter_empty`, `TopologicalSpace.setPiCharacter_le_of_isSetPiBase`, `TopologicalSpace.exists_isSetPiBase_card_eq_setPiCharacter`, `TopologicalSpace.le_setPiCharacter_iff`, `TopologicalSpace.setPiCharacter_lt_iff`, `TopologicalSpace.setPiCharacter_le_of_subset`, `TopologicalSpace.setPiCharacter_image_homeomorph`: subset $\pi$-character, order characterizations, and homeomorphism invariance.
- `TopologicalSpace.setPiCharacter_singleton_le_pointCharacter`, `TopologicalSpace.setPiCharacter_preimage_singleton_le_pointCharacter`, `TopologicalSpace.setPiCharacter_image_le_of_isIrreducibleMap`: bounds by point character and behavior under closed surjections and irreducible maps.
- `TopologicalSpace.aleph0_le_setPiCharacter_iff_interior_eq_empty`, `TopologicalSpace.aleph0_le_setPiCharacter_iff`, `TopologicalSpace.not_sInter_subset_of_le_setPiCharacter`, `TopologicalSpace.le_setPiCharacter_pi_iff`: $G_\lambda$-avoidance for general $T_1$ spaces at $\aleph_0$, general compact Hausdorff spaces at arbitrary infinite cardinals, and Mednikov's characterization on products of first-countable compact Hausdorff spaces.
- `TopologicalSpace.setPiCharacter_infty_onePoint`, `TopologicalSpace.not_sInter_subset_infty_onePoint`, `TopologicalSpace.setPiCharacter_singleton_cantorCube`, `TopologicalSpace.setPiCharacter_singleton_cantorSet`: concrete evaluations and sharpness witnesses on Alexandroff one-point compactifications, Cantor cubes, and the Cantor set.

**Sources**: [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### S-Spaces, Strong S-Spaces, and Alexandroff's Double-Arrow Split Interval

`PaperLib.Topology.Cardinal.SplitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/SplitInterval.lean) · 50 public theorems · 7 definitions · 647 lines

This module introduces regular $S$-spaces (`TopologicalSpace.IsSSpace`) and strong $S$-spaces (`TopologicalSpace.IsStrongSSpace`), establishes their transfer across embeddings and homeomorphisms and the non-existence of metrizable $S$-spaces (including $\mathbb{R}$), and constructs Alexandroff's double-arrow split interval (`TopologicalSpace.SplitInterval`) as $[0, 1] \times_{\mathrm{lex}} \mathrm{Bool}$ with its complete linear order and order topology, evaluating $hd(S) = hl(S) = s(S) = \aleph_0$, $w(S) = \mathfrak{c}$, $s(S \times S) = \mathfrak{c}$, non-metrizability, and `¬ IsSSpace SplitInterval`.

**Main declarations**

- `TopologicalSpace.IsSSpace`, `TopologicalSpace.IsStrongSSpace`, `TopologicalSpace.IsStrongSSpace.isSSpace`: regular and strong $S$-spaces with unfolding APIs.
- `Homeomorph.isSSpace_iff`, `Homeomorph.isStrongSSpace_iff`: homeomorphism invariance of $S$-spaces and strong $S$-spaces.
- `TopologicalSpace.not_isSSpace_of_metrizableSpace`, `TopologicalSpace.not_isStrongSSpace_of_metrizableSpace`, `TopologicalSpace.not_isSSpace_real`, `TopologicalSpace.not_isStrongSSpace_real`: non-metrizability of $S$-spaces and $\mathbb{R}$ witnesses.
- `TopologicalSpace.SplitInterval`, `TopologicalSpace.SplitInterval.mk`, `TopologicalSpace.SplitInterval.coord`, `TopologicalSpace.SplitInterval.side`, `TopologicalSpace.SplitInterval.flipHomeomorph`, `TopologicalSpace.SplitInterval.mk_eq_continuum`, `TopologicalSpace.SplitInterval.isClopen_Iic_false`, `TopologicalSpace.SplitInterval.isClopen_Ici_true`, `TopologicalSpace.SplitInterval.hereditaryDensity_eq_aleph0`, `TopologicalSpace.SplitInterval.hereditaryLindelofDegree_eq_aleph0`, `TopologicalSpace.SplitInterval.topologicalSpread_eq_aleph0`, `TopologicalSpace.SplitInterval.topologicalWeight_eq_continuum`, `TopologicalSpace.SplitInterval.not_metrizableSpace`, `TopologicalSpace.SplitInterval.topologicalSpread_prod_self`, `TopologicalSpace.SplitInterval.not_isSSpace`: Alexandroff's split interval, complete linear order, order-reversing involution, and invariants.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Roitman 1984](https://doi.org/10.1016/b978-0-444-86580-9.50010-0), *Basic S and L*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Topological Spread, Topological Independence, and Separated Sequences

`PaperLib.Topology.Cardinal.Spread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Spread.lean) · 55 public theorems · 5 definitions · 748 lines

Flags: 2 formalization caveats

This module defines the topological *spread* $s(X)$ (`PaperLib.TopologicalSpace.topologicalSpread`), the topological *independence* $\mathrm{ind}(X)$ (`PaperLib.TopologicalSpace.topologicalIndependence`), *right-separated* topological spaces (`PaperLib.TopologicalSpace.IsRightSeparatedSpace`), and *left-* and *right-separated* indexed sequences (`PaperLib.TopologicalSpace.IsLeftSeparatedSeq`, `PaperLib.TopologicalSpace.IsRightSeparatedSeq`).

**Main declarations**

- `PaperLib.TopologicalSpace.topologicalSpread`, `PaperLib.TopologicalSpace.topologicalSpread_le_iff`, `PaperLib.Topology.IsEmbedding.topologicalSpread_le`, `PaperLib.Homeomorph.topologicalSpread_eq`, `PaperLib.TopologicalSpace.cellularity_le_topologicalSpread`, `PaperLib.TopologicalSpace.aleph0_le_topologicalSpread`: the spread $s(X)$ of a topological space $X$ and its threshold, embedding, homeomorphism, cellularity, and infinite Hausdorff bounds.
- `PaperLib.TopologicalSpace.topologicalIndependence`, `PaperLib.TopologicalSpace.topologicalIndependence_le_iff`, `PaperLib.TopologicalSpace.topologicalIndependence_le_of_continuous_surjective`, `PaperLib.Homeomorph.topologicalIndependence_eq`, `PaperLib.TopologicalSpace.topologicalIndependence_le_topologicalSpread`: the topological independence $\mathrm{ind}(X)$ via continuous surjections onto Tychonoff cubes $[0, 1]^\kappa$ and the general inequality $\mathrm{ind}(X) \le s(X)$.
- `PaperLib.TopologicalSpace.IsRightSeparatedSpace`, `PaperLib.Homeomorph.isRightSeparatedSpace_iff`, `PaperLib.TopologicalSpace.isRightSeparatedSpace_iff_exists_isRightSeparatedSeq`, `PaperLib.TopologicalSpace.IsRightSeparatedSpace.exists_isOpen_singleton`, `PaperLib.TopologicalSpace.IsRightSeparatedSpace.of_discreteTopology`, `PaperLib.TopologicalSpace.IsRightSeparatedSpace.of_wellFoundedLT_orderTopology`, `PaperLib.TopologicalSpace.isRightSeparatedSpace_omega_add_one`, `PaperLib.TopologicalSpace.isRightSeparatedSpace_bool`, `PaperLib.TopologicalSpace.isRightSeparatedSpace_nat`, `PaperLib.TopologicalSpace.not_isRightSeparatedSpace_rat`: right-separated spaces over arbitrary ordinals, isolated-point obstruction, homeomorphism invariance, discrete and well-ordered LOTS criteria, and witnesses on `Bool`, $\mathbb{N}$, $\omega + 1$, and $\mathbb{Q}$.
- `PaperLib.TopologicalSpace.IsLeftSeparatedSeq`, `PaperLib.TopologicalSpace.IsRightSeparatedSeq`, `PaperLib.TopologicalSpace.isLeftSeparatedSeq_iff_notMem_closure_Iio`, `PaperLib.TopologicalSpace.isRightSeparatedSeq_iff_isLeftSeparatedSeq_ofDual`, `PaperLib.TopologicalSpace.IsLeftSeparatedSeq.injective`, `PaperLib.TopologicalSpace.IsRightSeparatedSeq.injective`, `PaperLib.Topology.IsInducing.isLeftSeparatedSeq_comp_iff`, `PaperLib.Topology.IsInducing.isRightSeparatedSeq_comp_iff`: left- and right-separated indexed sequences, closure and order-dual characterizations, injectivity on linear orders, pullback along strictly monotone and inducing maps, and witnesses on $\mathbb{N}$.

**Sources**: [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; Engelking 1989, *General Topology*; [Hajnal & Juhász 1967](https://doi.org/10.1016/s1385-7258(67)50048-3), *Discrete Subspaces of Topological Spaces*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Roitman 1984](https://doi.org/10.1016/b978-0-444-86580-9.50010-0), *Basic S and L*


### Topological Cardinal Characteristics, Tightness, and Lindelöf Invariants

`PaperLib.Topology.Cardinal.Tightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/Tightness.lean) · 82 public theorems · 13 definitions · 821 lines

Flags: 6 formalization caveats

This module develops set-family open covers (`Set.IsOpenCover`), open neighborhood systems (`TopologicalSpace.openNhds`), the global cardinal invariants network weight $nw(X)$ (`TopologicalSpace.networkWeight`), hereditary density $hd(X)$ (`TopologicalSpace.hereditaryDensity`), Lindelöf degree $l(X)$ (`TopologicalSpace.lindelofDegree`), and hereditary Lindelöf degree $hl(X)$ (`TopologicalSpace.hereditaryLindelofDegree`), together with local and global character $\chi$ (`TopologicalSpace.pointCharacter`, `TopologicalSpace.spaceCharacter`), pseudocharacter $\psi$ (`TopologicalSpace.pointPseudocharacter`, `TopologicalSpace.spacePseudocharacter`), and tightness $t$ (`TopologicalSpace.pointTightness`, `TopologicalSpace.topologicalTightness`).

**Main declarations**

- `Set.IsOpenCover`, `TopologicalSpace.openNhds`: open covers of a topological space by set families and open neighborhood systems at a point.
- `TopologicalSpace.networkWeight`, `TopologicalSpace.hereditaryDensity`, `TopologicalSpace.lindelofDegree`, `TopologicalSpace.hereditaryLindelofDegree`: global cardinal invariants $nw(X)$, $hd(X)$, $l(X)$, and $hl(X)$ with `BddBelow`, `BddAbove`, and `Nonempty` guards.
- `TopologicalSpace.pointCharacter`, `TopologicalSpace.spaceCharacter`, `TopologicalSpace.pointPseudocharacter`, `TopologicalSpace.spacePseudocharacter`, `TopologicalSpace.pointTightness`, `TopologicalSpace.topologicalTightness`, `TopologicalSpace.topologicalTightness_eq_iSup_pointTightness`: local and global character $\chi$, pseudocharacter $\psi$, and tightness $t$.
- `TopologicalSpace.networkWeight_le_topologicalWeight`, `TopologicalSpace.topologicalDensity_le_networkWeight`, `TopologicalSpace.hereditaryDensity_le_networkWeight`, `TopologicalSpace.cellularity_le_topologicalDensity`, `TopologicalSpace.HasSuslinProperty.of_topologicalDensity_le_aleph0`, `TopologicalSpace.lindelofDegree_le_networkWeight`, `TopologicalSpace.hereditaryLindelofDegree_le_networkWeight`, `TopologicalSpace.spacePseudocharacter_le_spaceCharacter`, `TopologicalSpace.spaceCharacter_le_topologicalWeight`, `TopologicalSpace.topologicalTightness_le_spaceCharacter`, `TopologicalSpace.isCountablyTight_iff_topologicalTightness_le_aleph0`: fundamental cardinal inequalities and the cardinal characterization of countable tightness.
- `TopologicalSpace.cocountableTopology`, `TopologicalSpace.not_isCountablyTightFor_cocountableTopology`, `TopologicalSpace.not_isCountablyTightFor_cocountableTopology_real`, `TopologicalSpace.isOpenCover_singleton_univ_real`, `TopologicalSpace.not_isOpenCover_singleton_Ioo_real`: cocountable counterexamples and nontrivial open-cover witnesses on $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Juhász 1971](https://openalex.org/W1531475572), *Cardinal functions in topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Sharp Cellularity Formulas, Product Weight Bounds, and Tychonoff Cube Embeddings

`PaperLib.Topology.Cardinal.TychonoffEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/TychonoffEmbedding.lean) · 21 public theorems · 3 definitions · 485 lines

This module establishes foundational cardinal-invariant and embedding theorems in general topology following Engelking and Juhász:

1. **Sharp cellularity `sSup` formula**: $\hat{c}(X) = \sup\{\mathrm{succ}(\#\mathcal{C}) \mid \mathcal{C} \text{ cellular}\}$ (`TopologicalSpace.cellularityHat_eq_sSup_succ`), $\hat{c}(X) \le \mathrm{succ}(c(X))$ (`TopologicalSpace.cellularityHat_le_succ_cellularity`), and attainment characterizations (`TopologicalSpace.cellularityHat_eq_succ_of_exists_isCellularFamily`, `TopologicalSpace.cellularityHat_eq_succ_iff_exists_isCellularFamily`).
2. **Infinite cellular families in infinite Hausdorff spaces**: every infinite $T_2$ space admits a countably infinite cellular family (`TopologicalSpace.exists_isCellularFamily_infinite_of_t2Space`), giving $\aleph_0 \le c(X)$ and $\aleph_0 < \hat{c}(X)$.
3. **Product weight bound for second-countable factors**: $w(\prod_{a \in A} L_a) \le \#A \cdot \aleph_0$ when $A$ is nonempty and $w(L_a) \le \aleph_0$ (`TopologicalSpace.topologicalWeight_pi_le_lift_mul_aleph0` and `TopologicalSpace.topologicalWeight_pi_le_mul_aleph0`).
4. **Tychonoff cube embedding**: every compact Hausdorff space $K$ embeds homeomorphically into a Tychonoff cube $[0, 1]^I$ with $\#I \le \max(\aleph_0, w(K))$ (`TopologicalSpace.exists_infinite_isEmbedding_pi_unitInterval_of_compact_t2` and `TopologicalSpace.exists_isEmbedding_pi_unitInterval_of_compact_t2`).
5. **Positive and sharpness witnesses**: exact values on `Fin 3` and $\mathbb{R}$, together with the infinite indiscrete space `WithTopology ℕ ⊤` showing that Hausdorffness is sharp for the existence of countably infinite cellular families.

**Main results**

- `TopologicalSpace.succ_card_le_cellularityHat_of_isCellularFamily`, `TopologicalSpace.cellularityHat_eq_sSup_succ`, `TopologicalSpace.cellularityHat_le_succ_cellularity`, `TopologicalSpace.cellularityHat_eq_succ_of_exists_isCellularFamily`, `TopologicalSpace.cellularityHat_eq_succ_iff_exists_isCellularFamily`: sharp cellularity supremum and attainment formulas.
- `TopologicalSpace.exists_isCellularFamily_infinite_of_t2Space`, `TopologicalSpace.aleph0_le_cellularity_of_t2Space`, `TopologicalSpace.aleph0_lt_cellularityHat_of_t2Space`, `TopologicalSpace.succ_aleph0_le_cellularityHat_of_t2Space`: countably infinite cellular families in infinite Hausdorff spaces.
- `TopologicalSpace.topologicalWeight_pi_le_lift_mul_aleph0`, `TopologicalSpace.topologicalWeight_pi_le_mul_aleph0`: product weight bound.
- `TopologicalSpace.exists_infinite_isEmbedding_pi_unitInterval_of_compact_t2`, `TopologicalSpace.exists_isEmbedding_pi_unitInterval_of_compact_t2`: Tychonoff cube embedding.
- `TopologicalSpace.cellularity_fin_three`, `TopologicalSpace.cellularityHat_fin_three`, `TopologicalSpace.cellularity_real`, `TopologicalSpace.cellularityHat_real`, `TopologicalSpace.not_t2Space_indiscreteNat`, `TopologicalSpace.cellularity_indiscreteNat`, `TopologicalSpace.cellularityHat_indiscreteNat`, `TopologicalSpace.not_exists_isCellularFamily_aleph0_indiscreteNat`: textbook witnesses.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Munkres 2000, *Topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*


### Weak Lindelöf Degree, Density Tightness, Cardinal Bridges, and Sorgenfrey Covers

`PaperLib.Topology.Cardinal.WeakLindelof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/WeakLindelof.lean) · 71 public theorems · 8 definitions · 1,288 lines

Flags: 2 formalization caveats

This module develops the *weak Lindelöf degree* $wl(X)$ (`TopologicalSpace.weakLindelofDegree`) and weakly Lindelöf spaces (`TopologicalSpace.IsWeaklyLindelof`), the *$\kappa$-closure* operator $[A]_\kappa$ (`TopologicalSpace.kappaClosure`), *$\kappa$-dense* subsets (`TopologicalSpace.IsKappaDense`), local and global *density tightness* $dt(x, X)$ and $dt(X)$ (`TopologicalSpace.pointDensityTightness`, `TopologicalSpace.densityTightness`), cardinal-invariant product, weight, subspace, surjection, and universe-polymorphic embedding and homeomorphism transfer bridges, the Lindelöf property of the Sorgenfrey line contrasted with the non-Lindelöf Sorgenfrey plane, and exact cardinal evaluations on $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.weakLindelofDegree`, `TopologicalSpace.IsWeaklyLindelof`, `TopologicalSpace.weakLindelofDegree_le_lindelofDegree`, `TopologicalSpace.weakLindelofDegree_le_cellularity`, `TopologicalSpace.weakLindelofDegree_le_of_continuous_surjective`, `Homeomorph.weakLindelofDegree_eq`, `Homeomorph.weakLindelofDegree_lift_eq`: weak Lindelöf degree $wl(X)$, weakly Lindelöf spaces, bounds by $l(X)$ and $c(X)$, and continuous-surjection and homeomorphism invariance.
- `TopologicalSpace.kappaClosure`, `TopologicalSpace.IsKappaDense`, `TopologicalSpace.pointDensityTightness`, `TopologicalSpace.densityTightness`, `TopologicalSpace.densityTightness_eq_iSup_pointDensityTightness`, `TopologicalSpace.densityTightness_le_topologicalTightness`, `TopologicalSpace.densityTightness_le_aleph0_of_firstCountableTopology`, `Homeomorph.densityTightness_eq`, `Homeomorph.densityTightness_lift_eq`: $\kappa$-closure, $\kappa$-density, local and global density tightness $dt$, supremum formula, tightness bound, and homeomorphism invariance.
- `TopologicalSpace.spaceCharacter_le_aleph0_iff_firstCountableTopology`, `TopologicalSpace.lindelofDegree_prod_compact_le`, `LindelofSpace.prod_of_compactSpace`, `TopologicalSpace.topologicalWeight_pi_le_max_aleph0`, `TopologicalSpace.lindelofDegree_isClosed_le`, `TopologicalSpace.lindelofDegree_le_of_continuous_surjective`: first-countability character equivalence, compact-factor product Lindelöf degree, product topological weight, and closed-subspace and continuous-surjection Lindelöf degree bounds.
- `Topology.IsEmbedding.topologicalSpread_lift_le`, `Topology.IsEmbedding.hereditaryDensity_lift_le`, `Topology.IsEmbedding.hereditaryLindelofDegree_lift_le`, `Homeomorph.lindelofDegree_lift_eq`, `Homeomorph.spaceCharacter_lift_eq`, `Homeomorph.spacePseudocharacter_lift_eq`, `Homeomorph.topologicalTightness_lift_eq`, `Homeomorph.cellularity_lift_eq`, `Homeomorph.topologicalSpread_lift_eq`, `Homeomorph.hereditaryDensity_lift_eq`, `Homeomorph.hereditaryLindelofDegree_lift_eq`: universe-polymorphic embedding monotonicity and homeomorphism invariance across `Type u` and `Type v`.
- `TopologicalSpace.SorgenfreyLine.lindelofSpace`, `TopologicalSpace.SorgenfreyLine.lindelofDegree_eq`, `TopologicalSpace.SorgenfreyLine.not_lindelofSpace_prod_self`, `TopologicalSpace.SorgenfreyLine.aleph0_lt_lindelofDegree_prod_self`, `TopologicalSpace.weakLindelofDegree_real`, `TopologicalSpace.densityTightness_real`: Lindelöf properties of the Sorgenfrey line and Sorgenfrey plane, and exact evaluations on $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


