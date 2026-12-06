# Tensor Algebra

Area `PaperLib.LinearAlgebra.TensorAlgebra` of DeepMind's PaperLib: 14 modules, 861 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjugation` | 95 | Functoriality, Word Reversal, Grade Involution, and Antipode of the Tensor Algebra |
| `ExtendedTensor` | 72 | Extended and Coordinate-Free Truncated Tensor Algebras and Projective-Limit Tower |
| `ExtendedTensorTopology` | 61 | Word-Coordinate Duality, Projective Tensor Norms, and Topological Dual of $T((\mathbb{R}^d))$ |
| `FreeNilpotentLie` | 29 | Step-$k$ Free Nilpotent Lie Subalgebra and Polynomial BCH Closure |
| `InnerProduct` | 53 | Frobenius Inner Product Space, Norm Bounds, Smoothness, and Closedness |
| `NilpotentExp` | 64 | Truncation Tail Ideals, Augmentation Nilpotency, and Exponential-Logarithm Calculus |
| `PrimitiveElements` | 25 | Primitive Word Functionals, Friedrichs' Lie Subalgebra, and Shuffle Correspondence |
| `ReeTheorem` | 20 | Dynkin Projection, Friedrichs' Theorem, and Ree's Lie–Group Bijection |
| `Shuffle` | 48 | Word Shuffles, Deconcatenation Convolution, and Multi-Letter Matrix Actions |
| `ShuffleGroup` | 51 | Word Evaluation and Ree's Shuffle-Relation Group |
| `ShuffleProduct` | 87 | Shuffle Product on Truncated and Extended Tensor Algebras |
| `TensorExp` | 71 | Tensor Exponential, Truncated Exponential, and Discrete Signature Product Expansions |
| `TruncatedTensor` | 113 | Truncated Coordinate Tensor Algebras, Word Bases, and Antipode Invertibility |
| `TuckerCongruence` | 72 | Multi-Mode Tucker Matrix-Tensor Congruence and the Universal Truncation Homomorphism |

### Functoriality, Word Reversal, Grade Involution, and Antipode of the Tensor Algebra

`PaperLib.LinearAlgebra.TensorAlgebra.Conjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/Conjugation.lean) · 95 public theorems · 13 definitions · 947 lines

Given a commutative semiring `R` and `R`-modules `M` and `N`, this module develops the functorial algebra homomorphisms and equivalences on `TensorAlgebra R M` together with its canonical word reversal, grade involution, and signed word-reversal antipode, bridging each operation to pure tensor words `TensorAlgebra.tprod` and to `TauCeti`'s homogeneous projections `TensorAlgebra.tensorPowerProjection`:

1. **Functorial `map` and `mapEquiv`**: any `R`-linear map `f : M →ₗ[R] N` lifts via `TensorAlgebra.map f` to an `R`-algebra homomorphism `TensorAlgebra R M →ₐ[R] TensorAlgebra R N` respecting `ι`, `tprod`, identity, composition, `algebraMapInv`, and `tensorPowerProjection`; any `R`-linear equivalence `e : M ≃ₗ[R] N` lifts to `TensorAlgebra.mapEquiv e`.
2. **Unsigned word reversal**: over any commutative semiring `R`, `TensorAlgebra.reverseOp` and `TensorAlgebra.reverseOpEquiv` identify `TensorAlgebra R M` with its opposite algebra `(TensorAlgebra R M)ᵐᵒᵖ`, inducing the involutive `R`-linear antiautomorphism `TensorAlgebra.reverse` (`TensorAlgebra.reverseEquiv`) that reverses generator lists and reindexes `tensorPowerProjection n` by `Fin.revPerm`.
3. **Grade involution**: over any commutative ring `R`, `TensorAlgebra.involute` (`TensorAlgebra.involuteEquiv`) is the involutive `R`-algebra automorphism negating `ι R m`, acting on degree-`n` words and `tensorPowerProjection n` by `(-1 : R) ^ n`, and commuting with `reverse` and `map`.
4. **Signed word-reversal antipode**: over any commutative ring `R`, `TensorAlgebra.antipodeOp`, `TensorAlgebra.antipodeOpEquiv`, `TensorAlgebra.antipode`, and `TensorAlgebra.antipodeEquiv` define the involutive `R`-linear antiautomorphism sending `ι R m` to `-ι R m`, factoring as `reverse ∘ involute = involute ∘ reverse`, and acting on `tensorPowerProjection n` by signed `Fin.revPerm` reindexing.
5. **Concrete nontriviality witnesses**: over `ℤ` on `M = (Fin 2 → ℤ)`, explicit degree-`1` and degree-`2` tensor words witness `reverse x ≠ x`, `involute x ≠ x`, and `antipode x ≠ x`.

**Main declarations**

- `TensorAlgebra.map`, `TensorAlgebra.mapEquiv`: functorial algebra homomorphism and equivalence on tensor algebras, with `TensorAlgebra.tensorPowerProjection_comp_map` and `TensorAlgebra.tensorPowerProjection_map`.
- `TensorAlgebra.reverseOp`, `TensorAlgebra.reverseOpEquiv`, `TensorAlgebra.reverse`, `TensorAlgebra.reverseEquiv`: unsigned word-reversal opposite-algebra isomorphism and linear antiautomorphism, with `TensorAlgebra.reverse_tprod` and `TensorAlgebra.tensorPowerProjection_reverse`.
- `TensorAlgebra.involute`, `TensorAlgebra.involuteEquiv`: grade involution algebra automorphism, with `TensorAlgebra.involute_tprod`, `TensorAlgebra.reverse_involute`, and `TensorAlgebra.tensorPowerProjection_involute`.
- `TensorAlgebra.antipodeOp`, `TensorAlgebra.antipodeOpEquiv`, `TensorAlgebra.antipode`, `TensorAlgebra.antipodeEquiv`: signed word-reversal antipode, with `TensorAlgebra.antipode_eq_reverse_comp_involute`, `TensorAlgebra.antipode_eq_involute_comp_reverse`, `TensorAlgebra.antipode_tprod`, and `TensorAlgebra.tensorPowerProjection_antipode`.
- `TensorAlgebra.exists_reverse_ne_self_int`, `TensorAlgebra.exists_involute_ne_self_int`, `TensorAlgebra.exists_antipode_ne_self_int`: concrete nontriviality witnesses on `TensorAlgebra ℤ (Fin 2 → ℤ)`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*


### Extended and Coordinate-Free Truncated Tensor Algebras and Projective-Limit Tower

`PaperLib.LinearAlgebra.TensorAlgebra.ExtendedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/ExtendedTensor.lean) · 72 public theorems · 17 definitions · 1,152 lines

Flags: 1 formalization caveat

This module constructs the formal extended tensor algebra $T((M)) = \prod_{n=0}^\infty M^{\otimes n}$ (`ExtendedTensorAlgebra R M`) and the coordinate-free $N$-truncated tensor algebra $T^{(N)}(M) = \prod_{n=0}^N M^{\otimes n}$ (`TruncatedTensorAlgebra R M N`), establishes their projective-limit truncation tower, and proves counit-governed geometric-series invertibility:

