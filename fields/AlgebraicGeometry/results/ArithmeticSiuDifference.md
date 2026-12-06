# Arithmetic Siu Difference

Area `PaperLib.AlgebraicGeometry.ArithmeticSiuDifference` of DeepMind's PaperLib: 9 modules, 251 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticEvalNorm` | 36 | Pointwise Evaluation Norms on Analytifications and Line Bundle Section Helpers |
| `ArchContinuousMetric` | 57 | Continuous Archimedean Metrics on Invertible Sheaves |
| `ArchMetricOps` | 24 | Tensor Products, Duals, Powers, and Pullbacks of Continuous Archimedean Metrics |
| `ArithmeticBignessCriterion` | 22 | Arithmetic Bigness Criteria from Volume Positivity and Cartier Telescoping |
| `ArithmeticFiber` | 35 | Arithmetic Fibers, Fiber Supremum Norms, Bounded Sections, and Projective Twisting Bundles |
| `FubiniStudyMetric` | 5 | Fubini–Study Continuous Metrics from Finite Generating Families |
| `NefDifferenceVolume` | 18 | Nef Difference Small-Section Telescoping and Adelic Filtration Bounds |
| `SmallSectionSequence` | 23 | Effective Cartier Exact Sequence, Norm Identities, and Small-Section Telescoping |
| `YuanSiuInequality` | 31 | Yuan's Arithmetic Siu Inequality for Differences of Arithmetically Nef Bundles |

### Pointwise Evaluation Norms on Analytifications and Line Bundle Section Helpers

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.AnalyticEvalNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/AnalyticEvalNorm.lean) · 36 public theorems · 5 definitions · 431 lines

Flags: 1 formalization caveat

For a normed field `K` and a `K`-scheme `X`, this module defines the pointwise evaluation norm `Scheme.Analytification.evalNorm` of local regular functions `f ∈ Γ(X, U)` at points of the analytification `X.Analytification K`, together with basic section utilities for invertible sheaves:

1. **Evaluation norms (`Scheme.Analytification.evalNorm`)**: nonnegativity, zero/one, multiplicativity, triangle inequality, restriction compatibility, exact positivity on basic opens `X.basicOpen f`, continuity on `{p | p.toScheme ∈ U}`, functoriality under `K`-morphisms, and scalar evaluation on `baseRingToStructurePresheaf`.
2. **Line bundle section utilities**: tensor-power sections `invertibleTensorPowSection`, integer tensor powers `invertibleZPow`, and pullback sections `invertiblePullbackSection` / `invertiblePullbackSectionLE` (complementing `InvertibleSheaf.sectionRatio` and `InvertibleSheaf.IsGeneratingSectionFamily` from `LineBundle.GeneratingSection.{Chart,Family}`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Analytification.evalNorm`: pointwise evaluation norm on `Γ(X, U)`.
- `AlgebraicGeometry.invertibleTensorPowSection`: tensor power section `s^{⊗ k}`.
- `AlgebraicGeometry.invertibleZPow`: integer tensor power `L^{⊗ k}` for `k : ℤ`.
- `AlgebraicGeometry.invertiblePullbackSection`, `AlgebraicGeometry.invertiblePullbackSectionLE`: pullback of local sections of invertible sheaves.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Zhang 1994](https://openalex.org/W2156822094), *Small points and adelic metrics*


### Continuous Archimedean Metrics on Invertible Sheaves

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArchContinuousMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/ArchContinuousMetric.lean) · 57 public theorems · 13 definitions · 799 lines

For a normed field `K` (including Archimedean fields `ℝ` and `ℂ`) and a `K`-scheme `X`, this module develops continuous metrics on invertible sheaves `L : InvertibleSheaf X` over the analytification `X.Analytification K`:

1. **`ArchContinuousMetric K L`**: section norms `‖s‖(p)` on `L` over `X.Analytification K`, with automatic pointwise triangle inequality `norm_add_le`, `norm_zero`, `norm_neg`, `norm_sub_le`, `norm_sum_le`, `norm_base_smul`, and exact zero-locus characterization `norm_pos_iff`.
2. **Basic metric constructions and potentials**: `trivialMetric` on `InvertibleSheaf.trivial X`, transport `ofIso`, potential twists `twist` and `constTwist`, relative continuous potential `relPotential : C(X.Analytification K, ℝ)`, lattice order `PartialOrder`/`Lattice`, uniform metric distance `metricDist`, `boundedSections`, `smallSections`, `truncateBySection`, and Zariski gluing `ofLocalBasis`.

**Main declarations**

- `AlgebraicGeometry.ArchContinuousMetric`: continuous metric structure and basic API.
- `AlgebraicGeometry.ArchContinuousMetric.trivialMetric`, `ofIso`, `twist`, `constTwist`.
- `AlgebraicGeometry.ArchContinuousMetric.relPotential`, `metricDist`, `boundedSections`, `smallSections`, `truncateBySection`, `ofLocalBasis`.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Zhang 1994](https://openalex.org/W2156822094), *Small points and adelic metrics*; [Chambert-Loir 2006](https://arxiv.org/abs/math/0304023), *Mesures et équidistribution sur les espaces de Berkovich*


### Tensor Products, Duals, Powers, and Pullbacks of Continuous Archimedean Metrics

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArchMetricOps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/ArchMetricOps.lean) · 24 public theorems · 9 definitions · 782 lines

This module constructs the canonical algebraic and functorial operations on `ArchContinuousMetric` from `PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArchContinuousMetric`:

1. **Tensor product (`ArchContinuousMetric.tensorProduct`)**: continuous metric on `L₁.tensorProduct L₂` characterized by `‖s₁ ⊗ s₂‖ = ‖s₁‖ · ‖s₂‖`, additive relative potentials, and monotonicity.
2. **Dual (`ArchContinuousMetric.dual`)**: continuous metric on `L.dual` characterized on pure tensors by `‖s ⊗ t‖_{m ⊗ m^∨} = ‖⟨s, t⟩‖_{ev}` (`tensorProduct_dual_norm_tmulSection`), making `m ⊗ m^∨` independent of `m` (`tensorProduct_dual_eq`) and negating relative potentials.
3. **Powers (`ArchContinuousMetric.pow`, `ArchContinuousMetric.zpow`)**: natural and integer tensor powers `L^{⊗ k}` with multiplicative section norms and linear relative potentials.
4. **Pullback (`ArchContinuousMetric.pullback`)**: functorial pullback along `K`-morphisms `φ : Y ⟶ X` together with compatibility isomorphisms `pullbackTrivialIso` and `pullbackTensorProductIso`.

**Main declarations**

- `AlgebraicGeometry.ArchContinuousMetric.tensorProduct`, `AlgebraicGeometry.ArchContinuousMetric.dualPairScalar`, `AlgebraicGeometry.ArchContinuousMetric.dual`.
- `AlgebraicGeometry.ArchContinuousMetric.pow`, `AlgebraicGeometry.ArchContinuousMetric.zpow`.
- `AlgebraicGeometry.ArchContinuousMetric.pullback`, `AlgebraicGeometry.ArchContinuousMetric.pullbackTrivialIso`, `AlgebraicGeometry.ArchContinuousMetric.pullbackTensorProductIso`.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Zhang 1994](https://openalex.org/W2156822094), *Small points and adelic metrics*; [Chambert-Loir 2006](https://arxiv.org/abs/math/0304023), *Mesures et équidistribution sur les espaces de Berkovich*


### Arithmetic Bigness Criteria from Volume Positivity and Cartier Telescoping

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArithmeticBignessCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/ArithmeticBignessCriterion.lean) · 22 public theorems · 0 definitions · 813 lines

Establishes general arithmetic bigness criteria across three layers:

1. **Abstract arithmetic intersection cones (`PaperLib.AlgebraicGeometry.Arakelov.ArithIntersectionCone`)**: positivity of `arakelovVol L` yields a nef minorant and pseudo-effectiveness unconditionally; under `HasYuanSiu`, `A^d - d * A^{d-1} · B > 0` implies `IsBig (A - B)` (and `arakelovVol L > 0` is equivalent to `IsBig L` whenever `S.nefCone` contains a class of positive self-intersection).
2. **Graded adelic section rings (`AlgebraicGeometry.AdelicSectionVolume`)**: positivity of `smallSectionLogCount` or `arakelovVol` guarantees nonzero small sections, and asymptotic quotient/Euler-characteristic bounds imply `IsArithmeticallyBig d R_diff`.
3. **Arithmetic scheme fibers (`AlgebraicGeometry`)**: positivity of `h0HatBounded` and strict telescoping dominance along `twistDualChain M B` yield nonzero Archimedean bounded global sections.
4. **Non-degenerate witnesses**: blown-up arithmetic surface (`blownUpSurfaceCone`), Weil projective-line twist bundles (`projLineWeilBundle`), and `ℙ¹_ℤ` Fubini–Study difference bigness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`hasNefMinorant_of_arakelovVol_pos`, `mem_effCone_of_arakelovVol_pos`, `isBig_mono`, `isBig_sub_of_hasYuanSiu`, `isBig_of_selfInter_pos_of_hasYuanSiu`, `isBig_sub_smul_of_hasYuanSiu`, `isBig_of_arakelovVol_pos`, `arakelovVol_pos_of_isBig`, `isArithmeticallyBig_of_arakelovVol_pos`, `exists_ne_zero_smallSection_of_smallSectionLogCount_pos`, `exists_frequently_ne_zero_smallSection_of_ennrealArakelovVol_pos`, `exists_frequently_ne_zero_smallSection_of_arakelovVol_pos`, `arakelovVol_ge_of_smallSectionLogCount_sub_le`, `arakelovChiVol_sub_le_arakelovVol_of_eulerChar_le`, `isArithmeticallyBig_of_eulerChar_sub_div_pos`, `isArithmeticallyBig_of_smallSectionLogCount_sub_pos`, `exists_ne_zero_arithBoundedSection_of_h0HatBounded_pos`, `exists_ne_zero_arithSmallSection_twistDualChain`, `exists_ne_zero_arithBoundedSection_twistDualChain_of_pos`, `Arakelov.blownUpSurfaceCone_isBig_sub_witness`, `projLineWeil_difference_isBig_witness`, `projLineFubiniStudy_difference_isBig_witness`

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*; [Moriwaki 2008](https://arxiv.org/abs/math/0612269), *Continuity of volumes on arithmetic varieties*; [Chen 2010](https://arxiv.org/abs/0810.5479), *Arithmetic Fujita approximation*


### Arithmetic Fibers, Fiber Supremum Norms, Bounded Sections, and Projective Twisting Bundles

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArithmeticFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/ArithmeticFiber.lean) · 35 public theorems · 18 definitions · 778 lines

For a commutative ring `R`, a normed field `K` with `Algebra R K`, and a scheme `X` over `Spec (.of R)`, this module introduces:

1. **Arithmetic fiber objects**: `fiberBaseChangeMor R K`, `baseChangeScheme X R K`, `fiberProjection X R K`, pulled-back invertible sheaves `fiberLineBundle R K L`, pulled-back global sections `fiberSection R K L s`, functorial morphisms `fiberMap R K f`, pullback identification `fiberLineBundlePullbackIso`, and automatic compactness of analytifications for `projectiveSpace R n` and fiber products over `Spec (.of R)`.
2. **Fiber supremum norms and bounded/small section sets**: `archSupNorm`, `arithBoundedSections`, `arithSmallSections`, and `h0HatBounded`, together with monotonicity, triangle inequality, scaling, and constant-twist identities.
3. **Projective twisting sheaves and Fubini–Study metrics**: `projTwistingSheaf R n k`, `projCoordSection R n i`, generation by standard coordinates (`projCoordSection_isGeneratingFamily`), and the canonical metric `projFubiniStudyMetric`.

**Main declarations**

- `AlgebraicGeometry.fiberBaseChangeMor`, `AlgebraicGeometry.baseChangeScheme`, `AlgebraicGeometry.fiberProjection`, `AlgebraicGeometry.fiberLineBundle`, `AlgebraicGeometry.fiberSection`, `AlgebraicGeometry.fiberMap`, `AlgebraicGeometry.fiberLineBundlePullbackIso`, `AlgebraicGeometry.baseChangeProdIso`.
- `AlgebraicGeometry.archSupNorm`, `AlgebraicGeometry.arithBoundedSections`, `AlgebraicGeometry.arithSmallSections`, `AlgebraicGeometry.h0HatBounded`.
- `AlgebraicGeometry.projTwistingSheaf`, `AlgebraicGeometry.projCoordSection`, `AlgebraicGeometry.projCoordSection_isGeneratingFamily`, `AlgebraicGeometry.projCoordSection_fiber_isGeneratingFamily`, `AlgebraicGeometry.projFubiniStudyMetric`, `AlgebraicGeometry.projFubiniStudyMetric_norm_of_mem`, `AlgebraicGeometry.projFubiniStudyMetric_sum_sq`, `AlgebraicGeometry.projCoordSection_mem_arithSmallSections`.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Bost, Gillet & Soulé 1994](https://doi.org/10.1090/s0894-0347-1994-1260106-x), *Heights of Projective Varieties and Positive Green Forms*; [Zhang 1995](https://doi.org/10.1090/s0894-0347-1995-1254133-7), *Positive Line Bundles on Arithmetic Varieties*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*


### Fubini–Study Continuous Metrics from Finite Generating Families

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.FubiniStudyMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/FubiniStudyMetric.lean) · 5 public theorems · 1 definitions · 285 lines

For a normed field `K`, a `K`-scheme `X`, and an invertible sheaf `L : InvertibleSheaf X` equipped with a finite generating family `s : ι → Γ(L.obj, ⊤)` (`InvertibleSheaf.IsGeneratingSectionFamily`), this module constructs the `L²` Fubini–Study metric `fubiniStudyMetricOfGeneratingFamily K L s hs`:

1. On the open cover `{X_{s_i}}_{i ∈ ι}`, the local weight at `p` on `s_i` is `‖s_i‖(p) = (∑ j, ‖(s_j / s_i)(p)‖²)^{-1/2}`.
2. For any global section `t ∈ Γ(L.obj, ⊤)` and `p.toScheme ∈ L.obj.nonvanishingLocus (s i)`, `‖t‖_FS(p) = ‖(t / s_i)(p)‖ / √(∑ j, ‖(s_j / s_i)(p)‖²)`.
3. Every generating section satisfies `s_k ∈ m.smallSections`, the squared norms satisfy the exact partition identity `∑ k, ‖s_k‖_FS(p)² = 1`, and `fubiniStudyMetricOfGeneratingFamily` commutes functorially with `ArchContinuousMetric.pullback`.

**Main declarations**

- `AlgebraicGeometry.fubiniStudyMetricOfGeneratingFamily`: the `L²` Fubini–Study metric attached to a finite generating family `L.IsGeneratingSectionFamily s`.
- `AlgebraicGeometry.fubiniStudyMetricOfGeneratingFamily_norm_of_mem`: local coordinate formula on `L.obj.nonvanishingLocus (s i)`.
- `AlgebraicGeometry.mem_smallSections_fubiniStudyMetricOfGeneratingFamily`: every generating section lies in `smallSections`.
- `AlgebraicGeometry.fubiniStudyMetricOfGeneratingFamily_sum_sq`: identity `∑ k, ‖s_k‖(p)² = 1`.
- `AlgebraicGeometry.isGeneratingSectionFamily_invertiblePullbackSectionLE`: pullback invariance of generating families under `invertiblePullbackSectionLE`.
- `AlgebraicGeometry.fubiniStudyMetricOfGeneratingFamily_pullback`: pullback compatibility.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Zhang 1994](https://openalex.org/W2156822094), *Small points and adelic metrics*; [Bost, Gillet & Soulé 1994](https://doi.org/10.1090/s0894-0347-1994-1260106-x), *Heights of Projective Varieties and Positive Green Forms*


### Nef Difference Small-Section Telescoping and Adelic Filtration Bounds

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.NefDifferenceVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/NefDifferenceVolume.lean) · 18 public theorems · 3 definitions · 570 lines

Building on the effective Cartier exact sequence and single-step telescoping bounds in `PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.SmallSectionSequence`, together with the graded adelic framework in `PaperLib.AlgebraicGeometry.Arithmetic.AdelicSectionVolume`, this module establishes:

1. **Multi-step Cartier dual-twist chains (`twistDualChain`, `twistDualMetricChain`)**: iterated telescoping upper bounds `h0HatBounded_twistDualChain_le` and constant-radius bounds `h0HatBounded_twistDualChain_le_of_two_le` for `h0HatBounded` along a regular global section `s : Γ(B.obj, ⊤)` with fiber lower bound `c > 0`.
2. **Geometric `LineBundleClass` telescoping (`cohomologyFinrank_zero_sub_iterated_le`)**: multi-step global-section dimension lower bound along an effective Cartier divisor.
3. **Adelic graded section-ring telescoping**: finite-degree and iterated quotient-lattice bounds (`smallSectionLogCount_le_add_quotient`, `arakelovEulerChar_sub_le_smallSectionLogCount_of_quotient`, `smallSectionLogCount_le_iterated_of_quotient`, `arakelovEulerChar_sub_iterated_le_smallSectionLogCount`) pairing Minkowski lower bounds on `AdelicGradedSectionRing` with Cartier divisor restriction quotients.
4. **Non-degenerate witnesses**: exact `Spec ℤ` chain witness and `ℙ¹_ℤ` Fubini–Study difference volume verification.

**Public declarations** (extracted from source; the module docstring lists none)

`h0HatBounded_constTwist`, `twistDualChain`, `twistDualChain_zero`, `twistDualChain_succ`, `twistDualMetricChain`, `twistDualMetricChain_zero`, `twistDualMetricChain_succ`, `twistDualDivisorMetric`, `twistDualDivisorMetric_norm`, `h0HatBounded_twistDualChain_le`, `h0HatBounded_twistDualChain_le_of_two_le`, `h0HatBounded_twistDualChain_constTwist_le`, `cohomologyFinrank_zero_sub_iterated_le`, `ncard_smallSections_le_mul_of_quotient`, `smallSectionLogCount_le_add_quotient`, `smallSectionLogCount_le_add_quotient_unit`, `arakelovEulerChar_sub_le_smallSectionLogCount_of_quotient`, `smallSectionLogCount_le_iterated_of_quotient`, `arakelovEulerChar_sub_iterated_le_smallSectionLogCount`, `specInt_twistDualChain_witness`, `projLineFubiniStudy_difference_volume_witness`

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*


### Effective Cartier Exact Sequence, Norm Identities, and Small-Section Telescoping

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.SmallSectionSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/SmallSectionSequence.lean) · 23 public theorems · 8 definitions · 1,405 lines

Over a commutative ring `R`, a normed field `K` with `Algebra R K`, and a scheme `X` over `Spec (.of R)`, this module builds on `PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.ArithmeticFiber` to establish:

1. **Pullback-dual compatibility**: canonical isomorphisms `ArchContinuousMetric.pullbackDualIso` and `fiberTensorDualIso`.
2. **Effective Cartier multiplication sequence and norm identities**: sheaf morphisms `mulBySectionHom M B s` and `resToDivisorHom M I`, global-section linear maps `mulBySectionTop M B s` and `resToDivisorTop M I`, injectivity and exactness along `D = V(B.zeroLocusIdealSheaf s)` when `B.IsRegularSection s`, the exact pointwise norm identity `ArchContinuousMetric.norm_mulBySectionHom`, and fiber compatibility `fiberSection_mulBySectionTop` and `fiberMetric_norm_mulBySectionTop`.
3. **Small-section telescoping and witnesses**: `natCard_arithBoundedSections_le`, `natCard_arithBoundedSections_le_of_lower_bound`, `h0HatBounded_le_add`, `h0HatBounded_le_iterated`, and concrete non-degenerate witnesses on `Spec ℤ` (`trivialSpecSection 2`) and `projectiveSpace ℤ 1` (`Z₀`, `projFubiniStudyMetric`).

**Public declarations** (extracted from source; the module docstring lists none)

`ArchContinuousMetric.pullbackDualIso`, `fiberTensorDualIso`, `idealSubschemeOver`, `isOver_idealSubschemeι`, `mulBySectionHom`, `resToDivisorHom`, `mulBySectionTop`, `resToDivisorTop`, `mulBySectionTop_apply`, `resToDivisorTop_apply`, `mulBySectionHom_app_tmulSection`, `injective_mulBySectionHom_app`, `mono_mulBySectionHom`, `injective_mulBySectionTop`, `resToDivisorTop_comp_mulBySectionTop`, `mem_range_mulBySectionTop_iff_resToDivisorTop_eq_zero`, `ArchContinuousMetric.norm_mulBySectionHom`, `fiberSection_mulBySectionTop`, `fiberMetric_norm_mulBySectionTop`, `archSupNorm_mulBySectionTop_le`, `mulBySectionTop_mem_arithBoundedSections`, `resToDivisorTop_mem_arithBoundedSections`, `archSupNorm_resToDivisorTop_le`, `natCard_arithBoundedSections_le`, `natCard_arithBoundedSections_le_of_lower_bound`, `h0HatBounded_le_add`, `h0HatBounded_le_iterated`, `isRegularSection_trivialSpecSection_two_int`, `natCard_arithBoundedSections_specInt`, `projOne_int_coord_witness`

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*


### Yuan's Arithmetic Siu Inequality for Differences of Arithmetically Nef Bundles

`PaperLib.AlgebraicGeometry.ArithmeticSiuDifference.YuanSiuInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticSiuDifference/YuanSiuInequality.lean) · 31 public theorems · 7 definitions · 1,140 lines

