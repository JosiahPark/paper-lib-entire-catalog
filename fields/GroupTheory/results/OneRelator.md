# One Relator

Area `PaperLib.GroupTheory.OneRelator` of DeepMind's PaperLib: 11 modules, 223 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Coherence` | 25 | Group Coherence, Baumslag's Conjecture, and Grunewald's Non-Coherence of $F_2 \times F_2$ |
| `Corollaries` | 8 | Corollaries of Cyclicity of Torsion Centralizers in One-Relator Groups |
| `Defs` | 34 | One-Relator Groups, Normal Generator Rank, and Finite One-Relator Groups |
| `Examples` | 8 | Base-Case Witnesses and Hypothesis-Sharpness Counterexamples (under standard Lean axioms) |
| `Homology` | 13 | Torsion Element Orders, Second Integral Homology, and Free-Product Obstructions |
| `Magnus` | 5 | Magnus's Freiheitssatz, Torsion-Freeness, and Cyclic Torsion Centralizers |
| `MagnusCase1` | 10 | Case 1 (Zero Exponent Sum) and Support Reduction for Magnus's Induction |
| `MagnusCase2` | 22 | Case 2 (Nonzero Exponent Sums) for Magnus's Induction |
| `MagnusHelpers` | 20 | Group-Theoretic Helpers for Magnus's One-Relator Induction |
| `MagnusRewrite` | 75 | Reidemeister–Schreier Rewriting and Magnus's Substitution on Free Groups |
| `Newman` | 3 | Centralizer Cyclicity and Sharpness Witnesses for One-Relator Groups with Torsion |

### Group Coherence, Baumslag's Conjecture, and Grunewald's Non-Coherence of $F_2 \times F_2$

`PaperLib.GroupTheory.OneRelator.Coherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Coherence.lean) · 25 public theorems · 17 definitions · 1,006 lines

Flags: states conjecture(s)

This module introduces the coherence predicate for groups (`Group.IsCoherent`), states Baumslag's open one-relator coherence conjecture (`Group.OneRelatorCoherenceConjecture`), proves its universe-polymorphic equivalence with coherence of all one-relator groups, establishes unconditional coherence for free, finite, and cyclic groups, and proves Grunewald's counterexample showing that the finitely presented torsion-free group $F_2 \times F_2$ is not coherent (all proved under standard Lean axioms).

**Main declarations**

- `Group.IsCoherent`, `Group.isCoherent_iff`, `Group.IsCoherent.of_mulEquiv`, `Group.isCoherent_congr`, `Group.IsCoherent.of_injective`, `Group.IsCoherent.subgroup`: group coherence (every finitely generated subgroup is finitely presented) and its invariance and hereditary closure properties.
- `Group.OneRelatorCoherenceConjecture`, `Group.oneRelatorCoherenceConjecture_def`, `Group.oneRelatorCoherenceConjecture_iff_forall`: Baumslag's open conjecture (1974) that every one-relator group is coherent, and its universe-polymorphic equivalence between finite-alphabet presentations $\langle \mathrm{Fin}\, n \mid \{r\} \rangle$ and arbitrary `[Group.IsOneRelatorGroup G]`.
- `Group.isCoherent_of_isFreeGroup`, `Group.isCoherent_freeGroup`, `Group.isCoherent_of_finite`, `Group.isCoherent_of_isCyclic`: unconditional coherence of free groups (via Nielsen–Schreier), finite groups, and cyclic groups.
- `Group.grunewaldSubgroup`, `Group.grunewaldSubgroup_def`, `Group.mem_grunewaldSubgroup_iff`, `Group.grunewaldSubgroup_eq_closure`, `Group.fg_grunewaldSubgroup`, `Group.not_isFinitelyPresented_grunewaldSubgroup`, `Group.not_isCoherent_freeGroup_bool_prod`, `Group.isFinitelyPresented_freeGroup_bool_prod`, `Group.exists_isCoherent_and_not_isCoherent`, `Group.freeGroupBoolProdRelators`, `Group.freeGroupBoolProdRelators_def`, `Group.mem_freeGroupBoolProdRelators_iff`, `Group.freeGroupBoolProdEquivPresentedGroup`, `Group.freeGroupBoolProdEquivPresentedGroup_symm_of_inl`, `Group.freeGroupBoolProdEquivPresentedGroup_symm_of_inr`, `Group.freeGroupBoolProdEquivPresentedGroup_of_left`, `Group.freeGroupBoolProdEquivPresentedGroup_of_right`: Grunewald's $3$-generated non-finitely-presented fiber-product subgroup of $F_2 \times F_2$, non-coherence and finite presentability of $F_2 \times F_2$, `[Nontrivial]` witnesses, and the explicit $4$-generator, $4$-commutator-relator presentation.

**Literature-linked results**

- *conjecture, exact match* — Baumslag's open conjecture asserting that every one-relator group is coherent, i.e., every finitely generated subgroup is finitely presented. (1 declaration; Baumslag 1974)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Baumslag 1974](https://doi.org/10.1007/978-3-662-21571-5_6), *Some Problems on One-Relator Groups*; [Grunewald 1978](https://doi.org/10.1112/jlms/s2-17.3.427), *On Some Groups which cannot be Finitely Presented*


### Corollaries of Cyclicity of Torsion Centralizers in One-Relator Groups

`PaperLib.GroupTheory.OneRelator.Corollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Corollaries.lean) · 8 public theorems · 0 definitions · 124 lines

