# Measurable Space

Area `PaperLib.MeasureTheory.MeasurableSpace` of DeepMind's PaperLib: 15 modules, 632 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Blackwell` | 47 | Blackwell's Atom Theorem and Countably Generated Sub-$\sigma$-Algebras |
| `ContinuousMap` | 18 | Dense Coordinate Generation of the Borel $\sigma$-Algebra on Continuous Function Spaces |
| `CountableCocountable` | 35 | Countable-Cocountable $\sigma$-Algebras, Singleton Generation, and Countable Separation |
| `CountableCocountableReal` | 24 | The Countable-Cocountable $\sigma$-Algebra on $\mathbb{R}$ and Strict Borel Separation |
| `DoobDynkin` | 14 | Doob–Dynkin Factorization Equivalences, Codomain Restrictions, and Joint Pullbacks |
| `NullAugmentation` | 38 | Null-Set $\sigma$-Algebra Augmentation, Eventual Measurability, and Trimmed Completeness |
| `OrderedPartition` | 28 | Ordered Measurable Partitions of Measurable Spaces |
| `Partitions` | 93 | Finite, Countable, and Sequential Measurable Partitions |
| `PolishLimit` | 8 | Pointwise Convergence Sets and Piecewise Limit Measurability in Polish Spaces |
| `Semianalytic/Basic` | 102 | Upper and Lower Semi-Analytic Functions and Parametric Optimization |
| `Semianalytic/NovikovSeparation` | 60 | Novikov's Countable Separation Theorem and Projection-Analytic Sets |
| `SigmaAlgebraMetric` | 17 | Total-Variation Metric on $\sigma$-Algebras and Rogge's Inequality |
| `SuperlevelMeasurable` | 24 | Rational Order Density, Superlevel Measurability, and Partial-Suprema Level Sets |
| `TensorClosed` | 78 | Symmetric Monoidal Closed Structure on Measurable Spaces and Thick Function Spaces |
| `UniversallyMeasurable` | 46 | Universally Measurable Sets, the Universal $\sigma$-Algebra, and Unique Measure Extension |

### Blackwell's Atom Theorem and Countably Generated Sub-$\sigma$-Algebras

`PaperLib.MeasureTheory.MeasurableSpace.Blackwell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/Blackwell.lean) · 47 public theorems · 3 definitions · 948 lines

This module develops the measurable-atom theory of countably generated sub-$\sigma$-algebras and proves Blackwell's theorem (Blackwell 1956, Cor. 1) on standard Borel spaces together with measure-relative variants, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MeasurableSpace.IsCountablyGeneratedUnder`: a $\sigma$-algebra $m$ on $\alpha$ is countably generated under a measure $\mu$ if there exists an $m$-measurable full-measure subset $C \subseteq \alpha$ ($\mu(C^c) = 0$) whose trace $\sigma$-algebra $m|_C$ is countably generated.
- `MeasurableSpace.IsCountablyPartitionGeneratedUnder`: a $\sigma$-algebra $m$ on $\alpha$ is countably partition-generated under $\mu$ if there exists an $m$-measurable full-measure subset $C \subseteq \alpha$ partitioned into a countable pairwise disjoint $m$-measurable family whose trace generates $m|_C$.

**Main results**

- **Measurable atoms and traces**: `MeasurableSpace.measurableAtom_eq_iff_forall_measurableSet`, `MeasurableSpace.measurableAtom_anti`, `MeasurableSpace.measurableAtom_comap`, `MeasurableSpace.measurableAtom_comap_subtypeVal`, `MeasurableSpace.measurableAtom_image_comap_subtypeVal_eq`, `MeasurableSpace.measurableSet_measurableAtom_of_countablyGenerated_comap`, `MeasurableSpace.comap_val_le_iff_inter_eq`, `MeasurableSpace.comap_val_eq_iff_inter_eq`, `MeasurableSpace.measurableAtom_generateFrom_partition`, `MeasurableSpace.measurableAtom_countableCocountable`.
- **Blackwell's equality and refinement theorems**: `MeasurableSpace.measurableSpace_eq_of_forall_measurableAtom_eq`, `MeasurableSpace.measurableSpace_comap_val_eq_of_forall_measurableAtom_eq`, `MeasurableSpace.measurableSpace_comap_val_eq_of_forall_measurableAtom_inter_eq`, `MeasurableSpace.measurableSpace_le_of_forall_measurableAtom_subset`, `MeasurableSpace.measurableSpace_comap_val_le_of_forall_measurableAtom_subset`.
- **Measure-relative countable and partition generation**: `MeasurableSpace.isCountablyGeneratedUnder_iff_prob`, `MeasurableSpace.IsCountablyGeneratedUnder.exists_measure_eq_one`, `MeasurableSpace.IsCountablyGeneratedUnder.of_countablyGenerated`, `MeasurableSpace.isCountablyGeneratedUnder_congr_measure`, `MeasurableSpace.isCountablyGeneratedUnder_congr_comap_val`, `MeasurableSpace.IsCountablyGeneratedUnder.ae_measurableSet_measurableAtom`, `MeasurableSpace.IsCountablyPartitionGeneratedUnder.isCountablyGeneratedUnder`, `MeasurableSpace.isCountablyPartitionGeneratedUnder_iff_prob`, `MeasurableSpace.isCountablyPartitionGeneratedUnder_congr_measure`, `MeasurableSpace.isCountablyPartitionGeneratedUnder_congr_comap_val`, `MeasurableSpace.IsCountablyPartitionGeneratedUnder.restrict_subset`, `MeasurableSpace.not_isCountablyPartitionGeneratedUnder_of_nullSingletonClass`.
- **Almost-everywhere Blackwell theorems**: `MeasurableSpace.exists_measurableSet_comap_val_eq_of_isCountablyGeneratedUnder`, `MeasurableSpace.eventuallyMeasurableSpace_eq_of_isCountablyGeneratedUnder`.
- **Real-line positive and sharpness results**: `MeasurableSpace.generateFrom_Ioo_rat_eq_borel`, `MeasurableSpace.exists_same_measurableAtom_ne_of_not_countablyGenerated`, `MeasurableSpace.exists_isCountablyGeneratedUnder_not_countablyGenerated`.

**Literature-linked results**

- *theorem, close match* — Properties of measurable atoms, determination of countably generated σ-algebras by their atoms in the sense of Blackwell and Mackey, and the countable-cocountable vs. Borel counterexample on ℝ when countable generation is dropped. (16 declarations; Blackwell 1956; Mackey 1957; Srivastava 1998; Kechris 1995)
- *theorem, close match* — Characterization of measure-relative countable generation, almost-everywhere measurability of atoms, equality of null completions under countable generation, and separation from global countable generation. (9 declarations; Blackwell 1956; Bogachev 2007)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Blackwell 1956](https://doi.org/10.1525/9780520350670-004), *On a class of probability spaces*; [Mackey 1957](https://doi.org/10.1090/s0002-9947-1957-0089999-2), *Borel Structure in Groups and Their Duals*


### Dense Coordinate Generation of the Borel $\sigma$-Algebra on Continuous Function Spaces

`PaperLib.MeasureTheory.MeasurableSpace.ContinuousMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/ContinuousMap.lean) · 18 public theorems · 1 definitions · 314 lines

This module characterizes the Borel $\sigma$-algebra on the space $C(X, Y)$ of continuous maps from a second-countable locally compact space $X$ (and in particular a compact metric space $K$) into a second-countable regular space $Y$ (and in particular a metric space $Y$) as the pullback $\sigma$-algebra generated by point evaluations along any dense subset $S \subseteq X$, building on `ContinuousMap.borel_eq_iSup_comap_eval_of_dense` from `TauCeti.MeasureTheory.Constructions.BorelSpace.ContinuousMap`:

1. **Product-pullback generation along dense subsets**: for any dense subset $S \subseteq X$, the Borel $\sigma$-algebra $\mathcal{B}(C(X, Y))$ coincides with the pullback of the product $\sigma$-algebra on $S \to Y$ along restriction $f \mapsto f|_S$ (`ContinuousMap.borel_eq_comap_eval_of_dense`).
2. **Compact metric domain specialization and measurable preimage representation**: when $K$ is a compact metric space, the uniform-metric topology on $C(K, Y)$ coincides with the compact-open topology, so the uniform-norm Borel $\sigma$-algebra $\mathcal{B}(C(K, Y))$ coincides with the pullback of the product $\sigma$-algebra on $S \to Y$ along restriction $f \mapsto f|_S$ (`ContinuousMap.borel_eq_comap_eval_compactSpace`). Consequently, a subset $A \subseteq C(K, Y)$ is Borel measurable if and only if $A = \{f \in C(K, Y) : f|_S \in B\}$ for some product-measurable set $B \subseteq S \to Y$ (`ContinuousMap.measurableSet_iff_exists_preimage_eval_compactSpace`), and a map $g : Z \to C(X, Y)$ is measurable if and only if $z \mapsto g(z)(x)$ is measurable for every $x \in S$ (`ContinuousMap.measurable_iff_subtype_eval_of_dense`).
3. **Countable rational grid witness and non-dense sharpness counterexample on $C([0, 1], \mathbb{R})$**: the rational grid $S_{\mathbb{Q}} = \{x \in [0, 1] : x \in \mathbb{Q}\}$ is countable and dense in $[0, 1]$ and generates $\mathcal{B}(C([0, 1], \mathbb{R}))$ (`ContinuousMap.unitIntervalRatGrid`, `ContinuousMap.borel_unitInterval_eq_comap_eval_ratGrid`), whereas the non-dense singleton $S_0 = \{0\} \subseteq [0, 1]$ fails to make evaluation at $1$ measurable (`ContinuousMap.not_measurable_eval_unitInterval_one_comap_singleton_zero`, `ContinuousMap.comap_eval_unitInterval_singleton_zero_lt_borel`).

**Main declarations**

- `ContinuousMap.measurableSpace_eq_iSup_subtype_comap_eval_of_dense`: generation of `ContinuousMap.measurableSpace` on $C(X, Y)$ as the supremum of comaps of point evaluations over a dense subset $S \subseteq X$.
- `ContinuousMap.borel_eq_comap_eval_of_dense`, `ContinuousMap.measurableSpace_eq_comap_eval_of_dense`: identification of `borel C(X, Y)` with the pullback of the product $\sigma$-algebra on $S \to Y$ along restriction $f \mapsto f|_S$.
- `ContinuousMap.borel_eq_comap_eval_compactSpace`: specialization of dense evaluation generation to compact metric domains $K$, identifying the uniform-metric Borel $\sigma$-algebra on $C(K, Y)$ with the pullback of `MeasurableSpace.pi` on $S \to Y$.
- `ContinuousMap.measurableSet_iff_exists_preimage_eval_of_dense`, `ContinuousMap.measurableSet_iff_exists_preimage_eval_compactSpace`: preimage characterization of Borel subsets of $C(X, Y)$ and $C(K, Y)$ via product-measurable subsets of $S \to Y$.
- `ContinuousMap.measurable_iff_subtype_eval_of_dense`, `ContinuousMap.measurable_iff_eval_compactSpace`, `ContinuousMap.exists_countable_dense_borel_eq_comap_eval`, `ContinuousMap.exists_countable_dense_borel_eq_comap_eval_compactSpace`: measurability characterization for maps $Z \to C(X, Y)$ and $Z \to C(K, Y)$ via evaluations on a dense subset $S$, and existence of countable dense generating sets.
- `ContinuousMap.unitIntervalRatGrid`, `ContinuousMap.countable_unitIntervalRatGrid`, `ContinuousMap.dense_unitIntervalRatGrid`, `ContinuousMap.borel_unitInterval_eq_comap_eval_ratGrid`, `ContinuousMap.measurableSet_unitInterval_iff_exists_preimage_ratGrid`, `ContinuousMap.measurable_eval_unitInterval_one`, `ContinuousMap.not_measurable_eval_unitInterval_one_comap_singleton_zero`, `ContinuousMap.comap_eval_unitInterval_singleton_zero_lt_borel`: countable dense rational grid generation and non-dense singleton sharpness counterexample on $C([0, 1], \mathbb{R})$.

**Literature-linked results**

- *theorem, exact match* — Coincidence of the compact-open Borel σ-algebra on C(X, Y) with the cylindrical σ-algebra generated by coordinate evaluations on a countable dense set, specialized to C([0, 1], ℝ). (13 declarations; Billingsley 1999; Parthasarathy 1967; Kallenberg 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of probability measures*; [Parthasarathy 1967](https://doi.org/10.1016/c2013-0-08107-8), *Probability Measures on Metric Spaces*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Countable-Cocountable $\sigma$-Algebras, Singleton Generation, and Countable Separation

`PaperLib.MeasureTheory.MeasurableSpace.CountableCocountable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/CountableCocountable.lean) · 35 public theorems · 2 definitions · 493 lines

