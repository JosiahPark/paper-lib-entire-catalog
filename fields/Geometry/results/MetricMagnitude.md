# Metric Magnitude

Area `PaperLib.Geometry.MetricMagnitude` of DeepMind's PaperLib: 18 modules, 628 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Matrix Magnitude, Finite Subspace Metric, and Basic Metric Magnitude |
| `Compact` | 84 | Compact Metric Space Magnitude, the One-Point Property, and Meckes' Extension Theorem |
| `EuclideanL1` | 29 | $\ell_1$-Products, Finite Subsets of $\ell_1^d$, Trees, and Schoenberg's Criterion |
| `FiniteDimL1` | 10 | Finite-Dimensional $L_1$ Magnitude Bound and One-Point Property |
| `FormalJoin` | 36 | Formal Homogeneous Join Formulas, Complete Bipartite Graphs, and Forests |
| `FormalMagnitude` | 107 | Formal Similarity Matrices, Generalized Rational Functions, and Formal Metric Magnitude |
| `GromovHausdorff` | 8 | Gromov--Hausdorff Lower Semicontinuity of Metric Magnitude |
| `HeineBorel` | 14 | Heine–Borel Metric Spaces and Hyperbolic Tangent Bounds |
| `HomogeneousJoin` | 73 | Homogeneous Metric Spaces, Metric Joins, and Distance Generating Functions |
| `LeinsterMeckesPillar` | 11 | Leinster–Meckes Finite-Dimensional $L_1$-Subspace Magnitude Theorem |
| `MeckesPillar` | 12 | Meckes and Bretagnolle–Dacunha-Castelle–Krivine $L_1$-Embedding Theorems |
| `NormedTractable` | 21 | Tractable Normed Spaces and Continuity of Magnitude on $\mathbb{R}$ |
| `PositiveDefinite` | 38 | Positive Definite Metric Spaces, Monotonicity of Magnitude, and $L_1$ Positivity |
| `RealLine` | 26 | Metric Magnitude on the Real Line, Closed Intervals, and Subspaces |
| `SeparableEmbedding` | 2 | Separable $L_1([0, 1])$-Embeddability via Finite-Dimensional Subspaces |
| `SphericalEmbedding` | 2 | Spherical $L_1$-Representation of Positive-Semidefinite Norms (Lévy–Bolker) |
| `Tractable` | 38 | Tractable Metric Spaces and Continuity of Magnitude |
| `Ultrametric` | 29 | Nonnegative Weightings and Leinster's Ultrametric Magnitude Theorem |

### Matrix Magnitude, Finite Subspace Metric, and Basic Metric Magnitude

`PaperLib.Geometry.MetricMagnitude.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/Basic.lean) · 88 public theorems · 20 definitions · 1,001 lines

Flags: 3 formalization caveats

Foundational theory of matrix magnitude and finite metric-space magnitude on canonical Mathlib and `MagnitudeHomology` types: matrix weightings/coweightings and `Matrix.magnitude` (sum invariance, symmetric, invertible, positive definite, empty); Hausdorff metric on `Metric.NonemptyFinset M`; scale-`t` metric magnitude `Metric.finiteMagAt`, `Metric.finiteMag`, empty/singleton/pair formulas, isometry invariance, and `Metric.ScaledProd`; the explicit $\tanh$ formula and $t \to 0^+$ limit $1$ on finite subsets of $\mathbb{R}$; and concrete positive/negative witnesses.

**Main declarations**

- `Matrix.IsWeighting`, `Matrix.IsCoweighting`, `Matrix.HasMagnitude`, `Matrix.magnitude`, `Matrix.IsWeighting.sum_eq_sum_of_isCoweighting`, `Matrix.IsWeighting.magnitude_eq_sum`, `Matrix.IsSymm.hasMagnitude_iff_exists_isWeighting`, `Matrix.hasMagnitude_of_isUnit`, `Matrix.magnitude_eq_sum_adjugate_div_det`, `Matrix.continuousOn_magnitude_isUnit`, `Matrix.PosDef.hasMagnitude`, `Matrix.PosDef.magnitude_eq_sum_inv`, `Matrix.posDef_of_isEmpty`, `Matrix.magnitude_of_isEmpty`.
- `Metric.NonemptyFinset`, `Metric.NonemptyFinset.toNonemptyCompacts`, `Metric.instMetricSpaceNonemptyFinset`, `Metric.isometry_toNonemptyCompacts`, `Metric.denseRange_toNonemptyCompacts`.
- `Metric.HasMetricMagAt`, `Metric.finiteMagAt`, `Metric.HasMetricMag`, `Metric.finiteMag`, `Metric.finiteMag_empty`, `Metric.finiteMag_singleton`, `Metric.finiteMag_pair`, `Isometry.finiteMagAt_map`, `Metric.ScaledProd`, `Metric.finiteMag_scaledProd_slice`.
- `Metric.hasMetricMagAt_image_strictMono_real`, `Metric.finiteMagAt_image_strictMono_real`, `Metric.finiteMag_image_strictMono_real`, `Metric.tendsto_finiteMagAt_image_strictMono_real_nhdsGT_zero`.
- `Metric.finiteMag_zero_one_two`, `Matrix.notCoweightableTwoByTwo`.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Hepworth & Willerton 2017](https://doi.org/10.4310/hha.2017.v19.n2.a3), *Categorifying the magnitude of a graph*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Compact Metric Space Magnitude, the One-Point Property, and Meckes' Extension Theorem

`PaperLib.Geometry.MetricMagnitude.Compact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/Compact.lean) · 84 public theorems · 9 definitions · 983 lines

Flags: 2 formalization caveats

This module defines the magnitude of arbitrary (in particular compact) subsets of a pseudo-metric space via the supremum over finite subsets, establishes the guarded real-valued and extended-real APIs (finiteness, monotonicity, isometric invariance, and normed-space scaling), formalizes the one-point property and its equivalence with `MagnitudeHomology.HasSmallScaleMagnitudeLimit` on finite spaces, and proves Meckes' continuous-extension coincidence theorem in Lean with standard axioms.

**Main declarations**

