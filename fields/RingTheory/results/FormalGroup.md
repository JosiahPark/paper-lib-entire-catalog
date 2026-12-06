# Formal Group

Area `PaperLib.RingTheory.FormalGroup` of DeepMind's PaperLib: 16 modules, 797 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClassGroup/Presentation` | 67 | Relation Matrices, Determinant Bounds, and Relation-Lattice Functoriality |
| `ClassGroup/RelativeNorm` | 53 | Relative Norm Functoriality, Capitulation Torsion, and Coprime-Degree Splitting |
| `DieudonneModule/Basic` | 80 | Semilinear Dieudonné Modules, Morphisms, Equivalences, and Submodules |
| `DieudonneModule/Honda` | 34 | Cyclic Honda Dieudonné Modules and Separating Witnesses |
| `DieudonneModule/Isocrystal` | 32 | Witt-Vector Dieudonné Modules, Rationalization, and Rank-One Slope Classification |
| `GroupRing/Basic` | 43 | Formal Group Ring Carrier, Duality Pairing, and Divided-Power Coalgebra |
| `GroupRing/HopfAlgebra` | 11 | Formal Group Ring Hopf Algebra Structure, Commutativity, and Witnesses |
| `GroupRing/Multiplication` | 21 | Formal-Group Multiplication, Ring Structure, and Substitution Transport |
| `GroupRingHom` | 65 | Cartier Bialgebra Equivalence, Primitives, and Group Ring Specializations |
| `HeightTwoStabilizer` | 132 | Height-Two Morava Stabilizer Algebras, Devinatz–Hopkins Recursions, and Cartier Actions |
| `Honda` | 22 | Honda Formal Group Models and Integral Height Realization |
| `HondaRecurrence` | 13 | Honda Parameter Support, Logarithm Shift Recurrence, and Characteristic-`p` Order |
| `Landweber` | 48 | Landweber Regular Sequences, Prime Height Ideals, and Exact Modules |
| `LogarithmRigidity` | 59 | Logarithm Rigidity for $\mathbb{G}_m \to \mathbb{G}_a$ and Rezk's $p$-Adic Logarithm |
| `MultiplicativeSeries` | 65 | Multiplicative $[m]$-Series, Prime-Power Binomial Valuations, and Cyclotomic Factorizations |
| `Verschiebung` | 52 | Verschiebung Homomorphisms, Hasse Invariants, and Ordinary Formal Groups |

### Relation Matrices, Determinant Bounds, and Relation-Lattice Functoriality

`PaperLib.RingTheory.FormalGroup.ClassGroup.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/ClassGroup/Presentation.lean) · 67 public theorems · 4 definitions · 888 lines

This module extends `TauCeti.RingTheory.ClassGroup.Presentation` with functoriality of presentations and relation lattices under ideal extension and relative norm, integer relation matrices and their column lattices, determinant divisibility and exactness theorems for square relation matrices, unimodular principality criteria, and explicit nontrivial witnesses over $\mathbb{Z}$ and $\mathbb{Z}[\sqrt{-5}]$, proved unconditionally under standard Lean axioms:

1. **Functoriality of Presentations and Relation Lattices**: Along any torsion-free extension of Dedekind domains $R \to S$, `ClassGroup.extendedHom R S` intertwines `ClassGroup.presentation I` with `ClassGroup.presentation (extendedIdeal R S ∘ I)` and maps `ClassGroup.relationLattice I` into `ClassGroup.relationLattice (extendedIdeal R S ∘ I)` (`PaperLib.ClassGroup.toMul_presentation_extendedIdeal`, `PaperLib.ClassGroup.presentation_extendedIdeal_apply`, `PaperLib.ClassGroup.relationLattice_le_extendedIdeal`, `PaperLib.ClassGroup.mem_relationLattice_extendedIdeal_of_mem`). Likewise, along any module-finite torsion-free extension $S / R$ of Dedekind domains, `ClassGroup.relNorm R` intertwines `ClassGroup.presentation J` with `ClassGroup.presentation (Ideal.relNorm0 R ∘ J)` and carries `ClassGroup.relationLattice J` into `ClassGroup.relationLattice (Ideal.relNorm0 R ∘ J)` (`PaperLib.ClassGroup.toMul_presentation_relNorm0`, `PaperLib.ClassGroup.presentation_relNorm0_apply`, `PaperLib.ClassGroup.relationLattice_le_relNorm0`, `PaperLib.ClassGroup.mem_relationLattice_relNorm0_of_mem`).
2. **Column Lattices and Relation Matrices**: For an integer matrix $A \in M_{\iota \times \kappa}(\mathbb{Z})$ over a finite column index type $\kappa$, `PaperLib.ClassGroup.relationMatrixSpan A` is the $\mathbb{Z}$-submodule image of `Matrix.mulVecLin A`, equal to the $\mathbb{Z}$-span of the columns of $A$ (`PaperLib.ClassGroup.relationMatrixSpan_eq_span_range_col`, `PaperLib.ClassGroup.col_mem_relationMatrixSpan`, `PaperLib.ClassGroup.relationMatrixSpan_le_iff`). The predicate `PaperLib.ClassGroup.IsRelationMatrix I A` expresses that every column of $A$ is a multiplicative relation $\prod_i [I_i]^{A_{i, j}} = 1$ in $\mathrm{Cl}(R)$ (`PaperLib.ClassGroup.isRelationMatrix_iff`), closed under matrix linear combinations, right multiplication (`PaperLib.ClassGroup.IsRelationMatrix.mul_right`), ideal extension (`PaperLib.ClassGroup.IsRelationMatrix.extendedIdeal`), and relative norm (`PaperLib.ClassGroup.IsRelationMatrix.relNorm0`).
3. **Determinant Divisibility, Finiteness, and Exactness**: For any square integer matrix $A \in M_{\iota \times \iota}(\mathbb{Z})$, its column lattice has additive subgroup index $\lvert \det A \rvert$ (`PaperLib.ClassGroup.index_relationMatrixSpan`); when $A$ is a relation matrix for a generating family $I$, the relative index identity $[\Lambda(I) : L_{\mathrm{col}}(A)] \cdot \lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}} = \lvert \det A \rvert$ (`PaperLib.ClassGroup.relIndex_mul_natCard_of_isRelationMatrix`) and divisibility $\lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}} \mid \lvert \det A \rvert$ (`PaperLib.ClassGroup.natCard_dvd_natAbs_det_of_isRelationMatrix`) hold unconditionally. When in addition $\det A \ne 0$, left multiplication `Matrix.mulVecLin A` is injective (`PaperLib.ClassGroup.mulVecLin_injective_of_det_ne_zero`), the column-lattice index is at least $1$ (`PaperLib.ClassGroup.one_le_index_relationMatrixSpan_of_det_ne_zero`), $\mathrm{Cl}(R)$ is finite (`PaperLib.ClassGroup.finite_of_isRelationMatrix_of_det_ne_zero`), $1 \le \lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}} \le \lvert \det A \rvert$ (`PaperLib.ClassGroup.one_le_natCard_of_isRelationMatrix`, `PaperLib.ClassGroup.natCard_le_natAbs_det_of_isRelationMatrix`), and equality $\lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}} = \lvert \det A \rvert$ holds if and only if $L_{\mathrm{col}}(A) = \Lambda(I)$ (`PaperLib.ClassGroup.natCard_eq_natAbs_det_iff_relationMatrixSpan_eq`).
4. **Unimodular Relation Matrices and Explicit Witnesses**: A square integer matrix $A$ spans $\mathbb{Z}^\iota$ if and only if $\det A \in \mathbb{Z}^\times$ (`PaperLib.ClassGroup.relationMatrixSpan_eq_top_iff`), so any unimodular relation matrix forces $\Lambda(I) = \top$, principality of every $I_i$, and—under generation—triviality of $\mathrm{Cl}(R)$ and `IsPrincipalIdealRing R` (`PaperLib.ClassGroup.isPrincipal_of_isRelationMatrix_of_isUnit_det`, `PaperLib.ClassGroup.isPrincipalIdealRing_of_isRelationMatrix_of_isUnit_det`). Explicit singleton families over $\mathbb{Z}$ (`PaperLib.ClassGroup.intTwoIdealFamily`) and $\mathbb{Z}[\sqrt{-5}]$ (`PaperLib.ClassGroup.sqrtNegFivePrimeTwoFamily`) provide active `[Nontrivial]` positive and negative witnesses for both unimodular and non-unimodular exact relation matrices.

**Main definitions**

- `PaperLib.ClassGroup.relationMatrixSpan`: the column lattice $L_{\mathrm{col}}(A)$ of an integer matrix $A \in M_{\iota \times \kappa}(\mathbb{Z})$ as a $\mathbb{Z}$-submodule of $\mathbb{Z}^\iota$.
- `PaperLib.ClassGroup.IsRelationMatrix`: predicate stating that the column lattice of $A$ is contained in `ClassGroup.relationLattice I`.
- `PaperLib.ClassGroup.intTwoIdealFamily`: the singleton nonzero-ideal family $I_0 = 2\mathbb{Z}$ over $\mathbb{Z}$.
- `PaperLib.ClassGroup.sqrtNegFivePrimeTwoFamily`: the singleton nonzero-ideal family $I_0 = (2, \sqrt{-5} - 1)$ over $\mathbb{Z}[\sqrt{-5}]$.

**Main results**

- `PaperLib.ClassGroup.toMul_presentation_extendedIdeal`, `PaperLib.ClassGroup.relationLattice_le_extendedIdeal`, `PaperLib.ClassGroup.toMul_presentation_relNorm0`, `PaperLib.ClassGroup.relationLattice_le_relNorm0`: functoriality of presentations and relation lattices under ideal extension and relative norm.
- `PaperLib.ClassGroup.isRelationMatrix_iff`, `PaperLib.ClassGroup.IsRelationMatrix.mul_right`, `PaperLib.ClassGroup.IsRelationMatrix.extendedIdeal`, `PaperLib.ClassGroup.IsRelationMatrix.relNorm0`: characterization and functoriality of integer relation matrices.
- `PaperLib.ClassGroup.mulVecLin_injective_of_det_ne_zero`, `PaperLib.ClassGroup.index_relationMatrixSpan`, `PaperLib.ClassGroup.relIndex_mul_natCard_of_isRelationMatrix`, `PaperLib.ClassGroup.finite_of_isRelationMatrix_of_det_ne_zero`, `PaperLib.ClassGroup.natCard_dvd_natAbs_det_of_isRelationMatrix`, `PaperLib.ClassGroup.natCard_eq_natAbs_det_iff_relationMatrixSpan_eq`: determinant index formula, finiteness, divisibility, and exactness criterion.
- `PaperLib.ClassGroup.relationMatrixSpan_eq_top_iff`, `PaperLib.ClassGroup.isPrincipal_of_isRelationMatrix_of_isUnit_det`, `PaperLib.ClassGroup.subsingleton_of_isRelationMatrix_of_isUnit_det`, `PaperLib.ClassGroup.isPrincipalIdealRing_of_isRelationMatrix_of_isUnit_det`: unimodular relation-matrix criteria.
- `PaperLib.ClassGroup.isRelationMatrix_sqrtNegFivePrimeTwoFamily_two`, `PaperLib.ClassGroup.not_isRelationMatrix_sqrtNegFivePrimeTwoFamily_one`, `PaperLib.ClassGroup.relationMatrixSpan_eq_relationLattice_sqrtNegFivePrimeTwoFamily`: explicit nontrivial witnesses over $\mathbb{Z}$ and $\mathbb{Z}[\sqrt{-5}]$.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1996](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Relative Norm Functoriality, Capitulation Torsion, and Coprime-Degree Splitting

`PaperLib.RingTheory.FormalGroup.ClassGroup.RelativeNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/ClassGroup/RelativeNorm.lean) · 53 public theorems · 3 definitions · 925 lines