This module defines the countable-cocountable measurable space $\bm{\Sigma}_{\mathrm{cc}}(\Omega)$ (`MeasurableSpace.countableCocountable`) on an arbitrary type $\Omega$, in which a subset $M \subseteq \Omega$ is measurable if and only if either $M$ or its complement $\Omega \setminus M$ is countable, and develops its universal, functorial, topological, and cardinal properties:

- Basic measurability and non-measurability characterizations in $\bm{\Sigma}_{\mathrm{cc}}(\Omega)$ for countable sets, cocountable sets, finite sets, singletons, point separation, and ranges (and complements of ranges) of maps indexed by countable sorts.
- The universal order characterization `countableCocountable Ω ≤ m ↔ MeasurableSingletonClass Ω`, equality with `MeasurableSpace.generateFrom (Set.range singleton)`, coarse comparison `countableCocountable X ≤ borel X` on $T_1$ topological spaces, measurability of maps with countable fibers (and in particular injective maps), and induced measurable equivalences `MeasurableSpace.countableCocountableMeasurableEquiv`.
- The four-way equivalence (`List.TFAE`) between countability of $\Omega$, discrete collapse `countableCocountable Ω = ⊤`, countable generation of $\bm{\Sigma}_{\mathrm{cc}}(\Omega)$, and countable separation of $\bm{\Sigma}_{\mathrm{cc}}(\Omega)$, together with existence of non-measurable subsets on uncountable types and domain-authentic nontrivial separation witnesses on $\mathbb{N}$ and Cantor space $\mathbb{N} \to \mathrm{Bool}$.

**Main declarations**

- `MeasurableSpace.countableCocountable`, `MeasurableSpace.countableCocountable_def`, `MeasurableSpace.measurableSet_countableCocountable_iff`: the countable-cocountable $\sigma$-algebra on $\Omega$ and its defining measurability equivalence.
- `MeasurableSpace.measurableSet_countableCocountable_of_countable`, `MeasurableSpace.measurableSet_countableCocountable_of_countable_compl`, `MeasurableSpace.measurableSet_countableCocountable_of_finite`, `MeasurableSpace.not_measurableSet_countableCocountable_iff`, `MeasurableSpace.measurableSingletonClass_countableCocountable`, `MeasurableSpace.separatesPoints_countableCocountable`, `MeasurableSpace.measurableSet_countableCocountable_range`, `MeasurableSpace.measurableSet_countableCocountable_compl_range`: elementary measurability, singleton measurability, point separation, and countable-range measurability criteria.
- `MeasurableSpace.countableCocountable_le_iff_measurableSingletonClass`, `MeasurableSpace.countableCocountable_le_of_measurableSingletonClass`, `MeasurableSpace.countableCocountable_eq_generateFrom_singleton`, `MeasurableSpace.countableCocountable_le_borel`: universal property among singleton-measurable spaces, singleton generation, and Borel comparison on $T_1$ spaces.
- `MeasurableSpace.measurable_countableCocountable_of_countable_fiber`, `MeasurableSpace.measurable_countableCocountable_of_injective`, `MeasurableSpace.countableCocountableMeasurableEquiv`, `MeasurableSpace.countableCocountableMeasurableEquiv_def`, `MeasurableSpace.countableCocountableMeasurableEquiv_apply`, `MeasurableSpace.countableCocountableMeasurableEquiv_symm_apply`, `MeasurableSpace.countableCocountableMeasurableEquiv_refl`, `MeasurableSpace.countableCocountableMeasurableEquiv_trans`: countable-fiber functoriality and induced measurable equivalences.
- `MeasurableSpace.countableCocountable_eq_top`, `MeasurableSpace.countableCocountable_eq_top_iff`, `MeasurableSpace.countablyGenerated_countableCocountable_iff`, `MeasurableSpace.countablySeparated_countableCocountable_iff`, `MeasurableSpace.countableCocountable_countable_tfae`, `MeasurableSpace.exists_not_measurableSet_countableCocountable`: discrete collapse, countable generation, countable separation equivalence, and uncountable non-measurability.
- `MeasurableSpace.countableCocountable_nat_eq_top`, `MeasurableSpace.countablyGenerated_countableCocountable_nat`, `MeasurableSpace.countablySeparated_countableCocountable_nat`, `MeasurableSpace.not_measurableSet_countableCocountable_eval_zero_nat_bool`, `MeasurableSpace.countableCocountable_nat_bool_ne_top`, `MeasurableSpace.not_countablyGenerated_countableCocountable_nat_bool`, `MeasurableSpace.not_countablySeparated_countableCocountable_nat_bool`, `MeasurableSpace.countableCocountable_nat_bool_lt_borel`: concrete nontrivial positive and negative witnesses on $\mathbb{N}$ and $\mathbb{N} \to \mathrm{Bool}$.

**Literature-linked results**

- *theorem, close match* — Singleton generation of the countable-cocountable σ-algebra, equivalence of countable generation, countable separation, and countability of the carrier, and failure on Cantor space ℕ → Bool. (14 declarations; Cohn 2013; Bogachev 2007; Srivastava 1998)

