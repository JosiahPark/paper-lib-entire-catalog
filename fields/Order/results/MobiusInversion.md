# Mobius Inversion

Area `PaperLib.Order.MobiusInversion` of DeepMind's PaperLib: 15 modules, 881 public theorems, 198 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CrapoComplement` | 50 | Crapo's Complementation Theorem and Modular–Distributive Möbius Dichotomies |
| `DifferentialPoset/Basic` | 75 | Stanley's Differential Posets, Distributive Lattices, Products, and Young's Lattice |
| `DifferentialPoset/FinLowerSet` | 144 | Finite Lower Sets and Stanley's Fundamental Theorem for Finitary Distributive Lattices |
| `DifferentialPoset/GrowthDiagram` | 61 | Biweighted Dual Graded Graphs, R-Correspondences, and Fomin's Growth Diagrams |
| `DifferentialPoset/GrowthDiagramDuality` | 17 | Inversion Duality, Extended Transpose Duality, and RSK Growth Witness |
| `GaloisConnection` | 33 | Rota's Galois Connection Theorem and Closure-Operator Möbius Reduction |
| `Inversion` | 75 | Scalar Functoriality, Diagonal Invertibility, Convex Localization, and Unbounded Möbius Transforms |
| `MaximalChainBound` | 31 | Endpoint-Inclusive Strict Chains, Auxiliary-Function Möbius Recurrence, and Ziegler's Bound |
| `MoebiusAlgebra` | 114 | Möbius Algebras and Orthogonal-Idempotent Decompositions of Lowly Finite Posets |
| `RLabeling` | 47 | R-Labelings and Björner's Möbius Theorem |
| `RLabelingNumerator` | 14 | Signed R-Labeling Expansion of the Coarse Flag Poincaré Numerator |
| `Radical` | 115 | Matrix Units, Jacobson Radical, Commutators, Corners, and Idempotent Diagonalization |
| `RotaIncidenceCrosscut` | 19 | Rota's Theory of Möbius Functions: Incidence Algebras, Philip Hall, Weisner, and Crosscut |
| `SubsetInclusion` | 34 | Subset-Inclusion Möbius Inversion, Iterated Difference Operators, and Hit--Miss Measures |
| `ZetaPolynomial` | 52 | Poset Constructions, Exponent-Lattice Möbius Bridges, and Stanley's Zeta Polynomials |

### Crapo's Complementation Theorem and Modular–Distributive Möbius Dichotomies

`PaperLib.Order.MobiusInversion.CrapoComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/CrapoComplement.lean) · 50 public theorems · 10 definitions · 911 lines

This module formalizes relative complement sets, restricted Weisner cancellation, Crapo's complementation theorem, vanishing of the Möbius function on non-complemented intervals, antichain and modular diagonal reductions, Rota's distributive-lattice Möbius dichotomy, and sharpness witnesses on the five-element non-modular pentagon lattice $N_5$ and modular diamond lattice $M_3$:

1. **Relative complements (`Finset.relComplFinset`) and relative atoms (`Finset.relAtomFinset`)**: symmetry, endpoint and off-interval evaluations, `IsCompl` characterization in bounded lattices, covering characterization, `OrderDual` transport, and `OrderIso` invariance.
2. **Restricted Weisner cancellation and Crapo's complementation theorem**: lower and upper restricted Weisner identities and interval/bounded Crapo double-sum formulas over any `[Ring 𝕜]`.
3. **Non-complemented vanishing and antichain–modular diagonal reduction**: vanishing of $\mu$ and `eulerChar` without complements, antichain diagonal collapse, and modularity of relative complement antichains.
4. **Rota's distributive-lattice Möbius dichotomy**: complement uniqueness (`≤ 1`), closed formula $\mu(u, v) = (-1)^{|\mathrm{Atoms}(u, v)|}$ on relatively complemented intervals (else $0$), integer trichotomy $\{-1, 0, 1\}$, and sharp non-vanishing biconditional over $\mathbb{Z}$.
5. **Sharpness witnesses (`Order.CrapoPentagon`, `Order.CrapoDiamond`)**: non-antichain complements and failure of the modular diagonal formula on $N_5$, and non-unique complements with $\mu_{\mathbb{Z}}(\bot, \top) = 2 \notin \{-1, 0, 1\}$ on $M_3$.

**Main declarations**

- `Finset.relComplFinset`, `Finset.mem_relComplFinset`, `Finset.mem_relComplFinset_comm`, `Finset.relComplFinset_self_left`, `Finset.relComplFinset_self_right`, `Finset.mem_relComplFinset_bot_top`, `Finset.relComplFinset_toDual`, `OrderIso.map_relComplFinset`
- `Finset.relAtomFinset`, `Finset.mem_relAtomFinset`, `Finset.relAtomFinset_self`, `OrderIso.map_relAtomFinset`
- `IncidenceAlgebra.sum_Icc_filter_sup_eq_mu_of_lt_inf`, `IncidenceAlgebra.sum_Icc_filter_inf_eq_mu_of_sup_lt`, `IncidenceAlgebra.mu_eq_sum_relComplFinset`, `IncidenceAlgebra.mu_bot_top_eq_sum_relComplFinset`, `IncidenceAlgebra.eulerChar_eq_sum_relComplFinset`
- `IncidenceAlgebra.mu_eq_zero_of_relComplFinset_eq_empty`, `IncidenceAlgebra.eulerChar_eq_zero_of_not_complementedLattice`, `IncidenceAlgebra.complementedLattice_of_eulerChar_ne_zero`, `IncidenceAlgebra.mu_eq_sum_relComplFinset_of_isAntichain`, `Finset.isAntichain_relComplFinset`, `IncidenceAlgebra.mu_eq_sum_relComplFinset_of_isModularLattice`, `IncidenceAlgebra.eulerChar_eq_sum_relComplFinset_of_isModularLattice`
- `Finset.card_relComplFinset_le_one`, `IncidenceAlgebra.mu_eq_neg_one_pow_card_relAtomFinset`, `IncidenceAlgebra.mu_distribLattice_apply`, `IncidenceAlgebra.mu_int_mem_of_distribLattice`, `IncidenceAlgebra.mu_int_ne_zero_iff_relComplFinset_nonempty`
- `Order.CrapoPentagon`, `Order.CrapoDiamond`

**Literature-linked results**

- *theorem, exact match* — Finite sets of relative complements and relative atoms in an interval [u, v] of a locally finite lattice. (2 declarations; Crapo 1966; Stanley 2012)
- *theorem, exact match* — Lower and upper restricted Weisner cancellation identities on intervals of a locally finite lattice. (2 declarations; Weisner 1935; Rota 1964; Stanley 2012)
- *theorem, exact match* — Crapo's complementation theorem, vanishing of μ(u, v) on non-complemented intervals, and diagonal reduction when relative complements form an antichain (in particular, in modular lattices). (9 declarations; Crapo 1966; Stanley 2012)
- *theorem, exact match* — Rota's distributive-lattice Möbius theorem: μ(u, v) = (-1)^k if [u, v] is a Boolean interval of k relative atoms and 0 otherwise. (4 declarations; Rota 1964; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Crapo 1966](https://doi.org/10.1016/s0021-9800(66)80009-1), *The Möbius function of a lattice*; [Weisner 1935](https://doi.org/10.1090/s0002-9947-1935-1501822-0), *Abstract Theory of Inversion of Finite Series*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Stanley's Differential Posets, Distributive Lattices, Products, and Young's Lattice

`PaperLib.Order.MobiusInversion.DifferentialPoset.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/DifferentialPoset/Basic.lean) · 75 public theorems · 10 definitions · 1,042 lines

This module develops **Stanley's $r$-differential posets** (`PaperLib.Order.IsDifferentialPoset`), proving automatic grading and modular diamond balance on finitary distributive lattices, closure under binary and finite Cartesian products, the row-shifting bijection on Young diagrams establishing that Young's lattice and its powers are differential posets, and the finiteness obstruction for $r \ge 1$:

