# Surface

Area `PaperLib.LowDimTopology.Surface` of DeepMind's PaperLib: 5 modules, 359 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CirclePairMobius` | 129 | The Second Finite Subset Hyperspace of the Circle as the Compact Möbius Band |
| `HyperbolicCollarMcShane/CollarPantsIdentity` | 92 | Hyperbolic Hexagon Trigonometry, Keen–Halpern–Buser Collar Lemma, and Bowditch–McShane Identity |
| `HyperbolicStructure` | 3 | Two-Dimensional Hyperbolic Geometric Structures |
| `MobiusBand` | 66 | The Compact Möbius Band as a Smooth Manifold with Boundary |
| `SymplecticDehnTwist/IntersectionDehnTwist` | 69 | Symplectic Intersection Form and Algebraic Dehn Twists in $\mathrm{Sp}_{2g}(\mathbb{Z})$ |

### The Second Finite Subset Hyperspace of the Circle as the Compact Möbius Band

`PaperLib.LowDimTopology.Surface.CirclePairMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/CirclePairMobius.lean) · 129 public theorems · 29 definitions · 1,496 lines

This module formalizes Morton's theorem identifying $\mathrm{Exp}_2(S^1)$ (`TopologicalSpace.FiniteSubsets Circle 2`) with the compact Möbius band `PaperLib.LowDimTopology.MobiusBand`, together with the universal covering square, equivariance under $N = \mathbb{Z} \rtimes S_2 \trianglelefteq G = \mathbb{Z}^2 \rtimes S_2$, boundary and stratum identifications, local sections, compatible atlas charts, and witnesses. No global `ChartedSpace` or `IsManifold` instance is attached to `FiniteSubsets Circle 2`.

**Main declarations**

- `circleCovering`, `isCoveringMap_circleCovering`, `torusCovering`, `isCoveringMap_torusCovering`, `isQuotientMap_torusCovering`: universal covers $\mathbb{R} \to S^1$ and $\mathbb{R}^2 \to S^1 \times S^1$.
- `foldToUnit`, `torusToStrip`, `stripSection`, `isClosedEmbedding_stripSection`, `isQuotientMap_torusToStrip`: Morton's folding map and closed strip section.
- `TorusDeckGroup`, `torusDeckAct`, `stripDeckSubgroup`, `stripDeckNu`, `stripDeckRho`, `torusToStrip_torusDeckAct`, `torusToStrip_eq_iff`: deck actions of $G$ and $N$.
- `circleProdToFiniteSubsets`, `circleTwoHomeomorphMobius`, `morton_commutative_square`, `stripToCircleTwo`, `isCoveringMap_stripToCircleTwo`: $\mathrm{Exp}_2(S^1) \simeq_t M$.
- `PaperLib.TopologicalSpace.FiniteSubsets.compl_openStratum_two`, `circleTwoHomeomorphMobius_symm_image_boundary`, `circleTwoHomeomorphMobius_symm_image_interior`: boundary and open stratum.
- `prop_q_local_invert`, `prop_q_local_invert_transition`, `cor_q_local_invert`, `circleAngleChart`, `torusRectChart`, `prop_mobius_atlas`: local sections and product charts.
- `antipodalPairCircle`: antipodal pair interior witness.
- `\label{sec:lowdim-surf-circle-second-mobius}`, formalizing Morton's symmetric-square identification of the Möbius band (H. R. Morton, *Symmetric products of the circle*, Proc. Cambridge Philos. Soc. 63 (1967), 349–352):
- `\label{def:csm-circle-torus-cover}`: `circleCovering`, `circleCovering_def`, `circleCovering_apply`, `torusCovering`, `torusCovering_def`, `torusCovering_apply`.
- `\label{prop:csm-covering-maps}`: `continuous_circleCovering`, `circleCovering_zero`, `circleCovering_half`, `circleCovering_add_int`, `circleCovering_add_one`, `circleCovering_eq_iff`, `circleCovering_surjective`, `isCoveringMap_circleCovering`, `isQuotientMap_circleCovering`, `circleCovering_injOn_Ioo`, `continuous_torusCovering`, `torusCovering_surjective`, `torusCovering_eq_iff`, `isCoveringMap_torusCovering`, `isQuotientMap_torusCovering`, `torusCovering_injOn_Ioo_prod`.
- `\label{def:csm-fold-strip}`: `foldToUnit`, `foldToUnit_def`, `foldToUnit_apply`, `torusToStrip`, `torusToStrip_def`, `torusToStrip_fst_val`, `torusToStrip_snd`, `stripSection`, `stripSection_def`, `stripSection_apply`.
- `\label{prop:csm-fold-properties}`: `foldToUnit_nonneg`, `foldToUnit_le_one`, `foldToUnit_mem_Icc`, `foldToUnit_eq_self`, `foldToUnit_add_two`, `foldToUnit_add_two_mul_int`, `foldToUnit_neg`, `foldToUnit_add_one`, `continuous_foldToUnit`, `foldToUnit_eq_iff`.
- `\label{prop:csm-strip-section}`: `continuous_torusToStrip`, `torusToStrip_surjective`, `continuous_stripSection`, `torusToStrip_stripSection`, `torusToStrip_comp_stripSection`, `isClosedEmbedding_stripSection`, `isQuotientMap_torusToStrip`.
- `\label{def:csm-deck-groups}`: `torusSwapHom`, `torusSwapHom_apply`, `TorusDeckGroup`, `torusDeckAct`, `torusDeckAct_def`, `torusDeckAct_apply`, `stripSumHom`, `stripSumHom_apply`, `stripDeckSubgroup`, `stripDeckSubgroup_def`, `mem_stripDeckSubgroup_iff`, `normal_stripDeckSubgroup`, `stripDeckNu`, `stripDeckRho`, `stripDeckNu_apply`, `stripDeckRho_apply`, `intNegHom`, `StripDeckIsoGroup`, `stripDeckSubgroupEquiv`.
- `\label{prop:csm-deck-equivariance}`: `torusDeckAct_one`, `torusDeckAct_mul`, `torusDeckAct_continuous`, `contDiff_torusDeckAct`, `torusDeckHomeomorph`, `torusDeckHomeomorph_apply`, `torusDeckHomeomorph_symm`, `closure_stripDeckNu_stripDeckRho`, `torusToStrip_torusDeckAct`, `torusToStrip_eq_iff`, `torusCovering_torusDeckAct`.
- `\label{thm:csm-morton-homeomorph}`: `circleProdToFiniteSubsets`, `circleProdToFiniteSubsets_def`, `circleProdToFiniteSubsets_apply`, `coe_circleProdToFiniteSubsets`, `circleProdToFiniteSubsets_swap`, `circleProdToFiniteSubsets_eq_iff`, `circleProdToFiniteSubsets_torusCovering_torusDeckAct`, `continuous_circleProdToFiniteSubsets`, `isQuotientMap_circleProdToFiniteSubsets`, `circleProdToFiniteSubsets_torusCovering_eq_iff`, `mobiusProj_comp_torusToStrip_eq_iff`, `circleTwoHomeomorphMobius`, `circleTwoHomeomorphMobius_torusCovering`, `morton_commutative_square`, `circleTwoHomeomorphMobius_symm_proj`, `stripToCircleTwo`, `stripToCircleTwo_def`, `stripToCircleTwo_apply`, `stripToCircleTwo_comp_torusToStrip`, `isCoveringMap_stripToCircleTwo`, `stripToCircleTwo_surjective`, `isQuotientMap_stripToCircleTwo`.
- `\label{thm:csm-boundary-stratum}`: `PaperLib.TopologicalSpace.FiniteSubsets.compl_openStratum_two`, `PaperLib.TopologicalSpace.FiniteSubsets.openStratum_two_eq_compl_range_singleton`, `circleTwoHomeomorphMobius_symm_boundaryPoint`, `boundaryHomeomorphCircle_circleTwoHomeomorphMobius`, `circleTwoHomeomorphMobius_symm_image_boundary`, `circleTwoHomeomorphMobius_symm_image_boundary_eq_compl`, `circleProdToFiniteSubsets_image_diagonal`, `circleTwoHomeomorphMobius_symm_image_boundary_eq_image_diagonal`, `circleTwoHomeomorphMobius_symm_image_interior`.
- `\label{prop:q_local_invert}`: `prop_q_local_invert`, `prop_q_local_invert_transition`, `prop_q_local_invert_strip_transition`.
- `\label{cor:q_local_invert}`: `cor_q_local_invert`.
- `\label{prop:mobius_atlas}`: `circleTwoHalfChartFalse`, `circleTwoHalfChartTrue`, `circleTwoHalfChartFalse_def`, `circleTwoHalfChartTrue_def`, `circleTwoHalfChartFalse_apply`, `circleTwoHalfChartTrue_apply`, `circleTwoHalfChartFalse_source`, `circleTwoHalfChartTrue_source`, `circleAngleChart`, `circleAngleChart_source`, `circleAngleChart_target`, `circleAngleChart_apply_circleCovering`, `circleAngleChart_symm_apply`, `torusRectChart`, `torusRectChart_def`, `torusRectChart_source`, `torusRectChart_target`, `torusRectChart_apply_torusCovering`, `torusRectChart_symm_apply`, `prop_mobius_atlas`, `continuous_factored_iff_of_symmetric`, `prop_mobius_atlas_halfChart_compat`.
- `\label{prop:csm-witnesses}`: `antipodalPairCircle`, `antipodalPairCircle_def`, `coe_antipodalPairCircle`, `antipodalPairCircle_mem_openStratum`, `circleTwoHomeomorphMobius_antipodalPairCircle`, `isInteriorPoint_circleTwoHomeomorphMobius_antipodalPairCircle`, `circleTwoHomeomorphMobius_singleton_one`, `isBoundaryPoint_circleTwoHomeomorphMobius_singleton_one`, `singleton_one_notMem_openStratum`.

**Literature-linked results**

- *theorem, exact match* — Morton's identification of the unordered 2-point symmetric product Exp_2(S^1) with the compact Möbius band, deck group Z x| S_2, commutative covering square, boundary-to-diagonal bijection, and local strip charts. (17 declarations; Morton 1967)

**Sources**: [Morton 1967](https://doi.org/10.1017/s0305004100041256), *Symmetric products of the circle*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Hyperbolic Hexagon Trigonometry, Keen–Halpern–Buser Collar Lemma, and Bowditch–McShane Identity

`PaperLib.LowDimTopology.Surface.HyperbolicCollarMcShane.CollarPantsIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/HyperbolicCollarMcShane/CollarPantsIdentity.lean) · 92 public theorems · 26 definitions · 1,380 lines

