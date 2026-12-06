# Pi Tensor Product

Area `PaperLib.LinearAlgebra.PiTensorProduct` of DeepMind's PaperLib: 29 modules, 1,242 public theorems, 227 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Annihilator` | 57 | Tensor Annihilators, Dual Subspaces, Decomposable Tensors, and Disjoint-Union Factors |
| `AsymptoticRank` | 15 | Asymptotic Tensor Rank for Coordinate 3-Tensors |
| `Basic` | 54 | Indexed Tensor Products: Constant Pure Tensors, Dual Evaluation, Slot Insertion, and Rank |
| `BlockTermUniqueness` | 23 | Uniqueness of Rank-`(L, L, 1)` Block Term Decompositions |
| `Braid` | 59 | Compositions, Subset and Block Insertions, and Braided Tensor Equivalences |
| `CayleyPencil` | 51 | Cayley's $2 \times 2 \times 2$ Hyperdeterminant Pencil and Smooth Summand Recovery |
| `CollinearLocus` | 3 | Hausdorff Dimension Bounds for Two-Slot Collinear Rank-Two Tensor Loci |
| `Contraction` | 37 | Multilinear Slot Contractions, Projectivizations, and Slot Annihilator Subspaces |
| `CoordinateTriTensor` | 88 | Coordinate 3-Tensors, Tensor Rank, and Strassen Restriction |
| `FlatteningMatrix` | 48 | Zero-One Tensors, Primitive Box Tensors, and Mode Flattening Matrices |
| `KruskalAsymmetric` | 22 | Kruskal's Column-Subset Rank Excess and Asymmetric Uniqueness Theorem |
| `KruskalPermutation` | 22 | Kruskal's Permutation Lemma, Binary Tensor Rank, and Derksen's Vandermonde Circuits |
| `KruskalRank` | 62 | Kruskal Rank, Tensor-Rank Identifiability, Flattening Rank, and Symmetric Waring Rank |
| `KruskalTheorem` | 43 | Kruskal's Uniqueness Theorem for General-Rank 3-Way Tensor Decompositions |
| `KruskalUniqueness` | 24 | Slotwise Non-Collinearity, Collinear Loci, and Kruskal Rank-Two Uniqueness |
| `MatrixMultiplication` | 20 | Matrix Multiplication Tensors, Exponent `ω`, and Schönhage's Asymptotic Sum Inequality |
| `MatrixSecant` | 9 | Rank-One Singular Inclusion and Matrix Rank-Two Secant Geometry |
| `MultilinearRank` | 40 | Subset Flattenings, Determinantal Rank Loci, and the Carlini--Kleppe Theorem |
| `OrthogonalProjection` | 63 | Positive Semidefinite Bilinear Forms and Orthogonal Subspace Projections |
| `RankTwoSecant` | 20 | Higher-Order Smooth Cayley Charts and Unified Rank-Two Secant Geometry |
| `SegreCone` | 88 | Affine Segre Cones, Tensor Rank, Coordinate Identifiability, and Algebraic Terracini Space |
| `SegreSubmanifold` | 9 | Smooth Segre Submanifold, Hausdorff Dimension, and Smooth Terracini Formula |
| `SliceRank` | 90 | Slice Rank, Partition Rank, and the Sawin–Tao Antichain Theorem |
| `SliceSpace` | 46 | Three-Way Tensor Slice Spaces, Rank-One Spans, and Kruskal's Mode-One Bound |
| `SmoothLocus` | 33 | Smooth Submanifold Loci, Curve-Velocity Tangent Spaces, and Hausdorff Dimension |
| `Submodule` | 75 | Submodule Tensor Products, Orthogonal Complements, Mode Fibers, and Tensor Closure |
| `Submultiplicativity` | 28 | Indexed Tensor Bilinear Forms and Submultiplicativity |
| `Subrank` | 59 | Tensor Restriction, Subrank, Generic Subrank, and Zariski Irreducibility |
| `Symmetric` | 54 | Symmetric Tensors, Blockwise Symmetric Tensors, and Segre–Veronese Contractions |

### Tensor Annihilators, Dual Subspaces, Decomposable Tensors, and Disjoint-Union Factors

`PaperLib.LinearAlgebra.PiTensorProduct.Annihilator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Annihilator.lean) · 57 public theorems · 5 definitions · 975 lines

This module develops, under standard Lean axioms, the Galois duality between submodules of an indexed tensor product `⨂[R] i, V i` and submodules of the dual tensor product `⨂[R] i, Module.Dual R (V i)` induced by `PiTensorProduct.dualDistrib`, characterizes indexed decomposable tensors and decomposable rank-one submodules (together with exact bridges to and separation from binary `TensorProduct.IsDecomposable`), and analyzes slot annihilator subspaces across disjoint-union index types `ι₁ ⊕ ι₂`:

1. Dependent factor instances `Sum.instAddCommGroupElim` and `Sum.instModuleElim` on `Sum.elim V W x` for `x : ι₁ ⊕ ι₂`.
2. Tensor annihilators `PiTensorProduct.tensorAnnihilator` and dual subspaces `PiTensorProduct.dualSubspace` over a `CommSemiring`, their antitone `GaloisConnection` (`PiTensorProduct.dualSubspace_tensorAnnihilator_gc`), join-to-meet lattice laws, and contragredient naturality under `PiTensorProduct.braidCongr`.
3. Over a field with finite-dimensional factors, complementary `Module.finrank` identities, double-annihilator involutions, the bundled order isomorphism `PiTensorProduct.tensorAnnihilatorOrderIso`, duality bridges between `PiTensorProduct.slotSubspace` and `PiTensorProduct.annihilatorSubspace`, and predual braided compatibility via `Module.predualEquiv`.
4. Predicates `PiTensorProduct.IsDecomposable` (for arbitrary indexed families `⨂[R] i, V i`, genuinely distinct from binary `TensorProduct.IsDecomposable` on `M ⊗[R] N`) and `PiTensorProduct.IsDecomposableSubspace`, exact `Fin 2` agreement with `TensorProduct.IsDecomposable` via `PiTensorProduct.finTwoEquiv`, disjoint-union comparison across `PiTensorProduct.tmulEquivDep`, braided invariance, concrete `[Nontrivial]` positive, negative, and separation witnesses (empty index `IsEmpty ι`, `Fin 2 → K`, and `Fin 2 ⊕ Unit`), disjoint-union slot annihilators (`PiTensorProduct.annihilatorSubspace_sumElim_inl`, `PiTensorProduct.annihilatorSubspace_sumElim_inr`), and cofinite/infinite non-containment of one-dimensional dual subspaces in `PiTensorProduct.annihilatorSubspace`.

**Main declarations**

- `Sum.instAddCommGroupElim`, `Sum.instModuleElim`: additive commutative group and module instances on `Sum.elim V W x`.
- `PiTensorProduct.tensorAnnihilator`, `PiTensorProduct.tensorAnnihilator_def`, `PiTensorProduct.mem_tensorAnnihilator_iff`, `PiTensorProduct.dualSubspace`, `PiTensorProduct.dualSubspace_def`, `PiTensorProduct.mem_dualSubspace_iff`: tensor annihilator and dual subspace operations.
- `PiTensorProduct.dualSubspace_tensorAnnihilator_gc`, `PiTensorProduct.le_dualSubspace_iff_le_tensorAnnihilator`, `PiTensorProduct.tensorAnnihilator_anti`, `PiTensorProduct.dualSubspace_anti`, `PiTensorProduct.le_dualSubspace_tensorAnnihilator`, `PiTensorProduct.le_tensorAnnihilator_dualSubspace`, `PiTensorProduct.tensorAnnihilator_sup`, `PiTensorProduct.dualSubspace_sup`, `PiTensorProduct.tensorAnnihilator_iSup`, `PiTensorProduct.dualSubspace_iSup`, `PiTensorProduct.tensorAnnihilator_bot`, `PiTensorProduct.dualSubspace_bot`, `PiTensorProduct.dualDistrib_braidCongr_dualMap_symm_apply`, `PiTensorProduct.map_braidCongr_dualSubspace_of_dualMap_symm`, `PiTensorProduct.map_braidCongr_tensorAnnihilator_of_dualMap_symm`: antitone Galois connection, lattice laws, and contragredient braided naturality.
- `PiTensorProduct.finrank_add_finrank_tensorAnnihilator`, `PiTensorProduct.finrank_dualSubspace_add_finrank`, `PiTensorProduct.dualSubspace_tensorAnnihilator`, `PiTensorProduct.tensorAnnihilator_dualSubspace`, `PiTensorProduct.tensorAnnihilator_inj`, `PiTensorProduct.tensorAnnihilatorOrderIso`, `PiTensorProduct.tprod_mem_slotSubspace`, `PiTensorProduct.annihilatorSubspace_eq_dualSubspace_slotSubspace`, `PiTensorProduct.tensorAnnihilator_annihilatorSubspace`, `PiTensorProduct.annihilatorSubspace_le_iff_tensorAnnihilator_le_slotSubspace`, `PiTensorProduct.finrank_tensorAnnihilator_eq_one`, `PiTensorProduct.dualDistrib_braidCongr_apply`, `PiTensorProduct.map_braidCongr_tensorAnnihilator`: finite-dimensional annihilator duality, slot-subspace bridges, and predual braiding.
- `PiTensorProduct.IsDecomposable`, `PiTensorProduct.isDecomposable_def`, `PiTensorProduct.isDecomposable_iff`, `PiTensorProduct.isDecomposable_tprod`, `PiTensorProduct.IsDecomposable.zero`, `PiTensorProduct.IsDecomposable.smul`, `PiTensorProduct.IsDecomposable.map_braidCongr`, `PiTensorProduct.isDecomposable_iff_tensorProduct_finTwoEquiv`, `PiTensorProduct.isDecomposable_finTwoEquiv_symm_iff`, `PiTensorProduct.IsDecomposable.tensorProduct_tmulEquivDep_symm`, `PiTensorProduct.isDecomposable_tmulEquivDep_iff`, `PiTensorProduct.IsDecomposableSubspace`, `PiTensorProduct.isDecomposableSubspace_iff`, `PiTensorProduct.isDecomposableSubspace_span_tprod`, `PiTensorProduct.IsDecomposableSubspace.map_braidCongr`, `PiTensorProduct.not_isDecomposable_zero_of_isEmpty`, `PiTensorProduct.not_isDecomposable_tprod_add_tprod_of_basis`, `PiTensorProduct.not_isDecomposable_fin_two`, `PiTensorProduct.exists_tensorProduct_isDecomposable_and_not_isDecomposable_tmulEquivDep`, `PiTensorProduct.isDecomposableSubspace_span_single_fin_two`, `PiTensorProduct.not_isDecomposableSubspace_bot`: indexed decomposable tensors, bridges to `TensorProduct.IsDecomposable`, decomposable rank-one submodules, and separation witnesses.
- `PiTensorProduct.annihilatorSubspace_sumElim_inl`, `PiTensorProduct.annihilatorSubspace_sumElim_inr`, `PiTensorProduct.finite_le_annihilatorSubspace`, `PiTensorProduct.eventually_cofinite_not_le_annihilatorSubspace`, `PiTensorProduct.infinite_not_le_annihilatorSubspace`: disjoint-union slot annihilators and cofinite/infinite non-containment.

**Literature-linked results**

- *theorem, close match* — Characterization of decomposable tensors and subspaces, non-decomposability of e₁⊗f₁ + e₂⊗f₂, and finiteness of slot annihilators containing a fixed subspace. (4 declarations; Greub 1978; Landsberg 2012)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Asymptotic Tensor Rank for Coordinate 3-Tensors

`PaperLib.LinearAlgebra.PiTensorProduct.AsymptoticRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/AsymptoticRank.lean) · 15 public theorems · 5 definitions · 573 lines

This module develops Strassen's asymptotic tensor rank `PaperLib.PiTensorProduct.asymptoticTriRank` for coordinate 3-tensors `X × Y × Z → R` over finite coordinate sets and commutative semirings via Fekete's lemma (`Submultiplicative.lim`) under standard Lean axioms, establishing:

1. Convergence `tendsto_asymptoticTriRank` and bounds `(triRank R (T^{\otimes m}))^(1/m)`.
2. Invariance under coordinate isomorphism `TriIso` and cyclic rotation `triRotate`, submultiplicativity under Kronecker products `triKron`, homogeneity `asymptoticTriRank_triTensorPow`, monotonicity under Strassen restriction `TriRestrictsTo`, copy-sum scaling `asymptoticTriRank_triCopySum_le`, and direct-sum subadditivity `asymptoticTriRank_triDirectSum_le`.
3. Nonzero lower bound `1 ≤ asymptoticTriRank R T` over nontrivial domains without zero divisors, and exact evaluation `asymptoticTriRank F (M ⊙ ⟨1,1,1⟩) = M` over fields.

**Main definitions**

- `PaperLib.PiTensorProduct.asymptoticTriRank`: Strassen's asymptotic tensor rank `lim_{n → ∞} R(T^{\otimes n})^{1/n}` defined via Fekete's lemma.

**Main results**

- `PaperLib.PiTensorProduct.submultiplicative_triRank`: submultiplicativity of `n ↦ triRank R (T^{\otimes n})`.
- `PaperLib.PiTensorProduct.tendsto_asymptoticTriRank`, `PaperLib.PiTensorProduct.asymptoticTriRank_le_triRank_rpow`, `PaperLib.PiTensorProduct.asymptoticTriRank_le_triRank`: convergence and finite-power upper bounds.
- `PaperLib.PiTensorProduct.TriIso.asymptoticTriRank_eq`, `PaperLib.PiTensorProduct.asymptoticTriRank_triRotate`, `PaperLib.PiTensorProduct.asymptoticTriRank_triKron_le`, `PaperLib.PiTensorProduct.asymptoticTriRank_triTensorPow`, `PaperLib.PiTensorProduct.asymptoticTriRank_le_of_triRestrictsTo`: invariance and algebraic properties.
- `PaperLib.PiTensorProduct.asymptoticTriRank_triCopySum_le`, `PaperLib.PiTensorProduct.asymptoticTriRank_triDirectSum_le`, `PaperLib.PiTensorProduct.one_le_asymptoticTriRank_of_ne_zero`, `PaperLib.PiTensorProduct.asymptoticTriRank_triCopySum_unit`: direct-sum subadditivity and lower bounds.