**Sources**: [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*


### The Countable-Cocountable $\sigma$-Algebra on $\mathbb{R}$ and Strict Borel Separation

`PaperLib.MeasureTheory.MeasurableSpace.CountableCocountableReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/CountableCocountableReal.lean) · 24 public theorems · 0 definitions · 252 lines

Building on `MeasurableSpace.countableCocountable` and superlevel measurability characterizations, this module contrasts the countable-cocountable $\sigma$-algebra $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$ on the real line with the Borel $\sigma$-algebra `borel ℝ`:

- For every $a \in \mathbb{R}$, all four half-infinite rays $[a, +\infty)$, $(-\infty, a)$, $(a, +\infty)$, and $(-\infty, a]$ in $\mathbb{R}$ are uncountable (`Real.not_countable_Ici`, `Real.not_countable_Iio`, `Real.not_countable_Ioi`, `Real.not_countable_Iic`).
- On $\mathbb{R}$, both the rational subset `Set.range ((↑) : ℚ → ℝ)` and its irrational complement `(Set.range ((↑) : ℚ → ℝ))ᶜ` belong to $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$, whereas none of the four half-infinite rays belongs to $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$, and each bounded interval $(a, b)$, $[a, b]$, $[a, b)$, or $(a, b]$ belongs to $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$ if and only if it is degenerate ($b \le a$).
- Consequently, $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$ is strictly coarser than `borel ℝ` and is neither countably generated nor countably separated; Dirichlet-type indicators supported on the rationals are measurable on $(\mathbb{R}, \bm{\Sigma}_{\mathrm{cc}}(\mathbb{R}))$, whereas neither the identity to $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ nor `ENNReal.ofReal` is measurable.

**Main declarations**

- `Real.not_countable_Ici`, `Real.not_countable_Iio`, `Real.not_countable_Ioi`, `Real.not_countable_Iic`: uncountability of all four half-infinite rays in $\mathbb{R}$.
- `MeasurableSpace.measurableSet_countableCocountable_range_ratCast`, `MeasurableSpace.measurableSet_countableCocountable_compl_range_ratCast`: measurability of the rational reals and their irrational complement in $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$.
- `MeasurableSpace.not_measurableSet_countableCocountable_Ici`, `MeasurableSpace.not_measurableSet_countableCocountable_Iio`, `MeasurableSpace.not_measurableSet_countableCocountable_Ioi`, `MeasurableSpace.not_measurableSet_countableCocountable_Iic`: non-measurability of half-infinite rays in $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$.
- `MeasurableSpace.measurableSet_countableCocountable_Ioo_iff`, `MeasurableSpace.not_measurableSet_countableCocountable_Ioo`, `MeasurableSpace.measurableSet_countableCocountable_Icc_iff`, `MeasurableSpace.not_measurableSet_countableCocountable_Icc`, `MeasurableSpace.measurableSet_countableCocountable_Ico_iff`, `MeasurableSpace.not_measurableSet_countableCocountable_Ico`, `MeasurableSpace.measurableSet_countableCocountable_Ioc_iff`, `MeasurableSpace.not_measurableSet_countableCocountable_Ioc`: sharp degeneracy characterizations and non-measurability of non-degenerate bounded intervals in $\bm{\Sigma}_{\mathrm{cc}}(\mathbb{R})$.
- `MeasurableSpace.countableCocountable_real_lt_borel`, `MeasurableSpace.not_countablyGenerated_countableCocountable_real`, `MeasurableSpace.not_countablySeparated_countableCocountable_real`, `MeasurableSpace.measurable_indicator_ratCast_countableCocountable`, `MeasurableSpace.not_measurable_id_countableCocountable_borel_real`, `MeasurableSpace.not_measurable_ofReal_countableCocountable_real`: strict Borel inclusion, failure of countable generation and countable separation on $\mathbb{R}$, and positive and negative function measurability witnesses.

**Sources**: [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


### Doob–Dynkin Factorization Equivalences, Codomain Restrictions, and Joint Pullbacks

`PaperLib.MeasureTheory.MeasurableSpace.DoobDynkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/DoobDynkin.lean) · 14 public theorems · 0 definitions · 280 lines

This module develops a self-contained $\sigma$-algebraic API for the Doob–Dynkin factorization theorem and joint pullback $\sigma$-algebras, bridging Mathlib's one-way factorization lemma `Measurable.exists_eq_measurable_comp` with bidirectional pullback-inclusion criteria, subtype codomain/domain restrictions, and product pullback decompositions:

- **Codomain restriction invariance of pullbacks**: for any function $f : X \to Y$ whose values lie in a subset $s \subseteq Y$, pulling back the subspace $\sigma$-algebra on $s$ along the codomain restriction `Set.codRestrict f s hs` yields the exact same $\sigma$-algebra on $X$ as pulling back the ambient $\sigma$-algebra on $Y$ along $f$ (`MeasurableSpace.comap_codRestrict`), with the corresponding preimage characterization (`MeasurableSpace.measurableSet_comap_iff_codRestrict`).
- **Bidirectional Doob–Dynkin factorization (`iff`)**: for a nonempty standard Borel codomain $Z$, the pullback inclusion `mZ.comap g ≤ mY.comap f` holds if and only if $g = h \circ f$ for a measurable map $h : Y \to Z$ (`MeasurableSpace.comap_le_comap_iff_exists_measurable_comp`), and when both $Y$ and $Z$ are nonempty standard Borel spaces, pullback equality `mZ.comap g = mY.comap f` is equivalent to mutual measurable factorization (`MeasurableSpace.comap_eq_comap_iff_exists_measurable_comp`).
- **Restricted-domain and restricted-codomain Doob–Dynkin equivalences**: for any subset $s \subseteq Y$ containing the range of $f$ (with no measurability requirement on $s$), `mZ.comap g ≤ mY.comap f` is equivalent to factorization through a measurable map $h : s \to Z$ (`MeasurableSpace.comap_le_comap_iff_exists_measurable_comp_subtype`); if moreover the range of $g$ lies in a subset $t \subseteq Z$ that is standard Borel (in particular, any measurable subset of a standard Borel space $Z$) and nonempty, then `mZ.comap g ≤ mY.comap f` is equivalent to factorization through a measurable map $h : s \to t$ (`MeasurableSpace.comap_le_comap_iff_exists_measurable_subtype`, `MeasurableSpace.comap_le_comap_iff_exists_measurable_subtype_of_measurableSet`).
- **Joint pullback $\sigma$-algebras**: building on Mathlib's supremum identity `MeasurableSpace.comap_prodMk`, the pullback along $x \mapsto (f(x), g(x))$ is generated by pairwise preimage intersections $f^{-1}(a) \cap g^{-1}(b)$ of measurable sets (`MeasurableSpace.comap_prodMk_eq_generateFrom_inter`), and remains equal to `mY.comap f ⊔ mZ.comap g` after restricting the codomain to any subset $s \subseteq Y \times Z$ containing the joint range (`MeasurableSpace.comap_codRestrict_prodMk`).
- **Nontrivial witnesses on $\mathbb{R}$**: concrete positive and strict-inclusion witnesses comparing $x \mapsto x^2$ and $\mathrm{id}_{\mathbb{R}}$, together with a joint-pullback collapse witness for $x \mapsto (x, -x)$ (`MeasurableSpace.comap_sq_le_comap_id_real`, `MeasurableSpace.not_comap_id_le_comap_sq_real`, `MeasurableSpace.comap_sq_lt_comap_id_real`, `MeasurableSpace.comap_id_neg_real_eq_borel`).

**Main declarations**

- `MeasurableSpace.comap_codRestrict`, `MeasurableSpace.measurableSet_comap_iff_codRestrict`: invariance of pullback $\sigma$-algebras under codomain restriction to a subtype.
- `MeasurableSpace.comap_le_comap_iff_exists_measurable_comp`, `MeasurableSpace.comap_eq_comap_iff_exists_measurable_comp`: bidirectional Doob–Dynkin factorization characterizations for pullback inclusion and pullback equality.
- `MeasurableSpace.comap_le_comap_iff_exists_measurable_comp_subtype`, `MeasurableSpace.comap_le_comap_iff_exists_measurable_subtype`, `MeasurableSpace.comap_le_comap_iff_exists_measurable_subtype_of_measurableSet`, `MeasurableSpace.comap_eq_comap_iff_exists_measurable_subtype_of_measurableSet`: restricted-domain and restricted-codomain Doob–Dynkin factorization equivalences.
- `MeasurableSpace.comap_prodMk_eq_generateFrom_inter`, `MeasurableSpace.comap_codRestrict_prodMk`: joint pullback $\sigma$-algebra preimage-intersection generation and codomain-restricted supremum identity.
- `MeasurableSpace.comap_sq_le_comap_id_real`, `MeasurableSpace.not_comap_id_le_comap_sq_real`, `MeasurableSpace.comap_sq_lt_comap_id_real`, `MeasurableSpace.comap_id_neg_real_eq_borel`: domain-authentic witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Doob–Dynkin lemma characterizing inclusion and equality of pullback σ-algebras σ(Y) ≤ σ(X) via measurable factorizations through X (and range subtypes), together with strict inclusion σ(x²) &lt; Borel(ℝ). (12 declarations; Kallenberg 2021; Dellacherie & Meyer 1978; Bogachev 2007)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Null-Set $\sigma$-Algebra Augmentation, Eventual Measurability, and Trimmed Completeness

