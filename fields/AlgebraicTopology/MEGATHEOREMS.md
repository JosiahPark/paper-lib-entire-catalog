# Megatheorems in PaperLib/AlgebraicTopology

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **9** in `PaperLib/AlgebraicTopology`, with **244** tagged corollaries across 14 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Chromatic Homotopy

- **Hopkins–Smith Thick Subcategory Theorem** — `hopkins_smith_thick_subcategory` in [`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticNilpotence`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticNilpotence.lean). Sources: [Hopkins & Smith 1998](https://doi.org/10.2307/120991); [Devinatz, Hopkins & Smith 1988](https://doi.org/10.2307/1971440)
- **Norm residue isomorphism theorem (Bloch–Kato conjecture; Voevodsky 2011, Rost)** — `norm_residue_bijective` in [`PaperLib.AlgebraicTopology.ChromaticHomotopy.NormResidue`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/NormResidue.lean). Sources: [Voevodsky 2011](https://doi.org/10.4007/annals.2011.174.1.11); [Haesemeyer & Weibel 2019](https://doi.org/10.23943/princeton/9780691191041.001.0001)

## Configuration Space

- **Cohen's Unified Twisted Prime Configuration Cohomology Theorem (1973 Thms. 1–2; 1976 LNM 533, Part III, Thms. 5.2–5.3)** — `cohen_primeUnorderedConfig_twisted_cohomology` in [`PaperLib.AlgebraicTopology.ConfigurationSpace.CohenBraidCohomology`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/CohenBraidCohomology.lean). Sources: [Cohen 1973](https://doi.org/10.1090/s0002-9904-1973-13306-3); [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464)

## Rational Homotopy

- **Friedlander–Halperin Euler characteristic dichotomy** — `elliptic_euler_dichotomy` in [`PaperLib.AlgebraicTopology.RationalHomotopy.EllipticDichotomy`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/EllipticDichotomy.lean). Sources: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9); [Friedlander & Halperin 1979](https://doi.org/10.1007/bf01390029)

## Simplicial Complex

- **Zeeman's Triangulation Extension Lemma with Boundary-Collar Interior Placement** — `zeeman_triangulation_extension_subdivision` in [`PaperLib.AlgebraicTopology.SimplicialComplex.PLTriangulation`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/PLTriangulation.lean). Sources: [Zeeman 1963](https://openalex.org/W1507196244); [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9)

## Singular

- **Lafont–Schmidt Simplicial Volume Positivity Theorem** — `lafontSchmidt06_simplicialVolume_pos_of_locallySymmetric` in [`PaperLib.AlgebraicTopology.Singular.LocallySymmetricVolume`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/LocallySymmetricVolume.lean). Sources: [Lafont & Schmidt 2006](https://doi.org/10.1007/s11511-006-0009-1)

## Sphere

- **Hilton–James–Toda $2$-primary degree-commutation obstruction for higher Euclidean Hopf constructions** — `euclideanHopfConstruction_homotopic_comp_degree_obstruction` in [`PaperLib.AlgebraicTopology.Sphere.HopfDegreeObstruction`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HopfDegreeObstruction.lean). Sources: [Hurwitz 1922](https://doi.org/10.1007/bf01448439)

## Steenrod Algebra

- **Dyer–Lashof–Nishida and Barratt–Priddy–Quillen homology theorem for $QS^0$** — `qsZero_modTwoHomology_dyerLashof_structure` in [`PaperLib.AlgebraicTopology.SteenrodAlgebra.DyerLashof.QSZeroHomology`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/DyerLashof/QSZeroHomology.lean). Sources: [Araki & Kudo 1956](https://doi.org/10.2206/kyushumfs.10.85); [Dyer & Lashof 1962](https://doi.org/10.2307/2372804); [Nishida 1968](https://doi.org/10.3792/pja/1195521291); [Barratt & Priddy 1972](https://doi.org/10.1007/bf02566785); [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464)

## Toric Topology

- **Bosio–Meersseman Equivariant Diffeomorphism Theorem** — `bosio_meersseman_equivariant_diffeomorph` in [`PaperLib.AlgebraicTopology.ToricTopology.BosioMeersseman`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BosioMeersseman.lean). Sources: [Bosio & Meersseman 2006](https://doi.org/10.1007/s11511-006-0008-2)
