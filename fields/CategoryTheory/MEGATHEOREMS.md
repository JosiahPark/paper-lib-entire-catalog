# Megatheorems in PaperLib/CategoryTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **2** in `PaperLib/CategoryTheory`, with **5** tagged corollaries across 2 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Galois

- **Deligne's Exterior-Power Tannakian Reconstruction Theorem** — `deligne_exteriorPower_tannakian_reconstruction` in [`PaperLib.CategoryTheory.Galois.PreTannakian.DeligneReconstruction`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/PreTannakian/DeligneReconstruction.lean). Sources: [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248); [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3); [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205)

## Monoidal

- **Etingof–Nikshych–Ostrik positive spherical structure** — `exists_positive_pivotalCategory_of_isWeaklyIntegral` in [`PaperLib.CategoryTheory.Monoidal.FusionCategory.StructurePillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/FusionCategory/StructurePillars.lean). Sources: [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581)
