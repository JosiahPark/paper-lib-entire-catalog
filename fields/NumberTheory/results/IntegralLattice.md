# Integral Lattice

Area `PaperLib.NumberTheory.IntegralLattice` of DeepMind's PaperLib: 29 modules, 743 public theorems, 164 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdelicGenus` | 45 | Adelic Orthogonal Double Cosets and Genus Class Bijections |
| `DiscriminantGenus` | 26 | Odd-Order Quadratic Refinements and Nikulin's Odd-Prime Discriminant Genus Criteria |
| `GlobalSplitting` | 21 | Global Hyperbolic Splitting Criteria and Rank-Bound Sharpness |
| `GrossKeating` | 81 | Gross--Keating Invariants of Nondegenerate `p`-Adic Quadratic Lattices |
| `HyperbolicSplitting` | 29 | Local Hyperbolic Splitting, Discriminant Torsion Length, and Congruence Refinement |
| `LatticeCovering/Basic` | 26 | Lattices in $\mathbb{Z}^2$, Congruence Subgroups, and Matrix Preimages |
| `LatticeCovering/Exclusion` | 7 | Structural Exclusion Criteria for Lattice Coverings of Length at Most Four |
| `LatticeCovering/LengthFour` | 20 | Classification of Minimal Lattice Coverings of Length at Most Four |
| `LatticeCovering/Minimal` | 14 | Minimal Lattice Coverings of $\mathbb{Z}^2$ |
| `LatticePointDiscrepancy/BorelSaddle` | 1 | Borel-Mean Exponential-Sum Asymptotic via Oscillatory Gamma–Laplace Saddle |
| `LatticePointDiscrepancy/BoundaryGraph` | 9 | Tilted Local Boundary Graphs and Support-Point Uniqueness in Dimension Three |
| `LatticePointDiscrepancy/ChartFourier` | 1 | Local Boundary-Cylinder Fourier Asymptotics |
| `LatticePointDiscrepancy/ConvexFourier` | 1 | Hlawka–Herz Fourier Asymptotics for Smooth Strictly Convex Bodies in Dimension Three |
| `LatticePointDiscrepancy/CosineResonator` | 36 | Finite-Window Cosine Resonance via Fejér–Riesz Products |
| `LatticePointDiscrepancy/GammaSaddle` | 15 | Mollified Poisson Summation and Oscillatory Gamma–Laplace Saddle Bounds |
| `LatticePointDiscrepancy/HafnerTransfer` | 32 | Hafner's Borel-Mean Omega-Transfer Principle |
| `LatticePointDiscrepancy/NowakBorelMean` | 17 | Nowak's Borel-Mean Asymptotic for Smooth Convex Lattice-Point Discrepancy |
| `LatticePointDiscrepancy/QuadraticPhase` | 2 | Two-Dimensional Quadratic and Definite Morse Stationary Phase |
| `LatticePointDiscrepancy/SmoothConvexSupport` | 25 | Lattice-Point Counting, Smooth Strict Convexity, and Axis-of-Revolution Support Estimates |
| `NeighborWalk` | 67 | Kneser Neighbor Graphs, Walk Invariants, Isotropic Existence, and the Rank-`16` Bridge |
| `RationalMatrixLattice/CoprimeErasure` | 23 | Coprime Erasure and Linear Diophantine Progression Identities |
| `RationalMatrixLattice/MatrixGcd` | 28 | Symplectic Conjugacy and Rational Matrix Greatest Common Divisors |
| `RationalMatrixLattice/PreimageSublattice` | 16 | Integral Preimage Sublattices of Rational `2 × 2` Matrices |
| `ReedSolomonLattice/Basic` | 33 | Reed–Solomon Lattices, Craig Lattices, and Minimum Distance Bounds |
| `ReedSolomonLattice/WanDensity` | 6 | Wan's Binary Coset Density Estimates for Reed–Solomon Lattices |
| `RepresentationDensity` | 42 | Representation Local Densities of Integral Quadratic Forms and Hanke's Lemma |
| `SiegelMass` | 46 | Dyadic Unimodular Densities, Valuation-1 Local Densities, and Genus Mass |
| `TorsionIntegralPoints/Reduction` | 32 | Reduction of Integral and Torsion Points Modulo Primes of Good Reduction |
| `UnimodularMass` | 42 | Hyperoctahedral Automorphism Groups and Odd Unimodular Masses up to Rank Nine |

### Adelic Orthogonal Double Cosets and Genus Class Bijections

`PaperLib.NumberTheory.IntegralLattice.AdelicGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/AdelicGenus.lean) · 45 public theorems · 14 definitions · 1,008 lines

For a nondegenerate integral symmetric lattice `L` in a rational vector space `V` with ambient bilinear form `B = L.form` and quadratic norm form `Q = L.norm`, the local stabilizers `K_p(L)` assemble into `L.orthogonalCompactOpens` with finite adelic orthogonal and special orthogonal groups `O(V)(𝔸_f)` and `SO(V)(𝔸_f)`. This module constructs the finite adelic lattice modification `g · L` (`adelicModify`), proves its local–global characterization, action laws, and rational diagonal equivariance, and establishes the canonical bijections between the finite adelic double-coset quotients and the genus class sets.

**Main declarations**

- `IntegralLattice.adelicCarrier`, `IntegralLattice.adelicModify`, `IntegralLattice.specialAdelicModify`, `IntegralLattice.ambientGenusClasses`, `IntegralLattice.specialAdelicGenusProperClasses`
- `IntegralLattice.padicLocalization_adelicModify`, `IntegralLattice.adelicModifyLocalIsometry`, `IntegralLattice.sameGenus_adelicModify`, `IntegralLattice.adelicModify_one`, `IntegralLattice.adelicModify_mul_of_mem_integralSubgroup`, `IntegralLattice.adelicModify_eq_self_iff`, `IntegralLattice.adelicModify_eq_adelicModify_iff`, `IntegralLattice.adelicModifyDiagonalIsometry`, `IntegralLattice.specialAdelicModifyDiagonalIsometry`, `IntegralLattice.isProper_specialAdelicModifyDiagonalIsometry`
- `IntegralLattice.adelicDoubleCosetEquivAmbientGenusClasses`, `IntegralLattice.adelicDoubleCosetEquivGenusClasses`, `IntegralLattice.natCard_finiteAdelicOrthogonalDoubleCoset_eq_classNumber`, `IntegralLattice.specialAdelicDoubleCosetEquivProperClasses`, `IntegralLattice.specialAdelicGenusProperClasses_eq_genusProperClasses`, `IntegralLattice.specialAdelicDoubleCosetEquivGenusProperClasses`, `IntegralLattice.natCard_finiteAdelicSpecialOrthogonalDoubleCoset_eq`

**Literature-linked results**

- *theorem, close match* — Canonical bijection between finite-adelic orthogonal double cosets and isometry classes in the genus of L, and proper class-number identification under local improper reflections. (50 declarations; Kitaoka 1993; Siegel 1935)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Siegel 1935](https://doi.org/10.2307/1968644), *Über die analytische Theorie der quadratischen Formen*


### Odd-Order Quadratic Refinements and Nikulin's Odd-Prime Discriminant Genus Criteria

`PaperLib.NumberTheory.IntegralLattice.DiscriminantGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/DiscriminantGenus.lean) · 26 public theorems · 5 definitions · 1,003 lines

Under standard Lean axioms, this module establishes the canonical quadratic refinement on finite symmetric bilinear modules of odd cardinality and proves Nikulin's local and global converse discriminant-form genus criteria for nondegenerate integral symmetric lattices at odd primes:

1. **Unique quadratic refinement at odd order** (`FiniteBilinearModule`, `FiniteQuadraticModule`): every finite symmetric bilinear module `A` of odd cardinality `|A| = 2 t + 1` admits a unique `ℚ/ℤ`-valued quadratic map `PaperLib.FiniteBilinearModule.oddQuadraticMap` whose polar pairing equals `A.pairing`, given explicitly by `((|A| + 1) / 2) • A.pairing x x`. Consequently, any pairing-preserving additive homomorphism between finite quadratic modules of odd cardinality preserves their quadratic maps, and `FiniteQuadraticModule` isometries coincide with polar `FiniteBilinearModule` isometries at odd order (`dyadicU 1` and `dyadicV 1` on `(ℤ/2)²` witness failure at even order `4`).
2. **Nikulin's odd-prime local converse and global genus reductions** (`IntegralLattice`): for nondegenerate integral lattices `L` and `M` of equal rank at an odd prime `p` with `det(L) · det(M)` a square in `ℚ_p`, an isometry of `p`-primary discriminant bilinear modules `(A_L, b_L)_p ≅ (A_M, b_M)_p` lifts to a `ℤ_p`-isometry `L_p ≅ M_p` of localized integral lattices. Globally, equal real signatures together with `(A_L, b_L) ≅ (A_M, b_M)` force `det L = det M`, yield `L_p ≅ M_p` at every odd prime `p`, reduce `L.SameGenus M` to dyadic equivalence `L_2 ≅ M_2`, and classify the genus of odd-discriminant lattices (both in the even case via `(A_L, q_L)` or `(A_L, b_L)` and in general via dyadic parity and characteristic-vector oddity modulo `8`).

**Main definitions**

- Inside `namespace PaperLib`:
- `FiniteBilinearModule.oddQuadraticMap`, `FiniteBilinearModule.toFiniteQuadraticModuleOfOdd`: canonical quadratic refinement and packaged finite quadratic module for an odd-order finite bilinear module.
- `FiniteBilinearModule.Isometry.restrictPrimaryComponent`: restriction of a global bilinear isometry to the `p`-primary torsion subgroup.
- `FiniteBilinearModule.Isometry.toFiniteQuadraticModuleOfOdd`: lift of a polar bilinear isometry to a quadratic isometry at odd cardinality.

**Main results**

- Inside `namespace PaperLib`:
- `FiniteBilinearModule.eq_oddQuadraticMap_of_polar_eq`, `FiniteBilinearModule.existsUnique_quadratic_polar_eq_of_odd`, `FiniteQuadraticModule.quadratic_eq_oddQuadraticMap`: existence and uniqueness of the compatible quadratic refinement on an odd-order finite bilinear module.
- `FiniteQuadraticModule.map_quadratic_of_odd`, `FiniteQuadraticModule.nonempty_isometry_iff_toFiniteBilinearModule_of_odd`: automatic quadratic preservation and equivalence of quadratic and polar bilinear isometries at odd order.
- `IntegralLattice.localIntegralForm_equivalent_of_primaryDiscriminantBilinearIsometry`, `IntegralLattice.localIntegralForm_equivalent_iff_primaryDiscriminantBilinearIsometry`: Nikulin's odd-prime local converse lifting `p`-primary discriminant bilinear isometries to `ℤ_p`-lattice isometries.
- `IntegralLattice.determinant_eq_of_signature_eq_of_discriminantBilinearIsometry`, `IntegralLattice.localIntegralForm_equivalent_of_signature_eq_of_discriminantBilinearIsometry`, `IntegralLattice.sameGenus_iff_localIntegralForm_two_equivalent_of_discriminantBilinearIsometry`: global determinant determination, odd-prime local equivalence, and genus reduction to `p = 2`.
- `IntegralLattice.IsEven.sameGenus_iff_signature_eq_and_discriminantBilinearIsometry_of_odd`, `IntegralLattice.IsEven.sameGenus_iff_signature_eq_and_discriminantQuadraticIsometry_of_odd`, `IntegralLattice.IsEven.sameGenus_tfae_of_odd`: Nikulin's genus theorem (`List.TFAE`) for even lattices of odd discriminant.
- `IntegralLattice.sameGenus_iff_of_odd_discriminant`: complete genus characterization for odd-discriminant nondegenerate lattices via signature, discriminant bilinear form, parity, and dyadic characteristic-vector oddity modulo `8`.
- `FiniteQuadraticModule.exists_nontrivial_odd_isometry_of_polar_isometry`, `FiniteQuadraticModule.exists_nontrivial_even_polar_isometry_not_isometry`, `IntegralLattice.exists_nontrivial_isEven_odd_discriminant_sameGenus`, `IntegralLattice.exists_nontrivial_odd_discriminant_signature_eq_not_sameGenus`: nontrivial positive and negative sharpness theorems.

