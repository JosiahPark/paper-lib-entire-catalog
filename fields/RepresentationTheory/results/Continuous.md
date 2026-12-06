# Continuous

Area `PaperLib.RepresentationTheory.Continuous` of DeepMind's PaperLib: 27 modules, 1,117 public theorems, 203 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CartanMotion` | 60 | Cartan Motion Groups, Haar Measure, and Orbital Integrals |
| `CasselmanWallach` | 29 | Casselman–Wallach Smooth Fréchet Representations of Moderate Growth |
| `CharacterFaithfulness` | 37 | Character Faithfulness, Hilbert–Schmidt Displacement, and Unitary Matrix Bridges |
| `CompactLieAhlfors` | 12 | Local Haar–Lebesgue Volume Comparison, Ahlfors Regularity, and Doubling on Compact Lie Groups |
| `CompactLieCartan` | 35 | Local Lie Group Calculus and Cartan Convolution Smoothing |
| `CompactLieLaplacian` | 25 | Bi-Invariant Laplace–Beltrami Operator and Schur Eigenvalues on Compact Lie Groups |
| `CompactLieMollifier` | 22 | Constructive Radial Smooth Bump Mollifiers on Compact Lie Groups |
| `CompactLieSobolev` | 35 | Spectral Cutoff Projectors and Peter–Weyl Sobolev Spaces on Compact Lie Groups |
| `CompactLieTrace` | 17 | Smoothness, Non-Degenerate Hessian, and Local Bi-Lipschitz Trace Geometry on Compact Lie Groups |
| `CompactMultiplier/FourierSynthesis` | 22 | Operator-Valued Compact Fourier Coefficients, Synthesis, and Plancherel Theory |
| `CompactMultiplier/PeterWeyl` | 16 | Sharp Noncommutative Peter–Weyl $L^2$-Multipliers |
| `Mixing` | 50 | Mixing Properties of Continuous Representations |
| `ModerateGrowth` | 32 | Group Scales and Moderate Growth for Continuous Representations |
| `ProfiniteExtension` | 50 | Profinite Open-Kernel Factorization, Representation Extensions, and Topological $\mathrm{Ext}^1$ |
| `ReducedCohomology` | 81 | Continuous Representation 1-Cohomology, Almost Coboundaries, and Reduced Cohomology |
| `RepresentativeHopf` | 40 | Representative Coordinate Coalgebra, Bialgebra, and Commutative Hopf $*$-Algebra |
| `RestrictionGap/BekkaValette` | 44 | Weakly Cocompact Lattices, Gram Weak Containment, and Bekka–Valette Restriction |
| `RestrictionGap/FiniteDimConjugate` | 56 | Finite-Dimensional Contragredient Gaps, Schreier Cocycles, and Finite-Index Coset Transfer |
| `SmoothTDLC` | 33 | Smooth Vectors, Hecke Actions, Admissibility, and the CCR Property on TDLC Groups |
| `StronglyContinuous` | 81 | Strong Continuity, Orbit Geometry, and Topological Irreducibility |
| `SymbolCalculus` | 36 | Spectral Sobolev Interpolation and Noncommutative Matrix Difference Calculus |
| `TraceMetric` | 55 | Jointly Faithful Unitary Systems and Bi-Invariant Trace Metrics |
| `WeakContainment/Basic` | 45 | Completed Hilbert Tensor Representations and Weak Containment |
| `WeakContainment/LpFiltration` | 30 | Matrix-Coefficient $L^p$ Filtrations, Kunze–Stein Groups, and Spectral Gap Absorption |
| `WeakContainment/SpectralGap` | 43 | Operator-Norm Weak Containment, Trivial Spectral Gap, and Fell-Closed Ideals |
| `WeylDimension` | 68 | Weyl Root Systems, Dimension Polynomial Bounds, Weyl-Orbit Harmonicity, and Brauer–Klimyk Calculus |
| `WeylLatticeDifference` | 63 | Weight-Lattice Difference Calculus and Euclidean Symbol Restriction |

### Cartan Motion Groups, Haar Measure, and Orbital Integrals

`PaperLib.RepresentationTheory.Continuous.CartanMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CartanMotion.lean) · 60 public theorems · 11 definitions · 898 lines

This module develops the Cartan motion group `K ⋉ V` associated to a group `K` acting linearly on an additive commutative group `V` under the right-handed semidirect group law `(k₁, v₁) * (k₂, v₂) = (k₁ * k₂, k₂⁻¹ • v₁ + v₂)`, together with its product topology, Borel structure, unimodular Haar measure for a compact group `K` acting isometrically on a finite-dimensional real inner product space `V`, and orbital integrals along conjugacy classes of rotational elements `⟨x, 0⟩`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `HarmonicAnalysis.CartanMotionGroup`: carrier `K × V` equipped with the right-handed Cartan motion group law, together with `HarmonicAnalysis.CartanMotionGroup.equivProd`, `HarmonicAnalysis.CartanMotionGroup.inl`, `HarmonicAnalysis.CartanMotionGroup.inr`, and `HarmonicAnalysis.CartanMotionGroup.fstHom`.
- `HarmonicAnalysis.CartanMotionGroup.homeomorphProd`, `HarmonicAnalysis.CartanMotionGroup.measurableEquivProd`, `HarmonicAnalysis.CartanMotionGroup.haarMeasure`: canonical product homeomorphism, measurable equivalence, and normalized product Haar measure on `CartanMotionGroup K V`.
- `HarmonicAnalysis.CartanMotionGroup.linAct`, `HarmonicAnalysis.CartanMotionGroup.orbitalIntegral`, `HarmonicAnalysis.CartanMotionGroup.conv`: orthogonal linear action, rotational orbital integral, and group convolution on `CartanMotionGroup K V`.

**Main results**

- `HarmonicAnalysis.CartanMotionGroup.instGroup`, `HarmonicAnalysis.CartanMotionGroup.conj_inl`, `HarmonicAnalysis.CartanMotionGroup.instIsTopologicalGroup`, `HarmonicAnalysis.CartanMotionGroup.instBorelSpace`: group, conjugation, topological group, and Borel space structures on `CartanMotionGroup K V`.
- `HarmonicAnalysis.CartanMotionGroup.isHaarMeasure_haarMeasure`, `HarmonicAnalysis.CartanMotionGroup.isInvInvariant_haarMeasure`, `HarmonicAnalysis.CartanMotionGroup.isMulRightInvariant_haarMeasure`, `HarmonicAnalysis.CartanMotionGroup.integral_haarMeasure`: left-, inversion-, and right-invariance (unimodularity) and Fubini unfolding for `haarMeasure K V`.
- `HarmonicAnalysis.CartanMotionGroup.orbitalIntegral_eq_sub_conj`, `HarmonicAnalysis.CartanMotionGroup.orbitalIntegral_eq_det_inv_mul`: isometric change of variables and regular Jacobian reduction formula for orbital integrals.
- `HarmonicAnalysis.CartanMotionGroup.orbitalIntegral_conv_comm`: traciality of regular orbital integrals on convolution of functions in `C_c(CartanMotionGroup K V, ℂ)`.
- `HarmonicAnalysis.CartanMotionGroup.det_id_sub_linAct_circle_neg_one`, `HarmonicAnalysis.CartanMotionGroup.det_id_sub_linAct_one`, `HarmonicAnalysis.CartanMotionGroup.orbitalIntegral_circle_neg_one`: positive (`SE(2)` half-turn, `det = 4`), singular (`x = 1`, `det = 0`), and explicit integral benchmarks.

**Literature-linked results**

- *theorem, exact match* — Cartan motion group K ⋉ V, product Haar measure, orbital integral, and group convolution. (4 declarations; Helgason 2000; Folland 2015)
- *theorem, exact match* — Haar-integral expression for orbital integrals on Cartan motion groups, |det(1 - Ad(k))|^{-1} change-of-variables formula, and trace commutativity on convolutions. (3 declarations; Helgason 2000; Folland 2015; Rao 1972)

**Sources**: [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; Knapp 2002, *Lie Groups Beyond an Introduction*; [Rao 1972](https://doi.org/10.2307/1970822), *Orbital Integrals in Reductive Groups*


### Casselman–Wallach Smooth Fréchet Representations of Moderate Growth

`PaperLib.RepresentationTheory.Continuous.CasselmanWallach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CasselmanWallach.lean) · 29 public theorems · 9 definitions · 1,167 lines

This module develops Lie smooth vectors (`PaperLib.ContRepresentation.IsLieSmoothVector`) and Casselman–Wallach smooth Fréchet representations of moderate growth (`PaperLib.ContRepresentation.IsCasselmanWallach`) for Lie groups over group scales and locally convex spaces, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ContRepresentation.IsLieSmoothVector`: smoothness (`ContMDiff I 𝓘(ℝ, _) ∞`) of every local Banach completion orbit map `g ↦ ι_q (π g v)` into `RestrictScalars ℝ 𝕜 q.LocalCompletion`.
- `PaperLib.ContRepresentation.lieSmoothVectorsSubmodule`, `PaperLib.ContRepresentation.lieSmoothVectorsSubrep`: the `𝕜`-linear subspace of Lie smooth vectors and the induced smooth-vector subrepresentation when multiplication on `G` is smooth.
- `PaperLib.ContRepresentation.IsCasselmanWallach`: predicate structure bundling `IsFrechetSpace`, `IsJointlyContinuous`, `IsModerateGrowth`, and Lie smoothness of every vector.
- `PaperLib.ContRepresentation.expCharRep`, `PaperLib.ContRepresentation.circleWindingRep`: exponential character representations of `Multiplicative ℝ` on `ℝ` and winding character representations of `Circle` on `ℂ`.

**Main results**

- `PaperLib.ContRepresentation.isLieSmoothVector_iff_contMDiffAt_one`, `PaperLib.ContRepresentation.isLieSmoothVector_iff_withSeminorms`, `PaperLib.ContRepresentation.isLieSmoothVector_iff_normedSpace`, `PaperLib.ContRepresentation.isLieSmoothVector_iff_normedSpace_real`, `PaperLib.ContRepresentation.isLieSmoothVector_iff_normedSpace_complex`: identity-neighborhood, generating-seminorm-family, and real/complex Banach space characterizations of Lie smooth vectors.
- `PaperLib.ContRepresentation.isLieSmoothVector_subrepresentation_iff`, `PaperLib.ContRepresentation.IsLieSmoothVector.map`, `PaperLib.ContRepresentation.Equiv.isLieSmoothVector_iff`, `PaperLib.ContRepresentation.IsLieSmoothVector.restrict`, `PaperLib.ContRepresentation.isLieSmoothVector_trivial`: functoriality and invariance of Lie smooth vectors.
- `PaperLib.ContRepresentation.isCasselmanWallach_trivial`, `PaperLib.ContRepresentation.IsCasselmanWallach.mono_scale`, `PaperLib.ContRepresentation.IsCasselmanWallach.restrict`, `PaperLib.ContRepresentation.IsCasselmanWallach.subrepresentation_of_isClosed`, `PaperLib.ContRepresentation.Equiv.isCasselmanWallach_iff`: structural permanence of Casselman–Wallach representations.
- `PaperLib.ContRepresentation.isCasselmanWallach_expCharRep`, `PaperLib.ContRepresentation.not_isCasselmanWallach_expCharRep_polyAbsScale`, `PaperLib.ContRepresentation.expCharRep_one_nontrivial`, `PaperLib.ContRepresentation.isUnitary_circleWindingRep`, `PaperLib.ContRepresentation.isCasselmanWallach_circleWindingRep`, `PaperLib.ContRepresentation.circleWindingRep_one_exp_pi_div_two`: non-degenerate concrete witnesses and sharp separation between exponential and polynomial scales.

**Sources**: [Trèves 1967](https://zbmath.org/?q=an%3A0171.10402), *Topological vector spaces, distributions and kernels*; Rudin 1991, *Functional analysis*; Knapp 2002, *Lie Groups Beyond an Introduction*


### Character Faithfulness, Hilbert–Schmidt Displacement, and Unitary Matrix Bridges

`PaperLib.RepresentationTheory.Continuous.CharacterFaithfulness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CharacterFaithfulness.lean) · 37 public theorems · 7 definitions · 471 lines

This module develops character faithfulness, Hilbert–Schmidt displacement trace identities, and the canonical bridge between norm-continuous unitary representations on $\ell^2(d, \mathbb{C})$ and continuous homomorphisms into $\mathrm{U}_d(\mathbb{C})$.

**Main declarations**

