# Fixed Points

Area `PaperLib.Dynamics.FixedPoints` of DeepMind's PaperLib: 45 modules, 2,161 public theorems, 354 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ANRIndex` | 52 | Granas–Leray–Schauder Local Fixed-Point Index on Metrizable ANRs |
| `BasicDegree` | 70 | Basic Maps, Representation Equivariant Degrees, and Odd-Multiplicity Product Expansion |
| `BorsukParity` | 59 | Fixed-Submodule Brouwer Restrictions, Admissible Equivariant Degree, and Borsuk Parity |
| `CenterStableManifold` | 16 | General Center-Stable Null Set Theorem on $C^1$ Manifolds |
| `CenterStableNull` | 9 | Local Center-Stable Measure-Zero Theorem for Symmetric Unstable Fixed Points |
| `CompactPerturbation` | 44 | Compact Equivariant Perturbations, A Priori Bounds, and Open Annuli |
| `CondensingDegree` | 33 | Nussbaum–Sadovskii Condensing Topological Degree and Schaefer Continuation |
| `Defs` | 97 | Axiomatic Brouwer Degree Theory |
| `DoldCongruence` | 90 | Hyperbolic Fixed-Point Signs, Dold Congruences, and Logarithmic Recurrences |
| `DyadicIndex` | 82 | One-Dimensional Dyadic Fixed-Point Index and Real Brouwer Degree |
| `EquivariantDegree` | 95 | Equivariant Brouwer Degree Theory, Regular Normal Maps, and Burnside Recurrence |
| `EuclideanDegree` | 53 | Cubical Sperner Refinement and the Euclidean Brouwer Degree |
| `FixedPointIndex` | 122 | Brouwer Topological Degree and Fixed-Point Index |
| `GalerkinApproximation` | 84 | Equivariant Galerkin Approximation and Compact Perturbation Degree |
| `GaussMap` | 36 | Local Spherical Gauss Map, Isolated-Zero Gauss Index, and Hopf Excision |
| `HairyBall` | 44 | Antipodal and Orthogonal Spherical Degrees, the Hairy Ball Theorem, and Sphere Tangent Bundles |
| `HopfAvoidability` | 100 | Hopf's Zero-Index Avoidability Theorem and Radial Push-Off Perturbations |
| `IndexPullback` | 34 | Homeomorphism Pullback Invariance, Subsingleton Models, and Discrete Realizations |
| `IntervalDegree` | 66 | Interval Brouwer Degree and One-Dimensional Axiomatic Uniqueness |
| `IterateDegreeParity` | 10 | Iterate Degree Parity and the Krasnoselskii–Zabreiko Index |
| `KelloggUniqueness` | 9 | Kellogg's Uniqueness Theorem in the Schauder Fixed-Point Theorem |
| `KuhnSimplex` | 87 | Kuhn Simplicial Subdivisions and Cubical Sperner Determinants |
| `KuratowskiMeasure` | 78 | Kuratowski Measure of Noncompactness and Condensing Operators |
| `LeCalvezIndex` | 26 | Le Calvez's Surface Fixed-Point Index Sequence, Zeta Polynomial, and Dold Congruences |
| `LefschetzHopf` | 32 | Graded Lefschetz Traces, Macdonald's Symmetric-Power Formula, and 2D Square ENR Realizations |
| `LeraySchauderIndex` | 50 | Granas–Leray–Schauder Fixed-Point Index and Finite-Fixed-Point Approximation |
| `Linearization` | 28 | Target Connected Components, Linear Equivalence Transfer, and Fréchet Linearization |
| `LinearizationIndex` | 12 | Fréchet Linearization and Finite-Rank Projection Formulas for the Leray–Schauder Index |
| `MawhinContinuation` | 17 | Mawhin Coincidence Degree Continuation Theorem |
| `MonchFixedPoint` | 20 | Mönch's Fixed Point Theorem in Banach Spaces |
| `MultivaluedIndex` | 62 | Schirmer Fixed-Point Index for Continuous Multivalued Maps |
| `MultivaluedNielsen` | 57 | Multivalued Lift-Factor Classes, Nielsen Numbers, and Staecker Orbit Decomposition |
| `NeighborhoodRetract` | 87 | Neighborhood Retracts, Fixed-Point Index Commutativity, and Presentation Independence |
| `OrientedMap` | 86 | Oriented Maps, Fréchet Jacobians, and Character-Twisted Fiber Degrees |
| `OstrowskiLinearRate` | 19 | Attracting Fixed Points and Ostrowski's Exact Linear Convergence Rate Theorem |
| `OstrowskiStability` | 30 | Ostrowski's Local Linear Convergence Theorem and Adapted Iterate Norms |
| `ProductDegree` | 32 | Product Multiplicativity, Skew-Product Factorization, and Linear Orientation Sign |
| `ProductDomain` | 41 | Euclidean Product Domains, Skew-Product Maps, and Block Permutations |
| `ProductSperner` | 8 | Product Multiplicativity of the Kuhn Cubical Sperner Index |
| `RadialCone` | 24 | Radial Cone Extension and Spherical Topological Degree |
| `RealDegree` | 44 | Global Real Brouwer Degree and Simple-Root Derivative Sign Formula |
| `RegularApproximation` | 9 | Smooth Regular Approximation and Equivalence of Brouwer Degree Theories |
| `RegularEquivariant` | 64 | Regular Equivariant Brouwer Degree and Fixed-Subspace Jacobian Signs |
| `RegularValue` | 21 | Regular-Value Jacobian-Sign Sum and Poincaré–Hopf Formulas on Balls and Boxes |
| `SignDichotomy` | 22 | Topological Component Sign Dichotomy |

### Granas–Leray–Schauder Local Fixed-Point Index on Metrizable ANRs

`PaperLib.Dynamics.FixedPoints.ANRIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/ANRIndex.lean) · 52 public theorems · 8 definitions · 1,139 lines

Flags: 1 formalization caveat

Compact and local-compact admissibility for locally defined maps and homotopies on arbitrary topological spaces, the presentation-independent Granas–Leray–Schauder local fixed-point index `Dynamics.anrFixedPointIndex` on metrizable ANRs ($\mathrm{ANR}(\mathfrak{M})$), its full axiomatic suite (normalization, additivity, homotopy invariance, existence, excision, exact Granas single-factor compact commutativity without extra composition-compactness hypotheses, and local-inverse / homeomorphism conjugation), agreement with `Dynamics.leraySchauderIndex` on normed spaces and open normed subsets, retraction invariance across metrizable ANRs, and global index-$1$ normalization on compact contractible ANRs and nonempty compact convex metrizable subsets.

**Main declarations**

- `Dynamics.IsCompactAdmissibleMapOn`, `Dynamics.IsLocallyCompactAdmissibleMapOn`, `Dynamics.IsCompactAdmissibleMapHomotopyOn`, `Dynamics.isCompactAdmissibleMapOn_iff_isCompactAdmissibleOn`
- `Dynamics.anrFixedPointIndex`, `Dynamics.anrFixedPointIndex_eq_leraySchauderIndex`, `Dynamics.anrFixedPointIndex_eq_leraySchauderIndex_of_continuousOn`, `Dynamics.anrFixedPointIndex_eq_leraySchauderIndex_of_normedSpace`, `Dynamics.anrFixedPointIndex_open_normed`
- `Dynamics.anrFixedPointIndex_const_of_mem`, `Dynamics.anrFixedPointIndex_const_of_notMem`, `Dynamics.anrFixedPointIndex_empty`, `Dynamics.anrFixedPointIndex_congr_eqOn`, `Dynamics.anrFixedPointIndex_additivity`, `Dynamics.anrFixedPointIndex_eq_sum`, `Dynamics.anrFixedPointIndex_homotopy`, `Dynamics.exists_fixedPoint_of_anrFixedPointIndex_ne_zero`, `Dynamics.anrFixedPointIndex_eq_zero_of_no_fixedPoint`, `Dynamics.anrFixedPointIndex_excision`, `Dynamics.anrFixedPointIndex_excision_of_locallyCompact`, `Dynamics.anrFixedPointIndex_comp_eq`, `Dynamics.anrFixedPointIndex_comp_eq_of_closure_subset`, `Dynamics.anrFixedPointIndex_comp_eq_of_left_compact`, `Dynamics.anrFixedPointIndex_conj_of_local_inv`, `Dynamics.anrFixedPointIndex_conj_of_continuous_inv`, `Dynamics.anrFixedPointIndex_conj_homeomorph`
- `Dynamics.anrFixedPointIndex_retract_eq`, `Dynamics.anrFixedPointIndex_univ_eq_one_of_contractible`, `Dynamics.anrFixedPointIndex_univ_eq_one_of_convex`

**Literature-linked results**

- *theorem, exact match* — Establishes agreement of the ANR fixed-point index with the normed Leray-Schauder index, presentation independence, and local congruence. (4 declarations; Granas 1972; Granas & Dugundji 2003)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Granas 1972](https://doi.org/10.24033/bsmf.1737), *The Leray-Schauder index and the fixed point theory for arbitrary ANRs*


### Basic Maps, Representation Equivariant Degrees, and Odd-Multiplicity Product Expansion

`PaperLib.Dynamics.FixedPoints.BasicDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/BasicDegree.lean) · 70 public theorems · 6 definitions · 880 lines

This module formalizes the antipodal basic map $b_V = -\mathrm{Id}_V$ (`Dynamics.basicMap`), the orbit-type fixed-point dimension $\dim_k V^{(L)}$ (`Dynamics.orbitTypeFixedFinrank`), the axiomatic and canonical basic degrees $\deg_V \in A(G)$ (`Dynamics.IsBasicDegreeElement`, `Dynamics.canonicalBasicDegree`) of finite-dimensional real $G$-representations in the Burnside ring $A(G)$ of a finite group $G$, their identification with `Dynamics.regularEquivariantDegree` of $-\mathrm{Id}_V$ on $B_1(0)$, maximal-orbit-type coefficient constraints, involutivity ($(\deg_V)^2 = 1_{A(G)}$), the odd-multiplicity product expansion across negative eigenvalues, and explicit evaluations on trivial and $\mathbb{Z}^\times$ reflection representations.

**Main declarations**

- `Dynamics.basicMap`, `Dynamics.orbitTypesIn`, `Dynamics.orbitTypeFixedFinrank`: the antipodal map $-\mathrm{Id}_V$, orbit types occurring in $V \setminus \{0\}$, and well-defined orbit-type fixed-subspace dimensions $\dim_k V^{(L)}$ on finite-dimensional $k$-representations.
- `Dynamics.IsBasicDegreeElement`, `Dynamics.IsBasicDegreeElement.unique`, `Dynamics.IsBasicDegreeElement.coeff_recurrence`, `Dynamics.IsBasicDegreeElement.coeff_eq_of_maximal`, `Dynamics.IsBasicDegreeElement.sq_eq_one`, `Dynamics.basicDegree_prod_pow_eq_prod_filter_odd`, `Dynamics.basicDegree_product_expansion_odd_filter`: basic degree elements in $A(G)$, maximal orbit-type coefficient constraints, involutivity, and odd-multiplicity product reduction.
- `Dynamics.canonicalBasicDegree`, `Dynamics.regularEquivariantDegree_basicMap_ball`, `Dynamics.canonicalBasicDegree_coeff_recurrence`, `Dynamics.canonicalBasicDegree_sq_eq_one`, `Dynamics.canonicalBasicDegree_units_int_real`: canonical basic degree reconstructed via `BurnsideRing.ofMarks`, identification with $G\text{-}\deg_{\mathrm{reg}}(-\mathrm{Id}_V, B_1(0))$, and explicit $\mathbb{Z}^\times$ reflection evaluation $(\mathbb{Z}^\times) - (\{1\})$.

**Literature-linked results**

- *theorem, exact match* — Proves Burnside-mark uniqueness, coefficient recurrence, and maximal-orbit-type parity rules for representation basic degrees. (4 declarations; Balanov, Krawcewicz, Rybicki & Steinlein 2010; Balanov, Krawcewicz & Ruan 2006; Ize & Vignoli 2003)