**Literature-linked results**

- *theorem, exact match* — Lifting of polar bilinear isometries to quadratic isometries for odd-cardinality discriminant groups, dyadic sharpness witness at order 4, and genus invariance of the discriminant form. (26 declarations; Nikulin 1980; Kitaoka 1993)

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Global Hyperbolic Splitting Criteria and Rank-Bound Sharpness

`PaperLib.NumberTheory.IntegralLattice.GlobalSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/GlobalSplitting.lean) · 21 public theorems · 10 definitions · 1,022 lines

This file formalizes global integral hyperbolic-plane splitting (`SplitsHyperbolic`, `SplitsHyperbolicTwo`), Nikulin's global hyperbolic-plane splitting criterion `NikulinHyperbolicSplitting` (`ℓ_p(A_N) + 3 ≤ rk_ℤ(N)` for indefinite even nondegenerate lattices), the unconditional local `U_p` splitting at the `+ 3` rank threshold, the iterated global `U ⊥ U` deduction for even lattices of signature `(2, 0, n)` (`n ≥ 10`, `ℓ_p(A_M) ≤ 6`), and the concrete ternary counterexample `N = ⟨6⟩ ⊥ [[-2, -1], [-1, -4]]` demonstrating that the `+ 3` rank excess cannot be weakened to `+ 2`.

**Main declarations**

- `TauCeti.IntegralLattice.SplitsHyperbolic`, `TauCeti.IntegralLattice.splitsHyperbolic_def`, `TauCeti.IntegralLattice.SplitsHyperbolic.of_isometry`, `TauCeti.IntegralLattice.SplitsHyperbolic.iff_of_isometry`, `TauCeti.IntegralLattice.SplitsHyperbolic.splitsLocalHyperbolic_one`, `TauCeti.IntegralLattice.splitsHyperbolic_hyperbolicPlane`, `TauCeti.IntegralLattice.not_splitsHyperbolic_rankOne`
- `TauCeti.IntegralLattice.SplitsHyperbolicTwo`, `TauCeti.IntegralLattice.splitsHyperbolicTwo_def`, `TauCeti.IntegralLattice.SplitsHyperbolicTwo.of_isometry`, `TauCeti.IntegralLattice.SplitsHyperbolicTwo.iff_of_isometry`, `TauCeti.IntegralLattice.SplitsHyperbolicTwo.splitsHyperbolic`, `TauCeti.IntegralLattice.splitsHyperbolicTwo_hyperbolicPlane_orthogonalSum`, `TauCeti.IntegralLattice.not_splitsHyperbolicTwo_hyperbolicPlane`
- `TauCeti.IntegralLattice.splitsLocalHyperbolic_one_of_discriminantPLength_add_three_le`
- `TauCeti.IntegralLattice.NikulinHyperbolicSplitting`, `TauCeti.IntegralLattice.nikulinHyperbolicSplitting_def`, `TauCeti.IntegralLattice.NikulinHyperbolicSplitting.splitsHyperbolicTwo_of_discriminantPLength_le`
- `TauCeti.IntegralLattice.anisotropicTernaryLattice`, `TauCeti.IntegralLattice.isEven_anisotropicTernaryLattice`, `TauCeti.IntegralLattice.signature_anisotropicTernaryLattice`, `TauCeti.IntegralLattice.discriminantPLength_add_two_le_finrank_anisotropicTernaryLattice`, `TauCeti.IntegralLattice.anisotropic_anisotropicTernaryLattice`, `TauCeti.IntegralLattice.not_splitsHyperbolic_anisotropicTernaryLattice`

**Literature-linked results**

- *theorem, close match* — Signature, discriminant-group preservation, and local p-adic hyperbolic splitting reductions under Nikulin's rank inequality l_p(A_L) + 3 &lt;= rk(L). (22 declarations; Nikulin 1980; Kitaoka 1993)

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Gross--Keating Invariants of Nondegenerate `p`-Adic Quadratic Lattices

`PaperLib.NumberTheory.IntegralLattice.GrossKeating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/GrossKeating.lean) · 81 public theorems · 17 definitions · 1,433 lines

Flags: 1 formalization caveat

**Main declarations**

- `QuadraticMap.grossKeating`, `QuadraticMap.grossKeatingSum`, `QuadraticMap.IsOptimalGKBasis`: Gross--Keating tuple `GK(L) : Fin n → ℤ`, sum `|GK(L)|`, and optimal `GL_n(ℤ_[p])` bases.
- `QuadraticMap.grossKeating_of_odd_prime`, `QuadraticMap.grossKeating_dyadic_nondiag`, `QuadraticMap.grossKeating_dyadic_diag`, `QuadraticMap.isRamifiedPadicDiscriminant_iff`: odd-prime and dyadic rank-2 Gross--Keating formulas and discriminant ramification criterion.

**Literature-linked results**

- *theorem, exact match* — GL_n(Z_p)-invariance and scaling laws of Gross–Keating tuples, odd-prime diagonalization formula, and exact dyadic rank-two Gross–Keating sum identity. (81 declarations; Gross & Keating 1993; Serre 1973)

**Sources**: [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Gross & Keating 1993](https://doi.org/10.1007/bf01232433), *On the intersection of modular correspondences*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*


### Local Hyperbolic Splitting, Discriminant Torsion Length, and Congruence Refinement

`PaperLib.NumberTheory.IntegralLattice.HyperbolicSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/HyperbolicSplitting.lean) · 29 public theorems · 10 definitions · 1,378 lines

This file develops four interconnected arithmetic tools for nondegenerate integral lattices over `ℤ` and their `p`-adic localizations over `ℤ_[p]`:

1. **Discriminant `p`-torsion length and Jordan unimodular rank**: the `p`-torsion subgroup `L.discriminantPTorsion p := {x ∈ A_L | p • x = 0}` is an `𝔽_p`-vector space of dimension `L.discriminantPLength p` with `Nat.card (L.discriminantPTorsion p) = p ^ L.discriminantPLength p`. For any Jordan splitting `L_p = ⨁_i N_i` of `L.localIntegralForm p`, the unimodular constituent `N 0` satisfies `Module.finrank ℤ_[p] (N 0) + L.discriminantPLength p = Module.finrank ℤ L`.
2. **Local `p`-adic hyperbolic plane splitting** (Nikulin, Corollary 1.9.3): we define the standard hyperbolic form `hyperbolicPlaneLocalPow p k` of rank `2 k` on `(Fin k × Fin 2 → ℤ_[p])` and the local splitting predicate `L.SplitsLocalHyperbolic p k`, prove its monotonicity and isometry invariance, and establish:
- at odd primes `p ≠ 2`: `2 * k + 1 ≤ rk L - ℓ_p(A_L)` implies `L.SplitsLocalHyperbolic p k`;
- at `p = 2` (even lattices): `2 * k + 2 ≤ rk L - ℓ_2(A_L)` implies `L.SplitsLocalHyperbolic 2 k`;
- at `p = 2` (even lattices, sharp boundary `rk L - ℓ_2(A_L) = 2 * k`, `1 ≤ k`): if there exists `z ∈ A_L[2]` with `2 • q_L(z) ≠ 0`, then `L.SplitsLocalHyperbolic 2 k`;
- combined rank-`≥ 12` corollary: `L.SplitsLocalHyperbolic p 3` at every prime `p`.
3. **Overlattice discriminant-kernel finite index and scalar refinement**:
- for an even overlattice `M = L.ofIsotropicSubgroup hL H hH`, the image of `Õ(L)` under `L.evenOverlatticeLiftHom hL hH` lands in `Õ(M)` and has finite index in `O(M)` and in `Õ(M)`;
- for carrier dilation `a L` (`a ≠ 0`), `O(a L) ≃* O(L)` preserves evenness and signature, and `Õ(a L)` maps into the principal congruence subgroup `congruenceSubgroup L (a ^ 2)`, so every congruence subgroup of `O(L)` contains the image of `Õ(a L)` for some `a > 0`.
4. **Nontrivial witnesses**: `hyperbolicPlane` splits `U_p^1` at every prime `p`, while `rankOne 2` does not split `U_p^1`.

**Main declarations**

- `TauCeti.IntegralLattice.discriminantPTorsion`, `discriminantPTorsion_def`, `mem_discriminantPTorsion_iff`, `discriminantPLength`, `discriminantPLength_def`, `card_discriminantPTorsion_eq_pow`, `finrank_jordanZero_add_discriminantPLength`
- `TauCeti.IntegralLattice.hyperbolicPlaneLocalPow`, `hyperbolicPlaneLocalPow_def`, `hyperbolicPlaneLocalPow_apply`, `isSymm_hyperbolicPlaneLocalPow`, `two_dvd_hyperbolicPlaneLocalPow_self`, `det_toMatrix_hyperbolicPlaneLocalPow`, `isPerfPair_hyperbolicPlaneLocalPow`
- `TauCeti.IntegralLattice.SplitsLocalHyperbolic`, `splitsLocalHyperbolic_def`, `splitsLocalHyperbolic_zero`, `SplitsLocalHyperbolic.mono`, `SplitsLocalHyperbolic.of_equivalent`, `splitsLocalHyperbolic_of_odd`, `splitsLocalHyperbolic_two_of_le`, `splitsLocalHyperbolic_two_of_eq_of_exists_two_nsmul_quadratic_ne_zero`, `splitsLocalHyperbolic_three_of_rank_ge_twelve`
- `TauCeti.IntegralLattice.map_discriminantKernel_evenOverlatticeLiftHom_le`, `finiteIndex_map_discriminantKernel_evenOverlatticeLiftHom`, `finiteIndex_map_discriminantKernel_evenOverlatticeLiftHom_in_discriminantKernel`
- `TauCeti.IntegralLattice.carrierDilationIsometryEquiv`, `carrierDilationIsometryEquiv_apply`, `carrierDilationIsometryEquiv_symm_apply`, `isEven_carrierDilation`, `signature_carrierDilation`, `discriminantKernel_carrierDilation_le_congruenceSubgroup`, `exists_carrierDilation_discriminantKernel_le`
- `TauCeti.IntegralLattice.hyperbolicPlane_splitsLocalHyperbolic_one`, `not_rankOne_splitsLocalHyperbolic_one`

**Literature-linked results**

- *theorem, exact match* — Cardinality formula p^(l_p(A_L)) for discriminant p-torsion and odd-prime / dyadic local hyperbolic-plane splitting criteria from discriminant length bounds. (31 declarations; Nikulin 1980; O’Meara 1973)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*


### Lattices in $\mathbb{Z}^2$, Congruence Subgroups, and Matrix Preimages

`PaperLib.NumberTheory.IntegralLattice.LatticeCovering.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticeCovering/Basic.lean) · 26 public theorems · 7 definitions · 546 lines

This module develops foundational index and membership results for finite-index subgroups of $\mathbb{Z}^2 = \mathrm{Fin}\ 2 \to \mathbb{Z}$, including subgroups generated by two integer column vectors (`spanCols`), linear congruence lattices (`modLattice`), rational matrix preimage lattices (`preimageLattice`), and a $2$-adic valuation criterion for divisibility of the first coordinate.

**Main declarations**

