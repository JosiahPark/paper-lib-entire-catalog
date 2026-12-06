# Geometry Of Numbers

Area `PaperLib.NumberTheory.GeometryOfNumbers` of DeepMind's PaperLib: 45 modules, 1,315 public theorems, 237 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BabaiBasis` | 7 | Babai-Reduced Lattice Bases and Successive-Minima Coordinate Bounds |
| `BanaszczykTransference` | 22 | Banaszczyk's Euclidean Transference Theorem and Lattice Gaussian Sums |
| `BarnesSloane` | 8 | Barnes–Sloane Voronoi Second-Moment Formula and Global Optimality of BCC |
| `BarnesSloaneAlgebra` | 9 | Barnes–Sloane Selling Polynomials and Sharp Algebraic Optimality of BCC |
| `BlichfeldtBound` | 4 | Blichfeldt's Affine-Rank Lattice-Point Bounds |
| `EuclideanMinkowski` | 44 | Euclidean Minkowski's First Theorem, Matrix Lattices, and Bordered-Diagonal Gram Determinants |
| `HenkBound` | 4 | Henk's Successive-Minima Lattice-Point Bound |
| `HermiteConstant` | 13 | Hermite's Constant, Minkowski's Second Theorem, Mahler Attainment, and Blichfeldt's Bound |
| `HermiteMinkowski` | 27 | Linear Hermite Bounds, Minkowski's Second Theorem, and General-Rank Euclidean Sublattices |
| `HermiteRankin/Basic` | 17 | Rankin Invariants, Duality, and Maximal Final Gram–Schmidt Vectors |
| `HermiteRankin/Defs` | 23 | Quotient Lattice Metrics, Gram–Schmidt Covolumes, and Hermite Invariants |
| `InhomogeneousTransference` | 6 | Cassels's Inhomogeneous Transference Theorem for Linear Forms |
| `L1MinkowskiHlawka` | 5 | $\ell_1$ Minkowski--Hlawka Lower Bound |
| `LLLApprox` | 18 | General-Parameter LLL Shortest-Vector Approximation |
| `LLLReduction` | 51 | Lattice Basis Reduction, Lower Hermite Normal Form, and the LLL Algorithm |
| `LLLSuccessiveMinima` | 9 | General-Parameter LLL All-Minima Bounds and Unconditional Reduced Lattice Bases |
| `LatticeCompactness` | 14 | Unimodular Matrix Lattices, Bounded Bases, and Mahler's Compactness Theorem |
| `LatticeCounting` | 11 | Lattice-Point Counting, Doubling, and Successive-Minima Sandwich Bounds |
| `LatticeEnumeration` | 60 | Gram–Schmidt Projections, Cylinder Pruning, Coset Enumeration, and Spherical Projection Laws |
| `LatticeSail` | 29 | Planar Lattice Sails, Cone Support, and Karpenkov's Continuant Reconstruction |
| `LatticeTheta` | 42 | Multivariate Positive-Definite Theta Reciprocity and Lattice Gaussian Theta Bounds |
| `LatticeTrigonometry` | 81 | Planar Lattice Trigonometry: Determinants, Integer Lengths, and Integer Sines |
| `LipschitzLatticeCount` | 21 | Explicit-Constant Lipschitz-Boundary Lattice-Point Counting |
| `MahlerTransference` | 52 | Auerbach Bases, Polar Volume Products, and Mahler's Transference Theorems |
| `MakaiBallDensity` | 14 | Selling's Determinant Cut Inequality and Makai's Three-Dimensional Ball Bound |
| `MinkowskiBasis` | 37 | Minkowski-Reduced Lattice Bases, Greedy Existence, and Mahler's Successive-Minima Bounds |
| `NonSeparableLattice` | 46 | Non-Separable Lattices and Lattice Width |
| `OrthantSimplexDensity` | 78 | Orthant Simplices and Periodic Lattice-Point Density |
| `OrthogonalityDefect` | 53 | Closed Unit Balls, Gram–Schmidt Expansions, Babai Prefix Rounding, and Orthogonality Defect |
| `Parallelepiped` | 23 | Euclidean Integer Lattices, Cassels Criteria, and Fundamental Parallelepipeds |
| `PlanarTransference` | 26 | Planar Directional Width, Longest Chords, and Sharp Width Transference |
| `PlaneLattice` | 13 | Rank-2 Integer Plane Lattices in `ℝ³` and Cross-Product Covolume |
| `PlanePick` | 7 | Pick's Theorem for Rank-2 Lattices in Planes of `ℝ³` |
| `PrimitiveCounting/GaussDirichlet` | 28 | Real-Dilation Gauss--Dirichlet Counting for Full Lattices |
| `PrimitiveCounting/HardyWright` | 34 | Hardy--Wright Primitive Lattice-Point Asymptotics via Möbius Inversion |
| `PseudocompoundTransference` | 26 | Pseudocompound Parallelepipeds and the German–Evdokimov Transference Theorem |
| `RankinL1` | 22 | $\ell_p$-Ball Volumes and Minkowski's $\ell_1$ Lattice Bound |
| `RankinL1Bound` | 4 | Rankin's $\ell_1$ Lattice Bound and Asymptotic Constant |
| `RightSimplex` | 51 | Anisotropic Right Simplices, Lattice-Point Slicing, and Reciprocal-Sum Envelopes |
| `SellingSuperbase` | 60 | Selling Reduction, Voronoi's Obtuse Superbase Theorem, and BCC Selling Uniqueness |
| `SymplecticLattice` | 71 | Symplectic Lattices, Row Generators, and Symplectic Duals |
| `TernaryLinear` | 8 | Primitive Solutions to Ternary Linear Equations in Rectangular Boxes |
| `Vaaler` | 23 | Vaaler's Matrix Cube-Slicing Inequality |
| `VanDerCorput` | 47 | Multi-Point Blichfeldt Principles and Van der Corput's Convex Body Theorem |
| `VoronoiCovering` | 67 | Inhomogeneous Minima, Jarník's Inequalities, Admissible Packings, and Lattice Voronoi Cells |

### Babai-Reduced Lattice Bases and Successive-Minima Coordinate Bounds

`PaperLib.NumberTheory.GeometryOfNumbers.BabaiBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/BabaiBasis.lean) · 7 public theorems · 0 definitions · 782 lines

Babai nearest-plane prefix reduction applied to triangular lattice bases adapted to a linearly independent lattice family in a finite-dimensional real inner product space, together with Hadamard/covolume coordinate bounds via Minkowski's second theorem.

**Main declarations**

- `ZLattice.exists_basis_norm_sq_le_add_quarter_sum_of_linearIndependent`: for any discrete `ℤ`-submodule `L` and `ℝ`-linearly independent family `a : Fin (finrank ℝ E) → E` in `L`, there exists a `ℤ`-basis `b` of `L` with `‖gsoVec (fun k ↦ (b k : E)) i‖ ≤ ‖a i‖` and `‖(b i : E)‖ ^ 2 ≤ ‖a i‖ ^ 2 + ∑ j ∈ Finset.Iio i, (1 / 4 : ℝ) * ‖a j‖ ^ 2`.
- `ZLattice.exists_basis_norm_sq_le_add_quarter_sum_successiveMin`: specialization to a family attaining the Euclidean successive minima `successiveMin L (ConvexBody.closedUnitBall E) i`.
- `ZLattice.exists_basis_norm_le_sqrt_mul_successiveMin`: Euclidean-norm bound `‖(b i : E)‖ ≤ √(finrank ℝ E) * successiveMin L (ConvexBody.closedUnitBall E) i`.
- `ZLattice.prod_successiveMin_euclideanUnitBall_le_sqrt_pow_mul_covolume`: Minkowski's second theorem for `ConvexBody.euclideanUnitBall d` gives `∏ i, successiveMin L (ConvexBody.euclideanUnitBall d) i ≤ (√d) ^ d * covolume L volume`.
- `ZLattice.exists_basis_euclideanSpace_prod_norm_le`: product-of-norms bound `∏ i, ‖(b i : E)‖ ≤ d ^ d * covolume L volume`.
- `ZLattice.abs_repr_mul_covolume_le_norm_mul_prod_erase`: Cramer–Hadamard bound `|b.repr x i| * covolume L volume ≤ ‖x‖ * ∏ j ∈ Finset.univ.erase i, ‖b j‖`.
- `ZLattice.exists_basis_euclideanSpace_repr_bound`: combined basis-length and coordinate bound `|b.repr x i| * ‖b i‖ ≤ d ^ d * ‖x‖` in `EuclideanSpace ℝ (Fin d)`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Babai 1986](https://doi.org/10.1007/bf02579403), *On Lovász' lattice reduction and the nearest lattice point problem*


### Banaszczyk's Euclidean Transference Theorem and Lattice Gaussian Sums

`PaperLib.NumberTheory.GeometryOfNumbers.BanaszczykTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/BanaszczykTransference.lean) · 22 public theorems · 2 definitions · 955 lines

This module proves Banaszczyk's linear-in-dimension transference theorem for full discrete lattices in Euclidean space with respect to the Euclidean unit ball `ConvexBody.euclideanUnitBall`, via lattice Gaussian sums, Poisson summation, and Banaszczyk's Gaussian tail inequality.

**Main declarations**

- **Self-polarity of the Euclidean unit ball and lower transference**: `ConvexBody.polarBody_euclideanUnitBall`, `ZLattice.one_le_successiveMin_mul_successiveMin_dual_rev_euclideanUnitBall`.
- **Scalar dilation of lattices and Euclidean successive minima**: `ZLattice.discreteTopology_pointwise_smul`, `ZLattice.isZLattice_pointwise_smul`, `ZLattice.successiveMin_smul_lattice`.
- **Lattice Gaussian sums and Poisson summation**: `ZLattice.banaszczykGaussianSum`, `ZLattice.banaszczykGaussianSum_def`, `ZLattice.summable_banaszczykGaussianSum`, `ZLattice.summable_exp_neg_mul_norm_sq`, `ZLattice.banaszczykGaussianSum_nonneg`, `ZLattice.banaszczykGaussianSum_pos`, `ZLattice.banaszczykGaussianSum_eq_dual_cos`, `ZLattice.banaszczykGaussianSum_le_at_zero`, `ZLattice.tsum_exp_neg_pi_mul_le_at_zero`, `ZLattice.tsum_exp_neg_pi_mul_zero_le_of_lt_one`.
- **Banaszczyk's Gaussian tail bound**: `ZLattice.tsum_banaszczykGaussian_tail_le`.
- **Coset separation and dual cosine bound**: `ZLattice.exists_mem_orthogonal_forall_norm_add_ge`, `ZLattice.one_sub_two_mul_le_banaszczykGaussianSum`.
- **Banaszczyk's Euclidean transference theorem and integer-lattice sharpness**: `ZLattice.successiveMin_mul_successiveMin_dual_rev_euclideanUnitBall_le`, `ZLattice.banaszczyk_transference_euclideanUnitBall`, `ZLattice.successiveMin_stdEuclideanLattice_euclideanUnitBall`, `ZLattice.successiveMin_dual_stdEuclideanLattice_euclideanUnitBall`, `ZLattice.successiveMin_mul_successiveMin_dual_rev_stdEuclideanLattice_euclideanUnitBall`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*


### Barnes–Sloane Voronoi Second-Moment Formula and Global Optimality of BCC

`PaperLib.NumberTheory.GeometryOfNumbers.BarnesSloane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/BarnesSloane.lean) · 8 public theorems · 11 definitions · 1,180 lines

Geometric theory of the Barnes–Sloane normalized second moment for three-dimensional Euclidean lattice Voronoi cells, combining `SellingSuperbase` and `BarnesSloaneAlgebra` with `VoronoiCovering` to prove the exact rational formula in Selling parameters via a 16-parallelotope lifted-zonotope decomposition of the dual Voronoi cell, together with the unconditional global optimality and uniqueness (up to positive scaling and linear isometry) of the body-centered cubic (`BCC` / $D_3^*$) lattice quantizer.

**Main declarations**

- **Three-dimensional Voronoi volume and Selling determinant**: `ZLattice.sellingDet_pos_of_superbase`, `ZLattice.volume_voronoiCell_eq_sqrt_sellingDet`.
- **Barnes–Sloane rational second-moment formula**: `ZLattice.voronoiSecondMoment_eq_barnesSloaneEnergy`.
- **Barnes–Sloane global optimality and uniqueness**: `ZLattice.le_voronoiSecondMoment_of_obtuseSuperbase`, `ZLattice.voronoiSecondMoment_eq_iff_of_obtuseSuperbase`, `ZLattice.le_voronoiSecondMoment`, `ZLattice.voronoiSecondMoment_eq_iff_exists_obtuseSuperbase_const`, `ZLattice.voronoiSecondMoment_eq_iff_exists_bcc`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Barnes & Sloane 1983](https://doi.org/10.1137/0604005), *The Optimal Lattice Quantizer in Three Dimensions*; [Conway & Sloane 1992](https://doi.org/10.1098/rspa.1992.0004), *Low-dimensional lattices. VI. Voronoi reduction of three-dimensional lattices*


### Barnes–Sloane Selling Polynomials and Sharp Algebraic Optimality of BCC

`PaperLib.NumberTheory.GeometryOfNumbers.BarnesSloaneAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/BarnesSloaneAlgebra.lean) · 9 public theorems · 6 definitions · 886 lines

Flags: 1 formalization caveat

Algebraic theory of the Barnes–Sloane normalized second-moment functional in Selling parameters $\rho = (\rho_{01}, \rho_{02}, \rho_{03}, \rho_{12}, \rho_{13}, \rho_{23}) \in [0, \infty)^6$, built on `ZLattice.sellingDet` from `SellingSuperbase`: the linear sum $s_1(\rho)$, the degree-$4$ $K_4$-subgraph polynomial $S_4(\rho)$, the scale-invariant rational energy functional $(s_1(\rho) D(\rho) + S_4(\rho)) / (12 D(\rho)^{4/3})$, exact evaluations at the body-centered cubic (`BCC` / $D_3^*$) and simple cubic parameter vectors, and the sharp global lower bound $19 / (64 \cdot 2^{1/3})$ with uniqueness of the constant-parameter (`BCC`) minimizers.

**Main declarations**

- **Barnes–Sloane Selling polynomials and energy**: `ZLattice.barnesSloaneSum1`, `ZLattice.barnesSloaneSum1_def`, `ZLattice.barnesSloaneSum1_apply`, `ZLattice.barnesSloaneS4`, `ZLattice.barnesSloaneS4_def`, `ZLattice.barnesSloaneEnergy`, `ZLattice.barnesSloaneEnergy_def`, `ZLattice.barnesSloaneEnergy_smul`, `ZLattice.barnesSloaneEnergy_const`, `ZLattice.barnesSloaneEnergy_cubic`.
- **Sharp Barnes–Sloane algebraic optimality and uniqueness**: `ZLattice.le_barnesSloaneEnergy`, `ZLattice.barnesSloaneEnergy_eq_iff`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Barnes & Sloane 1983](https://doi.org/10.1137/0604005), *The Optimal Lattice Quantizer in Three Dimensions*


### Blichfeldt's Affine-Rank Lattice-Point Bounds

`PaperLib.NumberTheory.GeometryOfNumbers.BlichfeldtBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/BlichfeldtBound.lean) · 4 public theorems · 2 definitions · 1,131 lines

Upper bounds on the cardinality of finite lattice point sets in convex sets via affine rank:

1. **Integer-lattice bound**: for any finite subset `S ⊆ ℤⁿ` containing `n + 1` affinely independent points, `|S| ≤ n! * vol(conv(S)) + n`.
2. **General lattice bound**: for any finite lattice subset `S ⊆ L ∩ V` of a convex set `V` with `μ V ≠ ⊤` containing `dim E + 1` affinely independent points, `|S| ≤ (dim E)! * μ.real V / covolume L μ + dim E`.
3. **Origin specialization (`0 ∈ V`)**: if `0 ∈ V` and `V` is bounded with `L ∩ V` spanning `E`, then `|(L : Set E) ∩ V| ≤ (dim E)! * μ.real V / covolume L μ + dim E`.
4. **Sharpness counterexample**: `0 ∈ V` cannot be omitted under linear-rank alone (`ℝ²` witness).

**Main declarations**

- `ZLattice.card_le_factorial_mul_volumeReal_convexHull_add`
- `ZLattice.card_inter_le_factorial_mul_measureReal_div_covolume_add`
- `ZLattice.card_inter_le_factorial_mul_measureReal_div_covolume_add_of_zero_mem`
- `ZLattice.blichfeldt_not_zero_mem_counterexample`

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Betke, Henk & Wills 1993](https://doi.org/10.1007/bf02189316), *Successive-minima-type inequalities*


### Euclidean Minkowski's First Theorem, Matrix Lattices, and Bordered-Diagonal Gram Determinants

`PaperLib.NumberTheory.GeometryOfNumbers.EuclideanMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/EuclideanMinkowski.lean) · 44 public theorems · 8 definitions · 804 lines

