# Megatheorems in PaperLib/GroupTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **51** in `PaperLib/GroupTheory`, with **413** tagged corollaries across 67 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Asymptotic Rigidity

- **Breuillard–Green–Tao Linear Approximate Subgroup Theorem over `ℂ`** — `breuillard_green_tao_complex` in [`PaperLib.GroupTheory.AsymptoticRigidity.LinearApproximate`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/LinearApproximate.lean). Sources: [Breuillard, Green & Tao 2011](https://doi.org/10.1007/s00039-011-0122-y)
- **Osin's Two-Conjugacy-Class Embedding Theorem** — `osin_exists_twoConjugacyClasses_embedding` in [`PaperLib.GroupTheory.AsymptoticRigidity.OsinEmbedding`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/OsinEmbedding.lean). Sources: [Osin 2010](https://doi.org/10.4007/annals.2010.172.1)
- **Zelmanov's Solution of the Restricted Burnside Problem** — `zelmanov_finite_restrictedBurnsideQuotient` in [`PaperLib.GroupTheory.AsymptoticRigidity.ZelmanovBurnside`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/ZelmanovBurnside.lean). Sources: [Zel'manov 1991](https://doi.org/10.1070/im1991v036n01abeh001946); [Zel'manov 1992](https://doi.org/10.1070/sm1992v072n02abeh001272); [Hall & Higman 1956](https://doi.org/10.1112/plms/s3-6.1.1); [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001)

## Bounded Conjugacy

- **Guralnick–Maróti Derived-Subgroup Bound** — `guralnick_maroti_commutator_bound` in [`PaperLib.GroupTheory.BoundedConjugacy.GuralnickMaroti`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedConjugacy/GuralnickMaroti.lean). Sources: [Guralnick & Maróti 2011](https://doi.org/10.1016/j.aim.2010.06.023)

## Braid

- **Fuks's Stiefel–Whitney Algebra Generation Theorem (1970)** — `fuks_adjoin_stiefelWhitney_plane_eq_top` in [`PaperLib.GroupTheory.Braid.Cohomology`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Braid/Cohomology.lean). Sources: [Fuks 1970](https://doi.org/10.1007/bf01094491)
- **Salvetti / De Concini–Salvetti Cohomology Theorem for Artin Braid Groups (1994/1996/2001)** — `salvetti_cohomology_equiv` in [`PaperLib.GroupTheory.Braid.Cohomology`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Braid/Cohomology.lean). Sources: [Salvetti 1994](https://doi.org/10.4310/mrl.1994.v1.n5.a5)
- **Dehornoy's left-orderability theorem** — `isLeftOrderable` in [`PaperLib.GroupTheory.Braid.Linearity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Braid/Linearity.lean). Sources: [Dehornoy 1994](https://doi.org/10.1090/s0002-9947-1994-1214782-4)
- **Fadell–Neuwirth / Fox–Neuwirth Disk Classifying-Space Theorem (1962)** — `fox_neuwirth_disk_classifying_homotopyEquiv` in [`PaperLib.GroupTheory.Braid.SurfaceBraid.SubsurfaceInjection`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Braid/SurfaceBraid/SubsurfaceInjection.lean). Sources: [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517)

## CP1 Group

- **Suzuki–Feit–Thompson–Deaconescu Classification of Simple Non-Solvable $\mathrm{CP}_1$-Groups** — `IsCP1.nonempty_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup` in [`PaperLib.GroupTheory.CP1Group.Nonsolvable`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/Nonsolvable.lean). Sources: [Suzuki 1962](https://doi.org/10.2307/1970423); [Deaconescu 1989](https://doi.org/10.1090/s0002-9939-1989-0969518-2)

## Complex Reflection Group

- **Shephard–Todd Classification of Finite Irreducible Complex Reflection Groups** — `shephard_todd_classification` in [`PaperLib.GroupTheory.ComplexReflectionGroup.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/Classification.lean). Sources: [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3); [Lehrer & Taylor 2009](https://openalex.org/W2235671528)

## Coset

- **Guralnick–Navarro Solvability Theorem for Conjugate Cosets** — `isSolvable_of_forall_mem_isConj_mul` in [`PaperLib.GroupTheory.Coset.ConjugateCoset`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/ConjugateCoset.lean). Sources: [Guralnick & Navarro 2015](https://doi.org/10.1090/proc/12874)

## Coxeter

- **Vaskou's Acylindrical Hyperbolicity Theorem for Two-Dimensional Artin–Tits Groups** — `vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup` in [`PaperLib.GroupTheory.Coxeter.TwoDimArtin`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TwoDimArtin.lean). Sources: [Vaskou 2021](https://doi.org/10.1007/s10711-021-00664-5)

## Difference Basis

- **Subquadratic Minimal Proper Index Theorem for Finite Nonabelian Simple Groups** — `satisfiesSubquadraticMinimalIndex_of_isNonabelianSimple` in [`PaperLib.GroupTheory.DifferenceBasis.KozmaLev`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/DifferenceBasis/KozmaLev.lean). Sources: [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235); [Cooperstein 1978](https://doi.org/10.1007/bf02761072); [Guterman 1972](https://doi.org/10.1016/0021-8693(72)90080-4); [Kozma & Lev 1992](https://doi.org/10.1007/bf01190111); [Liebeck, Praeger & Saxl 1987](https://doi.org/10.1016/0021-8693(87)90223-7)

## Equations

- **Dahmani–Guirardel Theorem for Quasi-Isometrically Embeddable Rational Constraints** — `computablePred_eqConstraintSatisfiable_qiRational` in [`PaperLib.GroupTheory.Equations.HyperbolicPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/HyperbolicPillar.lean). Sources: [Dahmani & Guirardel 2010](https://doi.org/10.1112/jtopol/jtq010); [Dahmani 2009](https://doi.org/10.1007/s11856-009-0084-z)

## Finite

- **Bianchi–Gillio Berta Mauri–Hauck Nilpotent Sylow-Normalizer Theorem** — `Group.isNilpotent_of_forall_prime_dvd_sylow_normalizer_isNilpotent` in [`PaperLib.GroupTheory.Finite.Formation.CoreSolvability`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/Formation/CoreSolvability.lean). Sources: [Bianchi, Gillio Berta Mauri & Hauck 1986](https://doi.org/10.1007/bf01191993)
- **Guralnick's Two-Prime-Power-Index Simple Group Classification** — `Group.isMulCommutative_or_nonempty_mulEquiv_psl2_seven_of_two_prime_pow_index` in [`PaperLib.GroupTheory.Finite.Formation.GuralnickPrimePower`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/Formation/GuralnickPrimePower.lean). Sources: [Guralnick 1983](https://doi.org/10.1016/0021-8693(83)90190-4)

## Finite Simple Group

- **Weiss's Theorem on $s$-Arc-Transitive Graphs** — `weiss_sArc_bound` in [`PaperLib.GroupTheory.FiniteSimpleGroup.ArcTransitiveGraph`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ArcTransitiveGraph.lean). Sources: [Weiss 1981](https://doi.org/10.1007/bf02579337)
- **Aschbacher's Maximal Subgroup Theorem for finite classical groups** — `maximal_subgroup_classification` in [`PaperLib.GroupTheory.FiniteSimpleGroup.Aschbacher`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/Aschbacher.lean). Sources: [Aschbacher 1984](https://doi.org/10.1007/bf01388470)
- **Order-Preserving Classification of Finite Simple Groups** — `finite_isSimpleGroup_and_natCard_eq_iff` in [`PaperLib.GroupTheory.FiniteSimpleGroup.Classification.OrderClassification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/Classification/OrderClassification.lean). Sources: [Gorenstein, Lyons & Solomon 1994](https://doi.org/10.1090/surv/040.1); [Wilson 2009](https://doi.org/10.1007/978-1-84800-988-2); [Wilson, Conway & Norton 1985](https://openalex.org/W12766527)
- **Complete Action-Level Classification of Finite Doubly Transitive Permutation Groups** — `MulAction.classification_doublyTransitive` in [`PaperLib.GroupTheory.FiniteSimpleGroup.DoublyTransitive`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/DoublyTransitive.lean). Sources: [Cameron 1981](https://doi.org/10.1112/blms/13.1.1); [Cameron 1999](https://doi.org/10.1017/cbo9780511623677); [Hering 1985](https://doi.org/10.1016/0021-8693(85)90179-6); [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3)
- **Bidirectional Fischer Classification of Finite 3-Transposition Groups** — `fischer_classification_threeTransposition_iff` in [`PaperLib.GroupTheory.FiniteSimpleGroup.FischerTransposition.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/FischerTransposition/Classification.lean). Sources: [Fischer 1971](https://doi.org/10.1007/bf01404633); [Aschbacher 1996](https://doi.org/10.1017/cbo9780511759413)
- **Single-Transposition Centralizer Quotients of Non-Symplectic Fischer 3-Transposition Groups** — `fischer_nonSymplectic_centralizerQuot_equiv` in [`PaperLib.GroupTheory.FiniteSimpleGroup.FischerTransposition.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/FischerTransposition/Classification.lean). Sources: [Fischer 1971](https://doi.org/10.1007/bf01404633); [Aschbacher 1996](https://doi.org/10.1017/cbo9780511759413); [Wilson, Conway & Norton 1985](https://openalex.org/W12766527)
- **Triality extension structure of the non-commuting pair centralizer in $Fi_{24}$** — `fi24_doubleCentralizer_triality_equiv` in [`PaperLib.GroupTheory.FiniteSimpleGroup.FischerTransposition.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/FischerTransposition/Classification.lean). Sources: [Fischer 1971](https://doi.org/10.1007/bf01404633); [Wilson, Conway & Norton 1985](https://openalex.org/W12766527); [Aschbacher 1996](https://doi.org/10.1017/cbo9780511759413)
- **Liebeck–Saxl Fixed-Point-Ratio Bound for Unitary, Suzuki, and Small Ree $2$-Transitive Actions** — `liebeckSaxl_unitary_suzuki_ree_fpr` in [`PaperLib.GroupTheory.FiniteSimpleGroup.FixedPointRatio.AlmostSimpleActions`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/FixedPointRatio/AlmostSimpleActions.lean). Sources: [Liebeck & Saxl 1991](https://doi.org/10.1112/plms/s3-63.2.266)
- **Burness–Guralnick primitive prime-order fixed-point-ratio bound** — `burnessGuralnick_primitive_primeOrder_fpr` in [`PaperLib.GroupTheory.FiniteSimpleGroup.FixedPointRatio.BurnessGuralnick`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/FixedPointRatio/BurnessGuralnick.lean). Sources: [Burness & Guralnick 2022](https://doi.org/10.1016/j.aim.2022.108778); [Liebeck & Saxl 1991](https://doi.org/10.1112/plms/s3-63.2.266)
- **Unified Kleidman–Liebeck and Bray–Holt–Roney-Dougal Maximal Subgroup Classification for $\mathrm{SL}_n(F)$** — `kleidmanLiebeck_brayHoltRoneyDougal_maximal_SL` in [`PaperLib.GroupTheory.FiniteSimpleGroup.LowDimLinearMaximal.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/LowDimLinearMaximal/Classification.lean). Sources: [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235); [Bray, Holt & Roney-Dougal 2013](https://doi.org/10.1017/cbo9781139192576); [Aschbacher 1984](https://doi.org/10.1007/bf01388470)
- **Rowley's Fixed-Point-Free Automorphism Theorem** — `Group.isSolvable_of_fixedPointFree_mulAut` in [`PaperLib.GroupTheory.FiniteSimpleGroup.OutAutBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/OutAutBounds.lean). Sources: [Rowley 1995](https://doi.org/10.1006/jabr.1995.1148)
- **Steinberg–Gorenstein–Lyons–Solomon Outer Automorphism Structure Theorem** — `exists_outDiag_normal_series_cfsgIndex` in [`PaperLib.GroupTheory.FiniteSimpleGroup.OuterAutomorphismStructure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/OuterAutomorphismStructure.lean). Sources: [Gorenstein, Lyons & Solomon 1998](https://doi.org/10.1090/surv/040.3); [Steinberg 1960](https://doi.org/10.4153/cjm-1960-054-6); [Steinberg 2016](https://doi.org/10.1090/ulect/066); [Wilson, Conway & Norton 1985](https://openalex.org/W12766527); [Wilson 2009](https://doi.org/10.1007/978-1-84800-988-2)
- **Magliveras Maximal Subgroup Classification of $\mathrm{HS}$** — `magliveras_maximalSubgroups_HS` in [`PaperLib.GroupTheory.FiniteSimpleGroup.SporadicMaximal`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/SporadicMaximal.lean). Sources: [Magliveras 1971](https://doi.org/10.1090/s0002-9904-1971-12743-x)
- **Finkelstein Maximal Subgroup Classification of $\mathrm{Co}_3$** — `finkelstein_maximalSubgroups_Co3` in [`PaperLib.GroupTheory.FiniteSimpleGroup.SporadicMaximal`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/SporadicMaximal.lean). Sources: [Finkelstein 1973](https://doi.org/10.1016/0021-8693(73)90075-6)
- **Thompson's $N$-Group Classification Theorem** — `isThompsonNGroupFamily_of_isNGroup` in [`PaperLib.GroupTheory.FiniteSimpleGroup.ThompsonClassification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ThompsonClassification.lean). Sources: [Thompson 1968](https://doi.org/10.1090/s0002-9904-1968-11953-6)

## Geometric

- **Markovic--Kahn Criterion for Cannon's Conjecture** — `markovic_kahn_cannon_criterion` in [`PaperLib.GroupTheory.Geometric.CannonConjecture`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Geometric/CannonConjecture.lean). Sources: [Markovic 2013](https://doi.org/10.1007/s00039-013-0228-5); [Kahn & Markovic 2012](https://doi.org/10.4007/annals.2012.175.3.4)
- **Agol's virtual specialness theorem** — `agol_isVirtuallySpecial_of_isWordHyperbolicGroup` in [`PaperLib.GroupTheory.Geometric.CubeComplexes`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Geometric/CubeComplexes.lean). Sources: [Agol 2013](https://doi.org/10.4171/dm/421); [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4)
- **Diekert–Lohrey Decidability Theorem for Equations over Graph Products of Finite Groups** — `diekertLohrey_computablePred_exists_solution_recognisable` in [`PaperLib.GroupTheory.Geometric.GraphProduct.EquationsPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Geometric/GraphProduct/EquationsPillar.lean). Sources: [Diekert & Lohrey 2008](https://doi.org/10.1142/s0218196708004548)
- **Paulin–Bowditch–Levitt Outer Automorphism Finiteness Theorem** — `levitt_bowditch_finite_outerAut_of_cutPairFree_boundary` in [`PaperLib.GroupTheory.Geometric.HyperbolicOuterAut`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Geometric/HyperbolicOuterAut.lean). Sources: [Paulin 1991](https://doi.org/10.1007/978-1-4612-3142-4_12); [Bowditch 1998](https://doi.org/10.1007/bf02392898); [Levitt 2005](https://doi.org/10.1007/s10711-004-1492-1)
- **Minasyan–Osin and Button–Kropholler Structural Classification of Finitely Generated One-Relator Groups** — `finitelyGenerated_oneRelator_structural_classification` in [`PaperLib.GroupTheory.Geometric.OneRelator.Acylindrical`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Geometric/OneRelator/Acylindrical.lean). Sources: [Minasyan & Osin 2015](https://doi.org/10.1007/s00208-014-1138-z); [Button & Kropholler 2016](https://arxiv.org/abs/1503.01989)

## Hyperbolic Projection Hierarchy

- **Unified Bestvina–Bromberg–Fujiwara and Masur–Minsky–Bowditch Strong Subsurface Blowup Theorem** — `exists_strongBBFSubsurfaceBlowup_of_highComplexityOrBoundary` in [`PaperLib.GroupTheory.HyperbolicProjectionHierarchy.StrongSubsurfaceHierarchy`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/HyperbolicProjectionHierarchy/StrongSubsurfaceHierarchy.lean). Sources: [Bestvina, Bromberg & Fujiwara 2015](https://doi.org/10.1007/s10240-014-0067-4); [Masur & Minsky 1999](https://doi.org/10.1007/s002220050343); [Masur & Minsky 2000](https://doi.org/10.1007/pl00001643); [Bowditch 2008](https://doi.org/10.1007/s00222-007-0081-y); [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049)

## Order

- **Iiyori–Yamaki Theorem (Frobenius's 1895 Conjecture)** — `Group.exists_subgroup_coe_eq_powSolSet` in [`PaperLib.GroupTheory.Order.FrobeniusSubgroup`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/FrobeniusSubgroup.lean). Sources: [Iiyori & Yamaki 1991](https://doi.org/10.1090/s0273-0979-1991-16084-2); [Iiyori & Yamaki 1993](https://doi.org/10.1006/jabr.1993.1048)

## Perm

- **Jones's primitive-cycle theorem** — `alternatingGroup_le_of_isPreprimitive_of_isCycle_mem` in [`PaperLib.GroupTheory.Perm.PrimitiveCycle`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Perm/PrimitiveCycle.lean). Sources: [Jones 2014](https://doi.org/10.1017/s000497271300049x); [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3); [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3)

## Power Graph

- **Cameron–Manna–Mehatari Classification of Finite Non-Abelian Simple Groups with Cograph Power Graph** — `cameronMannaMehatari_isCograph_powerGraph_iff` in [`PaperLib.GroupTheory.PowerGraph.CographSimple`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PowerGraph/CographSimple.lean). Sources: [Cameron, Manna & Mehatari 2022](https://doi.org/10.1016/j.jalgebra.2021.09.034)

## Profinite

- **Parzanchevski--Puder Free-Factor Characterization** — `parzanchevskiPuder_isFreeFactor_of_uniform_measure` in [`PaperLib.GroupTheory.Profinite.FreeFactorPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Profinite/FreeFactorPillar.lean). Sources: [Puder & Parzanchevski 2014](https://doi.org/10.1090/s0894-0347-2014-00796-7)
- **Hanany--Meiri--Puder Commutator-Power Rigidity** — `hananyMeiriPuder_commutatorPow_wordProfinitelyRigid` in [`PaperLib.GroupTheory.Profinite.FreeFactorPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Profinite/FreeFactorPillar.lean). Sources: [Hanany, Meiri & Puder 2020](https://doi.org/10.1016/j.jalgebra.2020.03.013)
- **Wilton Orientable Surface-Word Rigidity** — `wilton_orientableSurfaceWord_wordProfinitelyRigid` in [`PaperLib.GroupTheory.Profinite.FreeFactorPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Profinite/FreeFactorPillar.lean). Sources: [Wilton 2021](https://doi.org/10.5802/crmath.121)
- **Larsen–Shalev odd-power profinite word-measure theorem** — `isVirtuallyProSolvable_of_haarProb_powSolSet_pos` in [`PaperLib.GroupTheory.Profinite.WordMeasure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Profinite/WordMeasure.lean). Sources: [Larsen & Shalev 2017](https://doi.org/10.1007/s00208-017-1635-y)

## Property Tau

- **Selberg–Kazhdan–Lubotzky Congruence Property `(τ)` for `SL(ι, ℤ)`** — `hasPropertyTauWRT_congruenceFamily_int` in [`PaperLib.GroupTheory.PropertyTau.SLZ`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PropertyTau/SLZ.lean). Sources: [Selberg 1965](https://doi.org/10.1090/pspum/008/0182610); [Kazhdan 1967](https://doi.org/10.1007/bf01075866); [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4)

## Semidirect Product

- **Brinkmann's Hyperbolicity Theorem** — `brinkmann_isWordHyperbolicGroup` in [`PaperLib.GroupTheory.SemidirectProduct.Brinkmann`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SemidirectProduct/Brinkmann.lean). Sources: [Brinkmann 2000](https://doi.org/10.1007/pl00001647); [Bestvina & Feighn 1992](https://doi.org/10.4310/jdg/1214447806)

## Semigroup

- **Ivanov–Margolis–Meakin $E$-Unitarity Theorem** — `isEUnitary_of_isCyclicallyReduced` in [`PaperLib.GroupTheory.Semigroup.ImmEUnitary`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/ImmEUnitary.lean). Sources: [Ivanov, Margolis & Meakin 2001](https://doi.org/10.1016/s0022-4049(00)00075-x)

## Specific Groups

- **Morgan–Rapinchuk–Sury Bounded Elementary Generation Pillar** — `isBoundedlyElementaryGenerated_fin_two_sInteger` in [`PaperLib.GroupTheory.SpecificGroups.BoundedElementary.MorganRapinchukSury`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecificGroups/BoundedElementary/MorganRapinchukSury.lean). Sources: [Morgan, Rapinchuk & Sury 2018](https://doi.org/10.2140/ant.2018.12.1949)

## Strictly Burnside

- **Ivanov–Ol'shanskii Centralizer Theorem for Strictly Burnside $n$-Products** — `ivanovOlshanskii_centralizer_strictlyBurnsideProduct` in [`PaperLib.GroupTheory.StrictlyBurnside.CentralizerPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/StrictlyBurnside/CentralizerPillar.lean). Sources: [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1); [Ivanov 1994](https://doi.org/10.1142/s0218196794000026)

## Torsion

- **Louder–Wilton / Wise Torsion Coherence Theorem** — `Group.isCoherent_of_isOneRelatorGroup_of_isOfFinOrder` in [`PaperLib.GroupTheory.Torsion.OneRelator.TorsionCoherence`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Torsion/OneRelator/TorsionCoherence.lean). Sources: [Louder & Wilton 2020](https://doi.org/10.4310/mrl.2020.v27.n5.a9); [Wise 2020](https://doi.org/10.1017/s1474748020000237)

## Verbal Conciseness

- **Ol'shanskii's Non-Concise Word Theorem** — `olshanskii_exists_single_nontrivial_value_infinite_verbal` in [`PaperLib.GroupTheory.VerbalConciseness.OlshanskiiWord`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/OlshanskiiWord.lean). Sources: [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1); [Ol'shanskii 1986](https://doi.org/10.1070/sm1986v054n01abeh002960)
