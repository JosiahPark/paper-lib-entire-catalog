# Bounded Symmetric Domain

Area `PaperLib.Geometry.BoundedSymmetricDomain` of DeepMind's PaperLib: 20 modules, 784 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BergmanBiholomorphism` | 24 | Biholomorphic Covariance, Zero Preservation, and Unit-Disk Bergman Kernels |
| `BergmanKernel` | 43 | Multivariate Bergman Spaces, Reproducing Kernels, and Product Multiplicativity |
| `HarishChandra` | 66 | Harish-Chandra Bounded Symmetric Domains, Curvature Pinching, and Scaled Products |
| `HarishChandraBergman` | 29 | Harish-Chandra Bergman Kernels, Rectangular Matrix Domains, and Proper Isometries |
| `HarishChandraPolydisk` | 18 | Polydisk Total Geodesy and the Rank-Two Contractive Matrix Domain |
| `HarishChandraProduct` | 10 | Binary `L²` Product Jordan Triples and Harish-Chandra Domains |
| `HermitianHalfSpace` | 140 | Type $\mathrm{I}_{n,n}$ Hermitian Upper Half-Space, Cayley Transform, and $\mathrm{U}(n,n)$ Action |
| `JordanTriple` | 65 | Positive Hermitian Jordan Triples, Tripotent Frames, and Classical Instances |
| `KahlerSubmanifold` | 74 | Kähler Connections, Holomorphic Second Fundamental Forms, and the Gauss Equation |
| `MatrixBall` | 36 | Rank-Two Classical Matrix Ball Bounded Symmetric Domain Model |
| `MatrixBallEmbedding` | 11 | Singular-Value Tripotent Frames and Mok's Nonstandard Matrix Ball Embedding |
| `ProductRigidity` | 20 | Rank Monotonicity and Metric Rigidity for Scaled Product Bounded Symmetric Domains |
| `RectangularMatrixAutomorphism` | 15 | Rectangular Matrix Ball SVD Frames and Potapov–Hua Automorphisms |
| `RectangularMatrixBall` | 40 | Rectangular Matrix Ball Bounded Symmetric Domain Model |
| `ReinhardtBasis` | 31 | $L^2$-Allowable Laurent Monomials and Bergman Orthonormal Bases on Reinhardt Domains |
| `ReinhardtBergman` | 30 | Pseudoconvex Reinhardt Domains and the Holomorphic Bergman Factor |
| `ReinhardtLaurent` | 36 | Punctured Reinhardt Domains, Laurent Monomials, and Global Laurent Expansions |
| `SesquiPolynomial` | 20 | Normalized Sesqui-Polynomials, Potential Rigidity, and Chan–Mok Integrality |
| `ShilovBoundary` | 55 | Shilov Boundary of Type-I Rectangular Matrix Domains |
| `UnitBall` | 21 | Complex Hilbert Unit Ball Bounded Symmetric Domain Model |

### Biholomorphic Covariance, Zero Preservation, and Unit-Disk Bergman Kernels

`PaperLib.Geometry.BoundedSymmetricDomain.BergmanBiholomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/BergmanBiholomorphism.lean) · 24 public theorems · 0 definitions · 959 lines

Develops the cross-domain biholomorphic transformation law `Complex.bergmanKernel_eq_of_isBiholomorphicOn`, continuous linear equivalence invariance `Complex.bergmanKernel_eq_comp_continuousLinearEquiv`, Haar measure scaling and isometric transfer, zero-preservation and non-vanishing invariance across biholomorphically equivalent open domains in finite-dimensional complex inner product spaces, volume coincidence for `PiLp 2` products, removable isolated point singularities for $L^2$ planar holomorphic functions, explicit unit-disk and punctured-unit-disk Bergman kernels, and `[Nontrivial]` / sharpness witnesses.

**Main declarations**

- `Complex.det_fderiv_ne_zero_of_isBiholomorphicOn`, `Complex.PartialBiholomorphism.det_fderiv_ne_zero`, `Complex.bergmanKernel_eq_of_isBiholomorphicOn`, `Complex.bergmanKernel_of_partialBiholomorphism`, `Complex.bergmanKernel_eq_comp_continuousLinearEquiv`: nonvanishing of the complex Jacobian determinant for biholomorphic maps, cross-domain biholomorphic covariance, and measure-preserving continuous linear equivalence invariance.
- `Complex.bergmanKernel_smul`, `Complex.bergmanKernel_eq_inv_addHaarScalarFactor_mul`, `Complex.bergmanKernel_comp_linearIsometryEquiv`, `Complex.piLpMeasure_volume_eq`, `Complex.bergmanKernel_volume_piLp`: Haar measure scaling, linear-isometric volume invariance, and identification of `Complex.piLpMeasure` with Lebesgue `volume` on `PiLp 2`.
- `Complex.bergmanKernel_eq_zero_iff_of_isBiholomorphicOn`, `Complex.bergmanKernel_ne_zero_iff_of_isBiholomorphicOn`, `Complex.exists_bergmanKernel_eq_zero_iff_of_isBiholomorphicOn`, `Complex.forall_bergmanKernel_ne_zero_iff_of_isBiholomorphicOn`, `Complex.exists_bergmanKernel_eq_zero_iff_of_isBiholomorphicEquiv`, `Complex.forall_bergmanKernel_ne_zero_iff_of_isBiholomorphicEquiv`: pointwise and global preservation of zeros and non-vanishing of the Bergman kernel under biholomorphic maps and equivalences across arbitrary additive Haar measures.
- `Complex.exists_differentiableOn_eqOn_of_memLp_diff_singleton`, `Complex.bergmanKernel_diff_singleton`, `Complex.bergmanKernel_unitDisk_eq_inv_pi_mul`, `Complex.bergmanKernel_unitDisk_ne_zero`, `Complex.bergmanKernel_puncturedUnitDisk`, `Complex.bergmanKernel_puncturedUnitDisk_ne_zero`: removable isolated point singularities for $L^2$ planar holomorphic functions and explicit non-vanishing Bergman kernels on the unit disk and punctured unit disk.
- `Complex.exists_bergmanKernel_of_isBiholomorphicOn_det_ne_one`, `Complex.exists_not_bergmanKernel_of_surjOn_det_ne_zero`: `[Nontrivial]` non-vacuity and injectivity-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Biholomorphic Jacobian-determinant covariance of the Bergman kernel, singleton removal invariance, and explicit unit-disk kernel. (5 declarations; Bergman 1950; Krantz 2001; Jarnicki & Pflug 1993)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*; [Bergman 1950](https://doi.org/10.1090/surv/005), *The Kernel Function and Conformal Mapping*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*


### Multivariate Bergman Spaces, Reproducing Kernels, and Product Multiplicativity

`PaperLib.Geometry.BoundedSymmetricDomain.BergmanKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/BergmanKernel.lean) · 43 public theorems · 10 definitions · 963 lines

Multivariate Bergman Hilbert spaces `Complex.bergmanSpace`, balanced-domain and solid-ball mean value formulas, reproducing Bergman kernels `Complex.bergmanKernel`, Riesz uniqueness, automorphism transformation laws, `PiLp 2` product Haar measures `Complex.piLpMeasure`, product Bergman kernel multiplicativity, and the Bergman Kähler potential and Levi metric.

