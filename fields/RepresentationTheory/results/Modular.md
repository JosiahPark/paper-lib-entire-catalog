# Modular

Area `PaperLib.RepresentationTheory.Modular` of DeepMind's PaperLib: 34 modules, 1,308 public theorems, 448 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrauerQuotient/Defs` | 32 | Equivariant Linear Maps, Contragredient Function Actions, and the Intrinsic Brauer Construction |
| `BrauerQuotient/PermutationIso` | 41 | Brauer Permutation Isomorphism, Normalizer/Weyl Actions, and Equivariant Functoriality |
| `BrauerQuotient/SubmoduleLattice` | 40 | Conjugation Covariance, Trace-Saturated Submodule Lattices, and Idempotent Splittings |
| `BrauerQuotient/TraceAlgebra` | 50 | Brauer Quotient Algebras, Mackey Trace Product, and Rosenberg's Lemma |
| `BrauerQuotient/TraceDefectGroup` | 24 | Trace Defect Groups and Equivalence with Broué–Brauer Vertices |
| `BrauerSimpleCount` | 62 | Brauer's Simple Counting Theorem, Projective Covers, and Tensor Summands |
| `BroueWeight` | 60 | Broué Weight Pairs, Weyl Direct-Summand Descent, and Broué–Brauer Vertices |
| `CartanCokernel` | 44 | Projective Module Dimension Divisibility and the Cartan Homomorphism Cokernel |
| `FrobeniusFixed/Basic` | 7 | Prime-to-$p$ Profinite Torus Instances and Matrix Conjugacy Class Equivalence |
| `FrobeniusFixed/MultisetFiniteness` | 10 | Krull--Schmidt Multiset Invariant and Finiteness of Frobenius-Fixed Representations |
| `FrobeniusFixed/WeightDecomposition` | 6 | Character Weight Decomposition and Coprime-by-$p$-adic Block Classification |
| `GreenCorrespondence` | 21 | Green's Correspondence and Trivial-Intersection Specializations |
| `GreenSource` | 50 | Green Sources, $p'$-Dimension Criteria, and Mackey Off-Diagonal Splittings |
| `GreenVertex` | 89 | Green Vertices, Rosenberg's Lemma, and the Stable Endomorphism Algebra |
| `HellerOperator` | 70 | Heller Syzygy and Cosyzygy Operators on Modular Representations |
| `HellerReiner` | 104 | Heller–Reiner Cyclic Building Blocks and Cocycle Elimination |
| `ModularHermite` | 36 | Bihomogeneous Symmetric Polynomials and Characteristic-Free Modular Hermite Reciprocity |
| `ModularVandermonde` | 2 | Characteristic-Free Modular Vandermonde Division and Symmetric-to-Exterior Plethysm |
| `MoritaContext` | 56 | Strict Morita Contexts, Block Decomposition Invariance, and Green Condensation |
| `PPermutation/Basic` | 24 | $p$-Permutation Modules, Closure Properties, and Permutation Function Modules |
| `PPermutation/Induced` | 22 | Induced $p$-Permutation Modules and the Universal Finite $G$-Set |
| `PPermutation/SylowCriterion` | 20 | Sylow-$p$ Transfer Retraction, Frobenius Shearing, and the Sylow Restriction Criterion |
| `PPermutation/TorsionSupport` | 34 | $p$-Power Torsion Modules, Fixed-Point Support, Localized Length, and Thick Closure |
| `PadicJordan` | 52 | Continuous Modular $p$-adic Jordan Classification and Frobenius Twists |
| `PermutationPlethysm` | 10 | Permutation Plethysm Decompositions, Direct-Sum Plethysms, and Poincaré Duality |
| `RegularTrace` | 32 | Submodule Relative Traces, Fong–Reynolds Annihilation, and $p$-Regular Centralizer Quotients |
| `RelativeProjectiveTo` | 51 | Relative Projectivity and Injectivity with Respect to a Module |
| `RelativeStableCategory` | 38 | The Relative Stable Category Modulo a Module |
| `ScottModule` | 48 | Trivial-Source Modules and Burry–Scott Modules |
| `SemisimpleQuotient` | 9 | Jacobson Annihilators and Wedderburn–Artin Semisimple Quotients |
| `UniserialJordan` | 35 | Truncated Polynomial Algebras, Uniserial Modules, and Unipotent Jordan Blocks |
| `UpperUnipotent` | 23 | Two-Dimensional Upper Unipotent Representations, Symmetric Powers, and Regular Splittings |
| `VertexSource` | 80 | Relative Projectivity, Krull–Schmidt Decomposition, Vertices, and Sources |
| `WittProjectiveLift` | 26 | Witt Vector Complete DVRs, Projective Lifting, and Brauer's Defect-Zero Criterion |

### Equivariant Linear Maps, Contragredient Function Actions, and the Intrinsic Brauer Construction

`PaperLib.RepresentationTheory.Modular.BrauerQuotient.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerQuotient/Defs.lean) · 32 public theorems · 9 definitions · 315 lines

This module lays the core definitions for the intrinsic Brauer construction $M(P) = M^P / \sum_{Q < P} \mathrm{im}(\mathrm{Tr}_Q^P)$:

- Finite-conjugation `Finite` instances for mapped and conjugated subgroups.
- $G$-equivariant $R$-linear maps (`MulAction.IsEquivariantLinearMap`) and equivariant retracts (`MulAction.IsEquivariantRetract`).
- The contragredient `DistribMulAction` of $G$ on $X \to R$ (`MulAction.instDistribMulActionPermFun`, scoped under `MulAction.PermFun`), with non-tautology witnesses on $\mathrm{Fin}\,2$ and $\mathrm{Fin}\,3$.
- Fixed-point submodules $M^P$ (`MulAction.fixedPointsSubmodule`), subgroup relative trace maps $\mathrm{Tr}_Q^P : M^Q \to_R M^P$ (`MulAction.subgroupRelativeTraceMap`), proper subgroup trace submodules (`MulAction.properSubgroupTraceSubmodule`, `MulAction.relativeTraceSumSubmodule`), and the intrinsic Brauer quotient `MulAction.IntrinsicBrauerQuotient` with its canonical projection `MulAction.intrinsicBrauerQuotientMk`.

**Main declarations**

- `Subgroup.instFiniteSubgroupMapEnd`, `Subgroup.instFiniteConjPointwiseSMul`.
- `MulAction.IsEquivariantLinearMap`, `MulAction.IsEquivariantRetract`, `MulAction.instDistribMulActionPermFun`, `MulAction.instSMulCommClassPermFun`, `MulAction.not_isEquivariantLinearMap_single_comp_proj`, `MulAction.not_isEquivariantRetract_const_perm_fin_three`.
- `MulAction.fixedPointsSubmodule`, `MulAction.subgroupRelativeTraceMap`, `MulAction.properSubgroupTraceSubmodule`, `MulAction.relativeTraceSumSubmodule`, `MulAction.IntrinsicBrauerQuotient`, `MulAction.intrinsicBrauerQuotientMk`.

**Literature-linked results**

- *theorem, exact match* — Basic properties of relative traces and inclusion of the proper-subgroup trace sum inside M^P. (3 declarations; Broué 1985; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Brauer Permutation Isomorphism, Normalizer/Weyl Actions, and Equivariant Functoriality

`PaperLib.RepresentationTheory.Modular.BrauerQuotient.PermutationIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerQuotient/PermutationIso.lean) · 41 public theorems · 8 definitions · 592 lines

This module proves the canonical Brauer permutation isomorphism $(X^P \to R) \simeq_R (X \to R)(P)$ for finite $G$-sets in characteristic $p$, equips $M^P$ and $M(P)$ with normalizer $N_G(P)$ and Weyl-group $W_G(P) = N_G(P)/P$ (`Subgroup.WeylGroup`) actions, proves $N_G(P)$- and $W_G(P)$-equivariance of the Brauer permutation isomorphism, and develops the equivariant Brauer functor $f \mapsto f(P)$ on $R[G]$-modules and equivariant retracts.

**Main declarations**

- `MulAction.brauerFixedPointRestriction`, `MulAction.brauerFixedPointInclusion`, `MulAction.brauerPermutationSection`, `MulAction.index_dvd_of_proper_pGroup`, `MulAction.orbitRelativeTraceElem`, `MulAction.eq_sum_orbitRelativeTraceElem_of_mem_ker`, `MulAction.properSubgroupTraceSubmodule_le_ker_brauerFixedPointRestriction`, `MulAction.brauerPermutationProjection`, `MulAction.properSubgroupTraceSubmodule_eq_ker_brauerFixedPointRestriction`, `MulAction.brauerPermutationEquiv`.
- `MulAction.instDistribMulActionNormalizerFixedPointsSubmodule`, `MulAction.instDistribMulActionWeylGroupFixedPointsSubmodule`, `MulAction.conj_smul_mem_fixedPointsSubmodule`, `MulAction.smul_subgroupRelativeTraceMap_coe`, `MulAction.smul_relativeTraceSumSubmodule_le`, `MulAction.properSubgroupTraceSubmodule_normalizer_smul_mem`, `MulAction.instDistribMulActionNormalizerBrauerQuotient`, `MulAction.instDistribMulActionWeylGroupBrauerQuotient`.
- `MulAction.brauerPermutationEquiv_normalizer_smul`, `MulAction.brauerPermutationEquiv_weylGroup_smul`, `MulAction.brauerPermutationEquiv_symm_normalizer_smul`, `MulAction.brauerPermutationEquiv_symm_weylGroup_smul`, `MulAction.fixedPointsSubmoduleMap`, `MulAction.brauerQuotientLinearMap`, `MulAction.IsEquivariantRetract.brauerQuotient_normalizer`, `MulAction.IsEquivariantRetract.brauerQuotient_weylGroup`.

**Literature-linked results**

- *theorem, exact match* — Identification of the kernel of fixed-point restriction with the proper-subgroup relative trace submodule and preservation of equivariant retracts under the Brauer functor. (3 declarations; Broué 1985; Thévenaz 1995; Linckelmann 2018)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Conjugation Covariance, Trace-Saturated Submodule Lattices, and Idempotent Splittings

`PaperLib.RepresentationTheory.Modular.BrauerQuotient.SubmoduleLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerQuotient/SubmoduleLattice.lean) · 40 public theorems · 7 definitions · 562 lines

This module develops conjugation covariance of the intrinsic Brauer construction $c_{g,P} : M(P) \simeq_R M(g P g^{-1})$ intertwining the Weyl actions, establishes the order isomorphism between trace-saturated $P$-fixed submodules $M_{<P}^P \le U \le M^P$ and submodules of $M(P)$ together with normalizer/Weyl invariance compatibility, proves $W_G(P)$-equivariant idempotent splittings $M(P) = \mathrm{im}(e(P)) \oplus \ker(e(P))$ and the nonvanishing criterion for $e(P)$, and records concrete $\mathfrak{S}_3$ witnesses over $\mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `MulAction.smul_relativeTraceSumSubmodule`, `MulAction.fixedPointsConjLinearEquiv`, `MulAction.brauerQuotientConjLinearEquiv`, `MulAction.brauerQuotientConjLinearEquiv_weylGroup_smul`, `MulAction.brauerQuotientLinearMap_conj_apply`, `MulAction.brauerQuotientLinearMap_conj_smul_ne_zero_iff`.
- `MulAction.brauerQuotientSubmodule`, `MulAction.brauerQuotientSubmoduleLift`, `MulAction.IsTraceSaturatedFixedSubmodule`, `MulAction.brauerQuotientSubmoduleOrderIso`, `MulAction.nontrivialBrauerSubmoduleEquiv`, `MulAction.isWeylInvariant_brauerQuotientSubmodule_iff`, `MulAction.isNormalizerInvariant_brauerQuotientSubmoduleLift_iff`, `MulAction.brauerQuotientSubmoduleLift_map_brauerQuotientConjLinearEquiv`.
- `MulAction.isIdempotentElem_brauerQuotientLinearMap`, `MulAction.weylGroup_smul_range_brauerQuotientLinearMap_le`, `MulAction.weylGroup_smul_ker_brauerQuotientLinearMap_le`, `MulAction.isCompl_range_ker_brauerQuotientLinearMap`, `MulAction.brauerQuotientSubmodule_range_inf_fixedPoints_eq_range_brauerQuotientLinearMap`, `MulAction.brauerQuotientLinearMap_ne_zero_iff`.
- `MulAction.permFinThreeSwapSubgroup_ne_bot`, `MulAction.isPGroup_permFinThreeSwapSubgroup`, `MulAction.nontrivial_intrinsicBrauerQuotient_perm_fin_three`, `MulAction.properSubgroupTraceSubmodule_perm_fin_three_ne_bot`, `MulAction.isTraceSaturatedFixedSubmodule_fixedPointsSubmodule_perm_fin_three`, `MulAction.not_isTraceSaturatedFixedSubmodule_bot_perm_fin_three`, `MulAction.exists_proper_idempotent_brauerQuotientLinearMap_ne_zero_perm_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Equivariant correspondence of Weyl-invariant submodules of M(P) and preservation of idempotent direct-sum decompositions. (3 declarations; Broué 1985; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Brauer Quotient Algebras, Mackey Trace Product, and Rosenberg's Lemma

`PaperLib.RepresentationTheory.Modular.BrauerQuotient.TraceAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerQuotient/TraceAlgebra.lean) · 50 public theorems · 18 definitions · 1,323 lines

This module develops the ring- and algebra-theoretic infrastructure of the Brauer construction for finite $G$-algebras over a commutative base ring $R$.

**Main declarations**

- Fixed-point subalgebra compatibility (`FixedPoints.subalgebra` with `MulAction.toSubmodule_fixedPoints_subalgebra`, `MulAction.fixedPointsSubalgebraEquivFixedPointsSubmodule`, `MulAction.fixedPoints_subalgebra_antitone`, `MulAction.fixedPoints_subalgebra_bot`).
- Frobenius reciprocity and transitivity for relative trace maps (`MulAction.subgroupRelativeTraceMap_mul_right`, `MulAction.subgroupRelativeTraceMap_mul_left`, `MulAction.subgroupRelativeTraceMap_of_le`, `MulAction.subgroupRelativeTraceMap_comp`).
- Two-sided relative trace ideals (`MulAction.relativeTraceIdeal`, `MulAction.relativeTraceSumIdeal`), intrinsic Brauer quotient algebra (`MulAction.IntrinsicBrauerAlgebra`, `MulAction.brauerAlgebraMk`), and linear equivalence `MulAction.intrinsicBrauerQuotientEquivAlgebra`.
- Conjugation $G$-algebra action on $R[G]$ (scoped under `MulAction.BrauerAlg`), identification $(R[G])^G \simeq_R Z(R[G])$, and Brauer's isomorphism `MulAction.brauerAlgebraEquivMonoidAlgebra`.
- Mackey's relative trace product formula (`MulAction.subgroupRelativeTraceMap_mul_subgroupRelativeTraceMap_mem_iSup`, `MulAction.relativeTraceIdeal_mul_le`) and Rosenberg's lemma (`IsIdempotentElem.mem_of_mem_sup_ideal`, `IsIdempotentElem.mem_of_mem_biSup_ideal`, `IsIdempotentElem.mem_of_mem_iSup_ideal`).
- Concrete $\mathfrak{S}_3$ and $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Mackey product formula for relative trace ideals in a G-algebra and Rosenberg's lemma for primitive/local-corner idempotents in sums of two-sided ideals. (4 declarations; Rosenberg 1961; Thévenaz 1995; Linckelmann 2018)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*; [Rosenberg 1961](https://doi.org/10.1007/bf01210971), *Blocks and centres of group algebras*


### Trace Defect Groups and Equivalence with Broué–Brauer Vertices

`PaperLib.RepresentationTheory.Modular.BrauerQuotient.TraceDefectGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerQuotient/TraceDefectGroup.lean) · 24 public theorems · 7 definitions · 1,092 lines

