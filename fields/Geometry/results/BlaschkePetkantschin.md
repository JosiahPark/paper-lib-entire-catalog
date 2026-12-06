# Blaschke Petkantschin

Area `PaperLib.Geometry.BlaschkePetkantschin` of DeepMind's PaperLib: 14 modules, 384 public theorems, 116 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineBlaschkePetkantschin` | 4 | Affine Intersection Blaschke–Petkantschin Formula (Schneider–Weil Theorem 7.2.8) |
| `AffineGrassmannian` | 75 | Euclidean Affine Grassmannians and Motion-Invariant Measures |
| `ContainingAffineMeasure` | 10 | Relative Containing Affine Grassmannians and Iterated Disintegration |
| `Grassmannian` | 66 | Euclidean Linear Grassmannians and $\mathrm{SO}(n)$ Haar Invariance |
| `LinearBlaschkePetkantschin` | 11 | Linear Span Blaschke–Petkantschin Formula and Block Gram Factorization |
| `LinearIntersectionBP` | 2 | Linear Intersection Blaschke–Petkantschin Formula (Schneider–Weil Theorem 7.2.5) |
| `PolarBlaschkePetkantschin` | 3 | Kiderlen's Polar Affine-to-Linear Blaschke–Petkantschin Formula |
| `RadialAffineMeasures` | 22 | Radial Affine Shells, Ball-Hitting Measures, and Tangent-Sphere Disintegration |
| `RelativeAffineGrassmannian` | 11 | Relative Euclidean Affine Grassmannians and Incidence Fubini |
| `RelativeGrassmannian` | 23 | Relative Euclidean Grassmannians and Transitive Fubini Slice Integration |
| `SpecialFunctions` | 53 | Special Functions for Blaschke–Petkantschin Integral Geometry |
| `SubspaceDeterminant` | 38 | Subspace Determinants, Projection Jacobians, and Grassmannian Moments |
| `SubspaceIntersection` | 33 | Transverse Subspace Intersections on Linear and Affine Grassmannians |
| `TupleBlaschkePetkantschin` | 33 | Tuple Parallelepiped Volume and the Classical Blaschke–Petkantschin Formula |

### Affine Intersection Blaschke–Petkantschin Formula (Schneider–Weil Theorem 7.2.8)

`PaperLib.Geometry.BlaschkePetkantschin.AffineBlaschkePetkantschin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/AffineBlaschkePetkantschin.lean) · 4 public theorems · 2 definitions · 1,341 lines

This module establishes the transverse orthogonal-complement disintegration `EuclideanSpace.AffineGrassmannian.lintegral_orthCompl_pair_eq_inter` and proves the binary affine intersection Blaschke–Petkantschin formulas `EuclideanSpace.AffineGrassmannian.lintegral_affine_inter_blaschke_petkantschin_disintegrated`, `EuclideanSpace.AffineGrassmannian.lintegral_affine_inter_blaschke_petkantschin` (Schneider–Weil 2008, Theorem 7.2.8), and `EuclideanSpace.AffineGrassmannian.lintegral_binary_interAffine` under standard Lean axioms.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian.lintegral_orthCompl_pair_eq_inter`
- `EuclideanSpace.AffineGrassmannian.lintegral_affine_inter_blaschke_petkantschin_disintegrated`
- `EuclideanSpace.AffineGrassmannian.lintegral_affine_inter_blaschke_petkantschin`
- `EuclideanSpace.AffineGrassmannian.lintegral_binary_interAffine`

**Literature-linked results**

- *theorem, exact match* — Affine intersection Blaschke-Petkantschin disintegration formulas for k-tuples and pairs of transverse affine flats in ℝⁿ. (4 declarations; Schneider & Weil 2008; Santaló 2004)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*


### Euclidean Affine Grassmannians and Motion-Invariant Measures

`PaperLib.Geometry.BlaschkePetkantschin.AffineGrassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/AffineGrassmannian.lean) · 75 public theorems · 14 definitions · 1,101 lines

This module develops the Euclidean affine Grassmannian `EuclideanSpace.AffineGrassmannian n q` ($A(n, q)$, an alias for `EuclideanGeometry.AffineGrassmannian n q`) of nonempty $q$-dimensional affine subspaces of `EuclideanSpace ℝ (Fin n)`, its Polish/locally compact Borel topology via the closed embedding `(directionGrassmannian, orthBasepoint)`, rigid-motion actions of $\mathrm{O}(n)$, $\mathrm{SO}(n)$, and Euclidean translations, and its canonical Euclidean motion-invariant $\sigma$-finite Borel measure $\mu_q$ with orthogonal-complement slice disintegration.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian`, `EuclideanSpace.AffineGrassmannian.directionGrassmannian`, `EuclideanSpace.AffineGrassmannian.orthBasepoint`, `EuclideanSpace.AffineGrassmannian.mkOfPoint`, `EuclideanSpace.AffineGrassmannian.infDist_zero_eq_norm_orthBasepoint`
- `EuclideanSpace.AffineGrassmannian.mapLinearIsometryEquiv`, `EuclideanSpace.AffineGrassmannian.orthAct`, `EuclideanSpace.AffineGrassmannian.rotAct`, `EuclideanSpace.AffineGrassmannian.vadd`
- `EuclideanSpace.AffineGrassmannian.measure`, `EuclideanSpace.AffineGrassmannian.measurable_lintegral_orthBasepoint`, `EuclideanSpace.AffineGrassmannian.lintegral_measure`, `EuclideanSpace.AffineGrassmannian.integral_measure`, `EuclideanSpace.AffineGrassmannian.measurePreserving_orthAct`, `EuclideanSpace.AffineGrassmannian.measurePreserving_rotAct`, `EuclideanSpace.AffineGrassmannian.measurePreserving_mapLinearIsometryEquiv`, `EuclideanSpace.AffineGrassmannian.measurePreserving_vadd`