1. **Extended tensor algebra (`ExtendedTensorAlgebra`)**: formal sequences of homogeneous tensors with coordinatewise module structures, graded Cauchy tensor multiplication via `TensorPower.gMul` and `TensorPower.cast`, diamond-free `Semiring`/`Ring`/`Algebra R` instances, the counit homomorphism `counitAlgHom`, the level-$1$ projection `levelOneLinearMap`, and explicit counit-$1$ inverse recursion `invOfCounitOne` (`isUnit_iff_isUnit_counit`).
2. **Coordinate-free $N$-truncated tensor algebra and projective-limit tower (`TruncatedTensorAlgebra`, `truncateAlgHom`, `truncateLE`)**: graded Cauchy algebra structure on finite tensor arrays `(a^{(0)}, …, a^{(N)})`, counit and level-$1$ projections, counit invertibility, compatible truncation homomorphisms $\pi_N : T((M)) \to T^{(N)}(M)$ and $\pi_{M',N} : T^{(N)}(M) \to T^{(M')}(M)$ ($M' \le N$), and projective-limit extensionality (`ext_iff_forall_truncateAlgHom`, `eq_one_iff_forall_truncateAlgHom_ge_one`).

**Main declarations**

- `ExtendedTensorAlgebra`, `ExtendedTensorAlgebra.counitLinearMap`, `ExtendedTensorAlgebra.counitAlgHom`, `ExtendedTensorAlgebra.levelOneLinearMap`, `ExtendedTensorAlgebra.invOfCounitOne`, `ExtendedTensorAlgebra.unitOfCounitOne`, `ExtendedTensorAlgebra.isUnit_iff_isUnit_counit`.
- `TruncatedTensorAlgebra`, `TruncatedTensorAlgebra.zeroPad`, `TruncatedTensorAlgebra.counitAlgHom`, `TruncatedTensorAlgebra.levelOneLinearMap`, `TruncatedTensorAlgebra.invOfCounitOne`, `TruncatedTensorAlgebra.unitOfCounitOne`, `TruncatedTensorAlgebra.isUnit_iff_isUnit_counit`.
- `ExtendedTensorAlgebra.truncateAlgHom`, `TruncatedTensorAlgebra.truncateLE`, `ExtendedTensorAlgebra.truncateLE_comp_truncateAlgHom`, `ExtendedTensorAlgebra.ext_iff_forall_truncateAlgHom`, `ExtendedTensorAlgebra.eq_one_iff_forall_truncateAlgHom_ge_one`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*


### Word-Coordinate Duality, Projective Tensor Norms, and Topological Dual of $T((\mathbb{R}^d))$

`PaperLib.LinearAlgebra.TensorAlgebra.ExtendedTensorTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/ExtendedTensorTopology.lean) · 61 public theorems · 16 definitions · 1,312 lines

This module develops basis-induced word coordinates, deconcatenation convolution, coordinate comparison with `TruncatedTensor R ι N`, the finite-word dual submodule $T(M^*)$, separated projective tensor norms on $(\mathbb{R}^d)^{\otimes n}$, locally convex metrizable topological algebra structures on $T((\mathbb{R}^d))$ and $T^{(N)}(\mathbb{R}^d)$, and the continuous linear dual characterization of $T((\mathbb{R}^d))$:

1. **Word basis tensors, word-coordinate functionals, and finite-word dual (`wordBasisTensor`, `wordCoordLinearMap`, `ofWordFun`, `algEquivTruncatedTensor`, `wordDualSubmodule`)**: for any `b : Module.Basis ι R M`, word basis tensors and `R`-linear word coordinates satisfying deconcatenation convolution `wordCoordLinearMap b w (a * c) = List.wordConv ...`; closure of `wordDualSubmodule b` under left-multiplication pullback; and for finite `ι`, series synthesis `ofWordFun`, point separation, and the algebra isomorphism `TruncatedTensorAlgebra R M N ≃ₐ[R] TruncatedTensor R ι N`.
2. **Separated projective tensor norms and locally convex metrizable topology**: `ExtendedTensorAlgebra.instNormedAddCommGroupTensorPowerEuclidean` upgrades `PiTensorProduct.projectiveSeminorm` on `⨂[ℝ]^n (EuclideanSpace ℝ (Fin d))` to a separated `NormedAddCommGroup` with submultiplicative graded tensor concatenation (`TensorPower.norm_gMul_le`); `ExtendedTensorAlgebra` and `TruncatedTensorAlgebra` carry diamond-free product topologies, uniformities, locally convex structures, topological ring instances, countable-product / supremum metrics, and the continuous linear coordinate equivalence `TruncatedTensorAlgebra.continuousLinearEquivWordIndex`.
3. **Continuous linear dual characterization and concrete benchmarks**: `continuous_iff_mem_wordDualSubmodule` proves that an $\mathbb{R}$-linear functional on $T((\mathbb{R}^d))$ is continuous for the product topology if and only if it belongs to `wordDualSubmodule (EuclideanSpace.stdBasis d)`; concrete benchmark theorems establish non-commutativity of $T((\mathbb{R}^2))$ and non-invertibility at vanishing counit.

**Main declarations**

- `ExtendedTensorAlgebra.wordBasisTensor`, `ExtendedTensorAlgebra.wordCoordLinearMap`, `TruncatedTensorAlgebra.wordCoordLinearMap`, `ExtendedTensorAlgebra.wordDualSubmodule`, `ExtendedTensorAlgebra.comp_mulLeft_mem_wordDualSubmodule`, `ExtendedTensorAlgebra.ofWordFun`, `ExtendedTensorAlgebra.wordCoordLinearEquiv`, `ExtendedTensorAlgebra.ext_wordCoord_iff`, `ExtendedTensorAlgebra.eq_of_forall_mem_wordDualSubmodule`, `TruncatedTensorAlgebra.algEquivTruncatedTensor`.
- `EuclideanSpace.stdBasis`, `ExtendedTensorAlgebra.instNormedAddCommGroupTensorPowerEuclidean`, `TensorPower.norm_gMul_le`, `TensorPower.continuous_gMul`, `ExtendedTensorAlgebra.instTopologicalSpace`, `ExtendedTensorAlgebra.instUniformSpace`, `ExtendedTensorAlgebra.instLocallyConvexSpaceEuclidean`, `ExtendedTensorAlgebra.instIsTopologicalRingEuclidean`, `ExtendedTensorAlgebra.instMetricSpaceEuclidean`, `TruncatedTensorAlgebra.instTopologicalSpace`, `TruncatedTensorAlgebra.instUniformSpace`, `TruncatedTensorAlgebra.instLocallyConvexSpaceEuclidean`, `TruncatedTensorAlgebra.instIsTopologicalRingEuclidean`, `TruncatedTensorAlgebra.instMetricSpaceEuclidean`, `TruncatedTensorAlgebra.continuousLinearEquivWordIndex`.
- `ExtendedTensorAlgebra.continuous_truncateAlgHom`, `TruncatedTensorAlgebra.continuous_truncateLE`, `ExtendedTensorAlgebra.continuous_counitAlgHom`, `ExtendedTensorAlgebra.continuous_levelOneLinearMap`, `ExtendedTensorAlgebra.continuous_invOfCounitOne`, `TruncatedTensorAlgebra.continuous_invOfCounitOne`, `ExtendedTensorAlgebra.continuous_wordCoordLinearMap`, `ExtendedTensorAlgebra.continuous_ofWordFun`, `ExtendedTensorAlgebra.continuous_iff_mem_wordDualSubmodule`, `ExtendedTensorAlgebra.not_comm_euclidean_two`, `ExtendedTensorAlgebra.not_isUnit_of_counitAlgHom_eq_zero`, `TruncatedTensorAlgebra.not_isUnit_of_counitAlgHom_eq_zero`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Step-$k$ Free Nilpotent Lie Subalgebra and Polynomial BCH Closure

`PaperLib.LinearAlgebra.TensorAlgebra.FreeNilpotentLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/FreeNilpotentLie.lean) · 29 public theorems · 3 definitions · 914 lines

This module defines the step-$k$ free nilpotent Lie subalgebra `TruncatedTensor.freeNilpotentLie R ι k` inside the truncated coordinate tensor algebra `TruncatedTensor R ι k` and proves its structural, functorial, and Baker–Campbell–Hausdorff closure properties:

