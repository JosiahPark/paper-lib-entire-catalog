# Weihrauch

Area `PaperLib.Computability.Weihrauch` of DeepMind's PaperLib: 9 modules, 590 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Admissibility` | 56 | Realizers, Continuous Translations, and Admissible Representations |
| `Jump` | 15 | Limit Problems, Weihrauch Jumps, and Jump-Parallelization Commutation |
| `Multifunction` | 76 | Partial Multi-Functions, Relational Operations, and Strengthening |
| `OraclePrefixHyperInterop/OraclePrefixHyperimmune` | 71 | Oracle Prefixes, Binary Prefix-Tree Compactness, and Hyperimmune-Free / Truth-Table Interop |
| `Parallelization` | 33 | Finite and Infinite Parallelization Operators on Weihrauch Degrees |
| `Problem/Basic` | 59 | Continuous Weihrauch Reducibility, Degree Posets, and Separations |
| `Problem/Defs` | 110 | Bundled Computational Problems and Standard Problem Constructors |
| `Reduction` | 32 | Realizer and Factorization Characterizations of Weihrauch Reducibility |
| `Representation` | 138 | Baire Space Encodings and Partial Representations |

### Realizers, Continuous Translations, and Admissible Representations

`PaperLib.Computability.Weihrauch.Admissibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Admissibility.lean) · 56 public theorems · 10 definitions · 655 lines

Given representations $\rho$ of $X$ and $\tau$ of $Y$, a partial multi-function $f : \subseteq X \rightrightarrows Y$ is realized by $F : \mathbb{N}^{\mathbb{N}} \to \mathbb{N}^{\mathbb{N}}$ when every $\rho$-name $u$ of $x \in \mathrm{dom}(f)$ is mapped to a $\tau$-name $F(u)$ of some $y \in f(x)$, and continuously realized when $F$ is continuous on the realizer domain $\mathrm{rdom}_{\rho}(f)$. Specializing to $\mathrm{id}_X$ induces the continuous translation preorder (`Weihrauch.Representation.Translates`) and continuous equivalence (`Weihrauch.Representation.Equiv`) on representations, under which Weihrauch jumps satisfy $\delta \le \delta'$ and commute with countable sequence representations via transposition. We then develop admissible representations (`Weihrauch.Representation.IsAdmissibleFor` and `Weihrauch.Representation.IsAdmissibleRep`), prove admissibility of the standard representations on $\mathbb{N}^{\mathbb{N}}$, $\mathbb{N}$, and $\mathrm{Bool}$, and establish the Kreitz--Weihrauch--Schr\"oder equivalence between topological continuity of single-valued maps and continuous realizability.

**Main declarations**

- `Weihrauch.Multifunction.realizerDom`, `Weihrauch.Multifunction.IsRealizer`, `Weihrauch.Multifunction.choiceRealizer`, `Weihrauch.Multifunction.IsContinuousRealizer`, `Weihrauch.Multifunction.IsContinuouslyRealizable`, `Weihrauch.Multifunction.exists_not_isRealizer_nat`: realizer domains, classical and continuous realizers, continuous realizability, and closure under `id`, `comp`, `prod`, and `Solves`.
- `Weihrauch.Representation.Translates`, `Weihrauch.Representation.Equiv`, `Weihrauch.Representation.equivSetoid`, `Weihrauch.Representation.Equiv.isContinuouslyRealizable_iff`: continuous translation preorder, continuous equivalence `Setoid`, and invariance of continuous realizability.
- `Weihrauch.Representation.translates_jump`, `Weihrauch.Representation.not_jump_natRep_translates_natRep`, `Weihrauch.Representation.equiv_jump_seqRep`: jump translation $\delta \le \delta'$, failure of $\delta_{\mathbb{N}}' \le \delta_{\mathbb{N}}$, and jump-sequence commutation $(\rho^{\mathbb{N}})' \equiv (\rho')^{\mathbb{N}}$.
- `Weihrauch.Representation.IsAdmissibleFor`, `Weihrauch.Representation.IsAdmissibleRep`, `Weihrauch.Representation.IsAdmissibleFor.equiv`, `Weihrauch.Representation.isAdmissibleFor_idBaire`, `Weihrauch.Representation.isAdmissibleFor_natRep`, `Weihrauch.Representation.isAdmissibleFor_boolRep`, `Weihrauch.Representation.not_isAdmissibleFor_jump_natRep`, `Weihrauch.Representation.not_isAdmissibleRep_jump_natRep`: admissible representations, standard instances on Baire space, `ℕ`, and `Bool`, and jump non-admissibility.
- `Weihrauch.Representation.IsAdmissibleFor.continuous_iff_isContinuouslyRealizable`, `Weihrauch.Representation.IsAdmissibleRep.continuous_iff_isContinuouslyRealizable`, `Weihrauch.Representation.not_isContinuouslyRealizable_lpoFun`: Kreitz--Weihrauch--Schr\"oder equivalence and non-realizability of `Weihrauch.lpoFun`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Kreitz & Weihrauch 1985](https://doi.org/10.1016/0304-3975(85)90208-7), *Theory of representations*; [Schröder 2002](https://doi.org/10.1016/s0304-3975(01)00109-8), *Extended admissibility*; [Brattka, Gherardi & Marcone 2011](https://doi.org/10.1016/j.apal.2011.10.006), *The Bolzano–Weierstrass Theorem is the jump of Weak Kőnig’s Lemma*


### Limit Problems, Weihrauch Jumps, and Jump-Parallelization Commutation

`PaperLib.Computability.Weihrauch.Jump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Jump.lean) · 15 public theorems · 2 definitions · 368 lines

