# Toric

Area `PaperLib.Geometry.Toric` of DeepMind's PaperLib: 27 modules, 1,450 public theorems, 331 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CartierDivisor` | 60 | Compatible Local Characters, Cartier–Weil Comparison, and the Quadric Cone Divisor |
| `DedekindTodd` | 39 | Higher-Dimensional Todd Coefficients and Generalized Dedekind Sum Transitions |
| `FultonSubdivision` | 50 | Fulton Unimodular Star-Subdivision of Simplicial Lattice Cones |
| `LatticeConeChain` | 97 | Ordered Simplicial Lattice Cones, Dual Bases, Cone Characters, and Cone Chains |
| `LowPerimeter` | 12 | Low-Perimeter Classification on Smooth Complete Planar Toric Surfaces |
| `NewtonPolygon` | 91 | Planar Toric Newton Polygons, Circumscribing Polygons, and Anticanonical Perimeter Formula |
| `NewtonPolyhedron/Basic` | 33 | Newton Polyhedra, Dickson Reduction, and Facet Presentations |
| `NewtonPolyhedron/DualFan` | 57 | Dual Fans, Support Minima, and Face Correspondence for Newton Polyhedra |
| `NormalFan` | 47 | Normal Fans of Facet Polytopes and Delzant Regularity |
| `PlanarCone` | 100 | Planar Two-Ray Cones and Computable Hilbert Bases |
| `PlanarFan` | 79 | Complete Planar Toric Fans, Fake Toric Projective Planes, and Toric Contractions |
| `PommersheimCocycle` | 10 | Pommersheim's Todd Cocycle Theorem and Dedekind-Cone Integrality |
| `ReflexivePolytope/Basic` | 93 | Reflexive Lattice Polytopes, Polar Duality, and Structural Characterizations |
| `ReflexivePolytope/BatyrevHodge` | 82 | Batyrev's Stringy Hodge Invariants and Mirror Symmetry |
| `ReflexivePolytope/Duality` | 44 | Face-Lattice Anti-Isomorphism, Dimension Duality, and Unimodular Invariance |
| `ReflexivePolytope/Examples` | 26 | Concrete Calabi–Yau Reflexive Polytopes and Sharpness Witnesses |
| `ReflexivePolytope/SpanningFan` | 36 | Spanning (Face) Fans, Completeness, Normal Fan Duality, and Regularity |
| `RegularRefinement` | 14 | Regular Refinements of Arbitrary Rational Polyhedral Fans |
| `SemiFanoBlowup` | 80 | Semi-Fano Planar Toric Fans and Star-Subdivision Bounds |
| `SimplicialCone` | 53 | Simplicial Toric Cones, Ray Sublattices, and Cone Multiplicity |
| `SimplicialRefinement` | 13 | Simplicial Refinements of Arbitrary Rational Polyhedral Fans |
| `SmoothFanTwelve` | 16 | The Number-12 Identity and Dual Edge Chain for Smooth Complete Planar Toric Fans |
| `SupportDisjointness` | 43 | Rational Support Functions, Support Disjointness, Fan Refinements, and Conical Monge–Ampère |
| `SupportFunction` | 98 | Integral Support Functions, Divisorial Polyhedra, and Convexity Criteria on Toric Fans |
| `SymplecticPotentials` | 85 | One-Dimensional Guillemin–Abreu–Mabuchi Toric Symplectic Potentials |
| `ToddSeries` | 40 | Brion–Vergne Lattice-Cone Todd Series and Primitive Localization |
| `WeilDivisor` | 52 | Torus-Invariant Weil and Cartier Divisors, Class Group, and Picard Group |

### Compatible Local Characters, Cartier–Weil Comparison, and the Quadric Cone Divisor

`PaperLib.Geometry.Toric.CartierDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/CartierDivisor.lean) · 60 public theorems · 15 definitions · 925 lines

For a finite fan `Φ` in an integral lattice `i : N →+ V` (`TauCeti.Toric.Fan i`), this module develops compatible local character systems on `N_σ`, proves the Cartier–Weil comparison theorem across arbitrary, regular, simplicial, and full-dimensional fans, and computes the divisor groups of the singular planar quadric cone fan:

- **Local characters and Cartier isomorphism**: `coneSublattice_mono`, `coneSublatticeInclusion`, direct-summand extension `exists_character_restrict_coneSublattice`, and the canonical isomorphism `localCharacterGroupEquivCartier : Φ.LocalCharacterGroup ≃+ Φ.cartierSubgroup`.
- **Regularity, simplicial `ℚ`-Cartier finiteness, and Picard torsion-freeness**: Cartier–Weil equality (`IsRegular.isCartierDivisor`, `IsRegular.picardEquivClass`), cone-multiplicity scaling and finite torsion cokernels (`fanMultiplicityProd`, `classQuotientPicardEquiv`), and `hasUniqueDiv_toricPicardGroup_of_exists_span_eq_top`.
- **Planar quadric cone divisor computation**: `quadricConeFan` with rays `quadricRay₁` and `quadricRay₂`, `isCartierDivisor_quadricConeFan_iff`, `quadricConeClassGroupEquiv` (`Cl ≃+ ZMod 2`), and `Subsingleton quadricConeFan.CartierPicardGroup`.

**Main declarations**

- `TauCeti.Toric.coneSublattice_mono`, `TauCeti.Toric.coneSublatticeInclusion`, `TauCeti.Toric.exists_character_restrict_coneSublattice`, `TauCeti.Toric.Fan.IsCompatibleLocalCharacter`, `TauCeti.Toric.Fan.localCharacterSubgroup`, `TauCeti.Toric.Fan.LocalCharacterGroup`, `TauCeti.Toric.Fan.localCharacterGroupEquivCartier`.
- `TauCeti.Toric.Fan.IsRegular.isCartierDivisor`, `TauCeti.Toric.Fan.IsRegular.cartierSubgroup_eq_top`, `TauCeti.Toric.Fan.IsRegular.picardEquivClass`, `TauCeti.Toric.Fan.fanMultiplicityProd`, `TauCeti.Toric.Fan.IsSimplicial.fanMultiplicityProd_nsmul_mem_cartierSubgroup`, `TauCeti.Toric.Fan.IsSimplicial.finite_quotient_cartierSubgroup`, `TauCeti.Toric.Fan.classQuotientPicardEquiv`, `TauCeti.Toric.Fan.IsSimplicial.finite_quotient_picardRange`, `TauCeti.Toric.Fan.hasUniqueDiv_toricPicardGroup_of_exists_span_eq_top`.
- `TauCeti.Toric.Fan.quadricConeFan`, `TauCeti.Toric.Fan.quadricRay₁`, `TauCeti.Toric.Fan.quadricRay₂`, `TauCeti.Toric.Fan.isCartierDivisor_quadricConeFan_iff`, `TauCeti.Toric.Fan.quadricConeClassGroupEquiv`, `TauCeti.Toric.Fan.subsingleton_toricPicardGroup_quadricConeFan`.

**Literature-linked results**

- *theorem, exact match* — Proves isomorphism of Picard and Weil class groups on regular fans, finite-exponent torsion of Cl(X_Φ)/Pic(X_Φ) on simplicial fans, and Cl ≅ Z/2Z on the quadric cone. (60 declarations; Danilov 1978; Morelli 1993; Pommersheim 1993)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*


### Higher-Dimensional Todd Coefficients and Generalized Dedekind Sum Transitions

`PaperLib.Geometry.Toric.DedekindTodd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/DedekindTodd.lean) · 39 public theorems · 13 definitions · 927 lines

Flags: 1 formalization caveat

Arithmetic theory of $(d + 1)$-dimensional Todd coefficients $t_{\mathbf{j}}(q; p_1, \dots, p_d) \in \mathbb{Q}$ (`Polynomial.bernoulli`) and their exact mutual transition formulas with higher-dimensional generalized Dedekind sums `GaussSum.higherDedekindSum` (`Rat.periodicBernoulli`).

**Main declarations**

- `TauCeti.Toric.toddCoeff`, `toddCoeff_def`, `toddCoeff_zero_mod`, `toddCoeff_dim_one`, `toddCoeff_congr`, `toddCoeff_update_add_mul`: Todd coefficients and mod-$q$ invariance.
- `TauCeti.Toric.toddCoeff_eq_higherDedekindSum_of_forall_ne_one`: equality $t_{\mathbf{j}} = s_{\mathbf{j}}$ when no weight equals $1$.
- `TauCeti.Toric.toddCoeff_eq_zero_of_odd_of_forall_ne_one`, `toddCoeff_one_two_two_one`, `toddCoeff_one_two_two_one_ne_zero`, `exists_odd_toddCoeff_ne_zero`: sharp odd-weight vanishing under $\forall i, j_i \ne 1$ and the counterexample $t_{(1, 2)}(2; 1) = -1 / 12 \ne 0$.
- `TauCeti.Toric.unitCoordSet`, `reducedIndexOrderIso`, `reducedWeight`, `reducedFreeIdx`, `reducedSolvedIdx`, `reducedParam`, `mul_reducedParam_modEq`, `reducedParam_congr_of_mul_modEq`, `isCoprime_reducedParam`, `lowerDimToddCoeff`, `lowerDimHigherDedekindSum`: unit-weight coordinate set $J = \{i \mid j_i = 1\}$ and lower-dimensional parameter reduction.
- `TauCeti.Toric.higherDedekindSum_eq_toddCoeff_add_sum`, `toddCoeff_eq_higherDedekindSum_add_sum`, `toddCoeff_eq_higherDedekindSum_add_sum_mod_two`, `toddCoeff_eq_higherDedekindSum_add_sum_even`, `toddCoeff_eq_higherDedekindSum_of_card_unitCoordSet_le_one`, `toddCoeff_one_one_two_one`, `toddCoeff_one_one_two_one_ne_higherDedekindSum`: mutual transition formulas, parity filtering, the $|J| \le 1$ equality, and sharpness witness at $(1, 1)$ with $q = 2, p_1 = 1$.

**Literature-linked results**

- *theorem, close match* — Proves exact rational transition formulas expressing higher-dimensional Todd coefficients as generalized Dedekind sums plus lower-dimensional Bernoulli boundary corrections. (39 declarations; Pommersheim 1993; Brion & Vergne 1997; Cappell & Shaneson 1994)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [Cappell & Shaneson 1994](https://doi.org/10.1090/s0273-0979-1994-00436-7), *Genera of algebraic varieties and counting of lattice points*


### Fulton Unimodular Star-Subdivision of Simplicial Lattice Cones

`PaperLib.Geometry.Toric.FultonSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/FultonSubdivision.lean) · 50 public theorems · 7 definitions · 1,119 lines

standard Lean axioms Fulton stellar subdivision of nondegenerate ordered simplicial lattice cones `C : LatticeCone n n` into positively oriented nonsingular (`|det| = 1`) lattice cones, with the cocycle chain identity in `ConeChain n n` and the boundary-preserving inner/outer decomposition under unimodular proper facets (instantiated on `dedekindCone`).

**Main declarations**

- `TauCeti.Toric.LatticeCone.dualCoordRat_vec`, `TauCeti.Toric.LatticeCone.dualCoordRat_zsmul`, `TauCeti.Toric.LatticeCone.eq_zero_of_forall_dualCoordRat_eq_zero`, `TauCeti.Toric.LatticeCone.eq_of_sum_mul_vec_eq`, `TauCeti.Toric.LatticeCone.exists_primitive_mem_fundamentalParallelepiped_of_one_lt_natAbs_det`, `TauCeti.Toric.LatticeCone.exists_int_dualCoordRat_of_dualCoordRat_eq_zero`, `TauCeti.Toric.LatticeCone.dualCoordRat_pos_of_mem_fundamentalParallelepiped`.
- `TauCeti.Toric.LatticeCone.replaceRay`, `TauCeti.Toric.LatticeCone.det_replaceRay`, `TauCeti.Toric.LatticeCone.natAbs_det_replaceRay_lt`, `TauCeti.Toric.LatticeCone.permuteRays`, `TauCeti.Toric.LatticeCone.det_permuteRays`, `TauCeti.Toric.LatticeCone.prependRay`, `TauCeti.Toric.LatticeCone.isSalientCone_prependRay`, `TauCeti.Toric.LatticeCone.deleteRay_zero_prependRay`, `TauCeti.Toric.LatticeCone.deleteRay_succ_prependRay`.
- `TauCeti.Toric.IsAlternatingConeCocycle`, `TauCeti.Toric.coneCocycleRelSubgroup`, `TauCeti.Toric.evalConeChain`, `TauCeti.Toric.IsAlternatingConeCocycle.eq_sum_of_sub_mem`, `TauCeti.Toric.IsAlternatingConeCocycle.eq_outer_add_inner_of_sub_mem`, `TauCeti.Toric.coneBoundary_prependRay`, `TauCeti.Toric.sub_sum_replaceRay_mem_coneCocycleRelSubgroup`, `TauCeti.Toric.IsAlternatingConeCocycle.sum_replaceRay_eq`.
- `TauCeti.Toric.exists_unimodular_subdivision_preserving`, `TauCeti.Toric.exists_unimodular_subdivision`, `TauCeti.Toric.exists_unimodular_inner_outer_subdivision`, `TauCeti.Toric.dualBasisRat_self_of_det_eq_one_of_deleteRay_eq`, `TauCeti.Toric.dualBasisRat_ne_of_isNonsingular_of_deleteRay_eq`, `TauCeti.Toric.exists_unimodular_inner_outer_subdivision_dedekindCone`, `TauCeti.Toric.dedekind_outer_vec_det_eq_one`, `TauCeti.Toric.dedekind_outer_dualCoordRat_dvd`.

**Literature-linked results**

- *theorem, exact match* — Proves unimodular stellar subdivision of nondegenerate simplicial lattice cones by decreasing |det|, cocycle chain invariance, and inner/outer unimodular decomposition of Dedekind cones. (50 declarations; Pommersheim 1993; Morelli 1993; Brion & Vergne 1997)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*


### Ordered Simplicial Lattice Cones, Dual Bases, Cone Characters, and Cone Chains

`PaperLib.Geometry.Toric.LatticeConeChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/LatticeConeChain.lean) · 97 public theorems · 33 definitions · 1,163 lines