- `NumberTheory.LatticeCovering.spanCols`: subgroup of $\mathbb{Z}^2$ spanned by two columns $(a, b)^T$ and $(c, d)^T$, with `index_spanCols` showing $[\mathbb{Z}^2 : \Lambda] = |ad - bc|$ when $ad - bc \neq 0$.
- `NumberTheory.LatticeCovering.modLattice`: congruence subgroup $\{(x_1, x_2) \in \mathbb{Z}^2 : p x_1 + q x_2 \equiv 0 \pmod m\}$, with `index_modLattice` computing $[\mathbb{Z}^2 : \Lambda] = m / \gcd(|p|, |q|, m)$.
- `NumberTheory.LatticeCovering.preimageLattice`: preimage lattice $L(\gamma) = \{x \in \mathbb{Z}^2 : \gamma x \in \mathbb{Z}^2\}$ for $\gamma \in M_2(\mathbb{Q})$, with `det_inv_dvd_index_preimageLattice` showing $|\det \gamma|^{-1}$ divides $[\mathbb{Z}^2 : L(\gamma)]$.
- `NumberTheory.LatticeCovering.modLattice_le_modLattice_two_of_padicValNat_lt`: $2$-adic valuation inclusion criterion for congruence lattices.

**Literature-linked results**

- *theorem, close match* — Subgroup-index density inequalities, Neumann-type finiteness bounds on maximal indices in irredundant coverings, and cyclic/bicyclic quotient reductions. (26 declarations; Neumann 1954; Tomkinson 1987; Gao & Geroldinger 2003)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Tomkinson 1987](https://doi.org/10.1080/00927878708823438), *Groups covered by finitely many cosets or subgroups*; [Gao & Geroldinger 2003](https://doi.org/10.1016/s0195-6698(03)00033-7), *Zero-sum problems and coverings by proper cosets*


### Structural Exclusion Criteria for Lattice Coverings of Length at Most Four

`PaperLib.NumberTheory.IntegralLattice.LatticeCovering.Exclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticeCovering/Exclusion.lean) · 7 public theorems · 0 definitions · 303 lines

This module derives index distribution laws and modular exclusion criteria for finite coverings of $\mathbb{Z}^2$ by at most $4$ proper sublattices from the classification of minimal coverings in `PaperLib.NumberTheory.IntegralLattice.LatticeCovering.LengthFour`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `NumberTheory.LatticeCovering.minimalLatticeCovering_index_cases`: index distribution of any minimal covering `(L i)_{i ∈ Fin k}` for $1 \le k \le 4$.
- `NumberTheory.LatticeCovering.not_covering_of_two_proper_sublattices`: a finite covering cannot be contained in the union of two proper finite-index sublattices.
- `NumberTheory.LatticeCovering.not_covering_of_three_proper_sublattices_of_index_ne_two`: a finite covering cannot be contained in the union of three proper finite-index sublattices unless all three have index $2$.
- `NumberTheory.LatticeCovering.exists_index_eq_two_of_covering_four`: if four proper sublattices cover $\mathbb{Z}^2$ and none has index $3$, at least one of the last three has index $2$.
- `NumberTheory.LatticeCovering.not_covering_of_two_eight_dvd`: four proper sublattices covering $\mathbb{Z}^2$ cannot include two whose indices are divisible by $8$.
- `NumberTheory.LatticeCovering.not_covering_of_two_odd_prime_dvd`: four proper sublattices covering $\mathbb{Z}^2$ cannot include two whose indices are divisible by an odd prime $p$ not dividing the index of the first.
- `NumberTheory.LatticeCovering.pairwise_ne_and_index_three_of_covering_four`: if four proper sublattices cover $\mathbb{Z}^2$, the first has index $3$, and another has index divisible by $3$, then all four are pairwise distinct of index $3$.

**Literature-linked results**

- *theorem, close match* — Exclusion of small proper sublattice coverings of Z^2 of lengths 1, 2, and 3 without full-quotient coverage, and modular coset-intersection obstructions. (7 declarations; Neumann 1954; Tomkinson 1987; Jamison 1977)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Tomkinson 1987](https://doi.org/10.1080/00927878708823438), *Groups covered by finitely many cosets or subgroups*; [Jamison 1977](https://doi.org/10.1016/0097-3165(77)90001-2), *Covering finite fields with cosets of subspaces*


### Classification of Minimal Lattice Coverings of Length at Most Four

`PaperLib.NumberTheory.IntegralLattice.LatticeCovering.LengthFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticeCovering/LengthFour.lean) · 20 public theorems · 6 definitions · 1,143 lines

This module classifies all minimal lattice coverings of $\mathbb{Z}^2$ of length $k \le 4$ up to permutation of their components:

1. Length $k = 1$: the trivial covering $\{\mathbb{Z}^2\}$.
2. Length $k = 2$: none exist.
3. Length $k = 3$: a unique minimal covering of three index-$2$ lattices.
4. Length $k = 4$: four minimal coverings, three with indices $(2, 2, 4, 4)$ (up to order) and one with indices $(3, 3, 3, 3)$.

**Main declarations**

- `NumberTheory.LatticeCovering.coveringOne`, `coveringThree`, `coveringFourA`, `coveringFourB`, `coveringFourC`, `coveringFourD`: the six canonical minimal coverings of $\mathbb{Z}^2$ of length $\le 4$.
- `NumberTheory.LatticeCovering.isMinimalLatticeCovering_coveringOne`, `isMinimalLatticeCovering_coveringThree`, `isMinimalLatticeCovering_coveringFourA`, `isMinimalLatticeCovering_coveringFourB`, `isMinimalLatticeCovering_coveringFourC`, `isMinimalLatticeCovering_coveringFourD`: minimality of all six canonical coverings.
- `NumberTheory.LatticeCovering.not_isMinimalLatticeCovering_two`: no minimal lattice covering has length $2$.
- `NumberTheory.LatticeCovering.eq_coveringThree_of_isMinimalLatticeCovering`: every minimal lattice covering of length $3$ is a permutation of `coveringThree`.
- `NumberTheory.LatticeCovering.eq_coveringFour_of_isMinimalLatticeCovering`: every minimal lattice covering of length $4$ is a permutation of `coveringFourA`, `coveringFourB`, `coveringFourC`, or `coveringFourD`.

**Literature-linked results**

