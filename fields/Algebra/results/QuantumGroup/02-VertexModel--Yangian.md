# Quantum Group — VertexModel – Yangian

Area `PaperLib.Algebra.QuantumGroup` of DeepMind's PaperLib: 137 modules, 6,061 public theorems, 1,878 definitions. This file is part 2 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VertexModel/Basic` | 55 | Spectral-Parameter Vertex Models and the Quantum Yang--Baxter Equation |
| `VertexModel/InfiniteRow` | 43 | Infinite-Volume Row Operators and Multi-Row Partition Functions for Vertex Models |
| `VertexModel/RowOperator` | 19 | Finite-Volume Row Transfer Operators for Vertex Models |
| `VertexModel/SixVertexAlgebra` | 31 | Six-Vertex Row Operators, Yang--Baxter Algebra, and Infinite-Volume Exchange |
| `VertexModel/SixVertexWeights` | 53 | Stochastic and Dotted Six-Vertex Boltzmann Weights |
| `VirtualGrothendieckPositivity` | 46 | Dominant-Monomial Separation, Canonical Bases, and Positivity in Virtual Grothendieck Rings |
| `VirtualGrothendieckRing` | 51 | Screening Operators, Nakajima Partial Order, and Quantum Virtual Grothendieck Ring |
| `XXXBetheAnsatz` | 54 | XXX Algebraic Bethe Ansatz: Lax Matrices, RTT Relation, and Bethe Equations |
| `XXXMonodromyTrace` | 25 | Lax Monodromy Trace Identities, Ordered R-Matrix Leg Products, and Holomorphy |
| `XXXQKZ` | 37 | Rational XXX Quantum Knizhnik--Zamolodchikov Basis, Intertwining, and Off-Shell Bethe Series |
| `XXXQKZAnalyticity` | 5 | Analyticity and Uniform Majorants for Rational XXX qKZ Series |
| `XXXQKZEquations` | 10 | Rational XXX qKZ Difference Equations, Transfer Matrix Properties, and Analyticity |
| `XXXQKZLatticeShift` | 14 | Lattice Summability, Cyclic Scalar Identities, and Uniform Bounds for Rational XXX qKZ |
| `XXXQKZSubchain` | 25 | Rational XXX Subchain Monodromy, Tail-Initial Magnon Splits, and Spin Weights |
| `XXXSpinChain` | 109 | XXX Spin-1/2 Chain, Spin-Exchange Algebra, Symmetries, and Rational Yang--Baxter Equation |
| `YangBaxterTower` | 86 | Categorical Yang–Baxter Automorphisms and Braid Tensor-Power Towers |
| `Yangian/Basic` | 64 | Yangians in Drinfeld's New Realization |
| `Yangian/Bialgebra` | 20 | Counit, Degree-`(0, 1)` Generation, and Standard Lean axioms Bialgebra Base Cases for Yangians |
| `Yangian/Coproduct` | 13 | Drinfeld's Yangian Coproduct, Bialgebra Structure, and Tensor-Product Primitivity |
| `Yangian/DrinfeldTwisted` | 43 | Quasi-Split Twisted Yangians in Drinfeld's Presentation |
| `Yangian/DrinfeldTwistedRep` | 19 | Evaluation Representation and Witnesses for Type AIII Twisted Yangians |
| `Yangian/Filtration` | 67 | Degree Filtration and Iterated Root-Vector Brackets on the Yangian |
| `Yangian/Gl2` | 23 | The RTT Yangian $Y(\mathfrak{gl}_2)$, Comultiplication, and Gauss Embedding |
| `Yangian/Gl2Eval` | 13 | Evaluation Representations and Tensor Products for $Y(\mathfrak{gl}_2)$ |
| `Yangian/Laurent` | 54 | Formal Laurent Series at Infinity and Drinfeld Polynomials for Yangians |
| `Yangian/Monomials` | 26 | PBW Monomials, Base Cases, and Sharpness Counterexamples for Yangians |
| `Yangian/Pbw` | 14 | Levendorskii's PBW Basis Theorem, Rank-One Isomorphism, and Verma Nonvanishing |
| `Yangian/Representation` | 75 | Highest-Weight Representations of Yangians |
| `Yangian/RootSystem` | 40 | Positive Roots, Root-Vector Words, and Rank-One Vertex Subalgebras for Yangians |
| `Yangian/RootVectors` | 6 | Unconditional Root-Vector Decomposition Independence on the Yangian |
| `Yangian/Shift` | 35 | Spectral Shift Automorphisms of Yangians |
| `Yangian/Sl2Coproduct` | 28 | Coproduct and Tensor Product Modules for $Y(\mathfrak{sl}_2)$ |
| `Yangian/Sl2Eval` | 12 | Evaluation Representations $W_m(a)$ and $\mathfrak{sl}_2$-Triple for $Y(\mathfrak{sl}_2)$ |
| `Yangian/Sl2LowGenerators` | 11 | Low-Degree Generator Presentation of $Y(\mathfrak{sl}_2)$ |
| `Yangian/Sl2Weight` | 11 | $h_0$-Weight Spaces and Weight Modules for $Y(\mathfrak{sl}_2)$ |
| `Yangian/WeightSpan` | 15 | Positive-Weight Raising Filtration, All-Mode Coproduct Induction, and Tensor Primitivity |

### Spectral-Parameter Vertex Models and the Quantum Yang--Baxter Equation

`PaperLib.Algebra.QuantumGroup.VertexModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VertexModel/Basic.lean) · 55 public theorems · 15 definitions · 928 lines

This module develops the foundational algebraic framework for finite-state planar lattice vertex models with spectral parameters over an arbitrary scalar carrier `K`. A `d`-state vertex model is encoded by a system of Boltzmann weights `VertexModel.VertexWeights d K`, where `w.weight x y i j k l` represents the weight of a vertex carrying horizontal spectral parameter `x` (left edge `j`, right edge `l`) and vertical spectral parameter `y` (bottom edge `i`, top edge `k`), read clockwise as `(i, j; k, l)`.

**Main declarations**

- `VertexModel.VertexWeights`: structure packaging spectral-parameter-dependent Boltzmann weights for a `d`-state vertex model, with extensionality (`VertexWeights.ext`, `VertexWeights.ext_iff`) and pointwise rescaling `VertexWeights.scale`.
- `VertexModel.VertexWeights.IsConserving`: state-sum conservation ($i + j = k + l$), with `isConserving_iff`, `IsConserving.scale`, `IsConserving.eq_zero_of_ne`, and `IsConserving.add_eq_of_ne_zero`.
- `VertexModel.VertexWeights.IsSumToUnityAt`: row-stochasticity (sum-to-unity) condition at spectral parameters `(x, y)`.
- `VertexModel.VertexWeights.HasFrozenAt`: frozen-vertex property at a boundary state `a`, with extremal-state criteria `IsConserving.hasFrozenAt_zero` and `IsConserving.hasFrozenAt_last`.
- `VertexModel.VertexWeights.rMatrix`, `VertexModel.VertexWeights.rMatrixSwap`, `VertexModel.VertexWeights.rMatrix12`, `VertexModel.VertexWeights.rMatrix13`, `VertexModel.VertexWeights.rMatrix23`: the two-leg $R$-matrix $R_{12}(x, y)$, its leg-swapped companion $R_{21}(y, x)$, and the three-leg embeddings acting on `Fin d × Fin d × Fin d`, together with the Kronecker matrix-unit expansion `VertexWeights.rMatrix_eq_sum_kronecker`.
- `VertexModel.VertexWeights.SatisfiesUnitarityAt`, `VertexModel.VertexWeights.SatisfiesYBEAt`: entrywise unitarity and quantum Yang--Baxter equation (YBE), matrix equivalences `VertexWeights.satisfiesUnitarityAt_iff_rMatrix` and `VertexWeights.satisfiesYBEAt_iff_rMatrix`, and rescaling invariance `SatisfiesUnitarityAt.scale` and `SatisfiesYBEAt.scale`.
- `VertexModel.VertexWeights.vertexMat`: single-vertex auxiliary matrix with horizontal edges `(j, l)` indexed by fixed vertical edges `(i, k)`.
- `VertexModel.identityWeights`, `VertexModel.swapWeights`: canonical non-degenerate witnesses (the straight-through model $R = I$ and path-crossing permutation model $R = P$) satisfying conservation, sum-to-unity, frozen boundaries, unitarity, and the quantum YBE for every `d : ℕ`.

**Sources**: [Baxter 1985](https://doi.org/10.1142/9789814415255_0002), *Exactly Solved Models in Statistical Mechanics*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Borodin & Petrov 2016](https://doi.org/10.1007/s00029-016-0301-7), *Higher spin six vertex model and symmetric rational functions*


### Infinite-Volume Row Operators and Multi-Row Partition Functions for Vertex Models

`PaperLib.Algebra.QuantumGroup.VertexModel.InfiniteRow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VertexModel/InfiniteRow.lean) · 43 public theorems · 8 definitions · 1,284 lines

This module extends the finite-volume transfer-matrix framework of `PaperLib.Algebra.QuantumGroup.VertexModel.RowOperator` to the infinite half-line via finitely supported bounded strings `Combinatorics.BoundedString n`. For a conserving `(n + 1)`-state vertex model `VertexModel.VertexWeights (n + 1) K`, we establish tail vanishing and infinite-volume stabilization at both extremal right boundaries (`0` and `Fin.last n`), construct the linear infinite-volume row operator `infRowOpRightZero` and its dual companion `infRowDualOpRightTop` on `Combinatorics.BoundedString n →₀ K`, prove commutativity (including for rescaled dual operators), and develop multi-row operators, multi-row partition functions, exact finite-column truncation, and primary-alphabet permutation symmetry for both the standard and dual families.

**Main declarations**

- `VertexModel.VertexWeights.infRowElem`, `VertexModel.VertexWeights.rowWeight_eq_zero_of_rightZero_tail`, `VertexModel.VertexWeights.rowWeight_eq_zero_of_rightTop_tail`, `VertexModel.VertexWeights.infRowElem_eq_zero_of_rightZero_gt`, `VertexModel.VertexWeights.infRowElem_eq_zero_of_rightTop_gt`, `VertexModel.VertexWeights.rowWeight_eq_infRowElem_of_rightZero`, `VertexModel.VertexWeights.rowWeight_eq_infRowElem_of_rightTop`, `VertexModel.VertexWeights.infRowElem_eq_zero_of_weight_ne`: infinite-volume row matrix elements, tail vanishing, stabilization at extremal right boundaries `0` and `Fin.last n`, and total weight conservation.
- `VertexModel.VertexWeights.infRowOpRightZero`, `VertexModel.VertexWeights.infRowDualOpRightTop`, `VertexModel.VertexWeights.infRowOpRightZero_comm`, `VertexModel.VertexWeights.infRowDualOpRightTop_comm`, `VertexModel.VertexWeights.infRowDualOpRightTop_scale_comm`: infinite-volume row operators and dual row operators on `Combinatorics.BoundedString n →₀ K`, their matrix coefficients, vacuum preservation, finite-volume composition formulas, and commutativity.
- `VertexModel.VertexWeights.multiRowOp`, `VertexModel.VertexWeights.multiRowPartitionFn`, `VertexModel.VertexWeights.multiRowPartitionFn_eq_finite`, `VertexModel.VertexWeights.multiRowOp_perm`, `VertexModel.VertexWeights.multiRowPartitionFn_perm`: right-zero multi-row compositions, partition functions, finite-column truncation, and permutation symmetry.
- `VertexModel.VertexWeights.multiRowDualOp`, `VertexModel.VertexWeights.multiRowDualPartitionFn`, `VertexModel.VertexWeights.multiRowDualPartitionFn_eq_finite`, `VertexModel.VertexWeights.multiRowDualOp_perm_of_comm`, `VertexModel.VertexWeights.multiRowDualPartitionFn_perm_of_comm`, `VertexModel.VertexWeights.multiRowDualOp_perm`, `VertexModel.VertexWeights.multiRowDualPartitionFn_perm`, `VertexModel.VertexWeights.multiRowDualOp_scale_perm`, `VertexModel.VertexWeights.multiRowDualPartitionFn_scale_perm`: dual right-top multi-row operators, dual partition functions, reversed finite-column truncation, and permutation symmetry (including rescaled models).