1. **Axioms, rank uniqueness, Weyl commutation, and invariance (`PaperLib.Order.IsDifferentialPoset`)**: Stanley's five axioms, cover-set finiteness, saturated chains, uniqueness and strict monotonicity of rank, finite rank levels, Weyl commutation $D \circ U - U \circ D = r \cdot \mathrm{id}$ on $L \to_0 R$, and `OrderIso` invariance (`PaperLib.OrderIso.isDifferentialPoset_iff`).
2. **Finitary distributive lattices**: unconditional grading by `(PaperLib.OrderIso.finLowerSetSupIrred ·).card` and diamond balance (`PaperLib.Order.diamond_balance_of_distribLattice`), reducing differentiality to finite upper covers and degree excess (`PaperLib.Order.isDifferentialPoset_iff_of_distribLattice`, `PaperLib.FinLowerSet.isDifferentialPoset_iff`).
3. **Products**: binary (`PaperLib.Order.IsDifferentialPoset.prod`) and finite `Pi` (`PaperLib.Order.IsDifferentialPoset.pi`) product closure.
4. **Young's lattice and sharpness**: `PaperLib.YoungDiagram.rowShiftCornersEquiv` and differentiality of `YoungDiagram`, its powers, and `PaperLib.FinLowerSet (ℕ × ℕ)`, and `PaperLib.Order.not_isDifferentialPoset_of_finite_of_pos`.

**Main declarations**

- `PaperLib.Order.IsDifferentialPoset`, `PaperLib.Order.isDifferentialPoset_def`, `PaperLib.Order.IsDifferentialPoset.mk`, `PaperLib.Order.IsDifferentialPoset.finite_Iic`, `PaperLib.Order.IsDifferentialPoset.exists_rank`, `PaperLib.Order.IsDifferentialPoset.finite_upperCovers`, `PaperLib.Order.IsDifferentialPoset.diamond_balance`, `PaperLib.Order.IsDifferentialPoset.card_upperCovers`, `PaperLib.Order.IsDifferentialPoset.finite_lowerCovers`, `PaperLib.Order.IsDifferentialPoset.finite_commonUpperCovers`, `PaperLib.Order.IsDifferentialPoset.finite_commonLowerCovers`, `PaperLib.Order.IsDifferentialPoset.card_atoms`
- `PaperLib.Order.wellFoundedLT_of_forall_finite_Iic`, `PaperLib.Order.exists_relSeries_covBy_of_lt`, `PaperLib.Order.rank_unique_of_forall_finite_Iic`, `PaperLib.Order.finite_rankLevel_of_forall_finite_Iic`, `PaperLib.Order.IsDifferentialPoset.rank`, `PaperLib.Order.IsDifferentialPoset.eq_rank`, `PaperLib.Order.IsDifferentialPoset.finite_rankLevel`, `PaperLib.Order.upOperator`, `PaperLib.Order.downOperator`, `PaperLib.Order.downOperator_comp_upOperator_sub_eq_smul_id_iff`, `PaperLib.OrderIso.isDifferentialPoset_iff`, `PaperLib.OrderIso.differentialPoset_rank_apply`
- `PaperLib.Order.covBy_sup_and_covBy_sup_iff_inf_covBy_and_inf_covBy`, `PaperLib.Order.diamond_balance_of_distribLattice`, `PaperLib.Order.isDifferentialPoset_iff_of_distribLattice`, `PaperLib.FinLowerSet.isDifferentialPoset_iff`, `PaperLib.Order.isDifferentialPoset_zero_unique`, `PaperLib.Order.IsDifferentialPoset.prod`, `PaperLib.Order.IsDifferentialPoset.pi`
- `PaperLib.YoungDiagram.isCorner_iff_rowLen_drop`, `PaperLib.YoungDiagram.rowShiftCornersEquiv`, `PaperLib.YoungDiagram.isDifferentialPoset_one`, `PaperLib.YoungDiagram.isDifferentialPoset_prod`, `PaperLib.YoungDiagram.isDifferentialPoset_pi`, `PaperLib.FinLowerSet.isDifferentialPoset_natProd`, `PaperLib.FinLowerSet.isDifferentialPoset_sigma_natProd`, `PaperLib.Order.not_isDifferentialPoset_of_finite_of_pos`, `PaperLib.Order.isDifferentialPoset_zero_iff_natCard_eq_one`, `PaperLib.Order.not_isDifferentialPoset_bool`

**Literature-linked results**

- *theorem, close match* — Equivalence with the Weyl commutation relation DU − UD = rI, automatic grading and diamond balance on finitary distributive lattices, closure of differential posets under Cartesian products, 1-differentiality of Young's lattice, and infinitude of r-differential posets for r ≥ 1. (10 declarations; Stanley 1988)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Stanley 1988](https://doi.org/10.1090/s0894-0347-1988-0941434-9), *Differential Posets*


### Finite Lower Sets and Stanley's Fundamental Theorem for Finitary Distributive Lattices

