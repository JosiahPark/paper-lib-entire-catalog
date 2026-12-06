# Liquid

Area `PaperLib.Condensed.Liquid` of DeepMind's PaperLib: 5 modules, 388 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PBanachMeasures/PBanachSummability` | 69 | Quasi-Normed Spaces, `p`-Banach Spaces, and Summability in Sequence Spaces |
| `PBanachMeasures/RadonProfiniteMeasures` | 107 | Radon `p`-Liquid Measures on Profinite Spaces |
| `PConvexQuasiBanachAoki/AokiRolewiczEntropy` | 116 | `p`-Banach Subadditivity, Aoki–Rolewicz Metrization, and Polyhedral Entropy |
| `PRadialBanachMeasures/QuasiBanachMeasures` | 51 | `ℓ^p` Sequence Spaces, Non-Local Convexity, and Profinite Radon `p`-Measure Spaces |
| `PRadialBanachMeasures/QuasiBanachSpaces` | 45 | `p`-Normed Quasi-Banach Spaces, Aoki–Rolewicz Renorming, and Baire Principles |

### Quasi-Normed Spaces, `p`-Banach Spaces, and Summability in Sequence Spaces

`PaperLib.Condensed.Liquid.PBanachMeasures.PBanachSummability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PBanachMeasures/PBanachSummability.lean) · 69 public theorems · 22 definitions · 1,171 lines

This module develops the foundational theory of `p`-seminorms, `p`-norms, and complete `p`-normed (`p`-Banach) spaces for `0 < p ≤ 1` over normed fields `𝕜`, together with the sequence spaces `ℓ^p(I, 𝕜)` and their non-locally-convex geometry for `0 < p < 1`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Condensed.LiquidNuclear.PSeminorm`: `p`-seminorms on a `𝕜`-module `E`, with `FunLike`, pointwise zero/addition/partial-order instances, and linear-map pullback `PaperLib.Condensed.LiquidNuclear.PSeminorm.comp`.
- `PaperLib.Condensed.LiquidNuclear.PNorm`: point-separating `p`-norms inducing metric and uniform space structures (`PaperLib.Condensed.LiquidNuclear.PNorm.toMetricSpace`, `PaperLib.Condensed.LiquidNuclear.PNorm.toUniformSpace`) and canonical `1`-norms on normed spaces (`PaperLib.Condensed.LiquidNuclear.PNorm.ofNormedSpace`).
- `PaperLib.Condensed.LiquidNuclear.PBanachSpace`: bundled complete `p`-normed spaces (`0 < p ≤ 1`), with Banach-space embedding `PaperLib.Condensed.LiquidNuclear.PBanachSpace.ofBanach`, closed subspaces `PaperLib.Condensed.LiquidNuclear.PBanachSpace.closedSubspace`, and quotients `PaperLib.Condensed.LiquidNuclear.PBanachSpace.quotient`.
- `PaperLib.Condensed.LiquidNuclear.lpSequenceSpace`, `PaperLib.Condensed.LiquidNuclear.lpPNorm`, `PaperLib.Condensed.LiquidNuclear.lpPBanachSpace`, `PaperLib.Condensed.LiquidNuclear.lpSequenceInclusion`: the sequence spaces `ℓ^p(I, 𝕜)` (`0 < p ≤ 1`), their `p`-Banach structures, and canonical linear inclusions `ℓ^p(I, 𝕜) →ₗ[𝕜] ℓ^q(I, 𝕜)`.

**Main results**

