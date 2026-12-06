# Effective Algebra

Area `PaperLib.Computability.EffectiveAlgebra` of DeepMind's PaperLib: 17 modules, 916 public theorems, 206 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 106 | Computable Algebraic Structures, Automatic Field Inversion, and Non-Auto-Stability |
| `Congruence` | 120 | Effective Congruences, Computably Enumerable Closure, and Mal'cev Quotient Realization |
| `Conjugacy` | 72 | Recursively Presented Groups, Conjugacy Problems, Frattini Embeddings, and Boone--Higman |
| `HereditarilyFinite/Basic` | 101 | Hereditarily Finite Sets over a First-Order Structure: Carrier, Language, and $\Sigma$-Hierarchy |
| `HereditarilyFinite/Definability` | 76 | $\Sigma$-Definability in Hereditarily Finite Superstructures $\mathbb{HF}(M)$ |
| `Linear/Dependence` | 36 | Computable Linear Dependence, Span Decidability, and Computable Bases |
| `Linear/MetakidesNerode` | 10 | Polynomial Space Dependence Algorithm and the Metakides--Nerode Counterexample |
| `Linear/RationalKernel` | 34 | Computable Rational Matrix Kernels and Orthogonal Projection Bases |
| `Linear/RationalQuotient` | 11 | Computable Rational Matrix Inversion, Orthogonal Quotients, and Characteristic Polynomials |
| `Linear/Steinitz` | 10 | Effective Steinitz Basis Theorem and Coordinate-Reduction Converse |
| `Miller` | 20 | Miller's Finitely Presented Residually Finite Group with Unsolvable Conjugacy Problem |
| `MvPolynomial` | 77 | Effective Finitely Supported Maps, Multivariate Polynomial Rings, and Arity-Indexed Encodings |
| `Polynomial/Basic` | 72 | Effective Polynomial Rings, Encoding, Arithmetic, and Euclidean Division |
| `Polynomial/Multivariate` | 23 | Effective Multivariate Polynomial Rings over Finite Variable Sets |
| `Polynomial/Splitting` | 26 | Rational Root Decidability and Rabin's Splitting Algorithm |
| `Presentation` | 67 | Effective Free Groups, Group Presentations, and the Word Problem |
| `ResiduallyFinite` | 55 | Effectively Residually Finite Groups and Residual Finiteness of Semidirect Products |

### Computable Algebraic Structures, Automatic Field Inversion, and Non-Auto-Stability

`PaperLib.Computability.EffectiveAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Basic.lean) · 106 public theorems · 19 definitions · 1,284 lines

Hierarchy of computable algebraic structures on `Primcodable` carriers, permanence under derived operations, computable equivalences, and direct products, canonical models (`ℕ`, `ℤ`, `ℚ`, `ZMod n`, `FreeMonoid α`), the Fröhlich--Shepherdson--Rabin automatic inversion theorem for computable division rings, and the Mal'cev--Rabin non-auto-stability construction on `CommRing ℤ`.

**Main declarations**

- Classes: `IsComputableMul`, `IsComputableAdd`, `IsComputableMonoid`, `IsComputableAddMonoid`, `IsComputableGroup`, `IsComputableAddGroup`, `IsComputableSemiring`, `IsComputableRing`, `IsComputableSMul`, `IsComputableModule`, `computablePred_eq`, `Computable.computablePred_eq`.
- List & predicate combinators: `Computable.list_foldr`, `ComputablePred.forall_mem_list`, `ComputablePred.exists_mem_list` (with `Computable.list_map` re-exported from `ComputableAnalysis.EffectiveEncoding`).
- Derived operations: `computable₂_mul`, `computable₂_add`, `computable_inv`, `computable_neg`, `computable₂_smul`, `computable₂_npow`, `computable₂_nsmul`, `computable_list_prod`, `computable_list_sum`, `computable₂_div`, `computable₂_zpow`, `computable₂_conj`, `computable₂_commutator`, `computable₂_sub`, `computable₂_zsmul`, `computable_natCast`, `computable_intCast`, and `Computable.*` composition lemmas.
- Permanence & models: `Equiv.computable_symm_of_computable`, `Equiv.computable_iff_computable`, `MulEquiv.isComputableMul`, `AddEquiv.isComputableAdd`, `MulEquiv.isComputableMonoid`, `AddEquiv.isComputableAddMonoid`, `MulEquiv.isComputableGroup`, `AddEquiv.isComputableAddGroup`, `RingEquiv.isComputableSemiring`, `RingEquiv.isComputableRing`, `LinearEquiv.isComputableModule`, `FreeMonoid.equivList`, and instances on `M × N`, `ℕ`, `ℤ`, `ℚ`, `ZMod n`, `FreeMonoid α`.
- Automatic inversion & non-auto-stability: `rePred_isUnit`, `computable_inv_of_divisionRing`, `computable₂_div_of_divisionRing`, `computable₂_zpow_of_divisionRing`, `malcevRabinPerm`, `malcevRabinCommRing`, `malcevRabinRingEquiv`, `malcevRabin_add_three_mul_succ_one`, `isComputableAdd_malcevRabinCommRing_iff`, `isComputableRing_malcevRabinCommRing_iff`, `exists_commRing_int_ringEquiv_not_isComputableAdd`, `exists_commRing_int_isComputableRing`, `exists_addGroup_int_addEquiv_not_isComputableAddGroup`, `exists_group_multiplicative_int_mulEquiv_not_isComputableGroup`, `exists_semiring_int_ringEquiv_not_isComputableSemiring`, `exists_module_nat_int_linearEquiv_not_isComputableModule`.

**Literature-linked results**

- *theorem, close match* — Computable isomorphism transport and canonical computable presentations of ℤ, ℚ, ℤ/nℤ, and free monoids. (8 declarations; Rabin 1960; Fröhlich & Shepherdson 1956)
- *theorem, exact match* — Automatic computability of inverses and division in computable division rings and groups via unbounded search for x * y = 1 (Rabin 1960; Fröhlich-Shepherdson 1956). (6 declarations; Rabin 1960; Fröhlich & Shepherdson 1956)
- *theorem, close match* — Transport of the standard ring structure on ℤ along a non-computable involution encoding a non-computable set, witnessing non-computable algebraic copies isomorphic to ℤ. (9 declarations; Rabin 1960; Ash & Knight 2000)

**Sources**: [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Effective Congruences, Computably Enumerable Closure, and Mal'cev Quotient Realization

`PaperLib.Computability.EffectiveAlgebra.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Congruence.lean) · 120 public theorems · 22 definitions · 1,251 lines

Coset congruence complexity on computable algebraic structures, computably enumerable closure under algebraic generation, homomorphism kernel/image complexity, computable sections of surjective maps, Mal'cev's effective quotient realization and first isomorphism theorems, and converse decidability obstructions with nontrivial separation witnesses.

**Main declarations**

