# Megatheorems in PaperLib/NumericalAnalysis

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **2** in `PaperLib/NumericalAnalysis`, with **4** tagged corollaries across 1 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Approximation

- **Anisotropic space-time B-spline projection theorem on smooth curvilinear cubes** — `exists_anisotropic_bspline_projection_curvilinearCube` in [`PaperLib.NumericalAnalysis.Approximation.AnisotropicSplineProjection`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Approximation/AnisotropicSplineProjection.lean). Sources: [Montardini, Negri, Sangalli & Tani 2020](https://doi.org/10.1090/mcom/3471); [Bazilevs, Beirão da Veiga, Cottrell et al. 2006](https://doi.org/10.1142/s0218202506001455)

## Finite Element

- **Raviart–Thomas Commuting Interpolation Approximation** — `exists_tensorRT_commuting_approx` in [`PaperLib.NumericalAnalysis.FiniteElement.TensorInterpolant`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/TensorInterpolant.lean). Sources: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5); [Hiptmair 2002](https://doi.org/10.1017/s0962492902000041); [Alonso & Valli 1999](https://doi.org/10.1090/s0025-5718-99-01013-3); [Meddahi, Mora & Rodríguez 2015](https://doi.org/10.1093/imanum/dru006)