1. **Step-$k$ free nilpotent Lie subalgebra (`TruncatedTensor.freeNilpotentLie`)**: the $R$-Lie subalgebra of `TruncatedTensor R ι k` generated by the level-`1` coordinate inclusions `Set.range (inclLinearMap R ι k)` over a commutative ring `R`, contained in `augIdeal R ι k`, with lower central series terminating at stage `k` (`LieRing.IsNilpotent`), signed word-reversal antisymmetry `X.antipode = -X`, and preservation under `mapRingHom` and `tuckerCongr`.
2. **Polynomial Duhamel identity and Baker–Campbell–Hausdorff closure**: working directly in the noncommutative polynomial ring `(TruncatedTensor R ι k)[X]` over `[CommRing R] [Algebra ℚ R]`, we establish the finite polynomial Duhamel derivative identity for `IsNilpotent.exp Z` and deduce BCH closure `IsNilpotent.log (IsNilpotent.exp X * IsNilpotent.exp Y) ∈ L` for every commutator-closed `ℚ`-submodule `L` inside `augIdeal R ι k`, and in particular for `freeNilpotentLie R ι k`, along with the BCH group laws.

**Main declarations**

- `TruncatedTensor.freeNilpotentLie`, `TruncatedTensor.inclLinearMap_mem_freeNilpotentLie`, `TruncatedTensor.freeNilpotentLie_le`, `TruncatedTensor.freeNilpotentLie_induction`, `TruncatedTensor.mem_augIdeal_of_mem_freeNilpotentLie`, `TruncatedTensor.freeNilpotentLie_le_augIdeal`, `TruncatedTensor.lowerCentralSeries_mem_truncTailIdeal`, `TruncatedTensor.lowerCentralSeries_freeNilpotentLie_eq_bot`, `TruncatedTensor.instIsNilpotentFreeNilpotentLie`, `TruncatedTensor.nilpotencyLength_freeNilpotentLie_le`, `TruncatedTensor.freeNilpotentLie_zero_level`, `TruncatedTensor.antipode_eq_neg_of_mem_freeNilpotentLie`, `TruncatedTensor.mapRingHom_mem_freeNilpotentLie`, `TruncatedTensor.tuckerCongr_mem_freeNilpotentLie`, `TruncatedTensor.tuckerCongrLieHom`.
- `TruncatedTensor.log_exp_mul_exp_mem_of_commutator_closed`, `TruncatedTensor.log_exp_mul_exp_mem_freeNilpotentLie`, `TruncatedTensor.exp_log_exp_mul_exp`, `TruncatedTensor.log_exp_mul_exp_assoc`, `TruncatedTensor.log_exp_zero_mul_exp`, `TruncatedTensor.log_exp_mul_exp_zero`, `TruncatedTensor.log_exp_neg_mul_exp`, `TruncatedTensor.log_exp_mul_exp_neg`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Chen 1957](https://doi.org/10.2307/1969671), *Integration of Paths, Geometric Invariants and a Generalized Baker-Hausdorff Formula*


### Frobenius Inner Product Space, Norm Bounds, Smoothness, and Closedness

`PaperLib.LinearAlgebra.TensorAlgebra.InnerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/InnerProduct.lean) · 53 public theorems · 8 definitions · 805 lines

This module equips `TruncatedTensor ℝ ι k` over a finite alphabet `ι` with its canonical Frobenius inner product and Hilbert space structure, establishes sharp generator norm identities and algebraic product bounds, bundles truncated multiplication as a continuous bilinear operator, and proves smoothness and closedness properties for polynomial exponentials, logarithms, and Ree's shuffle-relation locus:

1. **Diamond-free Frobenius inner product space (`frobCore`, `instNormedAddCommGroup`, `instInnerProductSpace`)**: equips `TruncatedTensor ℝ ι k` (`[Fintype ι]`) with the coordinate $L^2$ inner product `⟪X, Y⟫_ℝ = ∑ w : WordIndex ι k, Y.coeff w.1 w.2 * X.coeff w.1 w.2`, inheriting `CompleteSpace` cleanly via `FiniteDimensional.complete`, coordinatewise norm bounds, `‖(1 : TruncatedTensor ℝ ι k)‖ = 1`, the linear isometry equivalence `coeffLinearIsometryEquiv` onto `EuclideanSpace ℝ (WordIndex ι k)`, and the continuous level-1 vector inclusion `inclEuclideanCLM` (an isometry when `1 ≤ k`).
2. **Level-1 generator norm identities and product bounds**: proves the exact norm-square identity `norm_sq_mul_inclLinearMap` for `X * inclLinearMap ℝ ι k v`, the operator bounds `norm_mul_inclEuclideanCLM_le` and `norm_mul_inclSingle_le`, the Cauchy–Schwarz product bound `norm_mul_le`, the continuous bilinear multiplication operator `mulCLM` (with `leftMulCLM` and `rightMulCLM`), `contDiff_mul : ContDiff ℝ ⊤ ...`, and `ContinuousMul (TruncatedTensor ℝ ι k)`.
3. **Polynomial exp/log extensions, continuity, and closedness**: defines the global polynomial maps `expPoly` and `logPoly` agreeing with `IsNilpotent.exp` on `augIdeal ℝ ι k` and `IsNilpotent.log` on `{ S | S.levelZero = 1 }`, proves smoothness (`contDiff_expPoly`, `contDiff_logPoly`) and `ContinuousOn` for `IsNilpotent.exp` and `IsNilpotent.log`, and establishes closedness of `augIdeal`, `{ S | S.levelZero = 1 }`, Ree's shuffle-relation locus `{ S | S.HasShuffleRelations }`, and `IsNilpotent.exp '' (L : Set _)` for any subspace `L ≤ (augIdeal ℝ ι k).restrictScalars ℝ`.

**Main declarations**

- `TruncatedTensor.frobCore`, `TruncatedTensor.instNormedAddCommGroup`, `TruncatedTensor.instInnerProductSpace`, `TruncatedTensor.completeSpace`, `TruncatedTensor.inner_eq_sum`, `TruncatedTensor.norm_sq_eq_sum`, `TruncatedTensor.norm_eq_sqrt_sum`, `TruncatedTensor.abs_coeff_le_norm`, `TruncatedTensor.coeff_sq_le_norm_sq`, `TruncatedTensor.norm_one_eq_one`, `TruncatedTensor.coeffLinearIsometryEquiv`, `TruncatedTensor.inclEuclideanCLM`, `TruncatedTensor.norm_inclEuclideanCLM_eq`, `TruncatedTensor.opNorm_inclEuclideanCLM_le`, `TruncatedTensor.isometry_inclEuclideanCLM`.
- `TruncatedTensor.norm_sq_mul_inclLinearMap`, `TruncatedTensor.norm_mul_inclEuclideanCLM_le`, `TruncatedTensor.norm_mul_inclSingle_le`, `TruncatedTensor.norm_mul_le`, `TruncatedTensor.mulCLM`, `TruncatedTensor.leftMulCLM`, `TruncatedTensor.rightMulCLM`, `TruncatedTensor.contDiff_mul`, `TruncatedTensor.instContinuousMul`, `TruncatedTensor.continuous_mul`.
- `TruncatedTensor.expPoly`, `TruncatedTensor.logPoly`, `TruncatedTensor.expPoly_eq_exp_of_mem_augIdeal`, `TruncatedTensor.logPoly_eq_log_of_levelZero_eq_one`, `TruncatedTensor.contDiff_expPoly`, `TruncatedTensor.contDiff_logPoly`, `TruncatedTensor.continuousOn_exp_augIdeal`, `TruncatedTensor.continuousOn_log_levelZero_eq_one`, `TruncatedTensor.isClosed_augIdeal`, `TruncatedTensor.isClosed_levelZero_eq_one`, `TruncatedTensor.isClosed_hasShuffleRelations`, `TruncatedTensor.mem_exp_image_iff_of_le_augIdeal`, `TruncatedTensor.isClosed_exp_image_of_le_augIdeal`, `TruncatedTensor.isClosed_exp_augIdeal`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Truncation Tail Ideals, Augmentation Nilpotency, and Exponential-Logarithm Calculus

`PaperLib.LinearAlgebra.TensorAlgebra.NilpotentExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/NilpotentExp.lean) · 64 public theorems · 4 definitions · 888 lines