Euclidean-space specializations of Minkowski's first theorem via `TauCeti`'s successive minima and Minkowski's second theorem, bridging column-generated real matrix lattices (`Matrix.colLattice`) to full `ℤ`-lattices in `EuclideanSpace ℝ (Fin d)` and establishing Sylvester's rank-one determinant formula for bordered-diagonal Gram matrices.

**Main declarations**

- **Euclidean unit ball and volume bounds**: `ConvexBody.euclideanUnitBall`, `ConvexBody.euclideanUnitBall_def`, `ConvexBody.coe_euclideanUnitBall`, `ConvexBody.mem_euclideanUnitBall`, `ConvexBody.neg_mem_euclideanUnitBall`, `ConvexBody.zero_mem_interior_euclideanUnitBall`, `ConvexBody.gauge_euclideanUnitBall`, `ConvexBody.volume_real_euclideanUnitBall`, `ConvexBody.volume_real_euclideanUnitBall_pos`, `ConvexBody.two_div_sqrt_pow_le_volume_real_euclideanUnitBall`.
- **Unconditional Euclidean Minkowski's first theorem**: `ZLattice.exists_norm_eq_successiveMin_zero_euclideanUnitBall`, `ZLattice.successiveMin_zero_euclideanUnitBall_le_norm`, `ZLattice.successiveMin_zero_euclideanUnitBall_le_two_mul_gh`, `ZLattice.exists_nonzero_mem_norm_le_two_mul_gh`, `ZLattice.successiveMin_zero_euclideanUnitBall_le_sqrt_mul_covolume`, `ZLattice.exists_nonzero_mem_norm_le_sqrt_mul_covolume`.
- **Matrix column lattices and rectangular Minkowski bounds**: `Matrix.euclideanColLattice`, `Matrix.euclideanColLattice_def`, `Matrix.mem_euclideanColLattice_iff`, `Matrix.mem_euclideanColLattice_iff_ofLp_mem_colLattice`, `Matrix.discreteTopology_euclideanColLattice`, `Matrix.isZLattice_euclideanColLattice`, `Matrix.covolume_euclideanColLattice`, `Matrix.exists_nonzero_mem_euclideanColLattice_norm_le_two_mul_gh`, `Matrix.exists_nonzero_mem_euclideanColLattice_norm_le_sqrt_mul_abs_det`, `Matrix.euclideanColIso`, `Matrix.euclideanColIsoLattice`, `Matrix.instDiscreteTopologyEuclideanColIsoLattice`, `Matrix.instIsZLatticeEuclideanColIsoLattice`, `Matrix.mem_euclideanColLattice_iff_exists_euclideanColIso`, `Matrix.covolume_euclideanColIsoLattice`, `Matrix.det_transpose_mul_self_pos`, `Matrix.exists_nonzero_int_norm_mulVec_le_two_mul_gh`, `Matrix.exists_nonzero_int_norm_mulVec_le_sqrt_mul_sqrt_det`.
- **Sylvester determinant and bordered-diagonal Gram matrices**: `Matrix.det_one_add_vecMulVec`, `Matrix.det_diagonal_add_vecMulVec`, `Matrix.det_diagonal_sq_add_vecMulVec`, `Matrix.borderedDiagonal`, `Matrix.borderedDiagonal_def`, `Matrix.borderedDiagonal_zero`, `Matrix.borderedDiagonal_succ`, `Matrix.borderedDiagonal_mulVec_zero`, `Matrix.borderedDiagonal_mulVec_succ`, `Matrix.norm_sq_toLp_borderedDiagonal_mulVec`, `Matrix.transpose_mul_borderedDiagonal`, `Matrix.linearIndependent_col_borderedDiagonal`, `Matrix.det_transpose_mul_borderedDiagonal`, `Matrix.det_transpose_mul_borderedDiagonal_pos`, `Matrix.sqrt_det_transpose_mul_borderedDiagonal`.
- **Standard integer lattice sharpness witness**: `Matrix.covolume_euclideanColLattice_one`, `Matrix.successiveMin_zero_euclideanColLattice_one`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Henk's Successive-Minima Lattice-Point Bound

`PaperLib.NumberTheory.GeometryOfNumbers.HenkBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/HenkBound.lean) · 4 public theorems · 2 definitions · 415 lines

Upper bounds on the number of lattice points in a `0`-symmetric convex body in terms of its successive minima (Henk's theorem):

1. Weak bound (`dim ≥ 1`): `|(L : Set E) ∩ K| ≤ 2^(n - 1) * ∏ i, ⌊2 / λ_i(L, K) + 1⌋₊`.
2. Strict bound (`dim ≥ 2`): `|(L : Set E) ∩ K| < 2^(n - 1) * ∏ i, ⌊2 / λ_i(L, K) + 1⌋₊`.
3. Euclidean ball specialization (`dim ≥ 2`, `R > 0`): `|(L : Set _) ∩ closedBall 0 R| < 2^(n - 1) * ∏ i, ⌊2 * R / λ_i(L, B_n) + 1⌋₊`.
4. Sharpness witness at `dim = 1` (`ℤ ∩ [-1, 1]`): both sides equal `3`.

**Main declarations**

- `ZLattice.card_inter_le_two_pow_mul_prod_floor_successiveMin`
- `ZLattice.card_inter_lt_two_pow_mul_prod_floor_successiveMin`
- `ZLattice.card_inter_closedBall_lt_two_pow_mul_prod_floor_successiveMin`
- `ZLattice.card_inter_euclideanUnitBall_one_eq`

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Betke, Henk & Wills 1993](https://doi.org/10.1007/bf02189316), *Successive-minima-type inequalities*


### Hermite's Constant, Minkowski's Second Theorem, Mahler Attainment, and Blichfeldt's Bound

`PaperLib.NumberTheory.GeometryOfNumbers.HermiteConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/HermiteConstant.lean) · 13 public theorems · 8 definitions · 1,244 lines

Flags: 1 formalization caveat

Scale-invariant shortest-vector theory for full discrete `ℤ`-lattices in `EuclideanSpace ℝ (Fin n)`: Hermite's constant $\gamma_n$, its exact Hermite-constant refinement of Minkowski's second theorem via anisotropic Gram–Schmidt scaling, attainment of $\gamma_n$ across all $n$ successive minima simultaneously by a unimodular lattice via Mahler compactness, Blichfeldt's sphere-packing upper bound $\gamma_n \le (2 / \pi) \, \Gamma(n / 2 + 2)^{2/n}$ with its explicit linear consequence $\gamma_n \le n / 8 + 6 / 5$, and the four-dimensional $D_4$ root lattice bounds $\sqrt{2} \le \gamma_4$ and $\gamma_4^4 < 6$.

**Main declarations**

- **Hermite's constant and basic bounds**: `ZLattice.hermiteConstant`, `ZLattice.hermiteConstant_def`, `ZLattice.hermiteConstant_zero`, `ZLattice.one_le_hermiteConstant`, `ZLattice.hermiteConstant_pos`, `ZLattice.hermiteConstant_le_nat`, `ZLattice.successiveMin_zero_sq_le_hermiteConstant_mul_covolume`, `ZLattice.hermiteConstant_one`.
- **Minkowski's second theorem in Hermite-constant form**: `ZLattice.prod_successiveMin_sq_le_hermiteConstant_pow_mul_covolume_sq`.
- **Extremal attainment via Mahler compactness**: `ZLattice.exists_covolume_one_and_successiveMin_sq_eq_hermiteConstant`.
- **Blichfeldt's sphere-packing bound and linear upper bound**: `ZLattice.hermiteConstant_le_blichfeldt`, `ZLattice.hermiteConstant_le_div_eight_add_six_fifths`.
- **Four-dimensional $D_4$ witness and separation**: `ZLattice.sqrt_two_le_hermiteConstant_four`, `ZLattice.hermiteConstant_four_pow_four_lt_six`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Mahler 1946](https://doi.org/10.1098/rspa.1946.0072), *On lattice points in n-dimensional star bodies I. Existence theorems*; [Rankin 1947](https://doi.org/10.2307/1969393), *On the Closest Packing of Spheres in n Dimensions*


### Linear Hermite Bounds, Minkowski's Second Theorem, and General-Rank Euclidean Sublattices

`PaperLib.NumberTheory.GeometryOfNumbers.HermiteMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/HermiteMinkowski.lean) · 27 public theorems · 8 definitions · 844 lines

Linear upper bound $\gamma_n \le \frac{2}{3} n$ (`n ≥ 2`) on Hermite's constant `ZLattice.hermiteConstant` (from `HermiteConstant`), Minkowski's second theorem with Hermite's constant in non-squared and prefix geometric-mean forms on full-rank Euclidean lattices, and determinant volume and Euclidean successive minima for general-rank discrete sublattices in `EuclideanSpace ℝ (Fin m)`.

**Main declarations**

- **Elementary Hermite bounds**: `ZLattice.hermiteConstant_nonneg`, `ZLattice.hermiteConstant_le_two_thirds_mul`.
- **Minkowski's second theorem with Hermite's constant**: `ZLattice.prod_successiveMin_euclideanUnitBall_le_hermiteConstant`, `ZLattice.prod_prefix_successiveMin_euclideanUnitBall_le_hermiteConstant`, `ZLattice.covolume_le_prod_successiveMin_euclideanUnitBall`.
- **General-rank Euclidean sublattices**: `ZLattice.sublatticeCovolume`, `ZLattice.sublatticeCovolume_def`, `ZLattice.sublatticeCovolume_eq_sqrt_det_gram`, `ZLattice.sublatticeCovolume_pos`, `ZLattice.sublatticeCovolume_eq_covolume`, `ZLattice.sublatticeCovolume_le_prod_norm`, `ZLattice.sublatticeCovolume_eq_mul_of_le_same_rank`, `ZLattice.sublatticeCovolume_le_of_le_same_rank`, `ZLattice.sublatticeSuccessiveMin`, `ZLattice.sublatticeSuccessiveMin_def`, `ZLattice.subspaceUnitBall`, `ZLattice.subspaceUnitBall_def`, `ZLattice.coe_subspaceUnitBall`, `ZLattice.mem_subspaceUnitBall`, `ZLattice.sublatticeSuccessiveMin_eq_span_successiveMin`, `ZLattice.sublatticeSuccessiveMin_eq_successiveMin`, `ZLattice.sublatticeSuccessiveMin_pos`, `ZLattice.monotone_sublatticeSuccessiveMin`, `ZLattice.sublatticeSuccessiveMin_le_of_le`, `ZLattice.sublatticeSuccessiveMin_zero_le_norm`, `ZLattice.exists_linearIndependent_norm_eq_sublatticeSuccessiveMin`, `ZLattice.sublatticeSuccessiveMin_le_of_linearIndependent`, `ZLattice.prod_sublatticeSuccessiveMin_le_hermiteConstant`, `ZLattice.prod_prefix_sublatticeSuccessiveMin_le_hermiteConstant`, `ZLattice.sublatticeCovolume_le_prod_sublatticeSuccessiveMin`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Rankin 1953](https://doi.org/10.1112/jlms/s1-28.3.309), *On Positive Definite Quadratic Forms*


### Rankin Invariants, Duality, and Maximal Final Gram–Schmidt Vectors

`PaperLib.NumberTheory.GeometryOfNumbers.HermiteRankin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/HermiteRankin/Basic.lean) · 17 public theorems · 2 definitions · 1,358 lines

Flags: 2 formalization caveats

This module develops Rankin's higher-rank lattice invariants $\gamma_{D, r}(L)$ and constants $\gamma_{D, r}$ on top of `HermiteRankin.Defs`, lattice duality, and adapted-basis machinery:

- The Rankin invariant `ZLattice.rankinInvariant` and dimension-$D$ Rankin constant `ZLattice.latticeRankinConstant`.
- Attainment of `ZLattice.rankinInvariant` on an initial prefix of a `ℤ`-basis of `L` (`ZLattice.exists_basis_sublatticeVolume_eq_rankinInvariant`) via Minkowski's second theorem and the adapted-basis theorem.
- Uniform Minkowski upper bound `ZLattice.rankinInvariant_le_finrank_pow`, strict positivity, and exact specializations at $r = 0$, $r = 1$ (`hermiteInvariant`), and $r = D$.
- Block-determinant identity for complementary sublattice volumes of dual bases (`ZLattice.sublatticeVolume_dual_complement`), yielding Rankin duality $\gamma_{D, D-r}(L^*) = \gamma_{D, r}(L)$ and $\gamma_{D, D-r} = \gamma_{D, r}$.
- Application to the final Gram–Schmidt vector (`ZLattice.exists_basis_gramSchmidt_last_ge`).

**Main declarations**

- `ZLattice.rankinInvariant`, `ZLattice.rankinInvariant_def`, `ZLattice.rankinInvariant_comap`, `ZLattice.rankinInvariant_zero`, `ZLattice.rankinInvariant_one`, `ZLattice.rankinInvariant_self`.
- `ZLattice.exists_basis_sublatticeVolume_eq_rankinInvariant`, `ZLattice.rankinInvariant_pos`, `ZLattice.rankinInvariant_le_finrank_pow`.
- `ZLattice.sublatticeVolume_dual_complement`, `ZLattice.rankinInvariant_dual`.
- `ZLattice.latticeRankinConstant`, `ZLattice.latticeRankinConstant_def`, `ZLattice.rankinInvariant_le_latticeRankinConstant`, `ZLattice.latticeRankinConstant_pos`, `ZLattice.latticeRankinConstant_one`, `ZLattice.latticeRankinConstant_duality`.
- `ZLattice.rankinInvariant_sub_one_le_latticeHermite`, `ZLattice.exists_basis_gramSchmidt_last_ge`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Rankin 1953](https://doi.org/10.1112/jlms/s1-28.3.309), *On Positive Definite Quadratic Forms*


### Quotient Lattice Metrics, Gram–Schmidt Covolumes, and Hermite Invariants

`PaperLib.NumberTheory.GeometryOfNumbers.HermiteRankin.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/HermiteRankin/Defs.lean) · 23 public theorems · 3 definitions · 876 lines

Flags: 1 formalization caveat

This module develops foundational geometry-of-numbers results in real normed and inner product spaces:

- Quotient metric on `E ⧸ L` for discrete additive subgroups `L : AddSubgroup E`, including minimum-coset attainment in proper normed spaces.
- Gram determinant factorization into squared Gram–Schmidt norms, sublattice Euclidean volume `ZLattice.sublatticeVolume`, and $(D - 1)$-sublattice covolume factorization for `ℤ`-lattices.
- The Hermite invariant $\gamma_D(L)$ (`ZLattice.hermiteInvariant`), the dimension-$D$ Hermite constant $\gamma_D$ (`ZLattice.latticeHermite`), Minkowski's convex body theorem (`ZLattice.exists_nonzero_mem_of_convex_volume_gt`), and Minkowski's linear upper bound $\gamma_D \le 1 + D / 4$ (`ZLattice.latticeHermite_le_one_add_div_four`).

**Main declarations**

- `QuotientAddGroup.dist_mk_eq_sInf`, `QuotientAddGroup.dist_mk_le_norm_sub`, `QuotientAddGroup.exists_dist_mk_eq_norm_sub`, `QuotientAddGroup.dist_mk_le_iff`, `QuotientAddGroup.dist_mk_lt_iff`.
- `InnerProductSpace.det_gram_eq_prod_norm_sq_gramSchmidt`, `ZLattice.sublatticeVolume`, `ZLattice.sublatticeVolume_def`, `ZLattice.sublatticeVolume_nonneg`, `ZLattice.sublatticeVolume_sq`, `ZLattice.sublatticeVolume_pos_iff`, `ZLattice.sublatticeVolume_eq_prod_norm_gramSchmidt`, `ZLattice.covolume_eq_prod_norm_gramSchmidt`, `ZLattice.covolume_eq_sqrt_det_gram_init_mul_gramSchmidt_last`.
- `ZLattice.exists_nonzero_mem_of_convex_volume_gt`, `ZLattice.hermiteInvariant`, `ZLattice.hermiteInvariant_def`, `ZLattice.hermiteInvariant_pos`, `ZLattice.hermiteInvariant_comap`, `ZLattice.exists_mem_norm_sq_eq_hermiteInvariant_mul`, `ZLattice.hermiteInvariant_le_one_add_div_four`, `ZLattice.latticeHermite`, `ZLattice.latticeHermite_def`, `ZLattice.latticeHermite_pos`, `ZLattice.hermiteInvariant_le_latticeHermite`, `ZLattice.latticeHermite_le_one_add_div_four`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Rankin 1953](https://doi.org/10.1112/jlms/s1-28.3.309), *On Positive Definite Quadratic Forms*


### Cassels's Inhomogeneous Transference Theorem for Linear Forms

`PaperLib.NumberTheory.GeometryOfNumbers.InhomogeneousTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/InhomogeneousTransference.lean) · 6 public theorems · 1 definitions · 708 lines