This module derives standard consequences of `Group.isCyclic_centralizer_of_isOneRelatorGroup_of_isOfFinOrder` for one-relator groups and minimal normal generator ranks of relation kernels in free groups:

1. Commutativity of centralizers of nonidentity finite-order elements in one-relator groups.
2. Obstructions to being a one-relator group from a non-cyclic or nonabelian centralizer of a nonidentity finite-order element (including an elementwise commutator witness form).
3. Normal generator rank lower bounds `2 ≤ N.normalGenRank` (and `¬ N.HasNormalGenRankLE 1`) for relation kernels `N ⊴ FreeGroup α` whose quotient `FreeGroup α ⧸ N` has a nonidentity finite-order element with non-cyclic or nonabelian centralizer.

**Main declarations**

- `Group.isMulCommutative_centralizer_of_isOneRelatorGroup_of_isOfFinOrder`
- `Group.not_isOneRelatorGroup_of_isOfFinOrder_not_isCyclic_centralizer`
- `Group.not_isOneRelatorGroup_of_isOfFinOrder_nonabelian_centralizer`
- `Group.not_isOneRelatorGroup_of_isOfFinOrder_not_commute_in_centralizer`
- `FreeGroup.two_le_normalGenRank_of_isOfFinOrder_not_isCyclic_centralizer`
- `FreeGroup.two_le_normalGenRank_of_isOfFinOrder_nonabelian_centralizer`
- `FreeGroup.not_hasNormalGenRankLE_one_of_isOfFinOrder_not_isCyclic_centralizer`
- `FreeGroup.not_hasNormalGenRankLE_one_of_isOfFinOrder_nonabelian_centralizer`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*


### One-Relator Groups, Normal Generator Rank, and Finite One-Relator Groups