Flags: 1 formalization caveat

Ordered simplicial lattice cones in `ℤ^n`, rational dual bases, fundamental parallelepipeds, finite quotient character groups with orthogonality, `GL_n(ℤ)` action, free abelian cone chain complexes (`∂² = 0`), and the Dedekind cone `C(q; p₁, …, p_d)` with its dual `Č(q; p₁, …, p_d)`.

**Main declarations**

- `TauCeti.Toric.IsPrimitiveLatticeVector`, `TauCeti.Toric.LatticeCone`, `TauCeti.Toric.LatticeCone.generatorMatrix`, `TauCeti.Toric.LatticeCone.det`, `TauCeti.Toric.LatticeCone.IsNondegenerate`, `TauCeti.Toric.LatticeCone.IsNonsingular`, `TauCeti.Toric.LatticeCone.orientationSign`, `TauCeti.Toric.LatticeCone.deleteRay`, `TauCeti.Toric.LatticeCone.IsSalientCone`, `TauCeti.Toric.LatticeCone.isSalientCone_of_pos_functional`.
- `TauCeti.Toric.LatticeCone.sublattice`, `TauCeti.Toric.LatticeCone.QuotientGroup`, `TauCeti.Toric.LatticeCone.finite_quotientGroup`, `TauCeti.Toric.LatticeCone.card_quotientGroup`, `TauCeti.Toric.LatticeCone.dualBasisRat`, `TauCeti.Toric.LatticeCone.dualCoordRat`, `TauCeti.Toric.LatticeCone.coneCharVec`, `TauCeti.Toric.LatticeCone.coneCharQuot`, `TauCeti.Toric.LatticeCone.sum_prod_coneCharQuot_pow`, `TauCeti.Toric.LatticeCone.fundamentalParallelepiped`, `TauCeti.Toric.LatticeCone.fundamentalParallelepipedFinset`, `TauCeti.Toric.LatticeCone.parallelepipedEquivQuotient`, `TauCeti.Toric.LatticeCone.card_fundamentalParallelepipedFinset`, `TauCeti.Toric.LatticeCone.isNonsingular_tfae`.
- `TauCeti.Toric.LatticeCone.smulGL`, `TauCeti.Toric.ConeChain`, `TauCeti.Toric.coneBoundary`, `TauCeti.Toric.coneBoundary_comp_coneBoundary`.
- `TauCeti.Toric.dedekindCone`, `TauCeti.Toric.dedekindDualCone`, `TauCeti.Toric.det_dedekindCone`, `TauCeti.Toric.isNondegenerate_dedekindCone`, `TauCeti.Toric.isSalientCone_dedekindCone`, `TauCeti.Toric.exists_unimodular_extension_deleteRay_dedekindCone`, `TauCeti.Toric.dualBasisRat_dedekindCone`, `TauCeti.Toric.dedekindParallelepipedEquiv`, `TauCeti.Toric.dedekindDualParallelepipedEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves bijection between fundamental-parallelepiped lattice points and Z^n / Λ_C of cardinality |det M_C|, character orthogonality, ∂² = 0 on cone chains, and explicit Dedekind-cone enumerations. (97 declarations; Pommersheim 1993; Brion & Vergne 1997; Morelli 1993)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*


### Low-Perimeter Classification on Smooth Complete Planar Toric Surfaces

`PaperLib.Geometry.Toric.LowPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/LowPerimeter.lean) · 12 public theorems · 1 definitions · 722 lines

Classification of non-boundary interior curves of anticanonical degree at most `3` on smooth complete planar toric surfaces (`TauCeti.Toric.planarCyclicFan`):

1. **Primitive linear system of a fake toric projective plane** (`TauCeti.Toric.IsInFakeProjPlanePrimitiveSystem`): unit-edge-length circumscribing triangle characterization and its exact support-minimum sum identity `sum_toricSupportMin_eq_neg_det`.
2. **Low-anticanonical-degree classification** (`TauCeti.Toric.toricLowAnticanonicalDeg_classification`): every interior curve with positive anticanonical degree `≤ 3` satisfies either:
- `toricAnticanonicalDeg = 2` with an opposite-ray `FanHom` to `projectiveLineFan` (`exists_oppositeRay_of_toricAnticanonicalDeg_eq_two`), or
- `toricAnticanonicalDeg = 3` with a ray-deletion `Fan.IsSubdivision` onto a `fakeProjPlaneFan` sending the curve into its primitive linear system (`exists_fakeProjPlane_of_toricAnticanonicalDeg_eq_three`).
3. **Elimination form and witnesses**: `four_le_toricAnticanonicalDeg_of_no_low_deg_contraction`, `stdProjPlane_line_witness`, `p1ProdP1_ruling_witness`, and `not_isInFakeProjPlanePrimitiveSystem_stdProjPlane_conic`.

**Main declarations**

- `TauCeti.Toric.IsInFakeProjPlanePrimitiveSystem`, `TauCeti.Toric.isInFakeProjPlanePrimitiveSystem_iff`, `TauCeti.Toric.IsInFakeProjPlanePrimitiveSystem.sum_toricSupportMin_eq_neg_det`
- `TauCeti.Toric.two_le_toricAnticanonicalDeg`, `TauCeti.Toric.exists_oppositeRay_of_toricAnticanonicalDeg_eq_two`, `TauCeti.Toric.exists_fakeProjPlane_of_toricAnticanonicalDeg_eq_three`, `TauCeti.Toric.toricLowAnticanonicalDeg_classification`, `TauCeti.Toric.four_le_toricAnticanonicalDeg_of_no_low_deg_contraction`
- `TauCeti.Toric.stdProjPlane_line_witness`, `TauCeti.Toric.p1ProdP1_ruling_witness`, `TauCeti.Toric.not_isInFakeProjPlanePrimitiveSystem_stdProjPlane_conic`

**Literature-linked results**

- *theorem, close match* — Proves ≥ 2 lower bounds and geometric classification of interior Laurent curves of anticanonical perimeter 2 (opposite-ray P¹ ruling) or 3 (fake projective plane contraction) on smooth planar toric fans. (12 declarations; Castryck 2011; Poonen & Rodriguez-Villegas 2000; Danilov 1978)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Castryck 2011](https://doi.org/10.1007/s00454-011-9376-2), *Moving Out the Edges of a Lattice Polygon*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*


### Planar Toric Newton Polygons, Circumscribing Polygons, and Anticanonical Perimeter Formula

`PaperLib.Geometry.Toric.NewtonPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/NewtonPolygon.lean) · 91 public theorems · 21 definitions · 1,012 lines

Two-dimensional Laurent polynomial supports, Newton polygons, smooth cyclic fan supporting lines, circumscribing polygon vertices, extreme support points, lattice segment distance, and the two-chart inclusion-exclusion anticanonical perimeter identity.

**Main declarations**

- **2D lattice pairing, rotation, and lattice segment distance**: `planarDot`, `planarPerp`, `planarDot_planarPerp_self`, `finTwoDet_eq_planarDot_planarPerp`, `latticeSegmentDist`, `latticeSegmentDist_eq_zero_iff`, `latticeSegmentDist_symm`, `latticeSegmentDist_eq_ncard_sub_one`, `latticeSegmentDist_eq_ite_interior_card`, `latticeSegmentDist_zsmul_of_isPrimitive`.
- **Laurent polynomial supports and Newton polygons**: `laurentSupport`, `laurentMonomialShift`, `laurentSupport_laurentMonomialShift`, `newtonPolygonHull`, `newtonPolygonHull_translate`, `newtonPolygonHull_laurentMonomialShift`.
- **Supporting lines, circumscribing vertices, and extreme points**: `toricSupportMin`, `toricSupportMin_le`, `exists_mem_planarDot_eq_toricSupportMin`, `supportingLineSet`, `supportingLineSupport`, `supportingLineInter`, `circumscribingVertex`, `circumscribingVertex_unique`, `circumscribingVertex_sub_eq_latticeSegmentDist_zsmul_planarPerp`, `edgeExtremeMinus`, `edgeExtremePlus`.
- **Two-chart inclusion-exclusion and anticanonical perimeter formula**: `cyclicCircumscribingVertex`, `cyclicEdgeDist`, `chartShiftedSupport`, `chartShiftedSupport_mem_dualCone`, `chartIntersectionDegCurr`, `chartIntersectionDegPrev`, `chartIntersectionDegOverlap`, `toricDivisorInterDeg`, `toricDivisorInterDeg_eq_edgeDist`, `toricAnticanonicalDeg`, `toricAnticanonicalDeg_eq_sum_edgeDist`, `sum_edgeDist_zsmul_rays_eq_zero`, `pos_toricAnticanonicalDeg_of_nontrivial_support`.

**Literature-linked results**

- *theorem, close match* — Proves monomial-shift equivariance of Newton polygons, balanced zero-sum of weighted fan rays, and the inclusion-exclusion identity equating anticanonical degree with lattice edge perimeter. (91 declarations; Khovanskii 1977; Khovanskii 1978; Castryck 2011; Poonen & Rodriguez-Villegas 2000)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Khovanskii 1977](https://doi.org/10.1007/bf01077143), *Newton polyhedra and toroidal varieties*; [Khovanskii 1978](https://doi.org/10.1007/bf01077562), *Newton polyhedra and the genus of complete intersections*; [Castryck 2011](https://doi.org/10.1007/s00454-011-9376-2), *Moving Out the Edges of a Lattice Polygon*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*


### Newton Polyhedra, Dickson Reduction, and Facet Presentations

`PaperLib.Geometry.Toric.NewtonPolyhedron.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/NewtonPolyhedron/Basic.lean) · 33 public theorems · 6 definitions · 645 lines

Foundational theory of Newton polyhedra of nonnegative integral exponent sets `B ⊆ ℕⁿ`, proved under standard Lean axioms:

- **Positive orthant and Newton polyhedron**: `orthant`, `natToRealVec`, `realNewtonPolyhedron`, Minkowski decomposition `realNewtonPolyhedron_eq_convexHull_add_orthant`, membership `mem_realNewtonPolyhedron_iff`, convexity, orthant closure, cone hull characterization `orthant_eq_hull_range_single`, and closedness for finite generators.
- **Dickson's lemma reduction**: finiteness of minimal exponent vectors (`Pi.wellQuasiOrderedLE`), extracting a finite subset `B₀ ⊆ B` generating the same polyhedron (`exists_finite_subset_realNewtonPolyhedron_eq`) and proving closedness (`isClosed_realNewtonPolyhedron`).
- **Facet representation via Minkowski–Weyl**: `vecDualEquiv`, `ℚ`-homogenization in `(Fin n → ℚ) × ℚ`, `PointedCone.fg_iff_dualFG`, scalar extension `ℚ ↪ ℝ`, height-`1` slicing, and denominator clearing (`exists_facetPolyhedron_eq_realNewtonPolyhedron`).

**Main declarations**

- `NewtonPolyhedron.orthant`, `NewtonPolyhedron.orthant_eq_hull_range_single`, `NewtonPolyhedron.natToRealVec`, `NewtonPolyhedron.realNewtonPolyhedron`, `NewtonPolyhedron.realNewtonPolyhedron_eq_convexHull_add_orthant`, `NewtonPolyhedron.mem_realNewtonPolyhedron_iff`, `NewtonPolyhedron.isClosed_realNewtonPolyhedron_of_finite`.
- `NewtonPolyhedron.exists_finite_subset_realNewtonPolyhedron_eq`, `NewtonPolyhedron.isClosed_realNewtonPolyhedron`.
- `NewtonPolyhedron.vecDualEquiv`, `NewtonPolyhedron.mem_facetPolyhedron_vecDualEquiv_iff`, `NewtonPolyhedron.exists_facetPolyhedron_eq_realNewtonPolyhedron`.

**Literature-linked results**

