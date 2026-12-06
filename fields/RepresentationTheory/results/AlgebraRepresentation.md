# Algebra Representation

Area `PaperLib.RepresentationTheory.AlgebraRepresentation` of DeepMind's PaperLib: 9 modules, 407 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrauerNesbitt` | 22 | Frobenius–Schur Trace Linear Independence and the Brauer–Nesbitt Theorem |
| `Contragredient` | 79 | Contragredient Duality, Reflexivity, and Opposite Endomorphism Algebras |
| `GaloisSplitting` | 31 | Galois Matrix Splittings, Index-Two Induction, and Conjugate-Eigenvalue Identities |
| `OuterTwist` | 78 | Scalar Restriction, Automorphism Twists, and Outer Automorphism Invariance |
| `RepresentationTrace` | 42 | Algebra Representation Traces, Cyclic Descent, and Split Central Character Bridges |
| `SchurElement` | 33 | Central Character Elements, Geck–Pfeiffer Schur Elements, and Split Block Idempotents |
| `SchurSplit` | 43 | Schur-Split Simple Modules, Central Characters, and External Tensor Simplicity |
| `SimultaneousDensity` | 21 | Simultaneous Burnside–Wedderburn Density, Constituent Extraction, and Modular Obstructions |
| `SymmetrizingTrace` | 58 | Symmetrizing Traces, Dual Bases, Radon–Nikodym Central Units, and the Higman Ideal |

### Frobenius–Schur Trace Linear Independence and the Brauer–Nesbitt Theorem

`PaperLib.RepresentationTheory.AlgebraRepresentation.BrauerNesbitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/BrauerNesbitt.lean) · 22 public theorems · 2 definitions · 831 lines

Let $k$ be a field and let $A$ be an associative unital $k$-algebra (not necessarily finite-dimensional or Artinian). Building on `SimultaneousDensity` and `RepresentationTrace`, this module establishes Frobenius–Schur linear independence and characteristic-free simple trace rigidity over arbitrary fields, followed by the modular and characteristic-zero Brauer–Nesbitt theorems and their sharp modular and non-semisimple obstructions:

1. **Frobenius–Schur linear independence and characteristic-free simple trace rigidity**: over any field $k$ and arbitrary (not necessarily finite) index set $\iota$, proves that the representation traces $\{\tau_{S_i}\}_{i \in \iota}$ and cyclic representation traces $\{\overline{\tau}_{S_i}\}_{i \in \iota}$ of pairwise non-isomorphic finite-dimensional Schur-split left $A$-modules are linearly independent over $k$ (`Module.IsSchurSplit.linearIndependent_repTrace`, `Module.IsSchurSplit.linearIndependent_cyclicRepTrace`), specializes to simple modules over algebraically closed fields (`IsSimpleModule.linearIndependent_repTrace_of_isAlgClosed`, `IsSimpleModule.linearIndependent_cyclicRepTrace_of_isAlgClosed`), and deduces that two finite-dimensional Schur-split modules $V, W$ (even in distinct universes and even when $\mathrm{char}(k) \mid \dim_k V$) satisfy $\tau_V = \tau_W$ if and only if $V \simeq_A W$ (`Module.IsSchurSplit.repTrace_eq_iff_nonempty_linearEquiv`, `Module.IsSchurSplit.cyclicRepTrace_eq_iff_nonempty_linearEquiv`, `IsSimpleModule.repTrace_eq_iff_nonempty_linearEquiv_of_isAlgClosed`).
2. **The Brauer–Nesbitt theorem for associative algebras**: over an algebraically closed field $k$ and an arbitrary $k$-algebra $A$ (with no Artinian or finiteness assumption on $A$), proves for finite-dimensional left $A$-modules $M$ and $N$ the characteristic-free scalar multiplicity criterion (`Algebra.repTrace_eq_iff_natCast_jordanHolderMultiplicity_eq`), the prime-characteristic modular congruence $\tau_M = \tau_N \iff \forall S,\, [M : S] \equiv [N : S] \pmod p$ (`Algebra.repTrace_eq_iff_jordanHolderMultiplicity_modEq`), the characteristic-zero equivalence with exact Jordan–Hölder multiplicity equality (`Algebra.repTrace_eq_iff_jordanHolderMultiplicity_eq`, `Algebra.brauerNesbitt_charZero_tfae`), the bridge to equality in `TauCeti.ExactK0` when $A$ is left Artinian (`Algebra.repTrace_eq_iff_exactK0_of_eq`, `Algebra.brauerNesbitt_charZero_isArtinianRing_tfae`), and the characteristic-zero semisimple isomorphism equivalence both over arbitrary fields (`IsSemisimpleModule.repTrace_eq_iff_nonempty_linearEquiv`) and in the four-way `List.TFAE` over algebraically closed fields (`IsSemisimpleModule.brauerNesbitt_charZero_tfae`).
3. **Sharp modular and non-semisimple obstructions**: proves on $T_2(k)$ over any field $k$ (and concretely over $\mathbb{Q}$ and $\overline{\mathbb{Q}}$) that $k^2$ and its semisimple direct sum $L \times (k^2 / L)$ have equal representation traces, equal cyclic representation traces, and equal Jordan–Hölder multiplicities yet are not $T_2(k)$-isomorphic (`Submodule.repTrace_upperTriangular_eq_semisimplification`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness_rat`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness_algClosure_rat`); and proves in characteristic $p > 0$ (and concretely at $p = 2$ over $\overline{\mathbb{F}_2}$) that $k^{\oplus p}$ and `PUnit` both have vanishing representation trace on $k$, whereas $[k^{\oplus p} : k] = p \ne 0 = [\{0\} : k]$ (`Algebra.repTrace_fin_fun_charP_eq_zero`, `Algebra.charP_brauerNesbitt_multiplicity_obstruction`, `Algebra.charTwo_brauerNesbitt_multiplicity_obstruction_algClosure`).

**Main declarations**

- `Module.IsSchurSplit.linearIndependent_repTrace`, `Module.IsSchurSplit.linearIndependent_cyclicRepTrace`, `IsSimpleModule.linearIndependent_repTrace_of_isAlgClosed`, `IsSimpleModule.linearIndependent_cyclicRepTrace_of_isAlgClosed`: Frobenius–Schur linear independence of simple representation traces and cyclic representation traces.
- `Module.IsSchurSplit.repTrace_eq_iff_nonempty_linearEquiv`, `Module.IsSchurSplit.cyclicRepTrace_eq_iff_nonempty_linearEquiv`, `IsSimpleModule.repTrace_eq_iff_nonempty_linearEquiv_of_isAlgClosed`: characteristic-free trace determination of finite-dimensional Schur-split simple modules.
- `Algebra.repTrace_eq_iff_natCast_jordanHolderMultiplicity_eq`, `Algebra.repTrace_eq_iff_jordanHolderMultiplicity_modEq`, `Algebra.repTrace_eq_iff_jordanHolderMultiplicity_eq`, `Algebra.brauerNesbitt_charZero_tfae`, `Algebra.repTrace_eq_iff_exactK0_of_eq`, `Algebra.brauerNesbitt_charZero_isArtinianRing_tfae`, `IsSemisimpleModule.repTrace_eq_iff_nonempty_linearEquiv`, `IsSemisimpleModule.brauerNesbitt_charZero_tfae`: modular and characteristic-zero Brauer–Nesbitt theorems, Grothendieck-group class characterization, and semisimple trace rigidity.
- `Submodule.repTrace_upperTriangular_eq_semisimplification`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness_rat`, `Submodule.upperTriangular_brauerNesbitt_nonsplit_witness_algClosure_rat`, `Algebra.repTrace_fin_fun_charP_eq_zero`, `Algebra.charP_brauerNesbitt_multiplicity_obstruction`, `Algebra.charTwo_brauerNesbitt_multiplicity_obstruction_algClosure`: sharp non-semisimple and positive-characteristic Brauer–Nesbitt counterexamples.

