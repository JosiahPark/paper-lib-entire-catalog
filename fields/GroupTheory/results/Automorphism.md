# Automorphism

Area `PaperLib.GroupTheory.Automorphism` of DeepMind's PaperLib: 31 modules, 1,703 public theorems, 407 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianizationSurj` | 28 | Surjectivity of Free-Group Abelianization onto $\mathrm{GL}_n(\mathbb{Z})$ |
| `AbsoluteCenter` | 76 | The Absolute Center, Autocommutators, Central and IA-Automorphisms, and Complete Groups |
| `Central` | 66 | Central Automorphisms, Stability Subgroups, Miller Groups, and Direct Products |
| `CyclicQuotientExtension` | 11 | Cyclic-Quotient Extensions of Group Isomorphisms |
| `ElementConjugate` | 72 | Element-Conjugate, Generator-Conjugate, and Globally Conjugate Group Homomorphisms |
| `HahnGroup/Defs` | 140 | Hahn Products, Hahn Groups, and Valuation-Preserving Automorphisms |
| `HahnGroup/LexOrder` | 22 | Lexicographic Order and Order-Preserving Automorphisms on Hahn Groups |
| `HomogeneousOuter` | 35 | Homogeneous Automorphisms of Coset Spaces and Crossed Nonabelian $H^1$ Exactness |
| `NielsenGeneration` | 18 | General-Rank Nielsen--Whitehead Generation of $\mathrm{Aut}(F_g)$ and $\mathrm{Out}(F_g)$ |
| `NormalEndomorphism` | 29 | Normal Endomorphisms, Fitting's Lemma, and Stem Groups |
| `OrderAutomorphism/CantorBumps` | 44 | Cantor Interval Isomorphisms, Patching, and Bump Constructors on Aut(ℚ, &lt;) |
| `OrderAutomorphism/GlassConjugacy` | 8 | Glass's Conjugacy Theorem and Double Centralizer of a Single Bump on Aut(ℚ, &lt;) |
| `OrderAutomorphism/Orbitals` | 95 | Orbitals, Parity, Restrictions, and Bump Structure of Order Automorphisms |
| `Outer` | 93 | Outer Automorphisms, Characteristic Quotients, Outer Isomorphism Torsors, and Mapping Classes |
| `OuterVirtuallyTorsionFree/BaumslagTaylor` | 46 | Virtual Torsion-Freeness of $\mathrm{Out}(F_n)$ (Baumslag--Taylor Theorem) |
| `OverlappingCut` | 13 | Weighted Rose-Norm Additivity, Submodularity, and Overlapping Whitehead Cut Reduction |
| `PeakReduction` | 33 | Whitehead Peak Reduction, Greedy Rose-Norm Descent, and Outer Rose-Norm Descent |
| `QuasiHom/Adelic` | 56 | Adelic Quasi-Endomorphism Ring Isomorphisms |
| `QuasiHom/Basic` | 99 | Quasi-Homomorphisms and Quasi-Endomorphisms of Abelian Groups |
| `QuasiHom/Category` | 76 | The Preadditive Category `QAb`, Finite Biproducts, and Block-Diagonal Splitting |
| `QuasiHom/Eudoxus` | 70 | The Eudoxus Reals as Quasi-Endomorphisms of `ℤ` |
| `QuasiHom/Prufer` | 69 | Quasi-Endomorphisms of Prüfer Groups, Prime-Localized Quotients, and $p$-adic Fields |
| `QuotientCenter` | 58 | Central Quotient Automorphisms and Short's Irreducibility Criterion |
| `RankTwoOuter` | 23 | Nielsen's Theorem on Outer Automorphisms of the Free Group of Rank Two |
| `RoseNorm` | 69 | Cyclically Reduced Word Norms, Whitehead Cuts, and the Weighted Rose Norm on $\mathrm{Aut}(F_g)$ |
| `SpecialAut` | 146 | Special Automorphism Groups of Free Groups, Finite Subgroup Embeddings, and Perfection |
| `SplittingAutomorphism` | 54 | Splitting Automorphisms, $p'$-Groups, and Involution-Free Groups |
| `SubgroupExtension` | 86 | Type-Preserving Outer Automorphisms, Generating Tuples, Characteristic Cores, and Extensions |
| `SymmetricPerm` | 7 | Hölder's Theorem on Automorphisms of Finite Symmetric Groups |
| `WhiteheadAlgebra` | 41 | Algebraic Relations and Signed-Permutation Equivariance of Whitehead Cut Automorphisms |
| `WhiteheadCut` | 20 | Cyclic Turn Submodularity, Hoare's Cut-Capacity Identity, and Disjoint Whitehead Additivity |

### Surjectivity of Free-Group Abelianization onto $\mathrm{GL}_n(\mathbb{Z})$

`PaperLib.GroupTheory.Automorphism.AbelianizationSurj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/AbelianizationSurj.lean) · 28 public theorems · 5 definitions · 440 lines

This module proves Nielsen's surjectivity theorem for the abelianization homomorphism $\mathrm{ab} : \mathrm{Aut}(F_n) \to \mathrm{GL}_n(\mathbb{Z})$ on finite-rank free groups $F_n = \mathrm{FreeGroup}(\mathrm{Fin}\,n)$, together with the canonical abelianization isomorphism and subgroup transport:

- **Surjectivity onto $\mathrm{GL}_n(\mathbb{Z})$**: `FreeGroup.abGLHom_surjective` lifts every element of $\mathrm{GL}_n(\mathbb{Z})$ to $\mathrm{Aut}(F_n)$ by combining `FreeGroup.specialAutToSL_surjective` with the determinant-$(-1)$ sign-inversion automorphism `FreeGroup.flipAut`.
- **Canonical abelianization isomorphism**: `FreeGroup.abelianizationEquivPi` identifies $F_n^{\mathrm{ab}}$ with $\mathrm{Multiplicative}(\mathrm{Fin}\,n \to \mathbb{Z})$ via the exponent-sum map `FreeGroup.expSum`, with explicit inverse given by products of generator powers.
- **Equivariance**: `FreeGroup.abelianizationEquivPi_map_aut` and `FreeGroup.abelianizationEquivPi_conj_aut` intertwine `MulEquiv.abelianizationCongr` with matrix-vector multiplication `FreeGroup.glMulAutPi` via `FreeGroup.abMatrix` and `FreeGroup.abGLHom`.
- **Subgroup preimage transport**: `FreeGroup.map_comap_abPiHom`, `FreeGroup.exists_aut_map_comap_abPiHom`, and `FreeGroup.exists_aut_map_comap_addSubgroup` transport preimages of subgroups of $\mathrm{Multiplicative}(\mathrm{Fin}\,n \to \mathbb{Z})$ (and additive subgroups of $\mathrm{Fin}\,n \to \mathbb{Z}$) under automorphisms lifting elements of $\mathrm{GL}_n(\mathbb{Z})$.

**Public declarations** (extracted from source; the module docstring lists none)

`det_abGLHom_flipAut`, `abGLHom_surjective`, `exists_abGLHom_det_eq_neg_one`, `abelianizationEquivPi`, `abelianizationEquivPi_of`, `abelianizationEquivPi_of_toAdd`, `abelianizationEquivPi_of_of`, `abelianizationEquivPi_symm_apply`, `abelianizationEquivPi_symm_ofAdd_single`, `glMulAutPi`, `glMulAutPi_apply`, `toAdd_glMulAutPi`, `toAdd_glMulAutPi_eq_mulVecLin`, `glMulAutPi_symm`, `glMulAutPi_one`, `glMulAutPi_mul`, `abelianizationEquivPi_map_aut`, `toAdd_abelianizationEquivPi_map_aut`, `abelianizationEquivPi_map_aut_eq_glMulAutPi`, `abelianizationEquivPi_conj_aut`, `abPiHom`, `abPiHom_def`, `abPiHom_apply`, `abPiHom_of`, `abPiHom_surjective`, `ker_abPiHom`, `abPiHom_map_aut`, `comap_map_abPiHom_of_commutator_le`, `map_comap_abPiHom`, `exists_aut_map_comap_abPiHom`, `exists_aut_map_comap_addSubgroup`

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Nielsen 1924](https://doi.org/10.1007/bf01556078), *Die Isomorphismengruppe der freien Gruppen*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### The Absolute Center, Autocommutators, Central and IA-Automorphisms, and Complete Groups

`PaperLib.GroupTheory.Automorphism.AbsoluteCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/AbsoluteCenter.lean) · 76 public theorems · 14 definitions · 967 lines

This module develops Hegarty's absolute center $L(G)$ and autocommutator subgroup $K(G)$ of a group $G$, the normal subgroups $\mathrm{Aut}_{\mathrm{C}}(G)$ and $\mathrm{Aut}_{\mathrm{IA}}(G)$ of central and IA-automorphisms inside $\mathrm{Aut}(G)$, complete groups (`Group.IsComplete`), coordinate projections and pairwise-coprime direct-product splittings of automorphisms, absolute centers, and arbitrary subgroups of finite indexed products, exact order formulas for the absolute center of finite cyclic groups, and concrete separation witnesses on $S_3$, $\mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, and $\mathbb{Z}$.

**Main declarations**

- **Absolute center**: `Subgroup.absoluteCenter`, `Subgroup.absoluteCenter_def`, `Subgroup.mem_absoluteCenter_iff`, `Subgroup.instCharacteristicAbsoluteCenter`, `Subgroup.instNormalAbsoluteCenter`, `Subgroup.absoluteCenter_le_center`, `Subgroup.instCommGroupAbsoluteCenter`, `Subgroup.absoluteCenter_eq_top_iff`, `Subgroup.absoluteCenter_eq_bot_of_subsingleton`, `MulEquiv.map_absoluteCenter`, `MulEquiv.absoluteCenterCongr`.
- **Autocommutator subgroup**: `Subgroup.autocommutator`, `Subgroup.autocommutator_def`, `Subgroup.inv_mul_apply_mem_autocommutator`, `Subgroup.commutator_le_autocommutator`, `Subgroup.instCharacteristicAutocommutator`, `Subgroup.instNormalAutocommutator`, `MulAut.mapQuotient_autocommutator_eq_one`, `Subgroup.autocommutator_le_iff_mapQuotient_eq_one`, `MulEquiv.map_autocommutator`, `MulEquiv.autocommutatorCongr`.
- **Central and IA-automorphisms**: `MulAut.centralAut`, `MulAut.centralAut_def`, `MulAut.mem_centralAut_iff`, `MulAut.instNormalCentralAut`, `MulAut.centralAut_eq_top_of_commGroup`, `MulEquiv.map_congr_centralAut`, `MulEquiv.centralAutCongr`, `MulAut.iaAut`, `MulAut.iaAut_def`, `MulAut.mem_iaAut_iff`, `MulAut.innerAut_le_iaAut`, `MulAut.instNormalIaAut`, `MulAut.iaAut_eq_bot_of_commGroup`, `MulEquiv.map_congr_iaAut`, `MulEquiv.iaAutCongr`.
- **Complete groups**: `Group.IsComplete`, `Group.isComplete_iff`, `Group.isComplete_iff_center_eq_bot_and_innerAut_eq_top`, `Group.isComplete_iff_center_eq_bot_and_subsingleton_outAut`, `Group.IsComplete.center_eq_bot`, `Group.IsComplete.absoluteCenter_eq_bot`, `Group.IsComplete.innerAut_eq_top`, `Group.conjMulEquiv`, `MulEquiv.isComplete_iff`.
- **Coprime product and indexed product splittings**: `Subgroup.fst_mem_absoluteCenter_of_mem_prod`, `Subgroup.snd_mem_absoluteCenter_of_mem_prod`, `Subgroup.apply_mem_absoluteCenter_of_mem_pi`, `Subgroup.absoluteCenter_prod_of_coprime`, `Subgroup.absoluteCenterProdMulEquiv`, `Subgroup.natCard_absoluteCenter_prod_of_coprime`, `MulAut.piMulEquivOfCoprime`, `Subgroup.absoluteCenter_pi_of_coprime`, `Subgroup.absoluteCenterPiMulEquiv`, `Subgroup.natCard_absoluteCenter_pi_of_coprime`, `Subgroup.eq_pi_map_eval_of_coprime`, `Subgroup.piSubgroupMulEquivOfCoprime`.
- **Abelian two-torsion, cyclic absolute centers, and concrete witnesses**: `Subgroup.sq_eq_one_of_mem_absoluteCenter_of_commGroup`, `Subgroup.absoluteCenter_eq_bot_of_odd_natCard`, `IsCyclic.natCard_absoluteCenter_of_odd`, `IsCyclic.natCard_absoluteCenter_of_even`, `IsCyclic.nonempty_absoluteCenter_mulEquiv_zmod_two_of_even`, `IsCyclic.natCard_absoluteCenter_dvd_gcd_two`, `Group.isComplete_perm_fin_three`, `Group.not_isComplete_multiplicative_zmod_three`, `Subgroup.absoluteCenter_multiplicative_zmod_three_eq_bot`, `Subgroup.absoluteCenter_lt_center_multiplicative_zmod_four`, `Subgroup.absoluteCenter_multiplicative_int_eq_bot`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hegarty 1994](https://doi.org/10.1006/jabr.1994.1318), *The Absolute Center of a Group*; [Curran & McCaughan 2001](https://doi.org/10.1081/agb-100002170), *Central automorphisms that are almost inner*


### Central Automorphisms, Stability Subgroups, Miller Groups, and Direct Products

`PaperLib.GroupTheory.Automorphism.Central` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/Central.lean) · 66 public theorems · 16 definitions · 1,482 lines

Formalization of `MulAut.centralAutSubgroup`, Zassenhaus's `MulAut.stabilitySubgroup`, Miller groups (`Group.IsMillerGroup`) with Hopkins', Miller's, and Earnley's theorems, the Curran–McCaughan characterization (`centralAutSubgroup = innerAut`), Fitting's lemma for normal endomorphisms, the Bidwell–Curran–McCaughan theorem, and concrete witnesses.

**Main declarations**

- `MulAut.centralAutSubgroup`, `MulAut.stabilitySubgroup`, `MulAut.isMulCommutative_stabilitySubgroup`, `MulAut.exponent_stabilitySubgroup_dvd`, `MulAut.isPGroup_stabilitySubgroup`, `Subgroup.IsDirectFactor`, `Subgroup.prodMulEquivOfNormalDisjoint`, `Group.IsMillerGroup`, `Group.IsMillerGroup.apply_eq_self_of_mem_commutator`, `Group.IsMillerGroup.no_abelian_directFactor`, `Group.IsMillerGroup.not_isCyclic_center`, `Group.IsMillerGroup.not_isCyclic_frattini`, `MulAut.centralAutSubgroup_eq_innerAut_iff`, `Group.IsMillerGroup.exists_centralAutSubgroup_notMem_innerAut`, `Group.HasNoCommonDirectFactor`, `MonoidHom.IsNormalEndo.fitting_decomposition`, `MonoidHom.IsNormalEndo.ker_pow_card_add_eq`, `MulAut.prodFstAut`, `MulAut.prodSndAut`, and witnesses on `DihedralGroup 4`, `Multiplicative (ZMod 2)`, and `Multiplicative (ZMod 3) × Perm 3`.

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Bidwell, Curran & McCaughan 2006](https://doi.org/10.1007/s00013-005-1547-z), *Automorphisms of direct products of finite groups*; [Fitting 1933](https://doi.org/10.1007/bf01448909), *Die Theorie der Automorphismenringe Abelscher Gruppen und ihr Analogon bei nicht kommutativen Gruppen*; [Curran & McCaughan 2001](https://doi.org/10.1081/agb-100002170), *Central automorphisms that are almost inner*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Cyclic-Quotient Extensions of Group Isomorphisms

`PaperLib.GroupTheory.Automorphism.CyclicQuotientExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/CyclicQuotientExtension.lean) · 11 public theorems · 9 definitions · 693 lines

Let $N \trianglelefteq G$ and $N_0 \trianglelefteq G_0$ be normal subgroups whose quotients $G / N$ and $G_0 / N_0$ are cyclic of the same finite order $m > 0$, generated by cosets $g N$ and $g_0 N_0$ respectively. Given a group isomorphism $y : N \xrightarrow{\sim} N_0$ satisfying the compatibility identities $y(g^m) = g_0^m$ and $y(g x g^{-1}) = g_0 y(x) g_0^{-1}$ for all $x \in N$, there is a unique group isomorphism $\alpha : G \xrightarrow{\sim} G_0$ extending $y$ on $N$ and mapping $g \mapsto g_0$ (Isaacs, *Finite Group Theory*, Theorem 3.35).

**Main declarations**

- `Subgroup.pow_mem_of_zpowers_quotient_eq_top`: if `G ⧸ N` has finite order `m > 0` and is generated by `gN`, then `g ^ m ∈ N`.
- `MulEquiv.extendOfCyclicQuotient`: the unique group isomorphism `G ≃* G₀` extending `y : N ≃* N₀` and sending `g ↦ g₀` when `G ⧸ N` and `G₀ ⧸ N₀` are cyclic of finite order `m`.
- `MulEquiv.extendOfCyclicQuotient_apply_coe`, `MulEquiv.extendOfCyclicQuotient_apply_gen`, `MulEquiv.extendOfCyclicQuotient_apply_mul_pow`, `MulEquiv.extendOfCyclicQuotient_symm_apply_coe`, `MulEquiv.extendOfCyclicQuotient_symm_apply_gen`, `MulEquiv.extendOfCyclicQuotient_unique`: evaluation, inverse evaluation, and uniqueness API.
- `MulEquiv.existsUnique_extend_of_cyclic_quotient`: existence and uniqueness of an isomorphism `α : G ≃* G₀` extending `y` on `N` with `α g = g₀` (Isaacs, *Finite Group Theory*, Theorem 3.35).
- `MulEquiv.exists_extendOfCyclicQuotient_dihedralThree`, `MulEquiv.exists_central_cyclic_quotient_sharpness_zmodFour`, `MulEquiv.not_nonempty_mulEquiv_zmodFour_zmodTwoProd`: positive extension witness on `DihedralGroup 3` and full sharpness counterexample showing that the power-compatibility condition `y(g^m) = g₀^m` cannot be dropped.

**Sources**: [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Element-Conjugate, Generator-Conjugate, and Globally Conjugate Group Homomorphisms

`PaperLib.GroupTheory.Automorphism.ElementConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/ElementConjugate.lean) · 72 public theorems · 7 definitions · 1,084 lines

