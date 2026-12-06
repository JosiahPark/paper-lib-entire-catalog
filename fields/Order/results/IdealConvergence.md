# Ideal Convergence

Area `PaperLib.Order.IdealConvergence` of DeepMind's PaperLib: 1 modules, 69 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IdealConvergence` | 69 | Ideal Filters, Cofinality Ideals, Trace Ideals, and Ideal Convergence of Nets |

### Ideal Filters, Cofinality Ideals, Trace Ideals, and Ideal Convergence of Nets

`PaperLib.Order.IdealConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/IdealConvergence.lean) · 69 public theorems · 8 definitions · 705 lines

This module develops the canonical duality between order ideals on power sets (`Order.Ideal (Set α)`) and filters (`Filter α`), together with the cofinality ideal `Order.Ideal.cofinal`, $D$-admissible ideals (`Order.Ideal.IsDAdmissible`), trace ideals on subsets (`Order.Ideal.trace`), ideal convergence characterizations in topological and pseudometric spaces via `Filter.Tendsto f I.toFilter (𝓝 x)`, and concrete separation witnesses on $\mathbb{N}$.

**Main declarations**

- `Order.Ideal.toFilter`, `Order.Ideal.toFilter_def`, `Order.Ideal.mem_toFilter_iff`, `Order.Ideal.toFilter_bot`, `Order.Ideal.toFilter_top`, `Order.Ideal.toFilter_le_toFilter_iff`, `Order.Ideal.toFilter_injective`, `Order.Ideal.isProper_iff_neBot_toFilter`, `Order.Ideal.IsProper.neBot_toFilter`: the dual filter associated to an order ideal on `Set α`, order-reversal, and properness equivalence with `Filter.NeBot`.
- `Filter.toIdeal`, `Filter.toIdeal_def`, `Filter.mem_toIdeal_iff`, `Filter.toIdeal_bot`, `Filter.toIdeal_top`, `Filter.toIdeal_toFilter`, `Filter.toFilter_toIdeal`, `Filter.toIdeal_le_toIdeal_iff`, `Filter.toIdeal_injective`, `Filter.isProper_toIdeal_iff`, `Order.Ideal.complFilterOrderIso`, `Order.Ideal.complFilterOrderIso_apply`, `Order.Ideal.complFilterOrderIso_symm_apply`: the dual ideal of a filter and the order isomorphism `Order.Ideal (Set α) ≃o (Filter α)ᵒᵈ`.
- `Order.Ideal.IsNontrivial`, `Order.Ideal.isNontrivial_def`, `Order.Ideal.isNontrivial_iff`, `Order.Ideal.IsNontrivial.isProper`, `Order.Ideal.IsNontrivial.ne_bot`, `Order.Ideal.IsNontrivial.neBot_toFilter`, `Order.Ideal.IsNontrivial.nontrivial`: nontrivial ideals on `Set α`.
- `Order.Ideal.cofinal`, `Order.Ideal.cofinal_def`, `Order.Ideal.toFilter_cofinal`, `Order.Ideal.mem_cofinal_iff`, `Order.Ideal.isProper_cofinal_iff`, `Order.Ideal.isProper_cofinal`, `Order.Ideal.isNontrivial_cofinal`, `Order.Ideal.IsDAdmissible`, `Order.Ideal.isDAdmissible_def`, `Order.Ideal.isDAdmissible_iff`, `Order.Ideal.isDAdmissible_iff_toFilter_le_atTop`, `Order.Ideal.isDAdmissible_iff_cofinal_le`, `Order.Ideal.isDAdmissible_cofinal`, `Order.Ideal.IsDAdmissible.isNontrivial`, `Order.Ideal.isDAdmissible_iff_Iio_mem`: cofinality ideals and $D$-admissible ideals on preorders and linear orders.
- `Order.Ideal.trace`, `Order.Ideal.trace_def`, `Order.Ideal.mem_trace_iff`, `Order.Ideal.trace_mono`, `Order.Ideal.toFilter_trace`, `Filter.toIdeal_comap_val`, `Order.Ideal.isProper_trace_iff`, `Order.Ideal.isCofinal_iff_notMem_cofinal`, `Order.Ideal.isProper_trace_cofinal_iff`, `Order.Ideal.IsDAdmissible.trace`, `Order.Ideal.trace_cofinal_eq_cofinal`: restriction of an ideal to a subset and characterization of properness of the trace ideal.
- `Order.Ideal.tendsto_toFilter_iff`, `Order.Ideal.tendsto_toFilter_iff_isOpen`, `Order.Ideal.tendsto_toFilter_iff_ball`, `Order.Ideal.tendsto_toFilter_iff_dist`, `Order.Ideal.tendsto_cofinal_iff_tendsto_atTop`, `Order.Ideal.IsDAdmissible.tendsto_toFilter_of_tendsto_atTop`, `Order.Ideal.tendsto_toFilter_unique`, `Order.Ideal.tendsto_toFilter_trace_iff`, `Order.Ideal.tendsto_toFilter_trace_of_tendsto`: topological and pseudometric characterizations of ideal convergence of nets and Hausdorff uniqueness.
- `Order.Ideal.cofinal_nat_eq_cofinite`, `Order.Ideal.mem_cofinal_nat_iff`, `Order.Ideal.isDAdmissible_nat_iff`, `Order.Ideal.evenExtensionIdeal`, `Order.Ideal.evenExtensionIdeal_def`, `Order.Ideal.mem_evenExtensionIdeal_iff`, `Order.Ideal.isCofinal_range_two_mul`, `Order.Ideal.range_two_mul_mem_evenExtensionIdeal`, `Order.Ideal.isNontrivial_evenExtensionIdeal`, `Order.Ideal.isDAdmissible_evenExtensionIdeal`, `Order.Ideal.cofinal_lt_evenExtensionIdeal`, `Order.Ideal.not_isProper_trace_evenExtensionIdeal_range_two_mul`, `Order.Ideal.exists_tendsto_evenExtensionIdeal_not_tendsto_atTop`: cofinite identification on $\mathbb{N}$ and separation witnesses for D-admissible ideal convergence and cofinal traces.

**Literature-linked results**

- *theorem, exact match* — Proves characterizations of ideal convergence of nets in topological and pseudometric spaces, uniqueness of ideal limits in Hausdorff spaces, equivalence of cofinal-ideal convergence with ordinary net convergence, trace-ideal convergence, and separation of D-admissible ideal convergence from ordinary convergence on ℕ. (8 declarations; Lahiri & Das 2008)

**Sources**: [Lahiri & Das 2008](https://doi.org/10.14321/realanalexch.33.2.0431), *I and I* – Convergence of Nets*; [Lahiri & Das 2005](https://doi.org/10.21136/mb.2005.134133), *$I$ and $I^*$-convergence in topological spaces*; [Balcerzak, Dems & Komisarski 2006](https://doi.org/10.1016/j.jmaa.2006.05.040), *Statistical convergence and ideal convergence for sequences of functions*


