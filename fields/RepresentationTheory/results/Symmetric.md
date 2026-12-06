# Symmetric

Area `PaperLib.RepresentationTheory.Symmetric` of DeepMind's PaperLib: 41 modules, 1,498 public theorems, 362 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Alternating` | 37 | Total Orthogonality of Symmetric Groups and Restriction to the Alternating Group |
| `AlternatingClasses` | 26 | Classification and Dimensions of Simple Complex Representations of Alternating Groups |
| `Branching` | 62 | Young's Branching Rule, Pieri One-Box Induction, and the Young Differential Poset |
| `CentralIdempotent` | 44 | Specht Block Central Idempotents, Isotypic Decomposition, and Fixed-Space Multiplicity |
| `ColumnTabloid` | 68 | Column-Tabloid Space and Fulton's Garnir Presentation |
| `CycleTraceIdeal` | 28 | Symmetric-Group Cycle-Trace Map and Trace-Identity Consequence Generation |
| `ExteriorStandard` | 20 | Stanley's Hook Generating Function and Exterior Powers of the Standard Representation |
| `Fayers` | 54 | Fayers Numbers, Sign-Twisted Matrices, and Integer Inverses |
| `FrobeniusTransposition` | 21 | Total Content, Young-Symmetrizer Coefficients, and Frobenius's Transposition Formula |
| `GarnirMinGeneration` | 4 | Minimal Garnir Generation and Garnir-Set Antisymmetrizers |
| `GarnirPresentation` | 5 | Fulton's Garnir Presentation of Specht Modules |
| `GelfandTsetlin` | 18 | Orthogonal Realizations, Gelfand–Tsetlin Eigenbases, and Content-Sum Bounds |
| `GriffithsCone` | 90 | $\mathrm{GL}_r(\mathbb{C})$-Invariant Matrix Polynomials and the Griffiths Positive Cone |
| `HookCharacter` | 32 | Hook Partitions, Murnaghan–Nakayama Hook Characters, and Two-Hook Branching |
| `InternalProduct` | 57 | Macdonald's Internal Product Formula and Horizontal-Strip Skew Schur Factorization |
| `JucysCenter` | 50 | Jucys's Class-Sum Formula, Monotone Transposition Factorizations, and Center Surjectivity |
| `JucysMurphy` | 29 | Jucys--Murphy Elements, Coxeter Braiding, and Central Symmetric Polynomials |
| `LittlewoodRichardson` | 34 | Littlewood–Richardson, Pieri, and Dual Pieri Rules for Specht Modules |
| `MinimalFaithful` | 8 | Minimal Faithful Representation Dimension of the Symmetric Group |
| `ModularAugmentation` | 34 | Modular Augmentation Representations and Fixed-Point Obstructions |
| `OuterInduction` | 37 | Block Embeddings, Outer Induction, and the Stable Frobenius Characteristic |
| `Plancherel` | 68 | Plancherel Measure, RSK Pushforward, Growth Markov Chain, and Normalized Dimension |
| `PlethysmHeisenberg` | 89 | Power-Sum Plethysm, Deformed Heisenberg Operators, and Cyclic Exterior Traces |
| `SchurInequality` | 65 | Bounded Weight Partitions, Jacobi–Trudi Schur Determinants, and Two-Row Schur Inequalities |
| `SkewCharacter` | 33 | Skew Specht Modules, Skew Characters, and Combinatorial Degrees |
| `SpechtIdeal` | 18 | Symmetric-Group Inclusion Tower and Two-Sided Specht Ideal Branching |
| `SubgroupFourierSparsity` | 38 | Two-Last Subgroup Projectors, Active Partitions, and Fourier Sparsity on $S_n$ |
| `TensorStandard` | 40 | Tensor Products of Specht Modules with $S^{(d - 1, 1)}$ and $S^{(d - 2, 2)}$ |
| `TwoLastStabilizer` | 54 | Two-Last Point Stabilizer, Double Cosets, and Contiguous-Cycle Coset Transversals in $S_n$ |
| `TwoRowPermutation` | 25 | Two-Row Young Permutation Modules and Subset Actions |
| `TwoRowSpecht/Basic` | 41 | Two-Row Young Permutation Modules, Tabloid-to-Subset Bijection, and Specht Filtrations |
| `TwoRowSpecht/CompositionFactors` | 14 | Composition Factors of Two-Row Specht Modules for `i ≤ 2` |
| `TwoRowSpecht/JamesSubmodule` | 27 | James's Submodule Theorem, Simple Heads, and Two-Row Composition Multiplicities |
| `TwoRowSpecht/OrthogonalTwo` | 17 | Orthogonal Complement of `S^{(m - 2, 2)}` and Two-Row Inclusion Compositions |
| `TwoRowSpecht/SimpleHead` | 18 | Submodule Structure of `M^{(m-1, 1)}` |
| `TwoRowSpecht/SpechtSeries` | 16 | Inclusion Maps and Exact Specht Series for Two-Row Permutation Modules |
| `TwoRowSpecht/StandardBasis` | 8 | Characteristic-Free Two-Row Standard Basis and Hook-Length Dimension Formula |
| `UnitarySpecht` | 22 | Complex Unitary Specht Realizations, Branch Invariance, and Young Sparsity |
| `WeakCompositionModule` | 29 | Weak-Composition Permutation Modules, Contingency Tables, and Frobenius Characteristics |
| `YoungIdempotent` | 90 | Central Idempotents, Wedderburn Decomposition, and Young Symmetrizer Factorization |
| `YoungInvariants` | 28 | Young-Subgroup Invariants, Transposition Defects, and $3$-Cycle Characters |

### Total Orthogonality of Symmetric Groups and Restriction to the Alternating Group

`PaperLib.RepresentationTheory.Symmetric.Alternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/Alternating.lean) · 37 public theorems · 4 definitions · 840 lines

This module establishes two global structural theorems in the characteristic-zero representation theory of the symmetric group $S_n = \mathrm{Equiv.Perm}(\mathrm{Fin}\, n)$ for arbitrary $n \in \mathbb{N}$:

1. **Total orthogonality and the Frobenius–Schur–Schensted identity**: For every partition $\lambda \vdash n$, the real scalar extension $S_{\mathbb{R}}^\lambda = \mathbb{R} \otimes_{\mathbb{Q}} S^\lambda$ (`TauCeti.spechtModuleℝ`) is a simple real form of the complex Specht module $S_{\mathbb{C}}^\lambda$ (`TauCeti.spechtModuleℂ`), making $S_{\mathbb{C}}^\lambda$ realizable over $\mathbb{R}$ with Frobenius–Schur indicator $+1$. Because complex Specht modules exhaust the simple $\mathbb{C}[S_n]$-modules, every row of the complex character table of $S_n$ has Frobenius–Schur indicator $+1$, and the number of solutions of $\sigma^2 = 1$ in $S_n$ equals $\sum_{\lambda \vdash n} f^\lambda$.
2. **Frobenius's restriction dichotomy for $S_n \downarrow A_n$**: Restricting conjugate-partition Specht modules to $A_n$ produces isomorphic representations over both $\mathbb{Q}$ and $\mathbb{C}$, and for $n \ge 2$ the space of $A_n$-intertwiners between restricted Specht modules has dimension $[\lambda = \mu] + [\lambda = \mu^t]$. Consequently, over $\mathbb{C}$ the restriction $\mathrm{Res}^{S_n}_{A_n} S_{\mathbb{C}}^\lambda$ is simple if and only if $n \le 1$ or $\lambda \ne \lambda^t$ (while over $\mathbb{Q}$, $\lambda \ne \lambda^t$ already yields a simple module with $1$-dimensional endomorphism algebra), restricted Specht modules are isomorphic if and only if $\lambda = \mu$ or $\lambda = \mu^t$, and for $n \ge 2$ with $\lambda^t = \lambda$ the complex restriction splits via Clifford theory into two non-isomorphic odd-conjugate simple summands of dimension $\tfrac{1}{2} f^\lambda$.

**Main declarations**

- `TauCeti.spechtModuleℝ`: the real Specht module $\mathbb{R} \otimes_{\mathbb{Q}} S^\lambda$ in `FDRep ℝ (Equiv.Perm (Fin n))`, together with `TauCeti.character_spechtModuleℝ_intCast`, `TauCeti.finrank_spechtModuleℝ`, and `TauCeti.instSimpleSpechtModuleℝ`.
- `TauCeti.isRealForm_spechtModuleℂ`, `TauCeti.isRealizableOverReal_spechtModuleℂ`, `TauCeti.frobeniusSchurIndicator_spechtModuleℂ`, and `TauCeti.sum_spechtChar_sq`: real-form realization and Frobenius–Schur indicator $+1$ for complex Specht modules.
- `TauCeti.frobeniusSchurIndicatorRow_perm_eq_one`, `TauCeti.card_squareRoot_one_perm_eq_sum_finrank_spechtModule`, and `TauCeti.card_filter_sq_eq_one_perm_eq_sum_card_standardYoungTableau`: total orthogonality of $S_n$ and the Frobenius–Schur–Schensted involution count for all $n \in \mathbb{N}$.
- `TauCeti.charTwistSpechtModuleConjugateIso`, `TauCeti.resAlternatingSpechtModuleConjugateIso`, `TauCeti.resAlternatingSpechtModuleℂConjugateIso`, `TauCeti.finrank_hom_resAlternating_spechtModule`, and `TauCeti.finrank_hom_resAlternating_spechtModuleℂ`: conjugate-transpose restriction isomorphisms and $A_n$-intertwining dimension formulas over $\mathbb{Q}$ and $\mathbb{C}$.
- `TauCeti.simple_resAlternating_spechtModuleℂ_iff`, `TauCeti.simple_resAlternating_spechtModule_of_ne_conjugate`, `TauCeti.nonempty_iso_resAlternating_spechtModule_iff`, `TauCeti.nonempty_iso_resAlternating_spechtModuleℂ_iff`, `TauCeti.exists_clifford_splitting_resAlternating_spechtModuleℂ`, and `TauCeti.even_finrank_spechtModule_of_conjugate_eq`: Frobenius's restriction dichotomy for $S_n \downarrow A_n$.
- `TauCeti.simple_resAlternating_spechtModuleℂ_indiscrete_three`, `TauCeti.not_simple_resAlternating_spechtModuleℂ_singletonSecondRow_one`, and `TauCeti.exists_splitting_resAlternating_spechtModuleℂ_singletonSecondRow_one`: concrete irreducible vs. reducible restriction witnesses on $S_3 \downarrow A_3$.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*


### Classification and Dimensions of Simple Complex Representations of Alternating Groups

`PaperLib.RepresentationTheory.Symmetric.AlternatingClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/AlternatingClasses.lean) · 26 public theorems · 12 definitions · 836 lines

This module completes Frobenius's classification of the simple finite-dimensional complex representations `TauCeti.SimpleFDRepClasses ℂ (alternatingGroup (Fin n))` of the alternating group $A_n = \mathrm{alternatingGroup}(\mathrm{Fin}\, n)$ for every $n \in \mathbb{N}$, together with exact dimension and cardinality formulas:

1. **Trivial-group case (`n ≤ 1`)**: `alternatingGroup (Fin n)` is a singleton, so `SimpleFDRepClasses ℂ (alternatingGroup (Fin n))` is `Unique` of cardinality `1`, and its unique simple class (represented by `𝟙_ (FDRep ℂ (alternatingGroup (Fin n)))`) has dimension `1`.
2. **Partition-pair quotient (`2 ≤ n`)**: Defining `Nat.Partition.nonSelfConjPartitionSetoid n` on `{lam : n.Partition // lam ≠ lam.conjugate}` by `x.1 = y.1 ∨ x.1 = y.1.conjugate` yields the quotient `Nat.Partition.NonSelfConjPartitionPair n` of unordered conjugate pairs $\{\lambda, \lambda^t\}$, satisfying `2 * Fintype.card (Nat.Partition.NonSelfConjPartitionPair n) =` `Fintype.card {lam : n.Partition // lam ≠ lam.conjugate}`.
3. **Complete classification equivalence and exact dimensions (`2 ≤ n`)**: Using Frobenius's restriction dichotomy from `PaperLib.RepresentationTheory.Symmetric.Alternating`, `FDRep.altSimpleFDRepClassesEquiv hn` establishes a canonical bijection \[ \mathrm{SimpleFDRepClasses}\,\mathbb{C}\,A_n \simeq \mathrm{NonSelfConjPartitionPair}\,n \oplus \bigl(\{\lambda \vdash n : \lambda^t = \lambda\} \times \mathrm{Bool}\bigr). \] Non-self-conjugate classes `Sum.inl (Quotient.mk _ lam)` have dimension `Module.finrank ℚ (spechtModule (R := ℚ) lam.1)` (`= standardCount (YoungDiagram.ofPartition lam.1)`), while each self-conjugate summand `Sum.inr ⟨lam, b⟩` has doubled dimension `2 * finrank = Module.finrank ℚ (spechtModule (R := ℚ) lam.1)` (`= standardCount (YoungDiagram.ofPartition lam.1)`).
4. **Class counts and concrete witnesses (`n = 1` and `n = 3`)**: For `n ≥ 2`, `2 * Nat.card (SimpleFDRepClasses ℂ (alternatingGroup (Fin n)))` equals `Fintype.card n.Partition + 3 * Fintype.card {lam : n.Partition // lam.conjugate = lam}`. Explicit witnesses verify that $A_1$ has `1` simple class of dimension `1` and $A_3$ has `3` simple classes, all of dimension `1`.

**Main declarations**

- `FDRep.instUniqueSimpleFDRepClassesAlternatingOfLeOne`, `FDRep.card_simpleFDRepClasses_alternating_of_le_one`, `FDRep.finrank_simpleFDRepClasses_alternating_of_le_one`: complete classification for `n ≤ 1`.
- `Nat.Partition.nonSelfConjPartitionSetoid`, `Nat.Partition.NonSelfConjPartitionPair`, `Nat.Partition.two_mul_card_nonSelfConjPartitionPair`: conjugate-pair quotient and 2-to-1 count.
- `FDRep.simple_resAlternating_spechtModuleℂ_of_ne_conjugate`, `FDRep.instSimpleResAlternatingSpechtModuleℂ`, `FDRep.resAltSimpleClass`, `FDRep.resAltSimpleClass_def`, `FDRep.resAltSimpleClass_finrank`, `FDRep.altSimpleFDRepClassesEquiv`, `FDRep.altSimpleFDRepClassesEquiv_symm_inl`, `FDRep.finrank_altSimpleFDRepClassesEquiv_symm_inl`, `FDRep.finrank_altSimpleFDRepClassesEquiv_symm_inl_eq_standardCount`, `FDRep.finrank_altSimpleFDRepClassesEquiv_symm_inr`, `FDRep.finrank_altSimpleFDRepClassesEquiv_symm_inr_eq_standardCount`, `FDRep.finrank_altSimpleFDRepClassesEquiv_symm_inr_eq_div`, `FDRep.card_simpleFDRepClasses_alternating_of_two_le`, `FDRep.two_mul_card_simpleFDRepClasses_alternating_of_two_le`: complete classification equivalence, exact dimensions, and cardinality laws for `2 ≤ n`.
- `FDRep.card_simpleFDRepClasses_alternating_one`, `FDRep.finrank_simpleFDRepClasses_alternating_one`, `Nat.Partition.card_nonSelfConjPartitionPair_three`, `Nat.Partition.card_selfConjPartition_three`, `FDRep.card_simpleFDRepClasses_alternating_three`, `FDRep.finrank_simpleFDRepClasses_alternating_three`: concrete witnesses on `n = 1` and `n = 3`.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Young's Branching Rule, Pieri One-Box Induction, and the Young Differential Poset

`PaperLib.RepresentationTheory.Symmetric.Branching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/Branching.lean) · 62 public theorems · 13 definitions · 939 lines

This module formalizes Young's multiplicity-free restriction and one-box Pieri induction rules for Specht modules along the point-stabilizer tower $S_n \hookrightarrow S_{n+1}$, the corner and addable-cell degree recurrences on the Young lattice, Stanley's differential-poset up-down commutation relation at both the partition-counting and representation-theoretic levels, and concrete branching separation witnesses on $S_3 \downarrow S_2$.

**Main declarations**

- `Equiv.Perm.finCastSuccHom`, `Equiv.Perm.finLastStabilizer`, `Equiv.Perm.finCastSuccRangeEquiv`: point-stabilizer embedding $\iota_n : S_n \hookrightarrow S_{n+1}$ fixing `Fin.last n`, its image subgroup $H_n \le S_{n+1}$ of order $n!$ and index $n + 1$, and $S_n \simeq^* H_n$.
- `YoungDiagram.IsCorner.erasePartition`, `YoungDiagram.IsAddable.addCellPartition`, `YoungDiagram.cornersEquivAddablesEraseTop`, `YoungDiagram.card_addables_eq_card_corners_add_one`: partition-level corner erasure/cell addition, unit rim hooks, row-shift bijection $\mathcal{C}(D) \simeq \mathcal{A}(D) \setminus \{(0, r_0(D))\}$, and $|\mathcal{A}(D)| = |\mathcal{C}(D)| + 1$.
- `TauCeti.spechtModuleBaseChange`, `TauCeti.finLastStabilizerSpecht`, `TauCeti.finLastStabilizerSpechtℚ`, `TauCeti.finLastStabilizerSpechtℂ`: scalar-extended Specht modules over characteristic-zero fields and transport along $S_n \simeq^* H_n$.
- `TauCeti.spechtChar_finCastSuccHom`, `TauCeti.nonempty_iso_res_spechtModule_finCastSuccHom`, `TauCeti.finrank_hom_res_spechtModule_finCastSuccHom`, `TauCeti.finrank_spechtModule_eq_sum_corners`: Young's restriction rule and corner recurrence.
- `TauCeti.character_indFDRep_finLastStabilizerSpecht`, `TauCeti.nonempty_iso_indFDRep_finLastStabilizerSpecht`, `TauCeti.finrank_hom_indFDRep_finLastStabilizerSpecht`, `TauCeti.mul_finrank_spechtModule_eq_sum_addables`: Pieri one-box induction and addable recurrence.
- `YoungDiagram.card_upperCovers_eq_card_lowerCovers_add_ite`, `TauCeti.character_res_indFDRep_finLastStabilizerSpecht`, `TauCeti.nonempty_iso_res_indFDRep_finLastStabilizerSpecht`: Stanley's differential-poset commutation relation and module isomorphism.

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*


### Specht Block Central Idempotents, Isotypic Decomposition, and Fixed-Space Multiplicity

`PaperLib.RepresentationTheory.Symmetric.CentralIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/CentralIdempotent.lean) · 44 public theorems · 11 definitions · 1,482 lines