Foundational theory of global conjugacy (`PaperLib.MonoidHom.IsConjugate`), pointwise element-conjugacy (`PaperLib.MonoidHom.IsElementConjugate`), generating-set conjugacy (`PaperLib.MonoidHom.IsGeneratorConjugate`), and Larsen acceptability (`PaperLib.Group.IsAcceptable`) for group homomorphisms $\varphi, \psi : G \to H$:

1. **Core conjugacy hierarchy and setoid structures**: definitions, unfolding characterizations, reflexivity, symmetry, transitivity, `Setoid` bundles on `G →* H`, implication chain $\text{conjugate} \implies \text{element-conjugate} \implies \text{generator-conjugate}$, and invariance of kernels (`PaperLib.MonoidHom.IsElementConjugate.ker_eq`) and element orders (`PaperLib.MonoidHom.IsElementConjugate.orderOf_apply_eq`).
2. **Generating-set and centralizer reductions**: testing a candidate conjugator on a generating set `S` (`PaperLib.MonoidHom.conj_eq_forall_iff_forall_mem`, `PaperLib.MonoidHom.isConjugate_iff_exists_forall_mem`), cyclic and two-generator specializations (`PaperLib.MonoidHom.isConjugate_iff_isConj_of_zpowers_eq_top`, `PaperLib.MonoidHom.isConjugate_iff_exists_conj_pair`), single-generator alignment (`PaperLib.MonoidHom.exists_isConjugate_apply_eq`), and reduction of global conjugacy to the centralizer $C_H(\varphi(g_0))$ once $\varphi(g_0) = \psi(g_0)$ (`PaperLib.MonoidHom.isConjugate_iff_exists_mem_centralizer`, `PaperLib.MonoidHom.isConjugate_iff_exists_mem_centralizer_of_closure_pair`).
3. **Product splitting and isomorphism transport**: binary (`MonoidHom.prod`) and arbitrary indexed (`MonoidHom.pi`) product splitting for `IsConjugate`, `IsElementConjugate`, and `IsGeneratorConjugate`, together with domain and codomain `MulEquiv` invariance.
4. **Acceptability and symmetric-group benchmarks**: `PaperLib.Group.IsAcceptable`, universe-polymorphic elimination via Noether's first isomorphism theorem (`PaperLib.Group.IsAcceptable.isConjugate_of_isElementConjugate`), subgroup characterization (`PaperLib.Group.isAcceptable_iff_forall_subgroup`), closure under products and isomorphisms, acceptability of commutative groups (`PaperLib.Group.IsAcceptable.of_commGroup`) and of $S_2$ and $S_3$ (`PaperLib.Equiv.Perm.isAcceptable_fin_two`, `PaperLib.Equiv.Perm.isAcceptable_fin_three`), and non-acceptability of $S_6$ (`PaperLib.Equiv.Perm.not_isAcceptable_fin_six`) via explicit Klein four-group embeddings (`PaperLib.Equiv.Perm.exists_isElementConjugate_not_isConjugate_fin_six`).

**Main declarations**

- `PaperLib.MonoidHom.IsConjugate`, `PaperLib.MonoidHom.isConjugateSetoid`: global conjugacy $\exists h \in H,\ \forall g \in G,\ h \varphi(g) h^{-1} = \psi(g)$.
- `PaperLib.MonoidHom.IsElementConjugate`, `PaperLib.MonoidHom.isElementConjugateSetoid`: pointwise element-conjugacy $\forall g \in G,\ \mathrm{IsConj}(\varphi(g), \psi(g))$.
- `PaperLib.MonoidHom.IsGeneratorConjugate`: conjugacy on a generating subset $S \subseteq G$ with $\langle S \rangle = \top$.
- `PaperLib.MonoidHom.IsConjugate.isElementConjugate`, `PaperLib.MonoidHom.IsElementConjugate.isGeneratorConjugate`, `PaperLib.MonoidHom.IsElementConjugate.ker_eq`, `PaperLib.MonoidHom.IsElementConjugate.orderOf_apply_eq`: conjugacy hierarchy implications and kernel/order invariants.
- `PaperLib.MonoidHom.conj_eq_forall_iff_forall_mem`, `PaperLib.MonoidHom.isConjugate_iff_exists_forall_mem`, `PaperLib.MonoidHom.isConjugate_iff_exists_conj_pair`, `PaperLib.MonoidHom.exists_isConjugate_apply_eq`, `PaperLib.MonoidHom.isConjugate_iff_exists_mem_centralizer`, `PaperLib.MonoidHom.isConjugate_iff_exists_mem_centralizer_of_closure_pair`: generating-set criteria, single-generator alignment, and centralizer reductions.
- `PaperLib.MonoidHom.prod_isConjugate_prod_iff`, `PaperLib.MonoidHom.prod_isElementConjugate_prod_iff`, `PaperLib.MonoidHom.prod_isGeneratorConjugate_prod_iff`, `PaperLib.MonoidHom.pi_isConjugate_pi_iff`, `PaperLib.MonoidHom.pi_isElementConjugate_pi_iff`, `PaperLib.MonoidHom.comp_isConjugate_comp_iff`, `PaperLib.MonoidHom.comp_isElementConjugate_comp_iff`: product splitting and isomorphism transport.
- `PaperLib.Group.IsAcceptable`, `PaperLib.Group.IsAcceptable.isConjugate_of_isElementConjugate`, `PaperLib.Group.isAcceptable_iff_forall_subgroup`, `PaperLib.Group.IsAcceptable.of_commGroup`, `PaperLib.Equiv.Perm.exists_isGeneratorConjugate_not_isElementConjugate_fin_four`, `PaperLib.Equiv.Perm.isAcceptable_fin_three`, `PaperLib.Equiv.Perm.not_isAcceptable_fin_six`: Larsen acceptability, universe lifting, and concrete abelian and symmetric-group benchmarks.

**Literature-linked results**

- *theorem, exact match* — Implication hierarchy, permanence of acceptability under products and commutative groups, acceptability of S₃, and non-acceptability of S₆ via its outer automorphism. (14 declarations; Larsen 1994; Larsen 1996)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Larsen 1994](https://doi.org/10.1007/bf02937514), *On the conjugacy of element-conjugate homomorphisms*; [Larsen 1996](https://doi.org/10.1093/qjmath/47.185.73), *On the conjugacy of element-conjugate homomorphisms II*


### Hahn Products, Hahn Groups, and Valuation-Preserving Automorphisms

`PaperLib.GroupTheory.Automorphism.HahnGroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/HahnGroup/Defs.lean) · 140 public theorems · 26 definitions · 1,383 lines

This module provides the foundational definitions and API for:

1. Multiplicative `Group` structures on `OrderMonoidIso α α` (`α ≃*o α`) and `OrderAddMonoidIso α α` (`α ≃+o α`) under composition (`mul f₁ f₂ := f₂.trans f₁`), together with canonical embeddings into `MulAut α`, `Multiplicative (AddAut α)`, and `α ≃o α`, plus the isomorphism `PaperLib.AddAut.unitsEndMulEquiv : (AddMonoid.End A)ˣ ≃* Multiplicative (AddAut A)`.
2. Dependent Hahn products `PaperLib.HahnProduct Γ A` over a partially ordered index set `Γ` with components `A γ`, consisting of dependent functions `f : ∀ γ, A γ` with partially well-ordered (`Set.IsPWO`) support, modeled as a `Subtype` with a `DFunLike` API, pointwise group structure, singleton embeddings `PaperLib.HahnProduct.single`, and identification with `HahnSeries` in the constant coefficient case (`PaperLib.HahnProduct.hahnSeriesAddEquiv`).
3. The canonical valuation `PaperLib.HahnProduct.val : PaperLib.HahnProduct Γ A → WithTop Γ` and nonzero valuation `PaperLib.HahnProduct.valUntop` when `Γ` is linearly ordered.
4. The Hahn sum subgroup `PaperLib.HahnProduct.hahnSumSubgroup Γ A` of finitely supported elements (isomorphic to `Π₀ γ, A γ` via `PaperLib.HahnProduct.hahnSumEquivDFinsupp`), Hahn groups `PaperLib.HahnProduct.IsHahnGroup G` (`PaperLib.HahnProduct.hahnSumSubgroup Γ A ≤ G`), valuation-preserving equivalences `PaperLib.HahnProduct.IsValPresEquiv`, the subgroup `PaperLib.HahnProduct.valAutSubgroup G` of valuation-preserving automorphisms, and the induced rank-automorphism homomorphism `PaperLib.HahnProduct.valAutRankHom`.
5. Concrete separating witnesses showing `PaperLib.HahnProduct.hahnSumSubgroup ℕ (fun _ ↦ ℤ) < ⊤`, nontriviality of `PaperLib.HahnProduct.valAutSubgroup`, and `PaperLib.HahnProduct.addSubgroup ℤ (fun _ ↦ ℤ) < ⊤`.

**Main declarations**

- `PaperLib.OrderMonoidIso.instGroup`, `PaperLib.OrderMonoidIso.one_def`, `PaperLib.OrderMonoidIso.mul_def`, `PaperLib.OrderMonoidIso.inv_def`, `PaperLib.OrderMonoidIso.coe_one`, `PaperLib.OrderMonoidIso.coe_mul`, `PaperLib.OrderMonoidIso.coe_inv`, `PaperLib.OrderMonoidIso.one_apply`, `PaperLib.OrderMonoidIso.mul_apply`, `PaperLib.OrderMonoidIso.inv_apply`, `PaperLib.OrderMonoidIso.inv_apply_self`, `PaperLib.OrderMonoidIso.apply_inv_self`, `PaperLib.OrderMonoidIso.toMulEquivHom`, `PaperLib.OrderMonoidIso.toMulEquivHom_injective`, `PaperLib.OrderMonoidIso.toOrderIsoHom`, `PaperLib.OrderMonoidIso.toOrderIsoHom_injective`.
- `PaperLib.OrderAddMonoidIso.instGroup`, `PaperLib.OrderAddMonoidIso.one_def`, `PaperLib.OrderAddMonoidIso.mul_def`, `PaperLib.OrderAddMonoidIso.inv_def`, `PaperLib.OrderAddMonoidIso.coe_one`, `PaperLib.OrderAddMonoidIso.coe_mul`, `PaperLib.OrderAddMonoidIso.coe_inv`, `PaperLib.OrderAddMonoidIso.one_apply`, `PaperLib.OrderAddMonoidIso.mul_apply`, `PaperLib.OrderAddMonoidIso.inv_apply`, `PaperLib.OrderAddMonoidIso.inv_apply_self`, `PaperLib.OrderAddMonoidIso.apply_inv_self`, `PaperLib.OrderAddMonoidIso.toAddAutHom`, `PaperLib.OrderAddMonoidIso.toAddAutHom_injective`, `PaperLib.OrderAddMonoidIso.toOrderIsoHom`, `PaperLib.OrderAddMonoidIso.toOrderIsoHom_injective`.
- `PaperLib.AddAut.unitsEndMulEquiv`.
- `PaperLib.HahnProduct`, `PaperLib.HahnProduct.mk`, `PaperLib.HahnProduct.support`, `PaperLib.HahnProduct.single`, `PaperLib.HahnProduct.singleAddHom`, `PaperLib.HahnProduct.toPiHom`, `PaperLib.HahnProduct.addSubgroup`, `PaperLib.HahnProduct.addSubgroupEquiv`, `PaperLib.HahnProduct.hahnSeriesAddEquiv`.
- `PaperLib.HahnProduct.val`, `PaperLib.HahnProduct.valUntop`.
- `PaperLib.HahnProduct.hahnSumSubgroup`, `PaperLib.HahnProduct.hahnSumEquivDFinsupp`, `PaperLib.HahnProduct.IsHahnGroup`, `PaperLib.HahnProduct.IsHahnGroup.val_surjective`.
- `PaperLib.HahnProduct.IsValPresEquiv`, `PaperLib.HahnProduct.IsValPresEquiv.rankIso`, `PaperLib.HahnProduct.isValPresEquiv_rank_unique`, `PaperLib.HahnProduct.isValPresEquiv_iff_val_le_iff`, `PaperLib.HahnProduct.valAutSubgroup`, `PaperLib.HahnProduct.mem_valAutSubgroup_iff_val_le_iff`, `PaperLib.HahnProduct.valAutRankHom`, `PaperLib.HahnProduct.hahnSumSubgroup_lt_top_nat_int`, `PaperLib.HahnProduct.exists_ne_one_valAutRankHom_eq_one`, `PaperLib.HahnProduct.addSubgroup_lt_top_int_int`.

**Sources**: [Kuhlmann 1999](https://doi.org/10.1090/fim/012), *Ordered Exponential Fields*


### Lexicographic Order and Order-Preserving Automorphisms on Hahn Groups

`PaperLib.GroupTheory.Automorphism.HahnGroup.LexOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/HahnGroup/LexOrder.lean) · 22 public theorems · 6 definitions · 510 lines

This module equips `Lex (PaperLib.HahnProduct Γ A)` with its canonical lexicographic partial, linear, and ordered additive group structures over a linearly ordered index set `Γ` with ordered components `A γ`, establishes valuation-and-leading-entry characterizations of positivity and absolute value, identifies `Lex R⟦Γ⟧` with `Lex (PaperLib.HahnProduct Γ (fun _ ↦ R))`, transfers the lexicographic order to subgroups `G ≤ PaperLib.HahnProduct Γ A` via `PaperLib.HahnProduct.lexSubgroup`, and defines the subgroup `PaperLib.HahnProduct.oAutSubgroup G ≤ Multiplicative (AddAut G)` of order-preserving automorphisms.

**Main declarations**

- `PaperLib.HahnProduct.toLexAddEquiv`
- `PaperLib.HahnProduct.instPartialOrderLex`, `PaperLib.HahnProduct.lex_lt_iff`, `PaperLib.HahnProduct.lex_le_iff`
- `PaperLib.HahnProduct.instLinearOrderLex`, `PaperLib.HahnProduct.pos_iff_apply_valUntop_pos`, `PaperLib.HahnProduct.pos_iff_exists_valUntop_pos`, `PaperLib.HahnProduct.neg_iff_apply_valUntop_neg`
- `PaperLib.HahnProduct.instIsOrderedAddMonoidLex`, `PaperLib.HahnProduct.support_abs_lex`, `PaperLib.HahnProduct.val_abs_lex`, `PaperLib.HahnProduct.apply_valUntop_abs_lex`, `PaperLib.HahnProduct.abs_lex_lt_of_val_lt`
- `PaperLib.HahnProduct.hahnSeriesLexOrderAddEquiv`
- `PaperLib.HahnProduct.lexSubgroup`, `PaperLib.HahnProduct.mem_lexSubgroup_iff`, `PaperLib.HahnProduct.lexSubgroupEquiv`
- `PaperLib.HahnProduct.oAutSubgroup`, `PaperLib.HahnProduct.mem_oAutSubgroup_iff`, `PaperLib.HahnProduct.mem_oAutSubgroup_iff_pos`, `PaperLib.HahnProduct.oAutSubgroupMulEquivOrderAddMonoidIso`

