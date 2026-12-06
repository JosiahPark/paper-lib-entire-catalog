# Kazhdan Constant

Area `PaperLib.GroupTheory.KazhdanConstant` of DeepMind's PaperLib: 13 modules, 238 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 30 | Quantitative Kazhdan Constants of Groups |
| `BlockTransvection` | 23 | Steinberg Block-Transvections and Bounded Word Length in Products of `SL(3r, 𝔽₂)` |
| `CayleyGap` | 47 | Regular Serre Multigraphs, Cayley Spectral Gaps, and the DHRV Inequalities |
| `CubeTupleMixing` | 38 | Small-Depth Tuple Mixing and Hilbert Contraction on Product Cubes |
| `Kassabov` | 7 | Kassabov's Theorem for Symmetric Groups and Bounded-Degree Cayley Expanders |
| `MatrixRingGeneration` | 14 | Universal Three-Element Generation of Finite Products of Matrix Rings over `𝔽₂` |
| `PolynomialRelativeKazhdan` | 18 | Polynomial Relative Kazhdan Bounds over Characteristic-Two Rings |
| `RimHookRatio` | 9 | Specht Degree Bounds, Frobenius Rim-Hook Ratios, and Cycle Character Bounds |
| `SingerTorusContraction` | 3 | Singer Torus Invariant Bounds and Intermediate-Depth Specht Contraction |
| `SpechtCubeEmbedding` | 10 | Specht Module Reductions, Kostka Tuple Embeddings, and Cube Affine Generators |
| `SymmetricBoundedCover` | 14 | Bounded-Ratio Cover Reductions for Symmetric and Alternating Kazhdan Constants |
| `SymmetricLargeDepth` | 10 | Schur Unitary Intertwiners, Pascal Murnaghan–Nakayama Bounds, and Conjugate Contraction |
| `UnboundedRankLinear` | 15 | Uniform Kazhdan Bounds for Elementary, Block-Linear, and Affine Product Groups |

### Quantitative Kazhdan Constants of Groups

`PaperLib.GroupTheory.KazhdanConstant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/Basic.lean) · 30 public theorems · 6 definitions · 917 lines

Flags: 1 formalization caveat

This module develops quantitative almost-invariant vectors and Kazhdan constants `Group.kazhdanConstant G S` for discrete groups `G` and subsets `S ⊆ G` within the unitary representation framework of `TauCeti.GroupTheory.PropertyT`. For finite groups, cyclic reduction removes universe and completeness assumptions (`Group.kazhdanConstant_mul_norm_le_of_finite`), yielding quantitative projection onto invariants, subgroup restriction, normal-quotient, and external semidirect-product bounds, plus sharpness witnesses on `Equiv.Perm (Fin n)`.

**Main declarations**

- `ContRepresentation.IsAlmostInvariant`: quantitative `(S, ε)`-almost-invariance predicate.
- `Group.kazhdanConstant`: quantitative Kazhdan constant `κ(G, S)`.
- `Group.kazhdanConstant_ge_of_isKazhdanPair`, `Group.isKazhdanPair_of_le_kazhdanConstant`: two-way bridge with `Subgroup.IsKazhdanPair`.
- `Group.kazhdanConstant_mul_norm_le_of_finite`, `Group.exists_mem_kazhdanConstant_mul_norm_le_of_finite`: finite-group cyclic reduction bounds.
- `MulEquiv.kazhdanConstant_image`, `MulEquiv.kazhdanConstant_image_of_finite`: isomorphism invariance of Kazhdan constants.
- `Group.sqrt_two_le_kazhdanConstant_univ`, `Group.div_kazhdanConstant_pow_le`, `Subgroup.closure_eq_top_of_kazhdanConstant_pos`: `√2` bound, word-power bound, and generation.
- `ContRepresentation.IsAlmostInvariant.exists_invariant_norm_sub_lt`, `ContRepresentation.IsAlmostInvariant.univ_of_kazhdanConstant_pos`: projection to invariants and uniform `G`-almost-invariance upgrade.
- `Group.kazhdanConstant_subgroup_inter_union_le`, `Group.kazhdanConstant_quotient_le`, `SemidirectProduct.kazhdanConstant_union_ge`: subgroup, quotient, and semidirect-product bounds.
- `Group.kazhdanConstant_perm_fin_two`, `Group.kazhdanConstant_perm_eq_zero_of_lt_two`, `Group.kazhdanConstant_perm_swap_finRotate_le`: base-case and sharpness witnesses on `Perm`.

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Kazhdan 1967](https://doi.org/10.1007/bf01075866), *Connection of the dual space of a group with the structure of its closed subgroups*; [Shalom 1999](https://doi.org/10.1007/bf02698832), *Bounded generation and Kazhdan's property (T)*; [Shalom 2000](https://doi.org/10.5802/aif.1775), *Explicit Kazhdan constants for representations of semisimple and arithmetic groups*; [de Cornulier 2006](https://doi.org/10.1016/j.ansens.2005.12.006), *Relative Kazhdan property*


### Steinberg Block-Transvections and Bounded Word Length in Products of `SL(3r, 𝔽₂)`

`PaperLib.GroupTheory.KazhdanConstant.BlockTransvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/BlockTransvection.lean) · 23 public theorems · 11 definitions · 1,382 lines