This module formalizes Cassels's inhomogeneous transference theorem for systems of real linear forms (Cassels, *An Introduction to Diophantine Approximation*, 1957, Chapter V, Theorem V): given a nonsingular `ι × ι` real matrix `M` that is homogeneously admissible for the unit sup-norm cube—meaning every nonzero integer vector `u : ι → ℤ` satisfies `1 ≤ |(M *ᵥ u) i|` for some coordinate `i`—we first prove the homogeneous determinant lower bound `1 ≤ |M.det|` and then show that every real target vector `b : ι → ℝ` admits an integer vector `u : ι → ℤ` such that `|(M *ᵥ u) i - b i| < ((⌊|M.det|⌋₊ : ℝ) + 1) / 2 ≤ (|M.det| + 1) / 2` for every `i : ι`.

**Main declarations**

- `Matrix.one_le_abs_det_of_forall_int_ne_zero`: homogeneous cube-admissibility for a nonsingular matrix on a finite index type implies `1 ≤ |M.det|`.
- `Matrix.exists_int_abs_mulVec_sub_lt_floor_det`: sharp floor form of Cassels's inhomogeneous transference theorem, giving `|(M *ᵥ u) i - b i| < ((⌊|M.det|⌋₊ : ℝ) + 1) / 2`.
- `Matrix.exists_int_abs_mulVec_sub_lt`: Cassels (1957), Chapter V, Theorem V, giving `|(M *ᵥ u) i - b i| < (|M.det| + 1) / 2`.
- `Matrix.exists_int_abs_mulVec_sub_lt_diag_witness`: diagonal `2 × 2` witness `Matrix.diagonal ![1, 3]` demonstrating linear dependence on `|M.det|` at `b = ![0, 3 / 2]`.
- `Matrix.not_exists_int_abs_mulVec_sub_lt_without_hom_hyp`: `Matrix.diagonal ![1 / 4, 4]` shows the homogeneous admissibility hypothesis cannot be omitted.
- `Matrix.not_exists_int_abs_mulVec_sub_lt_singular_witness`: `Matrix.diagonal ![1, 0]` shows the nonsingularity hypothesis `M.det ≠ 0` cannot be omitted.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Lang 1995](https://doi.org/10.1007/978-1-4612-4220-8), *Introduction to Diophantine Approximations*


### $\ell_1$ Minkowski--Hlawka Lower Bound

`PaperLib.NumberTheory.GeometryOfNumbers.L1MinkowskiHlawka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/L1MinkowskiHlawka.lean) · 5 public theorems · 7 definitions · 588 lines

Minimum attainment for the first $\ell_1$ successive minimum `ZLattice.l1MinNorm`, the attainment-based Hermite inequality `ZLattice.exists_ne_zero_mem_l1Norm_le_hermite`, and the Minkowski--Hlawka lower bound `(n!) ^ (1 / n) / 2 ≤ ZLattice.l1HermiteConst n` (for `2 ≤ n`), proved via an elementary prime-lattice averaging argument over lines in `(ZMod p) ^ n`, together with its exponential lower bound `n / (2 * Real.exp 1) ≤ ZLattice.l1HermiteConst n` and asymptotic corollary.

**Main declarations**

- `ZLattice.exists_l1Norm_eq_l1MinNorm`: attainment of `ZLattice.l1MinNorm L` at a nonzero lattice vector for any full discrete `ℤ`-lattice `L` in `Fin d → ℝ` (`1 ≤ d`).
- `ZLattice.exists_ne_zero_mem_l1Norm_le_hermite`: existence of a nonzero vector `v ∈ L` with `ZLattice.l1Norm v ≤ ZLattice.l1HermiteConst d * (ZLattice.covolume L volume) ^ (1 / d)`.
- `ZLattice.factorial_rpow_div_two_le_l1HermiteConst`: the $\ell_1$ Minkowski--Hlawka lower bound `(n!) ^ (1 / n) / 2 ≤ ZLattice.l1HermiteConst n` for `2 ≤ n`.
- `ZLattice.div_two_exp_one_le_l1HermiteConst`: the linear lower bound `n / (2 * Real.exp 1) ≤ ZLattice.l1HermiteConst n` for `2 ≤ n`.
- `ZLattice.le_two_mul_exp_one_of_l1HermiteConst_le`: asymptotic optimality of the slope `1 / (2 * Real.exp 1)`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Hlawka 1943](https://doi.org/10.1007/bf01174201), *Zur Geometrie der Zahlen*


### General-Parameter LLL Shortest-Vector Approximation

`PaperLib.NumberTheory.GeometryOfNumbers.LLLApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LLLApprox.lean) · 18 public theorems · 2 definitions · 389 lines

Flags: 1 formalization caveat

General-parameter Lovász approximation base `α(δ) = 4 / (4δ - 1)` for `δ ∈ (1/4, 1]`, Gram–Schmidt norm decay and shortest-vector approximation bounds for Lovász-reduced lattice bases with arbitrary parameter `δ ∈ (1/4, 1]`, unconditional existence of integer-matrix LLL-reduced bases achieving the `α(δ)^((d-1)/2)` shortest-vector bound for any `δ ∈ (1/4, 1)`, and boundary sharpness witnesses at `δ = 3/4` and `δ = 1/4`.

**Main declarations**

- **Approximation base**: `ZLattice.lovaszApproxBase`, `ZLattice.lovaszApproxBase_def`, `ZLattice.lovaszApproxBase_three_fourths`, `ZLattice.lovaszApproxBase_pos`, `ZLattice.one_lt_lovaszApproxBase`, `ZLattice.one_le_lovaszApproxBase`.
- **General-`δ` GSO decay and SVP bounds**: `ZLattice.IsLovaszReduced.gsoVec_norm_sq_le_mul_succ`, `ZLattice.IsLovaszReduced.gsoVec_norm_sq_le_pow`, `ZLattice.IsLovaszReduced.first_norm_sq_le`, `ZLattice.IsLovaszReduced.first_norm_le`, `ZLattice.IsLovaszReduced.shortest_basis_norm_le`.
- **Unconditional integer-matrix LLL existence and SVP bound**: `Matrix.exists_gl_isLovaszReduced_first_norm_le`.
- **Boundary sharpness at `δ = 1/4`**: `Matrix.boundaryQuarterMatrix`, `Matrix.boundaryQuarterMatrix_def`, `Matrix.boundaryQuarterMatrix_apply`, `Matrix.linearIndependent_colVec_boundaryQuarterMatrix`, `Matrix.isLovaszReduced_quarter_boundaryQuarterMatrix`, `Matrix.norm_colVec_zero_boundaryQuarterMatrix`, `Matrix.norm_two_mul_colVec_one_sub_zero_boundaryQuarterMatrix`, `Matrix.not_exists_approx_bound_at_quarter`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Lenstra, Jr. & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*


### Lattice Basis Reduction, Lower Hermite Normal Form, and the LLL Algorithm

`PaperLib.NumberTheory.GeometryOfNumbers.LLLReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LLLReduction.lean) · 51 public theorems · 17 definitions · 1,116 lines

Flags: 1 formalization caveat

Column-generated integer lattices in `ℝⁿ`, lower-triangular column Hermite normal form via reversal conjugation of `TauCeti`'s upper-triangular Hermite normal form, Gram–Schmidt orthogonalization in real inner product spaces, size-, Lovász-, and Siegel-reduced lattice bases, unconditional existence of Lovász- and Siegel-reduced integer bases via the LLL potential decrease, the `2^(d-1)` shortest-vector approximation bound, and concrete separation and sharpness witnesses.

**Main declarations**

- **Column lattices**: `Matrix.colLattice`, `Matrix.mem_colLattice_iff`, `Matrix.mem_colLattice_iff_sum`, `Matrix.colLattice_mul_gl_eq`, `Matrix.colLattice_map_mul_gl_eq`.
- **Lower-triangular HNF**: `Matrix.IsLowerHermiteNormalForm`, `Matrix.isLowerHermiteNormalForm_iff_submatrix_rev`, `Matrix.IsLowerHermiteNormalForm.one`, `Matrix.IsLowerHermiteNormalForm.det_eq_prod_diag`, `Matrix.IsLowerHermiteNormalForm.det_pos`, `Matrix.IsLowerHermiteNormalForm.det_ne_zero`, `Matrix.IsLowerHermiteNormalForm.linearIndependent_cols`, `Matrix.rank_map_intCast_eq`, `Matrix.exists_lowerHermiteDecomposition_of_rank_eq`.
- **GSO and reduced bases**: `ZLattice.gsoVec`, `ZLattice.gsoMu`, `ZLattice.gsoVec_eq_sub_sum`, `ZLattice.eq_gsoVec_add_sum`, `ZLattice.gsoVec_orthogonal`, `ZLattice.gsoVec_ne_zero`, `ZLattice.gsoVec_norm_sq_pos`, `ZLattice.gsoMu_self`, `ZLattice.gsoMu_eq_zero_of_lt`, `ZLattice.gsoMu_zero_zero_gt_half`, `ZLattice.IsSizeReduced`, `ZLattice.IsLovaszReduced`, `ZLattice.IsSiegelReduced`, `ZLattice.IsLovaszReduced.isSiegelReduced`.
- **LLL existence and SVP bound**: `Matrix.colVec`, `Matrix.colVec_mul`, `Matrix.linearIndependent_colVec_mul_gl`, `Matrix.exists_gl_isSizeReduced_gsoVec_eq`, `ZLattice.gsoVec_swap_left`, `ZLattice.gsoVec_swap_norm_sq_left`, `ZLattice.gsoVec_swap_prod_norm_sq`, `Matrix.gramPrefix`, `Matrix.det_gramPrefix_eq_prod_gsoVec_norm_sq`, `Matrix.lllPotential`, `Matrix.lllPotential_pos`, `Matrix.exists_gl_isLovaszReduced`, `Matrix.exists_gl_isSiegelReduced`, `ZLattice.IsSiegelReduced.first_norm_sq_le`.
- **Witnesses**: `Matrix.lowerHnfWitness`, `Matrix.nonLowerHnfWitness`, `Matrix.diagTwoOneMatrix`, `Matrix.upperShearMatrix`, `Matrix.prematureReturnMatrix`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lenstra, Jr. & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*


### General-Parameter LLL All-Minima Bounds and Unconditional Reduced Lattice Bases

`PaperLib.NumberTheory.GeometryOfNumbers.LLLSuccessiveMinima` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LLLSuccessiveMinima.lean) · 9 public theorems · 0 definitions · 471 lines

All-minima approximation bounds for Lovász-reduced lattice bases with arbitrary parameter `δ ∈ (1/4, 1]` (Lenstra–Lenstra–Lovász 1982, Proposition 1.12), monotone norm-sorting preservation, and unconditional existence of `δ`-Lovász-reduced `ℤ`-bases achieving the `α(δ)^((d-1)/2)` all-minima bound for integer matrices and full discrete integer lattices in `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- **Approximation base identity**: `ZLattice.lovaszApproxBase_eq_inv_sub_quarter`, `ZLattice.four_thirds_le_lovaszApproxBase`.
- **GSO-to-basis and all-minima bounds**: `ZLattice.IsLovaszReduced.norm_sq_le_pow_mul_gsoVec_norm_sq`, `ZLattice.IsLovaszReduced.norm_sq_le_pow_mul_max_norm_sq`, `ZLattice.IsLovaszReduced.norm_le_rpow_mul_max_norm`.
- **Euclidean successive-minima bounds**: `ZLattice.IsLovaszReduced.norm_le_rpow_mul_successiveMin`, `ZLattice.IsLovaszReduced.norm_comp_le_rpow_mul_successiveMin_of_monotone`.
- **Unconditional LLL all-minima existence**: `Matrix.exists_gl_isLovaszReduced_all_minima`, `ZLattice.exists_basis_isLovaszReduced_norm_le_successiveMin`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lenstra, Jr. & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*


### Unimodular Matrix Lattices, Bounded Bases, and Mahler's Compactness Theorem

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeCompactness.lean) · 14 public theorems · 1 definitions · 569 lines

This module develops the unimodular integer group action on Euclidean column lattices and proves Mahler's compactness theorem for sequences of invertible real matrices (both primal and dual variants), together with a concrete hyperbolic non-compactness witness showing sharpness of the uniform shortest-vector lower bound.

**Main declarations**

- **Unimodular group action and dual lattice**: `Matrix.euclideanColLattice_mul_unimodular`, `Matrix.abs_det_unimodular`, `Matrix.abs_det_mul_unimodular`, `Matrix.glIntTransposeInv`, `Matrix.glIntTransposeInv_val`, `Matrix.coe_glIntTransposeInv`, `Matrix.euclideanColLattice_inv_transpose_eq_dual`.
- **Bounded lattice basis criterion**: `Matrix.exists_unimodular_mul_col_norm_le`, `Matrix.exists_unimodular_mul_entry_abs_le`.
- **Mahler compactness and dual variant**: `Matrix.mahler_compactness`, `Matrix.continuousAt_inv_of_det_ne_zero`, `Matrix.mahler_compactness_dual`.
- **Sharpness witness**: `Matrix.det_diagonal_inv_succ`, `Matrix.exists_nonzero_int_norm_mulVec_diagonal_inv_succ`, `Matrix.not_tendsto_diagonal_inv_succ_mul_unimodular`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Mahler 1946](https://doi.org/10.1098/rspa.1946.0072), *On lattice points in n-dimensional star bodies I. Existence theorems*


### Lattice-Point Counting, Doubling, and Successive-Minima Sandwich Bounds

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeCounting.lean) · 11 public theorems · 0 definitions · 964 lines

General lattice-point counting estimates for discrete `ℤ`-submodules and full `ℤ`-lattices in finite-dimensional real normed spaces, generalizing Henk's Lemma 2.1 (lattice doubling for origin-symmetric convex sets) and Henk's Theorem 1.5 (two-sided lattice-point count in dilates of an origin-symmetric convex body in terms of successive minima), together with sup-norm box specializations on `ι → ℝ` and concrete sharpness witnesses.

**Main declarations**

- `ConvexBody.zero_mem_interior_closedBall_of_pos`, `ConvexBody.neg_mem_closedBall`: origin-interior and symmetry lemmas for `ConvexBody.closedBall` in a general finite-dimensional real normed space.
- `ZLattice.ncard_smul_inter_le_of_convex_symm`, `ZLattice.ncard_smul_inter_le_of_convexBody`: Henk's lattice-point doubling inequality `((L : Set E) ∩ C • K).ncard ≤ (Nat.ceil (2 * C)) ^ finrank ℝ E * ((L : Set E) ∩ K).ncard`.
- `ZLattice.prod_max_one_div_successiveMin_le_ncard_smul_inter`: Henk's lower bound on lattice points in `R • K` via `∏ i, max 1 (R / successiveMin L K i)`.
- `ZLattice.ncard_smul_inter_le_prod_max_one_div_successiveMin`: Henk's upper bound on lattice points in `R • K` via `∏ i, max 1 (R / successiveMin L K i)`.
- `ZLattice.ncard_inter_closedBall_bounds`, `ZLattice.ncard_inter_pi_Icc_bounds`: closed-ball and sup-norm box `[-R, R]^ι` specializations.
- `ZLattice.ncard_stdPiLattice2_inter_pi_Icc`, `ZLattice.exists_not_ncard_smul_inter_le_without_symm`, `ZLattice.exists_not_ncard_smul_inter_le_without_convex`: positive `ℤ²` count and sharpness witnesses showing necessity of origin-symmetry and convexity in lattice doubling.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Betke, Henk & Wills 1993](https://doi.org/10.1007/bf02189316), *Successive-minima-type inequalities*


### Gram–Schmidt Projections, Cylinder Pruning, Coset Enumeration, and Spherical Projection Laws

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeEnumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeEnumeration.lean) · 60 public theorems · 8 definitions · 955 lines

