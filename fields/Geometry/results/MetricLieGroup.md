# Metric Lie Group

Area `PaperLib.Geometry.MetricLieGroup` of DeepMind's PaperLib: 15 modules, 1,047 public theorems, 210 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BianchiClassification` | 44 | Bianchi Classification of 3D Unimodular Real Lie Algebras and Milnor-Basis Derivations |
| `BottConnection` | 109 | Algebraic Bott Connection, Star-Ricci Curvature, and Solitons on Metric Lie Algebras |
| `ExteriorCurvature` | 31 | Exterior Curvature Endomorphism, Weyl/Cotton Tensors, and Left-Invariant Bridges |
| `IndexOfSymmetry` | 55 | Index of symmetry on Riemannian manifolds and metric Lie groups |
| `Kahler` | 75 | Kähler Metric Lie Algebras, Complex-Linear Normal Forms, and Nilpotent Rigidity |
| `LeftTrivialization` | 77 | Left-Trivialized Covariant Calculus, Higher Variations, and Equivariant Potentials |
| `MetricFlow` | 98 | Metric-Form Curvature, Geometric Metric Flows, Bracket Flows, and Algebraic Solitons |
| `Milnor` | 101 | Metric Lie Algebras, Left-Invariant Curvature, and Milnor's 3D Unimodular Structure Theorem |
| `NonUnimodular` | 73 | Three-Dimensional Non-Unimodular Metric Lie Algebras and the Meeks--Pérez Normal Form |
| `QuadraticCurvature` | 91 | Quadratic Riemann Curvature, Einstein Tensor, and 3D Milnor-Basis Formulas |
| `SemidirectProduct` | 138 | Three-dimensional semidirect-product metric Lie groups `ℝ² ⋊_A ℝ` |
| `SolvableIntegration` | 5 | Global Lie Group Integration into Solvable Semidirect Products `E' ⋊_A ℝ` |
| `SolvableSemidirect` | 102 | Solvable semidirect-product Lie groups `E ⋊_A ℝ` |
| `SzaboDecomposition` | 23 | Szabó $Z$-Decomposition and Local-Symmetry Splitting Equivalence |
| `VDecomposition` | 25 | Szabó $V$-Decomposition and Second-Bianchi Covariant Derivative Relations |

### Bianchi Classification of 3D Unimodular Real Lie Algebras and Milnor-Basis Derivations

`PaperLib.Geometry.MetricLieGroup.BianchiClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/BianchiClassification.lean) · 44 public theorems · 10 definitions · 955 lines

Complete Lie-algebra isomorphism classification of three-dimensional unimodular real Lie algebras into the six Bianchi--Milnor classes ($\mathbb{R}^3$, $\mathfrak{heis}_3$, $\mathfrak{e}(2)$, $\mathfrak{e}(1, 1)$, $\mathfrak{sl}(2, \mathbb{R})$, and $\mathfrak{su}(2)$), explicit Killing form and derived-ideal invariants on `LieAlgebra.Milnor3`, and diagonal Lie derivations and automorphisms in a Milnor basis.

**Main declarations**

- `LieAlgebra.UnimodularBianchiType`, `LieAlgebra.bianchiType`, `LieAlgebra.stdBianchiCoeffs`, `LieAlgebra.bianchiType_stdBianchiCoeffs`, `LieAlgebra.bianchiType_neg`, `LieAlgebra.bianchiType_comp_equiv`, `LieAlgebra.bianchiType_smul`, `LieAlgebra.bianchiType_eq_*_iff`.
- `LieAlgebra.IsMilnorBasis.toMilnor3LieEquiv`, `LieAlgebra.IsMilnorBasis.toMilnor3LinearIsometryEquiv`.
- `LieAlgebra.Milnor3.killingForm_apply`, `LieAlgebra.Milnor3.killingForm_orthonormalBasis_{eq_zero_of_ne,zero,one,two}`, `LieAlgebra.Milnor3.finrank_derivedSeries_one`.
- `LieAlgebra.Milnor3.nonempty_lieEquiv_stdBianchiCoeffs`, `LieAlgebra.Milnor3.nonempty_lieEquiv_iff`, `LieAlgebra.IsMilnorBasis.nonempty_lieEquiv_iff`.
- `LieAlgebra.IsMilnorBasis.lieDerivation_diag_relation`, `LieAlgebra.IsMilnorBasis.diagLieDerivation`, `LieAlgebra.IsMilnorBasis.diagLieEquiv`, `LieAlgebra.IsMilnorBasis.expDiagLieEquiv`.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Ellis & MacCallum 1969](https://doi.org/10.1007/bf01645908), *A class of homogeneous cosmological models*


### Algebraic Bott Connection, Star-Ricci Curvature, and Solitons on Metric Lie Algebras

`PaperLib.Geometry.MetricLieGroup.BottConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/BottConnection.lean) · 109 public theorems · 19 definitions · 1,247 lines

Algebraic pseudo-Riemannian Levi-Civita and Bott connections on finite-dimensional real Lie algebras, general algebraic connection curvature, star-Ricci contractions and metric operators for pointwise almost contact structures, algebraic and symmetric affine star-Ricci soliton equations, left-invariant exterior differentials and contact/Reeb criteria, universal 3D Lorentzian adapted-basis formulas (including universal steadiness of Bott affine star-Ricci solitons), and nontrivial positive and negative witnesses on `LieAlgebra.Milnor3`.

**Main declarations**

