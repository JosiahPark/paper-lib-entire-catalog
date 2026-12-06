# Surface Singularity

Area `PaperLib.AlgebraicGeometry.SurfaceSingularity` of DeepMind's PaperLib: 12 modules, 463 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualLattice` | 183 | Rational Dual Lattice, Canonical Cycle, Lipman Cone, and Jump Supports |
| `GoodResolution` | 56 | Good Resolutions of Normal Complex Surface Singularities |
| `GradedAffineChart` | 7 | Affine Dedekind Charts of Graded Normal Surface Domains |
| `GradedCurveDivisor` | 10 | Demazure Divisors and Riemann–Roch Spaces on Graded Normal Surface Domains |
| `GradedCurvePlace` | 5 | Places of the Degree-Zero Curve of a Graded Normal Surface Domain |
| `GradedFunctionField` | 12 | Function Fields of Graded Normal Surface Domains |
| `MonodromicHodge` | 95 | Monodromic Mixed Hodge Structures and Steenbrink's Hodge Spectrum |
| `PinkhamCycleEuler` | 8 | Central-Weight Cycle Euler Differences on Seifert Star-Shaped Resolution Graphs |
| `PinkhamDemazure` | 8 | Dolgachev–Pinkham–Demazure Graded Dimension Formula on Weighted-Homogeneous Resolutions |
| `RationalPoincare` | 20 | Combinatorial Poincaré Series of Rational Resolution Graphs |
| `RationalPoincareInversion` | 3 | Tree-Branch Poincaré Inversion on Rational Resolution Graphs |
| `TopologicalSpectrum` | 56 | Topological Spectrum, Edge Congruence Systems, and Lipman-Cone Möbius Inversion |

### Rational Dual Lattice, Canonical Cycle, Lipman Cone, and Jump Supports