**Literature-linked results**

- *theorem, exact match* — Closed topological embedding into G(n, q) × ℝⁿ, iterated Grassmannian-orthogonal Lebesgue integration formula, and invariance of μ_q under O(n) and translations. (4 declarations; Schneider & Weil 2008; Mattila 1995)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*


### Relative Containing Affine Grassmannians and Iterated Disintegration

`PaperLib.Geometry.BlaschkePetkantschin.ContainingAffineMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/ContainingAffineMeasure.lean) · 10 public theorems · 8 definitions · 990 lines

This module proves that the top-dimensional affine Grassmannian `AffineGrassmannian n n` is a subsingleton whose invariant measure is the Dirac mass at `mkOfPoint (Grassmannian.stdCoord n n le_rfl) 0`, defines the relative containing affine Grassmannian `EuclideanSpace.AffineGrassmannian.Containing` ($A(E, p)$) together with its compactness, homeomorphism `mkContainingEquiv` with `Grassmannian.Containing`, and intrinsic invariant probability measure `containingMeasure` ($\mu_p^E$), and establishes the iterated flag disintegration formula `lintegral_measure_containingMeasure` (Schneider–Weil 2008, Eq. 13.14 / Eq. 7.3) under standard Lean axioms.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian.subsingleton_self`, `EuclideanSpace.AffineGrassmannian.measure_self_eq_dirac`
- `EuclideanSpace.AffineGrassmannian.Containing`, `EuclideanSpace.AffineGrassmannian.mem_containing_iff`, `EuclideanSpace.AffineGrassmannian.isClosed_setOf_subset`, `EuclideanSpace.AffineGrassmannian.instCompactSpaceContaining`, `EuclideanSpace.AffineGrassmannian.mkContainingEquiv`, `EuclideanSpace.AffineGrassmannian.coe_mkContainingEquiv`, `EuclideanSpace.AffineGrassmannian.directionGrassmannian_mkContainingEquiv`, `EuclideanSpace.AffineGrassmannian.coe_mkContainingEquiv_symm`, `EuclideanSpace.AffineGrassmannian.containingMeasure`, `EuclideanSpace.AffineGrassmannian.containingMeasure_def`, `EuclideanSpace.AffineGrassmannian.instIsProbabilityMeasureContainingMeasure`, `EuclideanSpace.AffineGrassmannian.lintegral_containingMeasure`, `EuclideanSpace.AffineGrassmannian.lintegral_measure_containingMeasure`

**Literature-linked results**

- *theorem, exact match* — Iterated flag disintegration formula ∫_{A(n,γ)} ∫_{A(E,p)} f(F, E) dμ_p^E(F) dμ_γ(E) = ∫_{A(n,p)} ∫_{A(F,γ)} f(F, E) dμ_γ^F(E) dμ_p(F). (3 declarations; Schneider & Weil 2008)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*


### Euclidean Linear Grassmannians and $\mathrm{SO}(n)$ Haar Invariance

