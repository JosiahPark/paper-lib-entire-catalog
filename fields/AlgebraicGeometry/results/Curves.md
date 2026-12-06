# Curves

Area `PaperLib.AlgebraicGeometry.Curves` of DeepMind's PaperLib: 29 modules, 1,242 public theorems, 280 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineCurve` | 73 | Affine Algebraic Curves over a Field: Local DVRs, Ramification, and Normalization |
| `AffinePlaneCurve` | 61 | Affine Plane Curves, Homogenization, Places at Infinity, and Hyperbolicity |
| `ArithmeticCurve/GoodReduction` | 63 | Fiberwise Smoothness, Smooth Proper Curve Families, and Good Reduction |
| `ArithmeticCurve/MinimalModels` | 58 | DVR Ramification, Model Domination Joins, and Minimal Models of Arithmetic Curves |
| `ArithmeticCurve/SectionMultiplicity` | 18 | Integral Sections, Special-Fiber Multiplicities, and Rational-Point Obstructions |
| `ArithmeticCurve/ValuationFiber` | 80 | Valuative Section Extension and Rational-Point Specialization |
| `ArithmeticCurve/VerticalDivisor` | 78 | Horizontal and Vertical Weil Divisors and Generic-Fiber Closure |
| `BrillNoether` | 69 | Brill–Noether Numerics, Castelnuovo's Base-Point-Free Pencil Trick, and the Petri Map |
| `Clifford` | 90 | Speciality, Clifford's Theorem, Serre Duality Symmetry, and High-Degree Positivity on Curves |
| `DualGraphDivisor` | 96 | Chip-Firing, Baker–Norine Rank, and Reduced Divisors on Dual Graphs |
| `DualGraphSubdivision` | 60 | Uniform Edge Subdivision and Rational Metric Divisors on Dual Graphs |
| `FiniteMorphism` | 101 | Finite Morphisms of Regular Proper Curves, Divisor Pullback, and Riemann–Hurwitz |
| `HurwitzBound` | 16 | Sharp Hurwitz Wild Bound, Extremality of $(2, 3, 7)$, and Concrete Witnesses |
| `Hyperelliptic/Basic` | 30 | Hyperelliptic Curves in Rosenhain Form: Equations, Smoothness, and Regularity |
| `Hyperelliptic/CartierManin` | 35 | Cartier--Manin Matrices of Hyperelliptic Curves in Rosenhain Form |
| `Hyperelliptic/HasseWitt` | 18 | Cartier–Manin Matrices and Hasse–Witt Ordinarity of Hyperelliptic Curves |
| `Hyperelliptic/WeierstrassDiscriminant` | 26 | Generalized Hyperelliptic Weierstrass Equations and Universal Discriminants |
| `Hyperelliptic/WeierstrassModels` | 40 | Weierstrass Models, Minimal Weierstrass Models, and Pointed Chains of Hyperelliptic Curves |
| `Hyperelliptic/WeierstrassMultiplicity` | 28 | DVR Gauss Valuations and Pointed Multiplicities of Hyperelliptic Weierstrass Equations |
| `KummerCurveLift` | 6 | Eisenstein Kummer Curve Covers and Multivariate Bertini Point Lifting |
| `LocalIntersection` | 45 | Affine Local Intersection Multiplicity of Plane Algebraic Curves |
| `PlaneAdjoint` | 14 | Gorenstein's Arithmetic Canonical Adjoint Theory for Plane Curves |
| `PlaneBezout` | 6 | Plane Bézout's Theorem via Affine CRT and Graded Koszul Dimension |
| `PlaneRegularDifferentials` | 7 | Regular Differentials of Smooth Projective Plane Curves |
| `ProjectiveIntersection` | 20 | Projective Local Intersection Multiplicity and `GL_3(K)` Invariance |
| `PrymCover` | 30 | Double Covers, Anti-Invariant Homology, and Prym Quotients |
| `SeparatingNode` | 22 | Separating-Node Retraction Gluing and Inaba's Linear-System Rank Formula |
| `SphericalCover` | 44 | Spherical Systems of Generators, Stabilizer Sets, and Hurwitz Covers |
| `StrictClifford` | 8 | Strict Clifford Bound on Algebraic Curves |

### Affine Algebraic Curves over a Field: Local DVRs, Ramification, and Normalization

`PaperLib.AlgebraicGeometry.Curves.AffineCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/AffineCurve.lean) · 73 public theorems · 17 definitions · 1,447 lines

Flags: 1 formalization caveat

For a field `K` and a `K`-scheme `X`, an *affine algebraic curve* (`Scheme.IsAffineCurveOver`) is an affine variety over `K` with `X.varietyDim K = 1`, and a *smooth affine curve* (`Scheme.IsSmoothAffineCurveOver`) additionally satisfies `Smooth (X ↘ Spec (.of K))`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `AlgebraicGeometry.Scheme.IsAffineCurveOver`, `IsSmoothAffineCurveOver`, `coordRingSpecAlgEquiv`, `Hom.appTopAlgHomAffineCurve`, `isAffineCurveOver_spec_iff`, `isRegular_iff_isDedekindDomain_of_isAffineCurveOver`, `exists_dominant_to_affineLine`.
- `AlgebraicGeometry.Scheme.closedPointIdeal`, `existsUnique_isClosed_closedPointIdeal_eq`, `stalkSubalgebra`, `isDiscreteValuationRing_stalkSubalgebra`, `iInf_stalkSubalgebra_closedPoints_eq_bot`.
- `AlgebraicGeometry.Scheme.Hom.appTop_injective_of_isDominant`, `Hom.fractionRingMap`, `Hom.finiteDimensional_fractionRing`, `Hom.stalkSubalgebraMap`, `Hom.curveRamificationIdx`, `Hom.curveBranchLocus`, `Hom.finite_ramifiedClosedPoints`, `Hom.finite_curveBranchLocus`.
- `AlgebraicGeometry.Scheme.normalizationTopAlgEquiv`, `instIsAffineCurveOverNormalization`, `instIsSmoothAffineCurveOverNormalization`, `conductorIdeal`, `conductorIdeal_ne_bot`, `finiteDimensional_quotient_conductorIdeal`, `finiteDimensional_quotient_map_conductorIdeal`.

**Literature-linked results**

- *theorem, close match* — Proves closed-point maximal-ideal correspondence, the DVR property of regular affine curve stalks, intersection over closed points, and nonvanishing and finite codimension of the conductor ideal. (6 declarations; Hartshorne 1977; Eisenbud 1995; Atiyah & Macdonald 1969)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Affine Plane Curves, Homogenization, Places at Infinity, and Hyperbolicity

`PaperLib.AlgebraicGeometry.Curves.AffinePlaneCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/AffinePlaneCurve.lean) · 61 public theorems · 16 definitions · 982 lines

This module develops reusable algebraic and function-field foundations for affine algebraic hypersurfaces and plane curves over arbitrary fields, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Affine zero sets, vector translations, and Bézout bounds**: evaluation zero loci `PaperLib.MvPolynomial.affineZeroSet` over any extension `L / R`, the coordinate-shift automorphism `PaperLib.MvPolynomial.translatePoly` (`X i ↦ X i - C (v i)`) preserving total degree, irreducibility, and absolute irreducibility while translating the zero locus by `+v`, and finiteness plus the `d₁ * d₂` Bézout intersection bound for non-dividing / non-associated irreducible bivariate polynomials.
2. **Explicit chart homogenization**: canonical degree-`N` and top-degree homogenizations `PaperLib.MvPolynomial.finHomogenize` and `PaperLib.MvPolynomial.topHomogenize` into `ℙⁿ`, recovering the original polynomial under `TauCeti.dehomogenize`, isolating the leading homogeneous form along the hyperplane at infinity under `TauCeti.restrictCoordZero`, avoiding divisibility by `X_last` for nonzero inputs, and preserving/reflecting `MvPolynomial.IsAbsolutelyIrreducible`.
3. **Geometric function field, genus, gonality, places at infinity, hyperbolicity, and `{0, ∞}`-morphisms**: canonical construction of `Ω(C)` (`Ω := AlgebraicClosure K`) for any absolutely irreducible `f ∈ K[X₀, X₁]`, finiteness and nonemptiness of its places at infinity `placesAtInfinity`, the Siegel hyperbolicity characterization `2g - 2 + d_∞ > 0` iff not exceptional (`g = 0 ∧ d_∞ ≤ 2`), gonality and `d_∞ ≤ 2d` obstructions to degree-`≤ d` non-constant `{0, ∞}`-valued morphisms, and explicit parabola results.

**Main definitions**

- `PaperLib.MvPolynomial.affineZeroSet`: evaluation zero locus `{x : σ → L | aeval x f = 0}`.
- `PaperLib.MvPolynomial.translatePoly`: coordinate-shift `R`-algebra automorphism `Xᵢ ↦ Xᵢ - vᵢ`.
- `PaperLib.MvPolynomial.finHomogenize`, `PaperLib.MvPolynomial.topHomogenize`: degree-`N` and top-degree chart homogenizations into `n + 1` variables.
- `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.coordRing`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.functionField`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.coord`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.evalCoordHom`: geometric coordinate ring, function field `Ω(C)`, and affine coordinate functions `x₀, x₁`.
- `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.geometricGenus`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.geometricGonality`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.placesAtInfinity`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.numPlacesAtInfinity`: geometric genus, geometric gonality, places at infinity `C_∞`, and `d_∞ = |C_∞|`.
- `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.IsHyperbolic`, `PaperLib.MvPolynomial.IsExceptionalPlaneCurve`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.HasZeroInftyMapOfDegreeAtMost`: Siegel hyperbolicity, exceptional genus-zero curves with `≤ 2` places at infinity, and bounded-degree `{0, ∞}`-morphisms.

**Main results**

- `PaperLib.MvPolynomial.affineZeroSet_translatePoly`, `PaperLib.MvPolynomial.totalDegree_translatePoly`, `PaperLib.MvPolynomial.irreducible_translatePoly_iff`, `PaperLib.MvPolynomial.isAbsolutelyIrreducible_translatePoly_iff`: translation covariance and invariance of degree, irreducibility, and absolute irreducibility.
- `PaperLib.MvPolynomial.finite_inter_affineZeroSet_of_irreducible_of_not_dvd`, `PaperLib.MvPolynomial.natCard_inter_affineZeroSet_le_of_irreducible_of_not_dvd`, `PaperLib.MvPolynomial.finite_inter_affineZeroSet_of_irreducible`, `PaperLib.MvPolynomial.natCard_inter_affineZeroSet_le_of_irreducible`: affine Bézout finiteness and `deg f * deg g` intersection bounds.
- `PaperLib.MvPolynomial.isHomogeneous_finHomogenize`, `PaperLib.MvPolynomial.dehomogenize_finHomogenize`, `PaperLib.MvPolynomial.isHomogeneous_topHomogenize`, `PaperLib.MvPolynomial.dehomogenize_topHomogenize`, `PaperLib.MvPolynomial.restrictCoordZero_topHomogenize`, `PaperLib.MvPolynomial.not_X_last_dvd_topHomogenize`, `PaperLib.MvPolynomial.isAbsolutelyIrreducible_topHomogenize_iff`: homogeneity, chart recovery, leading-form restriction, non-divisibility, and absolute irreducibility of homogenizations.
- `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.isFunctionField`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.finite_placesAtInfinity`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.nonempty_placesAtInfinity`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.one_le_numPlacesAtInfinity`: function-field structure and finiteness/nonemptiness of `C_∞`.
- `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.isHyperbolic_iff_not_isExceptionalPlaneCurve`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.geometricGonality_le_of_hasZeroInftyMap`, `PaperLib.MvPolynomial.IsAbsolutelyIrreducible.numPlacesAtInfinity_le_two_mul_of_hasZeroInftyMap`, `PaperLib.MvPolynomial.isAbsolutelyIrreducible_parabola`, `PaperLib.MvPolynomial.geometricGonality_and_genus_parabola`: Siegel hyperbolicity dichotomy, gonality and `d_∞ ≤ 2d` obstructions, and parabola genus/gonality evaluation.

**Sources**: Fulton 1989, *Algebraic Curves: An Introduction to Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*


### Fiberwise Smoothness, Smooth Proper Curve Families, and Good Reduction

`PaperLib.AlgebraicGeometry.Curves.ArithmeticCurve.GoodReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ArithmeticCurve/GoodReduction.lean) · 63 public theorems · 9 definitions · 1,034 lines