**Main declarations**

- `Complex.bergmanSpace`, `Complex.BergmanSpace.representative`, `Complex.BergmanSpace.of`, `Complex.BergmanSpace.isClosed`, `Complex.bergmanEvalCLM`, `Complex.integral_balanced_eq_measureReal_smul`, `Complex.integral_ball_eq_measureReal_smul`.
- `Complex.bergmanKernel`, `Complex.bergmanKernel_conj_symm`, `Complex.differentiableOn_bergmanKernel_left`, `Complex.integral_bergmanKernel_mul_eq`, `Complex.eq_bergmanKernel_of_reproducing`, `Complex.re_bergmanKernel_self_pos`, `Complex.bergmanKernel_zero_right`, `Complex.bergmanKernel_of_automorphism`.
- `Complex.piLpMeasure`, `Complex.bergmanKernel_piLp`, `Complex.bergmanPotential`, `Complex.bergmanMetric`.

**Literature-linked results**

- *theorem, exact match* — Multivariate Bergman space, continuous point-evaluation functional, reproducing Bergman kernel, potential, and Bergman metric. (5 declarations; Bergman 1950; Krantz 2001; Jarnicki & Pflug 1993)
- *theorem, exact match* — Positivity on the diagonal, automorphism covariance, and product multiplicativity of the Bergman kernel. (4 declarations; Bergman 1950; Krantz 2001; Jarnicki & Pflug 1993)

**Sources**: [Bergman 1950](https://doi.org/10.1090/surv/005), *The Kernel Function and Conformal Mapping*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*; [Kobayashi 1998](https://doi.org/10.1007/978-3-662-03582-5), *Hyperbolic Complex Spaces*


### Harish-Chandra Bounded Symmetric Domains, Curvature Pinching, and Scaled Products

`PaperLib.Geometry.BoundedSymmetricDomain.HarishChandra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/HarishChandra.lean) · 66 public theorems · 10 definitions · 1,100 lines

Peirce cubic and spectral box-orthogonality lemmas on `Complex.HermitianJordanTriple`, Harish-Chandra bounded symmetric domains `PaperLib.Complex.HarishChandraDomain` with canonical Kähler potential metrics via upstream `TauCeti.leviForm`, holomorphic sectional curvature pinching bounds, joint-Peirce spin-element irreducibility `PaperLib.Complex.HarishChandraDomain.IsIrreducible`, Hilbert unit-ball and unit-disk models, and `L²` scaled products (`PaperLib.Complex.piLpDomain`, `PaperLib.Complex.scaledProductPotential`, `PaperLib.Complex.scaledProductMetric`), proved under standard Lean axioms. Polydisks, `matrixTwoHarishChandraDomain`, and binary products `prodHarishChandraDomain` live in `HarishChandraPolydisk` / `HarishChandraProduct`.

**Main definitions**

- `PaperLib.Complex.HarishChandraDomain`: axiomatic Harish-Chandra bounded symmetric domain packaging a positive Hermitian Jordan triple, spectral unit ball, rank, sesqui-polynomial generic norm, Peirce-one dimension, and transitive biholomorphic symmetries.
- `PaperLib.Complex.HarishChandraDomain.genus`, `PaperLib.Complex.HarishChandraDomain.kahlerPotential`, `PaperLib.Complex.HarishChandraDomain.kahlerMetric`, `PaperLib.Complex.HarishChandraDomain.IsIrreducible`: genus, canonical Kähler potential and metric, and joint-Peirce spin-element irreducibility.
- `PaperLib.Complex.unitBallHarishChandraDomain`, `PaperLib.Complex.unitDiskHarishChandraDomain`, `PaperLib.Complex.piLpDomain`, `PaperLib.Complex.scaledProductPotential`, `PaperLib.Complex.scaledProductMetric`: rank-1 classical models and weighted `L²` products.

**Main results**

- `PaperLib.Complex.HermitianJordanTriple.isBoxOrthogonal_comm`, `PaperLib.Complex.HermitianJordanTriple.boxOp_eq_zero_comm`, `PaperLib.Complex.HermitianJordanTriple.IsUnitTripotent.boxOp_eq_zero_of_isBoxOrthogonal`, `PaperLib.Complex.HermitianJordanTriple.boxOp_sum_smul_self`, `PaperLib.Complex.HermitianJordanTriple.isBoxOrthogonal_of_sum_smul`.
- `PaperLib.Complex.leviForm_neg_apply_of_even`, `PaperLib.Complex.HarishChandraDomain.kahlerBisectionalCurvature_nonpos`, `PaperLib.Complex.HarishChandraDomain.neg_two_mul_sq_le_kahlerBisectionalCurvature_self`, `PaperLib.Complex.HarishChandraDomain.kahlerBisectionalCurvature_self_le_neg_two_div_rank_mul_sq`.
- `PaperLib.Complex.isKahlerPotentialMetricOn_scaledProductMetric`, `PaperLib.Complex.kahlerChristoffel_scaledProductMetric_apply`, `PaperLib.Complex.kahlerBisectionalCurvature_scaledProductMetric`.

**Literature-linked results**

- *theorem, exact match* — Harish-Chandra bounded symmetric domains with genus, canonical Kähler potential/metric, irreducibility, and scaled product metrics. (8 declarations; Harish-Chandra 1956; Harish-Chandra 1956; Mok 1989; Satake 1981)
- *theorem, exact match* — Nonpositivity and explicit curvature formula for canonical and scaled product Kähler metrics on Harish-Chandra domains. (5 declarations; Mok 1989; Mok 2012; Satake 1981)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Harish-Chandra 1956](https://doi.org/10.2307/2372481), *Representations of Semisimple Lie Groups, V*; [Harish-Chandra 1956](https://doi.org/10.2307/2372674), *Representations of Semisimple Lie Groups VI: Integrable and Square-Integrable Representations*; [Mok 2012](https://doi.org/10.4171/jems/343), *Extension of germs of holomorphic isometries up to normalizing constants with respect to the Bergman metric*


### Harish-Chandra Bergman Kernels, Rectangular Matrix Domains, and Proper Isometries

`PaperLib.Geometry.BoundedSymmetricDomain.HarishChandraBergman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/HarishChandraBergman.lean) · 29 public theorems · 1 definitions · 969 lines

Bergman kernel generic-norm formulas and Bergman–Kähler metric proportionality via the genus on `PaperLib.Complex.HarishChandraDomain` (with unit-ball and unit-disk specializations), product Bergman kernel and metric splitting on `PaperLib.Complex.piLpDomain`, the classical Type $\mathrm{I}_{p,q}$ rectangular contractive matrix Harish-Chandra domain `Complex.matrixHarishChandraDomain` and its irreducibility, and global generic-norm real-power identities and topological properness for holomorphic Kähler isometries between scaled direct products.

**Main declarations**