This module develops the nilpotent ideal filtration, finite exponential and logarithm calculus, degree-1 exponential shuffle relations, and Baker–Campbell–Hausdorff (BCH) truncation congruences on `TruncatedTensor R ι k` for an arbitrary alphabet `ι`:

1. **Truncation tail two-sided ideals (`TruncatedTensor.truncTailIdeal`)**: descending chain of two-sided ideals cutting out coordinates below level `m`, with monotonicity, vanishing above `k`, submultiplicativity `truncTailIdeal R ι k r * truncTailIdeal R ι k s ≤ truncTailIdeal R ι k (r + s)`, and commutator containment.
2. **Augmentation ideal and nilpotency (`TruncatedTensor.augIdeal`)**: the stage-`1` ideal `augIdeal R ι k = truncTailIdeal R ι k 1` characterized by `X.levelZero = 0` (containing `TruncatedTensor.inclLinearMap R ι k v`), together with uniform nilpotency `X ^ (k + 1) = 0` on `augIdeal R ι k` and `(S - 1) ^ (k + 1) = 0` whenever `S.levelZero = 1`.
3. **Finite exponential and logarithm calculus**: explicit `Finset.range (k + 1)` formulas for `IsNilpotent.exp` and `IsNilpotent.log` without any global `Algebra ℚ (TruncatedTensor R ι k)` diamond, level-`0` augmentation laws, mutual inversion (`log_exp_of_mem_augIdeal`, `exp_log_of_levelZero_eq_one`), inverse laws, and naturality with respect to `antipode`, `mapRingHom`, and `tuckerCongr`.
4. **Degree-1 exponentials and shuffle relations**: exact coordinate formulas for `(inclLinearMap R ι k v) ^ m` and `IsNilpotent.exp (inclLinearMap R ι k v)`, and proof that `IsNilpotent.exp (inclLinearMap R ι k v)` satisfies Ree's shuffle relations (`hasShuffleRelations_exp_inclLinearMap`).
5. **BCH and truncation-ideal congruences**: congruence of `IsNilpotent.exp` modulo `truncTailIdeal R ι k m`, first-order multiplicativity modulo `truncTailIdeal R ι k (r + s)`, and the group-commutator BCH congruence `exp X * exp Y * exp (-X) * exp (-Y) ≡ 1 + (X * Y - Y * X)` modulo `truncTailIdeal R ι k (r + s + 1)`.
6. **Concrete rational witnesses in `TruncatedTensor ℚ (Fin 2) 2`**: rational pushforward `reeWitnessRat` of `reeWitness` with `IsNilpotent.log reeWitnessRat ∈ augIdeal ℚ (Fin 2) 2` and nonzero level-`2` Lévy area `2`, separated from all symmetric degree-`1` exponentials `IsNilpotent.exp (inclLinearMap ℚ (Fin 2) 2 v)`.

**Main declarations**

- `TruncatedTensor.truncTailIdeal`, `TruncatedTensor.instIsTwoSidedTruncTailIdeal`, `TruncatedTensor.mem_truncTailIdeal_iff`, `TruncatedTensor.truncTailIdeal_zero`, `TruncatedTensor.truncTailIdeal_mono`, `TruncatedTensor.truncTailIdeal_eq_bot_of_lt`, `TruncatedTensor.mul_mem_truncTailIdeal`, `TruncatedTensor.commutator_mem_truncTailIdeal`.
- `TruncatedTensor.augIdeal`, `TruncatedTensor.instIsTwoSidedAugIdeal`, `TruncatedTensor.mem_augIdeal_iff`, `TruncatedTensor.inclLinearMap_mem_augIdeal`, `TruncatedTensor.pow_mem_truncTailIdeal_of_mem_augIdeal`, `TruncatedTensor.pow_succ_eq_zero_of_mem_augIdeal`, `TruncatedTensor.isNilpotent_of_mem_augIdeal`, `TruncatedTensor.sub_one_mem_augIdeal_of_levelZero_eq_one`, `TruncatedTensor.pow_succ_sub_one_eq_zero_of_levelZero_eq_one`, `TruncatedTensor.isNilpotent_sub_one_of_levelZero_eq_one`.
- `TruncatedTensor.exp_eq_sum_range`, `TruncatedTensor.log_eq_sum_range`, `TruncatedTensor.levelZero_exp`, `TruncatedTensor.exp_sub_one_mem_augIdeal`, `TruncatedTensor.levelZero_log`, `TruncatedTensor.log_mem_augIdeal`, `TruncatedTensor.log_exp_of_mem_augIdeal`, `TruncatedTensor.exp_log_of_levelZero_eq_one`, `TruncatedTensor.exp_neg_mul_exp`, `TruncatedTensor.exp_mul_exp_neg`, `TruncatedTensor.exp_antipode`, `TruncatedTensor.log_antipode`, `TruncatedTensor.mapRingHom_exp`, `TruncatedTensor.mapRingHom_log`, `TruncatedTensor.tuckerCongr_exp`, `TruncatedTensor.tuckerCongr_log`.
- `TruncatedTensor.coeff_pow_inclLinearMap`, `TruncatedTensor.coeff_exp_inclLinearMap`, `TruncatedTensor.hasShuffleRelations_exp_inclLinearMap`.
- `TruncatedTensor.exp_sub_exp_mem_truncTailIdeal`, `TruncatedTensor.exp_mul_exp_sub_exp_add_mem_truncTailIdeal`, `TruncatedTensor.exp_commutator_mem_truncTailIdeal`.
- `TruncatedTensor.reeWitnessRat`, `TruncatedTensor.log_reeWitnessRat_mem_augIdeal`, `TruncatedTensor.exp_log_reeWitnessRat`, `TruncatedTensor.log_reeWitnessRat_levyArea_eq_two`, `TruncatedTensor.reeWitnessRat_ne_exp_inclLinearMap`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*


### Primitive Word Functionals, Friedrichs' Lie Subalgebra, and Shuffle Correspondence