- *theorem, close match* — Index-tuple constraints and GL_2(Z)-classification of minimal length-four coverings of Z^2 by proper sublattices. (20 declarations; Neumann 1954; Tomkinson 1987; Gao & Geroldinger 2003)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Tomkinson 1987](https://doi.org/10.1080/00927878708823438), *Groups covered by finitely many cosets or subgroups*; [Gao & Geroldinger 2003](https://doi.org/10.1016/s0195-6698(03)00033-7), *Zero-sum problems and coverings by proper cosets*


### Minimal Lattice Coverings of $\mathbb{Z}^2$

`PaperLib.NumberTheory.IntegralLattice.LatticeCovering.Minimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticeCovering/Minimal.lean) · 14 public theorems · 2 definitions · 478 lines

This module defines finite lattice coverings and minimal lattice coverings of $\mathbb{Z}^2$, proves structural properties of minimal coverings (incomparability, irreducibility, properness of all components when length $\ge 2$, prime-index rigidity, subcovering rigidity, and witness-generator minimality), and establishes the existence of a minimal subcovering inside any finite lattice covering.

**Main declarations**

- `NumberTheory.LatticeCovering.IsLatticeCovering`: predicate stating that a finite family of finite-index subgroups of $\mathbb{Z}^2$ covers $\mathbb{Z}^2$.
- `NumberTheory.LatticeCovering.IsMinimalLatticeCovering`: predicate stating that no lattice in the covering can be replaced by a strictly smaller finite-index sublattice while preserving the covering property.
- `NumberTheory.LatticeCovering.eq_of_le_of_prime_index`: if a prime-index sublattice is contained in a proper sublattice of $\mathbb{Z}^2$, the two coincide.
- `NumberTheory.LatticeCovering.eq_of_le_of_isMinimalLatticeCovering`: a componentwise sublattice covering of a minimal lattice covering must coincide with it on every index.
- `NumberTheory.LatticeCovering.exists_minimalLatticeCovering`: every lattice covering of $\mathbb{Z}^2$ of length $k$ contains a minimal lattice covering of length $1 \le k' \le k$.

**Literature-linked results**

- *theorem, close match* — Invariance of minimal lattice coverings under GL_2(Z)-automorphisms and index-refinement characterizations of minimality. (14 declarations; Neumann 1954; Tomkinson 1987; Jamison 1977)

**Sources**: [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Tomkinson 1987](https://doi.org/10.1080/00927878708823438), *Groups covered by finitely many cosets or subgroups*; [Jamison 1977](https://doi.org/10.1016/0097-3165(77)90001-2), *Covering finite fields with cosets of subspaces*


### Borel-Mean Exponential-Sum Asymptotic via Oscillatory Gamma–Laplace Saddle

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.BorelSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/BorelSaddle.lean) · 1 public theorems · 5 definitions · 1,495 lines

Combines the mollified multivariate Poisson summation expansion, Hlawka–Herz convex-body Fourier asymptotics, and the oscillatory Gamma–Laplace saddle and medium-frequency decay bounds from `GammaSaddle` to establish Nowak's three-dimensional Borel-mean exponential-sum asymptotic.

**Main results**

- `PaperLib.LatticePointDiscrepancy.nowak_borelMean_asymptotic_core`: for any convex body `K ⊂ ℝ³` with `0 ∈ interior K` satisfying the directional Hlawka–Herz Fourier asymptotic, the Borel mean of `latticePointDiscrepancy K` matches Nowak's Gaussian-damped trigonometric sum up to `O(t^{3/4 + ε})`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Borel-Mean Exponential-Sum Asymptotic via Oscillatory Gamma–Laplace Saddle. (1 declaration; Hlawka 1950; Nowak 1998)

**Sources**: [Hlawka 1950](https://doi.org/10.1007/bf01304101), *Über Integrale auf konvexen Körpern I*; [Nowak 1998](https://doi.org/10.4064/aa-85-3-265-277), *Lattice points in bodies of revolution*


### Tilted Local Boundary Graphs and Support-Point Uniqueness in Dimension Three

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.BoundaryGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/BoundaryGraph.lean) · 9 public theorems · 3 definitions · 1,480 lines

For a compact convex body $K \subset \mathbb{R}^3$ whose boundary $\partial K$ is smooth ($C^\infty$) with strictly positive principal curvatures everywhere, this module establishes the outward normal and Gaussian curvature formula along any tilted local boundary graph, uniqueness of boundary support points, and local strongly concave boundary-graph cylinders equipped with uniform two-dimensional Morse stationary-phase expansions.

**Main results**

- `PaperLib.LatticePointDiscrepancy.gaussCurvature_eq_det_hessian_div_one_add_norm_sq`: outward unit normal and Gaussian curvature $\kappa_1 \kappa_2 = \det(-\nabla^2\phi) / (1 + \|\nabla\phi\|^2)^2$ along any tilted local boundary graph of a smooth positively curved domain in $\mathbb{R}^3$.
- `PaperLib.LatticePointDiscrepancy.unique_support_point_of_strictConvex`: uniqueness of boundary support points for smooth positively curved convex bodies in $\mathbb{R}^3$.
- `PaperLib.LatticePointDiscrepancy.exists_local_convex_boundary_graph`, `PaperLib.LatticePointDiscrepancy.chart_critical_point_identities`: local strongly concave boundary-graph cylinder extraction and critical-point curvature/support-point identification.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Tilted Local Boundary Graphs and Support-Point Uniqueness in Dimension Three. (9 declarations; Herz 1962)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Herz 1962](https://doi.org/10.2307/1970421), *Fourier Transforms Related to Convex Sets*


### Local Boundary-Cylinder Fourier Asymptotics

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.ChartFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/ChartFourier.lean) · 1 public theorems · 3 definitions · 1,358 lines

On each local strongly concave boundary-graph cylinder `cylOpenSet p₀ Q η δ` supplied by `PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.BoundaryGraph`, this module proves the localized oscillatory integral asymptotic for `∫_K χ(y) e^{-2πi ⟪y, ξ⟫} dy` with uniform `O(‖ξ‖^{-3})` remainder.

**Main results**

- `PaperLib.LatticePointDiscrepancy.exists_chart_piece_fourier_asymptotic`: uniform `O(‖ξ‖^{-3})` stationary-phase asymptotic for a cutoff `χ` supported in a single boundary-graph cylinder.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Local Boundary-Cylinder Fourier Asymptotics. (1 declaration; Herz 1962)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Herz 1962](https://doi.org/10.2307/1970421), *Fourier Transforms Related to Convex Sets*


### Hlawka–Herz Fourier Asymptotics for Smooth Strictly Convex Bodies in Dimension Three

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.ConvexFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/ConvexFourier.lean) · 1 public theorems · 2 definitions · 312 lines

For a compact convex body $K \subset \mathbb{R}^3$ whose boundary $\partial K$ is smooth ($C^\infty$) with strictly positive principal curvatures everywhere, this module establishes the uniform Hlawka–Herz stationary-phase expansion for the Fourier transform of $\mathbf{1}_{\rho K}$ with $O(\|m\|^{-3})$ remainder by summing single-chart boundary-cylinder asymptotics over a smooth partition of unity.

**Main results**

- `PaperLib.LatticePointDiscrepancy.exists_fourier_indicator_convexBody_asymptotic`: uniform $O(\|m\|^{-3})$ asymptotic expansion for $\int_{\rho K} e^{-2\pi i \langle x, m \rangle}\,dx$ across all nonzero lattice vectors $m \in \mathbb{Z}^3 \setminus \{0\}$ and dilations $\rho > 0$ with $\rho \|m\| \ge 1$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Hlawka–Herz Fourier Asymptotics for Smooth Strictly Convex Bodies in Dimension Three. (1 declaration; Herz 1962)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Herz 1962](https://doi.org/10.2307/1970421), *Fourier Transforms Related to Convex Sets*


### Finite-Window Cosine Resonance via Fejér–Riesz Products

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.CosineResonator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/CosineResonator.lean) · 36 public theorems · 5 definitions · 1,484 lines

Flags: 1 formalization caveat

Unconditional finite-window cosine-sum resonance lower bounds via positive Riesz trigonometric products and rescaled Fejér bandwidth kernels, requiring no $\mathbb{Q}$-linear independence among the resonating frequencies:

- **Riesz dominance factor & product resonator**: $F(\theta) = 1 + \frac{6}{5}\cos\theta + \frac{2}{5}\cos(2\theta)$, $F(\theta) \ge \frac{3}{20}$, $F(\theta) \le \frac{13}{5} < e$, positive cosine dominance, $P_{\mathcal{M}}(t) = \prod_{m \in \mathcal{M}} F(t\lambda_m)$, and Gaussian cosine-moment lower bounds;
- **Rescaled Fejér bandwidth kernel**: continuity, evenness, nonnegativity, $L^1$ integrability, $(\pi \alpha R)^{-1}$ tail concentration, unit mass, and tent-weighted cosine transform via $L^2(\mathbb{R})$ Plancherel duality;
- **Finite-window cosine resonance & sharpness**: quantitative resonance lower bounds on $[T^{A_3/2},\, 2 A_2^2 T^{A_2} (\log T)^2]$ with constants depending only on $(A_2, A_3, A_4)$, a $\mathbb{Q}$-linearly dependent positive resonance witness, and sharpness of the inclusion $\mathcal{M} \subseteq \{1, \dots, \lfloor T^{A_1} \rfloor\}$.

**Main declarations**

- **Riesz dominance & resonator**: `PaperLib.AnalyticNumberTheory.rieszDominanceFactor`, `PaperLib.AnalyticNumberTheory.three_div_twenty_le_rieszDominanceFactor`, `PaperLib.AnalyticNumberTheory.rieszDominanceFactor_pos`, `PaperLib.AnalyticNumberTheory.rieszDominanceFactor_le`, `PaperLib.AnalyticNumberTheory.rieszDominanceFactor_lt_exp_one`, `PaperLib.AnalyticNumberTheory.rieszDominanceFactor_mul_cos_sub`, `PaperLib.AnalyticNumberTheory.rieszProductResonator`, `PaperLib.AnalyticNumberTheory.rieszProductResonator_le_exp_card`, `PaperLib.AnalyticNumberTheory.rieszProductResonator_le_exp_two_mul_div`, `PaperLib.AnalyticNumberTheory.one_le_integral_rieszProductResonator_mul_gaussian`, `PaperLib.AnalyticNumberTheory.integral_rieszProductResonator_mul_cos_mul_gaussian_nonneg`, and `three_div_five_mul_integral_le_integral_rieszProductResonator_mul_cos` (in the same namespace).
- **Fejér kernel**: `PaperLib.AnalyticNumberTheory.fejerBandwidthKernel`, `PaperLib.AnalyticNumberTheory.fejerBandwidthKernel_nonneg`, `PaperLib.AnalyticNumberTheory.continuous_fejerBandwidthKernel`, `PaperLib.AnalyticNumberTheory.integrable_fejerBandwidthKernel`, `PaperLib.AnalyticNumberTheory.setIntegral_abs_gt_fejerBandwidthKernel_le`, `PaperLib.AnalyticNumberTheory.integral_fejerBandwidthKernel`, and `PaperLib.AnalyticNumberTheory.integral_fejerBandwidthKernel_mul_cos_add`.
- **Resonance & sharpness**: `PaperLib.AnalyticNumberTheory.exists_mem_Icc_sum_cos_ge`, `PaperLib.AnalyticNumberTheory.le_csSup_image_Icc_sum_cos`, `PaperLib.AnalyticNumberTheory.exists_strictMono_pos_not_sum_cos_ge_without_subset`, and `PaperLib.AnalyticNumberTheory.exists_linearDependent_resonance_pos`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Hafner 1981](https://doi.org/10.1007/bf01393875), *New omega theorems for two classical lattice point problems*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Mollified Poisson Summation and Oscillatory Gamma–Laplace Saddle Bounds

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.GammaSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/GammaSaddle.lean) · 15 public theorems · 4 definitions · 1,499 lines

Spatial radial mollification and multivariate Poisson summation on `EuclideanSpace ℝ (Fin d)` for arbitrary finite dimension `d : ℕ`, together with parameter-free Gamma–Laplace saddle-point and nonstationary-phase bounds for the oscillatory Gamma integral with phase `exp (i β √u)`.

**Main results**

- `exists_smooth_radial_unit_mollifier`, `fourier_mollifier_zero`, `norm_fourier_mollifier_le_one`, `norm_fourier_mollifier_sub_one_le`, `exists_fourier_mollifier_rapid_decay`, `fourier_scaled_mollifier`: smooth compactly supported radial unit mollifier on `ℝ^d` and its Fourier bounds, Lipschitz estimate at `0`, Schwartz rapid decay, and dilation scaling.
- `indicator_convolution_sandwich`, `contDiff_indicator_convolution_mollifier`, `hasCompactSupport_indicator_convolution_mollifier`, `summable_norm_fourier_mollified_convexBody`, `mollified_convexBody_poisson_summation`: inner/outer dilate convolution sandwich, smoothness, compact support, dual summability, and multivariate Poisson summation for mollified convex bodies.
- `gamma_stirling_ratio_approx`, `gamma_oscillatory_saddle_approx`, `norm_intervalIntegral_mul_cexp_le_of_iteratedDeriv`, `gamma_oscillatory_nonstationary_decay`: Stirling–Laplace ratio bound, uniform-in-frequency oscillatory Gamma–Laplace saddle bound for `k > 0`, 1D `N`-fold integration-by-parts bound, and nonstationary-phase rapid decay.

**Literature-linked results**

- *theorem, close match* — Smooth radial unit mollifier, Fourier transform bounds and Schwartz rapid decay, convex-body indicator convolution sandwich, and multivariate Poisson summation on R^d. (11 declarations; Hlawka 1950; Grafakos 2014)
- *theorem, close match* — Parameter-free Stirling–Laplace ratio approximation, uniform-in-frequency oscillatory Gamma–Laplace saddle approximation, 1D N-fold integration-by-parts oscillatory bound, and rapid nonstationary-phase decay for the oscillatory Gamma integral. (4 declarations; Hörmander 2003; Tenenbaum 2015)

**Sources**: [Hlawka 1950](https://doi.org/10.1007/bf01304101), *Über Integrale auf konvexen Körpern I*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Hafner's Borel-Mean Omega-Transfer Principle

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.HafnerTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/HafnerTransfer.lean) · 32 public theorems · 4 definitions · 914 lines

Flags: 1 formalization caveat

Hafner's Borel-mean $\Omega_-$-transfer principle for polynomially bounded functions $P : \mathbb{R} \to \mathbb{R}$ and the triple-logarithm weight $\omega_{\alpha,\beta,\gamma}(w) = (\log w)^\alpha (\log_2 w)^\beta (\log_3 w)^{-\gamma}$ with cutoff at $e^{e^e} + 1$.

**Main declarations**

- **Borel means**: `PaperLib.AnalyticNumberTheory.borelMean`, `PaperLib.AnalyticNumberTheory.borelMean_const`, `PaperLib.AnalyticNumberTheory.borelMean_mono_le`, `PaperLib.AnalyticNumberTheory.integrableOn_gammaWeight_mul_of_rpow_bound`.
- **Triple-log weight & cutoff**: `PaperLib.AnalyticNumberTheory.tripleLogThreshold`, `PaperLib.AnalyticNumberTheory.tripleLogOmegaWeight`, `PaperLib.AnalyticNumberTheory.tripleLogOmegaWeight_mul_le`, `PaperLib.AnalyticNumberTheory.tripleLogOmegaCutoff`.
- **Transfer principle**: `PaperLib.AnalyticNumberTheory.exists_borelMean_tripleLogOmegaCutoff_le`, `PaperLib.AnalyticNumberTheory.omegaNeg_of_borelMean_omegaNeg`.

**Sources**: [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hafner 1981](https://doi.org/10.1007/bf01393875), *New omega theorems for two classical lattice point problems*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Nowak's Borel-Mean Asymptotic for Smooth Convex Lattice-Point Discrepancy

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.NowakBorelMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/NowakBorelMean.lean) · 17 public theorems · 4 definitions · 1,154 lines

Flags: 1 formalization caveat

Support-point geometry, uniform principal-curvature bounds on smooth positively curved convex boundaries, Nowak's curvature weight $\theta(m) = 2 / \sqrt{\kappa_1 \kappa_2}$, the theorem for the Borel-mean exponential-sum asymptotic of $P_K(w)$ in dimension $3$, and witnesses (under standard Lean axioms) on the unit $3$-ball and the $3$-cube:

- **Support points**: `PaperLib.ConvexBody.supportPoint`, `PaperLib.ConvexBody.supportPoint_mem`, `PaperLib.ConvexBody.inner_supportPoint_eq`, `PaperLib.ConvexBody.supportPoint_mem_frontier`, and `PaperLib.ConvexBody.supportPoint_closedBall_zero`.
- **Uniform curvature bounds**: `PaperLib.SpaceForm.exists_bounds_euclideanPrincipalCurvatures_of_pos`, proved under standard Lean axioms by extending a local smooth signed distance function and taking a finite subcover over the compact frontier.
- **Nowak exponential sum and Borel-mean pillar**: `PaperLib.AnalyticNumberTheory.nowakCurvatureWeight`, `PaperLib.AnalyticNumberTheory.exists_bounds_nowakCurvatureWeight`, `PaperLib.AnalyticNumberTheory.nowakExponentialSum`, and the theorem `PaperLib.AnalyticNumberTheory.nowak_borelMean_latticePointDiscrepancy_asymptotic`.
- **Unmarked domain witnesses under standard Lean axioms**: `PaperLib.AnalyticNumberTheory.closedBall_unit_satisfies_nowak_hypotheses` (verifying every hypothesis of the Borel-mean pillar on the unit $3$-ball with `nowakCurvatureWeight = 2`) and `PaperLib.AnalyticNumberTheory.unitCube3` with `PaperLib.AnalyticNumberTheory.not_isSmoothEuclideanDomain_unitCube3` and `PaperLib.AnalyticNumberTheory.exists_latticePointDiscrepancy_unitCube3_le_neg_mul` (showing why smooth positive-curvature boundaries are essential).

**Public declarations** (extracted from source; the module docstring lists none)

`supportPoint`, `supportPoint_def`, `supportPoint_mem`, `inner_supportPoint_eq`, `supportPoint_mem_frontier`, `supportPoint_closedBall_zero`, `exists_bounds_euclideanPrincipalCurvatures_of_pos`, `nowakCurvatureWeight`, `nowakCurvatureWeight_def`, `nowakCurvatureWeight_closedBall_zero`, `exists_bounds_nowakCurvatureWeight`, `nowakExponentialSum`, `nowakExponentialSum_def`, `nowak_borelMean_latticePointDiscrepancy_asymptotic`, `closedBall_unit_satisfies_nowak_hypotheses`, `unitCube3`, `unitCube3_def`, `mem_unitCube3_iff`, `unitCube3_volume`, `not_isSmoothEuclideanDomain_unitCube3`, `exists_latticePointDiscrepancy_unitCube3_le_neg_mul`

**Sources**: [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Krätzel & Nowak 1991](https://doi.org/10.1007/bf01321717), *Lattice points in large convex bodies*; [Müller 1997](https://doi.org/10.4064/aa-80-1-89-100), *On the average order of the lattice rest of a convex body*; [Hafner 1981](https://doi.org/10.1007/bf01393875), *New omega theorems for two classical lattice point problems*


### Two-Dimensional Quadratic and Definite Morse Stationary Phase

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.QuadraticPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/QuadraticPhase.lean) · 2 public theorems · 2 definitions · 1,401 lines

This module proves sharp $O(\lambda^{-2})$ remainder estimates for two-dimensional stationary-phase integrals:

1. **Split-signature quadratic stationary phase in dimension two**: for $\dim E_- + \dim E_+ = 2$, five-fold Fourier decay combined with the Fresnel--Fourier dual identity and $|e^{i\theta} - 1| \le |\theta|$ yields the $O(A / \lambda^2)$ remainder.
2. **Tilted strictly convex two-dimensional Morse stationary phase**: parametric Morse congruence of the segment-averaged Hessian reduces $\psi(z_* + u) - \psi(z_*) - \langle \nabla\psi(z_*), u \rangle$ to $\frac{1}{2}\|w\|^2$, yielding a uniform $O(\lambda^{-2})$ asymptotic across all tilts $\mu \in \mathbb{R}^2$ and signs $\sigma \in \{1, -1\}$.

**Main results**

- `PaperLib.LatticePointDiscrepancy.exists_norm_splitQuadraticIntegral_sub_leading_le_inv_sq`: second-order $O(A / \lambda^2)$ Fresnel--Fourier remainder in total dimension two.
- `PaperLib.LatticePointDiscrepancy.exists_tilted_convex_phase_oscillatory_asymptotic_2d`: uniform $O(\lambda^{-2})$ stationary and non-stationary oscillatory integral asymptotics for linearly tilted strictly convex smooth phases on two-dimensional balls.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Two-Dimensional Quadratic and Definite Morse Stationary Phase. (2 declarations; Hörmander 1990; Milnor 1963)

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory. (AM-51)*; [Hörmander 1990](https://doi.org/10.1007/978-3-642-96750-4), *The analysis of linear partial differential operators*


### Lattice-Point Counting, Smooth Strict Convexity, and Axis-of-Revolution Support Estimates

`PaperLib.NumberTheory.IntegralLattice.LatticePointDiscrepancy.SmoothConvexSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/LatticePointDiscrepancy/SmoothConvexSupport.lean) · 25 public theorems · 5 definitions · 1,375 lines