- `PaperLib.Condensed.LiquidNuclear.rpow_add_le_add_rpow_of_pos_le_one`, `PaperLib.Condensed.LiquidNuclear.rpow_add_lt_add_rpow_of_pos_lt_one`, `PaperLib.Condensed.LiquidNuclear.rpow_sum_le_sum_rpow`, `PaperLib.Condensed.LiquidNuclear.sum_rpow_rpow_inv_le_of_le`: scalar `p`-subadditivity and monotonicity of finite `ℓ^p` quasi-norms.
- `PaperLib.Condensed.LiquidNuclear.PNorm.continuous`, `PaperLib.Condensed.LiquidNuclear.PNorm.isPSubadditiveNorm_rpow_inv`: continuity of a `p`-norm in its induced topology and bridge to `NormedSpace.IsPSubadditiveNorm`.
- `PaperLib.Condensed.LiquidNuclear.PBanachSpace.tendsto_sum_of_summable_pNorm`, `PaperLib.Condensed.LiquidNuclear.PBanachSpace.quotient`: unconditional series convergence in `p`-Banach spaces and completeness of quotients by closed submodules.
- `PaperLib.Condensed.LiquidNuclear.completeSpace_lpSequenceSpace`, `PaperLib.Condensed.LiquidNuclear.lpSequence_inclusion_monotone_lt`: completeness of `ℓ^p(I, 𝕜)` and monotonicity / strict contraction / strict inclusion for `0 < p < q ≤ 1`.
- `PaperLib.Condensed.LiquidNuclear.lpSequenceSpace_convexHull_ball_unbounded`, `PaperLib.Condensed.LiquidNuclear.not_locallyConvexSpace_lpSequenceSpace`, `PaperLib.Condensed.LiquidNuclear.pBanachSpaceWitness_nontrivial`, `PaperLib.Condensed.LiquidNuclear.not_locallyConvexSpace_pBanachSpaceWitness`: unbounded convex hulls of `p`-norm balls and failure of local convexity for `0 < p < 1`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Scholze 2026](https://doi.org/10.48550/arxiv.2605.03655), *Lectures on Analytic Geometry*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Radon `p`-Liquid Measures on Profinite Spaces

`PaperLib.Condensed.Liquid.PBanachMeasures.RadonProfiniteMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PBanachMeasures/RadonProfiniteMeasures.lean) · 107 public theorems · 25 definitions · 1,445 lines

This module develops finitely supported signed `p`-measures (`FinitePMassMeasure`), profinite inverse-system `p`-liquid signed measures (`ProfinitePLiquidMeasure`) and `< q`-liquid measures (`ProfiniteLtLiquidMeasure`) for `0 < p ≤ 1`, their `p`-Banach structures, pushforward functoriality, exponent comparison, cofiltered convergence (`profinitePLiquidMeasure_limit`), universal integration of continuous maps (`integrateContinuous`) into arbitrary `p`-Banach spaces on compact Hausdorff totally disconnected spaces, and concrete witnesses on the Cantor space `ℕ → Bool`, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`FinitePMassMeasure`, `toFinsupp_apply`, `ext`, `toFinsupp_injective`, `coe_zero`, `coe_add`, `coe_neg`, `coe_sub`, `coe_smul`, `coe_sum`, `dirac`, `dirac_apply`, `dirac_apply_self`, `dirac_apply_of_ne`, `eq_sum_dirac`, `pVariation`, `pVariation_def`, `pVariation_eq_sum_fintype`, `pVariation_zero`, `pVariation_dirac`, `pVariation_nonneg`, `pVariation_neg`, `pVariation_smul`, `pVariation_eq_zero`, `abs_rpow_le_pVariation`, `pVariation_add_le`, `pVariation_add_le_two_rpow`, `pVariation_sum_le`, `pNorm`, `pNorm_apply`, `completeSpace`, `pBanachSpace`, `pBanachSpace_pNorm_apply`, `map`, `map_dirac`, `map_id`, `map_comp`, `map_map`, `pVariation_map_le`, `castExponent` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### `p`-Banach Subadditivity, Aoki–Rolewicz Metrization, and Polyhedral Entropy

`PaperLib.Condensed.Liquid.PConvexQuasiBanachAoki.AokiRolewiczEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PConvexQuasiBanachAoki/AokiRolewiczEntropy.lean) · 116 public theorems · 17 definitions · 1,485 lines