This module develops trace defect groups of local-corner idempotents in finite $G$-algebras and proves their equivalence with Broué–Brauer vertices on $p$-permutation endomorphism algebras.

**Main definitions**

- In `PaperLib.RepresentationTheory.Modular`:
- `IsTraceDefectGroup`: trace defect group at $p$ of an invariant element $e \in A^G$.
- `endConjAction`: conjugation $G$-algebra action on $\mathrm{End}_R(M)$, scoped under `PaperLib.RepresentationTheory.Modular.EndConj`.
- `permFinThreeCosetTrivProj`: equivariant idempotent projection onto the trivial summand of $\mathbb{F}_3[\mathfrak{S}_3 / A_3]$.

**Main results**

- In `PaperLib.RepresentationTheory.Modular`:
- `IsTraceDefectGroup.conj_smul`, `exists_isTraceDefectGroup`, `IsTraceDefectGroup.exists_conj_eq`, `brauerAlgebraMk_ne_zero_of_isTraceDefectGroup`: conjugation closure, existence, $G$-conjugacy uniqueness, and Brauer quotient nonvanishing of trace defect groups.
- `isEquivariantLinearMap_iff_mem_fixedPointsSubalgebra_top`, `isSubconjugate_of_mem_relativeTraceIdeal_of_brauerQuotientLinearMap_ne_zero`, `brauerQuotientLinearMap_eq_zero_iff_mem_relativeTraceSumIdeal`, `isTraceDefectGroup_end_iff_isBroueBrauerVertex`: equivariant identification with `FixedPoints.subalgebra`, trace subconjugacy, vanishing equivalence on $p$-permutation modules, and equivalence between trace defect groups and Broué–Brauer vertices.

**Literature-linked results**

- *theorem, exact match* — Existence, p-group property, and G-conjugacy uniqueness of defect groups of local-corner idempotents, nonvanishing under br_P, and equivalence with Broué–Brauer vertices. (5 declarations; Green 1958; Broué 1985; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*; [Green 1958](https://doi.org/10.1007/bf01558601), *On the indecomposable representations of a finite group*


### Brauer's Simple Counting Theorem, Projective Covers, and Tensor Summands

`PaperLib.RepresentationTheory.Modular.BrauerSimpleCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BrauerSimpleCount.lean) · 62 public theorems · 28 definitions · 1,481 lines

For a finite group $G$ and a field $k$, this module proves Serre's structural theorems in modular representation theory (Serre, *Linear Representations of Finite Groups*, §§14.3–14.4, §15.5):

1. **Mod-commutator Freshman's dream and $p$-commutator radical** (`pCommRadical`): in char $p$, $(a + b)^p \equiv a^p + b^p \pmod{[A, A]}$, and $T_p(A) = \{x \mid \exists m,\, x^{p^m} \in [A, A]\}$ is a $k$-submodule containing $[A, A]$ and $J(A)$ (for semiprimary $A$).
2. **Matrix traces and split Artin–Wedderburn**: $[M_d(k), M_d(k)] = \ker(\mathrm{tr})$ and $\mathrm{tr}(M^{p^m}) = \mathrm{tr}(M)^{p^m}$, giving $\dim_k(A / T_p(A)) = |\mathrm{SimpleSubmoduleClasses}(A / J(A))|$ for alg. closed char-$p$ $k$.
3. **Group algebra $p$-regular classes and Brauer's counting theorem**: on $k[G]$, $[k[G], k[G]] = \ker(\mathrm{conjClassSumMap})$ and $T_p(k[G]) = \ker(\mathrm{pFreeClassMap})$.
4. **Projective covers and PIM–simple bijection**: unique projective covers in `FDRep k G`, `ProjIndecClasses k G ≃ TauCeti.SimpleClasses (FDRep k G)` via $P \mapsto P / J(k[G]) P$, and finiteness of both class types.
5. **Projective tensor summands (`projective_tensor_right`)**: projectives form a tensor ideal, every PIM $P'$ is a retract of $P \otimes X$ (and $X \otimes P$) for simple $X$ when $P \neq 0$ is projective, and every subquotient $S$ of $V$ gives a retract $S \otimes P$ of $V \otimes P$.
6. **Concrete modular witness**: $S_3$ in char $2$ over `AlgebraicClosure (ZMod 2)` has $2$ $2$-regular classes, $2$ simple classes, and $2$ PIM classes.

**Public declarations** (extracted from source; the module docstring lists none)

`add_pow_prime_sub_mem_commutatorSubmodule`, `pow_prime_mem_commutatorSubmodule`, `pow_prime_pow_mem_commutatorSubmodule`, `add_pow_prime_pow_sub_mem_commutatorSubmodule`, `sum_pow_prime_pow_sub_mem_commutatorSubmodule`, `pCommRadical`, `mem_pCommRadical_iff`, `commutatorSubmodule_le_pCommRadical`, `jacobson_le_pCommRadical`, `comap_pCommRadical_of_surjective_nilpotent_ker`, `quotientPCommRadicalEquivOfSurjective`, `commutatorSubmodule_matrix_eq_ker_trace`, `trace_pow_prime_pow`, `finrank_quotient_pCommRadical_eq_card_simpleSubmoduleClasses`, `IsPRegularConjClass`, `isPRegularConjClass_mk_iff`, `isPRegularConjClass_iff_not_dvd_orderOf`, `PRegularConjClasses`, `conjClassSumMap`, `conjClassSumMap_single_mk`, `conjClassSumMap_single_of_ne`, `ker_conjClassSumMap`, `pFreeClass`, `pFreeClassMap`, `pFreeClassMap_single_self`, `pFreeClassMap_single_of_ne`, `pFreeClassMap_surjective`, `ker_pFreeClassMap`, `finrank_quotient_pCommRadical_monoidAlgebra`, `asModuleLinearMap`, `fdRepHomOfAsModuleLinearMap`, `asModuleLinearMap_fdRepHomOfAsModuleLinearMap`, `fdRepHomOfAsModuleLinearMap_asModuleLinearMap`, `asModuleLinearMap_id`, `asModuleLinearMap_comp`, `asModuleLinearMap_zero`, `asModuleLinearMap_injective`, `epi_fdRep_iff_surjective`, `projective_fdRep_iff_moduleProjective`, `indecomposable_fdRep_iff_isIndecomposableModule` …

**Literature-linked results**

- *theorem, exact match* — Brauer's counting theorem (number of simple modules = number of PIMs = number of p-regular conjugacy classes over an algebraically closed field of char p) and projectivity of P ⊗ M. (5 declarations; Serre 1977; Curtis & Reiner 1981)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*


### Broué Weight Pairs, Weyl Direct-Summand Descent, and Broué–Brauer Vertices

`PaperLib.RepresentationTheory.Modular.BroueWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/BroueWeight.lean) · 60 public theorems · 22 definitions · 743 lines

This module develops Broué weight pairs $(P, s)$ and their diagonal $G$-conjugacy orbits, proves Broué's bijections between trace-saturated normalizer Brauer weights $(P, U)$ and Weyl-invariant Brauer-quotient weights $(P, V)$ together with the induced bijection on $G$-conjugacy quotient sets, establishes $p$-permutation descent from $M$ to $M(P)$ and to Weyl direct-summand Brauer weights over $W_G(P) = N_G(P)/P$ in characteristic $p$, and proves conjugation invariance and existence of Broué–Brauer vertices for nonzero $G$-equivariant endomorphisms alongside the $\mathfrak{S}_2$ counterexample separating Weyl-invariant weights from Weyl direct-summand weights. All results are formalized under standard Lean axioms.

**Main declarations**

- `MulAction.BrouePair`, `MulAction.IsBroueConjugate`, `MulAction.brouePairSetoid`, `MulAction.BrauerWeightPair`, `MulAction.IsNormalizerBrauerWeight`, `MulAction.IsTraceSaturatedBrauerWeight`, `MulAction.IsWeylBrauerWeight`, `MulAction.IsWeylDirectSummand`, `MulAction.IsWeylSummandBrauerWeight`, `MulAction.brauerWeightConj`, `MulAction.IsBrauerWeightConjugate`, `MulAction.IsBroueBrauerVertex`.
- `MulAction.toBrauerWeightPair`, `MulAction.ofBrauerWeightPair`, `MulAction.traceSaturatedEquivWeylBrauerWeight`, `MulAction.traceSaturatedClassEquivWeylBrauerClass`, `MulAction.IsPPermutationModule.intrinsicBrauerQuotient_weylGroup`, `MulAction.IsWeylSummandBrauerWeight.isPPermutationModule_summand`, `MulAction.IsBroueBrauerVertex.conj_smul`, `MulAction.exists_isBroueBrauerVertex_of_ne_zero`, `MulAction.exists_isWeylBrauerWeight_not_isWeylSummandBrauerWeight_perm_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Preservation of p-permutation modules under the Brauer functor M ↦ M(P) as k[N_G(P)/P]-modules. (2 declarations; Broué 1985; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Linckelmann 2018](https://doi.org/10.1017/9781108349321), *The Block Theory of Finite Group Algebras*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Projective Module Dimension Divisibility and the Cartan Homomorphism Cokernel

`PaperLib.RepresentationTheory.Modular.CartanCokernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/CartanCokernel.lean) · 44 public theorems · 2 definitions · 881 lines

For a finite group $G$, a prime $p$, and a field $k$ of characteristic $p$, this module develops Serre's structural theory of finitely generated projective $k[G]$-modules and the cokernel of the Cartan homomorphism $c : K_0(\mathrm{proj}\,k[G]) \to G_0(k[G])$, proved unconditionally under standard Lean axioms:

1. **Noncommutative $p$-group algebra locality**: for every (possibly non-abelian) finite $p$-group $P$, the Jacobson radical of $k[P]$ coincides with the augmentation ideal, the augmentation $\varepsilon : k[P] \to k$ is a local ring homomorphism, and $k[P]$ is a local ring.
2. **Freeness of projective $k[P]$-modules**: every finitely generated projective $k[P]$-module $E$ is free over $k[P]$ of rank $\dim_k(E / J(k[P]) E)$, so $|P| \mid \dim_k E$.
3. **Subgroup restriction and Sylow $p$-power divisibility**: restricting any projective $R[G]$-module along $R[H] \hookrightarrow R[G]$ preserves projectivity via the coset basis; in characteristic $p$, restricting a finitely generated projective $k[G]$-module $E$ to a Sylow $p$-subgroup $H \le G$ yields a free $k[H]$-module, whence $|G|_p = |H| \mid \dim_k E$.
4. **The Cartan cokernel homomorphism, determinant divisibility, and $p$-group isomorphism**: virtual $k$-dimension modulo $|G|_p$ vanishes on $\mathrm{im}(c)$ and induces a surjective additive homomorphism $\delta : G_0(k[G]) / \mathrm{im}(c) \twoheadrightarrow \mathbb{Z}/|G|_p\mathbb{Z}$ sending $\overline{[M]} \mapsto (\dim_k M \bmod |G|_p)$ and $\overline{1} \mapsto 1$. Consequently, $p^{v_p(|G|)-1} \cdot 1 \notin \mathrm{im}(c)$ whenever $p \mid |G|$, $c$ is surjective (equivalently bijective) iff $p \nmid |G|$, $|G|_p \mid \mathrm{exp}(\mathrm{coker}(c))$ and $|G|_p \mid \det(C)$ for every Cartan matrix $C$ of $k[G]$, and for every finite $p$-group $P$, $k[P]$ is the unique indecomposable projective, $\mathrm{im}(c_{k[P]}) = \mathbb{Z} \cdot |P|$, and $\mathrm{coker}(c_{k[P]}) \simeq_+ \mathbb{Z}/|P|\mathbb{Z}$.
5. **Concrete nontrivial witnesses**: explicit verification on $C_2$ over $\mathbb{F}_2$, on the non-abelian group $S_3$ over $\mathbb{F}_2$, and the coprime contrast $C_2$ over $\mathbb{F}_3$.

