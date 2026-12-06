# Mean Ambiguity

Area `PaperLib.Optimization.MeanAmbiguity` of DeepMind's PaperLib: 1 modules, 36 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 36 | Equality-Mean Moment Ambiguity Sets, Box Strong Duality, and Lipschitz Clamping |

### Equality-Mean Moment Ambiguity Sets, Box Strong Duality, and Lipschitz Clamping

`PaperLib.Optimization.MeanAmbiguity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MeanAmbiguity/Basic.lean) · 36 public theorems · 8 definitions · 970 lines

Flags: 1 formalization caveat

This module develops equality-mean moment ambiguity sets over `ι → ℝ`, epigraph and minimax dual formulations, unconditional strong moment duality and dual attainment on symmetric coordinate boxes `symBox dBar r` (including degenerate faces `r i = 0`), coordinatewise Lipschitz clamping onto `[-K, K]`, and attainment / boundary-mean sharpness witnesses.

**Main declarations**

- `Optimization.meanAmbiguitySet`, `Optimization.meanAmbiguitySet_eq_momentAmbiguitySet`, `Optimization.meanAmbiguitySet_mono_support`, `Optimization.dirac_mem_meanAmbiguitySet_iff`, `Optimization.dirac_self_mem_meanAmbiguitySet`, `Optimization.integral_le_sSup_of_mem_meanAmbiguitySet`, `Optimization.affine_le_integral_of_mem_meanAmbiguitySet`, `Optimization.le_integral_of_affine_minorant_at_mean`.
- `Optimization.IsMeanDualEpigraphFeasible`, `Optimization.meanDualObj`, `Optimization.isMeanDualEpigraphFeasible_sSup`, `Optimization.le_meanDualObj_of_mem`, `Optimization.sInf_epigraph_eq_sInf_meanDualObj`, `Optimization.integral_le_meanDualObj`, `Optimization.sSup_integral_le_sInf_meanDualObj`.
- `Optimization.symBox`, `Optimization.self_mem_symBox`, `Optimization.bddAbove_sub_dotProduct_symBox`, `Optimization.exists_meanDualObj_eq_sSup_integral_symBox`, `Optimization.sInf_meanDualObj_eq_sSup_integral_symBox`, `Optimization.sInf_epigraph_eq_sSup_integral_symBox`.
- `Optimization.clampBox`, `Optimization.clampBox_mem_Icc`, `Optimization.clampBox_eq_self`, `Optimization.meanDualObj_update_clamp_le`, `Optimization.meanDualObj_clampBox_le`, `Optimization.exists_mem_Icc_meanDualObj_eq_sSup_integral_symBox`, `Optimization.sInf_Icc_meanDualObj_eq_sSup_integral_symBox`.
- `Optimization.symBox_abs_witness`, `Optimization.boundary_mean_sqrt_nonattainment_witness`, `Optimization.boundary_mean_indicator_gap_witness`.

**Literature-linked results**

- *theorem, close match* — Proves weak and unconditional strong moment duality on symmetric boxes around the mean (including zero-radius faces), bounded dual multiplier attainment via Lipschitz clamping, and boundary-mean non-attainment sharpness witnesses. (36 declarations; Wiesemann, Kühn & Sim 2014)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2014](https://doi.org/10.1137/1.9781611973433), *Lectures on Stochastic Programming: Modeling and Theory, Second Edition*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Wiesemann, Kühn & Sim 2014](https://doi.org/10.1287/opre.2014.1314), *Distributionally Robust Convex Optimization*