`PaperLib.AlgebraicGeometry.SurfaceSingularity.DualLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/DualLattice.lean) · 183 public theorems · 26 definitions · 1,393 lines

Given a weighted dual resolution graph `G : ResolutionGraph ι` on a finite curve index type `ι`, this module builds the rational intersection space $L \otimes \mathbb{Q} = (\iota \to \mathbb{Q})$, the dual lattice $L' = \mathrm{Hom}_{\mathbb{Z}}(L, \mathbb{Z}) \subset L \otimes \mathbb{Q}$, the antidual basis $\{E_i^*\}_{i \in \iota}$ satisfying $(E_i^*, E_j) = -\delta_{ij}$, the discriminant group $H = L' / L$, the rational canonical cycle $Z_K \in L'$, the rational and dual Lipman cones $\mathcal{S}_{\mathbb{Q}}, \mathcal{S}'$ together with Artin–Laufer closure on $\mathcal{S}$, componentwise floor/ceiling/fractional-part operations, and the combinatorial jumping-divisor support $D_c$ of $\lfloor Z + c F \rfloor$ on $\mathbb{R}$.

**Main declarations**

- `ofCycle`, `IsIntegralCycle`, `integralLattice`, `floorCycle`, `ceilCycle`, `fractCycle`, `floorCycleR`, `ceilCycleR`, `fractCycleR`, `jumpSupport`.
- `ResolutionGraph.interQ`, `ResolutionGraph.interQ_symm`, `ResolutionGraph.interQ_self_neg`, `ResolutionGraph.eq_zero_of_forall_interQ_basisCycle_eq_zero`, `ResolutionGraph.det_interMatrix_ne_zero`, `ResolutionGraph.isUnit_interMatrixQ`.
- `ResolutionGraph.dualBasis`, `ResolutionGraph.dualBasis_nonneg`, `ResolutionGraph.dualBasis_diag_pos`, `ResolutionGraph.dualBasis_pos_of_isConnected`, `ResolutionGraph.interQ_dualBasis_basisCycle`, `ResolutionGraph.interQ_dualBasis_dualBasis`, `ResolutionGraph.eq_sum_neg_interQ_basisCycle_smul_dualBasis`, `ResolutionGraph.linearIndependent_dualBasis`.
- `ResolutionGraph.dualLattice`, `ResolutionGraph.integralSubgroup`, `ResolutionGraph.discriminantGroup`, `ResolutionGraph.det_smul_mem_integralLattice`, `ResolutionGraph.natAbs_det_smul_mem_integralLattice`, `ResolutionGraph.instFiniteDiscriminantGroup`, `ResolutionGraph.IsRationalHomologySphere`.
- `ResolutionGraph.canonicalCycle`, `ResolutionGraph.interQ_canonicalCycle_basisCycle`, `ResolutionGraph.canonicalCycle_mem_dualLattice`, `ResolutionGraph.cycleEulerQ`, `ResolutionGraph.cycleEuler_eq_interQ`, `ResolutionGraph.hasIntegralCanonicalCycle_iff_isIntegralCycle`, `ResolutionGraph.canonicalCycle_nonneg_of_isMinimal`.
- `ResolutionGraph.ratLipmanCone`, `ResolutionGraph.dualLipmanCone`, `ResolutionGraph.lipmanCone`, `ResolutionGraph.nonneg_of_mem_ratLipmanCone`, `ResolutionGraph.apply_pos_of_mem_ratLipmanCone_of_isConnected`, `ResolutionGraph.inf_mem_ratLipmanCone`, `ResolutionGraph.lipmanClosure`, `ResolutionGraph.lipmanClosure_mem_lipmanCone`, `ResolutionGraph.le_lipmanClosure`, `ResolutionGraph.lipmanClosure_le`, `ResolutionGraph.lipmanClosure_sup_zero`.
- `ResolutionGraph.effectiveCycleAt`, `floorCycleR_linear_mono`, `exists_floorCycleR_linear_eq_on_Ico`, `exists_floorCycleR_linear_sub_eq_sub_reducedCycle`, `finite_jumpPoints_Icc`, `jumpSupport_add_one`.
- `ResolutionGraph.blowupOriginGraph`, `ResolutionGraph.exists_dualLattice_nonvacuity_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Rational dual lattice, discriminant group, rational homology sphere link predicate, rational canonical cycle Z_K, Lipman cone/closure, and threshold cycles L(c) = floor(Z_K + c F). (14 declarations; Artin 1966; Lipman 1969; Némethi 2005; Némethi 2022)
- *theorem, exact match* — Adjunction characterization and nonnegativity of Z_K on minimal graphs, and existence/uniqueness/monotonicity of the Artin-Laufer Lipman closure. (6 declarations; Artin 1966; Lipman 1969; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Lipman 1969](https://doi.org/10.1007/bf02684604), *Rational singularities with applications to algebraic surfaces and unique factorization*; [Némethi 2005](https://openalex.org/W3101156614), *On the Ozsváth-Szabó invariant of negative definite plumbed 3-manifolds*


### Good Resolutions of Normal Complex Surface Singularities

`PaperLib.AlgebraicGeometry.SurfaceSingularity.GoodResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/GoodResolution.lean) · 56 public theorems · 43 definitions · 1,444 lines

Canonical Layer 3 scheme-theoretic interface for a good resolution $\phi : \widetilde{X} \to X$ of a normal complex surface singularity $(X, o)$ over $\mathrm{Spec}\,\mathbb{C}$, built directly on `Scheme`, `SchemeWeilDivisor`, `CodimensionOnePoint`, `Scheme.Modules.Cohomology`, and `ResolutionGraph`.

**Main declarations**

- `AlgebraicGeometry.GoodSurfaceResolution`: structure packaging an affine normal Noetherian integral complex surface `base`, a smooth Noetherian integral complex resolution `resolution`, a proper birational modification `morphism : resolution ⟶ base` over $\mathrm{Spec}\,\mathbb{C}$ that is an isomorphism outside a closed point `singularity` of codimension $\ge 2$, the exceptional prime divisors `exceptionalPoint : ι ↪ CodimensionOnePoint resolution`, the connected weighted dual resolution graph `graph : ResolutionGraph ι`, and a canonical Weil divisor `canonicalDivisor`.
- `AlgebraicGeometry.GoodSurfaceResolution.exceptionalWeilDivisor`, `AlgebraicGeometry.GoodSurfaceResolution.cycleSheaf`, `AlgebraicGeometry.GoodSurfaceResolution.twistedCanonicalSheaf`, `AlgebraicGeometry.GoodSurfaceResolution.restrictedSheaf`, `AlgebraicGeometry.GoodSurfaceResolution.restrictionShortComplex`, `AlgebraicGeometry.GoodSurfaceResolution.IsTrivialOnCycle`: exceptional Weil divisors $E(l)$, divisor sheaves $\mathcal{O}_{\widetilde{X}}(l)$ and $\mathcal{O}_{\widetilde{X}}(K_{\widetilde{X}} + l)$, restricted sheaves $\mathcal{O}_D(L)$ with exact restriction complexes, and triviality on effective cycles.
- `AlgebraicGeometry.GoodSurfaceResolution.excIdeal`, `AlgebraicGeometry.GoodSurfaceResolution.mem_excIdeal_iff`, `AlgebraicGeometry.GoodSurfaceResolution.excIdeal_eq_sup_zero`, `AlgebraicGeometry.GoodSurfaceResolution.excIdeal_antitone`, `AlgebraicGeometry.GoodSurfaceResolution.excIdeal_zero`, `AlgebraicGeometry.GoodSurfaceResolution.excIdeal_sup_eq_inf`, `AlgebraicGeometry.GoodSurfaceResolution.existsUnique_mem_excIdeal_of_mem_sections`, `AlgebraicGeometry.GoodSurfaceResolution.excIdealLinearEquivCohomologyZero`: divisorial ideals $H^0(\widetilde{X}, \mathcal{O}_{\widetilde{X}}(-l)) \subset \Gamma(X, \mathcal{O}_X)$, their lattice and positivity identities (including $\phi_* \mathcal{O}_{\widetilde{X}}(-l) = \phi_* \mathcal{O}_{\widetilde{X}}(-l_+)$ via algebraic Hartogs), and canonical identification with $H^0(\widetilde{X}, \mathcal{O}_{\widetilde{X}}(-l))$.
- `AlgebraicGeometry.GoodSurfaceResolution.cohomDim`, `AlgebraicGeometry.GoodSurfaceResolution.divisorCohomDim`, `AlgebraicGeometry.GoodSurfaceResolution.cycleCohomDim`, `AlgebraicGeometry.GoodSurfaceResolution.twistedCanonicalCohomDim`, `AlgebraicGeometry.GoodSurfaceResolution.restrictedCohomDim`, `AlgebraicGeometry.GoodSurfaceResolution.geometricGenus`, `AlgebraicGeometry.GoodSurfaceResolution.idealCodim`, `AlgebraicGeometry.GoodSurfaceResolution.idealQuotDim`, `AlgebraicGeometry.GoodSurfaceResolution.hilbertFun`: cohomology dimensions, geometric genus $p_g(X, o)$, ideal codimensions, and the divisorial Hilbert function.
- `AlgebraicGeometry.GoodSurfaceResolution.pullbackDivisor`, `AlgebraicGeometry.GoodSurfaceResolution.exceptionalPart`, `AlgebraicGeometry.GoodSurfaceResolution.strictTransform`: total transform $\phi^* \mathrm{div}(f)$, exceptional part $\mathrm{div}_{\phi, E}(f)$, and strict transform of nonzero regular functions.

**Literature-linked results**

- *theorem, exact match* — Scheme-theoretic good resolution of a normal complex surface singularity, exceptional Weil divisors, cycle sheaves, and twisted canonical sheaves. (7 declarations; Artin 1966; Lipman 1969; Laufer 1973; Némethi 2022)
- *theorem, exact match* — Strict/exceptional pullback divisor splitting, divisorial filtration membership criterion, and monodromic realization building blocks. (5 declarations; Artin 1966; Lipman 1969; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Lipman 1969](https://doi.org/10.1007/bf02684604), *Rational singularities with applications to algebraic surfaces and unique factorization*; [Laufer 1973](https://doi.org/10.1007/bf01350842), *Taut two-dimensional singularities*


### Affine Dedekind Charts of Graded Normal Surface Domains

`PaperLib.AlgebraicGeometry.SurfaceSingularity.GradedAffineChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/GradedAffineChart.lean) · 7 public theorems · 4 definitions · 999 lines

