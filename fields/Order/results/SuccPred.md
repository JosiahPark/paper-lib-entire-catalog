# Succ Pred

Area `PaperLib.Order.SuccPred` of DeepMind's PaperLib: 5 modules, 384 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AllenIntervalAlgebra` | 84 | Orbital `ℤ`-Galaxy Condensation, Dedekind Completeness, and Allen's Interval Relation Algebra |
| `DiscreteGaloisGalaxy` | 79 | Discrete Successor-Predecessor Linear Orders, Galois Adjunction Calculus, |
| `GalaxyElementaryEquiv` | 57 | Discrete Linear Orders, SuccPred Galaxies, Lexicographic Z-Decomposition, and Equivalence |
| `GalaxyOrbitDecomposition` | 94 | Discrete Galaxy Orbit Decomposition and Lexicographic Preservation |
| `OrbitalDecomposition` | 70 | Orbital Decomposition of Discrete Linear Orders via Successor and Predecessor Iteration |

### Orbital `ℤ`-Galaxy Condensation, Dedekind Completeness, and Allen's Interval Relation Algebra

`PaperLib.Order.SuccPred.AllenIntervalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SuccPred/AllenIntervalAlgebra.lean) · 84 public theorems · 45 definitions · 1,466 lines

Flags: 1 formalization caveat

Formalizes three connected pillars for linear `SuccPred` orders and interval relation algebras, verified in Lean with standard Lean axioms:

1. **Orbital `ℤ`-Galaxy Decomposition**: `SuccOrder`/`PredOrder` and Archimedean properties on `Orbit L c`, `succPredLinearOrder_orbitalGalaxy_zIso`, and `IsSuccArchimedean L` criteria.
2. **Dedekind Completeness**: `IsDedekindComplete`, `discreteOrder_dedekindComplete_iff_finite`, `discreteOrder_noEndpoints_dedekindComplete_iff`, and witnesses `ℤ`, `Fin 2 ×ₗ ℤ`, `ℕ ⊕ₗ ℕᵒᵈ`.
3. **Allen's 13-Atom Algebra & Endpoint-Convex Closure**: `StrictInterval`, `AllenAtom`, `AllenRelation` (`RelationAlgebra`/`IsIntegral`), dense representation, `ℤ` counterexample, `allenThirteenRelations_compositionTable_assoc`, and `IsEndpointConvex` subalgebra closure.

**Public declarations** (extracted from source; the module docstring lists none)

`orbitSuccOrder`, `orbitPredOrder`, `orbitSuccOrder_succ_coe`, `orbitPredOrder_pred_coe`, `isSuccArchimedean_orbit`, `isPredArchimedean_orbit`, `succPredLinearOrder_orbitalGalaxy_zIso`, `isSuccArchimedean_iff_subsingleton_finiteOrbitQuotient`, `isSuccArchimedean_noEndpoints_orderIso_int`, `isSuccArchimedean_noEndpoints_iff_nonempty_orderIso_int`, `IsDedekindComplete`, `isDedekindComplete_def`, `isDedekindComplete_iff_forall_isGLB`, `isDedekindComplete_iff_both`, `discreteOrder_dedekindComplete_iff_subsingleton_galaxy`, `discreteOrder_dedekindComplete_iff_isSuccArchimedean`, `discreteOrder_dedekindComplete_iff_finite`, `discreteOrder_dedekindComplete_iff_finite_of_isMin_isMax`, `discreteOrder_noEndpoints_dedekindComplete_iff`, `isDedekindComplete_int`, `not_isDedekindComplete_finTwoLexInt`, `not_isDedekindComplete_natSumNatDual`, `StrictInterval`, `StrictInterval.map`, `StrictInterval.map_lo`, `StrictInterval.map_hi`, `StrictInterval.map_injective`, `AllenAtom`, `AllenAtom.allAtoms`, `AllenAtom.mem_allAtoms`, `AllenAtom.allAtoms_nodup`, `AllenAtom.card_eq_thirteen`, `AllenAtom.converse`, `AllenAtom.converse_converse`, `AllenAtom.endpointProfile`, `AllenAtom.endpointProfile_injective`, `AllenRelation`, `AllenRelation.ext_iff_toFun`, `AllenRelation.singleton`, `AllenRelation.singleton_toFun` …

**Literature-linked results**

- *theorem, close match* — Characterization of Dedekind-complete discrete linear orders as single-galaxy types (Z, N, N^op, or finite). (4 declarations; Rosenstein 1982)
- *theorem, exact match* — JEPD partition of interval pairs into 13 atoms, faithful relation-algebra representation over dense linear orders without endpoints, and failure of full composition table over Z. (6 declarations; Allen 1983)
- *theorem, exact match* — Closure of endpoint-convex relations under intersection, converse, and composition, with separating disjunction &lt; before | after >. (8 declarations; Nebel & Bürckert 1995)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Allen 1983](https://doi.org/10.1145/182.358434), *Maintaining knowledge about temporal intervals*; [Nebel & Bürckert 1995](https://doi.org/10.1145/200836.200848), *Reasoning about temporal relations: A maximal tractable subclass of Allen's interval algebra*


### Discrete Successor-Predecessor Linear Orders, Galois Adjunction Calculus,

`PaperLib.Order.SuccPred.DiscreteGaloisGalaxy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SuccPred/DiscreteGaloisGalaxy.lean) · 79 public theorems · 17 definitions · 1,388 lines

