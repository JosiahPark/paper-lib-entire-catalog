# Megatheorems in PaperLib/RepresentationTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **6** in `PaperLib/RepresentationTheory`, with **49** tagged corollaries across 9 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Garsia Haiman

- **Haiman's bigraded Frobenius-series and Macdonald positivity theorem** — `garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH` in [`PaperLib.RepresentationTheory.GarsiaHaiman.FrobeniusPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GarsiaHaiman/FrobeniusPillar.lean). Sources: [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3); [Haiman 1999](https://zbmath.org/?q=an:0952.05074); [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6)

## Nichols Algebra

- **Heckenberger's rank-3 classification theorem** — `heckenberger_rankThree_isArithmetic_iff` in [`PaperLib.RepresentationTheory.NicholsAlgebra.HeckenbergerClassification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/HeckenbergerClassification.lean). Sources: [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005)
- **Kharchenko–Heckenberger PBW Basis Theorem** — `kharchenko_heckenberger_pbw_basis` in [`PaperLib.RepresentationTheory.NicholsAlgebra.PBWBasis`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/PBWBasis.lean). Sources: [Kharchenko 1999](https://doi.org/10.1007/bf02671731); [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8); [Angiono 2013](https://doi.org/10.1515/crelle-2011-0008); [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247)

## Quiver

- **Donovan–Freislich–Nazarova–Drozd quiver representation trichotomy** — `donovanFreislichNazarovaDrozd_quiver_trichotomy` in [`PaperLib.RepresentationTheory.Quiver.RepresentationType.QuiverTrichotomy`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Quiver/RepresentationType/QuiverTrichotomy.lean). Sources: [Donovan & Freislich 1973](https://openalex.org/W1551672350); [Nazarova 1973](https://doi.org/10.1070/im1973v007n04abeh001975); [Drozd 1980](https://doi.org/10.1007/bfb0088467)
- **Kac's theorem on dimension vectors of indecomposable representations** — `kac_indecomposable_dimVector_iff_isKacPositiveRoot` in [`PaperLib.RepresentationTheory.Quiver.RepresentationType.QuiverTrichotomy`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Quiver/RepresentationType/QuiverTrichotomy.lean). Sources: [Kac 1980](https://doi.org/10.1007/bf01403155); [Kac 1982](https://doi.org/10.1016/0021-8693(82)90105-3)

## Reductive

- **Borel–Harish-Chandra Fundamental Theorem of Reduction Theory (Siegel Fundamental Set on `G(ℝ)^1`)** — `borel_harish_chandra_siegel_fundamental_set` in [`PaperLib.RepresentationTheory.Reductive.ReductionTheory`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Reductive/ReductionTheory.lean). Sources: [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210); [Borel 1969](https://openalex.org/W2038659128); [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5)