**Sources**: [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*; [Balanov, Krawcewicz & Ruan 2006](https://doi.org/10.3934/dcds.2006.15.983), *Applied equivariant degree, part I: An axiomatic approach to primary degree*


### Fixed-Submodule Brouwer Restrictions, Admissible Equivariant Degree, and Borsuk Parity

`PaperLib.Dynamics.FixedPoints.BorsukParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/BorsukParity.lean) · 59 public theorems · 16 definitions · 1,046 lines

Flags: 1 formalization caveat

This module formalizes fixed-submodule restrictions $(f^H, \Omega^H)$ on $V^H$, fixed-point Brouwer degree theories (`Dynamics.FixedPointBrouwerTheory`), admissible $G$-equivariant degree theories (`Dynamics.AdmissibleEquivariantDegreeTheory`), the Burnside-mark construction from classical Brouwer degrees, the 1D $\mathbb{Z}^\times$ Borsuk parity theorem on $\mathbb{R}$, the Brouwer-backed $\mathbb{Z}^\times$-equivariant degree on $\mathbb{R}$, and geometric witnesses contrasting non-normal $-\mathrm{Id}_{\mathbb{R}}$ with the regular normal cubic map $x^3 - x$.

**Main declarations**

- `Dynamics.fixedSubmoduleDomain`, `MulAction.IsEquivariant.restrictFixedSubmodule`, `Dynamics.IsAdmissibleGPair.isAdmissiblePair_restrictFixedSubmodule`, `Dynamics.IsAdmissibleGHomotopy.isAdmissibleHomotopy_restrictFixedSubmodule`: restrictions of domains, equivariant maps, admissible $G$-pairs, and admissible $G$-homotopies to $V^H$.
- `Dynamics.FixedPointBrouwerTheory`, `Dynamics.AdmissibleEquivariantDegreeTheory`, `Dynamics.AdmissibleEquivariantDegreeTheory.ofFixedPointBrouwerTheory`, `Dynamics.brouwerFixedPointBrouwerTheory`: axiomatic theories and Burnside-mark construction.
- `Dynamics.dvd_brouwerDegreeZero_sub_ite_units_int`, `Dynamics.unitsIntRealBrouwerEquivariantDegreeTheory`, `Dynamics.isRegularNormalMap_cubic_annulus_units_int`: 1D Borsuk parity, $\mathbb{Z}^\times$ equivariant degree on $\mathbb{R}$, and regular normal cubic witness on a symmetric annulus.

**Literature-linked results**

- *theorem, close match* — Proves fixed-submodule admissibility, equivariant zero existence with stabilizer bounds, and determination of admissible G-degrees by fixed-subspace Brouwer degrees. (4 declarations; Balanov, Krawcewicz, Rybicki & Steinlein 2010; Balanov, Krawcewicz & Ruan 2006)

**Sources**: [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*; [Balanov, Krawcewicz & Ruan 2006](https://doi.org/10.3934/dcds.2006.15.983), *Applied equivariant degree, part I: An axiomatic approach to primary degree*


### General Center-Stable Null Set Theorem on $C^1$ Manifolds

`PaperLib.Dynamics.FixedPoints.CenterStableManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/CenterStableManifold.lean) · 16 public theorems · 2 definitions · 1,457 lines

This module proves the general (non-symmetric) Center-Stable Null Set and Unstable Fixed-Point Avoidance Theorem on $C^1$ manifolds (Shub 1987; Lee et al. 2019), together with the basis-independent determinant characterization of $C^1$ local diffeomorphisms, verified under standard Lean axioms.

**Main declarations**

- `Dynamics.unstableFixedPoints`, `Dynamics.unstableFixedPoints_def`, `Dynamics.mem_unstableFixedPoints_iff`: unstable fixed-point locus.
- `Dynamics.mem_unstableFixedPoints_of_hasEigenvalue_real`, `Dynamics.mem_unstableFixedPoints_iff_exists_matrix_eigenvalue`, `Dynamics.mem_unstableFixedPoints_iff_exists_charpoly_root`: spectral characterizations.
- `Dynamics.isLocalDiffeomorphAt_iff_det_ne_zero`, `Dynamics.isLocalDiffeomorph_iff_forall_det_ne_zero`: determinant criterion for $C^1$ local diffeomorphisms.
- `Dynamics.isNullSet_preimage_of_isLocalDiffeomorph`, `Dynamics.riemannianVolume_preimage_eq_zero_of_isLocalDiffeomorph`: preimage nullity on Lindelöf $C^1$ manifolds (possibly with boundary or corners).
- `Dynamics.exists_open_localTrappedSet_measure_eq_zero_of_unstable`, `Dynamics.exists_open_localTrappedSet_isNullSet_of_unstable`: local center-stable null-set theorems without symmetry or invertibility.
- `Dynamics.isNullSet_convergentTo_unstableFixedPoints_of_isLocalDiffeomorph`, `Dynamics.riemannianVolume_convergentTo_unstableFixedPoints_eq_zero`, `Dynamics.riemannianVolume_convergentTo_unstableFixedPoints_of_det_ne_zero`: global exclusion on second-countable $C^1$ manifolds.
- `Dynamics.exists_open_localTrappedSet_measure_eq_zero_nonsymmetric_unstable`, `Dynamics.pos_localTrappedSet_measure_rotation_witness`: spiral and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Shub / Lee-Panageas-Piliouras-Simchowitz-Jordan-Recht theorem that the basin of convergence to unstable fixed points of a C^1 local diffeomorphism on a manifold has Riemannian volume zero. (4 declarations; Lee, Panageas, Piliouras et al. 2019; Shub 1987; Kelley 1967)

**Sources**: [Shub 1987](https://doi.org/10.1007/978-1-4757-1947-5), *Global Stability of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Lee, Panageas, Piliouras et al. 2019](https://doi.org/10.1007/s10107-019-01374-3), *First-order methods almost always avoid strict saddle points*; [Kelley 1967](https://doi.org/10.1016/0022-247x(67)90061-3), *Stability of the center-stable manifold*


### Local Center-Stable Measure-Zero Theorem for Symmetric Unstable Fixed Points

`PaperLib.Dynamics.FixedPoints.CenterStableNull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/CenterStableNull.lean) · 9 public theorems · 0 definitions · 741 lines

This module proves that if a $C^1$ self-map $f \colon E \to E$ on a finite-dimensional real inner product space has a fixed point $p$ whose Fr\'echet derivative $Df(p)$ is self-adjoint and admits an eigenvalue $\lambda$ with $|\lambda| > 1$, then $p$ has an open neighborhood $B$ whose locally trapped set $\{x \in B \mid \forall n \in \mathbb{N},\; f^{[n]}(x) \in B\}$ has additive Haar measure zero. Notably, no invertibility of $Df(p)$ is required.

**Main declarations**

- `Dynamics.exists_open_localTrappedSet_measure_eq_zero_of_isSymmetric_unstable`: local center-stable measure-zero theorem at a fixed point with symmetric derivative and an unstable eigenvalue $|\lambda| > 1$, without assuming invertibility of $Df(p)$.
- `Dynamics.addHaar_convergentTo_compact_unstable_eq_zero`: compact-covering exclusion theorem for orbits converging to a compact set of symmetric unstable fixed points under a $C^1$ map whose preimages preserve additive Haar null sets.
- `Dynamics.isSymmetric_fderiv_gradient`, `Dynamics.isSymmetric_fderiv_gradStep`: symmetry of the Fr\'echet derivatives of the gradient and gradient-descent step of a $C^2$ real-valued function.
- `Dynamics.addHaar_convergentTo_compact_unstable_gradStep_eq_zero`, `Dynamics.addHaar_convergentTo_compact_strictSaddle_gradStep_eq_zero`: gradient-descent measure-zero exclusion corollaries for compact sets of unstable critical points and strict saddles.
- `Dynamics.exists_open_localTrappedSet_measure_eq_zero_saddleMap`, `Dynamics.exists_open_localTrappedSet_measure_eq_zero_rankOneUnstable`, `Dynamics.pos_localTrappedSet_measure_contractionMap`: concrete witnesses for a hyperbolic saddle, a non-invertible rank-one unstable linear map, and a sharpness contraction showing that $|\lambda| > 1$ cannot be relaxed.

**Literature-linked results**

- *theorem, exact match* — Proves Lebesgue/Haar measure-zero of locally trapped sets and convergence basins for symmetric unstable fixed points and gradient-descent strict saddles. (4 declarations; Lee, Panageas, Piliouras et al. 2019; Shub 1987)

**Sources**: [Shub 1987](https://doi.org/10.1007/978-1-4757-1947-5), *Global Stability of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Lee, Panageas, Piliouras et al. 2019](https://doi.org/10.1007/s10107-019-01374-3), *First-order methods almost always avoid strict saddle points*


### Compact Equivariant Perturbations, A Priori Bounds, and Open Annuli

`PaperLib.Dynamics.FixedPoints.CompactPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/CompactPerturbation.lean) · 44 public theorems · 4 definitions · 498 lines

This module develops the topological and equivariant degree theory of compact perturbations, *a priori* bound homotopies, and open annuli for equivariant nonlinear problems on real normed $G$-representations. We formalize compact image closures (`Dynamics.HasCompactImageClosure`), one-parameter compact perturbations (`Dynamics.compactPerturbation`) with compactness of zero and fixed-point loci, the *a priori* bound homotopy family (`Dynamics.aPrioriFamily`) with normalization and Kronecker fixed-point existence on balls, and open annuli (`Dynamics.openAnnulus`) with annulus degree difference formulas and existence of nontrivial $H_0$-fixed points for both axiomatic and regular equivariant Brouwer degrees.

**Main declarations**

- `Dynamics.HasCompactImageClosure`, `Dynamics.compactPerturbation`, `Dynamics.isCompact_zeros_of_compactPerturbation`, `Dynamics.isCompact_fixedPoints_of_hasCompactImageClosure`: compact image closures and compactness of zero and fixed-point sets.
- `Dynamics.aPrioriFamily`, `Dynamics.aPrioriFamily_isAdmissibleGHomotopy`, `Dynamics.equivariantDegree_aPrioriFamily_eq_one`, `Dynamics.equivariantDegree_aPriori_ball_eq_one`, `Dynamics.exists_fixedPoint_of_aPriori_bound_ball`: the homotopy $\mathscr{F}_t(x) = x - t F(x)$, admissibility under *a priori* bounds on $B_R(0)$, degree normalization to $1_{A(G)}$, and the equivariant *a priori* bound fixed-point theorem.
- `Dynamics.openAnnulus`, `Dynamics.equivariantDegree_openAnnulus_eq_sub`, `Dynamics.equivariantDegree_openAnnulus_eq_one_sub`, `Dynamics.regularEquivariantDegree_openAnnulus_eq_sub`, `Dynamics.exists_nontrivial_fixedPoint_in_openAnnulus_of_one_sub`: the open annulus $\Omega(r, R) = \{x \in E \mid r < \|x\| < R\}$, annulus degree subtraction formulas, and existence of nonzero $H_0$-fixed points in $\Omega(r, R)$.

**Literature-linked results**

- *theorem, close match* — Proves zero-set compactness, equivariant admissibility of a priori bound homotopies, unit degree on balls, and fixed-point existence. (4 declarations; Leray & Schauder 1934; Balanov, Krawcewicz, Rybicki & Steinlein 2010; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*


### Nussbaum–Sadovskii Condensing Topological Degree and Schaefer Continuation

`PaperLib.Dynamics.FixedPoints.CondensingDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/CondensingDegree.lean) · 33 public theorems · 6 definitions · 537 lines

This module formalizes the Nussbaum–Sadovskii topological degree (`Dynamics.CondensingDegreeTheory`) for condensing perturbations $I - f$ on bounded open subsets of real normed vector spaces, proves its fundamental derived properties (Kronecker zero/fixed-point existence, contrapositive vanishing, empty-domain vanishing, excision, straight-line homotopy invariance, boundary determination, the Leray–Schauder / Schaefer radial continuation principle, and Sadovskii's closed-ball fixed-point consequence), constructs the canonical bridge from `Dynamics.BrouwerDegreeTheory`, and provides concrete examples on `ℝ` and `ℕ →ᵇ ℝ`.

**Main declarations**

- `Dynamics.IsCondensingAdmissible`, `Dynamics.IsCondensingHomotopy`, `Dynamics.IsCondensingDegree`, `Dynamics.CondensingDegreeTheory`, `Dynamics.condensingDegree`: admissible condensing pairs, collective condensing homotopies, characteristic predicate and typeclass, and canonical Nussbaum–Sadovskii topological degree `condensingDegree f U`.
- `Dynamics.condensingDegree_excision`, `Dynamics.isCondensingHomotopy_linearHomotopy`, `Dynamics.condensingDegree_eq_of_linearHomotopy_ne`, `Dynamics.condensingDegree_eq_of_eqOn_frontier`: excision, straight-line condensing homotopy invariance, and boundary determination.
- `Dynamics.exists_fixedPoint_of_leraySchauder_boundary`, `Dynamics.exists_fixedPoint_closedBall_of_isCondensingOn`: Leray–Schauder / Schaefer radial continuation and Sadovskii's closed-ball fixed-point theorem under `CondensingDegreeTheory`.
- `Dynamics.isCondensingDegree_brouwerDegreeZero_id_sub`, `Dynamics.instCondensingDegreeTheoryOfBrouwer`, `Dynamics.condensingDegree_eq_brouwerDegreeZero_id_sub`, `Dynamics.condensingDegree_real_halving_Ioo`: canonical lift from `BrouwerDegreeTheory` and concrete evaluation on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Kronecker fixed-point existence, additivity, excision, homotopy invariance, Leray-Schauder boundary continuation, and Sadovskii's fixed-point theorem on closed balls. (6 declarations; Nussbaum 1971; Sadovskii 1972; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; Schaefer 1966, *Topological Vector Spaces*; [Nussbaum 1971](https://doi.org/10.1007/bf02414948), *The fixed point index for local condensing maps*; [Sadovskii 1972](https://doi.org/10.1070/rm1972v027n01abeh001364), *Limit-Compact And Condensing Operators*


### Axiomatic Brouwer Degree Theory

`PaperLib.Dynamics.FixedPoints.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/Defs.lean) · 97 public theorems · 11 definitions · 967 lines

This module formalizes the Browder axiomatic characterization of the Brouwer topological degree on real normed vector spaces, together with admissible triples, admissible pairs, affine shifts, admissible homotopies, straight-line homotopies, and the fundamental derived properties of the degree: normalization, Kronecker existence of solutions and zeros, contrapositive vanishing, empty-domain vanishing, excision, finite pairwise disjoint additivity, target translation invariance, boundary determination, Poincaré–Bohl and Rouché boundary perturbation stability, and parametric continuity invariance.

**Main declarations**

- `Dynamics.IsAdmissibleTriple`, `Dynamics.IsAdmissiblePair`, `Dynamics.affineShift`: admissible triples `(f, U, p)`, admissible pairs `(f, U)` avoiding `0` on `frontier U`, and `affineShift`.
- `Dynamics.IsAdmissibleHomotopy`, `Dynamics.linearHomotopy`, `Dynamics.AdmissibleLinearHomotopy`: admissible homotopies `(H, y)` on `U` and straight-line homotopies `(1 - t) • f x + t • g x`.
- `Dynamics.BrouwerDegreeTheory`, `Dynamics.IsBrouwerDegree`, `Dynamics.brouwerDegree`, `Dynamics.brouwerDegreeZero`: characteristic typeclass, predicate, and canonical degrees on `E`.
- `Dynamics.brouwerDegree_empty`, `Dynamics.brouwerDegree_excision`, `Dynamics.brouwerDegree_eq_sum_of_pairwiseDisjoint`: empty-domain degree, excision, and finite pairwise disjoint additivity.
- `Dynamics.exists_mem_and_eq_of_brouwerDegree_ne_zero`, `Dynamics.brouwerDegree_eq_of_eq_on_frontier`, `Dynamics.brouwerDegree_eq_of_norm_sub_lt_on_frontier`: Kronecker existence, boundary determination, and Poincaré–Bohl / Rouché perturbation invariance.

**Literature-linked results**

- *theorem, close match* — Establishes foundational equivalences between admissible triples and zero-admissible pairs and closure under affine shifts. (4 declarations; Browder 1983; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Hyperbolic Fixed-Point Signs, Dold Congruences, and Logarithmic Recurrences

`PaperLib.Dynamics.FixedPoints.DoldCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/DoldCongruence.lean) · 90 public theorems · 15 definitions · 841 lines

Flags: 2 formalization caveats

This module formalizes real diagonal hyperbolic eigenvalue tuples and their local fixed-point index parity under iteration (`Dynamics.diagCoordMap`, `Dynamics.IsHyperbolicEigenvalues`, `Dynamics.hyperbolicIndexSign`, `Dynamics.hyperbolicIterateIndexSign`), arithmetic Dold congruences and unique integer Dold exponents via Möbius inversion (`Dynamics.moebiusDivisorSum`, `Dynamics.divisorLinearSum`, `Dynamics.doldExponentInt`, `Dynamics.doldExponent`, `Dynamics.IsDoldCongruent`, `Dynamics.dold_congruence_tfae`), topological fixed-point index additivity and Dold congruence closure along isolated periodic orbits (`Dynamics.cyclicOrbitIterateSeq`, `Dynamics.IsFixedPointIndex.apply_iterate_mul_eq_cyclicOrbitIterateSeq`, `Dynamics.isDoldCongruent_cyclicOrbitIterateSeq`), signed negative binomial / multichoose identities (`Ring.succ_mul_multichoose`, `BinomialRing.neg_one_pow_mul_choose_neg`), and formal logarithmic-derivative recurrences (`Ring.log_recurrence_iff_eq_multichoose`, `Dynamics.succ_mul_symProdIndex_eq_sum_iff_iterateIndex_succ_eq_sub_sum`).

**Main declarations**

- `Dynamics.diagCoordMap`, `Dynamics.IsHyperbolicEigenvalues`, `Dynamics.sigmaMinus`, `Dynamics.sigmaPlus`, `Dynamics.hyperbolicIndexSign`, `Dynamics.hyperbolicIterateIndexSign`, `Dynamics.hyperbolicIndexSign_pow_eq_hyperbolicIterateIndexSign`.
- `Dynamics.moebiusDivisorSum`, `Dynamics.divisorLinearSum`, `Dynamics.doldExponentInt`, `Dynamics.doldExponent`, `Dynamics.IsDoldCongruent`, `Dynamics.isDoldCongruent_iff_existsUnique_doldExponents`, `Dynamics.dold_congruence_tfae`.
- `Dynamics.hyperbolicDoldExponents`, `Dynamics.constDoldExponents`, `Dynamics.cyclicOrbitIterateSeq`, `Dynamics.cyclicOrbitDoldExponents`, `Dynamics.IsFixedPointIndex.apply_iterate_mul_eq_cyclicOrbitIterateSeq`, `Dynamics.isDoldCongruent_cyclicOrbitIterateSeq`.
- `Ring.succ_mul_multichoose`, `Ring.neg_one_pow_mul_choose_neg_eq_multichoose`, `BinomialRing.neg_one_pow_mul_choose_neg`, `Ring.succ_mul_multichoose_eq_sum`, `Ring.eq_multichoose_of_log_recurrence`, `Ring.log_recurrence_iff_eq_multichoose`, `Dynamics.succ_mul_symProdIndex_eq_sum_iff_iterateIndex_succ_eq_sub_sum`.

**Literature-linked results**

- *theorem, exact match* — Proves parity recurrence for hyperbolic iterate fixed-point indices and formal logarithmic binomial recurrences underlying Dold congruences. (3 declarations; Dold 1983)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Dold 1983](https://doi.org/10.1007/bf01394243), *Fixed point indices of iterated maps*


### One-Dimensional Dyadic Fixed-Point Index and Real Brouwer Degree

`PaperLib.Dynamics.FixedPoints.DyadicIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/DyadicIndex.lean) · 82 public theorems · 12 definitions · 871 lines

Flags: 1 formalization caveat

This module constructs the concrete one-dimensional dyadic fixed-point index `Dynamics.realFixedPointIndex` and Brouwer topological degree `Dynamics.realTopologicalDegree` on $\mathbb{R}$ via Heaviside step-sign differences, registers canonical `Dynamics.FixedPointIndexTheory ℝ` and `Dynamics.TopologicalDegreeTheory ℝ` instances, proves the closed-form interval evaluation formulas `fixedPointIndex f (Ioo a b) = intervalStepDiff f a b` and `brouwerTopologicalDegree f (Ioo a b) = intervalStepDiff (displacementMap f) a b`, and exhibits valid and invalid dyadic cover witnesses on $\mathbb{R}$.

**Main declarations**

- `Dynamics.posStepSign`, `Dynamics.intervalStepDiff`: Heaviside step indicator $\mathbf{1}_{(0, \infty)}(y) \in \mathbb{Z}$ and interval step difference $\Delta_f(a, b)$.
- `Dynamics.dyadicPt`, `Dynamics.dyadicIcc`, `Dynamics.dyadicCellIndex`, `Dynamics.dyadicIndexSum`, `Dynamics.dyadicRefine`, `Dynamics.IsDyadicIndexCover`: dyadic grid points and cells, cell index sums, binary refinement, and dyadic index covers.
- `Dynamics.realFixedPointIndex`, `Dynamics.isFixedPointIndex_real`, `Dynamics.instFixedPointIndexTheoryReal`, `Dynamics.realTopologicalDegree`, `Dynamics.isTopologicalDegree_real`, `Dynamics.instTopologicalDegreeTheoryReal`: concrete realization of the fixed-point index and Brouwer topological degree on $\mathbb{R}$.
- `Dynamics.realFixedPointIndex_Ioo_eq_intervalStepDiff`, `Dynamics.fixedPointIndex_Ioo_eq_intervalStepDiff`, `Dynamics.realTopologicalDegree_Ioo_eq`, `Dynamics.brouwerTopologicalDegree_Ioo_eq`: closed-form interval evaluation on $(a, b)$.

**Literature-linked results**

- *theorem, close match* — Proves local constancy and telescoping additivity of dyadic interval step-sign differences. (3 declarations; Granas & Dugundji 2003; Zeidler 1990)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*


### Equivariant Brouwer Degree Theory, Regular Normal Maps, and Burnside Recurrence

`PaperLib.Dynamics.FixedPoints.EquivariantDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/EquivariantDegree.lean) · 95 public theorems · 12 definitions · 1,046 lines

This module develops the axiomatic foundation of the $G$-equivariant Brouwer degree valued in the Burnside ring $A(G)$ of a finite group $G$: the $H$-fixed submodule `Dynamics.fixedSubmodule`, admissible $G$-pairs (`Dynamics.IsAdmissibleGPair`) and $G$-homotopies (`Dynamics.IsAdmissibleGHomotopy`) with boundary approximation stability, normal (`Dynamics.IsNormalIn`) and regular normal (`Dynamics.IsRegularNormalMap`) $C^1$ equivariant maps, mark-additive splitting and upward vanishing of `BurnsideRing.ofMarks`, axiomatic $G$-equivariant degree theories (`Dynamics.EquivariantDegreeTheory`) with suspension, multiplicativity, and uniqueness via Burnside recurrence, and concrete realizations via `Dynamics.invariantZeroDegree` and $G = \mathbb{Z}^\times$ on $\mathbb{R}$.

**Main declarations**

- `Dynamics.fixedSubmodule`: the $H$-fixed submodule $V^H \le V$ of a linear $G$-representation.
- `Dynamics.IsAdmissibleGPair`, `Dynamics.IsAdmissibleGHomotopy`, `Dynamics.isAdmissibleGHomotopy_linear_of_norm_sub_lt`, `Dynamics.isAdmissibleGPair_of_norm_sub_lt`: admissible $G$-pairs, admissible $G$-homotopies, and stability under equivariant boundary approximations.
- `Dynamics.IsNormalIn`, `Dynamics.IsRegularNormalMap`, `Dynamics.isRegularNormalMap_id_ball`: normality in $(V^H)^\perp$ near zeros and regular normal $C^1$ equivariant maps.
- `BurnsideRing.ofMarks_add_mark`, `BurnsideRing.ofMarks_add_of_mark_eq`, `BurnsideRing.ofMarks_sum_of_mark_eq`, `BurnsideRing.coeff_eq_zero_of_recurrence_of_forall_ge`: mark-shift additivity and upward vanishing of the Burnside downward recurrence operator.
- `Dynamics.EquivariantDegreeTheory`, `Dynamics.SatisfiesSuspension`, `Dynamics.SatisfiesMultiplicativity`, `Dynamics.invariantZeroSet`, `Dynamics.invariantZeroDegree`, `Dynamics.equivariantDegree_unique_of_recurrence`, `Dynamics.invariantZeroEquivariantDegreeTheory`, `Dynamics.unitsIntRealEquivariantDegreeTheory`: axiomatic $G$-equivariant degree theories valued in $A(G)$, mark criteria, uniqueness via Burnside recurrence, and concrete realizations.

**Literature-linked results**

- *theorem, close match* — Proves Burnside-ring mark-to-coefficient inversion recurrences and H-fixed-subspace invariance of equivariant maps. (3 declarations; Balanov, Krawcewicz, Rybicki & Steinlein 2010; tom Dieck 1987)

**Sources**: [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*; [Balanov, Krawcewicz & Ruan 2006](https://doi.org/10.3934/dcds.2006.15.983), *Applied equivariant degree, part I: An axiomatic approach to primary degree*


### Cubical Sperner Refinement and the Euclidean Brouwer Degree

`PaperLib.Dynamics.FixedPoints.EuclideanDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/EuclideanDegree.lean) · 53 public theorems · 12 definitions · 1,005 lines

