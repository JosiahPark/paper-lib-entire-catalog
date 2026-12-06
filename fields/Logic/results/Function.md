# Function

Area `PaperLib.Logic.Function` of DeepMind's PaperLib: 7 modules, 169 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 15 | Retracts of Functions |
| `Extend` | 14 | Extending Sequences and Subset Functions Along Injections |
| `Fiber` | 38 | Fibrewise Maps, Functoriality, and Equivalences |
| `Iterate` | 26 | Variable-Step Simulation and Iteration of Self-Maps |
| `PartialIterate` | 51 | Partial Endofunction Iteration, Orbit Order, and Divergence Time |
| `Triangular` | 9 | Injectivity and Bijectivity of Triangular Pivot Families |
| `Update` | 16 | Pointwise and Finite-Set Function Updates |

### Retracts of Functions

`PaperLib.Logic.Function.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Basic.lean) · 15 public theorems · 1 definitions · 222 lines

This module defines when a map `Φ : A → B` is a retract of `Φ' : A' → B'` in the arrow category of types (`PaperLib.Function.IsRetractOf`) and establishes its preorder structure, equivalence congruence, half-retract and full-retract transfer of injectivity, surjectivity, and bijectivity (building on `TauCeti.Logic.Function.Basic`), idempotence of the induced domain and codomain projections, and the non-retractability of constant maps on nontrivial types into `id`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Function.IsRetractOf`: `Φ : A → B` is a retract of `Φ' : A' → B'` via section-retraction pairs on domains and codomains intertwining `Φ` and `Φ'` in both directions.

**Main results**

- `PaperLib.Function.isRetractOf_iff`: unfolding characterization of `PaperLib.Function.IsRetractOf`.
- `PaperLib.Function.isRetractOf_self`, `PaperLib.Function.IsRetractOf.refl`, `PaperLib.Function.IsRetractOf.trans`, `PaperLib.Function.IsRetractOf.of_equiv`, `PaperLib.Function.isRetractOf_congr`: reflexivity, transitivity, and congruence under domain and codomain equivalences.
- `PaperLib.Function.injective_of_retract`, `PaperLib.Function.surjective_of_retract`, `PaperLib.Function.IsRetractOf.injective`, `PaperLib.Function.IsRetractOf.surjective`, `PaperLib.Function.IsRetractOf.bijective`: transfer of injectivity, surjectivity, and bijectivity to retracts.
- `PaperLib.Function.LeftInverse.comp_idempotent`, `PaperLib.Function.retract_idempotent_intertwine`, `PaperLib.Function.IsRetractOf.exists_idempotent_intertwine`: idempotent splitting and intertwining on the embedded image.
- `PaperLib.Function.not_isRetractOf_const_id`: on a nontrivial type, no constant self-map is a retract of `id`.

**Sources**: Enderton 1977, *Elements of Set Theory*; Riehl 2017, *Category Theory in Context*


### Extending Sequences and Subset Functions Along Injections

`PaperLib.Logic.Function.Extend` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Extend.lean) · 14 public theorems · 0 definitions · 205 lines

This module develops evaluation, uniqueness, translation, restriction, and injectivity criteria for `Function.extend` along the integer cast `ℕ → ℤ` and along subtype inclusions `s → α`, complementing `TauCeti.Logic.Function.Extend` under standard Lean axioms.

**Main results**

- `PaperLib.Function.extend_natCast_nat`, `PaperLib.Function.extend_natCast_of_nonneg`, `PaperLib.Function.extend_natCast_eq_if`, `PaperLib.Function.eq_extend_natCast_iff`: evaluation on nonnegative and arbitrary integers, piecewise formula, and uniqueness characterization for integer extensions of natural sequences.
- `PaperLib.Function.extend_natCast_sub_of_lt`, `PaperLib.Function.extend_natCast_sub_of_le`, `PaperLib.Function.extend_natCast_add_sub`, `PaperLib.Function.extend_natCast_sub_natCast_iff`: translated integer extensions and the sharp iff for constant-prefix tail invariance.
- `PaperLib.Function.extend_subtypeVal_of_mem`, `PaperLib.Function.extend_subtypeVal_of_notMem`, `PaperLib.Function.eqOn_extend_subtypeVal_compl`, `PaperLib.Function.domRestrict_extend_subtypeVal`: pointwise and setwise behavior of extensions along `Subtype.val`.
- `PaperLib.Function.extend_subtypeVal_comp_inclusion_eq_iff`: sharp global equality criterion for extending a restricted map `g ∘ Set.inclusion h` versus `g`.
- `PaperLib.Function.injective_extend_subtypeVal_iff`: sharp injectivity criterion for `Function.extend Subtype.val g e`.

