# Calabi Yau

Area `PaperLib.AlgebraicGeometry.CalabiYau` of DeepMind's PaperLib: 13 modules, 622 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FacetBound` | 43 | Nill's Facet Bound Conjecture for Reflexive Polytopes |
| `Monodromy/PeriodOrbit` | 21 | Canonical Limiting Hodge Filtrations and Nilpotent-Orbit Period-Domain Bridge |
| `Monodromy/Symplectic` | 71 | Rank-4 Symplectic Monodromy, GGK Normal Forms, and Arithmetic Stabilizer Invariants |
| `PicardFuchs/EulerOperator` | 81 | General Euler Differential Operators, Principal Symbols, and Palindrome Duality |
| `PicardFuchs/MirrorMap` | 24 | Regularized Logarithmic Quintic Period and Canonical Mirror Map |
| `PicardFuchs/Operator` | 42 | The Euler Logarithmic Derivative and the Dwork Quintic Picard–Fuchs Operator |
| `PicardFuchs/Yukawa` | 48 | Yukawa Couplings, Gopakumar–Vafa Möbius Integrality, and the Candelas Mirror Match |
| `Quintic/FourfoldChart` | 53 | Algebraic Fourfold Class Hierarchy and Smooth Fermat Quintic Charts |
| `Quintic/HodgeWall` | 85 | Strict Calabi–Yau Threefold Hodge Diamonds, Quintic Mirrors, and Wall's Intersection Calculus |
| `ReflexivePolytope` | 103 | Reflexive Lattice Polytopes and Batyrev's Polar Duality |
| `TianTodorov/Defs` | 33 | Batalin--Vilkovisky Operators, Tian--Todorov Brackets, and Differential BV Algebras |
| `TianTodorov/PolyExtWitness` | 15 | Polynomial--Exterior Differential Batalin--Vilkovisky Witness |
| `TianTodorov/Unobstructedness` | 3 | Algebraic Bogomolov--Tian--Todorov Unobstructedness and Commuting Derivations |

### Nill's Facet Bound Conjecture for Reflexive Polytopes

`PaperLib.AlgebraicGeometry.CalabiYau.FacetBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/FacetBound.lean) · 43 public theorems · 8 definitions · 955 lines

Flags: states conjecture(s)

This module formalizes, under standard Lean axioms, Benjamin Nill's open facet-count conjecture for reflexive lattice polytopes (`RiemannHypothesis` pattern), together with polar vertex--facet count duality, unconditional verifications in dimensions `0, 1` and across canonical mirror families, conditional face-count bounds, and non-reflexive sharpness witnesses.

**Main definitions**

- `AlgebraicGeometry.NillFacetConjectureFor`, `AlgebraicGeometry.NillFacetConjectureAt`, `AlgebraicGeometry.NillFacetConjecture`: object-wise, fixed-dimension, and global formulations of Nill's `6 ^ (d / 2)` facet-count conjecture for reflexive polytopes.
- `AlgebraicGeometry.octVert`, `AlgebraicGeometry.octagonVertices`, `AlgebraicGeometry.octagonPolytope`: explicit origin-interior non-reflexive lattice octagon in `EuclideanSpace ℝ (Fin 2)` with at least `8` facets.

**Main results**

- `AlgebraicGeometry.IsLatticePolytope.isPolytope`, `AlgebraicGeometry.IsReflexivePolytope.isPolytope`, `AlgebraicGeometry.IsReflexivePolytope.affineDim_eq`, `AlgebraicGeometry.IsReflexivePolytope.card_facets_eq_faceCount`, `AlgebraicGeometry.card_facets_image_affineEquiv`, `AlgebraicGeometry.card_facets_image_linearIsometryEquiv`, `AlgebraicGeometry.IsReflexivePolytope.card_facets_eq_card_extremePoints_batyrevPolar`: full-dimensionality, `(d - 1)`-face correspondence, affine/isometric invariance, and polar vertex--facet count duality `N_fac(P) = |ext(P^\circ)|`.
- `AlgebraicGeometry.nillFacetConjectureFor_iff_faceCount`, `AlgebraicGeometry.batyrevPolar_image_linearIsometryEquiv`, `AlgebraicGeometry.isLatticePolytope_image_linearIsometryEquiv`, `AlgebraicGeometry.isReflexivePolytope_image_linearIsometryEquiv`, `AlgebraicGeometry.nillFacetConjectureFor_congr_linearIsometryEquiv`, `AlgebraicGeometry.nillFacetConjectureFor_neg`, `AlgebraicGeometry.NillFacetConjectureAt.bound_faceCount`, `AlgebraicGeometry.NillFacetConjecture.bound_faceCount`: lattice-isometry transport and conditional `(d - 1)`-face count bounds.
- `AlgebraicGeometry.nillFacetConjectureAt_zero`, `AlgebraicGeometry.IsReflexivePolytope.eq_hypercubePolytope_one`, `AlgebraicGeometry.nillFacetConjectureAt_one`, `AlgebraicGeometry.card_extremePoints_hypercubePolytope`, `AlgebraicGeometry.card_extremePoints_crossPolytope`, `AlgebraicGeometry.card_extremePoints_mirrorSimplexPolytope`, `AlgebraicGeometry.card_facets_hypercubePolytope`, `AlgebraicGeometry.nillFacetConjectureFor_hypercubePolytope`, `AlgebraicGeometry.card_facets_crossPolytope`, `AlgebraicGeometry.nillFacetConjectureFor_crossPolytope`, `AlgebraicGeometry.card_facets_fermatSimplexPolytope`, `AlgebraicGeometry.nillFacetConjectureFor_fermatSimplexPolytope`: unconditional `d = 0, 1` base cases (including classification `P = [-1, 1]` for `d = 1`) and exact extreme-point/facet counts across hypercube, cross-polytope, and Fermat/mirror simplex families.
- `AlgebraicGeometry.nillFacetConjectureFor_asymmetricIntervalPolytope`, `AlgebraicGeometry.two_smul_hypercubePolytope_isLatticePolytope`, `AlgebraicGeometry.zero_mem_interior_two_smul_hypercubePolytope`, `AlgebraicGeometry.not_isReflexivePolytope_two_smul_hypercubePolytope_two`, `AlgebraicGeometry.isLatticePolytope_octagonPolytope`, `AlgebraicGeometry.zero_mem_interior_octagonPolytope`, `AlgebraicGeometry.not_isReflexivePolytope_octagonPolytope`, `AlgebraicGeometry.eight_le_card_facets_octagonPolytope`: non-reflexive origin-interior lattice polytopes demonstrating sharpness of reflexivity.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Benjamin Nill's open 6^{d/2} facet-count bound conjecture for an individual d-dimensional reflexive lattice polytope. (1 declaration; Nill 2005; Batyrev 1993)
- *conjecture, exact match* — Formalizes Benjamin Nill's open 6^{d/2} facet-count bound conjecture in fixed dimension d. (1 declaration; Nill 2005; Batyrev 1993)
- *conjecture, exact match* — Formalizes Benjamin Nill's open facet-count conjecture asserting that every d-dimensional reflexive lattice polytope has at most 6^{d/2} facets. (1 declaration; Nill 2005; Batyrev 1993)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*; [Batyrev 1993](https://doi.org/10.48550/arxiv.alg-geom/9310003), *Dual Polyhedra and Mirror Symmetry for Calabi-Yau Hypersurfaces in Toric Varieties*; [Kreuzer & Skarke 2000](https://doi.org/10.4310/atmp.2000.v4.n6.a2), *Complete classification of reflexive polyhedra in four dimensions*


### Canonical Limiting Hodge Filtrations and Nilpotent-Orbit Period-Domain Bridge

`PaperLib.AlgebraicGeometry.CalabiYau.Monodromy.PeriodOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/Monodromy/PeriodOrbit.lean) · 21 public theorems · 11 definitions · 654 lines