- `Metric.hasMetricMagAt_of_isPosDefAt`, `Metric.finiteMagAt_mono_of_isPosDefAt`, `Metric.finiteMagAt_nonneg_of_isPosDefAt`, `Metric.one_le_finiteMagAt_of_isPosDefAt`: positive-definiteness bridges for `Metric.finiteMagAt` and `Metric.finiteMag`.
- `Metric.compactMagnitudeAt`, `Metric.compactMagnitude`, `Metric.HasFiniteMagAt`, `Metric.HasFiniteMag`, `Metric.compactMagAt`, `Metric.compactMag`: extended-real and guarded real magnitude of subsets, with bridge lemmas `Metric.compactMagnitudeAt_eq_of_hasFiniteMagAt`, `Metric.hasFiniteMagAt_iff_compactMagnitudeAt_lt_top`, empty/singleton/finset formulas (`Metric.compactMagAt_empty`, `Metric.compactMagAt_singleton`, `Metric.compactMagAt_finset`), lower bound `Metric.one_le_compactMagAt`, monotonicity (`Metric.hasFiniteMagAt_mono`, `Metric.compactMagAt_mono`), isometric invariance (`Isometry.hasFiniteMagAt_image`, `Isometry.compactMagAt_image`), and normed-space scaling (`Metric.hasFiniteMag_smul_iff`, `Metric.compactMag_smul`).
- `Metric.HasOnePointProperty`: the one-point property for subsets of a pseudo-metric space, with `Metric.hasOnePointProperty_finset_iff_hasSmallScaleMagnitudeLimit`, `Isometry.hasOnePointProperty_image_iff`, `Metric.hasOnePointProperty_smul_iff`, `Metric.hasOnePointProperty_mono`, `Metric.hasOnePointProperty_image_strictMono_real`, and `Metric.hasOnePointProperty_finset_real`.
- `Metric.hasFiniteMagAt_and_eq_compactMagAt_of_continuousAt`, `Metric.hasFiniteMag_and_eq_compactMag_of_continuousAt`, `Metric.forall_hasFiniteMag_and_eq_compactMag_of_continuous`: Meckes' continuous-extension coincidence theorem on `TopologicalSpace.NonemptyCompacts M`.
- `Metric.compactMag_zero_one_two`, `Metric.hasFiniteMagAt_Icc_zero_one`, `Metric.hasOnePointProperty_Icc_zero_one`, `Metric.not_hasFiniteMag_univ_real`, `Metric.compactMagnitude_univ_real`: finite, infinite-compact, and infinite-magnitude witnesses.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Meckes 2014](https://doi.org/10.1007/s11118-014-9444-3), *Magnitude, Diversity, Capacities, and Dimensions of Metric Spaces*; [Gimperlein & Goffeng 2021](https://doi.org/10.1353/ajm.2021.0023), *On the magnitude function of domains in Euclidean space*


### $\ell_1$-Products, Finite Subsets of $\ell_1^d$, Trees, and Schoenberg's Criterion

`PaperLib.Geometry.MetricMagnitude.EuclideanL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/EuclideanL1.lean) · 29 public theorems · 8 definitions · 1,089 lines

This module develops foundational results connecting $\ell_1$-metrics, Euclidean embeddability, and the small-scale magnitude limit (the one-point property) under standard Lean axioms:

1. **$\ell_1$-products and $\ell_1$-powers (`Metric.L1Prod`, `Metric.L1Pow`)**: multiplicativity of Leinster's similarity matrix, weightings, invertibility, metric magnitude `Metric.metricMagnitude_l1Prod`, and small-scale magnitude limits `Metric.hasSmallScaleMagnitudeLimit_l1Prod`, `Metric.hasSmallScaleMagnitudeLimit_l1Pow`.
2. **One-point property for finite subsets of $\ell_1^d$**: `Metric.hasOnePointProperty_finset_piLp_one` and `Metric.hasSmallScaleMagnitudeLimit_one_of_isometry_piLp_one`, proved via coordinate boxes and $\ell_1$-product multiplicativity from the 1-dimensional $\tanh$ theorem.
3. **Spaces with at most 4 points**: Meckes' 4-point $\ell_1^2$-embedding theorem `Metric.exists_isometry_piLp_one_fin_two_of_card_le_four` and the corollary `Metric.hasSmallScaleMagnitudeLimit_one_of_card_le_four`.
4. **Finite trees**: isometric embedding of every finite tree into $\ell_1^n$ (`Metric.exists_isometry_withGraphDist_piLp_one_of_isTree`) via edge-bridge cuts and the one-point property `Metric.hasSmallScaleMagnitudeLimit_one_of_isTree`.
5. **Schoenberg's Euclidean embedding criterion (1935, Theorem 1)**: `Metric.schoenberg_euclidean_embedding_iff`, characterizing finite metric spaces that embed isometrically into `EuclideanSpace ℝ (Fin d)` by conditional negative definiteness of `dist²`, with positive (`MagnitudeHomology.TwoPointInt`) and separating negative (`SimpleGraph.starGraph` on `Fin 4`, $K_{1, 3}$) witnesses.

**Main declarations**

- `Metric.L1Prod`, `Metric.L1Prod.toProdEquiv`, `Metric.L1Prod.dist_eq`, `Metric.similarityMatrix_l1Prod`, `Metric.isWeightingVector_l1Prod`, `Metric.isUnit_similarityMatrix_l1Prod`, `Metric.metricMagnitude_l1Prod`, `Metric.hasSmallScaleMagnitudeLimit_l1Prod`.
- `Metric.L1Pow`, `Metric.L1Pow.toPiEquiv`, `Metric.L1Pow.dist_eq`, `Metric.L1Pow.succIsometryEquiv`, `Metric.hasSmallScaleMagnitudeLimit_l1Pow`.
- `Metric.hasSmallScaleMagnitudeLimit_finset_piLp_one`, `Metric.hasOnePointProperty_finset_piLp_one`, `Metric.hasSmallScaleMagnitudeLimit_one_of_isometry_piLp_one`.
- `Metric.exists_isometry_piLp_one_fin_two_of_card_le_four`, `Metric.hasSmallScaleMagnitudeLimit_one_of_card_le_four`.
- `Metric.exists_isometry_withGraphDist_piLp_one_of_isTree`, `Metric.hasSmallScaleMagnitudeLimit_one_of_isTree`.
- `Metric.schoenberg_euclidean_embedding_iff`, `Metric.exists_isometry_euclideanSpace_twoPointInt`, `Metric.isConditionallyNegDef_dist_sq_twoPointInt`, `Metric.not_isConditionallyNegDef_dist_sq_starGraph_fin_four`, `Metric.not_exists_isometry_euclideanSpace_starGraph_fin_four`, `Metric.exists_isometry_piLp_one_fin_three_starGraph_fin_four`, `Metric.hasSmallScaleMagnitudeLimit_starGraph_fin_four`.

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Schoenberg 1935](https://doi.org/10.2307/1968654), *Remarks to Maurice Frechet's Article ``Sur La Definition Axiomatique D'Une Classe D'Espace Distances Vectoriellement Applicable Sur L'Espace De Hilbert*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Hepworth & Willerton 2017](https://doi.org/10.4310/hha.2017.v19.n2.a3), *Categorifying the magnitude of a graph*


### Finite-Dimensional $L_1$ Magnitude Bound and One-Point Property

`PaperLib.Geometry.MetricMagnitude.FiniteDimL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/FiniteDimL1.lean) · 10 public theorems · 0 definitions · 974 lines

This module proves unconditionally (under standard Lean axioms) that every compact subset of a finite-dimensional real linear subspace of $L_1(\Omega, \mu)$ has finite magnitude at every nonnegative scale and (when nonempty) satisfies the one-point property (Leinster--Meckes 2023, Theorem 3.1).

**Main declarations**