Bounded block-transvection generation and uniform elementary word-length (`≤ 33`) for finite products of special linear groups `SL(Fin 3 × Fin r, ZMod 2)` (`M. Kassabov`, *Inventiones Mathematicae* 170 (2007), 297–354):

1. Off-diagonal `r × r` block-transvections `Matrix.singleBlockTransvection` and `Matrix.blockTransvection` satisfy additivity and the Steinberg commutator identity `⁅blockTransvection α γ hαγ X, blockTransvection γ β hγβ Y⁆ = blockTransvection α β hαβ (X * Y)`.
2. Combining the Steinberg relation with `MatrixRingGeneration` shows that `Matrix.elementaryBlockTransvectionSet C` (`≤ 24` elements) generates all block-transvections.
3. Three-involution factorization (`Matrix.exists_three_involutions_mul_eq`), `4`-factor diagonal involution commutators, and `3 × 3` kernel-shrinking block Gaussian elimination express every element of `ι → Matrix.SpecialLinearGroup (Fin 3 × Fin r) (ZMod 2)` as a product of `≤ 33` elements of `Matrix.blockTransvectionSet ι r`.

**Main declarations**

- `Matrix.singleBlockTransvectionMatrix`, `Matrix.det_singleBlockTransvectionMatrix`, `Matrix.singleBlockTransvection`, `Matrix.blockTransvection`: off-diagonal block-transvections.
- `Matrix.blockTransvection_add`, `Matrix.commutatorElement_blockTransvection`: additivity and Steinberg block-commutator identity.
- `Matrix.elementaryBlockTransvectionSet`, `Matrix.blockTransvectionSet`, `Matrix.subgroup_closure_elementaryBlockTransvectionSet_eq`: `≤ 24`-element root generation.
- `Matrix.exists_list_blockTransvection_prod_eq`, `Matrix.blockTransvectionSet_pow_thirty_three`, `Matrix.exists_bounded_blockTransvection_word_length`, `Matrix.subgroup_closure_elementaryBlockTransvectionSet_eq_top`: uniform word length `≤ 33` and full group generation.

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0064-z), *Universal lattices and unbounded rank expanders*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [Shalom 1999](https://doi.org/10.1007/bf02698832), *Bounded generation and Kazhdan's property (T)*


### Regular Serre Multigraphs, Cayley Spectral Gaps, and the DHRV Inequalities

`PaperLib.GroupTheory.KazhdanConstant.CayleyGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/CayleyGap.lean) · 47 public theorems · 10 definitions · 1,351 lines

Flags: 5 formalization caveats

This module develops the spectral and metric theory of finite Serre multigraphs and Cayley multigraphs of finite groups, bridging quantitative Kazhdan constants `Group.kazhdanConstant G S` with normalized Laplacian spectral gaps `Group.cayleySpectralGap G S`:

1. **Finite Serre multigraphs (`namespace TauCeti.SerreGraph`)**: out-degree `outDegree`, `d`-regularity `IsRegularOfDegree`, adjacency and random-walk normalized adjacency matrices `adjMatrix` and `normAdjMatrix`, normalized spectral gap `spectralGap` on the mean-zero subspace `ℓ²₀(V)`, the Dirichlet form identity `spectralGap_eq_sInf_dirichlet`, universal `[0, 2]` bounds, connectedness characterization `spectralGap_pos_iff_connected`, orthonormal eigenbasis diagonalization `spectralGap_eq_one_sub_sup_of_orthonormal_eigenbasis`, expander predicate `IsExpander`, and natural-number diameter `diam`.
2. **Cayley Serre multigraphs and DHRV comparison (`namespace Group`)**: the `2|S|`-regular Cayley Serre multigraph `cayleyMultigraph G S`, generation criterion `connected_cayleyMultigraph_iff`, shortest-path distance and diameter agreement with `SimpleGraph.mulCayley` (`cayleyMultigraph_dist_eq_mulCayley_dist`), the de la Harpe–Robertson–Valette comparison inequalities (`kazhdanConstant_sq_div_le_cayleySpectralGap`, `cayleySpectralGap_le_kazhdanConstant_sq_div_two`, `kazhdanConstant_sq_bounds_cayleySpectralGap`), character diagonalization on finite abelian groups (`cayleySpectralGap_eq_one_sub_sup_of_characters`), and explicit evaluations and bounds on `Equiv.Perm (Fin n)` (`cayleySpectralGap_perm_fin_two`, `cayleySpectralGap_perm_swap_finRotate_le`).

**Main declarations**

- `TauCeti.SerreGraph.outDegree`, `TauCeti.SerreGraph.IsRegularOfDegree`
- `TauCeti.SerreGraph.adjMatrix`, `TauCeti.SerreGraph.normAdjMatrix`
- `TauCeti.SerreGraph.spectralGap`, `TauCeti.SerreGraph.IsExpander`
- `TauCeti.SerreGraph.spectralGap_eq_sInf_dirichlet`, `TauCeti.SerreGraph.spectralGap_pos_iff_connected`, `TauCeti.SerreGraph.spectralGap_eq_one_sub_sup_of_orthonormal_eigenbasis`
- `TauCeti.SerreGraph.diam`, `TauCeti.SerreGraph.dist_le_diam`, `TauCeti.SerreGraph.diam_le_iff`, `TauCeti.SerreGraph.exists_dist_eq_diam`
- `Group.cayleyMultigraph`, `Group.cayleySpectralGap`
- `Group.isRegularOfDegree_cayleyMultigraph`, `Group.connected_cayleyMultigraph_iff`, `Group.cayleyMultigraph_dist_eq_mulCayley_dist`
- `Group.kazhdanConstant_sq_div_le_cayleySpectralGap`, `Group.cayleySpectralGap_le_kazhdanConstant_sq_div_two`, `Group.kazhdanConstant_sq_bounds_cayleySpectralGap`
- `Group.cayleySpectralGap_eq_one_sub_sup_of_characters`
- `Group.cayleySpectralGap_perm_fin_two`, `Group.cayleySpectralGap_perm_swap_finRotate_le`

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Żuk 2003](https://doi.org/10.1007/s00039-003-0425-8), *Property (T) and Kazhdan constants for discrete groups*; [Shalom 2000](https://doi.org/10.5802/aif.1775), *Explicit Kazhdan constants for representations of semisimple and arithmetic groups*


### Small-Depth Tuple Mixing and Hilbert Contraction on Product Cubes

`PaperLib.GroupTheory.KazhdanConstant.CubeTupleMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/CubeTupleMixing.lean) · 38 public theorems · 26 definitions · 1,493 lines