- `ContRepresentation.IsFaithfulCharacter`, `ContRepresentation.isFaithfulCharacter_iff`: faithful character predicate on monoids and groups.
- `ContRepresentation.IsUnitary.sum_norm_apply_sub_self_sq_eq_two_re_sub`, `ContRepresentation.IsUnitary.sum_norm_apply_sub_self_sq_eq_two_finrank_sub_re`, `ContRepresentation.IsUnitary.sum_norm_apply_sub_self_sq_eq_two_re_character_sub`, `ContRepresentation.IsUnitary.sum_norm_apply_sub_self_sq_eq_two_finrank_sub_re_character`: Hilbert–Schmidt displacement trace identities.
- `ContRepresentation.IsUnitary.apply_eq_one_iff_character_eq_one`, `ContRepresentation.IsUnitary.apply_eq_one_iff_re_character_eq_finrank`, `ContRepresentation.IsUnitary.ker_eq_setOf_character_eq_one`, `ContRepresentation.IsUnitary.injective_iff_isFaithfulCharacter`: kernel and faithfulness characterizations via characters.
- `ContRepresentation.ofUnitaryMatrixHom`, `ContRepresentation.toUnitaryMatrixHom`, `ContRepresentation.unitaryMatrixHomEquiv`, `ContRepresentation.inner_basisFun_ofUnitaryMatrixHom`, `ContRepresentation.matrixCoeff_ofUnitaryMatrixHom_basisFun`: canonical equivalence between norm-continuous unitary representations on `EuclideanSpace ℂ d` and `G →ₜ* Matrix.unitaryGroup d ℂ`.
- `ContRepresentation.circleStdRep`, `ContRepresentation.realExpScaleRep`: positive and negative witnesses for character faithfulness and unitarity.

**Literature-linked results**

- *theorem, exact match* — Faithful character predicate and canonical bijection between continuous unitary representations on l^2(d, C) and continuous homomorphisms G -> U_d(C). (4 declarations; Bröcker & tom Dieck 1985; Serre 1977)
- *theorem, exact match* — Hilbert-Schmidt displacement identity ||π(g) - I||_HS^2 = 2(d - Re χ(g)) and characterization of ker(π) via χ(g) = χ(1). (3 declarations; Bröcker & tom Dieck 1985; Serre 1977)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Local Haar–Lebesgue Volume Comparison, Ahlfors Regularity, and Doubling on Compact Lie Groups

`PaperLib.RepresentationTheory.Continuous.CompactLieAhlfors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieAhlfors.lean) · 12 public theorems · 0 definitions · 737 lines

This module builds on the smooth Cartan bootstrap and local bi-Lipschitz trace geometry of `PaperLib.RepresentationTheory.Continuous.CompactLieTrace` to establish local Haar–Lebesgue volume comparison, $n$-dimensional Ahlfors regularity, and Coifman–Weiss doubling on compact Hausdorff smooth Lie groups:

1. **Local Haar–Lebesgue volume comparison**: Using Tonelli's theorem, left- and inversion-invariance of `TauCeti.haarProb G`, and the Euclidean Jacobian change-of-variables formula on `LieGroup.localChartMul`, we establish two-sided Radon–Nikodym bounds comparing `TauCeti.haarProb G (localChartInv G E '' s)` with any additive Haar measure `ν` on `E` (including Lebesgue `volume`).
2. **Local $n$-dimensional Ahlfors regularity and Coifman–Weiss doubling**: Deduce chart-ball $n$-Ahlfors regularity, gauge-level local $n$-Ahlfors regularity for locally bi-Lipschitz gauges, global polynomial volume upper bounds, and `PaperLib.CoifmanWeiss.IsDoublingQuasiMetricMeasure`, then specialize to `TauCeti.IrrepModel.traceDist` and `TauCeti.IrrepModel.traceMetricDist`.
3. **Domain-authentic witnesses**: Positive witnesses on `Circle` ($n = 1$) and negative witness on `Multiplicative (ZMod 2)` ($n = 0$), showing sharpness of positive-dimensional Ahlfors decay.

**Main declarations**

- `LieGroup.exists_haarProb_comp_localChartInv_bounds`, `LieGroup.exists_haarProb_localChartInv_ball_ahlfors`, `LieGroup.exists_local_ahlfors_of_biLipschitz_gauge`, `LieGroup.exists_global_volume_bound_of_local_ahlfors`, `LieGroup.exists_isDoublingQuasiMetricMeasure_of_local_ahlfors`: local Haar–Lebesgue comparison, chart-ball $n$-Ahlfors regularity, and gauge-level Ahlfors and Coifman–Weiss doubling theorems.
- `TauCeti.IrrepModel.exists_local_ahlfors_traceDist`, `TauCeti.IrrepModel.exists_global_volume_bound_traceDist`, `TauCeti.IrrepModel.exists_isDoublingQuasiMetricMeasure_traceMetricDist`, `TauCeti.IrrepModel.exists_doubling_traceMetricDist`: trace-metric $n$-Ahlfors regularity and Coifman–Weiss doubling on compact smooth Lie groups.
- `TauCeti.IrrepModel.exists_local_ahlfors_circle`, `TauCeti.IrrepModel.exists_isDoublingQuasiMetricMeasure_circle`, `TauCeti.not_exists_pos_dim_ahlfors_upper_zmod2`: positive `Circle` witnesses and negative `Multiplicative (ZMod 2)` witness.

**Literature-linked results**

- *theorem, exact match* — Local Haar-Lebesgue comparison, local n-Ahlfors regularity of bi-invariant trace distances, and Coifman-Weiss doubling property on compact Hausdorff smooth Lie groups. (8 declarations; Coifman & Weiss 1971; Coifman & Weiss 1977; Helgason 2000)

**Sources**: [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Local Lie Group Calculus and Cartan Convolution Smoothing

`PaperLib.RepresentationTheory.Continuous.CompactLieCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieCartan.lean) · 35 public theorems · 4 definitions · 888 lines

This module develops local smooth chart calculus and the squaring-based no-small-subgroups proof for smooth Lie groups, followed by Cartan convolution smoothing proving Fréchet differentiability of every norm-continuous finite-dimensional complex representation of a compact Hausdorff smooth Lie group:

1. **No small subgroups witnesses and local Lie squaring calculus**: Positive and negative witnesses for `TopologicalGroup.HasNoSmallSubgroups` on `Multiplicative ℝ` and `ℕ → Multiplicative (ZMod 2)`, shifted chart operations at `1 : G` (`LieGroup.localChartInv`, `LieGroup.localChartMul`, `LieGroup.localChartSq`, `LieGroup.localChartInvMul`), strict Fréchet derivatives at `0`, quadratic squaring remainder bounds, and `LieGroup.hasNoSmallSubgroups_of_localChartSq` (complementing `LieGroup.hasNoSmallSubgroups`).
2. **Cartan convolution smoothing**: Smooth bump convolution mollification against `TauCeti.haarProb G` into arbitrary real normed spaces (`LieGroup.exists_cartan_bump_hasFDerivAt`, `LieGroup.exists_cartan_bump_differentiableAt`) and Cartan's differentiability theorem (`ContRepresentation.differentiableAt_comp_localChartInv`, `ContRepresentation.mdifferentiableAt_one`, `TauCeti.IrrepModel.differentiableAt_rep_comp_localChartInv`).

**Main declarations**

- `TopologicalGroup.hasNoSmallSubgroups_multiplicative_real`, `TopologicalGroup.not_hasNoSmallSubgroups_cantor`: positive and negative witnesses for `TopologicalGroup.HasNoSmallSubgroups`.
- `LieGroup.localChartInv`, `LieGroup.localChartMul`, `LieGroup.localChartSq`, `LieGroup.localChartInvMul`, `LieGroup.hasStrictFDerivAt_localChartMul_zero`, `LieGroup.hasStrictFDerivAt_localChartSq_zero`, `LieGroup.exists_norm_localChartSq_sub_two_smul_le_sq`, `LieGroup.hasNoSmallSubgroups_of_localChartSq`: local chart group operations at `1 : G`, strict Fréchet derivatives, quadratic squaring remainder bound, and the squaring proof of no small subgroups.
- `LieGroup.exists_cartan_bump_hasFDerivAt`, `LieGroup.exists_cartan_bump_differentiableAt`, `ContRepresentation.differentiableAt_comp_localChartInv`, `ContRepresentation.mdifferentiableAt_one`, `TauCeti.IrrepModel.differentiableAt_rep_comp_localChartInv`: Cartan bump convolution smoothing and Fréchet differentiability of finite-dimensional norm-continuous representations at `1 : G`.

**Literature-linked results**

- *theorem, exact match* — Local chart coordinate representations of Lie group inversion, multiplication, squaring, and x⁻¹y near the identity. (4 declarations; Warner 1983; Helgason 2001)
- *theorem, exact match* — Quadratic error bound for local squaring, Gleason-Montgomery-Zippin no-small-subgroups property for Lie groups, and Cartan-Gårding convolution smoothing yielding differentiability of continuous representations at the identity. (6 declarations; Montgomery & Zippin 1964; Warner 1983; Bröcker & tom Dieck 1985; Gårding 1947)

**Sources**: [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Montgomery & Zippin 1964](https://openalex.org/W2012588304), *Topological Transformation Groups*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Gårding 1947](https://doi.org/10.1073/pnas.33.11.331), *Note on Continuous Representations of Lie Groups*


### Bi-Invariant Laplace–Beltrami Operator and Schur Eigenvalues on Compact Lie Groups

`PaperLib.RepresentationTheory.Continuous.CompactLieLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieLaplacian.lean) · 25 public theorems · 6 definitions · 786 lines

This module develops bi-invariant Riemannian geometry and Laplace–Beltrami spectral theory on irreducible matrix coefficients of compact Hausdorff smooth Lie groups $K$:

1. **Bi-invariant Riemannian metrics (`LieGroup.IsBiInvariantRiemannian`)**: Left translations, right translations, and group inversion are smooth Riemannian isometries, so the Laplace–Beltrami operator `TauCeti.Manifold.laplaceBeltrami` commutes with left translation, right translation, and inversion on $C^2$ functions.
2. **Global smoothness of irreducible matrix coefficients and Schur Laplace eigenvalues**: Every irreducible continuous unitary model `M : TauCeti.IrrepModel ℂ K` is globally $C^\infty$, and the complexified positive Laplace–Beltrami operator `LieGroup.posLaplaceBeltramiC` acts on the matrix coefficients of each unitary equivalence class `i : TauCeti.IrrepClass ℂ K` by a unique nonnegative real scalar `LieGroup.laplaceEigenvalue E i`, which vanishes on the trivial class and is invariant under complex conjugation of representations.

**Main declarations**

- `LieGroup.IsBiInvariantRiemannian`: bi-invariant Riemannian metric predicate on a Lie group.
- `LieGroup.IsBiInvariantRiemannian.mulLeftIsometry`, `LieGroup.IsBiInvariantRiemannian.mulRightIsometry`, `LieGroup.IsBiInvariantRiemannian.invIsometry`: smooth Riemannian isometries for translations and inversion.
- `LieGroup.IsBiInvariantRiemannian.laplaceBeltrami_comp_mul_left`, `LieGroup.IsBiInvariantRiemannian.laplaceBeltrami_comp_mul_right`, `LieGroup.IsBiInvariantRiemannian.laplaceBeltrami_comp_inv`: commutation of the Laplace–Beltrami operator with translations and inversion.
- `LieGroup.contMDiff_contRepresentation`, `LieGroup.contMDiff_irrepModel_rep`, `LieGroup.contMDiff_irrepModel_matrixCoeff`: global $C^\infty$ smoothness of continuous unitary representations and their matrix coefficients.
- `LieGroup.posLaplaceBeltramiC`: complexified positive Laplace–Beltrami operator.
- `LieGroup.laplaceEigenvalue`: nonnegative real Laplace–Beltrami eigenvalue of an irreducible unitary class.
- `LieGroup.posLaplaceBeltramiC_matrixCoeff`, `LieGroup.eq_laplaceEigenvalue_of_posLaplaceBeltramiC_eq`, `LieGroup.laplaceEigenvalue_nonneg`, `LieGroup.laplaceEigenvalue_eq_zero_of_rep_eq_one`, `LieGroup.laplaceBeltrami_re_matrixCoeff`, `LieGroup.laplaceEigenvalue_eq_of_star_matrixCoeff_eq`: Schur eigenvalue identity, nonnegativity, trivial-class vanishing, and conjugation invariance.

**Literature-linked results**

- *theorem, exact match* — Bi-invariant Riemannian metric predicate, positive complex Laplace-Beltrami operator, and irreducible Casimir/Laplace eigenvalue λ_π. (3 declarations; Helgason 2000; Ruzhansky & Turunen 2009)
- *theorem, exact match* — Left-, right-, and inversion-invariance of the Laplace-Beltrami operator, smoothness of irreducible matrix coefficients, and nonnegativity of the Schur Laplace eigenvalue on each Peter-Weyl block. (6 declarations; Helgason 2000; Ruzhansky & Turunen 2009; Taylor 2010)

**Sources**: [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Constructive Radial Smooth Bump Mollifiers on Compact Lie Groups

`PaperLib.RepresentationTheory.Continuous.CompactLieMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieMollifier.lean) · 22 public theorems · 2 definitions · 810 lines

Flags: 1 formalization caveat

This module constructs the radial smooth bump mollifier family `φ_r(g) = c_r * φ̃(r ^ (-1 / n) * ρ(g))` (normalized so `∫ g, φ_r g ∂haarProb G = 1`) associated to a radial smooth bump `φ̃ : ContDiffBump (0 : ℝ)` and a continuous symmetric conjugation-invariant locally $n$-Ahlfors regular gauge `ρ : G → ℝ` on a compact Hausdorff topological group `G` (and in particular `TauCeti.IrrepModel.traceDist Δ` on any positive-dimensional compact Hausdorff smooth Lie group `G`).

**Main declarations**