**Sources**: Enderton 1977, *Elements of Set Theory*


### Fibrewise Maps, Functoriality, and Equivalences

`PaperLib.Logic.Function.Fiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Fiber.lean) · 38 public theorems · 3 definitions · 466 lines

Fibre maps `PaperLib.Function.fiberMapOver` over a map of bases, functoriality over fixed and varying bases, fibrewise criteria for global injectivity, surjectivity, and bijectivity, and constructive fibre equivalences `PaperLib.Equiv.fiberEquivOver` and `PaperLib.Equiv.fiberEquiv` compatible with `Equiv.compFiberEquiv`, complementing `TauCeti.Logic.Function.Fiber` under standard Lean axioms.

**Main definitions**

- `PaperLib.Function.fiberMapOver`: induced fibre map `p ⁻¹' {x} → q ⁻¹' {g x}` over a map of bases `g : X → Y`.
- `PaperLib.Equiv.fiberEquivOver`: explicit equivalence `p ⁻¹' {x} ≃ q ⁻¹' {eB x}` induced by total-space and base equivalences.
- `PaperLib.Equiv.fiberEquiv`: fixed-base fibre equivalence `p ⁻¹' {x} ≃ q ⁻¹' {x}`.

**Main results**

- `PaperLib.Function.mapsTo_fiber_of_comp`, `PaperLib.Function.fiberMapOver_def`, `PaperLib.Function.fiberMapOver_apply_coe`, `PaperLib.Function.fiberMapOver_id_apply`, `PaperLib.Function.fiberMapOver_id`, `PaperLib.Function.fiberMapOver_comp_apply`, `PaperLib.Function.fiberMapOver_comp`, `PaperLib.Function.fiberMapOver_id_base`, `PaperLib.Function.fiberMap_id`, `PaperLib.Function.fiberMap_comp`: well-definedness, evaluation, base specialization, and functoriality of fibre maps over fixed and varying bases.
- `PaperLib.Function.injective_iff_forall_injective_fiberMap`, `PaperLib.Function.surjective_iff_forall_surjective_fiberMap`, `PaperLib.Function.bijective_iff_forall_bijective_fiberMap`, `PaperLib.Function.injective_iff_forall_injective_fiberMapOver`, `PaperLib.Function.injective_iff_forall_injective_fiberMapOver_of_injective`, `PaperLib.Function.surjective_iff_forall_surjective_fiberMapOver`, `PaperLib.Function.surjective_iff_forall_surjective_fiberMapOver_of_bijective`, `PaperLib.Function.bijective_iff_forall_bijective_fiberMapOver_of_bijective`: fibrewise characterizations of global injectivity, surjectivity, and bijectivity over fixed and varying bases.
- `PaperLib.Equiv.symm_comp_eq_of_comp_eq`, `PaperLib.Equiv.mem_fiber_iff_of_comp`, `PaperLib.Equiv.mem_fiber_iff`, `PaperLib.Equiv.fiberEquivOver_def`, `PaperLib.Equiv.fiberEquivOver_apply_coe`, `PaperLib.Equiv.fiberEquivOver_symm_apply_coe`, `PaperLib.Equiv.coe_fiberEquivOver`, `PaperLib.Equiv.fiberEquivOver_refl`, `PaperLib.Equiv.fiberEquivOver_trans`, `PaperLib.Equiv.fiberEquiv_def`, `PaperLib.Equiv.fiberEquiv_apply_coe`, `PaperLib.Equiv.fiberEquiv_symm_apply_coe`, `PaperLib.Equiv.fiberEquivOver_refl_base`, `PaperLib.Equiv.coe_fiberEquiv`, `PaperLib.Equiv.fiberEquiv_symm`, `PaperLib.Equiv.fiberEquiv_refl`, `PaperLib.Equiv.fiberEquiv_trans`, `PaperLib.Equiv.fiberEquivOver_eq_fiberEquiv_trans_compFiberEquiv`, `PaperLib.Equiv.fiberEquivOver_symm_eq_compFiberEquiv_trans`, `PaperLib.Equiv.compFiberEquiv_eq_fiberEquivOver`: compatibility, functoriality, and factorizations relating `PaperLib.Equiv.fiberEquivOver`, `PaperLib.Equiv.fiberEquiv`, and `Equiv.compFiberEquiv`.

**Sources**: Enderton 1977, *Elements of Set Theory*


### Variable-Step Simulation and Iteration of Self-Maps

`PaperLib.Logic.Function.Iterate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Iterate.lean) · 26 public theorems · 2 definitions · 345 lines