This module establishes the core reducibility, non-realizability, monotonicity, and parallelization commutation properties of sequential limit problems (`Weihrauch.Problem.limNat`, `Weihrauch.Problem.lim`) and Weihrauch jumps (`Weihrauch.Problem.jump`, `Weihrauch.Problem.iterJump`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). We prove the strong Weihrauch chain `lpo ≤_{sW} limNat ≤_{sW} lim`, deduce that neither `limNatMulti` nor `limMulti` is continuously realizable (yielding the strict separation `idBaire <_{sW} lim`), establish jump inflation `P ≤_{sW} P.jump` (along with iterated jumps and global-continuity monotonicity `Q.jump ≤_{sW} P.jump`), and show that the Weihrauch jump commutes up to strong Weihrauch equivalence with countable parallelization: `P.infParallel.jump ≡_{sW} P.jump.infParallel`.

**Main results**

- `Weihrauch.Problem.lpo_strongWeihrauchLe_limNat`, `Weihrauch.Problem.lpo_weihrauchLe_limNat`, `Weihrauch.Problem.strongWeihrauchLe_limNat_lim`, `Weihrauch.Problem.weihrauchLe_limNat_lim`, `Weihrauch.Problem.lpo_strongWeihrauchLe_lim`: strong and ordinary Weihrauch reductions among `lpo`, `limNat`, and `lim`.
- `Weihrauch.Problem.not_isContinuouslyRealizable_limNatMulti`, `Weihrauch.Problem.not_isContinuouslyRealizable_limMulti`, `Weihrauch.Problem.idBaire_strongWeihrauchLt_lim`: continuous non-realizability of discrete and Baire-space sequential limits and strict separation `idBaire <_{sW} lim`.
- `Weihrauch.Problem.strongWeihrauchLe_jump`, `Weihrauch.Problem.weihrauchLe_jump`, `Weihrauch.Problem.strongWeihrauchLe_iterJump_succ`, `Weihrauch.Problem.strongWeihrauchLe_iterJump_of_le`, `Weihrauch.Problem.strongWeihrauchLe_jump_of_continuous`: inflation and monotonicity laws for Weihrauch jumps and iterated jumps.
- `Weihrauch.Problem.strongWeihrauchEquiv_jump_infParallel`, `Weihrauch.Problem.weihrauchEquiv_jump_infParallel`: strong and ordinary Weihrauch commutation of `Problem.jump` with `Problem.infParallel`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka, Gherardi & Marcone 2011](https://doi.org/10.1016/j.apal.2011.10.006), *The Bolzano–Weierstrass Theorem is the jump of Weak Kőnig’s Lemma*; [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*; [Brattka 2004](https://doi.org/10.1002/malq.200310125), *Effective Borel measurability and reducibility of functions*


### Partial Multi-Functions, Relational Operations, and Strengthening

`PaperLib.Computability.Weihrauch.Multifunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Multifunction.lean) · 76 public theorems · 15 definitions · 612 lines

This module develops partial multi-functions $f : \subseteq X \rightrightarrows Y$, represented by their output-set map `X → Set Y`, as the set-theoretic carrier of computational problems in Weihrauch reducibility. We establish domains, totality, injectivity, single-valuedness, canonical embeddings of total and partial functions, relational composition, binary products, finite and infinite parallelizations, and the problem-strengthening preorder `Weihrauch.Multifunction.Solves` together with monotonicity under all four operations.

**Main declarations**

- `Weihrauch.Multifunction`, `Weihrauch.Multifunction.instNontrivial`: partial multi-function `f : ⊆ X ⇉ Y` sending `x : X` to `f x : Set Y`, together with nontriviality on nonempty carriers.
- `Weihrauch.Multifunction.dom`, `Weihrauch.Multifunction.IsTotal`, `Weihrauch.Multifunction.IsInjective`, `Weihrauch.Multifunction.IsSingleValued`: domain and structural predicates on partial multi-functions.
- `Weihrauch.Multifunction.ofFun`, `Weihrauch.Multifunction.ofPartialFun`, `Weihrauch.Multifunction.ofPFun`, `Weihrauch.Multifunction.id`: constructors from total maps, domain-restricted maps, and `PFun`.
- `Weihrauch.Multifunction.comp`, `Weihrauch.Multifunction.prod`, `Weihrauch.Multifunction.coprod`, `Weihrauch.Multifunction.finParallel`, `Weihrauch.Multifunction.infParallel`: relational composition (with inner-image domain guard), Cartesian product, binary coproduct $f \sqcup h$, finite parallelization $f^*$, and countable parallelization $\widehat{f}$.
- `Weihrauch.Multifunction.Solves`: problem strengthening (`P₂.dom ⊆ P₁.dom` and `∀ x ∈ P₂.dom, P₁ x ⊆ P₂ x`), with reflexivity, transitivity, and monotonicity under `comp`, `prod`, `coprod`, `finParallel`, and `infParallel`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*; [Neumann 2015](https://doi.org/10.2168/lmcs-11(4:20)2015), *Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees*


### Oracle Prefixes, Binary Prefix-Tree Compactness, and Hyperimmune-Free / Truth-Table Interop

`PaperLib.Computability.Weihrauch.OraclePrefixHyperInterop.OraclePrefixHyperimmune` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/OraclePrefixHyperInterop/OraclePrefixHyperimmune.lean) · 71 public theorems · 8 definitions · 1,162 lines

This module bridges finite binary oracle prefixes (`Set.oraclePrefix`, `Set.ExtendsOraclePrefix`, `TauCeti.FriedbergJump`) with Cantor-space word cylinders (`PiNat.wordCylinder`), canonical binary trees (`Computability.IsBinaryTree`, `Computability.infinitePaths`), prefix-tree compactness (König's lemma and finite-cover compactness), closure properties of computably dominated functions, hyperimmune-free Turing degrees, and Jockusch's (1969) bidirectional equivalence between hyperimmune-freedom and collapse of Turing reducibility to truth-table reducibility. All results are proved under standard Lean axioms inside `namespace PaperLib.Computability.OraclePrefix`.

**Main definitions**

- `interleavePrefix`, `evenProjection`, `oddProjection`: bitwise interleaving and parity projections on finite binary prefixes `List Bool`.
- `IsOraclePath`, `friedbergPrefixTree`: infinite oracle paths through binary prefix trees and the Friedberg prefix tree relative to a base set `Z : Set ℕ`.

**Main results**

- **Finite oracle prefixes, preorder compatibility, and join interleaving**: `memBool_eq_toCantor`, `extendsOraclePrefix_iff_toCantor_mem_wordCylinder`, `oracle_eq_some_toNat_memBool`, `set_eq_iff_forall_oraclePrefix_eq`, `oraclePrefix_extends_preorder_compat`, `oraclePrefix_turingJoin_interleave`, `extendsOraclePrefix_interleave_turingJoin_iff`.
- **Binary prefix-tree compactness**: `oraclePrefix_eq_ofFn_toCantor`, `isOraclePath_iff_toCantor_mem_infinitePaths`, `isBinaryTree_friedbergPrefixTree`, `isCompact_oracleCylinder`, `isCompact_treePaths`, `exists_oraclePath_of_infinite_tree`, `exists_length_bound_of_no_oraclePath`, `exists_finset_oraclePrefix_cover`.
- **Closure of `Computability.ComputablyDominated`**: `computablyDominated_exists_mono`, `computablyDominated_comp`, `computablyDominated_prefixMax`, `computablyDominated_pair`, `computablyDominated_interleave`, `computablyDominated_indicator`.
- **Hyperimmune-free degrees, joins, jumps, and minimality**: `hyperimmuneFree_closed_downward`, `hyperimmuneFree_ofSet_turingJoin_of_le`, `hyperimmuneFree_join_computablyDominated`, `hyperimmuneFree_ofSet_turingJoin_of_computable_right`, `hyperimmuneFree_ofSet_turingJoin_of_computable_left`, `not_isHyperimmuneFree_ofSet_jump`, `not_isHyperimmuneFree_limitSet_jump`, `not_jump_le_of_isMinimal`, `isHyperimmuneFree_and_truthTableReducible_of_computable`.
- **Jockusch's truth-table characterization of hyperimmune-free degrees**: `truthTableReducible_of_turingReducible_of_isHyperimmuneFree`, `turingReducible_iff_truthTableReducible_of_isHyperimmuneFree`, `turingEquivalent_iff_truthTableEquivalent_of_isHyperimmuneFree`, `truthTableDegree_eq_of_turingDegree_eq_of_isHyperimmuneFree`, `isHyperimmuneFree_of_forall_turingReducible_imp_truthTableReducible`, `isHyperimmuneFree_ofSet_iff_forall_turingReducible_imp_truthTableReducible`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Finite and Infinite Parallelization Operators on Weihrauch Degrees

`PaperLib.Computability.Weihrauch.Parallelization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Parallelization.lean) · 33 public theorems · 6 definitions · 853 lines