This module establishes residue-field and two-fiber criteria for smooth morphisms of relative dimension $n$, develops smooth proper curve families (`PaperLib.AlgebraicGeometry.SmoothProperCurveFamily`), valuation-ring curve reduction (`PaperLib.AlgebraicGeometry.IsProperValuationCurve`, `PaperLib.AlgebraicGeometry.HasGoodCurveReduction`), and intrinsic good reduction `PaperLib.AlgebraicGeometry.HasGoodReduction` over discrete valuation rings, including tower and finite-extension base change (`PaperLib.AlgebraicGeometry.Model.baseChangeOfTower`, `PaperLib.AlgebraicGeometry.HasGoodReduction.of_tower`, `PaperLib.AlgebraicGeometry.HasGoodReduction.baseChange`), genus-zero unconditional and quadratic potential good reduction, and examples on $\mathbb{P}^1_R$, $\mathbb{A}^1_R = \mathrm{Spec}(R[X])$, $F[\![X]\!]$, and $\mathrm{Spec}(K[\varepsilon])$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.SmoothOfRelativeDimension.of_fiberToSpecResidueField`, `PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_iff_flat_and_fiberToSpecResidueField`, `PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_iff_genericFiber_and_specialFiber`, `PaperLib.AlgebraicGeometry.Model.smoothOfRelativeDimension_toBase_iff`: fiberwise and two-fiber criteria.
- `PaperLib.AlgebraicGeometry.SmoothProperCurveFamily`, `PaperLib.AlgebraicGeometry.IsProperValuationCurve`, `PaperLib.AlgebraicGeometry.HasGoodCurveReduction`, `PaperLib.AlgebraicGeometry.smoothProperCurveFamily_iff_flat_and_hasGoodCurveReduction`: smooth proper curve families and good curve reduction over local integral domains.
- `PaperLib.AlgebraicGeometry.Model.baseChangeOfTower`, `PaperLib.AlgebraicGeometry.Model.baseChangeOfTowerGenericFiberIso`, `PaperLib.AlgebraicGeometry.Model.isProper_baseChangeOfTower`, `PaperLib.AlgebraicGeometry.HasGoodReduction`, `PaperLib.AlgebraicGeometry.HasGoodReduction.hasNodalReduction`, `PaperLib.AlgebraicGeometry.HasGoodReduction.of_tower`, `PaperLib.AlgebraicGeometry.HasGoodReduction.baseChange`, `PaperLib.AlgebraicGeometry.hasGoodReduction_iff_exists_specialFiber`: model base change, good reduction, special-fiber detection, and extension persistence.
- `PaperLib.AlgebraicGeometry.specPolynomialIsoAffineLine`, `PaperLib.AlgebraicGeometry.HasGoodReduction.projectiveLine`, `PaperLib.AlgebraicGeometry.HasGoodReduction.of_genus_eq_zero_of_divisor_degree_eq_one`, `PaperLib.AlgebraicGeometry.HasGoodReduction.exists_finrank_le_two_of_genus_eq_zero`, `PaperLib.AlgebraicGeometry.not_hasGoodReduction_of_not_smoothOfRelativeDimension`, `PaperLib.AlgebraicGeometry.not_hasGoodReduction_dualNumber`: genus-zero good reduction and curve examples.

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*


### DVR Ramification, Model Domination Joins, and Minimal Models of Arithmetic Curves

`PaperLib.AlgebraicGeometry.Curves.ArithmeticCurve.MinimalModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ArithmeticCurve/MinimalModels.lean) · 58 public theorems · 17 definitions · 630 lines

This module develops reusable arithmetic-curve foundations over a discrete valuation ring `R` with fraction field `K`:

1. **Choice-free DVR ramification index and valuation scaling (`PaperLib.IsDiscreteValuationRing.ramificationENat`, `PaperLib.IsDiscreteValuationRing.ramificationIdx`, `PaperLib.IsDiscreteValuationRing.addVal_algebraMap`, `PaperLib.IsDiscreteValuationRing.ramificationIdx_tower`)**: defined directly via `IsDiscreteValuationRing.idealOrderIsoENat` without `Classical.choose`, satisfying $\nu_{R'}(x) = e(R'/R) \nu_R(x)$ and tower multiplicativity, and specialized to `TauCeti.FiniteDVRExtension` via `PaperLib.AlgebraicGeometry.FiniteDVRExtension.ramificationIdx`.
2. **Normal/regular curve models, domination order, and domination joins (`PaperLib.AlgebraicGeometry.IsNormalModel`, `PaperLib.AlgebraicGeometry.IsRegularProperModel`, `PaperLib.AlgebraicGeometry.ModelDominates`, `PaperLib.AlgebraicGeometry.IsFamilyModelJoin`, `PaperLib.AlgebraicGeometry.IsModelJoin`)**: antisymmetry up to unique model isomorphism on proper models, regularity of $\mathbb{P}^1_R$, and canonical uniqueness of joins $\bigvee_i \mathcal{M}_i$.
3. **Minimal regular models, contractions of vertical curves, canonical models, and potential reduction (`PaperLib.AlgebraicGeometry.IsMinimalRegularModel`, `PaperLib.AlgebraicGeometry.IsContractionOf`, `PaperLib.AlgebraicGeometry.IsCanonicalCurveModelOf`, `PaperLib.AlgebraicGeometry.IsPrestableCurveModel`, `PaperLib.AlgebraicGeometry.HasPotentialGoodCurveReduction`, `PaperLib.AlgebraicGeometry.HasPotentialNodalCurveReduction`)**: uniqueness up to unique isomorphism, comparison between minimal regular models and regular domination joins, and implications among good, nodal, and potential reduction.

**Main declarations**

- `PaperLib.IsDiscreteValuationRing.ramificationENat`, `PaperLib.IsDiscreteValuationRing.ramificationIdx`, `PaperLib.IsDiscreteValuationRing.ramificationENat_eq_addVal_uniformizer`, `PaperLib.IsDiscreteValuationRing.ramificationIdx_pos`, `PaperLib.IsDiscreteValuationRing.addVal_algebraMap`, `PaperLib.IsDiscreteValuationRing.ramificationIdx_tower`, `PaperLib.AlgebraicGeometry.FiniteDVRExtension.ramificationIdx`.
- `PaperLib.AlgebraicGeometry.IsNormalModel`, `PaperLib.AlgebraicGeometry.IsNormalProperModel`, `PaperLib.AlgebraicGeometry.IsRegularModel`, `PaperLib.AlgebraicGeometry.IsRegularProperModel`, `PaperLib.AlgebraicGeometry.IsRegularProperModel.isNormalProperModel`, `PaperLib.AlgebraicGeometry.isRegularProperModel_projectiveLine`.
- `PaperLib.AlgebraicGeometry.ModelDominates`, `PaperLib.AlgebraicGeometry.isoOfDominatesAntisymm`, `PaperLib.AlgebraicGeometry.IsFamilyModelJoin`, `PaperLib.AlgebraicGeometry.IsModelJoin`, `PaperLib.AlgebraicGeometry.IsMinimalRegularModel`, `PaperLib.AlgebraicGeometry.IsContractionOf`, `PaperLib.AlgebraicGeometry.IsCanonicalCurveModelOf`, `PaperLib.AlgebraicGeometry.IsPrestableCurveModel`, `PaperLib.AlgebraicGeometry.HasPotentialGoodCurveReduction`, `PaperLib.AlgebraicGeometry.HasPotentialNodalCurveReduction`.

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lichtenbaum 1968](https://doi.org/10.2307/2373535), *Curves Over Discrete Valuation Rings*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*


### Integral Sections, Special-Fiber Multiplicities, and Rational-Point Obstructions

`PaperLib.AlgebraicGeometry.Curves.ArithmeticCurve.SectionMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ArithmeticCurve/SectionMultiplicity.lean) · 18 public theorems · 1 definitions · 596 lines

On a regular Noetherian integral scheme $X$ with all points of coheight at most $2$ over a local ring $(R, \mathfrak{m}_R)$ of Krull dimension at most $1$ whose maximal ideal $\mathfrak{m}_R = (\pi)$ is generated by a nonzerodivisor $\pi$, pulling back the ideal-sheaf factorization of the special fiber along any integral section $s : \mathrm{Spec}(R) \to X$ proves that $s$ specializes into a unique irreducible component $C_{\eta_0}$ of the special fiber, that $C_{\eta_0}$ has multiplicity $1$, and that $s$ meets $C_{\eta_0}$ scheme-theoretically transversely. For proper regular models over a discrete valuation ring, this yields multiplicity-one and coprime-multiplicity necessary conditions for $K$-rational points, zero self-intersection on irreducible special fibers, and concrete realizations on $\mathbb{P}^1_{F[[t]]}$.

**Main declarations**

- `PaperLib.IsLocalRing.not_maximalIdeal_le_sq`, `PaperLib.IsLocalRing.existsUnique_ne_top_of_maximalIdeal_eq_prod_pow`.
- In `PaperLib.AlgebraicGeometry.Scheme.Hom`: `comap_vanishingIdeal_closure_ne_top_iff`, `existsUnique_specialFiberComponent_of_section`, `eq_of_section_mem_closure_specialFiberComponent`, `specialFiberMultiplicity_eq_one_of_section`, `comap_vanishingIdeal_eq_top_of_section_of_ne`, `comap_vanishingIdeal_eq_comap_ker_specialFiberι_of_section`, `map_equivOfIsAffine_comap_vanishingIdeal_eq_maximalIdeal_of_section`, `exists_specialFiberMultiplicity_eq_one_of_section`, `gcd_specialFiberMultiplicity_eq_one_of_section`, `intersectionNumber_self_eq_zero_of_unique_specialFiberComponent`.
- `PaperLib.AlgebraicGeometry.Model.exists_specialFiberMultiplicity_eq_one_of_rationalPoint`, `PaperLib.AlgebraicGeometry.Model.gcd_specialFiberMultiplicity_eq_one_of_rationalPoint`, `PaperLib.AlgebraicGeometry.Model.rationalPoint_obstruction_of_two_le_specialFiberMultiplicity`.
- `PaperLib.AlgebraicGeometry.coheight_le_two_projectiveLine_powerSeries`, `PaperLib.AlgebraicGeometry.projectiveLine_powerSeries_infinitySection_specialFiber`, `PaperLib.IsLocalRing.not_exists_maximalIdeal_powerSeries_eq_prod_pow_ge_two`.

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Valuative Section Extension and Rational-Point Specialization

`PaperLib.AlgebraicGeometry.Curves.ArithmeticCurve.ValuationFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ArithmeticCurve/ValuationFiber.lean) · 80 public theorems · 14 definitions · 1,036 lines

For a scheme morphism $f : \mathcal{X} \to \mathrm{Spec}(R)$ over a commutative ring $R$, every integral section $\sigma : \mathrm{Spec}(R) \to \mathcal{X}$ restricts along any commutative $R$-algebra $K$ to $\sigma_K : \mathrm{Spec}(K) \to \mathcal{X}_K$ and, when $R$ is local with residue field $k$, to $\sigma_k : \mathrm{Spec}(k) \to \mathcal{X}_k$, compatibly with base-change morphisms, $R$-isomorphisms, scalar towers $R \to K \to L$, and Zariski specialization. Over a valuation domain $R$ with fraction field $K$, separatedness makes generic section restriction injective and properness makes it bijective onto $\mathcal{X}_K(K)$, yielding the functorial reduction map $\mathrm{red}_R : \mathcal{X}_K(K) \to \mathcal{X}_k(k)$, compatibility with discrete valuation ring models, and witnesses on $\mathbb{P}^1_R$ and $\mathbb{A}^1_R$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.genericFiberSection`, `PaperLib.AlgebraicGeometry.specialFiberSection`: fiber section restrictions and Zariski specialization `PaperLib.AlgebraicGeometry.specializes_genericFiberι_genericFiberSection_specialFiberSection`.
- `PaperLib.AlgebraicGeometry.genericFiberMapValuationFiber`, `PaperLib.AlgebraicGeometry.specialFiberMap`, `PaperLib.AlgebraicGeometry.genericFiberIsoOfIso`, `PaperLib.AlgebraicGeometry.specialFiberIsoOfIso`: fiber functoriality, tower compatibility, and separated uniqueness `PaperLib.AlgebraicGeometry.eq_of_comp_eq_of_specMap_comp_eq_of_isSeparated`.
- `PaperLib.AlgebraicGeometry.existsUnique_section_of_isProper`, `PaperLib.AlgebraicGeometry.extendGenericSection`, `PaperLib.AlgebraicGeometry.sectionEquivGenericFiberSection`, `PaperLib.AlgebraicGeometry.specializeSection`: valuative lifting, section bijection, reduction map, `TauCeti.Model` bridge (`PaperLib.AlgebraicGeometry.Model.genericFiberSectionEquiv`), and Zariski specialization.
- `PaperLib.AlgebraicGeometry.projectiveLine.zeroSection`, `PaperLib.AlgebraicGeometry.projectiveLine.genericFiberIso`, `PaperLib.AlgebraicGeometry.projectiveLine.specialFiberIso`, `PaperLib.AlgebraicGeometry.affineLineInvSection`: $\mathbb{P}^1_R$ and $\mathbb{A}^1_R$ witnesses.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Horizontal and Vertical Weil Divisors and Generic-Fiber Closure

`PaperLib.AlgebraicGeometry.Curves.ArithmeticCurve.VerticalDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ArithmeticCurve/VerticalDivisor.lean) · 78 public theorems · 17 definitions · 959 lines