**Sources**: [Kuhlmann 1999](https://doi.org/10.1090/fim/012), *Ordered Exponential Fields*


### Homogeneous Automorphisms of Coset Spaces and Crossed Nonabelian $H^1$ Exactness

`PaperLib.GroupTheory.Automorphism.HomogeneousOuter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/HomogeneousOuter.lean) · 35 public theorems · 18 definitions · 757 lines

For a subgroup $H \le G$, the group of $G$-equivariant automorphisms of the right coset space $H \backslash G$ is canonically opposite-isomorphic (and via inversion isomorphic) to the normalizer quotient $\mathcal{A}_H(G) \coloneqq N_G(H) / H$ (`PaperLib.Subgroup.homogeneousAut`). Conjugation in $N_G(H)$ induces a canonical homomorphism into outer automorphisms $\mathcal{A}_H(G) \to \mathrm{Out}(H)$ (`PaperLib.Subgroup.homogeneousOutHom`) whose kernel is canonically isomorphic to $Z_G(H) / (H \cap Z_G(H))$ (`PaperLib.Subgroup.centralizerQuotientEquivHomogeneousInnerAutKer`).

**Main definitions**

- `PaperLib.Subgroup.homogeneousAut`, `PaperLib.Subgroup.homogeneousAutMk`, `PaperLib.Subgroup.homogeneousOutHom`, `PaperLib.Subgroup.homogeneousInnerAutKer`, `PaperLib.Subgroup.homogeneousOutRange`: normalizer quotient $N_G(H) / H$ and its canonical outer automorphism representation into `MulAut.OutAut H`.
- `PaperLib.Subgroup.centralizerToHomogeneousInnerAutKer`, `PaperLib.Subgroup.centralizerQuotientEquivHomogeneousInnerAutKer`: canonical group isomorphism $Z_G(H) / (H \cap Z_G(H)) \simeq^\ast \ker(N_G(H)/H \to \mathrm{Out}(H))$.
- `PaperLib.Subgroup.homogeneousAutCongr`: functorial isomorphism of homogeneous automorphism groups under subgroup-preserving group equivalences.
- `PaperLib.Subgroup.threeCycleFinThree`, `PaperLib.Subgroup.rotThreePermSubgroup`: alternating $3$-cycle subgroup $A_3 \le S_3$ witnessing nontrivial outer automorphism range.
- `PaperLib.Subgroup.restrictAutAction`, `PaperLib.Subgroup.quotientAutAction`: restricted and quotient group-automorphism actions on a $\Gamma$-stable normal subgroup $K \trianglelefteq E$.
- `PaperLib.SemidirectProduct.CrossedH1`, `PaperLib.SemidirectProduct.CrossedH1.mk`, `PaperLib.SemidirectProduct.CrossedH1.map`, `PaperLib.SemidirectProduct.CrossedH1.connectingToSubgroup`: pointed nonabelian $1$-cohomology set $H^1(\Gamma, H)$, functorial pushforward, and connecting coboundary map.

**Main results**

- `PaperLib.Subgroup.mem_homogeneousInnerAutKer_mk_iff`: centralizer characterization of the inner homogeneous kernel.
- `PaperLib.Subgroup.homogeneousOutHom_homogeneousAutCongr`: compatibility of `PaperLib.Subgroup.homogeneousAutCongr` with `MulAut.OutAut.congr`.
- `PaperLib.Subgroup.nontrivial_homogeneousOutRange_rotThreePermSubgroup`: nontriviality of the outer automorphism range for $A_3 \le S_3$.
- `PaperLib.SemidirectProduct.CrossedH1.mk_eq_one_iff`: triviality criterion in `PaperLib.SemidirectProduct.CrossedH1`.
- `PaperLib.SemidirectProduct.CrossedH1.connectingToSubgroup_mk`: representative formula for the connecting coboundary map.
- `PaperLib.SemidirectProduct.CrossedH1.map_subtype_eq_one_iff_exists_fixedQuotient`: exactness of $(E / K)^\Gamma \to H^1(\Gamma, K) \to H^1(\Gamma, E)$.
- `PaperLib.SemidirectProduct.CrossedH1.map_quotientMk_eq_one_iff_mem_range`: exactness of $H^1(\Gamma, K) \to H^1(\Gamma, E) \to H^1(\Gamma, E / K)$.
- `PaperLib.SemidirectProduct.CrossedH1.map_surjective_of_retraction`: surjectivity on $H^1$ under an equivariant group retraction.

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### General-Rank Nielsen--Whitehead Generation of $\mathrm{Aut}(F_g)$ and $\mathrm{Out}(F_g)$

`PaperLib.GroupTheory.Automorphism.NielsenGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/NielsenGeneration.lean) · 18 public theorems · 12 definitions · 801 lines

This module defines `FreeGroup.geometricWhiteheadGens` and `FreeGroup.geometricWhiteheadSubgroup` inside `MulAut (FreeGroup (Fin g))`, generated by all geometric Whitehead cut automorphisms ($2 \le |A| \le 2g - 2$) and all signed-permutation automorphisms. For every $g \ge 2$, we prove `FreeGroup.geometricWhiteheadSubgroup g = ⊤` via Lyndon--Schupp half-word lexicographic descent (reusing `TauCeti`'s common-prefix cancellation and power-length theorems), establish the normal-form factorization $\Psi = P_{\sigma, \varepsilon} \circ W(A_r, a_r) \circ \cdots \circ W(A_1, a_1)$ and generation of `MulAut.OutAut (FreeGroup (Fin g))`, and prove sharpness witnesses at ranks $g = 1$ and $g = 2$.

**Main declarations**

- `FreeGroup.geometricWhiteheadGens`, `FreeGroup.mem_geometricWhiteheadGens_iff`, `FreeGroup.geometricWhiteheadSubgroup`, `FreeGroup.whiteheadAut_mem_geometricWhiteheadSubgroup`, `FreeGroup.signedPermAut_mem_geometricWhiteheadSubgroup`, `FreeGroup.generatorInversion_mem_geometricWhiteheadSubgroup`: generating set and subgroup.
- `FreeGroup.mem_geometricWhiteheadSubgroup_iff_exists_factorization`, `FreeGroup.geometricWhiteheadSubgroup_eq_top`, `FreeGroup.mem_geometricWhiteheadSubgroup`, `FreeGroup.exists_signedPermAut_mul_prod_whiteheadAut`, `FreeGroup.closure_outAut_geometricWhiteheadGens_eq_top`: normal-form and generation ($g \ge 2$).
- `FreeGroup.not_isGeometricWhiteheadCut_of_le_one`, `FreeGroup.not_exists_isGeometricWhiteheadCut_fin_one`, `FreeGroup.exists_signedPermAut_fin_one`, `FreeGroup.geometricWhiteheadSubgroup_fin_one_eq_top`, `FreeGroup.closure_isGeometricWhiteheadCut_fin_one_eq_bot`, `FreeGroup.generatorInversion_fin_one_ne_one`, `FreeGroup.nielsenMul_notMem_closure_signedPermAut_fin_two`: sharpness at $g = 1$ and $g = 2$.

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Nielsen 1924](https://doi.org/10.1007/bf01556078), *Die Isomorphismengruppe der freien Gruppen*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Normal Endomorphisms, Fitting's Lemma, and Stem Groups

`PaperLib.GroupTheory.Automorphism.NormalEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/NormalEndomorphism.lean) · 29 public theorems · 3 definitions · 425 lines

This module formalizes normal endomorphisms of monoids and groups, Fitting's decomposition lemma under the maximal and minimal conditions on normal subgroups, and Philip Hall's class of stem groups ($Z(G) \le [G, G]$). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MonoidHom.IsNormalEndomorphism`: predicate for a monoid endomorphism commuting with conjugation by every unit.
- `Group.IsStem`: predicate for a group whose center is contained in its derived subgroup.

**Main results**

- `MonoidHom.isNormalEndomorphism_iff`, `MonoidHom.isNormalEndomorphism_iff_group`, `MonoidHom.isNormalEndomorphism_iff_comp_conj`: characterizations of normal endomorphisms.
- `MonoidHom.IsNormalEndomorphism.id`, `MonoidHom.IsNormalEndomorphism.one`, `MonoidHom.IsNormalEndomorphism.comp`, `MonoidHom.IsNormalEndomorphism.pow`, `MonoidHom.IsNormalEndomorphism.of_range_le_center`, `MonoidHom.IsNormalEndomorphism.normal_range`, `MonoidHom.IsNormalEndomorphism.normal_range_pow`, `MonoidHom.IsNormalEndomorphism.commutatorElement_left`, `MonoidHom.IsNormalEndomorphism.commutatorElement_right`, `MonoidHom.IsNormalEndomorphism.pow_two_commutatorElement`, `MonoidHom.IsNormalEndomorphism.pow_two_eq_self_on_commutator`: basic closure, range-normality, and commutator identities for normal endomorphisms.
- `MonoidHom.IsNormalEndomorphism.exists_pow_range_eq_and_ker_eq_and_compl`: Fitting's lemma for normal endomorphisms of groups satisfying Max-n (`WellFoundedGT (PaperLib.NormalSubgroup G)`) and Min-n (`WellFoundedLT (PaperLib.NormalSubgroup G)`).
- `Group.IsStem.mem_commutator_of_mem_center`, `Group.IsStem.of_center_eq_bot`, `Group.IsStem.of_mulEquiv`, `Group.IsStem.isStemExtension_quotientCenter`, `Group.IsStem.prod`: structural properties and closure of stem groups.
- `MonoidHom.isNormalEndomorphism_id_perm_fin_three`, `Equiv.Perm.not_isNormalEndomorphism_conj_swap_fin_three`, `QuaternionGroup.isStem_two`, `Multiplicative.not_isStem_zmod_two`: positive and negative witnesses.

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Fitting 1933](https://doi.org/10.1007/bf01448909), *Die Theorie der Automorphismenringe Abelscher Gruppen und ihr Analogon bei nicht kommutativen Gruppen*


### Cantor Interval Isomorphisms, Patching, and Bump Constructors on Aut(ℚ, &lt;)

`PaperLib.GroupTheory.Automorphism.OrderAutomorphism.CantorBumps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/OrderAutomorphism/CantorBumps.lean) · 44 public theorems · 25 definitions · 1,045 lines

This module develops conjugation on orbitals of arbitrary linearly ordered sets, convex extension and ordered-partition patching of order isomorphisms, Cantor back-and-forth interval isomorphisms on `ℚ`, explicit rational translations, interval bumps, and cofinal single-orbital automorphisms of `ℚ`, and interval-mapping / Dedekind-cut conjugators in $\mathrm{Aut}(\mathbb{Q}, <)$.

**Main definitions**

- `PaperLib.OrderIso.conjOrbitalEquiv`, `PaperLib.OrderIso.conjNontrivialOrbitalEquiv`
- `PaperLib.OrderIso.extendOrderIso`, `PaperLib.OrderIso.patchOrderIso`, `PaperLib.OrderIso.subtypeOrderIsoCongr`
- `PaperLib.OrderIso.ratIooEquiv`, `PaperLib.OrderIso.ratIioEquiv`, `PaperLib.OrderIso.ratIoiEquiv`, `PaperLib.OrderIso.ratIooIso`, `PaperLib.OrderIso.ratIioIso`, `PaperLib.OrderIso.ratIoiIso`, `PaperLib.OrderIso.ratIcoIoo`, `PaperLib.OrderIso.ratIcoIso`
- `PaperLib.OrderIso.ratAdd`, `PaperLib.OrderIso.ratBumpIoo`, `PaperLib.OrderIso.ratCofinalLeft`, `PaperLib.OrderIso.ratCofinalRight`

**Main results**

- `PaperLib.OrderIso.conjOrbitalEquiv_mk`, `PaperLib.OrderIso.conjOrbitalEquiv_symm_mk`, `PaperLib.OrderIso.mem_conjOrbitalEquiv_iff`, `PaperLib.OrderIso.orbitalParity_conjOrbitalEquiv`, `PaperLib.OrderIso.conjNontrivialOrbitalEquiv_coe`
- `PaperLib.OrderIso.extendOrderIso_apply_of_mem`, `PaperLib.OrderIso.extendOrderIso_apply_of_notMem`, `PaperLib.OrderIso.patchOrderIso_apply_of_mem`
- `PaperLib.OrderIso.ratIooIso_spec`, `PaperLib.OrderIso.ratIioIso_spec`, `PaperLib.OrderIso.ratIoiIso_spec`, `PaperLib.OrderIso.ratIcoIso_left`, `PaperLib.OrderIso.ratIcoIso_symm_left`, `PaperLib.OrderIso.ratIcoIso_coe_Ioo`, `PaperLib.OrderIso.ratIcoIso_spec`
- `PaperLib.OrderIso.ratAdd_apply`, `PaperLib.OrderIso.ratAdd_symm_apply`, `PaperLib.OrderIso.ratAdd_zpow_apply`, `PaperLib.OrderIso.isCoterminal_ratAdd`, `PaperLib.OrderIso.isBump_ratAdd`
- `PaperLib.OrderIso.ratBumpIoo_apply_of_mem`, `PaperLib.OrderIso.ratBumpIoo_apply_of_notMem`, `PaperLib.OrderIso.lt_ratBumpIoo_of_mem`, `PaperLib.OrderIso.support_ratBumpIoo`, `PaperLib.OrderIso.isBump_ratBumpIoo`
- `PaperLib.OrderIso.ratCofinalLeft_apply_of_mem`, `PaperLib.OrderIso.ratCofinalLeft_apply_of_notMem`, `PaperLib.OrderIso.lt_ratCofinalLeft_of_mem`, `PaperLib.OrderIso.support_ratCofinalLeft`, `PaperLib.OrderIso.isCofinal_ratCofinalLeft`, `PaperLib.OrderIso.cofinalEndpoint_ratCofinalLeft`, `PaperLib.OrderIso.isBump_ratCofinalLeft`
- `PaperLib.OrderIso.ratCofinalRight_apply_of_mem`, `PaperLib.OrderIso.ratCofinalRight_apply_of_notMem`, `PaperLib.OrderIso.lt_ratCofinalRight_of_mem`, `PaperLib.OrderIso.support_ratCofinalRight`, `PaperLib.OrderIso.isCofinal_ratCofinalRight`, `PaperLib.OrderIso.cofinalEndpoint_ratCofinalRight`, `PaperLib.OrderIso.isBump_ratCofinalRight`
- `PaperLib.OrderIso.exists_ratConj_Ioo_disjoint`, `PaperLib.OrderIso.exists_ratConj_Ioo_within`, `PaperLib.OrderIso.exists_ratConj_cofinal_irrat`, `PaperLib.OrderIso.exists_ratConj_cofinal_disjoint`

**Literature-linked results**

- *theorem, close match* — Proves parity preservation of orbital conjugation, single-bump and cofinality properties of rational bumps, and existence of conjugators realizing prescribed interval and Dedekind-cut displacements in Aut(Q, &lt;). (9 declarations; Glass 1982; Holland 1963)

**Sources**: [Glass 1982](https://doi.org/10.1017/cbo9780511721243), *Ordered Permutation Groups*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Holland 1963](https://doi.org/10.1307/mmj/1028998976), *The lattice-ordered groups of automorphisms of an ordered set*


### Glass's Conjugacy Theorem and Double Centralizer of a Single Bump on Aut(ℚ, &lt;)

`PaperLib.GroupTheory.Automorphism.OrderAutomorphism.GlassConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/OrderAutomorphism/GlassConjugacy.lean) · 8 public theorems · 3 definitions · 757 lines

This module proves Glass's conjugacy classification theorem for $\mathrm{Aut}(\mathbb{Q}, <)$ (`ℚ ≃o ℚ`) in terms of parity-preserving order isomorphisms on the linearly ordered quotient of orbitals, its specialization to coterminal automorphisms via nontrivial orbitals, the double centralizer theorem identifying the bicommutant of any single-bump automorphism of `ℚ` with its cyclic subgroup `Subgroup.zpowers f`, and concrete conjugacy/non-conjugacy witnesses under standard Lean axioms.

**Main results**

- `PaperLib.OrderIso.isConj_iff_orbitalPattern`: two order automorphisms `f, h : ℚ ≃o ℚ` are conjugate in `ℚ ≃o ℚ` if and only if there is a parity-preserving order isomorphism `Orbital f ≃o Orbital h`.
- `PaperLib.OrderIso.exists_nontrivialOrbitalEquiv_of_isConj`: conjugate order automorphisms on any linear order have parity-preserving order-isomorphic `NontrivialOrbital`s.
- `PaperLib.OrderIso.isConj_iff_nontrivialOrbitalPattern_of_isCoterminal`: for coterminal `f, h : ℚ ≃o ℚ`, conjugacy is classified by parity-preserving order isomorphisms on `NontrivialOrbital`.
- `PaperLib.OrderIso.mem_doubleCentralizer_iff_mem_zpowers_of_isBump`: for a single-bump automorphism `f : ℚ ≃o ℚ`, an automorphism `k : ℚ ≃o ℚ` commutes with every element of the centralizer of `f` if and only if `k ∈ Subgroup.zpowers f`.
- `PaperLib.OrderIso.isConj_ratAdd_pos`, `PaperLib.OrderIso.isConj_ratAdd_one_two`, `PaperLib.OrderIso.not_isConj_ratAdd_one_inv`, `PaperLib.OrderIso.not_isConj_ratAdd_one_ratBumpIoo`: positive and negative conjugacy witnesses on `ℚ ≃o ℚ`.

**Literature-linked results**

- *theorem, exact match* — Proves Glass's conjugacy theorem in Aut(Q, &lt;) via parity-preserving order isomorphisms of orbitals, its coterminal specialization, and the double-centralizer theorem C(C(f)) = &lt;f> for single bumps. (7 declarations; Glass 1982; Holland 1963; McCleary 1973)