**Sources**: [Baxter 1985](https://doi.org/10.1142/9789814415255_0002), *Exactly Solved Models in Statistical Mechanics*; [Borodin & Petrov 2016](https://doi.org/10.1007/s00029-016-0301-7), *Higher spin six vertex model and symmetric rational functions*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*


### Finite-Volume Row Transfer Operators for Vertex Models

`PaperLib.Algebra.QuantumGroup.VertexModel.RowOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VertexModel/RowOperator.lean) · 19 public theorems · 4 definitions · 658 lines

This module constructs finite-volume row transfer matrices, single-row operators, and multi-row products for a spectral-parameter `d`-state planar vertex model `VertexModel.VertexWeights d K` over an arbitrary scalar carrier `K`. Starting from the single-vertex auxiliary matrices `vertexMat` of `PaperLib.Algebra.QuantumGroup.VertexModel.Basic`, we establish head and tail factorizations, rescaling laws, state-sum conservation, the finite-volume RTT (train argument) relation, frozen-boundary commutativity (including rescaled weights), and finite-volume multi-row transfer operators.

**Main declarations**

- `VertexModel.VertexWeights.rowMat`, `VertexModel.VertexWeights.rowWeight`: finite-volume row transfer matrices and their entries, with head/tail factorizations (`rowMat_succ`, `rowMat_snoc`, `rowWeight_succ`, `rowWeight_snoc`), rescaling (`rowMat_scale`, `rowWeight_scale`), and state-sum conservation (`rowWeight_eq_zero_of_ne`).
- `VertexModel.VertexWeights.rowOp`, `VertexModel.VertexWeights.rowOp_rtt`, `VertexModel.VertexWeights.rowOp_comm_of_frozen`, `VertexModel.VertexWeights.rowOp_scale_comm_of_frozen`: finite-volume row operators acting on `Fin L → Fin d`, the general RTT relation from the quantum Yang--Baxter equation, and commutativity for frozen horizontal boundary states (and their pointwise rescalings).
- `VertexModel.VertexWeights.multiRowFinOp`, `VertexModel.VertexWeights.multiRowFinOp_zero`, `VertexModel.VertexWeights.multiRowFinOp_succ`, `VertexModel.VertexWeights.multiRowFinOp_eq_list_prod`: finite-volume multi-row transfer operators and their list-product representation.

**Sources**: [Baxter 1985](https://doi.org/10.1142/9789814415255_0002), *Exactly Solved Models in Statistical Mechanics*; [Borodin & Petrov 2016](https://doi.org/10.1007/s00029-016-0301-7), *Higher spin six vertex model and symmetric rational functions*


### Six-Vertex Row Operators, Yang--Baxter Algebra, and Infinite-Volume Exchange

`PaperLib.Algebra.QuantumGroup.VertexModel.SixVertexAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VertexModel/SixVertexAlgebra.lean) · 31 public theorems · 8 definitions · 1,460 lines

This module specializes the general vertex-model row transfer framework of `PaperLib.Algebra.QuantumGroup.VertexModel.RowOperator` and `PaperLib.Algebra.QuantumGroup.VertexModel.InfiniteRow` to the stochastic, dotted, and infinite-spectral-parameter six-vertex models of `PaperLib.Algebra.QuantumGroup.VertexModel.SixVertexWeights`.

**Main declarations**

- `VertexModel.sixVertexRowOp`, `VertexModel.sixVertexDotRowOp`: finite-volume stochastic and dotted six-vertex row transfer matrices, together with frozen-boundary commutativity `VertexModel.sixVertexRowOp_comm`, `VertexModel.sixVertexDotRowOp_comm`, the finite-volume Yang--Baxter exchange relation `VertexModel.sixVertexRowOp_11_10`, and its dotted gauge counterpart `VertexModel.sixVertexDotRowOp_11_rowOp_10`.
- `VertexModel.sixVertexAOp`, `VertexModel.sixVertexCOp`, `VertexModel.sixVertexDDotOp`: infinite-volume row operators on `Combinatorics.BoundedString 1 →₀ K`, with finite-volume stabilization `VertexModel.sixVertexAOp_apply_single_eq_rowWeight`, `VertexModel.sixVertexCOp_apply_single_eq_rowWeight`, `VertexModel.sixVertexDDotOp_apply_single_eq_rowWeight`, commutativity `VertexModel.sixVertexAOp_comm`, `VertexModel.sixVertexCOp_comm`, `VertexModel.sixVertexDDotOp_comm`, and vacuum actions `VertexModel.sixVertexAOp_single_zero`, `VertexModel.sixVertexDDotOp_single_zero`.
- `VertexModel.sixVertexConvFactor`, `VertexModel.sixVertexRowOp_11_mul_dotRowOp_10_tail`, `VertexModel.sixVertex_DDot_C_hasSum_of_tail`, `VertexModel.sixVertex_DDot_C_comm_of_tail`, `VertexModel.sixVertex_DDot_C_comm`: exact tail factorization and infinite-volume exchange relation for `sixVertexDDotOp` and `sixVertexCOp` over `ℂ` under geometric tail decay.
- `VertexModel.sixVertexInftyRowOp`, `VertexModel.sixVertexInftyRowOp_indep`, `VertexModel.sixVertexInftyRowOp_qexchange`: spectral-parameter independence and $q$-exchange relation for the $y \to \infty$ degenerate six-vertex row operators.

**Sources**: [Baxter 1985](https://doi.org/10.1142/9789814415255_0002), *Exactly Solved Models in Statistical Mechanics*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*; [Borodin & Petrov 2016](https://doi.org/10.1007/s00029-016-0301-7), *Higher spin six vertex model and symmetric rational functions*


### Stochastic and Dotted Six-Vertex Boltzmann Weights

`PaperLib.Algebra.QuantumGroup.VertexModel.SixVertexWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VertexModel/SixVertexWeights.lean) · 53 public theorems · 8 definitions · 968 lines

This module defines the stochastic six-vertex Boltzmann weights `VertexModel.sixVertexWeights`, their symmetric (dotted) gauge counterpart `VertexModel.sixVertexDotWeights`, and the spectral-parameter degeneration limits `VertexModel.sixVertexInftyWeights` ($y \to \infty$) and `VertexModel.sixVertexZeroWeights` ($x \to \infty$), proving conservation, row-stochasticity (sum-to-unity), extremal frozen boundaries, unitarity, the quantum Yang--Baxter equation (YBE), gauge rescaling, horizontal-vertical flip symmetry, and complex cobounded limits.

**Main declarations**

- `VertexModel.sixVertexWeights`: stochastic six-vertex Boltzmann weights over a field `K`.
- `VertexModel.sixVertexWeights_isConserving`, `VertexModel.sixVertexWeights_isSumToUnityAt`, `VertexModel.sixVertexWeights_hasFrozenAt_zero`, `VertexModel.sixVertexWeights_hasFrozenAt_one`, `VertexModel.sixVertexWeights_satisfiesUnitarityAt`, `VertexModel.sixVertexWeights_satisfiesYBEAt`: structural and integrability properties of the stochastic six-vertex model.
- `VertexModel.sixVertexDotWeights`: symmetric (dotted) six-vertex Boltzmann weights, together with gauge rescaling `VertexModel.sixVertexDotWeights_eq_scale`, the YBE `VertexModel.sixVertexDotWeights_satisfiesYBEAt`, and flip symmetry `VertexModel.sixVertexDotWeights_flip`.
- `VertexModel.sixVertexInftyWeights`, `VertexModel.sixVertexZeroWeights`: degenerate six-vertex weights at $y \to \infty$ and $x \to \infty$, with cobounded convergence theorems `VertexModel.tendsto_sixVertexWeights_cobounded_right` and `VertexModel.tendsto_sixVertexWeights_cobounded_left` over `ℂ`.
- `VertexModel.sixVertexWeights_rat_witness`: non-degenerate rational witness at $q = 1/2$, $(x, y, z) = (3, 1, 4)$.

**Sources**: [Baxter 1985](https://doi.org/10.1142/9789814415255_0002), *Exactly Solved Models in Statistical Mechanics*; [Gwa & Spohn 1992](https://doi.org/10.1103/physrevlett.68.725), *Six-vertex model, roughened surfaces, and an asymmetric spin Hamiltonian*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*; [Borodin & Petrov 2016](https://doi.org/10.1007/s00029-016-0301-7), *Higher spin six vertex model and symmetric rational functions*


### Dominant-Monomial Separation, Canonical Bases, and Positivity in Virtual Grothendieck Rings

`PaperLib.Algebra.QuantumGroup.VirtualGrothendieckPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VirtualGrothendieckPositivity.lean) · 46 public theorems · 13 definitions · 1,490 lines

This module develops structure, uniqueness, canonical-basis, and positivity theorems for the quantum virtual Grothendieck ring `QuantizedCartan.frakKq` inside `QuantizedCartan.QuantumX`:

1. **Screening commutation pairings and relations**: exact alternating pairings against screening exponents (`negUcalNForm_single_scrBExp_general`, `negUcalNForm_scrBExp_scrBExp`) and `q`-commutation relations for screening generators (`monomial_mul_screeningGen_of_off`, `screeningGen_mul_screeningGen_of_two_lt`, `screeningGen_mul_screeningGen_step_two`).
2. **PBW span, dominant-monomial separation, and `F_q` uniqueness**: `i`-dominance (`IsIDominant`), ordered screening products (`pbwLeadExp`, `pbwProd`), Nakajima-maximal dominance in `frakKiq` and `frakKq`, dominant-monomial separation (`eq_of_mem_frakKq_of_dominant_coeff_eq`), and `IsFqBasisElem` uniqueness, automatic bar-invariance, and support bounds.
3. **Kazhdan--Lusztig canonical basis uniqueness**: strictly negative Laurent polynomials (`IsStrictlyNegLaurent`) and uniqueness/structure of `IsCanonicalBasisElem`.
4. **Quantum positivity, specialization, and real elements**: bar-invariance of `IsQuantumPositive`, positivity of screening products, nonnegativity/faithfulness of `evalOneXHom`, and `IsRealQuantumElem`.

**Public declarations** (extracted from source; the module docstring lists none)

`negUcalNForm_single_scrBExp_general`, `negUcalNForm_scrBExp_scrBExp`, `monomial_mul_screeningGen_of_off`, `screeningGen_mul_screeningGen_of_two_lt`, `screeningGen_mul_screeningGen_step_two`, `IsIDominant`, `isIDominant_iff`, `pbwLeadExp`, `pbwLeadExp_nil`, `pbwLeadExp_cons`, `pbwProd`, `pbwProd_nil`, `pbwProd_cons`, `isIDominant_of_maximal_mem_frakKiq`, `mem_dominantMonomialSubmonoid_of_maximal_mem_frakKq`, `exists_dominant_coeff_ne_zero_of_mem_frakKq`, `eq_zero_of_mem_frakKq_of_dominant_coeff_eq_zero`, `eq_of_mem_frakKq_of_dominant_coeff_eq`, `coeff_barAnti`, `IsFqBasisElem`, `isFqBasisElem_iff`, `IsFqBasisElem.unique`, `IsFqBasisElem.barInv`, `IsFqBasisElem.support_le`, `isFqBasisElem_zero_one`, `IsStrictlyNegLaurent`, `isStrictlyNegLaurent_iff`, `IsStrictlyNegLaurent.zero`, `IsStrictlyNegLaurent.add`, `IsStrictlyNegLaurent.neg`, `IsStrictlyNegLaurent.sub`, `IsStrictlyNegLaurent.eq_zero_of_barEquiv_eq`, `IsCanonicalBasisElem`, `isCanonicalBasisElem_iff`, `IsCanonicalBasisElem.unique`, `IsCanonicalBasisElem.unique_of_isFqBasisElem`, `IsCanonicalBasisElem.mem_frakKq`, `IsCanonicalBasisElem.coeff_self`, `IsCanonicalBasisElem.support_le`, `isQuantumPositive_barAnti_iff` …

**Literature-linked results**