Flags: 2 formalization caveats

Modular-semisimple representation theory of $S_d = \mathrm{Equiv.Perm}(\mathrm{Fin}\, d)$ over an arbitrary field $F$ with $\mathrm{char}(F) = 0$ or $d < \mathrm{char}(F)$ (equivalently `[NeZero (d.factorial : F)]`).

**Main declarations**

- `TauCeti.neZero_factorial_iff_ringChar_eq_zero_or_lt`, `TauCeti.factorial_ne_zero_of_ringChar_eq_zero_or_lt`: characteristic criterion.
- `TauCeti.spechtBlockIdempotent`, `TauCeti.spechtBlockIdempotent_mem_center`, `TauCeti.spechtBlockIdempotent_mul_self`, `TauCeti.spechtBlockIdempotent_mul_of_ne`, `TauCeti.sum_spechtBlockIdempotent_eq_one`, `TauCeti.asAlgebraHom_spechtBlockIdempotent_spechtModule_self`, `TauCeti.asAlgebraHom_spechtBlockIdempotent_spechtModule_of_ne`, `TauCeti.existsUnique_center_spechtBlockIdempotent`: central Specht block idempotents and uniqueness of the central projector onto a single Specht module.
- `TauCeti.isIrreducible_spechtModule_of_neZero_factorial`, `TauCeti.finrank_intertwiningMap_spechtModule_self`, `TauCeti.spechtModule_nonempty_equiv_iff_eq`, `TauCeti.existsUnique_nonempty_equiv_spechtModule_of_neZero_factorial`: irreducibility, absolute irreducibility, distinctness, and completeness of Specht modules.
- `TauCeti.spechtIsotypicComponent`, `TauCeti.mem_spechtIsotypicComponent_iff`, `TauCeti.isInternal_spechtIsotypicComponent`, `TauCeti.spechtMult`, `TauCeti.finrank_spechtIsotypicComponent`, `TauCeti.exists_isInternal_spechtIsotypicComponent_copies`, `TauCeti.eval_intertwiningMap_injective`, `TauCeti.spechtMult_leftRegular`, `TauCeti.finrank_spechtIsotypicComponent_leftRegular`: isotypic decomposition, multiplicities, evaluation injectivity, and splitting into irreducible copies.
- `TauCeti.intertwiningMapOfMulActionQuotientEquivInvariants`, `TauCeti.finrank_invariants_eq_finrank_intertwiningMap_ofMulAction`, `TauCeti.finrank_invariants_spechtModule_eq_spechtMult_ofMulAction`, `TauCeti.isInternal_invariants_spechtIsotypicComponent`, `TauCeti.finrank_invariants_spechtIsotypicComponent`, `TauCeti.finrank_spechtModule_eq_rat`, `TauCeti.finrank_invariants_spechtModule_eq_rat`, `TauCeti.spechtMult_ofMulAction_eq_of_almostConjugate`: Frobenius reciprocity for fixed spaces, isotypic decomposition of invariants, characteristic invariance of dimensions, and Gassmann invariance over semisimple fields.

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*


### Column-Tabloid Space and Fulton's Garnir Presentation

`PaperLib.RepresentationTheory.Symmetric.ColumnTabloid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/ColumnTabloid.lean) · 68 public theorems · 35 definitions · 1,453 lines

This module develops the column-tabloid representation $M^\mu_R$ of the symmetric group $S_n = \mathrm{Equiv.Perm}(\mathrm{Fin}\, n)$ over an arbitrary commutative ring $R$, together with Fulton's Garnir elements $g^t_{c,k}$ and the associated Garnir submodules, subrepresentations, and quotient representations.

**Main declarations**

- `TauCeti.YoungTableau.IsColumnStrict`, `TauCeti.YoungTableau.sortCol`, `TauCeti.YoungTableau.colSortPerm`, `TauCeti.YoungTableau.eq_of_isColumnStrict_of_mem_colSubgroup`.
- `SymmetricGroup.columnRelationSubmodule`, `SymmetricGroup.columnTabloidSpace`, `SymmetricGroup.columnTabloid`, `SymmetricGroup.columnTabloidRep`, `SymmetricGroup.columnTabloidModule`, `SymmetricGroup.columnTabloidCoord`, `SymmetricGroup.columnTabloidBasisEquiv`, `SymmetricGroup.columnTabloidBasis`, `SymmetricGroup.finrank_columnTabloidSpace`.
- `SymmetricGroup.colExchangeCellPerm`, `TauCeti.YoungTableau.colExchange`, `TauCeti.YoungTableau.fultonGarnir`, `SymmetricGroup.columnTabloidRep_fultonGarnir`, `TauCeti.YoungTableau.fultonGarnir_max_relabel_of_mem_colSubgroup`.
- `SymmetricGroup.garnirColSubmodule`, `SymmetricGroup.garnirMinColSubmodule`, `SymmetricGroup.garnirMaxColSubmodule`, `SymmetricGroup.garnirSubmodule`, `SymmetricGroup.garnirMinSubmodule`, `SymmetricGroup.garnirMaxSubmodule`, `SymmetricGroup.garnirColSubrepresentation`, `SymmetricGroup.garnirSubrepresentation`, `SymmetricGroup.garnirMinSubrepresentation`, `SymmetricGroup.garnirMaxSubrepresentation`, `SymmetricGroup.garnirMaxColSubmodule_eq_span_columnStrict`, `SymmetricGroup.garnirMaxSubmodule_eq_span_columnStrict`, `SymmetricGroup.garnirQuotientModule`, `SymmetricGroup.garnirMinQuotientModule`, `SymmetricGroup.garnirMaxQuotientModule`.

**Sources**: [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Symmetric-Group Cycle-Trace Map and Trace-Identity Consequence Generation

`PaperLib.RepresentationTheory.Symmetric.CycleTraceIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/CycleTraceIdeal.lean) · 28 public theorems · 7 definitions · 985 lines

This module develops the Frobenius cycle-trace map $T : R[S_n] \to \Lambda_R$ together with its multilinearized power-sum specializations, the first-return cycle factorization along $S_n \hookrightarrow S_m$, and the exact characterization of the symmetric-function submodule of trace-identity consequences generated by a two-sided Specht ideal.

**Main declarations**

- `Equiv.Perm.orbitFinsets`, `Equiv.Perm.finPartition`, `TauCeti.SymmetricFunction.cycleTraceMultElem`, `TauCeti.SymmetricFunction.specialization_cycleTraceMultElem`, `TauCeti.SymmetricFunction.cycleTraceMult`, `TauCeti.SymmetricFunction.cycleTraceMap`, `TauCeti.SymmetricFunction.cycleTraceMap_eq_cycleTraceMult_ones`, `TauCeti.SymmetricFunction.cycleTraceMap_mul_comm`, `TauCeti.SymmetricFunction.cycleTraceMap_single_mul_spechtBlockIdempotent`, `TauCeti.SymmetricFunction.cycleTraceMap_spechtBlockIdempotent`, `TauCeti.SymmetricFunction.cycleTraceMap_mul_spechtBlockIdempotent`: orbit finsets, the multilinearized cycle-trace specialization, and the Frobenius cycle-trace map.
- `TauCeti.SymmetricFunction.exists_cycleTraceMap_mul_castLEHom_eq`, `TauCeti.SymmetricFunction.exists_perm_cycleTraceMap_mul_castLEHom_eq`, `TauCeti.SymmetricFunction.cycleTraceConsequences`, `TauCeti.SymmetricFunction.cycleTraceConsequences_spechtTwoSidedIdeal_eq_span_stableSchur`: first-return cycle factorization, converse realization of arbitrary cycle lengths and ambient power-sum factors, and exact Schur-span generation of trace-identity consequences.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*


### Stanley's Hook Generating Function and Exterior Powers of the Standard Representation

`PaperLib.RepresentationTheory.Symmetric.ExteriorStandard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/ExteriorStandard.lean) · 20 public theorems · 0 definitions · 872 lines

This module establishes Stanley's hook character generating function for arbitrary partitions via the Murnaghan–Nakayama rule and identifies all exterior powers of the standard representation of the symmetric group $S_n$ with hook Specht modules over $\mathbb{Q}$ and $\mathbb{C}$:

1. **Stanley's hook character generating function for arbitrary partitions**: For every commutative ring $R$, every $n \ge 1$, and every partition $\rho \vdash n$, $$(1 - X) \sum_{s = 0}^{n - 1} \chi^{(n - s, 1^s)}(\rho) \, (-X)^s = \prod_{q \in \rho} (1 - X^q)$$ in $R[X]$, together with its specialization at any $x \in R$. The proof proceeds by strong induction on $n$ via Murnaghan–Nakayama rim-hook removal on hook shapes.
2. **Reversed characteristic polynomial of the standard representation**: Using the splitting $\mathbb{Q}[S_n] \simeq \mathbf{1} \oplus V_{\mathrm{std}}$ and the cycle-type formula for $\det(I - X \sigma)$ on the permutation representation, canceling $1 - X$ in $\mathbb{Q}[X]$ gives $$(-1)^k [X^k] \det\bigl(I - X \, \rho_{\mathrm{std}}(\sigma)\bigr) = \chi^{(n - k, 1^k)}(\sigma) \qquad (0 \le k &lt; n).$$
3. **Exterior powers of the standard representation and sign identification**: Combining the exterior-power trace formula with character determination in characteristic zero yields $\bigwedge^k V_{\mathrm{std}} \cong S^{(n - k, 1^k)}$ for $0 \le k < n$ ($n \ge 1$), hence $\bigwedge^k S^{(n - 1, 1)} \cong S^{(n - k, 1^k)}$ for $n \ge 2$ over both $\mathbb{Q}$ and $\mathbb{C}$, as well as $S^{(1^n)} \cong \mathrm{sgn}$ over $\mathbb{Q}$ and $\mathbb{C}$.
4. **Non-vacuity and sharpness witnesses**: Concrete verifications in $S_3$ and $S_4$, including Stanley's generating function on the non-hook partition $(2, 2) \vdash 4$ and the exterior square $\bigwedge^2 S^{(3, 1)} \cong S^{(2, 1, 1)}$.

**Main declarations**

- `Nat.Partition.one_sub_X_mul_sum_hookPartition_spechtCharValue_mul_neg_X_pow`, `Nat.Partition.one_sub_mul_sum_hookPartition_spechtCharValue_mul_neg_pow`: Stanley's hook character generating function for arbitrary partitions in $R[X]$ and at $x \in R$.
- `Representation.coeff_reverse_charpoly_standardRepresentation`: signed coefficients of the reversed characteristic polynomial of the standard representation as hook Specht characters.
- `Representation.nonempty_equiv_exteriorPower_standardRepresentation`, `Representation.nonempty_equiv_exteriorPower_spechtModule_hookPartition_one`, `Representation.nonempty_equiv_spechtModule_ones_ofLinearCharacter_sign`, `Representation.nonempty_equiv_exteriorPower_top_standardRepresentation`: rational representation equivalences for exterior powers of $V_{\mathrm{std}}$ and $S^{(n - 1, 1)}$ and the sign character identification of $S^{(1^n)}$.
- `FDRep.nonempty_iso_exteriorPower_spechtModule_hookPartition_one`, `FDRep.nonempty_iso_exteriorPower_spechtModuleℂ_hookPartition_one`, `FDRep.nonempty_iso_spechtModule_ones_ofLinearCharacter_sign`, `FDRep.nonempty_iso_spechtModuleℂ_ones_ofLinearCharacter_sign`, `FDRep.nonempty_iso_exteriorPower_top_spechtModuleℂ_hookPartition_one`: bundled `FDRep` isomorphisms over $\mathbb{Q}$ and $\mathbb{C}$.
- `Nat.Partition.one_sub_X_mul_sum_hookPartition_spechtCharValue_mul_neg_X_pow_twoTwo`, `Nat.Partition.one_sub_mul_sum_hookPartition_spechtCharValue_mul_neg_pow_twoTwo`, `Nat.Partition.one_sub_mul_sum_hookPartition_spechtCharValue_mul_neg_pow_twoTwo_eval_two`, `Nat.Partition.one_sub_mul_sum_hookPartition_spechtCharValue_mul_neg_pow_indiscrete_three`, `Representation.nonempty_equiv_exteriorPower_two_spechtModule_four_one`, `Representation.nonempty_equiv_exteriorPower_two_standardRepresentation_three`, `FDRep.nonempty_iso_exteriorPower_two_spechtModuleℂ_four_one`, `FDRep.finrank_exteriorPower_two_spechtModuleℂ_four_one`: non-vacuity and sharpness witnesses on $S_3$ and $S_4$.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Donkin 2001](https://doi.org/10.1112/plms/83.3.647), *Symmetric and Exterior Powers, Linear Source Modules and Representations of Schur Superalgebras*


### Fayers Numbers, Sign-Twisted Matrices, and Integer Inverses

`PaperLib.RepresentationTheory.Symmetric.Fayers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/Fayers.lean) · 54 public theorems · 21 definitions · 1,235 lines

For an arbitrary Young diagram $\mu$ of size $N$, Fayers's signed pairing compares the column equivalence classes of standard Young tableaux $\alpha \in \mathrm{SYT}(\mu)$ against those of $\beta \in \mathrm{SYT}(\mu^t)$ by measuring the permutation sign from the column-superstandard tableau $1_\mu = \mathrm{colSuperstandard}\,\mu$ to the unique filling $\gamma(\alpha, \beta)$ sharing rows with $\beta^t$ and columns with $\alpha$, when one exists.

**Main declarations**

- `YoungDiagram.fayersSign`, `YoungDiagram.fayersConjSign`: the Fayers sign $\varepsilon(t) \in \mathbb{Z}^\times$ relative to `StandardYoungTableau.colSuperstandard μ`, and the conjugate sign $\varepsilon'(\beta) = \varepsilon(\beta^t)$.
- `YoungDiagram.fayersTableau`, `YoungDiagram.fayersNumber`: the canonical intersecting tableau row-equivalent to $\beta^t$ and column-equivalent to $\alpha$, and the Fayers number $[\alpha, \beta] \in \{-1, 0, 1\} \subset \mathbb{Z}$.
- `YoungDiagram.fayersMatrix`, `YoungDiagram.fayersSignedMatrix`: the integer matrices $F_\mu$ and $(\mathcal{E} F \mathcal{E})_\mu$ on $\mathrm{SYT}(\mu) \times \mathrm{SYT}(\mu^t)$.
- `YoungDiagram.blockTriangular_fayersMatrix`, `YoungDiagram.blockTriangular_fayersSignedMatrix`, `YoungDiagram.det_fayersMatrix_submatrix_transpose`, `YoungDiagram.det_fayersSignedMatrix_submatrix_transpose`, `YoungDiagram.isUnit_det_fayersMatrix`, `YoungDiagram.isUnit_det_fayersSignedMatrix`: row-index unitriangularity and unimodularity over $\mathbb{Z}$.
- `YoungDiagram.fayersPhi`, `YoungDiagram.fayersSignedMatrix_mul_fayersPhi_transpose`, `YoungDiagram.fayersPhi_transpose_mul_fayersSignedMatrix`, `YoungDiagram.fayersPhi_transpose_self`, `YoungDiagram.fayersPhi_transpose_eq_zero_of_rowIndexLt`, `YoungDiagram.fayersPhi_unique_right`: the integer inverse-transpose matrix $\Phi_\mu = ((\mathcal{E} F \mathcal{E})_\mu)^{-T}$, its triangularity, and its uniqueness characterization.
- `YoungDiagram.rectangleTwoTwoTableau`, `YoungDiagram.rectangleTwoTwoTableauEquiv`, `YoungDiagram.rectangleThreeTwoTableau`, `YoungDiagram.rectangleThreeTwoTableauEquiv`, `YoungDiagram.fayersSignedMatrix_two_two`, `YoungDiagram.fayersPhi_two_two`, `YoungDiagram.fayersNumber_three_two_last_first`, `YoungDiagram.fayersNumber_three_two_first_last`, `YoungDiagram.fayersSignedMatrix_three_two`, `YoungDiagram.fayersPhi_three_two`: explicit rectangular tableaux and witnesses on $(2, 2)$ and $(2, 2, 2)$.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Fayers 2004](https://doi.org/10.1016/j.aim.2004.06.001), *Irreducible Specht modules for Hecke algebras of type A*; [Brundan, Kleshchev & Wang 2011](https://doi.org/10.1515/crelle.2011.033), *Graded Specht modules*


### Total Content, Young-Symmetrizer Coefficients, and Frobenius's Transposition Formula

`PaperLib.RepresentationTheory.Symmetric.FrobeniusTransposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/FrobeniusTransposition.lean) · 21 public theorems · 1 definitions · 461 lines

Evaluating the central all-transpositions class sum $T_n = \sum_{i < k} (i \; k)$ (`Equiv.Perm.transpositionSum`, re-exported via `PaperLib.RepresentationTheory.Symmetric.JucysMurphy` from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`) on Young symmetrizers and Specht modules yields Frobenius's closed content formula for irreducible symmetric-group characters at transpositions:

1. **Total content of integer partitions**: building on `YoungDiagram.contentSum` from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`, `Nat.Partition.totalContent` sums the cell contents $c(i, j) = j - i$ across a partition shape $D(\lambda)$, satisfying the row-weight bridge $\kappa(\lambda) = b(D(\lambda)^t) - b(D(\lambda))$, conjugation anti-symmetry $\kappa(\lambda^t) = -\kappa(\lambda)$, vanishing on self-conjugate partitions, and closed values $\kappa((n)) = \binom{n}{2}$ and $\kappa((1^n)) = -\binom{n}{2}$.
2. **Identity coefficient on a Young symmetrizer**: for a Young diagram $D$ of size $n = |D|$ and a bijective Young tableau $t$ of shape $D$, the coefficient of $1 \in S_n$ in $a_t (x \; y) b_t$ equals $1$ if $x, y$ share a row of $t$, $-1$ if they share a column, and $0$ otherwise; summing over all transpositions yields $[1](T_n c_t) = \sum_{u \in D} c(u) \cdot 1_R$.
3. **Ingram--Frobenius central eigenvalue and transposition character formula**: $T_n$ acts on every Specht left ideal $\mathbb{Q}[S_n] c_t$ (and on the rational Specht module $S^\lambda$ via `TauCeti.asAlgebraHom_transpositionSum_spechtSubrepresentation` and `TauCeti.asAlgebraHom_transpositionSum_spechtModule` from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`) and on the complex Specht module $S_{\mathbb{C}}^\lambda$ as scalar multiplication by $\kappa(\lambda)$, recovering Frobenius's formula $\binom{n}{2} \chi^\lambda(\tau) = f^\lambda \kappa(\lambda)$ (via `TauCeti.choose_two_mul_spechtChar_swap` from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`) and the vanishing $\chi^\lambda(\tau) = 0$ on self-conjugate shapes $\lambda = \lambda^t$.
4. **Sign separation across partitions of $3$**: on $(3)$, $(2, 1)$, and $(1, 1, 1)$, the total content takes strictly positive ($3$), zero ($0$), and strictly negative ($-3$) values.

**Main declarations**

- `Nat.Partition.totalContent`, `Nat.Partition.totalContent_def`, `Nat.Partition.totalContent_conjugate`, `Nat.Partition.totalContent_eq_zero_of_conjugate_eq`, `Nat.Partition.totalContent_indiscrete`, `Nat.Partition.totalContent_ones`: total content $\kappa(\lambda)$ via `YoungDiagram.contentSum` (imported from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`), conjugation anti-symmetry, and single-row/single-column evaluations.
- `TauCeti.YoungTableau.rowSymmetrizer_mul_swap_mul_columnAntisymmetrizer_coeff_one_of_row`, `TauCeti.YoungTableau.rowSymmetrizer_mul_swap_mul_columnAntisymmetrizer_coeff_one_of_col`, `TauCeti.YoungTableau.rowSymmetrizer_mul_swap_mul_columnAntisymmetrizer_coeff_one_of_ne`, `TauCeti.YoungTableau.transpositionSum_mul_youngSymmetrizer_coeff_one_eq_sub`, `TauCeti.YoungTableau.transpositionSum_mul_youngSymmetrizer_coeff_one`: identity-coefficient formulas for `Equiv.Perm.transpositionSum` on Young symmetrizers.
- `TauCeti.YoungTableau.asAlgebraHom_spechtIdealRep_transpositionSum`, `TauCeti.asAlgebraHom_spechtModuleℂ_transpositionSum`, `TauCeti.asAlgebraHom_spechtModule_transpositionSum_of_conjugate_eq`, `TauCeti.asAlgebraHom_spechtModuleℂ_transpositionSum_of_conjugate_eq`, `TauCeti.spechtChar_swap_eq_zero_of_conjugate_eq`: Ingram--Frobenius central eigenvalue on Specht ideals and complex Specht modules, and self-conjugate transposition character vanishing (building on `TauCeti.asAlgebraHom_transpositionSum_spechtSubrepresentation`, `TauCeti.asAlgebraHom_transpositionSum_spechtModule`, and `TauCeti.choose_two_mul_spechtChar_swap` imported from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`).
- `Nat.Partition.totalContent_indiscrete_three`, `Nat.Partition.totalContent_singletonSecondRow_one`, `Nat.Partition.totalContent_ones_three`, `Nat.Partition.totalContent_three_partitions`: sign separation of $\kappa(\lambda)$ on the partitions of $3$.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*


### Minimal Garnir Generation and Garnir-Set Antisymmetrizers

`PaperLib.RepresentationTheory.Symmetric.GarnirMinGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/GarnirMinGeneration.lean) · 4 public theorems · 10 definitions · 1,366 lines

Over any field $k$ of characteristic zero, this module establishes two core structural properties of Fulton's Garnir relations inside the column-tabloid space $M^\mu_k$:

1. **Minimal Garnir generation** (`SymmetricGroup.garnirMinColSubmodule_eq_garnirColSubmodule`, `SymmetricGroup.garnirMinSubmodule_eq_garnirSubmodule`): the single-entry column exchanges ($k = 1$) generate all Fulton Garnir relations ($1 \le k \le \mu.\mathrm{colLen}(c + 1)$) column by column and globally.
2. **Garnir-set antisymmetrizers** (`TauCeti.YoungTableau.asAlgebraHom_antisymmetrizerOn_garnirSet_columnTabloid_mem`): for every cell $(i, c)$ with $(i, c + 1) \in \mu$, the antisymmetrizer $A_{X(t, i, c)}$ sends $\bar{t}$ into $G^{\mu, \min}_c$.

**Main declarations**

- `SymmetricGroup.garnirMinColSubmodule_eq_garnirColSubmodule` and `SymmetricGroup.garnirMinSubmodule_eq_garnirSubmodule`.
- `TauCeti.YoungTableau.asAlgebraHom_antisymmetrizerOn_garnirSet_columnTabloid_mem`.

**Sources**: [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Fulton's Garnir Presentation of Specht Modules

`PaperLib.RepresentationTheory.Symmetric.GarnirPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/GarnirPresentation.lean) · 5 public theorems · 15 definitions · 1,025 lines

Over any commutative ring $R$, this module constructs the canonical $R[S_n]$-module surjection $\Psi : M^\mu_R \twoheadrightarrow S^\mu_R$ from the column-tabloid module to the Specht module. Over any field $k$ of characteristic zero, it identifies $\ker \Psi = G^{\mu,\min}_k = G^\mu_k$, yielding Fulton's Garnir presentations $M^\mu_k / G^\mu_k \cong S^\mu_k$ and $M^\mu_k / G^{\mu,\min}_k \cong S^\mu_k$ (along with their partition-indexed counterparts for $\lambda$), and the complex Young-symmetrizer left-ideal identification over $\mathbb{C}$.

**Main declarations**

- `SymmetricGroup.columnTabloidToSpecht`: the canonical $R[S_n]$-module surjection $\Psi : M^\mu_R \twoheadrightarrow S^\mu_R$ sending $\bar{t} \mapsto e_t$.
- `SymmetricGroup.ker_columnTabloidToSpecht_eq_garnirMinSubmodule` and `SymmetricGroup.ker_columnTabloidToSpecht_eq_garnirSubmodule`: over any field $k$ of characteristic zero, $\ker \Psi = G^{\mu,\min}_k = G^\mu_k$.
- `SymmetricGroup.garnirQuotientEquivSpecht`, `SymmetricGroup.garnirMinQuotientEquivSpecht`, `SymmetricGroup.garnirQuotientIsoSpechtModule`, `SymmetricGroup.garnirMinQuotientIsoSpechtModule`: Fulton's Garnir presentations $M^\lambda_k / G^\lambda_k \cong S^\lambda_k$ and $M^\lambda_k / G^{\lambda,\min}_k \cong S^\lambda_k$.
- `SymmetricGroup.spechtModuleComplexIsoSpechtModuleℂ`, `SymmetricGroup.garnirQuotientℂIsoSpechtModuleℂ`, `SymmetricGroup.garnirMinQuotientℂIsoSpechtModuleℂ`, `SymmetricGroup.garnirQuotientℂIsoSpechtIdeal`: complex Specht module presentations and Young-symmetrizer left-ideal identification.

**Sources**: [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Orthogonal Realizations, Gelfand–Tsetlin Eigenbases, and Content-Sum Bounds

`PaperLib.RepresentationTheory.Symmetric.GelfandTsetlin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/GelfandTsetlin.lean) · 18 public theorems · 1 definitions · 1,152 lines

This module constructs orthogonal Euclidean realizations of finite-dimensional real representations of finite groups, establishes canonical spectral and Rayleigh-quotient invariance for symmetric group-algebra averages across orthogonal realizations, constructs the **Gelfand–Tsetlin orthonormal eigenbasis** of the real Specht module `TauCeti.spechtModuleℝ` diagonalizing all Jucys–Murphy elements $J_0, \dots, J_{n-1}$, and proves the Frobenius complete-graph content-sum bound for arbitrary Young diagrams.

**Main declarations**

- `Representation.exists_orthogonal_euclideanSpace`: Weyl-averaged orthogonal realization of any finite-dimensional real representation of a finite group on `EuclideanSpace ℝ (Fin d)` (`d = Module.finrank ℝ V`).
- `Representation.isSymmetric_sum_of_orthogonal`, `Representation.hasEigenvalue_sum_iff_of_equiv`, `Representation.sSup_rayleigh_sum_eq_of_equiv`, `Representation.sInf_rayleigh_sum_eq_of_equiv`: symmetry of inversion-invariant real group-algebra averages and canonical invariance of eigenvalues and extremal unit-sphere Rayleigh quotients across equivariant orthogonal realizations.
- `TauCeti.asAlgebraHom_transpositionSum_spechtModuleℝ`, `Equiv.Perm.jucysMurphy_last_eq_transpositionSum_sub`: real scalar action of the central transposition sum $T_n$ on `TauCeti.spechtModuleℝ` and the inductive Jucys–Murphy difference identity $J_{n} = T_{n+1} - \iota_n(T_n)$.
- `TauCeti.exists_gelfandTsetlin_orthonormalBasis`, `TauCeti.exists_spechtOrthogonalRep_gelfandTsetlin`, `TauCeti.spechtOrthogonalRep`, `TauCeti.spechtOrthogonalRep_isOrthogonal`, `TauCeti.nonempty_equiv_spechtOrthogonalRep`, `TauCeti.spechtOrthogonalRep_asAlgebraHom_jucysMurphy_basisFun`, `TauCeti.spechtOrthogonalRep_asAlgebraHom_linearComb_jucysMurphy_basisFun`: Gelfand–Tsetlin orthonormal eigenbasis of any orthogonal realization of `TauCeti.spechtModuleℝ` and canonical orthogonal model on `EuclideanSpace ℝ (StandardYoungTableau (YoungDiagram.ofPartition lam))` simultaneously diagonalizing all Jucys–Murphy elements with eigenvalues given by cell contents $c(T^{-1}(k))$.
- `YoungDiagram.two_mul_contentSum_le_card_mul_rowLen_sub_one`, `YoungDiagram.card_mul_sub_rowLen_le_two_mul_choose_sub_contentSum`, `YoungDiagram.card_mul_sub_rowLen_div_two_le_choose_sub_contentSum`: Frobenius complete-graph content-sum bounds for all Young diagrams (including `⊥`).
- `TauCeti.jucysMurphy_eigenvalues_singletonSecondRow_one`: concrete separation witness on $S_3$ for $\lambda = (2, 1)$, exhibiting the two standard Young tableaux with distinct Jucys–Murphy content vectors $(0, 1, -1)$ and $(0, -1, 1)$.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*


### $\mathrm{GL}_r(\mathbb{C})$-Invariant Matrix Polynomials and the Griffiths Positive Cone

`PaperLib.RepresentationTheory.Symmetric.GriffithsCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/GriffithsCone.lean) · 90 public theorems · 14 definitions · 1,438 lines

This module develops the space $I_i$ of $\mathrm{GL}_r(\mathbb{C})$-invariant homogeneous polynomials of degree $i$ on $r \times r$ complex matrices, the matrix Chern coefficients $c_k(A)$, the Griffiths positive cone $\Pi_i \subseteq I_i$, and the pure-proof in Lean with standard axioms of the Fulton--Lazarsfeld theorem that every Schur polynomial $S_\mu(c_1(A), \dots, c_r(A))$ lies in $\Pi_i$ as an exact polynomial identity in `MvPolynomial (Fin r × Fin r) ℂ`.

**Main declarations**

- `TauCeti.sum_spechtChar_mul_spechtChar_right`: Specht character convolution identity $\sum_{\tau \in \mathfrak{S}_i} \chi^\mu(\sigma \tau) \chi^\mu(\tau) = (i! / f^\mu) \chi^\mu(\sigma)$.
- `TauCeti.IsHomogeneousMatrixPoly`, `TauCeti.IsGLConjInvariant`, `TauCeti.IsGLInvariantHomogeneousPoly`, `TauCeti.glInvariantHomogeneousSubmodule`: homogeneous $\mathrm{GL}_r(\mathbb{C})$-conjugation-invariant matrix polynomials $I_i$.
- `TauCeti.eq_of_isGLConjInvariant_of_eq_diagonal`: diagonal uniqueness for $\mathrm{GL}_r(\mathbb{C})$-invariant matrix polynomials via Hermitian diagonalization and holomorphic continuation.
- `TauCeti.matrixChernPoly`, `TauCeti.matrixChernCoeff`, `TauCeti.matrixChernCoeffInt`, `TauCeti.univMatrixChernCoeff`, `TauCeti.univMatrixChernCoeffInt`: matrix Chern polynomial $\det(t I_r + A) = \sum_{k=0}^r c_k(A) t^{r-k}$ and its universal multivariate polynomials.
- `TauCeti.griffithsTensorPoly`, `TauCeti.IsGriffithsPositive`: Griffiths tensor contraction and the Griffiths positive cone $\Pi_i \subseteq I_i$, with convex-cone and graded-product closure, outer-product decomposition, and positivity on $A A^{\mathsf{H}}$.
- `TauCeti.cycleTracePoly`, `TauCeti.schurGriffithsTensor`, `TauCeti.univDualJacobiTrudiSchur`: cycle-trace polynomials, Specht-character Griffiths tensors, and universal dual Jacobi--Trudi Schur matrix polynomials.
- `TauCeti.univDualJacobiTrudiSchur_eq_griffithsTensorPoly`, `TauCeti.isGriffithsPositive_univDualJacobiTrudiSchur`, `TauCeti.isGriffithsPositive_sum_univDualJacobiTrudiSchur`: exact Griffiths representation and Griffiths positivity of all Schur polynomials and their nonnegative real combinations.
- `TauCeti.isGriffithsPositive_univMatrixChernCoeff_one`, `TauCeti.not_isGriffithsPositive_neg_univMatrixChernCoeff_one`: non-vacuity and sharpness witnesses separating $\Pi_1 \subsetneq I_1$ for $r \ge 1$.

**Sources**: [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Lazarsfeld 1983](https://doi.org/10.2307/2006953), *Positive Polynomials for Ample Vector Bundles*


### Hook Partitions, Murnaghan–Nakayama Hook Characters, and Two-Hook Branching

`PaperLib.RepresentationTheory.Symmetric.HookCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/HookCharacter.lean) · 32 public theorems · 13 definitions · 1,448 lines

This module develops the hook-partition predicate, hook-factorial statistic, Murnaghan–Nakayama hook character evaluations on full cycles, two-hook Littlewood–Richardson multiplicities and branching identities, and Stanley's hook character generating function:

1. **Hook partitions and hook-factorial statistic**: `Nat.Partition.IsHook`, `Nat.Partition.hookPartitions`, `Nat.Partition.adjoinOne`, `Nat.Partition.hookFactorial`, and the dimension-factorial identity $\dim_{\mathbb{Q}} S^{(n - k, 1^k)} \cdot (n - k - 1)! \, k! = (n - 1)!$.
2. **Murnaghan–Nakayama on $n$-cycles**: $\chi^{(n - k, 1^k)}((n)) = (-1)^k$ for $k < n$, and $\chi^\lambda((n)) = 0$ for every non-hook partition $\lambda \vdash n$ ($n \ge 1$).
3. **Two-hook Littlewood–Richardson coefficients and branching**: exact $\{0, 1\}$-formula for $c^\nu_{\lambda\mu}$ on hooks, the hook-restricted inverse-dimension sum $\sum_\nu c^\nu_{\lambda\mu} / \dim_{\mathbb{Q}} S^\nu = \frac{n + m}{(n + m - 1)!} t_{\lambda \circ \mu}$, and the companion signed-hook branching identity into $\beta^+$.
4. **Stanley's hook character generating function**: $\sum_{s=0}^m \chi^{(m + 1 - s, 1^s)}(\beta^+) \, x^s = \prod_{q \in \beta} (1 - (-x)^q)$ over any commutative ring.
5. **Non-vacuity and sharpness witnesses**: concrete verifications in $S_3$ and $S_4$ together with the non-hook partition $(2, 2) \vdash 4$.

**Main declarations**

- `Nat.Partition.IsHook`, `Nat.Partition.isHook_def`, `Nat.Partition.isHook_iff`, `Nat.Partition.isHook_hookPartition`, `Nat.Partition.not_isHook_zero`, `Nat.Partition.hookPartition_injective`, `Nat.Partition.instDecidableIsHook`, `Nat.Partition.IsHook.rowLen_of_pos_le_one`, `Nat.Partition.isHook_iff_rowLen_one_le_one`, `Nat.Partition.hookPartitions`, `Nat.Partition.hookPartitions_def`, `Nat.Partition.mem_hookPartitions`, `Nat.Partition.sum_hookPartitions`, `Nat.Partition.card_hookPartitions`, `Nat.Partition.adjoinOne`, `Nat.Partition.adjoinOne_def`, `Nat.Partition.adjoinOne_parts`.
- `Nat.Partition.hookFactorial`, `Nat.Partition.hookFactorial_def`, `Nat.Partition.hookFactorial_pos`, `Nat.Partition.finrank_spechtModule_hookPartition_mul_hookFactorial`.
- `Nat.Partition.spechtCharValue_hookPartition_indiscrete`, `Nat.Partition.spechtCharValue_indiscrete_eq_zero_of_not_isHook`.
- `Nat.Partition.littlewoodRichardsonCoeff_hookPartition_of_isHook`, `Nat.Partition.sum_hookPartitions_littlewoodRichardsonCoeff_div_finrank`, `Nat.Partition.sum_hookPartitions_spechtCharValue_mul_littlewoodRichardsonCoeff`.
- `Nat.Partition.sum_hookPartition_spechtCharValue_mul_pow`.
- `Nat.Partition.isHook_hookPartition_three_one`, `Nat.Partition.isHook_hookPartition_four_one`, `Nat.Partition.not_isHook_twoTwo`, `Nat.Partition.spechtCharValue_hookPartition_three_one_indiscrete`, `Nat.Partition.spechtCharValue_hookPartition_four_two_indiscrete`, `Nat.Partition.spechtCharValue_twoTwo_indiscrete`, `Nat.Partition.littlewoodRichardsonCoeff_hookPartition_two_one_two_zero_four_one`, `Nat.Partition.littlewoodRichardsonCoeff_hookPartition_two_one_two_zero_four_zero`, `Nat.Partition.sum_hookPartition_spechtCharValue_mul_pow_indiscrete_two`, `Nat.Partition.sum_hookPartition_spechtCharValue_mul_pow_indiscrete_three_eval_two`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Macdonald's Internal Product Formula and Horizontal-Strip Skew Schur Factorization

`PaperLib.RepresentationTheory.Symmetric.InternalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/InternalProduct.lean) · 57 public theorems · 12 definitions · 1,486 lines

