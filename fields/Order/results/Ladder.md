# Ladder

Area `PaperLib.Order.Ladder` of DeepMind's PaperLib: 3 modules, 203 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Continuity` | 81 | Ladder Way-Below, Generalized Continuity, Openness, Stability, and Algebraicity |
| `Defs` | 78 | Ladders, Small-Fiber Classes, Ladder Extrema, and Filteredness |
| `Ideal` | 44 | Ladder Completions, Ideals, Filters, and Finite Bridges |

### Ladder Way-Below, Generalized Continuity, Openness, Stability, and Algebraicity

`PaperLib.Order.Ladder.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ladder/Continuity.lean) · 81 public theorems · 14 definitions · 980 lines

This module develops generalized domain-theoretic continuity and algebraicity parameterized by discrete ladders (`Order.Ladder`), building on `PaperLib.Order.Ladder.Defs` and `PaperLib.Order.Ladder.Ideal`:

- `Order.LadderWayBelow`: the `α`-way-below relation `x ≪_α y`, sections `Order.twoHeadDownSet` and `Order.twoHeadUpSet`, order compatibility, ladder monotonicity, and `OrderIso` invariance.
- `Order.IsLadderContinuous`: `α`-continuous posets, `Order.twoHeadDown`, the adjunction string `twoHeadDown α P ⊣ LadderIdeal.liftHom hP OrderHom.id ⊣ LadderIdeal.principalHom α P` (`Order.isLadderContinuous_iff_exists_galoisConnection`), interpolation (`Order.LadderWayBelow.exists_between`), and `OrderIso` invariance.
- `Order.IsLadderOpen`, `Order.IsLadderClosed`, `Order.IsLadderCoOpen`: `α`-open, `α`-closed, and `α`-co-open sets, union closure, preimages under `PreservesLadderFilteredSup`, and the way-below basis characterization on `α`-continuous posets.
- Base cases at `Order.Ladder.all` (`∞`) and `Order.Ladder.finite` (`ω`), recovering `≤` and continuous dcpos (`Order.IsDirectedComplete`, `Order.IsContinuousPreorder`, `Order.WayBelow`).
- `Order.IsLadderStablyContinuous`, `Order.IsLadderCompact`, `Order.LadderCompactElements`, and `Order.IsLadderAlgebraic`: `α`-stable `β`-continuity (`PreservesLadderInf α (twoHeadDown β P)`), `β`-compact elements, ideal algebraicity (`Order.ladderCompactElementsIdealOrderIso`), and the characterization of `β`-algebraic posets (`Order.isLadderAlgebraic_iff`).

**Main declarations**

- `Order.LadderWayBelow`, `Order.twoHeadDownSet`, `Order.twoHeadUpSet`, `Order.LadderWayBelow.le`, `Order.LadderWayBelow.mono`, `Order.LadderWayBelow.of_le`, `OrderIso.ladderWayBelow_iff`.
- `Order.IsLadderContinuous`, `Order.twoHeadDown`, `Order.galoisConnection_liftHom_principalHom`, `Order.galoisConnection_twoHeadDown_liftHom`, `Order.isLadderContinuous_iff_exists_galoisConnection`, `Order.LadderWayBelow.exists_between`, `Order.IsLadderContinuous.of_orderIso`, `Order.isLadderContinuous_iff_of_orderIso`.
- `Order.IsLadderOpen`, `Order.IsLadderClosed`, `Order.IsLadderCoOpen`, `Order.isLadderOpen_twoHeadUpSet`, `Order.isLadderOpen_iff_exists_wayBelow`, `Order.isLadderOpen_iff_eq_biUnion_twoHeadUpSet`.
- `Order.isLadderFiltered_all_iff`, `Order.hasLadderFilteredSup_all`, `Order.ladderWayBelow_all_iff`, `Order.isLadderContinuous_all`, `Order.isLadderOpen_all_iff`, `Order.isLadderFiltered_finite_iff`, `Order.hasLadderFilteredSup_finite_iff`, `Order.ladderWayBelow_finite_iff`, `Order.isLadderContinuous_finite_iff`, `Order.isLadderOpen_finite_iff`.
- `Order.IsLadderStablyContinuous`, `Order.isLadderStablyContinuous_iff_preservesLadderInf`, `Order.IsLadderCompact`, `Order.LadderCompactElements`, `Order.IsLadderAlgebraic`, `Order.isLadderContinuous_ladderIdeal`, `Order.ladderWayBelow_ladderIdeal_iff`, `Order.isLadderCompact_ladderIdeal_iff`, `Order.ladderCompactElementsIdealOrderIso`, `Order.isLadderAlgebraic_iff_exists_isLadderCompact_between`, `Order.isLadderAlgebraic_iff`.

**Literature-linked results**

- *theorem, close match* — Left-adjoint characterization of generalized continuity, way-below interpolation, way-below basis for generalized Scott-open sets, and ideal-completion representation of generalized algebraic posets. (5 declarations; Bandelt & Erné 1983; Erné 1999; Gierz, Hofmann, Keimel et al. 1980)
- *theorem, exact match* — Specialization of ladder continuity at Ladder.finite (ω) to classical directed-complete continuous posets, Scott-open sets, and compact elements. (4 declarations; Scott 1972; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Bandelt & Erné 1983](https://doi.org/10.1016/0022-4049(83)90057-9), *The category of Z-continuous posets*; [Erné 1999](https://doi.org/10.1023/a:1008657800278), *Z-Continuous Posets and Their Topological Manifestation*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Scott 1972](https://doi.org/10.1007/bfb0073967), *Continuous lattices*


### Ladders, Small-Fiber Classes, Ladder Extrema, and Filteredness

`PaperLib.Order.Ladder.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ladder/Defs.lean) · 78 public theorems · 26 definitions · 960 lines