Given a finite-type normal `ℕ`-graded domain `A = ⨁_{ℓ ≥ 0} 𝒜_ℓ` of Krull dimension `2` over a field `k` with `𝒜 0 = span k {1}` and effective grading, together with a nonzero positive-degree homogeneous element `x₀ ∈ 𝒜 d₀` (`d₀ > 0`), this module studies the degree-zero affine chart `B₀ = (A[x₀⁻¹])₀ ⊂ degreeZeroField 𝒜`.

**Main declarations**

- `AlgebraicGeometry.GradedSurfaceCurve.degreeZeroAwaySubalgebra`: the affine chart subalgebra `B₀ = (A[x₀⁻¹])₀ ⊆ degreeZeroField 𝒜`.
- `AlgebraicGeometry.GradedSurfaceCurve.mem_degreeZeroAwaySubalgebra_iff`: membership characterization in `B₀`.
- `AlgebraicGeometry.GradedSurfaceCurve.isFractionRing_degreeZeroAwaySubalgebra`: `Frac(B₀) = K₀`.
- `AlgebraicGeometry.GradedSurfaceCurve.finiteType_degreeZeroAwaySubalgebra`: `B₀` is of finite type over `k`.
- `AlgebraicGeometry.GradedSurfaceCurve.isIntegrallyClosed_degreeZeroAwaySubalgebra`: `B₀` is integrally closed.
- `AlgebraicGeometry.GradedSurfaceCurve.ringKrullDim_degreeZeroAwaySubalgebra`, `AlgebraicGeometry.GradedSurfaceCurve.isDedekindDomain_degreeZeroAwaySubalgebra`: `B₀` is a Dedekind domain of Krull dimension `1`.
- `AlgebraicGeometry.GradedSurfaceCurve.exists_homHeightOnePrime_over_prime`: lifting any nonzero prime ideal of `B₀` to a homogeneous height-one prime ideal `𝔭` of `A` missing `x₀`.

**Literature-linked results**