This module develops functoriality, capitulation-kernel torsion bounds, coprime-order injectivity, and coprime-degree direct-product splittings for the relative norm and extended relative norm on ideal class groups of Dedekind domains, proved unconditionally under standard Lean axioms:

1. **Identity, Tower Transitivity, and Prime Inertia Evaluation**: Over any Dedekind domain $R$, both the nonzero-ideal relative norm $N_{R/R}^0$ and the class-group relative norm $N_{R/R}$ equal the identity homomorphism (`PaperLib.Ideal.relNorm_self`, `PaperLib.Ideal.relNorm0_self`, `PaperLib.ClassGroup.relNorm_self`). Along any scalar tower $R \to S \to T$ of module-finite torsion-free extensions of Dedekind domains, both $N_{S/R}^0$ and $N_{S/R}$ compose transitively (`PaperLib.Ideal.relNorm0_relNorm0`, `PaperLib.Ideal.relNorm0_comp`, `PaperLib.ClassGroup.relNorm_relNorm`, `PaperLib.ClassGroup.relNorm_comp`). When $\mathrm{Frac}(S) / \mathrm{Frac}(R)$ is separable, every height-one prime $\mathfrak{P} \in \mathrm{Spec}^1(S)$ lying over $\mathfrak{p} = \mathfrak{P} \cap R$ satisfies $N_{S/R}([\mathfrak{P}]) = [\mathfrak{p}]^{f(\mathfrak{P} \mid \mathfrak{p})}$ (`PaperLib.ClassGroup.relNorm_classGroupMk`, `PaperLib.ClassGroup.relNorm_classGroupMk_of_inertiaDeg_eq_one`).
2. **Functoriality of the Extended Relative Norm Composite**: Along identity and outer-ring specializations, `ClassGroup.extendedRelNormHom` recovers `ClassGroup.relNorm` and the degree power endomorphism (`PaperLib.ClassGroup.extendedHom_self`, `PaperLib.ClassGroup.extendedHom_extendedHom`, `PaperLib.ClassGroup.extendedHom_comp`, `PaperLib.ClassGroup.extendedRelNormHom_self_left`, `PaperLib.ClassGroup.extendedRelNormHom_self_outer`). It composes on the right with `ClassGroup.extendedHom` along arbitrary torsion-free towers of integral domains $A \to B \to M$ without requiring $A$ or $B$ to be Dedekind (`PaperLib.ClassGroup.extendedRelNormHom_extendedHom`, `PaperLib.ClassGroup.extendedRelNormHom_comp_extendedHom`), and on the left with `ClassGroup.relNorm` along towers of Dedekind domains $R \to S \to M$ (`PaperLib.ClassGroup.relNorm_extendedRelNormHom`, `PaperLib.ClassGroup.relNorm_comp_extendedRelNormHom`).
3. **Capitulation Torsion and Coprime-Order Injectivity**: For any module-finite torsion-free extension $S / R$ of Dedekind domains of positive degree $d = \mathrm{rk}_R(S) = [\mathrm{Frac}(S) : \mathrm{Frac}(R)]$, every capitulating class $c \in \ker(\mathrm{ext}_{R, S})$ satisfies $c^d = 1$ and has finite order dividing $d$ (`PaperLib.ClassGroup.pow_finrank_eq_one_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.isOfFinOrder_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.orderOf_dvd_finrank_of_mem_ker_extendedHom`); elements of order coprime to $d$ cannot capitulate nontrivially (`PaperLib.ClassGroup.eq_one_of_coprime_orderOf_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.eq_of_extendedHom_eq_of_coprime_orderOf_div`), descending ideal principality from $S$ to $R$ (`PaperLib.Ideal.isPrincipal_pow_finrank_of_map_isPrincipal`, `PaperLib.Ideal.isPrincipal_of_map_isPrincipal_of_coprime_orderOf`, `PaperLib.Ideal.isPrincipal_of_ne_bot_of_map_isPrincipal_of_coprime_orderOf`, `PaperLib.Ideal.isPrincipal_of_map_isPrincipal_of_coprime_natCard`, `PaperLib.Ideal.isPrincipal_map_iff_of_coprime_natCard`).
4. **Coprime-Degree Direct-Product Splitting**: Whenever $\lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}}$ is coprime to $d = \mathrm{rk}_R(S)$ (in particular when $\mathrm{Cl}(R)$ is finite with $\gcd(\lvert \mathrm{Cl}(R) \rvert_{\mathrm{nat}}, d) = 1$), raising to the $d$-th power is an explicit group automorphism of $\mathrm{Cl}(R)$ (`PaperLib.ClassGroup.coprimePowMulEquiv`), $\mathrm{ext}_{R, S}$ is injective (`PaperLib.ClassGroup.extendedHom_injective_of_coprime`), $N_{S/R}$ is surjective (`PaperLib.ClassGroup.relNorm_surjective_of_coprime`), the normalized retraction $\rho_{S/R} = \varphi_d^{-1} \circ N_{S/R}$ (`PaperLib.ClassGroup.coprimeRelNormRetract`) splits $\mathrm{ext}_{R, S}$ with kernel $\ker(N_{S/R})$, and $\mathrm{Cl}(S)$ decomposes canonically as $\mathrm{Cl}(R) \times \ker(N_{S/R})$ (`PaperLib.ClassGroup.coprimeDegreeSplittingEquiv`), factoring $\lvert \mathrm{Cl}(S) \rvert_{\mathrm{nat}}$ (`PaperLib.ClassGroup.natCard_eq_mul_natCard_ker_relNorm`, `PaperLib.ClassGroup.natCard_dvd_of_coprime`, and `PaperLib.ClassGroup.natCard_le_of_coprime` when $\mathrm{Cl}(S)$ is finite).

**Main definitions**

- `PaperLib.ClassGroup.coprimePowMulEquiv`: $d$-th power group automorphism of `ClassGroup R` when `Nat.card (ClassGroup R)` is coprime to `d`, with Bézout inverse.
- `PaperLib.ClassGroup.coprimeRelNormRetract`: normalized relative-norm retraction $\rho_{S/R} = \varphi_d^{-1} \circ N_{S/R} : \mathrm{Cl}(S) \to^* \mathrm{Cl}(R)$.
- `PaperLib.ClassGroup.coprimeDegreeSplittingEquiv`: canonical multiplicative group isomorphism $\mathrm{Cl}(S) \simeq^* \mathrm{Cl}(R) \times \ker(N_{S/R})$.

**Main results**