`PaperLib.GroupTheory.OneRelator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Defs.lean) · 34 public theorems · 4 definitions · 615 lines

Flags: 1 formalization caveat

This module under standard Lean axioms introduces the core definitions and structural foundations for one-relator groups and minimal normal generator counts:

1. **One-relator presentations and one-relator groups**: the predicate `PresentedGroup.IsOneRelatorPresentation` for singleton relator sets and the mixin class `Group.IsOneRelatorGroup` characterizing groups isomorphic to a presented group $\langle \alpha \mid r \rangle$ on a single relator, together with universe-polymorphic isomorphism invariance (`Group.IsOneRelatorGroup.of_mulEquiv`, `Group.isOneRelatorGroup_congr`), small-alphabet transport (`Group.IsOneRelatorGroup.of_mulEquiv_presentedGroup_small`), and free group membership (`Group.isOneRelatorGroup_freeGroup`).
2. **Minimal normal generator rank**: `Subgroup.HasNormalGenRankLE` and the extended-natural-valued normal generator rank `Subgroup.normalGenRank : Subgroup G → ℕ∞`, which equals $\infty$ (`⊤`) precisely when a normal subgroup is not finitely normally generated, avoiding finite-valued defaults. We prove its exact characterization, equivalence with one-relator quotients at rank $\le 1$, and the lower bound $2 \le d_F(N)$ whenever $F / N$ fails to be a one-relator group (with exact equality $d_F(N) = 2$ when $N = \langle\!\langle r_1, r_2 \rangle\!\rangle$).
3. **Finite one-relator groups are cyclic**: a complete proof under standard Lean axioms of `Group.isCyclic_of_isOneRelatorGroup_of_finite`, combining free-factor projections off the finite relator support with Baumslag's positive-deficiency theorem (`PresentedGroup.infinite_of_pos_deficiency`).

**Main declarations**

- `PresentedGroup.IsOneRelatorPresentation`, `PresentedGroup.isOneRelatorPresentation_def`, `PresentedGroup.isOneRelatorPresentation_iff`, `PresentedGroup.isOneRelatorPresentation_singleton`, `PresentedGroup.not_isOneRelatorPresentation_empty`, `PresentedGroup.isOneRelatorPresentation_image_freeGroupCongr_iff`.
- `Group.IsOneRelatorGroup`, `Group.isOneRelatorGroup_iff`, `Group.IsOneRelatorGroup.of_mulEquiv_presentedGroup_small`, `Group.IsOneRelatorGroup.of_mulEquiv`, `Group.isOneRelatorGroup_congr`, `Group.isOneRelatorGroup_presentedGroup_singleton`, `Group.IsOneRelatorGroup.of_isOneRelatorPresentation`, `Group.isOneRelatorGroup_freeGroup`, `Group.IsOneRelatorGroup.of_mulEquiv_quotient_normalClosure_singleton`.
- `Subgroup.HasNormalGenRankLE`, `Subgroup.hasNormalGenRankLE_def`, `Subgroup.hasNormalGenRankLE_iff`, `Subgroup.HasNormalGenRankLE.mono`, `Subgroup.hasNormalGenRankLE_bot`, `Subgroup.hasNormalGenRankLE_zero_iff`, `Subgroup.normalGenRank`, `Subgroup.normalGenRank_def`, `Subgroup.normalGenRank_le_coe_iff`, `Subgroup.normalGenRank_eq_coe_iff`, `Subgroup.normalGenRank_bot`, `Subgroup.normalGenRank_eq_zero_iff`, `Subgroup.normalGenRank_normalClosure_le`, `Subgroup.normalGenRank_normalClosure_singleton_le_one`, `Subgroup.normalGenRank_le_one_iff_exists_normalClosure_singleton`, `Subgroup.normalGenRank_ne_top_iff`, `Subgroup.normalGenRank_map_mulEquiv`.
- `FreeGroup.isOneRelatorGroup_quotient_of_normalGenRank_le_one`, `FreeGroup.two_le_normalGenRank_of_not_isOneRelatorGroup`, `FreeGroup.not_hasNormalGenRankLE_one_of_not_isOneRelatorGroup`, `FreeGroup.normalGenRank_eq_two_of_eq_normalClosure_pair`.
- `Group.isCyclic_of_isOneRelatorGroup_of_finite`, `Group.not_isOneRelatorGroup_of_finite_of_not_isCyclic`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1930](https://doi.org/10.1515/crll.1930.163.141), *Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*


### Base-Case Witnesses and Hypothesis-Sharpness Counterexamples (under standard Lean axioms)

`PaperLib.GroupTheory.OneRelator.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Examples.lean) · 8 public theorems · 0 definitions · 380 lines

This module provides nontrivial positive base-case witnesses, hypothesis-sharpness counterexamples, and concrete `Subgroup.normalGenRank` computations for one-relator group theory:

1. **Positive base-case witness (`Multiplicative (ZMod n)`, $n \ge 2$)**: every finite cyclic group `Multiplicative (ZMod n)` is a one-relator group $\langle a \mid a^n \rangle$, and for $n \ge 2$ it is nontrivial, has nontrivial torsion, and every nonidentity element has cyclic centralizer (`Group.isOneRelatorGroup_multiplicative_zmod`, `Group.multiplicative_zmod_oneRelator_torsion_cyclic_centralizer`).
2. **Sharpness witness 1 (`Multiplicative (ℤ × ℤ)` — torsion hypothesis is sharp)**: the free abelian group of rank $2$ is a nontrivial torsion-free one-relator group $\langle a, b \mid [a, b] \rangle$ in which every nonidentity element has centralizer isomorphic to $\mathbb{Z} \times \mathbb{Z}$, which is not cyclic (`Group.isOneRelatorGroup_multiplicative_int_prod_int`, `Group.multiplicative_int_prod_int_sharpness_witness`).
3. **Sharpness witness 2 (`Equiv.Perm (Fin 3)` — one-relator hypothesis is sharp)**: the symmetric group $S_3$ is a nontrivial finite non-cyclic group with torsion that is unconditionally not a one-relator group under standard Lean axioms via `Group.isCyclic_of_isOneRelatorGroup_of_finite` (`Equiv.Perm.not_isOneRelatorGroup_fin_three`).
4. **Concrete `Subgroup.normalGenRank` witnesses**: rank `0` on `⊥`, rank `1` on nontrivial principal normal closures in `FreeGroup Unit`, and `2 ≤ φ.ker.normalGenRank` (with `¬ φ.ker.HasNormalGenRankLE 1`) for an explicit surjection `φ : FreeGroup (Fin 2) →* Equiv.Perm (Fin 3)`.

**Main declarations**

