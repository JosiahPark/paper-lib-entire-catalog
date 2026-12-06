# Metric Graph Skew Diffusion

Area `PaperLib.Probability.MetricGraphSkewDiffusion` of DeepMind's PaperLib: 9 modules, 463 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EffectiveConductance/DirichletEnergy` | 44 | Conductance-Weighted Metric Graphs, Dirichlet Energies, and Variational Harmonicity |
| `EffectiveConductance/Resistance` | 35 | Series–Parallel Conductance Laws and Variational Effective Resistance |
| `EffectiveConductance/ScaleStraightening` | 30 | Natural-Scale Straightening of Metric-Graph Skew Diffusions |
| `KirchhoffOperator` | 97 | Weighted Kirchhoff–Feller Operators, Green–Lagrange Symmetry, and Maximum Principle |
| `SkewHeatKernel/Basic` | 93 | Skew Brownian and Walsh Spider Heat Kernels, Occupation Laws, and Detailed Balance |
| `SkewHeatKernel/Semigroup` | 10 | Chapman–Kolmogorov Semigroup Laws and Sharpness Witnesses for Skew and Walsh Diffusions |
| `WalshMartingale` | 121 | Walsh Spider Observables, Bounded Kirchhoff Martingale Problems, and Star Exit Calculus |
| `WalshResolvent/GreenKernel` | 23 | Walsh Resolvent Green Kernels, Laplace Transforms, and Screened Poisson Equations |
| `WalshResolvent/HeatEquation` | 10 | Kolmogorov Backward Heat Equations and Vertex Transmission Laws |

### Conductance-Weighted Metric Graphs, Dirichlet Energies, and Variational Harmonicity

`PaperLib.Probability.MetricGraphSkewDiffusion.EffectiveConductance.DirichletEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/EffectiveConductance/DirichletEnergy.lean) · 44 public theorems · 9 definitions · 637 lines

Flags: 1 formalization caveat

Conductance-weighted metric multigraphs, canonical conductance skew transmission weights, piecewise affine extensions, discrete and continuum Dirichlet energies, variational energy minimization, and the three-way equivalence between continuum Kirchhoff harmonicity, discrete harmonicity of the affine extension, and Dirichlet energy minimization.

**Main declarations**

- `MetricGraph.discreteEdgeConductance`, `MetricGraph.conductanceSkewWeight`, `MetricGraph.compactHalfEdgeWeight_eq_sum_mul_conductanceSkewWeight`, `MetricGraph.isPosSkewTransmissionWeight_conductanceSkewWeight`
- `MetricGraph.affineExtension`, `MetricGraph.affineExtension_edgeMap`, `MetricGraph.discreteDirichletEnergy`, `MetricGraph.continuumDirichletEnergy`, `MetricGraph.continuumDirichletEnergy_eq_edgeDirichletBilinear`, `MetricGraph.continuumDirichletEnergy_eq_of_eqOn`
- `MetricGraph.HasC1EdgeProfiles`, `MetricGraph.continuumDirichletEnergy_affineExtension`, `MetricGraph.discreteDirichletEnergy_le_continuumDirichletEnergy`, `MetricGraph.continuumDirichletEnergy_eq_discreteDirichletEnergy_iff`
- `MetricGraph.outwardDeriv_affineExtension_outEdge`, `MetricGraph.outwardDeriv_affineExtension_inEdge`, `MetricGraph.kirchhoffFlux_affineExtension`, `MetricGraph.discreteConductanceLaplacian`, `MetricGraph.kirchhoffFlux_affineExtension_eq_discreteConductanceLaplacian`
- `MetricGraph.IsDiscreteConductanceHarmonicOn`, `MetricGraph.IsContinuumConductanceHarmonicOn`, `MetricGraph.continuumConductanceHarmonicOn_tfae`, `MetricGraph.isContinuumConductanceHarmonicOn_iff_affine_and_discrete`, `MetricGraph.isContinuumConductanceHarmonicOn_iff_min_energy`, `MetricGraph.exists_hasC1EdgeProfiles_witnesses_nontrivial`

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Berkolaiko & Kuchment 2012](https://doi.org/10.1090/surv/186), *Introduction to Quantum Graphs*; [Freidlin & Wentzell 1993](https://doi.org/10.1214/aop/1176989018), *Diffusion Processes on Graphs and the Averaging Principle*; [Kostrykin, Potthoff & Schrader 2012](https://doi.org/10.1063/1.4714661), *Brownian motions on metric graphs*; [Freidlin & Sheu 2000](https://doi.org/10.1007/pl00008726), *Diffusion processes on graphs: stochastic differential equations, large deviation principle*


### Series–Parallel Conductance Laws and Variational Effective Resistance

`PaperLib.Probability.MetricGraphSkewDiffusion.EffectiveConductance.Resistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/EffectiveConductance/Resistance.lean) · 35 public theorems · 8 definitions · 584 lines