- `PaperLib.Complex.HarishChandraDomain.measureReal_domain_pos`, `PaperLib.Complex.HarishChandraDomain.bergmanKernel_self`, `PaperLib.Complex.HarishChandraDomain.genericNorm_ne_zero`, `PaperLib.Complex.HarishChandraDomain.bergmanKernel_eq`, `PaperLib.Complex.HarishChandraDomain.bergmanMetric_eq`, `Complex.bergmanMetric_unitBall`, `Complex.bergmanMetric_unitDisk`, `Complex.half_smul_bergmanMetric_unitDisk`.
- `Complex.bergmanKernel_piLpDomain`, `Complex.bergmanMetric_piLpDomain`, `Complex.half_smul_bergmanMetric_standardPolydisk`.
- `Complex.matrixHarishChandraDomain`, `Complex.isIrreducible_matrixHarishChandraDomain`.
- `Complex.IsHolomorphicIsometryOn.mapsTo`, `Complex.IsHolomorphicIsometryOn.prod_genericNorm_rpow_eq`, `Complex.IsHolomorphicIsometryOn.isProperMap_scaledProduct`, `Complex.exists_isProperMap_scaledProduct_witness`, `Complex.exists_not_isProperMap_scaledProduct_witness`.

**Literature-linked results**

- *theorem, exact match* — Type-I rectangular matrix ball realized as a Harish-Chandra bounded symmetric domain. (1 declaration; Hua 1963; Faraut & Korányi 1994; Mok 1989)
- *theorem, exact match* — Generic-norm Bergman kernel identity, irreducibility of rectangular matrix balls, and properness of holomorphic isometries into scaled products. (5 declarations; Faraut & Korányi 1994; Mok 2012; Mok 2016; Hua 1963)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Mok 2012](https://doi.org/10.4171/jems/343), *Extension of germs of holomorphic isometries up to normalizing constants with respect to the Bergman metric*; [Mok 2016](https://doi.org/10.1090/proc/13176), *Holomorphic isometries of the complex unit ball into irreducible bounded symmetric domains*


### Polydisk Total Geodesy and the Rank-Two Contractive Matrix Domain

`PaperLib.Geometry.BoundedSymmetricDomain.HarishChandraPolydisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/HarishChandraPolydisk.lean) · 18 public theorems · 5 definitions · 1,032 lines

Composition and coordinate-slice closure for totally geodesic holomorphic Kähler maps, maximal polydisk and minimal-disk total geodesy in `PaperLib.Complex.HarishChandraDomain`, and the irreducible rank-`2` contractive matrix model `Complex.matrixTwoHarishChandraDomain` ($D^{\mathrm{I}}_{2,2}$). Binary `L²` product domains live in `HarishChandraProduct`.

**Main declarations**

- `Complex.IsTotallyGeodesicHolomorphicMapOn.comp`, `Complex.isTotallyGeodesicHolomorphicMapOn_piLp_single`, `Complex.minimalDiskEmbedding`, `PaperLib.Complex.HarishChandraDomain.polydiskFrameEmbedding`, `Complex.standardPolydiskHarishChandraFamily`, `PaperLib.Complex.HarishChandraDomain.isTotallyGeodesicHolomorphicMapOn_polydiskFrameEmbedding`, `PaperLib.Complex.HarishChandraDomain.isTotallyGeodesicHolomorphicMapOn_minimalDiskEmbedding`.
- `Complex.matrixTwoHarishChandraDomain`, `Complex.isIrreducible_matrixTwoHarishChandraDomain`.

**Literature-linked results**

- *theorem, exact match* — Minimal disk embeddings, maximal polydisk frame embeddings, and the rank-two contractive matrix domain. (4 declarations; Harish-Chandra 1956; Mok 1989; Satake 1981)
- *theorem, exact match* — Total geodesy of polydisk factor embeddings and rank/genus/irreducibility invariants of the rank-two matrix domain. (5 declarations; Mok 1989; Satake 1981)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Harish-Chandra 1956](https://doi.org/10.2307/2372674), *Representations of Semisimple Lie Groups VI: Integrable and Square-Integrable Representations*


### Binary `L²` Product Jordan Triples and Harish-Chandra Domains

`PaperLib.Geometry.BoundedSymmetricDomain.HarishChandraProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/HarishChandraProduct.lean) · 10 public theorems · 4 definitions · 695 lines

Orthogonal `L²` direct-product positive Hermitian Jordan triples `Complex.prodJordanTriple` on `WithLp 2 (E₁ × E₂)`, equal-genus binary product Harish-Chandra bounded symmetric domains `Complex.prodHarishChandraDomain`, spin-element reducibility `Complex.not_isIrreducible_prodHarishChandraDomain`, and non-tautology witnesses for `PaperLib.Complex.HarishChandraDomain.IsIrreducible`.

**Main declarations**

- `Complex.prodJordanTriple`, `Complex.prodJordanTriple_triple_fst`, `Complex.prodJordanTriple_triple_snd`.
- `Complex.prodHarishChandraDomain`, `Complex.not_isIrreducible_prodHarishChandraDomain`, `Complex.exists_not_isIrreducible_harishChandraDomain_witness`.

**Literature-linked results**

- *theorem, exact match* — Binary L^2 product Hermitian Jordan triple and product Harish-Chandra bounded symmetric domain. (2 declarations; Satake 1981; Faraut & Korányi 1994)
- *theorem, exact match* — Additivity of rank and reducibility witness for binary products of Harish-Chandra domains. (4 declarations; Satake 1981; Mok 1989)