- *theorem, exact match* — Exact screening commutation relations, Nakajima-maximal dominance in partial screening algebras, dominant-monomial separation in quantum virtual Grothendieck rings, and uniqueness, automatic bar-invariance, and support bounds for F_q basis elements. (20 declarations; Hernandez 2003; Nakajima 2004; Jang, Lee & Oh 2024)
- *theorem, exact match* — Kazhdan–Lusztig canonical basis uniqueness and structure, bar-invariance and classical specialization of quantum-positive elements, and algebraic properties of real quantum torus elements. (26 declarations; Hernandez 2003; Nakajima 2004; Jang, Lee & Oh 2024)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Hernandez 2003](https://doi.org/10.1016/j.aim.2003.07.016), *Algebraic approach to q,t-characters*; [Nakajima 2004](https://doi.org/10.4007/annals.2004.160.1057), *Quiver varieties and t-analogs of q-characters of quantum affine algebras*; [Jang, Lee & Oh 2024](https://doi.org/10.1007/s00220-024-05037-z), *Quantization of Virtual Grothendieck Rings and Their Structure Including Quantum Cluster Algebras*


### Screening Operators, Nakajima Partial Order, and Quantum Virtual Grothendieck Ring

`PaperLib.Algebra.QuantumGroup.VirtualGrothendieckRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/VirtualGrothendieckRing.lean) · 51 public theorems · 26 definitions · 1,341 lines

This module formalizes the screening operators, Nakajima dominance partial order, dominant monomials, Kirillov--Reshetikhin dominant monomials, quantum virtual Grothendieck ring `QuantizedCartan.frakKq`, height functions `QuantizedCartan.IsHeightFunction`, negative quantum subtorus `QuantizedCartan.quantumXLe`, truncation map `QuantizedCartan.truncLELinear`, quiver reflections, and heart subtorus `QuantizedCartan.quantumXHeart`:

1. **Screening exponents, Nakajima order, and `frakKq`**: `QuantizedCartan.scrBExp`, `QuantizedCartan.scrBMonomial`, `QuantizedCartan.tscrB`, `QuantizedCartan.tscrBUnit`, `QuantizedCartan.scrBSubmonoid`, `QuantizedCartan.nakajimaLE`, `QuantizedCartan.nakajimaPartialOrder`, `QuantizedCartan.dominantMonomialSubmonoid`, `QuantizedCartan.DominantMonomial`, `QuantizedCartan.krDominantMonomial`, `QuantizedCartan.KRMonomial`, `QuantizedCartan.screeningGen`, `QuantizedCartan.barAnti_screeningGen`, `QuantizedCartan.frakKiq`, `QuantizedCartan.frakKq`, `QuantizedCartan.barAnti_mem_frakKiq`, and `QuantizedCartan.barAnti_mem_frakKq`.
2. **Height functions, compatible readings, truncation `truncLELinear`, and heart subtorus**: `QuantizedCartan.IsHeightFunction`, `QuantizedCartan.IsHeightFunction.isBipartiteParity`, `QuantizedCartan.negDynkinZero`, `QuantizedCartan.IsCompatibleReading`, `QuantizedCartan.IsNegExponent`, `QuantizedCartan.truncLELinear`, `QuantizedCartan.IsQuantumPositive.truncLE`, `QuantizedCartan.quantumXLe`, `QuantizedCartan.IsSource`, `QuantizedCartan.reflectHeight`, `QuantizedCartan.IsHeightFunction.reflect`, `QuantizedCartan.heartDynkinZero`, and `QuantizedCartan.quantumXHeart`.

**Main declarations**

- `QuantizedCartan.scrBExp`, `QuantizedCartan.tscrB`, `QuantizedCartan.tscrBUnit`, `QuantizedCartan.scrBSubmonoid`, `QuantizedCartan.nakajimaLE`, `QuantizedCartan.nakajimaPartialOrder`, `QuantizedCartan.dominantMonomialSubmonoid`, `QuantizedCartan.DominantMonomial`, `QuantizedCartan.krDominantMonomial`, `QuantizedCartan.KRMonomial`
- `QuantizedCartan.screeningGen`, `QuantizedCartan.barAnti_screeningGen`, `QuantizedCartan.frakKiq`, `QuantizedCartan.frakKq`, `QuantizedCartan.barAnti_mem_frakKiq`, `QuantizedCartan.barAnti_mem_frakKq`
- `QuantizedCartan.IsHeightFunction`, `QuantizedCartan.negDynkinZero`, `QuantizedCartan.IsCompatibleReading`, `QuantizedCartan.truncLELinear`, `QuantizedCartan.quantumXLe`, `QuantizedCartan.IsSource`, `QuantizedCartan.reflectHeight`, `QuantizedCartan.IsHeightFunction.reflect`, `QuantizedCartan.heartDynkinZero`, `QuantizedCartan.quantumXHeart`

**Literature-linked results**

- *theorem, exact match* — Screening operators, Nakajima dominance partial order, dominant and Kirillov–Reshetikhin monomials, bar involution, height functions, negative quantum subtorus, and quantum virtual Grothendieck ring K_q. (51 declarations; Jang, Lee & Oh 2024; Kashiwara & Oh 2024; Hernandez 2003; Nakajima 2004)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jang, Lee & Oh 2024](https://doi.org/10.1007/s00220-024-05037-z), *Quantization of Virtual Grothendieck Rings and Their Structure Including Quantum Cluster Algebras*; [Kashiwara & Oh 2024](https://doi.org/10.1016/j.aim.2024.109551), *t-quantized Cartan matrix and R-matrices for cuspidal modules over quiver Hecke algebras*; [Hernandez 2003](https://doi.org/10.1016/j.aim.2003.07.016), *Algebraic approach to q,t-characters*; [Nakajima 2004](https://doi.org/10.4007/annals.2004.160.1057), *Quiver varieties and t-analogs of q-characters of quantum affine algebras*


### XXX Algebraic Bethe Ansatz: Lax Matrices, RTT Relation, and Bethe Equations

`PaperLib.Algebra.QuantumGroup.XXXBetheAnsatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXBetheAnsatz.lean) · 54 public theorems · 18 definitions · 963 lines

Quantum inverse scattering method and algebraic Bethe ansatz (ABA) for the inhomogeneous rational isotropic spin-$1/2$ Heisenberg (XXX) chain on `QuantumInformation.QubitSpace N`: Lax/monodromy operators (`laxPolyMatrix`, `laxMatrix`, `monodromyMatrix`, `abaA`..`abaD`, `transferOp`), $4 \times 4$ $R$-matrix and RTT relations (`auxSwap`, `auxRPoly`, `auxRMatrix`, `kronLeft`, `kronRight`, `rtt_lax*`, `rtt_monodromy*`), ABA commutation relations (`abaB_comm`, `aba{A,D,C}_mul_abaB`), vacuum action and decay (`refVacuum`, `aba*_apply_refVacuum`, `exists_norm_abaB_le`), and on-shell Bethe ansatz (`abaBProd`, `transferOp_apply_betheVector_of_betheEq`, `betheVector_singlet_fin_two`).

**Public declarations** (extracted from source; the module docstring lists none)

`laxPolyMatrix`, `laxMatrix`, `laxPolyMatrix_entry_comm_of_ne`, `laxMatrix_entry_comm_of_ne`, `monodromyMatrix`, `monodromyMatrix_zero`, `monodromyMatrix_succ_last`, `monodromyMatrix_succ_zero`, `abaA`, `abaB`, `abaC`, `abaD`, `transferOp`, `transferOp_eq_trace`, `auxSwap`, `auxRPoly`, `auxRMatrix`, `kronLeft`, `kronRight`, `rtt_lax_poly`, `rtt_lax`, `rtt_monodromy_poly`, `rtt_monodromy`, `abaB_comm`, `abaA_mul_abaB`, `abaD_mul_abaB`, `abaC_mul_abaB`, `refVacuum`, `refVacuum_ne_zero`, `abaA_apply_refVacuum`, `abaD_apply_refVacuum`, `abaC_apply_refVacuum`, `abaB_apply_refVacuum`, `exists_norm_abaB_le`, `abaBProd`, `abaBProd_zero`, `transferOp_apply_betheVector_of_betheEq`, `betheVector_singlet_fin_two`

**Literature-linked results**

- *theorem, exact match* — Inhomogeneous rational XXX Lax and monodromy matrices, ABCD operators, transfer matrix, 4×4 R-matrix RTT relations, fundamental commutation relations, and algebraic Bethe ansatz equations. (54 declarations; Korepin, Bogoliubov & Izergin 1993; Yang 1967; Kirillov & Reshetikhin 1990)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Yang 1967](https://doi.org/10.1103/physrevlett.19.1312), *Some Exact Results for the Many-Body Problem in one Dimension with Repulsive Delta-Function Interaction*; [Kirillov & Reshetikhin 1990](https://doi.org/10.1142/9789812798329_0012), *Representations of the algebra U_q(sl(2)), q-orthogonal polynomials and invariants of links*


### Lax Monodromy Trace Identities, Ordered R-Matrix Leg Products, and Holomorphy

`PaperLib.Algebra.QuantumGroup.XXXMonodromyTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXMonodromyTrace.lean) · 25 public theorems · 1 definitions · 595 lines

Reusable auxiliary-space trace identities, inhomogeneous Lax self-evaluation sweep formulas, ordered Yang--Baxter leg products, and complex differentiability of subchain monodromy matrices on `QuantumInformation.QubitSpace N`.

**Public declarations** (extracted from source; the module docstring lists none)

`rLegProd`

**Literature-linked results**

- *theorem, exact match* — Auxiliary-space trace identities, inhomogeneous Lax self-evaluation sweeps, ordered R-matrix leg products, and continuity/holomorphy of subchain monodromy matrices. (25 declarations; Korepin, Bogoliubov & Izergin 1993; Frenkel & Reshetikhin 1992; Babujian 1993)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*


### Rational XXX Quantum Knizhnik--Zamolodchikov Basis, Intertwining, and Off-Shell Bethe Series

`PaperLib.Algebra.QuantumGroup.XXXQKZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXQKZ.lean) · 37 public theorems · 9 definitions · 845 lines

Foundational operators, $R$-matrix intertwining, and convergent Babujian--Karowski off-shell algebraic Bethe ansatz series for the rational isotropic $\mathfrak{sl}_2$ (XXX) quantum Knizhnik--Zamolodchikov (qKZ) equations on `QuantumInformation.QubitSpace N`:

1. **Checked $R$-matrices and cyclic shifts**: `xxxRCheck`, `xxxRPolyCheck`, `cycSuccPerm`, `cycShiftLeftOp`, `cycShiftRightOp`, cyclic conjugation of spin, swap, and `xxxRMatrix` operators, and adjacent-swap cyclic decomposition (`prod_adjacent_siteSwapOp_eq_cycShiftRightOp`).
2. **Local lattice $R$-intertwining and multi-magnon swap**: `xxxRPolyCheck_lax_pair`, `xxxRCheck_lax_pair`, `xxxRCheck_mul_monodromyMatrix`, `xxxRCheck_mul_abaB`, and `xxxRMatrix_abaBProd_swap`.
3. **Off-shell Bethe qKZ series, convergence, and adjacent exchange**: `offShellBetheScalar`, `offShellBetheTerm`, `offShellBetheQKZ`, multidimensional $\mathbb{Z}^M$-lattice summability under $\mathrm{Re}(c) < 0$ and $2(M - 1) < N$ (`offShellBetheTerm_summable`), and `xxxRMatrix_mul_offShellBetheQKZ`.

**Public declarations** (extracted from source; the module docstring lists none)

`xxxRCheck`, `xxxRPolyCheck`, `xxxRCheck_eq_smul_xxxRPolyCheck`, `xxxRCheck_apply_ket_same`, `xxxRCheck_refVacuum`, `cycSuccPerm`, `cycShiftLeftOp`, `cycShiftRightOp`, `cycShiftLeftOp_mul_cycShiftRightOp`, `cycShiftRightOp_mul_cycShiftLeftOp`, `cycShiftLeftOp_refVacuum`, `cycShiftRightOp_refVacuum`, `cycShiftLeftOp_mul_spinLoweringOp`, `cycShiftLeftOp_mul_spinRaisingOp`, `cycShiftLeftOp_mul_spinProjUpOp`, `cycShiftLeftOp_mul_spinProjDownOp`, `cycShiftLeftOp_mul_laxMatrix`, `cycShiftLeftOp_mul_siteSwapOp`, `cycShiftLeftOp_mul_xxxRMatrix`, `cycShiftRightOp_mul_xxxRMatrix`, `prod_adjacent_siteSwapOp_eq_cycShiftRightOp`, `xxxRPolyCheck_lax_pair`, `xxxRCheck_lax_pair`, `xxxRCheck_mul_monodromyMatrix`, `xxxRCheck_mul_abaB`, `xxxRMatrix_abaBProd_swap`, `offShellBetheScalar`, `offShellBetheTerm`, `offShellBetheQKZ`, `offShellBetheScalar_comp_perm`, `offShellBetheTerm_summable`, `xxxRMatrix_mul_offShellBetheQKZ`