- *theorem, exact match* — Proves Minkowski sum decomposition conv(B) + ℝ_{≥0}^n, Dickson reduction to a finite exponent generating subset, and finite inward-normal facet polyhedron representation. (33 declarations; Khovanskii 1977; Khovanskii 1978; Bernstein 1975)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Khovanskii 1977](https://doi.org/10.1007/bf01077143), *Newton polyhedra and toroidal varieties*; [Khovanskii 1978](https://doi.org/10.1007/bf01077562), *Newton polyhedra and the genus of complete intersections*; [Bernstein 1975](https://doi.org/10.1007/bf01075595), *The number of roots of a system of equations*


### Dual Fans, Support Minima, and Face Correspondence for Newton Polyhedra

`PaperLib.Geometry.Toric.NewtonPolyhedron.DualFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/NewtonPolyhedron/DualFan.lean) · 57 public theorems · 8 definitions · 1,063 lines

Flags: 1 formalization caveat

Inward normal cones, the dual fan supported on the positive orthant as a subdivision of the standard affine-space fan, support minima, exposed and polyhedron faces, common minimizing loci along vectors in a dual cone, and the planar trinomial witness for Newton polyhedra, proved under standard Lean axioms:

- **Inward normal cones and dual fan**: `dualConeOfPoint`, `dualConeOfPoint_eq_activeNormalCone`, `newtonDualFan hB`, `support_newtonDualFan`, `not_isComplete_newtonDualFan`, and `newtonDualFan_isSubdivision_affineSpace`.
- **Support minima and minimizing faces**: `dualSupportMin`, `dualSupportMin_eq_iInf`, `le_dotProduct_of_mem`, `exists_mem_eq_dualSupportMin`, `newtonFaceOfVector`, `IsExposedFace`, `IsPolyhedronFace`, `isPolyhedronFace_iff_isExposedFace`, `newtonDualCone`, `mem_newtonDualFan_cones_iff_exists_isExposedFace`, `newtonFaceOfVector_newtonDualCone_eq`, and common minimizing face intersections `setOf_forall_mem_newtonFaceOfVector_eq`.
- **Planar trinomial witness**: explicit facets, vertex normal cones, minimizing faces, and non-completeness for `B = {(3, 0), (1, 1), (0, 3)}`.

**Main declarations**

- `NewtonPolyhedron.dualConeOfPoint`, `NewtonPolyhedron.dualConeOfPoint_eq_activeNormalCone`, `NewtonPolyhedron.newtonDualFan`, `NewtonPolyhedron.support_newtonDualFan`, `NewtonPolyhedron.not_isComplete_newtonDualFan`, `NewtonPolyhedron.newtonDualFan_isSubdivision_affineSpace`.
- `NewtonPolyhedron.dualSupportMin`, `NewtonPolyhedron.dualSupportMin_eq_iInf`, `NewtonPolyhedron.le_dotProduct_of_mem`, `NewtonPolyhedron.exists_mem_eq_dualSupportMin`, `NewtonPolyhedron.newtonFaceOfVector`, `NewtonPolyhedron.IsExposedFace`, `NewtonPolyhedron.IsPolyhedronFace`, `NewtonPolyhedron.isPolyhedronFace_iff_isExposedFace`, `NewtonPolyhedron.newtonDualCone`, `NewtonPolyhedron.mem_newtonDualFan_cones_iff_exists_isExposedFace`, `NewtonPolyhedron.newtonFaceOfVector_newtonDualCone_eq`, `NewtonPolyhedron.setOf_forall_mem_newtonFaceOfVector_eq`, `NewtonPolyhedron.isExposedFace_setOf_forall_mem_newtonFaceOfVector`, `NewtonPolyhedron.isPolyhedronFace_setOf_forall_mem_newtonFaceOfVector`, `NewtonPolyhedron.setOf_forall_mem_newtonFaceOfVector_univ_eq`.
- `NewtonPolyhedron.trinomialWitnessSet`, `NewtonPolyhedron.mem_realNewtonPolyhedron_trinomialWitness_iff`, `NewtonPolyhedron.dualConeOfPoint_trinomialWitness_30`, `NewtonPolyhedron.dualConeOfPoint_trinomialWitness_11`, `NewtonPolyhedron.dualConeOfPoint_trinomialWitness_03`, `NewtonPolyhedron.dualSupportMin_trinomialWitness_11`, `NewtonPolyhedron.newtonFaceOfVector_trinomialWitness_11`, `NewtonPolyhedron.newtonFaceOfVector_trinomialWitness_12`, `NewtonPolyhedron.not_isComplete_newtonDualFan_trinomialWitness`.

**Literature-linked results**

- *theorem, exact match* — Proves that the Newton dual fan refines the standard orthant fan, establishes support-minimum exposed-face correspondence, and computes dual cones of the trinomial witness. (57 declarations; Khovanskii 1977; Khovanskii 1978; Bernstein 1975)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Khovanskii 1977](https://doi.org/10.1007/bf01077143), *Newton polyhedra and toroidal varieties*; [Khovanskii 1978](https://doi.org/10.1007/bf01077562), *Newton polyhedra and the genus of complete intersections*; [Bernstein 1975](https://doi.org/10.1007/bf01075595), *The number of roots of a system of equations*


### Normal Fans of Facet Polytopes and Delzant Regularity

`PaperLib.Geometry.Toric.NormalFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/NormalFan.lean) · 47 public theorems · 11 definitions · 982 lines

Given a lattice homomorphism `i : N →+ V` into a real normed space `V` and a finite family of inward facet normals `u : ι → N` with support constants `c : ι → ℝ`, the facet polyhedron `facetPolyhedron i u c = {x ∈ V* | ∀ j, c j ≤ x (i (u j))}` determines at each point `x` its active inward normal cone `activeNormalCone i u c x`, spanned over `ℝ≥0` by the active inward normals `i (u j)`:

- **Facet and active normal cones**: `facetNormalCone` and `activeNormalCone`, monotonicity, lattice rationality, and translation invariance along `facetPolyhedron_add`.
- **Farkas optimality duality and complete normal fans**: Farkas minimization duality (`mem_activeNormalCone_iff_forall_le`), face-intersection and face-realization structure, salience and toricity from a strict interior point, and the complete translation-invariant fan `normalFan` (`isComplete_normalFan`, `normalFan_add`).
- **Delzant normal fans and facet–ray correspondence**: completeness and regularity of `IsDelzant.normalFan`, together with the facet–ray equivalence `IsDelzant.facetRayEquiv` sending `j : ι` to `ℝ≥0 · i (u j)` with primitive lattice generator `u j` (`IsDelzant.rayGenerator_facetRayEquiv`).
- **Simplex, Hirzebruch, and singular triangle witnesses**: projective-space identification for the standard simplex (`normalFan_simplex_eq_projectiveSpace`), the four-ray Hirzebruch normal fan (`hirzebruchNormalFan`), and the rational triangle with normals `(1, 0)`, `(1, 2)`, `(-1, -1)` and support constants `(0, 0, -1)` whose normal fan is complete and simplicial but not regular (`isComplete_singularTriangleNormalFan`, `isSimplicial_singularTriangleNormalFan`, `not_isRegular_singularTriangleNormalFan`).

**Main declarations**

- `TauCeti.Toric.facetNormalCone`, `TauCeti.Toric.activeNormalCone`: cones generated by arbitrary and active inward facet normals.
- `TauCeti.Toric.mem_activeNormalCone_iff_forall_le`, `TauCeti.Toric.activeNormalCone_inf_eq_inf_ker`, `TauCeti.Toric.isFaceOf_activeNormalCone_inf_left`, `TauCeti.Toric.exists_mem_facetPolyhedron_activeNormalCone_eq_of_isFaceOf`: Farkas duality, intersections, and face realization of active normal cones.
- `TauCeti.Toric.normalFan`, `TauCeti.Toric.mem_normalFan_cones`, `TauCeti.Toric.isComplete_normalFan`, `TauCeti.Toric.normalFan_add`: complete normal fan of a bounded facet polytope with strict interior point and translation invariance.
- `TauCeti.Toric.IsDelzant.normalFan`, `TauCeti.Toric.IsDelzant.isComplete_normalFan`, `TauCeti.Toric.IsDelzant.isRegular_normalFan`, `TauCeti.Toric.IsDelzant.facetRayEquiv`, `TauCeti.Toric.IsDelzant.rayGenerator_facetRayEquiv`: completeness, regularity, facet–ray equivalence, and primitive ray generators for Delzant polytopes.
- `TauCeti.Toric.normalFan_simplex_eq_projectiveSpace`, `TauCeti.Toric.hirzebruchNormalFan`, `TauCeti.Toric.singularTriangleNormalFan`, `TauCeti.Toric.isComplete_singularTriangleNormalFan`, `TauCeti.Toric.isSimplicial_singularTriangleNormalFan`, `TauCeti.Toric.not_isRegular_singularTriangleNormalFan`: projective-space, Hirzebruch, and singular simplicial polygon witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves completeness and regularity (unimodularity) of normal fans of Delzant polytopes, facet-to-ray correspondence, regularity of Hirzebruch trapezoids, and non-regularity of singular triangles. (47 declarations; Delzant 1988; Guillemin 1994; Danilov 1978)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Guillemin 1994](https://doi.org/10.1007/978-1-4612-0269-1), *Moment Maps and Combinatorial Invariants of Hamiltonian Tn-spaces*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*


### Planar Two-Ray Cones and Computable Hilbert Bases

`PaperLib.Geometry.Toric.PlanarCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/PlanarCone.lean) · 100 public theorems · 10 definitions · 972 lines

Convex-geometric and lattice-monoid theory of planar two-ray rational cones in `ℝ²` (`Fin 2 → ℝ`) and their saturated lattice monoids in `ℤ²` (`Fin 2 → ℤ`), culminating in a computable `Finset` enumeration of the Hilbert basis via the finite Gordan box.

**Main declarations**

- **Determinant & embedding**: `finTwoDet`, `finTwoDet_smul_eq`, `finTwoDetLeftHom`, `finTwoDetRightHom`, `intCastVec`, `intCastVec_injective`, `finTwoDet_intCastVec`.
- **Two-ray cones**: `planarTwoRayCone`, `planarTwoRayCone_comm`, `planarTwoRayCone_le_iff`, `mem_planarTwoRayCone_iff_exists`, `mem_planarTwoRayCone_iff_det`, `mem_planarTwoRayCone_iff_of_nonneg`, `planarTwoRayCone_eq_hull_singleton_of_det_zero`, `planarTwoRayCone_le_quadrantCone2`, `salient_planarTwoRayCone_of_nonneg`, `salient_planarTwoRayCone_of_det_ne_zero`, `isLatticeRational_planarTwoRayCone`, `isToricCone_planarTwoRayCone_of_nonneg`, `isToricCone_planarTwoRayCone_of_det_ne_zero`, `hull_singleton_fst_isFaceOf_planarTwoRayCone`, `hull_singleton_snd_isFaceOf_planarTwoRayCone`, `isFaceOf_planarTwoRayCone_iff`, `planarTwoRayCone_inf_eq_ray`, `planarTwoRayCone_inf_eq_ray_of_neg`.
- **Lattice monoid**: `planarTwoRayMonoid`, `nsmulSaturated_planarTwoRayMonoid`, `mem_planarTwoRayMonoid_iff_det`, `mem_planarTwoRayMonoid_iff_of_nonneg`, `planarTwoRayMonoid_eq_nonnegSubmonoid`, `fg_planarTwoRayMonoid_of_det_ne_zero`, `isAffineAddMonoid_planarTwoRayMonoid_of_det_ne_zero`, `hasPositiveGrading_planarTwoRayMonoid_of_nonneg`, `subsingleton_addUnits_planarTwoRayMonoid_of_nonneg`, `subsingleton_addUnits_planarTwoRayMonoid_of_det_ne_zero`.
- **Computable Hilbert basis**: `natPairToFinTwoInt`, `isInPlanarTwoRay`, `twoRayConeBox`, `closure_twoRayConeBox_eq_planarTwoRayMonoid`, `fg_planarTwoRayMonoid_of_nonneg`, `isAffineAddMonoid_planarTwoRayMonoid_of_nonneg`, `twoRayHilbertFinset`, `mem_twoRayHilbertFinset_iff_addIrreducible`, `coe_twoRayHilbertFinset_eq_hilbertBasis`, `image_val_hilbertBasis_eq_twoRayHilbertFinset`, `card_twoRayHilbertFinset_eq_card_hilbertBasis`, `closure_twoRayHilbertFinset_eq_planarTwoRayMonoid`, `twoRayHilbertFinset_minimal`.
- **Witnesses**: quadrant `(1, 0), (0, 1)`, non-unimodular `(2, 5), (3, 2)`, collinear `(2, 4), (1, 2)`, zero cone, negative membership, reducible element, sharpness, non-salience.

**Literature-linked results**

- *theorem, exact match* — Proves face structure and salience criteria for planar two-ray cones alongside soundness, irreducibility, and finite generation of planar lattice monoids by the Gordan-box Hilbert basis. (100 declarations; Danilov 1978; Pommersheim 1993; Castryck 2011)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Castryck 2011](https://doi.org/10.1007/s00454-011-9376-2), *Moving Out the Edges of a Lattice Polygon*


### Complete Planar Toric Fans, Fake Toric Projective Planes, and Toric Contractions

`PaperLib.Geometry.Toric.PlanarFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/PlanarFan.lean) · 79 public theorems · 18 definitions · 1,038 lines