Flags: 1 formalization caveat

Construction of the $d$-dimensional cubical Sperner fixed-point index and Brouwer topological degree on `Fin d → ℝ` and `EuclideanSpace ℝ (Fin d)`, the `[ProperSpace E]` bridge to Browder's axioms, and the canonical `Dynamics.BrouwerDegreeTheory (EuclideanSpace ℝ (Fin d))` instance.

**Main declarations**

- `Dynamics.dyadicPoint`, `Dynamics.dyadicCube`, `Dynamics.IsSignSeparatedOn`, `Dynamics.mapLabeling`, `Dynamics.cubicalIndexSum`, `Dynamics.IsCubicalIndexCover`.
- `Dynamics.piFixedPointIndex`, `Dynamics.euclideanFixedPointIndex`, `Dynamics.IsTopologicalDegree.isBrouwerDegree`, `Dynamics.instBrouwerDegreeTheoryEuclideanSpace`.

**Literature-linked results**

- *theorem, close match* — Proves vanishing on sign-separated cubes and exact invariance of the cubical Sperner index sum under dyadic subdivision. (3 declarations; Kuhn 1960; Browder 1983)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Brouwer Topological Degree and Fixed-Point Index

`PaperLib.Dynamics.FixedPoints.FixedPointIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/FixedPointIndex.lean) · 122 public theorems · 22 definitions · 1,063 lines

Axiomatic foundations of the Brouwer topological degree on topological additive groups and the fixed-point index on topological spaces: displacement maps and homotopies, zero and $n$-iterate fixed-point loci, admissibility predicates, `Dynamics.IsTopologicalDegree`, `Dynamics.TopologicalDegreeTheory`, `Dynamics.IsFixedPointIndex`, `Dynamics.FixedPointIndexTheory`, conjugate iteration, compact fixed-point sets, the involutive `Dynamics.displacementTransfer` / `Dynamics.displacementEquiv` bridge, excision, vanishing, finite `Finset` additivity, and concrete admissibility and non-tautology witnesses on $\mathbb{R}$.

**Main declarations**

- `Dynamics.displacementMap`, `Dynamics.displacementHomotopy`, `Dynamics.degreeZeroLocus`, `Dynamics.homotopyZeroLocus`, `Dynamics.iterateFixedLocus`, `Dynamics.homotopyIterateFixedLocus`.
- `Dynamics.IsDegreeAdmissiblePair`, `Dynamics.IsDegreeAdmissibleHomotopy`, `Dynamics.IsIterateAdmissiblePair`, `Dynamics.IsIterateAdmissibleHomotopy`, `Dynamics.IsIterateAdmissibleHomotopy.at_mem`, `at_zero`, `at_one`.
- `Dynamics.IsTopologicalDegree`, `Dynamics.TopologicalDegreeTheory`, `Dynamics.brouwerTopologicalDegree`, `Dynamics.instIsTopologicalDegreeBrouwer`, `Dynamics.IsFixedPointIndex`, `Dynamics.FixedPointIndexTheory`, `Dynamics.fixedPointIndex`, `Dynamics.instIsFixedPointIndex`, `Dynamics.displacementTransfer`, `Dynamics.displacementEquiv`.
- `Dynamics.IsFixedPointIndex.excision`, `Dynamics.IsFixedPointIndex.apply_eq_sum`, `Dynamics.IsTopologicalDegree.excision`, `Dynamics.IsTopologicalDegree.apply_eq_sum`.

**Literature-linked results**

- *theorem, close match* — Establishes involutivity of displacement maps I - f and compactness of admissible zero and fixed-point loci. (3 declarations; Dold 1995; Granas & Dugundji 2003)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Equivariant Galerkin Approximation and Compact Perturbation Degree

`PaperLib.Dynamics.FixedPoints.GalerkinApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/GalerkinApproximation.lean) · 84 public theorems · 20 definitions · 1,096 lines

Flags: 1 formalization caveat

This module develops $G$-equivariant Galerkin approximation schemes on real inner product spaces with isometric linear $G$-actions, establishes eventual admissibility of finite-dimensional Galerkin maps and transition/refinement homotopies for compact $G$-equivariant perturbations $x \mapsto x - K(x)$, and proves stabilization, scheme independence, homotopy invariance, additivity, and Kronecker fixed-point existence for the resulting Galerkin degree.

**Main declarations**

- `Dynamics.EquivariantGalerkinScheme`, `proj`, `projSub`, `shift`, `sup`: nested finite-dimensional $G$-invariant Galerkin schemes, orthogonal projections, and joins.
- `slice`, `galerkinMap`, `eventually_isAdmissibleGPair_galerkin`: domain slices, Galerkin maps $x \mapsto x - P_n K(x)$, and eventual $G$-admissibility.
- `inclSucc`, `complement`, `splitSuccEquiv`, `galerkinTransition`, `galerkinRefinement`, `eventually_isAdmissibleGHomotopy_galerkin`, `eventually_isAdmissibleGHomotopy_refinement`: orthogonal step splittings and eventual admissibility of transition and refinement homotopies.
- `Dynamics.GalerkinDegreeFamily`, `Dynamics.galerkinDegree`, `Dynamics.eventuallyConst_degAt`, `Dynamics.galerkinDegree_eq_of_schemes`, `Dynamics.galerkinDegree_homotopy`, `Dynamics.galerkinDegree_additivity`, `Dynamics.exists_fixedPoint_of_galerkinDegree_ne_zero`: stabilization, scheme independence, homotopy invariance, additivity, and fixed-point existence.
- `Dynamics.unitsIntFin2GalerkinScheme`, `Dynamics.invariantZeroGalerkinDegreeFamily`: concrete non-vacuity witnesses on $\mathbb{R}^2$ with $\mathbb{Z}^\times$ reflection action.

**Literature-linked results**

- *theorem, close match* — Proves pointwise approximation convergence and G-equivariance of orthogonal Galerkin projections. (3 declarations; Balanov, Krawcewicz, Rybicki & Steinlein 2010; Leray & Schauder 1934; Zeidler 1990)

**Sources**: [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*


### Local Spherical Gauss Map, Isolated-Zero Gauss Index, and Hopf Excision

`PaperLib.Dynamics.FixedPoints.GaussMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/GaussMap.lean) · 36 public theorems · 2 definitions · 987 lines

Flags: 2 formalization caveats

This module defines the normalized local spherical Gauss map `PaperLib.Dynamics.localGaussMap` on the unit sphere `Metric.sphere (0 : E) 1` of any real normed space `E` and the isolated-zero local Gauss index `PaperLib.Dynamics.localGaussIndex` on `[Dynamics.BrouwerDegreeTheory E]` (including `EuclideanSpace ℝ (Fin d)` via `Dynamics.instBrouwerDegreeTheoryEuclideanSpace`).

**Main declarations**

- `PaperLib.Dynamics.localGaussMap`, `PaperLib.Dynamics.localGaussMap_of_ne_zero`, `PaperLib.Dynamics.coe_localGaussMap_of_ne_zero`, `PaperLib.Dynamics.localGaussMap_of_eq_zero`, `PaperLib.Dynamics.localGaussMap_congr_sphere`, `PaperLib.Dynamics.localGaussMap_smul_pos`, `PaperLib.Dynamics.localGaussMap_sub_self`, `PaperLib.Dynamics.localGaussMap_id`, `PaperLib.Dynamics.localGaussMap_const`, `PaperLib.Dynamics.continuous_localGaussMap`, `PaperLib.Dynamics.continuousOn_uncurry_localGaussMap`: normalized local spherical Gauss map and its algebraic and continuity properties.
- `PaperLib.Dynamics.sphericalDegree_localGaussMap_eq_brouwerDegree_ball`, `PaperLib.Dynamics.sphericalDegree_localGaussMap_eq_zero_of_forall_ne_zero`, `PaperLib.Dynamics.sphericalDegree_localGaussMap_eq_of_forall_annulus_ne_zero`, `PaperLib.Dynamics.sphericalDegree_localGaussMap_eq_of_forall_line_ne_zero`: Gauss-map Brouwer degree identity, nonvanishing-ball vanishing, annular radius invariance, and straight-line sphere homotopy invariance.
- `PaperLib.Dynamics.localGaussIndex`, `PaperLib.Dynamics.localGaussIndex_of_not_exists`, `PaperLib.Dynamics.localGaussIndex_eq_sphericalDegree_localGaussMap`, `PaperLib.Dynamics.localGaussIndex_eq_brouwerDegree_ball`, `PaperLib.Dynamics.localGaussIndex_congr_nhds`, `PaperLib.Dynamics.localGaussIndex_smul_pos`, `PaperLib.Dynamics.localGaussIndex_eq_zero_of_ne_zero`, `PaperLib.Dynamics.localGaussIndex_sub_self`, `PaperLib.Dynamics.localGaussIndex_id`, `PaperLib.Dynamics.localGaussIndex_const_of_ne_zero`, `PaperLib.Dynamics.localGaussIndex_zero_of_nontrivial`: isolated-zero local Gauss index, characterizations, germ invariance, vanishing laws, and normalization.
- `PaperLib.Dynamics.brouwerDegree_punctured_eq_zero`, `PaperLib.Dynamics.brouwerDegree_eq_sum_localGaussIndex`, `PaperLib.Dynamics.sum_localGaussIndex_eq_brouwerDegree_of_forall_line_ne_zero`, `PaperLib.Dynamics.sum_localGaussIndex_eq_brouwerDegree_of_inner_pos`: Hopf punctured-domain vanishing, index-sum formula, and outward boundary homotopy.
- `PaperLib.Dynamics.localGaussIndex_eq_sign_det_of_hasFDerivAt`, `PaperLib.Dynamics.localGaussIndex_euclideanSkewProdMap`, `PaperLib.Dynamics.localGaussIndex_euclideanProdMap`, `PaperLib.Dynamics.localGaussIndex_euclideanSkewProdMap_linear`, `PaperLib.Dynamics.localGaussIndex_euclideanProdMap_sub_self`, `PaperLib.Dynamics.localGaussIndex_euclideanProdMap_id`: Fréchet linearization and skew-product, Cartesian-product, linear-fiber, and radial outward factorization on Euclidean spaces.

**Literature-linked results**

- *theorem, exact match* — Proves the Gauss-map Brouwer degree identity, radius invariance on zero-free annuli, germ invariance, vanishing away from zeros, normalization, Hopf punctured-domain vanishing and index-sum formula, Frechet linearization, and skew-product/linear-fiber index factorization. (14 declarations; Krasnosel’skiĭ & Zabreĭko 1984; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Antipodal and Orthogonal Spherical Degrees, the Hairy Ball Theorem, and Sphere Tangent Bundles

`PaperLib.Dynamics.FixedPoints.HairyBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/HairyBall.lean) · 44 public theorems · 9 definitions · 584 lines

This module evaluates the spherical topological degree of the antipodal map (`Dynamics.sphericalAntipodalMap`, `Dynamics.sphericalDegree_sphericalAntipodalMap`) and of linear isometric equivalences (`Dynamics.sphericalIsometryMap`, `Dynamics.sphericalDegree_sphericalIsometryMap`) on the Euclidean unit sphere, proves the Hairy Ball Theorem on even-dimensional unit spheres $S^{2m} \subseteq \mathbb{R}^{2m+1}$ (`Dynamics.exists_mem_sphere_eq_zero_of_inner_eq_zero`, `Dynamics.exists_mem_sphere_eq_zero_of_continuousOn_inner_eq_zero`), formalizes the sphere tangent bundle total space `Dynamics.SphereTangentSpace` and its non-triviality / non-existence of nowhere-vanishing sections, fiberwise-injective trivializations, and tangent frames on $S^{2m}$ (`Dynamics.not_exists_continuous_section_sphereTangentSpace_ne_zero`, `Dynamics.not_exists_continuous_fiberwise_injective_sphereTangentSpace`, `Dynamics.not_exists_homeomorph_zero_preserving_sphereTangentSpace`, `Dynamics.not_exists_continuous_tangent_frame_sphere`), and constructs the canonical symplectic nowhere-vanishing tangent vector field and section on odd-dimensional spheres $S^{2m+1}$ (`Dynamics.oddSphereSymplecticField`, `Dynamics.oddSphereTangentSection`).

**Main declarations**

- `Dynamics.sphericalAntipodalMap`, `Dynamics.sphericalDegree_sphericalAntipodalMap`, `Dynamics.sphericalIsometryMap`, `Dynamics.sphericalDegree_sphericalIsometryMap`: antipodal and orthogonal sphere maps and their spherical degrees `(-1) ^ d` and `SignType.sign (det O)`.
- `Dynamics.exists_mem_sphere_eq_zero_of_inner_eq_zero`, `Dynamics.exists_mem_sphere_eq_zero_of_continuousOn_inner_eq_zero`: Hairy Ball Theorem on $S^{2m} \subseteq \mathbb{R}^{2m+1}$.
- `Dynamics.sphereTangentSet`, `Dynamics.SphereTangentSpace`, `Dynamics.sphereTangentProj`, `Dynamics.sphereTangentZeroSection`, `Dynamics.not_exists_continuous_section_sphereTangentSpace_ne_zero`, `Dynamics.not_exists_continuous_fiberwise_injective_sphereTangentSpace`, `Dynamics.not_exists_homeomorph_zero_preserving_sphereTangentSpace`, `Dynamics.not_exists_continuous_tangent_frame_sphere`: tangent bundle $TS^{d-1}$ and non-triviality of $TS^{2m}$ for $m \ge 1$.
- `Dynamics.oddSphereSymplecticField`, `Dynamics.inner_oddSphereSymplecticField_eq_zero`, `Dynamics.oddSphereSymplecticField_ne_zero_of_mem_sphere`, `Dynamics.oddSphereTangentSection`, `Dynamics.exists_continuous_section_sphereTangentSpace_odd_ne_zero`: nowhere-vanishing symplectic tangent field and section on $S^{2m+1}$.

