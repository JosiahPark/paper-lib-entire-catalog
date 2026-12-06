# CP1 Group

Area `PaperLib.GroupTheory.CP1Group` of DeepMind's PaperLib: 5 modules, 48 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 16 | $\mathrm{CP}_1$-Groups and Nilpotent Classification |
| `ChiefSeries` | 13 | Chief Series Refinement for Frobenius $\mathrm{CP}_1$-Groups |
| `Frobenius` | 6 | Frobenius $\mathrm{CP}_1$-Groups and Fixed-Point-Free Prime-Exponent Actions |
| `Nonsolvable` | 8 | Classification of Non-Solvable $\mathrm{CP}_1$-Groups |
| `Solvable` | 5 | Classification of Solvable Non-Nilpotent $\mathrm{CP}_1$-Groups |

### $\mathrm{CP}_1$-Groups and Nilpotent Classification

`PaperLib.GroupTheory.CP1Group.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/Basic.lean) · 16 public theorems · 1 definitions · 289 lines

A finite group $G$ is a *$\mathrm{CP}_1$-group* (`Group.IsCP1 G`) if every non-trivial element of $G$ has prime order. This module develops the foundational closure API and proves the nilpotent case of the $\mathrm{CP}_1$-group classification:

1. **Core definition and closure**: `Group.IsCP1`, isomorphism invariance (`MulEquiv.isCP1_iff`), subgroup closure (`Group.IsCP1.subgroup`), and quotient closure (`Group.IsCP1.quotient`).
2. **Nilpotent $\mathrm{CP}_1$-groups** (`Group.IsCP1.isNilpotent_iff`): a $\mathrm{CP}_1$-group $G$ is nilpotent if and only if $G$ is a $p$-group of exponent dividing $p$ for some prime $p$ (and for nontrivial $G$, `Monoid.exponent G = p`).
3. **Concrete witnesses**: $S_3$ and $A_5$ are $\mathrm{CP}_1$-groups, whereas $\mathrm{Multiplicative}(\mathbb{Z}/4\mathbb{Z})$ and $A_6$ are not.

**Main declarations**

- `Group.IsCP1`, `Group.isCP1_def`, `Group.isCP1_iff`, `Group.IsCP1.finite`, `Group.IsCP1.prime_orderOf`, `MulEquiv.isCP1_iff`, `Group.IsCP1.subgroup`, `Group.IsCP1.quotient`.
- `Group.IsCP1.isNilpotent_iff`, `Group.IsCP1.isNilpotent_iff_exponent_eq_prime`.
- `Group.isCP1_perm_fin_three`, `Group.isCP1_alternatingGroup_fin_five`, `Group.not_isCP1_multiplicative_zmod_four`, `Group.not_isCP1_alternatingGroup_fin_six`.

**Literature-linked results**

- *theorem, exact match* — Definition of a CP₁-group in which every nontrivial element has prime order. (1 declaration; Higman 1957; Deaconescu 1989)
- *theorem, exact match* — Closure of CP₁-groups under subgroups and quotients, characterization of nilpotent CP₁-groups as elementary/prime-exponent p-groups, and S₃ / A₅ witnesses. (10 declarations; Higman 1957; Deaconescu 1989)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*; [Deaconescu 1989](https://doi.org/10.1090/s0002-9939-1989-0969518-2), *Classification of Finite Groups with all Elements of Prime Order*


### Chief Series Refinement for Frobenius $\mathrm{CP}_1$-Groups

`PaperLib.GroupTheory.CP1Group.ChiefSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/ChiefSeries.lean) · 13 public theorems · 4 definitions · 917 lines

This module develops the chief-factor structure and principal-series refinement of finite Frobenius $\mathrm{CP}_1$-groups $G = P \rtimes Q$ whose normal Frobenius kernel $P \trianglelefteq G$ has prime exponent $p$ and whose Frobenius complement $Q \le G$ has prime order $q$:

1. **Canonical conjugation action and irreducible factor actions** (`Subgroup.quotientConjAut`, `Subgroup.ActsIrreduciblyOnFactor`): conjugation homomorphism $G \to \mathrm{Aut}(N / (M \cap N))$ for normal subgroups $M, N \trianglelefteq G$, and irreducibility of the restriction to a subgroup $Q \le G$.
2. **Chief-step structure below the Frobenius kernel** (`Group.le_center_of_isChiefStep_of_pow_prime_eq_one`, `Group.actsIrreduciblyOnFactor_of_isChiefStep_of_isComplement'`, `Group.card_chiefFactor_of_isChiefStep_of_isFrobeniusComplement_prime`): for every chief step $M \lessdot N$ in `PaperLib.NormalSubgroup G` with $N \le P$, the image of $N / M$ in $P / M$ is central, $Q$ acts irreducibly on $N / M$, and $|N / M| = p^b$ where $b = \mathrm{orderOf}(p : \mathrm{ZMod}\ q)$ is the multiplicative order of $p$ modulo $q$.
3. **Refined chief series through $P$** (`Group.exists_isChiefSeries_of_isFrobeniusComplement_prime`, `Group.exists_chiefSeries_chain_of_isFrobeniusComplement_prime`): existence of a chief series refining $\bot < P < \top$ in both ascending `CompositionSeries` and decreasing chain indexing $G = G_0 > P = G_1 > \dots > G_k > G_{k+1} = \bot$, with every factor $G_i / G_{i+1}$ below $P$ central in $P / G_{i+1}$, $Q$-irreducible, and of order $p^b$.
4. **Domain witnesses** (`Group.actsIrreduciblyOnFactor_stabilizer_perm_fin_three`, `Group.not_actsIrreduciblyOnFactor_bot_multiplicative_zmod_four`): positive witness on $\mathrm{Sym}(3)$ ($p = 3, q = 2, b = 1$, chief factor $A_3 / \bot$ of order $3$) and negative witness on $\mathrm{Multiplicative}(\mathbb{Z}/4\mathbb{Z})$ showing that a non-minimal normal factor fails `Subgroup.ActsIrreduciblyOnFactor`.

**Main declarations**

- `Subgroup.quotientConjAut`, `Subgroup.quotientConjAut_mk`, `Subgroup.quotientConjAut_apply_mk`
- `Subgroup.ActsIrreduciblyOnFactor`, `Subgroup.actsIrreduciblyOnFactor_def`, `Subgroup.actsIrreduciblyOnFactor_iff`, `Subgroup.ActsIrreduciblyOnFactor.nontrivial`, `Subgroup.ActsIrreduciblyOnFactor.eq_bot_or_eq_top`
- `Group.le_center_of_isChiefStep_of_pow_prime_eq_one`
- `Group.actsIrreduciblyOnFactor_of_isChiefStep_of_isComplement'`
- `Group.card_chiefFactor_of_isChiefStep_of_isFrobeniusComplement_prime`
- `Group.exists_isChiefSeries_of_isFrobeniusComplement_prime`
- `Group.exists_chiefSeries_chain_of_isFrobeniusComplement_prime`
- `Group.actsIrreduciblyOnFactor_stabilizer_perm_fin_three`
- `Group.not_actsIrreduciblyOnFactor_bot_multiplicative_zmod_four`

**Literature-linked results**

- *theorem, exact match* — Conjugation action on normal subquotients N/(M ∩ N) and irreducibility of a subgroup action on a normal factor. (2 declarations; Gorenstein 2007; Huppert 1967)
- *theorem, close match* — Chief-factor order p^b (with b = ord_q(p)) and existence of refined chief series through the Frobenius kernel of a Frobenius CP₁-group. (6 declarations; Higman 1957; Gorenstein 2007; Huppert 1967)

**Sources**: Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*


### Frobenius $\mathrm{CP}_1$-Groups and Fixed-Point-Free Prime-Exponent Actions