Flags: 2 formalization caveats

Foundational Euclidean convex-geometry, differential-geometric, and lattice-point counting estimates in dimension $3$, proved entirely under standard Lean axioms:

- **Lattice-point counting & discrepancy**: `PaperLib.AnalyticNumberTheory.intThreeBox`, `PaperLib.AnalyticNumberTheory.latticePointCount`, `PaperLib.AnalyticNumberTheory.latticePointDiscrepancy`, invariance under lattice-preserving linear isometries, explicit cube-filter formulas, polynomial growth and boundedness on compact intervals in $\mathbb{R}^3$, Lebesgue measurability on $[0, \infty)$, and the dyadic shell bound $\sum_{0 < \|m\| \le R} \|m\|^{-2} \le 250 R$.
- **Strict convexity from positive Gauss curvature**: invariance of `SpaceForm.IsEuclideanStrictConvex` under linear isometries and `PaperLib.SpaceForm.isEuclideanStrictConvex_of_pos_gaussCurvature` for smooth convex bodies in $\mathbb{R}^3$.
- **Axis-of-revolution support functions**: `PaperLib.ConvexBody.IsAxisOfRevolution`, inner/outer ball bounds for `ConvexBody.innerSupportFun`, cylindrical reduction to the $(u_1, 0, u_3)$-plane, coordinate-permutation reduction to the third axis, and uniform spectral boxes along $(1, 0, 1)$.

**Main declarations**

- `PaperLib.AnalyticNumberTheory.latticePointCount`, `PaperLib.AnalyticNumberTheory.latticePointDiscrepancy`, `PaperLib.AnalyticNumberTheory.exists_abs_latticePointDiscrepancy_le`, `PaperLib.AnalyticNumberTheory.exists_bddOn_latticePointDiscrepancy`, `PaperLib.AnalyticNumberTheory.aestronglyMeasurable_latticePointDiscrepancy`
- `PaperLib.AnalyticNumberTheory.intThreeBox`, `PaperLib.AnalyticNumberTheory.sum_inv_norm_sq_int3_le`
- `PaperLib.SpaceForm.isEuclideanStrictConvex_of_pos_gaussCurvature`
- `PaperLib.ConvexBody.IsAxisOfRevolution`, `PaperLib.ConvexBody.isAxisOfRevolution_closedBall_zero`, `PaperLib.ConvexBody.exists_norm_bounds_innerSupportFun`, `PaperLib.ConvexBody.innerSupportFun_eq_of_isAxisOfRevolution_two`, `PaperLib.ConvexBody.exists_axisTwo_equiv_of_isAxisOfRevolution`, `PaperLib.ConvexBody.exists_spectral_box_innerSupportFun`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Krätzel & Nowak 1991](https://doi.org/10.1007/bf01321717), *Lattice points in large convex bodies*; [Müller 1997](https://doi.org/10.4064/aa-80-1-89-100), *On the average order of the lattice rest of a convex body*


### Kneser Neighbor Graphs, Walk Invariants, Isotropic Existence, and the Rank-`16` Bridge

`PaperLib.NumberTheory.IntegralLattice.NeighborWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/NeighborWalk.lean) · 67 public theorems · 11 definitions · 1,009 lines

This module organizes Kneser's `p`-neighbor relation on integral symmetric lattices in a rational vector space `V` into an undirected simple graph `PaperLib.IntegralLattice.neighborGraph`, proves functoriality and walk-level arithmetic/genus invariance, establishes universal odd-prime isotropic neighbor existence in rank `≥ 4` via finite-field quadric point counts, and constructs an explicit `2`-neighbor edge in rank `16` between `D₁₆⁺` and a lattice isometric to `E₈ ⊕ E₈`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.IntegralLattice.neighborGraph`, `PaperLib.IntegralLattice.IsNeighborReachable`, `PaperLib.IntegralLattice.IsEvenNeighborReachable`: Kneser's `p`-neighbor simple graph and its walk and even-walk reachability relations.
- `PaperLib.IntegralLattice.neighborGraphIso`: simple-graph isomorphism induced by lattice transport along `f : V ≃ₗ[ℚ] W`.
- `PaperLib.IntegralLattice.d16PlusFirstBlockOnes`, `PaperLib.IntegralLattice.d16PlusTwoNeighbor`, `PaperLib.IntegralLattice.e8PowTwoGlueVector`, `PaperLib.IntegralLattice.e8PowTwoIsometryD16PlusTwoNeighbor`: explicit rank-`16` `2`-neighbor of `D₁₆⁺` and its isometry with `E₈ ⊕ E₈`.

**Main results**

- `PaperLib.IntegralLattice.IsNeighborReachable.form_eq`, `PaperLib.IntegralLattice.IsNeighborReachable.signature_eq`, `PaperLib.IntegralLattice.IsNeighborReachable.finrank_eq`, `PaperLib.IntegralLattice.IsNeighborReachable.determinant_eq`, `PaperLib.IntegralLattice.IsNeighborReachable.discriminant_eq`, `PaperLib.IntegralLattice.IsNeighborReachable.isUnimodular_iff`, `PaperLib.IntegralLattice.IsNeighborReachable.isPosDef_iff`, `PaperLib.IntegralLattice.IsNeighborReachable.isNondegenerate_iff`, `PaperLib.IntegralLattice.IsNeighborReachable.sameGenus`, `PaperLib.IntegralLattice.IsNeighborReachable.isEven_iff`: invariants along `p`-neighbor walks.
- `PaperLib.IntegralLattice.exists_isotropic_mod_prime_of_four_le_finrank`, `PaperLib.IntegralLattice.exists_adj_neighborGraph_of_four_le_finrank`: universal existence of primitive mod-`p` isotropic vectors and same-genus `p`-neighbor edges at odd primes `p ∤ L.discriminant` in rank `≥ 4`.
- `PaperLib.IntegralLattice.adj_checkerboardPlusLattice_d16PlusTwoNeighbor`, `PaperLib.IntegralLattice.isEmpty_isometry_checkerboardPlusLattice_d16PlusTwoNeighbor`: explicit rank-`16` `2`-neighbor edge between `D₁₆⁺` and a non-isometric copy of `E₈ ⊕ E₈`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Coprime Erasure and Linear Diophantine Progression Identities

`PaperLib.NumberTheory.IntegralLattice.RationalMatrixLattice.CoprimeErasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/RationalMatrixLattice/CoprimeErasure.lean) · 23 public theorems · 2 definitions · 601 lines

This module develops the arithmetic of coprime divisor erasure (`PaperLib.Nat.coprimePart` and `PaperLib.Int.coprimePart`), linear coprime progressions, and greatest common divisor factorizations for bilinear integer combinations.

**Main definitions**

- `PaperLib.Nat.coprimePart`: largest natural divisor of `b` coprime to `a`.
- `PaperLib.Int.coprimePart`: largest natural divisor of `b.natAbs` coprime to `a.natAbs`.

**Main results**

- `PaperLib.Nat.coprimePart_dvd`, `PaperLib.Nat.coprime_coprimePart`, `PaperLib.Nat.dvd_coprimePart`, `PaperLib.Nat.coprimePart_pos`, `PaperLib.Nat.prime_dvd_coprimePart_iff`: divisibility, coprimality, and prime-factor characterization of `PaperLib.Nat.coprimePart`.
- `PaperLib.Int.gcd_sub_eq_one_iff_coprimePart`: reduction of `Int.gcd a (c * x - b) = 1` to `Int.gcd (PaperLib.Int.coprimePart c a) (c * x - b) = 1` when `a ≠ 0` and `Int.gcd b c = 1`.
- `PaperLib.Int.modEq_sub_mul_of_coprime`, `PaperLib.Int.bijOn_emod_sub_mul_of_coprime`: injectivity and bijectivity of `k ↦ (c * k - b) % a` on `Set.Ico (0 : ℤ) a` when `a > 0` and `Int.gcd a c = 1`.
- `PaperLib.Int.gcd_mul_one_add_mul_sub_eq_one`, `PaperLib.Int.gcd_mul_one_add_mul_gcdA_sub_eq_one`: linear coprime progression witness `x = 1 + b * u` for arbitrary `c * u + PaperLib.Int.coprimePart c a * v = 1` and its explicit `Int.gcdA` specialization.
- `PaperLib.Int.gcd_det_mul_add_eq_one`, `PaperLib.Int.gcd_det_mul_gcdA_add_gcdB`: coprimality of `a * d - b * c` and `c * x + d * y` for arbitrary `a * x + b * y = 1` and its `Int.gcdA`/`Int.gcdB` corollary.
- `PaperLib.Nat.gcd_mul_left_mul_right`, `PaperLib.Int.gcd_mul_left_mul_right`: product identity `gcd(a * x, b * y) * gcd(x, y) = gcd(a * x, y) * gcd(x, b * y)` for coprime `a, b`.
- `PaperLib.Int.gcd_add_mul_dvd_mul`, `PaperLib.Int.gcd_add_mul_eq_mul_of_modEq`, `PaperLib.Int.gcd_add_mul_eq_mul`: divisibility `Int.gcd (a * x + b * y) (c * y) ∣ (a * c).natAbs` for coprime `x, y` and attainment `Int.gcd (a * x + b * y) (c * y) = (a * c).natAbs` for any modular inverse `u` and its `Int.gcdA` specialization.

**Literature-linked results**

- *theorem, close match* — Multiplicativity, exact coprimality properties, and existence of coprime linear combinations. (23 declarations; Cohen 1993; Davenport 1980)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Symplectic Conjugacy and Rational Matrix Greatest Common Divisors

`PaperLib.NumberTheory.IntegralLattice.RationalMatrixLattice.MatrixGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/RationalMatrixLattice/MatrixGcd.lean) · 28 public theorems · 6 definitions · 383 lines