**Literature-linked results**

- *theorem, exact match* — Proves deg(-Id_{S^{d-1}}) = (-1)^d, deg(O|_{S^{d-1}}) = sgn det(O), and the hairy ball theorem that every continuous tangent vector field on an even-dimensional sphere vanishes. (4 declarations; Dold 1995; Deimling 1985)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*


### Hopf's Zero-Index Avoidability Theorem and Radial Push-Off Perturbations

`PaperLib.Dynamics.FixedPoints.HopfAvoidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/HopfAvoidability.lean) · 100 public theorems · 17 definitions · 1,077 lines

Flags: 1 formalization caveat

Isolated and avoidable fixed points (germ and admissible-pair formulations), their locally compact Hausdorff bridge, Hopf's radial push-off homotopy, 1D triangular bump and sign-constancy/attractor criteria, `Dynamics.HasHopfAvoidability`, and Hopf's theorem on $\mathbb{R}$.

**Main declarations**

- `Dynamics.IsIsolatedFixedPt`, `Dynamics.IsAvoidablePerturbationOn`, `Dynamics.IsAvoidableFixedPt`, `Dynamics.IsAvoidableFixedPtAt`, `Dynamics.IsIsolatedFixedPtOn`, `Dynamics.IsAvoidableFixedPtOn`, `Dynamics.IsAvoidableFixedPt.isAvoidableFixedPtOn`: isolation, avoidability, and LCH bridge.
- `Dynamics.radialPushOffHomotopy`, `Dynamics.localTriangularBump`, `Dynamics.isAvoidableFixedPt_Ioo_iff`, `Dynamics.HasPositiveIndexSignAtZero`, `Dynamics.IsTopologicalAttractorAtZero`, `Dynamics.IsAvoidableOrRepellingAtZero`.
- `Dynamics.HasHopfAvoidability`, `Dynamics.isAvoidableFixedPtOn_iff_fixedPointIndex_eq_zero`, `Dynamics.instHasHopfAvoidabilityReal`: Hopf's zero-index equivalence and $\mathbb{R}$ model.

**Literature-linked results**

- *theorem, close match* — Establishes homeomorphism conjugacy invariance of isolated and avoidable fixed points and continuity of radial push-off homotopies. (3 declarations; Granas & Dugundji 2003; Krasnosel’skiĭ & Zabreĭko 1984)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*


### Homeomorphism Pullback Invariance, Subsingleton Models, and Discrete Realizations

`PaperLib.Dynamics.FixedPoints.IndexPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/IndexPullback.lean) · 34 public theorems · 7 definitions · 405 lines

This module establishes homeomorphism pullback invariance for $n$-admissible pairs, $n$-admissible homotopies, `Dynamics.IsFixedPointIndex`, and `Dynamics.FixedPointIndexTheory` via `Dynamics.indexComapHomeomorph` and `Dynamics.indexEquivOfHomeomorph`, constructs canonical subsingleton fixed-point index and Brouwer topological degree realizations, and develops the fixed-point-counting index and Brouwer topological degree on discrete topological spaces (including $\mathbb{Z}$).

**Main declarations**

- `Dynamics.IsIterateAdmissiblePair.comapHomeomorph`, `Dynamics.IsIterateAdmissibleHomotopy.comapHomeomorph`: pullback of $n$-admissible pairs and homotopies along homeomorphisms.
- `Dynamics.indexComapHomeomorph`, `Dynamics.indexEquivOfHomeomorph`, `Dynamics.IsFixedPointIndex.comapHomeomorph`, `Dynamics.isFixedPointIndex_indexComapHomeomorph_iff`, `Dynamics.FixedPointIndexTheory.ofHomeomorph`: contravariant homeomorphism pullback of map-subset functionals and transfer of fixed-point index theories.
- `Dynamics.subsingletonFixedPointIndex`, `Dynamics.isFixedPointIndex_subsingleton`, `Dynamics.subsingletonTopologicalDegree`, `Dynamics.isTopologicalDegree_subsingleton`: canonical fixed-point index and Brouwer topological degree on subsingleton spaces.
- `Dynamics.discreteFixedPointIndex`, `Dynamics.isFixedPointIndex_discrete`, `Dynamics.discreteTopologicalDegree`, `Dynamics.isTopologicalDegree_discrete`, `Dynamics.instFixedPointIndexTheoryDiscrete`, `Dynamics.instTopologicalDegreeTheoryDiscrete`: fixed-point-counting index and topological degree on discrete spaces and $\mathbb{Z}$ witnesses.

**Literature-linked results**

- *theorem, close match* — Proves homeomorphism invariance of FixedPointIndexTheory and axiomatic verification on subsingleton and discrete spaces. (4 declarations; Dold 1995; Granas & Dugundji 2003)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; Munkres 2000, *Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Interval Brouwer Degree and One-Dimensional Axiomatic Uniqueness

`PaperLib.Dynamics.FixedPoints.IntervalDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/IntervalDegree.lean) · 66 public theorems · 6 definitions · 945 lines

Flags: 2 formalization caveats

This module defines the classical one-dimensional interval Brouwer topological degree `Dynamics.intervalBrouwerDegree` on open real intervals `(a, b) ⊆ ℝ` via endpoint sign differences, proves its telescoping additivity, intermediate-value solution property, endpoint sign evaluations, normalization, excision, disjoint subinterval additivity, homotopy invariance, and the one-dimensional Brouwer fixed-point theorem on `Set.Icc a b`. It then establishes agreement of any axiomatic Brouwer degree on `ℝ` (`Dynamics.BrouwerDegreeTheory ℝ` or `Dynamics.IsBrouwerDegree`) with `Dynamics.intervalBrouwerDegree` on open intervals and finite pairwise disjoint unions of open intervals, and proves global uniqueness of the one-dimensional Brouwer degree on arbitrary admissible triples `(f, V, y₀)` via maximal contiguous integer block decompositions.

**Main declarations**

- `Dynamics.realSignInt`, `Dynamics.posSignInt`, `Dynamics.nonnegStepInt`, `Dynamics.intervalBrouwerDegree`: integer sign functions and the interval Brouwer degree `(posSignInt (f b - y₀) - posSignInt (f a - y₀)) / 2`.
- `Dynamics.intervalBrouwerDegree_add_adjacent`, `Dynamics.exists_mem_Ioo_eq_of_intervalBrouwerDegree_ne_zero`, `Dynamics.intervalBrouwerDegree_excision`, `Dynamics.intervalBrouwerDegree_add_of_disjoint_Ioo`, `Dynamics.intervalBrouwerDegree_homotopy_invariant`: core properties of `Dynamics.intervalBrouwerDegree`.
- `Dynamics.exists_fixedPoint_Icc_of_continuousOn`: one-dimensional Brouwer fixed-point theorem on `Set.Icc a b`.
- `Dynamics.brouwerDegree_Ioo_eq_intervalBrouwerDegree`, `Dynamics.brouwerDegree_biUnion_Ioo_eq_sum_intervalBrouwerDegree`, `Dynamics.isBrouwerDegree_Ioo_eq`, `Dynamics.isBrouwerDegree_eq_on_biUnion_Ioo`: agreement of axiomatic Brouwer degrees with `Dynamics.intervalBrouwerDegree` on open intervals and finite pairwise disjoint unions of open intervals.
- `Dynamics.activeGridSet`, `Dynamics.activeGrid`, `Dynamics.nonempty_Icc_inter_frontier_of_not_subset`, `Dynamics.exists_pos_lt_of_isCompact_of_forall_pos`, `Dynamics.exists_pos_forall_ne_of_isClosed_subset_closure`, `Dynamics.exists_pos_forall_ne_of_notMem_image_frontier`, `Dynamics.exists_frontier_dist_le_of_succ_not_mem_activeGrid`, `Dynamics.exists_frontier_dist_le_of_pred_not_mem_activeGrid`: active one-dimensional grid cells and frontier-separation helpers shared with `RealDegree`.
- `Dynamics.exists_contiguous_ico_decomp`, `Dynamics.exists_finset_pairwiseDisjoint_Ioo_subset_and_notMem_image_diff`, `Dynamics.isBrouwerDegree_unique`, `Dynamics.isBrouwerDegree_eq_of_isAdmissibleTriple`, `Dynamics.brouwerDegree_eq_of_isAdmissibleTriple`: maximal contiguous integer block decomposition and global uniqueness of the one-dimensional Brouwer degree across all bounded open subsets of `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves telescoping additivity and homotopy constancy of endpoint sign differences for the 1D interval Brouwer degree. (3 declarations; Deimling 1985; Browder 1983)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Iterate Degree Parity and the Krasnoselskii–Zabreiko Index

`PaperLib.Dynamics.FixedPoints.IterateDegreeParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/IterateDegreeParity.lean) · 10 public theorems · 11 definitions · 1,489 lines

This module develops modulo-`2` iterate Brouwer degree parity and the Krasnoselskii–Zabreiko nonzero fixed-point index theorem for locally asymptotically stable equilibria under standard Lean axioms.

**Main declarations**

- `Dynamics.isDiscreteLyapunovStable_zero_iff_norm`, `Dynamics.isDiscreteLyapunovStable_zero_iff_punctured_norm`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_zero_iff_norm`, `Dynamics.uniform_tendsto_iterate_closedBall_of_isDiscreteLocallyAsymptoticallyStable`.
- `Dynamics.exists_polynomialMap_norm_sub_lt`, `Dynamics.brouwerDegree_id_sub_iterate_two_modEq`, `Dynamics.brouwerDegree_id_sub_ne_zero_of_isDiscreteLocallyAsymptoticallyStable`.
- `Dynamics.isDiscreteLocallyAsymptoticallyStable_halfSmul`, `Dynamics.brouwerDegree_id_sub_halfSmul_ball`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_twoSmul`.

**Literature-linked results**

- *theorem, exact match* — Proves mod-2 parity invariance deg(I - f^2) === deg(I - f) (mod 2) and the Krasnosel'skii-Zabreiko theorem that locally asymptotically stable fixed points have nonzero Brouwer index. (3 declarations; Krasnosel’skiĭ & Zabreĭko 1984; Dold 1983)

**Sources**: [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Dold 1983](https://doi.org/10.1007/bf01394243), *Fixed point indices of iterated maps*


### Kellogg's Uniqueness Theorem in the Schauder Fixed-Point Theorem

`PaperLib.Dynamics.FixedPoints.KelloggUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/KelloggUniqueness.lean) · 9 public theorems · 0 definitions · 771 lines

This module formalizes R. B. Kellogg's uniqueness theorem for compact continuously Fréchet differentiable self-maps on convex open domains in real Banach spaces (and its finite-dimensional specialization), together with its core functional-analytic ingredients:

1. **Krasnoselskii's derivative-compactness theorem** (`Dynamics.isCompactOperator_of_hasFDerivAt`): the Fréchet derivative of a map with compact image closure on an open neighborhood is a compact linear operator.
2. **Coercivity of `I - L`** (`Dynamics.exists_pos_norm_sub_le_of_isCompactOperator`): when `L` is compact and `1` is not an eigenvalue of `L`, `I - L` is bounded below.
3. **Convex-domain derivative index constancy** (`Dynamics.leraySchauderIndex_fderiv_eq_on_convex`): on an open convex set `D`, the unit-ball Leray–Schauder index of `fderiv ℝ F x` is constant in `x ∈ D` when `1` is never an eigenvalue.
4. **Isolated fixed-point index linearization** (`Dynamics.exists_ball_leraySchauderIndex_eq_fderiv`): every fixed point `a ∈ D` where `1` is not an eigenvalue of `fderiv ℝ F a` is isolated, and its local Leray–Schauder index agrees with the unit-ball index of `fderiv ℝ F a`.
5. **Kellogg's uniqueness theorem** (`Dynamics.existsUnique_fixedPoint_kellogg` and `Dynamics.existsUnique_fixedPoint_kellogg_finiteDimensional`), plus concrete base-case and sharpness witnesses on `ℝ`.

**Main declarations**

- `Dynamics.isCompactOperator_of_hasFDerivAt`
- `Dynamics.exists_pos_norm_sub_le_of_isCompactOperator`
- `Dynamics.leraySchauderIndex_fderiv_eq_on_convex`
- `Dynamics.exists_ball_leraySchauderIndex_eq_fderiv`
- `Dynamics.existsUnique_fixedPoint_kellogg`
- `Dynamics.existsUnique_fixedPoint_kellogg_finiteDimensional`
- `Dynamics.existsUnique_fixedPoint_half_mul_Ioo`
- `Dynamics.kellogg_eigenvalue_sharpness_rational_Ioo`
- `Dynamics.kellogg_boundary_sharpness_affine_Ioo`

**Literature-linked results**

- *theorem, exact match* — Proves Krasnosel'skii's derivative-compactness theorem and Kellogg's 1976 uniqueness theorem for compact C^1 maps without fixed points on the boundary or eigenvalue 1 in the interior. (5 declarations; Kellogg 1976; Krasnosel’skiĭ & Zabreĭko 1984)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*; [Kellogg 1976](https://doi.org/10.1090/s0002-9939-1976-0423137-6), *Uniqueness in the Schauder Fixed Point Theorem*


### Kuhn Simplicial Subdivisions and Cubical Sperner Determinants

`PaperLib.Dynamics.FixedPoints.KuhnSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/KuhnSimplex.lean) · 87 public theorems · 14 definitions · 911 lines

This module develops the $d$-dimensional combinatorial infrastructure of Kuhn simplicial subdivisions of integer cubes, Sperner indicator vectors, facet and simplex determinants, the cubical Sperner index, discrete divergence on cubes, the hybrid-labeling boundary principle, dyadic cubical coarsening and refinement invariance, and unit-cube Sperner normalization.

**Main declarations**

- `Dynamics.finset_sum_sub_shift`: telescoping cancellation for finite sums of shifted differences in an additive commutative group.
- `Dynamics.facetDet`, `Dynamics.simplexDet`, `Dynamics.spernerVec`: $d \times d$ facet determinants, alternating $(d + 1)$-simplex determinants, and Sperner indicator vectors.
- `Dynamics.kuhnVertex`, `Dynamics.InCubeVertices`, `Dynamics.cubeIndex`, `Dynamics.kuhnBotFacet`: Kuhn simplex vertices, unit-cube vertex sets, cubical Sperner index, and signed bottom facet weights.
- `Dynamics.cubeIndex_eq_sum_kuhnBotFacet_sub`, `Dynamics.sum_cubeIndex_eq_of_eq_outside`, `Dynamics.cubeNeighborhood`, `Dynamics.hybridLabeling`, `Dynamics.sum_cubeIndex_eq_of_boundary_zero`: discrete divergence on cubes, exterior locality of cubical index sums, $3^d$-cube neighborhoods, and the hybrid-labeling boundary principle.
- `Dynamics.coarsenVertex`, `Dynamics.subcubeIndex`, `Dynamics.cubicalRefine`, `Dynamics.sum_cubicalRefine_cubeIndex_comp_coarsenVertex`: coordinatewise dyadic coarsening, $2^d$ subcube indexing, and refinement invariance of cubical Sperner index sums.
- `Dynamics.stdKuhnLabel`, `Dynamics.stdKuhnMaxCoord`, `Dynamics.simplexDet_stdKuhnLabel`, `Dynamics.cubeIndex_eq_one_of_spernerVec_unit_cube`: combinatorial standard Kuhn labeling and unit-cube Sperner normalization.

**Literature-linked results**

- *theorem, close match* — Proves determinant evaluations, boundary cancellation, and Sperner vector properties on Kuhn simplices. (3 declarations; Kuhn 1960)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*


### Kuratowski Measure of Noncompactness and Condensing Operators

`PaperLib.Dynamics.FixedPoints.KuratowskiMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/KuratowskiMeasure.lean) · 78 public theorems · 6 definitions · 1,014 lines

Flags: 1 formalization caveat

This module develops the Kuratowski measure of noncompactness `Dynamics.kuratowskiMeasure` on pseudometric, metric, and real seminormed spaces, the calculus of compact maps (`Dynamics.IsCompactMapOn`), Kuratowski $k$-set-contractions (`Dynamics.IsAlphaContraction`), and Sadovskii condensing operators (`Dynamics.IsCondensingOn`), the properness, compact fixed-point locus, and closed-range theorem for condensing perturbations $I - f$ on closed bounded subsets of complete normed additive commutative groups, and concrete finite- and infinite-dimensional witnesses on Euclidean space and $\ell^\infty(\mathbb{N}) = (\mathbb{N} \to_b \mathbb{R})$.

**Main declarations**