`PaperLib.Order.MobiusInversion.DifferentialPoset.FinLowerSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/DifferentialPoset/FinLowerSet.lean) · 144 public theorems · 26 definitions · 1,207 lines

This module develops the order and lattice theory of **finite lower sets** (`FinLowerSet P`) of an arbitrary preordered or partially ordered set `P`, culminating in Stanley's **Fundamental Theorem for Finitary Distributive Lattices (FTFDL)** and bridges to coproducts, `LowerSet`, and Young's lattice (`YoungDiagram`):

1. **Core carrier and finitary lattice structure (`FinLowerSet`)**: `FinLowerSet P` bundles a `Finset P` with `IsLowerSet (carrier : Set P)`. Without assuming `[DecidableEq P]`, `FinLowerSet P` carries a canonical `SetLike`, `PartialOrder`, `DistribLattice`, `OrderBot`, nonempty family intersections `FinLowerSet.biInter`, modular grading cardinality `FinLowerSet.card` (`card_sup_add_card_inf`, `WellFoundedLT`), `LocallyFiniteOrderBot` (`card_Iic_le_two_pow`), and `LocallyFiniteOrder`.
2. **Deletion points, insertion points, and covering relations**: on any partial order `P`, `FinLowerSet.deletionPoints` filters the maximal elements of `I`, `FinLowerSet.eraseMax` deletes a maximal element, `FinLowerSet.IsInsertionPoint` cuts out elements outside `I` whose strict lower shadow lies in `I`, and `FinLowerSet.insertPoint` adjoins an insertion point. Lower, upper, and unit-cardinality covers in `FinLowerSet P` are characterized unconditionally via `FinLowerSet.covBy_iff_exists_eraseMax`, `FinLowerSet.lowerCoverEquivDeletionPoints`, `FinLowerSet.covBy_iff_exists_insertPoint`, `FinLowerSet.upperCoverEquivInsertionPoints`, and `FinLowerSet.covBy_iff_le_and_card_eq`.
3. **Principal ideals and Stanley's FTFDL**: when `[PartialOrder P] [LocallyFiniteOrderBot P]`, principal ideals `FinLowerSet.Iic` (`FinLowerSet.IicOrderEmbedding`) establish `OrderIso.supIrredFinLowerSet : P ≃o {I : FinLowerSet P // SupIrred I}`. Conversely, for any finitary distributive lattice `L` (`[DistribLattice L] [OrderBot L] [LocallyFiniteOrderBot L]`), `L` is well-founded downward (`wellFoundedLT_of_locallyFiniteOrderBot`), join-irreducibles have a unique lower cover (`Order.supIrred_iff_natCard_covBy_eq_one`) and satisfy `LocallyFiniteOrderBot`, and `OrderIso.finLowerSetSupIrred : L ≃o FinLowerSet {p : L // SupIrred p}` reconstructs `L` via `I ↦ I.carrier.sup Subtype.val`.
4. **Coproducts, `LowerSet` bridge, Young's lattice, and sharpness benchmarks**: disjoint sum and indexed sigma decompositions (`FinLowerSet.sumOrderIso`, `FinLowerSet.sigmaOrderIso`), finite poset equivalence `FinLowerSet.orderIsoLowerSet`, Young's lattice isomorphism `YoungDiagram.orderIsoFinLowerSet` identifying deletion points with `YoungDiagram.corners` and insertion points with `YoungDiagram.IsAddable`, infinite intended-domain witness `FinLowerSet (ℕ × ℕ)`, and collapse of `FinLowerSet ℤ` demonstrating sharpness of `[LocallyFiniteOrderBot P]`.

**Main declarations**

- `FinLowerSet`, `FinLowerSet.biInter`, `FinLowerSet.card`, `FinLowerSet.card_sup_add_card_inf`, `FinLowerSet.instDistribLattice`, `FinLowerSet.instOrderBot`, `FinLowerSet.instWellFoundedLT`, `FinLowerSet.instLocallyFiniteOrderBot`, `FinLowerSet.instLocallyFiniteOrder`
- `FinLowerSet.deletionPoints`, `FinLowerSet.isAntichain_deletionPoints`, `FinLowerSet.exists_mem_deletionPoints_ge`, `FinLowerSet.eraseMax`, `FinLowerSet.covBy_iff_exists_eraseMax`, `FinLowerSet.lowerCoverEquivDeletionPoints`
- `FinLowerSet.IsInsertionPoint`, `FinLowerSet.isInsertionPoint_iff_minimal_notMem`, `FinLowerSet.isAntichain_isInsertionPoint`, `FinLowerSet.insertPoint`, `FinLowerSet.covBy_iff_exists_insertPoint`, `FinLowerSet.upperCoverEquivInsertionPoints`, `FinLowerSet.covBy_iff_le_and_card_eq`
- `FinLowerSet.Iic`, `FinLowerSet.Iio`, `FinLowerSet.eraseMax_Iic_eq_Iio`, `FinLowerSet.card_Iic_eq_card_Iio_add_one`, `FinLowerSet.IicOrderEmbedding`, `FinLowerSet.spanFinset`, `FinLowerSet.supIrred_Iic`, `FinLowerSet.supIrred_iff_exists_Iic`, `OrderIso.supIrredFinLowerSet`
- `Order.wellFoundedLT_of_locallyFiniteOrderBot`, `Order.supIrred_iff_existsUnique_covBy`, `Order.supIrred_iff_natCard_covBy_eq_one`, `FinLowerSet.instLocallyFiniteOrderBotSubtypeSupIrred`, `FinLowerSet.ofSupIrredLe`, `OrderIso.finLowerSetSupIrred`
- `FinLowerSet.sumOrderIso`, `FinLowerSet.card_sumOrderIso`, `FinLowerSet.sigmaFiber`, `FinLowerSet.sigmaOrderIso`, `FinLowerSet.card_sigmaOrderIso`, `FinLowerSet.toLowerSetOrderEmbedding`, `FinLowerSet.orderIsoLowerSet`, `YoungDiagram.orderIsoFinLowerSet`, `YoungDiagram.deletionPoints_orderIsoFinLowerSet`, `YoungDiagram.isInsertionPoint_orderIsoFinLowerSet`, `YoungDiagram.lowerCoverEquivCorners`, `YoungDiagram.upperCoverEquivAddables`
- `FinLowerSet.card_Iic_natProd`, `FinLowerSet.instInfiniteNatProd`, `FinLowerSet.eq_bot_of_noMinOrder`, `FinLowerSet.instUniqueOfNoMinOrder`, `FinLowerSet.int_eq_bot`, `FinLowerSet.subsingleton_int`, `FinLowerSet.isEmpty_supIrred_int`, `FinLowerSet.not_nonempty_orderIso_supIrred_int`

**Literature-linked results**

- *theorem, close match* — Modular cardinality rank law, characterization of lower/upper covering relations in J_f(P) via maximal/minimal elements, characterization of join-irreducibles via unique lower covers, and Stanley's Fundamental Theorem for Finitary Distributive Lattices. (7 declarations; Stanley 2012)
- *theorem, broader than source* — Finite Birkhoff representation of distributive lattices via lower sets of join-irreducibles, extended to finitary distributive lattices by Stanley's FTFDL. (2 declarations; Birkhoff 1940)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Biweighted Dual Graded Graphs, R-Correspondences, and Fomin's Growth Diagrams

`PaperLib.Order.MobiusInversion.DifferentialPoset.GrowthDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/DifferentialPoset/GrowthDiagram.lean) · 61 public theorems · 24 definitions · 850 lines

This module develops Fomin's biweighted dual graded graphs, local `R`-correspondences, and computable growth diagrams on `PaperLib.FinLowerSet B` (Fomin 1994, 1995; Stanley 1988, 1990):

1. **Order-isomorphism transport and constructive insertion diamonds**: `PaperLib.FinLowerSet.mapOrderIso` and `PaperLib.FinLowerSet.isInsertionPoint_insertPoint_of_ne`.
2. **Biweighted dual graded graphs**: `PaperLib.Order.IsDifferentialBiweight`, `PaperLib.Order.IsDifferentialWeight`, swap/product characterizations, and equivalence with `PaperLib.Order.IsDifferentialPoset r (PaperLib.FinLowerSet B)`.
3. **Biweighted `R`-correspondences**: `PaperLib.Order.DownEdge`, `PaperLib.Order.UpEdge`, `PaperLib.Order.BiweightedRCorrespondence`, `PaperLib.Order.RCorrespondence`, and equivalence with `PaperLib.Order.IsDifferentialBiweight`.
4. **Cover edges and computable Fomin cell transition**: `PaperLib.FinLowerSet.CoverEdge` and `PaperLib.Order.biweightedCellStep` (all six cases, constructively preserving edge colors).
5. **Growth diagrams**: `PaperLib.Order.IsGenPermMatrix`, `PaperLib.Order.CoverChain`, `PaperLib.Order.GrowthDiagram`, and computable `PaperLib.Order.growthDiagram` with boundary and cell-step recurrences.

**Main declarations**

- `PaperLib.FinLowerSet.mapOrderIso`, `PaperLib.FinLowerSet.isInsertionPoint_insertPoint_of_ne`, `PaperLib.FinLowerSet.insertPoint_insertPoint_comm`, `PaperLib.FinLowerSet.insertPoint_insertPoint_eq_sup`
- `PaperLib.Order.IsDifferentialBiweight`, `PaperLib.Order.IsDifferentialWeight`, `PaperLib.Order.isDifferentialWeight_iff`, `PaperLib.Order.isDifferentialBiweight_swap`, `PaperLib.Order.isDifferentialBiweight_mul_iff`, `PaperLib.Order.isDifferentialWeight_const_one_iff_isDifferentialPoset`
- `PaperLib.Order.DownEdge`, `PaperLib.Order.UpEdge`, `PaperLib.Order.BiweightedRCorrespondence`, `PaperLib.Order.RCorrespondence`, `PaperLib.Order.BiweightedRCorrespondence.finite_isInsertionPoint`, `PaperLib.Order.BiweightedRCorrespondence.isDifferentialBiweight`, `PaperLib.Order.IsDifferentialBiweight.nonempty_biweightedRCorrespondence`
- `PaperLib.FinLowerSet.CoverEdge`, `PaperLib.FinLowerSet.CoverEdge.isRefl`, `PaperLib.FinLowerSet.CoverEdge.le`, `PaperLib.FinLowerSet.CoverEdge.cast`, `PaperLib.FinLowerSet.CoverEdge.mapOrderIso`
- `PaperLib.Order.CellOutput`, `PaperLib.Order.biweightedCellStep`
- `PaperLib.Order.IsGenPermMatrix`, `PaperLib.Order.CoverChain`, `PaperLib.Order.GrowthDiagram`, `PaperLib.Order.growthDiagram`, `PaperLib.Order.growthDiagram_node_zero_left`, `PaperLib.Order.growthDiagram_node_zero_bottom`, `PaperLib.Order.growthDiagram_cell_step`

**Literature-linked results**

- *theorem, close match* — Equivalence between differential biweights on FinLowerSet B and biweighted local R-correspondences, specializing at unit weights to r-differential posets. (5 declarations; Fomin 1994)
- *theorem, close match* — Boundary initialization and cell-by-cell local validity of Fomin's growth-diagram algorithm. (4 declarations; Fomin 1995)
- *theorem, close match* — Weighted generalizations of differential posets on finitary distributive lattices. (1 declaration; Stanley 1990)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fomin 1994](https://doi.org/10.1023/a:1022412010826), *Duality of Graded Graphs*; [Fomin 1995](https://doi.org/10.1023/a:1022404807578), *Schensted Algorithms for Dual Graded Graphs*; [Stanley 1990](https://openalex.org/W3148121670), *Variations on Differential Posets*


### Inversion Duality, Extended Transpose Duality, and RSK Growth Witness

`PaperLib.Order.MobiusInversion.DifferentialPoset.GrowthDiagramDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/DifferentialPoset/GrowthDiagramDuality.lean) · 17 public theorems · 8 definitions · 1,381 lines