- Coset congruences: `IsComputableModule.isComputableAddGroup`, `Subgroup.computablePred_inv_mul_mem_iff`, `Subgroup.rePred_inv_mul_mem_iff`, `Subgroup.computablePred_leftRel_iff`, `Subgroup.rePred_leftRel_iff`, `AddSubgroup.computablePred_sub_mem_iff`, `AddSubgroup.rePred_sub_mem_iff`, `AddSubgroup.computablePred_leftRel_iff`, `AddSubgroup.rePred_leftRel_iff`, `Ideal.computablePred_sub_mem_iff`, `Ideal.rePred_sub_mem_iff`, `TwoSidedIdeal.computablePred_sub_mem_iff`, `TwoSidedIdeal.rePred_sub_mem_iff`, `TwoSidedIdeal.computablePred_ringCon_iff`, `TwoSidedIdeal.rePred_ringCon_iff`, `Submodule.computablePred_sub_mem_iff`, `Submodule.rePred_sub_mem_iff`, `Submodule.computablePred_quotientRel_iff`, `Submodule.rePred_quotientRel_iff`.
- C.e. generation, kernels/images, and sections: `Submonoid.rePred_closure`, `AddSubmonoid.rePred_closure`, `Subgroup.rePred_closure`, `AddSubgroup.rePred_closure`, `Subgroup.rePred_normalClosure`, `Submodule.rePred_span`, `Ideal.rePred_span`, `TwoSidedIdeal.rePred_span` (`_of_finite`), `MonoidHom.computablePred_mem_ker`, `MonoidHom.rePred_mem_range`, `AddMonoidHom.computablePred_mem_ker`, `AddMonoidHom.rePred_mem_range`, `RingHom.computablePred_mem_ker`, `RingHom.rePred_mem_range`, `RingHom.rePred_mem_rangeS`, `LinearMap.computablePred_mem_ker`, `LinearMap.rePred_mem_range`, `Computable.surjectiveSection`, `Computable.exists_computable_rightInverse_of_surjective`.
- Mal'cev quotients, first isomorphism theorems, and obstructions: `Setoid.malcevTransversal`, `Setoid.malcevSection`, `Setoid.malcevSection_eq_iff`, `Setoid.malcevDenumerable`, `Setoid.malcevPrimcodable`, `Setoid.computable_malcevSection`, `Setoid.computable_mk_malcevPrimcodable`, `Subgroup.malcevSection`, `AddSubgroup.malcevSection`, `Submodule.malcevSection`, `Ideal.malcevSection`, `Subgroup.isComputableGroup_quotient`, `AddSubgroup.isComputableAddGroup_quotient`, `Ideal.isComputableRing_quotient`, `Submodule.isComputableAddGroup_quotient`, `Submodule.isComputableModule_quotient`, `QuotientGroup.computable_quotientKerEquivOfSurjective`, `QuotientAddGroup.computable_quotientKerEquivOfSurjective`, `RingHom.computable_quotientKerEquivOfSurjective`, `LinearMap.computable_quotKerEquivOfSurjective`, `computablePred_of_computable_quotient_factor`, `Setoid.computablePred_iff_exists_primcodable_computable_mk`, `Subgroup.computablePred_iff_exists_primcodable_computable_mk`, `AddSubgroup.computablePred_iff_exists_primcodable_computable_mk`, `Ideal.computablePred_iff_exists_primcodable_computable_mk`, `Submodule.computablePred_iff_exists_primcodable_computable_mk`, `exists_ideal_int_finite_nontrivial_isComputableRing_quotient`, `exists_submodule_int_prod_infinite_denumerable_isComputableModule_quotient`, `exists_setoid_int_rePred_not_computablePred`, `exists_submodule_int_rat_rePred_span_not_computablePred`.

**Literature-linked results**

- *theorem, close match* — Effective enumeration of substructures generated by c.e. sets (submonoids, subgroups, normal closures, ideals, submodules) and complexity of kernels and ranges of computable homomorphisms. (12 declarations; Rabin 1960; Downey & Remmel 1998)
- *theorem, exact match* — Rabin-Mal'cev quotient realization theorem: a quotient of a computable group, ring, or module admits a computable presentation with computable projection iff the congruence (normal subgroup, two-sided ideal, or submodule) is decidable. (8 declarations; Rabin 1960; Ash & Knight 2000)
- *theorem, close match* — Effective First Isomorphism Theorems: surjective computable homomorphisms induce computable isomorphisms from the Mal'cev quotient by the kernel. (4 declarations; Rabin 1960)
- *theorem, narrower than source* — Witnesses separating c.e. congruences from decidable ones, including a c.e. ℤ-submodule of ℚ whose quotient admits no computable projection. (4 declarations; Rabin 1960; Downey & Remmel 1998)