**Literature-linked results**

- *theorem, exact match* — Frobenius–Schur linear independence of irreducible representation traces and the modular and characteristic-zero Brauer–Nesbitt theorems determining Jordan–Hölder multiplicities from traces. (6 declarations; Brauer & Nesbitt 1941)

**Sources**: [Brauer & Nesbitt 1941](https://doi.org/10.2307/1968918), *On the Modular Characters of Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Contragredient Duality, Reflexivity, and Opposite Endomorphism Algebras

`PaperLib.RepresentationTheory.AlgebraRepresentation.Contragredient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/Contragredient.lean) · 79 public theorems · 17 definitions · 1,007 lines

Contragredient dual representations of associative algebras over commutative semirings, commutative rings, and fields, following `TauCeti.MatlisDual` and `TauCeti.linearMapOpAction` so no competing global `Module` instance is installed on `Module.Dual k M`.

**Main declarations**

- `Subalgebra.centerOpAlgEquiv`: `Subalgebra.center k A ≃ₐ[k] Subalgebra.center k Aᵐᵒᵖ`.
- `Algebra.Contragredient`, `Algebra.Contragredient.equivDual`, `Algebra.Contragredient.map`, `Algebra.Contragredient.congr`: contragredient left `Aᵐᵒᵖ`-module and contravariant functoriality.
- `Algebra.Contragredient.Bidual`, `Algebra.Contragredient.Bidual.equivDual`, `Algebra.Contragredient.Bidual.map`, `Algebra.Contragredient.eval`, `Algebra.Contragredient.bidualMap_comp_eval`: bidual left `A`-module and natural evaluation.
- `Algebra.Contragredient.evalEquiv`, `Algebra.Contragredient.endOpToEnd`, `Algebra.Contragredient.endOpAlgEquiv`: equivariant reflexivity and opposite endomorphism algebra isomorphism.
- `Algebra.Contragredient.map_injective_iff`, `Algebra.Contragredient.map_surjective_iff`, `Algebra.Contragredient.map_exact`, `Algebra.Contragredient.map_shortExact`: contravariant exactness over fields.
- `Algebra.Contragredient.annihilator`, `Algebra.Contragredient.coannihilator`, `Algebra.Contragredient.submoduleOrderIso`: annihilator lattice anti-isomorphism.
- `Algebra.Contragredient.isSimpleModule_iff`, `Algebra.Contragredient.instIsSimpleModule`, `Algebra.Contragredient.isSemisimpleModule_iff`, `Algebra.Contragredient.surjective_algebraMap_end_iff`, `Algebra.Contragredient.bijective_algebraMap_end_iff`, `Algebra.Contragredient.forall_op_smul_eq_smul_iff`, `Algebra.Contragredient.centralCharacter_centerOpAlgEquiv`: simplicity, semisimplicity, Schur splitting, and central-character compatibility.
- `Submodule.toCompatibleEndSubmodule`, `Submodule.not_isSemisimpleModule_upperTriangular`, `Submodule.not_isSemisimpleModule_contragredient_upperTriangular`, `Submodule.upperTriangular_contragredient_rat_witness`: non-semisimple upper-triangular witness.

**Literature-linked results**

- *theorem, close match* — Exactness of contragredient duality over fields, double-annihilator involutivity, preservation of simplicity and semisimplicity, and compatibility of central characters. (5 declarations; Curtis & Reiner 1981)

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Galois Matrix Splittings, Index-Two Induction, and Conjugate-Eigenvalue Identities

`PaperLib.RepresentationTheory.AlgebraRepresentation.GaloisSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/GaloisSplitting.lean) · 31 public theorems · 15 definitions · 1,162 lines

Reusable Layer 3 infrastructure for componentwise matrix actions and Galois matrix eigenspace splittings, index-`2` subgroup induction embeddings with top exterior power determinant compatibility, and conjugate-eigenvalue elementary symmetric polynomial identities.