This module establishes the two fundamental symmetries of computable growth diagrams on `PaperLib.FinLowerSet B` (Fomin 1994, 1995; Worley 2023) together with a constructive RSK witness on Young's lattice `PaperLib.FinLowerSet (ℕ × ℕ)`:

1. **Inversion duality**: `PaperLib.Order.BiweightedRCorrespondence.inversionDual`, cell-level symmetry `PaperLib.Order.biweightedCellStep_inversionDual`, and full diagram transposition `PaperLib.Order.growthDiagram_inversionDual`.
2. **Extended transpose duality**: `PaperLib.Order.downEdgeEquiv`, `PaperLib.Order.upEdgeEquiv`, `PaperLib.Order.symmColorEquiv`, `PaperLib.Order.BiweightedRCorrespondence.transposeDual`, cell-level equivariance `PaperLib.Order.biweightedCellStep_transposeDual`, and diagram-level transport `PaperLib.Order.growthDiagram_transposeDual`.
3. **RSK witness on `PaperLib.FinLowerSet (ℕ × ℕ)`**: `PaperLib.Order.isDifferentialWeight_natProd`, `PaperLib.Order.rskRCorrespondence`, and concrete non-vacuity checks `PaperLib.Order.rsk_growthDiagram_id_neNode` and `PaperLib.Order.rsk_growthDiagram_swap_neNode`.

**Main declarations**

- `PaperLib.Order.BiweightedRCorrespondence.inversionDual`, `PaperLib.Order.BiweightedRCorrespondence.inversionDual_inversionDual`, `PaperLib.Order.biweightedCellStep_inversionDual`, `PaperLib.Order.growthDiagram_inversionDual`
- `PaperLib.Order.downEdgeEquiv`, `PaperLib.Order.upEdgeEquiv`, `PaperLib.Order.symmColorEquiv`, `PaperLib.Order.BiweightedRCorrespondence.transposeDual`, `PaperLib.Order.biweightedCellStep_transposeDual`, `PaperLib.Order.growthDiagram_transposeDual`
- `PaperLib.Order.isDifferentialWeight_natProd`, `PaperLib.Order.rskRCorrespondence`, `PaperLib.Order.rsk_growthDiagram_id_neNode`, `PaperLib.Order.rsk_growthDiagram_swap_neNode`

**Literature-linked results**

- *theorem, close match* — Symmetry of growth diagrams under matrix transposition (swapping horizontal and vertical boundary chains under the dual R-correspondence) and equivariance under order automorphisms. (5 declarations; Fomin 1995)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fomin 1994](https://doi.org/10.1023/a:1022412010826), *Duality of Graded Graphs*; [Fomin 1995](https://doi.org/10.1023/a:1022404807578), *Schensted Algorithms for Dual Graded Graphs*


### Rota's Galois Connection Theorem and Closure-Operator Möbius Reduction

`PaperLib.Order.MobiusInversion.GaloisConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/GaloisConnection.lean) · 33 public theorems · 2 definitions · 637 lines

This module develops Gian-Carlo Rota's covariant and antitone Galois connection theorems for incidence-algebra Möbius functions, their specializations to Galois insertions and Galois coinsertions (including fiber vanishing at non-image basepoints and closed conditional evaluations), Rota's closure-operator Möbius reduction on the subposet `c.Closeds` of closed elements, the join-closure operator `ClosureOperator.supClosureOperator` recovering Weisner's cancellation theorem, and domain-authentic finite witnesses over `ℤ`:

- **Covariant Galois connection support localization and Rota's fiber identity**: for any Galois connection `l ⊣ u` between locally finite partial orders over an associative unital ring `𝕜`, comparable preimages localize inside closed intervals (`GaloisConnection.mem_Icc_of_le_of_apply_eq`, `GaloisConnection.mem_Icc_of_le_of_apply_eq_right`) and the Möbius fiber sums coincide (`GaloisConnection.sum_Icc_filter_eq_mu`).
- **Bounded global fiber sums and antitone Galois connections**: global fiber identities on bounded locally finite partial orders (`GaloisConnection.sum_Icc_bot_top_filter_le_eq_mu`, `GaloisConnection.sum_Icc_bot_top_filter_eq_top_mu_bot`) and the dual fiber identity for mutually antitone adjunctions `y ≤ f x ↔ x ≤ g y` (`IncidenceAlgebra.sum_Icc_filter_eq_mu_of_antitone_gc`).
- **Galois insertions and Galois coinsertions**: exact Möbius pullbacks, non-image fiber vanishing, and conditional `ite` evaluations (`GaloisInsertion.mu_eq_sum_Icc_filter`, `GaloisInsertion.sum_Icc_filter_eq_zero_of_notMem_range`, `GaloisInsertion.sum_Icc_filter_eq_zero_of_u_l_ne`, `GaloisInsertion.sum_Icc_filter_eq_ite`, and dual `GaloisCoinsertion.*` theorems).
- **Rota's closure-operator Möbius reduction and Weisner specialization**: exact reduction of `IncidenceAlgebra.mu 𝕜 x y` on `c.Closeds` to ambient `c`-fiber Möbius sums (`ClosureOperator.mu_closeds_eq_sum_Icc_filter`), unconditional vanishing of `c`-fiber sums from any non-closed basepoint (`ClosureOperator.sum_Icc_filter_closure_eq_zero_of_not_isClosed`), bounded specializations, and the join-closure operator `ClosureOperator.supClosureOperator` recovering Weisner's theorem (`ClosureOperator.sum_Icc_bot_top_filter_sup_eq_top_mu_bot_eq_zero`, `ClosureOperator.sum_Icc_filter_sup_eq_mu_eq_zero`).

**Main declarations**

- `GaloisConnection.mem_Icc_of_le_of_apply_eq`, `GaloisConnection.mem_Icc_of_le_of_apply_eq_right`, `GaloisConnection.sum_Icc_filter_eq_mu`: interval localization of preimages and Rota's covariant Galois connection theorem for Möbius functions.
- `GaloisConnection.sum_Icc_bot_top_filter_le_eq_mu`, `GaloisConnection.sum_Icc_bot_top_filter_eq_top_mu_bot`, `IncidenceAlgebra.sum_Icc_filter_eq_mu_of_antitone_gc`: bounded global fiber identities and the antitone Galois connection Möbius identity.
- `GaloisInsertion.mu_eq_sum_Icc_filter`, `GaloisInsertion.sum_Icc_filter_eq_zero_of_notMem_range`, `GaloisInsertion.sum_Icc_filter_eq_zero_of_u_l_ne`, `GaloisInsertion.sum_Icc_filter_eq_ite`, `GaloisCoinsertion.mu_eq_sum_Icc_filter`, `GaloisCoinsertion.sum_Icc_filter_eq_zero_of_notMem_range`, `GaloisCoinsertion.sum_Icc_filter_eq_zero_of_l_u_ne`, `GaloisCoinsertion.sum_Icc_filter_eq_ite`: Möbius reduction, non-image vanishing, and closed `ite` formulas for Galois insertions and coinsertions.
- `ClosureOperator.mu_closeds_eq_sum_Icc_filter`, `ClosureOperator.sum_Icc_filter_closure_eq_zero_of_not_isClosed`, `ClosureOperator.sum_Icc_bot_top_filter_closure_eq_top_mu_bot_eq_zero`, `ClosureOperator.mu_closeds_bot_top_eq_sum_Icc_filter`, `ClosureOperator.supClosureOperator`, `ClosureOperator.sum_Icc_filter_sup_eq_mu_eq_zero`, `ClosureOperator.sum_Icc_bot_top_filter_sup_eq_top_mu_bot_eq_zero`: Rota's closure-operator Möbius reduction and Weisner's theorem via join-closure.

**Literature-linked results**

- *theorem, exact match* — Rota's covariant and antitone Galois connection theorems for incidence-algebra Möbius functions and closure-operator Möbius reduction on c.Closeds. (11 declarations; Rota 1964; Stanley 2012)
- *theorem, exact match* — Weisner's theorem derived from Rota's closure-operator reduction applied to x ↦ x ⊔ a. (2 declarations; Weisner 1935; Rota 1964; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Weisner 1935](https://doi.org/10.1090/s0002-9947-1935-1501822-0), *Abstract Theory of Inversion of Finite Series*


### Scalar Functoriality, Diagonal Invertibility, Convex Localization, and Unbounded Möbius Transforms

`PaperLib.Order.MobiusInversion.Inversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/Inversion.lean) · 75 public theorems · 15 definitions · 924 lines