**Sources**: [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Downey & Remmel 1998](https://doi.org/10.1016/s0049-237x(98)80048-7), *Chapter 15 Computable algebras and closure systems: Coding properties*


### Recursively Presented Groups, Conjugacy Problems, Frattini Embeddings, and Boone--Higman

`PaperLib.Computability.EffectiveAlgebra.Conjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Conjugacy.lean) · 72 public theorems · 8 definitions · 860 lines

Flags: states conjecture(s)

Intrinsic presentation-independent theory of recursively presented groups, solvable word and conjugacy problems on finitely generated groups, Frattini (conjugacy-separating) embeddings, Kuznetsov's theorem for finitely presented simple groups, and the canonical open Boone--Higman Conjecture predicates.

**Main declarations**

- Generating-set invariance (`FreeGroup`): `FreeGroup.exists_computable_monoidHom_comp_eq`, `FreeGroup.computablePred_comp_of_surjective`, `FreeGroup.rePred_comp_of_surjective`, `FreeGroup.computablePred_comp_iff_of_surjective`, `FreeGroup.rePred_comp_iff_of_surjective`, `FreeGroup.computablePred_prod_comp_of_surjective`, `FreeGroup.rePred_prod_comp_of_surjective`, `FreeGroup.computablePred_prod_comp_iff_of_surjective`, `FreeGroup.rePred_prod_comp_iff_of_surjective`.
- Recursively presented groups: `Group.IsRecursivelyPresented` (`_def`, `_iff`, `.fg`, `.of_injective`), `MulEquiv.isRecursivelyPresented_iff`, `Group.IsFinitelyPresented.isRecursivelyPresented`, `Group.isRecursivelyPresented_iff_rePred_ker`, `Group.isRecursivelyPresented_presentedGroup_of_rePred`.
- Solvable word problem: `Group.HasSolvableWordProblem` (`_def`, `_iff`, `.fg`, `.isRecursivelyPresented`, `.of_injective`, `.subgroup`), `Group.hasSolvableWordProblem_iff_of_surjective`, `Group.hasSolvableWordProblem_iff_computablePred_eq_of_surjective`, `Group.hasSolvableWordProblem_presentedGroup_iff`, `MulEquiv.hasSolvableWordProblem_iff`, `Group.hasSolvableWordProblem_of_isComputableGroup`, `Group.hasSolvableWordProblem_iff_exists_isComputableGroup_mulEquiv`, `Group.hasSolvableWordProblem_of_finite`.
- Solvable conjugacy problem and Frattini embeddings: `PresentedGroup.HasSolvableConjugacyProblem` (`_def`, `_iff`, `.hasSolvableWordProblem`), `PresentedGroup.rePred_isConj_mk`, `PresentedGroup.rePred_isConj_mk_of_finite`, `Group.HasSolvableConjugacyProblem` (`_def`, `_iff`, `.hasSolvableWordProblem`, `.fg`, `.isRecursivelyPresented`), `Group.hasSolvableConjugacyProblem_iff_of_surjective`, `Group.hasSolvableConjugacyProblem_presentedGroup_iff`, `MulEquiv.hasSolvableConjugacyProblem_iff`, `Group.hasSolvableConjugacyProblem_iff_hasSolvableWordProblem`, `Group.hasSolvableConjugacyProblem_of_finite`, `Group.IsFrattiniEmbedding` (`_def`, `_iff`, `.injective`, `.isConj_iff`, `.mk'`, `.id`, `.comp`, `.hasSolvableConjugacyProblem`), `MulEquiv.isFrattiniEmbedding`.
- Kuznetsov's theorem and the Boone--Higman Conjecture: `Group.IsFinitelyPresented.hasSolvableWordProblem_of_isSimpleGroup`, `Group.hasSolvableWordProblem_of_injective_isSimpleGroup`, `Group.BooneHigmanConjectureFor` (`_def`, `_iff`, `_iff_imp`, `.mono`, `.exists_fp_simple_embedding`), `Group.BooneHigmanConjecture` (`_def`, `_iff`, `_iff_imp`, `.booneHigmanConjectureFor`, `.exists_fp_simple_embedding`, `_iff_univ`).
- Witnesses and benchmarks: `Group.hasSolvableWordProblem_multiplicative_int`, `Group.hasSolvableConjugacyProblem_multiplicative_int`, `Group.nontrivial_and_hasSolvableConjugacyProblem_multiplicative_int`, `Group.not_hasSolvableWordProblem_freeGroup_nat`, `Group.exists_injective_not_isFrattiniEmbedding`.

**Literature-linked results**

- *theorem, exact match* — Generating-set invariance of recursive presentability, word problem, and conjugacy problem; Rabin's equivalence between solvable word problem and computable group copy for f.g. groups; and c.e.-ness of conjugacy in recursively presented groups. (6 declarations; Lyndon & Schupp 1977; Miller 1992; Rabin 1960)
- *theorem, exact match* — Inheritance of solvable conjugacy problem by finitely generated subgroups along Frattini embeddings, with a non-Frattini injective counterexample. (2 declarations; Sacerdote 1977; Miller 1992)
- *theorem, exact match* — Kuznetsov's theorem (1958): every finitely presented simple group — and hence every finitely generated subgroup thereof — has solvable word problem. (2 declarations; Miller 1992; Lyndon & Schupp 1977; Scott 1984)
- *conjecture, exact match* — The open Boone-Higman Conjecture (1974): a finitely generated group has solvable word problem iff it embeds into a finitely presented simple group. (3 declarations; Boone & Higman 1974; Miller 1992)
- *conjecture, close match* — Class-restricted formulation of the Boone-Higman Conjecture for a group property P. (2 declarations; Boone & Higman 1974; Miller 1992)

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Miller 1992](https://doi.org/10.1007/978-1-4613-9730-4_1), *Decision Problems for Groups — Survey and Reflections*; [Boone & Higman 1974](https://doi.org/10.1017/s1446788700019108), *An algebraic characterization of groups with soluble word problem*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [Sacerdote 1977](https://doi.org/10.1016/0021-8693(77)90281-2), *The Boone-Higman theorem and the conjugacy problem*; [Collins 1969](https://doi.org/10.1007/bf02392008), *Recursively enumerable degrees and the conjugacy problem*; [Scott 1984](https://doi.org/10.1016/0021-8693(84)90174-1), *A finitely presented simple group with unsolvable conjugacy problem*


### Hereditarily Finite Sets over a First-Order Structure: Carrier, Language, and $\Sigma$-Hierarchy

`PaperLib.Computability.EffectiveAlgebra.HereditarilyFinite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/HereditarilyFinite/Basic.lean) · 101 public theorems · 34 definitions · 1,485 lines

Flags: 1 formalization caveat

This module builds the foundational theory of the hereditarily finite superstructure $\mathbb{HF}(M)$ over an arbitrary first-order structure `(L : Language) (M : Type u) [L.Structure M]` under standard Lean axioms: pre-trees and the extensional quotient `HFSet M`, the superstructure language `Language.hf L` and its canonical structure on `HFSet M`, and the syntactic hierarchy of $\Delta_0$- and $\Sigma$-formulas with realization and closure laws.

**Main definitions**

- `PaperLib.FirstOrder.HFTree`, `PaperLib.FirstOrder.HFTree.size`, `PaperLib.FirstOrder.HFTree.Equiv`, `PaperLib.FirstOrder.HFTree.setoid`, `PaperLib.FirstOrder.HFTree.Mem`: pre-trees over a urelement carrier, structural size, extensional equivalence, and pre-tree membership.
- `PaperLib.FirstOrder.HFSet`, `PaperLib.FirstOrder.HFSet.mk`, `PaperLib.FirstOrder.HFSet.atom`, `PaperLib.FirstOrder.HFSet.isAtom`, `PaperLib.FirstOrder.HFSet.isSet`, `PaperLib.FirstOrder.HFSet.empty`, `PaperLib.FirstOrder.HFSet.insert`, `PaperLib.FirstOrder.HFSet.singleton`, `PaperLib.FirstOrder.HFSet.mem`, `PaperLib.FirstOrder.HFSet.memFinset`, `PaperLib.FirstOrder.HFSet.upair`, `PaperLib.FirstOrder.HFSet.pair`, `PaperLib.FirstOrder.HFSet.ofList`, `PaperLib.FirstOrder.HFSet.nat`, `PaperLib.FirstOrder.HFSet.isNat`: the superstructure $\mathbb{HF}(M)$, set operations, Kuratowski pairing, list coding, and von Neumann ordinals.
- `PaperLib.FirstOrder.HFFunc`, `PaperLib.FirstOrder.HFRel`, `PaperLib.FirstOrder.Language.hf`, `PaperLib.FirstOrder.Language.hf.toHF`, `PaperLib.FirstOrder.HFSet.instStructureHF`: superstructure language and canonical structure on $\mathbb{HF}(M)$.
- `PaperLib.FirstOrder.Language.BoundedFormula.hfAllMem`, `PaperLib.FirstOrder.Language.BoundedFormula.hfExMem`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFDelta0`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFSigma`: bounded quantifiers and syntactic $\Delta_0$- and $\Sigma$-formulas.

**Main results**

- `PaperLib.FirstOrder.HFSet.ext`, `PaperLib.FirstOrder.HFSet.mem_memFinset`, `PaperLib.FirstOrder.HFSet.wf_mem`, `PaperLib.FirstOrder.HFSet.mem_induction`: set extensionality, finiteness of member sets, and well-foundedness of membership.
- `PaperLib.FirstOrder.HFSet.pair_inj`, `PaperLib.FirstOrder.HFSet.ofList_inj`, `PaperLib.FirstOrder.HFSet.nat_mem_nat_iff`, `PaperLib.FirstOrder.HFSet.nat_inj`: injectivity of coding constructors and order correspondence for finite ordinals.
- `PaperLib.FirstOrder.HFSet.funMap_liftFunc_atom`, `PaperLib.FirstOrder.HFSet.funMap_liftFunc_of_not_isAtom`, `PaperLib.FirstOrder.HFSet.relMap_liftRel_atom`, `PaperLib.FirstOrder.HFSet.realize_onTerm_atom`: symbol and term evaluation on $\mathbb{HF}(M)$.
- `PaperLib.FirstOrder.Language.BoundedFormula.realize_hfAllMem`, `PaperLib.FirstOrder.Language.BoundedFormula.realize_hfExMem`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFDelta0.relabel`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFSigma.relabel`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFDelta0.substBound`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFSigma.substBound`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFDelta0.subst`, `PaperLib.FirstOrder.Language.BoundedFormula.IsHFSigma.subst`: realization and syntactic closure of the $\Delta_0$/$\Sigma$ hierarchy.

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Paulson 2014](https://doi.org/10.1017/s1755020314000112), *A MACHINE-ASSISTED PROOF OF GÖDEL’S INCOMPLETENESS THEOREMS FOR THE THEORY OF HEREDITARILY FINITE SETS*; [Świerczkowski 2003](https://doi.org/10.4064/dm422-0-1), *Finite sets and Gödel's incompleteness theorems*


### $\Sigma$-Definability in Hereditarily Finite Superstructures $\mathbb{HF}(M)$

`PaperLib.Computability.EffectiveAlgebra.HereditarilyFinite.Definability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/HereditarilyFinite/Definability.lean) · 76 public theorems · 9 definitions · 1,490 lines

Flags: 2 formalization caveats

This module develops semantic $\Sigma$-definability over $\mathbb{HF}(M)$ under standard Lean axioms for an arbitrary first-order structure `(L : Language) (M : Type u) [L.Structure M]`, building on `PaperLib.Computability.EffectiveAlgebra.HereditarilyFinite.Basic`:

1. **$\Sigma$-predicates and $\Sigma$-partial functions**: `PaperLib.FirstOrder.Language.IsHFSigmaPred`, `PaperLib.FirstOrder.Language.IsHFSigmaFun`, `PaperLib.FirstOrder.Language.IsHFSigmaTotalFun`, and `PaperLib.FirstOrder.Language.IsHFDelta0Pred` on `HFSet M`, together with parameter-set monotonicity and base-structure definability lemmas.
2. **Closure laws for $\Sigma$-predicates and $\Sigma$-functions**: closure under conjunction, disjunction, bounded universal and existential quantification over `HFSet` sets, unbounded existential projection, preimage along $\Sigma$-functions, composition of $\Sigma$-functions, guarded conditional branching, and graph-to-function extraction.
3. **$\Sigma$-closure of set-theoretic constructors on `HFSet M`**: $\Sigma$-definability of `∅`, `insert`, singleton `{·}`, unordered pair `upair`, Kuratowski pair `pair`, projections `hfFst` and `hfSnd`, and the $\Delta_0$-definability of von Neumann finite ordinals `isNat`.
4. **$\Delta_0$ vs $\Sigma$ separation witness**: an explicit finite-structure separation theorem showing that unbounded existential $\Sigma$-predicates strictly extend $\Delta_0$-predicates (`PaperLib.FirstOrder.Language.exists_isHFSigmaPred_not_isHFDelta0Pred`).

**Main definitions**

- `PaperLib.FirstOrder.Language.IsHFDelta0Pred`, `PaperLib.FirstOrder.Language.IsHFSigmaPred`, `PaperLib.FirstOrder.Language.IsHFSigmaFun`, `PaperLib.FirstOrder.Language.IsHFSigmaTotalFun`, `PaperLib.FirstOrder.Language.partOfFunctionalGraph`, `PaperLib.FirstOrder.Language.hfFst`, `PaperLib.FirstOrder.Language.hfSnd`

**Main results**

- `PaperLib.FirstOrder.Language.IsHFSigmaPred.and`, `PaperLib.FirstOrder.Language.IsHFSigmaPred.or`, `PaperLib.FirstOrder.Language.IsHFSigmaPred.ex`, `PaperLib.FirstOrder.Language.IsHFSigmaPred.bdAllMem`, `PaperLib.FirstOrder.Language.IsHFSigmaPred.bdExMem`, `PaperLib.FirstOrder.Language.IsHFSigmaPred.preimage_of_isHFSigmaFun`
- `PaperLib.FirstOrder.Language.IsHFSigmaFun.comp`, `PaperLib.FirstOrder.Language.IsHFSigmaFun.ite`, `PaperLib.FirstOrder.Language.isHFSigmaFun_partOfFunctionalGraph`
- `PaperLib.FirstOrder.Language.isHFSigmaFun_insert`, `PaperLib.FirstOrder.Language.isHFSigmaFun_pair`, `PaperLib.FirstOrder.Language.isHFSigmaFun_hfFst`, `PaperLib.FirstOrder.Language.isHFSigmaFun_hfSnd`, `PaperLib.FirstOrder.Language.isHFDelta0Pred_isNat`, `PaperLib.FirstOrder.Language.exists_isHFSigmaPred_not_isHFDelta0Pred`

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*


### Computable Linear Dependence, Span Decidability, and Computable Bases

`PaperLib.Computability.EffectiveAlgebra.Linear.Dependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Linear/Dependence.lean) · 36 public theorems · 6 definitions · 546 lines