`PaperLib.Geometry.BlaschkePetkantschin.Grassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/Grassmannian.lean) · 66 public theorems · 15 definitions · 802 lines

This module develops the bundled Euclidean linear Grassmannian `EuclideanSpace.Grassmannian n q` ($G(n, q)$) of $q$-dimensional linear subspaces of `EuclideanSpace ℝ (Fin n)` together with its $\mathrm{O}(n)$- and $\mathrm{SO}(n)$-invariant Haar probability theory and uniqueness ($2 \le n$).

**Main declarations**

- `MeasureTheory.specialOrthogonalHaarProbMeasure`, `MeasureTheory.eq_specialOrthogonalHaarProbMeasure_of_isMulLeftInvariant`, `MeasureTheory.specialOrthogonalToOrthogonal`, `MeasureTheory.specialOrthogonalToLinearIsometryEquiv`
- `EuclideanSpace.Grassmannian`, `EuclideanSpace.Grassmannian.stdCoord`, `EuclideanSpace.Grassmannian.starProjection`, `EuclideanSpace.Grassmannian.toProjectionGrassmannian`, `EuclideanSpace.Grassmannian.equivProjectionGrassmannian`, `EuclideanSpace.Grassmannian.homeomorphProjectionGrassmannian`, `EuclideanSpace.Grassmannian.measurableEquivProjectionGrassmannian`
- `EuclideanSpace.Grassmannian.orthComplEquiv`, `EuclideanSpace.Grassmannian.mapLinearIsometryEquiv`, `EuclideanSpace.Grassmannian.orthAct`, `EuclideanSpace.Grassmannian.rotAct`, `EuclideanSpace.Grassmannian.exists_rotAct_eq`, `EuclideanSpace.Grassmannian.probMeasure`, `EuclideanSpace.Grassmannian.eq_probMeasure_of_orthInvariant`, `EuclideanSpace.Grassmannian.probMeasure_eq_map_specialOrthogonalHaarProbMeasure`, `EuclideanSpace.Grassmannian.eq_probMeasure_of_rotInvariant`

**Literature-linked results**

- *theorem, exact match* — Transitivity of SO(n) on G(n, q) for n ≥ 2 and uniqueness of the O(n)- and SO(n)-invariant Borel probability measure ν_q. (5 declarations; Mattila 1995; Schneider & Weil 2008)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Linear Span Blaschke–Petkantschin Formula and Block Gram Factorization

`PaperLib.Geometry.BlaschkePetkantschin.LinearBlaschkePetkantschin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/LinearBlaschkePetkantschin.lean) · 11 public theorems · 7 definitions · 1,412 lines

This module develops block subspace factorization of the tuple parallelepiped Gram volume `EuclideanSpace.tupleGramVol`, the linear intersection Blaschke–Petkantschin sphere-product constant `EuclideanSpace.bpInterConst`, and the linear span Blaschke–Petkantschin formula `EuclideanSpace.lintegral_span_blaschke_petkantschin` on Euclidean Grassmannians under standard Lean axioms.

**Main declarations**

- `EuclideanSpace.tupleGramVol_append`, `EuclideanSpace.tupleGramVol_sumElim_comp`
- `EuclideanSpace.bpSphereConst_eq_prod_sphereArea_div`, `EuclideanSpace.bpInterConst`, `EuclideanSpace.bpInterConst_def`, `EuclideanSpace.bpInterConst_pos`, `EuclideanSpace.bpInterConst_nonneg`, `EuclideanSpace.bpInterConst_ne_zero`, `EuclideanSpace.bpInterConst_eq_prod_sphereArea_div`
- `EuclideanSpace.Grassmannian.measurable_lintegral_containedIn_pair`, `EuclideanSpace.lintegral_span_blaschke_petkantschin`, `EuclideanSpace.probMeasure_prod_subspaceDet_eq_zero_of_le`

**Literature-linked results**

- *theorem, exact match* — Block Gram factorization and the linear span Blaschke-Petkantschin disintegration formula on products of Euclidean Grassmannians. (4 declarations; Schneider & Weil 2008; Petkantschin 1935)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Petkantschin 1935](https://doi.org/10.1007/bf02940729), *Integralgeometrie 6. Zusammenhänge zwischen den Dichten der linearen Unterräume im n-dimensionalen Raum*


### Linear Intersection Blaschke–Petkantschin Formula (Schneider–Weil Theorem 7.2.5)

`PaperLib.Geometry.BlaschkePetkantschin.LinearIntersectionBP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/LinearIntersectionBP.lean) · 2 public theorems · 3 definitions · 439 lines

This module proves that the Haar probability measure `probMeasure n n le_rfl` on the top-dimensional Grassmannian `Grassmannian n n` is the Dirac mass at `stdCoord n n le_rfl`, and establishes the linear intersection Blaschke–Petkantschin disintegration formula `EuclideanSpace.Grassmannian.lintegral_inter_blaschke_petkantschin` (Schneider–Weil 2008, Theorem 7.2.5) for `1 ≤ n`, `p₁ ≤ n`, `p₂ ≤ n`, and `n ≤ p₁ + p₂` under standard Lean axioms.

**Main declarations**

- `EuclideanSpace.Grassmannian.probMeasure_self_eq_dirac`
- `EuclideanSpace.Grassmannian.lintegral_inter_blaschke_petkantschin`

**Literature-linked results**

- *theorem, exact match* — Linear intersection Blaschke-Petkantschin formula disintegrating ν_{p₁} ⊗ ν_{p₂} over L ∈ G(n, p₁ + p₂ - n) and relative containing Grassmannians G^L(n, p_i). (2 declarations; Schneider & Weil 2008; Petkantschin 1935)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Petkantschin 1935](https://doi.org/10.1007/bf02940729), *Integralgeometrie 6. Zusammenhänge zwischen den Dichten der linearen Unterräume im n-dimensionalen Raum*


### Kiderlen's Polar Affine-to-Linear Blaschke–Petkantschin Formula

`PaperLib.Geometry.BlaschkePetkantschin.PolarBlaschkePetkantschin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/PolarBlaschkePetkantschin.lean) · 3 public theorems · 4 definitions · 1,214 lines

