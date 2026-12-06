# Surface

Area `PaperLib.AlgebraicGeometry.Surface` of DeepMind's PaperLib: 34 modules, 1,845 public theorems, 371 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineSurfaceFibration/PlaneCancellation` | 28 | Affine Plane Cancellation and Bonnet–Miyanishi–Kambayashi Quotient Surjectivity |
| `AffineSurfaceFibration/PlinthPrincipality` | 1 | Plinth Principality from Quotient Surjectivity |
| `AffineSurfaceFibration/WildAutomorphism` | 19 | Wild Threefold Automorphisms and the Shestakov–Umirbaev Criterion |
| `Blowup` | 135 | Point-Blowup Intersection Extensions, Castelnuovo `(-1)`-Curves, and Contraction Termination |
| `BranchProjection` | 25 | Branch Multiplicity Combinatorics |
| `ComplexDelPezzo/ConicFibrations` | 14 | Conic Bundle Fibrations and Reducible Fibers on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/ConicLogPullback` | 12 | Logarithmic Pullbacks and Poincaré Residues of Conic Bundle Fibrations |
| `ComplexDelPezzo/CremonaPolynomial` | 17 | Framed Cremona Transforms, General Position Preservation, and Divisor Dimensions |
| `ComplexDelPezzo/CremonaPolynomialBase` | 50 | Coordinate-Torus Cremona Transforms and Polynomial Multiplicity Spaces |
| `ComplexDelPezzo/CremonaTransform` | 15 | Standard Quadratic Cremona Biholomorphisms on Complex Plane Blow-Ups |
| `ComplexDelPezzo/GeneralPosition` | 58 | Del Pezzo General Position, Formal Multiplicity Filtration, and Rational Configurations |
| `ComplexDelPezzo/LineEquivariance` | 12 | Intrinsic Lines and Weyl-Group Equivariance on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/Lines` | 18 | Geometry of Lines and Line-Complement Manifolds on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/LocalLogForm` | 33 | Local Logarithmic One-Forms, Cauchy Lasso Residues, and Liouville Vanishing |
| `ComplexDelPezzo/LogForms` | 22 | Logarithmic One-Forms, Poincaré Residues, and Period Nondegeneracy on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/MultiplicityVanishing` | 8 | Multiplicity-Space Vanishing and Coordinate Non-Divisibility on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/PlaneBlowup` | 86 | Simultaneous Point Blow-Ups of the Complex Projective Plane |
| `ComplexDelPezzo/StandardConicBundle` | 25 | Standard Conic Bundle Morphism and Local Blow-Up Charts on Complex Del Pezzo Surfaces |
| `ComplexDelPezzo/WeylTransport` | 20 | Framed Cremona Biholomorphisms and Weyl-Group Transport on Plane Blow-Ups |
| `DelPezzo/Basic` | 66 | Del Pezzo Hyperbolic Lattices, Characteristic Parity, Degree Bounds, and Cremona Reflections |
| `DelPezzo/Classification` | 28 | Classification of Del Pezzo $(-1)$-Curves, ADE Roots, the $27$ Lines, and the Eichler Family |
| `DelPezzo/Conic` | 27 | Del Pezzo Conic Bundle Classes, $15$-Type Enumeration, Reducible Fibers, and Pencil Uniqueness |
| `DelPezzo/DoubleSix` | 123 | Schläfli Double-Sixes, Weyl Reflections, and Cremona–Gale Duality |
| `DelPezzo/WeylGroup` | 73 | The Del Pezzo Weyl Group, Signature Character, and Noether Degree Descent |
| `EllipticChain` | 33 | Minus-Two Chains on Numerically Gorenstein Elliptic Resolution Graphs |
| `EllipticSequence` | 105 | Yau's Elliptic Sequence and Numerically Gorenstein Elliptic Graphs |
| `EllipticSurface/KodairaFibre` | 216 | Kodaira Fibres, Ogg--Saito Valuations, and the Shioda--Tate Formula |
| `EllipticSurface/LocalKodaira` | 50 | Local Kodaira Fibre Classification and Oguiso's Euler Characteristic Formula |
| `EllipticSurface/SectionDenominator` | 40 | Square-and-Cube Section Denominators and Explicit Section Intersections |
| `EllipticSurface/WeierstrassPencil` | 111 | Polynomial Weierstrass Pencils, Surface Fibrations, and Projective-Line Chart Models |
| `HirzebruchCurvePoly` | 16 | Univariate Separable Products and Bivariate Curve Polynomials |
| `RealDelPezzo` | 99 | Real Del Pezzo Lattices, Galois Involutions, Quadric Blowups, and Conic Bundles |
| `ResolutionGraph` | 128 | Weighted Dual Resolution Graphs, Fundamental Cycles, and Elliptic Cycles |
| `ZariskiDecomposition` | 132 | Stieltjes Matrices and the Fujita–Zariski Decomposition of Surface Divisors |

### Affine Plane Cancellation and Bonnet–Miyanishi–Kambayashi Quotient Surjectivity

`PaperLib.AlgebraicGeometry.Surface.AffineSurfaceFibration.PlaneCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/AffineSurfaceFibration/PlaneCancellation.lean) · 28 public theorems · 3 definitions · 993 lines

Flags: **2 megatheorems** (stated, not proved) · 6 results depend on megatheorems

This module formalizes the Fujita–Miyanishi–Sugie–Russell–Kambayashi Affine Plane Cancellation Theorem (`PaperLib.Algebra.nonempty_algEquiv_mvPolynomial_fin_two_of_mvPolynomial`) over perfect fields and the Bonnet–Miyanishi–Kambayashi Quotient Surjectivity Theorem (`PaperLib.AffineSurfaceFibration.exists_algEquiv_kerSubalgebra_and_surjective_comap`) over characteristic-zero fields as canonical `PaperLib` megatheorems, alongside the bivariate polynomial kernel predicate (`PaperLib.Derivation.HasBivariatePolynomialKernel`), base-case witnesses, sharpness counterexamples, and unconditional `@[megatheorem_corollary]` consequences including Miyanishi's Threefold Kernel Theorem (`PaperLib.Derivation.hasBivariatePolynomialKernel_of_isLocallyNilpotent`).

**Megatheorems (literature results taken as axioms)**

- `nonempty_algEquiv_mvPolynomial_fin_two_of_mvPolynomial` — Fujita–Miyanishi–Sugie–Russell–Kambayashi Affine Plane Cancellation Theorem [Fujita 1979; Miyanishi & Sugie 1980; Russell 1981; Kambayashi 1975]
- `exists_algEquiv_kerSubalgebra_and_surjective_comap` — Bonnet–Miyanishi–Kambayashi Quotient Surjectivity Theorem [Bonnet 2002; Miyanishi 1985; Kambayashi 1975; Freudenburg 2017]

**Main declarations**

- `PaperLib.Derivation.HasBivariatePolynomialKernel`, `PaperLib.Derivation.hasBivariatePolynomialKernel_def`, `PaperLib.Derivation.hasBivariatePolynomialKernel_iff`: bivariate polynomial kernel predicate (under standard Lean axioms).
- `PaperLib.Derivation.hasBivariatePolynomialKernel_conjAlgEquiv_iff`, `PaperLib.Derivation.hasBivariatePolynomialKernel_iff_exists_algebraicIndependent`: conjugation invariance and algebraically independent two-generator characterization.
- `PaperLib.Derivation.hasBivariatePolynomialKernel_pderiv_zero`, `PaperLib.Derivation.hasBivariatePolynomialKernel_X_one_smul_pderiv_zero`, `PaperLib.Derivation.not_hasBivariatePolynomialKernel_zero`, `PaperLib.Derivation.not_hasBivariatePolynomialKernel_pderiv_zero_of_charP`, `PaperLib.Derivation.ne_zero_pderiv_zero_zmod_two`, `PaperLib.Derivation.isLocallyNilpotent_pderiv_zero_zmod_two`, `PaperLib.Derivation.not_hasBivariatePolynomialKernel_pderiv_zero_zmod_two`, `PaperLib.Derivation.not_hasBivariatePolynomialKernel_euler`, `PaperLib.Derivation.exists_nontrivial_hasBivariatePolynomialKernel`, `PaperLib.Derivation.exists_nontrivial_not_hasBivariatePolynomialKernel`, `PaperLib.AffineSurfaceFibration.exists_algEquiv_kerSubalgebra_and_surjective_comap_pderiv_zero`, `PaperLib.AffineSurfaceFibration.exists_injective_mvPolynomial_fin_two_not_surjective_comap`: proved in Lean with standard axioms, base-case witnesses, characteristic-`p`, Euler, and surjectivity sharpness counterexamples, and `[Nontrivial]` witnesses.
- `PaperLib.Algebra.nonempty_algEquiv_mvPolynomial_fin_two_of_fin_zero`, `PaperLib.Algebra.nonempty_algEquiv_mvPolynomial_fin_two_self`, `PaperLib.Algebra.not_nonempty_algEquiv_mvPolynomial_fin_two_of_fin_one`, `PaperLib.Algebra.exists_derivation_kerSubalgebra_algEquiv_of_polynomial`, `PaperLib.Derivation.exists_algEquiv_polynomial_kerSubalgebra_of_exists_apply_eq_one`, `PaperLib.Derivation.slice_rank_one_tfae`: base cases, dimension-match sharpness, derivation-transport bridge, slice polynomial algebra isomorphism, and slice/rank-one four-way equivalence under standard Lean axioms.
- `PaperLib.Algebra.nonempty_algEquiv_mvPolynomial_fin_two_of_mvPolynomial`, `PaperLib.AffineSurfaceFibration.exists_algEquiv_kerSubalgebra_and_surjective_comap`: canonical `megatheorem`s for Fujita–Miyanishi–Sugie–Russell–Kambayashi Affine Plane Cancellation and Bonnet–Miyanishi–Kambayashi Quotient Surjectivity.
- `PaperLib.Algebra.nonempty_algEquiv_mvPolynomial_fin_two_of_polynomial`, `PaperLib.Derivation.hasBivariatePolynomialKernel_of_isLocallyNilpotent`, `PaperLib.Derivation.exists_algebraicIndependent_kerSubalgebra_eq_adjoin`, `PaperLib.Derivation.hasBivariatePolynomialKernel_of_exists_apply_eq_one`, `PaperLib.Derivation.slice_rank_one_tfae_of_isLocallyNilpotent`, `PaperLib.Derivation.two_le_rank_of_plinthIdeal_ne_top`: `@[megatheorem_corollary]` consequences.

**Sources**: [Miyanishi 2000](https://doi.org/10.1090/crmm/012), *Open Algebraic Surfaces*; [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Fujita 1979](https://doi.org/10.3792/pjaa.55.106), *On Zariski problem*; [Miyanishi & Sugie 1980](https://doi.org/10.1215/kjm/1250522319), *Affine surfaces containing cylinderlike open sets*; [Russell 1981](https://doi.org/10.1007/bf01450704), *On affine-ruled rational surfaces*; [Kambayashi 1975](https://doi.org/10.1016/0021-8693(75)90058-7), *On the absence of nontrivial separable forms of the affine plane*; [Bonnet 2002](https://doi.org/10.1007/bf01253462), *Surjectivity of quotient maps for algebraic (C, +)-actions and polynomial maps with contractible fibers*; [Miyanishi 1985](https://zbmath.org/0614.13012), *Normal affine subalgebras of a polynomial ring*


### Plinth Principality from Quotient Surjectivity

`PaperLib.AlgebraicGeometry.Surface.AffineSurfaceFibration.PlinthPrincipality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/AffineSurfaceFibration/PlinthPrincipality.lean) · 1 public theorems · 3 definitions · 1,164 lines

This module proves, under standard Lean axioms alone, that if a nonzero locally nilpotent `k`-derivation `D` on `MvPolynomial (Fin 3) k` over a characteristic-zero field `k` admits a `k`-algebra isomorphism `φ : MvPolynomial (Fin 2) k ≃ₐ[k] D.kerSubalgebra` such that the induced map on prime spectra `PrimeSpectrum.comap (D.kerSubalgebra.val.comp φ.toAlgHom).toRingHom` is surjective, then `D.plinthIdeal` is a principal ideal of `D.kerSubalgebra`.

**Main declarations**

- `PaperLib.AffineSurfaceFibration.isPrincipal_plinthIdeal_of_algEquiv_and_surjective_comap`: plinth principality from bivariate polynomial kernel and surjective quotient map on prime spectra, proved under standard Lean axioms.
- `plinth-principality:sec` module scope.
- `plinth-principality:thm-plinth-principality-from-surjective-comap`: `PaperLib.AffineSurfaceFibration.isPrincipal_plinthIdeal_of_algEquiv_and_surjective_comap`.

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Daigle & Kaliman 2009](https://doi.org/10.4153/cmb-2009-054-5), *A Note on Locally Nilpotent Derivations and Variables of k[X, Y, Z]*; [Bonnet 2002](https://doi.org/10.1007/bf01253462), *Surjectivity of quotient maps for algebraic (C, +)-actions and polynomial maps with contractible fibers*


### Wild Threefold Automorphisms and the Shestakov–Umirbaev Criterion

`PaperLib.AlgebraicGeometry.Surface.AffineSurfaceFibration.WildAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/AffineSurfaceFibration/WildAutomorphism.lean) · 19 public theorems · 1 definitions · 973 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module formalizes the Shestakov–Umirbaev wildness criterion for coordinate-fixing automorphisms of the three-variable polynomial ring `F[X_0, X_1, X_2]` over a characteristic-zero field `F` (`PaperLib.MvPolynomial.not_mem_tameSubgroup_of_weightInitialForm`, a canonical `PaperLib` megatheorem), together with its universal interface `PaperLib.MvPolynomial.ShestakovUmirbaevWildCriterionProperty` under standard Lean axioms, `@[megatheorem_corollary]` consequences, and foundational theory under standard Lean axioms for coordinate degrees, affine automorphisms, elementary base cases, and sharpness counterexamples.

**Megatheorems (literature results taken as axioms)**

- `not_mem_tameSubgroup_of_weightInitialForm` — Shestakov–Umirbaev Wildness Criterion [Shestakov & Umirbaev 2003; van den Essen, Kuroda & Crachiola 2021]

**Main declarations**

- `PaperLib.MvPolynomial.ShestakovUmirbaevWildCriterionProperty`, `PaperLib.MvPolynomial.shestakovUmirbaevWildCriterionProperty_def`, `PaperLib.MvPolynomial.image_compl_fin_three_eq_pair`: universal wildness criterion predicate and three-variable complement-image helper.
- `PaperLib.MvPolynomial.totalDegree_pos_of_isCoordinate`, `PaperLib.MvPolynomial.three_le_sum_totalDegree_of_algEquiv`, `PaperLib.MvPolynomial.totalDegree_le_one_of_mem_affineSubgroup`, `PaperLib.MvPolynomial.totalDegree_eq_one_of_mem_affineSubgroup`, `PaperLib.MvPolynomial.mem_affineSubgroup_iff_forall_totalDegree_le_one`, `PaperLib.MvPolynomial.sum_totalDegree_eq_three_of_mem_affineSubgroup`, `PaperLib.MvPolynomial.sum_totalDegree_eq_three_iff_mem_affineSubgroup`, `PaperLib.MvPolynomial.algebraicIndependent_weightInitialForm_of_mem_affineSubgroup`, `PaperLib.MvPolynomial.three_lt_sum_totalDegree_of_not_algebraicIndependent_weightInitialForm`: degree bounds and affine-automorphism characterizations under standard Lean axioms.
- `PaperLib.MvPolynomial.weightInitialForm_mem_adjoin_of_elementaryAut`: elementary base case under standard Lean axioms.
- `PaperLib.MvPolynomial.not_mem_tameSubgroup_of_weightInitialForm`: canonical `megatheorem` for the Shestakov–Umirbaev wildness criterion for coordinate-fixing threefold automorphisms.
- `PaperLib.MvPolynomial.shestakovUmirbaevWildCriterionProperty`, `PaperLib.MvPolynomial.not_mem_tameSubgroup_of_not_algebraicIndependent_weightInitialForm`, `PaperLib.MvPolynomial.not_mem_tameSubgroup_of_weightInitialForm_distinct`, and `PaperLib.MvPolynomial.not_mem_tameSubgroup_of_not_algebraicIndependent_weightInitialForm_distinct` (`@[megatheorem_corollary]` consequences).
- `PaperLib.MvPolynomial.exists_tame_pairwise_algIndep_not_mem_adjoin_of_sum_le_three`, `PaperLib.MvPolynomial.exists_tame_not_mem_affine_pairwise_algIndep`, `PaperLib.MvPolynomial.exists_tame_not_mem_adjoin_of_not_pairwise_algIndep`: sharpness counterexamples under standard Lean axioms for degree sum, initial-form non-containment, and pairwise algebraic independence (complementing `MvPolynomial.shearedTypeIAut` for fixed-coordinate sharpness).