Flags: 1 formalization caveat

This module develops four pillars of Rota's incidence-algebra calculus and Möbius inversion on locally finite partial orders, building on `Mathlib.Combinatorics.Enumerative.IncidenceAlgebra`:

- **Scalar functoriality and universal integer Möbius coefficients**: entrywise pushforward `IncidenceAlgebra.mapRingHom` along `φ : 𝕜 →+* 𝕝`, preserving `1`, `IncidenceAlgebra.zeta`, and `IncidenceAlgebra.mu`, yielding `(IncidenceAlgebra.mu ℤ a b : 𝕜) = IncidenceAlgebra.mu 𝕜 a b`.
- **Diagonal-unit invertibility in `IncidenceAlgebra 𝕜 α`**: recursive two-sided inverse `IncidenceAlgebra.diagInv`, left and right interval recurrences, explicit unit constructors `IncidenceAlgebra.unitOfDiag` and `IncidenceAlgebra.zetaUnit`, and the invertibility criterion `IsUnit f ↔ ∀ a : α, IsUnit (f a a)` (`IncidenceAlgebra.isUnit_iff_forall_isUnit_diag`).
- **Convex subposet restriction and Möbius localization**: bundled unital ring homomorphism `IncidenceAlgebra.restrictOrdConnectedRingHom` onto `U : Set α` (`U.OrdConnected`) and coefficient-general invariance `IncidenceAlgebra.mu_subtype_of_ordConnected` over any additive commutative group with `1`, with specializations to `Set.Icc`, `Set.Iic`, `Set.Ici`, `Set.Ioo`.
- **Unbounded ray, closed-interval, linear-isomorphism, and multiplicative Möbius inversion**: mutually inverse ray transforms (`Order.zetaLowerTransform`, `Order.moebiusLowerTransform`, `Order.zetaUpperTransform`, `Order.moebiusUpperTransform`) without `OrderBot` or `OrderTop`, bundled additive and `R`-linear automorphisms (`Order.zetaLowerAddEquiv`, `Order.zetaLowerLinearEquiv`, `Order.zetaUpperAddEquiv`, `Order.zetaUpperLinearEquiv`), and additive and multiplicative ray and closed-interval Möbius inversion equivalences.

**Main declarations**

- `IncidenceAlgebra.mapRingHom`, `IncidenceAlgebra.mapRingHom_mu`, `IncidenceAlgebra.map_mu`, `IncidenceAlgebra.intCast_mu`.
- `IncidenceAlgebra.evalDiagRingHom`, `IncidenceAlgebra.diagInv`, `IncidenceAlgebra.isUnit_iff_forall_isUnit_diag`, `IncidenceAlgebra.unitOfDiag`, `IncidenceAlgebra.zetaUnit`.
- `IncidenceAlgebra.restrictOrdConnectedRingHom`, `IncidenceAlgebra.mu_subtype_of_ordConnected`, `IncidenceAlgebra.mu_subtype_Icc`, `IncidenceAlgebra.mu_subtype_Iic`, `IncidenceAlgebra.mu_subtype_Ici`, `IncidenceAlgebra.mu_subtype_Ioo`.
- `Order.zetaLowerTransform`, `Order.moebiusLowerTransform`, `Order.zetaLowerAddEquiv`, `Order.zetaLowerLinearEquiv`, `Order.zetaUpperTransform`, `Order.moebiusUpperTransform`, `Order.zetaUpperAddEquiv`, `Order.zetaUpperLinearEquiv`.
- `IncidenceAlgebra.moebius_inversion_bot_iff`, `IncidenceAlgebra.prod_moebius_inversion_bot_iff`, `IncidenceAlgebra.moebius_inversion_top_iff`, `IncidenceAlgebra.prod_moebius_inversion_top_iff`, `IncidenceAlgebra.moebius_inversion_Icc_left_iff`, `IncidenceAlgebra.moebius_inversion_Icc_right_iff`.

**Literature-linked results**

- *theorem, exact match* — Incidence algebra scalar pushforward, recursive two-sided diagonal inverse, convex restriction homomorphism, and lower/upper zeta and Möbius transforms. (14 declarations; Rota 1964; Stanley 2012)
- *theorem, exact match* — Rota's invertibility criterion in incidence algebras (f is a unit iff every diagonal entry f(a, a) is a unit), convex-subposet invariance of μ, and two-sided Möbius inversion. (12 declarations; Rota 1964; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Endpoint-Inclusive Strict Chains, Auxiliary-Function Möbius Recurrence, and Ziegler's Bound

`PaperLib.Order.MobiusInversion.MaximalChainBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/MaximalChainBound.lean) · 31 public theorems · 4 definitions · 1,014 lines

This module develops endpoint-inclusive finite strict chains and maximal chains in closed intervals of locally finite partial orders, alternating chain-set weights with sign-reversing toggle cancellation, an auxiliary-function Möbius recurrence, and Ziegler's maximal-chain upper bound on the Möbius function:

- **Endpoint-inclusive strict chains and chain-set weights**: `PosetChain.strictChainFinsetsIcc a b` collects all finite strict chains $C \subseteq [a, b]$ containing both endpoints $a$ and $b$, together with its signed alternating weight `PosetChain.chainSetWeight R S`, general sign-reversing toggle cancellation (`PosetChain.chainSetWeight_eq_zero_of_toggle`), order-iso invariance (`OrderIso.card_strictChainFinsetsIcc_map`), and Philip Hall's endpoint-inclusive identity `IncidenceAlgebra.mu_eq_chainSetWeight_strictChainFinsetsIcc` (bridging to `IncidenceAlgebra.mu_apply_eq_alternating_sum_strictChains`).
- **Auxiliary-function Möbius recurrence**: for any ring-valued test function $f : \alpha \to R$ with $f(b) = 1$ and $a \le b$, $\mu_R(a, b) = f(a) - \sum_{x \in [a, b)} \mu_R(a, x) \sum_{y \in [x, b]} f(y)$ (`IncidenceAlgebra.mu_eq_sub_sum_Ico_mu_mul_sum_Icc`), together with its unconditional variant when $a \not\le b \implies f(a) = 0$.
- **Maximal chains and Ziegler's maximal-chain Möbius bound**: `PosetChain.IsMaximalChainIcc` and `PosetChain.maximalChainFinsetsIcc`, order-iso invariance (`OrderIso.card_maximalChainFinsetsIcc_map`), the atom recursion `PosetChain.card_maximalChainFinsetsIcc_eq_sum_covBy`, antichain maximal-chain packing (`PosetChain.sum_card_maximalChainFinsetsIcc_le_of_isAntichain`), and Ziegler's bound $|\mu_{\mathbb{Z}}(a, b)| \le |\mathcal{M}_{\max}(a, b)|$ (`IncidenceAlgebra.natAbs_mu_le_card_maximalChainFinsetsIcc`).

**Main declarations**

- `PosetChain.strictChainFinsetsIcc`, `PosetChain.chainSetWeight`, `PosetChain.chainSetWeight_eq_zero_of_toggle`.
- `IncidenceAlgebra.mu_eq_chainSetWeight_strictChainFinsetsIcc`, `IncidenceAlgebra.mu_eq_sum_strictChainFinsetsIcc`, `IncidenceAlgebra.natAbs_mu_le_card_strictChainFinsetsIcc`.
- `OrderIso.card_strictChainFinsetsIcc_map`, `OrderIso.card_maximalChainFinsetsIcc_map`.
- `IncidenceAlgebra.mu_eq_sub_sum_Ico_mu_mul_sum_Icc`, `IncidenceAlgebra.mu_eq_sub_sum_Ico_mu_mul_sum_Icc_of_not_le_imp`.
- `PosetChain.IsMaximalChainIcc`, `PosetChain.maximalChainFinsetsIcc`, `PosetChain.card_maximalChainFinsetsIcc_eq_sum_covBy`, `PosetChain.sum_card_maximalChainFinsetsIcc_le_of_isAntichain`.
- `IncidenceAlgebra.natAbs_mu_le_card_maximalChainFinsetsIcc`.

**Literature-linked results**

- *theorem, exact match* — Finite endpoint-inclusive strict chains, signed alternating chain-set weights, and maximal chains in closed intervals [a, b]. (4 declarations; Stanley 2012; Rota 1964)
- *theorem, exact match* — Philip Hall's theorem expressing μ(a, b) as the alternating sum over finite strict chains between a and b. (2 declarations; Hall 1936; Rota 1964; Stanley 2012)
- *theorem, close match* — Sign-reversing involution cancellation, auxiliary-function Möbius recurrence, strict-chain bound, and Ziegler's maximal-chain upper bound |μ(a, b)| ≤ c(a, b) on locally finite posets. (4 declarations; Stanley 2012; Rota 1964)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Hall 1936](https://doi.org/10.1093/qmath/os-7.1.134), *The Eulerian Functions of a Group*


### Möbius Algebras and Orthogonal-Idempotent Decompositions of Lowly Finite Posets

`PaperLib.Order.MobiusInversion.MoebiusAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/MoebiusAlgebra.lean) · 114 public theorems · 43 definitions · 1,354 lines

