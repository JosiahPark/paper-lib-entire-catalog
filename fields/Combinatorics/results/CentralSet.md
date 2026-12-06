# Central Set

Area `PaperLib.Combinatorics.CentralSet` of DeepMind's PaperLib: 24 modules, 821 public theorems, 149 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 33 | Central Sets and Ultrafilter Characterizations of Piecewise Syndeticity |
| `BeiglboeckTree` | 10 | Prefix-Closed Coloring Trees and Beiglboeck's Tree Lemma |
| `CSet` | 64 | Additive $J$-Ultrafilters, $C$-Sets, the Central Sets Theorem, and $C^\ast$-Sets |
| `CSetConsequences` | 22 | Partition Regularity, Arithmetic Progressions, and Separations for C Sets |
| `CSetUltrafilter` | 5 | Idempotent J-Ultrafilters from Combinatorial C Sets |
| `CentralSetsTheorem` | 13 | Ultrafilter Characterization of C Sets and the Central Sets Theorem |
| `CombinatorialWord` | 36 | Combinatorial Words, Combinatorial J Sets, and C Sets in Arbitrary Semigroups |
| `CommutativeCSet` | 14 | Commutative C Sets and Equivalence with Combinatorial C Sets |
| `EssentialIdempotent` | 15 | The Essential Ideal and Essential Idempotents in `Ultrafilter ℤ` |
| `IdealKernel` | 115 | Right Ideals, Two-Sided Ideals, Maximal Subgroups, and the Minimal Kernel |
| `JSetFilter` | 25 | The Dual J-Filter and the Closed Two-Sided Ideal J(S) |
| `JSetPartition` | 7 | Partition Regularity of Combinatorial J Sets via Hales--Jewett |
| `KernelTransport` | 55 | Kernel Transport, Stone--Čech Homomorphisms, and Tail Finite-Sum Subsemigroups |
| `OrderedProduct` | 90 | Nonempty Finite Sets, Increasing Tuples, and Ordered Semigroup Products |
| `OrderedWord` | 34 | Block-Ordered Products, Additive Sums, and Block Combinatorial Words |
| `PartialSemigroup` | 30 | Ordered Finite Products and Stone--Čech Compactifications of Partial Semigroups |
| `PiecewiseSyndetic` | 53 | Piecewise Syndetic Subsets in Semigroups, Minimal Left Ideals, and Progression Abundance |
| `ProductsOfSums` | 13 | Additive Sums and Products of Sums in Multiplicatively Central Sets |
| `QuasiCentral` | 35 | Quasi-Central Sets in Discrete Semigroups |
| `SchurUltrafilter` | 26 | Schur Ultrafilters, Infinitary Schur Ultrafilters, and Cardinal Obstructions |
| `StoneCech` | 57 | Stone--Čech Compactification of a Discrete Semigroup |
| `StrongCentral` | 23 | Strong Central Sets, C-Sets, and Polynomial IP Recurrence |
| `StrongerTheorem` | 35 | Stronger Central Sets Theorem and Block Sequence Partial Semigroups |
| `SumProduct` | 11 | Additive `IP*` and `IP_r*` Sets, Stone--Čech Minimal Kernel, and Multiplicative Largeness |

### Central Sets and Ultrafilter Characterizations of Piecewise Syndeticity

`PaperLib.Combinatorics.CentralSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/Basic.lean) · 33 public theorems · 2 definitions · 659 lines

This module completes the Stone--Čech foundation for central sets in arbitrary semigroups under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ultrafilter characterizations of syndetic, thick, and piecewise syndetic sets**: characterizing syndeticity (`L ∩ {p | A ∈ p} ≠ ∅` for all minimal left ideals `L`), thickness (`L ⊆ {p | A ∈ p}` for some minimal left ideal `L`), and piecewise syndeticity (`∃ p ∈ K(β S), A ∈ p`), together with partition regularity of piecewise syndetic sets (with `@[to_additive]` counterparts).
2. **Central sets (`PaperLib.Set.IsCentralSet` and `PaperLib.Set.IsAddCentralSet`)**: sets belonging to a minimal idempotent ultrafilter in `β S`, multiplicative--additive transport, characterization via idempotents (`p * p = p` / `p + p = p`) in `K(β S)`, monotonicity, boundary cases (`Set.univ` and `∅`), containment of thick sets, piecewise syndeticity of central sets, partition regularity, containment of `Hindman.FP` / `Hindman.FS` sets, and the exact `ℕ+` ↔ `ℕ` equivalence.
3. **Concrete nontrivial separation witnesses on `ℕ+`**: multiples `{x : ℕ+ | (k : ℕ) ∣ (x : ℕ)}` via `Ultrafilter.extend_add_of_mem_topologicalCentre` on `ℕ+ →ₙ+ ZMod k`, even positive integers as central proper subsets, odd positive integers as syndetic and piecewise syndetic sets that are not central, singletons as non-central, and `twoPowIntervalUnion` as a thick hence central proper subset.

**Main definitions**

- `PaperLib.Set.IsCentralSet`, `PaperLib.Set.IsAddCentralSet`: central and additively central subsets of a semigroup via minimal idempotents in `Ultrafilter S`.

**Main results**

- `PaperLib.Set.isThickSet_iff_exists_isMinimalLeftIdeal_subset`, `PaperLib.Set.isAddThickSet_iff_exists_isMinimalLeftIdeal_subset`, `PaperLib.Set.isSyndeticSet_iff_forall_isMinimalLeftIdeal_inter_nonempty`, `PaperLib.Set.isAddSyndeticSet_iff_forall_isMinimalLeftIdeal_inter_nonempty`, `PaperLib.Set.isPiecewiseSyndeticSet_iff_exists_mem_minimalIdeal`, `PaperLib.Set.isAddPiecewiseSyndeticSet_iff_exists_mem_minimalIdeal`, `PaperLib.Set.IsPiecewiseSyndeticSet.exists_mem_inter_isPiecewiseSyndeticSet`, `PaperLib.Set.IsAddPiecewiseSyndeticSet.exists_mem_inter_isAddPiecewiseSyndeticSet`: ultrafilter characterizations and partition regularity.
- `PaperLib.Set.isCentralSet_def`, `PaperLib.Set.isAddCentralSet_def`, `PaperLib.Set.isAddCentralSet_multiplicative_iff`, `PaperLib.Set.isCentralSet_iff_exists_mem_minimalIdeal_idempotent`, `PaperLib.Set.isAddCentralSet_iff_exists_mem_minimalIdeal_idempotent`: unfolding equations, transport, and minimal-kernel idempotent characterizations.
- `PaperLib.Set.IsCentralSet.mono`, `PaperLib.Set.IsAddCentralSet.mono`, `PaperLib.Set.isCentralSet_univ`, `PaperLib.Set.isAddCentralSet_univ`, `PaperLib.Set.not_isCentralSet_empty`, `PaperLib.Set.not_isAddCentralSet_empty`, `PaperLib.Set.IsThickSet.isCentralSet`, `PaperLib.Set.IsAddThickSet.isAddCentralSet`, `PaperLib.Set.IsCentralSet.isPiecewiseSyndeticSet`, `PaperLib.Set.IsAddCentralSet.isAddPiecewiseSyndeticSet`, `PaperLib.Set.IsCentralSet.exists_mem_inter_isCentralSet`, `PaperLib.Set.IsAddCentralSet.exists_mem_inter_isAddCentralSet`, `PaperLib.Set.IsCentralSet.exists_FP`, `PaperLib.Set.IsAddCentralSet.exists_FS`, `PaperLib.Set.isAddCentralSet_preimage_pnatVal_iff`, `PaperLib.Set.isAddCentralSet_pnat_iff`: structural properties of central sets, Hindman IP/FS containment, and the `ℕ+` ↔ `ℕ` bridge.
- `PaperLib.Set.isAddCentralSet_dvd_pnat`, `PaperLib.Set.isAddCentralSet_even_pnat`, `PaperLib.Set.not_isAddCentralSet_odd_pnat`, `PaperLib.Set.isAddPiecewiseSyndeticSet_odd_not_isAddCentralSet_pnat`, `PaperLib.Set.not_isAddCentralSet_singleton_pnat`, `PaperLib.Set.isAddCentralSet_twoPowIntervalUnion_pnat`: concrete nontrivial witnesses on `ℕ+`.

**Literature-linked results**

- *theorem, exact match* — Ultrafilter characterizations of thick, syndetic, and piecewise syndetic sets, partition regularity, minimal-kernel idempotent characterizations of central sets, and finite product/sum containment. (23 declarations; Bergelson & Hindman 1990; Hindman, Maleki & Strauss 1996; Furstenberg 1981; Hindman & Strauss 2011)
- *theorem, close match* — Homomorphism kernel bridge between positive integers and natural numbers, plus concrete additive centrality and separation witnesses on N+. (8 declarations; Hindman & Strauss 2011; Bergelson & Hindman 1990; Furstenberg 1981)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Hindman, Maleki & Strauss 1996](https://doi.org/10.1006/jcta.1996.0048), *Central Sets and Their Combinatorial Characterization*


### Prefix-Closed Coloring Trees and Beiglboeck's Tree Lemma

`PaperLib.Combinatorics.CentralSet.BeiglboeckTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/BeiglboeckTree.lean) · 10 public theorems · 7 definitions · 479 lines

Develops prefix-closed trees `Set.IsPrefixClosedTree` on `List S`, successor sets `Set.Tree.succSet`, Beiglboeck's inductive large sets `Combinatorics.beiglboeckB`, the base covering lemma `Combinatorics.exists_mem_beiglboeckB_empty`, and the multiplicative and additive Beiglboeck coloring tree lemmas (`Combinatorics.exists_tree_beiglboeck`, `Combinatorics.exists_addTree_beiglboeck`) in Lean with standard Lean axioms.

**Main declarations**

- `Set.IsPrefixClosedTree`, `Set.isPrefixClosedTree_def`, `Set.isPrefixClosedTree_iff`, `Set.Tree.succSet`, `Set.Tree.succSet_def`, `Set.Tree.mem_succSet_iff`: prefix-closed trees on finite sequences and their one-step extension sets.
- `Combinatorics.beiglboeckB`, `Combinatorics.beiglboeckB_def`, `Combinatorics.beiglboeckB_zero`, `Combinatorics.beiglboeckB_succ`: Beiglboeck's inductive large subsets associated with a nonprincipal ultrafilter and finite hypergraph covering.
- `Combinatorics.exists_mem_beiglboeckB_empty`, `Combinatorics.exists_tree_beiglboeck`, `Combinatorics.exists_addTree_beiglboeck`: Beiglboeck's base covering lemma and multiplicative and additive semigroup coloring tree lemmas.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Beiglböck 2006](https://doi.org/10.1017/s0963548306007826), *A Multidimensional Central Sets Theorem*; [Beiglböck 2011](https://doi.org/10.1007/s11856-011-0114-5), *An ultrafilter approach to Jin's theorem*


### Additive $J$-Ultrafilters, $C$-Sets, the Central Sets Theorem, and $C^\ast$-Sets

