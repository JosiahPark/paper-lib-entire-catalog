# Contextuality

Area `PaperLib.Probability.Contextuality` of DeepMind's PaperLib: 4 modules, 166 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | CbD Foundations: Content-Context Families, Couplings, and Contextuality Degree |
| `Cyclic` | 41 | CbD Cyclic Binary Systems, Kujala--Dzhafarov Parity Criterion, and Rank-2 Systems |
| `CyclicMarkov` | 4 | CbD Cyclic Markov-Gluing Upper Bound and Anti-Periodic PR-Box Cycle |
| `Deterministic` | 56 | CbD Deterministic Systems, Epistemic Mixtures, and Context Refinement |

### CbD Foundations: Content-Context Families, Couplings, and Contextuality Degree

`PaperLib.Probability.Contextuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Contextuality/Basic.lean) · 65 public theorems · 25 definitions · 1,419 lines

This module establishes the measure-theoretic foundations of Contextuality-by-Default (CbD) on arbitrary measurable outcome spaces. A *content-context family* (`ContentContextFamily`) consists of a set of contents `Q`, a set of contexts `C`, an incidence relation `inc : Q → C → Prop`, and a within-context joint probability distribution `law c` for the bunch of contents measured in each context `c`.

**Main declarations**

- `ProbabilityTheory.ContentContextFamily`, `ContentContextFamily.VarIndex`, `ContentContextFamily.contextProj`, `ContentContextFamily.marginal`, `ContentContextFamily.IsConsistentlyConnected`: content-context families, context projections, within-context single-content marginals, and consistent connectedness.
- `ProbabilityTheory.couplingDist`, `couplingDist_eq_tvDist_div_two`, `couplingDist_eq_zero_iff`, `couplingDist_triangle`: pairwise coupling disagreement distance and metric properties via Dobrushin's maximal coupling theorem.
- `ProbabilityTheory.boolProbMeasure`, `couplingDist_bool_eq_abs`, `ProbabilityTheory.binaryMaxCoupling`, `eq_binaryMaxCoupling_of_measureReal_compl_diagonal_eq`: explicit dichotomous (`Bool`) maximal coupling and its uniqueness.
- `ContentContextFamily.IsFamilyCoupling`, `ContentContextFamily.FamilyCoupling`, `ContentContextFamily.indepCoupling`, `ContentContextFamily.pairSubcoupling`, `ContentContextFamily.pairDisagreement`: family couplings, independent existence, pairwise subcouplings, and disagreement probabilities.
- `ContentContextFamily.IsPairwiseMaximalCoupling`, `ContentContextFamily.IsNoncontextual`, `ContentContextFamily.IsContextual`, `ContentContextFamily.ContentPair`, `ContentContextFamily.totalPairDisagreement`, `ContentContextFamily.minTotalDisagreement`, `ContentContextFamily.sumIsolatedDist`, `ContentContextFamily.contextualityDegree`: noncontextuality, contextuality degree, and exact optimality characterizations.
- `ContentContextFamily.exists_minimizer_totalPairDisagreement`, `ContentContextFamily.isNoncontextual_iff_contextualityDegree_eq_zero`, `ContentContextFamily.isContextual_iff_contextualityDegree_pos`: finite-outcome compactness and exact attainment of the contextuality degree.
- `ContentContextFamily.isNoncontextual_iff_exists_global_joint`: equivalence between noncontextuality and a global joint distribution over contents for consistently connected families.
- `ProbabilityTheory.exists_isConsistentlyConnected_isNoncontextual`, `ProbabilityTheory.exists_not_isConsistentlyConnected_isNoncontextual`: concrete 2-content 2-context binary witnesses illustrating both consistently and inconsistently connected noncontextual families.

**Sources**: [Dzhafarov & Kujala 2016](https://doi.org/10.1016/j.jmp.2016.04.010), *Context–content systems of random variables: The Contextuality-by-Default theory*; [Dobrushin 1970](https://doi.org/10.1137/1115049), *Prescribing a System of Random Variables by Conditional Distributions*; [Abramsky & Brandenburger 2011](https://doi.org/10.1088/1367-2630/13/11/113036), *The sheaf-theoretic structure of non-locality and contextuality*


### CbD Cyclic Binary Systems, Kujala--Dzhafarov Parity Criterion, and Rank-2 Systems

`PaperLib.Probability.Contextuality.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Contextuality/Cyclic.lean) · 41 public theorems · 16 definitions · 1,398 lines

This module develops the Contextuality-by-Default (CbD) theory of cyclic binary systems of arbitrary rank `n ≥ 2` on `ZMod n`, where each context `j : ZMod n` jointly measures the pair of dichotomous (`Bool`) contents `(j, j + 1)` with numeric values `true ↦ +1` and `false ↦ -1`.

**Main declarations**