- `Metric.matrix_magnitude_nonneg_of_posDef`, `Metric.matrix_magnitude_le_of_submatrix_le`, `Metric.matrix_magnitude_le_of_posDef_le`, `Metric.matrix_magnitude_submatrix_le`, `Metric.matrix_magnitude_kronecker`, `Metric.matrix_magnitude_hadamard_le_mul`: matrix magnitude comparison and submultiplicativity for positive definite real matrices.
- `Metric.matrix_magnitude_weighted_l1_le_prod`, `Metric.matrix_magnitude_weighted_l1_le_exp`: product and exponential upper bounds for positive definite weighted $\ell_1$ similarity matrices.
- `Metric.exists_const_finiteMagAt_le_exp_of_isCompact_finiteDim_lp_one`: uniform exponential bound $\mathrm{mag}_t(F) \le \exp(t C / 2)$ for finite subsets of a compact subset of a finite-dimensional subspace of $L_1(\Omega, \mu)$.
- `Metric.hasFiniteMagAt_and_onePointProperty_finiteDim_lp_one`: every compact subset of a finite-dimensional subspace $W \le L_1(\Omega, \mu)$ has finite magnitude at every scale $t \ge 0$ and (when nonempty) satisfies the one-point property.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Meckes 2014](https://doi.org/10.1007/s11118-014-9444-3), *Magnitude, Diversity, Capacities, and Dimensions of Metric Spaces*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*


### Formal Homogeneous Join Formulas, Complete Bipartite Graphs, and Forests

`PaperLib.Geometry.MetricMagnitude.FormalJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/FormalJoin.lean) · 36 public theorems · 8 definitions · 1,384 lines

Flags: 3 formalization caveats

This module develops the formal generating-function and rational-function (`GenRat`) theory of magnitude for finite homogeneous metric spaces, metric joins, complete bipartite graphs $K_{m, n}$, and finite acyclic graphs (forests and trees), together with the corresponding small-scale magnitude limits:

1. **Formal normalized distance generating function (`Metric.formalAvgDistGenFun`)**: $N_X^{\mathrm{form}}(q) = |X|^{-1} \sum_{x' \in X} q^{d(x_0, x')}$ in `GenRat`, basepoint independence on homogeneous spaces (`Metric.formalAvgDistGenFun_eq_of_isHomogeneous`), universal scale definition (`Metric.formalAvgDistGenFun_isDefinedAt`), recovery of `Metric.avgDistGenFun` (`Metric.evalGenRat_formalAvgDistGenFun`), nonvanishing on finite metric spaces (`Metric.formalAvgDistGenFun_ne_zero`), and explicit evaluation on `Metric.EquidistantSpace` (`Metric.formalAvgDistGenFun_equidistantSpace`).
2. **Formal Speyer formula**: constant formal weighting `Metric.isFormalWeighting_homogeneous` and `Metric.formalMag_of_isHomogeneous` ($\mathrm{Mag}(X) = N_X^{\mathrm{form}}(q)^{-1}$).
3. **Formal magnitude of the join of two homogeneous spaces**: nonvanishing of the $2 \times 2$ block determinant `Metric.formalAvgDistGenFun_mul_sub_sq_ne_zero`, explicit partwise weighting `Metric.formalMetricJoinWeighting`, `Metric.isFormalWeighting_metricJoin`, and `Metric.formalMag_metricJoin`.
4. **Complete bipartite graphs $K_{m, n}$**: closed-form formal magnitude `Metric.formalMag_completeBipartiteGraph` via the isometric equivalence $X_2^m * X_2^n \simeq_i K_{m, n}$, and `Metric.hasSmallScaleMagnitudeLimit_one_completeBipartiteGraph` (handling both $(m - 1)(n - 1) \neq 1$ and $K_{2, 2}$).
5. **Finite forests and trees (extended-metric formal magnitude)**: extended-metric formal similarity matrix `Metric.graphFormalSimilarityMatrix`, real extended-metric similarity matrix `Metric.graphSimilarityMatrix` and magnitude `Metric.graphMagnitude`, Leinster's explicit forest weighting `Metric.forestFormalWeighting`, `Metric.isFormalWeighting_forest`, `Metric.graphFormalMag_of_isAcyclic`, small-scale connected-component limit `Metric.tendsto_graphMagnitude_of_isAcyclic`, and tree corollaries `Metric.formalMag_of_isTree` and `Metric.hasSmallScaleMagnitudeLimit_one_of_isTree_via_formalMag`.

**Main declarations**

- `Metric.formalAvgDistGenFun`, `Metric.formalAvgDistGenFun_def`, `Metric.formalAvgDistGenFun_eq_of_isHomogeneous`, `Metric.formalAvgDistGenFun_isDefinedAt`, `Metric.evalGenRat_formalAvgDistGenFun`, `Metric.formalAvgDistGenFun_ne_zero`, `Metric.formalAvgDistGenFun_equidistantSpace`.
- `Metric.isFormalWeighting_homogeneous`, `Metric.formalMag_of_isHomogeneous`.
- `Metric.formalAvgDistGenFun_mul_sub_sq_ne_zero`, `Metric.formalMetricJoinWeighting`, `Metric.formalMetricJoinWeighting_def`, `Metric.formalMetricJoinWeighting_inl`, `Metric.formalMetricJoinWeighting_inr`, `Metric.isFormalWeighting_metricJoin`, `Metric.formalMag_metricJoin`.
- `Metric.instDecidableEqWithGraphDistFromVert`, `Metric.instFintypeWithGraphDistFromVert`, `Metric.instNonemptyWithGraphDistFromVert`, `Metric.formalMag_completeBipartiteGraph`, `Metric.hasSmallScaleMagnitudeLimit_one_completeBipartiteGraph`.
- `Metric.graphFormalSimilarityMatrix`, `Metric.graphFormalSimilarityMatrix_def`, `Metric.graphFormalSimilarityMatrix_apply`, `Metric.genPolyConstTerm_det_graphFormalSimilarityMatrix`, `Metric.det_graphFormalSimilarityMatrix_ne_zero`, `Metric.isUnit_graphFormalSimilarityMatrix_genRat`, `Metric.graphFormalMag`, `Metric.graphFormalMag_def`, `Metric.graphFormalMag_eq_formalMag`, `Metric.graphSimilarityMatrix`, `Metric.graphSimilarityMatrix_def`, `Metric.graphSimilarityMatrix_apply`, `Metric.graphMagnitude`, `Metric.graphMagnitude_def`, `Metric.forestFormalWeighting`, `Metric.forestFormalWeighting_def`, `Metric.isFormalWeighting_forest`, `Metric.graphFormalMag_of_isAcyclic`, `Metric.tendsto_graphMagnitude_of_isAcyclic`, `Metric.formalMag_of_isTree`, `Metric.hasSmallScaleMagnitudeLimit_one_of_isTree_via_formalMag`.

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Hepworth & Willerton 2017](https://doi.org/10.4310/hha.2017.v19.n2.a3), *Categorifying the magnitude of a graph*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Willerton 2009](https://doi.org/10.48550/arxiv.0910.5500), *Heuristic and computer calculations for the magnitude of metric spaces*


### Formal Similarity Matrices, Generalized Rational Functions, and Formal Metric Magnitude

`PaperLib.Geometry.MetricMagnitude.FormalMagnitude` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/FormalMagnitude.lean) · 107 public theorems · 11 definitions · 1,058 lines

Flags: 2 formalization caveats

This module develops Leinster's ring of generalized polynomials $\mathbb{Z}[q^{\mathbb{R}_{\ge 0}}]$ (`Metric.GenPoly`), its field of generalized rational functions $\mathbb{Q}(q^{\mathbb{R}})$ (`Metric.GenRat`), real scale evaluation at $q > 0$, isolated zeros of generalized exponential polynomials $t \mapsto f(\mathrm{e}^{-t})$, the formal similarity matrix $Z_X^{\mathrm{form}}(x, y) = q^{d(x, y)}$, formal weightings, formal magnitude $\mathrm{Mag}(X) \in \mathbb{Q}(q^{\mathbb{R}})$, and the bridge between formal magnitude and small-scale metric magnitude limits (`MagnitudeHomology.HasSmallScaleMagnitudeLimit`).

**Main declarations**

- `Metric.GenPoly`, `Metric.GenRat`, `Metric.genPolyMonomial`, `Metric.genRatMonomial`: generalized polynomial ring `AddMonoidAlgebra ℤ NNReal` (an integral domain of characteristic `0`), generalized rational function field `FractionRing GenPoly`, and formal monomials $q^r$ ($r \ge 0$).
- `Metric.evalGenPoly`, `Metric.genPolyConstTerm`: evaluation ring homomorphism $\mathbb{Z}[q^{\mathbb{R}_{\ge 0}}] \to \mathbb{R}$ at $q > 0$ sending $q^r \mapsto q^r$, and constant-term ring homomorphism $\mathbb{Z}[q^{\mathbb{R}_{\ge 0}}] \to \mathbb{Z}$ sending $f \mapsto f_0$.
- `Metric.analyticOnNhd_evalGenPoly_exp`, `Metric.tendsto_evalGenPoly_exp_atTop`, `Metric.exists_forall_ge_evalGenPoly_exp_ne_zero`, `Metric.finite_zeros_evalGenPoly_exp`, `Metric.finite_zeros_evalGenPoly_exp_nonneg`, `Metric.eventually_evalGenPoly_exp_ne_zero_nhdsGT_zero`: real analyticity, large-scale limit, and finiteness of real zeros of $t \mapsto f(\mathrm{e}^{-t})$.
- `Metric.GenRat.IsDefinedAt`, `Metric.evalGenRat`, `Metric.evalGenRat_div`: domain of definition and representation-independent evaluation of generalized rational functions at $q > 0$, with ring and division homomorphism laws on defined elements.
- `Metric.formalSimilarityMatrix`, `Metric.genPolyConstTerm_det_formalSimilarityMatrix`, `Metric.det_formalSimilarityMatrix_ne_zero`, `Metric.isUnit_formalSimilarityMatrix_genRat`, `Metric.IsFormalWeighting`, `Metric.formalMag`, `Metric.existsUnique_isFormalWeighting`, `Metric.formalMag_eq_sum_of_isFormalWeighting`, `Metric.formalMag_eq_sum_adjugate_div_det`: formal similarity matrix $Z_X^{\mathrm{form}}$, unit constant term of its determinant on finite metric spaces, unique formal weightings, and formal magnitude $\mathrm{Mag}(X)$.
- `Metric.isUnit_similarityMatrix_iff_evalGenPoly_det_ne_zero`, `Metric.evalGenRat_formalMag_eq_metricMagnitude`, `Metric.finite_not_isUnit_similarityMatrix_exp_nonneg`, `Metric.eventually_isUnit_similarityMatrix_exp_atTop`, `Metric.eventually_isUnit_similarityMatrix_exp_nhdsGT_zero`, `Metric.hasSmallScaleMagnitudeLimit_iff_tendsto_evalGenRat_formalMag`, `Metric.hasSmallScaleMagnitudeLimit_of_tendsto_nhdsNE_one`: recovery of real metric magnitude $\mathrm{Mag}(X; \mathrm{e}^{-t})$ from $\mathrm{Mag}(X)$, finiteness of singular scales, and characterization of small-scale magnitude limits via $q \to 1^-$ and $q \to 1$.
- `Metric.formalMag_congr_isometryEquiv`, `Metric.formalMag_of_isEmpty`, `Metric.formalMag_unique`, `Metric.formalMag_singleton`, `Metric.formalMag_twoPointInt`, `Metric.formalMag_twoPointInt_ne_one`: isometry invariance, empty and singleton evaluations, and explicit two-point formal magnitude $\mathrm{Mag}(\{0, 1\}) = \frac{2}{1 + q}$.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Hepworth & Willerton 2017](https://doi.org/10.4310/hha.2017.v19.n2.a3), *Categorifying the magnitude of a graph*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Willerton 2009](https://doi.org/10.48550/arxiv.0910.5500), *Heuristic and computer calculations for the magnitude of metric spaces*


### Gromov--Hausdorff Lower Semicontinuity of Metric Magnitude

`PaperLib.Geometry.MetricMagnitude.GromovHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/GromovHausdorff.lean) · 8 public theorems · 1 definitions · 735 lines