**Literature-linked results**

- *theorem, exact match* — Checked XXX R-matrices, cyclic site-shift operators, R-matrix intertwining, and Babujian–Karowski off-shell algebraic Bethe ansatz series for rational sl₂ qKZ. (37 declarations; Babujian 1993; Reshetikhin 1992; Frenkel & Reshetikhin 1992; Korepin, Bogoliubov & Izergin 1993)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*; [Reshetikhin 1992](https://doi.org/10.1007/bf00420749), *Jackson-type integrals, bethe vectors, and solutions to a difference analog of the Knizhnik-Zamolodchikov system*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*


### Analyticity and Uniform Majorants for Rational XXX qKZ Series

`PaperLib.Algebra.QuantumGroup.XXXQKZAnalyticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXQKZAnalyticity.lean) · 5 public theorems · 0 definitions · 344 lines

Uniform non-resonant ball estimates, summable majorants, termwise holomorphy, and analyticity of `offShellBetheQKZ` on `QuantumInformation.QubitSpace N` with respect to the inhomogeneity parameters $w \in \mathbb{C}^N$, together with a two-sided integer-series majorant criterion.

**Public declarations** (extracted from source; the module docstring lists none)

`tsum_int_nonneg_le_of_sum_range_le`, `exists_nonresonant_ball_radius`, `exists_uniform_offShellBetheTerm_bound`, `differentiableAt_offShellBetheTerm`, `differentiableOn_offShellBetheQKZ_ball`

**Literature-linked results**

- *theorem, exact match* — Non-resonant ball radii, summable two-sided integer-series majorants, termwise holomorphy, and analyticity of offShellBetheQKZ in the inhomogeneity parameters. (5 declarations; Babujian 1993; Reshetikhin 1992; Frenkel & Reshetikhin 1992)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; Conway 1990, *A Course in Functional Analysis*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*; [Reshetikhin 1992](https://doi.org/10.1007/bf00420749), *Jackson-type integrals, bethe vectors, and solutions to a difference analog of the Knizhnik-Zamolodchikov system*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*


### Rational XXX qKZ Difference Equations, Transfer Matrix Properties, and Analyticity

`PaperLib.Algebra.QuantumGroup.XXXQKZEquations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXQKZEquations.lean) · 10 public theorems · 2 definitions · 1,093 lines

Main dynamical, integrability, and analytic properties of `offShellBetheQKZ` and `transferOp` on `QuantumInformation.QubitSpace N`:

1. **Cyclic shift equation**: `offShellBetheQKZ_cyclic`.
2. **qKZ transport operators and difference equations**: `qkzTransportOp`, `qkzTransportOp_comm`, and `offShellBetheQKZ_solves_qkz`.
3. **Transfer matrix integrability and evaluation**: `transferOp_comm` and `transferOp_eval_eq_prod_xxxRMatrix`.
4. **Spin weight, witnesses, and analyticity**: `totalSpinZ_offShellBetheQKZ`, `offShellBetheQKZ_zero`, `offShellBetheQKZ_fin_two_witness`, and `differentiableAt_offShellBetheQKZ`.

**Public declarations** (extracted from source; the module docstring lists none)

`offShellBetheQKZ_cyclic`, `qkzTransportOp`, `qkzTransportOp_comm`, `offShellBetheQKZ_solves_qkz`, `transferOp_comm`, `transferOp_eval_eq_prod_xxxRMatrix`, `totalSpinZ_offShellBetheQKZ`, `offShellBetheQKZ_zero`, `offShellBetheQKZ_fin_two_witness`, `differentiableAt_offShellBetheQKZ`

**Literature-linked results**

- *theorem, exact match* — Cyclic shift equation, commuting qKZ transport operators, off-shell Bethe solution of rational XXX qKZ equations, transfer-matrix commutativity/factorization, total S^z weight, and N = 2 witness. (10 declarations; Babujian 1993; Frenkel & Reshetikhin 1992; Reshetikhin 1992; Korepin, Bogoliubov & Izergin 1993)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*; [Reshetikhin 1992](https://doi.org/10.1007/bf00420749), *Jackson-type integrals, bethe vectors, and solutions to a difference analog of the Knizhnik-Zamolodchikov system*


### Lattice Summability, Cyclic Scalar Identities, and Uniform Bounds for Rational XXX qKZ

`PaperLib.Algebra.QuantumGroup.XXXQKZLatticeShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXQKZLatticeShift.lean) · 14 public theorems · 0 definitions · 1,078 lines

Reusable lattice summability bounds, difference-equation scalar shift identities, and uniform analytic estimates on closed balls for the rational XXX quantum Knizhnik--Zamolodchikov state.

**Literature-linked results**

- *theorem, exact match* — Uniform lattice summability bounds, non-resonance distance estimates, and cyclic scalar shift identities for Babujian–Karowski qKZ kernels. (14 declarations; Babujian 1993; Reshetikhin 1992; Frenkel & Reshetikhin 1992)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; Conway 1990, *A Course in Functional Analysis*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*; [Reshetikhin 1992](https://doi.org/10.1007/bf00420749), *Jackson-type integrals, bethe vectors, and solutions to a difference analog of the Knizhnik-Zamolodchikov system*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*


### Rational XXX Subchain Monodromy, Tail-Initial Magnon Splits, and Spin Weights

`PaperLib.Algebra.QuantumGroup.XXXQKZSubchain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXQKZSubchain.lean) · 25 public theorems · 3 definitions · 1,090 lines

Subchain monodromy and algebraic Bethe ansatz identities for the rational isotropic $\mathfrak{sl}_2$ (XXX) spin chain on `QuantumInformation.QubitSpace N`, isolating the algebraic building blocks for the Babujian--Karowski off-shell Bethe qKZ cyclic shift relation, total-$S^z$ weight, and transfer-matrix factorizations:

1. **Subchain monodromy matrices and RTT/ABA algebra**: `subMono`, distinct-site commutation (`subMono_comm_laxMatrix`, `subMono_comm_subMono`), subchain RTT relation, commutation of off-shell creation operators (`subB_comm_of_ne`), and multi-magnon products `subBProd` and `abaBSetProd`.
2. **Head/tail splitting of multi-magnon Bethe states**: `abaBSetProd_eq_tail` and `abaBSetProd_eq_init`, separating site $0$ (respectively site $N$) from the remaining length-$N$ subchain, together with cyclic left-shift intertwining (`cycShiftLeftOp_subBProd_tail`) and the $S^z$ commutation identities (`totalSpinZ_mul_subMono`, `totalSpinZ_mul_abaB`, `totalSpinZ_abaBProd`).
3. **Projector reduction and norm bounds**: `spinProjUpOp_abaB_of_spinProjUpOp`, `spinProjUpOp_subBProd_tail`, and `norm_subBProd_tail_refVacuum_le`, bounding tail-subchain Bethe states directly by `abaB` operator norms.

**Public declarations** (extracted from source; the module docstring lists none)

`subMono`, `subMono_finRange`, `subMono_comm_laxMatrix`, `subMono_comm_subMono`, `subB_comm_of_ne`, `subBProd`, `subBProd_congr_u`, `abaBSetProd`, `abaBProd_eq_abaBSetProd_univ`, `abaBSetProd_eq_tail`, `abaBSetProd_eq_init`, `cycShiftLeftOp_subBProd_tail`, `norm_subBProd_tail_refVacuum_le`, `totalSpinZ_refVacuum`, `totalSpinZ_mul_subMono`, `totalSpinZ_mul_abaB`, `totalSpinZ_abaBProd`

**Literature-linked results**

- *theorem, exact match* — Subchain monodromy factorizations, B-operator commutativity, tail-initial magnon product splits, and spin-weight identities for the rational XXX chain. (25 declarations; Korepin, Bogoliubov & Izergin 1993; Babujian 1993; Reshetikhin 1992)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Babujian 1993](https://doi.org/10.1088/0305-4470/26/23/037), *Off-shell Bethe ansatz equations and N-point correlators in the SU(2) WZNW theory*; [Reshetikhin 1992](https://doi.org/10.1007/bf00420749), *Jackson-type integrals, bethe vectors, and solutions to a difference analog of the Knizhnik-Zamolodchikov system*


### XXX Spin-1/2 Chain, Spin-Exchange Algebra, Symmetries, and Rational Yang--Baxter Equation

`PaperLib.Algebra.QuantumGroup.XXXSpinChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/XXXSpinChain.lean) · 109 public theorems · 14 definitions · 928 lines

Operator-algebraic and integrable structure of the isotropic spin-$1/2$ Heisenberg (XXX) chain on `QuantumInformation.QubitSpace N`: site swap operators (`bitSwap`, `siteSwapOp`), spin-$1/2$ ladder and projection operators (`spinLoweringOp`, `spinRaisingOp`, `spinProjUpOp`, `spinProjDownOp`, `pauliDotOp`), global $\mathrm{SU}(2)$ and $\mathbb{Z}_2$ symmetries (`totalSpinX`, `totalSpinY`, `totalSpinZ`, `globalSpinFlipOp`), and the rational XXX $R$-matrix and Cayley $S$-matrix (`xxxRPoly`, `xxxRMatrix`, `cayleyExchangeOp`) with exact Yang--Baxter characterization and real unitarity.

**Main declarations**

- `XXXSpinChain.bitSwap`, `XXXSpinChain.siteSwapOp`, `XXXSpinChain.siteSwapOp_mul_disjoint`, `XXXSpinChain.siteSwapOp_braid_left`, `XXXSpinChain.siteSwapOp_braid_right`, `XXXSpinChain.norm_siteSwapOp_le_one`.
- `XXXSpinChain.spinLoweringOp`, `XXXSpinChain.spinRaisingOp`, `XXXSpinChain.spinProjUpOp`, `XXXSpinChain.spinProjDownOp`, `XXXSpinChain.pauliDotOp`, `XXXSpinChain.pauliDotOp_eq_two_smul_siteSwapOp_sub_one`, `XXXSpinChain.pauliDotOp_eq_ladder`.
- `XXXSpinChain.totalSpinX`, `XXXSpinChain.totalSpinY`, `XXXSpinChain.totalSpinZ`, `XXXSpinChain.globalSpinFlipOp`, `XXXSpinChain.commute_pauliDotOp_totalSpinX`, `XXXSpinChain.commute_pauliDotOp_globalSpinFlipOp`.
- `XXXSpinChain.xxxRPoly`, `XXXSpinChain.xxxRMatrix`, `XXXSpinChain.xxxRPoly_yangBaxter`, `XXXSpinChain.xxxRMatrix_yangBaxter`, `XXXSpinChain.xxxRPoly_yangBaxter_iff`, `XXXSpinChain.cayleyExchangeOp`, `XXXSpinChain.cayleyExchangeOp_eq_xxxRMatrix`, `XXXSpinChain.norm_cayleyExchangeOp_real_apply`.

**Literature-linked results**

- *theorem, exact match* — Site-swap permutations, spin-1/2 ladder/projection operators, Pauli dot product, global SU(2) spin generators, and the rational XXX Yang–Baxter equation on QubitSpace N. (109 declarations; Korepin, Bogoliubov & Izergin 1993; Yang 1967; Kirillov & Reshetikhin 1990)

**Sources**: [Korepin, Bogoliubov & Izergin 1993](https://doi.org/10.1017/cbo9780511628832), *Quantum Inverse Scattering Method and Correlation Functions*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Yang 1967](https://doi.org/10.1103/physrevlett.19.1312), *Some Exact Results for the Many-Body Problem in one Dimension with Repulsive Delta-Function Interaction*; [Kirillov & Reshetikhin 1990](https://doi.org/10.1142/9789812798329_0012), *Representations of the algebra U_q(sl(2)), q-orthogonal polynomials and invariants of links*


### Categorical Yang–Baxter Automorphisms and Braid Tensor-Power Towers

`PaperLib.Algebra.QuantumGroup.YangBaxterTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/YangBaxterTower.lean) · 86 public theorems · 22 definitions · 1,075 lines

An isomorphism `c : X ⊗ X ≅ X ⊗ X` on an object `X` of a monoidal category `C` satisfying the categorical braid (constant Yang–Baxter) equation on `X ⊗ (X ⊗ X)` induces a compatible tower of Artin braid representations `BraidGroup n →* Aut (tensorPow X n)` on `TauCeti.tensorPow X n`, specializing to Joyal–Street braided towers, symmetric permutation factorizations, and `ModuleCat` R-matrix towers.

