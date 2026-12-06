# Lie Groupoid Courant

Area `PaperLib.Geometry.LieGroupoidCourant` of DeepMind's PaperLib: 9 modules, 539 public theorems, 208 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CourantDiracGeneralized` | 84 | Smooth Courant Algebroids and Ševera's Classification of Exact Courant Algebroids |
| `JetBundles` | 80 | Smooth First-Jet Manifolds, Cartan Contact Forms, Jet Actions, and Differential Invariants |
| `LieAlgebroids` | 40 | Differentiation Functor from Smooth Lie Groupoids to Smooth Lie Algebroids |
| `LieBialgebras` | 77 | Algebraic Lie Bialgebras, the Drinfeld Double, and Manin Triples |
| `LieGroupoids` | 53 | Smooth Lie Groupoids, Canonical Constructors, and Induced Groupoid Functors |
| `LieVBGroupoids` | 49 | Symplectic Groupoids and Smooth VB-Groupoids |
| `PoissonBivector` | 91 | Smooth Bivector Fields, Schouten–Nijenhuis Torsion, and Smooth Poisson Manifolds |
| `PoissonCohomology` | 25 | Lichnerowicz–Poisson Cohomology and Euclidean Separation Witnesses |
| `PoissonManifolds` | 40 | Symplectic Leaves, Regular Foliations, and Rank Lower Semicontinuity on Poisson Manifolds |

### Smooth Courant Algebroids and Ševera's Classification of Exact Courant Algebroids

`PaperLib.Geometry.LieGroupoidCourant.CourantDiracGeneralized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/CourantDiracGeneralized.lean) · 84 public theorems · 34 definitions · 1,489 lines

This module develops general smooth vector-bundle Courant algebroids, the standard `H`-twisted Courant algebroids on `TM ⊕ T^*M`, `B`-field gauge equivalences, and Ševera's third de Rham cohomology classification under standard Lean axioms:

1. **General smooth Courant algebroids and derived identities**: `Manifold.CourantAlgebroid` on an arbitrary smooth vector bundle `V → M`, section pairing and anchor derivations (`sectionPairing`, `anchorField`, `anchorDeriv`), left `C^∞(M)`-Leibniz rule (`bracket_smul_left`), anchor bracket homomorphism (`anchor_bracket`), differential-lift rules (`diffLift_mul`, `bracket_diffLift_right`, `bracket_diffLift_left`, `anchor_diffLift`), and orthogonal equivalences (`CourantAlgebroid.Equiv`).
2. **Standard `H`-twisted Courant algebroids and `B`-field gauge**: neutral fiber pairing `courantFiberPairing`, section equivalence `generalizedTangentSectionEquiv`, `CourantAlgebroid.standardTwisted` and `standardUntwisted`, and the `B`-field gauge equivalence `bFieldCourantEquiv`.
3. **Exact Courant algebroids and Ševera `[H] ∈ H^3_{dR}(M)` classification**: coadjoint anchor `coanchor` and `coanchorOneForm`, exactness `CourantAlgebroid.IsExact` (`isExact_standardTwisted`), smooth isotropic splittings (`IsotropicSplitting`, `ofTwoForm`, `twoForm`, `severaThreeForm`, `severaClass`, `severaClass_eq`), and Ševera's classification theorem `nonempty_equiv_standardTwisted_iff`.

**Public declarations** (extracted from source; the module docstring lists none)

`bundleBilinEval`, `bundleBilinEval_apply`, `CourantAlgebroid`, `sectionPairing`, `sectionPairing_apply`, `sectionPairing_symm`, `anchorField`, `anchorField_apply`, `anchorDeriv`, `anchorDeriv_apply`, `anchorDeriv_eq_vectorFieldDerivation`, `anchorDeriv_mul`, `pairing_diffLift`, `pairing_diffLift_right`, `bracket_smul_right`, `bracket_add_swap_sectionPairing`, `metric_invariance`, `section_eq_of_forall_sectionPairing_eq`, `diffLift_mul`, `bracket_smul_left`, `anchorDeriv_bracket`, `anchor_bracket`, `bracket_diffLift_right`, `bracket_diffLift_left`, `anchorDeriv_diffLift`, `anchor_diffLift`, `anchorField_diffLift`, `Equiv`, `sectionEquiv`, `sectionEquiv_apply`, `sectionEquiv_symm_apply`, `map_bracket`, `refl`, `refl_toBundleHom`, `refl_invBundleHom`, `symm`, `symm_toBundleHom`, `symm_invBundleHom`, `trans`, `trans_toBundleHom` …

**Literature-linked results**

- *theorem, exact match* — Smooth Courant algebroids, H-twisted generalized tangent bundles, B-field symmetries, isotropic splittings, and Ševera classes. (8 declarations; Courant 1990; Liu, Weinstein & Xu 1997; Ševera 2017; Gualtieri 2011)
- *theorem, exact match* — Closedness and splitting-independence of the Ševera three-form cohomology class and Ševera classification of exact Courant algebroids. (6 declarations; Ševera 2017; Gualtieri 2011; Liu, Weinstein & Xu 1997; Courant 1990)

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Courant 1990](https://doi.org/10.1090/s0002-9947-1990-0998124-1), *Dirac Manifolds*; [Liu, Weinstein & Xu 1997](https://doi.org/10.4310/jdg/1214459842), *Manin triples for Lie bialgebroids*; [Ševera 2017](https://doi.org/10.48550/arxiv.1707.00265), *Letters to Alan Weinstein about Courant algebroids*; [Gualtieri 2011](https://doi.org/10.4007/annals.2011.174.1.3), *Generalized complex geometry*; [Roytenberg 1999](https://doi.org/10.48550/arxiv.math/9910078), *Courant algebroids, derived brackets and even symplectic supermanifolds*


### Smooth First-Jet Manifolds, Cartan Contact Forms, Jet Actions, and Differential Invariants

`PaperLib.Geometry.LieGroupoidCourant.JetBundles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/JetBundles.lean) · 80 public theorems · 26 definitions · 1,464 lines

