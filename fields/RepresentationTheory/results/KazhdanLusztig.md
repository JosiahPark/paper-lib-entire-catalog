# Kazhdan Lusztig

Area `PaperLib.RepresentationTheory.KazhdanLusztig` of DeepMind's PaperLib: 14 modules, 621 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbeDemazure` | 60 | Graded Symmetric Algebra, Demazure Operators, and Root Localization |
| `AbeRealization` | 52 | Abe Realizations, Reflection Conjugations, and Realization Predicates |
| `AbeRealizationExamples` | 25 | Concrete Integral Abe Realizations in Types `A₁`, `A₂`, and `B₂` |
| `Antispherical` | 49 | Deodhar Parabolic Iwahori--Hecke Modules and $p$-Canonical Basis Transitions |
| `CellPreorder/Basic` | 75 | Kazhdan--Lusztig Cell Preorders, Filtration Ideals, and Anti-Involution Duality |
| `CellPreorder/CellularBridge` | 3 | Kazhdan--Lusztig Cell Preorders and Cellular Basis Bridge |
| `CellPreorder/LusztigA` | 35 | Lusztig's $a$-Function, Cell Rigidity, and Concrete Cell Witnesses |
| `Defs/CrystalLattice` | 61 | Balanced Crystal Degree Lattices and Laurent Inversion Duality |
| `Defs/HeckeGenerator` | 42 | Iwahori--Hecke Quadratic Generators and Spectral Projectors |
| `GradedSpecht/GradedDimension` | 34 | Graded Module Shifts, Finite Grading Support, and Guarded $q$-Dimensions |
| `NilHecke` | 53 | Nil-Hecke Demazure Operators, Frobenius Rank-Two Splittings, and KLR Parameter Matrices |
| `Parabolic/HeckeModule` | 44 | Deodhar Parabolic Hecke Modules, Bar Involution, and Soergel $R$-Laurent Polynomials |
| `Parabolic/RPolynomial` | 16 | Deodhar Parabolic $R$-Polynomials and the Parabolic Bruhat $P$-Kernel |
| `WeightPartition` | 72 | Weight Compositions, Dominance Orders, and Horizontal-Cut Block-Shifted Partitions |

### Graded Symmetric Algebra, Demazure Operators, and Root Localization

`PaperLib.RepresentationTheory.KazhdanLusztig.AbeDemazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/AbeDemazure.lean) · 60 public theorems · 13 definitions · 897 lines

This module develops the equivariant graded polynomial ring `R = Sym_k(h*)` attached to a `CoxeterPreRealization` over a commutative ring `k` (typically an integral domain), the induced `W`-action by graded `k`-algebra automorphisms, invariant subalgebras `R^s`, simple Demazure divided-difference operators `∂_s` via `NilHecke.DemazureOperator`, and the root-localized `ℤ`-graded algebra `Q = R[α_r⁻¹]`.

**Main declarations**

- `MonodromicSoergel.realizationDoubleHom`, `MonodromicSoergel.realizationRing`, `MonodromicSoergel.realizationGrading`: doubled-degree `ℤ`-graded symmetric algebra `R = Sym_k(h*)` with `h*` in degree `2`.
- `MonodromicSoergel.CoxeterPreRealization.weylAlgEquiv`, `MonodromicSoergel.CoxeterPreRealization.invariantsSubalgebra`, `MonodromicSoergel.CoxeterPreRealization.invariantsGrading`, `MonodromicSoergel.CoxeterPreRealization.demazureOp`: graded `W`-action on `R`, graded invariant subalgebras `R^s`, and degree-`-2` simple Demazure operators `∂_s`.
- `MonodromicSoergel.CoxeterPreRealization.posRootSet`, `MonodromicSoergel.CoxeterPreRealization.rootSubmonoid`, `MonodromicSoergel.CoxeterPreRealization.realizationFrac`, `MonodromicSoergel.CoxeterPreRealization.realizationToFrac`, `MonodromicSoergel.CoxeterPreRealization.fracWeylAlgEquiv`, `MonodromicSoergel.CoxeterPreRealization.fracGrading`: root-localized ring `Q`, injective graded map `R → Q`, induced graded `W`-action, and `ℤ`-graded algebra structure.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Abe 2021](https://doi.org/10.1112/s0010437x21007466), *A bimodule description of the Hecke category*; [Elias & Williamson 2016](https://doi.org/10.1090/ert/481), *Soergel calculus*


### Abe Realizations, Reflection Conjugations, and Realization Predicates

`PaperLib.RepresentationTheory.KazhdanLusztig.AbeRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/AbeRealization.lean) · 52 public theorems · 18 definitions · 1,262 lines

Flags: 1 formalization caveat

This module develops the theory of pre-realizations and Abe-type realizations of a Coxeter system `(W, S)` over a commutative ring `k` (typically an integral domain), together with reflection conjugations for reflection subgroups, endoscopic dihedral subgroups and order divisibility, restriction to reflection subgroups, and balanced and reflection-balanced conditions.

**Main declarations**