- `Group.isOneRelatorGroup_multiplicative_zmod`
- `Group.multiplicative_zmod_oneRelator_torsion_cyclic_centralizer`
- `Group.isOneRelatorGroup_multiplicative_int_prod_int`
- `Group.multiplicative_int_prod_int_sharpness_witness`
- `Equiv.Perm.not_isOneRelatorGroup_fin_three`
- `FreeGroup.normalGenRank_bot_unit`
- `FreeGroup.normalGenRank_normalClosure_singleton_unit_eq_one`
- `FreeGroup.exists_surjective_perm_fin_three_two_le_normalGenRank_ker`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Meskin 1972](https://doi.org/10.1090/s0002-9947-1972-0285589-5), *Nonresidually Finite One-Relator Groups*


### Torsion Element Orders, Second Integral Homology, and Free-Product Obstructions

`PaperLib.GroupTheory.OneRelator.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Homology.lean) · 13 public theorems · 7 definitions · 1,253 lines

This module establishes three structural results in one-relator group theory under standard Lean axioms:

1. **Exact order of the root of a proper-power relator (Magnus–Karrass–Solitar Corollary 4.4.11)**: for every alphabet `α : Type u`, nonidentity element `p : FreeGroup α`, and `m ≥ 1`, the image `PresentedGroup.mk {p ^ m} p` has exact order `m` (`PresentedGroup.orderOf_mk_pow_eq`), hence finite order (`PresentedGroup.isOfFinOrder_mk_pow_of_pos`), whereas at `m = 0` it has infinite order (`PresentedGroup.not_isOfFinOrder_mk_pow_zero`).
2. **Cyclicity of second integral homology of one-relator groups**: for every one-relator group `G`, `groupHomology (Rep.trivial ℤ G ℤ) 2` is cyclic (`Group.isAddCyclic_groupHomology_two_of_isOneRelatorGroup`), providing an unconditional homology obstruction (`Group.not_isOneRelatorGroup_of_not_isAddCyclic_groupHomology_two`).
3. **Free product of genus-two closed surface groups**: letting `PresentedGroup.SurfaceGroupGenusTwo = ⟨a, b, c, d | [a, b][c, d]⟩`, we prove that the surface relator is not a proper power, so both `SurfaceGroupGenusTwo` and `SurfaceGroupGenusTwo ∗ SurfaceGroupGenusTwo` are torsion-free, compute `H₂(SurfaceGroupGenusTwo, ℤ) ≃+ ℤ` and `H₂(SurfaceGroupGenusTwo ∗ SurfaceGroupGenusTwo, ℤ) ≃+ ℤ × ℤ`, and conclude that `SurfaceGroupGenusTwo ∗ SurfaceGroupGenusTwo` is a finitely presented torsion-free group that is not a one-relator group.

**Main declarations**

- `PresentedGroup.orderOf_mk_pow_eq`, `PresentedGroup.isOfFinOrder_mk_pow_of_pos`, `PresentedGroup.not_isOfFinOrder_mk_pow_zero`.
- `Group.isAddCyclic_groupHomology_two_of_isOneRelatorGroup`, `Group.not_isOneRelatorGroup_of_not_isAddCyclic_groupHomology_two`.
- `PresentedGroup.surfaceGenusTwoRel`, `PresentedGroup.surfaceGenusTwoRel_def`, `PresentedGroup.SurfaceGroupGenusTwo`, `PresentedGroup.SurfaceGroupGenusTwo_def`, `PresentedGroup.not_isProperPower_surfaceGenusTwoRel`, `PresentedGroup.isMulTorsionFree_surfaceGroupGenusTwo`, `PresentedGroup.isMulTorsionFree_surfaceGroupGenusTwo_coprod`.
- `groupHomology.H2SurfaceGroupGenusTwoAddEquiv`, `groupHomology.H2SurfaceGroupGenusTwoCoprodAddEquiv`.
- `PresentedGroup.not_isAddCyclic_H2_surfaceGroupGenusTwo_coprod`, `PresentedGroup.not_isOneRelatorGroup_surfaceGroupGenusTwo_coprod`, `PresentedGroup.isFinitelyPresented_surfaceGroupGenusTwo_coprod`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*


### Magnus's Freiheitssatz, Torsion-Freeness, and Cyclic Torsion Centralizers

`PaperLib.GroupTheory.OneRelator.Magnus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Magnus.lean) · 5 public theorems · 2 definitions · 412 lines

This module under standard Lean axioms completes the strong induction on relator length (`magnus_fin_induction`) and lifts all three main theorems to arbitrary universe-polymorphic alphabets `α : Type u` and groups `[Group.IsOneRelatorGroup G]`:

1. **Magnus's Freiheitssatz (`PresentedGroup.magnus_freiheitssatz`)**: for any cyclically reduced relator `r : FreeGroup α` and any generator `a : α` occurring in `r.toWord`, the subgroup of `PresentedGroup {r}` generated by `{x : α // x ≠ a}` is canonically free on `{x : α // x ≠ a}`.
2. **Karrass–Magnus–Solitar Torsion-Freeness (`PresentedGroup.eq_one_of_isOfFinOrder_of_not_isProperPower`)**: if `r : FreeGroup α` is not a proper power in `FreeGroup α`, then `PresentedGroup {r}` is torsion-free.
3. **Cyclic Centralizers of Finite-Order Elements (`Group.isCyclic_centralizer_of_isOneRelatorGroup_of_isOfFinOrder`)**: in any one-relator group `G`, every nonidentity element `x : G` of finite order has cyclic centralizer `Subgroup.centralizer {x}`.

**Main declarations**

