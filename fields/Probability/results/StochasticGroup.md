# Stochastic Group

Area `PaperLib.Probability.StochasticGroup` of DeepMind's PaperLib: 2 modules, 82 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | The Stochastic Matrix Lie Group and Poole's Affine Group Isomorphism |
| `StandardSemigroup` | 45 | Finite-State Standard Matrix Semigroups, Brémaud's Theorem, and Time Reversal |

### The Stochastic Matrix Lie Group and Poole's Affine Group Isomorphism

`PaperLib.Probability.StochasticGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGroup/Basic.lean) · 37 public theorems · 11 definitions · 674 lines

This module formalizes the stochastic matrix group $S(S, \mathbb{R}) \le \mathrm{GL}_S(\mathbb{R})$ of nonsingular real matrices with row sums equal to $1$ (Poole 1995), the generalized doubly-stochastic matrix group $\Omega^1(S, \mathbb{R}) \cap \mathrm{GL}_S(\mathbb{R})$ (Mourad 2004), their closedness in $\mathrm{GL}_S(\mathbb{R})$ and Lie-algebra characterizations via matrix exponential lines, the failure of entrywise nonnegativity under inversion in $S(2, \mathbb{R})$, and Poole's topological group isomorphism $S(n + 1, \mathbb{R}) \simeq \mathrm{Aff}_n(\mathbb{R})$ with the real affine matrix subgroup.

**Main declarations**

- `Matrix.stochasticGroup`, `Matrix.mem_stochasticGroup_iff`, `Matrix.mem_stochasticGroup_iff_mulVec_one`, `Matrix.isClosed_stochasticGroup`, `Matrix.forall_exp_smul_mem_stochasticGroup_iff`.
- `Matrix.doublyStochasticGroup`, `Matrix.mem_doublyStochasticGroup_iff`, `Matrix.doublyStochasticGroup_le_stochasticGroup`, `Matrix.isClosed_doublyStochasticGroup`, `Matrix.forall_exp_smul_mem_doublyStochasticGroup_iff`.
- `Matrix.expFlipUnitFinTwo`, `Matrix.expFlipUnitFinTwo_mem_doublyStochasticGroup`, `Matrix.isStochasticMatrix_coe_expFlipUnitFinTwo_one`, `Matrix.coe_expFlipUnitFinTwo_inv_one_apply_lt_zero`, `Matrix.exists_mem_stochasticGroup_isStochasticMatrix_and_neg_inv_entry`, `Matrix.doublyStochasticGroup_lt_stochasticGroup_fin_two`.
- `Matrix.realAffineSubgroup`, `Matrix.mem_realAffineSubgroup_iff`, `Matrix.isClosed_realAffineSubgroup`, `Matrix.pooleBasisGL`, `Matrix.stochasticGroupContinuousMulEquivAffine`.

**Literature-linked results**

- *theorem, close match* — Closedness in GL_n(ℝ), zero-row-sum Lie-algebra exponential characterizations, nonnegativity failure under inversion, and affine group isomorphism properties. (37 declarations; Mourad 2004; Kingman 1962; Davies 2010)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Seneta 1981](https://doi.org/10.1007/0-387-32792-4), *Non-negative Matrices and Markov Chains*; [Mourad 2004](https://doi.org/10.1080/0308108031000140687), *On a Lie-theoretic approach to generalized doubly stochastic matrices and applications*; [Davies 2010](https://doi.org/10.1214/ejp.v15-733), *Embeddable Markov Matrices*; [Kingman 1962](https://doi.org/10.1007/bf00531768), *The imbedding problem for finite Markov chains*


### Finite-State Standard Matrix Semigroups, Brémaud's Theorem, and Time Reversal

`PaperLib.Probability.StochasticGroup.StandardSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticGroup/StandardSemigroup.lean) · 45 public theorems · 10 definitions · 864 lines

Flags: 2 formalization caveats

This module establishes the Banach–Lie generator theory and probabilistic classification of finite-state standard matrix semigroups and standard stochastic semigroups:

1. **Standard matrix semigroups (`existsUnique_generator_of_standard_matrix_semigroup`)**: any family $P : \mathbb{R} \to M_S(\mathbb{R})$ on a finite state space $S$ satisfying $P(0) = I_S$, $P(s + t) = P(s) P(t)$ for $s, t \ge 0$, and $\lim_{t \to 0^+} P(t) = I_S$ consists entirely of invertible matrices for $t \ge 0$, extends uniquely to a continuous one-parameter subgroup $\widetilde{P} : (\mathbb{R}, +) \to \mathrm{GL}_S(\mathbb{R})$ via $\widetilde{P}(-t) = P(t)^{-1}$, and satisfies $P(t) = \exp(t Q)$ for a unique $Q \in M_S(\mathbb{R})$.
2. **Brémaud's theorem (`isStandardStochasticSemigroup_iff_exists_generator`)**: finite-state standard stochastic semigroups `ProbabilityTheory.IsStandardStochasticSemigroup` stand in exact bijection with conservative Metzler rate matrices `Matrix.IsMarkovGenerator`, satisfy Forward and Backward Kolmogorov differential equations and Jacobi's positive-determinant identity $\det(P(t)) = \exp(t\,\mathrm{tr}(Q)) > 0$, and extend to continuous one-parameter subgroups of `Matrix.stochasticGroup S` and `Matrix.realAffineSubgroup n`.
3. **Time reversal and detailed balance (`ProbabilityTheory.timeReversedGenerator`)**: for a strictly positive vector $\pi$ with $\pi^\top Q = 0$, $Q^*_{ij} = (\pi_j / \pi_i) Q_{ji}$ is a Markov generator satisfying $\pi_i \exp(t Q^*)_{ij} = \pi_j \exp(t Q)_{ji}$, with $Q^* = Q$ iff detailed balance $\pi_i Q_{ij} = \pi_j Q_{ji}$ holds.

**Main declarations**

- `ProbabilityTheory.IsStandardStochasticSemigroup`, `ProbabilityTheory.IsStandardStochasticSemigroup.isMatrixTransitionSemigroup`, `ProbabilityTheory.isStandardStochasticSemigroup_iff_isMatrixTransitionSemigroup_and_tendsto`.
- `ProbabilityTheory.isUnit_of_standard_matrix_semigroup`, `ProbabilityTheory.existsUnique_extension_of_standard_matrix_semigroup`, `ProbabilityTheory.existsUnique_generator_of_standard_matrix_semigroup`.
- `ProbabilityTheory.existsUnique_isMarkovGenerator_of_isStandardStochasticSemigroup`, `ProbabilityTheory.isStandardStochasticSemigroup_iff_exists_generator`, `ProbabilityTheory.standardSemigroupGenerator`, `ProbabilityTheory.hasDerivWithinAt_forward_of_isStandardStochasticSemigroup`, `ProbabilityTheory.hasDerivWithinAt_backward_of_isStandardStochasticSemigroup`, `ProbabilityTheory.det_of_isStandardStochasticSemigroup`, `ProbabilityTheory.standardSemigroupOneParameterSubgroup`, `ProbabilityTheory.standardSemigroupAffineOneParameterSubgroup`.
- `ProbabilityTheory.timeReversedGenerator`, `ProbabilityTheory.isMarkovGenerator_timeReversedGenerator`, `ProbabilityTheory.mul_exp_smul_timeReversedGenerator`, `ProbabilityTheory.timeReversedGenerator_eq_self_iff`, `ProbabilityTheory.forall_exp_smul_detailedBalance_iff`, `ProbabilityTheory.cycleGeneratorFinThree`, `ProbabilityTheory.timeReversedGenerator_cycleGeneratorFinThree_ne`.

**Literature-linked results**

- *theorem, close match* — Generator existence and uniqueness for standard matrix semigroups, invertible extension to ℝ, right-continuity sharpness, and detailed-balance reversibility. (45 declarations; Kingman 1962; Johansen 1974; Davies 2010; Diaconis & Saloff-Coste 1993)

**Sources**: [Brémaud 1999](https://doi.org/10.1007/978-1-4757-3124-8), *Markov Chains*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Keilson 1979](https://doi.org/10.1007/978-1-4612-6200-8), *Markov Chain Models — Rarity and Exponentiality*; [Kingman 1962](https://doi.org/10.1007/bf00531768), *The imbedding problem for finite Markov chains*; [Diaconis & Saloff-Coste 1993](https://doi.org/10.1214/aoap/1177005359), *Comparison Theorems for Reversible Markov Chains*; [Johansen 1974](https://doi.org/10.1112/jlms/s2-8.2.345), *Some Results on the Imbedding Problem for Finite Markov Chains*; [Davies 2010](https://doi.org/10.1214/ejp.v15-733), *Embeddable Markov Matrices*