**Sources**: [van den Essen, Kuroda & Crachiola 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*; [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Shestakov & Umirbaev 2003](https://doi.org/10.1090/s0894-0347-03-00440-5), *The tame and the wild automorphisms of polynomial rings in three variables*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*


### Point-Blowup Intersection Extensions, Castelnuovo `(-1)`-Curves, and Contraction Termination

`PaperLib.AlgebraicGeometry.Surface.Blowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/Blowup.lean) · 135 public theorems · 17 definitions · 1,141 lines

When a smooth algebraic surface is blown up at a smooth rational point, its Picard and Néron–Severi lattice extends orthogonally to $N \times \mathbb{Z}$ by the exceptional class $e_{\mathrm{exc}} = (0, 1)$, satisfying $\widetilde{B}(e_{\mathrm{exc}}, e_{\mathrm{exc}}) = -1$, orthogonality to total transforms $\pi^*(x) = (x, 0)$, strict transforms $\mathrm{st}_m(x) = (x, -m)$, and canonical discrepancy $\widetilde{\kappa}(\kappa) = (\kappa, 1)$. Conversely, Castelnuovo's numerical `(-1)`-criterion $B(c, c) = -1 \land B(\kappa, c) = -1$ splits $(N, B, \kappa)$ isometrically as the point blowup of $(c^\perp, B|_{c^\perp}, \kappa_c)$ with $\kappa_c = \kappa - c$ and $B(\kappa_c, \kappa_c) = B(\kappa, \kappa) + 1$.

**Main declarations**

- `LinearMap.BilinForm.pointBlowupForm`, `LinearMap.BilinForm.pointBlowupExceptional`, `LinearMap.BilinForm.pointBlowupTotalTransform`, `LinearMap.BilinForm.pointBlowupPushforward`, `LinearMap.BilinForm.pointBlowupStrictTransform`, `LinearMap.BilinForm.pointBlowupCanonical`, `LinearMap.BilinForm.IsMinusOneClass`, `LinearMap.BilinForm.blowdownProj`, `LinearMap.BilinForm.contractCanonical`, `LinearMap.BilinForm.bilinVirtualGenus`.
- `LinearMap.BilinForm.isSymm_pointBlowupForm_iff`, `LinearMap.BilinForm.nondegenerate_pointBlowupForm_iff`, `LinearMap.BilinForm.isMinusOneClass_pointBlowupExceptional`, `LinearMap.BilinForm.pointBlowupForm_pointBlowupCanonical_self`, `LinearMap.BilinForm.pointBlowupForm_strictTransform_adjunction`, `LinearMap.BilinForm.bilinVirtualGenus_pointBlowupStrictTransform`, `LinearMap.BilinForm.bilinVirtualGenus_pointBlowupStrictTransform_lt_of_two_le`, `LinearMap.BilinForm.bilinVirtualGenus_pointBlowupStrictTransform_lt_of_le_neg_one`.
- `LinearMap.BilinForm.blowdownProj_mem_orthogonal`, `LinearMap.BilinForm.blowdownProj_eq_self_iff`, `LinearMap.BilinForm.isCompl_orthogonal_span_of_apply_self_eq_neg_one`, `LinearMap.BilinForm.blowdownSplitEquiv`, `LinearMap.BilinForm.blowdownSplitIsometryEquiv`, `LinearMap.BilinForm.pointBlowupForm_restrict_orthogonal_eq`, `LinearMap.BilinForm.contractCanonical_self_apply`.
- `LinearMap.BilinForm.finrank_orthogonal_add_one_of_apply_self_eq_neg_one`, `LinearMap.BilinForm.contractCanonical_self_add_finrank_orthogonal`, `LinearMap.BilinForm.IsCastelnuovoStep`, `LinearMap.BilinForm.IsCastelnuovoChain`, `LinearMap.BilinForm.IsCastelnuovoChain.finrank_add`, `LinearMap.BilinForm.IsCastelnuovoChain.canonical_self_eq`, `LinearMap.BilinForm.IsCastelnuovoChain.add_one_le_finrank`, `LinearMap.BilinForm.IsCastelnuovoChain.le_finrank_sub_one`.
- `LinearMap.BilinForm.blownUpPlaneForm`, `LinearMap.BilinForm.blownUpPlaneCanonical`, `LinearMap.BilinForm.isMinusOneClass_blownUpPlane_exceptional`, `LinearMap.BilinForm.not_isMinusOneClass_blownUpPlane_line`, `LinearMap.BilinForm.not_isMinusOneClass_blownUpPlane_double_exceptional`, `LinearMap.BilinForm.exists_isCastelnuovoStep_and_not_blownUpPlane`.

**Literature-linked results**

- *theorem, exact match* — Lattice-theoretic point-blowup intersection form, strict/total transforms, canonical extension, and Castelnuovo (-1)-classes. (8 declarations; Hartshorne 1977; Beauville 1996; Fulton 1984)
- *theorem, exact match* — Adjunction for strict transforms, Castelnuovo contraction steps, Noether-style K^2 + rho invariance, and termination bound. (7 declarations; Hartshorne 1977; Beauville 1996; Bădescu 2001)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*; [Fulton 1984](https://doi.org/10.1007/978-3-662-02421-8), *Intersection Theory*


### Branch Multiplicity Combinatorics

`PaperLib.AlgebraicGeometry.Surface.BranchProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/BranchProjection.lean) · 25 public theorems · 6 definitions · 327 lines

Combinatorics of finite contact multiplicity tuples `n : Fin h → ℕ` arising from fibers of generic projections of algebraic surfaces onto `ℙ²`. Under such projections, simple branch points correspond to ordinary tangents of branching weight `1`, double points of the branch curve arise as either bitangent nodes (`(2, 2, 1, …, 1)`) or simple asymptotic cusps (`(3, 1, …, 1)`) of branching weight `2`, and higher singularities require branching weight at least `3`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.branchingWeight`: total branching excess `∑ i, (n i - 1)`.
- `PaperLib.AlgebraicGeometry.asymptoticWeight`: excess contact `∑ i, (n i - 2)` beyond ordinary tangency.
- `PaperLib.AlgebraicGeometry.tangencyCount`: number of indices `i` with `2 ≤ n i`.
- `PaperLib.AlgebraicGeometry.IsKTangent`: predicate `k ≤ tangencyCount n`.
- `PaperLib.AlgebraicGeometry.IsAsymptoticTangent`: predicate `∃ i, 3 ≤ n i`.
- `PaperLib.AlgebraicGeometry.IsSimpleAsymptotic`: predicate `asymptoticWeight n = 1`.

**Main results**

- `PaperLib.AlgebraicGeometry.asymptoticWeight_add_tangencyCount`: weight decomposition `asymptoticWeight n + tangencyCount n = branchingWeight n`.
- `PaperLib.AlgebraicGeometry.branchingWeight_add_length_eq_sum`: degree conservation `branchingWeight n + h = ∑ i, n i` for positive tuples.
- `PaperLib.AlgebraicGeometry.asymptoticWeight_le_branchingWeight`, `PaperLib.AlgebraicGeometry.tangencyCount_le_branchingWeight`: domination by branching weight.
- `PaperLib.AlgebraicGeometry.isAsymptoticTangent_iff_asymptoticWeight_pos`, `PaperLib.AlgebraicGeometry.IsSimpleAsymptotic.isAsymptoticTangent`, `PaperLib.AlgebraicGeometry.exists_ge_two_iff_branchingWeight_pos`: positivity criteria.
- `PaperLib.AlgebraicGeometry.branchingWeight_eq_two_iff`, `PaperLib.AlgebraicGeometry.length_add_two_eq_sum_of_branchingWeight_eq_two`: double-branch contact dichotomy and degree relation.
- `PaperLib.AlgebraicGeometry.three_le_branchingWeight_iff`: triple-branch contact trichotomy.

**Literature-linked results**

- *theorem, exact match* — Branching and asymptotic weights, tangency count, and k-tangent / asymptotic contact predicates. (6 declarations; Wall 2004; Casas-Alvero 2000; Hartshorne 1977)
- *theorem, exact match* — Branching weight decomposition, degree conservation, double-branch dichotomy, and triple-branch trichotomy. (4 declarations; Hartshorne 1977; Wall 2004)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*


### Conic Bundle Fibrations and Reducible Fibers on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.ConicFibrations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/ConicFibrations.lean) · 14 public theorems · 5 definitions · 726 lines

Building on the standard conic bundle morphism `AlgebraicGeometry.stdConicBundleMap` from `PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.StandardConicBundle`, this module identifies all $r - 1$ reducible fibers of $\phi_{H - E_0}$ ($3 \le r \le 8$) as exact unions of pairs of geometric $(-1)$-curves and transports the fibration via Weyl-group biholomorphisms to every conic class $C \in \mathcal{C}(r)$, constructing the holomorphic surjective morphism `AlgebraicGeometry.delPezzoConicMap` ($X_r \to \mathbb{P}^1(\mathbb{C})$), its $r - 2$ distinct finite critical values `AlgebraicGeometry.delPezzoConicPunctures`, its $r - 1$ distinct reducible fiber pairs `AlgebraicGeometry.delPezzoConicFibers`, and its holomorphic restriction `AlgebraicGeometry.delPezzoConicMapOnComplement` ($Y_r \to \mathbb{C} \setminus \Sigma_C$).

**Main declarations**

- `AlgebraicGeometry.preimage_stdConicBundleMap_coe`, `AlgebraicGeometry.preimage_stdConicBundleMap_infty`: exact reducible fiber decompositions of the standard conic bundle $\phi_{H - E_0}$.
- `AlgebraicGeometry.delPezzoConicWeylWord`, `AlgebraicGeometry.delPezzoConicWeylWord_eval`, `AlgebraicGeometry.delPezzoConicMap`, `AlgebraicGeometry.delPezzoConicPunctures`, `AlgebraicGeometry.delPezzoConicFibers`: Weyl-transported conic bundle fibrations $\phi_C : X_r \to \mathbb{P}^1(\mathbb{C})$ for every $C \in \mathcal{C}(r)$ ($3 \le r \le 8$).
- `AlgebraicGeometry.contMDiff_delPezzoConicMap`, `AlgebraicGeometry.surjective_delPezzoConicMap`, `AlgebraicGeometry.injective_delPezzoConicPunctures`, `AlgebraicGeometry.delPezzoConicFibers_mem_minusOne`, `AlgebraicGeometry.delPezzoConicFibers_sum_eq`, `AlgebraicGeometry.delPezzoConicFibers_injective`, `AlgebraicGeometry.preimage_delPezzoConicMap_coe`, `AlgebraicGeometry.preimage_delPezzoConicMap_infty`: holomorphicity, surjectivity, distinctness of punctures and reducible fibers, and exact preimage decompositions of $\phi_C$.
- `AlgebraicGeometry.delPezzoConicMap_ne_infty_of_mem_complement`, `AlgebraicGeometry.delPezzoConicMapOnComplement`, `AlgebraicGeometry.coe_delPezzoConicMapOnComplement`, `AlgebraicGeometry.contMDiff_delPezzoConicMapOnComplement`: holomorphic restriction $\phi_C|_{Y_r} : Y_r \to \mathbb{C} \setminus \Sigma_C$.

**Literature-linked results**

- *theorem, exact match* — Weyl-transported holomorphic conic bundle morphisms, critical-value punctures, and reducible fiber pairs on complex del Pezzo surfaces. (5 declarations; Dolgachev 2012; Demazure 1980; Sarkisov 1983; Beauville 1977)
- *theorem, exact match* — Holomorphicity, surjectivity, reducible-fiber identification, and restriction to the line-complement manifold. (6 declarations; Dolgachev 2012; Demazure 1980; Sarkisov 1983)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Demazure 1980](https://doi.org/10.1007/bfb0085875), *Surfaces de Del Pezzo — I*; [Sarkisov 1983](https://doi.org/10.1070/im1983v020n02abeh001354), *On conic bundle structures*; [Beauville 1977](https://doi.org/10.24033/asens.1329), *Variétés de Prym et jacobiennes intermédiaires*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*


### Logarithmic Pullbacks and Poincaré Residues of Conic Bundle Fibrations

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.ConicLogPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/ConicLogPullback.lean) · 12 public theorems · 3 definitions · 1,219 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module proves that for $3 \le r \le 8$, a configuration $p : \mathrm{Fin}\,r \hookrightarrow \mathbb{P}^2(\mathbb{C})$ in del Pezzo general position, a conic bundle class $C \in \mathcal{C}(r)$, and a finite puncture index $k \in \mathrm{Fin}\,(r - 2)$, the pulled-back logarithmic $1$-form $\omega_{C, k} := (\phi_C|_{Y_r})^*(dz / (z - \sigma_{C, k}))$ belongs to the integral logarithmic $1$-form lattice `AlgebraicGeometry.delPezzoIntegralLogFormSpace` inside `AlgebraicGeometry.DelPezzoLogFormSpace`, and computes its exact Poincaré residue along every $(-1)$-line $\ell \in \mathcal{E}(r)$ as $\mathbf{1}_{f_{C, k}}(\ell) - \mathbf{1}_{f_{C, r - 2}}(\ell)$.

**Main definitions**

- `AlgebraicGeometry.stdConicMapOnComplement`: holomorphic restriction $\phi_{H - E_0}|_{Y_r} : Y_r \to \mathbb{C} \setminus \Sigma_0$ of the standard conic bundle to the open line complement.

**Main results**

- `AlgebraicGeometry.stdConicBundleMap_ne_infty_of_mem_complement`, `AlgebraicGeometry.coe_stdConicMapOnComplement`, `AlgebraicGeometry.contMDiff_stdConicMapOnComplement`: well-definedness and holomorphicity of the complement restriction $\phi_{H - E_0}|_{Y_r}$.
- `AlgebraicGeometry.delPezzoConicPunctures_eq_stdConicPunctures`, `AlgebraicGeometry.coe_delPezzoConicMapOnComplement_eq_stdConicBundleMap`, `AlgebraicGeometry.val_delPezzoConicMapOnComplement_eq_stdConicMapOnComplement`: Weyl-word factorization of $\phi_C|_{Y_r}$ through the standard conic bundle.
- `AlgebraicGeometry.dlogOnPuncturedPlane_pullback_stdConicMapOnComplement_mem`, `AlgebraicGeometry.delPezzoPoincareResidue_dlog_stdConicMapOnComplement`: logarithmic pole membership and exact Poincaré residue formula for $\phi_{H - E_0}|_{Y_r}$.
- `AlgebraicGeometry.dlogOnPuncturedPlane_pullback_delPezzoConicMapOnComplement_mem`, `AlgebraicGeometry.delPezzoPoincareResidue_dlog_delPezzoConicMapOnComplement`, `AlgebraicGeometry.dlogOnPuncturedPlane_pullback_delPezzoConicMapOnComplement_mem_integral`, `AlgebraicGeometry.delPezzoPoincareResidueInt_dlog_delPezzoConicMapOnComplement`: logarithmic membership, integral lattice membership, and integral Poincaré residue formula for every conic bundle class $C \in \mathcal{C}(r)$.

**Literature-linked results**

- *theorem, exact match* — Restriction of the standard conic bundle morphism to the complement of the lines on a complex del Pezzo surface. (1 declaration; Deligne 1970; Saito 1980; Dolgachev 2012)
- *theorem, exact match* — Membership of pulled-back dlog forms in the logarithmic one-form space and exact Poincaré residue evaluation along reducible conic fibers. (6 declarations; Deligne 1970; Saito 1980; Griffiths & Harris 1994)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*


### Framed Cremona Transforms, General Position Preservation, and Divisor Dimensions

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.CremonaPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/CremonaPolynomial.lean) · 17 public theorems · 3 definitions · 1,320 lines

Transporting the coordinate-torus Cremona strict-transform isomorphism by projective linear frames $A \in \mathrm{GL}_3(\mathbb{C})$ establishes linear isomorphisms $V_p(d, m) \simeq V_{\mathrm{Cr}_A(p)}(d', m')$, proves that del Pezzo general position ($3 \le r \le 8$) is preserved under quadratic Cremona transformations, and computes $\dim_{\mathbb{C}} V_p(d, m) = 1$ for $(-1)$-classes ($d \ge 1$) and $\dim_{\mathbb{C}} V_p(d, m) = 2$ for conic bundle classes by Noether descent.

**Main declarations**

- `AlgebraicGeometry.cremonaConfig`, `AlgebraicGeometry.exists_cremonaFrameEquiv`, `AlgebraicGeometry.cremonaFrameEquiv`, `AlgebraicGeometry.cremonaConfigPolyEquiv`, `AlgebraicGeometry.finrank_polyMultiplicitySpace_cremonaConfig`.
- `AlgebraicGeometry.isInCoordTorus_of_isInDelPezzoGeneralPosition_stdThreePoints`, `AlgebraicGeometry.isInDelPezzoGeneralPosition_stdCremonaPoints`, `AlgebraicGeometry.IsInDelPezzoGeneralPosition.cremonaConfig`, `AlgebraicGeometry.IsInDelPezzoGeneralPosition.cremonaConfig_cremonaFrameEquiv`.
- `AlgebraicGeometry.finrank_polyMultiplicitySpace_of_isDelPezzoMinusOne`, `AlgebraicGeometry.finrank_polyMultiplicitySpace_minusOne_eq_one`, `AlgebraicGeometry.finrank_polyMultiplicitySpace_of_isDelPezzoConicClass`, `AlgebraicGeometry.finrank_polyMultiplicitySpace_conic_eq_two`, `AlgebraicGeometry.explicitGeneralPositionEight_cremona_nonvacuity`.

**Literature-linked results**

- *theorem, exact match* — Framed quadratic Cremona transform of point tuples in P^2 and induced linear isomorphism on multiplicity spaces. (3 declarations; Dolgachev 2012; Demazure 1980; Dolgachev & Iskovskikh 2009)
- *theorem, exact match* — Preservation of del Pezzo general position under Cremona transforms and dimension formulas h^0 = 1 for (-1)-classes and h^0 = 2 for conic classes. (5 declarations; Dolgachev 2012; Demazure 1980; Manin 1986)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Coble 1929](https://doi.org/10.1090/coll/010), *Algebraic Geometry and Theta Functions*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*


### Coordinate-Torus Cremona Transforms and Polynomial Multiplicity Spaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.CremonaPolynomialBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/CremonaPolynomialBase.lean) · 50 public theorems · 11 definitions · 1,008 lines

On $\mathbb{P}^2(\mathbb{C}) = \mathbb{P}\,\mathbb{C}(\mathrm{Fin}\,3 \to \mathbb{C})$, the standard quadratic Cremona involution $\mathrm{Cr} : [X_0 : X_1 : X_2] \mapsto [X_1 X_2 : X_0 X_2 : X_0 X_1]$ pulls back homogeneous polynomials of degree $d$ with multiplicities $\ge m_k$ at the three coordinate vertices $p_0, p_1, p_2$ to polynomials divisible by $X_0^{m_0} X_1^{m_1} X_2^{m_2}$. Factoring out this monomial defines the strict-transform operator $\mathcal{T}_{d, m}$ establishing mutually inverse $\mathbb{C}$-linear isomorphisms $V_p(d, m) \simeq V_{p'}(d', m')$ along the Picard reflection $s_{0, 1, 2}$ when $p_0, p_1, p_2$ are the coordinate vertices and $p_j$ ($j \ge 3$) lie in the open coordinate torus.

**Main declarations**

- `AlgebraicGeometry.stdThreePoints`, `AlgebraicGeometry.polyMultiplicitySpace`, `AlgebraicGeometry.polyMultiplicitySpaceLinearEquiv`, `AlgebraicGeometry.polyMultiplicitySpacePermEquiv`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_stdThreePoints_iff`, `AlgebraicGeometry.coeff_eq_zero_of_hasProjMultiplicityAtLeast_stdThreePoints`.
- `AlgebraicGeometry.cremonaPullback`, `AlgebraicGeometry.cremonaStrictTransform`, `AlgebraicGeometry.cremonaStrictTransformLinearMap`, `AlgebraicGeometry.monomial_mul_cremonaStrictTransform`, `AlgebraicGeometry.isHomogeneous_cremonaStrictTransform`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_cremonaStrictTransform_vertex`, `AlgebraicGeometry.cremonaStrictTransform_cremonaStrictTransform`.
- `AlgebraicGeometry.IsInCoordTorus`, `AlgebraicGeometry.cremonaPoint`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_cremonaStrictTransform_iff_of_isInCoordTorus`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_cremonaStrictTransform_of_isInCoordTorus`, `AlgebraicGeometry.stdCremonaPoints`, `AlgebraicGeometry.stdCremonaPolyEquiv`, `AlgebraicGeometry.finrank_polyMultiplicitySpace_stdCremonaPoints`.

**Literature-linked results**

- *theorem, exact match* — Standard coordinate triangle, polynomial multiplicity subspaces, and standard Cremona strict-transform equivalence. (8 declarations; Dolgachev 2012; Demazure 1980; Dolgachev & Iskovskikh 2009)
- *theorem, exact match* — Involutivity of the standard Cremona action on coordinate-torus points and dimension invariance of multiplicity spaces. (4 declarations; Dolgachev 2012; Demazure 1980)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*


### Standard Quadratic Cremona Biholomorphisms on Complex Plane Blow-Ups

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.CremonaTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/CremonaTransform.lean) · 15 public theorems · 10 definitions · 1,322 lines

This module lifts the standard three-point quadratic Cremona involution `stdCremonaPoints` ($3 \le r$) to a global biholomorphism `stdCremonaBlowupEquiv` between simultaneous complex plane blow-ups `ComplexPlaneBlowup pts` and `ComplexPlaneBlowup (stdCremonaPtsEmb ...)`, analyzes its action on exceptional curves and coordinate lines, and records symmetry helpers for `complexPlaneBlowupCongr`, `complexPlaneBlowupLinear`, and `complexPlaneBlowupPerm`.

**Main declarations**

- `AlgebraicGeometry.stdCremonaPoints_injective`, `AlgebraicGeometry.isOpen_isInCoordTorus`, `AlgebraicGeometry.dense_liftFromComplement_coordTorus`, `AlgebraicGeometry.complexPlaneBlowupCongr`: coordinate-torus topology and congruence lifts.
- `AlgebraicGeometry.stdCremonaPtsEmb`, `AlgebraicGeometry.stdCremonaBlowupEquiv`, `AlgebraicGeometry.blowdown_stdCremonaBlowupEquiv_of_isInCoordTorus`, `AlgebraicGeometry.image_exceptionalCurve_stdCremonaBlowupEquiv_ge`, `AlgebraicGeometry.mem_image_exceptionalCurve_stdCremonaBlowupEquiv_of_not_mem_range`, `AlgebraicGeometry.finite_exceptionalCurve_blowdown_mem_range_cremona`: global standard Cremona biholomorphisms, coordinate-torus blowdown action, exceptional-curve images, and finite exceptional overlaps.
- `AlgebraicGeometry.blowdown_complexPlaneBlowupLinear_symm`, `AlgebraicGeometry.blowdown_complexPlaneBlowupPerm_symm`: inverse blowdown identities for linear and permutation blow-up biholomorphisms.

**Literature-linked results**

- *theorem, exact match* — Biholomorphism induced by the standard quadratic Cremona transformation on simultaneous point blowups of CP^2. (3 declarations; Dolgachev 2012; Demazure 1980; Dolgachev & Iskovskikh 2009)
- *theorem, exact match* — Compatibility of the Cremona blowup biholomorphism with blowdown on the coordinate torus and exceptional divisors. (4 declarations; Dolgachev 2012; Demazure 1980)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*


### Del Pezzo General Position, Formal Multiplicity Filtration, and Rational Configurations

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.GeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/GeneralPosition.lean) · 58 public theorems · 26 definitions · 1,468 lines

On $\mathbb{P}^2(\mathbb{C}) = \mathbb{P}\,\mathbb{C}(\mathrm{Fin}\,3 \to \mathbb{C})$, a configuration $p : \mathrm{Fin}\,r \to \mathbb{P}^2(\mathbb{C})$ ($0 \le r \le 8$) lies in del Pezzo general position when its points are pairwise distinct, no three lie on a line, no six lie on a conic, and no eight lie on a plane cubic singular at one of them. We develop scale-invariant vanishing `projPolyVanishes`, formal multiplicity `HasProjMultiplicityAtLeast`, the affine and blow-up divisibility filtration, the effective ADE $(-2)$-root characterization, $\mathrm{GL}_3$ and $\mathrm{PGL}_3$ invariance, four-point normalization, an explicit rational configuration, and sharpness counterexamples.

**Main declarations**

- `AlgebraicGeometry.projPolyVanishes`, `AlgebraicGeometry.HasProjMultiplicityAtLeast`, `AlgebraicGeometry.projAffineChartPoly`, `AlgebraicGeometry.projBlowupChartPoly`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_iff_affine_or_blowup`, `AlgebraicGeometry.hasProjMultiplicityAtLeast_iff_length_eq_sub_one`, `AlgebraicGeometry.aeval_zero_X_of_projBlowupChartPoly_eq_mul`, `AlgebraicGeometry.aeval_zero_X_eq_zero_iff_hasProjMultiplicityAtLeast_succ`.
- `AlgebraicGeometry.IsInDelPezzoGeneralPosition`, `AlgebraicGeometry.isInDelPezzoGeneralPosition_iff_no_effective_root`, `AlgebraicGeometry.stdFourPoints`, `AlgebraicGeometry.exists_linearEquiv_comp_stdFourPoints`, `AlgebraicGeometry.existsUnique_pgl_smul_stdFourPoints`.
- `AlgebraicGeometry.explicitGeneralPositionEight`, `AlgebraicGeometry.explicitGeneralPosition`, `AlgebraicGeometry.isInDelPezzoGeneralPosition_explicitGeneralPositionEight`, `AlgebraicGeometry.collinearThreePoints`, `AlgebraicGeometry.conicSixPoints`, `AlgebraicGeometry.nodalCubicEightPoints`.

**Literature-linked results**

- *theorem, exact match* — Projective vanishing multiplicity filtration, del Pezzo general-position predicate, and explicit rational configuration of 8 points in general position. (6 declarations; Demazure 1980; Manin 1986; Dolgachev 2012)
- *theorem, exact match* — Verification of an explicit 8-point general-position configuration and sharpness counterexamples for all three degeneracy strata. (6 declarations; Demazure 1980; Manin 1986; Dolgachev 2012)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*


### Intrinsic Lines and Weyl-Group Equivariance on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.LineEquivariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/LineEquivariance.lean) · 12 public theorems · 1 definitions · 1,312 lines

For $0 \le r \le 8$ and a configuration $p : \mathrm{Fin}\,r \hookrightarrow \mathbb{P}^2(\mathbb{C})$ in del Pezzo general position, this module defines the intrinsic geometric $(-1)$-curves `AlgebraicGeometry.delPezzoLine hr8 hgp ℓ` ($\ell \in \mathcal{E}(r)$) on `AlgebraicGeometry.ComplexPlaneBlowup pts` and establishes their equivariance under configuration congruences, projective linear automorphisms, base-point permutations, framed quadratic Cremona biholomorphisms, and arbitrary Weyl-group words `AlgebraicGeometry.weylWordBlowupEquiv`.

**Main declarations**

- `AlgebraicGeometry.delPezzoLine`, `AlgebraicGeometry.delPezzoLine_exceptional`, `AlgebraicGeometry.delPezzoLine_of_not_isDelPezzoMinusOne`, `AlgebraicGeometry.delPezzoLine_eq_closure_of_mem`, `AlgebraicGeometry.isClosed_delPezzoLine`, `AlgebraicGeometry.mem_delPezzoLine_of_not_mem_range`, `AlgebraicGeometry.mem_delPezzoLine_hyperplane_sub_two_of_not_mem_range`: intrinsic geometric lines $L(\ell) \subseteq \mathrm{Bl}_p(\mathbb{P}^2(\mathbb{C}))$.
- `AlgebraicGeometry.exists_root_near_of_aeval_zero_X_ne_zero`: local complex perturbation lemma for roots of a two-variable polynomial $H(t, z)$ with $H(0, u) = 0$ and $H(0, Z) \ne 0$, proved via the maximum modulus principle.
- `AlgebraicGeometry.image_delPezzoLine_complexPlaneBlowupCongr`, `AlgebraicGeometry.image_delPezzoLine_complexPlaneBlowupLinear`, `AlgebraicGeometry.image_delPezzoLine_complexPlaneBlowupPerm`, `AlgebraicGeometry.image_delPezzoLine_cremonaBlowupEquiv`, `AlgebraicGeometry.image_delPezzoLine_weylWordBlowupEquiv`: functoriality and Weyl-group equivariance of geometric lines.

**Literature-linked results**

- *theorem, exact match* — Intrinsic complex submanifold of a blown-up plane representing a (-1)-curve class on a complex del Pezzo surface. (1 declaration; Demazure 1980; Dolgachev 2012; Manin 1986)
- *theorem, exact match* — Closedness of intrinsic del Pezzo lines and equivariance under PGL_3, permutations, Cremona transforms, and arbitrary Weyl words. (6 declarations; Demazure 1980; Dolgachev 2012; Dolgachev & Iskovskikh 2009)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*


### Geometry of Lines and Line-Complement Manifolds on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.Lines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/Lines.lean) · 18 public theorems · 6 definitions · 1,167 lines

Building on the intrinsic geometric lines `AlgebraicGeometry.delPezzoLine` and their Weyl-group equivariance from `PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.LineEquivariance`, this module establishes the smooth rational curve structure and exact intersection geometry of lines on complex del Pezzo surfaces ($3 \le r \le 8$), defines the closed line divisor `AlgebraicGeometry.delPezzoLineDivisor` ($L_r = \bigcup_{\ell \in \mathcal{E}(r)} L(\ell)$) and the open line-complement complex surface `AlgebraicGeometry.delPezzoLineComplement` ($Y_r = X_r \setminus L_r$), constructs Weyl-group biholomorphisms on $Y_r$, proves that $Y_r$ is nonempty, dense, and path-connected for all $0 \le r \le 8$, and shows that the smooth locus $L(\ell)^{\circ} = L(\ell) \setminus \bigcup_{\ell' \neq \ell} L(\ell')$ of every line is nonempty and connected ($3 \le r \le 8$).

**Main declarations**

- `AlgebraicGeometry.exists_closedEmbedding_delPezzoLine`, `AlgebraicGeometry.nonempty_delPezzoLine`, `AlgebraicGeometry.delPezzoLine_ne_of_ne`, `AlgebraicGeometry.disjoint_delPezzoLine_of_form_eq_zero`, `AlgebraicGeometry.finite_inter_delPezzoLine`, `AlgebraicGeometry.existsUnique_mem_inter_delPezzoLine_of_form_eq_one`: smooth rational curve embeddings $\mathbb{P}^1(\mathbb{C}) \hookrightarrow X_r$, distinctness, and exact intersection theory of geometric lines.
- `AlgebraicGeometry.delPezzoLineDivisor`, `AlgebraicGeometry.isClosed_delPezzoLineDivisor`, `AlgebraicGeometry.image_delPezzoLineDivisor_weylWordBlowupEquiv`: the closed Weyl-invariant line divisor $L_r \subseteq X_r$.
- `AlgebraicGeometry.delPezzoLineComplement`, `AlgebraicGeometry.blowdown_not_mem_range_of_mem_delPezzoLineComplement`, `AlgebraicGeometry.weylWordLineComplementEquiv`, `AlgebraicGeometry.nonempty_delPezzoLineComplement`, `AlgebraicGeometry.dense_delPezzoLineComplement`, `AlgebraicGeometry.isPathConnected_delPezzoLineComplement`: the open line-complement complex manifold $Y_r = X_r \setminus L_r$ and its connectedness.
- `AlgebraicGeometry.delPezzoLineSmoothLocus`, `AlgebraicGeometry.nonempty_delPezzoLineSmoothLocus`, `AlgebraicGeometry.isConnected_delPezzoLineSmoothLocus`: nonemptiness and connectedness of the smooth locus $L(\ell)^\circ$ of each line.

**Literature-linked results**

- *theorem, exact match* — Boundary divisor of all (-1)-curves, open line-complement complex manifold, Weyl-word biholomorphisms, and smooth boundary locus. (4 declarations; Dolgachev 2012; Manin 1986; Demazure 1980)
- *theorem, exact match* — Disjointness/finiteness of line intersections, density and path-connectedness of the line complement, and connectedness of each smooth line locus. (7 declarations; Dolgachev 2012; Demazure 1980)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*


### Local Logarithmic One-Forms, Cauchy Lasso Residues, and Liouville Vanishing

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.LocalLogForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/LocalLogForm.lean) · 33 public theorems · 8 definitions · 1,389 lines

