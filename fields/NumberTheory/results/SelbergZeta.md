# Selberg Zeta

Area `PaperLib.NumberTheory.SelbergZeta` of DeepMind's PaperLib: 2 modules, 77 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactSurfacePillar` | 21 | Selberg's Analytic Continuation and Functional Equation for Compact Hyperbolic Surfaces |
| `Defs` | 56 | Cocompact Torsion-Free Fuchsian Groups, Primitive Geodesics, and Selberg Zeta Functions |

### Selberg's Analytic Continuation and Functional Equation for Compact Hyperbolic Surfaces

`PaperLib.NumberTheory.SelbergZeta.CompactSurfacePillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergZeta/CompactSurfacePillar.lean) · 21 public theorems · 0 definitions · 320 lines

This module proves Selberg's compact-surface theorem for cocompact torsion-free Fuchsian groups `Γ ≤ PSL(2, ℝ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), derives its consequences for the Selberg zeta function `selbergZeta Γ` and the simple (Ruelle-type) Selberg zeta ratio `simpleSelbergZeta Γ`, and records base-case and hypothesis-sharpness results.

**Main results**

- Inside `namespace PaperLib.NumberTheory.SelbergZeta`:
- **Base case and hypothesis-sharpness results**: `selbergZeta_bot_fails_simple_zero`, `selbergZeta_hyperbolicSurfaceGroup_genus_two_covolume`, `not_isCocompactTorsionFree_ellipticRotationGroup_and_cyclicHyperbolicGroup`.
- **Main theorem**: `selberg_compactSurface_analyticContinuation`.
- **Corollaries**: `two_le_surfaceGenus`, `covolume_eq_surfaceGenus`, `summable_primitiveGeodesic_norm_rpow_neg`, `differentiable_selbergZeta`, `selbergZeta_eq_selbergEulerProduct`, `selbergZeta_ne_zero_of_one_lt_re`, `analyticOrderAt_selbergZeta_one`, `selbergZeta_one`, `selbergZeta_one_sub_eq_exp_phase`, `meromorphic_simpleSelbergZeta`, `simpleSelbergZeta_eq_simpleEulerProduct`, `analyticAt_simpleSelbergZeta_of_one_lt_re`, `simpleSelbergZeta_ne_zero_of_one_lt_re`, `meromorphicOrderAt_simpleSelbergZeta_one`, `meromorphicOrderAt_simpleSelbergZeta_of_one_lt_re`, `meromorphicOrderAt_selbergZeta_ne_top`, `meromorphicOrderAt_simpleSelbergZeta_ne_top`.