Order-theoretic and algebraic laws of finite parallelization `Weihrauch.Problem.finParallel` (`P*`) and countable infinite parallelization `Weihrauch.Problem.infParallel` (`P̂`) under continuous Weihrauch reducibility `WeihrauchLe` (`≤_W`) and strong Weihrauch reducibility `StrongWeihrauchLe` (`≤_{sW}`), the binary-product characterization `P ≡_W P* ↔ P ≡_W P × P` of finite parallelizability `Weihrauch.Problem.IsFinitelyParallelizable` on nonempty domains, and the separation between `idBaire` (finitely parallelizable) and `lpo` (`LPO <_W LPO × LPO` and `LPO <_W LPO*`), proved under standard Lean axioms.

**Main declarations**

- `Weihrauch.Problem.strongWeihrauchLe_finParallel`, `Weihrauch.Problem.weihrauchLe_finParallel`, `Weihrauch.Problem.strongWeihrauchLe_prod_finParallel`, `Weihrauch.Problem.weihrauchLe_prod_finParallel`, `Weihrauch.Problem.StrongWeihrauchLe.finParallel`, `Weihrauch.Problem.WeihrauchLe.finParallel`, `Weihrauch.Problem.StrongWeihrauchEquiv.finParallel`, `Weihrauch.Problem.WeihrauchEquiv.finParallel`: unconditional embeddings `P ≤_{sW} P*` and `P × P ≤_{sW} P*` and monotonicity and congruence of `finParallel` under `StrongWeihrauchLe`, `WeihrauchLe`, `StrongWeihrauchEquiv`, and `WeihrauchEquiv`.
- `Weihrauch.Problem.strongWeihrauchLe_prod_self`, `Weihrauch.Problem.weihrauchLe_prod_self`, `Weihrauch.Problem.finParallel_weihrauchLe_of_prod_weihrauchLe`, `Weihrauch.Problem.isFinitelyParallelizable_iff_weihrauchEquiv_prod`, `Weihrauch.Problem.WeihrauchEquiv.isFinitelyParallelizable_iff`: diagonal embedding `P ≤_{sW} P × P`, binary-product characterization of `IsFinitelyParallelizable` when `P.dom.Nonempty`, and invariance of `IsFinitelyParallelizable` under `WeihrauchEquiv`.
- `Weihrauch.Problem.isFinitelyParallelizable_idBaire`, `Weihrauch.Problem.not_lpo_prod_lpo_weihrauchLe_lpo`, `Weihrauch.Problem.lpo_weihrauchLt_lpo_prod_lpo`, `Weihrauch.Problem.lpo_strongWeihrauchLt_lpo_prod_lpo`, `Weihrauch.Problem.not_isFinitelyParallelizable_lpo`, `Weihrauch.Problem.lpo_weihrauchLt_finParallel_lpo`: finite parallelizability of `idBaire` and non-parallelizability of `lpo` (`LPO × LPO ≰_W LPO`, `LPO <_W LPO × LPO`, `LPO <_{sW} LPO × LPO`, and `LPO <_W LPO*`).
- `Weihrauch.Problem.strongWeihrauchLe_infParallel`, `Weihrauch.Problem.weihrauchLe_infParallel`, `Weihrauch.Problem.StrongWeihrauchLe.infParallel`, `Weihrauch.Problem.WeihrauchLe.infParallel`, `Weihrauch.Problem.StrongWeihrauchEquiv.infParallel`, `Weihrauch.Problem.WeihrauchEquiv.infParallel`, `Weihrauch.Problem.finParallel_weihrauchLe_infParallel`, `Weihrauch.Problem.infParallel_prod_strongWeihrauchLe_infParallel`, `Weihrauch.Problem.infParallel_prod_weihrauchLe_infParallel`, `Weihrauch.Problem.isFinitelyParallelizable_infParallel`, `Weihrauch.Problem.strongWeihrauchLe_infParallel_infParallel`, `Weihrauch.Problem.infParallel_infParallel_strongWeihrauchLe`, `Weihrauch.Problem.infParallel_infParallel_strongWeihrauchEquiv`, `Weihrauch.Problem.infParallel_infParallel_weihrauchEquiv`: embedding `P ≤_{sW} P̂` on nonempty domains, monotonicity and congruence of `infParallel`, the finite-to-infinite embedding `P* ≤_W P̂`, binary-product absorption `P̂ × P̂ ≤_{sW} P̂`, finite parallelizability of `P̂`, and unconditional idempotence `P̂̂ ≡_{sW} P̂`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*; [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*


### Continuous Weihrauch Reducibility, Degree Posets, and Separations

`PaperLib.Computability.Weihrauch.Problem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Problem/Basic.lean) · 59 public theorems · 18 definitions · 788 lines

This module develops continuous (boldface) Weihrauch reducibility `Weihrauch.Problem.WeihrauchLe` (`≤_W`) and strong continuous Weihrauch reducibility `Weihrauch.Problem.StrongWeihrauchLe` (`≤_{sW}`) on bundled computational problems `Weihrauch.Problem X Y` (`PaperLib.Computability.Weihrauch.Problem.Defs`). We define post-processor domains, mutual equivalences, strict reductions, and finite parallelizability; construct the preorder and quotient partial-order structures of Weihrauch degrees `Weihrauch.Problem.WeihrauchDegree` and strong Weihrauch degrees `Weihrauch.Problem.StrongWeihrauchDegree` together with the canonical monotone surjection between them; prove monotonicity of binary products under both reducibilities; and separate `WeihrauchLe` from `StrongWeihrauchLe` via `idBaire` and `lpo`, alongside non-vacuity witnesses.

**Main declarations**

- `Weihrauch.Problem.postDom`, `Weihrauch.Problem.WeihrauchLe`, `Weihrauch.Problem.strongPostDom`, `Weihrauch.Problem.StrongWeihrauchLe`, `Weihrauch.Problem.WeihrauchEquiv`, `Weihrauch.Problem.StrongWeihrauchEquiv`, `Weihrauch.Problem.WeihrauchLt`, `Weihrauch.Problem.StrongWeihrauchLt`, `Weihrauch.Problem.IsFinitelyParallelizable`: continuous Weihrauch and strong Weihrauch reducibilities, equivalences, strict reductions, and finite parallelizability.
- `Weihrauch.Problem.weihrauchPreorder`, `Weihrauch.Problem.strongWeihrauchPreorder`, `Weihrauch.Problem.weihrauchSetoid`, `Weihrauch.Problem.WeihrauchDegree`, `Weihrauch.Problem.WeihrauchDegree.instPartialOrder`, `Weihrauch.Problem.WeihrauchDegree.nontrivial`, `Weihrauch.Problem.WeihrauchDegree.instNontrivialNat`, `Weihrauch.Problem.strongWeihrauchSetoid`, `Weihrauch.Problem.StrongWeihrauchDegree`, `Weihrauch.Problem.StrongWeihrauchDegree.instPartialOrder`, `Weihrauch.Problem.StrongWeihrauchDegree.nontrivial`, `Weihrauch.Problem.StrongWeihrauchDegree.instNontrivialNat`, `Weihrauch.Problem.StrongWeihrauchDegree.toWeihrauchDegree`, `Weihrauch.Problem.surjective_toWeihrauchDegree`: preorder structures, quotient degree posets, and nontriviality witnesses.
- `Weihrauch.Problem.StrongWeihrauchLe.prod`, `Weihrauch.Problem.WeihrauchLe.prod`, `Weihrauch.Problem.idBaire_weihrauchLe_lpo`, `Weihrauch.Problem.not_idBaire_strongWeihrauchLe_lpo`, `Weihrauch.Problem.zeroHeadTest_strongWeihrauchEquiv_idBool`, `Weihrauch.Problem.idBool_strongWeihrauchLe_lpo`, `Weihrauch.Problem.zeroHeadTest_strongWeihrauchLe_lpo`: product monotonicity and `LPO` reductions/separations.
- `Weihrauch.Problem.exists_strongWeihrauchLt_nat`, `Weihrauch.Problem.exists_weihrauchLt_nat`, `Weihrauch.Problem.exists_isFinitelyParallelizable_baire`, `Weihrauch.Problem.exists_not_isFinitelyParallelizable_nat`: non-vacuity and non-tautology witnesses.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*


### Bundled Computational Problems and Standard Problem Constructors

`PaperLib.Computability.Weihrauch.Problem.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Problem/Defs.lean) · 110 public theorems · 21 definitions · 603 lines