This module proves Meckes' Gromov--Hausdorff lower semicontinuity theorem for the compact metric magnitude of positive definite metric spaces under standard Lean axioms, together with its Hausdorff-distance specialization for subsets and concrete positive and sharpness witnesses.

**Main declarations**

- `Metric.eventually_posDef_of_tendsto_isHermitian`: symmetric matrix perturbations near a positive definite real matrix remain positive definite.
- `Metric.exists_finiteMagAt_sub_lt_of_ghDist_lt`: finite-subset magnitude approximation under small Gromov--Hausdorff perturbations of a compact space that is positive definite at scale `t`.
- `Metric.compactMagnitudeAt_le_liminf_of_ghDist_tendsto`, `Metric.compactMagnitude_le_liminf_of_ghDist_tendsto`: lower semicontinuity of `Metric.compactMagnitudeAt` and `Metric.compactMagnitude` under Gromov--Hausdorff convergence (Meckes 2013, Theorem 2.6).
- `Metric.compactMagnitudeAt_le_liminf_of_hausdorffDist_tendsto`, `Metric.compactMagnitude_le_liminf_of_hausdorffDist_tendsto`: Hausdorff-distance specialization for nonempty compact subsets converging inside a compact ambient space that is positive definite.
- `Metric.tendsto_ghDist_Icc`, `Metric.not_continuous_compactMagnitude_ghDist`: interval Gromov--Hausdorff convergence witness and discontinuity (failure of upper semicontinuity) via shrinking finite star configurations in $\ell_1$.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Meckes 2014](https://doi.org/10.1007/s11118-014-9444-3), *Magnitude, Diversity, Capacities, and Dimensions of Metric Spaces*


### Heine–Borel Metric Spaces and Hyperbolic Tangent Bounds

`PaperLib.Geometry.MetricMagnitude.HeineBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/HeineBorel.lean) · 14 public theorems · 0 definitions · 265 lines

This module collects the foundational Heine–Borel (`ProperSpace`) properties of metric spaces and their hyperspaces of nonempty compact subsets, together with the elementary hyperbolic tangent inequalities needed for metric magnitude on `ℝ`.

**Main declarations**

- `Metric.properSpace_iff_isCompact_of_isClosed_isBounded` — a pseudometric space is proper if and only if every closed bounded subset is compact.
- `Metric.completeSpace_of_properSpace` — every proper pseudometric space is complete.
- `Metric.existsUnique_continuous_extension_of_dense` — a real-valued map on a dense subset `D` of a proper metric space admits a unique continuous extension to the whole space if and only if its restriction to every bounded subset of `D` is uniformly continuous.
- `Metric.mem_cthickening_iff_infDist_le` and `Metric.setOf_infDist_le_eq_cthickening` — characterization of closed thickenings `Metric.cthickening r K` of radius `r ≥ 0` in terms of `Metric.infDist`.
- `Metric.isCompact_cthickening` — every closed thickening of a nonempty compact set in a proper pseudometric space is compact.
- `Metric.subset_cthickening_of_hausdorffDist_le`, `Metric.hausdorffDist_le_of_subset_cthickening`, `TopologicalSpace.NonemptyCompacts.subset_cthickening_of_dist_le`, and `TopologicalSpace.NonemptyCompacts.dist_le_of_subset_cthickening` — comparison between the Hausdorff distance and inclusion into closed thickenings.
- `TopologicalSpace.NonemptyCompacts.instProperSpaceNonemptyCompacts` — the hyperspace of nonempty compact subsets of a proper metric space, equipped with the Hausdorff metric, is proper.
- `Real.tanh_div_ge_one_sub_tanh_sq`, `Real.tanh_add_le`, `Real.one_sub_tanh_sq_le_secant`, and `Real.tanh_sq_le_tanh` — monotonicity, subadditivity, and secant-tangent inequalities for `Real.tanh`.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*


### Homogeneous Metric Spaces, Metric Joins, and Distance Generating Functions

`PaperLib.Geometry.MetricMagnitude.HomogeneousJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/HomogeneousJoin.lean) · 73 public theorems · 13 definitions · 1,188 lines

Flags: 1 formalization caveat

This module develops the metric-magnitude theory of homogeneous metric spaces, metric joins of spaces of diameter at most $2$, equidistant finite metric spaces $X_r^n$, and the normalized distance generating function $N_X(q) = |X|^{-1} \sum_{x' \in X} q^{d(x, x')}$:

1. **Homogeneous metric spaces (`Metric.IsHomogeneous`)**: transitivity of self-isometries `X ≃ᵢ X`, invariance of radial distance sums `Metric.IsHomogeneous.sum_eq`, isometric functoriality `Metric.graphIsoIsometryEquiv` and `Metric.IsHomogeneous.of_isVertexTransitive` for connected vertex-transitive simple graphs (`Metric.isVertexTransitive_completeGraph`, `Metric.isVertexTransitive_cycleGraph`, `Metric.isVertexTransitive_mulCayley`), and the non-homogeneous three-point witness `Metric.not_isHomogeneous_zero_one_three`.
2. **Metric join of diameter-at-most-two spaces (`Metric.MetricJoin`)**: disjoint-union wrapper avoiding diamonds with `Sum`, explicit `Metric.metricSpaceMetricJoin` and `[Fact ...]` instance `Metric.instMetricSpaceMetricJoin`, `@[simp, grind =]` distance evaluations across all four summand combinations, diameter-two permanence `Metric.MetricJoin.dist_le_two`, and isometric inclusions `Metric.MetricJoin.isometry_inl`, `Metric.MetricJoin.isometry_inr`.
3. **Equidistant metric spaces (`Metric.EquidistantSpace`)**: the $n$-point space $X_r^n$ with pairwise distance $r > 0$, homogeneity `Metric.isHomogeneous_equidistantSpace`, diameter bound `Metric.dist_le_two_equidistantSpace`, and the explicit isometric equivalence `Metric.metricJoinEquidistantTwoIsoCompleteBipartite` identifying $X_2^m * X_2^n \simeq_i K_{m, n}$.
4. **Normalized distance generating function, Lagrange's identity, Speyer's formula, and the homogeneous join magnitude formula**: `Metric.avgDistGenFun`, first and second derivatives on $(0, \infty)$ and at $q = 1$, `Metric.lagrange_identity`, `Metric.avgDistGenFun_lagrange_eq`, strict positivity `Metric.avgDistGenFun_lagrange_pos` for $|X| > 1$, Speyer's real-scale weighting and magnitude formulas (`Metric.isWeightingVector_homogeneous`, `Metric.metricMagnitude_of_isHomogeneous`, `Metric.hasSmallScaleMagnitudeLimit_one_of_isHomogeneous`), and the homogeneous join weighting and magnitude formulas (`Metric.metricJoinWeighting`, `Metric.isWeightingVector_metricJoin`, `Metric.metricMagnitude_metricJoin_eq`).

**Main declarations**

- `Metric.IsHomogeneous`, `Metric.isHomogeneous_def`, `Metric.isHomogeneous_iff`, `Metric.IsHomogeneous.of_isometryEquiv`, `Metric.IsHomogeneous.iff_of_isometryEquiv`, `Metric.IsHomogeneous.sum_eq`.
- `Metric.graphIsoIsometryEquiv`, `Metric.IsHomogeneous.of_isVertexTransitive`, `Metric.isVertexTransitive_completeGraph`, `Metric.isVertexTransitive_cycleGraph`, `Metric.connected_cycleGraph`, `Metric.isVertexTransitive_mulCayley`, `Metric.isHomogeneous_completeGraph`, `Metric.isHomogeneous_cycleGraph`, `Metric.isHomogeneous_mulCayley`, `Metric.not_isHomogeneous_zero_one_three`.
- `Metric.MetricJoin`, `Metric.MetricJoin.inl`, `Metric.MetricJoin.inr`, `Metric.MetricJoin.toSumEquiv`, `Metric.card_metricJoin`, `Metric.metricSpaceMetricJoin`, `Metric.instMetricSpaceMetricJoin`, `Metric.MetricJoin.dist_inl_inl`, `Metric.MetricJoin.dist_inr_inr`, `Metric.MetricJoin.dist_inl_inr`, `Metric.MetricJoin.dist_inr_inl`, `Metric.MetricJoin.dist_le_two`, `Metric.MetricJoin.isometry_inl`, `Metric.MetricJoin.isometry_inr`.
- `Metric.EquidistantSpace`, `Metric.card_equidistantSpace`, `Metric.metricSpaceEquidistantSpace`, `Metric.instMetricSpaceEquidistantSpace`, `Metric.dist_equidistantSpace`, `Metric.isHomogeneous_equidistantSpace`, `Metric.dist_le_two_equidistantSpace`, `Metric.connected_completeBipartiteGraph`, `Metric.metricJoinEquidistantTwoIsoCompleteBipartite`.
- `Metric.avgDistGenFun`, `Metric.avgDistGenFun_def`, `Metric.avgDistGenFun_eq_of_isHomogeneous`, `Metric.avgDistGenFun_one`, `Metric.avgDistGenFun_pos`, `Metric.avgDistGenFun_equidistantSpace`, `Metric.hasDerivAt_avgDistGenFun`, `Metric.deriv_avgDistGenFun`, `Metric.hasDerivAt_deriv_avgDistGenFun`, `Metric.deriv_avgDistGenFun_one`, `Metric.deriv_deriv_avgDistGenFun_one`.
- `Metric.lagrange_identity`, `Metric.lagrange_identity_offDiag`, `Metric.avgDistGenFun_lagrange_eq`, `Metric.avgDistGenFun_lagrange_pos`, `Metric.avgDistGenFun_lagrange_eq_zero_of_subsingleton`.
- `Metric.isWeightingVector_homogeneous`, `Metric.avgDistGenFun_ne_zero_of_isUnit`, `Metric.metricMagnitude_of_isHomogeneous`, `Metric.magnitude_similarityMatrix_of_isHomogeneous`, `Metric.hasSmallScaleMagnitudeLimit_one_of_isHomogeneous`, `Metric.smallScaleMagnitudeLimit_eq_one_of_isHomogeneous`.
- `Metric.metricJoinWeighting`, `Metric.isWeightingVector_metricJoin`, `Metric.avgDistGenFun_mul_sub_sq_ne_zero_of_isUnit`, `Metric.metricMagnitude_metricJoin_eq`, `Metric.magnitude_similarityMatrix_metricJoin_eq`.

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Hepworth & Willerton 2017](https://doi.org/10.4310/hha.2017.v19.n2.a3), *Categorifying the magnitude of a graph*; [Willerton 2009](https://doi.org/10.48550/arxiv.0910.5500), *Heuristic and computer calculations for the magnitude of metric spaces*


### Leinster–Meckes Finite-Dimensional $L_1$-Subspace Magnitude Theorem

`PaperLib.Geometry.MetricMagnitude.LeinsterMeckesPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/LeinsterMeckesPillar.lean) · 11 public theorems · 3 definitions · 313 lines

This module proves unconditionally (under standard Lean axioms) the theorem of Leinster and Meckes on the finite magnitude and one-point property of compact subsets of finite-dimensional subspaces of $L_1([0, 1])$, deduced from the general measure-space theorem `Metric.hasFiniteMagAt_and_onePointProperty_finiteDim_lp_one` in `PaperLib.Geometry.MetricMagnitude.FiniteDimL1`, together with standard corollaries, base cases, and hypothesis-sharpness counterexamples.

**Main declarations**

- `Metric.leinsterMeckes_finiteDim_L1_compact_hasFiniteMag_and_onePointProperty`: unconditional theorem (Leinster–Meckes 2023, Theorem 3.1) stating that every compact subset of a finite-dimensional vector subspace of $L_1([0, 1])$ has finite magnitude and (when nonempty) satisfies the one-point property.
- `Metric.hasFiniteMag_of_subset_finiteDim_L1`, `Metric.hasOnePointProperty_of_subset_finiteDim_L1`: formulations for compact subsets of $L_1([0, 1])$ contained in a finite-dimensional subspace.
- `Metric.hasFiniteMag_of_linearIsometryEquiv_finiteDim_L1`, `Metric.hasOnePointProperty_of_linearIsometryEquiv_finiteDim_L1`, `Metric.hasFiniteMag_closedBall_of_linearIsometryEquiv_finiteDim_L1`: transfer along linear isometric equivalences onto finite-dimensional subspaces of $L_1([0, 1])$, including closed balls.
- `Metric.hasFiniteMag_and_onePointProperty_singleton_L1`, `Metric.hasFiniteMag_and_onePointProperty_Icc_zero_one_embedding_L1`, `Metric.exists_linearIsometry_real_L1_hasFiniteMag_and_onePointProperty`: explicit base cases for singletons and $[0, 1]$-embeddings in $L_1([0, 1])$ (with explicit witness via `Metric.piLpOneToLpOneIcc`).
- `Metric.not_hasFiniteMag_range_linearIsometry_real_L1`, `Metric.not_isCompact_closedBall_lp_one_Icc`: sharpness counterexamples showing that neither compactness nor finite-dimensionality can be dropped.

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Meckes 2014](https://doi.org/10.1007/s11118-014-9444-3), *Magnitude, Diversity, Capacities, and Dimensions of Metric Spaces*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*


### Meckes and Bretagnolle–Dacunha-Castelle–Krivine $L_1$-Embedding Theorems

`PaperLib.Geometry.MetricMagnitude.MeckesPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/MeckesPillar.lean) · 12 public theorems · 2 definitions · 429 lines