Canonical Green–Griffiths–Kerr (GGK) limiting Hodge filtration period matrices, gauge normalization, twisted nilpotent-orbit pure weight-`3` Hodge structures, Hodge–Riemann polarization positivity for `3 * |π.im| < a ^ 2 * b * y ^ 3`, the bridge to `TauCeti.Hodge.PeriodDomain.Point` and `LinearMap.BilinForm.gradedWeilForm`, and positive/negative Calabi–Yau witnesses.

**Main declarations**

- `periodMatrix`, `normPeriodMatrix`, `normPeriodVec`, `scaledNormMonodromyExp_mul_periodMatrix`: unnormalized and normalized GGK limiting Hodge filtration period matrices and gauge cancellation.
- `cyLatticeToRational`, `cyLatticeToComplex`, `isBaseChange_cyLatticeToRational`, `isBaseChange_cyLatticeToComplex`, `nilpotentOrbitV3`, `nilpotentOrbitU2`, `nilpotentOrbitW2`, `nilpotentOrbitFiltration`, `nilpotentOrbitHodgeStructure`, `isPolarization_nilpotentOrbitHodgeStructure`, `hodgeNumber_nilpotentOrbitHodgeStructure`, `nilpotentOrbitPeriodPoint`: canonical lattice base changes, twisted filtration, and polarized period-domain point for `3 * |π.im| < a ^ 2 * b * y ^ 3`.
- `gradedWeilForm_neg_cySymplecticForm_eval`, `mirrorQuintic_isIntegralGGKTuple_and_isMUM`, `example_integralGGKTuple_and_periodPoint`, `not_isIntegralGGKTuple_one_one_zero_zero`, `not_isMUM_zero_and_not_sp_one`: graded Weil form bridge and positive/negative witnesses.

**Sources**: [Green, Griffiths & Kerr 2012](https://doi.org/10.23943/princeton/9780691154244.001.0001), *Mumford-Tate Groups and Domains*; [Carlson, Müller-Stach & Peters 2017](https://doi.org/10.1017/9781316995846), *Period Mappings and Period Domains*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*; [Kerr & Pearlstein 2016](https://doi.org/10.1215/00127094-3167059), *Boundary components of Mumford–Tate domains*


### Rank-4 Symplectic Monodromy, GGK Normal Forms, and Arithmetic Stabilizer Invariants

`PaperLib.AlgebraicGeometry.CalabiYau.Monodromy.Symplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/Monodromy/Symplectic.lean) · 71 public theorems · 16 definitions · 1,027 lines

Symplectic linear algebra, non-Jordan nilpotent classification in `sp(4, K)`, Green–Griffiths–Kerr (GGK) monodromy normal forms, exponentials, Deligne's monodromy weight filtration, and arithmetic `G_ℤ(W)`/`U_ℤ(W)` conjugation invariants for rank-`4` weight-`3` Calabi–Yau threefold degenerations.

**Main declarations**

- `cyBasisVec`, `cyWeightFiltration`, `cyWeightFiltration_def`, `cySymplecticMatrix`, `cySymplecticForm`, `isWeightOrthogonal_cySymplecticForm`: standard GGK symplectic basis, weight filtration, and alternating form.
- `IsSymplecticMatrix`, `symplecticInv`, `IsInSymplecticLieAlgebra`, `IsMUM`, `sq_eq_zero_of_cube_eq_zero_of_isInSymplecticLieAlgebra`, `nilpotent_symplectic_four_way_classification`: symplectic group, Lie algebra, and non-Jordan four-way nilpotent classification in `sp(4, K)`.
- `normMonodromyLog`, `scaledNormMonodromyExp`, `normMonodromyExp`, `isMonodromyWeightFiltration_normMonodromyLog`, `ggk_polarization_sign_identities`, `IsIntegralGGKTuple`, `gradedSignMatrix`, `PreservesCyWeightFiltration`, `IsInGGKGroup`, `IsInGGKUnipotent`, `existsUnique_factorization_of_isInGGKGroup`, `existsUnique_of_isInGGKUnipotent`, `ggk_conjugation_invariants_unipotent`, `ggk_conjugation_invariants_full`, `erratum_gradedSignMatrix_changes_e_mod`: GGK normal forms, unique sign–unipotent factorization, and conjugation invariants.

**Sources**: [Green, Griffiths & Kerr 2012](https://doi.org/10.23943/princeton/9780691154244.001.0001), *Mumford-Tate Groups and Domains*; [Carlson, Müller-Stach & Peters 2017](https://doi.org/10.1017/9781316995846), *Period Mappings and Period Domains*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*; [Kerr & Pearlstein 2016](https://doi.org/10.1215/00127094-3167059), *Boundary components of Mumford–Tate domains*


### General Euler Differential Operators, Principal Symbols, and Palindrome Duality

`PaperLib.AlgebraicGeometry.CalabiYau.PicardFuchs.EulerOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/PicardFuchs/EulerOperator.lean) · 81 public theorems · 7 definitions · 770 lines