This module formalizes two classical symmetric-function theorems (Macdonald, *Symmetric Functions and Hall Polynomials*, Ch. I.5 and Ch. I.7, Ex. 23(c)), their Schur-positivity consequences, and their symmetric-group representation-theoretic bridge:

1. **Horizontal-strip skew Schur factorization**: when `outer.InterlacedBy inner`, `s_{outer / inner} = ∏ r < outer.colLen 0, h_{outer.rowLen r - inner.rowLen r}` over any commutative semiring `R`.
2. **Macdonald's coproduct and chain formulas**: over any commutative ring `R` (`a + b ≤ d`), `(f₁ · f₂) *_{\mathrm{K}} s_lam = ∑_{ν ⊢ b} (f₁ *_{\mathrm{K}} s_{lam/ν})(f₂ *_{\mathrm{K}} s_ν)` for degree-`a` `f₁` and degree-`b` `f₂`. Iterating along a composition `α : List ℕ` (or the sorted parts of `μ ⊢ n`) gives `h_α *_{\mathrm{K}} s_lam = ∑_c ∏_i s_{c_i / c_{i+1}}` over all valid decreasing Young-diagram chains from `ofPartition lam` to `⊥`.
3. **Schur-positivity and single-chain domination**: every chain skew Schur product is an `ℕ`-linear combination of Schur polynomials, yielding `⟨∏_i s_{c_i / c_{i+1}}, s_γ⟩ ≤ ⟨h_α *_{\mathrm{K}} s_lam, s_γ⟩`.
4. **Representation-theoretic bridge**: `⟨h_μ *_{\mathrm{K}} s_lam, s_γ⟩` equals `dim_ℚ Hom_{S_n}(S^γ, M^μ ⊗ S^lam)`. Whenever a valid chain satisfies `∏_i s_{c_i / c_{i+1}} = h_ν`, `M^ν` embeds into `M^μ ⊗ S^lam` over `ℚ`, `ℂ`, and every characteristic-zero field `k`.

**Main declarations**

- All declarations below live in `namespace RepresentationTheory.Symmetric`:
- Horizontal strips: `interlacedBy_iff_le_and_rowLen_succ_le`, `skewSchurPoly_eq_prod_hsymm_of_interlacedBy`, `horizontalStripPartition`, `prod_hsymm_eq_hsymmPart`, `skewSchurPoly_eq_hsymmPart_horizontalStripPartition`.
- Compositions, chains, and Macdonald's formula: `hsymmList`, `IsDiagramChain`, `diagramChains`, `chainSkewSchurPoly`, `internalKroneckerMul_psumPart_left`, `coe_internalKroneckerMul_mul_schurPoly`, `coe_internalKroneckerMul_hsymm_mul_schurPoly`, `coe_internalKroneckerMul_hsymmList_schurPoly`, `coe_internalKroneckerMul_hsymmPart_schurPoly`.
- Schur-positivity: `IsSchurPositive`, `isSchurPositive_skewSchurPoly`, `isSchurPositive_chainSkewSchurPoly`, `isSchurPositive_internalKroneckerMul_hsymmList_sub_chain`, `hallInner_chainSkewSchurPoly_le_internalKroneckerMul`, `hallInner_chainSkewSchurPoly_le_internalKroneckerMul_hsymmPart`.
- Representation bridge and witnesses: `frobeniusCharacteristic_permutationModule`, `frobeniusCharacteristic_permutationModule_tprod_spechtModuleℂ`, `finrank_intertwiningMap_spechtModule_permutationModule_tprod`, `hallInner_internalKroneckerMul_hsymmPart_schurPoly_eq_finrank`, `finrank_intertwiningMap_spechtModule_permutationModule_le_of_chain`, `exists_injective_intertwiningMap_permutationModule_charZero`, `exists_injective_intertwiningMap_permutationModule_rat`, `exists_injective_intertwiningMap_permutationModule_complex`, `skewSchurPoly_singletonSecondRow_one_ones_one_eq_hsymm_sq`, `exists_injective_intertwiningMap_ones_three_singletonSecondRow`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Murnaghan 1938](https://doi.org/10.2307/2371610), *The Analysis of the Kronecker Product of Irreducible Representations of the Symmetric Group*


### Jucys's Class-Sum Formula, Monotone Transposition Factorizations, and Center Surjectivity

`PaperLib.RepresentationTheory.Symmetric.JucysCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/JucysCenter.lean) · 50 public theorems · 4 definitions · 1,441 lines

This module develops stable symmetric-function evaluation at Jucys--Murphy elements, Jucys's elementary symmetric class-sum theorem, the unique strictly-monotone transposition factorization in $S_n$, and the converse to Jucys's centrality theorem over characteristic-zero fields:

1. **Stable symmetric-function evaluation** (`Equiv.Perm.jucysMurphySymEval`): composition of `TauCeti.SymmetricFunction.specialization` and `TauCeti.jucysMurphyEval` into $R[S_n]$, central over any commutative ring $R$, with `@[simp]` rules on $e_k$, $h_k$, $p_k$, and $e_\mu$.
2. **Monotone transposition factorization and Jucys's class-sum theorem**: unique factorization `Equiv.Perm.existsUnique_strictlyMonotone_swap_list` into $(a_r \; b_r)$ ($a_r < b_r$, strictly increasing $b_r$), `orbitCount σ + L.length = n`, cycle-merging without cutting, exact orbit equality with $\langle \sigma \rangle$, and `Equiv.Perm.jucysMurphyEval_esymm_eq_sum_orbitCount` (identifying $\mathrm{ev}_J(e_k)$ with the sum of permutations of cycle count $n - k$, and $\prod_{k=1}^{n-1} J_k$ with the sum of all full $n$-cycles).
3. **Content-multiset reconstruction and center surjectivity**: `YoungDiagram.eq_of_map_cellContent_eq` reconstructs a Young diagram from its cell-content multiset; via `TauCeti.spechtOrthogonalRep`, Vieta's formula, and Lagrange interpolation in $e_1, \dots, e_n$, symmetric evaluations realize the primitive central idempotents of $\mathbb{C}[S_n]$ and surject onto $Z(K[S_n])$ over every field $K$ of characteristic zero.
4. **Concrete witnesses on $S_3$**: positive/negative `IsStrictMonotoneSwapList` witnesses, explicit class-sum verification, and symmetric preimages spanning $Z(\mathbb{Q}[S_3])$.

**Main declarations**

- `Equiv.Perm.jucysMurphySymEval`, `Equiv.Perm.jucysMurphySymEval_def`, `Equiv.Perm.jucysMurphySymEval_mem_center`, `Equiv.Perm.IsStrictMonotoneSwapList`, `Equiv.Perm.strictMonotoneSwapList`, `Equiv.Perm.existsUnique_strictlyMonotone_swap_list`, `Equiv.Perm.IsStrictMonotoneSwapList.orbitCount_prod_add_length`, `Equiv.Perm.IsStrictMonotoneSwapList.orbitRel_closure_eq_sameCycle`, `Equiv.Perm.jucysMurphyEval_esymm_eq_sum_orbitCount`, `Equiv.Perm.jucysMurphySymEval_stableEsymm_eq_sum_classSum`, `Equiv.Perm.jucysMurphyEval_esymm_sub_one_eq_noncommProd`, `Equiv.Perm.jucysMurphyEval_esymm_sub_one_eq_sum_orbitCount_one`, `YoungDiagram.eq_of_map_cellContent_eq`, `Nat.Partition.cellContent_esymm_injective`, `Equiv.Perm.jucysMurphyEval_surjective_center`, `Equiv.Perm.jucysMurphySymEval_surjective_center`.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*


### Jucys--Murphy Elements, Coxeter Braiding, and Central Symmetric Polynomials

`PaperLib.RepresentationTheory.Symmetric.JucysMurphy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/JucysMurphy.lean) · 29 public theorems · 1 definitions · 571 lines

Inside the symmetric-group algebra $R[S_n]$, the tower of point-stabilizer subgroups $S_1 \subset S_2 \subset \dots \subset S_n$ generates the commutative family of Jucys--Murphy elements $J_k = \sum_{i < k} (i \; k)$ ($k \in [n]$), whose sum is the all-transpositions class sum $T_n = \sum_{i < k} (i \; k)$ (defined canonically as `Equiv.Perm.jucysMurphy` and `Equiv.Perm.transpositionSum` in `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`):

1. **Jucys--Murphy elements, commutation, and Coxeter braiding**: over any semiring $R$, `Equiv.Perm.jucysMurphy` satisfies $J_0 = 0$, $\sum_k J_k = T_n$, explicit coefficient formulas, commutation with permutations fixing $\{m \ge k\}$ or swapping points $> k$, pairwise commutativity $J_j J_k = J_k J_j$, and the adjacent-transposition braiding relations $s_k J_k s_k + s_k = J_{k+1}$, $J_{k+1} s_k = s_k J_k + 1$, $[s_k, J_k + J_{k+1}] = 0$, and $[s_k, J_m] = 0$ for $m \notin \{k, k + 1\}$; over any commutative semiring $R$, compatibility with the point-stabilizer algebra map $R[S_n] \to R[S_{n+1}]$ and algebra/index transport of $T_n$; over any ring $R$, also $[s_k, J_k J_{k+1}] = 0$.
2. **Jucys's centrality theorem**: over any commutative semiring $R$, pairwise commutativity of the Jucys--Murphy elements induces a unique $R$-algebra evaluation homomorphism `TauCeti.jucysMurphyEval` sending $X_k \mapsto J_k$ with $\mathrm{ev}_J(e_1) = T_n$, and over any commutative ring $R$ every symmetric polynomial $P \in R[x_0, \dots, x_{n-1}]^{S_n}$ maps into the center $Z(R[S_n])$, including elementary symmetric evaluations $\mathrm{ev}_J(e_r)$ and power-sum evaluations $\mathrm{ev}_J(p_r)$.
3. **Separation in $\mathbb{Z}[S_3]$**: the individual element $J_1 = (0 \; 1)$ does not belong to $Z(\mathbb{Z}[S_3])$, whereas the symmetric sum $J_0 + J_1 + J_2 = T_3$ belongs to $Z(\mathbb{Z}[S_3])$.

**Main declarations**

- `Equiv.Perm.jucysMurphy`, `Equiv.Perm.transpositionSum` (re-exported from `PaperLib.RepresentationTheory.SymmetricGroup.JucysMurphy`), `TauCeti.jucysMurphyEval`: Jucys--Murphy elements $J_k$, the all-transpositions class sum $T_n$, and the polynomial evaluation algebra homomorphism $\mathrm{ev}_J : R[x_0, \dots, x_{n-1}] \to R[S_n]$.
- `Equiv.Perm.commute_jucysMurphy`, `TauCeti.swap_mul_jucysMurphy_mul_swap_add_swap`, `TauCeti.jucysMurphy_succ_mul_swap`, `TauCeti.commute_swap_jucysMurphy_add`, `TauCeti.commute_swap_jucysMurphy_mul`: pairwise commutativity and Coxeter braiding laws.
- `TauCeti.jucysMurphyEval_mem_center`, `TauCeti.jucysMurphyEval_esymm_mem_center`, `TauCeti.jucysMurphyEval_psum_mem_center`, `Equiv.Perm.transpositionSum_mem_center`: Jucys's centrality theorem and specializations.
- `TauCeti.jucysMurphy_one_fin_three_notMem_center`, `TauCeti.sum_jucysMurphy_fin_three_eq_transpositionSum`, `TauCeti.transpositionSum_three_int_mem_center`: non-centrality vs. centrality separation in $\mathbb{Z}[S_3]$.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Zinn-Justin 2009](https://doi.org/10.1007/s11005-009-0365-9), *Jucys–Murphy Elements and Weingarten Matrices*


### Littlewood–Richardson, Pieri, and Dual Pieri Rules for Specht Modules

`PaperLib.RepresentationTheory.Symmetric.LittlewoodRichardson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/LittlewoodRichardson.lean) · 34 public theorems · 2 definitions · 641 lines

Using the outer induction product `TauCeti.ClassFunction.outerIndProd`, the outer tensor induction `FDRep.outerTensorInd`, and the multiplicativity of `TauCeti.frobeniusCharacteristicPoly` from `PaperLib.RepresentationTheory.Symmetric.OuterInduction`, this module translates the Littlewood–Richardson, Pieri, and dual Pieri expansions of Schur polynomials into character identities, Specht-module decompositions over $\mathbb{Q}$ and $\mathbb{C}$, branching multiplicities along `Equiv.Perm.finSumPermHom`, and concrete separation in $S_4$.

**Main declarations**

- `YoungDiagram.instDecidableInterlacedByLR`, `YoungDiagram.instDecidableIsVerticalStripLR`: decidability of horizontal-strip interlacing and vertical-strip containment on Young diagrams.
- `TauCeti.littlewoodRichardsonCoeff`, `TauCeti.outerIndProd_spechtChar_eq_sum`, `TauCeti.nonempty_iso_outerTensorInd_spechtModule_directSum`, `TauCeti.finrank_hom_spechtModule_outerTensorInd`, `TauCeti.finrank_hom_externalTensor_spechtModule_res_finSumPermHom`: the Littlewood–Richardson rule for characters, Specht modules over $\mathbb{Q}$ and $\mathbb{C}$, and block restrictions.
- `TauCeti.outerIndProd_spechtChar_indiscrete_eq_sum`, `TauCeti.nonempty_iso_outerTensorInd_spechtModule_indiscrete`, `TauCeti.outerIndProd_spechtChar_ones_eq_sum`, `TauCeti.nonempty_iso_outerTensorInd_spechtModule_ones`: the Pieri and dual Pieri rules.
- `Nat.Partition.twoTwo`, `TauCeti.finrank_hom_spechtModule_twoTwo_outerTensorInd`, `TauCeti.finrank_hom_spechtModule_ones_four_outerTensorInd`: concrete separation of outer induction multiplicities in $S_4$.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Knutson & Tao 1999](https://doi.org/10.1090/s0894-0347-99-00299-4), *The honeycomb model of $GL_n(\mathbb C)$ tensor products I: Proof of the saturation conjecture*


### Minimal Faithful Representation Dimension of the Symmetric Group

`PaperLib.RepresentationTheory.Symmetric.MinimalFaithful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/MinimalFaithful.lean) · 8 public theorems · 1 definitions · 803 lines

This module proves that over any field $k$ of characteristic zero, the minimal dimension of a faithful finite-dimensional representation of the symmetric group $S_n = \mathrm{Equiv.Perm} (\mathrm{Fin}\,n)$ is $n - 1$ for every $n \in \mathbb{N}$ (where $0 - 1 = 0$ in $\mathbb{N}$).

**Main declarations**