This module establishes Borel measurability of relative-affine-Grassmannian fiber integrals weighted by powers of the distance to the origin and proves Kiderlen's polar affine-to-linear Blaschke–Petkantschin disintegration formula (Schneider–Weil 2008, Theorem 7.2.7; Kiderlen 2013, p. 33) expressing integration over `AffineGrassmannian n k` ($A(n, k)$) as an iterated integral over `Grassmannian n r` ($G(n, r)$) and `AffineGrassmannian.ContainedIn L₀ k` ($A(L_0, k)$) for $0 \le k < r \le n$, together with its codimension-one specialization $r = k + 1$.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian.measurable_lintegral_containedIn_infDist_mul`
- `EuclideanSpace.AffineGrassmannian.lintegral_polar_blaschke_petkantschin`
- `EuclideanSpace.AffineGrassmannian.lintegral_polar_blaschke_petkantschin_succ`

**Literature-linked results**

- *theorem, exact match* — Polar Blaschke-Petkantschin formula expressing integration over A(n, k) as an iterated integral over L₀ ∈ G(n, r) and E ∈ A(L₀, k) weighted by dist(0, E)^{n - r}. (3 declarations; Schneider & Weil 2008; Kiderlen 2012)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Kiderlen 2012](https://doi.org/10.1007/978-3-642-33305-7_2), *Introduction into Integral Geometry and Stereology*


### Radial Affine Shells, Ball-Hitting Measures, and Tangent-Sphere Disintegration

`PaperLib.Geometry.BlaschkePetkantschin.RadialAffineMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/RadialAffineMeasures.lean) · 22 public theorems · 7 definitions · 1,152 lines

This module develops the radial and spherical integral geometry of the Euclidean affine Grassmannian `EuclideanSpace.AffineGrassmannian n q` ($A(n, q)$):

1. **Radial shell transitivity and profiles**: transitivity of $\mathrm{SO}(n)$ on constant-distance shells $\{E \in A(n, q) : \mathrm{dist}(0, E) = r\}$ for $2 \le n$ and $q < n$, radial profile factorization of $\mathrm{SO}(n)$-invariant functions, and Borel measurability characterization.
2. **Ball-hitting measures and polar radial integration**: closedness and exact $\mu_q$-measure $\kappa_{n - q} h^{n - q}$ of $[h B^n]_q = \{E \in A(n, q) : E \cap \overline{B}(0, h) \neq \emptyset\}$, the normalized $\mathrm{O}(n)$-invariant probability measure `unitBallProbMeasure` on flats hitting the unit ball, the polar radial disintegration of $\mu_q$ along $E \mapsto \mathrm{dist}(0, E)$, and $\mu_q$-almost-everywhere positivity of origin distance.
3. **Tangent-sphere probability measure and Crofton flat-ball slice identity**: the $\mathrm{O}(n)$-invariant probability measure `tangentSphereProbMeasure` ($\sigma_k$) supported on unit-distance tangent $k$-flats with spherical slice integration formula, together with the explicit Hausdorff slice volume of $E \cap \overline{B}(0, R)$ and the Crofton flat-ball slice identity $\int_{A(n, k)} \mathcal{H}^k(E \cap \overline{B}(0, 1))\,d\mu_k(E) = \kappa_n$.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian.exists_rotAct_eq_of_infDist_eq`, `EuclideanSpace.AffineGrassmannian.radialProfile`, `EuclideanSpace.AffineGrassmannian.eq_radialProfile_infDist_zero`, `EuclideanSpace.AffineGrassmannian.measurable_iff_measurable_radialProfile_abs`
- `EuclideanSpace.AffineGrassmannian.ballHittingSet`, `EuclideanSpace.AffineGrassmannian.measure_ballHittingSet`, `EuclideanSpace.AffineGrassmannian.unitBallProbMeasure`, `EuclideanSpace.AffineGrassmannian.lintegral_infDist_zero_measure`, `EuclideanSpace.AffineGrassmannian.ae_infDist_pos`
- `EuclideanSpace.AffineGrassmannian.tangentSphereProbMeasure`, `EuclideanSpace.AffineGrassmannian.lintegral_tangentSphereProbMeasure`, `EuclideanSpace.AffineGrassmannian.euclideanHausdorffMeasure_inter_closedBall`, `EuclideanSpace.AffineGrassmannian.lintegral_hausdorff_inter_closedBall_measure`

**Literature-linked results**

- *theorem, exact match* — Exact μ_q-measure κ_{n-q} h^{n-q} of ball-hitting q-flats, polar radial disintegration along dist(0, E), and Crofton integral of flat-ball Hausdorff slice volumes. (5 declarations; Schneider & Weil 2008; Santaló 2004)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Relative Euclidean Affine Grassmannians and Incidence Fubini

`PaperLib.Geometry.BlaschkePetkantschin.RelativeAffineGrassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/RelativeAffineGrassmannian.lean) · 11 public theorems · 8 definitions · 1,476 lines

This module develops the relative Euclidean affine Grassmannian `EuclideanSpace.AffineGrassmannian.ContainedIn L₀ γ` ($A(L_0, \gamma)$ for $L_0 \in G(n, r)$), its isometric chart `embedContainedIn`, its motion-invariant measure `containedInMeasure` ($\mu_\gamma^{L_0}$) with $\mathrm{O}(n)$-equivariance and orthogonal disintegration, the linear Grassmannian flag Fubini symmetry `Grassmannian.lintegral_flag_probMeasure_swap`, and the joint spherical–Grassmannian incidence Fubini formula `Grassmannian.lintegral_sphere_grassmannian_incidence`.

**Main declarations**

- `EuclideanSpace.AffineGrassmannian.ContainedIn`, `mem_containedIn_iff`, `isClosed_setOf_subset_grassmannian`, `embedContainedIn`, `coe_embedContainedIn`, `infDist_zero_embedContainedIn`, `containedInMeasure`, `containedInMeasure_def`, `instSigmaFiniteContainedInMeasure`, `containedInMeasure_eq_map_embedContainedIn`, `mapContainedIn`, `coe_mapContainedIn`, `measurePreserving_mapContainedIn`, `lintegral_containedInMeasure`
- `EuclideanSpace.Grassmannian.lintegral_flag_probMeasure_swap`, `EuclideanSpace.Grassmannian.lintegral_sphere_grassmannian_incidence`

**Literature-linked results**

- *theorem, close match* — Orthogonal disintegration of μ_γ^{L₀}, Fubini reversal on nested linear Grassmannian flags, and spherical-Grassmannian incidence integration. (3 declarations; Schneider & Weil 2008)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*


### Relative Euclidean Grassmannians and Transitive Fubini Slice Integration

`PaperLib.Geometry.BlaschkePetkantschin.RelativeGrassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/RelativeGrassmannian.lean) · 23 public theorems · 18 definitions · 862 lines