Orthogonal projections onto Gram–Schmidt prefix complements in real inner product spaces, downward Pythagorean residual recurrences for closest-vector and shortest-vector lattice enumeration, unconditional finiteness of cylinder-pruned enumeration sets, half-up nearest-integer rounding and the Schnorr–Euchner zig-zag enumeration bijection, exact characterization of first-vector (`b₀`) coset minimizers (both away from and at half-integer ties), and the exact Beta distribution, mean, and variance of squared subspace projections of uniform unit-sphere vectors.

**Main declarations**

- **Gram–Schmidt prefix subspaces and projections**: `ZLattice.prefixSubmodule`, `ZLattice.instFiniteDimensionalPrefixSubmodule`, `ZLattice.prefixSubmodule_eq_span_gsoVec`, `ZLattice.projOrthoCompl`, `ZLattice.projOrthoCompl_zero`, `ZLattice.projOrthoCompl_eq_zero_of_mem_prefixSubmodule`, `ZLattice.projOrthoCompl_idempotent`, `ZLattice.inner_projOrthoCompl_eq_zero_of_lt`, `ZLattice.norm_projOrthoCompl_le`, `ZLattice.norm_projOrthoCompl_le_of_le`.
- **Enumeration centers and downward residual recurrence**: `ZLattice.enumCenter`, `ZLattice.enumResidualSq`, `ZLattice.projOrthoCompl_sub_eq_add_succ`, `ZLattice.enumResidualSq_eq_add_sq_mul`, `ZLattice.enumResidualSq_zero`, `ZLattice.enumResidualSq_self`, `ZLattice.enumResidualSq_self_eq_zero_of_mem_span`, `ZLattice.norm_sub_sq_eq_norm_projOrthoCompl_sq_add_sum`.
- **Cylinder pruning and finiteness**: `ZLattice.cylinderPruningSet`, `ZLattice.mem_cylinderPruningSet_iff`, `ZLattice.mem_cylinderPruningSet_iff_enumResidualSq_le`, `ZLattice.abs_sub_enumCenter_le_of_mem_cylinderPruningSet`, `ZLattice.finite_cylinderPruningSet`.
- **Half-up rounding and Schnorr–Euchner zig-zag bijection**: `ZLattice.roundHalfUp`, `ZLattice.abs_sub_roundHalfUp_le_half`, `ZLattice.eq_roundHalfUp_iff`, `ZLattice.schnorrEuchnerZigZag`, `ZLattice.schnorrEuchnerZigZag_zero`, `ZLattice.schnorrEuchnerZigZag_dist_mono`.
- **First-vector coset minimization**: `ZLattice.forall_norm_sub_le_add_smul_first_iff`, `ZLattice.forall_norm_sub_le_add_smul_first_iff_eq_roundHalfUp`, `ZLattice.norm_sub_lt_add_smul_first_of_eq_roundHalfUp`, `ZLattice.forall_norm_sub_le_add_smul_first_iff_eq_or_eq_add_one`.
- **Uniform-sphere subspace projection Beta law, mean, and variance**: `ProbabilityTheory.map_norm_starProjection_sq_uniformSphereMeasure`, `ProbabilityTheory.integral_norm_starProjection_sq_uniformSphereMeasure`, `ProbabilityTheory.variance_norm_starProjection_sq_uniformSphereMeasure`, `ProbabilityTheory.map_norm_starProjection_sq_uniformSphereMeasure_euclidean`, `ProbabilityTheory.map_norm_orthogonalProjectionOnto_sq_uniformSphereMeasure_euclidean`, `ProbabilityTheory.integral_norm_starProjection_sq_uniformSphereMeasure_euclidean`, `ProbabilityTheory.variance_norm_starProjection_sq_uniformSphereMeasure_euclidean`, `ProbabilityTheory.HasLaw.norm_starProjection_sq_uniformSphereMeasure`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Schnorr & Euchner 1994](https://doi.org/10.1007/bf01581144), *Lattice basis reduction: Improved practical algorithms and solving subset sum problems*; [Babai 1986](https://doi.org/10.1007/bf02579403), *On Lovász' lattice reduction and the nearest lattice point problem*


### Planar Lattice Sails, Cone Support, and Karpenkov's Continuant Reconstruction

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeSail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeSail.lean) · 29 public theorems · 4 definitions · 1,021 lines

Theory of planar integer broken lines, Lattice Length–Sine (LLS) sequences, positively oriented sail broken lines, convex-hull cone support, and Karpenkov's coordinate reconstruction and `SL(2, ℤ)`-uniqueness via Euler continuants.

**Main declarations**

- **Broken lines and LLS sequences**: `ZLattice.IsBrokenLineLLS`, `ZLattice.isBrokenLineLLS_def`, `ZLattice.isBrokenLineLLS_iff`, `ZLattice.IsBrokenLineLLS.even_getElem`, `ZLattice.IsBrokenLineLLS.odd_getElem`, `ZLattice.IsBrokenLineLLS.unique`, `ZLattice.isBrokenLineLLS_map_affineEquiv`, `ZLattice.isBrokenLineLLS_map_gl`, `ZLattice.isBrokenLineLLS_reverse`, `ZLattice.IsBrokenLineLLS.edge_ne_of_pos`.
- **Sail broken lines and unimodular invariance**: `ZLattice.IsSailBrokenLine`, `ZLattice.isSailBrokenLine_def`, `ZLattice.isSailBrokenLine_iff`, `ZLattice.isSailBrokenLine_map_gl_of_det_eq_one`, `ZLattice.isSailBrokenLine_reverse_map_gl_of_det_eq_neg_one`, `ZLattice.IsSailBrokenLine.edge_ne_of_three_le`, `ZLattice.IsSailBrokenLine.vecDet_primitiveDir_eq_one`, `ZLattice.IsSailBrokenLine.primitiveDir_succ_eq`, `ZLattice.IsSailBrokenLine.one_le_vecDet_vertex_primitiveDir`, `ZLattice.isSailBrokenLine_cone_support`.
- **Canonical sail vertices and Karpenkov's reconstruction**: `ZLattice.canonicalSailVertices`, `ZLattice.canonicalSailVertices_def`, `ZLattice.canonicalSailVertices_length`, `ZLattice.canonicalSailVertices_head`, `ZLattice.canonicalSailVertices_getElem_succ`, `ZLattice.canonicalSailVertices_getLast`, `ZLattice.isSailBrokenLine_canonicalSailVertices`, `ZLattice.isBrokenLineLLS_canonicalSailVertices`, `ZLattice.existsUnique_gl_map_eq_canonicalSailVertices`, `ZLattice.exists_gl_map_eq_canonicalSailVertices`.
- **Domain-authentic witnesses**: `ZLattice.canonicalSailVertices_two_one_three_witness`, `ZLattice.exists_and_not_isSailBrokenLine_witness`.

**Sources**: [Karpenkov 2013](https://doi.org/10.1007/978-3-642-39368-6), *Geometry of Continued Fractions*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Multivariate Positive-Definite Theta Reciprocity and Lattice Gaussian Theta Bounds

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeTheta.lean) · 42 public theorems · 5 definitions · 1,320 lines

Multivariate Bellman–Sherman theta reciprocity for positive-definite real symmetric matrices via Schur-complement completion of the square and one-dimensional Gaussian Poisson summation, together with canonical `ℤ`-lattice Gaussian theta series, superlattice coset decompositions, and the Banaszczyk–Aharonov–Regev shifted theta inequalities, proved under standard Lean axioms.

**Main declarations**

- **Positive-definite matrix theta series and Euclidean bridges**: `Matrix.dotProduct_mulVec_eq_inner_toEuclideanLin`, `Matrix.sum_mul_intCast_eq_inner_toLp`, `Matrix.posDefTheta`, `Matrix.posDefTheta_def`, `Matrix.posDefThetaShift`, `Matrix.posDefThetaShift_def`, `Matrix.posDefThetaChar`, `Matrix.posDefThetaChar_def`, `Matrix.posDefThetaShift_zero`, `Matrix.posDefThetaChar_zero`, `Matrix.posDefThetaShift_neg`, `Matrix.posDefThetaChar_neg`, `Matrix.posDefThetaChar_im`, `Matrix.posDefThetaChar_eq_ofReal_re`.
- **Coercivity, summability, and strict positivity**: `Matrix.PosDef.exists_pos_forall_le_dotProduct_mulVec`, `Matrix.PosDef.summable_posDefThetaShift`, `Matrix.PosDef.summable_posDefTheta`, `Matrix.PosDef.summable_posDefThetaChar`, `Matrix.PosDef.posDefThetaShift_pos`, `Matrix.PosDef.one_le_posDefTheta`, `Matrix.PosDef.posDefTheta_pos`, `Matrix.PosDef.re_posDefThetaChar_le_posDefTheta`.
- **Multivariate Bellman–Sherman theta reciprocity**: `Matrix.ofReal_posDefThetaShift_pi_eq_inv_sqrt_det_mul_posDefThetaChar`, `Matrix.posDefThetaShift_pi_eq_inv_sqrt_det_mul_posDefThetaChar`, `Matrix.posDefThetaShift_eq_pi_pow_div_sqrt_det_mul_posDefThetaChar`, `Matrix.posDefThetaShift_eq_pi_pow_div_sqrt_det_mul_re_posDefThetaChar`, `Matrix.posDefTheta_eq_pi_pow_div_sqrt_det_mul_posDefTheta`, `Matrix.PosDef.re_posDefThetaChar_pos`, `Matrix.PosDef.posDefThetaShift_le_posDefTheta`.
- **Euclidean `ℤ`-lattice Gaussian theta series, coset decomposition, and shifted bounds**: `ZLattice.shiftedTheta`, `ZLattice.shiftedTheta_def`, `ZLattice.shiftedTheta_neg`, `ZLattice.shiftedTheta_add_mem`, `ZLattice.shiftedTheta_sub_mem`, `ZLattice.summable_shiftedTheta`, `ZLattice.one_le_shiftedTheta_zero`, `ZLattice.shiftedTheta_pos`, `ZLattice.shiftedTheta_eq_posDefThetaShift_gram`, `ZLattice.relIndex_pos_of_le`, `ZLattice.finite_quotient_subgroupOf`, `ZLattice.shiftedTheta_eq_sum_coset_rep`, `ZLattice.shiftedTheta_eq_sum_quotient_out`, `ZLattice.shiftedTheta_le_zero`, `ZLattice.shiftedTheta_le_covolume_div_covolume_mul_zero`, `ZLattice.exists_norm_sub_eq_infDist`, `ZLattice.shiftedTheta_zero_le_mul_exp_infDist_sq`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*


### Planar Lattice Trigonometry: Determinants, Integer Lengths, and Integer Sines

`PaperLib.NumberTheory.GeometryOfNumbers.LatticeTrigonometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LatticeTrigonometry.lean) · 81 public theorems · 10 definitions · 914 lines

Flags: 2 formalization caveats

Foundational planar lattice trigonometry over `Fin 2 → ℤ`: planar determinants, integer segment lengths, primitive lattice vectors and primitive ray directions, exact lattice-point counts on closed and open integer segments, rational angles, integer sines, and integer congruences.

**Main declarations**

- **Planar determinant**: `ZLattice.vecDet`, `ZLattice.vecDet_def`, `ZLattice.vecDet_eq_det_ofCols`, `ZLattice.vecDet_mulVec`, `ZLattice.abs_vecDet_mulVec_gl`, `ZLattice.vecDet_smul_eq`.
- **Integer segment length and lattice-point counts**: `ZLattice.intLength`, `ZLattice.intLength_def`, `ZLattice.intLength_affineEquiv`, `ZLattice.intLength_mulVec_gl`, `ZLattice.closedSegmentInt`, `ZLattice.openSegmentInt`, `ZLattice.closedSegmentInt_eq_image_range`, `ZLattice.openSegmentInt_eq_image_Ico`, `ZLattice.ncard_closedSegment_int_eq_intLength_add_one`, `ZLattice.card_openSegment_int_eq_intLength_sub_one`.
- **Primitive lattice vectors and ray directions**: `ZLattice.IsPrimitiveVec`, `ZLattice.IsPrimitiveVec.exists_bezout`, `ZLattice.isPrimitiveVec_iff_exists_gl`, `ZLattice.IsPrimitiveVec.mulVec_gl`, `ZLattice.primitiveDir`, `ZLattice.intLength_smul_primitiveDir`, `ZLattice.sub_eq_intLength_smul_primitiveDir`, `ZLattice.isPrimitiveVec_primitiveDir`, `ZLattice.primitiveDir_smul_pos`, `ZLattice.primitiveDir_linearEquiv`, `ZLattice.primitiveDir_mulVec_gl`.
- **Rational angles, integer sines, and integer congruences**: `ZLattice.IsRationalAngle`, `ZLattice.intSine`, `ZLattice.intLength_mul_intLength_dvd_abs_vecDet`, `ZLattice.intSine_eq_abs_vecDet_primitiveDir`, `ZLattice.intSine_affineEquiv`, `ZLattice.intSine_mulVec_gl`, `ZLattice.IsIntCongruent`, `ZLattice.IsIntCongruentAngle`, `ZLattice.IsIntCongruentAngle.intSine_eq`.
- **Domain-authentic witnesses**: `ZLattice.intLength_and_intSine_witness`, `ZLattice.exists_and_not_isPrimitiveVec_witness`, `ZLattice.exists_and_not_isRationalAngle_witness`, `ZLattice.exists_and_not_isIntCongruent_witness`, `ZLattice.exists_and_not_isIntCongruentAngle_witness`.

**Sources**: [Karpenkov 2013](https://doi.org/10.1007/978-3-642-39368-6), *Geometry of Continued Fractions*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Explicit-Constant Lipschitz-Boundary Lattice-Point Counting

`PaperLib.NumberTheory.GeometryOfNumbers.LipschitzLatticeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/LipschitzLatticeCount.lean) · 21 public theorems · 3 definitions · 929 lines

Let `D ≥ 2` and let `Λ` be a full discrete `ℤ`-lattice in `EuclideanSpace ℝ (Fin D)` with shortest nonzero vector length `λ₁ = ZLattice.shortestVectorNorm hD Λ`. For any bounded subset `S ⊆ EuclideanSpace ℝ (Fin D)` whose topological frontier `frontier S` belongs to the explicit Lipschitz class `ZLattice.IsLipschitzClass D M L (frontier S)`, the lattice-point count `#(S ∩ Λ)` approximates `volume.real S / covolume Λ volume` with explicit quantitative error in terms of `D`, `M`, and `L / λ₁`.

**Main declarations**

- **Unit cube and explicit Lipschitz class**: `ZLattice.unitCube`, `ZLattice.unitCube_def`, `ZLattice.mem_unitCube_iff`, `ZLattice.isCompact_unitCube`, `ZLattice.IsLipschitzClass`, `ZLattice.isLipschitzClass_def`, `ZLattice.isLipschitzClass_iff`, `ZLattice.IsLipschitzClass.mono_subset`, `ZLattice.IsLipschitzClass.mono_const`, `ZLattice.IsLipschitzClass.smul`, `ZLattice.IsLipschitzClass.union`, `ZLattice.IsLipschitzClass.isLipschitzParametrizable`, `ZLattice.IsLipschitzClass.volume_eq_zero`, `ZLattice.IsLipschitzClass.nullMeasurableSet_of_frontier`.
- **Shortest nonzero lattice vector length**: `ZLattice.shortestVectorNorm`, `ZLattice.shortestVectorNorm_def`, `ZLattice.shortestVectorNorm_pos`, `ZLattice.shortestVectorNorm_le_norm`, `ZLattice.exists_mem_norm_eq_shortestVectorNorm`, `ZLattice.shortestVectorNorm_eq_sInf`.
- **Explicit Widmer lattice-point counting bounds**: `ZLattice.abs_ncard_inter_sub_volume_div_covolume_le_add_one`, `ZLattice.abs_ncard_inter_sub_volume_div_covolume_le_of_subset_closedBall`, `ZLattice.abs_ncard_inter_sub_volume_div_covolume_le_of_zero_notMem`.
- **Sharpness counterexample**: `ZLattice.exists_counterexample_without_radius_L`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*