This module proves constant-depth total-variation mixing and Hilbert-space contraction for the coordinate-fiber product subgroups `Γ_j = (Ω_{-j} → H)` (`j : ι`) acting on ordered `t`-tuples of distinct points `Fin t ↪ (ι → Ω₀)` over a finite nonempty set `Ω₀` (`K = |Ω₀| ≥ 1`) equipped with a transitive subgroup `H ≤ Equiv.Perm Ω₀`. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Equiv.Perm.cubeFiberProj`, `PaperLib.Equiv.Perm.cubeCoordHom`, `PaperLib.Equiv.Perm.cubeCoordHom_injective`, `PaperLib.Equiv.Perm.cubeCoordSubgroup`, `PaperLib.Equiv.Perm.embeddingPermHom`
- `PaperLib.Equiv.Perm.cubeWalkPerm`, `PaperLib.Equiv.Perm.cubeWalkProb`, `PaperLib.Equiv.Perm.cubeWalkInjProb`, `PaperLib.Equiv.Perm.IsHybridSeparating`, `PaperLib.Equiv.Perm.cubeWalkAvg`
- `PaperLib.Equiv.Perm.injective_cubeFiberProj_of_injective_coord`, `PaperLib.Equiv.Perm.card_goodCoord_cubeCoordSubgroup_ge`, `PaperLib.Equiv.Perm.prob_goodCoord_cubeCoordSubgroup_ge`, `PaperLib.Equiv.Perm.card_not_injective_cubeWalk_le`
- `PaperLib.Equiv.Perm.tvDist_cubeWalkProb_append_le`, `PaperLib.Equiv.Perm.tvDist_cubeReturnWalkProb_le`, `PaperLib.Equiv.Perm.tvDist_cubeReturnWalkInjProb_le`, `PaperLib.Equiv.Perm.tvDist_cubeThreeBlockWalkProb_le`, `PaperLib.Equiv.Perm.tvDist_cubeThreeBlockWalkInjProb_le`
- `PaperLib.Equiv.Perm.norm_cubeWalkAvg_reverse_append_le`, `PaperLib.Equiv.Perm.norm_cubeWalkAvg_sub_le`, `PaperLib.Equiv.Perm.norm_le_of_cubeWalkInjProb_tvDist`, `PaperLib.Equiv.Perm.norm_le_of_cubeReturnWalk_almostInvariant`, `PaperLib.Equiv.Perm.norm_le_of_cubeThreeBlockWalk_almostInvariant`
- `PaperLib.Equiv.Perm.cubeSevenStepProb`, `PaperLib.Equiv.Perm.cubeSevenStepInjProb`, `PaperLib.Equiv.Perm.tvDist_cubeSevenStepProb_le`, `PaperLib.Equiv.Perm.tvDist_cubeSevenStepInjProb_le`, `PaperLib.Equiv.Perm.cubeTenStepProb`, `PaperLib.Equiv.Perm.cubeTenStepInjProb`, `PaperLib.Equiv.Perm.tvDist_cubeTenStepProb_le`, `PaperLib.Equiv.Perm.tvDist_cubeTenStepInjProb_le`, `PaperLib.Equiv.Perm.norm_le_mul_of_cubeCoordSubgroup_almostInvariant_of_linear`, `PaperLib.Equiv.Perm.norm_le_mul_of_cubeCoordSubgroup_almostInvariant`

**Literature-linked results**

- *theorem, exact match* — Proves general coordinate-walk total-variation mixing bounds and Schur-contraction inequalities on product cubes together with 6-dimensional 7-step and 10-step specializations. (38 declarations; Kassabov 2007; Hoory, Linial & Wigderson 2006)

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Kassabov's Theorem for Symmetric Groups and Bounded-Degree Cayley Expanders

`PaperLib.GroupTheory.KazhdanConstant.Kassabov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/Kassabov.lean) · 7 public theorems · 0 definitions · 1,338 lines