- `Dynamics.IsFiniteDiamCover`, `Dynamics.kuratowskiMeasure`: finite bounded diameter-$d$ covers and the Kuratowski measure of noncompactness $\alpha(s)$ on pseudometric spaces.
- `Dynamics.kuratowskiMeasure_mono`, `Dynamics.kuratowskiMeasure_closure`, `Dynamics.kuratowskiMeasure_union`, `Dynamics.kuratowskiMeasure_eq_zero_iff_totallyBounded`, `Dynamics.kuratowskiMeasure_eq_zero_iff_isCompact_closure`: monotonicity, closure invariance, binary union maximum law, and total-boundedness / relative-compactness characterizations.
- `LipschitzOnWith.kuratowskiMeasure_image_le`, `Dynamics.kuratowskiMeasure_add_le`, `Dynamics.kuratowskiMeasure_smul`, `Dynamics.kuratowskiMeasure_straightLineHomotopy_image_le`: Lipschitz image bound, Minkowski sum subadditivity, scalar homogeneity, and straight-line homotopy bound on real seminormed spaces.
- `Dynamics.IsCompactMapOn`, `Dynamics.IsAlphaContraction`, `Dynamics.IsCondensingOn`: compact maps, $k$-set-contractions, and Sadovskii condensing maps, with perturbation closure (`Dynamics.IsAlphaContraction.add`, `Dynamics.IsAlphaContraction.isCondensingOn_add_compact`).
- `Dynamics.IsCondensingOn.isCompact_preimage_id_sub`, `Dynamics.IsCondensingOn.isCompact_fixedPoints`, `Dynamics.IsCondensingOn.isClosed_image_id_sub`: properness of $I - f$, compactness of fixed-point loci, and closedness of $(I - f)(C)$.
- `Dynamics.unitIndicator`, `Dynamics.kuratowskiMeasure_range_unitIndicator`, `Dynamics.isCondensingOn_half_smul_bcf`, `Dynamics.not_isCompactMapOn_half_smul_bcf`: exact $\alpha(\{e_n\}) = 1$ evaluation on `ℕ →ᵇ ℝ` separating condensing operators from compact maps.

**Literature-linked results**

- *theorem, exact match* — Proves closure invariance, finite-union maximum law, total-boundedness vanishing characterization, and Lipschitz contraction bounds for the Kuratowski measure. (5 declarations; Sadovskii 1972; Nussbaum 1971; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Sadovskii 1972](https://doi.org/10.1070/rm1972v027n01abeh001364), *Limit-Compact And Condensing Operators*; [Nussbaum 1971](https://doi.org/10.1007/bf02414948), *The fixed point index for local condensing maps*


### Le Calvez's Surface Fixed-Point Index Sequence, Zeta Polynomial, and Dold Congruences

`PaperLib.Dynamics.FixedPoints.LeCalvezIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/LeCalvezIndex.lean) · 26 public theorems · 5 definitions · 346 lines

Flags: 1 formalization caveat

This module formalizes Patrice Le Calvez's two-step periodic local fixed-point index sequence $i_{q, r}(n) = 1 - r q$ ($q \mid n$) and $1$ ($q \nmid n$) governing isolated fixed points of orientation-preserving surface homeomorphisms (`Dynamics.leCalvezIndexSeq`, `Dynamics.IsLeCalvezSurfaceIndexSeq`), its formal logarithmic generating series in $\mathbb{Q}⟦X⟧$ (`Dynamics.leCalvezLogSeries`), its rational zeta numerator polynomial $P_{q, m}(X) = \left(\sum_{j=0}^{q-1} X^j\right)(1 - X^q)^m \in \mathbb{Q}[X]$ of exact degree $(m + 1) q - 1$ (`Dynamics.leCalvezPoly`, `Dynamics.one_sub_X_mul_leCalvezPoly`, `Dynamics.natDegree_leCalvezPoly`), the formal logarithmic-derivative ODE and formal exponential identity $\exp(L_{q, m+1}(X)) = P_{q, m}(X)$ in $\mathbb{Q}⟦X⟧$ (`PowerSeries.derivative_coe_leCalvezPoly`, `PowerSeries.subst_exp_leCalvezLogSeries`), and its explicit Dold exponent decomposition and Dold congruences (`Dynamics.leCalvezDoldExponents`, `Dynamics.divisorLinearSum_leCalvezDoldExponents`, `Dynamics.isDoldCongruent_leCalvezIndexSeq`, `Dynamics.IsLeCalvezSurfaceIndexSeq.isDoldCongruent`).

**Main declarations**

- `Dynamics.leCalvezIndexSeq`, `Dynamics.leCalvezLogSeries`, `Dynamics.leCalvezPoly`, `Dynamics.leCalvezDoldExponents`, `Dynamics.IsLeCalvezSurfaceIndexSeq`: Le Calvez surface index sequence, formal logarithmic series, rational zeta polynomial, and Dold exponent sequence.
- `Dynamics.one_sub_X_mul_leCalvezPoly`, `Dynamics.natDegree_leCalvezPoly`, `PowerSeries.derivative_coe_leCalvezPoly`, `PowerSeries.subst_exp_leCalvezLogSeries`: cyclotomic-type factorization $(1 - X) P_{q, m}(X) = (1 - X^q)^{m+1}$, exact degree $(m + 1) q - 1$, formal ODE, and formal exponential identity $\exp(L_{q, m+1}) = P_{q, m}$.
- `Dynamics.divisorLinearSum_leCalvezDoldExponents`, `Dynamics.isDoldCongruent_leCalvezIndexSeq`, `Dynamics.IsLeCalvezSurfaceIndexSeq.isDoldCongruent`: divisor-sum decomposition and Dold congruences.

**Literature-linked results**

- *theorem, exact match* — Proves the rational zeta identity exp(L_{q, m+1}(X)) = P_{q, m}(X) and Dold congruence satisfaction for Le Calvez surface index sequences. (5 declarations; Le Calvez & Yoccoz 1997; Dold 1983)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Shub 1987](https://doi.org/10.1007/978-1-4757-1947-5), *Global Stability of Dynamical Systems*; [Le Calvez & Yoccoz 1997](https://doi.org/10.2307/2952463), *Un Theoreme d'Indice pour les Homeomorphismes du Plan au Voisinage d'un Point Fixe*; [Dold 1983](https://doi.org/10.1007/bf01394243), *Fixed point indices of iterated maps*


### Graded Lefschetz Traces, Macdonald's Symmetric-Power Formula, and 2D Square ENR Realizations

`PaperLib.Dynamics.FixedPoints.LefschetzHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/LefschetzHopf.lean) · 32 public theorems · 12 definitions · 434 lines

This module formalizes graded alternating traces (`PaperLib.Dynamics.gradedAlternatingTrace`), combinatorial and module-theoretic Euler–Poincaré characteristics (`PaperLib.Dynamics.eulerCharacteristicFromBetti`, `PaperLib.Dynamics.gradedLefschetzNumber`, `PaperLib.Dynamics.gradedEulerChar`), Macdonald's integer-valued symmetric-power Euler characteristic (`PaperLib.Dynamics.macdonaldSymmetricProductEulerChar`) and its constant-$\chi$ logarithmic recurrence characterization (`PaperLib.Dynamics.eq_macdonaldSymmetricProductEulerChar_of_log_recurrence`), and genuine two-dimensional Euclidean neighborhood retraction realizations on the compact unit square `Metric.closedBall (0 : ℝ × ℝ) 1` and all its symmetric powers `Sym (Metric.closedBall (0 : ℝ × ℝ) 1) (n + 1)` via Vieta's homeomorphism `Sym.coeffHomeomorph`.

**Main declarations**

- `PaperLib.Dynamics.gradedAlternatingTrace`, `PaperLib.Dynamics.eulerCharacteristicFromBetti`, `PaperLib.Dynamics.gradedLefschetzNumber`, `PaperLib.Dynamics.gradedEulerChar`, `PaperLib.Dynamics.gradedLefschetzNumber_id_eq_gradedEulerChar`, `PaperLib.Dynamics.gradedAlternatingTrace_eq_gradedEulerChar`: graded Lefschetz traces and free finite-rank Euler–Poincaré characteristics.
- `PaperLib.Dynamics.macdonaldSymmetricProductEulerChar`, `PaperLib.Dynamics.eq_macdonaldSymmetricProductEulerChar_of_log_recurrence`: Macdonald's symmetric-power Euler characteristic $(-1)^n \binom{-\chi}{n}$ from the logarithmic recurrence.
- `PaperLib.Dynamics.planeTupleHomeomorph`, `PaperLib.Dynamics.symComplexToRealHomeomorph`, `PaperLib.Dynamics.continuous_sym_map_uncurry`: Vieta realification of `Sym ℂ n` and joint continuity of `Sym.map` along parameter families.
- `PaperLib.Dynamics.clampClosedBall2D`, `PaperLib.Dynamics.closedBall2DRetraction`, `PaperLib.Dynamics.symClosedBall2DRetraction`, `PaperLib.Dynamics.closedBall2DIndex`, `PaperLib.Dynamics.symClosedBall2DIndex`, `PaperLib.Dynamics.closedBall2DIndex_univ_eq_one`, `PaperLib.Dynamics.exists_fixedPt_closedBall2D`, `PaperLib.Dynamics.symClosedBall2DIndex_id_univ_eq_one`, `PaperLib.Dynamics.symClosedBall2DIndex_id_univ_eq_macdonald`: 2D square and symmetric-power ENR fixed-point indices and Brouwer/Macdonald evaluations.

**Literature-linked results**

- *theorem, exact match* — Proves cyclic trace commutativity, identity specialization to the Euler characteristic, Macdonald's symmetric-power binomial recurrence formula, Brouwer's fixed-point theorem on the 2D unit square, and Macdonald's formula for symmetric powers of the 2D square. (6 declarations; Dold 1995; Macdonald 1962)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincare Polynomial of a Symmetric Product*


### Granas–Leray–Schauder Fixed-Point Index and Finite-Fixed-Point Approximation

`PaperLib.Dynamics.FixedPoints.LeraySchauderIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/LeraySchauderIndex.lean) · 50 public theorems · 8 definitions · 1,358 lines

Flags: 3 formalization caveats

Finite-dimensional normed fixed-point index via Euclidean extra-dimension compatibility and Dold commutativity, Granas–Leray–Schauder index on open subsets of real normed spaces via Schauder projections, and the smooth/Sard finite-fixed-point homotopy approximation theorem.

**Main declarations**

- `Dynamics.finiteDimFixedPointIndex`, `Dynamics.finiteDimFixedPointIndex_eq_of_cle`, `Dynamics.finiteDimFixedPointIndex_comp_eq`, `Dynamics.finiteDimFixedPointIndex_subspace_reduction`.
- `Dynamics.IsCompactAdmissibleOn`, `Dynamics.IsCompactAdmissibleHomotopyOn`, `Dynamics.schauderProjection`, `Dynamics.leraySchauderIndex`, `Dynamics.leraySchauderIndex_comp_eq`, `Dynamics.exists_finite_fixedPoints_homotopy_of_isCompactAdmissibleOn`.

**Literature-linked results**

- *theorem, exact match* — Proves Dold commutativity and subspace reduction of the finite-dimensional index together with uniform Schauder projection approximation on compact sets. (5 declarations; Leray & Schauder 1934; Granas 1972; Granas & Dugundji 2003)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*; [Granas 1972](https://doi.org/10.24033/bsmf.1737), *The Leray-Schauder index and the fixed point theory for arbitrary ANRs*


### Target Connected Components, Linear Equivalence Transfer, and Fréchet Linearization

`PaperLib.Dynamics.FixedPoints.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/Linearization.lean) · 28 public theorems · 2 definitions · 533 lines

This module develops the topological and differential-calculus properties of the axiomatic Brouwer degree (`Dynamics.BrouwerDegreeTheory`):

1. **Target connected components**: path invariance, ball constancy, local constancy, and connected-component constancy of `y ↦ brouwerDegree f U y` on `(f '' frontier U)ᶜ` (with automatic closedness in `[ProperSpace E]`).
2. **Transfer across continuous linear equivalences**: pullback equivalence for `Dynamics.IsAdmissibleTriple` and induced `PaperLib.Dynamics.BrouwerDegreeTheory.ofContinuousLinearEquiv` along `e : E ≃L[ℝ] F`.
3. **Axiom sharpness and concrete `ℝ` examples**: non-admissibility of the zero degree, sharpness of disjoint additivity (`PaperLib.Dynamics.exists_brouwerDegree_ne_twice_left`), sharpness of `+1` normalization via `PaperLib.Dynamics.negBrouwerDegree`, and explicit shifted ball examples on `ℝ`.
4. **Homotopy continuation and Fréchet linearization**: continuation of solutions and zeros along admissible homotopies with nonzero initial degree, and quantitative zero isolation and Rouché linearization stability of `Dynamics.brouwerDegree` on small balls at zeros with coercive or invertible Fréchet derivatives.

**Main declarations**

- `PaperLib.Dynamics.brouwerDegree_eq_of_joinedIn_compl_frontier`, `PaperLib.Dynamics.isLocallyConstant_brouwerDegree_compl_frontier`, `PaperLib.Dynamics.brouwerDegree_eq_of_mem_connectedComponentIn`: path invariance, local constancy, and connected-component invariance on `(f '' frontier U)ᶜ`.
- `PaperLib.Dynamics.IsAdmissibleTriple.preimage_continuousLinearEquiv`, `PaperLib.Dynamics.isBrouwerDegree_map_continuousLinearEquiv`, `PaperLib.Dynamics.BrouwerDegreeTheory.ofContinuousLinearEquiv`: pullback of admissible triples and transfer of `BrouwerDegreeTheory` along `E ≃L[ℝ] F`.
- `PaperLib.Dynamics.not_isBrouwerDegree_zero`, `PaperLib.Dynamics.exists_brouwerDegree_ne_twice_left`, `PaperLib.Dynamics.negBrouwerDegree`: sharpness witnesses for the Brouwer degree axioms.
- `PaperLib.Dynamics.exists_mem_eq_of_homotopy_brouwerDegree_ne_zero`, `PaperLib.Dynamics.exists_zero_of_homotopy_brouwerDegree_ne_zero`: homotopy continuation of solutions and zeros from nonzero initial Brouwer degree.
- `PaperLib.Dynamics.exists_pos_forall_mem_closedBall_ne_zero_of_hasFDerivAt`, `PaperLib.Dynamics.exists_pos_forall_mem_Ioo_brouwerDegree_ball_eq_linear_of_hasFDerivAt`, `PaperLib.Dynamics.exists_pos_forall_mem_Ioo_brouwerDegree_ball_eq_linear_of_continuousLinearEquiv` (isolation and Rouché linearization stability at coercive and invertible Fréchet derivatives).

**Literature-linked results**

- *theorem, exact match* — Proves local constancy and connected-component invariance of y |-> deg(f, U, y) outside f(dU) and invariance under continuous linear equivalences. (3 declarations; Deimling 1985; Browder 1983)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Fréchet Linearization and Finite-Rank Projection Formulas for the Leray–Schauder Index

`PaperLib.Dynamics.FixedPoints.LinearizationIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/LinearizationIndex.lean) · 12 public theorems · 0 definitions · 859 lines

Linearization invariance and finite-rank spectral-projection determinant-sign evaluation for `Dynamics.leraySchauderIndex`:

1. **Finite-dimensional linear index**: `Dynamics.finiteDimFixedPointIndex_linear_of_mem` evaluates `Dynamics.finiteDimFixedPointIndex L U` for any linear endomorphism `L : V →ₗ[ℝ] V` with `LinearMap.det (LinearMap.id - L) ≠ 0` on any open set `U ⊆ V` containing `0` as `SignType.sign (LinearMap.det (LinearMap.id - L))`.
2. **Coercivity & compact Fréchet derivatives**: `Dynamics.exists_pos_norm_le_norm_sub_of_isCompact` shows `I - K` is bounded below whenever `K : E →L[ℝ] E` maps `closedBall 0 1` into a precompact set and `I - K` is injective, and `Dynamics.isCompact_closure_fderiv_image_of_isCompact` proves that the Fréchet derivative of a locally compact map on a Banach space is compact.
3. **Commuting finite-rank projections**: `Dynamics.leraySchauderIndex_linear_of_projection` homotopes `(1 - t) K + t (P ∘ K)` to compute `Dynamics.leraySchauderIndex K (Metric.ball 0 r)` as `SignType.sign (LinearMap.det (LinearMap.id - K|_{V₀}))` whenever `P` projects onto finite-dimensional `V₀`, commutes with `K`, and satisfies `‖K.comp (id - P)‖ < 1`.
4. **Fréchet linearization**: `Dynamics.leraySchauderIndex_eq_linear_of_hasFDerivAt` equates the local Leray–Schauder index of a locally compact map `T` at an isolated fixed point `x₀` with `Function.Injective (fun v ↦ v - K v)` to the index of `K` and (under a commuting finite-rank projection) to the sign of `LinearMap.det (LinearMap.id - K|_{V₀})`.

**Main declarations**

- `Dynamics.finiteDimFixedPointIndex_linear_ball`, `Dynamics.finiteDimFixedPointIndex_linear_of_mem`: determinant-sign formula for linear maps on finite-dimensional real normed spaces.
- `Dynamics.exists_pos_norm_le_norm_sub_of_isCompact`: coercivity of `I - K` for compact injective operators.
- `Dynamics.isCompact_closure_fderiv_image_of_isCompact`: compactness of the Fréchet derivative of a locally compact map on a real Banach space.
- `Dynamics.leraySchauderIndex_linear_of_projection`: finite-rank commuting projection sign formula.
- `Dynamics.leraySchauderIndex_eq_linear_of_hasFDerivAt`, `Dynamics.leraySchauderIndex_eq_sign_det_of_hasFDerivAt`: Fréchet linearization invariance and combined projection index formula.
- K. Deimling, *Nonlinear Functional Analysis*, Springer, 1985, Theorem 8.9; E. Zeidler, *Nonlinear Functional Analysis and its Applications I*, Springer, 1986, Proposition 14.5:
- `\label{sec:dynamics-linearization-index}`:
- `\label{thm:linidx-finitedim}`: `Dynamics.finiteDimFixedPointIndex_linear_ball`, `Dynamics.finiteDimFixedPointIndex_linear_of_mem`.
- `\label{lem:linidx-coercivity}`: `Dynamics.injective_sub_iff_forall_eq_zero`, `Dynamics.exists_pos_norm_le_norm_sub_of_isCompact`, `Dynamics.isCompact_closure_fderiv_image_of_isCompact`.
- `\label{thm:linidx-projection}`: `Dynamics.leraySchauderIndex_linear_of_projection`.
- `\label{thm:linidx-frechet}`: `Dynamics.leraySchauderIndex_eq_linear_of_hasFDerivAt`, `Dynamics.leraySchauderIndex_eq_sign_det_of_hasFDerivAt`.
- `\label{prop:linidx-witnesses}`: `Dynamics.leraySchauderIndex_real_quad_negHalf`, `Dynamics.leraySchauderIndex_real_quad_two`, `Dynamics.leraySchauderIndex_prod_split_projection`, `Dynamics.not_injective_sub_id_real`.

**Literature-linked results**

- *theorem, exact match* — Proves Leray-Schauder Fréchet linearization invariance and the Jacobian determinant-sign index formula sgn det(I - f'(p)) for finite-rank projections. (5 declarations; Leray & Schauder 1934; Deimling 1985; Krasnosel’skiĭ & Zabreĭko 1984)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*


### Mawhin Coincidence Degree Continuation Theorem

`PaperLib.Dynamics.FixedPoints.MawhinContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/MawhinContinuation.lean) · 17 public theorems · 7 definitions · 729 lines