### Auerbach Bases, Polar Volume Products, and Mahler's Transference Theorems

`PaperLib.NumberTheory.GeometryOfNumbers.MahlerTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/MahlerTransference.lean) · 52 public theorems · 4 definitions · 955 lines

This module develops the polar convex-body and dual-lattice geometry of numbers on finite-dimensional real inner product spaces, building on `PaperLib.Geometry.Convex.Polar`, `TauCeti.Algebra.Module.ZLattice.Dual`, `TauCeti.Algebra.Module.ZLattice.Covolume`, `TauCeti.Algebra.Module.ZLattice.SuccessiveMinima`, and `TauCeti.NumberTheory.GeometryOfNumbers.MinkowskiSecond`:

- **Polar gauge Cauchy–Schwarz and Mahler volume (`ConvexBody.mahlerVolume`)**: polar gauge bounds $\langle x, y \rangle \le g_K(x) \, g_{K^\circ}(y)$ and $|\langle x, y \rangle| \le g_K(x) \, g_{K^\circ}(y)$, symmetry of $K^\circ$, and $\mathcal{M}(K) = \mathrm{vol}(K) \, \mathrm{vol}(K^\circ)$ with positivity and bipolar/homothety/isometric invariance.
- **Auerbach's biorthogonal basis theorem (`ConvexBody.exists_polar_auerbach_basis`)**: dual $\mathbb{R}$-bases $u, v$ with $\langle v_i, u_j \rangle = \delta_{ij}$, $u_i \in K$, and $\pm v_i \in K^\circ$ for any convex body $K$ with $0 \in \mathrm{int}(K)$.
- **Blaschke–Santaló–Mahler volume bounds and transference**: $1 \le \lambda_i(L, K) \, \lambda_j(L^\vee, K^\circ)$ for $\dim_{\mathbb{R}} E \le i + j + 1$, $4^n / (n!)^2 \le \mathcal{M}(K) \le 4^n$, and $1 \le \lambda_i(L, K) \, \lambda_{n - 1 - i}(L^\vee, K^\circ) \le (n!)^2$.
- **Cube–cross-polytope sharpness (`ConvexBody.euclideanUnitCube`, `ConvexBody.euclideanUnitCrosspolytope`)**: $Q_n^\circ = C_n$, $\mathcal{M}(Q_n) = 4^n / n!$, and $\lambda_i(\mathbb{Z}^n, Q_n) \, \lambda_{n - 1 - i}((\mathbb{Z}^n)^\vee, C_n) = 1$.

**Main declarations**

- `ConvexBody.mahlerVolume`: Mahler polar volume product $\mathrm{vol}(K) \, \mathrm{vol}(K^\circ)$.
- `ConvexBody.inner_le_gauge_mul_gauge_polarBody`, `ConvexBody.neg_mem_polarBody`, `ConvexBody.abs_inner_le_gauge_mul_gauge_polarBody`: polar gauge Cauchy–Schwarz inequalities.
- `ConvexBody.mahlerVolume_pos`, `ConvexBody.mahlerVolume_polarBody`, `ConvexBody.mahlerVolume_smul`, `ConvexBody.mahlerVolume_map_linearIsometryEquiv`: Mahler volume positivity and invariance.
- `ConvexBody.exists_polar_auerbach_basis`: Auerbach's biorthogonal basis theorem for convex bodies.
- `ZLattice.one_le_successiveMin_mul_successiveMin_dual_of_finrank_le`, `ZLattice.one_le_successiveMin_mul_successiveMin_dual_rev`, `ZLattice.one_le_prod_successiveMin_mul_prod_successiveMin_dual`: Mahler's lower transference.
- `ConvexBody.four_pow_div_factorial_sq_le_mahlerVolume`, `ConvexBody.mahlerVolume_le_four_pow`, `ConvexBody.mahlerVolume_bounds`: universal Blaschke–Santaló–Mahler volume bounds.
- `ZLattice.prod_successiveMin_mul_prod_successiveMin_dual_le_factorial_sq`, `ZLattice.successiveMin_mul_successiveMin_dual_rev_le_factorial_sq`, `ZLattice.mahler_transference_bounds`: Mahler's upper and two-sided transference theorems.
- `ConvexBody.euclideanUnitCube`, `ConvexBody.euclideanUnitCrosspolytope`, `ConvexBody.polarBody_euclideanUnitCube`, `ConvexBody.mahlerVolume_euclideanUnitCube`, `ZLattice.successiveMin_mul_successiveMin_dual_rev_euclideanUnitCube`: cube–cross-polytope polarity, Mahler volume, and lower transference sharpness.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*


### Selling's Determinant Cut Inequality and Makai's Three-Dimensional Ball Bound

`PaperLib.NumberTheory.GeometryOfNumbers.MakaiBallDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/MakaiBallDensity.lean) · 14 public theorems · 8 definitions · 748 lines

Selling's $16$-spanning-tree determinant lower bound under the seven vertex and matching cut inequalities on $K_4$, the squared-covolume formula $\mathrm{covol}(L)^2 = D(\rho)$ for a $3$-dimensional lattice superbase, Makai's 1978 lower bound $\frac{\pi}{6\sqrt{2}}$ for the lattice translate density of any non-separable lattice of closed unit balls in a $3$-dimensional real inner product space, explicit constructions of the unit-normalized face-centered cubic (FCC) lattice $M_0$ (covolume $1 / \sqrt{2}$) and the $\sqrt{2}$-scaled body-centered cubic (BCC) lattice $L_{\mathrm{BCC}} = 2 M_0^\vee$ (covolume $8\sqrt{2}$), and the exact sharp minimal non-separable density $d_{3,2}(\overline{B}(0, 1)) = \frac{\pi}{6\sqrt{2}}$ in $\mathbb{R}^3$.

**Main declarations**

- **Selling's determinant cut inequality**: `ZLattice.one_half_le_sellingDet_of_cuts`.
- **Three-dimensional superbase covolume bridge**: `ZLattice.IsSuperbase.linearIndependent`, `ZLattice.IsSuperbase.covolume_sq_eq_sellingDet`.
- **Makai's three-dimensional ball lower bound**: `ZLattice.pi_div_six_sqrt_two_le_latticeTranslateDensity_closedBall`.
- **FCC and BCC extremal lattices and sharp equality**: `ZLattice.fccLattice`, `ZLattice.fccLattice_def`, `ZLattice.instDiscreteTopologyFccLattice`, `ZLattice.instIsZLatticeFccLattice`, `ZLattice.bccLattice`, `ZLattice.bccLattice_def`, `ZLattice.instDiscreteTopologyBccLattice`, `ZLattice.instIsZLatticeBccLattice`, `ZLattice.isObtuseSuperbase_bccLattice`, `ZLattice.bccLattice_eq_two_smul_dual_fccLattice`, `ZLattice.dual_bccLattice`, `ZLattice.covolume_fccLattice`, `ZLattice.covolume_bccLattice`, `ZLattice.isNonSeparable_bccLattice_closedBall`, `ZLattice.latticeTranslateDensity_bccLattice_closedBall`, `ZLattice.minNonSeparableDensity_closedBall_three`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1992](https://doi.org/10.1098/rspa.1992.0004), *Low-dimensional lattices. VI. Voronoi reduction of three-dimensional lattices*; [Kannan & Lovász 1988](https://doi.org/10.2307/1971436), *Covering Minima and Lattice-Point-Free Convex Bodies*


### Minkowski-Reduced Lattice Bases, Greedy Existence, and Mahler's Successive-Minima Bounds

`PaperLib.NumberTheory.GeometryOfNumbers.MinkowskiBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/MinkowskiBasis.lean) · 37 public theorems · 10 definitions · 1,200 lines

Theory of Minkowski-reduced `ℤ`-bases of discrete `ℤ`-submodules and full `ℤ`-lattices in normed spaces: coprime-tail norm minimality, equivalence with greedy prefix-preserving basis-extension minimality via unimodular integer column completion, greedy existence on every finite-rank discrete lattice, Mahler's `(3 / 2)^i` successive-minima inequality, Euclidean covolume product and individual basis-vector bounds, and concrete positive and negative planar witnesses on `ℤ²`.

**Main declarations**

- **Minkowski-reduced basis predicate and basis-extension equivalence**: `ZLattice.IsMinkowskiBasis`, `ZLattice.isMinkowskiBasis_def`, `ZLattice.isMinkowskiBasis_iff`, `ZLattice.IsMinkowskiBasis.norm_le_of_gcd_repr_eq_one`, `ZLattice.exists_basis_extend_iff_gcd_eq_one`, `ZLattice.isMinkowskiBasis_iff_forall_basis_extend`.
- **Basic properties and isometric invariance**: `ZLattice.coe_basis_ne_zero`, `ZLattice.norm_coe_basis_pos`, `ZLattice.IsMinkowskiBasis.norm_mono`, `ZLattice.IsMinkowskiBasis.norm_zero_le_of_mem`, `ZLattice.isMinkowskiBasis_reindex_finCongr`, `ZLattice.isMinkowskiBasis_map_linearIsometry_iff`, `ZLattice.IsMinkowskiBasis.map_linearIsometry`, `ZLattice.isMinkowskiBasis_comap_linearIsometryEquiv_iff`.
- **Greedy existence of Minkowski-reduced bases**: `ZLattice.exists_isMinkowskiBasis_of_basis`, `ZLattice.exists_isMinkowskiBasis`, `ZLattice.exists_isMinkowskiBasis_of_discrete`.
- **Mahler's successive-minima bounds and Euclidean covolume inequalities**: `ZLattice.IsMinkowskiBasis.norm_zero_eq_successiveMin_closedBall`, `ZLattice.IsMinkowskiBasis.norm_le_max_mul_successiveMin_closedBall`, `ZLattice.IsMinkowskiBasis.norm_le_three_halves_pow_mul_successiveMin_closedBall`, `ZLattice.IsMinkowskiBasis.norm_zero_eq_successiveMin`, `ZLattice.IsMinkowskiBasis.norm_le_max_mul_successiveMin`, `ZLattice.IsMinkowskiBasis.norm_le_three_halves_pow_mul_successiveMin`, `ZLattice.IsMinkowskiBasis.prod_norm_le_mul_covolume`, `ZLattice.IsMinkowskiBasis.norm_le_mul_covolume_of_forall_le_norm`.
- **Standard Euclidean and planar shear witnesses**: `ZLattice.stdEuclideanBasis`, `ZLattice.stdEuclideanBasis_def`, `ZLattice.coe_stdEuclideanBasis_apply`, `ZLattice.stdPlanarBasis`, `ZLattice.isMinkowskiBasis_stdEuclideanBasis`, `ZLattice.isMinkowskiBasis_stdPlanarBasis`, `ZLattice.planarShearEquiv`, `ZLattice.planarShearEquiv_def`, `ZLattice.planarShearEquiv_apply`, `ZLattice.planarShearEquiv_symm_apply`, `ZLattice.planarShearBasis`, `ZLattice.planarShearBasis_def`, `ZLattice.coe_planarShearBasis_zero`, `ZLattice.coe_planarShearBasis_one`, `ZLattice.not_isMinkowskiBasis_planarShearBasis`, `ZLattice.exists_isMinkowskiBasis_stdPlanarLattice`, `ZLattice.exists_not_isMinkowskiBasis_stdPlanarLattice`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Lenstra, Jr. & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*


### Non-Separable Lattices and Lattice Width

`PaperLib.NumberTheory.GeometryOfNumbers.NonSeparableLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/NonSeparableLattice.lean) · 46 public theorems · 6 definitions · 830 lines

Flags: 2 formalization caveats

Let $E$ be a finite-dimensional real inner product space of dimension $n = \dim_{\mathbb{R}} E$ with Lebesgue measure $\mathrm{vol}$. Given a full discrete lattice $L \subseteq E$ (with covolume $\mathrm{covol}(L)$ and dual lattice $L^\vee = \{ y \in E : \forall x \in L,\; \langle y, x \rangle \in \mathbb{Z} \}$) and a convex body $K \subseteq E$, the lattice of translates $L + K$ is *non-separable* if no affine hyperplane in $E$ avoids all translates $x + K$ ($x \in L$). This module develops the duality between non-separability and lattice width, proves Makai's 1974 criterion ($L + K$ is non-separable if and only if $\omega(K, L) \ge 1$), and establishes linear and translation invariance of the minimal non-separable density $d_{n, n-1}(K)$.

**Main declarations**

- **Core definitions**: `ZLattice.IsNonSeparable`, `ZLattice.isNonSeparable_def`, `ZLattice.isNonSeparable_iff`, `ZLattice.isNonSeparable_iff_affineSubspace`, `ZLattice.latticeTranslateDensity`, `ZLattice.latticeTranslateDensity_def`, `ZLattice.minNonSeparableDensity`, `ZLattice.minNonSeparableDensity_def`, `ZLattice.directionalWidth`, `ZLattice.directionalWidth_def`, `ZLattice.latticeWidth`, `ZLattice.latticeWidth_def`, `ZLattice.intLatticeWidth`, `ZLattice.intLatticeWidth_def`, `ZLattice.intLatticeWidth_eq_latticeWidth`.
- **Scaling and symmetrization**: `ZLattice.directionalWidth_smul_of_pos`, `ZLattice.latticeWidth_smul_of_pos`, `ZLattice.intLatticeWidth_smul_of_pos`, `ZLattice.directionalWidth_half_sub_self`, `ZLattice.latticeWidth_half_sub_self`, `ZLattice.directionalWidth_closedBall_zero_one`.
- **Makai's 1974 non-separability criterion**: `ZLattice.exists_ne_zero_mem_dual`, `ZLattice.exists_latticeWidth_eq_directionalWidth`, `ZLattice.latticeWidth_pos`, `ZLattice.isNonSeparable_iff_one_le_latticeWidth`, `ZLattice.isNonSeparable_stdEuclideanLattice_iff_one_le_intLatticeWidth`, `ZLattice.isNonSeparable_half_sub_self_iff`, `ZLattice.exists_isNonSeparable`, `ZLattice.minNonSeparableDensity_nonneg`, `ZLattice.isNonSeparable_comap_continuousLinearEquiv`, `ZLattice.latticeTranslateDensity_comap_continuousLinearEquiv`, `ZLattice.minNonSeparableDensity_image_continuousLinearEquiv`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Kannan & Lovász 1988](https://doi.org/10.2307/1971436), *Covering Minima and Lattice-Point-Free Convex Bodies*


### Orthant Simplices and Periodic Lattice-Point Density

`PaperLib.NumberTheory.GeometryOfNumbers.OrthantSimplexDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/OrthantSimplexDensity.lean) · 78 public theorems · 11 definitions · 953 lines

Euclidean volume, stars-and-bars lattice-point enumeration, and asymptotic density of coordinatewise periodic subsets of `ℕ` in dilated orthant simplices `P_x = {z ∈ ℝ_{\ge 0}^d | ∑ i, z i ≤ x}` for all `d : ℕ` (including `d = 0`) and `x : ℝ`.

**Main declarations**

- `MeasureTheory.orthantSimplex`, `MeasureTheory.volume_orthantSimplex`, `MeasureTheory.volume_real_orthantSimplex`, `MeasureTheory.orthantSimplex_one_eq_coordinateSimplex`.
- `MeasureTheory.orthantSimplexLattice`, `MeasureTheory.posOrthantSimplexLattice`, `MeasureTheory.card_orthantSimplexLattice_eq_choose`, `MeasureTheory.tendsto_card_orthantSimplexLattice_div_volume`, `MeasureTheory.tendsto_card_posOrthantSimplexLattice_div_card_orthantSimplexLattice`.
- `MeasureTheory.IsNatPeriodic`, `MeasureTheory.natPeriodCount`, `MeasureTheory.orthantBox`, `MeasureTheory.coordProdCount`, `MeasureTheory.innerBoxGrid`, `MeasureTheory.outerBoxGrid`, `MeasureTheory.innerBoxUnion`, `MeasureTheory.outerBoxUnion`.
- `MeasureTheory.tendsto_coordProdCount_orthantSimplex_div_volume`, `MeasureTheory.tendsto_coordProdCount_orthantSimplex_div_card`, `MeasureTheory.tendsto_card_posOrthantSimplexLattice_filter_div_card_pos`, and 1D corollaries on `Finset.Iic ⌊x⌋₊` and `Finset.Icc 1 ⌊x⌋₊`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*


### Closed Unit Balls, Gram–Schmidt Expansions, Babai Prefix Rounding, and Orthogonality Defect

`PaperLib.NumberTheory.GeometryOfNumbers.OrthogonalityDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/OrthogonalityDefect.lean) · 53 public theorems · 4 definitions · 856 lines