This module proves Kassabov's theorem on uniform bounded-size expanding generating sets of finite symmetric groups (`Invent. Math.` 170 (2007), 327–354, Theorem 2), together with its consequences for bounded-degree Cayley Serre multigraph expanders and arbitrary finite types, and base-case and sharpness witnesses:

1. **Main theorem (`Equiv.Perm.kassabov_exists_expanding_generators`)**: there exist universal constants `L : ℕ` and `ε > 0` such that every symmetric group `Equiv.Perm (Fin n)` (`2 ≤ n`) admits a generating set `T` with `T.card ≤ L` and `ε ≤ Group.kazhdanConstant (Equiv.Perm (Fin n)) T`.
2. **Expander and finite-set transfer corollaries**:
- `Equiv.Perm.exists_expanding_cayleyMultigraph`: uniform bounded-degree Cayley Serre multigraph expanders on `Equiv.Perm (Fin n)` for all `2 ≤ n`.
- `Equiv.Perm.exists_expanding_generators_of_finite`: uniform bounded-size Kazhdan-expanding generating sets on `Equiv.Perm α` for every finite type `α` with `2 ≤ Nat.card α`.
- `Equiv.Perm.exists_expanding_cayleyMultigraph_of_finite`: uniform bounded-degree Cayley Serre multigraph expanders on `Equiv.Perm α` for every finite type `α` with `2 ≤ Nat.card α`.
3. **Base-case and hypothesis-sharpness witnesses**:
- `Equiv.Perm.isExpander_cayleyMultigraph_fin_two`: `n = 2` witness achieving generation and `2`-expansion on `{Equiv.swap 0 1}`.
- `Equiv.Perm.not_exists_pos_kazhdanConstant_of_lt_two`: sharpness of `2 ≤ n`.
- `Equiv.Perm.not_exists_pos_isExpander_swap_finRotate`: generating-set sharpness showing that `{Equiv.swap 0 1, finRotate n}` fails to form a uniform expander family across `2 ≤ n`.