This module develops the relative Grassmannians `EuclideanSpace.Grassmannian.ContainedIn M p` ($G(M, p)$) and `EuclideanSpace.Grassmannian.Containing M q` ($G^M(n, q)$) associated with a linear subspace `M` of `EuclideanSpace ℝ (Fin n)`, their intrinsic $\mathrm{O}(n)$-equivariant invariant probability measures, orthogonal direct-sum and complement dualities, and transitive Fubini slice integration along nested Grassmannian flags.

**Main declarations**

- `EuclideanSpace.Grassmannian.ContainedIn`, `EuclideanSpace.Grassmannian.Containing`, `EuclideanSpace.Grassmannian.isClosed_setOf_toSubmodule_le`, `EuclideanSpace.Grassmannian.isClosed_setOf_le_toSubmodule`
- `EuclideanSpace.Grassmannian.embedContainedIn`, `EuclideanSpace.Grassmannian.containedInProbMeasure`, `EuclideanSpace.Grassmannian.containedInProbMeasure_eq_map_embedContainedIn`, `EuclideanSpace.Grassmannian.mapContainedIn`, `EuclideanSpace.Grassmannian.measurePreserving_mapContainedIn`
- `EuclideanSpace.Grassmannian.directSumContainingEquiv`, `EuclideanSpace.Grassmannian.embedContaining`, `EuclideanSpace.Grassmannian.containingProbMeasure`, `EuclideanSpace.Grassmannian.containingProbMeasure_eq_map_embedContaining`, `EuclideanSpace.Grassmannian.mapContaining`, `EuclideanSpace.Grassmannian.measurePreserving_mapContaining`
- `EuclideanSpace.Grassmannian.orthComplContainingEquiv`, `EuclideanSpace.Grassmannian.measurePreserving_orthComplContainingEquiv`, `EuclideanSpace.Grassmannian.lintegral_containingProbMeasure_eq_containedInProbMeasure`, `EuclideanSpace.Grassmannian.integral_containingProbMeasure_eq_containedInProbMeasure`, `EuclideanSpace.Grassmannian.lintegral_probMeasure_containedInProbMeasure`, `EuclideanSpace.Grassmannian.integral_probMeasure_containedInProbMeasure`, `EuclideanSpace.Grassmannian.lintegral_probMeasure_containingProbMeasure`, `EuclideanSpace.Grassmannian.integral_probMeasure_containingProbMeasure`

**Literature-linked results**

- *theorem, exact match* — Measure-preserving orthogonal duality between G^M(n, q) and G(Mᗮ, n - q), and Fubini swap formulas along nested Grassmannian flags. (3 declarations; Schneider & Weil 2008)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Special Functions for Blaschke–Petkantschin Integral Geometry