General local analytic infrastructure for logarithmic `1`-forms on two-dimensional complex manifolds, Cauchy contour-integral residue extraction along polydisc circles and lasso loops, logarithmic derivative decompositions for holomorphic ratios, and Liouville vanishing of global holomorphic `1`-forms on the Riemann sphere `OnePoint ℂ` and on `ℙ ℂ (Fin 3 → ℂ) \ F` for finite `F`.

**Main declarations**

- `Complex.polydiscOpens`, `Complex.puncturedPolydiscOpens`, `Complex.dlogFirstCoord`, `Complex.dlogFirstCoord_apply`, `Complex.dlogFirstCoord_inChartAt`, `Complex.restrictPolydisc`, `Complex.restrictPolydisc_apply`, `Complex.restrictPolydisc_inChartAt`
- `Complex.polydiscCircleLoop`, `Complex.isPiecewiseContMDiffOn_polydiscCircleLoop`, `Complex.iteratedIntegralList_polydiscCircleLoop_dlogFirstCoord`, `Complex.iteratedIntegralList_polydiscCircleLoop_holomorphic`, `Complex.iteratedIntegralList_polydiscCircleLoop_logDecomp`, `Complex.eq_of_dlogFirstCoord_add_restrictPolydisc_eq`
- `Complex.exists_piecewiseContMDiffOn_path_of_connected`, `Complex.iteratedIntegralList_pushforward_polydiscCircleLoop`, `Complex.exists_lasso_loop_eq_two_pi_I_mul`
- `Complex.dlogOfNonvanishing`, `Complex.dlogOfNonvanishing_apply`, `Complex.dlogOfNonvanishing_const`, `Complex.dlogOfNonvanishing_mul`, `Complex.dlogOfNonvanishing_div`, `Complex.dlogOfNonvanishing_pow`, `Complex.dlogOfNonvanishing_pullback`, `Complex.dlogOnPuncturedPlane_pullback_ratio`, `Complex.dlogOfNonvanishing_firstCoord_pow_mul`, `Complex.dlog_ratio_polydisc_decomp`
- `Complex.holomorphicOneForm_onePoint_eq_zero`, `Complex.holomorphicOneForm_compl_finite_projPlane_eq_zero`

