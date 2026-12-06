# Linear Group

Area `PaperLib.RepresentationTheory.LinearGroup` of DeepMind's PaperLib: 5 modules, 230 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CollineationSchur` | 57 | Invariant Subspaces, Irreducible Linear Groups, Collineation Quotients, and Schur's Lemma |
| `FrobeniusLang` | 66 | Entrywise Frobenius Endomorphisms, Fixed Subgroups, and Lang–Steinberg on $\mathrm{GL}$ |
| `TracelessCartan` | 41 | Special Linear Traceless Matrices, Cartan Submodules, and Linear Irreducibility |
| `TransvectionBireflection` | 10 | Transvection and Bireflection Subgroups: Base Cases and Sharpness Witnesses |
| `TransvectionBireflection/Basic` | 56 | Transvection and Bireflection Subgroups: Predicates, Classical Subgroups, and Models |

### Invariant Subspaces, Irreducible Linear Groups, Collineation Quotients, and Schur's Lemma

`PaperLib.RepresentationTheory.LinearGroup.CollineationSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LinearGroup/CollineationSchur.lean) · 57 public theorems · 11 definitions · 694 lines

Let $V$ be a module over a semiring or commutative semiring $K$, and let $G \le \mathrm{GL}_K(V)$ (`Subgroup (V ≃ₗ[K] V)`) be a subgroup of $K$-linear automorphisms of $V$. This module develops $G$-invariant submodules (`Submodule.IsInvariant`), irreducible linear groups (`Subgroup.IsIrreducibleLinearGroup`), the ambient and subgroup-restricted central scalar subgroups (`LinearEquiv.ambientScalarSubgroup`, `Subgroup.scalarSubgroup`) built on `DistribMulAction.toModuleAut`, the projective collineation homomorphism and collineation group (`Subgroup.collineationHom`, `Subgroup.restrictedCollineationHom`, `Subgroup.collineationSubgroup`), the canonical quotient isomorphism $G / G_{\mathrm{scal}} \simeq G_{\mathrm{coll}}$, Schur's lemma identifying $G_{\mathrm{scal}} = Z(G)$ for irreducible linear groups on finite-dimensional vector spaces over algebraically closed fields, and dihedral reflection witnesses on $\mathbb{C}^2$.

**Main declarations**

- `Submodule.IsInvariant`, `Subgroup.IsIrreducibleLinearGroup`: $G$-invariant submodules and irreducible linear subgroups $G \le \mathrm{GL}_K(V)$ over an arbitrary semiring $K$.
- `LinearEquiv.ambientScalarSubgroup`, `Subgroup.scalarSubgroup`: the ambient scalar subgroup $\{c \cdot \mathrm{id}_V \mid c \in K^\times\} \le \mathrm{GL}_K(V)$ via `DistribMulAction.toModuleAut` and its pullback $G_{\mathrm{scal}} \le G$.
- `Subgroup.collineationHom`, `Subgroup.restrictedCollineationHom`, `Subgroup.collineationSubgroup`: the collineation action of $\mathrm{GL}_K(V)$ and $G$ by order automorphisms on `Submodule K V`.
- `LinearEquiv.mem_ambientScalarSubgroup_iff_forall_span_singleton`, `LinearEquiv.ambientScalarSubgroup_eq_ker_collineationHom`, `Subgroup.scalarSubgroup_eq_ker_restrictedCollineationHom`, `Subgroup.quotientScalarSubgroupMulEquivCollineationSubgroup`, `Subgroup.natCard_eq_natCard_collineationSubgroup_mul_scalarSubgroup`: characterization of scalar automorphisms as line-preserving automorphisms over a field, identification of the collineation kernel, and the first isomorphism $G / G_{\mathrm{scal}} \simeq* G_{\mathrm{coll}}$.
- `Subgroup.eigenspace_isInvariant_of_commute`, `Subgroup.eq_toModuleAut_of_isIrreducibleLinearGroup_of_hasEigenvalue`, `Subgroup.scalarSubgroup_eq_center_of_isIrreducibleLinearGroup`, `Subgroup.natCard_eq_natCard_collineationSubgroup_mul_center`: Schur's lemma identifying $G_{\mathrm{scal}} = Z(G)$ for irreducible linear groups over algebraically closed fields.
- `LinearEquiv.coordSwapFinTwo`, `LinearEquiv.signReflectFinTwo`, `Subgroup.dihedralFinTwo`, `Subgroup.isIrreducibleLinearGroup_dihedralFinTwo`, `Subgroup.not_isIrreducibleLinearGroup_closure_signReflectFinTwo`: dihedral reflection witnesses on $\mathrm{Fin}\,2 \to \mathbb{C}$.

**Sources**: Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Entrywise Frobenius Endomorphisms, Fixed Subgroups, and Lang–Steinberg on $\mathrm{GL}$

`PaperLib.RepresentationTheory.LinearGroup.FrobeniusLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LinearGroup/FrobeniusLang.lean) · 66 public theorems · 18 definitions · 948 lines