- `MonodromicSoergel.ReflectionConjugation`, `MonodromicSoergel.ReflectionConjugation.nonempty`: reflection conjugations `(w_{s'}, r_{s'})` for reflection subgroups of a Coxeter system.
- `MonodromicSoergel.isReflectionSubgroup_parabolic_inf`, `MonodromicSoergel.endoscopicDihedralSubgroup`, `MonodromicSoergel.endoscopicOrder`, `MonodromicSoergel.endoscopicOrder_dvd`: intersection of parabolic and reflection subgroups, rank-two endoscopic subgroups, and divisibility of the endoscopic order into `M.M s t`.
- `MonodromicSoergel.CoxeterPreRealization`, `MonodromicSoergel.CoxeterPreRealization.cartanMatrix`, `MonodromicSoergel.CoxeterPreRealization.dualEquiv`, `MonodromicSoergel.CoxeterPreRealization.restrictToReflectionSubgroup`, `MonodromicSoergel.CoxeterPreRealization.cartanMatrix_prod_wellDefined`: pre-realizations of `(W, S)` over `k`, dual Weyl action, restriction to reflection subgroups, and conjugation-independence of Cartan products.
- `MonodromicSoergel.IsAbeRealization`, `MonodromicSoergel.IsReflectionStableAbe`, `MonodromicSoergel.IsMonodromicAbe`, `MonodromicSoergel.IsEndoscopicAbe`, `MonodromicSoergel.IsBalancedRealization`, `MonodromicSoergel.IsReflectionBalanced`, `MonodromicSoergel.CoxeterPreRealization.IsFaithfulRealization`: realization predicates, with `d`-twisted vanishing/balancing relations, implications among them, and invariance of the restricted Abe condition under the choice of reflection conjugation.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Abe 2021](https://doi.org/10.1112/s0010437x21007466), *A bimodule description of the Hecke category*; [Elias & Williamson 2016](https://doi.org/10.1090/ert/481), *Soergel calculus*; [Dyer 1990](https://doi.org/10.1016/0021-8693(90)90149-i), *Reflection subgroups of Coxeter systems*


### Concrete Integral Abe Realizations in Types `A₁`, `A₂`, and `B₂`

`PaperLib.RepresentationTheory.KazhdanLusztig.AbeRealizationExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/AbeRealizationExamples.lean) · 25 public theorems · 9 definitions · 764 lines

This module constructs explicit, non-vacuous integral pre-realizations of finite Weyl groups in types `A₁`, `A₂`, and `B₂` on free finite-rank `ℤ`-modules, and proves under standard Lean axioms that they are faithful, reflection-stable Abe, and reflection-balanced.

**Main definitions**

- `PaperLib.MonodromicSoergel.permFinAction`: standard permutation representation of `Equiv.Perm (Fin n)` on `Fin n → ℤ`.
- `PaperLib.MonodromicSoergel.a1Realization`: concrete faithful integral pre-realization of type `A₁` on `ℤ²`.
- `PaperLib.MonodromicSoergel.a2Realization`: concrete faithful integral pre-realization of type `A₂` on `ℤ³`.
- `PaperLib.MonodromicSoergel.b2Realization`: concrete faithful integral pre-realization of type `B₂` on `ℤ²`.

**Main results**

- `PaperLib.MonodromicSoergel.a1Realization_isFaithful`, `PaperLib.MonodromicSoergel.a1Realization_isReflectionStableAbe`, `PaperLib.MonodromicSoergel.a1Realization_isReflectionBalanced`: faithfulness, reflection-stable Abe, and reflection-balanced theorems in type `A₁`.
- `PaperLib.MonodromicSoergel.a2Realization_isFaithful`, `PaperLib.MonodromicSoergel.a2Realization_isReflectionStableAbe`, `PaperLib.MonodromicSoergel.a2Realization_isReflectionBalanced`: faithfulness, reflection-stable Abe, and reflection-balanced theorems in type `A₂`.
- `PaperLib.MonodromicSoergel.b2Realization_isFaithful`, `PaperLib.MonodromicSoergel.b2Realization_isReflectionStableAbe`, `PaperLib.MonodromicSoergel.b2Realization_isReflectionBalanced`: faithfulness, reflection-stable Abe, and reflection-balanced theorems in type `B₂`.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Abe 2021](https://doi.org/10.1112/s0010437x21007466), *A bimodule description of the Hecke category*; [Elias & Williamson 2016](https://doi.org/10.1090/ert/481), *Soergel calculus*


### Deodhar Parabolic Iwahori--Hecke Modules and $p$-Canonical Basis Transitions

`PaperLib.RepresentationTheory.KazhdanLusztig.Antispherical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/Antispherical.lean) · 49 public theorems · 10 definitions · 754 lines

This module develops Deodhar's parabolic, antispherical, and spherical left Iwahori--Hecke representations on minimal coset representatives of standard parabolic subgroups of an arbitrary Coxeter system, proves Deodhar's action formulas, empty-parabolic conjugation to `CoxeterSystem.heckeLeftMul`, and Deodhar's quadratic Hecke relation, and establishes the algebraic and Bruhat-order theory of antispherical $p$-canonical transition matrices over `LaurentPolynomial ℤ`:

1. **Minimal coset representatives and Bruhat order (`CoxeterSystem.MinCosetRep`)**: the subtype $W^J = \{u \in W \mid u \text{ is minimal in } u W_J\}$ equipped with its identity representative `CoxeterSystem.minCosetRepOne`, empty-parabolic equivalence `CoxeterSystem.minCosetRepEmptyEquiv` with $W$, and induced Bruhat partial order `CoxeterSystem.instPartialOrderMinCosetRep`.
2. **Deodhar parabolic, antispherical, and spherical Hecke operators (`CoxeterSystem.parabolicHeckeLeftMul`, `CoxeterSystem.antisphericalLeftMul`, `CoxeterSystem.sphericalLeftMul`)**: unified `R`-linear endomorphisms on `cs.MinCosetRep J →₀ R` parameterized by quadratic scalar `c` and parabolic eigenvalue `e`, explicit evaluations in all three Deodhar cases (left ascent in $W^J$, left descent in $W^J$, and non-minimal product), action on the identity coset vector for $i \in J$, canonical conjugation to `CoxeterSystem.heckeLeftMul` when $J = \emptyset$, and Deodhar's quadratic relation $T_i^2 = c T_i + 1$ when $e^2 = c e + 1$ (for $e = -v^{-1}$ and $e = v$).
3. **Antispherical Kazhdan--Lusztig vs $p$-canonical transition matrices (`IsPCanonicalTransition`)**: Bruhat-unitriangular, Laurent bar-invariant, coefficientwise non-negative matrices over `LaurentPolynomial ℤ`, closure under identity and matrix multiplication, diagonal coefficient rigidity, characterization $M = 1 \iff \forall y < u,\; M_{y, u} = 0$, and nontrivial positive and negative witnesses.