**Main declarations**

- `Equiv.Perm.kassabov_exists_expanding_generators`
- `Equiv.Perm.exists_expanding_cayleyMultigraph`
- `Equiv.Perm.exists_expanding_generators_of_finite`
- `Equiv.Perm.exists_expanding_cayleyMultigraph_of_finite`
- `Equiv.Perm.isExpander_cayleyMultigraph_fin_two`
- `Equiv.Perm.not_exists_pos_kazhdanConstant_of_lt_two`
- `Equiv.Perm.not_exists_pos_isExpander_swap_finRotate`

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [Kassabov, Lubotzky & Nikolov 2006](https://doi.org/10.1073/pnas.0510337103), *Finite simple groups as expanders*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Universal Three-Element Generation of Finite Products of Matrix Rings over `𝔽₂`

`PaperLib.GroupTheory.KazhdanConstant.MatrixRingGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/MatrixRingGeneration.lean) · 14 public theorems · 4 definitions · 1,187 lines

This module formalizes the universal bounded ring-generation mechanism for finite direct products of matrix rings over `ZMod 2` (`M. Kassabov`, *Universal lattices and unbounded rank expanders* and *Symmetric groups and expander graphs*, Inventiones Mathematicae 170 (2007), 297–354). Given any matrix size `r : ℕ`, any finite index type `ι`, and any injective family `C : ι → Matrix (Fin r) (Fin r) (ZMod 2)` (supporting up to `2 ^ (r ^ 2)` factors), the product ring `ι → Matrix (Fin r) (Fin r) (ZMod 2)` is generated as a unital ring by three explicit elements: the constant cyclic shift matrix `Matrix.shiftMat`, the constant `(0, 0)` matrix unit `Matrix.unitZeroMat`, and the coordinate-separating tuple `Matrix.sepMat C`.

**Main declarations**

- `Matrix.shiftMat`: constant tuple of the cyclic shift permutation matrix on `Fin r`.
- `Matrix.unitZeroMat`: constant tuple of the `(0, 0)` elementary matrix unit on `Fin r`.
- `Matrix.sepMat`: coordinate-separating tuple `C : ι → Matrix (Fin r) (Fin r) (ZMod 2)`.
- `Matrix.shiftMat_pow_mul_unitZeroMat_mul_shiftMat_pow`: explicit monomial formula producing every constant matrix unit `fun _ ↦ Matrix.single u v 1`.
- `Matrix.subring_closure_shiftMat_unitZeroMat_sepMat`: universal ring generation `Subring.closure {1, shiftMat ι r, unitZeroMat ι r, sepMat C} = ⊤` for injective `C`.
- `Matrix.subring_closure_three_generators_eq_top`: three-generator version `Subring.closure {shiftMat ι r, unitZeroMat ι r, sepMat C} = ⊤`.
- `Matrix.subring_closure_shiftMat_unitZeroMat_sepMat_eq_top_iff`: exact equivalence between `Subring.closure {1, shiftMat ι r, unitZeroMat ι r, sepMat C} = ⊤` and `Function.Injective C` whenever `1 ≤ r`.
- `Matrix.exists_sepMat_subring_closure_eq_top_iff`: cardinality criterion characterizing when `ι → Matrix (Fin r) (Fin r) (ZMod 2)` admits a separating generator `sepMat C` (`1 ≤ r` and `Fintype.card ι ≤ 2 ^ (r ^ 2)`).
- `Matrix.exists_mul_eq_and_mul_eq_zero_of_mul_self_eq_zero`: orthogonal rank-split factorization `M = A * B` with `B * A = 0` for any square-zero matrix `M * M = 0` over `ZMod 2`.
- `Matrix.exists_three_involutions_mul_eq`: factorization `Z = J₁ * J₂ * J₃` of every invertible matrix `Z : Matrix (Fin r) (Fin r) (ZMod 2)` into three involutions (`J_k * J_k = 1`).

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0064-z), *Universal lattices and unbounded rank expanders*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*


### Polynomial Relative Kazhdan Bounds over Characteristic-Two Rings

`PaperLib.GroupTheory.KazhdanConstant.PolynomialRelativeKazhdan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/PolynomialRelativeKazhdan.lean) · 18 public theorems · 20 definitions · 1,383 lines