**Sources**: [Iwaniec 2002](https://doi.org/10.1090/gsm/053), *Spectral Methods of Automorphic Forms*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Selberg 1956](https://doi.org/10.18311/jims/1956/16985), *Harmonic Analysis and Discontinuous Groups in Weakly Symmetric Riemannian Spaces With Applications to Dirichlet Series*; [McKean 1972](https://doi.org/10.1002/cpa.3160250302), *Selberg's trace formula as applied to a compact Riemann surface*


### Cocompact Torsion-Free Fuchsian Groups, Primitive Geodesics, and Selberg Zeta Functions

`PaperLib.NumberTheory.SelbergZeta.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergZeta/Defs.lean) · 56 public theorems · 14 definitions · 1,256 lines

Flags: 3 formalization caveats

This module establishes the foundational definitions and properties under standard Lean axioms for compact hyperbolic Riemann surfaces `Γ \ ℍ`, their primitive closed geodesics, norms, canonical Selberg zeta Euler products, uniqueness of entire continuation, and sharpness counterexamples.

**Main declarations**

- **Cocompact torsion-free Fuchsian groups**: `TauCeti.Fuchsian.IsCocompactTorsionFree`, `TauCeti.Fuchsian.instIsCocompactTorsionFreeHyperbolicSurfaceGroup`, `TauCeti.Fuchsian.IsCocompactTorsionFree.isCofinite`, `TauCeti.Fuchsian.IsCocompactTorsionFree.exists_ne_one`, `TauCeti.Fuchsian.IsCocompactTorsionFree.exists_pos_systole`, `TauCeti.Fuchsian.IsCocompactTorsionFree.two_lt_abs_trace_of_ne_one`.
- **Hyperbolic translation length and primitive geodesics**: `TauCeti.Fuchsian.translationLength`, `TauCeti.Fuchsian.translationLength_conj`, `TauCeti.Fuchsian.translationLength_conj_dilation`, `TauCeti.Fuchsian.translationLength_pow_of_two_lt_abs_trace`, `TauCeti.Fuchsian.translationLength_pos_of_ne_one`, `TauCeti.Fuchsian.exists_pos_le_translationLength`, `TauCeti.Fuchsian.IsPrimitiveElement`, `TauCeti.Fuchsian.PrimitiveGeodesic`, `TauCeti.Fuchsian.PrimitiveGeodesic.mkOfElement`, `TauCeti.Fuchsian.PrimitiveGeodesic.length`, `TauCeti.Fuchsian.PrimitiveGeodesic.norm`, `TauCeti.Fuchsian.PrimitiveGeodesic.length_pos`, `TauCeti.Fuchsian.PrimitiveGeodesic.one_lt_norm`, `TauCeti.Fuchsian.exists_pos_systole_primitiveGeodesic`, `TauCeti.Fuchsian.PrimitiveGeodesic.nonempty`.
- **Genus, Euler products, and Selberg zeta functions**: `TauCeti.Fuchsian.surfaceGenus`, `TauCeti.Fuchsian.surfaceGenus_eq_of_covolume`, `TauCeti.Fuchsian.surfaceGenus_hyperbolicSurfaceGroup`, `TauCeti.Fuchsian.selbergEulerProduct`, `TauCeti.Fuchsian.simpleEulerProduct`, `TauCeti.Fuchsian.selbergZeta`, `TauCeti.Fuchsian.simpleSelbergZeta`, `TauCeti.Fuchsian.selbergZeta_eq_of_differentiable`, `TauCeti.Fuchsian.multipliable_selbergEulerProduct_inner`, `TauCeti.Fuchsian.multipliable_selbergEulerProduct`, `TauCeti.Fuchsian.multipliable_simpleEulerProduct`, `TauCeti.Fuchsian.selbergEulerProduct_ne_zero`, `TauCeti.Fuchsian.simpleEulerProduct_ne_zero`, `TauCeti.Fuchsian.selbergEulerProduct_real_lt_one`, `TauCeti.Fuchsian.selbergEulerProduct_real_ne_one`, `TauCeti.Fuchsian.selbergEulerProduct_add_one_div`.
- **Base cases and hypothesis-sharpness counterexamples**: `TauCeti.Fuchsian.nonempty_primitiveGeodesic_hyperbolicSurfaceGroup`, `TauCeti.Fuchsian.not_isCocompactTorsionFree_bot`, `TauCeti.Fuchsian.instIsEmptyPrimitiveGeodesicBot`, `TauCeti.Fuchsian.selbergEulerProduct_bot`, `TauCeti.Fuchsian.selbergZeta_bot`, `TauCeti.Fuchsian.analyticOrderAt_selbergZeta_bot_one_ne_one`, `TauCeti.Fuchsian.ellipticRotationGroup`, `TauCeti.Fuchsian.instDiscreteTopologyEllipticRotationGroup`, `TauCeti.Fuchsian.not_isCancelSMul_ellipticRotationGroup`, `TauCeti.Fuchsian.not_isCocompactTorsionFree_ellipticRotationGroup`, `TauCeti.Fuchsian.cyclicHyperbolicGroup`, `TauCeti.Fuchsian.instDiscreteTopologyCyclicHyperbolicGroup`, `TauCeti.Fuchsian.instIsCancelSMulCyclicHyperbolicGroup`, `TauCeti.Fuchsian.nonempty_primitiveGeodesic_cyclicHyperbolicGroup`, `TauCeti.Fuchsian.not_isCocompactTorsionFree_cyclicHyperbolicGroup`.

**Sources**: [Iwaniec 2002](https://doi.org/10.1090/gsm/053), *Spectral Methods of Automorphic Forms*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Selberg 1956](https://doi.org/10.18311/jims/1956/16985), *Harmonic Analysis and Discontinuous Groups in Weakly Symmetric Riemannian Spaces With Applications to Dirichlet Series*; [McKean 1972](https://doi.org/10.1002/cpa.3160250302), *Selberg's trace formula as applied to a compact Riemann surface*