- `LieAlgebra.pseudoLeviCivita`, `apply_pseudoLeviCivita`, `two_mul_apply_pseudoLeviCivita`, `eq_pseudoLeviCivita_iff`, `pseudoLeviCivita_sub_swap`, `apply_pseudoLeviCivita_add`, `eq_pseudoLeviCivita_of_torsionFree_of_metricCompatible`.
- `LieAlgebra.bottConn`, `bottConn_horiz_horiz`, `bottConn_vert_horiz`, `bottConn_horiz_vert`, `bottConn_vert_vert`, `almostContactBottConn`, `η_almostContactBottConn_ξ`.
- `LieAlgebra.connCurvature`, `starRicci`, `starRicci_eq_sum_pseudoOrthonormal`, `starRicciOp`, `starRicciOp_selfAdjoint_iff`, `symmBilin`, `connLieDeriv`, `IsAlgStarRicciSoliton`, `isAlgStarRicciSoliton_iff_derivation`, `IsSelfAdjointAlgStarRicciSoliton`, `IsSymmAffineStarRicciSoliton`, `chevalleyExtDeriv`, `etaWedgeDEta`, `IsReebVector`, `IsLorentzianContactMetric`.
- `LieAlgebra.IsLorentzianAdaptedBasis`, `starRicciTau`, `leibniz_iff_basis3`, `isSymmAffineStarRicciSoliton_iff_basis_le`, `isSymmAffineStarRicciSoliton_iff_basis3`, `IsLorentzianAdaptedBasis.{starRicci_basis_eq,starRicciOp_basis_zero,starRicciOp_basis_one, starRicciOp_basis_two,starRicci_isSymm_iff,η_almostContactBottConn_e2, eq_zero_of_isSymmAffineStarRicciSoliton_bott,etaWedgeDEta_basis,isReebVector_iff}`.
- Witnesses on `LieAlgebra.Milnor3`: `milnor3LorentzBilin`, `milnor3AlmostContact`, `isLorentzianAdaptedBasis_milnor3`, `not_isLorentzianAdaptedBasis_neg_milnor3`, `isSymmAffineStarRicciSoliton_abelian_zero`, `not_isSymmAffineStarRicciSoliton_abelian_one`, `etaWedgeDEta_heisenberg`, `isReebVector_heisenberg`, `not_isReebVector_heisenberg_perturbed`, `isLorentzianContactMetric_heisenberg_one`, `not_isLorentzianContactMetric_heisenberg_zero`, `isSelfAdjointAlgStarRicciSoliton_heisenberg_bott_zero`, `not_isAlgStarRicciSoliton_heisenberg_bott_one`, `starRicci_heisenberg_leviCivita_zero_zero`.

**Sources**: [Blair 2010](https://doi.org/10.1007/978-0-8176-4959-3), *Riemannian Geometry of Contact and Symplectic Manifolds*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Kaimakamis & Panagiotidou 2014](https://doi.org/10.1016/j.geomphys.2014.09.004), **-Ricci solitons of real hypersurfaces in non-flat complex space forms*


### Exterior Curvature Endomorphism, Weyl/Cotton Tensors, and Left-Invariant Bridges

`PaperLib.Geometry.MetricLieGroup.ExteriorCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/ExteriorCurvature.lean) · 31 public theorems · 14 definitions · 974 lines

Flags: 2 formalization caveats

Algebraic curvature endomorphism $\overline{R} \in \mathrm{End}(\Lambda^2 L)$, bivector skew-adjoint endomorphisms $\widetilde{h} \in \mathrm{End}(L)$, algebraic Schouten, Weyl, and Cotton tensors, algebraic second Bianchi identity, Gladunova--Rodionov--Slavskii diagonalization under vanishing Weyl tensor, and bridges to left-invariant Riemannian metrics in `TauCeti`.

**Main declarations**

- `LieAlgebra.bivectorEndo`, `LieAlgebra.bivectorEndo_def`, `LieAlgebra.bivectorEndo_ιMulti`, `LieAlgebra.inner_bivectorEndo_ιMulti`, `LieAlgebra.inner_bivectorEndo_add`, `LieAlgebra.bivectorEndo_injective`.
- `LieAlgebra.metricCurvatureOp`, `LieAlgebra.metricCurvatureOp_def`, `LieAlgebra.inner_metricCurvatureOp_ιMulti`, `LieAlgebra.metricCurvatureOp_eq_iff`, `LieAlgebra.isSymmetric_metricCurvatureOp`, `LieAlgebra.bivectorEndo_metricCurvatureOp_ιMulti`.
- `LieAlgebra.metricSchouten`, `LieAlgebra.metricWeyl`, `LieAlgebra.derivMetricRicci`, `LieAlgebra.derivMetricSchouten`, `LieAlgebra.metricCotton`, `LieAlgebra.derivMetricCurvature`, `LieAlgebra.HasParallelMetricCurvature`, `LieAlgebra.metric_secondBianchi`, `LieAlgebra.metricCurvatureOp_exteriorPower_of_metricWeyl_eq_zero`.
- `CovariantDerivative.HasHarmonicWeyl`, `CovariantDerivative.hasHarmonicWeyl_iff_cottonTensor_eq_zero_of_finrank_eq_four`.
- `CovariantDerivative.IsLeviCivitaConnection`: `curvatureEndomorphism_mulInvariantVectorField_eq`, `derivCurvatureTensor_mulInvariantVectorField_eq`, `hasParallelCurvature_iff_hasParallelMetricCurvature`, `weylTensor_mulInvariantVectorField_eq_metricWeyl`, `cottonTensor_mulInvariantVectorField_eq_metricCotton`, `hasHarmonicWeyl_iff_metricCotton_eq_zero_of_finrank_eq_four`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Gladunova & Slavskiĭ 2013](https://doi.org/10.3103/s1055134413010033), *Harmonicity of the Weyl tensor of left-invariant Riemannian metrics on four-dimensional unimodular Lie groups*; [Klepikov & Rodionov 2017](https://doi.org/10.1134/s1064562417010197), *Algebraic Ricci solitons on metric Lie groups with zero Schouten–Weyl tensor*


### Index of symmetry on Riemannian manifolds and metric Lie groups

`PaperLib.Geometry.MetricLieGroup.IndexOfSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/IndexOfSymmetry.lean) · 55 public theorems · 9 definitions · 918 lines

A smooth vector field $X$ on a Riemannian manifold $(M, g)$ is *parallel at* $p \in M$ if $(\nabla_u X)_p = 0$ for all $u \in T_p M$. The *symmetry subspace* at $p$ is $\mathfrak{s}(p) = \{X(p) : X \text{ is Killing and parallel at } p\} \subseteq T_p M$, with dimension the *index of symmetry* $i_{\mathfrak{s}}(M, p) = \dim \mathfrak{s}(p)$. On a Lie group $G$ with a left-invariant metric, $i_{\mathfrak{s}}(G, g) = i_{\mathfrak{s}}(G, 1)$ is constant, and right-invariant fields yield $\mathfrak{s}_R(G) \subseteq \mathfrak{s}(1)$ and the *subindex of symmetry* $\dim \mathfrak{s}_R(G) \le i_{\mathfrak{s}}(G, 1)$. We also prove completeness of Killing fields, the smooth one-parameter subgroup correspondence for $\mathrm{Isom}(M, g)$, fixed-point Ricci invariance, and concrete witnesses.