General Euler-logarithmic differential operators `L = ∑_{k} z^k · P_k(θ)` on formal power series `R⟦X⟧` over a commutative ring `R`, represented canonically as `L : Polynomial (R[X])` whose `k`-th coefficient `L.coeff k : R[X]` acts via `Polynomial.aeval (PowerSeries.eulerTheta R)`.

**Main declarations**

- `PowerSeries.coeff_aeval_eulerTheta_ring`, `PowerSeries.map_aeval_eulerTheta`, `PowerSeries.eulerTheta_X_pow_mul`, `PowerSeries.aeval_eulerTheta_X_pow_mul`.
- `PowerSeries.eulerDiffOp`, `PowerSeries.eulerDiffOp_def`, `PowerSeries.eulerDiffOp_C`, `PowerSeries.eulerDiffOp_monomial`, `PowerSeries.eulerDiffOp_X_pow_mul`, `PowerSeries.eulerDiffOp_apply_X_pow_mul`, `PowerSeries.coeff_eulerDiffOp`, `PowerSeries.map_eulerDiffOp`.
- `PowerSeries.indicialPolyAtZero`, `PowerSeries.principalSymbol`, `PowerSeries.coeff_principalSymbol`, `PowerSeries.eval_principalSymbol`, `PowerSeries.quinticEulerPolyOp`, `PowerSeries.eulerDiffOp_quinticEulerPolyOp`, `PowerSeries.indicialPolyAtZero_quinticEulerPolyOp`, `PowerSeries.principalSymbol_quinticEulerPolyOp`, `PowerSeries.principalSymbol_quinticEulerPolyOp_eq_conifold`.
- `PowerSeries.eulerDualOp`, `PowerSeries.coeff_eulerDualOp_of_le`, `PowerSeries.coeff_eulerDualOp_of_lt`, `PowerSeries.natDegree_eulerDualOp_le`, `PowerSeries.eulerDualOp_eulerDualOp`, `PowerSeries.coeff_principalSymbol_eulerDualOp`, `PowerSeries.IsSelfDualEulerOp`, `PowerSeries.isSelfDualEulerOp_iff`, `PowerSeries.coeff_principalSymbol_eq_of_eulerDualOp_eq`.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Yui & Lewis 2003](https://doi.org/10.1090/fic/038), *Calabi-Yau Varieties and Mirror Symmetry*; [Morrison 1993](https://doi.org/10.1090/s0894-0347-1993-1179538-2), *Mirror symmetry and rational curves on quintic threefolds: a guide for mathematicians*; [Batyrev & van Straten 1995](https://doi.org/10.1007/bf02101841), *Generalized hypergeometric functions and rational curves on Calabi-Yau complete intersections in toric varieties*; [Almkvist & Zudilin 2004](https://doi.org/10.48550/arxiv.math/0402386), *Differential equations, mirror maps and zeta values*


### Regularized Logarithmic Quintic Period and Canonical Mirror Map

`PaperLib.AlgebraicGeometry.CalabiYau.PicardFuchs.MirrorMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/PicardFuchs/MirrorMap.lean) · 24 public theorems · 4 definitions · 344 lines

The regularized logarithmic Dwork quintic period tail `g₁(z) = ∑_{n ≥ 1} bₙ zⁿ` with `bₙ = 5 aₙ ∑_{k=n+1}^{5n} 1/k`, its inhomogeneous Picard–Fuchs differential equation, the normalized period ratio `g₁ / ϖ₀`, and the canonical mirror coordinate `q_mir(z) = z exp(g₁(z) / ϖ₀(z)) = z + 770 z² + 1014275 z³ + ⋯`.

**Main declarations**

- `AlgebraicGeometry.coeff_mul_three`, `AlgebraicGeometry.coeff_of_mul_eq`, `AlgebraicGeometry.coeff_subst_of_constantCoeff_zero`.
- `AlgebraicGeometry.quinticLogPeriodCoeff`, `AlgebraicGeometry.quinticLogPeriodCoeff_succ_rel`, `AlgebraicGeometry.quinticLogPeriodSeries`, `AlgebraicGeometry.quinticPicardFuchsOp_quinticLogPeriodSeries`.
- `AlgebraicGeometry.quinticMirrorRatio`, `AlgebraicGeometry.quinticMirrorCoord`, `AlgebraicGeometry.eulerTheta_quinticMirrorCoord`, `AlgebraicGeometry.coeff_zero_quinticMirrorCoord`, `AlgebraicGeometry.coeff_one_quinticMirrorCoord`, `AlgebraicGeometry.coeff_two_quinticMirrorCoord`, `AlgebraicGeometry.coeff_three_quinticMirrorCoord`.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Candelas, De La Ossa, Green & Parkes 1991](https://doi.org/10.1016/0550-3213(91)90292-6), *A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory*; [Morrison 1993](https://doi.org/10.1090/s0894-0347-1993-1179538-2), *Mirror symmetry and rational curves on quintic threefolds: a guide for mathematicians*; [Morrison 1998](https://doi.org/10.1090/amsip/009/07), *Picard-Fuchs equations and mirror maps for hypersurfaces*; [Batyrev & van Straten 1995](https://doi.org/10.1007/bf02101841), *Generalized hypergeometric functions and rational curves on Calabi-Yau complete intersections in toric varieties*


### The Euler Logarithmic Derivative and the Dwork Quintic Picard–Fuchs Operator

`PaperLib.AlgebraicGeometry.CalabiYau.PicardFuchs.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/PicardFuchs/Operator.lean) · 42 public theorems · 7 definitions · 443 lines