- `PaperLib.Ideal.relNorm_self`, `PaperLib.Ideal.relNorm0_self`, `PaperLib.Ideal.relNorm0_self_apply`, `PaperLib.Ideal.relNorm0_relNorm0`, `PaperLib.Ideal.relNorm0_comp`, `PaperLib.ClassGroup.relNorm_self`, `PaperLib.ClassGroup.relNorm_self_apply`, `PaperLib.ClassGroup.relNorm_relNorm`, `PaperLib.ClassGroup.relNorm_comp`, `PaperLib.ClassGroup.relNorm_classGroupMk`: identity, tower transitivity, and separable height-one prime evaluation of the relative norm.
- `PaperLib.ClassGroup.extendedHom_self`, `PaperLib.ClassGroup.extendedHom_self_apply`, `PaperLib.ClassGroup.extendedHom_extendedHom`, `PaperLib.ClassGroup.extendedHom_comp`, `PaperLib.ClassGroup.extendedRelNormHom_self_left`, `PaperLib.ClassGroup.extendedRelNormHom_self_left_apply`, `PaperLib.ClassGroup.extendedRelNormHom_self_outer`, `PaperLib.ClassGroup.extendedRelNormHom_self_outer_apply`, `PaperLib.ClassGroup.extendedRelNormHom_extendedHom`, `PaperLib.ClassGroup.extendedRelNormHom_comp_extendedHom`, `PaperLib.ClassGroup.relNorm_extendedRelNormHom`, `PaperLib.ClassGroup.relNorm_comp_extendedRelNormHom`: functoriality of `ClassGroup.extendedHom` on domains and `ClassGroup.extendedRelNormHom`.
- `PaperLib.ClassGroup.pow_finrank_eq_one_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.orderOf_dvd_finrank_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.eq_one_of_coprime_orderOf_of_mem_ker_extendedHom`, `PaperLib.ClassGroup.eq_of_extendedHom_eq_of_coprime_orderOf_div`, `PaperLib.Ideal.isPrincipal_pow_finrank_of_map_isPrincipal`, `PaperLib.Ideal.isPrincipal_of_map_isPrincipal_of_coprime_orderOf`, `PaperLib.Ideal.isPrincipal_of_ne_bot_of_map_isPrincipal_of_coprime_orderOf`, `PaperLib.Ideal.isPrincipal_of_map_isPrincipal_of_coprime_natCard`, `PaperLib.Ideal.isPrincipal_map_iff_of_coprime_natCard`: capitulation-kernel torsion and principality descent.
- `PaperLib.ClassGroup.extendedHom_injective_of_coprime`, `PaperLib.ClassGroup.relNorm_surjective_of_coprime`, `PaperLib.ClassGroup.coprimeRelNormRetract_extendedHom`, `PaperLib.ClassGroup.ker_coprimeRelNormRetract`, `PaperLib.ClassGroup.natCard_eq_mul_natCard_ker_relNorm`, `PaperLib.ClassGroup.natCard_dvd_of_coprime`, `PaperLib.ClassGroup.natCard_le_of_coprime`: coprime-degree injectivity, norm surjectivity, retraction splitting, and class-number factorization.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1996](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*


### Semilinear Dieudonné Modules, Morphisms, Equivalences, and Submodules

`PaperLib.RingTheory.FormalGroup.DieudonneModule.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/DieudonneModule/Basic.lean) · 80 public theorems · 21 definitions · 797 lines

Semilinear Dieudonné $(F, V)$-modules over a commutative ring $W$ equipped with a ring endomorphism $\sigma : W \to W$ at parameter $p \in \mathbb{N}$, twisted semilinearity of Verschiebung over an automorphism $e : W \simeq_{+\ast} W$, Dieudonné homomorphisms with fixed-ring module and endomorphism algebra structures, Dieudonné equivalences, direct sums (products), invariant Dieudonné submodules, and quotient Dieudonné modules.

**Main declarations**

- `DieudonneModule`, `DieudonneModule.verschiebungSemilinear`, `DieudonneModule.instProd`.
- `DieudonneHom`, `DieudonneHom.instAddCommGroup`, `DieudonneHom.instModuleFixed`, `DieudonneHom.instModuleId`, `DieudonneHom.fixedSubmodule`, `DieudonneHom.idSubmodule`, `DieudonneHom.instRing`, `DieudonneHom.instAlgebraFixed`, `DieudonneHom.instAlgebraId`.
- `DieudonneEquiv`, `DieudonneEquiv.ofBijective`.
- `Submodule.IsDieudonneSubmodule`, `Submodule.instDieudonneModule`, `Submodule.Quotient.instDieudonneModule`, `Submodule.subtypeDieudonneHom`, `Submodule.mkQDieudonneHom`.

**Sources**: [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; Hazewinkel 1978, *Formal Groups and Applications*


### Cyclic Honda Dieudonné Modules and Separating Witnesses

`PaperLib.RingTheory.FormalGroup.DieudonneModule.Honda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/DieudonneModule/Honda.lean) · 34 public theorems · 7 definitions · 548 lines

Cyclic rank-$h$ Honda Dieudonné modules $D_{p, h}(W, e)$ over a commutative ring $W$ equipped with an automorphism $e : W \simeq_{+\ast} W$: standard $W$-basis, freeness and finrank $h$, cyclic Frobenius and Verschiebung operators with $h$-fold iterate formulas, the Verschiebung image submodule and tangent-space quotient equivalence $D_{p, h}(W, e) / \mathcal{V}_h(D_{p, h}(W, e)) \simeq_W W / p W$, rank separation across distinct positive heights, and separating witnesses for non-fixed scalar action and invariant versus non-invariant submodules.

**Main declarations**

- `HondaDieudonneModule`, `HondaDieudonneModule.equivFun`, `HondaDieudonneModule.basis`, `HondaDieudonneModule.instModuleFree`, `HondaDieudonneModule.instModuleFinite`, `HondaDieudonneModule.finrank_eq`, `HondaDieudonneModule.instDieudonneModule`.
- `HondaDieudonneModule.verschiebung_iterate_basis_zero`, `HondaDieudonneModule.frob_basis_zero`, `HondaDieudonneModule.verschiebung_iterate_self_toFun`, `HondaDieudonneModule.frob_iterate_self_toFun`, `HondaDieudonneModule.mem_range_verschiebung_iff`, `HondaDieudonneModule.verschiebungRangeSubmodule`, `HondaDieudonneModule.tangentQuotientLinearEquiv`.
- `HondaDieudonneModule.nonempty_linearEquiv_iff`, `HondaDieudonneModule.nonempty_dieudonneEquiv_iff`, `HondaDieudonneModule.isEmpty_dieudonneEquiv_of_ne`.
- `DieudonneHom.exists_smul_not_commute_frob`, `Submodule.exists_proper_isDieudonneSubmodule`, `Submodule.exists_proper_not_isDieudonneSubmodule`.

