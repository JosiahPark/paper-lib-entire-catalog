# Megatheorems in PaperLib/KnotTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **9** in `PaperLib/KnotTheory`, with **88** tagged corollaries across 12 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Braid

- **Reidemeister's polygonal diagram theorem** — `combinatoriallyEquivalent_iff_reidemeisterEquiv` in [`PaperLib.KnotTheory.Braid.AlexanderMarkov`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/AlexanderMarkov.lean). Sources: [Reidemeister 1927](https://doi.org/10.1007/bf02952507)
- **Markov's closure theorem, converse direction** — `of_reidemeisterEquiv_closure` in [`PaperLib.KnotTheory.Braid.AlexanderMarkov`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/AlexanderMarkov.lean). Sources: Birman 1974

## Floer Homology

- **Ozsváth–Szabó Alternating-Knot Homological Thinness Theorem (2003)** — `ozsvathSzabo_alternating_isHomologicallyThin` in [`PaperLib.KnotTheory.FloerHomology.AlternatingThinness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/AlternatingThinness.lean). Sources: [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.225); [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339)
- **Ozsváth–Szabó Knot Genus Detection Theorem (2004)** — `ozsvathSzabo_knotGenus_detection` in [`PaperLib.KnotTheory.FloerHomology.GenusFiberedness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GenusFiberedness.lean). Sources: [Ozsváth & Szabó 2004](https://doi.org/10.2140/gt.2004.8.311); [Ozsváth & Szabó 2004](https://doi.org/10.1016/j.aim.2003.05.001); [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339); [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208)
- **Ozsváth–Szabó (2005) / Ghiggini (2008) / Ni (2007) Fiberedness Detection Theorem** — `ozsvathSzabo_ni_fiberedness_detection` in [`PaperLib.KnotTheory.FloerHomology.GenusFiberedness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GenusFiberedness.lean). Sources: [Ni 2007](https://doi.org/10.1007/s00222-007-0075-9); [Ghiggini 2008](https://doi.org/10.1353/ajm.0.0016); [Ozsváth & Szabó 2005](https://doi.org/10.1215/s0012-7094-04-12912-4); [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339)
- **Ozsváth–Szabó `τ`-Invariant Smooth Slice-Genus Bound (2003)** — `ozsvathSzabo_tau_sliceGenus_bound` in [`PaperLib.KnotTheory.FloerHomology.SliceConcordance`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SliceConcordance.lean). Sources: [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.615); [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339); [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208)

## Khovanov

- **Rasmussen's Four-Ball Slice-Genus Bound** — `rasmussen_sliceGenus_bound` in [`PaperLib.KnotTheory.Khovanov.LeeRasmussen`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LeeRasmussen.lean). Sources: [Rasmussen 2010](https://doi.org/10.1007/s00222-010-0275-6)

## PD Code

- **Reidemeister invariance of the $CWR$ sequence on non-split reduced planar alternating diagrams** — `cwrPair_eq_of_reidemeisterEquiv` in [`PaperLib.KnotTheory.PDCode.TaitGraph.Invariance`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Invariance.lean). Sources: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524)

## Reidemeister

- **Reidemeister's theorem for polygonal links** — `reidemeisterEquiv_toOrientedPDCode_iff` in [`PaperLib.KnotTheory.Reidemeister.ReidemeisterTheorem`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/ReidemeisterTheorem.lean). Sources: [Reidemeister 1927](https://doi.org/10.1007/bf02952507); [Alexander & Briggs 1926](https://doi.org/10.2307/1968399); [Trace 1983](https://doi.org/10.1090/s0002-9939-1983-0719004-4); [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034); [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0)