Flags: 1 formalization caveat

Coordinate-free Geometry of Numbers and Gram–Schmidt lattice basis infrastructure extending `PaperLib.NumberTheory.GeometryOfNumbers.EuclideanMinkowski` and `PaperLib.NumberTheory.GeometryOfNumbers.LLLReduction`:

- **Closed unit ball convex bodies and Euclidean successive minima**: `ConvexBody.closedUnitBall E` and `ZLattice.euclideanSuccessiveMin L i` in any finite-dimensional real normed space `E`, together with isometric lattice pushforwards `ZLattice.mapLinearIsometryEquiv e L` preserving discreteness, full-lattice structure, Euclidean successive minima, and inner-product covolume.
- **Partial Gram–Schmidt projections, squared-norm expansions, and Babai prefix rounding**: `ZLattice.gsoPartialVec`, unconditional squared-norm identities in the Gram–Schmidt basis over any real inner product space, and top-down Babai nearest-plane integer prefix rounding bounding the squared norm of a prefix-reduced basis vector by `‖bᵢ*‖² + (1 / 4) ∑_{j < i} ‖bⱼ*‖²`.
- **Squared orthogonality defect and Gram/covolume bridge**: `ZLattice.orthogonalityDefect` (defining the squared defect `∏ᵢ (‖bᵢ‖² / ‖bᵢ*‖²)`, the square of the textbook defect `∏ᵢ (‖bᵢ‖ / ‖bᵢ*‖)`), positivity and Hadamard lower bound `1 ≤ orthogonalityDefect b` for linearly independent families, exact Gram determinant identity `∏ᵢ ‖bᵢ*‖² = det(gram ℝ b)` without linear independence hypotheses, covolume identities for `ℤ`-bases of full lattices, and planar orthonormal and sheared benchmarks.

**Main declarations**

- `ConvexBody.closedUnitBall` (re-exported from `TauCeti.Analysis.Convex.Body`), `ConvexBody.gauge_closedUnitBall`, `ConvexBody.closedUnitBall_euclideanSpace_eq`, `ConvexBody.map_closedUnitBall_linearIsometryEquiv`.
- `ZLattice.euclideanSuccessiveMin`, `ZLattice.exists_linearIndependent_norm_eq_euclideanSuccessiveMin`, `ZLattice.mem_span_image_Iio_of_norm_lt_euclideanSuccessiveMin`, `ZLattice.euclideanSuccessiveMin_le_iff`, `ZLattice.euclideanSuccessiveMin_zero_le_norm`, `ZLattice.euclideanSuccessiveMin_euclideanSpace_eq`.
- `ZLattice.mapLinearIsometryEquiv`, `ZLattice.discreteTopology_mapLinearIsometryEquiv`, `ZLattice.isZLattice_mapLinearIsometryEquiv`, `ZLattice.euclideanSuccessiveMin_mapLinearIsometryEquiv`, `ZLattice.covolume_mapLinearIsometryEquiv`.
- `ZLattice.gsoPartialVec`, `ZLattice.gsoVec_norm_sq_le_norm_sq`, `ZLattice.norm_sq_sum_smul_eq_sum_gsoVec`, `ZLattice.norm_sq_sum_zsmul_eq_sum_gsoVec`, `ZLattice.norm_sq_sum_Iic_zsmul_eq_sum_gsoVec`, `ZLattice.exists_int_prefix_gso_coeff_abs_le_half`.
- `ZLattice.orthogonalityDefect`, `ZLattice.orthogonalityDefect_pos`, `ZLattice.one_le_orthogonalityDefect`, `ZLattice.prod_gsoVec_norm_sq_eq_det_gram`, `ZLattice.prod_gsoVec_norm_sq_eq_covolume_sq`, `ZLattice.orthogonalityDefect_eq_prod_norm_sq_div_covolume_sq`, `ZLattice.orthogonalityDefect_basisFun_fin_two`, `ZLattice.orthogonalityDefect_sheared_fin_two`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lenstra, Jr. & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*; [Babai 1986](https://doi.org/10.1007/bf02579403), *On Lovász' lattice reduction and the nearest lattice point problem*


### Euclidean Integer Lattices, Cassels Criteria, and Fundamental Parallelepipeds

`PaperLib.NumberTheory.GeometryOfNumbers.Parallelepiped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/Parallelepiped.lean) · 23 public theorems · 3 definitions · 495 lines

This module develops foundational lattice geometry in Euclidean and finite-dimensional real normed spaces, bridging standard integer lattices, Cassels sublattice index criteria, and fundamental parallelepipeds:

1. **Standard integer lattice bridges (`PaperLib.EuclideanLattice.stdIntLattice`)**: identifies the carrier of `PaperLib.EuclideanLattice.stdIntLattice k` in `EuclideanSpace ℝ (Fin k)` with the range of `AlgebraicGeometry.intToEuclidean k` and establishes `ZLattice.covolume (PaperLib.EuclideanLattice.stdIntLattice k) = 1`.
2. **Cassels sublattice inclusions**: for sublattices `Λ' ≤ Λ`, the index annihilation law `(Λ'.toAddSubgroup.relIndex Λ.toAddSubgroup : ℤ) • Λ ≤ Λ'` (`ZLattice.relIndex_smul_le`), strict positivity of finite sublattice index (`ZLattice.relIndex_pos`), a counterexample showing why the reversed inclusion `Λ ≤ Λ'` fails (`ZLattice.not_stdIntLattice_le_two_smul`), and the bijection between `ZSpan.fundamentalDomain b ∩ Λ` and cosets (`ZLattice.ncard_fundamentalDomain_inter_eq_relIndex`).
3. **Fundamental Parallelepiped Criterion**: open parallelepiped and vertex APIs on Mathlib's `parallelepiped`, proving `ZLattice.span_eq_of_parallelepiped_inter`, `ZLattice.parallelepiped_inter_subset_parallelepipedVertices_iff`, `ZLattice.basisOfParallelepipedInter`, and `ZLattice.interior_parallelepiped`.

**Main declarations**

- `EuclideanLattice.coe_stdIntLattice_eq_range_intToEuclidean`, `EuclideanLattice.intToEuclidean_mem_stdIntLattice`, `EuclideanLattice.covolume_stdIntLattice`.
- `ZLattice.relIndex_nsmul_mem`, `ZLattice.relIndex_smul_le`, `ZLattice.relIndex_pos`, `ZLattice.not_stdIntLattice_le_two_smul`, `ZLattice.ncard_fundamentalDomain_inter_eq_relIndex`.
- `ZLattice.openParallelepiped`, `ZLattice.parallelepipedVertices`, `ZLattice.openParallelepiped_subset_parallelepiped`, `ZLattice.parallelepipedVertices_subset_parallelepiped`, `ZLattice.openParallelepiped_inter_span_eq_empty`, `ZLattice.span_eq_of_parallelepiped_inter`, `ZLattice.basisOfParallelepipedInter`, `ZLattice.parallelepiped_inter_subset_parallelepipedVertices_iff`, `ZLattice.interior_parallelepiped`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*


### Planar Directional Width, Longest Chords, and Sharp Width Transference

`PaperLib.NumberTheory.GeometryOfNumbers.PlanarTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PlanarTransference.lean) · 26 public theorems · 1 definitions · 1,402 lines

Flags: 1 formalization caveat

Planar convex-lattice geometry on `Fin 2 → ℝ` and `Fin 2 → ℤ`:

- **Planar directional width (`ZLattice.planarWidth`)**: `w_P(f) = sup_{x ∈ P} (f ⬝ᵥ x) - inf_{x ∈ P} (f ⬝ᵥ x)`, nonnegativity, symmetry, homogeneity, subadditivity, translation invariance, monotonicity, difference-body identity `w_P(f) = sup_{x ∈ P - P} (f ⬝ᵥ x)`, convex-hull invariance, positivity for bodies with nonempty interior, and extreme-point attainment.
- **Bárány–Füredi longest-chord vertex lemma (`ZLattice.exists_extremePoint_longest_chord`)**: every nonempty compact convex planar set attains its maximum chord length in any nonzero direction at a chord with an extreme endpoint, yielding finite-polytope, lattice-convex chord, and extreme-vertex deletion corollaries.
- **Ambro–Ito planar width transference (`ZLattice.exists_unimodular_width_lt_three_halves`)**: a compact convex body `P ⊆ ℝ²` with nonempty interior and `(s • (ℤ² \ {0})) ∩ (P - P) = ∅` (`s > 0`) admits unimodular integer forms `f₁, f₂` (`|vecDet f₁ f₂| = 1`) with `planarWidth P (fun i ↦ (fᵢ i : ℝ)) < (3 / 2) * s`.
- **Lattice-box containment (`ZLattice.exists_lattice_box_of_no_multiple_chord`)**: a full-dimensional lattice-convex polygon injective modulo `s ℤ²` lies in a unimodular box `z₀ + [0, m₁] e₁ + [0, m₂] e₂` with `m₁, m₂ ≤ (3 * s - 1) / 2`.
- **Sharpness and `[Nontrivial]` witnesses**: unit simplex witness and asymptotic sharpness of `3 / 2` via sheared parallelograms.

**Main declarations**

- `ZLattice.planarWidth`, `ZLattice.planarWidth_def`, `ZLattice.planarWidth_nonneg`, `ZLattice.planarWidth_neg`, `ZLattice.planarWidth_smul`, `ZLattice.planarWidth_add_le`, `ZLattice.planarWidth_vadd`, `ZLattice.planarWidth_mono`, `ZLattice.planarWidth_eq_sSup_sub`, `ZLattice.planarWidth_convexHull`, `ZLattice.planarWidth_pos_of_interior_nonempty`, `ZLattice.exists_mem_extremePoints_planarWidth_eq`, `ZLattice.exists_mem_finset_planarWidth_eq`.
- `ZLattice.exists_extremePoint_longest_chord`, `ZLattice.exists_mem_finset_longest_chord`, `ZLattice.exists_vertex_chord_of_smul_mem_sub`, `ZLattice.exists_vertex_chord_of_sub_mem`, `ZLattice.exists_vertex_primitive_chord_of_sub_mem`, `ZLattice.erase_extremePoint_latticeConvex`.
- `ZLattice.exists_unimodular_width_lt_three_halves`, `ZLattice.smul_notMem_sub_of_no_multiple_chord`, `ZLattice.exists_lattice_box_of_no_multiple_chord`.
- `ZLattice.planarWidth_unitSimplex_witness`, `ZLattice.exists_sharpness_three_halves_planarWidth`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Hurkens 1990](https://doi.org/10.1016/0024-3795(90)90010-a), *Blowing up convex sets in the plane*; [Kannan & Lovász 1988](https://doi.org/10.2307/1971436), *Covering Minima and Lattice-Point-Free Convex Bodies*


### Rank-2 Integer Plane Lattices in `ℝ³` and Cross-Product Covolume

`PaperLib.NumberTheory.GeometryOfNumbers.PlaneLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PlaneLattice.lean) · 13 public theorems · 4 definitions · 699 lines

This module constructs rank-`2` integer plane lattices inside two-dimensional linear subspaces of `EuclideanSpace ℝ (Fin 3)`, builds their explicit Bézout `ℤ`-bases, proves the cross-product covolume identity for arbitrary rank-`2` lattices in `ℝ³`, and derives the closed covolume formula `ZLattice.covolume (ZLattice.planeIntLattice a b c) = √(a² + b² + c²) / gcd(a, b, c)`.

**Main declarations**

- `ZLattice.planeSubmodule`, `ZLattice.planeSubmodule_def`, `ZLattice.mem_planeSubmodule_iff`, `ZLattice.finrank_planeSubmodule`, `ZLattice.fact_finrank_planeSubmodule`, `ZLattice.ne_zero_of_finrank_planeSubmodule_eq_two`.
- `ZLattice.planeIntLattice`, `ZLattice.planeIntLattice_def`, `ZLattice.mem_planeIntLattice_iff`, `ZLattice.planeIntLatticeBasis`, `ZLattice.coe_planeIntLatticeBasis_zero_of_ne`, `ZLattice.coe_planeIntLatticeBasis_one_of_ne`, `ZLattice.coe_planeIntLatticeBasis_of_zero`, `ZLattice.isZLattice_planeIntLattice`.
- `ZLattice.covolume_eq_norm_cross`, `ZLattice.covolume_planeIntLattice`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*


### Pick's Theorem for Rank-2 Lattices in Planes of `ℝ³`

`PaperLib.NumberTheory.GeometryOfNumbers.PlanePick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PlanePick.lean) · 7 public theorems · 3 definitions · 876 lines

This module establishes the three-dimensional rank-`2` lattice version of Pick's Theorem and the elementary lattice triangle area formula for arbitrary rank-`2` full `ℤ`-lattices inside two-dimensional subspaces of `EuclideanSpace ℝ (Fin 3)`, specializing to integer plane lattices `ZLattice.planeIntLattice a b c`:

1. **Plane transport and Pick's theorem (`ZLattice.pick_theorem_plane`, `ZLattice.pick_theorem_plane_cross`)**: for any two-dimensional subspace `V ≤ EuclideanSpace ℝ (Fin 3)` (`[Fact (Module.finrank ℝ V = 2)]`), any full `ℤ`-lattice `Λ : Submodule ℤ V`, any orientation `o : Orientation ℝ V (Fin 2)`, and any strictly positively convex polygon `poly : Polygon V n` with vertices in `Λ`, `N = μHE[2].real (Subtype.val '' poly.hull ℝ) / ZLattice.covolume Λ + B / 2 + 1`, where `N` and `B` count the points of `Λ` in `poly.hull ℝ` and `frontier (poly.hull ℝ)`.
2. **Integer plane lattice specialization (`ZLattice.pick_theorem_planeIntLattice`)**: for `(a, b, c) ≠ (0, 0, 0)` and a strictly positively convex lattice polygon in `ZLattice.planeSubmodule a b c` with vertices in `ℤ³`, the formula expresses `|P ∩ ℤ³|` via `μHE[2].real`, `|∂P ∩ ℤ³|`, `gcd(a, b, c)`, and `√(a² + b² + c²)`.
3. **Elementary lattice triangles (`ZLattice.area_elementary_triangle_eq_half_covolume`)**: any affinely independent triple in `Λ` whose convex hull meets `Λ` only at its three vertices has area `ZLattice.covolume Λ / 2`, proved via `ZLattice.basisOfParallelepipedInter`.
4. **Sharpness witnesses (`ZLattice.interior_empty_triangle_area_ne_half`, `ZLattice.non_integer_lattice_pick_fails`)**: `conv{(0,0,0), (2,0,0), (0,1,0)}` has empty relative interior in `ℤ³` yet area `1 ≠ 1 / 2`, and on `2ℤ × 2ℤ × {0}` the square `[0,2]² × {0}` has `9` points in `ℤ³` while `Area / covolume + |∂P ∩ ℤ³| / 2 + 1 = 6 ≠ 9`.

**Main declarations**

- `ZLattice.euclideanHausdorffMeasure_real_image_hull_eq_signedArea`.
- `ZLattice.pick_theorem_plane`, `ZLattice.pick_theorem_plane_cross`, `ZLattice.pick_theorem_planeIntLattice`.
- `ZLattice.area_elementary_triangle_eq_half_covolume`.
- `ZLattice.interior_empty_triangle_area_ne_half`, `ZLattice.non_integer_lattice_pick_fails`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Real-Dilation Gauss--Dirichlet Counting for Full Lattices