Mirror symmetry for smooth quintic Calabi–Yau threefolds in `ℙ⁴` begins with the Euler logarithmic derivative `θ = X · d/dX` on univariate formal power series `R⟦X⟧`, the Dwork quintic period multinomials `aₙ = (5 n)! / (n!)⁵`, the fundamental holomorphic period series `ϖ_{0,R}`, and the fourth-order Picard–Fuchs operator `ℒ_{PF,R} = θ⁴ - X · Q_PF(θ)` with maximal unipotent monodromy at `z = 0` and conifold discriminant `σ_PF(z) = 1 - 3125 z`.

**Main declarations**

- `PowerSeries.eulerTheta`, `PowerSeries.eulerTheta_mul`, `PowerSeries.coeff_pow_eulerTheta`, `PowerSeries.coeff_aeval_eulerTheta`, `PowerSeries.eulerTheta_X_mul_subst_exp`.
- `AlgebraicGeometry.quinticPeriodCoeff`, `AlgebraicGeometry.quinticPeriodCoeff_mul_factorial_pow`, `AlgebraicGeometry.factorial_pow_five_dvd`, `AlgebraicGeometry.quinticPeriodCoeff_eq_factorial_div`, `AlgebraicGeometry.quinticPeriodCoeff_succ_mul`, `AlgebraicGeometry.quinticPeriodSeries`, `AlgebraicGeometry.isUnit_quinticPeriodSeries`.
- `AlgebraicGeometry.quinticPicardFuchsPoly`, `AlgebraicGeometry.quinticIndicialPoly`, `AlgebraicGeometry.quinticConifoldPoly`, `AlgebraicGeometry.quinticPicardFuchsOp`, `AlgebraicGeometry.quinticPicardFuchsOp_quinticPeriodSeries`, `AlgebraicGeometry.quinticPicardFuchsOp_eq_zero_iff`, `AlgebraicGeometry.quinticPicardFuchsOp_X_ne_zero`.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Yui & Lewis 2003](https://doi.org/10.1090/fic/038), *Calabi-Yau Varieties and Mirror Symmetry*; [Dwork 1962](https://doi.org/10.1007/bf02684275), *On the zeta function of a hypersurface*; [Candelas, De La Ossa, Green & Parkes 1991](https://doi.org/10.1016/0550-3213(91)90292-6), *A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory*; [Morrison 1993](https://doi.org/10.1090/s0894-0347-1993-1179538-2), *Mirror symmetry and rational curves on quintic threefolds: a guide for mathematicians*; [Batyrev & van Straten 1995](https://doi.org/10.1007/bf02101841), *Generalized hypergeometric functions and rational curves on Calabi-Yau complete intersections in toric varieties*


### Yukawa Couplings, Gopakumar–Vafa Möbius Integrality, and the Candelas Mirror Match

`PaperLib.AlgebraicGeometry.CalabiYau.PicardFuchs.Yukawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/PicardFuchs/Yukawa.lean) · 48 public theorems · 13 definitions · 656 lines

Flags: 3 formalization caveats

A-model instanton prepotentials `F_inst(N)`, Yukawa coupling power series `Y(κ, N) = κ + θ³(F_inst(N))`, the `A`-linear Möbius equivalence `gopakumarVafaLinearEquiv` between genus-`0` Gopakumar–Vafa BPS counts and Gromov–Witten invariants, the formal Lambert multiple-cover formula, and the Candelas–de la Ossa–Green–Parkes mirror Yukawa match for the Dwork quintic threefold recovering `n₁ = 2875` lines and `n₂ = 609250` conics.

**Main declarations**

- `AlgebraicGeometry.instantonPrepotential`, `AlgebraicGeometry.yukawaSeries`, `AlgebraicGeometry.gopakumarVafaToGW`, `AlgebraicGeometry.gwToGopakumarVafa`, `AlgebraicGeometry.gopakumarVafaLinearEquiv`, `AlgebraicGeometry.gopakumarVafaLinearEquiv_toLinearMap_ne_id`, `AlgebraicGeometry.gopakumarVafaToGW_ne_id`, `AlgebraicGeometry.coeff_yukawaSeries_gopakumarVafaToGW`, `AlgebraicGeometry.coeff_yukawaSeries_gopakumarVafaToGW_eq_lambert`, `AlgebraicGeometry.mem_intRange_coeff_yukawaSeries_gopakumarVafaToGW`.
- `AlgebraicGeometry.quinticBYukawa`, `AlgebraicGeometry.quinticMirrorInv`, `AlgebraicGeometry.quinticMirrorYukawa`, `AlgebraicGeometry.quinticGromovWittenSeq`, `AlgebraicGeometry.quinticGopakumarVafaSeq`, `AlgebraicGeometry.quinticGopakumarVafaSeq_one`, `AlgebraicGeometry.quinticGopakumarVafaSeq_two`.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Yui & Lewis 2003](https://doi.org/10.1090/fic/038), *Calabi-Yau Varieties and Mirror Symmetry*; [Candelas, De La Ossa, Green & Parkes 1991](https://doi.org/10.1016/0550-3213(91)90292-6), *A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory*; [Gopakumar & Vafa 1998](https://openalex.org/W1903231446), *M-Theory and Topological Strings, 1*; [Aspinwall & Morrison 1993](https://doi.org/10.1007/bf02096768), *Topological field theory and rational curves*; [Kontsevich 1995](https://doi.org/10.1007/978-1-4612-4264-2_12), *Enumeration of Rational Curves Via Torus Actions*; [Lian, Liu & Yau 1997](https://doi.org/10.4310/ajm.1997.v1.n4.a5), *Mirror principle I*


### Algebraic Fourfold Class Hierarchy and Smooth Fermat Quintic Charts

`PaperLib.AlgebraicGeometry.CalabiYau.Quintic.FourfoldChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/Quintic/FourfoldChart.lean) · 53 public theorems · 13 definitions · 686 lines