For self-maps `f : α → α` and `g : β → β` linked by a state map `Φ : α → β`, `g` *simulates* `f` along `Φ` (`PaperLib.Function.Simulates g f Φ`) when every single step `f a` is matched on `Φ`-images by some finite iterate `g^[m] (Φ a) = Φ (f a)` whose step count `m : ℕ` may depend on the state `a`. When `m` can always be chosen strictly positive (`0 < m`), `g` *positively simulates* `f` along `Φ` (`PaperLib.Function.PosSimulates g f Φ`).

**Main definitions**

- `PaperLib.Function.Simulates`: variable-step simulation `∀ a, ∃ m : ℕ, g^[m] (Φ a) = Φ (f a)`.
- `PaperLib.Function.PosSimulates`: positive variable-step simulation `∀ a, ∃ m : ℕ, 0 < m ∧ g^[m] (Φ a) = Φ (f a)`.

**Main results**

- `PaperLib.Function.simulates_iff`, `PaperLib.Function.posSimulates_iff`, `PaperLib.Function.PosSimulates.simulates`: pointwise characterizations and weakening of positive simulation to simulation.
- `PaperLib.Function.Semiconj.posSimulates`, `PaperLib.Function.Semiconj.simulates`, `PaperLib.Function.Semiconj.posSimulates_of_iterate`, `PaperLib.Function.Semiconj.simulates_of_iterate`, `PaperLib.Function.simulates_id_right`, `PaperLib.Function.posSimulates_self_id`, `PaperLib.Function.simulates_self_id`: bridges from semiconjugacy and identity laws.
- `PaperLib.Function.Simulates.iterate_right`, `PaperLib.Function.PosSimulates.exists_le_iterate`, `PaperLib.Function.PosSimulates.iterate_right`, `PaperLib.Function.Simulates.of_iterate_left`, `PaperLib.Function.PosSimulates.of_iterate_left`, `PaperLib.Function.Simulates.trans`, `PaperLib.Function.PosSimulates.trans`: iterate replay, left-iterate reduction, and transitivity along composed state maps `Ψ ∘ Φ`.
- `PaperLib.Function.Simulates.map_iterate_eq_of_isFixedPt`, `PaperLib.Function.Simulates.isFixedPt_of_injective`, `PaperLib.Function.PosSimulates.exists_isPeriodicPt`, `PaperLib.Function.PosSimulates.mapsTo_periodicPts`, `PaperLib.Function.PosSimulates.mapsTo_fixedPoints`: orbit constancy over fixed points, fixed-point reflection for injective `Φ`, and periodic-point transfer under positive simulation.
- `PaperLib.Function.exists_posSimulates_not_semiconj_iterate`, `PaperLib.Function.exists_simulates_not_posSimulates`, `PaperLib.Function.exists_not_simulates`, `PaperLib.Function.exists_not_posSimulates`: separation and non-tautology theorems on arbitrary `[Nontrivial α]` types.

**Sources**: Enderton 1977, *Elements of Set Theory*


### Partial Endofunction Iteration, Orbit Order, and Divergence Time