Two-dimensional complete cyclic toric fans on `intCastVec : (Fin 2 → ℤ) →+ (Fin 2 → ℝ)`, fake toric projective planes, opposite-ray projections to `projectiveLineFan`, and ray-deletion subdivisions onto coarser complete planar fans and fake toric projective planes, built directly on `TauCeti.Toric.Fan`, `TauCeti.Toric.FanHom`, and `TauCeti.Toric.Fan.IsSubdivision`.

**Main declarations**

- **Cyclic indexing & two-ray regularity**: `cyclicNext`, `cyclicPrev`, `finTwoDet_mul_finTwoDet`, `isIntegralLattice_intCastVec`, `isSimplicialCone_planarTwoRayCone`, `isRegularCone_planarTwoRayCone_iff`, `planarTwoRayCone_inf_eq_bot_of_separating`.
- **Cyclic complete planar fans**: `planarCyclicMaxCone`, `IsCyclicPlanarFanRays`, `isCyclicPlanarFanRays_of_nonadjacent_disjoint`, `isCyclicPlanarFanRays_iff_nonadjacent_disjoint`, `IsCyclicPlanarFanRays.injective`, `IsCyclicPlanarFanRays.nonadjacent_inf_eq_bot`, `IsCyclicPlanarFanRays.notMem_cone_of_ne`, `planarCyclicFan`, `isComplete_planarCyclicFan`, `isSimplicial_planarCyclicFan`, `isRegular_planarCyclicFan_iff`, `planarCyclicFanRay`, `planarCyclicFanRayEquiv`, `rayGenerator_planarCyclicFanRayEquiv`, `card_ray_planarCyclicFan`.
- **Fake toric projective planes**: `IsFakeProjPlaneRays`, `IsFakeProjPlaneRays.isCyclicPlanarFanRays`, `fakeProjPlaneFan`, `isComplete_fakeProjPlaneFan`, `isSimplicial_fakeProjPlaneFan`, `isRegular_fakeProjPlaneFan_iff`, `isRegular_fakeProjPlaneFan_iff_exists_det_natAbs_eq_one`, `finrank_rat_toricClassGroup_fakeProjPlaneFan`.
- **Toric morphisms & witnesses**: `oppositeRayQuotHom`, `oppositeRayQuotHom_surjective`, `oppositeRayRealMap`, `planarCyclicFan.toProjectiveLineFanHom`, `planarCyclicFan.isSubdivision_of_subset`, `planarCyclicFan.isSubdivision_fakeProjPlaneFan`, `stdProjPlaneRays`, `singularFakeProjPlaneRays`, `p1ProdP1Rays`, `p1ProdP1ToProjectiveLine`, `hirzebruchOneRays`, `hirzebruchOneToProjectiveLine`, `hirzebruchOne_isSubdivision_stdProjPlane`.

**Literature-linked results**

- *theorem, close match* — Proves completeness and simpliciality of cyclic planar fans, regularity iff adjacent determinants are ±1, rank-1 rational class group of fake projective planes, and ray-deletion fan subdivisions. (79 declarations; Danilov 1978; Poonen & Rodriguez-Villegas 2000; Castryck 2011)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*; [Castryck 2011](https://doi.org/10.1007/s00454-011-9376-2), *Moving Out the Edges of a Lattice Polygon*


### Pommersheim's Todd Cocycle Theorem and Dedekind-Cone Integrality

`PaperLib.Geometry.Toric.PommersheimCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/PommersheimCocycle.lean) · 10 public theorems · 3 definitions · 1,485 lines

Unconditional proof under standard Lean axioms of Pommersheim's cone cocycle theorem for the complex normalized Todd function `normalizedToddComplex` and the rational Todd function `toddRatFunctionS`, together with the Fulton unimodular Todd decompositions, `S_q`-integrality of the inner Todd sum, and unconditional integrality of `d_{N, d + 1} * coneToddPoly (dedekindCone ...) N`.

**Main declarations**

- `TauCeti.Toric.flippedDualCone`, `TauCeti.Toric.hasSum_normalizedToddComplex_flippedDualCone`: half-open flipped dual-cone lattice-point expansion of `normalizedToddComplex` off the facet hyperplanes.
- `TauCeti.Toric.normalizedToddComplex_cocycle`: Pommersheim's meromorphic Todd cocycle identity for salient `(n + 1)`-cones.
- `TauCeti.Toric.toddRatFunctionS_cocycle`, `TauCeti.Toric.isAlternatingConeCocycle_toddRatFunctionS`: Pommersheim's rational Todd cocycle theorem (`IsAlternatingConeCocycle (fun C ↦ toddRatFunctionS C N)` for all `n` and `N`).
- `TauCeti.Toric.toddRatFunctionS_eq_sum_of_unimodular_subdivision`, `TauCeti.Toric.toddRatFunctionS_eq_outer_add_inner_dedekindCone`: unconditional Fulton unimodular and inner/outer Todd decompositions.
- `TauCeti.Toric.exists_outer_inner_primitive_todd_dedekindCone`, `TauCeti.Toric.exists_int_mul_coneToddPoly_dedekindCone`: `S_q`-integrality of the inner Todd sum and unconditional integrality of `d_{N, d + 1} * coneToddPoly (dedekindCone ...) N`.

**Literature-linked results**

- *theorem, exact match* — Proves Lawrence-Brion-Vergne lattice-series convergence on flipped dual cones, Pommersheim's normalized Todd cocycle theorem under cone subdivisions, and S_q-integrality of Dedekind-cone Todd polynomials. (10 declarations; Pommersheim 1993; Brion & Vergne 1997; Morelli 1993; Cappell & Shaneson 1994)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Cappell & Shaneson 1994](https://doi.org/10.1090/s0273-0979-1994-00436-7), *Genera of algebraic varieties and counting of lattice points*


### Reflexive Lattice Polytopes, Polar Duality, and Structural Characterizations

`PaperLib.Geometry.Toric.ReflexivePolytope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ReflexivePolytope/Basic.lean) · 93 public theorems · 11 definitions · 1,041 lines

Flags: 2 formalization caveats

This module develops the foundational theory of lattice polytopes, one-sided lower polar duality, reflexive lattice polytopes, and classical structural characterizations in an arbitrary finite-rank integral lattice `i : N →+ V` (`TauCeti.Toric.IsIntegralLattice i`):

1. **Dual Integral Lattice, Bidual Identification, Rank, and Affine Dimension**: `dualCharacter` lifts integral characters `m : N →+ ℤ` to `StrongDual ℝ V` as an integral lattice `isIntegralLattice_dualCharacter`, while `evalStrongDual` and `evalEquivInt` identify the bidual lattice `(N →+ ℤ) →+ ℤ` in `StrongDual ℝ (StrongDual ℝ V)` with `(N, V, i)`.
2. **One-Sided Lower Polar Duality**: `dualPolar` (`{y ∈ V | ∀ x ∈ Δ, -1 ≤ x y}`) and `primalPolar` (`{x ∈ StrongDual ℝ V | ∀ y ∈ P, -1 ≤ x y}`) satisfy closedness, convexity, origin-interiority for bounded sets, and Hahn–Banach bipolarity (`primalPolar_dualPolar` and `dualPolar_primalPolar`).
3. **Reflexive Lattice Polytopes and Involutivity**: `latticePolytope`, `IsLatticePolytope`, `IsReflexivePolytope`, and `IsPrimalReflexivePolytope`, proving involutivity of reflexivity under lower polarity (`IsReflexivePolytope.polar` and `IsPrimalReflexivePolytope.polar`).
4. **Hyperplane, Interior-Point, and Primitivity Characterizations**: `isReflexivePolytope_iff_exists_facetPolyhedron`, `IsReflexivePolytope.dualCharacter_mem_interior_iff`, `IsReflexivePolytope.lattice_mem_interior_dualPolar_iff`, and `IsReflexivePolytope.isPrimitive_of_mem_extremePoints_dualPolar`.

**Main declarations**

- `TauCeti.Toric.latticeRank`, `TauCeti.Toric.affineDim`, `TauCeti.Toric.dualCharacter`, `TauCeti.Toric.isIntegralLattice_dualCharacter`, `TauCeti.Toric.evalStrongDual`, `TauCeti.Toric.evalEquivInt`.
- `TauCeti.Toric.dualPolar`, `TauCeti.Toric.primalPolar`, `TauCeti.Toric.primalPolar_dualPolar`, `TauCeti.Toric.dualPolar_primalPolar`.
- `TauCeti.Toric.latticePolytope`, `TauCeti.Toric.IsLatticePolytope`, `TauCeti.Toric.IsReflexivePolytope`, `TauCeti.Toric.IsPrimalReflexivePolytope`, `TauCeti.Toric.IsReflexivePolytope.polar`, `TauCeti.Toric.IsPrimalReflexivePolytope.polar`.
- `TauCeti.Toric.isReflexivePolytope_iff_exists_facetPolyhedron`, `TauCeti.Toric.IsReflexivePolytope.dualCharacter_mem_interior_iff`, `TauCeti.Toric.IsReflexivePolytope.lattice_mem_interior_dualPolar_iff`, `TauCeti.Toric.IsReflexivePolytope.isPrimitive_of_mem_extremePoints_dualPolar`.

**Literature-linked results**

- *theorem, exact match* — Proves bipolar involutivity of reflexive polytopes, equivalence with integral facet-distance-one presentations, uniqueness of the interior lattice point 0, and primitivity of dual vertices. (93 declarations; Batyrev & Borisov 1996; Nill 2005; Kreuzer & Skarke 1998; Kreuzer & Skarke 2000)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Batyrev & Borisov 1996](https://doi.org/10.1007/s002220050093), *Mirror duality and string-theoretic Hodge numbers*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*; [Kreuzer & Skarke 1998](https://doi.org/10.4310/atmp.1998.v2.n4.a5), *Classification of reflexive polyhedra in three dimensions*; [Kreuzer & Skarke 2000](https://doi.org/10.4310/atmp.2000.v4.n6.a2), *Complete classification of reflexive polyhedra in four dimensions*


### Batyrev's Stringy Hodge Invariants and Mirror Symmetry

`PaperLib.Geometry.Toric.ReflexivePolytope.BatyrevHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ReflexivePolytope/BatyrevHodge.lean) · 82 public theorems · 32 definitions · 1,498 lines

Flags: 4 formalization caveats · states conjecture(s)

This module defines lattice-point and relative-interior lattice-point counts, introduces Batyrev's stringy Hodge invariants $h^{1, 1}(Z_\Delta)$ and $h^{d-2, 1}(Z_\Delta)$ for reflexive lattice polytopes in arbitrary rank $d$, proves Batyrev's mirror duality and lattice-equivalence invariance, develops the Calabi–Yau four-fold ($d = 5$) Batyrev–Dais invariants $h^{1, 2}$, $h^{2, 2}$, and $\chi$, constructs the unimodular lattice-equivalence quotient `ReflexivePolytopeClass` with its polar involution, and records the five-dimensional $h^{1, 1} = 1$ classification conjecture `BerglundHeH11OneConjecture`.

**Main declarations**

- `Toric.BatyrevHodge.finite_preimage_lattice_of_isBounded`, `Toric.BatyrevHodge.latticePointCount`, `Toric.BatyrevHodge.interiorLatticePointCount`, `Toric.BatyrevHodge.latticePointCount_congr`, `Toric.BatyrevHodge.interiorLatticePointCount_congr`, `Toric.BatyrevHodge.latticePointCount_primalReflexive_eq_one_add_boundary`.
- `Toric.BatyrevHodge.batyrevH11`, `Toric.BatyrevHodge.batyrevHDual1`, `Toric.BatyrevHodge.batyrevH11_polar`, `Toric.BatyrevHodge.batyrevHDual1_polar`, `Toric.BatyrevHodge.batyrevH11_congr`, `Toric.BatyrevHodge.batyrevHDual1_congr`, `Toric.BatyrevHodge.batyrevH11_eq_of_rank_le_one`, `Toric.BatyrevHodge.batyrevH11_eq_sum`, `Toric.BatyrevHodge.batyrevHDual1_eq_sum`.
- `Toric.BatyrevHodge.batyrevH12Fourfold`, `Toric.BatyrevHodge.batyrevH12Fourfold_eq_sum`, `Toric.BatyrevHodge.batyrevH12Fourfold_congr`, `Toric.BatyrevHodge.batyrevH12Fourfold_polar`, `Toric.BatyrevHodge.batyrevH22Fourfold`, `Toric.BatyrevHodge.batyrevH22Fourfold_congr`, `Toric.BatyrevHodge.batyrevH22Fourfold_polar`, `Toric.BatyrevHodge.batyrevEulerFourfold`, `Toric.BatyrevHodge.batyrevEulerFourfold_congr`, `Toric.BatyrevHodge.batyrevEulerFourfold_polar`.
- `Toric.BatyrevHodge.IsLatticeEquivReflexive`, `Toric.BatyrevHodge.reflexivePolytopeSetoid`, `Toric.BatyrevHodge.ReflexivePolytopeClass`, `Toric.BatyrevHodge.batyrevH11Class`, `Toric.BatyrevHodge.batyrevH11Class_mk`, `Toric.BatyrevHodge.batyrevHDual1Class`, `Toric.BatyrevHodge.batyrevHDual1Class_mk`, `Toric.BatyrevHodge.polarReflexivePolytopeClassEquiv`, `Toric.BatyrevHodge.BerglundHeH11OneConjecture`, `Toric.BatyrevHodge.berglundHeH11OneConjecture_def`, `Toric.BatyrevHodge.berglundHeH11OneConjecture_iff`, `Toric.BatyrevHodge.BerglundHeH11OneConjecture.ncard_batyrevHDual1Class_eq_fifteen`.

**Literature-linked results**

- *conjecture, close match* — States the classification conjecture asserting that up to lattice equivalence there are exactly 15 five-dimensional reflexive lattice polytope classes with Batyrev Hodge invariant h^{1,1} = 1. (1 declaration; Kreuzer & Skarke 2000; Batyrev & Borisov 1996)
- *conjecture, close match* — States the TauCeti.Toric namespace alias of the five-dimensional h^{1,1} = 1 reflexive polytope classification conjecture (asserting cardinality 15 up to lattice isomorphism). (1 declaration; Kreuzer & Skarke 2000; Batyrev & Borisov 1996)
- *theorem, exact match* — Proves Batyrev mirror duality h^{1,1}(Δ) = h^{d-2,1}(Δ^∘), unimodular lattice-equivalence invariance, fourfold Hodge/Euler identities, and mirror-dual h^{d-2,1} = 1 consequences. (82 declarations; Batyrev & Borisov 1996; Kreuzer & Skarke 1998; Kreuzer & Skarke 2000; Nill 2005)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Kreuzer & Skarke 2000](https://doi.org/10.4310/atmp.2000.v4.n6.a2), *Complete classification of reflexive polyhedra in four dimensions*; [Batyrev & Borisov 1996](https://doi.org/10.1007/s002220050093), *Mirror duality and string-theoretic Hodge numbers*; [Kreuzer & Skarke 1998](https://doi.org/10.4310/atmp.1998.v2.n4.a5), *Classification of reflexive polyhedra in three dimensions*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*


### Face-Lattice Anti-Isomorphism, Dimension Duality, and Unimodular Invariance

`PaperLib.Geometry.Toric.ReflexivePolytope.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ReflexivePolytope/Duality.lean) · 44 public theorems · 9 definitions · 1,064 lines