**Main declarations**

- `Matrix.componentAction`, `Matrix.componentAction_def`, `Matrix.componentAction_apply`
- `Representation.piRep`, `Representation.piRep_def`, `Representation.piRep_apply`, `Representation.piRep_comp_componentAction`
- `Representation.galoisEigenspace`, `Representation.galoisEigenspace_def`, `Representation.mem_galoisEigenspace_iff`, `Representation.galoisEigenspaceRep`, `Representation.galoisMatrixSplittingEquiv`, `Representation.finrank_galoisEigenspace`
- `Representation.indexTwoConjChar`, `Representation.indexTwoIndRep`, `Representation.linearIndependent_of_index_two_conj_ne`, `Representation.indexTwoSpanSubrep`, `Representation.indexTwoSpanEquivIndRep`, `Representation.equivIndexTwoIndRepOfResEquivProd`, `Representation.indexTwoEmbedOfResEquivProd`, `Representation.indexTwoEmbedOfResEquivProd_injective`, `Representation.detChar_indexTwoIndRep_comp_subtype`
- `Representation.exteriorPowerTopProdEquivTprod`, `Representation.exteriorPowerTopCharTwistEquiv`, `Representation.exteriorPowerTopDualEquiv`
- `Fin.elemSymm`, `Fin.elemSymm_def`, `Fin.elemSymm_zero`, `Fin.elemSymm_self`, `Fin.elemSymm_eq_zero_of_lt`, `Fin.elemSymm_eq_multiset_esymm`, `Fin.elemSymm_mul_pow_eq_prod_mul_elemSymm`, `Fin.prod_mul_inv_pow_eq_elemSymm_div`, `Fin.coeff_prod_one_sub_C_mul_X`
- `Representation.galoisMatrixSplittingEquiv_rat_gaussian_witness`, `Fin.elemSymm_mul_pow_eq_prod_mul_elemSymm_witness`

**Literature-linked results**

- *theorem, close match* — Dimension of Galois eigenspace splittings, linear independence of distinct conjugate characters on an index-2 subgroup, Mackey/Clifford induction embedding, and determinant restriction formula. (4 declarations; Isaacs 1976)
- *theorem, close match* — Elementary symmetric polynomial identities for reciprocal/conjugate eigenvalues and characteristic polynomial coefficients. (3 declarations; Lang 2002)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Scalar Restriction, Automorphism Twists, and Outer Automorphism Invariance

`PaperLib.RepresentationTheory.AlgebraRepresentation.OuterTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/OuterTwist.lean) · 78 public theorems · 21 definitions · 948 lines

This module develops functorial scalar restriction of algebra representations along `k`-algebra homomorphisms, automorphism twists, explicit inner untwisting, outer automorphism descent to `TauCeti.OuterAlgAut`, and equivariance of central actions and central characters:

1. **Twisted / restricted module carrier (`Algebra.TwistModule`)**: for `f : A →ₐ[k] B` and `M`, `TwistModule f M` is a type synonym inheriting the additive, `k`-module, finiteness, and freeness instances of `M`, equipped with the left `A`-action `a • of f M m = of f M (f a • m)`, compatible `(k, A)`-scalar tower, functorial map restriction `TwistModule.map`, and `TwistModule.congr`.
2. **Coherence, surjective submodule/endomorphism transport, and automorphism twists**: constructs `TwistModule.idEquiv`, `TwistModule.compEquiv`, `TwistModule.homCongr`, and submodule pullback `TwistModule.comapSubmodule`; when `f` is surjective, establishes `TwistModule.submoduleOrderIsoOfSurjective`, `TwistModule.linearMapEquivOfSurjective`, `TwistModule.endAlgEquivOfSurjective`, and equivalences for simplicity, semisimplicity, and scalar-endomorphism surjectivity; then specializes unconditionally to `φ, ψ : A ≃ₐ[k] A`.
3. **Inner untwisting, `OuterAlgAut` descent, and central characters**: constructs `TwistModule.conjAlgAutEquiv` (`m ↦ u⁻¹ • m`), coset conjugation `TwistModule.equivOfConj`, outer-class invariance `TwistModule.nonempty_linearEquiv_of_outerAlgAutMk_eq`, and `Algebra.IsOuterTwisted` on `TauCeti.OuterAlgAut k A`; proves center-action equivariance `TwistModule.endAlgEquiv_centerToEnd`, split scalar transport `TwistModule.smul_of_eq_of_centerCongr_smul_eq`, and central character equivariance and outer invariance (`TwistModule.centralCharacter_eq`, `TwistModule.centralCharacter_eq_of_outerAlgAutMk_eq`).
4. **Separation of inner vs. outer twists**: exhibits simple coordinate-projection modules over `k × k` moved non-isomorphically by `AlgEquiv.prodComm` (with distinct central characters at `(1, 0)`), contrasted with `Matrix (Fin 2) (Fin 2) k` (and `ℚ`), where nontrivial inner automorphisms twist the simple column module `Fin 2 → k` to an isomorphic module.

**Main declarations**

- `Algebra.TwistModule`, `Algebra.TwistModule.of`, `Algebra.TwistModule.smul_of`, `Algebra.TwistModule.symm_smul`, `Algebra.TwistModule.ext`, `Algebra.TwistModule.map`, `Algebra.TwistModule.congr`.
- `Algebra.TwistModule.idEquiv`, `Algebra.TwistModule.compEquiv`, `Algebra.TwistModule.homCongr`, `Algebra.TwistModule.comapSubmodule`, `Algebra.TwistModule.submoduleOrderIsoOfSurjective`, `Algebra.TwistModule.linearMapEquivOfSurjective`, `Algebra.TwistModule.endAlgEquivOfSurjective`, `Algebra.TwistModule.isSimpleModule_iff_of_surjective`, `Algebra.TwistModule.isSemisimpleModule_iff_of_surjective`, `Algebra.TwistModule.algebraMap_end_surjective_iff_of_surjective`.
- `Algebra.TwistModule.mulEquiv`, `Algebra.TwistModule.symmTwistEquiv`, `Algebra.TwistModule.twistSymmEquiv`, `Algebra.TwistModule.endAlgEquiv`, `Algebra.TwistModule.isSimpleModule_iff`, `Algebra.TwistModule.isSemisimpleModule_iff`, `Algebra.TwistModule.algebraMap_end_surjective_iff`.
- `Algebra.TwistModule.conjAlgAutEquiv`, `Algebra.TwistModule.equivOfConj`, `Algebra.TwistModule.nonempty_linearEquiv_of_outerAlgAutMk_eq`, `Algebra.IsOuterTwisted`, `Algebra.isOuterTwisted_mk_iff`, `Algebra.isOuterTwisted_one_iff`, `Algebra.IsOuterTwisted.refl`, `Algebra.IsOuterTwisted.symm`, `Algebra.IsOuterTwisted.mul`, `Algebra.isOuterTwisted_congr`, `Algebra.TwistModule.endAlgEquiv_centerToEnd`, `Algebra.TwistModule.smul_of_eq_of_centerCongr_smul_eq`, `Algebra.TwistModule.centralCharacter_eq`, `Algebra.TwistModule.centralCharacter_eq_of_outerAlgAutMk_eq`.
- `Algebra.TwistModule.prodCommTwistFstEquivSnd`, `Algebra.TwistModule.isEmpty_snd_linearEquiv_fst`, `Algebra.TwistModule.isEmpty_prodCommTwistFst_linearEquiv_fst`, `Algebra.TwistModule.fstIdempotentCenter`, `Algebra.TwistModule.centralCharacter_fst_fstIdempotentCenter`, `Algebra.TwistModule.centralCharacter_prodCommTwistFst_fstIdempotentCenter`, `Algebra.TwistModule.exists_nontrivial_innerAlgAut_twist_equiv_matrix`, `Algebra.TwistModule.exists_innerAlgAut_twist_equiv_matrix_rat`, `Algebra.isOuterTwisted_prodComm_fst_snd_and_not_self_rat`.

**Literature-linked results**

- *theorem, close match* — Preservation of simplicity and semisimplicity under algebra automorphisms, isomorphism of representations twisted by automorphisms in the same outer class, and outer-automorphism equivariance of central characters. (4 declarations; Curtis & Reiner 1981)

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*


### Algebra Representation Traces, Cyclic Descent, and Split Central Character Bridges

`PaperLib.RepresentationTheory.AlgebraRepresentation.RepresentationTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/RepresentationTrace.lean) · 42 public theorems · 2 definitions · 770 lines

