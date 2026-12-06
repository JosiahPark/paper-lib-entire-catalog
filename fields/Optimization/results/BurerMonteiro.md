# Burer Monteiro

Area `PaperLib.Optimization.BurerMonteiro` of DeepMind's PaperLib: 9 modules, 159 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConstantTangentSegment` | 13 | Embedded Submanifolds and Constant-Tangent Segments for Burer–Monteiro Factorizations |
| `DualSlackOptimality` | 11 | Dual-Slack Optimality Bounds and Rank-Deficient Global Optimality |
| `FactorizedSDP` | 33 | Primal-Dual Semidefinite Programs and Barvinok–Pataki Rank Bounds |
| `GenericRankDeficiency` | 16 | Generic Column Rank Deficiency of First-Order Critical Points |
| `GlobalOptimality` | 10 | Generic Global Optimality of Smooth Burer–Monteiro Semidefinite Programs |
| `MinimalIntersection` | 22 | Schur-Complement Block Criteria and Minimal Intersection for Burer–Monteiro SDPs |
| `RankOptimality` | 2 | Waldspurger–Waters Rank Optimality and Six-Dimensional Elliptope Realization |
| `RiemannianCriticality` | 31 | Riemannian Gradient, Dual Slack, Riemannian Hessian, and Criticality Conditions |
| `SubmanifoldRegularity` | 21 | Constraint Regularity, Tangent Spaces, and Normal Retraction on Burer–Monteiro Manifolds |

### Embedded Submanifolds and Constant-Tangent Segments for Burer–Monteiro Factorizations

`PaperLib.Optimization.BurerMonteiro.ConstantTangentSegment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/ConstantTangentSegment.lean) · 13 public theorems · 4 definitions · 734 lines

Smooth embedded submanifold structure of regular Burer–Monteiro search spaces and existence of constant-tangent segments on the fixed-rank semidefinite locus above the Barvinok–Pataki threshold `p * (p + 1) / 2 > |κ|`.

**Main declarations**

- `Optimization.frobeniusMatrixTopology`, `Optimization.bmManifold_isEmbeddedSubmanifold_of_card_le`, `Optimization.submanifoldTangentSubspace_bmManifold_eq`, `Optimization.bmManifold_isEmbeddedSubmanifold`, `Optimization.bmManifold_isEmbeddedSubmanifold_of_nonempty`.
- `Optimization.exists_fullColRank_factor_of_posSemidef`, `Optimization.sdpRankTangent`, `Optimization.exists_constant_tangent_segment_of_triangle_gt`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Waldspurger & Waters 2020](https://doi.org/10.1137/19m1255318), *Rank Optimality for the Burer-Monteiro Factorization*; [Pataki 1998](https://doi.org/10.1287/moor.23.2.339), *On the Rank of Extreme Matrices in Semidefinite Programs and the Multiplicity of Optimal Eigenvalues*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*


### Dual-Slack Optimality Bounds and Rank-Deficient Global Optimality

`PaperLib.Optimization.BurerMonteiro.DualSlackOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/DualSlackOptimality.lean) · 11 public theorems · 2 definitions · 640 lines

Flags: 2 formalization caveats

Maximal feasible trace, constant-trace Slater condition, quantitative dual-slack optimality gap bounds, curvature transfer under column rank deficiency, and global optimality of rank-deficient second-order critical points:

- `Optimization.sdpMaxTrace`, `Optimization.sdpOptVal`, and `Optimization.one_mem_range_sdpAdjoint_of_const_trace_slater`.
- `Optimization.sdp_optimality_gap_of_dualSlack` and `Optimization.sdp_optimality_gap_of_dualSlack_one_mem_range`.
- `Optimization.bmDualSlack_ge_of_colRankDeficient`, `Optimization.isGlobalMin_of_colRankDeficient_secondOrderCritical`, and `Optimization.isGlobalMin_of_card_gt_secondOrderCritical`.

**Main declarations**

