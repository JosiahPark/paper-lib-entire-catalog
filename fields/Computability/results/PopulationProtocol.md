# Population Protocol

Area `PaperLib.Computability.PopulationProtocol` of DeepMind's PaperLib: 1 modules, 94 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PopulationProtocol` | 94 | Population Protocols |

### Population Protocols

`PaperLib.Computability.PopulationProtocol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/PopulationProtocol.lean) · 94 public theorems · 15 definitions · 1,395 lines

This module formalizes the mathematical model of population protocols (Angluin–Aspnes–Diamadi–Fischer–Peralta), representing anonymous finite-state agents interacting pairwise under a globally fair asynchronous scheduler.

**Main declarations**

- `PopulationProtocol`, `PopulationProtocol.ext`: protocol structure with extensionality and constructor projection lemmas.
- `PopulationProtocol.configEquivFun`, `PopulationProtocol.card_eq_sum_configEquivFun`, `PopulationProtocol.step_iff_toFinsupp`, `PopulationProtocol.step_iff_configEquivFun`: configuration bridges between `Multiset Q`, `Q →₀ ℕ`, and `Q → ℕ`.
- `PopulationProtocol.Step`, `PopulationProtocol.Reachable`, `PopulationProtocol.IsTerminal`, `PopulationProtocol.Step.card_eq`, `PopulationProtocol.Reachable.card_eq`: single-step pairwise rewriting, reflexive-transitive reachability, population-size conservation, and terminal configurations.
- `PopulationProtocol.IsExecution`, `PopulationProtocol.IsFair`, `PopulationProtocol.isExecution_const_of_isTerminal`, `PopulationProtocol.isFair_const_of_isTerminal`, `PopulationProtocol.exists_isExecution`, `PopulationProtocol.exists_isFair_isExecution_of_finite`: execution trajectories (permitting stuttering at terminal configurations), global fairness, constant fair executions at terminal configurations, and existence of executions and fair executions.
- `PopulationProtocol.HasOutcome`, `PopulationProtocol.outcome`, `PopulationProtocol.IsStable`, `PopulationProtocol.ComputesOn`, `PopulationProtocol.Computes`: nonempty consensus outcomes (guarded against empty-multiset vacuity), partial outcome evaluation, stable configurations, and stable computation.
- `PopulationProtocol.exists_mem_of_isFair_of_invariant_of_reachable`, `PopulationProtocol.computesOn_of_invariant_target`, `PopulationProtocol.computes_of_invariant_target`: the Fairness Convergence Theorem for finite state spaces and the invariant-target sufficiency criterion for stable computation.
- `PopulationProtocol.orProtocol`, `PopulationProtocol.orProtocol_computes`, `PopulationProtocol.noopProtocol`, `PopulationProtocol.not_noopProtocol_computes_or`, `PopulationProtocol.exists_computes_nonconst_of_finite_nontrivial`, `PopulationProtocol.exists_not_computes_of_nontrivial`: concrete two-state positive and negative OR-broadcast witnesses and general nontriviality separations.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Angluin, Aspnes, Diamadi et al. 2006](https://doi.org/10.1007/s00446-005-0138-3), *Computation in networks of passively mobile finite-state sensors*; [Angluin, Aspnes, Eisenstat & Ruppert 2007](https://doi.org/10.1007/s00446-007-0040-2), *The computational power of population protocols*