Let $k$ be a commutative ring or field and let $A$ be an associative unital $k$-algebra. This module establishes the arbitrary-field Schur-splitting and split central character bridges for homomorphism/automorphism twists (`Algebra.TwistModule`) and contragredient duals (`Algebra.Contragredient`), introduces the representation trace functional $\tau_M : A \to_k k$ (`Algebra.repTrace`) together with its universal cyclic descent $\overline{\tau}_M : A / [A, A]_k \to_k k$ (`Algebra.cyclicRepTrace`), and develops the complete structural calculus of algebra representation traces across short exact sequences, composition series, Jordan--Hölder multiplicities, external tensor products, automorphism twists, and contragredient duals:

1. **Arbitrary-field `Module.IsSchurSplit` and split central character bridges**: invariance of `Module.IsSchurSplit` under surjective scalar restriction (`Algebra.TwistModule.isSchurSplit_iff_of_surjective`) and algebra automorphisms (`Algebra.TwistModule.isSchurSplit_iff`, `Module.IsSchurSplit.twistModule`), equivariance and `TauCeti.OuterAlgAut` coset invariance of split central characters over arbitrary fields (`Module.IsSchurSplit.centralCharacter_twistModule`, `Module.IsSchurSplit.centralCharacter_twistModule_eq_of_outerAlgAutMk_eq`), arbitrary-field coordinate-projection separation on $k \times k$ (including over $\mathbb{Q}$), and contragredient preservation of Schur splitting and split central characters over arbitrary fields (`Algebra.Contragredient.isSchurSplit_iff`, `Module.IsSchurSplit.contragredient`, `Module.IsSchurSplit.centralCharacter_contragredient`).
2. **Algebra representation trace and cyclic quotient descent**: definition of `Algebra.repTrace k A M : A →ₗ[k] k` as $\mathrm{tr}_k \circ \rho_M$, cyclic commutation `Algebra.repTrace_mul_comm`, vanishing on `TauCeti.commutatorSubmodule k A` (`Algebra.repTrace_eq_zero_of_mem_commutatorSubmodule`), universal descent `Algebra.cyclicRepTrace k A M : TauCeti.cyclicQuotient k A →ₗ[k] k`, and faithfulness of cyclic descent (`Algebra.cyclicRepTrace_eq_iff`).
3. **Structural calculus of algebra representation traces**: identity evaluation $\tau_M(1_A) = \mathrm{finrank}_k M$ and scalar evaluation on finite free $k$-modules (`Algebra.repTrace_one`, `Algebra.repTrace_algebraMap`), subsingleton vanishing (`Algebra.repTrace_subsingleton`), $A$-linear isomorphism invariance (`Algebra.repTrace_congr`, `Algebra.cyclicRepTrace_congr`), short exact sequence $k$-freeness and trace additivity (`Algebra.free_of_exact`, `Algebra.repTrace_eq_add_of_exact`, `Algebra.repTrace_submodule_add_quotient`, `Algebra.repTrace_prod`, `Algebra.repTrace_pi`), composition-series filtration sums (`Algebra.repTrace_eq_sum_compositionSeries`), Jordan--Hölder multiplicity expansions (`Algebra.repTrace_eq_sum_compositionSeries_of_factors`, `Algebra.repTrace_eq_sum_jordanHolderMultiplicity`), external tensor multiplicativity (`Algebra.repTrace_tensorProduct_tmul`), homomorphism/inner/outer-twist trace identities (`Algebra.repTrace_twistModule_apply`, `Algebra.repTrace_twistModule_conjAlgAut`, `Algebra.repTrace_twistModule_eq_of_outerAlgAutMk_eq`), contragredient trace invariance (`Algebra.repTrace_contragredient_op`), and active separation witnesses over $\mathbb{Q}$.