Algorithmic linear dependence and finite-span decidability over computable rings and division rings, greedy linearly independent sublist extraction, the Fröhlich--Shepherdson--Metakides--Nerode span-dependence equivalence, and computable linear bases.

**Main declarations**

- Ring bridges: `IsComputableSemiring.isComputableRing`, `IsComputableModule.isComputableRing`.
- Finite-list independence & greedy sublists: `List.IsLinearIndependent`, `List.IsLinearDependent`, `List.isLinearIndependent_def`, `List.isLinearDependent_def`, `List.not_isLinearDependent_iff`, `List.isLinearIndependent_nil`, `List.not_isLinearDependent_nil`, `List.IsLinearIndependent.sublist`, `List.isLinearIndependent_map_of_injective`, `List.isLinearIndependent_map_equiv`, `List.isLinearDependent_map_equiv`, `List.mem_span_setOf_mem_iff_exists_list`, `List.isLinearIndependent_iff_forall_list`, `List.isLinearDependent_iff_exists_list`, `List.IsLinearIndependent.nodup`, `List.isLinearIndependent_singleton`, `List.isLinearDependent_singleton`, `List.isLinearDependent_cons_iff`, `List.isLinearIndependent_cons_iff`, `List.independentSublist`, `List.independentSublist_def`, `List.independentSublist_nil`, `List.independentSublist_cons`, `List.sublist_independentSublist`, `List.isLinearIndependent_independentSublist`, `List.span_independentSublist`.
- Dependence algorithms & computable bases: `Module.HasDependenceAlgorithm`, `Module.hasDependenceAlgorithm_iff`, `Module.computablePred_isLinearDependent`, `Module.computablePred_isLinearIndependent`, `LinearEquiv.hasDependenceAlgorithm`, `LinearEquiv.hasDependenceAlgorithm_iff`, `Module.rePred_isLinearDependent`, `Module.hasDependenceAlgorithm_iff_rePred_isLinearIndependent`, `List.computable_independentSublist`, `Module.hasDependenceAlgorithm_iff_computablePred_mem_span`, `Module.IsComputableBasis`, `Module.isComputableBasis_iff`, `Module.IsComputableBasis.basis`, `Module.isComputableBasis_iff_forall_nodup_list`.

**Literature-linked results**

- *theorem, exact match* — Finite linear dependence is c.e.; a dependence algorithm exists iff linear independence is c.e., iff membership in finite spans is uniformly decidable; greedy extraction of a spanning independent sublist is computable. (4 declarations; Metakides & Nerode 1977; Downey, Hirschfeldt, Kach et al. 2007)

**Sources**: [Metakides & Nerode 1977](https://doi.org/10.1016/0003-4843(77)90015-8), *Recursively enumerable vector spaces*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Downey & Remmel 1998](https://doi.org/10.1016/s0049-237x(98)80048-7), *Chapter 15 Computable algebras and closure systems: Coding properties*; [Harrison-Trainor, Melnikov & Montalbán 2015](https://doi.org/10.1016/j.jalgebra.2015.06.004), *Independence in computable algebra*; [Downey, Hirschfeldt, Kach et al. 2007](https://doi.org/10.1016/j.jalgebra.2006.08.040), *Subspaces of computable vector spaces*


### Polynomial Space Dependence Algorithm and the Metakides--Nerode Counterexample

`PaperLib.Computability.EffectiveAlgebra.Linear.MetakidesNerode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Linear/MetakidesNerode.lean) · 10 public theorems · 4 definitions · 608 lines

Effective linear dependence in univariate polynomial spaces `D[X]` over computable division rings, the Metakides--Nerode Mal'cev quotient `ℚ[X] ⧸ W_g` whose finite linear dependence problem is many-one equivalent to `Set.range g`, and the resulting infinite-dimensional `Denumerable` computable `ℚ`-vector space without a dependence algorithm or computable basis.

**Main definitions**

- `PaperLib.Polynomial.instHasDependenceAlgorithm`: dependence algorithm on the univariate polynomial space `D[X]` over any computable division ring `D`.
- `PaperLib.Polynomial.metakidesNerodeSubspace`: the `ℚ`-subspace `W_g ≤ ℚ[X]` spanned by `{X^(4 g(k)) - (k + 1) X^(4 g(k) + 2) | k : ℕ}`.
- `PaperLib.Polynomial.MetakidesNerodeSpace`: the quotient `ℚ`-vector space `V_g = ℚ[X] ⧸ metakidesNerodeSubspace g`.
- `PaperLib.Polynomial.metakidesNerodeDenumerable`: canonical Mal'cev `Denumerable` encoding of `MetakidesNerodeSpace g` for injective computable `g : ℕ → ℕ`.

**Main results**

- `PaperLib.Polynomial.computablePred_mem_metakidesNerodeSubspace`: for injective computable `g : ℕ → ℕ`, membership in `metakidesNerodeSubspace g` is computable.
- `PaperLib.Polynomial.linearIndependent_odd_powers_metakidesNerodeSpace`, `PaperLib.Polynomial.not_finite_metakidesNerodeSpace`, `PaperLib.Polynomial.infinite_metakidesNerodeSpace`: infinite dimensionality and cardinality of `MetakidesNerodeSpace g`.
- `PaperLib.Polynomial.isComputableModule_metakidesNerodeSpace`, `PaperLib.Polynomial.computable_mkQ_metakidesNerodeSpace`: computable `ℚ`-vector space structure and computable quotient projection on `MetakidesNerodeSpace g`.
- `PaperLib.Polynomial.isLinearDependent_pair_metakidesNerodeSpace_iff`: two-vector linear dependence reduction `[mkQ (X^(4n)), mkQ (X^(4n + 2))]` iff `n ∈ Set.range g`.
- `PaperLib.Polynomial.hasDependenceAlgorithm_metakidesNerodeSpace_iff`: `MetakidesNerodeSpace g` has a `ℚ`-dependence algorithm iff `Set.range g` is computable.
- `PaperLib.Polynomial.exists_denumerable_computable_vectorSpace_not_hasDependenceAlgorithm`: existence of an infinite-dimensional `Denumerable` computable `ℚ`-vector space with neither a dependence algorithm nor a computable basis.

**Literature-linked results**

- *theorem, exact match* — Canonical computable vector space D[X] over a computable division ring D admits a dependence algorithm. (1 declaration; Metakides & Nerode 1977; Fröhlich & Shepherdson 1956)
- *theorem, exact match* — Metakides-Nerode counterexample: existence of a denumerable computable vector space with no dependence algorithm (hence no computable basis). (4 declarations; Metakides & Nerode 1977; Shore 1978)

**Sources**: [Metakides & Nerode 1977](https://doi.org/10.1016/0003-4843(77)90015-8), *Recursively enumerable vector spaces*; [Shore 1978](https://doi.org/10.2307/2271945), *Controlling the dependence degree of a recursively enumerable vector space*; [Kalantari & Retzlaff 1977](https://doi.org/10.2307/2271869), *Maximal vector spaces under automorphisms of the lattice of recursively enumerable vector spaces*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*


### Computable Rational Matrix Kernels and Orthogonal Projection Bases

`PaperLib.Computability.EffectiveAlgebra.Linear.RationalKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Linear/RationalKernel.lean) · 34 public theorems · 18 definitions · 944 lines

