# Left Brace

Area `PaperLib.Algebra.LeftBrace` of DeepMind's PaperLib: 17 modules, 970 public theorems, 272 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 93 | Left Braces, the $\lambda$-Action, and Left Brace Morphisms |
| `CycleBase` | 29 | Cycle Bases and Rump's Ideal–Congruence Correspondence |
| `CycleSet` | 123 | Rump Cycle Sets, Yang--Baxter Correspondence, and Congruences |
| `CycleSetBrace` | 22 | Holomorph Construction and Structure Left Brace of a Cycle Set |
| `CycleSetBridge` | 56 | Rump's Cycle Set Bridge, Functoriality, and Retraction--Socle Isomorphism |
| `Extension` | 82 | Extensions of Left Braces, Admissible Actions, and Crossed Products |
| `Ideal` | 76 | Left Ideals, Two-Sided Ideals, Quotient Left Braces, the Socle, and Torsion Left Ideals |
| `LinearCycleSet` | 119 | Linear Cycle Sets, Rump's Left Brace Equivalence, and Ideal Structure |
| `OreStructureGroup` | 23 | Structure Group and Bijective 1-Cocycle of a Yang--Baxter Solution |
| `PermGroupBrace` | 21 | Associated Permutation Group Left Braces and Socle Isomorphisms |
| `PrimeCycleSet` | 7 | Simplicity and Prime-Size Classification of Finite Cycle Sets |
| `Retraction` | 59 | Retraction Congruence, Simple Cycle Sets, and Explicit Models |
| `StructureBrace` | 17 | Underlying Left Brace of an Involutive Non-Degenerate Yang--Baxter Solution |
| `StructureCocycle` | 110 | Structure Monoid and Structure Group 1-Cocycles, Left Brace Realization, and Garside Structure |
| `StructureGroup` | 77 | Structure Monoids, Structure Groups, and the Left Brace Cycle-Set Double |
| `StructureMonoid` | 23 | Structure Monoid of an Involutive Non-Degenerate Yang--Baxter Solution |
| `YangBaxter` | 33 | Set-Theoretic Solutions of the Yang--Baxter Equation |

### Left Braces, the $\lambda$-Action, and Left Brace Morphisms

`PaperLib.Algebra.LeftBrace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/Basic.lean) · 93 public theorems · 17 definitions · 855 lines

This module develops Rump's left braces (in the multiplicative formulation of Cedó, Jespers, and Okniński), trivial left braces on arbitrary additive commutative groups, the concrete nontrivial left brace of order $4$ on $\mathbb{Z}/4\mathbb{Z}$, the $\lambda$-automorphism action $\lambda : A \to \mathrm{Aut}(A, +)$ valued in `Multiplicative (AddAut A)`, and bundled left brace homomorphisms (`LeftBraceHom`) and isomorphisms (`LeftBraceEquiv`).

**Main declarations**

- `LeftBrace`, `LeftBrace.mul_zero`, `LeftBrace.one_eq_zero`, `LeftBrace.zero_mul`, `LeftBrace.mul_add`, `LeftBrace.IsTrivial`: left brace typeclass, basic identities, and trivial left brace predicate.
- `TrivialLeftBrace`, `TrivialLeftBrace.instLeftBrace`, `TrivialLeftBrace.isTrivial`: canonical trivial left brace structure on any additive commutative group $G$.
- `ZMod4LeftBrace`, `ZMod4LeftBrace.instLeftBrace`, `ZMod4LeftBrace.not_isTrivial`, `ZMod4LeftBrace.lambda_apply_val`: concrete nontrivial left brace of order $4$ with $a \cdot b = a + (1 + 2a)b$.
- `LeftBrace.lambdaFun`, `LeftBrace.lambdaAddEquiv`, `LeftBrace.lambda`, `LeftBrace.mul_eq_add_lambda`, `LeftBrace.add_eq_mul_lambda_inv`, `LeftBrace.inv_eq_neg_lambda_inv`, `LeftBrace.inv_mul_eq_lambda_inv_neg_add`, `LeftBrace.isTrivial_iff_lambda_eq_one`: the $\lambda$-action homomorphism into `Multiplicative (AddAut A)` and fundamental brace identities.
- `LeftBrace.exists_nontrivial_isTrivial`, `LeftBrace.exists_nontrivial_not_isTrivial`, `LeftBrace.exists_nontrivial_leftBrace_lambda_ne`: nontrivial positive and negative separation witnesses.
- `LeftBraceHom`, `LeftBraceHom.id`, `LeftBraceHom.comp`, `LeftBraceHom.map_lambda`, `LeftBraceEquiv`, `LeftBraceEquiv.refl`, `LeftBraceEquiv.symm`, `LeftBraceEquiv.trans`, `LeftBraceEquiv.map_lambda`: bundled homomorphisms and isomorphisms of left braces.

**Literature-linked results**

- *theorem, close match* — Coincidence of additive and multiplicative identities, brace distributivity law, triviality of TrivialLeftBrace, and arithmetic identities on the order-4 left brace ZMod4LeftBrace. (10 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó 2018](https://doi.org/10.4399/97888255161422), *Left Braces: Solutions of the Yang-Baxter Equation*; [Rump 2006](https://doi.org/10.1016/j.jpaa.2006.07.001), *Classification of cyclic braces*


### Cycle Bases and Rump's Ideal–Congruence Correspondence

`PaperLib.Algebra.LeftBrace.CycleBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/CycleBase.lean) · 29 public theorems · 11 definitions · 735 lines

This module develops the theory of cycle bases and transitive cycle bases in left braces, Rump's correspondence between ideals of a left brace and congruences of a cycle base, minimal ideals of left braces, and the canonical embedding of an irretractable indecomposable cycle set into its permutation group left brace.

**Main declarations**

- `LeftBrace.IsLambdaInvariant`, `LeftBrace.instCycleSetLambdaInvariant`, `LeftBrace.instIsNondegenerateLambdaInvariant`: $\lambda$-invariant subsets of a left brace and their inherited non-degenerate cycle set structure.
- `LeftBrace.IsCycleBase`, `LeftBrace.IsTransitiveCycleBase`, `LeftBrace.IsCycleBase.subgroup_closure_eq_top`, `LeftBrace.IsTransitiveCycleBase.isIndecomposable`, `LeftBrace.IsTransitiveCycleBase.nontrivial_of_socle_eq_bot`: cycle bases and transitive cycle bases of a left brace.
- `LeftBrace.IdealActsTransitively`, `LeftBrace.idealOrbitSetoid`, `LeftBrace.isCongruence_idealOrbitSetoid`, `LeftBrace.congruenceAddSubgroup`, `LeftBrace.congruenceIdeal`, `LeftBrace.isIdeal_congruenceIdeal`, `LeftBrace.idealOrbitSetoid_congruenceIdeal_le`: Rump's correspondence between ideals of a finite left brace and congruences of a cycle base.
- `LeftBrace.IsMinimalIdeal`, `LeftBrace.exists_isMinimalIdeal_le`: minimal ideals of left braces.
- `YangBaxter.CycleSet.isTransitiveCycleBase_range_ofSigmaInv`, `YangBaxter.CycleSet.equivRangeOfSigmaInv`: embedding an indecomposable irretractable cycle set as a transitive cycle base of its associated permutation group left brace.