Flags: 1 formalization caveat

This module defines the `2 × 2` standard skew-symmetric matrix `PaperLib.Matrix.stdSkewTwo` and the rational matrix greatest common divisor and primitive integer part (`PaperLib.Matrix.intGcd`, `PaperLib.Matrix.ratGcd`, `PaperLib.Matrix.primPart`) for matrices over `ℤ` and `ℚ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.stdSkewTwo`: the standard `2 × 2` skew-symmetric matrix `[[0, -1], [1, 0]]`.
- `PaperLib.Matrix.intGcd`: greatest common divisor of the entries of an integer matrix.
- `PaperLib.Matrix.denLcm`, `PaperLib.Matrix.clearDen`: common denominator LCM and cleared integer matrix of a rational matrix.
- `PaperLib.Matrix.ratGcd`, `PaperLib.Matrix.primPart`: rational matrix GCD `gcd(M) ≥ 0` and primitive integer matrix `M̃` satisfying `ratGcd M • M̃.map Int.cast = M`.

**Main results**

- `PaperLib.Matrix.mul_stdSkewTwo_mul_transpose`: the `2 × 2` symplectic conjugacy identity `M * stdSkewTwo R * Mᵀ = M.det • stdSkewTwo R`.
- `PaperLib.Matrix.ratGcd_smul_primPart`, `PaperLib.Matrix.intGcd_primPart`, `PaperLib.Matrix.primPart_ne_zero`: canonical decomposition `ratGcd M • (primPart M).map Int.cast = M` and primitivity `intGcd (primPart M) = 1` for `M ≠ 0`.
- `PaperLib.Matrix.ratGcd_smul_prim_intMatrix`, `PaperLib.Matrix.primPart_smul_prim_intMatrix`: recovery of `r > 0` and `M` on `r • M.map Int.cast` when `intGcd M = 1`.
- `PaperLib.Matrix.mulVec_mem_int_iff_primPart`: characterization of `M *ᵥ v ∈ ℤᵐ` via `((ratGcd M).den : ℤ) ∣ (primPart M *ᵥ v) i`.

**Literature-linked results**

- *theorem, close match* — Unimodular invariance of integer and rational matrix GCDs and symplectic trace/determinant identities Mᵀ J M = det(M) J. (28 declarations; Cohen 1993; Kitaoka 1993)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Integral Preimage Sublattices of Rational `2 × 2` Matrices

`PaperLib.NumberTheory.IntegralLattice.RationalMatrixLattice.PreimageSublattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/RationalMatrixLattice/PreimageSublattice.lean) · 16 public theorems · 4 definitions · 1,284 lines

This module develops explicit integral lattice bases for planar linear congruences and rational `2 × 2` matrix preimage sublattices `{v ∈ ℤ² | Q *ᵥ v ∈ ℤ²}`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.linearCongruenceBasis`: constructive `2 × 2` integer basis matrix for `{v ∈ ℤ² | a v₀ + b v₁ ∈ c ℤ}`.
- `PaperLib.Matrix.unitDetRowBasis`: unimodular `2 × 2` integer matrix whose first column is `(Int.gcdA x y, Int.gcdB x y)` and whose second column is `(-y, x)`.
- `PaperLib.Matrix.rankOneRowPrimitive`: primitive integer row direction of a rank-one `2 × 2` integer matrix.
- `PaperLib.Matrix.ratPreimageBasis`: constructive `2 × 2` integer basis matrix for `{v ∈ ℤ² | Q *ᵥ v ∈ ℤ²}` across all three rank regimes.

**Main results**

- `PaperLib.Matrix.range_mulVec_eq_iff_exists_unimodular` and `PaperLib.Matrix.range_mulVec_eq_and_det_pos_iff`: `GL₂(ℤ)` and oriented `SL₂(ℤ)` uniqueness of integer basis matrices spanning a given full-rank sublattice of `ℤ²`.
- `PaperLib.Matrix.det_linearCongruenceBasis`, `PaperLib.Matrix.range_mulVec_linearCongruenceBasis`, and `PaperLib.Matrix.linearCongruenceBasis_eq_of_ne_zero`: determinant formula, column-lattice characterization, and off-diagonal factorization over `ℚ` when `b ≠ 0` for `PaperLib.Matrix.linearCongruenceBasis`.
- `PaperLib.Matrix.det_ratPreimageBasis`, `PaperLib.Matrix.range_mulVec_ratPreimageBasis`, `PaperLib.Matrix.natAbs_det_eq_of_range_mulVec_ratPreimage`, and `PaperLib.Matrix.det_eq_of_range_mulVec_ratPreimage`: determinant formula `q_Q² / gcd(q_Q, |det Q̃|)`, column-lattice characterization, and `GL₂(ℤ)`/`SL₂(ℤ)` uniqueness for `{v ∈ ℤ² | Q *ᵥ v ∈ ℤ²}` across all three rank regimes (`Q = 0`, `Q ≠ 0 ∧ (primPart Q).det = 0`, and `(primPart Q).det ≠ 0`).

**Literature-linked results**

- *theorem, close match* — GL₂(ℤ)/SL₂(ℤ) basis uniqueness and explicit basis construction for {v ∈ ℤ² | M v ∈ ℤ²}. (16 declarations; Cohen 1993; Kitaoka 1993)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Reed–Solomon Lattices, Craig Lattices, and Minimum Distance Bounds

`PaperLib.NumberTheory.IntegralLattice.ReedSolomonLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/ReedSolomonLattice/Basic.lean) · 33 public theorems · 6 definitions · 850 lines

This module formalizes Reed–Solomon lattices and Craig lattices in $\mathbb{R}^q$ as `Submodule ℤ (Fin q → ℝ)` objects, establishes their topological discreteness and exact integer ranks, proves the $\ell_1$ and $\ell_p$ minimum distance lower bounds via Newton's identities and Vieta's formula, and introduces the prefix binary target vector and Reed–Solomon binary coset used for local-density bounds on binary cosets of Reed–Solomon lattices.

**Main definitions**

- `PaperLib.ReedSolomonLattice.rsLattice`: the Reed–Solomon lattice $\Lambda_{q, m} \subseteq \mathbb{Z}^q$ of vectors satisfying $\sum_{i=1}^q i^j x_i \equiv 0 \pmod{q}$ for $0 \le j < m$.
- `PaperLib.ReedSolomonLattice.sumZero`: the zero-sum hyperplane submodule in $\mathbb{R}^q$.
- `PaperLib.ReedSolomonLattice.craigLattice`: the Craig lattice $A_{q-1}^{(m)} = \Lambda_{q, m} \cap \{x : \sum_i x_i = 0\}$.
- `PaperLib.ReedSolomonLattice.prefixBinaryVec`: the prefix binary vector $(1, \dots, 1, 0, \dots, 0) \in \{0, 1\}^q$ of Hamming weight $h$.
- `PaperLib.ReedSolomonLattice.rsBinaryCoset`: the binary coset set $S_2(\vec{y}, h) = \{x \in (\Lambda_{q, k} + \vec{y}) \cap \{0, 1\}^q : \|x\|_1 = h\}$ for the prefix binary target vector $\vec{y} = \mathrm{prefixBinaryVec}(q, h)$.

**Main results**

- `PaperLib.ReedSolomonLattice.mem_rsLattice_iff`, `PaperLib.ReedSolomonLattice.mem_rsLattice_iff_modEq`, `PaperLib.ReedSolomonLattice.intCast_mem_rsLattice_iff`, `PaperLib.ReedSolomonLattice.rsLattice_antitone`, `PaperLib.ReedSolomonLattice.q_smul_mem_rsLattice`: membership characterizations, antitonicity, and $q \mathbb{Z}^q$ containment for $\Lambda_{q, m}$.
- `PaperLib.ReedSolomonLattice.mem_sumZero_iff`, `PaperLib.ReedSolomonLattice.mem_craigLattice_iff`, `PaperLib.ReedSolomonLattice.mem_craigLattice_iff_modEq`, `PaperLib.ReedSolomonLattice.craigLattice_eq_rsLattice_inf_sumZero`, `PaperLib.ReedSolomonLattice.craigLattice_le_rsLattice`: membership and intersection identities for the Craig lattice $A_{q-1}^{(m)}$.
- `PaperLib.ReedSolomonLattice.rsBinaryCoset_finite`, `PaperLib.ReedSolomonLattice.prefixBinaryVec_mem_rsBinaryCoset`, `PaperLib.ReedSolomonLattice.one_le_ncard_rsBinaryCoset`, `PaperLib.ReedSolomonLattice.sub_prefixBinaryVec_mem_craigLattice_of_mem_rsBinaryCoset`, `PaperLib.ReedSolomonLattice.ncard_rsBinaryCoset_one`: finiteness, nonemptiness for $h \le q$, Craig-lattice difference membership, and exact cardinality $\binom{q}{h}$ at $k = 1$.
- `PaperLib.ReedSolomonLattice.discreteTopology_rsLattice`, `PaperLib.ReedSolomonLattice.discreteTopology_craigLattice`, `PaperLib.ReedSolomonLattice.finrank_rsLattice`, `PaperLib.ReedSolomonLattice.finrank_craigLattice`: discreteness and exact integer ranks $\mathrm{rank}(\Lambda_{q, m}) = q$ and $\mathrm{rank}(A_{q-1}^{(m)}) = q - 1$.
- `PaperLib.ReedSolomonLattice.sum_abs_ge_two_mul_of_mem_rsLattice`, `PaperLib.ReedSolomonLattice.sum_abs_rpow_ge_two_mul_of_mem_rsLattice`, `PaperLib.ReedSolomonLattice.rpow_sum_abs_rpow_ge_of_mem_rsLattice`, `PaperLib.ReedSolomonLattice.sqrt_sum_sq_ge_of_mem_rsLattice`, `PaperLib.ReedSolomonLattice.sum_abs_ge_two_mul_of_mem_craigLattice`, `PaperLib.ReedSolomonLattice.sum_abs_rpow_ge_two_mul_of_mem_craigLattice`, `PaperLib.ReedSolomonLattice.rpow_sum_abs_rpow_ge_of_mem_craigLattice`: minimum distance lower bounds $\lambda_1^{(p)}(\Lambda_{q, m}) \ge (2 m)^{1 / p}$ and $\lambda_1^{(p)}(A_{q-1}^{(m)}) \ge (2 m)^{1 / p}$ for prime $q$ and $1 \le m \le q / 2$.
- `PaperLib.ReedSolomonLattice.rsLattice_sharpness_two_mul_gt`, `PaperLib.ReedSolomonLattice.craigLattice_sharpness_not_prime`, `PaperLib.ReedSolomonLattice.rsLattice_sharpness_not_prime`: sharpness counterexamples showing that neither $2 m \le q$ nor primality of $q$ can be dropped.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Reed & Solomon 1960](https://doi.org/10.1137/0108018), *Polynomial Codes Over Certain Finite Fields*; [Craig 1978](https://doi.org/10.1112/s0025579300009256), *Extreme forms and cyclotomy*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Wan's Binary Coset Density Estimates for Reed–Solomon Lattices

`PaperLib.NumberTheory.IntegralLattice.ReedSolomonLattice.WanDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/ReedSolomonLattice/WanDensity.lean) · 6 public theorems · 0 definitions · 371 lines