**Sources**: [Strassen 1987](https://doi.org/10.1515/crll.1987.375-376.406), *Relative bilinear complexity and matrix multiplication*; [Strassen 1988](https://doi.org/10.1515/crll.1988.384.102), *The asymptotic spectrum of tensors*; [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*


### Indexed Tensor Products: Constant Pure Tensors, Dual Evaluation, Slot Insertion, and Rank

`PaperLib.LinearAlgebra.PiTensorProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Basic.lean) · 54 public theorems · 8 definitions · 708 lines

This module develops foundational algebraic infrastructure for indexed tensor products `⨂[R] i : ι, M i` (`PiTensorProduct`) and homogeneous tensor powers `⨂[R]^k M` (`TensorPower`) over commutative semirings and fields:

1. Constant pure tensors `PiTensorProduct.tprodConst` over arbitrary index types and diagonal homogeneous tensor powers `TensorPower.tprodPow` inside `⨂[R]^k M`, together with zero, scalar homogeneity, factor reindexing, universal lift evaluation, and diagonal functoriality.
2. Universal multilinear lifting uniqueness (`PiTensorProduct.existsUnique_linearMap_tprod_eq`) and functorial map uniqueness (`PiTensorProduct.linearMap_eq_map_of_tprod_eq`, `PiTensorProduct.existsUnique_linearMap_map_tprod_eq`).
3. Canonical multilinear dual evaluation `PiTensorProduct.algebraicDualEval` into `R`-multilinear forms on `∀ i, Module.Dual R (B i)`, built from `PiTensorProduct.elemAlgebraicDualForm` and `PiTensorProduct.elemAlgebraicDualMultilinear`, and bridged to `PiTensorProduct.dualDistrib` via `PiTensorProduct.algebraicDualEval_eq_dualDistrib_tprod`.
4. Complementary-set extension lemmas for `Function.subtypeNeLift`, the single-slot insertion linear equivalence `PiTensorProduct.singleSlotInsertEquiv`, the binary indexed tensor product equivalence `PiTensorProduct.finTwoEquiv`, and the factorization bridge connecting `TauCeti`'s `PiTensorProduct.finConsEquiv` at `n = 1` with `PiTensorProduct.finTwoEquiv.symm`.
5. Canonical finite function-space tensor equivalences (`PiTensorProduct.piFunEquiv`), nonvanishing of pure tensors of nonzero vectors over fields (`PiTensorProduct.tprod_ne_zero_pi_tensor_product`), and the finite free rank product formula (`PiTensorProduct.finrank_piTensorProduct`).

**Main declarations**

- `PiTensorProduct.tprodConst`, `PiTensorProduct.tprodConst_def`, `PiTensorProduct.tprodConst_zero`, `PiTensorProduct.tprodConst_smul`, `PiTensorProduct.reindex_tprodConst`, `PiTensorProduct.lift_tprodConst`, `PiTensorProduct.map_tprodConst`: constant pure tensors `⨂ₜ[R] _ : ι, x` and their algebraic API.
- `TensorPower.tprodPow`, `TensorPower.tprodPow_def`, `TensorPower.tprodPow_eq_tprodConst`, `TensorPower.tprodPow_zero`, `TensorPower.tprodPow_smul`, `TensorPower.reindex_tprodPow`, `TensorPower.lift_tprodPow`, `TensorPower.map_tprodPow`: diagonal homogeneous tensor powers in `⨂[R]^k M`.
- `PiTensorProduct.existsUnique_linearMap_tprod_eq`, `PiTensorProduct.linearMap_eq_map_of_tprod_eq`, `PiTensorProduct.existsUnique_linearMap_map_tprod_eq`: uniqueness of universal linear lifts and factorwise tensor maps.
- `PiTensorProduct.elemAlgebraicDualForm`, `PiTensorProduct.elemAlgebraicDualMultilinear`, `PiTensorProduct.algebraicDualEval`, `PiTensorProduct.algebraicDualEval_tprod_eq`, `PiTensorProduct.algebraicDualEval_eq_dualDistrib_tprod`: canonical evaluation into multilinear forms on factorwise duals and compatibility with `PiTensorProduct.dualDistrib`.
- `Function.subtypeNeLift_compl_self`, `Function.subtypeNeLift_compl_of_ne`, `Function.subtypeNeLift_restriction_eq_update`, `Function.update_subtypeNeLift_self`, `Function.subtypeNeLift_coe`: evaluation and update identities for `Function.subtypeNeLift` on singleton complements `{j}ᶜ`.
- `PiTensorProduct.singleSlotInsertEquiv`, `PiTensorProduct.singleSlotInsertEquiv_def`, `PiTensorProduct.singleSlotInsertEquiv_tmul_tprod`, `PiTensorProduct.singleSlotInsertEquiv_tmul_tprod_restriction`, `PiTensorProduct.singleSlotInsertEquiv_symm_tprod`, `PiTensorProduct.singleSlotInsertEquiv_self_tmul_tprod`, `PiTensorProduct.singleSlotInsertEquiv_map_apply`: single-slot insertion linear equivalence.
- `PiTensorProduct.instSubsingletonComplZeroFinTwo`, `PiTensorProduct.finTwoEquiv`, `PiTensorProduct.finTwoEquiv_def`, `PiTensorProduct.finTwoEquiv_tprod`, `PiTensorProduct.finTwoEquiv_symm_tmul`, `PiTensorProduct.finTwoEquiv_map_apply`, `PiTensorProduct.finTwoEquiv_symm_eq_finConsEquiv`, `PiTensorProduct.finConsEquiv_one_eq_finTwoEquiv_symm`: binary `Fin 2`-indexed tensor product equivalence and bridge to `PiTensorProduct.finConsEquiv`.
- `PiTensorProduct.piFunEquiv`, `PiTensorProduct.piFunEquiv_def`, `PiTensorProduct.piFunEquiv_tprod_apply`, `PiTensorProduct.piFunEquiv_symm_single`, `PiTensorProduct.piFunEquiv_symm_apply`: canonical finite function-space tensor equivalence.
- `PiTensorProduct.tprod_ne_zero_pi_tensor_product`, `PiTensorProduct.tprodConst_ne_zero`, `TensorPower.tprodPow_ne_zero`, `PiTensorProduct.finrank_piTensorProduct`, `PiTensorProduct.finrank_piTensorProduct_of_finrank_eq_two`, `PiTensorProduct.finrank_piTensorProduct_dual_of_finrank_eq_two`, `PiTensorProduct.exists_nontrivial_tprodPow_ne_zero_and_finrank_eq_four`: pure-tensor nonvanishing, finite free rank product formulas, and nontriviality witness.

**Literature-linked results**

- *theorem, exact match* — Nonvanishing of pure tensors of nonzero vectors over fields and product dimension formula dim(⨂_i M_i) = ∏_i dim(M_i). (2 declarations; Greub 1978; Lang 2002)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Uniqueness of Rank-`(L, L, 1)` Block Term Decompositions

`PaperLib.LinearAlgebra.PiTensorProduct.BlockTermUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/BlockTermUniqueness.lean) · 23 public theorems · 5 definitions · 1,416 lines

Flags: 1 formalization caveat

This module develops block concatenation (`Matrix.blockConcat`), block Kruskal rank (`Matrix.blockKruskalRank`), mode-3 slice tensors of rank-`(L, L, 1)` block term decompositions (`Matrix.btdSlice`), essential uniqueness (`Matrix.IsEssentiallyUniqueBTD`), invertible block factor recovery (`Matrix.exists_factor_units_of_mul_transpose_eq`), and all five uniqueness theorems of De Lathauwer (2008, Part II, SIAM J. Matrix Anal. Appl. 30(3), 1022–1066) in Lean with standard axioms, together with concrete `L = 2, R = 2` positive and sharpness witnesses over `ℚ`.

**Main declarations**

- `Matrix.blockConcat`, `Matrix.blockConcat_def`, `Matrix.blockConcat_apply`.
- `Matrix.blockKruskalRank`, `Matrix.blockKruskalRank_def`, `Matrix.blockKruskalRank_le_card`, `Matrix.linearIndependent_of_card_le_blockKruskalRank`, `Matrix.le_blockKruskalRank_iff`, `Matrix.blockKruskalRank_eq_card_iff`, `Matrix.linearIndependent_col_of_one_le_blockKruskalRank`, `Matrix.blockKruskalRank_eq_kruskalRank`, `Matrix.rank_blockConcat_ge_min_blockKruskalRank`.
- `Matrix.btdSlice`, `Matrix.btdSlice_def`, `Matrix.btdSlice_apply`, `Matrix.btdSlice_transpose`.
- `Matrix.IsEssentiallyUniqueBTD`, `Matrix.isEssentiallyUniqueBTD_iff`, `Matrix.isEssentiallyUniqueBTD_swap`, `Matrix.exists_factor_units_of_mul_transpose_eq`.
- `Matrix.isEssentiallyUniqueBTD_of_full_col_rank`, `Matrix.isEssentiallyUniqueBTD_of_kruskal`, `Matrix.isEssentiallyUniqueBTD_of_full_C`, `Matrix.isEssentiallyUniqueBTD_of_full_A`, `Matrix.isEssentiallyUniqueBTD_of_full_B`.
- `Matrix.exists_isEssentiallyUniqueBTD_fin_two_rat`, `Matrix.exists_not_isEssentiallyUniqueBTD_fin_two_rat`.

**Literature-linked results**

- *theorem, exact match* — De Lathauwer and Sørensen–De Lathauwer uniqueness theorems for rank-(L, L, 1) block term decompositions under Kruskal and full-column-rank hypotheses. (6 declarations; De Lathauwer 2008; Sørensen & De Lathauwer 2015)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [De Lathauwer 2008](https://doi.org/10.1137/070690729), *Decompositions of a Higher-Order Tensor in Block Terms—Part II: Definitions and Uniqueness*; [Sørensen & De Lathauwer 2015](https://doi.org/10.1137/140956853), *Coupled Canonical Polyadic Decompositions and (Coupled) Decompositions in Multilinear Rank-(L_r,n,L_r,n,1) Terms—Part I: Uniqueness*


### Compositions, Subset and Block Insertions, and Braided Tensor Equivalences

`PaperLib.LinearAlgebra.PiTensorProduct.Braid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Braid.lean) · 59 public theorems · 15 definitions · 844 lines

This module develops block-reordering combinatorics on Mathlib's canonical `Composition m`, subset and sigma-block insertion linear equivalences on indexed tensor products, reflexive predual and index-transport linear equivalences, and braided tensor product equivalences together with their action on projective slot annihilator subspaces:

1. Block-reordering equivalence `Composition.EquivUpToReordering` directly on `Composition m`, double-indexed slot fibers (`Composition.SlotIndex`, `Composition.jSlots`, `Composition.ComplSlotIndex`), slot and fiber bijections (`Composition.reorderSlotEquiv`, `Composition.reorderComplSlotEquiv`, `Composition.blockFiberEquiv`, `Composition.blockEquivOfSlotEquiv`), block-size multisets `Composition.blocksMultiset`, characterizations via `Multiset` equality and `Nat.Partition.ofComposition`, and separating nontriviality witnesses.
2. Subset insertion equivalences `PiTensorProduct.subsetInsertEquiv`, sigma-block splitting equivalences `PiTensorProduct.sigmaBlockSplitEquiv`, and sigma-block insertion equivalences `PiTensorProduct.blockInsertEquiv`, together with pure-tensor formulas and compatibility with `TauCeti`'s `PiTensorProduct.sigmaEquiv`.
3. Index-transport equivalences `LinearEquiv.castIndex`, reflexive predual equivalences `Module.predualEquiv`, projective-space submodule transport `Projectivization.submodule_mapEquiv` for `Projectivization.mapEquiv` (reusing `TauCeti`'s `Projectivization.submodule_map`), and braided tensor product equivalences `PiTensorProduct.braidCongr` with groupoid functoriality and compatibility with `PiTensorProduct.annihilatorSubspace`.

**Main declarations**

- `Composition.ext_iff_blocksFun`, `Composition.blocksFun_eq_of_length_eq_one`, `Composition.EquivUpToReordering`, `Composition.equivUpToReordering_iff`, `Composition.EquivUpToReordering.refl`, `Composition.EquivUpToReordering.symm`, `Composition.EquivUpToReordering.trans`, `Composition.EquivUpToReordering.length_eq`, `Composition.EquivUpToReordering.sum_eq`: block-wise extensionality and block-reordering equivalence on `Composition`.
- `Composition.SlotIndex`, `Composition.card_slotIndex`, `Composition.jSlots`, `Composition.mem_jSlots_iff`, `Composition.ComplSlotIndex`, `Composition.reorderSlotEquiv`, `Composition.reorderComplSlotEquiv`, `Composition.blockFiberEquiv`, `Composition.blockEquivOfSlotEquiv`, `Composition.blockEquivOfSlotEquiv_apply_fst`, `Composition.blockEquivOfSlotEquiv_symm_apply_fst`, `Composition.equivUpToReordering_of_slotEquiv`: double-indexed slot types and fiber descent.
- `Composition.blocksMultiset`, `Composition.blocksMultiset_def`, `Composition.blocksMultiset_eq_map`, `Composition.pos_of_mem_blocksMultiset`, `Composition.sum_blocksMultiset`, `Composition.count_blocksMultiset`, `Composition.equivUpToReordering_iff_blocksMultiset_eq`, `Composition.equivUpToReordering_iff_ofComposition_eq`, `Composition.ones_length_ne_one`, `Composition.not_equivUpToReordering_single_ones`, `Composition.exists_ne_and_equivUpToReordering`: block-size multisets, `Nat.Partition` characterization, and non-vacuity/non-tautology witnesses.
- `PiTensorProduct.subsetInsertEquiv`, `PiTensorProduct.subsetInsertEquiv_def`, `PiTensorProduct.subsetInsertEquiv_symm_tprod`, `PiTensorProduct.subsetInsertEquiv_tmul_tprod`, `PiTensorProduct.sigmaBlockSplitEquiv`, `PiTensorProduct.blockInsertEquiv`, `PiTensorProduct.blockInsertEquiv_def`, `PiTensorProduct.blockInsertEquiv_symm_tprod`, `PiTensorProduct.blockInsertEquiv_tmul_tprod`, `PiTensorProduct.blockInsertEquiv_self_tmul_tprod`, `PiTensorProduct.blockInsertEquiv_symm_sigmaEquiv_tprod`, `PiTensorProduct.sigmaEquiv_trans_blockInsertEquiv_symm`: subset and block insertion equivalences and their `PiTensorProduct.sigmaEquiv` compatibility.
- `LinearEquiv.castIndex`, `Module.predualEquiv`, `Module.predualEquiv_def`, `Projectivization.submodule_mapEquiv`, `PiTensorProduct.mem_dualAnnihilator_mapEquiv_predualEquiv_iff`, `PiTensorProduct.braidCongr`, `PiTensorProduct.braidCongr_def`, `PiTensorProduct.apply_castIndex_symm_apply`, `PiTensorProduct.braidCongr_refl`, `PiTensorProduct.braidCongr_trans`, `PiTensorProduct.braidCongr_symm`, `PiTensorProduct.map_braidCongr_annihilatorSubspace`: index transport, reflexive preduals, projective line submodule transport, and braided tensor equivalences.

**Literature-linked results**

- *theorem, close match* — Functoriality and action on pure tensors and slot annihilator subspaces for braided tensor-product isomorphisms. (3 declarations; Greub 1978)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cayley's $2 \times 2 \times 2$ Hyperdeterminant Pencil and Smooth Summand Recovery

`PaperLib.LinearAlgebra.PiTensorProduct.CayleyPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/CayleyPencil.lean) · 51 public theorems · 21 definitions · 1,043 lines

This module develops coordinate multilinear dual contractions, Cayley's $2 \times 2 \times 2$ hyperdeterminant quadratic pencil, its alternating bilinear discriminant factorization, and smooth rational-and-square-root summand recovery for higher-order rank-two coordinate tensors:

1. Coordinate multilinear dual contractions `PiTensorProduct.coordDualEval` together with single-slot, two-slot, and three-slot specializations `PiTensorProduct.slotProjEval`, `PiTensorProduct.twoSlotProjEval`, and `PiTensorProduct.cayleyDual`, their exact evaluation on `PiTensorProduct.coordSegreMap`, and their $C^\infty$ smoothness.
2. Cayley's $2 \times 2 \times 2$ quadratic pencil coefficients `PiTensorProduct.cayleyQuadA`, `PiTensorProduct.cayleyQuadB`, `PiTensorProduct.cayleyQuadC`, discriminant `PiTensorProduct.cayleyDisc`, and alternating branch bilinear form `PiTensorProduct.cayleyBranchBilin`, satisfying skew-symmetry (`PiTensorProduct.cayleyBranchBilin_swap`) and the discriminant square identity $\Delta(P(x) + P(y)) = B(P(x), P(y))^2$ (`PiTensorProduct.cayleyDisc_add_coordSegreMap`).
3. Signed square-root decoupling roots (`PiTensorProduct.cayleyQuadSqrt`, `PiTensorProduct.cayleyRootLeft`, `PiTensorProduct.cayleyRootRight`, `PiTensorProduct.cayleyRootSlotOne`), slice contractions (`PiTensorProduct.cayleySliceVX`, `PiTensorProduct.cayleySliceWX`, `PiTensorProduct.cayleyNormZX`), recovered rank-one summands `PiTensorProduct.cayleyRecLeft` and `PiTensorProduct.cayleyRecRight`, the open domain `PiTensorProduct.cayleyValidSet` (`PiTensorProduct.isOpen_cayleyValidSet`), $C^\infty$ smoothness on `cayleyValidSet` (`PiTensorProduct.contDiffOn_cayleyRecLeft`, `PiTensorProduct.contDiffOn_cayleyRecRight`), exact summand recovery (`PiTensorProduct.cayleyRecover_coordSegreMap`), and basepoint validity at biorthogonal anchors (`PiTensorProduct.cayleyBasepoint_valid`).

**Main declarations**

- `PiTensorProduct.coordDualEval`, `PiTensorProduct.slotProjEval`, `PiTensorProduct.twoSlotProjEval`, `PiTensorProduct.cayleyDual`: coordinate multilinear dual contractions and their single-slot, two-slot, and three-slot specializations.
- `PiTensorProduct.cayleyQuadA`, `PiTensorProduct.cayleyQuadB`, `PiTensorProduct.cayleyQuadC`, `PiTensorProduct.cayleyDisc`, `PiTensorProduct.cayleyBranchBilin`, `PiTensorProduct.cayleyBranchBilin_swap`, `PiTensorProduct.cayleyDisc_add_coordSegreMap`: Cayley's $2 \times 2 \times 2$ pencil coefficients, discriminant, and alternating bilinear square factorization.
- `PiTensorProduct.cayleyQuadSqrt`, `PiTensorProduct.cayleyRootLeft`, `PiTensorProduct.cayleyRootRight`, `PiTensorProduct.cayleyNumX1`, `PiTensorProduct.cayleyDenX1`, `PiTensorProduct.cayleyRootSlotOne`, `PiTensorProduct.cayleySliceVX`, `PiTensorProduct.cayleySliceWX`, `PiTensorProduct.cayleyNormZX`: signed quadratic roots and decoupled slice contractions.
- `PiTensorProduct.cayleyRecLeft`, `PiTensorProduct.cayleyRecRight`, `PiTensorProduct.cayleyValidSet`, `PiTensorProduct.isOpen_cayleyValidSet`, `PiTensorProduct.contDiffOn_cayleyRecLeft`, `PiTensorProduct.contDiffOn_cayleyRecRight`, `PiTensorProduct.cayleyRecover_coordSegreMap`, `PiTensorProduct.cayleyBasepoint_valid`, `PiTensorProduct.exists_nontrivial_cayleyValidSet`: smooth summand recovery maps, open validity locus, exact algebraic recovery, basepoint regularity, and nontriviality witness.

**Literature-linked results**

- *theorem, close match* — Smoothness and exact two-summand recovery on the open nondegenerate Cayley-discriminant locus of rank-2 tensors. (5 declarations; Gelfand, Kapranov & Zelevinsky 1994; de Silva & Lim 2008; Landsberg 2012)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


### Hausdorff Dimension Bounds for Two-Slot Collinear Rank-Two Tensor Loci

`PaperLib.LinearAlgebra.PiTensorProduct.CollinearLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/CollinearLocus.lean) · 3 public theorems · 4 definitions · 457 lines

This module establishes the Hausdorff dimension upper bounds for two-slot collinear rank-at-most-two coordinate tensor loci and for the full collinear decomposition locus $\Sigma_2^{\le 2}(\kappa)$ in tensor order $|\iota| > 2$:

1. For any distinct slots $i_0 \neq i_1$ in a finite index set $\iota$ and nonempty finite factor index sets $(\kappa_i)_{i \in \iota}$, normalizing nondegenerate two-slot collinear sums at an anchor tuple $c \in \prod_{i \notin \{i_0, i_1\}} \kappa_i$ and a pivot pair $(w_0, z_0)$ in $\kappa_{i_0}$ covers `{T | IsTwoSlotCollinearRankTwo ℝ κ i₀ i₁ T}` by `coordSegreCone ℝ κ` and finitely many smooth polynomial images of real parameter spaces of dimension at most $\sum_{i \in \iota} (|\kappa_i| - 1) + |\kappa_{i_0}| + |\kappa_{i_1}| - 1$, yielding the Hausdorff dimension bound `PiTensorProduct.dimH_isTwoSlotCollinearRankTwo_le`.
2. When $|\iota| > 2$ and $|\kappa_i| \ge 2$ for every $i \in \iota$, a third slot $i_2 \notin \{i_0, i_1\}$ contributes $|\kappa_{i_2}| - 1 \ge 1$, so the collinear decomposition locus `PiTensorProduct.coordCollinearDecompLocus ℝ κ` and its Euclidean counterpart have Hausdorff dimension strictly smaller than `PiTensorProduct.rankTwoDim κ` (`PiTensorProduct.dimH_coordCollinearDecompLocus_lt_rankTwoDim`, `PiTensorProduct.dimH_euclideanCollinearDecompLocus_lt_rankTwoDim`).

**Main declarations**

- `PiTensorProduct.dimH_isTwoSlotCollinearRankTwo_le`: Hausdorff dimension bound $\dim_{\mathrm{H}} \{T \mid \mathrm{IsTwoSlotCollinearRankTwo}\ \mathbb{R}\ \kappa\ i_0\ i_1\ T\} \le \sum_{i \in \iota} (|\kappa_i| - 1) + |\kappa_{i_0}| + |\kappa_{i_1}| - 1$ for $i_0 \neq i_1$.
- `PiTensorProduct.dimH_coordCollinearDecompLocus_lt_rankTwoDim`, `PiTensorProduct.dimH_euclideanCollinearDecompLocus_lt_rankTwoDim`: strict Hausdorff dimension inequality $\dim_{\mathrm{H}} \Sigma_2^{\le 2}(\kappa) < d_2(\kappa)$ when $|\iota| > 2$ and $|\kappa_i| \ge 2$.

**Literature-linked results**

- *theorem, close match* — Strict Hausdorff dimension upper bounds for two-slot collinear rank-≤ 2 loci inside higher-order tensor spaces. (3 declarations; Mattila 1995; Landsberg 2012; de Silva & Lim 2008)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


### Multilinear Slot Contractions, Projectivizations, and Slot Annihilator Subspaces

`PaperLib.LinearAlgebra.PiTensorProduct.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Contraction.lean) · 37 public theorems · 4 definitions · 768 lines

This module develops multilinear single-slot contraction operators, infinitude properties of projectivizations over infinite division rings, and projective slot subspaces and slot annihilator subspaces inside indexed tensor products `⨂[K] i, V i` and `⨂[K] i, Module.Dual K (V i)`:

1. Single-slot contraction maps `PiTensorProduct.contraction` (bundled linearly in the contracting vector as `PiTensorProduct.contractionLinear`), their pure-tensor and insertion evaluation rules, adjointness with `PiTensorProduct.singleSlotInsertEquiv` under `PiTensorProduct.dualDistrib`, expansion along a finite dual basis, and surjectivity for nonzero vectors over semifields with a projective slot module.
2. Representative membership (`Projectivization.rep_mem_submodule`), `2`-dimensional basis extension (`Projectivization.exists_basis_fin_two_zero_eq_rep`), and nontriviality/infinitude of projective spaces of rank at least `2` over division rings (`Projectivization.instInfinite`, `Projectivization.nontrivial_of_two_le_finrank`, `Projectivization.infinite_of_two_le_finrank`).
3. Projective slot subspaces `PiTensorProduct.slotSubspace` and slot annihilator subspaces `PiTensorProduct.annihilatorSubspace` attached to a slot `j : ι` and a projective line `ℓ : ℙ K (V j)`, their kernel characterizations via `PiTensorProduct.contraction`, pure-tensor span descriptions, duality preimage identity under `PiTensorProduct.dualDistrib`, dimension `2 ^ (Fintype.card ι - 1)` when all factors have dimension `2`, disjointness for distinct lines, contraction-image compatibility across distinct slots, and nontrivial positive/negative witnesses on `Fin 2 → K`.

**Main declarations**

- `PiTensorProduct.contraction`, `PiTensorProduct.contraction_def`, `PiTensorProduct.contraction_singleSlotInsertEquiv_tmul`, `PiTensorProduct.contraction_tprod`, `PiTensorProduct.contractionLinear`, `PiTensorProduct.contractionLinear_def`, `PiTensorProduct.contractionLinear_apply`, `PiTensorProduct.contraction_zero`, `PiTensorProduct.contraction_add`, `PiTensorProduct.contraction_smul`: single-slot contraction maps and their linearity in the contracting vector.
- `PiTensorProduct.dualDistrib_contraction_apply`, `PiTensorProduct.sum_singleSlotInsertEquiv_dualBasis_tmul_contraction`, `PiTensorProduct.contraction_surjective`: duality adjointness, finite dual-basis expansion, and surjectivity of slot contractions.
- `Projectivization.rep_mem_submodule`, `Projectivization.instInfinite`, `Projectivization.nontrivial_of_two_le_finrank`, `Projectivization.infinite_of_two_le_finrank`, `Projectivization.exists_basis_fin_two_zero_eq_rep`: representative membership, infinitude, and `2`-dimensional basis extension in projective spaces.
- `PiTensorProduct.ker_lid_comp_map_eq_range_mapIncl`, `PiTensorProduct.dualAnnihilator_submodule_eq_ker_eval`, `PiTensorProduct.slotSubspace`, `PiTensorProduct.slotSubspace_def`, `PiTensorProduct.annihilatorSubspace`, `PiTensorProduct.annihilatorSubspace_def`: projective slot subspaces and slot annihilator subspaces.
- `PiTensorProduct.ker_contraction_eq_annihilatorSubspace`, `PiTensorProduct.ker_contraction_rep_eq_annihilatorSubspace`, `PiTensorProduct.ker_contraction_eq_annihilatorSubspace_mk`, `PiTensorProduct.ker_contraction_eq_ker_contraction_of_mem_submodule`, `PiTensorProduct.mem_annihilatorSubspace_iff`, `PiTensorProduct.mem_annihilatorSubspace_iff_contraction_rep`, `PiTensorProduct.tprod_mem_annihilatorSubspace`, `PiTensorProduct.mem_slotSubspace_iff`, `PiTensorProduct.slotSubspace_eq_span`, `PiTensorProduct.annihilatorSubspace_eq_span`, `PiTensorProduct.annihilatorSubspace_eq_comap_dualAnnihilator`, `PiTensorProduct.finrank_annihilatorSubspace_of_finrank_eq_two`, `PiTensorProduct.annihilatorSubspace_inf_eq_bot_of_ne`, `PiTensorProduct.map_contraction_annihilatorSubspace_of_ne`: kernel, membership, span, duality, dimension, disjointness, and contraction-image laws.
- `PiTensorProduct.exists_ne_zero_mem_slotSubspace_fin_two`, `PiTensorProduct.exists_notMem_slotSubspace_fin_two`, `PiTensorProduct.exists_ne_zero_mem_annihilatorSubspace_fin_two`, `PiTensorProduct.exists_notMem_annihilatorSubspace_fin_two`: `[Nontrivial]` positive and negative membership witnesses on `Fin 2 → K`.

**Literature-linked results**

- *theorem, close match* — Identification of contraction kernels with slot annihilator subspaces and disjointness across distinct slots. (3 declarations; Greub 1978; Landsberg 2012)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Coordinate 3-Tensors, Tensor Rank, and Strassen Restriction

`PaperLib.LinearAlgebra.PiTensorProduct.CoordinateTriTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/CoordinateTriTensor.lean) · 88 public theorems · 27 definitions · 1,427 lines

This module develops coordinate 3-tensors `X × Y × Z → R` over finite index types and commutative semirings together with Strassen's restriction preorder under standard Lean axioms:

1. Coordinate bridge (`PaperLib.PiTensorProduct.triMode`, `PaperLib.PiTensorProduct.triPack`, `PaperLib.PiTensorProduct.triToPiFun`, `PaperLib.PiTensorProduct.triToPiFunEquiv`, `PaperLib.PiTensorProduct.piFunEquiv`) linking coordinate arrays `X × Y × Z → R` to `⨂[R] i : Fin 3, (triMode X Y Z i → R)`.
2. Algebraic 3-tensor operations: binary and indexed direct sums (`triDirectSum`, `triSigmaDirectSum`, `triCopySum`), zeroing-out and coordinate subtensor restriction (`triZeroOut`, `triRestrictSub`), cyclic rotation (`triRotate`), Kronecker product and powers (`triKron`, `triTensorPow`), and relabeling isomorphism (`TriIso`).
3. Coordinate tensor rank (`HasTriRankAtMost`, `triRank`), correspondence with sums of pure tensors in `PiTensorProduct`, subadditivity, submultiplicativity, rotation and isomorphism invariance, flattening lower bounds over fields, and Strassen's restriction preorder (`TriRestrictsTo`).

**Main definitions**

- `PaperLib.PiTensorProduct.triMode`, `PaperLib.PiTensorProduct.triPack`, `PaperLib.PiTensorProduct.triToPiFun`, `PaperLib.PiTensorProduct.triToPiFunEquiv`, `PaperLib.PiTensorProduct.piFunEquiv`: coordinate 3-mode identification with indexed tensor products.
- `PaperLib.PiTensorProduct.triDirectSum`, `PaperLib.PiTensorProduct.triSigmaDirectSum`, `PaperLib.PiTensorProduct.triCopySum`, `PaperLib.PiTensorProduct.triZeroOut`, `PaperLib.PiTensorProduct.triRestrictSub`, `PaperLib.PiTensorProduct.triRotate`, `PaperLib.PiTensorProduct.triKron`, `PaperLib.PiTensorProduct.triTensorPow`, `PaperLib.PiTensorProduct.TriIso`: operations and isomorphism on coordinate 3-tensors.
- `PaperLib.PiTensorProduct.HasTriRankAtMost`, `PaperLib.PiTensorProduct.triRank`, `PaperLib.PiTensorProduct.TriRestrictsTo`: coordinate tensor rank and Strassen restriction preorder.

**Main results**

- `PaperLib.PiTensorProduct.hasTriRankAtMost_iff_exists_sum_tprod`: `HasTriRankAtMost` corresponds across `piFunEquiv` and `triToPiFun` to sums of `r` pure tensors `PiTensorProduct.tprod`.
- `PaperLib.PiTensorProduct.triRestrictsTo_iff_exists_map`: `TriRestrictsTo` corresponds across `piFunEquiv` and `triToPiFun` to factorwise linear maps `PiTensorProduct.map`.
- `PaperLib.PiTensorProduct.triRank_add_le`, `PaperLib.PiTensorProduct.triRank_triDirectSum_le`, `PaperLib.PiTensorProduct.triRank_triSigmaDirectSum_le`, `PaperLib.PiTensorProduct.triRank_triCopySum_le`, `PaperLib.PiTensorProduct.triRank_triRotate`, `PaperLib.PiTensorProduct.triRank_triKron_le`, `PaperLib.PiTensorProduct.TriIso.triRank_eq`, `PaperLib.PiTensorProduct.triRank_le_of_triRestrictsTo`: algebraic and restriction properties of coordinate tensor rank.
- `PaperLib.PiTensorProduct.le_triRank_of_diag_submatrix`, `PaperLib.PiTensorProduct.hasTriRankAtMost_iff_triRestrictsTo_unit`, `PaperLib.PiTensorProduct.triRank_triCopySum_unit`: flattening lower bound, unit-copy characterization, and exact rank of unit copy sums over fields.

**Sources**: [Strassen 1987](https://doi.org/10.1515/crll.1987.375-376.406), *Relative bilinear complexity and matrix multiplication*; [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*


### Zero-One Tensors, Primitive Box Tensors, and Mode Flattening Matrices

`PaperLib.LinearAlgebra.PiTensorProduct.FlatteningMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/FlatteningMatrix.lean) · 48 public theorems · 7 definitions · 634 lines