`PaperLib.Combinatorics.CentralSet.CSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CSet.lean) · 64 public theorems · 8 definitions · 1,350 lines

This module develops the combinatorial and Stone--Čech ultrafilter theory of additive $J$-sets, $C$-sets, $\mathrm{central}^\ast$-sets, and $C^\ast$-sets in commutative additive semigroups:

1. **Additive $J$-ultrafilters and partition regularity of $J$-sets**: `Ultrafilter.addJUltrafilters S` ($J(S) \subseteq \beta S$) as a closed compact two-sided ideal containing the minimal kernel $K(\beta S)$, multiplicative--additive transport via `Ultrafilter.multiplicativeHomeomorph`, equality of `Ultrafilter.ultraMul` with scoped Stone--Čech multiplication, partition regularity of `Set.IsAddJSet` via Hales--Jewett, the ultrafilter characterization of `Set.IsAddJSet`, translation invariance in additive commutative groups, and exclusion of finite sets ($J(S) \subseteq \beta S^\ast$).
2. **$C$-sets and the Central Sets Theorem**: `Set.IsAddCSet`, its ultrafilter characterization (`Set.isAddCSet_iff_exists_idempotent_mem_addJUltrafilters`), and the Central Sets Theorem (`Set.IsAddCentralSet.isAddCSet`).
3. **Dual families ($\mathrm{central}^\ast$ and $C^\ast$) and the implication chain**: `Set.IsCentralStarSet`, `Set.IsAddCentralStarSet`, and `Set.IsAddCStarSet`, intersection duality, finite intersection closure, and $\mathrm{IP}^\ast \Rightarrow C^\ast \Rightarrow \mathrm{central}^\ast$.
4. **Cartesian products of additive $J$-sets**: `Set.IsAddJSet.prod` via an idempotent ultrafilter on nonempty finite subsets of $\mathbb{N}_+$.
5. **Concrete nontrivial witnesses**: proper $C$-sets, $C^\ast$-sets, non-$C$-sets, and a strict separation between $C^\ast$ and $\mathrm{IP}^\ast$ on $\mathbb{N}_+$ and $\mathbb{Z}$.

**Main declarations**

- `Ultrafilter.addJUltrafilters`, `Ultrafilter.mem_addJUltrafilters_multiplicativeHomeomorph_iff`, `Ultrafilter.ultraMul_eq_mul`, `Ultrafilter.isAddTwoSidedIdeal_addJUltrafilters`, `Ultrafilter.addJUltrafilters_nonempty`, `Ultrafilter.addMinimalIdeal_subset_addJUltrafilters`.
- `Set.IsAddJSet.or_of_union`, `SetFamily.hasRamseyProperty_isAddJSet`, `Set.isAddJSet_iff_exists_mem_addJUltrafilters`, `Set.isAddJSet_leftAddPreimageSet_iff`, `Set.isAddJSet_image_add_left_iff`, `Set.not_isAddJSet_finite`, `Ultrafilter.addJUltrafilters_subset_remainderSet`.
- `Set.IsAddCSet`, `Set.isAddCSet_iff_exists_idempotent_mem_addJUltrafilters`, `Set.IsAddCentralSet.isAddCSet`.
- `Set.IsCentralStarSet`, `Set.IsAddCentralStarSet`, `Set.IsAddCStarSet`, `Set.isAddCentralStarSet_iff_forall_inter_isAddCentralSet_nonempty`, `Set.isAddCStarSet_iff_forall_inter_isAddCSet_nonempty`, `Set.IsIPStar.mem_of_add_self`, `Set.IsIPStar.isAddCStarSet`, `Set.IsAddCStarSet.isAddCentralStarSet`, `Set.IsIPStar.isAddCentralStarSet`.
- `Set.IsAddJSet.prod`.
- `Set.isAddCSet_even_pnat`, `Set.not_isAddCSet_singleton_pnat`, `Set.isAddCStarSet_even_pnat`, `Set.isAddCStarSet_ne_zero_int`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hindman & Strauss 2009](https://doi.org/10.1007/s00233-009-9179-4), *Sets satisfying the Central Sets Theorem*


### Partition Regularity, Arithmetic Progressions, and Separations for C Sets

`PaperLib.Combinatorics.CentralSet.CSetConsequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CSetConsequences.lean) · 22 public theorems · 1 definitions · 609 lines

This module develops the principal combinatorial consequences of the algebraic characterization of combinatorial $C$ sets and separates $C$ sets strictly from both $J$ sets and IP-sets, building on `PaperLib.Combinatorics.CentralSet.CentralSetsTheorem`:

1. **Finite partition regularity (`Semigroup.IsCSet`, `AddSemigroup.IsCommCSet`)**: binary unions, indexed `Finset` unions, finite `Set` unions, and finite-coloring invariance.
2. **Infinite IP-configurations**: `Semigroup.IsCSet.exists_FP` and `AddSemigroup.IsCommCSet.exists_FS`.
3. **Arbitrarily long arithmetic progressions in `(ℕ+, +)`**: `AddSemigroup.exists_arithmeticProgression_of_isJSet_pnat` and `AddSemigroup.IsCommCSet.exists_arithmeticProgression_pnat`.
4. **Strict separations between IP-sets, $J$ sets, and $C$ sets**:
- `AddSemigroup.powThreeSumsPNat` belongs to an additive idempotent ultrafilter on `ℕ+` yet contains no 3-term arithmetic progression (`AddSemigroup.not_three_ap_powThreeSums_pnat`), so it is neither a $J$ set nor a $C$ set.
- `{ n : ℕ+ | Odd (n : ℕ) }` is a combinatorial $J$ set in `(ℕ+, +)` (`AddSemigroup.isJSet_odd_pnat`) that fails `AddSemigroup.IsCommCSet` (`AddSemigroup.not_isCommCSet_odd_pnat`).

**Main declarations**

- `Semigroup.IsCSet.mem_or_mem_of_union`, `Semigroup.isCSet_union_iff`, `Semigroup.IsCSet.biUnion_finset`, `Semigroup.IsCSet.sUnion_finite`, `Semigroup.IsCSet.exists_isCSet_inter_of_finite_partition`: finite partition regularity of combinatorial $C$ sets.
- `AddSemigroup.IsCommCSet.mem_or_mem_of_union`, `AddSemigroup.isCommCSet_union_iff`, `AddSemigroup.IsCommCSet.biUnion_finset`, `AddSemigroup.IsCommCSet.sUnion_finite`, `AddSemigroup.IsCommCSet.exists_isCommCSet_inter_of_finite_partition`: finite partition regularity of `AddSemigroup.IsCommCSet`.
- `Semigroup.IsCSet.exists_FP`, `AddSemigroup.IsCommCSet.exists_FS`: infinite Hindman configurations in $C$ sets.
- `AddSemigroup.exists_arithmeticProgression_of_isJSet_pnat`, `AddSemigroup.IsCommCSet.exists_arithmeticProgression_pnat`: arbitrarily long arithmetic progressions in $(\mathbb{N}^+, +)$.
- `AddSemigroup.powThreeSumsPNat`, `AddSemigroup.powThreeSumsPNat_def`, `AddSemigroup.mem_powThreeSumsPNat_iff`, `AddSemigroup.exists_isIdempotent_add_powThreeSums_pnat`, `AddSemigroup.not_three_ap_powThreeSums_pnat`, `AddSemigroup.not_isJSet_powThreeSums_pnat`, `AddSemigroup.not_isCommCSet_powThreeSums_pnat`, `AddSemigroup.isJSet_odd_pnat`, `AddSemigroup.not_isCommCSet_odd_pnat`: strict separation witnesses.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2009](https://doi.org/10.1007/s00233-009-9179-4), *Sets satisfying the Central Sets Theorem*


### Idempotent J-Ultrafilters from Combinatorial C Sets

`PaperLib.Combinatorics.CentralSet.CSetUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CSetUltrafilter.lean) · 5 public theorems · 1 definitions · 262 lines

This module establishes the tail-shift lemma for combinatorial $J$ sets and the forward direction of the algebraic characterization of combinatorial $C$ sets, building on `PaperLib.Combinatorics.CentralSet.JSetFilter` and `PaperLib.Combinatorics.CentralSet.CommutativeCSet`:

1. **Tail-shift property (`Semigroup.isJSet_exists_tail_shift`)**: given a $J$ set $A \subseteq S$, $F \in \mathcal{P}_f(\mathbb{N}^+ \to S)$, and threshold $M \in \mathbb{N}$, there exist $m$, $a$, and $t \in \mathcal{J}_m$ with $M < t_1$ such that $x(m, a, t, f) \in A$ for all $f \in F$.
2. **Idempotent $J$-ultrafilters from $C$ sets (`Semigroup.exists_idempotent_mem_jSetUltrafilters_of_isCSet`)**: every combinatorial $C$ set in a nonempty semigroup $S$ belongs to an idempotent ultrafilter $p \in J(S)$, constructed by forming a closed compact subsemigroup $T \cap J(S)$ of chain-word tails and applying Ellis's theorem.
3. **Additive commutative corollary (`AddSemigroup.exists_isIdempotent_add_jSet_of_isCommCSet`)**: every `AddSemigroup.IsCommCSet` in a nonempty `AddCommSemigroup S` belongs to an additively idempotent ultrafilter $p + p = p$ whose sets all preimage to combinatorial $J$ sets.
4. **Concrete `[Nontrivial]` witnesses**: `Semigroup.exists_idempotent_jSet_Ici_three_pnat_add` and `AddSemigroup.exists_isIdempotent_add_jSet_Ici_three_pnat` on `{ n : ℕ+ | 3 ≤ (n : ℕ) }`.

**Main declarations**

- `Semigroup.isJSet_exists_tail_shift`: shifted-$t$ combinatorial word extraction for $J$ sets.
- `Semigroup.exists_idempotent_mem_jSetUltrafilters_of_isCSet`: every $C$ set belongs to an idempotent ultrafilter in $J(S)$.
- `AddSemigroup.exists_isIdempotent_add_jSet_of_isCommCSet`: additive idempotent $J$-ultrafilter from `AddSemigroup.IsCommCSet`.
- `Semigroup.exists_idempotent_jSet_Ici_three_pnat_add`, `AddSemigroup.exists_isIdempotent_add_jSet_Ici_three_pnat`: concrete `[Nontrivial]` witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2009](https://doi.org/10.1007/s00233-009-9179-4), *Sets satisfying the Central Sets Theorem*; [Johnson 2015](https://doi.org/10.1016/j.topol.2015.03.006), *A new and simpler noncommutative central sets theorem*


### Ultrafilter Characterization of C Sets and the Central Sets Theorem

`PaperLib.Combinatorics.CentralSet.CentralSetsTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CentralSetsTheorem.lean) · 13 public theorems · 8 definitions · 640 lines

This module completes the algebraic characterization of combinatorial $C$ sets and derives the general and commutative Central Sets Theorems, building on `PaperLib.Combinatorics.CentralSet.CSetUltrafilter` and `PaperLib.Combinatorics.CentralSet.QuasiCentral`:

1. **Algebraic characterization of $C$ sets (`Semigroup.isCSet_iff_exists_isIdempotentElem_mem_jSetUltrafilters`)**: in any nonempty semigroup $S$, a subset $A \subseteq S$ is a combinatorial $C$ set if and only if $A \in p$ for some idempotent ultrafilter $p \in J(S)$, proved in the backward direction by strong recursion on finite set cardinality $|F|$ (valid for uncountable semigroups). Additive counterparts include `AddSemigroup.isCSet_iff_exists_isIdempotent_add_jSet`, `AddSemigroup.isCommCSet_iff_exists_isIdempotentElem_mem_jSetUltrafilters`, and `AddSemigroup.isCommCSet_iff_exists_isIdempotent_add_jSet`.
2. **The Central Sets Theorem**: every quasi-central set (and in particular every central set) is a combinatorial $C$ set in any semigroup (`Semigroup.IsQuasiCentralSet.isCSet`, `Semigroup.isCSet_of_isCentralSet`), and in any commutative additive semigroup $S$, every additively central, quasi-central, or $C$ set satisfies `AddSemigroup.IsCommCSet` (`AddSemigroup.isCommCSet_of_isAddCentralSet`, `AddSemigroup.IsQuasiCentralSet.isCommCSet`, `AddSemigroup.IsCSet.isCommCSet`).
3. **Concrete `[Nontrivial]` witnesses**: `AddSemigroup.isCommCSet_even_nat` and `AddSemigroup.not_isCommCSet_odd_nat` on `(ℕ, +)`.

**Main declarations**