`PaperLib.LinearAlgebra.TensorAlgebra.PrimitiveElements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/PrimitiveElements.lean) · 25 public theorems · 4 definitions · 943 lines

This module develops Friedrichs' shuffle-annihilation characterization of primitive elements in `TruncatedTensor R ι k` and proves the exponential–logarithm shuffle correspondence over an arbitrary alphabet `ι`:

1. **Primitive tensors and Friedrichs' Lie subalgebra (`TruncatedTensor.IsPrimitive`, `TruncatedTensor.primitiveLieSubalgebra`)**: elements of `augIdeal R ι k` satisfying `List.shufSum X.evalWord u v = 0` for all non-empty words `u, v : List ι` with `u.length + v.length ≤ k`, closed under Lie brackets, containing `freeNilpotentLie R ι k`, antisymmetric under `TruncatedTensor.antipode` (`X.antipode = -X`), and stable under `mapRingHom` and `tuckerCongr`.
2. **Exponential–logarithm shuffle correspondence for arbitrary alphabets**: over any commutative `ℚ`-algebra `R` and arbitrary `ι`, `IsNilpotent.exp X` satisfies Ree's shuffle relations if and only if `X` is primitive (`hasShuffleRelations_exp_iff_isPrimitive`); consequently, `IsNilpotent.log S` is primitive whenever `S.HasShuffleRelations`, and every element of `freeNilpotentLie R ι k` exponentiates into `shuffleUnitsSubgroup R ι k`.

**Main declarations**

- `TruncatedTensor.IsPrimitive`, `TruncatedTensor.isPrimitive_def`, `TruncatedTensor.IsPrimitive.mem_augIdeal`, `TruncatedTensor.isPrimitive_zero`, `TruncatedTensor.IsPrimitive.add`, `TruncatedTensor.IsPrimitive.smul`, `TruncatedTensor.IsPrimitive.neg`, `TruncatedTensor.IsPrimitive.sub`, `TruncatedTensor.isPrimitive_inclLinearMap`, `TruncatedTensor.IsPrimitive.lie`.
- `TruncatedTensor.primitiveLieSubalgebra`, `TruncatedTensor.primitiveLieSubalgebra_def`, `TruncatedTensor.mem_primitiveLieSubalgebra_iff`, `TruncatedTensor.freeNilpotentLie_le_primitiveLieSubalgebra`, `TruncatedTensor.isPrimitive_of_mem_freeNilpotentLie`.
- `TruncatedTensor.IsPrimitive.antipode_eq_neg`, `TruncatedTensor.IsPrimitive.mapRingHom`, `TruncatedTensor.IsPrimitive.tuckerCongr`.
- `TruncatedTensor.hasShuffleRelations_exp_of_isPrimitive`, `TruncatedTensor.isPrimitive_of_hasShuffleRelations_exp`, `TruncatedTensor.hasShuffleRelations_exp_iff_isPrimitive`, `TruncatedTensor.isPrimitive_log_of_hasShuffleRelations`, `TruncatedTensor.hasShuffleRelations_iff_isPrimitive_log`, `TruncatedTensor.hasShuffleRelations_exp_of_mem_freeNilpotentLie`, `TruncatedTensor.exp_mem_shuffleSubmonoid_of_mem_freeNilpotentLie`, `TruncatedTensor.exp_mem_shuffleUnitsSubgroup_of_mem_freeNilpotentLie`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friedrichs 1953](https://doi.org/10.1002/cpa.3160060101), *Mathematical aspects of the quantum theory of fields. Part V. Fields modified by linear homogeneous forces*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*


### Dynkin Projection, Friedrichs' Theorem, and Ree's Lie–Group Bijection

`PaperLib.LinearAlgebra.TensorAlgebra.ReeTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/ReeTheorem.lean) · 20 public theorems · 9 definitions · 905 lines

This module completes the finite-alphabet Lie–group correspondence on `TruncatedTensor R ι k`:

1. **Dynkin bracketing projection and shuffle–unshuffle duality**: constructs the iterated left-to-right Lie bracketing of the level-`1` coordinate basis and proves via word unshuffle–shuffle duality that the Dynkin operator acts as multiplication by `m` on level-`m` primitive tensors.
2. **Friedrichs' theorem for finite alphabets (`mem_freeNilpotentLie_of_isPrimitive`, `freeNilpotentLie_eq_primitiveLieSubalgebra`)**: over any commutative `ℚ`-algebra `R` and finite alphabet `ι`, `freeNilpotentLie R ι k = primitiveLieSubalgebra R ι k`.
3. **Ree's exponential–logarithm Lie–group bijection (`freeNilpotentLieExpEquiv`, `freeNilpotentLieExpSubmonoidEquiv`)**: establishes the canonical bijections `freeNilpotentLie R ι k ≃ shuffleUnitsSubgroup R ι k` and `freeNilpotentLie R ι k ≃ shuffleSubmonoid R ι k`, together with identity, inversion, BCH multiplication, and Tucker equivariance.
4. **Concrete rational witnesses on `Fin 2`**: proves `IsNilpotent.log reeWitnessRat ∈ freeNilpotentLie ℚ (Fin 2) 2`, strict containment beyond level `1`, non-abelianness `⁅inclLinearMap e₀, inclLinearMap e₁⁆ ≠ 0`, and nontrivial BCH deviation from addition.

**Main declarations**

- `TruncatedTensor.mem_freeNilpotentLie_of_isPrimitive`, `TruncatedTensor.mem_freeNilpotentLie_iff_isPrimitive`, `TruncatedTensor.freeNilpotentLie_eq_primitiveLieSubalgebra`, `TruncatedTensor.hasShuffleRelations_exp_iff_mem_freeNilpotentLie`, `TruncatedTensor.log_mem_freeNilpotentLie_iff_hasShuffleRelations`, `TruncatedTensor.log_mem_freeNilpotentLie_of_mem_shuffleUnitsSubgroup`.
- `TruncatedTensor.freeNilpotentLieExpEquiv`, `TruncatedTensor.freeNilpotentLieExpEquiv_def`, `TruncatedTensor.freeNilpotentLieExpEquiv_apply_coe`, `TruncatedTensor.freeNilpotentLieExpEquiv_symm_apply_coe`, `TruncatedTensor.freeNilpotentLieExpEquiv_zero`, `TruncatedTensor.freeNilpotentLieExpEquiv_neg`, `TruncatedTensor.freeNilpotentLieExpEquiv_symm_mul`, `TruncatedTensor.tuckerCongr_freeNilpotentLieExpEquiv`.
- `TruncatedTensor.freeNilpotentLieExpSubmonoidEquiv`, `TruncatedTensor.freeNilpotentLieExpSubmonoidEquiv_def`, `TruncatedTensor.freeNilpotentLieExpSubmonoidEquiv_apply_coe`, `TruncatedTensor.freeNilpotentLieExpSubmonoidEquiv_symm_apply_coe`.
- `TruncatedTensor.log_reeWitnessRat_mem_freeNilpotentLie`, `TruncatedTensor.log_reeWitnessRat_not_mem_range_inclLinearMap`, `TruncatedTensor.commutator_inclLinearMap_ne_zero`, `TruncatedTensor.bch_witness_mem_freeNilpotentLie_and_ne_add`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*; [Friedrichs 1953](https://doi.org/10.1002/cpa.3160060101), *Mathematical aspects of the quantum theory of fields. Part V. Fields modified by linear homogeneous forces*


### Word Shuffles, Deconcatenation Convolution, and Multi-Letter Matrix Actions

`PaperLib.LinearAlgebra.TensorAlgebra.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/Shuffle.lean) · 48 public theorems · 7 definitions · 695 lines

This module develops the combinatorics and linear-algebraic duality of finite words (`List α`), their shuffle product, their prefix-suffix deconcatenation coproduct, and the multi-letter linear action of matrices on word functionals:

1. **Word shuffles and deconcatenation splittings (`namespace List`)**: recursive definition of the word shuffle product `List.shuffleWords` and prefix-suffix splitting list `List.wordSplits`, length homogeneity, non-emptiness, permutation commutativity, right-append permutation recursion, concatenation recovery, and `Fin`-indexed splitting summation.
2. **Shuffle sums, deconcatenation convolution, Hopf compatibility, and antipode telescoping (`namespace List`)**: evaluation of word functionals along shuffles (`List.shufSum`) over commutative additive monoids, additivity and additive-homomorphism naturality, right-append and word-reversal laws, deconcatenation convolution (`List.wordConv`), the Hopf compatibility identity `List.shufSum_wordConv_eq` relating `List.shufSum` and `List.wordConv` via `List.shufConvDoubleSum`, and the signed antipode cancellation sum `List.rightAntipodeSum` with its telescoping closed form `List.rightAntipodeSum_append_singleton`.
3. **Multi-letter matrix action on word functionals (`namespace Matrix`)**: recursive multi-letter action `Matrix.mapWordFun` of a matrix `A : Matrix ι κ R` on word functionals `List κ → R`, identity and multiplication functoriality (`Matrix.mapWordFun_one`, `Matrix.mapWordFun_mul`), and shuffle intertwining (`Matrix.shufSum_mapWordFun`).
4. **Concrete non-vacuity witness**: explicit evaluation of `List.shuffleWords [0] [1]` on `Fin 2` and a nontrivial `ℤ`-valued word functional with nonzero shuffle sum.

**Main declarations**

- `List.shuffleWords`, `List.length_mem_shuffleWords`, `List.shuffleWords_ne_nil`, `List.shuffleWords_perm_comm`, `List.shuffleWords_append_singleton_perm`.
- `List.wordSplits`, `List.append_eq_of_mem_wordSplits`, `List.sum_map_wordSplits`.
- `List.shufSum`, `List.shufSum_comm`, `List.map_shufSum`, `List.shufSum_smul`, `List.shufSum_append_singleton`, `List.shufSum_reverse`.
- `List.wordConv`, `List.shufConvDoubleSum`, `List.shufSum_wordConv_eq`.
- `List.rightAntipodeSum`, `List.rightAntipodeSum_append_singleton`.
- `Matrix.mapWordFun`, `Matrix.mapWordFun_one`, `Matrix.mapWordFun_mul`, `Matrix.shufSum_mapWordFun`.
- `List.shuffleWords_fin_two_zero_one`, `List.shufSum_fin_two_indicator_ne_zero`, `List.exists_shufSum_fin_two_int_ne_zero`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*


### Word Evaluation and Ree's Shuffle-Relation Group

`PaperLib.LinearAlgebra.TensorAlgebra.ShuffleGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/ShuffleGroup.lean) · 51 public theorems · 7 definitions · 773 lines