**Main declarations**

- `MetricLieGroup.IsParallelAt`, `MetricLieGroup.isParallelAt_iff_forall_vectorField`
- `MetricLieGroup.symmetrySubspace`, `MetricLieGroup.indexOfSymmetry`, `MetricLieGroup.symmetrySubspace_map`, `MetricLieGroup.indexOfSymmetry_map_eq`
- `MetricLieGroup.indexOfSymmetry_eq_one`, `MetricLieGroup.rightInvariantSymmetrySubspace`, `MetricLieGroup.subindexOfSymmetry`, `MetricLieGroup.mem_rightInvariantSymmetrySubspace_iff_lie`
- `MetricLieGroup.isCompleteVectorField_of_isKillingField`, `MetricLieGroup.isCompleteVectorField_of_isKillingField_of_leftInvariant`
- `MetricLieGroup.IsSmoothOneParamIsom`, `MetricLieGroup.generatorOfOneParamIsom`, `MetricLieGroup.isKillingField_generatorOfOneParamIsom`, `MetricLieGroup.isSmoothOneParamIsom_flowRiemannianIsometryHom`
- `MetricLieGroup.indexOfSymmetry_euclideanSpace_fin_three`, `MetricLieGroup.subindexOfSymmetry_semidirectZero`, `MetricLieGroup.subindexOfSymmetry_semidirectSol`

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Olmos, Reggiani & Tamaru 2014](https://doi.org/10.1007/s00209-013-1268-0), *The index of symmetry of compact naturally reductive spaces*; [Reggiani 2009](https://doi.org/10.1007/s10455-009-9190-8), *On the affine group of a normal homogeneous manifold*; [Berndt, Olmos & Reggiani 2016](https://doi.org/10.4171/jems/664), *Compact homogeneous Riemannian manifolds with low coindex of symmetry*


### Kähler Metric Lie Algebras, Complex-Linear Normal Forms, and Nilpotent Rigidity

`PaperLib.Geometry.MetricLieGroup.Kahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/Kahler.lean) · 75 public theorems · 22 definitions · 1,413 lines

Linear-algebraic and Riemannian curvature theory of finite-dimensional real Kähler metric Lie algebras, together with complex-linear normal forms for skew-symmetric and shifted-skew endomorphisms and the Hano–Benson–Gordon rigidity theorem, all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.InnerProductSpace.exists_orthonormalBasis_complex_skew` and `PaperLib.InnerProductSpace.exists_orthonormalBasis_complex_skew_adjoint`: orthonormal normal form $(e_1, J e_1, \dots, e_n, J e_n)$ diagonalizing $J S$ when $[J, S] = 0$ and $S + S^t = 0$.
- `PaperLib.InnerProductSpace.exists_orthonormalBasis_complex_shifted_skew` and `PaperLib.InnerProductSpace.exists_orthonormalBasis_complex_shifted_skew_adjoint`: shifted normal form for arbitrary $c \in \mathbb{R}$ when $[J, D] = 0$ and $D + D^t = 2c\,\mathrm{Id}_V$.
- `PaperLib.LieAlgebra.IsKahlerLieAlgebra`, `PaperLib.LieAlgebra.isKahlerLieAlgebra_iff`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.inner_left`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.of_linearIsometryEquiv`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.exists_finrank_eq_two_mul`: definition and algebraic API of Kähler metric Lie algebras.
- `PaperLib.LieAlgebra.IsUnimodular.sum_metricLeviCivita_self_eq_zero`, `PaperLib.LieAlgebra.IsUnimodular.four_mul_metricRicci_self_eq`, `PaperLib.LieAlgebra.IsUnimodular.metricRicci_self_eq_of_mem_center`, `PaperLib.LieAlgebra.IsUnimodular.metricRicci_self_nonneg_of_mem_center`: Milnor's divergence and Ricci identity on unimodular metric Lie algebras, and nonnegativity along the center.
- `PaperLib.LieAlgebra.IsKahlerLieAlgebra.inner_lie_apply_center_eq_zero`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.metricCurvature_map_map`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.metricRicci_map_map`, `PaperLib.LieAlgebra.IsKahlerLieAlgebra.isLieAbelian_of_isNilpotent`: Kähler curvature/center symmetries and the **Hano–Benson–Gordon theorem** that every nilpotent Kähler metric Lie algebra is abelian.
- `PaperLib.LieAlgebra.Affine2Kahler`, `PaperLib.LieAlgebra.Abelian2Kahler`, `PaperLib.LieAlgebra.HeisenbergProdReal`: positive 2D Kähler witnesses (non-abelian solvable and abelian) and the 4D nilpotent almost complex non-Kähler witness $\mathfrak{h}_3 \oplus \mathbb{R}$ admitting no Kähler structure for any inner product.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Hano 1957](https://doi.org/10.2307/2372440), *On Kaehlerian Homogeneous Spaces of Unimodular Lie Groups*; [Benson & Gordon 1988](https://doi.org/10.1016/0040-9383(88)90029-8), *Kähler and symplectic structures on nilmanifolds*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Left-Trivialized Covariant Calculus, Higher Variations, and Equivariant Potentials

`PaperLib.Geometry.MetricLieGroup.LeftTrivialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/LeftTrivialization.lean) · 77 public theorems · 12 definitions · 1,071 lines

Left-trivialized Riemannian calculus along curves in finite-dimensional real metric Lie groups:

1. Adjoint-transpose $\mathrm{ad}_X^*$, Koszul decomposition, bi-invariant reductions, and pointwise curve lifts preserving `ContDiff` / `ContDiffOn`.
2. Left-trivialized velocities and fields, $D_t(g\eta) = g(\dot{\eta} + \nabla^{\mathfrak{g}}_\xi\eta)$, iterated derivatives $D_t\dot{g}$, $D_t^2\dot{g}$, $D_t^3\dot{g}$, curvature along curves, and the bi-invariant cubic reduction $\dddot{\xi} + [\xi, \ddot{\xi}]$.
3. Relative kinematics for $h = g_1^{-1} g_2$, left-invariant distance, equivariant partial gradients, and concrete witnesses on `LieAlgebra.Milnor3`.

