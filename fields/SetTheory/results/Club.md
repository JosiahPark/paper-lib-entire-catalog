# Club

Area `PaperLib.SetTheory.Club` of DeepMind's PaperLib: 3 modules, 216 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BooleanGenericForcingInterop/BooleanUltrafilterBridge` | 60 | Boolean-Valued Name and Generic-Ultrafilter Forcing Bridge |
| `FodorUlamStationary/FodorUlamSplit` | 48 | Club Sets, Diagonal Intersections, Fodor's Lemma, and Solovay–Ulam Stationary Partitions |
| `StationaryFodor/DiagonalInterFodorUlam` | 108 | Club Sets, Diagonal Intersection, Fodor's Pressing-Down Lemma, and Ulam's Stationary Decomposition |

### Boolean-Valued Name and Generic-Ultrafilter Forcing Bridge

`PaperLib.SetTheory.Club.BooleanGenericForcingInterop.BooleanUltrafilterBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Club/BooleanGenericForcingInterop/BooleanUltrafilterBridge.lean) · 60 public theorems · 17 definitions · 1,342 lines

Semantic interoperability connecting poset-level generic ultrafilter names (`GenericUltrafilter`), regular-open Boolean completions (`RegularOpenAlgebra`), generic filter valuations (`evalPName` and `BVSet.evalZF`), ordinal-rank induction on `PName`, and Baumgartner's ground-club outer approximation and stationary-set preservation for ccc forcing over standard Lean axioms.

**Main declarations**

- `roFilter`, `roFilter_isProper`, `evalTwoValuedQuotient`: regular-open filter induced by an order filter, prime extensions, and two-valued `Set Ω → Bool` quotient homomorphisms.
- `canonicalSetEmbed`, `genericUltrafilterPName`, `bvMem_checkPName_genericUltrafilterPName`, `genericUltrafilter_forcesMem_iff_bvalMem`: Scott–Solovay `PName` realization of `GenericUltrafilter` and exact correspondence between `ForcesMem` and `roFilter`.
- `evalPName_mem_iff_bvMem_mem_roFilter`, `truth_lemma_roFilter`, `evalZF_mem_iff_bvalMem_eval`: Truth Lemma bridge across `evalPName`, `BVSet.bvVal`, and `BVSet.evalZF`.
- `genericUltrafilter_negation_denseBelow`: negation and dense-below characterization.
- `pnameRank`, `pnameRankRec`, `pname_rankInduction`, `pname_rankInduction_checkEmbed_simp`: ordinal rank and rank induction on `PName`, preserving `ZFSet.rank` on check names.
- `BVIsUnboundedInOrdBelow`, `BVIsClosedInOrdBelow`, `BVIsClubInOrdBelow`, `baumgartner_groundClub_outerApprox`, `cccForcing_preserves_groundClubCofinal`: Boolean-valued clubs, first-order formulas, Baumgartner's outer approximation, and ccc stationary preservation.

**Literature-linked results**

- *theorem, exact match* — Equivalence between poset forcing and Boolean-valued forcing semantics, including the Truth Lemma over regular-open filters and P-name rank induction. (8 declarations; Bell 2005)
- *theorem, exact match* — Baumgartner's ground-club outer approximation lemma for ccc forcings and resulting preservation of stationarity / cofinality of ground-model clubs. (6 declarations; Baumgartner 1983)

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*


### Club Sets, Diagonal Intersections, Fodor's Lemma, and Solovay–Ulam Stationary Partitions

`PaperLib.SetTheory.Club.FodorUlamStationary.FodorUlamSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Club/FodorUlamStationary/FodorUlamSplit.lean) · 48 public theorems · 5 definitions · 790 lines

