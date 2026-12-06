# Dimension

Area `PaperLib.LinearAlgebra.Dimension` of DeepMind's PaperLib: 5 modules, 149 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CorankOne` | 30 | Cokernel Dimension, Corank-One Linear Maps, and Endomorphism Rank-Nullity |
| `KernelBundle` | 42 | Kernel Bundles of Parameterized Families of Linear Maps |
| `LipschitzBogolyubovInterop/CliffordBogolyubovBridge` | 39 | Bridging Clifford Lipschitz, Full-Cover, and Spin Actions with Bogolyubov Automorphisms |
| `SubspaceIntersection` | 16 | Rank-Nullity and Grassmann Codimension Formulas for Subspace Intersections |
| `TildeExtSymRankInterop/TildePowerRank` | 22 | Affine Tilde Exterior-Symmetric Power Interoperability, Plücker Determinant Lines, and Free Ranks |

### Cokernel Dimension, Corank-One Linear Maps, and Endomorphism Rank-Nullity

`PaperLib.LinearAlgebra.Dimension.CorankOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dimension/CorankOne.lean) · 30 public theorems · 1 definitions · 528 lines

This module establishes the finite-rank cokernel-nullity balance for linear maps between finitely generated modules over rings satisfying rank-nullity and the strong rank condition, defines the corank-one predicate `PaperLib.LinearMap.IsCorankOne` ($\dim_K(N / \mathrm{im}\,f) = 1$) for linear maps over a division ring $K$ without finite-dimensionality assumptions, proves its hyperplane complementation, functorial invariance, and algebraic transpose characterizations, and deduces the finite-dimensional nullity-one equivalence, codimension-one range formulas, and concrete positive and negative witnesses on $K \times K$ and $\mathbb{R} \times \mathbb{R}$.

**Main definitions**

- `PaperLib.LinearMap.IsCorankOne`: predicate asserting that a $K$-linear map $f : M \to N$ over a division ring $K$ has one-dimensional cokernel ($\dim_K(N / \mathrm{im}\,f) = 1$).

**Main results**

- `PaperLib.LinearMap.finrank_quotient_range_add_finrank`, `PaperLib.LinearMap.finrank_quotient_range_eq_finrank_ker_of_finrank_eq`, `PaperLib.LinearMap.finrank_quotient_range_eq_finrank_ker_of_hasRankNullity`: cokernel-nullity dimension balance $\mathrm{rank}_R(N / \mathrm{im}\,f) + \mathrm{rank}_R M = \mathrm{rank}_R(\ker f) + \mathrm{rank}_R N$ and equality of cokernel rank and nullity for equal finite ranks and for endomorphisms.
- `PaperLib.LinearMap.isCorankOne_iff`, `PaperLib.LinearMap.IsCorankOne.finrank_quotient_range`, and `PaperLib.LinearMap.isCorankOne_iff_rank_quotient_range_eq_one`: characterization of `PaperLib.LinearMap.IsCorankOne` via `Module.finrank` and `Module.rank`.
- `PaperLib.Submodule.sup_span_singleton_eq_top_iff_finrank_quotient_eq_one`, `PaperLib.LinearMap.isCorankOne_iff_range_sup_span_singleton_eq_top`: dimension-free hyperplane complementation criteria $W + K \cdot y = N \iff \dim_K(N / W) = 1$ for $y \notin W$ and $\mathrm{im}\,f + K \cdot y = N$ for $y \notin \mathrm{im}\,f$.
- `PaperLib.LinearMap.isCorankOne_comp_iff_of_surjective`, `PaperLib.LinearMap.isCorankOne_comp_equiv_iff`, `PaperLib.LinearMap.isCorankOne_equiv_comp_iff`, `PaperLib.LinearEquiv.isCorankOne_conj_iff`, `PaperLib.LinearMap.isCorankOne_iff_finrank_ker_dualMap_eq_one`, `PaperLib.LinearMap.isCorankOne_dualMap_iff_finrank_ker_eq_one`: invariance under surjective precomposition, linear equivalences, endomorphism conjugation, and characterizations via the algebraic transpose $f^*$.
- `PaperLib.LinearMap.isCorankOne_iff_finrank_ker_eq_one_of_finrank_eq`, `PaperLib.LinearMap.isCorankOne_iff_finrank_ker_eq_one`, `PaperLib.LinearMap.isCorankOne_dualMap_iff`, `PaperLib.LinearMap.isCorankOne_inr_comp_snd`, `PaperLib.LinearMap.exists_isCorankOne`, `PaperLib.LinearMap.exists_not_isCorankOne`, `PaperLib.LinearMap.exists_injective_isCorankOne_finsupp_nat`: finite-dimensional nullity-one characterizations, range dimension formulas, transpose invariance, concrete non-vacuity and non-tautology witnesses, and the infinite-dimensional unilateral right shift sharpness witness.

**Literature-linked results**

- *theorem, close match* — Cokernel-nullity dimension balance, hyperplane-complementation and dual-kernel characterizations of corank-one maps, and equivalence with nullity one for finite-dimensional endomorphisms. (6 declarations; Bourbaki 1998; Lang 2002; Axler 2024)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Kernel Bundles of Parameterized Families of Linear Maps

`PaperLib.LinearAlgebra.Dimension.KernelBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dimension/KernelBundle.lean) · 42 public theorems · 7 definitions · 481 lines