- *theorem, exact match* — Degree-zero subalgebra A_{(f)} of the localization of a graded normal surface domain at a nonzero homogeneous element. (1 declaration; Pinkham 1977; Dolgachev 1982; Hartshorne 1977)
- *theorem, exact match* — Finite type, normality, Krull dimension 1, Dedekind property of degree-zero charts, and lifting to homogeneous height-one primes. (5 declarations; Pinkham 1977; Matsumura 1987; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*


### Demazure Divisors and Riemann–Roch Spaces on Graded Normal Surface Domains

`PaperLib.AlgebraicGeometry.SurfaceSingularity.GradedCurveDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/GradedCurveDivisor.lean) · 10 public theorems · 10 definitions · 903 lines

Given a finite-type normal `ℕ`-graded domain `A = ⨁_{ℓ ≥ 0} 𝒜_ℓ` of Krull dimension `2` over a field `k` with `𝒜 0 = span k {1}` and effective grading, together with nonzero homogeneous elements `u ∈ 𝒜 (M + 1)` and `v ∈ 𝒜 M` giving the grade-one parameter `T = u / v ∈ Frac(A)`, this module constructs Pinkham–Dolgachev–Demazure's rational divisor `D_dem` on the places of the degree-zero function field `K₀ / k` and identifies each graded piece `𝒜_ℓ` with the Riemann–Roch space `L(⌊ℓ • D_dem⌋)`.

**Main declarations**

- `AlgebraicGeometry.GradedSurfaceCurve.homPrimeValuation`: discrete valuation on `Frac(A)` at a homogeneous height-one prime `𝔭` of `A`.
- `AlgebraicGeometry.GradedSurfaceCurve.placeRamIndex`, `placeRamIndex_pos`, `homPrimeValuation_ord_eq_place_ord_mul`: positive integer ramification index `e_P` relating the order along `A_𝔭` to the normalized place order `P.ord` on `K₀`.
- `AlgebraicGeometry.GradedSurfaceCurve.demazureCoeff`, `demazureSupport`, `demazureCoeff_eq_zero_of_notMem`, `demazureFloorDivisor`, `demazureFloorDivisor_coeff`: Demazure `ℚ`-divisor coefficients `ord_𝔭(T) / e_P`, finite support, and floor divisor `⌊ℓ • D_dem⌋`.
- `AlgebraicGeometry.GradedSurfaceCurve.gradedPieceLinearEquivRiemannRochSpace`: canonical `k`-linear isomorphism `𝒜 ℓ ≃ₗ[k] riemannRochSpace (demazureFloorDivisor ... ℓ)`.
- `AlgebraicGeometry.GradedSurfaceCurve.demazureFloorDivisor_degree_pos`, `demazureFloorDivisor_degree_formula`, `finrank_gradedPiece_eq_riemannRoch_large`, `dim_eq_degree_add_one_toNat_of_genus_zero`: positivity of `D_dem`, degree expansion via ceilings, large-degree Riemann–Roch formula for `finrank k (𝒜 ℓ)`, and genus-`0` exact RR dimension.

**Literature-linked results**

- *theorem, exact match* — Ramification indices, Demazure Q-divisor coefficients, floor divisors floor(l D), and linear equivalence A_l = H^0(C, O(floor(l D))). (7 declarations; Pinkham 1977; Dolgachev 1982; Dolgachev 1983; Némethi 2022)
- *theorem, exact match* — Positivity and degree formula for Demazure floor divisors and large-degree Riemann-Roch dimension of graded pieces. (5 declarations; Pinkham 1977; Dolgachev 1983; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*; [Dolgachev 1983](https://doi.org/10.1007/bf01455952), *On the link space of a Gorenstein quasihomogeneous surface singularity*


### Places of the Degree-Zero Curve of a Graded Normal Surface Domain

`PaperLib.AlgebraicGeometry.SurfaceSingularity.GradedCurvePlace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/GradedCurvePlace.lean) · 5 public theorems · 3 definitions · 847 lines

For a finite-type normal `ℕ`-graded domain `A = ⨁_{ℓ ≥ 0} 𝒜_ℓ` of Krull dimension `2` over a field `k` with `𝒜 0 = span k {1}` and effective grading, this module constructs the canonical bijection between the homogeneous height-one prime ideals `𝔭 ⊂ A` and the places `P` of the degree-zero function field `K₀ / k`.

**Main declarations**

- `AlgebraicGeometry.GradedSurfaceCurve.homHeightOnePrimeToPlace`: the place `P_𝔭` of `degreeZeroField 𝒜 / k` attached to a homogeneous height-one prime `𝔭` of `A`.
- `AlgebraicGeometry.GradedSurfaceCurve.mem_integers_homHeightOnePrimeToPlace_iff`: characterization `z ∈ P_𝔭.integers ↔ (z : Frac(A)) ∈ A_𝔭`.
- `AlgebraicGeometry.GradedSurfaceCurve.homHeightOnePrimeToPlace_injective`: distinct homogeneous height-one primes give distinct places of `degreeZeroField 𝒜 / k`.
- `AlgebraicGeometry.GradedSurfaceCurve.homHeightOnePrimeToPlace_surjective`: every place of `degreeZeroField 𝒜 / k` arises from a homogeneous height-one prime of `A`.
- `AlgebraicGeometry.GradedSurfaceCurve.homHeightOnePrimeEquivPlace`: equivalence `{𝔭 : Ideal A // IsHomHeightOnePrime 𝒜 𝔭} ≃ TauCeti.Place k (degreeZeroField 𝒜)`.

**Literature-linked results**

