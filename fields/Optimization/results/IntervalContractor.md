# Interval Contractor

Area `PaperLib.Optimization.IntervalContractor` of DeepMind's PaperLib: 3 modules, 310 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 118 | Box Hulls, Coordinate Bisection, and Chabert--Jaulin Interval Contractors |
| `IntervalArith` | 113 | Real Interval Arithmetic and Elementary Projections |
| `Propagation` | 79 | Syntax-Tree Propagation (`HC4Revise`) and Awake-Set Fixed-Point Propagation |

### Box Hulls, Coordinate Bisection, and Chabert--Jaulin Interval Contractors

`PaperLib.Optimization.IntervalContractor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntervalContractor/Basic.lean) · 118 public theorems · 22 definitions · 1,179 lines

Order-theoretic and geometric foundations of interval boxes, coordinate bisection, and Chabert--Jaulin interval contractors on `Interval` and `NonemptyInterval`:

1. **Finite-set box hulls (`Interval.boxHull`)**: join `S.sup Interval.pure` over arbitrary lattices, Galois universal property `(S : Set α) ⊆ (B : Set α) ↔ boxHull S ≤ B`, empty and singleton characterizations, endpoint formula `[inf' S, sup' S]`, convexity of boxes in `ι → ℝ`, convex-hull inclusion, and strict infinite relaxation when `1 < S.card`.
2. **Product boxes, coordinates, and bisection**: computable products (`Interval.prod`, `Interval.prodMap`), coordinate projections (`Interval.coord`), `Π`-boxes (`Interval.pi`), midpoints (`NonemptyInterval.boxMidpoint`), coordinate widths (`NonemptyInterval.coordWidth`), midpoint bisection (`NonemptyInterval.bisectCoord`), and smear-impact branching scores (`NonemptyInterval.smearImpact`).
3. **Chabert--Jaulin contractors, OBBT, and finite-set hull contractors**: the contractor predicate (`Optimization.IsContractor`) and its algebra, Optimization-Based Bound Tightening (`Optimization.obbtContractor`), the optimal finite-set box-hull contractor (`Optimization.finsetHullContractor`) with imperative `List.foldl` step (`Optimization.finsetHullStep`) and 3-case trichotomy, and `Fin 2 → ℝ` benchmarks.

**Main declarations**

- **Box hulls**: `Interval.boxHull`, `Interval.boxHull_le_iff_subset_coe`, `Interval.subset_coe_iff_boxHull_le`, `Interval.boxHull_eq_bot_iff`, `Interval.boxHull_eq_pure_iff`, `Interval.boxHull_eq_coe_of_nonempty`, `Interval.convex_coe`, `Interval.convexHull_subset_coe_boxHull`, `Interval.infinite_coe_boxHull_of_one_lt_card`, `Interval.ssubset_coe_boxHull_of_one_lt_card`, `Interval.ssubset_coe_boxHull_iff`.
- **Products, coordinates, and bisection**: `Interval.prod`, `Interval.coe_prod`, `Interval.prodMap`, `Interval.coord`, `Interval.pi`, `Interval.coe_pi`, `Interval.pi_coord`, `Interval.coord_pi_of_forall_ne_bot`, `NonemptyInterval.boxMidpoint`, `NonemptyInterval.coordWidth`, `NonemptyInterval.bisectCoord`, `NonemptyInterval.coe_bisectCoord_union`, `NonemptyInterval.coordWidth_bisectCoord_fst_self`, `NonemptyInterval.coordWidth_bisectCoord_snd_self`, `NonemptyInterval.smearImpact`.
- **Contractors, OBBT, and finite-set hull contraction**: `Optimization.IsContractor`, `Optimization.isContractor_id`, `Optimization.IsContractor.comp`, `Optimization.IsContractor.mono_set`, `Optimization.IsContractor.inter`, `Optimization.IsContractor.inf`, `Optimization.IsContractor.union`, `Optimization.IsContractor.prodMap`, `Optimization.obbtContractor`, `Optimization.isContractor_obbtContractor`, `Optimization.finsetHullContractor`, `Optimization.isContractor_finsetHullContractor`, `Optimization.finsetHullContractor_idem`, `Optimization.finsetHullContractor_le_of_inter_subset`, `Optimization.finsetHullContractor_le_of_isContractor`, `Optimization.finsetHullStep`, `Optimization.foldl_finsetHullStep_eq_finsetHullContractor`, `Optimization.finsetHullContractor_eq_bot_iff`, `Optimization.finsetHullContractor_eq_pure_iff`, `Optimization.ssubset_coe_finsetHullContractor_iff`, `Optimization.fin2_finsetHullContractor_trichotomy_witness`, `Optimization.fin2_bisect_and_obbt_witness`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Kearfott 1996](https://doi.org/10.1007/978-1-4757-2495-0), *Rigorous Global Search: Continuous Problems*; [Gleixner, Berthold, Müller & Weltge 2016](https://doi.org/10.1007/s10898-016-0450-4), *Three enhancements for optimization-based bound tightening*; [Kearfott & Novoa 1990](https://doi.org/10.1145/78928.78931), *Algorithm 681: INTBIS, a portable interval Newton/bisection package*; [Kearfott 1990](https://doi.org/10.1137/0727047), *Preconditioners for the Interval Gauss–Seidel Method*


### Real Interval Arithmetic and Elementary Projections

`PaperLib.Optimization.IntervalContractor.IntervalArith` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntervalContractor/IntervalArith.lean) · 113 public theorems · 15 definitions · 803 lines

Closed real interval endpoint constructors, endpoint/inclusion/monotonicity bridges for Mathlib's interval addition, negation, and subtraction, forward real interval multiplication, squaring, and cubing (`realMul`, `realSq`, `realCube`), Galois order equivalences for `Real.signedCbrt`, and elementary backward projection operators (`projAddLeft`, `projAddRight`, `projNeg`, `projSubLeft`, `projSubRight`, `projMulRight`, `projMulLeft`, `projSq`, `projCube`, `projLe`, `projIcc`) with enclosure, monotonicity, contractance, soundness, and closed-form endpoint rules.

**Main declarations**

- `Interval.ofEndpoints`, `Interval.inf_ofEndpoints_of_le`, `Interval.inf_ofEndpoints_eq_bot_of_lt`, `Interval.sup_ofEndpoints`, `Interval.add_ofEndpoints`, `Interval.neg_ofEndpoints`, `Interval.sub_ofEndpoints`, `Interval.add_mem_add`, `Interval.add_mono`, `Interval.neg_mem_neg`, `Interval.neg_mono`, `Interval.sub_mem_sub`, `Interval.sub_mono`, `Interval.realMul`, `Interval.realMul_pure_pos_left`, `Interval.realSq`, `Interval.realCube`.
- `Real.signedCbrt_le_iff`, `Real.le_signedCbrt_iff`, `Optimization.projAddLeft`, `Optimization.projAddRight`, `Optimization.projNeg`, `Optimization.projSubLeft`, `Optimization.projSubRight`, `Optimization.projMulRight`, `Optimization.projMulLeft`, `Optimization.projMulRight_pure_pos`, `Optimization.projSq`, `Optimization.projCube`, `Optimization.projLe`, `Optimization.projIcc`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Kearfott 1996](https://doi.org/10.1007/978-1-4757-2495-0), *Rigorous Global Search: Continuous Problems*; [Kearfott & Novoa 1990](https://doi.org/10.1145/78928.78931), *Algorithm 681: INTBIS, a portable interval Newton/bisection package*; [Gleixner, Berthold, Müller & Weltge 2016](https://doi.org/10.1007/s10898-016-0450-4), *Three enhancements for optimization-based bound tightening*


### Syntax-Tree Propagation (`HC4Revise`) and Awake-Set Fixed-Point Propagation

`PaperLib.Optimization.IntervalContractor.Propagation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntervalContractor/Propagation.lean) · 79 public theorems · 14 definitions · 1,302 lines