This module derives the conditional endpoint refinements of Daqing Wan's (2026) density lower bounds on the Reed–Solomon binary coset `PaperLib.ReedSolomonLattice.rsBinaryCoset q k h` at $k = \lfloor \alpha q^{1/4} / 2 \rfloor$, and proves unconditional base cases ($k \in \{1, 2\}$ and exact counting at $k = 1$) and hypothesis-sharpness counterexamples ($q < 2k$) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ReedSolomonLattice.wan_reedSolomon_binaryCoset_two_mul_eventually_ge`, `PaperLib.ReedSolomonLattice.wan_reedSolomon_binaryCoset_two_mul_rpow_eventually_ge`: conditional endpoint refinements at $k = \lfloor \alpha q^{1/4} / 2 \rfloor$ ($0 < \alpha < 1$) deriving $\lvert S_2(\vec{y}, 2k) \rvert \ge q^{k/2}$ and $\lvert S_2(\vec{y}, 2k) \rvert \ge 2^{c q^{1/4} \log q}$ for all sufficiently large primes $q$ from Wan's explicit finite-$q$ lower bound.
- `PaperLib.ReedSolomonLattice.wan_bound_unconditional_of_le_two`, `PaperLib.ReedSolomonLattice.wan_bound_unconditional_k_one_exact`, `PaperLib.ReedSolomonLattice.wan_sharpness_two_mul_gt`, `PaperLib.ReedSolomonLattice.wan_sharpness_three_two`: unconditional base-case witnesses ($k \in \{1, 2\}$ and exact $k = 1$ count) and $2k \le q$ sharpness counterexamples proved under standard Lean axioms.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Li & Wan 2008](https://doi.org/10.1016/j.ffa.2008.05.003), *On the subset sum problem over finite fields*; [Craig 1978](https://doi.org/10.1112/s0025579300009256), *Extreme forms and cyclotomy*


### Representation Local Densities of Integral Quadratic Forms and Hanke's Lemma

`PaperLib.NumberTheory.IntegralLattice.RepresentationDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/RepresentationDensity.lean) · 42 public theorems · 5 definitions · 876 lines

Develops `modZMod` (reduction of `Q : QuadraticForm ℤ (Fin n → ℤ)` modulo any `N : ℕ` without inverting `2`), representation local densities `repLocalDensityCount`, `repLocalDensityNorm`, and `repLocalDensity` with `GL (Fin n) ℤ` invariance, Hanke's stabilization lemma for odd primes `p ∤ m` (with a sharpness counterexample at `p = 3, m = 0`), and explicit mod-`p` counts and local densities for rank-5 superspecial endomorphism lattices (`superspecialRankFiveForm`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `QuadraticMap.modZMod`: reduction modulo `N : ℕ` of an integral quadratic form without dividing by `2`.
- `QuadraticMap.repLocalDensityCount`, `QuadraticMap.repLocalDensityNorm`, `QuadraticMap.repLocalDensity`: mod-`p ^ a` representation counts, normalized counts, and representation local densities.
- `QuadraticMap.superspecialRankFiveForm`: rank-5 integral quadratic form `x y + ε z ^ 2 + p w ^ 2 - p ε u ^ 2`.

**Main results**

- `QuadraticMap.modZMod_apply_intCast`, `QuadraticMap.modZMod_map_castHom`, `QuadraticMap.modZMod_comp_linearMap`: compatibility of `modZMod` with integer lifts, `ZMod.castHom`, and integral linear maps.
- `QuadraticMap.repLocalDensity_comp_gl`: `GL (Fin n) ℤ` invariance of `repLocalDensity`.
- `QuadraticMap.repLocalDensityCount_succ_of_odd_of_not_dvd`, `QuadraticMap.repLocalDensity_eq_of_odd_of_not_dvd`: Hanke's stabilization lemma for odd primes `p ∤ m`.
- `QuadraticMap.repLocalDensity_superspecialRankFiveForm`, `QuadraticMap.repLocalDensity_eq_zero_of_modZMod_eq_nonsquare_mul_sq`, `QuadraticMap.repLocalDensity_eq_two_of_modZMod_eq_square_mul_sq`, `QuadraticMap.repLocalDensity_le_two_of_modZMod_eq_mul_sq`: explicit local densities and bounds for rank-5 superspecial forms and degenerate rank-1 mod-`p` reductions.

**Literature-linked results**

- *theorem, exact match* — Hensel-lifting stabilization of normalized modulo-p^a representation densities at non-singular targets and multiplicative local-density properties. (42 declarations; Siegel 1935; Kitaoka 1993; Conway & Sloane 1988)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Siegel 1935](https://doi.org/10.2307/1968644), *Über die analytische Theorie der quadratischen Formen*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Conway & Sloane 1988](https://doi.org/10.1098/rspa.1988.0107), *Low-dimensional lattices. IV. The mass formula*


### Dyadic Unimodular Densities, Valuation-1 Local Densities, and Genus Mass

`PaperLib.NumberTheory.IntegralLattice.SiegelMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/SiegelMass.lean) · 46 public theorems · 9 definitions · 913 lines

Flags: 3 formalization caveats

This module develops local-density and positive-definite genus-mass infrastructure for integral lattices over `ℤ` and `ℤ_[p]`:

1. **Conway–Sloane dyadic unimodular inverse densities**: the octane invariant `dyadicOctane`, the normalized inverse dyadic unimodular local density `dyadicUnimodularInvDensity` (returning `0` for rank `< 3`, for Type II in odd rank, and for parity-incompatible octanes including even octanes in odd rank), case evaluations, and exact algebraic cancellation sums across complementary octane pairs.
2. **Odd-prime local densities for valuation-`1` determinants**: exact formulas and multiplicative `1 ± p^{-m}` bounds for `(α_p(A) / 2)⁻¹` when `p` is an odd prime and `v_p(det A) = 1` (in particular for integral lattices of prime determinant `det S = p`).
3. **Total positive definite proper class number and genus mass**: the finite sets `posDefDetClasses n m`, `posDefDetProperClasses n m`, and `posDefDetGenera n m`, the total proper class number `H⁺(n, m)` (`totalPosDefProperClassNumber n m`) and total genus mass `M(n, m)` (`totalPosDefGenusMass n m`), and their exact rank-`1` evaluations `H⁺(1, m) = 1`, `M(1, m) = 1 / 2`, and `H⁺(1, m) = 2 M(1, m)` for `m ≥ 1`.
4. **Rank-`1` sharpness of Siegel's mass formula**: exact evaluation of `(α_2((1)) / 2)⁻¹ = 1 / 2` and of the full Euler product `∏' p, (α_p((1)) / 2)⁻¹ = 1 / 2` for `I_1`, proving that `2 π^{-1/2} Γ(1/2)` times the Euler product equals `1 ≠ 1 / 2 = m(I_1)`.

**Main definitions**

- `PaperLib.NumberTheory.IntegralLattice.dyadicOctane`, `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity`: Conway–Sloane octane invariant in `ZMod 8` and dyadic unimodular inverse normalized local density.
- `PaperLib.NumberTheory.IntegralLattice.posDefDetClasses`, `PaperLib.NumberTheory.IntegralLattice.posDefDetProperClasses`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefProperClassNumber`, `PaperLib.NumberTheory.IntegralLattice.posDefDetGenera`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefGenusMass`: positive definite isometry classes, proper classes, genera, total proper class number `H⁺(n, m)`, and genus mass `M(n, m)`.

**Main results**

- `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity_odd_add_pair`, `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity_even_typeI_add_zero_four`, `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity_even_typeI_add_two_six`, `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity_even_typeI_add_typeII_zero`, `PaperLib.NumberTheory.IntegralLattice.dyadicUnimodularInvDensity_even_typeI_add_typeII_four`: dyadic unimodular inverse-density cancellation sums across complementary octane pairs.
- `PaperLib.NumberTheory.IntegralLattice.invHalfLocalDensity_valuation_det_eq_one_odd_rank`, `PaperLib.NumberTheory.IntegralLattice.invHalfLocalDensity_valuation_det_eq_one_odd_rank_full`, `PaperLib.NumberTheory.IntegralLattice.invHalfLocalDensity_valuation_det_eq_one_even_rank`, `PaperLib.NumberTheory.IntegralLattice.localDensity_prime_det_of_odd_odd_rank`, `PaperLib.NumberTheory.IntegralLattice.localDensity_prime_det_of_odd_even_rank`, `PaperLib.NumberTheory.IntegralLattice.localDensity_prime_det_of_odd_odd_rank_bounds`: odd-prime local densities for valuation-`1` and prime determinants.
- `PaperLib.NumberTheory.IntegralLattice.finite_posDefDetClasses`, `PaperLib.NumberTheory.IntegralLattice.finite_posDefDetProperClasses`, `PaperLib.NumberTheory.IntegralLattice.finite_posDefDetGenera`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefProperClassNumber_one_one`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefGenusMass_one_one`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefProperClassNumber_one_one_eq_two_mul_genusMass`, `PaperLib.NumberTheory.IntegralLattice.totalPosDefProperClassNumber_one_of_pos`: finiteness and rank-`1` evaluation of `H⁺(1, m)` and `M(1, m)`.
- `PaperLib.NumberTheory.IntegralLattice.siegel_mass_formula_rank_one_counterexample`, `PaperLib.NumberTheory.IntegralLattice.hasProd_invHalfLocalDensity_unit_fin_one`, `PaperLib.NumberTheory.IntegralLattice.siegel_mass_formula_rank_one_tprod_ne`: rank-`1` Euler-product evaluation and sharpness counterexample for Siegel's mass formula.

**Literature-linked results**

- *theorem, exact match* — Pairwise octane summation identities for Conway–Sloane dyadic densities, odd-prime valuation-1 local densities, proper class and genus finiteness and rank-one evaluations, and rank-one sharpness of Siegel's mass formula. (46 declarations; Siegel 1935; Conway & Sloane 1988; Conway & Sloane 1999)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Siegel 1935](https://doi.org/10.2307/1968644), *Über die analytische Theorie der quadratischen Formen*; [Conway & Sloane 1988](https://doi.org/10.1098/rspa.1988.0107), *Low-dimensional lattices. IV. The mass formula*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Reduction of Integral and Torsion Points Modulo Primes of Good Reduction