Given a parameter type `B` and a family of `K`-linear maps `f : B → (V →ₗ[K] W)` between `K`-modules `V` and `W` over a semiring `K`, the incidence locus `E(f) = {(b, v) ∈ B × V | f b v = 0}` forms the total space of the kernel bundle over `B`, equipped with the base projection `p : E(f) → B` sending `(b, v) ↦ b` and the canonical zero section `s₀ : B → E(f)` sending `b ↦ (b, 0)`.

**Main definitions**

- `PaperLib.LinearMap.kernelBundleTotalSpace`, `PaperLib.LinearMap.kernelBundleProj`, `PaperLib.LinearMap.kernelBundleZeroSection`: incidence total space `E(f)`, base projection `p : E(f) → B`, and zero section `s₀ : B → E(f)`.
- `PaperLib.LinearMap.kernelBundlePullback`: base-change pullback `E(f ∘ g) → E(f)`.
- `PaperLib.LinearMap.kernelBundleFiberEquivKer`, `PaperLib.LinearMap.kernelBundleTotalSpaceEquivSigma`: canonical fiber bijection `p⁻¹({b}) ≃ ker (f b)` and global dependent-sum equivalence `E(f) ≃ (b : B) × ker (f b)`.
- `PaperLib.LinearMap.rotatingLineFamily`: rotating-line endomorphism family on `ℝ × ℝ`.

**Main results**

- `PaperLib.LinearMap.preimage_mk_kernelBundleTotalSpace`, `PaperLib.LinearMap.mem_kernelBundleTotalSpace_iff_mem_ker`, `PaperLib.LinearMap.add_mem_kernelBundleTotalSpace`, `PaperLib.LinearMap.smul_mem_kernelBundleTotalSpace`, `PaperLib.LinearMap.neg_mem_kernelBundleTotalSpace`: slice recovery and vertical submodule closure.
- `PaperLib.LinearMap.rightInverse_kernelBundleZeroSection`, `PaperLib.LinearMap.injective_kernelBundleZeroSection`, `PaperLib.LinearMap.surjective_kernelBundleProj`, `PaperLib.LinearMap.kernelBundleProj_kernelBundlePullback`, `PaperLib.LinearMap.kernelBundlePullback_kernelBundleZeroSection`: zero-section splitting and pullback functoriality.
- `PaperLib.LinearMap.natCard_preimage_kernelBundleProj`, `PaperLib.LinearMap.exists_ne_zero_fiber_of_finrank_ker_eq_one`, `PaperLib.LinearMap.natCard_preimage_kernelBundleProj_eq_pow_finrank`: fiber cardinality, one-dimensional fiber generators, and finite-division-ring fiber cardinality.
- `PaperLib.LinearMap.finrank_ker_rotatingLineFamily`, `PaperLib.LinearMap.ker_rotatingLineFamily_ne_of_ne`: one-dimensionality and pairwise distinctness of the rotating-line kernel fibers on `ℝ × ℝ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Bridging Clifford Lipschitz, Full-Cover, and Spin Actions with Bogolyubov Automorphisms

`PaperLib.LinearAlgebra.Dimension.LipschitzBogolyubovInterop.CliffordBogolyubovBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dimension/LipschitzBogolyubovInterop/CliffordBogolyubovBridge.lean) · 39 public theorems · 11 definitions · 1,165 lines

This module unifies the twisted-conjugation actions of the Lipschitz group, the normalized Clifford full cover, and the Spin group with the Bogolyubov automorphism and graded derivation theory of `CliffordAlgebra Q` under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.orthogonalBogolyubovAutHom`: the group homomorphism `O(Q) →* Aut_R(Cl(Q))` lifting an orthogonal transformation to its Bogolyubov automorphism.
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.lipschitzBogolyubovAutHom`, `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.fullCoverBogolyubovAutHom`, and `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.spinBogolyubovAutHom`: the induced homomorphisms from `lipschitzGroup Q`, `cliffordFullCover Q`, and `spinGroup Q` into `Aut_R(Cl(Q))`.
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.bogolyubovAutDerivCongr`: conjugation of `TauCeti.derivationLieAlgebra R (CliffordAlgebra Q)` by a Bogolyubov automorphism.
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.skewAdjointBogolyubovDerivHom`: the Lie algebra homomorphism `skewAdjointLieSubalgebra Q.polarBilin →ₗ⁅R⁆ derivationLieAlgebra R (Cl(Q))`.