`PaperLib.MeasureTheory.MeasurableSpace.NullAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/NullAugmentation.lean) · 38 public theorems · 4 definitions · 475 lines

This module formalizes the $P$-null augmentation $\mathcal{F}^P = \sigma(\mathcal{F} \cup \mathcal{N}_P)$ of a $\sigma$-algebra $\mathcal{F}$ on a measurable space $(\Omega, \mathcal{F}_0)$ equipped with a measure $P$, bridging the generated ambient-null augmentation directly with `eventuallyMeasurableSpace` and trimmed measure completeness:

- The ambient $P$-null set system `MeasureTheory.nullSetSystem` ($\mathcal{N}_P = \{A \in \mathcal{F}_0 \mid P(A) = 0\}$), its closure under measurable intersections, set differences, and finite/countable unions, and its antitone behavior and invariance under mutual absolute continuity.
- The augmented $\sigma$-algebra `MeasureTheory.augmentSigma` ($\mathcal{F}^P$), its monotonicity in $\mathcal{F}$ and $P$, upper bound $\mathcal{F}^P \le \mathcal{F}_0$, fixed-point property at $\mathcal{F}_0$, and idempotence $(\mathcal{F}^P)^P = \mathcal{F}^P$.
- The symmetric-difference characterization of $\mathcal{F}^P$-measurable sets via $\mathcal{N}_P$, the exact lattice identity $\mathcal{F}^P = \mathcal{F}_0 \sqcap \mathrm{eventuallyMeasurableSpace}(\mathcal{F}, \mathrm{ae}(P))$ when $\mathcal{F} \le \mathcal{F}_0$, the collapse $\mathcal{F}^P = \mathrm{eventuallyMeasurableSpace}(\mathcal{F}, \mathrm{ae}(P))$ under completeness of $P$, and preservation of completeness, finiteness, and probability total mass for the trimmed measure $P|_{\mathcal{F}^P}$.
- An explicit incomplete probability-measure witness on `Fin 3` (`MeasureTheory.fin3DiracZero` on `MeasureTheory.fin3SingletonZeroSigma`) exhibiting the strict three-tier separation $\perp < \perp^P < \mathrm{eventuallyMeasurableSpace}(\perp, \mathrm{ae}(P))$, demonstrating both the nontriviality of `MeasureTheory.augmentSigma` and the sharpness of `[P.IsComplete]`.

**Main declarations**

- `MeasureTheory.nullSetSystem`, `MeasureTheory.nullSetSystem_def`, `MeasureTheory.mem_nullSetSystem_iff`: the collection $\mathcal{N}_P$ of $\mathcal{F}_0$-measurable $P$-null sets and its membership characterization.
- `MeasureTheory.empty_mem_nullSetSystem`, `MeasureTheory.inter_mem_nullSetSystem_left`, `MeasureTheory.inter_mem_nullSetSystem_right`, `MeasureTheory.diff_mem_nullSetSystem`, `MeasureTheory.union_mem_nullSetSystem`, `MeasureTheory.iUnion_mem_nullSetSystem`, `MeasureTheory.nullSetSystem_anti`, `MeasureTheory.nullSetSystem_eq_of_absolutelyContinuous`: closure and absolute-continuity properties of `MeasureTheory.nullSetSystem`.
- `MeasureTheory.augmentSigma`, `MeasureTheory.augmentSigma_def`, `MeasureTheory.measurableSet_augmentSigma_of_measurableSet`, `MeasureTheory.measurableSet_augmentSigma_of_mem_nullSetSystem`, `MeasureTheory.le_augmentSigma`, `MeasureTheory.augmentSigma_mono`, `MeasureTheory.augmentSigma_mono_measure`, `MeasureTheory.augmentSigma_eq_of_absolutelyContinuous`, `MeasureTheory.augmentSigma_le`, `MeasureTheory.augmentSigma_self`, `MeasureTheory.augmentSigma_idem`: order, monotonicity, invariance, and idempotence properties of $\mathcal{F}^P$.
- `MeasureTheory.exists_measurableSet_ae_eq_of_measurableSet_augmentSigma`, `MeasureTheory.augmentSigma_le_eventuallyMeasurableSpace`, `MeasureTheory.nullMeasurableSet_of_measurableSet_augmentSigma`, `MeasureTheory.measurableSet_augmentSigma_of_symmDiff_mem_nullSetSystem`, `MeasureTheory.measurableSet_augmentSigma_iff_exists_symmDiff_mem_nullSetSystem`, `MeasureTheory.augmentSigma_eq_inf_eventuallyMeasurableSpace`: symmetric-difference and `eventuallyMeasurableSpace` characterizations of $\mathcal{F}^P$ without assuming completeness.
- `MeasureTheory.measurableSet_augmentSigma_of_measure_eq_zero`, `MeasureTheory.measurableSet_augmentSigma_iff_exists_measurableSet_ae_eq`, `MeasureTheory.augmentSigma_eq_eventuallyMeasurableSpace`, `MeasureTheory.isComplete_trim_augmentSigma`, `MeasureTheory.isFiniteMeasure_trim_augmentSigma`, `MeasureTheory.isProbabilityMeasure_trim_augmentSigma`: complete-measure characterizations and trimmed-measure preservation theorems.
- `MeasureTheory.fin3SingletonZeroSigma`, `MeasureTheory.fin3DiracZero`, `MeasureTheory.isProbabilityMeasure_fin3DiracZero`, `MeasureTheory.not_isComplete_fin3DiracZero`, `MeasureTheory.bot_lt_augmentSigma_fin3DiracZero`, `MeasureTheory.augmentSigma_lt_eventuallyMeasurableSpace_fin3DiracZero`, `MeasureTheory.exists_incomplete_augmentSigma_lt_eventuallyMeasurableSpace_fin3`, `MeasureTheory.exists_incomplete_augmentSigma_lt_eventuallyMeasurableSpace`: explicit incomplete-measure separation witness on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Symmetric-difference characterization of null-augmented sub-σ-algebras, idempotence, completeness of the trimmed measure, equality with the a.e. measurable σ-algebra when μ is complete, and strict inclusion when μ is incomplete. (11 declarations; Dellacherie & Meyer 1978; Kallenberg 2021; Bogachev 2007)

**Sources**: [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Ordered Measurable Partitions of Measurable Spaces

`PaperLib.MeasureTheory.MeasurableSpace.OrderedPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/OrderedPartition.lean) · 28 public theorems · 8 definitions · 308 lines

An **ordered measurable partition** `MeasureTheory.OrderedPartition Ω ι` partitions a measurable space `Ω` into an `ι`-indexed family of pairwise disjoint measurable sets covering `Set.univ`. Unlike `Finpartition`, individual parts are permitted to be empty, making the carrier suitable for ordered partitions of `[0, 1]` with zero-measure parts, discrete fibre partitions, pullbacks, products, and finite-sum / countable-series disintegration of Lebesgue integrals.

**Main declarations**

- `MeasureTheory.OrderedPartition`: structure for an `ι`-indexed measurable partition of `Ω`, with `MeasureTheory.OrderedPartition.ext`, `MeasureTheory.OrderedPartition.disjoint`, `MeasureTheory.OrderedPartition.exists_mem`, `MeasureTheory.OrderedPartition.eq_of_mem`, `MeasureTheory.OrderedPartition.mem_iff_unique`, and `MeasureTheory.OrderedPartition.nonempty_of_nonempty`.
- `MeasureTheory.OrderedPartition.partOf`, `MeasureTheory.OrderedPartition.mem_parts_partOf`, `MeasureTheory.OrderedPartition.partOf_eq_iff`, `MeasureTheory.OrderedPartition.preimage_partOf_singleton`, `MeasureTheory.OrderedPartition.measurable_partOf`: classifying point-to-part assignment map.
- `MeasureTheory.OrderedPartition.unique`, `MeasureTheory.OrderedPartition.ofMeasurableSet`, `MeasureTheory.OrderedPartition.ofFun`, `MeasureTheory.OrderedPartition.reindex`, `MeasureTheory.OrderedPartition.comap`, `MeasureTheory.OrderedPartition.prod`: canonical constructions and functorial operations.
- `MeasureTheory.OrderedPartition.tsum_measure_eq`, `MeasureTheory.OrderedPartition.sum_measure_eq`, `MeasureTheory.OrderedPartition.sum_measure_eq_one`, `MeasureTheory.OrderedPartition.lintegral_eq_tsum`, `MeasureTheory.OrderedPartition.lintegral_eq_sum`, `MeasureTheory.OrderedPartition.lintegral_prod_eq_sum`: measure additivity and Lebesgue-integral splitting along ordered measurable partitions.
- `MeasureTheory.OrderedPartition.exists_empty_part_orderedPartition_bool`: non-vacuity witness demonstrating that an ordered measurable partition may contain empty parts.

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Finite, Countable, and Sequential Measurable Partitions

`PaperLib.MeasureTheory.MeasurableSpace.Partitions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/Partitions.lean) · 93 public theorems · 35 definitions · 1,086 lines

Flags: 1 formalization caveat

Finite, countable, and `ℕ`-indexed measurable partitions of `E : Set S` in a measurable space `S`, with refinement semilattices, fiber decompositions, restrictions, disjoint unions, countable `Σ`-gluings, finite tail-collapse coarsenings, and tag selections. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.MeasureTheory.CountableMeasPartition`: countable measurable partitions of `E : Set S`, with `empty`, `single`, `binary`, `commonRefinement`, `fiberPartition`, `fiberEquivOfLe`, `restrict`, `restrictOfSubset`, `disjointUnion`, `disjointUnionPartsEquiv`, `sigmaGlue`, `sigmaGluePartsEquiv`, and `IsTagging`.
- `PaperLib.MeasureTheory.FinMeasPartition`: finite measurable partitions of `E : Set S`, with `single`, `commonRefinement`, `disjointUnion`, `IsTagging`, `toCountable`, `toCountablePartsEquiv`, and `collapseComplement`.
- `PaperLib.MeasureTheory.SeqMeasPartition`: `ℕ`-indexed measurable partitions of `E : Set S`, with `Refines`, `toCountable`, `nonemptyIndexEquiv`, `IsTagging`, `toCountableTagging`, and `ofCountableTagging`.

**Main results**

- `PaperLib.MeasureTheory.CountableMeasPartition.instPartialOrder`, `PaperLib.MeasureTheory.CountableMeasPartition.instSemilatticeSup`, `PaperLib.MeasureTheory.CountableMeasPartition.single_le`, `PaperLib.MeasureTheory.CountableMeasPartition.fiberEquivOfLe`: refinement semilattice and canonical fiber decomposition for countable measurable partitions.
- `PaperLib.MeasureTheory.CountableMeasPartition.restrict_mono`, `PaperLib.MeasureTheory.CountableMeasPartition.disjointUnionPartsEquiv`, `PaperLib.MeasureTheory.CountableMeasPartition.le_sigmaGlue`, `PaperLib.MeasureTheory.CountableMeasPartition.sigmaGluePartsEquiv`, `PaperLib.MeasureTheory.CountableMeasPartition.sigmaGlue_mono`, `PaperLib.MeasureTheory.CountableMeasPartition.exists_isTagging`: monotonicity, canonical decompositions, and tagging existence/gluing.
- `PaperLib.MeasureTheory.FinMeasPartition.instPartialOrder`, `PaperLib.MeasureTheory.FinMeasPartition.instSemilatticeSup`, `PaperLib.MeasureTheory.FinMeasPartition.collapseComplement_toCountable_le`, `PaperLib.MeasureTheory.FinMeasPartition.exists_isTagging`: refinement semilattice, complement collapse coarsening, and tagging existence for finite measurable partitions.
- `PaperLib.MeasureTheory.CountableMeasPartition.exists_seqMeasPartition`, `PaperLib.MeasureTheory.SeqMeasPartition.refines_iff_le_toCountable`, `PaperLib.MeasureTheory.SeqMeasPartition.exists_isTagging`: bridges between sequential and unindexed countable measurable partitions.