`PaperLib.Logic.Function.PartialIterate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/PartialIterate.lean) · 51 public theorems · 3 definitions · 591 lines

This module develops $n$-fold iteration `PFun.iterate` for partial endofunctions `f : α →. α`, together with the extended-natural orbit order `PFun.order`, the extended-natural divergence time `PFun.divergence`, compatibility with lifted total maps, iterate divergence bounds, orbit injectivity below finite divergence, and concrete benchmark examples, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PFun.iterate`: $n$-fold iteration of a partial endofunction `f : α →. α`.
- `PFun.order`: least positive $k$ with $a \in f^{[k]}(a)$ in `ℕ∞` (or `⊤` if none exists).
- `PFun.divergence`: least positive $k$ at which $a$ leaves the domain of $f^{[k]}$ in `ℕ∞` (or `⊤` if all iterates are defined at $a$).

**Main results**

- `PFun.iterate_zero`, `PFun.iterate_zero_apply`, `PFun.iterate_succ`, `PFun.iterate_succ'`, `PFun.iterate_one`, `PFun.iterate_add`, `PFun.iterate_add_apply`, `PFun.iterate_mul`, `PFun.iterate_coe`, `PFun.mem_iterate_succ_iff`, `PFun.mem_iterate_succ_iff'`, `PFun.mem_dom_iterate_of_le`, `PFun.iterate_eq_self_of_mem`, `PFun.mem_iterate_of_mem`, `PFun.iterate_add_apply_eq_of_mem`, `PFun.mem_iterate_mul_of_mem`: iteration calculus, domain monotonicity, and fixed/periodic stabilization for partial endofunctions.
- `PFun.order_def`, `PFun.one_le_order`, `PFun.order_pos`, `PFun.order_eq_top_iff`, `PFun.order_lt_top_iff`, `PFun.order_le_of_mem_iterate`, `PFun.order_eq_natCast_iff`, `PFun.mem_iterate_order`, `PFun.mem_iterate_of_order_eq`, `PFun.order_eq_one_iff`, `PFun.order_dvd_of_mem_iterate`, `PFun.mem_dom_iterate_of_order_lt_top`, `PFun.iterate_ne_of_lt_order`, `PFun.ne_of_mem_iterate_of_lt_order`, `PFun.iterate_zero_ne_of_lt_order`: characterizations, divisibility, domain totality, and distinctness along finite periodic orbits.
- `PFun.divergence_def`, `PFun.one_le_divergence`, `PFun.divergence_pos`, `PFun.divergence_eq_top_iff`, `PFun.divergence_lt_top_iff`, `PFun.divergence_le_of_notMem_dom`, `PFun.divergence_eq_natCast_iff`, `PFun.mem_dom_iterate_of_lt_divergence`, `PFun.notMem_dom_iterate_of_divergence_eq`, `PFun.notMem_dom_iterate_divergence`, `PFun.iterate_ne_of_lt_divergence`, `PFun.ne_of_mem_iterate_of_lt_divergence`, `PFun.order_eq_top_of_divergence_lt_top`, `PFun.divergence_eq_top_of_order_lt_top`, `PFun.divergence_coe`, `PFun.divergence_iterate_lt_top`, `PFun.injective_iterate_get_lt_divergence`: divergence characterizations, mutual exclusion with finite orbit order, lifted-total-map divergence, iterate divergence, and trajectory injectivity.
- `PFun.order_fin_three_cycle`, `PFun.divergence_nat_pred`, `PFun.order_coe_succ_eq_top`: concrete periodic, finitely divergent, and aperiodic total examples.

**Literature-linked results**

- *theorem, close match* — Addition and multiplication laws for partial iterates, divisibility by orbit order, mutual exclusion of finite order and finite divergence, and orbit injectivity prior to divergence. (6 declarations; Odifreddi 1989)