- `Semigroup.isCSet_iff_exists_isIdempotentElem_mem_jSetUltrafilters`, `AddSemigroup.isCSet_iff_exists_isIdempotent_add_jSet`, `AddSemigroup.isCommCSet_iff_exists_isIdempotentElem_mem_jSetUltrafilters`, `AddSemigroup.isCommCSet_iff_exists_isIdempotent_add_jSet`: algebraic characterization of $C$ sets via idempotent ultrafilters in $J(S)$.
- `Semigroup.IsQuasiCentralSet.isCSet`, `Semigroup.isCSet_of_isCentralSet`, `AddSemigroup.isCSet_of_isAddCentralSet`, `AddSemigroup.IsQuasiCentralSet.isCSet`, `AddSemigroup.isCommCSet_of_isAddCentralSet`, `AddSemigroup.IsQuasiCentralSet.isCommCSet`, `AddSemigroup.IsCSet.isCommCSet`: the general and commutative Central Sets Theorems.
- `AddSemigroup.isCommCSet_even_nat`, `AddSemigroup.not_isCommCSet_odd_nat`: concrete `[Nontrivial]` parity witnesses on `(ℕ, +)`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2009](https://doi.org/10.1007/s00233-009-9179-4), *Sets satisfying the Central Sets Theorem*; [Johnson 2015](https://doi.org/10.1016/j.topol.2015.03.006), *A new and simpler noncommutative central sets theorem*


### Combinatorial Words, Combinatorial J Sets, and C Sets in Arbitrary Semigroups

`PaperLib.Combinatorics.CentralSet.CombinatorialWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CombinatorialWord.lean) · 36 public theorems · 6 definitions · 503 lines

This module develops combinatorial words $x(m, a, t, f)$, combinatorial $J$ sets, and combinatorial $C$ sets in arbitrary semigroups (without requiring identities or commutativity), building on `PaperLib.Combinatorics.CentralSet.OrderedProduct`:

1. **Combinatorial words (`Semigroup.combinatorialWord`)**: $x(m, a, t, f) = \bigl(\prod_{i=1}^m a(i) f(t_i)\bigr) a(m+1)$ for $m \in \mathbb{N}^+$, $a \in S^{m+1}$, $t \in \mathcal{J}_m$, and $f : \mathbb{N}^+ \to S$, with coefficient splicing `Semigroup.spliceCoeffs`, word concatenation (`Semigroup.combinatorialWord_mul_combinatorialWord`), left/right multiplication (`Semigroup.mul_combinatorialWord`, `Semigroup.combinatorialWord_mul`), homomorphism preservation (`MulHom.map_combinatorialWord`), additive evaluation (`Semigroup.toAdd_combinatorialWord`), and index-shift equivalences (`Semigroup.pnatSeqEquivNatSeq`, `Semigroup.increasingTupleEquivNat`).
2. **Combinatorial $J$ sets (`Semigroup.IsJSet`)**: upward closure, nonemptiness, `Set.univ`, `∅`, invariance under left/right translation images and preimages, preservation under surjective semigroup homomorphisms, and zero-based equivalence `Semigroup.isJSet_iff_nat`.
3. **Combinatorial $C$ sets (`Semigroup.IsCSet`)**: chained combinatorial word configurations, upward closure, $C \implies J$ (`Semigroup.IsCSet.isJSet`), nonemptiness, `Set.univ`, `∅`, surjective homomorphism preservation, and zero-based equivalence `Semigroup.isCSet_iff_nat`.

**Main declarations**

- `Semigroup.combinatorialWord`, `Semigroup.combinatorialWord_def`, `Semigroup.combinatorialWord_one`, `Semigroup.spliceCoeffs`, `Semigroup.spliceCoeffs_lt`, `Semigroup.spliceCoeffs_eq`, `Semigroup.spliceCoeffs_gt`, `Semigroup.spliceCoeffs_last`, `Semigroup.combinatorialWord_mul_combinatorialWord`, `Semigroup.mul_combinatorialWord`, `Semigroup.combinatorialWord_mul`, `MulHom.map_combinatorialWord`, `Semigroup.toAdd_combinatorialWord`, `Semigroup.pnatSeqEquivNatSeq`, `Semigroup.increasingTupleEquivNat`: combinatorial words and index-shift equivalences.
- `Semigroup.IsJSet`, `Semigroup.isJSet_def`, `Semigroup.isJSet_iff`, `Semigroup.IsJSet.mono`, `Semigroup.IsJSet.nonempty`, `Semigroup.isJSet_univ`, `Semigroup.not_isJSet_empty`, `Semigroup.IsJSet.mul_left_image`, `Semigroup.IsJSet.mul_right_image`, `Semigroup.IsJSet.of_mul_left_preimage`, `Semigroup.IsJSet.of_mul_right_preimage`, `Semigroup.IsJSet.map_surjective`, `Semigroup.isJSet_iff_nat`: combinatorial $J$ sets.
- `Semigroup.IsCSet`, `Semigroup.isCSet_def`, `Semigroup.isCSet_iff`, `Semigroup.IsCSet.mono`, `Semigroup.IsCSet.isJSet`, `Semigroup.IsCSet.nonempty`, `Semigroup.isCSet_univ`, `Semigroup.not_isCSet_empty`, `Semigroup.IsCSet.map_surjective`, `Semigroup.isCSet_iff_nat`: combinatorial $C$ sets.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Johnson 2015](https://doi.org/10.1016/j.topol.2015.03.006), *A new and simpler noncommutative central sets theorem*


### Commutative C Sets and Equivalence with Combinatorial C Sets

`PaperLib.Combinatorics.CentralSet.CommutativeCSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/CommutativeCSet.lean) · 14 public theorems · 6 definitions · 592 lines

This module develops the commutative formulation `AddSemigroup.IsCommCSet` of combinatorial $C$ sets in arbitrary additive commutative semigroups `(S, +)` (without requiring a zero element or countability) and proves its full equivalence with `Semigroup.IsCSet` in `Multiplicative S`:

1. **Commutative $C$ sets (`AddSemigroup.IsCommCSet`)**: sets admitting $\alpha(F) \in S$ and $H(F) \in \mathcal{P}_f(\mathbb{N}^+)$ with $F \subsetneq G \implies \max H(F) < \min H(G)$ such that every chain sum $\sum_{i=1}^k (\alpha(G_i) + \sum_{t \in H(G_i)} f_i(t))$ lies in the set, together with upward closure, nonemptiness, `Set.univ`, and `∅`.
2. **Commutative--noncommutative equivalence (`AddSemigroup.isCommCSet_iff_isCSet`)**: for any `AddCommSemigroup S` and `A : Set S`, `AddSemigroup.IsCommCSet A ↔ Semigroup.IsCSet (Multiplicative.toAdd ⁻¹' A : Set (Multiplicative S))`, proved via strong recursion on $|F|$ building phased tower blocks in `ℕ+ → S` when `Nontrivial S` and directly when `Subsingleton S`.
3. **Concrete `[Nontrivial]` separation and non-vacuity witnesses**: positive and negative witnesses on `(ℕ+, +)` (`isCSet_univ_pnat_mul`, `isCommCSet_univ_pnat`, `isCSet_Ici_three_pnat_add`, `not_isJSet_singleton_one_pnat_add`, `not_isCommCSet_singleton_one_pnat`) and on `(ℕ, *)` (`isCSet_singleton_zero_nat_mul`, `not_isJSet_singleton_one_nat_mul`).

**Main declarations**

- `AddSemigroup.IsCommCSet`, `AddSemigroup.isCommCSet_def`, `AddSemigroup.isCommCSet_iff`, `AddSemigroup.IsCommCSet.mono`, `AddSemigroup.IsCommCSet.nonempty`, `AddSemigroup.isCommCSet_univ`, `AddSemigroup.not_isCommCSet_empty`, `AddSemigroup.isCommCSet_iff_isCSet`: commutative $C$ sets and combinatorial equivalence.
- `Semigroup.isCSet_univ_pnat_mul`, `AddSemigroup.isCommCSet_univ_pnat`, `Semigroup.isCSet_Ici_three_pnat_add`, `Semigroup.not_isJSet_singleton_one_pnat_add`, `AddSemigroup.not_isCommCSet_singleton_one_pnat`, `Semigroup.isCSet_singleton_zero_nat_mul`, `Semigroup.not_isJSet_singleton_one_nat_mul`: concrete separation and non-vacuity witnesses.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2009](https://doi.org/10.1007/s00233-009-9179-4), *Sets satisfying the Central Sets Theorem*


### The Essential Ideal and Essential Idempotents in `Ultrafilter ℤ`

`PaperLib.Combinatorics.CentralSet.EssentialIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/EssentialIdempotent.lean) · 15 public theorems · 5 definitions · 1,027 lines

This module develops the closed two-sided essential ideal $\Delta^* \subseteq \beta\mathbb{Z}$ of ultrafilters whose members all have strictly positive upper Banach density, together with essential idempotent ultrafilters and their application to partition regular single linear equations over $\mathbb{Z}$ (under standard Lean axioms):

1. **One-dimensional upper Banach density calculus (`Int`)**: finite subadditivity `Int.upperBanachDensity_union_le`, translation invariance `Int.upperBanachDensity_vadd` and `Int.upperBanachDensity_sub_singleton`, and vanishing on `{0}` (`Int.upperBanachDensity_singleton_zero`).
2. **The essential ideal (`Ultrafilter.essentialIdeal`)**: definition of $\Delta^* = \{p \in \beta\mathbb{Z} \mid \forall A \in p,\, d^*(A) > 0\}$, topological closedness `Ultrafilter.isClosed_essentialIdeal`, two-sided ideal closure `Ultrafilter.isAddTwoSidedIdeal_essentialIdeal`, nonemptiness `Ultrafilter.essentialIdeal_nonempty`, and inclusion of the minimal kernel `Ultrafilter.addMinimalIdeal_subset_essentialIdeal`.
3. **Essential idempotents (`Ultrafilter.IsEssentialIdempotent`)**: minimal additive idempotents are essential (`Ultrafilter.IsEssentialIdempotent.of_isMinimalIdempotentElem`), every member of an essential idempotent contains a nonzero solution to any partition regular single linear equation over $\mathbb{Z}$ (`Ultrafilter.IsEssentialIdempotent.exists_nonzero_singleEqMatrix_mem`), and there exists an essential idempotent outside the minimal kernel (`Ultrafilter.exists_not_isMinimalIdempotentElem_isEssentialIdempotent`).

**Main declarations**

- `Int.upperBanachDensity_union_le`, `Int.upperBanachDensity_vadd`, `Int.upperBanachDensity_sub_singleton`, `Int.upperBanachDensity_singleton_zero`.
- `Ultrafilter.essentialIdeal`, `Ultrafilter.essentialIdeal_def`, `Ultrafilter.mem_essentialIdeal_iff`, `Ultrafilter.isClosed_essentialIdeal`, `Ultrafilter.isAddTwoSidedIdeal_essentialIdeal`, `Ultrafilter.essentialIdeal_nonempty`, `Ultrafilter.addMinimalIdeal_subset_essentialIdeal`.
- `Ultrafilter.IsEssentialIdempotent`, `Ultrafilter.isEssentialIdempotent_def`, `Ultrafilter.isEssentialIdempotent_iff`, `Ultrafilter.IsEssentialIdempotent.of_isMinimalIdempotentElem`, `Ultrafilter.IsEssentialIdempotent.exists_nonzero_singleEqMatrix_mem`, `Ultrafilter.exists_not_isMinimalIdempotentElem_isEssentialIdempotent`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bergelson & McCutcheon 2007](https://doi.org/10.1353/ajm.2007.0031), *Central sets and a non-commutative Roth theorem*; [Hindman, Leader & Strauss 2002](https://doi.org/10.1090/s0002-9947-02-03191-4), *Infinite partition regular matrices: solutions in central sets*


### Right Ideals, Two-Sided Ideals, Maximal Subgroups, and the Minimal Kernel

`PaperLib.Combinatorics.CentralSet.IdealKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/IdealKernel.lean) · 115 public theorems · 12 definitions · 1,305 lines

This module develops the ideal--kernel structure theory for semigroups and compact Hausdorff right topological semigroups (along with additive transport), complementing `PaperLib.Topology.Algebra.CompactRightTopological`:

1. Right ideals, principal right ideals `x * S`, minimal right ideals (`Semigroup.IsRightIdeal`, `Semigroup.principalRightIdeal`, `Semigroup.IsMinimalRightIdeal`, with `@[to_additive]`), nonempty two-sided ideals `Semigroup.IsIdeal` (with `Semigroup.IsIdeal.mul_subset_inter` and `Semigroup.IsIdeal.inter`), and minimal two-sided ideals `Semigroup.IsMinimalIdeal`.
2. Additive two-sided ideals (`AddSemigroup.IsTwoSidedIdeal`) and minimal additive idempotents (`AddSemigroup.IsMinimalIdempotentElem`), with `Multiplicative` transport.
3. Ideal--kernel structure theory: right translates `(· * s) '' L`, minimality of `principalRightIdeal e`, `Group` structures on `principalRightIdeal e ∩ L` and `R ∩ L`, `MulEquiv` isomorphisms `R₁ ∩ L₁ ≃* R₂ ∩ L₂`, the minimal kernel `K(S) = ⋃₀ {L | IsMinimalLeftIdeal S L}` (`Semigroup.minimalIdeal`, `AddSemigroup.minimalIdeal`), minimal idempotents `Semigroup.minimalIdempotents`, and the Hindman--Strauss minimal ideal theorems (`Semigroup.isIdeal_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.isMinimalIdeal_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.IsMinimalIdeal.eq_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.isMinimalIdeal_minimalIdeal`, `Semigroup.isMinimalIdempotentElem_of_mem_minimalIdeal`, `Semigroup.exists_isMinimalLeftIdeal_of_isRightTopologicalSemigroup`, `Semigroup.isMinimalIdempotentElem_iff_mem_minimalIdempotents`, `Semigroup.exists_mem_minimalIdempotents`).
4. `[Nontrivial]` witnesses on `RightZeroSemigroup (Fin 2)`, `ZMod 2`, and `ℤ` (`Semigroup.exists_nontrivial_idealKernel_witnesses`, `Semigroup.exists_nontrivial_minimalIdeal_witnesses`).