**Main definitions**

- `TauCeti.cartanCokerDimHom`: virtual $k$-dimension modulo $|G|_p$ descended to an additive homomorphism `coker(cartanMap k[G]) →+ ZMod (ordProj[p] (Nat.card G))`.
- `TauCeti.pGroupCartanCokerEquiv`: canonical additive group isomorphism `coker(cartanMap k[P]) ≃+ ZMod (Nat.card P)` for any finite $p$-group $P$ in characteristic $p$.

**Main results**

- `MonoidAlgebra.jacobson_eq_ker_augmentation_of_isPGroup`, `MonoidAlgebra.isLocalHom_augmentation_of_isPGroup`, `MonoidAlgebra.isLocalRing_of_isPGroup_field`: Jacobson radical, local augmentation, and locality of $k[P]$ for any (possibly non-abelian) finite $p$-group $P$ in characteristic $p$.
- `Module.nonempty_linearEquiv_pi_finrank_quotient_of_projective_of_isPGroup`, `Module.exists_linearEquiv_pi_of_projective_of_isPGroup`, `Module.free_of_projective_of_isPGroup`, `Module.finrank_eq_finrank_quotient_jacobson_mul_natCard_of_projective_of_isPGroup`, `Module.natCard_dvd_finrank_of_projective_of_isPGroup`: freeness and $|P|$-divisibility of finitely generated projective $k[P]$-modules.
- `Module.projective_compHom_mapDomain_subtype`, `Module.free_sylow_of_projective`, `Module.natCard_sylow_dvd_finrank_of_projective`, `Module.ordProj_dvd_finrank_of_projective`, `Module.pow_dvd_finrank_of_projective`: subgroup restriction of projectives and Serre's Sylow $p$-power dimension divisibility $|G|_p \mid \dim_k E$.
- `TauCeti.ordProj_dvd_finrankK0_cartanMap`, `TauCeti.ordProj_dvd_finrankK0_of_mem_range_cartanMap`, `TauCeti.cartanCokerDimHom_surjective`, `TauCeti.ordProj_dvd_of_zsmul_one_mem_range_cartanMap`, `TauCeti.ordProj_dvd_of_nsmul_one_mem_range_cartanMap`, `TauCeti.pow_sub_one_nsmul_one_notMem_range_cartanMap`, `TauCeti.one_notMem_range_cartanMap_of_dvd_natCard`, `TauCeti.cartanMap_groupAlgebra_surjective_iff_not_dvd_natCard`, `TauCeti.cartanMap_groupAlgebra_bijective_iff_not_dvd_natCard`: Cartan cokernel homomorphism, sharp non-membership, and exact surjectivity/bijectivity criterion.
- `TauCeti.ordProj_dvd_of_forall_zsmul_cartanCoker_eq_zero`, `TauCeti.exponent_cartanCoker_dvd_natCard`, `TauCeti.exponent_cartanCoker_ne_zero`, `TauCeti.ordProj_dvd_exponent_cartanCoker`, `TauCeti.ordProj_dvd_det_cartanMatrix`: cokernel exponent bounds and $|G|_p \mid \det(C)$ for every Cartan matrix $C$.
- `TauCeti.isExhaustiveIndecomposableProjectiveFamily_regular_of_isPGroup`, `TauCeti.range_cartanMap_eq_zmultiples_natCard_of_isPGroup`, `TauCeti.exponent_cartanCoker_eq_natCard_of_isPGroup`: unique indecomposable projective, Cartan image, and exact cokernel exponent $|P|$ for finite $p$-groups.
- `TauCeti.two_dvd_finrank_of_projective_cyclicTwo`, `TauCeti.cartanCokerDimHom_cyclicTwo_surjective`, `TauCeti.one_notMem_range_cartanMap_cyclicTwo`, `TauCeti.two_dvd_finrank_of_projective_permFinThree`, `TauCeti.cartanCokerDimHom_permFinThree_surjective`, `TauCeti.not_surjective_cartanMap_permFinThree`, `TauCeti.bijective_cartanMap_cyclicTwo_zmodThree`: concrete modular and coprime witnesses on $C_2$ and $S_3$.

**Literature-linked results**

- *theorem, exact match* — Maschke bijectivity criterion for the Cartan map, exponent bound dividing |G|, and p-part divisibility of det(C) and coker(c) (Serre §§15.4–16.1). (6 declarations; Serre 1977; Curtis & Reiner 1981)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Prime-to-$p$ Profinite Torus Instances and Matrix Conjugacy Class Equivalence

`PaperLib.RepresentationTheory.Modular.FrobeniusFixed.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/FrobeniusFixed/Basic.lean) · 7 public theorems · 4 definitions · 354 lines

This module establishes prime-to-$p$ profinite torus instances and the Frobenius-compatible comparison between $\mathrm{GL}_r(k)$-conjugacy classes of continuous matrix representations and $r$-dimensional isomorphism classes of continuous discrete representations, grounded under standard Lean axioms:

1. **Prime-to-$p$ profinite torus instantiation**: nontriviality, prime-to-$p$ open quotients (`HasPrimeToPOpenQuotients`), and bounded-exponent continuous character finiteness (`HasFiniteBoundedExpContChars`) for $\widehat{\mathbb{Z}}^{(p)} = \prod_{\ell \ne p} \mathbb{Z}_\ell$ and $\widehat{\mathbb{Z}}^{(p), 2}$.
2. **Matrix conjugacy class equivalence**: the basis-attached continuous matrix representation `Rep.matrixRepOfBasis`, its coordinate action `Rep.toLin_matrixRepOfBasis_apply`, the canonical bijection `Rep.contMatrixRepIsoClassEquiv` between `ContMatrixRepIsoClass k G r` and $r$-dimensional classes in `FinDimContDiscreteIsoClass k G`, its evaluation formula `Rep.contMatrixRepIsoClassEquiv_mk`, and its compatibility with $p^e$-Frobenius twists (`Rep.contMatrixRepIsoClassEquiv_frobTwist`).

**Main declarations**

- `TopologicalGroup.PrimeToPPadicProduct`, `TopologicalGroup.PrimeToPPadicTorus`, `TopologicalGroup.nontrivial_primeToPPadicProduct`, `TopologicalGroup.nontrivial_primeToPPadicTorus`, `TopologicalGroup.hasPrimeToPOpenQuotients_primeToPPadicProduct`, `TopologicalGroup.hasPrimeToPOpenQuotients_primeToPPadicTorus`, `TopologicalGroup.hasFiniteBoundedExpContChars_primeToPPadicProduct`, `TopologicalGroup.hasFiniteBoundedExpContChars_primeToPPadicTorus`.
- `Rep.matrixRepOfBasis`, `Rep.toLin_matrixRepOfBasis_apply`, `Rep.contMatrixRepIsoClassEquiv`, `Rep.contMatrixRepIsoClassEquiv_mk`, `Rep.contMatrixRepIsoClassEquiv_frobTwist`.

**Literature-linked results**

- *theorem, exact match* — Prime-to-p finite-quotient property of profinite tori and compatibility of matrix conjugacy classes with Frobenius twisting. (2 declarations; Ribes & Zalesskii 2010; Serre 1977)

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Krull--Schmidt Multiset Invariant and Finiteness of Frobenius-Fixed Representations

`PaperLib.RepresentationTheory.Modular.FrobeniusFixed.MultisetFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/FrobeniusFixed/MultisetFiniteness.lean) · 10 public theorems · 7 definitions · 505 lines

Grounded under standard Lean axioms, this module constructs the canonical Krull--Schmidt multiset bijection on isomorphism classes of finite-dimensional continuous discrete representations of $K \times \mathrm{Multiplicative}\,\mathbb{Z}_p$ and deduces finiteness of $p^e$-Frobenius-fixed representation classes and matrix conjugacy classes ($e \ge 1$):

1. **Multiset invariant and Frobenius equivariance**: block parameters `PaperLib.Rep.ProdPadicBlockParam`, the character Frobenius automorphism `PaperLib.Rep.charFrobEquiv` (with evaluation `PaperLib.Rep.charFrobEquiv_apply_apply`), direct-sum closure (`PaperLib.Rep.isFinDimContDiscrete_directSum`) and reindexing (`PaperLib.Rep.directSumReindexIso`), the assembly map `PaperLib.Rep.multisetToProdPadicIsoClass` (with list evaluation `PaperLib.Rep.multisetToProdPadicIsoClass_ofList`), the canonical bijection `PaperLib.Rep.prodPadicIsoClassEquivMultiset`, the dimension formula `PaperLib.Rep.finrankIsoClass_eq_sum_multiset`, and Frobenius equivariance `PaperLib.Rep.prodPadicIsoClassEquivMultiset_frobTwist`.
2. **Finiteness of Frobenius-fixed representations**: finiteness of $r$-dimensional Frobenius-fixed isomorphism classes (`PaperLib.Rep.finite_frobFixed_contDiscreteIsoClass`) and $\mathrm{GL}_r(k)$-conjugacy classes (`PaperLib.Rep.finite_frobFixed_contMatrixRepIsoClass`) for any $K$ with prime-to-$p$ open quotients and finitely many bounded-exponent continuous characters, together with the unconditional specializations `PaperLib.Rep.finite_frobFixed_primeToPPadicTorus_contDiscreteIsoClass` and `PaperLib.Rep.finite_frobFixed_primeToPPadicTorus_contMatrixRepIsoClass` to $\widehat{\mathbb{Z}}^{(p), 2} \times \mathbb{Z}_p$.

**Main definitions**

- `PaperLib.Rep.ProdPadicBlockParam`, `PaperLib.Rep.charFrobEquiv`, `PaperLib.Rep.directSumReindexIso`, `PaperLib.Rep.multisetToProdPadicIsoClass`, `PaperLib.Rep.prodPadicIsoClassEquivMultiset`.

**Main results**

- `PaperLib.Rep.charFrobEquiv_apply_apply`, `PaperLib.Rep.isFinDimContDiscrete_directSum`, `PaperLib.Rep.multisetToProdPadicIsoClass_ofList`, `PaperLib.Rep.finrankIsoClass_eq_sum_multiset`, `PaperLib.Rep.prodPadicIsoClassEquivMultiset_frobTwist`.
- `PaperLib.Rep.finite_frobFixed_contDiscreteIsoClass`, `PaperLib.Rep.finite_frobFixed_contMatrixRepIsoClass`, `PaperLib.Rep.finite_frobFixed_primeToPPadicTorus_contDiscreteIsoClass`, `PaperLib.Rep.finite_frobFixed_primeToPPadicTorus_contMatrixRepIsoClass`.

**Sources**: [Jacobson 1989](https://openalex.org/W2327816196), *Basic Algebra. II*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Character Weight Decomposition and Coprime-by-$p$-adic Block Classification

`PaperLib.RepresentationTheory.Modular.FrobeniusFixed.WeightDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/FrobeniusFixed/WeightDecomposition.lean) · 6 public theorems · 3 definitions · 524 lines

This module establishes the simultaneous continuous character weight decomposition and Krull--Schmidt block decomposition (existence and permutation uniqueness) for continuous discrete representations of $K \times \mathrm{Multiplicative}\,\mathbb{Z}_p$ over an algebraically closed field $k$ of prime characteristic $p$ when $K$ has prime-to-$p$ open quotients:

1. **Character weight subrepresentations**: the weight subrepresentation `Rep.charWeightSubrep`, independence (`iSupIndep_charWeightSubrep`), spanning (`iSup_charWeightSubrep_eq_top`), internal direct-sum property (`isInternal_charWeightSubrep`), and canonical equivariant isomorphism `Rep.charWeightDirectSumEquiv`.
2. **Krull--Schmidt decomposition into blocks $B(\chi, m) = \chi \boxtimes J_m$**: existence (`Rep.exists_directSum_prodPadicBlock`) and permutation uniqueness (`Rep.exists_perm_of_directSum_prodPadicBlock`) for finite direct sums of indecomposable blocks with $m_i \ge 1$.

**Main declarations**

- `Rep.charWeightSubrep`, `Rep.mem_charWeightSubrep_iff`, `Rep.iSupIndep_charWeightSubrep`, `Rep.iSup_charWeightSubrep_eq_top`, `Rep.isInternal_charWeightSubrep`, `Rep.charWeightDirectSumEquiv`.
- `Rep.exists_directSum_prodPadicBlock`, `Rep.exists_perm_of_directSum_prodPadicBlock`.

**Literature-linked results**

- *theorem, exact match* — Simultaneous diagonalization on the prime-to-p factor K and existence/uniqueness of decomposition into character-twisted unipotent Jordan blocks for K × Z_p. (3 declarations; Serre 1977; Auslander, Reiten & Smalø 1995)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Green's Correspondence and Trivial-Intersection Specializations

`PaperLib.RepresentationTheory.Modular.GreenCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/GreenCorrespondence.lean) · 21 public theorems · 1 definitions · 628 lines

This module formalizes the Green correspondence relation `Rep.IsGreenCorrespondent Q N U W` between representations of a group $G$ and of an overgroup $N \ge N_G(Q)$, proving backward induction ($\mathrm{Ind}_N^G W \cong U \oplus X$), forward restriction ($\mathrm{Res}_N^G U \cong W \oplus Y$), summand duality between restriction and induction retracts, left and right uniqueness up to isomorphism, trivial-intersection projective-complement and projective-free specializations (including normal-Sylow trivial intersection), and concrete $\mathfrak{S}_3$ positive and negative witnesses over $\mathbb{F}_2$.

**Main declarations**