- `Optimization.sdpMaxTrace`, `Optimization.sdpOptVal`, `Optimization.one_mem_range_sdpAdjoint_of_const_trace_slater`.
- `Optimization.sdp_optimality_gap_of_dualSlack`, `Optimization.sdp_optimality_gap_of_dualSlack_one_mem_range`.
- `Optimization.bmDualSlack_ge_of_colRankDeficient`, `Optimization.isGlobalMin_of_colRankDeficient_secondOrderCritical`, `Optimization.isGlobalMin_of_card_gt_secondOrderCritical`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Burer & Monteiro 2005](https://doi.org/10.1007/s10107-004-0564-1), *Local Minima and Convergence in Low-Rank Semidefinite Programming*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*


### Primal-Dual Semidefinite Programs and Barvinok–Pataki Rank Bounds

`PaperLib.Optimization.BurerMonteiro.FactorizedSDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/FactorizedSDP.lean) · 33 public theorems · 7 definitions · 723 lines

Equality-constrained semidefinite programs, Lagrangian weak duality, non-convex low-rank Burer–Monteiro factorizations $X = Y Y^\top$, and the Barvinok–Pataki extreme-point rank theorem:

- Primal linear map `Optimization.sdpLinearMap`, formal adjoint `Optimization.sdpAdjoint`, feasible sets `Optimization.sdpFeasible` and `Optimization.dualSDPFeasible`, and weak duality `Optimization.dual_le_primal_sdpObj`.
- Rank-restricted feasible set `Optimization.bmManifold` and objective `Optimization.bmObj`.
- Barvinok–Pataki extreme-point rank bound `Optimization.extremePoint_rank_triangle_le` ($r(r + 1) / 2 \le m$) and exact global equivalence `Optimization.exists_bm_global_min_eq_sdp_of_triangle_ge` when $m \le p(p + 1) / 2$.

**Main declarations**

- `Optimization.sdpLinearMap`, `Optimization.sdpAdjoint`, `Optimization.sdpFeasible`, `Optimization.sdpObj`, `Optimization.dualSDPFeasible`, `Optimization.dual_le_primal_sdpObj`.
- `Optimization.bmManifold`, `Optimization.bmObj`, `Optimization.isCompact_bmManifold_of_isCompact_sdpFeasible`.
- `Optimization.exists_extremePoint_isMinOn_sdpObj`, `Optimization.extremePoint_rank_triangle_le`, `Optimization.exists_bm_global_min_eq_sdp_of_triangle_ge`.

**Sources**: [Burer & Monteiro 2003](https://doi.org/10.1007/s10107-002-0352-8), *A nonlinear programming algorithm for solving semidefinite programs via low-rank factorization*; [Barvinok 1995](https://doi.org/10.1007/bf02574037), *Problems of distance geometry and convex properties of quadratic maps*; [Pataki 1998](https://doi.org/10.1287/moor.23.2.339), *On the Rank of Extreme Matrices in Semidefinite Programs and the Multiplicity of Optimal Eigenvalues*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*; [Blekherman, Parrilo & Thomas 2012](https://doi.org/10.1137/1.9781611972290), *Semidefinite Optimization and Convex Algebraic Geometry*


### Generic Column Rank Deficiency of First-Order Critical Points

`PaperLib.Optimization.BurerMonteiro.GenericRankDeficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/GenericRankDeficiency.lean) · 16 public theorems · 4 definitions · 617 lines

Symmetric matrix rank-block Schur factorization, Federer quantitative Sard dimension counting above the Barvinok–Pataki threshold $p(p + 1) / 2 > m$, and Lebesgue/Haar/Wigner generic column rank deficiency of first-order critical points on regular Burer–Monteiro manifolds:

- `Optimization.rank_add_rank_le_of_mul_eq_zero` and `Optimization.exists_symm_rank_block_factorization`.
- `Optimization.badCostFinSvecSet`, `Optimization.badCostSvecSet`, `Optimization.volume_badCostFinSvecSet_eq_zero`, and `Optimization.volume_badCostSvecSet_eq_zero`.
- `Optimization.ae_firstOrderCritical_colRankDeficient_svec`, `Optimization.ae_firstOrderCritical_colRankDeficient_symmFrobenius`, and `Optimization.ae_wigner_firstOrderCritical_colRankDeficient`.

**Main declarations**

- `Optimization.symmMatrixOfSvec`, `Optimization.rank_add_rank_le_of_mul_eq_zero`, `Optimization.exists_symm_rank_block_factorization`.
- `Optimization.badCostFinSvecSet`, `Optimization.badCostSvecSet`, `Optimization.volume_badCostFinSvecSet_eq_zero`, `Optimization.volume_badCostSvecSet_eq_zero`.
- `Optimization.ae_firstOrderCritical_colRankDeficient_svec`, `Optimization.ae_firstOrderCritical_colRankDeficient_symmFrobenius`, `Optimization.ae_wigner_firstOrderCritical_colRankDeficient`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*


### Generic Global Optimality of Smooth Burer–Monteiro Semidefinite Programs