Flags: 8 formalization caveats

This module formalizes three foundational results in hyperbolic surface geometry over standard Lean axioms:

1. **Right-angled hyperbolic hexagon trigonometry and Fenchel–Nielsen counts**: From `TauCeti.Hyperboloid.hexagonSeamLength` and `TauCeti.Hyperboloid.pantsSeamLength`, we prove the hyperbolic sine law and dual cosine law of a right-angled hyperbolic hexagon, deduce pair-of-pants uniqueness (`pantsSeamTriple_injective`) from the three orthogeodesic seam lengths, and establish exact pants-decomposition and Fenchel–Nielsen coordinate counts for closed (`g ≥ 2`) and bordered/punctured (`2g + n ≥ 3`) surfaces.
2. **Keen–Halpern–Buser collar lemma and intersecting-geodesics inequality**: Defining `collarHalfWidth ℓ := Real.arsinh (1 / Real.sinh (ℓ / 2))` and `collarArea ℓ := 2 * ℓ * Real.sinh (collarHalfWidth ℓ)` directly, we prove monotonicity and the area bound `0 < collarArea ℓ < 4`, distinct-cuff separation `collarHalfWidth ℓ₁ + collarHalfWidth ℓ₂ < pantsSeamLength ℓ₁ ℓ₂ ℓ₃` and return-arc embeddedness `2 * collarHalfWidth ℓ₁ < pantsReturnArcLength ℓ₁ ℓ₂ ℓ₃`, actual metric disjointness in `TauCeti.hyperboloid (EuclideanSpace ℝ (Fin 2))` (`keenHalpern_hyperbolicCollar_widthArsinh`), and the universal intersecting-geodesics bound `1 ≤ sinh (ℓα / 2) * sinh (ℓβ / 2)` (`intersectingGeodesics_sinhProduct_geOne`) together with hyperboloid collar-crossing forms.
3. **Bowditch–McShane identity on once-punctured hyperbolic tori**: For any reduced `FrickeMarkoffTriple`, we construct the canonical binary Markoff tree `MarkoffGeodesic`, connect `TauCeti.positiveMarkoffTriples` to rescaled Fricke triples (instantiated on `modularTorusTriple` and the non-symmetric continuous witness `nonSymmetricTorusTriple`), prove the exact Bowditch weight telescoping identity and sharp leaf discrepancy bound, show geometric contraction of the boundary remainder, and deduce `mcShaneIdentity_puncturedTorus_seriesOne`.