- `TauCeti.radialMollifierNorm`, `TauCeti.radialMollifierNorm_def`, `TauCeti.radialMollifier`, `TauCeti.radialMollifier_def`, `TauCeti.radialMollifier_apply`: normalization constant `c_r` and radial bump mollifier `φ_r(g) = c_r * φ̃(r ^ (-1 / n) * ρ g)`.
- `TauCeti.radialMollifier_nonneg`, `TauCeti.continuous_radialMollifier`, `TauCeti.integrable_radialMollifier`, `TauCeti.radialMollifier_inv`, `TauCeti.radialMollifier_conj`, `TauCeti.integral_radialMollifier`, `TauCeti.radialMollifier_one`, `TauCeti.abs_radialMollifier_le`: pointwise nonnegativity, continuity, integrability, symmetry, class-function invariance, unit integral, and attainment of the supremum `c_r` at `1 : G`.
- `TauCeti.radialMollifier_sup_bounds`, `TauCeti.radialMollifier_l2_bounds`, `TauCeti.radialMollifier_conv_comm`, `TauCeti.radialMollifier_tail_decay`, `TauCeti.radialMollifier_l1_translate_le`, `TauCeti.radialMollifier_l1_mul_inv_le`: the five structural estimates for radial smooth bump mollifiers: (1) `c_r ≍ r⁻¹`, (2) `‖φ_r‖₂ ≍ r⁻¹/²`, (3) convolution commutativity `φ_r * φ_s = φ_s * φ_r`, (4) super-polynomial tail decay `∫_{ρ ≥ t^{1/n}} φ_r ≤ C_N (r / t)^N`, and (5) `L¹`-translation Lipschitz bounds `∫ |φ_r(h⁻¹ * g) - φ_r(g)| ≤ C' * ρ(h) / r^{1/n}`.
- `TauCeti.IrrepModel.exists_traceDist_radialMollifier_bounds`: specialization to `TauCeti.IrrepModel.traceDist Δ` on any positive-dimensional compact Hausdorff smooth Lie group `G` (`0 < Module.finrank ℝ E`).
- `TauCeti.exists_circle_radialMollifier_bounds`, `TauCeti.not_exists_radialMollifier_sup_blowup_zmod2`: positive `[Nontrivial]` witness on `Circle` ($n = 1$) and negative witness on `Multiplicative (ZMod 2)` ($n = 0$).

**Literature-linked results**

- *theorem, exact match* — Normalization constant and radial smooth bump mollifier family φ_r(g) = c_r φ̃(r^{-1/n} ρ(g)) with respect to Haar probability measure. (2 declarations; Coifman & Weiss 1971; Folland 2015; Taylor 2011)
- *theorem, exact match* — Unit Haar mass, central conjugation invariance (hence convolution commutativity), L^∞ and L^2 scaling bounds, tail decay, and L^1 translation regularity for radial mollifiers on compact Lie groups. (8 declarations; Coifman & Weiss 1971; Coifman & Weiss 1977; Folland 2015)

**Sources**: [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial differential equations I. Basic theory*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Spectral Cutoff Projectors and Peter–Weyl Sobolev Spaces on Compact Lie Groups

`PaperLib.RepresentationTheory.Continuous.CompactLieSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieSobolev.lean) · 35 public theorems · 7 definitions · 1,094 lines

Flags: 1 formalization caveat

This module defines spectral cutoff projectors and Peter–Weyl Sobolev spaces $H^s(K)$ on compact Hausdorff smooth Lie groups $K$ equipped with a bi-invariant Riemannian metric, building on `LieGroup.laplaceEigenvalue` from `PaperLib.RepresentationTheory.Continuous.CompactLieLaplacian`, all proved under standard Lean axioms:

1. **Spectral cutoff set and orthogonal projector (`PaperLib.LieGroup.spectralCutoffSet`, `PaperLib.LieGroup.spectralCutoffSubmodule`, `PaperLib.LieGroup.laplaceSpectralProj`)**: Using the Peter–Weyl Hilbert basis `TauCeti.stdPeterWeylBasis ℂ K`, we define the eigenvalue cutoff set `{i | laplaceEigenvalue E i ≤ cutoff}`, the closed span `spectralCutoffSubmodule`, and the orthogonal projector `laplaceSpectralProj E cutoff` on $L^2(K)$. We establish the Peter–Weyl coordinate formula and preservation of almost-everywhere real-valued $L^2$ functions.
2. **Compact Lie Sobolev spaces $H^s(K)$ (`PaperLib.LieGroup.MemLieSobolev`, `PaperLib.LieGroup.lieSobolevNorm`)**: We define membership in $H^s(K)$ and the Sobolev norm via the $(1 + \lambda_i)^s$-weighted Peter–Weyl sum, prove monotonicity in $s$, closure under linear combinations and irreducible matrix coefficients, and prove the $L^2(K)$ and $L^1(K)$ spectral tail decay bounds.
3. **Intended-domain instantiation on `Circle` (`TauCeti.roundMetricCircle`)**: We verify that `TauCeti.roundMetricCircle` is bi-invariant on `Circle`, prove that the Laplace eigenvalue vanishes if and only if the representation class is trivial, and verify that the cosine mode belongs to $H^s(\mathbb{S}^1)$ for every $s \in \mathbb{R}$ and is annihilated by the zero-cutoff projector.

**Main definitions**

- `PaperLib.LieGroup.spectralCutoffSet`, `PaperLib.LieGroup.spectralCutoffSubmodule`, `PaperLib.LieGroup.instHasOrthogonalProjectionSpectralCutoff`, `PaperLib.LieGroup.laplaceSpectralProj`: spectral cutoff set, subspace, orthogonal projection availability, and projector on $L^2(K)$.
- `PaperLib.LieGroup.MemLieSobolev`, `PaperLib.LieGroup.lieSobolevNorm`: Peter–Weyl Sobolev space $H^s(K)$ and Sobolev norm.
- `PaperLib.LieGroup.circleCosCont`: continuous real-part cosine mode on `Circle`.

**Main results**

- `PaperLib.LieGroup.stdPeterWeylBasis_repr_laplaceSpectralProj`, `PaperLib.LieGroup.ae_im_eq_zero_laplaceSpectralProj`: Peter–Weyl coordinate formula and reality preservation for the spectral cutoff projector.
- `PaperLib.LieGroup.norm_sub_laplaceSpectralProj_le`, `PaperLib.LieGroup.integral_norm_sub_laplaceSpectralProj_le`: $L^2$ and $L^1$ spectral tail decay bounds for functions in $H^s(K)$.
- `PaperLib.LieGroup.circleIsContMDiffRiemannianBundle`, `PaperLib.LieGroup.isBiInvariantRiemannian_circle`, `PaperLib.LieGroup.laplaceEigenvalue_circle_eq_zero_iff`, `PaperLib.LieGroup.memLieSobolev_circle_cos`, `PaperLib.LieGroup.laplaceSpectralProj_zero_circle_cos`: instantiation on `Circle` with `TauCeti.roundMetricCircle`.

**Literature-linked results**

- *theorem, exact match* — Laplace spectral cutoff projectors, Peter-Weyl Sobolev membership predicate H^s(K), and Sobolev norm ‖(1 + Δ)^{s/2} f‖_{L^2}. (5 declarations; Ruzhansky & Turunen 2009; Taylor 2010)
- *theorem, exact match* — Peter-Weyl coefficient action of spectral cutoff projectors, monotonicity of Sobolev norms in s, containment of matrix coefficients in H^s(K), and quantitative tail approximation error for spectral cutoffs. (4 declarations; Ruzhansky & Turunen 2009; Taylor 2010)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*


### Smoothness, Non-Degenerate Hessian, and Local Bi-Lipschitz Trace Geometry on Compact Lie Groups

`PaperLib.RepresentationTheory.Continuous.CompactLieTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactLieTrace.lean) · 17 public theorems · 1 definitions · 817 lines

This module develops local smooth representation calculus and bi-Lipschitz trace geometry on compact Hausdorff smooth Lie groups:

1. **Smooth Cartan bootstrap and Hessian of `traceDistSq`**: Bootstrapping Cartan's differentiability theorem (`CompactLieCartan.lean`) via left translation `π (g y) = π (g x) * π (g (localChartInvMul (x, y)))` proves `ContDiffAt ℝ ∞` of `v ↦ π (LieGroup.localChartInv G E v)` and of `v ↦ traceDistSq Δ (LieGroup.localChartInv G E v)` at `0 : E`, together with vanishing first derivative and exact Hilbert–Schmidt Hessian formula at `0`.
2. **Annulus-escape differential injectivity and bi-Lipschitz trace distance**: For a finite jointly faithful unitary family `Δ : Fin k → TauCeti.IrrepModel ℂ G`, the local representation-difference map `TauCeti.IrrepModel.localRepDiff E Δ` has injective Fréchet derivative at `0 : E`, yielding both strict positive definiteness of the Hessian of `traceDistSq Δ ∘ localChartInv G E` at `0` and local bi-Lipschitz equivalence between `traceDist Δ (localChartInv G E v)` and `‖v‖`.

**Main declarations**

- `ContRepresentation.contDiffAt_comp_localChartInv`, `TauCeti.IrrepModel.contDiffAt_rep_comp_localChartInv`, `TauCeti.IrrepModel.contDiffAt_traceDistSq_comp_localChartInv`: $C^\infty$ smoothness at `0 : E` of finite-dimensional norm-continuous representations and `traceDistSq` in local chart coordinates.
- `TauCeti.IrrepModel.localRepDiff`, `TauCeti.IrrepModel.localRepDiff_def`, `TauCeti.IrrepModel.localRepDiff_apply`, `TauCeti.IrrepModel.localRepDiff_zero`, `TauCeti.IrrepModel.contDiffAt_localRepDiff_zero`, `TauCeti.IrrepModel.differentiableAt_localRepDiff_zero`: local representation-difference map and its smoothness API.
- `TauCeti.IrrepModel.injective_fderiv_localRepDiff_zero`, `TauCeti.IrrepModel.exists_local_biLipschitz_traceDist`, `TauCeti.IrrepModel.hasFDerivAt_traceDistSq_comp_localChartInv_zero`, `TauCeti.IrrepModel.fderiv_fderiv_traceDistSq_comp_localChartInv_zero`, `TauCeti.IrrepModel.hessian_traceDistSq_comp_localChartInv_pos`: differential injectivity, local bi-Lipschitz trace distance, and strict positive definiteness of the Hessian of `traceDistSq` at `0 : E`.

**Literature-linked results**

- *theorem, exact match* — Local chart difference map x ↦ π(chart⁻¹(x)) - I attached to a finite-dimensional unitary representation. (1 declaration; Warner 1983; Bröcker & tom Dieck 1985)
- *theorem, exact match* — C^∞ smoothness of continuous representations on compact Lie groups, positive-definiteness of the Hessian of squared Hilbert-Schmidt trace distance for jointly faithful families, and local bi-Lipschitz equivalence with Euclidean chart distance. (5 declarations; Warner 1983; Bröcker & tom Dieck 1985; Helgason 2001)

**Sources**: [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*


### Operator-Valued Compact Fourier Coefficients, Synthesis, and Plancherel Theory

`PaperLib.RepresentationTheory.Continuous.CompactMultiplier.FourierSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactMultiplier/FourierSynthesis.lean) · 22 public theorems · 3 definitions · 700 lines

This module develops operator-valued Fourier coefficients, finite-support Fourier synthesis, Plancherel and Parseval identities, pointwise Fourier inversion, and $L^1$/$L^p$ uniqueness on compact topological groups directly on `TauCeti`'s Peter–Weyl skeleton infrastructure (`TauCeti.IrrepModel`, `TauCeti.IsIrrepSkeleton`, `TauCeti.peterWeylBasis`, and `TauCeti.peterWeylTraceEquiv`).

**Main declarations**

- `TauCeti.IrrepModel.fourierOp`: operator-valued Fourier coefficient $\widehat{f}(m) = \int_G f(x)\,m.\mathrm{rep}(x)^*\,d\mu(x)$ on `EuclideanSpace ℂ (Fin m.dim)`, with linearity and left-translation covariance `m.fourierOp (leftRegularLp ℂ G g f) = m.fourierOp f ∘L (m.rep g).adjoint`.
- `TauCeti.fourierSynthesis`, `TauCeti.fourierOp_fourierSynthesis`: finite-support Fourier synthesis $x \mapsto \sum_{i \in S} d_i\,\mathrm{tr}(\pi_i(x) F(i)) \in C(G, \mathbb{C})$ and Schur synthesis orthogonality.
- `TauCeti.peterWeylTraceEquiv_invLp_apply_eq_fourierOp`: bridge between `TauCeti.peterWeylTraceEquiv` coordinates of `invLpₗᵢ ℂ f` and `TauCeti.IrrepModel.fourierOp`.
- `TauCeti.tsum_hilbertSchmidtNorm_sq_fourierOp`, `TauCeti.tsum_trace_adjoint_fourierOp`, `TauCeti.fourierSynthesis_fourierOp_eq`, `TauCeti.ae_eq_zero_of_fourierOp_eq_zero`, `TauCeti.eq_zero_of_fourierOp_eq_zero_lp`: operator-valued Plancherel and Parseval identities, exact pointwise Fourier inversion on $C(G, \mathbb{C})$, and $L^1$ / $L^p$ ($1 \le p \le \infty$) Fourier uniqueness.

**Literature-linked results**

- *theorem, exact match* — Operator-valued noncommutative Fourier transform f̂(π) = ∫ f(g) π(g)* dg and finite-support Fourier synthesis on a compact group. (2 declarations; Folland 2015; Ruzhansky & Turunen 2009)
- *theorem, exact match* — Noncommutative Plancherel and Parseval identities in Hilbert-Schmidt norm, Fourier inversion on finite trigonometric polynomials, and L^1/L^2/L^p Fourier uniqueness. (7 declarations; Folland 2015; Ruzhansky & Turunen 2009)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Sharp Noncommutative Peter–Weyl $L^2$-Multipliers

`PaperLib.RepresentationTheory.Continuous.CompactMultiplier.PeterWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/CompactMultiplier/PeterWeyl.lean) · 16 public theorems · 6 definitions · 557 lines