- `TauCeti.finrank_spechtModule_ge_pred`: for $n \ge 5$ and any partition $\mu \vdash n$ other than `(n)` and `(1^n)`, `n - 1 ≤ Module.finrank ℚ (spechtModule (R := ℚ) μ)`.
- `TauCeti.pred_le_finrank_of_faithful_perm`: any faithful finite-dimensional representation of $S_n$ over a characteristic-zero field $k$ has dimension at least $n - 1$.
- `TauCeti.exists_faithful_representation_perm_finrank_eq`: for every characteristic-zero field $k$ and $n \in \mathbb{N}$, there exists a faithful representation of $S_n$ over $k$ of dimension $n - 1$.
- `TauCeti.isLeast_finrank_faithful_perm`: $n - 1$ is the exact minimum dimension of a faithful representation of $S_n$ over any characteristic-zero field $k$.
- `TauCeti.not_injective_symmetricGroupFourTwoDimensionalRepresentation`: sharpness witness for $n = 4$, showing that the irreducible $2$-dimensional representation of $S_4$ has dimension $2 < 4 - 1$ and is not faithful.

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Rasala 1977](https://doi.org/10.1016/0021-8693(77)90366-0), *On the minimal degrees of characters of Sn*; [Easdown & Praeger 1988](https://doi.org/10.1017/s0004972700027489), *On minimal faithful permutation representations of finite groups*


### Modular Augmentation Representations and Fixed-Point Obstructions

`PaperLib.RepresentationTheory.Symmetric.ModularAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/ModularAugmentation.lean) · 34 public theorems · 7 definitions · 1,430 lines

This module develops two pillars of finite-group representation theory over arbitrary fields for symmetric groups $S_n$, alternating groups $A_n$, and central double covers $2.A_n$:

1. **Elementary abelian fixed-point obstructions**: Over any field $F$ with $(p : F) \ne 0$, every nontrivial representation of $C_p \times C_p$ admits a non-identity element with a nonzero fixed vector (`Representation.exists_ne_one_fixed_of_elemAbelian_sq`). Embedding $C_p \times C_p$ into $A_n$ ($2p \le n$) and every central double cover $\pi : E \twoheadrightarrow A_n$ ($\lvert \ker \pi \rvert = 2$, $n \ge 8$) gives fixed-point obstructions for $A_n$, $S_n$, and $2.A_n$.
2. **Modular augmentation representations $W$ and $W / U$**: For finite $X$ and a group $G$ acting on $X$, $U \le W$ iff $(\lvert X \rvert : F) = 0$. When $G = A_n$ ($n \ge 4$) and $(n : F) \ne 0$, $W$ is irreducible; when $(n : F) = 0$ and $n \ge 5$ (or $n = 4$, $F = \mathbb{F}_2$, or $S_n$ with $n \ge 3$), $U$ is the unique proper nonzero subrepresentation of $W$, so $W / U$ is irreducible of dimension $n - 2$.
3. **Fixed-point-free prime-order elements**: Permutations of prime order $p$ on a $p$-element set act fixed-point-freely on $W$ when $(p : F) \ne 0$, and on a $(p + 1)$-element set act fixed-point-freely on $W / U$ when $(p + 1 : F) = 0$.

**Main declarations**

- `Representation.exists_ne_one_fixed_of_elemAbelian_sq`, `Representation.exists_orderOf_eq_prime_fixed_of_injective_elemAbelian_sq`, `alternatingGroup.exists_injective_elemAbelian_sq`, `alternatingGroup.exists_orderOf_eq_prime_fixed_of_two_mul_le`, `Equiv.Perm.exists_orderOf_eq_prime_fixed_of_two_mul_le`, `MonoidHom.IsCentralExtension.exists_injective_elemAbelian_sq_alternatingGroup`, `MonoidHom.IsCentralExtension.exists_orderOf_eq_prime_fixed_alternatingGroup`.
- `Subrepresentation.quotientOrderIso`, `Subrepresentation.isIrreducible_quotient_iff_isCoatom`, `MonoidHom.orderOf_map_eq_prime_of_coprime_natCard_ker`, `Representation.fixedSubspace_comp`.
- In `Representation`: `invariantLine_le_augmentationSubrepresentation_iff`, `invariantLineInAugmentation`, `augmentationQuotient`, `finrank_augmentationQuotient`, `isAtom_augmentationSubrepresentation_alternatingGroup`, `isIrreducible_augmentationSubrepresentation_alternatingGroup`, `eq_bot_or_eq_invariantLine_or_eq_top_of_le_augmentationSubrepresentation_alternating`, `isIrreducible_augmentationQuotient_alternatingGroup`, `isIrreducible_augmentationQuotient_perm`, `isIrreducible_augmentationQuotient_alternatingGroup_fin_four_zmodTwo`, `isIrreducible_augmentationQuotient_alternatingGroup_zmod_of_prime_dvd_succ`.
- `Equiv.Perm.augmentationSubrepresentation_fixedSubspace_eq_bot_of_orderOf_eq_prime`, `alternatingGroup.augmentationSubrepresentation_fixedSubspace_eq_bot_of_orderOf_eq_prime`, `Equiv.Perm.augmentationQuotient_fixedSubspace_eq_bot_of_orderOf_eq_prime`, `alternatingGroup.augmentationQuotient_fixedSubspace_eq_bot_of_orderOf_eq_prime`, `alternatingGroup.exists_simple_fdRep_complex_fixedSubspace_eq_bot_of_prime`.
- Concrete witnesses on $A_5/\mathbb{F}_2$, $A_5/\mathbb{F}_5$, $A_4/\mathbb{F}_2$, $A_6/\mathbb{F}_3$.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Mortimer 1980](https://doi.org/10.1112/plms/s3-41.1.1), *The Modular Permutation Representations of the Known Doubly Transitive Groups*


### Block Embeddings, Outer Induction, and the Stable Frobenius Characteristic

`PaperLib.RepresentationTheory.Symmetric.OuterInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/OuterInduction.lean) · 37 public theorems · 9 definitions · 578 lines

Block embeddings `Equiv.Perm (Fin a) × Equiv.Perm (Fin b) ↪ Equiv.Perm (Fin (a + b))` induce an outer induction product on class functions and an outer tensor induction construction on finite-dimensional representations of symmetric groups. Under the finite-variable and stable Frobenius characteristic maps, this induction product corresponds to the multiplication of symmetric polynomials and symmetric functions.

**Main declarations**

- `Equiv.Perm.finBlockSubgroup`, `Equiv.Perm.finSumPermRangeEquiv`: the block subgroup $H_{a,b} \le S_{a+b}$ and its canonical group isomorphism with $S_a \times S_b$.
- `TauCeti.ClassFunction.externalProd`, `TauCeti.ClassFunction.outerIndProd`: the external product $f \boxtimes g$ and outer induction product $f \circledast g$ of class functions over any commutative ring.
- `FDRep.outerTensorInd`, `FDRep.ofFDRep_outerTensorInd`, `FDRep.finrank_hom_externalTensor_res_finSumPermHom`: outer tensor induction $V \circledast W$ of finite-dimensional symmetric-group representations, character compatibility, and Frobenius reciprocity along `Equiv.Perm.finSumPermHom`.
- `TauCeti.frobeniusCharacteristicPoly`, `TauCeti.stableFrobeniusCharacteristicHomogeneous`, `TauCeti.stableFrobeniusCharacteristic`: the cycle-type polynomial map in any finite alphabet, the degree-$n$ linear equivalence $\mathrm{CF}_{\mathbb{C}}(S_n) \simeq \Lambda_{\mathbb{C}}^n$, and the stable Frobenius characteristic into $\Lambda_{\mathbb{C}}$.
- `TauCeti.frobeniusCharacteristicPoly_outerIndProd`, `TauCeti.stableFrobeniusCharacteristic_outerIndProd`: multiplicativity of the finite-alphabet and stable Frobenius characteristics under outer induction.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Plancherel Measure, RSK Pushforward, Growth Markov Chain, and Normalized Dimension

`PaperLib.RepresentationTheory.Symmetric.Plancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/Plancherel.lean) · 68 public theorems · 11 definitions · 996 lines

Flags: 2 formalization caveats

Representation-theoretic, combinatorial, and probabilistic foundations of the Plancherel measure on Young diagrams and the Plancherel growth Markov chain on Young's lattice:

1. **Irreducible complex representation bridge**: canonical equivalence between `SizedYoungDiagram n` and `TauCeti.SimpleFDRepClasses ℂ (Equiv.Perm (Fin n))`, preserving dimensions and giving the Burnside–Wedderburn sum-of-squares identities.
2. **Plancherel weights and discrete probability measure**: $\mu_{\mathrm{Pl}}(\mu) = (f^\mu)^2 / |\mu|!$, hook-length formula, scoped discrete measurable space `YoungDiagram.Plancherel`, and discrete probability measure `plancherelMeasure n`.
3. **RSK pushforward theorem**: under the uniform distribution on $S_n$, the RSK shape has exact Plancherel law and each fixed insertion tableau has probability $f^\mu / n!$.
4. **Plancherel growth Markov chain and Ionescu–Tulcea path law**: transition weights $p(\mu, \nu) = f^\nu / ((|\mu| + 1) f^\mu)$, telescoping chain probabilities $f^\mu / |\mu|!$, Markov kernel `plancherelKernel`, path law `plancherelPathLaw`, almost-sure infinite tableau concentration, exact time-$n$ marginals, and $L^2$/a.e. limit identification.
5. **Vershik–Kerov normalized dimension**: $c(\mu) = (-2 / \sqrt{|\mu|}) \log(f^\mu / \sqrt{|\mu|!})$, hook-length and exponential equivalences, interval equivalences, and concrete witnesses on `(2, 1)` and `(2)`.

**Main declarations**

- `YoungDiagram.sizedYoungDiagramEquivSimpleFDRepClassesℂ`, `YoungDiagram.finrank_sizedYoungDiagramEquivSimpleFDRepClassesℂ`, `YoungDiagram.sum_sq_standardCount_sized`, `YoungDiagram.sum_sq_finrank_simpleFDRepClassesℂ`.
- `YoungDiagram.plancherelWeight`, `YoungDiagram.plancherelWeightSimpleFDRepℂ`, `YoungDiagram.sum_plancherelWeight_sized`, `YoungDiagram.plancherelMeasure`, `YoungDiagram.plancherelMeasure_singleton`, `YoungDiagram.integral_plancherelMeasure`.
- `YoungDiagram.rskShape`, `YoungDiagram.rskLeftPair`, `YoungDiagram.card_filter_rskShape_eq`, `YoungDiagram.rskShape_uniform_prob_eq_plancherelWeight`, `YoungDiagram.rskLeftTableau_uniform_prob_eq`, `YoungDiagram.rsk_expectation_eq_plancherel`.
- `YoungDiagram.plancherelTransition`, `YoungDiagram.sum_addables_plancherelTransition_eq_one`, `YoungDiagram.sum_sized_plancherelTransition_eq_one`, `YoungDiagram.sum_plancherelWeight_mul_plancherelTransition`, `YoungDiagram.plancherelChainProb`, `YoungDiagram.plancherelChainProb_eq`, `YoungDiagram.sum_plancherelChainProb_eq_plancherelWeight`.
- `YoungDiagram.plancherelKernel`, `YoungDiagram.plancherelKernel_apply_singleton`, `YoungDiagram.plancherelPathLaw`, `YoungDiagram.plancherelPathLaw_ae_infiniteTableau`, `YoungDiagram.plancherelPathLaw_map_prefix_apply_singleton`, `YoungDiagram.plancherelPathLaw_eval_singleton`, `YoungDiagram.plancherelPathLaw_map_eval_eq`, `YoungDiagram.integral_plancherelPathLaw_eval`, `YoungDiagram.eq_of_tendsto_ae_plancherelPathLaw_of_tendsto_secondMoment`.
- `YoungDiagram.normalizedDim`, `YoungDiagram.normalizedDim_eq_of_prod_hookLength`, `YoungDiagram.standardCount_eq_exp_normalizedDim`, `YoungDiagram.plancherelWeight_eq_exp_normalizedDim`, `YoungDiagram.normalizedDim_mem_Ioo_iff`, `YoungDiagram.normalizedDim_mem_Icc_iff`, `YoungDiagram.plancherelWeight_singletonSecondRow_one`, `YoungDiagram.normalizedDim_indiscrete_two`.

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Borodin, Okounkov & Olshanski 2000](https://doi.org/10.1090/s0894-0347-00-00337-4), *Asymptotics of Plancherel measures for symmetric groups*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*; [Stanley 1988](https://doi.org/10.1090/s0894-0347-1988-0941434-9), *Differential Posets*


### Power-Sum Plethysm, Deformed Heisenberg Operators, and Cyclic Exterior Traces

`PaperLib.RepresentationTheory.Symmetric.PlethysmHeisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/PlethysmHeisenberg.lean) · 89 public theorems · 20 definitions · 1,345 lines

Flags: 2 formalization caveats

This module constructs the power-sum polynomial presentation `MvPolynomial ℕ+ R ≃ₐ[R] TauCeti.SymmetricFunction R` over any commutative $\mathbb{Q}$-algebra $R$, develops the classical and $(q_1, q_2)$-deformed Heisenberg operators together with the deformed Hall inner product and origin-pushforward intertwiner, proves the plethystic exponential vertex identity, and establishes the rational kernel $\zeta(x)$ together with the $d$-dimensional cyclic-shift exterior-power trace theorem.

**Main declarations**

- `TauCeti.SymmetricFunction.psumAlgHom`, `TauCeti.SymmetricFunction.psumAlgEquiv`, `TauCeti.SymmetricFunction.psumAlgHom_weightedHomogeneousComponent`, `TauCeti.SymmetricFunction.algHom_ext_psum`: power-sum polynomial freedom and weighted grading.
- `TauCeti.SymmetricFunction.psumMulOp`, `TauCeti.SymmetricFunction.psumAdjOp`, `TauCeti.SymmetricFunction.deformedPsumAdjOp`, `TauCeti.SymmetricFunction.originPushforwardAlgHom`, `TauCeti.SymmetricFunction.deformedHallInner`: Heisenberg operators, origin pushforward, deformed Hall inner product, commutation relations, and Hall adjointness.
- `TauCeti.SymmetricFunction.plethysticShiftAlgHom`, `TauCeti.SymmetricFunction.psumShiftDerivSeq`, `TauCeti.SymmetricFunction.plethysticExpCoeff`, `TauCeti.SymmetricFunction.plethysticExpPoly`, `TauCeti.SymmetricFunction.plethysticShiftAlgHom_eq_plethysticExpPoly`: additive plethystic shifts and the plethystic exponential vertex identity.
- `TauCeti.SymmetricFunction.zetaKernel`, `TauCeti.SymmetricFunction.zetaKernel_inv_mul`, `TauCeti.SymmetricFunction.zetaLogCoeff`, `TauCeti.SymmetricFunction.cycleShiftPerm`, `TauCeti.SymmetricFunction.cycleShiftSign`, `TauCeti.SymmetricFunction.cycleShiftExteriorTrace`, `TauCeti.SymmetricFunction.cycleShiftExteriorTrace_eq_prod`: rational kernel $\zeta(x)$ and $d$-dimensional cyclic-shift exterior-power trace theorem.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Jing 1991](https://doi.org/10.1016/0021-8693(91)90177-a), *Vertex operators, symmetric functions, and the spin group*


### Bounded Weight Partitions, Jacobi–Trudi Schur Determinants, and Two-Row Schur Inequalities

`PaperLib.RepresentationTheory.Symmetric.SchurInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/SchurInequality.lean) · 65 public theorems · 10 definitions · 1,016 lines

Flags: 1 formalization caveat

This module develops bounded weight-$i$ partitions $\Gamma(i, r)$, Jacobi–Trudi Schur determinants $S_\lambda(c_1, \dots, c_r)$ over any commutative ring, their bridge to `TauCeti.schurPoly`, and the abstract multiplicative-cone and ordered-ring two-row Schur inequality engine bounding every Chern monomial $c_\lambda$ between $c_i$ and $c_1^i$.

**Main declarations**

- `IsBoundedWeightPartition`, `boundedWeightPartitions`, `twoRowPartition`: bounded weight-$i$ partitions $\Gamma(i, r)$ with parts at most $r$, finite enumeration, and two-row partitions.
- `IsBoundedWeightPartition.toPartition`, `IsBoundedWeightPartition.conjugatePartition`, `colLen_ofPartition_conjugatePartition`, `rowLen_zero_ofPartition_conjugatePartition_le`, `colLen_zero_ofPartition_conjugatePartition_le`: bridge from $\Gamma(i, r)$ to `Nat.Partition i` and transposed Young diagrams.
- `chernLookup`, `jacobiTrudiMatrix`, `jacobiTrudiSchur`, `map_jacobiTrudiSchur`: integer-indexed Chern lookup and Jacobi–Trudi Schur determinants over any commutative ring.
- `jacobiTrudiSchur_topChernPartition`, `jacobiTrudiSchur_twoRowPartition_eq_chernLookup`, `jacobiTrudiSchur_twoRowPartition`, `jacobiTrudiSchur_unitChernPartition_recurrence`, `jacobiTrudiSchur_esymm_eq_schurPoly`: exact evaluations for top, two-row, and unit partitions (dual Segre recurrence) and identification with `TauCeti.schurPoly`.
- `chern_step_sub_mem`, `chern_split_sub_mem`, `chernMonomial_sub_top_mem`, `chern_pow_one_sub_mem_of_first_row`, `pow_one_sub_chernMonomial_mem_of_first_row`, `chern_pow_one_sub_mem`, `pow_one_sub_chernMonomial_mem`: subsemiring-cone two-row Schur inequality engine and first-row-only upper bound.
- `chern_le_chernMonomial`, `chernMonomial_le_pow_one_of_first_row`, `chernMonomial_le_pow_one`, `chernMonomial_bounds`, `chernMonomial_eq_zero_of_first_pow_eq_zero`, `chernMonomial_pos_of_top_pos`, `dualChernSeq_inequalities`: ordered-ring Chern monomial bounds, vanishing and positivity propagation, and dual signed Chern inequalities.
- `firstRowSharpnessSeq`, `exists_first_row_sub_nonneg_and_chernMonomial_lt_top`, `binomialChernSeq`, `exists_two_row_schur_nonneg_witness`, `exists_isBoundedWeightPartition`, `exists_not_isBoundedWeightPartition`: sharpness counterexample for the first-row condition and `[Nontrivial]` non-vacuity witnesses.

**Sources**: [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Lazarsfeld 1983](https://doi.org/10.2307/2006953), *Positive Polynomials for Ample Vector Bundles*


### Skew Specht Modules, Skew Characters, and Combinatorial Degrees

`PaperLib.RepresentationTheory.Symmetric.SkewCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/SkewCharacter.lean) · 33 public theorems · 9 definitions · 669 lines

For arbitrary Young diagrams `inner` and `outer` with size difference $m = |\mathrm{outer}| - |\mathrm{inner}|$, this module constructs the rational and complex skew Specht representations $S^{\mathrm{outer}/\mathrm{inner}}_{\mathbb{Q}}$ and $S^{\mathrm{outer}/\mathrm{inner}}_{\mathbb{C}}$ of $S_m$, their integer-valued character $\chi^{\mathrm{outer}/\mathrm{inner}}$, its descent to partitions of $m$, and the scalar-extended class function over any commutative ring $R$.

