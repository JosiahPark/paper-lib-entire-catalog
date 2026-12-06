# Plane Permutation

Area `PaperLib.Combinatorics.PlanePermutation` of DeepMind's PaperLib: 2 modules, 129 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Plane Permutations and Block Interchanges |
| `Doubling` | 61 | Doubling Construction and Associated Uncolored Ribbon Graph |

### Plane Permutations and Block Interchanges

`PaperLib.Combinatorics.PlanePermutation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePermutation/Basic.lean) · 68 public theorems · 12 definitions · 708 lines

Flags: 2 formalization caveats

A **plane permutation** on a type `α` is a pair `P = (s, π)` of permutations of `α`, typically equipped with a single-cycle top row `s` (`P.IsSingleCycle`, meaning `TauCeti.orbitCount P.s = 1`). Its **diagonal** permutation `P.diagonal = P.s * P.π⁻¹` satisfies the two-row cyclic relation `P.diagonal (P.π ((P.s ^ k) x₀)) = (P.s ^ (k + 1)) x₀`.

**Main declarations**

- `PlanePerm`: pairs `(s, π)` of permutations of `α`, with equivalence transport `PlanePerm.mapEquiv` and bridge `PlanePerm.toPermutationTriple` to `TauCeti.PermutationTriple`.
- `PlanePerm.diagonal`: the diagonal permutation `P.s * P.π⁻¹`, with cyclic two-row identities `PlanePerm.diagonal_apply_π`, `PlanePerm.diagonal_apply_π_pow`, `PlanePerm.diagonal_apply_π_zpow`, and `PlanePerm.diagonal_apply_π_pow_pred`.
- `PlanePerm.IsSingleCycle`: single-cycle predicate `TauCeti.orbitCount P.s = 1`, with equivalence transport `PlanePerm.isSingleCycle_mapEquiv_iff`, transitive characterization `PlanePerm.isSingleCycle_iff_forall_sameCycle`, and nontrivial `Fin 3` witnesses `PlanePerm.isSingleCycle_finRotate_three`, `PlanePerm.not_isSingleCycle_one_fin_three`, and `PlanePerm.exists_isSingleCycle_and_not_isSingleCycle_fin_three`.
- `PlanePerm.actPerm`, `PlanePerm.transformTop`, `PlanePerm.blockInterchange`: top-row re-indexing, diagonal-preserving top-row transformations, and the 2-transposition block-interchange operation `P.blockInterchange u₁ v₁ u₂ v₂` with its `±2` orbit-count bounds `PlanePerm.orbitCount_blockInterchange_π_le` and `PlanePerm.orbitCount_π_le_blockInterchange`.
- `blockInterchangeFwdVal`, `blockInterchangeInvVal`, `blockInterchangePerm`, `finPredIdx`, and `blockInterchangePerm_conj_finRotate`: explicit 2-block transposition on `Fin (m + 1)` conjugating `finRotate (m + 1)` to `finRotate (m + 1) * Equiv.swap (finPredIdx i) (finPredIdx k) * Equiv.swap j l`.

**Literature-linked results**

- *theorem, close match* — Two-row cyclic identities for plane permutations, correspondence with 3-constellations, and cycle-count change bounds under block interchanges. (68 declarations; Christie 1996; Lando & Zvonkin 2004)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Christie 1996](https://doi.org/10.1016/s0020-0190(96)00155-x), *Sorting permutations by block-interchanges*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Doubling Construction and Associated Uncolored Ribbon Graph

`PaperLib.Combinatorics.PlanePermutation.Doubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePermutation/Doubling.lean) · 61 public theorems · 8 definitions · 669 lines

Given a plane permutation `P = (s, π)` on a type `α`, its **doubled plane permutation** `P.doubled = (P.doubledS, P.doubledPi)` on `α ⊕ α` inserts a barred copy `Sum.inr x` immediately after each unbarred element `Sum.inl x` in the cycle order of `P.s`, and pairs `P.π` on the left summand with `P.doubledPiBar = P.π⁻¹ * P.s` on the right summand. Its diagonal `P.doubled.diagonal` swaps `Sum.inl (P.π x)` with `Sum.inr x` and is unconditionally a fixed-point-free involution (`TauCeti.IsPerfectMatching`).

**Main declarations**

- `PlanePerm.doubledS`, `PlanePerm.doubledPiBar`, `PlanePerm.doubledPi`, `PlanePerm.doubled`: the doubling construction `(ŝ, π̂)` on `α ⊕ α`.
- `PlanePerm.isPerfectMatching_diagonal_doubled`: `P.doubled.diagonal` is a fixed-point-free involution swapping `Sum.inl (P.π x)` and `Sum.inr x`.
- `PlanePerm.doubledPiBar_eq_conj_diagonal`, `PlanePerm.π_apply_doubledPiBar`, `PlanePerm.doubledSOrbitEquiv`, `PlanePerm.orbitCount_doubledS`, `PlanePerm.isSingleCycle_doubled_iff`, `PlanePerm.orbitCount_doubledPiBar`, `PlanePerm.orbitCount_doubledPi`: conjugacy and orbit-count conservation under doubling.
- `PlanePerm.toRibbonGraph`: canonical `PaperLib.RibbonGraph` attached to a finite plane permutation, with cell counts (`PlanePerm.vertexCount_toRibbonGraph`, `PlanePerm.edgeCount_toRibbonGraph`, `PlanePerm.faceCount_toRibbonGraph`), Euler characteristic (`PlanePerm.eulerChar_toRibbonGraph`), connectedness (`PlanePerm.IsSingleCycle.isConnected_toRibbonGraph`), and genus formulas (`PlanePerm.IsSingleCycle.two_sub_two_mul_genus_toRibbonGraph`, `PlanePerm.IsSingleCycle.two_mul_genus_toRibbonGraph_eq`, `PlanePerm.IsSingleCycle.two_mul_genus_toRibbonGraph_eq_of_orbitCount_diagonal`).
- `halfShiftPermFinSix`, `halfShiftPlanePermFinSix`, `genus_toRibbonGraph_halfShift`, `not_isConnected_toRibbonGraph_one_fin_three`: concrete `Fin 6` genus-`1` example and `Fin 3` sharpness witness showing connectedness can fail without `PlanePerm.IsSingleCycle`.

**Literature-linked results**

- *theorem, close match* — Orbit bijections, vertex/edge/face counts, Euler characteristic, and surface genus formulas for the ribbon graph induced by doubling a plane permutation. (61 declarations; Lando & Zvonkin 2004; Chmutov 2008; Christie 1996)

**Sources**: [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Chmutov 2008](https://doi.org/10.1016/j.jctb.2008.09.007), *Generalized duality for graphs on surfaces and the signed Bollobás–Riordan polynomial*; [Christie 1996](https://doi.org/10.1016/s0020-0190(96)00155-x), *Sorting permutations by block-interchanges*