**Main declarations**

- `Algebra.TwistModule.isSchurSplit_iff_of_surjective`, `Algebra.TwistModule.isSchurSplit_iff`, `Module.IsSchurSplit.twistModule`, `Module.IsSchurSplit.centralCharacter_twistModule`, `Module.IsSchurSplit.centralCharacter_twistModule_eq_of_outerAlgAutMk_eq`: arbitrary-field Schur-splitting and split central character equivariance for twisted modules.
- `Module.IsSchurSplit.self`, `Algebra.TwistModule.isSchurSplit_fst`, `Algebra.TwistModule.isSchurSplit_snd`, `Algebra.TwistModule.centralCharacter_isSchurSplit_fst_fstIdempotentCenter`, `Algebra.TwistModule.centralCharacter_isSchurSplit_snd_fstIdempotentCenter`, `Algebra.TwistModule.centralCharacter_isSchurSplit_prodCommTwistFst_fstIdempotentCenter`: arbitrary-field split central character separation on $k \times k$.
- `Algebra.Contragredient.isSchurSplit_iff`, `Module.IsSchurSplit.contragredient`, `Module.IsSchurSplit.centralCharacter_contragredient`: contragredient Schur-splitting and split central character compatibility over arbitrary fields.
- `Algebra.repTrace`, `Algebra.repTrace_def`, `Algebra.repTrace_apply`, `Algebra.repTrace_mul_comm`, `Algebra.repTrace_eq_zero_of_mem_commutatorSubmodule`, `Algebra.cyclicRepTrace`, `Algebra.cyclicRepTrace_def`, `Algebra.cyclicRepTrace_mk`, `Algebra.cyclicRepTrace_comp_mk`, `Algebra.cyclicRepTrace_eq_iff`: algebra representation trace and cyclic quotient descent.
- `Algebra.repTrace_one`, `Algebra.repTrace_algebraMap`, `Algebra.repTrace_subsingleton`, `Algebra.repTrace_congr`, `Algebra.cyclicRepTrace_congr`: rank at $1_A$, scalar evaluation, and isomorphism invariance.
- `Algebra.free_of_exact`, `Algebra.repTrace_eq_add_of_exact`, `Algebra.repTrace_submodule_add_quotient`, `Algebra.repTrace_prod`, `Algebra.repTrace_pi`, `Algebra.repTrace_eq_sum_compositionSeries`, `Algebra.repTrace_eq_sum_compositionSeries_of_factors`, `Algebra.repTrace_eq_sum_jordanHolderMultiplicity`: short exact freeness and additivity, products, composition-series sums, and Jordan--Hölder multiplicity expansion.
- `Algebra.repTrace_tensorProduct_tmul`, `Algebra.repTrace_twistModule_apply`, `Algebra.repTrace_twistModule`, `Algebra.repTrace_twistModule_conjAlgAut`, `Algebra.repTrace_twistModule_eq_of_outerAlgAutMk_eq`, `Algebra.repTrace_contragredient_op`, `Algebra.repTrace_fst_ne_repTrace_snd_rat`: external tensor multiplicativity, twist pullback, outer coset invariance, contragredient trace invariance, and rational non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Vanishing of representation traces on commutators, additivity across exact sequences and Jordan–Hölder series, multiplicativity on external tensor products, outer-automorphism invariance, and contragredient duality. (6 declarations; Curtis & Reiner 1981)

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Central Character Elements, Geck–Pfeiffer Schur Elements, and Split Block Idempotents