This module proves under standard Lean axioms two classical theorems on isometric linear embeddings into $L_1([0, 1])$, together with their standard normed-space consequences, explicit elementary base cases, and hypothesis-sharpness counterexamples.

**Main declarations**

- `Metric.meckes_separable_posDef_normedSpace_linearIsometry_L1`: Meckes's $L_1$-embedding theorem (Meckes 2013, Corollary 3.5), stating that every separable positive definite real normed space embeds linearly isometrically into $L_1([0, 1])$.
- `Metric.bretagnolle_dacunhaCastelle_krivine_piLp_linearIsometry_L1`: the Bretagnolle–Dacunha-Castelle–Krivine theorem (1966; Meckes 2013, Corollary 3.5 / Example 3.6), stating that $\ell_p^N$ embeds linearly isometrically into $L_1([0, 1])$ for all $1 \le p \le 2$ and $N \in \mathbb{N}$.
- `Metric.isPosDef_iff_nonempty_linearIsometry_L1`: equivalence between positive definiteness and linear isometric embeddability into $L_1([0, 1])$ for separable real normed spaces.
- `Metric.isPosDef_piLp_of_one_le_of_le_two`, `Metric.isPosDefAt_piLp_of_one_le_of_le_two`: positive definiteness of $\ell_p^N$ for $1 \le p \le 2$.
- `Metric.exists_finiteDim_subspace_linearIsometryEquiv_L1_of_finiteDimensional_isPosDef`, `Metric.exists_finiteDim_subspace_linearIsometryEquiv_L1_of_isometry_L1`: existence of a finite-dimensional linear subspace $W \le L_1([0, 1])$ linearly isometric to any finite-dimensional real normed space that is positive definite or admits a (not necessarily linear) metric isometry into $L_1([0, 1])$.
- `Metric.nonempty_piLp_one_linearIsometry_L1`, `Metric.nonempty_real_linearIsometry_L1`: explicit base cases under standard Lean axioms for $p = 1$ and $V = \mathbb{R}$.
- `Metric.not_isPosDef_piLp_top_fin_four`, `Metric.not_exists_isometry_piLp_top_fin_four_L1`, `Metric.not_exists_injective_isometry_firstCoordIntPair_L1`: sharpness counterexamples under standard Lean axioms via the five-point $K_{3,2}$ configuration in $\ell_\infty^4$ and the non-separated pseudo-metric space `MagnitudeHomology.FirstCoordIntPair`.

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Tractable Normed Spaces and Continuity of Magnitude on $\mathbb{R}$

`PaperLib.Geometry.MetricMagnitude.NormedTractable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/NormedTractable.lean) · 21 public theorems · 2 definitions · 317 lines

This module proves under standard Lean axioms that $\mathbb{R}$, $[0, \infty)$, and $\mathbb{N} \subseteq \mathbb{R}$ are tractable, establishes Lipschitz continuity of finite and compact magnitude on every bounded subset of $\mathbb{R}$ and global continuity on $\mathbb{R}$, provides base cases ($\ell_1^1$) and sharpness counterexamples ($\ell_\infty^4$ and $L_1([0, 1])$), and derives the five-way characterization of tractable real normed spaces via linear isometric embeddings into $L_1([0, 1])$ together with singleton continuity of magnitude on every tractable real normed space.

**Main declarations**

- `Metric.isTractable_real`, `Metric.isTractable_Ici_zero`, `Metric.isTractable_natReal`: tractability of $\mathbb{R}$, $[0, \infty)$, and $\mathbb{N} \subseteq \mathbb{R}$.
- `Metric.lipschitzWith_finiteMag_bounded_real`, `Metric.lipschitzWith_compactMag_bounded_real`, `Metric.uniformContinuous_compactMag_Icc`, `Metric.uniformContinuous_finiteMag_closedBall_real`: Lipschitz and uniform continuity of magnitude on bounded subsets, closed intervals, and closed balls in $\mathbb{R}$.
- `Metric.continuous_compactMag_real`, `Metric.continuous_finiteMag_real`: global continuity of compact and finite magnitude on $\mathbb{R}$ (`thm:continuity_on_R`).
- `Metric.isTractable_piLp_one_fin_one`, `Metric.not_isTractable_piLp_top_fin_four`, `Metric.not_isTractable_lp_one_Icc`: base case and sharpness counterexamples.
- `Metric.tractable_normed_spaces_tfae`, `Metric.isTractable_iff_finiteDimensional_and_nonempty_linearIsometry_L1`, `Metric.isTractable_iff_exists_finiteDim_subspace_L1`: five-way characterization of tractable real normed spaces (`proposition:tractable-normed-spaces`).
- `Metric.isTractable_piLp`, `Metric.isTractable_submodule_L1`, `Metric.isTractable_closed_subspace_piLp`, `Metric.isTractable_closed_subspace_submodule_L1`: tractable normed examples (`corollary:tractable-examples`).
- `Metric.continuousAt_compactMag_singleton_of_isTractable_normedSpace`, `Metric.continuousAt_finiteMag_singleton_of_isTractable_normedSpace`: continuity of magnitude at every singleton in any tractable real normed space.

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*


### Positive Definite Metric Spaces, Monotonicity of Magnitude, and $L_1$ Positivity

`PaperLib.Geometry.MetricMagnitude.PositiveDefinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/PositiveDefinite.lean) · 38 public theorems · 6 definitions · 934 lines

This module develops Leinster--Meckes positive definiteness of pseudo-metric spaces at a real scale $t \in \mathbb{R}$ (`Metric.IsPosDefAt`) and at unit scale (`Metric.IsPosDef`), inclusion monotonicity of metric magnitude on positive definite spaces, and pure-proofs in Lean with standard axioms that $L_1(\mu)$, $\ell_1^N$, and $\mathbb{R}$ are positive definite.

**Main declarations**