**Sources**: [Glass 1982](https://doi.org/10.1017/cbo9780511721243), *Ordered Permutation Groups*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Holland 1963](https://doi.org/10.1307/mmj/1028998976), *The lattice-ordered groups of automorphisms of an ordered set*; [McCleary 1973](https://doi.org/10.2140/pjm.1973.49.431), *o-primitive ordered permutation groups. II*


### Orbitals, Parity, Restrictions, and Bump Structure of Order Automorphisms

`PaperLib.GroupTheory.Automorphism.OrderAutomorphism.Orbitals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/OrderAutomorphism/Orbitals.lean) · 95 public theorems · 22 definitions · 1,423 lines

This module develops the orbital decomposition, parity classification, orbital restrictions, bump/coterminal/cofinal structure, and monoid unit-group isomorphisms for groups of order automorphisms $\mathrm{Aut}(\alpha, \le)$ (`α ≃o α`):

1. **Orbitals, Convexity, Parity, Linear Order, and Support (`namespace PaperLib.OrderIso`)**:
- The orbital equivalence relation `PaperLib.OrderIso.orbitalRel`, setoid `PaperLib.OrderIso.orbitalSetoid`, quotient `PaperLib.OrderIso.Orbital`, and `SetLike (PaperLib.OrderIso.Orbital f) α` membership API.
- Order-convexity of orbitals (`PaperLib.OrderIso.mem_orbital_of_le`, `PaperLib.OrderIso.ordConnected_orbital`).
- Three-valued parity `PaperLib.OrderIso.OrbitalParity` (`.pos`, `.neg`, `.zero`) and `PaperLib.OrderIso.orbitalParity`, with full universal and existential characterizations (`orbitalParity_eq_pos_iff`, `orbitalParity_eq_neg_iff`, `orbitalParity_eq_zero_iff`, and singleton collapse `eq_of_mem_orbital_of_parity_zero`).
- Induced `LinearOrder (PaperLib.OrderIso.Orbital f)` (`mk_lt_mk_iff`, `lt_of_mk_lt_mk`).
- Support `PaperLib.OrderIso.support` (`mem_support_iff`, `support_one`, `support_inv`, `support_conj`) and nontrivial orbitals `PaperLib.OrderIso.NontrivialOrbital` (`mem_support_iff_parity_ne_zero`).
2. **Orbital Restrictions and Positive/Negative Decomposition (`namespace PaperLib.OrderIso`)**:
- Restriction `PaperLib.OrderIso.restrictOrbitals` of `f : α ≃o α` to a predicate `P` on `Orbital f`, with evaluation, inverse, support (`support_restrictOrbitals`), disjointness-commutativity (`commute_restrictOrbitals`), complement factorization (`mul_restrictOrbitals_compl`), and the canonical bijection `orbitalRestrictOrbitalsEquiv` onto nontrivial orbitals.
- Canonical positive and negative parts `PaperLib.OrderIso.posPart` and `PaperLib.OrderIso.negPart`, with `posPart_mul_negPart`, `disjoint_support_posPart_negPart`, `commute_posPart_of_commute`, and `commute_negPart_of_commute`.
3. **Bumps, Coterminal Elements, and Cofinal Elements (`namespace PaperLib.OrderIso`)**:
- Single-orbital bumps `PaperLib.OrderIso.IsBump`, globally moving automorphisms `PaperLib.OrderIso.IsCoterminal`, and half-line supported automorphisms `PaperLib.OrderIso.IsCofinal` on `ℚ` with unique real endpoint `PaperLib.OrderIso.cofinalEndpoint` (`cofinalEndpoint_spec`, `eq_cofinalEndpoint`).
4. **Unit Group Isomorphisms (`PaperLib.OrderEmbedding.unitsMulEquiv`, `PaperLib.OrderHom.unitsMulEquiv`)**:
- Canonical group isomorphisms `Units (α ↪o α) ≃* (α ≃o α)` on linear orders and `Units (α →o α) ≃* (α ≃o α)` on partial orders.
5. **Canonical Witnesses on `ℤ` and `ℚ`**:
- Integer translation as a coterminal positive bump, and a two-bump piecewise-linear order automorphism of `ℚ` with nontrivial cofinal positive and negative parts.

**Main definitions**

- `PaperLib.OrderIso.orbitalRel`, `PaperLib.OrderIso.orbitalSetoid`, `PaperLib.OrderIso.Orbital`, `PaperLib.OrderIso.OrbitalParity`, `PaperLib.OrderIso.orbitalParity`, `PaperLib.OrderIso.instLinearOrderOrbital`, `PaperLib.OrderIso.support`, `PaperLib.OrderIso.NontrivialOrbital`
- `PaperLib.OrderIso.restrictOrbitals`, `PaperLib.OrderIso.orbitalRestrictOrbitalsEquiv`, `PaperLib.OrderIso.posPart`, `PaperLib.OrderIso.negPart`
- `PaperLib.OrderIso.IsBump`, `PaperLib.OrderIso.IsCoterminal`, `PaperLib.OrderIso.IsCofinal`, `PaperLib.OrderIso.cofinalEndpoint`
- `PaperLib.OrderEmbedding.unitsMulEquiv`, `PaperLib.OrderHom.unitsMulEquiv`

**Main results**

- `PaperLib.OrderIso.mem_orbital_of_le`, `PaperLib.OrderIso.ordConnected_orbital`, `PaperLib.OrderIso.orbitalParity_eq_pos_iff`, `PaperLib.OrderIso.orbitalParity_eq_neg_iff`, `PaperLib.OrderIso.orbitalParity_eq_zero_iff`, `PaperLib.OrderIso.eq_of_mem_orbital_of_parity_zero`
- `PaperLib.OrderIso.mk_lt_mk_iff`, `PaperLib.OrderIso.lt_of_mk_lt_mk`, `PaperLib.OrderIso.mem_support_iff`, `PaperLib.OrderIso.support_inv`, `PaperLib.OrderIso.support_conj`, `PaperLib.OrderIso.support_one`, `PaperLib.OrderIso.mem_support_iff_parity_ne_zero`
- `PaperLib.OrderIso.restrictOrbitals_apply_of_mem`, `PaperLib.OrderIso.restrictOrbitals_apply_of_notMem`, `PaperLib.OrderIso.support_restrictOrbitals`, `PaperLib.OrderIso.commute_restrictOrbitals`, `PaperLib.OrderIso.mul_restrictOrbitals_compl`, `PaperLib.OrderIso.posPart_mul_negPart`, `PaperLib.OrderIso.disjoint_support_posPart_negPart`, `PaperLib.OrderIso.commute_posPart_of_commute`, `PaperLib.OrderIso.commute_negPart_of_commute`
- `PaperLib.OrderIso.cofinalEndpoint_spec`, `PaperLib.OrderIso.eq_cofinalEndpoint`

**Literature-linked results**

- *theorem, close match* — Proves order-convexity of orbitals, commutativity on disjoint supports, positive-negative factorization f = f^+ * f^- in Aut(alpha, &lt;=), and uniqueness of Dedekind-cut endpoints for cofinal automorphisms of Q. (8 declarations; Holland 1963; Glass 1982)

**Sources**: [Glass 1982](https://doi.org/10.1017/cbo9780511721243), *Ordered Permutation Groups*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Holland 1963](https://doi.org/10.1307/mmj/1028998976), *The lattice-ordered groups of automorphisms of an ordered set*; [McCleary 1973](https://doi.org/10.2140/pjm.1973.49.431), *o-primitive ordered permutation groups. II*


### Outer Automorphisms, Characteristic Quotients, Outer Isomorphism Torsors, and Mapping Classes

`PaperLib.GroupTheory.Automorphism.Outer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/Outer.lean) · 93 public theorems · 21 definitions · 951 lines

This module develops characteristic quotient automorphisms, inner and outer automorphism exact sequences, canonical outer actions on centers, abelianizations, and central quotients, outer isomorphism right torsors, groupoid path-conjugation independence, and peripheral family-preserving mapping class subgroups, extending `TauCeti.GroupTheory.QuotientGroup.MulAut`, `TauCeti.Algebra.Group.Subgroup.Conjugates`, and `PaperLib.CategoryTheory.Equivalence.OuterAut`.

**Main declarations**

- `MulAut.mapQuotient_symm_mk`, `MulAut.mapQuotient_symm`, `MulAut.mem_ker_mapQuotient_iff_inv_mul_mem`: inverse evaluation and kernel of `mapQuotient`.
- `MulAut.mul_conj_mul_inv`, `MulAut.ker_conj_eq_center`, `MulAut.quotientCenterMulEquivInnerAut`, `MulAut.outAutMk`, `MulAut.outAutMk_eq_iff`, `MulAut.outAutMulEquivOfCommGroup`, `MulAut.abelianizationHom`: exact sequence and abelian case.
- `MulAut.OutAut.congr`, `MulAut.OutAut.toCenterAut`, `MulAut.OutAut.toAbelianizationAut`, `MulAut.OutAut.quotientCenterHom`: functoriality and canonical outer actions.
- `MulEquiv.OuterEquiv`, `MulEquiv.outerSetoid`, `MulEquiv.OuterIso`, `MulEquiv.OuterIso.selfEquivOutAut`, `MulEquiv.OuterIso.instMulActionMulOppositeOutAut`, `MulEquiv.OuterIso.existsUnique_smul_eq`, `CategoryTheory.Groupoid.pathConjMulEquiv`, `CategoryTheory.Groupoid.outerIso_pathConjMulEquiv_eq`: outer isomorphism torsors and groupoids.
- `MulAut.PreservesFamilyUpToConj`, `MulAut.familyPreservingSubgroup`, `MulAut.innerAut_le_familyPreservingSubgroup`, `MulAut.OutAut.familyPreservingSubgroup`, `MulEquiv.preservesFamilyUpToConj_iff`, `MulAut.exists_nontrivial_preservesFamilyUpToConj`, `MulAut.exists_nontrivial_not_preservesFamilyUpToConj`: peripheral mapping class subgroups.

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


### Virtual Torsion-Freeness of $\mathrm{Out}(F_n)$ (Baumslag--Taylor Theorem)

`PaperLib.GroupTheory.Automorphism.OuterVirtuallyTorsionFree.BaumslagTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/OuterVirtuallyTorsionFree/BaumslagTaylor.lean) · 46 public theorems · 16 definitions · 1,490 lines

This module proves the Baumslag--Taylor theorem (1968): for every rank $n \in \mathbb{N}$ (and more generally for every finite type $V$), the outer automorphism group $\mathrm{Out}(\mathrm{FreeGroup}(V))$ is virtually torsion-free (`PaperLib.Group.IsVirtuallyTorsionFree`), witnessed by the normal finite-index level-$3$ outer congruence kernel $\Gamma_{n, 3} = \ker(\mathrm{Out}(F_n) \to \mathrm{GL}_n(\mathbb{Z}/3\mathbb{Z}))$.

**Main definitions**

- `PaperLib.Group.IsVirtuallyTorsionFree`: `Prop`-valued class asserting that a group admits a finite-index torsion-free subgroup.
- `PaperLib.FreeGroup.abMatrixOf`, `PaperLib.FreeGroup.abGLHomOf`, `PaperLib.FreeGroup.outAbGLHomOf`, `PaperLib.FreeGroup.outAbGLHom`: the abelianization representation $\mathrm{Out}(\mathrm{FreeGroup}(V)) \to \mathrm{GL}_V(\mathbb{Z})$ for any finite type $V$ with decidable equality and its specialization to $F_n$.
- `PaperLib.FreeGroup.outModHom`, `PaperLib.FreeGroup.outModHomOf`, `PaperLib.FreeGroup.outCongruenceSubgroup`, `PaperLib.FreeGroup.outCongruenceSubgroupOf`: mod-$m$ outer abelianization homomorphisms and level-$m$ outer congruence subgroups $\Gamma_{n, m}$ and $\Gamma_{V, m}$.
- `PaperLib.FreeGroup.iaSubgroup`, `PaperLib.FreeGroup.ioSubgroup`: the Torelli automorphism subgroup $\mathrm{IA}(F(X)) = \ker(\mathrm{Aut}(F(X)) \to \mathrm{Aut}(F(X)^{\mathrm{ab}}))$ and outer Torelli subgroup $\mathrm{IO}_n$.

**Main results**

- `PaperLib.Group.isVirtuallyTorsionFree_iff_exists_normal`, `PaperLib.Group.isVirtuallyTorsionFree_iff_of_mulEquiv`: normal-core characterization and isomorphism invariance of virtual torsion-freeness.
- `PaperLib.FreeGroup.iInf_lowerCentralSeries_eq_bot`: Magnus's residual nilpotence theorem $\bigcap_{j \in \mathbb{N}} \gamma_j(F(X)) = \{1\}$ for arbitrary alphabets $X$.
- `PaperLib.FreeGroup.isMulTorsionFree_iaSubgroup`: torsion-freeness of $\mathrm{IA}(F(X))$ via lower central stability and the Magnus--Witt theorem.
- `PaperLib.FreeGroup.isMulTorsionFree_ioSubgroup`: Baumslag--Taylor torsion-freeness of $\mathrm{IO}_n$ via cyclic extension, Stallings' torsion-free splitting theorem (with almost-invariant cuts and Grushko's rank theorem), and Schreier's rank formula.
- `PaperLib.FreeGroup.isMulTorsionFree_outCongruenceSubgroup_three`, `PaperLib.FreeGroup.isVirtuallyTorsionFree_outAut_freeGroupFin`, `PaperLib.FreeGroup.isVirtuallyTorsionFree_outAut_freeGroup`, `PaperLib.FreeGroup.isMulTorsionFree_outCongruenceSubgroupOf_three`: virtual torsion-freeness of $\mathrm{Out}(F_n)$ and $\mathrm{Out}(\mathrm{FreeGroup}(V))$ via Minkowski's level-$3$ theorem.
- `PaperLib.FreeGroup.not_isMulTorsionFree_outAut_freeGroupFin`, `PaperLib.FreeGroup.not_isMulTorsionFree_outCongruenceSubgroup_two`, `PaperLib.FreeGroup.nontrivial_outCongruenceSubgroup_two`, `PaperLib.FreeGroup.nontrivial_outCongruenceSubgroup_three`, `PaperLib.FreeGroup.infinite_outCongruenceSubgroup_three`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Magnus's residual nilpotence theorem for arbitrary free groups FreeGroup X, lower central stability for IA-automorphisms, and torsion-freeness of IA(FreeGroup X) via the Magnus-Witt theorem. (5 declarations; Magnus 1935; Witt 1937; Magnus, Karrass & Solitar 1966)
- *theorem, exact match* — Baumslag-Taylor theorem: torsion-freeness of IO_n, torsion-freeness and finite index of the level-3 congruence subgroup Gamma_{n,3} and Gamma_{V,3}, virtual torsion-freeness of Out(FreeGroup V) for finite V, and sharpness witnesses at level 2 and n >= 2. (43 declarations; Baumslag & Taylor 1967; Stallings 1968; Serre 1980)

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Baumslag & Taylor 1967](https://doi.org/10.1007/bf02063216), *The centre of groups with one defining relator*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Witt 1937](https://doi.org/10.1515/crll.1937.177.152), *Treue Darstellung Liescher Ringe*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Weighted Rose-Norm Additivity, Submodularity, and Overlapping Whitehead Cut Reduction

`PaperLib.GroupTheory.Automorphism.OverlappingCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/OverlappingCut.lean) · 13 public theorems · 2 definitions · 634 lines

This module combines Hoare's cut-capacity formula (`FreeGroup.cyclicNorm_whiteheadAut_mk_eq`), turn-cut Boolean submodularity (`FreeGroup.turnCutCap_inter_add_compl_le`), and complement and geometricity properties of Whitehead cut automorphisms (`FreeGroup.roseNorm_trans_whiteheadAut_compl`, `FreeGroup.IsWhiteheadCut.isGeometric_of_roseNorm_ne`) to establish weighted rose-norm identities and the overlapping cut reduction principle on `MulAut (FreeGroup (Fin g))` (`g : ℕ`):

1. **Cyclic-to-rose norm transfer and disjoint additivity**: two-term `FreeGroup.cyclicNorm` bounds and identities lift to `FreeGroup.roseNorm` under pre-composition with any $\Phi \in \mathrm{Aut}(F_g)$ (`FreeGroup.roseNorm_add_le_of_cyclicNorm_add_le`, `FreeGroup.roseNorm_add_eq_of_cyclicNorm_add_eq`), yielding disjoint Whitehead `roseNorm` additivity (`FreeGroup.roseNorm_disjoint_whiteheadAut_add_eq`).
2. **Opposite-letter exchange closure and conservation**: for disjoint Whitehead cuts $(A, a)$ and $(B, b)$ with $\bar{a} \in B$ and $\bar{b} \in A$, $(B, \bar{a})$ and $(A, \bar{b})$ remain Whitehead cuts (and geometric when the ambient cuts are geometric) and conserve cyclic and rose norm sums (`FreeGroup.IsWhiteheadCut.bar_of_disjoint`, `FreeGroup.IsGeometricWhiteheadCut.bar_of_disjoint`, `FreeGroup.cyclicNorm_change_letter_add_eq`, `FreeGroup.roseNorm_change_letter_add_eq`).
3. **Submodular bounds and overlapping Whitehead cut reduction**: intersection and union-complement Whitehead cuts satisfy submodular cyclic and rose norm inequalities (`FreeGroup.cyclicNorm_submodular_le`, `FreeGroup.roseNorm_submodular_le`), implying `FreeGroup.exists_overlapping_whitehead_cut_lt`, with nontrivial genus-$3$ witnesses.

**Main declarations**