`PaperLib.Geometry.BlaschkePetkantschin.SpecialFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/SpecialFunctions.lean) · 53 public theorems · 2 definitions · 858 lines

Flags: 2 formalization caveats

Euclidean unit-sphere surface areas, unnormalized incomplete beta integrals, quadratic radial substitutions, elementary half-integer beta evaluations, small-argument asymptotics, and Stirling Gamma-ratio limits underlying linear-affine Blaschke–Petkantschin formulas and high-dimensional subspace intersection probabilities:

1. **Euclidean unit-sphere surface area**: `EuclideanSpace.sphereArea` defines $\omega_m = 2 \pi^{m/2} / \Gamma(m/2)$ for $m \in \mathbb{N}$ (with $\omega_0 = 0$), identifies $\omega_{n+1}$ with `TauCeti.roundSphereVolume n`, proves positivity for $m > 0$, evaluates $\omega_0, \omega_1, \omega_2, \omega_3, \omega_4$, establishes the dimension-two recurrence $\omega_{m+2} = \frac{2\pi}{m} \omega_m$ and unit-ball bridge $\omega_m = m V_m$, and identifies both normalized Euclidean Hausdorff measure `μHE[n - 1]` on the unit sphere and `Measure.toSphere` total mass with $\omega_n$ for $n > 0$.
2. **Unnormalized incomplete beta function**: `ProbabilityTheory.incompleteBeta` defines $B(x; a, b) = B(a, b) I_x(a, b)$ on all of $\mathbb{R}$, proves interval, `Set.Ioo`, and `lintegral` integral representations on $[0, 1]$, establishes boundary values, monotonicity, continuity, and interior derivatives, proves the quadratic substitution $z = \sqrt{t}$ on $(0, c)$ for $c \in [0, 1]$ (with natural-exponent specialization), evaluates closed forms at $(1, 1/2)$, $(3/2, 1/2)$, and $(1, 1)$, relates $B(m/2, k/2)$ to $2 \omega_{m+k} / (\omega_m \omega_k)$, and establishes two-sided linear bounds on $[0, 1/2]$ together with the exact limit $B(x; a, b) / (x^a / a) \to 1$ as $x \to 0^+$.
3. **Stirling Gamma-ratio and sphere-area asymptotics**: derives $\Gamma(x + a) / (\Gamma(x) x^a) \to 1$ as $x \to \infty$ from sectorial Stirling bounds, and deduces high-dimensional limits for half-integer Gamma ratios and unit-sphere area quotients.

**Main declarations**

- `EuclideanSpace.sphereArea`, `EuclideanSpace.sphereArea_def`, `EuclideanSpace.sphereArea_zero`, `EuclideanSpace.sphereArea_succ`, `EuclideanSpace.sphereArea_pos`, `EuclideanSpace.sphereArea_ne_zero`, `EuclideanSpace.sphereArea_nonneg`, `EuclideanSpace.sphereArea_add_two`, `EuclideanSpace.sphereArea_eq_mul_unitBallVolume`, `EuclideanSpace.unitBallVolume_eq_sphereArea_div`, `EuclideanSpace.sphereArea_one`, `EuclideanSpace.sphereArea_two`, `EuclideanSpace.sphereArea_three`, `EuclideanSpace.sphereArea_four`
- `EuclideanSpace.euclideanHausdorffMeasure_sphere_eq_ofReal_sphereArea`, `EuclideanSpace.euclideanHausdorffMeasure_sphere_toReal_eq_sphereArea`, `EuclideanSpace.toSphere_volume_univ_eq_ofReal_sphereArea`, `EuclideanSpace.toSphere_volume_real_univ_eq_sphereArea`, `EuclideanSpace.euclideanHausdorffMeasure_sphere_euclideanSpace`, `EuclideanSpace.toSphere_volume_univ_euclideanSpace`
- `ProbabilityTheory.incompleteBeta`, `ProbabilityTheory.incompleteBeta_def`, `ProbabilityTheory.incompleteBeta_eq_intervalIntegral`, `ProbabilityTheory.incompleteBeta_eq_setIntegral_Ioo`, `ProbabilityTheory.setLIntegral_Ioo_rpow_mul_one_sub_rpow`, `ProbabilityTheory.incompleteBeta_eq_zero_of_nonpos`, `ProbabilityTheory.incompleteBeta_zero`, `ProbabilityTheory.incompleteBeta_eq_beta_of_one_le`, `ProbabilityTheory.incompleteBeta_one`, `ProbabilityTheory.incompleteBeta_nonneg`, `ProbabilityTheory.incompleteBeta_le_beta`, `ProbabilityTheory.incompleteBeta_pos`, `ProbabilityTheory.incompleteBeta_monotone`, `ProbabilityTheory.strictMonoOn_incompleteBeta`, `ProbabilityTheory.continuous_incompleteBeta`, `ProbabilityTheory.hasDerivAt_incompleteBeta`
- `ProbabilityTheory.setIntegral_Ioo_rpow_two_mul_sub_one_mul_one_sub_sq_rpow`, `ProbabilityTheory.setLIntegral_Ioo_rpow_two_mul_sub_one_mul_one_sub_sq_rpow`, `ProbabilityTheory.setIntegral_Ioo_pow_mul_one_sub_sq_rpow`, `ProbabilityTheory.setLIntegral_Ioo_pow_mul_one_sub_sq_rpow`, `ProbabilityTheory.incompleteBeta_one_left`, `ProbabilityTheory.incompleteBeta_one_right`, `ProbabilityTheory.incompleteBeta_one_one_half`, `ProbabilityTheory.incompleteBeta_three_halves_one_half`, `ProbabilityTheory.incompleteBeta_one_one`, `ProbabilityTheory.beta_half_natCast`, `ProbabilityTheory.incompleteBeta_one_half_natCast`, `ProbabilityTheory.min_mul_rpow_div_le_incompleteBeta`, `ProbabilityTheory.incompleteBeta_le_max_mul_rpow_div`, `ProbabilityTheory.min_one_half_rpow_mul_le_incompleteBeta`, `ProbabilityTheory.incompleteBeta_le_max_one_half_rpow_mul`, `ProbabilityTheory.tendsto_incompleteBeta_div_rpow_div`
- `Real.tendsto_Gamma_sub_add_one_div_two`, `EuclideanSpace.tendsto_sphereArea_div_sphereArea_succ_mul_sqrt`, `EuclideanSpace.tendsto_sphereArea_succ_div_sphereArea_sub_div_rpow`

**Literature-linked results**

- *theorem, close match* — Unit-sphere Hausdorff measure identity H^{n-1}(S^{n-1}) = ω_n, dimension-step recurrence, incomplete beta integral representations, and Stirling Gamma-ratio asymptotics. (6 declarations; Schneider & Weil 2008; Federer 1996)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Subspace Determinants, Projection Jacobians, and Grassmannian Moments

`PaperLib.Geometry.BlaschkePetkantschin.SubspaceDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/SubspaceDeterminant.lean) · 38 public theorems · 9 definitions · 1,110 lines