Flags: 2 formalization caveats

Uniformly computable rational linear algebra for list-encoded vectors `List ℚ` and matrices `List (List ℚ)` under standard Lean axioms: list encodings and rational-to-real bridges, decidable matrix-equation certificates for rational matrix kernels, computable kernel certificate search and kernel basis extraction via `Nat.find`, and dot-product orthogonal complement helpers (reusing `PaperLib.Matrix.dotOrthogonal` from `PaperLib.LinearAlgebra.Charpoly.OrthogonalInvariant`).

**Main declarations**

- Encodings & real base-change: `Matrix.vecOfList`, `Matrix.listOfVec`, `Matrix.matOfLists`, `Matrix.listsOfMat`, `Matrix.ratToRealVec`, `Matrix.ratToRealVec_mulVec`.
- Rational kernel certificates & basis algorithm: `Matrix.IsRatKernelCert`, `Matrix.isRatKernelCert_def`, `Matrix.isRatKernelCert_iff`, `Matrix.isRatKernelCert_spec`, `Matrix.exists_isRatKernelCert`, `Matrix.computablePred_isRatKernelCert`, `Matrix.computeRatKernelCert`, `Matrix.computeRatKernelCert_spec`, `Matrix.computable_computeRatKernelCert`, `Matrix.computeRatKernelBasis`, `Matrix.computable_computeRatKernelBasis`, `Matrix.length_computeRatKernelBasis`, `Matrix.mem_length_computeRatKernelBasis`, `Matrix.linearIndependent_computeRatKernelBasis`, `Matrix.span_computeRatKernelBasis`, `Matrix.span_image_computeRatKernelBasis`, `Matrix.mulVec_computeRatKernelBasis`.
- Orthogonal complement helpers & row-span duality: `Matrix.dotOrthogonal_eq_ker_rows`, `Matrix.dotOrthogonal_inf_eq_bot`, `Matrix.dotOrthogonal_isCompl`, `Matrix.isUnit_mul_transpose_of_linearIndependent_rows`, `Matrix.span_rows_orthogonal`.

**Literature-linked results**

- *theorem, exact match* — Certified computable extraction of a linearly independent rational basis for the kernel of any m × n matrix over ℚ. (9 declarations; von zur Gathen & Gerhard 2013; Fröhlich & Shepherdson 1956)
- *theorem, close match* — Orthogonal complement decomposition over ℚ and invertibility of Gram matrices P Pᵀ for linearly independent rational rows. (3 declarations; von zur Gathen & Gerhard 2013)