**Main declarations**

- `CoxeterSystem.MinCosetRep`, `CoxeterSystem.minCosetRepOne`, `CoxeterSystem.isMinimalCosetRep_empty`, `CoxeterSystem.minCosetRepEmptyEquiv`, `CoxeterSystem.instPartialOrderMinCosetRep`: minimal left-coset representatives $W^J$ and their induced Bruhat partial order.
- `CoxeterSystem.parabolicHeckeLeftMul`, `CoxeterSystem.antisphericalLeftMul`, `CoxeterSystem.sphericalLeftMul`: Deodhar's parabolic, antispherical ($e = -v^{-1}$), and spherical ($e = v$) Iwahori--Hecke operators on `cs.MinCosetRep J →₀ R`.
- `CoxeterSystem.parabolicHeckeLeftMul_single_of_ascent`, `CoxeterSystem.parabolicHeckeLeftMul_single_of_descent`, `CoxeterSystem.parabolicHeckeLeftMul_single_of_not_minimal`: evaluations in Deodhar's three cases, together with specializations to `antisphericalLeftMul` and `sphericalLeftMul`.
- `CoxeterSystem.not_isMinimalCosetRep_simple_mul_one_of_mem`, `CoxeterSystem.antisphericalLeftMul_minCosetRepOne_of_mem`, `CoxeterSystem.sphericalLeftMul_minCosetRepOne_of_mem`: parabolic eigen-action on the identity coset vector for $i \in J$.
- `CoxeterSystem.minCosetRepEmptyLinearEquiv`, `CoxeterSystem.parabolicHeckeLeftMul_empty_conj`: canonical linear conjugation of `parabolicHeckeLeftMul ∅ c e i` to `heckeLeftMul c i`.
- `CoxeterSystem.parabolicHeckeLeftMul_mul_self`, `CoxeterSystem.antisphericalLeftMul_mul_self`, `CoxeterSystem.sphericalLeftMul_mul_self`, `CoxeterSystem.isHeckeQuadraticGen_antisphericalLeftMul`, `CoxeterSystem.isHeckeQuadraticGen_sphericalLeftMul`: Deodhar's quadratic Hecke relation and `IsHeckeQuadraticGen` bridges.
- `IsPCanonicalTransition`, `IsPCanonicalTransition.one`, `IsPCanonicalTransition.mul`, `IsPCanonicalTransition.coeff_diag_zero`, `IsPCanonicalTransition.eq_one_iff_forall_lt_eq_zero`: antispherical $p$-canonical transition matrices and Bruhat unitriangularity rigidity.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Deodhar 1987](https://doi.org/10.1016/0021-8693(87)90232-8), *On some geometric aspects of Bruhat orderings II. The parabolic analogue of Kazhdan-Lusztig polynomials*; [Jensen & Williamson 2017](https://doi.org/10.1090/conm/683/13719), *The p-canonical basis for Hecke algebras*


### Kazhdan--Lusztig Cell Preorders, Filtration Ideals, and Anti-Involution Duality

`PaperLib.RepresentationTheory.KazhdanLusztig.CellPreorder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/CellPreorder/Basic.lean) · 75 public theorems · 20 definitions · 614 lines

This module develops Kazhdan--Lusztig left, right, and two-sided cell preorders, cell equivalence classes and quotients, cell filtration submodules and ideal stability, and anti-involution duality directly on canonical `Mathlib` `Module.Basis` and `AlgEquiv` carriers:

1. **Cell preorders, quotients, and filtration submodules (`LeftCellStep`, `RightCellStep`, `TwoSidedCellStep`, `LeftCellLe`, `RightCellLe`, `TwoSidedCellLe`, `LeftCellEquiv`, `RightCellEquiv`, `TwoSidedCellEquiv`, `LeftCellQuot`, `RightCellQuot`, `TwoSidedCellQuot`, `leftCellSubmodule`, `rightCellSubmodule`, `twoSidedCellSubmodule`)**: elementary multiplication steps, reflexive-transitive cell preorders, cell setoids and quotients, and filtration spans.
2. **Ideal stability and anti-involution duality (`mul_mem_leftCellSubmodule`, `mem_rightCellSubmodule_mul`, `mul_mem_twoSidedCellSubmodule`, `mem_twoSidedCellSubmodule_mul`, `leftCellIdeal`, `twoSidedCellIdeal`, `leftCellLe_iff_rightCellLe_of_antiInvolution`)**: left, right, and two-sided ideal invariance, bundled ideals, and anti-involution cell exchange.

**Main declarations**

- `LeftCellStep`, `RightCellStep`, `TwoSidedCellStep`, `LeftCellLe`, `RightCellLe`, `TwoSidedCellLe`: elementary multiplication steps and Kazhdan--Lusztig cell preorders.
- `LeftCellEquiv`, `RightCellEquiv`, `TwoSidedCellEquiv`, `leftCellSetoid`, `rightCellSetoid`, `twoSidedCellSetoid`, `LeftCellQuot`, `RightCellQuot`, `TwoSidedCellQuot`: cell equivalence relations, setoids, and cell quotient types.
- `leftCellSubmodule`, `rightCellSubmodule`, `twoSidedCellSubmodule`: cell filtration `R`-submodules `A(≤_L w)`, `A(≤_R w)`, and `A(≤_{LR} w)`.
- `mul_mem_leftCellSubmodule`, `mem_rightCellSubmodule_mul`, `mul_mem_twoSidedCellSubmodule`, `mem_twoSidedCellSubmodule_mul`, `leftCellIdeal`, `twoSidedCellIdeal`: left, right, and two-sided ideal stability of cell filtration submodules.
- `leftCellStep_iff_rightCellStep_of_antiInvolution`, `leftCellLe_iff_rightCellLe_of_antiInvolution`, `leftCellEquiv_iff_rightCellEquiv_of_antiInvolution`: anti-involution duality between left and right cells.

**Sources**: [Lusztig 2003](https://doi.org/10.1090/crmm/018), *Hecke Algebras with Unequal Parameters*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Kazhdan--Lusztig Cell Preorders and Cellular Basis Bridge

`PaperLib.RepresentationTheory.KazhdanLusztig.CellPreorder.CellularBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/CellPreorder/CellularBridge.lean) · 3 public theorems · 2 definitions · 210 lines