Solomon's Möbius algebra $\mathrm{M\ddot{o}b}_R(P)$ and the Solomon–Greene orthogonal-idempotent decomposition over `[CommRing R] [PartialOrder P] [LocallyFiniteOrderBot P]`, without requiring `OrderBot P`, `OrderTop P`, `Fintype P`, or `[DecidableEq P]` in public types or signatures:

- **Lowly finite bridges**: `PaperLib.Order.locallyFiniteOrderOfBot`, `PaperLib.Order.commonLowerFinset`, `PaperLib.Order.moebius` (`PaperLib.Order.moebius_eq_mu`), subposet inheritance, and `[OrderTop]` finiteness.
- **Orthogonal-idempotent algebra (`PaperLib.Order.OrthogonalIdemAlgebra`)**: `alpha R a` (`alphaBasis`), `lowerSum R a`, multiplication, Möbius inversion, and `lowerSumBasis`.
- **Möbius algebra (`PaperLib.Order.MoebiusAlgebra`)**: `of R a` (`stdBasis`), `idem R a`, `of_eq_sum_Iic_idem`, `of_mul_of`, `solomonGreeneEquiv` (`solomonGreeneAlgEquiv`), `idemBasis`, `restrictSubposet`, `embedSubposetLinear`, and `meetSemigroupEquiv` (`meetSemigroupAlgEquiv`).

**Main definitions**

- `PaperLib.Order.NonUnitalAlgEquiv`, `PaperLib.Order.locallyFiniteOrderOfBot`, `PaperLib.Order.commonLowerFinset`, `PaperLib.Order.moebius`, `PaperLib.Order.OrthogonalIdemAlgebra`, `PaperLib.Order.OrthogonalIdemAlgebra.alpha`, `PaperLib.Order.OrthogonalIdemAlgebra.alphaBasis`, `PaperLib.Order.OrthogonalIdemAlgebra.lowerSum`, `PaperLib.Order.OrthogonalIdemAlgebra.lowerSumBasis`.
- `PaperLib.Order.MoebiusAlgebra`, `PaperLib.Order.MoebiusAlgebra.of`, `PaperLib.Order.MoebiusAlgebra.stdBasis`, `PaperLib.Order.MoebiusAlgebra.idem`, `PaperLib.Order.MoebiusAlgebra.solomonGreeneEquiv`, `PaperLib.Order.MoebiusAlgebra.solomonGreeneAlgEquiv`, `PaperLib.Order.MoebiusAlgebra.idemBasis`, `PaperLib.Order.MoebiusAlgebra.restrictSubposet`, `PaperLib.Order.MoebiusAlgebra.embedSubposetLinear`, `PaperLib.Order.MeetSemigroupAlgebra`, `PaperLib.Order.MoebiusAlgebra.meetSemigroupEquiv`, `PaperLib.Order.MoebiusAlgebra.meetSemigroupAlgEquiv`.

**Main results**

- `PaperLib.Order.finite_of_locallyFiniteOrderBot_of_orderTop`, `PaperLib.Order.moebius_eq_mu`, `PaperLib.Order.moebius_orderIso`, `PaperLib.Order.moebius_inversion_Iic_iff`.
- `PaperLib.Order.OrthogonalIdemAlgebra.lowerSum_mul_lowerSum`, `PaperLib.Order.OrthogonalIdemAlgebra.alpha_eq_sum_Iic_lowerSum`.
- `PaperLib.Order.MoebiusAlgebra.of_eq_sum_Iic_idem`, `PaperLib.Order.MoebiusAlgebra.of_mul_of`, `PaperLib.Order.MoebiusAlgebra.idem_mul_self`, `PaperLib.Order.MoebiusAlgebra.idem_mul_of_ne`, `PaperLib.Order.MoebiusAlgebra.restrictSubposet_embedSubposetLinear`, `PaperLib.Order.MoebiusAlgebra.restrictSubposet_embedSubposetLinear_of_subset`, `PaperLib.Order.MoebiusAlgebra.of_mul_of_eq_inf`.

**Literature-linked results**

- *theorem, broader than source* — Solomon–Greene Möbius algebra and orthogonal-idempotent isomorphism generalized from finite posets to arbitrary lowly finite posets (LocallyFiniteOrderBot P). (10 declarations; Solomon 1967; Greene 1973; Stanley 2012)
- *theorem, broader than source* — Orthogonal idempotent basis identities, multiplication formula via Möbius inversion, and coincidence with the meet-semigroup algebra product on meet-semilattices. (6 declarations; Solomon 1967; Greene 1973; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Solomon 1967](https://doi.org/10.1016/s0021-9800(67)80064-4), *The Burnside algebra of a finite group*; [Greene 1973](https://doi.org/10.1016/0001-8708(73)90106-0), *On the Möbius algebra of a partially ordered set*


### R-Labelings and Björner's Möbius Theorem

`PaperLib.Order.MobiusInversion.RLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/RLabeling.lean) · 47 public theorems · 9 definitions · 919 lines

Flags: 2 formalization caveats

This module develops ranked posets, edge labelings along maximal chains, maximal-chain splitting and concatenation, $R$-labelings, and Björner's Möbius function theorem.

**Main declarations**

- Ranked posets & chain sequences: `PosetChain.IsRankedBy`, `PosetChain.chainSeq`, `PosetChain.chainEdgeLabels`, `PosetChain.IsWeaklyIncreasingChain`, `PosetChain.IsStrictlyDecreasingChain`, `PosetChain.IsChainInjective`.
- $R$-labelings & chain decomposition: `PosetChain.IsRLabeling`, `PosetChain.fallingChainsIcc`, `PosetChain.risingChain`, `PosetChain.maximalChainFinsetsIcc_union`, `PosetChain.maximalChainFinsetsIcc_filter_le`, `PosetChain.maximalChainFinsetsIcc_filter_ge`, `PosetChain.split_maximalChain_at_rank`.
- Björner's Möbius theorem: `IncidenceAlgebra.signed_mu_eq_card_fallingChains`.

**Literature-linked results**

- *theorem, exact match* — Locally finite ranked posets, edge-label sequences on maximal chains, R-labelings (unique weakly increasing maximal chain per interval), and falling maximal chains. (9 declarations; Stanley 1974; Björner 1980; Stanley 2012)
- *theorem, exact match* — Björner's R-labeling Möbius theorem: (-1)^{rk(b) - rk(a)} μ(a, b) equals the number of strictly decreasing (falling) maximal chains in [a, b]. (3 declarations; Björner 1980; Stanley 1974; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Stanley 1974](https://doi.org/10.1007/bf02485748), *Finite lattices and Jordan-Hölder sets*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*


### Signed R-Labeling Expansion of the Coarse Flag Poincaré Numerator

`PaperLib.Order.MobiusInversion.RLabelingNumerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/RLabelingNumerator.lean) · 14 public theorems · 12 definitions · 985 lines

Flags: 2 formalization caveats

This module defines the interval rank Poincaré polynomial, chain-interval Poincaré products, the coarse flag Poincaré numerator polynomial on a ranked poset interval `[bot, top]`, signed edge-label ascent counts along maximal chains, and proves the signed $R$-labeling expansion under standard Lean axioms.