**Sources**: [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; Hazewinkel 1978, *Formal Groups and Applications*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; [Manin 1963](https://doi.org/10.1070/rm1963v018n06abeh001142), *The theory of commutative formal groups over fields of finite characteristic*


### Witt-Vector Dieudonné Modules, Rationalization, and Rank-One Slope Classification

`PaperLib.RingTheory.FormalGroup.DieudonneModule.Isocrystal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/DieudonneModule/Isocrystal.lean) · 32 public theorems · 7 definitions · 427 lines

Canonical Dieudonné module structure on $\mathbb{W}(R)$ in prime characteristic $p$, morphism and equivalence API for `WittVector.IsocrystalHom` and `WittVector.IsocrystalEquiv`, functorial rationalization $M \mapsto K(p, k) \otimes_{\mathbb{W}(k)} M$ from Dieudonné modules over $(\mathbb{W}(k), \sigma_k)$ to $F$-isocrystals over $K(p, k) = \mathrm{Frac}(\mathbb{W}(k))$, and rank-one Dieudonné–Manin slope classification.

**Main declarations**

- `WittVector.instDieudonneModule`, `WittVector.dieudonne_frob_apply`, `WittVector.dieudonne_verschiebung_apply`.
- `WittVector.IsocrystalHom.instFunLike`, `WittVector.IsocrystalHom.instLinearMapClass`, `WittVector.IsocrystalHom.id`, `WittVector.IsocrystalHom.comp`, `WittVector.IsocrystalEquiv.instEquivLike`, `WittVector.IsocrystalEquiv.instLinearEquivClass`, `WittVector.IsocrystalEquiv.refl`, `WittVector.IsocrystalEquiv.symm`, `WittVector.IsocrystalEquiv.trans`.
- `WittVector.instIsocrystalTensorProduct`, `WittVector.frobenius_tmul`, `WittVector.frobenius_symm_tmul`, `WittVector.eq_isocrystal_frobenius_of_tmul`, `WittVector.finrank_tensorProduct_self`.
- `DieudonneHom.toIsocrystalHom`, `DieudonneHom.toIsocrystalHom_id`, `DieudonneHom.toIsocrystalHom_comp`, `DieudonneEquiv.toIsocrystalEquiv`, `DieudonneEquiv.toIsocrystalEquiv_refl`, `DieudonneEquiv.toIsocrystalEquiv_trans`, `DieudonneModule.exists_standardOneDimIsocrystal_equiv`.

**Sources**: [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; Hazewinkel 1978, *Formal Groups and Applications*; [Manin 1963](https://doi.org/10.1070/rm1963v018n06abeh001142), *The theory of commutative formal groups over fields of finite characteristic*


### Formal Group Ring Carrier, Duality Pairing, and Divided-Power Coalgebra

`PaperLib.RingTheory.FormalGroup.GroupRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/GroupRing/Basic.lean) · 43 public theorems · 9 definitions · 467 lines

Let `R` be an arbitrary commutative ring and `F` an arbitrary (not necessarily commutative) one-dimensional formal group law over `R`. This module defines the carrier `F.GroupRing` (`R[F]`, or hyperalgebra) as a free `R`-module on `{β_k}_{k ∈ ℕ}`, constructs the canonical duality pairing `⟨-, -⟩ : R[F] →ₗ[R] PowerSeries R →ₗ[R] R` with two-sided nondegeneracy, equips `F.GroupRing` with its unconditionally cocommutative divided-power `R`-coalgebra structure, and identifies `PowerSeries R` with the convolution `R`-algebra `WithConv (F.GroupRing →ₗ[R] R)`.

**Main declarations**

- `FormalGroup.GroupRing`: carrier of the formal group ring `R[F]`, equipped with `AddCommGroup`, `Module R`, `Module.Free R`, `Nontrivial` (over `[Nontrivial R]`), `Coalgebra R`, and `Coalgebra.IsCocomm R`.
- `FormalGroup.GroupRing.toFinsuppLinearEquiv`, `FormalGroup.GroupRing.coeff`, `FormalGroup.GroupRing.single`, `FormalGroup.GroupRing.basisElem`, `FormalGroup.GroupRing.basis`, `FormalGroup.GroupRing.linearMap_ext`: coordinate projections, single-coordinate constructors, and the canonical `ℕ`-indexed `R`-basis `{β_k}_{k ∈ ℕ}`.
- `FormalGroup.GroupRing.pairing`, `FormalGroup.GroupRing.pairing_eq_zero_iff_left`, `FormalGroup.GroupRing.ext_pairing`, `FormalGroup.GroupRing.pairing_eq_zero_iff_right`, `FormalGroup.GroupRing.dualLinearEquiv`: canonical duality pairing `⟨β_k, f⟩ = [X^k] f(X)`, two-sided separation, and the induced `R`-linear equivalence `PowerSeries R ≃ₗ[R] (R[F] →ₗ[R] R)`.
- `FormalGroup.GroupRing.instCoalgebraStruct`, `FormalGroup.GroupRing.instCoalgebra`, `FormalGroup.GroupRing.instIsCocomm`, `FormalGroup.GroupRing.pairing_comul`, `FormalGroup.GroupRing.dualConvAlgEquiv`: divided-power coalgebra structure, product-coproduct duality, and the convolution `R`-algebra equivalence `PowerSeries R ≃ₐ[R] WithConv (R[F] →ₗ[R] R)`.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Formal Group Ring Hopf Algebra Structure, Commutativity, and Witnesses

`PaperLib.RingTheory.FormalGroup.GroupRing.HopfAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/GroupRing/HopfAlgebra.lean) · 11 public theorems · 2 definitions · 651 lines

This module establishes the `Bialgebra R` and `HopfAlgebra R` instances on `F.GroupRing` for an arbitrary (not necessarily commutative) one-dimensional formal group law `F`, proves the exact commutativity criterion `x * y = y * x ↔ F.IsComm` and unconditional antipode involutivity `S_F ∘ S_F = id` (upgrading to an involutive `R`-bialgebra automorphism `antipodeBialgEquiv` when `[F.IsComm]`), and constructs concrete commutative (`𝔾ₐ`, `𝔾ₘ` over `ℤ`) and noncommutative (`X + Y + ε X Y^2` over `DualNumber (ZMod 2)`) witnesses.

**Main declarations**

- `FormalGroup.GroupRing.instBialgebra`, `FormalGroup.GroupRing.instHopfAlgebra`: `R`-bialgebra and `R`-Hopf algebra structures on `F.GroupRing`, with antipode `antipodeLinearMap F`.
- `FormalGroup.GroupRing.antipode_eq_antipodeLinearMap`, `FormalGroup.GroupRing.antipodeLinearMap_apply`, `FormalGroup.GroupRing.antipode_basisElem`, `FormalGroup.GroupRing.pairing_antipode`: antipode API and univariate substitution transport.
- `FormalGroup.GroupRing.mul_comm_iff_isComm`: exact equivalence between commutativity of `F.GroupRing` and `F.IsComm`.
- `FormalGroup.GroupRing.antipode_antipode`, `FormalGroup.GroupRing.antipodeBialgEquiv`: unconditional involutivity `S_F ∘ S_F = id` for arbitrary `F`, upgrading under `[F.IsComm]` to an involutive `R`-bialgebra automorphism `F.GroupRing ≃ₐc[R] F.GroupRing`.
- `FormalGroup.noncommDualZMod2`, `FormalGroup.not_isComm_noncommDualZMod2`, `FormalGroup.GroupRing.exists_mul_ne_mul_noncommDualZMod2`, `FormalGroup.GroupRing.mul_comm_additive_and_multiplicative_int`: concrete noncommutative and commutative witnesses.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*


### Formal-Group Multiplication, Ring Structure, and Substitution Transport

`PaperLib.RingTheory.FormalGroup.GroupRing.Multiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/GroupRing/Multiplication.lean) · 21 public theorems · 3 definitions · 556 lines

This module defines the bivariate duality pairing `FormalGroup.GroupRing.pairing₂` on `F.GroupRing ⊗[R] F.GroupRing`, the formal-group multiplication `*` and linear antipode `antipodeLinearMap` on `F.GroupRing`, substitution transport identities for both operations, filtration and leading-binomial coordinate formulas, and the `Semiring`, `Algebra R`, `Ring`, and (under `[F.IsComm]`) `CommRing` structures on `F.GroupRing`.

**Main declarations**

- `FormalGroup.GroupRing.pairing₂`, `FormalGroup.GroupRing.pairing₂_X_pow_mul`, `FormalGroup.GroupRing.ext_pairing₂_X_pow`, `FormalGroup.GroupRing.pairing₂_eq_zero_iff_left`: bivariate coefficient pairing on `R[F] ⊗[R] R[F]` and separation by bivariate monomials and power series.
- `FormalGroup.GroupRing.instOne`, `FormalGroup.GroupRing.mulLinearMap`, `FormalGroup.GroupRing.instMul`, `FormalGroup.GroupRing.basisElem_mul_basisElem`, `FormalGroup.GroupRing.antipodeLinearMap`: multiplicative unit `1 = β_0`, formal-group multiplication `β_i * β_j = ∑_{n ≤ i + j} ([X^i Y^j] F^n) • β_n`, and the linear antipode `S_F(β_k) = ∑_{n ≤ k} ([X^k] i_F^n) • β_n`.
- `FormalGroup.GroupRing.pairing_mul`, `FormalGroup.GroupRing.pairing_antipodeLinearMap`: bivariate and univariate substitution transport identities `⟨x * y, f⟩ = ⟨x ⊗ y, f(F(X, Y))⟩` and `⟨S_F(x), f⟩ = ⟨x, f(i_F(X))⟩`.
- `FormalGroup.GroupRing.coeff_basisElem_mul`, `FormalGroup.GroupRing.coeff_basisElem_mul_of_lt`, `FormalGroup.GroupRing.coeff_add_basisElem_mul`, `FormalGroup.GroupRing.coeff_one_basisElem_mul`: coordinate formula, filtration vanishing above degree `i + j`, leading binomial coefficient `(i + j).choose i`, and degree-`1` structure-constant recovery.
- `FormalGroup.GroupRing.instSemiring`, `FormalGroup.GroupRing.instAlgebra`, `FormalGroup.GroupRing.instRing`, `FormalGroup.GroupRing.instCommRing`: associative unital `R`-algebra and ring structures on `F.GroupRing`, upgrading to `CommRing` under `[F.IsComm]`.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Cartier Bialgebra Equivalence, Primitives, and Group Ring Specializations