This module bridges `TauCeti.LinearAlgebra.Matrix.GeneralLinearGroup.Frobenius`, `TauCeti.Algebra.CharP.Frobenius.Fixed`, and `TauCeti.GroupTheory.FixedSubgroup` to develop entrywise $p^n$-power Frobenius endomorphisms `Matrix.GeneralLinearGroup.frobeniusEnd` on $\mathrm{GL}_\iota(R)$ in exponential characteristic $p$, Frobenius twists of representations, the fixed subgroup `Matrix.GeneralLinearGroup.frobeniusFixedSubgroup` and its isomorphism with $\mathrm{GL}_\iota(\mathbb{F}_{p^n})$, unconditional Lang–Steinberg surjectivity for `Matrix.GeneralLinearGroup.langMap`, and the $\mathbb{F}_{p^n}$-rationality criterion for Frobenius-twist-similar representations.

**Main declarations**

- `Matrix.GeneralLinearGroup.frobeniusEnd`, `MonoidHom.frobeniusTwist`, `ContinuousMonoidHom.frobeniusTwist`: entrywise $p^n$-power Frobenius endomorphisms and twists.
- `Matrix.GeneralLinearGroup.frobeniusFixedSubgroup`, `GaloisField.toIsAlgClosedRingHom`, `GaloisField.range_ringHom_eq`, `Matrix.GeneralLinearGroup.frobeniusFixedSubgroup_eq_range_map`, `Matrix.GeneralLinearGroup.galoisFieldMulEquivFrobeniusFixedSubgroup`, `Matrix.GeneralLinearGroup.finite_frobeniusFixedSubgroup`: fixed subgroup via `TauCeti.fixedSubgroup` and its identification with $\mathrm{GL}_\iota(\mathbb{F}_{p^n})$.
- `Matrix.GeneralLinearGroup.langMap`, `Matrix.GeneralLinearGroup.langMap_inv_eq_commutatorMap`, `Matrix.GeneralLinearGroup.surjective_langMap`, `Matrix.GeneralLinearGroup.surjective_commutatorMap_frobeniusEnd`, `Matrix.GeneralLinearGroup.exists_inv_mul_frobeniusEnd_eq`: Lang–Steinberg map and surjectivity.
- `MonoidHom.IsFrobeniusTwistConj`, `Matrix.GeneralLinearGroup.exists_frobeniusEnd_eq_conj_iff_exists_map_galoisField`, `Matrix.GeneralLinearGroup.exists_frobeniusEnd_eq_conj_iff_exists_continuousMonoidHom`: Frobenius-twist rationality and rank-$2$ witnesses over $\overline{\mathbb{F}}_2$.

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Lang 1956](https://doi.org/10.2307/2372673), *Algebraic Groups Over Finite Fields*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### Special Linear Traceless Matrices, Cartan Submodules, and Linear Irreducibility

`PaperLib.RepresentationTheory.LinearGroup.TracelessCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LinearGroup/TracelessCartan.lean) · 41 public theorems · 8 definitions · 616 lines

For a finite index type $\iota$ and a commutative ring $R$, the special linear Lie algebra $\mathfrak{sl}_\iota(R)$ (`LieAlgebra.SpecialLinear.sl ι R`) of traceless $\iota \times \iota$ matrices contains the diagonal Cartan $R$-submodule $\mathfrak{h}_\iota(R)$ (`Matrix.tracelessDiagSubmodule ι R`), defined as the image under `Matrix.diagonalLinearMap` of the zero-sum coordinate submodule $Z_\iota(R) \le R^\iota$ (`Matrix.tracelessDiagCoordSubmodule ι R`, with alias `Matrix.zeroSumSubmodule ι R`), which is factored onto the canonical symmetric-group augmentation submodule `Equiv.Perm.zeroSumSubmodule` via `Fintype.equivFin ι`.

**Main declarations**

- `Matrix.tracelessDiagCoordSubmodule`, `Matrix.zeroSumSubmodule`, `Matrix.tracelessDiagCoordSubmodule_eq_comap_equiv`, `Matrix.zeroSumSubmodule_fin_eq`, `Matrix.zeroSumSubmoduleEquivPerm`: the zero-sum coordinate submodule $Z_\iota(R) \le R^\iota$ factored onto `Equiv.Perm.zeroSumSubmodule`, its alias, and canonical reindexing bridges.
- `Matrix.tracelessDiagSubmodule`, `Matrix.zeroSumEquivTracelessDiag`, `Matrix.tracelessDiagSubmodule_le_sl`: the traceless diagonal Cartan submodule $\mathfrak{h}_\iota(R) \le \mathfrak{sl}_\iota(R)$ and its canonical $R$-linear isomorphism with $Z_\iota(R)$.
- `Matrix.zeroSumEntryEquiv`, `Matrix.instModuleFreeZeroSumSubmodule`, `Matrix.instModuleFiniteZeroSumSubmodule`, `Matrix.instModuleFreeTracelessDiagSubmodule`, `Matrix.instModuleFiniteTracelessDiagSubmodule`: coordinate isomorphism with $\{i : \iota // i \neq i_0\} \to R$ and finite-free module instances over any commutative ring.
- `Matrix.traceLinearMap_comp_diagonalLinearMap_surjective`, `Matrix.traceLinearMap_surjective`, `Matrix.finrank_zeroSumSubmodule`, `Matrix.finrank_tracelessDiagSubmodule`, `Matrix.finrank_sl_sub_finrank_tracelessDiagSubmodule`: trace surjectivity, Cartan ranks $|\iota| - 1$, and root-space codimension $|\iota|^2 - |\iota|$ under `StrongRankCondition R`.
- `Module.End.IsSetInvariant`, `Module.End.isSetInvariant_iff_forall_mem_invtSubmodule`, `Module.End.subset_familyInvariant_iff`, `Module.End.IsLinearIrreducible`, `Module.End.IsLinearIrreducible.mono`: endomorphism-family invariance and linear irreducibility over semirings.
- `Module.End.isSetInvariant_ker_sub_smul_id`, `Module.End.IsLinearIrreducible.eq_smul_id_of_commutes`: eigenspace invariance and Schur centrality over commutative rings.
- `Module.End.isLinearIrreducible_univ_fin`, `Module.End.isSetInvariant_singleton_proj_smulRight_span_single_finTwo`, `Module.End.not_isSetInvariant_univ_span_single_finTwo`, `Module.End.not_isLinearIrreducible_singleton_proj_smulRight_finTwo`: examples of irreducible and reducible endomorphism families over arbitrary fields.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Transvection and Bireflection Subgroups: Base Cases and Sharpness Witnesses

`PaperLib.RepresentationTheory.LinearGroup.TransvectionBireflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LinearGroup/TransvectionBireflection.lean) · 10 public theorems · 18 definitions · 1,298 lines