This module develops multi-mode `{0, 1}`-tensors (`PiTensorProduct.IsZeroOneTensor`), combinatorial box indicator and primitive tensors (`PiTensorProduct.rectTensor`, `PiTensorProduct.IsPrimitiveTensor`), mode slices (`PiTensorProduct.sliceTensor`), and coordinate mode flattening matrices (`PiTensorProduct.flatteningMatrix`), bridging coordinate flattening matrix rank to `PiTensorProduct.flatteningRank` and `PiTensorProduct.tensorRank`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PiTensorProduct.IsZeroOneTensor`: predicate asserting every entry of a coordinate tensor is `0` or `1`.
- `PiTensorProduct.rectTensor`: indicator tensor of a combinatorial product box `∏ i, Q i`.
- `PiTensorProduct.IsPrimitiveTensor`: predicate asserting a tensor equals `rectTensor Q` for nonempty factor sets `Q i`.
- `PiTensorProduct.sliceTensor`: mode-`j` coordinate slice obtained by fixing coordinate `j` to `x`.
- `PiTensorProduct.flatteningMatrix`: mode-`j` matricization `Matrix (∀ i : ({j}ᶜ : Set ι), X i) (X j) R` whose columns are the mode-`j` slices.

**Main results**

- `PiTensorProduct.rectTensor_eq_coordSegreMap`: expresses a box indicator tensor via `coordSegreMap` of single-mode indicators.
- `PiTensorProduct.IsPrimitiveTensor.tensorRank_eq_one` and `PiTensorProduct.IsZeroOneTensor.isPrimitiveTensor_of_tensorRank_eq_one`: exact rank-`1` characterization of primitive `{0, 1}`-tensors over fields.
- `PiTensorProduct.isZeroOne_flatteningMatrix_iff_isZeroOneTensor`, `PiTensorProduct.flatteningMatrix_rectTensor`, `PiTensorProduct.IsPrimitiveTensor.flatteningMatrix_isPrimitiveRect`, and `PiTensorProduct.isPrimitiveTensor_iff_isPrimitiveRect_flatteningMatrix`: flattening bridges for `{0, 1}`-valuedness, box indicators, and order-`2` primitivity.
- `PiTensorProduct.rank_flatteningMatrix_eq_flatteningRank`, `PiTensorProduct.rank_flatteningMatrix_le_tensorRank`, `PiTensorProduct.rank_flatteningMatrix_sliceTensor_le`, `PiTensorProduct.eq_zero_of_rank_flatteningMatrix_eq_zero`, `PiTensorProduct.rank_flatteningMatrix_le_card`, and `PiTensorProduct.rank_flatteningMatrix_fin_le`: rank identification with `flatteningRank`, lower bound on `tensorRank`, slice monotonicity, column-cardinality bound, and rank-`0` vanishing.

**Literature-linked results**

- *theorem, exact match* — Identification of coordinate flattening matrix rank with abstract mode flattening rank and the fundamental lower bound flatteningRank ≤ tensorRank. (3 declarations; Landsberg 2012; Hackbusch 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Kruskal's Column-Subset Rank Excess and Asymmetric Uniqueness Theorem

`PaperLib.LinearAlgebra.PiTensorProduct.KruskalAsymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/KruskalAsymmetric.lean) · 22 public theorems · 2 definitions · 1,382 lines

Flags: 1 formalization caveat

This module develops Kruskal's column-subset rank excess function $H_{AB}(s)$, Kruskal's rank lemma bounding $\mathrm{rank}(A\,\mathrm{diag}(d)\,B^{\mathsf{T}})$ from below, and Kruskal's asymmetric uniqueness theorem for $3$-way tensor decompositions over arbitrary fields (Kruskal 1977, *Linear Algebra Appl.* 18(2), 95–138, Rank Lemma on p. 121 and Theorem 4a on p. 126), together with rational witnesses separating the asymmetric criterion from the symmetric Kruskal bound $k_A + k_B + k_C \ge 2R + 2$.

**Main declarations**

- `Matrix.kruskalColExcess`, `Matrix.kruskalColExcess_def`, `Matrix.kruskalColExcess_of_card_lt`, `Matrix.kruskalColExcess_comm`, `Matrix.kruskalColExcess_zero`, `Matrix.kruskalColExcess_le_of_card_eq`, `Matrix.le_kruskalColExcess_iff`: Kruskal's column-subset rank excess $H_{AB}(s)$ and its Galois/lattice API.
- `Matrix.kruskalColExcess_ncard_le_rank_mul_diagonal_mul_transpose`, `Matrix.kruskalColExcess_le_rank_mul_diagonal_mul_transpose`, `Matrix.kruskalColExcess_rank_diagonal_le_rank_mul_diagonal_mul_transpose`: Kruskal's rank lemma $H_{AB}(\mathrm{wt}(d)) \le \mathrm{rank}(A\,\mathrm{diag}(d)\,B^{\mathsf{T}})$.
- `Matrix.min_kRank_le_rank_submatrix`, `Matrix.rank_le_rank_submatrix_add_card_sub`, `Matrix.kruskalColExcess_eq_of_le_kRank`, `Matrix.kruskalColExcess_ge_of_asymmetric`, `Matrix.kruskalColExcess_eq_of_asymmetric_le`, `Matrix.one_le_kruskalColExcess_of_kRank_add_rank`: lower bounds and exact evaluations for $H_{AB}(s)$ from ordinary rank and Kruskal rank.
- `Matrix.kruskal_uniqueness_cpDecomp_asymmetric`, `Matrix.cpRank_eq_of_kruskal_asymmetric`: coordinate-matrix form of Kruskal's asymmetric $3$-way CP-decomposition uniqueness theorem.
- `PiTensorProduct.exists_perm_segreScaleEquiv_of_kruskal_asymmetric`, `PiTensorProduct.isUniqueTensorRankDecomp_of_kruskal_asymmetric`, `PiTensorProduct.tensorRank_eq_of_kruskal_asymmetric`: abstract `PiTensorProduct` forms of Kruskal's asymmetric uniqueness theorem over arbitrary fields and vector spaces.
- `Matrix.exists_kruskalColExcess_rank_lemma_witness_rat`, `Matrix.exists_asymmetric_not_symmetric_kruskal_witness_rat`: rational witnesses for Kruskal's rank lemma and for uniqueness at $R = 5$ where $k_A + k_B + k_C = 11 < 12 = 2R + 2$ fails the symmetric condition while satisfying the asymmetric hypotheses.

**Literature-linked results**

- *theorem, exact match* — Kruskal's rank lemma bounding rank(A diag(d) B^T) below by H_{AB}(|supp d|) and the asymmetric 3-way uniqueness theorem. (5 declarations; Kruskal 1977; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*


### Kruskal's Permutation Lemma, Binary Tensor Rank, and Derksen's Vandermonde Circuits

`PaperLib.LinearAlgebra.PiTensorProduct.KruskalPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/KruskalPermutation.lean) · 22 public theorems · 4 definitions · 976 lines

Flags: 1 formalization caveat

This module proves Kruskal's permutation lemma over arbitrary fields, the operator-rank and Sylvester rank-inequality characterizations of binary tensor rank, and Derksen's Vandermonde sharpness circuits in general and symmetric tensor products.

**Main declarations**

- `Module.exists_equiv_mem_span_of_support_le`: Kruskal's permutation lemma over arbitrary fields.
- `TensorProduct.HasTmulRankAtMost`, `TensorProduct.tmulRank`, `TensorProduct.dualEvalLeft`, `TensorProduct.finTwoFamily`, `TensorProduct.tmulRank_eq_tensorRank_finTwoEquiv_symm`, `TensorProduct.tmulRank_eq_finrank_range_dualEvalLeft`, `TensorProduct.finrank_span_add_finrank_span_le_card_add_tmulRank`.
- `PiTensorProduct.exists_vandermonde_circuit`, `TensorPower.exists_symmetric_vandermonde_circuit`.
- `Module.exists_nontrivial_kruskal_permutation_rat`, `TensorProduct.exists_nontrivial_sylvester_tmulRank_eq_rat`, `TensorProduct.exists_hasTmulRankAtMost_rat_witnesses`, `PiTensorProduct.exists_nontrivial_vandermonde_circuit_rat`.

**Literature-linked results**

- *theorem, exact match* — Equality of binary tensor rank with operator rank, Sylvester rank inequality, and Derksen's Vandermonde circuits establishing sharpness of Kruskal's uniqueness bound. (4 declarations; Kruskal 1977; Derksen 2011; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*; [Derksen 2011](https://doi.org/10.1016/j.laa.2011.05.041), *Kruskal’s uniqueness inequality is sharp*


### Kruskal Rank, Tensor-Rank Identifiability, Flattening Rank, and Symmetric Waring Rank

`PaperLib.LinearAlgebra.PiTensorProduct.KruskalRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/KruskalRank.lean) · 62 public theorems · 10 definitions · 1,428 lines

Flags: 2 formalization caveats

Algebraic infrastructure for Kruskal rank (`Module.kruskalRank`), product-tensor rank identifiability and mode-`j` flattening rank (`PiTensorProduct`), and symmetric tensor-power Waring rank and identifiability (`TensorPower`).

**Main declarations**

- `Module.kruskalRank`, `Module.kruskalRank_def`, `Module.le_kruskalRank_iff`, `Module.le_kruskalRank_iff_finrank`, `Module.linearIndepOn_of_card_le_kruskalRank`, `Module.kruskalRank_le_card`, `Module.kruskalRank_le_finrank_span`, `Module.kruskalRank_eq_card_iff_linearIndependent`, `Module.one_le_kruskalRank_iff`, `Module.two_le_kruskalRank_iff`, `Module.min_kruskalRank_card_le_finrank_span`, `Module.min_kruskalRank_card_le_kruskalRank_subtype`, `Module.finrank_span_range_le_add_card_compl`, `Module.kruskalRank_comp_le`, `Module.kruskalRank_comp_of_injective`, `Module.kruskalRank_comp_equiv`, `Module.kruskalRank_smul_units`, `Module.kruskalRank_le_fin_dim`, `Module.le_kruskalRank_iff_inGeneralPosition`, `Module.kruskalRank_eq_iff_inGeneralPosition`, `Module.kruskalRank_eq_min_of_inGeneralPosition`, `Module.kruskalRank_vandermondeVec`, `Module.kruskalRank_le_of_extend_lt`, `Module.exists_extend_snoc_kruskalRank`, `Module.exists_extend_kruskalRank`.
- `PiTensorProduct.hasTensorRankAtMost_iff_puncturedSegreCone`, `PiTensorProduct.mem_puncturedSegreCone_of_tensorRank_eq`, `PiTensorProduct.mem_nonzeroFactors_of_tensorRank_eq`, `PiTensorProduct.multiset_map_eq_iff_exists_equiv`, `PiTensorProduct.IsUniqueTensorRankDecomp`, `PiTensorProduct.isUniqueTensorRankDecomp_iff`, `PiTensorProduct.isUniqueTensorRankDecomp_iff_multiset`, `PiTensorProduct.IsUniqueTensorRankDecomp.comp_equiv_iff`, `PiTensorProduct.IsUniqueTensorRankDecomp.tensorRank_eq_card`, `PiTensorProduct.IsUniqueInSubsystem`, `PiTensorProduct.isUniqueInSubsystem_iff`, `PiTensorProduct.IsUniqueTensorRankDecomp.isUniqueInSubsystem`.
- `PiTensorProduct.modeFlattening`, `PiTensorProduct.modeFlattening_def`, `PiTensorProduct.modeFlattening_tprod`, `PiTensorProduct.modeFlattening_zero`, `PiTensorProduct.modeFlattening_add`, `PiTensorProduct.modeFlattening_smul`, `PiTensorProduct.modeFlattening_sum`, `PiTensorProduct.finiteDimensional_range_modeFlattening`, `PiTensorProduct.flatteningRank`, `PiTensorProduct.flatteningRank_def`, `PiTensorProduct.flatteningRank_le_tensorRank`, `PiTensorProduct.tensorRank_fin_two_eq_flatteningRank`.
- `TensorPower.HasWaringRankAtMost`, `TensorPower.hasWaringRankAtMost_iff`, `TensorPower.hasWaringRankAtMost_zero_iff`, `TensorPower.HasWaringRankAtMost.mono`, `TensorPower.HasWaringRankAtMost.smul`, `TensorPower.HasWaringRankAtMost.add`, `TensorPower.waringRank`, `TensorPower.waringRank_def`, `TensorPower.natCast_factorial_ne_zero_iff_ringChar`, `TensorPower.exists_hasWaringRankAtMost_of_mem_symmetricSubspace`, `TensorPower.waringRank_le_iff_of_mem_symmetricSubspace`, `TensorPower.waringRank_eq_zero_iff_of_mem_symmetricSubspace`, `TensorPower.tensorRank_le_waringRank_of_mem_symmetricSubspace`, `TensorPower.IsUniqueSymDecompAtMost`, `TensorPower.isUniqueSymDecompAtMost_iff`, `TensorPower.IsUniqueWaringRankDecomp`, `TensorPower.isUniqueWaringRankDecomp_iff`, `TensorPower.IsUniqueWaringRankDecomp.waringRank_eq_card`, `TensorPower.isUniqueWaringRankDecomp_iff_isUniqueSymDecompAtMost`.
- `Module.exists_kruskalRank_witnesses`, `PiTensorProduct.exists_isUniqueTensorRankDecomp_witnesses`, `TensorPower.exists_isUniqueWaringRankDecomp_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Existence of finite Waring decompositions in characteristic zero / > m and comparison tensorRank ≤ waringRank for symmetric tensors. (3 declarations; Comon, Golub, Lim & Mourrain 2008; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*; [Comon, Golub, Lim & Mourrain 2008](https://doi.org/10.1137/060661569), *Symmetric Tensors and Symmetric Tensor Rank*


### Kruskal's Uniqueness Theorem for General-Rank 3-Way Tensor Decompositions

`PaperLib.LinearAlgebra.PiTensorProduct.KruskalTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/KruskalTheorem.lean) · 43 public theorems · 9 definitions · 1,429 lines