This module develops noncommutative $L^2$-multiplier theory on compact topological groups directly on `TauCeti`'s Peter–Weyl skeleton infrastructure and the operator-valued Fourier analysis of `PaperLib.RepresentationTheory.Continuous.CompactMultiplier.FourierSynthesis`.

**Main declarations**

- `TauCeti.IsBoundedMultiplier`, `TauCeti.isBoundedMultiplier_iff`: uniform operator-norm boundedness predicate for a noncommutative Peter–Weyl symbol family.
- `TauCeti.IsIrrepSkeleton.nonempty`: every irreducible skeleton index type is nonempty.
- `TauCeti.peterWeylMultiplier`, `TauCeti.fourierOp_peterWeylMultiplier`, `TauCeti.eq_peterWeylMultiplier_of_fourierOp`: construction, spectral action, and uniqueness of the noncommutative Peter–Weyl $L^2$-multiplier operator.
- `TauCeti.isBoundedMultiplier_iff_exists_clm`, `TauCeti.isBoundedMultiplier_iff_existsUnique_clm`, `TauCeti.norm_peterWeylMultiplier`: sharp noncommutative Peter–Weyl $L^2$-multiplier theorem with exact operator norm $\sup_i \|\sigma(i)\|_{\mathrm{op}}$.
- `TauCeti.peterWeylMultiplier_leftRegularLp`, `TauCeti.IsBoundedMultiplier.comp`, `TauCeti.IsBoundedMultiplier.adjoint`, `TauCeti.peterWeylMultiplier_comp`, `TauCeti.adjoint_peterWeylMultiplier`, `TauCeti.peterWeylMultiplier_toLp_fourierSynthesis`: left-translation equivariance, composition, Hilbert-space adjoints, and synthesis action.
- `TauCeti.isBoundedMultiplier_fourierIrrepModel_inv_natAbs_succ`, `TauCeti.not_isBoundedMultiplier_fourierIrrepModel_intCast`: positive decaying and negative unbounded `AddCircle` multiplier witnesses.

**Literature-linked results**

- *theorem, exact match* — Uniformly bounded operator-valued symbol predicate and induced bounded L^2(G) Fourier multiplier. (2 declarations; Ruzhansky & Turunen 2009; Folland 2015)
- *theorem, exact match* — Symbol action f̂ -> σ(π) f̂(π), sharp operator-norm characterization ‖T_σ‖_{L^2->L^2} = sup_π ‖σ(π)‖, left-translation invariance, and adjoint symbol rule. (6 declarations; Ruzhansky & Turunen 2009; Folland 2015)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Mixing Properties of Continuous Representations

`PaperLib.RepresentationTheory.Continuous.Mixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/Mixing.lean) · 50 public theorems · 6 definitions · 835 lines

This module develops mixing properties for continuous representations (`ContRepresentation`) under standard Lean axioms: vanishing matrix coefficients at infinity (`IsC0Along`, `IsC0`), strong mixing on inner product spaces (`IsStronglyMixingAlong`, `IsStronglyMixing`), weak mixing as the absence of nonzero finite-dimensional invariant subspaces (`IsWeaklyMixing`), and orbit-based characterizations for Koopman `ℓ²` permutation (`lpPerm`) and quasi-regular (`quasiRegular`) representations, together with positive, sharpness, and negative witnesses.

**Main definitions**

- `ContRepresentation.IsC0Along`, `ContRepresentation.IsC0`: representations whose weak matrix coefficients `g ↦ φ (π g ξ)` vanish along a filter `l` or along `Filter.cofinite`.
- `ContRepresentation.IsStronglyMixingAlong`, `ContRepresentation.IsStronglyMixing`: vanishing of inner-product matrix coefficients `g ↦ ⟪π g ξ, η⟫_𝕜` along `l` or `Filter.cofinite`.
- `ContRepresentation.IsWeaklyMixing`: absence of nonzero finite-dimensional invariant subspaces.
- `ContRepresentation.quasiRegular`: the unitary quasi-regular representation of `G` on `ℓ²(G ⧸ H, 𝕜)`.

**Main results**

- `ContRepresentation.IsC0Along.mono`, `ContRepresentation.IsC0Along.restrict`, `ContRepresentation.IsC0.restrict_of_injective`, `ContRepresentation.Equiv.isC0Along_iff`, `ContRepresentation.IsC0Along.congr`, `ContRepresentation.IsC0Along.restrictScalars_iff`, `ContRepresentation.IsC0.restrictScalars_iff`: functoriality, equivalence invariance, and real-scalar restriction for `c₀`-representations.
- `ContRepresentation.IsC0Along.isStronglyMixingAlong`, `ContRepresentation.isStronglyMixingAlong_iff_isC0Along`, `ContRepresentation.isStronglyMixing_iff_isC0`: relation between `c₀` and strong mixing, yielding equivalence on complete Hilbert spaces.
- `ContRepresentation.IsWeaklyMixing.invariants_eq_bot`, `ContRepresentation.IsStronglyMixing.isWeaklyMixing`: trivial fixed vectors for weakly mixing representations, and strong mixing implies weak mixing for unitary representations of infinite monoids.
- `ContRepresentation.invariants_lpPerm_eq_bot_iff_forall_infinite_orbit`, `ContRepresentation.isWeaklyMixing_lpPerm_iff_forall_infinite_orbit`, `ContRepresentation.isWeaklyMixing_lpPerm_iff_invariants_prod_eq_bot`, `ContRepresentation.isWeaklyMixing_quasiRegular_iff`, `ContRepresentation.isWeaklyMixing_quasiRegular_iff_index_eq_zero`: orbit and index characterizations for Koopman permutation and quasi-regular representations.
- `ContRepresentation.isStronglyMixing_lpPerm_regular`, `ContRepresentation.isStronglyMixing_lpPerm_int`, `ContRepresentation.isC0_lpPerm_int`, `ContRepresentation.isWeaklyMixing_lpPerm_int`, `ContRepresentation.not_isWeaklyMixing_trivial`, `ContRepresentation.isStronglyMixing_trivial_zmodTwo`, `ContRepresentation.not_isWeaklyMixing_trivial_zmodTwo`, `ContRepresentation.not_isWeaklyMixing_trivial_int`: positive, sharpness, and negative mixing witnesses.

**Literature-linked results**

- *theorem, exact match* — C_0 matrix-coefficient decay, strong mixing, weak mixing (absence of nonzero finite-dimensional invariant subspaces), and quasi-regular representations. (6 declarations; Zimmer 1984; Bekka, de la Harpe & Valette 2008)
- *theorem, exact match* — Equivalence of weak mixing for l^2 permutation representations with infinite orbits and trivial diagonal invariants on the tensor square, and strong mixing of the regular representation. (4 declarations; Zimmer 1984; Bekka, de la Harpe & Valette 2008)

**Sources**: [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Group Scales and Moderate Growth for Continuous Representations

`PaperLib.RepresentationTheory.Continuous.ModerateGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/ModerateGrowth.lean) · 32 public theorems · 7 definitions · 571 lines

Symmetric submultiplicative weights (`ContRepresentation.IsGroupScale`) on groups and moderate polynomial growth (`ContRepresentation.IsModerateGrowth`) for continuous representations on locally convex spaces, proved under standard Lean axioms:

1. **Group scales (`ContRepresentation.IsGroupScale`)**: Closure under homomorphisms, products, suprema, and natural-number powers; concrete scales `trivialScale`, `polyAbsScale`, `expAbsScale`, `glOpScale`, and `slOpScale`; and strict separation between polynomial and exponential scales on `Multiplicative ℝ`.
2. **Moderate growth (`ContRepresentation.IsModerateGrowth`)**: Uniform seminorm polynomial growth bounds in a scale `σ`, characterizations for `WithSeminorms`, monotone countable seminorm families, and normed/operator-norm spaces, together with permanence under scale domination, trivial and unitary representations, homomorphism restriction, invariant submodules on `PolynormableSpace`, and `ContRepresentation.Equiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGroupScale`, `isGroupScale_iff`, `IsGroupScale.pos`, `IsGroupScale.nonneg`, `IsGroupScale.of_monoidHom`, `IsGroupScale.mul`, `IsGroupScale.max`, `IsGroupScale.pow`, `trivialScale`, `trivialScale_apply`, `isGroupScale_trivialScale`, `polyAbsScale`, `polyAbsScale_def`, `polyAbsScale_apply`, `isGroupScale_polyAbsScale`, `expAbsScale`, `expAbsScale_def`, `expAbsScale_apply`, `isGroupScale_expAbsScale`, `glOpScale`, `glOpScale_def`, `isGroupScale_glOpScale`, `slOpScale`, `slOpScale_def`, `isGroupScale_slOpScale`, `polyAbsScale_le_expAbsScale`, `not_exists_expAbsScale_le_polyAbsScale`, `IsModerateGrowth`, `isModerateGrowth_iff`, `isModerateGrowth_iff_withSeminorms`, `isModerateGrowth_iff_monotone`, `isModerateGrowth_iff_normedSpace`, `isModerateGrowth_iff_opNorm`, `IsModerateGrowth.mono_scale`, `isModerateGrowth_trivial`, `IsUnitary.isModerateGrowth`, `IsModerateGrowth.restrict`, `IsModerateGrowth.subrepresentation`, `Equiv.isModerateGrowth_iff`

**Literature-linked results**

- *theorem, exact match* — Symmetric submultiplicative scales on groups (including matrix operator-norm scales on GL_n and SL_n) and moderate-growth continuous representations on locally convex spaces. (6 declarations; Warner 1972; Trèves 1967)
- *theorem, exact match* — Seminorm and operator-norm characterizations of moderate growth, automatic moderate growth of unitary representations, and stability under restriction and subrepresentations. (5 declarations; Warner 1972; Trèves 1967)