This module connects the basis-indexed Kazhdan--Lusztig cell preorders and filtration submodules from `PaperLib.RepresentationTheory.KazhdanLusztig.CellPreorder.Basic` directly to Graham--Lehrer cellular bases `TauCeti.CellularBasis`:

1. **Index-transpose involution and cell duality (`CellularBasis.swapIdx`, `CellularBasis.leftCellLe_iff_rightCellLe_swap`, `CellularBasis.leftCellEquiv_iff_rightCellEquiv_swap`)**: the canonical involution `⟨μ, s, t⟩ ↦ ⟨μ, t, s⟩` on the cellular basis index set exchanges left and right cell preorders and cells via `c.antiInvolution`.
2. **Closed cellular filtration span and two-sided cell inclusion (`CellularBasis.cellClosureSpan`, `CellularBasis.twoSidedCellSubmodule_le_cellClosureSpan`, `CellularBasis.twoSidedCellSubmodule_le_lowerSpan_of_lt`)**: ideal and anti-involution invariance of `c.lowerSpan μ ⊔ span_R {C μ u v}` (which coincides with the closed cellular ideal `A(≤ μ)` when `Λ` is a `PartialOrder`, though all proofs hold for any `Preorder`), showing that every Kazhdan--Lusztig two-sided cell submodule lies inside the corresponding filtration ideal (and strictly lower cells lie inside `c.lowerSpan μ`).

**Main declarations**

- `CellularBasis.swapIdx`, `CellularBasis.involutive_swapIdx`, `CellularBasis.unop_antiInvolution_basis_swapIdx`: cellular index-transpose involution.
- `CellularBasis.leftCellLe_iff_rightCellLe_swap`, `CellularBasis.leftCellEquiv_iff_rightCellEquiv_swap`: left/right cell duality on `c.basis`.
- `CellularBasis.cellClosureSpan`, `CellularBasis.mul_mem_cellClosureSpan`, `CellularBasis.unop_antiInvolution_mem_cellClosureSpan`, `CellularBasis.mem_cellClosureSpan_mul`: cellular filtration ideal `c.lowerSpan μ ⊔ span_R {C μ u v}` (coinciding with `A(≤ μ)` when `Λ` is a `PartialOrder`).
- `CellularBasis.twoSidedCellSubmodule_le_cellClosureSpan`, `CellularBasis.twoSidedCellSubmodule_le_lowerSpan_of_lt`: inclusion of Kazhdan--Lusztig two-sided cell submodules into cellular filtration ideals.

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Lusztig 2003](https://doi.org/10.1090/crmm/018), *Hecke Algebras with Unequal Parameters*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Lusztig's $a$-Function, Cell Rigidity, and Concrete Cell Witnesses

`PaperLib.RepresentationTheory.KazhdanLusztig.CellPreorder.LusztigA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/CellPreorder/LusztigA.lean) · 35 public theorems · 6 definitions · 459 lines

This module develops Lusztig's $a$-function monotonicity, quotient descent, and cell rigidity theorems on top of `PaperLib.RepresentationTheory.KazhdanLusztig.CellPreorder.Basic`, together with concrete `[Nontrivial R]` positive and negative witnesses on `Fin 2 → R` and `Matrix (Fin 2) (Fin 2) R`:

1. **Lusztig's $a$-function and cell rigidity (`IsMonotoneOnTwoSidedCells`, `HasCellRigidity`, `HasRightCellRigidity`, `IsLusztigAInvariant`, `twoSidedCellA`)**: constancy on two-sided, left, and right cells, quotient descent to `TwoSidedCellQuot`, left and right cell rigidity within a two-sided cell, and anti-involution transfer of rigidity.
2. **Concrete `[Nontrivial R]` positive and negative witnesses (`unitalPiBasis`, `isLusztigAInvariant_piBasisFun`, `isLusztigAInvariant_matrixStdBasis_const`, `not_isMonotoneOnTwoSidedCells_matrixStdBasis_fst`, `not_leftCellEquiv_matrixStdBasis_zero_one`, `not_hasCellRigidity_unitalPiBasis_const`, `not_hasRightCellRigidity_unitalPiBasis_const`)**: explicit cell characterizations on `Pi.basisFun R (Fin 2)`, `Matrix.stdBasis R (Fin 2) (Fin 2)`, and the upper-triangular basis `unitalPiBasis R`.

**Main declarations**

- `IsMonotoneOnTwoSidedCells`, `HasCellRigidity`, `HasRightCellRigidity`, `IsLusztigAInvariant`: monotonicity and cell-rigidity invariants for Lusztig's $a$-function.
- `IsMonotoneOnTwoSidedCells.eq_of_twoSidedCellEquiv`, `IsMonotoneOnTwoSidedCells.eq_of_leftCellEquiv`, `IsMonotoneOnTwoSidedCells.eq_of_rightCellEquiv`, `twoSidedCellA`, `twoSidedCellA_mk`: constancy of `a` on cells and descent to `TwoSidedCellQuot`.
- `HasCellRigidity.leftCellEquiv_of_leftCellLe_of_twoSidedCellEquiv`, `HasRightCellRigidity.rightCellEquiv_of_rightCellLe_of_twoSidedCellEquiv`, `IsLusztigAInvariant.leftCellEquiv_of_leftCellLe_of_twoSidedCellEquiv`, `IsLusztigAInvariant.rightCellEquiv_of_rightCellLe_of_twoSidedCellEquiv`, `HasCellRigidity.hasRightCellRigidity_of_antiInvolution`: cell rigidity theorems and anti-involution transfer.
- `unitalPiBasis`, `twoSidedCellLe_piBasisFun_iff`, `leftCellLe_matrixStdBasis_iff`, `rightCellLe_matrixStdBasis_iff`, `twoSidedCellEquiv_matrixStdBasis`: concrete witnesses.

**Sources**: [Lusztig 2003](https://doi.org/10.1090/crmm/018), *Hecke Algebras with Unequal Parameters*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Lusztig 2018](https://doi.org/10.2969/aspm/00610255), *Cells in Affine Weyl Groups*


### Balanced Crystal Degree Lattices and Laurent Inversion Duality

`PaperLib.RepresentationTheory.KazhdanLusztig.Defs.CrystalLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/Defs/CrystalLattice.lean) · 61 public theorems · 8 definitions · 509 lines