This module proves Kruskal's 1977 uniqueness theorem for general-$R$ decompositions of 3-way tensors over arbitrary fields (with standard axioms), establishes the matrix Kruskal-rank and coordinate-tensor CP-rank bridge, and supplies rational non-vacuity and sharpness witnesses:

1. **Three-slot dual contractions and Kruskal support bounds**: `PiTensorProduct.slotTwoContract` (with `reindex` symmetry to `PiTensorProduct.slotZeroContract` and `PiTensorProduct.slotOneContract`), the Kruskal-rank lower bound on binary `tmulRank`, and `PiTensorProduct.card_support_dual_le_of_kruskal`.
2. **General-$R$ Kruskal uniqueness on `PiTensorProduct`**: `PiTensorProduct.isUniqueTensorRankDecomp_of_kruskal`, `PiTensorProduct.tensorRank_eq_of_kruskal`, and `PiTensorProduct.exists_perm_segreScaleEquiv_of_kruskal` under `2 * R + 2 ≤ k₀ + k₁ + k₂`.
3. **Matrix Kruskal rank and CP-decomposition uniqueness**: `Matrix.kRank`, its rank/independence/diagonal/Vandermonde API, `Matrix.tripleCols`, `Matrix.cpRank_eq_tensorRank_piFunEquiv`, `Matrix.cpRank_eq_of_kruskal`, and `Matrix.kruskal_uniqueness_cpDecomp`.
4. **Concrete rational witnesses**: a positive $R = 3$ witness with Kruskal ranks `(3, 3, 2)` and a sharpness witness with ordinary matrix ranks `(3, 3, 2)` (`kRank = (3, 3, 1)`) where uniqueness fails.

**Main declarations**

- `PiTensorProduct.slotTwoContract`, `PiTensorProduct.slotContractByPerm`, `PiTensorProduct.slotContractTransport`, `PiTensorProduct.slotZeroContract`, `PiTensorProduct.slotOneContract`, `TensorProduct.min_kruskalRank_add_min_kruskalRank_le_card_add_tmulRank`, `PiTensorProduct.card_support_dual_le_of_kruskal`.
- `PiTensorProduct.two_le_card_of_kruskal`, `PiTensorProduct.exists_equiv_mem_span_of_kruskal`, `PiTensorProduct.isUniqueTensorRankDecomp_of_kruskal`, `PiTensorProduct.tensorRank_eq_of_kruskal`, `PiTensorProduct.exists_perm_segreScaleEquiv_of_kruskal`.
- `Matrix.kRank`, `Matrix.kRank_def`, `Matrix.kRank_le_card`, `Matrix.kRank_le_rank`, `Matrix.le_kRank_iff`, `Matrix.kRank_eq_card_iff_linearIndependent`, `Matrix.kRank_eq_card_iff_rank_eq_card`, `Matrix.kRank_mul_diagonal`, `Matrix.kRank_vandermonde_pow`, `Matrix.tripleCols`, `Matrix.cpRank_eq_tensorRank_piFunEquiv`, `Matrix.cpRank_eq_of_kruskal`, `Matrix.kruskal_uniqueness_cpDecomp`.
- `Matrix.exists_kruskal_uniqueness_witness_rat`, `Matrix.exists_kruskal_rank_sharpness_witness_rat`.

**Literature-linked results**

- *theorem, exact match* — Vandermonde full Kruskal rank, CP-rank equality under k_A + k_B + k_C ≥ 2R + 2, Kruskal's 1977 general-rank uniqueness theorem, and sharpness witness. (5 declarations; Kruskal 1977; Landsberg 2012; Derksen 2011)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*; [Derksen 2011](https://doi.org/10.1016/j.laa.2011.05.041), *Kruskal’s uniqueness inequality is sharp*


### Slotwise Non-Collinearity, Collinear Loci, and Kruskal Rank-Two Uniqueness

`PaperLib.LinearAlgebra.PiTensorProduct.KruskalUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/KruskalUniqueness.lean) · 24 public theorems · 4 definitions · 871 lines

This module develops slotwise non-collinearity, three-slot independence, two-slot collinear rank-at-most-two decompositions, the collinear decomposition locus $\Sigma_2^{\le 2}$, the classification dichotomy on $\Sigma_2 \setminus \Sigma_1$, and Kruskal's rank-two uniqueness theorem over arbitrary fields:

1. Slotwise non-collinearity `PiTensorProduct.IsNoncollinearAt`, three-slot independence `PiTensorProduct.IsThreeSlotIndependent`, two-slot collinear rank-at-most-two decompositions `PiTensorProduct.IsTwoSlotCollinearRankTwo`, and the collinear decomposition locus `PiTensorProduct.coordCollinearDecompLocus` ($\Sigma_2^{\le 2}$), together with the inclusions $\Sigma_1 \subseteq \Sigma_2^{\le 2} \subseteq \Sigma_2$.
2. Coordinate $2 \times 2$ minor witnesses (`PiTensorProduct.exists_wedge_witness_of_isNoncollinearAt`) and biorthogonal dual functional pairs (`PiTensorProduct.exists_biorthogonal_dual_of_isNoncollinearAt`) over arbitrary fields.
3. The rank-two classification dichotomy on $\Sigma_2 \setminus \Sigma_1$ (`PiTensorProduct.mem_isTwoSlotCollinear_or_exists_isThreeSlotIndependent`, `PiTensorProduct.exists_isThreeSlotIndependent_of_mem_diff_collinearDecompLocus`) and Kruskal's rank-two uniqueness equivalence in both abstract tensor form (`PiTensorProduct.tprod_add_tprod_eq_iff_of_isThreeSlotIndependent`) and coordinate form (`PiTensorProduct.coordSegreMap_add_eq_iff_of_isThreeSlotIndependent`).
4. Explicit nontrivial positive and negative witnesses on `Fin 3 → Fin 2` factor spaces over `ℝ`, including membership of `PiTensorProduct.stdRankTwo` in `coordSigmaLocus ℝ _ 2 \ coordCollinearDecompLocus ℝ _`.

**Main declarations**

- `PiTensorProduct.IsNoncollinearAt`, `PiTensorProduct.IsThreeSlotIndependent`, `PiTensorProduct.IsTwoSlotCollinearRankTwo`, `PiTensorProduct.coordCollinearDecompLocus`: slotwise non-collinearity, three-slot independence, two-slot collinear rank-at-most-two tensors, and the collinear decomposition locus $\Sigma_2^{\le 2}$.
- `PiTensorProduct.coordSegreCone_subset_coordCollinearDecompLocus`, `PiTensorProduct.coordCollinearDecompLocus_subset_coordSigmaLocus_two`: inclusions $\Sigma_1 \subseteq \Sigma_2^{\le 2} \subseteq \Sigma_2$.
- `PiTensorProduct.exists_wedge_witness_of_isNoncollinearAt`, `PiTensorProduct.exists_biorthogonal_dual_of_isNoncollinearAt`: $2 \times 2$ minor and biorthogonal dual functional extraction for non-collinear factor pairs over a field.
- `PiTensorProduct.mem_isTwoSlotCollinear_or_exists_isThreeSlotIndependent`, `PiTensorProduct.exists_isThreeSlotIndependent_of_mem_diff_collinearDecompLocus`: dichotomy separating two-slot collinear decompositions from three-slot independent sums.
- `PiTensorProduct.tprod_add_tprod_eq_iff_of_isThreeSlotIndependent`, `PiTensorProduct.coordSegreMap_add_eq_iff_of_isThreeSlotIndependent`: Kruskal's rank-two uniqueness theorem up to swapping the two pure summands over an arbitrary field.
- `PiTensorProduct.exists_nontrivial_isNoncollinearAt`, `PiTensorProduct.exists_nontrivial_not_isNoncollinearAt`, `PiTensorProduct.exists_nontrivial_isThreeSlotIndependent`, `PiTensorProduct.exists_nontrivial_not_isThreeSlotIndependent`, `PiTensorProduct.exists_nontrivial_isTwoSlotCollinearRankTwo`, `PiTensorProduct.exists_nontrivial_not_isTwoSlotCollinearRankTwo`, `PiTensorProduct.exists_nontrivial_mem_coordCollinearDecompLocus`, `PiTensorProduct.stdRankTwo_fin_three_mem_diff_coordCollinearDecompLocus`, `PiTensorProduct.exists_nontrivial_mem_diff_coordCollinearDecompLocus`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Dichotomy between two-slot collinearity and three-slot independence, and exact uniqueness of rank-2 pure-tensor decompositions with ≥ 3 non-collinear modes. (3 declarations; Kruskal 1977; de Silva & Lim 2008)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


### Matrix Multiplication Tensors, Exponent `ω`, and Schönhage's Asymptotic Sum Inequality

`PaperLib.LinearAlgebra.PiTensorProduct.MatrixMultiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/MatrixMultiplication.lean) · 20 public theorems · 5 definitions · 1,340 lines

This module defines the coordinate matrix multiplication tensor `PaperLib.PiTensorProduct.matMulTensor` (`⟨a, b, c⟩`), characterizes its coordinate rank `triRank` via bilinear decompositions of rectangular matrix multiplication, defines the matrix multiplication exponent `PaperLib.PiTensorProduct.matMulExp` (`ω`), proves `2 ≤ ω ≤ 3` and `ω = logb q (asymptoticTriRank F ⟨q, q, q⟩)` for all `q ≥ 2`, establishes Schönhage's copy-sum bound `M * N ^ ω ≤ asymptoticTriRank F (M ⊙ ⟨N, N, N⟩)`, and gives a complete proof of Schönhage's Asymptotic Sum Inequality (`schonhage_asymptotic_sum_inequality`) under standard Lean axioms.

**Main definitions**

- `PaperLib.PiTensorProduct.matMulTensor`: coordinate `(a, b, c)` matrix multiplication 3-tensor.
- `PaperLib.PiTensorProduct.matMulExp`: matrix multiplication exponent `ω` over a field `F`.

**Main results**

- `PaperLib.PiTensorProduct.hasTriRankAtMost_matMulTensor_iff_exists_bilinear_decomp`, `PaperLib.PiTensorProduct.triRank_matMulTensor_le`: equivalence between coordinate tensor rank of `matMulTensor R a b c` and `r`-term bilinear algorithms for `(a, b, c)` matrix multiplication, together with the schoolbook `a * b * c` rank upper bound.
- `PaperLib.PiTensorProduct.triIso_matMulTensor_triRotate`, `PaperLib.PiTensorProduct.triIso_matMulTensor_triKron`, `PaperLib.PiTensorProduct.triIso_matMulTensor_triTensorPow`, `PaperLib.PiTensorProduct.triRestrictsTo_matMulTensor_of_le`, `PaperLib.PiTensorProduct.mul_le_triRank_matMulTensor`: rotation, Kronecker product and power, size-monotonicity restriction, and flattening lower bounds.
- `PaperLib.PiTensorProduct.matMulExp_eq_logb_asymptoticTriRank`, `PaperLib.PiTensorProduct.two_le_matMulExp`, `PaperLib.PiTensorProduct.matMulExp_le_three`, `PaperLib.PiTensorProduct.rpow_matMulExp_le_triRank`, `PaperLib.PiTensorProduct.rpow_matMulExp_le_asymptoticTriRank`, `PaperLib.PiTensorProduct.mul_rpow_matMulExp_le_asymptoticTriRank_triCopySum`: characterizations of `ω` and copy-sum lower bounds.
- `PaperLib.PiTensorProduct.matMulExp_le_three_mul_of_sum_rpow_eq`, `PaperLib.PiTensorProduct.schonhage_asymptotic_sum_inequality`: Schönhage's Asymptotic Sum Inequality.

**Sources**: [Schönhage 1981](https://doi.org/10.1137/0210032), *Partial and total matrix multiplication*; [Strassen 1987](https://doi.org/10.1515/crll.1987.375-376.406), *Relative bilinear complexity and matrix multiplication*; [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*


### Rank-One Singular Inclusion and Matrix Rank-Two Secant Geometry

`PaperLib.LinearAlgebra.PiTensorProduct.MatrixSecant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/MatrixSecant.lean) · 9 public theorems · 1 definitions · 612 lines

This module establishes the rank-one singularity criterion for rank-at-most-two secant loci in arbitrary tensor order together with the complete smooth-locus, singular-locus, $2 \times 2$ saturation, and Hausdorff-dimension theory of matrix rank-at-most-two secant loci ($|\iota| = 2$):

1. Whenever $\iota$ is nonempty and `rankTwoDim κ` is strictly smaller than the ambient coordinate dimension $\prod_{i \in \iota} |\kappa_i|$, every rank-at-most-one coordinate tensor in `PiTensorProduct.coordSegreCone` belongs to the `rankTwoDim κ`-dimensional singular locus of `PiTensorProduct.coordSigmaLocus ℝ κ 2` because its curve-velocity tangent space spans the entire ambient array space (`PiTensorProduct.segreCone_subset_singularLocusOfDim_of_rankTwoDim_lt`).
2. For $|\iota| = 2$, Schur-complement $2 \times 2$-minor cross charts show that every strictly rank-two matrix in `coordSigmaLocus ℝ κ 2 \ coordSegreCone ℝ κ` is a smooth point of dimension `rankTwoDim κ` (`PiTensorProduct.diff_segreCone_subset_smoothLocus_of_card_eq_two`), with explicit nonemptiness when $|\kappa_i| \ge 2$ (`PiTensorProduct.nonempty_diff_segreCone_of_card_eq_two`, `PiTensorProduct.nonempty_smoothLocusOfDim_coordSigmaTwo_of_card_eq_two`).
3. For $|\iota| = 2$, the singular locus equals `coordSegreCone ℝ κ` whenever $|\kappa_i| \ge 3$ (`PiTensorProduct.singularLocusOfDim_coordSigmaTwo_eq_segreCone`), whereas for $2 \times 2$ matrices ($|\kappa_i| = 2$), `coordSigmaLocus K κ 2 = Set.univ` over any commutative semiring $K$ and the singular locus over $\mathbb{R}$ is empty (`PiTensorProduct.coordSigmaLocus_two_eq_univ_of_card_eq_two`, `PiTensorProduct.singularLocusOfDim_coordSigmaTwo_eq_empty_of_card_eq_two`).
4. For $|\iota| = 2$ and $|\kappa_i| \ge 2$, `coordSigmaLocus ℝ κ 2` has exact Hausdorff dimension `rankTwoDim κ` and its singular locus has strictly smaller Hausdorff dimension (`PiTensorProduct.dimH_coordSigmaLocus_two_of_card_eq_two`, `PiTensorProduct.dimH_singularLocusOfDim_lt_of_card_eq_two`).

**Main declarations**

- `PiTensorProduct.segreCone_subset_singularLocusOfDim_of_rankTwoDim_lt`: rank-one singular locus inclusion $\Sigma_1(\kappa) \subseteq (\Sigma_2(\kappa))_{\mathrm{sing}, d_2(\kappa)}$ whenever $\iota$ is nonempty and $d_2(\kappa) < \prod_{i \in \iota} |\kappa_i|$.
- `PiTensorProduct.diff_segreCone_subset_smoothLocus_of_card_eq_two`, `PiTensorProduct.nonempty_diff_segreCone_of_card_eq_two`, `PiTensorProduct.nonempty_smoothLocusOfDim_coordSigmaTwo_of_card_eq_two`: Schur-complement cross charts and nonemptiness of the smooth locus for $|\iota| = 2$.
- `PiTensorProduct.singularLocusOfDim_coordSigmaTwo_eq_segreCone`, `PiTensorProduct.coordSigmaLocus_two_eq_univ_of_card_eq_two`, `PiTensorProduct.singularLocusOfDim_coordSigmaTwo_eq_empty_of_card_eq_two`: exact matrix singular locus for $|\kappa_i| \ge 3$ and $2 \times 2$ saturation for $|\kappa_i| = 2$.
- `PiTensorProduct.dimH_coordSigmaLocus_two_of_card_eq_two`, `PiTensorProduct.dimH_singularLocusOfDim_lt_of_card_eq_two`: matrix Hausdorff dimension formulas and strict singular-locus codimension bound.

**Literature-linked results**

- *theorem, exact match* — Identification of the singular locus of the rank-≤ 2 matrix variety with the rank-≤ 1 Segre cone and exact Hausdorff dimension counts. (5 declarations; Landsberg 2012; Lee 2012; Mattila 1995)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Subset Flattenings, Determinantal Rank Loci, and the Carlini--Kleppe Theorem

`PaperLib.LinearAlgebra.PiTensorProduct.MultilinearRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/MultilinearRank.lean) · 40 public theorems · 3 definitions · 1,083 lines

