# Tree Measure

Area `PaperLib.Probability.TreeMeasure` of DeepMind's PaperLib: 1 modules, 65 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TreeMeasure` | 65 | Tree-Indexed Markov Path Measures on Sequence Spaces |

### Tree-Indexed Markov Path Measures on Sequence Spaces

`PaperLib.Probability.TreeMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeMeasure.lean) · 65 public theorems · 15 definitions · 1,140 lines

This module develops finite-word prefix calculus, word cylinders, the canonical prefix filtration, and Ionescu–Tulcea tree-indexed Markov path measures on one-sided sequence spaces `ℕ → α` over a finite nonempty alphabet `α`:

1. **Finite-word prefixes, word cylinders, and canonical prefix filtration**: `ProbabilityTheory.prefixList`, `ProbabilityTheory.wordCylinder`, `ProbabilityTheory.prefixFiltration`, and `ProbabilityTheory.borel_eq_pi_of_finite_discrete`, together with prefix length/truncation identities, length-level partitions, measurability, clopenness under discrete topology, strong measurability of prefix observables, generation of the full product σ-algebra `MeasurableSpace.pi`, and identification with `Filtration.piLE`.
2. **Tree-indexed Markov transition weights and path measures**: `ProbabilityTheory.wordWeight`, `ProbabilityTheory.wordPMF`, `ProbabilityTheory.iicToList`, `ProbabilityTheory.treeRootMeasure`, `ProbabilityTheory.treeStepKernel`, `ProbabilityTheory.treePathMeasure`, exact cylinder mass formulas (`ProbabilityTheory.treePathMeasure_wordCylinder`, `ProbabilityTheory.treePathMeasure_real_wordCylinder`), cylinder uniqueness (`ProbabilityTheory.eq_treePathMeasure_of_forall_wordCylinder`), finite-horizon expectations (`ProbabilityTheory.integral_comp_prefixList`), one-step set integrals (`ProbabilityTheory.setIntegral_wordCylinder_comp_prefixList_succ`), and one-step conditional expectations (`ProbabilityTheory.condExp_comp_prefixList_succ`).
3. **Concrete examples on `Fin 2`**: the fair Bernoulli tree measure (`ProbabilityTheory.fairBernoulliTreeMeasure`) with exact cylinder masses, identification with `Measure.infinitePi`, and cumulative count conditional expectation; and a path-dependent binary tree measure (`ProbabilityTheory.nonIIDTreeMeasure`) separating tree-indexed path measures from all product measures (`ProbabilityTheory.not_indepFun_nonIIDTreeMeasure_zero_one`, `ProbabilityTheory.nonIIDTreeMeasure_ne_infinitePi`).

**Main declarations**

- `ProbabilityTheory.prefixList`, `ProbabilityTheory.prefixList_def`, `ProbabilityTheory.length_prefixList`, `ProbabilityTheory.prefixList_zero`, `ProbabilityTheory.prefixList_succ`, `ProbabilityTheory.take_prefixList`.
- `ProbabilityTheory.wordCylinder`, `ProbabilityTheory.wordCylinder_def`, `ProbabilityTheory.mem_wordCylinder_iff`, `ProbabilityTheory.wordCylinder_nil`, `ProbabilityTheory.wordCylinder_append_singleton_subset`, `ProbabilityTheory.pairwise_disjoint_wordCylinder_of_length`, `ProbabilityTheory.iUnion_wordCylinder_length_eq_univ`, `ProbabilityTheory.wordCylinder_eq_biUnion_append_singleton`, `ProbabilityTheory.measurableSet_wordCylinder`, `ProbabilityTheory.isOpen_wordCylinder`, `ProbabilityTheory.isClosed_wordCylinder`.
- `ProbabilityTheory.prefixFiltration`, `ProbabilityTheory.prefixFiltration_zero`, `ProbabilityTheory.measurableSet_wordCylinder_prefixFiltration`, `ProbabilityTheory.stronglyMeasurable_comp_prefixList`, `ProbabilityTheory.iSup_prefixFiltration_eq_pi`, `ProbabilityTheory.prefixFiltration_succ_eq_piLE`, `ProbabilityTheory.borel_eq_pi_of_finite_discrete`.
- `ProbabilityTheory.wordLengthEquivFin`, `ProbabilityTheory.instFintypeWordOfLength`, `ProbabilityTheory.wordWeight`, `ProbabilityTheory.wordWeight_nil`, `ProbabilityTheory.wordWeight_append_singleton`, `ProbabilityTheory.wordWeight_nonneg`, `ProbabilityTheory.sum_wordWeight_length_eq_one`.
- `ProbabilityTheory.wordPMF`, `ProbabilityTheory.iicToList`, `ProbabilityTheory.treeRootMeasure`, `ProbabilityTheory.treeStepKernel`, `ProbabilityTheory.treePathMeasure`, `ProbabilityTheory.instIsProbabilityMeasure_treePathMeasure`, `ProbabilityTheory.treePathMeasure_wordCylinder`, `ProbabilityTheory.treePathMeasure_real_wordCylinder`, `ProbabilityTheory.eq_treePathMeasure_of_forall_wordCylinder`, `ProbabilityTheory.integral_comp_prefixList`, `ProbabilityTheory.condExp_comp_prefixList_succ`, `ProbabilityTheory.setIntegral_wordCylinder_comp_prefixList_succ`.
- `ProbabilityTheory.fairBernoulliTransition`, `ProbabilityTheory.fairBernoulliTreeMeasure`, `ProbabilityTheory.fairBernoulliTreeMeasure_wordCylinder`, `ProbabilityTheory.fairBernoulliTreeMeasure_eq_infinitePi`, `ProbabilityTheory.condExp_fairBernoulliTreeMeasure_count_succ`, `ProbabilityTheory.nonIIDTreeTransition`, `ProbabilityTheory.nonIIDTreeMeasure`, `ProbabilityTheory.not_indepFun_nonIIDTreeMeasure_zero_one`, `ProbabilityTheory.nonIIDTreeMeasure_ne_infinitePi`.

**Literature-linked results**

- *theorem, close match* — Finite-word cylinder sets, prefix filtrations, multiplicative word-transition weights, Ionescu-Tulcea tree path probability measures, and i.i.d. versus path-dependent binary tree witnesses. (70 declarations; Lyons 1990; Pemantle 1995)

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lyons 1990](https://doi.org/10.1214/aop/1176990730), *Random Walks and Percolation on Trees*; [Pemantle 1995](https://doi.org/10.1214/ss/1177010038), *Tree-Indexed Processes*