Covariant post-composition functoriality on the higher-order total jet space $J^r(M, N)$ (`Manifold.JetSpace`), smooth first-order jet manifolds $J^1(M, N)$ between smooth real manifolds, the Cartan contact operator and Cartan contact distribution, the holonomicity characterization of prolonged sections, non-integrability of the Cartan distribution on $J^1(\mathbb{R}, \mathbb{R})$, prolonged diffeomorphism actions on `Manifold.JetSpace`, and differential invariants of prolonged group and pseudogroup actions exemplified by Euclidean curvature on second-order jets of planar graphs. All declarations are proved under standard Lean axioms.

**Main declarations**

- `Manifold.JetSpace.postcomp`, `Manifold.jetSource_postcomp`, `Manifold.jetTarget_postcomp`, `Manifold.postcomp_jetExt`, `Manifold.postcomp_id`, `Manifold.postcomp_comp`, `Manifold.jetTrunc_postcomp`.
- `Manifold.firstJetModel`, `Manifold.FirstJetFiber`, `Manifold.FirstJetManifold`, `Manifold.firstJetMk`, `Manifold.firstJetSrc`, `Manifold.firstJetTgt`, `Manifold.firstJetLin`, `Manifold.contMDiff_firstJetSrc`, `Manifold.contMDiff_firstJetTgt`, `Manifold.isSubmersion_firstJetSrc`, `Manifold.isSubmersion_firstJetTgt`, `Manifold.firstJetProlong`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_apply`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_proj`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_val`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_deriv`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_symm_apply`, `Manifold.firstJetSrc_firstJetManifoldVectorSpaceDiffeomorph_symm`, `Manifold.firstJetTgt_firstJetManifoldVectorSpaceDiffeomorph_symm`, `Manifold.firstJetLin_firstJetManifoldVectorSpaceDiffeomorph_symm`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_firstJetProlong`, `Manifold.firstJetManifoldVectorSpaceDiffeomorph_symm_firstJetExt`, `Manifold.firstJetEquivJetSpaceOne`, `Manifold.jetSource_firstJetEquivJetSpaceOne`, `Manifold.jetTarget_firstJetEquivJetSpaceOne`, `Manifold.firstJetEquivJetSpaceOne_symm_jetExt`, `Manifold.firstJetEquivJetSpaceOne_firstJetProlong`.
- `Manifold.cartanContactAt`, `Manifold.cartanDistribution`, `Manifold.mem_cartanDistribution_iff`, `Manifold.mfderiv_firstJetProlong_mem_cartanDistribution`, `Manifold.isHolonomicSection_iff_eq_firstJetProlong`, `Manifold.cartanOneForm`, `Manifold.ker_cartanOneForm`, `Manifold.firstJetRealDiffeomorph`, `Manifold.firstJetRealDiffeomorph_apply`, `Manifold.firstJetRealDiffeomorph_fst`, `Manifold.firstJetRealDiffeomorph_snd_fst`, `Manifold.firstJetRealDiffeomorph_snd_snd`, `Manifold.firstJetRealDiffeomorph_symm_apply`, `Manifold.firstJetSrc_firstJetRealDiffeomorph_symm`, `Manifold.firstJetTgt_firstJetRealDiffeomorph_symm`, `Manifold.firstJetLin_firstJetRealDiffeomorph_symm`, `Manifold.isContMDiffDistribution_cartanDistribution_real`, `Manifold.distributionLeviForm_cartanDistribution_real_ne_zero`, `Manifold.not_isInvolutiveDistribution_cartanDistribution_real`.
- `Manifold.JetSpace.diffeomorphAction`, `Manifold.jetSource_diffeomorphAction`, `Manifold.jetTarget_diffeomorphAction`, `Manifold.diffeomorphAction_refl`, `Manifold.diffeomorphAction_trans`, `Manifold.diffeomorphAction_symm`, `Manifold.diffeomorphAction_jetExt`, `Manifold.jetTrunc_diffeomorphAction`, `Manifold.IsDifferentialInvariant`, `Manifold.IsLocalDifferentialInvariantOn`, `Manifold.planarGraphCurvature`, `Manifold.PlanarTranslation`, `Manifold.PlanarJet2`, `Manifold.isDifferentialInvariant_planarJet2Curvature`, `Manifold.planarGraphCurvature_translate_graph`, `Manifold.planarRotationDom`, `Manifold.planarRotationJet2`, `Manifold.isLocalDifferentialInvariantOn_planarGraphCurvature`, `Manifold.planarGraphCurvature_rotated_graph`, `Manifold.planarGraphCurvature_zero`, `Manifold.planarGraphCurvature_unit_parabola`, `Manifold.not_isLocalDifferentialInvariantOn_secondDeriv`.