This module develops classical-decidability-free subset flattenings and subset flattening ranks on indexed tensor products `⨂[K] i, V i`, Zariski and normed topology properties of determinantal rank loci and multilinear maps on finite-dimensional vector spaces, the Carlini--Kleppe theorem characterizing realizable tuples of mode flattening ranks over arbitrary fields, effective multilinear rank genericity, and finite/infinite-field sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PiTensorProduct.subsetSplitEquiv`: canonical `R`-linear splitting equivalence across `(S, Sᶜ)` without requiring `[DecidablePred (· ∈ S)]`.
- `PiTensorProduct.subsetFlattening`: bundled `R`-linear subset flattening homomorphism `(⨂[R] i, V i) →ₗ[R] Module.Dual R (⨂[R] j : S, V j) →ₗ[R] ⨂[R] k : (Sᶜ : Set ι), V k`.
- `PiTensorProduct.subsetFlatteningRank`: `S`-flattening rank of a tensor `T : ⨂[K] i, V i` over a field `K`, defined via binary tensor rank across `(S, Sᶜ)`.

**Main results**

- `PiTensorProduct.subsetFlatteningRank_eq_finrank_range`, `PiTensorProduct.subsetFlatteningRank_le_iff_exists_sum`, `PiTensorProduct.subsetFlatteningRank_compl`, `PiTensorProduct.subsetFlatteningRank_singleton`, `PiTensorProduct.subsetFlatteningRank_map_le`, `PiTensorProduct.subsetFlatteningRank_map_of_injective`, `PiTensorProduct.subsetFlatteningRank_braidCongr`, `PiTensorProduct.subsetFlatteningRank_le_finprod_finrank`: operator-rank, decomposition, complement-symmetry, functoriality, reindexing, and dimension-product bounds.
- `Module.isClosed_zariski_finrank_range_le`, `Module.isOpen_zariski_le_finrank_range`, `Module.isOpen_zariski_finrank_range_eq_of_eq_left`, `Module.isOpen_zariski_finrank_range_eq_of_eq_right`: determinantal Zariski closedness and openness of operator rank loci.
- `Module.isClosed_of_isClosed_zariski`, `Module.isOpen_of_isOpen_zariski`, `Module.dense_of_isOpen_zariski_nonempty`, `MultilinearMap.continuous_zariski`, `MultilinearMap.isIrreducible_zariski_range`: Zariski-versus-norm comparisons and Zariski continuity/range irreducibility of multilinear maps.
- `PiTensorProduct.exists_subsetFlatteningRank_singleton_eq_iff`, `PiTensorProduct.exists_flatteningRank_eq_iff`: the Carlini--Kleppe realizability theorem over arbitrary fields.
- `PiTensorProduct.isClosed_zariski_subsetFlatteningRank_le`, `PiTensorProduct.isOpen_zariski_le_subsetFlatteningRank`, `PiTensorProduct.isOpen_zariski_forall_subsetFlatteningRank_singleton_eq_finrank`, `PiTensorProduct.nonempty_forall_subsetFlatteningRank_singleton_eq_finrank_iff`, `PiTensorProduct.nonempty_forall_subsetFlatteningRank_singleton_eq_finrank_of_le_mul`, `PiTensorProduct.dense_zariski_forall_subsetFlatteningRank_singleton_eq_finrank`: Zariski rank loci and effective multilinear full-rank genericity.
- `PiTensorProduct.nonempty_and_isOpen_and_not_dense_zariski_modeRanks_two_two_three_zmodTwo`, `PiTensorProduct.nonempty_and_isOpen_and_dense_zariski_modeRanks_two_two_three_rat`, `PiTensorProduct.modeRanks_two_two_five_eq_empty_rat`: finite-field (`ZMod 2`) non-density, infinite-field (`ℚ`) density, and unbalanced emptiness witnesses.

**Literature-linked results**

- *theorem, exact match* — Zariski closedness/openness of flattening-rank loci and Carlini–Kleppe nonemptiness/density criterion for full multilinear rank (r_i ≤ ∏_{j ≠ i} r_j). (4 declarations; Carlini & Kleppe 2010; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Carlini & Kleppe 2010](https://doi.org/10.1016/j.jpaa.2010.11.010), *Ranks derived from multilinear maps*


### Positive Semidefinite Bilinear Forms and Orthogonal Subspace Projections

`PaperLib.LinearAlgebra.PiTensorProduct.OrthogonalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/OrthogonalProjection.lean) · 63 public theorems · 6 definitions · 756 lines

This module develops the linear algebra of symmetric positive semidefinite bilinear forms, $\{1, 0\}$-orthogonal diagonalization, and $L$-orthogonal subspace projections with prescribed kernel:

1. Pullback and restriction stability of positive semidefiniteness, coordinate expansions in finite $L$-orthogonal bases over commutative semirings, isotropic-radical characterizations and squared Cauchy–Schwarz inequalities over linearly ordered commutative rings, and square-root Cauchy–Schwarz and quadratic seminorm subadditivity over $\mathbb{R}$ (`LinearMap.BilinForm.IsPosSemidef.self_eq_zero_iff`, `LinearMap.BilinForm.IsPosSemidef.sq_apply_le_mul_self`, `LinearMap.BilinForm.IsPosSemidef.sqrt_self_add_le`).
2. $\{1, 0\}$-orthogonal bases (`LinearMap.BilinForm.IsOneZeroOrthoBasis`), their invariance under reindexing and linear equivalences, positive semidefiniteness of forms admitting finite $\{1, 0\}$-orthogonal bases, and finite-dimensional real diagonalization (`LinearMap.BilinForm.IsPosSemidef.oneZeroOrthoBasis`, `LinearMap.BilinForm.IsPosSemidef.exists_ortho_basis_indicator`).
3. $L$-orthogonal subspace projections (`LinearMap.BilinForm.IsSubspaceProj`), their $L$-symmetry, orthogonal-complement residual property, Pythagorean identity, and contraction bounds, together with the canonical finite-dimensional projection `LinearMap.BilinForm.IsPosSemidef.subspaceProj` with kernel $W^{\perp_L}$ and existence of idempotent linear retractions onto $W$.
4. Explicit nontrivial positive and negative witnesses on `Fin 2 → ℝ` for both `LinearMap.BilinForm.IsOneZeroOrthoBasis` and `LinearMap.BilinForm.IsSubspaceProj`.

**Main declarations**

- `LinearMap.BilinForm.IsOneZeroOrthoBasis`, `LinearMap.BilinForm.IsPosSemidef.oneZeroOrthoBasis`, `LinearMap.BilinForm.IsPosSemidef.exists_ortho_basis_indicator`: $\{1, 0\}$-orthogonal bases and finite-dimensional diagonalization of symmetric positive semidefinite real bilinear forms.
- `LinearMap.BilinForm.IsSubspaceProj`, `LinearMap.BilinForm.IsPosSemidef.subspaceProj`, `LinearMap.BilinForm.IsPosSemidef.ker_subspaceProj`, `LinearMap.BilinForm.IsPosSemidef.exists_isSubspaceProj_ker_ge`, `LinearMap.BilinForm.IsPosSemidef.exists_isSubspaceProj_retraction`: $L$-orthogonal subspace projections, prescribed-kernel projections, and idempotent linear retractions.
- `LinearMap.BilinForm.IsPosSemidef.self_eq_zero_iff`, `LinearMap.BilinForm.IsPosSemidef.mem_ker_iff_self_eq_zero`, `LinearMap.BilinForm.IsPosSemidef.sq_apply_le_mul_self`, `LinearMap.BilinForm.IsPosSemidef.abs_apply_le_sqrt_mul_sqrt`, `LinearMap.BilinForm.IsPosSemidef.sqrt_self_add_le`: isotropic radical, Cauchy–Schwarz inequalities, and quadratic seminorm triangle inequality.

**Literature-linked results**

- *theorem, close match* — Kernel characterization, idempotence, and existence of PSD-orthogonal subspace projection retractions. (3 declarations; Horn & Johnson 2013; Axler 2024)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*


### Higher-Order Smooth Cayley Charts and Unified Rank-Two Secant Geometry

`PaperLib.LinearAlgebra.PiTensorProduct.RankTwoSecant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/RankTwoSecant.lean) · 20 public theorems · 0 definitions · 672 lines

This module completes the differential-geometric and Hausdorff-dimension theory of rank-at-most-two coordinate tensor secant loci `PiTensorProduct.coordSigmaLocus ℝ κ 2` across all tensor orders $|\iota| \ge 2$:

1. **Smooth Cayley decoupling charts in order $|\iota| > 2$**: for any three-slot independent nonzero factor tuples $h_0, g_0 \in \mathcal{H}_*(\mathbb{R}^\kappa)$, combining the smooth Cayley hyperdeterminant summand-recovery maps from `PaperLib.LinearAlgebra.PiTensorProduct.CayleyPencil` with the punctured Segre submanifold charts from `PaperLib.LinearAlgebra.PiTensorProduct.SegreSubmanifold` constructs a $C^\infty$ chart of dimension `PiTensorProduct.rankTwoDim κ` centered at $P(h_0) + P(g_0)$ (`PiTensorProduct.isSmoothPointOfDim_add_coordSegreMap_of_threeSlotIndependent`).
2. **Higher-order smooth and singular locus inclusions and nonemptiness**: whenever $|\iota| \ge 2$, the non-collinear complement $\Sigma_2(\kappa) \setminus \Sigma_2^{\le 2}(\kappa)$ is contained in the `rankTwoDim κ`- dimensional smooth locus (`PiTensorProduct.coordSigmaLocus_two_diff_collinear_subset_smoothLocusOfDim`), so the singular locus is contained in `PiTensorProduct.coordCollinearDecompLocus ℝ κ` (`PiTensorProduct.singularLocusOfDim_coordSigmaLocus_two_subset_collinear`). Every standard rank-two tensor `PiTensorProduct.stdRankTwo ℝ κ a b` with slotwise distinct indices $a_i \neq b_i$ lies in the smooth locus (`PiTensorProduct.stdRankTwoTensor_mem_smoothLocusOfDim`), yielding nonemptiness whenever $|\iota| \ge 2$ and $|\kappa_i| \ge 2$ (`PiTensorProduct.nonempty_smoothLocusOfDim_coordSigmaLocus_two`).
3. **Unified secant geometry for all $|\iota| \ge 2$ and $|\kappa_i| \ge 2$**: uniting the matrix case $|\iota| = 2$ from `PaperLib.LinearAlgebra.PiTensorProduct.MatrixSecant` with the higher-order Cayley charts and collinear dimension bounds from `PaperLib.LinearAlgebra.PiTensorProduct.CollinearLocus`, both the coordinate smooth locus and its `PiTensorProduct.euclideanCoordEquiv` image are nonempty locally closed `rankTwoDim κ`- dimensional $C^\infty$ embedded submanifolds, both $\Sigma_2(\kappa)$ and its smooth locus have exact Hausdorff dimension `rankTwoDim κ`, and the singular locus has strictly smaller Hausdorff dimension, together with explicit uniform-factor specializations for $\kappa_i = \mathrm{Fin}\,S$.

**Main declarations**

- `PiTensorProduct.isSmoothPointOfDim_add_coordSegreMap_of_threeSlotIndependent`: smooth Cayley decoupling chart at $P(h_0) + P(g_0)$ for three-slot independent nonzero factor tuples.
- `PiTensorProduct.coordSigmaLocus_two_diff_collinear_subset_smoothLocusOfDim`, `PiTensorProduct.singularLocusOfDim_coordSigmaLocus_two_subset_collinear`: smooth and singular locus inclusions relative to `PiTensorProduct.coordCollinearDecompLocus ℝ κ`.
- `PiTensorProduct.stdRankTwoTensor_mem_smoothLocusOfDim`, `PiTensorProduct.nonempty_smoothLocusOfDim_coordSigmaLocus_two`, `PiTensorProduct.nonempty_smoothLocusOfDim_euclideanSigmaLocus_two`: smoothness of standard rank-two basis tensors and nonemptiness of coordinate and Euclidean smooth loci.
- `PiTensorProduct.isSmoothSubmanifold_smoothLocusOfDim_coordSigmaLocus_two`, `PiTensorProduct.isSmoothSubmanifold_smoothLocusOfDim_euclideanSigmaLocus_two`, `PiTensorProduct.isLocallyClosed_smoothLocusOfDim_coordSigmaLocus_two`, `PiTensorProduct.isLocallyClosed_smoothLocusOfDim_euclideanSigmaLocus_two`: smooth embedded submanifold structure and local closedness of the coordinate and Euclidean smooth loci.
- `PiTensorProduct.dimH_smoothLocusOfDim_coordSigmaLocus_two_eq`, `PiTensorProduct.dimH_smoothLocusOfDim_euclideanSigmaLocus_two_eq`, `PiTensorProduct.dimH_coordSigmaLocus_two_eq`, `PiTensorProduct.dimH_euclideanSigmaLocus_two_eq`, `PiTensorProduct.dimH_singularLocusOfDim_coordSigmaLocus_two_lt`, `PiTensorProduct.dimH_singularLocusOfDim_euclideanSigmaLocus_two_lt`: unified Hausdorff dimension equalities and strict singular-locus codimension bounds for all $|\iota| \ge 2$ and $|\kappa_i| \ge 2$.
- `PiTensorProduct.dimH_coordSigmaLocus_two_const_two`, `PiTensorProduct.dimH_euclideanSigmaLocus_two_const_two`, `PiTensorProduct.dimH_coordSigmaLocus_two_const_of_two_lt`, `PiTensorProduct.dimH_euclideanSigmaLocus_two_const_of_two_lt`: uniform-factor Hausdorff dimension formulas $4(S - 1)$ ($K = 2$) and $2K(S - 1) + 2$ ($K > 2$).

**Literature-linked results**

- *theorem, close match* — Smooth submanifold structure of the generic rank-2 secant locus, exact Hausdorff dimension of Σ₂, and strictly smaller Hausdorff dimension of its singular locus. (4 declarations; de Silva & Lim 2008; Landsberg 2012; Mattila 1995)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


### Affine Segre Cones, Tensor Rank, Coordinate Identifiability, and Algebraic Terracini Space

`PaperLib.LinearAlgebra.PiTensorProduct.SegreCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/SegreCone.lean) · 88 public theorems · 21 definitions · 1,082 lines