**Public declarations** (extracted from source; the module docstring lists none)

`sinh_hexagonSeamLength`, `sinh_pantsSeamLength`, `hexagon_sine_law`, `hexagon_dual_cosine_law`, `hexagon_dual_cosine_law_fst`, `hexagon_dual_cosine_law_snd`, `hexagonSeamTriple_injective`, `pants_dual_cosine_law`, `pantsSeamTriple_injective`, `pantsCount`, `pantsCount_def`, `pantsCuffCount`, `pantsCuffCount_def`, `fenchelNielsenDim`, `fenchelNielsenDim_def`, `borderedPantsCount`, `borderedPantsCount_def`, `borderedInteriorCuffCount`, `borderedInteriorCuffCount_def`, `borderedFenchelNielsenDim`, `borderedFenchelNielsenDim_def`, `three_mul_pantsCount_eq_two_mul_cuffCount`, `fenchelNielsenDim_eq_two_mul_cuffCount`, `eulerChar_closed_eq_neg_pantsCount`, `three_mul_borderedPantsCount_eq`, `borderedFenchelNielsenDim_eq_two_mul`, `eulerChar_bordered_eq_neg_pantsCount`, `borderedPantsCount_zero_right`, `borderedInteriorCuffCount_zero_right`, `borderedFenchelNielsenDim_zero_right`, `fenchelNielsen_concreteCounts`, `collarHalfWidth`, `collarHalfWidth_def`, `collarHalfWidth_pos`, `sinh_collarHalfWidth`, `sinh_mul_sinh_collarHalfWidth`, `cosh_collarHalfWidth`, `collarHalfWidth_strictAnti`, `collarArea`, `collarArea_def` …