**Sources**: [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*


### Type $\mathrm{I}_{n,n}$ Hermitian Upper Half-Space, Cayley Transform, and $\mathrm{U}(n,n)$ Action

`PaperLib.Geometry.BoundedSymmetricDomain.HermitianHalfSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/HermitianHalfSpace.lean) · 140 public theorems · 21 definitions · 1,392 lines

For a finite index type `I`, this module develops the unbounded Siegel-type realization `Matrix.HermitianUpperHalfSpace I` of the Type $\mathrm{I}_{n,n}$ bounded symmetric domain, consisting of complex `I × I` matrices `W` whose Hermitian imaginary part `W.hermitianIm = (2i)⁻¹ • (W - Wᴴ)` is positive definite.

**Main declarations**

- `Matrix.hermitianRe`, `Matrix.hermitianIm`, `Matrix.isHermitian_hermitianRe`, `Matrix.isHermitian_hermitianIm`, `Matrix.hermitianRe_add_I_smul_hermitianIm`, `Matrix.eq_hermitianRe_and_eq_hermitianIm_of_isHermitian`, `Matrix.im_trace_conjTranspose_mul_mul_mul`: Cartesian Hermitian decomposition `W = W.hermitianRe + i • W.hermitianIm`, Hermitian congruence covariance, and quadratic trace identity `Im Tr(Xᴴ W X P) = Re Tr(Xᴴ Im_H(W) X P)` for Hermitian `P`.
- `Matrix.IsHermitianUpperHalf`, `Matrix.hermitianUpperHalfSpace`, `Matrix.HermitianUpperHalfSpace`, `Matrix.HermitianUpperHalfSpace.imagOne`: predicate, carrier set, bundled carrier, and basepoint `i • 1`.
- `Matrix.IsHermitianUpperHalf.pos_real_smul`, `Matrix.IsHermitianUpperHalf.smul_add_smul`, `Matrix.IsHermitianUpperHalf.add`, `Matrix.IsHermitianUpperHalf.add_of_isHermitian`, `Matrix.IsHermitianUpperHalf.conj_generalLinearGroup`, `Matrix.IsHermitianUpperHalf.isUnit`, `Matrix.IsHermitianUpperHalf.neg_inv`, `Matrix.HermitianUpperHalfSpace.weylInvEquiv`: conic combinations, Hermitian translations, `GL I ℂ` congruence, invertibility, and involutive Weyl inversion `W ↦ -W⁻¹`.
- `Matrix.IsSymm.hermitianIm_eq_map_im`, `Matrix.IsSiegelUpperHalf.isHermitianUpperHalf`, `Matrix.SiegelUpperHalfSpace.toHermitianUpperHalfSpace`, `Matrix.nonSymmHermitianUpperHalfWitness`: inclusion of `Matrix.SiegelUpperHalfSpace I` into `Matrix.HermitianUpperHalfSpace I` and strictness for `|I| ≥ 2`.
- `Matrix.cayleyToBall`, `Matrix.cayleyFromBall`, `Matrix.HermitianUpperHalfSpace.cayleyEquiv`, `Matrix.HermitianUpperHalfSpace.matrixBallEquiv`: Cayley bijection between `Matrix.HermitianUpperHalfSpace I` and `{Z : Matrix I I ℂ // (1 - Zᴴ * Z).PosDef}` (bridged for `I = Fin n` to `Complex.matrixBall n n`).
- `Matrix.splitUnitaryAct`, `Matrix.IsSplitSkewUnitary.isUnit_toBlocks₂₁_mul_add_toBlocks₂₂`, `Matrix.IsSplitSkewUnitary.hermitianIm_splitUnitaryAct`, `Matrix.IsSplitSkewUnitary.isHermitianUpperHalf_splitUnitaryAct`, `Matrix.splitUnitaryAct_one`, `Matrix.IsSplitSkewUnitary.splitUnitaryAct_mul`: fractional linear action `(A W + B)(C W + D)⁻¹` of split skew-unitary matrices `g ∈ U(I, I)` on `Matrix.HermitianUpperHalfSpace I`.

**Literature-linked results**

- *theorem, exact match* — Hermitian upper half-space Im(Z) > 0, conic/translation symmetries, and Weyl inversion. (6 declarations; Korányi & Wolf 1965; Siegel 1943; Satake 1981; Hua 1963)
- *theorem, exact match* — Group-action law of the split skew-unitary group U(n, n) on the Hermitian upper half-space. (5 declarations; Korányi & Wolf 1965; Siegel 1943; Satake 1981)

**Sources**: [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Korányi & Wolf 1965](https://doi.org/10.2307/1970616), *Realization of Hermitian Symmetric Spaces as Generalized Half-Planes*; [Siegel 1943](https://doi.org/10.2307/2371774), *Symplectic Geometry*


### Positive Hermitian Jordan Triples, Tripotent Frames, and Classical Instances

`PaperLib.Geometry.BoundedSymmetricDomain.JordanTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/JordanTriple.lean) · 65 public theorems · 13 definitions · 839 lines

This module formalizes positive Hermitian Jordan triples `Complex.HermitianJordanTriple` on complex inner product spaces, together with their box operators `boxOp`, quadratic representations `quadOp`, Bergman operators `bergmanOp`, unit tripotents `IsUnitTripotent`, and box-orthogonality `IsBoxOrthogonal`. We establish Hermitian self-adjointness, the positive-semidefinite Cauchy-Schwarz inequality, kernel and diagonal anisotropy equivalences, Hilbert orthonormality and mixed-triple vanishing for pairwise box-orthogonal unit tripotent frames, and instantiate the theory on complex Hilbert balls `Complex.unitBallJordanTriple`, positively weighted `L²` products `Complex.piLpJordanTriple`, and `2 × 2` complex matrices `Complex.matrixTwoJordanTriple`.

**Main declarations**

- `Complex.HermitianJordanTriple`: positive Hermitian Jordan triple on `E` with `triple`, `triple_symm`, `jordan_triple_id`, `inner_triple_left`, `re_inner_triple_self_nonneg`, and `triple_self_eq_zero`.
- `Complex.HermitianJordanTriple.boxOp`, `Complex.HermitianJordanTriple.quadOp`, `Complex.HermitianJordanTriple.bergmanOp`, `Complex.HermitianJordanTriple.IsUnitTripotent`, `Complex.HermitianJordanTriple.IsBoxOrthogonal`: fundamental operators and tripotent predicates.
- `Complex.HermitianJordanTriple.norm_inner_triple_self_sq_le`, `Complex.HermitianJordanTriple.inner_triple_self_eq_zero_iff`, `Complex.HermitianJordanTriple.orthonormal_of_isUnitTripotent`, `Complex.HermitianJordanTriple.triple_unitTripotent_eq_zero_of_not_all_eq`, `Complex.HermitianJordanTriple.triple_sum_of_isUnitTripotent`: positivity and frame structure.
- `Complex.unitBallJordanTriple`, `Complex.piLpJordanTriple`, `Complex.matrixTwoJordanTriple`, `Complex.matrixTwoTripotent₀`, `Complex.matrixTwoTripotent₁`: classical Jordan triples and explicit tripotent witnesses.

**Literature-linked results**

- *theorem, exact match* — Positive Hermitian Jordan triples, box/quadratic/Bergman operators, unit tripotents, and classical unit-ball and 2x2 matrix instances. (8 declarations; Satake 1981; Faraut & Korányi 1994)
- *theorem, exact match* — Positivity, Jordan triple commutator identity, and orthogonal rank-one tripotent frame in M_2(C). (4 declarations; Satake 1981; Faraut & Korányi 1994)

**Sources**: [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*


### Kähler Connections, Holomorphic Second Fundamental Forms, and the Gauss Equation

`PaperLib.Geometry.BoundedSymmetricDomain.KahlerSubmanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/KahlerSubmanifold.lean) · 74 public theorems · 12 definitions · 1,018 lines

Kähler potential metrics, Chern–Kähler Christoffel operators, holomorphic second fundamental forms, totally geodesic holomorphic maps, Kähler geodesics, and the pointwise Kähler Gauss equation.

**Main declarations**

- `Complex.wirtingerDeriv`, `Complex.wirtingerBarDeriv`, `Complex.metricOp`, `Complex.kahlerChristoffel`, `Complex.holomorphicSecondFundForm`, `Complex.kahlerBisectionalCurvature`, `Complex.IsKahlerPotentialMetricOn`, `Complex.IsHolomorphicIsometryOn`, `Complex.IsTotallyGeodesicHolomorphicMapOn`, `Complex.IsKahlerGeodesicOn`, and `Complex.holomorphicSecondFundForm_symm`.

**Literature-linked results**

- *theorem, exact match* — Wirtinger derivatives, Kähler potential metrics, holomorphic isometries, second fundamental form, bisectional curvature, and total geodesy. (9 declarations; Mok 1989; Kobayashi 1987)
- *theorem, exact match* — Kähler Gauss equation showing decrease of holomorphic bisectional curvature on complex submanifolds and biholomorphic curvature invariance. (4 declarations; Mok 1989; Kobayashi 1987)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Kobayashi 1998](https://doi.org/10.1007/978-3-662-03582-5), *Hyperbolic Complex Spaces*


### Rank-Two Classical Matrix Ball Bounded Symmetric Domain Model

`PaperLib.Geometry.BoundedSymmetricDomain.MatrixBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/MatrixBall.lean) · 36 public theorems · 8 definitions · 952 lines

Concrete complex-analytic, contractive operator-norm, Bergman–Kähler, origin curvature, and Potapov–Hua involutive Möbius automorphism geometry of the rank-`2` classical matrix domain `Complex.matrixTwoBall` ($D^{\mathrm{I}}_{2,2}$).

**Main declarations**

- `Complex.toMatrixTwo`, `Complex.matrixTwoGenericNorm`, `Complex.matrixTwoBall`, `Complex.matrixTwoPotential`, `Complex.posHermSqrt2`, `Complex.matrixTwoMobius`.
- `Complex.mem_matrixTwoBall_iff_norm_toEuclideanLin_lt_one`, `Complex.isOpen_matrixTwoBall`, `Complex.isBounded_matrixTwoBall`, `Complex.balanced_matrixTwoBall`, `Complex.convex_matrixTwoBall`
- `Complex.leviForm_matrixTwoPotential_zero`, `Complex.re_leviForm_matrixTwoPotential_pos`, `Complex.re_leviForm_leviForm_matrixTwoPotential_zero`, `Complex.isBiholomorphicOn_matrixTwoMobius`, `Complex.leviForm_matrixTwoPotential_matrixTwoMobius`

**Literature-linked results**

- *theorem, exact match* — Rank-two matrix ball, generic norm det(I - Z* Z), canonical Kähler potential, and transitive Möbius involutions. (5 declarations; Hua 1963; Siegel 1943; Mok 1989)
- *theorem, exact match* — Involutivity, biholomorphicity, and Kähler-metric invariance of Möbius transformations on the 2x2 matrix ball. (5 declarations; Hua 1963; Mok 1989)

**Sources**: [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Siegel 1943](https://doi.org/10.2307/2371774), *Symplectic Geometry*


### Singular-Value Tripotent Frames and Mok's Nonstandard Matrix Ball Embedding

`PaperLib.Geometry.BoundedSymmetricDomain.MatrixBallEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/MatrixBallEmbedding.lean) · 11 public theorems · 2 definitions · 332 lines

Singular-value minimal-tripotent decomposition and rank-`2` bound on `Complex.matrixTwoBall`, together with Mok's explicit degree-`2` nonstandard holomorphic isometric embedding of the unit disk `Metric.ball (0 : ℂ) 1` into `Complex.matrixTwoBall` ($D^{\mathrm{I}}_{2,2}$).

**Main declarations**

- `Complex.exists_matrixTwoBall_svd_tripotents`, `Complex.matrixTwo_tripotent_rank_le_two`.
- `Complex.mokNonstandardDiskToMatrixTwo`, `Complex.matrixTwoGenericNorm_mokNonstandardDiskToMatrixTwo`, `Complex.mokNonstandardDiskToMatrixTwo_mem_matrixTwoBall`, `Complex.leviForm_matrixTwoPotential_mokNonstandardDiskToMatrixTwo`, `Complex.fderiv_fderiv_mokNonstandardDiskToMatrixTwo_zero_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Mok's nonstandard holomorphic isometric embedding of the unit disk into the rank-two matrix ball. (1 declaration; Mok 2012; Mok 2016; Mok 1989)
- *theorem, exact match* — SVD tripotent frame existence and verification that Mok's disk embedding is a non-totally-geodesic holomorphic isometry. (4 declarations; Mok 2012; Mok 2016; Hua 1963)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Mok 2012](https://doi.org/10.4171/jems/343), *Extension of germs of holomorphic isometries up to normalizing constants with respect to the Bergman metric*; [Mok 2016](https://doi.org/10.1090/proc/13176), *Holomorphic isometries of the complex unit ball into irreducible bounded symmetric domains*


### Rank Monotonicity and Metric Rigidity for Scaled Product Bounded Symmetric Domains

`PaperLib.Geometry.BoundedSymmetricDomain.ProductRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/ProductRigidity.lean) · 20 public theorems · 3 definitions · 1,021 lines