**Main declarations**

- `YoungDiagram.skewSpechtModuleℚ`, `YoungDiagram.skewSpechtModuleℂ`: rational and complex skew Specht modules in `FDRep` realized via Littlewood–Richardson direct sums.
- `YoungDiagram.skewSpechtChar`, `YoungDiagram.skewSpechtCharValue`, `YoungDiagram.skewSpechtClassFunction`: integer-valued skew character, cycle-partition character values, and scalar-extended skew class functions over any commutative ring `R`.
- `YoungDiagram.frobeniusCharacteristicPoly_skewSpechtClassFunction`, `YoungDiagram.stableFrobeniusCharacteristicHomogeneous_skewSpechtClassFunction`, `YoungDiagram.stableFrobeniusCharacteristic_skewSpechtClassFunction`: finite-alphabet and stable Frobenius characteristic images equal to skew Schur polynomials and stable skew Schur functions.
- `YoungDiagram.skewSpechtChar_one`, `YoungDiagram.finrank_skewSpechtModuleℚ`, `YoungDiagram.finrank_skewSpechtModuleℂ`: unconditional identity $\chi^{\mathrm{outer}/\mathrm{inner}}(1) = |\mathrm{SYT}(\mathrm{outer}/\mathrm{inner})|$ and module dimensions over $\mathbb{Q}$ and $\mathbb{C}$.
- `YoungDiagram.skewSpechtChar_self`, `YoungDiagram.skewSpechtChar_bot_one`, `YoungDiagram.skewSpechtCharValue_bot`, `YoungDiagram.skewSpechtChar_ones_one_singletonSecondRow_one_one`, `YoungDiagram.skewSpechtCharValue_ones_one_singletonSecondRow_one_indiscrete_two`: diagonal, straight-shape, and $(2, 1)/(1)$ specializations.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*


### Symmetric-Group Inclusion Tower and Two-Sided Specht Ideal Branching

`PaperLib.RepresentationTheory.Symmetric.SpechtIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/SpechtIdeal.lean) · 18 public theorems · 3 definitions · 529 lines

This module develops the canonical inclusion tower $S_n \hookrightarrow S_m$ ($n \le m$), the minimal two-sided Specht ideals $I_\mu = F[S_n] e_\mu$ generated by primitive central Specht idempotents, and the characteristic-zero Young-lattice branching characterization of the two-sided ideal of $F[S_m]$ generated by $\iota_{n,m}(I_\lambda)$.

**Main declarations**

- `Equiv.Perm.castLEHom`, `Equiv.Perm.castLEAlgHom`: canonical group and group-algebra inclusions $S_n \hookrightarrow S_m$ and $F[S_n] \to_F F[S_m]$ for $n \le m$.
- `Equiv.Perm.spechtTwoSidedIdeal`, `Equiv.Perm.mem_spechtTwoSidedIdeal_iff`, `Equiv.Perm.spechtTwoSidedIdeal_eq_span_mul`: minimal two-sided Specht ideals $I_\mu = F[S_n] e_\mu$ and their absorption characterization.
- `Equiv.Perm.spechtBlockIdempotent_mem_twoSidedIdeal_of_le`, `Equiv.Perm.mem_twoSidedIdeal_induced_iff`: Young-lattice branching generation of induced two-sided Specht ideals in characteristic zero.

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Two-Last Subgroup Projectors, Active Partitions, and Fourier Sparsity on $S_n$

`PaperLib.RepresentationTheory.Symmetric.SubgroupFourierSparsity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/SubgroupFourierSparsity.lean) · 38 public theorems · 7 definitions · 1,335 lines

This module establishes the subgroup trivial-projector diagonalization, active-partition classification, Frobenius dimension accounting, and operator-valued Fourier column and block sparsity for the two-last point-stabilizer subgroup $S_{n-2} \le S_n$ (`Equiv.Perm.finTwoLastStabilizer n`) acting in the complex Young orthogonal unitary realization `Nat.Partition.spechtUnitaryRep` and its real counterpart `TauCeti.spechtOrthogonalRep`.

**Main declarations**

- `TauCeti.StandardYoungTableau.IsTwoLastTrivial`, `TauCeti.StandardYoungTableau.isTwoLastTrivial_def`, `TauCeti.StandardYoungTableau.isTwoLastTrivial_iff`, `TauCeti.StandardYoungTableau.instDecidablePredIsTwoLastTrivial`: predicate characterizing standard Young tableaux of shape $\lambda \vdash n$ whose entries $< n - 2$ all lie in row $0$.
- `Nat.Partition.subgroupTrivialProjector_spechtUnitaryRep_basisFun`, `Nat.Partition.toMatrix_subgroupTrivialProjector_spechtUnitaryRep`, `Nat.Partition.twoLastAvg_spechtUnitaryRep_basisFun`, `Nat.Partition.twoLastAvg_spechtOrthogonalRep_basisFun`: diagonal action of the subgroup trivial projector $\tau_{S_{n-2}}(\rho_\lambda)$ in the Young orthogonal basis.
- `Nat.Partition.twoLastActiveSet`, `Nat.Partition.card_twoLastActiveSet`, `Nat.Partition.nonempty_twoLastTrivial_iff_mem_twoLastActiveSet`, `Nat.Partition.card_twoLastTrivial_indiscrete`, `Nat.Partition.card_twoLastTrivial_hookPartition_one`, `Nat.Partition.card_twoLastTrivial_schreyerPartition_two`, `Nat.Partition.card_twoLastTrivial_hookPartition_two`, `Nat.Partition.card_twoLastTrivial_of_not_mem`, `Nat.Partition.sum_card_twoLastTrivial`, `Nat.Partition.sum_sq_card_twoLastTrivial`, `Nat.Partition.card_twoLastTrivial_four_benchmark`: classification of $\Lambda_n = \{(n), (n - 1, 1), (n - 2, 2), (n - 2, 1, 1)\}$ for $n \ge 4$, multiplicities $(1, 2, 1, 1)$ summing to $5$, square sum $7$, and $n = 4$ benchmark counts.
- `Nat.Partition.finrank_spechtUnitaryRep_eq_finrank_spechtModule`, `Nat.Partition.frobenius_twoLastActive_dim_identity`, `Nat.Partition.sum_finrank_spechtUnitaryRep_mul_card_twoLastTrivial`, `Nat.Partition.sum_finrank_spechtUnitaryRep_mul_card_twoLastTrivial_eq_card_quotient`: unitary Specht dimensions on $\Lambda_n$ and the Frobenius homogeneous-space dimension identity.
- In `Nat.Partition`, `normalizedFourierTransform_spechtUnitaryRep_apply_eq_zero_of_not_isTwoLastTrivial`, `toMatrix_normalizedFourierTransform_spechtUnitaryRep_eq_zero_of_not_isTwoLastTrivial`, `normalizedFourierTransform_spechtUnitaryRep_eq_zero_of_not_mem_twoLastActiveSet`, `spechtUnitaryRep_fourier_apply_basisFun_eq_zero_of_not_isTwoLastTrivial`, `toMatrix_fourierTransform_spechtUnitaryRep_eq_zero_of_not_isTwoLastTrivial`, and `spechtUnitaryRep_fourier_eq_zero_of_not_mem_twoLastActiveSet`: column and irreducible-block vanishing of normalized and unnormalized operator-valued Fourier transforms.

**Sources**: [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*


### Tensor Products of Specht Modules with $S^{(d - 1, 1)}$ and $S^{(d - 2, 2)}$

`PaperLib.RepresentationTheory.Symmetric.TensorStandard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TensorStandard.lean) · 40 public theorems · 6 definitions · 1,407 lines

Flags: 2 formalization caveats

This module develops hook and Schreyer (near-hook) partition families together with exact Specht module dimensions and Kronecker multiplicity formulas for tensoring rational Specht modules with the standard representation $S^{(d - 1, 1)}$ and the two-row representation $S^{(d - 2, 2)}$ over $S_d = \mathrm{Equiv.Perm}(\mathrm{Fin}\, d)$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Nat.Partition.hookPartition`: the hook partition $(d - i, 1^i)$ of $d$ (`i < d`).
- `PaperLib.Nat.Partition.schreyerPartition`: the Schreyer (near-hook) partition $(d - k, 2, 1^{k - 2})$ of $d$ (`2 ≤ k`, `k + 2 ≤ d`), specializing to `(d)` at `k = 0`, `(d - 1, 1)` at `k = 1`, and `(1^d)` outside the range.
- `PaperLib.RepresentationTheory.Symmetric.oneBoxMoveCount`, `PaperLib.RepresentationTheory.Symmetric.twoBoxSeqCount`, `PaperLib.RepresentationTheory.Symmetric.twoBoxSameOrientCount`, `PaperLib.RepresentationTheory.Symmetric.twoBoxOppOrientCount`: one-box and two-box Young diagram move counts.

**Main results**

- `PaperLib.RepresentationTheory.Symmetric.finrank_spechtModule_hookPartition`: $\dim_{\mathbb{Q}} S^{(d - i, 1^i)} = \binom{d - 1}{i}$ for $i < d$.
- `PaperLib.RepresentationTheory.Symmetric.finrank_spechtModule_schreyerPartition`: $\dim_{\mathbb{Q}} S^{(d - k, 2, 1^{k - 2})} = \frac{d (d - k - 1)}{k} \binom{d - 2}{k - 2}$ for $2 \le k$ and $k + 2 \le d$.
- `PaperLib.RepresentationTheory.Symmetric.spechtKroneckerCoeff_hookPartition_one`, `PaperLib.RepresentationTheory.Symmetric.spechtKroneckerCoeff_hookPartition_one_cases`: Kronecker multiplicity formula for tensoring $S^\lambda$ with the standard representation $S^{(d - 1, 1)}$ via one-box moves.
- `PaperLib.RepresentationTheory.Symmetric.two_mul_spechtKroneckerCoeff_schreyerPartition_two`, `PaperLib.RepresentationTheory.Symmetric.spechtKroneckerCoeff_schreyerPartition_two`: Kronecker multiplicity formula for tensoring $S^\lambda$ with $S^{(d - 2, 2)}$ via two-box moves, together with explicit specializations to hook and Schreyer partitions.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Murnaghan 1938](https://doi.org/10.2307/2371610), *The Analysis of the Kronecker Product of Irreducible Representations of the Symmetric Group*; [Schreyer 1991](https://doi.org/10.1515/crll.1991.421.83), *A standard basis approach to syzygies of canonical curves*


### Two-Last Point Stabilizer, Double Cosets, and Contiguous-Cycle Coset Transversals in $S_n$

`PaperLib.RepresentationTheory.Symmetric.TwoLastStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoLastStabilizer.lean) · 54 public theorems · 14 definitions · 865 lines

This module develops the subgroup, left-coset, double-coset, and contiguous-cycle transversal combinatorics of the two-last point-stabilizer subgroup $S_{n-2} \le S_n$ (`Equiv.Perm.finTwoLastStabilizer n`):

1. **Two-last stabilizer subgroup and iterated embedding**: `Equiv.Perm.finTwoLastStabilizer n` fixing the last two indices of `Fin n`, the canonical monoid embedding `Equiv.Perm.finCastSuccTwoHom` compatible with iterating `Equiv.Perm.finCastSuccHom` twice (`Equiv.Perm.finCastSuccTwoHom_eq_comp_finCastSuccHom`), the group isomorphism `Equiv.Perm.finCastSuccTwoEquiv`, and the subgroup order formula $(n - 2)!$.
2. **Left cosets and ordered distinct pairs**: the explicit bijection `Equiv.Perm.leftCosetEquivDistinctPair` from $S_n / S_{n-2}$ onto ordered pairs of distinct points in `Fin n`, inverse coset evaluation (`Equiv.Perm.leftCosetEquivDistinctPair_symm_apply_pair`), quotient cardinality $n(n - 1)$, and subgroup index.
3. **Seven double-coset representatives**: `Equiv.Perm.doubleCosetRep` for $n \ge 4$, pointwise evaluation on the four trailing coordinates, and the unique double-coset decomposition `Equiv.Perm.exists_unique_doubleCosetRep` of $S_n$ modulo $S_{n-2}$.
4. **Contiguous-cycle Horner coset transversals**: the top-down adjacent-transposition recursion `Equiv.Perm.lastCycleTransversal` realizing the contiguous cycles moving `Fin.last m` to `a`, its single-step coset and product decompositions (`Equiv.Perm.lastCycleCosetEquiv`, `Equiv.Perm.lastCycleMulEquiv`), and the two-step coset transversal `Equiv.Perm.twoStepCosetRep` with canonical bijections `Equiv.Perm.twoStepCosetEquiv` and `Equiv.Perm.twoStepMulEquiv` on $S_{m+2}$.

**Main declarations**

- `Equiv.Perm.finTwoLastStabilizer`, `Equiv.Perm.finCastSuccTwoHom`, `Equiv.Perm.finCastSuccTwoHom_eq_comp_finCastSuccHom`, `Equiv.Perm.finCastSuccTwoEquiv`, `Equiv.Perm.card_finTwoLastStabilizer`: two-last point-stabilizer subgroup and $S_{n-2}$ isomorphism.
- `Equiv.Perm.leftCosetEquivDistinctPair`, `Equiv.Perm.leftCosetEquivDistinctPair_symm_apply_pair`, `Equiv.Perm.card_quotient_finTwoLastStabilizer`, `Equiv.Perm.index_finTwoLastStabilizer`: left-coset enumeration by ordered distinct pairs.
- `Equiv.Perm.doubleCosetRep`, `Equiv.Perm.doubleCosetRep_six_apply_sub_three`, `Equiv.Perm.exists_unique_doubleCosetRep`: canonical seven-element double-coset transversal for $n \ge 4$.
- `Equiv.Perm.lastCycleTransversal`, `Equiv.Perm.lastCycleCosetEquiv`, `Equiv.Perm.lastCycleMulEquiv`, `Equiv.Perm.twoStepCosetRep`, `Equiv.Perm.twoStepCosetEquiv`, `Equiv.Perm.twoStepMulEquiv`: top-down adjacent-transposition cycle transversals and two-step coset factorizations.

**Sources**: [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*


### Two-Row Young Permutation Modules and Subset Actions

`PaperLib.RepresentationTheory.Symmetric.TwoRowPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowPermutation.lean) · 25 public theorems · 8 definitions · 657 lines

This module identifies the tabloid basis and permutation representation of any two-row Young permutation module $M^{(n - r, r)}$ ($2r \le n$) with the permutation action of $S_n$ on $r$-element subsets of $\{0, \dots, n - 1\}$, and specializes Young's rule to two-row partitions:

1. **Tabloid bijection with $r$-element subsets**: Writing $A_{n,r} := \{x \in \mathrm{Fin}\,n \mid n - r \le x\}$, the Young subgroup of $(n - r, r)$ equals $\mathrm{Stab}_{S_n}(A_{n,r})$. Since $S_n$ acts transitively on `Set.powersetCard (Fin n) r`, this yields an $S_n$-equivariant bijection $S_n / Y_{(n-r, r)} \simeq \binom{\mathrm{Fin}\,n}{r}$ and hence an isomorphism $M^{(n - r, r)} \cong R\bigl[\binom{\mathrm{Fin}\,n}{r}\bigr]$ over every commutative ring $R$.
2. **Characteristic polynomials and characters**: Over any commutative ring $R$, the characteristic polynomial of $\sigma \in S_n$ on $M^{(n - r, r)}$ equals that of $\sigma$ acting on `Set.powersetCard (Fin n) r`. When $r = 1$ ($n \ge 2$), $M^{(n - 1, 1)} \cong R[\mathrm{Fin}\,n]$, so its characteristic polynomial equals $\prod_{d \in \mathrm{cyc}(\sigma)} (X^d - 1)$.
3. **Two-row Young's rule and step-down splitting**: Using the closed formula $K_{\lambda, (n - r, r)} = \mathbf{1}_{\lambda = (n - j, j),\, j \le r}$, over any field $k$ the character of $M^{(n - r, r)}$ equals $\sum_{j = 0}^r \chi^{(n - j, j)}$. Over $\mathbb{Q}$ and $\mathbb{C}$ this upgrades to $M^{(n - r, r)} \cong \bigoplus_{j = 0}^r S^{(n - j, j)}$, and for every $r \ge 0$ with $2(r + 1) \le n$ (in particular $r = 1$, $n \ge 4$) to $$M^{(n - r - 1, r + 1)} \cong S^{(n - r - 1, r + 1)} \oplus M^{(n - r, r)}$$ with the corresponding characteristic polynomial factorization $\chi_{M^{(n - r - 1, r + 1)}}(\sigma; X) = \chi_{S^{(n - r - 1, r + 1)}}(\sigma; X) \cdot \chi_{M^{(n - r, r)}}(\sigma; X)$.
4. **Concrete checks**: Explicit dimension and decomposition examples for $S_5$.

**Main declarations**

