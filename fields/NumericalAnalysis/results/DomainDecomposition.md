# Domain Decomposition

Area `PaperLib.NumericalAnalysis.DomainDecomposition` of DeepMind's PaperLib: 4 modules, 367 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SchurBalancingRobin` | 79 | Schur Complements, BDDC/FETI-DP Preconditioning, and Lions Robin–Schwarz Methods |
| `TwoLevelSchwarz` | 95 | Two-Level Additive Schwarz: Lions's Lemma, Coloring, and 1D Dryja–Widlund Bounds |
| `XuSchwarzCondition` | 111 | Lions–Xu–Zikatanov Schwarz Subspace Correction for SPD Operators |
| `XuZikatanovSchwarz` | 82 | Additive and Multiplicative Schwarz Subspace Correction (Xu–Zikatanov Theory) |

### Schur Complements, BDDC/FETI-DP Preconditioning, and Lions Robin–Schwarz Methods

`PaperLib.NumericalAnalysis.DomainDecomposition.SchurBalancingRobin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DomainDecomposition/SchurBalancingRobin.lean) · 79 public theorems · 18 definitions · 1,405 lines

Operator-theoretic Hilbert-space foundations of nonoverlapping domain decomposition under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- Operator coercivity (`norm_inverse_le_of_coercive`), generalized condition numbers (`genCondNumber`, `genCondNumber_id_eq_symmConditionNumber`, `rayleighConditionBound`), and Loewner order reversal (`loewner_inverse_le_inverse`, `spectralEquiv_inverse_iff`).
- Dirichlet-to-Neumann Schur complements, Pythagorean energy splitting, and harmonic extension (`dirichletToNeumann_schurComplement_spd`, `blockSystem_existsUnique_of_coercive`).
- Neumann–Neumann, BDDC, FETI-DP, Kato–Szyld projection invariance, and partition-of-unity scaling (`neumannNeumann_balancing_conditionBound`).
- Lions's Robin–Schwarz convergence (`lionsRobinSchwarz_energyIdentity_converge`).
- Concrete `2×2` and two-subdomain witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Dirichlet-to-Neumann Schur complement SPD theorem, BDDC/FETI-DP/Neumann–Neumann spectral and condition bounds, and energy-identity convergence of Lions's Robin–Schwarz iteration. (6 declarations; Mandel & Dohrmann 2003; Dohrmann 2003)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Dohrmann 2003](https://doi.org/10.1137/s1064827502412887), *A Preconditioner for Substructuring Based on Constrained Energy Minimization*; [Mandel & Dohrmann 2003](https://doi.org/10.1002/nla.341), *Convergence of a balancing domain decomposition by constraints and energy minimization*


### Two-Level Additive Schwarz: Lions's Lemma, Coloring, and 1D Dryja–Widlund Bounds

`PaperLib.NumericalAnalysis.DomainDecomposition.TwoLevelSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DomainDecomposition/TwoLevelSchwarz.lean) · 95 public theorems · 34 definitions · 1,352 lines

Hilbert-space, SPD matrix, and 1D finite-element theory of two-level additive Schwarz under standard Lean axioms: `TwoLevelDecomposition` (with `toSubspaceDecomposition` into `XuZikatanovSchwarz`), Lions's lemma, SCS/coloring `κ(P_ad)` bounds, SPD matrix bounds, 1D Dryja–Widlund `1 + H / δ`, and positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`TwoLevelDecomposition`, `coarseProj`, `coarseProj_def`, `localProj`, `localProj_def`, `coarseProj_mem`, `localProj_mem`, `coarseProj_apply_of_mem`, `localProj_apply_of_mem`, `inner_coarseProj_left`, `inner_localProj_left`, `inner_coarseProj_eq_of_mem`, `inner_localProj_eq_of_mem`, `coarseProj_inner_self`, `localProj_inner_self`, `norm_coarseProj_apply_le`, `coarseProj_isPositive`, `localProj_isPositive`, `additiveSchwarzOp`, `additiveSchwarzOp_def`, `additiveSchwarzOp_apply`, `additiveSchwarzOp_isSelfAdjoint`, `additiveSchwarzOp_inner_self`, `additiveSchwarzOp_isPositive`, `additiveSchwarzOp_eq_zero_iff`, `HasStableSplitting`, `hasStableSplitting_def`, `hasStableSplitting_iff`, `HasStableSplitting.mono`, `HasStrengthenedCauchySchwarz`, `hasStrengthenedCauchySchwarz_def`, `hasStrengthenedCauchySchwarz_iff`, `HasStrengthenedCauchySchwarz.mono`, `hasStrengthenedCauchySchwarz_ones`, `HasLocalColoring`, `hasLocalColoring_def`, `hasLocalColoring_iff`, `HasLocalColoring.mono`, `optimalSplittingConstSq`, `optimalSplittingConstSq_def` …

**Literature-linked results**

- *theorem, exact match* — Dryja–Widlund partition of unity, stable splitting, and condition-number bound κ(P_ad) ≤ C (1 + H / δ) for 1D two-level additive Schwarz. (4 declarations; Xu 1992; Brenner & Scott 2002)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*


### Lions–Xu–Zikatanov Schwarz Subspace Correction for SPD Operators