Coordinatewise symmetries on `L²` products of Harish-Chandra domains, zero-curvature Gauss–orthogonality, rank monotonicity, equal-rank and higher-rank total geodesy, and witnesses.

**Main declarations**

- `Complex.piLpSymmetry`, `Complex.fderiv_piLpSymmetry_apply`, `Complex.isBiholomorphicOn_piLpSymmetry`, `Complex.fderiv_piLpSymmetry_bijective`, `Complex.isHolomorphicIsometryOn_piLpSymmetry`, `Complex.isTotallyGeodesicHolomorphicMapOn_iff_piLpSymmetry_origin`, `Complex.isTotallyGeodesicHolomorphicMapOn_of_forall_map_zero`.
- `Complex.IsHolomorphicIsometryOn.secondFundForm_zero_and_isBoxOrthogonal_symmetry`, `Complex.IsHolomorphicIsometryOn.secondFundForm_zero_and_isBoxOrthogonal`, `Complex.IsHolomorphicIsometryOn.holomorphicSecondFundForm_single_of_ne`.
- `Complex.sum_rank_le_of_isHolomorphicIsometryOn`, `Complex.isTotallyGeodesicHolomorphicMapOn_of_sum_rank_eq`, `Complex.isTotallyGeodesicHolomorphicMapOn_polydisk_of_rank_eq`, `Complex.isTotallyGeodesicHolomorphicMapOn_of_forall_two_le_rank`.
- `Complex.exists_equal_rank_isTotallyGeodesic_witness`, `Complex.exists_higher_rank_unequal_isTotallyGeodesic_witness`, `Complex.exists_unequal_rank_not_isTotallyGeodesic_witness`.

**Literature-linked results**