This module establishes the unimodular lattice-equivalence invariance of reflexive polytopes, the polyhedral structure and finiteness of exposed faces, the polar face-lattice anti-isomorphism, and exact affine-dimension duality in an arbitrary finite-rank integral lattice `i : N →+ V`:

1. **Unimodular and Lattice-Equivalence Invariance**: `isReflexivePolytope_congr`, `isPrimalReflexivePolytope_congr`, and `isReflexivePolytope_unimodular_iff` prove invariance of reflexivity under arbitrary integral lattice isomorphisms and `GL(ℤ)` automorphisms.
2. **Polyhedral Exposed Faces**: `IsExposed.eq_latticePolytope_filter` and `finite_isExposed_latticePolytope` show that every exposed face of a lattice polytope is generated by the lattice generators lying in it (and hence there are finitely many).
3. **Polar Face-Lattice Anti-Isomorphism**: `dualFace` and `primalFace` induce the order-reversing isomorphism `reflexiveDualFaceOrderIso` between the exposed faces of `Δ` and those of `dualPolar Δ`.
4. **Affine-Dimension Duality**: `affineDim_add_affineDim_dualFace_add_one` proves that every nonempty proper exposed face `F` of a reflexive polytope `Δ` pairs with a nonempty proper exposed face `G = dualFace (dualPolar Δ) F` satisfying `affineDim F + affineDim G + 1 = latticeRank i`.

**Main declarations**

- `Toric.Duality.isReflexivePolytope_congr`, `Toric.Duality.isPrimalReflexivePolytope_congr`, `Toric.Duality.isReflexivePolytope_unimodular_iff`.
- `Toric.Duality.isExposed_self_set`, `Toric.Duality.isExposed_convex`, `Toric.Duality.IsExposed.eq_latticePolytope_filter`, `Toric.Duality.finite_isExposed_latticePolytope`.
- `Toric.Duality.dualFace`, `Toric.Duality.primalFace`, `Toric.Duality.isExposed_dualFace`, `Toric.Duality.primalFace_dualFace`, `Toric.Duality.isExposed_primalFace`, `Toric.Duality.dualFace_primalFace`, `Toric.Duality.reflexiveDualFaceOrderIso`.
- `Toric.Duality.affineDim_add_affineDim_dualFace_add_one`.

**Literature-linked results**

- *theorem, exact match* — Proves unimodular invariance of reflexivity, finiteness of exposed faces, involutive primal-dual face correspondence, and exact dimension duality dim F + dim F* + 1 = rank N. (44 declarations; Batyrev & Borisov 1996; Nill 2005; Kreuzer & Skarke 1998)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Batyrev & Borisov 1996](https://doi.org/10.1007/s002220050093), *Mirror duality and string-theoretic Hodge numbers*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*; [Kreuzer & Skarke 1998](https://doi.org/10.4310/atmp.1998.v2.n4.a5), *Classification of reflexive polyhedra in three dimensions*


### Concrete Calabi–Yau Reflexive Polytopes and Sharpness Witnesses

`PaperLib.Geometry.Toric.ReflexivePolytope.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ReflexivePolytope/Examples.lean) · 26 public theorems · 27 definitions · 1,103 lines

This module constructs the canonical infinite families of reflexive lattice polytopes and sharp non-reflexive counterexamples in `Fin d → ℝ` with respect to the standard coordinatewise integral lattice `stdIncl d : (Fin d → ℤ) →+ (Fin d → ℝ)`:

1. **Hypercube $\square_d = [-1, 1]^d$ and Cross-Polytope $\diamondsuit_d$**: `hypercubePolytope d` and `crossPolytopePolytope d` form a mutually polar reflexive pair for every `d : ℕ` (`isPrimalReflexivePolytope_hypercube`, `isPrimalReflexivePolytope_crossPolytope`), with exact 2D 12-point sum `(5 - 1) + (9 - 1) = 12` (`diamond_hypercube_twelve_point_sum`).
2. **Projective Fermat Simplex $\Delta_{\mathbb{P}^d}$ and Dwork Mirror $\Delta_{\mathbb{P}^d}^\vee$**: `fermatSimplexPolytope d` and `mirrorFermatPolytope d` form a mutually polar reflexive pair for every `d ≥ 1` (`isPrimalReflexivePolytope_fermatSimplex`, `isPrimalReflexivePolytope_mirrorFermat`), modeling the anticanonical quintic threefold in $\mathbb{P}^4$ and its Dwork orbifold mirror at `d = 4`. Moreover, the spanning fan of `fermatSimplexPolytope d` is smooth (regular) for all `d ≥ 1` (`isRegular_spanningFan_fermatSimplex`).
3. **Sharp Non-Reflexive Witnesses**: `nonReflexiveSegment` ($[-1, 2] \subset \mathbb{R}^1$) and `dilatedDiamond2` ($2 \diamondsuit_2 \subset \mathbb{R}^2$) contain `0` in their interior yet fail reflexivity due to nonzero interior lattice points (`not_isPrimalReflexivePolytope_segment`, `not_isPrimalReflexivePolytope_dilatedDiamond2`).

**Main declarations**

- `Toric.Examples.stdIncl`, `Toric.Examples.isIntegralLattice_stdIncl`.
- `Toric.Examples.hypercubeVertices`, `Toric.Examples.hypercubePolytope`, `Toric.Examples.crossPolytopeVertices`, `Toric.Examples.crossPolytopePolytope`, `Toric.Examples.isPrimalReflexivePolytope_hypercube`, `Toric.Examples.isPrimalReflexivePolytope_crossPolytope`, `Toric.Examples.diamond_hypercube_twelve_point_sum`.
- `Toric.Examples.fermatSimplexVertices`, `Toric.Examples.fermatSimplexPolytope`, `Toric.Examples.mirrorFermatVertices`, `Toric.Examples.mirrorFermatPolytope`, `Toric.Examples.isPrimalReflexivePolytope_fermatSimplex`, `Toric.Examples.isPrimalReflexivePolytope_mirrorFermat`, `Toric.Examples.isRegular_spanningFan_fermatSimplex`.
- `Toric.Examples.nonReflexiveSegment`, `Toric.Examples.zero_mem_interior_nonReflexiveSegment`, `Toric.Examples.not_isPrimalReflexivePolytope_segment`, `Toric.Examples.dilatedDiamond2`, `Toric.Examples.not_isPrimalReflexivePolytope_dilatedDiamond2`.

**Literature-linked results**

- *theorem, close match* — Proves reflexivity and mutual polar duality of hypercubes/cross-polytopes and Fermat/mirror-Fermat simplices, smoothness of the Fermat spanning fan, planar 12-point duality, and non-reflexive counterexamples. (26 declarations; Batyrev & Borisov 1996; Kreuzer & Skarke 1998; Poonen & Rodriguez-Villegas 2000; Nill 2005)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Batyrev & Borisov 1996](https://doi.org/10.1007/s002220050093), *Mirror duality and string-theoretic Hodge numbers*; [Kreuzer & Skarke 1998](https://doi.org/10.4310/atmp.1998.v2.n4.a5), *Classification of reflexive polyhedra in three dimensions*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*


### Spanning (Face) Fans, Completeness, Normal Fan Duality, and Regularity

`PaperLib.Geometry.Toric.ReflexivePolytope.SpanningFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ReflexivePolytope/SpanningFan.lean) · 36 public theorems · 8 definitions · 1,021 lines

This module constructs the canonical spanning (face) fan `spanningFan hP` of a primal reflexive lattice polytope `P ⊆ V` in an arbitrary finite-rank integral lattice `i : N →+ V`, proves completeness and normal fan duality, and characterizes simpliciality and regularity (smoothness):

1. **Spanning Cones and Pairwise Intersection Law**: `spanningCone G = PointedCone.hull ℝ G` over proper exposed faces `G` of `P` are salient lattice-rational toric cones satisfying `spanningCone_inf` (`spanningCone G₁ ⊓ spanningCone G₂ = spanningCone (G₁ ∩ G₂)`).
2. **Spanning (Face) Fan and Completeness**: `spanningFan hP : Fan i` collects the spanning cones of all proper exposed faces of `P` and covers `V` (`isComplete_spanningFan`).
3. **Normal Fan Duality**: `faceNormalCone Δ F` (`{y ∈ V | ∀ x₀ ∈ F, ∀ x ∈ Δ, x₀ y ≤ x y}`) coincides with `spanningCone (dualFace (dualPolar Δ) F)` for every nonempty exposed face `F` of a reflexive polytope `Δ` (`faceNormalCone_eq_spanningCone`).
4. **Simpliciality and Regularity Criteria**: `isSimplicial_spanningFan_iff`, `isRegular_spanningFan_iff`, `isRegularCone_hull_basis_subset`, and `isRegular_spanningFan_of_basis_generators`.

**Main declarations**

- `Toric.SpanningFan.spanningCone`, `Toric.SpanningFan.spanningFanCones`, `Toric.SpanningFan.isToricCone_spanningCone`, `Toric.SpanningFan.spanningCone_inf`.
- `Toric.SpanningFan.isExposed_of_isFaceOf_spanningCone`, `Toric.SpanningFan.spanningFan`, `Toric.SpanningFan.mem_spanningFan_cones`, `Toric.SpanningFan.isComplete_spanningFan`.
- `Toric.SpanningFan.faceNormalCone`, `Toric.SpanningFan.faceNormalCone_def`, `Toric.SpanningFan.mem_faceNormalCone`, `Toric.SpanningFan.faceNormalCone_eq_spanningCone`.
- `Toric.SpanningFan.isSimplicial_spanningFan_iff`, `Toric.SpanningFan.isRegular_spanningFan_iff`, `Toric.SpanningFan.isRegularCone_hull_basis_subset`, `Toric.SpanningFan.isRegular_spanningFan_of_basis_generators`.

**Literature-linked results**