**Main declarations**

- `CategoryTheory.MonoidalCategory.ybLeft3`, `CategoryTheory.MonoidalCategory.ybRight3`, `CategoryTheory.MonoidalCategory.IsYangBaxterEnd`, `CategoryTheory.MonoidalCategory.IsYangBaxterIso`, `CategoryTheory.MonoidalCategory.tensorPowCrossingIso`
- `CategoryTheory.MonoidalCategory.tensorPowCrossingIso_hom_comm`, `CategoryTheory.MonoidalCategory.tensorPowCrossingIso_hom_braid`
- `CategoryTheory.MonoidalCategory.yangBaxterBraidRep`, `CategoryTheory.MonoidalCategory.yangBaxterDiagramRep`, `TauCeti.BraidGroup.shiftHom`
- `CategoryTheory.MonoidalCategory.isYangBaxterIso_braiding`, `CategoryTheory.MonoidalCategory.braidedTensorPowRep`, `CategoryTheory.MonoidalCategory.braidedTensorPowDiagramRep`, `CategoryTheory.MonoidalCategory.involutiveTensorPowPermRep`, `CategoryTheory.MonoidalCategory.symmetricTensorPowPermRep`
- `CategoryTheory.MonoidalCategory.braidedTensorPowDiagramRep_torusBraid`, `CategoryTheory.MonoidalCategory.braidedTensorPowRep_descSweep`
- `CategoryTheory.MonoidalCategory.moduleRMatrixIso`, `CategoryTheory.MonoidalCategory.moduleRMatrixBraidRep`, `CategoryTheory.MonoidalCategory.finTwoTransvectionEquiv`, `CategoryTheory.MonoidalCategory.intTwoTransvectionEquiv`

**Literature-linked results**

- *theorem, exact match* — Categorical Yang–Baxter automorphisms on X ⊗ X, compatible towers of Artin braid-group representations on tensor powers, Joyal–Street braided towers, and symmetric-group specializations. (86 declarations; Joyal & Street 1993; Kassel 1995; Etingof, Gelaki, Nikshych & Ostrik 2015; Drinfeld 1992)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*; [Drinfeld 1992](https://doi.org/10.1007/bfb0101175), *On some unsolved problems in quantum group theory*


### Yangians in Drinfeld's New Realization

`PaperLib.Algebra.QuantumGroup.Yangian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Basic.lean) · 64 public theorems · 26 definitions · 1,144 lines

This file defines the Yangian `Yangian A d` associated to an integer matrix `A : Matrix ι ι ℤ` and symmetrizing scalars `d : ι → ℂ` via Drinfeld's second (new) presentation on generators `X⁺_{i, r}`, `X⁻_{i, r}`, `H_{i, r}` (`i : ι`, `r : ℕ`) subject to relations (Y1)–(Y6).

**Main declarations**

- `Yangian.Generator`, `Yangian.nestedComm`, `Yangian.Rel`, `Yangian`: Drinfeld presentation.
- `Yangian.xPos`, `Yangian.xNeg`, `Yangian.hGen`, `Yangian.lift`, `Yangian.hom_ext`, `Yangian.induction`: generators, defining relations (Y1)–(Y6), universal property, and induction.
- `Yangian.YangianSl2`, `Yangian.sl2E`, `Yangian.sl2F`, `Yangian.sl2H`, `Yangian.liftSl2`: rank-one specialization $Y(\mathfrak{sl}_2)$ and its simplified relations.
- `Yangian.evalMatSl2`, `Yangian.instNontrivialYangianSl2`: 2×2 matrix evaluation homomorphisms witnessing nontriviality of `YangianSl2`.
- `Yangian.embedSl2`, `Yangian.range_embedSl2_eq_adjoin`: canonical homomorphism $Y(\mathfrak{sl}_2) \to Y(\mathfrak{g})$ for a vertex with $a_{ii} = 2$ and $d_i \ne 0$, identifying its image with the subalgebra generated by $H_{i,r}, X^\pm_{i,r}$.
- `Yangian.subNeg`, `Yangian.subZero`, `Yangian.subPos`, `Yangian.subZero_comm`, `Yangian.subPos_mul_subZero_subset`, `Yangian.subZero_mul_subNeg_subset`, `Yangian.subPos_mul_subNeg_subset`, `Yangian.triangular_span`: triangular subalgebras, commutativity of $Y^0$, and the triangular decomposition $Y = Y^- Y^0 Y^+$.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*


### Counit, Degree-`(0, 1)` Generation, and Standard Lean axioms Bialgebra Base Cases for Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.Bialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Bialgebra.lean) · 20 public theorems · 5 definitions · 565 lines

This file constructs the standard Lean axioms counit, generation, and base-case bialgebra infrastructure for Yangians:

- the counit `Yangian.counit : Yangian A d →ₐ[ℂ] ℂ` and unconditional nontriviality of `Yangian A d`,
- the left ideal `Yangian.vermaPosLeftIdeal` generated by raising generators and its right-Cartan stability (`Yangian.vermaPosLeftIdeal_mul_subZero`),
- generation of `Yangian A d` by `{X±_{i, 0}, H_{i, 0}, H_{i, 1}}` whenever `∀ i, A i i = 2` and `∀ i, d i ≠ 0` (`Yangian.adjoin_degree_zero_and_hGen_one_eq_top`) and the resulting uniqueness criterion for algebra homomorphisms (`Yangian.algHom_ext_of_degree_zero_and_hGen_one`),
- pure-tensor nonvanishing (`Yangian.bialgebraModule_tmul_ne_zero`) and zero-primitivity sharpness (`Yangian.not_isPrimitiveVector_zero`),
- standard Lean axioms `Bialgebra ℂ` instances on empty-rank `Yangian A d` (`Yangian.bialgebraOfIsEmpty`) and on the RTT Yangian `YangianGl2` (`Yangian.instBialgebraYangianGl2`).

**Main declarations**

- `Yangian.counit`, `Yangian.instNontrivialYangian`: counit homomorphism and nontriviality of `Yangian A d`.
- `Yangian.vermaPosLeftIdeal`, `Yangian.subPos_mem_vermaPosLeftIdeal_of_counit_eq_zero`, `Yangian.xPos_mul_hGen_mem_vermaPosLeftIdeal`, `Yangian.vermaPosLeftIdeal_mul_subZero`: raising left ideal and right multiplication by `subZero A d`.
- `Yangian.adjoin_degree_zero_and_hGen_one_eq_top`, `Yangian.algHom_ext_of_degree_zero_and_hGen_one`: generation in degrees `0` and `1` and algebra-homomorphism extensionality.
- `Yangian.bialgebraModule_tmul_ne_zero`, `Yangian.not_isPrimitiveVector_zero`: pure-tensor nonvanishing and zero-primitivity sharpness guard.
- `Yangian.bialgebraOfIsEmpty`, `Yangian.counitGl2`, `Yangian.instBialgebraYangianGl2`: standard Lean axioms bialgebra structures on empty-rank `Yangian A d` and on `YangianGl2`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Levendorskii 1993](https://doi.org/10.1016/0393-0440(93)90084-r), *On generators and defining relations of Yangians*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*


### Drinfeld's Yangian Coproduct, Bialgebra Structure, and Tensor-Product Primitivity

`PaperLib.Algebra.QuantumGroup.Yangian.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Coproduct.lean) · 13 public theorems · 2 definitions · 338 lines

Flags: **1 megatheorem** (stated, not proved) · 13 results depend on megatheorems

This file states Drinfeld's bialgebra coproduct theorem (`PaperLib.Yangian.drinfeld_yangian_comul`) for `Yangian A d` over any finite-type Cartan matrix `A` (`hA : A.IsFiniteCartan`) with nonzero symmetrizing scalars `d` (`hd : ∀ i, d i ≠ 0`, `hsym : ∀ i j, d i * A i j = d j * A j i`), and derives its canonical bialgebra and representation-theoretic corollaries:

- Drinfeld's `ℂ`-algebra comultiplication `PaperLib.Yangian.comul` satisfying Drinfeld's degree-`(0, 1)` formulas, together with its all-mode raising expansion `PaperLib.Yangian.comul_xPos_sub_mem` modulo `Yangian.nonSimpleRightPosSpan`,
- the canonical `Bialgebra ℂ (Yangian A d)` structure `PaperLib.Yangian.bialgebra` (and global instance `PaperLib.Yangian.instBialgebraYangianSl2` on `YangianSl2`),
- tensor-product primitivity `PaperLib.Yangian.isPrimitiveVector_tmul` of pure tensors `v ⊗ w` in `TauCeti.BialgebraModule.Tensor ℂ (Yangian A d) V W` with highest-weight convolution `fun i ↦ weightMul (μV i) (μW i)`, and Drinfeld-polynomial multiplicativity `PaperLib.Yangian.hasDrinfeldPoly_tmul`.

**Megatheorems (literature results taken as axioms)**

- `drinfeld_yangian_comul` — Drinfeld's Yangian comultiplication theorem (Drinfeld, 1985, Thm [Drinfeld 1990; Drinfeld 1987; Guay, Nakajima & Wendlandt 2018]

**Main definitions**

- `PaperLib.Yangian.comul`, `PaperLib.Yangian.bialgebra`, `PaperLib.Yangian.instBialgebraYangianSl2`: Drinfeld's coproduct and canonical `Bialgebra ℂ` structure on `Yangian A d` and `YangianSl2`.

**Main results**

- `PaperLib.Yangian.drinfeld_yangian_comul`: existence of Drinfeld's coassociative, counital coproduct for symmetrizable finite-type Cartan data `(A, d)`.
- `PaperLib.Yangian.comul_coassoc`, `PaperLib.Yangian.counit_map_comul`, `PaperLib.Yangian.map_counit_comul`, `PaperLib.Yangian.comul_xPos_zero`, `PaperLib.Yangian.comul_xNeg_zero`, `PaperLib.Yangian.comul_hGen_zero`, `PaperLib.Yangian.comul_hGen_one_sub_mem`, `PaperLib.Yangian.comul_xPos_sub_mem`: bialgebra laws and generator coproduct formulas in degrees `0`, `1`, and arbitrary raising mode `r : ℕ`.
- `PaperLib.Yangian.isFiniteCartan_sl2Cartan`, `PaperLib.Yangian.drinfeld_yangian_comul_hyps_b2`, `PaperLib.Yangian.map_counit_mem_nonSimpleRightPosSpan`: base Cartan and counit theorems (under standard Lean axioms).
- `PaperLib.Yangian.isPrimitiveVector_tmul`, `PaperLib.Yangian.hasDrinfeldPoly_tmul`: tensor-product primitivity and multiplicativity of Drinfeld polynomials over `TauCeti.BialgebraModule.Tensor`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1990](https://doi.org/10.1142/9789812798336_0013), *Hopf algebras and the quantum Yang-Baxter equation*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*; [Chari & Pressley 1991](https://doi.org/10.1515/crll.1991.417.87), *Fundamental representations of Yangians and singularities of R-matrices*


### Quasi-Split Twisted Yangians in Drinfeld's Presentation

`PaperLib.Algebra.QuantumGroup.Yangian.DrinfeldTwisted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/DrinfeldTwisted.lean) · 43 public theorems · 22 definitions · 1,210 lines

This module formalizes the quasi-split twisted Yangian `Yangian.DrinfeldTwisted.TwistedYangian` over an arbitrary commutative `ℚ`-algebra `R` with deformation parameter `ℏ : R`, associated to an integer matrix `C : Matrix ι ι ℤ` and a permutation `τ : Equiv.Perm ι`, via Drinfeld's current presentation on Cartan generators `h_{i, r}` and symmetric-pair generators `b_{i, r}`.

**Main declarations**

- `Yangian.DrinfeldTwisted.Gen`, `Yangian.DrinfeldTwisted.Rel`, `Yangian.DrinfeldTwisted.TwistedYangian`: generators, defining relations, and quotient algebra.
- `Yangian.DrinfeldTwisted.hGen`, `Yangian.DrinfeldTwisted.bGen`, `Yangian.DrinfeldTwisted.hSeries`, `Yangian.DrinfeldTwisted.bSeries`, `Yangian.DrinfeldTwisted.hCircSeries`: generators and generating formal power series.
- `Yangian.DrinfeldTwisted.lift`, `Yangian.DrinfeldTwisted.hom_ext`, `Yangian.DrinfeldTwisted.induction`: universal property and induction principle.
- `Yangian.DrinfeldTwisted.hGen_tau`, `Yangian.DrinfeldTwisted.hGen_even_eq_zero_of_fixed`, `Yangian.DrinfeldTwisted.counit`, `Yangian.DrinfeldTwisted.scalingEquiv`: symmetry of Cartan generators, fixed-node vanishing, counit, and parameter scaling isomorphism.
- `Yangian.DrinfeldTwisted.nontrivial_twistedYangian`, `Yangian.DrinfeldTwisted.hGen_zero_ne_zero_of_ne_tau`, `Yangian.DrinfeldTwisted.hGen_zero_ne_zero_of_orth_pair`: general positive and negative non-degeneracy witnesses under standard Lean axioms.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Lu, Wang & Zhang 2025](https://doi.org/10.1007/s00220-025-05263-z), *Affine iQuantum Groups and Twisted Yangians in Drinfeld Presentations*; [Guay & Regelskis 2016](https://doi.org/10.1007/s00209-016-1649-2), *Twisted Yangians for symmetric pairs of types B, C, D*


### Evaluation Representation and Witnesses for Type AIII Twisted Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.DrinfeldTwistedRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/DrinfeldTwistedRep.lean) · 19 public theorems · 13 definitions · 764 lines

This module constructs an explicit evaluation representation in `M₄(M₂(R))` of the quasi-split twisted Yangian `TwistedYangian R (CartanMatrix.A 3) (TauCeti.graphPermA 3) 1` over any commutative `ℚ`-algebra `R`, proving `h_{0, 0} ≠ 0` and `h_{1, 0} = 0` under standard Lean axioms.

**Main declarations**

- `Yangian.DrinfeldTwisted.typeAIIIThreeEvalHom`: explicit `M₄(M₂(R))` representation of the type `AIII₃` twisted Yangian at `ℏ = 1`.
- `Yangian.DrinfeldTwisted.typeAIIIThreeEvalHom_hGen`, `Yangian.DrinfeldTwisted.typeAIIIThreeEvalHom_bGen`, `Yangian.DrinfeldTwisted.a3Hg`, `Yangian.DrinfeldTwisted.a3Bg`: generator images and `@[simp]` evaluation API.
- `Yangian.DrinfeldTwisted.typeAIII_three_hGen_zero_ne_zero`: non-vanishing of `h_{0, 0}` over any nontrivial commutative `ℚ`-algebra `R`.
- `Yangian.DrinfeldTwisted.typeAIII_three_witness`: simultaneous witness `h_{0, 0} ≠ 0` and `h_{1, 0} = 0` over `ℚ`.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Lu, Wang & Zhang 2025](https://doi.org/10.1007/s00220-025-05263-z), *Affine iQuantum Groups and Twisted Yangians in Drinfeld Presentations*


### Degree Filtration and Iterated Root-Vector Brackets on the Yangian

`PaperLib.Algebra.QuantumGroup.Yangian.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Filtration.lean) · 67 public theorems · 9 definitions · 1,103 lines