- `Rep.IsGreenCorrespondent`: the Green correspondence relation with respect to $(G, Q, N)$.
- `Rep.isGreenVertex_of_isRelProjective_of_retract_res`: Green vertex recognition from a restricted retract with Green vertex $Q_N$.
- `Rep.exists_greenCorrespondent_ind`, `Rep.exists_greenCorrespondent_res`: backward induction and forward restriction splittings with off-diagonal Green vertex bounds.
- `Rep.isGreenCorrespondent_iff_nonempty_retract_ind`, `Rep.IsGreenCorrespondent.nonempty_iso_right`, `Rep.IsGreenCorrespondent.nonempty_iso_left`: summand duality and left/right isomorphism uniqueness of Green correspondents.
- `Rep.exists_greenCorrespondent_ind_projective_of_ti`, `Rep.exists_greenCorrespondent_res_projective_of_ti`, `Rep.exists_greenCorrespondent_res_projective_of_ti_of_normal_sylow`: trivial-intersection projective-complement and projective-free specializations.
- `Rep.isGreenCorrespondent_permFinThree_zmod_two`, `Rep.not_isGreenCorrespondent_permFinThree_leftRegular_zmod_two`: concrete $\mathfrak{S}_3$ witnesses over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Green's correspondence bijection via restriction and induction (existence, uniqueness up to isomorphism, and projective complement in the TI case). (7 declarations; Green 1964; Alperin 1986; Benson 1991)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Green 1964](https://doi.org/10.1016/0021-8693(64)90009-2), *A transfer theorem for modular representations*


### Green Sources, $p'$-Dimension Criteria, and Mackey Off-Diagonal Splittings

`PaperLib.RepresentationTheory.Modular.GreenSource` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/GreenSource.lean) · 50 public theorems · 14 definitions · 937 lines

Green sources `Rep.IsGreenSource P M V` (existence as indecomposable summands of $\mathrm{Res}_P^G M$ and $N_G(P)$-conjugacy uniqueness), Higman's $k$-linear trace vanishing and Green's $p'$-dimension Sylow vertex/source criteria, normalizer subgroup separation under $N_G(Q) \le N$, and Mackey off-diagonal splittings `Rep.mackeyOffDiag H N V`.

**Main declarations**

- `Subgroup.normalizerInvConjAut`, `Rep.normalizerConj`, `Rep.IsGreenSource`: Green source API.
- `Rep.exists_isGreenSource`, `Rep.IsGreenSource.nonempty_retract_res`, `Rep.IsGreenSource.exists_normalizerConj_iso`: Green source existence and $N_G(P)$-uniqueness.
- `Rep.trace_eq_zero_of_mem_relTraceEndIdeal_of_dvd_index`, `Rep.IsGreenVertex.exists_sylow_eq`, `Rep.IsGreenVertex.isConjugate_sylow_of_not_dvd_finrank`, `Rep.IsGreenSource.not_dvd_finrank_source_of_not_dvd_finrank`: $p'$-dimension Sylow criteria.
- `Subgroup.not_isSubconjugate_subgroupOf_of_notMem`, `Rep.mackeyOffDiag`, `Rep.resIndMackeyOffDiagIso`, `Rep.exists_notMem_isSubconjugate_of_retract_mackeyOffDiag`: normalizer separation and Mackey off-diagonal splittings.

**Literature-linked results**

- *theorem, exact match* — Existence and N_G(P)-conjugacy uniqueness of Green sources, Green's dimension divisibility theorem, and Sylow vertex criterion for p'-dimensional indecomposable modules. (5 declarations; Green 1958; Higman 1954; Alperin 1986; Benson 1991)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Green 1958](https://doi.org/10.1007/bf01558601), *On the indecomposable representations of a finite group*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02138-9), *Indecomposable representations at characteristic p*


### Green Vertices, Rosenberg's Lemma, and the Stable Endomorphism Algebra

`PaperLib.RepresentationTheory.Modular.GreenVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/GreenVertex.lean) · 89 public theorems · 8 definitions · 938 lines

Rosenberg's lemma for two-sided ideals of local rings, Fitting–Henselian local endomorphism ring criteria in `Rep k G`, relative trace endomorphism ideals `Rep.relTraceEndIdeal H M` and Mackey ideal product inclusions, Green vertices `Rep.IsGreenVertex P M` with Green's $p$-group theorem and Green–Rosenberg subconjugacy/uniqueness, and the projective endomorphism ideal `Rep.projectiveEndIdeal M` and stable endomorphism ring `Rep.StableEnd M`.

**Main declarations**

- `IsLocalRing.exists_eq_top_of_sum_eq_one_twoSidedIdeal`, `Rep.endRingEquivAsModuleEnd`, `Rep.indecomposable_iff_isLocalRing_end_of_henselianRing`: Rosenberg's lemma and local `End M`.
- `Rep.relTraceEndIdeal`, `Rep.isRelProjective_of_le_of_isUnit_relIndex`, `Rep.mul_mem_iSup_relTraceEndIdeal`, `Rep.isRelProjective_bot_iff_projective`: trace ideals.
- `Subgroup.IsStrictSubconjugate`, `Rep.IsGreenVertex`, `Rep.IsGreenVertex.isPGroup`, `Rep.IsGreenVertex.iff_isConjugate`, `Rep.StableEnd.isLocalRing`: Green vertices & `StableEnd`.

**Literature-linked results**

- *theorem, exact match* — Factorization characterization of relative trace and projective endomorphism ideals (Higman) and locality of the stable endomorphism ring of a non-projective indecomposable module. (5 declarations; Green 1958; Higman 1954; Rosenberg 1961; Benson 1991)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Green 1958](https://doi.org/10.1007/bf01558601), *On the indecomposable representations of a finite group*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02138-9), *Indecomposable representations at characteristic p*; [Rosenberg 1961](https://doi.org/10.1007/bf01210971), *Blocks and centres of group algebras*


### Heller Syzygy and Cosyzygy Operators on Modular Representations

`PaperLib.RepresentationTheory.Modular.HellerOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/HellerOperator.lean) · 70 public theorems · 18 definitions · 1,480 lines

Over a field `k` for a finite group `G`, `k[G]` is a finite-dimensional Frobenius algebra, so projective and injective objects coincide in `Rep.{u} k G` and every finite-dimensional object admits minimal projective covers and injective hulls. This module develops:

- Frobenius projective-injective equivalence, duality, and tensor closure (`Rep.module_finite_biprod`, `Rep.module_finite_dual`, `Rep.module_finite_tensor`, `Rep.projective_iff_injective_of_finite`, `Rep.shortExact_dualMap`, `Rep.projective_dual_iff`, `Rep.projective_tensor_left`, `Rep.projective_tensor_right`).
- Minimal projective covers, injective hulls, and the indecomposable projective cover criterion (`Rep.exists_projectiveCover`, `Rep.exists_injectiveHull`, `Rep.isEssentialEpi_of_indecomposable_projective`, `Rep.indecomposable_of_epi_indecomposable_projective`).
- Projective-free cores and integral Heller shifts `Ω^i` (`Rep.IsProjectiveFree`, `Rep.hellerPos`, `Rep.hellerNeg`, `Rep.hellerZero`, `Rep.hellerShift`).
- Schanuel's lemma, omnibus Heller identities (additivity, duality, invertibility, exponent additivity, tensor stability), and a concrete characteristic-2 witness.

**Public declarations** (extracted from source; the module docstring lists none)

`module_finite_biprod`, `module_finite_dual`, `module_finite_tensor`, `projective_iff_moduleProjective_asModule`, `injective_iff_moduleInjective_asModule`, `projective_iff_injective_of_finite`, `shortExact_dualMap`, `injective_dual_of_projective`, `projective_dual_iff`, `injective_dual_iff`, `projective_tensor_right`, `projective_tensor_left`, `exists_projectiveCover`, `exists_injectiveHull`, `isEssentialEpi_of_indecomposable_projective`, `indecomposable_of_epi_indecomposable_projective`, `IsProjectiveFree`, `isProjectiveFree_def`, `isProjectiveFree_iff`, `isProjectiveFree_of_iso`, `isProjectiveFree_congr`, `isProjectiveFree_of_isZero`, `isProjectiveFree_iff_forall_retract_projective`, `IsProjectiveFree.of_retract`, `isProjectiveFree_of_indecomposable_not_projective`, `isProjectiveFree_biprod_iff`, `isProjectiveFree_dual_iff`, `exists_iso_biprod_projectiveFree_projective`, `nonempty_iso_left_of_biprod_projective_iso`, `hellerPos`, `hellerNeg`, `hellerZero`, `isProjectiveFree_hellerZero`, `exists_projective_iso_hellerZero_biprod`, `hellerShift`, `hellerShift_zero`, `hellerShift_one`, `hellerShift_neg_one`, `hellerShift_ofNat_succ_succ`, `hellerShift_negSucc_succ` …

**Literature-linked results**

- *theorem, exact match* — Additivity, duality (Ωⁿ M)* ≅ Ω⁻ⁿ(M*), inverse identities ΩΩ⁻¹ M ≅ M ≅ Ω⁻¹Ω M on projective-free modules, additivity of shifts, and tensor-product commutation in the stable category. (6 declarations; Heller 1960; Benson 1991; Carlson 1996)

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Carlson 1996](https://openalex.org/W1542700902), *Modules and Group Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Heller 1960](https://doi.org/10.1090/s0002-9947-1960-0116045-4), *The Loop-Space Functor in Homological Algebra*


### Heller–Reiner Cyclic Building Blocks and Cocycle Elimination

`PaperLib.RepresentationTheory.Modular.HellerReiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/HellerReiner.lean) · 104 public theorems · 35 definitions · 1,347 lines

Over integral or non-semisimple commutative rings $R$ ($\mathbb{Z}$, $\mathbb{Z}_p$, $\mathbb{Z}/p^2\mathbb{Z}$), representations of $C_p = \mathbb{Z}/p\mathbb{Z}$ ($p \ge 1$) involve extensions between $R$ and $V_3(p, R) = V_1(p, R)/\mathrm{im}(\iota_N)$ producing copies of $V_1(p, R) = (\mathbb{Z}/p\mathbb{Z} \to R)$. Following Heller and Reiner (*Representations of cyclic groups in rings of integers. I*, Annals of Mathematics 76(1), 1962, 73–92), this module develops building-block $R[C_p]$-modules, exact sequences, cyclic operators, Heller–Reiner decompositions, row reductions, normalized sections, Gaussian cocycle elimination, and instantiations over fields and $\mathbb{Z}/4\mathbb{Z}$ at $p = 2$.

**Main definitions**

- `PaperLib.RepresentationTheory.Modular.CyclicRegular`, `PaperLib.RepresentationTheory.Modular.cyclicShift`, `PaperLib.RepresentationTheory.Modular.cyclicNormInclusion`, `PaperLib.RepresentationTheory.Modular.cyclicAugmentation`, `PaperLib.RepresentationTheory.Modular.cyclicNormSubmodule`, `PaperLib.RepresentationTheory.Modular.cyclicAugmentationKer`, `PaperLib.RepresentationTheory.Modular.CyclicReduced`, `PaperLib.RepresentationTheory.Modular.cyclicReducedShift`, `PaperLib.RepresentationTheory.Modular.cyclicDiff`, `PaperLib.RepresentationTheory.Modular.cyclicNormOp`.
- `PaperLib.RepresentationTheory.Modular.hellerReinerShift`, `PaperLib.RepresentationTheory.Modular.HellerReinerEquiv`, `PaperLib.RepresentationTheory.Modular.hellerReinerRowEquiv`, `PaperLib.RepresentationTheory.Modular.cyclicReducedSection`, `PaperLib.RepresentationTheory.Modular.cyclicRegularEquivProd`, `PaperLib.RepresentationTheory.Modular.cyclicSectionFunctional`, `PaperLib.RepresentationTheory.Modular.cyclicCocycleEndo`, `PaperLib.RepresentationTheory.Modular.InHellerReinerClass`.

**Main results**

- `PaperLib.RepresentationTheory.Modular.cyclicAugmentation_comp_cyclicNormInclusion`, `PaperLib.RepresentationTheory.Modular.ker_cyclicOneSubShift_eq_cyclicNormSubmodule`, `PaperLib.RepresentationTheory.Modular.cyclicReducedEquivAugmentationKer`, `PaperLib.RepresentationTheory.Modular.exact_cyclicReducedToAugmentationKer`, `PaperLib.RepresentationTheory.Modular.cyclicNormOp_cyclicShift_eq`, `PaperLib.RepresentationTheory.Modular.cyclicNormOp_cyclicReducedShift`.
- `PaperLib.RepresentationTheory.Modular.inHellerReinerClass_iff_exists_hellerReinerEquiv`, `PaperLib.RepresentationTheory.Modular.not_inHellerReinerClass_zero_map`, `PaperLib.RepresentationTheory.Modular.exists_hellerReinerEquiv_cyclicCocycleEndo`, `PaperLib.RepresentationTheory.Modular.exists_hellerReinerEquiv_cyclicCocycleEndo_of_field`, `PaperLib.RepresentationTheory.Modular.two_zmod_four_ne_zero`, `PaperLib.RepresentationTheory.Modular.not_isUnit_two_zmod_four`, `PaperLib.RepresentationTheory.Modular.dvd_two_or_isUnit_zmod_four`, `PaperLib.RepresentationTheory.Modular.zmodFourUnitCocycleRegularEquiv`, `PaperLib.RepresentationTheory.Modular.inHellerReinerClass_zmodFour_unitCocycle`.

**Sources**: Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Bihomogeneous Symmetric Polynomials and Characteristic-Free Modular Hermite Reciprocity

`PaperLib.RepresentationTheory.Modular.ModularHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/ModularHermite.lean) · 36 public theorems · 23 definitions · 1,460 lines

Bihomogeneous symmetric polynomials in `n` pairs of variables `(X_{r, 0}, X_{r, 1})`, their equivariant identification with duals of symmetric powers of dual symmetric powers `((S^a(R^2)^*)^{\otimes_s n})^*`, and the characteristic-free modular Hermite reciprocity isomorphism `S^d(S^i(R^2)^*) ≅ (S^i(S^d(R^2)^*))^*` for any 2-dimensional determinant-one representation `ρ` over an arbitrary commutative ring `R`.