Unconditional (under standard Lean axioms) elementary shear witnesses over arbitrary fields, low-dimensional base cases for McLaughlin's binary transvection theorem (`d = 0, 1, 2, 3`) and the Guralnick–Saxl binary bireflection theorem (`d = 1, 2`), and the irreducibility sharpness counterexample at `d = 3`, built on `PaperLib.RepresentationTheory.LinearGroup.TransvectionBireflection.Basic`.

**Main declarations**

- `PaperLib.Matrix.GeneralLinearGroup.shearFinTwo`, `PaperLib.Matrix.GeneralLinearGroup.shearFinTwo_val`, `PaperLib.Matrix.GeneralLinearGroup.isTransvection_shearFinTwo`, `PaperLib.Matrix.GeneralLinearGroup.not_isMonomial_shearFinTwo`.
- `PaperLib.Matrix.GeneralLinearGroup.mcLaughlinBinaryTransvectionAt_zero`, `PaperLib.Matrix.GeneralLinearGroup.mcLaughlinBinaryTransvectionAt_one`, `PaperLib.Matrix.GeneralLinearGroup.mcLaughlinBinaryTransvectionAt_two`, `PaperLib.Matrix.GeneralLinearGroup.mcLaughlinBinaryTransvectionAt_three`.
- `PaperLib.Matrix.GeneralLinearGroup.guralnickSaxlBinaryBireflectionAt_one`, `PaperLib.Matrix.GeneralLinearGroup.guralnickSaxlBinaryBireflectionAt_two`.
- `PaperLib.Matrix.GeneralLinearGroup.shearFinThree`, `PaperLib.Matrix.GeneralLinearGroup.exists_transvection_generated_not_mcLaughlin_fin_three`.