`PaperLib.NumberTheory.GeometryOfNumbers.PrimitiveCounting.GaussDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PrimitiveCounting/GaussDirichlet.lean) · 28 public theorems · 2 definitions · 440 lines

Flags: 2 formalization caveats

This module establishes the Gauss--Dirichlet asymptotic lattice-point count for real dilations `R • P` (`R → +∞`) of a bounded null-frontier region `P` in `Fin d → ℝ` and in an arbitrary finite-dimensional real normed space `E` equipped with a full discrete `ℤ`-lattice `L : Submodule ℤ E` and an additive Haar measure `μ`.

**Main declarations**

- **Euclidean `R⁻¹`-cubes & counting (`MeasureTheory`)**: `MeasureTheory.realScaledLatticeSet`, `MeasureTheory.realScaledCube`, `MeasureTheory.finite_realScaledLatticeSet_of_isBounded`, `MeasureTheory.volume_biUnion_realScaledCube`, `MeasureTheory.volume_real_biUnion_realScaledCube`, `MeasureTheory.tendsto_ncard_realScaledLatticeSet_div_pow`, `MeasureTheory.measure_frontier_continuousLinearEquiv_eq_zero`, `MeasureTheory.volume_frontier_continuousLinearEquiv_eq_zero`.
- **Full `ZLattice` finiteness & asymptotics (`ZLattice`)**: `ZLattice.finite_closedBall_inter_lattice`, `ZLattice.finite_inter_smul_of_isBounded`, `ZLattice.tendsto_ncard_inter_smul_div_pow`, `ZLattice.tendsto_ncard_diff_zero_inter_smul_div_pow`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*


### Hardy--Wright Primitive Lattice-Point Asymptotics via Möbius Inversion

`PaperLib.NumberTheory.GeometryOfNumbers.PrimitiveCounting.HardyWright` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PrimitiveCounting/HardyWright.lean) · 34 public theorems · 4 definitions · 899 lines

This module defines the set `ZLattice.primitiveSet L` of primitive vectors of a `ℤ`-submodule, proves unique radial factorization into a positive integer multiple of a primitive vector, establishes finite-sum and `tsum` Möbius inversion identities via the discrete systole, proves Hardy--Wright's `ζ(d)⁻¹` asymptotic density for primitive lattice vectors when `d ≥ 2`, and gives concrete `d = 2, 4` witnesses and hypothesis-sharpness counterexamples.

**Main declarations**

- **Möbius Dirichlet series (`ArithmeticFunction`)**: `ArithmeticFunction.hasSum_moebius_div_pow_natCast`, `ArithmeticFunction.tsum_moebius_div_pow_natCast`.
- **Primitive lattice vectors & inversion (`ZLattice`)**: `ZLattice.primitiveSet`, `ZLattice.mem_primitiveSet_iff_forall_nsmul`, `ZLattice.mem_primitiveSet_iff_gcd_eq_one`, `ZLattice.existsUnique_nsmul_mem_primitiveSet`, `ZLattice.exists_pos_forall_mem_ne_zero_le_norm`, `ZLattice.ncard_diff_zero_inter_smul_eq_sum_primitiveSet`, `ZLattice.ncard_primitiveSet_inter_smul_eq_sum_moebius`, `ZLattice.ncard_primitiveSet_inter_smul_eq_tsum_moebius`.
- **Hardy--Wright primitive asymptotics (`ZLattice`)**: `ZLattice.tendsto_ncard_primitiveSet_inter_smul_div_pow`, `ZLattice.tendsto_ncard_primitiveSet_inter_smul_div_pow_two`, `ZLattice.tendsto_ncard_primitiveSet_inter_smul_div_pow_four`.
- **Witnesses & sharpness**: `ZLattice.stdCoordLattice`, `ZLattice.covolume_stdCoordLattice`, `ZLattice.tendsto_ncard_primitiveSet_stdCoordLattice_two`, `ZLattice.tendsto_ncard_primitiveSet_stdCoordLattice_four`, `ZLattice.not_tendsto_ncard_primitiveSet_rationalSliceUnitSquare`, `ZLattice.finite_primitiveSet_stdCoordLattice_one`, `ZLattice.not_tendsto_ncard_diff_zero_stdCoordLattice_zero`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Pseudocompound Parallelepipeds and the German–Evdokimov Transference Theorem

`PaperLib.NumberTheory.GeometryOfNumbers.PseudocompoundTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/PseudocompoundTransference.lean) · 26 public theorems · 7 definitions · 1,038 lines

Flags: 1 formalization caveat

This module develops coordinate parallelepipeds, pseudocompound weights and parallelepipeds in Euclidean space, an exact hyperplane lattice covolume identity and upper bound, and the German–Evdokimov transference theorem relating dual vectors in pseudocompound boxes to short nonzero primal lattice points in the original coordinate box:

- **Coordinate boxes and pseudocompounds (`EuclideanSpace.coordBox`, `EuclideanSpace.pseudocompoundWeights`, `EuclideanSpace.pseudocompound`)**: symmetric coordinate parallelepipeds $\{z \in \mathbb{R}^\iota \mid \forall i,\, |z_i| \le \eta_i\}$, pseudocompound weights $w_i(\eta) = \eta_i^{-1} \prod_j \eta_j$, and the associated pseudocompound box $\Pi(\eta) = \{y \in \mathbb{R}^\iota \mid \forall i,\, |y_i| \le w_i(\eta)\}$.
- **Hyperplane lattice covolume bound (`ZLattice.exists_covolume_comap_orthogonal_span_singleton_mul_eq`, `ZLattice.covolume_comap_orthogonal_span_singleton_le`)**: for any full discrete lattice $L \subseteq E$ and nonzero dual vector $v \in L^\vee \setminus \{0\}$, the hyperplane sublattice $L_W = L \cap (\mathbb{R} v)^\perp$ is a discrete full lattice in $W = (\mathbb{R} v)^\perp$ satisfying $\mathrm{covol}(L_W) \cdot (k / \|v\|) = \mathrm{covol}(L)$ for some positive integer $k \ge 1$, hence $\mathrm{covol}(L_W) \le \|v\| \, \mathrm{covol}(L)$.
- **German–Evdokimov pseudocompound transference (`ZLattice.exists_ne_zero_mem_smul_coordBox_of_dual_mem_pseudocompound`, `ZLattice.mahler_pseudocompound_transference`)**: in dimension $d = |\iota| \ge 2$, if $L^\vee \setminus \{0\}$ meets $\Pi(\eta)$ for $\eta_i > 0$, then $L \setminus \{0\}$ meets $(\sqrt{d}\, \mathrm{covol}(L))^{1/(d-1)} B(\eta)$, specializing to $(\sqrt{d})^{1/(d-1)} B(\eta)$ when $\mathrm{covol}(L) = 1$.
- **Concrete witnesses**: hyperplane covolume equality ($v = (1, 0)$) and strict inequality ($v = (2, 0)$) on $\mathbb{Z}^2 \subseteq \mathbb{R}^2$, and the standard-lattice unit-cube witness for `ZLattice.mahler_pseudocompound_transference` in every dimension $d \ge 2$.

**Main declarations**

- `EuclideanSpace.coordBox`, `EuclideanSpace.coordBox_def`, `EuclideanSpace.mem_coordBox`, `EuclideanSpace.zero_mem_coordBox`, `EuclideanSpace.neg_mem_coordBox`, `EuclideanSpace.convex_coordBox`, `EuclideanSpace.isCompact_coordBox`, `EuclideanSpace.smul_coordBox`.
- `EuclideanSpace.pseudocompoundWeights`, `EuclideanSpace.pseudocompoundWeights_def`, `EuclideanSpace.pseudocompoundWeights_apply`, `EuclideanSpace.pseudocompoundWeights_eq_prod_erase`, `EuclideanSpace.pseudocompoundWeights_pos`, `EuclideanSpace.pseudocompound`, `EuclideanSpace.pseudocompound_def`, `EuclideanSpace.mem_pseudocompound`, `EuclideanSpace.zero_mem_pseudocompound`, `EuclideanSpace.neg_mem_pseudocompound`, `EuclideanSpace.convex_pseudocompound`, `EuclideanSpace.isCompact_pseudocompound`.
- `ZLattice.isZLattice_comap_orthogonal_span_singleton`, `ZLattice.exists_covolume_comap_orthogonal_span_singleton_mul_eq`, `ZLattice.covolume_comap_orthogonal_span_singleton_le`.
- `ZLattice.exists_ne_zero_mem_smul_coordBox_of_dual_mem_pseudocompound`, `ZLattice.mahler_pseudocompound_transference`.
- `ZLattice.covolume_span_orthonormalBasis_eq_one`, `ZLattice.covolume_comap_stdPlanar_unitBasis_eq`, `ZLattice.covolume_comap_stdPlanar_twoBasis_lt`, `ZLattice.mahler_pseudocompound_transference_stdLattice_witness`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*


### $\ell_p$-Ball Volumes and Minkowski's $\ell_1$ Lattice Bound

`PaperLib.NumberTheory.GeometryOfNumbers.RankinL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/RankinL1.lean) · 22 public theorems · 4 definitions · 666 lines

Flags: 2 formalization caveats

Exact Lebesgue volume of the open $\ell_p$-ball `MeasureTheory.lpBall n p M` in `Fin n → ℝ` via Fubini's theorem and Euler's Beta integral, coordinate $\ell_1$-norm and Hölder bridge `ZLattice.l1Norm`, the first $\ell_1$ successive minimum `ZLattice.l1MinNorm`, the $\ell_1$ Hermite constant `ZLattice.l1HermiteConst`, and Minkowski's factorial $\ell_1$ lattice bound.

**Main declarations**

- **$\ell_p$-balls and exact volumes**: `MeasureTheory.lpBall`, `MeasureTheory.lpBall_def`, `MeasureTheory.mem_lpBall_iff`, `MeasureTheory.isOpen_lpBall`, `MeasureTheory.measurableSet_lpBall`, `MeasureTheory.lpBall_radius_zero`, `MeasureTheory.volume_real_lpBall`, `MeasureTheory.volume_real_lpBall_of_nonneg`, `MeasureTheory.volume_real_l1Ball`, `MeasureTheory.volume_real_l1Ball_of_nonneg`.
- **Coordinate $\ell_1$-norm and Hölder bridge**: `ZLattice.l1Norm`, `ZLattice.l1Norm_def`, `ZLattice.l1Norm_zero`, `ZLattice.l1Norm_neg`, `ZLattice.l1Norm_smul`, `ZLattice.l1Norm_nonneg`, `ZLattice.l1Norm_eq_zero_iff`, `ZLattice.l1Norm_pos_iff`, `ZLattice.l1Norm_add_le`, `ZLattice.l1Norm_sub_le`, `ZLattice.l1Norm_le_rpow_mul_lpNorm`.
- **$\ell_1$ successive minimum, Hermite constant, and Minkowski's bound**: `ZLattice.l1MinNorm`, `ZLattice.l1HermiteConst`, `ZLattice.exists_ne_zero_mem_l1Norm_le_factorial`, `ZLattice.l1HermiteConst_le_factorial_rpow`, `ZLattice.one_le_l1HermiteConst`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Rankin 1947](https://doi.org/10.2307/1969393), *On the Closest Packing of Spheres in n Dimensions*


### Rankin's $\ell_1$ Lattice Bound and Asymptotic Constant

`PaperLib.NumberTheory.GeometryOfNumbers.RankinL1Bound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/RankinL1Bound.lean) · 4 public theorems · 2 definitions · 1,411 lines

Flags: 1 formalization caveat

Blichfeldt–Rankin upper bound on the $\ell_1$ Hermite constant `ZLattice.l1HermiteConst`, its asymptotic constant `ZLattice.rankinDelta`, the logarithmic error bound `ZLattice.exists_l1MinNorm_le_rankin_const`, and the numerical lower bound `ZLattice.rankinDelta_opt_gt`.

**Main declarations**

- `ZLattice.l1HermiteConst_le_rankin`: Blichfeldt–Rankin upper bound on `ZLattice.l1HermiteConst n` for `1 ≤ n` and `x ∈ Set.Icc (1 / 2) 1`.
- `ZLattice.rankinDelta`: Rankin's asymptotic constant `((1 - x) / (2 - x)) ^ (x - 1) * (Real.exp 1 / x) ^ x * Real.Gamma (x + 1)`.
- `ZLattice.rankinDelta_pos`: positivity of `ZLattice.rankinDelta x` for `x ∈ Set.Icc (1 / 2) 1`.
- `ZLattice.exists_l1MinNorm_le_rankin_const`: asymptotic upper bound `l1HermiteConst n ≤ n / rankinDelta x + C * Real.log n` for `2 ≤ n`.
- `ZLattice.rankinDelta_opt_gt`: rigorous numerical lower bound `365931 / 100000 < rankinDelta (645467 / 1000000)`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Rankin 1947](https://doi.org/10.2307/1969393), *On the Closest Packing of Spheres in n Dimensions*


### Anisotropic Right Simplices, Lattice-Point Slicing, and Reciprocal-Sum Envelopes

`PaperLib.NumberTheory.GeometryOfNumbers.RightSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/RightSimplex.lean) · 51 public theorems · 14 definitions · 945 lines

Flags: 2 formalization caveats

Anisotropic real right simplices `T(a) = {x ∈ ℝ_{\ge 0}^n | ∑ i, x i / a i ≤ 1}`, integer lattice-point counts `P_n(a)`, the falling-factorial defect `p_q(v) = (v - 1)^q - (v)_q`, Yau's polynomial `g_n(a)`, hyperplane slicing along the last coordinate, the truncated root-lifting inequality, and the minimum-intercept product envelope `Φ_d(z)` under `∑ i, A_i⁻¹ ≤ 1`.

**Main declarations**

- `rightSimplex`, `volume_rightSimplex`, `volume_real_rightSimplex`.
- `nonnegRightSimplexLattice`, `posRightSimplexLattice`, `posRightSimplexCount`, `posRightSimplexCount_pos_iff`, `posRightSimplexCount_comp_equiv`, `posRightSimplexCount_mono`, `card_nonnegRightSimplexLattice_shift`, `card_weightedNatSimplex_eq_posRightSimplexCount`, `posRightSimplexCount_const`, `factorial_mul_posRightSimplexCount_const_le`, `factorial_mul_posRightSimplexCount_const_eq_iff`.
- `fallingDefectPoly`, `fallingDefect`, `natDegree_fallingDefectPoly_le`, `coeff_fallingDefectPoly_sub_one`, `fallingDefect_three`, `yauPoly`, `yauPoly_const`.
- `lastSliceCutoff`, `lastSliceMax`, `sliceIntercepts`, `posRightSimplexCount_succ_eq_sum_slices`, `posRightSimplexCount_sliceIntercepts_pos`, `one_lt_sliceIntercepts`.
- `truncated_power_sum_lt`, `truncated_root_lifting_lt`.
- `fixedMinEnvelope`, `fixedMinEnvelope_le_prod_sub_one`, `prod_sub_one_eq_fixedMinEnvelope_iff_of_le`, `prod_sub_one_eq_fixedMinEnvelope_iff_of_ge`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Yau & Zhang 2006](https://doi.org/10.4310/mrl.2006.v13.n6.a6), *An upper estimate of integral points in real simplices with an application to singularity theory*


### Selling Reduction, Voronoi's Obtuse Superbase Theorem, and BCC Selling Uniqueness

`PaperLib.NumberTheory.GeometryOfNumbers.SellingSuperbase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/SellingSuperbase.lean) · 60 public theorems · 10 definitions · 1,398 lines

Three-dimensional lattice reduction via Selling's obtuse superbases on real inner product spaces: superbases and obtuse superbases, Selling parameters (conorms), the Selling Gram matrix and its $16$-spanning-tree determinant identity, positive-definiteness of the Selling Gram matrix, coset minimality modulo $2 L$, Selling's potential-decreasing reduction step, Voronoi's existence theorem for obtuse superbases (with its $\mathrm{GL}(3, \mathbb{Z})$ matrix-lattice corollary), uniqueness of the Selling parameters for scaled body-centered cubic (BCC) lattices, and concrete positive and negative witnesses.

**Main declarations**