- `FreeGroup.roseNorm_add_le_of_cyclicNorm_add_le`, `FreeGroup.roseNorm_add_eq_of_cyclicNorm_add_eq`, `FreeGroup.roseNorm_disjoint_whiteheadAut_add_eq`
- `FreeGroup.IsWhiteheadCut.bar_of_disjoint`, `FreeGroup.IsGeometricWhiteheadCut.bar_of_disjoint`, `FreeGroup.cyclicNorm_change_letter_add_eq`, `FreeGroup.roseNorm_change_letter_add_eq`
- `FreeGroup.cyclicNorm_submodular_le`, `FreeGroup.roseNorm_submodular_le`, `FreeGroup.exists_overlapping_whitehead_cut_lt`
- `FreeGroup.roseNorm_disjoint_whiteheadAut_witness_fin_three`, `FreeGroup.roseNorm_change_letter_witness_fin_three`, `FreeGroup.overlapping_cut_submodular_witness_fin_three`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*; [Hoare 1979](https://doi.org/10.4153/cjm-1979-012-x), *Coinitial Graphs and Whitehead Automorphisms*; [Higgins & Lyndon 1974](https://doi.org/10.1112/jlms/s2-8.2.254), *Equivalence of Elements Under Automorphisms of a Free Group*


### Whitehead Peak Reduction, Greedy Rose-Norm Descent, and Outer Rose-Norm Descent

`PaperLib.GroupTheory.Automorphism.PeakReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/PeakReduction.lean) · 33 public theorems · 8 definitions · 957 lines

This module completes general-rank Whitehead peak reduction and greedy rose-norm descent on `MulAut (FreeGroup (Fin g))` and `MulAut.OutAut (FreeGroup (Fin g))`:

1. **Cyclic-norm integer powers, exponent-sum bounds, and rose-norm minimum**: `ℤ`-power scaling (`FreeGroup.cyclicNorm_zpow`), the abelianized $\ell^1$ bound (`FreeGroup.sum_natAbs_expSum_le_cyclicNorm`, `FreeGroup.two_le_cyclicNorm_of_expSum_ne_zero`), two-sided `MulAut.conj` invariance (`FreeGroup.roseNorm_conj_mul`, `FreeGroup.roseNorm_mul_conj`), and global minimality and equality characterization for $g \ge 2$ (`FreeGroup.roseNorm_refl_le`, `FreeGroup.roseNorm_eq_refl_iff`).
2. **Geometric Whitehead cut sequences and Whitehead Peak Reduction**: bundled cuts `FreeGroup.GeometricCut`, sequential actions `FreeGroup.applyGeometricCut` and `FreeGroup.applyGeometricCuts`, step-norm profiles `FreeGroup.geometricCutStepNorms`, `MulEquiv.OuterEquiv` invariance (`FreeGroup.outerEquiv_roseNorm_eq`), and Whitehead Peak Reduction (`FreeGroup.exists_whitehead_peak_bypass`).
3. **Greedy rose-norm descent on $\mathrm{Aut}(F_g)$ and $\mathrm{Out}(F_g)$**: greedy descent on `MulAut (FreeGroup (Fin g))` (`FreeGroup.exists_geometricWhiteheadCut_roseNorm_lt`, `FreeGroup.exists_geometricWhiteheadCut_roseNorm_mul_lt`), well-defined outer rose norm `MulAut.OutAut.roseNorm` on `MulAut.OutAut (FreeGroup (Fin g))`, minimal-locus characterization (`MulAut.OutAut.roseNorm_one_le`, `MulAut.OutAut.roseNorm_le_one_iff`, `MulAut.OutAut.roseNorm_eq_one_iff`), greedy outer descent (`MulAut.OutAut.exists_geometricWhiteheadCut_roseNorm_lt`), and witnesses in ranks $2$ and $3$.

**Main declarations**

- `FreeGroup.cyclicNorm_zpow`, `FreeGroup.sum_natAbs_expSum_le_cyclicNorm`, `FreeGroup.two_le_cyclicNorm_of_expSum_ne_zero`, `FreeGroup.roseNorm_conj_mul`, `FreeGroup.roseNorm_mul_conj`, `FreeGroup.roseNorm_refl_le`, `FreeGroup.roseNorm_eq_refl_iff`
- `FreeGroup.GeometricCut`, `FreeGroup.applyGeometricCut`, `FreeGroup.applyGeometricCuts`, `FreeGroup.geometricCutStepNorms`, `FreeGroup.outerEquiv_roseNorm_eq`, `FreeGroup.exists_whitehead_peak_bypass`
- `FreeGroup.exists_geometricWhiteheadCut_roseNorm_lt`, `FreeGroup.exists_geometricWhiteheadCut_roseNorm_mul_lt`
- `MulAut.OutAut.roseNorm`, `MulAut.OutAut.roseNorm_mk`, `MulAut.OutAut.roseNorm_outAutMk`, `MulAut.OutAut.roseNorm_one`, `MulAut.OutAut.roseNorm_one_le`, `MulAut.OutAut.roseNorm_le_one_iff`, `MulAut.OutAut.roseNorm_eq_one_iff`, `MulAut.OutAut.exists_geometricWhiteheadCut_roseNorm_lt`
- `FreeGroup.exists_nontrivial_whitehead_peak_bypass_fin_three`, `MulAut.OutAut.outAut_generatorInversion_fin_two_roseNorm_eq_one`, `MulAut.OutAut.outAut_nielsenMul_fin_two_roseNorm_gt_one`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*; [Higgins & Lyndon 1974](https://doi.org/10.1112/jlms/s2-8.2.254), *Equivalence of Elements Under Automorphisms of a Free Group*; [McCool 1974](https://doi.org/10.1112/jlms/s2-8.2.259), *A Presentation for the Automorphism Group of a Free Group of Finite Rank*; [Culler & Vogtmann 1986](https://doi.org/10.1007/bf01388734), *Moduli of graphs and automorphisms of free groups*


### Adelic Quasi-Endomorphism Ring Isomorphisms

`PaperLib.GroupTheory.Automorphism.QuasiHom.Adelic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuasiHom/Adelic.lean) · 56 public theorems · 29 definitions · 1,436 lines