`PaperLib.RingTheory.FormalGroup.GroupRingHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/GroupRingHom.lean) · 65 public theorems · 14 definitions · 1,105 lines

For an arbitrary commutative ring `R` and arbitrary (not necessarily commutative) one-dimensional formal group laws `F`, `G`, `H` over `R`, this module establishes Cartier's unconditional full and faithful bialgebra equivalence `Hom_R(F, G) ≃ (R[F] →ₐc[R] R[G])`, scalar extension `S ⊗[R] R[F] ≃ₐc[S] S[σ_* F]`, the rank-one primitive submodule `Prim_R(R[F]) ≃ₗ[R] R` with tangent and characteristic-`p` Frobenius–Verschiebung actions, and explicit formulas for `R[𝔾ₐ]`, `R[𝔾ₘ]`, and `Sym_R(R) ≃ₐc[R] R[F]` over `ℚ`-algebras.

**Main definitions**

- `PaperLib.FormalGroup.GroupRing.mapLinearMap`, `PaperLib.FormalGroup.GroupRing.map`, `PaperLib.FormalGroup.GroupRing.congr`: pushforward `R`-linear map, `R`-bialgebra homomorphism, and `R`-bialgebra isomorphism induced by formal group homomorphisms and isomorphisms.
- `PaperLib.FormalGroup.GroupRing.homOfBialgHom`, `PaperLib.FormalGroup.GroupRing.cartierEquiv`: Cartier's explicit inverse `f_Φ(X) = ∑_{k ≥ 0} ⟨Φ(β_k), X⟩ X^k` and equivalence `TauCeti.FormalGroupHom F G ≃ (F.GroupRing →ₐc[R] G.GroupRing)`.
- `PaperLib.FormalGroup.GroupRing.baseChangeBialgEquiv`: `S`-bialgebra isomorphism `S ⊗[R] F.GroupRing ≃ₐc[S] (F.map (algebraMap R S)).GroupRing`.
- `PaperLib.FormalGroup.GroupRing.primitiveSubmodule`, `PaperLib.FormalGroup.GroupRing.primitiveLinearEquiv`, `PaperLib.FormalGroup.GroupRing.primitiveMap`: primitive submodule `Prim_R(R[F])`, canonical rank-one isomorphism `R ≃ₗ[R] primitiveSubmodule F`, and induced tangent map.
- `PaperLib.FormalGroup.GroupRing.symmetricAlgebraTo𝔾ₐBialgHom`, `PaperLib.FormalGroup.GroupRing.symmetricAlgebraTo𝔾ₐBialgEquiv`, `PaperLib.FormalGroup.GroupRing.symmetricAlgebraBialgEquiv`: canonical bialgebra homomorphism and Cartier–Milnor–Moore isomorphisms `Sym_R(R) ≃ₐc[R] R[F]` over `ℚ`-algebras.

**Main results**

- `PaperLib.FormalGroup.GroupRing.pairing_map`, `PaperLib.FormalGroup.GroupRing.antipode_map`, `PaperLib.FormalGroup.GroupRing.map_id`, `PaperLib.FormalGroup.GroupRing.map_comp`: duality pairing transport, antipode intertwining, and functoriality of `map`.
- `PaperLib.FormalGroup.GroupRing.homOfBialgHom_map`, `PaperLib.FormalGroup.GroupRing.map_homOfBialgHom`, `PaperLib.FormalGroup.GroupRing.pairing_X_pow_bialgHom`, `PaperLib.FormalGroup.GroupRing.coeff_bialgHom_basisElem`: Cartier equivalence inverse identities and power-series coordinate extraction.
- `PaperLib.FormalGroup.GroupRing.isPrimitiveElem_iff`, `PaperLib.FormalGroup.GroupRing.map_basisElem_one`, `PaperLib.FormalGroup.GroupRing.map_frobeniusHom_basisElem`, `PaperLib.FormalGroup.GroupRing.map_verschiebungHom_basisElem_one`, `PaperLib.FormalGroup.GroupRing.map_verschiebungHom_comp_map_frobeniusHom`: rank-one primitive characterization, tangent action, and characteristic-`p` Frobenius halving and Verschiebung action.
- `PaperLib.FormalGroup.GroupRing.basisElem_mul_basisElem_𝔾ₐ`, `PaperLib.FormalGroup.GroupRing.basisElem_one_pow_𝔾ₐ`, `PaperLib.FormalGroup.GroupRing.antipode_basisElem_𝔾ₐ`, `PaperLib.FormalGroup.GroupRing.not_isReduced_𝔾ₐ`, `PaperLib.FormalGroup.GroupRing.basisElem_mul_basisElem_𝔾ₘ`: divided-power laws and characteristic-`p` non-reducedness on `R[𝔾ₐ]`, and binomial products on `R[𝔾ₘ]`.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Demazure & Gabriel 1970](https://zbmath.org/?q=an%3A0203.23401), *Groupes algébriques. Tome I: Géométrie algébrique, généralités, groupes commutatifs*


### Height-Two Morava Stabilizer Algebras, Devinatz–Hopkins Recursions, and Cartier Actions

`PaperLib.RingTheory.FormalGroup.HeightTwoStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/HeightTwoStabilizer.lean) · 132 public theorems · 28 definitions · 1,133 lines

This module develops four algebraic pillars for height-two formal groups, their Morava stabilizer algebras, the Devinatz–Hopkins logarithm recursion and transfer matrices, and Cartier coordinate actions:

1. **Involutive Morava bases, $\sigma$-norms, Hilbert-90 quotients, and Witt-vector bases (`FormalGroup.sigmaNorm`, `FormalGroup.hilbert90Quotient`, `FormalGroup.IsHeightTwoMoravaBase`, `FormalGroup.wittVectorGaloisFieldTwo_isHeightTwoMoravaBase`, `FormalGroup.fractionRing_isHeightTwoMoravaBase`)**: $\sigma$-norm $x \mapsto x\,\sigma(x)$, Hilbert-90 quotient $u \mapsto \sigma(u) u^{-1}$, `IsHeightTwoMoravaBase σ π` ($\sigma^2 = \mathrm{id}$, $\sigma(\pi) = \pi$), $\mathbb{Z} \times \mathbb{Z}$ separation witnesses, the canonical $W(\mathbb{F}_{p^2})$ instantiation, and the lift to `FractionRing R`.
2. **Height-two Morava stabilizer algebra (`FormalGroup.HeightTwoStabilizerAlg`)**: the order $\mathcal{O}_D(R, \sigma, \pi) = R \oplus R\,S$ with $S^2 = \pi$ and $\sigma(\omega)\,S = S\,\omega$, its `Ring` instance, `ofScalar`, `genS`, conjugation `conj`, multiplicative reduced determinant `rdet` (`rdetHom`), exact unit criterion `isUnit_iff_isUnit_rdet`, explicit inverse `unitOfRdetUnit`, Jacobson-radical unit criterion `isUnit_of_isUnit_a0_of_mem_jacobson`, and injective unit embedding `inlUnit`.
3. **Devinatz–Hopkins recursion, Hazewinkel bridge, and unimodular transfer matrices (`FormalGroup.devinatzHopkinsLogCoeff`, `FormalGroup.hazewinkelLogCoeff_heightTwoDeform_eq`, `FormalGroup.devinatzHopkinsRescaledSeq`, `FormalGroup.devinatzHopkinsTransferMatrix`, `FormalGroup.devinatzHopkinsRatio`)**: two-term logarithm recursion, identification with `TauCeti.hazewinkelLogCoeff` at $(u_1, 1, 0, \dots)$, rescaled sequence $M_n = \pi^{\lfloor (n + 1) / 2 \rfloor} m_n$, determinant-$1$ transfer matrices $T_i$, partial products $P_n$, and Möbius fractional linear action on consecutive ratios.
4. **Devinatz–Gross–Hopkins Cartier coordinate actions (`HeightTwoStabilizerAlg.cartierMatrix`, `HeightTwoStabilizerAlg.cartierLinearAction`, `HeightTwoStabilizerAlg.cartierMoebiusAction`, `HeightTwoStabilizerAlg.bott_element_transform_iff`)**: $2 \times 2$ Cartier matrix, linear action on $M \times M$, opposite multiplicativity $C(g h) = C(h) C(g)$ and coordinate involution `coordInvolution`, Möbius ratio equivalence, and Bott-element transformation formulas.

**Main declarations**