**Literature-linked results**

- *theorem, exact match* — Polydisc and punctured polydisc charts, logarithmic differential dz_1/z_1, lasso loops, and dlog of nonvanishing holomorphic functions. (6 declarations; Deligne 1970; Saito 1980; Griffiths & Harris 1994)
- *theorem, exact match* — Local logarithmic decomposition of ratio differentials and Hartogs/Liouville vanishing of holomorphic one-forms on CP^2 minus finitely many points. (5 declarations; Deligne 1970; Griffiths & Harris 1994)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*


### Logarithmic One-Forms, Poincaré Residues, and Period Nondegeneracy on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.LogForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/LogForms.lean) · 22 public theorems · 16 definitions · 1,472 lines

Global closed holomorphic `1`-forms on $Y_r = X_r \setminus L_r$ ($3 \le r \le 8$) with logarithmic poles along all geometric $(-1)$-lines $L(\ell)$ ($\ell \in \mathcal{E}(r)$), adapted polydisc charts along $L(\ell)^{\circ}$, overlap residue invariance via Gleason's problem on polydiscs, the $\mathbb{C}$-linear Poincaré residue isomorphism and its integral lattice, Weyl equivariance, residue injectivity by Liouville vanishing on projective lines, and period nondegeneracy on piecewise-$C^1$ loops.

**Main declarations**

- `AlgebraicGeometry.AdaptedLineChart`, `AlgebraicGeometry.AdaptedLineChart.restrictPunctured`, `AlgebraicGeometry.AdaptedLineChart.shrink`, `AlgebraicGeometry.AdaptedLineChart.shift`, `AlgebraicGeometry.AdaptedLineChart.transport`, `AlgebraicGeometry.exists_adaptedLineChart`: adapted holomorphic polydisc charts along the smooth loci $L(\ell)^{\circ}$.
- `AlgebraicGeometry.adaptedLineChart_transfer_of_mem_inter`, `AlgebraicGeometry.adaptedLineChart_residue_eq_of_mem_inter`: chart transfer and overlap residue invariance via Gleason division.
- `AlgebraicGeometry.HasLogarithmicPolesAlongLines`, `AlgebraicGeometry.DelPezzoLogFormSpace`, `AlgebraicGeometry.delPezzoPoincareResidue`, `AlgebraicGeometry.delPezzoPoincareResidue_eq_of_adaptedLineChart`, `AlgebraicGeometry.delPezzoIntegralLogFormSpace`, `AlgebraicGeometry.delPezzoPoincareResidueInt`, `AlgebraicGeometry.pullback_weylWordLineComplementEquiv_mem_delPezzoLogFormSpace`, `AlgebraicGeometry.delPezzoPoincareResidue_pullback_weylWordLineComplementEquiv`: logarithmic `1`-forms on $Y_r$, Poincaré residues, integral lattice, and Weyl equivariance.
- `AlgebraicGeometry.delPezzoPoincareResidue_injective`, `AlgebraicGeometry.delPezzoPoincareResidueInt_injective`, `AlgebraicGeometry.periodNondegenerate_delPezzoLogFormSpace`: injectivity of the Poincaré residue map and period nondegeneracy on $Y_r$.

**Literature-linked results**

- *theorem, exact match* — Adapted boundary charts, space of logarithmic one-forms along del Pezzo lines, and complex/integral Poincaré residue homomorphisms. (6 declarations; Deligne 1970; Saito 1980; Griffiths & Harris 1994)
- *theorem, exact match* — Weyl-equivariance and injectivity of the Poincaré residue map and period nondegeneracy on complex del Pezzo line complements. (5 declarations; Deligne 1970; Saito 1980)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Saito 1980](https://doi.org/10.15083/00039637), *Theory of logarithmic differential forms and logarithmic vector fields*


### Multiplicity-Space Vanishing and Coordinate Non-Divisibility on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.MultiplicityVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/MultiplicityVanishing.lean) · 8 public theorems · 1 definitions · 712 lines

For $0 \le r \le 8$ and a configuration $p : \mathrm{Fin}\,r \to \mathbb{P}^2(\mathbb{C})$ in del Pezzo general position, this module proves by strong induction on degree via Noether--Cremona descent that the polynomial multiplicity space $V_p(d, m)$ vanishes whenever $d \ge 1$ and $\sum_i m_i \ge 3 d$, deduces exactness of base-point multiplicities and coordinate-line non-divisibility for positive-degree $(-1)$-curves, and constructs the canonical homogeneous generator `AlgebraicGeometry.delPezzoLinePoly` of $V_p(\ell_1, -\ell_2)$.

**Main declarations**

- `AlgebraicGeometry.polyMultiplicitySpace_eq_bot_of_three_mul_le_sum`: vanishing of $V_p(d, m)$ for $r \le 8$, $d \ge 1$, and $\sum_i m_i \ge 3 d$.
- `AlgebraicGeometry.not_hasProjMultiplicityAtLeast_succ_of_isDelPezzoMinusOne`: no nonzero $F \in V_p(\ell_1, -\ell_2)$ ($\ell \in \mathcal{E}(r)$, $\ell_1 \ge 1$) vanishes to order $\ge -\ell_2(i) + 1$ at $p_i$.
- `AlgebraicGeometry.not_dvd_X_of_isDelPezzoMinusOne_stdThreePoints`: no coordinate linear form $X_k$ divides a nonzero $F \in V_p(\ell_1, -\ell_2)$ when $p_0, p_1, p_2$ are the coordinate vertices and both $\ell$ and $s_{0, 1, 2}(\ell)$ have positive degree.
- `AlgebraicGeometry.delPezzoLinePoly`, `AlgebraicGeometry.delPezzoLinePoly_mem`, `AlgebraicGeometry.delPezzoLinePoly_ne_zero`, `AlgebraicGeometry.exists_smul_eq_of_mem_polyMultiplicitySpace_minusOne`: canonical generator of the $1$-dimensional polynomial space of a positive-degree $(-1)$-class.

**Literature-linked results**

- *theorem, exact match* — Unique (up to scalar) homogeneous polynomial defining the plane-curve image of a non-exceptional del Pezzo (-1)-class. (1 declaration; Demazure 1980; Dolgachev 2012)
- *theorem, exact match* — Vanishing of multiplicity spaces when sum(m_i) >= 3d, exactness of base multiplicities, and uniqueness up to scaling of delPezzoLinePoly. (6 declarations; Demazure 1980; Dolgachev 2012; Manin 1986)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*


### Simultaneous Point Blow-Ups of the Complex Projective Plane

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.PlaneBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/PlaneBlowup.lean) · 86 public theorems · 31 definitions · 1,469 lines

Flags: 1 formalization caveat

This file constructs the choice-free simultaneous blow-up `AlgebraicGeometry.ComplexPlaneBlowup pts` of `ℙ ℂ (Fin 3 → ℂ)` at an injective configuration `pts : Fin r ↪ ℙ ℂ (Fin 3 → ℂ)` of `r` points as the closed dual-pencil incidence locus inside `ℙ ℂ (Fin 3 → ℂ) × (Fin r → ℙ ℂ (Fin 3 → ℂ))`, and equips it with its canonical two-dimensional complex analytic manifold structure.

**Main declarations**

- `AlgebraicGeometry.projDot`, `AlgebraicGeometry.projContragredient`, `AlgebraicGeometry.projOrthogonal`, `AlgebraicGeometry.projCross`, `AlgebraicGeometry.projJoiningLine`: projective dot-product incidence, contragredient action, cross product, and holomorphic dual joining line (`AlgebraicGeometry.contMDiffOn_projJoiningLine`, `AlgebraicGeometry.contMDiffAt_projJoiningLine`).
- `AlgebraicGeometry.existsUnique_linearEquiv_comp_eq_of_ker_eq`, `AlgebraicGeometry.det2_apply_eq_zero_iff`: canonical `GL_2(ℂ)` transition between surjective quotient projections `ℂ³ →ₗ[ℂ] ℂ²` with equal kernel and `2 × 2` determinant invariance.
- `AlgebraicGeometry.ComplexPlaneBlowup`, `AlgebraicGeometry.ComplexPlaneBlowup.blowdown`, `AlgebraicGeometry.ComplexPlaneBlowup.blowupLine`, `AlgebraicGeometry.exceptionalCurve`: simultaneous blow-up carrier, projections, exceptional fibers, and topological instances.
- `AlgebraicGeometry.blowupComplementOpens`, `AlgebraicGeometry.liftFromComplement`, `AlgebraicGeometry.IsCenteredFrameAt`, `AlgebraicGeometry.framedChartDomain`, `AlgebraicGeometry.framedBlowupChartMap`, `AlgebraicGeometry.framedBlowupPartialDiffeomorph`: open complement embedding, local blow-up charts in any centered frame at `pts i`, and complex manifold instances (`ChartedSpace`, `IsManifold`).
- `AlgebraicGeometry.contMDiff_blowdown`, `AlgebraicGeometry.surjective_blowdown`, `AlgebraicGeometry.isProperMap_blowdown`, `AlgebraicGeometry.contMDiff_blowupLine`, `AlgebraicGeometry.complexPlaneBlowupEmptyDiffeomorph`, `AlgebraicGeometry.exceptionalCurveMap`, `AlgebraicGeometry.complexPlaneBlowupPerm`, `AlgebraicGeometry.complexPlaneBlowupLinear`: global morphisms, holomorphic exceptional-curve embeddings, and `S_r` / `GL_3(ℂ)` functoriality.

**Literature-linked results**

- *theorem, exact match* — Projective joining line, simultaneous point blowup manifold of CP^2, blowdown projection, and exceptional curves. (8 declarations; Griffiths & Harris 1994; Dolgachev 2012; Demazure 1980)
- *theorem, exact match* — Pairwise disjointness of exceptional divisors and equivariance of blowdown under point permutations and PGL_3(C). (5 declarations; Griffiths & Harris 1994; Dolgachev 2012)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*


### Standard Conic Bundle Morphism and Local Blow-Up Charts on Complex Del Pezzo Surfaces

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.StandardConicBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/StandardConicBundle.lean) · 25 public theorems · 7 definitions · 906 lines

For $3 \le r$ and a configuration $p : \mathrm{Fin}\,r \hookrightarrow \mathbb{P}^2(\mathbb{C})$ in del Pezzo general position, this module constructs the normalized radial projection frame `AlgebraicGeometry.stdConicFrame`, the $r - 2$ pairwise distinct finite critical values `AlgebraicGeometry.stdConicPunctures`, the holomorphic surjective standard conic bundle morphism `AlgebraicGeometry.stdConicBundleMap` ($\phi_{H - E_0} : \mathrm{Bl}_p(\mathbb{P}^2(\mathbb{C})) \to \mathbb{P}^1(\mathbb{C})$ sending $p_1 \mapsto 0$ and $p_{r-1} \mapsto \infty$), and its explicit normal-crossing local coordinate formulas in centered blow-up charts at $p_0$, $p_{k+1}$ ($0 \le k < r - 2$), and $p_{r-1}$.

**Main declarations**