**Main declarations**

- `Semigroup.IsRightIdeal`, `Semigroup.principalRightIdeal`, `Semigroup.IsMinimalRightIdeal` (with `@[to_additive]` counterparts and `.eq_or_disjoint`).
- `Semigroup.IsIdeal`, `Semigroup.isIdeal_def`, `Semigroup.isIdeal_iff`, `Semigroup.IsIdeal.isLeftIdeal`, `Semigroup.IsIdeal.isRightIdeal`, `Semigroup.IsIdeal.nonempty`, `Semigroup.IsIdeal.mul_left`, `Semigroup.IsIdeal.mul_right`, `Semigroup.isIdeal_univ`, `Semigroup.IsIdeal.mul_subset_inter`, `Semigroup.IsIdeal.inter`.
- `Semigroup.IsMinimalIdeal`, `Semigroup.isMinimalIdeal_def`, `Semigroup.isMinimalIdeal_iff`, `Semigroup.IsMinimalIdeal.isIdeal`, `Semigroup.IsMinimalIdeal.nonempty`, `Semigroup.IsMinimalIdeal.mul_left`, `Semigroup.IsMinimalIdeal.mul_right`, `Semigroup.IsMinimalIdeal.eq_of_subset`, `Semigroup.IsMinimalIdeal.subset_of_isIdeal`, `Semigroup.IsMinimalIdeal.eq_of_isMinimalIdeal`, `Semigroup.IsMinimalLeftIdeal.subset_of_isIdeal`.
- `AddSemigroup.IsTwoSidedIdeal`, `AddSemigroup.isTwoSidedIdeal_multiplicative_iff`, `AddSemigroup.IsMinimalIdempotentElem`, `AddSemigroup.isMinimalIdempotentElem_multiplicative_iff`, `AddSemigroup.exists_isMinimalIdempotentElem_of_multiplicative`.
- `Semigroup.minimalIdeal`, `AddSemigroup.minimalIdeal`, `Semigroup.minimalIdempotents`, `Semigroup.minimalIdempotents_def`, `Semigroup.mem_minimalIdempotents_iff`, `Semigroup.IsMinimalLeftIdeal.image_mul_right`, `Semigroup.isIdeal_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.isMinimalIdeal_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.IsMinimalIdeal.eq_minimalIdeal_of_exists_isMinimalLeftIdeal`, `Semigroup.isMinimalIdempotentElem_of_mem_minimalIdeal`, `Semigroup.IsMinimalLeftIdeal.exists_left_inv_inter_principalRightIdeal`, `Semigroup.IsMinimalLeftIdeal.interPrincipalRightIdealGroup`, `Semigroup.IsMinimalLeftIdeal.isMinimalRightIdeal_principalRightIdeal`, `Semigroup.exists_isMinimalLeftIdeal_subset`, `Semigroup.exists_isMinimalLeftIdeal_of_isRightTopologicalSemigroup`, `Semigroup.exists_isMinimalRightIdeal_subset`, `Semigroup.exists_isIdempotentElem_mem_of_isMinimalRightIdeal`, `Semigroup.isMinimalRightIdeal_iff_exists_principalRightIdeal`, `Semigroup.IsMinimalRightIdeal.inter_isMinimalLeftIdeal_nonempty`, `Semigroup.IsMinimalRightIdeal.interMinimalLeftIdealGroup`, `Semigroup.IsMinimalRightIdeal.interMinimalLeftIdealMulEquiv`, `Semigroup.isTwoSidedIdeal_minimalIdeal`, `Semigroup.minimalIdeal_nonempty`, `Semigroup.minimalIdeal_subset_of_isTwoSidedIdeal`, `Semigroup.minimalIdeal_eq_sUnion_isMinimalRightIdeal`, `Semigroup.isMinimalIdempotentElem_iff_mem_minimalIdeal`, `Semigroup.isMinimalIdeal_minimalIdeal`, `Semigroup.isMinimalIdempotentElem_iff_mem_minimalIdempotents`, `Semigroup.exists_mem_minimalIdempotents`.
- `Semigroup.exists_nontrivial_idealKernel_witnesses`, `Semigroup.isMinimalLeftIdeal_singleton_rightZero`, `Semigroup.not_isRightIdeal_singleton_rightZero`, `Semigroup.minimalIdeal_rightZero`, `Semigroup.minimalIdempotents_rightZero`, `Semigroup.isMinimalIdeal_singleton_zero_int`, `Semigroup.minimalIdeal_int`, `Semigroup.zero_mem_minimalIdempotents_int`, `Semigroup.one_notMem_minimalIdeal_int`, `Semigroup.exists_nontrivial_minimalIdeal_witnesses`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hindman, Maleki & Strauss 1996](https://doi.org/10.1006/jcta.1996.0048), *Central Sets and Their Combinatorial Characterization*; [Shi & Yang 1996](https://doi.org/10.4064/fm-150-1-1-9), *Nonmetrizable topological dynamical characterization of central sets*


### The Dual J-Filter and the Closed Two-Sided Ideal J(S)

`PaperLib.Combinatorics.CentralSet.JSetFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/JSetFilter.lean) · 25 public theorems · 2 definitions · 322 lines

This module constructs the dual $J$-filter $\mathcal{K}_J(S)$ and studies the $J$-ultrafilter subspace $J(S) \subseteq \beta S$ for arbitrary semigroups, building on `PaperLib.Combinatorics.CentralSet.JSetPartition` and `PaperLib.Topology.Algebra.UltrafilterAction`:

1. **The dual $J$-filter (`Semigroup.jSetComplementFilter`)**: $\mathcal{K}_J(S) = \{ A \subseteq S : A^c \text{ is not a } J \text{ set} \}$ is a proper (`NeBot`) filter on any nonempty semigroup $S$ whose coideal equals $\{ A : \mathrm{IsJSet}\, A \}$.
2. **The $J$-ultrafilter subspace (`Semigroup.jSetUltrafilters`)**: $J(S) = \{ p \in \beta S : \forall A \in p,\; \mathrm{IsJSet}\, A \}$ coincides with `Ultrafilter.filterClosed (jSetComplementFilter S)`, is nonempty, closed, and compact in `Ultrafilter S`, satisfies $A \in \mathrm{IsJSet} \iff \exists p \in J(S),\; A \in p$, and admits coideal extension for intersection-closed families of $J$ sets.
3. **Two-sided ideal and compact subsemigroup structure of $J(S)$**: closure under left and right Stone--Čech multiplication, `IsTwoSidedIdeal`, `IsNonemptyIdeal`, `Ultrafilter.IsCompactSubsemigroup`, inclusion of `smallestIdeal (Ultrafilter S)` and its closure in $J(S)$, and existence of idempotents in $J(S)$.
4. **Concrete `[Nontrivial]` witnesses**: on `(ℕ, *)`, `pure 0 ∈ jSetUltrafilters ℕ` while `pure 1 ∉ jSetUltrafilters ℕ`; on `Multiplicative ℕ+` (and additively on `ℕ+`), `jSetUltrafilters (Multiplicative ℕ+)` is nonempty and contains an idempotent inducing a non-principal additive idempotent ultrafilter on `ℕ+`.

**Main declarations**

- `Semigroup.jSetComplementFilter`, `Semigroup.jSetComplementFilter_def`, `Semigroup.mem_jSetComplementFilter_iff`, `Semigroup.jSetComplementFilter_neBot`, `Semigroup.coideal_jSetComplementFilter`, `Semigroup.mem_coideal_jSetComplementFilter_iff`: the dual $J$-filter $\mathcal{K}_J(S)$ and its coideal.
- `Semigroup.jSetUltrafilters`, `Semigroup.jSetUltrafilters_def`, `Semigroup.mem_jSetUltrafilters_iff`, `Semigroup.jSetUltrafilters_eq_filterClosed`, `Semigroup.isClosed_jSetUltrafilters`, `Semigroup.isCompact_jSetUltrafilters`, `Semigroup.jSetUltrafilters_nonempty`, `Semigroup.isJSet_iff_exists_mem_jSetUltrafilters`, `Semigroup.exists_mem_jSetUltrafilters_of_inter_closed`: the $J$-ultrafilter subspace $J(S)$.
- `Semigroup.mul_mem_jSetUltrafilters_right`, `Semigroup.mul_mem_jSetUltrafilters_left`, `Semigroup.isTwoSidedIdeal_jSetUltrafilters`, `Semigroup.isNonemptyIdeal_jSetUltrafilters`, `Semigroup.isCompactSubsemigroup_jSetUltrafilters`, `Semigroup.smallestIdeal_subset_jSetUltrafilters`, `Semigroup.closure_smallestIdeal_subset_jSetUltrafilters`, `Semigroup.exists_isIdempotentElem_mem_jSetUltrafilters`: ideal, compact subsemigroup, and idempotent structure of $J(S)$.
- `Semigroup.pure_zero_mem_jSetUltrafilters_nat`, `Semigroup.pure_one_notMem_jSetUltrafilters_nat`, `Semigroup.jSetUltrafilters_multiplicative_pnat_nonempty`, `Semigroup.exists_isIdempotentElem_mem_jSetUltrafilters_multiplicative_pnat`, `AddSemigroup.exists_isIdempotent_add_jSet_pnat`: concrete `[Nontrivial]` witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Partition Regularity of Combinatorial J Sets via Hales--Jewett

`PaperLib.Combinatorics.CentralSet.JSetPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/JSetPartition.lean) · 7 public theorems · 2 definitions · 408 lines

This module establishes the finite partition regularity of combinatorial $J$ sets (`Semigroup.IsJSet`) in arbitrary semigroups via the Hales--Jewett combinatorial-line theorem (`Combinatorics.Line.exists_mono_in_high_dimension`), building on `PaperLib.Combinatorics.CentralSet.CombinatorialWord`:

1. **Binary partition regularity (`Semigroup.IsJSet.mem_or_mem_of_union`, `Semigroup.isJSet_union_iff`)**: if $A_1 \cup A_2$ is a $J$ set in any semigroup $S$, then either $A_1$ is a $J$ set or $A_2$ is a $J$ set.
2. **Finite union and coloring corollaries (`Semigroup.IsJSet.biUnion_finset`, `Semigroup.IsJSet.sUnion_finite`, `Semigroup.IsJSet.exists_isJSet_inter_of_finite_partition`)**: in any nonempty semigroup $S$, every finite union that forms a $J$ set contains a $J$-set piece, and every finite coloring of a $J$ set admits a monochromatic $J$-set color class.
3. **Concrete `[Nontrivial]` witnesses on `(ℕ, *)`**: `Semigroup.isJSet_even_nat_mul` and `Semigroup.not_isJSet_odd_nat_mul` witnessing the parity split of `Set.univ : Set ℕ`.

**Main declarations**

- `Semigroup.IsJSet.mem_or_mem_of_union`, `Semigroup.isJSet_union_iff`, `Semigroup.IsJSet.biUnion_finset`, `Semigroup.IsJSet.sUnion_finite`, `Semigroup.IsJSet.exists_isJSet_inter_of_finite_partition`: Hales--Jewett partition regularity of combinatorial $J$ sets.
- `Semigroup.isJSet_even_nat_mul`, `Semigroup.not_isJSet_odd_nat_mul`: concrete `[Nontrivial]` parity witnesses on `(ℕ, *)`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*


### Kernel Transport, Stone--Čech Homomorphisms, and Tail Finite-Sum Subsemigroups