**Literature-linked results**

- *theorem, exact match* — Smooth first-jet manifolds, prolongations, Cartan contact one-form and distribution, and Euclidean planar graph curvature. (8 declarations; Saunders 1989; Kolář, Slovák & Michor 1993; Olver 1986; Olver 1995)
- *theorem, exact match* — Equivariance of jet prolongation and Euclidean translation/rotation differential invariance of planar curvature. (7 declarations; Saunders 1989; Olver 1986; Olver 1995)

**Sources**: [Saunders 1989](https://doi.org/10.1017/cbo9780511526411), *The Geometry of Jet Bundles*; [Kolář, Slovák & Michor 1993](https://doi.org/10.1007/978-3-662-02950-3), *Natural Operations in Differential Geometry*; [Olver 1986](https://doi.org/10.1007/978-1-4684-0274-2), *Applications of Lie Groups to Differential Equations*; [Olver 1995](https://doi.org/10.1017/cbo9780511609565), *Equivalence, Invariants and Symmetry*


### Differentiation Functor from Smooth Lie Groupoids to Smooth Lie Algebroids

`PaperLib.Geometry.LieGroupoidCourant.LieAlgebroids` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/LieAlgebroids.lean) · 40 public theorems · 18 definitions · 1,318 lines

This module develops the differentiation functor `Lie(G)` from smooth Lie groupoids (`_root_.LieGroupoid`) to `TauCeti.LieAlgebroid` over finite-dimensional boundaryless smooth real manifolds under standard Lean axioms:

1. **Source-kernel bundle and right-invariant vector fields**: the vertical source-kernel subbundle `LieGroupoid.SrcKer` of `G.src`, its unit pullback `G.LieFiber` identified linearly with `G.algebroidFiber` (`lieFiberEquivAlgebroidFiber`) and with the tangent VB-groupoid core (`lieFiberCoreEquiv`), and right-invariant smooth extensions `G.rightInvariantSection` of smooth sections of `G.LieFiber`.
2. **Bracket closure and `G.toLieAlgebroid`**: naturality of the manifold Lie bracket under groupoid tangent multiplication (`mulTangent_mlieBracket`), closure of right-invariant extensions (`rightInvariantSection_bracket`), the smooth anchor `G.lieAnchor` matching `G.anchorMap` (`lieAnchor_eq_anchorMap`), and assembly of the canonical Lie algebroid `G.toLieAlgebroid`.
3. **Functoriality and canonical identifications**: functoriality `Morphism.toLieAlgebroidHom` and `Φ.mapHom`-relatedness (`Morphism.mfderiv_mapHom_rightInvariantSection`) on base-preserving Lie groupoid morphisms (`toLieAlgebroidHom_id`, `toLieAlgebroidHom_comp`), canonical isomorphism between `(LieGroupoid.pair IM M).toLieAlgebroid` and `TauCeti.LieAlgebroid.tangent IM M` (`pairToTangentHom`, `tangentToPairHom`), and delooping identifications for `ofLieGroup` and `realAddGroupoid` over `Fin 0 → ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`LieModelFiber`, `SrcKer`, `isContMDiffDistribution_srcKer`, `unitContMDiffMap`, `unitContMDiffMap_apply`, `LieFiber`, `lieFiberCoreEquiv`, `lieFiberCoreEquiv_coe`, `lieFiberCoreEquiv_symm_coe`, `lieFiberEquivAlgebroidFiber`, `lieFiberEquivAlgebroidFiber_coe`, `lieFiberEquivAlgebroidFiber_symm_coe`, `contMDiff_lieFiber_section_iff`, `rightInvariantSection`, `rightInvariantSection_def`, `rightInvariantSection_apply`, `rightInvariantSection_unit`, `mfderiv_src_rightInvariantSection`, `mfderiv_tgt_rightInvariantSection`, `rightInvariantSection_zero`, `rightInvariantSection_add`, `rightInvariantSection_smul`, `rightInvariantSection_smul_contMDiffMap`, `mulTangent_mlieBracket`, `mfderiv_src_mlieBracket_eq_zero`, `lieSectionBracket`, `lieSectionBracket_coe`, `rightInvariantSection_lieSectionBracket`, `lieAnchor`, `lieAnchor_apply`, `lieAnchor_eq_anchorMap`, `toLieAlgebroid`, `toLieAlgebroid_anchor_apply`, `toLieAlgebroid_bracket_coe`, `rightInvariantSection_bracket`, `lieFiberMap`, `lieFiberMap_coe`, `mfderiv_mapHom_rightInvariantSection`, `toLieAlgebroidHom`, `toLieAlgebroidHom_toBundleHom_coe` …

**Literature-linked results**

- *theorem, exact match* — Source-vertical kernel, right-invariant vector fields, Lie algebroid bracket and anchor, and induced morphism functor. (7 declarations; Mackenzie 2005; Mackenzie 1987; Moerdijk & Mrčun 2003)
- *theorem, exact match* — Functoriality of Lie differentiation, identification of pair groupoid algebroids with tangent bundles, and Lie group specialization. (7 declarations; Mackenzie 2005; Moerdijk & Mrčun 2003; Crainic & Fernandes 2003)

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Mackenzie 1987](https://doi.org/10.1017/cbo9780511661839), *Lie Groupoids and Lie Algebroids in Differential Geometry*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Crainic & Fernandes 2003](https://doi.org/10.4007/annals.2003.157.575), *Integrability of Lie brackets*


### Algebraic Lie Bialgebras, the Drinfeld Double, and Manin Triples

`PaperLib.Geometry.LieGroupoidCourant.LieBialgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/LieBialgebras.lean) · 77 public theorems · 30 definitions · 1,415 lines

This module develops the characteristic-free algebraic theory of Lie bialgebras, Lie cobrackets, Drinfeld doubles, and Manin triples over arbitrary commutative rings. All results are proved under standard Lean axioms.

**Main declarations**