- *theorem, exact match* — Geodesic symmetry on a finite L^2 product of Harish-Chandra bounded symmetric domains. (1 declaration; Mok 1989; Mok 2012; Mok 2016)
- *theorem, exact match* — Rank monotonicity under holomorphic isometries and total geodesy in equal-rank and higher-rank regimes. (4 declarations; Mok 1989; Mok 2012; Mok 2016)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Mok 2012](https://doi.org/10.4171/jems/343), *Extension of germs of holomorphic isometries up to normalizing constants with respect to the Bergman metric*; [Mok 2016](https://doi.org/10.1090/proc/13176), *Holomorphic isometries of the complex unit ball into irreducible bounded symmetric domains*


### Rectangular Matrix Ball SVD Frames and Potapov–Hua Automorphisms

`PaperLib.Geometry.BoundedSymmetricDomain.RectangularMatrixAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/RectangularMatrixAutomorphism.lean) · 15 public theorems · 3 definitions · 1,026 lines

Singular-value minimal-tripotent decompositions, involutive Potapov–Hua Möbius automorphisms, Kähler–Bergman metric invariance, basepoint complex Jacobian modulus, and fourth-order origin Levi curvature for `Complex.matrixBall p q` on `EuclideanSpace ℂ (Fin p × Fin q)`.

**Main declarations**

- `Complex.exists_matrixBall_svd_tripotents`: singular-value decomposition along `min p q` pairwise box-orthogonal unit tripotents characterizing `Complex.matrixBall p q`.
- `Complex.matrixMobius`, `Complex.matrixGenericNorm_matrixMobius`, `Complex.isBiholomorphicOn_matrixMobius`: involutive Potapov–Hua Möbius automorphisms of `Complex.matrixBall p q` built via `CFC.sqrt` defect operators.
- `Complex.leviForm_matrixPotential_matrixMobius`, `Complex.re_leviForm_matrixPotential_pos`, `Complex.norm_det_fderiv_matrixMobius_sq`, `Complex.re_leviForm_leviForm_matrixPotential_zero`: Kähler metric invariance, strict plurisubharmonicity, basepoint Jacobian modulus `N(A, A) ^ (-(p + q))`, and fourth-order origin Levi curvature `Re ⟪V, {U, U, V}⟫_ℂ`.

**Literature-linked results**

- *theorem, exact match* — Potapov-Hua fractional-linear Möbius involution on the rectangular p x q matrix ball. (1 declaration; Hua 1963; Siegel 1943; Satake 1981)
- *theorem, exact match* — Involutivity, biholomorphicity, Kähler invariance, and Jacobian determinant formula for Potapov-Hua automorphisms. (6 declarations; Hua 1963; Satake 1981)

**Sources**: [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Siegel 1943](https://doi.org/10.2307/2371774), *Symplectic Geometry*


### Rectangular Matrix Ball Bounded Symmetric Domain Model

`PaperLib.Geometry.BoundedSymmetricDomain.RectangularMatrixBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/RectangularMatrixBall.lean) · 40 public theorems · 10 definitions · 1,051 lines

Classical Type $\mathrm{I}_{p,q}$ contractive matrix ball `Complex.matrixBall p q` on `EuclideanSpace ℂ (Fin p × Fin q)` (`Matrix (Fin p) (Fin q) ℂ` via `Complex.toMatrix p q`), Jordan triple `Complex.matrixJordanTriple p q`, generic norm `Complex.matrixGenericNorm p q`, Kähler potential `Complex.matrixPotential p q`, rank bound `min p q`, frame generic norm, and Peirce spin.

**Main declarations**

- `Complex.toMatrix`, `Complex.matrixJordanTriple`: Frobenius matrix isomorphism and Jordan triple.
- `Complex.matrixGenericNorm`, `Complex.det_matrixJordanTriple_bergmanOp`, `Complex.isSesquiPolynomial_matrixGenericNorm`: generic norm, Bergman determinant, sesqui-form.
- `Complex.matrixBall`, `Complex.matrixPotential`, `Complex.leviForm_matrixPotential_zero`: contractive ball, defect/operator equivalences, convexity, witnesses, potential, origin Levi form.
- `Complex.isUnitTripotent_matrixJordanTriple_iff`, `Complex.matrix_tripotent_rank_le_min`, `Complex.matrixGenericNorm_sum_isUnitTripotent`, `Complex.exists_matrixJordanTriple_spin_element`.

**Literature-linked results**

- *theorem, exact match* — Rectangular p x q matrix Jordan triple, generic norm det(I - Z* Z), contractive ball, and Bergman/Kähler potential. (5 declarations; Hua 1963; Satake 1981; Faraut & Korányi 1994)
- *theorem, exact match* — Characterization of minimal tripotents as rank-one partial isometries and generic norm evaluation on orthogonal tripotent sums. (4 declarations; Hua 1963; Satake 1981)

**Sources**: [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*


### $L^2$-Allowable Laurent Monomials and Bergman Orthonormal Bases on Reinhardt Domains

`PaperLib.Geometry.BoundedSymmetricDomain.ReinhardtBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/ReinhardtBasis.lean) · 31 public theorems · 4 definitions · 1,435 lines

Euclidean-space bridges (`Complex.mem_image_ofLp_iff`, `Complex.isReinhardt_image_ofLp_iff`, `Complex.restrict_puncturedReinhardt_eq`), $L^2$-allowable Laurent multi-indices `Complex.l2Allowable` (proving $L^2$-integrability on an open domain prevents vanishing along coordinates with negative exponents), Bergman monomials `Complex.bergmanMonomial`, pairwise orthogonality on open Reinhardt domains, completeness and the canonical Hilbert basis `Complex.reinhardtBergmanBasis` for connected open Reinhardt domains `Ω ⊆ EuclideanSpace ℂ ι`, and the unconditionally convergent Bergman kernel Laurent expansion `Complex.bergmanKernel_eq_tsum_laurentMonomial`.

**Main declarations**

- `Complex.mem_image_ofLp_iff`, `Complex.isReinhardt_image_ofLp_iff`, `Complex.isOpen_image_ofLp_iff`, `Complex.isPreconnected_image_ofLp_iff`, `Complex.isConnected_image_ofLp_iff`, `Complex.volume_exists_coord_eq_zero`, `Complex.restrict_puncturedReinhardt_eq`: bridges between `EuclideanSpace ℂ ι` and `ι → ℂ`.
- `Complex.differentiableOn_laurentMonomial_lp`, `Complex.differentiableOn_laurentMonomial_of_nonneg`, `Complex.l2Allowable`, `Complex.forall_ne_zero_of_memLp_laurentMonomial`, `Complex.mem_l2Allowable_iff_memLp`, `Complex.mem_l2Allowable_iff_forall_ne_zero`, `Complex.bergmanMonomial`, `Complex.representative_bergmanMonomial`, `Complex.norm_sq_bergmanMonomial`, `Complex.norm_bergmanMonomial_pos`, `Complex.mem_l2Allowable_iff_exists_mem_bergmanSpace`: $L^2$-allowable indices and Bergman monomial elements.
- `Complex.inner_bergmanMonomial_eq_zero_of_ne`, `Complex.orthonormal_bergmanMonomial_unit`, `Complex.eq_zero_of_forall_inner_bergmanMonomial_eq_zero`, `Complex.reinhardtBergmanBasis`, `Complex.hasSum_reinhardtBergmanBasis`, `Complex.hasSum_bergmanKernel_laurentMonomial`, `Complex.bergmanKernel_eq_tsum_laurentMonomial`, `Complex.re_bergmanKernel_self_eq_tsum`: orthogonality, Hilbert-basis completeness, and Bergman kernel Laurent series.
- `Complex.nonneg_mem_l2Allowable_ball`, `Complex.not_mem_l2Allowable_ball_of_neg`, `Complex.mem_l2Allowable_annularPolydisc`: positive and negative $L^2$-allowable witnesses.

**Literature-linked results**

- *theorem, exact match* — Set of L^2-allowable multi-indices, normalized Laurent monomials, and orthonormal Bergman basis on a Reinhardt domain. (3 declarations; Jarnicki & Pflug 1993; Zwonek 2000; Bergman 1950)
- *theorem, exact match* — Series expansion of the Bergman kernel in normalized Laurent monomials on Reinhardt domains. (5 declarations; Jarnicki & Pflug 1993; Zwonek 2000; Krantz 2001)

**Sources**: [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Bergman 1950](https://doi.org/10.1090/surv/005), *The Kernel Function and Conformal Mapping*; [Zwonek 2000](https://doi.org/10.4064/dm388-0-1), *Completeness, Reinhardt domains and the method of complex geodesics in the theory of invariant functions*


### Pseudoconvex Reinhardt Domains and the Holomorphic Bergman Factor

`PaperLib.Geometry.BoundedSymmetricDomain.ReinhardtBergman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/ReinhardtBergman.lean) · 30 public theorems · 7 definitions · 1,485 lines