**Sources**: [Warner 1972](https://doi.org/10.1007/978-3-642-50275-0), *Harmonic Analysis on Semi-Simple Lie Groups I*; [Trèves 1967](https://zbmath.org/?q=an%3A0171.10402), *Topological vector spaces, distributions and kernels*; Knapp 2002, *Lie Groups Beyond an Introduction*


### Profinite Open-Kernel Factorization, Representation Extensions, and Topological $\mathrm{Ext}^1$

`PaperLib.RepresentationTheory.Continuous.ProfiniteExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/ProfiniteExtension.lean) · 50 public theorems · 16 definitions · 989 lines

This module develops two foundational aspects of continuous representations on profinite spaces and topological extension modules:

1. **Open-kernel factorization on profinite groups** (`ContRepresentation`): Viewing a norm-continuous representation `π : ContRepresentation 𝕜 G V` (`Continuous π`) of a compact totally disconnected topological group `G` on a normed space `V` satisfying `[NormSMulClass ℤ V]` through `TauCeti`'s no-small-subgroups theorem for normed ring units shows that `π.toMonoidHom.ker` is open in `G`, contains an open normal subgroup `N : OpenNormalSubgroup G`, has finite quotient `G ⧸ π.toMonoidHom.ker`, and has finite operator image `(Set.range π).Finite`. By contrast, on the connected compact group `Circle`, the tautological representation on `ℂ` is norm-continuous yet its trivial kernel `{1}` is not open.
2. **Extension $1$-cocycles, unipotent shearing, Hausdorffness of $\mathrm{Ext}^1$, and dense-orbit trivialization** (`LinearEquiv`, `Representation`): For representations `ρ₁ : Representation R G V₁` and `ρ₂ : Representation R G V₂` over a commutative ring `R`, we define extension $1$-cocycles (`Representation.IsExtCocycle`, `Representation.extCocycleSubmodule`), the $1$-coboundary map `Representation.extCoboundaryMap` with image `Representation.extCoboundarySubmodule`, the quotient extension module `Representation.RepExt1` with projection `Representation.extClassProj`, the upper-triangular extension representation `Representation.extRep` on `V₁ × V₂`, and the unipotent shearing linear equivalence `LinearEquiv.unipotentShear`. Over a general commutative ring `R`, `Representation.RepExt1` is $H^1(G, \mathrm{Hom}_R(V_2, V_1))$, classifying `R`-split extensions, and coincides with $\mathrm{Ext}^1_{R[G]}(V_2, V_1)$ when `V₂` is `R`-projective (in particular over a field `E`). We prove that two cocycles define the same class in `RepExt1` if and only if their extension representations are conjugate by a unipotent shear, promoting to `Representation.Equiv`. Over a complete nontrivially normed field `E` and finite-dimensional normed spaces `V₁, V₂`, `extCoboundarySubmodule` is finite-dimensional and closed, making `RepExt1 ρ₁ ρ₂` Hausdorff (`T2Space`) with a continuous `E`-linear right-inverse section `Representation.extCoboundarySection`. Consequently, any continuous cocycle family on a topological space `X` whose `RepExt1` class is invariant under continuous self-maps generating a dense orbit of `x₀ : X`—in particular, coordinate generator shifts on `Fin n → Additive TauCeti.zHat`—is globally conjugate to the specialization at `x₀` by a continuous family of unipotent shears.

**Main definitions**

- `ContRepresentation.circleTautRep`: tautological $1$-dimensional norm-continuous representation of `Circle` on `ℂ`.
- `LinearEquiv.unipotentShear`: unipotent shearing equivalence `(V₁ × V₂) ≃ₗ[R] (V₁ × V₂)`.
- `Representation.IsExtCocycle`, `Representation.extCocycleSubmodule`, `Representation.extCoboundaryMap`, `Representation.extCoboundarySubmodule`, `Representation.RepExt1`, `Representation.extClassProj`, `Representation.extRep`: extension $1$-cocycles, $1$-coboundaries, topological $\mathrm{Ext}^1$ quotient module, and upper-triangular extension representations.
- `Representation.extRepEquivOfCoboundary`, `Representation.extRepEquivOfExtClassProjEq`: promotion of unipotent shearing conjugations to `Representation.Equiv`.
- `Representation.extCoboundarySection`, `Representation.extCoboundarySectionCLM`: continuous `E`-linear right-inverse coboundary sections over complete nontrivially normed fields.
- `Representation.generatedOrbit`, `Representation.zHatCoordShift`: orbits generated by families of continuous self-maps and signed coordinate generator shifts on `Fin n → Additive TauCeti.zHat`.
- `Representation.multiplicativeIntIdCocycle`: nontrivial additive-character $1$-cocycle on `Multiplicative ℤ` over `ℚ`.

**Main results**

- `ContRepresentation.isOpen_ker_of_compactSpace_of_totallyDisconnectedSpace`, `ContRepresentation.exists_openNormalSubgroup_le_ker`, `ContRepresentation.finite_quotient_ker_of_compactSpace_of_totallyDisconnectedSpace`, `ContRepresentation.finite_range_of_compactSpace_of_totallyDisconnectedSpace`, `ContRepresentation.not_isOpen_ker_circleTautRep`: open-kernel factorization on profinite groups and connected `Circle` sharpness contrast.
- `Representation.extClassProj_eq_iff_exists_unipotentShear_conj`, `Representation.not_isExtCocycle_const_id`, `Representation.extClassProj_multiplicativeIntIdCocycle_ne_zero`, `Representation.instNontrivialRepExt1MultiplicativeIntRat`: unipotent shearing classification and positive/negative witnesses on `Multiplicative ℤ` over `ℚ`.
- `Representation.instFiniteDimensionalExtCoboundarySubmodule`, `Representation.isClosed_extCoboundarySubmodule`, `Representation.t2Space_repExt1`, `Representation.extCoboundaryMap_extCoboundarySection`: finite-dimensionality, closedness, Hausdorffness of `RepExt1`, and continuous linear coboundary sections.
- `Representation.dense_generatedOrbit_zHatCoordShift`, `Representation.extClassProj_eq_of_dense_orbit`, `Representation.exists_continuous_unipotentShear_conj_of_dense_orbit`, `Representation.extClassProj_eq_of_forall_zHat_single_add_eq`, `Representation.exists_continuous_unipotentShear_conj_zHat`: dense-orbit constancy and global continuous unipotent shearing trivialization on general spaces and on `Fin n → Additive zHat`.

**Literature-linked results**

- *theorem, exact match* — Continuous extension 1-cocycles, coboundaries, Ext^1 quotient module, and unipotent shear equivalences between representation extensions. (7 declarations; Ribes & Zalesskii 2010; Weibel 1994)
- *theorem, exact match* — Open-kernel factorization and finite image of norm-continuous representations of profinite groups, Hausdorffness of finite-dimensional topological Ext^1, and dense-orbit rigidity. (6 declarations; Ribes & Zalesskii 2010; Weibel 1994)

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Continuous Representation 1-Cohomology, Almost Coboundaries, and Reduced Cohomology

`PaperLib.RepresentationTheory.Continuous.ReducedCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/ReducedCohomology.lean) · 81 public theorems · 8 definitions · 1,147 lines

This module develops first continuous representation cohomology (`IsOneCocycle`, `IsCoboundary`, `IsAlmostCoboundary`, `reducedOneCohomology`, `HasVanishingReducedCohomology`) for continuous representations `ContRepresentation R G E` under standard Lean axioms, together with the Cornulier–Tessera vanishing theorem for sublinear $1$-cocycles on groups admitting controlled Følner sequences.

**Main definitions**

- `ContRepresentation.IsOneCocycle`, `ContRepresentation.oneCocycleSubmodule`: $1$-cocycles and their `R`-submodule $Z^1(\pi)$ in `G → E`.
- `ContRepresentation.IsCoboundary`, `ContRepresentation.coboundarySubmodule`: $1$-coboundaries and their `R`-submodule $B^1(\pi)$ in `G → E`.
- `ContRepresentation.IsAlmostCoboundary`, `ContRepresentation.reducedOneCohomology`, `ContRepresentation.HasVanishingReducedCohomology`: almost coboundaries, the reduced first cohomology quotient $H^1_{\mathrm{red}}(\pi) = Z^1(\pi) / (\overline{B^1(\pi)} \cap Z^1(\pi))$, and vanishing reduced $1$-cohomology.
- `ContRepresentation.intToRealCocycle`: the additive homomorphism `Multiplicative ℤ → ℝ` providing a nontrivial $1$-cocycle witness for the trivial action.

**Main results**

- `ContRepresentation.IsOneCocycle.isCoboundary_of_finite`: finite-group averaging shows that every $1$-cocycle of a finite group over a characteristic-zero division ring is an exact coboundary.
- `ContRepresentation.isAlmostCoboundary_iff_mem_closure_coboundary`, `ContRepresentation.isClosed_oneCocycleSubmodule`, `ContRepresentation.hasVanishingReducedCohomology_iff_subsingleton_reducedOneCohomology`: pointwise-convergence closure characterization of almost coboundaries, closedness of $Z^1(\pi)$ for Hausdorff targets, and equivalence between vanishing reduced $1$-cohomology and subsingleton `reducedOneCohomology`.
- `ContRepresentation.isAlmostCoboundary_of_controlledFoelner_of_sublinear`, `ContRepresentation.isAlmostCoboundary_of_hasControlledFoelnerSeq_of_sublinear`, `ContRepresentation.isAlmostCoboundary_of_controlledFoelner_of_sublinear_of_symmGen`, `ContRepresentation.isAlmostCoboundary_of_hasControlledFoelnerSeq_of_sublinear_of_symmGen`: Cornulier–Tessera vanishing criterion for $1$-cocycles of sublinear Cayley word-length growth along controlled right Følner sequences, with invariance under change of finite symmetric generating set.
- `ContRepresentation.hasVanishingReducedCohomology_zmodTwo`, `ContRepresentation.not_isAlmostCoboundary_intToRealCocycle`, `ContRepresentation.not_hasVanishingReducedCohomology_trivial_int`: positive finite-group and negative trivial-action linear-cocycle witnesses.

**Literature-linked results**

- *theorem, exact match* — Continuous 1-cocycles, coboundaries, almost coboundaries (closure of B^1), reduced first cohomology H̄^1(G, E) = Z^1 / B̄^1, and vanishing predicate. (7 declarations; Bekka, de la Harpe & Valette 2008)
- *theorem, exact match* — Cornulier-Tessera theorem: every sublinear continuous 1-cocycle on a group admitting a controlled Følner sequence is an almost coboundary (vanishes in reduced 1-cohomology). (4 declarations; Cornulier & Tessera 2021)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Cornulier & Tessera 2021](https://doi.org/10.5802/aif.3363), *On the vanishing of reduced 1-cohomology for Banach representations*


### Representative Coordinate Coalgebra, Bialgebra, and Commutative Hopf $*$-Algebra

`PaperLib.RepresentationTheory.Continuous.RepresentativeHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/RepresentativeHopf.lean) · 40 public theorems · 12 definitions · 739 lines

This module equips `TauCeti.representativeStarSubalgebra` $\mathcal{R}_{\mathbb{k}}(G)$ with its canonical point evaluation, counit, injective tensor evaluation, comultiplication, coalgebra, bialgebra, dual-adjoint inversion symmetry, involutive antipode, and commutative Hopf $*$-algebra structures over $\mathbb{k} \in \{\mathbb{R}, \mathbb{C}\}$.

**Main declarations**

- `TauCeti.representativeEval`, `TauCeti.representativeCounit`, `TauCeti.representativeTensorEval`, `TauCeti.representativeTensorEval_injective`: point evaluation, counit, and injective tensor evaluation on `representativeStarSubalgebra 𝕜 G`.
- `TauCeti.representativeComul`, `TauCeti.existsUnique_representativeTensorEval_eq_mul`, `TauCeti.representativeComul_matrixCoeff`, `TauCeti.instCoalgebraRepresentativeStarSubalgebra`, `TauCeti.instBialgebraRepresentativeStarSubalgebra`: unique comultiplication, matrix-coefficient expansion, coalgebra, and bialgebra instances.
- `TauCeti.dualAdjoint`, `TauCeti.comp_inv_mem_representativeSubmodule`, `TauCeti.representativeAntipode`, `TauCeti.representativeAntipode_antipode`, `TauCeti.representativeAntipode_matrixCoeff_of_isUnitary`, `TauCeti.representativeComul_representativeAntipode`, `TauCeti.instHopfAlgebraRepresentativeStarSubalgebra`: dual-adjoint representation, inversion closure, involutive antipode, anti-coalgebra law, and commutative Hopf algebra instance.
- `TauCeti.unitaryGroupFinTwoEntry01`, `TauCeti.intCastContinuousMap`: positive and negative coordinate witnesses on `Matrix.unitaryGroup (Fin 2) ℂ` and discrete `Multiplicative ℤ`.

**Literature-linked results**

- *theorem, exact match* — Point evaluation counit, comultiplication via the injective tensor evaluation map, inversion antipode, and Hopf *-algebra instance on the representative functions of a topological group. (8 declarations; Bröcker & tom Dieck 1985; Montgomery 1993; Kassel 1995)
- *theorem, exact match* — Characterization of comultiplication (Δf)(g, h) = f(gh), involutivity and unitary conjugation symmetry of the antipode, and left/right Hopf antipode axioms. (5 declarations; Bröcker & tom Dieck 1985; Montgomery 1993; Kassel 1995)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Weakly Cocompact Lattices, Gram Weak Containment, and Bekka–Valette Restriction

`PaperLib.RepresentationTheory.Continuous.RestrictionGap.BekkaValette` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/RestrictionGap/BekkaValette.lean) · 44 public theorems · 7 definitions · 1,156 lines

Building on `PaperLib.RepresentationTheory.Continuous.RestrictionGap.FiniteDimConjugate`, this module develops compact spectral gap, weakly cocompact lattices (`Subgroup.IsWeaklyCocompact`), Gram-matrix weak containment (`ContRepresentation.IsGramWeaklyContained`), the Bekka–Valette non-dense restriction property and conjecture (`TopologicalGroup.BekkaValetteConjectureFor`), and the contragredient, Mackey–Margulis induction, and spectral-gap-absorption reductions.

**Main declarations**

- `ContRepresentation.HasCompactSpectralGap`, `ContRepresentation.hasCompactSpectralGap_iff_hasSpectralGap`, `ContRepresentation.IsUnitary.hasCompactSpectralGap_of_compactSpace`, `ContRepresentation.hasCompactSpectralGap_expAddCharRep_and_not_count_int`, `MeasureTheory.hasCompactSpectralGap_koopmanRep_iff_meanZeroLp`
- `Subgroup.IsWeaklyCocompact`, `Subgroup.IsWeaklyCocompact.of_isFundamentalDomain`, `Subgroup.IsWeaklyCocompact.hasCompactSpectralGap_of_isFundamentalDomain`, `Subgroup.isWeaklyCocompact_top_count`, `Subgroup.isWeaklyCocompact_top_and_not_bot_multiplicative_int`
- `ContRepresentation.IsGramWeaklyContained`, `ContRepresentation.isGramWeaklyContained_iff_of_denseRange_isometry`, `ContRepresentation.IsUnitary.hasAlmostInvariantVectors_of_trivial_isGramWeaklyContained`, `ContRepresentation.trivial_isGramWeaklyContained_of_compact_almostInvariant`, `ContRepresentation.IsUnitary.trivial_isGramWeaklyContained_iff_hasAlmostInvariantVectors`, `ContRepresentation.trivial_isGramWeaklyContained_count_int_and_not_expAddCharRep`, `ContRepresentation.IsWeaklyContainedInRestriction`
- `OrthonormalBasis.isIrreducible_conjugate_iff`, `OrthonormalBasis.trivial_isGramWeaklyContained_conjugate_tprod`, `ContRepresentation.IsUnitary.isGramWeaklyContained_restrict_finiteIndexInd`, `IsUnitary.exists_contragredient_gap_and_tprod_weaklyContained_of_isGramWeaklyContained`, `ContRepresentation.IsUnitary.not_isGramWeaklyContained_restrict_of_bekkaValette_induction`
- `TopologicalGroup.HasNonDenseUnitaryRestriction`, `TopologicalGroup.BekkaValetteConjectureFor`, `TopologicalGroup.hasNonDenseUnitaryRestriction_of_bekkaValette_induction`, `TopologicalGroup.not_hasNonDenseUnitaryRestriction_bot`, `TopologicalGroup.not_hasNonDenseUnitaryRestriction_of_isOpen`, `TopologicalGroup.not_bekkaValetteConjectureFor_of_compactSpace`, `TopologicalGroup.not_bekkaValetteConjectureFor_multiplicative_int`

**Literature-linked results**

- *theorem, exact match* — Compact spectral gap, weakly cocompact subgroup predicate, Gram-matrix weak containment, and non-dense unitary restriction property. (5 declarations; Bekka & Valette 2018; Bekka, de la Harpe & Valette 2008)
- *theorem, close match* — Bekka-Valette conjecture asserting that restriction of the unitary dual to a lattice in a non-compact connected semisimple Lie group (or target topological group G) fails to be Fell-dense. (1 declaration; Bekka & Valette 2018)
- *theorem, exact match* — Spectral gap on fundamental domains for weakly cocompact subgroups, equivalence of trivial Gram weak containment with almost invariant vectors, Bekka-Valette induction criterion for non-dense restriction, and failure for compact groups. (5 declarations; Bekka & Valette 2018; Bekka 1990; Bekka, de la Harpe & Valette 2008)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Bekka & Valette 2018](https://doi.org/10.24033/ast.310), *Lattices in semi-simple Lie groups, and multipliers of group $C^{*}$-algebras*; [Bekka 1990](https://doi.org/10.1007/bf01231192), *Amenable unitary representations of locally compact groups*


### Finite-Dimensional Contragredient Gaps, Schreier Cocycles, and Finite-Index Coset Transfer

`PaperLib.RepresentationTheory.Continuous.RestrictionGap.FiniteDimConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/RestrictionGap/FiniteDimConjugate.lean) · 56 public theorems · 9 definitions · 922 lines