Prime-localized quotient splitting (`PaperLib.Rat.LocalizedQuotient.prodAddEquivUnion`, `PaperLib.Rat.LocalizedQuotient.splitPrimeAddEquiv`, `PaperLib.Rat.LocalizedQuotient.directSumAddEquiv`, `PaperLib.Rat.LocalizedQuotient.ratModIntEquiv`), the restricted $p$-adic product ring isomorphism $\mathrm{QEnd}(T_P) \simeq \prod'_{p \in P} (\mathbb{Q}_p, \mathbb{Z}_p)$ for arbitrary prime sets $P$ and its finite-prime specialization, and Hermans's adelic quasi-endomorphism ring isomorphisms $\mathrm{QEnd}(\mathbb{Q}/\mathbb{Z}) \simeq \mathbb{A}_{\mathbb{Q}, f}$ and $\mathrm{QEnd}(\mathbb{Q}) \simeq \mathbb{R} \times \mathbb{A}_{\mathbb{Q}, f} \simeq \mathbb{A}_{\mathbb{Q}}$, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Rat.LocalizedQuotient.incl`, `PaperLib.Rat.LocalizedQuotient.ofPrufer`, `PaperLib.Rat.LocalizedQuotient.congrSet`, `PaperLib.Rat.LocalizedQuotient.prodAddEquivUnion`, `PaperLib.Rat.LocalizedQuotient.splitPrimeAddEquiv`, `PaperLib.Rat.LocalizedQuotient.directSumAddEquiv`, `PaperLib.Rat.LocalizedQuotient.ratModIntEquiv`
- `PaperLib.QuasiEnd.RestrictedPadicProd`, `PaperLib.QuasiEnd.localizedQuotientProj`, `PaperLib.QuasiEnd.localizedQuotientRingEquivRestrictedPadic`, `PaperLib.QuasiEnd.restrictedPadicProdEquivPi`, `PaperLib.QuasiEnd.localizedQuotientRingEquivPi`
- `PaperLib.QuasiEnd.restrictedPadicProdUnivEquivFiniteAdele`, `PaperLib.QuasiEnd.ratModIntRingEquivFiniteAdele`, `PaperLib.QuasiHom.ratEquivIntProdRatModInt`, `PaperLib.QuasiEnd.ratRingEquivRealProdFiniteAdele`, `PaperLib.QuasiEnd.ratRingEquivRealProdRestrictedPadic`, `PaperLib.QuasiEnd.ratRingEquivAdele`

**Main results**

- `PaperLib.QuasiHom.subsingleton_ratModInt_int`, `PaperLib.QuasiHom.subsingleton_int_ratModInt`
- `PaperLib.QuasiEnd.ratRingEquivAdele_mulLeft`, `PaperLib.QuasiEnd.nontrivial_ratModInt`, `PaperLib.QuasiEnd.nontrivial_rat`, `PaperLib.QuasiEnd.not_mem_range_coe_inv_prime`
- -:
- `\label{prop:gt-quasihom-adelic-splitting}`: `PaperLib.Rat.LocalizedQuotient.prodAddEquivUnion`, `PaperLib.Rat.LocalizedQuotient.splitPrimeAddEquiv`, `PaperLib.Rat.LocalizedQuotient.directSumAddEquiv`, `PaperLib.Rat.LocalizedQuotient.ratModIntEquiv`
- `\label{thm:gt-quasihom-adelic-restricted-prod}`: `PaperLib.QuasiEnd.RestrictedPadicProd`, `PaperLib.QuasiEnd.localizedQuotientProj`, `PaperLib.QuasiEnd.localizedQuotientRingEquivRestrictedPadic`, `PaperLib.QuasiEnd.restrictedPadicProdEquivPi`, `PaperLib.QuasiEnd.localizedQuotientRingEquivPi`
- `\label{thm:gt-quasihom-adelic-rat}`: `PaperLib.QuasiEnd.restrictedPadicProdUnivEquivFiniteAdele`, `PaperLib.QuasiEnd.ratModIntRingEquivFiniteAdele`, `PaperLib.QuasiHom.ratEquivIntProdRatModInt`, `PaperLib.QuasiHom.subsingleton_ratModInt_int`, `PaperLib.QuasiHom.subsingleton_int_ratModInt`, `PaperLib.QuasiEnd.ratRingEquivRealProdFiniteAdele`, `PaperLib.QuasiEnd.ratRingEquivRealProdRestrictedPadic`, `PaperLib.QuasiEnd.ratRingEquivAdele`, `PaperLib.QuasiEnd.ratRingEquivAdele_mulLeft`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Automorphism.QuasiHom.Adelic` covering prime-localized quotient splittings of torsion quotients Z[P^{-1}]/Z and adelic quasi-endomorphism ring isomorphisms QEnd(T_P) = prod'_{p in P}(Q_p, Z_p), QEnd(Q/Z) = A_{Q,f}, and QEnd(Q) = A_Q. (56 declarations; Fuchs 1970; Arnold 1982; A'Campo 2003; Arthan 2004)

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Arnold 1982](https://doi.org/10.1007/bfb0094245), *Finite Rank Torsion Free Abelian Groups and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [A'Campo 2003](https://arxiv.org/abs/math/0301015), *A natural construction for the real numbers*; [Arthan 2004](https://arxiv.org/abs/math/0405454), *The Eudoxus real numbers*


### Quasi-Homomorphisms and Quasi-Endomorphisms of Abelian Groups

`PaperLib.GroupTheory.Automorphism.QuasiHom.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuasiHom/Basic.lean) · 99 public theorems · 15 definitions · 904 lines

This module develops the foundational theory of almost-homomorphisms, almost-zero maps, quasi-homomorphisms, and quasi-endomorphism rings of additive commutative groups:

1. **Almost-homomorphisms (`PaperLib.AlmostHom`)**: Maps `f : A → B` between additive commutative groups whose coboundary defect set `f.defectSet := Set.range fun p : A × A ↦ f (p.1 + p.2) - f p.1 - f p.2` is finite, equipped with `FunLike`, `@[ext]`, pointwise `AddCommGroup` operations, identity `PaperLib.AlmostHom.id`, composition `PaperLib.AlmostHom.comp`, `PaperLib.AddMonoidHom.toAlmostHom`, and `PaperLib.AlmostHom.finite_image_sub_comp`.
2. **Almost-zero maps (`PaperLib.AlmostZero`) and quasi-homomorphisms (`PaperLib.QuasiHom`)**: The additive subgroup `PaperLib.AlmostZero A B ≤ PaperLib.AlmostHom A B` of finite-image almost-homomorphisms, closed under left and right composition (`PaperLib.AlmostZero.comp_left`, `PaperLib.AlmostZero.comp_right`), and the quotient `PaperLib.QuasiHom A B := PaperLib.AlmostHom A B ⧸ PaperLib.AlmostZero A B` with bilinear composition `PaperLib.QuasiHom.comp`, identity `PaperLib.QuasiHom.id`, `PaperLib.AddMonoidHom.toQuasiHom`, and triviality when either domain or codomain is finite.
3. **Quasi-endomorphism rings (`PaperLib.QuasiEnd`)**: The ring `PaperLib.QuasiEnd A := PaperLib.QuasiHom A A` with multiplication `PaperLib.QuasiHom.comp` and unit `PaperLib.QuasiHom.id A`, `PaperLib.AddMonoid.End.toQuasiEnd`, `PaperLib.AddEquiv.quasiEndRingEquiv`, and `PaperLib.QuasiEnd.subsingleton_iff_finite`.
4. **Integers and non-vacuity witnesses**: Bounded-defect and bounded-image equivalences on `ℤ`, together with `PaperLib.QuasiEnd.nontrivial_int`, `PaperLib.QuasiEnd.subsingleton_zmod_two`, and `PaperLib.AlmostHom.not_exists_sq_int`.

**Main definitions**

- `PaperLib.AlmostHom`, `PaperLib.AlmostHom.defectSet`, `PaperLib.AlmostHom.id`, `PaperLib.AlmostHom.comp`, `PaperLib.AddMonoidHom.toAlmostHom`, `PaperLib.AlmostHom.ofNearEndomorphism`
- `PaperLib.AlmostZero`, `PaperLib.QuasiHom`, `PaperLib.QuasiHom.mk`, `PaperLib.QuasiHom.id`, `PaperLib.QuasiHom.comp`, `PaperLib.AddMonoidHom.toQuasiHom`
- `PaperLib.QuasiEnd`, `PaperLib.AddMonoid.End.toQuasiEnd`, `PaperLib.AddEquiv.quasiEndRingEquiv`

**Main results**

- `PaperLib.AlmostHom.neg_map_zero_mem_defectSet`, `PaperLib.AlmostHom.map_succ_nsmul_sub_mem`, `PaperLib.AlmostHom.defectSet_comp_subset`, `PaperLib.AlmostHom.finite_image_sub_comp`
- `PaperLib.AlmostZero.mem_iff`, `PaperLib.AlmostZero.comp_left`, `PaperLib.AlmostZero.comp_right`, `PaperLib.QuasiHom.subsingleton_of_finite_dom`, `PaperLib.QuasiHom.subsingleton_of_finite_cod`
- `PaperLib.QuasiEnd.zsmul_id_mul`, `PaperLib.QuasiEnd.mul_zsmul_id`, `PaperLib.QuasiEnd.subsingleton_of_finite`, `PaperLib.QuasiEnd.finite_of_subsingleton`, `PaperLib.QuasiEnd.subsingleton_iff_finite`
- `PaperLib.AlmostHom.isNearEndomorphism_iff`, `PaperLib.AlmostHom.isNearEndomorphism_le_iff`, `PaperLib.AlmostZero.int_iff_bounded`, `PaperLib.AlmostZero.int_iff_bounded_le`, `PaperLib.AlmostZero.mem_int_iff_bounded`, `PaperLib.AlmostZero.mem_int_iff_bounded_le`, `PaperLib.QuasiEnd.nontrivial_int`, `PaperLib.QuasiEnd.subsingleton_zmod_two`, `PaperLib.AlmostHom.not_exists_sq_int`
- -:
- `\label{def:gt-quasihom-basic-def}`: `PaperLib.AlmostHom`, `PaperLib.AlmostHom.defectSet`, `PaperLib.AlmostHom.instAddCommGroup`, `PaperLib.AlmostHom.id`, `PaperLib.AlmostHom.comp`, `PaperLib.AddMonoidHom.toAlmostHom`, `PaperLib.AlmostZero`, `PaperLib.AlmostZero.mem_iff`, `PaperLib.AlmostZero.comp_left`, `PaperLib.AlmostZero.comp_right`, `PaperLib.QuasiHom`, `PaperLib.QuasiHom.quotient_def`, `PaperLib.QuasiHom.mk`, `PaperLib.QuasiHom.id`, `PaperLib.QuasiHom.comp`, `PaperLib.AddMonoidHom.toQuasiHom`
- `\label{prop:gt-quasihom-basic-ring-and-finite}`: `PaperLib.AlmostHom.neg_map_zero_mem_defectSet`, `PaperLib.AlmostHom.map_succ_nsmul_sub_mem`, `PaperLib.AlmostHom.defectSet_comp_subset`, `PaperLib.QuasiEnd`, `PaperLib.QuasiEnd.instRing`, `PaperLib.QuasiEnd.zsmul_id_mul`, `PaperLib.QuasiEnd.mul_zsmul_id`, `PaperLib.AddMonoid.End.toQuasiEnd`, `PaperLib.AddEquiv.quasiEndRingEquiv`, `PaperLib.QuasiHom.subsingleton_of_finite_dom`, `PaperLib.QuasiHom.subsingleton_of_finite_cod`, `PaperLib.QuasiEnd.subsingleton_of_finite`, `PaperLib.QuasiEnd.finite_of_subsingleton`, `PaperLib.QuasiEnd.subsingleton_iff_finite`, `PaperLib.QuasiEnd.nontrivial_int`, `PaperLib.QuasiEnd.subsingleton_zmod_two`
- `\label{prop:gt-quasihom-basic-int-bound}`: `PaperLib.AlmostHom.isNearEndomorphism_iff`, `PaperLib.AlmostHom.isNearEndomorphism_le_iff`, `PaperLib.AlmostZero.int_iff_bounded`, `PaperLib.AlmostZero.int_iff_bounded_le`, `PaperLib.AlmostHom.exists_abs_defect_lt`, `PaperLib.AlmostHom.exists_abs_defect_le`
- `\label{ex:gt-quasihom-basic-nonexample}`: `PaperLib.AlmostHom.not_exists_sq_int`, `PaperLib.QuasiEnd.nontrivial_int`, `PaperLib.QuasiEnd.subsingleton_zmod_two`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Automorphism.QuasiHom.Basic` covering foundational theory of finite-defect almost-homomorphisms, finite-image almost-zero maps, quotient quasi-homomorphism groups, and unital quasi-endomorphism rings of abelian groups. (99 declarations; Fuchs 1970; Arnold 1982; Lang 2002)

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Arnold 1982](https://doi.org/10.1007/bfb0094245), *Finite Rank Torsion Free Abelian Groups and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### The Preadditive Category `QAb`, Finite Biproducts, and Block-Diagonal Splitting

`PaperLib.GroupTheory.Automorphism.QuasiHom.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuasiHom/Category.lean) · 76 public theorems · 18 definitions · 808 lines

Preadditive category `PaperLib.QAb` of abelian groups modulo almost-zero maps, characterization of zero objects (`IsZero X ↔ Finite X`), explicit finite biproducts, and block/matrix splitting theorems.

**Main definitions**

- `PaperLib.QAb`, `PaperLib.QAb.of`, `PaperLib.QAb.instCategory`, `PaperLib.QAb.instPreadditive`, `PaperLib.QAb.instHasZeroObject`, `PaperLib.QAb.binaryBicone`, `PaperLib.QAb.isBilimitBinaryBicone`, `PaperLib.QAb.instHasBinaryBiproducts`, `PaperLib.QAb.biprodIsoProd`, `PaperLib.QAb.piBicone`, `PaperLib.QAb.isBilimitPiBicone`, `PaperLib.QAb.instHasFiniteBiproducts`, `PaperLib.QAb.biproductIsoPi`
- `PaperLib.AddCommGrpCat.toQAb`, `PaperLib.AddCommGrpCat.instAdditiveToQAb`
- `PaperLib.QuasiHom.piProj`, `PaperLib.QuasiHom.piSingle`
- `PaperLib.QuasiEnd.congrIso`, `PaperLib.QuasiEnd.BlockMatrixRing`, `PaperLib.QuasiEnd.prodMatrixRingEquiv`, `PaperLib.QuasiEnd.prodRingEquivOfSubsingleton`, `PaperLib.QuasiEnd.piRingEquivOfSubsingleton`, `PaperLib.QuasiEnd.matrixRingEquiv`, `PaperLib.QuasiEnd.prodRingEquivIntZModTwo`

**Main results**

- `PaperLib.QAb.isZero_iff_finite`, `PaperLib.AddCommGrpCat.isZero_toQAb_iff`
- `PaperLib.QuasiHom.comp_sum`, `PaperLib.QuasiHom.sum_comp`, `PaperLib.QuasiHom.sum_piSingle_comp_piProj`, `PaperLib.QuasiHom.piProj_comp_sum_piSingle`, `PaperLib.QuasiHom.sum_comp_piProj_comp_piSingle`
- `PaperLib.QuasiEnd.prodMatrixRingEquiv_symm_mk`, `PaperLib.QuasiEnd.pi_comp_decomp`, `PaperLib.QuasiEnd.pi_entry_mul`
- `PaperLib.QAb.exists_nontrivial_non_isZero_and_isZero`, `PaperLib.QuasiEnd.nontrivial_prod_int_zmod_two`, `PaperLib.QuasiHom.not_subsingleton_int_int`, `PaperLib.QuasiEnd.exists_noncomm_int_prod_int`
- - (`\label{sec:gt-quasihom-category}`):
- `\label{thm:gt-quasihom-category-splitting}`(a)--(d): `PaperLib.QAb`, `PaperLib.AddCommGrpCat.toQAb`, `PaperLib.QAb.isZero_iff_finite`, `PaperLib.QAb.instHasZeroObject`, `PaperLib.QAb.binaryBicone`, `PaperLib.QAb.biprodIsoProd`, `PaperLib.QAb.piBicone`, `PaperLib.QAb.biproductIsoPi`, `PaperLib.QuasiEnd.BlockMatrixRing`, `PaperLib.QuasiEnd.prodMatrixRingEquiv`, `PaperLib.QuasiEnd.prodRingEquivOfSubsingleton`, `PaperLib.QuasiEnd.piRingEquivOfSubsingleton`, `PaperLib.QuasiEnd.congrIso`
- `\label{cor:gt-quasihom-category-matrix-powers}`: `PaperLib.QuasiEnd.matrixRingEquiv`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Automorphism.QuasiHom.Category` covering the preadditive category QAb of abelian groups modulo almost-zero maps, zero-object characterization via finiteness, finite biproducts, and block-matrix endomorphism ring splittings. (80 declarations; Mac Lane 1971; Riehl 2017; Arnold 1982)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*; [Arnold 1982](https://doi.org/10.1007/bfb0094245), *Finite Rank Torsion Free Abelian Groups and Rings*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*


### The Eudoxus Reals as Quasi-Endomorphisms of `ℤ`

`PaperLib.GroupTheory.Automorphism.QuasiHom.Eudoxus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuasiHom/Eudoxus.lean) · 70 public theorems · 11 definitions · 1,142 lines

Complete Archimedean ordered field structure constructed intrinsically on `PaperLib.QuasiEnd ℤ` (without presupposing `ℝ`), and unique ordered ring isomorphism `PaperLib.QuasiEnd ℤ ≃+*o ℝ` via asymptotic slope.

**Main definitions**

- `PaperLib.AlmostHom.ofOddNat`, `PaperLib.AlmostHom.oddRep`, `PaperLib.AlmostHom.IsPositiveInt`, `PaperLib.AlmostHom.posInv`, `PaperLib.AlmostHom.floorMul`, `PaperLib.AlmostHom.slopeLimit`
- `PaperLib.QuasiEnd.instCommRingInt`, `PaperLib.QuasiEnd.IsPositiveInt`, `PaperLib.QuasiEnd.instLinearOrderInt`, `PaperLib.QuasiEnd.instFieldInt`, `PaperLib.QuasiEnd.intFloor`, `PaperLib.QuasiEnd.arthanSup`, `PaperLib.QuasiEnd.instConditionallyCompleteLinearOrderInt`, `PaperLib.QuasiEnd.slopeOrderRingIso`

**Main results**

- `PaperLib.AlmostHom.abs_zero_le`, `PaperLib.AlmostHom.abs_add_neg_le`, `PaperLib.AlmostHom.abs_nsmul_sub_le`, `PaperLib.AlmostHom.abs_zsmul_sub_le`, `PaperLib.AlmostHom.abs_cross_mul_sub_le`, `PaperLib.AlmostHom.abs_apply_le`, `PaperLib.AlmostHom.abs_defect_le_of_odd`
- `PaperLib.QuasiEnd.mul_comm_int`, `PaperLib.AlmostHom.isPositiveInt_iff_exists_gt_bound`, `PaperLib.AlmostHom.isPositiveInt_iff_infinite_pos_values`, `PaperLib.AlmostHom.isPositiveInt_iff_infinite_nat_pos`
- `PaperLib.QuasiEnd.trichotomy_int`, `PaperLib.QuasiEnd.instIsStrictOrderedRingInt`, `PaperLib.QuasiEnd.le_iff_bddAbove_sub_nat`, `PaperLib.QuasiEnd.instArchimedeanInt`, `PaperLib.QuasiEnd.isLUB_arthanSup`, `PaperLib.QuasiEnd.sSup_eq_mk_arthanSup`
- `PaperLib.AlmostHom.tendsto_div_slopeLimit`, `PaperLib.AlmostHom.abs_sub_mul_slopeLimit_le`, `PaperLib.AlmostHom.slopeLimit_eq_zero_iff`, `PaperLib.AlmostHom.slopeLimit_floorMul`, `PaperLib.QuasiEnd.unique_orderRingHom_real`, `PaperLib.QuasiEnd.unique_orderRingIso_real`
- - (`\label{sec:gt-quasihom-eudoxus}`):
- `\label{def:gt-quasihom-eudoxus-positive}`: `PaperLib.AlmostHom.IsPositiveInt`, `PaperLib.QuasiEnd.IsPositiveInt`, `PaperLib.QuasiEnd.instLinearOrderInt`
- `\label{lem:gt-quasihom-eudoxus-trichotomy}`: `PaperLib.QuasiEnd.mul_comm_int`, `PaperLib.QuasiEnd.instCommRingInt`, `PaperLib.AlmostHom.isPositiveInt_iff_exists_gt_bound`, `PaperLib.QuasiEnd.trichotomy_int`, `PaperLib.QuasiEnd.instIsStrictOrderedRingInt`, `PaperLib.AlmostHom.not_neg_isPositiveInt_iff_forall_ge`, `PaperLib.AlmostHom.not_neg_isPositiveInt_iff_bddBelow_nat`
- `\label{thm:gt-quasihom-eudoxus-complete-field}`: `PaperLib.AlmostHom.abs_zero_le`, `PaperLib.AlmostHom.abs_add_neg_le`, `PaperLib.AlmostHom.abs_nsmul_sub_le`, `PaperLib.AlmostHom.abs_zsmul_sub_le`, `PaperLib.AlmostHom.abs_cross_mul_sub_le`, `PaperLib.AlmostHom.abs_cross_mul_sub_le_int`, `PaperLib.AlmostHom.abs_apply_le`, `PaperLib.AlmostHom.abs_defect_le_of_odd`, `PaperLib.AlmostHom.ofOddNat`, `PaperLib.AlmostHom.oddRep`, `PaperLib.AlmostHom.floorMul`, `PaperLib.AlmostHom.posInv`, `PaperLib.QuasiEnd.instFieldInt`, `PaperLib.QuasiEnd.instArchimedeanInt`, `PaperLib.QuasiEnd.intFloor`, `PaperLib.QuasiEnd.arthanSup`, `PaperLib.QuasiEnd.instConditionallyCompleteLinearOrderInt`, `PaperLib.AlmostHom.slopeLimit`, `PaperLib.AlmostHom.tendsto_div_slopeLimit`, `PaperLib.AlmostHom.abs_sub_mul_slopeLimit_le`, `PaperLib.AlmostHom.slopeLimit_eq_zero_iff`, `PaperLib.AlmostHom.slopeLimit_floorMul`, `PaperLib.QuasiEnd.slopeOrderRingIso`, `PaperLib.QuasiEnd.unique_orderRingHom_real`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Automorphism.QuasiHom.Eudoxus` covering intrinsic complete Archimedean ordered field structure on the Eudoxus reals QEnd(Z) and unique ordered ring isomorphism QEnd(Z) = R via asymptotic slope. (72 declarations; A'Campo 2003; A'Campo 2021; Arthan 2004)

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [A'Campo 2003](https://arxiv.org/abs/math/0301015), *A natural construction for the real numbers*; [A'Campo 2021](https://doi.org/10.4171/em/455), *A natural construction for the real numbers*; [Arthan 2004](https://arxiv.org/abs/math/0405454), *The Eudoxus real numbers*


### Quasi-Endomorphisms of Prüfer Groups, Prime-Localized Quotients, and $p$-adic Fields

`PaperLib.GroupTheory.Automorphism.QuasiHom.Prufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuasiHom/Prufer.lean) · 69 public theorems · 17 definitions · 952 lines

Prime-localized quotients $T_J = \mathbb{Z}[J^{-1}] / \mathbb{Z}$ (`PaperLib.Rat.LocalizedQuotient`), fractional-part representatives and division sections, the endomorphism ring isomorphism $\mathrm{End}(\mathbb{Z}(p^\infty)) \simeq \mathbb{Z}_p$, Hermans's quasi-endomorphism ring isomorphism $\mathrm{QEnd}(\mathbb{Z}(p^\infty)) \simeq \mathbb{Q}_p$, and disjoint-prime quasi-homomorphism vanishing $\mathrm{QHom}(T_{J_1}, T_{J_2}) = 0$.

**Main definitions**

- `PaperLib.Rat.LocalizedQuotient`, `PaperLib.Rat.LocalizedQuotient.mk`, `PaperLib.Rat.LocalizedQuotient.pruferAddEquiv`: prime-localized quotient $\mathbb{Z}[J^{-1}] / \mathbb{Z}$ and `Rat.PruferGroup p` equivalence.
- `PaperLib.Rat.LocalizedQuotient.fracPart`, `PaperLib.Rat.LocalizedQuotient.divSection`: fractional-part representatives and division sections $\sigma_L$.
- `PaperLib.Rat.PruferGroup.endResidue`, `PaperLib.Rat.PruferGroup.endToInverseLimit`, `PaperLib.Rat.PruferGroup.inverseLimitToEnd`, `PaperLib.Rat.PruferGroup.endRingEquivInverseLimit`, `PaperLib.Rat.PruferGroup.endRingEquivPadicInt`: $\mathrm{End}(\mathbb{Z}(p^\infty)) \simeq \varprojlim_n \mathbb{Z}/p^n\mathbb{Z}$ and $\mathbb{Z}_p$.
- `PaperLib.Rat.PruferGroup.quasiDivP`, `PaperLib.Rat.PruferGroup.padicIntToQuasiEnd`, `PaperLib.Rat.PruferGroup.padicDenExp`, `PaperLib.Rat.PruferGroup.padicNum`, `PaperLib.Rat.PruferGroup.padicToQuasiEnd`, `PaperLib.Rat.PruferGroup.quasiEndRingEquivPadic`: Hermans's theorem $\mathrm{QEnd}(\mathbb{Z}(p^\infty)) \simeq \mathbb{Q}_p$.

**Main results**

- `PaperLib.Rat.LocalizedQuotient.defectSet_divSection_subset`, `PaperLib.Rat.LocalizedQuotient.nsmul_comp_divSection`, `PaperLib.Rat.LocalizedQuotient.divSection_comp_nsmul_mem_almostZero`, `PaperLib.Rat.LocalizedQuotient.isUnit_nsmul_quasiEnd`: division-section coboundary bounds and invertibility of $L \cdot 1$ in `PaperLib.QuasiEnd`.
- `PaperLib.Rat.PruferGroup.toQuasiEnd_injective`, `PaperLib.Rat.PruferGroup.padicToQuasiEnd_unique`, `PaperLib.Rat.PruferGroup.padicToQuasiEnd_surjective`: injectivity of $\mathrm{End}(\mathbb{Z}(p^\infty)) \to \mathrm{QEnd}(\mathbb{Z}(p^\infty))$ and uniqueness / surjectivity of $\theta_p : \mathbb{Q}_p \to+* \mathrm{QEnd}(\mathbb{Z}(p^\infty))$.
- `PaperLib.QuasiHom.subsingleton_localizedQuotient_of_disjoint`: disjoint-prime vanishing of `PaperLib.QuasiHom`.
- `PaperLib.Rat.PruferGroup.quasiEndRingEquivPadic_two`, `PaperLib.QuasiHom.not_subsingleton_localizedQuotient_singleton_two`: non-vacuity and sharpness witnesses.
- -:
- `\label{def:gt-quasihom-prufer-localized-quotient}`: `PaperLib.Rat.LocalizedQuotient`, `PaperLib.Rat.LocalizedQuotient.mk`, `PaperLib.Rat.LocalizedQuotient.pruferAddEquiv`, `PaperLib.Rat.LocalizedQuotient.fracPart`, `PaperLib.Rat.LocalizedQuotient.divSection`
- `\label{thm:gt-quasihom-prufer-padic}`: `PaperLib.Rat.LocalizedQuotient.defectSet_divSection_subset`, `PaperLib.Rat.LocalizedQuotient.nsmul_comp_divSection`, `PaperLib.Rat.LocalizedQuotient.divSection_comp_nsmul_mem_almostZero`, `PaperLib.Rat.LocalizedQuotient.isUnit_nsmul_quasiEnd`, `PaperLib.Rat.PruferGroup.endRingEquivInverseLimit`, `PaperLib.Rat.PruferGroup.endRingEquivPadicInt`, `PaperLib.Rat.PruferGroup.toQuasiEnd_injective`, `PaperLib.Rat.PruferGroup.padicToQuasiEnd`, `PaperLib.Rat.PruferGroup.padicToQuasiEnd_unique`, `PaperLib.Rat.PruferGroup.quasiEndRingEquivPadic`, `PaperLib.QuasiHom.subsingleton_localizedQuotient_of_disjoint`, `PaperLib.Rat.PruferGroup.quasiEndRingEquivPadic_two`, `PaperLib.QuasiHom.not_subsingleton_localizedQuotient_singleton_two`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Automorphism.QuasiHom.Prufer` covering prime-localized quotients and Prüfer p-groups, End(Z(p^infty)) = Z_p, the p-adic quasi-endomorphism isomorphism QEnd(Z(p^infty)) = Q_p, and disjoint-prime quasi-homomorphism vanishing. (70 declarations; Fuchs 1970; Arnold 1982; A'Campo 2003; Arthan 2004)

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Arnold 1982](https://doi.org/10.1007/bfb0094245), *Finite Rank Torsion Free Abelian Groups and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [A'Campo 2003](https://arxiv.org/abs/math/0301015), *A natural construction for the real numbers*; [Arthan 2004](https://arxiv.org/abs/math/0405454), *The Eudoxus real numbers*


### Central Quotient Automorphisms and Short's Irreducibility Criterion

`PaperLib.GroupTheory.Automorphism.QuotientCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/QuotientCenter.lean) · 58 public theorems · 10 definitions · 886 lines

This module develops the induced action of group automorphisms on the central quotient `G ⧸ Subgroup.center G` (specializing `TauCeti`'s `MulAut.mapQuotient` to `Subgroup.center G`), characterizes irreducible automorphism actions on `G ⧸ Subgroup.center G`, proves the sharp minimal positive exponent bound `2 * a` for `p ^ a + 1 ∣ p ^ k - 1`, extends `TauCeti`'s prime-order automorphism theory (`TauCeti.GroupTheory.Automorphism.PrimeOrder`) to general automorphisms acting transitively on non-identity elements and Short's irreducibility criterion via commuting endomorphism evaluation subgroups and cyclic stabilizers, and constructs concrete positive and negative `[Nontrivial]` witnesses on the quaternion group `QuaternionGroup 2` ($Q_8$).

**Main declarations**

- `MulAut.quotientCenter`, `MulAut.ActsIrreduciblyOnQuotientCenter`, `MulAut.actsIrreduciblyOnQuotientCenter_iff_quotientCenter`, `MulEquiv.actsIrreduciblyOnQuotientCenter_iff`: central quotient automorphism homomorphism and irreducibility on `G ⧸ Subgroup.center G`.
- `Int.pow_add_one_dvd_pow_two_mul_sub_one`, `Nat.pow_add_one_dvd_pow_two_mul_sub_one`, `Nat.two_mul_le_of_pow_add_one_dvd_pow_sub_one`, `Nat.isLeast_pos_dvd_pow_sub_one_of_pow_add_one`: minimal positive exponent `2 * a` with `p ^ a + 1 ∣ p ^ k - 1`.
- `MulAut.orderOf_eq_of_transitive`, `MulAut.orderOf_eq_card_sub_one_of_transitive`, `MulAut.zpowersStabilizer`, `MulAut.evalCommEndSubgroup`, `MulAut.zpowersStabilizerEquiv`, `MulAut.mul_comm_of_transitive`, `MulAut.eq_top_of_pow_sub_one_invariant_of_transitive`, `MulAut.actsIrreduciblyOnQuotientCenter_pow_sub_one_of_transitive`: transitive automorphisms and Short's irreducibility criterion.
- `QuaternionGroup.quotientCenterTwoMulEquiv`, `QuaternionGroup.threeCycleAut`, `QuaternionGroup.actsIrreduciblyOnQuotientCenter_threeCycleAut`, `QuaternionGroup.cyclicSubgroup`, `QuaternionGroup.not_actsIrreduciblyOnQuotientCenter_conj_a_one`, `MulAut.exists_nontrivial_actsIrreduciblyOnQuotientCenter`, `MulAut.exists_nontrivial_center_ne_top_not_actsIrreduciblyOnQuotientCenter`: positive and negative irreducibility witnesses on $Q_8$.

**Sources**: Gorenstein 2007, *Finite Groups*; [Short 1992](https://doi.org/10.1007/bfb0090195), *The Primitive Soluble Permutation Groups of Degree less than 256*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Nielsen's Theorem on Outer Automorphisms of the Free Group of Rank Two

`PaperLib.GroupTheory.Automorphism.RankTwoOuter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/RankTwoOuter.lean) · 23 public theorems · 16 definitions · 827 lines

This module identifies the abelianization of `FreeGroup (Fin n)` with `Multiplicative (Fin n → ℤ)`, constructs the abelianization matrix homomorphisms `FreeGroup.autToGL n` and `FreeGroup.outAutToGL n` into `Matrix.GeneralLinearGroup (Fin n) ℤ`, and proves Jakob Nielsen's 1917 theorem unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): for `n = 2`, the abelianization homomorphism `MulAut (FreeGroup (Fin 2)) →* Matrix.GeneralLinearGroup (Fin 2) ℤ` is surjective with kernel `MulAut.innerAut (FreeGroup (Fin 2))`, inducing canonical group isomorphisms `MulAut.OutAut (FreeGroup (Fin 2)) ≃* Matrix.GeneralLinearGroup (Fin 2) ℤ` and `MulAut.OutAut (FreeGroup (Fin 2)) ≃* MulAut (Group.Abelianization (FreeGroup (Fin 2)))`.

**Main definitions**

- `FreeGroup.abelianizationEquiv`: canonical multiplicative isomorphism `Group.Abelianization (FreeGroup (Fin n)) ≃* Multiplicative (Fin n → ℤ)` via `FreeGroup.expSum`.
- `FreeGroup.autToGL`: abelianization matrix homomorphism `MulAut (FreeGroup (Fin n)) →* Matrix.GeneralLinearGroup (Fin n) ℤ`.
- `FreeGroup.outAutToGL`: outer abelianization matrix homomorphism `MulAut.OutAut (FreeGroup (Fin n)) →* Matrix.GeneralLinearGroup (Fin n) ℤ`.
- `MulAut.OutAut.rankTwoEquivGL2Z`: Nielsen's canonical group isomorphism `MulAut.OutAut (FreeGroup (Fin 2)) ≃* Matrix.GeneralLinearGroup (Fin 2) ℤ`.
- `MulAut.OutAut.rankTwoEquivAbelianizationAut`: coordinate-free isomorphism `MulAut.OutAut (FreeGroup (Fin 2)) ≃* MulAut (Group.Abelianization (FreeGroup (Fin 2)))`.

**Main results**

- `FreeGroup.toAdd_abelianizationEquiv_of`: coordinate evaluation of `FreeGroup.abelianizationEquiv` via `FreeGroup.expSum`.
- `FreeGroup.toAdd_abelianizationEquiv_abelianizationHom`, `FreeGroup.mem_ker_autToGL_iff_mem_ker_abelianizationHom`: compatibility of `FreeGroup.autToGL` with `MulAut.abelianizationHom`.
- `FreeGroup.autToGL_two_surjective`: surjectivity of `FreeGroup.autToGL 2`.
- `FreeGroup.outAutToGL_two_bijective`: bijectivity of `FreeGroup.outAutToGL 2`.
- `FreeGroup.ker_autToGL_two`, `FreeGroup.ker_abelianizationHom_two`: identification of the kernel of the abelianization action in rank two with `MulAut.innerAut (FreeGroup (Fin 2))`.
- `MulAut.OutAut.toAbelianizationAut_rankTwo_bijective`: bijectivity of the outer action on the abelianization of `FreeGroup (Fin 2)`.

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Nielsen 1917](https://doi.org/10.1007/bf01457113), *Die Isomorphismen der allgemeinen, unendlichen Gruppe mit zwei Erzeugenden*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Cyclically Reduced Word Norms, Whitehead Cuts, and the Weighted Rose Norm on $\mathrm{Aut}(F_g)$

`PaperLib.GroupTheory.Automorphism.RoseNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/RoseNorm.lean) · 69 public theorems · 11 definitions · 978 lines

This module develops the conjugacy-invariant cyclically reduced word length `FreeGroup.cyclicNorm` and generator exponent-sum homomorphisms `FreeGroup.expSum` on arbitrary free groups `FreeGroup α` (bridging `FreeGroup.IsCyclicallyReduced`, `FreeGroup.reduceCyclically`, and `TauCeti`'s conjugacy and power-length theorems), constructs signed-permutation automorphisms `FreeGroup.signedPermAut` and Whitehead cut automorphisms `FreeGroup.whiteheadAut` on `FreeGroup (Fin g)` (bridging `TauCeti.FreeGroup.generatorInversion` and `TauCeti.FreeGroup.nielsenMul`), and defines the weighted test-word norm `FreeGroup.roseNorm` on `MulAut (FreeGroup (Fin g))`, proving that for every $g \ge 2$ its global minimum uniquely characterizes signed-permutation automorphisms up to inner conjugation.

**Main declarations**

- `FreeGroup.SignedGen.bar`, `FreeGroup.mk_singleton_eq`, `FreeGroup.mk_singleton_bar`, `FreeGroup.isReduced_cons_cons_iff`, `FreeGroup.isReduced_append_of_boundary`, `FreeGroup.isCyclicallyReduced_iff_head_getLast`: formal bar involution on signed generators and boundary criteria for reduced and cyclically reduced words.
- `FreeGroup.cyclicNorm`, `FreeGroup.cyclicNorm_conj`, `FreeGroup.exists_isCyclicallyReduced_conj`, `FreeGroup.cyclicNorm_mk_of_isCyclicallyReduced`, `FreeGroup.cyclicNorm_eq_length_reduceCyclically`, `FreeGroup.cyclicNorm_pow`, `FreeGroup.expSum`, `FreeGroup.expSum_map_end`: cyclically reduced word length and abelianized generator exponent sums on `FreeGroup α`.
- `FreeGroup.mulAut_ext_of`, `FreeGroup.signedPermAut`, `FreeGroup.signedPermAut_refl_false_eq_generatorInversion`, `FreeGroup.IsWhiteheadCut`, `FreeGroup.IsGeometricWhiteheadCut`, `FreeGroup.whiteheadGenImg`, `FreeGroup.whiteheadAut`, `FreeGroup.whiteheadAut_mk_singleton`, `FreeGroup.whiteheadAut_pair_false_eq_nielsenMul`: extensionality on generators, signed-permutation automorphisms, and Whitehead cut automorphisms of $F_g$, with bridges to `TauCeti`.
- `FreeGroup.rosePairs`, `FreeGroup.roseWeight`, `FreeGroup.roseNorm`, `FreeGroup.roseNorm_le_refl_iff`: weighted rose norm on $\mathrm{Aut}(F_g)$ and characterization of its minimal locus for $g \ge 2$, with nontrivial positive and negative witnesses on $F_2$.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*; [Hoare 1979](https://doi.org/10.4153/cjm-1979-012-x), *Coinitial Graphs and Whitehead Automorphisms*; [Culler & Vogtmann 1986](https://doi.org/10.1007/bf01388734), *Moduli of graphs and automorphisms of free groups*


### Special Automorphism Groups of Free Groups, Finite Subgroup Embeddings, and Perfection

`PaperLib.GroupTheory.Automorphism.SpecialAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/SpecialAut.lean) · 146 public theorems · 27 definitions · 1,454 lines

General-rank theory of $\mathrm{SAut}(F_n)$ for $F_n = \mathrm{FreeGroup}(\mathrm{Fin}\,n)$:

- **Abelianization and $\mathrm{SAut}(F_n)$**: `FreeGroup.abMatrix`, `FreeGroup.abGLHom`, `FreeGroup.specialAut`, `FreeGroup.specialAutToSL`, rank-$0/1$ triviality, rank-$2$ compatibility with `FreeGroup.abMatrixTwo` and `FreeGroup.specialAutTwo`, and surjectivity onto $\mathrm{SL}_n(\mathbb{Z})$ (`FreeGroup.specialAutToSL_surjective`).
- **Finite subgroup embeddings**: `FreeGroup.swapAut`, `FreeGroup.flipAut`, `FreeGroup.signedPermSubgroup` ($B_n$), `FreeGroup.signedSpecialSubgroup` ($K_n$), `FreeGroup.evenSignSubgroup`, `FreeGroup.altSubgroup` ($A_n$), `FreeGroup.evenSignedPermSubgroup` ($D_n'$), `FreeGroup.symmNextHom` ($S_{n+1}$), and `FreeGroup.altNextHom` ($A_{n+1}$), with exact cardinalities and properness $D_n' < K_n$.
- **Gersten transvections and relations**: `FreeGroup.rhoTransvection`, `FreeGroup.lambdaTransvection`, `FreeGroup.gerstenW`, signed-permutation conjugation, and Gersten's relations $(r_1)$--$(r_4)$ including mixed commutators.
- **Generation, perfection, stabilization, and mod-$2$ reduction**: `FreeGroup.closure_transvections_eq_top` ($n \ge 2$), `FreeGroup.isPerfect_specialAut` ($n \ge 3$), `FreeGroup.not_isPerfect_specialAut_two` ($n = 2$), `FreeGroup.embSpecialAutSucc`, and surjective `FreeGroup.toSLModTwo`.

**Public declarations** (extracted from source; the module docstring lists none)

`abMatrix`, `expSum_aut_apply`, `abMatrix_one`, `abMatrix_mul`, `abMatrix_conj`, `abGLHom`, `coe_abGLHom`, `specialAut`, `mem_specialAut_iff`, `conj_mem_specialAut`, `specialAutToSL`, `coe_specialAutToSL`, `specialAut_zero_eq_bot`, `specialAut_one_eq_bot`, `subsingleton_specialAut_one`, `expSum_fin_two_eq_expVecTwo`, `abMatrix_fin_two_eq_abMatrixTwo`, `abGLHom_fin_two_eq_abGLTwoHom`, `specialAut_two_eq_specialAutTwo`, `swapAut`, `flipAut`, `det_abMatrix_signedPermAut`, `det_abMatrix_swapAut`, `det_abMatrix_flipAut`, `signedPermAut_mem_specialAut_iff`, `signedPermAut_mem_specialAut_iff_even`, `signedPermAut_injective`, `signedPermSubgroup`, `natCard_signedPermSubgroup`, `signedSpecialSubgroup`, `mem_signedSpecialSubgroup_iff_even`, `natCard_signedSpecialSubgroup`, `evenSignSubgroup`, `evenSignSubgroup_sq_eq_one`, `natCard_evenSignSubgroup`, `permSubgroupHom`, `permSubgroupHom_injective`, `altSubgroupHom`, `altSubgroupHom_injective`, `altSubgroup` …

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Gersten 1984](https://doi.org/10.1016/0022-4049(84)90062-8), *A presentation for the special automorphism group of a free group*; [Culler 1984](https://doi.org/10.1090/conm/033/767107), *Finite groups of outer automorphisms of a free group*; [Culler & Vogtmann 1986](https://doi.org/10.1007/bf01388734), *Moduli of graphs and automorphisms of free groups*


### Splitting Automorphisms, $p'$-Groups, and Involution-Free Groups

`PaperLib.GroupTheory.Automorphism.SplittingAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/SplittingAutomorphism.lean) · 54 public theorems · 3 definitions · 659 lines

This module develops foundational theory for involution-free groups (`PaperLib.Group.HasNoInvolutions`), periodic $p'$-groups (`PaperLib.Group.IsPPrimeGroup`), and splitting automorphisms of period $p$ (`PaperLib.MulAut.IsSplitting`):

1. **Involution-free groups (`PaperLib.Group.HasNoInvolutions`)**: groups satisfying $\forall g \in G,\; g^2 = 1 \implies g = 1$, characterized equivalently by $\mathrm{ord}(g) \neq 2$ or $g \neq 1 \implies g^2 \neq 1$, closed under subgroups, injective homomorphisms, isomorphisms, binary and indexed direct products, and satisfied by finite groups of odd order (in particular `Multiplicative (ZMod n)` for odd $n$) as well as `Multiplicative ℤ` (while failing on `Multiplicative (ZMod 2)`).
2. **Periodic $p'$-groups (`PaperLib.Group.IsPPrimeGroup`)**: torsion groups whose elements all have orders coprime to $p$, including $p$-power annihilation (`PaperLib.Group.IsPPrimeGroup.pow_eq_one_imp_eq_one`, `PaperLib.Group.IsPPrimeGroup.prime_pow_eq_one_imp_eq_one`), prime characterization via absence of elements of order $p$, exponent-coprimality criterion from `Group.HasExponentDividing`, closure under subgroups, injective embeddings, and surjective quotients, the $p = 2$ involution-free corollary, and `[Nontrivial]` separation witnesses.
3. **Splitting automorphisms (`PaperLib.MulAut.IsSplitting`)**: automorphisms $\varphi \in \mathrm{Aut}(G)$ satisfying $\varphi^p = 1$ and $\prod_{k = 0}^{p - 1} \varphi^k(g) = 1$ for every $g \in G$, equivalently vanishing of the $p$-th partial shift $\sigma_{\varphi, p}(g)$ from `PaperLib.GroupTheory.Holomorph.AffineShift`, isomorphism conjugation invariance, finite-group equivalence with `MonoidHom.FixedPointFree` on $p'$-groups, explicit inner-conjugation telescoping formulas for `MulAut.conj a⁻¹` and `MulAut.conjNormal a⁻¹` with bounded-exponent sufficiency and normal-subgroup non-splitting obstructions, and concrete `[Nontrivial]` witnesses on `Multiplicative (ZMod 3)`, `Multiplicative (ZMod 2)`, and `Equiv.Perm (Fin 3)`.

**Main declarations**

- `PaperLib.Group.HasNoInvolutions`, `PaperLib.Group.hasNoInvolutions_def`, `PaperLib.Group.hasNoInvolutions_iff`, `PaperLib.Group.hasNoInvolutions_iff_forall_orderOf_ne_two`, `PaperLib.Group.hasNoInvolutions_iff_ne_one_imp_sq_ne_one`, `PaperLib.Group.HasNoInvolutions.orderOf_ne_two`, `PaperLib.Group.HasNoInvolutions.eq_one_of_sq_eq_one`, `PaperLib.Group.HasNoInvolutions.subgroup`, `PaperLib.Group.HasNoInvolutions.of_injective`, `PaperLib.Group.HasNoInvolutions.mulEquiv_iff`, `PaperLib.Group.hasNoInvolutions_pi`, `PaperLib.Group.hasNoInvolutions_prod`, `PaperLib.Group.hasNoInvolutions_of_odd_natCard`, `PaperLib.Group.hasNoInvolutions_multiplicative_zmod`, `PaperLib.Group.hasNoInvolutions_multiplicative_int`, `PaperLib.Group.not_hasNoInvolutions_multiplicative_zmod_two`.
- `PaperLib.Group.IsPPrimeGroup`, `PaperLib.Group.isPPrimeGroup_def`, `PaperLib.Group.isPPrimeGroup_iff`, `PaperLib.Group.IsPPrimeGroup.isMulTorsion`, `PaperLib.Group.IsPPrimeGroup.orderOf_coprime`, `PaperLib.Group.IsPPrimeGroup.pow_eq_one_imp_eq_one`, `PaperLib.Group.IsPPrimeGroup.prime_pow_eq_one_imp_eq_one`, `PaperLib.Group.isPPrimeGroup_iff_isMulTorsion_and_no_prime_pow`, `PaperLib.Group.isPPrimeGroup_of_hasExponentDividing`, `PaperLib.Group.IsPPrimeGroup.subgroup`, `PaperLib.Group.IsPPrimeGroup.of_injective`, `PaperLib.Group.IsPPrimeGroup.of_surjective`, `PaperLib.Group.IsPPrimeGroup.hasNoInvolutions_of_two`, `PaperLib.Group.isPPrimeGroup_two_iff`, `PaperLib.Group.isPPrimeGroup_multiplicative_zmod_three_two`, `PaperLib.Group.not_isPPrimeGroup_multiplicative_zmod_two_two`, `PaperLib.Group.not_isPPrimeGroup_multiplicative_int`.
- `PaperLib.MulAut.IsSplitting`, `PaperLib.MulAut.isSplitting_def`, `PaperLib.MulAut.isSplitting_iff`, `PaperLib.MulAut.IsSplitting.pow_eq_one`, `PaperLib.MulAut.IsSplitting.listProd_eq_one`, `PaperLib.MulAut.listProd_pow_eq_inv_partialShift`, `PaperLib.MulAut.isSplitting_iff_partialShift_eq_one`, `PaperLib.MulAut.IsSplitting.congr`, `PaperLib.MulAut.isSplitting_congr_iff`, `PaperLib.MulAut.IsSplitting.of_fixedPointFree_finite`, `PaperLib.MulAut.IsSplitting.fixedPointFree_of_pow_eq_one_imp`, `PaperLib.MulAut.IsSplitting.fixedPointFree_of_isPPrimeGroup`, `PaperLib.MulAut.isSplitting_iff_fixedPointFree_of_finite_of_isPPrimeGroup`, `PaperLib.MulAut.conjInv_natPow_apply`, `PaperLib.MulAut.conjInv_pow_apply`, `PaperLib.MulAut.conjInv_zpow_apply`, `PaperLib.MulAut.listProd_conjInv_pow`, `PaperLib.MulAut.isSplitting_conjInv_of_hasExponentDividing`, `PaperLib.MulAut.coe_conjNormal_pow_apply`, `PaperLib.MulAut.not_isSplitting_conjNormal_of_pow_ne_one`, `PaperLib.MulAut.isSplitting_inv_multiplicative_zmod_three`, `PaperLib.MulAut.not_isSplitting_one_multiplicative_zmod_three`, `PaperLib.MulAut.isSplitting_one_multiplicative_zmod_two_not_fixedPointFree`, `PaperLib.MulAut.not_isSplitting_conjNormal_swap_perm_fin_three`.

**Literature-linked results**

- *theorem, close match* — Closure of `HasNoInvolutions` and `IsPPrimeGroup` under subgroups, embeddings, and products, odd-order involution-freeness, fixed-point-freeness of splitting automorphisms on `p'`-groups, and inversion/exponent-`p` characterizations. (54 declarations; Khukhro 1993; Khukhro 1980; Thompson 1959; Kegel 1961)

**Sources**: [Khukhro 1998](https://doi.org/10.1017/cbo9780511526008), *p-Automorphisms of Finite p-Groups*; Gorenstein 2007, *Finite Groups*; [Khukhro 1993](https://doi.org/10.1515/9783110846218), *Nilpotent Groups and their Automorphisms*; [Kegel 1961](https://doi.org/10.1007/bf01211033), *Die Nilpotenz der H_p-Gruppen*; [Khukhro 1980](https://doi.org/10.1007/bf01669107), *Nilpotency of solvable groups admitting a splitting automorphism of prime order*; [Thompson 1959](https://doi.org/10.1073/pnas.45.4.578), *Finite groups with fixed-point-free automorphisms of prime order*


### Type-Preserving Outer Automorphisms, Generating Tuples, Characteristic Cores, and Extensions

`PaperLib.GroupTheory.Automorphism.SubgroupExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/SubgroupExtension.lean) · 86 public theorems · 20 definitions · 942 lines

Domain-agnostic automorphism and subgroup-extension theory built on `PaperLib.GroupTheory.Automorphism.Outer`, `PaperLib.GroupTheory.SubgroupGrowth.Basic`, `Mathlib.GroupTheory.Subgroup.Centralizer`, and `TauCeti.GroupTheory.FreeGroup.Centralizer`: type- and orientation-preserving outer automorphisms, generating-tuple actions and finite permutation stabilizers, characteristic cores and finite stabilizer cosets via Marshall Hall's theorem, unique extension of subgroup automorphisms with a sharpness counterexample on $F_3$, and normalizer outer embeddings.

**Main declarations**

- `MulAut.IsConjInvariant`, `MulAut.typePreservingSubgroup`, `MulAut.OutAut.typePreservingSubgroup`, `MulAut.OutAut.typePreservingQuotientMulEquiv`, `MulAut.OutAut.orientationHom`, `MulAut.orientedTypePreservingSubgroup`, `MulAut.OutAut.orientedTypePreservingSubgroup`, `MulAut.index_orientedTypePreservingSubgroup_le_two`, `MulAut.index_orientedTypePreservingSubgroup_eq_two`, `MulAut.OutAut.index_orientedTypePreservingSubgroup_le_two`, `MulAut.OutAut.index_orientedTypePreservingSubgroup_eq_two`, `MulAut.typePreservingSubgroup_eq_top`, `MulAut.OutAut.typePreservingSubgroup_eq_top`.
- `MulAut.IsGeneratingTuple`, `MulAut.instMulActionGeneratingTuple`, `MulAut.SimultaneouslyConj`, `MulAut.GeneratingTupleConjClass`, `MulAut.instMulActionOutAutGeneratingTupleConjClass`, `MulAut.eq_of_comp_eq_of_isGeneratingTuple`, `MulAut.eq_one_iff_comp_eq_of_isGeneratingTuple`, `MulAut.tupleRangeStabilizer`, `MulAut.tupleRangeStabilizerToPerm`, `MulAut.tupleRangeStabilizerToPerm_injective`, `MulAut.finite_tupleRangeStabilizer`.
- `Subgroup.characteristicCore`, `Subgroup.instCharacteristicCharacteristicCore`, `Subgroup.finite_autOrbit`, `Subgroup.instFiniteIndexCharacteristicCore`, `MulAut.subgroupStabilizer`, `MulAut.restrictToSubgroup`, `MulAut.instFiniteIndexSubgroupStabilizer`, `MulAut.finite_quotient_subgroupStabilizer`, `MulAut.finite_quotient_comap_subgroupStabilizer`.
- `MulAut.eq_one_of_normal_centralizer_eq_bot`, `MulAut.eq_of_eq_on_of_normal_centralizer_eq_bot`, `MulAut.restrictToSubgroup_injective_of_normal_centralizer_eq_bot`, `Subgroup.centralizer_eq_bot_of_not_isCyclic`, `MulAut.eq_of_eq_on_of_not_isCyclic_characteristicCore`, `MulAut.eq_of_eq_on_of_finiteIndex`, `MulAut.restrictToSubgroup_injective_of_finiteIndex`, `MulAut.freeGroupFinThreeInvolution`, `MulAut.exists_ne_one_fixing_noncyclic_subgroup_freeGroup_fin_three`.
- `Subgroup.normalizerMonoidHom_injective_of_centralizer_eq_bot`, `Subgroup.map_subgroupOf_normalizerMonoidHom`, `Subgroup.normalizerOutAutHom`, `Subgroup.range_normalizerOutAutHom`, `Subgroup.normalizerOutAutHom_injective`, `Subgroup.normalizerQuotientMulEquivRange`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Hölder's Theorem on Automorphisms of Finite Symmetric Groups

`PaperLib.GroupTheory.Automorphism.SymmetricPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/SymmetricPerm.lean) · 7 public theorems · 0 definitions · 778 lines

This module formalizes Hölder's theorem for finite symmetric groups: for every finite type `α` with `Fintype.card α ≠ 6`, every group automorphism of `Equiv.Perm α` preserves transpositions (`Equiv.Perm.isSwap_map_of_mulAut`) and is given by conjugation by a permutation (`Equiv.Perm.exists_conj_of_mulAut`). Consequently `MulAut.innerAut (Equiv.Perm α) = ⊤` (`Equiv.Perm.innerAut_eq_top_of_card_ne_six`) and `MulAut.OutAut (Equiv.Perm α)` is subsingleton (`Equiv.Perm.outAut_subsingleton_of_card_ne_six`).

**Main declarations**

- `Equiv.Perm.isSwap_map_of_mulAut`: every automorphism of `Perm α` (`card α ≠ 6`) preserves transpositions.
- `Equiv.Perm.exists_conj_of_mulAut`: every automorphism of `Perm α` (`card α ≠ 6`) is conjugation by some `τ : Perm α`.
- `Equiv.Perm.mulAut_mem_innerAut`: membership of every `φ : MulAut (Perm α)` in `MulAut.innerAut (Perm α)` when `card α ≠ 6`.
- `Equiv.Perm.innerAut_eq_top_of_card_ne_six`: `MulAut.innerAut (Perm α) = ⊤` when `card α ≠ 6`.
- `Equiv.Perm.outAut_subsingleton_of_card_ne_six`: `Subsingleton (MulAut.OutAut (Perm α))` when `card α ≠ 6`.
- `Equiv.Perm.exists_mulAut_fin_seven_conj_witness`: nontrivial automorphism witness on `Fin 7`.
- `Equiv.Perm.not_isSwap_involution_six_witness`: conjugacy-class size `15` witness on `Fin 6`.

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Hölder 1895](https://doi.org/10.1007/bf01450217), *Bildung zusammengesetzter Gruppen*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Algebraic Relations and Signed-Permutation Equivariance of Whitehead Cut Automorphisms

`PaperLib.GroupTheory.Automorphism.WhiteheadAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/WhiteheadAlgebra.lean) · 41 public theorems · 2 definitions · 821 lines

This module develops the general-rank calculus of Whitehead cuts, geometric Whitehead cuts, Whitehead cut automorphisms `FreeGroup.whiteheadAut`, and signed-permutation automorphisms `FreeGroup.signedPermAut` on `FreeGroup (Fin g)`:

1. **Closure of Whitehead cuts and geometric Whitehead cuts**: complementation (`FreeGroup.IsWhiteheadCut.compl_bar`, `FreeGroup.IsGeometricWhiteheadCut.compl_bar`), cut inversion (`FreeGroup.IsWhiteheadCut.inv_cut`, `FreeGroup.IsGeometricWhiteheadCut.inv_cut`), same-set letter replacement (`FreeGroup.IsWhiteheadCut.fst_ne_of_same_set`, `FreeGroup.IsWhiteheadCut.insert_bar_erase_of_ne`, `FreeGroup.IsGeometricWhiteheadCut.insert_bar_erase_of_ne`), and disjoint absorption/union (`FreeGroup.IsWhiteheadCut.union_erase_of_disjoint`, `FreeGroup.isGeometric_case2`, `FreeGroup.isGeometric_case3a`).
2. **Exact identities in $\mathrm{Aut}(F_g)$**: singleton triviality (`FreeGroup.whiteheadAut_singleton`), explicit inversion (`FreeGroup.whiteheadAut_symm_eq`), complement conjugation (`FreeGroup.whiteheadAut_compl_eq_trans_conj`), same-letter additivity (`FreeGroup.whiteheadAut_trans_same_letter`), disjoint commutativity and absorption (`FreeGroup.whiteheadAut_comm_of_disjoint`, `FreeGroup.whiteheadAut_inv_trans_of_disjoint_bar_mem`), and same-set letter exchange via `FreeGroup.signedSwapSign` (`FreeGroup.whiteheadAut_same_set_change_letter`).
3. **Signed-permutation equivariance, norm preservation, and automatic geometricity**: signed generator equivalences `FreeGroup.signedPermLetter`, conjugation equivariance (`FreeGroup.signedPermAut_trans_whiteheadAut`), `FreeGroup.cyclicNorm` and `FreeGroup.roseNorm` invariance (`FreeGroup.cyclicNorm_signedPermAut`, `FreeGroup.roseNorm_trans_signedPermAut`, `FreeGroup.roseNorm_trans_whiteheadAut_compl`), and automatic geometricity of norm-changing cuts (`FreeGroup.IsWhiteheadCut.isGeometric_of_roseNorm_ne`), with witnesses on `FreeGroup (Fin 2)`.

**Main declarations**

- `FreeGroup.IsWhiteheadCut.compl_bar`, `FreeGroup.IsGeometricWhiteheadCut.compl_bar`, `FreeGroup.IsWhiteheadCut.inv_cut`, `FreeGroup.IsGeometricWhiteheadCut.inv_cut`, `FreeGroup.isGeometric_case2`, `FreeGroup.isGeometric_case3a`: closure of Whitehead cuts and geometric Whitehead cuts under complementation, inversion, and disjoint absorption/union.
- `FreeGroup.whiteheadAut_singleton`, `FreeGroup.whiteheadAut_symm_eq`, `FreeGroup.whiteheadAut_compl_eq_trans_conj`, `FreeGroup.whiteheadAut_trans_same_letter`, `FreeGroup.whiteheadAut_comm_of_disjoint`, `FreeGroup.whiteheadAut_inv_trans_of_disjoint_bar_mem`, `FreeGroup.signedSwapSign`, `FreeGroup.whiteheadAut_same_set_change_letter`: algebraic relations among Whitehead cut automorphisms in $\mathrm{Aut}(F_g)$.
- `FreeGroup.signedPermLetter`, `FreeGroup.IsWhiteheadCut.map_signedPermLetter`, `FreeGroup.IsGeometricWhiteheadCut.map_signedPermLetter`, `FreeGroup.signedPermAut_trans_whiteheadAut`, `FreeGroup.cyclicNorm_signedPermAut`, `FreeGroup.roseNorm_trans_signedPermAut`, `FreeGroup.roseNorm_trans_whiteheadAut_compl`, `FreeGroup.IsWhiteheadCut.isGeometric_of_roseNorm_ne`: signed-permutation equivariance, norm preservation, and automatic geometricity of norm-changing Whitehead cuts.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*; [Higgins & Lyndon 1974](https://doi.org/10.1112/jlms/s2-8.2.254), *Equivalence of Elements Under Automorphisms of a Free Group*; [McCool 1974](https://doi.org/10.1112/jlms/s2-8.2.259), *A Presentation for the Automorphism Group of a Free Group of Finite Rank*


### Cyclic Turn Submodularity, Hoare's Cut-Capacity Identity, and Disjoint Whitehead Additivity

`PaperLib.GroupTheory.Automorphism.WhiteheadCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Automorphism/WhiteheadCut.lean) · 20 public theorems · 15 definitions · 968 lines

This module develops the combinatorial turn-crossing calculus for Whitehead cut automorphisms `FreeGroup.whiteheadAut` on finitely generated free groups `FreeGroup (Fin g)` (`g : ℕ`):

- cyclic vertex turns `FreeGroup.cyclicTurns` and subset turn crossings `FreeGroup.turnCrosses` over arbitrary alphabets, together with turn cut capacities `FreeGroup.turnCutCap` and generator occurrence counts `FreeGroup.genOccCount` on `Fin g × Bool`;
- complement symmetry `FreeGroup.turnCutCap_compl` and Boolean submodularity `FreeGroup.turnCutCap_inter_add_compl_le` and `FreeGroup.turnCutCap_inter_add_union_le`;
- Hoare's exact cut-capacity identity `FreeGroup.cyclicNorm_whiteheadAut_mk_eq` expressing `(whiteheadAut A a (mk w)).cyclicNorm + genOccCount w a.1 = w.length + turnCutCap w A` for every Whitehead cut `(A, a)` and cyclically reduced word `w`, via explicit reduced local Hoare pieces and telescoping conjugators and coboundaries;
- exact cyclic-norm additivity `FreeGroup.cyclicNorm_disjoint_whiteheadAut_add_eq` for disjoint Whitehead cuts `(A, a)` and `(B, b)` satisfying `SignedGen.bar a ∉ B`, together with concrete nontrivial evaluation witnesses in genus `2`.

**Main declarations**

- `FreeGroup.cyclicTurns`, `FreeGroup.turnCrosses`, `FreeGroup.turnCutCap`, `FreeGroup.genOccCount`: cyclic vertex turns, subset crossings, turn cut capacities, and generator occurrence counts.
- `FreeGroup.turnCutCap_compl`, `FreeGroup.turnCutCap_inter_add_compl_le`, `FreeGroup.turnCutCap_inter_add_union_le`: complement symmetry and Boolean submodularity of turn cut capacities.
- `FreeGroup.cyclicNorm_whiteheadAut_mk_eq`: Hoare's exact Whitehead cut-capacity formula on cyclically reduced words.
- `FreeGroup.cyclicNorm_disjoint_whiteheadAut_add_eq`: exact cyclic-norm additivity for disjoint Whitehead cuts `(A, a)` and `(B, b)` with `SignedGen.bar a ∉ B`.
- `FreeGroup.exists_turnCrosses_and_not_fin_two`, `FreeGroup.exists_turnCutCap_strict_submodular_fin_two`, `FreeGroup.hoare_cut_witness_fin_two`: nontrivial positive, negative, strict-submodularity, and Hoare evaluation witnesses in genus `2`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Hoare 1979](https://doi.org/10.4153/cjm-1979-012-x), *Coinitial Graphs and Whitehead Automorphisms*; [Whitehead 1936](https://doi.org/10.2307/1968618), *On Equivalent Sets of Elements in a Free Group*