For a morphism $f : X \to S$ onto an irreducible scheme $S$, codimension-one points of $X$ split into *horizontal* prime divisors (mapping to the generic point of $S$, equivalently with dense image closure) and *vertical* prime divisors. We construct the orthogonal idempotent $\mathbb{Z}$-linear decomposition of $\mathrm{Div}(X)$ into horizontal and vertical submodules, establish open-immersion Weil divisor pullback and Zariski-closure pushforward, and identify generic-fiber divisor restriction and Zariski-closure splitting over a discrete valuation ring, together with verticality of principal divisors of uniformizers and witnesses on $\mathbb{P}^1_{F[[t]]}$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Scheme.Hom.IsHorizontalPrime`, `PaperLib.AlgebraicGeometry.Scheme.Hom.IsVerticalPrime`, `PaperLib.AlgebraicGeometry.Scheme.Hom.horizontalPart`, `PaperLib.AlgebraicGeometry.Scheme.Hom.verticalPart`, `PaperLib.AlgebraicGeometry.Scheme.Hom.horizontalDivisors`, `PaperLib.AlgebraicGeometry.Scheme.Hom.verticalDivisors`, `PaperLib.AlgebraicGeometry.Scheme.Hom.isCompl_horizontalDivisors_verticalDivisors`, `PaperLib.AlgebraicGeometry.Scheme.Hom.horizontalVerticalProdEquiv`, `PaperLib.AlgebraicGeometry.Scheme.Hom.nonneg_iff_horizontalPart_and_verticalPart`.
- `PaperLib.AlgebraicGeometry.codimensionOneEquivRange`, `PaperLib.AlgebraicGeometry.openImmersionDivisorPullback`, `PaperLib.AlgebraicGeometry.openImmersionDivisorPushforward`.
- `PaperLib.AlgebraicGeometry.range_genericFiberι_vertical_divisor`, `PaperLib.AlgebraicGeometry.genericFiberCodimensionOneEquivHorizontal`, `PaperLib.AlgebraicGeometry.genericFiberDivisorRestrict`, `PaperLib.AlgebraicGeometry.genericFiberDivisorClosure`, `PaperLib.AlgebraicGeometry.horizontalDivisorsLinearEquivGeneric`, `PaperLib.AlgebraicGeometry.quotientVerticalDivisorsLinearEquivGeneric`.
- `PaperLib.AlgebraicGeometry.Scheme.Hom.isVerticalPrime_iff_eq_closedPoint`, `PaperLib.AlgebraicGeometry.Scheme.Hom.finite_setOf_isVerticalPrime`, `PaperLib.AlgebraicGeometry.Scheme.Hom.principalDivisor_appTop_mem_verticalDivisors`.
- `PaperLib.AlgebraicGeometry.specialFiberProjectiveLinePowerSeriesIso`, `PaperLib.AlgebraicGeometry.specialFiberProjectiveLinePowerSeriesIso_hom_comp`, `PaperLib.AlgebraicGeometry.existsUnique_specialFiber_codimOne_projectiveLine_powerSeries`.

**Sources**: [Soulé, Abramovich, Burnol & Kramer 1992](https://doi.org/10.1017/cbo9780511623950), *Lectures on Arakelov Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Brill–Noether Numerics, Castelnuovo's Base-Point-Free Pencil Trick, and the Petri Map

`PaperLib.AlgebraicGeometry.Curves.BrillNoether` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/BrillNoether.lean) · 69 public theorems · 18 definitions · 931 lines

This module develops Brill–Noether dimension numerics and Brill–Noether loci on schemes over a field, Castelnuovo's base-point-free pencil trick over arbitrary commutative rings, function-field Riemann–Roch multiplication and pencil intersections, and the Petri multiplication map with its rank–nullity excess identity on `TauCeti.riemannRochSpace`:

- **Brill–Noether numerics and loci**: the Brill–Noether number `AlgebraicGeometry.brillNoetherNumber`, projective general linear dimension `AlgebraicGeometry.pglDim`, expected map space dimension `AlgebraicGeometry.expectedMapDim`, Plücker inflection weight `AlgebraicGeometry.pluckerInflectionWeight`, canonical Weierstrass weight `(g - 1) * g * (g + 1)`, Serre duality symmetry of `AlgebraicGeometry.brillNoetherNumber`, and the Brill–Noether predicates `TauCeti.AlgebraicGeometry.InvertibleSheaf.InBrillNoetherLocus` and `TauCeti.AlgebraicGeometry.InvertibleSheaf.InStrictBrillNoetherLocus` on `TauCeti.AlgebraicGeometry.InvertibleSheaf` with witnesses on `projectiveLine ℚ`.
- **Castelnuovo's base-point-free pencil trick**: coordinate projections `AlgebraicGeometry.pencilTensorCoord` and the pair isomorphism `AlgebraicGeometry.pencilTensorPairEquiv` along any `2`-element basis `b : Module.Basis (Fin 2) R V`, the base-point-free Koszul exactness relation `AlgebraicGeometry.IsBasePointFreePencilRelation`, the anti-diagonal Koszul map `AlgebraicGeometry.pencilTrickLinearMap`, and the induced `R`-linear equivalence `AlgebraicGeometry.pencilTrickEquiv : U ≃ₗ[R] LinearMap.ker μ`.
- **Function-field Riemann–Roch multiplication and Petri excess**: the bilinear section multiplication map `TauCeti.Divisor.riemannRochMulLinearMap`, the pencil intersection identity `TauCeti.riemannRochSpace_inf_sub_principal`, the Petri multiplication map `TauCeti.Divisor.petriMap`, the Petri rank–nullity excess formula `TauCeti.Divisor.finrank_ker_petriMap_add_brillNoetherNumber`, the Gieseker–Petri injectivity specializations `TauCeti.Divisor.brillNoetherNumber_eq_of_injective_petriMap` and `TauCeti.Divisor.brillNoetherNumber_nonneg_of_injective_petriMap`, and polynomial pencil witnesses separating the base-point-free `(1, X)` pencil from the base-pointed `(X, X^2)` pencil over any nontrivial commutative ring.

**Main declarations**

- `AlgebraicGeometry.brillNoetherNumber`, `AlgebraicGeometry.pglDim`, `AlgebraicGeometry.expectedMapDim`, `AlgebraicGeometry.pluckerInflectionWeight`: integer Brill–Noether and Plücker dimension polynomials.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.InBrillNoetherLocus`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.InStrictBrillNoetherLocus`: membership predicates for the Brill–Noether loci $W^r_d(X)$ and $W^{r,\circ}_d(X)$ of invertible sheaves on a scheme over $\mathrm{Spec}(k)$.
- `AlgebraicGeometry.pencilTensorCoord`, `AlgebraicGeometry.pencilTensorPairEquiv`, `AlgebraicGeometry.IsBasePointFreePencilRelation`, `AlgebraicGeometry.pencilTrickLinearMap`, `AlgebraicGeometry.pencilTrickEquiv`: module-theoretic base-point-free pencil trick over any commutative ring.
- `TauCeti.Divisor.riemannRochMulLinearMap`, `TauCeti.riemannRochSpace_inf_sub_principal`: bilinear multiplication $L(A) \otimes_k L(B) \to L(A + B)$ and pencil intersection $L(A) \cap L(A - \mathrm{div}(z)) = L(A - (z)_0)$.
- `TauCeti.Divisor.petriMap`, `TauCeti.Divisor.finrank_ker_petriMap_add_brillNoetherNumber`: the Petri multiplication map $L(D) \otimes_k L(K - D) \to L(K)$ and its rank–nullity excess identity.
- `AlgebraicGeometry.polyLinearPencilMulBilin`, `AlgebraicGeometry.polyLinearPencilMulMap`, `AlgebraicGeometry.polyBasePointedPencilMulBilin`, `AlgebraicGeometry.polyBasePointedPencilMulMap`: polynomial pencil multiplication maps witnessing satisfaction and failure of `AlgebraicGeometry.IsBasePointFreePencilRelation` over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, close match* — Proves Brill–Noether dimension identities, injectivity/kernel properties of Castelnuovo's base-point-free pencil trick, and projective-line Brill–Noether locus evaluations. (5 declarations; Arbarello, Cornalba, Griffiths & Harris 1985; Griffiths & Harris 1980; Lazarsfeld 1986)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Griffiths & Harris 1980](https://doi.org/10.1215/s0012-7094-80-04717-1), *On the variety of special linear systems on a general algebraic curve*; [Lazarsfeld 1986](https://doi.org/10.4310/jdg/1214440116), *Brill-Noether-Petri without degenerations*


### Speciality, Clifford's Theorem, Serre Duality Symmetry, and High-Degree Positivity on Curves

`PaperLib.AlgebraicGeometry.Curves.Clifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Clifford.lean) · 90 public theorems · 15 definitions · 1,075 lines

Flags: 3 formalization caveats

This module develops cohomological speciality predicates, the Clifford index, the Noether–Stichtenoth dimension subadditivity inequality, Clifford's theorem, Serre duality symmetry, canonical and trivial recognition by degree, high-degree nonspeciality, and curve witnesses:

- **Cohomological dimensions, speciality predicates, and Clifford indices**: `InvertibleSheaf.h0`, `InvertibleSheaf.h1`, `InvertibleSheaf.IsEffective`, `InvertibleSheaf.IsSpecial`, `InvertibleSheaf.IsNonspecial`, `InvertibleSheaf.IsCliffordSpecial`, `InvertibleSheaf.IsCliffordContributing`, `InvertibleSheaf.cliffordIndex`, and `SchemeWeilDivisor.cliffordIndex`.
- **Dimension subadditivity, Clifford's inequality, and Serre duality invariance**: `SchemeWeilDivisor.finrank_cohomology_zero_add_le_one_add`, `InvertibleSheaf.h0_add_h0_le_one_add_h0_tensorProduct`, `InvertibleSheaf.two_mul_h0_le_eulerDegree_add_two`, `InvertibleSheaf.cliffordIndex_nonneg`, and `InvertibleSheaf.cliffordIndex_tensorProduct_dual`.
- **Degree positivity, canonical recognition, and high-degree nonspeciality**: `InvertibleSheaf.IsEffective.eulerDegree_eq_zero_iff`, `InvertibleSheaf.IsSpecial.eulerDegree_eq_two_mul_genus_sub_two_iff`, `InvertibleSheaf.isNonspecial_of_two_mul_genus_sub_two_lt_eulerDegree`, and `InvertibleSheaf.h0_eq_eulerDegree_add_one_sub_genus`.
- **Projective-line, Klein-quartic, and hyperelliptic speciality witnesses**: nontrivial witnesses over `ℚ` on `projectiveLine ℚ`, the Klein quartic, and the genus-`3` hyperelliptic curve $y^2 = x^7 - 1$ over $\mathbb{Q}(x)$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.h0`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.h1`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.cliffordIndex`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.cliffordIndex`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsEffective`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsSpecial`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsNonspecial`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsCliffordSpecial`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsCliffordContributing`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finrank_cohomology_zero_add_le_one_add`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.h0_add_h0_le_one_add_h0_tensorProduct`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.two_mul_h0_le_eulerDegree_add_two`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.cliffordIndex_nonneg`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.cliffordIndex_tensorProduct_dual`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsEffective.eulerDegree_eq_zero_iff`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsSpecial.eulerDegree_eq_two_mul_genus_sub_two_iff`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.h0_eq_eulerDegree_add_one_sub_genus`, `TauCeti.AlgebraicGeometry.HyperellipticSeptic`, `TauCeti.AlgebraicGeometry.hyperellipticSepticCurve`, `TauCeti.AlgebraicGeometry.hyperellipticSepticPencilSheaf`, `TauCeti.AlgebraicGeometry.isCliffordContributing_hyperellipticSepticPencilSheaf_rat`.

**Literature-linked results**

- *theorem, exact match* — Proves Riemann–Roch Euler-characteristic identities, degree nonnegativity of effective line bundles, Clifford index bounds, and hyperelliptic pencil Clifford-contribution. (4 declarations; Arbarello, Cornalba, Griffiths & Harris 1985; Hartshorne 1977; Stichtenoth 2009; Martens 1967)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Eisenbud, Lange, Martens & Schreyer 1989](https://openalex.org/W2599519892), *The Clifford dimension of a projective curve*; [Martens 1967](https://doi.org/10.1515/crll.1967.227.111), *On the varieties of special divisors on a curve*


### Chip-Firing, Baker–Norine Rank, and Reduced Divisors on Dual Graphs

`PaperLib.AlgebraicGeometry.Curves.DualGraphDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/DualGraphDivisor.lean) · 96 public theorems · 13 definitions · 970 lines

This module develops combinatorial divisor theory, discrete Laplacian chip-firing, the Baker–Norine divisor rank, $v_0$-reduced divisors, and acyclic orientation divisors directly on `TauCeti.DualGraph`.

**Main declarations**

- `TauCeti.DualGraph.halfEdgeLink`, `TauCeti.DualGraph.cutValence`: half-edge link multiplicity and cut valence, with symmetry and complementation identities.
- `TauCeti.DualGraph.divDeg`, `TauCeti.DualGraph.subcurveDeg`, `TauCeti.DualGraph.canonicalDivisor`: total degree, subcurve degree, and unmarked canonical divisor $K_G(v) = 2 g(v) - 2 + \mathrm{val}_G(v)$ of degree $2 p_a(G) - 2$.
- `TauCeti.DualGraph.prinDiv`, `TauCeti.DualGraph.LinearlyEquiv`, `TauCeti.DualGraph.HasEffectiveLinearlyEquiv`: chip-firing homomorphism, linear equivalence, and effective linear-system nonemptiness.
- `TauCeti.DualGraph.bakerNorineRankSet`, `TauCeti.DualGraph.bakerNorineRank`: admissible rank set and Baker–Norine rank $r_G(D) \in \mathbb{Z}$, with bounds and linear-equivalence invariance.
- `TauCeti.DualGraph.fireSubset`, `TauCeti.DualGraph.IsReducedDiv`, `TauCeti.DualGraph.eq_of_isReducedDiv_of_linearlyEquiv`, `TauCeti.DualGraph.IsReducedDiv.bakerNorineRank_nonneg_iff`: subset firing, $v_0$-reduced divisors, uniqueness per linear equivalence class, and effective-rank test at `v₀`.
- `TauCeti.DualGraph.orientationDiv`, `TauCeti.DualGraph.divDeg_orientationDiv`, `TauCeti.DualGraph.canonicalDivisor_sub_orientationDiv`, `TauCeti.DualGraph.bakerNorineRank_orientationDiv`: acyclic orientation divisors, degree $p_a(G) - 1$, canonical reversal duality, and unwinnability ($r_G(\nu_\sigma) = -1$).
- `TauCeti.DualGraph.canonicalDivisor_cycle_three`, `TauCeti.DualGraph.bakerNorineRank_orientationDiv_cycle_three`, `TauCeti.DualGraph.isReducedDiv_zero_cycle_three`, `TauCeti.DualGraph.bakerNorineRank_single_zero_cycle_three`: chip-firing witnesses on `cycle 3`.

**Literature-linked results**