This module formalizes Mawhin's coincidence degree continuation theorem for semilinear operator equations $L x = N x$ in real normed vector spaces, reducing existence of a solution in the closure of a bounded open set $\Omega$ to a priori bounds along the homotopy $L x = \lambda N x$ ($\lambda \in (0, 1)$), boundary non-degeneracy $N x \notin \mathrm{range}(L)$ on $\ker(L) \cap \partial \Omega$, and non-vanishing finite-dimensional Brouwer degree of $J \circ Q \circ N|_{\ker(L)}$ on $\ker(L) \cap \Omega$.

**Main declarations**

- `Dynamics.FredholmZeroDecomposition`: index-zero Fredholm decomposition of a linear operator $L : \mathrm{dom}(L) \to W$ ($\mathrm{dom}(L) \le Z$), bundling continuous linear projectors $P, Q$, finite-dimensional $\ker(L)$, generalized inverse $K_P$, and a continuous linear equivalence $J : \mathrm{range}(Q) \simeq_L \ker(L)$.
- `Dynamics.IsLCompactOn`: $L$-compactness of a nonlinear operator $N : Z \to W$ on a set $S \subseteq Z$.
- `Dynamics.mawhinHomotopy`, `Dynamics.mawhinOperator`, `Dynamics.mawhin_fixed_iff`: equivalence between $L x = \lambda N x$ and fixed points of $H(\lambda, x) = P x + J(Q(N x)) + \lambda K_P((I - Q)(N x))$.
- `Dynamics.mawhin_continuation`: Mawhin's coincidence degree continuation theorem proved unconditionally from `Dynamics.leraySchauderIndex`.
- `Dynamics.exists_fredholmZeroDecomposition_real`, `Dynamics.not_mawhin_continuation_of_mem_range_on_frontier`: non-vacuity and sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves fixed-point equivalence L x = N x &lt;-> x = M(x) and Mawhin's coincidence degree continuation theorem under a priori bounds and nonzero projected Brouwer degree on ker(L). (3 declarations; Gaines & Mawhin 1977; Mawhin 1979)

**Sources**: [Gaines & Mawhin 1977](https://doi.org/10.1007/bfb0089537), *Coincidence Degree, and Nonlinear Differential Equations*; [Mawhin 1979](https://doi.org/10.1090/cbms/040), *Topological Degree Methods in Nonlinear Boundary Value Problems*


### Mönch's Fixed Point Theorem in Banach Spaces

`PaperLib.Dynamics.FixedPoints.MonchFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/MonchFixedPoint.lean) · 20 public theorems · 2 definitions · 651 lines

Convex-hull invariance of the Kuratowski measure of noncompactness $\alpha(\mathrm{co}(S)) = \alpha(S)$ in real seminormed spaces, the minimal closed convex $T$-invariant hull containing a base point $x_0$, and Mönch's fixed point theorem (1980) for continuous self-maps of closed bounded convex subsets of real Banach spaces, deduced via the Granas–Leray–Schauder local fixed-point index on metrizable ANRs (`Dynamics.anrFixedPointIndex`), together with Sadovskii's condensing fixed point theorem as a direct corollary and infinite-dimensional witnesses on $\ell^\infty(\mathbb{N}) = (\mathbb{N} \to_b \mathbb{R})$.

**Main declarations**

- `Dynamics.isBounded_convexHull`, `Dynamics.diam_convexHull`, `Dynamics.kuratowskiMeasure_convexHull`: boundedness, metric diameter preservation, and Kuratowski measure invariance `kuratowskiMeasure (convexHull ℝ s) = kuratowskiMeasure s` in real seminormed spaces.
- `Dynamics.minimalInvariantClosedConvex`, `Dynamics.minimalInvariantClosedConvex_def`, `Dynamics.minimalInvariantClosedConvex_subset`, `Dynamics.mem_minimalInvariantClosedConvex`, `Dynamics.isClosed_minimalInvariantClosedConvex`, `Dynamics.convex_minimalInvariantClosedConvex`, `Dynamics.mapsTo_minimalInvariantClosedConvex`, `Dynamics.minimalInvariantClosedConvex_eq_closure_convexHull_insert`: the minimal closed convex $T$-invariant subset of `B` containing `x₀` and its fixed-point identity $K_0 = \overline{\mathrm{co}}(\{x_0\} \cup T(K_0))$.
- `Dynamics.exists_fixedPoint_of_monch`, `Dynamics.exists_fixedPoint_of_monch_subset`, `Dynamics.exists_fixedPoint_of_monch_disj`, `Dynamics.exists_fixedPoint_of_isCondensingOn_closed_convex`: Mönch's fixed point theorem on closed bounded convex subsets of real Banach spaces and its inclusion, disjunctive, and Sadovskii condensing corollaries under standard Lean axioms.
- `Dynamics.exists_fixedPoint_of_monch_convex`, `Dynamics.kakutaniDoublingShift`, `Dynamics.not_exists_fixedPoint_of_monch_noncompact`: positive condensing fixed-point witness and negative fixed-point-free continuous self-map on the closed unit ball of `ℕ →ᵇ ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Darbo's convex-hull invariance alpha(co(S)) = alpha(S), Monch's 1980 fixed-point theorem in Banach spaces, and Sadovskii's theorem as a corollary. (4 declarations; Mönch 1980; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Mönch 1980](https://doi.org/10.1016/0362-546x(80)90010-3), *Boundary value problems for nonlinear ordinary differential equations of second order in Banach spaces*


### Schirmer Fixed-Point Index for Continuous Multivalued Maps

`PaperLib.Dynamics.FixedPoints.MultivaluedIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/MultivaluedIndex.lean) · 62 public theorems · 11 definitions · 1,236 lines

Flags: 2 formalization caveats

Given a topological space `X` and a finite index type `I`, a continuous $n$-valued map is a continuous map `f : C(X, UnorderedConfigurationSpace X I)` into the coordinate-free unordered configuration space of `I`-indexed pairwise distinct points in `X`. A point `x : X` is a fixed point of `f` (`x ∈ UnorderedConfigurationSpace.fixedPoints f`) when `x ∈ (f x).support`.

**Main declarations**

- `Topology.UnorderedConfigurationSpace.fixedPoints`, `Topology.UnorderedConfigurationSpace.exists_isOpen_ordered_lift_at`, `Topology.UnorderedConfigurationSpace.isClosed_fixedPoints`, `Topology.UnorderedConfigurationSpace.isCompact_fixedPoints`, `Topology.UnorderedConfigurationSpace.exists_pos_le_dist_of_ne_mem_support`, `Topology.UnorderedConfigurationSpace.exists_sheetGap`, `Topology.UnorderedConfigurationSpace.IsSubmap`, `Topology.UnorderedConfigurationSpace.IsIrreducibleMap`
- `Dynamics.multivaluedSelectionDomain`, `Dynamics.multivaluedSelection`, `Dynamics.sheetSelectionDomain`, `Dynamics.sheetSelection`, `Dynamics.IsIsolatedFixedPointSubset`
- `Dynamics.multivaluedFixedPointIndex`, `Dynamics.multivaluedFixedPointIndex_eq_anrFixedPointIndex`, `Dynamics.multivaluedFixedPointIndex_empty`, `Dynamics.multivaluedFixedPointIndex_eq_zero_of_eq_empty`, `Dynamics.nonempty_of_multivaluedFixedPointIndex_ne_zero`, `Dynamics.multivaluedFixedPointIndex_add`, `Dynamics.multivaluedFixedPointIndex_biUnion`, `Dynamics.multivaluedFixedPointIndex_fixedPoints_eq_sum`, `Dynamics.multivaluedFixedPointIndex_eq_of_isSubmap`, `Dynamics.multivaluedFixedPointIndex_unique`, `Dynamics.isClosed_homotopyFixedPoints`, `Dynamics.multivaluedFixedPointIndex_homotopy_slice`, `Dynamics.multivaluedFixedPointIndex_fixedPoints_homotopy`, `Dynamics.locallyCompactSpace_of_isLocalHomeomorph`, `Dynamics.countable_of_isQuotientCoveringMap`, `Dynamics.metrizableSpace_of_isQuotientCoveringMap`, `Dynamics.isAbsoluteNeighborhoodRetractForMetrizable_of_isQuotientCoveringMap`

**Literature-linked results**

- *theorem, exact match* — Proves compactness of fixed-point sets, uniform positive sheet-gap separation on compact domains, and agreement of fixed loci between n-valued maps and local sheet selections. (3 declarations; Schirmer 1984; Schirmer 1984)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; Munkres 2000, *Topology*; [Schirmer 1984](https://doi.org/10.4064/fm-124-3-207-219), *An index and a Nielsen number for n-valued multifunctions*; [Schirmer 1984](https://doi.org/10.4064/fm-121-1-73-80), *Fix-finite approximation of n-valued multifunctions*


### Multivalued Lift-Factor Classes, Nielsen Numbers, and Staecker Orbit Decomposition

`PaperLib.Dynamics.FixedPoints.MultivaluedNielsen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/MultivaluedNielsen.lean) · 57 public theorems · 13 definitions · 1,445 lines

Flags: 2 formalization caveats

Let `p : E → X` be a regular quotient covering map (`hp : IsQuotientCoveringMap p π`) with nonempty preconnected Hausdorff total space `E` over a compact metric base `X`, and let `I` be a finite index type. Lifting a continuous multivalued map `f : C(X, UnorderedConfigurationSpace X I)` to `F : C(E, CoveringOrbitConfigurationSpace p I)` (`proj ∘ F = f ∘ p`) yields single-valued lift-factor maps `liftFactorMap F α i : e ↦ α • F e i` on `E`.

**Main declarations**

- `Dynamics.liftFactorMap`, `Dynamics.liftFactorConjRel`, `Dynamics.existsUnique_wreath_of_lifts`, `Dynamics.existsUnique_liftFactorMap_eq`, `Dynamics.projectedFixedPoints`, `Dynamics.projectedFixedPoints_eq_of_liftFactorSetoid`, `Dynamics.liftFactorSetoid_of_nonempty_inter_projectedFixedPoints`, `Dynamics.fixedPointClass`, `Dynamics.isIsolatedFixedPointSubset_fixedPointClass`, `Dynamics.finite_nonempty_fixedPointClass`
- `Dynamics.multivaluedFixedPointIndex_fixedPointClass_eq_anrFixedPointIndex`, `Dynamics.multivaluedFixedPointIndex_fixedPointClass_of_singleton`
- `Dynamics.multivaluedReidemeisterNumber`, `Dynamics.multivaluedNielsenNumber`, `Dynamics.reidemeisterNumberOfCover`, `Dynamics.nielsenNumberOfCover`, `Dynamics.multivaluedReidemeisterNumber_eq_of_lifts`, `Dynamics.multivaluedNielsenNumber_eq_of_lifts`, `Dynamics.coe_multivaluedNielsenNumber_le_multivaluedReidemeisterNumber`, `Dynamics.coe_multivaluedNielsenNumber_le_enatCard_fixedPoints`, `Dynamics.multivaluedNielsenNumber_eq_zero_of_fixedPoints_eq_empty`, `Dynamics.multivaluedReidemeisterNumber_homotopic`, `Dynamics.multivaluedNielsenNumber_homotopic`
- `Dynamics.orbitIndex`, `Dynamics.orbitLift`, `Dynamics.orbitSubmap`, `Dynamics.isIrreducibleMap_orbitSubmap`, `Dynamics.multivaluedReidemeisterNumber_eq_finsum_orbitSubmap`, `Dynamics.multivaluedNielsenNumber_eq_finsum_orbitSubmap`, `Dynamics.isAbsoluteNeighborhoodRetractForMetrizable_addCircle_one`, `Dynamics.exists_addCircle_fin2_multivaluedNielsen_witness`

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of wreath transitions between multivalued covering lifts, disjoint partition of Fix(f) into compact isolated classes, and cover-conjugation index evaluation. (4 declarations; Schirmer 1984; Brown 2008; Crabb 2017)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; Munkres 2000, *Topology*; [Schirmer 1984](https://doi.org/10.4064/fm-124-3-207-219), *An index and a Nielsen number for n-valued multifunctions*; [Brown 2008](https://doi.org/10.1007/s11784-008-0098-x), *Nielsen numbers of n-valued fiber maps*; [Crabb 2017](https://doi.org/10.36045/bbms/1515035003), *Nielsen-Reidemeister indices for multivalued maps*


### Neighborhood Retracts, Fixed-Point Index Commutativity, and Presentation Independence

`PaperLib.Dynamics.FixedPoints.NeighborhoodRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/NeighborhoodRetract.lean) · 87 public theorems · 20 definitions · 1,103 lines

Flags: 1 formalization caveat

Extra-dimension admissibility for `Dynamics.extraDimMap`, the composition fixed-point bijection $\mathrm{Fix}(g \circ f) \simeq \mathrm{Fix}(f \circ g)$, linear shear homotopies on products of real topological vector spaces, Dold's commutativity theorem, bundled neighborhood retractions (`Dynamics.NeighborhoodRetraction`, `Dynamics.EuclideanNeighborhoodRetraction`), shrunk and unshrunk fixed-point index transfers with presentation independence, compact Hausdorff global nullhomotopy normalization, and concrete `[-1, 1] ⊆ ℝ` retraction witnesses via `DyadicIndex`.

**Main declarations**

- `Dynamics.iterateFixedLocus_extraDimMap`, `Dynamics.IsIterateAdmissiblePair.extraDimMap`, `Dynamics.fixedPointsCompEquiv`: extra-dimension admissibility and $\mathrm{Fix}(g \circ f) \simeq \mathrm{Fix}(f \circ g)$.
- `Dynamics.commutativityBaseMap`, `Dynamics.commutativityHomotopyOne`, `Dynamics.commutativityHomotopyTwo`, `Dynamics.IsExtraDimCompatible`, `Dynamics.IsExtraDimCompatible.apply_comp_eq`, `Dynamics.fixedPointIndex_comp_eq`: linear shear homotopies and Dold's commutativity theorem.
- `Dynamics.NeighborhoodRetraction`, `Dynamics.EuclideanNeighborhoodRetraction`, `Dynamics.NeighborhoodRetraction.shrunkFixedPointIndex`, `Dynamics.NeighborhoodRetraction.unshrunkFixedPointIndex`, `Dynamics.NeighborhoodRetraction.isFixedPointIndex_shrunkFixedPointIndex`, `Dynamics.NeighborhoodRetraction.isFixedPointIndex_unshrunkFixedPointIndex`, `Dynamics.NeighborhoodRetraction.shrunkFixedPointIndex_eq_of_isExtraDimCompatible`, `Dynamics.NeighborhoodRetraction.unshrunkFixedPointIndex_eq_of_isExtraDimCompatible`.
- `Dynamics.isIterateAdmissiblePair_univ_of_compactSpace`, `Dynamics.isIterateAdmissibleHomotopy_univ_of_compactSpace`, `Dynamics.IsFixedPointIndex.apply_univ_eq_one_of_nullhomotopic`, `Dynamics.fixedPointIndex_univ_eq_one_of_nullhomotopic`, `Dynamics.unitIntervalRetraction`.

**Literature-linked results**

- *theorem, exact match* — Establishes extra-dimension admissibility and linear shear-homotopy fixed-point control underlying Dold's commutativity theorem. (2 declarations; Dold 1995; Granas 1972)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Granas 1972](https://doi.org/10.24033/bsmf.1737), *The Leray-Schauder index and the fixed point theory for arbitrary ANRs*


### Oriented Maps, Fréchet Jacobians, and Character-Twisted Fiber Degrees

`PaperLib.Dynamics.FixedPoints.OrientedMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/OrientedMap.lean) · 86 public theorems · 21 definitions · 896 lines