**Main declarations**

- `Representation.PairVar`, `Representation.pairX`, `Representation.mvPolyPairAction`, `Representation.pairDet`: `n` pairs of polynomial indeterminates, the diagonal `End(R^2)` action, and `2 × 2` determinantal invariants.
- `Representation.HasPairDeg`, `Representation.pairPerm`, `Representation.bihomogSymmSubmodule`, `Representation.bihomogSymmRep`: multidegree-homogeneous symmetric polynomial submodules and their `G`-representations.
- `Representation.monomOfTuple`, `Representation.prod_monic`, `Representation.prod_leading_of_unit`, `Representation.bijective_of_basis_bihomogSymm`: lexicographic leading-term criterion for recognizing `R`-bases of `bihomogSymmSubmodule R n a`.
- `Representation.symToPolyPair`, `Representation.dualSymDualToBihomogEquiv`: equivariant polynomial realization `((ρ.symmetricPower a).dual.symmetricPower n).dual ≃ bihomogSymmRep ρ n a`.
- `Representation.hermiteReciprocityEquiv`, `Representation.hermiteReciprocityDualEquiv`, `Rep.hermiteReciprocityIso`: characteristic-free modular Hermite reciprocity for arbitrary 2-dimensional special linear representations.

**Literature-linked results**

- *theorem, close match* — Equivariant basis bijection establishing Hermite reciprocity over arbitrary commutative rings. (2 declarations; Weyman 2003; Akin, Buchsbaum & Weyman 1982)

**Sources**: [Weyman 2003](https://doi.org/10.1017/cbo9780511546556), *Cohomology of Vector Bundles and Syzygies*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Akin, Buchsbaum & Weyman 1982](https://doi.org/10.1016/0001-8708(82)90039-1), *Schur functors and Schur complexes*


### Characteristic-Free Modular Vandermonde Division and Symmetric-to-Exterior Plethysm

`PaperLib.RepresentationTheory.Modular.ModularVandermonde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/ModularVandermonde.lean) · 2 public theorems · 8 definitions · 1,044 lines

Bihomogeneous Vandermonde division over `ℤ` (specialized to any commutative ring `R`), identifying the exterior power `⋀^d(S^{i + d - 1}(R^2))` equivariantly with the bihomogeneous symmetric polynomial module `bihomogSymmRep ρ d i`, and proving the characteristic-free symmetric-to-exterior plethysm isomorphism `S^d(S^i(R^2)^*) ≅ ⋀^d(S^{i + d - 1}(R^2)^*)` for any 2-dimensional special linear representation `ρ` over a commutative ring `R` and `1 ≤ d`, together with concrete characteristic-2 and characteristic-3 benchmark witnesses.

**Main declarations**

- `Representation.symDualEquivExteriorDual`: equivariant `R`-linear isomorphism `S^d(S^i(R^2)^*) ≃ ⋀^d(S^{i + d - 1}(R^2)^*)` for any 2-dimensional special linear representation `ρ` over `R` and any `1 ≤ d`.
- `Rep.symDualIsoExteriorDual`: categorical `Rep` isomorphism realizing `S^d(S^i(R^2)^*) ≅ ⋀^d(S^{i + d - 1}(R^2)^*)`.
- `Rep.modularPlethysm_witness_zmod2`, `Rep.modularPlethysm_witness_zmod3`: concrete non-vacuity witnesses in characteristic `2` and characteristic `3`.

**Sources**: [Weyman 2003](https://doi.org/10.1017/cbo9780511546556), *Cohomology of Vector Bundles and Syzygies*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Akin, Buchsbaum & Weyman 1982](https://doi.org/10.1016/0001-8708(82)90039-1), *Schur functors and Schur complexes*; [Hughes & Kemper 2000](https://doi.org/10.1080/00927870008826944), *Symmetric powers of modular representations, hilbert series and degree bounds*


### Strict Morita Contexts, Block Decomposition Invariance, and Green Condensation

`PaperLib.RepresentationTheory.Modular.MoritaContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/MoritaContext.lean) · 56 public theorems · 29 definitions · 1,412 lines

This module packages strict Morita contexts between unital rings `R` and `S` in the namespace `ModularRep`, develops Morita invariance of centers, two-sided ideals, ring properties, central idempotents, and block decompositions (including block-by-block Morita cut-downs), and formalizes full idempotents, corner rings, and Green's condensation theorem for simple modules. All results rely only on standard Lean axioms.

**Main declarations**

- `ModularRep.MoritaContext`: bundled strict Morita context `(R, S, P, Q, μ, τ)` with `MoritaContext.refl`, `MoritaContext.symm`, balanced tensor equivalences `MoritaContext.fstBalancedTensorEquiv`, `MoritaContext.sndBalancedTensorEquiv`, additive module-category equivalence `MoritaContext.equiv` (`toFunctor`, `invFunctor`), `MoritaContext.moritaEquivalence`, and `MoritaContext.isMoritaEquivalent`.
- `ModularRep.MoritaContext.centerRingEquiv`, `ModularRep.MoritaContext.center_smul_fst`, `ModularRep.MoritaContext.center_smul_snd`: canonical center isomorphism and bimodule central-action compatibility.
- `ModularRep.MoritaContext.twoSidedIdealOrderIso`, `isSimpleRing_iff`, `isSemisimpleRing_iff`, `isNoetherianRing_iff`, `isArtinianRing_iff`, `jacobson_eq_bot_iff`.
- `ModularRep.MoritaContext.centralIdempotentsOrderIso`, `isBlockIdempotent_map_iff`, `blockIdempotentEquiv`, `completeOrthogonal_blockIdempotents`, `blockCutDown`, and `isMoritaEquivalent_blockCorner`.
- `ModularRep.cornerRing`, `ModularRep.IsFullIdempotent`, `IsFullIdempotent.moritaContext`, `IsFullIdempotent.isMoritaEquivalent_cornerRing`, `IsFullIdempotent.moritaEquivalenceCornerRing`.
- `ModularRep.condensationModule`, `ModularRep.condensationFunctor`, `ModularRep.condensationLinearEquiv`, `ModularRep.isSimpleModule_condensation_of_nontrivial`, `ModularRep.nonempty_linearEquiv_of_condensation_linearEquiv`, and `ModularRep.exists_isSimpleModule_condensation_linearEquiv`.
- Concrete non-vacuity and sharpness witnesses on `Matrix (Fin 2) (Fin 2) ℚ` and `ℚ × ℚ`.

**Literature-linked results**

- *theorem, exact match* — Morita equivalence R ~ eRe for full idempotents, block cut-down equivalence, and Green's bijection between simple eRe-modules and simple R-modules not killed by e. (4 declarations; Morita 1958; Lam 1999; Green 2007)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Green 2007](https://doi.org/10.1007/3-540-46944-3), *Polynomial Representations of GLn*; [Morita 1958](https://openalex.org/W1602931685), *Duality for modules and its applications to the theory of rings with minimum condition*


### $p$-Permutation Modules, Closure Properties, and Permutation Function Modules

`PaperLib.RepresentationTheory.Modular.PPermutation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PPermutation/Basic.lean) · 24 public theorems · 4 definitions · 367 lines

This module develops permutation-projective ($p$-permutation) $R[G]$-modules over commutative semirings and semirings, equipping free permutation modules $X \to_0 R$ with their induced distributive $G$-action via `Finsupp.lmapDomain`, proving closure under equivariant retracts, subgroup restriction, binary products, and diagonal tensor products, establishing that finite permutation modules $X \to_0 R$ and finite function modules $X \to R$ are $p$-permutation, and giving the non-tautology witness that $\mathbb{N} \to_0 R$ is never $p$-permutation over any nontrivial semiring.

**Main declarations**

- `MulAction.permutationAction`, `MulAction.instDistribMulActionPermFinsupp`, `MulAction.instSMulCommClassPermFinsupp`, `MulAction.IsPPermutationModule`, `MulAction.isPPermutationModule_iff_exists_retract`.
- `MulAction.IsPPermutationModule.of_retract`, `MulAction.IsPPermutationModule.of_permutation`, `MulAction.IsPPermutationModule.prod`, `MulAction.isPPermutationModule_finsupp_of_finite`, `MulAction.isPPermutationModule_finsupp_fin`, `MulAction.not_isPPermutationModule_nat_finsupp`.
- `MulAction.IsPPermutationModule.restrict`, `MulAction.instDistribMulActionTensorProduct`, `MulAction.instSMulCommClassTensorProduct`, `MulAction.IsEquivariantLinearMap.tensorProductMap`, `MulAction.IsPPermutationModule.tensorProduct`.
- `MulAction.linearEquivFunOnFinite_permutationAction_apply`, `MulAction.isPPermutationModule_pi_of_finite`.

**Literature-linked results**

- *theorem, exact match* — Closure of the category of p-permutation modules under equivariant direct summands, finite products, subgroup restriction, and tensor products. (4 declarations; Broué 1985; Thévenaz 1995; Bouc 2010)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Induced $p$-Permutation Modules and the Universal Finite $G$-Set

`PaperLib.RepresentationTheory.Modular.PPermutation.Induced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PPermutation/Induced.lean) · 22 public theorems · 9 definitions · 375 lines

This module equips induced modules `Representation.IndV` along `Subgroup.subtype` with their distributive $R$-linear $G$-action, proves the balanced permutation isomorphism $(R[G] \otimes_R R[Y])_H \simeq_R R[H \backslash (G \times Y)]$ intertwining `Representation.ind` with `MulAction.permutationAction`, establishes that finite-index induction preserves equivariant retracts and $p$-permutation modules, constructs the universal finite $G$-set $\mathcal{U}(G) = \coprod_{H \le G} G / H$ with its injective $G$-equivariant orbit-stabilizer embedding $X \hookrightarrow (X / G) \times \mathcal{U}(G)$, and gives the non-tautology witness that $\mathrm{Fin}\,3$ is not universal for finite $\mathfrak{S}_3$-sets.

**Main declarations**

- `MulAction.instDistribMulActionIndV`, `MulAction.instSMulCommClassIndV`, `MulAction.inducedBalancedMulAction`, `MulAction.finite_inducedBalancedQuotient`, `MulAction.indVToBalancedFinsupp`, `MulAction.balancedFinsuppToIndV`, `MulAction.indVBalancedFinsuppLinearEquiv`, `MulAction.indVBalancedFinsuppLinearEquiv_smul`.
- `MulAction.IsEquivariantRetract.indV`, `MulAction.IsPPermutationModule.induced`.
- `MulAction.CosetDisjointUnion`, `MulAction.CosetDisjointUnion.equivSigma`, `MulAction.cosetOrbitEmbedding`, `MulAction.cosetOrbitEmbedding_injective`, `MulAction.cosetOrbitEmbedding_smul`, `MulAction.IsUniversalFiniteGSet`, `MulAction.isUniversalFiniteGSet_cosetDisjointUnion`, `MulAction.not_isUniversalFiniteGSet_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Closure of p-permutation modules under induction from finite-index subgroups and universality of ⨆_H G/H. (2 declarations; Broué 1985; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Sylow-$p$ Transfer Retraction, Frobenius Shearing, and the Sylow Restriction Criterion

`PaperLib.RepresentationTheory.Modular.PPermutation.SylowCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PPermutation/SylowCriterion.lean) · 20 public theorems · 7 definitions · 331 lines

This module proves that for a finite-index Sylow $p$-subgroup $P \le G$, the index $[G : P]$ acts invertibly on any uniformly $p$-power torsion $R$-module $M$, constructs the transfer and norm retraction maps realizing $M$ as a $G$-equivariant $R$-linear retract of $(G / P) \to M$ under the sheared `MulAction.CosetFun` action, establishes the $G$-equivariant Frobenius shearing isomorphism $(R[G] \otimes_R M|_H)_H \simeq_R (G / H \to M)$, and proves the Sylow-$p$ restriction criterion: $M$ is a $p$-permutation $R[G]$-module if and only if $M|_P$ is a $p$-permutation $R[P]$-module.

**Main declarations**

- `MulAction.coprime_prime_sylow_index`, `MulAction.exists_smul_eq_self_of_coprime_isPPowerTorsionModule`, `MulAction.isUnit_index_toModuleEnd_of_sylow`, `MulAction.sylowTransferMap`, `MulAction.sylowNormRetractMap`, `MulAction.sylowNormRetractMap_comp_sylowTransferMap`.
- `MulAction.instDistribMulActionCosetFun`, `MulAction.isEquivariantRetract_sylowCoset_of_isPPowerTorsionModule`, `MulAction.cosetSingleLinearMap`, `MulAction.indVToCosetFun`, `MulAction.cosetFunToIndV`, `MulAction.indVCosetFunLinearEquiv`, `MulAction.isEquivariantLinearMap_indVCosetFunLinearEquiv`, `MulAction.isEquivariantRetract_sylowIndV_of_isPPowerTorsionModule`, `MulAction.isPPermutationModule_cosetFun_of_subgroup`, `MulAction.isPPermutationModule_iff_restrict_sylow_of_isPPowerTorsionModule`.

**Literature-linked results**

- *theorem, exact match* — Relative P-projectivity of p-power torsion modules for a Sylow p-subgroup P and Broué's criterion: M is a p-permutation G-module iff Res_P^G M is a permutation P-module. (2 declarations; Broué 1985; Higman 1954; Thévenaz 1995)

**Sources**: [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02138-9), *Indecomposable representations at characteristic p*


### $p$-Power Torsion Modules, Fixed-Point Support, Localized Length, and Thick Closure