- *theorem, exact match* — Establishes degree invariance of chip-firing linear equivalence and evaluates reduced divisors and Baker–Norine ranks on cycle graphs. (5 declarations; Baker & Norine 2007; Biggs 1999; Björner, Lovász & Shor 1991)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*; [Amini 2013](https://doi.org/10.1090/s0002-9947-2013-05789-3), *Reduced divisors and embeddings of tropical curves*


### Uniform Edge Subdivision and Rational Metric Divisors on Dual Graphs

`PaperLib.AlgebraicGeometry.Curves.DualGraphSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/DualGraphSubdivision.lean) · 60 public theorems · 14 definitions · 1,140 lines

This module develops uniform $d$-fold edge subdivision `G.subdivide d` (`d : ℕ+`) of a dual graph `G : TauCeti.DualGraph ι` together with its combinatorial invariants, divisor extension, piecewise linear potential interpolation, subdivision composition, and the rational metric divisor group $\mathrm{Div}(\Gamma_{\mathbb{Q}})$ with its principal submodule $\mathrm{Prin}(\Gamma_{\mathbb{Q}})$.

**Main declarations**

- `TauCeti.DualGraph.subdivide`, `TauCeti.DualGraph.valence_subdivide_inl`, `TauCeti.DualGraph.valence_subdivide_inr`, `TauCeti.DualGraph.firstBetti_subdivide`, `TauCeti.DualGraph.arithmeticGenus_subdivide`, `TauCeti.DualGraph.halfEdgeLink_subdivide_self_eq_zero`, `TauCeti.DualGraph.subdivideOneIso`: uniform $d$-fold edge subdivision, invariant preservation, self-loop elimination for $d \ge 2$, and the $d = 1$ isomorphism.
- `TauCeti.DualGraph.subdivideExtend`, `TauCeti.DualGraph.subdivideExtend_canonicalDivisor`, `TauCeti.DualGraph.subdivideInterp`, `TauCeti.DualGraph.prinDiv_subdivideInterp`, `TauCeti.DualGraph.subdivideExtend_mem_prinSubmodule`, `TauCeti.DualGraph.LinearlyEquiv.subdivideExtend`: divisor extension by zero, canonical divisor compatibility, piecewise linear potential interpolation, and principal divisor preservation.
- `TauCeti.DualGraph.Iso.prinDiv_comp_symm`, `TauCeti.DualGraph.Iso.comp_symm_mem_prinSubmodule`, `TauCeti.DualGraph.subdivideCompIso`: transport of chip-firing along graph isomorphisms and the canonical composition isomorphism `((G.subdivide m).subdivide n).Iso (G.subdivide (m * n))`.
- `TauCeti.DualGraph.MetricPoint`, `TauCeti.DualGraph.MetricDivisor`, `TauCeti.DualGraph.metricDivDeg`, `TauCeti.DualGraph.metricPointEmbed`, `TauCeti.DualGraph.metricDivisorOfSubdivide`, `TauCeti.DualGraph.exists_subdivide_of_metricDivisor`, `TauCeti.DualGraph.metricDivisorOfSubdivide_mul_comp`, `TauCeti.DualGraph.metricPrinSubmodule`, `TauCeti.DualGraph.mem_metricPrinSubmodule_iff`: rational metric graph $\Gamma_{\mathbb{Q}}$, finitely supported metric divisors, subdivision realization, refinement compatibility, and the rational metric principal submodule.
- `TauCeti.DualGraph.twoVertexLoopGraph`: nontrivial two-vertex self-loop witness and `cycle 3` subdivision and metric principal-divisor witnesses.

**Literature-linked results**

- *theorem, close match* — Proves vertex/edge/genus invariants of uniform subdivisions, preservation of chip-firing linear equivalence under subdivision extension, and rational metric principal-divisor separation. (4 declarations; Baker & Norine 2007; Baker & Faber 2010; Cools, Draisma, Payne & Robeva 2012)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*; [Baker & Faber 2010](https://doi.org/10.1007/s10801-010-0247-3), *Metric properties of the tropical Abel–Jacobi map*; [Amini & Caporaso 2013](https://doi.org/10.1016/j.aim.2013.03.003), *Riemann–Roch theory for weighted graphs and tropical curves*; [Cools, Draisma, Payne & Robeva 2012](https://doi.org/10.1016/j.aim.2012.02.019), *A tropical proof of the Brill–Noether Theorem*


### Finite Morphisms of Regular Proper Curves, Divisor Pullback, and Riemann–Hurwitz

`PaperLib.AlgebraicGeometry.Curves.FiniteMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/FiniteMorphism.lean) · 101 public theorems · 16 definitions · 1,174 lines

This module develops finite dominant `k`-morphisms of regular proper curves over a field `k` (`RegularProperCurveCat k`), divisor and divisor-class pullback, the geometric Riemann–Hurwitz formula, and the Hurwitz `84(g - 1)` automorphism bound under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Curves.equivPlace`: bijection between codimension-one points of `X` and normalized places of `k(X) / k`.
- `PaperLib.AlgebraicGeometry.Curves.equivFunctionFieldDivisor`: additive isomorphism identifying scheme-theoretic Weil divisors on `X` with function-field divisors of `k(X) / k`.
- `PaperLib.AlgebraicGeometry.Curves.classGroupEquivFunctionField`: additive isomorphism identifying `Cl(X)` with `Cl(k(X))`.
- `PaperLib.AlgebraicGeometry.Curves.Hom.functionFieldAlgebra`: `k(Y)`-algebra structure on `k(X)` induced by pullback along `f : X ⟶ Y`.
- `PaperLib.AlgebraicGeometry.Curves.Hom.degree`: function-field extension degree `[k(X) : f^* k(Y)]`.
- `PaperLib.AlgebraicGeometry.Curves.Hom.divisorPullback` and `PaperLib.AlgebraicGeometry.Curves.Hom.divisorClassPullback`: conorm pullback on Weil divisors and divisor class groups.
- `PaperLib.AlgebraicGeometry.Curves.Hom.IsSeparable`: separability of `k(X) / f^* k(Y)`.
- `PaperLib.AlgebraicGeometry.Curves.Hom.ramificationDivisor` and `PaperLib.AlgebraicGeometry.Curves.Hom.tameRamificationDivisor`: wild and tame ramification divisors on `X`.
- `PaperLib.AlgebraicGeometry.Curves.autMulEquivFunctionField`: multiplicative isomorphism `Aut X ≃* (k(X) ≃ₐ[k] k(X))` given by `e ↦ (e⁻¹)^*`.
- `PaperLib.AlgebraicGeometry.Curves.projectiveLineCurve`, `PaperLib.AlgebraicGeometry.Curves.projectiveLineFrobeniusEndo`, `PaperLib.AlgebraicGeometry.Curves.kleinQuarticCurve`, and `PaperLib.AlgebraicGeometry.Curves.kleinQuarticCurveRat`: projective line, Frobenius inseparability witness over `𝔽₂`, and Klein quartic witnesses.

**Main results**

- `PaperLib.AlgebraicGeometry.Curves.isFunctionField`, `PaperLib.AlgebraicGeometry.Curves.valuativeCriterion_existence`, `PaperLib.AlgebraicGeometry.Curves.coheight_le_one`, and `PaperLib.AlgebraicGeometry.Curves.genus_toScheme_eq_genus_functionField`: bridges between `RegularProperCurveCat k` and one-variable algebraic function fields.
- `PaperLib.AlgebraicGeometry.Curves.Hom.degree_id`, `PaperLib.AlgebraicGeometry.Curves.Hom.degree_pos`, `PaperLib.AlgebraicGeometry.Curves.Hom.degree_comp`, `PaperLib.AlgebraicGeometry.Curves.Hom.isIso_iff_degree_eq_one`, and `PaperLib.AlgebraicGeometry.Curves.Hom.finrank_hom`: degree multiplicativity, isomorphism criterion, and flat fiber rank.
- `PaperLib.AlgebraicGeometry.Curves.Hom.isProper_hom`, `PaperLib.AlgebraicGeometry.Curves.Hom.surjective_hom`, `PaperLib.AlgebraicGeometry.Curves.Hom.isFinite_hom`, and `PaperLib.AlgebraicGeometry.Curves.Hom.flat_hom`: scoped instances proving every dominant `k`-morphism of regular proper curves is proper, surjective, finite, and flat.
- `PaperLib.AlgebraicGeometry.Curves.Hom.relativeDegree_divisorPullback`: degree scaling `deg_k(f^* D) = deg(f) * deg_k(D)`.
- `PaperLib.AlgebraicGeometry.Curves.Hom.riemann_hurwitz`, `PaperLib.AlgebraicGeometry.Curves.Hom.two_mul_genus_sub_two_eq_tameRamificationDivisor_iff`, `PaperLib.AlgebraicGeometry.Curves.Hom.genus_le_genus`, `PaperLib.AlgebraicGeometry.Curves.Hom.genus_eq_zero_and_degree_eq_one_and_isIso_of_unramified`, and `PaperLib.AlgebraicGeometry.Curves.Hom.ramificationDivisor_eq_zero_of_genus_eq_one`: geometric Riemann–Hurwitz formula, tame lower bound and equality criterion, and Lüroth–Severi genus monotonicity.
- `PaperLib.AlgebraicGeometry.Curves.natCard_subgroup_aut_le_eighty_four_mul_genus_sub_one`, `PaperLib.AlgebraicGeometry.Curves.natCard_aut_le_eighty_four_mul_genus_sub_one`, and `PaperLib.AlgebraicGeometry.Curves.natCard_subgroup_aut_kleinQuarticCurveRat_le`: Hurwitz `84(g - 1)` automorphism bounds and Klein quartic bound.

**Literature-linked results**

- *theorem, exact match* — Proves function-field and valuative-criterion bridges, multiplicativity of divisor degree under pullback, genus 3 of the Klein quartic, and the Hurwitz 84(g - 1) automorphism bound. (5 declarations; Hartshorne 1977; Stichtenoth 2009)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*


### Sharp Hurwitz Wild Bound, Extremality of $(2, 3, 7)$, and Concrete Witnesses

`PaperLib.AlgebraicGeometry.Curves.HurwitzBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/HurwitzBound.lean) · 16 public theorems · 0 definitions · 257 lines

Wild-branch theory for `PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy`, formalized under `namespace PaperLib.AlgebraicGeometry`: Hurwitz's sharp upper bound `orbifoldEulerChar p ≤ -(1 / 42 : ℚ)` for every positive wild weight sequence, characterization of normalized equality by rearrangements of $(2, 3, 7)$, and concrete Hurwitz and trichotomy-predicate witnesses on `Fin 3 → ℕ`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.AlgebraicGeometry.orbifoldEulerChar_le_neg_one_div_42_of_isWildWeight`: sharp upper bound `orbifoldEulerChar p ≤ -(1 / 42 : ℚ)` for every positive wild weight sequence `p`.
- `PaperLib.AlgebraicGeometry.orbifoldEulerChar_fin_three_eq_neg_one_div_42_iff`, `PaperLib.AlgebraicGeometry.orbifoldEulerChar_eq_neg_one_div_42_iff_of_isNormalizedWeight`: characterizations of normalized equality `orbifoldEulerChar p = -1 / 42` by `t = 3` and `p ∘ Tuple.sort p = ![2, 3, 7]`.
- `PaperLib.AlgebraicGeometry.isNormalizedWeight_two_three_seven`, `PaperLib.AlgebraicGeometry.orbifoldEulerChar_two_three_seven`, `PaperLib.AlgebraicGeometry.isWildWeight_two_three_seven`, `PaperLib.AlgebraicGeometry.lcmWeight_two_three_seven`, `PaperLib.AlgebraicGeometry.isAddTorsionFree_stringGroup_two_three_seven`, `PaperLib.AlgebraicGeometry.bijective_degree_two_three_seven`, `PaperLib.AlgebraicGeometry.degree_dualizing_two_three_seven`, `PaperLib.AlgebraicGeometry.not_isOfFinAddOrder_dualizing_two_three_seven`, `PaperLib.AlgebraicGeometry.not_isFiniteType_starCartanMatrix_two_three_seven`: invariants of the extremal Hurwitz triple `![2, 3, 7]`.
- `PaperLib.AlgebraicGeometry.exists_isNormalizedWeight_and_not_fin_three`, `PaperLib.AlgebraicGeometry.exists_isDomesticWeight_and_not_fin_three`, `PaperLib.AlgebraicGeometry.exists_isTubularWeight_and_not_fin_three`, `PaperLib.AlgebraicGeometry.exists_isWildWeight_and_not_fin_three`: non-vacuity witnesses for the normalization and trichotomy predicates on `Fin 3 → ℕ`.

**Sources**: Katok 1992, *Fuchsian Groups*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*


### Hyperelliptic Curves in Rosenhain Form: Equations, Smoothness, and Regularity

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/Basic.lean) · 30 public theorems · 3 definitions · 709 lines

This module develops the polynomial and scheme-theoretic foundations for affine hyperelliptic curves $y^2 = f(x)$ and their Rosenhain normal forms $f(x) = x(x - 1)\prod_i (x - a_i)$ over commutative rings and fields of characteristic $\neq 2$:

1. **Rosenhain polynomials (`PaperLib.Polynomial.rosenhainPoly`)**: definition, monicity, degree `Fintype.card ι + 2`, evaluation, roots, and the exact separability characterization `PaperLib.Polynomial.separable_rosenhainPoly_iff` over a field `K`: `(∀ i, a i ≠ 0 ∧ a i ≠ 1) ∧ Function.Injective a`.
2. **Affine hyperelliptic equations and schemes (`PaperLib.AlgebraicGeometry.hyperellipticAffinePoly`, `PaperLib.AlgebraicGeometry.hyperellipticAffineScheme`)**: the bivariate polynomial $Y^2 - f(X) \in R[X, Y]$, its partial derivatives and evaluations, and the closed subscheme $\mathrm{Spec}(K[X, Y] / (Y^2 - f(X))) \to \mathrm{Spec}\,K$.
3. **Smoothness, regularity, and Jacobian point criteria**:
- When `2 ≠ 0` in `K` and `f` is separable, the Jacobian ideal of $Y^2 - f(X)$ equals `⊤` via an explicit Bezout identity, so `hyperellipticAffineScheme f` is smooth of relative dimension `1` over `Spec K`, globally regular (`TauCeti.AlgebraicGeometry.IsRegular`), and every point over any field extension `L / K` is `MvPolynomial.IsAffineSmoothPoint`.
- Conversely, smoothness over `Spec K` or smoothness of all `(AlgebraicClosure K)`-points implies `f.Separable` unconditionally; over a perfect field (or unconditionally for `rosenhainPoly a`, which already splits over `K`), `IsRegular (hyperellipticAffineScheme f)` is equivalent to separability.

**Main definitions**

- `PaperLib.Polynomial.rosenhainPoly`: the monic Rosenhain branch polynomial $X(X - 1)\prod_i (X - a_i) \in R[X]$.
- `PaperLib.AlgebraicGeometry.hyperellipticAffinePoly`: the affine equation $Y^2 - f(X) \in R[X, Y]$.
- `PaperLib.AlgebraicGeometry.hyperellipticAffineScheme`: the closed subscheme $\mathrm{Spec}(K[X, Y] / (Y^2 - f(X)))$ over $\mathrm{Spec}\,K$.

**Main results**