This file equips `Yangian A d` with Levendorskii's degree filtration `yangianFiltration` in which every Drinfeld generator `X⁺_{i, r}`, `X⁻_{i, r}`, and `H_{i, r}` has degree `r`, establishes the filtered-algebra laws and commutator shift congruences modulo lower filtration degree, constructs the involutive Chevalley automorphism `chevalleyInvolution`, defines iterated root-vector brackets `rootBracketPos`, `rootBracketNeg`, and `rootBracketH`, and proves presentation-level decomposition independence modulo lower filtration degree. General unconditional decomposition independence for arbitrary finite-type Cartan matrices is proved in `PaperLib.QuantumGroups.Yangian.RootVectors`.

**Main declarations**

- `Yangian.Generator.deg`, `Yangian.yangianFiltration`, `Yangian.yangianFiltration_mono`, `Yangian.mul_mem_yangianFiltration`, `Yangian.comm_mem_yangianFiltration`, `Yangian.exists_mem_yangianFiltration`, `Yangian.iSup_yangianFiltration`, `Yangian.yangianFiltration_zero_eq_adjoin`, `Yangian.yangianFiltration_sl2_zero_lt_one`: degree filtration $Y(\mathfrak{g})_r$, filtered-algebra properties, exhaustiveness, degree-zero subalgebra identification, and nontriviality on `YangianSl2`.
- `Yangian.chevalleyInvolution`, `Yangian.chevalleyInvolution_mem_yangianFiltration`, `Yangian.chevalleyInvolution_rootBracketPos`, `Yangian.chevalleyInvolution_rootBracketNeg`: involutive Chevalley $\mathbb{C}$-algebra automorphism exchanging $X^+_{i, r}$ and $X^-_{i, r}$ with sign $(-1)^r$.
- `Yangian.xPos_comm_shift_mem_yangianFiltration`, `Yangian.xNeg_comm_shift_mem_yangianFiltration`, `Yangian.hGen_xPos_comm_shift_mem_yangianFiltration`, `Yangian.hGen_xNeg_comm_shift_mem_yangianFiltration`, `Yangian.xPos_self_comm_mem_yangianFiltration`, `Yangian.xNeg_self_comm_mem_yangianFiltration`, `Yangian.xPos_comm_xPos_of_cartan_zero`, `Yangian.xNeg_comm_xNeg_of_cartan_zero`: commutator shift congruences from (Y3)/(Y5) and Cartan-zero vanishing from (Y6).
- `Yangian.rootBracketPos`, `Yangian.rootBracketNeg`, `Yangian.rootBracketH`, `Yangian.rootBracketH_singleton`, `Yangian.rootBracketPos_mem_yangianFiltration`, `Yangian.rootBracketNeg_mem_yangianFiltration`, `Yangian.rootBracketH_mem_yangianFiltration`: iterated root-vector brackets $X^\pm_{\alpha, r}$, $H_{\alpha, r}$ and filtration membership.
- `Yangian.rootBracketPos_sub_mem_of_length_le_two`, `Yangian.rootBracketNeg_sub_mem_of_length_le_two`, `Yangian.rootBracketH_sub_mem_of_length_le_two`, `Yangian.rootBracketPos_triple_sub_mem_yangianFiltration`, `Yangian.rootBracketNeg_triple_sub_mem_yangianFiltration`, `Yangian.rootBracketH_triple_sub_mem_yangianFiltration`, `Yangian.rootBracketPos_sub_mem_of_nonadj_zero`, `Yangian.rootBracketNeg_sub_mem_of_nonadj_zero`, `Yangian.rootBracketH_sub_mem_of_nonadj_zero`, `Yangian.rootBracketH_sub_mem_of_rootBracketNeg`: decomposition independence modulo lower filtration degree for pairs, triangle-free triples, and nonadjacent-commuting sequences.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*; [Levendorskii 1993](https://doi.org/10.1016/0393-0440(93)90084-r), *On generators and defining relations of Yangians*


### The RTT Yangian $Y(\mathfrak{gl}_2)$, Comultiplication, and Gauss Embedding

`PaperLib.Algebra.QuantumGroup.Yangian.Gl2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Gl2.lean) · 23 public theorems · 34 definitions · 1,324 lines

This file defines the RTT presentation of the Yangian `YangianGl2` for $\mathfrak{gl}_2$, constructs its comultiplication `comulGl2 : YangianGl2 →ₐ[ℂ] YangianGl2 ⊗[ℂ] YangianGl2` and transpose anti-homomorphism `transposeGl2 : YangianGl2 →ₐ[ℂ] YangianGl2ᵐᵒᵖ`, and establishes the Gauss decomposition (`d1Inv`, `gaussE`, `gaussF`, `gaussD2`, `gaussH`) together with the Drinfeld–Gauss embedding `embedSl2ToGl2 : YangianSl2 →ₐ[ℂ] YangianGl2`.

**Main declarations**

- `Yangian.Gl2Generator`, `Yangian.Gl2Rel`, `Yangian.YangianGl2`, `Yangian.tGen`, `Yangian.tCoeff`, `Yangian.tCoeff_rtt`, `Yangian.liftGl2`, `Yangian.gl2_hom_ext`, `Yangian.gl2_induction`: RTT presentation of $Y(\mathfrak{gl}_2)$.
- `Yangian.comulGl2`, `Yangian.comulGl2_tGen`, `Yangian.comulGl2_tCoeff`: comultiplication on $Y(\mathfrak{gl}_2)$.
- `Yangian.transposeGl2`: transpose anti-homomorphism $t_{ij}(u) \mapsto t_{ji}(u)$.
- `Yangian.d1Inv`, `Yangian.gaussE`, `Yangian.gaussF`, `Yangian.gaussD2`, `Yangian.gaussH`, `Yangian.embedSl2ToGl2`: Gauss decomposition and embedding $Y(\mathfrak{sl}_2) \to Y(\mathfrak{gl}_2)$.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Brundan & Kleshchev 2004](https://doi.org/10.1007/s00220-004-1249-6), *Parabolic Presentations of the Yangian*; [Nazarov 1991](https://doi.org/10.1007/bf00401646), *Quantum Berezinian and the classical Capelli identity*; [Molev, Nazarov & Olshanski 1996](https://doi.org/10.1070/rm1996v051n02abeh002772), *Yangians and classical Lie algebras*


### Evaluation Representations and Tensor Products for $Y(\mathfrak{gl}_2)$

`PaperLib.Algebra.QuantumGroup.Yangian.Gl2Eval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Gl2Eval.lean) · 13 public theorems · 10 definitions · 736 lines

This file constructs evaluation representations of `YangianGl2` (including fundamental 2-dimensional modules and $\mathfrak{gl}_2$-Verma modules on `Polynomial ℂ`), proves the multiplicative rule for primitive vectors in tensor products, deduces the existence of finite-dimensional highest-weight $Y(\mathfrak{sl}_2)$-modules for every monic Drinfeld polynomial, and proves unconditional nontriviality of the $Y(\mathfrak{sl}_2)$ Verma left ideal for every weight sequence.

**Main declarations**