`PaperLib.Combinatorics.CentralSet.KernelTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/KernelTransport.lean) · 55 public theorems · 8 definitions · 1,121 lines

This module develops functorial transport of the minimal kernel `K(S)` in compact Hausdorff right topological semigroups and Stone--Čech compactifications, together with the closed subsemigroup of tail finite sums in `Ultrafilter S`:

1. The minimal kernel of a closed subsemigroup intersecting `K(S)` equals the intersection with `K(S)`, in both multiplicative and additive settings, yielding minimal idempotents inside such closed subsemigroups.
2. Minimal kernels of product semigroups (`K(S₁ × S₂) = K(S₁) ×ˢ K(S₂)`) and preservation of the minimal kernel under surjective semigroup homomorphisms (`φ '' K(S) = K(T)`).
3. Continuity, semigroup homomorphism property, surjectivity, injectivity, and range characterization of `Ultrafilter.map`, the canonical surjective product homomorphism `Ultrafilter (S₁ × S₂) →ₙ+ Ultrafilter S₁ × Ultrafilter S₂`, and forward/backward transport of additively central and piecewise syndetic sets along homomorphisms.
4. The closed nonempty additive subsemigroup `Ultrafilter.tailFinsetSumsClosure x` of ultrafilters concentrating on all tail finite sums `Set.tailFinsetSums x m` of a sequence `x : ℕ+ → S` in a commutative additive semigroup, together with existence of idempotents and minimal idempotents.
5. Concrete `[Nontrivial]` positive and negative witnesses on `ℤ` and `ℤ × ℤ`.

**Main declarations**

- `Semigroup.image_minimalIdeal_mulEquiv`, `Semigroup.minimalIdeal_subsemigroup_eq_inter`, `Semigroup.mem_minimalIdeal_subsemigroup_iff`, `Semigroup.exists_minimalIdempotent_mem_of_closed_subsemigroup`, `AddSemigroup.minimalIdeal_subsemigroup_eq_inter`, `AddSemigroup.mem_minimalIdeal_subsemigroup_iff`, `AddSemigroup.exists_minimalIdempotent_mem_of_closed_subsemigroup`.
- `Semigroup.IsMinimalLeftIdeal.prod`, `Semigroup.minimalIdeal_prod`, `AddSemigroup.minimalIdeal_prod`, `Semigroup.IsMinimalLeftIdeal.image_of_surjective`, `Semigroup.image_minimalIdeal_of_surjective`, `AddSemigroup.image_minimalIdeal_of_surjective`.
- `Ultrafilter.continuous_map`, `Ultrafilter.map_mul_hom`, `Ultrafilter.map_add_hom`, `Ultrafilter.mapMulHom`, `Ultrafilter.mapAddHom`, `Ultrafilter.map_surjective_of_surjective`, `Ultrafilter.map_injective_of_injective`, `Ultrafilter.isClosedEmbedding_map_of_injective`, `Ultrafilter.range_map_eq_mem_range`, `Ultrafilter.isClosed_range_map`.
- `Ultrafilter.mulProdHom`, `Ultrafilter.addProdHom`, `Ultrafilter.continuous_mulProdHom`, `Ultrafilter.continuous_addProdHom`, `Ultrafilter.surjective_mulProdHom`, `Ultrafilter.surjective_addProdHom`, `Ultrafilter.image_minimalIdeal_mulProdHom`, `Ultrafilter.image_minimalIdeal_addProdHom`, `Ultrafilter.prod_mem_of_map_fst_snd`, `Ultrafilter.exists_mem_minimalIdeal_prod_map`, `Ultrafilter.exists_mem_minimalIdeal_prod_of_mem`, `Set.IsAddPiecewiseSyndeticSet.prod`.
- `Ultrafilter.image_minimalIdeal_mapAddHom_of_isAddPiecewiseSyndeticSet`, `Ultrafilter.map_mem_minimalIdeal_of_isAddPiecewiseSyndeticSet`, `Set.IsAddCentralSet.image_of_isAddPiecewiseSyndeticSet`, `Set.IsAddCentralSet.preimage_of_injective_inter_range`, `Set.isAddCentralSet_preimage_iff_inter_range`, `Set.IsAddCentralSet.inter_isIPStar`, `Set.IsAddCentralSet.preimage_of_injective_of_forall_idempotent`, `Set.IsAddCentralSet.preimage_of_injective_of_isIPStar`.
- `Set.tailFinsetSums`, `Set.apply_mem_tailFinsetSums`, `Set.tailFinsetSums_nonempty`, `Set.tailFinsetSums_anti`, `Ultrafilter.tailFinsetSumsClosure`, `Ultrafilter.isClosed_tailFinsetSumsClosure`, `Ultrafilter.tailFinsetSumsClosure_nonempty`, `Ultrafilter.tailFinsetSumsClosure_add_mem`, `Ultrafilter.tailFinsetSumsSubsemigroup`, `Ultrafilter.exists_idempotent_mem_tailFinsetSumsClosure`, `Ultrafilter.exists_minimalIdempotent_mem_tailFinsetSumsClosure`.
- `Ultrafilter.exists_nontrivial_kernelTransport_witnesses`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Shi & Yang 1996](https://doi.org/10.4064/fm-150-1-1-9), *Nonmetrizable topological dynamical characterization of central sets*


### Nonempty Finite Sets, Increasing Tuples, and Ordered Semigroup Products

`PaperLib.Combinatorics.CentralSet.OrderedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/OrderedProduct.lean) · 90 public theorems · 23 definitions · 740 lines

This module develops identity-free finite operations and index-tuple primitives in arbitrary semigroups (without requiring `One` or `Zero`):

1. **Nonempty finite subsets (`Semigroup.NonemptyFinset`)**: $\mathcal{P}_f(\alpha) = \{ F : \mathrm{Finset}\ \alpha \mid F.\mathrm{Nonempty} \}$, order/membership API, injective strict-subset image preservation (`Semigroup.NonemptyFinset.ssubset_image_of_injective`), extrema (`min'`, `max'`), and commutative identity-free products/sums (`Semigroup.NonemptyFinset.prod` / `Semigroup.NonemptyFinset.sum`) via `WithOne`/`WithZero`.
2. **Strictly increasing tuples (`Semigroup.IncreasingTuple`)**: $\mathcal{J}_m = \{ t : \mathrm{Fin}\ m \to \mathbb{N}^+ \mid \mathrm{StrictMono}\ t \}$, endpoints `first`/`last`, singletons, monotone concatenation `append`, and conversion to/from `NonemptyFinset ℕ+`.
3. **Ordered nonempty products and sums (`Semigroup.finProd` / `AddSemigroup.finSum`)**: one-based/recursive identities, `append` splitting, `MulHom`/`AddHom` preservation, commutative `NonemptyFinset` correspondence, `Multiplicative`/`toAdd` bridge, and `snocSeq` chain extensions together with `Semigroup.infinite_pnat_fun`.
4. **Concrete identity-free witnesses on `ℕ+`**: separating non-commutative / ordered `finProd` and `finSum` evaluations from monoidal identity defaults.

**Main declarations**

- `Semigroup.NonemptyFinset`, `Semigroup.NonemptyFinset.toFinset`, `Semigroup.NonemptyFinset.nonempty`, `Semigroup.NonemptyFinset.mk'`, `Semigroup.NonemptyFinset.ext`, `Semigroup.NonemptyFinset.singleton`, `Semigroup.NonemptyFinset.insert`, `Semigroup.NonemptyFinset.union`, `Semigroup.NonemptyFinset.image`, `Semigroup.NonemptyFinset.ssubset_image_of_injective`, `Semigroup.NonemptyFinset.card`, `Semigroup.NonemptyFinset.min'`, `Semigroup.NonemptyFinset.max'`, `Semigroup.NonemptyFinset.prod`, `Semigroup.NonemptyFinset.sum`, `Semigroup.NonemptyFinset.prod_ofAdd`, `Semigroup.NonemptyFinset.toAdd_prod`: nonempty finite subsets and commutative operations.
- `Semigroup.IncreasingTuple`, `Semigroup.IncreasingTuple.first`, `Semigroup.IncreasingTuple.last`, `Semigroup.IncreasingTuple.first_le_last`, `Semigroup.IncreasingTuple.singleton`, `Semigroup.IncreasingTuple.append`, `Semigroup.IncreasingTuple.toNonemptyFinset`, `Semigroup.NonemptyFinset.toIncreasingTuple`: strictly increasing positive-integer tuples.
- `Semigroup.finProd`, `AddSemigroup.finSum`, `Semigroup.finProd_one`, `AddSemigroup.finSum_one`, `Semigroup.finProd_castSucc`, `Semigroup.finProd_succ`, `Semigroup.finProd_append`, `AddSemigroup.finSum_append`, `Semigroup.finProd_eq_list_prod`, `Semigroup.finProd_eq_prod`, `AddSemigroup.finSum_eq_sum`, `Semigroup.finProd_increasingTuple`, `AddSemigroup.finSum_increasingTuple`, `Semigroup.finProd_mul_distrib`, `AddSemigroup.finSum_add_distrib`, `MulHom.map_finProd`, `AddHom.map_finSum`, `Semigroup.finProd_ofAdd`, `Semigroup.toAdd_finProd`: ordered nonempty products and sums.
- `Semigroup.infinite_pnat_fun`, `Semigroup.snocSeq`, `Semigroup.snocSeq_zero`, `Semigroup.snocSeq_last`, `Semigroup.snocSeq_strictMono`, `Semigroup.mem_snocSeq`, `Semigroup.finProd_snocSeq`: sequence infinity and tuple extension helpers.
- `Semigroup.finSum_pnat_witness`: concrete identity-free witness on `(ℕ+, +)`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Johnson 2015](https://doi.org/10.1016/j.topol.2015.03.006), *A new and simpler noncommutative central sets theorem*


### Block-Ordered Products, Additive Sums, and Block Combinatorial Words

`PaperLib.Combinatorics.CentralSet.OrderedWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/OrderedWord.lean) · 34 public theorems · 4 definitions · 385 lines

Develops the elementwise strict block order `Finset.BlockLt` on finsets in a linear order or preorder, the increasing ordered product `Semigroup.orderedProd` in an arbitrary semigroup, its additive counterpart `AddSemigroup.orderedAddProd`, and block-substituted combinatorial words `Semigroup.blockWord`.

**Main declarations**

- `Finset.BlockLt`, `Finset.blockLt_def`, `Finset.blockLt_iff`, `Finset.blockLt_singleton`, `Finset.blockLt_iff_max'_lt_min'`, `Finset.BlockLt.disjoint`, `Finset.BlockLt.trans`, `Finset.BlockLt.mono`: elementwise strict block order on finsets.
- `Semigroup.prod_sort_coe_ne_one`, `Semigroup.orderedProd`, `Semigroup.orderedProd_def`, `Semigroup.coe_orderedProd`, `Semigroup.orderedProd_singleton`, `Semigroup.orderedProd_union_of_blockLt`, `Semigroup.orderedProd_congr`, `Semigroup.map_orderedProd`, `Semigroup.orderedProd_eq_prod`, `Semigroup.orderedProd_map`, `Semigroup.orderedProd_univ_fin_pnat_one`, `Semigroup.orderedProd_univ_fin_succ_right`: increasing ordered products in arbitrary semigroups.
- `AddSemigroup.orderedAddProd`, `AddSemigroup.orderedAddProd_def`, `AddSemigroup.orderedAddProd_singleton`, `AddSemigroup.orderedAddProd_union_of_blockLt`, `AddSemigroup.orderedAddProd_eq_nonemptyAddSum`, `AddSemigroup.orderedAddProd_eq_sum`, `AddSemigroup.orderedAddProd_congr`, `AddSemigroup.orderedAddProd_map`, `AddSemigroup.map_orderedAddProd`: increasing ordered sums in additive semigroups.
- `Semigroup.blockWord`, `Semigroup.blockWord_def`, `Semigroup.blockWord_zero`, `Semigroup.blockWord_succ`, `Semigroup.blockWord_eq_combWord_singleton`, `Semigroup.blockWord_congr`, `Semigroup.map_blockWord`, `Semigroup.mul_blockWord`, `Semigroup.blockWord_mul`: block-substituted combinatorial words.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Johnson 2015](https://doi.org/10.1016/j.topol.2015.03.006), *A new and simpler noncommutative central sets theorem*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*


### Ordered Finite Products and Stone--Čech Compactifications of Partial Semigroups

`PaperLib.Combinatorics.CentralSet.PartialSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/PartialSemigroup.lean) · 30 public theorems · 9 definitions · 930 lines