- *theorem, exact match* — Discrete valuation subrings and bijection between homogeneous height-one primes and places of the degree-zero curve. (3 declarations; Pinkham 1977; Dolgachev 1982; Hartshorne 1977)
- *theorem, exact match* — Nontriviality, injectivity, and surjectivity of the map from homogeneous height-one primes to places of K_0. (4 declarations; Pinkham 1977; Hartshorne 1977; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*


### Function Fields of Graded Normal Surface Domains

`PaperLib.AlgebraicGeometry.SurfaceSingularity.GradedFunctionField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/GradedFunctionField.lean) · 12 public theorems · 4 definitions · 868 lines

Given a Noetherian normal finite-type `ℕ`-graded domain `A` of Krull dimension `2` over a field `k` with `𝒜 0 = span k {1}` and effective grading (`gcd {ℓ > 0 | 𝒜 ℓ ≠ ⊥} = 1`), this module constructs its degree-zero rational function field `K₀ ⊂ Frac(A)`, proves `K₀ / k` is an algebraic function field of one variable with exact constant field `k`, and establishes the Serre `(S₂)` homogeneous height-one localization criterion for graded pieces `𝒜 ℓ`.

**Main declarations**

- `AlgebraicGeometry.GradedSurfaceCurve.degreeZeroField`: the degree-zero subfield `K₀ ⊆ Frac(A)` consisting of homogeneous ratios `a / b` with `a, b ∈ 𝒜 n` (`b ≠ 0`).
- `AlgebraicGeometry.GradedSurfaceCurve.IsHomHeightOnePrime`: predicate for homogeneous prime ideals of height `1` in `A`.
- `AlgebraicGeometry.GradedSurfaceCurve.irrelevantIdeal`, `irrelevantIdeal_isMaximal`: the maximal irrelevant ideal `𝒜₊` when `𝒜 0 = span k {1}`.
- `AlgebraicGeometry.GradedSurfaceCurve.exists_unit_grade_one`: existence of nonzero homogeneous elements `u ∈ 𝒜 (M + 1)`, `v ∈ 𝒜 M` from effective grading.
- `AlgebraicGeometry.GradedSurfaceCurve.mem_grade_iff_div_gradeOne_mem`, `transcendental_gradeOneRatio`, `adjoin_gradeOneRatio_eq_top`: graded recognition via `T = u / v`, transcendence of `T` over `K₀`, and `K₀(T) = Frac(A)`.
- `AlgebraicGeometry.GradedSurfaceCurve.isFunctionField_degreeZeroField`, `isIntegrallyClosedIn_degreeZeroField`: `K₀ / k` is a function field with exact constants `k`.
- `AlgebraicGeometry.GradedSurfaceCurve.mem_range_algebraMap_iff_forall_homHeightOnePrime`: a ratio `a / b` (`a : A`, `b ∈ 𝒜 d`, `b ≠ 0`) lies in `A` iff it lies in `A_𝔭` for every homogeneous height-`1` prime `𝔭`.

**Literature-linked results**

- *theorem, exact match* — Degree-zero homogeneous fraction field K_0, homogeneous height-one primes, and irrelevant maximal ideal. (4 declarations; Pinkham 1977; Dolgachev 1982; Hartshorne 1977)
- *theorem, exact match* — Transcendence degree 1 (curve function field property) of K_0 and Krull intersection characterization via homogeneous height-one primes. (5 declarations; Pinkham 1977; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*


### Monodromic Mixed Hodge Structures and Steenbrink's Hodge Spectrum

`PaperLib.AlgebraicGeometry.SurfaceSingularity.MonodromicHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/MonodromicHodge.lean) · 95 public theorems · 31 definitions · 1,493 lines

This module develops **monodromic mixed Hodge structures** (`TauCeti.Hodge.MonodromicMHS`) — mixed Hodge structures (`TauCeti.Hodge.MixedHodgeStructure`) equipped with a finite-order rational automorphism $T_s$ preserving both the weight and Hodge filtrations — and **Steenbrink's Hodge spectrum** $\mathrm{Sp}(H, T_s; t) \in \mathbb{Z}[\mathbb{Q}] = \mathrm{AddMonoidAlgebra}\; \mathbb{Z}\;\mathbb{Q}$ in the normalization of Steenbrink (1977), Saito (1990), and Némethi–Steenbrink (1995): $$\mathrm{Sp}(H, T_s; t) := \sum_{\alpha \in \mathbb{Q}} \dim_{\mathbb{C}} \left(\mathrm{gr}_F^{\lfloor \alpha \rfloor} V_{\mathbb{C}}\right)_{e^{2\pi i \alpha}}\, t^\alpha \in \mathbb{Z}[\mathbb{Q}].$$

**Main declarations**

- `restrictSpectrum`, `shiftSpectrum`, `reflectSpectrum`, `spectrumAugmentationHom`, `spectrumAugmentation`: fractional-exponent Laurent operations on `AddMonoidAlgebra ℤ ℚ`.
- `MonodromicMHS`, `MonodromicMHSCat`, `hodgeGradedAut`, `deligneSplittingAut`, `gradedPieceAut`, `trivial`, `neg`, `tateTwist`: finite-order monodromic mixed Hodge structures.
- `spectralEigenvalue`, `spectralMult`, `bidegreeSpectralMult`, `spectralSupport`, `hodgeSpectrum`, `eulerHodgeSpectrum`, `reducedMilnorSpectrum`: Steenbrink Hodge spectra.
- `spectrumAugmentation_hodgeSpectrum`, `trivial_hodgeSpectrum`, `tateTwist_hodgeSpectrum`, `pure_spectralMult_symm`: spectrum laws and conjugation symmetry.

**Literature-linked results**