- `FormalGroup.sigmaNorm`, `FormalGroup.sigmaNormHom`, `FormalGroup.hilbert90Quotient`, `FormalGroup.mem_ker_hilbert90Quotient_iff`, `FormalGroup.sigmaNorm_hilbert90Quotient`, `FormalGroup.IsHeightTwoMoravaBase`, `FormalGroup.isHeightTwoMoravaBase_iff`, `FormalGroup.wittVectorGaloisFieldTwo_isHeightTwoMoravaBase`, `FormalGroup.fractionRingMapOfInvolutive`, `FormalGroup.fractionRing_isHeightTwoMoravaBase`.
- `FormalGroup.HeightTwoStabilizerAlg`, `FormalGroup.HeightTwoStabilizerAlg.instRing`, `FormalGroup.HeightTwoStabilizerAlg.ofScalar`, `FormalGroup.HeightTwoStabilizerAlg.genS`, `FormalGroup.HeightTwoStabilizerAlg.conj`, `FormalGroup.HeightTwoStabilizerAlg.rdet`, `FormalGroup.HeightTwoStabilizerAlg.rdetHom`, `FormalGroup.HeightTwoStabilizerAlg.isUnit_iff_isUnit_rdet`, `FormalGroup.HeightTwoStabilizerAlg.unitOfRdetUnit`, `FormalGroup.HeightTwoStabilizerAlg.isUnit_of_isUnit_a0_of_mem_jacobson`, `FormalGroup.HeightTwoStabilizerAlg.inlUnit`.
- `FormalGroup.devinatzHopkinsLogCoeff`, `FormalGroup.heightTwoDeformParam`, `FormalGroup.hazewinkelLogCoeff_heightTwoDeform_eq`, `FormalGroup.devinatzHopkinsRescaledSeq`, `FormalGroup.devinatzHopkinsRescaledSeq_eq_pow_mul_logCoeff`, `FormalGroup.devinatzHopkinsTransferMatrix`, `FormalGroup.det_devinatzHopkinsTransferMatrix`, `FormalGroup.devinatzHopkinsTransferProd`, `FormalGroup.devinatzHopkinsRescaledVec`, `FormalGroup.devinatzHopkinsRescaledVec_eq_transferProd_mulVec`, `FormalGroup.moebiusAction2x2`, `FormalGroup.devinatzHopkinsRatio`, `FormalGroup.devinatzHopkinsRatio_succ`, `FormalGroup.devinatzHopkinsRatio_eq_moebiusAction2x2_transferProd`.
- `FormalGroup.HeightTwoStabilizerAlg.cartierMatrix`, `FormalGroup.HeightTwoStabilizerAlg.cartierLinearAction`, `FormalGroup.HeightTwoStabilizerAlg.cartierNum`, `FormalGroup.HeightTwoStabilizerAlg.cartierDen`, `FormalGroup.HeightTwoStabilizerAlg.cartierMoebiusAction`, `FormalGroup.HeightTwoStabilizerAlg.coordInvolution`, `FormalGroup.HeightTwoStabilizerAlg.cartierMatrix_mul`, `FormalGroup.HeightTwoStabilizerAlg.div_eq_cartierMoebiusAction_iff`, `FormalGroup.HeightTwoStabilizerAlg.bott_element_transform_iff`, `FormalGroup.HeightTwoStabilizerAlg.bott_element_eq_div_of_isUnit`.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Devinatz & Hopkins 1995](https://doi.org/10.2307/2375086), *The Action of the Morava Stabilizer Group on the Lubin-Tate Moduli Space of Lifts*; [Devinatz & Hopkins 2003](https://doi.org/10.1016/s0040-9383(03)00029-6), *Homotopy fixed point spectra for closed subgroups of the Morava stabilizer groups*


### Honda Formal Group Models and Integral Height Realization

`PaperLib.RingTheory.FormalGroup.Honda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/Honda.lean) · 22 public theorems · 2 definitions · 599 lines

This module constructs Honda's canonical height-`h` commutative formal group laws over `ℤ` and arbitrary commutative rings by specializing Hazewinkel's universal integral `p`-typical polynomial law at the single parameter `v_h = 1` (`v_k = 0` for `k ≠ h`), derives their rational logarithm and functional equation, computes their exact integral `p`-series coefficients up to degree `p ^ h`, and establishes integral realization of every finite height `h ≥ 1`, Lazard classification by Honda models over separably closed fields, and the step profile of Landweber height ideals over arbitrary commutative rings:

1. **Definition, commutativity, and base change (`FormalGroup.hondaParam`, `FormalGroup.hondaFormalGroup`)**: parameter sequence `hondaParam h R` (`1` at `h`, `0` away from `h`), specialization `hondaFormalGroup p h R`, commutativity instance `FormalGroup.instIsCommHondaFormalGroup`, functoriality `FormalGroup.map_hondaFormalGroup` along arbitrary ring homomorphisms `ψ : R →+* S`, and integral descent presentation `FormalGroup.hondaFormalGroup_eq_map_intCast`.
2. **Rational logarithm, Honda functional equation, and exact integral `p`-series (`FormalGroup.hazewinkelLogCoeff_hondaParam`, `FormalGroup.log_hondaFormalGroup_sub_inv_smul_expand`, `FormalGroup.coeff_nsmulSeries_hondaFormalGroup_eq_zero`, `FormalGroup.coeff_pow_nsmulSeries_hondaFormalGroup`)**: closed-form Hazewinkel logarithm coefficients `p ^ (-(n / h))` when `h ∣ n` (and `0` otherwise), formal logarithm expansion `∑_{k ≥ 0} p ^ (-k) X ^ (p ^ (k * h))`, functional equation `log(X) - p⁻¹ • log(X ^ (p ^ h)) = X`, and exact integral `p`-series coefficients `[X ^ 1] = p`, `[X ^ m] = 0` (`2 ≤ m < p ^ h`), and `[X ^ (p ^ h)] = 1 - p ^ (p ^ h - 1)` over arbitrary commutative rings `R`.
3. **Hasse invariant, ordinariness, height realization, Lazard classification, and height ideals (`FormalGroup.hasseInvariant_hondaFormalGroup`, `FormalGroup.isOrdinary_hondaFormalGroup_iff`, `FormalGroup.height_hondaFormalGroup`, `FormalGroup.exists_formalGroup_int_height_map_eq`, `FormalGroup.nonempty_formalGroupIso_hondaFormalGroup_iff`, `FormalGroup.heightIdeal_hondaFormalGroup`)**: Hasse invariant `1` at `h = 1` and `0` for `h > 1` in characteristic `p`, characterization of `p`-ordinariness over nontrivial characteristic-`p` rings by `h = 1`, exact height `h` over characteristic-`p` fields (realizing every finite height `h ≥ 1` by reduction from `ℤ`), isomorphism classification against `hondaFormalGroup p h K` over separably closed fields, and the exact height-ideal step filtration `I_0 = ⊥`, `I_n = (p)` (`1 ≤ n ≤ h`), and `I_n = ⊤` (`n > h`) over arbitrary commutative rings.

**Main declarations**

- `FormalGroup.hondaParam`: single-generator Hazewinkel parameter `k ↦ if k = h then 1 else 0`.
- `FormalGroup.hondaFormalGroup`: Honda's formal group law `F_{p, h, R}` over a commutative ring `R`.
- `FormalGroup.map_hondaFormalGroup`, `FormalGroup.hondaFormalGroup_eq_map_intCast`: functorial base change and canonical extension from `ℤ`.
- `FormalGroup.hazewinkelLogCoeff_hondaParam`, `FormalGroup.coeff_log_hondaFormalGroup_pow_mul`, `FormalGroup.coeff_log_hondaFormalGroup_eq_zero`, `FormalGroup.coeff_log_hondaFormalGroup`, `FormalGroup.log_hondaFormalGroup_sub_inv_smul_expand`: rational logarithm coefficients and Honda's functional equation over `ℚ`-algebras.
- `FormalGroup.coeff_one_nsmulSeries_hondaFormalGroup`, `FormalGroup.coeff_nsmulSeries_hondaFormalGroup_eq_zero`, `FormalGroup.coeff_pow_nsmulSeries_hondaFormalGroup`: exact integral `p`-series coefficients up to degree `p ^ h` over any commutative ring.
- `FormalGroup.hasseInvariant_hondaFormalGroup`, `FormalGroup.instIsOrdinaryHondaFormalGroupOne`, `FormalGroup.not_isOrdinary_hondaFormalGroup_of_one_lt`, `FormalGroup.isOrdinary_hondaFormalGroup_iff`: Hasse invariant and `p`-ordinariness in characteristic `p`.
- `FormalGroup.height_hondaFormalGroup`, `FormalGroup.exists_formalGroup_int_height_map_eq`, `FormalGroup.nonempty_formalGroupIso_hondaFormalGroup_iff`: exact height realization from `ℤ` and classification over separably closed fields of characteristic `p`.
- `FormalGroup.heightIdeal_hondaFormalGroup_of_le`, `FormalGroup.heightIdeal_hondaFormalGroup_of_lt`, `FormalGroup.heightIdeal_hondaFormalGroup`: step profile of Landweber height ideals over arbitrary commutative rings.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*


### Honda Parameter Support, Logarithm Shift Recurrence, and Characteristic-`p` Order

`PaperLib.RingTheory.FormalGroup.HondaRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/HondaRecurrence.lean) · 13 public theorems · 0 definitions · 218 lines

Building on `PaperLib.RingTheory.FormalGroup.Honda`, this module develops the support, functorial base-change, and Hazewinkel logarithm shift properties of `FormalGroup.hondaParam`, the additive Frobenius-shift equation and geometric coefficient recurrence for the formal logarithm of `FormalGroup.hondaFormalGroup`, and the characteristic-`p` vanishing and exact power-series order `p ^ h` of the `[p]`-series `(FormalGroup.hondaFormalGroup p h R).nsmulSeries p`.

**Main results**

- `PaperLib.FormalGroup.hondaParam_self`, `PaperLib.FormalGroup.hondaParam_of_ne`, `PaperLib.FormalGroup.map_hondaParam_apply`, `PaperLib.FormalGroup.comp_hondaParam`: support and ring-homomorphism invariance of `FormalGroup.hondaParam`.
- `PaperLib.FormalGroup.hazewinkelLogCoeff_hondaParam_mul`, `PaperLib.FormalGroup.hazewinkelLogCoeff_hondaParam_eq_zero_of_not_dvd`, `PaperLib.FormalGroup.hazewinkelLogCoeff_hondaParam_add`: closed-form evaluation at multiples of `h`, off-lattice vanishing, and `h`-shift recurrence for `TauCeti.hazewinkelLogCoeff`.
- `PaperLib.FormalGroup.log_hondaFormalGroup_eq_add_inv_smul_expand`, `PaperLib.FormalGroup.coeff_log_hondaFormalGroup_pow_succ_mul`: Frobenius-shift fixed-point equation `L(X) = X + p⁻¹ • L(X ^ (p ^ h))` and geometric coefficient recurrence for the formal logarithm of `FormalGroup.hondaFormalGroup`.
- `PaperLib.FormalGroup.coeff_one_nsmulSeries_hondaFormalGroup_charP`, `PaperLib.FormalGroup.coeff_nsmulSeries_hondaFormalGroup_eq_zero_of_lt_charP`, `PaperLib.FormalGroup.coeff_pow_nsmulSeries_hondaFormalGroup_charP`, `PaperLib.FormalGroup.order_nsmulSeries_hondaFormalGroup_charP`: characteristic-`p` vanishing below degree `p ^ h`, leading unit coefficient `1` at degree `p ^ h`, and exact power-series order `p ^ h` over any nontrivial commutative ring of characteristic `p`.