**Sources**: [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; Enderton 1977, *Elements of Set Theory*; [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Injectivity and Bijectivity of Triangular Pivot Families

`PaperLib.Logic.Function.Triangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Triangular.lean) · 9 public theorems · 0 definitions · 145 lines

Given a pairing `f : κ → M → N`, a family of column elements `z : ι → M`, and a family of row indices `π : ι → κ`, if `f (π i) (z j)` vanishes whenever `i` and `j` stand in a trichotomous relation `r i j` while every diagonal entry `f (π j) (z j)` is distinct from the distinguished zero element, then both `π` and `z` are injective. Specializing `r` to `<` and `>` on a linear order recovers upper- and lower-triangular pivot distinctness (complementing `Function.Injective.of_triangular` from `TauCeti.Logic.Function.Triangular`), and when `ι` and `κ` are finite types of equal cardinality, injectivity of `π` upgrades to bijectivity. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Function.Injective.of_triangular_rel`: row-pivot map `π` is injective under trichotomous off-diagonal vanishing and nonvanishing diagonal entries.
- `PaperLib.Function.Injective.of_triangular_rel_right`: column map `z` is injective under trichotomous off-diagonal vanishing and nonvanishing diagonal entries.
- `PaperLib.Function.Injective.of_triangular_right`: column map `z` is injective for an upper-triangular pairing over a `LinearOrder`.
- `PaperLib.Function.Injective.of_lowerTriangular`: row-pivot map `π` is injective for a lower-triangular pairing over a `LinearOrder`.
- `PaperLib.Function.Injective.of_lowerTriangular_right`: column map `z` is injective for a lower-triangular pairing over a `LinearOrder`.
- `PaperLib.Function.Bijective.of_triangular_rel`: `π` is bijective between finite types of equal cardinality under trichotomous triangularity.
- `PaperLib.Function.Bijective.of_triangular`: `π` is bijective between finite types of equal cardinality under upper triangularity.
- `PaperLib.Function.Bijective.of_lowerTriangular`: `π` is bijective between finite types of equal cardinality under lower triangularity.
- `PaperLib.Function.exists_triangular_pivot_int`: existence of a strictly upper-triangular pairing on `ℤ` with injective row and column maps.

**Literature-linked results**

- *theorem, broader than source* — Injectivity and finite equal-cardinality bijectivity of row and column pivot families whose pairing vanishes on one side of a trichotomous relation and is nonzero on the diagonal. (8 declarations; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Enderton 1977, *Elements of Set Theory*


### Pointwise and Finite-Set Function Updates

`PaperLib.Logic.Function.Update` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Function/Update.lean) · 16 public theorems · 0 definitions · 218 lines

This module complements `Mathlib.Data.Finset.Update` with evaluation rules, agreement criteria away from a finite set, and sharp setwise mapping, injectivity, image, surjectivity, and bijectivity characterizations for coordinate updates of functions.

**Main results**

- `PaperLib.Function.updateFinset_of_mem`, `PaperLib.Function.updateFinset_of_notMem`: evaluation of `Function.updateFinset x s y` inside and outside `s`.
- `PaperLib.Function.forall_notMem_updateFinset_eq_iff`, `PaperLib.Function.forall_notMem_updateFinset_eq_iff_of_subset`: characterization of agreement of `Function.updateFinset f T w` with `g` outside a finset `S`, and invariance when `T ⊆ S`.
- `PaperLib.Function.forall_mem_updateFinset_eq_of_disjoint`, `PaperLib.Set.eqOn_updateFinset_of_disjoint`: agreement of `Function.updateFinset f T w` with `f` on any set `U` disjoint from `T`.
- `PaperLib.Set.mapsTo_update_iff_of_notMem`, `PaperLib.Set.mapsTo_update_iff_of_mem`: sharp `Set.MapsTo` criteria for `Function.update f a v`.
- `PaperLib.Set.injOn_update_iff_of_notMem`, `PaperLib.Set.injOn_update_iff_of_mem`: sharp `Set.InjOn` criteria for `Function.update f a v`.
- `PaperLib.Set.image_update_of_notMem`, `PaperLib.Set.image_update_of_mem`: image of `s` under `Function.update f a v`.
- `PaperLib.Set.surjOn_update_iff_of_notMem`, `PaperLib.Set.surjOn_update_iff_of_mem`: sharp `Set.SurjOn` criteria for `Function.update f a v`.
- `PaperLib.Set.bijOn_update_iff_of_notMem`, `PaperLib.Set.bijOn_update_iff_of_mem`: sharp `Set.BijOn` criteria for `Function.update f a v`.

**Sources**: Enderton 1977, *Elements of Set Theory*