- `Nat.Partition.twoRowSubset`, `Nat.Partition.mem_twoRowSubset_iff`, `Nat.Partition.val_twoRowSubset`: canonical $r$-element subset stabilized by the Young subgroup of $(n - r, r)$.
- `Nat.Partition.youngSubgroup_twoRow_eq_stabilizer`, `Nat.Partition.twoRowTabloidEquiv`, `Nat.Partition.twoRowTabloidEquiv_mk`, `Nat.Partition.twoRowTabloidEquiv_smul`, `Nat.Partition.twoRowTabloidEquiv_symm_smul`, `Nat.Partition.youngSubgroup_twoRow_index`: $S_n$-equivariant bijection between two-row tabloids and `Set.powersetCard (Fin n) r`.
- `Rep.permutationModuleTwoRowIso`, `Rep.permutationModuleTwoRowIso_hom_hom_single`, `Rep.permutationModuleTwoRowIso_inv_hom_single`, `Rep.finrank_permutationModule_twoRow`, `Rep.permutationModuleTwoRowOneIso`: ring-general permutation module isomorphisms onto subset and point actions.
- `Representation.char_permutationModule_twoRow`, `Representation.char_permutationModule_twoRow_eq_sum_spechtChar`, `Representation.charpoly_permutationModule_twoRow`, `Representation.charpoly_permutationModule_twoRow_one`: two-row characters and characteristic polynomials.
- `FDRep.charpoly_biprod`, `FDRep.finBiprod`, `FDRep.char_finBiprod`, `FDRep.nonempty_iso_permutationModuleFDRep_twoRow_two`, `FDRep.nonempty_iso_permutationModuleFDRep_twoRow_two_ℂ`, `FDRep.nonempty_iso_permutationModuleFDRep_twoRow_one_ℂ`, `FDRep.nonempty_iso_permutationModuleFDRep_twoRow_sum`, `FDRep.nonempty_iso_permutationModuleFDRep_twoRow_sum_ℂ`, `FDRep.charpoly_permutationModuleFDRep_twoRow_two`, `FDRep.charpoly_permutationModuleFDRep_twoRow_two_ℂ`: bundled two-row Young decompositions and characteristic polynomial factorizations over $\mathbb{Q}$ and $\mathbb{C}$.
- `Rep.finrank_permutationModule_twoRow_five_two`, `FDRep.nonempty_iso_permutationModuleFDRep_five_two_ℂ`: non-vacuity and sharpness witnesses.

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*


### Two-Row Young Permutation Modules, Tabloid-to-Subset Bijection, and Specht Filtrations

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/Basic.lean) · 41 public theorems · 9 definitions · 1,140 lines

This module develops the characteristic-free foundations of two-row Young permutation modules `M^{(m - i, i)}` and their descending Specht filtrations `S^{(μ, j)}` over an arbitrary commutative ring `R`:

1. **Two-row partition geometry and tabloid-to-subset bijection**: Row and column length identities for `YoungDiagram.ofPartition (Nat.Partition.twoRow m i h)`, the canonical `i`-subset `SymmetricGroup.lastFinset m i h`, the permutation action `SymmetricGroup.instMulActionPermCardFinset`, the `Equiv.Perm (Fin m)`-equivariant bijection `SymmetricGroup.twoRowTabloidEquivFinset m i h` between `(m - i, i)`-tabloids and `i`-element subsets of `Fin m`, and the induced representation equivalences `SymmetricGroup.twoRowPermutationModuleEquiv` and `SymmetricGroup.permutationModuleShapePartitionEquiv`.
2. **Prefix column stabilizers, `j`-polytabloids, and the Specht filtration**: For any Young diagram `μ` and `j : ℕ`, the prefix column stabilizer `TauCeti.YoungTableau.prefixColSubgroup t j`, the signed antisymmetrizer `TauCeti.YoungTableau.prefixColAntisymmetrizer R t j`, the `j`-polytabloid `TauCeti.YoungTableau.prefixPolytabloid R t j`, the explicit product factorization `TauCeti.YoungTableau.prefixColAntisymmetrizer_eq_prod_of_twoRow` for two-row diagrams, and the descending subrepresentation filtration `SymmetricGroup.spechtFiltration R μ j`.

**Main declarations**

- `Nat.Partition.twoRow_parts_of_pos`, `YoungDiagram.rowLen_ofPartition_twoRow_of_two_le`, `YoungDiagram.colLen_ofPartition_twoRow`, `YoungDiagram.card_ofPartition_twoRow`: geometry of two-row Young diagrams.
- `SymmetricGroup.lastFinset`, `SymmetricGroup.instMulActionPermCardFinset`, `SymmetricGroup.twoRowTabloidEquivFinset`, `SymmetricGroup.twoRowPermutationModuleEquiv`, `SymmetricGroup.permutationModuleShapePartitionEquiv`, `SymmetricGroup.finrank_permutationModule_twoRow`: equivariant identification of `(m - i, i)`-tabloids with `i`-subsets of `Fin m`.
- `TauCeti.YoungTableau.prefixColSubgroup`, `TauCeti.YoungTableau.prefixColAntisymmetrizer`, `TauCeti.YoungTableau.prefixPolytabloid`, `TauCeti.YoungTableau.prefixColAntisymmetrizer_succ_of_twoRow`, `TauCeti.YoungTableau.prefixColAntisymmetrizer_eq_prod_of_twoRow`, `SymmetricGroup.spechtFiltration`: prefix column stabilizers, `j`-polytabloids, and the descending Specht filtration.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Composition Factors of Two-Row Specht Modules for `i ≤ 2`

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.CompositionFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/CompositionFactors.lean) · 14 public theorems · 5 definitions · 1,077 lines

This module explicitly determines the radical `R^{(m - 2, 2)}` of the two-row Specht module `S^{(m - 2, 2)}` over an arbitrary field `F` (both `char F ≠ 2` and `char F = 2`), building on the orthogonal-complement and inclusion-composition results of `OrthogonalTwo`, and proves James's Theorem 24.15 on the Jordan–Hölder composition multiplicities of two-row Specht modules `S^{(m - i, i)}` for `i ≤ 2` in all characteristics under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`twoRowSpechtRadical_two_eq_bot_of_two_ne_zero`, `twoRowSpechtRadical_two_equiv_simpleHead_zero_of_two_ne_zero`, `twoRowSpechtRadical_two_equiv_simpleHead_one_of_two_ne_zero`, `twoRowSpechtRadical_two_equiv_simpleHead_one_of_charTwo_mod4_eq_zero`, `twoRowSpechtRadical_two_equiv_allOnes_of_charTwo_mod4_eq_one`, `twoRowSpechtRadical_two_equiv_quot_allOnes_of_charTwo_mod4_eq_two`, `twoRowSpechtRadical_two_eq_bot_of_charTwo_mod4_eq_three`, `james_thm_24_15_part1`, `james_thm_24_15_part2`, `james_thm_24_15_part3`, `james_thm_24_15_part4`, `james_thm_24_15_part5`, `jordanHolderMultiplicity_specht_two_zero_of_charZero`, `spechtSubrep_two_isIrreducible_of_charZero`

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### James's Submodule Theorem, Simple Heads, and Two-Row Composition Multiplicities

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.JamesSubmodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/JamesSubmodule.lean) · 27 public theorems · 7 definitions · 1,341 lines

This module develops the characteristic-free form of James's submodule theorem, constructs the unique simple heads `D^{(m - i, i)}` of two-row Specht modules for `2 * i < m` over an arbitrary field `F`, and establishes their pairwise non-isomorphism and fundamental Jordan–Hölder multiplicities:

1. **Characteristic-free James's submodule theorem**: Over any commutative ring `R`, the column antisymmetrizer `b_t` is self-adjoint for the tabloid form and satisfies `b_t · v = ⟨v, e_t⟩ • e_t` for every `v ∈ M^μ`. Over any field `F`, every `F[S_n]`-subrepresentation `U ≤ M^μ` satisfies `S^μ ≤ U` or `U ≤ (S^μ)^⊥`, and similarly for the transported two-row Specht subrepresentation `S^{(m - i, i)} ≤ M^{(m - i, i)}`.
2. **Non-vanishing of the tabloid form for `2 * i < m`**: For every commutative ring `R` and `2 * i < m`, there exist `(m - i, i)`-tableaux `t, t'` with `⟨e_t, e_{t'}⟩ = 1`.
3. **Radical `R^{(m - i, i)}` and simple head `D^{(m - i, i)}`**: For any field `F` and `2 * i < m`, `twoRowSpechtRadical F hi := S^{(m - i, i)} ∩ (S^{(m - i, i)})^⊥` is the unique maximal proper subrepresentation of `S^{(m - i, i)}`, so its quotient `twoRowSimpleHead F hi := S^{(m - i, i)} / R^{(m - i, i)}` is irreducible (`IsSimpleModule`). At `i = 0`, `R^{(m)} = ⊥` and `D^{(m)} ≃ S^{(m)} ≃ ⟨𝟏⟩`.
4. **Pairwise non-isomorphism and Jordan–Hölder multiplicities**: For `i < j` with `2 * j ≤ m`, the column antisymmetrizer of any `(m - j, j)`-tableau annihilates `M^{(m - i, i)}`, yielding `D^{(m - i, i)} ≇ D^{(m - j, j)}`, `[R^{(m - i, i)} : D^{(m - i, i)}] = 0`, `[S^{(m - i, i)} : D^{(m - i, i)}] = 1`, `[S^{(m - i, i)} : D^{(m - j, j)}] = 0`, and James's multiplicity formula `[S^{(m - 1, 1)} : D^{(m)}] = if (m : F) = 0 then 1 else 0` for `m > 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_asAlgebraHom_columnAntisymmetrizer_single_eq_smul_polytabloid`, `exists_asAlgebraHom_columnAntisymmetrizer_eq_smul_polytabloid`, `tabloidForm_asAlgebraHom_columnAntisymmetrizer`, `asAlgebraHom_columnAntisymmetrizer_eq_tabloidForm_smul_polytabloid`, `spechtSubrepresentation_le_or_le_orthogonal`, `tabloidForm_permutationModuleShapePartitionEquiv`, `twoRowSpechtSubrep_toSubmodule_eq_map`, `twoRowSpechtSubrep_le_or_le_orthogonal`, `exists_tabloidForm_polytabloid_eq_one`, `twoRowSpechtRadical`, `twoRowSpechtRadical_toSubmodule`, `mem_twoRowSpechtRadical_iff`, `twoRowSpechtRadical_ne_top`, `le_twoRowSpechtRadical_of_lt_top`, `isCoatom_twoRowSpechtRadical`, `twoRowSimpleHead`, `twoRowSimpleHead_def`, `twoRowSimpleHead_apply_mk`, `twoRowSimpleHead_isIrreducible`, `twoRowSpechtRadical_zero_eq_bot`, `twoRowSimpleHeadZeroEquivSpecht`, `twoRowSimpleHeadZeroEquivAllOnesSubrep`, `twoRowColumnAntisymmetrizer`, `twoRowColumnAntisymmetrizer_def`, `asAlgebraHom_columnAntisymmetrizer_eq_zero_of_lt`, `twoRowSimpleHead_not_equiv_of_lt`, `jordanHolderMultiplicity_twoRowSpechtRadical_self`, `jordanHolderMultiplicity_twoRowSpecht_self`, `jordanHolderMultiplicity_twoRowSpecht_eq_zero_of_lt`, `twoRowSpechtRadical_one_eq_bot`, `twoRowSpechtRadical_one_eq_allOnes`, `jordanHolderMultiplicity_specht_one_zero`

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Orthogonal Complement of `S^{(m - 2, 2)}` and Two-Row Inclusion Compositions

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.OrthogonalTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/OrthogonalTwo.lean) · 17 public theorems · 3 definitions · 747 lines

This module establishes the adjointness of the downward and upward inclusion maps between two-row Young permutation modules with respect to the tabloid bilinear form, explicitly determines the orthogonal complement `(S^{(m - 2, 2)})^⊥` and the kernel characterization of `S^{(m - 2, 2)}` over an arbitrary field `F` (both `(2 : F) ≠ 0` and `(2 : F) = 0`), and proves explicit composition formulas for `ψ_{2, 1} ∘ ψ^↑_{1, 2}` and `ψ_{2, 0} ∘ ψ^↑_{1, 2}` over any commutative ring under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`tabloidForm_twoRowPermutationModuleEquiv`, `tabloidForm_twoRowInclusionHom_eq_twoRowUpInclusionHom`, `twoRowUpInclusionHom_mem_orthogonal_specht`, `allOnesPermVec_mem_orthogonal_specht_two`, `finrank_orthogonal_twoRowSpechtSubrep`, `twoRowUpInclusionHom_one_two_injective_of_two_ne_zero`, `orthogonal_twoRowSpechtSubrep_two_eq_range_of_two_ne_zero`, `twoRowSpechtSubrep_two_eq_ker_inclusion_of_two_ne_zero`, `ker_twoRowUpInclusionHom_one_two_eq_allOnes_of_charTwo`, `allOnesPermVec_not_mem_range_twoRowUpInclusionHom_of_charTwo`, `orthogonal_twoRowSpechtSubrep_two_eq_sup_of_charTwo`, `twoRowSpechtSubrep_two_eq_ker_inf_ker_of_charTwo`, `twoRowInclusionHom_one_zero_eq_tabloidForm_smul`, `tabloidForm_allOnes_allOnes_one`, `mem_twoRowSpechtSubrep_one_iff_tabloidForm_eq_zero`, `twoRowInclusionHom_two_one_comp_upInclusion`, `twoRowInclusionHom_two_zero_comp_upInclusion`

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Submodule Structure of `M^{(m-1, 1)}`

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.SimpleHead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/SimpleHead.lean) · 18 public theorems · 4 definitions · 803 lines

This module develops the all-ones invariant subrepresentation `⟨𝟏⟩` in two-row Young permutation modules `M^{(m-k, k)}` and establishes the complete modular submodule classification of `M^{(m-1, 1)}` over an arbitrary field `F` (`[James, Chapter 5, Example 1]`).

**Main declarations**

- `SymmetricGroup.allOnesSubsetVec`, `SymmetricGroup.allOnesPermVec`, `SymmetricGroup.allOnesSubrep`: the `S_m`-invariant all-ones vector `𝟏` in `M^{(m-k, k)}` and the `1`-dimensional trivial subrepresentation `⟨𝟏⟩` it spans.
- `SymmetricGroup.finrank_allOnesSubrep`, `SymmetricGroup.allOnesSubrep_isIrreducible`, `SymmetricGroup.allOnesPermVec_mem_spechtSubrep_one_iff`, `SymmetricGroup.twoRowUpInclusionHom_one_two_allOnesPermVec`: dimension, irreducibility, membership of `𝟏` in `S^{(m-1, 1)}` iff `(m : F) = 0`, and `ψ^↑_{1, 2}(𝟏) = 2 • 𝟏`.
- `SymmetricGroup.subrep_le_allOnesSubrep_or_spechtSubrep_le`, `SymmetricGroup.spechtSubrep_one_isIrreducible_of_cast_ne_zero`, `SymmetricGroup.isCompl_allOnesSubrep_spechtSubrep_of_cast_ne_zero`, `SymmetricGroup.subrep_one_classification_of_cast_eq_zero`, `SymmetricGroup.finrank_and_isIrreducible_simpleHead_one_of_cast_eq_zero`: complete classification of `F[S_m]`-subrepresentations of `M^{(m-1, 1)}` for `m ≥ 3`: `M^{(m-1, 1)} = ⟨𝟏⟩ ⊕ S^{(m-1, 1)}` with `S^{(m-1, 1)}` irreducible when `(m : F) ≠ 0`, and uniseriality `⊥ < ⟨𝟏⟩ < S^{(m-1, 1)} < ⊤` with `S^{(m-1, 1)} / ⟨𝟏⟩` irreducible when `(m : F) = 0`.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Mortimer 1980](https://doi.org/10.1112/plms/s3-41.1.1), *The Modular Permutation Representations of the Known Doubly Transitive Groups*


### Inclusion Maps and Exact Specht Series for Two-Row Permutation Modules

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.SpechtSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/SpechtSeries.lean) · 16 public theorems · 10 definitions · 1,460 lines

This module develops the downward and upward subset inclusion maps `ψ_{k, j}` and `ψ^↑_{j, k}` between two-row Young permutation modules `M^{(m - k, k)}` and `M^{(m - j, j)}`, their exact evaluations on `j`-polytabloids via tableau truncation, the exact dimensions of the Specht filtration `S^{(m - k, j)(m - k, k)}`, and the resulting Specht series isomorphism over any field: `S^{(m - k, j)(m - k, k)} / S^{(m - k, j + 1)(m - k, k)} ≃ S^{(m - j, j)}`.

**Main declarations**