- `LieAlgebra.Bialgebra`: a Lie bialgebra structure on a Lie `R`-algebra `L`, presented via an alternating `R`-bilinear Lie bracket `dualBracket` on `Module.Dual R L` satisfying the dual Jacobi identity and the `1`-cocycle compatibility identity with the coadjoint representation.
- `LieAlgebra.Bialgebra.ofLieCoalgebra`: canonical bridge constructing a `LieAlgebra.Bialgebra R L` from an alternating Lie coalgebra `[LieCoalgebra R L] [LieCoalgebra.IsAlternating R L]` whose convolution bracket `LieCoalgebra.dualBracket R L` satisfies the `1`-cocycle identity.
- `LieAlgebra.dualBracketEquivCobracket`, `LieAlgebra.Bialgebra.cobracket`, `LieAlgebra.Bialgebra.DualLieAlgebra`: `R`-linear isomorphism with `Alt^2_R(L^*, R)`-valued cobrackets and the bundled dual Lie `R`-algebra.
- `LieAlgebra.ManinTriple`, `LieAlgebra.ManinTriple.dualMap`, `LieAlgebra.ManinTriple.dualMap_injective`, `LieAlgebra.ManinTriple.toBialgebra`: Manin triples `(D, L₁, L₂)` over `R`, injectivity of the pairing-induced map `L₂ →ₗ[R] Module.Dual R L₁`, and reconstruction of a `LieAlgebra.Bialgebra R L₁` whenever this duality map is an isomorphism.
- `LieAlgebra.coadjointDual`, `LieAlgebra.drinfeldPairing`, `LieAlgebra.drinfeldBracket`, `LieAlgebra.drinfeldBracket_jacobi_iff`, `LieAlgebra.Bialgebra.DrinfeldDouble`, `LieAlgebra.Bialgebra.inlLieEquiv`, `LieAlgebra.Bialgebra.inrLieEquiv`, `LieAlgebra.Bialgebra.toManinTriple`: Drinfeld double construction and characterization of the Jacobi identity on `L × Module.Dual R L` for reflexive Lie algebras.
- `LieAlgebra.AffOne`, `LieAlgebra.AffOne.e1Dual`, `LieAlgebra.AffOne.e2Dual`, `LieAlgebra.AffOne.bialgebra`, `LieAlgebra.AffOne.lie_e1_e2_ne_zero`, `LieAlgebra.AffOne.dualBracket_e1Dual_e2Dual`, `LieAlgebra.AffOne.dualBracket_e1Dual_e2Dual_ne_zero`, `LieAlgebra.AffOne.cobracket_ne_zero`, `LieAlgebra.AffOne.maninTriple`: non-abelian two-dimensional Borel Lie bialgebra and four-dimensional Manin triple over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Lie bialgebras, dual Lie algebras, Manin triples, invariant Drinfeld pairing/bracket, and the Drinfeld double. (8 declarations; Drinfeld 1990; Kosmann-Schwarzbach 2007; Chari & Pressley 1994)
- *theorem, exact match* — Correspondence between Lie bialgebras and Manin triples via the Drinfeld double and nondegenerate 2D affine witness. (7 declarations; Drinfeld 1990; Kosmann-Schwarzbach 2007; Chari & Pressley 1994)

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Drinfeld 1990](https://doi.org/10.1142/9789812798336_0009), *Hamiltonian structures on Lie groups, Lie bialgebras and the geometric meaning of the classical Yang-Baxter equations*; [Kosmann-Schwarzbach 2007](https://doi.org/10.1007/bfb0113695), *Lie bialgebras, poisson Lie groups and dressing transformations*


### Smooth Lie Groupoids, Canonical Constructors, and Induced Groupoid Functors

`PaperLib.Geometry.LieGroupoidCourant.LieGroupoids` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/LieGroupoids.lean) · 53 public theorems · 19 definitions · 1,139 lines

This module extends `_root_.LieGroupoid` (`PaperLib.Geometry.Manifold.LieGroupoid.Basic`) and `LieGroupoid.Morphism` (`PaperLib.Geometry.Manifold.LieGroupoid.Morphism`) with the global differential-geometric theory of composable arrow manifolds, tangent multiplication, orbits, canonical Lie groupoid constructors, and induced category functors over finite-dimensional boundaryless `C^∞` real manifolds. All results are proved under standard Lean axioms.

**Main declarations**

- `Manifold.transverse_of_isSubmersion_left`, `Manifold.transverse_of_isSubmersion_right`, `Manifold.isSubmersion_snd`, `Manifold.isSubmersion_const_unit`, `Manifold.isSubmersion_const_zero`: transversality against a smooth submersion, submersion of the second product projection, and submersion of constant maps to `Unit` and `Fin 0 → ℝ`.
- `LieGroupoid.ComposablePairs`, `LieGroupoid.composableModel`, `LieGroupoid.composablePairsHomeomorph`, `LieGroupoid.composablePairsDiffeomorph`: nominal embedded smooth fiber-product manifold `G^{(2)} = {(g, h) ∈ G × G | src g = tgt h}` with `PullbackGroupoid` charts and smooth multiplication `LieGroupoid.contMDiff_mul_composablePairs`.
- `LieGroupoid.composableTangentSubmodule`, `LieGroupoid.composableTangentEquiv`, `LieGroupoid.mulTangent`, `LieGroupoid.rightTransEquiv`: tangent fiber product, linearized multiplication, and right translation `ker(ds_{unit(tgt g)}) ≃ₗ[ℝ] ker(ds_g)`.
- `LieGroupoid.orbit`, `LieGroupoid.orbitSetoid`, `LieGroupoid.OrbitSpace`, `LieGroupoid.isotropyGroup_one_coe`, `LieGroupoid.isotropyGroup_inv_coe`, `LieGroupoid.isotropyGroup_mul_coe`: orbits, orbit quotient, and isotropy-group coercions on `LieGroupoid.isotropyGroup`.
- `LieGroupoid.discrete_orbit`, `LieGroupoid.ofLieAddGroup`, `LieGroupoid.action`, `LieGroupoid.realAddGroupoid`, `LieGroupoid.realPairGroupoid`: discrete orbit law, additive Lie group delooping, and action groupoids, plus `pair_*` / `ofLieGroupIsotropyEquiv` bridges and non-vacuity witnesses.
- `LieGroupoid.Morphism.toFunctor`: induced functor `M₁ ⥤ M₂` on `LieGroupoid.toCategoryGroupoid` from a smooth Lie groupoid morphism `G₁.Morphism G₂`.