- `PaperLib.Polynomial.monic_rosenhainPoly`, `PaperLib.Polynomial.natDegree_rosenhainPoly`, `PaperLib.Polynomial.eval_rosenhainPoly`, `PaperLib.Polynomial.isRoot_rosenhainPoly_iff`, `PaperLib.Polynomial.separable_rosenhainPoly_iff`: degree, evaluation, roots, and exact separability characterization for Rosenhain polynomials.
- `PaperLib.AlgebraicGeometry.span_insert_range_pderiv_hyperellipticAffinePoly_eq_top`, `PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_hyperellipticAffineScheme`, `PaperLib.AlgebraicGeometry.isRegular_hyperellipticAffineScheme`, `PaperLib.AlgebraicGeometry.isAffineSmoothPoint_hyperellipticAffinePoly`: Jacobian unit-ideal, smoothness, regularity, and point-smoothness criteria for separable `f`.
- `PaperLib.AlgebraicGeometry.separable_of_forall_isAffineSmoothPoint`, `PaperLib.AlgebraicGeometry.forall_isAffineSmoothPoint_iff_separable`, `PaperLib.AlgebraicGeometry.separable_of_smooth_hyperellipticAffineScheme`, `PaperLib.AlgebraicGeometry.smooth_hyperellipticAffineScheme_iff_separable`, `PaperLib.AlgebraicGeometry.isRegular_hyperellipticAffineScheme_iff_separable`, `PaperLib.AlgebraicGeometry.isRegular_hyperellipticAffineScheme_rosenhainPoly_iff`: converse and exact equivalences for smoothness and regularity.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.Basic` covering affine and projective hyperelliptic curves over fields, squarefree Weierstrass polynomials, and hyperelliptic involutions and genus formulas. (30 declarations; Liu 2002; Cantor 1987; Lockhart 1994)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Cassels & Flynn 1996](https://doi.org/10.1017/cbo9780511526084), *Prolegomena to a Middlebrow Arithmetic of Curves of Genus 2*; [Cantor 1987](https://doi.org/10.1090/s0025-5718-1987-0866101-0), *Computing in the Jacobian of a Hyperelliptic Curve*; [Lockhart 1994](https://doi.org/10.1090/s0002-9947-1994-1195511-x), *On the Discriminant of a Hyperelliptic Curve*


### Cartier--Manin Matrices of Hyperelliptic Curves in Rosenhain Form

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.CartierManin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/CartierManin.lean) · 35 public theorems · 5 definitions · 1,031 lines

This module defines the universal and specialized Cartier--Manin matrices of hyperelliptic curves $y^2 = f(x)$ in characteristic $p > 2$, proves affine transformation invariance of Cartier--Manin vanishing and branch-point coincidence normalization, relates the genus-1 Cartier--Manin entry to the Deuring--Igusa Hasse polynomial $H_p(t)$, and proves the unit-entry obstruction for $g > (p - 1)/2$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.universalRosenhainPoly`: universal genus-$g$ Rosenhain polynomial over `MvPolynomial (Fin (2 * g - 1)) R`.
- `PaperLib.AlgebraicGeometry.cartierManinEntry`, `PaperLib.AlgebraicGeometry.cartierManinMatrix`, `PaperLib.AlgebraicGeometry.cartierManinMatrixOf`: universal and concrete $g \times g$ Cartier--Manin matrices $((f^{(p-1)/2})_{(i+1)p - (j+1)})_{0 \le i,j < g}$.
- `PaperLib.AlgebraicGeometry.hassePoly`: genus-1 Deuring--Igusa Hasse polynomial $H_p(t) = \sum_{i=0}^{(p-1)/2} \binom{(p-1)/2}{i}^2 t^i$.

**Main results**

- `PaperLib.AlgebraicGeometry.monic_universalRosenhainPoly`, `PaperLib.AlgebraicGeometry.natDegree_universalRosenhainPoly`, `PaperLib.AlgebraicGeometry.map_eval_universalRosenhainPoly`, `PaperLib.AlgebraicGeometry.mapMatrix_eval_cartierManinMatrix`: monicity, degree, and specialization of the universal Rosenhain polynomial and Cartier--Manin matrix.
- `PaperLib.AlgebraicGeometry.cartierManinMatrixOf_comp_linear_apply`, `PaperLib.AlgebraicGeometry.cartierManinMatrixOf_comp_linear_eq_zero`, `PaperLib.AlgebraicGeometry.exists_rosenhain_zero_last_cartierManinMatrixOf_eq_zero`: Lucas-theorem affine invariance of Cartier--Manin vanishing for $g \le (p - 1)/2$ and Rosenhain branch-point normalization forcing $\lambda_{2g-1} = 0$ when branch points collide.
- `PaperLib.AlgebraicGeometry.cartierManinEntry_one_sub_one`, `PaperLib.AlgebraicGeometry.eval_zero_hassePoly`, `PaperLib.AlgebraicGeometry.eval_one_hassePoly`, `PaperLib.AlgebraicGeometry.eval_one_hassePoly_ne_zero`, `PaperLib.AlgebraicGeometry.separable_rosenhainPoly_of_cartierManinMatrixOf_eq_zero_genus_one`: identification of the genus-1 Cartier--Manin entry with the Hasse polynomial and separability from Cartier--Manin vanishing in genus 1.
- `PaperLib.AlgebraicGeometry.exists_cartierManinMatrixOf_eq_one`, `PaperLib.AlgebraicGeometry.exists_cartierManinMatrix_eq_one`, `PaperLib.AlgebraicGeometry.cartierManinMatrix_ne_zero_of_lt`: unit-entry theorem when $g > (p - 1)/2$.
- `PaperLib.AlgebraicGeometry.nonregular_superspecial_check_p3_genus1_zero`, `PaperLib.AlgebraicGeometry.cartierManinMatrix_zmod3_genus2_ne_zero`: non-degeneracy and sharpness checks.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.CartierManin` covering universal Rosenhain polynomials, Cartier-Manin matrices of hyperelliptic curves in positive characteristic, and Hasse-Witt matrix specializations. (35 declarations; Yui 1978; Manin 1963)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Yui 1978](https://doi.org/10.1016/0021-8693(78)90247-8), *On the Jacobian varieties of hyperelliptic curves over fields of characteristic p > 2*; [Manin 1963](https://doi.org/10.1070/rm1963v018n06abeh001142), *The Theory of Commutative Formal Groups over Fields of Finite Characteristic*


### Cartier–Manin Matrices and Hasse–Witt Ordinarity of Hyperelliptic Curves

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.HasseWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/HasseWitt.lean) · 18 public theorems · 6 definitions · 944 lines

Let $k$ be a field of odd prime characteristic $p$ and let $F / k$ be a hyperelliptic function field of genus $g$ given by an odd-degree Weierstrass model $y^2 = f(x)$, where $f \in k[X]$ is squarefree of degree $2g + 1$. This module develops the explicit Cartier–Manin / Hasse–Witt matrix of $F / k$ in the canonical basis of regular differentials and derives the determinant criterion for ordinarity after base change to an algebraic closure:

1. **General Cartier–Manin matrix**: `PaperLib.Polynomial.generalCartierManinMatrix p m g f` defines the $g \times g$ matrix $((f^m)_{(i+1)p - (j+1)})_{0 \le i, j < g}$ over any commutative semiring $R$, agreeing with `Polynomial.cartierManinMatrix` when $R = \mathbb{Z}/p\mathbb{Z}$ and commuting with coefficient-wise ring homomorphisms (`PaperLib.Polynomial.generalCartierManinMatrix_map`).
2. **Canonical basis of regular differentials**: for $y^2 = f(x)$ with $\deg f = 2g + 1$ over a field $k$ with $2 \ne 0$, `PaperLib.AlgebraicGeometry.HyperellipticCurve.hyperellipticRegularDifferentialBasis` constructs the $k$-basis $(x^i \, dx / y)_{0 \le i < g}$ of the regular Weil differentials $\Omega_F(0) = H^0(C, \Omega^1)$ from `TauCeti.weilDifferentialFiltration_zero_eq_span_of_sq_eq` and `TauCeti.linearIndependent_repartitionDualMul_pow`.
3. **Cartier–Manin matrix and Cartier rank criterion**: over a perfect field $k$ of odd prime characteristic $p$ with $g \le p$, writing $x^j / y = y^{-p} x^j f(x)^{(p-1)/2}$ and applying `PaperLib.FunctionField.weilCartier_weilDifferentialSpaceMul_pow` together with `PaperLib.FunctionField.weilCartier_pow_nat_weilDifferentialOfSeparating` shows that the matrix of the regular Cartier operator in `hyperellipticRegularDifferentialBasis` equals `(PaperLib.Polynomial.generalCartierManinMatrix p ((p - 1) / 2) g f).map` composed with `(frobeniusEquiv k p).symm`, so $\mathrm{rk}(C) = g$ if and only if $\det(\mathrm{generalCartierManinMatrix}(p, (p - 1)/2, g, f)) \ne 0$.
4. **Geometric ordinarity**: constructing the function field `HyperellipticFunctionField f = AdjoinRoot (HyperellipticModelPoly f)` over any field $K$ of odd prime characteristic $p$ with $g \le p$, base change to $\overline{K} = \mathrm{AlgebraicClosure}(K)$ characterizes `PaperLib.AlgebraicGeometry.HyperellipticCurve.IsOrdinaryHyperellipticModel p g f` by the nonvanishing of the Cartier–Manin determinant over $K$.

**Main definitions**

- `PaperLib.Polynomial.generalCartierManinMatrix`: general $g \times g$ Cartier–Manin matrix over a commutative semiring $R$.
- `PaperLib.AlgebraicGeometry.HyperellipticCurve.hyperellipticRegularDifferentialBasis`: canonical $k$-basis $(x^i \, dx / y)_{0 \le i < g}$ of $\Omega_F(0)$.
- `PaperLib.AlgebraicGeometry.HyperellipticCurve.HyperellipticModelPoly`, `PaperLib.AlgebraicGeometry.HyperellipticCurve.HyperellipticFunctionField`, `PaperLib.AlgebraicGeometry.HyperellipticCurve.hyperellipticGenY`, `PaperLib.AlgebraicGeometry.HyperellipticCurve.IsOrdinaryHyperellipticModel`: canonical root-field construction and geometric ordinarity predicate.

**Main results**

- `PaperLib.Polynomial.generalCartierManinMatrix_zmod_eq`, `PaperLib.Polynomial.generalCartierManinMatrix_map`: comparison over `ZMod p` and functoriality under ring homomorphisms.
- Inside `PaperLib.AlgebraicGeometry.HyperellipticCurve`: `cartierMatrix_hyperellipticRegularDifferentialBasis` and `cartierRank_eq_genus_iff_det_generalCartierManinMatrix_ne_zero` establish the Cartier–Manin matrix formula and rank-$g$ determinant equivalence.
- `PaperLib.AlgebraicGeometry.HyperellipticCurve.irreducible_hyperellipticModelPoly_of_odd`, `PaperLib.AlgebraicGeometry.HyperellipticCurve.irreducible_hyperellipticModelPoly`: irreducibility of odd-degree hyperelliptic model polynomials over `RatFunc K`.
- Inside `PaperLib.AlgebraicGeometry.HyperellipticCurve`: `isOrdinaryHyperellipticModel_iff`, `isOrdinaryHyperellipticModel_iff_det_ne_zero`, and `isOrdinaryHyperellipticModel_iff_det_ne_zero_of_squarefree` establish the determinant criteria for geometric ordinarity.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.HasseWitt` covering semilinear Frobenius endomorphisms, Hasse-Witt invariants, p-rank, and supersingularity criteria for hyperelliptic curves. (18 declarations; Yui 1978; Manin 1963)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Yui 1978](https://doi.org/10.1016/0021-8693(78)90247-8), *On the Jacobian varieties of hyperelliptic curves over fields of characteristic p > 2*; [Manin 1963](https://doi.org/10.1070/rm1963v018n06abeh001142), *The Theory of Commutative Formal Groups over Fields of Finite Characteristic*


### Generalized Hyperelliptic Weierstrass Equations and Universal Discriminants

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/WeierstrassDiscriminant.lean) · 26 public theorems · 12 definitions · 1,018 lines

This module develops the universal commutative-ring theory of generalized hyperelliptic Weierstrass equations $y^2 + Q(x) y = P(x)$ ($\deg Q \le g + 1$, $\deg P \le 2g + 2$) of formal genus $g \ge 0$ in arbitrary characteristic (including residue and generic characteristic $2$):

1. **Lockhart--Liu universal hyperelliptic discriminant (`PaperLib.Polynomial.univHyperellipticDiscrPoly`, `PaperLib.Polynomial.hyperellipticDiscr`)**: over $\mathbb{Z}[v_0, \dots, v_{g+1}, u_0, \dots, u_{2g+2}]$, the homogeneous degree-$(2g + 2)$ discriminant of $4\mathbf{P} + \mathbf{Q}^2$ is divisible by $2^{4(g+1)}$. Evaluating the unique integer-coefficient quotient polynomial defines `PaperLib.Polynomial.hyperellipticDiscr g Q P : R` functorially over *every* commutative ring `R`.
2. **Invariance and weighted scaling (`PaperLib.Polynomial.hyperellipticDiscr_changeY`, `PaperLib.Polynomial.hyperellipticDiscr_taylor`, `PaperLib.Polynomial.hyperellipticDiscr_reflect`, `PaperLib.Polynomial.hyperellipticDiscr_scaleXY`)**: `hyperellipticDiscr` is invariant under $y \mapsto y + H(x)$ ($\deg H \le g + 1$), $x \mapsto x + c$, and reciprocal inversion $(x, y) \mapsto (1/x, y / x^{g+1})$, and satisfies the exact weighted scaling law $\beta^{4(2g+1)} \Delta_g(Q_1, P_1) = \alpha^{2(g+1)(2g+1)} \Delta_g(Q, P)$ whenever $Q(\alpha x_1) = \beta Q_1(x_1)$ and $P(\alpha x_1) = \beta^2 P_1(x_1)$.
3. **Generalized Weierstrass carrier (`PaperLib.AlgebraicGeometry.HyperellipticWeierstrass`)**: bundles `Q, P : R[X]` with `Q.natDegree ≤ g + 1` and `P.natDegree ≤ 2 * g + 2`, together with functorial base change, completed-square polynomial, $y$-shifts, $x$-translations, and the chart at infinity.