- `AlgebraicGeometry.stdConicFrame`, `AlgebraicGeometry.stdConicFrame_e0`, `AlgebraicGeometry.stdConicFrame_e1`, `AlgebraicGeometry.stdConicFrame_e2`, `AlgebraicGeometry.isCenteredFrameAt_stdConicFrame`: projective linear frame aligning `![1, 0, 0]`, `![0, 1, 0]`, `![0, 0, 1]` with `pts 0`, `pts 1`, and `pts (r - 1)`.
- `AlgebraicGeometry.stdConicNodeScale`, `AlgebraicGeometry.stdConicNodeScale_ne_zero`, `AlgebraicGeometry.stdConicPunctures`, `AlgebraicGeometry.stdConicPunctures_zero`, `AlgebraicGeometry.injective_stdConicPunctures`: the $r - 2$ distinct finite critical values $\sigma_k \in \mathbb{C}$ ($0 \le k < r - 2$).
- `AlgebraicGeometry.stdConicBundleMap`, `AlgebraicGeometry.contMDiff_stdConicBundleMap`, `AlgebraicGeometry.surjective_stdConicBundleMap`, `AlgebraicGeometry.stdConicBundleMap_of_blowdown_mk_ne_zero`, `AlgebraicGeometry.stdConicBundleMap_of_blowdown_ne_zero_of_ne_zero`, `AlgebraicGeometry.stdConicBundleMap_of_blowdown_ne_zero_of_eq_zero`: the holomorphic surjective standard conic bundle morphism $\phi_{H - E_0}$.
- `AlgebraicGeometry.stdConicNodeFrame`, `AlgebraicGeometry.isCenteredFrameAt_stdConicNodeFrame`, `AlgebraicGeometry.stdConicInftyFrame`, `AlgebraicGeometry.isCenteredFrameAt_stdConicInftyFrame`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_zero_false`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_zero_true`, `AlgebraicGeometry.stdConicBundleMap_exceptionalCurveMap_zero`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_node_false`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_node_true`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_infty_false_of_ne_zero`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_infty_false_of_eq_zero`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_infty_true_of_ne_zero`, `AlgebraicGeometry.stdConicBundleMap_framedBlowupChartMap_infty_true_of_eq_zero`: local blow-up chart formulas at $p_0$, $p_{k+1}$, and $p_{r-1}$.

**Literature-linked results**

- *theorem, exact match* — Standard pencil projection |H - E_0| -> CP^1, critical punctures, and local blowup frames around reducible fiber nodes. (6 declarations; Dolgachev 2012; Demazure 1980; Sarkisov 1983)
- *theorem, exact match* — Explicit local coordinate expressions of the standard conic bundle morphism near finite and infinite reducible fibers. (5 declarations; Dolgachev 2012; Demazure 1980)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Sarkisov 1983](https://doi.org/10.1070/im1983v020n02abeh001354), *On conic bundle structures*


### Framed Cremona Biholomorphisms and Weyl-Group Transport on Plane Blow-Ups

`PaperLib.AlgebraicGeometry.Surface.ComplexDelPezzo.WeylTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ComplexDelPezzo/WeylTransport.lean) · 20 public theorems · 9 definitions · 454 lines

This module lifts general-position framed quadratic Cremona transformations `cremonaConfig A pts` ($r \ge 3$) to global biholomorphisms `cremonaBlowupEquiv`, defines the constructive word presentation `DelPezzoWeylWord r` mapping surjectively onto `delPezzoWeylGroup r`, and builds the corresponding global blow-up biholomorphisms `weylWordBlowupEquiv`.

**Main declarations**

- `AlgebraicGeometry.cremonaPtsEmb`, `AlgebraicGeometry.cremonaBlowupEquiv`, `AlgebraicGeometry.blowdown_cremonaBlowupEquiv_of_isInCoordTorus`, `AlgebraicGeometry.image_exceptionalCurve_cremonaBlowupEquiv_ge`, `AlgebraicGeometry.mem_image_exceptionalCurve_cremonaBlowupEquiv_of_not_mem_range`, `AlgebraicGeometry.finite_exceptionalCurve_blowdown_mem_range_cremonaConfig`: framed quadratic Cremona biholomorphisms on `ComplexPlaneBlowup` and their exceptional-curve images.
- `AlgebraicGeometry.DelPezzoWeylWord`, `AlgebraicGeometry.DelPezzoWeylWord.eval`, `AlgebraicGeometry.DelPezzoWeylWord.exists_eval_eq_of_mem`: word presentation of `delPezzoWeylGroup r` by permutations and standard Cremona involutions.
- `AlgebraicGeometry.weylWordPts`, `AlgebraicGeometry.isInDelPezzoGeneralPosition_weylWordPts`, `AlgebraicGeometry.weylWordBlowupEquiv`: Weyl-word transport of general-position configurations and global blow-up biholomorphisms.

**Literature-linked results**

- *theorem, exact match* — Framed Cremona biholomorphisms, words in the del Pezzo Weyl generators, and induced biholomorphisms between marked plane blowups. (6 declarations; Dolgachev 2012; Demazure 1980; Dolgachev & Iskovskikh 2009)
- *theorem, exact match* — Preservation of general position along arbitrary Weyl words and functorial evaluation of Weyl-word blowup equivalences. (5 declarations; Dolgachev 2012; Demazure 1980; Dolgachev & Iskovskikh 2009)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Demazure 1980](https://doi.org/10.1007/bfb0085876), *Surfaces de Del Pezzo — II — Eclater n points dans P2*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*


### Del Pezzo Hyperbolic Lattices, Characteristic Parity, Degree Bounds, and Cremona Reflections

`PaperLib.AlgebraicGeometry.Surface.DelPezzo.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/DelPezzo/Basic.lean) · 66 public theorems · 15 definitions · 613 lines

Blowing up $r$ points in general position in $\mathbb{P}^2$ equips $M_r := \mathbb{Z} \times (\mathrm{Fin}\,r \to \mathbb{Z})$ with the odd unimodular Lorentzian bilinear form $B_r((d_1, a_1), (d_2, a_2)) = d_1 d_2 - \sum_i a_1(i) a_2(i)$ and canonical class $K_r = (-3, \mathbf{1})$ of degree $9 - r$. This foundational submodule defines the lattice generators, canonical and anticanonical classes, Castelnuovo $(-1)$-classes, primitive ADE $(-2)$-roots, three-point Cremona reflections, and exceptional incidence graph, and establishes unimodularity, characteristic parity, the Lagrange–Cauchy–Schwarz identity, negative definiteness of $K_r^\perp$ and sharp degree bounds for $0 \le r \le 8$, and Cremona reflection isometries.

**Main declarations**

- `AlgebraicGeometry.delPezzoHyperplane`, `AlgebraicGeometry.delPezzoExceptional`, `AlgebraicGeometry.delPezzoForm`, `AlgebraicGeometry.delPezzoCanonical`, `AlgebraicGeometry.delPezzoAnticanonical`, `AlgebraicGeometry.IsDelPezzoMinusOne`, `AlgebraicGeometry.delPezzoMinusOneSet`, `AlgebraicGeometry.IsDelPezzoRoot`, `AlgebraicGeometry.delPezzoRootSet`, `AlgebraicGeometry.cremonaRoot`, `AlgebraicGeometry.cremonaReflection`, `AlgebraicGeometry.cremonaReflectionEquiv`, `AlgebraicGeometry.cremonaReflectionIsometryEquiv`, `AlgebraicGeometry.delPezzoIncidenceGraph`, `AlgebraicGeometry.delPezzoSignFlip`.
- `AlgebraicGeometry.bijective_delPezzoForm`, `AlgebraicGeometry.nondegenerate_delPezzoForm`, `AlgebraicGeometry.delPezzoForm_canonical_modEq_self`, `AlgebraicGeometry.isCharacteristic_delPezzoCanonical`, `AlgebraicGeometry.lagrange_sum_sq_sub_sq_sum`, `AlgebraicGeometry.delPezzoForm_self_le_neg_two_of_mem_orthogonal`, `AlgebraicGeometry.degree_bounds_of_isDelPezzoMinusOne`, `AlgebraicGeometry.abs_degree_le_three_of_isDelPezzoRoot`, `AlgebraicGeometry.isDelPezzoRoot_cremonaRoot`, `AlgebraicGeometry.delPezzoForm_cremonaReflection`, `AlgebraicGeometry.cremonaReflection_canonical`.

**Literature-linked results**

- *theorem, exact match* — Hyperbolic lattice I_{1,r} = Z H + Z^r, canonical class K_r = -3H + sum E_i, (-1)-classes, root system, and Cremona reflection. (10 declarations; Manin 1986; Dolgachev 2012; Demazure 1980)
- *theorem, exact match* — Isometry, involutivity, and preservation of K_r, (-1)-classes, and roots by the Cremona reflection. (6 declarations; Manin 1986; Dolgachev 2012; Demazure 1980)

**Sources**: [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Demazure 1980](https://doi.org/10.1007/bfb0085875), *Surfaces de Del Pezzo — I*


### Classification of Del Pezzo $(-1)$-Curves, ADE Roots, the $27$ Lines, and the Eichler Family

`PaperLib.AlgebraicGeometry.Surface.DelPezzo.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/DelPezzo/Classification.lean) · 28 public theorems · 9 definitions · 849 lines

For $0 \le r \le 8$, this submodule constructs explicit finite sets `delPezzoMinusOneFinset r` and `delPezzoRootFinset r` exhausting all Castelnuovo $(-1)$-classes $\mathcal{E}(r)$ and primitive ADE $(-2)$-roots $\Phi(r)$ in the del Pezzo Lorentzian lattice $\mathbb{I}_{1, r}$, deriving closed-form cardinality formulas and the exact counts $0, 1, 3, 6, 10, 16, 27, 56, 240$ for $\mathcal{E}(r)$ and $0, 0, 2, 8, 20, 40, 72, 126, 240$ for $\Phi(r)$. At $r = 6$ we prove the $6 + 15 + 6 = 27$ decomposition, the anticanonical sum $\sum_{v \in \mathcal{E}(6)} v = -9 K_6$, binary intersections $B_6(u, v) \in \{0, 1\}$, and $10$-regularity of the Schläfli incidence graph; at $r = 9$ we construct the infinite Eichler transvection family of $(-1)$-classes.

**Main declarations**

- `AlgebraicGeometry.delPezzoSupportSlice`, `AlgebraicGeometry.delPezzoPointedSlice`, `AlgebraicGeometry.delPezzoMinusOneSliceZero`, `AlgebraicGeometry.delPezzoMinusOneSliceOne`, `AlgebraicGeometry.delPezzoMinusOneSliceTwo`, `AlgebraicGeometry.delPezzoMinusOneFinset`, `AlgebraicGeometry.delPezzoRootFinset`, `AlgebraicGeometry.eichlerMinusOneNine`.
- `AlgebraicGeometry.coe_delPezzoMinusOneFinset`, `AlgebraicGeometry.finite_delPezzoMinusOneSet`, `AlgebraicGeometry.card_delPezzoMinusOneFinset`, `AlgebraicGeometry.ncard_delPezzoMinusOneSet_eq`, `AlgebraicGeometry.ncard_delPezzoMinusOneSet_table`, `AlgebraicGeometry.coe_delPezzoRootFinset`, `AlgebraicGeometry.finite_delPezzoRootSet`, `AlgebraicGeometry.card_delPezzoRootFinset`, `AlgebraicGeometry.ncard_delPezzoRootSet_eq`, `AlgebraicGeometry.ncard_delPezzoRootSet_table`.
- `AlgebraicGeometry.delPezzoMinusOneFinset_six_decomp`, `AlgebraicGeometry.delPezzoForm_eq_zero_or_one_of_mem_delPezzoMinusOneSet_six`, `AlgebraicGeometry.sum_delPezzoMinusOneFinset_six`, `AlgebraicGeometry.card_delPezzoMinusOneSet_six`, `AlgebraicGeometry.isRegularOfDegree_delPezzoIncidenceGraph_six`, `AlgebraicGeometry.isDelPezzoMinusOne_eichlerMinusOneNine`, `AlgebraicGeometry.injective_eichlerMinusOneNine`, `AlgebraicGeometry.infinite_delPezzoMinusOneSet_nine`, `AlgebraicGeometry.exists_isDelPezzoMinusOne_and_not_six`, `AlgebraicGeometry.exists_isDelPezzoRoot_and_not_six`, `AlgebraicGeometry.nontrivial_delPezzoMinusOneSet_six`, `AlgebraicGeometry.nontrivial_delPezzoRootSet_six`.

**Literature-linked results**

- *theorem, exact match* — Finite explicit enumerations of (-1)-classes and roots for r &lt;= 8 and infinite Eichler family at r = 9. (6 declarations; Manin 1986; Dolgachev 2012; Demazure 1980; Hartshorne 1977)
- *theorem, exact match* — Exact cardinality tables for (-1)-curves (including the 27 lines at r = 6) and ADE roots, and infinitude of (-1)-classes on rational elliptic surfaces (r = 9). (7 declarations; Manin 1986; Dolgachev 2012; Demazure 1980; Hartshorne 1977)

**Sources**: [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Demazure 1980](https://doi.org/10.1007/bfb0085875), *Surfaces de Del Pezzo — I*


### Del Pezzo Conic Bundle Classes, $15$-Type Enumeration, Reducible Fibers, and Pencil Uniqueness

`PaperLib.AlgebraicGeometry.Surface.DelPezzo.Conic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/DelPezzo/Conic.lean) · 27 public theorems · 6 definitions · 1,391 lines

A conic bundle class in the del Pezzo hyperbolic lattice $\mathbb{I}_{1, r} = \mathbb{Z} \times (\mathrm{Fin}\,r \to \mathbb{Z})$ is an isotropic vector $C \in \mathbb{I}_{1, r}$ with $B_r(C, C) = 0$ and anticanonical degree $B_r(C, -K_r) = 2$. For $0 \le r \le 8$, Cauchy--Schwarz bounds restrict $C = (d, a)$ to $1 \le d \le 11$ ($1 \le d \le 5$ for $r \le 7$), partitioning the conic bundle set $\mathcal{C}(r)$ into the $15$ classical Manin--Dolgachev multiplicity types with exact cardinalities $0, 1, 2, 3, 5, 10, 27, 126, 2160$.

**Main declarations**

- `AlgebraicGeometry.delPezzoConicSet`, `AlgebraicGeometry.delPezzoBiSupportSlice`, `AlgebraicGeometry.delPezzoConicFinset`, `AlgebraicGeometry.standardConicDecomp`.
- `AlgebraicGeometry.sum_and_sum_sq_of_isDelPezzoConicClass`, `AlgebraicGeometry.quadratic_le_zero_of_isDelPezzoConicClass`, `AlgebraicGeometry.degree_bounds_of_isDelPezzoConicClass`, `AlgebraicGeometry.degree_bounds_of_isDelPezzoConicClass_of_le_seven`, `AlgebraicGeometry.eq_hyperplane_sub_exceptional_of_isDelPezzoConicClass`.
- `AlgebraicGeometry.coe_delPezzoConicFinset`, `AlgebraicGeometry.mem_delPezzoConicFinset_iff`, `AlgebraicGeometry.finite_delPezzoConicSet`, `AlgebraicGeometry.card_delPezzoConicFinset`, `AlgebraicGeometry.ncard_delPezzoConicSet_eq`, `AlgebraicGeometry.ncard_delPezzoConicSet_table`, `AlgebraicGeometry.isEmpty_delPezzoConicSet_zero`, `AlgebraicGeometry.nontrivial_delPezzoConicSet`.
- `AlgebraicGeometry.isDelPezzoMinusOne_sub_iff_of_isDelPezzoConicClass`, `AlgebraicGeometry.delPezzoForm_left_sub_eq_one_of_isDelPezzoConicClass`, `AlgebraicGeometry.isDelPezzoMinusOne_of_mem_standardConicDecomp`, `AlgebraicGeometry.delPezzoForm_eq_zero_of_mem_standardConicDecomp`, `AlgebraicGeometry.mem_standardConicDecomp_iff_of_sum_eq`, `AlgebraicGeometry.ncard_standardConicDecomp_set_eq`, `AlgebraicGeometry.isDelPezzoConicClass_standard_exceptional_iff`.

**Literature-linked results**

- *theorem, exact match* — Conic bundle classes in I_{1,r}, finite enumeration finset, and standard decomposition into reducible (-1)-curve pairs. (4 declarations; Dolgachev 2012; Demazure 1980; Manin 1986)
- *theorem, exact match* — Degree bounds, exact cardinality table of conic bundle classes, and enumeration of reducible fibers. (5 declarations; Dolgachev 2012; Demazure 1980; Sarkisov 1983)

**Sources**: [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Demazure 1980](https://doi.org/10.1007/bfb0085875), *Surfaces de Del Pezzo — I*; [Sarkisov 1983](https://doi.org/10.1070/im1983v020n02abeh001354), *On conic bundle structures*


### Schläfli Double-Sixes, Weyl Reflections, and Cremona–Gale Duality

`PaperLib.AlgebraicGeometry.Surface.DelPezzo.DoubleSix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/DelPezzo/DoubleSix.lean) · 123 public theorems · 22 definitions · 1,439 lines