**Main declarations**

- `LieAlgebra.adAdjoint`, `metricLeviCivita_eq_half_lie_sub_adAdjoint`, `eulerArnoldDrift_eq_neg_adAdjoint_self`, `metricLeviCivita_eq_half_lie_of_lieInvariant`, `metricCurvature_eq_neg_quarter_lie_of_lieInvariant`, `covDerivLieCurveWithin`, `covDerivLieCurve`, `biInvariant_cubic_operator_eq`.
- `TauCeti.Manifold.leftTrivializedVelocityWithin`, `leftTrivializedVelocity`, `leftTrivializedField`, `leftInvariantFieldAlongCurve`, `leftTrivializedCovDerivWithin`, `leftTrivializedCovDeriv`, `curveVelocityWithin_inv_mul`, `curveVelocity_inv_mul`.
- `CovariantDerivative.IsLeviCivitaConnection.alongCurveWithin_leftInvariantFieldAlongCurve`, `leftTrivialized_alongCurve`, `acceleration_eq_mulInvariantVectorField`, `iteratedCovDeriv_{two,three}_eq_mulInvariantVectorField`, `curvatureTensor_acceleration_curveVelocity`, `biInvariant_cubic_eulerLagrange_eq`.
- `TauCeti.{riemannianEDist,edist,dist}_mul_left`, `TauCeti.Manifold.mfderiv_mul_left_mgradient`, `mgradient_fst_mul_left_invariant`, `mfderiv_inv_mul_mgradient_fst`, `dist_sq_potential_diag_left_invariant`, `dist_sq_potential_symm`.
- Witnesses: `LieAlgebra.Milnor3.so3_lieInvariant_inner` through `not_lieInvariant_inner_two_one_one`.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Duistermaat & Kolk 2000](https://doi.org/10.1007/978-3-642-56936-4), *Lie Groups*; [Arnold 1966](https://doi.org/10.5802/aif.233), *Sur la géométrie différentielle des groupes de Lie de dimension infinie et ses applications à l'hydrodynamique des fluides parfaits*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Metric-Form Curvature, Geometric Metric Flows, Bracket Flows, and Algebraic Solitons

`PaperLib.Geometry.MetricLieGroup.MetricFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/MetricFlow.lean) · 98 public theorems · 22 definitions · 1,356 lines

Flags: 1 formalization caveat

Reusable algebraic Riemannian geometry for varying inner-product forms on a finite-dimensional real Lie algebra, geometric metric flows $\frac{d}{dt} g(t) = Q(g(t))$, moving-frame bracket-flow ODEs for diagonal metrics on three-dimensional unimodular Lie algebras, and Lafuente--Lauret characterizations of algebraic solitons.

**Main declarations**

- `LieAlgebra.WithMetricForm`, `LieAlgebra.toWithMetricForm`, `LieAlgebra.ofWithMetricForm`, `LieAlgebra.withMetricFormEquiv`, `LieAlgebra.withMetricForm_inner`.
- `LieAlgebra.ricciOfForm`, `LieAlgebra.quadRiemannOfForm`, `LieAlgebra.einsteinOfForm`, `LieAlgebra.scalarCurvOfForm`, `LieAlgebra.sectionalNumOfForm`, `LieAlgebra.areaFormOfForm`, `LieAlgebra.sectionalCurvOfForm`, together with bridges to `innerₗ`, symmetry, `pullbackBilin` equivariance, and homothetic scaling (`*_smul`).
- `LieAlgebra.pullbackBilin`, `LieAlgebra.IsAutomorphismEquivariant`, `LieAlgebra.IsMetricFlowOn`, `LieAlgebra.IsSteadyAlgebraicSoliton`, `LieAlgebra.isSteadyAlgebraicSoliton_iff`, `LieAlgebra.IsAlgebraicSolitonDeriv`, `LieAlgebra.isAlgebraicSolitonDeriv_iff`, `LieAlgebra.IsSteadyAlgebraicSoliton.isAlgebraicSolitonDeriv_zero`.
- `LieAlgebra.diagBilin`, `LieAlgebra.isInnerProductForm_diagBilin_iff`, `LieAlgebra.movingMilnorConst`, `LieAlgebra.movingFrame`, `LieAlgebra.isMilnorBasis_movingFrame`, `LieAlgebra.isMetricFlowOn_diagBilin_iff`, `LieAlgebra.hasDerivAt_movingMilnorConst_of_isMetricFlowOn`, `LieAlgebra.IsMilnorBasis.pullbackBilin_expDiagLieEquiv`, `LieAlgebra.IsMilnorBasis.isMetricFlowOn_expDiagLieEquiv`.
- `LieAlgebra.IsMilnorBasis.isAlgebraicSolitonDeriv_milnor_iff`, `LieAlgebra.IsMilnorBasis.steadyAlgebraicSoliton_milnor_tfae`, `LieAlgebra.exists_isSteadyAlgebraicSoliton`, `LieAlgebra.exists_not_isSteadyAlgebraicSoliton`, `LieAlgebra.exists_isAlgebraicSolitonDeriv`, `LieAlgebra.exists_not_isAlgebraicSolitonDeriv`, `LieAlgebra.exists_not_isAutomorphismEquivariant`, `LieAlgebra.exists_not_isMetricFlowOn`.

**Sources**: [Chow & Knopf 2004](https://doi.org/10.1090/surv/110), *The Ricci Flow: An Introduction*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Lauret 2001](https://doi.org/10.1007/pl00004456), *Ricci soliton homogeneous nilmanifolds*; [Lauret 2011](https://doi.org/10.4310/cag.2011.v19.n5.a1), *The Ricci flow for simply connected nilmanifolds*; [Lafuente & Lauret 2014](https://doi.org/10.4310/jdg/1406552252), *Structure of homogeneous Ricci solitons and the Alekseevskii conjecture*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Metric Lie Algebras, Left-Invariant Curvature, and Milnor's 3D Unimodular Structure Theorem

`PaperLib.Geometry.MetricLieGroup.Milnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/Milnor.lean) · 101 public theorems · 20 definitions · 1,460 lines