**Literature-linked results**

- *theorem, exact match* — Smooth composable-pair manifold, tangent multiplication, right translations, orbits, and orbit spaces of Lie groupoids. (6 declarations; Mackenzie 2005; Moerdijk & Mrčun 2003; Mackenzie 1987)
- *theorem, exact match* — Structure maps and orbit identifications for pair, discrete, Lie-group, and action Lie groupoids. (8 declarations; Mackenzie 2005; Moerdijk & Mrčun 2003)

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 1987](https://doi.org/10.1017/cbo9780511661839), *Lie Groupoids and Lie Algebroids in Differential Geometry*


### Symplectic Groupoids and Smooth VB-Groupoids

`PaperLib.Geometry.LieGroupoidCourant.LieVBGroupoids` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/LieVBGroupoids.lean) · 49 public theorems · 18 definitions · 1,474 lines

This module develops the global differential-geometric theory of symplectic groupoids and smooth vector bundle groupoids (VB-groupoids) over boundaryless finite-dimensional smooth real manifolds, culminating in the tangent VB-groupoid `TG ⇉ TM`, its core identification with `ker(ds|_{u(M)})`, and smooth right-invariant vector fields. All results are proved under standard Lean axioms.

**Main declarations**

- `Manifold.SymplecticGroupoid`: symplectic groupoids `(G ⇉ M, ω)` with `eval₂_unit_eq_zero`, `mpullback_unit_omega`, `eval₂_inv_eq_neg`, `mpullback_inv_omega`, `pair`, and `stdPlanePair`.
- `Manifold.IsSubmersion.tangentMap`, `Manifold.IsImmersion.injective_mfderiv_tangentMap`: submersion and differential-injectivity properties of tangent maps.
- `Manifold.SmoothVBGroupoid`, `LieGroupoid.TGComposablePairs`, `LieGroupoid.tgMul`, `LieGroupoid.tangentComposableDiffeomorph`, `LieGroupoid.tangentLieGroupoid`, `LieGroupoid.tangentVBGroupoid`: smooth VB-groupoids, the tangent VB-groupoid `TG ⇉ TM`, its core (`tangentVBGroupoid_core_eq`, `tangentCoreEquiv`, `tangentVBGroupoid_coreAnchor_apply`), and `rightInvariantVectorField`.

**Literature-linked results**

- *theorem, exact match* — Multiplicative symplectic groupoids, pair symplectic groupoids, smooth VB-groupoids, and tangent groupoid multiplication. (6 declarations; Weinstein 1987; Gracia-Saz & Mehta 2009; Bursztyn, Cabrera & del Hoyo 2015; Mackenzie 2005)
- *theorem, exact match* — Tangent VB-groupoid structure and core identification with the Lie algebroid, plus smoothness of right-invariant lifts. (7 declarations; Weinstein 1987; Gracia-Saz & Mehta 2009; Bursztyn, Cabrera & del Hoyo 2015)

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Weinstein 1987](https://doi.org/10.1090/s0273-0979-1987-15473-5), *Symplectic groupoids and Poisson manifolds*; [Gracia-Saz & Mehta 2009](https://doi.org/10.1016/j.aim.2009.09.010), *Lie algebroid structures on double vector bundles and representation theory of Lie algebroids*; [Bursztyn, Cabrera & del Hoyo 2015](https://doi.org/10.1016/j.aim.2015.11.044), *Vector bundles over Lie groupoids and algebroids*


### Smooth Bivector Fields, Schouten–Nijenhuis Torsion, and Smooth Poisson Manifolds

`PaperLib.Geometry.LieGroupoidCourant.PoissonBivector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/PoissonBivector.lean) · 91 public theorems · 30 definitions · 1,460 lines

This module develops smooth bivector fields, alternating biderivations, Schouten–Nijenhuis self-bracket torsion, canonical smooth Poisson manifolds, morphisms, products, symplectic realizations, leafwise symplectic forms, and unconditional evenness of pointwise Poisson rank. All results are proved under standard Lean axioms.

**Main declarations**

- `Manifold.SmoothBivector`: smooth skew-adjoint bundle morphisms `π♯ : T^* M → T M`, module structures, `bivectorAt`, `vectorFieldOfOneForm`, `biderivation`, `isAlternatingBiderivation`, and `Manifold.smoothBivectorLinearEquiv`.
- `Manifold.SmoothBivector.schoutenTorsion`, `Manifold.SmoothBivector.koszulBracket`, `Manifold.SmoothBivector.schoutenTorsion_eq_zero_iff`, `Manifold.nonPoissonSmoothBivector`.
- `Manifold.PoissonManifold`, `Manifold.PoissonManifold.Hom`, `Manifold.PoissonManifold.prod`, `Manifold.PoissonManifold.ofSymplectic`, `Manifold.PoissonManifold.ofPoissonBracket`, `Manifold.poissonManifoldEquivBracket`.
- `Manifold.PoissonManifold.rankAt`, `Manifold.PoissonManifold.IsRegularPoisson`, `Manifold.PoissonManifold.leafSymplecticFormAt`, `Manifold.PoissonManifold.even_rankAt`.

**Literature-linked results**

- *theorem, exact match* — Smooth bivectors, sharp maps, Schouten torsion, Koszul one-form bracket, Poisson manifolds, and cotangent Lie algebroids. (8 declarations; Weinstein 1983; Lichnerowicz 1977; Vaisman 1994; Dufour & Zung 2005)
- *theorem, exact match* — Product Poisson brackets, symplectic rank formulas, leafwise symplectic form, and evenness of pointwise Poisson rank. (7 declarations; Weinstein 1983; Lichnerowicz 1977; Laurent-Gengoux, Pichereau & Vanhaecke 2012)

**Sources**: [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*; [Lichnerowicz 1977](https://doi.org/10.4310/jdg/1214433987), *Les variétés de Poisson et leurs algèbres de Lie associées*


### Lichnerowicz–Poisson Cohomology and Euclidean Separation Witnesses

`PaperLib.Geometry.LieGroupoidCourant.PoissonCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/PoissonCohomology.lean) · 25 public theorems · 15 definitions · 1,076 lines