`PaperLib.RepresentationTheory.Modular.PPermutation.TorsionSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PPermutation/TorsionSupport.lean) · 34 public theorems · 8 definitions · 557 lines

This module develops uniformly $p$-power torsion additive commutative monoids and $G$-invariant submodules with induced submodule and quotient actions, proves nonvanishing $p$-group fixed points and prime support equality $\mathrm{Supp}_R(M^G) = \mathrm{Supp}_R(M)$, establishes finiteness and strict localized composition-length decrease at minimal support primes for finitely generated Noetherian modules, and proves that every $G$-invariant submodule of a uniformly $p$-power torsion Noetherian $R[G]$-module over a finite $p$-group belongs to the trivial-action thick closure, together with explicit $\mathfrak{S}_2$ positive and negative witnesses.

**Main declarations**

- `MulAction.IsPPowerTorsionModule`, `MulAction.isPPowerTorsionModule_congr`, `MulAction.IsPPowerTorsionModule.submodule`, `MulAction.IsPPowerTorsionModule.quotient`, `MulAction.IsPPowerTorsionModule.pi`, `MulAction.isPPowerTorsionModule_zmod`, `MulAction.not_isPPowerTorsionModule_int`.
- `MulAction.IsGInvariantSubmodule`, `MulAction.IsGInvariantSubmodule.submoduleDistribMulAction`, `MulAction.IsGInvariantSubmodule.quotientDistribMulAction`, `MulAction.IsGInvariantSubmodule.quotient_smulCommClass`.
- `MulAction.exists_ne_zero_mem_fixedPoints_of_prime_smul_eq_zero`, `MulAction.exists_ne_zero_mem_fixedPoints_of_prime_pow_smul_eq_zero`, `MulAction.fixedPointsSubmodule_ne_bot_of_isPPowerTorsionModule`, `MulAction.support_fixedPointsSubmodule_eq`.
- `MulAction.IsMinimalSupportPrime`, `MulAction.localizedLength`, `MulAction.localizedLength_lt_top_of_minimal_support`, `MulAction.localizedLength_quotient_lt_of_mem_support`, `MulAction.localizedLength_quotient_fixedPointsSubmodule_lt`, `MulAction.localizedLength_quotient_fixedPointsSubmodule_lt_and_lt_top`.
- `MulAction.InTrivialActionThickClosure`, `MulAction.trivialActionStepSubmodule`, `MulAction.IsGInvariantSubmodule.inTrivialActionThickClosure_of_isPPowerTorsion`, `MulAction.IsGInvariantSubmodule.inTrivialActionThickClosure_of_isNoetherianRing`, `MulAction.inTrivialActionThickClosure_top_perm_fin_two_zmod_two`, `MulAction.not_inTrivialActionThickClosure_top_perm_fin_two_zmod_three`.

**Literature-linked results**

- *theorem, exact match* — Every finite-length p-power torsion module for a finite p-group has a finite filtration with trivial-action quotients (unipotence of modular p-group representations). (3 declarations; Serre 1977; Alperin 1986)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Continuous Modular $p$-adic Jordan Classification and Frobenius Twists

`PaperLib.RepresentationTheory.Modular.PadicJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PadicJordan.lean) · 52 public theorems · 32 definitions · 1,085 lines

This module classifies finite-dimensional continuous discrete representations of $\mathbb{Z}_p$ in prime characteristic $p$ and introduces prime-to-$p$ open-quotient conditions, external character twists, and Frobenius twists on representations and matrix conjugacy classes:

1. **Continuous modular $p$-adic Jordan classification over $\mathbb{Z}_p$**: continuous surjective reduction $\pi_n : \mathbb{Z}_p \twoheadrightarrow \mathbb{Z}/p^n\mathbb{Z}$, finite-level open-kernel factorization and evaluation-at-$1$ extensionality into discrete groups, the continuous $p$-adic Jordan representation $\rho_m : \mathbb{Z}_p \to \mathrm{GL}_m(k)$ and $J_m \in \mathrm{Rep}_k(\mathbb{Z}_p)$, indecomposability for $m \ge 1$, direct-sum decomposition, permutation uniqueness, and dimension bijection onto $\{m \in \mathbb{N} \mid m \ge 1\}$.
2. **Prime-to-$p$ open quotients, external character twists, and Frobenius twists**: the group-theoretic conditions `TopologicalGroup.HasPrimeToPOpenQuotients` and `TopologicalGroup.HasFiniteBoundedExpContChars` (with binary product closure and negative witnesses), external character twists $\chi \boxtimes N$ and coprime-by-$p$-adic blocks $B(\chi, m) = \chi \boxtimes J_m$, entrywise $p^e$-Frobenius twists on $\mathrm{GL}_r(k)$ and continuous matrix representations, and scalar $p^e$-Frobenius twists on $\mathrm{Rep}_k(G)$ and isomorphism classes.

**Main declarations**

- `PadicInt.toZModPowContinuousMonoidHom`, `PadicInt.toZModPowContinuousMonoidHom_surjective`, `PadicInt.exists_factor_toZModPow_of_continuous`, `PadicInt.continuousMonoidHom_padic_ext_iff`, `PadicInt.padicJordanMatrixRep`.
- `Rep.padicJordan`, `Rep.IsFinDimContDiscrete`, `Rep.IsFinDimContIndecomposable`, `Rep.isFinDimContIndecomposable_padicJordan`, `Rep.exists_directSum_padicJordan`, `Rep.exists_perm_of_directSum_padicJordan`, `Rep.padicContIndecomposableEquiv`.
- `TopologicalGroup.HasPrimeToPOpenQuotients`, `TopologicalGroup.HasFiniteBoundedExpContChars`, `TopologicalGroup.not_hasPrimeToPOpenQuotients_zmod_prime`, `TopologicalGroup.not_hasFiniteBoundedExpContChars_pi_nat_zmodTwo`.
- `Matrix.GeneralLinearGroup.frobTwistHom`, `Matrix.GeneralLinearGroup.frobTwistMatrixRep`, `FrobTwistSpace`, `Rep.externalCharTwist`, `Rep.prodPadicBlock`, `Rep.frobTwist`, `Rep.FinDimContDiscreteIsoClass`, `Rep.frobTwistIsoClass`, `Rep.ContMatrixRepIsoClass`, `Rep.frobTwistMatrixIsoClass`.

**Literature-linked results**

- *theorem, exact match* — Classification and Krull–Schmidt uniqueness of continuous modular Z_p-representations via Jordan block sizes, and Frobenius invariance of unipotent Jordan blocks. (3 declarations; Ribes & Zalesskii 2010; Alperin 1986)

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*


### Permutation Plethysm Decompositions, Direct-Sum Plethysms, and Poincaré Duality

`PaperLib.RepresentationTheory.Modular.PermutationPlethysm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/PermutationPlethysm.lean) · 10 public theorems · 10 definitions · 1,116 lines

This module develops characteristic-free and modular plethysm decompositions for exterior, symmetric, and divided powers of representations, together with self-duality of permutation modules and Poincaré duality for exterior powers of regular representations of finite `p`-groups. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Direct-sum decompositions of exterior and symmetric powers**:
- `PaperLib.Rep.exteriorPowerBiprodIso`: `⋀^d(A ⊞ B) ≅ ⨁_{a=0}^d ⋀^a(A) ⊗ ⋀^{d-a}(B)`.
- `PaperLib.Representation.symmetricPowerProdEquiv`, `PaperLib.Rep.symmetricPowerBiprodIso`: `S^d(A ⊞ B) ≅ ⨁_{a=0}^d S^a(A) ⊗ S^{d-a}(B)`.
2. **Self-duality of permutation and induced-trivial representations**:
- `PaperLib.Rep.ofMulAction_dual_iso`, `PaperLib.Rep.ind_trivial_dual_iso`: `k[X]^* ≅ k[X]` for any finite `G`-set `X`, and `(Ind_H^G k)^* ≅ Ind_H^G k` over any commutative ring `k`.
3. **Modular orbit decompositions of exterior, dual symmetric, and divided powers**:
- `PaperLib.Rep.exteriorPower_ofMulAction_pGroup_decomp`: for a finite `p`-group `G` over a field `k` of characteristic `p`, `⋀^d(k[X])` decomposes into induced trivial representations from stabilizers of `d`-element subsets of `X`.
- `PaperLib.Rep.exteriorPower_leftRegular_decomp`: `⋀^d(k[G])` decomposes into induced trivial representations from subgroups `H_j ≤ G` with `1 ≤ |H_j|` and `|H_j| ∣ d`.
- `PaperLib.Rep.symmetricPower_dual_pi_leftRegular_decomp` and `PaperLib.Rep.dividedPower_pi_leftRegular_decomp`: `(S^d((k[G])^r))^*` and `D^d((k[G])^r)` decompose over any commutative ring `k` into induced trivial representations from subgroups `H_j ≤ G` with `1 ≤ |H_j| ≤ d` when `1 ≤ d`.
4. **Poincaré duality on exterior powers of regular representations of `p`-groups**:
- `PaperLib.Rep.exteriorPower_leftRegular_dual_iso`: for a finite `p`-group `G` in characteristic `p` and `b ≤ |G|`, `⋀^b(k[G]) ≅ (⋀^{|G|-b}(k[G]))^*`.

**Main definitions**

- `PaperLib.Representation.symmetricPowerProdEquiv`: equivariant Cauchy decomposition of symmetric powers of a product representation `S^d(ρ₁ × ρ₂)`.
- `PaperLib.Rep.exteriorPowerBiprodIso`, `PaperLib.Rep.symmetricPowerBiprodIso`: categorical biproduct decompositions of exterior and symmetric powers in `Rep k G`.

**Main results**

- `PaperLib.Representation.symmetricPowerProdEquiv_symm_lof_tprod`: explicit evaluation of the inverse Cauchy isomorphism on pure symmetric tensors.
- `PaperLib.Rep.ofMulAction_dual_iso`, `PaperLib.Rep.ind_trivial_dual_iso`: self-duality of finite permutation representations and finite-group induced trivial representations.
- `PaperLib.Rep.exteriorPower_ofMulAction_pGroup_decomp`, `PaperLib.Rep.exteriorPower_leftRegular_decomp`, `PaperLib.Rep.symmetricPower_dual_pi_leftRegular_decomp`, `PaperLib.Rep.dividedPower_pi_leftRegular_decomp`: orbit decompositions into induced trivial representations.
- `PaperLib.Rep.exteriorPower_leftRegular_dual_iso`, `PaperLib.Rep.exteriorPower_leftRegular_dual_iso_zmod_two`, `PaperLib.Rep.ind_trivial_dual_iso_zmod_two`: Poincaré duality for exterior powers of regular representations of finite `p`-groups and characteristic-2 specializations.

**Literature-linked results**

- *theorem, exact match* — Self-duality of finite permutation modules, plethysm decompositions of regular p-group modules, and Poincaré duality for exterior powers of k[G]. (7 declarations; Benson 1991; Hughes & Kemper 2000; Weyman 2003)

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Weyman 2003](https://doi.org/10.1017/cbo9780511546556), *Cohomology of Vector Bundles and Syzygies*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Hughes & Kemper 2000](https://doi.org/10.1080/00927870008826944), *Symmetric powers of modular representations, hilbert series and degree bounds*


### Submodule Relative Traces, Fong–Reynolds Annihilation, and $p$-Regular Centralizer Quotients

`PaperLib.RepresentationTheory.Modular.RegularTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/RegularTrace.lean) · 32 public theorems · 8 definitions · 780 lines