This module connects fixed-level coordinate tensors (`LevelTensor`) and the $k$-truncated coordinate tensor algebra (`TruncatedTensor R ι k`) to the word-functional algebra on `List ι` (`List.shufSum`, `List.wordConv`, `List.rightAntipodeSum`, `Matrix.mapWordFun`), isolates Ree's shuffle-relation locus `TruncatedTensor.HasShuffleRelations`, proves multiplicative and Tucker-congruence closure, and proves Ree's antipode-invertibility theorem cutting out the step-$k$ shuffle-relation unit subgroup `TruncatedTensor.shuffleUnitsSubgroup`:

1. **Fixed-level and truncated word evaluation (`LevelTensor.evalWord`, `TruncatedTensor.evalWord`)**: evaluation of coordinate tensors on finite words `w : List ι`, inverse tuple-word bridges with `List.ofFn`, scalar augmentation at `[]`, functorial ring pushforward naturality, deconcatenation convolution compatibility `(S * T).evalWord w = List.wordConv S.evalWord T.evalWord w` (`w.length ≤ k`), signed word-reversal antipode compatibility `S.antipode.evalWord w = (-1) ^ w.length * S.evalWord w.reverse` (`w.length ≤ k`), and multi-mode Tucker congruence intertwining `(tuckerCongr A S).evalWord w = A.mapWordFun S.evalWord w`.
2. **Ree's shuffle-relation locus and explicit non-abelian integer witness (`TruncatedTensor.HasShuffleRelations`, `TruncatedTensor.reeWitness`)**: shuffle-relation characterization on `Fin`-tuples and on `List ι`, membership of `1`, exclusion of `0` over nontrivial semirings, and an explicit non-identity element in `TruncatedTensor ℤ (Fin 2) 2` with non-vanishing antisymmetric Lévy area `2`.
3. **Functorial pushforward, Tucker invariance, and multiplicative submonoid (`TruncatedTensor.shuffleSubmonoid`)**: pushforward along `R →+* R'`, binary and iterated-product closure over commutative semirings via `List.shufSum_wordConv_eq`, multi-mode Tucker congruence invariance via `Matrix.shufSum_mapWordFun`, and the bundled multiplicative submonoid.
4. **Antipode closure, Ree's theorem, and unit subgroup (`TruncatedTensor.shuffleUnitsSubgroup`)**: closure under `TruncatedTensor.antipode`, Ree's theorem `HasShuffleRelations.isAntipodeInvertible` (`S * S.antipode = 1` and `S.antipode * S = 1`) via `List.rightAntipodeSum_append_singleton`, and the bundled unit subgroup with explicit antipode inverse law.

**Main declarations**

- `LevelTensor.evalWord`, `LevelTensor.evalWord_tuckerCongr`: fixed-level word evaluation `List ι → R` of a coordinate `j`-tensor and its intertwining with `LevelTensor.tuckerCongr`.
- `TruncatedTensor.evalWord`, `TruncatedTensor.evalWord_tuckerCongr`: truncated word evaluation `List ι → R` of `TruncatedTensor R ι k` and its intertwining with `TruncatedTensor.tuckerCongr`.
- `TruncatedTensor.HasShuffleRelations`, `TruncatedTensor.hasShuffleRelations_iff_evalWord`: Ree's shuffle-relation predicate and word-evaluation criterion.
- `TruncatedTensor.reeWitness`, `TruncatedTensor.hasShuffleRelations_reeWitness`, `TruncatedTensor.reeWitness_levyArea_eq_two`: explicit non-abelian integer witness in step `2`.
- `TruncatedTensor.HasShuffleRelations.mapRingHom`, `TruncatedTensor.HasShuffleRelations.mul`, `TruncatedTensor.hasShuffleRelations_iteratedMul`, `TruncatedTensor.HasShuffleRelations.tuckerCongr`, `TruncatedTensor.shuffleSubmonoid`: functorial pushforward, Tucker invariance, and multiplicative submonoid structure.
- `TruncatedTensor.HasShuffleRelations.antipode`, `TruncatedTensor.HasShuffleRelations.isAntipodeInvertible`, `TruncatedTensor.shuffleUnitsSubgroup`, `TruncatedTensor.HasShuffleRelations.toShuffleUnits`: Ree's antipode-invertibility theorem and unit subgroup structure.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*; [Chen 1957](https://doi.org/10.2307/1969671), *Integration of Paths, Geometric Invariants and a Generalized Baker-Hausdorff Formula*


### Shuffle Product on Truncated and Extended Tensor Algebras