- **Superbases and obtuse superbases**: `ZLattice.IsSuperbase`, `ZLattice.isSuperbase_def`, `ZLattice.isSuperbase_iff`, `ZLattice.IsObtuseSuperbase`, `ZLattice.isObtuseSuperbase_def`, `ZLattice.isObtuseSuperbase_iff`, `ZLattice.IsSuperbase.comp_equiv`, `ZLattice.IsObtuseSuperbase.comp_equiv`, `ZLattice.IsSuperbase.neg`, `ZLattice.IsObtuseSuperbase.neg`, `ZLattice.IsSuperbase.smul_pos`, `ZLattice.IsObtuseSuperbase.smul_pos`, `ZLattice.IsSuperbase.map_linearIsometryEquiv`, `ZLattice.IsObtuseSuperbase.map_linearIsometryEquiv`.
- **Selling parameters and Selling Gram matrix**: `ZLattice.sellingParams`, `ZLattice.sellingParams_def`, `ZLattice.sellingGramMatrix`, `ZLattice.sellingGramMatrix_def`, `ZLattice.sellingDet`, `ZLattice.sellingDet_def`, `ZLattice.sellingDet_eq_sum_trees`, `ZLattice.IsSuperbase.gram_eq_sellingGramMatrix`, `ZLattice.dotProduct_mulVec_sellingGramMatrix`, `ZLattice.IsSuperbase.norm_sq_sum_eq_dotProduct_sellingGramMatrix`, `ZLattice.posDef_sellingGramMatrix`.
- **Coset minimality and Selling reduction step**: `ZLattice.IsObtuseSuperbase.norm_sq_sum_le_add_two_smul`, `ZLattice.sellingStep`, `ZLattice.sellingStep_def`, `ZLattice.IsSuperbase.sellingStep`, `ZLattice.IsSuperbase.sum_norm_sq_sellingStep`.
- **Voronoi's existence theorem and BCC Selling uniqueness**: `ZLattice.exists_isObtuseSuperbase`, `Matrix.exists_isObtuseSuperbase_euclideanColLattice`, `ZLattice.IsObtuseSuperbase.sellingParams_eq_const_of_exists`.
- **Concrete witnesses**: `ZLattice.stdCubicSuperbase`, `ZLattice.isObtuseSuperbase_stdCubicSuperbase`, `ZLattice.bccSuperbase`, `ZLattice.isObtuseSuperbase_bccSuperbase`, `ZLattice.nonObtuseCubicSuperbase`, `ZLattice.isSuperbase_nonObtuseCubicSuperbase`, `ZLattice.not_isObtuseSuperbase_nonObtuseCubicSuperbase`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1992](https://doi.org/10.1098/rspa.1992.0004), *Low-dimensional lattices. VI. Voronoi reduction of three-dimensional lattices*; [Barnes & Sloane 1983](https://doi.org/10.1137/0604005), *The Optimal Lattice Quantizer in Three Dimensions*


### Symplectic Lattices, Row Generators, and Symplectic Duals

`PaperLib.NumberTheory.GeometryOfNumbers.SymplecticLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/SymplecticLattice.lean) · 71 public theorems · 10 definitions · 1,342 lines

Flags: 1 formalization caveat

Symplectic lattice theory on phase space `EuclideanSpace ℝ (ι ⊕ ι)` equipped with the standard symplectic form `Metaplectic.symplecticForm` and standard symplectic matrix `Metaplectic.stdSymplecticMatrix ι`:

1. **Polymorphic Euclidean row lattices (`Matrix.rowLattice`)**: `ℤ`-submodules of `EuclideanSpace ℝ α` generated by the rows of `M : Matrix κ α ℝ`, agreeing with `PaperLib.Matrix.euclideanRowLattice` on `Fin m × Fin n`, invariant under left multiplication by unimodular integer matrices, pushing forward under right multiplication `M * Sᵀ` by `S`, and having covolume `|M.det|` when `M : Matrix α α ℝ` is nonsingular.
2. **Standard symplectic isometry and symplectic dual lattice (`ZLattice.symplecticDual`)**: the canonical linear isometry `Metaplectic.stdSymplecticIsometry ι` and the symplectic dual `L.symplecticDual = {x | ∀ y ∈ L, [x, y] ∈ ℤ}`, proved equal to the pullback of `ZLattice.dual L` along `stdSymplecticIsometry ι`, preserving covolume reciprocation `covolume L^⊥ = (covolume L)⁻¹` and involution `(L^⊥)^⊥ = L`.
3. **Symplectic integrality, self-duality, discriminant, and quotient distance**: `ZLattice.IsSymplecticallyIntegral`, `ZLattice.IsSymplecticallySelfDual`, `ZLattice.symplecticQuotientDist`, lower bound `λ₁(L^⊥) ≤ Δ(L)`, attainment for proper full sublattices `L < L^⊥`, and exact formula `Δ(√d • L₀) = d⁻¹/² λ₁(L₀)` for self-dual `L₀` and `d ≥ 2`.
4. **Symplectic Gram matrix and canonical dual basis**: `Matrix.symplecticGram M := M J Mᵀ`, `Matrix.symplecticDualBasis M := (J Mᵀ)⁻¹`, `M = A M^⊥`, `A^⊥ = -A⁻¹`, basis-change and symplectic-transformation laws, and characterization of symplectic integrality and self-duality.

**Main declarations**

- `Matrix.rowLattice`, `Matrix.rowLattice_def`, `Matrix.rowLattice_eq_euclideanRowLattice`, `Matrix.mem_rowLattice_iff`, `Matrix.mem_rowLattice_iff_vecMul`, `Matrix.discreteTopology_rowLattice`, `Matrix.isZLattice_rowLattice`, `Matrix.covolume_rowLattice`, `Matrix.rowLattice_mul`, `Matrix.rowLattice_smul`, `Matrix.rowLattice_intMul_eq`, `Matrix.rowLattice_one_eq_span_basisFun`.
- `Metaplectic.stdSymplecticIsometry`, `Metaplectic.stdSymplecticIsometry_apply`, `Metaplectic.stdSymplecticIsometry_symm_apply`, `Metaplectic.phaseSpaceFinEquiv`, `Metaplectic.phaseSpaceFinEquiv_def`, `Metaplectic.phaseSpaceFinEquiv_apply`, `Metaplectic.phaseSpaceFinEquiv_symm_apply`.
- `ZLattice.symplecticDual`, `ZLattice.symplecticDual_def`, `ZLattice.mem_symplecticDual_iff`, `ZLattice.instDiscreteTopologySymplecticDual`, `ZLattice.instIsZLatticeSymplecticDual`, `ZLattice.symplecticDual_symplecticDual`, `ZLattice.covolume_symplecticDual`, `ZLattice.coe_symplecticDualEquivDual_apply`, `ZLattice.coe_symplecticDualEquivDual_symm_apply`, `ZLattice.symplecticDual_smul`, `ZLattice.IsSymplecticallyIntegral`, `ZLattice.IsSymplecticallySelfDual`, `ZLattice.symplecticQuotientDist`, `ZLattice.shortestVectorNorm_symplecticDual_le_symplecticQuotientDist`, `ZLattice.symplecticQuotientDist_pos`, `ZLattice.exists_mem_norm_eq_symplecticQuotientDist`, `ZLattice.symplecticQuotientDist_smul_eq_shortestVectorNorm`, `ZLattice.symplecticQuotientDist_sqrt_nat_smul`.
- `Matrix.symplecticGram`, `Matrix.symplecticDualBasis`, `Matrix.symplecticForm_toLp_row`, `Matrix.symplecticGram_mul_symplecticDualBasis`, `Matrix.symplecticGram_symplecticDualBasis`, `Matrix.rowLattice_symplecticDualBasis_eq_symplecticDual`, `Matrix.isSymplecticallyIntegral_rowLattice_iff`, `Matrix.isSymplecticallySelfDual_rowLattice_iff`, `ZLattice.exists_symplecticSelfDual_witness`.

**Sources**: [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Buser & Sarnak 1994](https://doi.org/10.1007/bf01232233), *On the period matrix of a Riemann surface of large genus (with an Appendix by J.H. Conway and N.J.A. Sloane)*


### Primitive Solutions to Ternary Linear Equations in Rectangular Boxes

`PaperLib.NumberTheory.GeometryOfNumbers.TernaryLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/TernaryLinear.lean) · 8 public theorems · 6 definitions · 932 lines

This module establishes Heath-Brown's geometry-of-numbers upper bound on the number of primitive integer solutions $(x, y, z) \in \mathbb{Z}^3$ to a homogeneous ternary linear equation $a x + b y + c z = 0$ (and its positive-orthant inhomogeneous form $a x + b y = c z$) inside a rectangular box $|x| \le X$, $|y| \le Y$, $|z| \le Z$.

**Main declarations**

- `Int.ternaryPrimitiveSet`: the set of primitive triples $(x, y, z) \in \mathbb{Z}^3$ with $a x + b y + c z = 0$, $\gcd(x, y, z) = 1$, and $|x| \le X$, $|y| \le Y$, $|z| \le Z$.
- `Int.ternaryPrimitiveSet_finite`: finiteness of `Int.ternaryPrimitiveSet`.
- `Int.ncard_ternaryPrimitiveSet_le`: Heath-Brown's bound `#(Int.ternaryPrimitiveSet a b c X Y Z) ≤ 2 + 24 * (X * Y * Z) /` `max (|a| * X) (max (|b| * Y) (|c| * Z))` for nonzero coprime integers $a, b, c$ and positive real bounds $X, Y, Z > 0$.
- `Nat.ternaryPrimitivePosFinset`, `Nat.card_ternaryPrimitivePosFinset_le`: positive-integer specialization for $a x + b y = c z$ with $1 \le x \le X$, $1 \le y \le Y$, $1 \le z \le Z$.
- `Int.ncard_ternaryPrimitiveSet_one_one_neg_one_one`: exact non-vacuity evaluation on $x + y - z = 0$ in $[-1, 1]^3$.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Heath-Brown 2002](https://doi.org/10.2307/3062125), *The Density of Rational Points on Curves and Surfaces*


### Vaaler's Matrix Cube-Slicing Inequality

`PaperLib.NumberTheory.GeometryOfNumbers.Vaaler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/Vaaler.lean) · 23 public theorems · 2 definitions · 374 lines

This module formalizes J. D. Vaaler's matrix cube-slicing inequality (1979) on top of `TauCeti`'s subspace cube-slicing theorem (`Submodule.two_pow_finrank_le_volume_setOf_forall_abs_le_one`), Gram-determinant Haar volume normalization (`Module.Basis.volume_eq_smul_addHaar`), and basis-coordinate volume transport (`Module.Basis.addHaar_eq_measure_fundamentalDomain_mul_volume_image`).

**Main declarations**

- **Centered unit cube**: `Matrix.halfUnitCube`, `Matrix.halfUnitCube_def`, `Matrix.mem_halfUnitCube_iff`, `Matrix.halfUnitCube_eq_Icc`, `Matrix.convex_halfUnitCube`, `Matrix.isCompact_halfUnitCube`, `Matrix.measurableSet_halfUnitCube`, `Matrix.neg_mem_halfUnitCube`, `Matrix.zero_mem_halfUnitCube`, `Matrix.volume_halfUnitCube`, `Matrix.volume_real_halfUnitCube`.
- **Full column rank and Gram determinant positivity**: `Matrix.rank_eq_card_iff_linearIndependent_col`, `Matrix.det_transpose_mul_pos`, `Matrix.isCompact_preimage_halfUnitCube`.
- **Vaaler's matrix cube-slicing inequality**: `Matrix.one_le_ofReal_sqrt_det_transpose_mul_mul_volume_halfUnitCube`, `Matrix.one_le_sqrt_det_transpose_mul_mul_volume_real_halfUnitCube`, `Matrix.inv_sqrt_det_transpose_mul_le_volume_real_preimage_halfUnitCube`, `Matrix.inv_sqrt_det_transpose_mul_le_volume_real_preimage_halfUnitCube_of_rank_eq`, `Matrix.inv_sqrt_det_transpose_mul_le_integral_indicator_halfUnitCube`, `Matrix.inv_sqrt_det_transpose_mul_le_integral_indicator_halfUnitCube_of_rank_eq`.
- **Concrete equality and strict inequality witnesses**: `Matrix.vaaler_identity_fin_two_witness`, `Matrix.allOnesCol`, `Matrix.allOnesCol_def`, `Matrix.allOnesCol_apply`, `Matrix.vaaler_strict_fin_two_witness`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Vaaler 1979](https://doi.org/10.2140/pjm.1979.83.543), *A geometric inequality with applications to linear forms*


### Multi-Point Blichfeldt Principles and Van der Corput's Convex Body Theorem

`PaperLib.NumberTheory.GeometryOfNumbers.VanDerCorput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/VanDerCorput.lean) · 47 public theorems · 4 definitions · 953 lines

This module develops orbit hit sets, orbit multiplicities, Blichfeldt's exact integral multiplicity identity, the multi-point Blichfeldt pigeonhole principle, the Freiman–Cauchy–Davenport difference bound and antipodal-free subset decomposition in linearly ordered additive commutative groups and arbitrary real vector spaces, Van der Corput's convex body theorem (in both strict-inequality and compact non-strict forms), the integer-lattice specialization on `η → ℝ`, and the planar open rectangle sharpness witness on `Fin 2 → ℝ`.

**Main declarations**

- `MeasureTheory.orbitHitSet`, `MeasureTheory.orbitMultiplicity`: the set `{g : L | g +ᵥ z ∈ s}` of group elements translating `z` into `s`, and its extended cardinality in `ℕ∞`.
- `MeasureTheory.orbitHitSetVAddEquiv`, `MeasureTheory.orbitMultiplicity_vadd`, `MeasureTheory.subset_orbitHitSet_iff_mem_iInter`: right-translation bijection on orbit hit sets, `L`-invariance of orbit multiplicity, and translate-intersection duality.
- `MeasureTheory.tsum_indicator_one_vadd_eq_orbitMultiplicity`, `MeasureTheory.IsAddFundamentalDomain.setLIntegral_tsum_indicator_one_vadd`, `MeasureTheory.IsAddFundamentalDomain.setLIntegral_orbitMultiplicity`: Blichfeldt's pointwise and integral multiplicity identities over an additive fundamental domain.
- `MeasureTheory.exists_mem_lt_orbitMultiplicity`, `MeasureTheory.exists_finset_card_eq_nonempty_biInter_vadd`, `MeasureTheory.exists_finset_card_eq_sub_mem_sub`, `MeasureTheory.exists_finset_card_eq_zero_notMem_mem_sub`: multi-point Blichfeldt pigeonhole principles in coset-multiplicity, translate-intersection, and difference-set forms.
- `Finset.exists_finset_pos_sub_and_disjoint_neg_of_card_eq`, `Finset.two_mul_card_sub_one_le_card_sub_of_linearOrder`, `Finset.exists_finset_antipodalFree_sub_of_card_eq_real`, `Finset.exists_finset_two_mul_add_one_sub_of_card_eq_real`, `Finset.two_mul_card_sub_one_le_card_sub_real`: Freiman–Cauchy–Davenport difference-set lower bounds and antipodal-free decompositions in linearly ordered additive commutative groups and arbitrary real vector spaces.
- `MeasureTheory.exists_finset_antipodalFree_mem_lattice_of_measure_mul_two_pow_lt_measure`, `MeasureTheory.exists_finset_two_mul_add_one_mem_lattice_of_measure_mul_two_pow_lt_measure`, `MeasureTheory.two_mul_add_one_le_encard_inter_lattice_of_measure_mul_two_pow_lt_measure`, `MeasureTheory.exists_finset_antipodalFree_mem_lattice_of_measure_mul_two_pow_le_measure`: Van der Corput's convex body theorem in strict-inequality and compact non-strict forms.
- `MeasureTheory.exists_finset_antipodalFree_int_vec_mem_of_mul_two_pow_le_volume`, `MeasureTheory.planarOpenRect`, `MeasureTheory.volume_planarOpenRect`, `MeasureTheory.finite_and_ncard_int_vec_mem_planarOpenRect`: integer-lattice Van der Corput specialization on `η → ℝ` and the planar open rectangle sharpness witness on `Fin 2 → ℝ`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*


### Inhomogeneous Minima, Jarník's Inequalities, Admissible Packings, and Lattice Voronoi Cells

`PaperLib.NumberTheory.GeometryOfNumbers.VoronoiCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GeometryOfNumbers/VoronoiCovering.lean) · 67 public theorems · 8 definitions · 989 lines

Flags: 3 formalization caveats

Inhomogeneous lattice approximation, admissible lattice packings, Jarník's transference inequalities, and Euclidean lattice Voronoi tessellations on `Mathlib`, `TauCeti`, and `PaperLib` carriers.

**Main declarations**

- `ZLattice.IsAdmissible`, `ZLattice.packingRadius`, `ZLattice.inhomogeneousGauge`, `ZLattice.coveringRadius`
- `ZLattice.voronoiCell`, `ZLattice.voronoiBody`, `ZLattice.isAddFundamentalDomain_voronoiCell`, `ZLattice.volume_voronoiCell_eq_covolume`
- `ZLattice.stdEuclideanLattice`, `ZLattice.stdPlanarLattice`, `ZLattice.packingRadius_eq_coveringRadius_stdEuclideanLattice_euclideanUnitCube`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Kannan & Lovász 1988](https://doi.org/10.2307/1971436), *Covering Minima and Lattice-Point-Free Convex Bodies*