Flags: 1 formalization caveat

This module develops the multilinear and coordinate algebra of pure-tensor cones, canonical polyadic (CP) tensor rank, rank-one factor identifiability, axial multi-indices, secant dimension counts, and Terracini's first-order algebraic tangent subspace for indexed tensor products `⨂[R] i, M i`:

1. Nonzero factor tuples, Segre scaling equivalence, affine/punctured Segre cones, secant loci, and CP tensor rank (`PiTensorProduct.SegreScaleEquiv`, `PiTensorProduct.tensorRank`).
2. Coordinate Segre arrays, Euclidean identification, rank-one identifiability up to Segre scaling, and axial reconstruction over fields (`PiTensorProduct.coordSegreMap_eq_iff_segreScaleEquiv`).
3. Segre and rank-two secant dimensions, axial multi-indices, and standard rank-two tensors.
4. First-order Segre differential, Terracini's algebraic tangent subspace, kernel and dimension formulas over fields, and nontrivial positive and negative witnesses on `Fin 2` factor spaces.

**Main declarations**

- `PiTensorProduct.NonzeroFactors`, `PiTensorProduct.SegreScaleEquiv`, `PiTensorProduct.segreScaleSetoid`, `PiTensorProduct.segreCone`, `PiTensorProduct.puncturedSegreCone`, `PiTensorProduct.HasTensorRankAtMost`, `PiTensorProduct.sigmaLocus`, `PiTensorProduct.tensorRank`.
- `PiTensorProduct.coordSegreMap`, `PiTensorProduct.coordSegreMap_zero`, `PiTensorProduct.piFunEquiv_tprod_eq_coordSegreMap`, `PiTensorProduct.piFunEquiv_symm_coordSegreMap`, `PiTensorProduct.coordSegreCone`, `PiTensorProduct.zero_mem_coordSegreCone`, `PiTensorProduct.coordPuncturedSegre`, `PiTensorProduct.coordSigmaLocus`, `PiTensorProduct.euclideanCoordEquiv`, `PiTensorProduct.tprod_eq_tprod_iff_segreScaleEquiv`, `PiTensorProduct.coordSegreMap_eq_iff_segreScaleEquiv`, `PiTensorProduct.coordSegreMap_eq_mul_prod_div`.
- `PiTensorProduct.segreDim`, `PiTensorProduct.IsAxialIndex`, `PiTensorProduct.card_axialIndex_eq_segreDim`, `PiTensorProduct.rankTwoDim`, `PiTensorProduct.rankTwoDim_le_prod_card`, `PiTensorProduct.stdRankTwo`.
- `PiTensorProduct.segreSlotLinear`, `PiTensorProduct.segreDifferential`, `PiTensorProduct.segreTangentSubspace`, `PiTensorProduct.mem_ker_segreDifferential_iff`, `PiTensorProduct.finrank_segreTangentSubspace`, `PiTensorProduct.coordSegreDifferential`.
- `PiTensorProduct.exists_nontrivial_nonzeroFactors`, `PiTensorProduct.exists_nontrivial_not_nonzeroFactors`, `PiTensorProduct.exists_nontrivial_segreScaleEquiv`, `PiTensorProduct.exists_nontrivial_not_segreScaleEquiv`, `PiTensorProduct.exists_nontrivial_hasTensorRankAtMost_one`, `PiTensorProduct.exists_nontrivial_not_hasTensorRankAtMost_one`, `PiTensorProduct.exists_nontrivial_isAxialIndex`, `PiTensorProduct.exists_nontrivial_not_isAxialIndex`.

**Literature-linked results**

- *theorem, exact match* — Exact dimension 1 + ∑_i (n_i − 1) and kernel characterization of the Segre cone tangent space. (3 declarations; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*; [Håstad 1990](https://doi.org/10.1016/0196-6774(90)90014-6), *Tensor rank is NP-complete*


### Smooth Segre Submanifold, Hausdorff Dimension, and Smooth Terracini Formula

`PaperLib.LinearAlgebra.PiTensorProduct.SegreSubmanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/SegreSubmanifold.lean) · 9 public theorems · 0 definitions · 355 lines

This module establishes the differential-geometric and Hausdorff-dimension properties of the punctured and affine coordinate Segre cones over $\mathbb{R}$, together with the smooth Terracini characterization of the curve-velocity tangent space:

1. Using axial slice-extraction charts around anchor multi-indices, the punctured coordinate Segre cone $\Sigma_{1,*}(\kappa)$ (`PiTensorProduct.coordPuncturedSegre`) and its Euclidean image (`PiTensorProduct.euclideanCoordEquiv`) are smooth embedded submanifolds of dimension `PiTensorProduct.segreDim κ` (`PiTensorProduct.isSmoothSubmanifold_coordPuncturedSegre`, `PiTensorProduct.isSmoothSubmanifold_euclideanPuncturedSegre`) and are locally closed in their ambient spaces (`PiTensorProduct.isLocallyClosed_coordPuncturedSegre`, `PiTensorProduct.isLocallyClosed_euclideanPuncturedSegre`).
2. Whenever every factor index set $\kappa_i$ is nonempty, both $\Sigma_{1,*}(\kappa)$ and the full affine Segre cone $\Sigma_1(\kappa)$ (`PiTensorProduct.coordSegreCone`) — as well as their Euclidean counterparts — have exact Hausdorff dimension `PiTensorProduct.segreDim κ` (`PiTensorProduct.dimH_coordPuncturedSegre_eq`, `PiTensorProduct.dimH_coordSegreCone_eq`, `PiTensorProduct.dimH_euclideanPuncturedSegre_eq`, `PiTensorProduct.dimH_euclideanSegreCone_eq`).
3. At every nonzero factor tuple $h \in \mathcal{H}_*(\mathbb{R}^\kappa)$, the curve-velocity tangent space $T_{P(h)} \Sigma_{1,*}(\kappa)$ (`PiTensorProduct.submanifoldTangentSpace`) equals the image of the first-order coordinate Segre differential `PiTensorProduct.coordSegreDifferential` (`PiTensorProduct.submanifoldTangentSpace_coordPuncturedSegre_eq`).

**Main declarations**

- `PiTensorProduct.isSmoothSubmanifold_coordPuncturedSegre`, `PiTensorProduct.isSmoothSubmanifold_euclideanPuncturedSegre`: smooth embedded submanifold structure of dimension `PiTensorProduct.segreDim` on $\Sigma_{1,*}(\kappa)$ and its Euclidean image.
- `PiTensorProduct.isLocallyClosed_coordPuncturedSegre`, `PiTensorProduct.isLocallyClosed_euclideanPuncturedSegre`: local closedness of $\Sigma_{1,*}(\kappa)$ and its Euclidean image.
- `PiTensorProduct.dimH_coordPuncturedSegre_eq`, `PiTensorProduct.dimH_coordSegreCone_eq`, `PiTensorProduct.dimH_euclideanPuncturedSegre_eq`, `PiTensorProduct.dimH_euclideanSegreCone_eq`: exact Hausdorff dimension `segreDim κ` of the punctured and full Segre cones.
- `PiTensorProduct.submanifoldTangentSpace_coordPuncturedSegre_eq`: smooth Terracini formula identifying $T_{P(h)} \Sigma_{1,*}(\kappa)$ with `LinearMap.range (coordSegreDifferential ℝ κ h)`.

**Literature-linked results**

- *theorem, exact match* — Smooth submanifold structure, local closedness, Hausdorff dimension equality, and tangent space identification for the punctured real Segre cone. (5 declarations; Lee 2012; Mattila 1995; Landsberg 2012)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Slice Rank, Partition Rank, and the Sawin–Tao Antichain Theorem

`PaperLib.LinearAlgebra.PiTensorProduct.SliceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/SliceRank.lean) · 90 public theorems · 17 definitions · 960 lines

Flags: 5 formalization caveats

Module-theoretic and coordinate slice rank and partition rank for `⨂[R] i, M i` and `(∀ i, X i) → R`, following Tao (2016), Sawin–Tao (2016), Ellenberg–Gijswijt (*Ann. of Math.* 185, 2017), Blasiak et al. (*Discrete Analysis* 2017:3), and Naslund (2020).

**Main declarations**

- `IsSliceRankAtMostOne`, `HasSliceRankAtMost`, `sliceRank`, `IsCoordSliceRankAtMostOne`, `HasCoordSliceRankAtMost`, `coordSliceRank`, `coordSliceRank_piFunEquiv`, `coordSliceRank_matrix`.
- `IsPartitionRankAtMostOne`, `HasPartitionRankAtMost`, `partitionRank`, `coordPartitionRank`, `minCoordSliceCover`, `coordSliceRank_eq_minCoordSliceCover_of_isAntichain`.

**Literature-linked results**

- *theorem, exact match* — Rank hierarchy partitionRank ≤ sliceRank ≤ tensorRank, slice-cover upper bound, and exact antichain slice-rank equality. (4 declarations; Naslund 2020; Milićević 2019)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund 2020](https://doi.org/10.1016/j.jcta.2019.105190), *The partition rank of a tensor and k-right corners in F_q^n*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*


### Three-Way Tensor Slice Spaces, Rank-One Spans, and Kruskal's Mode-One Bound

`PaperLib.LinearAlgebra.PiTensorProduct.SliceSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/SliceSpace.lean) · 46 public theorems · 10 definitions · 734 lines

This module develops the slice-matrix representation, mode-one slice spaces, mode-one contractions, rank-one span characterizations of canonical polyadic (CP) tensor rank, and Kruskal's mode-one lower bound for three-way coordinate tensors `(⨂[R] k : Fin 3, threeSlotFamily R ι₀ ι₁ ι₂ k)` identified with slice families `ι₀ → Matrix ι₁ ι₂ R` (Kruskal 1977; Bürgisser–Clausen–Shokrollahi 1997; Byrne–Neri–Ravagnani–Sheekey 2019):

1. Three-way slot families, the linear equivalence `PiTensorProduct.threeTensorSliceEquiv` with matrix slice families `ι₀ → Matrix ι₁ ι₂ R`, pure three-way tensors, and `sliceTensorRank`.
2. First slice subspaces `PiTensorProduct.firstSliceSpace` and mode-one nondegeneracy `PiTensorProduct.IsModeOneNondegenerate` characterized by slice linear independence.
3. Mode-one matrix maps `PiTensorProduct.modeOneMatrixMap`, vector contractions `PiTensorProduct.modeOneContraction`, and equality of single-slice tensor rank with `Matrix.rank`.
4. Characterization of `sliceTensorRank K X ≤ R` via rank-one matrix families spanning the first slice space, together with Kruskal's mode-one rank lower bound (`kruskal_modeOne_bound`) and concrete rational `2 × 2 × 2` witnesses demonstrating joint satisfiability and sharpness.

**Main declarations**

- `PiTensorProduct.threeIndexFamily`, `PiTensorProduct.threeSlotFamily`, `PiTensorProduct.coordThreeSliceEquiv`, `PiTensorProduct.threeTensorSliceEquiv`, `PiTensorProduct.pureThreeTensor`, `PiTensorProduct.sliceTensorRank`.
- `PiTensorProduct.firstSliceSpace`, `PiTensorProduct.IsModeOneNondegenerate`, `PiTensorProduct.isModeOneNondegenerate_iff_linearIndependent`.
- `PiTensorProduct.modeOneMatrixMap`, `PiTensorProduct.sliceTensorRank_modeOneMatrixMap_le`, `PiTensorProduct.modeOneContraction`, `PiTensorProduct.sliceTensorRank_unique_eq_matrix_rank`, `PiTensorProduct.sliceTensorRank_fin_one_eq_matrix_rank`, `PiTensorProduct.sliceTensorRank_modeOneContraction_eq_matrix_rank`.
- `PiTensorProduct.sliceTensorRank_le_iff_exists_rank_one_span`, `PiTensorProduct.sliceTensorRank_eq_iff_isLeast_rank_one_span`.
- `PiTensorProduct.kruskal_modeOne_bound`, `PiTensorProduct.kruskal_modeOne_matrix_rank_bound`, `PiTensorProduct.exists_fin_two_rat_isModeOneNondegenerate_and_rank_two`, `PiTensorProduct.exists_fin_two_rat_not_isModeOneNondegenerate_and_rank_one`.

**Literature-linked results**

- *theorem, exact match* — Characterization of 3-way tensor rank via minimal spanning sets of rank-1 matrices and Kruskal's mode-one lower bound. (4 declarations; Kruskal 1977; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*


### Smooth Submanifold Loci, Curve-Velocity Tangent Spaces, and Hausdorff Dimension

`PaperLib.LinearAlgebra.PiTensorProduct.SmoothLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/SmoothLocus.lean) · 33 public theorems · 6 definitions · 628 lines

This module develops the differential and Hausdorff geometry of embedded smooth submanifolds, intrinsic $d$-dimensional smooth and singular loci, and curve-velocity tangent spaces in real normed vector spaces without auxiliary chart structures:

1. Smooth points of dimension $d$ (`PiTensorProduct.IsSmoothPointOfDim`), intrinsic smooth and singular loci (`PiTensorProduct.smoothLocusOfDim`, `PiTensorProduct.singularLocusOfDim`), and smooth embedded $d$-dimensional submanifolds (`PiTensorProduct.IsSmoothSubmanifold`) modeled on `EuclideanSpace ℝ (Fin d)`.
2. Translation re-centering (`PiTensorProduct.isSmoothPointOfDim_param_of_chart`), proving that `PiTensorProduct.smoothLocusOfDim` agrees locally with $X$ on any chart codomain and is globally a smooth embedded $d$-dimensional submanifold (`PiTensorProduct.isSmoothSubmanifold_smoothLocusOfDim`), together with local closedness (`PiTensorProduct.IsSmoothSubmanifold.isLocallyClosed`, `PiTensorProduct.isLocallyClosed_smoothLocusOfDim`) and equivariance under continuous linear equivalences (`PiTensorProduct.smoothLocusOfDim_image`, `PiTensorProduct.singularLocusOfDim_image`).
3. Curve-velocity tangent vectors (`PiTensorProduct.IsTangentVectorAt`) and tangent spaces (`PiTensorProduct.submanifoldTangentSpace`), coincidence of $T_x(X_{\mathrm{sm},d})$ and $T_x X$ at smooth points, exact range identification $T_x X = \mathrm{im}(D\varphi_0)$, and dimension $\dim_{\mathbb{R}} T_x X = d$ (`PiTensorProduct.IsSmoothPointOfDim.finrank_submanifoldTangentSpace`).
4. Exact Hausdorff dimension $\dim_{\mathrm{H}} X = d$ for nonempty smooth embedded $d$-dimensional submanifolds in finite-dimensional real normed spaces (`PiTensorProduct.IsSmoothSubmanifold.dimH_eq`, `PiTensorProduct.dimH_smoothLocusOfDim_eq`), and nontrivial positive and negative smooth-point witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `PiTensorProduct.IsSmoothPointOfDim`, `PiTensorProduct.smoothLocusOfDim`, `PiTensorProduct.singularLocusOfDim`, `PiTensorProduct.IsSmoothSubmanifold`: intrinsic $d$-dimensional smooth points, smooth and singular loci, and smooth embedded submanifolds.
- `PiTensorProduct.isSmoothSubmanifold_smoothLocusOfDim`, `PiTensorProduct.IsSmoothSubmanifold.isLocallyClosed`, `PiTensorProduct.smoothLocusOfDim_image`: global submanifold regularity, local closedness, and continuous-linear-equivalence equivariance of smooth loci.
- `PiTensorProduct.IsTangentVectorAt`, `PiTensorProduct.submanifoldTangentSpace`, `PiTensorProduct.IsSmoothPointOfDim.finrank_submanifoldTangentSpace`: curve-velocity tangent spaces and their exact dimension $d$ at smooth points.
- `PiTensorProduct.IsSmoothSubmanifold.dimH_eq`, `PiTensorProduct.dimH_smoothLocusOfDim_eq`: Hausdorff dimension of nonempty smooth embedded submanifolds and smooth loci.