**Main results**

- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.lipschitzAction_induces_bogolyubovAut`: identifies the Bogolyubov automorphism induced by a Lipschitz element with twisted conjugation on generators, plain conjugation `g * a * g⁻¹` on all of `Cl(Q)` when `g` is even, and grade-involuted conjugation `g * involute a * g⁻¹` when `g` is odd, together with specializations to `spinGroup Q` and `cliffordFullCover Q`.
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.bogolyubovAut_comp_orthogonalHom_simp`: functorial simplification and compatibility identities across `lipschitzToOrthogonal`, `cliffordFullCoverToOrthogonal`, `spinToCliffordFullCover`, and `AlgEquiv` multiplication, plus conjugation equivariance on `IsEvenDerivation` and `IsOddDerivation`.
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.spinToFullCover_kerInScalarUnits`: general and `¬IsSquare (-1)` kernel characterizations of `spinToCliffordFullCover` and `cliffordFullCoverToOrthogonal` inside `(scalarUnits Q hv).range` (verified internally on a concrete complex sharpness example where `scalarUnits Q hv Complex.I` lies in the full-cover kernel outside the Spin image).
- `PaperLib.LinearAlgebra.LipschitzBogolyubovInterop.skewAdjoint_induces_evenBogolyubovDeriv`: proves that `skewAdjointBogolyubovDerivHom` lands in `IsEvenDerivation`, preserves `even Q` and `evenOdd Q 1` via `TauCeti.stableDerivations`, intertwines Bogolyubov conjugation, and for finite-dimensional nondegenerate forms agrees with `TauCeti.innerDerivation` composed with `CliffordAlgebra.soEquivQuadratic` (accompanied by internal real hyperbolic-plane verifications for an even norm-`-1` full-cover element acting as `-id` and a nonzero skew-adjoint boost realized by an even, non-odd inner bivector derivation).

**Literature-linked results**

- *theorem, close match* — Identification of Lipschitz and Spin twisted/plain conjugation actions on Cl(Q) with Bogolyubov automorphisms, O(Q)-equivariance of skew-adjoint derivations, and agreement with inner Clifford derivations. (5 declarations; Lawson & Michelsohn 1990; Chevalley 1997; Bourbaki 2007)

**Sources**: [Lawson & Michelsohn 1990](https://doi.org/10.1515/9781400883912), *Spin Geometry*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Rank-Nullity and Grassmann Codimension Formulas for Subspace Intersections

`PaperLib.LinearAlgebra.Dimension.SubspaceIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dimension/SubspaceIntersection.lean) · 16 public theorems · 2 definitions · 439 lines

Preimage-intersection and quotient-range linear equivalences, cardinal and finite-rank intersection identities, Grassmann codimension bounds, and codisjoint equality for submodules and linear-map ranges without assuming the ambient module is finitely generated.

**Main definitions**

- `PaperLib.Submodule.comapRangeEquivInfRange`: canonical `R`-linear equivalence `W.comap (LinearMap.range φ).subtype ≃ₗ[R] ↥(W ⊓ LinearMap.range φ)` over a semiring `R`.
- `PaperLib.Submodule.quotComapRangeEquivRangeMkQComp`: canonical `R`-linear equivalence `(LinearMap.range φ ⧸ W.comap (LinearMap.range φ).subtype) ≃ₗ[R] LinearMap.range (W.mkQ.comp φ)` over a ring `R`.

**Main results**