This module develops Kashiwara--Lusztig balanced crystal degree lattices in `LaurentPolynomial R`, crystal transversality, and duality under the bar involution `LaurentPolynomial.invert`:

1. **Balanced crystal degree predicates and submodules (`IsNonposLaurentDeg`, `IsNonnegLaurentDeg`, `HasStrictNegLaurentDeg`, `HasStrictPosLaurentDeg`, `nonposLaurentSubmodule`, `nonnegLaurentSubmodule`, `strictNegLaurentSubmodule`, `strictPosLaurentSubmodule`)**: degree-support predicates and `R`-submodules for `R[v⁻¹]`, `R[v]`, `v⁻¹ R[v⁻¹]`, and `v R[v]`.
2. **Crystal transversality (`isNonposLaurentDeg_and_isNonnegLaurentDeg_iff`, `isNonposLaurentDeg_and_hasStrictPosLaurentDeg_iff`, `hasStrictNegLaurentDeg_and_isNonnegLaurentDeg_iff`)**: intersection characterizations in both predicate and submodule lattice forms.
3. **Inversion duality and bar-invariant transversality (`isNonnegLaurentDeg_invert_iff`, `hasStrictPosLaurentDeg_invert_iff`, `hasStrictNegLaurentDeg_and_invert_eq_self`, `hasStrictPosLaurentDeg_and_invert_eq_self`)**: exchange of positive and negative degree lattices under `LaurentPolynomial.invert` and vanishing of strictly positive/negative bar-invariant Laurent polynomials.

**Main declarations**