This module develops discrete ladders (`Order.Ladder`) as universe-relative classes of index sets containing a singleton and closed under quotients (surjections) and dependent sums. Every ladder induces corresponding notions of small joins and meets (`Order.HasLadderSup`, `Order.HasLadderInf`), ladder-filtered preorders and subsets (`Order.IsLadderFiltered`, `Order.IsLadderFilteredOn`), ladder-filtered suprema and infima (`Order.HasLadderFilteredSup`, `Order.HasLadderFilteredInf`), and preservation predicates (`Order.PreservesLadderSup`, `Order.PreservesLadderInf`, `Order.PreservesLadderFilteredSup`, `Order.PreservesLadderFilteredInf`).

**Main declarations**

- `Order.Ladder`: class of `Type u` index sets containing `PUnit.{u + 1}` and closed under surjective images and dependent sums, with `PartialOrder`, `BoundedOrder`, and helpers `Order.Ladder.mem_unique`, `Order.Ladder.mem_of_equiv`, `Order.Ladder.mem_of_nonempty_subtype`, and `Order.Ladder.mem_of_mono_mem`.
- Canonical ladders: `Order.Ladder.singleton` (`0`), `Order.Ladder.subsingleton` (`0⁺`), `Order.Ladder.all` (`∞`), `Order.Ladder.nonempty` (`∞*`), `Order.Ladder.ofRegularCardinal` (`κ`), `Order.Ladder.ofRegularCardinalNonempty` (`κ*`), `Order.Ladder.finite` (`ω`), and `Order.Ladder.finiteNonempty` (`ω*`).
- `Order.Ladder.HasSmallFibers`, `Order.Ladder.SmallFiberClass`, `Order.Ladder.equivSmallFiberClass`: equivalence between ladders and small-fiber classes of maps.
- `Order.HasLadderSup`, `Order.HasLadderInf`, `Order.ladderSup`, `Order.ladderInf`, `Order.IsLadderFiltered`, `Order.IsLadderFilteredOn`, `Order.HasLadderFilteredSup`, `Order.HasLadderFilteredInf`, `Order.ladderFilteredSup`, `Order.ladderFilteredInf`, `Order.PreservesLadderSup`, `Order.PreservesLadderInf`, `Order.PreservesLadderFilteredSup`, and `Order.PreservesLadderFilteredInf`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Bandelt & Erné 1983](https://doi.org/10.1016/0022-4049(83)90057-9), *The category of Z-continuous posets*; [Erné 1999](https://doi.org/10.1023/a:1008657800278), *Z-Continuous Posets and Their Topological Manifestation*


### Ladder Completions, Ideals, Filters, and Finite Bridges

`PaperLib.Order.Ladder.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ladder/Ideal.lean) · 44 public theorems · 16 definitions · 656 lines

This module constructs complete lattices from ladder joins and ladder-filtered suprema (`Order.completeLatticeOfHasLadderSupOfHasLadderFilteredSup`), develops ladder ideals and filters (`Order.IsLadderIdeal`, `Order.IsLadderFilter`, `Order.LadderIdeal`, `Order.LadderFilter`), proves the universal property of the `α`-ideal completion (`Order.LadderIdeal.liftEquiv`), establishes closure of `Order.LadderIdeal` under joins and meets and of `Order.LadderFilter` under filtered suprema and dual filtered infima, and bridges `Order.Ladder.finite` to `Order.Ideal` and `Order.PFilter`.

**Main declarations**

- `Order.completeLatticeOfHasLadderSupOfHasLadderFilteredSup`: complete lattice instance on a poset having `β`-joins and `β`-filtered suprema.
- `Order.IsLadderIdeal`, `Order.IsLadderFilter`, `Order.LadderIdeal`, `Order.LadderFilter`: `α`-ideals and `α`-filters on a preorder `P`, with principal embeddings `Order.LadderIdeal.principal`, `Order.LadderIdeal.principalHom`, and `Order.LadderFilter.principal`.
- `Order.hasLadderFilteredSup_ladderIdeal`, `Order.LadderIdeal.lift`, `Order.LadderIdeal.liftEquiv`, `Order.hasLadderSup_ladderIdeal_of_le`, `Order.hasLadderInf_ladderIdeal`: `α`-filtered completeness, universal property, and joins/meets of ladder ideals.
- `Order.LadderFilter.orderIsoIdealDual`, `Order.hasLadderFilteredSup_ladderFilter`, `Order.hasLadderFilteredInf_ladderFilter_dual`: duality with ideals and filtered completeness of ladder filters.
- `Order.isLadderFilteredOn_finite_iff`, `Order.isLadderIdeal_finite_iff_isIdeal`, `Order.isLadderFilter_finite_iff_isPFilter`, `Order.ladderIdealFiniteOrderIso`, `Order.ladderFilterFiniteOrderIso`: identification of `Order.Ladder.finite` filtered subsets, ideals, and filters with directedness, `Order.Ideal`, and `Order.PFilter`.

**Literature-linked results**

- *theorem, broader than source* — A poset having both β-small joins and β-filtered suprema is a complete lattice (generalizing finite joins + directed suprema). (1 declaration; Gierz, Hofmann, Keimel et al. 1980; Adámek & Rosický 1994)
- *theorem, exact match* — Identification of Ladder.finite-ideals and filters with standard order ideals and filters. (4 declarations; Gierz, Hofmann, Keimel et al. 1980; Davey & Priestley 2002)

**Sources**: [Bandelt & Erné 1983](https://doi.org/10.1016/0022-4049(83)90057-9), *The category of Z-continuous posets*; [Erné 1999](https://doi.org/10.1023/a:1008657800278), *Z-Continuous Posets and Their Topological Manifestation*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