Galaxy Condensation, and Discrete Crossing

**Main declarations**

- `PaperLib.Order.FerrersEtaAlphaSucc.IsDiscreteLinearOrder`, `PaperLib.Order.FerrersEtaAlphaSucc.isDiscreteLinearOrder_iff_nonempty_succPred`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteLinearOrder_covBy_iff_succEq`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteLinearOrder_covBy_iff_predEq`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteLinearOrder_Ioo_eq_empty_iff_le_succ`, `PaperLib.Order.FerrersEtaAlphaSucc.int_isDiscreteLinearOrder`, `PaperLib.Order.FerrersEtaAlphaSucc.nat_isDiscreteLinearOrder`, `PaperLib.Order.FerrersEtaAlphaSucc.not_rat_isDiscreteLinearOrder`
- `PaperLib.Order.FerrersEtaAlphaSucc.succPred_galoisConnection_coverSplit`, `PaperLib.Order.FerrersEtaAlphaSucc.succPred_galoisConnection_coverSplit_dual`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisConnection_upper_eq_iff_coverSplit`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisConnection_lower_eq_iff_coverSplit`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisInsertion_left_right_eq_iff_strictMono`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisInsertion_strictMono_iff_pred_lt`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisCoinsertion_right_left_eq_iff_strictMono`, `PaperLib.Order.FerrersEtaAlphaSucc.galoisCoinsertion_strictMono_iff_lt_succ`, `PaperLib.Order.FerrersEtaAlphaSucc.int_mul_ediv_galoisConnection`, `PaperLib.Order.FerrersEtaAlphaSucc.intMulEdivGaloisCoinsertion`, `PaperLib.Order.FerrersEtaAlphaSucc.int_ediv_eq_iff_coverSplit`, `PaperLib.Order.FerrersEtaAlphaSucc.int_ceilDiv_mul_galoisConnection`, `PaperLib.Order.FerrersEtaAlphaSucc.intCeilDivMulGaloisInsertion`, `PaperLib.Order.FerrersEtaAlphaSucc.int_ceilDiv_eq_iff_coverSplit`
- `PaperLib.Order.FerrersEtaAlphaSucc.GalaxyRel`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxySetoid`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyCondensation`, `PaperLib.Order.FerrersEtaAlphaSucc.GalaxyQuotient`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyRel_iff_pred`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyClass_orderIso_classification`, `PaperLib.Order.FerrersEtaAlphaSucc.orderIso_galaxyQuotient_prodLex_int`, `PaperLib.Order.FerrersEtaAlphaSucc.orderIso_nat_or_nat_sumLex_prodLex_int`, `PaperLib.Order.FerrersEtaAlphaSucc.orderIso_natDual_or_prodLex_int_sumLex_natDual`, `PaperLib.Order.FerrersEtaAlphaSucc.orderIso_fin_or_nat_sumLex_prodLex_int_sumLex_natDual`
- `PaperLib.Order.FerrersEtaAlphaSucc.galaxyDist`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyDist?`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyDist_add`, `PaperLib.Order.FerrersEtaAlphaSucc.galaxyDist_symm`, `PaperLib.Order.FerrersEtaAlphaSucc.succPred_orderIso_preservesGalaxyDist`, `PaperLib.Order.FerrersEtaAlphaSucc.orderIsoGalaxyQuotientCongr`
- `PaperLib.Order.FerrersEtaAlphaSucc.discreteIVT_of_le_succ`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteCrossing_of_le_succ`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteFixedPoint_of_le_succ`, `PaperLib.Order.FerrersEtaAlphaSucc.discreteFixedPoint_of_monotone`, `PaperLib.Order.FerrersEtaAlphaSucc.exists_antitone_no_fixedPoint_finTwo`