`PaperLib.GroupTheory.CP1Group.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/Frobenius.lean) · 6 public theorems · 0 definitions · 487 lines

Foundational properties of Frobenius $\mathrm{CP}_1$-groups and Higman's prime-order restriction on fixed-point-free prime-exponent automorphism groups:

1. **Frobenius sufficiency** (`Group.isCP1_of_isFrobeniusComplement_sylow_prime`): if $G$ is a finite group with normal subgroup $P \trianglelefteq G$ of exponent dividing a prime $p$ and Frobenius complement $Q \le G$ (`P.IsComplement' Q`) of prime order $q$, then $G$ is a solvable non-nilpotent $\mathrm{CP}_1$-group with $p \neq q$, nontrivial kernel $P$, and `Monoid.exponent P = p`.
2. **Element-order sum formula** (`Group.elementOrderSum_of_isFrobeniusComplement_prime`): for such a Frobenius $\mathrm{CP}_1$-group with $|P| = p^n$ and $|Q| = q$, $\psi(G) = 1 + p(p^n - 1) + q(q - 1)p^n$ and $\psi(Q) = 1 + q(q - 1)$.
3. **Non-commuting coprime elements** (`Group.IsCP1.not_commute_of_prime_orderOf_ne`): in a $\mathrm{CP}_1$-group, elements of distinct prime orders never commute.
4. **Fixed-point-free prime-exponent action bound** (`Group.card_eq_prime_of_fixedPointFree_comm`): if a finite nontrivial $q$-group $Q$ of exponent dividing $q$ acts fixed-point-freely by automorphisms on a nontrivial commutative group $W$ of exponent dividing $p \neq q$, then $|Q| = q$.
5. **Domain witnesses**: $\mathrm{Sym}(3)$ ($P = A_3$ of order $3$, $Q$ of order $2$, $\psi(\mathrm{Sym}(3)) = 13$) and a negative commuting counterexample on $C_6$.

**Main declarations**

- `Group.isCP1_of_isFrobeniusComplement_sylow_prime`
- `Group.elementOrderSum_of_isFrobeniusComplement_prime`
- `Group.IsCP1.not_commute_of_prime_orderOf_ne`
- `Group.card_eq_prime_of_fixedPointFree_comm`
- `Group.isFrobeniusComplement_stabilizer_perm_fin_three`
- `Group.not_isCP1_multiplicative_zmod_six`

**Literature-linked results**

- *theorem, exact match* — Sufficiency of prime-exponent Frobenius kernels with prime-order complements for CP₁, element-order sum formula, and Higman's fixed-point-free prime-order theorem. (6 declarations; Higman 1957; Deaconescu 1989; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*; [Deaconescu 1989](https://doi.org/10.1090/s0002-9939-1989-0969518-2), *Classification of Finite Groups with all Elements of Prime Order*


### Classification of Non-Solvable $\mathrm{CP}_1$-Groups

