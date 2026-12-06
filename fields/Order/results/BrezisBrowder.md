# Brezis Browder

Area `PaperLib.Order.BrezisBrowder` of DeepMind's PaperLib: 1 modules, 22 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 22 | The Brézis–Browder Order Principle |

### The Brézis–Browder Order Principle

`PaperLib.Order.BrezisBrowder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BrezisBrowder/Basic.lean) · 22 public theorems · 0 definitions · 433 lines

This module formalizes the Brézis–Browder order principle for monotone real-valued functionals on preorders in which monotone sequences (or `S`-bounded monotone sequences) admit upper bounds, together with global-range, antitone bounded-below, order-dual, and partial-order maximal-element corollaries, as well as concrete positive and hypothesis-sharpness witnesses.

**Main declarations**

- `Order.exists_le_and_forall_le_eq_of_monotone_of_chain_bddAbove`: the sharp Brézis–Browder order principle for monotone `S : α → ℝ` assuming every `S`-bounded monotone sequence in `α` has an upper bound and `BddAbove (S '' Set.Ici x₀)`.
- `Order.exists_le_and_forall_le_eq_of_monotone_bddAbove`: the Brézis–Browder order principle assuming every monotone sequence `u : ℕ → α` has an upper bound and `BddAbove (S '' Set.Ici x₀)`.
- `Order.exists_le_and_forall_le_eq_of_monotone_bddAbove_range`: global `BddAbove (Set.range S)` corollary.
- `Order.exists_le_and_forall_le_eq_of_antitone_of_chain_bddBelow`, `Order.exists_le_and_forall_le_eq_of_antitone_bddBelow`, `Order.exists_le_and_forall_le_eq_of_antitone_bddBelow_range`: antitone and bounded-below dual stabilization principles along upward moves `x₀ ≤ m`.
- `Order.exists_le_and_forall_le_eq_of_monotone_bddBelow_Iic`: downward order-dual stabilization principle for `Monotone S` and `BddBelow (S '' Set.Iic x₀)`.
- `Order.exists_le_and_isMax_of_strictMono_bddAbove`, `Order.exists_le_and_isMax_of_strictMono_bddAbove_range`, `Order.exists_le_and_isMax_of_strictAnti_bddBelow`, `Order.exists_le_and_isMin_of_strictMono_bddBelow_Iic`: maximal and minimal element corollaries on partial orders via strict monotonicity or strict antitonicity.
- `Order.nontrivial_Iic_one`, `Order.exists_le_and_isMax_Iic_one`: nontrivial positive witness on `Set.Iic (1 : ℝ)` with `Subtype.val`.
- `Order.nat_cast_chain_bddAbove_bounded`, `Order.not_bddAbove_nat_cast_Ici`, `Order.not_exists_le_and_forall_le_eq_nat_cast`: sharpness witness on `(ℕ, ≤)` with `Nat.cast` showing necessity of `BddAbove`.
- `Order.nontrivial_Ico_zero_one`, `Order.bddAbove_Ico_zero_one`, `Order.not_chain_bdd_Ico_zero_one`, `Order.not_exists_le_and_forall_le_eq_Ico_zero_one`, `Order.not_exists_le_and_isMax_Ico_zero_one`: sharpness witness on `Set.Ico (0 : ℝ) 1` with `Subtype.val` showing necessity of chain upper-boundedness.
- `Order.exists_le_and_forall_le_eq_not_isMax_const_Iic_one`: witness showing that weak monotonicity of `S` does not force a stabilizing point to be maximal.

**Literature-linked results**

- *theorem, exact match* — The Brézis–Browder order principle (1976) and its antitone and downward order-dual stabilization formulations. (7 declarations; Brézis & Browder 1976)
- *theorem, close match* — Maximal and minimal element corollaries of the Brézis–Browder principle for strictly monotone/antitone functionals on partial orders. (4 declarations; Flores-Bazán, Gutiérrez & Novo 2010)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; [Brézis & Browder 1976](https://doi.org/10.1016/s0001-8708(76)80004-7), *A general principle on ordered sets in nonlinear functional analysis*; [Flores-Bazán, Gutiérrez & Novo 2010](https://doi.org/10.1016/j.jmaa.2010.09.014), *A Brézis–Browder principle on partially ordered spaces and related ordering theorems*