**Main declarations**

- Coarse flag Poincaré definitions: `PosetChain.intervalRankPoincare`, `PosetChain.strictChainsIoc`, `PosetChain.chainIntervalPoincare`, `PosetChain.posetCoarseFlagNumerator`, `PosetChain.signedEdgeVal`, `PosetChain.signedAscentCount`.
- Main theorem: `PosetChain.posetCoarseFlagNumerator_eq_sum_maximalChains`.
- Non-vacuity witnesses: `PosetChain.fin3_rLabeling_witness`, `PosetChain.finset_fin2_rLabeling_witness`.

**Literature-linked results**

- *theorem, related* — Coarse flag Poincaré numerator polynomial on a ranked poset interval and signed edge-label ascent statistics along maximal chains, building on R-labeling flag enumeration. (6 declarations; Stanley 2012; Björner 1980)
- *theorem, related* — Signed R-labeling expansion of the coarse flag Poincaré numerator as a sum over maximal chains weighted by signed ascent counts. (1 declaration; Björner 1980; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*


### Matrix Units, Jacobson Radical, Commutators, Corners, and Idempotent Diagonalization

`PaperLib.Order.MobiusInversion.Radical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/Radical.lean) · 115 public theorems · 22 definitions · 1,137 lines

Flags: 1 formalization caveat

Finite-dimensional ring- and algebra-theoretic structure of `IncidenceAlgebra K α` on locally finite and finite partial orders: standard matrix units and canonical basis, faithful matrix embedding and upper-triangular realization along linear extensions, diagonal subalgebra and corner algebra isomorphisms, the strict upper-triangular ideal, nilpotency, Jacobson radical, commutator submodule and ideal, covering characterization of `strictIdeal ^ 2`, simultaneous conjugation diagonalization of orthogonal idempotents, order-isomorphism functoriality, and concrete `Fin 2` witnesses.

**Main declarations**

- `stdBasis`, `stdBasis_mul_stdBasis`, `sum_stdBasis_diag`, `eq_sum_stdBasis`, `isIdempotentElem_stdBasis_diag`, `orthogonalIdempotents_stdBasis_diag`, `completeOrthogonalIdempotents_stdBasis_diag`, `equivFunLe`, `basis`, `finrank_eq_card_le`.
- `toMatrixAlgHom`, `toMatrixAlgHom_injective`, `exists_linearExtension_upperTriangular`, `IsDiag`, `diagPart`, `diagAlgHom`, `diagInclAlgHom`, `diagSubalgebra`, `diagSubalgebraEquiv`, `diagSupp`, `diagIdem`, `isIdempotentElem_diagIdem`, `cornerAlgEquivIncidenceAlgebra`.
- `strictIdeal`, `strictIdeal_pow_eq_bot`, `isNilpotent_of_mem_strictIdeal`, `mem_jacobson_iff_forall_mem_jacobson_diag`, `strictIdeal_le_jacobson`, `jacobson_eq_strictIdeal`, `quotientStrictIdealAlgEquiv`, `commutatorSubmodule`, `commutatorIdeal`, `commutatorSubmodule_eq_strictIdeal`, `commutatorIdeal_eq_strictIdeal`, `strictIdeal_sq_iff`, `strictIdeal_sq_eq_span`.
- `orthoIdemDiagConjElem`, `orthoIdemDiagUnit`, `idemDiagConjElem`, `idemDiagUnit`, `exists_unit_conj_eq_diagPart_of_isIdempotentElem`, `exists_unit_conj_isDiag_of_isIdempotentElem`, `exists_unit_conj_eq_diagPart_of_orthogonal`, `exists_unit_conj_isDiag_of_orthogonal`, `exists_unit_conj_isDiag_of_pairwise_orthogonal`.
- `mapOrderIso`, `strictIdeal_fin_two_ne_bot`, `strictIdeal_fin_two_sq_eq_bot`, `fin_two_conj_diag_witness`.

**Literature-linked results**

- *theorem, exact match* — Standard matrix units e_{x,y}, faithful matrix representation, diagonal subalgebra, corner algebra isomorphism e_S I(P, K) e_S ≃ I(S, K), strict upper-triangular ideal, and commutator submodule/ideal. (12 declarations; Stanley 1970; Rota 1964; Stanley 2012)
- *theorem, exact match* — Upper-triangular realization along a linear extension, nilpotency of the strict ideal, Jacobson radical J(I(P, K)) = strictIdeal (over fields/semiprimitive rings), covering-span description of J^2, commutator ideal equality, and conjugation diagonalization of orthogonal idempotents. (13 declarations; Stanley 1970; Stanley 2012; Rota 1964)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Stanley 1970](https://doi.org/10.1090/s0002-9904-1970-12617-9), *Structure of incidence algebras and their automorphism groups*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Rota's Theory of Möbius Functions: Incidence Algebras, Philip Hall, Weisner, and Crosscut

`PaperLib.Order.MobiusInversion.RotaIncidenceCrosscut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/RotaIncidenceCrosscut.lean) · 19 public theorems · 7 definitions · 1,378 lines

Flags: 1 formalization caveat

This module provides a unified development of Gian-Carlo Rota's foundational theory of Möbius functions on locally finite partial orders and lattices, verified using only standard Lean axioms.

**Main declarations**

- **Order complex of open intervals and strict-chain enumeration**: `PaperLib.Order.openIntervalOrderComplex`, `PaperLib.Order.openIntervalFaces`, `PaperLib.Order.strictChainCardFinsets`, `PaperLib.Order.evenChainCount`, `PaperLib.Order.oddChainCount`, and `PaperLib.Order.reducedEulerCharOrderComplex`, with complete `_def`, `_iff` / `_apply`, and `@[grind =]` API.
- **Incidence algebra, Möbius inversion, Neumann expansion, and Philip Hall's theorem**: `PaperLib.Order.incidenceAlgebra_mobiusInversion_philipHallEuler`.
- **Weisner's theorem and complementation vanishing**: `PaperLib.Order.weisnerTheorem_latticeMobius_complementSumZero`.
- **Rota's crosscut theorem**: `PaperLib.Order.IsCrosscutAntichain` (with `_def`/`_iff` API) and `PaperLib.Order.rotaCrosscutTheorem_antichainSpanning_mobius`.
- **Canonical lattice evaluations**: `PaperLib.Order.booleanLattice_mu_bot_top` and `PaperLib.Order.subspaceLattice_mu_bot_top`, together with concrete non-vacuity and sharpness examples.

**Literature-linked results**

- *theorem, exact match* — Two-sided incidence-algebra Möbius inversion and Philip Hall's theorem μ(x, y) = χ̃(Δ(x, y)) = evenChainCount - oddChainCount for x &lt; y. (1 declaration; Hall 1936; Rota 1964)
- *theorem, exact match* — Weisner's theorem ∑_{x : x ⊔ a = ⊤} μ(⊥, x) = 0 (and its join-infimum dual) in finite lattices. (1 declaration; Weisner 1935; Rota 1964)
- *theorem, exact match* — Rota's crosscut theorem for finite lattices together with exact Möbius evaluations on Boolean lattices ((-1)^n) and finite-field subspace lattices ((-1)^n q^{n(n-1)/2}). (3 declarations; Rota 1964; Hall 1936)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Hall 1936](https://doi.org/10.1093/qmath/os-7.1.134), *The Eulerian Functions of a Group*; [Weisner 1935](https://doi.org/10.1090/s0002-9947-1935-1501822-0), *Abstract Theory of Inversion of Finite Series*


### Subset-Inclusion Möbius Inversion, Iterated Difference Operators, and Hit--Miss Measures

