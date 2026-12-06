# K3 Degeneration

Area `PaperLib.AlgebraicGeometry.K3Degeneration` of DeepMind's PaperLib: 3 modules, 247 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KulikovLattice` | 83 | Kulikov Degeneration Types, Triple Point Formula, Blown-Up Ruled Lattices, and $A_n$ Chains |
| `SlcSingularity` | 75 | Semi Log Canonical Surface Singularities and Normal-Form Equations |
| `WeightedModel` | 89 | Weighted Projective Models of Degree-2 K3 Surfaces and Degenerations |

### Kulikov Degeneration Types, Triple Point Formula, Blown-Up Ruled Lattices, and $A_n$ Chains

`PaperLib.AlgebraicGeometry.K3Degeneration.KulikovLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Degeneration/KulikovLattice.lean) · 83 public theorems · 15 definitions · 806 lines

Lattice-theoretic and combinatorial foundations for semistable Kulikov degenerations of K3 surfaces:

1. **Kulikov classification by monodromy nilpotency**: `KulikovType`, `HasMonodromyNilpotencyIndex`, unique trichotomy for $N^3 = 0$, and nilpotent Jordan witnesses on $\mathrm{Fin}\,3 \to R$ over any nontrivial semiring $R$.
2. **Double curves, triple point formula, and $(*)$-curves**: `DoubleCurveKind`, `SatisfiesTriplePointFormula` ($d_1 + d_2 + t = 0$), `IsStarCurveSelfInt` ($d_1 + d_2 = -2$), and invariance under `elementaryModificationSelfInt` $(d_1, d_2) \mapsto (d_1 + 1, d_2 - 1)$.
3. **Blown-up ruled surface intersection lattices**: `blownUpRuledForm` as the orthogonal product of `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm` and $-\sum_{i=1}^b x_i y_i$; section, fibre, exceptional, and elliptic/rational canonical classes ($K_V^2 = -b$, $K_V^2 = 8 - b$); Castelnuovo $(-1)$-curves; disjoint anticanonical section bounds; `HasHodgeIndexAt` and orthogonal nonpositivity; and the quadratic fibre-degree bound.
4. **$A_n$ chain intersection matrices**: `chainAIntersectionMatrix` ($n \times n$ over $\mathbb{Q}$), its sum-of-squares identity, global negative definiteness (`Matrix.IsNegDefOn`), invertibility, and entrywise strict negativity of the inverse.

**Main declarations**

- `KulikovType`, `HasMonodromyNilpotencyIndex`, `existsUnique_kulikovType_of_pow_three_eq_zero`.
- `DoubleCurveKind`, `SatisfiesTriplePointFormula`, `IsStarCurveSelfInt`, `isStarCurveSelfInt_iff_satisfiesTriplePointFormula_two`, `elementaryModificationSelfInt`, `satisfiesTriplePointFormula_elementaryModificationSelfInt_iff`.
- `blownUpRuledForm`, `blownUpSectionClass`, `blownUpFibreClass`, `blownUpExcepClass`, `ellipticRuledCanonical`, `rationalRuledCanonical`, `blownUpRuledForm_ellipticCanonical_self`, `blownUpRuledForm_rationalCanonical_self`, `blownUpRuledForm_disjoint_anticanonical_sections`, `blownUpRuledForm_hasHodgeIndexAt`, `selfInt_nonpos_of_hasHodgeIndexAt_of_orth`, `blownUpRuledForm_effective_fibre_bound`.
- `chainAIntersectionMatrix`, `neg_finsuppBilin_chainAIntersectionMatrix_self`, `isNegDefOn_chainAIntersectionMatrix`, `inv_chainAIntersectionMatrix_apply_neg`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Degeneration.KulikovLattice` covering semistable Kulikov degeneration types of K3 surfaces by monodromy nilpotency index, triple-point arithmetic, blown-up ruled surface lattices, and negative-definite A_n chains. (83 declarations; Kulikov 1977; Persson & Pinkham 1981; Friedman & Scattone 1986)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kulikov 1977](https://doi.org/10.1070/im1977v011n05abeh001753), *Degenerations of K3 Surfaces and Enriques Surfaces*; [Persson & Pinkham 1981](https://doi.org/10.2307/1971133), *Degeneration of Surfaces with Trivial Canonical Bundle*; [Friedman & Scattone 1986](https://doi.org/10.1007/bf01388751), *Type III degenerations of K3 surfaces*


### Semi Log Canonical Surface Singularities and Normal-Form Equations

`PaperLib.AlgebraicGeometry.K3Degeneration.SlcSingularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Degeneration/SlcSingularity.lean) · 75 public theorems · 17 definitions · 722 lines

Normal-form hypersurface equations in three variables, exact formal Jacobian singular loci via `MvPolynomial.IsSingularAt`, Arnold cusp index arithmetic, and canonical taxonomies for Gorenstein semi log canonical (slc) surface singularities:

1. **Normal-form hypersurface equations (`AlgebraicGeometry.K3Degeneration`)**: `doubleCurvePoly` ($x y$), `triplePointPoly` ($x y z$), `pinchPointPoly` ($x^2 - y^2 z$), `e6TildePoly` ($x^3 + y^3 + z^3 + \lambda x y z$), `e7TildePoly` ($z^2 - x y (x - y)(x - \lambda y)$), `e8TildePoly` ($z^2 - y (y - x^2)(y - \lambda x^2)$), `cuspPoly` ($x^p + y^q + z^r + x y z$), `degenerateCuspPoly` ($x^p + y^q + x y z$), and `doubleCuspPoly` ($x^p + x y z$).
2. **Exact Jacobian singularity loci (`MvPolynomial.IsSingularAt`)**: exact singular loci of `doubleCurvePoly`, `triplePointPoly`, `pinchPointPoly` (`2 ≠ 0`), isolated origin singularity of `e6TildePoly` (`3 ≠ 0`, `lam ^ 3 + 27 ≠ 0`), `e7TildePoly` (`2 ≠ 0`, `lam ≠ 0`, `lam ≠ 1`), and `e8TildePoly` (`2 ≠ 0`, `lam ≠ 0`, `lam ≠ 1`), sharpness at `lam = 0` (`isSingularAt_e8TildePoly_zero_param_xAxis`), and origin/axis singular loci of `cuspPoly`, `degenerateCuspPoly`, and `doubleCuspPoly`.
3. **Cusp index arithmetic (`IsCuspIndex`)**: exact equivalence between `q * r + p * r + p * q < p * q * r` (for $p, q, r \ge 2$) and $1/p + 1/q + 1/r < 1$ over $\mathbb{Q}$, with positive witnesses $(2,3,7), (2,4,5), (3,3,4)$ and boundary parabolic negative witnesses $(2,3,6), (2,4,4), (3,3,3)$.
4. **Canonical taxonomies (`SimpleEllipticType`, `SlcSingularityType`)**: `SimpleEllipticType` (`e6Tilde`, `e7Tilde`, `e8Tilde`) with `degree` (`3, 2, 1`) and `simpleEllipticPoly`, and `SlcSingularityType` (smooth, normal crossings, triple point, pinch point, Du Val via `TauCeti.AffineDynkinType`, simple elliptic, cusp, degenerate cusp, elliptic Gorenstein) with `IsIsolated`, `IsLogCanonical`, `IsNormal`, and non-vacuity witnesses.

**Main declarations**

- `doubleCurvePoly`, `triplePointPoly`, `pinchPointPoly`, `e6TildePoly`, `e7TildePoly`, `e8TildePoly`, `cuspPoly`, `degenerateCuspPoly`, `doubleCuspPoly`.
- `isSingularAt_doubleCurvePoly_iff`, `isSingularAt_triplePointPoly_iff`, `isSingularAt_pinchPointPoly_iff`, `isSingularAt_e6TildePoly_zero`, `isSingularAt_e6TildePoly_iff_eq_zero`, `isSingularAt_e7TildePoly_iff_eq_zero`, `isSingularAt_e8TildePoly_iff_eq_zero`, `isSingularAt_e8TildePoly_zero_param_xAxis`, `isSingularAt_cuspPoly_zero`, `isSingularAt_degenerateCuspPoly_zAxis`, `isSingularAt_doubleCuspPoly_axes`.
- `IsCuspIndex`, `isCuspIndex_iff_rat_sum_lt_one`, `isCuspIndex_witnesses`, `not_isCuspIndex_parabolic`.
- `SimpleEllipticType`, `SimpleEllipticType.degree`, `SimpleEllipticType.simpleEllipticPoly`, `SlcSingularityType`, `SlcSingularityType.IsIsolated`, `SlcSingularityType.IsLogCanonical`, `SlcSingularityType.IsNormal`, `exists_nontrivial_slcSingularity_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Degeneration.SlcSingularity` covering three-variable normal-form hypersurface equations, Jacobian singular loci, Arnold cusp indices, and Gorenstein semi log canonical surface singularities. (75 declarations; Kollár & Shepherd-Barron 1988; Kollár & Kovács 2013)

**Sources**: [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Shepherd-Barron 1988](https://doi.org/10.1007/bf01389370), *Threefolds and deformations of surface singularities*


### Weighted Projective Models of Degree-2 K3 Surfaces and Degenerations

`PaperLib.AlgebraicGeometry.K3Degeneration.WeightedModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Degeneration/WeightedModel.lean) · 89 public theorems · 17 definitions · 863 lines