Characterization of pseudoconvex Reinhardt domains in $\mathbb{C}^n$ via logarithmic convexity and weak relative completeness (Jarnicki--Pflug), identification of the Reinhardt multiplication shadow $\widetilde{\Omega} = \{z \odot \bar{w} : z, w \in \Omega\}$ with the Reinhardt square $\Omega^{(2)}$, and holomorphicity and zero-set correspondence for the Bergman kernel holomorphic factor $k_\Omega$.

**Main declarations**

- `Complex.IsWeaklyRelativelyComplete` and coordinate-update / complete-Reinhardt API.
- `Complex.isPseudoconvex_iff_isLogConvex_and_isWeaklyRelativelyComplete` and its `EuclideanSpace ℂ ι` corollary.
- `Complex.reinhardtProdMap`, `Complex.reinhardtMulShadow`, `Complex.reinhardtPower`, `Complex.reinhardtPower_two_subset_reinhardtMulShadow`, and `Complex.reinhardtMulShadow_eq_reinhardtPower_two`.
- `Complex.reinhardtHolomorphicFactor`, `Complex.bergmanKernel_eq_reinhardtHolomorphicFactor`, `Complex.differentiableOn_reinhardtHolomorphicFactor`, `Complex.differentiableOn_reinhardtHolomorphicFactor_mulShadow`, `Complex.bergmanKernel_zeroSet_eq_preimage_reinhardtHolomorphicFactor`, and `Complex.exists_bergmanKernel_eq_zero_iff_exists_reinhardtHolomorphicFactor_eq_zero`.
- Examples and sharpness results on Euclidean unit balls, `lShapedReinhardt 1 2`, and the punctured unit bidisc.

**Literature-linked results**

- *theorem, exact match* — Weak relative completeness, multiplicative shadow domain, and holomorphic factor governing Bergman-kernel zeros on Reinhardt domains. (5 declarations; Jarnicki & Pflug 1993; Zwonek 2000; Hörmander 1973)
- *theorem, exact match* — Characterization of pseudoconvex Reinhardt domains and reduction of Bergman-kernel zeros to zeros of the holomorphic factor. (4 declarations; Jarnicki & Pflug 1993; Zwonek 2000)

**Sources**: [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Zwonek 2000](https://doi.org/10.4064/dm388-0-1), *Completeness, Reinhardt domains and the method of complex geodesics in the theory of invariant functions*


### Punctured Reinhardt Domains, Laurent Monomials, and Global Laurent Expansions

`PaperLib.Geometry.BoundedSymmetricDomain.ReinhardtLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/ReinhardtLaurent.lean) · 36 public theorems · 4 definitions · 1,248 lines

Punctured coordinate loci `Complex.puncturedReinhardt` (removing coordinate hyperplanes from an open connected Reinhardt domain preserves connectedness and logarithmic-profile connectedness), multivariate Laurent monomials `Complex.laurentMonomial`, and multivariate Cauchy–Laurent coefficients `Complex.cauchyLaurentCoeff` / `Complex.reinhardtLaurentCoeff` with radius invariance and global unconditionally convergent Laurent expansions on punctured connected open Reinhardt domains.

**Main declarations**

- `Complex.puncturedReinhardt`, `Complex.isOpen_puncturedReinhardt`, `Complex.isReinhardt_puncturedReinhardt`, `Complex.isPreconnected_puncturedReinhardt`, `Complex.nonempty_puncturedReinhardt_of_isOpen`, `Complex.isConnected_puncturedReinhardt`, `Complex.subset_closure_puncturedReinhardt_of_isOpen`, `Complex.isPreconnected_logProfile_of_isReinhardt`, `Complex.isConnected_logProfile_of_isReinhardt`: punctured Reinhardt loci, connectedness across coordinate hyperplanes, density, and logarithmic-profile connectedness.
- `Complex.laurentMonomial`, `Complex.laurentMonomial_zero`, `Complex.laurentMonomial_add`, `Complex.laurentMonomial_mul_conj`, `Complex.norm_laurentMonomial`, `Complex.differentiableAt_laurentMonomial`, `Complex.differentiableOn_laurentMonomial`: multivariate Laurent monomials and complex differentiability.
- `Complex.cauchyLaurentCoeff`, `Complex.cauchyLaurentCoeff_natCast`, `Complex.norm_cauchyLaurentCoeff_le`, `Complex.cauchyLaurentCoeff_laurentMonomial`, `Complex.cauchyLaurentCoeff_eq_of_hasSum_torus`, `Complex.cauchyLaurentCoeff_eq_of_isReinhardt`, `Complex.hasSum_cauchyLaurentCoeff_of_isReinhardt`, `Complex.summable_norm_cauchyLaurentCoeff_of_isReinhardt`: multivariate Cauchy–Laurent coefficients on `Fin n → ℂ`.
- `Complex.reinhardtLaurentCoeff`, `Complex.reinhardtLaurentCoeff_eq_of_isReinhardt`, `Complex.hasSum_reinhardtLaurentCoeff_of_isReinhardt`, `Complex.summable_norm_reinhardtLaurentCoeff_of_isReinhardt`, `Complex.reinhardtLaurentCoeff_eq_of_hasSum_torus`: radius-invariant multivariate Cauchy–Laurent coefficients and global unconditional Laurent expansion on punctured connected open Reinhardt domains in `ι → ℂ`.
- `Complex.exists_mem_and_not_mem_puncturedReinhardt_ball`, `Complex.cauchyLaurentCoeff_neg_one_witness`: non-vacuity and Laurent coefficient separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Punctured Reinhardt domain (avoiding coordinate hyperplanes), Laurent monomials, and Cauchy-torus Laurent coefficients. (4 declarations; Hörmander 1973; Krantz 2001)
- *theorem, exact match* — Radius-independence, absolute convergence, and uniqueness of multivariate Laurent expansions on Reinhardt domains. (4 declarations; Hörmander 1973; Krantz 2001)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*


### Normalized Sesqui-Polynomials, Potential Rigidity, and Chan–Mok Integrality

`PaperLib.Geometry.BoundedSymmetricDomain.SesquiPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/SesquiPolynomial.lean) · 20 public theorems · 1 definitions · 943 lines