**Literature-linked results**

- *theorem, exact match* — Right-angled hyperbolic hexagon sine and dual cosine rules, uniqueness of a hyperbolic pair of pants up to cuff lengths, and Fenchel–Nielsen counts 2g-2, 3g-3, 6g-6. (10 declarations; Buser 2010)
- *theorem, exact match* — Keen–Halpern–Buser collar lemma: sharp half-width w(l) = arsinh(1 / sinh(l/2)), collar area &lt; 4, and intersecting-geodesics bound sinh(l1/2) sinh(l2/2) >= 1. (7 declarations; Keen 1974; Buser 1978; Halpern 1981; Buser 2010)
- *theorem, exact match* — McShane's identity sum_{gamma} 1 / (1 + exp(l(gamma))) = 1/2 on once-punctured hyperbolic tori via Bowditch's Markoff-triple binary tree proof. (9 declarations; McShane 1998; Bowditch 1996)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Keen 1974](https://doi.org/10.1515/9781400881642-021), *Collars on Riemann surfaces*; [Buser 1978](https://doi.org/10.1007/bf01168048), *The collar theorem and examples*; [Halpern 1981](https://doi.org/10.1112/blms/13.2.141), *A Proof of the Collar Lemma*; [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [McShane 1998](https://doi.org/10.1007/s002220050235), *Simple geodesics and a series constant over Teichmuller space*; [Bowditch 1996](https://doi.org/10.1112/blms/28.1.73), *A Proof of McShane's Identity Via Markoff Triples*


### Two-Dimensional Hyperbolic Geometric Structures

`PaperLib.LowDimTopology.Surface.HyperbolicStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/HyperbolicStructure.lean) · 3 public theorems · 1 definitions · 117 lines

This module defines two-dimensional hyperbolic geometric structures on topological spaces as orbit quotients `ℍ² / Γ` of `TauCeti.UpperHalfSpace ℝ` under free, properly discontinuous subgroups of Riemannian isometries, proves that `TauCeti.UpperHalfSpace ℝ` itself carries such a structure, and deduces local path connectedness under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.HasGeometricStructure2DHyperbolic`: predicate asserting that a topological space `S` is homeomorphic to `ℍ² / Γ` for a subgroup `Γ ≤ TauCeti.Isom 𝓘(ℝ, WithLp 2 (ℝ × ℝ)) (TauCeti.UpperHalfSpace ℝ)` acting freely and properly discontinuously on `TauCeti.UpperHalfSpace ℝ`.

**Main results**

- `PaperLib.LowDimTopology.hasGeometricStructure2DHyperbolic_def`: definitional equivalence for `HasGeometricStructure2DHyperbolic`.
- `PaperLib.LowDimTopology.hasGeometricStructure2DHyperbolic_upperHalfSpace`: the model hyperbolic plane `TauCeti.UpperHalfSpace ℝ` carries a two-dimensional hyperbolic geometric structure.
- `PaperLib.LowDimTopology.HasGeometricStructure2DHyperbolic.locallyPathConnectedSpace`: any topological space carrying a two-dimensional hyperbolic geometric structure is locally path connected.

**Sources**: [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### The Compact Möbius Band as a Smooth Manifold with Boundary

`PaperLib.LowDimTopology.Surface.MobiusBand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/MobiusBand.lean) · 66 public theorems · 20 definitions · 1,281 lines

This module constructs the compact Möbius band `PaperLib.LowDimTopology.MobiusBand` as the quotient of the closed infinite strip `PaperLib.LowDimTopology.MobiusStrip = Set.Icc (0 : ℝ) 1 × ℝ` by the free and properly discontinuous glide reflection action `PaperLib.LowDimTopology.glideAct` of `ℤ`: `k • (u, v) = (u, v + k)` for even `k`, and `(1 - u, v + k)` for odd `k`.

**Main declarations**

- `PaperLib.LowDimTopology.MobiusStrip`, `PaperLib.LowDimTopology.glideAct`, `PaperLib.LowDimTopology.glideSetoid`: the infinite strip `[0, 1] × ℝ`, the glide reflection action of `ℤ`, and the induced equivalence relation.
- `PaperLib.LowDimTopology.MobiusBand`, `PaperLib.LowDimTopology.MobiusBand.proj`, `PaperLib.LowDimTopology.MobiusBand.lift`, `PaperLib.LowDimTopology.MobiusBand.ind`: the quotient Möbius band and its universal quotient API.
- `PaperLib.LowDimTopology.MobiusBand.isQuotientMap_proj`, `PaperLib.LowDimTopology.MobiusBand.isOpenQuotientMap_proj`, `PaperLib.LowDimTopology.MobiusBand.isOpenMap_proj`, `PaperLib.LowDimTopology.MobiusBand.isCoveringMap_proj`, `PaperLib.LowDimTopology.MobiusBand.instCompactSpace`, `PaperLib.LowDimTopology.MobiusBand.instT2Space`, `PaperLib.LowDimTopology.MobiusBand.instPathConnectedSpace`, `PaperLib.LowDimTopology.MobiusBand.instConnectedSpace`, `PaperLib.LowDimTopology.MobiusBand.instSecondCountableTopology`: covering and topological properties.
- `PaperLib.LowDimTopology.MobiusBand.stripChartFalse`, `PaperLib.LowDimTopology.MobiusBand.stripChartTrue`, `PaperLib.LowDimTopology.MobiusBand.instChartedSpace`, `PaperLib.LowDimTopology.MobiusBand.instIsManifold`: explicit half-space atlas and `C^n` (`n : ℕ∞ω`, including `∞`) manifold-with-boundary structure.
- `PaperLib.LowDimTopology.MobiusBand.isInteriorPoint_iff`, `PaperLib.LowDimTopology.MobiusBand.isBoundaryPoint_iff`, `PaperLib.LowDimTopology.MobiusBand.boundaryPoint`, `PaperLib.LowDimTopology.MobiusBand.core`, `PaperLib.LowDimTopology.MobiusBand.boundaryHomeomorphCircle`: interior/boundary characterization, core circle, and boundary homeomorphism with `Circle`.
- `PaperLib.LowDimTopology.MobiusBand.instNontrivial`, `PaperLib.LowDimTopology.MobiusBand.not_boundarylessManifold`, `PaperLib.LowDimTopology.MobiusBand.proj_zero_zero_eq_one_one`, `PaperLib.LowDimTopology.MobiusBand.proj_zero_zero_ne_zero_one`: positive and negative witnesses.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Symplectic Intersection Form and Algebraic Dehn Twists in $\mathrm{Sp}_{2g}(\mathbb{Z})$

`PaperLib.LowDimTopology.Surface.SymplecticDehnTwist.IntersectionDehnTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/SymplecticDehnTwist/IntersectionDehnTwist.lean) · 69 public theorems · 14 definitions · 1,382 lines

This module develops the standard rank-$2g$ unimodular symplectic homology lattice $(H_1(\Sigma_g; \mathbb{Z}), \omega)$, algebraic Dehn-twist transvections $T_a$, and the Humphries--Lickorish $2g + 1$ generator theorem for $\mathrm{Sp}_{2g}(\mathbb{Z})$ under standard Lean axioms:

1. **Unimodular symplectic intersection pairing**:
- `sympIntersectionForm g` and `sympIntersectionAlt g` define the standard alternating bilinear pairing $\omega(x, y) = (J_{\mathrm{fin}}(g, \mathbb{Z}) *ᵥ x) \cdot y$ on $\mathbb{Z}^{2g}$, together with `surfaceHomologyIntersectionForm g` on `Additive (Group.Abelianization (TauCeti.SurfaceGroup.Orientable g 0))` via `surfaceHomologyAddEquiv g` (transported from `TauCeti.SurfaceGroup.Orientable.closedAbelianizationEquiv g`).
- Symplectic basis identities on `meridianClass g i` ($a_i$) and `longitudeClass g j` ($b_j$), nondegeneracy, unimodular dual representation, and primitivity `IsPrimitiveClass g a`.
2. **Algebraic Dehn-twist transvections**:
- `algebraicDehnTwist a` ($T_a \in \mathrm{Sp}_{2g}(\mathbb{Z})$), `algebraicDehnTwistSp a` (in `Matrix.symplecticGroup (Fin g) ℤ`), and `algebraicDehnTwistEquiv a`.
- Action $T_a(x) = x + \omega(x, a) a$, preservation of $\omega$, sign invariance $T_{-a} = T_a$, inverse and integer power laws, conjugation $f T_a f^{-1} = T_{f(a)}$, commutativity characterization $T_a T_b = T_b T_a \iff \omega(a, b) = 0$, and the Artin braid relation $T_a T_b T_a = T_b T_a T_b$ whenever $|\omega(a, b)| = 1$.
3. **Humphries--Lickorish $2g + 1$ curves and generation of $\mathrm{Sp}_{2g}(\mathbb{Z})$**:
- `HumphriesCurveIndex g` (of cardinality $2g + 1$ for $g \ge 2$) and `humphriesHomologyClass g`, with primitivity, injectivity, and $E_{2g}$ intersection graph braid/commutativity relations.
- Surjective generation of `TauCeti.GLSymplecticFin g ℤ` and `Matrix.symplecticGroup (Fin g) ℤ`, together with the surjectivity criterion for symplectic representations, packaged in `dehnTwists_braidRelation_generateSp2g` along with explicit witnesses for $g = 1, 2, 3$.

**Public declarations** (extracted from source; the module docstring lists none)

`sympIntersectionForm`, `sympIntersectionForm_apply`, `sympIntersectionForm_eq_neg_dotProduct_mulVec`, `sympIntersectionForm_self`, `sympIntersectionForm_skew`, `sympIntersectionAlt`, `sympIntersectionAlt_apply`, `meridianClass`, `longitudeClass`, `meridianClass_def`, `longitudeClass_def`, `sympIntersectionForm_meridian_longitude`, `sympIntersectionForm_longitude_meridian`, `sympIntersectionForm_meridian_meridian`, `sympIntersectionForm_longitude_longitude`, `sympIntersectionForm_nondegenerate`, `sympIntersectionForm_dual_exists`, `IsPrimitiveClass`, `isPrimitiveClass_iff`, `isPrimitiveClass_iff_exists_right`, `IsPrimitiveClass.ne_zero`, `IsPrimitiveClass.neg`, `isPrimitiveClass_meridian`, `isPrimitiveClass_longitude`, `isPrimitiveClass_meridian_sub`, `surfaceHomologyAddEquiv`, `surfaceHomologyAddEquiv_ofMul_of_a`, `surfaceHomologyAddEquiv_ofMul_of_b`, `surfaceHomologyIntersectionForm`, `surfaceHomologyIntersectionForm_apply`, `surfaceHomologyIntersectionForm_self`, `surfaceHomologyIntersectionForm_skew`, `surfaceHomologyIntersectionForm_a_b`, `surfaceHomologyIntersectionForm_nondegenerate`, `algebraicDehnTwist`, `algebraicDehnTwist_def`, `algebraicDehnTwist_mulVec`, `symplectic_mulVec_preserves_form`, `algebraicDehnTwist_preserves_form`, `algebraicDehnTwist_neg` …

**Literature-linked results**

- *theorem, exact match* — Symplectic transvection formula T_a(x) = x + omega(x, a)a, equivariance under Sp(2g, Z), commutation criterion omega(a, b) = 0, and Artin braid relation when omega(a, b) = +/-1. (8 declarations; Farb & Margalit 2011)
- *theorem, close match* — Surjectivity of the symplectic action generated by the 2g + 1 Humphries–Lickorish curve transvections onto Sp(2g, Z) together with their braid and commutation relations. (5 declarations; Lickorish 1964; Humphries 1979; Farb & Margalit 2011)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Lickorish 1964](https://doi.org/10.1017/s030500410003824x), *A finite set of generators for the homeotopy group of a 2-manifold*; [Humphries 1979](https://doi.org/10.1007/bfb0063188), *Generators for the mapping class group*