This module develops all-degree Lichnerowicz–Poisson cohomology of smooth Poisson manifolds via the Lie–Rinehart de Rham complex of the cotangent Lie algebroid, establishes the canonical low-degree `ℝ`-linear isomorphisms in degrees `0` and `1`, and constructs the Euclidean Darboux (`ℝ²`) and linear `𝔰𝔬(3)*` (`ℝ³`) rank, regularity, and Casimir cohomology separation witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `Manifold.PoissonManifold.poissonCohomologyObj`, `Manifold.PoissonManifold.PoissonCohomology`: all-degree Lichnerowicz–Poisson cohomology `H^k_π(M)` defined as the Lie–Rinehart de Rham cohomology of `P.cotangentLieAlgebroid.Sections`.
- `Manifold.PoissonManifold.poissonCohomologyZeroEquiv`: canonical `ℝ`-linear isomorphism identifying `H^0_π(M)` with the Poisson center `P.isPoissonBracket.poissonCenter` of Casimir functions.
- `Manifold.PoissonManifold.oneCochainEquivDerivation`, `Manifold.PoissonManifold.cohomology1EquivFirstPoissonCohomology`, `Manifold.PoissonManifold.poissonCohomologyOneEquiv`: canonical `ℝ`-linear isomorphisms identifying degree-one cotangent Chevalley–Eilenberg cochains with smooth derivations and `H^1_π(M)` with `P.isPoissonBracket.FirstPoissonCohomology`.
- `Manifold.darbouxPoissonManifold`, `Manifold.rankAt_darbouxPoissonManifold`, `Manifold.isRegularPoisson_darbouxPoissonManifold`, `Manifold.darbouxPoissonCohomologyZeroEquivReal`: regular constant-rank-`2` Darboux plane on `ℝ²` with `H^0_π(ℝ²) ≃ₗ[ℝ] ℝ`.
- `Manifold.so3LiePoissonManifold`, `Manifold.rankAt_so3LiePoissonManifold_zero`, `Manifold.rankAt_so3LiePoissonManifold_single_zero`, `Manifold.not_isRegularPoisson_so3LiePoissonManifold`, `Manifold.linearIndependent_casimirs_so3LiePoissonManifold`: non-regular `𝔰𝔬(3)*` Lie–Poisson manifold on `ℝ³` with jumping rank (`0` vs `2`) and linearly independent Casimir classes.

**Literature-linked results**

- *theorem, exact match* — Lichnerowicz-Poisson cohomology, degree-0 Casimir and degree-1 outer-derivation identifications, Darboux and so(3)* models. (6 declarations; Lichnerowicz 1977; Weinstein 1983; Vaisman 1994)
- *theorem, exact match* — Degree-0/1 cohomology calculations separating constant Darboux Casimirs from the non-regular so(3)* Lie-Poisson structure. (7 declarations; Lichnerowicz 1977; Vaisman 1994; Laurent-Gengoux, Pichereau & Vanhaecke 2012)