This module develops submodule relative traces $W_H^K = \mathrm{Tr}_H^K(W \cap M^H)$ on $R[G]$-modules (transitivity, subgroup-index scaling on fixed points, and Mackey orbit-stabilizer inclusion), equips the group algebra $k[G]$ (`MonoidAlgebra k G`) with its $k$-linear group conjugation action and $p$-regular subspaces $k[G]_{p'}$ and $k[H]_{p'}$, proves Fong–Reynolds complement annihilation $z d \in (k[H]_{p'})_{R_0}^H d$ under corner idempotents, and establishes the normal $p$-subgroup quotient bijection on $p$-regular centralizer elements inducing $k[C_G(Q)]_{p'} \simeq_k k[Q C_G(Q)/Q]_{p'}$ compatible with relative traces via `TauCeti.pFreePart` and `TauCeti.pPart`.

**Main declarations**

- `MulAction.submoduleRelativeTrace`, `MulAction.subgroupRelativeTraceMap_trans`, `MulAction.submoduleRelativeTrace_submoduleRelativeTrace`, `MulAction.subgroupRelativeTraceMap_of_mem_fixedPoints`, `MulAction.submoduleRelativeTrace_le_iSup_conj_inf`.
- `MonoidAlgebra.instMulSemiringActionConj`, `MonoidAlgebra.instSMulCommClassConj`, `MonoidAlgebra.IsPRegularElem`, `MonoidAlgebra.subgroupSubmodule`, `MonoidAlgebra.pRegularSubmodule`, `MonoidAlgebra.subgroupPRegularSubmodule`, `MonoidAlgebra.mul_mem_map_submoduleRelativeTrace_subgroupPRegularSubmodule`.
- `MonoidAlgebra.centralizerPRegularEquivQuotient`, `MonoidAlgebra.centralizerPRegularQuotientLinearEquiv`, `MonoidAlgebra.map_submoduleRelativeTrace_centralizerPRegularSubmodule`.

**Literature-linked results**

- *theorem, close match* — Compatibility of relative traces with p-regular centralizer submodules in group algebras. (2 declarations; Fong 1961; Reynolds 1963; Nagao & Tsushima 1989)

**Sources**: [Nagao & Tsushima 1989](https://doi.org/10.1016/c2013-0-11223-8), *Representations of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Fong 1961](https://doi.org/10.2307/1993497), *On the Characters of p-Solvable Groups*; [Reynolds 1963](https://doi.org/10.1017/s0027763000011004), *Blocks and Normal Subgroups of Finite Groups*


### Relative Projectivity and Injectivity with Respect to a Module

`PaperLib.RepresentationTheory.Modular.RelativeProjectiveTo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/RelativeProjectiveTo.lean) · 51 public theorems · 23 definitions · 1,485 lines

This module develops projectivity and injectivity relative to a fixed representation `M` in `Rep k G`, Higman's Lemma characterizing `M`-projective modules as retracts of tensor products `X ⊗ M`, and the Frobenius reciprocity bridge equating subgroup relative projectivity `P.IsRelProjective H` with module relative projectivity `IsRelProjectiveTo (Ind_H^G k) P`.

**Main declarations**

- `Rep.IsRelProjectiveTo`, `Rep.IsRelInjectiveTo`, `_def`, `_iff`, `_iff_shortComplex`.
- Closure under projectivity/injectivity, zero, isomorphisms, retracts, binary and finite biproducts, and monotonicity in `M` (`of_retract_left`, `congr_left`, `of_subsingleton_left`).
- `Rep.isRelProjectiveTo_tfae`, `Rep.isRelProjectiveTo_tfae_monoidal`, `Rep.isRelProjectiveTo_iff_isRelInjectiveTo`, `Rep.isRelProjectiveTo_iff_exists_retract_tensor`, `Rep.isRelProjectiveTo_iff_exists_retract_tprod`, `Rep.IsRelProjectiveTo.exists_retract_tprod`, `Rep.isRelProjectiveTo_tprod_right`, `Rep.isRelProjectiveTo_self`, `Rep.isRelInjectiveTo_self`, `Rep.IsRelProjectiveTo.tprodLeft`, `Rep.IsRelProjectiveTo.tprodRight`, `Rep.IsRelProjectiveTo.tensorLeft`, `Rep.IsRelProjectiveTo.tensorRight`, `Rep.isRelProjectiveTo_leftRegular_iff_projective`: Higman's Lemma and tensor-ideal closure.
- `Rep.isRelProjective_iff_isRelProjectiveTo_indTrivial`, `Rep.isRelProjectiveTo_biproduct_indTrivial_of_isRelProjective`: Frobenius reciprocity bridge.
- Modular witnesses over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of M-projectivity with M-injectivity, Higman-type characterization as direct summands of X ⊗ M, and equivalence of H-projectivity with k[G/H]-projectivity. (4 declarations; Auslander & Solberg 1993; Carlson 1996; Chouinard 1976)

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Carlson 1996](https://openalex.org/W1542700902), *Modules and Group Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Auslander & Solberg 1993](https://doi.org/10.1080/00927879308824717), *Relative homology and representation theory I*; [Chouinard 1976](https://doi.org/10.1016/0022-4049(76)90055-4), *Projectivity and relative projectivity over group rings*


### The Relative Stable Category Modulo a Module

`PaperLib.RepresentationTheory.Modular.RelativeStableCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/RelativeStableCategory.lean) · 38 public theorems · 11 definitions · 913 lines

This module constructs the `M`-relative stable category `Rep.RelStableCategory M` obtained by quotienting `Rep k G` by the two-sided morphism ideal `Rep.relStableIdeal M` of morphisms factoring through relatively `M`-projective representations.

**Main declarations**

- `Rep.relProjProperty`, `Rep.relProjProperty_def`, `Rep.relProjProperty_iff`, and closure instances (`ContainsZero`, `IsClosedUnderIsomorphisms`, `IsStableUnderRetracts`, `IsClosedUnderBinaryProducts`).
- `Rep.relStableIdeal`, `Rep.relStableIdeal_def`, `Rep.mem_relStableIdeal_iff`, `Rep.id_mem_relStableIdeal_iff`, `Rep.RelStableCategory`, `Rep.relStableFunctor`.
- `Rep.IsRelStableIso`, `Rep.isRelStableIso_def`, `Rep.isRelStableIso_iff`, and equivalence relation lemmas (`refl`, `symm`, `trans`, `of_iso`).
- `Rep.isRelStableIso_iff_exists_biprod`: direct-summand characterization over any commutative ring and monoid.
- `Rep.exists_finite_of_mem_relStableIdeal`, `Rep.isRelStableIso_iff_exists_biprod_finite`: finite-dimensional factorization and direct-summand characterization over a field for a finite group.
- Congruence under binary and finite biproducts (`biprod`, `biprod_left`, `biprod_right`, `isRelStableIso_biprod_of_isRelProjectiveTo_right`, `isRelStableIso_biprod_of_isRelProjectiveTo_left`, `isRelStableIso_zero_iff`, `biproduct`), tensor compatibility (`tprodLeft`, `tprodRight`, `tprod`, `tensorLeft`, `tensorRight`, `tensor`), Krull–Schmidt cancellation (`cancel_biprod_left`, `cancel_biprod_right`), and monotonicity in `M` (`of_retract_left`, `isRelStableIso_congr_left`, `of_projective_biprod`, `of_projective_stable`).
- Modular separation witnesses over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Characterization of relative stable isomorphisms up to adding M-projective direct summands and compatibility with tensor products. (3 declarations; Auslander & Solberg 1993; Carlson 1996)

**Sources**: [Carlson 1996](https://openalex.org/W1542700902), *Modules and Group Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Auslander & Solberg 1993](https://doi.org/10.1080/00927879308824717), *Relative homology and representation theory I*


### Trivial-Source Modules and Burry–Scott Modules

`PaperLib.RepresentationTheory.Modular.ScottModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/ScottModule.lean) · 48 public theorems · 15 definitions · 1,397 lines

This module develops the theory of trivial-source (`p`-permutation) modules and Burry–Scott modules in modular representation theory of finite groups inside `namespace ModularRep`, built on canonical `Rep k G` carriers under standard Lean axioms:

1. **Trivial-source / `p`-permutation modules (`ModularRep.IsTrivialSourceModule`)**: defined as direct summands (retracts) of finite permutation modules `Rep.ofMulAction k G X`, together with finiteness over `k`, orbit-decomposition equivalence with direct summands of finite direct sums of induced trivial modules `Ind_H^G k`, closure under direct sums, tensor products, restriction, induction along finite-index subgroups, and contragredient duality, and the characterization of indecomposable trivial-source modules as precisely those admitting the trivial module as a Green source (`ModularRep.isTrivialSourceModule_iff_exists_trivial_source`).
2. **Burry–Scott modules (`ModularRep.IsScottModule`)**: defined as indecomposable direct summands of `Ind_H^G k` admitting a nonzero homomorphism to the trivial module `k`, together with head and socle multiplicity-one theorems for `Ind_H^G k`, existence and uniqueness up to isomorphism, Sylow reduction (`Scott(G, H) ≅ Scott(G, P)`), the vertex theorem identifying the vertices of `Scott(G, H)` with the Sylow `p`-subgroups of `H`, the head–socle equivalence (`ModularRep.isScottModule_iff_socle`), and self-duality (`ModularRep.IsScottModule.isSelfDual`).
3. **Concrete non-vacuity and sharpness witnesses**: explicit characteristic-`2` separation on `C₂ = Multiplicative (ZMod 2)` over `ZMod 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTrivialSourceModule`, `isTrivialSourceModule_def`, `isTrivialSourceModule_iff`, `IsTrivialSourceModule.of_retract`, `IsTrivialSourceModule.of_iso`, `isTrivialSourceModule_congr`, `IsTrivialSourceModule.module_finite`, `isTrivialSourceModule_ofMulAction`, `isTrivialSourceModule_ind_trivial`, `isTrivialSourceModule_trivial`, `isTrivialSourceModule_leftRegular`, `IsTrivialSourceModule.biprod`, `IsTrivialSourceModule.biproduct`, `isTrivialSourceModule_iff_exists_biproduct_ind_trivial`, `IsTrivialSourceModule.tensor`, `IsTrivialSourceModule.res`, `IsTrivialSourceModule.ind`, `IsTrivialSourceModule.dual`, `isTrivialSourceModule_iff_exists_trivial_source`, `IsScottModule`, `isScottModule_def`, `isScottModule_iff`, `IsScottModule.indecomposable`, `IsScottModule.nonempty_retract_ind_trivial`, `IsScottModule.exists_hom_trivial_ne_zero`, `IsScottModule.of_iso`, `isScottModule_congr`, `IsScottModule.isTrivialSourceModule`, `IsScottModule.module_finite`, `finrank_hom_ind_trivial_trivial`, `finrank_hom_trivial_ind_trivial`, `exists_isScottModule`, `IsScottModule.nonempty_iso`, `isScottModule_iff_of_le_not_dvd_relIndex`, `isScottModule_iff_sylow`, `IsScottModule.nonempty_retract_res_trivial`, `IsScottModule.isVertexOf_of_isPGroup`, `IsScottModule.isVertexOf_sylow`, `IsScottModule.isVertexOf_iff_isConjugate_sylow`, `isScottModule_iff_socle` …

**Literature-linked results**

- *theorem, exact match* — Uniqueness up to isomorphism, dependence only on a Sylow p-subgroup P of H, vertex equality with P, equivalence of head and socle characterizations, and self-duality of Sc(G, H). (6 declarations; Scott 1973; Burry 1982; Broué 1985; Nagao & Tsushima 1989)

**Sources**: [Nagao & Tsushima 1989](https://doi.org/10.1016/c2013-0-11223-8), *Representations of Finite Groups*; [Thévenaz 1995](https://openalex.org/W1501285422), *G-Algebras and Modular Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Scott 1973](https://doi.org/10.1090/s0002-9947-1973-0310051-1), *Modular Permutation Representations*; [Burry 1982](https://doi.org/10.1080/00927878208822808), *Scott modules and lower defect groups*; [Broué 1985](https://doi.org/10.1090/s0002-9939-1985-0773988-9), *On Scott modules and p-permutation modules: an approach through the Brauer morphism*


### Jacobson Annihilators and Wedderburn–Artin Semisimple Quotients

`PaperLib.RepresentationTheory.Modular.SemisimpleQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/SemisimpleQuotient.lean) · 9 public theorems · 5 definitions · 675 lines

This module establishes the module-theoretic characterization of the Jacobson radical as the joint annihilator of all simple left modules and proves the Wedderburn–Artin structure and dimension identities for the semisimple quotient `A ⧸ Ring.jacobson A` of a finite-dimensional algebra `A` over an algebraically closed field `K`, all proved under standard Lean axioms.

**Main results**

- `PaperLib.Ring.smul_eq_zero_of_mem_jacobson`, `PaperLib.Ring.mem_jacobson_iff_forall_isSimpleModule_smul_eq_zero`: an element of a ring `A` belongs to `Ring.jacobson A` if and only if it annihilates every simple left `A`-module.
- `PaperLib.Algebra.exists_algEquiv_pi_end_quotient_jacobson_of_isAlgClosed`: for a finite-dimensional algebra `A` over an algebraically closed field `K`, there exists a finite exhaustive pairwise non-isomorphic family `S : Fin m → FGModuleCat A` of simple `A`-modules together with a `K`-algebra isomorphism `(A ⧸ Ring.jacobson A) ≃ₐ[K] ∀ i : Fin m, Module.End K (S i).obj`.
- `PaperLib.Algebra.sum_finrank_sq_le_finrank_quotient_jacobson`, `PaperLib.Algebra.finrank_quotient_jacobson_eq_sum_sq`: Bessel-type inequality and exact sum-of-squares identity `Module.finrank K (A ⧸ Ring.jacobson A) = ∑ i, finrank K (S i).obj ^ 2`.
- `PaperLib.Algebra.jacobson_prod_field_eq_bot`, `PaperLib.Algebra.finrank_quotient_jacobson_prod_algClosure_rat`, `PaperLib.Algebra.jacobson_dualNumber_ne_bot`, `PaperLib.Algebra.finrank_quotient_jacobson_dualNumber_lt`: semisimple product and non-semisimple dual-number evaluations over fields and `AlgebraicClosure ℚ`.

**Literature-linked results**

- *theorem, exact match* — Annihilation of simple modules by the Jacobson radical and the Wedderburn–Artin matrix-product decomposition dim(A / J(A)) = ∑ (dim S_i)². (4 declarations; Lam 2001; Lang 2002; Jacobson 1989)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic Algebra. II*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Truncated Polynomial Algebras, Uniserial Modules, and Unipotent Jordan Blocks

`PaperLib.RepresentationTheory.Modular.UniserialJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/UniserialJordan.lean) · 35 public theorems · 29 definitions · 920 lines

This module develops the modular representation theory of finite cyclic $p$-groups and the Krull--Schmidt classification of modules over truncated polynomial algebras $A_N = k[X]/(X^N)$:

1. **Modular cyclic prime-power group algebras and unipotent Jordan blocks**: unique modular group-algebra isomorphism $k[G] \simeq_k k[X]/(X^{p^n})$ sending $g \mapsto 1 + \bar{X}$ (and $g - 1 \mapsto \bar{X}$) for finite cyclic groups of order $p^n$ in prime characteristic $p$, together with unipotent Jordan blocks $J_r(1) \in \mathrm{GL}_r(k)$ and their exact prime-power order $p^n$ when $p^{n-1} < r \le p^n$.
2. **Uniserial modules over $k[X]/(X^N)$**: for $0 \le r \le N$ over a field $k$, the $A_N$-submodules of $U_{N, r} = A_N / (\bar{X}^r)$ form the finite chain $W_j = \bar{X}^j U_{N, r}$ of dimension $r - j$, giving an order isomorphism $\{0, \dots, r\} \simeq_{\mathrm{ord}} \mathrm{Sub}_{A_N}(U_{N, r})$, uniseriality, indecomposability for $1 \le r \le N$, and simplicity if and only if $r = 1$.
3. **Krull--Schmidt decomposition and dimension bijections**: every finitely generated $A_N$-module over a field $k$ decomposes into a finite direct sum of blocks $U_{N, d_i}$ ($1 \le d_i \le N$), uniquely up to permutation of block sizes, and isomorphism classes of finite-dimensional indecomposable $A_N$-modules (and of $k[C_{p^n}]$-representations in characteristic $p$) correspond bijectively to $\{1, \dots, N\}$ via $\dim_k$.

**Main declarations**

- `MonoidAlgebra.cyclicAlgEquivTruncatedPoly`, `MonoidAlgebra.existsUnique_algEquiv_truncatedPoly_of_single_one`, `MonoidAlgebra.zmodPowAlgEquivTruncatedPoly`.
- `Matrix.superdiagShift`, `Matrix.GeneralLinearGroup.unipotentJordanBlock`, `Matrix.GeneralLinearGroup.unipotentJordanBlock_pow_prime_pow_eq_one`, `Matrix.GeneralLinearGroup.orderOf_unipotentJordanBlock`.
- `Polynomial.TruncatedPolyAlg`, `Polynomial.truncatedPolyX`, `Polynomial.UniserialTruncatedModule`, `Polynomial.uniserialSubmodule`, `Polynomial.uniserialSubmoduleOrderIso`, `Polynomial.isUniserial_uniserialTruncatedModule`, `Polynomial.isIndecomposable_uniserialTruncatedModule`, `Polynomial.isSimpleModule_uniserialTruncatedModule_iff`.
- `Polynomial.exists_directSum_uniserialTruncatedModule`, `Polynomial.exists_perm_of_directSum_uniserialTruncatedModule`, `ModuleCat.indecomposableTruncatedModEquiv`, `Rep.indecomposableCyclicEquiv`.

**Literature-linked results**

- *theorem, exact match* — Uniseriality, indecomposability, complete classification of indecomposable k[X]/(X^N)-modules, and Krull–Schmidt uniqueness of Jordan block multiplicities. (5 declarations; Alperin 1986; Benson 1991; Auslander, Reiten & Smalø 1995; Serre 1977)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Two-Dimensional Upper Unipotent Representations, Symmetric Powers, and Regular Splittings

`PaperLib.RepresentationTheory.Modular.UpperUnipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/UpperUnipotent.lean) · 23 public theorems · 17 definitions · 1,451 lines

Two-dimensional upper-triangular unipotent representations `Representation.upperUnipotentTwo ω` associated with group homomorphisms `ω : G →* Multiplicative k`, the structure and isomorphism classification of two-dimensional representations of finite `p`-groups in characteristic `p`, canonical bases and explicit binomial action formulas on symmetric powers `Sym[R]^m (Fin 2 → R)` and their duals, canonical chain inclusions and dual projections, and the Dickson--Vandermonde evaluation splitting `S^{d + |G|}(W) ≅ S^d(W) ⊞ k[G]` when `ω` is injective over a field.

**Main declarations**

- `Representation.upperUnipotentTwo`, `Representation.upperUnipotentTwo_det`, `Representation.upperUnipotentTwo_injective_iff`: 2-dimensional upper unipotent representations.
- `Representation.IsSpecialLinearFinTwo`: determinant-one predicate for 2-dimensional representations.
- `Rep.exists_upperUnipotentTwo_iso_of_finrank_two`, `Rep.upperUnipotentTwo_indecomposable_iff`, `Rep.upperUnipotentTwo_iso_iff`: classification of 2-dimensional modular representations of finite `p`-groups.
- `Representation.symFinTwoBasis`, `Representation.dualSymFinTwoBasis`, `Representation.upperUnipotentTwo_symmetricPower_apply_basis`, `Representation.upperUnipotentTwo_dualSymmetricPower_apply_basis`: canonical bases and binomial action formulas.
- `Rep.symUpperUnipotentIncl`, `Rep.dualSymUpperUnipotentProj`, `Rep.ker_dualSymUpperUnipotentProj`: chain inclusions and dual projections.
- `Rep.upperUnipotentTwo_sym_pred_card_iso_leftRegular`, `Rep.upperUnipotentTwo_sym_add_card_iso`, `Rep.upperUnipotentTwo_dualSym_add_card_iso`, `Rep.upperUnipotentTwo_dualSym_mod_card_iso`: Dickson--Vandermonde regular-summand splittings.

**Literature-linked results**

- *theorem, exact match* — Classification of 2-dimensional modular p-group representations and periodicity S^{d + |G|}(V) ≅ S^d(V) ⊕ k[G] for faithful 2-dimensional unipotent representations. (5 declarations; Alperin 1986; Hughes & Kemper 2000)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Hughes & Kemper 2000](https://doi.org/10.1080/00927870008826944), *Symmetric powers of modular representations, hilbert series and degree bounds*


### Relative Projectivity, Krull–Schmidt Decomposition, Vertices, and Sources

`PaperLib.RepresentationTheory.Modular.VertexSource` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/VertexSource.lean) · 80 public theorems · 8 definitions · 1,235 lines