Algebraic Riemannian geometry of finite-dimensional real metric Lie algebras, bridge to left-invariant Riemannian metrics in `TauCeti`, and Milnor's structure theorem for 3D unimodular metric Lie algebras. We build on `PaperLib.NormedLieRing` via `LieAlgebra.InnerProductLieAlgebra` to prevent typeclass diamonds between `NormedAddCommGroup`/`InnerProductSpace` and `LieRing`/`LieAlgebra`.

**Main declarations**

- `LieAlgebra.InnerProductLieAlgebra`, `LieAlgebra.metricLeviCivita`, `LieAlgebra.inner_metricLeviCivita`, `LieAlgebra.metricLeviCivita_sub_swap`, `LieAlgebra.inner_metricLeviCivita_add`, `LieAlgebra.eq_metricLeviCivita_iff`, `LieAlgebra.map_metricLeviCivita`.
- `LieAlgebra.eulerArnoldDrift`, `LieAlgebra.inner_eulerArnoldDrift`, `LieAlgebra.norm_sq_eq_of_hasDerivAt_neg_eulerArnoldDrift`, `LieAlgebra.norm_eq_of_hasDerivAt_neg_eulerArnoldDrift`.
- `LieAlgebra.metricCurvature`, `LieAlgebra.metricCurvature_cyclic_eq_zero`, `LieAlgebra.inner_metricCurvature_swap_pairs`, `LieAlgebra.metricSectionalNum`, `LieAlgebra.metricRicci`, `LieAlgebra.metricRicci_symm`.
- `CovariantDerivative.IsLeviCivitaConnection.apply_mulInvariantVectorField_eq_metricLeviCivita`, `curvatureOperator_mulInvariantVectorField_eq_metricCurvature`, `curvatureTensor_mulInvariantVectorField_eq_metricCurvature`, `ricciTensor_mulInvariantVectorField_eq_metricRicci`.
- `LieAlgebra.IsMilnorBasis`, `LieAlgebra.exists_isMilnorBasis_of_isUnimodular`, `LieAlgebra.milnorMu`, `LieAlgebra.IsMilnorBasis.metricLeviCivita_zero_one`, `LieAlgebra.IsMilnorBasis.metricSectionalNum_zero_one`, `LieAlgebra.IsMilnorBasis.metricRicci_zero_zero`, `LieAlgebra.IsMilnorBasis.hasDerivAt_neg_eulerArnoldDrift_iff`.
- `LieAlgebra.Milnor3`, `LieAlgebra.Milnor3.isMilnorBasis`, `LieAlgebra.AffineLineProdReal`, `LieAlgebra.AffineLineProdReal.not_isUnimodular`.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Arnold 1966](https://doi.org/10.5802/aif.233), *Sur la géométrie différentielle des groupes de Lie de dimension infinie et ses applications à l'hydrodynamique des fluides parfaits*


### Three-Dimensional Non-Unimodular Metric Lie Algebras and the Meeks--Pérez Normal Form

`PaperLib.Geometry.MetricLieGroup.NonUnimodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/NonUnimodular.lean) · 73 public theorems · 11 definitions · 1,415 lines

Structure theory, complete Lie-algebra isomorphism classification, exact algebraic Levi-Civita connection, curvature tensors, and Euler--Arnold geodesic equations for three-dimensional non-unimodular metric Lie algebras in the Meeks--Pérez normal form.

**Main declarations**

- `LieAlgebra.meeksPerezMatrix`, `LieAlgebra.meeksPerezMatrix_trace`, `LieAlgebra.meeksPerezMatrix_det`, `LieAlgebra.meeksPerezMatrix_eq_one_iff`.
- `LieAlgebra.IsMeeksPerezBasis`, `LieAlgebra.isMeeksPerezBasis_iff`, `LieAlgebra.IsMeeksPerezBasis.traceAd_zero`, `LieAlgebra.IsMeeksPerezBasis.traceAd_one`, `LieAlgebra.IsMeeksPerezBasis.traceAd_two`, `LieAlgebra.IsMeeksPerezBasis.not_isUnimodular`.
- `LieAlgebra.finrank_ker_traceAd_eq_two`, `LieAlgebra.isLieAbelian_ker_traceAd`, `LieAlgebra.exists_isMeeksPerezBasis_of_not_isUnimodular`, `LieAlgebra.exists_isMeeksPerezBasis_of_norm_traceAd_eq_two`.
- `LieAlgebra.IsMeeksPerezBasis.metricLeviCivita_zero_zero` through `LieAlgebra.IsMeeksPerezBasis.metricLeviCivita_two_two`, `LieAlgebra.IsMeeksPerezBasis.metricSectionalNum_zero_one`, `LieAlgebra.IsMeeksPerezBasis.metricSectionalNum_one_two`, `LieAlgebra.IsMeeksPerezBasis.metricSectionalNum_two_zero`, `LieAlgebra.IsMeeksPerezBasis.metricRicci_eq_zero_of_ne`, `LieAlgebra.IsMeeksPerezBasis.metricRicci_zero_zero`, `LieAlgebra.IsMeeksPerezBasis.metricRicci_one_one`, `LieAlgebra.IsMeeksPerezBasis.metricRicci_two_two`, `LieAlgebra.IsMeeksPerezBasis.hasDerivAt_neg_eulerArnoldDrift_iff`.
- `LieAlgebra.MeeksPerez3`, `LieAlgebra.MeeksPerez3.stdBasis`, `LieAlgebra.MeeksPerez3.isMeeksPerezBasis`, `LieAlgebra.MeeksPerez3.not_isUnimodular`, `LieAlgebra.nonunimodular_lieEquiv_iff_det_eq`, `LieAlgebra.not_nonempty_lieEquiv_zero_zero_three_fifths`.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Meeks & Pérez 2012](https://doi.org/10.1090/conm/570/11304), *Constant mean curvature surfaces in metric Lie groups*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Quadratic Riemann Curvature, Einstein Tensor, and 3D Milnor-Basis Formulas

`PaperLib.Geometry.MetricLieGroup.QuadraticCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/QuadraticCurvature.lean) · 91 public theorems · 15 definitions · 968 lines