**Sources**: [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Lichnerowicz 1977](https://doi.org/10.4310/jdg/1214433987), *Les variétés de Poisson et leurs algèbres de Lie associées*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*


### Symplectic Leaves, Regular Foliations, and Rank Lower Semicontinuity on Poisson Manifolds

`PaperLib.Geometry.LieGroupoidCourant.PoissonManifolds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LieGroupoidCourant/PoissonManifolds.lean) · 40 public theorems · 18 definitions · 1,272 lines

This module develops the local and immersed-submanifold geometry of Hausdorff, finite-dimensional, boundaryless smooth Poisson manifolds under standard Lean axioms:

1. **Rank lower semicontinuity and regular symplectic foliations**: openness of `{x | r ≤ P.rankAt x}`, `eventually_rankAt_le`, smoothness and involutivity of constant-rank characteristic distributions (`isContMDiffDistribution_characteristicDist`, `isInvolutiveDistribution_characteristicDist`), and Frobenius flat charts flattening the characteristic distribution (`exists_flatChart_characteristicDist`).
2. **Diffeomorphism transport, open restriction, and product rank**: pushforward `PoissonManifold.transport` and Poisson morphisms `transportHom`, `transportSymmHom`, open restriction `restrictOpens` with inclusion `subtypeValHom`, and the product rank formula `rankAt_prod`.
3. **Immersed symplectic leaves and concrete witnesses**: `IsSymplecticLeaf` and `SymplecticLeaf`, integral-manifold and rank characterizations (`IsSymplecticLeaf.isIntegralManifold`, `IsSymplecticLeaf.rankAt_eq`), equivalence with Poisson immersions whose tangent range equals the characteristic distribution (`isSymplecticLeaf_iff_isPoissonSmoothMap`), full-dimensional leaves on connected symplectic manifolds (`isSymplecticLeaf_id_ofSymplectic`), and concrete leaves of jumping dimensions (`0` at the origin and `2` on `S²`) for `𝔰𝔬(3)*` alongside the Darboux plane leaf (`ℝ²`).

**Public declarations** (extracted from source; the module docstring lists none)

`eventually_rankAt_le`, `isOpen_le_rankAt`, `isContMDiffDistribution_characteristicDist`, `isInvolutiveDistribution_characteristicDist`, `exists_flatChart_characteristicDist`, `transport`, `bracket_transport_apply`, `transportHom`, `transportHom_apply`, `transportSymmHom`, `transportSymmHom_apply`, `transport_sharp_apply`, `transport_bivectorAt_apply`, `rankAt_transport`, `restrictOpens`, `bracket_restrictOpens_apply`, `restrictOpens_sharp_apply`, `restrictOpens_bivectorAt_apply`, `subtypeValHom`, `subtypeValHom_apply`, `rankAt_restrictOpens`, `rankAt_prod`, `IsSymplecticLeaf`, `SymplecticLeaf`, `IsSymplecticLeaf.isIntegralManifold`, `IsSymplecticLeaf.rankAt_eq`, `isSymplecticLeaf_iff_isPoissonSmoothMap`, `IsSymplecticLeaf.toPoissonHom`, `IsSymplecticLeaf.toPoissonHom_apply`, `SymplecticLeaf.toPoissonHom`, `SymplecticLeaf.toPoissonHom_apply`, `SymplecticLeaf.rankAt_eq`, `isSymplecticLeaf_id_ofSymplectic`, `darbouxPlaneSymplecticForm`, `darbouxPlaneSymplecticForm_eval₂`, `isSymplectic_darbouxPlaneSymplecticForm`, `darbouxSymplecticLeaf`, `darbouxSymplecticLeaf_Carrier`, `darbouxSymplecticLeaf_form`, `darbouxSymplecticLeaf_map` …

**Literature-linked results**

- *theorem, exact match* — Transport and open restriction of Poisson structures, immersed symplectic leaves, and Darboux leaf models. (5 declarations; Weinstein 1983; Vaisman 1994; Moerdijk & Mrčun 2003)
- *theorem, exact match* — Lower semicontinuity of rank, involutivity of characteristic distributions, and jumping origin/sphere leaves on so(3)*. (7 declarations; Weinstein 1983; Vaisman 1994; Dufour & Zung 2005)

**Sources**: [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Dufour & Zung 2005](https://doi.org/10.1007/b137493), *Poisson Structures and Their Normal Forms*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*