Forward-backward arithmetic syntax-tree propagation (`HC4Revise`) and awake-set fixed-point constraint propagation over `Interval` and `NonemptyInterval`:

1. **Arithmetic syntax trees and `HC4Revise` contractors (`Optimization`)**: recursive syntax trees `IntervalExpr`, variable support `IntervalExpr.vars`, point evaluation `IntervalExpr.eval`, bottom-up enclosure `IntervalExpr.evalInterval` (fundamental interval enclosure theorem), top-down backward propagation `IntervalExpr.propagate` (contractance and soundness across repeated variables), equality/inequality contractors `hc4ReviseEq`, `hc4ReviseLe`, `hc4ReviseIcc`, and a concrete `Fin 2 → ℝ` benchmark.
2. **Scope-local contractors and awake-set fixed-point propagation (`Optimization`)**: variable scope locality `IsScopeLocal` (satisfied by cylindrical lifts `cylindricalContractor` of coordinate contractors such as `finsetHullContractor` and by `HC4Revise` contractors), awake-set state carrier `AwakeState`, transition `awakeStep`, reachable states `AwakeReachable`, loop invariants (contractance, completeness, and awake-complement stationarity), simultaneous fixed-point characterization, and explicit finite-step termination bounds over closed box families.

**Main declarations**