- `ProbabilityTheory.cyclicInc`, `ProbabilityTheory.cyclicSystem`, `ProbabilityTheory.cyclicCanonicalPairs`: cyclic binary content-context families of rank `n` on `ZMod n` and their canonical connection pairs `(i, i - 1)` for each shared content `i`.
- `ProbabilityTheory.cyclicSign`, `ProbabilityTheory.cyclicMarginalExp`, `ProbabilityTheory.cyclicPairCorr`, `ProbabilityTheory.cyclicShiftIndex`, `ProbabilityTheory.cyclicShiftIndex_eq_two_mul_sumIsolatedDist`: `±1` spin coding, marginal expectations, pairwise within-context correlations, and the expectation-shift index `s₀`, proved equal to `2 * sumIsolatedDist`.
- `ProbabilityTheory.IsOddParitySign`, `ProbabilityTheory.oddParitySignedSum`, `ProbabilityTheory.cyclic_parity_bound`, `ProbabilityTheory.two_mul_contextualityDegree_cyclic_ge`, `ProbabilityTheory.cyclic_noncontextual_parity_ineq`: the Kujala--Dzhafarov odd-parity correlation inequality, lower bound on twice the contextuality degree, and necessary noncontextuality criterion.
- `ProbabilityTheory.cyclic_isNoncontextual_iff_contextualityDegree_eq_zero`, `ProbabilityTheory.cyclic_isContextual_iff_contextualityDegree_pos`: exact characterization of noncontextuality and contextuality on cyclic binary systems via `contextualityDegree`.
- `ProbabilityTheory.cyclicRankTwo_minTotalDisagreement_eq`, `ProbabilityTheory.cyclicRankTwo_contextualityDegree_eq`, `ProbabilityTheory.cyclicRankTwo_isContextual_iff`: closed-form rank-2 (`ZMod 2`) characterization of minimum total disagreement, contextuality degree, and contextuality.

**Sources**: [Kujala & Dzhafarov 2015](https://doi.org/10.1007/s10701-015-9964-8), *Proof of a Conjecture on Contextuality in Cyclic Systems with Binary Variables*; [Dzhafarov, Kujala & Cervantes 2020](https://doi.org/10.1103/physreva.101.042119), *Contextuality and noncontextuality measures and generalized Bell inequalities for cyclic systems*; [Dzhafarov & Kujala 2016](https://doi.org/10.1016/j.jmp.2016.04.010), *Context–content systems of random variables: The Contextuality-by-Default theory*


### CbD Cyclic Markov-Gluing Upper Bound and Anti-Periodic PR-Box Cycle

`PaperLib.Probability.Contextuality.CyclicMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Contextuality/CyclicMarkov.lean) · 4 public theorems · 9 definitions · 891 lines

This module establishes the sharp universal Markov-gluing upper bound on the contextuality degree of cyclic binary content-context families of rank `n ≥ 2` on `ZMod n` and proves exact saturation `contextualityDegree = 1` by the canonical anti-periodic Popescu--Rohrlich / Liar cycle.

**Main declarations**

- `ProbabilityTheory.cyclic_contextualityDegree_le`, `ProbabilityTheory.cyclic_contextualityDegree_le_one`: sharp Markov-gluing upper bound `contextualityDegree ≤ 1 - couplingDist (marginal k₀ k₀) (marginal k₀ (k₀ - 1))` (`≤ 1`) for every cyclic binary system of rank `n ≥ 2`.
- `ProbabilityTheory.cyclicPRBoxLaws`, `ProbabilityTheory.cyclicPRBox`, `ProbabilityTheory.cyclicPRBox_contextualityDegree_eq`, `ProbabilityTheory.cyclicPRBox_isContextual`: canonical anti-periodic Popescu--Rohrlich / Liar cycle of rank `n ≥ 2` and proof that it attains `contextualityDegree = 1` and is contextual.

**Sources**: [Barrett, Linden, Massar et al. 2005](https://doi.org/10.1103/physreva.71.022101), *Nonlocal correlations as an information-theoretic resource*; [Kujala & Dzhafarov 2015](https://doi.org/10.1007/s10701-015-9964-8), *Proof of a Conjecture on Contextuality in Cyclic Systems with Binary Variables*; [Dzhafarov, Kujala & Cervantes 2020](https://doi.org/10.1103/physreva.101.042119), *Contextuality and noncontextuality measures and generalized Bell inequalities for cyclic systems*


### CbD Deterministic Systems, Epistemic Mixtures, and Context Refinement

`PaperLib.Probability.Contextuality.Deterministic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Contextuality/Deterministic.lean) · 56 public theorems · 22 definitions · 1,452 lines

This module develops deterministic content-context families, epistemic (convex) mixtures, and context refinement by irrelevant concomitants in Contextuality-by-Default (CbD) theory.

**Main declarations**

- `ProbabilityTheory.couplingDist_dirac_dirac`: exact coupling distance between point masses.
- `ContentContextFamily.IsDeterministic`, `ContentContextFamily.deterministicFamily`, `ContentContextFamily.diracFamilyCoupling`: deterministic content-context families, canonical Dirac family couplings, uniqueness under countable contents and contexts, and noncontextuality.
- `ProbabilityTheory.probMixture`, `ContentContextFamily.epistemicMixture`, `ContentContextFamily.mixtureCoupling`: finite convex mixtures of probability measures and content-context families, subadditivity of isolated and minimum disagreement, closure of consistently connected noncontextuality, and the counterexample showing that mixtures of inconsistently connected deterministic families can be contextual with contextuality degree `1`.
- `ContentContextFamily.refine`, `ContentContextFamily.IsIrrelevanceCoupling`, `ContentContextFamily.replicateCoupling`, `ContentContextFamily.sliceCoupling`, `ContentContextFamily.sliceCouplingFun`: context refinement by concomitant labels, replication and slice couplings, invariance of noncontextuality, comparison of i.i.d. and identical-copy couplings for repeated observations, and quadratic scaling of the contextuality degree under finite refinement.

**Sources**: [Dzhafarov & Kujala 2016](https://doi.org/10.1016/j.jmp.2016.04.010), *Context–content systems of random variables: The Contextuality-by-Default theory*; [Abramsky & Brandenburger 2011](https://doi.org/10.1088/1367-2630/13/11/113036), *The sheaf-theoretic structure of non-locality and contextuality*; [Acín, Fritz, Leverrier & Sainz 2015](https://doi.org/10.1007/s00220-014-2260-1), *A Combinatorial Approach to Nonlocality and Contextuality*