This module develops `p`-subadditive quasi-norm maps and `p`-norm maps (`0 < p ≤ 1`), Aoki–Rolewicz metrization for sum- and max-type quasi-norms, sequence space embeddings `ℓ^p ↪ ℓ^q`, `p`-convex hull identities for unit `p`-balls, polynomial-in-cardinality covering-number entropy bounds for `ℓ^p`-balls in `ℓ^q` (`0 < p < q ≤ 1`) and their profinite projections, and concrete sharpness witnesses, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPSubadditiveNormMap`, `isPSubadditiveNormMap_def`, `isPSubadditiveNormMap_iff`, `IsPNormMap`, `isPNormMap_def`, `isPNormMap_iff`, `IsQuasiNormMap`, `isQuasiNormMap_def`, `isQuasiNormMap_iff`, `IsMaxQuasiNormMap`, `isMaxQuasiNormMap_def`, `isMaxQuasiNormMap_iff`, `IsQuasiCompleteMap`, `isQuasiCompleteMap_def`, `isQuasiCompleteMap_iff`, `IsPSubadditiveNormMap.pos`, `IsPSubadditiveNormMap.le_one`, `IsPSubadditiveNormMap.nonneg`, `IsPSubadditiveNormMap.eq_zero_iff`, `IsPSubadditiveNormMap.map_zero`, `IsPSubadditiveNormMap.smul`, `IsPSubadditiveNormMap.neg`, `IsPSubadditiveNormMap.add_rpow_le`, `IsPSubadditiveNormMap.sum_rpow_le`, `IsPNormMap.map_zero`, `IsPNormMap.eq_zero_of_map_eq_zero`, `IsPNormMap.eq_zero_iff`, `IsPNormMap.add_le`, `IsPNormMap.smul`, `IsPNormMap.neg`, `IsPNormMap.nonneg`, `IsPNormMap.sub_comm`, `IsPNormMap.sub_le`, `IsPNormMap.abs_sub_le`, `IsPNormMap.sum_le`, `pNormMetricSpace`, `pNormMetricSpace_dist`, `pNormMetricSpace_edist`, `IsPSubadditiveNormMap.isPNormMap_rpow`, `IsPNormMap.isPSubadditiveNormMap_rpow_inv` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### `ℓ^p` Sequence Spaces, Non-Local Convexity, and Profinite Radon `p`-Measure Spaces

`PaperLib.Condensed.Liquid.PRadialBanachMeasures.QuasiBanachMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PRadialBanachMeasures/QuasiBanachMeasures.lean) · 51 public theorems · 15 definitions · 1,218 lines