Flags: 2 formalization caveats

Exact continuum Dirichlet energy minimization on parallel $m$-bridge and series two-edge metric multigraphs, walk resistance and loop erasure, variational discrete and continuum effective conductance and effective resistance, and nontrivial conductance-harmonicity witnesses.

**Main declarations**

- `MetricGraph.parallelBridgeGraph`, `MetricGraph.parallelBridge_min_continuumDirichletEnergy`, `MetricGraph.seriesTwoEdgeGraph`, `MetricGraph.isConnected_seriesTwoEdgeGraph`, `MetricGraph.seriesTwoEdge_unique_harmonic_and_min_energy`
- `MetricGraph.Walk.resistance`, `MetricGraph.Walk.resistance_append`, `MetricGraph.Walk.resistance_nonneg`, `MetricGraph.Walk.resistance_pos_of_ne`
- `MetricGraph.effectiveConductance`, `MetricGraph.effectiveResistance`, `MetricGraph.effectiveConductance_symm`, `MetricGraph.effectiveResistance_symm`, `MetricGraph.inv_walk_resistance_le_effectiveConductance`, `MetricGraph.effectiveConductance_pos`, `MetricGraph.effectiveConductance_eq_sInf_continuum`, `MetricGraph.effectiveResistance_nonneg`, `MetricGraph.effectiveResistance_pos`, `MetricGraph.effectiveResistance_le_walk_resistance`, `MetricGraph.sq_sub_le_effectiveResistance_mul_discreteDirichletEnergy`
- `MetricGraph.exists_conductanceHarmonic_witnesses_nontrivial`

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Freidlin & Wentzell 1993](https://doi.org/10.1214/aop/1176989018), *Diffusion Processes on Graphs and the Averaging Principle*; [Kostrykin, Potthoff & Schrader 2012](https://doi.org/10.1063/1.4714661), *Brownian motions on metric graphs*


### Natural-Scale Straightening of Metric-Graph Skew Diffusions

`PaperLib.Probability.MetricGraphSkewDiffusion.EffectiveConductance.ScaleStraightening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/EffectiveConductance/ScaleStraightening.lean) · 30 public theorems · 6 definitions · 591 lines

One-dimensional Feller natural-scale monotonicity on bounded intervals, the natural-scale straightened metric multigraph `scaleStraightenedGraph`, the straightening bijection and homeomorphism `scaleStraighteningEquiv` / `scaleStraighteningHomeomorph`, drift elimination under natural-scale coordinate changes, and the vertex Kirchhoff flux rescaling law.

**Main declarations**

- `MetricGraph.strictMonoOn_scaleFunction_Icc`, `MetricGraph.scaleFunction_pos_of_pos`, `MetricGraph.scaleFunction_mem_Ioo`, `MetricGraph.surjOn_scaleFunction_Ioo`
- `MetricGraph.scaleStraightenedGraph`, `MetricGraph.scaleOpenIntervalEquiv`, `MetricGraph.isPreconnected_scaleStraightenedGraph_iff`, `MetricGraph.isConnected_scaleStraightenedGraph_iff`, `MetricGraph.scaleStraighteningEquiv`, `MetricGraph.scaleStraighteningEquiv_edgeMap`, `MetricGraph.image_closedEdgeSet_scaleStraighteningEquiv`, `MetricGraph.continuous_scaleStraighteningEquiv`, `MetricGraph.scaleStraighteningHomeomorph`
- `MetricGraph.diffusionGenerator_profile_comp_scaleFunction`, `MetricGraph.diffusionGenerator_comp_scaleStraightening`, `MetricGraph.harmonic_comp_scaleStraightening_iff`, `MetricGraph.outwardDeriv_comp_scaleStraighteningEquiv_outEdge`, `MetricGraph.outwardDeriv_comp_scaleStraighteningEquiv_inEdge`, `MetricGraph.scaleRescaledWeight`, `MetricGraph.kirchhoffFlux_comp_scaleStraighteningEquiv`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Freidlin & Wentzell 1993](https://doi.org/10.1214/aop/1176989018), *Diffusion Processes on Graphs and the Averaging Principle*; [Kostrykin, Potthoff & Schrader 2012](https://doi.org/10.1063/1.4714661), *Brownian motions on metric graphs*; [Freidlin & Sheu 2000](https://doi.org/10.1007/pl00008726), *Diffusion processes on graphs: stochastic differential equations, large deviation principle*


### Weighted Kirchhoff–Feller Operators, Green–Lagrange Symmetry, and Maximum Principle

`PaperLib.Probability.MetricGraphSkewDiffusion.KirchhoffOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/KirchhoffOperator.lean) · 97 public theorems · 20 definitions · 1,240 lines

