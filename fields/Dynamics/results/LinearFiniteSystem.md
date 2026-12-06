# Linear Finite System

Area `PaperLib.Dynamics.LinearFiniteSystem` of DeepMind's PaperLib: 1 modules, 42 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LinearFiniteSystem` | 42 | Linear Finite Dynamical Systems: Transition Digraphs, Cycle Submodules, and Trajectory Termination |

### Linear Finite Dynamical Systems: Transition Digraphs, Cycle Submodules, and Trajectory Termination

`PaperLib.Dynamics.LinearFiniteSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearFiniteSystem.lean) · 42 public theorems · 7 definitions · 925 lines

This module develops the structural theory of discrete-time linear dynamical systems $x(t+1) = f(x(t))$ on finite-dimensional vector spaces (and matrix systems $w(t+1) = M w(t)$) over fields and finite fields:

1. **Transition digraphs and cycle submodules** (`Dynamics.transitionEdge`, `Dynamics.IsDirectedCycleAt`, `Dynamics.InTransitionCycle`, `Dynamics.inTransitionCycle_iff_exists_pow_eq`, `Matrix.transitionEdge`, `Matrix.InTransitionCycle`): the state transition digraph $\mathcal{G}_f$ with directed edges $f(v) = u$, simple directed cycles, and the periodic characterization of cycle vertices.
2. **Fitting range stabilization and Toledo's cycle-subspace dimension formula** (`Module.End.range_pow_finrank_succ`, `Module.End.ker_pow_finrank_succ`, `Module.End.isCompl_ker_range_pow_finrank`, `Module.End.cycleSubmodule`, `Module.End.pow_finrank_mem_cycleSubmodule`, `Module.End.mem_cycleSubmodule_iff_inTransitionCycle`, `Module.End.charpoly_eq_X_pow_mul_cycleRestrict_charpoly`, `Module.End.finrank_cycleSubmodule_eq_natDegree`, and `Matrix.*` counterparts): stabilization of range and kernel powers at $\dim_K V$, finite-step entry into the cycle submodule, coincidence of the cycle set with $\mathrm{range}(f^{\dim_K V})$ over finite fields, and Toledo's formula $\dim_K(\mathbb{C}_f) = \deg(f_A)$ whenever $P_f(\lambda) = \lambda^k f_A(\lambda)$ with $f_A(0) \ne 0$.
3. **Nilpotent termination and eventually constant trajectories** (`isNilpotent_iff_exists_pos_pow_eq_zero`, `Module.End.nilpotent_tfae`, `Matrix.nilpotent_tfae`, `Module.End.eventually_const_trajectory_iff_minpoly_dvd`, `Module.End.eventually_const_trajectory_iff_isNilpotent_or_minpoly_eq`, `Module.End.eventually_const_trajectory_iff_of_not_isNilpotent`, `Module.End.eventually_const_on_invtSubmodule_iff`, and `Matrix.*` counterparts): three-way nilpotent termination equivalence and minimal-polynomial characterizations of eventually constant trajectories.
4. **Finite-field witnesses** (`Matrix.zero_fin_two_zmod_witness`, `Matrix.cycle_fin_two_zmod_three_witness`): concrete finite-field witnesses illustrating the nilpotent branch of trajectory termination and full-dimensional cycle subspaces.

**Main declarations**

- `Dynamics.transitionEdge`, `Dynamics.IsDirectedCycleAt`, `Dynamics.InTransitionCycle`, `Dynamics.inTransitionCycle_iff_exists_pow_eq`, `Matrix.transitionEdge`, `Matrix.InTransitionCycle`, `Matrix.inTransitionCycle_iff_exists_pow_eq`
- `Module.End.range_pow_finrank_succ`, `Module.End.ker_pow_finrank_succ`, `Module.End.isCompl_ker_range_pow_finrank`, `Module.End.cycleSubmodule`, `Module.End.pow_finrank_mem_cycleSubmodule`, `Module.End.pow_mem_cycleSubmodule_of_le`, `Module.End.mem_cycleSubmodule_iff_inTransitionCycle`, `Module.End.charpoly_eq_X_pow_mul_cycleRestrict_charpoly`, `Module.End.finrank_cycleSubmodule_eq_natDegree`
- `Matrix.cycleSubmodule`, `Matrix.pow_card_mem_cycleSubmodule`, `Matrix.pow_mem_cycleSubmodule_of_le`, `Matrix.mem_cycleSubmodule_iff_inTransitionCycle`, `Matrix.finrank_cycleSubmodule_eq_natDegree`
- `isNilpotent_iff_exists_pos_pow_eq_zero`, `Module.End.nilpotent_tfae`, `Matrix.nilpotent_tfae`, `Module.End.eventually_const_trajectory_iff_minpoly_dvd`, `Module.End.eventually_const_trajectory_iff_isNilpotent_or_minpoly_eq`, `Module.End.eventually_const_trajectory_iff_of_not_isNilpotent`, `Module.End.eventually_const_on_invtSubmodule_iff`, `Matrix.eventually_const_trajectory_iff_minpoly_dvd`, `Matrix.eventually_const_trajectory_iff_isNilpotent_or_minpoly_eq`, `Matrix.eventually_const_trajectory_iff_of_not_isNilpotent`
- `Matrix.zero_fin_two_zmod_witness`, `Matrix.cycle_fin_two_zmod_three_witness`

**Literature-linked results**

- *theorem, exact match* — Dimension formula for the cycle submodule and exact minimal-polynomial characterization of eventually constant trajectories in linear finite dynamical systems. (4 declarations; Hernández Toledo 2005; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and Their Applications*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hernández Toledo 2005](https://doi.org/10.1081/agb-200066211), *Linear Finite Dynamical Systems*