Develops `ℓ^p(S, 𝕜)` (`PaperLib.Condensed.Liquid.lpSeqSpace`) as a complete `p`-normed quasi-Banach space for `0 < p ≤ 1`, failure of local convexity on `ℓ^p(ℕ, ℝ)` for `0 < p < 1` via unboundedness of the convex hull of the unit `p`-ball, finite and profinite `p`-bounded real Radon measures `ℳ_p(S)` (`PaperLib.Condensed.Liquid.ProfinitePRadonMeasure`) and `ℳ_{<q}(S)` (`PaperLib.Condensed.Liquid.ProfiniteLtPRadonMeasure`), Hölder / log-convexity interpolation, and strict inclusions `ℓ^p ⊊ ℓ^q` and `ℳ_p(2^ℕ) ⊊ ℳ_q(2^ℕ)`, under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.Liquid.lpSeqSpace`, `PaperLib.Condensed.Liquid.lpSeqInclusion`: `ℓ^p(S, 𝕜)` sequence spaces and canonical linear inclusions `ℓ^p ↪ ℓ^q` for `0 < p ≤ q`.
- `PaperLib.Condensed.Liquid.FinitePRadonMeasure`, `PaperLib.Condensed.Liquid.FinitePRadonMeasure.dirac`, `PaperLib.Condensed.Liquid.FinitePRadonMeasure.castExponent`, `PaperLib.Condensed.Liquid.FinitePRadonMeasure.pVariation`: finitely supported signed `p`-measures and their `p`-variation.
- `PaperLib.Condensed.Liquid.ProfinitePRadonMeasure`, `PaperLib.Condensed.Liquid.ProfinitePRadonMeasure.totalPVariation`, `PaperLib.Condensed.Liquid.ProfinitePRadonMeasure.dirac`, `PaperLib.Condensed.Liquid.ProfinitePRadonMeasure.castExponent`: profinite `p`-bounded real Radon measures over `DiscreteQuotient S`.
- `PaperLib.Condensed.Liquid.ProfiniteLtPRadonMeasure`, `PaperLib.Condensed.Liquid.ProfiniteLtPRadonMeasure.ofPLiquid`, `PaperLib.Condensed.Liquid.ProfiniteLtPRadonMeasure.toPLiquid`: `< q`-bounded profinite real Radon measures `ℳ_{<q}(S) ⊆ ℳ_q(S)`.

**Main results**

- `PaperLib.Condensed.Liquid.isPNormedQuasiBanach_lp`, `PaperLib.Condensed.Liquid.lpSeqInclusion_norm_le`, `PaperLib.Condensed.Liquid.lp_inclusion_continuous`: completeness, contractivity, and continuity of `ℓ^p(S, 𝕜)` inclusions for `0 < p ≤ q ≤ 1`.
- `PaperLib.Condensed.Liquid.lp_convexHull_unitBall_unbounded`, `PaperLib.Condensed.Liquid.not_locallyConvexSpace_lp`: failure of local convexity on `ℓ^p(ℕ, ℝ)` for `0 < p < 1`.
- `PaperLib.Condensed.Liquid.finset_rpow_holder_interpolation`, `PaperLib.Condensed.Liquid.lp_holder_interpolation`, `PaperLib.Condensed.Liquid.finitePRadonMeasure_holder_interpolation`, `PaperLib.Condensed.Liquid.profinitePRadonMeasure_holder_interpolation`: Hölder / log-convexity interpolation inequalities.
- `PaperLib.Condensed.Liquid.isPNormedQuasiBanach_finitePMassMeasure`, `PaperLib.Condensed.Liquid.isPNormedQuasiBanach_profinitePRadonMeasure`: complete `p`-normed quasi-Banach structures on finite and profinite `p`-measures.
- `PaperLib.Condensed.Liquid.profinitePRadonMeasure_castExponent_injective`, `PaperLib.Condensed.Liquid.profinitePRadonMeasure_castExponent_norm_le`, `PaperLib.Condensed.Liquid.profinitePRadonMeasure_toLtLiquid_factor`, `PaperLib.Condensed.Liquid.exists_profinitePRadonMeasure_cantor_not_mem_range`, `PaperLib.Condensed.Liquid.pConvexSeq_lp_strictInclusion_interpolation`: injective factorings, strict inclusions on `ℓ^p` and `ℳ_p(2^ℕ)`, and synthesis.

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### `p`-Normed Quasi-Banach Spaces, Aoki–Rolewicz Renorming, and Baire Principles

`PaperLib.Condensed.Liquid.PRadialBanachMeasures.QuasiBanachSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PRadialBanachMeasures/QuasiBanachSpaces.lean) · 45 public theorems · 8 definitions · 1,088 lines

Self-contained development of complete `p`-normed quasi-Banach spaces (`0 < p ≤ 1`), induced complete `p`-metrics and Baire spaces, operator quasi-norms, Aoki–Rolewicz `p`-renorming via Frink's dyadic chain inequality, `p`-convex absolute series convergence, and the Baire-category principles (Banach–Steinhaus, Open Mapping, Bounded Inverse, and Closed Graph) with concrete non-degenerate positive and negative witnesses, under standard Lean axioms.

**Main declarations**

- `PaperLib.Condensed.NuclearLiquidSolid.IsPNormedQuasiBanach`, `.pMetricSpace`, `.baireSpace_pMetricSpace`: complete `p`-normed quasi-Banach spaces (`0 < p ≤ 1`) and their induced complete `p`-metric spaces.
- `PaperLib.Condensed.NuclearLiquidSolid.IsPNormedQuasiBanach.opQuasiNorm`, `.aokiRolewicz_pSubadditive_triangle`: operator quasi-norm and sharp `p`-subadditive triangle inequality.
- `PaperLib.Condensed.NuclearLiquidSolid.IsQuasiNormFun`, `.aokiRolewiczExponent`, `.pNormRenorm`, `.aokiRolewicz_renorm_equiv`: Frink's dyadic chain inequality and Aoki–Rolewicz `p`-renorming.
- `PaperLib.Condensed.NuclearLiquidSolid.summable_of_summable_norm_rpow`, `.banachSteinhaus_pNormed`, `.openMapping_pNormed`, `.boundedInverse_pNormed`, `.closedGraph_pNormed`: `p`-convex series convergence and Baire-category theorems.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