This module formalizes oriented maps $\psi : X \to Y$ (`Dynamics.OrientedMap`) equipped with a Jacobian determinant function $J_\psi : X \to \mathbb{R}$ and a character orientation function $\Phi : X \to \mathbb{R}$, their local ambient, character, and dual `SignType` signs built on `SignType.sign`, multiplicative composition, regular and orientation-regular values, finite fiber degrees (`Dynamics.OrientedMap.ambientFiberDegree`, `Dynamics.OrientedMap.charFiberDegree`) with saturated-bound rigidity and modulo-$2$ parity, finite-dimensional Fréchet Jacobian determinant compatibility (`Dynamics.OrientedMap.ofNormed`, `Dynamics.OrientedMap.IsFrechetOriented`) with chain-rule closure, and the concrete quadratic fold map (`Dynamics.OrientedMap.foldMap`).

**Main declarations**

- `Dynamics.OrientedMap`: oriented map bundling `toFun : X → Y`, `jacobian : X → ℝ`, and `orientFun : X → ℝ`.
- `Dynamics.OrientedMap.ramificationLocus`, `Dynamics.OrientedMap.orientZeroLocus`, `Dynamics.OrientedMap.IsUnramifiedAt`, `Dynamics.OrientedMap.IsOrientRegularAt`: ramification and orientation zero loci and pointwise regularity predicates.
- `Dynamics.OrientedMap.ambientSign`, `Dynamics.OrientedMap.charSign`, `Dynamics.OrientedMap.dualSign`, `Dynamics.OrientedMap.withOrientFun`, `Dynamics.OrientedMap.normalizeAt`, `Dynamics.OrientedMap.comp`: local signs, dual-orientation replacement, reference-point normalization, and multiplicative composition.
- `Dynamics.OrientedMap.fiber`, `Dynamics.OrientedMap.IsRegularValue`, `Dynamics.OrientedMap.IsOrientRegularValue`, `Dynamics.OrientedMap.ambientFiberDegree`, `Dynamics.OrientedMap.charFiberDegree`, `Dynamics.OrientedMap.localDegreeOfFiniteFiber`, `Dynamics.OrientedMap.abs_charFiberDegree_le_card`, `Dynamics.OrientedMap.isOrientRegularValue_of_abs_eq_card`, `Dynamics.OrientedMap.charSign_eq_of_abs_eq_card`, `Dynamics.OrientedMap.charFiberDegree_modEq_card`: fibers, regular values, finite fiber degrees, multiplicity tightness, and parity modulo $2$.
- `Dynamics.OrientedMap.ofNormed`, `Dynamics.OrientedMap.IsFrechetOriented`, `Dynamics.OrientedMap.instIsFrechetOrientedComp`, `Dynamics.OrientedMap.foldMap`: canonical Fréchet-oriented maps on finite-dimensional real normed spaces, chain-rule closure, and quadratic fold non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative sign duality at unramified points and reference-point normalization for oriented maps. (2 declarations; Benevieri & Furi 1998; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Benevieri & Furi 1998](https://openalex.org/W2487278366), *A simple notion of orientability for Fredholm maps of index zero between Banach manifolds and degree theory*


### Attracting Fixed Points and Ostrowski's Exact Linear Convergence Rate Theorem

`PaperLib.Dynamics.FixedPoints.OstrowskiLinearRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/OstrowskiLinearRate.lean) · 19 public theorems · 3 definitions · 765 lines

Euclidean Jacobian matrices, attracting fixed points, R-linear root-convergence factors, and Ostrowski's theorem on fixed-point attraction and exact linear convergence rate for continuously differentiable maps on open subsets of `EuclideanSpace ℝ n` (following A. M. Ostrowski, *Solution of Equations and Systems of Equations*, 2nd ed., Academic Press, 1966, Chapter 22, and W. C. Rheinboldt, *Methods for Solving Systems of Nonlinear Equations*, 2nd ed., SIAM, 1998):

1. **Jacobian matrices, attracting fixed points, and R-factors (`namespace EuclideanSpace`, `namespace HasFDerivAt`)**: `jacobianMatrix`, `IsAttractingFixedPt`, and `rootConvFactor`.
2. **Ostrowski attraction and R-factor upper bound (`namespace EuclideanSpace`)**: geometric decay at every rate `q ∈ (ρ(J(x_*)), 1)` via Stein Lyapunov weighted norms, fixed-point attraction, and `rootConvFactor φ xStar x₀ ≤ (jacobianMatrix φ xStar).realSpectralRadius`.
3. **Exact linear R-convergence rate via Lyapunov invariant cones (`namespace EuclideanSpace`)**: when `0 < (jacobianMatrix φ xStar).realSpectralRadius < 1`, invariant cones around the peripheral eigenspace yield orbits whose `k`-th root error converges to `ρ(J(x_*))`.
4. **Concrete `Fin 2` benchmarks (`namespace EuclideanSpace`)**: contraction witness and unit-radius sharpness counterexample on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `EuclideanSpace.jacobianMatrix`, `EuclideanSpace.jacobianMatrix_def`, `EuclideanSpace.jacobianMatrix_apply`, `EuclideanSpace.toLp_jacobianMatrix_mulVec`, `EuclideanSpace.toEuclideanLin_jacobianMatrix`, `HasFDerivAt.jacobianMatrix_eq`.
- `EuclideanSpace.IsAttractingFixedPt`, `EuclideanSpace.isAttractingFixedPt_def`, `EuclideanSpace.isAttractingFixedPt_iff`, `EuclideanSpace.IsAttractingFixedPt.mem`, `EuclideanSpace.IsAttractingFixedPt.map_eq`, `EuclideanSpace.IsAttractingFixedPt.exists_ball`, `EuclideanSpace.rootConvFactor`, `EuclideanSpace.rootConvFactor_def`.
- `EuclideanSpace.exists_ball_geom_bound_of_realSpectralRadius_lt_one`, `EuclideanSpace.exists_ball_rootConvFactor_le_realSpectralRadius`, `EuclideanSpace.isAttractingFixedPt_of_realSpectralRadius_lt_one`, `EuclideanSpace.exists_orbit_tendsto_root_realSpectralRadius`, `EuclideanSpace.ostrowski_linear_convergence`, `EuclideanSpace.exists_ball_sSup_rootConvFactor_eq_realSpectralRadius`.
- `EuclideanSpace.halfSmul_fin_two_ostrowski_witness`, `EuclideanSpace.not_isAttractingFixedPt_id_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves Ostrowski's attraction theorem when rho(F'(x*)) &lt; 1 and exact attainment sup R_1(x*) = rho(F'(x*)) of the linear root-convergence factor. (3 declarations; Ortega & Rheinboldt 2000; Rheinboldt 1998)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Rheinboldt 1998](https://doi.org/10.1137/1.9781611970012), *Methods for Solving Systems of Nonlinear Equations*


### Ostrowski's Local Linear Convergence Theorem and Adapted Iterate Norms

`PaperLib.Dynamics.FixedPoints.OstrowskiStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/OstrowskiStability.lean) · 30 public theorems · 4 definitions · 759 lines

Flags: 1 formalization caveat

This module develops the Ostrowski–Ortega–Rheinboldt adapted iterate norm associated with a continuous linear endomorphism `L : E →L[𝕜] E` and proves Ostrowski's local linear convergence theorem for fixed-point iterations `x_{k+1} = F(x_k)` near a fixed point `xStar` whose Fréchet derivative has contractive iterate norm or spectral radius strictly below `1`, under standard Lean axioms.

**Main declarations**

- `Dynamics.adaptedIterNorm`, `Dynamics.norm_le_adaptedIterNorm`, `Dynamics.adaptedIterNorm_le_mul_norm`, `Dynamics.adaptedIterNorm_apply_le`, `Dynamics.adaptedIterNorm_pow_apply_le`, `Dynamics.exists_norm_pow_le_of_pow_norm_le`: adapted iterate norm, norm equivalence, contraction, and geometric iterate bounds.
- `Dynamics.exists_pow_norm_le_of_spectralRadius_lt`, `Dynamics.exists_norm_pow_le_of_spectralRadius_lt`: Gelfand formula power bounds on complex Banach spaces.
- `Dynamics.realMatrixSpectralRadius`, `Dynamics.mem_spectrum_complexifiedEuclideanCLM_iff_hasEigenvalue`, `Dynamics.realMatrixSpectralRadius_lt_of_forall_eigenvalue_lt`, `Dynamics.norm_eigenvalue_le_realMatrixSpectralRadius`, `Dynamics.exists_euclidean_pow_opNorm_le_of_realMatrixSpectralRadius_lt`, `Dynamics.exists_euclidean_pow_norm_le_of_realMatrixSpectralRadius_lt`: complexified spectral radius of a real matrix and Euclidean iterate bounds.
- `Dynamics.ostrowski_local_linear_convergence_of_pow_norm_le`, `Dynamics.ostrowski_complex_local_linear_convergence`, `Dynamics.ostrowski_euclidean_local_linear_convergence`: Ostrowski's local linear convergence theorem on normed, complex Banach, and real Euclidean spaces.
- `Dynamics.skewRotationHalfMatrix`, `Dynamics.skewRotationCubicMap`, `Dynamics.ostrowski_skewRotation_finTwo_witness`, `Dynamics.ostrowski_unitSpectralRadius_divergence_counterexample`: planar non-real-eigenvalue witness and unit-spectral-radius divergence counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves adapted-norm contractivity and Gelfand power-norm contraction bounds when the spectral radius is strictly below a threshold. (3 declarations; Ortega & Rheinboldt 2000; Rheinboldt 1998)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Rheinboldt 1998](https://doi.org/10.1137/1.9781611970012), *Methods for Solving Systems of Nonlinear Equations*


### Product Multiplicativity, Skew-Product Factorization, and Linear Orientation Sign

`PaperLib.Dynamics.FixedPoints.ProductDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/ProductDegree.lean) · 32 public theorems · 2 definitions · 960 lines

This module proves product multiplicativity, identity-suspension invariance, and skew-product admissibility and homotopy factorization for the Euclidean fixed-point index and Brouwer degree on `EuclideanSpace ℝ (Fin d)`, transfers 1D Euclidean degree computations to `ℝ` via `PaperLib.Dynamics.euclideanFinOneEquiv`, and evaluates the Brouwer degree of invertible matrices and linear operators on open balls around `0` as `SignType.sign (LinearMap.det L)`.

**Main declarations**

- `PaperLib.Dynamics.fixedPointIndex_euclideanProdMap`, `PaperLib.Dynamics.brouwerTopologicalDegree_euclideanProdMap`, `PaperLib.Dynamics.brouwerDegree_euclideanProdMap`, `PaperLib.Dynamics.brouwerDegree_euclideanProdMap_id_right`, `PaperLib.Dynamics.brouwerDegree_euclideanProdMap_id_left`: product multiplicativity and suspension.
- `PaperLib.Dynamics.isAdmissiblePair_euclideanSkewProdMap`, `PaperLib.Dynamics.isAdmissibleTriple_euclideanSkewProdMap`, `PaperLib.Dynamics.brouwerDegree_euclideanSkewProdMap`: skew-product admissibility and homotopy factorization on star-shaped domains.
- `PaperLib.Dynamics.euclideanFinOneEquiv`, `PaperLib.Dynamics.brouwerDegree_fin_one_eq`, `PaperLib.Dynamics.brouwerDegree_fin_one_smul_sub_ball`, `PaperLib.Dynamics.brouwerDegree_fin_one_smul_sub`, `PaperLib.Dynamics.brouwerDegree_euclideanSkewProdMap_sub`, `PaperLib.Dynamics.brouwerDegree_euclideanSkewProdMap_rev_sub`, `PaperLib.Dynamics.brouwerDegree_euclideanSkewProdMap_sub_ball`, `PaperLib.Dynamics.brouwerDegree_euclideanSkewProdMap_rev_sub_ball`: 1D Euclidean transfer, scalar affine degrees, and 1D-base skew-product formulas.
- `PaperLib.Dynamics.isAdmissibleTriple_toEuclideanCLM_ball`, `PaperLib.Dynamics.brouwerDegree_toEuclideanCLM_ball`, `PaperLib.Dynamics.isAdmissibleTriple_linearMap_ball`, `PaperLib.Dynamics.brouwerDegree_linearMap_ball`, `PaperLib.Dynamics.brouwerDegree_linearMap_ball_eq_one_or_neg_one`, `PaperLib.Dynamics.isAdmissibleTriple_continuousLinearMap_ball`, `PaperLib.Dynamics.brouwerDegree_continuousLinearMap_ball`, `PaperLib.Dynamics.isAdmissibleTriple_continuousLinearEquiv_ball`, `PaperLib.Dynamics.brouwerDegree_continuousLinearEquiv_ball`: admissibility and determinant-sign Brouwer degree formulas for invertible matrices and linear operators on `EuclideanSpace ℝ (Fin d)`.

**Literature-linked results**

- *theorem, exact match* — Proves product multiplicativity, Leray suspension invariance, triangular skew-product factorization, and the linear determinant-sign evaluation deg(L, B_r(0), 0) = sgn det(L). (5 declarations; Deimling 1985; Granas & Dugundji 2003; Dold 1995)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Euclidean Product Domains, Skew-Product Maps, and Block Permutations

`PaperLib.Dynamics.FixedPoints.ProductDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/ProductDomain.lean) · 41 public theorems · 6 definitions · 652 lines

This module defines the canonical coordinate-splitting equivalence, vector concatenation, product domain, product map, and triangular skew-product map on `EuclideanSpace ℝ (Fin (d₁ + d₂))`, proves product admissibility of `Dynamics.IsAdmissibleTriple`, and establishes block-insertion permutations on `Fin (d₁ + d₂)` together with their inverse coordinate formulas, injectivity, and permutation sign identities.

**Main declarations**

- `Dynamics.euclideanProdEquiv`, `Dynamics.euclideanProdVec`, `Dynamics.euclideanProdSet`, `Dynamics.euclideanProdMap`, `Dynamics.euclideanSkewProdMap`: canonical splitting equivalence, vector concatenation, product domain, product map, and triangular skew-product map on `EuclideanSpace ℝ (Fin (d₁ + d₂))`.
- `Dynamics.IsAdmissibleTriple.euclideanProdMap`: product admissibility on `EuclideanSpace ℝ (Fin (d₁ + d₂))`.
- `Dynamics.insertBlockPerm`, `Dynamics.insertBlockPerm_injective`, `Dynamics.finRotate_symm_pow_val`, `Dynamics.sign_blockSwapPerm`, `Dynamics.sign_insertBlockPerm`: block-insertion permutations on `Fin (d₁ + d₂)` and their inverse coordinates, injectivity, cyclic rotation powers, and permutation signs.

**Literature-linked results**

- *theorem, close match* — Establishes openness, boundedness, closure, and frontier product formulas on EuclideanSpace R (Fin (d_1 + d_2)). (4 declarations; Deimling 1985; Munkres 2000)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; Munkres 2000, *Topology*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*


### Product Multiplicativity of the Kuhn Cubical Sperner Index

`PaperLib.Dynamics.FixedPoints.ProductSperner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/ProductSperner.lean) · 8 public theorems · 1 definitions · 877 lines

This module proves that under `Fin.append` concatenation of grid vector fields `F₁ : (Fin d₁ → ℤ) → (Fin d₁ → ℝ)` and `F₂ : (Fin d₂ → ℤ) → (Fin d₂ → ℝ)`, the Kuhn cubical Sperner index `Dynamics.cubeIndex` on a product integer cube `Fin.append m₁ m₂` factors as the product of the factor cube indices (`Dynamics.cubeIndex_spernerVec_finAppend`).

**Main declarations**

- `Dynamics.spernerVec_finAppend`, `Dynamics.spernerVec_finAppend_natAdd`: lexicographic block splitting of `Dynamics.spernerVec` on `Fin.append y₁ y₂`.
- `Dynamics.cubeIndex_dim_zero`: normalization `cubeIndex s m = 1` in dimension `0`.
- `Dynamics.kuhnVertex_insertBlockPerm_lt`, `Dynamics.kuhnVertex_insertBlockPerm_mid`, `Dynamics.kuhnVertex_insertBlockPerm_gt`: Kuhn simplex vertex decomposition under `Dynamics.insertBlockPerm`.
- `Dynamics.cubeIndex_spernerVec_finAppend`: product multiplicativity of the Kuhn cubical Sperner index across `Fin.append`.
- `Dynamics.exists_cubeIndex_spernerVec_finAppend_eq_neg_one`: concrete two-dimensional witness with factor cube indices `1` and `-1` multiplying to `-1`.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative factorization of the Kuhn cubical Sperner index across Cartesian products of integer cubes. (3 declarations; Kuhn 1960; Granas & Dugundji 2003)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*