**Sources**: Birkhoff 1940, *Lattice Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Birkhoff 1935](https://doi.org/10.1090/s0002-9947-1935-1501815-3), *Integration of functions with values in a Banach space*


### Pointwise Convergence Sets and Piecewise Limit Measurability in Polish Spaces

`PaperLib.MeasureTheory.MeasurableSpace.PolishLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/PolishLimit.lean) · 8 public theorems · 0 definitions · 201 lines

This module provides measurable-space APIs for pointwise limits of countable families and sequences of measurable functions taking values in a Polish space equipped with its Borel $\sigma$-algebra:

1. **Measurability of convergence sets**: for a sequence $(f_n)_{n \in \mathbb{N}}$ of measurable functions $f_n : \alpha \to \beta$ into a Polish Borel space $\beta$, the convergence locus $\{x \in \alpha : \exists y \in \beta,\ \lim_{n \to \infty} f_n(x) = y\}$ is measurable (`MeasureTheory.measurableSet_exists_tendsto_of_polish`), as is the convergence locus to a given measurable target $g : \alpha \to \beta$ (`MeasureTheory.measurableSet_tendsto_of_polish`).
2. **Measurability of piecewise limits with a measurable fallback**: any function $L : \alpha \to \beta$ that agrees with the limit of $f_i(x)$ along a countably generated proper filter (or sequence) wherever that limit exists and agrees with a measurable fallback function $g : \alpha \to \beta$ elsewhere is measurable (`MeasureTheory.measurable_of_tendsto_or_eq_of_polish'`, `MeasureTheory.measurable_of_tendsto_or_eq_of_polish`, `MeasureTheory.measurable_of_tendsto_or_eq_const_of_polish`), including the canonical dependent-conditional choice representative (`MeasureTheory.measurable_dite_exists_tendsto_of_polish'`, `MeasureTheory.measurable_dite_exists_tendsto_of_polish`).
3. **Almost everywhere measurable piecewise limits**: the corresponding result holds for $\mu$-almost everywhere measurable sequences and fallbacks on any measure space $(\alpha, \mu)$ (`MeasureTheory.aemeasurable_of_tendsto_or_eq_of_polish`).

**Main results**

- `MeasureTheory.measurableSet_exists_tendsto_of_polish`: measurability of the set of points where a sequence of measurable maps into a Polish Borel space converges.
- `MeasureTheory.measurableSet_tendsto_of_polish`: measurability of the set of points where a sequence of measurable maps into a Polish Borel space converges to a measurable target map.
- `MeasureTheory.measurable_of_tendsto_or_eq_of_polish'`, `MeasureTheory.measurable_of_tendsto_or_eq_of_polish`, `MeasureTheory.measurable_of_tendsto_or_eq_const_of_polish`: measurability of a function agreeing with the limit on the convergence locus and with a measurable (or constant) fallback elsewhere.
- `MeasureTheory.measurable_dite_exists_tendsto_of_polish'`, `MeasureTheory.measurable_dite_exists_tendsto_of_polish`: measurability of the dependent-if limit with a measurable fallback.
- `MeasureTheory.aemeasurable_of_tendsto_or_eq_of_polish`: almost everywhere measurability of a piecewise limit of almost everywhere measurable maps into a Polish Borel space.

**Literature-linked results**

- *theorem, exact match* — Borel measurability of the set of points where a sequence of measurable maps into a Polish space converges (via Cauchy oscillation in a compatible complete metric) and measurability of totalized pointwise limits. (8 declarations; Kechris 1995; Srivastava 1998; Bogachev 2007)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*


### Upper and Lower Semi-Analytic Functions and Parametric Optimization

`PaperLib.MeasureTheory.MeasurableSpace.Semianalytic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/Semianalytic/Basic.lean) · 102 public theorems · 3 definitions · 963 lines

This module develops the Bertsekas–Shreve calculus of upper and lower semi-analytic functions on measurable and standard Borel spaces, extended upper semi-analytic functions on product subdomains $X \times Y \subseteq X \times Z$, and parametric optimization over projection-analytic domains.

**Main declarations**

- `PaperLib.MeasureTheory.UpperSemianalytic`, `PaperLib.MeasureTheory.LowerSemianalytic`, `PaperLib.MeasureTheory.UpperSemianalyticSubdomain`: semi-analytic and extended semi-analytic functions.
- `PaperLib.MeasureTheory.Measurable.upperSemianalytic`, `PaperLib.MeasureTheory.Measurable.lowerSemianalytic`, `PaperLib.MeasureTheory.upperSemianalytic_real_iff_rat`, `PaperLib.MeasureTheory.upperSemianalytic_ereal_iff_real`, `PaperLib.MeasureTheory.upperSemianalyticSubdomain_iff_upperSemianalytic`, `PaperLib.MeasureTheory.UpperSemianalyticSubdomain.isBorelAnalytic`, `PaperLib.MeasureTheory.measurable_real_iff_upperSemianalytic_and_lowerSemianalytic`, `PaperLib.MeasureTheory.measurable_ereal_iff_upperSemianalytic_and_lowerSemianalytic`: measurability embeddings, threshold equivalences, subdomain compatibility, automatic analyticity of $Y$, and Souslin's function measurability criterion.
- `PaperLib.MeasureTheory.UpperSemianalytic.max`, `PaperLib.MeasureTheory.UpperSemianalytic.iSup_ereal`, `PaperLib.MeasureTheory.UpperSemianalytic.add`, `PaperLib.MeasureTheory.UpperSemianalytic.add_ereal`, `PaperLib.MeasureTheory.UpperSemianalytic.mul_pos_of_measurable`, `PaperLib.MeasureTheory.UpperSemianalytic.div_neg_of_measurable`, `PaperLib.MeasureTheory.UpperSemianalyticSubdomain.dite_bot`, `PaperLib.MeasureTheory.UpperSemianalytic.dite_real_of_measurableSet`: lattice, countable-extremum, algebraic, Borel-scaling, division, and piecewise closure laws.
- `PaperLib.MeasureTheory.UpperSemianalytic.biSup_ereal`, `PaperLib.MeasureTheory.LowerSemianalytic.biInf_ereal`, `PaperLib.MeasureTheory.UpperSemianalytic.sSup_image_real`, `PaperLib.MeasureTheory.LowerSemianalytic.sInf_image_real`: parametric suprema and infima.
- `PaperLib.MeasureTheory.upperSemianalytic_indicator_one_iff`, `PaperLib.MeasureTheory.lowerSemianalytic_indicator_one_iff`, `PaperLib.MeasureTheory.exists_not_upperSemianalytic_real`: indicator criteria and witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Upper semi-analytic, lower semi-analytic, and subdomain upper semi-analytic function predicates. (3 declarations; Kechris 1995; Bogachev 2007)
- *theorem, exact match* — Closure of upper/lower semi-analytic functions under negation, Borel measurability, and parametric optimization (suprema/infima over analytic projections), with strict separation witness. (11 declarations; Kechris 1995; Bogachev 2007)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### Novikov's Countable Separation Theorem and Projection-Analytic Sets

`PaperLib.MeasureTheory.MeasurableSpace.Semianalytic.NovikovSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/Semianalytic/NovikovSeparation.lean) · 60 public theorems · 3 definitions · 949 lines