- *theorem, exact match* — Proves completeness of the spanning fan, identification with the inward normal fan of the polar polytope, and characterizations of simplicial and regular (smooth Fano) spanning fans. (36 declarations; Batyrev & Borisov 1996; Nill 2005; Danilov 1978)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Batyrev & Borisov 1996](https://doi.org/10.1007/s002220050093), *Mirror duality and string-theoretic Hodge numbers*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*


### Regular Refinements of Arbitrary Rational Polyhedral Fans

`PaperLib.Geometry.Toric.RegularRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/RegularRefinement.lean) · 14 public theorems · 3 definitions · 1,065 lines

Every finite toric fan `Φ : Fan i` in an integral lattice `(N, V, i)` admits a regular subdivision `Ψ : Fan i` (`Ψ.IsSubdivision Φ` and `Ψ.IsRegular`), proved under standard Lean axioms:

1. **Multiplicity divisibility & integral bases (`Toric.*`)**: multiplicity divides along faces of simplicial cones (`Toric.coneMultiplicity_dvd_of_isFaceOf`), and a regular cone with `finrank ℤ N` rays has generators forming a `ℤ`-basis (`Toric.exists_basis_primitiveGenerator_of_card_eq`).
2. **Simplicial & general regular refinement (`TauCeti.Toric.Fan.*`)**: star-subdividing at a primitive fundamental-parallelepiped point of a minimal non-regular cone decreases multiplicities `> 1` in `Multiset.IsDershowitzMannaLT` (`Fan.IsSimplicial.exists_isRegular_isSubdivision`), yielding `Fan.exists_isRegular_isSubdivision`.
3. **Maximal cones & orthants (`TauCeti.Toric.Fan.*`)**: maximal cones in fans with `Φ.support ⊆ closure (interior Φ.support)` span `V`; regular maximal cones on the positive orthant have `n` rays forming a `ℤ`-basis (`Fan.IsRegular.card_toricRay_eq_of_isMaximal`, `Fan.IsRegular.exists_basis_primitiveGenerator_of_isMaximal`).
4. **Witnesses (`Toric.*`)**: regular subdivisions of `quadricCone`, `singularQuadricCone`, and `squarePyramidCone`, plus an orthant basis witness on `positiveQuadrantCone`.

**Main declarations**

- `Toric.coneMultiplicity_dvd_of_isFaceOf`, `Toric.exists_basis_primitiveGenerator_of_card_eq`.
- `TauCeti.Toric.Fan.IsSimplicial.exists_isRegular_isSubdivision`, `TauCeti.Toric.Fan.exists_isRegular_isSubdivision`.
- `TauCeti.Toric.Fan.finrank_span_eq_of_maximal_of_subset_closure_interior`, `TauCeti.Toric.Fan.finrank_span_eq_of_maximal_of_convex_interior_nonempty`, `TauCeti.Toric.Fan.finrank_span_eq_of_maximal_of_isComplete`, `TauCeti.Toric.Fan.finrank_span_eq_of_isMaximal_of_support_eq_orthant`, `TauCeti.Toric.Fan.IsRegular.card_toricRay_eq_of_isMaximal`, `TauCeti.Toric.Fan.IsRegular.exists_basis_primitiveGenerator_of_isMaximal`.
- `Toric.quadricCone_starSubdivisionAt_isSubdivision_and_isRegular`, `Toric.singularQuadricCone_starSubdivisionAt_isSubdivision_and_isRegular`, `Toric.squarePyramidCone_exists_isRegular_isSubdivision`, `Toric.positiveQuadrantCone_maximal_orthant_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves that every finite rational polyhedral fan admits a regular (unimodular) fan subdivision, together with maximal-cone Z-basis characterizations and quadric/pyramid resolution witnesses. (14 declarations; Danilov 1978; Morelli 1993; Pommersheim 1993)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*


### Semi-Fano Planar Toric Fans and Star-Subdivision Bounds

`PaperLib.Geometry.Toric.SemiFanoBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SemiFanoBlowup.lean) · 80 public theorems · 10 definitions · 1,464 lines

Smooth and semi-Fano complete planar toric fans on `intCastVec : (Fin 2 → ℤ) →+ (Fin 2 → ℝ)`, divisor self-intersection numbers, star subdivision of smooth adjacent cones, the semi-Fano cone-coordinate and no-new-directions bounds for semi-Fano toric blowups, Chan–Lau binomial superpotential weights with their Pascal star-subdivision recurrence, and smooth/semi-Fano surface witnesses (`ℙ²`, `ℙ¹ × ℙ¹`, `𝔽₁`, `𝔽₂`, `Bl₁ ℙ²`) together with sharpness counterexamples (`𝔽₃` and the non-semi-Fano blowup of `𝔽₂`).

**Main declarations**

- **Smooth fans, self-intersection, and semi-Fano rays**: `IsSmoothPlanarFanRays`, `isSmoothPlanarFanRays_iff`, `isSmoothPlanarFanRays_iff_isRegular`, `finTwoDet_basis_eq`, `finTwoDet_basis_unique`, `divisorSelfInt`, `divisorSelfInt_def`, `IsSmoothPlanarFanRays.prev_add_next_eq_neg_selfInt_smul`, `IsSmoothPlanarFanRays.prev_add_selfInt_smul_add_next`, `IsSmoothPlanarFanRays.divisorSelfInt_eq_of_relation`, `IsSemiFanoPlanarFanRays`, `isSemiFanoPlanarFanRays_iff`.
- **Star subdivision**: `starSubdividePlanarRays`, `starSubdividePlanarRays_def`, `starSubdividePlanarRays_insert`, `starSubdividePlanarRays_succAbove`, `mem_range_starSubdividePlanarRays_iff`, `IsSmoothPlanarFanRays.starSubdivide`, `IsSmoothPlanarFanRays.isSubdivision_starSubdivide`, `IsSmoothPlanarFanRays.divisorSelfInt_starSubdivide_insert`, `IsSmoothPlanarFanRays.divisorSelfInt_starSubdivide_left`, `IsSmoothPlanarFanRays.divisorSelfInt_starSubdivide_right`, `IsSmoothPlanarFanRays.divisorSelfInt_starSubdivide_of_ne`, `isSemiFanoPlanarFanRays_starSubdividePlanarRays_iff`.
- **Semi-Fano cone-coordinate bounds & `-2`-chains**: `IsSmoothPlanarFanRays.negTwoChain_ray_eq`, `IsSmoothPlanarFanRays.blowup_negTwoChain_ray_eq`, `semiFano_pos_coord_ray_eq`, `semiFano_pos_coord_chain_selfInt`, `semiFano_max_pos_coord_selfInt_gt_neg_two`, `semiFano_fan_sums`, `semiFano_fan_sums_coords`, `semiFano_no_new_directions_right`, `semiFano_no_new_directions_left`, `semiFano_no_new_directions`.
- **Chan–Lau binomial weights**: `chanLauBinomialWeight`, `chanLauBinomialWeight_def`, `chanLauBinomialWeight_pos`, `chanLauBinomialWeight_symm`, `chanLauBinomialWeight_succ_succ`, `chanLauBinomialWeight_recurrence`, `chanLauBinomialWeight_eq_choose_add_choose`.
- **Witnesses & sharpness counterexamples**: `hirzebruchRays`, `isSmoothPlanarFanRays_hirzebruchRays`, `divisorSelfInt_hirzebruchRays`, `isSemiFanoPlanarFanRays_hirzebruchRays_iff`, `isSemiFanoPlanarFanRays_stdProjPlane`, `isSemiFanoPlanarFanRays_p1ProdP1`, `isSemiFanoPlanarFanRays_hirzebruchOne`, `isSemiFanoPlanarFanRays_starSubdivide_stdProjPlane`, `hirzebruchTwoRays`, `isSemiFanoPlanarFanRays_hirzebruchTwo`, `isSemiFanoPlanarFanRays_starSubdivide_hirzebruchTwo_two`, `not_isSemiFanoPlanarFanRays_starSubdivide_hirzebruchTwo_zero`, `hirzebruchTwo_zero_violates_fan_sums`, `hirzebruchTwo_zero_violates_no_new_directions`, `hirzebruchThreeRays`, `isSmoothPlanarFanRays_hirzebruchThree`, `not_isSemiFanoPlanarFanRays_hirzebruchThree`, `hirzebruchThree_violates_fan_sums`, `hirzebruchThree_violates_no_new_directions`, `not_isSmoothPlanarFanRays_singularFakeProjPlane`.

**Literature-linked results**

- *theorem, close match* — Proves adjacent-ray expansion r_{i-1} + r_{i+1} = -D_i² r_i, star-subdivision self-intersection shifts, semi-Fano cone bounds, and sharpness on F_2 vs. non-semi-Fano F_3. (80 declarations; Danilov 1978; Poonen & Rodriguez-Villegas 2000; Nill 2005)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*


### Simplicial Toric Cones, Ray Sublattices, and Cone Multiplicity

`PaperLib.Geometry.Toric.SimplicialCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SimplicialCone.lean) · 53 public theorems · 14 definitions · 956 lines

Flags: 1 formalization caveat

This module develops simplicial toric cones, simplicial fans, the sublattice generated by primitive ray generators, and the multiplicity of a toric cone inside its saturated cone sublattice, connecting combinatorial simpliciality and index-one multiplicity to `TauCeti.Toric.IsRegularCone` and `TauCeti.Toric.Fan.IsRegular`:

- **Simplicial cones and fans**: `TauCeti.Toric.IsSimplicialCone` combines `TauCeti.Toric.IsToricCone` with `PointedCone.IsSimplicial`, and `TauCeti.Toric.Fan.IsSimplicial` lifts simpliciality to fans.
- **Ray sublattice and cone multiplicity**: for a toric cone in an integral lattice, `TauCeti.Toric.raySublattice` is the additive subgroup generated by the canonical primitive ray generators, sitting inside the saturated sublattice `TauCeti.Toric.coneSublattice` with the same real linear span; `TauCeti.Toric.coneMultiplicity` is the relative index `[N_σ : N_{σ, ray}]`.
- **Primitive-generator linear independence, ray basis, and rank formulas**: a toric cone in an integral lattice is simplicial if and only if its primitive ray generators are linearly independent over `ℝ` (equivalently over `ℤ`), giving the canonical `ℤ`-basis `TauCeti.Toric.IsSimplicialCone.rayBasis` of `N_{σ, ray}`, equality of the real cone dimension and the integral rank of `N_σ` with `Nat.card (ToricRay σ)`, positivity of the cone multiplicity, and the annihilation law `mult(σ) • n ∈ N_{σ, ray}` for `n ∈ N_σ`.
- **Multiplicity-one criterion for regularity and domain-authentic witnesses**: a toric cone (or fan) in an integral lattice is regular if and only if it is simplicial and every cone has multiplicity `1`, illustrated by the singular simplicial quadric cone `quadricCone` in `ℝ²` of multiplicity `2` and the non-simplicial toric cone `squarePyramidCone` over a unit square in `ℝ³`.

**Main declarations**

- `TauCeti.Toric.IsSimplicialCone`, `TauCeti.Toric.isSimplicialCone_iff`, `TauCeti.Toric.Fan.IsSimplicial`, `TauCeti.Toric.Fan.isSimplicial_iff`: simplicial toric cones and simplicial fans.
- `TauCeti.Toric.raySublattice`, `TauCeti.Toric.coneMultiplicity`, `TauCeti.Toric.raySublattice_le_coneSublattice`, `TauCeti.Toric.span_image_raySublattice_eq_span`: the ray sublattice and cone multiplicity.
- `TauCeti.Toric.isSimplicialCone_iff_linearIndependent_primitiveGenerator`, `TauCeti.Toric.isSimplicialCone_iff_linearIndependent_int_primitiveGenerator`, `TauCeti.Toric.IsSimplicialCone.rayBasis`, `TauCeti.Toric.IsSimplicialCone.finrank_span`, `TauCeti.Toric.IsSimplicialCone.finrank_coneSublattice`, `TauCeti.Toric.IsSimplicialCone.coneMultiplicity_pos`, `TauCeti.Toric.IsSimplicialCone.coneMultiplicity_nsmul_mem_raySublattice`: linear-independence characterizations, canonical ray basis, rank identities, and multiplicity properties.
- `TauCeti.Toric.IsSimplicialCone.coneMultiplicity_eq_one_iff`, `TauCeti.Toric.IsRegularCone.coneMultiplicity_eq_one`, `TauCeti.Toric.isRegularCone_iff_isSimplicialCone_and_coneMultiplicity_eq_one`, `TauCeti.Toric.IsToricCone.isRegularCone_iff_isSimplicial_and_coneMultiplicity_eq_one`, `TauCeti.Toric.Fan.isRegular_iff_isSimplicial_and_coneMultiplicity_eq_one`: regularity via multiplicity one.
- `TauCeti.Toric.quadricCone`, `TauCeti.Toric.quadricGensR`, `TauCeti.Toric.quadricGensZ`, `TauCeti.Toric.linearIndependent_quadricGensR`, `TauCeti.Toric.quadricCone_eq_hull_range`, `TauCeti.Toric.isSimplicialCone_quadricCone`, `TauCeti.Toric.quadricToricRayEquiv`, `TauCeti.Toric.primitiveGenerator_quadricCone`, `TauCeti.Toric.coneSublattice_quadricCone_eq_top`, `TauCeti.Toric.mem_raySublattice_quadricCone_iff`, `TauCeti.Toric.coneMultiplicity_quadricCone`, `TauCeti.Toric.not_isRegularCone_quadricCone`, `TauCeti.Toric.isSimplicial_ofCone_quadricCone`, `TauCeti.Toric.squarePyramidCone`, `TauCeti.Toric.isToricCone_squarePyramidCone`, `TauCeti.Toric.card_toricRay_squarePyramidCone`, `TauCeti.Toric.not_isSimplicialCone_squarePyramidCone`, `TauCeti.Toric.not_isSimplicial_ofCone_squarePyramidCone`: witnesses separating regular, simplicial, and toric cones and fans.