This module develops the scheme-theoretic fourfold hierarchy and smooth affine Fermat quintic hypersurface charts over commutative rings and fields:

1. **Algebraic fourfold class hierarchy and structural invariants**: we introduce `Scheme.IsFourfoldOver` and its smooth, proper, and projective refinements over a field `K`, establish Noetherianity, nontriviality, specialization coheight bounds, relative dimension-`4` smoothness, regularity, and isomorphism invariance over `Spec K`.
2. **Standard fourfold models and exclusions**: we define `affineFourSpace` (`𝔸⁴_K`) and `projectiveFourSpace` (`ℙ⁴_K`), prove that `ℙ⁴_K` is a smooth projective fourfold while `𝔸⁴_K` is a smooth non-proper fourfold, and rule out `Spec K` and `ℙⁿ_K` (`n ≠ 4`) by Krull dimension.
3. **Smooth affine Fermat quintic hypersurface charts**: we define `fermatQuinticHomogPoly`, `fermatQuinticChartPoly`, `fermatQuinticChartRing`, `fermatQuinticChartScheme`, and `fermatQuinticChartToSpec`, prove the polynomial Euler identity, Jacobian unit-ideal generation, and relative-dimension-`3` smoothness of `fermatQuinticChartToSpec R` whenever `IsUnit (5 : R)` (together with characteristic-`5` Jacobian vanishing and the `[Nontrivial]` Jacobian proper-ideal sharpness witness).

**Main declarations**