Flags: 1 formalization caveat

Algebraic four-tensor Riemann curvature $\mathrm{Rm}$, quadratic Riemann contraction $\mathrm{Rm}^2$, scalar curvature $\mathrm{Scal}$, Einstein tensor $G = \mathrm{Ric} - \frac{1}{2}\mathrm{Scal}\, g$, sectional curvature $K$, manifold bridge to left-invariant Riemannian metrics in `TauCeti`, and exact three-dimensional Milnor-basis formulas including Plücker biquadratic representations of the sectional curvature.

**Main declarations**

- `LieAlgebra.metricRiemann4`, `LieAlgebra.metricRiemann4_swap_left`, `LieAlgebra.metricRiemann4_swap_right`, `LieAlgebra.metricRiemann4_swap_pairs`, `LieAlgebra.metricRiemann4_cyclic_eq_zero`, `LieAlgebra.map_metricRiemann4`.
- `LieAlgebra.metricQuadRiemann`, `LieAlgebra.metricQuadRiemann_eq_sum`, `LieAlgebra.metricQuadRiemann_symm`, `LieAlgebra.metricQuadRiemann_self_nonneg`, `LieAlgebra.metricQuadRiemann_self_eq_zero_iff`, `LieAlgebra.map_metricQuadRiemann`, `LieAlgebra.metricRicciBilin`, `LieAlgebra.metricQuadRiemannBilin`.
- `LieAlgebra.metricScalarCurv`, `LieAlgebra.metricScalarCurv_eq_sum`, `LieAlgebra.map_metricScalarCurv`, `LieAlgebra.metricEinstein`, `LieAlgebra.metricEinstein_symm`, `LieAlgebra.map_metricEinstein`, `LieAlgebra.metricEinsteinBilin`.
- `LieAlgebra.metricAreaForm`, `LieAlgebra.metricAreaForm_nonneg`, `LieAlgebra.metricAreaForm_orthonormal_eq_one`, `LieAlgebra.map_metricAreaForm`, `LieAlgebra.metricSectionalCurv`, `LieAlgebra.metricSectionalCurv_comm`, `LieAlgebra.metricSectionalCurv_of_orthonormal`, `LieAlgebra.map_metricSectionalCurv`.
- `CovariantDerivative.IsLeviCivitaConnection`: `quadRiemann_mulInvariantVectorField_eq_metricQuadRiemann`, `scalarCurvature_eq_metricScalarCurv`.
- `LieAlgebra.milnorSecCurv`, `LieAlgebra.milnorSecCurv_neg`, `LieAlgebra.milnorSecCurv_smul`, `LieAlgebra.milnorSecCurv_cyclic`, `LieAlgebra.milnorSecCurv_swap_one_two`.
- `LieAlgebra.IsMilnorBasis`: `metricSectionalNum_{one_two,two_zero,zero_one}_eq`, `metricSectionalCurv_{one_two,two_zero,zero_one}`, `metricRicci_diag`, `metricScalarCurv_eq`, `metricEinstein_eq_zero_of_ne`, `neg_metricEinstein_diag`, `neg_metricEinstein_apply`, `metricQuadRiemann_eq_zero_of_ne`, `metricQuadRiemann_diag`, `metricAreaForm_eq_plucker`, `metricSectionalNum_eq_plucker`, `forall_metricSectionalCurv_eq_iff`.
- `LieAlgebra.Milnor3`: `su2_metricQuadRiemann_diag`, `su2_metricQuadRiemann_ne_zero`, `flat_metricQuadRiemann_eq_zero`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Lauret 2001](https://doi.org/10.1007/pl00004456), *Ricci soliton homogeneous nilmanifolds*


### Three-dimensional semidirect-product metric Lie groups `ℝ² ⋊_A ℝ`

`PaperLib.Geometry.MetricLieGroup.SemidirectProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/SemidirectProduct.lean) · 138 public theorems · 30 definitions · 1,284 lines

Given a real `2 × 2` matrix `A`, the semidirect product `ℝ² ⋊_A ℝ` is the simply connected three-dimensional real-analytic Lie group with underlying manifold `ℝ³` (`EuclideanSpace ℝ (Fin 3)`) and multiplication `(v, t) * (w, s) = (v + exp(t A) w, t + s)`. Equipping `ℝ² ⋊_A ℝ` with the left-invariant Riemannian metric extending the standard Euclidean inner product on `T₁(ℝ² ⋊_A ℝ) ≅ ℝ³` yields a complete, homogeneous, simply connected three-dimensional metric Lie group. Every three-dimensional non-unimodular Lie group (as well as the unimodular solvable groups `ℝ³`, `E(2)̃`, `Sol`, and Heisenberg) arises from this construction.

**Main declarations**

- `TauCeti.SemidirectR2R`: the simply connected real-analytic Lie group `ℝ² ⋊_A ℝ` as a type synonym for `EuclideanSpace ℝ (Fin 3)`, with coordinates `x`, `y`, `z`, `horiz`, `vert`, constructors `mk` and `mkHorizVert`, and global diffeomorphism `toVecDiffeomorph`.
- `TauCeti.SemidirectR2R.Aop`, `TauCeti.SemidirectR2R.expOp`: the continuous linear operator on `EuclideanSpace ℝ (Fin 2)` induced by `A` and its real-analytic one-parameter group `t ↦ exp (t • Aop A)`.
- `TauCeti.SemidirectR2R.instGroup`, `TauCeti.SemidirectR2R.instLieGroup`: the group and real-analytic Lie group structures on `SemidirectR2R A`.
- `TauCeti.SemidirectR2R.riemannianMetric`, `TauCeti.SemidirectR2R.mulLeftIsom`, `TauCeti.SemidirectR2R.isPretransitive_isom`, `TauCeti.SemidirectR2R.completeSpace_ofRiemannianMetric`: the canonical left-invariant Riemannian metric, transitivity of its isometry group, and metric completeness.
- `TauCeti.SemidirectR2R.stdBasis`: the canonical orthonormal basis `(E₁, E₂, E₃)` of `T₁(SemidirectR2R A)`.
- `TauCeti.SemidirectR2R.tangentSpaceCastModel_mulInvariantVectorField`, `TauCeti.SemidirectR2R.bracket_apply`, `TauCeti.SemidirectR2R.bracket_e0_e1`, `TauCeti.SemidirectR2R.bracket_e2_e0`, `TauCeti.SemidirectR2R.bracket_e1_e2`: explicit left-invariant vector fields and Lie bracket formulas.
- `TauCeti.SemidirectR2R.conj_eq`, `TauCeti.SemidirectR2R.tangentAd_apply`, `TauCeti.SemidirectR2R.tangentAd_horiz_e2`, `TauCeti.SemidirectR2R.tangentAd_eigen_horiz`: explicit conjugation and adjoint representation formulas.
- `TauCeti.SemidirectR2R.orthAutIsom`, `TauCeti.SemidirectR2R.horizNegIsom`, `TauCeti.SemidirectR2R.horizNegIsom_not_mem_range_mulLeftIsom`, `TauCeti.SemidirectR2R.range_mulLeftIsom_ne_top`, `TauCeti.SemidirectR2R.diagFlipXIsom`, `TauCeti.SemidirectR2R.diagFlipYIsom`: explicit isometric automorphisms fixing `1`, showing that left translations never exhaust `Isom(SemidirectR2R A)` for any `2 × 2` matrix `A`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Duistermaat & Kolk 2000](https://doi.org/10.1007/978-3-642-56936-4), *Lie Groups*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*; [Heintze 1974](https://doi.org/10.1007/bf01344139), *On homogeneous manifolds of negative curvature*; [Meeks & Pérez 2012](https://doi.org/10.1090/conm/570/11304), *Constant mean curvature surfaces in metric Lie groups*


### Global Lie Group Integration into Solvable Semidirect Products `E' ⋊_A ℝ`

`PaperLib.Geometry.MetricLieGroup.SolvableIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/SolvableIntegration.lean) · 5 public theorems · 0 definitions · 991 lines

This module proves global Lie group integration of Lie algebra homomorphisms from any finite-dimensional simply connected smooth Hausdorff real Lie group `G` into any Banach solvable semidirect product `TauCeti.SemidirectProdR A` (`E' ⋊_A ℝ`), together with the covering-theoretic upgrade to a global smooth Lie group isomorphism when `E'` is finite-dimensional and the infinitesimal map is bijective, and positive and sharpness witnesses — all under standard Lean axioms.

**Main declarations**

- `LieGroup.existsUnique_contMDiffMonoidMorphism_semidirectProdR`: every Lie algebra homomorphism `ψ : GroupLieAlgebra I G →ₗ⁅ℝ⁆ GroupLieAlgebra 𝓘(ℝ, E' × ℝ) (TauCeti.SemidirectProdR A)` lifts uniquely to a smooth Lie group homomorphism `Φ : ContMDiffMonoidMorphism I 𝓘(ℝ, E' × ℝ) ∞ G (TauCeti.SemidirectProdR A)` with `mfderiv I 𝓘(ℝ, E' × ℝ) Φ 1 = ψ`.
- `LieGroup.existsUnique_diffeomorph_semidirectProdR`: when `E'` is finite-dimensional and `ψ` is bijective, the unique smooth Lie group lift upgrades to a global `C^∞` diffeomorphism `Φ : G ≃ₘ^∞⟮I, 𝓘(ℝ, E' × ℝ)⟯ TauCeti.SemidirectProdR A` that is a group isomorphism, uniquely determined among all smooth monoid morphisms by its differential at `1`.
- `LieGroup.exists_nontrivial_automorphism_semidirectProdR_fin2`: positive witness exhibiting an explicit nonlinear smooth Lie group automorphism of `ℝ² ⋊_Id ℝ` lifting a nontrivial Lie algebra automorphism.
- `LieGroup.vert_eq_zero_of_continuous_hom_circle`, `LieGroup.exists_circle_lieHom_no_contMDiffMonoidMorphism_lift`: sharpness witnesses showing that simple connectedness cannot be dropped (every continuous group homomorphism `Circle →* TauCeti.SemidirectProdR A` has identically vanishing vertical coordinate, so a nonzero Lie algebra homomorphism `Lie(Circle) → Lie(E' ⋊_A ℝ)` with nontrivial vertical part admits no smooth lift).

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Duistermaat & Kolk 2000](https://doi.org/10.1007/978-3-642-56936-4), *Lie Groups*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Heintze 1974](https://doi.org/10.1007/bf01344139), *On homogeneous manifolds of negative curvature*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Solvable semidirect-product Lie groups `E ⋊_A ℝ`

`PaperLib.Geometry.MetricLieGroup.SolvableSemidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/SolvableSemidirect.lean) · 102 public theorems · 17 definitions · 909 lines

Given a real normed space `E` and `A : E →L[ℝ] E`, the semidirect product `E ⋊_A ℝ` (`TauCeti.SemidirectProdR A`) is the simply connected real-analytic Lie group on `E × ℝ` with multiplication `(v, t) * (w, s) = (v + exp(t A) w, t + s)`.

**Main declarations**

- `TauCeti.SemidirectProdR`: carrier `E × ℝ`, `toProd`, `mk`, `horiz`, `vert`, `ext`, topological and manifold instances, and `toProdDiffeomorph`.
- `TauCeti.SemidirectProdR.expOp`: real-analytic one-parameter operator group `t ↦ exp (t • A)` with homomorphism laws, `hasDerivAt_expOp`, `hasDerivAt_expOp_apply`, `contDiff_expOp`, and `contDiff_expOp_apply`.
- `TauCeti.SemidirectProdR.instGroup`, `TauCeti.SemidirectProdR.instLieGroup`, `TauCeti.SemidirectProdR.mulLeftLinearPart`, `TauCeti.SemidirectProdR.mfderiv_mul_left_apply`.
- `TauCeti.SemidirectProdR.ofProd`, `TauCeti.SemidirectProdR.horizLie`, `TauCeti.SemidirectProdR.vertLie`, `TauCeti.SemidirectProdR.reebLie`, `TauCeti.SemidirectProdR.tangentSpaceCastModel_mulInvariantVectorField`, `TauCeti.SemidirectProdR.bracket_apply`, `TauCeti.SemidirectProdR.bracket_horizLie_horizLie`, `TauCeti.SemidirectProdR.bracket_reebLie_horizLie`, `TauCeti.SemidirectProdR.bracket_horizLie_reebLie`, `TauCeti.SemidirectProdR.bracket_reebLie_reebLie`, `TauCeti.SemidirectProdR.bracket_zero_eq_zero`.
- `TauCeti.SemidirectProdR.blockBilin`, `TauCeti.SemidirectProdR.diagSignBilin`, `TauCeti.SemidirectProdR.pullbackForm`, `TauCeti.SemidirectProdR.leftInvariantMetric`, `TauCeti.SemidirectProdR.two_apply_mulInvariantVectorField`, `TauCeti.SemidirectProdR.apply_mulInvariantVectorField_eq`.
- `TauCeti.SemidirectProdR.exists_witness_fin2_signature_2_1`, `TauCeti.SemidirectProdR.exists_witness_fin4_signature_3_2`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Duistermaat & Kolk 2000](https://doi.org/10.1007/978-3-642-56936-4), *Lie Groups*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Heintze 1974](https://doi.org/10.1007/bf01344139), *On homogeneous manifolds of negative curvature*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Szabó $Z$-Decomposition and Local-Symmetry Splitting Equivalence

`PaperLib.Geometry.MetricLieGroup.SzaboDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/SzaboDecomposition.lean) · 23 public theorems · 5 definitions · 806 lines

Algebraic Szabó $Z$-decomposition $L = Z_0 \oplus^\perp \bigoplus_{i=1}^k Z_i$ generated from a $V$-decomposition by iterated covariant differentiation along each $V_i$, orthogonality and parallelism of the $Z$-summands, coincidence $Z_i = V_i$ under parallel curvature, and the local-symmetry splitting equivalence across orthogonal $\nabla_L$-parallel subalgebras.

**Main declarations**

- `LieAlgebra.szaboZStep`, `LieAlgebra.szaboZSubspace`, `LieAlgebra.szaboZSubspace_def`, `LieAlgebra.le_szaboZSubspace`, `LieAlgebra.metricLeviCivita_mem_szaboZSubspace_of_mem_left`.
- `LieAlgebra.IsVDecomposition.szaboZSubspace_le_sup_zero`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_szaboZSubspace`, `LieAlgebra.IsVDecomposition.szaboZSubspace_pairwise_orth`, `LieAlgebra.IsVDecomposition.szaboZSubspace_eq_of_hasParallelMetricCurvature`.
- `LieAlgebra.IsZDecomposition`, `LieAlgebra.IsZDecomposition.nontrivial`, `LieAlgebra.IsZDecomposition.orth_zero`, `LieAlgebra.IsZDecomposition.pairwise_orth`, `LieAlgebra.IsZDecomposition.span_eq`, `LieAlgebra.IsZDecomposition.parallel_zero`, `LieAlgebra.IsZDecomposition.parallel`, `LieAlgebra.IsZDecomposition.lie_mem_zero`, `LieAlgebra.IsZDecomposition.lie_mem`, `LieAlgebra.IsZDecomposition.eq_vDecomp_of_hasParallelMetricCurvature`.
- `LieAlgebra.parallelSubmoduleNormedLieRing`, `LieAlgebra.parallelSubmoduleInnerProductLieAlgebra`, `LieAlgebra.lie_mem_of_parallel`, `LieAlgebra.hasParallelMetricCurvature_iff_of_orthogonal_parallel`, `LieAlgebra.IsZDecomposition.hasParallelMetricCurvature_iff`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Szabó 1982](https://doi.org/10.4310/jdg/1214437486), *Structure theorems on Riemannian spaces satisfying R(X, Y)·R = 0. I. The local version*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


### Szabó $V$-Decomposition and Second-Bianchi Covariant Derivative Relations

`PaperLib.Geometry.MetricLieGroup.VDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricLieGroup/VDecomposition.lean) · 25 public theorems · 4 definitions · 1,011 lines