Building on the canonical `PartialSemigroup` and `PartialSemigroup.IsAdequate` API from `PaperLib.Topology.Algebra.BetaSemigroup.PartialSemigroup`, this module develops ordered finite semigroup products, the scoped partial semigroup extension on the entire Stone--Čech compactification `Ultrafilter S` together with its compact Hausdorff right topological subsemigroup `Hindman.deltaSet S`, and unique-representation finite product partial semigroups:

1. **Ordered finite semigroup products (`List.semigroupProd`, `Finset.sortedSemigroupProd`)**: left-to-right products and sums of nonempty lists and nonempty linearly indexed finsets in arbitrary semigroups, with concatenation, commutativity, and `Finset.prod` / `ℕ+` bridges.
2. **Stone--Čech compactification of discrete partial semigroups (`Hindman.deltaSet`, `Hindman.UltrafilterPartialSemigroup`)**: the closed subsemigroup $\delta S = \bigcap_{x \in S} \overline{\phi(x)} = \bigcap_H \overline{\sigma(H)}$, the scoped partial semigroup `Hindman.UltrafilterPartialSemigroup.instPartialSemigroup` on `Ultrafilter S`, Hindman--McCutcheon Lemma 2.4 (`Hindman.UltrafilterPartialSemigroup.pmul_pure_eq_some` and `Hindman.UltrafilterPartialSemigroup.pmul_eq_some_of_mem_deltaSet`), the compact Hausdorff right topological semigroup structure on `Hindman.deltaSet S`, and existence of idempotents and minimal idempotents in `Hindman.deltaSet S` (Hindman--McCutcheon Theorem 2.6).
3. **Unique-product finite product semigroups and separating witnesses (`Hindman.FinProdSet`)**: `Hindman.finProdPartialSemigroup`, `Hindman.isAdequate_finProdSet`, binary-power uniqueness `Hindman.two_pow_sum_injective`, and `Hindman.exists_nontrivial_partialSemigroup_witnesses` combining `PartialSemigroup.instOfSemigroup ℕ+`, `PartialSemigroup.RectMatrix ℤ`, and `Hindman.FinProdSet`.

**Main declarations**

- `List.semigroupProd`, `List.addSemigroupSum`, `Finset.sortedSemigroupProd`, `Finset.sortedAddSemigroupSum`, `PNat.coe_sortedAddSemigroupSum`.
- `Hindman.deltaSet`, `Hindman.deltaSet_eq_iInter_closure_phi`, `Hindman.deltaSet_eq_iInter_closure_sigma`, `Hindman.isClosed_deltaSet`, `Hindman.deltaSet_nonempty`, `Hindman.deltaSet_instOfSemigroup_eq_univ`.
- `Hindman.UltrafilterPartialSemigroup.instPartialSemigroup`, `Hindman.UltrafilterPartialSemigroup.pmul_pure_eq_some`, `Hindman.UltrafilterPartialSemigroup.pmul_eq_some_of_mem_deltaSet`, `Hindman.UltrafilterPartialSemigroup.pmul_mem_deltaSet`, `Hindman.UltrafilterPartialSemigroup.instSemigroupDeltaSet`, `Hindman.UltrafilterPartialSemigroup.instCompactSpaceDeltaSet`, `Hindman.UltrafilterPartialSemigroup.instIsRightTopologicalSemigroupDeltaSet`, `Hindman.UltrafilterPartialSemigroup.exists_isIdempotentElem_deltaSet`, `Hindman.UltrafilterPartialSemigroup.exists_isMinimalIdempotentElem_deltaSet`.
- `Hindman.FinProdSet`, `Hindman.finProdMul`, `Hindman.finProdPartialSemigroup`, `Hindman.finProdPartialSemigroup_mem_phi_iff`, `Hindman.isAdequate_finProdSet`, `Hindman.two_pow_sum_injective`, `Hindman.exists_nontrivial_partialSemigroup_witnesses`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & McCutcheon 2001](https://doi.org/10.1016/s0012-365x(00)00385-x), *VIP systems in partial semigroups*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Piecewise Syndetic Subsets in Semigroups, Minimal Left Ideals, and Progression Abundance

`PaperLib.Combinatorics.CentralSet.PiecewiseSyndetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/PiecewiseSyndetic.lean) · 53 public theorems · 2 definitions · 1,076 lines

This module formalizes piecewise syndetic subsets in arbitrary semigroups and groups (together with their `@[to_additive]` additive counterparts), proves the semigroup intersection characterization `A = Y ∩ T` (syndetic intersected with thick) and group left-translation invariance, establishes exact equivalences on `ℕ` with `PaperLib.Combinatorics.Ramsey.Syndetic` and on `ℕ+` via `PNat.val`, develops the Hindman--Strauss minimal-left-ideal and closure characterizations in `Ultrafilter α`, proves the Furstenberg--Glasner progression abundance theorem in additive commutative monoids and `ℤ`, and supplies nontrivial positive and negative witnesses on `ℕ+`, `ℕ`, and `ℤ`.

**Main definitions**

- `Set.IsPiecewiseSyndeticSet`, `Set.IsAddPiecewiseSyndeticSet`: piecewise syndetic subsets in semigroups and additive semigroups.
- `Ultrafilter.minimalAddUnion`: the union `K(β α)` of all minimal closed left ideals of `Ultrafilter α` under `Ultrafilter.ultraAdd`.

**Main results**

- `Set.isPiecewiseSyndeticSet_def`, `Set.isAddPiecewiseSyndeticSet_def`, `Set.isPiecewiseSyndeticSet_iff`, `Set.isAddPiecewiseSyndeticSet_iff`, `Set.IsPiecewiseSyndeticSet.mono`, `Set.IsAddPiecewiseSyndeticSet.mono`, `Set.isPiecewiseSyndeticSet_univ`, `Set.isAddPiecewiseSyndeticSet_univ`, `Set.not_isPiecewiseSyndeticSet_empty`, `Set.not_isAddPiecewiseSyndeticSet_empty`, `Set.IsSyndeticSet.isPiecewiseSyndeticSet`, `Set.IsAddSyndeticSet.isAddPiecewiseSyndeticSet`, `Set.IsThickSet.isPiecewiseSyndeticSet`, `Set.IsAddThickSet.isAddPiecewiseSyndeticSet`, `Set.IsSyndeticSet.inter_isThickSet`, `Set.IsAddSyndeticSet.inter_isAddThickSet`, `Set.isPiecewiseSyndeticSet_iff_exists_isSyndeticSet_inter_isThickSet`, `Set.isAddPiecewiseSyndeticSet_iff_exists_isAddSyndeticSet_inter_isAddThickSet`: upward closure, boundary cases, inclusions from syndetic/thick sets, and the syndetic-intersection-thick equivalence in arbitrary semigroups.
- `Set.IsPiecewiseSyndeticSet.preimage_mul_left`, `Set.IsAddPiecewiseSyndeticSet.preimage_add_left`, `Set.isPiecewiseSyndeticSet_leftPreimageSet_iff`, `Set.isAddPiecewiseSyndeticSet_leftAddPreimageSet_iff`: left-translation invariance in groups.
- `Set.isAddSyndeticSet_nat_iff_isSyndetic`, `Set.isAddThickSet_nat_iff_isThick`, `Set.isAddPiecewiseSyndeticSet_nat_iff_isPiecewiseSyndetic`, `Set.isAddThickSet_preimage_pnatVal_iff`, `Set.isAddSyndeticSet_preimage_pnatVal_iff`, `Set.isAddPiecewiseSyndeticSet_preimage_pnatVal_iff`, `Set.isAddThickSet_pnat_iff`, `Set.isAddSyndeticSet_pnat_iff`, `Set.isAddPiecewiseSyndeticSet_pnat_iff`: exact equivalences on `ℕ` and `ℕ+`.
- `Ultrafilter.minimalAddUnion_def`, `Ultrafilter.mem_minimalAddUnion_iff`, `Ultrafilter.minimalAddUnion_nonempty`, `Ultrafilter.ultraAdd_mem_minimalAddUnion_left`, `Ultrafilter.ultraAdd_mem_minimalAddUnion_right`, `Ultrafilter.closure_minimalAddUnion_nonempty`, `Ultrafilter.ultraAdd_mem_closure_minimalAddUnion_left`, `Ultrafilter.ultraAdd_mem_closure_minimalAddUnion_right`, `Set.isAddPiecewiseSyndeticSet_iff_exists_minimal_closedLeftIdeal`, `Set.isAddPiecewiseSyndeticSet_iff_closure_minimalAddUnion`: two-sided `Ultrafilter.ultraAdd` invariance of `K(β α)` and its closure, and the Hindman--Strauss minimal-left-ideal characterizations of additive piecewise syndeticity.
- `Set.IsAddPiecewiseSyndeticSet.arithProgProd`, `Int.isAddPiecewiseSyndeticSet_arithProg`, `Int.isAddPiecewiseSyndeticSet_arithProg_subset`: the Furstenberg--Glasner progression abundance theorem in commutative additive monoids and specializations to `ℤ`.
- `Set.isAddThickSet_twoPowIntervalUnion_pnat`, `Set.isAddSyndeticSet_even_pnat`, `Set.isAddSyndeticSet_odd_pnat`, `Set.isAddPiecewiseSyndeticSet_even_inter_twoPowIntervalUnion_pnat`, `Set.not_isAddThickSet_singleton_pnat`, `Set.not_isAddSyndeticSet_singleton_pnat`, `Set.not_isAddPiecewiseSyndeticSet_singleton_pnat`, their `ℕ` counterparts, and `Int.isAddSyndeticSet_even`, `Int.isAddPiecewiseSyndeticSet_even`, `Int.not_isAddThickSet_even`, `Int.isAddPiecewiseSyndeticSet_arithProg_even`, `Int.exists_proper_isAddPiecewiseSyndeticSet_not_isAddThickSet`, `Int.not_isAddPiecewiseSyndeticSet_singleton_zero`: concrete nontrivial positive and negative witnesses on `ℕ+`, `ℕ`, and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves the syndetic-inter-thick decomposition, natural-number and PNat bridges, the Hindman-Strauss minimal-left-ideal closure characterization of piecewise syndetic sets, and the Furstenberg-Glasner progression abundance theorem. (36 declarations; Brown 1971; Bergelson & Hindman 1990; Hindman & Strauss 2011; Beiglböck, Bergelson, Hindman & Strauss 2005)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Brown 1971](https://doi.org/10.2140/pjm.1971.36.285), *An interesting combinatorial method in the theory of locally finite semigroups*; [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Beiglböck, Bergelson, Hindman & Strauss 2005](https://doi.org/10.1016/j.jcta.2005.11.003), *Multiplicative structures in additively large sets*


### Additive Sums and Products of Sums in Multiplicatively Central Sets

`PaperLib.Combinatorics.CentralSet.ProductsOfSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/ProductsOfSums.lean) · 13 public theorems · 5 definitions · 580 lines

This module develops additive finite-sum configurations inside multiplicatively piecewise syndetic sets in `ℕ+` and Bowen's products-of-sums structure theorem for multiplicatively central sets in `ℕ+`:

1. **Positive-integer nonempty finite sums (`PNat.finsetSum`)**: Nonempty `Finset`-sums in `ℕ+` together with natural-number coercion and singleton evaluation.
2. **Additive finite sums in multiplicatively piecewise syndetic sets**: Combining the structural characterization of `Set.IsPiecewiseSyndeticSet` with the quantitative multicolor Folkman bound (`Combinatorics.exists_folkman_bound_fin`), every multiplicatively piecewise syndetic set `D ⊆ ℕ+` contains arbitrarily large finite sets above any prescribed lower bound whose nonempty subset sums all lie in `D` (`Set.IsPiecewiseSyndeticSet.exists_finset_card_fs_subset_pnat`), and hence contains additive `IP_n`-sets of every length (`Set.IsPiecewiseSyndeticSet.exists_isIPrSet_subset_pnat`).
3. **Products-of-sums in multiplicatively central sets**: Every multiplicatively central set `C ⊆ ℕ+` admits a sequence of pairwise disjoint finite subsets `S i ⊆ ℕ+` of prescribed cardinalities such that every nonempty finite product of nonempty subset sums from distinct `S i` belongs to `C` (`Set.IsCentralSet.exists_pairwiseDisjoint_finset_nat_prod_sum_mem`, `Set.IsCentralSet.exists_pairwiseDisjoint_finset_prod_sum_mem`, `Set.IsCentralSet.exists_finset_seq_prod_inter_sum_mem`), yielding sequences of additive `IP_{n m}`-sets whose nonempty cross-products lie in `C` (`Set.IsCentralSet.exists_isIPrSet_seq_prod_mem`).
4. **Concrete nontrivial witnesses and sharpness**: Even positive integers form a proper multiplicatively thick and central subset of `ℕ+` omitting `1` (establishing sharpness of the nonemptiness hypothesis on index sets), whereas odd positive integers fail to be multiplicatively central.