- `AlgebraicGeometry.Scheme.IsFourfoldOver`, `AlgebraicGeometry.Scheme.IsSmoothFourfoldOver`, `AlgebraicGeometry.Scheme.IsProperFourfoldOver`, `AlgebraicGeometry.Scheme.IsSmoothProperFourfoldOver`, `AlgebraicGeometry.Scheme.IsProjectiveFourfoldOver`, `AlgebraicGeometry.Scheme.IsSmoothProjectiveFourfoldOver`, `AlgebraicGeometry.affineFourSpace`, `AlgebraicGeometry.projectiveFourSpace`, `AlgebraicGeometry.fermatQuinticHomogPoly`, `AlgebraicGeometry.fermatQuinticChartPoly`, `AlgebraicGeometry.fermatQuinticChartRing`, `AlgebraicGeometry.fermatQuinticChartScheme`, `AlgebraicGeometry.fermatQuinticChartToSpec`, `AlgebraicGeometry.smoothOfRelativeDimension_fermatQuinticChartToSpec`, `AlgebraicGeometry.span_insert_pderiv_fermatQuinticChartPoly_ne_top_of_five_eq_zero`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Griffiths 1969](https://doi.org/10.2307/1970746), *On the Periods of Certain Rational Integrals: I*; [Candelas, De La Ossa, Green & Parkes 1991](https://doi.org/10.1016/0550-3213(91)90292-6), *A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory*; [Dwork 1962](https://doi.org/10.1007/bf02684275), *On the zeta function of a hypersurface*; [Yau 1978](https://doi.org/10.1002/cpa.3160310304), *On the ricci curvature of a compact kähler manifold and the complex monge‐ampére equation, I*


### Strict Calabi–Yau Threefold Hodge Diamonds, Quintic Mirrors, and Wall's Intersection Calculus

`PaperLib.AlgebraicGeometry.CalabiYau.Quintic.HodgeWall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/Quintic/HodgeWall.lean) · 85 public theorems · 14 definitions · 673 lines

This module develops the Hodge-theoretic and arithmetic intersection-theoretic infrastructure for strict Calabi–Yau threefolds and smooth quintic/mirror quintic threefolds:

1. **Strict Calabi–Yau threefold Hodge diamonds, mirror exchange, and weight-`3` Hodge types**: for Hodge parameters `h11, h21 : ℕ`, we define `calabiYauThreefoldHodgeDiamond`, prove Hodge conjugation, Serre duality, and `90°` mirror rotation, package `calabiYauWeightThreeNumbers` as `calabiYauWeightThreeHodgeType` of total dimension `2 + 2 * h21`, compute all Betti numbers `b_0, …, b_6` with Poincaré duality, prove `χ_𝒪 = 0` alongside `e = 2 * ((h11 : ℤ) - (h21 : ℤ))`, mirror negation, and rigid nonnegativity, and record the Hodge invariants of `quinticHodgeDiamond` and `mirrorQuinticHodgeDiamond`.
2. **Wall's Calabi–Yau intersection calculus**: on canonical Mathlib linear maps `C : L →ₗ[ℤ] L →ₗ[ℤ] L →ₗ[ℤ] ℤ` and `c2 : L →ₗ[ℤ] ℤ` over an additive commutative group `L`, we define `IsWallCalabiYauIntersection`, `calabiYauCubicForm`, and `calabiYauRiemannRochEuler`, prove six-fold polarization, `2 ∣ c2 x`, oddness, and unique integer liftability, and exhibit nontrivial positive and negative witnesses on `ℤ`.

**Main declarations**

- `AlgebraicGeometry.calabiYauThreefoldHodgeDiamond`, `AlgebraicGeometry.calabiYauThreefoldHodgeDiamond_symm`, `AlgebraicGeometry.calabiYauThreefoldHodgeDiamond_serre_duality`, `AlgebraicGeometry.calabiYauThreefoldHodgeDiamond_mirror`, `AlgebraicGeometry.calabiYauWeightThreeNumbers`, `AlgebraicGeometry.calabiYauWeightThreeHodgeType`, `AlgebraicGeometry.isEffective_calabiYauWeightThreeHodgeType_apply`, `AlgebraicGeometry.finsum_calabiYauWeightThreeNumbers`, `AlgebraicGeometry.calabiYauThreefoldBetti`, `AlgebraicGeometry.calabiYauHolomorphicEulerChar`, `AlgebraicGeometry.calabiYauTopologicalEulerChar`, `AlgebraicGeometry.quinticHodgeDiamond`, `AlgebraicGeometry.mirrorQuinticHodgeDiamond`.
- `AlgebraicGeometry.IsWallCalabiYauIntersection`, `AlgebraicGeometry.calabiYauCubicForm`, `AlgebraicGeometry.calabiYauRiemannRochEuler`, `AlgebraicGeometry.six_mul_eq_calabiYauCubicForm_polarization`, `AlgebraicGeometry.IsWallCalabiYauIntersection.two_dvd_c2`, `AlgebraicGeometry.IsWallCalabiYauIntersection.existsUnique_int_eq_calabiYauRiemannRochEuler`, `AlgebraicGeometry.quinticTripleForm`, `AlgebraicGeometry.quinticSecondChern`, `AlgebraicGeometry.isWallCalabiYauIntersection_quintic`, `AlgebraicGeometry.unitTripleForm`, `AlgebraicGeometry.not_isWallCalabiYauIntersection_unit`.

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Gross, Joyce & Huybrechts 2003](https://doi.org/10.1007/978-3-642-19004-9), *Calabi-Yau Manifolds and Related Geometries*; [Wall 1966](https://doi.org/10.1007/bf01389738), *Classification problems in differential topology. V*; [Candelas, De La Ossa, Green & Parkes 1991](https://doi.org/10.1016/0550-3213(91)90292-6), *A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory*; [Greene & Plesser 1990](https://doi.org/10.1016/0550-3213(90)90622-k), *Duality in Calabi-Yau moduli space*; [Griffiths 1969](https://doi.org/10.2307/1970746), *On the Periods of Certain Rational Integrals: I*


### Reflexive Lattice Polytopes and Batyrev's Polar Duality

`PaperLib.AlgebraicGeometry.CalabiYau.ReflexivePolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/ReflexivePolytope.lean) · 103 public theorems · 18 definitions · 981 lines

This module develops the convex-geometric and arithmetic theory of integral lattice polytopes, Batyrev's one-sided lower polar duality, interior lattice point uniqueness, involutive reflexive duality, and canonical mirror-symmetric reflexive polytope families in `n`-dimensional Euclidean space `EuclideanSpace ℝ (Fin n)` on top of `Mathlib` and `PaperLib.Geometry.Convex.Polar`:

1. **Batyrev One-Sided Lower Polarity** (`batyrevPolar`): bridges to `InnerProductSpace.oneSidedPolar`, origin membership, convexity, closedness, antitonicity, boundedness/interior duality, and complete-space bipolarity.
2. **Lattice Polytopes and Reflexive Duality** (`intToEuclidean`, `latticePolytope`, `IsLatticePolytope`, `IsReflexivePolytope`): compactness, vertex reduction of Batyrev polars, involutivity of reflexivity, and uniqueness of `0` as the sole interior lattice point.
3. **Canonical Mirror Families and Non-Reflexive Witness**: `n`-dimensional hypercube/cross-polytope and projective Fermat/mirror simplex reflexive pairs (with `n = 4` quintic specializations) and the dimension-`1` non-reflexive interval `asymmetricIntervalPolytope = [-1, 2]`.

**Main declarations**