**Sources**: [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; Hazewinkel 1978, *Formal Groups and Applications*


### Landweber Regular Sequences, Prime Height Ideals, and Exact Modules

`PaperLib.RingTheory.FormalGroup.Landweber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/Landweber.lean) · 48 public theorems · 13 definitions · 1,000 lines

Triangular polynomial automorphisms along well-founded index sets (`MvPolynomial.triangularAlgEquiv`), polynomial quotients `LazardRing ⧸ formalGroup.heightIdeal p n ≃+* MvPolynomial (LandweberRemainingVar p n) (ZMod p)`, primality, strict monotonicity, and regularity of Landweber height ideals in `LazardRing`, and permanence and separating witnesses for Landweber exact modules (`FormalGroup.IsLandweberExact`).

**Main declarations**

- `MvPolynomial.triangularInvGen`, `MvPolynomial.triangularAlgEquiv`, `MvPolynomial.triangularAlgEquiv_X`, `MvPolynomial.triangularAlgEquiv_symm_X`.
- `FormalGroup.landweberSequence`, `FormalGroup.span_landweberSequence_eq_heightIdeal`.
- `TauCeti.LazardRing.instIsDomain`, `TauCeti.LazardRing.instCharZero`, `TauCeti.LazardRing.LandweberRemainingVar`, `TauCeti.LazardRing.landweberTriangularEquiv`, `TauCeti.LazardRing.quotientHeightIdealRingEquiv`, `TauCeti.LazardRing.isPrime_heightIdeal`, `TauCeti.LazardRing.heightIdeal_ne_top`, `TauCeti.LazardRing.coeff_prime_pow_nsmulSeries_notMem_heightIdeal`, `TauCeti.LazardRing.heightIdeal_strictMono`, `TauCeti.LazardRing.isRegular_landweberSequence`.
- `FormalGroup.IsLandweberExact`, `FormalGroup.isLandweberExact_iff_isSMulRegular`, `FormalGroup.isLandweberExact_iff_injective`, `LinearEquiv.isLandweberExact_iff`, `TauCeti.FormalGroupIso.coeff_nsmulSeries_mul_pow_sub_mem_heightIdeal`, `TauCeti.FormalGroupIso.isLandweberExact_iff`, `FormalGroup.IsLandweberExact.of_flat_of_isBaseChange`, `FormalGroup.IsLandweberExact.baseChange`, `FormalGroup.IsLandweberExact.of_flat`, `FormalGroup.isLandweberExact_prod_iff`, `FormalGroup.IsLandweberExact.prod`, `FormalGroup.isLandweberExact_directSum_iff`, `FormalGroup.IsLandweberExact.directSum`.
- `TauCeti.LazardRing.isLandweberExact_self`, `TauCeti.LazardRing.isLandweberExact_of_flat`, `FormalGroup.isLandweberExact_of_ratAlgebra`, `FormalGroup.isLandweberExact_𝔾ₘ_int`, `FormalGroup.not_isLandweberExact_𝔾ₘ_zmod`, `FormalGroup.not_isLandweberExact_𝔾ₐ_int`.

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; Hazewinkel 1978, *Formal Groups and Applications*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*


### Logarithm Rigidity for $\mathbb{G}_m \to \mathbb{G}_a$ and Rezk's $p$-Adic Logarithm

`PaperLib.RingTheory.FormalGroup.LogarithmRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/LogarithmRigidity.lean) · 59 public theorems · 3 definitions · 980 lines

This module develops logarithm rigidity for the multiplicative formal group law and the characteristic-$0$ / $p$-adic divided-power obstruction distinguishing odd primes from $p = 2$:

1. **Rigidity of homomorphisms $\mathbb{G}_m \to \mathbb{G}_a$ (`PaperLib.FormalGroup`)**: over any commutative ring $R$, any homomorphism $f \colon \mathbb{G}_m \to \mathbb{G}_a$ satisfies $f'(X)(1 + X) = f'(0)$ and the exact coefficient law $(n + 1)\,a_{n+1} = (-1)^n\,a_1$. Over additive-torsion-free rings $f$ is uniquely determined by $a_1$, and over $\mathbb{Q}$-algebras $f(X) = a_1 \log(1 + X)$. The unsigned series $\sum_{n \ge 1} X^n / n$ fails the homomorphism equation in degree $(1, 1)$ with defect $2$.
2. **Divided-power valuation dichotomy (`PaperLib.Nat`, `PaperLib.Padic`)**: for an odd prime $p$, $(p - 1) v_p(n!) < n$ for all $n \ge 1$ and $p^n / n! \to 0$ in $\mathbb{Q}_p$, whereas for $p = 2$, $v_2((2^k)!) = 2^k - 1$ gives $\|2^{2^k} / (2^k)!\|_2 = 2^{-1}$ for every $k \in \mathbb{N}$ so $2^n / n! \not\to 0$ in $\mathbb{Q}_2$.
3. **Rezk's $p$-adic logarithm on $\mathbb{Z}_p^\times$ (`PaperLib.Padic`)**: using `Padic.padicLogOneAdd` on $(\xi^{p-1})^2 - 1$ (which lies in the convergence disc `Padic.IsLogExpConvergent` for all primes including $p = 2$), `PaperLib.Padic.rezkLog` defines a homomorphism $\mathbb{Z}_p^\times \to \mathbb{Q}_p$ whose kernel is $\xi^p = \xi$ for odd $p$, but $\xi^2 = 1$ (i.e. $\{\pm 1\}$) at $p = 2$, repaired by the sharpness condition $4 \mid (\xi - \xi^2)$.
4. **General $\delta$-ring algebraic kernel and canonical `DeltaRing p ℤ_[p]` (`PaperLib.DeltaRing`, `PaperLib.Padic`)**: algebraic kernel formulas for $\varphi(\xi) = \xi^p$ and $\varphi(\xi)^2 = \xi^4$ on units of arbitrary $\delta$-rings, the unique canonical $\delta$-ring structure on $\mathbb{Z}_p$ (with $\varphi = \mathrm{id}$), and exact kernel identifications for `PaperLib.Padic.rezkLog` in terms of `DeltaRing.delta` and `DeltaRing.frobeniusLift`.

**Main definitions**

- `PaperLib.FormalGroup.unsignedLogSeries`: the unsigned logarithmic power series $\sum_{n \ge 1} X^n / n$ over a $\mathbb{Q}$-algebra.
- `PaperLib.Padic.rezkLog`, `PaperLib.Padic.rezkLogHom`: Rezk's $p$-adic logarithm $\mathbb{Z}_p^\times \to \mathbb{Q}_p$ and its bundled group homomorphism.
- `PaperLib.DeltaRing.instPadicInt`, `PaperLib.DeltaRing.instUniquePadicInt`: the unique canonical $p$-$\delta$-ring structure on $\mathbb{Z}_p$ with Frobenius lift $\mathrm{id}$.

**Main results**