- `Yangian.evalGl2`, `Yangian.evalFundGl2`, `Yangian.evalVermaGl2`, `Yangian.instNontrivialYangianGl2`: $\mathfrak{gl}_2$-evaluation homomorphisms, fundamental 2-dimensional modules, and Verma evaluation modules.
- `Yangian.tensorRep`, `Yangian.IsGl2PrimVector`, `Yangian.gl2PrimWeight`, `Yangian.isGl2PrimVector_embedSl2`, `Yangian.isGl2PrimVector_tensorRep`, `Yangian.hasDrinfeldPoly_tensorRep`, `Yangian.isGl2PrimVector_evalFundGl2`, `Yangian.not_isGl2PrimVector_evalFundGl2_lower`, `Yangian.exists_finite_module_primitive_of_hasDrinfeldPoly`, `Yangian.isGl2PrimVector_evalVermaGl2`, `Yangian.one_notMem_sl2VermaIdeal`: tensor products of $Y(\mathfrak{gl}_2)$-representations, multiplicativity of Drinfeld polynomials on primitive vectors, sufficiency of Drinfeld polynomials for finite-dimensional $Y(\mathfrak{sl}_2)$-modules, and nontriviality of the $Y(\mathfrak{sl}_2)$ Verma ideal for arbitrary weights.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev, Nazarov & Olshanski 1996](https://doi.org/10.1070/rm1996v051n02abeh002772), *Yangians and classical Lie algebras*; [Chari & Pressley 1990](https://doi.org/10.5169/seals-57909), *Yangians and R-matrices*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*


### Formal Laurent Series at Infinity and Drinfeld Polynomials for Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.Laurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Laurent.lean) · 54 public theorems · 18 definitions · 1,459 lines

This module develops formal Laurent series at infinity `ℂ((u⁻¹))` (modeled canonically via `LaurentSeries ℂ` with indeterminate `T = u⁻¹`), including the polynomial embedding `u ↦ T⁻¹`, the shift and scaling `ℂ`-algebra automorphisms `u ↦ u + c` and `u ↦ u / d`, highest-weight generating series, the Drinfeld polynomial predicate `HasDrinfeldPoly`, the scaling lemma, and the unique Laurent factorization with explicit coefficient recurrences.

**Main declarations**

- `Yangian.polyToLaurent`: `ℂ`-algebra embedding `ℂ[u] →ₐ[ℂ] ℂ((u⁻¹))` sending `X ↦ T⁻¹`.
- `Yangian.laurentShift`: `ℂ`-algebra automorphism of `LaurentSeries ℂ` sending `u ↦ u + c`, with explicit coefficient formulas for `laurentShift 1` and compatibility with `polyToLaurent`.
- `Yangian.laurentScale`: `ℂ`-algebra automorphism of `LaurentSeries ℂ` sending `u ↦ u / d` (`d ≠ 0`), compatible with `laurentShift` and `polyToLaurent`.
- `Yangian.weightSeries`, `Yangian.weightMul`: generating series `1 + ∑ r ≥ 0, μ r * u⁻¹ ^ (r + 1)` and convolution of highest-weight sequences.
- `Yangian.HasDrinfeldPoly`, `Yangian.hasDrinfeldPoly_unique`, `Yangian.hasDrinfeldPoly_natDegree`, `Yangian.hasDrinfeldPoly_scale`: Drinfeld polynomial predicate, uniqueness, degree identity `μ 0 = d * P.natDegree`, and scaling equivalence.
- `Yangian.IsMonicLaurentOfDeg`, `Yangian.existsUnique_drinfeldLaurent`, `Yangian.drinfeldLaurent_coeff_nonneg`, `Yangian.drinfeldLaurent_coeff_pos`, `Yangian.hasDrinfeldPoly_iff_coeff_pos_eq_zero`: unique monic degree-`n` Laurent series factorization of `weightSeries μ` when `μ 0 = n`, explicit coefficient recurrences, and polynomiality criterion.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Chari & Pressley 1991](https://doi.org/10.1515/crll.1991.417.87), *Fundamental representations of Yangians and singularities of R-matrices*


### PBW Monomials, Base Cases, and Sharpness Counterexamples for Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.Monomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Monomials.lean) · 26 public theorems · 9 definitions · 1,091 lines

This file defines Levendorskii's PBW generator index type `PbwGenIndex`, canonical block linear order `PbwGenIndex.stdLinearOrder`, indexed PBW generators `pbwGen`, and ordered PBW monomials `pbwMonomial`.

**Main declarations**

- `Yangian.PbwGenIndex`, `Yangian.PbwGenIndex.stdLinearOrder`, `Yangian.pbwGen`, `Yangian.pbwMonomial`: PBW generator indices, canonical block linear order, root-vector PBW generators, and ordered PBW monomials.
- `Yangian.pbwMonomial_add_of_lt`, `Yangian.pbwMonomial_mul_hGen_of_support_hGen`, `Yangian.pbwMonomial_mem_subPos`, `Yangian.pbwMonomial_mem_subNeg`, `Yangian.pbwMonomial_mem_subZero`: structural multiplication and triangular-subalgebra lemmas.
- `Yangian.pbwBasisOfIsEmpty`, `Yangian.sl2OrderedPbwSpan_eq_top`: standard Lean axioms PBW base cases.
- `Yangian.isFiniteCartan_a2`, `Yangian.not_linearIndependent_pbwMonomial_a2_nonsymmetrizing`, `Yangian.vermaGen_eq_zero_a2_nonsymmetrizing`: sharpness counterexamples (under standard Lean axioms) without symmetrizability.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*


### Levendorskii's PBW Basis Theorem, Rank-One Isomorphism, and Verma Nonvanishing

`PaperLib.Algebra.QuantumGroup.Yangian.Pbw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Pbw.lean) · 14 public theorems · 10 definitions · 943 lines

Flags: **1 megatheorem** (stated, not proved) · 15 results depend on megatheorems

This file states Levendorskii's Poincaré–Birkhoff–Witt basis theorem (`PaperLib.Yangian.levendorskii_pbw`) for `Yangian A d` over any finite-type Cartan matrix `A` (`hA : A.IsFiniteCartan`) with nonzero symmetrizing scalars `d` (`hd : ∀ i, d i ≠ 0`, `hsym : ∀ i j, d i * A i j = d j * A j i`), proves unconditional existence of admissible root words and degree partitions (`PaperLib.Yangian.exists_rootWord_and_degPartition`), and derives its canonical structural and representation-theoretic corollaries:

- the `ℂ`-basis `PaperLib.Yangian.pbwBasis` of ordered PBW monomials in any fixed linear order on `PbwGenIndex (PosRoot A) ι`,
- injectivity `PaperLib.Yangian.embedSl2_injective` of `Yangian.embedSl2` and the resulting `ℂ`-algebra isomorphism `PaperLib.Yangian.embedSl2Equiv : YangianSl2 ≃ₐ[ℂ] subalgebraYi A d i` identifying the rank-one vertex subalgebra $Y_i \subseteq Y(\mathfrak{g})$ with $Y(\mathfrak{sl}_2)$,
- nonvanishing `PaperLib.Yangian.one_notMem_vermaLeftIdeal` and `PaperLib.Yangian.vermaGen_ne_zero` of all Verma modules `VermaModule A d μ` (via `PaperLib.Yangian.levendorskii_pbw`), together with simplicity and highest-weight structure of `IrreducibleQuot A d μ` for every weight family `μ : ι → ℕ → ℂ`.

**Megatheorems (literature results taken as axioms)**

- `levendorskii_pbw` — Levendorskii's Poincaré–Birkhoff–Witt theorem (S [Levendorskii 1993; Molev 2007]

**Main definitions**

- `PaperLib.Yangian.pbwBasis`: canonical `Module.Basis` of `Yangian A d` indexed by ordered PBW monomials.
- `PaperLib.Yangian.embedSl2Equiv`: `ℂ`-algebra isomorphism $Y(\mathfrak{sl}_2) \simeq_{\mathbb{C}} Y_i$.

**Main results**

- `PaperLib.Yangian.levendorskii_pbw`: Levendorskii's PBW basis theorem for `Yangian A d`.
- `PaperLib.Yangian.exists_rootWord_and_degPartition`: unconditional existence (under standard Lean axioms) of admissible root words and degree partitions for any finite-type Cartan matrix.
- `PaperLib.Yangian.embedSl2_injective`: injectivity of the rank-one vertex embedding `embedSl2`.
- `PaperLib.Yangian.one_notMem_vermaLeftIdeal`, `PaperLib.Yangian.vermaGen_ne_zero`, `PaperLib.Yangian.isSimpleModule_irreducibleQuot_of_symm`, `PaperLib.Yangian.isHighestWeightModule_irreducibleQuot_of_symm`: Verma nonvanishing and existence of simple highest-weight quotients $L(\mu)$ for all weights $\mu$ (via `PaperLib.Yangian.levendorskii_pbw`).

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*


### Highest-Weight Representations of Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Representation.lean) · 75 public theorems · 22 definitions · 1,365 lines

Representation theory of `Yangian A d`: weight spaces, primitive vectors, highest-weight modules, highest-weight structure of finite-dimensional irreducible modules, root-lattice grading, irreducibility of rank-one cyclic submodules $Y_i v$, Verma modules, and existence and uniqueness of irreducible highest-weight modules $L_{\lambda(u)}$.

**Main declarations**

- `Yangian.weightSpace`, `Yangian.IsPrimitiveVector`, `Yangian.IsHighestWeightVector`, `Yangian.IsHighestWeightModule`, `Yangian.vacuumSubspace`, `Yangian.EvalMatSl2Space`.
- `Yangian.hGen_smul_mem_vacuumSubspace`, `Yangian.exists_isPrimitiveVector_of_finiteDimensional`, `Yangian.exists_isHighestWeightModule_of_isSimpleModule`.
- `Yangian.IsNegWord`, `Yangian.negWeightSpan`, `Yangian.hwWeightPiece`, `Yangian.iSup_hwWeightPiece_eq_top`, `Yangian.iSupIndep_hwWeightPiece`, `Yangian.submodule_eq_iSup_inf_hwWeightPiece`, `Yangian.eq_zero_and_mem_span_of_isPrimitive_of_isSimpleModule`.
- `Yangian.sl2CyclicSubmodule`, `Yangian.isSimpleModule_sl2CyclicSubmodule`, `Yangian.isHighestWeightModule_sl2CyclicSubmodule`.
- `Yangian.vermaLeftIdeal`, `Yangian.VermaModule`, `Yangian.vermaGen`, `Yangian.vermaLift`, `Yangian.maxProperSubmodule`, `Yangian.IrreducibleQuot`, `Yangian.irreducibleHighestWeightEquiv`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Chari & Pressley 1991](https://doi.org/10.1515/crll.1991.417.87), *Fundamental representations of Yangians and singularities of R-matrices*


### Positive Roots, Root-Vector Words, and Rank-One Vertex Subalgebras for Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.RootSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/RootSystem.lean) · 40 public theorems · 10 definitions · 673 lines

This file connects Drinfeld's presentation `Yangian A d` to the Serre-presented Lie algebra `Matrix.ToLieAlgebra ℂ A` of a finite-type Cartan matrix `A`, defines positive roots `PosRoot A`, admissible simple-root bracket decompositions `IsRootWord`, and the rank-one vertex subalgebras `subalgebraYi A d i`.

**Main declarations**

- `Yangian.listWeight`, `Yangian.rootEigenvalue`, `Yangian.lieRootSpace`, `Yangian.IsPosRoot`, `Yangian.PosRoot`, `Yangian.PosRoot.simple`: positive roots in `ι →₀ ℕ` via simultaneous Cartan eigenspaces of `Matrix.ToLieAlgebra ℂ A`.
- `Yangian.lieRootBracketPos`, `Yangian.lieRootBracketNeg`, `Yangian.IsRootWord`, `Yangian.serreE_ne_zero`, `Yangian.isRootWord_singleton`, `Yangian.PosRoot.exists_isRootWord`, `Yangian.IsRootWord.lieRootBracketNeg_ne_zero`, `Yangian.finite_posRoot`: iterated Lie root-vector words and standard Lean axioms root structure for finite-type Cartan matrices.
- `Yangian.subalgebraYi`, `Yangian.range_embedSl2_eq_subalgebraYi`: rank-one vertex subalgebra $Y_i \subseteq Y(\mathfrak{g})$.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*


### Unconditional Root-Vector Decomposition Independence on the Yangian

`PaperLib.Algebra.QuantumGroup.Yangian.RootVectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/RootVectors.lean) · 6 public theorems · 4 definitions · 920 lines

This file proves under standard Lean axioms that for any finite-type Cartan matrix `A` (`hA : A.IsFiniteCartan`) and nonzero scalars `d` (`hd : ∀ i, d i ≠ 0`), the iterated root-vector brackets `rootBracketPos`, `rootBracketNeg`, and `rootBracketH` depend modulo lower filtration degree `yangianFiltration A d r` only on the sequence of simple-root vertices `L.map Prod.fst` and total degree `(L.map Prod.snd).sum = r + 1`, independent of how the total degree is partitioned across the individual generators.

**Main declarations**

- `Yangian.rootBracketPos_sub_mem_yangianFiltration`, `Yangian.rootBracketNeg_sub_mem_yangianFiltration`, `Yangian.rootBracketH_sub_mem_yangianFiltration`: unconditional decomposition independence modulo `yangianFiltration A d r` for total degree `r + 1`.
- `Yangian.rootBracketPos_sub_mem_pred`, `Yangian.rootBracketNeg_sub_mem_pred`, `Yangian.rootBracketH_sub_mem_pred`: positive-degree (`0 < r`, `r - 1`) formulations.