- `PresentedGroup.magnus_fin_induction`
- `PresentedGroup.magnus_freiheitssatz`
- `PresentedGroup.eq_one_of_isOfFinOrder_of_not_isProperPower`
- `PresentedGroup.isCyclic_centralizer_of_isOfFinOrder`
- `Group.isCyclic_centralizer_of_isOneRelatorGroup_of_isOfFinOrder`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1930](https://doi.org/10.1515/crll.1930.163.141), *Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*


### Case 1 (Zero Exponent Sum) and Support Reduction for Magnus's Induction

`PaperLib.GroupTheory.OneRelator.MagnusCase1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/MagnusCase1.lean) · 10 public theorems · 5 definitions · 1,436 lines

This module under standard Lean axioms provides the generator-support reduction, base case $|w| = 1$, and Case 1 (some generator $t$ has zero exponent sum in $w$) of Magnus's joint induction for one-relator groups $G = \langle \mathrm{Fin}\,k \mid w^m \rangle$ ($m \ge 1$):

- **Support reduction**: splits off generators not occurring in $w$ via `PresentedGroup.equivCoprodFreeGroupOfSupport` and transfers `(F) ∧ (T) ∧ (C)`.
- **Base case $|w| = 1$**: identifies $G \simeq^* \mathrm{Multiplicative}(\mathbb{Z}/m\mathbb{Z})$ (cyclic!), immediately yielding `(F) ∧ (T) ∧ (C)`.
- **Zero exponent sum (HNN decomposition)**: given a strong induction hypothesis for all words of length $< L$, whenever `t : Fin k` occurs in $w$, `expSum t w = 0`, and the rewritten word `w₁ = rsRewrite t w` has length $< L$, realizes $G \simeq^* \mathrm{HNNExtension}(H, A, B, \varphi)$ with $A, B$ free (by IH Freiheitssatz on $H$), proving `(F) ∧ (T) ∧ (C)` for $G$.

**Main declarations**

- `PresentedGroup.MagnusIndProp`: the joint inductive predicate `(F) ∧ (T) ∧ (C)`.
- `PresentedGroup.magnusIndProp_of_equiv`, `PresentedGroup.magnusIndProp_of_isConj`: invariance of `MagnusIndProp` under generator relabeling and relator conjugacy.
- `PresentedGroup.magnusIndProp_of_all_mem_support`: splitting off unused generators.
- `PresentedGroup.magnusIndProp_length_one`: base case $L = 1$.
- `PresentedGroup.magnusIndProp_zero_expSum`: Case 1 (zero exponent sum) via HNN extension.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1930](https://doi.org/10.1515/crll.1930.163.141), *Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*


### Case 2 (Nonzero Exponent Sums) for Magnus's Induction

`PaperLib.GroupTheory.OneRelator.MagnusCase2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/MagnusCase2.lean) · 22 public theorems · 3 definitions · 838 lines

This module under standard Lean axioms proves Case 2 of Magnus's joint induction for one-relator groups $G = \langle \mathrm{Fin}\,k \mid w^m \rangle$ ($m \ge 1$) when $|w| \ge 2$ and every generator $t \in \mathrm{Fin}\,k$ occurring in $w$ has nonzero exponent sum $\varepsilon_t(w) \ne 0$:

1. **Injectivity of Magnus's substitutions on free groups**: `FreeGroup.powerSubst_injective` and `FreeGroup.magnusSubst'_injective`, together with sign-inversion automorphisms `FreeGroup.flipGenEquiv` normalizing $\varepsilon_x(w) > 0$.
2. **Amalgamated free product embedding**: when $x \ne y$ and $m' = \varepsilon_x(w) \ge 1$, $\beta = \varepsilon_y(w)$, the cyclic quotient $\theta : G \to^* \mathbb{Z}$ sending $x \mapsto -\beta$, $y \mapsto m'$ certifies that $y$ has infinite order in $G$. Forming the amalgamated free product $G *_{y = z^{m'}} \langle z \rangle$ and rewriting in generators $u = x z^\beta$ and $z$ identifies the pushout with $\langle \mathrm{Fin}\,k \mid (\Phi(w))^m \rangle$ where $\Phi = \mathrm{magnusSubst}'\,x\,y\,m'\,\beta$, so Schreier's theorem (`Group.IsPushoutSquare.injective_left`) implies that the induced map `PresentedGroup {w ^ m} →* PresentedGroup {(magnusSubst' x y m' β w) ^ m}` is **injective**.
3. **Reduction to Case 1 or strong IH**: the cyclically reduced word $w'$ of $\Phi(w)$ has $\varepsilon_y(w') = 0$, is not a proper power, and has strictly fewer than $|w|$ non-$y$ letters, so `MagnusIndProp k w' m` holds by `magnusIndProp_zero_expSum` (if $y$ occurs in $w'$) or directly by the strong induction hypothesis (if $y$ cancels out of $w'$). Injectivity of the amalgamated embedding then yields `(T)`, `(C)`, and `(F)` for all $a \ne y$; swapping the symmetric roles of $x$ and $y$ yields `(F)` for $a = y$.

**Main declarations**

- `FreeGroup.powerSubst_injective`, `FreeGroup.magnusSubst'_injective`
- `FreeGroup.flipGenEquiv`, `FreeGroup.isCyclicallyReduced_flipGenEquiv`, `FreeGroup.length_toWord_flipGenEquiv`, `FreeGroup.mem_map_fst_toWord_flipGenEquiv_iff`
- `PresentedGroup.magnusSubst'_presentedGroup_injective`
- `PresentedGroup.magnusIndProp_nonzero_expSum`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1930](https://doi.org/10.1515/crll.1930.163.141), *Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*


### Group-Theoretic Helpers for Magnus's One-Relator Induction

`PaperLib.GroupTheory.OneRelator.MagnusHelpers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/MagnusHelpers.lean) · 20 public theorems · 6 definitions · 1,371 lines

This module under standard Lean axioms provides the reusable structural lemmas on free groups, binary free products, HNN extensions, and one-relator presentations required for Magnus's Freiheitssatz, Karrass--Magnus--Solitar torsion-freeness, and cyclicity of centralizers of torsion elements in one-relator groups:

1. **Free group helpers**: cyclic reduction of conjugacy classes, maximal-root decomposition into a nonempty cyclically reduced root that is not a proper power (hence not conjugate to any proper power), and torsion-freeness.
2. **Binary free product (`Monoid.Coprod`) helpers**: canonical equivalence with `Bool`-indexed `Monoid.CoprodI`, injectivity of `Monoid.Coprod.map`, conjugacy of finite-order elements into factors, factor containment of centralizers of nonidentity factor elements, and transfer of torsion-freeness and torsion-centralizer cyclicity when one factor is torsion-free.
3. **HNN extension (`HNNExtension`) helpers**: conjugacy of finite-order elements into the base group, base-group containment of centralizers of nonidentity torsion elements when the associated subgroups are torsion-free, and transfer of torsion-freeness and torsion-centralizer cyclicity from the base group.
4. **Presented group helpers**: invariance under conjugating a single relator and splitting off generators outside the relator support as a free product with a free group.

**Main declarations**

- `FreeGroup.eq_one_of_isOfFinOrder`
- `FreeGroup.exists_isConj_isCyclicallyReduced`
- `FreeGroup.exists_isConj_pow_not_isProperPower`
- `Monoid.Coprod.map_injective`
- `Monoid.Coprod.isConj_inl_or_inr_of_isOfFinOrder`
- `Monoid.Coprod.centralizer_inl_le_range_inl`
- `Monoid.Coprod.eq_one_of_isOfFinOrder`
- `Monoid.Coprod.isCyclic_centralizer_of_isOfFinOrder`
- `HNNExtension.exists_isConj_of_of_isOfFinOrder`
- `HNNExtension.centralizer_of_le_range_of_of_isOfFinOrder`
- `HNNExtension.eq_one_of_isOfFinOrder`
- `HNNExtension.isCyclic_centralizer_of_isOfFinOrder`
- `PresentedGroup.equivOfIsConjSingleton`
- `PresentedGroup.equivCoprodFreeGroupOfSupport`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*


### Reidemeister–Schreier Rewriting and Magnus's Substitution on Free Groups

`PaperLib.GroupTheory.OneRelator.MagnusRewrite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/MagnusRewrite.lean) · 75 public theorems · 14 definitions · 1,460 lines