`PaperLib.NumericalAnalysis.DomainDecomposition.XuSchwarzCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DomainDecomposition/XuSchwarzCondition.lean) · 111 public theorems · 27 definitions · 1,486 lines

Abstract Hilbert-space theory of additive and multiplicative Schwarz subspace correction for an SPD bounded linear operator `A : V →L[ℝ] V` on a real Hilbert space `V` decomposed by closed subspaces `S.subspace : ι → Submodule ℝ V` with `⨆ i, S.subspace i = ⊤`.

**Main declarations**

- `PaperLib.NumericalAnalysis.DomainDecomposition.SubspaceSplittingSPD`: SPD operator with closed spanning subspaces, `energyInner`, `energyNorm`, `sqrtEquiv`, `congr`, and `localProj`.
- `PaperLib.NumericalAnalysis.DomainDecomposition.additiveSchwarz_eigenvalue_sandwich`: Lions's variational identity, lower Rayleigh bound `C₀⁻¹ ≤ minEnergyRayleigh additiveSchwarzOp`, SCS/coloring upper bounds, and `κ_A(P_ad) ≤ C₀ * ρ(E)` (reusing `symmMatrixRayleighBound` from `XuZikatanovSchwarz`).
- `PaperLib.NumericalAnalysis.DomainDecomposition.xuZikatanov_multiplicativeSchwarz_contraction`: `A`-energy Pythagorean identity, `HasUpperInteractionBound`, row-sum SCS bound, and Xu–Zikatanov contraction.
- Block-SPD Schur complement lemma, Chebyshev PCG bound, and `EuclideanSpace ℝ (Fin 2)` witnesses.

**Literature-linked results**

- *theorem, exact match* — Xu–Zikatanov multiplicative contraction bound, Schur-complement energy equivalence, and additive-Schwarz PCG contraction rate. (5 declarations; Xu & Zikatanov 2002; Xu 1992; Greenbaum 1997)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Xu & Zikatanov 2002](https://doi.org/10.1090/s0894-0347-02-00398-3), *The method of alternating projections and the method of subspace corrections in Hilbert space*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*


### Additive and Multiplicative Schwarz Subspace Correction (Xu–Zikatanov Theory)

`PaperLib.NumericalAnalysis.DomainDecomposition.XuZikatanovSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DomainDecomposition/XuZikatanovSchwarz.lean) · 82 public theorems · 19 definitions · 1,415 lines

Hilbert-space theory of additive and multiplicative Schwarz subspace correction methods on a universe-polymorphic real Hilbert space `V` with a finite family of closed subspaces `D.subspace : ι → Submodule ℝ V` satisfying `⨆ i : ι, D.subspace i = ⊤`, under standard Lean axioms: Rayleigh bounds and symmetric condition number (`minRayleigh`, `maxRayleigh`, `symmConditionNumber`, `symmMatrixRayleighBound`), `SubspaceDecomposition` projections and predicates (`HasStableSplitting`, `HasStrengthenedCauchySchwarz`, `HasOrthogonalColoring`), P.-L. Lions's variational identity and equivalence (`lions_variational_identity`, `lions_stableSplitting_iff_minRayleigh`, `lions_optimalSplittingConstSq_eq_inv_minRayleigh`), upper eigenvalue and condition number bounds (`additiveSchwarz_conditionNumber_le`), multiplicative Schwarz contraction and von Neumann alternating projections rates, and concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`minRayleigh`, `minRayleigh_def`, `minRayleigh_mul_norm_sq_le`, `le_minRayleigh_iff`, `minRayleigh_nonneg_of_isPositive`, `minRayleigh_mono`, `maxRayleigh`, `maxRayleigh_def`, `inner_le_maxRayleigh_mul_norm_sq`, `maxRayleigh_le_iff`, `minRayleigh_le_maxRayleigh`, `maxRayleigh_eq_opNorm_of_isPositive`, `symmConditionNumber`, `symmConditionNumber_def`, `one_le_symmConditionNumber`, `symmConditionNumber_le_of_bounds`, `opNorm_symm_eq_inv_minRayleigh`, `symmConditionNumber_eq_opNorm_mul_inv`, `symmMatrixRayleighBound`, `symmMatrixRayleighBound_def`, `quadForm_le_symmMatrixRayleighBound`, `symmMatrixRayleighBound_nonneg`, `symmMatrixRayleighBound_le_iff`, `symmMatrixRayleighBound_le_of_rowSum_le`, `SubspaceDecomposition`, `proj`, `proj_def`, `proj_eq_starProjection`, `proj_mem`, `proj_apply_of_mem`, `proj_comp_self`, `inner_proj_left`, `proj_isSelfAdjoint`, `inner_proj_eq_of_mem`, `proj_inner_self`, `proj_norm_le`, `norm_proj_apply_le`, `proj_isPositive`, `additiveSchwarzOp`, `additiveSchwarzOp_def` …

**Literature-linked results**

- *theorem, exact match* — Additive Schwarz condition-number bound, multiplicative Schwarz strict contraction, and von Neumann alternating-projection convergence. (5 declarations; Xu & Zikatanov 2002; Xu 1992; Youla 1978)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Xu & Zikatanov 2002](https://doi.org/10.1090/s0894-0347-02-00398-3), *The method of alternating projections and the method of subspace corrections in Hilbert space*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Youla 1978](https://doi.org/10.1109/tcs.1978.1084541), *Generalized Image Restoration by the Method of Alternating Orthogonal Projections*