- `AlgebraicGeometry.batyrevPolar`, `batyrevPolar_eq_neg_oneSidedPolar`, `batyrevPolar_eq_oneSidedPolar_neg`, `zero_mem_interior_batyrevPolar_of_isBounded`, `batyrevPolar_batyrevPolar_of_isClosed_of_convex`.
- `AlgebraicGeometry.intToEuclidean`, `inner_intToEuclidean`, `latticePolytope`, `IsLatticePolytope`, `batyrevPolar_latticePolytope`, `IsReflexivePolytope`.
- `IsReflexivePolytope.batyrevPolar_batyrevPolar`, `IsReflexivePolytope.batyrevPolar`, `IsReflexivePolytope.intToEuclidean_mem_interior_iff`, `IsReflexivePolytope.interior_inter_range_intToEuclidean`.
- `hypercubeVertices`, `hypercubePolytope`, `crossPolytopeIntVertices`, `crossPolytope`, `batyrevPolar_crossPolytope`, `batyrevPolar_hypercubePolytope`, `isReflexivePolytope_hypercubePolytope`, `isReflexivePolytope_crossPolytope`.
- `fermatSimplexVertices`, `fermatSimplexPolytope`, `mirrorSimplexVertices`, `mirrorSimplexPolytope`, `batyrevPolar_fermatSimplexPolytope`, `batyrevPolar_mirrorSimplexPolytope`, `isReflexivePolytope_fermatSimplexPolytope`, `isReflexivePolytope_mirrorSimplexPolytope`, `quinticNewtonPolytope`, `quinticMirrorPolytope`.
- `asymmetricIntervalVertices`, `asymmetricIntervalPolytope`, `batyrevPolar_asymmetricIntervalPolytope`, `not_isReflexivePolytope_asymmetricIntervalPolytope`.

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Batyrev 1993](https://doi.org/10.48550/arxiv.alg-geom/9310003), *Dual Polyhedra and Mirror Symmetry for Calabi-Yau Hypersurfaces in Toric Varieties*; [Kreuzer & Skarke 2000](https://doi.org/10.4310/atmp.2000.v4.n6.a2), *Complete classification of reflexive polyhedra in four dimensions*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*


### Batalin--Vilkovisky Operators, Tian--Todorov Brackets, and Differential BV Algebras

`PaperLib.AlgebraicGeometry.CalabiYau.TianTodorov.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/TianTodorov/Defs.lean) · 33 public theorems · 5 definitions · 524 lines

This module introduces the algebraic foundations of Batalin--Vilkovisky (BV) operators, the Tian--Todorov bracket, differential Batalin--Vilkovisky (dBV) algebras, the degree-`4` `d Δ`-condition, and formal Maurer--Cartan deformations over arbitrary commutative rings, and proves the core Tian--Todorov identities:

1. **Tian--Todorov bracket, BV operators, dBV algebras, and formal Maurer--Cartan deformations**: `TauCeti.tianTodorovBracket`, `TauCeti.IsBVOperator`, `TauCeti.IsDiffBVAlgebra`, `TauCeti.HasDegreeFourDDelta`, and `TauCeti.IsFormalBTTDeformation`.
2. **Tian--Todorov identities, derivations over the bracket, and shifted graded Jacobi**: homogeneous bidegree `i + j - 1`, shifted Koszul skew-symmetry, degree-`2` symmetry, the Tian--Todorov formula `{α, β}_Δ = Δ (α * β)` on divergence-free degree-`2` classes, derivation compatibility of `Δ` and `d`, the shifted graded Jacobi identity, and the degree-`2` cyclic Jacobi identity.

**Main declarations**

- `TauCeti.tianTodorovBracket`, `TauCeti.tianTodorovBracket_def`, `TauCeti.tianTodorovBracket_apply`, `TauCeti.tianTodorovBracket_apply_of_mem`.
- `TauCeti.IsBVOperator`, `TauCeti.isBVOperator_def`, `TauCeti.isBVOperator_iff`, `TauCeti.IsDiffBVAlgebra`, `TauCeti.isDiffBVAlgebra_def`, `TauCeti.isDiffBVAlgebra_iff`, `TauCeti.HasDegreeFourDDelta`, `TauCeti.hasDegreeFourDDelta_def`, `TauCeti.hasDegreeFourDDelta_iff`, `TauCeti.IsFormalBTTDeformation`, `TauCeti.isFormalBTTDeformation_def`, `TauCeti.isFormalBTTDeformation_iff`.
- `TauCeti.IsBVOperator.tianTodorovBracket_mem`, `TauCeti.IsBVOperator.tianTodorovBracket_skew`, `TauCeti.tianTodorovBracket_comm_of_mem_two`, `TauCeti.tianTodorovBracket_eq_map_mul_of_mem_two`, `TauCeti.IsBVOperator.map_tianTodorovBracket_eq_zero_of_mem_two`, `TauCeti.tianTodorovBracket_eq_zero_of_isGradedDerivation`, `TauCeti.IsBVOperator.map_tianTodorovBracket`, `TauCeti.IsDiffBVAlgebra.map_d_tianTodorovBracket`, `TauCeti.IsBVOperator.tianTodorovBracket_jacobi`, `TauCeti.IsBVOperator.cyclic_jacobi_of_mem_two`.

**Sources**: [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Batalin & Vilkovisky 1984](https://doi.org/10.1007/978-1-4613-2701-1_28), *Gauge Algebra and Quantization*; [Tian 1987](https://doi.org/10.1142/9789812798411_0029), *Smoothness of the Universal Deformation Space of Compact Calabi-Yau Manifolds and Its Peterson-Weil Metric*; [Todorov 1989](https://doi.org/10.1007/bf02125128), *The Weil-Petersson geometry of the moduli space of SU(n ≥ 3) (Calabi-Yau) manifolds I*; [Lian & Zuckerman 1993](https://openalex.org/W3105835956), *New perspectives on the BRST-algebraic structure of string theory*


### Polynomial--Exterior Differential Batalin--Vilkovisky Witness

`PaperLib.AlgebraicGeometry.CalabiYau.TianTodorov.PolyExtWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/TianTodorov/PolyExtWitness.lean) · 15 public theorems · 7 definitions · 515 lines

This module constructs an explicit differential Batalin--Vilkovisky (dBV) algebra over an arbitrary commutative ring `R`, together with non-vacuity and separation witnesses (reusing the canonical Koszul graded-commutativity instance `TauCeti.instIsGradedCommutativeExteriorIntegerGrading` from `PaperLib.Algebra.TransposedPoisson.Graded`):