- `PaperLib.Submodule.coe_comapRangeEquivInfRange_apply`, `PaperLib.Submodule.coe_comapRangeEquivInfRange_symm_apply`, `PaperLib.Submodule.rank_comap_range_subtype_eq_rank_inf_range`: elementwise action and cardinal rank invariance of `PaperLib.Submodule.comapRangeEquivInfRange`.
- `PaperLib.Submodule.coe_quotComapRangeEquivRangeMkQComp_mk`, `PaperLib.Submodule.quotComapRangeEquivRangeMkQComp_symm_apply`, `PaperLib.Submodule.rank_quotient_comap_range_eq_rank_range_mkQ_comp`, `PaperLib.Submodule.finrank_quotient_comap_range_eq_finrank_range_mkQ_comp`: coset action, inverse formula, and cardinal and finite-rank invariance of `PaperLib.Submodule.quotComapRangeEquivRangeMkQComp`.
- `PaperLib.Submodule.rank_range_mkQ_comp_add_rank_inf_range_eq_rank_range`, `PaperLib.Submodule.rank_le_rank_inf_add_rank_quotient`, `PaperLib.Submodule.rank_le_rank_inf_of_le_left`: cardinal rank intersection identity and relative Grassmann codimension bounds under `HasRankNullity`.
- `PaperLib.Submodule.finrank_range_mkQ_comp_add_finrank_inf_range_eq_finrank_range`, `PaperLib.Submodule.finrank_range_mkQ_comp_add_finrank_inf_range`, `PaperLib.Submodule.finrank_range_mapQ_eq_finrank_range_sub`, `PaperLib.Submodule.finrank_le_finrank_inf_add_finrank_quotient`, `PaperLib.Submodule.finrank_eq_finrank_inf_add_finrank_quotient_of_codisjoint`, `PaperLib.Submodule.finrank_le_finrank_inf_of_le_left`: finite-rank identities, quotient-map range formula, Grassmann codimension bounds, and codisjoint equality under `HasRankNullity` and `StrongRankCondition`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Affine Tilde Exterior-Symmetric Power Interoperability, Plücker Determinant Lines, and Free Ranks

`PaperLib.LinearAlgebra.Dimension.TildeExtSymRankInterop.TildePowerRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dimension/TildeExtSymRankInterop/TildePowerRank.lean) · 22 public theorems · 13 definitions · 827 lines

Let `R` be a commutative ring, `M` an `R`-module, and `N : Module.Grassmannian.chart R x` a point in the standard affine chart determined by a tuple `x : Fin k → M`. Under standard Lean axioms, this module connects the associated-sheaf exterior-power and symmetric-power comparisons `TauCeti.AlgebraicGeometry.tildeExteriorPowerIso`, `TauCeti.AlgebraicGeometry.tildeSymmetricPowerIso`, and their affine pullback compatibilities with Grassmannian chart trivializations, top-exterior Plücker determinant lines, free-module rank formulas, and explicit Plücker coordinates in `Gr(2, 4)`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.chartQuotBasis`, `chartQuotDetEquiv`, `chartQuotDetIso`, and `sheafExteriorPowerChartQuotDetIso`: ordered basis of a chart quotient `M ⧸ N.1.toSubmodule`, its top-exterior determinant trivializations, and its sheaf-level trivialization on `Spec R`.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.tildeExteriorSymmetricIso` and `tildeExteriorSymmetricNatIso`: composite affine comparison identifying `((⋀^k M)ᵈ)~` with `Symᵈ(⋀^k(M~))` and its natural isomorphism on `ModuleCat R`.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.extendScalarsExteriorSymmetricIso` and `grassmannianQuotBaseChangeIso`: scalar-extension comparison for composite exterior-symmetric powers and Grassmannian quotient base change along `Module.Grassmannian.map`.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.planeInFourSpaceMatrix` and `planeInFourSpaceVectors`: explicit `ℤ`-chart matrix and spanning vectors in `Gr(2, 4)`.

**Main results**

- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.finrank_chartQuot_exteriorPower_top`, `tildeExteriorPowerIso_pluckerDet_section`, and `tildeExteriorPowerIso_pluckerDet_line`: rank-one Plücker determinant line compatibility and chart-coordinate determinant evaluation on sheafified wedge sections.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop` global-section rank and freeness API: `moduleFree_gamma_sheafSymmetricPower_tilde`, `moduleFinite_gamma_sheafSymmetricPower_tilde`, `moduleFree_gamma_sheafExteriorPower_tilde`, `moduleFinite_gamma_sheafExteriorPower_tilde`, `tildeSymmetricPowerIso_freeRank_simp`, `tildeExteriorPowerIso_freeRank_simp`, `tildeSymmetricPowerIso_chartQuot_freeRank_simp`, and `tildeSymmetricPowerIso_pluckerDet_freeRank_simp`: global-section freeness, finiteness, and binomial/multichoose rank formulas.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.tildeExteriorSymmetric_natIso_baseChange` and `tildeExteriorSymmetric_chartQuot_baseChange`: affine pullback commutativity for composite exterior-symmetric comparisons and Grassmannian chart quotients.
- `PaperLib.AlgebraicGeometry.TildePowerGrassChartInterop.planeInFourSpace_plucker_quadric`: non-vanishing, coordinate evaluation, and Plücker quadric verification in `Gr(2, 4)`.

**Literature-linked results**

- *theorem, close match* — Chart-coordinate Plücker determinant evaluation of sheafified top-exterior sections, global-section free-rank formulas for Sym^d(M~) and Λ^n(M~), base-change compatibility, and the Gr(2, 4) Plücker quadric. (5 declarations; Hartshorne 1977; Eisenbud 1995; Bourbaki 1998)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