- `SymmetricGroup.twoRowInclusionHom`, `SymmetricGroup.twoRowInclusionHom_single`, `SymmetricGroup.twoRowUpInclusionHom`, `SymmetricGroup.twoRowUpInclusionHom_single`: downward and upward `Equiv.Perm (Fin m)`-intertwining inclusion maps.
- `TauCeti.YoungTableau.twoRowTruncate`, `TauCeti.YoungTableau.twoRowTruncate_apply_row_one`, `TauCeti.YoungTableau.twoRowTruncate_apply_row_zero_lt`, `TauCeti.YoungTableau.rowIndex_twoRowTruncate_eq_one_iff`, `TauCeti.YoungTableau.twoRowTruncate_surjective`: two-row tableau truncation moving row-1 entries in columns `j, ..., k - 1` to the end of row 0.
- `SymmetricGroup.twoRowInclusionHom_prefixPolytabloid`, `SymmetricGroup.twoRowInclusionHom_prefixPolytabloid_succ_eq_zero`: evaluation of `ψ_{k, j}` on `j`-polytabloids and vanishing on `(j + 1)`-polytabloids.
- `SymmetricGroup.twoRowSpechtFiltration`, `SymmetricGroup.twoRowSpechtSubrep`, `SymmetricGroup.twoRowSpechtFiltration_zero`, `SymmetricGroup.twoRowSpechtFiltration_antitone`, `SymmetricGroup.finrank_twoRowSpechtSubrep`, `SymmetricGroup.map_spechtFiltration_twoRowInclusionHom`, `SymmetricGroup.twoRowSpechtFiltration_succ_le_ker`, `SymmetricGroup.finrank_twoRowSpechtFiltration`, `SymmetricGroup.ker_twoRowInclusionHom_inf_spechtFiltration`, `SymmetricGroup.spechtFiltrationQuotientEquivSpecht`: transported Specht filtration in `M^{(m - k, k)}`, dimension formulas, and exact Specht series.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Peel 1975](https://doi.org/10.1016/0021-8693(75)90158-1), *Specht modules and symmetric groups*


### Characteristic-Free Two-Row Standard Basis and Hook-Length Dimension Formula

`PaperLib.RepresentationTheory.Symmetric.TwoRowSpecht.StandardBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/TwoRowSpecht/StandardBasis.lean) · 8 public theorems · 7 definitions · 757 lines

This module develops the characteristic-free standard basis theorem and hook-length dimension formula for two-row Specht modules `S^{(m - j, j)}` over arbitrary commutative rings `R` and arbitrary fields `F`:

1. **Standard tableau count for two-row shapes**: `SymmetricGroup.standardCount_ofPartition_twoRow` proves `f^{(m-j, j)} = m.choose j - (if j = 0 then 0 else m.choose (j - 1))` directly from the Frobenius determinant formula.
2. **Characteristic-free linear independence of standard polytabloids**: `SymmetricGroup.linearIndependent_polytabloid_commRing` extends `TauCeti.linearIndependent_polytabloid` from `ℚ` to any commutative ring `R` via tabloid dominance triangularity.
3. **Division-free two-row Garnir straightening and standard basis**: `TauCeti.YoungTableau.polytabloid_eq_add_swap_of_twoRow` and `TauCeti.YoungTableau.polytabloid_mem_span_polytabloid_standard_twoRow` straighten every two-row polytabloid into an `R`-linear combination of standard polytabloids over any commutative ring `R`, yielding the basis `SymmetricGroup.twoRowStandardPolytabloidBasis` and the field-independent dimension formula `SymmetricGroup.finrank_spechtModule_twoRow`.

**Main declarations**

- `SymmetricGroup.standardCount_ofPartition_twoRow`: exact formula for `standardCount` of `(m - j, j)`.
- `SymmetricGroup.linearIndependent_polytabloid_commRing`: linear independence of standard polytabloids over any commutative ring `R`.
- `TauCeti.YoungTableau.polytabloid_eq_add_swap_of_twoRow`, `TauCeti.YoungTableau.polytabloid_mem_span_polytabloid_standard_twoRow`, `SymmetricGroup.spechtSubrepresentation_eq_span_standard_twoRow`: division-free two-row Garnir relation and standard-polytabloid spanning.
- `SymmetricGroup.twoRowStandardPolytabloidBasis`, `SymmetricGroup.coe_twoRowStandardPolytabloidBasis`, `SymmetricGroup.finrank_spechtSubrepresentation_twoRow`, `SymmetricGroup.finrank_spechtModule_twoRow`: characteristic-free standard basis and hook-length dimension formula.

**Sources**: [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*


### Complex Unitary Specht Realizations, Branch Invariance, and Young Sparsity

`PaperLib.RepresentationTheory.Symmetric.UnitarySpecht` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/UnitarySpecht.lean) · 22 public theorems · 3 definitions · 883 lines

This module constructs the canonical complex Young orthogonal unitary realization `Nat.Partition.spechtUnitaryRep` of $S_n$ on `EuclideanSpace ℂ (StandardYoungTableau (YoungDiagram.ofPartition lam))` by complexifying `TauCeti.spechtOrthogonalRep`. It establishes unitarity, adjoint inversion, equivalence with `TauCeti.spechtModuleℂ`, irreducibility, pairwise inequivalence, and completeness over $S_n$, diagonal self-adjoint action and joint spectral simplicity of Jucys–Murphy elements, $S_{n-1}$-branch block-diagonality across distinct last-entry corners, Young's axial-distance diagonal formula, and Young's sharp $2$-sparse column bound for adjacent transpositions.

**Main declarations**

- `Nat.Partition.spechtUnitaryRep`, `Nat.Partition.spechtUnitaryRep_def`, `Nat.Partition.toMatrix_spechtUnitaryRep`, `Nat.Partition.spechtUnitaryRep_basisFun`: complex Young orthogonal unitary realization of $S_n$ and its matrix/basis action.
- `Nat.Partition.spechtUnitaryRep_isUnitary`, `Nat.Partition.inner_spechtUnitaryRep_left`, `Nat.Partition.adjoint_spechtUnitaryRep`, `Nat.Partition.spechtUnitaryRep_inv_eq_adjoint`: unitarity and Hilbert-space adjoint inversion $\rho_\lambda(g)^* = \rho_\lambda(g^{-1})$.
- `Nat.Partition.nonempty_equiv_spechtUnitaryRep`, `Nat.Partition.character_spechtUnitaryRep`, `Nat.Partition.instIsIrreducibleSpechtUnitaryRep`, `Nat.Partition.isEmpty_equiv_spechtUnitaryRep_of_ne`, `Nat.Partition.pairwise_isEmpty_equiv_spechtUnitaryRep`, `Nat.Partition.existsUnique_equiv_spechtUnitaryRep_of_isIrreducible`, `Nat.Partition.exists_equiv_spechtUnitaryRep_of_isIrreducible`: Specht equivalence, character, irreducibility, pairwise inequivalence, and completeness over $S_n$.
- `Nat.Partition.spechtUnitaryRep_asAlgebraHom_jucysMurphy_basisFun`, `Nat.Partition.spechtUnitaryRep_asAlgebraHom_jucysMurphy_single`, `Nat.Partition.inner_spechtUnitaryRep_asAlgebraHom_jucysMurphy_left`, `Nat.Partition.eq_of_spechtUnitaryRep_jucysMurphy_eigenvalues_eq`: diagonalization, self-adjointness, and joint spectral simplicity of Jucys–Murphy elements.
- `Nat.Partition.spechtUnitaryRep_finCastSuccHom_inner_eq_zero_of_last_cell_ne`, `Nat.Partition.spechtUnitaryRep_swap_succ_diag_inner`, `Nat.Partition.card_support_spechtUnitaryRep_swap_succ_le_two`, `Nat.Partition.one_le_card_support_spechtUnitaryRep_swap_succ`, `Nat.Partition.card_support_spechtUnitaryRep_swap_succ_singletonSecondRow_one`: $S_{n-1}$-branch invariance, axial-distance diagonal, and sharp $2$-sparsity of swaps.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2010](https://doi.org/10.1017/cbo9781139192361), *Representation Theory of the Symmetric Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Okounkov & Vershik 1996](https://doi.org/10.1007/bf02433451), *A new approach to representation theory of symmetric groups*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*


### Weak-Composition Permutation Modules, Contingency Tables, and Frobenius Characteristics

`PaperLib.RepresentationTheory.Symmetric.WeakCompositionModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/WeakCompositionModule.lean) · 29 public theorems · 19 definitions · 1,202 lines

This module develops the combinatorial and representation-theoretic correspondence between weak compositions $\alpha = (\alpha_0, \dots, \alpha_{r-1}) \in \mathbb{N}^r$ summing to $n$, ordered set partitions of $[n]$ of type $\alpha$, Young permutation modules $M^{\lambda(\alpha)}$, contingency tables with prescribed row and column marginals, and products of complete homogeneous symmetric functions $h_\alpha = \prod_{i=0}^{r-1} h_{\alpha_i}$.

**Main declarations**

- `Combinatorics.OrderedSetPartitionOfType`: maps $B : \mathrm{Fin}\,n \to \mathrm{Fin}\,r$ whose fibers have cardinalities $\alpha_0, \dots, \alpha_{r-1}$, equipped with `Fintype`, `DecidableEq`, and the left `Equiv.Perm (Fin n)` action $(g \cdot B)(j) = B(g^{-1} j)$.
- `Combinatorics.nonempty_orderedSetPartitionOfType_iff`: nonemptiness criterion $\sum_i \alpha_i = n$.
- `Combinatorics.ContingencyTable`, `Combinatorics.contingencyCount`: $\mathbb{N}$-valued $r \times s$ matrices with row sums $\alpha$ and column sums $\beta$, and their finite count.
- `Combinatorics.partitionOfWeakComp`, `Combinatorics.hsymmWeakComp`, `Combinatorics.of_hsymmWeakComp`: the partition $\lambda(\alpha) \vdash n$ formed by the nonzero parts of $\alpha$, the homogeneous symmetric function $h_{\lambda(\alpha)} \in \Lambda_R^n$, and its graded product formula $\prod_{i=0}^{r-1} h_{\alpha_i}$ in $\Lambda_R$.
- `Combinatorics.orderedSetPartitionOfTypeEquivQuotient`: the $S_n$-equivariant bijection between ordered set partitions of type $\alpha$ and left cosets $S_n / S_{\lambda(\alpha)}$.
- `Representation.weakPermutationModule`, `Representation.weakPermutationModuleEquivPermutationModule`: the permutation representation $R[\mathrm{OSP}(\alpha)]$ of $S_n$ and its equivalence with `TauCeti.permutationModule` for $\lambda(\alpha)$.
- `Representation.finrank_intertwiningMap_weakPermutationModule`, `Representation.finrank_intertwiningMap_directSum_weakPermutationModule`: over every field $K$, $\dim_K \mathrm{Hom}_{K[S_n]}(M^\alpha, M^\beta)$ equals the contingency-table count, and likewise for finite direct sums of weak-composition modules.
- `Combinatorics.hallInner_hsymmWeakComp`: over any commutative ring $R$, the stable Hall inner product $\langle h_\alpha, h_\beta \rangle_n$ equals the contingency-table count.
- `Representation.stableFrobeniusCharacteristic_weakPermutationModule`: the stable Frobenius characteristic of $M^\alpha_{\mathbb{C}}$ equals $h_\alpha \in \Lambda_{\mathbb{C}}^n$.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; Stanley 2012, *Enumerative Combinatorics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Central Idempotents, Wedderburn Decomposition, and Young Symmetrizer Factorization

`PaperLib.RepresentationTheory.Symmetric.YoungIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/YoungIdempotent.lean) · 90 public theorems · 11 definitions · 1,450 lines

Flags: 1 formalization caveat

Central character elements, primitive central idempotents, minimal Specht left ideals, standard-tableau Wedderburn decomposition, subtableau Young-symmetrizer factorization, iterated branching orthogonality, and square-partition Specht degree bounds over characteristic-zero fields.

**Main declarations**

- `YoungDiagram.MemHook`, `Nat.Partition.MemHook`, `Nat.Partition.rectangle`, `Nat.Partition.square`, `YoungDiagram.hookLength_rectangle_le`, `YoungDiagram.not_memHook_iff_rectangle_le`.
- `TauCeti.YoungTableau.single_mul_youngSymmetrizerOver_mul_single_inv`, `TauCeti.YoungTableau.youngSymmetrizerOver_mul_eq_zero_of_rowMeetsColumnTwice`.
- `RepresentationTheory.Symmetric`: `centralCharElement`, `centralIdempotent`, `spechtIdealOver`, `isotypicIdeal`, `domCongrIdeal`, `centralIdempotent_mul_youngSymmetrizerOver`, `iSupIndep_spechtIdealOver`, `iSup_spechtIdealOver_eq_span_centralIdempotent`, `iSupIndep_isotypicIdeal`, `iSup_isotypicIdeal_eq_top`, `finrank_spechtIdealOver`, `exists_youngSymmetrizerOver_partition_eq_mul_mapDomain_mul`, `centralIdempotent_mul_mapDomain_centralIdempotent_eq_zero`, `centralCharElement_mul_mapDomain_centralCharElement_eq_zero`, `real_pow_lt_finrank_spechtModule_square`, `exists_pow_lt_finrank_spechtModule_square`.
- `TauCeti.StandardYoungTableau.RowIndexLt`, `TauCeti.StandardYoungTableau.youngSymmetrizerOver_mul_eq_zero_of_rowIndexLt`.
- `Equiv.Perm.embedOfEmbedding`, `Equiv.Perm.exists_conj_embedOfEmbedding`, `TauCeti.YoungTableau.exists_youngSymmetrizer_eq_mul_mapDomain_mul`.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*


### Young-Subgroup Invariants, Transposition Defects, and $3$-Cycle Characters

`PaperLib.RepresentationTheory.Symmetric.YoungInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Symmetric/YoungInvariants.lean) · 28 public theorems · 3 definitions · 1,375 lines

Flags: 1 formalization caveat

This module develops two foundational pillars in the representation theory of symmetric groups $S_d = \mathrm{Equiv.Perm}(\mathrm{Fin}\, d)$:

1. **Young-subgroup fixed vectors, Kostka unitriangularity, and block-swap counting**: Over any field $F$ with $(d! : F) \ne 0$, $(S_F^\lambda)^{S_\lambda}$ is one-dimensional (`TauCeti.finrank_invariants_spechtModule_youngSubgroup`, `TauCeti.finrank_invariants_spechtModule_youngSubgroup_of_ringChar`), and over $\mathbb{C}$ the space $\mathrm{Hom}_{\mathbb{C}[S_d]}(S_{\mathbb{C}}^\lambda, \mathrm{Ind}_{S_\nu}^{S_d} 1)$ has dimension $K_{\lambda\nu}$ (`TauCeti.finrank_hom_spechtModule_indFDRep_youngSubgroup_kostka`), equal to $1$ at $\nu = \lambda$ (`TauCeti.finrank_hom_spechtModule_indFDRep_youngSubgroup`, with polytabloid-model complex and rational forms `TauCeti.finrank_hom_spechtModule_complex_indFDRep_youngSubgroup` and `TauCeti.finrank_hom_spechtModule_rat_indFDRep_youngSubgroup`), together with Kostka dominance unitriangularity (`TauCeti.eq_of_sum_kostkaNumber_nsmul_eq`, `TauCeti.eq_of_sum_kostkaNumber_mul_eq`) and transposition counting in $S_\lambda$ and $S_d \setminus S_\lambda$ (`TauCeti.two_mul_sum_choose_two_parts_add_eq_sum_sq`, `TauCeti.card_isSwap_mem_youngSubgroup`, `TauCeti.card_filter_isSwap_mem_youngSubgroup`, `TauCeti.two_mul_card_isSwap_notMem_youngSubgroup_add_sum_sq`).
2. **Transposition defect $p(\lambda)$, Pieri decomposition of $\mathrm{Ind}_{S_{d-2} \times S_2}^{S_d} 1$, and $3$-cycle characters**: `TauCeti.spechtTranspositionDefect` measures the $(-1)$-eigenspace dimension of a transposition on $S_{\mathbb{C}}^\lambda$, satisfying $2 p(\lambda) = f^\lambda - \chi^\lambda(\sigma)$ (`TauCeti.two_mul_spechtTranspositionDefect_eq`), Frobenius's content identity (`TauCeti.choose_two_mul_two_mul_spechtTranspositionDefect`), conjugate complementarity for $d \ge 2$ (`TauCeti.spechtTranspositionDefect_conjugate_add`, with $d = 1$ sharpness witness `TauCeti.spechtTranspositionDefect_conjugate_add_one`), Young branching and removable-corner recursions for $d \ge 3$ (`TauCeti.spechtTranspositionDefect_eq_sum_lowerCovers`, `TauCeti.spechtTranspositionDefect_eq_sum_corners`, with $d = 2$ sharpness witness `TauCeti.spechtTranspositionDefect_ones_two_ne_sum`), closed evaluations on $(d)$, $(1^d)$, $(d - 1, 1)$, and $(d - 2, 2)$ (`TauCeti.spechtTranspositionDefect_indiscrete`, `TauCeti.spechtTranspositionDefect_ones`, `TauCeti.spechtTranspositionDefect_of_parts_pred_one`, `TauCeti.spechtTranspositionDefect_of_parts_two`), the dimension formula `TauCeti.two_mul_finrank_spechtModule_of_parts_two`, and the $3$-cycle character formula $2 \chi^{(d - 2, 2)}(\sigma) = (d - 4)(d - 5) - 2$ for $d \ge 4$ (`TauCeti.two_mul_spechtChar_threeCycle_of_parts_two`).

**Main declarations**

- `TauCeti.finrank_invariants_spechtModule_youngSubgroup`, `TauCeti.finrank_invariants_spechtModule_youngSubgroup_of_ringChar`, `TauCeti.finrank_hom_spechtModule_indFDRep_youngSubgroup_kostka`, `TauCeti.finrank_hom_spechtModule_indFDRep_youngSubgroup`, `TauCeti.finrank_hom_spechtModule_complex_indFDRep_youngSubgroup`, `TauCeti.finrank_hom_spechtModule_rat_indFDRep_youngSubgroup`.
- `TauCeti.eq_of_sum_kostkaNumber_nsmul_eq`, `TauCeti.eq_of_sum_kostkaNumber_mul_eq`, `TauCeti.two_mul_sum_choose_two_parts_add_eq_sum_sq`, `TauCeti.card_isSwap_mem_youngSubgroup`, `TauCeti.card_filter_isSwap_mem_youngSubgroup`, `TauCeti.two_mul_card_isSwap_notMem_youngSubgroup_add_sum_sq`.
- `TauCeti.spechtTranspositionDefect`, `TauCeti.spechtTranspositionDefect_def`, `TauCeti.spechtTranspositionDefect_of_lt_two`, `TauCeti.spechtTranspositionDefect_eq_finrank_eigenspace_of_isSwap`, `TauCeti.two_mul_spechtTranspositionDefect_eq`, `TauCeti.choose_two_mul_two_mul_spechtTranspositionDefect`.
- `TauCeti.spechtTranspositionDefect_conjugate_add`, `TauCeti.spechtTranspositionDefect_conjugate_add_one`, `TauCeti.spechtTranspositionDefect_eq_sum_lowerCovers`, `TauCeti.spechtTranspositionDefect_eq_sum_corners`, `TauCeti.spechtTranspositionDefect_indiscrete`, `TauCeti.spechtTranspositionDefect_ones`, `TauCeti.spechtTranspositionDefect_ones_two_ne_sum`, `TauCeti.spechtTranspositionDefect_of_parts_pred_one`, `TauCeti.two_mul_finrank_spechtModule_of_parts_two`, `TauCeti.spechtTranspositionDefect_of_parts_two`, `TauCeti.two_mul_spechtChar_threeCycle_of_parts_two`.

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [James 1978](https://doi.org/10.1007/bfb0067708), *The Representation Theory of the Symmetric Groups*