Weighted projective ambient spaces, defining equations, covering involutions, Hilbert function identities, and double-curve restrictions for hyperelliptic and unigonal degree-$2$ K3 surfaces:

- **Weighted projective spaces (`\label{def:k3deg-weighted-proj}`)**: $\mathbb{P}(1, 1, 1, 3)$ and $\mathbb{P}(1, 1, 1, 2, 3)$ via `AlgebraicGeometry.Proj` of weighted homogeneous submodules.
- **Hyperelliptic & unigonal models (`\label{prop:k3deg-hyperelliptic-unigonal}`)**: defining equations $w^2 - f_6(x_0, x_1, x_2)$ and $(f_2(x_0, x_1, x_2), z^2 - f_6(x_0, x_1, x_2, y))$, weighted homogeneity, and covering involutions $w \mapsto -w$, $z \mapsto -z$ with fixed-point characterizations when $2 \ne 0$.
- **Hilbert function identities (`\label{thm:k3deg-hilbert-identities}`)**: $h(0) = 1$, $h(n) = n^2 + 2$ ($n \ge 1$) matches both the hyperelliptic normal-form count and the unigonal sum over the plane-quadric Hilbert function $q(k) = 2k + 1$.
- **Unigonal restriction (`\label{thm:k3deg-unigonal-restriction}`)**: non-vanishing of the $y^3$ term (equivalent to missing $[0 : 0 : 0 : 1 : 0]$), exact cubic fiber restriction, and separability dichotomy between smooth elliptic (Type `II.4`) and nodal rational (Type `III.4`) double curves, with explicit $\mathbb{Q}$-witnesses.