This module proves Novikov's generalized countable Borel separation theorem for countable families of analytic subsets with empty intersection in Hausdorff spaces whose open sets are measurable, together with its dual coanalytic covering theorem. It then develops projection-analytic ($\boldsymbol{\Sigma}^1_1$) and projection-coanalytic ($\boldsymbol{\Pi}^1_1$) subsets of measurable and standard Borel spaces, establishes their equivalence with topological analytic and coanalytic sets on Polish spaces and upgraded standard Borel spaces, proves full Borel closure, Lusin separation, Souslin's theorem, and Novikov countable separation on standard Borel spaces, and supplies domain-authentic positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `PaperLib.MeasureTheory.AreCountablyBorelSeparated`, `PaperLib.MeasureTheory.areCountablyBorelSeparated_update_iUnion`, `PaperLib.MeasureTheory.AnalyticSet.exists_measurableSet_iInter_eq_empty`, `PaperLib.MeasureTheory.IsCoanalyticSet.exists_measurableSet_iUnion_eq_univ`: countable Borel separation of set families, single-slot countable-union stability, Novikov's countable separation theorem for analytic sets, and its coanalytic covering dual.
- `PaperLib.MeasureTheory.IsBorelAnalytic`, `PaperLib.MeasureTheory.IsBorelCoanalytic`, `PaperLib.MeasureTheory.isBorelAnalytic_iff_exists_isClosed_fst_image`, `PaperLib.MeasureTheory.isBorelAnalytic_polish_tfae`, `PaperLib.MeasureTheory.isBorelAnalytic_iff_analyticSet`, `PaperLib.MeasureTheory.isBorelCoanalytic_iff_isCoanalyticSet`, `PaperLib.MeasureTheory.isBorelAnalytic_iff_upgradeStandardBorel`, `PaperLib.MeasureTheory.MeasurableSet.isBorelAnalytic_fst_image`: projection-analytic and projection-coanalytic subsets of measurable spaces, bridges to closed projections on $X \times \mathbb{N}^{\mathbb{N}}$, `MeasureTheory.AnalyticSet`, and `MeasureTheory.IsCoanalyticSet`, and universe-polymorphic projections on standard Borel spaces.
- `PaperLib.MeasureTheory.MeasurableSet.isBorelAnalytic`, `PaperLib.MeasureTheory.IsBorelAnalytic.union`, `PaperLib.MeasureTheory.IsBorelAnalytic.inter`, `PaperLib.MeasureTheory.IsBorelAnalytic.iUnion`, `PaperLib.MeasureTheory.IsBorelAnalytic.iInter`, `PaperLib.MeasureTheory.IsBorelAnalytic.prod`, `PaperLib.MeasureTheory.IsBorelCoanalytic.prod`, `PaperLib.MeasureTheory.IsBorelAnalytic.image`, `PaperLib.MeasureTheory.IsBorelAnalytic.preimage`, `PaperLib.MeasureTheory.MeasurableEmbedding.isBorelAnalytic_image_iff`, `PaperLib.MeasureTheory.MeasurableEmbedding.isBorelCoanalytic_image_iff`, `PaperLib.MeasureTheory.IsBorelAnalytic.measurablySeparable`, `PaperLib.MeasureTheory.IsBorelAnalytic.exists_measurableSet_subset_of_isBorelCoanalytic`, `PaperLib.MeasureTheory.measurableSet_iff_isBorelAnalytic_and_isBorelCoanalytic`, `PaperLib.MeasureTheory.IsBorelAnalytic.exists_measurableSet_iInter_eq_empty`, `PaperLib.MeasureTheory.IsBorelCoanalytic.exists_measurableSet_iUnion_eq_univ`: closure properties, Lusin separation, Souslin's theorem, and Novikov countable separation on standard Borel spaces.
- `PaperLib.MeasureTheory.areCountablyBorelSeparated_Ioo_inv_real`, `PaperLib.MeasureTheory.finite_inter_Ioo_inv_nonempty_real`, `PaperLib.MeasureTheory.exists_measurableSet_subset_Iio_iUnion_eq_univ_real`, `PaperLib.MeasureTheory.IsBorelAnalytic.mk_le_continuum`, `PaperLib.MeasureTheory.exists_not_isBorelAnalytic_real`, `PaperLib.MeasureTheory.exists_not_isBorelAnalytic_and_not_isBorelCoanalytic_real`, `PaperLib.MeasureTheory.isBorelAnalytic_Icc_real`, `PaperLib.MeasureTheory.isBorelCoanalytic_Iic_real`, `PaperLib.MeasureTheory.not_exists_superset_iInter_eq_empty_Icc_real`: continuum cardinality upper bound, existence of subsets of $\mathbb{R}$ neither analytic nor coanalytic, and positive and negative interval witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Countable Borel separation predicate and projection-analytic / projection-coanalytic set predicates. (3 declarations; Novikov 1935; Kechris 1995)
- *theorem, exact match* — Novikov's countable Borel separation theorem, dual coanalytic covering, Polish equivalence of projection-analytic and analytic sets, Lusin separation, and Souslin's theorem (Borel = analytic cap coanalytic). (8 declarations; Novikov 1935; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Novikov 1935](https://doi.org/10.4064/fm-25-1-459-466), *Sur la séparabilité des ensembles projectifs de seconde classe*


### Total-Variation Metric on $\sigma$-Algebras and Rogge's Inequality

`PaperLib.MeasureTheory.MeasurableSpace.SigmaAlgebraMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/SigmaAlgebraMetric.lean) · 17 public theorems · 2 definitions · 1,273 lines

This module develops the total-variation (symmetric-difference) pseudometric between sub-$\sigma$-algebras on a measure space, its variational characterization via conditional expectation, Rogge's $L^2$ conditional-expectation comparison inequality, single-event $\sigma$-algebra enlargement bounds, and a concrete finite witness:

- **Best $\mathcal{G}$-measurable symmetric-difference approximation**: for a finite measure $\mu$, a sub-$\sigma$-algebra $\mathcal{G} \le \mathcal{F}$, and an $\mathcal{F}$-measurable set $A$, the superlevel event $$G^* := \bigl\{\omega \in \Omega : \tfrac{1}{2} \le \mu[\mathbf{1}_A \mid \mathcal{G}](\omega)\bigr\}$$ is $\mathcal{G}$-measurable and minimizes $\mu_{\mathrm{real}}(A \triangle G')$ over all $\mathcal{G}$-measurable sets $G'$, attaining the infimum $\int \min(Y, 1 - Y) \, d\mu$ where $Y = \mu[\mathbf{1}_A \mid \mathcal{G}]$ (`MeasureTheory.exists_measurableSet_symmDiff_eq_iInf`).
- **Total-variation distance between $\sigma$-algebras**: the Hausdorff-type symmetric-difference pseudometric $$d_\mu(\mathcal{G}_1, \mathcal{G}_2) := \max\Bigl( \sup_{A \in \mathcal{G}_1} \inf_{B \in \mathcal{G}_2} \mu_{\mathrm{real}}(A \triangle B),\; \sup_{B \in \mathcal{G}_2} \inf_{A \in \mathcal{G}_1} \mu_{\mathrm{real}}(A \triangle B) \Bigr)$$ (`MeasureTheory.sigmaAlgebraDist`), together with its nonnegativity, reflexivity, symmetry, triangle inequality, $1/2$ upper bound on probability spaces, and infimum/upper-bound API (`MeasureTheory.sigmaAlgebraDist_def`, `MeasureTheory.sigmaAlgebraDist_nonneg`, `MeasureTheory.sigmaAlgebraDist_self`, `MeasureTheory.sigmaAlgebraDist_comm`, `MeasureTheory.sigmaAlgebraDist_triangle`, `MeasureTheory.sigmaAlgebraDist_le_half`, `MeasureTheory.iInf_symmDiff_le_sigmaAlgebraDist`, `MeasureTheory.sigmaAlgebraDist_le`).
- **Rogge's inequality**: for a probability measure $\mu$, sub-$\sigma$-algebras $\mathcal{G}_1, \mathcal{G}_2 \le \mathcal{F}$, and a $[0, 1]$-valued random variable $X$, $$\int \bigl(\mu[X \mid \mathcal{G}_1] - \mu[X \mid \mathcal{G}_2]\bigr)^2 \, d\mu \le 2 \, d_\mu(\mathcal{G}_1, \mathcal{G}_2) \bigl(1 - d_\mu(\mathcal{G}_1, \mathcal{G}_2)\bigr)$$ (`MeasureTheory.integral_condExp_sub_condExp_sq_le`), and for $X \in L^\infty(\mu)$, $$\int \bigl(\mu[X \mid \mathcal{G}_1] - \mu[X \mid \mathcal{G}_2]\bigr)^2 \, d\mu \le 4 \|X\|_{L^\infty(\mu)}^2 \cdot 2 \, d_\mu(\mathcal{G}_1, \mathcal{G}_2) \bigl(1 - d_\mu(\mathcal{G}_1, \mathcal{G}_2)\bigr)$$ (`MeasureTheory.integral_condExp_sub_condExp_sq_le_of_memLp_top`).
- **Single-event $\sigma$-algebra enlargement**: exact decomposition of $\mathcal{G} \vee \sigma(\{A\})$ into sets $(G_1 \cap A) \cup (G_2 \cap A^c)$ with $G_1, G_2 \in \mathcal{G}$ (`MeasurableSpace.measurableSet_sup_generateFrom_singleton_iff`), together with the distance bounds `MeasureTheory.sigmaAlgebraDist_sup_generateFrom_singleton_le` and `MeasureTheory.sigmaAlgebraDist_sup_generateFrom_singleton_sub_le`.
- **Finite benchmark witness**: explicit four-point probability space with two non-nested $\sigma$-algebras having $d_\mu(\mathcal{G}_1, \mathcal{G}_2) = 1/4$ and verifying Rogge's bound (`MeasureTheory.sigmaAlgebraDist_fin4_witness`).

**Main declarations**

- `MeasureTheory.exists_measurableSet_symmDiff_eq_iInf`: variational minimizer for symmetric difference against a sub-$\sigma$-algebra.
- `MeasureTheory.sigmaAlgebraDist`, `MeasureTheory.sigmaAlgebraDist_def`, `MeasureTheory.sigmaAlgebraDist_nonneg`, `MeasureTheory.sigmaAlgebraDist_self`, `MeasureTheory.sigmaAlgebraDist_comm`, `MeasureTheory.sigmaAlgebraDist_triangle`, `MeasureTheory.sigmaAlgebraDist_le_half`, `MeasureTheory.iInf_symmDiff_le_sigmaAlgebraDist`, `MeasureTheory.sigmaAlgebraDist_le`, `MeasureTheory.sigmaAlgebraDist_le_iff`: total-variation pseudometric on $\sigma$-algebras and its complete order/metric API.
- `MeasureTheory.integral_condExp_sub_condExp_sq_le`, `MeasureTheory.integral_condExp_sub_condExp_sq_le_of_memLp_top`: Rogge's $L^2$ conditional expectation inequality for $[0, 1]$-bounded and $L^\infty$ random variables.
- `MeasurableSpace.measurableSet_sup_generateFrom_singleton_iff`, `MeasureTheory.sigmaAlgebraDist_sup_generateFrom_singleton_le`, `MeasureTheory.sigmaAlgebraDist_sup_generateFrom_singleton_le_of_measurableSet`, `MeasureTheory.sigmaAlgebraDist_sup_generateFrom_singleton_sub_le`: single-event enlargement characterization and distance bounds.
- `MeasureTheory.sigmaAlgebraDist_fin4_witness`: four-point non-nested $\sigma$-algebra witness.

**Literature-linked results**

- *theorem, exact match* — Pseudometric axioms and 1/2 upper bound for sigmaAlgebraDist, Rogge's quadratic L² conditional expectation inequality E[(E[f|ℱ] - E[f|𝒢])²] ≤ 4 d(ℱ, 𝒢)(1 - d(ℱ, 𝒢)) ‖f‖_∞², and stability under adjoining a single event. (10 declarations; Rogge 1974; Boylan 1971)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Boylan 1971](https://doi.org/10.1214/aoms/1177693405), *Equiconvergence of Martingales*; [Rogge 1974](https://doi.org/10.1214/aop/1176996664), *Uniform Inequalities for Conditional Expectations*


### Rational Order Density, Superlevel Measurability, and Partial-Suprema Level Sets

`PaperLib.MeasureTheory.MeasurableSpace.SuperlevelMeasurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/SuperlevelMeasurable.lean) · 24 public theorems · 0 definitions · 386 lines