This module develops order-isomorphism invariance and club-intersection closure for Mathlib's `IsClub` and `IsStationary`, diagonal intersections `PaperLib.SetTheory.Club.ordinalDiagInter`, diagonal unions `PaperLib.SetTheory.Club.ordinalDiagUnion`, the `< κ`-complete normal club filter `PaperLib.SetTheory.Club.ordinalClubFilter`, specializations and corollaries of Fodor's pressing-down lemma, and the Solovay–Ulam stationary splitting theorem for successor cardinals, built directly over `IsClub`, `IsStationary`, `Order.cof`, `IsRegularCardinalOrder`, `Cardinal`, `Ordinal`, and `Filter` under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Club.ordinalDiagInter`: diagonal intersection `Δ_{γ} C_γ = {β | ∀ γ < β, β ∈ C γ}`.
- `PaperLib.SetTheory.Club.ordinalDiagUnion`: diagonal union `∇_{γ} S_γ = {β | ∃ γ < β, β ∈ S γ}`.
- `PaperLib.SetTheory.Club.ordinalClubFilter`: the club filter of supersets of club sets.
- `PaperLib.SetTheory.Club.succPredecessorInj`: chosen injections `Set.Iio β ↪ μ.ord.ToType` for `β : (Order.succ μ).ord.ToType`.
- `PaperLib.SetTheory.Club.succUlamMatrix`: the `μ × μ⁺` Ulam matrix on `(Order.succ μ).ord.ToType`.

**Main results**

- `PaperLib.SetTheory.Club.OrderIso.isClub_iff`, `PaperLib.SetTheory.Club.IsStationary.inter_club`, and `PaperLib.SetTheory.Club.OrderIso.isStationary_iff`: order-isomorphism invariance of `IsClub` and `IsStationary`, and stability of stationary sets under club intersection when `Order.cof α ≠ ℵ₀`.
- `PaperLib.SetTheory.Club.ordinalClubFilter_sInter_mem`, `PaperLib.SetTheory.Club.ordinalClubFilter_iInter_mem`, `PaperLib.SetTheory.Club.isClub_ordinalDiagInter`, and `PaperLib.SetTheory.Club.ordinalClubFilter_diagInter_mem`: `< Order.cof α`-completeness and normality of the club filter when `Order.cof α ≠ ℵ₀`, with specializations to `κ.ord.ToType` for uncountable regular cardinals `κ`.
- `PaperLib.SetTheory.Club.fodor_regressive_constantOnStationary_regular`, `PaperLib.SetTheory.Club.exists_isStationary_inter_of_subset_ordinalDiagUnion`, and `PaperLib.SetTheory.Club.exists_isStationary_preimage_of_card_range_lt_cof`: Fodor's pressing-down lemma on `κ.ord.ToType`, diagonal-union stationary selection, and `< Order.cof α`-valued pigeonhole.
- `PaperLib.SetTheory.Club.solovayUlam_successor_stationaryPartition`: every stationary subset of a successor cardinal `μ⁺` (`ℵ₀ ≤ μ`) partitions into `μ⁺`-many pairwise disjoint stationary subsets, together with the `Set.univ` and `ℵ₁` corollaries.
- `PaperLib.SetTheory.Club.isClub_isSuccLimit`, `PaperLib.SetTheory.Club.isStationary_isSuccLimit_alephOne`, `PaperLib.SetTheory.Club.not_isStationary_even_nat`, and `PaperLib.SetTheory.Club.not_isStationary_nat_pred_fiber`: limit-ordinal club properties on uncountable well-orders and sharpness counterexamples on `ℕ` (`Order.cof ℕ = ℵ₀`).

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Club Sets, Diagonal Intersection, Fodor's Pressing-Down Lemma, and Ulam's Stationary Decomposition

`PaperLib.SetTheory.Club.StationaryFodor.DiagonalInterFodorUlam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Club/StationaryFodor/DiagonalInterFodorUlam.lean) · 108 public theorems · 11 definitions · 1,106 lines

This module develops the theory of closed unbounded (club) and stationary subsets on linearly ordered sets and regular cardinal orders under standard Lean axioms, building on `Mathlib.SetTheory.Cardinal.Cofinality.Club`, `PaperLib.SetTheory.Cardinal.ClubFilter`, `PaperLib.SetTheory.Cardinal.NormalIdeal`, and `PaperLib.SetTheory.Cardinal.UlamMatrix`.

**Main definitions**

- `LogicSetTheory.ClubRealizability.IsClubSet`, `LogicSetTheory.ClubRealizability.IsStationarySet`: canonical abbreviations for `IsClub` and `IsStationary`.
- `LogicSetTheory.ClubRealizability.diagonalInter`, `LogicSetTheory.ClubRealizability.diagonalUnion`: diagonal intersection and diagonal union on strict orders.
- `LogicSetTheory.ClubRealizability.IsNonStationarySet`, `LogicSetTheory.ClubRealizability.clubFilter`, `LogicSetTheory.ClubRealizability.nonStationaryIdeal`: non-stationary predicate, club filter, and dual non-stationary ideal.
- `LogicSetTheory.ClubRealizability.closurePoints`, `LogicSetTheory.ClubRealizability.closurePointsFamily`: closure points of functions and small families.
- `LogicSetTheory.ClubRealizability.ulamSuccPredecessorInj`, `LogicSetTheory.ClubRealizability.ulamMatrixSucc`: general `μ × μ⁺` Ulam matrix on `(Order.succ μ).ord.ToType`.

**Main results**

- `LogicSetTheory.ClubRealizability.compl_diagonalInter`, `LogicSetTheory.ClubRealizability.compl_diagonalUnion`: De Morgan complement dualities for diagonal operations.
- `LogicSetTheory.ClubRealizability.club_closed_smallInter_diagonalInter`, `LogicSetTheory.ClubRealizability.isNonStationarySet_diagonalUnion`: closure of clubs and the non-stationary ideal under small and diagonal operations.
- `LogicSetTheory.ClubRealizability.isClubSet_closurePoints`, `LogicSetTheory.ClubRealizability.isClubSet_isLimitElement`: clubness of closure points and limit elements in uncountable regular cardinal orders.
- `LogicSetTheory.ClubRealizability.fodor_pressingDown_constant_stationary`: Fodor's pressing-down lemma, diagonal-union equivalence, small-range pigeonhole variant, and pressing-down on clubs.
- `LogicSetTheory.ClubRealizability.ulam_aleph_one_stationary_decomposition`, `LogicSetTheory.ClubRealizability.ulam_aleph_one_stationary_partition`, `LogicSetTheory.ClubRealizability.ulam_succ_stationary_partition`: Ulam's stationary decomposition and full partition of `(ℵ₁ : Cardinal.{u}).ord.ToType` and `(Order.succ μ).ord.ToType` for every infinite cardinal `μ`, with non-vacuity witnesses on `ω₁` and sharpness counterexamples on `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Normality and small-intersection closure of the club filter, clubness of closure points, and Fodor's pressing-down lemma (Fodor 1956). (8 declarations; Kunen 1980)
- *theorem, exact match* — Ulam's stationary decomposition theorem: every successor cardinal κ⁺ (including ℵ₁) splits into κ⁺ pairwise disjoint stationary subsets via an Ulam matrix. (5 declarations; Ulam 1930)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Ulam 1930](https://doi.org/10.4064/fm-16-1-140-150), *Zur Masstheorie in der allgemeinen Mengenlehre*