**Main definitions**

- `PaperLib.Polynomial.UnivWeierstrassVar`, `PaperLib.Polynomial.univWeierstrassQ`, `PaperLib.Polynomial.univWeierstrassP`, `PaperLib.Polynomial.univHyperellipticDiscrPoly`, `PaperLib.Polynomial.hyperellipticDiscr`.
- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.map`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.discr`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.completedSquarePoly`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.changeY`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.translateX`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.atInfinity`.

**Main results**

- `PaperLib.Polynomial.two_pow_dvd_discDeg_univWeierstrass`, `PaperLib.Polynomial.two_pow_mul_univHyperellipticDiscrPoly`, `PaperLib.Polynomial.hyperellipticDiscr_map`, `PaperLib.Polynomial.two_pow_mul_hyperellipticDiscr`, `PaperLib.Polynomial.hyperellipticDiscr_zero_left`.
- `PaperLib.Polynomial.hyperellipticDiscr_changeY`, `PaperLib.Polynomial.hyperellipticDiscr_taylor`, `PaperLib.Polynomial.hyperellipticDiscr_reflect`, `PaperLib.Polynomial.hyperellipticDiscr_scaleXY`, `PaperLib.Polynomial.ne_zero_or_ne_zero_of_hyperellipticDiscr_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassDiscriminant` covering generalized hyperelliptic Weierstrass equations in arbitrary characteristic, universal discriminants, and coordinate transformation scaling laws. (26 declarations; Lockhart 1994; Liu 1996; Liu 2002)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Cassels & Flynn 1996](https://doi.org/10.1017/cbo9780511526084), *Prolegomena to a Middlebrow Arithmetic of Curves of Genus 2*; [Lockhart 1994](https://doi.org/10.1090/s0002-9947-1994-1195511-x), *On the Discriminant of a Hyperelliptic Curve*; [Liu 1996](https://doi.org/10.1090/s0002-9947-96-01684-4), *Modèles entiers des courbes hyperelliptiques sur un corps de valuation discrète*


### Weierstrass Models, Minimal Weierstrass Models, and Pointed Chains of Hyperelliptic Curves

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/WeierstrassModels.lean) · 40 public theorems · 25 definitions · 1,226 lines

This module develops the scheme-theoretic and valuation-theoretic framework for Weierstrass models and minimal Weierstrass models of hyperelliptic curves of genus $g \ge 1$ over discrete valuation rings:

1. **Unit coordinate scalings, affine ring isomorphisms, and integral equivalence (`scaleXUnit`, `scaleYUnit`, `IntegralEquiv`, `IntegralEquiv.of_affineRingAlgEquiv`, `IntegralEquiv.addVal_discr_eq`)**: invariance of the DVR discriminant valuation $\nu(\Delta_g(E))$ under all integral Weierstrass coordinate changes ($y$-shifts, $x$-translations, unit scalings, and reciprocal inversion), together with reconstruction of integral equivalence from $R[X]$-algebra isomorphisms of affine Weierstrass rings.
2. **Affine Weierstrass schemes and scheme-theoretic Weierstrass models (`affineScheme`, `HyperellipticQuotientCurve`, `IsSmoothP1Model`, `HasWeierstrassChart`, `HasCoherentWeierstrassCharts`, `HasWeierstrassAtlas`, `IsWeierstrassModel`, `weierstrassDiscrVal`)**: couples `HyperellipticWeierstrass R g` directly to `TauCeti.Model` via an explicit `IsPullback` square over an affine coordinate chart $\mathrm{Spec} R[X] \hookrightarrow Z$ of a smooth $\mathbb{P}^1_R$-model $Z$, with generic-fiber compatibility for both `proj` and the hyperelliptic involution `σW`, proved same-chart and chart-isomorphism uniqueness up to `IntegralEquiv`, and choice-free `sInf` discriminant valuation $\nu(\Delta_W) \in \mathbb{N}$.
3. **Minimal Weierstrass models, pointed transitions $W(p_0)$, and Weierstrass chains (`IsMinimalWeierstrassModel`, `minimalWeierstrassDiscrVal`, `IsPointedWeierstrassStep`, `IsWeierstrassChain`, `IsMinimalityChain`, `IsExtremalMinimalWeierstrassModel`, `IsInnerMinimalWeierstrassModel`, `minimalWeierstrassIsoCount`)**: proves unconditional existence of minimal Weierstrass models from well-ordering of $\mathbb{N}$, Liu's special-fiber reducedness parity theorem and exact pointed transition laws for $\nu(\Delta_{W(p_0)})$ and $\varepsilon(W(p_0))$, and the multiplicity criterion for non-minimality and discriminant preservation.

**Main definitions**

- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.scaleXUnit`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.scaleYUnit`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.IntegralEquiv`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.quadraticPoly`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.affineRing`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.affineScheme`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.affineToLine`.
- `PaperLib.AlgebraicGeometry.HyperellipticQuotientCurve`, `PaperLib.AlgebraicGeometry.IsSmoothP1Model`, `PaperLib.AlgebraicGeometry.IsCoordinateChart`, `PaperLib.AlgebraicGeometry.HasWeierstrassChart`, `PaperLib.AlgebraicGeometry.HasWeierstrassAtlas`, `PaperLib.AlgebraicGeometry.HasCoherentWeierstrassCharts`, `PaperLib.AlgebraicGeometry.IsWeierstrassModel`, `PaperLib.AlgebraicGeometry.weierstrassDiscrVal`.
- `PaperLib.AlgebraicGeometry.IsMinimalWeierstrassModel`, `PaperLib.AlgebraicGeometry.minimalWeierstrassDiscrVal`, `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep`, `PaperLib.AlgebraicGeometry.IsWeierstrassChain`, `PaperLib.AlgebraicGeometry.IsMinimalityChain`, `PaperLib.AlgebraicGeometry.IsUniqueMinimalWeierstrassModel`, `PaperLib.AlgebraicGeometry.IsExtremalMinimalWeierstrassModel`, `PaperLib.AlgebraicGeometry.IsInnerMinimalWeierstrassModel`, `PaperLib.AlgebraicGeometry.minimalWeierstrassSetoid`, `PaperLib.AlgebraicGeometry.minimalWeierstrassIsoCount`.

**Main results**

- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.IntegralEquiv.addVal_discr_eq`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.IntegralEquiv.discr_ne_zero_iff`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.IntegralEquiv.of_affineRingAlgEquiv`.
- `PaperLib.AlgebraicGeometry.isSmoothP1Model_projectiveLine`, `PaperLib.AlgebraicGeometry.HasWeierstrassChart.integralEquiv_of_same_chart`, `PaperLib.AlgebraicGeometry.HasWeierstrassChart.integralEquiv_of_chartIso`, `PaperLib.AlgebraicGeometry.HasWeierstrassAtlas.coe_weierstrassDiscrVal`, `PaperLib.AlgebraicGeometry.exists_isMinimalWeierstrassModel`.
- `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep.isReducedSpecial_iff`, `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep.intCast_weierstrassDiscrVal`, `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep.epsilon_eq`, `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep.not_isMinimal_of_gt`, `PaperLib.AlgebraicGeometry.IsPointedWeierstrassStep.weierstrassDiscrVal_eq_of_eq`, `PaperLib.AlgebraicGeometry.minimalWeierstrassIsoCount_eq_one_of_isUnique`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassModels` covering integral Weierstrass models, minimal Weierstrass equations, and pointed chains of hyperelliptic curves over discrete valuation rings. (40 declarations; Liu 1996; Liu 1994; Liu 2002)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Cassels & Flynn 1996](https://doi.org/10.1017/cbo9780511526084), *Prolegomena to a Middlebrow Arithmetic of Curves of Genus 2*; [Liu 1996](https://doi.org/10.1090/s0002-9947-96-01684-4), *Modèles entiers des courbes hyperelliptiques sur un corps de valuation discrète*; [Liu 1994](https://doi.org/10.1515/crll.1994.453.137), *Modèles minimaux des courbes de genre deux*


### DVR Gauss Valuations and Pointed Multiplicities of Hyperelliptic Weierstrass Equations

`PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/Hyperelliptic/WeierstrassMultiplicity.lean) · 28 public theorems · 9 definitions · 958 lines

This module develops the discrete-valuation-ring invariants of generalized hyperelliptic Weierstrass equations $y^2 + Q(x) y = P(x)$ over a discrete valuation ring `R`:

1. **Weighted DVR Gauss valuations (`PaperLib.Polynomial.dvrGaussVal`)**: for any weight `n : ℕ` and `f : R[X]`, $\nu_{n, 0}(\sum_j a_j x^j) = \inf_j (\nu(a_j) + n j) \in \mathbb{N}_\infty$ satisfies the ultrametric inequality, Gauss's lemma `dvrGaussVal R n (f * g) = dvrGaussVal R n f + dvrGaussVal R n g`, uniformizer scaling `dvrGaussVal R n (f.comp (C π * X)) = dvrGaussVal R (n + 1) f`, and the reduction criterion `1 ≤ dvrGaussVal R 0 f ↔ f.map (IsLocalRing.residue R) = 0`.
2. **Special-fiber reducedness and pointed multiplicities (`IsReducedSpecial`, `epsilon`, `lambda0`, `delta0`, `lambdaAtZero`, `lambdaAt`, `lambdaAtInfinity`)**: characteristic-independent special-fiber reducedness ($\nexists h \in k[x],\, \bar{Q} = 2h \land \bar{P} = -h^2$, with exact characterizations in residue characteristic `2` and `≠ 2`), equation-level multiplicities $\lambda_0, \delta_0$, finite boundedness (`BddAbove`) of $\{\lambda_0(y + H(x))\}$ whenever $g \ge 1$ and $\Delta_W \ne 0$, and attainment of the intrinsic multiplicity $\lambda(p_0)$.
3. **Pointed Weierstrass transition formulas (`addVal_discr_pointedStep`, `isReducedSpecial_pointedStep_iff`, `epsilon_pointedStep`)**: exact valuation identity $\nu(\Delta_{E_1}) + 2(2g + 1)(2r) = \nu(\Delta_E) + 2(2g + 1)(g + 1)$ and special-fiber reducedness parity theorem `E₁.IsReducedSpecial ↔ Even E.lambdaAtZero`, yielding $\varepsilon(E_1) = \lambda \bmod 2$.

**Main definitions**

- `PaperLib.Polynomial.dvrGaussVal`.
- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.modMaximalIdeal`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.IsReducedSpecial`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.epsilon`.
- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.lambda0`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.delta0`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.lambdaAtZero`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.lambdaAt`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.lambdaAtInfinity`.

**Main results**

- `PaperLib.Polynomial.le_dvrGaussVal_iff`, `PaperLib.Polynomial.min_le_dvrGaussVal_add`, `PaperLib.Polynomial.dvrGaussVal_mul`, `PaperLib.Polynomial.dvrGaussVal_comp_C_mul_X`, `PaperLib.Polynomial.one_le_dvrGaussVal_zero_iff`.
- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.isReducedSpecial_iff_of_two_eq_zero`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.isReducedSpecial_iff_of_two_ne_zero`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.bddAbove_lambda0_nat_set`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.exists_changeY_lambda0_eq_lambdaAtZero`.
- `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.addVal_discr_pointedStep`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.isReducedSpecial_pointedStep_iff`, `PaperLib.AlgebraicGeometry.HyperellipticWeierstrass.epsilon_pointedStep`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.Curves.Hyperelliptic.WeierstrassMultiplicity` covering weighted DVR Gauss valuations and special-fiber pointed multiplicities of generalized hyperelliptic Weierstrass equations. (28 declarations; Liu 1996; Liu 1994; Lockhart 1994)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Cassels & Flynn 1996](https://doi.org/10.1017/cbo9780511526084), *Prolegomena to a Middlebrow Arithmetic of Curves of Genus 2*; [Liu 1996](https://doi.org/10.1090/s0002-9947-96-01684-4), *Modèles entiers des courbes hyperelliptiques sur un corps de valuation discrète*; [Liu 1994](https://doi.org/10.1515/crll.1994.453.137), *Modèles minimaux des courbes de genre deux*; [Lockhart 1994](https://doi.org/10.1090/s0002-9947-1994-1195511-x), *On the Discriminant of a Hyperelliptic Curve*


### Eisenstein Kummer Curve Covers and Multivariate Bertini Point Lifting

`PaperLib.AlgebraicGeometry.Curves.KummerCurveLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/KummerCurveLift.lean) · 6 public theorems · 0 definitions · 1,419 lines

Over a field $K$ of characteristic zero and an algebraic extension $L / K$ that is not algebraically closed, if every geometrically integral regular proper curve over $K$ admits an $L$-rational point, then every absolutely irreducible hypersurface $V(g) \subseteq \mathbb{A}^{m+1}_K$ monic in $X_0$ with nonzero partial derivative $\partial_{X_0} g \neq 0$ together with a polynomial $g_b$ not divisible by $g$ possesses an $L$-rational point in the principal open locus $D(g_b)$ (Fried and Jarden, *Field Arithmetic*, 3rd ed., Springer, 2008, Proposition 11.1.1 and Lemma 11.2.1).

**Main results**

- `PaperLib.AlgebraicGeometry.exists_eval_algebraMap_ne_zero_of_infinite`, `PaperLib.AlgebraicGeometry.exists_eval_ne_zero_of_infinite`: non-vanishing of nonzero multivariate polynomials on $K^n$ for an infinite subfield $K \subseteq \Omega$.
- `PaperLib.AlgebraicGeometry.exists_monic_irreducible_no_root_of_not_isAlgClosed`: existence of a monic irreducible polynomial over $K$ without roots in a non-algebraically-closed algebraic extension $L / K$ in characteristic zero.
- `PaperLib.AlgebraicGeometry.isRegularExtension_fractionRing_quotient_span`: regularity of the function field $\mathrm{Frac}(K[X]/(q))$ of an absolutely irreducible polynomial $q$.
- `PaperLib.AlgebraicGeometry.exists_bivariate_eval_of_forall_curve`: $L$-rational points in principal open subsets of absolutely irreducible monic plane curves via Kummer covers.
- `PaperLib.AlgebraicGeometry.exists_eval_of_monic_pderiv_ne_zero`: $L$-rational points in principal open subsets of monic separable absolutely irreducible affine hypersurfaces over $K$.

**Literature-linked results**

- *theorem, close match* — Proves regularity of Eisenstein–Kummer function-field extensions and multivariate separable hypersurface point lifting from curve rational points. (4 declarations; Fried & Jarden 1986; Stichtenoth 2009)

**Sources**: [Fried & Jarden 1986](https://doi.org/10.1007/978-3-662-07216-5), *Field Arithmetic*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### Affine Local Intersection Multiplicity of Plane Algebraic Curves

`PaperLib.AlgebraicGeometry.Curves.LocalIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/LocalIntersection.lean) · 45 public theorems · 12 definitions · 1,427 lines