This module packages partial multi-functions between represented spaces as bundled computational problems `Weihrauch.Problem X Y`, defines the discrete and Baire-space sequential limit multi-functions (`Weihrauch.limNatMulti`, `Weihrauch.limMulti`), and develops the standard problem constructors and operators (`ofFun`, `ofPartialFun`, `ofPFun`, `id`, `idBaire`, `idBool`, `zeroHeadTest`, `lpo`, `limNat`, `lim`, `prod`, `coprod`, `jump`, `iterJump`, `finParallel`, and `infParallel`) together with their definitional, domain, and realizer-domain APIs.

**Main declarations**

- `Weihrauch.limNatMulti`, `Weihrauch.limMulti`, `Weihrauch.isSingleValued_limNatMulti`, `Weihrauch.isSingleValued_limMulti`: single-valued sequential limit multi-functions on discrete `ℕ` and Baire space `ℕ → ℕ`.
- `Weihrauch.Problem`, `Weihrauch.Problem.nontrivial`, `Weihrauch.Problem.dom`, `Weihrauch.Problem.realizerDom`, `Weihrauch.Problem.mem_ρX_dom_of_mem_realizerDom`: bundled computational problems `(ρX, ρY, toMultifunction)`, nontriviality witness, and input and realizer domains.
- `Weihrauch.Problem.ofFun`, `Weihrauch.Problem.ofPartialFun`, `Weihrauch.Problem.ofPFun`, `Weihrauch.Problem.id`, `Weihrauch.Problem.idBaire`, `Weihrauch.Problem.idBool`, `Weihrauch.Problem.zeroHeadTest`, `Weihrauch.Problem.lpo`, `Weihrauch.Problem.limNat`, `Weihrauch.Problem.lim`: functional, identity, test, `LPO`, and sequential limit problems.
- `Weihrauch.Problem.prod`, `Weihrauch.Problem.coprod`, `Weihrauch.Problem.jump`, `Weihrauch.Problem.iterJump`, `Weihrauch.Problem.finParallel`, `Weihrauch.Problem.infParallel`: product, coproduct, Weihrauch jump, iterated jump, and finite/infinite parallelization operators.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka, Gherardi & Marcone 2011](https://doi.org/10.1016/j.apal.2011.10.006), *The Bolzano–Weierstrass Theorem is the jump of Weak Kőnig’s Lemma*


### Realizer and Factorization Characterizations of Weihrauch Reducibility

`PaperLib.Computability.Weihrauch.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Reduction.lean) · 32 public theorems · 4 definitions · 658 lines

This module establishes the realizer-transformer and represented-space factorization characterizations of continuous Weihrauch reducibility (`Weihrauch.Problem.WeihrauchLe`) and strong continuous Weihrauch reducibility (`Weihrauch.Problem.StrongWeihrauchLe`), proves compatibility with continuous representation translations (`Weihrauch.Representation.Translates`) and downward transfer of continuous realizability (`Weihrauch.Problem.IsContinuouslyRealizable`), and deduces strict Weihrauch and strong Weihrauch separations below the Limited Principle of Omniscience (`Weihrauch.Problem.lpo`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Weihrauch.Problem.IsRealizer`, `Weihrauch.Problem.IsContinuousRealizer`, `Weihrauch.Problem.IsContinuouslyRealizable`: realizers, continuous realizers, and continuous realizability of bundled computational problems.

**Main results**

- `Weihrauch.Problem.isContinuouslyRealizable_id`, `Weihrauch.Problem.isContinuouslyRealizable_idBaire`, `Weihrauch.Problem.isContinuouslyRealizable_idBool`, `Weihrauch.Problem.isContinuouslyRealizable_zeroHeadTest`: continuous realizability of identities and the zero-head test.
- `Weihrauch.Problem.weihrauchLe_iff_forall_isRealizer`, `Weihrauch.Problem.strongWeihrauchLe_iff_forall_isRealizer`: realizer-transformer characterizations of `WeihrauchLe` and `StrongWeihrauchLe`.
- `Weihrauch.Problem.weihrauchLe_iff_exists_factorization`, `Weihrauch.Problem.strongWeihrauchLe_iff_exists_factorization`: represented-space factorization characterizations of `WeihrauchLe` and `StrongWeihrauchLe` via `Multifunction.Solves`.
- `Weihrauch.Problem.strongWeihrauchLe_of_translates`, `Weihrauch.Problem.weihrauchLe_of_translates`, `Weihrauch.Problem.strongWeihrauchEquiv_of_equiv`, `Weihrauch.Problem.WeihrauchLe.isContinuouslyRealizable`, `Weihrauch.Problem.StrongWeihrauchLe.isContinuouslyRealizable`, `Weihrauch.Problem.WeihrauchEquiv.isContinuouslyRealizable_iff`: representation-translation monotonicity and downward transfer of continuous realizability.
- `Weihrauch.Problem.not_isContinuouslyRealizable_lpo`, `Weihrauch.Problem.idBaire_weihrauchLt_lpo`, `Weihrauch.Problem.idBool_strongWeihrauchLt_lpo`, `Weihrauch.Problem.zeroHeadTest_strongWeihrauchLt_lpo`, `Weihrauch.Problem.zeroHeadTest_mk_lt_lpo_mk`, `Weihrauch.Problem.zeroHeadTest_strongMk_lt_lpo_strongMk`: non-realizability of `lpo` and strict degree separations below `lpo`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; [Brattka & Gherardi 2011](https://doi.org/10.2178/jsl/1294170993), *Weihrauch degrees, omniscience principles and weak computability*; [Brattka & Pauly 2018](https://doi.org/10.23638/lmcs-14(4:4)2018), *On the algebraic structure of Weihrauch degrees*


### Baire Space Encodings and Partial Representations

`PaperLib.Computability.Weihrauch.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Weihrauch/Representation.lean) · 138 public theorems · 36 definitions · 1,020 lines

Points of abstract spaces in computable analysis are encoded as sequences in Baire space `ℕ → ℕ` (product of discrete topologies) via partial surjective representations `ρ : ⊆ (ℕ → ℕ) ↠ X` modeled directly on `PFun` without totalized junk values outside `ρ.dom`. This module develops Cantor sequence pairing, binary interleaving, head/tail shifts, double-sequence transposition, prefix cylinder bases, discrete coordinate dispatch, the Limited Principle of Omniscience test `Weihrauch.lpoFun`, partial surjective representations (`Weihrauch.Representation`), coinduced final topologies and continuity, standard/product/sequence/sigma/coproduct representations, and the Weihrauch jump (`Weihrauch.Representation.jump`, `Weihrauch.Representation.iterJump`).

**Main declarations**

- `Weihrauch.unpairSeq`, `Weihrauch.pairSeq`, `Weihrauch.seqPairHomeomorph`, `Weihrauch.evenSubseq`, `Weihrauch.oddSubseq`, `Weihrauch.interleaveSeq`, `Weihrauch.interleaveHomeomorph`, `Weihrauch.prependNat`, `Weihrauch.tailSeq`, `Weihrauch.transposeSeq`, `Weihrauch.transposeHomeomorph`: Baire-space encodings and homeomorphisms.
- `Weihrauch.exists_cylinder_subset_of_isOpen`, `Weihrauch.exists_prefix_cylinder_subset_of_isOpen`, `Weihrauch.continuousOn_dispatch_nat_gen`, `Weihrauch.continuousOn_dispatch_nat`, `Weihrauch.tendsto_update_prefix_const`, `Weihrauch.lpoFun`, `Weihrauch.not_continuous_lpoFun`: cylinders, dispatch, and `lpoFun`.
- `Weihrauch.Representation`, `Weihrauch.Representation.IsName`, `Weihrauch.Representation.dom`, `Weihrauch.Representation.eval`, `Weihrauch.Representation.someName`, `Weihrauch.Representation.restrictDom`, `Weihrauch.Representation.ofDom`, `Weihrauch.Representation.ofTotal`, `Weihrauch.Representation.empty`, `Weihrauch.Representation.finalTopology`, `Weihrauch.Representation.IsContinuous`: partial surjective representations `⊆ (ℕ → ℕ) ↠ X` on `PFun`, final topology, and continuity.
- `Weihrauch.Representation.idBaire`, `Weihrauch.Representation.natRep`, `Weihrauch.Representation.boolRep`, `Weihrauch.Representation.cantorRep`, `Weihrauch.Representation.prod`, `Weihrauch.Representation.sum`, `Weihrauch.Representation.piNat`, `Weihrauch.Representation.seqRep`, `Weihrauch.Representation.finTupleSigma`, `Weihrauch.Representation.subtype`, `Weihrauch.Representation.coprodLeft`, `Weihrauch.Representation.jump`, `Weihrauch.Representation.iterJump`, `Weihrauch.Representation.finalTopology_jump`, `Weihrauch.Representation.not_isContinuous_jump_natRep`, `Weihrauch.Representation.nontrivial_of_representation`, `Weihrauch.Representation.instNontrivialNat`: standard, composite, and jump representations together with nontriviality witnesses.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Brattka, Gherardi & Pauly 2021](https://doi.org/10.1007/978-3-030-59234-9_11), *Weihrauch Complexity in Computable Analysis*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Brattka, Gherardi & Marcone 2011](https://doi.org/10.1016/j.apal.2011.10.006), *The Bolzano–Weierstrass Theorem is the jump of Weak Kőnig’s Lemma*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