Flags: 1 formalization caveat

Weighted Kirchhoff–Feller operators on metric multigraphs, Green–Lagrange integration by parts, flux-balance and Kolmogorov cycle criteria for $L^2$-symmetry, and the Kirchhoff maximum principle.

**Main declarations**

- `MetricGraph.starRadial`, `MetricGraph.halfEdgeChart`, `MetricGraph.halfEdgeProfile`, `MetricGraph.outwardDeriv`, `MetricGraph.kirchhoffFlux`, `MetricGraph.IsSkewTransmissionWeight`, `MetricGraph.IsPosSkewTransmissionWeight`, `MetricGraph.SatisfiesKirchhoffAt`, `MetricGraph.InKirchhoffDomain`, `MetricGraph.graphDiffusionOp`
- `MetricGraph.halfEdgeWeight`, `MetricGraph.compactHalfEdgeWeight`, `MetricGraph.edgeDirichletBilinear`, `MetricGraph.edgeGeneratorPairing`, `MetricGraph.green_lagrange_identity`, `MetricGraph.ker_kirchhoff_subset_iff_exists_pos_smul`, `MetricGraph.exists_kirchhoffDomain_asymmetric_of_not_proportional`
- `MetricGraph.Walk.fwdWeightProd`, `MetricGraph.Walk.bwdWeightProd`, `MetricGraph.kolmogorov_cycle_weight_prod_eq`, `MetricGraph.unitTwoBridgeGraph`, `MetricGraph.eq_const_on_Icc_of_deriv_eq_zero`, `MetricGraph.eq_affine_on_Icc_of_second_deriv_eq_zero`, `MetricGraph.kirchhoff_maximum_principle`, `MetricGraph.kirchhoff_harmonic_eq_const`, `MetricGraph.exists_kirchhoff_witnesses_nontrivial`