- `Metric.IsPosDefAt`, `Metric.IsPosDef`: positive definiteness of all finite similarity matrices $Z_{\mathrm{e}^{-t}}$ (respectively $Z_{\mathrm{e}^{-1}}$), with injective-tuple characterizations, separation (`IsPosDefAt.eq_of_dist_eq_zero`), permanence under `Subtype`, injective `Isometry`, and `IsometricEquiv`, equivalence with `MagnitudeHomology.IsPositiveMetricSpace` on finite spaces, and scale invariance on real normed spaces (`Metric.isPosDef_iff_forall_pos_isPosDefAt`).
- `Metric.one_le_metricMagnitude_of_posDef`, `Metric.one_le_metricMagnitude_finset_of_isPosDefAt`, `Metric.metricMagnitude_mono_of_isPosDefAt`: inclusion-monotonicity of finite metric magnitude for positive definite spaces via Cauchy--Schwarz in the similarity-matrix inner product.
- `Metric.posDef_hypercube_similarityMatrix`: positive definiteness of product kernels $\prod_{s \in S} (c_s + (1 - c_s) \delta_{x_s, y_s})$ on finite hypercubes $S \to \mathrm{Bool}$.
- `Metric.isPosDefAt_lp_one`, `Metric.isPosDef_lp_one`: pure-proof under standard Lean axioms that `MeasureTheory.Lp ℝ 1 μ` is positive definite for every s-finite measure `μ`, via Fubini's theorem on the threshold-epigraph partition and pullback from a finite hypercube.
- `Metric.isPosDefAt_lp_one_Icc`, `Metric.isPosDef_lp_one_Icc`, `Metric.piLpOneToLpOneIcc`, `Metric.isPosDefAt_piLp_one`, `Metric.isPosDef_piLp_one`, `Metric.isPosDefAt_real`, `Metric.isPosDef_real`: specialization to $L_1([0, 1])$, explicit isometric linear embedding $\ell_1^N \hookrightarrow L_1([0, 1])$, and positive definiteness of $\ell_1^N$ and $\mathbb{R}$.
- `Metric.isPosDefAt_twoPointInt`, `Metric.isPosDef_twoPointInt`, `Metric.not_isPosDefAt_twoPointInt_of_nonpos`, `Metric.not_isPosDefAt_firstCoordIntPair`, `Metric.not_isPosDef_firstCoordIntPair`: positive, sharpness, and negative witnesses.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*


### Metric Magnitude on the Real Line, Closed Intervals, and Subspaces

`PaperLib.Geometry.MetricMagnitude.RealLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/RealLine.lean) · 26 public theorems · 0 definitions · 988 lines

This module develops the exact Leinster--Willerton compact magnitude formulas on `ℝ`, the thickening growth bound for finite subsets of `ℝ`, Lipschitz continuity of magnitude on bounded closed intervals, the failure of uniform continuity on `[0, ∞)` (and its isometric copies), and the uniform continuity and non-Lipschitzness of magnitude on `ℕ ⊆ ℝ`.

**Main declarations**

- `Metric.hasFiniteMag_Icc`, `Metric.compactMag_Icc`, `Metric.hasFiniteMag_of_isBounded_real`: exact Leinster--Willerton formula $\mathrm{Mag}([a, b]) = 1 + (b - a)/2$ and finiteness of magnitude for every bounded subset of `ℝ`.
- `Metric.finiteMag_union_of_max_le_min`, `Metric.hasFiniteMag_union_of_le`, `Metric.compactMag_union_of_le`, `Metric.hasFiniteMag_iUnion_Icc`, `Metric.compactMag_iUnion_Icc`: separated-union additivity on `ℝ` and the exact formula for finite unions of disjoint closed bounded intervals.
- `Metric.cthickening_finset_real_eq_biUnion`, `Metric.hasFiniteMag_cthickening_finset_real`, `Metric.compactMag_cthickening_finset_real_sub_le`: explicit description of closed thickenings of finite subsets of `ℝ` and the thickening magnitude growth bound.
- `Metric.uniformContinuous_compactMag_of_uniformContinuous_finiteMag`, `Metric.lipschitzWith_compactMag_of_lipschitzWith_finiteMag`, `Metric.lipschitzWith_finiteMag_Icc`, `Metric.lipschitzWith_compactMag_Icc`: extension of uniform continuity and Lipschitz bounds from nonempty finite subsets to nonempty compact subsets, and Lipschitz continuity with constant $1 + (b - a)/2$ on `[a, b]`.
- `Metric.not_uniformContinuous_compactMag_Ici_zero`, `Metric.not_uniformContinuous_finiteMag_Ici_zero`, `Metric.not_uniformContinuous_compactMag_of_isometry_Ici_zero`, `Metric.not_uniformContinuous_finiteMag_of_isometry_Ici_zero`: failure of uniform continuity of finite and compact magnitude on `[0, ∞)` and on any metric space containing an isometric copy of `[0, ∞)`.
- `Metric.two_mul_tanh_half_sub_tanh_one_pos`, `Metric.uniformContinuous_compactMag_natReal`, `Metric.uniformContinuous_finiteMag_natReal`, `Metric.not_lipschitzWith_finiteMag_natReal`, `Metric.not_exists_lipschitzWith_finiteMag_natReal`, `Metric.not_lipschitzWith_compactMag_natReal`, `Metric.not_exists_lipschitzWith_compactMag_natReal`: uniform continuity and non-Lipschitzness of magnitude on `ℕ ⊆ ℝ`.

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*


### Separable $L_1([0, 1])$-Embeddability via Finite-Dimensional Subspaces

`PaperLib.Geometry.MetricMagnitude.SeparableEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/SeparableEmbedding.lean) · 2 public theorems · 3 definitions · 544 lines

This module establishes two foundational theorems on linear isometric embeddings into $L_1([0, 1])$, proved under standard Lean axioms:

1. Every $L_1(\nu)$ space over a finite measure $\nu$ on a standard Borel space embeds linearly isometrically into $L_1([0, 1])$, obtained by rescaling to a probability measure, taking the atomless product with Lebesgue measure on the unit interval, and transporting back to $[0, 1]$ via the atomless standard-Borel isomorphism theorem.
2. **Local characterization of separable $L_1([0, 1])$-embeddability** (Lindenstrauss 1964; Bretagnolle, Dacunha-Castelle, and Krivine 1966): a separable real normed space $V$ embeds linearly isometrically into $L_1([0, 1])$ if and only if every finite-dimensional linear subspace of $V$ embeds linearly isometrically into $L_1([0, 1])$. The reverse implication pushes weighted Lebesgue densities on $[0, 1]$ forward to a compact product cube of coordinate intervals indexed by a countable dense additive subgroup of $V$, extracts a weak subsequential limit via Prokhorov compactness, and extends the resulting additive isometry from the dense subgroup to $V$.

**Main declarations**

- `MeasureTheory.Lp.nonempty_linearIsometry_Icc_of_standardBorel`: for every standard Borel space $\Omega$ and finite measure $\nu$ on $\Omega$, $L_1(\nu)$ admits a real-linear isometric embedding into $L_1([0, 1])$.
- `Metric.nonempty_linearIsometry_L1_iff_forall_finiteDimensional`: a separable real normed space $V$ embeds linearly isometrically into $L_1([0, 1])$ if and only if every finite-dimensional $\mathbb{R}$-linear subspace $W \le V$ embeds linearly isometrically into $L_1([0, 1])$.

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Lindenstrauss 1964](https://doi.org/10.1215/ijm/1256059571), *On the extension of operators with a finite-dimensional range*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*


### Spherical $L_1$-Representation of Positive-Semidefinite Norms (Lévy–Bolker)

`PaperLib.Geometry.MetricMagnitude.SphericalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/SphericalEmbedding.lean) · 2 public theorems · 3 definitions · 1,103 lines

This module proves under standard Lean axioms the finite-dimensional Lévy–Bolker spherical integral representation for positively $1$-homogeneous functions whose negative exponential kernel is positive semidefinite, together with its consequence that every finite-dimensional real normed space with positive-semidefinite kernel $(x, y) \mapsto \mathrm{e}^{-\|x - y\|}$ embeds linearly isometrically into $L_1([0, 1])$.

**Main declarations**

- `Metric.exists_sphere_measure_norm_eq_integral_abs_inner`: spherical $L_1$-representation of positively $1$-homogeneous functions on `EuclideanSpace ℝ (Fin d)` with positive-semidefinite exponential kernel.
- `Metric.nonempty_linearIsometry_L1_of_finiteDimensional_of_posSemidef_exp_neg_norm`: linear isometric embeddability into $L_1([0, 1])$ of any finite-dimensional real normed space whose kernel $(x, y) \mapsto \mathrm{e}^{-\|x - y\|}$ is positive semidefinite.

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Bolker 1969](https://doi.org/10.1090/s0002-9947-1969-0256265-x), *A class of convex bodies*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*


### Tractable Metric Spaces and Continuity of Magnitude

`PaperLib.Geometry.MetricMagnitude.Tractable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/Tractable.lean) · 38 public theorems · 2 definitions · 977 lines