Normalized sesqui-polynomial kernels `Complex.IsSesquiPolynomial` on complex normed spaces, closure laws and classical Bergman denominators, global Kähler potential and real-power product rigidity on open balanced domains, local bivariate disk power identities, and Chan–Mok exponent integrality.

**Main declarations**

- `Complex.IsSesquiPolynomial`, `Complex.IsSesquiPolynomial.contDiff_diag`, `Complex.IsSesquiPolynomial.comp_clm`, `Complex.IsSesquiPolynomial.mul`: sesqui-polynomial API.
- `Complex.isSesquiPolynomial_one_sub_inner`, `Complex.isSesquiPolynomial_det_one_sub_matrixTwo`: classical Bergman denominators.
- `Complex.eq_and_prod_rpow_eq_of_leviForm_sum_neg_log_eq`, `Complex.sesquiPolynomial_disk_re_and_bivariate_eq_of_leviForm_eq`: potential and disk rigidity.
- `Complex.exists_nat_eq_of_sesquiPolynomial_disk_power`, `Complex.exists_nat_eq_of_leviForm_neg_log_sesquiPolynomial`: Chan–Mok exponent integrality.

**Literature-linked results**

- *theorem, exact match* — Normalized Hermitian sesqui-polynomial predicate (generic-norm model class). (1 declaration; Mok 2012; Mok 2016; Mok 1989)
- *theorem, exact match* — Functional equation and natural-number integrality of scaling exponents arising from Levi-form equality of -log of sesqui-polynomials. (4 declarations; Mok 2012; Mok 2016)

**Sources**: [Mok 1989](https://doi.org/10.1142/0773), *Metric Rigidity Theorems on Hermitian Locally Symmetric Manifolds*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Mok 2012](https://doi.org/10.4171/jems/343), *Extension of germs of holomorphic isometries up to normalizing constants with respect to the Bergman metric*; [Mok 2016](https://doi.org/10.1090/proc/13176), *Holomorphic isometries of the complex unit ball into irreducible bounded symmetric domains*


### Shilov Boundary of Type-I Rectangular Matrix Domains

`PaperLib.Geometry.BoundedSymmetricDomain.ShilovBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/ShilovBoundary.lean) · 55 public theorems · 8 definitions · 933 lines

This module develops the topological closure, row-coisometric Shilov boundary, unitary transitivity, Potapov–Hua fractional-linear boundary extension, and vector-valued Shilov boundary maximum modulus principle for the classical Type-$\mathrm{I}$ rectangular matrix domain `Matrix.typeIDomain r s` in `Matrix (Fin r) (Fin s) ℂ` equipped with the Frobenius norm.

**Main declarations**

- `Matrix.typeIDomain`, `Matrix.closure_typeIDomain_eq`, `Matrix.isCompact_closure_typeIDomain`, `Matrix.norm_toEuclideanLin_le_of_mem_closure_typeIDomain`: open contractive rectangular matrix domain `{Z | (1 - Z * Zᴴ).PosDef}` and its compact positive-semidefinite closure `{Z | (1 - Z * Zᴴ).PosSemidef}`.
- `Matrix.shilovBoundary`, `Matrix.shilovBasepoint`, `Matrix.nonempty_shilovBoundary_iff`, `Matrix.exists_mul_unitary_eq_shilovBasepoint`: compact row-coisometric Shilov boundary `{Z | Z * Zᴴ = 1}`, standard partial-isometry basepoint, rank characterization `r ≤ s`, two-sided unitary invariance, and right-unitary transitivity.
- `Matrix.typeIMobius`, `Matrix.typeIMobiusDomain`, `Matrix.typeIMobiusDefectFactor`, `Matrix.differentiableOn_typeIMobius`, `Matrix.one_sub_typeIMobius_mul_conjTranspose`, `Matrix.mapsTo_typeIMobius_shilovBoundary`, `Matrix.typeIMobius_involutive_on_closure`: holomorphic extension of Potapov–Hua automorphisms across `closure (Matrix.typeIDomain r s)`, row-defect congruence formula, boundary preservation, and involution on the closure.
- `Matrix.norm_le_of_forall_mem_shilovBoundary`, `Matrix.norm_le_of_forall_mem_shilovBoundary_of_differentiableOn`: vector-valued Shilov boundary maximum modulus principle for `r ≤ s`, together with rank-bound sharpness for `s < r`.

**Literature-linked results**

- *theorem, exact match* — Type-I matrix domain, its Shilov boundary of isometric/unitary matrices, and transitive Möbius automorphisms. (4 declarations; Hua 1963; Korányi & Wolf 1965; Satake 1981)
- *theorem, exact match* — Preservation of the Shilov boundary under Möbius involutions and the Bergman-Shilov maximum modulus principle. (5 declarations; Hua 1963; Satake 1981)

**Sources**: [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Korányi & Wolf 1965](https://doi.org/10.2307/1970616), *Realization of Hermitian Symmetric Spaces as Generalized Half-Planes*


### Complex Hilbert Unit Ball Bounded Symmetric Domain Model

`PaperLib.Geometry.BoundedSymmetricDomain.UnitBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BoundedSymmetricDomain/UnitBall.lean) · 21 public theorems · 3 definitions · 408 lines

Concrete complex-analytic, Bergman–Kähler, curvature, and involutive Möbius automorphism geometry of the complex Hilbert unit ball `Metric.ball (0 : E) 1`.

**Main declarations**

- `Complex.unitBallPotential`, `Complex.unitBallGenericNorm`, `Complex.unitBallMobius`.
- `Complex.unitBall_open_bounded_convex_balanced`, `Complex.isCompact_unitBall_sublevel`, `Complex.contDiffOn_unitBallPotential`.
- `Complex.leviForm_unitBallPotential`, `Complex.leviForm_unitBallPotential_zero`, `Complex.re_leviForm_unitBallPotential_pos`, `Complex.re_leviForm_leviForm_unitBallPotential_zero`.
- `Complex.one_sub_norm_unitBallMobius_sq`, `Complex.unitBallMobius_unitBallMobius`, `Complex.isBiholomorphicOn_unitBallMobius`, `Complex.leviForm_unitBallPotential_unitBallMobius`.

**Literature-linked results**

- *theorem, exact match* — Complex Hilbert unit ball generic norm 1 - ||z||^2, canonical Kähler potential, and involutive Möbius automorphisms. (3 declarations; Rudin 1980; Bergman 1950; Krantz 2001)
- *theorem, exact match* — Rudin identity for 1 - ||phi_a(z)||^2, involutivity, biholomorphicity, and Bergman-metric invariance on the complex unit ball. (5 declarations; Rudin 1980; Krantz 2001)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Kobayashi 1998](https://doi.org/10.1007/978-3-662-03582-5), *Hyperbolic Complex Spaces*; [Bergman 1950](https://doi.org/10.1090/surv/005), *The Kernel Function and Conformal Mapping*


