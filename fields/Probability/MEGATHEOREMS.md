# Megatheorems in PaperLib/Probability

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **42** in `PaperLib/Probability`, with **191** tagged corollaries across 35 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Affine Recurrence

- **Guivarc'h–Le Page Theorem for Multivariate Affine Stochastic Recurrence Equations** — `guivarch_le_page_affine_sre` in [`PaperLib.Probability.AffineRecurrence.GuivarchLePage`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineRecurrence/GuivarchLePage.lean). Sources: [Guivarc'h & Le Page 2016](https://doi.org/10.1214/15-aihp668); [Kesten 1973](https://doi.org/10.1007/bf02392040)

## Central Limit Theorem

- **Bentkus's multivariate Berry–Esseen theorem over convex sets** — `bentkus_convex_berryEsseen` in [`PaperLib.Probability.CentralLimitTheorem.BentkusConvex`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/BentkusConvex.lean). Sources: [Bentkus 2003](https://doi.org/10.1016/s0378-3758(02)00094-0); [Raič 2019](https://doi.org/10.3150/18-bej1072); [Götze 1991](https://doi.org/10.1214/aop/1176990448)

## Coupling

- **Coulibaly-Pasquier–Miclo Spherical-Cap Intertwining Existence Theorem** — `coulibaly_pasquier_miclo_sphericalCap_intertwining` in [`PaperLib.Probability.Coupling.SphericalIntertwining`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Coupling/SphericalIntertwining.lean). Sources: [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479); [Rogers & Pitman 1981](https://doi.org/10.1214/aop/1176994363)
- **Arnaudon–Coulibaly-Pasquier–Miclo Three-Way Spherical-Cap Coupling and Law Uniqueness Theorem** — `arnaudon_coulibaly_pasquier_miclo_three_couplings` in [`PaperLib.Probability.Coupling.SphericalIntertwining`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Coupling/SphericalIntertwining.lean). Sources: [Arnaudon, Coulibaly-Pasquier & Miclo 2024](https://doi.org/10.5802/jep.258); [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479); [Lindvall & Rogers 1986](https://doi.org/10.1214/aop/1176992442)

## Diffusion

- **Stroock–Varadhan Uniqueness Theorem for the Multidimensional Martingale Problem** — `stroock_varadhan_martingale_problem_uniqueness` in [`PaperLib.Probability.Diffusion.EllipticMartingaleUniqueness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/EllipticMartingaleUniqueness.lean). Sources: [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220304); [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220404)
- **Haussmann–Pardoux Diffusion Time Reversal and Girsanov Relative-Entropy Stability** — `haussmann_pardoux_reverse_diffusion` in [`PaperLib.Probability.Diffusion.TimeReversal`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TimeReversal.lean). Sources: [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362); [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5)

## Discrete Random Matrix

- **Jain--Sah--Sawhney smallest singular value tail bound for discrete random matrices** — `jain_sah_sawhney_smallest_singular_value` in [`PaperLib.Probability.DiscreteRandomMatrix.SmallestSingularValue`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DiscreteRandomMatrix/SmallestSingularValue.lean). Sources: [Jain, Sah & Sawhney 2021](https://doi.org/10.1007/s00039-021-00580-6); [Tikhomirov 2020](https://doi.org/10.4007/annals.2020.191.2.6); [Bourgain, Vu & Wood 2009](https://doi.org/10.1016/j.jfa.2009.04.016)

## Dyson Diffusion

- **Existence, ISDE uniqueness, and finite-horizon unlabeled time-reversibility of the infinite-dimensional equilibrium Dyson diffusion (`β = 2`)** — `osada_tanemura_exists_reversible_sine2_dyson_isde` in [`PaperLib.Probability.DysonDiffusion.EquilibriumPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DysonDiffusion/EquilibriumPillar.lean). Sources: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091); [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334)
- **Path-tail zero-one law for the equilibrium Dyson diffusion (`β = 2`)** — `osada_tanemura_sine2_dyson_pathTail_zero_one` in [`PaperLib.Probability.DysonDiffusion.EquilibriumPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DysonDiffusion/EquilibriumPillar.lean). Sources: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091); [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334)
- **Conditional finite-dimensional Dyson SDE equivalence on `[0, T]`** — `kawamoto_osada_tanemura_sine2_dyson_cond_sde_equiv` in [`PaperLib.Probability.DysonDiffusion.EquilibriumPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DysonDiffusion/EquilibriumPillar.lean). Sources: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091)

## First Passage Percolation

- **Damron–Hanson Exposed-Facet Busemann Geodesic Theorem** — `damron_hanson_facet_busemann_geodesic` in [`PaperLib.Probability.FirstPassagePercolation.BusemannExistence`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FirstPassagePercolation/BusemannExistence.lean). Sources: [Damron & Hanson 2014](https://doi.org/10.1007/s00220-013-1875-y)

## Generic Chaining

- **Latała's Gaussian chaos moment inequality** — `latala_gaussian_chaos_moments_le` in [`PaperLib.Probability.GenericChaining.LatalaChaos`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/LatalaChaos.lean). Sources: [Latała 2006](https://doi.org/10.1214/009117906000000421); [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001)

## Interacting Particle System

- **Non-triviality and universal upper bound of the ARW critical density on `ℤ^d`** — `rolla_sidoravicius_zindy_criticalDensity_bounds` in [`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.ThresholdSharpness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/ThresholdSharpness.lean). Sources: [Rolla, Sidoravicius & Zindy 2019](https://doi.org/10.1007/s00023-019-00797-0); [Stauffer & Taggi 2018](https://doi.org/10.1214/17-aop1224); [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5); [Sidoravicius & Teixeira 2017](https://doi.org/10.1214/17-ejp50)

## Kernel

- **Barlow–Bass and Andres–Barlow characterization of sub-Gaussian heat kernel bounds `HK(β)`** — `barlowBass_satisfiesHK_iff_doubling_poincare_cutoffSobolev` in [`PaperLib.Probability.Kernel.WeightedGraphHeatKernel.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Kernel/WeightedGraphHeatKernel/Pillars.lean). Sources: [Barlow & Bass 2003](https://doi.org/10.1090/s0002-9947-03-03414-7); [Barlow, Bass & Kumagai 2006](https://doi.org/10.2969/jmsj/1149166785); [Barlow 2017](https://doi.org/10.1017/9781107415690)
- **Barlow–Bass sub-Gaussian heat kernel theorem on graphical Sierpiński carpets** — `barlowBass_carpet_satisfiesHKAlphaBeta` in [`PaperLib.Probability.Kernel.WeightedGraphHeatKernel.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Kernel/WeightedGraphHeatKernel/Pillars.lean). Sources: [Barlow & Bass 1999](https://doi.org/10.4153/cjm-1999-031-4); [Barlow & Bass 1992](https://doi.org/10.1007/bf01192060)

## Markov Chain

- **Goldberg–Martin–Paterson Polynomial Mixing Theorem for Grid $3$-Colorings** — `glauber_grid_three_coloring_mixing` in [`PaperLib.Probability.MarkovChain.GlauberGridColoring`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovChain/GlauberGridColoring.lean). Sources: [Goldberg, Martin & Paterson 2004](https://doi.org/10.1002/rsa.20002)

## Mated CRT

- **Duplantier--Miller--Sheffield and Gwynne--Miller--Sheffield SLE--LQG cell embedding and polynomial diameter--area tail theorem** — `dms_gms_mated_crt_embedding` in [`PaperLib.Probability.MatedCRT.Embedding`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatedCRT/Embedding.lean). Sources: [Gwynne, Miller & Sheffield 2021](https://doi.org/10.1214/20-aop1487); [Gwynne, Miller & Sheffield 2019](https://doi.org/10.1214/19-ejp325); [Duplantier & Sheffield 2011](https://doi.org/10.1007/s00222-010-0308-1)

## Oriented Percolation

- **Critical Box-Crossing Property for Two-Dimensional Oriented Site Percolation** — `duminilCopin_tassion_teixeira_critical_box_crossing` in [`PaperLib.Probability.OrientedPercolation.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OrientedPercolation/Pillars.lean). Sources: [Durrett 1984](https://doi.org/10.1214/aop/1176993140); [Seymour & Welsh 1978](https://doi.org/10.1016/s0167-5060(08)70509-0); [Russo 1981](https://doi.org/10.1007/bf00535742)
- **Quenched Survival of Oriented Bond Percolation with Geometric Time-Layer Defects** — `hilario_sa_sanchis_teixeira_geometric_defects` in [`PaperLib.Probability.OrientedPercolation.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OrientedPercolation/Pillars.lean). Sources: [Hilário, Sá, Sanchis & Teixeira 2026](https://doi.org/10.1007/s00440-026-01470-4); [Hilário, Sá, Sanchis & Teixeira 2023](https://doi.org/10.1214/22-aap1887); [Durrett 1984](https://doi.org/10.1214/aop/1176993140)

## Percolation

- **Camia–Newman full scaling limit of planar critical percolation interface loops** — `camia_newman_interface_loop_convergence` in [`PaperLib.Probability.Percolation.ConformalLoopGasket`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/ConformalLoopGasket.lean). Sources: [Camia & Newman 2006](https://doi.org/10.1007/s00220-006-0086-1); [Schramm, Smirnov & Garban 2011](https://doi.org/10.1214/11-aop659)
- **Supercritical Finite-Cluster Volume Tail Theorem** — `kesten_zhang_finite_bondCluster_tail` in [`PaperLib.Probability.Percolation.FiniteClusterTail`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/FiniteClusterTail.lean). Sources: [Kesten & Zhang 1990](https://doi.org/10.1214/aop/1176990844); [Aizenman & Barsky 1987](https://doi.org/10.1007/bf01212322)
- **Nolin quasi-multiplicativity of planar critical arm probabilities** — `nolin_arm_quasi_multiplicativity` in [`PaperLib.Probability.Percolation.PlanarArmExponents`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/PlanarArmExponents.lean). Sources: [Nolin 2008](https://doi.org/10.1214/ejp.v13-565); [Kesten 1986](https://doi.org/10.1007/bf00776239)
- **Smirnov–Werner critical planar polychromatic and half-plane arm exponents** — `smirnov_werner_arm_exponents` in [`PaperLib.Probability.Percolation.PlanarArmExponents`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/PlanarArmExponents.lean). Sources: [Smirnov & Werner 2001](https://doi.org/10.4310/mrl.2001.v8.n6.a4)
- **Lawler–Schramm–Werner critical planar one-arm exponent** — `lawler_schramm_werner_one_arm_exponent` in [`PaperLib.Probability.Percolation.PlanarArmExponents`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/PlanarArmExponents.lean). Sources: [Lawler, Schramm & Werner 2002](https://doi.org/10.1214/ejp.v7-101); [Smirnov & Werner 2001](https://doi.org/10.4310/mrl.2001.v8.n6.a4)
- **Beffara–Nolin monochromatic planar arm exponents** — `beffara_nolin_monochromatic_arm_exponents` in [`PaperLib.Probability.Percolation.PlanarArmExponents`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/PlanarArmExponents.lean). Sources: [Nolin 2008](https://doi.org/10.1214/ejp.v13-565); [Smirnov & Werner 2001](https://doi.org/10.4310/mrl.2001.v8.n6.a4); [Lawler, Schramm & Werner 2002](https://doi.org/10.1214/ejp.v7-101)
- **Barlow's quenched Gaussian heat-kernel lower bound** — `barlow_quenched_heatKernel_lower_bound` in [`PaperLib.Probability.Percolation.QuenchedHeatKernel`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Percolation/QuenchedHeatKernel.lean). Sources: [Barlow 2004](https://doi.org/10.1214/009117904000000748)

## Random Matrix

- **Littelmann--Sommers--Zirnbauer orthosymplectic invariant factorization** — `littelmann_sommers_zirnbauer_wishart_invariant` in [`PaperLib.Probability.RandomMatrix.SupermatrixInvariant`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/SupermatrixInvariant.lean). Sources: [Littelmann, Sommers & Zirnbauer 2008](https://doi.org/10.1007/s00220-008-0535-0); [Sergeev 2001](https://doi.org/10.1307/mmj/1008719038)
- **Cauchy--Stokes nilpotent contour-shift invariance on $\mathrm{CU}^{(4/\beta)}(d)$** — `littelmann_sommers_zirnbauer_circular_nilpotent_shift` in [`PaperLib.Probability.RandomMatrix.SupermatrixInvariant`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrix/SupermatrixInvariant.lean). Sources: [Littelmann, Sommers & Zirnbauer 2008](https://doi.org/10.1007/s00220-008-0535-0); [Bunder, Efetov, Kravtsov et al. 2007](https://doi.org/10.1007/s10955-007-9405-y)

## Random Walk

- **Signed Killed Harmonic Potential for Positive-Matrix Random Walks** — `pham_signedPosMatrixHarmonicPotential` in [`PaperLib.Probability.RandomWalk.PositiveMatrixWalk.ConditionedLimit`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomWalk/PositiveMatrixWalk/ConditionedLimit.lean). Sources: [Cam Pham 2018](https://doi.org/10.30757/alea.v15-04); [Grama, Le Page & Peigné 2017](https://doi.org/10.1007/s00440-016-0719-z)
- **Signed Conditioned Limit Theorem and Uniform Persistence Bound** — `pham_signedPosMatrixWalk_conditionedLimit` in [`PaperLib.Probability.RandomWalk.PositiveMatrixWalk.ConditionedLimit`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomWalk/PositiveMatrixWalk/ConditionedLimit.lean). Sources: [Cam Pham 2018](https://doi.org/10.30757/alea.v15-04); [Grama, Le Page & Peigné 2017](https://doi.org/10.1007/s00440-016-0719-z)

## Reversible Diffusion

- **Ikeda–Watanabe Maximal Local Diffusion & Fukushima–Oshima–Takeda Reflected Lyons–Zheng Realization** — `ikeda_watanabe_divForm_diffusion_realization` in [`PaperLib.Probability.ReversibleDiffusion.Realization`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Realization.lean). Sources: [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x); [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091)
- **Kent–Ichihara–Kunita–Friedman Minimal Reversible Pre-Explosion Transition Density** — `kent_divForm_transition_density` in [`PaperLib.Probability.ReversibleDiffusion.Realization`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Realization.lean). Sources: [Kent 1978](https://doi.org/10.1017/s0001867800031396); [Ichihara & Kunita 1974](https://doi.org/10.1007/bf00533476)

## SPDE

- **Da Prato–Zabczyk & Ondreját Strong Well-Posedness and Wiener-Space Functional Theorem for Globally Lipschitz Semilinear SPDEs** — `daPratoZabczyk_lipschitz_strong_wellPosedness` in [`PaperLib.Probability.SPDE.LipschitzMildPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SPDE/LipschitzMildPillar.lean). Sources: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513); [Da Prato, Debussche & Temam 1994](https://doi.org/10.1007/bf01194987)

## Spin Glass Conformal KPZ

- **Rohde–Schramm Curve Generation & Topological Phases, Beffara Hausdorff Dimension, and Lawler–Schramm–Werner Locality for Chordal $\mathrm{SLE}_\kappa$** — `rohde_schramm_beffara` in [`PaperLib.Probability.SpinGlassConformalKPZ.SchrammLoewnerSmirnov`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SpinGlassConformalKPZ/SchrammLoewnerSmirnov.lean). Sources: [Rohde & Schramm 2005](https://doi.org/10.4007/annals.2005.161.883); [Lawler, Schramm & Werner 2003](https://doi.org/10.1090/s0894-0347-03-00430-2); [Schramm 2000](https://doi.org/10.1007/bf02803524)
- **Smirnov's Conformal Invariance and $\mathrm{SLE}_6$ Scaling Limit of Critical Triangular Site Percolation** — `smirnov_percolation_sle6` in [`PaperLib.Probability.SpinGlassConformalKPZ.SchrammLoewnerSmirnov`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SpinGlassConformalKPZ/SchrammLoewnerSmirnov.lean). Sources: [Smirnov 2001](https://doi.org/10.1016/s0764-4442(01)01991-7); [Camia & Newman 2006](https://doi.org/10.1007/s00220-006-0086-1); [Camia & Newman 2007](https://doi.org/10.1007/s00440-006-0049-7)
- **Smirnov–Chelkak–Duminil-Copin–Hongler–Kemppainen–Smirnov $\mathrm{SLE}_3$ Scaling Limit of Critical Planar Dobrushin Ising Interfaces** — `smirnov_ising_sle3` in [`PaperLib.Probability.SpinGlassConformalKPZ.SchrammLoewnerSmirnov`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SpinGlassConformalKPZ/SchrammLoewnerSmirnov.lean). Sources: [Smirnov 2010](https://doi.org/10.4007/annals.2010.172.1435); [Chelkak & Smirnov 2012](https://doi.org/10.1007/s00222-011-0371-2)

## Statistical Mechanics

- **Aggarwal–Borodin–Wheeler (2022) KPZ fluctuation tightness for deformed $t$-PNG** — `aggarwal_borodin_wheeler_tpng_fluctuation_tightness` in [`PaperLib.Probability.StatisticalMechanics.DeformedPolynuclearGrowth.Fluctuations`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/DeformedPolynuclearGrowth/Fluctuations.lean). Sources: [Aggarwal, Borodin & Wheeler 2022](https://doi.org/10.1093/imrn/rnac029)
- **Periodic Graph Ising Phase Transition and Subcritical Finitary Coding** — `subcritical_periodic_ising_finitary_coding` in [`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.PeriodicIsing`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/PeriodicIsing.lean). Sources: [Peierls 1936](https://doi.org/10.1017/s0305004100019174); [Martinelli & Olivieri 1994](https://doi.org/10.1007/bf02101929); [van den Berg & Steif 1999](https://doi.org/10.1214/aop/1022677456); [Ding, Song & Sun 2023](https://doi.org/10.1007/s00440-022-01132-1)
- **Higuchi Critical Field Positivity and Higuchi–Zhang Planar Sign-Change Geodesics** — `higuchi_zhang_planar_sign_change_geodesic` in [`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/Pillars.lean). Sources: [Higuchi 1993](https://doi.org/10.1007/bf01199310); [Higuchi & Zhang 2000](https://doi.org/10.1214/aop/1019160122)

## Stochastic Airy

- **Feynman–Kac Formula for the Stochastic Airy Semigroup Trace** — `feynmanKac_saoSemigroupTrace` in [`PaperLib.Probability.StochasticAiry.FeynmanKacTrace`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/FeynmanKacTrace.lean). Sources: [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229); [Gaudreau Lamarre & Shkolnikov 2019](https://doi.org/10.1214/18-aihp923); [Gaudreau Lamarre 2021](https://doi.org/10.1214/21-ejp654)

## Stochastic Calculus

- **Kunita–Pardoux–Benth Well-Posedness and Stochastic Feynman–Kac Theorem for Linear Parabolic Zakai SPDEs** — `kunita_pardoux_benth_zakai_wellposed` in [`PaperLib.Probability.StochasticCalculus.Filtering.ZakaiFeynmanKac`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticCalculus/Filtering/ZakaiFeynmanKac.lean). Sources: [Pardoux 1980](https://doi.org/10.1080/17442507908833142); [Zakai 1969](https://doi.org/10.1007/bf00536382); [Crisan, Gaines & Lyons 1998](https://doi.org/10.1137/s0036139996307371)

## Wasserstein CLT

- **Bonis's Isotropic Multivariate Quadratic Wasserstein Central Limit Theorem** — `bonis_isotropic_wasserstein_clt` in [`PaperLib.Probability.WassersteinCLT.IsotropicBonis`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WassersteinCLT/IsotropicBonis.lean). Sources: [Bonis 2020](https://doi.org/10.1007/s00440-020-00989-4); [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0)
