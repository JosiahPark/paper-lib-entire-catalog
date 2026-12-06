# Quandle Cohomology

Area `PaperLib.KnotTheory.QuandleCohomology` of DeepMind's PaperLib: 3 modules, 109 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KasteleynDimer` | 23 | Kasteleyn Dimer Signings and Boolean Crossing-Lift Matrices |
| `Quandle` | 40 | Quandle Two-Term Cohomology, Subcomplex Comparison, and Shadow 2-Cocycles |
| `Rack` | 46 | Right Rack Modules, Pre-Simplicial Differentials, and Two-Term Rack Cohomology |

### Kasteleyn Dimer Signings and Boolean Crossing-Lift Matrices

`PaperLib.KnotTheory.QuandleCohomology.KasteleynDimer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/QuandleCohomology/KasteleynDimer.lean) · 23 public theorems · 5 definitions · 226 lines

This module develops Cohen--Dasbach--Russell Kasteleyn dimer signings converting matrix permanents to determinants on relation-supported state matrices over canonical `Mathlib` `Matrix` carriers, together with multilinear permanent, determinant, and scaled Kasteleyn row-summation identities over boolean crossing-lift states.

**Main declarations**

- `Matrix.permanent_eq_sum_perm_row`, `Matrix.det_eq_sum_perm_row`, `Matrix.hadamardKasteleyn`, `Matrix.IsSupportedOn`, `Matrix.IsKasteleynDimerSigning`, `Matrix.kasteleynHopfSign`, `Matrix.crossingLiftMatrix`, `Matrix.sum_permanent_crossingLiftMatrix`, `Matrix.sum_det_crossingLiftMatrix`, `Matrix.pow_mul_sum_permanent_crossingLiftMatrix_eq_mul_det`.

**Literature-linked results**

- *theorem, exact match* — Cohen–Dasbach–Russell Kasteleyn permanent-to-determinant identities and scaled boolean crossing-lift state-sum formula. (4 declarations; Cohen, Dasbach & Russell 2014; Kasteleyn 1961)

**Sources**: [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Cohen, Dasbach & Russell 2014](https://doi.org/10.4064/fm225-1-4), *A twisted dimer model for knots*


### Quandle Two-Term Cohomology, Subcomplex Comparison, and Shadow 2-Cocycles

`PaperLib.KnotTheory.QuandleCohomology.Quandle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/QuandleCohomology/Quandle.lean) · 40 public theorems · 16 definitions · 613 lines

This module develops the quandle cochain subcomplex $C^\bullet_{\mathrm{Q}}(M, Q, A)$ inside rack cochains, stability under left, right, and two-term differentials, two-term distributive quandle cohomology $H^k_{\alpha_l, \alpha_r}(M, Q, A)$, low-degree subcomplex comparison theorems ($k = 0, 1, 2$), the six-term shadow $2$-cocycle bridge, the Carter--Kamada--Saito shadow $2$-cocycle on $R_3 = \mathrm{Dihedral}\,3$, and nontriviality of $H^2_{1, 1}(R_3, R_3, \mathbb{Z}/3\mathbb{Z})$ and $H^1_{1, -1}(R_3, R_3, \mathbb{Z})$.

**Main declarations**

- `Quandle.cochainSubmodule`, `Quandle.diffRight_mem_cochainSubmodule`, `Quandle.diffLeft_mem_cochainSubmodule`, `Quandle.twoTermDiff_mem_cochainSubmodule`, `Quandle.twoTermDiff`, `Quandle.twoTermDiff_comp_twoTermDiff`, `Quandle.twoTermCocycleSubmodule`, `Quandle.twoTermCoboundarySubmodule`, `Quandle.TwoTermCohomology`, `Quandle.twoTermCohomologyMk`, `Quandle.toRackCocycle`, `Quandle.toRackCohomology`, `Quandle.toRackCohomologyZeroEquiv`, `Quandle.toRackCohomologyOneEquiv`, `Quandle.injective_toRackCohomology_two`, `Quandle.not_surjective_toRackCohomology_two_same`.
- `Rack.IsShadowTwoCocycle`, `Rack.ofShadowTwoCochain`, `Rack.toShadowTwoCochain`, `Rack.isShadowTwoCocycle_iff_mem_cochainSubmodule_and_ker`, `Quandle.mem_cochainSubmodule_and_ker_twoTermDiff_iff_isShadowTwoCocycle`, `Quandle.cksShadowCocycle`, `Quandle.isShadowTwoCocycle_cksShadowCocycle`, `Quandle.instNontrivialTwoTermCohomologyCKS`, `Quandle.instNontrivialTwoTermCohomologyPosDihedralThree`, `Quandle.nontrivial_twoTermCohomology_pos_dihedral_three`.