This module develops the core theory of modular representation theory for finite groups in `namespace ModularRep`, built on canonical `Rep k G` and `ModuleCat k[G]` carriers under standard Lean axioms:

1. **Relative `H`-projectivity and Higman's criterion** (`ModularRep.IsRelativelyProjective`, `ModularRep.higman_relativeProjectivity_tfae`): five-way equivalence between relative `H`-projectivity, direct summand of an induced module, direct summand of `Ind_H^G Res_H^G M`, existence of an `H`-endomorphism of trace `1`, and splitting of all `H`-split epimorphisms onto `M`; automatic relative projectivity when `[G : H]` is invertible, when `p ∤ [G : H]`, at Sylow `p`-subgroups, and in characteristic `0`; closure under tensor products (left and right via the projection formula), duality (with full equivalence for reflexive modules), retracts, biproducts, monotonicity, induction, conjugation, and the Mackey restriction theorem for indecomposable/local-endomorphism summands.
2. **Krull–Schmidt theorem for `k`-finite representations and `k[G]`-modules** (`ModularRep.krullSchmidt_rep_existence`, `ModularRep.krullSchmidt_rep_existence_of_henselianRing`, `ModularRep.krullSchmidt_rep_uniqueness`, `ModularRep.krullSchmidt_rep_uniqueness_of_henselianRing`, `ModularRep.krullSchmidt_rep_cancellation`, `ModularRep.krullSchmidt_rep_cancellation_of_henselianRing`, `ModularRep.krullSchmidt_moduleCat_monoidAlgebra_existence`, `ModularRep.krullSchmidt_moduleCat_monoidAlgebra_uniqueness`, `ModularRep.indecomposable_dual_iff`): existence, uniqueness up to permutation and isomorphism, and cancellation over both fields and arbitrary Henselian local rings (via Nakayama's lemma on the residue-field fiber, without Noetherian hypotheses), together with transport to `ModuleCat k[G]` and invariance of indecomposability under duality.
3. **Green vertices and sources** (`ModularRep.IsVertexOf`, `ModularRep.IsSourceOf`): existence, `p`-subgroup property, subconjugacy under relative projectivity, conjugacy uniqueness, characterization of projective modules as vertex-`⊥` modules, invariance of vertices under duality (`ModularRep.isVertexOf_dual_iff`), vertex bounds for summands of induced modules (`ModularRep.IsVertexOf.isSubconjugate_of_retract_ind`, `ModularRep.IsVertexOf.isSubconjugate_map_of_retract_ind`), existence and `N_G(P)`-conjugacy uniqueness of sources, conjugation of sources, and duality of sources (`ModularRep.IsSourceOf.dual`).
4. **Non-vacuity and sharpness witnesses**: concrete characteristic-`2` separation on `C₂ = Multiplicative (ZMod 2)` over `ZMod 2` (trivial module vs. left regular module) and characteristic-`0` contrast over `ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRelativelyProjective`, `isRelativelyProjective_def`, `isRelativelyProjective_iff`, `higman_relativeProjectivity_tfae`, `isRelativelyProjective_top`, `isRelativelyProjective_ind`, `isRelativelyProjective_of_isUnit_index`, `isRelativelyProjective_of_not_dvd_index`, `isRelativelyProjective_of_sylow`, `isRelativelyProjective_of_charZero`, `IsRelativelyProjective.of_retract`, `IsRelativelyProjective.of_iso`, `isRelativelyProjective_congr`, `IsRelativelyProjective.biprod`, `IsRelativelyProjective.mono`, `IsRelativelyProjective.ind_map_subtype`, `isRelativelyProjective_conj_smul_iff`, `IsRelativelyProjective.of_isSubconjugate`, `IsRelativelyProjective.tensor_left`, `IsRelativelyProjective.tensor_right`, `IsRelativelyProjective.dual`, `isRelativelyProjective_dual_iff`, `IsRelativelyProjective.exists_isRelativelyProjective_inf_conj_of_retract_res`, `krullSchmidt_rep_existence`, `krullSchmidt_rep_existence_of_henselianRing`, `krullSchmidt_rep_uniqueness`, `krullSchmidt_rep_uniqueness_of_henselianRing`, `krullSchmidt_rep_cancellation`, `krullSchmidt_rep_cancellation_of_henselianRing`, `krullSchmidt_moduleCat_monoidAlgebra_existence`, `krullSchmidt_moduleCat_monoidAlgebra_uniqueness`, `indecomposable_dual_iff`, `IsVertexOf`, `isVertexOf_def`, `isVertexOf_iff`, `IsVertexOf.indecomposable`, `IsVertexOf.isRelativelyProjective`, `IsVertexOf.minimal`, `IsVertexOf.of_iso`, `isVertexOf_congr` …

**Literature-linked results**

- *theorem, exact match* — Existence, indecomposability, N_G(P)-conjugacy uniqueness, and duality compatibility of Green sources and vertices. (5 declarations; Green 1958; Alperin 1986; Benson 1991; Krause 2015)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02138-9), *Indecomposable representations at characteristic p*; [Green 1958](https://doi.org/10.1007/bf01558601), *On the indecomposable representations of a finite group*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*


### Witt Vector Complete DVRs, Projective Lifting, and Brauer's Defect-Zero Criterion

`PaperLib.RepresentationTheory.Modular.WittProjectiveLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Modular/WittProjectiveLift.lean) · 26 public theorems · 11 definitions · 1,462 lines

Four pillars of modular representation theory of finite groups (Serre, *Linear Representations of Finite Groups*, Ch. 14--15; Brauer's defect-zero criterion):

1. **Witt vector complete DVR bridge**: For prime $p$ and perfect field $k$ of char. $p$ (including algebraically closed fields), $W(k)$ is an $\mathfrak{m}$-adically complete char.-$0$ DVR with uniformizer $p$, char.-$0$ fraction field $\mathrm{Frac}(W(k))$, and surjective residue map `WittVector.constantCoeff : W(k) →+* k` of kernel $\mathfrak{m}_{W(k)} = (p)$.
2. **Projective & direct-summand lifting**: Over an $\mathfrak{m}_R$-adically complete DVR $R$ with residue field $k$, f.g. projective $k[G]$-modules lift uniquely up to isomorphism to f.g. projective $R[G]$-modules preserving indecomposability; $k[G]$-direct summands lift to $R[G]$ and extend to $K \otimes_R (-)$.
3. **Ordinary irreducibles in PIMs**: Over a complete DVR $R$ with char.-$0$ fraction field $K$, every f.d. simple $K[G]$-module is a $K[G]$-direct summand of $K \otimes_R P'$ for some f.g. projective indecomposable $R[G]$-module $P'$.
4. **Brauer's defect-zero criterion**: Over a domain $R$ with char.-$0$ fraction field $K$ and $R$-algebra field $k$, if a finite free $R$-lattice $L$ of rank $d > 0$ has absolutely simple generic fiber $K \otimes_R L$ and $|G| = u d$ with $u \in R^\times$ (e.g. $d \mid |G|$ and $p \nmid |G|/d$ over $W(k)$), then $k \otimes_R L$ is simple and projective over $k[G]$, witnessed on the $2$-dimensional $S_3$-augmentation lattice in char. $2$.

**Public declarations** (extracted from source; the module docstring lists none)

`perfectRing_of_isAlgClosed`, `wittVector_maximalIdeal_eq_span_p`, `wittVector_ker_constantCoeff_eq_maximalIdeal`, `wittVector_isAdicComplete_maximalIdeal`, `wittVector_charZero`, `wittVector_fractionRing_charZero`, `wittVectorResidueAlgebra`, `algebraMap_wittVectorResidueAlgebra`, `balancedExtensionEquivBaseChangeAsModule`, `balancedExtensionEquivBaseChangeAsModule_tmul_one`, `balancedExtensionEquivBaseChangeAsModule_symm_tmul`, `exists_baseChange_split_of_split`, `exists_projective_lift`, `nonempty_linearEquiv_of_reduction_equiv`, `isIndecomposableModule_iff_reduction`, `exists_split_of_reduction_split`, `exists_generic_split_of_reduction_split`, `exists_projective_lift_wittVector`, `isIndecomposableModule_iff_reduction_wittVector`, `exists_split_wittVector_of_reduction_split`, `exists_generic_split_wittVector_of_reduction_split`, `exists_pim_lift_split_of_isSimpleModule`, `exists_pim_lift_split_of_isSimpleModule_wittVector`, `isSimpleModule_and_projective_of_defect_zero`, `isSimpleModule_and_projective_of_not_dvd_index`, `isSimpleModule_and_projective_of_not_prime_dvd_index`, `isSimpleModule_and_projective_of_defect_zero_wittVector`, `permFinThreeAugSubmodule`, `permFinThreeAugmentationRep`, `permFinThreeAugmentationLattice`, `isSimpleModule_and_projective_permFinThree_mod_two`

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness up to isomorphism of projective lifts from k[G] to W(k)[G], indecomposability invariance under reduction mod p, and Brauer's defect-zero theorem (|G|_p | dim V ⟹ V is simple and projective mod p). (6 declarations; Serre 1977; Curtis & Reiner 1981; Alperin 1986)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*