Establishes Yuan's arithmetic Siu inequality in both its asymptotic adelic graded section-ring form and its arbitrary-dimension arithmetic intersection-cone form, together with non-vacuity and optimality witnesses:

1. **Asymptotic adelic Yuan–Siu Siu-difference theorem (`AlgebraicGeometry.AdelicSectionVolume`)**: combining Minkowski's Euler-characteristic comparison and iterated Cartier quotient telescoping over $m$ divisor steps (for $m \gg 0$) whose logarithmic restriction quotients grow at most like $\frac{m^d}{d!} V_D$, we prove $\widehat{\mathrm{vol}}_{\chi}(d, R_A) - (d + 1) V_D \le \widehat{\mathrm{vol}}(d, R_{\mathrm{diff}})$ with the sharp arithmetic dimension constant $d + 1$, together with the concrete witness `yuanSiu_iterated_quotient_witness` for $R_A \neq R_{\mathrm{diff}}$.
2. **Multi-factor arithmetic product intersection systems (`AlgebraicGeometry.Arakelov`)**: arbitrary-dimension $d \ge 1$ product intersection cones `arithProdCone d hd` on `Fin d → ℝ` (unconditionally satisfying `HasYuanSiu` for all $d \ge 1$), plus the $3$-parameter arithmetic product surface cone `projProductSurfaceCone` matching `projProductBundleFamily` on $\mathbb{P}^1_{\mathbb{Z}} \times \mathbb{P}^1_{\mathbb{Z}}$.
3. **Extended multi-divisor and scaled Siu inequalities (`ArithIntersectionCone`)**: finite-sum and bilateral-scaling consequences of `HasYuanSiu`.
4. **Optimality & strict-inequality witnesses in every dimension $d \ge 1$**: `yuanSiu_factor_optimal` proves that the constant $d$ in Yuan's inequality cannot be replaced by any $c < d$ in any arithmetic dimension $d \ge 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`arakelovVol_sub_ge_yuanSiu_of_divisor_bound`, `arakelovVol_sub_ge_yuanSiu_of_iterated_quotient`, `isArithmeticallyBig_sub_of_divisor_bound`, `yuanSiu_iterated_quotient_witness`, `arithProdInter`, `arithProdInter_apply`, `arithProdEffCone`, `mem_arithProdEffCone`, `arithProdCone`, `arithProdCone_inter`, `arithProdCone_nefCone`, `arithProdCone_effCone`, `arithProdCone_selfInter`, `arithProdCone_mul_mixedPair`, `arithProdCone_mixedPair`, `hasYuanSiu_arithProdCone`, `prod3Equiv`, `prod3Equiv_apply`, `prod3Equiv_symm_apply`, `projProductSurfaceInter`, `projProductSurfaceInter_apply`, `projProductSurfaceEffCone`, `mem_projProductSurfaceEffCone`, `projProductSurfaceCone`, `projProductSurfaceCone_inter`, `projProductSurfaceCone_nefCone`, `projProductSurfaceCone_effCone`, `projProductSurfaceCone_selfInter`, `projProductSurfaceCone_mixedPair`, `projProductSurfaceCone_arakelovVol`, `hasYuanSiu_projProductSurfaceCone`, `projProductSurfaceCone_eq_projProductBundleFamily`, `yuanSiu_sub_finset_sum`, `arakelovVol_sub_smul_ge_of_hasYuanSiu`, `selfInter_sub_mixedPair_le_arakelovVol_sub_smul`, `yuanSiu_factor_optimal`, `yuanSiu_strict_inequality_witness`, `yuanSiu_projProductSurface_witness`

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*