**Sources**: [Berkolaiko & Kuchment 2012](https://doi.org/10.1090/surv/186), *Introduction to Quantum Graphs*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Freidlin & Wentzell 1993](https://doi.org/10.1214/aop/1176989018), *Diffusion Processes on Graphs and the Averaging Principle*; [Freidlin & Sheu 2000](https://doi.org/10.1007/pl00008726), *Diffusion processes on graphs: stochastic differential equations, large deviation principle*; [Kostrykin, Potthoff & Schrader 2012](https://doi.org/10.1063/1.4714661), *Brownian motions on metric graphs*


### Skew Brownian and Walsh Spider Heat Kernels, Occupation Laws, and Detailed Balance

`PaperLib.Probability.MetricGraphSkewDiffusion.SkewHeatKernel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/SkewHeatKernel/Basic.lean) · 93 public theorems · 10 definitions · 922 lines

Flags: 5 formalization caveats

Image-charge transition densities, Markov kernels, operator semigroups, ray occupation laws, radial folding projections, and reversible detailed balance for skew Brownian motion on `ℝ` and Walsh's spider Brownian motion on single-vertex star metric graphs under standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.heatKernel1D`, `PaperLib.ProbabilityTheory.heatKernel1D_abs`, `PaperLib.ProbabilityTheory.heatKernel1D_conv`, `PaperLib.ProbabilityTheory.dirichletHalfLineKernel`, `PaperLib.ProbabilityTheory.neumannHalfLineKernel`
- `PaperLib.ProbabilityTheory.skewHeatKernel`, `PaperLib.ProbabilityTheory.skewHeatKernel_eq_bool_walshSpiderDensity`, `PaperLib.ProbabilityTheory.skewBrownianKernel`, `PaperLib.ProbabilityTheory.isMarkovKernel_skewBrownianKernel`, `PaperLib.ProbabilityTheory.skewBrownianSemigroup`
- `PaperLib.ProbabilityTheory.walshSpiderDensity`, `PaperLib.ProbabilityTheory.walshGraphDensity`, `PaperLib.ProbabilityTheory.walshSpiderSemigroup`
- `PaperLib.ProbabilityTheory.integral_Ioi_walshSpiderDensity`, `PaperLib.ProbabilityTheory.sum_integral_Ioi_walshGraphDensity`, `PaperLib.ProbabilityTheory.walshSpiderSemigroup_comp_starRadial`, `PaperLib.ProbabilityTheory.skewSpeedWeight`, `PaperLib.ProbabilityTheory.skewHeatKernel_detailed_balance`, `PaperLib.ProbabilityTheory.walshSpiderDensity_detailed_balance`, `PaperLib.ProbabilityTheory.walshGraphDensity_detailed_balance`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Harrison & Shepp 1981](https://doi.org/10.1214/aop/1176994472), *On Skew Brownian Motion*; [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083979), *On Walsh's Brownian motions*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*


### Chapman–Kolmogorov Semigroup Laws and Sharpness Witnesses for Skew and Walsh Diffusions

`PaperLib.Probability.MetricGraphSkewDiffusion.SkewHeatKernel.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/SkewHeatKernel/Semigroup.lean) · 10 public theorems · 0 definitions · 518 lines

Half-line Dirichlet, Neumann, and cross-orthogonality convolutions, coordinate and point-carrier Chapman–Kolmogorov identities for Walsh spider and one-dimensional skew Brownian transition densities, operator semigroup composition on bounded measurable observables, and nontriviality and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.dirichletHalfLineKernel_chapman_kolmogorov`, `ProbabilityTheory.neumannHalfLineKernel_chapman_kolmogorov`, `ProbabilityTheory.dirichlet_neumann_cross_conv`
- `ProbabilityTheory.walshSpiderDensity_chapman_kolmogorov`, `ProbabilityTheory.walshGraphDensity_chapman_kolmogorov`, `ProbabilityTheory.skewHeatKernel_chapman_kolmogorov`
- `ProbabilityTheory.walshSpiderSemigroup_chapman_kolmogorov`, `ProbabilityTheory.skewBrownianSemigroup_chapman_kolmogorov`
- `ProbabilityTheory.exists_nontrivial_skewBrownianKernel_asymmetric`, `ProbabilityTheory.exists_skewHeatKernel_neg_and_not_isMarkovTransitionDensity`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Harrison & Shepp 1981](https://doi.org/10.1214/aop/1176994472), *On Skew Brownian Motion*; [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083979), *On Walsh's Brownian motions*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*


### Walsh Spider Observables, Bounded Kirchhoff Martingale Problems, and Star Exit Calculus

`PaperLib.Probability.MetricGraphSkewDiffusion.WalshMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/WalshMartingale.lean) · 121 public theorems · 19 definitions · 1,499 lines

Flags: 1 formalization caveat

Walsh spider coordinates, classical and bounded ($C^2_b$) star Kirchhoff domains, bridges to `InKirchhoffDomain` / `graphDiffusionOp`, Stroock–Varadhan radial intertwining, smooth radial-cutoff localization for Walsh angular martingales, symmetric two-ray Brownian realizations, and star exit / mean-exit-time potentials (`PaperLib.Real`, `PaperLib.MetricGraph`, `PaperLib.ProbabilityTheory`).

**Public declarations** (extracted from source; the module docstring lists none)

`deriv_zero_of_even`, `even_deriv_deriv_of_even`, `starMetricGraph`, `isPreconnected_of_unique_vertex`, `isConnected_of_unique_vertex`, `isPreconnected_starMetricGraph`, `isConnected_starMetricGraph`, `hasPosInfEdgeLen_starMetricGraph`, `starRayCoord`, `starRayCoord_rayMap_self`, `starRayCoord_rayMap_of_ne`, `starRayCoord_rayMap`, `starRayCoord_nonneg`, `starRayCoord_le_starRadial`, `sum_starRayCoord`, `walshAngularObs`, `walshAngularObs_rayMap`, `abs_walshAngularObs_le`, `sum_walshAngularObs`, `rayOutwardDeriv`, `rayOutwardDeriv_of_eq_on_Ici`, `rayOutwardDeriv_walshAngularObs`, `starKirchhoffFlux`, `IsStarKirchhoffTestFun`, `IsStarKirchhoffBoundedTestFun`, `IsStarKirchhoffBoundedTestFun.isStarKirchhoffTestFun`, `starLaplacian`, `starLaplacian_vertex_eq_of_common`, `IsStarKirchhoffBoundedTestFun.exists_uniform_bounds`, `starKirchhoffFlux_walshAngularObs`, `isStarKirchhoffTestFun_walshAngularObs`, `starLaplacian_walshAngularObs`, `dist_rayMap_of_unique_vertex`, `lipschitzWith_one_starRadial`, `continuous_starRadial`, `lipschitzWith_one_starRayCoord`, `continuous_starRayCoord`, `continuous_walshAngularObs`, `dist_starMetricGraph_rayMap`, `rayOutwardDeriv_comp_starRadial_of_even` …

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083979), *On Walsh's Brownian motions*; [Freidlin & Sheu 2000](https://doi.org/10.1007/pl00008726), *Diffusion processes on graphs: stochastic differential equations, large deviation principle*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*


### Walsh Resolvent Green Kernels, Laplace Transforms, and Screened Poisson Equations

`PaperLib.Probability.MetricGraphSkewDiffusion.WalshResolvent.GreenKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/WalshResolvent/GreenKernel.lean) · 23 public theorems · 4 definitions · 776 lines