**Literature-linked results**

- *theorem, exact match* — Proves face and product stability of simplicial cones, linear independence of primitive ray generators, regularity iff cone multiplicity equals 1, and non-simpliciality of the square-pyramid cone. (53 declarations; Danilov 1978; Pommersheim 1993; Morelli 1993)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*


### Simplicial Refinements of Arbitrary Rational Polyhedral Fans

`PaperLib.Geometry.Toric.SimplicialRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SimplicialRefinement.lean) · 13 public theorems · 1 definitions · 821 lines

Every finite toric fan `Φ : Fan i` in an integral lattice `(N, V, i)` admits a simplicial subdivision `Ψ : Fan i` (`Ψ.IsSubdivision Φ` and `Ψ.IsSimplicial`), and simpliciality of a finite fan is preserved under arbitrary single-vector star subdivisions, proved under standard Lean axioms:

1. **Ray-count monotonicity & option-basis extension (`Toric.*`)**: proper faces of salient finitely generated cones have strictly fewer rays (`Toric.card_toricRay_lt_of_isFaceOf`), adjoining a ray outside a face of a simplicial toric cone preserves linear independence of primitive generators (`Toric.hull_singleton_sup_option_basis`, `Toric.isSimplicialCone_hull_singleton_sup`), and joining any single ray adds at most one extreme ray (`Toric.card_toricRay_hull_singleton_sup_le`).
2. **Simplicial refinement & star-subdivision stability (`TauCeti.Toric.Fan.*`)**: star-subdividing at the sum of primitive ray generators of a minimal non-simplicial cone strictly decreases ray counts of non-simplicial cones in `Multiset.IsDershowitzMannaLT`, yielding `Fan.exists_isSimplicial_isSubdivision`, while `Fan.IsSimplicial.starSubdivisionAt` proves that star subdivisions preserve simpliciality.
3. **Rank-3 non-simplicial witness (`Toric.*`)**: explicit facet inequalities `Toric.mem_squarePyramidCone_iff`, explicit simplicial star subdivision of `squarePyramidCone` at `(1, 1, 2)` (`Toric.squarePyramidCone_starSubdivisionAt_isSubdivision_and_isSimplicial`), and instantiation of `Fan.exists_isSimplicial_isSubdivision` on `squarePyramidCone` (`Toric.squarePyramidCone_exists_isSimplicial_isSubdivision`).

**Main declarations**

- `Toric.card_toricRay_lt_of_isFaceOf`, `Toric.hull_singleton_sup_option_basis`, `Toric.isSimplicialCone_hull_singleton_sup`, `Toric.card_toricRay_hull_singleton_sup_le`, `Toric.hull_singleton_sup_ray_card_and_sublattice`, `Toric.hull_omit_ray_face`, `Toric.isPrimitive_of_coneSublattice`, `Toric.nonempty_coneSublattice_linearEquiv_fin`.
- `TauCeti.Toric.Fan.exists_isSimplicial_isSubdivision`, `TauCeti.Toric.Fan.IsSimplicial.starSubdivisionAt`.
- `Toric.mem_squarePyramidCone_iff`, `Toric.squarePyramidCone_starSubdivisionAt_isSubdivision_and_isSimplicial`, `Toric.squarePyramidCone_exists_isSimplicial_isSubdivision`.

**Literature-linked results**

- *theorem, exact match* — Proves that every finite toric fan admits a simplicial fan refinement without adding new rays, preservation of simpliciality under star subdivision, and triangulation of the square-pyramid cone. (13 declarations; Danilov 1978; Morelli 1993; Pommersheim 1993)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*


### The Number-12 Identity and Dual Edge Chain for Smooth Complete Planar Toric Fans

`PaperLib.Geometry.Toric.SmoothFanTwelve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SmoothFanTwelve.lean) · 16 public theorems · 3 definitions · 1,013 lines

This module establishes the classical Poonen–Rodriguez-Villegas number-12 identity and the associated closed dual edge chain for smooth (unimodular) complete planar toric fans on `intCastVec : (Fin 2 → ℤ) →+ (Fin 2 → ℝ)`, built directly on `IsSmoothPlanarFanRays` and `divisorSelfInt` (`PaperLib.Geometry.Toric.SemiFanoBlowup`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Toric.smoothPairDual`: the unique integral covector pairing to `-1` with a unimodular pair `(u, v)` in `ℤ²`.
- `PaperLib.Toric.smoothConeDual`: the integral dual functional `m_i ∈ ℤ²` of the `i`-th maximal cone `(r i, r (cyclicNext i))` of a smooth complete planar fan.

**Main results**

- `PaperLib.Toric.dot_smoothPairDual_left`, `PaperLib.Toric.dot_smoothPairDual_right`, `PaperLib.Toric.smoothPairDual_eq_of_dot_neg_one`, `PaperLib.Toric.finTwoDet_smoothPairDual_consecutive`: pairing, uniqueness, and consecutive determinant identity for `smoothPairDual`.
- `PaperLib.Toric.IsSmoothPlanarFanRays.dot_smoothConeDual_left`, `PaperLib.Toric.IsSmoothPlanarFanRays.dot_smoothConeDual_right`, `PaperLib.Toric.IsSmoothPlanarFanRays.det_smoothConeDual_prev_self`: dual edge determinant identity `finTwoDet (smoothConeDual r (cyclicPrev i)) (smoothConeDual r i) = 2 + divisorSelfInt r i`.
- `PaperLib.Toric.IsSmoothPlanarFanRays.sum_three_add_divisorSelfInt_eq_twelve`: the Poonen–Rodriguez-Villegas number-12 identity `∑ i : Fin c, (3 + divisorSelfInt r i) = 12`.
- `PaperLib.Toric.IsSmoothPlanarFanRays.sum_two_add_divisorSelfInt_eq_twelve_sub_card`, `PaperLib.Toric.IsSmoothPlanarFanRays.sum_det_smoothConeDual_eq`: closed dual edge chain determinant identity `∑ i, finTwoDet (smoothConeDual r (cyclicPrev i)) (smoothConeDual r i) = 12 - c`.
- `PaperLib.Toric.sum_three_add_divisorSelfInt_stdProjPlane`, `PaperLib.Toric.sum_three_add_divisorSelfInt_hirzebruchRays`: concrete verification on `ℙ²` and all Hirzebruch fans `𝔽_a`.

**Literature-linked results**

- *theorem, exact match* — Proves the Poonen-Rodriguez-Villegas number-12 identity ∑_i (3 + D_i²) = 12 (equivalently ∑_i D_i² = 12 - 3c) for every smooth complete planar toric fan, verified on P² and Hirzebruch surfaces. (16 declarations; Poonen & Rodriguez-Villegas 2000; Danilov 1978; Castryck 2011)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Castryck 2011](https://doi.org/10.1007/s00454-011-9376-2), *Moving Out the Edges of a Lattice Polygon*


### Rational Support Functions, Support Disjointness, Fan Refinements, and Conical Monge–Ampère

`PaperLib.Geometry.Toric.SupportDisjointness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SupportDisjointness.lean) · 43 public theorems · 12 definitions · 1,107 lines

For a finite toric fan `Φ : Fan i` in an integral lattice `i : N →+ V`, this module develops the piecewise-linear and convex-analytic foundations for torus-invariant `ℚ`-Cartier divisors:

- **Rational support functions (`Fan.RatSupportFunction`)**: functions `Φ.support → ℝ` agreeing on each cone `σ ∈ Φ.cones` with a rational multiple `(q : ℝ) * Φ.lattice.realCharacter m x`, with `AddCommGroup` and `Module ℚ` structures, canonical embedding `SupportFunction.toRat`, contravariant `ℚ`-linear pullback `RatSupportFunction.comap`, and denominator clearing `exists_pos_nsmul_eq_supportFunction`.
- **Cone-support disjointness**: the cone-hyperplane avoidance lemma `exists_forall_eq_zero_of_prod_eq_zero_on_cone`, the toric divisor support `Fan.toricDivisorSupport` (characterized by rays in `mem_toricDivisorSupport_iff_exists_ray`), and the complete-fan disjointness equivalence `iInter_toricDivisorSupport_eq_empty_iff`.
- **Fan refinements, linear-equivalence preimages, and chamber realization**: `Fan.commonRefinement`, `IsIntegralLattice.extendLinearEquivOfInjective`, `Fan.preimageOfLinearEquiv`, and simultaneous complete-fan realization of finite rational minima (`exists_complete_fan_realizing_ratMin`, `exists_complete_fan_realizing_fin_ratMin`).
- **Conical Monge–Ampère Dirac mass**: for convex positively homogeneous `f : E → ℝ` on a finite-dimensional real inner product space, `subdifferential_subset_frontier_of_ne_zero`, `mongeAmpereMeasure_of_posHom_eq_dirac`, and `integral_posHom_mongeAmpereMeasure_eq_zero`.
- **Examples**: disjoint and overlapping support-function examples on `projectiveLineFan`, plus the one-dimensional example `x ↦ |x|` with `MA(abs) = 2 • δ_0`.

**Main declarations**

- `TauCeti.Toric.Fan.RatSupportFunction`, `TauCeti.Toric.Fan.SupportFunction.toRat`, `TauCeti.Toric.Fan.RatSupportFunction.comap`, `TauCeti.Toric.Fan.RatSupportFunction.exists_pos_nsmul_eq_supportFunction`.
- `TauCeti.Toric.exists_forall_eq_zero_of_prod_eq_zero_on_cone`, `TauCeti.Toric.Fan.toricDivisorSupport`, `TauCeti.Toric.Fan.mem_toricDivisorSupport_iff_exists_ray`, `TauCeti.Toric.Fan.iInter_toricDivisorSupport_eq_empty_iff`.
- `TauCeti.Toric.Fan.commonRefinement`, `TauCeti.Toric.Fan.commonRefinement_isSubdivision_left`, `TauCeti.Toric.Fan.commonRefinement_isSubdivision_right`, `TauCeti.Toric.IsIntegralLattice.extendLinearEquivOfInjective`, `TauCeti.Toric.Fan.preimageOfLinearEquiv`, `TauCeti.Toric.Fan.preimageOfLinearEquivHom`, `TauCeti.Toric.exists_complete_fan_realizing_ratMin`, `TauCeti.Toric.exists_complete_fan_realizing_fin_ratMin`.
- `TauCeti.Toric.subdifferential_subset_frontier_of_ne_zero`, `TauCeti.Toric.mongeAmpereMeasure_of_posHom_eq_dirac`, `TauCeti.Toric.integral_posHom_mongeAmpereMeasure_eq_zero`.
- `TauCeti.Toric.p1DisjointRatSupportPair`, `TauCeti.Toric.p1OverlappingRatSupportPair`, `TauCeti.Toric.mongeAmpereMeasure_abs_eq_two_dirac`.

**Literature-linked results**

- *theorem, close match* — Proves vector-space and refinement laws for Q-support functions, ray characterizations of divisor supports, Dirac concentration at 0 of conical Monge-Ampère measures, and P¹ disjoint/overlapping witnesses. (43 declarations; Danilov 1978; Delzant 1988; Guillemin 1994; Morelli 1993)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*


### Integral Support Functions, Divisorial Polyhedra, and Convexity Criteria on Toric Fans