**Main declarations**

- `PNat.finsetSum`, `PNat.finsetSum_def`, `PNat.coe_finsetSum`, `PNat.finsetSum_singleton`.
- `Set.IsPiecewiseSyndeticSet.exists_finset_card_fs_subset_pnat`, `Set.IsPiecewiseSyndeticSet.exists_isIPrSet_subset_pnat`.
- `Set.IsCentralSet.exists_pairwiseDisjoint_finset_nat_prod_sum_mem`, `Set.IsCentralSet.exists_pairwiseDisjoint_finset_prod_sum_mem`, `Set.IsCentralSet.exists_finset_seq_prod_inter_sum_mem`, `Set.IsCentralSet.exists_isIPrSet_seq_prod_mem`.
- `Set.isThickSet_even_pnat`, `Set.isCentralSet_even_pnat`, `Set.exists_isCentralSet_one_notMem_pnat`, `Set.not_isCentralSet_odd_pnat`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bowen 2025](https://doi.org/10.1016/j.aim.2024.110095), *Monochromatic products and sums in 2-colorings of N*; [Bowen & Sabok 2024](https://doi.org/10.1017/fmp.2024.19), *Monochromatic products and sums in the rationals*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*


### Quasi-Central Sets in Discrete Semigroups

`PaperLib.Combinatorics.CentralSet.QuasiCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/QuasiCentral.lean) · 35 public theorems · 2 definitions · 403 lines

This module builds on `PaperLib.Combinatorics.CentralSet.Basic` and `PaperLib.Topology.Algebra.UltrafilterAction` to bridge central sets to `Semigroup.smallestIdeal (Ultrafilter S)` and develop quasi-central sets in both multiplicative and additive semigroups:

1. **Central--smallest-ideal bridge**: `Set.isCentralSet_iff_exists_mem_smallestIdeal_idempotent` and the implication `Set.IsCentralSet.isQuasiCentralSet` (and additive counterpart).
2. **Quasi-central sets (`Semigroup.IsQuasiCentralSet` and `AddSemigroup.IsQuasiCentralSet`)**: sets belonging to an idempotent $p \in \overline{K(\beta S)}$, nonemptiness, exclusion of `∅`, `Set.univ`, upward closure, binary/finite/`Finset` partition regularity, and containment of `Hindman.FP` and `Hindman.FS` configurations.
3. **`[Nontrivial]` separation witnesses**: in `(ℕ, *)`, `smallestIdeal (Ultrafilter ℕ) = {pure 0}`, `{0}` is central, and `{1}` is neither quasi-central nor central; in `(ℕ, +)`, `{ n : ℕ | Even n }` is additively central, whereas `{ n : ℕ | Odd n }` and `{0}` are not additively quasi-central.

**Main declarations**

- `Set.isCentralSet_iff_exists_mem_smallestIdeal_idempotent`, `Set.IsCentralSet.isQuasiCentralSet`, `Set.IsAddCentralSet.isQuasiCentralSet`: central--quasi-central bridges.
- `Semigroup.IsQuasiCentralSet`, `Semigroup.isQuasiCentralSet_def`, `Semigroup.isQuasiCentralSet_iff`, `Semigroup.IsQuasiCentralSet.nonempty`, `Semigroup.not_isQuasiCentralSet_empty`, `Semigroup.IsQuasiCentralSet.mono`, `Semigroup.IsQuasiCentralSet.union`, `Semigroup.IsQuasiCentralSet.sUnion_finite`, `Semigroup.IsQuasiCentralSet.biUnion_finset`, `Semigroup.IsQuasiCentralSet.exists_isQuasiCentralSet_inter_of_finite_partition`, `Semigroup.IsQuasiCentralSet.exists_FP`, `Semigroup.isQuasiCentralSet_univ`: multiplicative quasi-central sets.
- `AddSemigroup.IsQuasiCentralSet`, `AddSemigroup.isQuasiCentralSet_def`, `AddSemigroup.isQuasiCentralSet_iff_multiplicative`, `AddSemigroup.isQuasiCentralSet_iff`, `AddSemigroup.IsQuasiCentralSet.nonempty`, `AddSemigroup.not_isQuasiCentralSet_empty`, `AddSemigroup.IsQuasiCentralSet.mono`, `AddSemigroup.IsQuasiCentralSet.union`, `AddSemigroup.IsQuasiCentralSet.sUnion_finite`, `AddSemigroup.IsQuasiCentralSet.biUnion_finset`, `AddSemigroup.IsQuasiCentralSet.exists_isQuasiCentralSet_inter_of_finite_partition`, `AddSemigroup.IsQuasiCentralSet.exists_isIdempotent_add`, `AddSemigroup.IsQuasiCentralSet.exists_FS`, `AddSemigroup.isQuasiCentralSet_univ`: additive quasi-central sets.
- `Semigroup.smallestIdeal_ultrafilter_nat`, `Semigroup.isCentralSet_singleton_zero_nat`, `Semigroup.not_isQuasiCentralSet_singleton_one_nat`, `Semigroup.not_isCentralSet_singleton_one_nat`, `AddSemigroup.even_mem_of_isIdempotentElem_add`, `AddSemigroup.isCentralSet_even_nat`, `AddSemigroup.not_isQuasiCentralSet_odd_nat`, `AddSemigroup.not_isQuasiCentralSet_singleton_zero_nat`: `[Nontrivial]` witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hindman, Maleki & Strauss 1996](https://doi.org/10.1006/jcta.1996.0048), *Central Sets and Their Combinatorial Characterization*


### Schur Ultrafilters, Infinitary Schur Ultrafilters, and Cardinal Obstructions

`PaperLib.Combinatorics.CentralSet.SchurUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/SchurUltrafilter.lean) · 26 public theorems · 5 definitions · 1,186 lines

This module develops the paper-independent Stone--Čech and ultrafilter theory of Schur ultrafilters (due to Protasov and Bardyla--Zlatoš):

1. Schur ultrafilters (`Ultrafilter.IsSchur`, `Ultrafilter.IsAddSchur`) and infinitary Schur ultrafilters (`Ultrafilter.IsInfinitarySchur`, `Ultrafilter.IsAddInfinitarySchur`) on arbitrary multiplicative and additive structures `S : Type*`, together with the hierarchy free idempotent -> infinitary Schur -> Schur.
2. Subspaces of free Schur ultrafilters (`Ultrafilter.freeSchurUltrafilters`), free infinitary Schur ultrafilters (`Ultrafilter.freeInfinitarySchurUltrafilters`), and free non-infinitary Schur ultrafilters (`Ultrafilter.freeFinSchurUltrafilters`), plus additive counterparts.
3. Cardinal and topological obstructions: free idempotent ultrafilters on countable groups are not weak P-points (`Ultrafilter.IsWeakPPoint`); free Schur ultrafilters on commutative groups admit arbitrarily many witnesses in every member (`Ultrafilter.IsAddSchur.exists_finset_add_mem_card_eq`); free infinitary Schur ultrafilters on countable groups do not have countable pseudo-intersections and are not P-points (`Ultrafilter.IsPPointOn`); and Schur ultrafilters on countable commutative groups are not selective (`Ultrafilter.IsSelectiveOn`).
4. Concrete separation and non-vacuity witnesses on `ℤ`.

**Main declarations**

- `Ultrafilter.IsSchur`, `Ultrafilter.IsAddSchur`, `Ultrafilter.IsInfinitarySchur`, `Ultrafilter.IsAddInfinitarySchur`, `Ultrafilter.IsInfinitarySchur.isSchur`, `Ultrafilter.isInfinitarySchur_of_mul_self`, `Ultrafilter.isInfinitarySchur_of_isIdempotentElem`.
- `Ultrafilter.freeSchurUltrafilters`, `Ultrafilter.freeAddSchurUltrafilters`, `Ultrafilter.freeInfinitarySchurUltrafilters`, `Ultrafilter.freeAddInfinitarySchurUltrafilters`, `Ultrafilter.freeFinSchurUltrafilters`, `Ultrafilter.freeAddFinSchurUltrafilters`.
- `Ultrafilter.not_isWeakPPoint_of_mul_self`, `Ultrafilter.not_isWeakPPoint_of_isIdempotentElem`, `Ultrafilter.IsAddSchur.exists_finset_add_mem_card_eq`, `Ultrafilter.IsSchur.exists_finset_mul_mem_card_eq`, `Ultrafilter.IsAddInfinitarySchur.not_hasCountablePseudointersections`, `Ultrafilter.IsAddInfinitarySchur.not_isPPointOn`, `Ultrafilter.IsInfinitarySchur.not_hasCountablePseudointersections`, `Ultrafilter.IsInfinitarySchur.not_isPPointOn`, `Ultrafilter.IsAddSchur.not_isSelectiveOn`, `Ultrafilter.IsSchur.not_isSelectiveOn`.
- `Ultrafilter.exists_nontrivial_schurUltrafilter_witnesses`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bardyla & Zlatoš 2026](https://doi.org/10.1007/s11856-026-2933-4), *Schur ultrafilters and Bohr compactifications of topological groups*; [Tootkaboni & Vahed 2012](https://doi.org/10.1016/j.topol.2012.08.009), *The semigroup of ultrafilters near an idempotent of a semitopological semigroup*


### Stone--Čech Compactification of a Discrete Semigroup

`PaperLib.Combinatorics.CentralSet.StoneCech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/StoneCech.lean) · 57 public theorems · 5 definitions · 900 lines

This module develops `Ultrafilter S` of a discrete semigroup `S` as a compact Hausdorff right topological semigroup via scoped instances under `PaperLib.UltrafilterSemigroup` (without orphan global instances), under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Scoped Stone--Čech semigroup instances (`PaperLib.UltrafilterSemigroup`).
2. Left-translation preimage membership, principal ultrafilter action, left-translation continuity, and inclusion of `pure s` in `topologicalCentre (Ultrafilter S)`.
3. Multiplicative--additive transport `Ultrafilter.multiplicativeHomeomorph`.
4. Universal semigroup extension (`Ultrafilter.extend_mul_of_mem_topologicalCentre`, `Ultrafilter.extend_add_of_mem_topologicalCentre`).
5. Star subsets `Ultrafilter.betaStar` / `Ultrafilter.betaAddStar` and Hindman--Strauss Lemma 4.14.
6. The Stone--Čech remainder `Ultrafilter.remainderSet` (`β S*`) as a closed nonempty two-sided ideal containing `minimalIdeal`, clopen lifting of two-sided ideals of `S`, and the minimal-ideal and minimal-idempotent bridge for injective semigroup homomorphisms (Hindman--Strauss Theorem 1.65).

**Main declarations**

- `PaperLib.UltrafilterSemigroup.instMul`, `PaperLib.UltrafilterSemigroup.instAdd`, `PaperLib.UltrafilterSemigroup.instSemigroup`, `PaperLib.UltrafilterSemigroup.instAddSemigroup`, `PaperLib.UltrafilterSemigroup.instIsRightTopologicalSemigroup`, `PaperLib.UltrafilterSemigroup.instIsRightTopologicalSemigroupMultiplicative`.
- `Ultrafilter.mem_mul_iff_leftPreimageSet`, `Ultrafilter.pure_mul`, `Ultrafilter.mem_pure_mul_iff`, `Ultrafilter.pure_mul_pure`, `Ultrafilter.pureMulHom`, `Ultrafilter.continuous_pure_mul`, `Ultrafilter.pure_mem_topologicalCentre`, `Ultrafilter.ofAdd_pure_mem_topologicalCentre` (with `@[to_additive]` counterparts).
- `Ultrafilter.multiplicativeHomeomorph`, `Ultrafilter.isLeftIdeal_preimage_multiplicativeHomeomorph_iff`, `Ultrafilter.isMinimalLeftIdeal_preimage_multiplicativeHomeomorph_iff`, `Ultrafilter.isTwoSidedIdeal_preimage_multiplicativeHomeomorph_iff`, `Ultrafilter.mem_minimalIdeal_multiplicativeHomeomorph_iff`, `Ultrafilter.isMinimalIdempotentElem_multiplicativeHomeomorph_iff`.
- `Ultrafilter.extend_mul_of_mem_topologicalCentre`, `Ultrafilter.extend_add_of_mem_topologicalCentre`.
- `Ultrafilter.betaStar`, `Ultrafilter.betaAddStar`, `Ultrafilter.betaStar_mem_of_isIdempotentElem`, `Ultrafilter.leftPreimageSet_betaStar_mem`.
- `Ultrafilter.remainderSet`, `Ultrafilter.isClosed_remainderSet`, `Ultrafilter.remainderSet_nonempty`, `Ultrafilter.isTwoSidedIdeal_remainderSet`, `Ultrafilter.isAddTwoSidedIdeal_remainderSet`, `Ultrafilter.minimalIdeal_subset_remainderSet`, `Ultrafilter.addMinimalIdeal_subset_remainderSet`.
- `Ultrafilter.isTwoSidedIdeal_mem_of_isTwoSidedIdeal`, `Ultrafilter.minimalIdeal_subset_mem_of_isTwoSidedIdeal`, `Ultrafilter.isAddTwoSidedIdeal_mem_of_isTwoSidedIdeal`, `Ultrafilter.addMinimalIdeal_subset_mem_of_isTwoSidedIdeal`, `Ultrafilter.map_mem_minimalIdeal_iff_of_injective`, `Ultrafilter.isMinimalIdempotentElem_map_iff_of_injective`, `Ultrafilter.minimalIdeal_subset_range_map_of_isTwoSidedIdeal`, `Ultrafilter.map_mem_minimalIdeal_iff_of_isTwoSidedIdeal_range`, `Ultrafilter.isMinimalIdempotentElem_map_iff_of_isTwoSidedIdeal_range`, `Ultrafilter.map_mem_addMinimalIdeal_iff_of_injective`, `Ultrafilter.isAddMinimalIdempotentElem_map_iff_of_injective`, `Ultrafilter.addMinimalIdeal_subset_range_map_of_isTwoSidedIdeal`, `Ultrafilter.map_mem_addMinimalIdeal_iff_of_isTwoSidedIdeal_range`, `Ultrafilter.isAddMinimalIdempotentElem_map_iff_of_isTwoSidedIdeal_range`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*


### Strong Central Sets, C-Sets, and Polynomial IP Recurrence

`PaperLib.Combinatorics.CentralSet.StrongCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/StrongCentral.lean) · 23 public theorems · 5 definitions · 896 lines