Flags: 2 formalization caveats

One-dimensional Gaussian Laplace transform, coordinate and point-carrier Walsh $\lambda$-resolvent Green kernels, total resolvent mass, weighted detailed balance, raywise $C^2$ potential regularity, outward $p$-weighted Kirchhoff vertex law, screened Poisson equations, and positive/negative sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.integral_Ioi_exp_neg_mul_heatKernel1D`, `ProbabilityTheory.walshSpiderResolvent`, `ProbabilityTheory.walshSpiderResolvent_nonneg`, `ProbabilityTheory.walshSpiderResolvent_detailed_balance`
- `ProbabilityTheory.walshResolventKernel`, `ProbabilityTheory.walshResolventOp`, `ProbabilityTheory.walshResolventKernel_nonneg`, `ProbabilityTheory.integral_Ioi_exp_neg_mul_walshGraphDensity`, `ProbabilityTheory.sum_integral_Ioi_walshResolventKernel`, `ProbabilityTheory.walshResolventKernel_detailed_balance`
- `ProbabilityTheory.contDiffOn_walshResolventOp_rayMap`, `ProbabilityTheory.walshResolventOp_kirchhoff_zero`, `ProbabilityTheory.walshResolventOp_screened_poisson`, `ProbabilityTheory.walshResolventOp_screened_poisson_of_continuous`, `ProbabilityTheory.exists_nontrivial_walshResolventKernel_pos`, `ProbabilityTheory.exists_walshResolventKernel_neg`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Berkolaiko & Kuchment 2012](https://doi.org/10.1090/surv/186), *Introduction to Quantum Graphs*; [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083979), *On Walsh's Brownian motions*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*; [Kostrykin, Potthoff & Schrader 2012](https://doi.org/10.1063/1.4714661), *Brownian motions on metric graphs*


### Kolmogorov Backward Heat Equations and Vertex Transmission Laws

`PaperLib.Probability.MetricGraphSkewDiffusion.WalshResolvent.HeatEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MetricGraphSkewDiffusion/WalshResolvent/HeatEquation.lean) · 10 public theorems · 1 definitions · 701 lines

Raywise $C^\infty$ smoothness, Kolmogorov backward heat PDEs, outward $p$-weighted Kirchhoff vertex laws, and two-sided skew Brownian transmission at the junction for `walshSpiderSemigroup` and `skewBrownianSemigroup`.

**Main declarations**

- `ProbabilityTheory.hasDerivAt_heatKernel1D_spatial`, `ProbabilityTheory.hasDerivAt_deriv_heatKernel1D_spatial`, `ProbabilityTheory.hasDerivAt_heatKernel1D_time`, `ProbabilityTheory.heatKernel1D_heat_eq`, `ProbabilityTheory.walshSpiderDensity_heat_eq`
- `ProbabilityTheory.contDiffOn_walshSpiderSemigroup_rayMap`, `ProbabilityTheory.walshSpiderSemigroup_heat_eq_within`, `ProbabilityTheory.walshSpiderSemigroup_heat_eq`, `ProbabilityTheory.walshSpiderSemigroup_kirchhoff_zero`, `ProbabilityTheory.skewBrownianSemigroup_transmission_zero`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Berkolaiko & Kuchment 2012](https://doi.org/10.1090/surv/186), *Introduction to Quantum Graphs*; [Harrison & Shepp 1981](https://doi.org/10.1214/aop/1176994472), *On Skew Brownian Motion*; [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083979), *On Walsh's Brownian motions*; [Freidlin & Sheu 2000](https://doi.org/10.1007/pl00008726), *Diffusion processes on graphs: stochastic differential equations, large deviation principle*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*