- `PaperLib.FormalGroup.derivative_mul_one_add_X_hom_Gm_Ga`, `PaperLib.FormalGroup.coeff_succ_hom_Gm_Ga`, `PaperLib.FormalGroup.hom_Gm_Ga_ext_coeff_one`, `PaperLib.FormalGroup.hom_Gm_Ga_eq_smul_log`, `PaperLib.FormalGroup.coeff_one_one_homDefect_Gm_Ga_unsignedLogSeries`, `PaperLib.FormalGroup.not_exists_formalGroupHom_unsignedLogSeries`: logarithm rigidity for $\mathbb{G}_m \to \mathbb{G}_a$ and the degree-$(1, 1)$ defect of the unsigned series.
- `PaperLib.Nat.sub_one_mul_padicValNat_factorial_lt`, `PaperLib.Nat.padicValNat_pow_sub_factorial`, `PaperLib.Nat.padicValNat_two_factorial_two_pow`, `PaperLib.Padic.tendsto_p_pow_div_factorial_zero_of_ne_two`, `PaperLib.Padic.norm_two_pow_two_pow_div_factorial`, `PaperLib.Padic.not_tendsto_two_pow_div_factorial_zero`: divided-power valuation dichotomy separating odd primes from $p = 2$.
- `PaperLib.Padic.rezkLog_eq_of_ne_two`, `PaperLib.Padic.rezkLog_eq_zero_iff_of_ne_two`, `PaperLib.Padic.rezkLog_eq_zero_iff_two`, `PaperLib.Padic.rezkLog_neg_one_two`, `PaperLib.Padic.rezkLog_eq_zero_iff_of_four_dvd_two`: kernel characterization and $p = 2$ sharpness for Rezk's $p$-adic logarithm.
- `PaperLib.DeltaRing.frobeniusLift_unit_eq_pow_mul_one_add`, `PaperLib.DeltaRing.frobeniusLift_mul_inv_sq_sq_two`, `PaperLib.DeltaRing.frobeniusLift_sq_eq_pow_four_iff_delta_eq_zero_of_dvd`, `PaperLib.Padic.rezkLog_eq_zero_iff_delta_eq_zero_of_ne_two`, `PaperLib.Padic.rezkLog_eq_zero_iff_frobeniusLift_sq_eq_pow_four_two`, `PaperLib.Padic.rezkLog_eq_zero_iff_delta_eq_zero_of_two_dvd_two`: $\delta$-ring kernel identifications and Jacobson-radical repair at $p = 2$.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; Serre 1968, *Corps locaux*; [Rezk 2006](https://doi.org/10.1090/s0894-0347-06-00521-2), *The units of a ring spectrum and a logarithmic cohomology operation*


### Multiplicative $[m]$-Series, Prime-Power Binomial Valuations, and Cyclotomic Factorizations

`PaperLib.RingTheory.FormalGroup.MultiplicativeSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/MultiplicativeSeries.lean) · 65 public theorems · 5 definitions · 745 lines

Reusable arithmetic and formal-group-law infrastructure built on `TauCeti`'s rescaled formal group laws, `TauCeti.RingTheory.Polynomial.Cyclotomic.PrimePow`, and `PaperLib.RingTheory.Localization.PrimeInt`:

1. **Rescaled multiplicative $[m]$-series and sign involutions (`FormalGroup`)**: exact coefficients and finite-sum expansion of $[m]_{\mathbb{G}_m^s}(X)$, sign isomorphism `FormalGroup.negRescaleIso` ($F^{-s} \simeq F^s$), and `Polynomial.aeval (-X)`.
2. **Prime-power binomial $p$-adic valuations and congruences (`Nat`)**: explicit-`hp : p.Prime` Kummer valuation `Nat.padicValNat_choose_prime_pow_eq` (complementing `PaperLib.NumberTheory.NewtonPolygon.CyclotomicExponential`'s `Nat.padicValNat_choose_prime_pow`), prime-power divisibility, $p$-coprime quotient factorization, alternating `ZMod p` congruence, and $\binom{p^n}{p^r} / p^{n - r} \equiv 1 \pmod{p}$.
3. **Shifted binomial and cyclotomic polynomials (`Polynomial`)**: `Polynomial.shiftedBinomPoly`, `Polynomial.shiftedCycloPoly`, telescopic factorization, identification with `(cyclotomic (p ^ m) ℤ).comp (X + 1)`, and explicit Eisenstein remainder `Polynomial.shiftedCycloRestPoly`.
4. **Unit factorizations in prime localizations (`IsLocalization.AtPrime`)**: `IsLocalization.AtPrime.chooseUnit`, invertibility in any localization $R_0$ of $\mathbb{Z}$ at $(p)$, semiring factorization, ideal/associatedness identities, congruence modulo $p$, and `toZModPowRingHom` evaluation, with concrete nontrivial witnesses.

**Main declarations**

- `FormalGroup.coeff_nsmulSeries_rescale_𝔾ₘ`, `FormalGroup.nsmulSeries_rescale_𝔾ₘ_eq_sum`, `FormalGroup.negRescaleIso`, `FormalGroup.map_aeval_neg_X_rescale_𝔾ₘ`, `FormalGroup.aeval_neg_X_coeff_nsmulSeries_rescale_𝔾ₘ`.
- `Nat.padicValNat_choose_prime_pow_eq`, `Nat.prime_pow_dvd_choose_prime_pow_iff`, `Nat.choose_prime_pow_eq_mul_pow`, `Nat.not_prime_dvd_choose_prime_pow_div`, `Nat.choose_prime_pow_sub_one_zmod`, `Nat.choose_prime_pow_prime_pow_div_modEq`.
- `Polynomial.shiftedBinomPoly`, `Polynomial.shiftedCycloPoly`, `Polynomial.shiftedCycloRestPoly`, `Polynomial.X_mul_shiftedBinomPoly`, `Polynomial.shiftedBinomPoly_eq_prod_shiftedCycloPoly`, `Polynomial.shiftedCycloPoly_eq_prime_mul_rest_add_X_pow`.
- `IsLocalization.AtPrime.chooseUnit`, `IsLocalization.AtPrime.isUnit_chooseUnit`, `IsLocalization.AtPrime.natCast_choose_prime_pow_eq`, `IsLocalization.AtPrime.prime_dvd_chooseUnit_prime_pow_sub_one`, `IsLocalization.AtPrime.toZModPowRingHom_chooseUnit_prime_pow`.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Verschiebung Homomorphisms, Hasse Invariants, and Ordinary Formal Groups

`PaperLib.RingTheory.FormalGroup.Verschiebung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FormalGroup/Verschiebung.lean) · 52 public theorems · 6 definitions · 700 lines

This module develops the Hasse invariant, `p`-ordinary one-dimensional formal group laws, the Verschiebung homomorphism and its `h`-fold iterates in prime characteristic `p`, and the ring-, isomorphism-, ideal-, and height-theoretic characterizations of ordinariness, building on `TauCeti.RingTheory.FormalGroup.Frobenius.Basic`, `TauCeti.RingTheory.FormalGroup.Height.Basic`, `TauCeti.RingTheory.FormalGroup.Height.Ideal`, and `TauCeti.RingTheory.PowerSeries.Cartier`:

1. **Hasse invariant and `p`-ordinary formal group laws over arbitrary commutative rings (`FormalGroup.hasseInvariant`, `FormalGroup.IsOrdinary`)**: degree-`p` coefficient `v₁(F, p) = [X ^ p]([p]_F(X))`, base-change compatibility, explicit evaluations on `𝔾ₘ` and `𝔾ₐ`, the unit-Hasse-invariant mixin `FormalGroup.IsOrdinary`, base-change permanence, and nontrivial positive and negative witnesses (`FormalGroup.instIsOrdinary𝔾ₘ`, `FormalGroup.isOrdinary_𝔾ₘ`, `FormalGroup.not_isOrdinary_𝔾ₐ`).
2. **Verschiebung and iterated Verschiebung in prime characteristic `p` (`FormalGroup.verschiebungHom`, `FormalGroup.iterateVerschiebungHom`)**: unique factorization of `[p]_F` and `[p ^ h]_F` through relative Frobenius over arbitrary commutative `𝔽_p`-algebras (allowing nilpotent elements), explicit residue-zero Cartier series representations, dual compositions `V_F ∘ Φ_F = [p]_F` and `Φ_F ∘ V_F = [p]_{F^{(p)}}` (and their `h`-fold iterates), step recurrence `V_F^{(h + 1)}(X) = V_F(V_{F^{(p)}}^{(h)}(X))`, naturality under formal group homomorphisms, base change along ring homomorphisms, and evaluations on `𝔾ₐ` and `𝔾ₘ`.
3. **Characterizations of `p`-ordinariness (`FormalGroup.heightIdeal_two`, `TauCeti.FormalGroupIso.isOrdinary_iff`, `FormalGroup.tfae_isOrdinary`, `FormalGroup.isOrdinary_iff_height_eq_one`)**: Landweber presentation `I₂(F, p) = (p, v₁(F, p))`, modulo-`p` Hasse-invariant transformation law along homomorphisms and isomorphisms, characteristic-`p` isomorphism invariance of ordinariness, three-way equivalence between `p`-ordinariness, invertibility of `V_F`, and `I₂(F, p) = ⊤`, and equivalence with `F.height p = 1` over fields of characteristic `p`.

**Main declarations**

- `FormalGroup.hasseInvariant`: Hasse invariant `[X ^ p]([p]_F(X))` of a formal group law `F`.
- `FormalGroup.IsOrdinary`: `Prop`-valued class asserting that `F.hasseInvariant p` is a unit.
- `FormalGroup.verschiebungHom`: Verschiebung homomorphism `F.map (frobenius R p) → F` in characteristic `p`.
- `FormalGroup.iterateVerschiebungHom`: `h`-fold iterated Verschiebung homomorphism `F.map (iterateFrobenius R p h) → F` in characteristic `p`.
- `FormalGroup.verschiebungHom_comp_frobeniusHom`, `FormalGroup.frobeniusHom_comp_verschiebungHom`, `FormalGroup.iterateVerschiebungHom_comp_iterateFrobeniusHom`, `FormalGroup.iterateFrobeniusHom_comp_iterateVerschiebungHom`: single-step and iterated dual Frobenius–Verschiebung factorizations.
- `TauCeti.FormalGroupHom.comp_verschiebungHom`, `TauCeti.FormalGroupHom.comp_iterateVerschiebungHom`: naturality of Verschiebung and iterated Verschiebung under formal group homomorphisms.
- `FormalGroup.heightIdeal_two`, `TauCeti.FormalGroupIso.hasseInvariant_mul_coeff_one_pow_sub_mem_span`, `TauCeti.FormalGroupIso.heightIdeal_two_eq_top_iff`: integral second height ideal formula and modulo-`p` coordinate transformation of the Hasse invariant.
- `FormalGroup.verschiebungIso`, `TauCeti.FormalGroupIso.isOrdinary_iff`, `FormalGroup.isOrdinary_iff_exists_formalGroupIso_verschiebungHom`, `FormalGroup.isOrdinary_iff_heightIdeal_two_eq_top`, `FormalGroup.tfae_isOrdinary`, `FormalGroup.isOrdinary_iff_height_eq_one`: characterizations of `p`-ordinariness over characteristic-`p` rings and fields.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Demazure 1972](https://doi.org/10.1007/bfb0060741), *Lectures on p-Divisible Groups*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*