### Radial Cone Extension and Spherical Topological Degree

`PaperLib.Dynamics.FixedPoints.RadialCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/RadialCone.lean) · 24 public theorems · 2 definitions · 378 lines

Flags: 1 formalization caveat

This module constructs the radial cone extension `Dynamics.radialConeExtension` of self-maps of the unit sphere `Metric.sphere (0 : E) 1` on any real normed space `E` and the spherical topological degree `Dynamics.sphericalDegree` via `Dynamics.brouwerDegree` on `[BrouwerDegreeTheory E]` (including `EuclideanSpace ℝ (Fin d)` via `instBrouwerDegreeTheoryEuclideanSpace`).

**Main declarations**

- `Dynamics.radialConeExtension`, `Dynamics.radialConeExtension_def`, `Dynamics.radialConeExtension_zero`, `Dynamics.radialConeExtension_of_ne_zero`, `Dynamics.radialConeExtension_smul_of_nonneg`, `Dynamics.radialConeExtension_mem_sphere`, `Dynamics.radialConeExtension_coe_sphere`, `Dynamics.radialConeExtension_id`, `Dynamics.radialConeExtension_comp`, `Dynamics.continuous_radialConeExtension`.
- `Dynamics.sphericalDegree`, `Dynamics.sphericalDegree_def`, `Dynamics.isAdmissiblePair_radialConeExtension_ball`, `Dynamics.brouwerDegree_radialConeExtension_ball`.
- `Dynamics.sphericalDegree_homotopy_invariant`, `Dynamics.sphericalDegree_eq_of_forall_ne_neg`, `Dynamics.sphericalDegree_id`, `Dynamics.sphericalDegree_const`.
- `Dynamics.exists_continuous_sphere_sphericalDegree_eq_one_and_zero`: concrete `[Nontrivial]` witnesses distinguishing `id` (degree `1`) and constant maps (degree `0`) on `S^{d}`.

**Literature-linked results**

- *theorem, exact match* — Proves continuity of radial cone extensions, homotopy invariance and Poincaré-Bohl non-antipodal agreement for spherical degrees, deg(id) = 1, and deg(const) = 0. (5 declarations; Dold 1995; Deimling 1985)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*


### Global Real Brouwer Degree and Simple-Root Derivative Sign Formula

`PaperLib.Dynamics.FixedPoints.RealDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/RealDegree.lean) · 44 public theorems · 6 definitions · 715 lines

Flags: 1 formalization caveat

This module constructs the global one-dimensional Brouwer topological degree `Dynamics.brouwerDegree1D` on arbitrary bounded open subsets of `ℝ` via dyadic grid stabilization of `Dynamics.intervalBrouwerDegree`, proves all five Browder degree axioms (`Dynamics.IsBrouwerDegree`), registers the canonical instance `Dynamics.instBrouwerDegreeTheoryReal : Dynamics.BrouwerDegreeTheory ℝ`, deduces uniqueness corollaries identifying every one-dimensional Brouwer degree with `Dynamics.brouwerDegree1D`, and establishes the derivative-sign formula `realSignInt f'` at isolated simple roots (`HasDerivAt` with `f' ≠ 0`).

**Main declarations**

- `Dynamics.EventuallyConstantSeq`, `Dynamics.eventualValue`, `Dynamics.gridTerm`, `Dynamics.gridDegree`, `Dynamics.dyadicStep`, `Dynamics.brouwerDegree1D`: eventually constant integer sequences, dyadic grid degree sums, and the global one-dimensional Brouwer degree.
- `Dynamics.gridDegree_half_eq`, `Dynamics.gridDegree_dyadicStep_eq_of_ge`, `Dynamics.eventuallyConstantSeq_gridDegree`: halving invariance and dyadic stabilization of the grid degree on admissible triples.
- `Dynamics.isBrouwerDegree_brouwerDegree1D`, `Dynamics.instBrouwerDegreeTheoryReal`, `Dynamics.brouwerDegree_real_eq_brouwerDegree1D`, `Dynamics.isBrouwerDegree_eq_brouwerDegree1D`, `Dynamics.brouwerDegree_eq_brouwerDegree1D`, `Dynamics.existsUnique_oneDimBrouwerDegree`: verification of the Browder axioms on `ℝ`, the canonical `BrouwerDegreeTheory ℝ` instance, and existence and uniqueness on admissible triples.
- `Dynamics.brouwerDegree_Ioo_eq_realSignInt_of_hasDerivAt`, `Dynamics.brouwerDegree_eq_realSignInt_of_hasDerivAt`, `Dynamics.exists_Ioo_subset_and_brouwerDegree_ne_zero_of_hasDerivAt`: local and global derivative-sign formulas at isolated simple roots.

**Literature-linked results**

- *theorem, exact match* — Proves dyadic stabilization and Browder's degree axioms for the global 1D Brouwer degree. (4 declarations; Deimling 1985; Browder 1983)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Smooth Regular Approximation and Equivalence of Brouwer Degree Theories

`PaperLib.Dynamics.FixedPoints.RegularApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/RegularApproximation.lean) · 9 public theorems · 0 definitions · 573 lines

This module establishes uniform smooth ($C^\omega / C^\infty$) approximation of continuous maps on compact subsets of finite-dimensional real inner-product spaces via Stone--Weierstrass, Sard regular-value selection for small perturbations, smooth regular approximation preserving boundary omission, and the identification of `TauCeti.brouwerDegree` with `Dynamics.brouwerDegree` on all finite-dimensional real normed vector spaces. As consequences, we prove `Dynamics.IsBrouwerDegree` for `TauCeti.brouwerDegree`, disjoint-domain additivity, and product multiplicativity on both Cartesian products `E₁ × E₂` and Hilbert-sum products `WithLp 2 (E₁ × E₂)`.

**Main declarations**

- `Dynamics.exists_contDiff_norm_sub_lt_of_isCompact`: uniform $C^\omega$ approximation on compact sets in finite-dimensional real inner-product spaces.
- `Dynamics.exists_regular_value_sub_lt`: existence of arbitrarily small regular values via measure-zero critical images.
- `Dynamics.exists_contDiff_regular_near`: smooth approximation of a map on `closure U` omitting `p` on `frontier U` with invertible Fréchet derivative at every `p`-preimage in `U`.
- `Dynamics.tauCeti_brouwerDegree_eq_dynamics_brouwerDegree`: identification of `TauCeti.brouwerDegree` with `Dynamics.brouwerDegree` across any continuous linear equivalence to `EuclideanSpace ℝ (Fin (Module.finrank ℝ E))`.
- `Dynamics.isBrouwerDegree_tauCeti`: verification of the five Browder axioms `Dynamics.IsBrouwerDegree` for `TauCeti.brouwerDegree`.
- `Dynamics.tauCeti_brouwerDegree_add_of_disjoint`, `Dynamics.tauCeti_brouwerDegree_prodMap`, `Dynamics.tauCeti_brouwerDegree_withLp_prodMap`, `Dynamics.tauCeti_brouwerDegree_withLp_prodMap_ball`: disjoint-domain additivity and product multiplicativity for `TauCeti.brouwerDegree`.

**Literature-linked results**

- *theorem, exact match* — Proves smooth regular approximation preserving boundary non-vanishing and Browder axiomatic uniqueness identifying analytical and combinatorial Euclidean Brouwer degrees. (5 declarations; Browder 1983; Deimling 1985)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Regular Equivariant Brouwer Degree and Fixed-Subspace Jacobian Signs

`PaperLib.Dynamics.FixedPoints.RegularEquivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/RegularEquivariant.lean) · 64 public theorems · 9 definitions · 855 lines

Flags: 1 formalization caveat

This module constructs the concrete regular $G$-equivariant Brouwer degree `Dynamics.regularEquivariantDegree` on finite-dimensional real normed $G$-representations valued in the Burnside ring $A(G)$ of a finite group $G$. We establish equivariance of Fréchet derivatives (`MulAction.IsEquivariant.fderiv_smul`) and continuous linear restriction to fixed-point subspaces (`Dynamics.fderivRestrictedFixedSubmodule`, `Dynamics.fderivFixedSubmodule`), the finite-dimensional endomorphism determinant sign (`Dynamics.endDetSign`) and local fixed-point Jacobian sign (`Dynamics.fixedJacobianSign`), subgroup and orbit-type regular fixed-point degrees (`Dynamics.fixedPointRegularDegreeSubgroup`, `Dynamics.fixedPointRegularDegree`) with conjugation invariance across orbit-type representatives, and the reconstructed Burnside-ring degree `Dynamics.regularEquivariantDegree` together with empty-domain vanishing, excision, disjoint additivity, identity normalization, downward recurrence, Kronecker existence, and nontrivial evaluations under $\mathbb{Z}^\times$ acting on $\mathbb{R}$.

**Main declarations**

- `MulAction.IsEquivariant.fderiv_smul`, `MulAction.IsEquivariant.mapsTo_fixedSubmodule_fderiv`, `Dynamics.fderivRestrictedFixedSubmodule`, `Dynamics.fderivFixedSubmodule`: equivariance of Fréchet derivatives and restriction of $Df(x)$ to $V^H$.
- `Dynamics.endDetSign`, `Dynamics.fixedJacobianSign`: finite-dimensional endomorphism determinant sign $\mathrm{sgn}\det(A) \in \{-1, 0, 1\} \subset \mathbb{Z}$ and local fixed-point Jacobian sign $\iota_H(f, x) = \mathrm{sgn}\det(Df^H(x))$.
- `Dynamics.fixedPointRegularDegreeSubgroup`, `Dynamics.fixedPointRegularDegree`, `Dynamics.fixedPointRegularDegree_mk`: regular fixed-point Brouwer degrees over $\Omega \cap V^H \cap f^{-1}(0)$ and independence of orbit-type representative.
- `Dynamics.regularEquivariantDegree`, `Dynamics.regularEquivariantDegree_excision`, `Dynamics.regularEquivariantDegree_additivity`, `Dynamics.regularEquivariantDegree_id_of_mem`, `Dynamics.regularEquivariantDegree_coeff_recurrence`, `Dynamics.regularEquivariantDegree_existence`: the regular $G$-equivariant Brouwer degree in $A(G)$ and its fundamental properties.

**Literature-linked results**

- *theorem, exact match* — Proves G-equivariance of Fréchet derivatives, invariance of H-fixed subspaces, and regular Jacobian-sign sum evaluations. (3 declarations; Balanov, Krawcewicz, Rybicki & Steinlein 2010; Balanov, Krawcewicz & Ruan 2006; Ize & Vignoli 2003)

**Sources**: [Ize & Vignoli 2003](https://doi.org/10.1515/9783110200027), *Equivariant Degree Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Balanov, Krawcewicz, Rybicki & Steinlein 2010](https://doi.org/10.1007/s11784-010-0033-9), *A short treatise on the equivariant degree theory and its applications*; [Balanov, Krawcewicz & Ruan 2006](https://doi.org/10.3934/dcds.2006.15.983), *Applied equivariant degree, part I: An axiomatic approach to primary degree*


### Regular-Value Jacobian-Sign Sum and Poincaré–Hopf Formulas on Balls and Boxes

`PaperLib.Dynamics.FixedPoints.RegularValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/RegularValue.lean) · 21 public theorems · 0 definitions · 974 lines

This module proves the local Fréchet linearization degree formula at regular points and the regular-value Jacobian-sign sum formula for the Euclidean Brouwer degree on `EuclideanSpace ℝ (Fin d)`, together with Poincaré–Hopf regular-zero sign-sum, odd-parity, and interior zero-existence theorems for inward-pointing vector fields on closed Euclidean balls `Metric.closedBall c R` and compact coordinate boxes `Set.pi Set.univ fun i ↦ Set.Icc (a i) (b i)` (transported via `EuclideanSpace.equiv (Fin d) ℝ`), as well as multi-dimensional linear and nonlinear 3-zero witnesses and boundary-sharpness counterexamples.

**Main declarations**

- `Dynamics.brouwerDegree_linearMap_ball_center`, `Dynamics.brouwerDegree_linearMap_sub_ball`, `Dynamics.brouwerDegree_neg_sub_ball`: shifted linear and antipodal-sink ball degree formulas.
- `Dynamics.exists_pos_forall_mem_Ioo_brouwerDegree_ball_eq_sign_det`: local isolation and determinant-sign Brouwer degree formula at a regular point.
- `Dynamics.finite_preimage_singleton_inter_of_regular`, `Dynamics.brouwerDegree_eq_sum_sign_det_of_regular`, `Dynamics.brouwerDegree_eq_finsum_sign_det_of_regular`: finiteness of regular fibers and the regular-value Jacobian-sign sum formula.
- `Dynamics.brouwerDegree_ball_of_inward`, `Dynamics.exists_zero_ball_of_inward`, `Dynamics.poincareHopf_closedBall_of_inward`, `Dynamics.odd_ncard_zeros_closedBall_of_inward`: inward-ball Brouwer degree `(-1) ^ d`, zero existence, Poincaré–Hopf sign sum, and odd parity.
- `Dynamics.exists_zero_box_of_inward`, `Dynamics.poincareHopf_box_of_inward`, `Dynamics.odd_ncard_zeros_box_of_inward`, `Dynamics.exists_zero_det_lt_zero_box_of_inward`: inward-box zero existence, Poincaré–Hopf sign sum, and odd-dimension parity and negative-Jacobian existence.
- `Dynamics.poincareHopf_neg_id_closedBall`, `Dynamics.poincareHopf_neg_id_box`, `Dynamics.poincareHopf_cubic_three_zeros_box_fin_three`, `Dynamics.not_inward_and_sign_det_ne_id_closedBall_odd`, `Dynamics.not_inward_and_sign_det_ne_id_box_odd`, `Dynamics.ncard_zeros_eq_zero_add_three_box`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves finiteness of regular fibers, the Jacobian determinant-sign sum formula deg(f, U, y) = sum_{x} sgn det f'(x), and Poincaré-Hopf index-sum and odd-parity theorems for inward vector fields. (6 declarations; Deimling 1985; Browder 1983; Krasnosel’skiĭ & Zabreĭko 1984)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Krasnosel’skiĭ & Zabreĭko 1984](https://doi.org/10.1007/978-3-642-69409-7), *Geometrical Methods of Nonlinear Analysis*; [Browder 1983](https://doi.org/10.1090/s0273-0979-1983-15153-4), *Fixed point theory and nonlinear problems*


### Topological Component Sign Dichotomy

`PaperLib.Dynamics.FixedPoints.SignDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoints/SignDichotomy.lean) · 22 public theorems · 2 definitions · 280 lines

This module formalizes the topological component sign dichotomy for continuous functions into linearly ordered topological spaces on preconnected and connected complements of their zero loci, bridges global sign constancy and exclusive sign dichotomy to `Dynamics.OrientedMap` orientation functions outside `Dynamics.OrientedMap.orientZeroLocus`, proves volume-density sign cancellation in strict ordered rings and constancy of continuous $\{-1, 1\}$-valued functions on open real intervals, and provides concrete non-vacuity and non-tautology witnesses on $\mathbb{R}$ via `Dynamics.OrientedMap.foldMap`.

**Main declarations**

- `Dynamics.IsGloballyNonnegOn`, `Dynamics.IsGloballyNonposOn`: global non-negativity and non-positivity predicates on subsets $A \subseteq X$.
- `Dynamics.sign_eq_on_diff_zeroLocus_of_isPreconnected`, `Dynamics.isGloballyNonnegOn_or_nonpos_of_isPreconnected_diff`, `Dynamics.xor_nonneg_nonpos_of_isConnected_diff_zeroLocus`: constancy of `SignType.sign` on preconnected complements of zero loci and exclusive component sign dichotomy on connected complements.
- `Dynamics.OrientedMap.sign_orientFun_eq_on_diff_orientZeroLocus`, `Dynamics.OrientedMap.xor_nonneg_nonpos_orientFun_of_isConnected_diff`: specialization to the character orientation function and orientation zero locus of an `OrientedMap`.
- `Dynamics.sign_mul_density_eq_sign`, `Dynamics.isConst_of_continuousOn_Ioo`: sign cancellation against a non-vanishing ambient volume density and constancy of continuous $\{-1, 1\}$-valued functions on open real intervals.

**Literature-linked results**

- *theorem, close match* — Proves constant strict sign and exclusive nonneg/nonpos dichotomy on connected zero-locus complements and bridges them to OrientedMap orientation functions. (4 declarations; Benevieri & Furi 1998; Munkres 2000)

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Benevieri & Furi 1998](https://openalex.org/W2487278366), *A simple notion of orientability for Fredholm maps of index zero between Banach manifolds and degree theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*