- *theorem, exact match* — Monodromic mixed Hodge structures with finite-order semisimple monodromy, Deligne-splitting automorphisms, spectral multiplicities, and reduced Milnor spectrum. (11 declarations; Steenbrink 1977; Steenbrink 1985; Saito 1990; Varchenko 1982)
- *theorem, exact match* — Hodge symmetry of spectral multiplicities for pure monodromic Hodge structures and Tate-twist spectrum witnesses. (5 declarations; Steenbrink 1977; Varchenko 1982; Saito 1990; Némethi & Steenbrink 1995)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Steenbrink 1977](https://doi.org/10.1007/978-94-010-1289-8_15), *Mixed Hodge Structure on the Vanishing Cohomology*; [Steenbrink 1985](https://doi.org/10.1007/bf01388523), *Semicontinuity of the singularity spectrum*; [Saito 1990](https://doi.org/10.2977/prims/1195171082), *Mixed Hodge Modules*; [Varchenko 1982](https://doi.org/10.1070/im1982v018n03abeh001395), *Asymptotic Hodge structure in the vanishing cohomology*; [Saito 1983](https://doi.org/10.1090/pspum/040.2/713271), *On the exponents and the geometric genus of an isolated hypersurface singularity*; [Némethi & Steenbrink 1995](https://openalex.org/W1606896147), *Spectral Pairs, Mixed Hodge Modules, and Series of Plane Curve Singularities*


### Central-Weight Cycle Euler Differences on Seifert Star-Shaped Resolution Graphs

`PaperLib.AlgebraicGeometry.SurfaceSingularity.PinkhamCycleEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/PinkhamCycleEuler.lean) · 8 public theorems · 4 definitions · 975 lines

Pure (standard Lean axioms) computation of the cycle Euler difference $\chi(L(c_\ell)) - \chi(L(c_\ell) - D_{c_\ell})$ on any negative-definite Seifert star-shaped resolution graph $S = (b_0, g; \{(\alpha_j, \omega_j)\}_{j=1}^\nu)$ at the central-cycle threshold $c_\ell = (\ell - \mathfrak{r}) / \alpha$ ($\ell \in \mathbb{Z}$): \[ \chi(L(c_\ell)) - \chi(L(c_\ell) - D_{c_\ell}) = 1 - g + \ell b_0 - \sum_{j=1}^\nu \left\lceil \frac{\ell \omega_j}{\alpha_j} \right\rceil. \]

**Main declarations**

- `PaperLib.SurfaceSingularity.SeifertStarGraph.centralWeightCycle`: rational cycle $Z_K + c_\ell F$ with $c_\ell = (\ell - \mathfrak{r}) / \alpha$.
- `PaperLib.SurfaceSingularity.SeifertStarGraph.centralWeightJumpDivisor`: integral jumping divisor $D_{c_\ell}$ supported where $(Z_K + c_\ell F)_v \in \mathbb{Z}$.
- `PaperLib.SurfaceSingularity.SeifertStarGraph.centralWeightCycleEuler_sub`: exact closed form $\chi(\lfloor Z_K + c_\ell F \rfloor) - \chi(\lfloor Z_K + c_\ell F \rfloor - D_{c_\ell}) = 1 - g + \ell b_0 - \sum_{j=1}^\nu \lceil \ell \omega_j / \alpha_j \rceil$ for all $\ell \in \mathbb{Z}$.
- `PaperLib.SurfaceSingularity.exists_centralWeightCycleEuler_witnesses`: concrete evaluations on the Brieskorn $E_8$ ($g = 0$) and Laufer ($g = 1$) star-shaped graphs.

**Literature-linked results**

- *theorem, exact match* — Rational central-weight cycle Z_K + c_l F and integral jumping divisor D_{c_l} on a negative-definite Seifert star-shaped graph. (2 declarations; Pinkham 1977; Pinkham 1978; Orlik & Wagreich 1971; Némethi 2022)
- *theorem, exact match* — Exact formula chi(L(c_l)) - chi(L(c_l) - D_{c_l}) = 1 - g + l*b_0 - sum ceil(l*omega_j / alpha_j). (4 declarations; Pinkham 1977; Dolgachev 1983; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Pinkham 1978](https://doi.org/10.1007/bf01420623), *Deformations of normal surface singularities with C* action*; [Orlik & Wagreich 1971](https://doi.org/10.2307/1970772), *Isolated Singularities of Algebraic Surfaces with C* Action*; [Dolgachev 1983](https://doi.org/10.1007/bf01455952), *On the link space of a Gorenstein quasihomogeneous surface singularity*


### Dolgachev–Pinkham–Demazure Graded Dimension Formula on Weighted-Homogeneous Resolutions

`PaperLib.AlgebraicGeometry.SurfaceSingularity.PinkhamDemazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/PinkhamDemazure.lean) · 8 public theorems · 1 definitions · 650 lines

Given a weighted-homogeneous normal complex surface singularity `(X, o)` with good simple normal crossings resolution `R : GoodSurfaceResolution (SeifertStarVertex S.legLen)` whose dual graph is a Seifert star-shaped resolution graph `S` (`0 < S.centralGenus ∨ 3 ≤ ν`), together with a good effective `ℕ`-grading `𝒜` on `Γ(R.base, ⊤)`, this module proves:

1. `Γ(R.base, ⊤)` is a finite-type integrally closed `ℂ`-domain of Krull dimension `2`, so `GradedCurveDivisor` applies to `K₀ = degreeZeroField 𝒜`.
2. From Pinkham's filtration `I_{ℓ E_{v₀}} = ⨁_{k ≥ ℓ} 𝒜_k`, `h(ℓ + 1) - h(ℓ) = finrank ℂ (𝒜 ℓ)`.
3. Comparing the large-degree curve Riemann–Roch dimension of `(𝒜, K₀)` against Pinkham's cycle Euler difference `centralWeightCycleEuler_sub` via central-vertex Lipman-cone domination identifies `TauCeti.genus ℂ (degreeZeroField 𝒜) = S.centralGenus`.
4. When `S.centralGenus = 0`, exact genus-zero curve Riemann–Roch (`ℓ(D) = max(0, 1 + deg D)`) combined with quasi-periodicity yields the Dolgachev–Pinkham–Demazure formula `finrank ℂ (𝒜 ℓ) = max(0, 1 + ℓ b₀ - ∑ j, ⌈ℓ ω_j / α_j⌉)` for all `ℓ : ℕ`.

**Main declarations**

