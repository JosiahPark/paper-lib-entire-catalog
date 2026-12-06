# Cross Entropy

Area `PaperLib.Optimization.CrossEntropy` of DeepMind's PaperLib: 1 modules, 84 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bernoulli` | 84 | Bernoulli Cross-Entropy Optimization, Smoothed Parameter Dynamics, and Elite Slices |

### Bernoulli Cross-Entropy Optimization, Smoothed Parameter Dynamics, and Elite Slices

`PaperLib.Optimization.CrossEntropy.Bernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CrossEntropy/Bernoulli.lean) · 84 public theorems · 14 definitions · 1,140 lines

Flags: 2 formalization caveats

Reusable foundations for discrete combinatorial Cross-Entropy optimization under product Bernoulli sampling on `ι → Bool`:

1. **Product Bernoulli distributions**: `bernoulliProdWeight` with unconditional normalization `∑ x, bernoulliProdWeight v x = 1`, marginals, expected Hamming weight, `bernoulliProdMeasure`, `PMF.ofFintype` bridge `bernoulliProdPMF`, and KL tensorization via `InformationTheory.binaryKL` and `klDiv_pi_eq_sum`.
2. **Weighted elite empirical mean and maximum likelihood**: `eliteWeightSum`, `eliteMean` with `[0, 1]` and `(0, 1)` characterizations and exact Hamming-cardinality conservation, `IsSupportedProb` boundary support, `bernoulliCoordLogLik_le_self` (equality iff `q = p`), exact `binaryKL` / `klDiv` bridges for `bernoulliLogLik`, and unique global maximization on both `(0, 1)^ι` and the boundary-inclusive supported unit box.
3. **Smoothed parameter trajectories**: `smoothUpdate`, `smoothTrajectory`, `[0, 1]^ι` invariance, `(0, 1)^ι` interior persistence and non-finite-termination for `α < 1`, cardinality conservation, geometric contraction toward binary targets, and finite-time `ε`-binary convergence.
4. **Order-statistic elite slices vs. threshold level sets**: `eliteSliceIndices`, `eliteLevelSet`, slice inclusion in the cutoff level set, and equality under full selection or strict score gap.
5. **Nontrivial `Fin 3` / `Fin 4` witnesses**: interior unique Bernoulli MLE + KL optimality, boundary-degenerate `0`/`1` MLE + strict interior persistence (`α = 7 / 10`, `v₀ = 1 / 5`), and tie-breaking slice strict inclusion on `Fin 4`.

**Main declarations**

- `Optimization.CrossEntropy.bernoulliProdWeight`, `Optimization.CrossEntropy.sum_bernoulliProdWeight_eq_one`, `Optimization.CrossEntropy.sum_bernoulliProdWeight_ite`, `Optimization.CrossEntropy.expectedHammingWeight_bernoulliProdWeight`, `Optimization.CrossEntropy.bernoulliProdMeasure`, `Optimization.CrossEntropy.klDiv_bernoulliProdMeasure`, `Optimization.CrossEntropy.bernoulliProdPMF`.
- `Optimization.CrossEntropy.eliteWeightSum`, `Optimization.CrossEntropy.eliteMean`, `Optimization.CrossEntropy.sum_eliteMean_eq_of_card_eq`, `Optimization.CrossEntropy.IsSupportedProb`, `Optimization.CrossEntropy.bernoulliCoordLogLik`, `Optimization.CrossEntropy.bernoulliWeightedLogLik`, `Optimization.CrossEntropy.bernoulliLogLik`, `Optimization.CrossEntropy.bernoulliCoordLogLik_le_self`, `Optimization.CrossEntropy.bernoulliWeightedLogLik_eq_sum_coordLogLik`, `Optimization.CrossEntropy.bernoulliLogLik_eq_sub_sum_binaryKL`, `Optimization.CrossEntropy.isMaxOn_bernoulliLogLik_eliteMean`, `Optimization.CrossEntropy.eq_eliteMean_of_isMaxOn_bernoulliLogLik`, `Optimization.CrossEntropy.isMaxOn_sum_bernoulliCoordLogLik`, `Optimization.CrossEntropy.eq_of_isMaxOn_sum_bernoulliCoordLogLik`.
- `Optimization.CrossEntropy.smoothUpdate`, `Optimization.CrossEntropy.smoothTrajectory`, `PaperLib.UnitCommitment.IsUnitBoxVec.smoothUpdate`, `Optimization.CrossEntropy.isUnitBoxVec_smoothTrajectory`, `Optimization.CrossEntropy.smoothUpdate_mem_Ioo_of_lt_one`, `Optimization.CrossEntropy.smoothTrajectory_mem_Ioo_of_lt_one`, `Optimization.CrossEntropy.not_isBinaryVec_smoothTrajectory_of_lt_one`, `Optimization.CrossEntropy.sum_smoothTrajectory_eq`, `Optimization.CrossEntropy.smoothTrajectory_const_binary_dist_eq`, `Optimization.CrossEntropy.IsEpsBinary`, `Optimization.CrossEntropy.exists_isEpsBinary_smoothTrajectory_const`.
- `Optimization.CrossEntropy.eliteSliceIndices`, `Optimization.CrossEntropy.eliteLevelSet`, `Optimization.CrossEntropy.eliteSliceIndices_subset_eliteLevelSet`, `Optimization.CrossEntropy.eliteSliceIndices_eq_eliteLevelSet_of_strict`.
- `Optimization.CrossEntropy.witness_interior_bernoulli_mle_fin3`, `Optimization.CrossEntropy.witness_boundary_mle_and_interior_persistence`, `Optimization.CrossEntropy.witness_tie_breaking_slice_ssubset_fin4`.

**Sources**: [Rubinstein & Kroese 2004](https://doi.org/10.1007/978-1-4757-4321-0), *The Cross-Entropy Method*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [de Boer, Kroese, Mannor & Rubinstein 2005](https://doi.org/10.1007/s10479-005-5724-z), *A Tutorial on the Cross-Entropy Method*