This module establishes quantitative polynomial relative Kazhdan bounds over finite associative unital rings of characteristic two via finite Fourier character decomposition and length-lexicographic word shifting (Pillar 2 of Kassabov's expansion theory).

**Main declarations**

- `List.evalRingWord`, `Ring.wordsUpToTwo`: monoid word evaluation in a semiring and finite set of ring words of length at most `2` (`card ≤ 1 + k + k²`).
- `Group.charTwoRelKazhdanBound`, `Group.charTwoRelKazhdanFinset`: explicit `1 / (8 k² + 2 k + 2)` relative Kazhdan constant and `O(k²)` Kazhdan test set for elementary transvection actions.
- `ContRepresentation.exists_invariant_norm_sub_le_of_charTwo_transvections`: quantitative invariant-projection and uniform subgroup-displacement bound under `2 × 2` transvections.
- `Subgroup.isKazhdanPair_of_charTwo_transvections`, `Subgroup.isKazhdanPair_of_charP_two_transvections`: Burger-Shalom relative Kazhdan pair theorems over finite noncommutative characteristic-two rings.

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0064-z), *Universal lattices and unbounded rank expanders*; [Shalom 1999](https://doi.org/10.1007/bf02698832), *Bounded generation and Kazhdan's property (T)*; [de Cornulier 2006](https://doi.org/10.1016/j.ansens.2005.12.006), *Relative Kazhdan property*; [Burger 1991](https://doi.org/10.1515/crll.1991.413.36), *Kazhdan constants for SL(3, Z)*; [Oh 2002](https://doi.org/10.1215/s0012-7094-02-11314-3), *Uniform pointwise bounds for matrix coefficients of unitary representations and applications to Kazhdan constants*


### Specht Degree Bounds, Frobenius Rim-Hook Ratios, and Cycle Character Bounds

`PaperLib.GroupTheory.KazhdanConstant.RimHookRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/RimHookRatio.lean) · 9 public theorems · 1 definitions · 1,142 lines

This module establishes unitary Specht character bounds, partition-counting estimates by first-row length, hook-length depth dimension bounds, Frobenius beta-number rim-hook ratios, and Murnaghan–Nakayama single-cycle character bounds for finite symmetric groups.

**Main declarations**

- `PaperLib.Equiv.Perm.natAbs_spechtChar_le_standardCount`, `PaperLib.Equiv.Perm.natAbs_spechtCharValue_le_standardCount`
- `PaperLib.Nat.Partition.card_partition_rowLen_zero_eq_le`
- `PaperLib.YoungDiagram.mul_rowLen_le_card`, `PaperLib.YoungDiagram.standardCount_le_pow_sub_rowLen_zero`
- `PaperLib.YoungDiagram.IsRimHook.eq_of_card_eq_of_min_rimHookRows_eq`, `PaperLib.YoungDiagram.IsRimHook.standardCount_mul_choose_le`
- `PaperLib.Equiv.Perm.natAbs_spechtChar_mul_le_of_isCycle`, `PaperLib.Equiv.Perm.natAbs_spechtChar_mul_choose_le_of_isCycle`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*


### Singer Torus Invariant Bounds and Intermediate-Depth Specht Contraction

`PaperLib.GroupTheory.KazhdanConstant.SingerTorusContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/SingerTorusContraction.lean) · 3 public theorems · 0 definitions · 1,129 lines

This module constructs the block-diagonal linear subgroup `SL(3r', ZMod 2)^(2^(69r'))` and its Singer torus `((GF(2^(3r')))ˣ)^(2^(69r'))` inside `Equiv.Perm (Fin (2 ^ (72 * r')))`, proves exponential moment bounds on short cycles and `2^(-(r'-8)D)` invariant-subspace decay via the Pascal Murnaghan–Nakayama character bound, and deduces uniform `158`-element Hilbert displacement across all intermediate-depth Specht modules `2 ^ (24 * r' - 3) < D ≤ 2 ^ (60 * r')`.