**Main declarations**

- `weights1113`, `weights11123`, `weightedProj1113GradedSubmodule`, `weightedProj1113`, `weightedProj11123GradedSubmodule`, `weightedProj11123`, `finite_weightedProj1113GradedSubmodule`, `finite_weightedProj11123GradedSubmodule`.
- `hyperellipticPoly`, `isWeightedHomogeneous_hyperellipticPoly`, `hyperellipticInvolution`, `hyperellipticInvolution_involutive`, `hyperellipticInvolution_hyperellipticPoly`, `hyperellipticPointInvolution`, `eval_hyperellipticInvolution`, `hyperellipticInvolution_fixed_iff`.
- `unigonalSexticPoly`, `unigonalQuadricPoly`, `isWeightedHomogeneous_unigonalSexticPoly`, `isWeightedHomogeneous_unigonalQuadricPoly`, `unigonalInvolution`, `unigonalInvolution_involutive`, `unigonalInvolution_unigonalSexticPoly`, `unigonalInvolution_unigonalQuadricPoly`, `unigonalPointInvolution`, `eval_unigonalInvolution`, `unigonalInvolution_fixed_iff`.
- `k3DegreeTwoHilbert`, `quadricHilbert`, `quadricHilbert_eq_choose_sub`, `hyperelliptic_hilbert_identity`, `sum_quadricHilbert_eq_choose`, `unigonal_hilbert_identity`.
- `IsNonDegenerateUnigonal`, `isNonDegenerateUnigonal_iff_eval_ne_zero`, `eval_unigonalSexticPoly_vertex`, `restrictUnigonalAtPoint`, `natDegree_restrictUnigonalAtPoint`, `leadingCoeff_restrictUnigonalAtPoint`, `cubic_separable_iff_card_roots_toFinset_eq_three`, `cubic_not_separable_iff_exists_sq_dvd`, `restrictUnigonalAtPoint_separable_iff_three_roots`, `restrictUnigonalAtPoint_not_separable_iff_repeated_root`, `exists_isNonDegenerateUnigonal_and_not_rat`, `exists_unigonal_smooth_and_nodal_witnesses_rat`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Degeneration.WeightedModel` covering weighted projective ambient spaces P(1, 1, 1, 3) and P(1, 1, 1, 2, 3), hyperelliptic and unigonal degree-2 K3 models, covering involutions, and Hilbert function identities. (89 declarations; Shah 1980; Saint-Donat 1974; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Shah 1980](https://doi.org/10.2307/1971089), *A Complete Moduli Space for K3 Surfaces of Degree 2*; [Saint-Donat 1974](https://doi.org/10.2307/2373709), *Projective Models of K-3 Surfaces*