- **Explicit polynomial--exterior dBV witness**: on `R[X] ᵍ⊗[R] ⋀_R(θ₀, θ₁, θ₂)` (`PolyExtBV R`), the operators `d = θ₂ ∂/∂X` (`polyExtBVDiff R`) and `Δ = (∂/∂X) ι_{θ₀}` (`polyExtBVOp R`) form a dBV algebra (`isDiffBVAlgebra_polyExtBV`) satisfying `HasDegreeFourDDelta` (`hasDegreeFourDDelta_polyExtBV`).
- **Non-vacuity and separation witnesses**: when `[Nontrivial R]`, `{X θ₁, θ₀ θ₂}_Δ = θ₁ θ₂ ≠ 0`, `θ₀ θ₂` is a nonzero divergence-free degree-`2` `d`-cocycle, `X θ₀ θ₁` violates both `Δ = 0` and `d = 0`, and `LinearMap.id` on `PolyExtBV R` fails `IsBVOperator`.

**Main declarations**

- `TauCeti.PolyExtBV`, `TauCeti.polyExtBVGrading`, `TauCeti.polyExtDerivX`, `TauCeti.polyExtDerivX_def`, `TauCeti.polyExtDerivX_tmul`, `TauCeti.polyExtContract0`, `TauCeti.polyExtContract0_def`, `TauCeti.polyExtContract0_tmul`, `TauCeti.polyExtBVDiff`, `TauCeti.polyExtBVDiff_def`, `TauCeti.polyExtBVDiff_tmul`, `TauCeti.polyExtBVOp`, `TauCeti.polyExtBVOp_def`, `TauCeti.polyExtBVOp_tmul`.
- `TauCeti.isDiffBVAlgebra_polyExtBV`, `TauCeti.hasDegreeFourDDelta_polyExtBV`, `TauCeti.polyExtBV_tianTodorovBracket_witness`, `TauCeti.polyExtBV_cocycle_theta0_theta2`, `TauCeti.polyExtBV_exists_isFormalBTTDeformation`, `TauCeti.polyExtBV_non_cocycle_X_theta0_theta1`, `TauCeti.exists_nontrivial_not_isBVOperator`.

**Sources**: [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Tian 1987](https://doi.org/10.1142/9789812798411_0029), *Smoothness of the Universal Deformation Space of Compact Calabi-Yau Manifolds and Its Peterson-Weil Metric*; [Todorov 1989](https://doi.org/10.1007/bf02125128), *The Weil-Petersson geometry of the moduli space of SU(n ≥ 3) (Calabi-Yau) manifolds I*; [Barannikov & Kontsevich 1998](https://doi.org/10.1155/s1073792898000166), *Frobenius Manifolds and Formality of Lie Algebras of Polyvector Fields*; [Lian & Zuckerman 1993](https://openalex.org/W3105835956), *New perspectives on the BRST-algebraic structure of string theory*


### Algebraic Bogomolov--Tian--Todorov Unobstructedness and Commuting Derivations

`PaperLib.AlgebraicGeometry.CalabiYau.TianTodorov.Unobstructedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CalabiYau/TianTodorov/Unobstructedness.lean) · 3 public theorems · 0 definitions · 350 lines

This module proves the algebraic Bogomolov--Tian--Todorov unobstructedness theorem for differential Batalin--Vilkovisky (dBV) algebras satisfying the degree-`4` `d Δ`-condition over commutative rings where `2` and `3` (equivalently `6`) are invertible, together with the construction of BV operators as compositions of commuting degree-`0` and square-zero degree-`(-1)` graded derivations. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `TauCeti.IsDiffBVAlgebra.exists_isFormalBTTDeformation`: every divergence-free degree-`2` `d`-cocycle `γ₁ ∈ 𝒜 2` in a dBV algebra satisfying `TauCeti.HasDegreeFourDDelta` over a commutative ring with `[Invertible (2 : R)]` and `IsUnit (3 : R)` extends recursively to an all-order formal Maurer--Cartan deformation `TauCeti.IsFormalBTTDeformation`.
- `TauCeti.IsDiffBVAlgebra.exists_isFormalBTTDeformation_of_isUnit_six`: equivalent form assuming `IsUnit (6 : R)`.
- `TauCeti.isBVOperator_comp_of_comm`: the composition `D₀ ∘ₗ D₁` of a degree-`0` graded derivation `D₀` and a commuting square-zero degree-`(-1)` graded derivation `D₁` on a Koszul graded-commutative algebra is a BV operator.

**Sources**: [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Gross, Joyce & Huybrechts 2003](https://doi.org/10.1007/978-3-642-19004-9), *Calabi-Yau Manifolds and Related Geometries*; [Bogomolov 1978](https://openalex.org/W2619685300), *Hamiltonian Kählerian manifolds*; [Tian 1987](https://doi.org/10.1142/9789812798411_0029), *Smoothness of the Universal Deformation Space of Compact Calabi-Yau Manifolds and Its Peterson-Weil Metric*; [Todorov 1989](https://doi.org/10.1007/bf02125128), *The Weil-Petersson geometry of the moduli space of SU(n ≥ 3) (Calabi-Yau) manifolds I*; [Barannikov & Kontsevich 1998](https://doi.org/10.1155/s1073792898000166), *Frobenius Manifolds and Formality of Lie Algebras of Polyvector Fields*; [Kawamata 1992](https://openalex.org/W2282934430), *Unobstructed deformations-a remark on a paper of Z. Ran, Correction*; [Goldman & Millson 1988](https://doi.org/10.1007/bf02699127), *The deformation theory of representations of fundamental groups of compact Kähler manifolds*