**Main declarations**

- `Equiv.Perm.exists_conjugates_intermediate_of_subgroup`
- `Equiv.Perm.exists_intermediate_regime_generators_of_field`
- `Equiv.Perm.exists_intermediate_regime_generators`

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0064-z), *Universal lattices and unbounded rank expanders*


### Specht Module Reductions, Kostka Tuple Embeddings, and Cube Affine Generators

`PaperLib.GroupTheory.KazhdanConstant.SpechtCubeEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/SpechtCubeEmbedding.lean) · 10 public theorems · 3 definitions · 1,381 lines

This module establishes the Maschke orthogonal Specht reduction for Kazhdan constants of symmetric groups, Kostka semistandard-tableau embeddings of small-depth Specht modules into `t`-tuple permutation modules, and uniform even Kazhdan generators for cube coordinate affine subgroups `ASL(3r, ZMod 2)`.

**Main declarations**

- `Equiv.Perm.exists_mem_finset_disp_of_subgroup_disp`, `Equiv.Perm.kazhdanConstant_ge_of_irreducible_specht`
- `Equiv.Perm.exists_specht_isometry_embeddingPerm`, `Equiv.Perm.exists_specht_alternating_isometry_embeddingPerm`, `Equiv.Perm.norm_sub_eq_two_of_colLen_eq_of_sign_neg`
- `Equiv.Perm.exists_piBlockTransvection_thirty_three`, `Equiv.Perm.affPermHom`, `Equiv.Perm.aslSubgroup`, `Equiv.Perm.aslSubgroup_trans`, `Equiv.Perm.exists_cube_asl_generators`
- `Equiv.Perm.conj_viaFintypeEmbedding`, `Equiv.Perm.exists_perm_embedding_eq`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*


### Bounded-Ratio Cover Reductions for Symmetric and Alternating Kazhdan Constants

`PaperLib.GroupTheory.KazhdanConstant.SymmetricBoundedCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/SymmetricBoundedCover.lean) · 14 public theorems · 6 definitions · 1,368 lines

This module establishes explicit finite-group diameter Kazhdan lower bounds and bounded-ratio subgroup-cover transfers for alternating and symmetric groups, reducing uniform bounded-size Kazhdan expansion across all `Equiv.Perm (Fin n)` (`2 ≤ n`) to uniform Kazhdan expansion along any strictly increasing sequence `N : ℕ → ℕ` of bounded consecutive ratios `N (r + 1) ≤ C * N r`.

**Main declarations**

- `Group.pow_card_insert_one_union_inv_eq_univ`, `Group.exists_word_length_le_card_of_closure_eq_top`
- `Group.one_div_card_le_kazhdanConstant`, `Group.one_div_two_mul_card_le_kazhdanConstant`
- `Group.kazhdanConstant_iUnion_image_ge_of_pow_eq_univ`
- `Equiv.Perm.closure_finRotate_swap_eq_top`, `Equiv.Perm.exists_expanding_generators_of_lt`
- `Equiv.Perm.viaFintypeEmbeddingHom`, `Equiv.Perm.alternatingViaEmbeddingHom`
- `Equiv.Perm.exists_bounded_cover_alternatingGroup`, `Equiv.Perm.exists_bounded_cover_perm`
- `Equiv.Perm.kazhdanConstant_insert_swap_alternating_ge`
- `Equiv.Perm.exists_expanding_generators_of_bounded_ratio_alternating`, `Equiv.Perm.exists_expanding_generators_of_bounded_ratio_perm`

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [Kassabov, Lubotzky & Nikolov 2006](https://doi.org/10.1073/pnas.0510337103), *Finite simple groups as expanders*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Schur Unitary Intertwiners, Pascal Murnaghan–Nakayama Bounds, and Conjugate Contraction

`PaperLib.GroupTheory.KazhdanConstant.SymmetricLargeDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/SymmetricLargeDepth.lean) · 10 public theorems · 2 definitions · 1,392 lines

This module establishes the representation-theoretic and Young-diagram estimates for intermediate and large partition depths in Kassabov's uniform expansion theorem for symmetric groups.

**Main declarations**

- `ContRepresentation.eq_trace_div_finrank_smul_of_irreducible`, `ContRepresentation.finrank_intertwiningMap_self_eq_one`, `ContRepresentation.schur_conj_sum_eq_trace_smul`, `ContRepresentation.exists_linearIsometry_of_finrank_intertwiningMap_pos`, `ContRepresentation.exists_linearIsometry_of_irreducible_char_eq`
- `YoungDiagram.standardCount_le_of_le`, `YoungDiagram.standardCount_mul_pow_le_of_le`, `Equiv.Perm.natAbs_spechtChar_mul_pow_le_of_sum_parts_lt`
- `ContRepresentation.finrank_invariants_le_avg_norm_trace`, `ContRepresentation.exists_conjugates_displacement_of_sum_lt_one`

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*


### Uniform Kazhdan Bounds for Elementary, Block-Linear, and Affine Product Groups

`PaperLib.GroupTheory.KazhdanConstant.UnboundedRankLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/KazhdanConstant/UnboundedRankLinear.lean) · 15 public theorems · 9 definitions · 1,300 lines