`PaperLib.RepresentationTheory.AlgebraRepresentation.SchurElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/SchurElement.lean) · 33 public theorems · 7 definitions · 956 lines

Building on `SymmetrizingTrace`, `RepresentationTrace`, and `Algebra.IsSchurSplit`, this module develops the characteristic-free representation theory of symmetric algebras $(A, \tau)$:

1. **Central character elements (`LinearMap.IsSymmetrizingTrace.centralCharElem`)**: for any left $A$-module $V$ over a commutative ring $R$, $z_V = \sum_i \tau_V(b_i) b_i^\vee$ satisfies $\tau(z_V x) = \tau_V(x)$, lies in `Subalgebra.center R A`, is independent of the choice of finite $R$-basis $b$ of $A$ and invariant under $A$-linear equivalence, and over a field $K$ annihilates every simple left $A$-module $W \not\simeq_A V$.
2. **Geck–Pfeiffer Schur elements, Casimir operator formula, and projectivity**: for a Schur-split left $A$-module $V$ over a field $K$, `schurElem` $c_V = \omega_V(z_V)$ satisfies $z_V \cdot v = c_V \cdot v$, the character-sum identity $\sum_i \tau_V(b_i)\tau_V(b_i^\vee) = c_V \dim_K V$, the characteristic-free Casimir operator formula $\sum_i b_i^\vee \cdot \varphi(b_i \cdot v) = (\mathrm{tr}_K(\varphi) \cdot c_V) \cdot v$ for every $\varphi \in \mathrm{End}_K(V)$, and the projectivity equivalence $c_V \ne 0 \iff \mathrm{Projective}_A(V)$ valid in all characteristics.
3. **Primitive central idempotents and central character basis in split semisimple symmetric algebras**: over a semisimple symmetric $K$-algebra $(A, \tau)$, $c_V \ne 0$ for every Schur-split simple module $V$, $e_V = c_V^{-1} z_V$ (`primitiveCentralIdempotent`) is a block idempotent (`Ring.IsBlockIdempotent`), any exhaustive pairwise non-isomorphic Schur-split simple family yields `CompleteOrthogonalIdempotents` exhausting all block idempotents of $A$, and the central character elements $\{z_{V_j}\}$ form a $K$-basis (`centralCharElemBasis`) of `Subalgebra.center K A`.
4. **Nontrivial positive semisimple and modular non-projective witnesses**: $M_2(\mathbb{Q})$ on $\mathbb{Q}^2$ (`schurElem = 1`, `primitiveCentralIdempotent = 1`) and `DualNumber ℚ` on its residue module $\mathbb{Q}$ (`schurElem = 0`, `¬ Module.Projective (DualNumber ℚ) V`).

**Main declarations**

- `LinearMap.IsSymmetrizingTrace.centralCharElem`, `LinearMap.IsSymmetrizingTrace.apply_centralCharElem_mul`, `LinearMap.IsSymmetrizingTrace.centralCharElem_mem_center`, `LinearMap.IsSymmetrizingTrace.centralCharElem_eq_of_basis`, `LinearMap.IsSymmetrizingTrace.centralCharElem_congr`, `LinearMap.IsSymmetrizingTrace.centralCharElem_smul_eq_zero_of_isEmpty_linearEquiv`.
- `LinearMap.IsSymmetrizingTrace.schurElem`, `LinearMap.IsSymmetrizingTrace.centralCharElem_smul_self`, `LinearMap.IsSymmetrizingTrace.schurElem_eq_of_basis`, `LinearMap.IsSymmetrizingTrace.schurElem_congr`, `LinearMap.IsSymmetrizingTrace.sum_repTrace_mul_repTrace_dualBasis_eq_schurElem_mul_finrank`, `LinearMap.IsSymmetrizingTrace.sum_dualBasis_smul_apply_smul_eq_trace_mul_schurElem`, `LinearMap.IsSymmetrizingTrace.schurElem_ne_zero_iff_projective`.
- `LinearMap.IsSymmetrizingTrace.schurElem_ne_zero_of_isSemisimpleRing`, `LinearMap.IsSymmetrizingTrace.primitiveCentralIdempotent`, `LinearMap.IsSymmetrizingTrace.isBlockIdempotent_primitiveCentralIdempotent`, `LinearMap.IsSymmetrizingTrace.completeOrthogonalIdempotents_primitiveCentralIdempotent`, `LinearMap.IsSymmetrizingTrace.setOf_isBlockIdempotent_eq_range_primitiveCentralIdempotent`, `LinearMap.IsSymmetrizingTrace.centralCharElemBasis`, `LinearMap.IsSymmetrizingTrace.exists_completeOrthogonalIdempotents_of_isSchurSplit`.
- `Matrix.schurElem_and_primitiveCentralIdempotent_fin_two_rat`, `DualNumber.not_projective_and_schurElem_eq_zero_rat`.

**Literature-linked results**

- *theorem, exact match* — Orthogonality and Casimir operator formulas for Geck–Pfeiffer Schur elements, nonvanishing criterion for projectivity, and complete orthogonal decomposition of the center in split semisimple symmetric algebras. (5 declarations; Geck & Pfeiffer 2000)

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Schur-Split Simple Modules, Central Characters, and External Tensor Simplicity

`PaperLib.RepresentationTheory.AlgebraRepresentation.SchurSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/SchurSplit.lean) · 43 public theorems · 8 definitions · 893 lines

Let $k$ be a commutative semiring or field and let $A$ be an associative unital $k$-algebra. Over an arbitrary base field $k$ (not necessarily algebraically closed), a simple left $A$-module $V$ is **Schur-split** over $k$ (`Module.IsSchurSplit k A V`) when the canonical scalar map $k \to \mathrm{End}_A(V)$ is surjective, so that every $A$-linear endomorphism of $V$ acts by a scalar in $k$.

**Main declarations**