- **Syntax trees and `HC4Revise`**: `Optimization.IntervalExpr`, `Optimization.IntervalExpr.vars`, `Optimization.IntervalExpr.eval`, `Optimization.IntervalExpr.evalInterval`, `Optimization.IntervalExpr.mem_evalInterval`, `Optimization.IntervalExpr.propagate`, `Optimization.IntervalExpr.propagate_le`, `Optimization.IntervalExpr.mem_propagate`, `Optimization.hc4ReviseEq`, `Optimization.hc4ReviseLe`, `Optimization.hc4ReviseIcc`, `Optimization.isContractor_hc4ReviseEq`, `Optimization.isContractor_hc4ReviseLe`, `Optimization.isContractor_hc4ReviseIcc`, `Optimization.fin2_hc4Revise_benchmark`.
- **Scope locality and awake-set propagation**: `Optimization.AwakeState`, `Optimization.IsScopeLocal`, `Optimization.cylindricalContractor`, `Optimization.isContractor_cylindricalContractor`, `Optimization.isScopeLocal_cylindricalContractor`, `Optimization.isContractor_and_scopeLocal_cylindrical_finsetHull`, `Optimization.isScopeLocal_hc4ReviseEq`, `Optimization.isScopeLocal_hc4ReviseLe`, `Optimization.isScopeLocal_hc4ReviseIcc`, `Optimization.awakeStep`, `Optimization.AwakeReachable`, `Optimization.AwakeReachable.box_le`, `Optimization.AwakeReachable.inter_iInter_subset`, `Optimization.AwakeReachable.fixedPoint_of_notMem_awake`, `Optimization.AwakeReachable.forall_fixedPoint_of_awake_eq_empty`, `Optimization.AwakeReachable.greatest_common_fixedPoint`, `Optimization.awakePotential`, `Optimization.awakePotential_awakeStep_lt`, `Optimization.awake_strict_contractions_le`, `Optimization.awake_trace_length_le`, `Optimization.exists_awakeReachable_fixedPoint_of_closed`.

**Sources**: [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Kearfott 1996](https://doi.org/10.1007/978-1-4757-2495-0), *Rigorous Global Search: Continuous Problems*; [Gleixner, Berthold, Müller & Weltge 2016](https://doi.org/10.1007/s10898-016-0450-4), *Three enhancements for optimization-based bound tightening*; [Kearfott & Novoa 1990](https://doi.org/10.1145/78928.78931), *Algorithm 681: INTBIS, a portable interval Newton/bisection package*