`PaperLib.Optimization.BurerMonteiro.GlobalOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/GlobalOptimality.lean) · 10 public theorems · 1 definitions · 304 lines

Smooth Burer–Monteiro rank threshold $p^*(m) = \lfloor \sqrt{2m - 1} \rfloor + 1$ and the Boumal–Voroninski–Bandeira theorem establishing generic absence of spurious second-order critical points whenever $p(p + 1) / 2 > m$:

- `Optimization.bmSmoothRank`, `Optimization.bmSmoothRank_spec`, and `Optimization.lt_triangle_of_two_mul_le_sq`.
- `Optimization.all_secondOrderCritical_globalMin_of_colRankDeficient` and `Optimization.exists_secondOrderCritical_globalMin_of_compact`.
- `Optimization.ae_bm_secondOrderCritical_isGlobalMin_svec`, `Optimization.ae_bm_secondOrderCritical_isGlobalMin_symmFrobenius`, and `Optimization.ae_wigner_bm_secondOrderCritical_isGlobalMin`.

**Main declarations**

- `Optimization.bmSmoothRank`, `Optimization.bmSmoothRank_spec`, `Optimization.lt_triangle_of_two_mul_le_sq`.
- `Optimization.all_secondOrderCritical_globalMin_of_colRankDeficient`, `Optimization.exists_secondOrderCritical_globalMin_of_compact`.
- `Optimization.ae_bm_secondOrderCritical_isGlobalMin_svec`, `Optimization.ae_bm_secondOrderCritical_isGlobalMin_symmFrobenius`, `Optimization.ae_wigner_bm_secondOrderCritical_isGlobalMin`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Burer & Monteiro 2005](https://doi.org/10.1007/s10107-004-0564-1), *Local Minima and Convergence in Low-Rank Semidefinite Programming*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Blekherman, Parrilo & Thomas 2012](https://doi.org/10.1137/1.9781611972290), *Semidefinite Optimization and Convex Algebraic Geometry*


### Schur-Complement Block Criteria and Minimal Intersection for Burer–Monteiro SDPs

`PaperLib.Optimization.BurerMonteiro.MinimalIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/MinimalIntersection.lean) · 22 public theorems · 7 definitions · 1,401 lines

Flags: 1 formalization caveat

Three-block Schur-complement dual-slack criteria, minimal-intersection geometry, and gauge-fixed local KKT branch theorems for smooth Burer–Monteiro factorizations of semidefinite programs.

**Main declarations**

- `Optimization.exists_dualSlack_pair_iff_block_negDef`.
- `Optimization.sdpMinRank`, `Optimization.eq_sdpMinRank_of_forall_rank_le`.
- `Optimization.HasBMMinimalIntersection`, `Optimization.card_ge_of_hasBMMinimalIntersection`.
- `Optimization.eq_zero_of_posDef_mul_skewSymm`, `Optimization.posDef_gram_and_leftInv_of_rank_eq`, `Optimization.psi_adj_injective_and_phi_surjective`, `Optimization.exists_posDef_nhds`, `Optimization.bmGaugeSlice`, `Optimization.bmVertSubmodule`, `Optimization.bmGaugeSlice_mem_iff_forall_vert_inner_eq_zero`, `Optimization.skewSymmSubmodule`, `Optimization.continuousAt_frobeniusMatrix_of_entry`, `Optimization.rank_congr_of_mul_eq_one`, `Optimization.exists_two_sided_inv_of_posDef_gram`, `Optimization.exists_local_kkt_branch`, `Optimization.exists_three_block_basis_matrix`.
- `Optimization.elliptopeConstraint`, `Optimization.elliptopeRhs`, `Optimization.isSymm_elliptopeConstraint`, `Optimization.sdpLinearMap_elliptopeConstraint`, `Optimization.isCompact_sdpFeasible_elliptope`, `Optimization.isRegularBMManifold_elliptope`.

**Sources**: [Waldspurger & Waters 2020](https://doi.org/10.1137/19m1255318), *Rank Optimality for the Burer-Monteiro Factorization*; [Laurent & Poljak 1995](https://doi.org/10.1016/0024-3795(95)00271-r), *On a positive semidefinite relaxation of the cut polytope*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*


### Waldspurger–Waters Rank Optimality and Six-Dimensional Elliptope Realization

`PaperLib.Optimization.BurerMonteiro.RankOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/RankOptimality.lean) · 2 public theorems · 1 definitions · 1,454 lines

Sharpness of the smooth Burer–Monteiro rank threshold under minimal intersection and an explicit six-dimensional MaxCut / PhaseCut elliptope realization (`n = m = 6, p = 2, r₀ = 1`).

**Main declarations**

- `Optimization.waldspurger_waters_rank_optimality`, `Optimization.elliptope_fin_six_waldspurger_waters_witness`.

**Sources**: [Waldspurger & Waters 2020](https://doi.org/10.1137/19m1255318), *Rank Optimality for the Burer-Monteiro Factorization*; [Laurent & Poljak 1995](https://doi.org/10.1016/0024-3795(95)00271-r), *On a positive semidefinite relaxation of the cut polytope*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Blekherman, Parrilo & Thomas 2012](https://doi.org/10.1137/1.9781611972290), *Semidefinite Optimization and Convex Algebraic Geometry*


### Riemannian Gradient, Dual Slack, Riemannian Hessian, and Criticality Conditions

`PaperLib.Optimization.BurerMonteiro.RiemannianCriticality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/RiemannianCriticality.lean) · 31 public theorems · 7 definitions · 986 lines