**Literature-linked results**

- *theorem, exact match* — Tangent-space identification with the differential image of a local parametrization, dimension d, and Hausdorff dimension equality dim_H = d for embedded smooth submanifolds. (4 declarations; Lee 2012; Mattila 1995)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Submodule Tensor Products, Orthogonal Complements, Mode Fibers, and Tensor Closure

`PaperLib.LinearAlgebra.PiTensorProduct.Submodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Submodule.lean) · 75 public theorems · 7 definitions · 1,405 lines

This module develops submodule tensor products `Submodule.piTensor A ≤ ⨂[R] i, V i`, field-level injectivity, dimension, uniqueness, and intersection laws, bilinear orthogonal complements for `PiTensorProduct.piTensorBilin`, mode-fiber spans `PiTensorProduct.modeSpan`, and the tensor closure operator `PiTensorProduct.tensorClosure`.

**Main declarations**

- `Submodule.piTensor`, `Submodule.piTensor_def`, `Submodule.map_subtype_mem_piTensor`, `Submodule.tprod_mem_piTensor`, `Submodule.piTensor_eq_span`, `Submodule.piTensor_le_iff`, `Submodule.piTensor_mono`, `Submodule.piTensor_top`, `Submodule.piTensor_bot_of_exists_eq_bot`, `Submodule.piTensor_update_bot`, `Submodule.map_piTensor`, `Submodule.piTensor_update_sup`, `Submodule.piTensor_update_iSup`, `Submodule.finite_piTensor`, `Submodule.instFinitePiTensor`: semiring submodule tensor products and algebraic laws.
- `Submodule.map_subtype_piTensor_injective`, `Submodule.piTensorEquiv`, `Submodule.piTensorEquiv_def`, `Submodule.coe_piTensorEquiv_apply`, `Submodule.coe_piTensorEquiv_tprod`, `Submodule.piTensorEquiv_symm_map_subtype`, `Submodule.piTensorEquiv_symm_tprod`, `Submodule.finrank_piTensor`, `Submodule.piTensor_eq_bot_iff`, `Submodule.piTensor_le_piTensor_iff`, `Submodule.piTensor_eq_piTensor_iff`, `Submodule.piTensor_eq_iInf_update_top`, `Submodule.piTensor_update_iInf`, `Submodule.piTensor_iInf`, `Submodule.piTensor_inf`, `Submodule.piTensor_biInf`, `Submodule.piTensor_update_inf`: field injectivity, dimension, uniqueness, and intersections.
- `PiTensorProduct.dualDistrib_injective`, `PiTensorProduct.nondegenerate_piTensorBilin`, `Submodule.orthogonal_piTensor`, `Submodule.orthogonal_piTensor_update_top`, `Submodule.orthogonal_iSup_piTensor_update`: dual-distribution injectivity, nondegeneracy of indexed tensor bilinear forms, and orthogonal complement dualities.
- `PiTensorProduct.modeMap`, `PiTensorProduct.modeMap_def`, `PiTensorProduct.modeMap_apply`, `PiTensorProduct.modeSpan`, `PiTensorProduct.modeSpan_def`, `PiTensorProduct.mem_modeSpan_iff`, `PiTensorProduct.mem_piTensor_update_top_iff`, `PiTensorProduct.mem_piTensor_iff`, `PiTensorProduct.modeSpan_zero`, `PiTensorProduct.modeSpan_add_le`, `PiTensorProduct.modeSpan_smul_of_ne_zero`, `PiTensorProduct.modeSpan_tprod_of_ne_zero`, `PiTensorProduct.modeSpan_sum_tprod_le`, `PiTensorProduct.finiteDimensional_modeSpan`, `PiTensorProduct.modeSpan_sum_tprod_eq_of_tensorRank_eq`, `PiTensorProduct.modeSpan_piFunEquiv`, `PiTensorProduct.modeSpanSum`, `PiTensorProduct.tensorClosure`, `PiTensorProduct.le_tensorClosure`, `PiTensorProduct.tensorClosure_eq_sInf`, `PiTensorProduct.tensorClosure_idem`, `PiTensorProduct.tensorClosure_mono`, `PiTensorProduct.tensorClosure_bot`, `PiTensorProduct.tensorClosure_top`, `PiTensorProduct.tensorClosure_piTensor`, `PiTensorProduct.tensorClosure_eq_self_iff`: mode-fiber contraction, minimal-rank and coordinate fiber formulas, and tensor closure.
- `Submodule.exists_nontrivial_mem_piTensor_fin_two`, `Submodule.exists_nontrivial_notMem_piTensor_fin_two`, `Submodule.exists_nontrivial_piTensor_sup_ne_top_fin_two`, `Submodule.exists_nontrivial_orthogonal_piTensor_fin_two`, `PiTensorProduct.exists_nontrivial_tensorClosure_strict_fin_two`: `[Nontrivial]` witnesses on `Fin 2 → K`.

**Literature-linked results**

- *theorem, exact match* — Identification of the minimal enclosing product subspace of W ≤ ⨂ V_i with the tensor product of its mode-fiber spans. (3 declarations; Hackbusch 2012; Greub 1978)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Indexed Tensor Bilinear Forms and Submultiplicativity

`PaperLib.LinearAlgebra.PiTensorProduct.Submultiplicativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Submultiplicativity.lean) · 28 public theorems · 4 definitions · 868 lines

This module develops canonical bilinear pairings, bilinear forms, and function-valued bilinear maps on indexed algebraic tensor products $\bigotimes_{i \in \iota} V_i$, establishes preservation of symmetry and positive semidefiniteness under indexed and binary tensor products, and proves operator-norm, scalar-pairing, and supremum-norm submultiplicativity inequalities:

1. Scalar-valued indexed tensor pairings (`PiTensorProduct.piTensorPairing`), indexed tensor bilinear forms (`PiTensorProduct.piTensorBilin`), and function-valued indexed tensor bilinear maps (`PiTensorProduct.piTensorFunBilin`, built over `PiTensorProduct.piFunEquiv` from `PaperLib.LinearAlgebra.PiTensorProduct.Basic`) over arbitrary commutative semirings, together with finitely generated submodule exhaustion (`PiTensorProduct.exists_fg_submodule_mapIncl_eq`).
2. Preservation of symmetry, orthogonality, $\{1, 0\}$-orthogonal bases, and real positive semidefiniteness under indexed and binary tensor products (`PiTensorProduct.isPosSemidef_piTensorBilin`, `LinearMap.BilinForm.IsPosSemidef.tmul`).
3. Heterogeneous, homogeneous, and square-root operator-norm submultiplicativity on indexed tensor products (`PiTensorProduct.piTensorBilin_map_self_le`, `PiTensorProduct.sqrt_piTensorBilin_map_self_le`).
4. Scalar bilinear-pairing and supremum-norm submultiplicativity on indexed and binary tensor products (`PiTensorProduct.abs_piTensorPairing_le`, `PiTensorProduct.norm_piTensorFunBilin_le`, `PiTensorProduct.norm_piFunEquiv_tprod`, `TensorProduct.abs_dualDistrib_map_le`, `LinearMap.BilinForm.abs_tmul_le`).

**Main declarations**

- `PiTensorProduct.piTensorPairing`, `PiTensorProduct.piTensorBilin`, `PiTensorProduct.piTensorFunBilin`: indexed tensor bilinear pairings, bilinear forms, and function-valued bilinear maps.
- `PiTensorProduct.isPosSemidef_piTensorBilin`, `LinearMap.BilinForm.IsPosSemidef.tmul`: preservation of positive semidefiniteness under indexed and binary tensor products.
- `PiTensorProduct.piTensorBilin_map_self_le`, `PiTensorProduct.abs_piTensorPairing_le`, `PiTensorProduct.norm_piTensorFunBilin_le`, `PiTensorProduct.norm_piFunEquiv_tprod`, `TensorProduct.abs_dualDistrib_map_le`, `LinearMap.BilinForm.abs_tmul_le`: operator-norm, bilinear-pairing, and supremum-norm submultiplicativity on indexed and binary tensor products.

**Literature-linked results**

- *theorem, exact match* — Positive semidefiniteness of tensor products of PSD bilinear forms and submultiplicative norm/pairing bounds. (4 declarations; Greub 1978; Hackbusch 2012; Horn & Johnson 2013)

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Tensor Restriction, Subrank, Generic Subrank, and Zariski Irreducibility

`PaperLib.LinearAlgebra.PiTensorProduct.Subrank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Subrank.lean) · 59 public theorems · 10 definitions · 937 lines

Flags: 2 formalization caveats

Strassen's tensor restriction preorder, diagonal unit tensors, slot flattening, tensor subrank, coordinate subrank loci, generic subrank, and the Derksen--Makam--Zuiddam (DMZ) support-space parameterization and Zariski irreducibility for indexed tensor products `⨂[R] i, M i`.

**Main declarations**

- Restriction: `PiTensorProduct.RestrictsTo`, `restrictsTo_def`, `restrictsTo_iff`, `RestrictsTo.refl`, `RestrictsTo.trans`, `RestrictsTo.map_left`, `diagTensor`, `diagTensor_def`, `diagTensor_zero`, `piFunEquiv_diagTensor_apply`, `diagTensor_ne_zero`, `HasSubrankAtLeast`, `hasSubrankAtLeast_def`, `hasSubrankAtLeast_iff`, `hasSubrankAtLeast_zero`, `HasSubrankAtLeast.mono_nat`, `HasSubrankAtLeast.of_restrictsTo`, `not_hasSubrankAtLeast_zero_of_pos`.
- Flattening & subrank: `flattening`, `flattening_def`, `flattening_tprod`, `flattening_map`, `flattening_diagTensor`, `HasSubrankAtLeast.le_finrank`, `subrank`, `subrank_def`, `bddAbove_hasSubrankAtLeast`, `le_subrank_iff`, `subrank_le_finrank`, `subrank_zero`, `subrank_eq_zero_iff`, `subrank_mono_of_restrictsTo`, `subrank_map_linearEquiv`, `subrank_diagTensor`.
- Generic subrank: `coordSubrank`, `coordSubrank_def`, `coordSubrank_zero`, `coordSubrank_eq_zero_iff`, `coordSubrank_le_dim`, `coordSubrankLocus`, `coordSubrankLocus_def`, `mem_coordSubrankLocus_iff`, `coordSubrankLocus_zero`, `coordSubrankLocus_antitone`, `coordSubrankLocus_eq_empty_of_lt`, `genericSubrank`, `genericSubrank_def`, `bddAbove_dense_coordSubrankLocus`, `genericSubrank_le_dim`, `le_genericSubrank_iff`, `dense_affineZariski_preimage_of_surjective`, `genericSubrank_mono_of_le`.
- DMZ & witnesses: `subrankSupportSpace`, `subrankSupportSpace_def`, `mem_subrankSupportSpace_iff`, `glPiAction`, `glPiAction_def`, `glPiAction_apply`, `glPiAction_one`, `glPiAction_mul`, `coordSubrank_glPiAction`, `mem_coordSubrankLocus_iff_exists_glPiAction_mem_subrankSupportSpace`, `isIrreducible_affineZariski_coordSubrankLocus`, `dense_affineZariski_coordSubrankLocus_iff`, `subrank_diagTensor_finThree_two_rat`, `subrank_zero_finThree_finTwo_rat`, `coordSubrankLocus_finThree_two_three_empty_rat`, `exists_nontrivial_restrictsTo_and_not_restrictsTo_rat`, `exists_nontrivial_subrankSupportSpace_and_not_rat`.

**Literature-linked results**

- *theorem, exact match* — GL-invariance of subrank, orbit parameterization of {T : Q(T) ≥ r} via the support space, and affine Zariski irreducibility of subrank loci. (4 declarations; Derksen, Makam & Zuiddam 2024; Strassen 1987)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Strassen 1987](https://doi.org/10.1515/crll.1987.375-376.406), *Relative bilinear complexity and matrix multiplication*; [Strassen 1988](https://doi.org/10.1515/crll.1988.384.102), *The asymptotic spectrum of tensors*; [Derksen, Makam & Zuiddam 2024](https://doi.org/10.1112/jlms.12963), *Subrank and optimal reduction of scalar multiplications to generic tensors*


### Symmetric Tensors, Blockwise Symmetric Tensors, and Segre–Veronese Contractions

`PaperLib.LinearAlgebra.PiTensorProduct.Symmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/PiTensorProduct/Symmetric.lean) · 54 public theorems · 7 definitions · 960 lines

Symmetric and blockwise symmetric tensor submodules inside indexed tensor products, single-slot contractions, slot annihilators, weight-$w$ basis tensors, and block contractions.

**Main declarations**

- `Finset.sum_powersetCard_compl_singleton`: reindexing sums over `w`-element subsets of `{q}ᶜ`.
- `PiTensorProduct.symmetricSubspace`, `PiTensorProduct.symmetricSubspace_fin_eq_symmetricTensors`, `PiTensorProduct.symmetricContraction`, `PiTensorProduct.eq_smul_tprod_const_of_isEmpty`: symmetric submodule, bridge to `TensorPower.symmetricTensors`, and restricted contraction.
- `PiTensorProduct.symmetricWeightTensor`, `PiTensorProduct.finrank_symmetricSubspace`, `PiTensorProduct.symmetricSubspace_inf_annihilatorSubspace_eq_span`, `PiTensorProduct.dualDistrib_reindex_swap_fin_two`, `PiTensorProduct.span_tprod_eq_of_span_eq`: weight-$w$ tensors, slot-annihilator intersections, and dimension formulas.
- `PiTensorProduct.complSwapEquiv`, `PiTensorProduct.sigmaBlockAut`, `PiTensorProduct.blockSymmetricSubspace`, `PiTensorProduct.blockContraction`: blockwise symmetric submodules, block contractions, and witnesses on `Fin 2 → K`.

**Literature-linked results**

- *theorem, close match* — Membership characterization and contraction-insertion identities for blockwise-symmetric tensors. (3 declarations; Landsberg 2012; Comon, Golub, Lim & Mourrain 2008)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; [Comon, Golub, Lim & Mourrain 2008](https://doi.org/10.1137/060661569), *Symmetric Tensors and Symmetric Tensor Rank*