- `Module.IsSchurSplit`, `Module.isSchurSplit_def`, `Module.isSchurSplit_iff`, `Module.isSchurSplit_iff_forall_exists_smul`: Schur-split simple module predicate and scalar characterizations.
- `Module.algebraMap_end_injective`, `Module.IsSchurSplit.endAlgEquiv`, `Module.IsSchurSplit.centralCharacter`, `Module.IsSchurSplit.smul_eq_centralCharacter_smul`, `Module.IsSchurSplit.centralCharacter_eq_of_ne_zero_of_smul_eq`, `Module.IsSchurSplit.centralCharacter_eq_centralCharacter`: split endomorphism equivalence and split central character API.
- `TauCeti.BialgebraModule.baseChangeIsScalarTower`, `IsSimpleModule.schurSplit_tfae`, `Module.isSchurSplit_iff_lsmul_surjective`, `Module.IsSchurSplit.baseChange`, `Module.isSchurSplit_iff_forall_field_isSimpleModule_baseChange`, `Module.IsSchurSplit.of_isAlgClosed`, `Module.IsSchurSplit.finiteDimensional_of_isMulCommutative`, `Module.IsSchurSplit.finrank_eq_one_of_isMulCommutative`, `Module.IsSchurSplit.congr`, `Module.isSchurSplit_congr_iff`, `Module.IsSchurSplit.centralCharacter_congr`: characterizations, Burnside density, field extensions, commutative collapse, and isomorphism invariance.
- `Module.IsSchurSplit.tensorSubmoduleOrderIso`, `Module.IsSchurSplit.isSimpleModule_tensorProduct_iff`, `Module.IsSchurSplit.tensorEndAlgEquiv`, `Module.IsSchurSplit.tensorProduct`: external tensor submodule lattice, simplicity criterion, and endomorphism algebra isomorphism.
- `Matrix.isSchurSplit_fin_two_rat`, `QuadraticAlgebra.isSimpleModule_neg_one_zero_rat`, `QuadraticAlgebra.not_isSchurSplit_neg_one_zero_rat`, `Module.exists_isSchurSplit_and_exists_not_isSchurSplit_rat`: witnesses over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Schur splitting with Burnside surjectivity A → End_k(V) and absolute simplicity under scalar field extension, and simplicity of external tensor products of Schur-split modules. (6 declarations; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Simultaneous Burnside–Wedderburn Density, Constituent Extraction, and Modular Obstructions

`PaperLib.RepresentationTheory.AlgebraRepresentation.SimultaneousDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/SimultaneousDensity.lean) · 21 public theorems · 1 definitions · 575 lines

Let $k$ be a commutative semiring or field and let $A$ be an associative unital $k$-algebra. Over an arbitrary field $k$ (of arbitrary characteristic, not necessarily algebraically closed), this module establishes simultaneous Burnside–Wedderburn density for finite pairwise non-isomorphic families of finite-dimensional Schur-split simple left $A$-modules, extracts finite pairwise non-isomorphic simple constituent representatives along composition series without Artinian ring assumptions on $A$, and constructs the sharp structural counterexample modules illustrating the semisimplicity and characteristic-$p$ hypotheses in the Brauer–Nesbitt theorem:

1. **Product action homomorphism and simultaneous Burnside–Wedderburn density**: defines the bundled coordinatewise action homomorphism `Algebra.piLsmul` ($A \to_k \prod_{i \in \iota} \mathrm{End}_k(S_i)$) over any commutative semiring $k$ and arbitrary index type $\iota$; proves over any field $k$ and finite $\iota$ that every $A$-endomorphism of $\prod_{i \in \iota} S_i$ acts diagonally by $k$-scalars (`Module.IsSchurSplit.end_pi_exists_smul`), deduces surjectivity of `Algebra.piLsmul` (`Module.IsSchurSplit.piLsmul_surjective`) and single-factor operator isolation (`Module.IsSchurSplit.exists_lsmul_eq_and_eq_zero_of_ne`), constructs a characteristic-free idempotent $k$-endomorphism of trace $1$ on any nontrivial finite-dimensional $k$-vector space (`Module.exists_isIdempotentElem_end_trace_eq_one`), and exhibits both positive and negative surjectivity witnesses over $\mathbb{Q}$.
2. **Finite-length simple constituent representatives without `IsArtinianRing A`**: records $k$-finite-dimensionality (`CompositionSeries.finiteDimensional_subquotient`) of composition subquotients; extracts from any composition series $s$ a finite subset of indices $I \subseteq \mathrm{Fin}\,s.\mathrm{length}$ whose subquotients are pairwise non-isomorphic over $A$ and represent every factor of $s$ (`CompositionSeries.exists_pairwise_noniso_finset`); and characterizes non-vanishing Jordan–Hölder multiplicity via membership in $I$ (`CompositionSeries.jordanHolderMultiplicity_ne_zero_iff_exists_mem`).
3. **Sharp structural counterexamples for Brauer–Nesbitt hypotheses**: equips `Submodule.compatibleEndSubalgebra` with its canonical ring and finite-length module instances over commutative rings and fields; proves on the upper-triangular subalgebra $T_2(k) \subseteq \mathrm{End}_k(k^2)$ over any field $k$ that the invariant line $L$ and quotient $k^2 / L$ are $1$-dimensional simple $T_2(k)$-modules whose direct product $L \times (k^2 / L)$ is semisimple and shares all Jordan–Hölder multiplicities with $k^2$ (`Submodule.jordanHolderMultiplicity_upperTriangular_eq_semisimplification`) yet is not $T_2(k)$-isomorphic to $k^2$ (`Submodule.isEmpty_upperTriangular_linearEquiv_semisimplification`); and computes $[k^n : k] = n$ versus $[\{0\} : k] = 0$ over any field $k$ (`Module.jordanHolderMultiplicity_self`, `Module.jordanHolderMultiplicity_fin_fun_self`, `Module.jordanHolderMultiplicity_punit_self`).

**Main declarations**

- `Algebra.piLsmul`, `Algebra.piLsmul_def`, `Algebra.piLsmul_apply`, `Algebra.piLsmul_apply_apply`: bundled product action $k$-algebra homomorphism $A \to_k \prod_i \mathrm{End}_k(S_i)$.
- `Module.IsSchurSplit.end_pi_exists_smul`, `Module.IsSchurSplit.piLsmul_surjective`, `Module.IsSchurSplit.exists_lsmul_eq_and_eq_zero_of_ne`, `Module.exists_isIdempotentElem_end_trace_eq_one`, `Module.exists_piLsmul_surjective_and_not_piLsmul_surjective_rat`: simultaneous Burnside–Wedderburn density, single-factor isolation, rank-one trace-one projections, and separation witnesses over $\mathbb{Q}$.
- `CompositionSeries.finiteDimensional_subquotient`, `CompositionSeries.exists_pairwise_noniso_finset`, `CompositionSeries.jordanHolderMultiplicity_ne_zero_iff_exists_mem`: simple constituent extraction without Artinian ring assumptions.
- `Submodule.instRingCompatibleEndSubalgebra`, `Submodule.instIsNoetherianCompatibleEndSubalgebra`, `Submodule.instIsArtinianCompatibleEndSubalgebra`, `Submodule.finrank_upperTriangularLine`, `Submodule.finrank_quotient_upperTriangularLine`, `Submodule.isSimpleModule_upperTriangularLine`, `Submodule.isSimpleModule_quotient_upperTriangularLine`, `Submodule.isSemisimpleModule_upperTriangular_semisimplification`, `Submodule.isEmpty_upperTriangular_linearEquiv_semisimplification`, `Submodule.jordanHolderMultiplicity_upperTriangular_eq_semisimplification`, `Module.jordanHolderMultiplicity_self`, `Module.jordanHolderMultiplicity_fin_fun_self`, `Module.jordanHolderMultiplicity_punit_self`: upper-triangular semisimplification and field multiplicity obstructions.

**Literature-linked results**

- *theorem, exact match* — Simultaneous Burnside–Wedderburn density A → ∏_i End_k(S_i) for pairwise non-isomorphic Schur-split simple modules, constituent extraction along composition series, and upper-triangular non-semisimple counterexamples. (5 declarations; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic Algebra. II*


### Symmetrizing Traces, Dual Bases, Radon–Nikodym Central Units, and the Higman Ideal

`PaperLib.RepresentationTheory.AlgebraRepresentation.SymmetrizingTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraRepresentation/SymmetrizingTrace.lean) · 58 public theorems · 6 definitions · 859 lines