- `IsNonposLaurentDeg`, `IsNonnegLaurentDeg`, `HasStrictNegLaurentDeg`, `HasStrictPosLaurentDeg`, `nonposLaurentSubmodule`, `nonnegLaurentSubmodule`, `strictNegLaurentSubmodule`, `strictPosLaurentSubmodule`: balanced crystal degree predicates and submodules.
- `isNonposLaurentDeg_and_isNonnegLaurentDeg_iff`, `isNonposLaurentDeg_and_hasStrictPosLaurentDeg_iff`, `hasStrictNegLaurentDeg_and_isNonnegLaurentDeg_iff`, `hasStrictNegLaurentDeg_and_hasStrictPosLaurentDeg_iff`: crystal transversality theorems.
- `isNonnegLaurentDeg_invert_iff`, `isNonposLaurentDeg_invert_iff`, `hasStrictPosLaurentDeg_invert_iff`, `hasStrictNegLaurentDeg_invert_iff`, `hasStrictNegLaurentDeg_and_invert_eq_self`, `hasStrictPosLaurentDeg_and_invert_eq_self`: bar-involution duality and transversality.

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Kashiwara 1991](https://doi.org/10.1215/s0012-7094-91-06321-0), *On crystal bases of the Q-analogue of universal enveloping algebras*; [Lusztig 1990](https://doi.org/10.1090/s0894-0347-1990-1035415-6), *Canonical Bases Arising from Quantized Enveloping Algebras*


### Iwahori--Hecke Quadratic Generators and Spectral Projectors

`PaperLib.RepresentationTheory.KazhdanLusztig.Defs.HeckeGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/Defs/HeckeGenerator.lean) · 42 public theorems · 7 definitions · 361 lines

This module develops Iwahori--Hecke quadratic generators, Kazhdan--Lusztig shifted generators, orthogonal idempotent spectral projectors, and bridges to `TauCeti` regular Hecke operators:

1. **Iwahori--Hecke quadratic generators (`IsHeckeQuadraticGen`, `klPosGen`, `klNegGen`, `heckeInvGen`, `IsHeckeQuadraticGen.heckeUnit`)**: Kazhdan--Lusztig quadratic relation `H * H = ((v : R) - ↑v⁻¹) • H + 1`, shifted generators `C_s = H + v⁻¹` and `C'_s = H - v`, factored quadratic identities, explicit unit inverses, and quasi-idempotent eigen-identities.
2. **Spectral projectors (`heckePosProj`, `heckeNegProj`, `hecke_spectral_resolution`)**: orthogonal idempotent spectral resolution when `(qSum : R) = (v : R) + ↑v⁻¹` is a unit.
3. **Regular Hecke operator bridges and witnesses (`CoxeterSystem.isHeckeQuadraticGen_heckeLeftMul`, `CoxeterSystem.isHeckeQuadraticGen_heckeRightMul`)**: direct bridges to `TauCeti` regular Hecke operators and scalar/non-tautology witnesses.

**Main declarations**

- `IsHeckeQuadraticGen`, `klPosGen`, `klNegGen`, `heckeInvGen`, `IsHeckeQuadraticGen.heckeUnit`: Iwahori--Hecke quadratic relation, Kazhdan--Lusztig shifted generators, and explicit unit inverse.
- `isHeckeQuadraticGen_iff_klNegGen_mul_klPosGen_eq_zero`, `isHeckeQuadraticGen_iff_klPosGen_mul_klNegGen_eq_zero`, `IsHeckeQuadraticGen.klPosGen_mul_self`, `IsHeckeQuadraticGen.klNegGen_mul_self`: factored quadratic relations and quasi-idempotent identities.
- `heckePosProj`, `heckeNegProj`, `IsHeckeQuadraticGen.isIdempotentElem_heckePosProj`, `IsHeckeQuadraticGen.isIdempotentElem_heckeNegProj`, `heckePosProj_add_heckeNegProj`, `hecke_spectral_resolution`: spectral projectors and resolution.
- `CoxeterSystem.isHeckeQuadraticGen_heckeLeftMul`, `CoxeterSystem.isHeckeQuadraticGen_heckeRightMul`: direct bridges to `TauCeti` regular Hecke operators.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Lusztig 2003](https://doi.org/10.1090/crmm/018), *Hecke Algebras with Unequal Parameters*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*; [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*


### Graded Module Shifts, Finite Grading Support, and Guarded $q$-Dimensions

`PaperLib.RepresentationTheory.KazhdanLusztig.GradedSpecht.GradedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/GradedSpecht/GradedDimension.lean) · 34 public theorems · 7 definitions · 464 lines

This module develops algebraic degree shifts, finite grading support, guarded $q$-dimensions bridged to `TauCeti.gradedDimension`, and homogeneous linear-map witnesses for $\mathbb{Z}$-graded modules directly on canonical `Mathlib` and `TauCeti` carriers:

- **Algebraic degree shifts (`TauCeti.Graded.degShift`)**: reindexing $(M\langle k\rangle)_m := M_{m - k}$ via `TauCeti.Graded.shift`, with zero-shift and additive shift composition laws.
- **Finite grading support and $q$-dimensions (`TauCeti.Graded.HasFiniteGradingSupport`, `TauCeti.Graded.qdimOn`, `TauCeti.Graded.qdim`)**: finitely supported componentwise finitely generated free $\mathbb{Z}$-gradings, Laurent coefficient evaluations over `StrongRankCondition` semirings, shift equivariance $\dim_q(M\langle k\rangle) = q^k \dim_q M$, and induced weight submodule gradings `TauCeti.Graded.weightSubmodule`.
- **Division-ring bridge (`TauCeti.Graded.qdim_eq_gradedDimension`)**: identification of `TauCeti.Graded.qdim` with `TauCeti.gradedDimension` over a `DivisionRing`.
- **Product grading and homogeneous shift witnesses (`TauCeti.Graded.prodGrading`, `TauCeti.Graded.prodShiftMap`)**: internal direct sum decomposition, finite grading support, degree-`1` homogeneity via `TauCeti.LinearMap.IsHomogeneous` and `TauCeti.LinearMap.homogeneousSubmodule`, and `[Nontrivial]` non-tautology witnesses.

**Main declarations**

- `TauCeti.Graded.degShift`, `TauCeti.Graded.degShift_zero`, `TauCeti.Graded.degShift_degShift`: algebraic degree shifts and composition laws.
- `TauCeti.Graded.HasFiniteGradingSupport`, `TauCeti.Graded.finrank_eq_zero_iff`, `TauCeti.Graded.hasFiniteGradingSupport_iff_finrank`, `TauCeti.Graded.qdimOn`, `TauCeti.Graded.qdim`, `TauCeti.Graded.qdim_degShift`, `TauCeti.Graded.weightSubmodule`: finite grading support, guarded $q$-dimensions, shift equivariance, and weight submodule gradings.
- `TauCeti.Graded.HasFiniteGradingSupport.hasFiniteLaurentSupport`, `TauCeti.Graded.qdim_eq_gradedDimension`: division-ring bridge to `TauCeti.gradedDimension`.
- `TauCeti.Graded.prodGrading`, `TauCeti.Graded.prodShiftMap`, `TauCeti.Graded.isInternal_prodGrading`, `TauCeti.Graded.isHomogeneous_prodShiftMap`: nontrivial internal direct sum and homogeneous linear map witnesses.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Khovanov & Lauda 2009](https://doi.org/10.1090/s1088-4165-09-00346-x), *A diagrammatic approach to categorification of quantum groups I*; [Brundan & Kleshchev 2009](https://doi.org/10.1016/j.aim.2009.06.018), *Graded decomposition numbers for cyclotomic Hecke algebras*


### Nil-Hecke Demazure Operators, Frobenius Rank-Two Splittings, and KLR Parameter Matrices

`PaperLib.RepresentationTheory.KazhdanLusztig.NilHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/NilHecke.lean) · 53 public theorems · 14 definitions · 746 lines

This module develops nil-Hecke Demazure divided-difference operators on commutative rings, bridges them directly to `SymmetricAlgebra.dividedDifference` in `TauCeti`, proves the characteristic-free Soergel / Elias–Williamson rank-two Frobenius decomposition over the invariant subring when an element of Demazure value `1` exists, and establishes skew-symmetry of Khovanov–Lauda–Rouquier (KLR) braid divided-difference matrices:

1. **Nil-Hecke Demazure operators (`NilHecke.IsDemazureOperator`, `NilHecke.DemazureOperator`)**: characteristic mixin class and bundled structure for pairs `(s, ∂)` consisting of a ring involution `s : R →+* R` and an additive operator `∂ : R →+ R` with `s`-invariant image, vanishing on the invariant subring `R^s = {a ∈ R | s a = a}`, and twisted Leibniz rule `∂ (f * g) = ∂ f * g + s f * ∂ g`, together with nilpotency `∂ ∘ ∂ = 0`, `R^s`-linearity, difference-product symmetry `(f - s f) * ∂ g = (g - s g) * ∂ f`, skew-symmetry `∂ (s f) = -∂ f`, and the coordinate-swap realization `NilHecke.DemazureOperator.prodSwap` on `A × A`.
2. **Direct `TauCeti` symmetric-algebra bridge (`NilHecke.DemazureOperator.ofSymmetricAlgebra`)**: for an involutive `R`-linear endomorphism `σ : M →ₗ[R] M` with `σ ℓ = -ℓ`, `m - σ m ∈ R ∙ ℓ`, and `IsLeftRegular (SymmetricAlgebra.ι R M ℓ)`, packages `SymmetricAlgebra.map R σ` and `SymmetricAlgebra.dividedDifference σ ℓ hσ hℓ` as a bundled `NilHecke.DemazureOperator`.
3. **Characteristic-free Frobenius rank-two decomposition (`NilHecke.DemazureOperator.rankTwoEquiv`, `NilHecke.DemazureOperator.rankTwoBasis`)**: when `Λ ∈ R` satisfies `∂ Λ = 1`, proves that `∂ g = 0 ↔ s g = g` in arbitrary characteristic and constructs the explicit `R^s`-linear isomorphism `(R^s × R^s) ≃ₗ[R^s] R` sending `(g₀, g₁) ↦ g₀ + g₁ * Λ` and the `Fin 2`-indexed `R^s`-basis `{1, Λ}`, yielding `Module.finrank D.invariantSubring R = 2` for `[Nontrivial R]`.
4. **Symmetric KLR parameter matrices and skew-symmetric braid matrices (`NilHecke.IsParameterMatrix`, `NilHecke.DemazureOperator.braidMatrix`)**: mixin class asserting diagonal vanishing `Q i i = 0` and twisted transpose symmetry `Q j i = σ (Q i j)`, closure under addition, negation, subtraction, principal submatrices, equivariant scalar multiplication, and equivariant base change, skew-symmetry `(D.braidMatrix Q)ᵀ = -D.braidMatrix Q`, and `2 × 2` coordinate-swap witnesses.

**Main declarations**

- `NilHecke.IsDemazureOperator`, `NilHecke.DemazureOperator`, `NilHecke.DemazureOperator.ofIsDemazureOperator`: characteristic mixin and bundled nil-Hecke Demazure operators.
- `NilHecke.DemazureOperator.sRingEquiv`, `NilHecke.DemazureOperator.invariantSubring`, `NilHecke.DemazureOperator.demazureLinearMap`: induced ring automorphism, invariant subring `R^s`, and `R^s`-linear Demazure operator.
- `NilHecke.DemazureOperator.demazure_one`, `NilHecke.DemazureOperator.demazure_demazure`, `NilHecke.DemazureOperator.demazure_mul_symm`, `NilHecke.DemazureOperator.sub_s_mul_demazure_comm`, `NilHecke.DemazureOperator.demazure_s`: nilpotency, symmetric Leibniz, and skew-symmetry identities.
- `NilHecke.DemazureOperator.prodSwap`, `NilHecke.DemazureOperator.ofSymmetricAlgebra`: coordinate-swap Demazure operator on `A × A` and direct bridge from `SymmetricAlgebra.dividedDifference`.
- `NilHecke.DemazureOperator.s_eq_of_demazure_eq_zero`, `NilHecke.DemazureOperator.rankTwoEquiv`, `NilHecke.DemazureOperator.rankTwoBasis`, `NilHecke.DemazureOperator.finrank_eq_two`: characteristic-free kernel invariance and Frobenius rank-two decomposition `R ≃ₗ[R^s] R^s × R^s` when `D.demazure Λ = 1`.
- `NilHecke.IsParameterMatrix`, `NilHecke.IsParameterMatrix.apply_self`, `NilHecke.IsParameterMatrix.transpose_eq_map`, `NilHecke.IsParameterMatrix.map`, `NilHecke.IsParameterMatrix.smul`, `NilHecke.DemazureOperator.braidMatrix`, `NilHecke.DemazureOperator.transpose_braidMatrix`, `NilHecke.prodSwapParamMatrix`: KLR parameter matrices, closure and base-change API, and skew-symmetry of braid divided-difference matrices.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Elias & Williamson 2016](https://doi.org/10.1090/ert/481), *Soergel calculus*; [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Khovanov & Lauda 2009](https://doi.org/10.1090/s1088-4165-09-00346-x), *A diagrammatic approach to categorification of quantum groups I*; [Rouquier 2008](https://doi.org/10.48550/arxiv.0812.5023), *2-Kac-Moody algebras*


### Deodhar Parabolic Hecke Modules, Bar Involution, and Soergel $R$-Laurent Polynomials

`PaperLib.RepresentationTheory.KazhdanLusztig.Parabolic.HeckeModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/Parabolic/HeckeModule.lean) · 44 public theorems · 13 definitions · 530 lines

For any Coxeter system `cs : CoxeterSystem M W`, any standard parabolic subset `J : Set B` (finite or infinite $W_J$), and Deodhar's parameters $x \in \{-1, q\}$ (`CoxeterSystem.ParabolicKLType`), this module develops:

1. The parameter type `ParabolicKLType` with duality involution, Soergel eigenvalues $e_{-1} = v^{-1}$ and $e_q = -v$, quadratic Hecke relations, and polynomial weights.
2. The length-graded locally finite Bruhat order on `cs.MinCosetRep J` (`OrderBot`, `LocallyFiniteOrder`, `GradeMinOrder ℕ`, scoped in `CoxeterSystem.Parabolic`, and covering characterization).
3. The parabolic Hecke projection `parabolicHeckeProj`, parabolic bar involution `parabolicHeckeBar`, and parabolic Soergel $R$-Laurent polynomials `parabolicSoergelRPoly` with their coset-sum expansion, bar-inversion duality, and orthogonality identity.

**Main declarations**

- `CoxeterSystem.ParabolicKLType`, `CoxeterSystem.ParabolicKLType.dual`, `CoxeterSystem.ParabolicKLType.soergelEigenvalue`, `CoxeterSystem.ParabolicKLType.rPolyWeight`, `CoxeterSystem.ParabolicKLType.recurrenceFactor`.
- `CoxeterSystem.minCosetRepBruhatIic`, `CoxeterSystem.minCosetRepBruhatIcc`, `CoxeterSystem.instOrderBotMinCosetRep`, `CoxeterSystem.instLocallyFiniteOrderMinCosetRep`, `CoxeterSystem.minCosetRep_covBy_iff`, `CoxeterSystem.instGradeMinOrderNatMinCosetRep`.
- `CoxeterSystem.parabolicHeckeProj`, `CoxeterSystem.parabolicHeckeBar`, `CoxeterSystem.parabolicSoergelRPoly`, `CoxeterSystem.parabolicSoergelRPoly_eq_sum`, `CoxeterSystem.invert_parabolicSoergelRPoly`, `CoxeterSystem.sum_parabolicSoergelRPoly_mul_invert`.

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Deodhar 1987](https://doi.org/10.1016/0021-8693(87)90232-8), *On some geometric aspects of Bruhat orderings II. The parabolic analogue of Kazhdan-Lusztig polynomials*


### Deodhar Parabolic $R$-Polynomials and the Parabolic Bruhat $P$-Kernel

`PaperLib.RepresentationTheory.KazhdanLusztig.Parabolic.RPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/Parabolic/RPolynomial.lean) · 16 public theorems · 2 definitions · 467 lines