**Literature-linked results**

- *theorem, close match* — Ideal-congruence Galois correspondence on cycle bases, indecomposability of transitive cycle bases, existence of minimal ideals, and transitive cycle-base embedding of irretractable indecomposable cycle sets. (11 declarations; Rump 2004)

**Sources**: [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*; [Cedó & Okniński 2021](https://doi.org/10.1016/j.aim.2021.107968), *Constructing finite simple solutions of the Yang-Baxter equation*


### Rump Cycle Sets, Yang--Baxter Correspondence, and Congruences

`PaperLib.Algebra.LeftBrace.CycleSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/CycleSet.lean) · 123 public theorems · 32 definitions · 1,013 lines

This module formalizes Rump's cycle sets (`YangBaxter.CycleSet`), the squaring map and non-degeneracy (`YangBaxter.CycleSet.sqMap`, `YangBaxter.CycleSet.IsNondegenerate`), Rump's bijection between non-degenerate cycle sets and involutive non-degenerate set-theoretic Yang--Baxter solutions (`YangBaxter.NondegenerateCycleSet.equivInvolutiveNondegenerateYBE`), cycle set homomorphisms and isomorphisms (`YangBaxter.CycleSetHom`, `YangBaxter.CycleSetEquiv`), two-sided congruences and arbitrary-cardinality quotient cycle sets on `Quotient c` (`YangBaxter.CycleSet.IsCongruence`, `YangBaxter.CycleSet.instCycleSetQuotient`), and nontrivial separation witnesses.

**Main declarations**

- `YangBaxter.CycleSet`, `YangBaxter.IsCycleSetMul`, `YangBaxter.CycleSet.sqMap`, `YangBaxter.CycleSet.IsNondegenerate`, `YangBaxter.CycleSet.sqEquiv`: cycle sets, squaring map, and non-degeneracy.
- `YangBaxter.CycleSet.trivial`, `YangBaxter.CycleSet.intSubPos`, `YangBaxter.IsNondegenerateCycleSetMul`: trivial non-degenerate and infinite degenerate examples.
- `YangBaxter.CycleSet.toYBE`, `YangBaxter.CycleSet.ybeRightPerm`, `YangBaxter.NondegenerateCycleSet`, `YangBaxter.InvolutiveNondegenerateYBESolution`, `YangBaxter.NondegenerateCycleSet.equivInvolutiveNondegenerateYBE`: Rump's correspondence.
- `YangBaxter.CycleSetHom`, `YangBaxter.CycleSetEquiv`, `YangBaxter.CycleSetEquiv.isNondegenerate_iff`, `YangBaxter.CycleSet.IsCongruence`, `YangBaxter.CycleSet.instCycleSetQuotient`, `YangBaxter.CycleSet.instIsNondegenerateQuotient`, `YangBaxter.CycleSet.quotientMk`: morphisms, isomorphisms, congruences, and quotients.
- `YangBaxter.exists_nontrivial_isCycleSetMul`, `YangBaxter.exists_nontrivial_not_isCycleSetMul`, `YangBaxter.exists_nontrivial_isNondegenerateCycleSetMul`, `YangBaxter.exists_nontrivial_not_isNondegenerateCycleSetMul`, `YangBaxter.exists_nontrivial_isNondegenerate`, `YangBaxter.exists_nontrivial_not_isNondegenerate`, `YangBaxter.exists_nontrivial_isCongruence`, `YangBaxter.exists_nontrivial_not_isCongruence`, `YangBaxter.exists_nontrivial_isEpimorphism`, `YangBaxter.exists_nontrivial_not_isEpimorphism`: nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Rump's correspondence between non-degenerate cycle sets and involutive non-degenerate set-theoretic Yang-Baxter solutions, together with non-degeneracy separation witnesses. (12 declarations; Rump 2004)

**Sources**: [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*; [Cedó 2018](https://doi.org/10.4399/97888255161422), *Left Braces: Solutions of the Yang-Baxter Equation*


### Holomorph Construction and Structure Left Brace of a Cycle Set

`PaperLib.Algebra.LeftBrace.CycleSetBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/CycleSetBrace.lean) · 22 public theorems · 15 definitions · 1,203 lines

This module develops two foundational constructions for left braces and non-degenerate cycle sets:

1. **Holomorph construction of left braces**: `LeftBrace.ofLambda` equips an additive commutative group $(A, +)$ and map $\lambda : A \to \mathrm{Aut}(A, +)$ (valued in `Multiplicative (AddAut A)`) satisfying $\lambda_0 = 1$ and the cocycle identity $\lambda_{a + \lambda_a(b)} = \lambda_a \circ \lambda_b$ with a `LeftBrace` structure $a \cdot b = a + \lambda_a(b)$, together with the generator verification criterion `LeftBrace.lambda_cocycle_of_generators`.
2. **Structure left brace $G(X)$**: for any non-degenerate cycle set $(X, \cdot)$ of arbitrary cardinality, we construct the canonical structure left brace `YangBaxter.CycleSet.StructureBrace` on the free abelian group $\mathbb{Z}^{(X)}$ (via the inductive $\lambda$-cocycle on $\mathbb{N}^{(X)}$, right commutation, and right Ore fractions), prove its universal property `YangBaxter.CycleSet.StructureBrace.liftToLeftBrace`, identify its socle as the kernel of the canonical permutation representation `YangBaxter.CycleSet.StructureBrace.toPerm`, and show that its image is the associated permutation group $\mathcal{G}(X)$.

**Main declarations**

- `LeftBrace.ofLambda`, `LeftBrace.lambda_cocycle_of_generators`: holomorph construction of a left brace and its generator verification criterion.
- `YangBaxter.CycleSet.StructureBrace`, `YangBaxter.CycleSet.StructureBrace.single`, `YangBaxter.CycleSet.StructureBrace.instLeftBrace`, `YangBaxter.CycleSet.StructureBrace.toPerm`, `YangBaxter.CycleSet.StructureBrace.mem_socle_iff`, `YangBaxter.CycleSet.StructureBrace.range_toPerm`, `YangBaxter.CycleSet.StructureBrace.liftToLeftBrace`: the structure left brace $G(X)$ on $\mathbb{Z}^{(X)}$, its permutation representation, socle characterization, and universal property.

**Literature-linked results**

- *theorem, close match* — Generator criterion for the lambda-cocycle identity, additive generation of the structure left brace, identification of its socle with the kernel of the permutation action, and universal property. (12 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Bachiller, Cedó & Jespers 2016](https://doi.org/10.1016/j.jalgebra.2016.05.024), *Solutions of the Yang–Baxter equation associated with a left brace*


### Rump's Cycle Set Bridge, Functoriality, and Retraction--Socle Isomorphism

`PaperLib.Algebra.LeftBrace.CycleSetBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/CycleSetBridge.lean) · 56 public theorems · 8 definitions · 513 lines

This module unites the algebraic theory of left braces (`LeftBrace`) with the combinatorial Yang--Baxter and cycle set theory (`YangBaxter`, `YangBaxter.CycleSet`). Every left brace $A$ carries Rump's canonical non-degenerate cycle set structure with left multiplications $\sigma_a(b) = \lambda_{a^{-1}}(b)$ and explicit bijective squaring map $T(a) = -a^{-1}$, inducing an involutive non-degenerate set-theoretic Yang--Baxter solution $r_A(a, b) = (\lambda_a(b), \lambda_{(\lambda_a(b))^{-1}}(a))$ that factorizes brace multiplication and characterizes triviality of $A$. Left brace homomorphisms and isomorphisms act functorially on canonical cycle sets, and the Etingof--Schedler--Soloviev retraction $\mathrm{Ret}(A)$ is canonically isomorphic as a cycle set to the socle quotient left brace $A / \mathrm{socle}(A)_{\mathrm{add}}$. Finally, we establish concrete cycle set, Yang--Baxter, and retraction witnesses on `ZMod4LeftBrace`.

**Main declarations**

- `LeftBrace.sigmaPerm`, `LeftBrace.instCycleSet`, `LeftBrace.sqMap_eq_neg_inv`, `LeftBrace.sqMapPerm`, `LeftBrace.instIsNondegenerateCycleSet`, `LeftBrace.toNondegenerateCycleSet`: Rump's canonical non-degenerate cycle set on a left brace $A$ of arbitrary cardinality.
- `LeftBrace.toInvolutiveNondegenerateYBESolution`, `LeftBrace.toYBE_eq`, `LeftBrace.mul_eq_lambda_mul_ybeRight`, `LeftBrace.ybeRight_toYBE_eq_inv_mul`, `LeftBrace.isTrivial_iff_forall_sigma_eq`, `LeftBrace.isTrivial_iff_toYBE_eq_swap`, `LeftBrace.isTrivial_tfae`: induced Yang--Baxter solution, multiplicative factorization, and triviality equivalences.
- `LeftBraceHom.toCycleSetHom`, `LeftBraceHom.map_toYBE`, `LeftBraceEquiv.toCycleSetEquiv`: functoriality of the canonical cycle set and Yang--Baxter constructions.
- `LeftBrace.retractSetoid_rel_iff_inv_mul_mem_socle`, `LeftBrace.retractSetoid_eq_leftRel_socle`, `LeftBrace.retractSetoid_eq_addLeftRel_socle`, `LeftBrace.retEquivQuotientSocle`, `LeftBrace.retCycleSetEquivQuotientSocle`: canonical cycle set isomorphism $\mathrm{Ret}(A) \simeq A / \mathrm{socle}(A)_{\mathrm{add}}$.
- `ZMod4LeftBrace.sigma_apply_val`, `ZMod4LeftBrace.toYBE_ne_swap`, `ZMod4LeftBrace.retractSetoid_ne_bot`, `ZMod4LeftBrace.retractSetoid_ne_top`, `ZMod4LeftBrace.not_isSimple_cycleSet`, `LeftBrace.exists_nontrivial_leftBrace_nonSwap_ybe`: concrete four-element witnesses.

**Literature-linked results**

- *theorem, close match* — Non-degeneracy of the canonical brace cycle set, triviality criteria via the flip solution, functoriality on Yang-Baxter solutions, and coincidence of the retraction relation with cosets of the socle. (12 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*


### Extensions of Left Braces, Admissible Actions, and Crossed Products

`PaperLib.Algebra.LeftBrace.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/Extension.lean) · 82 public theorems · 22 definitions · 1,268 lines

Formalizes extensions of left braces (`LeftBrace`) by trivial ideals (`TrivialLeftBrace`), admissible extension actions $(\blackdiamond, \Yleft)$, crossed-product cocycles $(\beta, f)$, and crossed-product left braces $I \times_{\beta, f}^{\blackdiamond, \Yleft} H$.

**Main declarations**

- `LeftBrace.extRightAction`, `LeftBrace.IsExtensionAction`, `LeftBrace.isExtensionAction_iff`, `LeftBrace.IsExtensionAction.yl_bd_sigma`, `LeftBrace.IsExtensionAction.yl_bd_eq`: admissible extension actions and bilinear/cycle characterization.
- `LeftBrace.Extension`, `LeftBrace.Extension.Equiv`, `LeftBrace.Extension.bijective_of_hom`, `LeftBrace.Extension.leftBraceEquivOfHom`, `LeftBrace.Extension.equiv_equivalence`, `LeftBrace.Extension.InducesActions`, `LeftBrace.Extension.inducesActions_of_section`, `LeftBrace.Extension.InducesActions.isExtensionAction`, `LeftBrace.Extension.Equiv.inducesActions_iff`, `LeftBrace.ExtWithActions`, `LeftBrace.Extension.InducesActions.yl_eq_zero_iff_mem_socle`: extensions, equivalence, induced actions, section independence, extension classes, and socle criterion.
- `LeftBrace.IsCrossedProdCocycle`, `LeftBrace.IsCrossedProdCocycle.f_zero_right`, `LeftBrace.IsCrossedProdCocycle.f_zero_left`, `LeftBrace.CrossedProd`, `LeftBrace.CrossedProd.leftBrace`, `LeftBrace.CrossedProd.toExtension`, `LeftBrace.CrossedProd.isExtensionAction_and_isCrossedProdCocycle`, `LeftBrace.crossedProd_equiv_iff`, `LeftBrace.exists_equiv_crossedProd`: crossed-product cocycles, left braces, equivalence criterion, and realization of every extension.
- `LeftBrace.exists_nontrivial_isExtensionAction_both_nontrivial`, `LeftBrace.exists_nontrivial_not_isExtensionAction_cycle_fail`, `LeftBrace.exists_nontrivial_isCrossedProdCocycle`, `LeftBrace.exists_nontrivial_not_isCrossedProdCocycle`, `LeftBrace.CrossedProd.exists_nontrivial_leftBrace_not_isExtensionAction`: nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence of extensions of left braces by trivial ideals with crossed-product left braces defined by admissible actions and cocycles, short-five-style bijectivity, and separation witnesses. (12 declarations; Bachiller 2017)

**Sources**: [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*; [Lebed & Vendramin 2016](https://doi.org/10.2140/pjm.2016.284.191), *Cohomology and extensions of braces*; [Rump 2008](https://doi.org/10.1142/s0219498808002904), *Semidirect products in algebraic logic and solutions of the quantum Yang–Baxter equation*


### Left Ideals, Two-Sided Ideals, Quotient Left Braces, the Socle, and Torsion Left Ideals

`PaperLib.Algebra.LeftBrace.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/Ideal.lean) · 76 public theorems · 10 definitions · 852 lines

This module develops the ideal and quotient theory of left braces (`LeftBrace`). We formalize left ideals (`LeftBrace.IsLeftIdeal`) and their mutually inverse correspondence with $\lambda$-invariant additive subgroups (`LeftBrace.IsLeftIdeal.toAddSubgroup`, `LeftBrace.toSubgroupOfLambdaInvariant`), two-sided ideals (`LeftBrace.IsIdeal`) and Rump's star-product characterization via $\lambda_u(a) - a \in I$, simple left braces (`LeftBrace.IsSimple`), coincidence of multiplicative and additive cosets and quotient left braces (`LeftBrace.instLeftBraceQuotient`, `LeftBrace.Quotient.mk`), the socle ideal (`LeftBrace.socle`), additive $n$-torsion left ideals for $n \in \mathbb{Z}$ (`LeftBrace.torsionLeftIdeal`) built on `AddSubgroup.torsionBy` and `AddEquiv.torsionByCongr`, and concrete separation witnesses on `ZMod4LeftBrace` and `TrivialLeftBrace (ZMod 2)`.

**Main declarations**

- `LeftBrace.IsLeftIdeal`, `LeftBrace.IsLeftIdealSet`, `LeftBrace.IsLeftIdeal.toAddSubgroup`, `LeftBrace.toSubgroupOfLambdaInvariant`: left ideals and the bijection with $\lambda$-invariant additive subgroups.
- `LeftBrace.IsIdeal`, `LeftBrace.IsLeftIdeal.normal_iff_lambda_sub_mem`, `LeftBrace.IsLeftIdeal.isIdeal_iff_lambda_sub_mem`, `LeftBrace.isIdeal_toSubgroupOfLambdaInvariant_iff`: two-sided ideals and the star-product characterization.
- `LeftBrace.IsSimple`: simple left braces.
- `LeftBrace.leftRel_eq_addLeftRel`, `LeftBrace.instLeftBraceQuotient`, `LeftBrace.Quotient.mk`: coset coincidence and quotient left braces modulo normal left ideals.
- `LeftBrace.socleSet`, `LeftBrace.socle`, `LeftBrace.lambda_eq_conj_of_mem_socle`, `LeftBrace.instIsIdealSocle`, `LeftBrace.isTrivial_iff_socle_eq_top`: the socle ideal and triviality criterion.
- `LeftBrace.addEquiv_mem_torsionBy`, `LeftBrace.lambda_mem_torsionBy`, `LeftBrace.torsionLeftIdeal`, `LeftBrace.instIsLeftIdealTorsion`: additive $n$-torsion left ideals for $n \in \mathbb{Z}$.
- `ZMod4LeftBrace.socle_eq_torsionLeftIdeal_two`, `ZMod4LeftBrace.nontrivial_quotient_socle`, `LeftBrace.isSimple_trivialLeftBrace_zmod2`, `LeftBrace.not_isSimple_zmod4LeftBrace`, `LeftBrace.exists_nontrivial_isLeftIdeal`, `LeftBrace.exists_nontrivial_not_isLeftIdeal`, `LeftBrace.exists_nontrivial_isIdeal`, `LeftBrace.exists_nontrivial_not_isIdeal`, `LeftBrace.exists_nontrivial_isSimple`, `LeftBrace.exists_nontrivial_not_isSimple`: concrete structural results and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Bijection between left ideals and lambda-invariant additive subgroups, star-product criterion λ_u(a) - a ∈ I for two-sided ideals, and coincidence of additive and multiplicative cosets. (8 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó 2018](https://doi.org/10.4399/97888255161422), *Left Braces: Solutions of the Yang-Baxter Equation*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### Linear Cycle Sets, Rump's Left Brace Equivalence, and Ideal Structure

`PaperLib.Algebra.LeftBrace.LinearCycleSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/LinearCycleSet.lean) · 119 public theorems · 32 definitions · 1,273 lines

This module develops Wolfgang Rump's theory of **linear cycle sets** (also called cycle modules over $\mathbb{Z}$), following Rump (2005, *Adv. Math.* 193, 40--55; 2007, *J. Algebra* 307, 153--170). A linear cycle set is an additive abelian group $(H, +)$ equipped with bijective additive left translations $m \mapsto h \cdot m$ satisfying the right-compatibility law $(h + l) \cdot m = (h \cdot l) \cdot (h \cdot m)$.

**Main declarations**

- `LeftBrace.LinearCycleSet`, `LeftBrace.LinearCycleSet.ext`, `LeftBrace.LinearCycleSet.lcdotAddEquiv`, `LeftBrace.LinearCycleSet.cycle_eq`, `LeftBrace.LinearCycleSet.instCycleSet`, `LeftBrace.LinearCycleSet.sqMapPerm`, `LeftBrace.LinearCycleSet.instIsNondegenerate`, `LeftBrace.LinearCycleSet.toNondegenerateCycleSet`: linear cycle sets, explicit translation and squaring inverses, and canonical non-degenerate cycle set structure under standard Lean axioms.
- `LeftBrace.LinearCycleSet.braceMul`, `LeftBrace.LinearCycleSet.braceInv`, `LeftBrace.LinearCycleSet.toLeftBrace`, `LeftBrace.toLinearCycleSet`, `LeftBrace.toLinearCycleSet_toLeftBrace`, `LeftBrace.LinearCycleSet.toLeftBrace_toLinearCycleSet`, `LeftBrace.LinearCycleSet.equivLeftBrace`: Rump's constructive equivalence between linear cycle sets and left braces.
- `LeftBrace.LinearCycleSet.IsTrivial`, `LeftBrace.TrivialLinearCycleSet`, `LeftBrace.LinearCycleSetHom`, `LeftBrace.LinearCycleSetEquiv`, `LeftBrace.LinearCycleSetEquiv.ofBijective`: trivial linear cycle sets, bundled homomorphisms, kernels, ranges, and isomorphisms.
- `LeftBrace.LinearCycleSet.IsIdeal`, `LeftBrace.LinearCycleSet.IsCentralIdeal`, `LeftBrace.LinearCycleSet.socle`, `LeftBrace.LinearCycleSet.center`, `LeftBrace.LinearCycleSet.instIsIdealSocle`, `LeftBrace.LinearCycleSet.instIsCentralIdealCenter`, `LeftBrace.LinearCycleSet.le_center_of_isCentralIdeal`: ideals, central ideals, socle, and center of a linear cycle set, together with concrete witnesses on `ZMod4LeftBrace`.

**Literature-linked results**

- *theorem, close match* — Explicit computable left-translation inverses, automatic cycle identity and non-degeneracy, and group-axiom verification for the associated left brace multiplication. (7 declarations; Rump 2006)

**Sources**: [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*


### Structure Group and Bijective 1-Cocycle of a Yang--Baxter Solution

`PaperLib.Algebra.LeftBrace.OreStructureGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/OreStructureGroup.lean) · 23 public theorems · 17 definitions · 730 lines

This module formalizes the structure group $G(X, r)$ of an arbitrary-cardinality involutive non-degenerate set-theoretic Yang--Baxter solution $(X, r)$, constructed as the group of right Ore fractions of `YangBaxter.BraidedStructureMonoid r`. We establish the injective embedding $M(X, r) \hookrightarrow G(X, r)$, the extension of the left permutation action $\Lambda : G(X, r) \to \mathrm{Sym}(X)$, the generation of $G(X, r)$ by $X$, and the canonical bijective $1$-cocycle $\pi : G(X, r) \simeq \mathbb{Z}^{(X)}$ onto `FreeAbelianGroup X`.

**Main declarations**

- `YangBaxter.OreStructureGroup.multisetToFreeAbelian`, `YangBaxter.OreStructureGroup.freeAbelianSplit`, `YangBaxter.OreStructureGroup.jMonoid`, `YangBaxter.OreStructureGroup.kMonoid`, `YangBaxter.OreStructureGroup.cPair`, `YangBaxter.OreStructureGroup.lambdaPair`, `YangBaxter.OreStructureGroup.rightOreRel`, `YangBaxter.OreStructureGroup.rightOreSetoid`, `YangBaxter.OreStructureGroup.oreWitnessL`, `YangBaxter.OreStructureGroup.oreWitnessR`, `YangBaxter.OreStructureGroup.mulPair`: right Ore equivalence, common-multiple witnesses, and cocycle data on $M(X, r) \times M(X, r)$.
- `YangBaxter.OreStructureGroup`, `YangBaxter.OreStructureGroup.instGroup`, `YangBaxter.OreStructureGroup.ofMonoid`, `YangBaxter.OreStructureGroup.ofMonoid_injective`, `YangBaxter.OreStructureGroup.of`, `YangBaxter.OreStructureGroup.of_injective`, `YangBaxter.OreStructureGroup.exists_eq_ofMonoid_mul_inv`: right-Ore structure group $G(X, r)$, embeddings of $M(X, r)$ and $X$, and fraction decomposition.
- `YangBaxter.OreStructureGroup.leftAction`, `YangBaxter.OreStructureGroup.leftAction_of`, `YangBaxter.OreStructureGroup.cocycleEquiv`, `YangBaxter.OreStructureGroup.cocycleEquiv_one`, `YangBaxter.OreStructureGroup.cocycleEquiv_of`, `YangBaxter.OreStructureGroup.cocycleEquiv_mul`, `YangBaxter.OreStructureGroup.subgroup_closure_range_of`: permutation action, bijective $1$-cocycle onto `FreeAbelianGroup X`, and generation by $X$.

**Literature-linked results**

- *theorem, close match* — Characterization of the right Ore relation via the 1-cocycle pair map, injectivity of M(X, r) -> G(X, r) and X -> G(X, r), right-fraction presentation, and generation by X. (10 declarations; Etingof, Schedler & Soloviev 1999)

**Sources**: [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Gateva-Ivanova 2018](https://doi.org/10.1016/j.aim.2018.09.005), *Set-theoretic solutions of the Yang–Baxter equation, braces and symmetric groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*


### Associated Permutation Group Left Braces and Socle Isomorphisms

`PaperLib.Algebra.LeftBrace.PermGroupBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/PermGroupBrace.lean) · 21 public theorems · 11 definitions · 507 lines

This module constructs the canonical left brace structure `YangBaxter.CycleSet.PermGroupBrace` on the associated permutation group $\mathcal{G}(X) \le \mathrm{Sym}(X)$ of any non-degenerate cycle set $(X, \cdot)$ (with multiplicative group operation given literally by permutation composition), establishes the fundamental $\lambda$-action and additive generation formulas, proves that $\mathrm{Soc}(\mathcal{G}(X)) = \{\mathrm{id}_X\}$ whenever $X$ is irretractable, and proves the canonical left brace isomorphism $A / \mathrm{Soc}(A) \cong \mathcal{G}(A)$ for every left brace $A$.

**Main declarations**

- `YangBaxter.CycleSet.PermGroupBrace`, `YangBaxter.CycleSet.PermGroupBrace.instGroup`, `YangBaxter.CycleSet.PermGroupBrace.instLeftBrace`, `YangBaxter.CycleSet.PermGroupBrace.mulEquiv`: the associated permutation group left brace $(\mathcal{G}(X), +, \circ)$ whose multiplicative group is `YangBaxter.CycleSet.permGroup X`.
- `YangBaxter.CycleSet.PermGroupBrace.ofSigma`, `YangBaxter.CycleSet.PermGroupBrace.ofSigmaInv`, `YangBaxter.CycleSet.PermGroupBrace.structureToPermGroupBrace`, `YangBaxter.CycleSet.PermGroupBrace.lambda_ofSigmaInv`, `YangBaxter.CycleSet.PermGroupBrace.addSubgroup_closure_range_ofSigmaInv`, `YangBaxter.CycleSet.PermGroupBrace.ofSigma_eq_neg_ofSigmaInv_sq`, `YangBaxter.CycleSet.PermGroupBrace.range_sub_ofSigma_eq_range_sub_ofSigmaInv`: canonical generators, quotient homomorphism from $G(X)$, $\lambda$-action formula, and additive identities.
- `YangBaxter.CycleSet.PermGroupBrace.socle_eq_bot_of_isIrretractable`: triviality of $\mathrm{Soc}(\mathcal{G}(X))$ for irretractable non-degenerate cycle sets.
- `LeftBrace.quotientSocleEquivPermGroupBrace`, `LeftBrace.quotientSocleEquivPermGroupBrace_mk`: the canonical left brace isomorphism $A / \mathrm{Soc}(A) \cong \mathcal{G}(A)$.

**Literature-linked results**

- *theorem, close match* — Surjectivity of the quotient map from the structure brace to the permutation group brace, additive generation by inverse left translations, triviality of the socle for irretractable cycle sets, and the ZMod4LeftBrace witness. (7 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Bachiller 2016](https://doi.org/10.1016/j.jalgebra.2016.01.011), *Counterexample to a conjecture about braces*


### Simplicity and Prime-Size Classification of Finite Cycle Sets

`PaperLib.Algebra.LeftBrace.PrimeCycleSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/PrimeCycleSet.lean) · 7 public theorems · 1 definitions · 1,195 lines

This module establishes fundamental structural theorems on finite simple and prime-size indecomposable non-degenerate cycle sets, including the Etingof–Schedler–Soloviev classification of indecomposable involutive solutions of prime cardinality.

**Main declarations**

- `YangBaxter.CycleSet.IsSimple.isIndecomposable`: every simple finite cycle set of cardinality $> 2$ is indecomposable (Cedó–Okniński).
- `YangBaxter.CycleSet.IsSimple.isIrretractable_of_not_prime`: every simple finite cycle set of non-prime cardinality is irretractable (Vendramin).
- `YangBaxter.CycleSet.isIndecomposable_zmod_of_pos`, `YangBaxter.CycleSet.isSimple_zmod_of_prime`: indecomposability and simplicity of cyclic shift cycle sets on $\mathbb{Z}/p\mathbb{Z}$.
- `YangBaxter.CycleSet.isRetractable_of_isIndecomposable_of_prime`, `YangBaxter.CycleSet.nonempty_equiv_zmod_of_isIndecomposable_of_prime`, `YangBaxter.CycleSet.isSimple_of_isIndecomposable_of_prime`: the Etingof–Schedler–Soloviev theorem that every finite indecomposable non-degenerate cycle set of prime cardinality is retractable, isomorphic to $\mathbb{Z}/p\mathbb{Z}$, and simple.

**Literature-linked results**

- *theorem, close match* — Indecomposability of every finite simple cycle set of size > 2, indecomposability of cyclic shift cycle sets, and simplicity of cyclic shifts of prime order. (3 declarations; Cedó & Okniński 2021)
- *theorem, close match* — Irretractability of every finite simple non-degenerate cycle set of non-prime cardinality. (1 declaration; Vendramin 2015)
- *theorem, close match* — Etingof-Guralnick-Soloviev theorem: every finite indecomposable non-degenerate cycle set of prime cardinality is retractable, simple, and isomorphic to the cyclic shift on Z/pZ. (3 declarations; Etingof, Soloviev & Guralnick 2001)

**Sources**: [Etingof, Soloviev & Guralnick 2001](https://doi.org/10.1006/jabr.2001.8842), *Indecomposable Set-Theoretical Solutions to the Quantum Yang–Baxter Equation on a Set with a Prime Number of Elements*; [Vendramin 2015](https://doi.org/10.1016/j.jpaa.2015.10.018), *Extensions of set-theoretic solutions of the Yang–Baxter equation and a conjecture of Gateva-Ivanova*; [Cedó & Okniński 2021](https://doi.org/10.1016/j.aim.2021.107968), *Constructing finite simple solutions of the Yang-Baxter equation*


### Retraction Congruence, Simple Cycle Sets, and Explicit Models

`PaperLib.Algebra.LeftBrace.Retraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/Retraction.lean) · 59 public theorems · 11 definitions · 594 lines

This module formalizes the Etingof--Schedler--Soloviev retraction equivalence relation and retracted quotient cycle sets (`YangBaxter.CycleSet.retractSetoid`, `YangBaxter.CycleSet.Ret`), permutation groups and indecomposable and simple cycle sets (`YangBaxter.CycleSet.permGroup`, `YangBaxter.CycleSet.IsIndecomposable`, `YangBaxter.CycleSet.IsSimple`), the congruence characterization of simplicity (`YangBaxter.CycleSet.isSimple_iff_congruence`), cyclic shift cycle sets on $\mathbb{Z}/n\mathbb{Z}$ (`YangBaxter.CycleSet.zmod`), Rump's four-element non-simple indecomposable cycle set and its explicit retraction onto $\mathbb{Z}/2\mathbb{Z}$ (`YangBaxter.CycleSet.rumpFour`, `YangBaxter.CycleSet.retRumpFourEquivZModTwo`), and nontrivial separation witnesses.

**Main declarations**

- `YangBaxter.CycleSet.retractSetoid`, `YangBaxter.CycleSet.Ret`, `YangBaxter.CycleSet.retMk`, `YangBaxter.CycleSet.retHom`: the Etingof--Schedler--Soloviev retraction congruence, quotient cycle set $\mathrm{Ret}(X)$, canonical projection, and retraction epimorphism.
- `YangBaxter.CycleSet.instIsCongruenceRetractOfNondegenerate`, `YangBaxter.CycleSet.instIsCongruenceRetractOfFinite`, `YangBaxter.CycleSet.instCycleSetRet`, `YangBaxter.CycleSet.instIsNondegenerateRet`: unified congruence, quotient cycle set, and non-degeneracy instances on $\mathrm{Ret}(X)$.
- `YangBaxter.CycleSet.permGroup`, `YangBaxter.CycleSet.IsIndecomposable`, `YangBaxter.CycleSet.IsSimple`, `YangBaxter.CycleSet.isSimple_iff_congruence`, `YangBaxter.CycleSet.isSimple_of_natCard_eq_two`: permutation group $\mathcal{G}(X)$, indecomposability, simplicity, congruence criterion, and simplicity of two-element cycle sets.
- `YangBaxter.CycleSet.zmod`, `YangBaxter.CycleSet.rumpFour`, `YangBaxter.CycleSet.retRumpFourEquivZModTwo`: cyclic shift cycle sets on `ZMod n`, Rump's four-element cycle set on `Fin 4`, and the isomorphism $\mathrm{Ret}(\mathrm{Fin}\,4) \simeq \mathrm{ZMod}\,2$.
- `YangBaxter.CycleSet.exists_nontrivial_isIndecomposable`, `YangBaxter.CycleSet.exists_nontrivial_not_isIndecomposable`, `YangBaxter.CycleSet.exists_nontrivial_isSimple`, `YangBaxter.CycleSet.exists_nontrivial_not_isSimple`: nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Compatibility of cycle-set and Yang-Baxter retractions, congruence characterization of simplicity, and explicit verification of Rump's four-element indecomposable non-simple retractable witness. (10 declarations; Vendramin 2015)

**Sources**: [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Vendramin 2015](https://doi.org/10.1016/j.jpaa.2015.10.018), *Extensions of set-theoretic solutions of the Yang–Baxter equation and a conjecture of Gateva-Ivanova*; [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*


### Underlying Left Brace of an Involutive Non-Degenerate Yang--Baxter Solution

`PaperLib.Algebra.LeftBrace.StructureBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/StructureBrace.lean) · 17 public theorems · 4 definitions · 415 lines

This module formalizes Rump's underlying left brace $B(X, r)$ attached to an arbitrary-cardinality involutive non-degenerate set-theoretic solution $(X, r)$ of the Yang--Baxter (braid) equation, proving Rump's converse theorem (`YangBaxter.InvolutiveNondegenerateYBESolution.exists_underlying_leftBrace` and `YangBaxter.IsInvolutiveYBESolution.exists_underlying_leftBrace`): every involutive non-degenerate solution $(X, r)$ injects into a left brace $(B, +, \cdot)$ generated both additively and multiplicatively by $X$ whose canonical Yang--Baxter solution restricts to $r$ on $X \times X$.

**Main declarations**

- `YangBaxter.StructureBrace`, `YangBaxter.StructureBrace.ext`, `YangBaxter.StructureBrace.toGroupEquiv`, `YangBaxter.StructureBrace.instGroup`, `YangBaxter.StructureBrace.instAddCommGroup`, `YangBaxter.StructureBrace.cocycleAddEquiv`, `YangBaxter.StructureBrace.cocycleAddEquiv_apply`, `YangBaxter.StructureBrace.toGroup_one`, `YangBaxter.StructureBrace.toGroup_mul`, `YangBaxter.StructureBrace.toGroup_inv`: underlying left brace carrier transporting `FreeAbelianGroup X` along `OreStructureGroup.cocycleEquiv`.
- `YangBaxter.StructureBrace.instLeftBrace`, `YangBaxter.StructureBrace.of`, `YangBaxter.StructureBrace.toGroup_of`, `YangBaxter.StructureBrace.of_injective`, `YangBaxter.StructureBrace.cocycleAddEquiv_lambda`, `YangBaxter.StructureBrace.lambda_of`, `YangBaxter.StructureBrace.toYBE_of`, `YangBaxter.StructureBrace.toBraidSolution_of`, `YangBaxter.StructureBrace.addSubgroup_closure_range_of`, `YangBaxter.StructureBrace.subgroup_closure_range_of`: `LeftBrace` instance, compatibility of `YangBaxter.CycleSet.toYBE` and `SkewLeftBrace.toBraidSolution` with $r$, and additive and multiplicative generation by $X$.
- `YangBaxter.InvolutiveNondegenerateYBESolution.exists_underlying_leftBrace`, `YangBaxter.IsInvolutiveYBESolution.exists_underlying_leftBrace`: Rump's converse theorem for arbitrary involutive non-degenerate set-theoretic Yang--Baxter solutions.
- `YangBaxter.StructureBrace.trivial_swap_witness`, `YangBaxter.StructureBrace.zmod4_nontrivial_nonSwap_witness`: concrete trivial and nontrivial non-swap witnesses.

**Literature-linked results**

- *theorem, close match* — Injective embedding of (X, r) into its underlying left brace B(X, r), restriction of the canonical brace solution to r, additive and multiplicative generation, and Rump's existence theorem. (10 declarations; Rump 2006)

**Sources**: [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó, Jespers & del Río 2009](https://doi.org/10.1090/s0002-9947-09-04927-7), *Involutive Yang-Baxter groups*


### Structure Monoid and Structure Group 1-Cocycles, Left Brace Realization, and Garside Structure

`PaperLib.Algebra.LeftBrace.StructureCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/StructureCocycle.lean) · 110 public theorems · 29 definitions · 1,391 lines

This module develops the Etingof--Schedler--Soloviev and Chouraqui--Dehornoy divisibility, Gaussian, 1-cocycle, left brace, and Garside theory of $M(X, r)$ and $G(X, r)$ for an arbitrary involutive non-degenerate Yang--Baxter solution $(X, r)$, under standard Lean axioms.

**Main declarations**

- `YangBaxter.InvolutiveNondegenerateYBESolution.swapConj`, `structureMonoidOpEquiv`: opposite solution $r' = \tau \circ r \circ \tau$ and $M(X, r)^{\mathrm{op}} \simeq^* M(X, r')$.
- `YangBaxter.InvolutiveNondegenerateYBESolution.lambdaMonoidHom`, `lambdaGroupHom`, `piM`, `theta`, `piMEquiv`, `piMRight`, `piMRightEquiv`: bijective monoid 1-cocycles $M(X, r) \simeq (X \to_0 \mathbb{N})$ characterizing left and right divisibility.
- `YangBaxter.InvolutiveNondegenerateYBESolution.structureMonoid_isGaussianMonoid`, `structureGroup_isGroupOfFractions`, `structureGroup_isGaussianGroup`, `piG`, `piGEquiv`: Gaussianity, Ore group-of-fractions embedding, and bijective 1-cocycle $\pi_G : G(X, r) \simeq \mathbb{Z}^{(X)}$.
- `LeftBrace.StructureBrace`, `solEquivRange`, `YangBaxter.CycleSet.isNondegenerate_ret_of_isNondegenerate`: left brace realization and non-degeneracy of $\mathrm{Ret}(X)$.
- `YangBaxter.InvolutiveNondegenerateYBESolution.garsideDelta`, `structureMonoid_isGarsideMonoid`, `structureGroup_isGarsideGroup`: finite-set Garside structure.

**Literature-linked results**

- *theorem, close match* — Involution of the opposite solution, anti-isomorphism M(X, r)^op ≃ M(X, r'), compatibility of monoid and group lambda homomorphisms, and preservation of non-degeneracy under retraction. (6 declarations; Dehornoy 2015)

**Sources**: [Chouraqui 2010](https://doi.org/10.1080/00927870903386502), *Garside Groups and Yang–Baxter Equation*; [Dehornoy 2015](https://doi.org/10.1016/j.aim.2015.05.008), *Set-theoretic solutions of the Yang–Baxter equation, RC-calculus, and Garside germs*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*


### Structure Monoids, Structure Groups, and the Left Brace Cycle-Set Double

`PaperLib.Algebra.LeftBrace.StructureGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/StructureGroup.lean) · 77 public theorems · 30 definitions · 1,072 lines

This module develops the monoid and group presentations attached to a set-theoretic map $r : X \times X \to X \times X$ (in particular, a set-theoretic solution of the Yang--Baxter equation) together with the Etingof--Schedler--Soloviev / Ced\'o--Jespers--Okni\'nski cycle-set double construction realizing any left brace $G$ as both the retraction and the permutation group of a non-degenerate cycle set on $G \times G$.

**Main declarations**

- `YangBaxter.IsSquareFree`, `YangBaxter.IsTrivialSolution`, `YangBaxter.isTrivialSolution_iff_eq_swap`: square-freeness and triviality predicates for maps $r : X \times X \to X \times X$.
- `YangBaxter.InvolutiveNondegenerateYBESolution.rightPerm_eq_leftPerm_symm_leftPerm`, `YangBaxter.InvolutiveNondegenerateYBESolution.leftPerm_mul_leftPerm`, `YangBaxter.InvolutiveNondegenerateYBESolution.rightPerm_mul_rightPerm`: permutation-product identities for involutive non-degenerate solutions.
- `YangBaxter.CycleSetEquiv.toSolEquiv`: induced Yang--Baxter solution isomorphism from a cycle set equivalence.
- `YangBaxter.ybeMonoidRel`, `YangBaxter.StructureMonoid`, `YangBaxter.StructureMonoid.equivPresentedMonoid`, `YangBaxter.StructureMonoid.of`, `YangBaxter.StructureMonoid.lift`, `YangBaxter.StructureMonoid.ext`, `YangBaxter.StructureMonoid.of_mul_of_eq`, `YangBaxter.StructureMonoid.inductionOn`, `YangBaxter.StructureMonoid.length`, `YangBaxter.StructureMonoid.hasNoNontrivialUnit`, `YangBaxter.StructureMonoid.of_injective`, `YangBaxter.StructureMonoid.isGeneratingFamily_of`: the structure monoid $M(X, r)$, its length grading, absence of nontrivial units, and injective generating family.
- `YangBaxter.ybeGroupRel`, `YangBaxter.StructureGroup`, `YangBaxter.StructureGroup.equivPresentedGroup`, `YangBaxter.StructureGroup.of`, `YangBaxter.StructureGroup.toGroup`, `YangBaxter.StructureGroup.ext`, `YangBaxter.StructureGroup.of_mul_of_eq`, `YangBaxter.StructureGroup.ofMonoidHom`, `YangBaxter.StructureGroup.envelopingGroupEquiv`: the structure group $G(X, r)$ and its canonical isomorphism with the universal enveloping group of $M(X, r)$.
- `LeftBrace.mul_sub`, `LeftBrace.structureGroupEval`, `LeftBrace.structureGroup_of_injective`: brace subtraction distributivity and the canonical evaluation homomorphism out of the structure group of a left brace.
- `LeftBrace.sqDoubleSigma`, `LeftBrace.sqDoubleCycleSet`, `LeftBrace.isNondegenerate_sqDoubleCycleSet`, `LeftBrace.sqDoubleNondegenerateCycleSet`, `LeftBrace.sqDoubleYBESolution`, `LeftBrace.sqDoubleRetEquiv`, `LeftBrace.sqDoubleRetSolEquiv`, `LeftBrace.sqDoublePermGroupMulEquiv`: the non-degenerate cycle set on $G \times G$ whose retraction is isomorphic to $G$ (both as a cycle set and as a Yang--Baxter solution) and whose permutation group is isomorphic to $(G, \cdot)$.
- `ZMod4LeftBrace.sqDoubleYBESolution_not_isSquareFree`, `ZMod4LeftBrace.sqDoubleYBESolution_not_isTrivialSolution`, `ZMod4LeftBrace.structureMonoid_of_mk1_mul_self`, `ZMod4LeftBrace.structureGroup_of_mk1_ne_mk3`: concrete examples on `ZMod4LeftBrace`.

**Literature-linked results**

- *theorem, close match* — Basic properties of presented structure monoids and groups, absence of nontrivial units in M(X, r), injectivity of generators, and the cycle-set double realization on G × G. (12 declarations; Cedó 2018)

**Sources**: [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Cedó 2018](https://doi.org/10.4399/97888255161422), *Left Braces: Solutions of the Yang-Baxter Equation*; [Rump 2015](https://doi.org/10.1285/i15900932v34n1p115), *The brace of a classical group*


### Structure Monoid of an Involutive Non-Degenerate Yang--Baxter Solution

`PaperLib.Algebra.LeftBrace.StructureMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/StructureMonoid.lean) · 23 public theorems · 14 definitions · 773 lines

This module formalizes Rump's structure monoid $M(X, r)$ associated to an arbitrary-cardinality involutive non-degenerate set-theoretic solution $(X, r)$ of the Yang--Baxter (braid) equation, together with its left permutation action $\Lambda : M(X, r) \to \mathrm{Sym}(X)$, the two explicit combinatorial bijections $u, w : M(X, r) \simeq \mathrm{Multiset}(X)$, left and right cancellation, and the explicit right Ore common-multiple property.

**Main declarations**

- `YangBaxter.BraidedStructureMonoid.BraidStep`, `YangBaxter.BraidedStructureMonoid.braidSetoid`, `YangBaxter.BraidedStructureMonoid.leftPermList`, `YangBaxter.BraidedStructureMonoid.uList`, `YangBaxter.BraidedStructureMonoid.uListInv`, `YangBaxter.BraidedStructureMonoid.sigmaPermList`, `YangBaxter.BraidedStructureMonoid.wRev`, `YangBaxter.BraidedStructureMonoid.wRevInv`: combinatorial braid step relation, setoid, and word normal-form maps on $X^*$.
- `YangBaxter.BraidedStructureMonoid`, `YangBaxter.BraidedStructureMonoid.instMonoid`, `YangBaxter.BraidedStructureMonoid.of`, `YangBaxter.BraidedStructureMonoid.of_mul_of_braid`, `YangBaxter.BraidedStructureMonoid.induction_on`: braided structure monoid $M(X, r)$ as the quotient of lists over $X$ by the braid relations $x \cdot y = (r(x, y))_1 \cdot (r(x, y))_2$, with generator embedding and structural induction.
- `YangBaxter.BraidedStructureMonoid.leftAction`, `YangBaxter.BraidedStructureMonoid.leftAction_of`: left permutation action homomorphism $\Lambda : M(X, r) \to \mathrm{Sym}(X)$.
- `YangBaxter.BraidedStructureMonoid.uEquiv`, `YangBaxter.BraidedStructureMonoid.uEquiv_one`, `YangBaxter.BraidedStructureMonoid.uEquiv_of`, `YangBaxter.BraidedStructureMonoid.uEquiv_mul`: first combinatorial bijection $u : M(X, r) \simeq \mathrm{Multiset}(X)$.
- `YangBaxter.BraidedStructureMonoid.wEquiv`, `YangBaxter.BraidedStructureMonoid.wEquiv_one`, `YangBaxter.BraidedStructureMonoid.wEquiv_of`, `YangBaxter.BraidedStructureMonoid.wEquiv_mul`: second combinatorial bijection $w : M(X, r) \simeq \mathrm{Multiset}(X)$.
- `YangBaxter.BraidedStructureMonoid.mul_left_cancel`, `YangBaxter.BraidedStructureMonoid.mul_right_cancel`, `YangBaxter.BraidedStructureMonoid.exists_common_right_mul`: two-sided cancellation and explicit right Ore common multiples in $M(X, r)$.

**Literature-linked results**

- *theorem, close match* — Multiset normal-form bijections, left and right cancellation, and the right Ore common-multiple property for the braided structure monoid M(X, r). (9 declarations; Jespers & Okniński 2007)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Gateva-Ivanova & Majid 2008](https://doi.org/10.1016/j.jalgebra.2007.10.035), *Matched pairs approach to set theoretic solutions of the Yang–Baxter equation*


### Set-Theoretic Solutions of the Yang--Baxter Equation

`PaperLib.Algebra.LeftBrace.YangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeftBrace/YangBaxter.lean) · 33 public theorems · 8 definitions · 316 lines

This module formalizes set-theoretic solutions of the quantum Yang--Baxter equation on Cartesian squares $X \times X$, including the triple-action maps $r_{12} = r \times \mathrm{id}_X$ and $r_{23} = \mathrm{id}_X \times r$, the left and right component maps $\lambda_x$ and $\rho_y$, non-degenerate and involutive set-theoretic solutions, the Etingof--Schedler--Soloviev Yang--Baxter retraction equivalence relation $\sim_r$, the coordinate twist solution $\mathrm{swap}$, and explicit non-tautology and nontrivial separation witnesses.

**Main declarations**

- `YangBaxter.map12`, `YangBaxter.map23`, `YangBaxter.ybeLeft`, `YangBaxter.ybeRight`: triple action maps on $X \times X \times X$ and left and right component maps of $r : X \times X \to X \times X$.
- `YangBaxter.IsYBESolution`, `YangBaxter.IsNondegenerateYBESolution`, `YangBaxter.IsInvolutiveYBESolution`: set-theoretic, non-degenerate, and involutive Yang--Baxter solution predicates.
- `YangBaxter.ybeRetractSetoid`: the Etingof--Schedler--Soloviev retract equivalence relation $x \sim_r y \iff \lambda_x = \lambda_y$.
- `YangBaxter.isYBESolution_swap`, `YangBaxter.isInvolutiveYBESolution_swap`, `YangBaxter.isNondegenerateYBESolution_swap`: the coordinate twist solution `Prod.swap`.
- `YangBaxter.exists_nontrivial_isYBESolution`, `YangBaxter.exists_nontrivial_not_isYBESolution`, `YangBaxter.exists_nontrivial_isInvolutiveYBESolution`, `YangBaxter.exists_nontrivial_not_isInvolutiveYBESolution`, `YangBaxter.exists_nontrivial_isNondegenerateYBESolution`, `YangBaxter.exists_nontrivial_not_isNondegenerateYBESolution`: positive and negative witnesses on nontrivial carriers.

**Literature-linked results**

- *theorem, close match* — Componentwise Yang-Baxter equations, bijectivity of involutive solutions, coordinate-swap model, and nontrivial positive and negative separation witnesses. (9 declarations; Etingof, Schedler & Soloviev 1999)

**Sources**: [Drinfeld 1992](https://doi.org/10.1007/bfb0101175), *On some unsolved problems in quantum group theory*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*