Characteristic-free ring-theoretic foundations of symmetric algebras $(A, \tau)$ over an arbitrary commutative ring $R$:

1. **Symmetrizing traces, associative bilinear forms, and Gram determinants**: `LinearMap.IsSymmetrizingTrace τ` packages traciality $\tau(a b) = \tau(b a)$ together with perfectness (`LinearMap.IsPerfPair`) of the multiplication pairing $(a, b) \mapsto \tau(a b)$; one-to-one correspondence with symmetric associative bilinear forms via $f(x, y) = f(x y, 1)$, the Gram-determinant criterion `LinearMap.isSymmetrizingTrace_iff_isUnit_det`, and collapse to `LinearMap.IsSymmetricFrobeniusFunctional` over fields.
2. **Dual bases, coordinate expansions, structure constants, and Radon–Nikodym central units**: `LinearMap.IsSymmetrizingTrace.dualBasis` constructs $(b_i^\vee)_{i \in \iota}$ without `[DecidableEq ι]`, proves left/right biorthogonality, uniqueness, bidual involutivity, primal and dual coordinate expansions, structure-constant multiplication formulas, and the finiteness- free central-unit Radon–Nikodym theorem `LinearMap.IsSymmetrizingTrace.existsUnique_mem_center_isUnit_of_isSymmetrizingTrace`.
3. **Scalar extension (`Module.Dual.baseChange`)**: `LinearMap.IsSymmetrizingTrace.baseChange` and `LinearMap.IsSymmetrizingTrace.baseChange_dualBasis` along any commutative $R$-algebra $S$.
4. **Casimir intertwining identities and the Higman ideal**: tensor Casimir identities in $A \otimes_R A$, the $Z_R(A)$-linear Higman transfer map `higmanMap`, and complete basis and trace invariance of the Higman ideal `higmanIdeal` (`higmanIdeal_eq_of_basis_of_trace`).
5. **Nontrivial witnesses**: `Matrix.traceLinearMap (Fin 2) ℚ ℚ` (`higmanIdeal = ⊤`) and `DualNumber R` with `TrivSqZeroExt.sndHom R R` (`higmanIdeal ≠ ⊤` on `DualNumber ℚ`).

**Main declarations**

- `LinearMap.IsSymmetrizingTrace`, `LinearMap.isSymmetrizingTrace_def`, `LinearMap.isSymmetrizingTrace_iff`, `LinearMap.BilinForm.eq_mul_compr₂_flip_one`, `LinearMap.BilinForm.isSymm_iff_flip_one_mul_comm`, `LinearMap.isUnit_det_toMatrix_mul_compr₂_iff_isPerfPair`, `LinearMap.isSymmetrizingTrace_iff_isUnit_det`, `LinearMap.isSymmetrizingTrace_iff_isSymmetricFrobeniusFunctional`.
- `LinearMap.IsSymmetrizingTrace.dualBasis`, `LinearMap.IsSymmetrizingTrace.dualBasis_dualBasis`, `LinearMap.IsSymmetrizingTrace.eq_dualBasis_of_apply_mul`, `LinearMap.IsSymmetrizingTrace.sum_apply_mul_dualBasis`, `LinearMap.IsSymmetrizingTrace.self_mul_dualBasis_eq_sum`, `LinearMap.IsSymmetrizingTrace.dualBasis_mul_self_eq_sum`, `LinearMap.IsSymmetrizingTrace.twistCenterUnit`, `LinearMap.IsSymmetrizingTrace.existsUnique_mem_center_isUnit_of_isSymmetrizingTrace`, `LinearMap.IsSymmetrizingTrace.dualBasis_eq_inv_twistCenterUnit_mul`.
- `LinearMap.IsSymmetrizingTrace.baseChange`, `LinearMap.IsSymmetrizingTrace.baseChange_dualBasis`.
- `LinearMap.IsSymmetrizingTrace.sum_mul_tmul_dualBasis_eq`, `LinearMap.IsSymmetrizingTrace.higmanLinearMap`, `LinearMap.IsSymmetrizingTrace.higmanMap`, `LinearMap.IsSymmetrizingTrace.higmanIdeal`, `LinearMap.IsSymmetrizingTrace.higmanIdeal_eq_of_basis_of_trace`.
- `Matrix.isSymmetrizingTrace_traceLinearMap_fin_two_rat`, `Matrix.higmanIdeal_fin_two_rat`, `DualNumber.isSymmetrizingTrace_sndHom`, `DualNumber.dualBasis_dualNumberBasis`, `DualNumber.higmanIdeal_ne_top_rat`.

**Literature-linked results**

- *theorem, exact match* — Gram-determinant criterion for symmetrizing traces, uniqueness of central Radon–Nikodym units, Casimir tensor invariance, centrality of the Higman map, and basis/trace independence of the Higman ideal. (5 declarations; Broué 2009)
- *theorem, close match* — Higman's dual-basis trace transfer operator and ideal criterion for relative projectivity. (2 declarations; Higman 1955)

**Sources**: [Broué 2009](https://doi.org/10.1307/mmj/1242071686), *Higman's criterion revisited*; [Higman 1955](https://doi.org/10.4153/cjm-1955-052-4), *Induced and Produced Modules*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*