Basis-free Euclidean subspace determinant `EuclideanSpace.subspaceDet` ($[L, M]_E$), complementary orthogonal projection Jacobian (`projOrthMap`), Hug–Schneider–Schuster Grassmannian power-moment formula (`integral_subspaceDet_rpow`, `integral_subspaceDet_one`), and Auneau–Jensen spherical subspace-projection integral formula (`setLIntegral_sphere_norm_starProjection`).

**Main declarations**

- `EuclideanSpace.subspaceDet`, `EuclideanSpace.subspaceDet_orthogonal`, `EuclideanSpace.subspaceDet_comm`, `EuclideanSpace.subspaceDet_sup_of_le_orthogonal`, `EuclideanSpace.continuous_subspaceDet_grassmannian`
- `EuclideanSpace.projOrthMap`, `EuclideanSpace.volume_image_projOrthMap`, `EuclideanSpace.lintegral_projOrth_complementary`, `EuclideanSpace.integral_projOrth_complementary`
- `EuclideanSpace.lintegral_subspaceDet_rpow`, `EuclideanSpace.integral_subspaceDet_rpow`, `EuclideanSpace.integral_subspaceDet_one`
- `EuclideanSpace.setLIntegral_sphere_norm_starProjection_sq`, `EuclideanSpace.setLIntegral_sphere_norm_starProjection`

**Literature-linked results**