Flags: 1 formalization caveat

For a field `K`, a point `p : Fin 2 → K`, and polynomials `f g : MvPolynomial (Fin 2) K`, this module develops local intersection multiplicity on `Localization.AtPrime (pointMaximalIdeal p)` under standard Lean axioms:

1. **Point maximal ideals and coordinate translation**: `pointMaximalIdeal p`, generator span `⟨X i - C (p i)⟩`, and `translatePointAlgEquiv p`.
2. **Local intersection length and multiplicity**: `ℕ∞`-valued `affineIntersectionLength K p f g`, `ℕ`-valued `affineIntersectionMult K p f g`, finite-dimensionality under `IsRelPrime f g`, and infinite length `⊤` along a shared component.
3. **Fulton's properties**: translation invariance, symmetry, non-meeting vanishing, positivity at common zeros under `IsRelPrime`, ideal-shear and unit/scalar invariance, and product additivity.
4. **Jacobian transverse criterion and monomial branches**: multiplicity `1` when the Jacobian determinant is nonzero, the coprime monomial-branch `natTrailingDegree` formula, and `ℚ` witnesses (transverse axes, tangent parabola, and semicubical cusp).

**Main declarations**

- `MvPolynomial.pointMaximalIdeal`, `MvPolynomial.pointMaximalIdeal_isMaximal`, `MvPolynomial.pointMaximalIdeal_isPrime`, `MvPolynomial.pointMaximalIdeal_eq_span_X_sub_C`, `MvPolynomial.translatePointAlgEquiv`.
- `MvPolynomial.localIntersectionIdeal`, `MvPolynomial.localIntersectionQuotient`, `MvPolynomial.affineIntersectionLength`, `MvPolynomial.affineIntersectionMult`, `MvPolynomial.affineIntersectionLength_eq_natCast`, `MvPolynomial.finiteDimensional_localQuotient_of_isRelPrime`, `MvPolynomial.affineIntersectionLength_X_zero_self`.
- `MvPolynomial.affineIntersectionMult_translate`, `MvPolynomial.affineIntersectionMult_comm`, `MvPolynomial.affineIntersectionMult_eq_zero_of_eval_ne_zero`, `MvPolynomial.affineIntersectionMult_pos_iff_of_isRelPrime`, `MvPolynomial.affineIntersectionMult_add_mul_right`, `MvPolynomial.affineIntersectionMult_add_mul_left`, `MvPolynomial.affineIntersectionMult_C_mul_left`, `MvPolynomial.affineIntersectionMult_C_mul_right`, `MvPolynomial.affineIntersectionMult_mul_right`, `MvPolynomial.affineIntersectionMult_mul_left`, `MvPolynomial.affineIntersectionMult_prod_right`.
- `MvPolynomial.finiteDimensional_localQuotient_of_jacobian_ne_zero`, `MvPolynomial.affineIntersectionMult_eq_one_of_jacobian_ne_zero`, `MvPolynomial.isRelPrime_monomialBranch_of_aeval_ne_zero`, `MvPolynomial.affineIntersectionMult_monomialBranch_eq_natTrailingDegree`, `MvPolynomial.affineIntersectionMult_rat_transverse_axes`, `MvPolynomial.affineIntersectionMult_rat_tangent_parabola`, `MvPolynomial.affineIntersectionMult_rat_cusp`.

**Literature-linked results**

- *theorem, exact match* — Proves Fulton's translation invariance, symmetry, non-meeting vanishing, transverse Jacobian multiplicity-1 criterion, and coprime monomial-branch trailing-degree formula. (5 declarations; Fulton 1969; Brieskorn & Knörrer 1986; Fischer 2001)

