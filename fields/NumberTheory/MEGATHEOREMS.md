# Megatheorems in PaperLib/NumberTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **75** in `PaperLib/NumberTheory`, with **715** tagged corollaries across 111 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Adelic Curve

- **Adelic Dyson approximation theorem** — `integral_le_of_hasHGap_of_isColumnBounding` in [`PaperLib.NumberTheory.AdelicCurve.DysonApproximation`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicCurve/DysonApproximation.lean). Sources: [Dolce 2025](https://doi.org/10.5802/jtnb.1316); [Dyson 1947](https://doi.org/10.1007/bf02404697); [Bombieri 1982](https://doi.org/10.1007/bf02392731); [Roth 1955](https://doi.org/10.1112/s0025579300000644)

## Almost Prime

- **For any admissible triple of linear forms $L_i(n) = a_i n + b_i$ ($i \in \mathrm{Fin}\,3$) with positive slopes $a_i > 0$, nonnegative integer intercepts $b_i \** — `exists_infinite_pair_e2Set_of_admissible_triple` in [`PaperLib.NumberTheory.AlmostPrime.LinearTuple`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlmostPrime/LinearTuple.lean). Sources: [Goldston, Graham, Pintz & Yıldırım 2008](https://doi.org/10.1112/plms/pdn046); [Goldston, Graham, Pintz & Yıldırım 2009](https://doi.org/10.1090/s0002-9947-09-04788-6)

## Arithmetic Function

- **Robin's conditional divisor-sum inequality** — `robin_divisor_sum_inequality` in [`PaperLib.NumberTheory.ArithmeticFunction.ColossallyAbundant.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ColossallyAbundant/Pillars.lean). Sources: [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883); [Choie, Lichiardopol, Moree & Solé 2008](https://doi.org/10.5802/jtnb.591)
- **Klurman–Mangerel–Teräväinen Classification of Length-$3$ Functions (Hudson's Conjecture)** — `eq_hudson_family_of_length_three` in [`PaperLib.NumberTheory.ArithmeticFunction.ConsecutiveSignRuns`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ConsecutiveSignRuns.lean). Sources: [Klurman, Mangerel & Teräväinen 2026](https://doi.org/10.1112/plms.70205); [Hudson 1974](https://doi.org/10.1515/crll.1974.271.218)
- **Erdős–Loxton $\Omega$-theorem for distinct divisor-chain sums** — `not_exists_pos_distinctDivisorChainSum_sub_isBigO` in [`PaperLib.NumberTheory.ArithmeticFunction.DivisorPartition.ErdosLoxton`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/DivisorPartition/ErdosLoxton.lean). Sources: [Erdős & Loxton 1979](https://doi.org/10.1017/s144678870001243x)
- **Pintz's Effective Mertens Criterion** — `pintz_effective_mertens` in [`PaperLib.NumberTheory.ArithmeticFunction.Mertens.EffectiveDisproof`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/Mertens/EffectiveDisproof.lean). Sources: [Pintz 1987](https://zbmath.org/0623.10031)
- **Saouter–te Riele's Refined Effective Mertens Criterion** — `saouter_teRiele_effective_mertens` in [`PaperLib.NumberTheory.ArithmeticFunction.Mertens.EffectiveDisproof`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/Mertens/EffectiveDisproof.lean). Sources: [Saouter & te Riele 2014](https://doi.org/10.1090/s0025-5718-2013-02716-0)
- **Hurst's Asymptotic Oscillation Bounds for the Mertens Quotient** — `hurst_mertensQuotient_oscillation_bounds` in [`PaperLib.NumberTheory.ArithmeticFunction.Mertens.EffectiveDisproof`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/Mertens/EffectiveDisproof.lean). Sources: [Hurst 2018](https://doi.org/10.1090/mcom/3275)

## Artin Primitive Root

- **Murty--Srinivasan Criterion** — `murtySrinivasan_isArtinPrimitiveRoot` in [`PaperLib.NumberTheory.ArtinPrimitiveRoot.MurtySrinivasan`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArtinPrimitiveRoot/MurtySrinivasan.lean). Sources: [Ram Murty & Srinivasan 1987](https://doi.org/10.4153/cmb-1987-012-5); [Moree 2012](https://doi.org/10.1515/integers-2012-0043)

## Automorphic

- **Takeuchi--Borel quaternion-algebra characterization of arithmetic Fuchsian groups** — `exists_quaternionOrder_commensurable_of_isArithmetic` in [`PaperLib.NumberTheory.Automorphic.ArithmeticHyperbolic.FuchsianCommensurator`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/ArithmeticHyperbolic/FuchsianCommensurator.lean). Sources: [Takeuchi 1975](https://doi.org/10.2969/jmsj/02740600); [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9)

## Bounded Prime Gaps

- **Polymath8b `k = 3` Conditional Prime Clusters Theorem** — `polymath8b_prime_clusters_three` in [`PaperLib.NumberTheory.BoundedPrimeGaps.Polymath8b`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/Polymath8b.lean). Sources: [Polymath 2014](https://doi.org/10.1186/s40687-014-0012-7)

## Carmichael Number

- **Alford--Granville--Pomerance Exceptional-Modulus Prime Theorem** — `alfordGranvillePomerance_primesMod` in [`PaperLib.NumberTheory.CarmichaelNumber.ExceptionalModuliPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/ExceptionalModuliPillar.lean). Sources: [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576)

## Chebotarev

- **Lemke Oliver-Thorner-Zaman prime-counting lower bound in degree-`d` families** — `lemkeOliverThornerZaman_primeCount` in [`PaperLib.NumberTheory.Chebotarev.ApproximateArtin`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Chebotarev/ApproximateArtin.lean). Sources: [Lemke Oliver, Thorner & Zaman 2023](https://doi.org/10.1007/s00222-023-01232-2)

## Diophantine

- **Bennett--Okazaki uniform cubic Thue theorem** — `bennettOkazaki_cubicThue_bound` in [`PaperLib.NumberTheory.Diophantine.BinaryForm.ThueBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/BinaryForm/ThueBounds.lean). Sources: [Bennett 2000](https://doi.org/10.1090/s0002-9947-00-02658-1); [Bombieri & Schmidt 1987](https://doi.org/10.1007/bf01405092); [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x)
- **Bennett--Okazaki large-discriminant cubic Thue theorem** — `bennettOkazaki_cubicThue_largeDisc_bound` in [`PaperLib.NumberTheory.Diophantine.BinaryForm.ThueBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/BinaryForm/ThueBounds.lean). Sources: [Bennett 2000](https://doi.org/10.1090/s0002-9947-00-02658-1); [Bombieri & Schmidt 1987](https://doi.org/10.1007/bf01405092); [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x)
- **Akhtari unified quartic Thue theorem** — `akhtari_quarticThue_realRoots_bound` in [`PaperLib.NumberTheory.Diophantine.BinaryForm.ThueBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/BinaryForm/ThueBounds.lean). Sources: [Bombieri & Schmidt 1987](https://doi.org/10.1007/bf01405092); [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x); [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749)
- **Generalized Fermat Equation of Signature $(2, 4, n)$** — `sq_add_pow_four_ne_pow` in [`PaperLib.NumberTheory.Diophantine.GeneralizedFermat`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/GeneralizedFermat.lean). Sources: [Bennett, Ellenberg & Ng 2010](https://doi.org/10.1142/s1793042110002971)
- **Konyagin–Shparlinski–Vyugin theorem on shifted modular Markoff graphs** — `konyaginShparlinskiVyugin_markoff_mod_prime` in [`PaperLib.NumberTheory.Diophantine.Markoff.StrongApproximation`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/Markoff/StrongApproximation.lean). Sources: [Konyagin, Shparlinski & Vyugin 2022](https://doi.org/10.1007/978-3-031-05331-3_12); [Konyagin, Makarychev, Shparlinski & Vyugin 2020](https://doi.org/10.1093/qmathj/haz055)
- **Bennett–Siksek prime-power gap theorem** — `bennett_siksek_prime_power_gap` in [`PaperLib.NumberTheory.Diophantine.PrimePowerGap`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/PrimePowerGap.lean). Sources: [Bennett & Siksek 2023](https://doi.org/10.2140/ant.2023.17.1789)
- **Poonen–Pop / Scanlon Finitely Generated Field Interpretability Theorem** — `scanlon_fg_field_int` in [`PaperLib.NumberTheory.Diophantine.Scanlon`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Diophantine/Scanlon.lean). Sources: [Pop 2002](https://doi.org/10.1007/s00222-002-0238-7); [Poonen 2007](https://doi.org/10.1215/s0012-7094-07-13811-0); [Scanlon 2008](https://doi.org/10.1090/s0894-0347-08-00598-5); [Dittmann & Pop 2023](https://doi.org/10.4007/annals.2023.198.3.4)

## Diophantine Approximation

- **Bugeaud–Győry explicit bound for Thue equations** — `bugeaudGyory_thue_bound` in [`PaperLib.NumberTheory.DiophantineApproximation.BugeaudGyory`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/BugeaudGyory.lean). Sources: [Bugeaud & Győry 1996](https://doi.org/10.4064/aa-74-3-273-292); [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749)
- **Das–Fishman–Simmons–Urbański variational-principle dimension theorem** — `dfsu_dimH_singular_and_verySingular` in [`PaperLib.NumberTheory.DiophantineApproximation.Inhomogeneous.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Inhomogeneous/Pillars.lean). Sources: [Das, Fishman, Simmons & Urbański 2024](https://doi.org/10.1016/j.aim.2023.109435); [Das, Fishman, Simmons & Urbański 2017](https://doi.org/10.1016/j.crma.2017.07.007)
- **Kim–Liao Hausdorff dimension theorem for uniform inhomogeneous irrational rotations** — `kim_liao_dimH_uniformInhomApproxSet` in [`PaperLib.NumberTheory.DiophantineApproximation.Inhomogeneous.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Inhomogeneous/Pillars.lean). Sources: [Kim & Liao 2019](https://doi.org/10.1093/imrn/rny015)
- **Matveev's Reduced-Degree Theorem for Homogeneous Linear Forms in Principal Logarithms** — `matveev_reducedDegree_linearForm_log` in [`PaperLib.NumberTheory.DiophantineApproximation.Matveev`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Matveev.lean). Sources: [Matveev 2000](https://doi.org/10.1070/im2000v064n06abeh000314); [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5)
- **Matveev's Theorem 2.1 for linear forms in three logarithms** — `matveev_three_logs` in [`PaperLib.NumberTheory.DiophantineApproximation.MatveevThreeLogs`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/MatveevThreeLogs.lean). Sources: [Matveev 2000](https://doi.org/10.1070/im2000v064n06abeh000314); [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5)
- **Kunrui Yu's Sharp $p$-Adic Valuation Bound** — `yu_padicLogarithms_sharp_bound` in [`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSharp`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSharp.lean). Sources: [Yu 2007](https://doi.org/10.1515/forum.2007.009); [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378); [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19)
- **Zaharescu's Quadratic Diophantine Approximation Theorem** — `zaharescu_quad_distInt_bound` in [`PaperLib.NumberTheory.DiophantineApproximation.Zaharescu`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Zaharescu.lean). Sources: [Zaharescu 1995](https://doi.org/10.1007/bf01884304); [Heilbronn 1948](https://doi.org/10.1093/qmath/os-19.1.249); [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929)
- **Moshchevitin–Murphy–Shkredov Korobov Bound** — `moshchevitin_murphy_shkredov_korobov_bound` in [`PaperLib.NumberTheory.DiophantineApproximation.Zaremba.KorobovBound`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Zaremba/KorobovBound.lean). Sources: [Moshchevitin, Murphy & Shkredov 2026](https://doi.org/10.1093/imrn/rnag048); [Moshchevitin, Murphy & Shkredov 2020](https://doi.org/10.1007/s11856-020-2039-3)

## Elliptic Curve

- **Characteristic-Zero Mordell–Lang Theorem** — `mordellLang_charZero` in [`PaperLib.NumberTheory.EllipticCurve.FaltingsMordell.MordellLang`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EllipticCurve/FaltingsMordell/MordellLang.lean). Sources: [Faltings 1991](https://doi.org/10.2307/2944319); [Faltings 1994](https://doi.org/10.1016/b978-0-12-197270-7.50012-7); [Raynaud 1983](https://doi.org/10.1007/bf01393342); [McQuillan 1995](https://doi.org/10.1007/bf01241125); [Vojta 1996](https://doi.org/10.1007/s002220050092)

## Epstein Zeta

- **Gaussian Universal Optimality of Super-Extremal Even Unimodular Lattices** — `even_unimodular_superextremal_gaussian_universally_optimal` in [`PaperLib.NumberTheory.EpsteinZeta.UniversalOptimality`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/UniversalOptimality.lean). Sources: [Cohn, Kumar, Miller et al. 2022](https://doi.org/10.4007/annals.2022.196.3.3); [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7); [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4)

## Explicit Prime Abundancy

- **Nielsen's odd perfect prime-factor theorem** — `nielsenOddPerfectPrimeFactorBound` in [`PaperLib.NumberTheory.ExplicitPrimeAbundancy.NielsenOddPerfect`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeAbundancy/NielsenOddPerfect.lean). Sources: [Nielsen 2015](https://doi.org/10.1090/s0025-5718-2015-02941-x)

## Exponential Equation

- **Mihăilescu's theorem (2004)** — `mihailescu_catalan` in [`PaperLib.NumberTheory.ExponentialEquation.Catalan`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/Catalan.lean). Sources: [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048); [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5)

## Exponential Sum

- **Bourgain's exponent pair** — `isGKExponentPair_bourgain` in [`PaperLib.NumberTheory.ExponentialSum.BourgainExponentPair`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/BourgainExponentPair.lean). Sources: [Bourgain 2016](https://doi.org/10.1090/jams/860)

## Fibonacci Perfect Power

- **Luca–Patel (2018) and Kebli–Kihel–Larone–Luca (2021) Fibonacci–Lucas product perfect-power bound** — `fib_mul_lucasNum_eq_pow_bounds` in [`PaperLib.NumberTheory.FibonacciPerfectPower.BugeaudMignotteSiksek`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPerfectPower/BugeaudMignotteSiksek.lean). Sources: [Bugeaud, Mignotte & Siksek 2006](https://doi.org/10.4007/annals.2006.163.969); [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080); [Shorey & Stewart 1983](https://doi.org/10.7146/math.scand.a-11990)

## Galois Deformation

- **Eichler–Shimura–Deligne–Ribet theorem on modular $\ell$-adic Galois representations** — `Newform.exists_galoisRep_adicCompletion` in [`PaperLib.NumberTheory.GaloisDeformation.ModularGaloisRep`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisDeformation/ModularGaloisRep.lean). Sources: [Deligne 1971](https://doi.org/10.1007/bfb0058810); [Ribet 1977](https://doi.org/10.1007/bfb0063943); [Carayol 1986](https://doi.org/10.24033/asens.1512)
- **Coleman–Edixhoven theorem in weight two** — `Newform.coleman_edixhoven_weight_two` in [`PaperLib.NumberTheory.GaloisDeformation.ModularGaloisRep`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisDeformation/ModularGaloisRep.lean). Sources: [Coleman & Edixhoven 1998](https://doi.org/10.1007/s002080050140)
- **Strong Serre modularity / Ribet level-lowering theorem** — `serre_modularity_at_conductor` in [`PaperLib.NumberTheory.GaloisDeformation.SerreInvariants`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisDeformation/SerreInvariants.lean). Sources: [Ribet 1990](https://doi.org/10.1007/bf01231195); [Edixhoven 1992](https://doi.org/10.1007/bf01232041); [Khare & Wintenberger 2009](https://doi.org/10.1007/s00222-009-0205-7); [Kisin 2009](https://doi.org/10.1090/s0894-0347-09-00628-6); [Khare & Wintenberger 2009](https://doi.org/10.1007/s00222-009-0206-6)

## L Series

- **Meurman's Uniform Sixth-Moment Theorem on $\mathrm{Re}(s) = 7/12$** — `exists_integral_norm_LFunction_seven_twelfths_pow_six_le` in [`PaperLib.NumberTheory.LSeries.DirichletSixthMoment`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/DirichletSixthMoment.lean). Sources: [Meurman 1986](https://doi.org/10.4064/aa-47-4-351-370)
- **Bui–Pratt–Zaharescu mollified second moment** — `buiPrattZaharescu_mollified_second_moment` in [`PaperLib.NumberTheory.LSeries.ExceptionalMollifier`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ExceptionalMollifier.lean). Sources: [Bui, Pratt & Zaharescu 2021](https://doi.org/10.1007/s00208-020-02136-9)
- **The Generalized Riemann Hypothesis for Dirichlet $L$-Functions** — `re_eq_half_of_LFunction_eq_zero` in [`PaperLib.NumberTheory.LSeries.GeneralizedRiemannHypothesis`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/GeneralizedRiemannHypothesis.lean). Sources: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3); [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314)
- **The Riemann Hypothesis** — `re_eq_half_of_eq_zero` in [`PaperLib.NumberTheory.LSeries.RiemannHypothesis`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/RiemannHypothesis.lean). Sources: [Riemann 2013](https://doi.org/10.1017/cbo9781139568050.008)
- **Bourgain's decoupling subconvexity bound** — `bourgain_criticalLine_subconvexity` in [`PaperLib.NumberTheory.LSeries.ZetaStripBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaStripBounds.lean). Sources: [Bourgain 2016](https://doi.org/10.1090/jams/860)

## Legendre Symbol

- **Birch / Katz / Ono–Saad–Saikia power-moment theorem for Legendre elliptic Frobenius traces** — `legendreTrace_moment_isLittleO` in [`PaperLib.NumberTheory.LegendreSymbol.LegendreMoments`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/LegendreMoments.lean). Sources: [Birch 1968](https://doi.org/10.1112/jlms/s1-43.1.57); [Ono, Saad & Saikia 2023](https://doi.org/10.4310/pamq.2023.v19.n1.a14); [Katz 1990](https://doi.org/10.1515/9781400882434)

## Lehmer Sequence

- **Unified Bilu–Hanrot–Voutier and Abouzaid Primitive Divisor Theorem** — `biluHanrotVoutier_ge_five` in [`PaperLib.NumberTheory.LehmerSequence.BiluHanrotVoutier`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/BiluHanrotVoutier.lean). Sources: [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080); [Abouzaid 2008](https://doi.org/10.5802/jtnb.545); [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6)

## Local Field

- **Existence, exact valuation, and local reciprocity of Lubin--Tate periods for arbitrary-height unramified Honda formal modules** — `exists_hondaUnramifiedPeriod` in [`PaperLib.NumberTheory.LocalField.HondaPeriodPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/HondaPeriodPillar.lean). Sources: [Teitelbaum & Schneider 2001](https://doi.org/10.4171/dm/110); [Lubin & Tate 1965](https://doi.org/10.2307/1970622); [Honda 1970](https://doi.org/10.2969/jmsj/02220213)

## Modular Forms

- **Kubert–Lang Converse Theorem (D. S. Kubert & S. Lang, *Modular Units*, Grundlehren der mathematischen Wissenschaften 244, Springer-Verlag, New York–Berlin, 1981, Ch. 4, Thm. 1.3, p. 83)** — `kubertLang_modularUnit_representation` in [`PaperLib.NumberTheory.ModularForms.KubertLangConverse`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularForms/KubertLangConverse.lean). Sources: [Kubert & Lang 1981](https://doi.org/10.1007/978-1-4757-1741-9); [Kubert & Lang 1975](https://doi.org/10.1007/bf01370818)
- **Newton–Thorne symmetric-power functoriality and automorphic `L`-function theorem** — `newform_symmPower_automorphy` in [`PaperLib.NumberTheory.ModularForms.SymmetricPowerAutomorphy`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularForms/SymmetricPowerAutomorphy.lean). Sources: [Newton & Thorne 2021](https://doi.org/10.1007/s10240-021-00127-3); [Newton & Thorne 2021](https://doi.org/10.1007/s10240-021-00126-4); [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103); [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263); [Hecke 1920](https://doi.org/10.1007/bf01202991)
- **Existence of the canonical pole-canceling modular function `M_f`** — `exists_meromorphic_weierstrass_correction` in [`PaperLib.NumberTheory.ModularForms.WeierstrassMockModular`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularForms/WeierstrassMockModular.lean). Sources: [Alfes-Neumann, Griffin, Ono & Rolen 2015](https://doi.org/10.1007/s40993-015-0026-2); [Bruinier & Funke 2004](https://doi.org/10.1215/s0012-7094-04-12513-8)

## Modularity Lifting

- **Gross–Zagier–Kolyvagin theorem** — `gross_zagier_kolyvagin` in [`PaperLib.NumberTheory.ModularityLifting.EllipticModularityCorollaries`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/EllipticModularityCorollaries.lean). Sources: [Gross & Zagier 1986](https://doi.org/10.1007/bf01388809); [Kolyvagin 1989](https://doi.org/10.1070/im1989v033n03abeh000853); [Kolyvagin 1990](https://doi.org/10.1007/978-0-8176-4575-5_11); [Breuil, Conrad, Diamond & Taylor 2001](https://doi.org/10.1090/s0894-0347-01-00370-8)
- **Hida's freeness and exact control theorem** — `hOrd_free_finite_and_control` in [`PaperLib.NumberTheory.ModularityLifting.HidaFamily.ControlTheorem`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HidaFamily/ControlTheorem.lean). Sources: [Hida 1986](https://doi.org/10.1007/bf01390329); [Hida 1986](https://doi.org/10.24033/asens.1507)
- **Strong Hilbert modularity of elliptic curves over totally real number fields** — `exists_finset_j_not_isStronglyHilbertModular_of_isTotallyReal` in [`PaperLib.NumberTheory.ModularityLifting.HilbertEllipticModularity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HilbertEllipticModularity.lean). Sources: [Carayol 1986](https://doi.org/10.24033/asens.1512); [Wiles 1995](https://doi.org/10.2307/2118559); [Taylor & Wiles 1995](https://doi.org/10.2307/2118560); [Breuil, Conrad, Diamond & Taylor 2001](https://doi.org/10.1090/s0894-0347-01-00370-8); [Freitas, Le Hung & Siksek 2014](https://doi.org/10.1007/s00222-014-0550-z)
- **Uniform mod-$p$ Galois irreducibility over totally real Galois fields** — `freitas_siksek_isModPIrreducible_of_isGalois` in [`PaperLib.NumberTheory.ModularityLifting.HilbertEllipticModularity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HilbertEllipticModularity.lean). Sources: [Freitas & Siksek 2015](https://doi.org/10.5802/jtnb.894); [Merel 1996](https://doi.org/10.1007/s002220050059); [Freitas, Le Hung & Siksek 2014](https://doi.org/10.1007/s00222-014-0550-z)
- **Finiteness of Hilbert newforms of fixed level** — `finite_newform_of_isTotallyReal` in [`PaperLib.NumberTheory.ModularityLifting.HilbertEllipticModularity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HilbertEllipticModularity.lean). Sources: [Shimura 1978](https://doi.org/10.1215/s0012-7094-78-04529-5); [Carayol 1986](https://doi.org/10.24033/asens.1512)
- **Hilbert modular level lowering** — `hilbert_level_lowering` in [`PaperLib.NumberTheory.ModularityLifting.HilbertEllipticModularity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HilbertEllipticModularity.lean). Sources: [Freitas & Siksek 2015](https://doi.org/10.1112/s0010437x14007957); [Rajaei 2001](https://doi.org/10.1515/crll.2001.058); [Carayol 1986](https://doi.org/10.24033/asens.1512)
- **Eichler–Shimura dichotomy for rational weight-two Hilbert newforms** — `hasMatchingEllipticCurve_or_principalSeries_modP` in [`PaperLib.NumberTheory.ModularityLifting.HilbertEllipticModularity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularityLifting/HilbertEllipticModularity.lean). Sources: [Carayol 1986](https://doi.org/10.24033/asens.1512); [Taylor 1989](https://doi.org/10.1007/bf01388853); [Zhang 2001](https://doi.org/10.2307/2661372); [Darmon 2003](https://doi.org/10.1090/cbms/101); [Freitas & Siksek 2015](https://doi.org/10.1112/s0010437x14007957)

## Multiple Zeta

- **Existence of combinatorial bi-multiple Eisenstein series** — `exists_combinatorialMESMorphism` in [`PaperLib.NumberTheory.MultipleZeta.CombinatorialMESPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/CombinatorialMESPillar.lean). Sources: [Bachmann & Burmester 2023](https://doi.org/10.1007/s40687-023-00398-8); [Bachmann 2019](https://doi.org/10.1016/j.jnt.2018.12.006)
- **Existence of the canonical Deligne--Brown motivic Euler sum algebra $\mathcal{H}^2$** — `exists_canonical_motivicEulerSumRing` in [`PaperLib.NumberTheory.MultipleZeta.MotivicDescent`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/MotivicDescent.lean). Sources: [Deligne 2010](https://doi.org/10.1007/s10240-010-0027-6); [Brown 2012](https://doi.org/10.4007/annals.2012.175.2.10)
- **Racinet's $\mathsf{DM}_0$ Action Theorem** — `isInDM_iharaMul_of_isInDMZero` in [`PaperLib.NumberTheory.MultipleZeta.RacinetPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetPillar.lean). Sources: [Racinet 2002](https://doi.org/10.1007/s102400200004)

## Multiplicative

- **Harper's almost sure large fluctuations theorem** — `harper_almost_sure_large_fluctuations` in [`PaperLib.NumberTheory.Multiplicative.Random.CriticalChaosPillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiplicative/Random/CriticalChaosPillars.lean). Sources: [Harper 2021](https://doi.org/10.1093/imrn/rnab299)

## Number Field

- **Prime-Norm Pairs in 50-Element Ideal-Admissible Sets for General Number Fields** — `exists_prime_norm_pair_of_isIdealAdmissible_card_fifty` in [`PaperLib.NumberTheory.NumberField.PrimeClustersPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumberField/PrimeClustersPillar.lean). Sources: [Huxley 1971](https://doi.org/10.1112/jlms/s2-3.2.233); [Polymath 2014](https://doi.org/10.1186/s40687-014-0012-7); [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7)

## Partial Dedekind Zeta

- **Lang's real quadratic partial zeta formula at $s = -1$** — `partialDedekindZetaC_neg_one_eq_lang` in [`PaperLib.NumberTheory.PartialDedekindZeta.RealQuadraticZeta`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PartialDedekindZeta/RealQuadraticZeta.lean). Sources: [Lang 1968](https://doi.org/10.1515/crll.1968.233.123)

## Polynomial

- **Breuillard–Varjú covering polynomial theorem** — `breuillard_varju_covering_polynomial` in [`PaperLib.NumberTheory.Polynomial.CoveringPolynomial.Pillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CoveringPolynomial/Pillar.lean). Sources: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926)

## Prime

- **Xylouris's bound on Linnik's constant** — `xylourisLinnikBound` in [`PaperLib.NumberTheory.Prime.LinnikBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Prime/LinnikBounds.lean). Sources: [Xylouris 2011](https://doi.org/10.4064/aa150-1-4)
- **Dusart's explicit short-interval prime theorem** — `dusart_exists_prime_Icc` in [`PaperLib.NumberTheory.Prime.ShortIntervalGaps`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Prime/ShortIntervalGaps.lean). Sources: [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4)
- **Dudek–Cully-Hugill explicit short-interval Chebyshev bound** — `cullyHugill_dudek_theta_lt_add_two_thirds` in [`PaperLib.NumberTheory.Prime.ShortIntervalGaps`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Prime/ShortIntervalGaps.lean). Sources: [Cully-Hugill 2023](https://doi.org/10.1016/j.jnt.2022.12.002); [Dudek 2016](https://doi.org/10.7169/facm/2016.55.2.3)

## Prime Clusters

- **Maynard's dense prime clusters theorem** — `maynard_dense_clusters` in [`PaperLib.NumberTheory.PrimeClusters.MaynardClusters`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/MaynardClusters.lean). Sources: [Maynard 2016](https://doi.org/10.1112/s0010437x16007296)

## Q Series

- **Chen Wang's First Borwein Theorem** — `wang_first_borwein` in [`PaperLib.NumberTheory.QSeries.WangFirstBorwein`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QSeries/WangFirstBorwein.lean). Sources: [Andrews 1995](https://doi.org/10.1006/jsco.1995.1061); [Warnaar 2003](https://doi.org/10.1016/s0012-365x(03)00047-5)

## Quadratic Form

- **W. Müller's mean-square theorem in dimension `m ≥ 3`** — `muller_gramReprCount_sq_sum_higher` in [`PaperLib.NumberTheory.QuadraticForm.MeanSquare.MullerPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForm/MeanSquare/MullerPillar.lean). Sources: [Müller 1992](https://doi.org/10.1007/bf01303063)

## Restricted Digits

- **Maynard's Restricted Decimal Digits Theorem** — `maynard_infinite_primes_omitting_decimal_digit` in [`PaperLib.NumberTheory.RestrictedDigits.Maynard`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/Maynard.lean). Sources: [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6)

## Riemann Zeta

- **Milinovich–Ng conditional off-diagonal zero-moment asymptotic** — `milinovich_ng_off_diagonal_zero_moment` in [`PaperLib.NumberTheory.RiemannZeta.ZetaDerivativeMoments.MilinovichNgPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannZeta/ZetaDerivativeMoments/MilinovichNgPillar.lean). Sources: [Milinovich & Ng 2014](https://doi.org/10.1093/imrn/rnt028)

## Sieve

- **Baker's Bombieri–Vinogradov theorem for pairwise coprime moduli** — `bakerPairwiseCoprimeModuli` in [`PaperLib.NumberTheory.Sieve.BakerCoprimeModuli`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/BakerCoprimeModuli.lean). Sources: [Baker 2020](https://doi.org/10.4064/aa190527-7-1)
- **Baker–Harman–Mikawa averaged Brun–Titchmarsh theorem** — `bakerHarman_mikawa_brunTitchmarsh_on_average` in [`PaperLib.NumberTheory.Sieve.MikawaEquidistribution`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/MikawaEquidistribution.lean). Sources: [Bombieri 1965](https://doi.org/10.1112/s0025579300005313); [Bombieri, Friedlander & Iwaniec 1986](https://doi.org/10.1007/bf02399204); [Baker & Harman 1996](https://doi.org/10.1007/978-1-4612-4086-0_4); [Mikawa 2001](https://doi.org/10.21099/tkbjm/1496164216)
- **Koymans–Rome bilinear large sieve for $\ell$-th power-residue kernels** — `koymans_rome_bilinear_large_sieve` in [`PaperLib.NumberTheory.Sieve.PowerResidueSieve`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/PowerResidueSieve.lean). Sources: [Koymans & Rome 2024](https://doi.org/10.1112/s0010437x24007103)
- **Baker–Harman–Pintz Short-Interval Prime Theorem** — `baker_harman_pintz_short_interval_primes` in [`PaperLib.NumberTheory.Sieve.ShortIntervalPrimes`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShortIntervalPrimes.lean). Sources: [Baker, Harman & Pintz 2001](https://doi.org/10.1112/plms/83.3.532)

## Steinhaus Multiplicative

- **Harper's Steinhaus First-Moment Bounds** — `harper_steinhaus_first_moment_bounds` in [`PaperLib.NumberTheory.SteinhausMultiplicative.AsymptoticPillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/AsymptoticPillars.lean). Sources: [Harper 2020](https://doi.org/10.1017/fmp.2019.7)