- `PaperLib.SurfaceSingularity.GoodSurfaceResolution.isDomain_base`, `PaperLib.SurfaceSingularity.GoodSurfaceResolution.finiteType_baseAlgebra`, `PaperLib.SurfaceSingularity.GoodSurfaceResolution.isIntegrallyClosed_base`: commutative-algebraic regularity properties of the coordinate ring `Γ(R.base, ⊤)`.
- `PaperLib.SurfaceSingularity.GoodSurfaceResolution.finrank_gradedPiece_eq_idealCodim_sub`: graded-piece dimension as Hilbert-function increment from Pinkham's central-curve filtration.
- Lipman-domination and large-degree cycle Euler evaluation along `F = 𝔬 E_{v₀}^*` (in `PaperLib.SurfaceSingularity.GoodSurfaceResolution`): `excIdeal_effectiveCycleAt_centralCycle_eq` and `hilbertFun_centralBasis_sub_eq_centralWeightCycleEuler_sub`.
- `PaperLib.SurfaceSingularity.GoodSurfaceResolution.genus_degreeZeroField_eq_centralGenus`, `PaperLib.SurfaceSingularity.GoodSurfaceResolution.finrank_gradedPiece_eq_dpdPoincareCoeff`: genus identification of the central curve and derivation of the Dolgachev–Pinkham–Demazure formula.

**Literature-linked results**

- *theorem, exact match* — Identification of the degree-zero curve genus with the central-vertex genus and full Dolgachev-Pinkham-Demazure graded dimension formula. (6 declarations; Pinkham 1977; Dolgachev 1983; Orlik & Wagreich 1971; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Pinkham 1977](https://doi.org/10.1007/bf01350195), *Normal surface singularities with C* action*; [Dolgachev 1983](https://doi.org/10.1007/bf01455952), *On the link space of a Gorenstein quasihomogeneous surface singularity*; [Orlik & Wagreich 1971](https://doi.org/10.2307/1970772), *Isolated Singularities of Algebraic Surfaces with C* Action*


### Combinatorial Poincaré Series of Rational Resolution Graphs

`PaperLib.AlgebraicGeometry.SurfaceSingularity.RationalPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/RationalPoincare.lean) · 20 public theorems · 4 definitions · 593 lines

Pure (standard Lean axioms) combinatorics of the signed binomial series, multivariable Poincaré series coefficients, rational homology sphere descent, and Laufer–Lipman Euler inequalities on rational resolution graphs:

- Signed binomial coefficients `AlgebraicGeometry.negOnePowChoose` together with iterated simplex-sum identities (`sum_range_negOnePowChoose`, `sum_pi_filter_negOnePowChoose`).
- Graph valency and multivariable Poincaré coefficients `ResolutionGraph.valency`, `ResolutionGraph.topologicalPoincareCoeff`, and `ResolutionGraph.integralPoincareCoeff`.
- Acyclicity and rational homology sphere descent (`cycleEuler_restrict`, `IsRational.restrict`, `isRationalHomologySphere_of_isRational`) together with Laufer computation-sequence Euler inequalities (`cycleEuler_lipmanClosure_le`, `cycleEuler_lipmanClosure_add_basisCycle`).

**Main declarations**

- `AlgebraicGeometry.negOnePowChoose`, `AlgebraicGeometry.sum_range_negOnePowChoose`, `AlgebraicGeometry.sum_pi_filter_negOnePowChoose`.
- `AlgebraicGeometry.ResolutionGraph.valency`, `AlgebraicGeometry.ResolutionGraph.topologicalPoincareCoeff`, `AlgebraicGeometry.ResolutionGraph.integralPoincareCoeff`.
- `AlgebraicGeometry.ResolutionGraph.cycleEuler_restrict`, `AlgebraicGeometry.ResolutionGraph.IsRational.restrict`, `AlgebraicGeometry.ResolutionGraph.isRationalHomologySphere_of_isRational`, `AlgebraicGeometry.ResolutionGraph.cycleEuler_lipmanClosure_le`, `AlgebraicGeometry.ResolutionGraph.cycleEuler_lipmanClosure_add_basisCycle`.

**Literature-linked results**

- *theorem, exact match* — Signed generalized binomial coefficients, vertex valency kappa_i, and topological/integral multivariable Poincaré series coefficients. (4 declarations; Campillo, Delgado & Gusein-Zade 2003; Némethi 2008; László & Szilágyi 2019; Némethi 2022)
- *theorem, exact match* — Iterated simplex-sum identities, acyclicity/rational-homology-sphere descent for rational graphs, and Laufer-Lipman Euler inequalities. (6 declarations; Campillo, Delgado & Gusein-Zade 2003; Némethi 2008; Artin 1966; Lipman 1969)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Campillo, Delgado & Gusein-Zade 2003](https://doi.org/10.1007/s00222-003-0310-y), *Poincaré series of a rational surface singularity*; [Némethi 2008](https://doi.org/10.1090/conm/474/09260), *Poincaré series associated with surface singularities*; [László & Szilágyi 2019](https://doi.org/10.1090/tran/7802), *On Poincaré series associated with links of normal surface singularities*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Lipman 1969](https://doi.org/10.1007/bf02684604), *Rational singularities with applications to algebraic surfaces and unique factorization*


### Tree-Branch Poincaré Inversion on Rational Resolution Graphs

`PaperLib.AlgebraicGeometry.SurfaceSingularity.RationalPoincareInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/RationalPoincareInversion.lean) · 3 public theorems · 9 definitions · 1,335 lines

Pure (standard Lean axioms) proof of Campillo–Delgado–Gusein-Zade's tree-branch inversion theorem for rational normal surface singularity resolution graphs:

- Tree decomposition at a root vertex `u` into acyclic branch components `branchComp H u w` (`TreeBranches`).
- Inductive evaluation of the rooted branch-cycle binomial sum (`branchSum_eq_ite_nonempty`) via upward closure along `lipmanClosure (basisCycle w')` and `sum_pi_filter_negOnePowChoose`.
- Interval-sum and Möbius-inversion formulas equating `mobiusCoeff (fun l ↦ χ(lipmanClosure l))` with `G.integralPoincareCoeff` (`sum_lipmanConeInterval_integralPoincareCoeff_eq_sub`, `cycleEuler_eq_sum_lipmanConeNotGe_integralPoincareCoeff`, `mobiusCoeff_cycleEuler_lipmanClosure_eq_integralPoincareCoeff`).

**Main declarations**

- `AlgebraicGeometry.ResolutionGraph.sum_lipmanConeInterval_integralPoincareCoeff_eq_sub`
- `AlgebraicGeometry.ResolutionGraph.cycleEuler_eq_sum_lipmanConeNotGe_integralPoincareCoeff`
- `AlgebraicGeometry.ResolutionGraph.mobiusCoeff_cycleEuler_lipmanClosure_eq_integralPoincareCoeff`

**Literature-linked results**

- *theorem, exact match* — Tree-branch Möbius inversion proving that the Möbius transform of chi(lipmanClosure l) equals the integral topological Poincaré coefficient p(l) on every rational resolution graph. (3 declarations; Campillo, Delgado & Gusein-Zade 2003; Gusein-Zade, Delgado & Campillo 2008; Némethi 2008; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Campillo, Delgado & Gusein-Zade 2003](https://doi.org/10.1007/s00222-003-0310-y), *Poincaré series of a rational surface singularity*; [Gusein-Zade, Delgado & Campillo 2008](https://doi.org/10.1007/s10688-008-0013-7), *Universal Abelian covers of rational surface singularities and multi-index filtrations*; [Némethi 2008](https://doi.org/10.1090/conm/474/09260), *Poincaré series associated with surface singularities*


### Topological Spectrum, Edge Congruence Systems, and Lipman-Cone Möbius Inversion

`PaperLib.AlgebraicGeometry.SurfaceSingularity.TopologicalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SurfaceSingularity/TopologicalSpectrum.lean) · 56 public theorems · 12 definitions · 1,445 lines

For a weighted dual resolution graph `G : ResolutionGraph ι`, this module defines the topological spectra `topSpectrumIcoQ`, `topSpectrumIco`, and `topSpectrumIcc`, proves the edge congruence criterion, the jumping-multiplicity formula, Lipman-cone Möbius inversion, and nonnegativity plus conjugate-pair constancy for the untwisted spectrum `G.topSpectrumIcc F 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`reducedCycle_eq_sum_basisCycle`, `ofCycle_reducedCycle_eq_sum`, `edgeWeightSum`, `edgeWeightSum_def`, `two_mul_cycleEuler_reducedCycle`, `two_dvd_sum_offDiag_interMatrix`, `two_mul_edgeWeightSum`, `edgeWeightSum_nonneg`, `edgeWeightSum_empty`, `edgeWeightSum_singleton`, `cycleEuler_reducedCycle`, `IsEdgeSpecSol`, `isEdgeSpecSol_iff`, `isEdgeSpecSol_comm`, `edgeSpecSol_unique`, `vertexSpec_nat_unique`, `edgeSpecSol_pair_unique`, `edgeSpecSol_iff_vertexSpec`, `vertexSpecExp`, `vertexSpecExp_def`, `vertexSpecCoeff`, `vertexSpecCoeff_def`, `vertexSpecQ`, `vertexSpecQ_coeff`, `edgeSpecTermQ`, `edgeSpecTermQ_symm`, `edgeSpecTermQ_coeff`, `topSpectrumIcoQ`, `topSpectrumIcoQ_coeff`, `topSpectrumIcoQ_coeff_eq_zero_of_not_mem_Ico`, `topSpectrumIco`, `topSpectrumIco_coeff`, `topSpectrumIco_coeff_eq_zero_of_not_mem_Ico`, `topSpectrumIcc`, `topSpectrumIcc_coeff_of_ne_one`, `topSpectrumIcc_coeff_one`, `topSpectrumIcc_coeff_eq_zero_of_not_mem_Icc`, `apply_pos_of_mem_lipmanCone_of_isConnected`, `mem_jumpSupport_iff_exists_vertexSpecExp`, `vertexSpecCoeff_eq_interQ` …

**Literature-linked results**

- *theorem, exact match* — Edge congruence systems, vertex and edge spectral contributions, topological spectra TSp_{[0,1)} and TSp_{[0,1]}, and Lipman-cone Möbius coefficients. (12 declarations; Némethi & Steenbrink 1995; Némethi 2008; Némethi 2008; Némethi 2022)
- *theorem, exact match* — Jumping-multiplicity and cycle-Euler-difference formulas for topological spectra, Lipman-cone Möbius inversion, and nonnegativity/conjugate-pair constancy of the untwisted spectrum. (7 declarations; Némethi & Steenbrink 1995; Némethi 2008; Némethi 2022)

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Némethi & Steenbrink 1995](https://openalex.org/W1606896147), *Spectral Pairs, Mixed Hodge Modules, and Series of Plane Curve Singularities*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Némethi 2008](https://doi.org/10.1090/conm/474/09260), *Poincaré series associated with surface singularities*