Algebraic Szabó $V$-decomposition (orthogonal irreducible decomposition under the primitive holonomy operator span $S = \mathrm{span}\{R(u, v) \mid u, v \in \mathfrak{g}\}$) of a finite-dimensional real metric Lie algebra, rank-$1$ bivector eigenvector localization, and the five covariant-derivative relations on the $V$-summands proved via the second Bianchi identity.

**Main declarations**

- `LieAlgebra.metricCurvatureEndo`, `LieAlgebra.metricHolonomySpan`, `LieAlgebra.range_bivectorEndo_comp_metricCurvatureOp_eq`, `LieAlgebra.bivectorEndo_mem_metricHolonomySpan_of_eigenvector`, `LieAlgebra.inner_apply_add_eq_zero_of_mem_metricHolonomySpan`, `LieAlgebra.curvatureNullity`, `LieAlgebra.mem_curvatureNullity_iff`, `LieAlgebra.mem_curvatureNullity_iff_forall_mem_metricHolonomySpan`.
- `LieAlgebra.IsVDecomposition`, `LieAlgebra.IsVDecomposition.two_le_finrank`, `LieAlgebra.IsVDecomposition.not_of_metricCurvatureOp_eq_zero`, `LieAlgebra.IsVDecomposition.subsingleton_of_range_bivectorEndo_le_of_injective`, `LieAlgebra.IsVDecomposition.exists_decomp`, `LieAlgebra.IsVDecomposition.range_bivectorEndo_le_of_finrank_ker_add_two_eq`, `LieAlgebra.IsVDecomposition.metricCurvature_eq_zero_of_mem_ne`, `LieAlgebra.IsVDecomposition.metricCurvature_eq_zero_of_mem_orth`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_zero_of_mem_zero`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_of_mem_zero`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_sup_zero`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_sup_zero_of_mem_zero`, `LieAlgebra.IsVDecomposition.metricLeviCivita_mem_of_ne`, `LieAlgebra.IsVDecomposition.lie_mem_zero_of_mem_zero`, `LieAlgebra.IsVDecomposition.lie_mem_sup_zero`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Szabó 1982](https://doi.org/10.4310/jdg/1214437486), *Structure theorems on Riemannian spaces satisfying R(X, Y)·R = 0. I. The local version*; [Milnor 1976](https://doi.org/10.1016/s0001-8708(76)80002-3), *Curvatures of left invariant metrics on Lie groups*