This module develops (under standard Lean axioms) representation-theoretic infrastructure for finite-dimensional unitary contragredient representations and finite-index subgroup coset transfer:

- **Compact-sphere invariant-vector equivalence**: on any finite-dimensional normed space over an `RCLike` field `𝕜`, both `ContRepresentation.HasAlmostInvariantVectors` and compact-subset almost-invariant unit vectors are equivalent to existence of a nonzero invariant vector.
- **Contragredient invariants and canonical trace tensors**: for any finite orthonormal basis `e : OrthonormalBasis ι 𝕜 V`, invariant vectors of `e.conjugate π` correspond anti-linearly to invariant vectors of `π`, while the canonical trace tensor `∑ i, e i ⊗ₜ[𝕜] e i` (and its completed image in `HilbertTensor 𝕜 V V`) has squared norm `Fintype.card ι` and is invariant under both `π ⊗ (e.conjugate π)` and `(e.conjugate π) ⊗ π` whenever `π` is unitary.
- **Orthogonal irreducible summand reduction**: every nontrivial finite-dimensional unitary representation `π` of a group `Γ` (`∃ γ : Γ, π γ ≠ 1`) contains an irreducible `Γ`-subrepresentation whose restricted continuous representation has trivial invariants.
- **Character counterexample and Schreier coset transfer**: nontrivial `1`-dimensional unitary representations have spectral gap yet lose spectral gap upon tensoring with their conjugate; unitary induction `ContRepresentation.finiteIndexInd` via Schreier left-coset cocycles and tensor products with `ContRepresentation.quotientQuasiRegular` characterize finite-index subgroup spectral-gap absorption.

**Main declarations**

- `ContRepresentation.hasAlmostInvariantVectors_iff_exists_invariant_ne_zero_of_finiteDimensional`, `ContRepresentation.compact_almostInvariant_iff_exists_invariant_ne_zero_of_finiteDimensional`, `IsUnitary.hasSpectralGap_iff_not_hasAlmostInvariantVectors_of_invariants_eq_bot`
- `OrthonormalBasis.canonicalInvariantTensor`, `OrthonormalBasis.canonicalInvariantHilbertTensor`, `OrthonormalBasis.invariants_conjugate_eq_bot_iff`, `OrthonormalBasis.not_hasAlmostInvariantVectors_conjugate_of_invariants_eq_bot`, `OrthonormalBasis.canonicalInvariantTensor_mem_invariants_tprod_conjugate`, `OrthonormalBasis.canonicalInvariantTensor_mem_invariants_conjugate_tprod`, `ContRepresentation.IsUnitary.exists_irreducible_subrepresentation_invariants_eq_bot`
- `OrthonormalBasis.scalarUnit`, `ContRepresentation.not_hasAlmostInvariantVectors_of_ne_one_scalar`, `ContRepresentation.hasAlmostInvariantVectors_tprod_conjugate_scalar`, `ContRepresentation.expAddCharRep_one_spectralGap_obstruction`
- `Subgroup.cosetRep`, `Subgroup.schreierCocycle`, `Subgroup.continuous_schreierCocycle`, `ContRepresentation.quotientQuasiRegular`, `ContRepresentation.quotientConstOne`, `ContRepresentation.finiteIndexInd`, `ContRepresentation.isJointlyContinuous_finiteIndexInd`, `ContRepresentation.IsUnitary.hasAlmostInvariantVectors_tprod_quotientQuasiRegular`, `ContRepresentation.IsUnitary.compact_almostInvariant_tprod_quotientQuasiRegular`, `ContRepresentation.IsUnitary.forall_not_hasAlmostInvariantVectors_tprod_iff_restrict`

**Literature-linked results**

- *theorem, exact match* — Canonical invariant tensor in V̄ ⊗ V, Schreier coset cocycle, quasi-regular quotient representation l^2(G/H), and finite-index unitary induction. (5 declarations; Bekka, de la Harpe & Valette 2008; Folland 2015)
- *theorem, exact match* — Compact-sphere equivalence between almost invariant and nonzero invariant vectors in finite dimension, spectral gap equivalence, and finite-index induction transfer of almost invariant vectors. (4 declarations; Bekka, de la Harpe & Valette 2008; Bekka 1990)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Bekka 1990](https://doi.org/10.1007/bf01231192), *Amenable unitary representations of locally compact groups*


### Smooth Vectors, Hecke Actions, Admissibility, and the CCR Property on TDLC Groups

`PaperLib.RepresentationTheory.Continuous.SmoothTDLC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/SmoothTDLC.lean) · 33 public theorems · 7 definitions · 1,427 lines

This module develops the bridge between strongly continuous unitary representations and smooth/admissible representations on locally compact nonarchimedean (tdlc) groups:

1. **Integrated $L^1(G, \mu)$ operators and compact-open Haar projections**: `ContRepresentation.integratedL1Op` extends a strongly continuous unitary representation `π` on a Hilbert space `H` to `(G →₁[μ] ℂ) →L[ℂ] (H →L[ℂ] H)`, and `ContRepresentation.compactOpenProj` realizes the normalized Haar average on a compact open subgroup `K` as an idempotent projection onto `H^K`.
2. **Density of smooth vectors**: `ContRepresentation.dense_smoothSubmodule_of_isStronglyContinuous` shows that `H^\infty` is norm-dense in `H` for every strongly continuous unitary representation.
3. **Hecke algebra irreducibility criteria and admissibility**: `Representation.isIrreducible_smooth_iff_forall_hecke_invariants`, `ContRepresentation.isTopIrreducible_iff_forall_heckeL1_invariants`, `ContRepresentation.isTopIrreducible_iff_forall_heckeKOp_invariants`, and `ContRepresentation.isIrreducible_smoothRep_of_isAdmissible_isTopIrreducible`.
4. **Admissibility and the CCR property**: `ContRepresentation.forall_isCompactOperator_integratedL1Op_iff_isAdmissible` and `ContRepresentation.forall_irred_isCompactOperator_iff_forall_irred_isAdmissible`.
5. **Nontrivial witness**: `ContRepresentation.zmodTwoSignRep_smooth_admissible_ccr_witness` on discrete `Multiplicative (ZMod 2)`.

**Main declarations**

- `ContRepresentation.integratedL1Op`, `ContRepresentation.norm_integratedL1Op_le`, `ContRepresentation.compactOpenIndicatorL1`, `ContRepresentation.compactOpenProj`, `ContRepresentation.compactOpenProj_mem_invariants`, `ContRepresentation.compactOpenProj_of_mem_invariants`, `ContRepresentation.compactOpenProj_comp_self`, `ContRepresentation.norm_compactOpenProj_sub_le`.
- `ContRepresentation.dense_smoothSubmodule_of_isStronglyContinuous`, `ContRepresentation.nontrivial_smoothSubmodule_of_isStronglyContinuous`.
- `Representation.isIrreducible_smooth_iff_forall_hecke_invariants`, `ContRepresentation.heckeKOp`, `ContRepresentation.heckeKOpSet`, `ContRepresentation.doubleCosetIndicatorL1`, `ContRepresentation.integratedL1Op_doubleCosetIndicatorL1_mem_heckeKOpSet`, `ContRepresentation.isTopIrreducible_iff_forall_heckeL1_invariants`, `ContRepresentation.isTopIrreducible_iff_forall_heckeKOp_invariants`, `ContRepresentation.smoothRepInvariantsEquiv`, `ContRepresentation.isAdmissible_smoothRep_iff`, `ContRepresentation.isIrreducible_smoothRep_of_isAdmissible_isTopIrreducible`.
- `ContRepresentation.forall_isCompactOperator_integratedL1Op_iff_isAdmissible`, `ContRepresentation.forall_isCompactOperator_integratedL1Op_iff_isAdmissible_smoothRep`, `ContRepresentation.forall_irred_isCompactOperator_iff_forall_irred_isAdmissible`, `ContRepresentation.zmodTwoSignRep_smooth_admissible_ccr_witness`.

**Literature-linked results**

- *theorem, exact match* — Integrated L^1(G, μ) action, normalized compact-open indicator and orthogonal Haar projection onto K-invariants, double-coset Hecke operators, and smooth K-invariant identification. (6 declarations; Bushnell & Henniart 2006; Folland 2015)
- *theorem, exact match* — Hecke-algebra criterion for topological irreducibility, algebraic irreducibility of smooth vectors for admissible topologically irreducible representations, and equivalence between admissibility and compactness of all integrated L^1(G) operators (CCR property). (6 declarations; Bushnell & Henniart 2006; Warner 1972)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Warner 1972](https://doi.org/10.1007/978-3-642-50275-0), *Harmonic Analysis on Semi-Simple Lie Groups I*


### Strong Continuity, Orbit Geometry, and Topological Irreducibility

`PaperLib.RepresentationTheory.Continuous.StronglyContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/StronglyContinuous.lean) · 81 public theorems · 11 definitions · 1,136 lines

This module develops strong (joint) continuity, unitary orbit geometry, Koopman $\ell^2$ permutation representations, and topological irreducibility for continuous representations (`ContRepresentation`), together with the Cantor sign-shift topological group counterexample separating topological irreducibility from algebraic irreducibility in infinite dimensions.

**Main declarations**

- `ContRepresentation.IsJointlyContinuous`: joint continuity of $(g, v) \mapsto \pi(g)v$ on $G \times E$, with restriction along `ContinuousMonoidHom`, transport along continuous linear equivalences, and automatic strong continuity of operator-norm continuous representations.
- `ContRepresentation.IsUnitary.tfae_isJointlyContinuous`: five-way `List.TFAE` equivalence for unitary representations on topological groups between joint continuity on $G \times H$, continuity at $(1, v)$, orbit continuity $g \mapsto \pi(g)v$, orbit continuity at $1 \in G$, and continuity of $g \mapsto \mathrm{Re}\langle \pi(g)v, v \rangle_{\mathbb{k}}$ at $1 \in G$.
- `ContRepresentation.IsUnitary.norm_sub_sq_eq`, `ContRepresentation.IsUnitary.norm_inner_mul_mul_sub_le`, `ContRepresentation.IsUnitary.exists_orbit_ball_iUnion_eq_univ`: unitary displacement identity, double-coset matrix-coefficient perturbation bounds, and separable orbit covering.
- `ContRepresentation.lpPerm`, `ContRepresentation.expAddCharRep`: Koopman unitary permutation representation on $\ell^2(\alpha, \mathbb{k})$ and Euclidean additive character representations on `Multiplicative ℝ`, providing positive and negative strong continuity witnesses.
- `ContRepresentation.IsTopIrreducible`, `ContRepresentation.isTopIrreducible_iff_isIrreducible`: topological irreducibility on nontrivial topological modules, equivalence invariance, and finite-dimensional agreement with algebraic irreducibility (`Representation.IsIrreducible`).
- `CantorSignShiftGroup`, `ContRepresentation.cantorSignShiftRep`, `ContRepresentation.lpIntFiniteSupportSubmodule`: the Cantor sign-shift topological group $(\mathbb{Z}/2\mathbb{Z})^{\mathbb{Z}} \rtimes \mathbb{Z}$ and its strongly continuous unitary representation on $\ell^2(\mathbb{Z}, \mathbb{k})$, which is topologically irreducible yet not algebraically irreducible.

**Literature-linked results**

