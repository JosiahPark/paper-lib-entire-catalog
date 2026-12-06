# Megatheorems in PaperLib/Dynamics

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **26** in `PaperLib/Dynamics`, with **153** tagged corollaries across 33 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Attractor

- **Hyperbolic Density and Period-Doubling Cascade Structure of the Logistic Family** — `graczykSwiatek_lyubich_logisticCascade_structure` in [`PaperLib.Dynamics.Attractor.LogisticCascade`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/LogisticCascade.lean). Sources: [Graczyk & Świątek 1997](https://doi.org/10.2307/2951831); [Lyubich 1997](https://doi.org/10.1007/bf02392694); [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1)

## Billiard

- **Uniform Moser differentiable twist theorem** — `moser_differentiable_twist_theorem_uniform` in [`PaperLib.Dynamics.Billiard.LazutkinMoserKAM`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Billiard/LazutkinMoserKAM.lean). Sources: [Moser 2001](https://doi.org/10.1515/9781400882694); [Rüssmann 1983](https://doi.org/10.1007/bfb0061441)

## Circle

- **Ten Martini Theorem and Exact Almost Mathieu Spectrum Measure** — `avilaJitomirskaya_tenMartini_and_measure` in [`PaperLib.Dynamics.Circle.AvilaAlmostMathieu`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Circle/AvilaAlmostMathieu.lean). Sources: [Avila & Jitomirskaya 2009](https://doi.org/10.4007/annals.2009.170.303); [Puig 2004](https://doi.org/10.1007/s00220-003-0977-3); [Last 1994](https://doi.org/10.1007/bf02101708); [Jitomirskaya & Krasovsky 2002](https://doi.org/10.4310/mrl.2002.v9.n4.a1); [Avila & Krikorian 2006](https://doi.org/10.4007/annals.2006.164.911)

## Ergodic

- **Weiss's Abelian Jewett–Krieger Theorem** — `weiss_abelian_jewett_krieger` in [`PaperLib.Dynamics.Ergodic.AbelianJewettKrieger`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/AbelianJewettKrieger.lean). Sources: [Weiss 1985](https://doi.org/10.1090/s0273-0979-1985-15399-6); [Rosenthal 1988](https://doi.org/10.1007/bf02767370)
- **Frantzikinakis–Kuca joint ergodicity Kronecker characteristic-factor theorem** — `frantzikinakisKuca_joint_ergodic_kronecker` in [`PaperLib.Dynamics.Ergodic.JointErgodicity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/JointErgodicity.lean). Sources: [Frantzikinakis & Kuca 2025](https://doi.org/10.1007/s00222-024-01313-w); [Frantzikinakis, Host & Kra 2007](https://doi.org/10.1515/crelle.2007.076)
- **Ornstein–Weiss exact relative copying theorem** — `ornstein_weiss_bernoulli_extension` in [`PaperLib.Dynamics.Ergodic.OrnsteinWeiss.Isomorphism`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/OrnsteinWeiss/Isomorphism.lean). Sources: [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325); [Ornstein 1970](https://doi.org/10.1016/0001-8708(70)90029-0); [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8)
- **Kra–Moreira–Richter–Robertson Progressive Cube Measure Theorem** — `kmrr_exists_folner_progressive_system` in [`PaperLib.Dynamics.Ergodic.ProgressiveCubeMeasure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/ProgressiveCubeMeasure.lean). Sources: [Kra, Moreira, Richter & Robertson 2025](https://doi.org/10.1007/s00222-025-01371-8)
- **Sera–Yano Multiray Joint Arcsine–Darling–Kac Theorem** — `sera_yano_multiray_joint_limit` in [`PaperLib.Dynamics.Ergodic.SeraYanoMultiray`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/SeraYanoMultiray.lean). Sources: [Sera & Yano 2019](https://doi.org/10.1090/tran/7722); [Barlow, Pitman & Yor 1989](https://doi.org/10.1007/bfb0083980)
- **Pesin's entropy formula for `C^{1+ε}` conservative regular endomorphisms on compact boundaryless Riemannian surfaces** — `qianZhu_pesinEntropyFormula` in [`PaperLib.Dynamics.Ergodic.SmoothPesin.EndomorphismPillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/SmoothPesin/EndomorphismPillars.lean). Sources: [Liu 1998](https://doi.org/10.1017/s0027763000025113); [Qian & Zhu 2002](https://doi.org/10.1090/s0002-9947-01-02792-1)
- **Pesin–Ledrappier–Qian–Zhu spectral decomposition and lamination theorem for `C^{1+ε}` non-uniformly hyperbolic surface endomorphisms preserving an absolutely continuous measure** — `pesin_ledrappier_qianZhu_endomorphism_spectralDecomposition` in [`PaperLib.Dynamics.Ergodic.SmoothPesin.EndomorphismPillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Ergodic/SmoothPesin/EndomorphismPillars.lean). Sources: [Pesin 1977](https://doi.org/10.1070/rm1977v032n04abeh001639); [Ledrappier 1984](https://doi.org/10.1007/bf02698772); [Ledrappier & Young 1985](https://doi.org/10.2307/1971328); [Qian & Zhu 2002](https://doi.org/10.1090/s0002-9947-01-02792-1); [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026)

## Flow

- **Sanchez–Feng–Wang–Wu Rank-Two Poincaré–Bendixson Theorem** — `sanchez_fww_exists_closedOrbit_of_rank_two` in [`PaperLib.Dynamics.Flow.HighRankCone.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Flow/HighRankCone/Pillars.lean). Sources: [Sanchez 2008](https://doi.org/10.1016/j.jde.2008.10.015); [Feng, Wang & Wu 2017](https://doi.org/10.1137/16m1064295)
- **Carr--Muncaster--Vanderbauwhede Parabolic Slow-Manifold Reduction** — `carrMuncaster_parabolic_slow_manifold_reduction` in [`PaperLib.Dynamics.Flow.ParabolicReduction`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Flow/ParabolicReduction.lean). Sources: [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90078-5); [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4); [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5); [Bates, Lu & Zeng 1998](https://doi.org/10.1090/memo/0645)
- **Sandstede's Spectral Asymptotics Theorem for $N$-Fronts** — `sandstede_nFront_spectral_asymptotics` in [`PaperLib.Dynamics.Flow.TwistedHeteroclinic.MultiPulse`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Flow/TwistedHeteroclinic/MultiPulse.lean). Sources: [Sandstede 1998](https://doi.org/10.1137/s0036141096297388); [Sandstede 1998](https://doi.org/10.1090/s0002-9947-98-01673-0)

## Homogeneous

- **Benoist–Quint Lie-Group Stationary-Measure and Orbit-Closure Stiffness** — `benoistQuint_lieGroup_stiffness` in [`PaperLib.Dynamics.Homogeneous.BenoistQuintRigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/BenoistQuintRigidity.lean). Sources: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8); [Benoist & Quint 2013](https://doi.org/10.4007/annals.2013.178.3.5)
- **Ratner's Measure Classification Theorem** — `ratner_measureClassification` in [`PaperLib.Dynamics.Homogeneous.RatnerRigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/RatnerRigidity.lean). Sources: [Ratner 1991](https://doi.org/10.2307/2944357)
- **Shah's Multi-Parameter Unipotent Product Equidistribution Theorem** — `shah_unipotentProductEquidistribution` in [`PaperLib.Dynamics.Homogeneous.RatnerRigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/RatnerRigidity.lean). Sources: [Shah 1994](https://doi.org/10.1215/s0012-7094-94-07521-2)
- **Brown--Fisher--Hurtado Zimmer Finiteness Theorem** — `brownFisherHurtado_zimmer_finiteness` in [`PaperLib.Dynamics.Homogeneous.ZimmerRigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/ZimmerRigidity.lean). Sources: [Brown, Fisher & Hurtado 2022](https://doi.org/10.4007/annals.2022.196.3.1); [Brown, Fisher & Hurtado 2020](https://doi.org/10.1007/s00222-020-00962-x)

## Hyperbolic

- **Aspherical Toral Rigidity Theorem** — `nonempty_homeomorph_euclideanTorus_of_aspherical` in [`PaperLib.Dynamics.Hyperbolic.TopologicalAnosovRigidity.Rigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Hyperbolic/TopologicalAnosovRigidity/Rigidity.lean). Sources: [Wall 1999](https://doi.org/10.1090/surv/069); [Hsiang & Wall 1969](https://doi.org/10.1112/blms/1.3.341); [Freedman & Quinn 1990](https://doi.org/10.1515/9781400861064); [Hempel 2004](https://doi.org/10.1090/chel/349); [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587)

## Interval Map

- **Navas's Theorem A on $C^{1+\alpha}$ interval diffeomorphisms of subexponential growth** — `navas_isVirtuallyNilpotent_of_subexponentialGrowth_c1Alpha` in [`PaperLib.Dynamics.IntervalMap.DiffeoGroup.SubexponentialGrowth`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IntervalMap/DiffeoGroup/SubexponentialGrowth.lean). Sources: [Navas 2008](https://doi.org/10.1007/s00039-008-0667-6)

## Iterated Function System

- **Shmerkin's exact $L^q$-dimension formula for 1D self-similar measures** — `shmerkin_selfSimilar_lqDim` in [`PaperLib.Dynamics.IteratedFunctionSystem.SelfSimilarPillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/SelfSimilarPillars.lean). Sources: [Shmerkin 2019](https://doi.org/10.4007/annals.2019.189.2.1); [Bárány, Simon & Solomyak 2023](https://doi.org/10.1090/surv/276)

## Nonautonomous

- **Equivariant Banach-Space Spectral-Band Smooth and Hölder Linearization** — `banach_spectral_band_linearization` in [`PaperLib.Dynamics.Nonautonomous.SpectralBandLinearization`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonautonomous/SpectralBandLinearization.lean). Sources: [Dragičević, Zhang & Zhang 2018](https://doi.org/10.1007/s00209-018-2134-x); [Rodrigues & Solà-Morales 2004](https://doi.org/10.1007/s10884-004-6116-9); [Zhang & Zhang 2014](https://doi.org/10.1016/j.jde.2014.08.014); [Pugh 1969](https://doi.org/10.2307/2373513)

## Periodic Pts

- **Epstein's periodic flow theorem on compact three-manifolds** — `epstein_periodic_flow_three` in [`PaperLib.Dynamics.PeriodicPts.EpsteinPeriodicFlow`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/EpsteinPeriodicFlow.lean). Sources: [Epstein 1972](https://doi.org/10.2307/1970854)

## Polynomial

- **Medvedev–Scanlon–Pakovich Invariant Hypersurface Parametrization Theorem** — `medvedevScanlon_invariantHypersurface_param` in [`PaperLib.Dynamics.Polynomial.MedvedevScanlon`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/MedvedevScanlon.lean). Sources: [Medvedev & Scanlon 2014](https://doi.org/10.4007/annals.2014.179.1.2)
- **Douady–Hubbard Straightening Theorem for Mandelbrot-Like Families** — `douadyHubbard_straightening_mandelbrotLike` in [`PaperLib.Dynamics.Polynomial.PolynomialLike.Straightening`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/PolynomialLike/Straightening.lean). Sources: [Douady & Hubbard 1985](https://doi.org/10.24033/asens.1491)

## Teichmuller

- **Eskin–Mirzakhani–Mohammadi Uniform Parabolic Equidistribution Theorem** — `eskinMirzakhaniMohammadi_uniformParabolicEquidistribution` in [`PaperLib.Dynamics.Teichmuller.ParabolicEquidistribution`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Teichmuller/ParabolicEquidistribution.lean). Sources: [Eskin, Mirzakhani & Mohammadi 2015](https://doi.org/10.4007/annals.2015.182.2.7)

## Topological

- **Veech–Ellis Structure Theorem for Metrizable Point-Distal Flows** — `exists_isStrictlyAI_almostOneToOneFactor` in [`PaperLib.Dynamics.Topological.Minimal.VeechStructure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Minimal/VeechStructure.lean). Sources: [Veech 1970](https://doi.org/10.2307/2373504); [Ellis 1973](https://doi.org/10.1090/s0002-9947-1973-0350712-1)