This module derives uniform quantitative Kazhdan bounds for boundedly generated `3 × 3` elementary groups over `k`-generated finite characteristic-two rings, arbitrary finite products of special linear groups `∏ᵢ SL(Fin 3 × Fin (r i), ZMod 2)`, and their affine extensions `∏ᵢ ((Fin 3 × Fin (r i) → ZMod 2) ⋊ SL(Fin 3 × Fin (r i), ZMod 2))` (Pillar 2 of Kassabov's expansion theory).

**Main declarations**

- `Group.elementaryWordTwoFinset`, `Group.card_elementaryWordTwoFinset_le`, `Group.elementaryThreeKazhdanBound`, `Group.elementaryThreeKazhdanBound_pos`: explicit `O(k²)` root-word generating set (`card ≤ 6 * (1 + k + k²)`) and Kazhdan lower bound `√2 / (2 * max B 1 * (8 k² + 2 k + 2))`.
- `Group.kazhdanConstant_elementaryWordTwoFinset_ge`, `Group.kazhdanConstant_elementaryWordTwoFinset_ge_of_charP_two`: uniform Kazhdan constant and group-generation theorem for `B`-boundedly generated `3 × 3` Steinberg root systems over finite characteristic-two rings.
- `Group.one_le_kazhdanConstant_pi_nowhereZero`: uniform Kazhdan bound `≥ 1` on nowhere-zero translation tuples `(W \ {0})^ι` for finite abelian groups with `|W i| ≥ 3`.
- `Matrix.SpecialLinearGroup.blockTransvection`, `Matrix.SpecialLinearGroup.piBlockTransvection`, `Matrix.SpecialLinearGroup.mulVecAut`, `Matrix.SpecialLinearGroup.piMulVecAut`: off-diagonal `3 × 3` block transvections and natural vector-space actions over `ZMod 2`.
- `Matrix.SpecialLinearGroup.kazhdanConstant_pi_fin_three_zmod_two_ge`, `Matrix.SpecialLinearGroup.kazhdanConstant_pi_fin_three_zmod_two_ge_of_pointwise`: uniform Kazhdan expansion of `∏ᵢ SL(Fin 3 × Fin (r i), ZMod 2)` under product or pointwise bounded block-transvection generation.
- `SemidirectProduct.piMulEquiv`, `SemidirectProduct.affineBlockFinset`, `SemidirectProduct.card_affineBlockFinset_le`, `SemidirectProduct.kazhdanConstant_pi_affine_fin_three_zmod_two_ge`, `SemidirectProduct.kazhdanConstant_pi_affine_fin_three_zmod_two_ge_of_pointwise`: uniform Kazhdan expansion of the affine product `∏ᵢ ASL(Fin 3 × Fin (r i), ZMod 2)` on at most `1 + 6 * (1 + k + k²)` generators.

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0064-z), *Universal lattices and unbounded rank expanders*; [Kassabov 2005](https://doi.org/10.1142/s0218196705002712), *Kazhdan constants for SL_n(Z)*; [Shalom 1999](https://doi.org/10.1007/bf02698832), *Bounded generation and Kazhdan's property (T)*; [Kassabov 2007](https://doi.org/10.1007/s00222-007-0065-y), *Symmetric groups and expander graphs*