In the cubic-surface del Pezzo lattice $\mathbb{I}_{1, 6}$ ($r = 6$), a *skew six-tuple* (marking) is a family of six pairwise orthogonal Castelnuovo $(-1)$-classes, and a *Schläfli double-six* is a pair $(a, b)$ of skew six-tuples with $B_6(a_i, b_j) = 1 - \delta_{i, j}$. This module develops the general $(-2)$-root Weyl reflection $s_\alpha$, proves that every skew six-tuple $a$ determines a unique blowdown plane class $H_a$ satisfying $3 H_a = -K_6 + \sum_i a_i$, an $E_6$ double-six root $r_a = 2 H_a - \sum_i a_i \in \Phi(6)$, and a unique complementary six-tuple $b_i = a_i + r_a$, splits $\mathcal{E}(6)$ into $6 + 6 + 15$, establishes the exact bijection between the $36$ unordered double-sixes and the $36$ opposite-root pairs in $\Phi(6)$, and proves the projective Cremona pullback identity and Coble–Cremona Gale duality over any field $K$.

**Main declarations**

- `AlgebraicGeometry.delPezzoRootReflection`, `AlgebraicGeometry.delPezzoRootReflectionEquiv`, `AlgebraicGeometry.delPezzoRootReflectionIsometryEquiv`, `AlgebraicGeometry.IsDelPezzoSkewSixTuple`, `AlgebraicGeometry.IsSchlafliDoubleSix`, `AlgebraicGeometry.standardSixTupleA`, `AlgebraicGeometry.standardSixTupleB`, `AlgebraicGeometry.standardResidualLine`.
- `AlgebraicGeometry.doubleSixHyperplane`, `AlgebraicGeometry.three_smul_doubleSixHyperplane`, `AlgebraicGeometry.existsUnique_doubleSixHyperplane`, `AlgebraicGeometry.doubleSixMarkingEquiv`, `AlgebraicGeometry.doubleSixRoot`, `AlgebraicGeometry.isDelPezzoRoot_doubleSixRoot`, `AlgebraicGeometry.schlafliComplement`, `AlgebraicGeometry.isSchlafliDoubleSix_schlafliComplement`, `AlgebraicGeometry.existsUnique_schlafliComplement`, `AlgebraicGeometry.eq_schlafliComplement_of_isSchlafliDoubleSix`, `AlgebraicGeometry.schlafliComplement_involutive`, `AlgebraicGeometry.mem_delPezzoMinusOneSet_six_iff_doubleSix`.
- `AlgebraicGeometry.IsDelPezzoHalfDoubleSix`, `AlgebraicGeometry.halfDoubleSixRoot`, `AlgebraicGeometry.rootHalfDoubleSix`, `AlgebraicGeometry.delPezzoRootPairFinset`, `AlgebraicGeometry.delPezzoDoubleSixFinset`, `AlgebraicGeometry.card_delPezzoRootPairFinset`, `AlgebraicGeometry.card_delPezzoDoubleSixFinset`, `AlgebraicGeometry.delPezzoDoubleSixEquivRootPair`.
- `AlgebraicGeometry.cremonaSixPoints`, `AlgebraicGeometry.cremonaQuadMap`, `AlgebraicGeometry.cremonaSixPerm`, `AlgebraicGeometry.AreGaleDual`, `AlgebraicGeometry.cremonaSixPoints_dotProduct_cremonaQuadMap_eq_zero_iff`, `AlgebraicGeometry.areGaleDual_comm`, `AlgebraicGeometry.areGaleDual_mulVec_left`, `AlgebraicGeometry.areGaleDual_mulVec_right`, `AlgebraicGeometry.rank_cremonaSixPoints`, `AlgebraicGeometry.areGaleDual_cremonaSixPoints`.
- `AlgebraicGeometry.exists_isDelPezzoSkewSixTuple_and_not`, `AlgebraicGeometry.exists_isSchlafliDoubleSix_and_not`, `AlgebraicGeometry.exists_isDelPezzoHalfDoubleSix_and_not`, `AlgebraicGeometry.exists_areGaleDual_and_not_rat`.

**Literature-linked results**

- *theorem, exact match* — Root reflections, skew six-tuples, Schläfli double-sixes, residual 15 lines, and associated positive E_6 root. (9 declarations; Dolgachev 2012; Hartshorne 1977; Eisenbud & Popescu 2000; Coble 1929)
- *theorem, exact match* — Standard double-six verification, canonical reconstruction from a double-six, and Gale duality of Cremona-associated six-tuples. (5 declarations; Dolgachev 2012; Hartshorne 1977; Eisenbud & Popescu 2000)

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Coble 1929](https://doi.org/10.1090/coll/010), *Algebraic Geometry and Theta Functions*; [Eisenbud & Popescu 2000](https://doi.org/10.1006/jabr.1999.7940), *The Projective Geometry of the Gale Transform*


### The Del Pezzo Weyl Group, Signature Character, and Noether Degree Descent

`PaperLib.AlgebraicGeometry.Surface.DelPezzo.WeylGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/DelPezzo/WeylGroup.lean) · 73 public theorems · 13 definitions · 1,314 lines

Blowing up $r$ points in $\mathbb{P}^2$ yields the Picard lattice $\mathbb{I}_{1, r} := \mathbb{Z} \times (\mathrm{Fin}\,r \to \mathbb{Z})$ with Lorentzian form $B_r$ and canonical class $K_r = (-3, \mathbf{1})$. The del Pezzo Weyl group $W(\mathbb{I}_{1, r})$ is the subgroup of $\mathrm{GL}(\mathbb{I}_{1, r})$ generated by the adjacent coordinate swap reflections $s_{E_{r, i} - E_{r, i + 1}}$ ($0 \le i < r - 1$) and, for $r \ge 3$, the standard three-point Cremona reflection $s_{0, 1, 2}$.

**Main declarations**

- `AlgebraicGeometry.delPezzoPermEquiv`, `AlgebraicGeometry.delPezzoSwapReflection`, `AlgebraicGeometry.delPezzoCremonaEquiv`, `AlgebraicGeometry.delPezzoWeylGen`, `AlgebraicGeometry.delPezzoWeylGroup`.
- `AlgebraicGeometry.delPezzoForm_of_mem_delPezzoWeylGroup`, `AlgebraicGeometry.map_canonical_of_mem_delPezzoWeylGroup`, `AlgebraicGeometry.map_anticanonical_of_mem_delPezzoWeylGroup`, `AlgebraicGeometry.isDelPezzoMinusOne_of_mem_delPezzoWeylGroup_iff`, `AlgebraicGeometry.isDelPezzoConicClass_of_mem_delPezzoWeylGroup_iff`, `AlgebraicGeometry.isDelPezzoRoot_of_mem_delPezzoWeylGroup_iff`.
- `AlgebraicGeometry.delPezzoStandardBasis`, `AlgebraicGeometry.delPezzoUnitLeadBasis`, `AlgebraicGeometry.delPezzoWeylSign`, `AlgebraicGeometry.delPezzoWeylSign_swap`, `AlgebraicGeometry.delPezzoWeylSign_cremona`, `AlgebraicGeometry.delPezzoWeylSign_perm`.
- `AlgebraicGeometry.delPezzoPermEquiv_mem_delPezzoWeylGroup`, `AlgebraicGeometry.cremonaReflectionEquiv_mem_delPezzoWeylGroup`, `AlgebraicGeometry.delPezzoSwapReflection_hyperplane_sub_exceptional_zero`, `AlgebraicGeometry.delPezzoCremonaEquiv_hyperplane_sub_exceptional_zero`.
- `AlgebraicGeometry.delPezzoLiftEquiv`, `AlgebraicGeometry.delPezzoWeylLiftHom`, `AlgebraicGeometry.exists_mem_delPezzoWeylGroup_map_exceptional_of_isDelPezzoMinusOne`, `AlgebraicGeometry.exists_mem_delPezzoWeylGroup_map_conic_of_isDelPezzoConicClass`, `AlgebraicGeometry.exists_mem_delPezzoWeylGroup_map_exceptional_of_le`, `AlgebraicGeometry.exists_mem_delPezzoWeylGroup_map_exceptional_tuple`.
- `AlgebraicGeometry.subsingleton_delPezzoWeylGroup_zero`, `AlgebraicGeometry.nontrivial_delPezzoWeylGroup`, `AlgebraicGeometry.delPezzoWeylSign_ne_one`.

**Literature-linked results**

- *theorem, exact match* — Permutation and Cremona generators of the Weyl group W(R_r) on I_{1,r} and its determinant/signature character. (6 declarations; Manin 1986; Dolgachev 2012; Demazure 1980; Humphreys 1990)
- *theorem, exact match* — Isometry invariance of K_r and transitivity of W(R_r) on (-1)-classes, conic classes, and exceptional tuples via Noether descent. (6 declarations; Manin 1986; Dolgachev 2012; Iskovskikh 1996)

**Sources**: [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Demazure 1980](https://doi.org/10.1007/bfb0085875), *Surfaces de Del Pezzo — I*; [Iskovskikh 1996](https://doi.org/10.1070/rm1996v051n04abeh002962), *Factorization of birational maps of rational surfaces from the viewpoint of Mori theory*


### Minus-Two Chains on Numerically Gorenstein Elliptic Resolution Graphs

`PaperLib.AlgebraicGeometry.Surface.EllipticChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticChain.lean) · 33 public theorems · 4 definitions · 1,340 lines

Combinatorial `(-2)`-chain structure of cycles with self-intersection `-1` in Yau's elliptic sequence on connected minimal numerically Gorenstein elliptic resolution graphs (following Okuma), together with infinite families of `(-2)`-chain graphs, symmetric double-chain graphs, and a 4-vertex sharpness counterexample witnessing the necessity of `F̃ · F_j = 1` in the predecessor self-intersection characterization.

**Main declarations**

- `ResolutionGraph.inter_ellipticCycle_self_eq_neg_one_of_le`, `ResolutionGraph.existsUnique_inter_ellipticCycle_basisCycle_eq_neg_one`, `ResolutionGraph.ellipticMinusOneVertex`, `ResolutionGraph.ellipticMinusOneVertex_spec`.
- `ResolutionGraph.ellipticMinusOne_step`, `ResolutionGraph.ellipticCycle_sub_last_eq_sum_basisCycle`, `ResolutionGraph.ellipticMinusOne_chain_adj`.
- `ResolutionGraph.existsUnique_adj_ellipticSupport_of_pos`, `ResolutionGraph.inter_prev_eq_neg_one_iff_interMatrix_eq_neg_two_and_adj_minusOneVertex`, `ResolutionGraph.supportCycle_sub_smul_ellipticCycle_disjoint`.
- `ResolutionGraph.ellipticChainGraph`, `ResolutionGraph.doubleChainFin3Graph`, `ResolutionGraph.triangleAttachedFin4Graph`, `ResolutionGraph.triangleAttachedFin4Graph_lemma319_counterexample`, `ResolutionGraph.exists_ellipticChain_nonvacuity_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Unique (-1)-intersection vertex along an elliptic sequence step and concrete elliptic chain/counterexample graphs. (4 declarations; Yau 1980; Yau 1979; Laufer 1977; Némethi 2022)
- *theorem, exact match* — Uniqueness of the (-1)-intersection vertex, chain-difference identity, and sharp counterexample witness. (5 declarations; Yau 1980; Tomari 1985; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Yau 1980](https://doi.org/10.1090/s0002-9947-1980-0552260-6), *On Maximally Elliptic Singularities*; [Yau 1979](https://doi.org/10.2307/2373920), *On Strongly Elliptic Singularities*; [Laufer 1977](https://doi.org/10.2307/2374025), *On Minimally Elliptic Singularities*; [Tomari 1985](https://doi.org/10.2977/prims/1195179626), *A p_g-Formula and Elliptic Singularities*


### Yau's Elliptic Sequence and Numerically Gorenstein Elliptic Graphs

`PaperLib.AlgebraicGeometry.Surface.EllipticSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticSequence.lean) · 105 public theorems · 12 definitions · 1,426 lines

Algebraic theory of numerically Gorenstein minimal elliptic resolution graphs, Yau's elliptic sequence, and the Tomari–Némethi anti-nef characterization on canonical `ResolutionGraph` carriers.

**Main declarations**

- `ResolutionGraph.liftCycle`, `ResolutionGraph.inter_liftCycle`, `ResolutionGraph.liftCycle_fundamentalCycle_restrict`, `ResolutionGraph.inter_basisCycle_reducedCycle_eq_sum`.
- `ResolutionGraph.antiCanonicalCycle`, `ResolutionGraph.antiCanonicalCycle_isAntiNef`, `ResolutionGraph.antiCanonicalCycle_pos`, `ResolutionGraph.two_mul_cycleEuler_eq_inter_antiCanonicalCycle`, `ResolutionGraph.fundamentalCycle_eq_minimallyEllipticCycle_of_antiCanonicalCycle_eq`.
- `ResolutionGraph.ellipticZeroLocus`, `ResolutionGraph.ellipticNextSupport`, `ResolutionGraph.ellipticSeqLength`, `ResolutionGraph.ellipticSupport`, `ResolutionGraph.ellipticCycle`, `ResolutionGraph.ellipticPartialSum`, `ResolutionGraph.ellipticPrefixSum`, `ResolutionGraph.ellipticTailSum`.
- `ResolutionGraph.ellipticSupport_ssubset_of_lt`, `ResolutionGraph.ellipticCycle_last_eq_minimallyEllipticCycle`, `ResolutionGraph.inter_ellipticCycle_eq_zero_of_ne`, `ResolutionGraph.inter_ellipticCycle_self_mono`, `ResolutionGraph.ellipticPartialSum_isAntiNef`, `ResolutionGraph.ellipticPartialSum_last_eq_antiCanonicalCycle`, `ResolutionGraph.inter_ellipticTailSum_basisCycle_eq_neg_canonicalInter`, `ResolutionGraph.cycleEuler_ellipticPartialSum`, `ResolutionGraph.cycleEuler_ellipticTailSum`, `ResolutionGraph.cycleEuler_ellipticCycle`.
- `ResolutionGraph.isAntiNef_and_le_iff_exists_eq_ellipticPrefixSum`, `ResolutionGraph.exists_eq_ellipticPrefixSum_of_isAntiNef_of_le`, `ResolutionGraph.eq_zero_or_exists_eq_ellipticPartialSum_of_isAntiNef_of_le`.
- `ResolutionGraph.exists_ellipticSequence_nonvacuity_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Integral anticanonical cycle and Yau's elliptic sequence {Z_{B_j}} with partial, prefix, and tail sums. (10 declarations; Yau 1980; Yau 1979; Tomari 1985; Némethi 2022)
- *theorem, exact match* — Anti-nefness and Euler characteristic of elliptic partial sums and characterization of anti-nef cycles dominated by the anticanonical cycle. (6 declarations; Yau 1980; Yau 1979; Tomari 1985; Laufer 1977)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Yau 1980](https://doi.org/10.1090/s0002-9947-1980-0552260-6), *On Maximally Elliptic Singularities*; [Yau 1979](https://doi.org/10.2307/2373920), *On Strongly Elliptic Singularities*; [Tomari 1985](https://doi.org/10.2977/prims/1195179626), *A p_g-Formula and Elliptic Singularities*; [Laufer 1977](https://doi.org/10.2307/2374025), *On Minimally Elliptic Singularities*


### Kodaira Fibres, Ogg--Saito Valuations, and the Shioda--Tate Formula

`PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticSurface/KodairaFibre.lean) · 216 public theorems · 28 definitions · 1,335 lines

This module extends `TauCeti.ReductionSymbol` (`.I 0` for $\mathrm{I}_0$, `.I (n + 1)` for $\mathrm{I}_{n+1}$, `.IStar 0` for $\mathrm{I}_0^*$, and `.IStar (n + 1)` for $\mathrm{I}_{n+1}^*$) with Kodaira fibre predicates and numerical invariants, ADE local Shioda height weights, Ogg--Saito conductor and discriminant valuation formulas, Tate valuation triple and $(v_\Delta, v_j)$ classifiers, multiset Shioda--Tate Picard number formulas on `WeierstrassCurve`, and rational Gram-determinant rank bounds on finitely generated abelian groups and Mordell--Weil groups.

**Main definitions**