**Sources**: [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*; [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*


### Computable Rational Matrix Inversion, Orthogonal Quotients, and Characteristic Polynomials

`PaperLib.Computability.EffectiveAlgebra.Linear.RationalQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Linear/RationalQuotient.lean) · 11 public theorems · 24 definitions · 985 lines

Flags: 2 formalization caveats

Computable rational linear algebra building on list encodings, kernel certificates, and orthogonal complement projections from `PaperLib.Computability.EffectiveAlgebra.Linear.RationalKernel` under standard Lean axioms: computable rational matrix inversion (matching Mathlib's totalized inverse), computable induced quotient matrix actions on `ℚ^d / W` together with rational and real base-change specifications, computable characteristic polynomials via recursive Laplace cofactor expansion, and concrete low-dimensional witnesses.

**Main declarations**

- Computable rational matrix inversion: `Matrix.computeRatMatInv`, `Matrix.computable_computeRatMatInv`, `Matrix.matOfLists_computeRatMatInv`, `Matrix.mul_matOfLists_computeRatMatInv`.
- Induced orthogonal quotient actions: `Matrix.computeQuotientAction`, `Matrix.computable_computeQuotientAction`, `Matrix.computeQuotientAction_spec`, `Matrix.computeQuotientAction_real_spec`.
- Computable characteristic polynomials: `Matrix.computeCharpolyRat`, `Matrix.computable_computeCharpolyRat`, `Matrix.length_computeCharpolyRat`, `Matrix.getD_computeCharpolyRat_eq_coeff`.
- Concrete low-dimensional witnesses: `Matrix.concrete_rat_kernel_witness`, `Matrix.concrete_quotient_action_witness`.

**Literature-linked results**

- *theorem, exact match* — Total computable matrix inversion over ℚ agreeing unconditionally with Mathlib's totalized Matrix.inv. (4 declarations; von zur Gathen & Gerhard 2013; Fröhlich & Shepherdson 1956)
- *theorem, close match* — Computable induced action matrix on the orthogonal complement of a rational invariant subspace via Gram inversion, compatible with extension of scalars to ℝ. (4 declarations; von zur Gathen & Gerhard 2013)
- *theorem, exact match* — Computable rational characteristic polynomial det(X I - A) via Laplace cofactor expansion. (3 declarations; von zur Gathen & Gerhard 2013)

**Sources**: [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*


### Effective Steinitz Basis Theorem and Coordinate-Reduction Converse

`PaperLib.Computability.EffectiveAlgebra.Linear.Steinitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Linear/Steinitz.lean) · 10 public theorems · 5 definitions · 482 lines

Finite-matrix right-inverse characterization of linear independence over division rings, the effective Steinitz greedy basis construction on `Denumerable` computable left vector spaces, the converse coordinate-reduction theorem from a computable basis to a dependence algorithm, and the resulting equivalence `Module.hasDependenceAlgorithm_iff_exists_isComputableBasis`.

**Main declarations**

- Effective Steinitz basis: `Module.steinitzStage`, `Module.steinitzStage_def`, `Module.steinitzStage_zero`, `Module.steinitzStage_succ`, `Module.computable_steinitzStage`, `Module.steinitzBasis`, `Module.steinitzBasis_def`, `Module.mem_steinitzBasis_iff`, `Module.isComputableBasis_steinitzBasis`, `Module.exists_isComputableBasis`.
- Converse reduction & equivalence: `Module.IsComputableBasis.hasDependenceAlgorithm`, `Module.hasDependenceAlgorithm_iff_exists_isComputableBasis`.

**Literature-linked results**

- *theorem, exact match* — Effective Steinitz basis theorem and coordinate-reduction converse (Metakides-Nerode 1977): existence of a computable basis is equivalent to having a dependence algorithm. (5 declarations; Metakides & Nerode 1977; Ash & Knight 2000; Downey, Hirschfeldt, Kach et al. 2007)

**Sources**: [Metakides & Nerode 1977](https://doi.org/10.1016/0003-4843(77)90015-8), *Recursively enumerable vector spaces*; [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Harrison-Trainor, Melnikov & Montalbán 2015](https://doi.org/10.1016/j.jalgebra.2015.06.004), *Independence in computable algebra*; [Downey, Hirschfeldt, Kach et al. 2007](https://doi.org/10.1016/j.jalgebra.2006.08.040), *Subspaces of computable vector spaces*


### Miller's Finitely Presented Residually Finite Group with Unsolvable Conjugacy Problem

`PaperLib.Computability.EffectiveAlgebra.Miller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Miller.lean) · 20 public theorems · 8 definitions · 609 lines

This module constructs **Miller's group** `Group.MillerGroup m k R₀` attached to any finite presentation `⟨Fin m | Set.range R₀⟩` (`R₀ : Fin k → FreeGroup (Fin m)`), establishes its effective residual finiteness and conjugacy reduction, and deduces Miller's theorem unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main definitions**

- `Group.millerD`: distinguished generator `d = FreeGroup.of (Sum.inr ())` in the normal factor.
- `Group.millerGenAut`, `Group.millerRelAut`, `Group.millerAct`: generator conjugation automorphisms, relator automorphisms, and the resulting semidirect action.
- `Group.MillerGroup`: Miller's split-extension group `FreeGroup (Fin m ⊕ Unit) ⋊[millerAct m k R₀] FreeGroup (Fin m ⊕ Fin k)`.
- `Group.instNontrivialMillerGroup`, `Group.instResiduallyFiniteMillerGroup`: nontriviality and residual finiteness instances for `Group.MillerGroup m k R₀`.
- `Group.millerGroupEmptyMulEquiv`: canonical isomorphism `Group.MillerGroup 0 0 Fin.elim0 ≃* Multiplicative ℤ` on the empty presentation.

**Main results**

- `Group.isEFRFPlus_millerGroup`, `Group.isRecursivelyPresented_millerGroup`, `Group.hasSolvableWordProblem_millerGroup`: effective residual finiteness, recursive presentability, and solvable word problem for every Miller group.
- `Group.isConj_millerD_iff`: Miller's conjugacy reduction lemma equating conjugacy of `inl (millerD m)` and `inl (millerD m * FreeGroup.map Sum.inl w)` with `PresentedGroup.mk R w = 1`.
- `Group.not_hasSolvableConjugacyProblem_millerGroup`: unsolvability of the conjugacy problem when `PresentedGroup R` has unsolvable word problem.
- `Group.exists_isFinitelyPresented_isEFRFPlus_solvableWP_unsolvableCP`, `Group.exists_isFinitelyPresented_residuallyFinite_solvableWP_unsolvableCP`: Miller's theorem in `Group.IsEFRFPlus` and residually finite forms.
- `Group.hasSolvableConjugacyProblem_millerGroup_empty`: solvability of the conjugacy problem on the empty presentation `⟨∅ | ∅⟩`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Effective Finitely Supported Maps, Multivariate Polynomial Rings, and Arity-Indexed Encodings

`PaperLib.Computability.EffectiveAlgebra.MvPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/MvPolynomial.lean) · 77 public theorems · 13 definitions · 1,311 lines

Normalized association-list encoding of finitely supported functions `α →₀ M` (ordered by strictly increasing `Encodable.encode` keys with nonzero values, requiring no `[DecidableEq]` or `[LinearOrder]`), effective operations on `Finsupp` and `MvPolynomial σ R`, and uniform `Primcodable` encodings on arity-indexed polynomial families. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Finsupp.ofList`, `Finsupp.normalizeList`, `Finsupp.IsNormalizedList`, `Finsupp.toNormalizedList`, `Finsupp.equivNormalizedList`, `Finsupp.instPrimcodable`: left-biased association-list evaluation, canonical strictly increasing nonzero-value normalization, and the induced `Primcodable (α →₀ M)` instance.
- `MvPolynomial.equivFinsupp`, `MvPolynomial.instPrimcodable`: canonical `Primcodable` encoding on `MvPolynomial σ R` transported from `(σ →₀ ℕ) →₀ R`.
- `MvPolynomial.finSumNatEmbed`, `MvPolynomial.IsArityVarsBounded`, `MvPolynomial.equivSigmaFin`, `MvPolynomial.equivSigmaFinGe`, `MvPolynomial.equivSigmaFinSumGe`, `MvPolynomial.instPrimcodableSigmaFin`, `MvPolynomial.instPrimcodableSigmaFinGe`, `MvPolynomial.instPrimcodableSigmaFinSumGe`: bounded-variable embedding into `ℕ × MvPolynomial ℕ R` and scoped `Primcodable` encodings for arity-indexed sigma families.

**Main results**

- `Finsupp.ofList_apply_eq_find?`, `Finsupp.normalizeList_eq_self_iff`, `Finsupp.normalizeList_idem`, `Finsupp.ofList_normalizeList`, `Finsupp.ofList_toNormalizedList`, `Finsupp.toNormalizedList_ofList`, `Finsupp.sum_eq_list_sum_toNormalizedList`, `Finsupp.prod_eq_list_prod_toNormalizedList`: correctness, idempotence, uniqueness, and sum/product serialization for normalized association lists.
- `Finsupp.primrec_normalizeList`, `Finsupp.primrecPred_isNormalizedList`, `Finsupp.primrec_toNormalizedList`, `Finsupp.primrec_ofList`, `Finsupp.primrec₂_apply`, `Finsupp.primrec₂_single`, `Finsupp.primrec_foldr_toNormalizedList`, `Finsupp.computable_foldr_toNormalizedList`, `Finsupp.computable_sum`, `Finsupp.computable_prod`, `Finsupp.instIsComputableAddMonoid`, `Finsupp.instIsComputableAddGroup`: primitive recursive and computable operations on `α →₀ M`.
- `MvPolynomial.primrec₂_coeff`, `MvPolynomial.primrec₂_monomial`, `MvPolynomial.primrec_C`, `MvPolynomial.primrec_X`, `MvPolynomial.primrec_totalDegree`, `MvPolynomial.computable_map`, `MvPolynomial.primrec_rename_of_injective`, `MvPolynomial.instIsComputableAddMonoid`, `MvPolynomial.instIsComputableSemiring`, `MvPolynomial.computable_rename`, `MvPolynomial.computable₂_pderiv`, `MvPolynomial.computable_pderiv`, `MvPolynomial.instIsComputableAddGroup`, `MvPolynomial.instIsComputableRing`, `MvPolynomial.computable_eval₂`, `MvPolynomial.computable₂_eval`, `MvPolynomial.computable₂_eval_sum`: primitive recursive and computable ring, derivative, renaming, coefficient-map, and evaluation operations on `MvPolynomial σ R`.
- `MvPolynomial.primrecPred_isArityVarsBounded`, `MvPolynomial.primrec_sigmaFin_mk`, `MvPolynomial.computable_sigmaFin_mk`, `MvPolynomial.primrec_sigmaFinGe_mk`, `MvPolynomial.computable_sigmaFinGe_mk`, `MvPolynomial.primrec_sigmaFinSumGe_mk`, `MvPolynomial.computable_sigmaFinSumGe_mk`: primitive recursiveness and computability of the arity-indexed fiber embeddings.
- `MvPolynomial.isComputableRing_mvPolynomial_fin2_int`, `MvPolynomial.encode_mvPolynomial_fin2_int_ne`: concrete non-vacuity witnesses on `MvPolynomial (Fin 2) ℤ`.

**Literature-linked results**

- *theorem, exact match* — Computable ring structure and primitive-recursive/computable operations (coefficients, total degree, evaluation, renaming, partial derivatives) on MvPolynomial σ R. (10 declarations; Rabin 1960; von zur Gathen & Gerhard 2013)

**Sources**: [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Effective Polynomial Rings, Encoding, Arithmetic, and Euclidean Division

`PaperLib.Computability.EffectiveAlgebra.Polynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Polynomial/Basic.lean) · 72 public theorems · 6 definitions · 834 lines

Flags: 1 formalization caveat

Canonical trailing-zero-free list encoding of univariate polynomial rings `R[X]`, primitive recursive coefficient/monomial/degree/leading-coefficient operations, computable semiring, ring, module, coefficient-mapping, evaluation, composition, formal differentiation, and field-coefficient Euclidean division and normalized monic greatest common divisors.

**Main declarations**

- `WithBot.equivOption`, `WithBot.instPrimcodable`, `WithBot.primrec_coe`, `Polynomial.stripTrailingZeros`, `Polynomial.ofList`, `Polynomial.toNormalizedList`, `Polynomial.equivNormalizedList`, `Polynomial.instPrimcodable`, `Polynomial.encode_eq_encode_toNormalizedList`: canonical trailing-zero-free list encoding of `R[X]` and `WithBot`.
- `Polynomial.primrec_stripTrailingZeros`, `Polynomial.primrec_toNormalizedList`, `Polynomial.primrec_ofList`, `Polynomial.primrec₂_coeff`, `Polynomial.primrec_C`, `Polynomial.primrec₂_monomial`, `Polynomial.primrec_degree`, `Polynomial.primrec_natDegree`, `Polynomial.primrec_leadingCoeff`: primitive recursiveness of structural polynomial maps.
- `Polynomial.computable_map`, `Polynomial.instIsComputableSemiring`, `Polynomial.instIsComputableSMul`, `Polynomial.instIsComputableModule`, `Polynomial.instIsComputableAddGroup`, `Polynomial.instIsComputableRing`, `Polynomial.computable₂_eval`, `Polynomial.computable₂_comp`, `Polynomial.computable_derivative`: effective arithmetic, homomorphism pushforward, evaluation, composition, and differentiation.
- `Polynomial.computable₂_div_and_mod`, `Polynomial.computable₂_div`, `Polynomial.computable₂_mod`, `Polynomial.computablePred_dvd`, `Polynomial.monicGcd`, `Polynomial.computable₂_monicGcd`: computable Euclidean quotient, remainder, divisibility, and normalized monic greatest common divisor over computable fields.