**Literature-linked results**

- *theorem, close match* — Cover-splitting Galois adjunction criterion, four-type galaxy classification, and discrete intermediate-value and crossing theorems. (6 declarations; Rosenstein 1982; Davey & Priestley 2002)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Discrete Linear Orders, SuccPred Galaxies, Lexicographic Z-Decomposition, and Equivalence

`PaperLib.Order.SuccPred.GalaxyElementaryEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SuccPred/GalaxyElementaryEquiv.lean) · 57 public theorems · 17 definitions · 1,390 lines

Structural condensation theory and complete first-order classification of discrete linear orders:

1. **`SuccPred` galaxy equivalence and condensation**: `succPredGalaxyEquiv L x y` identifies elements separated by finitely many successor steps, giving order-convex quotient `SuccPredGalaxy L` (`succPredGalaxyCondensation L`) and archimedean fibers `g.Fiber`.
2. **Four-way classification (`SuccPredGalaxyClass`)**: Every `g.Fiber` is uniquely order-isomorphic to `ℤ`, `ℕ`, `ℕᵒᵈ`, or `Fin (k + 1)` by endpoint existence.
3. **Lexicographic `ℤ`-decompositions**: Any linear `SuccOrder` satisfies `L ≃o Σₗ g : SuccPredGalaxy L, g.Fiber`; when `[PredOrder L]`, unbounded orders decompose as `SuccPredGalaxy L ×ₗ ℤ`, and `[OrderBot] [NoMaxOrder]` orders as `ℕ ⊕ₗ ({g : SuccPredGalaxy L // ⊥ < g} ×ₗ ℤ)`.
4. **Ehrenfeucht–Fraïssé characterization (`discreteLinearOrder_elementaryEquiv_iff`, `discreteLinearOrder_elementaryEquiv_of_galaxies`)**: `M ≅[Language.order] N` iff `M, N` agree on emptiness, minimum/maximum existence, and `ENat.card`, with `ℤ`, `ℕ`, `ℕ ⊕ₗ ℕᵒᵈ` corollaries and witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`succPredGalaxyEquiv`, `succPredGalaxyEquiv_def`, `succPredGalaxyEquiv_iff`, `succPredGalaxyEquiv_refl`, `succPredGalaxyEquiv_symm`, `succPredGalaxyEquiv_comm`, `succPredGalaxyEquiv_le_iff`, `ordConnected_succPredGalaxyEquiv`, `succPredGalaxyEquiv_trans`, `succPredGalaxyEquiv_equivalence`, `succPredGalaxyEquiv_succ`, `succPredGalaxyEquiv_pred`, `succPredGalaxySetoid`, `succPredGalaxySetoid_def`, `succPredGalaxySetoid_rel_iff`, `succPredGalaxyCondensation`, `succPredGalaxyCondensation_def`, `succPredGalaxyCondensation_rel_iff`, `SuccPredGalaxy`, `mk`, `mk_def`, `surjective_mk`, `ind`, `ind₂`, `mk_eq_mk_iff`, `mk_le_mk_iff`, `mk_lt_mk_iff`, `bot_eq_mk_bot`, `top_eq_mk_top`, `Fiber`, `fiber_def`, `mem_fiber_iff`, `ordConnected_fiberSet`, `coe_succ_fiber`, `isMax_fiber_iff`, `noMaxOrder_fiber_of_ne_top`, `coe_pred_fiber`, `isMin_fiber_iff`, `noMinOrder_fiber_of_ne_bot`, `SuccPredGalaxyClass` …

**Literature-linked results**

- *theorem, close match* — First-order elementary equivalence invariants of discrete linear orders (unbounded -> Z, bottom-only -> N, bounded infinite -> N + N^op). (6 declarations; Ladner 1977; Rosenstein 1982; Chang & Keisler 1990)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; Chang & Keisler 1990, *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Ladner 1977](https://doi.org/10.1016/s0019-9958(77)90443-0), *Application of model theoretic games to discrete linear orders and finite automata*


### Discrete Galaxy Orbit Decomposition and Lexicographic Preservation

`PaperLib.Order.SuccPred.GalaxyOrbitDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SuccPred/GalaxyOrbitDecomposition.lean) · 94 public theorems · 25 definitions · 1,425 lines

Develops the discrete reachability galaxy decomposition of linear `SuccOrder`/`PredOrder` types, classifies each galaxy as a convex integer interval and as `ℤ`, `ℕ`, `ℕᵒᵈ`, or `Fin n` (`0 < n`), reconstructs the ambient order lexicographically over its galaxy quotient, and proves lifting and quotient-collapsing of discrete successor-predecessor structures under lexicographic products.

**Main definitions and results**

- `PaperLib.Order.GalaxyHigmanBourbakiWitt.sameGalaxy`, `succPred_sameGalaxy_equivRelation_convex`: discrete reachability equivalence relation with convex classes.
- `PaperLib.Order.GalaxyHigmanBourbakiWitt.sameGalaxyCondensation`, `GalaxyQuotient`, `GalaxyQuotient.Fiber`: galaxy condensation and its nonempty archimedean discrete fibers.
- `PaperLib.Order.GalaxyHigmanBourbakiWitt.GalaxyType`, `linearSuccPred_galaxyIso_intInterval`: exact four-way classification into `Set.univ`, `Set.Ici 0`, `Set.Iic 0`, and `Set.Icc 0 k` (or `ℤ`, `ℕ`, `ℕᵒᵈ`, `Fin n`).
- `PaperLib.Order.GalaxyHigmanBourbakiWitt.galaxySigmaLexOrderIso`, `lexProdIntOrderIso_of_noEndpoints`, `natSumLexProdIntOrderIso_of_orderBot_noMax`: lexicographic reconstruction over `GalaxyQuotient L`.
- `PaperLib.Order.GalaxyHigmanBourbakiWitt.prodLexSuccOrder`, `prodLexPredOrder`, `sigmaLexSuccOrder`, `sigmaLexPredOrder`, `sameGalaxy_prodLex_iff`, `galaxyQuotientProdLexOrderIso`: lifting and collapsing of discrete successor-predecessor structures on lexicographic products.

**Literature-linked results**

- *theorem, close match* — Convexity and canonical isomorphism of galaxy fibers, and lexicographic reconstruction with/without endpoints. (5 declarations; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*


### Orbital Decomposition of Discrete Linear Orders via Successor and Predecessor Iteration

`PaperLib.Order.SuccPred.OrbitalDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SuccPred/OrbitalDecomposition.lean) · 70 public theorems · 13 definitions · 1,400 lines

Develops the finite-distance orbital equivalence relation on linear successor-predecessor orders, classifies its equivalence classes into the four discrete chain types (`ℤ`, `ℕ`, `ℕᵒᵈ`, and nonempty finite chains `Fin k`), establishes the lexicographic decomposition `L ≃o Quotient (finiteOrbitEquiv L) ×ₗ ℤ` for endless discrete linear orders together with its converse recovery on `Q ×ₗ ℤ`, constructs nonstandard countable discrete models `ℚ ×ₗ ℤ` and `ℕ ⊕ₗ (ℚ ×ₗ ℤ)`, and packages orbital induction and Galois-connection compatibility under standard Lean axioms.

**Main declarations**

- `PaperLib.Order.CantorSuccMacNeille.finiteOrbitEquiv`: finite-distance orbit equivalence relation on a linear successor-predecessor order, characterized via `Order.succ`-iterates, `Order.pred`-iterates, `Order.SuccPowRel`, and `PaperLib.Order.FiniteIntervalRel Set.univ`.
- `PaperLib.Order.CantorSuccMacNeille.instLinearOrderFiniteOrbitQuotient`, `PaperLib.Order.CantorSuccMacNeille.finiteOrbitQuotientOrderIsoDiscreteSkeleton`: induced linear order on `Quotient (finiteOrbitEquiv L)` and order isomorphism with `Order.DiscreteSkeleton L`.
- `PaperLib.Order.CantorSuccMacNeille.Orbit`, `PaperLib.Order.CantorSuccMacNeille.orbit_classification`: complete four-way classification of orbital equivalence classes into `ℤ`, `ℕ`, `ℕᵒᵈ`, and `Fin k` (`0 < k`).
- `PaperLib.Order.CantorSuccMacNeille.discreteNoEndpointsEquivLexWithIntOfSection`, `PaperLib.Order.CantorSuccMacNeille.discreteNoEndpoints_equiv_lexWithInt`, `PaperLib.Order.CantorSuccMacNeille.finiteOrbitQuotientProdLexIntOrderIso`: lexicographic product structure theorem for endless discrete linear orders and converse quotient recovery for `Q ×ₗ ℤ`.
- `PaperLib.Order.CantorSuccMacNeille.ratLexInt_countable`, `PaperLib.Order.CantorSuccMacNeille.ratLexInt_discreteEndlessModel`, `PaperLib.Order.CantorSuccMacNeille.ratLexIntQuotientOrderIsoRat`, `PaperLib.Order.CantorSuccMacNeille.isEmpty_ratLexInt_orderIso_int`, `PaperLib.Order.CantorSuccMacNeille.natSumRatLexInt_peanoLikeModel`, `PaperLib.Order.CantorSuccMacNeille.natSumRatLexIntQuotientOrderIsoWithBotRat`, `PaperLib.Order.CantorSuccMacNeille.isEmpty_natSumRatLexInt_orderIso_nat`: nonstandard countable models `ℚ ×ₗ ℤ` and `ℕ ⊕ₗ (ℚ ×ₗ ℤ)` with discrete order topology.
- `PaperLib.Order.CantorSuccMacNeille.finiteOrbit_induction`, `PaperLib.Order.CantorSuccMacNeille.finiteOrbit_le_induction`, `PaperLib.Order.CantorSuccMacNeille.gc_pred_succ_linear`, `PaperLib.Order.CantorSuccMacNeille.pred_le_iff_le_succ`, `PaperLib.Order.CantorSuccMacNeille.succ_max_eq`, `PaperLib.Order.CantorSuccMacNeille.pred_min_eq`, `PaperLib.Order.CantorSuccMacNeille.pred_succ_eq_of_not_isMax`, `PaperLib.Order.CantorSuccMacNeille.succ_pred_eq_of_not_isMin`, `PaperLib.Order.CantorSuccMacNeille.pred_succ_eq`, `PaperLib.Order.CantorSuccMacNeille.succ_pred_eq`: orbital induction principles and Galois-connection compatibility.

**Literature-linked results**

- *theorem, close match* — Fourfold classification of discrete orbits into Z, N, N^op, Fin k, lexicographic representation Q x Z, and nonstandard countable discrete models. (7 declarations; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; Enderton 1977, *Elements of Set Theory*