`PaperLib.NumberTheory.IntegralLattice.TorsionIntegralPoints.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/TorsionIntegralPoints/Reduction.lean) · 32 public theorems · 1 definitions · 710 lines

Let `A` be a Dedekind domain with fraction field `F`, and let `E` be a Weierstrass curve over `A`. At any height-one prime `u` of `A` where `E` has good reduction (`E.Δ ∉ u.asIdeal`), specialization modulo `u` defines an additive homomorphism `Affine.Point.reductionHom (u.valuation F)` from `(E.baseChange F).toAffine.Point` to the reduced point group over the residue field. This module connects relative coordinate integrality (`E.integralPointSet F`) to modular reduction and derives sharp divisibility laws for rational torsion orders across both odd primes and `p = 2`:

1. **Kernel avoidance for relative integral points**: Over any valuation bounded by `1` on the base ring—and in particular at every height-one prime `u` of a Dedekind domain `A`—points of `E.integralPointSet F` have integral `x`-coordinate and never lie in the kernel of reduction.
2. **Rational torsion divisibility modulo odd and dyadic primes**: Specializing to `E : WeierstrassCurve ℤ` at a prime `p` with `¬ (p : ℤ) ∣ E.Δ`, both `#E(ℚ)_tors > 0` and `#Ẽ_p(𝔽_p) > 0` hold unconditionally, `#E(ℚ)[n] ∣ #Ẽ_p(𝔽_p)` whenever `¬ p ∣ n`, and `#E(ℚ)_tors ∣ #Ẽ_p(𝔽_p)` for every odd good prime `p ≠ 2`. At `p = 2` with `¬ (2 : ℤ) ∣ E.Δ`, combining kernel avoidance on `E.integralPoints` with uniqueness of non-integral rational torsion points yields `#E(ℚ)_tors ∣ 2 * #Ẽ_2(𝔽_2)`, sharpening to `#E(ℚ)_tors ∣ #Ẽ_2(𝔽_2)` whenever `Even E.a₁`. Coprime point-count criteria at two primes certify trivial rational torsion and infinite additive order of nonzero rational points.
3. **Sharpness of the dyadic factor of two at good reduction**: On `nonIntegralTwoTorsionCurve` (`y² + x y + y = x³ + 2 x² - 3 x - 1`, `Δ = 3025 = 5² · 11²`), `#W̃_{0,2}(𝔽_2) = 2`, `#W̃_{0,3}(𝔽_3) = 4`, and `#W_0(ℚ)_tors = 4`, showing `W_0` has good reduction at `p = 2` yet `#W_0(ℚ)_tors ∤ #W̃_{0,2}(𝔽_2)` and `#W_0(ℚ)_tors = 2 * #W̃_{0,2}(𝔽_2)`.
4. **Worked two-prime torsion triviality on `y² + y = x³ - x`**: On `curve37a1` (`Δ = 37`, `Even a₁`), `#Ẽ_{1,2}(𝔽_2) = 5` and `#Ẽ_{1,3}(𝔽_3) = 7` are coprime, certifying `AddCommGroup.torsion (curve37a1.baseChange ℚ).toAffine.Point = ⊥`.

**Main results**

- `PaperLib.WeierstrassCurve.instIsIntegralValuationSubringBaseChange`, `PaperLib.WeierstrassCurve.isElliptic_integralModel_baseChange_of_notMem`: valuation-ring integrality and good-reduction ellipticity for `E.baseChange F` at `u : HeightOneSpectrum A`.
- `PaperLib.WeierstrassCurve.reductionHom_ne_zero_of_mem_integralPointSet`, `PaperLib.WeierstrassCurve.reductionHom_ne_zero_of_notMem_of_mem_integralPointSet`, `PaperLib.WeierstrassCurve.disjoint_ker_reductionHom_integralPointSet`, `PaperLib.WeierstrassCurve.disjoint_ker_reductionHom_integralPointSet_of_notMem`: relative integral points avoid the kernel of reduction.
- `PaperLib.WeierstrassCurve.natCard_torsion_rat_pos`, `PaperLib.WeierstrassCurve.natCard_point_zmod_pos`: positivity guards for `Nat.card` on rational torsion and `ZMod p` point groups.
- `PaperLib.WeierstrassCurve.card_torsionBy_dvd_card_point_zmod`, `PaperLib.WeierstrassCurve.card_torsion_dvd_card_point_zmod_of_odd_prime`, `PaperLib.WeierstrassCurve.card_torsion_dvd_two_mul_card_point_zmod_two`, `PaperLib.WeierstrassCurve.card_torsion_dvd_card_point_zmod_two_of_even_a₁`: sharp torsion-order divisibility modulo odd and dyadic primes of good reduction.
- `PaperLib.WeierstrassCurve.torsion_eq_bot_of_coprime_card_point_zmod`, `PaperLib.WeierstrassCurve.torsion_eq_bot_of_coprime_two_mul_card_point_zmod_two`, `PaperLib.WeierstrassCurve.not_isOfFinAddOrder_of_coprime_two_mul_card_point_zmod_two`, `PaperLib.WeierstrassCurve.torsion_eq_bot_of_even_a₁_of_coprime_card_point_zmod_two`: two-prime coprime point-count criteria for trivial rational torsion and infinite order.
- `PaperLib.WeierstrassCurve.card_point_nonIntegralTwoTorsionCurve_zmod_two`, `PaperLib.WeierstrassCurve.card_point_nonIntegralTwoTorsionCurve_zmod_three`, `PaperLib.WeierstrassCurve.card_torsion_nonIntegralTwoTorsionCurve`, `PaperLib.WeierstrassCurve.not_card_torsion_nonIntegralTwoTorsionCurve_dvd_zmod_two`, `PaperLib.WeierstrassCurve.exists_good_reduction_two_not_card_torsion_dvd_card_point_zmod_two`: sharpness of the dyadic factor of `2` at good reduction.
- `PaperLib.WeierstrassCurve.card_point_curve37a1_zmod_two`, `PaperLib.WeierstrassCurve.card_point_curve37a1_zmod_three`, `PaperLib.WeierstrassCurve.torsion_curve37a1_eq_bot`: modular point counts and torsion triviality on `y² + y = x³ - x`.

**Literature-linked results**

- *theorem, close match* — Injectivity of prime-to-p torsion under good reduction of integral Weierstrass models, formal-group kernel bounds at p = 2, and triviality of Q-torsion under coprime mod-2 and mod-q point counts. (33 declarations; Silverman 2009; Silverman 1987; Serre & Tate 1968; Lutz 1937)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Silverman 1987](https://doi.org/10.1515/crll.1987.378.60), *A quantitative version of Siegel's theorem: integral points on elliptic curves and Catalan curves*; [Serre & Tate 1968](https://doi.org/10.2307/1970722), *Good Reduction of Abelian Varieties*; [Lutz 1937](https://doi.org/10.1515/crll.1937.177.238), *Sur l'équation y 2 = x 3 - Ax - B dans les corps p-adiques.*; [Ayad 1992](https://doi.org/10.1007/bf02567763), *Points S-entiers des courbes elliptiques*


### Hyperoctahedral Automorphism Groups and Odd Unimodular Masses up to Rank Nine

`PaperLib.NumberTheory.IntegralLattice.UnimodularMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IntegralLattice/UnimodularMass.lean) · 42 public theorems · 12 definitions · 992 lines

This module determines the hyperoctahedral (`O(I_ι)`, `SO(I_ι)`), norm-`1`-complement orthogonal sum (`O(I_ι ⊕ N)`), checkerboard (`O(D_n)` for `5 ≤ n`), and spinor (`O(D_n⁺)` for `8 ∣ n`, `8 < n`) automorphism groups together with the complete genus class sets, class numbers, and exact genus masses and proper masses of all odd unimodular positive definite genera of rank `n ≤ 9`. All declarations live in `namespace PaperLib.IntegralLattice` and are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.IntegralLattice.unitLatticeSignedIsometry`, `PaperLib.IntegralLattice.unitLatticeSignedEquiv`: signed coordinate permutations as self-isometries of `I_ι`, giving `(ι → ℤˣ) × Equiv.Perm ι ≃ Isometry (unitLattice ι) _`.
- `PaperLib.IntegralLattice.orthogonalSumUnitLatticeAutMulEquiv`: canonical group isomorphism `O(I_ι) × O(N) ≃* O(I_ι ⊕ N)` when `N` is positive definite with `N.vectorsOfNorm 1 = ∅`.
- `PaperLib.IntegralLattice.checkerboardSignedIsometry`, `PaperLib.IntegralLattice.checkerboardSignedEquiv`: signed-permutation parameterization of `O(D_n)` for `5 ≤ n`.
- `PaperLib.IntegralLattice.IsEvenSignTuple`, `PaperLib.IntegralLattice.checkerboardPlusSignedIsometry`, `PaperLib.IntegralLattice.checkerboardPlusSignedEquiv`: even-product sign tuples and signed-permutation parameterization of `O(D_n⁺)` for `8 ∣ n`, `8 < n`.

**Main results**

- `PaperLib.IntegralLattice.mem_vectorsOfNorm_one_unitLattice_iff`, `PaperLib.IntegralLattice.card_isometry_unitLattice`, `PaperLib.IntegralLattice.card_isometry_unitLattice_fin`, `PaperLib.IntegralLattice.index_specialOrthogonalGroup_unitLattice`, `PaperLib.IntegralLattice.card_specialOrthogonalGroup_unitLattice`: norm-`1` shell of `I_ι` and orders of `O(I_ι)` and `SO(I_ι)`.
- `PaperLib.IntegralLattice.card_isometry_unitLattice_orthogonalSum`, `PaperLib.IntegralLattice.card_isometry_unitLattice_one_orthogonalSum_typeE₈RootLattice`: automorphism order `|O(I_ι ⊕ N)| = 2 ^ #ι * (#ι)! * |O(N)|` and `|O(I₁ ⊕ E₈)| = 1393459200`.
- `PaperLib.IntegralLattice.card_isometry_checkerboardLattice`, `PaperLib.IntegralLattice.signedEquiv_mem_checkerboardPlusLattice_carrier_iff`, `PaperLib.IntegralLattice.card_isometry_checkerboardPlusLattice`: `|O(D_n)| = 2 ^ n * n!` (`5 ≤ n`) and `|O(D_n⁺)| = 2 ^ (n - 1) * n!` (`8 ∣ n`, `8 < n`).
- `PaperLib.IntegralLattice.IsPosDef.nonempty_isometry_unitLattice_of_not_isEven`, `PaperLib.IntegralLattice.genusClasses_unitLattice_of_le_eight`, `PaperLib.IntegralLattice.classNumber_unitLattice_of_le_eight`, `PaperLib.IntegralLattice.properClassNumber_unitLattice_of_le_eight`, `PaperLib.IntegralLattice.mass_unitLattice_of_le_eight`, `PaperLib.IntegralLattice.properMass_unitLattice_of_le_eight`: odd unimodular classification, class number `1`, and exact masses for `n ≤ 8`.
- `PaperLib.IntegralLattice.not_isEven_of_isPosDef_of_isUnimodular_of_finrank_eq_nine`, `PaperLib.IntegralLattice.sameGenus_unitLattice_nine`, `PaperLib.IntegralLattice.nonempty_isometry_of_isPosDef_of_isUnimodular_of_finrank_eq_nine`, `PaperLib.IntegralLattice.isEmpty_isometry_unitLattice_nine_orthogonalSum_typeE₈RootLattice`, `PaperLib.IntegralLattice.classNumber_unitLattice_nine`, `PaperLib.IntegralLattice.properClassNumber_unitLattice_nine`, `PaperLib.IntegralLattice.mass_unitLattice_nine`, `PaperLib.IntegralLattice.properMass_unitLattice_nine`: rank-`9` unimodular classification (`I₉` and `I₁ ⊕ E₈`), class number `2`, and `m(I₉) = 17 / 2786918400`, `m⁺(I₉) = 17 / 1393459200`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; Bourbaki 2002, *Lie Groups and Lie Algebras. Chapters 4--6*