**Literature-linked results**

- *theorem, close match* — Elementary shear transvection/non-monomiality witnesses, low-dimensional base cases of McLaughlin's binary transvection classification (d = 0, 1, 2, 3) and the Guralnick-Saxl binary bireflection classification (d = 1, 2), and the reducible sharpness counterexample in GL_3(F_2). (9 declarations; McLaughlin 1967; McLaughlin 1969; Guralnick & Saxl 2003)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [McLaughlin 1967](https://doi.org/10.1007/bf01898827), *Some groups generated by transvections*; [McLaughlin 1969](https://doi.org/10.1215/ijm/1256053741), *Some subgroups of SL_n(F_2)*; [Guralnick & Saxl 2003](https://doi.org/10.1016/s0021-8693(03)00182-0), *Generation of finite almost simple groups by conjugates*


### Transvection and Bireflection Subgroups: Predicates, Classical Subgroups, and Models

`PaperLib.RepresentationTheory.LinearGroup.TransvectionBireflection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LinearGroup/TransvectionBireflection/Basic.lean) · 56 public theorems · 25 definitions · 929 lines

Domain-agnostic predicates for linear-group actions, transvections, monomial matrices, imprimitivity systems, and tensor-decomposition preservation on `Fin d → K`, together with classical subgroups over arbitrary commutative rings and fields (special linear, bilinear/symplectic isometry, orthogonal, characteristic-two Dickson-kernel, and fully deleted permutation subgroups), the `ZMod 2` plus/minus quadratic-form type dichotomy, and the concrete exceptional subgroup `Alt(7) ≤ GL_4(2)`. All results hold unconditionally under standard Lean axioms.

**Main declarations**

- Core actions, transvections, and decompositions (`PaperLib.Matrix.GeneralLinearGroup`): `toLinearEquiv`, `conjSubgroup`, `fixedPointSubspace`, `IsMonomial`, `IsIrreducible`, `isIrreducible_iff_isIrreducibleLinearGroup`, `residualRank`, `IsTransvection`, `slSubfield`, `HasImprimitivitySystem`, `PreservesTensorDecomposition`, `HasStandardBireflectionFixedSpaces`.
- Classical and permutation-module subgroups (`PaperLib.Matrix.GeneralLinearGroup`): `linearSubgroupToGL`, `specialLinearSubgroup`, `symplecticSubgroup`, `orthogonalSubgroup`, `omegaSubgroup`, `symFullyDeletedSubgroup`, `altFullyDeletedSubgroup`, `symplecticSubgroup_le_specialLinearSubgroup_of_isAlt`, `omegaSubgroup_le_orthogonalSubgroup`.
- Binary quadratic-form types and `Alt(7) ≤ GL_4(2)` (`PaperLib.Matrix.GeneralLinearGroup`): `IsPlusTypeZMod2`, `IsMinusTypeZMod2`, `isPlusTypeZMod2_or_isMinusTypeZMod2_of_polarBilin_nondegenerate`, `not_isPlusTypeZMod2_and_isMinusTypeZMod2`, `alt7GenAMatZMod2`, `alt7GenBMatZMod2`, `alt7GenAZMod2`, `alt7GenBZMod2`, `alt7SubgroupZMod2`.

**Literature-linked results**

- *theorem, close match* — Conjugation invariance, imprimitivity dimension obstruction, symplectic determinant-one inclusion, F_2 plus/minus dichotomy and disjointness, and Alt(7) generator orders. (15 declarations; Grove 2001; McLaughlin 1969; Guralnick & Saxl 2003)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [McLaughlin 1967](https://doi.org/10.1007/bf01898827), *Some groups generated by transvections*; [McLaughlin 1969](https://doi.org/10.1215/ijm/1256053741), *Some subgroups of SL_n(F_2)*; [Guralnick & Saxl 2003](https://doi.org/10.1016/s0021-8693(03)00182-0), *Generation of finite almost simple groups by conjugates*