**Sources**: [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Levendorskii 1993](https://doi.org/10.1007/bf00739587), *On PBW bases for Yangians*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*


### Spectral Shift Automorphisms of Yangians

`PaperLib.Algebra.QuantumGroup.Yangian.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Shift.lean) · 35 public theorems · 7 definitions · 900 lines

This file constructs the spectral shift algebra automorphism $\tau_a : Y(\mathfrak{g}) \xrightarrow{\sim} Y(\mathfrak{g})$ ($a \in \mathbb{C}$) in Drinfeld's second presentation, sending each mode $Z_{i, r}$ ($Z \in \{X^+, X^-, H\}$) to $\sum_{k = 0}^r \binom{r}{k} a^{r - k} Z_{i, k}$, and develops its interaction with formal Laurent weight generating series, Drinfeld polynomials, and highest-weight representations.

**Main declarations**

- `Yangian.spectralShiftHom`, `Yangian.spectralShift`: the spectral shift $\mathbb{C}$-algebra endomorphism and automorphism of `Yangian A d`, satisfying `spectralShiftHom A d 0 = id` and `(spectralShiftHom A d a).comp (spectralShiftHom A d b) = spectralShiftHom A d (a + b)`.
- `Yangian.evalMatSl2_comp_spectralShiftHom`: compatibility of `spectralShiftHom` on `YangianSl2` with the $2 \times 2$ matrix evaluation homomorphisms `evalMatSl2`.
- `Yangian.shiftWeight`, `Yangian.laurentShift_neg_weightSeries`, `Yangian.hasDrinfeldPoly_shiftWeight`: binomial shift action on highest-weight sequences, compatibility with `laurentShift (-a)` on `weightSeries`, and shift of Drinfeld polynomials $P(u) \mapsto P(u - a)$.
- `Yangian.SpectralShiftModule`, `Yangian.spectralShiftLinearEquiv`, `Yangian.isSimpleModule_spectralShiftModule_iff`, `Yangian.isPrimitiveVector_spectralShiftModule`, `Yangian.isHighestWeightVector_spectralShiftModule`, `Yangian.isHighestWeightModule_spectralShiftModule`: pullback module structure along `spectralShift A d a`, preserving finite dimensionality, simplicity, and highest-weight structure with shifted weights `fun i ↦ shiftWeight a (μ i)`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Chari & Pressley 1990](https://doi.org/10.5169/seals-57909), *Yangians and R-matrices*


### Coproduct and Tensor Product Modules for $Y(\mathfrak{sl}_2)$

`PaperLib.Algebra.QuantumGroup.Yangian.Sl2Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Sl2Coproduct.lean) · 28 public theorems · 13 definitions · 1,120 lines

Over `ℂ`, we construct the coassociative Drinfeld–Levendorskii–Guay coproduct $\Delta : Y(\mathfrak{sl}_2) \to Y(\mathfrak{sl}_2) \otimes_{\mathbb{C}} Y(\mathfrak{sl}_2)$ (`Yangian.sl2Coproduct`) unconditionally via `Yangian.liftSl2FromLow`, evaluate it on the degree-$0$ and degree-$1$ generators $e_0, f_0, h_0, h_1, e_1, f_1$, prove coassociativity (`Yangian.sl2Coproduct_coassoc`), and equip tensor products of left `YangianSl2`-modules with their canonical `YangianSl2`-module structure via `Yangian.sl2TensorAction` and `Yangian.Sl2Tensor`.

**Main declarations**

- `Yangian.sl2Coproduct`: complex algebra homomorphism `YangianSl2 →ₐ[ℂ] YangianSl2 ⊗[ℂ] YangianSl2`.
- `Yangian.sl2Coproduct_sl2E_zero`, `Yangian.sl2Coproduct_sl2F_zero`, `Yangian.sl2Coproduct_sl2H_zero`, `Yangian.sl2Coproduct_sl2H_one`, `Yangian.sl2Coproduct_sl2E_one`, `Yangian.sl2Coproduct_sl2F_one`: explicit formulas on low-degree generators.
- `Yangian.sl2Coproduct_coassoc`: coassociativity of `Yangian.sl2Coproduct`.
- `Yangian.sl2TensorAction`, `Yangian.sl2TensorAction_tmul`: action of `YangianSl2` on `M ⊗[ℂ] N`.
- `Yangian.Sl2Tensor`: bundled tensor product of two `YangianSl2`-modules over `ℂ` carrying canonical `Module YangianSl2` and `IsScalarTower ℂ YangianSl2` instances without scalar diamonds.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*; [Levendorskii 1993](https://doi.org/10.1016/0393-0440(93)90084-r), *On generators and defining relations of Yangians*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*


### Evaluation Representations $W_m(a)$ and $\mathfrak{sl}_2$-Triple for $Y(\mathfrak{sl}_2)$

`PaperLib.Algebra.QuantumGroup.Yangian.Sl2Eval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Sl2Eval.lean) · 12 public theorems · 12 definitions · 454 lines

This module constructs the canonical finite-dimensional evaluation representations $W_m(a)$ (`Yangian.Sl2EvalModule m a`, Chari–Pressley Proposition 3.5) for `YangianSl2`, establishes the explicit generator actions on the standard basis (and the specialized $m = 1$ actions on $W_1(a)$), and verifies that `(sl2H 0, sl2E 0, sl2F 0)` forms a canonical `IsSl2Triple` inside `YangianSl2` (`Yangian.isSl2Triple_sl2`).

**Main declarations**

- `Yangian.Sl2EvalModule`, `Yangian.Sl2EvalModule.basis`, `Yangian.Sl2EvalModule.stdBasis`, `Yangian.Sl2EvalModule.evalAlgHom`: the $(m+1)$-dimensional evaluation representation $W_m(a)$.
- `Yangian.Sl2EvalModule.sl2E_smul_basis`, `Yangian.Sl2EvalModule.sl2F_smul_basis`, `Yangian.Sl2EvalModule.sl2H_smul_basis`: Chari–Pressley basis formulas for $W_m(a)$.
- `Yangian.Sl2EvalModule.sl2E_one_basis_zero`, `Yangian.Sl2EvalModule.sl2E_one_basis_one`, `Yangian.Sl2EvalModule.sl2F_one_basis_zero`, `Yangian.Sl2EvalModule.sl2F_one_basis_one`, `Yangian.Sl2EvalModule.sl2H_one_basis_zero`, `Yangian.Sl2EvalModule.sl2H_one_basis_one`: specialized $m = 1$ actions on $W_1(a)$.
- `Yangian.isSl2Triple_sl2`: `IsSl2Triple (sl2H 0) (sl2E 0) (sl2F 0)` inside `YangianSl2`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Chari & Pressley 1990](https://doi.org/10.5169/seals-57909), *Yangians and R-matrices*


### Low-Degree Generator Presentation of $Y(\mathfrak{sl}_2)$

`PaperLib.Algebra.QuantumGroup.Yangian.Sl2LowGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Sl2LowGenerators.lean) · 11 public theorems · 9 definitions · 1,417 lines

Over `ℂ`, we establish the Levendorskii–Guay low-degree generator presentation of the canonical rank-one Yangian `Yangian.YangianSl2`: every higher Drinfeld generator is generated recursively from $\{e_0, f_0, h_0, h_1\}$ via $e_{l+1} = \frac{1}{2}[t, e_l]$, $f_{l+1} = -\frac{1}{2}[t, f_l]$, and $h_r = [e_r, f_0]$ with $t = h_1 - \frac{1}{2} h_0^2$, and any quadruple `(e0, f0, h0, t)` in an associative complex algebra satisfying the finite Levendorskii–Guay relations determines a unique complex algebra homomorphism `Yangian.liftSl2FromLow : YangianSl2 →ₐ[ℂ] B`.

**Main declarations**

- `Yangian.sl2H_eq_sl2E_comm_sl2F`, `Yangian.sl2E_succ_eq`, `Yangian.sl2F_succ_eq`: recursive formulas for $h_r$, $e_{l+1}$, and $f_{l+1}$ in `YangianSl2`.
- `Yangian.adjoin_sl2_lowGenerators`, `Yangian.sl2_hom_ext_lowGenerators`: generation of `YangianSl2` by $\{e_0, f_0, h_0, h_1\}$ and homomorphism extensionality.
- `Yangian.liftSl2FromLow`: universal property from the four low-degree generators `e0`, `f0`, `h0`, and `t = h1 - (1 / 2) • h0 ^ 2`.
- `Yangian.liftSl2FromLow_sl2E_zero`, `Yangian.liftSl2FromLow_sl2F_zero`, `Yangian.liftSl2FromLow_sl2H_zero`, `Yangian.liftSl2FromLow_sl2E_one`, `Yangian.liftSl2FromLow_sl2F_one`, `Yangian.liftSl2FromLow_sl2H_one`: `simp` evaluation formulas on degree-$0$ and degree-$1$ generators.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Levendorskii 1993](https://doi.org/10.1016/0393-0440(93)90084-r), *On generators and defining relations of Yangians*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*


### $h_0$-Weight Spaces and Weight Modules for $Y(\mathfrak{sl}_2)$

`PaperLib.Algebra.QuantumGroup.Yangian.Sl2Weight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Sl2Weight.lean) · 11 public theorems · 4 definitions · 154 lines

This module defines the Cartan $h_0$-weight space decomposition $V_\mu = \{v \in V \mid h_0 \cdot v = \mu v\}$ of a left `YangianSl2`-module `V` (`Yangian.sl2WeightSpace`), weight modules (`Yangian.IsSl2WeightModule`), lowest-weight modules (`Yangian.IsSl2LowestWeightModule`), and the standard raising/lowering/Cartan weight-shift lemmas (`Yangian.sl2H_mem_sl2WeightSpace`, `Yangian.sl2E_mem_sl2WeightSpace`, `Yangian.sl2F_mem_sl2WeightSpace`).

**Main declarations**

- `Yangian.sl2HZeroLinearMap`, `Yangian.sl2WeightSpace`, `Yangian.mem_sl2WeightSpace_iff`, `Yangian.sl2WeightSpace_eq_eigenspace`, `Yangian.sl2WeightSpace_iSupIndep`, `Yangian.sl2WeightSpace_disjoint_of_ne`: $h_0$-weight spaces and linear independence.
- `Yangian.IsSl2WeightModule`, `Yangian.isSl2WeightModule_iff`: direct-sum weight-module predicate $V = \bigoplus_{\mu \in \mathbb{C}} V_\mu$.
- `Yangian.IsSl2LowestWeightModule`, `Yangian.isSl2LowestWeightModule_iff`: lowest-weight $Y(\mathfrak{sl}_2)$-modules.
- `Yangian.sl2H_mem_sl2WeightSpace`, `Yangian.sl2E_mem_sl2WeightSpace`, `Yangian.sl2F_mem_sl2WeightSpace`: action of $h_k$, $e_k$, and $f_k$ on $V_\mu$.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Chari & Pressley 1990](https://doi.org/10.5169/seals-57909), *Yangians and R-matrices*


### Positive-Weight Raising Filtration, All-Mode Coproduct Induction, and Tensor Primitivity

`PaperLib.Algebra.QuantumGroup.Yangian.WeightSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/WeightSpan.lean) · 15 public theorems · 7 definitions · 1,175 lines

This file builds the standard Lean axioms positive-weight filtration and coproduct induction engine for `Yangian A d`:

- raising words `Yangian.posWord` and positive-weight `ℂ`-subspaces `Yangian.posWeightSpan`, closed under multiplication (`Yangian.mul_mem_posWeightSpan`),
- the right non-simple raising tensor subspace `Yangian.nonSimpleRightPosSpan`,
- the induction `Yangian.comul_xPos_sub_mem_nonSimpleRightPosSpan` deducing the coproduct formula for `xPos A d i r` in **all** modes `r : ℕ` modulo `nonSimpleRightPosSpan A d i` solely from the degree-`(0, 1)` formulas on `xPos A d i 0`, `hGen A d i 0`, and `hGen A d i 1`,
- standard Lean axioms tensor-product primitivity `Yangian.isPrimitiveVector_tmul_of_bialgebra` (yielding `weightMul` weights and hence Drinfeld-polynomial multiplicativity),
- the sharpness counterexample (under standard Lean axioms) `Yangian.not_exists_drinfeld_comul_zero_cartan` refuting the existence of Drinfeld's coproduct when `A.IsFiniteCartan` (`A i i = 2`) is omitted, even when `∀ i, d i ≠ 0` and `∀ i j, d i * A i j = d j * A j i` hold.

**Main declarations**

- `Yangian.posWord`, `Yangian.posWeightSpan`, `Yangian.mul_mem_posWeightSpan`: raising generator words and multiplicative `ℕ`-root-cone grading on `subZero A d * Y^+`.
- `Yangian.nonSimpleRightPosSpan`, `Yangian.comul_xPos_sub_mem_nonSimpleRightPosSpan`: right non-simple raising tensor remainder subspace and all-mode raising coproduct formula.
- `Yangian.tensorPairAction_xPos_eq_zero_of_comul`, `Yangian.tensorPairAction_hGen_eq_weightMul_of_comul`, `Yangian.isPrimitiveVector_tmul_of_bialgebra`: standard Lean axioms tensor-product primitivity of pure tensors `v ⊗ w`.
- `Yangian.not_exists_drinfeld_comul_zero_cartan`: sharpness counterexample (under standard Lean axioms) on `A = 0`, `d = 1` via the Weyl-algebra representation on `Polynomial ℂ`.

**Sources**: [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013), *Coproduct for Yangians of affine Kac–Moody algebras*; [Drinfeld 1987](https://openalex.org/W1507828290), *A new realization of Yangians and quantized affine algebras*