Orthogonal tangent projector, Lagrange multipliers, dual slack certificate, Riemannian gradient and Hessian, and first- and second-order criticality conditions on regular Burer–Monteiro manifolds:

- `Optimization.bmTangentProj`, `Optimization.bmMultipliers`, `Optimization.bmDualSlack`.
- `Optimization.bmGrad`, `Optimization.bmHess`, and ambient connection derivative `Optimization.hasDerivAt_bmGrad_and_proj_eq_bmHess`.
- `Optimization.IsFirstOrderCritical`, `Optimization.IsSecondOrderCritical`, and local-minimum necessity `Optimization.isSecondOrderCritical_of_isLocalMin`.

**Main declarations**

- `Optimization.bmTangentProj`, `Optimization.bmTangentProj_mem_and_self_adjoint`, `Optimization.bmMultipliers`, `Optimization.bmDualSlack`.
- `Optimization.bmGrad`, `Optimization.bmGrad_eq_two_smul_bmDualSlack_mul`, `Optimization.bmHess`, `Optimization.bmHess_self_adjoint_and_quad`, `Optimization.hasDerivAt_bmGrad_and_proj_eq_bmHess`.
- `Optimization.IsFirstOrderCritical`, `Optimization.isFirstOrderCritical_iff_bmDualSlack_mul_eq_zero`, `Optimization.IsSecondOrderCritical`, `Optimization.isSecondOrderCritical_iff_bmDualSlack_quad_nonneg`, `Optimization.isSecondOrderCritical_of_isLocalMin`, `Optimization.isSecondOrderCritical_of_isMinOn`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Burer & Monteiro 2005](https://doi.org/10.1007/s10107-004-0564-1), *Local Minima and Convergence in Low-Rank Semidefinite Programming*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*


### Constraint Regularity, Tangent Spaces, and Normal Retraction on Burer–Monteiro Manifolds

`PaperLib.Optimization.BurerMonteiro.SubmanifoldRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BurerMonteiro/SubmanifoldRegularity.lean) · 21 public theorems · 7 definitions · 728 lines

Linear-independence constraint qualification, Gram matrix positive definiteness, orthogonal tangent and normal spaces, quantitative Banach contraction normal retraction, and equality of geometric curve and linearized tangent spaces for smooth Burer–Monteiro manifolds:

- `Optimization.IsRegularBMPoint`, `Optimization.IsRegularBMManifold`, `Optimization.bmGramMatrix`, and `Optimization.isRegularBMPoint_iff_posDef_bmGramMatrix`.
- `Optimization.bmLinearizedTangent`, `Optimization.bmCurveTangent`, `Optimization.bmNormalMap`, `Optimization.bmNormalSpace`, and `Optimization.finrank_bmLinearizedTangent_add_card`.
- `Optimization.exists_bmNormalRetraction` and `Optimization.bmCurveTangent_eq_bmLinearizedTangent`.

**Main declarations**

- `Optimization.IsRegularBMPoint`, `Optimization.IsRegularBMManifold`, `Optimization.bmGramMatrix`, `Optimization.isRegularBMPoint_iff_posDef_bmGramMatrix`.
- `Optimization.bmLinearizedTangent`, `Optimization.bmCurveTangent`, `Optimization.bmNormalMap`, `Optimization.bmNormalSpace`, `Optimization.finrank_bmLinearizedTangent_add_card`.
- `Optimization.exists_bmNormalRetraction`, `Optimization.bmCurveTangent_eq_bmLinearizedTangent`.

**Sources**: [Boumal, Voroninski & Bandeira 2019](https://doi.org/10.1002/cpa.21830), *Deterministic Guarantees for Burer-Monteiro Factorizations of Smooth Semidefinite Programs*; [Burer & Monteiro 2005](https://doi.org/10.1007/s10107-004-0564-1), *Local Minima and Convergence in Low-Rank Semidefinite Programming*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*