**Literature-linked results**

- *theorem, exact match* — Effective evaluation, composition, formal differentiation, Euclidean division with remainder, and divisibility decision procedure in K[X] over a computable field K. (7 declarations; Fröhlich & Shepherdson 1956; von zur Gathen & Gerhard 2013)
- *theorem, exact match* — Normalized monic Euclidean greatest common divisor in K[X] and its computability over computable fields. (4 declarations; Fröhlich & Shepherdson 1956; von zur Gathen & Gerhard 2013)

**Sources**: [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*; [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Effective Multivariate Polynomial Rings over Finite Variable Sets

`PaperLib.Computability.EffectiveAlgebra.Polynomial.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Polynomial/Multivariate.lean) · 23 public theorems · 0 definitions · 392 lines

Canonical recursive `Primcodable` encoding of multivariate polynomial rings `MvPolynomial (Fin n) R` by recursion on `n : ℕ`—transporting across `MvPolynomial.isEmptyRingEquiv R (Fin 0)` at `n = 0` and iterating `Polynomial.instPrimcodable` across `MvPolynomial.finSuccEquiv R n` at `n + 1`— together with primitive recursiveness of the structural equivalences and constructors `C` and `X`, computable coefficient mapping, computable semiring, module, and ring structures, computable multivariate evaluation `MvPolynomial.eval` / `eval₂` / `rename`, computable zero-testing and computably enumerable (and finite-coefficient decidable) multivariate solvability, and concrete witnesses over `ℤ` and `ZMod 2`.

**Main declarations**

- Canonical recursive encoding & structural equivalences: `MvPolynomial.instPrimcodableFin`, `MvPolynomial.encode_fin_zero`, `MvPolynomial.encode_fin_succ`, `MvPolynomial.primrec_isEmptyRingEquiv`, `MvPolynomial.computable_isEmptyRingEquiv`, `MvPolynomial.primrec_isEmptyRingEquiv_symm`, `MvPolynomial.computable_isEmptyRingEquiv_symm`, `MvPolynomial.primrec_finSuccEquiv`, `MvPolynomial.computable_finSuccEquiv`, `MvPolynomial.primrec_finSuccEquiv_symm`, `MvPolynomial.computable_finSuccEquiv_symm`.
- Primitive recursive constructors & computable pushforward: `MvPolynomial.primrec_C_fin`, `MvPolynomial.computable_C_fin`, `MvPolynomial.primrec_X_fin`, `MvPolynomial.computable_X_fin`, `MvPolynomial.computable_map_fin`.
- Computable algebraic instances: `MvPolynomial.instIsComputableSemiringFin`, `MvPolynomial.instIsComputableSMulFin`, `MvPolynomial.instIsComputableModuleFin`, `MvPolynomial.instIsComputableRingFin`.
- Evaluation, solvability predicates, & witnesses: `MvPolynomial.computable₂_eval_fin`, `MvPolynomial.computable₂_eval₂_fin`, `MvPolynomial.computable_rename_fin`, `MvPolynomial.computablePred_eval_fin_eq_zero`, `MvPolynomial.rePred_exists_eval_fin_eq_zero`, `MvPolynomial.computablePred_exists_eval_fin_eq_zero_of_finite`, `MvPolynomial.exists_isSolvable_fin_two_int`, `MvPolynomial.exists_not_isSolvable_fin_one_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Computability of multivariate polynomial evaluation, c.e.-ness of Diophantine/polynomial root existence over computable rings, and decidability over finite rings. (6 declarations; von zur Gathen & Gerhard 2013; Fröhlich & Shepherdson 1956)

**Sources**: [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*


### Rational Root Decidability and Rabin's Splitting Algorithm

`PaperLib.Computability.EffectiveAlgebra.Polynomial.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Polynomial/Splitting.lean) · 26 public theorems · 12 definitions · 618 lines

Flags: 1 formalization caveat

Gauss--Kronecker effective root-decidability theorems over finite semirings, `ℤ`, and `ℚ`, together with Rabin's splitting algorithm characterization, computable monic irreducible factorization over computable fields, finite-field instances, and positive/negative witnesses.

**Main declarations**

- `Polynomial.HasRoot`, `Polynomial.rePred_hasRoot`, `Polynomial.computablePred_hasRoot_of_finite`, `Polynomial.computablePred_hasRoot_int`, `Polynomial.computablePred_hasRoot_rat`: c.e. root existence and Gauss--Kronecker root decidability over finite semirings, `ℤ`, and `ℚ`.
- `Polynomial.HasSplittingAlgorithm`, `RingEquiv.hasSplittingAlgorithm`, `RingEquiv.hasSplittingAlgorithm_iff`, `Polynomial.computablePred_isUnit`, `Polynomial.rePred_reducible`, `Polynomial.rePred_not_irreducible`, `Polynomial.hasSplittingAlgorithm_iff_rePred_irreducible`, `Polynomial.monicIrreducibleFactors`, `Polynomial.computable_monicIrreducibleFactors`, `Polynomial.leadingCoeff_mul_prod_monicIrreducibleFactors`, `Polynomial.computablePred_hasRoot_of_hasSplittingAlgorithm`, `Polynomial.instHasSplittingAlgorithmOfFinite`, `Polynomial.exists_hasRoot_and_hasSplittingAlgorithm_witnesses`, `Polynomial.exists_field_not_hasSplittingAlgorithm`: Rabin's splitting criterion, computable monic irreducible factorization, root decidability, finite-field instances, and witnesses.

**Literature-linked results**

- *theorem, exact match* — Effective root existence: c.e. over general computable rings, decidable over finite semirings, ℤ, and ℚ via Gauss's rational root test. (5 declarations; von zur Gathen & Gerhard 2013; Lenstra, Lenstra & Lovász 1982)
- *theorem, exact match* — Equivalence between having a splitting algorithm, c.e. irreducibility, and computable complete factorization into monic irreducibles in K[X], plus splitting algorithms for finite fields. (6 declarations; Fröhlich & Shepherdson 1955; Fröhlich & Shepherdson 1956; Rabin 1960; Cantor & Zassenhaus 1981)
- *theorem, exact match* — Fröhlich-Shepherdson theorem (1956): existence of a computable field with no splitting algorithm. (1 declaration; Fröhlich & Shepherdson 1956; Rabin 1960)

**Sources**: [Fröhlich & Shepherdson 1955](https://doi.org/10.1007/bf01180640), *On the factorisation of polynomials in a finite number of steps*; [Fröhlich & Shepherdson 1956](https://doi.org/10.1098/rsta.1956.0003), *Effective procedures in field theory*; [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Lenstra, Lenstra & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*; [Cantor & Zassenhaus 1981](https://doi.org/10.1090/s0025-5718-1981-0606517-5), *A New Algorithm for Factoring Polynomials Over Finite Fields*


### Effective Free Groups, Group Presentations, and the Word Problem

`PaperLib.Computability.EffectiveAlgebra.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/Presentation.lean) · 67 public theorems · 8 definitions · 936 lines

Canonical reduced-word effective encoding of free groups `FreeGroup α`, effective universal property of `FreeGroup.lift`, the McKinsey--Rabin--Mal'cev four-way characterization of solvable word problems on `PresentedGroup rels`, one-one degree realization via generator relators on `FreeGroup ℕ`, and existence of computably enumerable group presentations whose word problems are $\Sigma^0_1$ one-one complete or strictly intermediate (unsolvable yet not many-one complete).

**Main declarations**

- Effective free groups: `FreeGroup.primReduce`, `FreeGroup.primToWord`, `FreeGroup.equivReducedWords`, `FreeGroup.primrec_primReduce`, `FreeGroup.primrecPred_isReduced_presentation`, `FreeGroup.instPrimcodable`, `FreeGroup.primrec_primToWord`, `FreeGroup.primrec_toWord`, `FreeGroup.primrec_mk`, `FreeGroup.primrec_of`, `FreeGroup.primrec_invRev_presentation`, `FreeGroup.primrec₂_mul`, `FreeGroup.primrec_inv`, `FreeGroup.instIsComputableGroup`, `FreeGroup.computable_lift`, `FreeGroup.computable_lift_iff`, `FreeGroup.computable_map`.
- Word problem & McKinsey--Rabin--Mal'cev characterization: `PresentedGroup.HasSolvableWordProblem`, `PresentedGroup.hasSolvableWordProblem_iff`, `PresentedGroup.hasSolvableWordProblem_iff_computablePred_normalClosure`, `PresentedGroup.rePred_mk_eq_one`, `PresentedGroup.rePred_mk_eq_one_of_finite`, `PresentedGroup.rePred_mk_eq_mk`, `PresentedGroup.computablePred_mk_eq_mk_iff`, `PresentedGroup.hasSolvableWordProblem_of_computable_factor`, `PresentedGroup.tfae_hasSolvableWordProblem`, `PresentedGroup.hasSolvableWordProblem_iff_exists_isComputableGroup_mulEquiv`, `PresentedGroup.hasSolvableWordProblem_iff_exists_primcodable_factor`.
- Degree realization, complete & intermediate word problems: `PresentedGroup.natGenRelators`, `PresentedGroup.mk_natGenRelators_of_eq_one_iff`, `PresentedGroup.oneOneReducible_natGenRelators`, `PresentedGroup.rePred_mk_natGenRelators_eq_one_iff`, `PresentedGroup.hasSolvableWordProblem_natGenRelators_iff`, `PresentedGroup.isOneOneComplete_mk_natGenRelators_diagonalHaltingSet`, `PresentedGroup.exists_rePred_isOneOneComplete_wordProblem`, `PresentedGroup.exists_rePred_unsolvable_not_isManyOneComplete_wordProblem`, `PresentedGroup.exists_finite_nontrivial_hasSolvableWordProblem`.

**Literature-linked results**

- *theorem, exact match* — Primitive-recursive free reduction, canonical reduced-word Primcodable encoding, computable group structure on FreeGroup α, and effective universal property. (6 declarations; Lyndon & Schupp 1977; Holt, Rees & Röver 2017)
- *theorem, exact match* — Equivalent characterizations of the word problem for a group presentation: decidability of normal closure of relators, decidability of word equality, computable quotient projection, and isomorphism with a computable group. (5 declarations; Rabin 1960; Lyndon & Schupp 1977; Miller 1992)
- *theorem, close match* — Countably generated presentations with c.e. relator sets realizing 1-complete and unsolvable non-m-complete word problems. (5 declarations; Boone 1959; Miller 1992; Post 1944)

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Rabin 1960](https://doi.org/10.1090/s0002-9947-1960-0113807-4), *Computable Algebra, General Theory and Theory of Computable Fields*; [Boone 1959](https://doi.org/10.2307/1970103), *The Word Problem*; [Miller 1992](https://doi.org/10.1007/978-1-4613-9730-4_1), *Decision Problems for Groups — Survey and Reflections*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*


### Effectively Residually Finite Groups and Residual Finiteness of Semidirect Products

`PaperLib.Computability.EffectiveAlgebra.ResiduallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/EffectiveAlgebra/ResiduallyFinite.lean) · 55 public theorems · 10 definitions · 1,106 lines

Flags: 2 formalization caveats

Effective residual finiteness (`Group.IsEFRF`) and effective residual finiteness with co-semi-decidable word problem (`Group.IsEFRFPlus`) in the finite-permutation output format `Equiv.Perm (Fin k)` (`List ℕ` value tables), generating-set and isomorphism invariance, decidability of the word problem and computable separating-homomorphism witnesses for recursively presented `IsEFRFPlus` groups, the criterion that finitely presented residually finite groups are `IsEFRFPlus`, and residual finiteness of semidirect products `N ⋊[φ] Q` with finitely generated normal factor `N`.

**Main declarations**

- Computable permutation-list encoding (`Equiv.Perm`, `FreeGroup`): `Equiv.Perm.encodeFinList`, `Equiv.Perm.decodeFinList`, `Equiv.Perm.decodeFinList_encodeFinList`, `Equiv.Perm.decodeFinList_eq_some_iff`, `Equiv.Perm.isSome_decodeFinList_iff`, `Equiv.Perm.primrecPred_isSome_decodeFinList`, `Equiv.Perm.computablePred_isSome_decodeFinList`, `Equiv.Perm.idFinList`, `Equiv.Perm.compFinList`, `Equiv.Perm.invFinList`, `FreeGroup.evalPermList`, `FreeGroup.primrec_evalPermList`, `FreeGroup.computable_evalPermList`, `FreeGroup.evalPermList_eq_some`, `FreeGroup.evalPermList_eq_some_idFinList_iff`, `FreeGroup.evalPermList_eq_some_encode_one_iff`.
- Effective residual finiteness (`Group`, `MulEquiv`): `Group.IsPermSeparator` (`_def`, `_iff`, `.exists_monoidHom`, `.map_ne_one`), `Group.IsEFRF` (`_def`, `_iff`, `.fg`, `.residuallyFinite`), `Group.IsEFRFPlus` (`_def`, `_iff`, `.isEFRF`, `.fg`, `.residuallyFinite`), `Group.isEFRF_iff_of_surjective`, `Group.isEFRFPlus_iff_of_surjective`, `MulEquiv.isEFRF_iff`, `MulEquiv.isEFRFPlus_iff`.
- Algorithmic consequences and finite presentations (`Group`): `Group.IsEFRFPlus.rePred_ne_one`, `Group.IsEFRFPlus.exists_computable_separation_of_isRecursivelyPresented`, `Group.IsEFRFPlus.hasSolvableWordProblem_of_isRecursivelyPresented`, `Group.isEFRFPlus_of_isFinitelyPresented_of_residuallyFinite`.
- Semidirect products and concrete witnesses (`Group`): `Group.ResiduallyFinite.semidirectProduct`, `Group.isEFRFPlus_multiplicative_int`, `Group.not_isEFRF_multiplicative_rat`, `Group.not_isEFRF_freeGroup_nat`, `Group.not_isEFRFPlus_of_isRecursivelyPresented_not_hasSolvableWordProblem`, `Group.not_residuallyFinite_of_isFinitelyPresented_not_hasSolvableWordProblem`, `Group.exists_isFinitelyPresented_not_isEFRFPlus`.

**Literature-linked results**

- *theorem, exact match* — McKinsey-Dyson-Mostowski algorithm: every finitely presented residually finite group is EFRF⁺ and hence every recursively presented EFRF⁺ group has solvable word problem; contrapositive yields finitely presented non-residually-finite groups. (4 declarations; McKinsey 1943; Mostowski 1966; Miller 1992; Lyndon & Schupp 1977)
- *theorem, exact match* — Mal'cev-Baumslag theorem: a semidirect product N ⋊ Q with N finitely generated residually finite and Q residually finite is residually finite. (1 declaration; Mal′cev 1983; Baumslag 1963; Meskin 1974)

**Sources**: [McKinsey 1943](https://doi.org/10.2307/2268172), *The decision problem for some classes of sentences without quantifiers*; [Mostowski 1966](https://doi.org/10.4064/fm-59-2-123-135), *On the decidability of some problems in special classes of groups*; [Mal′cev 1983](https://doi.org/10.1090/trans2/119/08), *On homomorphisms onto finite groups*; [Baumslag 1963](https://doi.org/10.1112/jlms/s1-38.1.117), *Automorphism Groups of Residually Finite Groups*; [Miller 1992](https://doi.org/10.1007/978-1-4613-9730-4_1), *Decision Problems for Groups — Survey and Reflections*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Meskin 1974](https://doi.org/10.1090/s0002-9939-1974-0335645-5), *A Finitely Generated Residually Finite Group with an Unsolvable Word Problem*