This module develops three reusable components for measurable functions and running suprema over an arbitrary measurable space $(\Omega, \bm{\Sigma})$:

1. **Rational cast compatibility and order density of $\mathbb{Q}_{\ge 0}$ in $\mathbb{R}_{\ge 0}^\infty$**: compatibility of the cast of `Real.toNNReal (q : ℚ)` with `↑q` (`ENNReal.coe_toNNReal_rat_eq_nnratCast`), strict order density of $\mathbb{Q}_{\ge 0}$ in $\mathbb{R}_{\ge 0}^\infty$ (`ENNReal.lt_iff_exists_nnrat_btwn`), approximation of every element of $\mathbb{R}_{\ge 0}^\infty$ as the supremum of strictly smaller non-negative rationals (`ENNReal.biSup_nnrat_lt_eq`), and countable rational union decomposition of strict superlevel sets (`ENNReal.setOf_gt_eq_biUnion_nnrat`).
2. **Superlevel and sublevel measurability characterizations for `EReal` and `ℝ≥0∞`**: equivalence of measurability of $f : \Omega \to [-\infty, +\infty]$ with measurability of strict and weak superlevel and sublevel sets at real and rational thresholds (`EReal.measurable_iff_measurableSet_gt`, `EReal.measurable_iff_measurableSet_rat_gt`, `EReal.measurable_iff_measurableSet_ge`, `EReal.measurable_iff_measurableSet_lt`, `EReal.measurable_iff_measurableSet_le`, `EReal.measurable_superlevel_tfae`), and equivalence of measurability of $f : \Omega \to [0, +\infty]$ with measurability of strict superlevel sets over $\mathbb{R}_{\ge 0}^\infty$, $\mathbb{R}_{\ge 0}$, $\mathbb{Q}_{\ge 0}$, $\mathbb{R}$ via `ENNReal.ofReal`, and $\mathbb{R}$ via coercion to `EReal` (`ENNReal.measurable_iff_measurableSet_gt`, `ENNReal.measurable_iff_measurableSet_nnreal_gt`, `ENNReal.measurable_iff_measurableSet_nnrat_gt`, `ENNReal.measurable_iff_measurableSet_ofReal_gt`, `ENNReal.measurable_iff_measurableSet_ereal_gt`, `ENNReal.measurable_superlevel_tfae`).
3. **Measurability, almost everywhere measurability, and level sets of `partialSups`**: measurability (`Measurable.partialSups`) and $\mu$-almost everywhere measurability (`MeasureTheory.AEMeasurable.partialSups`) of finite partial suprema over any locally finite preorder with bottom into a measurable join-semilattice with jointly measurable binary suprema, together with strict superlevel, weak sublevel, and strict positivity set decompositions (`setOf_lt_sup_eq_union`, `setOf_lt_partialSups_eq_biUnion`, `setOf_sup_le_eq_inter`, `setOf_partialSups_le_eq_biInter`, `ENNReal.setOf_pos_sup_eq_union`, `ENNReal.setOf_pos_partialSups_eq_biUnion`).

**Main declarations**

- `ENNReal.coe_toNNReal_rat_eq_nnratCast`, `ENNReal.lt_iff_exists_nnrat_btwn`, `ENNReal.biSup_nnrat_lt_eq`, `ENNReal.setOf_gt_eq_biUnion_nnrat`: rational cast compatibility, order density of $\mathbb{Q}_{\ge 0}$ in $\mathbb{R}_{\ge 0}^\infty$, rational supremum representation, and rational union decomposition of strict superlevel sets.
- `EReal.measurable_iff_measurableSet_gt`, `EReal.measurable_iff_measurableSet_rat_gt`, `EReal.measurable_iff_measurableSet_ge`, `EReal.measurable_iff_measurableSet_lt`, `EReal.measurable_iff_measurableSet_le`, `EReal.measurable_superlevel_tfae`: superlevel and sublevel measurability characterizations for $f : \Omega \to [-\infty, +\infty]$.
- `ENNReal.measurable_iff_measurableSet_gt`, `ENNReal.measurable_iff_measurableSet_nnreal_gt`, `ENNReal.measurable_iff_measurableSet_nnrat_gt`, `ENNReal.measurable_iff_measurableSet_ofReal_gt`, `ENNReal.measurable_iff_measurableSet_ereal_gt`, `ENNReal.measurable_superlevel_tfae`: superlevel measurability characterizations for $f : \Omega \to [0, +\infty]$.
- `Measurable.partialSups`, `MeasureTheory.AEMeasurable.partialSups`, `setOf_lt_sup_eq_union`, `setOf_lt_partialSups_eq_biUnion`, `setOf_sup_le_eq_inter`, `setOf_partialSups_le_eq_biInter`, `ENNReal.setOf_pos_sup_eq_union`, `ENNReal.setOf_pos_partialSups_eq_biUnion`: measurability, almost everywhere measurability, and level set decompositions of binary and finite partial suprema.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### Symmetric Monoidal Closed Structure on Measurable Spaces and Thick Function Spaces

`PaperLib.MeasureTheory.MeasurableSpace.TensorClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/TensorClosed.lean) · 78 public theorems · 21 definitions · 1,064 lines

This module develops the symmetric monoidal closed (SMCC) structure on measurable spaces, the separated-cylinder $\pi$-system generating the cylindrical $\sigma$-algebra on measurable function spaces, and Halmos's thick-subset measure transfer from ambient product spaces to spaces of measurable functions. All results are proved under standard Lean axioms:

1. Coinduced and induced $\sigma$-algebra universal properties.
2. Tensor product measurable space `MeasurableSpace.tensorProd` and bundled `MeasurableSpace.TensorProd`, comparison `prod_le_tensorProd`, functoriality, monoidal equivalences (`assoc`, `comm`, `leftUnitor`, `rightUnitor`) with pentagon/triangle/hexagon/symmetry coherence, and strictness/non-countable generation on $\mathbb{R} \otimes \mathbb{R}$.
3. Measurable function space `MeasurableSpace.MeasurableFunc`, evaluation measurability, SMCC currying measurable equivalence `curryEquiv`, adjunction unit `tensorUnit`, graph maps `graphMap` and `graphToPi`, and non-countable generation on `MeasurableFunc ℝ ℝ`.
4. Measurable atoms, `IsAtomSeparated`, `IsAtomUnseparated`, and the generating $\pi$-system `separatedCylinders`.
5. Halmos thick-subset measure transfer from `X → Y` to `MeasurableFunc X Y` when `[MeasurableSingletonClass X]` and `[Nonempty Y]`, with pushforward recovery, finiteness, probability preservation, uniqueness, and concrete nontrivial witnesses.

**Main definitions**

- `MeasurableSpace.tensorProd`, `MeasurableSpace.TensorProd`, `MeasurableSpace.TensorProd.toProdEquiv`, `MeasurableSpace.TensorProd.sliceLeft`, `MeasurableSpace.TensorProd.sliceRight`, `MeasurableSpace.TensorProd.map`, `MeasurableSpace.TensorProd.assoc`, `MeasurableSpace.TensorProd.comm`, `MeasurableSpace.TensorProd.leftUnitor`, `MeasurableSpace.TensorProd.rightUnitor`
- `MeasurableSpace.MeasurableFunc`, `MeasurableSpace.MeasurableFunc.toSubtypeEquiv`, `MeasurableSpace.MeasurableFunc.evalAt`, `MeasurableSpace.MeasurableFunc.curryEquiv`, `MeasurableSpace.MeasurableFunc.tensorUnit`, `MeasurableSpace.MeasurableFunc.graphMap`, `MeasurableSpace.MeasurableFunc.graphToPi`
- `MeasurableSpace.IsAtomSeparated`, `MeasurableSpace.IsAtomUnseparated`, `MeasurableSpace.separatedCylinders`, `MeasureTheory.Measure.toMeasurableFunc`

**Main results**

- `MeasurableSpace.measurable_iff_comp_of_coinduced`, `MeasurableSpace.measurable_iff_comp_of_induced`, `MeasurableSpace.measurableSet_tensorProd_iff`, `MeasurableSpace.measurable_of_tensorProd_iff`, `MeasurableSpace.prod_le_tensorProd`, `MeasurableSpace.TensorProd.pentagon`, `MeasurableSpace.TensorProd.triangle`, `MeasurableSpace.TensorProd.hexagon`, `MeasurableSpace.TensorProd.comm_comm`
- `MeasurableSpace.measurableSet_tensorProd_diag_image`, `MeasurableSpace.not_countablyGenerated_tensorProd_real`, `MeasurableSpace.prod_lt_tensorProd_real`, `MeasurableSpace.not_measurable_diag_tensorProd_real`
- `MeasurableSpace.MeasurableFunc.measurable_toMeasurableFunc_iff`, `MeasurableSpace.MeasurableFunc.comap_coe_eq`, `MeasurableSpace.MeasurableFunc.measurable_eval`, `MeasurableSpace.not_countablyGenerated_measurableFunc_real`
- `MeasurableSpace.isAtomSeparated_iff_measurableAtom`, `MeasurableSpace.isAtomSeparated_iff_injOn_measurableAtom`, `MeasurableSpace.isPiSystem_separatedCylinders`, `MeasurableSpace.generateFrom_separatedCylinders`
- `MeasureTheory.exists_countable_coord_support_of_measurableSet_pi`, `MeasureTheory.exists_measurable_mem_of_measurableSet_pi`, `MeasureTheory.isThickSubset_measurableFunc`, `MeasureTheory.Measure.map_coe_toMeasurableFunc`, `MeasureTheory.Measure.toMeasurableFunc_unique`
- `MeasurableSpace.isAtomSeparated_bool_univ`, `MeasurableSpace.not_isAtomSeparated_bot_bool_univ`, `MeasurableSpace.isAtomUnseparated_bot_bool_univ`, `MeasureTheory.exists_nonDirac_toMeasurableFunc_prob_real`

**Literature-linked results**

- *theorem, close match* — Symmetric monoidal coherence for TensorProd, strict inclusion ℝ × ℝ &lt; ℝ ⊗ ℝ with non-measurability of the diagonal map (reflecting Aumann's impossibility of Borel evaluation on ℝ^ℝ), and outer-measure thickness of MeasurableFunc inside the product space. (13 declarations; Aumann 1961; Heunen, Kammar, Staton & Yang 2017; Bogachev 2007)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Aumann 1961](https://doi.org/10.1215/ijm/1255631584), *Borel structures for function spaces*; [Heunen, Kammar, Staton & Yang 2017](https://doi.org/10.1109/lics.2017.8005137), *A convenient category for higher-order probability theory*


### Universally Measurable Sets, the Universal $\sigma$-Algebra, and Unique Measure Extension

`PaperLib.MeasureTheory.MeasurableSpace.UniversallyMeasurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/MeasurableSpace/UniversallyMeasurable.lean) · 46 public theorems · 3 definitions · 619 lines