Develops $K(\beta S) \subseteq CR(S) \subseteq J(S)$, the De--Hindman--Strauss Strong Central Sets Theorem in arbitrary and commutative semigroups (`Set.IsCentralSet.strongCentral`, `Set.IsAddCentralSet.strongAddCentral`), $C$-sets (`Set.IsCSet`), the Hindman--Strauss finite-product theorem (`Set.IsCentralSet.exists_fp_combWord_le`), $\mathbb{N}_+ \to \mathbb{Z}$ central transport (`Set.isAddCentralSet_coe_int_of_pnat`), multidimensional polynomial IP recurrence for additively piecewise syndetic and additively central sets, and concrete noncommutative (`FreeGroup (Fin 2)`) and additive (`ℤ`) witnesses in Lean with standard Lean axioms.

**Main declarations**

- `Ultrafilter.isTwoSidedIdeal_crUltrafilters`, `Ultrafilter.minimalIdeal_subset_crUltrafilters`, `Ultrafilter.minimalIdeal_subset_jUltrafilters`: kernel inclusion $K(\beta S) \subseteq CR(S) \subseteq J(S)$.
- `Set.IsCentralSet.isJSet`, `Set.IsAddCentralSet.isAddJSet`, `Set.IsJSet.exists_combWord_gt`, `Set.IsAddJSet.exists_nonemptyAddSum_gt`, `Set.IsCSet`, `Set.isCSet_def`, `Set.isCSet_iff`, `Set.IsCSet.mono`, `Set.IsCSet.isJSet`, `Set.IsCentralSet.exists_betaStar_strongCentral`, `Set.IsCentralSet.strongCentral`, `Set.IsCentralSet.isCSet`, `Set.IsAddCentralSet.strongAddCentral`, `Set.IsCentralSet.exists_fp_combWord_le`, `Set.isAddCentralSet_coe_int_of_pnat`: strong central sets, $C$-sets, and $\mathbb{N}_+ \to \mathbb{Z}$ transport.
- `Set.IsAddPiecewiseSyndeticSet.exists_poly_mem_finset_sum`, `Set.IsAddPiecewiseSyndeticSet.exists_poly_mem_finset_sum_gt`, `Set.IsAddCentralSet.exists_poly_mem_finset_sum`, `Set.IsAddCentralSet.exists_poly_mem_finset_sum_gt`: multidimensional polynomial IP recurrence for additively piecewise syndetic and additively central sets.
- `Set.exists_noncomm_freeGroup_central_witness`, `Set.exists_int_even_central_poly_witness`: concrete noncommutative (`FreeGroup (Fin 2)`) and additive (`ℤ`) witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Hindman, Maleki & Strauss 1996](https://doi.org/10.1006/jcta.1996.0048), *Central Sets and Their Combinatorial Characterization*


### Stronger Central Sets Theorem and Block Sequence Partial Semigroups

`PaperLib.Combinatorics.CentralSet.StrongerTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/StrongerTheorem.lean) · 35 public theorems · 20 definitions · 1,451 lines

This module develops the block-sequence partial semigroup framework of Hindman--Strauss and proves De--Hindman--Strauss's Stronger Central Sets Theorem together with Furstenberg's Central Sets Theorem in Lean with standard Lean axioms:

1. **Block sequences (`Hindman.BlockSeq`)**: nonempty finite lists `(H₁, …, Hₘ)` of nonempty finite subsets of `ℕ+` satisfying `max Hⱼ < min Hⱼ₊₁`, endowed with partial concatenation `PartialSemigroup Hindman.BlockSeq`, adequacy (`PartialSemigroup.IsAdequate Hindman.BlockSeq`), and characterization of `Hindman.deltaSet Hindman.BlockSeq`.
2. **Ordered block evaluations (`Hindman.blockListEval`, `Hindman.blockSeqEval`, `Hindman.blockEvalSet`, and `@[to_additive]` additive forms)**: evaluation of block sequences with coefficient tuples `a : Fin (bs.blocks.length + 1) → S` in arbitrary semigroups, associative concatenation identities, and commutative collapse over `bs.unionFinset`.
3. **Hindman--Strauss Lemmas 14.8.2--14.8.3 (`Hindman.blockEvalSet_mem_of_isPiecewiseSyndeticSet`, `Hindman.blockAddEvalSet_mem_of_isAddPiecewiseSyndeticSet`)**: for any piecewise syndetic subset `A ⊆ S` of a semigroup `S`, any finite `F ⊆ (ℕ+ → S)`, and any idempotent `p ∈ δ(BlockSeq)`, `blockEvalSet A F ∈ p`.
4. **De--Hindman--Strauss Stronger Central Sets Theorem (`Set.IsAddCentralSet.exists_stronger`) and Furstenberg Central Sets Theorem (`Set.IsAddCentralSet.exists_centralSetsTheorem`, `Set.IsAddCentralSet.exists_centralSetsTheorem_pnat`)**: complete proofs for arbitrary commutative additive semigroups and `ℕ+`, with concrete `[Nontrivial]` witnesses on `ℕ+`.

**Main declarations**

- `Hindman.BlockSeq`, `Hindman.BlockSeq.single`, `Hindman.BlockSeq.append`, `Hindman.BlockSeq.unionFinset`, `Hindman.BlockSeq.instPartialSemigroup`, `Hindman.BlockSeq.instIsAdequatePartialSemigroup`, `Hindman.BlockSeq.mem_deltaSet_iff_forall_minElem_gt`.
- `Hindman.blockListEval`, `Hindman.blockListAddEval`, `Hindman.blockSeqEval`, `Hindman.blockSeqAddEval`, `Hindman.blockEvalSet`, `Hindman.blockAddEvalSet`, `Hindman.blockSeqEval_append`, `Hindman.blockSeqAddEval_append`, `Hindman.blockSeqEval_eq_blockCoeffProd_mul`, `Hindman.blockSeqAddEval_eq_blockCoeffSum_add`.
- `Hindman.blockEvalSet_mem_of_isPiecewiseSyndeticSet`, `Hindman.blockAddEvalSet_mem_of_isAddPiecewiseSyndeticSet`.
- `Set.IsAddCentralSet.exists_stronger`, `Set.IsAddCentralSet.exists_centralSetsTheorem`, `Set.IsAddCentralSet.exists_centralSetsTheorem_pnat`, `Hindman.exists_nontrivial_strongerTheorem_witnesses`.

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [De, Hindman & Strauss 2008](https://doi.org/10.4064/fm199-2-5), *A new and stronger central sets theorem*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Additive `IP*` and `IP_r*` Sets, Stone--Čech Minimal Kernel, and Multiplicative Largeness

`PaperLib.Combinatorics.CentralSet.SumProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CentralSet/SumProduct.lean) · 11 public theorems · 1 definitions · 370 lines

This module establishes the bridge between additive finite-sum largeness (`IP*`, `IP_r*`, `Δ_r*`) and multiplicative Stone--Čech / semigroup largeness (`K(βℕ+, ·)`, multiplicative thickness, multiplicative syndeticity, and dilated product sets `k • ℕ+ ⊆ A * A`), proved under standard Lean axioms:

1. **Stone--Čech closure membership (`Ultrafilter`)**: `Ultrafilter.mem_closure_image_pure_iff`, identifying membership in the closure of `pure '' A` in `Ultrafilter X` with `A ∈ p`.
2. **Additive `IP*` sets and additive syndeticity (`Set`)**: `Set.IsIPStar.mem_of_idem_add` (every additive `IP*`-set belongs to every additive idempotent in `Ultrafilter S`), `Set.IsIPStar.isAddSyndeticSet` (every additive `IP*`-set is additively syndetic via minimal left ideals), and `Set.IsIPrStar.isAddSyndeticSet`.
3. **Multiplicative piecewise syndeticity and additive `IP_r`-sets on `ℕ+` (`Set`)**: `Set.IsPiecewiseSyndeticSet.isIPrSet_pnat`, using the quantitative multicolor Folkman theorem (`Combinatorics.exists_folkman_bound_fin`) to extract arbitrarily long additive `IP_n`-sets inside any multiplicatively piecewise syndetic subset of `ℕ+`.
4. **Multiplicative minimal kernel, syndeticity, and sum--product consequences (`Set`, `Ultrafilter`)**: `Set.IsIPrStar.mem_of_mem_minimalIdeal_mul_pnat`, `Ultrafilter.minimalIdeal_mul_subset_closure_pure_pnat`, `Set.IsIPrStar.isThickSet_mul_pnat`, `Set.IsIPrStar.isSyndeticSet_mul_pnat`, `Set.IsIPrStar.exists_mul_range_subset_mul_pnat`, and `Set.exists_nontrivial_sumProduct_witnesses`.

**Main declarations**

- `Ultrafilter.mem_closure_image_pure_iff`.
- `Set.IsIPStar.mem_of_idem_add`, `Set.IsIPStar.isAddSyndeticSet`, `Set.IsIPrStar.isAddSyndeticSet`.
- `Set.IsPiecewiseSyndeticSet.isIPrSet_pnat`.
- `Set.IsIPrStar.mem_of_mem_minimalIdeal_mul_pnat`, `Ultrafilter.minimalIdeal_mul_subset_closure_pure_pnat`, `Set.IsIPrStar.isThickSet_mul_pnat`, `Set.IsIPrStar.isSyndeticSet_mul_pnat`, `Set.IsIPrStar.exists_mul_range_subset_mul_pnat`.
- `Set.exists_nontrivial_sumProduct_witnesses`.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bergelson & Hindman 1994](https://doi.org/10.1007/bf01212975), *On IP* sets and central sets*; [Bergelson & McCutcheon 2007](https://doi.org/10.1353/ajm.2007.0031), *Central sets and a non-commutative Roth theorem*