**Sources**: [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; [Fischer 2001](https://doi.org/10.1090/stml/015), *Plane Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Gorenstein's Arithmetic Canonical Adjoint Theory for Plane Curves

`PaperLib.AlgebraicGeometry.Curves.PlaneAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/PlaneAdjoint.lean) · 14 public theorems · 3 definitions · 1,157 lines

This module develops Gorenstein's arithmetic adjoint characterization of the space $\Omega_F(0)$ of global regular Weil differentials on an algebraic plane curve over an arbitrary base field $k$, bridges it to the smooth projective degree bound of `PlaneRegularDifferentials`, and instantiates both descriptions on a concrete smooth Picard-type quartic over $\mathbb{Z}/5\mathbb{Z}$.

**Main definitions**

- `AlgebraicGeometry.PlaneCurve.IsFiniteAdjoint`: predicate that $h(x, y)$ multiplies the integral closure of $k[x]$ in $F$ into $k[x, y]$.
- `AlgebraicGeometry.PlaneCurve.IsCanonicalAdjoint`: predicate that $h$ is a finite adjoint and $v_P(h(x, y) / g_Y(x, y)) \le \exp(2\,\mathrm{ord}_P(x) + d(P \mid P \cap k(x)))$ at every place $P$ over $\infty$.
- `AlgebraicGeometry.PlaneCurve.picardQuartic`: the homogeneous quartic polynomial $X_1^3 X_2 - X_0^4 - X_2^4$ over any commutative ring $R$.

**Main results**

- `AlgebraicGeometry.PlaneCurve.mem_traceDual_integralClosure_iff_forall_valuation_le`: global complementary-module valuation criterion over $k[X]$.
- `AlgebraicGeometry.PlaneCurve.isFiniteAdjoint_def`, `AlgebraicGeometry.PlaneCurve.isFiniteAdjoint_zero`, `AlgebraicGeometry.PlaneCurve.isCanonicalAdjoint_def`, `AlgebraicGeometry.PlaneCurve.isCanonicalAdjoint_zero`: definitional characterizations and zero adjoint lemmas.
- `AlgebraicGeometry.PlaneCurve.isFiniteAdjoint_iff_mem_coeSubmodule_conductor`, `AlgebraicGeometry.PlaneCurve.isFiniteAdjoint_iff_forall_valuation_le`, `AlgebraicGeometry.PlaneCurve.mem_weilDifferentialFiltration_finite_iff_isFiniteAdjoint`, `AlgebraicGeometry.PlaneCurve.mem_weilDifferentialFiltration_zero_iff_exists_isCanonicalAdjoint`: conductor criterion, finite-place valuation criterion, regularity outside $\infty$, and Gorenstein's Canonical Adjoint Theorem.
- `AlgebraicGeometry.PlaneCurve.isCanonicalAdjoint_iff_totalDegree_le_of_isHomogeneous`: equivalence between canonical adjoints and polynomials of total degree at most $d - 3$ on smooth projective plane curves.
- `AlgebraicGeometry.PlaneCurve.picardQuartic_def`, `AlgebraicGeometry.PlaneCurve.isHomogeneous_picardQuartic`, `AlgebraicGeometry.PlaneCurve.isSmoothPlaneCurve_picardQuartic_zmod5`, `AlgebraicGeometry.PlaneCurve.picardQuartic_zmod5_regular_witness`: smoothness and genus-$3$ regular-differential instantiation over $\mathbb{Z}/5\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Proves Gorenstein's 1952 arithmetic adjoint theorem identifying regular Weil differentials Ω_F(0) with canonical adjoints and degree ≤ d - 3 forms in the smooth homogeneous case. (4 declarations; Gorenstein 1952; Stichtenoth 2009)

**Sources**: [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; [Gorenstein 1952](https://doi.org/10.1090/s0002-9947-1952-0049591-8), *An Arithmetic Theory of Adjoint Plane Curves*


### Plane Bézout's Theorem via Affine CRT and Graded Koszul Dimension

`PaperLib.AlgebraicGeometry.Curves.PlaneBezout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/PlaneBezout.lean) · 6 public theorems · 8 definitions · 1,147 lines

Over an algebraically closed field `K`, this module proves the classical Plane Bézout Theorem for relatively prime homogeneous plane curves `F, G : MvPolynomial (Fin 3) K` of degrees `d` and `e` under standard Lean axioms (`0` megatheorems):

1. **Affine Chinese Remainder decomposition**: when `f, g : MvPolynomial (Fin 2) K` are relatively prime with common zero finset `S`, `finrank K (K[X₀, X₁] / ⟨f, g⟩) = ∑ p ∈ S, I(p, f ∩ g)`.
2. **Graded Koszul quotient dimension**: when `F, G` have positive degrees `d, e` and no common zeros on the line at infinity `X 2 = 0`, `finrank K (K[X₀, X₁] / ⟨dehom₂ F, dehom₂ G⟩) = d * e`.
3. **Plane Bézout Theorem**: after a projective `GL_3(K)` shear avoiding `X 2 = 0` at every common zero of `F` and `G`, `∑ P ∈ S, projIntersectionMult K P F G = d * e` and `∑ᶠ P, projIntersectionMult K P F G = d * e`, accompanied by `AlgebraicClosure ℚ` witnesses.

**Main declarations**

- `MvPolynomial.finrank_quotient_span_pair_eq_sum_affineIntersectionMult`: affine CRT dimension formula `finrank K (K[X₀, X₁] / ⟨f, g⟩) = ∑ p ∈ S, affineIntersectionMult K p f g`.
- `MvPolynomial.finrank_quotient_span_pair_dehomogenize_eq_mul`: Koszul exact sequence and graded coordinate-ring dimension `finrank K (K[X₀, X₁] / ⟨dehom₂ F, dehom₂ G⟩) = d * e`.
- `MvPolynomial.projective_bezout_sum`, `MvPolynomial.projective_bezout`: the projective Plane Bézout Theorem over any algebraically closed field `K`.
- `MvPolynomial.projective_bezout_witness_lines`, `MvPolynomial.projective_bezout_witness_conic_line`: `AlgebraicClosure ℚ` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the affine Chinese Remainder dimension formula, the graded Koszul quotient dimension d * e, and the Plane Bézout Theorem over any algebraically closed field. (4 declarations; Fulton 1969; Hartshorne 1977; Fischer 2001)

**Sources**: [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; [Fischer 2001](https://doi.org/10.1090/stml/015), *Plane Algebraic Curves*


### Regular Differentials of Smooth Projective Plane Curves

`PaperLib.AlgebraicGeometry.Curves.PlaneRegularDifferentials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/PlaneRegularDifferentials.lean) · 7 public theorems · 2 definitions · 871 lines

This module develops the global description of the space $\Omega_F(0)$ of regular Weil differentials on any smooth projective plane curve $G(X_0, X_1, X_2) = 0$ of degree $d$ over an arbitrary base field $k$, including curves passing through $(0 : 1 : 0)$ and curves over small finite fields.

**Public declarations** (extracted from source; the module docstring lists none)

`pderiv_one_dehomogenize_aeval_ne_zero`, `weilDifferentialDivisor_inv_pderiv_one_of_isHomogeneous`, `weilDifferentialDivisor_inv_pderiv_one_of_isHomogeneous_units`, `weilDifferentialFiltration_zero_eq_span_of_isHomogeneous`, `weilDifferentialFiltration_zero_eq_bot_of_lt_three`, `regularDifferentialBasisOfIsHomogeneous`, `regularDifferentialBasisOfIsHomogeneous_apply`, `mem_weilDifferentialFiltration_zero_iff_exists_totalDegree_le_of_isHomogeneous`

**Literature-linked results**

- *theorem, exact match* — Proves the canonical divisor formula for (∂_y f)⁻¹ dx, vanishing of regular differentials for d &lt; 3, and the degree ≤ d - 3 characterization of Ω_F(0). (4 declarations; Stichtenoth 2009; Hartshorne 1977; Gorenstein 1952)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Gorenstein 1952](https://doi.org/10.1090/s0002-9947-1952-0049591-8), *An Arithmetic Theory of Adjoint Plane Curves*


### Projective Local Intersection Multiplicity and `GL_3(K)` Invariance

`PaperLib.AlgebraicGeometry.Curves.ProjectiveIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/ProjectiveIntersection.lean) · 20 public theorems · 8 definitions · 858 lines

Flags: 1 formalization caveat

For a field `K`, a projective point `P : Projectivization K (Fin 3 → K)`, and homogeneous plane curve polynomials `F G : MvPolynomial (Fin 3) K` of degrees `d` and `e`, this module defines projective local intersection multiplicity `I_P(F, G)` on `ℙ²(K)` via affine chart stalks and establishes chart independence, Fulton's algebraic axioms, product additivity, and `GL_3(K)` coordinate-change invariance under standard Lean axioms (`0` megatheorems).

**Main declarations**

- `MvPolynomial.projChartCoord`, `MvPolynomial.projIntersectionMult`: standard affine chart coordinates on `ℙ²(K)` and projective local intersection multiplicity `I_P(F, G)`.
- `MvPolynomial.projIntersectionMult_eq_chart`, `MvPolynomial.projIntersectionMult_mk_one`, `MvPolynomial.projIntersectionMult_mk_010`, `MvPolynomial.projIntersectionMult_mk_100`: chart independence and coordinate specializations of `projIntersectionMult`.
- `MvPolynomial.isRelPrime_dehomogenize_of_isHomogeneous`: preservation of relative primality under coordinate dehomogenization.
- `MvPolynomial.projIntersectionMult_comm`, `MvPolynomial.projIntersectionMult_eq_zero_of_notMem_inter`, `MvPolynomial.projIntersectionMult_pos_iff_of_isRelPrime`, `MvPolynomial.projIntersectionMult_C_mul_left`, `MvPolynomial.projIntersectionMult_C_mul_right`, `MvPolynomial.projIntersectionMult_neg_left`, `MvPolynomial.projIntersectionMult_neg_right`, `MvPolynomial.projIntersectionMult_mul_right`, `MvPolynomial.projIntersectionMult_mul_left`, `MvPolynomial.projIntersectionMult_prod_right`, `MvPolynomial.projIntersectionMult_linearSubst`: Fulton properties, product additivity, and `GL_3(K)` coordinate-change invariance.

**Literature-linked results**

- *theorem, exact match* — Establishes affine-chart independence, symmetry, positivity at common zeros of coprime forms, product additivity, and GL_3(K) coordinate invariance of I_P(F, G). (6 declarations; Fulton 1969; Brieskorn & Knörrer 1986; Fischer 2001)

**Sources**: [Fulton 1969](https://openalex.org/W1511314663), *Algebraic Curves: An Introduction to Algebraic Geometry*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; [Fischer 2001](https://doi.org/10.1090/stml/015), *Plane Algebraic Curves*


### Double Covers, Anti-Invariant Homology, and Prym Quotients

`PaperLib.AlgebraicGeometry.Curves.PrymCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/PrymCover.lean) · 30 public theorems · 7 definitions · 862 lines

This module develops the homological, group-theoretic, torsor-theoretic, and curve-numerical foundations for involutive double covers and Prym varieties: anti-invariant and invariant subgroups under a group involution, double-cover homology exact sequences and character-group splittings, the Prym quotient isomorphism $J^- / p^*(J_C[2]) \simeq J / p^*(J_C)$ for $2$-divisible commutative groups, canonical torsor descent invariance across subgroup orbits, and curve-numerical formulas (Riemann–Hurwitz genus $4g - 3$, quadratic differential dimension $3g - 3$, and Prym Euler characteristic vanishing). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `AddCommGroup.antiInvariantSubgroup`, `AddCommGroup.invariantSubgroup`: the anti-invariant subgroup $\{x \in A \mid \sigma(x) = -x\}$ and invariant subgroup $\{x \in A \mid \sigma(x) = x\}$ of an additive automorphism $\sigma : A \simeq_+ A$.
- `TauCeti.characterGroupAntiInvariantEquivQuotient`: the split multiplicative isomorphism $\mathrm{Char}(A^-) \simeq^* \mathrm{Char}(A) / \mathrm{im}(\mathrm{res}_{p_*})$.
- `CommGroup.antiInvariantSubgroup`, `CommGroup.twoTorsionSubgroup`: the multiplicative anti-invariant subgroup $\{y \in J \mid y \sigma(y) = 1\}$ and the $2$-torsion subgroup $J_C[2] = \{x \in J_C \mid x^2 = 1\}$.
- `CommGroup.prymAntiInvQuotientHom`, `CommGroup.prymAntiInvEquivQuotient`: the canonical Prym quotient homomorphism $J^- / p^*(J_C[2]) \to^* J / p^*(J_C)$ and its isomorphism under $2$-divisibility of $J$.

**Main results**

- `AddCommGroup.pUp_injective_of_doubleCover`, `AddCommGroup.ker_pDown_eq_antiInvariantSubgroup`, `AddCommGroup.exact_antiInvariantSubgroup_subtype`, `AddCommGroup.range_comp_pDown_eq_invariantSubgroup`: double-cover pullback injectivity, exactness of $0 \to A^- \to A \to B \to 0$, and dual $\mathbb{Z}$-cohomology invariance.
- `TauCeti.ker_characterRes_antiInvariantSubgroup_eq_range_characterRes`: exactness on algebraic character groups.
- `CommGroup.range_inf_antiInvariantSubgroup_eq_map_twoTorsionSubgroup`, `CommGroup.prymAntiInvQuotientHom_injective`: $2$-torsion intersection kernel and injectivity of the Prym quotient map.
- `MulAction.equivSubgroupOrbitsQuotientGroup_smul_eq`, `MulAction.prymTorsorOrbitEquivQuotient_invariant`: basepoint-shift invariance for canonical torsor descent across subgroup orbits.
- `TauCeti.AlgebraicGeometry.RegularProperCurveCat.Hom.genus_eq_four_mul_sub_three`, `TauCeti.AlgebraicGeometry.RegularProperCurveCat.Hom.genus_eq_four_mul_sub_three_of_charZero`, `TauCeti.AlgebraicGeometry.RegularProperCurveCat.Hom.genus_eq_four_mul_sub_three_of_tame`, `TauCeti.AlgebraicGeometry.RegularProperCurveCat.finrankCohomologyZero_curveCanonicalClass_sq`, `TauCeti.AlgebraicGeometry.RegularProperCurveCat.finrankCohomologyZero_sub_h1_eq_zero_of_genus`: double-cover genus $4g - 3$, quadratic differential dimension $3g - 3$, and Prym Euler characteristic vanishing.
- `AddCommGroup.doubleCoverHomology_witness_intProd`, `AddCommGroup.not_doubleCoverHomology_zmod2Prod`, `CommGroup.prymQuotient_witness_complexUnitsProd`, `CommGroup.not_surjective_prymAntiInvQuotientHom_intProd`: nontrivial positive witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves double-cover homology exactness, the 2-torsion intersection kernel formula for Prym quotients, and quadratic-differential dimension formulas 3g - 3 on curves. (4 declarations; Mumford 1974; Beauville 1977; Lange & Birkenhake 1992)

**Sources**: [Lange & Birkenhake 1992](https://doi.org/10.1007/978-3-662-02788-2), *Complex Abelian Varieties*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Mumford 1974](https://doi.org/10.1016/b978-0-12-044850-0.50032-0), *Prym Varieties I*; [Beauville 1977](https://doi.org/10.24033/asens.1329), *Variétés de Prym et jacobiennes intermédiaires*; [Beauville 1977](https://doi.org/10.1007/bf01418373), *Prym varieties and the Schottky problem*


### Separating-Node Retraction Gluing and Inaba's Linear-System Rank Formula

`PaperLib.AlgebraicGeometry.Curves.SeparatingNode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/SeparatingNode.lean) · 22 public theorems · 2 definitions · 500 lines

Flags: 1 formalization caveat

Develops cohomological linear-system rank on `LineBundleClass`, retraction gluing across a separating node, smooth-point residue drop, and Inaba's exact separating-node rank formula on schemes over a field `k`, together with active `[Nontrivial]` witnesses over `ℚ`.

**Main declarations**

- `LineBundleClass.linearSystemRank`, `LineBundleClass.linearSystemRank_def`, `LineBundleClass.linearSystemRank_mk`, `LineBundleClass.linearSystemRank_add_one`, `LineBundleClass.neg_one_le_linearSystemRank`, `LineBundleClass.linearSystemRank_nonneg_iff`, `LineBundleClass.linearSystemRank_mk_nonneg_iff_nontrivial`, `LineBundleClass.linearSystemRank_one_projectiveLine`.
- `LineBundleClass.retractionGlue`, `LineBundleClass.retractionGlue_def`, `LineBundleClass.retractionGlue_one_one`, `LineBundleClass.retractionGlue_mul`, `LineBundleClass.pullback_retractionGlue_left`, `LineBundleClass.pullback_retractionGlue_right`, `LineBundleClass.exists_pullback_eq_of_retractions`, `LineBundleClass.intersectionNumber_comp_pullback`, `LineBundleClass.intersectionNumber_retractionGlue_left`, `LineBundleClass.intersectionNumber_retractionGlue_right`.
- `linearSystemRank_exact_pair_sub`, `linearSystemRank_sub_point_eq_of_shortExact`, `LineBundleClass.linearSystemRank_separatingNode_of_shortExact`.
- `linearSystemRank_exact_pair_sub_witness_zero`, `linearSystemRank_exact_pair_sub_witness_nonzero`, `retractionGlue_projectiveLine_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Picard gluing across separating nodes and the exact linear-system rank formula along node-evaluation short exact sequences. (4 declarations; Eisenbud & Harris 1986; Esteves 2001; Hartshorne 1977)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 1986](https://doi.org/10.1007/bf01389094), *Limit linear series: Basic theory*; [Esteves 2001](https://doi.org/10.1090/s0002-9947-01-02746-5), *Compactifying the relative Jacobian over families of reduced curves*


### Spherical Systems of Generators, Stabilizer Sets, and Hurwitz Covers

`PaperLib.AlgebraicGeometry.Curves.SphericalCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/SphericalCover.lean) · 44 public theorems · 10 definitions · 773 lines

This module develops reusable group-theoretic and algebro-geometric infrastructure for finite branched Galois covers of algebraic curves under standard Lean axioms:

1. **Spherical systems of generators and branch stabilizers** (`IsSphericalSystem`, `HasSphericalType`, `HasSphericalTypePerm`, `branchStabilizer`, `fullStabilizerSet`, `stabilizerSet`, `IsDisjointSphericalPair`).
2. **Galois coset fixed-point counting** (`smul_mk_eq_self_iff_mem_branchStabilizer`, `fiberFixedPointCount`, `fiberFixedPointCount_mul_orderOf`, `fixedPointCount`, `fixedPointCount_pos_iff_mem_stabilizerSet`).
3. **Cleared-denominator and rational Hurwitz genus formulas with geometric curve bridge** (`hurwitz_cleared_iff_rat`, `hurwitz_tameSum_iff_cleared`, `hurwitz_genus_unique_left`, `hurwitz_genus_unique_right`, `hurwitz_cleared_of_ramificationDegree_eq`, `hurwitz_rat_of_ramificationDegree_eq`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.IsSphericalSystem`: an `r`-tuple generating `G` whose ordered product is `1`.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.HasSphericalType` and `PaperLib.AlgebraicGeometry.Curves.SphericalCover.HasSphericalTypePerm`: ordered and permutation-invariant spherical types.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.branchStabilizer`, `PaperLib.AlgebraicGeometry.Curves.SphericalCover.fullStabilizerSet`, `PaperLib.AlgebraicGeometry.Curves.SphericalCover.stabilizerSet`, and `PaperLib.AlgebraicGeometry.Curves.SphericalCover.IsDisjointSphericalPair`: cyclic branch stabilizers, conjugate stabilizer sets, and disjointness for diagonal product actions.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.fiberFixedPointCount` and `PaperLib.AlgebraicGeometry.Curves.SphericalCover.fixedPointCount`: fixed-point counts on Galois coset fibers `G ⧸ ⟨a i⟩`.

**Main results**

- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.fiberFixedPointCount_mul_orderOf`: double-counting identity relating coset fixed points to conjugacy hits in `⟨t⟩`.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.fixedPointCount_pos_iff_mem_stabilizerSet`: support characterization of non-identity fixed-point counts.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.hurwitz_cleared_iff_rat` and `PaperLib.AlgebraicGeometry.Curves.SphericalCover.hurwitz_tameSum_iff_cleared`: equivalences among tame-ramification, cleared-denominator integer, and rational Hurwitz relations.
- `PaperLib.AlgebraicGeometry.Curves.SphericalCover.hurwitz_cleared_of_ramificationDegree_eq` and `PaperLib.AlgebraicGeometry.Curves.SphericalCover.hurwitz_rat_of_ramificationDegree_eq`: bridges from `PaperLib.AlgebraicGeometry.Curves.Hom.riemann_hurwitz` in characteristic zero.

**Literature-linked results**

- *theorem, close match* — Proves Galois fiber fixed-point counting formulas and cleared tame Riemann-Hurwitz identities for spherical covers. (3 declarations; Broughton 1991; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Broughton 1991](https://doi.org/10.1016/0022-4049(91)90021-s), *Classifying finite group actions on surfaces of low genus*


### Strict Clifford Bound on Algebraic Curves

`PaperLib.AlgebraicGeometry.Curves.StrictClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Curves/StrictClifford.lean) · 8 public theorems · 1 definitions · 164 lines

This module develops the strict Clifford bound on algebraic curves over a field `k`: the property `HasStrictCliffordBound k X` asserting that every Clifford-contributing invertible sheaf `L` on `X` ($h^0_k(X, L) \ge 2$ and $h^1_k(X, L) \ge 2$) satisfies $\mathrm{cliff}_k(L) \ge 1$. On a regular proper curve over `k` with `k` integrally closed in $k(X)$, this yields the strict bound $2 h^0_k(X, L) \le \deg_k(L) + 1$ across the special degree window $1 \le \deg_k(L) \le 2g - 3$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry.Curves.StrictClifford`:
- `HasStrictCliffordBound`: predicate asserting that every Clifford-contributing invertible sheaf `L` on `X` has Clifford index at least `1`.

**Main results**

- `hasStrictCliffordBound_def`, `hasStrictCliffordBound_iff`, `hasStrictCliffordBound_iff_two_mul_h0_lt`: unfolding and degree-bound characterizations of `HasStrictCliffordBound`.
- `two_mul_h0_le_eulerDegree_add_one_of_isCliffordContributing`, `two_mul_h0_le_eulerDegree_add_one`, `h0_le_half_succ`: strict Clifford bounds on Clifford-contributing bundles and across $1 \le \deg_k(L) \le 2g - 3$.
- `hasStrictCliffordBound_projectiveLine`: positive witness showing $\mathbb{P}^1_k$ satisfies `HasStrictCliffordBound`.
- `not_hasStrictCliffordBound_hyperellipticSepticCurve_rat`: negative witness showing the genus-`3` hyperelliptic curve $y^2 = x^7 - 1$ over `ℚ` fails `HasStrictCliffordBound`.

**Literature-linked results**

- *theorem, close match* — Proves equivalent characterizations of the strict Clifford bound, the strict inequality 2 h^0 &lt;= deg(L) + 1 for 1 &lt;= deg(L) &lt;= 2g - 3, and positive/negative witnesses on P^1 and y^2 = x^7 - 1. (8 declarations; Arbarello, Cornalba, Griffiths & Harris 1985; Hartshorne 1977)

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