This module develops universally measurable subsets (`MeasureTheory.UniversallyMeasurableSet`) and the universal $\sigma$-algebra (`MeasurableSpace.universallyMeasurable`, $\mathcal{M}^{\mathrm{u}}$) on an arbitrary measurable space $(X, \mathcal{M})$, establishing:

- The $\sigma$-algebra closure laws of `MeasureTheory.UniversallyMeasurableSet`, the inclusion $\mathcal{M} \le \mathcal{M}^{\mathrm{u}}$, discrete/top collapse, and the lattice infimum representation $\mathcal{M}^{\mathrm{u}} = \bigsqcap_{\mu \text{ finite}} \mathcal{M}^{\mathrm{ae}(\mu)}$.
- The unconditional five-way measure-class equivalence (`MeasureTheory.universallyMeasurableSet_tfae`) showing that universal measurability coincides with $\mu$-null measurability across probability, finite, $\sigma$-finite, and $s$-finite measures on $(X, \mathcal{M})$ (including $X = \emptyset$).
- Contravariant pullback functoriality along measurable maps (`MeasureTheory.UniversallyMeasurableSet.preimage`, `Measurable.universallyMeasurable`) and idempotence $(\mathcal{M}^{\mathrm{u}})^{\mathrm{u}} = \mathcal{M}^{\mathrm{u}}$ (`MeasurableSpace.universallyMeasurable_idem`).
- Lusin's universal measurability theorem for analytic ($\boldsymbol{\Sigma}^1_1$) sets, co-analytic ($\boldsymbol{\Pi}^1_1$) sets, and sets in $\sigma(\boldsymbol{\Sigma}^1_1(X))$ on arbitrary Hausdorff spaces with `[OpensMeasurableSpace X]`.
- The canonical extension `MeasureTheory.Measure.toUniversallyMeasurable` of any $s$-finite measure $\mu$ to $(X, \mathcal{M}^{\mathrm{u}})$, preservation of finiteness and probability mass, and uniqueness (`MeasureTheory.eq_toUniversallyMeasurable_of_forall_measurableSet`, `MeasureTheory.existsUnique_measure_universallyMeasurable_extending`) proved via measurable null-envelope sandwiches $T \setminus N \subseteq S \subseteq T \cup N$.
- Explicit separation witnesses on the Euclidean real line $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ exhibiting the strict two-step hierarchy $\mathcal{B}(\mathbb{R}) < \mathcal{B}(\mathbb{R})^{\mathrm{u}} < \top$.

**Main declarations**

- `MeasureTheory.UniversallyMeasurableSet`, `MeasureTheory.universallyMeasurableSet_def`, `MeasureTheory.universallyMeasurableSet_iff`, `MeasurableSet.universallyMeasurableSet`, `MeasureTheory.UniversallyMeasurableSet.empty`, `MeasureTheory.UniversallyMeasurableSet.univ`, `MeasureTheory.UniversallyMeasurableSet.compl`, `MeasureTheory.UniversallyMeasurableSet.of_compl`, `MeasureTheory.UniversallyMeasurableSet.compl_iff`, `MeasureTheory.UniversallyMeasurableSet.inter`, `MeasureTheory.UniversallyMeasurableSet.union`, `MeasureTheory.UniversallyMeasurableSet.diff`, `MeasureTheory.UniversallyMeasurableSet.symmDiff`, `MeasureTheory.UniversallyMeasurableSet.iUnion`, `MeasureTheory.UniversallyMeasurableSet.iInter`: universally measurable sets and $\sigma$-algebra closure laws.
- `MeasurableSpace.universallyMeasurable`, `MeasurableSpace.universallyMeasurable_def`, `MeasurableSpace.measurableSet_universallyMeasurable_iff`, `MeasurableSpace.le_universallyMeasurable`, `MeasurableSpace.universallyMeasurable_eq_iInf_eventuallyMeasurableSpace`, `MeasurableSpace.universallyMeasurable_eq_top_of_discreteMeasurableSpace`, `MeasurableSpace.universallyMeasurable_top`, `MeasurableSpace.universallyMeasurable_idem`: the universal $\sigma$-algebra $\mathcal{M}^{\mathrm{u}}$, its lattice infimum identity, discrete collapse, and idempotence.
- `MeasureTheory.UniversallyMeasurableSet.nullMeasurableSet`, `MeasureTheory.universallyMeasurableSet_iff_forall_isProbabilityMeasure`, `MeasureTheory.universallyMeasurableSet_iff_forall_sigmaFinite`, `MeasureTheory.universallyMeasurableSet_iff_forall_sFinite`, `MeasureTheory.universallyMeasurableSet_tfae`: unconditional equivalence across probability, finite, $\sigma$-finite, and $s$-finite measures.
- `MeasureTheory.UniversallyMeasurableSet.preimage`, `Measurable.universallyMeasurable`: measurable pullback functoriality.
- `MeasureTheory.AnalyticSet.universallyMeasurableSet`, `MeasureTheory.IsCoanalyticSet.universallyMeasurableSet`, `MeasureTheory.generateFrom_analyticSet_le_universallyMeasurable`, `MeasureTheory.universallyMeasurableSet_of_generateFrom_analyticSet`: Lusin's universal measurability for analytic, co-analytic, and $\sigma(\boldsymbol{\Sigma}^1_1)$-measurable sets.
- `MeasureTheory.universallyMeasurable_le_nullMeasurableSpace`, `MeasureTheory.Measure.toUniversallyMeasurable`, `MeasureTheory.toUniversallyMeasurable_def`, `MeasureTheory.toUniversallyMeasurable_apply_of_universallyMeasurableSet`, `MeasureTheory.toUniversallyMeasurable_apply_of_measurableSet`, `MeasureTheory.toUniversallyMeasurable_apply`, `MeasureTheory.trim_toUniversallyMeasurable`, `MeasureTheory.isFiniteMeasure_toUniversallyMeasurable`, `MeasureTheory.isProbabilityMeasure_toUniversallyMeasurable`, `MeasureTheory.eq_toUniversallyMeasurable_of_forall_measurableSet`, `MeasureTheory.existsUnique_measure_universallyMeasurable_extending`: canonical universal measure extension and unique extension theorem for $s$-finite measures.
- `MeasureTheory.exists_not_universallyMeasurableSet_real`, `MeasureTheory.universallyMeasurable_real_lt_top`, `MeasureTheory.exists_analyticSet_not_measurableSet_real`, `MeasureTheory.exists_universallyMeasurableSet_not_measurableSet_real`, `MeasureTheory.borel_lt_universallyMeasurable_real`, `MeasureTheory.exists_nontrivial_strict_universallyMeasurable_hierarchy`: strict two-step separation $\mathcal{B}(\mathbb{R}) < \mathcal{B}(\mathbb{R})^{\mathrm{u}} < \top$.

**Literature-linked results**

- *theorem, exact match* — Equivalence of universal measurability across probability, finite, σ-finite, s-finite, and arbitrary measures, idempotence of universal completion, Lusin's theorem that Suslin/analytic and coanalytic sets are universally measurable, and strict hierarchy Borel(ℝ) &lt; Univ(ℝ) &lt; 𝒫(ℝ). (12 declarations; Lusin 1930; Kechris 1995; Cohn 2013; Dellacherie & Meyer 1978)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Lusin 1930](https://doi.org/10.14463/gbv:1022482815), *Leçons sur les ensembles analytiques et leurs applications*