This module introduces tractable metric spaces (`Metric.IsTractable`) — positive definite, Heine–Borel (`ProperSpace`) metric spaces in which every closed ball of positive radius has finite magnitude — and develops their permanence, compactness, neighborhood, singleton-continuity, and finite-vs-compact continuity theory.

**Main declarations**

- `Metric.IsTractable`, `Metric.isTractable_def`, `Metric.IsTractable.isPosDef`, `Metric.IsTractable.properSpace`, `Metric.IsTractable.hasFiniteMag_closedBall`, `Metric.IsTractable.completeSpace`, `Metric.IsTractable.hasFiniteMag_of_isBounded`, `Metric.IsTractable.hasFiniteMag_of_isCompact`, `Metric.IsTractable.compactMagnitude_lt_top_of_isCompact`, `Metric.IsTractable.hasFiniteMag_nonemptyCompacts`, `Metric.IsTractable.compactMag_le_of_subset`, `Isometry.isTractable_of_isClosed_range`, `IsometryEquiv.isTractable_iff`.
- `Metric.isTractable_of_finite`, `Metric.isTractable_subsingleton`, `Metric.not_isTractable_Ioo_zero_one`: finite/subsingleton base cases and non-tractable witness.
- `Metric.IsTractable.isClosed_of_subtype`, `Metric.IsTractable.subtype_iff_isClosed`: closedness characterization of tractable subspaces.
- `Metric.compact_tractable_tfae`, `Metric.isTractable_and_isBounded_univ_iff_compactSpace`, `Metric.isTractable_and_compactSpace_iff`, `Metric.isTractable_iff_of_compactSpace`: characterizations of compact tractable spaces.
- `Metric.exists_tractable_nhds_of_eventually_hasFiniteMag`, `Metric.exists_tractable_nhds_of_continuousAt_compactMag`, `Metric.exists_tractable_nhds_of_continuousAt_compactMagnitude`: existence of tractable neighborhoods in locally compact positive definite spaces.
- `Metric.IsTractable.continuousAt_compactMag_singleton_iff_finiteMag`, `Metric.onePointProperty_compact_of_continuousAt_singleton`, `Metric.onePointProperty_finset_of_continuousAt_singleton`, `Metric.onePointProperty_compact_iff_continuousAt_singleton_of_locallyConical`, `Metric.IsTractable.onePointProperty_compact_iff_continuousAt_singleton_normedSpace`, `Metric.IsTractable.onePointProperty_compact_tfae_normedSpace`, `Metric.convex_onePointProperty_compact_tfae_of_locallyConical`: singleton continuity of magnitude and the one-point property on tractable star-shaped, convex, and normed spaces.
- `Metric.IsTractable.properSpace_nonemptyCompacts`, `Metric.IsTractable.completeSpace_nonemptyCompacts`, `Metric.IsTractable.isCompletion_nonemptyCompacts`, `Metric.IsTractable.uniformContinuous_compactMag_iff_finiteMag`, `Metric.IsTractable.lipschitzWith_compactMag_iff_finiteMag`, `Metric.IsTractable.compactMag_continuous_tfae`, `Metric.IsTractable.continuous_finiteMag_of_continuous_compactMag`: completion, uniform/Lipschitz continuity, and global continuity equivalences between finite and compact magnitude.

**Sources**: [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Kališnik & Lešnik 2026](https://doi.org/10.1112/blms.70380), *Tractable metric spaces and magnitude continuity*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*


### Nonnegative Weightings and Leinster's Ultrametric Magnitude Theorem

`PaperLib.Geometry.MetricMagnitude.Ultrametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MetricMagnitude/Ultrametric.lean) · 29 public theorems · 8 definitions · 708 lines

This module develops nonnegative weightings for real square matrices (`Matrix.HasNonnegWeighting`) and finite subsets of pseudo-metric spaces (`Metric.HasNonnegWeightingAt`, `Metric.HasNonnegWeighting`), showing that symmetric nonnegative weightings guarantee `Matrix.HasMagnitude`, `Metric.HasMetricMag`, and magnitude $\ge 1$ on nonempty spaces, together with isometry invariance and finite-type `Finset.univ` conveniences. It then proves Leinster's Ultrametric Magnitude Theorem under standard Lean axioms: every finite ultrametric space $X$ admits a nonnegative unit-scale weighting, and when $X$ is nonempty, $1 \le \mathrm{Mag}(X) \le \exp(\mathrm{diam}(X))$.

**Main declarations**

- `Matrix.HasNonnegWeighting`, `Matrix.hasNonnegWeighting_def`, `Matrix.hasNonnegWeighting_iff`, `Matrix.IsSymm.hasMagnitude_of_hasNonnegWeighting`, `Matrix.hasNonnegWeighting_submatrix_equiv`, `Matrix.hasNonnegWeighting_of_isEmpty`.
- `Metric.HasNonnegWeightingAt`, `Metric.hasNonnegWeightingAt_def`, `Metric.hasNonnegWeightingAt_iff`, `Metric.hasNonnegWeightingAt_iff_exists_isWeightingVector`, `Metric.HasNonnegWeighting`, `Metric.hasNonnegWeighting_def`, `Metric.hasNonnegWeighting_iff_hasNonnegWeightingAt_one`, `Metric.hasNonnegWeighting_iff_exists_isWeightingVector`, `Metric.HasNonnegWeightingAt.hasMetricMagAt`, `Metric.HasNonnegWeighting.hasMetricMag`, `Metric.one_le_finiteMagAt_of_hasNonnegWeightingAt`, `Metric.one_le_finiteMag_of_hasNonnegWeighting`, `Isometry.hasNonnegWeightingAt_map`, `Isometry.hasNonnegWeighting_map`.
- `Metric.hasNonnegWeighting_univ_iff`, `Metric.finiteMag_univ_eq_sum`, `IsometryEquiv.hasNonnegWeighting_univ_iff`, `IsometryEquiv.finiteMag_univ_eq`.
- `Metric.hasNonnegWeighting_of_isUltrametricDist`, `Metric.one_le_finiteMag_univ_of_isUltrametricDist`, `Metric.finiteMag_univ_le_exp_diam_of_isUltrametricDist`, `Metric.hasNonnegWeighting_finset_of_isUltrametricDist`.
- `Matrix.notNonnegWeightableMatrix`, `Matrix.hasMagnitude_notNonnegWeightableMatrix`, `Matrix.not_hasNonnegWeighting_notNonnegWeightableMatrix`, `Metric.TwoPointUltrametric`, `Metric.hasNonnegWeighting_twoPointUltrametric`, `Metric.finiteMag_twoPointUltrametric_bounds`.

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Meckes 2012](https://doi.org/10.1007/s11117-012-0202-8), *Positive definite metric spaces*; [Willerton 2013](https://doi.org/10.1007/s10711-013-9831-8), *On the magnitude of spheres, surfaces and other homogeneous spaces*; [Willerton 2009](https://doi.org/10.48550/arxiv.0910.5500), *Heuristic and computer calculations for the magnitude of metric spaces*


