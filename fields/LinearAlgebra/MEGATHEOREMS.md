# Megatheorems in PaperLib/LinearAlgebra

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **1** in `PaperLib/LinearAlgebra`, with **8** tagged corollaries across 1 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Integral Lattice

- **Classification of `Co₀` conjugacy classes and frame shapes with fixed-point rank `≥ 4`** — `conway_co0_rankGe4_classification` in [`PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Rank24Classification.lean). Sources: [Conway 1969](https://doi.org/10.1007/bf01389796); [Kondo 1985](https://doi.org/10.2969/jmsj/03720337); [Conway, Curtis, Norton et al. 1985](https://openalex.org/W12766527); [Harada & Lang 1990](https://doi.org/10.14492/hokmj/1381517491); [Höhn & Mason 2016](https://doi.org/10.1016/j.jalgebra.2015.08.028)