`PaperLib.LinearAlgebra.TensorAlgebra.ShuffleProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/ShuffleProduct.lean) · 87 public theorems · 10 definitions · 1,138 lines

This module lifts the noncommutative word-series shuffle product `⧢` to the coordinate truncated tensor algebra `TruncatedTensor R ι k`, the coordinate-free truncated tensor algebra `TruncatedTensorAlgebra R M N`, and the extended formal tensor algebra `ExtendedTensorAlgebra R M`, and establishes its algebraic laws, truncation compatibility, and factorial power law on degree-`1` elements:

1. **Word-series bridge and shuffle product on `TruncatedTensor` (`TruncatedTensor.toWordSeries`, `TruncatedTensor.fromWordSeries`, `TruncatedTensor.shuffleMul`, `TruncatedTensor.shufflePow`)**: degree-bounded embedding into `TauCeti.WordSeries ι R` and projection back, associative unital bilinear shuffle product `S ⧢ T` (commutative over `[CommSemiring R]`), single-letter removal expansion against degree-`1` generators (`evalWord_shuffleMul_single_right`), and `S.shufflePow n = (n.factorial : R) • (S ^ n)` when `S` is concentrated in degree `1`.
2. **Coordinate-free truncated shuffle product (`TruncatedTensorAlgebra.shuffleMul`, `TruncatedTensorAlgebra.shufflePow`)**: basis-induced transport via `algEquivTruncatedTensor b N`, word-coordinate formula up to length `N`, algebraic laws, and the factorial shuffle power identity for degree-`1` truncated tensors.
3. **Extended formal shuffle product (`ExtendedTensorAlgebra.shuffleMul`, `ExtendedTensorAlgebra.shufflePow`)**: basis-induced synthesis via `ofWordFun b` and `wordCoordLinearMap b`, compatibility with `truncateAlgHom N`, algebraic laws, and the factorial shuffle power identity for degree-`1` formal tensor series.
4. **Concrete witnesses on `ℝ` and `Fin 2`**: explicit degree-`1` elements in `TruncatedTensor ℝ (Fin 2) 2` whose shuffle product commutes while their concatenation product does not, and a degree-`1` Euclidean tensor series satisfying `shufflePow = 2 • (y ^ 2)` with nonzero degree-`2` component.

**Main declarations**

- `TruncatedTensor.toWordSeries`, `TruncatedTensor.fromWordSeries`, `TruncatedTensor.fromWordSeries_toWordSeries`, `TruncatedTensor.shuffleMul`, `TruncatedTensor.evalWord_shuffleMul_of_length_le`, `TruncatedTensor.shuffleMul_comm`, `TruncatedTensor.shuffleMul_assoc`, `TruncatedTensor.shuffleMulBilinear`, `TruncatedTensor.shufflePow`, `TruncatedTensor.evalWord_shuffleMul_single_right`, `TruncatedTensor.shufflePow_eq_factorial_nsmul_pow_of_levelOne`, `TruncatedTensor.single_zero_shuffleMul_single_one_eq_and_mul_ne`.
- `TruncatedTensorAlgebra.shuffleMul`, `TruncatedTensorAlgebra.wordCoordLinearMap_shuffleMul`, `TruncatedTensorAlgebra.algEquivTruncatedTensor_shuffleMul`, `TruncatedTensorAlgebra.shufflePow`, `TruncatedTensorAlgebra.shuffleMul_comm`, `TruncatedTensorAlgebra.shuffleMul_assoc`, `TruncatedTensorAlgebra.shufflePow_eq_factorial_nsmul_pow_of_levelOne`.
- `ExtendedTensorAlgebra.shuffleMul`, `ExtendedTensorAlgebra.wordCoordLinearMap_shuffleMul`, `ExtendedTensorAlgebra.truncateAlgHom_shuffleMul`, `ExtendedTensorAlgebra.shufflePow`, `ExtendedTensorAlgebra.shuffleMul_comm`, `ExtendedTensorAlgebra.shuffleMul_assoc`, `ExtendedTensorAlgebra.shufflePow_eq_factorial_nsmul_pow_of_levelOne`, `ExtendedTensorAlgebra.ofVector_stdBasis_shufflePow_two`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*


### Tensor Exponential, Truncated Exponential, and Discrete Signature Product Expansions

`PaperLib.LinearAlgebra.TensorAlgebra.TensorExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/TensorExp.lean) · 71 public theorems · 17 definitions · 1,137 lines

This module develops the diagonal tensor powers, truncated and full formal tensor exponentials, linear degree-$1$ lifts, discrete simplex combinatorics, and exact degree-$m$ expansions of non-commutative products in `ExtendedTensorAlgebra R M`:

1. **Diagonal tensor powers and formal exponentials**: `tensorPowerDiag`, `invFactScalar`, `truncatedTensorExp`, `tensorExp`, and `oneAddOfVector`, together with the one-parameter subgroup law `tensorExp_smul_mul_tensorExp_smul`, multiplicative invertibility (`isUnit_truncatedTensorExp`, `isUnit_tensorExp`, `isUnit_oneAddOfVector`), and the identification `truncatedTensorExp_one_eq_oneAddOfVector`.
2. **Discrete simplices and multi-index factorials**: the strict simplex `strictSimplex`, the weak simplex `weakSimplex`, index multiplicities `multiIndexCount`, multi-index factorials `multiIndexFactorial`, maximum multiplicity `multiIndexMaxMult`, and the order-$p$ weight `orderPCoeff`.
3. **Non-commutative product expansions and multinomial identity**: ordered products `orderPSignatureProd`, `orderOneSignatureProd`, and `expSignatureProd`, their Chen snoc/concatenation recursions, closed-form degree-$m$ simplex expansions (`coeff_orderPSignatureProd`, `coeff_orderOneSignatureProd`, `coeff_expSignatureProd`), rank-$1$ multilinear dual pairings (`multilinearMapToDual_coeff_orderOneSignatureProd`, `multilinearMapToDual_coeff_orderPSignatureProd`), the weak-simplex multinomial identity `sum_weakSimplex_inv_factorial_prod`, and a concrete non-commutativity witness `exists_tensorExp_noncomm_euclidean_two`.

**Main declarations**