- *theorem, exact match* — Joint continuity predicate, Koopman l^2 permutation representation, additive exponential character representation, topological irreducibility, and Cantor sign-shift unitary representation. (6 declarations; Folland 2015; Bekka, de la Harpe & Valette 2008; Stone 1932; Moore 1968)
- *theorem, exact match* — Continuity at the identity for jointly continuous representations and separation of topological irreducibility from algebraic irreducibility on the infinite-dimensional Cantor sign-shift representation. (3 declarations; Folland 2015; Bekka, de la Harpe & Valette 2008)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; Rudin 1991, *Functional analysis*; [Stone 1932](https://doi.org/10.2307/1968538), *On One-Parameter Unitary Groups in Hilbert Space*; [Moore 1968](https://doi.org/10.1090/memo/0078), *Measurable, continuous and smooth vectors for semi-groups and group representations*


### Spectral Sobolev Interpolation and Noncommutative Matrix Difference Calculus

`PaperLib.RepresentationTheory.Continuous.SymbolCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/SymbolCalculus.lean) · 36 public theorems · 8 definitions · 534 lines

This module develops Japanese-bracket spectral Sobolev norms and interpolation for finite matrix families together with noncommutative first- and second-order matrix difference operators attached to unital ring homomorphisms $R \to \mathrm{M}_m(R)$, providing the algebraic symbol-calculus counterpart to `PaperLib.RepresentationTheory.Continuous.CompactMultiplier`.

**Main declarations**

- `TauCeti.matrixHilbertSchmidtNormSq`, `TauCeti.matrixHilbertSchmidtNorm`: Hilbert–Schmidt squared norm and norm on `Matrix n n ℂ`, with nonnegativity and submultiplicativity.
- `TauCeti.spectralBracket`, `TauCeti.spectralSobolevNormSq`: spectral Japanese bracket $\langle i \rangle_\lambda = \sqrt{1 + \lambda_i}$ and finite-support spectral Sobolev squared norms, with definiteness, monotonicity in the Sobolev order, Hilbert–Schmidt multiplier boundedness $H^s \to H^{s - r}$, $H^{-s}$–$H^s$ Cauchy–Schwarz duality, and midpoint $(s_1 + s_2)/2$ log-convexity interpolation.
- `RingHom.matrixDiff`, `RingHom.symmTraceDiff`: first-order matrix difference operators $\Delta^\Phi_{a, b}(\sigma) = \Phi(\sigma)_{a, b} - \delta_{a, b}\,\sigma$ and symmetrized second-order trace difference operators $L_{\Phi, \Psi}(\sigma) = -\sum_{a \in m} (\Delta^\Phi_{a, a}(\sigma) + \Delta^\Psi_{a, a}(\sigma))$, satisfying the first- and second-order noncommutative Leibniz rules and paired unitary trace decomposition.
- `RingHom.intForwardShiftHom`, `RingHom.intBackwardShiftHom`, `RingHom.symmTraceDiff_intShift_apply`: forward and backward lattice shifts on `ℤ → R` realizing the $1$-dimensional discrete Laplacian $2\sigma(k) - \sigma(k + 1) - \sigma(k - 1)$.

**Literature-linked results**

- *theorem, exact match* — Hilbert-Schmidt norm on matrices, Japanese spectral bracket ⟨λ⟩, matrix-family spectral Sobolev norm, and Ruzhansky-Turunen noncommutative first-order and symmetric trace difference operators. (6 declarations; Ruzhansky & Turunen 2009)
- *theorem, exact match* — Submultiplicativity of the Hilbert-Schmidt norm, spectral Sobolev interpolation inequality, twisted Leibniz rules for matrix difference operators, and second-order symmetric trace difference identity. (5 declarations; Ruzhansky & Turunen 2009; Taylor 2010)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*


### Jointly Faithful Unitary Systems and Bi-Invariant Trace Metrics

`PaperLib.RepresentationTheory.Continuous.TraceMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/TraceMetric.lean) · 55 public theorems · 6 definitions · 675 lines

This module develops finite jointly faithful families of irreducible continuous unitary representations (`TauCeti.IrrepModel.IsJointlyFaithful`) and their bi-invariant Hilbert–Schmidt trace distances (`TauCeti.IrrepModel.traceDistSq`, `TauCeti.IrrepModel.traceDist`, `TauCeti.IrrepModel.traceMetricDist`), culminating in compact Peter–Weyl existence on groups without small subgroups, second-countability, and exact topological compatibility of the induced trace metric (`TauCeti.IrrepModel.traceMetricSpace`).

**Main declarations**

- `TopologicalGroup.HasNoSmallSubgroups.of_continuous_injective`: pullback of no small subgroups along a continuous injective group homomorphism.
- `TauCeti.circleZPowIrrepModel`, `TauCeti.IrrepModel.IsJointlyFaithful`, `TauCeti.IrrepModel.isJointlyFaithful_iff_iInf_ker_eq_bot`: integer-power `Circle` irreducible unitary models and jointly faithful finite families.
- `TauCeti.IrrepModel.traceDistSq`, `TauCeti.IrrepModel.traceDist`, `TauCeti.IrrepModel.traceMetricDist`, `TauCeti.IrrepModel.traceDistSq_eq_half_sum_norm_sub_sq`, `TauCeti.IrrepModel.traceDist_mul_le`, `TauCeti.IrrepModel.traceDist_eq_zero_iff`: Hilbert–Schmidt trace distances, subadditivity, and definiteness.
- `TauCeti.exists_irrepModel_apply_ne_one`, `TauCeti.IrrepModel.exists_isJointlyFaithful_of_hasNoSmallSubgroups`, `TauCeti.IrrepModel.exists_isJointlyFaithful_of_lieGroup`, `TauCeti.IrrepModel.secondCountableTopology_of_isJointlyFaithful`, `TauCeti.IrrepModel.secondCountableTopology_of_hasNoSmallSubgroups`, `TauCeti.IrrepModel.isOpen_iff_traceMetricDist`, `TauCeti.IrrepModel.traceMetricSpace`: compact Peter–Weyl point separation, existence of finite jointly faithful families, second-countability, and canonical bi-invariant metric space structure.

**Literature-linked results**

- *theorem, exact match* — Jointly faithful finite family of irreducible unitary models and its induced bi-invariant Hilbert-Schmidt trace metric space structure. (5 declarations; Bröcker & tom Dieck 1985; Folland 2015)
- *theorem, exact match* — Peter-Weyl point separation, existence of a finite jointly faithful family of irreducibles on compact groups with no small subgroups (and hence compact Lie groups), second-countability, and compatibility of the bi-invariant trace metric with the group topology. (5 declarations; Bröcker & tom Dieck 1985; Montgomery & Zippin 1964; Folland 2015)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Montgomery & Zippin 1964](https://openalex.org/W2012588304), *Topological Transformation Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Completed Hilbert Tensor Representations and Weak Containment

`PaperLib.RepresentationTheory.Continuous.WeakContainment.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/WeakContainment/Basic.lean) · 45 public theorems · 4 definitions · 1,060 lines

This module develops completed internal and external Hilbert tensor products of continuous representations together with Fell's positive-definite Gram-matrix formulation of weak containment, Hilbert direct-sum equivalence, unitary-equivalence invariance, and tensor-product monotonicity of weak containment.

**Main declarations**

- `ContRepresentation.hilbertTensor`, `ContRepresentation.externalHilbertTensor`: completed internal and external Hilbert tensor products of continuous representations, preserving unitarity, strong continuity, and joint continuity, with pure-tensor matrix coefficient factorization, factor-inclusion and diagonal restrictions, scalar unitor equivalences, and four-factor interchange unitary equivalence.
- `ContRepresentation.WeaklyContainedInFamily`, `ContRepresentation.WeaklyContained`: Fell's positive-definite Gram-matrix weak containment uniformly on compact subsets, with reflexivity, family transitivity, subrepresentation containment, restriction functoriality, isometric intertwiner containment, Hilbert direct-sum equivalence, right trivial-tensor containment, and invariance under `ContRepresentation.IsUnitarilyEquiv`.
- `ContRepresentation.WeaklyContainedInFamily.hilbertTensor`, `ContRepresentation.WeaklyContained.hilbertTensor`, `ContRepresentation.WeaklyContainedInFamily.externalHilbertTensor`, `ContRepresentation.WeaklyContained.externalHilbertTensor`: monotonicity of family and singleton weak containment under internal and external completed Hilbert tensor products of unitary representations.

**Literature-linked results**

- *theorem, exact match* — Completed internal and external Hilbert tensor product representations and Fell weak containment of continuous representations. (4 declarations; Fell 1962; Fell 1963; Bekka, de la Harpe & Valette 2008)
- *theorem, exact match* — Unitarity and strong continuity of completed Hilbert tensor products, equivalence with Hilbert direct sums, unitary-equivalence invariance, and Fell's tensor-product monotonicity of weak containment. (6 declarations; Fell 1962; Fell 1963; Fell 1964; Bekka, de la Harpe & Valette 2008)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Fell 1962](https://doi.org/10.4153/cjm-1962-016-6), *Weak Containment and Induced Representations of Groups*; [Fell 1963](https://doi.org/10.2140/pjm.1963.13.503), *Weak containment and Kronecker products of group representations*; [Fell 1964](https://doi.org/10.1090/s0002-9947-1964-0159898-x), *Weak containment and induced representations of groups. II*


### Matrix-Coefficient $L^p$ Filtrations, Kunze–Stein Groups, and Spectral Gap Absorption

`PaperLib.RepresentationTheory.Continuous.WeakContainment.LpFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/WeakContainment/LpFiltration.lean) · 30 public theorems · 9 definitions · 1,210 lines

This module formalizes matrix-coefficient $L^p$ and $L^{p+\varepsilon}$ filtrations of continuous unitary representations, the Kunze–Stein $L^p(G) * L^2(G) \subseteq L^2(G)$ convolution operator bound on locally compact groups, and the spectral gap absorption principle ($1 \not\prec \pi \implies 1 \not\prec \pi \mathbin{\widehat{\otimes}} \rho$), including Fell-closed ideal and $\widehat{G}_p$ filtration reductions as well as Bekka's product permanence theorem on $G_1 \times G_2$ and finite products $\prod_{k < n} G_k$.

**Main declarations**

- `ContRepresentation.IsLpRepresentation`, `ContRepresentation.IsAlmostLpRepresentation`, `ContRepresentation.IsLpRepresentation.mono`, `ContRepresentation.IsAlmostLpRepresentation.mono`, `ContRepresentation.IsLpRepresentation.hilbertTensor`, `ContRepresentation.IsAlmostLpRepresentation.hilbertTensor`, `ContRepresentation.not_isAlmostLpRepresentation_trivial_of_not_compactSpace`: dense-subspace $L^p$ and $L^{p+\varepsilon}$ matrix-coefficient classes ($\widehat{G}_p$), exponent monotonicity, completed tensor-product permanence, and non-membership of the trivial representation on non-compact locally compact groups.
- `TopologicalGroup.IsKunzeSteinGroup`, `TopologicalGroup.isKunzeSteinGroup_of_compactSpace`, `TopologicalGroup.not_isKunzeSteinGroup_of_infinite_order`: Kunze–Stein convolution bound $\|\lambda(f)\|_{\mathcal{B}(L^2(G))} \le C_p \|f\|_{L^p(G)}$ for $1 \le p < 2$, compact-group permanence, and failure on discrete groups containing an element of infinite order (e.g. $\mathbb{Z}$).
- `TopologicalGroup.HasSpectralGapAbsorption`, `TopologicalGroup.hasSpectralGapAbsorption_of_closedIdeal_filtration`, `TopologicalGroup.hasSpectralGapAbsorption_of_almostLp_filtration`, `ContRepresentation.IsWeaklyEquivToExternalTensor`, `ContRepresentation.hasSpectralGapFromTrivial_hilbertTensor_of_prod`, `TopologicalGroup.hasSpectralGapAbsorption_prod`, `TopologicalGroup.hasSpectralGapAbsorption_pi_fin`: tensor-product spectral gap absorption, deduction from Fell-closed ideal and $\widehat{G}_p$ filtrations on non-compact groups, and Bekka's Lemma 4 product permanence across direct products.

**Literature-linked results**

