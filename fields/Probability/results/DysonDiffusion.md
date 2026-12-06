# Dyson Diffusion

Area `PaperLib.Probability.DysonDiffusion` of DeepMind's PaperLib: 1 modules, 83 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EquilibriumPillar` | 83 | Equilibrium Dyson Diffusion (β = 2) and Path-Space Pillars |

### Equilibrium Dyson Diffusion (β = 2) and Path-Space Pillars

`PaperLib.Probability.DysonDiffusion.EquilibriumPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DysonDiffusion/EquilibriumPillar.lean) · 83 public theorems · 16 definitions · 1,497 lines

Flags: **3 megatheorems** (stated, not proved) · 6 results depend on megatheorems

This module defines the canonical infinite-dimensional Dyson stochastic differential equation (`β = 2`), conditional inner-particle drift, path tail $\sigma$-algebra, sequence/path shifts, and splicing/recombination primitives under standard Lean axioms; constructs regular conditional disintegration kernels (`dysonCondKernel` and `dysonQuenchedKernel`) via `ProbabilityTheory.condDistrib`; proves cross-universe equilibrium law uniqueness (`eq_of_isEquilibriumDysonLaw`) and consistency of `m`-labeled, unlabeled, and quenched equilibrium path laws (`osada_sine2_dyson_labeled_consistency`) under standard Lean axioms; states the three atomic published equilibrium-diffusion megatheorems (reversible existence/ISDE uniqueness, path tail triviality, and conditional finite-dimensional SDE equivalence); derives `osada_tanemura_exists_sine2_dyson_isde`, `isEquilibriumDysonLaw_reversible`, and `kawamoto_osada_tanemura_sine2_dyson_lyonsZheng` (via `exists_lyonsZheng_of_reversible_isde`), together with `IsSine2DysonDiffusion` and standard-Lean-axioms inhabitation/sharpness witnesses.

**Megatheorems (literature results taken as axioms)**

- `osada_tanemura_exists_reversible_sine2_dyson_isde` — Existence, ISDE uniqueness, and finite-horizon unlabeled time-reversibility of the infinite-dimensional equilibrium Dyson diffusion (`β = 2`) [Fukushima, Oshima & Takeda 2011; Anderson, Guionnet & Zeitouni 2009]
- `osada_tanemura_sine2_dyson_pathTail_zero_one` — Path-tail zero-one law for the equilibrium Dyson diffusion (`β = 2`) [Fukushima, Oshima & Takeda 2011; Anderson, Guionnet & Zeitouni 2009]
- `kawamoto_osada_tanemura_sine2_dyson_cond_sde_equiv` — Conditional finite-dimensional Dyson SDE equivalence on `[0, T]` [Fukushima, Oshima & Takeda 2011]

**Main definitions**

- `PaperLib.ProbabilityTheory.dysonInnerDriftCoord`, `PaperLib.ProbabilityTheory.dysonInnerDrift`, `PaperLib.ProbabilityTheory.dysonFullDriftAt`, `PaperLib.ProbabilityTheory.HasDysonFullDrift`, `PaperLib.ProbabilityTheory.IsDysonISDESolution`.
- `PaperLib.ProbabilityTheory.pathMultiTailSigma`, `PaperLib.ProbabilityTheory.pathTailSigmaField`, `PaperLib.ProbabilityTheory.spliceOrderedSeq`, `PaperLib.ProbabilityTheory.recombinePoint`, `PaperLib.ProbabilityTheory.innerOrderedPathToEuclid`, `PaperLib.ProbabilityTheory.shiftOrderedZSeq`, `PaperLib.ProbabilityTheory.shiftOrderedZPath`.
- `PaperLib.ProbabilityTheory.dysonCondKernel`, `PaperLib.ProbabilityTheory.dysonQuenchedKernel`.
- `PaperLib.ProbabilityTheory.IsEquilibriumDysonLaw`, `PaperLib.ProbabilityTheory.IsSine2DysonDiffusion`.

**Main results**

- `PaperLib.ProbabilityTheory.measurable_dysonCondKernel`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_dysonCondKernel`, `PaperLib.ProbabilityTheory.dysonCondKernel_disintegration`, `PaperLib.ProbabilityTheory.dysonCondKernel_innerChamber_ae`, `PaperLib.ProbabilityTheory.dysonCondKernel_support_ae`.
- `PaperLib.ProbabilityTheory.measurable_dysonQuenchedKernel`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_dysonQuenchedKernel`, `PaperLib.ProbabilityTheory.dysonQuenchedKernel_disintegration`, `PaperLib.ProbabilityTheory.dysonQuenchedKernel_eval_zero_ae`.
- `PaperLib.ProbabilityTheory.eq_of_isEquilibriumDysonLaw`, `PaperLib.ProbabilityTheory.osada_tanemura_exists_reversible_sine2_dyson_isde`, `PaperLib.ProbabilityTheory.osada_tanemura_exists_sine2_dyson_isde`, `PaperLib.ProbabilityTheory.isEquilibriumDysonLaw_reversible`, `PaperLib.ProbabilityTheory.osada_tanemura_sine2_dyson_pathTail_zero_one`, `PaperLib.ProbabilityTheory.osada_sine2_dyson_labeled_consistency`, `PaperLib.ProbabilityTheory.kawamoto_osada_tanemura_sine2_dyson_lyonsZheng`, `PaperLib.ProbabilityTheory.kawamoto_osada_tanemura_sine2_dyson_cond_sde_equiv`.
- `PaperLib.ProbabilityTheory.dysonFullDriftAt_shiftOrderedZSeq`, `PaperLib.ProbabilityTheory.hasDysonFullDrift_shiftOrderedZSeq_iff`, `PaperLib.ProbabilityTheory.exists_sine2_dyson_diffusion`, `PaperLib.ProbabilityTheory.exists_sine2_point_field`, `PaperLib.ProbabilityTheory.exists_isLocallyFiniteOrderedSeq_int`, `PaperLib.ProbabilityTheory.not_isSine2PointField_nonpos`, `PaperLib.ProbabilityTheory.not_isEquilibriumDysonLaw_nonpos`, `PaperLib.ProbabilityTheory.not_isSine2DysonDiffusion_nonpos`, `PaperLib.ProbabilityTheory.not_exists_orderedZSeq_unlabel_nat`, `PaperLib.ProbabilityTheory.not_isLocallyFiniteSet_atanSeq`.

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