- `ExtendedTensorAlgebra.tensorPowerDiag`, `ExtendedTensorAlgebra.invFactScalar`, `ExtendedTensorAlgebra.truncatedTensorExp`, `ExtendedTensorAlgebra.tensorExp`, `ExtendedTensorAlgebra.oneAddOfVector`.
- `ExtendedTensorAlgebra.tensorExp_smul_mul_tensorExp_smul`, `ExtendedTensorAlgebra.tensorExp_mul_tensorExp_neg`, `ExtendedTensorAlgebra.tensorExp_neg_mul_tensorExp`, `ExtendedTensorAlgebra.isUnit_tensorExp`, `ExtendedTensorAlgebra.isUnit_truncatedTensorExp`, `ExtendedTensorAlgebra.isUnit_oneAddOfVector`, `ExtendedTensorAlgebra.truncatedTensorExp_one_eq_oneAddOfVector`.
- `ExtendedTensorAlgebra.strictSimplex`, `ExtendedTensorAlgebra.weakSimplex`, `ExtendedTensorAlgebra.multiIndexCount`, `ExtendedTensorAlgebra.multiIndexFactorial`, `ExtendedTensorAlgebra.multiIndexMaxMult`, `ExtendedTensorAlgebra.orderPCoeff`.
- `ExtendedTensorAlgebra.orderPSignatureProd`, `ExtendedTensorAlgebra.orderOneSignatureProd`, `ExtendedTensorAlgebra.expSignatureProd`, `ExtendedTensorAlgebra.coeff_orderPSignatureProd`, `ExtendedTensorAlgebra.coeff_orderOneSignatureProd`, `ExtendedTensorAlgebra.coeff_expSignatureProd`, `ExtendedTensorAlgebra.multilinearMapToDual_coeff_orderOneSignatureProd`, `ExtendedTensorAlgebra.multilinearMapToDual_coeff_orderPSignatureProd`, `ExtendedTensorAlgebra.sum_weakSimplex_inv_factorial_prod`, `ExtendedTensorAlgebra.exists_tensorExp_noncomm_euclidean_two`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Chen 1957](https://doi.org/10.2307/1969671), *Integration of Paths, Geometric Invariants and a Generalized Baker-Hausdorff Formula*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Chen 1977](https://doi.org/10.1090/s0002-9904-1977-14320-6), *Iterated path integrals*


### Truncated Coordinate Tensor Algebras, Word Bases, and Antipode Invertibility

`PaperLib.LinearAlgebra.TensorAlgebra.TruncatedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/TruncatedTensor.lean) · 113 public theorems · 24 definitions · 1,140 lines

This module develops fixed-level coordinate tensors (`LevelTensor`) and the $k$-truncated coordinate tensor algebra $T^{\le k}(R^{(\iota)}) = \bigoplus_{j=0}^k (R^\iota)^{\otimes j}$ (`TruncatedTensor R ι k`) over an arbitrary alphabet `ι` and scalar semiring or ring `R`: word-splitting combinatorics (`Fin.subword`, `Fin.splitWordEquiv`), diamond-free module/ring/algebra instances under deconcatenation multiplication, augmentation homomorphisms and level projections, $n$-fold iterated products (`TruncatedTensor.iteratedMul`), standard word bases and `finrank` formulas, functorial ring pushforward and homogeneous `MvPolynomial` preservation, the signed word-reversal antipode (`TruncatedTensor.antipode`, `TruncatedTensor.antipodeOpAlgEquiv`), and antipode-invertible elements (`TruncatedTensor.IsAntipodeInvertible`) with an explicit non-identity integer witness in `TruncatedTensor ℤ (Fin 2) 2`.

**Main declarations**

- `Fin.subword`, `Fin.splitWordEquiv`: contiguous subword extraction and prefix-suffix splitting equivalence on finite words.
- `LevelTensor`, `LevelTensor.zeroEquiv`, `LevelTensor.oneEquiv`, `LevelTensor.twoEquivMatrix`, `LevelTensor.antipode`: fixed-level coordinate tensors, low-level linear equivalences, and signed word-reversal involution.
- `TruncatedTensor`, `TruncatedTensor.levelZero`, `TruncatedTensor.levelZeroRingHom`, `TruncatedTensor.levelZeroAlgHom`, `TruncatedTensor.levelProjLinearMap`, `TruncatedTensor.iteratedMul`: $k$-truncated coordinate tensor algebra, augmentation maps, level projections, and iterated multiplication.
- `TruncatedTensor.WordIndex`, `TruncatedTensor.coeffLinearEquiv`, `TruncatedTensor.stdBasis`, `TruncatedTensor.finrank_eq`, `TruncatedTensor.mapRingHom`: standard word basis, ambient rank formula, and functorial ring pushforward.
- `TruncatedTensor.antipode`, `TruncatedTensor.antipodeAddEquiv`, `TruncatedTensor.antipodeLinearEquiv`, `TruncatedTensor.antipodeOpAlgEquiv`, `TruncatedTensor.IsAntipodeInvertible`, `TruncatedTensor.IsAntipodeInvertible.toUnits`, `TruncatedTensor.antipodeInvertibleWitness`: coordinate antipode, additive/linear/opposite-algebra equivalences, antipode invertibility, and integer witness.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*


### Multi-Mode Tucker Matrix-Tensor Congruence and the Universal Truncation Homomorphism

`PaperLib.LinearAlgebra.TensorAlgebra.TuckerCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorAlgebra/TuckerCongruence.lean) · 72 public theorems · 8 definitions · 938 lines

Given a commutative semiring `R` and a matrix `A : Matrix ι κ R` over a finite column alphabet `κ`, simultaneous action by `A` along every tensor mode defines multi-mode Tucker matrix-tensor congruence on fixed-level coordinate tensors `LevelTensor R κ j` and on the $k$-truncated coordinate tensor algebra `TruncatedTensor R κ k`, bridging coordinate-free tensor algebras `TensorAlgebra R (ι → R)` with `TruncatedTensor R ι k`:

1. **Level-`j` Tucker congruence (`LevelTensor.tuckerCongr`, `LevelTensor.tuckerCongrLinearMap`)**: maps `C : LevelTensor R κ j` to `w ↦ ∑ α : Fin j → κ, (∏ u : Fin j, A (w u) (α u)) * C α`, satisfying $R$-linearity, identity and multiplicative matrix functoriality, degree-`j` scalar homogeneity `tuckerCongr (c • A) C = (c ^ j) • tuckerCongr A C`, signed word-reversal antipode commutation over commutative rings, explicit coordinate formulas at levels `1, 2, 3`, and matrix specializations `A.mulVec v` (`j = 1`) and `A * M * A.transpose` (`j = 2`).
2. **Levelwise truncated Tucker congruence (`TruncatedTensor.tuckerCongr`, `TruncatedTensor.tuckerCongrLinearMap`, `TruncatedTensor.tuckerCongrAlgHom`)**: acts levelwise on `TruncatedTensor R κ k` as a unital $R$-algebra homomorphism preserving `levelZero`, binary and iterated deconcatenation products, identity and matrix multiplication, the coordinate antipode, and `TruncatedTensor.IsAntipodeInvertible`.
3. **Congruence coordinate polynomials (`LevelTensor.tuckerCoordPoly`)**: represents each entry `(tuckerCongr A C) w` as a degree-`j` homogeneous multivariate polynomial in `MvPolynomial (ι × κ) R` evaluated at the matrix entries `(i, β) ↦ A i β`.
4. **Universal truncation homomorphism (`TruncatedTensor.inclLinearMap`, `TruncatedTensor.ofTensorAlgebra`)**: lifts the level-`1` coordinate inclusion over an arbitrary alphabet `ι` to the canonical $R$-algebra homomorphism `TensorAlgebra R (ι → R) →ₐ[R] TruncatedTensor R ι k`, with exact pure-product and pure-tensor coordinate formulas, antipode commutation over commutative rings, and Tucker equivariance along `TensorAlgebra.map A.mulVecLin`.
5. **Concrete integer witnesses**: explicit matrices and truncated tensors over `ℤ` and `Fin 2` witnessing non-identity antipode-invertible Tucker congruence and non-invertible boundary cases.

**Main declarations**

- `LevelTensor.tuckerCongr`, `LevelTensor.tuckerCongrLinearMap`: multi-mode Tucker congruence on fixed-level coordinate tensors and its bundled $R$-linear map, with `LevelTensor.tuckerCongr_one`, `LevelTensor.tuckerCongr_mul_matrix`, `LevelTensor.tuckerCongr_smul_matrix`, `LevelTensor.tuckerCongr_antipode`, `LevelTensor.oneEquiv_tuckerCongr_symm`, and `LevelTensor.twoEquivMatrix_tuckerCongr_symm`.
- `LevelTensor.tuckerCoordPoly`, `LevelTensor.isHomogeneous_tuckerCoordPoly`, `LevelTensor.aeval_tuckerCoordPoly`, `LevelTensor.eval_tuckerCoordPoly`: homogeneous coordinate polynomials in `MvPolynomial (ι × κ) R` for Tucker congruence entries.
- `TruncatedTensor.tuckerCongr`, `TruncatedTensor.tuckerCongrLinearMap`, `TruncatedTensor.tuckerCongrAlgHom`: levelwise Tucker congruence on `TruncatedTensor R κ k` as an $R$-linear map and unital $R$-algebra homomorphism, with `TruncatedTensor.tuckerCongr_iteratedMul`, `TruncatedTensor.tuckerCongr_antipode`, and `TruncatedTensor.IsAntipodeInvertible.tuckerCongr`.
- `TruncatedTensor.inclLinearMap`, `TruncatedTensor.ofTensorAlgebra`: level-`1` coordinate inclusion and universal truncation $R$-algebra homomorphism from `TensorAlgebra R (ι → R)`, with `TruncatedTensor.coeff_ofTensorAlgebra_tprod`, `TruncatedTensor.ofTensorAlgebra_antipode`, and `TruncatedTensor.ofTensorAlgebra_map_mulVecLin`.
- `TruncatedTensor.exists_tuckerCongr_ne_self_and_isAntipodeInvertible_int`: concrete witness over `ℤ` and `Fin 2`.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Améndola, Friz & Sturmfels 2019](https://doi.org/10.1017/fms.2019.3), *Varieties of signature tensors*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