Flags: 1 formalization caveat

For any Coxeter system `cs : CoxeterSystem M W`, any standard parabolic subset `J : Set B`, and Deodhar's parameter $x \in \{-1, q\}$, this module defines Deodhar's parabolic $R$-polynomials $R^{J, x}_{u, v}(q) \in \mathbb{Z}[q]$ (`CoxeterSystem.parabolicRPoly`), establishes their support and degree bounds, empty-parabolic specialization, evaluation at $q = v^2$, grade-reflection duality between $x = q$ and $x = -1$, ordinary and parabolic three-case left recurrences, and realizes $R^{J, x}$ as a two-sided Stanley $P$-kernel `CoxeterSystem.parabolicBruhatPKernel` on the graded Bruhat poset `cs.MinCosetRep J`.

**Main declarations**

- `CoxeterSystem.parabolicRPoly`, `CoxeterSystem.parabolicRPoly_eq_sum_bruhatIccFinset`, `CoxeterSystem.parabolicRPoly_empty`, `CoxeterSystem.eval₂_T_two_parabolicRPoly`, `CoxeterSystem.reflect_parabolicRPoly`.
- `CoxeterSystem.bruhatRPoly_simple_mul`, `CoxeterSystem.parabolicRPoly_simple_mul`.
- `CoxeterSystem.parabolicBruhatPKernel`, `CoxeterSystem.isPKernel_parabolicBruhatPKernel`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Deodhar 1987](https://doi.org/10.1016/0021-8693(87)90232-8), *On some geometric aspects of Bruhat orderings II. The parabolic analogue of Kazhdan-Lusztig polynomials*; [Stanley 1992](https://doi.org/10.2307/2152711), *Subdivisions and Local h-Vectors*


### Weight Compositions, Dominance Orders, and Horizontal-Cut Block-Shifted Partitions

`PaperLib.RepresentationTheory.KazhdanLusztig.WeightPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KazhdanLusztig/WeightPartition.lean) · 72 public theorems · 30 definitions · 800 lines

Flags: 3 formalization caveats

This module develops weak weight compositions, ordered weight partitions, partial-sum dominance orders, canonical `Nat.Partition` and `YoungDiagram` equivalences (bridging directly to `Nat.Partition.Dominates` in `TauCeti`), adjacent-row raising operations, and Lyle–Mathas / Donkin horizontal-cut block-shifted partitions:

1. **Weight compositions and adjacent-row raising (`WeightComp`, `raisedWeightComp`)**: weak compositions `WeightComp n` represented by nonnegative part lists summing to `n`, partial-sum dominance `WeightComp.Dominates`, strict `Composition` embedding, nontriviality and non-tautology witnesses, and adjacent-row raising `raisedWeightComp`.
2. **Ordered weight partitions and `YoungDiagram` / `TauCeti` dominance bridges (`WeightPart`, `WeightPart.toYoungDiagram_dominates_iff`, `WeightPart.toPartition_dominates_iff`)**: ordered partitions `WeightPart n` with canonical equivalences `WeightPart.equivPartition : WeightPart n ≃ Nat.Partition n` and `WeightPart.equivYoungDiagram : WeightPart n ≃ {μ : YoungDiagram // μ.card = n}`, direct compatibility `ξ.toPartition.Dominates μ.toPartition ↔ ξ.Dominates μ` with `Nat.Partition.Dominates` from `TauCeti.Combinatorics.Enumerative.Partition.Dominance`, and antisymmetry `WeightPart.Dominates.antisymm`.
3. **Horizontal-cut block-shifted partitions (`blockShiftSize`, `blockAlpha`, `blockBeta`)**: Lyle–Mathas / Donkin source and target partitions of size `2 * n + μ.length * ξ.part 0` for `ξ.Dominates μ`, their closed-form length and part formulas, and dominance preservation `blockBeta_dominates_blockAlpha` (and `toPartition_blockBeta_dominates_blockAlpha`).

**Main declarations**

- `WeightComp`, `WeightComp.ofComposition`, `WeightComp.length`, `WeightComp.part`, `WeightComp.Dominates`, `raisedWeightComp`: weak compositions of `n`, dominance, and adjacent-row raising operations.
- `WeightPart`, `WeightPart.equivPartition`, `WeightPart.toYoungDiagram`, `WeightPart.equivYoungDiagram`, `WeightPart.Dominates`, `WeightPart.toYoungDiagram_dominates_iff`, `WeightPart.toPartition_dominates_iff`, `WeightPart.Dominates.antisymm`: ordered partitions of `n`, canonical `Nat.Partition` and `YoungDiagram` bijections, and direct bridges to `YoungDiagram` and `TauCeti` dominance.
- `blockShiftSize`, `blockAlpha`, `blockBeta`, `blockBeta_dominates_blockAlpha`, `toPartition_blockBeta_dominates_blockAlpha`: horizontal-cut block-shifted partitions and dominance preservation.

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Donkin 1998](https://doi.org/10.1017/cbo9780511600708), *The q-Schur Algebra*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Lyle & Mathas 2010](https://doi.org/10.1007/s10801-010-0222-z), *Carter–Payne homomorphisms and Jantzen filtrations*