**Literature-linked results**

- *theorem, exact match* — Cochain complex identity d^2 = 0 and low-degree subcomplex comparison between quandle and rack two-term cohomology (bijective in degrees 0, 1; injective and non-surjective in degree 2). (5 declarations; Carter, Jelsovsky, Kamada et al. 2003; Przytycki 2011)
- *theorem, exact match* — Equivalence between shadow 2-cocycles and quandle 2-cocycles and nontriviality of H^2(R_3, R_3, ℤ/3ℤ) witnessed by the CKS shadow cocycle. (3 declarations; Carter, Kamada & Saito 2001)

**Sources**: [Carter, Jelsovsky, Kamada et al. 2003](https://doi.org/10.1090/s0002-9947-03-03046-0), *Quandle cohomology and state-sum invariants of knotted curves and surfaces*; [Przytycki 2011](https://doi.org/10.1515/dema-2013-0337), *Distributivity versus associativity in the homology theory of algebraic structures*; [Carter, Kamada & Saito 2001](https://doi.org/10.1142/s0218216501000901), *Geometric interpretations of quandle homology*


### Right Rack Modules, Pre-Simplicial Differentials, and Two-Term Rack Cohomology

`PaperLib.KnotTheory.QuandleCohomology.Rack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/QuandleCohomology/Rack.lean) · 46 public theorems · 18 definitions · 560 lines

This module develops right modules over racks, pre-simplicial left and right face operators, anti-commuting left and right rack differentials, degenerate tuples, and two-term distributive rack cohomology $R$-modules $H^{k,\mathrm{R}}_{\alpha_l, \alpha_r}(M, Q, A)$ on canonical `Mathlib` carriers (`Shelf`, `Rack`, `Quandle.Dihedral`, `Submodule`, `HasQuotient`).

**Main declarations**

- `Rack.RightModule`, `Rack.RightModule.actRightEquiv`, `Rack.RightModule.trivial`, `Rack.instRightModuleSelf`, `Rack.instRightModulePUnit`, `Rack.Cochain`, `Rack.faceRight`, `Rack.faceLeft`, `Rack.diffRight`, `Rack.diffLeft`, `Rack.twoTermDiff`, `Rack.IsDegenerateTuple`, `Rack.twoTermCocycleSubmodule`, `Rack.twoTermCoboundarySubmodule`, `Rack.twoTermCoboundaryInCocycle`, `Rack.TwoTermCohomology`, `Rack.twoTermCohomologyMk`.
- `Rack.faceRight_faceRight`, `Rack.faceLeft_faceLeft`, `Rack.faceRight_faceLeft`, `Rack.faceRight_faceLeft_succ`, `Rack.diffRight_comp_diffRight`, `Rack.diffLeft_comp_diffLeft`, `Rack.diffLeft_comp_diffRight_add_diffRight_comp_diffLeft`, `Rack.twoTermDiff_comp_twoTermDiff`, `Rack.diffRight_dihedral_three_ne_zero`, `Rack.diffLeft_dihedral_three_ne_zero`, `Rack.twoTermDiff_one_one_dihedral_three_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Pre-simplicial face identities, anti-commutation of left and right rack differentials, and d_{α_l, α_r}^2 = 0 for two-term rack cohomology. (8 declarations; Przytycki 2011; Etingof & Graña 2003)

**Sources**: [Fenn, Rourke & Sanderson 1995](https://doi.org/10.1007/bf00872903), *Trunks and classifying spaces*; [Przytycki 2011](https://doi.org/10.1515/dema-2013-0337), *Distributivity versus associativity in the homology theory of algebraic structures*; [Etingof & Graña 2003](https://doi.org/10.1016/s0022-4049(02)00159-7), *On rack cohomology*; [Carter, Jelsovsky, Kamada et al. 2003](https://doi.org/10.1090/s0002-9947-03-03046-0), *Quandle cohomology and state-sum invariants of knotted curves and surfaces*