`PaperLib.Geometry.Toric.SupportFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SupportFunction.lean) · 98 public theorems · 19 definitions · 1,087 lines

For a finite fan `Φ` in an integral lattice `i : N →+ V` (`TauCeti.Toric.Fan i`), Cartier divisors correspond to piecewise-linear integral support functions on `Φ.support`, while global sections correspond to lattice points in a dual polyhedron cut out by primitive ray generators:

- **Support functions & polyhedra**: `SupportFun`, `maxCones`, `SupportFun.eval`, convexity predicates, `divisorGlobalSections`, `continuousCharacter`, and `divisorPolyhedron`.
- **Cartier–support isomorphism**: `cartierEquivSupportFunction` and principal translation rules.
- **Convexity, compactness & vertices**: `IsComplete.iUnion_maxCones_eq_univ`, `maxConeCharacter`, `isUpperConvex_iff_isCharUpperConvex`, `isCompact_divisorPolyhedron`, minima, and vertices.
- **Projective line**: `p1PosRay`, `p1NegRay`, `p1DegreeHom`, class/Picard isomorphisms to `ℤ`, degree criteria for upper convexity, and section counts of `d • D_-`.

**Main declarations**

- `TauCeti.Toric.Fan.SupportFun`, `TauCeti.Toric.Fan.maxCones`, `TauCeti.Toric.Fan.SupportFun.eval`, `TauCeti.Toric.Fan.SupportFun.IsUpperConvex`, `TauCeti.Toric.Fan.SupportFun.IsCharUpperConvex`, `TauCeti.Toric.continuousCharacter`, `TauCeti.Toric.Fan.SupportFun.IsStrictlyUpperConvex`, `TauCeti.Toric.Fan.divisorPolyhedron`, `TauCeti.Toric.Fan.divisorGlobalSections`, `TauCeti.Toric.Fan.cartierEquivSupportFunction`, `TauCeti.Toric.Fan.divisorGlobalSections_add_characterDivisorHom`, `TauCeti.Toric.Fan.divisorPolyhedron_add_characterDivisorHom`.
- `TauCeti.Toric.Fan.IsComplete.iUnion_maxCones_eq_univ`, `TauCeti.Toric.Fan.isCompact_divisorPolyhedron`, `TauCeti.Toric.Fan.SupportFun.maxConeCharacter`, `TauCeti.Toric.Fan.SupportFun.isUpperConvex_iff_isCharUpperConvex`, `TauCeti.Toric.Fan.isLeast_image_divisorPolyhedron_of_isUpperConvex`, `TauCeti.Toric.Fan.isLeast_image_divisorGlobalSections_of_isUpperConvex`, `TauCeti.Toric.Fan.SupportFun.maxConeCharacter_injective_of_isStrictlyUpperConvex`, `TauCeti.Toric.Fan.SupportFun.IsStrictlyUpperConvex.mem_extremePoints_divisorPolyhedron`.
- `TauCeti.Toric.Fan.p1PosRay`, `TauCeti.Toric.Fan.p1NegRay`, `TauCeti.Toric.Fan.p1DegreeHom`, `TauCeti.Toric.Fan.p1ClassGroupEquivInt`, `TauCeti.Toric.Fan.p1PicardGroupEquivInt`, `TauCeti.Toric.Fan.isUpperConvex_projectiveLineFan_iff`, `TauCeti.Toric.Fan.isStrictlyUpperConvex_projectiveLineFan_iff`, `TauCeti.Toric.Fan.ncard_divisorGlobalSections_p1NegRay`, `TauCeti.Toric.Fan.divisorGlobalSections_p1NegRay_eq_empty_of_neg`.

**Literature-linked results**

- *theorem, exact match* — Proves the isomorphism between Cartier divisors and integral support functions, invariance of section counts under principal divisors, convexity characterizations, and Riemann-Roch counts on P¹. (98 declarations; Danilov 1978; Delzant 1988; Guillemin 1994)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*


### One-Dimensional Guillemin–Abreu–Mabuchi Toric Symplectic Potentials

`PaperLib.Geometry.Toric.SymplecticPotentials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/SymplecticPotentials.lean) · 85 public theorems · 10 definitions · 945 lines

Flags: 3 formalization caveats

General one-dimensional Guillemin–Abreu–Mabuchi toric Kähler potential theory in moment-polytope coordinates on open intervals and rays of `ℝ`: Guillemin facet entropy potentials and two-facet interval potentials, Legendre–Kähler duality (`toricLogRadius`, `toricKahlerConjugate`) with inverse-coordinate chain rules and affine gauge invariance, `Fin 1` action-angle `2 × 2` block metric instantiation (`toricHessianMat1D`), Mabuchi imaginary-time convex deformations with quadratic coherent-state square completion, 1D Abreu inverse metric and scalar curvature with twice-integrated-by-parts boundary pairing and endpoint Dirac concentration on `[a, b]` and `[a, ∞)`, and the `TauCeti.Toric.IsDelzant` shifted-interval equivalence and curvature witnesses.

**Main declarations**

- `ToricSymplectic.toricFacetPotential`, `ToricSymplectic.guilleminIntervalPotential`, `ToricSymplectic.guilleminRayPotential`, `ToricSymplectic.toricLogRadius`, `ToricSymplectic.toricKahlerConjugate`, `ToricSymplectic.toricHessianMat1D`, `ToricSymplectic.mabuchiDeformedPotential`, `ToricSymplectic.rotationalHamiltonian1D`, `ToricSymplectic.abreuInverseMetric`, `ToricSymplectic.abreuScalarCurvature1D`.
- `ToricSymplectic.hasDerivAt_toricKahlerConjugate_comp_inv`, `ToricSymplectic.hasDerivAt_deriv_toricKahlerConjugate_comp_inv`, `ToricSymplectic.coherentStateExponent_complete_sq`, `ToricSymplectic.mabuchi_rotational_exponent_eq`, `ToricSymplectic.intervalIntegral_neg_second_deriv_mul`, `ToricSymplectic.tendsto_intervalIntegral_neg_second_deriv_mul`, `ToricSymplectic.tendsto_integral_Ici_neg_second_deriv_mul`, `ToricSymplectic.isDelzant_shifted_interval_iff`, `ToricSymplectic.abreuScalarCurvature1D_guillemin_unit_interval`, `ToricSymplectic.abreuScalarCurvature1D_rotationalHamiltonian1D`.

**Literature-linked results**

- *theorem, exact match* — Proves strict convexity and Legendre involutivity of Guillemin potentials, positive-definiteness and integrability of toric block Kähler structures, and Abreu's constant scalar curvature formula on S². (85 declarations; Guillemin 1994; Abreu 1998; Donaldson 2002; Delzant 1988)

**Sources**: [Guillemin 1994](https://doi.org/10.1007/978-1-4612-0269-1), *Moment Maps and Combinatorial Invariants of Hamiltonian Tn-spaces*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*; [Abreu 1998](https://doi.org/10.1142/s0129167x98000282), *Kähler Geometry of Toric Varieties and Extremal Metrics*; [Donaldson 2002](https://doi.org/10.4310/jdg/1090950195), *Scalar Curvature and Stability of Toric Varieties*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*


### Brion–Vergne Lattice-Cone Todd Series and Primitive Localization

`PaperLib.Geometry.Toric.ToddSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/ToddSeries.lean) · 40 public theorems · 12 definitions · 1,216 lines

Flags: 5 formalization caveats

This module develops the algebraic and complex-analytic theory of Brion–Vergne Todd series and normalized Todd functions on ordered simplicial lattice cones `C : LatticeCone n n`, their analytic Taylor expansion, the $\mathfrak{S}_q$-primitive polynomial submonoid and Gauss integrality lemma, and shared-facet pole cancellation.

**Main declarations**

- `TauCeti.Toric.toddFactorComplex`, `TauCeti.Toric.coneToddComplex`, `TauCeti.Toric.normalizedToddComplex`, `TauCeti.Toric.normalizedToddComplex_eq_inv_det_mul_sum`: univariate complex Todd factor $z / (1 - u e^{-z})$, cone Todd series $\mathrm{Todd}_C$, and normalized meromorphic Todd function $S(C)(y)$.
- `TauCeti.Toric.IsDualLatticeInt`, `TauCeti.Toric.coneToddCoeff`, `TauCeti.Toric.coneToddPoly`, `TauCeti.Toric.nonsingularToddPoly`, `TauCeti.Toric.dualLinearFormRat`, `TauCeti.Toric.toddPolyFunctionT`, `TauCeti.Toric.toddRatFunctionS`: exact rational Todd coefficients, homogeneous $N$-th Todd polynomials $\mathrm{Todd}_C^N$ and $\mathrm{Todd}^N$, coordinate-free polynomial $T^N(C)$ and rational function $S^N(C)$, `GL_n(ℤ)`-invariance, nonsingular evaluation, alternating ray-permutation law, universal denominator clearing, and coordinate-change compatibility.
- `TauCeti.Toric.hasSum_coneToddPoly_eq_coneToddComplex`, `TauCeti.Toric.hasSum_toddPolyFunctionT_eq_coneToddComplex`: analytic Taylor expansion of `coneToddComplex` and `toddPolyFunctionT` along dual-basis coordinates.
- `MvPolynomial.isCoprimeContent`, `MvPolynomial.primitiveModSubmonoid`, `MvPolynomial.int_of_mem_primitiveModSubmonoid_and_pow_dvd`, `TauCeti.Toric.toddRatFunctionS_add_sharedFacet_no_pole`: $\mathfrak{S}_q$-primitive polynomial submonoid, Gauss integrality lemma, and shared-facet pole cancellation.

**Literature-linked results**

- *theorem, exact match* — Proves analytic Taylor identities for cone Todd series, GL_n(ℤ)-equivariance, reduction to classical Hirzebruch Todd polynomials on unimodular cones, Gauss integrality, and shared-facet pole cancellation. (40 declarations; Brion & Vergne 1997; Pommersheim 1993; Cappell & Shaneson 1994)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [Pommersheim 1993](https://doi.org/10.1007/bf01444874), *Toric varieties, lattice points and Dedekind sums*; [Cappell & Shaneson 1994](https://doi.org/10.1090/s0273-0979-1994-00436-7), *Genera of algebraic varieties and counting of lattice points*


### Torus-Invariant Weil and Cartier Divisors, Class Group, and Picard Group

`PaperLib.Geometry.Toric.WeilDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Toric/WeilDivisor.lean) · 52 public theorems · 14 definitions · 588 lines

For a finite fan `Φ` in an integral lattice `i : N →+ V` (`TauCeti.Toric.Fan i`), the rays `ρ : Φ.Ray` index torus-invariant prime Weil divisors, characters `m : N →+ ℤ` give principal divisors via primitive ray generators, and local principalizability on each cone `σ ∈ Φ.cones` defines torus-invariant Cartier divisors:

- **Global ray primitive generators**: `TauCeti.Toric.Fan.rayGenerator`, compatible with `TauCeti.Toric.primitiveGenerator` (`primitiveGenerator_toToricRay`, `primitiveGenerator_rayEquiv`) and generating every cone `σ : Φ.cones` (`hull_rayGenerator_eq_cone`).
- **Weil divisors, principal divisors, and class group**: `TauCeti.Toric.Fan.ToricWeilDivisor`, `TauCeti.Toric.Fan.primeWeilDivisor` (`eq_sum_primeWeilDivisor`), effectivity `TauCeti.Toric.Fan.IsEffectiveWeilDivisor` (`effectiveWeilSubmonoid`), `TauCeti.Toric.Fan.characterDivisorHom`, and `TauCeti.Toric.Fan.WeilClassGroup` (`mkClassGroup`).
- **Exact sequence and injectivity**: `exact_characterDivisorHom_mkClassGroup`, `span_range_rayGenerator_eq_span_support`, and `characterDivisorHom_injective_tfae`.
- **Cartier divisors and Picard group**: `TauCeti.Toric.Fan.IsCartierDivisor` (`cartierSubgroup`), `TauCeti.Toric.Fan.principalCartierHom`, `TauCeti.Toric.Fan.CartierPicardGroup` (`mkPicardGroup`), and `TauCeti.Toric.Fan.picardToClassHom` (`picardToClassHom_injective`).

**Main declarations**

- `TauCeti.Toric.Fan.rayGenerator`, `TauCeti.Toric.Fan.rayGenerator_injective`, `TauCeti.Toric.Fan.primitiveGenerator_toToricRay`, `TauCeti.Toric.Fan.hull_rayGenerator_eq_cone`.
- `TauCeti.Toric.Fan.ToricWeilDivisor`, `TauCeti.Toric.Fan.primeWeilDivisor`, `TauCeti.Toric.Fan.eq_sum_primeWeilDivisor`, `TauCeti.Toric.Fan.IsEffectiveWeilDivisor`, `TauCeti.Toric.Fan.effectiveWeilSubmonoid`, `TauCeti.Toric.Fan.characterDivisorHom`, `TauCeti.Toric.Fan.WeilClassGroup`, `TauCeti.Toric.Fan.mkClassGroup`.
- `TauCeti.Toric.Fan.exact_characterDivisorHom_mkClassGroup`, `TauCeti.Toric.Fan.span_range_rayGenerator_eq_span_support`, `TauCeti.Toric.Fan.characterDivisorHom_injective_tfae`.
- `TauCeti.Toric.Fan.IsCartierDivisor`, `TauCeti.Toric.Fan.cartierSubgroup`, `TauCeti.Toric.Fan.principalCartierHom`, `TauCeti.Toric.Fan.CartierPicardGroup`, `TauCeti.Toric.Fan.mkPicardGroup`, `TauCeti.Toric.Fan.picardToClassHom`, `TauCeti.Toric.Fan.picardToClassHom_injective`.

**Literature-linked results**

- *theorem, exact match* — Proves exactness criteria for M → Div_T(X_Φ) → Cl(X_Φ) → 0, injectivity of character divisors iff rays span V (hence on complete fans), and injectivity of Pic(X_Φ) → Cl(X_Φ). (52 declarations; Danilov 1978; Morelli 1993; Delzant 1988)

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Danilov 1978](https://doi.org/10.1070/rm1978v033n02abeh002305), *The geometry of toric varieties*; [Morelli 1993](https://doi.org/10.1006/aima.1993.1033), *Pick's Theorem and the Todd Class of a Toric Variety*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*