- *theorem, exact match* — Projection Jacobian identity, Grassmannian power-moment formula for ∫_{G(n,q)} [L, M]^s dν_q(L), and spherical norm-projection integral. (6 declarations; Schneider & Weil 2008; Hug, Schneider & Schuster 2008)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Hug, Schneider & Schuster 2008](https://doi.org/10.1016/j.aam.2008.04.001), *Integral geometry of tensor valuations*


### Transverse Subspace Intersections on Linear and Affine Grassmannians

`PaperLib.Geometry.BlaschkePetkantschin.SubspaceIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/SubspaceIntersection.lean) · 33 public theorems · 4 definitions · 1,412 lines

Flags: 3 formalization caveats

This module develops transverse subspace intersections on Euclidean linear and affine Grassmannians (`Grassmannian n p` and `AffineGrassmannian n p`):

1. **Linear-linear intersection (`Grassmannian.interGrassmannian`)**: for `p₁ + p₂ = n + γ` with `p₁ ≤ n`, `p₂ ≤ n`, and `γ ≤ n`, openness of the transverse locus `{ (L₁, L₂) | L₁ ⊔ L₂ = ⊤ }`, continuity on the open transverse locus via the closed-graph theorem on the compact Grassmannian, global Borel measurability, $\mathrm{O}(n)$/$\mathrm{SO}(n)$-equivariance on the transverse locus, a.e. transversality under `probMeasure n p₁ hp₁` and `probMeasure n p₂ hp₂`, and pushforward to `probMeasure n γ hγ`.
2. **Affine-affine and affine-linear intersections (`AffineGrassmannian.interAffine`, `AffineGrassmannian.interLinear`)**: openness of the transverse direction loci, continuity on the open transverse locus via the invertible self-adjoint operator `B(M₁, M₂) = Π_{M₁ᗮ} + Π_{M₂ᗮ} + Π_{M₁ ⊓ M₂}` (which satisfies `B(M₁, M₂) z = x₁ + x₂` for the orthogonal basepoint `z` of `E₁ ∩ E₂`), global Borel measurability, rigid-motion and translation equivariance on the transverse locus, and almost-everywhere transversality under any Borel measure paired with `Grassmannian.probMeasure` or `AffineGrassmannian.measure`.

**Main declarations**

- `EuclideanSpace.Grassmannian.isOpen_transverse`, `EuclideanSpace.Grassmannian.interGrassmannian`, `EuclideanSpace.Grassmannian.interGrassmannian_def`, `EuclideanSpace.Grassmannian.toSubmodule_interGrassmannian_of_sup_eq_top`, `EuclideanSpace.Grassmannian.continuousOn_interGrassmannian`, `EuclideanSpace.Grassmannian.measurable_interGrassmannian`, `EuclideanSpace.Grassmannian.orthAct_interGrassmannian_of_sup_eq_top`, `EuclideanSpace.Grassmannian.rotAct_interGrassmannian_of_sup_eq_top`, `EuclideanSpace.Grassmannian.ae_transverse_probMeasure`, `EuclideanSpace.Grassmannian.ae_transverse_prod_probMeasure`, `EuclideanSpace.Grassmannian.map_prod_interGrassmannian`
- `EuclideanSpace.AffineGrassmannian.isOpen_transverseAffine`, `EuclideanSpace.AffineGrassmannian.isOpen_transverseLinear`, `EuclideanSpace.AffineGrassmannian.interAffine`, `EuclideanSpace.AffineGrassmannian.interAffine_def`, `EuclideanSpace.AffineGrassmannian.coe_interAffine_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.directionGrassmannian_interAffine_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.interLinear`, `EuclideanSpace.AffineGrassmannian.interLinear_def`, `EuclideanSpace.AffineGrassmannian.coe_interLinear_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.directionGrassmannian_interLinear_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.continuousOn_interAffine`, `EuclideanSpace.AffineGrassmannian.measurable_interAffine`, `EuclideanSpace.AffineGrassmannian.continuousOn_interLinear`, `EuclideanSpace.AffineGrassmannian.measurable_interLinear`, `EuclideanSpace.AffineGrassmannian.orthAct_interAffine_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.rotAct_interAffine_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.vadd_interAffine_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.orthAct_interLinear_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.rotAct_interLinear_of_sup_eq_top`, `EuclideanSpace.AffineGrassmannian.ae_transverse_prod_probMeasure`, `EuclideanSpace.AffineGrassmannian.ae_transverse_measure_prod`

**Literature-linked results**

- *theorem, close match* — Openness and continuity on the transverse locus, almost-everywhere transversality, and pushforward of ν_{p₁} ⊗ ν_{p₂} to ν_γ under linear intersection. (6 declarations; Schneider & Weil 2008; Mattila 1995)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Tuple Parallelepiped Volume and the Classical Blaschke–Petkantschin Formula

`PaperLib.Geometry.BlaschkePetkantschin.TupleBlaschkePetkantschin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BlaschkePetkantschin/TupleBlaschkePetkantschin.lean) · 33 public theorems · 15 definitions · 1,293 lines

This module develops the Gram parallelepiped volume `EuclideanSpace.tupleGramVol`, the sphere constants `EuclideanSpace.bpSphereConst`, Borel measurability of Grassmannian tuple slice integrals, and the classical tuple Blaschke–Petkantschin formula in `lintegral` and `integral` forms.

**Main declarations**

- `EuclideanSpace.tupleGramVol`, `EuclideanSpace.tupleGramVol_linearCombination`, `EuclideanSpace.tupleGramVol_eq_abs_det`, `EuclideanSpace.tupleGramVol_pos_iff_linearIndependent`, `EuclideanSpace.tupleGramVol_snoc`, `EuclideanSpace.volume_setOf_tupleGramVol_eq_zero`, `EuclideanSpace.ae_linearIndependent_volume`
- `EuclideanSpace.bpSphereConst`, `EuclideanSpace.bpSphereConst_pos`, `EuclideanSpace.bpSphereConst_pred_self`, `EuclideanSpace.bpSphereConst_pred_mul_div`
- `EuclideanSpace.measurable_lintegral_grassmannian_slice`, `EuclideanSpace.lintegral_tuple_blaschke_petkantschin`, `EuclideanSpace.integral_tuple_blaschke_petkantschin`, `EuclideanSpace.integral_real_tuple_blaschke_petkantschin`

**Literature-linked results**

- *theorem, exact match* — Classical tuple Blaschke-Petkantschin formula ∫_{(ℝⁿ)^q} f dλ_n^q = b_{n,q} ∫_{G(n,q)} ∫_{L^q} f(x₁, ..., x_q) ∇_q(x₁, ..., x_q)^{n-q} dλ_L^q dν_q(L). (7 declarations; Schneider & Weil 2008; Santaló 2004; Petkantschin 1935)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Petkantschin 1935](https://doi.org/10.1007/bf02940729), *Integralgeometrie 6. Zusammenhänge zwischen den Dichten der linearen Unterräume im n-dimensionalen Raum*