- `PaperLib.ReductionSymbol.IsSmooth`, `IsSingular`, `IsMultiplicative`, `IsAdditive`, `IsNonReduced`, `IsReduced`, `IsReducible`: Kodaira reduction-type and reducibility predicates.
- `PaperLib.ReductionSymbol.rootLatticeRank`, `eulerNumber`, `simpleComponentCount`, `rootDeterminant`, `shiodaLocalWeight`: ADE root-lattice, Euler, and Shioda height invariants.
- `PaperLib.ReductionSymbol.tameConductorExponent`, `conductorExponent`, `discriminantValuation`, `MatchesValuationTriple`, `ofValuationTriple`, `ofDiscJOrder`: Ogg--Saito and Tate classifiers.
- `PaperLib.ReductionSymbol.totalEulerNumber`, `totalRootLatticeRank`, `trivialLatticeRank`, `shiodaTatePicardNumber`, `IsRationalSurfaceConfig`, `IsK3SurfaceConfig`, `shiodaTateQuotientAddEquiv`, `PaperLib.WeierstrassCurve.ellipticSurfacePicardNumber`: Shioda--Tate multiset invariants and elliptic surface Picard number.

**Main results**

- `PaperLib.ReductionSymbol.eulerNumber_eq_rootLatticeRank_add_tameConductorExponent`, `discriminantValuation_eq_eulerNumber_add`, `matchesValuationTriple_ofValuationTriple`, `ofValuationTriple_eq_of_matchesValuationTriple`, `ofDiscJOrder_eq_of_matchesValuationTriple`: Ogg--Saito conductor-discriminant relations and uniqueness/completeness of Tate classifiers.
- `PaperLib.ReductionSymbol.finrank_int_eq_add_of_surjective`, `PaperLib.WeierstrassCurve.finrank_int_eq_ellipticSurfacePicardNumber`: Shioda--Tate rank additivity.
- `PaperLib.AddCommGroup.linearIndependent_int_of_gram_det_ne_zero`, `PaperLib.AddCommGroup.card_le_finrank_int_of_gram_det_ne_zero`, `PaperLib.AddCommGroup.card_le_finrank_int_of_gram_det_ne_zero_fg`, `PaperLib.WeierstrassCurve.card_le_finrank_point_of_gram_det_ne_zero`, `PaperLib.WeierstrassCurve.card_le_finrank_point_of_gram_det_ne_zero_fg`: rational Gram-determinant rank bounds.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.KodairaFibre` (Surface.EllipticSurface.KodairaFibre). (15 declarations; Kodaira 1963; Tate 1975; Shioda 1990)
- … 7 more in `data/results.jsonl.gz`

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Kodaira 1963](https://doi.org/10.2307/1970131), *On Compact Analytic Surfaces: II*; [Tate 1975](https://doi.org/10.1007/bfb0097582), *Algorithm for determining the type of a singular fiber in an elliptic pencil*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*


### Local Kodaira Fibre Classification and Oguiso's Euler Characteristic Formula

`PaperLib.AlgebraicGeometry.Surface.EllipticSurface.LocalKodaira` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticSurface/LocalKodaira.lean) · 50 public theorems · 8 definitions · 830 lines

Over a field `F`, evaluating the projective-line chart models `localChartModel W m z` of a polynomial Weierstrass pencil `W : WeierstrassCurve F[X]` across all places `z : OnePoint F` attaches to each place a capped valuation triple `pencilValuationTriple W m z` in `ℕ × ℕ × ℕ` and Tate's local Kodaira reduction symbol `kodairaSymbol W m z : TauCeti.ReductionSymbol`. Under local minimality in characteristic different from `2` and `3`, Tate's local symbol matches the Kodaira--Tate valuation criterion, so its topological Euler number equals the local discriminant order. Summing across the bad locus `badPlaces W m` when `W` is globally minimal of level `m` and `W.Δ` splits into linear factors establishes Oguiso's Euler characteristic formula `∑ z ∈ badPlaces W m, eulerNumber (kodairaSymbol W m z) = 12 * m`.

**Main definitions**

- `PaperLib.WeierstrassCurve.pencilValuationTriple`, `PaperLib.WeierstrassCurve.IsPencilMinimalAt`, `PaperLib.WeierstrassCurve.IsGloballyMinimalPencil`, `PaperLib.WeierstrassCurve.kodairaSymbol`: local valuation triples, local and global minimality predicates, and Tate's Kodaira fibre classifier on `OnePoint F`.
- `PaperLib.WeierstrassCurve.badPlaces`, `PaperLib.WeierstrassCurve.singularFibreMultiset`: bad locus and singular fibre multiset of a polynomial Weierstrass pencil.

**Main results**

- `PaperLib.WeierstrassCurve.matchesValuationTriple_kodairaSymbol`, `PaperLib.WeierstrassCurve.kodairaSymbol_coe_eq_I_zero_iff`, `PaperLib.WeierstrassCurve.kodairaSymbol_infty_eq_I_zero_iff`, `PaperLib.WeierstrassCurve.kodairaSymbol_eq_I_of_c₄_ne_zero`, `PaperLib.WeierstrassCurve.kodairaSymbol_eq_IStar_zero_of_valuations`: completeness of Tate valuation triples and sharp algebraic criteria for $\mathrm{I}_0$, $\mathrm{I}_n$, and $\mathrm{I}_0^*$.
- `PaperLib.WeierstrassCurve.rootMultiplicity_Δ_splitCubic_first_second`, `PaperLib.WeierstrassCurve.kodairaSymbol_splitCubic_first_second`, `PaperLib.WeierstrassCurve.kodairaSymbol_splitCubic_second_third`, `PaperLib.WeierstrassCurve.kodairaSymbol_splitCubic_third_first`, `PaperLib.WeierstrassCurve.kodairaSymbol_infty_splitCubic_first_second`, `PaperLib.WeierstrassCurve.kodairaSymbol_splitCubic_IStar_zero`: split-cubic $\mathrm{I}_{2d}$ and $\mathrm{I}_0^*$ criteria at finite places and at `∞`.
- `PaperLib.WeierstrassCurve.sum_eulerNumber_eq_twelve_mul`, `PaperLib.WeierstrassCurve.sum_eulerNumber_eq_twelve_mul_of_isAlgClosed`, `PaperLib.WeierstrassCurve.totalEulerNumber_singularFibreMultiset`, `PaperLib.WeierstrassCurve.isRationalSurfaceConfig_singularFibreMultiset_of_level_one`, `PaperLib.WeierstrassCurve.isK3SurfaceConfig_singularFibreMultiset_of_level_two`, `PaperLib.WeierstrassCurve.sum_eulerNumber_eq_twenty_four_iff`, `PaperLib.WeierstrassCurve.sum_eulerNumber_level_two_mul`: Oguiso's Euler characteristic formula and rational and K3 surface criteria.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.LocalKodaira` (Surface.EllipticSurface.LocalKodaira). (15 declarations; Tate 1975; Oguiso & Shioda 1991; Miranda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.LocalKodaira` (Surface.EllipticSurface.LocalKodaira). (15 declarations; Tate 1975; Oguiso & Shioda 1991; Miranda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.LocalKodaira` (Surface.EllipticSurface.LocalKodaira). (15 declarations; Tate 1975; Oguiso & Shioda 1991; Miranda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.LocalKodaira` (Surface.EllipticSurface.LocalKodaira). (5 declarations; Tate 1975; Oguiso & Shioda 1991; Miranda 1990)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Tate 1975](https://doi.org/10.1007/bfb0097582), *Algorithm for determining the type of a singular fiber in an elliptic pencil*; [Oguiso & Shioda 1991](https://openalex.org/W1541037870), *The Mordell-Weil Lattice of a Rational Elliptic Surface*; [Miranda 1990](https://doi.org/10.1007/bf02571235), *Persson's list of singular fibers for a rational elliptic surface*


### Square-and-Cube Section Denominators and Explicit Section Intersections

`PaperLib.AlgebraicGeometry.Surface.EllipticSurface.SectionDenominator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticSurface/SectionDenominator.lean) · 40 public theorems · 5 definitions · 898 lines

Flags: 1 formalization caveat

Given a polynomial Weierstrass model `W : WeierstrassCurve F[X]` over a field `F`, rational sections of the associated elliptic surface correspond to affine points on the generic fibre `W.baseChange (RatFunc F)` over the rational function field `RatFunc F`. Writing a rational point `(x, y)` in normalized reduced form `x = x.num / x.denom` and `y = y.num / y.denom` with monic denominators in `F[X]`, the Weierstrass equation forces a common monic polynomial `M : F[X]` such that `x.denom = M ^ 2` and `y.denom = M ^ 3`, yielding a denominator-cleared polynomial identity in `F[X]`, evenness of finite pole multiplicities `x.denom.rootMultiplicity v`, and—under the level-`m` degree bounds `W.aᵢ.natDegree ≤ i * m`—evenness of the pole order at infinity `max x.num.natDegree (x.denom.natDegree + 2 * m) - 2 * m`.

**Main definitions**

- `PaperLib.WeierstrassCurve.Affine.Point.pointCongr`, `PaperLib.WeierstrassCurve.Affine.Point.mapRingEquiv`: additive equivalences of affine point groups induced by curve equalities and field isomorphisms.
- `PaperLib.WeierstrassCurve.naiveZeroIntersection`, `PaperLib.WeierstrassCurve.sectionZeroIntersection`, `PaperLib.WeierstrassCurve.sectionIntersection`: naive and geometric section intersection numbers on `(W.baseChange (RatFunc F)).toAffine.Point`.

**Main results**

- `PaperLib.WeierstrassCurve.exists_monic_denom_sq_and_cube`, `PaperLib.WeierstrassCurve.denom_sq_eq_denom_cube_of_equation`, `PaperLib.WeierstrassCurve.cleared_equation_of_monic_denom`: monic square-and-cube reduced denominators and exact cleared Weierstrass equation in `F[X]`.
- `PaperLib.WeierstrassCurve.even_natDegree_denom_x`, `PaperLib.WeierstrassCurve.even_rootMultiplicity_denom_x`, `PaperLib.WeierstrassCurve.eval_denom_y_eq_zero_iff`, `PaperLib.WeierstrassCurve.even_pole_order_at_infty_of_natDegree_le`: finite and infinite pole-order parity of rational sections.
- `PaperLib.WeierstrassCurve.naiveZeroIntersection_some_algebraMap_of_le`, `PaperLib.WeierstrassCurve.naiveZeroIntersection_eq_sum_roots_add_infty_of_natDegree_le`, `PaperLib.WeierstrassCurve.sectionIntersection_comm`, `PaperLib.WeierstrassCurve.naiveZeroIntersection_sub_of_polynomial`, `PaperLib.WeierstrassCurve.exists_naiveZeroIntersection_eq_zero_and_pos`: closed-form intersection identities, symmetry, polynomial subtraction formula, and non-vacuity witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.SectionDenominator` (Surface.EllipticSurface.SectionDenominator). (15 declarations; Shioda 1990; Cox & Zucker 1979; Oguiso & Shioda 1991)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.SectionDenominator` (Surface.EllipticSurface.SectionDenominator). (15 declarations; Shioda 1990; Cox & Zucker 1979; Oguiso & Shioda 1991)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.EllipticSurface.SectionDenominator` (Surface.EllipticSurface.SectionDenominator). (10 declarations; Shioda 1990; Cox & Zucker 1979; Oguiso & Shioda 1991)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*; [Cox & Zucker 1979](https://doi.org/10.1007/bf01403189), *Intersection numbers of sections of elliptic surfaces*; [Oguiso & Shioda 1991](https://openalex.org/W1541037870), *The Mordell-Weil Lattice of a Rational Elliptic Surface*


### Polynomial Weierstrass Pencils, Surface Fibrations, and Projective-Line Chart Models

`PaperLib.AlgebraicGeometry.Surface.EllipticSurface.WeierstrassPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/EllipticSurface/WeierstrassPencil.lean) · 111 public theorems · 18 definitions · 1,198 lines

Over a commutative ring `R`, a one-parameter polynomial Weierstrass pencil is a Weierstrass curve `W : WeierstrassCurve R[X]` over `R[X]`, cutting out an affine cubic family over `Spec R[X]` and a proper projective Weierstrass surface `W.projModelOver : W.projModel ⟶ Spec R[X]` via `TauCeti`'s projective model. Over a field `F`, base changing along `algebraMap F[X] (RatFunc F)` yields the generic fibre `W.baseChange (RatFunc F)` under standard Lean axioms.

**Main definitions**

- `PaperLib.WeierstrassCurve.splitCubic`: split-cubic Weierstrass curve `y² = (x - e₁)(x - e₂)(x - e₃)`.
- `PaperLib.WeierstrassCurve.affineScheme`, `PaperLib.WeierstrassCurve.affineOver`, `PaperLib.WeierstrassCurve.affineBaseChange`, `PaperLib.WeierstrassCurve.evalPencil`, `PaperLib.WeierstrassCurve.pencilStructureMorphism`: affine Weierstrass schemes, base-change morphisms, closed-fibre specialization, and pencil structural morphisms.
- `PaperLib.WeierstrassCurve.HasPencilDegreeBound`, `PaperLib.WeierstrassCurve.homBaseChange`, `PaperLib.WeierstrassCurve.inftyModel`, `PaperLib.WeierstrassCurve.shiftPencil`, `PaperLib.WeierstrassCurve.localChartModel`: level-`m` degree bounds, degree-homogenized base change, infinity models, and unified projective-line chart models on `OnePoint R`.
- `PaperLib.WeierstrassCurve.ordZeroOr`, `PaperLib.WeierstrassCurve.ratFuncOrdZero`: capped vanishing order at `X = 0` on `F[X]` and numerator vanishing order on `RatFunc F`.

**Main results**

- `PaperLib.WeierstrassCurve.splitCubic_c₄`, `PaperLib.WeierstrassCurve.splitCubic_c₆`, `PaperLib.WeierstrassCurve.splitCubic_Δ`, `PaperLib.WeierstrassCurve.isElliptic_splitCubic_iff`, `PaperLib.WeierstrassCurve.splitCubic_zero_eq_freyCurve`: split-cubic Tate invariants, ellipticity criterion, and specialization to `TauCeti.freyCurve`.
- `PaperLib.WeierstrassCurve.isPullback_affineBaseChange`, `PaperLib.WeierstrassCurve.isPullback_affineEvalPencil`, `PaperLib.WeierstrassCurve.isPullback_affineGenericFibre`, `PaperLib.WeierstrassCurve.isPullback_projModelEvalPencil`, `PaperLib.WeierstrassCurve.isPullback_projModelGenericFibre`, `PaperLib.WeierstrassCurve.isPullback_projModelZero_evalPencil`, `PaperLib.WeierstrassCurve.isPullback_projModelZero_genericFibre`, `PaperLib.WeierstrassCurve.baseChange_ratFunc_injective`, `PaperLib.WeierstrassCurve.isElliptic_baseChange_ratFunc_iff`: flatness, finite type, integrality, Cartesian closed/generic fibre pullbacks, and generic-fibre ellipticity.
- `PaperLib.WeierstrassCurve.HasPencilDegreeBound.natDegree_c₄_le`, `PaperLib.WeierstrassCurve.HasPencilDegreeBound.natDegree_c₆_le`, `PaperLib.WeierstrassCurve.HasPencilDegreeBound.natDegree_Δ_le`, `PaperLib.WeierstrassCurve.homBaseChange_c₄`, `PaperLib.WeierstrassCurve.homBaseChange_c₆`, `PaperLib.WeierstrassCurve.homBaseChange_Δ`, `PaperLib.WeierstrassCurve.inftyModel_c₄`, `PaperLib.WeierstrassCurve.inftyModel_c₆`, `PaperLib.WeierstrassCurve.inftyModel_Δ`, `PaperLib.WeierstrassCurve.inftyModel_splitCubic`, `PaperLib.WeierstrassCurve.inftyModel_c₄_aeval_inv`, `PaperLib.WeierstrassCurve.inftyModel_c₆_aeval_inv`, `PaperLib.WeierstrassCurve.inftyModel_Δ_aeval_inv`, `PaperLib.WeierstrassCurve.exists_hasPencilDegreeBound`, `PaperLib.WeierstrassCurve.exists_not_hasPencilDegreeBound`: weighted degree bounds, homogeneous transformation laws, rational-function inversion formulas, and non-vacuity and non-tautology witnesses.
- `PaperLib.WeierstrassCurve.denom_eval_zero_ne_zero_of_eq_div`, `PaperLib.WeierstrassCurve.ratFuncOrdZero_div_of_eval_ne_zero`: denominator nonvanishing and exact vanishing-order calculation for rational fractions regular at `X = 0`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (15 declarations; Tate 1975; Persson 1990; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Surface.Surface.EllipticSurface.WeierstrassPencil` (Surface.Surface.EllipticSurface.WeierstrassPencil). (3 declarations; Tate 1975; Persson 1990; Shioda 1990)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Tate 1975](https://doi.org/10.1007/bfb0097582), *Algorithm for determining the type of a singular fiber in an elliptic pencil*; [Persson 1990](https://doi.org/10.1007/bf02571223), *Configurations of Kodaira fibers on rational elliptic surfaces*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*


### Univariate Separable Products and Bivariate Curve Polynomials

`PaperLib.AlgebraicGeometry.Surface.HirzebruchCurvePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/HirzebruchCurvePoly.lean) · 16 public theorems · 3 definitions · 610 lines