`PaperLib.Order.MobiusInversion.SubsetInclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/SubsetInclusion.lean) · 34 public theorems · 3 definitions · 590 lines

This module develops subset-inclusion Möbius inversion on finite sets together with iterated set-union difference operators and measure-theoretic inclusion--exclusion for hit--miss events:

- **Subset-inclusion Möbius inversion on `Finset`**: alternating upper-interval sums `Finset.sum_powerset_filter_neg_one_pow` and `Finset.sum_powerset_filter_neg_one_pow_add`, predicate-filtered inversion `Finset.sum_powerset_mobius_inversion_filter`, unfiltered inversion `Finset.sum_powerset_mobius_inversion`, and the bidirectional transform equivalence `Finset.sum_powerset_mobius_iff`.
- **Set-union difference operators**: first-order `Set.diffOp` and recursive `n`-fold `Set.iterDiffOp`, with `@[simp, grind =]` unfolding APIs (`Set.diffOp_apply`, `Set.iterDiffOp_zero`, `Set.iterDiffOp_succ`), subtraction-preserving functoriality `Set.map_iterDiffOp`, commutativity `Set.diffOp_comm`, absorption vanishing, and the alternating-sum expansion `Set.iterDiffOp_eq_sum_powerset`.
- **Hit--miss filters and finite-measure inclusion--exclusion**: `Set.hitMissFilter` and its set-theoretic decompositions (`Set.hitMissFilter_eq_sdiff_iUnion`, `Set.hitMissFilter_cons_eq_sdiff`, `Set.hitMissFilter_union_subset`), measurability `MeasureTheory.measurableSet_hitMissFilter`, and the real and complex iterated-difference measure formulas `MeasureTheory.measureReal_hitMissFilter_eq_iterDiffOp` and `MeasureTheory.ofReal_measureReal_hitMissFilter_eq_iterDiffOp`.

**Main declarations**

- `Finset.sum_powerset_filter_neg_one_pow`, `Finset.sum_powerset_filter_neg_one_pow_add`, `Finset.sum_powerset_filter_neg_one_pow_sub`, `Finset.sum_powerset_mobius_inversion_filter`, `Finset.sum_powerset_mobius_inversion`, `Finset.sum_powerset_mobius_iff`.
- `Set.diffOp`, `Set.diffOp_def`, `Set.diffOp_apply`, `Set.iterDiffOp`, `Set.iterDiffOp_zero`, `Set.iterDiffOp_succ`, `Set.iterDiffOp_cons`, `Set.diffOp_comm`, `Set.diffOp_sub_self`, `Set.diffOp_empty`, `Set.map_diffOp`, `Set.map_iterDiffOp`, `Set.iterDiffOp_add`, `Set.iterDiffOp_sub`, `Set.iterDiffOp_neg`, `Set.iterDiffOp_smul`, `Set.iterDiffOp_eq_sum_powerset`, `Set.iterDiffOp_eq_zero_of_exists_subset`.
- `Set.hitMissFilter`, `Set.hitMissFilter_def`, `Set.mem_hitMissFilter_iff`, `Set.hitMissFilter_zero`, `Set.hitMissFilter_eq_sdiff_iUnion`, `Set.hitMissFilter_union_subset`, `Set.hitMissFilter_cons_eq_sdiff`.
- `MeasureTheory.measurableSet_hitMissFilter`, `MeasureTheory.measureReal_hitMissFilter_eq_iterDiffOp`, `MeasureTheory.ofReal_measureReal_hitMissFilter_eq_iterDiffOp`, `MeasureTheory.measureReal_hitMissFilter_eq_sum_powerset`.

**Literature-linked results**

- *theorem, exact match* — Inclusion–exclusion / Möbius inversion on the Boolean lattice of finite subsets. (4 declarations; Rota 1964; Stanley 2012)
- *theorem, exact match* — Successive set-union difference operators (Choquet alternating differences) and hit–miss filter events. (3 declarations; Choquet 1954; Molchanov 2017)
- *theorem, exact match* — Alternating powerset expansion of iterated difference operators and measure-theoretic hit–miss inclusion–exclusion. (3 declarations; Choquet 1954; Molchanov 2017)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Molchanov 2017](https://doi.org/10.1007/978-1-4471-7349-6), *Theory of Random Sets*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*


### Poset Constructions, Exponent-Lattice Möbius Bridges, and Stanley's Zeta Polynomials

`PaperLib.Order.MobiusInversion.ZetaPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MobiusInversion/ZetaPolynomial.lean) · 52 public theorems · 3 definitions · 958 lines

This module develops closed Möbius formulas on canonical order-theoretic constructions and Stanley's polynomial interpolation of convolution powers $\zeta^n$ over $\mathbb{Q}$:

- **Indexed finite products, linear orders, and disjoint sums**: `IncidenceAlgebra.pi`, product convolution and Möbius formulas, cover and linear-order evaluations (`mu_of_covBy`, `mu_linearOrder_apply`, `mu_nat_apply`), and disjoint-sum restriction on $\alpha \oplus \beta$.
- **Rota–Hall bounded suspension and prime-exponent lattices**: ray-finite `WithTop`/`WithBot` interval instances, boundary ray formulas and Euler characteristic on `WithBot (WithTop α)`, and closed `ι →₀ ℕ` Möbius evaluation bridged to `ArithmeticFunction.moebius` via `Nat.factorization`.
- **Stanley's zeta-power polynomial and reciprocity**: `IncidenceAlgebra.zetaPowerPoly` in $\mathbb{Q}[X]$ and `IncidenceAlgebra.zetaRatPow`, degree bound, $\mathbb{N}$-power and multichain interpolation, uniqueness, reciprocity $Z(a, b; -1) = \mu_{\mathbb{Q}}(a, b)$, group law $\zeta^{(r + s)} = \zeta^{(r)} * \zeta^{(s)}$, product multiplicativity, and Boolean closed form $Z(s, t; X) = X^{|t \setminus s|}$.

**Main declarations**

- `IncidenceAlgebra.pi`, `IncidenceAlgebra.pi_mul_pi`, `IncidenceAlgebra.mu_pi`, `IncidenceAlgebra.mu_linearOrder_apply`, `IncidenceAlgebra.mu_nat_apply`, `IncidenceAlgebra.mu_inl_inl`, `IncidenceAlgebra.mu_inr_inr`: products, chains, disjoint sums.
- `WithTop.instLocallyFiniteOrderOfLocallyFiniteOrderTop`, `WithBot.instLocallyFiniteOrderOfLocallyFiniteOrderBot`, `IncidenceAlgebra.mu_withBot_withTop_bot_coe`, `IncidenceAlgebra.mu_withBot_withTop_coe_top`, `IncidenceAlgebra.eulerChar_withBot_withTop`: Rota–Hall bounded suspension formulas.
- `IncidenceAlgebra.mu_finsupp_nat_apply`, `IncidenceAlgebra.mu_factorization_eq_moebius`, `IncidenceAlgebra.mu_zero_factorization_eq_moebius`: natural-exponent and factorization bridge.
- `IncidenceAlgebra.zetaPowerPoly`, `IncidenceAlgebra.zetaRatPow`, `IncidenceAlgebra.degree_zetaPowerPoly_le`, `IncidenceAlgebra.eval_natCast_zetaPowerPoly`, `IncidenceAlgebra.eval_neg_one_zetaPowerPoly`, `IncidenceAlgebra.zetaRatPow_add`, `IncidenceAlgebra.zetaPowerPoly_prod`, `IncidenceAlgebra.zetaPowerPoly_finset_of_subset`: Stanley's zeta-power polynomial, reciprocity, group law, and Boolean closed form.

**Literature-linked results**

- *theorem, exact match* — Product incidence algebra elements and Stanley's zeta polynomial Z(P, n) interpolating convolution powers ζ^n over ℚ. (3 declarations; Doubilet, Rota & Stanley 1972; Stanley 1976; Stanley 2012)
- *theorem, exact match* — Multiplicativity of the Möbius function on direct products, cover and linear-order values, bounded suspension Euler characteristic, and identification of μ on prime-exponent lattices with the classical arithmetic Möbius function. (7 declarations; Rota 1964; Stanley 2012)
- *theorem, exact match* — Polynomial interpolation Z(P, n) = ζ^n(a, b), evaluation Z(P, -1) = μ(a, b), convolution additivity, negative integer reciprocity, and product/Boolean-lattice formulas. (8 declarations; Doubilet, Rota & Stanley 1972; Stanley 1976; Stanley 2012)

**Sources**: [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Doubilet, Rota & Stanley 1972](https://doi.org/10.1525/9780520423671-020), *On the Foundations of Combinatorial Theory, VI; the Idea of Generating Function*; [Stanley 1976](https://doi.org/10.1016/0097-3165(76)90028-5), *Binomial posets, Möbius inversion, and permutation enumeration*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