- *theorem, exact match* — L^p and L^{p+ε} (almost-L^p) unitary representations, Kunze-Stein convolution property L^p(G) * L^2(G) ⊆ L^2(G), and spectral gap absorption predicate. (5 declarations; Kunze & Stein 1960; Cowling 1978; Bekka, de la Harpe & Valette 2008)
- *theorem, exact match* — Hölder tensor-product decay of L^p/almost-L^p representations, compactness and discrete-order obstructions to the Kunze-Stein property, spectral gap absorption from Fell-closed ideal or almost-L^p filtrations, and stability under finite direct products. (7 declarations; Kunze & Stein 1960; Cowling 1978; Bekka, de la Harpe & Valette 2008)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Kunze & Stein 1960](https://doi.org/10.2307/2372876), *Uniformly Bounded Representations and Harmonic Analysis of the 2 x 2 Real Unimodular Group*; [Cowling 1978](https://doi.org/10.2307/1971142), *The Kunze-Stein Phenomenon*


### Operator-Norm Weak Containment, Trivial Spectral Gap, and Fell-Closed Ideals

`PaperLib.RepresentationTheory.Continuous.WeakContainment.SpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/WeakContainment/SpectralGap.lean) · 43 public theorems · 9 definitions · 1,087 lines

This module establishes $C_c(G, \mathbb{C})$ operator-norm weak containment on locally compact groups, compact almost invariant vectors and Fell's single-index extraction for families weakly containing the trivial representation, exact trivial weak-containment equivalences on discrete and locally compact groups, spectral gap from the trivial representation with bridges to `ContRepresentation.HasSpectralGap`, discrete series and tempered representations, and Fell-closed ideals in the unitary dual.

**Main declarations**

- `ContRepresentation.WeaklyContainedOpNorm`, `ContRepresentation.WeaklyContainedInFamily.weaklyContainedOpNorm`: $C_c(G, \mathbb{C})$ operator-norm weak containment formulated via universal upper bounds without `sSup ∅` clamping, together with Fell's operator-norm dominance theorem on Haar-measured locally compact groups.
- `ContRepresentation.HasCompactAlmostInvariantVectors`, `ContRepresentation.IsUnitary.exists_almostInvariant_of_weaklyContainedInFamily_trivial`, `ContRepresentation.IsUnitary.weaklyContained_trivial_iff_hasAlmostInvariantVectors`, `ContRepresentation.IsUnitary.exists_compact_almostInvariant_of_weaklyContainedInFamily_trivial`, `ContRepresentation.IsUnitary.weaklyContained_trivial_iff_hasCompactAlmostInvariantVectors`: compact almost invariant vectors, single-index extraction from families weakly containing the trivial representation, and exact trivial weak-containment characterizations on discrete monoids and locally compact groups.
- `ContRepresentation.HasSpectralGapFromTrivial`, `ContRepresentation.IsDiscreteSeries`, `ContRepresentation.IsTempered`, `ContRepresentation.IsFellClosed`, `ContRepresentation.SupportSubset`, `ContRepresentation.IsWeaklyContainedInSupport`, `ContRepresentation.IsClosedIdeal`, `ContRepresentation.IsClosedIdeal.mem_support_hilbertTensor`: spectral gap from the trivial representation, discrete series and tempered representations, and tensor support permanence for Fell-closed ideals in $\widehat{G}$.

**Literature-linked results**

- *theorem, exact match* — Operator-norm weak containment on C_c(G), compact almost invariant vectors, spectral gap from the trivial representation, square-integrable discrete series, tempered representations, and Fell-closed ideals. (7 declarations; Fell 1962; Bekka, de la Harpe & Valette 2008; Warner 1972)
- *theorem, exact match* — Equivalence between weak containment of the trivial representation and (compact) almost invariant vectors, temperedness of discrete series representations, Fell closedness of the tempered dual, and tensor-ideal absorption. (6 declarations; Fell 1962; Bekka 1990; Bekka, de la Harpe & Valette 2008)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Warner 1972](https://doi.org/10.1007/978-3-642-50275-0), *Harmonic Analysis on Semi-Simple Lie Groups I*; [Fell 1962](https://doi.org/10.4153/cjm-1962-016-6), *Weak Containment and Induced Representations of Groups*; [Bekka 1990](https://doi.org/10.1007/bf01231192), *Amenable unitary representations of locally compact groups*


### Weyl Root Systems, Dimension Polynomial Bounds, Weyl-Orbit Harmonicity, and Brauer–Klimyk Calculus

`PaperLib.RepresentationTheory.Continuous.WeylDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/WeylDimension.lean) · 68 public theorems · 23 definitions · 1,467 lines

This module develops positive root systems, Weyl-alternating and reduced root-reflection orthogonal actions, integral Weyl root-weight lattices, dominant and strict interior chamber cones, the Weyl dimension polynomial, higher-order forward-difference decay bounds on strict interior cones, Weyl-orbit harmonicity (mean-value theorem), Brauer–Klimyk character product and central second-difference identities, and canonical realizations on $\mathbb{T}^n$, $\mathrm{SU}(2)$, and $A_2$ (with chamber-wall non-decay) on real inner product spaces:

1. *Positive root systems (`PaperLib.finsetWeylVector`, `PaperLib.IsPositiveRoots`)*: Half-sum Weyl vector and positive root systems with positive coroot integrality.
2. *Weyl group actions (`PaperLib.IsWeylAlternating`, `PaperLib.IsReducedRootReflection`, `PaperLib.IsWeylRootLattice`)*: Vandermonde–Weyl alternation, reduced root reflections, and integral Weyl root-weight lattices.
3. *Chamber cones and difference decay (`PaperLib.IsDominant`, `PaperLib.InInteriorCone`, `PaperLib.weylDim`)*: vanishing of `TauCeti.fwdDiffList` beyond `|Δ⁺|`, global polynomial difference bounds, and strict interior-cone relative decay.
4. *Weyl-orbit harmonicity (`PaperLib.sum_prod_inner_act_add`, `PaperLib.sum_weylDim_add_act_weylVector`)*: mean-value identities on root-hyperplane products and `PaperLib.weylDim`.
5. *Brauer–Klimyk character calculus (`PaperLib.weylNumerator`, `PaperLib.weylCharQuot`, `PaperLib.normWeylCharQuot`, `PaperLib.fourierChar`)*: character quotient product and central second-difference identities over finite Weyl groups.
6. *Canonical realizations and wall non-decay*: witnesses on $\mathbb{T}^n$, $\mathrm{SU}(2)$, and $A_2$ (including failure of uniform $(1 + \|\xi\|)^{-1}$ decay along the $A_2$ dominant wall).

**Main declarations**

- `PaperLib.finsetWeylVector`, `PaperLib.IsPositiveRoots`, `PaperLib.IsWeylAlternating`, `PaperLib.IsReducedRootReflection`, `PaperLib.IsWeylRootLattice`: Weyl vector and mixin classes.
- `PaperLib.IsDominant`, `PaperLib.InInteriorCone`, `PaperLib.weylDim`: chamber cones and the Weyl dimension polynomial.
- `PaperLib.inner_weylVector_pos`, `PaperLib.card_posRoots_union_neg`, `PaperLib.weylDim_zero`, `PaperLib.one_le_weylDim_of_isDominant`, `PaperLib.weylDim_act_sub_weylVector`: positivity, root cardinality, dominant lower bound, and shifted Weyl alternation.
- `PaperLib.fwdDiffList_weylDim_eq_zero_of_card_lt`, `PaperLib.exists_abs_fwdDiffList_weylDim_le`, `PaperLib.exists_weylDim_ge_of_inInteriorCone`, `PaperLib.exists_abs_fwdDiffList_weylDim_div_le_of_inInteriorCone`, `PaperLib.exists_abs_weylDim_add_div_sub_one_le_of_inInteriorCone`: forward-difference bounds and interior-cone relative decay.
- `PaperLib.sum_prod_inner_act_add`, `PaperLib.sum_weylDim_add_act_weylVector`: Weyl-orbit harmonicity of the root-hyperplane product and `PaperLib.weylDim`.
- `PaperLib.weylExp`, `PaperLib.weylNumerator`, `PaperLib.weylDenominator`, `PaperLib.weylCharQuot`, `PaperLib.normWeylCharQuot`, `PaperLib.fourierChar`, `PaperLib.IsWeylInvariantWeightFamily`, `PaperLib.fourierChar_mul_weylNumerator`, `PaperLib.fourierChar_zero_sub_mul_weylNumerator`, `PaperLib.fourierChar_mul_weylCharQuot`, `PaperLib.fourierChar_zero_sub_mul_weylCharQuot`, `PaperLib.fourierChar_zero_sub_mul_normWeylCharQuot`: Brauer–Klimyk character calculus.
- `PaperLib.euclidIntLattice`, `PaperLib.a2PosRoots`, `PaperLib.a2WeightLattice`, `PaperLib.a2PermAct`, `PaperLib.not_exists_abs_weylDim_a2_div_sub_one_le`: canonical $\mathbb{T}^n$ and $A_2$ realizations and chamber-wall non-decay.

**Literature-linked results**

- *theorem, exact match* — Weyl half-sum vector ρ, positive root system and dominant/interior chamber cones, Weyl dimension polynomial ∏_{α>0} ⟨λ+ρ, α⟩/⟨ρ, α⟩, Weyl character quotients, and Weyl-alternating root lattice axioms. (15 declarations; Humphreys 1972; Knapp 2002; Bröcker & tom Dieck 1985)
- *theorem, exact match* — Positivity of the Weyl dimension polynomial on dominant weights, polynomial forward-difference vanishing and decay estimates on interior Weyl cones, Weyl-alternation under shifted reflections, Weyl-orbit harmonicity, Brauer–Klimyk product and central second-difference identities, and A2 chamber-wall non-decay. (11 declarations; Humphreys 1972; Knapp 2002; Ruzhansky & Turunen 2009)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Knapp 2002, *Lie Groups Beyond an Introduction*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*


### Weight-Lattice Difference Calculus and Euclidean Symbol Restriction

`PaperLib.RepresentationTheory.Continuous.WeylLatticeDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Continuous/WeylLatticeDifference.lean) · 63 public theorems · 5 definitions · 970 lines

This module develops multi-increment discrete Leibniz calculus on commutative additive monoids, centered second-order weight-lattice difference operators over symmetric nonnegative weight families, Peetre's inhomogeneous weight inequality, iterated unit-cube Fundamental Theorem of Calculus representations for `TauCeti.fwdDiffList`, and Euclidean-to-lattice symbol difference bounds for general Hörmander symbols and radial multipliers of the shifted quadratic Freudenthal–Casimir polynomial:

1. *Ordered substep slicing and higher-order discrete Leibniz rules*: Tail index slicing (`TauCeti.finTailSet`), ordered substep extraction (`TauCeti.finSubsteps`), finite-sum linearity (`TauCeti.fwdDiffList_sum`), additive subgroup restriction (`TauCeti.fwdDiffList_comp_subtype`), and higher-order discrete Leibniz product formulas (`TauCeti.fwdDiffList_ofFn_smul`, `TauCeti.fwdDiffList_smul`, `TauCeti.fwdDiffList_ofFn_mul`, `TauCeti.fwdDiffList_mul`).
2. *Centered second-order differences and symmetric weight families*: Centered second-order difference operators (`TauCeti.centeredDiff2`), symmetric nonnegative weight families (`TauCeti.IsSymmetricWeightFamily`) with positive and negative witnesses on `ℤ`, second-order forward-difference cancellation (`TauCeti.centeredDiff2_eq_sum_half_smul_fwdDiff`), norm bounds, and annihilation of additive homomorphisms and inner-product linear functionals.
3. *Peetre inequality, unit-cube integral representation, and Casimir symbol bounds*: Inhomogeneous Peetre weight bounds (`TauCeti.peetre_rpow_le`), iterated unit-cube integral formulas (`TauCeti.fwdDiffList_ofFn_eq_setIntegral_iteratedFDeriv`), lattice Hörmander symbol bounds (`TauCeti.norm_fwdDiffList_comp_subtype_le_of_iteratedFDeriv_le`), and radial symbol bounds for `TauCeti.shiftedCasimir` (`TauCeti.exists_norm_fwdDiffList_comp_shiftedCasimir_le`).

**Main declarations**

- `TauCeti.finTailSet`, `TauCeti.finSubsteps`: tail index filtering and ordered substep selection from `Fin k → α` along `I : Finset (Fin k)`.
- `TauCeti.fwdDiffList_sum`, `TauCeti.fwdDiffList_comp_subtype`, `TauCeti.fwdDiffList_ofFn_mul`, `TauCeti.fwdDiffList_mul`: finite-sum linearity, subgroup restriction, and higher-order discrete Leibniz product formulas for `TauCeti.fwdDiffList`.
- `TauCeti.centeredDiff2`, `TauCeti.IsSymmetricWeightFamily`, `TauCeti.centeredDiff2_eq_sum_half_smul_fwdDiff`, `TauCeti.centeredDiff2_addMonoidHom`: centered second-order difference operators, symmetric nonnegative weight families, second-order cancellation, and annihilation of additive homomorphisms.
- `TauCeti.peetre_rpow_le`, `TauCeti.fwdDiffList_ofFn_eq_setIntegral_iteratedFDeriv`, `TauCeti.norm_fwdDiffList_comp_subtype_le_of_iteratedFDeriv_le`: Peetre inequality, unit-cube iterated Fundamental Theorem of Calculus formula, and Euclidean-to-lattice symbol restriction.
- `TauCeti.shiftedCasimir`, `TauCeti.exists_norm_iteratedFDeriv_comp_shiftedCasimir_le`, `TauCeti.exists_norm_fwdDiffList_comp_shiftedCasimir_le`: shifted quadratic Freudenthal–Casimir polynomial and lattice difference decay bounds for radial Casimir symbols.

**Literature-linked results**

- *theorem, exact match* — Centered second-order lattice difference operator over symmetric weight families and shifted Casimir quadratic form ‖λ + ρ‖^2 - ‖ρ‖^2. (3 declarations; Ruzhansky & Turunen 2009)
- *theorem, exact match* — Iterated unit-cube Fundamental Theorem of Calculus representation of higher-order forward differences and Euclidean symbol-to-lattice difference bounds for functions of the shifted Casimir eigenvalue. (4 declarations; Ruzhansky & Turunen 2009; Taylor 2011)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial differential equations I. Basic theory*; Knapp 2002, *Lie Groups Beyond an Introduction*