This module provides elementary algebraic tools over a field $K$ for constructing explicit smooth irreducible bivariate curve polynomials of the form $A(X_0) X_1^n + B(X_0) \in K[X_0, X_1]$ from disjoint finite sets of positive-integer roots:

1. `PaperLib.AlgebraicGeometry.hirzebruchProdLinear`: monic product $\prod_{i \in s} (T - (i + 1)) \in K[T]$, together with its degree, root characterization, separability and coprimality in characteristic zero, and the same properties for its reciprocal polynomial.
2. `PaperLib.AlgebraicGeometry.hirzebruchBivCurvePoly`: the bivariate polynomial $A(X_0) X_1^n + B(X_0)$, together with its Jacobian-ideal triviality over an algebraically closed field of characteristic zero (via Hilbert's Nullstellensatz) and its irreducibility (via Eisenstein's criterion).

**Main definitions**

- `PaperLib.AlgebraicGeometry.hirzebruchProdLinear`: monic linear product over `s : Finset ℕ`.
- `PaperLib.AlgebraicGeometry.hirzebruchBivCurvePoly`: bivariate polynomial `A(X_0) * X_1 ^ n + B(X_0)`.

**Main results**

- `PaperLib.AlgebraicGeometry.hirzebruchProdLinear_separable`, `PaperLib.AlgebraicGeometry.hirzebruchProdLinear_isCoprime`, `PaperLib.AlgebraicGeometry.hirzebruchProdLinear_reverse_separable`, `PaperLib.AlgebraicGeometry.hirzebruchProdLinear_reverse_isCoprime`.
- `PaperLib.AlgebraicGeometry.span_insert_range_pderiv_hirzebruchBivCurvePoly_eq_top`, `PaperLib.AlgebraicGeometry.irreducible_hirzebruchBivCurvePoly`, `PaperLib.AlgebraicGeometry.irreducible_hirzebruchBivCurvePoly_swap`.

**Literature-linked results**

- *theorem, exact match* — Jacobian smoothness and Eisenstein irreducibility criteria for bivariate curve polynomials A(X_0) X_1^n + B(X_0). (3 declarations; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Real Del Pezzo Lattices, Galois Involutions, Quadric Blowups, and Conic Bundles

`PaperLib.AlgebraicGeometry.Surface.RealDelPezzo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/RealDelPezzo.lean) · 99 public theorems · 20 definitions · 1,450 lines

A real structure on a smooth del Pezzo surface $S$ of degree $d = 9 - r$ ($0 \le r \le 8$) acts on the Picard lattice $\mathbb{I}_{1, r} = \mathbb{Z} \times (\mathrm{Fin}\,r \to \mathbb{Z})$ by an involutive isometry $\sigma$ of $B_r$ fixing the canonical class $K_r = (-3, \mathbf{1})$. The invariant sublattice $\mathrm{Pic}(S)^\sigma = \ker(\sigma - \mathrm{id})$ governs the real Picard rank, real $(-1)$-curves, real conic bundles, and minimal models over $\mathbb{R}$.

**Main declarations**

- `AlgebraicGeometry.IsDelPezzoRealInvolution`, `AlgebraicGeometry.delPezzoRealPicard`, `AlgebraicGeometry.delPezzoBlowupPerm`, `AlgebraicGeometry.delPezzoBlowupInvolution`, `AlgebraicGeometry.delPezzoBlowupRealEquiv`, `AlgebraicGeometry.delPezzoBlowupRealBasis`, `AlgebraicGeometry.finrank_delPezzoRealPicard_blowup`.
- `AlgebraicGeometry.delPezzoRealMinusOneSet`, `AlgebraicGeometry.delPezzoRealMinusOneFinset`, `AlgebraicGeometry.card_delPezzoRealMinusOneFinset_blowup`, `AlgebraicGeometry.ncard_delPezzoRealMinusOneSet_blowup`, `AlgebraicGeometry.ncard_delPezzoRealMinusOneSet_blowup_table`.
- `AlgebraicGeometry.quadricForm`, `AlgebraicGeometry.quadricCanonical`, `AlgebraicGeometry.quadricAnticanonical`, `AlgebraicGeometry.quadricSplitInvolution`, `AlgebraicGeometry.quadricSphereInvolution`, `AlgebraicGeometry.delPezzoTwoEquivQuadricBlowup`, `AlgebraicGeometry.deJonquieresInvolution`, `AlgebraicGeometry.deJonquieresBlowupInvolution`, `AlgebraicGeometry.finrank_delPezzoRealPicard_deJonquieres`, `AlgebraicGeometry.card_delPezzoRealMinusOneFinset_deJonquieres`, `AlgebraicGeometry.finrank_delPezzoRealPicard_deJonquieresBlowup`, `AlgebraicGeometry.card_delPezzoRealMinusOneFinset_deJonquieresBlowup`.
- `AlgebraicGeometry.IsDelPezzoConicClass`, `AlgebraicGeometry.IsDelPezzoAmple`, `AlgebraicGeometry.isDelPezzoConicClass_add_of_pairing_one`, `AlgebraicGeometry.delPezzoForm_sub_minusOne_self`, `AlgebraicGeometry.delPezzoForm_sub_disjoint_pair_self`, `AlgebraicGeometry.delPezzoForm_sub_conic_self`.

**Literature-linked results**

- *theorem, exact match* — Real involutive isometries of I_{1,r} fixing K_r, invariant real Picard sublattice, (a,b)-point-blowup, quadric, and de Jonquières involutions. (10 declarations; Silhol 1989; Manin 1986; Iskovskikh 1980; Dolgachev 2012)
- *theorem, exact match* — Preservation of (-1)-classes under real involutions and exact real (-1)-curve count tables for blowup and de Jonquières real forms. (5 declarations; Silhol 1989; Manin 1986; Iskovskikh 1980)

**Sources**: [Silhol 1989](https://doi.org/10.1007/bfb0088815), *Real Algebraic Surfaces*; [Manin 1986](https://doi.org/10.1016/s0924-6509(08)x7029-1), *Cubic Forms: Algebra, Geometry, Arithmetic*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Iskovskikh 1980](https://doi.org/10.1070/im1980v014n01abeh001064), *Minimal models of rational surfaces over arbitrary fields*


### Weighted Dual Resolution Graphs, Fundamental Cycles, and Elliptic Cycles

`PaperLib.AlgebraicGeometry.Surface.ResolutionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ResolutionGraph.lean) · 128 public theorems · 24 definitions · 1,399 lines

Algebraic theory of weighted dual resolution graphs of normal surface singularities, Artin's fundamental cycles, Laufer's computation sequences, Wagreich's ellipticity equivalence, and Laufer's minimally elliptic cycle on canonical `Matrix`, `SimpleGraph`, and `ι → ℤ` carriers.

**Main declarations**

- `ExceptionalCycle`, `basisCycle`, `supportCycle`, `reducedCycle`, `pos_iff_nonneg_and_supportCycle_nonempty`.
- `ResolutionGraph`, `ResolutionGraph.isStieltjes_neg_interMatrix`, `ResolutionGraph.dualGraph`, `ResolutionGraph.IsConnectedSubset`, `ResolutionGraph.IsConnected`, `ResolutionGraph.restrict`, `ResolutionGraph.IsMinimal`, `ResolutionGraph.inter`, `ResolutionGraph.canonicalInter`, `ResolutionGraph.two_dvd_inter_add_canonicalInter`, `ResolutionGraph.cycleEuler`, `ResolutionGraph.two_mul_cycleEuler`, `ResolutionGraph.cycleEuler_add`, `ResolutionGraph.cycleEuler_inf_add_sup`, `ResolutionGraph.cycleEuler_inf_add_sup_le`, `ResolutionGraph.HasIntegralCanonicalCycle`.
- `ResolutionGraph.IsAntiNefOn`, `ResolutionGraph.IsAntiNef`, `ResolutionGraph.IsAntiNefOn.inf`, `ResolutionGraph.fundamentalCycleOn`, `ResolutionGraph.fundamentalCycle`, `ResolutionGraph.fundamentalCycleOn_le`, `ResolutionGraph.fundamentalCycleOn_mono`, `ResolutionGraph.cycleEuler_fundamentalCycleOn_le`.
- `ResolutionGraph.IsElliptic`, `ResolutionGraph.IsRational`, `ResolutionGraph.isElliptic_iff_wagreich`, `ResolutionGraph.isRational_iff_cycleEuler_fundamentalCycle_eq_one`, `ResolutionGraph.minimallyEllipticCycle`, `ResolutionGraph.existsUnique_minimallyEllipticCycle`, `ResolutionGraph.minimallyEllipticCycle_le_of_cycleEuler_eq_zero`, `ResolutionGraph.isConnectedSubset_supportCycle_of_cycleEuler_eq_zero`, `ResolutionGraph.inter_minimallyEllipticCycle_reducedCycle_le_one`, `ResolutionGraph.cycleEuler_fundamentalCycleOn_eq_one_of_disjoint`.
- `a2ResolutionGraph`, `ellipticFin3ResolutionGraph`, `disconnectedFin2ResolutionGraph`, `exists_resolutionGraph_nonvacuity_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Negative-definite weighted dual resolution graphs, Riemann-Roch cycle Euler characteristic, Artin fundamental cycle, rational/elliptic predicates, and Laufer minimally elliptic cycle. (12 declarations; Artin 1962; Artin 1966; Wagreich 1970; Laufer 1977)
- *theorem, exact match* — Stieltjes property of -I, existence/uniqueness of Artin's fundamental cycle, Artin's rationality criterion chi(Z_min) = 1, and Wagreich's ellipticity equivalence. (6 declarations; Artin 1962; Artin 1966; Wagreich 1970; Laufer 1977)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Artin 1962](https://doi.org/10.2307/2372985), *Some Numerical Criteria for Contractability of Curves on Algebraic Surfaces*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Wagreich 1970](https://doi.org/10.2307/2373333), *Elliptic Singularities of Surfaces*; [Laufer 1977](https://doi.org/10.2307/2374025), *On Minimally Elliptic Singularities*; [Grauert 1962](https://doi.org/10.1007/bf01441136), *Über Modifikationen und exzeptionelle analytische Mengen*; [Mumford 1961](https://doi.org/10.1007/bf02698717), *The topology of normal singularities of an algebraic surface and a criterion for simplicity*


### Stieltjes Matrices and the Fujita–Zariski Decomposition of Surface Divisors

`PaperLib.AlgebraicGeometry.Surface.ZariskiDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Surface/ZariskiDecomposition.lean) · 132 public theorems · 17 definitions · 1,241 lines

On a smooth projective surface, distinct prime curves intersect nonnegatively. Whenever a divisor class $D$ splits as $D = P + N$ into a nef class $P$ and an effective combination $N = \sum_{i \in S} w_i E_i$ ($w_i > 0$) of prime curves whose intersection matrix $G = (E_i \cdot E_j)_{i, j \in S}$ is negative definite and satisfies $P \cdot E_i = 0$ for all $i \in S$, the negated Gram matrix $M = -G$ is a Stieltjes matrix (symmetric, positive definite, with nonpositive off-diagonal entries). Zariski (1962) and Fujita (1979) proved that inverse monotonicity of Stieltjes matrices makes $N$ coefficientwise minimal among all effective divisors $N'$ with $D - N'$ nef, yielding unconditional uniqueness and constructive inversion formulas.

**Main declarations**

- `Matrix`: `IsZMatrix`, `IsStieltjes`, `isStieltjes_iff_posDef`, `IsStieltjes.nonneg_of_mulVec_nonneg`, `IsStieltjes.mulVec_injective`, `IsStieltjes.isUnit`, `IsStieltjes.det_ne_zero`, `IsStieltjes.isSymm_inv`, `IsStieltjes.inv_apply_nonneg`, `IsStieltjes.inv_diag_pos`, `IsStieltjes.submatrix_of_injective`, `cartanA2Rat`, `isStieltjes_cartanA2Rat`, `inv_cartanA2Rat_apply`, `affineA1Rat`, `exists_isZMatrix_and_not_fin_two_rat`, `exists_isStieltjes_and_not_fin_two_rat`.
- `LinearMap.BilinForm`: `IsPrimeCurveFamily`, `IsRelNef`, `negGramMatrix`, `IsExceptionalCurveFinset`, `IsZariskiWitness`, `IsZariskiDecomposition`, `IsExceptionalCurveFinset.linearIndependent`, `IsZariskiWitness.linearIndependent_support`, `IsZariskiWitness.apply_pos_neg`, `IsZariskiWitness.apply_neg_self_nonpos`, `IsZariskiWitness.apply_neg_self_eq_zero_iff`, `IsZariskiWitness.coeff_eq_zero_iff_neg_eq_zero`, `IsZariskiWitness.apply_self_eq_add`, `IsZariskiWitness.apply_self_le_pos`, `IsZariskiWitness.apply_self_eq_pos_iff_neg_eq_zero`, `IsZariskiWitness.apply_self_eq_pos_iff_isRelNef`, `IsZariskiWitness.le_of_isRelNef_sub`, `IsZariskiWitness.coeff_unique`, `IsZariskiWitness.neg_unique`, `IsZariskiWitness.pos_unique`, `IsZariskiDecomposition.unique`, `zariskiCoeffVec`, `zariskiNegPart`, `zariskiPosPart`, `apply_sub_sum_eq_zero_iff_eq_zariskiCoeffVec`, `zariskiCoeffVec_nonneg`, `isZariskiDecomposition_zariskiPosPart_zariskiNegPart`, `isZariskiDecomposition_iff_eq_zariskiPosPart_zariskiNegPart`, `a2SurfaceForm`, `a2CurveFamily`, `a2Divisor`, `isZariskiWitness_a2Divisor`, `exists_a2_zariski_propagation_witness`, `not_isZariskiDecomposition_neg_polarization_a2SurfaceForm`, `exists_isPrimeCurveFamily_and_not_a2SurfaceForm`, `exists_isRelNef_and_not_a2SurfaceForm`, `exists_isExceptionalCurveFinset_and_not_a2SurfaceForm`, `exists_isZariskiWitness_and_not_a2SurfaceForm`, `exists_isZariskiDecomposition_and_not_a2SurfaceForm`.

**Literature-linked results**

- *theorem, exact match* — Z-matrices, Stieltjes matrices, negative-definite curve configurations, and Zariski-Fujita positive/negative parts D = P + N. (10 declarations; Zariski 1962; Fujita 1979; Berman & Plemmons 1994; Lazarsfeld 2004)
- *theorem, exact match* — Positive-definiteness of Stieltjes matrices, orthogonality and nefness properties of Zariski decompositions, and A_2 propagation witness. (7 declarations; Zariski 1962; Fujita 1979; Berman & Plemmons 1994; Kleiman 1966)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Matsuki 2002](https://doi.org/10.1007/978-1-4757-5602-9), *Introduction to the Mori Program*; [Zariski 1962](https://doi.org/10.2307/1970376), *The Theorem of Riemann-Roch for High Multiples of an Effective Divisor on an Algebraic Surface*; [Fujita 1979](https://doi.org/10.3792/pjaa.55.106), *On Zariski problem*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*