This module provides the two (under standard Lean axioms) free-group rewriting primitives underlying Magnus's induction on one-relator groups:

1. **Zero-exponent-sum Reidemeister–Schreier rewriting**: Given a generator $t \in \alpha$, the semidirect product $\mathrm{FreeGroup}(\{x \neq t\} \times \mathbb{Z}) \rtimes \mathbb{Z}$ yields a canonical isomorphism between $\ker(\varepsilon_t : F(\alpha) \to \mathbb{Z})$ and $F(\{x \neq t\} \times \mathbb{Z})$, mapping $t^i x t^{-i} \mapsto (x, i)$. On a cyclically reduced word $w$ of zero $t$-exponent sum in which $t$ occurs, the rewritten word $w_1$ is cyclically reduced, strictly shorter than $w$, not a proper power whenever $w$ is not, and contains letters at at least two distinct $\mathbb{Z}$-indices.
2. **Magnus's power-substitution map**: Given distinct generators $x \neq y$ and an integer $\beta$ with $m \ge 1$, the endomorphism $\Phi : F(\alpha) \to F(\alpha)$ sending $x \mapsto x y^{-\beta}$, $y \mapsto y^m$, and $z \mapsto z$ satisfies $\varepsilon_y(\Phi(w)) = m \varepsilon_y(w) - \beta \varepsilon_x(w)$, preserves non-proper-power words when $w$ contains a generator other than $y$, and strictly decreases the non-$y$ letter count of the cyclic reduction of $\Phi(w)$ below $|w|$ whenever $y$ occurs in $w$.

**Main declarations**

- `FreeGroup.expSumHom`, `FreeGroup.expSum`: exponent sum of a generator in a free group.
- `FreeGroup.rsAction`, `FreeGroup.rsSemidirectHom`, `FreeGroup.rsEval`, `FreeGroup.rsRewrite`: Reidemeister–Schreier semidirect-product homomorphism and evaluation inverse for a generator $t$.
- `FreeGroup.rsRewriteList`, `FreeGroup.isCyclicallyReduced_rsRewriteList`, `FreeGroup.toWord_rsRewrite_length_lt`, `FreeGroup.exists_snd_ne_zero_of_mem_rsRewriteList`: word-level properties of the rewritten word.
- `FreeGroup.magnusSubst'`, `FreeGroup.expSum_magnusSubst'_eq_zero`, `FreeGroup.not_isProperPower_magnusSubst'`, `FreeGroup.nonYCount_reduceCyclically_magnusSubst'_lt`: Magnus's Case 2 substitution.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Magnus 1930](https://doi.org/10.1515/crll.1930.163.141), *Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*


### Centralizer Cyclicity and Sharpness Witnesses for One-Relator Groups with Torsion

`PaperLib.GroupTheory.OneRelator.Newman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OneRelator/Newman.lean) · 3 public theorems · 0 definitions · 139 lines

This module proves the finite one-relator special case and hypothesis-sharpness witnesses associated with centralizer cyclicity in one-relator groups with torsion:

1. `Group.isCyclic_centralizer_of_isOneRelatorGroup_of_finite`: cyclicity of all centralizers in finite one-relator groups.
2. `Group.not_isCyclic_centralizer_one_presentedGroup_fin2_sq`: sharpness of the `x ≠ 1` hypothesis on the two-generator one-relator group with torsion $\langle a, b \mid a^2 \rangle$.
3. `Group.newman_sharpness_zmod2_prod`: sharpness of `Group.IsOneRelatorGroup` on the Klein four group $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `Group.isCyclic_centralizer_of_isOneRelatorGroup_of_finite`
- `Group.not_isCyclic_centralizer_one_presentedGroup_fin2_sq`
- `Group.newman_sharpness_zmod2_prod`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Newman 1968](https://doi.org/10.1090/s0002-9904-1968-12012-9), *Some results on one-relator groups*; [Karrass, Magnus & Solitar 1960](https://doi.org/10.1002/cpa.3160130107), *Elements of finite order in groups with a single defining relation*