`PaperLib.GroupTheory.CP1Group.Nonsolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/Nonsolvable.lean) · 8 public theorems · 5 definitions · 655 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

A finite group $G$ is a *$\mathrm{CP}_1$-group* (`Group.IsCP1 G`) if every non-trivial element of $G$ has prime order. Combining the Suzuki–Feit–Thompson–Deaconescu classification of simple non-solvable $\mathrm{CP}_1$-groups (`Group.IsCP1.nonempty_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup`) with extension reductions proved under standard Lean axioms, this module establishes the full classification of non-solvable $\mathrm{CP}_1$-groups due to Deaconescu and Cheng–Deaconescu–Lang–Shi:

1. **Simple non-solvable pillar**: every simple non-solvable $\mathrm{CP}_1$-group is isomorphic to $A_5$ (`Group.IsCP1.nonempty_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup`).
2. **Solvable normal subgroup elimination**: under standard Lean axioms, if $G$ is a $\mathrm{CP}_1$-group and $N \trianglelefteq G$ is solvable with $G / N \cong A_5$, pulling back $A_4$ and $S_3$ subgroups through the Frobenius classification forces $N = \bot$ (`Group.IsCP1.eq_bot_of_normal_isSolvable_quotient_alternatingGroup_fin_five`).
3. **Normal $A_5$ subgroup elimination**: under standard Lean axioms, if $G$ is a $\mathrm{CP}_1$-group with $N \trianglelefteq G$ and $N \cong A_5$, embedding $\mathrm{Aut}(A_5) \hookrightarrow \mathrm{Sym}(5)$ via commuting involutions forces $N = \top$ (`Group.IsCP1.eq_top_of_normal_alternatingGroup_fin_five`).
4. **Full non-solvable classification**: a $\mathrm{CP}_1$-group $G$ is non-solvable if and only if $G \cong A_5$ (`Group.IsCP1.not_isSolvable_iff`, `@[megatheorem_corollary]`), paired with base-case and hypothesis-sharpness witnesses (under standard Lean axioms) on $A_5$, $\mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$, and $A_6$.

**Megatheorems (literature results taken as axioms)**

- `IsCP1.nonempty_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup` — Suzuki–Feit–Thompson–Deaconescu Classification of Simple Non-Solvable $\mathrm{CP}_1$-Groups [Suzuki 1962; Deaconescu 1989]

**Main declarations**

- `Group.IsCP1.nonempty_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup`
- `Group.not_isCP1_perm_fin_five`, `Group.not_isSolvable_alternatingGroup_fin_five`
- `Group.IsCP1.eq_bot_of_normal_isSolvable_quotient_alternatingGroup_fin_five`, `Group.IsCP1.eq_top_of_normal_alternatingGroup_fin_five`
- `Group.IsCP1.not_isSolvable_iff`
- `Group.isSimpleGroup_and_isCP1_and_not_isSolvable_alternatingGroup_fin_five`, `Group.isSimpleGroup_and_isCP1_and_not_mulEquiv_alternatingGroup_fin_five_zmod_two`, `Group.isSimpleGroup_and_not_isSolvable_and_not_mulEquiv_alternatingGroup_fin_five_alt_six`

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Classification showing every finite non-solvable simple CP₁-group (every nontrivial element of prime order) is isomorphic to the alternating group A₅. (1 declaration; Suzuki 1962; Deaconescu 1989)
- *theorem, exact match* — Elimination of nontrivial solvable kernels and outer automorphisms over A₅, establishing that a CP₁-group is non-solvable iff it is isomorphic to A₅. (6 declarations; Deaconescu 1989; Higman 1957)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Suzuki 1962](https://doi.org/10.2307/1970423), *On a Class of Doubly Transitive Groups*; [Deaconescu 1989](https://doi.org/10.1090/s0002-9939-1989-0969518-2), *Classification of Finite Groups with all Elements of Prime Order*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*


### Classification of Solvable Non-Nilpotent $\mathrm{CP}_1$-Groups

`PaperLib.GroupTheory.CP1Group.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CP1Group/Solvable.lean) · 5 public theorems · 2 definitions · 972 lines

A finite group $G$ is a *$\mathrm{CP}_1$-group* (`Group.IsCP1 G`) if every non-trivial element of $G$ has prime order. While nilpotent $\mathrm{CP}_1$-groups are precisely the finite $p$-groups of exponent dividing $p$, solvable non-nilpotent $\mathrm{CP}_1$-groups have a rigid Frobenius structure established by Higman, Deaconescu, and Cheng–Deaconescu–Lang–Shi:

1. **Solvable non-nilpotent classification** (`Group.IsCP1.isSolvable_and_not_isNilpotent_iff`, `Group.isCP1_and_isSolvable_and_not_isNilpotent_iff`): a $\mathrm{CP}_1$-group $G$ is solvable and non-nilpotent if and only if $G$ is a Frobenius group $P \rtimes Q$ for distinct primes $p \neq q$, where the Frobenius kernel $P \in \mathrm{Syl}_p(G)$ has exponent $p$ and the Frobenius complement $Q \in \mathrm{Syl}_q(G)$ has order $q$.
2. **Domain witnesses**: $\mathrm{Sym}(3)$ ($p = 3, q = 2, |P| = 3$) and $A_4$ ($p = 2, q = 3, |P| = 4$, non-cyclic elementary abelian Frobenius kernel $V_4$).

**Main declarations**

- `Group.IsCP1.isSolvable_and_not_isNilpotent_iff`
- `Group.isCP1_and_isSolvable_and_not_isNilpotent_iff`
- `Group.isCP1_and_isSolvable_and_not_isNilpotent_perm_fin_three`
- `Group.isCP1_alternatingGroup_fin_four`
- `Group.isSolvable_and_not_isNilpotent_alternatingGroup_fin_four`

**Literature-linked results**

- *theorem, exact match* — Characterization of solvable non-nilpotent CP₁-groups as prime-exponent / prime-order Frobenius groups, witnessed by S₃ and A₄. (5 declarations; Higman 1957; Deaconescu 1989)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*; [Deaconescu 1989](https://doi.org/10.1090/s0002-9939-1989-0969518-2), *Classification of Finite Groups with all Elements of Prime Order*


