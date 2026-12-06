# Linear Dynamics

Area `PaperLib.Dynamics.LinearDynamics` of DeepMind's PaperLib: 39 modules, 1,157 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainRecurrence/Basic` | 44 | Linear Dynamics: Neighborhood Chains, Perturbation Telescoping, and Permanence |
| `ChainRecurrence/Normed` | 38 | Linear Dynamics: Norm and Fréchet F-Norm `δ`-Chains and Proper Dilations |
| `ChainRecurrence/Submodule` | 22 | Linear Dynamics: Unique Chain Recurrent Class and the Chain Recurrent Submodule |
| `Chaos/Devaney` | 27 | Devaney Chaos, Contraction Obstructions, and the Godefroy--Shapiro Chaos Criterion |
| `Chaos/Distributional` | 22 | Distributional Chaos and Distributional Irregularity on Seminormed Spaces |
| `Chaos/Examples` | 31 | Canonical Hypercyclic Operators: Rolewicz, MacLane, and Birkhoff |
| `Chaos/GodefroyShapiro` | 22 | Godefroy--Shapiro Criterion and Herzog--Schmoeger Exponential Hypercyclicity |
| `Chaos/Hypercyclicity` | 16 | Birkhoff's Transitivity Theorem and Hypercyclicity and Mixing Criteria |
| `Chaos/JClass` | 27 | Extended Limit Sets ($J$-Sets) and $J$-Class Continuous Linear Operators |
| `Chaos/LiYorke` | 44 | Li--Yorke Chaos Criteria, Irregular Vectors, and Dense Scrambled Sets |
| `Chaos/PositiveSupercyclicity` | 9 | Topological Cyclicity and the León-Saavedra--Müller Positive Supercyclicity Theorem |
| `Chaos/Supercyclicity` | 10 | Supercyclicity, Birkhoff's Theorem, and the Gethner--Shapiro-Type Equivalence |
| `Chaos/UltraHypercyclicity` | 58 | Strong Hypercyclicity, Ultra Hypercyclicity, Hypermixing, and Supermixing |
| `Chaos/Universality` | 33 | Universal Families, Mittag-Leffler Inverse Limits, and the Gethner--Shapiro Equivalence |
| `ConvexCyclicity` | 72 | Convex Cyclicity, Convex Transitivity, and Dual Point Spectrum |
| `Cyclicity` | 54 | Linear Dynamics: Cyclicity, Supercyclicity, and the Hilden--Wallen Obstruction |
| `Defs` | 73 | Linear Dynamics: Seminorm Unit Spheres, Hypercyclicity, and Li-Yorke Chaos |
| `Expansivity/Average` | 52 | Linear Dynamics: Average Expansivity and Separation Witnesses |
| `Expansivity/Basic` | 24 | Linear Dynamics: Expansivity Definitions and Seminorm Characterizations |
| `Expansivity/Obstructions` | 7 | Linear Dynamics: Dynamical Obstructions and Exponential Growth for Uniformly Expansive Operators |
| `Expansivity/Permanence` | 67 | Linear Dynamics: Permanence Properties of Linear Expansivity |
| `Expansivity/Product` | 51 | Linear Dynamics: Products, External Direct Sums, and Finite Topological Direct Sums |
| `Expansivity/UniformPositive` | 25 | Linear Dynamics: Uniform Positive Expansivity and the Directed-Seminorm Counterexample |
| `FrequentHypercyclicity` | 28 | Frequent Hypercyclicity, Linear Devaney Chaos, and Criteria |
| `FrequentHypercyclicity/Basic` | 36 | Positive-Iterate Orbits, Conjugacy Invariances, and Hypercyclic Subspaces |
| `FrequentHypercyclicity/Criterion` | 14 | The Bonilla--Grosse-Erdmann Frequent Hypercyclicity Criterion |
| `FrequentHypercyclicity/RolewiczShift` | 14 | Rolewicz Shifts on $C_0(\mathbb{N}, \mathbb{K})$ and Contraction Obstructions |
| `FrequentHypercyclicity/Unconditional` | 4 | Unconditional Series Convergence and Permutation Equivalences |
| `GaussianErgodicity/Ergodicity` | 8 | Bayart–Grivaux Gaussian Ergodicity Theorem |
| `GaussianErgodicity/Selection` | 27 | Complex Gaussian Measures, Perfectly Spanning Eigenvectors, and Measurable Selection |
| `HilbertShadowing` | 3 | Hilbert-Space Right-Spectrum Criterion for Linear Shadowing |
| `Rigidity/Basic` | 27 | Linear Dynamics: Permanence Properties of Recurrence and Rigidity |
| `Rigidity/Defs` | 31 | Linear Dynamics: Recurrence, Super-Recurrence, and Rigidity Definitions |
| `Rigidity/Diagonal` | 25 | Linear Dynamics: Countable Tori, Diagonal Rigidity, and Real Rotation-Dilation Blocks |
| `Shadowing` | 14 | Linear Dynamics: Shadowing on Locally Convex and Fréchet Spaces |
| `TopologicalShadowing` | 11 | Expansivity, Hyperbolicity, and the Spectral Conjecture for Topological Shadowing |
| `UpperDensity/Basic` | 51 | Prefix Counting and Upper Natural Density Foundations |
| `UpperDensity/Extraction` | 9 | Shift Invariance, Diagonal Level-Set Extraction, and Density Witnesses |
| `UpperDensity/Lower` | 27 | Lower Natural Density |

### Linear Dynamics: Neighborhood Chains, Perturbation Telescoping, and Permanence

`PaperLib.Dynamics.LinearDynamics.ChainRecurrence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/ChainRecurrence/Basic.lean) · 44 public theorems · 4 definitions · 531 lines

This module develops topological neighborhood chains, chain reachability, and chain recurrence for continuous linear endomorphisms `T : X →L[𝕜] X` on topological modules, topological additive group modules, and seminormed spaces under standard Lean axioms:

- **Neighborhood chains and chain recurrence**: finite `U`-chains (`Dynamics.IsNhdsChain`), chain reachability (`Dynamics.ChainReaches`), chain recurrent vectors (`Dynamics.IsTopChainRecurrentVector`), and chain recurrent operators (`Dynamics.IsTopChainRecurrent`), with monotonicity (`Dynamics.IsNhdsChain.mono`), constant zero chains, exact orbit chains, concatenation (`Dynamics.IsNhdsChain.append`, `Dynamics.ChainReaches.trans`), and right and left zero-padding.
- **Perturbation telescoping**: exact finite-horizon identities expressing `u m - (T ^ m) (u 0)` via one-step defects `u (i + 1) - T (u i)` in zero-based (`Finset.range m`) and one-based (`Finset.Icc 1 m`, `Dynamics.IsNhdsChain.exists_perturbation_Icc`) forms.
- **Intertwining, conjugacy, closedness, and inversion symmetry**: pushforward along intertwining continuous linear maps, invariance under topological and isometric linear conjugacy, lift from `T`-invariant submodules, inversion symmetry for continuous linear equivalences (`Dynamics.chainReaches_symm_iff`, `Dynamics.isTopChainRecurrentVector_symm_iff`), closedness of the chain recurrent locus (`Dynamics.isClosed_setOf_isTopChainRecurrentVector`), and promotion of operator chain recurrence from dense `T`-invariant submodules (`Dynamics.IsTopChainRecurrent.of_restrict_of_dense`).

**Main declarations**

- `Dynamics.IsNhdsChain`, `Dynamics.ChainReaches`, `Dynamics.IsTopChainRecurrentVector`, `Dynamics.IsTopChainRecurrent`: topological neighborhood chains, chain reachability, and chain recurrence for `T : X →L[𝕜] X`.
- `Dynamics.eq_pow_add_sum_range_perturbation`, `Dynamics.eq_pow_add_sum_range_pow_perturbation`, `Dynamics.eq_pow_add_sum_Icc_perturbation`, `Dynamics.IsNhdsChain.exists_perturbation_Icc`: exact telescoping perturbation formulas for finite chains.
- `Dynamics.ChainReaches.map_of_intertwine`, `Dynamics.chainReaches_iff_of_conjugate`, `Dynamics.isTopChainRecurrent_iff_of_conjugate`, `Dynamics.isTopChainRecurrent_iff_of_linearIsometryEquiv`: intertwining pushforward and topological and isometric conjugacy invariance.
- `Dynamics.chainReaches_symm_iff`, `Dynamics.isTopChainRecurrentVector_symm_iff`, `Dynamics.isTopChainRecurrent_symm_iff`: inversion symmetry for `e : X ≃L[𝕜] X`.
- `Dynamics.isClosed_setOf_isTopChainRecurrentVector`, `Dynamics.IsTopChainRecurrent.of_restrict_of_dense`: closedness of the set of chain recurrent vectors and dense invariant submodule promotion.

**Sources**: [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Norm and Fréchet F-Norm `δ`-Chains and Proper Dilations

`PaperLib.Dynamics.LinearDynamics.ChainRecurrence.Normed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/ChainRecurrence/Normed.lean) · 38 public theorems · 3 definitions · 496 lines

This module develops metric and seminorm-family characterizations of chain reachability and chain recurrence for continuous linear endomorphisms `T : X →L[𝕜] X` on seminormed spaces, normed spaces, and locally convex spaces generated by countable seminorm sequences under standard Lean axioms:

- **Norm `δ`-chains (`Dynamics.IsNormDeltaChain`)**: equivalence with `Metric.ball 0 δ` neighborhood chains, perturbation telescoping, and characterizations of `Dynamics.ChainReaches` and `Dynamics.IsTopChainRecurrentVector` on seminormed spaces (including bidirectional `δ`-chains through `0` over `RCLike` fields).
- **Proper dilation triviality**: on a normed space, any operator `T` satisfying `c * ‖x‖ ≤ ‖T x‖` for all `x` with `1 < c` has `0` as its sole chain recurrent vector (`Dynamics.isTopChainRecurrentVector_iff_eq_zero_of_dilation`, `Dynamics.chainRecurrentSubmodule_eq_bot_of_dilation`, `Dynamics.not_isTopChainRecurrent_of_dilation`).
- **Fréchet F-norms and F-norm `δ`-chains**: the canonical series F-norm `Dynamics.frechetFNorm` associated to `q : ℕ → Seminorm 𝕜 X`, its summability, nonnegativity, unit upper bound, symmetry, subadditivity, coordinate seminorm bound, neighborhood-basis property under `WithSeminorms q` (`Dynamics.hasBasis_frechetFNorm`), and `Dynamics.IsFNormDeltaChain` characterizations.
- **Concrete witnesses**: chain recurrence of `ContinuousLinearMap.id` on arbitrary topological modules and on `ℝ`, contrasted with trivial chain recurrence for `(2 : ℝ) • id` on `ℝ`.

**Main declarations**

- `Dynamics.IsNormDeltaChain`, `Dynamics.chainReaches_iff_isNormDeltaChain`, `Dynamics.isTopChainRecurrentVector_iff_isNormDeltaChain`, `Dynamics.isTopChainRecurrentVector_iff_norm_zero_chains`: norm `δ`-chains and their equivalences with topological chain reachability and chain recurrence on seminormed spaces.
- `Dynamics.isTopChainRecurrentVector_iff_eq_zero_of_dilation`, `Dynamics.not_isTopChainRecurrent_of_dilation`, `Dynamics.chainRecurrentSubmodule_eq_bot_of_dilation`: triviality of chain recurrence for proper dilations on normed spaces.
- `Dynamics.frechetFNorm`, `Dynamics.IsFNormDeltaChain`, `Dynamics.hasBasis_frechetFNorm`, `Dynamics.chainReaches_iff_isFNormDeltaChain`, `Dynamics.isTopChainRecurrentVector_iff_fnorm_zero_chains`: canonical Fréchet F-norm and F-norm `δ`-chain characterizations under `WithSeminorms`.
- `Dynamics.isTopChainRecurrent_id`, `Dynamics.isTopChainRecurrent_id_real`, `Dynamics.chainRecurrentSubmodule_two_smul_id_real`, `Dynamics.not_isTopChainRecurrent_two_smul_id_real`, `Dynamics.exists_isTopChainRecurrent`, `Dynamics.exists_not_isTopChainRecurrent`: positive and negative witnesses on Banach spaces.

**Sources**: [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Antunes, Mantovani & Varão 2021](https://doi.org/10.1016/j.jmaa.2021.125622), *Chain recurrence and positive shadowing in linear dynamics*; [Bernardes & Peris 2024](https://doi.org/10.1016/j.aim.2024.109539), *On shadowing and chain recurrence in linear dynamics*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*


### Linear Dynamics: Unique Chain Recurrent Class and the Chain Recurrent Submodule

`PaperLib.Dynamics.LinearDynamics.ChainRecurrence.Submodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/ChainRecurrence/Submodule.lean) · 22 public theorems · 4 definitions · 391 lines

This module establishes the linear structure and invariance properties of the chain recurrent locus of a continuous linear endomorphism `T : X →L[𝕜] X` under standard Lean axioms:

- **Additive and scalar closure of chain reachability through `0`**: pointwise sums of chains reaching `0` (`Dynamics.ChainReaches.add_zero`) and starting at `0` (`Dynamics.ChainReaches.zero_add`) via zero-padding, together with negation (`Dynamics.ChainReaches.neg`, `Dynamics.IsTopChainRecurrentVector.neg`) and scalar multiplication (`Dynamics.ChainReaches.smul`, `Dynamics.IsTopChainRecurrentVector.smul`).
- **Unique chain recurrent class through `0`**: on any topological vector space over an `RCLike` field `𝕜`, block-ramp scalar homotopy shows that `x` is chain recurrent for `T` if and only if `x` chain-reaches `0` and `0` chain-reaches `x` (`Dynamics.isTopChainRecurrentVector_iff_chainReaches_zero`).
- **Closed invariant submodule and restricted operator**: the closed `T`-invariant `𝕜`-submodule `Dynamics.chainRecurrentSubmodule`, the induced continuous linear restriction `Dynamics.chainRecurrentRestrict`, invariant subspace inclusion (`Dynamics.chainRecurrentSubmodule_restrict_map_le`), inversion symmetry (`Dynamics.chainRecurrentSubmodule_symm`), restricted continuous linear automorphism (`Dynamics.chainRecurrentEquiv`), and topological conjugacy transport (`Dynamics.chainRecurrentSubmodule_conj`).

**Main declarations**

- `Dynamics.ChainReaches.add_zero`, `Dynamics.ChainReaches.zero_add`, `Dynamics.ChainReaches.neg`, `Dynamics.ChainReaches.smul`: additive and scalar closure of `Dynamics.ChainReaches`.
- `Dynamics.isTopChainRecurrentVector_iff_chainReaches_zero`: characterization of chain recurrent vectors via bidirectional chain reachability through `0` over `RCLike` fields.
- `Dynamics.chainRecurrentSubmodule`, `Dynamics.isClosed_chainRecurrentSubmodule`, `Dynamics.chainRecurrentRestrict`, `Dynamics.chainRecurrentEquiv`: the closed `T`-invariant submodule `CR(T)` and its restricted endomorphism and automorphism.
- `Dynamics.chainRecurrentSubmodule_restrict_map_le`, `Dynamics.chainRecurrentSubmodule_symm`, `Dynamics.chainRecurrentSubmodule_conj`: subspace monotonicity, inversion symmetry, and conjugacy equivariance of `Dynamics.chainRecurrentSubmodule`.

**Sources**: [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Antunes, Mantovani & Varão 2021](https://doi.org/10.1016/j.jmaa.2021.125622), *Chain recurrence and positive shadowing in linear dynamics*; [Bernardes & Peris 2024](https://doi.org/10.1016/j.aim.2024.109539), *On shadowing and chain recurrence in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Devaney Chaos, Contraction Obstructions, and the Godefroy--Shapiro Chaos Criterion

`PaperLib.Dynamics.LinearDynamics.Chaos.Devaney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Devaney.lean) · 27 public theorems · 3 definitions · 652 lines

This module develops Devaney chaos for discrete dynamical systems and continuous linear operators, inversion symmetries of topological transitivity, topological mixing, periodic points, Devaney chaos, and Banach-space hypercyclicity, norm-contraction and inverse-contraction obstructions, the Godefroy--Shapiro eigenvector-span criteria for Devaney chaos, and Rolewicz's scaled backward-shift realization on $\ell^1(\mathbb{N}, \mathbb{C})$.

**Main declarations**

- `Dynamics.IsDevaneyChaotic`, `Dynamics.isDevaneyChaotic_def`, `Dynamics.isDevaneyChaotic_iff`, `Dynamics.IsDevaneyChaotic.isTopologicallyTransitive`, `Dynamics.IsDevaneyChaotic.dense_periodicPts`, `Dynamics.IsDevaneyChaotic.isHypercyclic`: Devaney chaos for discrete maps $f : X \to X$ and hypercyclicity of Devaney-chaotic continuous linear operators on second-countable Baire topological modules.
- `Dynamics.isTopologicallyTransitive_homeomorph_symm_iff`, `Dynamics.isTopologicallyMixing_homeomorph_symm_iff`, `Dynamics.periodicPts_homeomorph_symm`, `Dynamics.isDevaneyChaotic_homeomorph_symm_iff`, `Dynamics.isHypercyclic_symm_iff`: inversion symmetries for homeomorphisms and continuous linear equivalences on Banach spaces.
- `Dynamics.not_isTopologicallyTransitive_of_opNorm_le_one`, `Dynamics.not_isDevaneyChaotic_of_opNorm_le_one`, `Dynamics.not_isHypercyclic_of_opNorm_le_one`, `Dynamics.not_isDevaneyChaotic_of_symm_opNorm_le_one`, `Dynamics.not_isHypercyclic_of_symm_opNorm_le_one`: norm-contraction and inverse-contraction obstructions on nontrivial normed spaces.
- `Dynamics.mem_periodicPts_of_mem_span_rootsOfUnity_eigenvectors`, `Dynamics.exp_rat_mul_pi_mul_I_pow_eq_one`, `Dynamics.isDevaneyChaotic_of_dense_span_rootsOfUnity_eigenvectors`, `Dynamics.isDevaneyChaotic_of_dense_span_rat_exp_eigenvectors`: periodic eigenvector spans and the Godefroy--Shapiro Devaney-chaos criteria.
- `Dynamics.opNorm_lpOneBackwardShift_le_one`, `Dynamics.opNorm_lpOneBackwardShift`, `Dynamics.not_isDevaneyChaotic_lpOneBackwardShift`, `Dynamics.isDevaneyChaotic_two_smul_lpOneBackwardShift`, `Dynamics.isTopologicallyMixing_two_smul_lpOneBackwardShift`, `Dynamics.isHypercyclic_two_smul_lpOneBackwardShift`, `Dynamics.exists_nontrivial_banach_isDevaneyChaotic`, `Dynamics.exists_nontrivial_banach_not_isDevaneyChaotic`: concrete `[Nontrivial]` realizations on $\ell^1(\mathbb{N}, \mathbb{C})$.

**Sources**: [Devaney 2018](https://doi.org/10.4324/9780429502309), *An Introduction to Chaotic Dynamical Systems*; [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Banks, Brooks, Cairns et al. 1992](https://doi.org/10.1080/00029890.1992.11995856), *On Devaney's Definition of Chaos*; [Godefroy & Shapiro 1991](https://doi.org/10.1016/0022-1236(91)90078-j), *Operators with dense, invariant, cyclic vector manifolds*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*


### Distributional Chaos and Distributional Irregularity on Seminormed Spaces

`PaperLib.Dynamics.LinearDynamics.Chaos.Distributional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Distributional.lean) · 22 public theorems · 3 definitions · 345 lines

This module introduces uniformly distributionally chaotic pairs, uniformly distributionally chaotic continuous linear operators, and distributionally irregular vectors on seminormed spaces, establishes their level-set upper natural density characterizations and Li--Yorke chaos implications, and proves that over any uncountable normed field the $1$-dimensional subspace spanned by a distributionally irregular vector is uncountable and uniformly distributionally scrambled at every scale.

**Main declarations**

- `Dynamics.IsDistributionallyChaoticPairWith`, `Dynamics.isDistributionallyChaoticPairWith_def`, `Dynamics.isDistributionallyChaoticPairWith_iff`, `Dynamics.not_isDistributionallyChaoticPairWith_self`, `Dynamics.IsDistributionallyChaoticPairWith.symm`, `Dynamics.isDistributionallyChaoticPairWith_comm`, `Dynamics.isDistributionallyChaoticPairWith_iff_sub_zero`: distributionally chaotic pairs at scale $\varepsilon$.
- `Dynamics.IsDistributionallyChaotic`, `Dynamics.isDistributionallyChaotic_def`, `Dynamics.isDistributionallyChaotic_iff`, `Dynamics.IsDistributionallyChaoticPairWith.isLiYorkePair`, `Dynamics.IsDistributionallyChaotic.isLiYorkeChaotic`, `Dynamics.IsDistributionallyChaotic.exists_isDistributionallyChaoticPairWith`: uniform distributional chaos and implication to Li--Yorke chaos.
- `Dynamics.IsDistributionallyIrregularVector`, `Dynamics.isDistributionallyIrregularVector_def`, `Dynamics.isDistributionallyIrregularVector_iff`, `Dynamics.isDistributionallyIrregularVector_iff_upperNaturalDensity`, `Dynamics.isDistributionallyIrregularVector_iff_inv_upperNaturalDensity`, `Dynamics.IsDistributionallyIrregularVector.ne_zero`: distributionally irregular vectors and upper-density level-set characterizations.
- `Dynamics.IsDistributionallyIrregularVector.smul`, `Dynamics.IsDistributionallyIrregularVector.isDistributionallyChaoticPairWith_smul`, `Dynamics.IsDistributionallyIrregularVector.pairwise_span_isDistributionallyChaoticPairWith`, `Dynamics.IsDistributionallyIrregularVector.not_countable_span`, `IsDistributionallyIrregularVector.exists_uncountable_pairwise_isDistributionallyChaoticPairWith`, `Dynamics.IsDistributionallyIrregularVector.isDistributionallyChaotic`: uncountable scrambled $1$-dimensional subspaces over uncountable normed fields.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bermúdez, Bonilla, Martínez-Giménez & Peris 2010](https://doi.org/10.1016/j.jmaa.2010.06.011), *Li–Yorke and distributionally chaotic operators*; [Bernardes, Bonilla, Müller & Peris 2013](https://doi.org/10.1016/j.jfa.2013.06.019), *Distributional chaos for linear operators*


### Canonical Hypercyclic Operators: Rolewicz, MacLane, and Birkhoff

`PaperLib.Dynamics.LinearDynamics.Chaos.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Examples.lean) · 31 public theorems · 11 definitions · 917 lines

The three foundational hypercyclic operators of linear dynamics: Rolewicz's scaled backward shift on $\ell^p(\mathbb{N}, \mathbb{K})$ ($1 \le p < \infty$, with sharp necessity via the contraction obstruction in `PaperLib.Dynamics.LinearDynamics.Chaos.Devaney`), MacLane's differentiation operator on the Fréchet algebra of entire functions `TauCeti.holomorphicFunctions (⊤ : Opens ℂ)`, and Birkhoff's translation operator on entire functions.

**Main declarations**

- `Dynamics.lpBackwardShift`, `Dynamics.norm_lpBackwardShift`, `Dynamics.rolewiczOp`, `Dynamics.norm_rolewiczOp`, `Dynamics.satisfiesGethnerShapiroCriterion_rolewiczOp`, `Dynamics.satisfiesHypercyclicityCriterion_rolewiczOp`, `Dynamics.isHypercyclic_rolewiczOp`, `Dynamics.isHypercyclic_rolewiczOp_two`, `Dynamics.isHypercyclic_rolewiczOp_iff`.
- `Dynamics.entireDiskSeminorm`, `Dynamics.withSeminorms_entireDiskSeminorm`, `Dynamics.instSecondCountableTopologyHolomorphicFunctions`, `Dynamics.instBaireSpaceHolomorphicFunctions`.
- `Dynamics.macLaneOp`, `Dynamics.satisfiesGethnerShapiroCriterion_macLaneOp`, `Dynamics.satisfiesHypercyclicityCriterion_macLaneOp`, `Dynamics.isHypercyclic_macLaneOp`.
- `Dynamics.birkhoffTranslationOp`, `Dynamics.satisfiesGethnerShapiroCriterion_birkhoffTranslationOp`, `Dynamics.satisfiesHypercyclicityCriterion_birkhoffTranslationOp`, `Dynamics.isHypercyclic_birkhoffTranslationOp`, `Dynamics.isHypercyclic_birkhoffTranslationOp_iff`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Rolewicz 1969](https://doi.org/10.4064/sm-32-1-17-22), *On orbits of elements*; [MacLane 1952](https://doi.org/10.1007/bf02786968), *Sequences of derivatives and normal families*; [Salas 1995](https://doi.org/10.1090/s0002-9947-1995-1249890-6), *Hypercyclic Weighted Shifts*; [Gethner & Shapiro 1987](https://doi.org/10.1090/s0002-9939-1987-0884467-4), *Universal Vectors for Operators on Spaces of Holomorphic Functions*


### Godefroy--Shapiro Criterion and Herzog--Schmoeger Exponential Hypercyclicity

`PaperLib.Dynamics.LinearDynamics.Chaos.GodefroyShapiro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/GodefroyShapiro.lean) · 22 public theorems · 2 definitions · 705 lines

This module develops hypercyclicity obstructions, the Godefroy--Shapiro eigenvector-span criterion for topological mixing and hypercyclicity, the Herzog--Schmoeger eigenvector density and exponential hypercyclicity theorem on complex Banach spaces, and concrete realizations on the complex sequence spaces $\ell^1(\mathbb{N}, \mathbb{C})$ and $\ell^\infty(\mathbb{N}, \mathbb{C})$.

**Main declarations**

- `Dynamics.IsHypercyclicVector.separableSpace`, `Dynamics.IsHypercyclic.separableSpace`, `Dynamics.not_isHypercyclic_of_not_separableSpace`, `Dynamics.not_isHypercyclic_of_tendsto_zero`: separability and zero-orbit obstructions to hypercyclicity.
- `Dynamics.isTopologicallyMixing_of_dense_span_eigenvectors`, `Dynamics.isHypercyclic_of_dense_span_eigenvectors`: the Godefroy--Shapiro eigenvector-span criteria for topological mixing and hypercyclicity.
- `Dynamics.dense_span_eigenvectors_of_surjective_dense_iUnion_ker_pow`, `Dynamics.exp_smul_apply_of_eigenvec`, `Dynamics.isTopologicallyMixing_exp_of_surjective_dense_iUnion_ker_pow`, `Dynamics.isHypercyclic_exp_of_surjective_dense_iUnion_ker_pow`: the Herzog--Schmoeger eigenvector density theorem and hypercyclicity/mixing of operator exponentials $\exp(t A)$ ($t \ne 0$).
- `Dynamics.lpOneBackwardShift`, `Dynamics.surjective_lpOneBackwardShift`, `Dynamics.dense_iUnion_ker_pow_lpOneBackwardShift`, `Dynamics.separableSpace_lpOne`, `Dynamics.not_isHypercyclic_lpOneBackwardShift`, `Dynamics.isTopologicallyMixing_exp_lpOneBackwardShift`, `Dynamics.isHypercyclic_exp_lpOneBackwardShift`, `Dynamics.not_separableSpace_lpTop`, `Dynamics.not_isHypercyclic_lpTop`: nontrivial concrete realizations on $\ell^1(\mathbb{N}, \mathbb{C})$ and $\ell^\infty(\mathbb{N}, \mathbb{C})$.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Godefroy & Shapiro 1991](https://doi.org/10.1016/0022-1236(91)90078-j), *Operators with dense, invariant, cyclic vector manifolds*; [Schmoeger & Herzog 1994](https://doi.org/10.4064/sm-108-3-209-216), *On operators T such that f(T) is hypercyclic*


### Birkhoff's Transitivity Theorem and Hypercyclicity and Mixing Criteria

`PaperLib.Dynamics.LinearDynamics.Chaos.Hypercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Hypercyclicity.lean) · 16 public theorems · 3 definitions · 361 lines

This module establishes Birkhoff's transitivity theorem and the Kitai--Gethner--Shapiro dense-subset hypercyclicity and topological mixing criteria for continuous linear operators on topological modules and topological vector spaces, together with concrete realizations on $\mathbb{R}^{\mathbb{N}}$.

**Main declarations**

- `Dynamics.IsHypercyclicVector.isTopologicallyTransitive_of_perfectSpace`, `Dynamics.IsHypercyclic.isTopologicallyTransitive_of_perfectSpace`, `Dynamics.isGδ_hypercyclicVectors`, `Dynamics.IsTopologicallyTransitive.residual_hypercyclicVectors`, `Dynamics.IsTopologicallyTransitive.dense_hypercyclicVectors`, `Dynamics.IsTopologicallyTransitive.isHypercyclic`, `Dynamics.isHypercyclic_iff_isTopologicallyTransitive_of_perfectSpace`, `Dynamics.IsHypercyclicVector.isTopologicallyTransitive`, `Dynamics.IsHypercyclic.isTopologicallyTransitive`, `Dynamics.isHypercyclic_iff_isTopologicallyTransitive`: Birkhoff's transitivity theorem.
- `Dynamics.isTopologicallyTransitive_clm_of_dense_tendsto_zero`, `Dynamics.isHypercyclic_of_dense_tendsto_zero`, `Dynamics.isTopologicallyMixing_clm_of_dense_tendsto_zero`: Kitai--Gethner--Shapiro criteria.
- `Dynamics.exists_nontrivial_isTopologicallyMixing_clm`, `Dynamics.exists_nontrivial_isHypercyclic_clm`, `Dynamics.exists_nontrivial_isTopologicallyTransitive_clm`: `[Nontrivial]` realizations on $\mathbb{R}^{\mathbb{N}}$.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Gethner & Shapiro 1987](https://doi.org/10.1090/s0002-9939-1987-0884467-4), *Universal Vectors for Operators on Spaces of Holomorphic Functions*; [Bès & Peris 1999](https://doi.org/10.1006/jfan.1999.3437), *Hereditarily Hypercyclic Operators*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*; [Costakis & Sambarino 2003](https://doi.org/10.1090/s0002-9939-03-07016-3), *Topologically mixing hypercyclic operators*


### Extended Limit Sets ($J$-Sets) and $J$-Class Continuous Linear Operators

`PaperLib.Dynamics.LinearDynamics.Chaos.JClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/JClass.lean) · 27 public theorems · 6 definitions · 703 lines

This module develops the theory of point limit sets $L_T(x)$, extended limit sets (prolongational limit sets or $J$-sets) $J_T(x)$, $J$-vectors, and $J$-class continuous linear operators $T : X \to_L[\mathbb{K}] X$ on topological modules and normed spaces under standard Lean axioms:

- Point limit sets (`PaperLib.Dynamics.pointLimitSet`), extended limit sets (`PaperLib.Dynamics.extendedLimitSet`), the inclusion `PaperLib.Dynamics.pointLimitSet_subset_extendedLimitSet`, $J$-vectors (`PaperLib.Dynamics.IsJVector`), and $J$-class operators (`PaperLib.Dynamics.IsJClass`, requiring the existence of a nonzero $J$-vector $x \ne 0$), together with forward $T$-invariance (`PaperLib.Dynamics.mapsTo_pointLimitSet`, `PaperLib.Dynamics.mapsTo_extendedLimitSet`).
- Neighborhood characterizations on first-countable spaces (`PaperLib.Dynamics.mem_pointLimitSet_iff_nhds`, `PaperLib.Dynamics.mem_extendedLimitSet_iff_nhds`, `PaperLib.Dynamics.isJVector_iff_nhds`) and topological closedness (`PaperLib.Dynamics.isClosed_pointLimitSet`, `PaperLib.Dynamics.isClosed_extendedLimitSet`).
- Comparison with hypercyclicity and power-boundedness: every hypercyclic operator on a first-countable $T_1$ perfect topological module (or any nontrivial first-countable $T_1$ topological vector space over a nontrivially normed field) is $J$-class with $J_T(x) = X$ for every $x \in X$ (`PaperLib.Dynamics.IsHypercyclicVector.extendedLimitSet_eq_univ_of_perfectSpace`, `PaperLib.Dynamics.IsHypercyclic.isJClass_of_perfectSpace`, `PaperLib.Dynamics.IsHypercyclicVector.extendedLimitSet_eq_univ`, `PaperLib.Dynamics.IsHypercyclic.isJClass`), whereas for every power-bounded operator on a seminormed space one has $J_T(x) = L_T(x)$ (`PaperLib.Dynamics.extendedLimitSet_eq_pointLimitSet_of_powerBounded`).
- Nontrivial realizations on $\ell^\infty(\mathbb{N}, \mathbb{R})$ and $\mathbb{R}$ separating $J$-class operators from hypercyclic operators (`PaperLib.Dynamics.exists_nontrivial_isJClass`, `PaperLib.Dynamics.exists_nontrivial_isJClass_not_isHypercyclic`, `PaperLib.Dynamics.exists_nontrivial_not_isJClass`).

**Main definitions**

- `PaperLib.Dynamics.pointLimitSet`: the point limit set $L_T(x)$ of subsequential orbit limits of $x$ under $T$.
- `PaperLib.Dynamics.extendedLimitSet`: the extended limit set $J_T(x)$ of limits $\lim_{k \to \infty} T^{n_k} u_k$ with $u_k \to x$ and $n_k \uparrow \infty$.
- `PaperLib.Dynamics.IsJVector`: predicate asserting $J_T(x) = X$.
- `PaperLib.Dynamics.IsJClass`: predicate asserting the existence of a nonzero $J$-vector $x \ne 0$ for $T$.

**Main results**

- `PaperLib.Dynamics.pointLimitSet_subset_extendedLimitSet`: the inclusion $L_T(x) \subseteq J_T(x)$.
- `PaperLib.Dynamics.mem_pointLimitSet_iff_nhds`, `PaperLib.Dynamics.mem_extendedLimitSet_iff_nhds`, `PaperLib.Dynamics.isJVector_iff_nhds`: neighborhood characterizations on first-countable spaces.
- `PaperLib.Dynamics.isClosed_pointLimitSet`, `PaperLib.Dynamics.isClosed_extendedLimitSet`: closedness of $L_T(x)$ and $J_T(x)$ on first-countable spaces.
- `PaperLib.Dynamics.mapsTo_pointLimitSet`, `PaperLib.Dynamics.mapsTo_extendedLimitSet`: forward invariance $T(L_T(x)) \subseteq L_T(x)$ and $T(J_T(x)) \subseteq J_T(x)$.
- `PaperLib.Dynamics.IsHypercyclicVector.extendedLimitSet_eq_univ_of_perfectSpace`, `PaperLib.Dynamics.IsHypercyclic.isJClass_of_perfectSpace`, `PaperLib.Dynamics.IsHypercyclicVector.extendedLimitSet_eq_univ`, `PaperLib.Dynamics.IsHypercyclic.isJClass`: every hypercyclic operator on a nontrivial space is $J$-class with every vector a $J$-vector.
- `PaperLib.Dynamics.extendedLimitSet_eq_pointLimitSet_of_powerBounded`: collapse $J_T(x) = L_T(x)$ for power-bounded operators on seminormed spaces.
- `PaperLib.Dynamics.exists_nontrivial_isJClass`, `PaperLib.Dynamics.exists_nontrivial_isJClass_not_isHypercyclic`, `PaperLib.Dynamics.exists_nontrivial_not_isJClass`: nontrivial positive, separating, and negative witnesses on $\ell^\infty(\mathbb{N}, \mathbb{R})$ and $\mathbb{R}$.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Costakis & Manoussos 2008](https://doi.org/10.1007/s00020-008-1621-6), *J-Class Weighted Shifts on the Space of Bounded Sequences of Complex Numbers*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*


### Li--Yorke Chaos Criteria, Irregular Vectors, and Dense Scrambled Sets

`PaperLib.Dynamics.LinearDynamics.Chaos.LiYorke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/LiYorke.lean) · 44 public theorems · 9 definitions · 1,390 lines

This module develops the Baire-category and Fr\'echet-space theory of Li--Yorke chaos for continuous linear operators $T : X \to_L[\mathbb{K}] X$, following Bernardes, Bonilla, M\"uller, and Peris (2015):

- Null-orbit sets (`Dynamics.nullOrbitSet`), semi-irregular vectors (`Dynamics.IsSemiIrregularVector`), irregular vectors (`Dynamics.IsIrregularVector`), densely Li--Yorke chaotic operators (`Dynamics.IsDenselyLiYorkeChaotic`), and generically Li--Yorke chaotic operators (`Dynamics.IsGenericallyLiYorkeChaotic`).
- Uncountability of residual sets in nonempty Baire perfect $T_1$ spaces (`Dynamics.not_countable_of_mem_residual`).
- Residuality of dense null-orbit sets and unbounded-orbit residual sets for continuous linear sequences (`Dynamics.isGδ_nullOrbitSet`, `Dynamics.residual_nullOrbitSet`, `Dynamics.isGδ_setOf_tendsto_subseq_zero`, `Dynamics.residual_setOf_tendsto_subseq_zero`, `Dynamics.residual_setOf_not_bddAbove_of_unbounded`).
- The three-way equivalence between Li--Yorke chaos, existence of a semi-irregular vector, and existence of an irregular vector on Fr\'echet spaces (`Dynamics.isLiYorkeChaotic_tfae`).
- The Dense Li--Yorke Chaos Criterion giving a residual set of irregular vectors (`Dynamics.residual_isIrregularVector_of_exists`), together with a Baire--Mycielski construction for dense uncountable scrambled sets (`Dynamics.exists_dense_uncountable_pairwise_of_isMeagre`, `Dynamics.IsDenselyLiYorkeChaotic.of_residual_isIrregularVector`) and the null-orbit identity for generically Li--Yorke chaotic operators (`Dynamics.IsGenericallyLiYorkeChaotic.nullOrbitSet_eq_univ`).
- Concrete positive and negative realizations on $\mathbb{R}^{\mathbb{N}}$ and $\mathbb{R}$.

**Main declarations**

- `Dynamics.nullOrbitSet`, `Dynamics.IsSemiIrregularVector`, `Dynamics.IsIrregularVector`, `Dynamics.IsDenselyLiYorkeChaotic`, `Dynamics.IsGenericallyLiYorkeChaotic`.
- `Dynamics.not_countable_of_mem_residual`, `Dynamics.isGδ_nullOrbitSet`, `Dynamics.residual_nullOrbitSet`, `Dynamics.isGδ_setOf_tendsto_subseq_zero`, `Dynamics.residual_setOf_tendsto_subseq_zero`, `Dynamics.residual_setOf_not_bddAbove_of_unbounded`.
- `Dynamics.isLiYorkeChaotic_tfae`, `Dynamics.residual_isIrregularVector_of_exists`.
- `Dynamics.exists_dense_uncountable_pairwise_of_isMeagre`, `Dynamics.IsDenselyLiYorkeChaotic.of_residual_isIrregularVector`, `Dynamics.IsGenericallyLiYorkeChaotic.nullOrbitSet_eq_univ`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Li & Yorke 1975](https://doi.org/10.2307/2318254), *Period Three Implies Chaos*; [Bermúdez, Bonilla, Martínez-Giménez & Peris 2010](https://doi.org/10.1016/j.jmaa.2010.06.011), *Li–Yorke and distributionally chaotic operators*; [Bernardes, Bonilla, Müller & Peris 2014](https://doi.org/10.1017/etds.2014.20), *Li–Yorke chaos in linear dynamics*


### Topological Cyclicity and the León-Saavedra--Müller Positive Supercyclicity Theorem

`PaperLib.Dynamics.LinearDynamics.Chaos.PositiveSupercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/PositiveSupercyclicity.lean) · 9 public theorems · 2 definitions · 878 lines

This module develops polynomial-orbit characterizations of topological cyclicity, Banach-transpose eigenvalue-free characterizations of dense polynomial images, Birkhoff's cyclic transitivity theorem, and the León-Saavedra--Müller Positive Supercyclicity Theorem on complex normed spaces, building on `Dynamics.IsCyclicVector` and `Dynamics.IsCyclic` from `PaperLib.Dynamics.LinearDynamics.Cyclicity`.

**Main declarations**

- `Dynamics.isCyclicVector_iff_dense_aeval`, `Dynamics.isGδ_cyclicVectors`: polynomial-orbit characterization and $G_\delta$ regularity of cyclic vectors.
- `Dynamics.denseRange_iff_ker_precomp_eq_bot`, `Dynamics.denseRange_sub_smul_iff_not_hasEigenvalue_precomp`, `Dynamics.denseRange_aeval_of_forall_not_hasEigenvalue_precomp`: Banach-transpose kernel and point-spectrum characterizations of dense operator and polynomial range.
- `Dynamics.IsCyclic.residual_cyclicVectors`, `Dynamics.IsCyclic.dense_cyclicVectors`, `Dynamics.isCyclic_iff_exists_aeval_inter_nonempty`: cyclic Birkhoff transitivity theorem.
- `Dynamics.isSupercyclicVector_iff_dense_pos_orbit`: León-Saavedra--Müller Positive Supercyclicity Theorem.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [León-Saavedra & Müller 2004](https://doi.org/10.1007/s00020-003-1299-8), *Rotations of Hypercyclic and Supercyclic Operators*; [Ansari 1995](https://doi.org/10.1006/jfan.1995.1036), *Hypercyclic and Cyclic Vectors*; [Herrero 1991](https://doi.org/10.1016/0022-1236(91)90058-d), *Limits of hypercyclic and supercyclic operators*


### Supercyclicity, Birkhoff's Theorem, and the Gethner--Shapiro-Type Equivalence

`PaperLib.Dynamics.LinearDynamics.Chaos.Supercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Supercyclicity.lean) · 10 public theorems · 3 definitions · 754 lines

This module develops projective transitivity, Birkhoff's supercyclicity theorem, dense-subset supercyclicity criteria, the finite-dimensional obstruction over $\mathbb{C}$, and the equivalence between the Supercyclicity Criterion and the Gethner--Shapiro-type Supercyclicity Criterion on second-countable complete Hausdorff complex topological vector spaces, building on `Dynamics.IsSupercyclicVector` and `Dynamics.IsSupercyclic` from `PaperLib.Dynamics.LinearDynamics.Cyclicity`.

**Main declarations**

- `Dynamics.IsProjectivelyTransitive`, `Dynamics.isSupercyclicVector_iff_ne_zero`, `Dynamics.IsSupercyclicVector.isProjectivelyTransitive`, `Dynamics.isGδ_supercyclicVectors`, `Dynamics.IsProjectivelyTransitive.residual_supercyclicVectors`, `Dynamics.isSupercyclic_iff_isProjectivelyTransitive`: projective transitivity and Birkhoff's supercyclicity theorem.
- `Dynamics.SatisfiesSupercyclicityCriterion`, `Dynamics.SatisfiesGSSupercyclicityCriterion`, `Dynamics.SatisfiesGSSupercyclicityCriterion.satisfiesSupercyclicityCriterion`, `Dynamics.SatisfiesSupercyclicityCriterion.isProjectivelyTransitive`, `Dynamics.SatisfiesSupercyclicityCriterion.isSupercyclic`, `Dynamics.SatisfiesSupercyclicityCriterion.denseRange`: dense-subset supercyclicity criteria.
- `Dynamics.not_satisfiesSupercyclicityCriterion_of_finiteDimensional`, `Dynamics.satisfiesSupercyclicityCriterion_iff_satisfiesGSSupercyclicityCriterion`, `Dynamics.exists_nontrivial_satisfiesGSSupercyclicityCriterion`: finite-dimensional obstruction, Gethner--Shapiro-type supercyclicity equivalence, and nontrivial witness on $\mathbb{C}^{\mathbb{N}}$.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Salas 1999](https://doi.org/10.4064/sm-135-1-55-74), *Supercyclicity and weighted shifts*; [Herrero 1991](https://doi.org/10.1016/0022-1236(91)90058-d), *Limits of hypercyclic and supercyclic operators*; [Gethner & Shapiro 1987](https://doi.org/10.1090/s0002-9939-1987-0884467-4), *Universal Vectors for Operators on Spaces of Holomorphic Functions*


### Strong Hypercyclicity, Ultra Hypercyclicity, Hypermixing, and Supermixing

`PaperLib.Dynamics.LinearDynamics.Chaos.UltraHypercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/UltraHypercyclicity.lean) · 58 public theorems · 12 definitions · 948 lines

This module develops return-set characterizations of topological transitivity, mixing, and weak mixing (including Furstenberg's $2$-implies-$k$ transitivity theorem and the long return interval characterization for continuous linear operators on $T_1$ topological vector spaces), together with strong hypercyclicity, ultra hypercyclicity, hypermixing, and supermixing, their implication hierarchy, the kernel-convergence characterization of ultra hypercyclicity, non-injectivity of ultra hypercyclic operators, and concrete realizations on $\mathbb{R}^{\mathbb{N}}$ and $\mathbb{R}$.

**Main declarations**

- `Dynamics.returnSet`, `Dynamics.returnSet_def`, `Dynamics.mem_returnSet_iff`, `Dynamics.returnSet_clm_eq`, `Dynamics.isTopologicallyTransitive_iff_returnSet_nonempty`, `Dynamics.isTopologicallyMixing_iff_cofinite_returnSet`: return-time sets and characterizations.
- `Dynamics.ContainsArbitrarilyLongIntervals`, `Dynamics.HasLongReturnIntervals`, `Dynamics.IsTopologicallyWeaklyMixing.of_hasLongReturnIntervals`, `Dynamics.IsTopologicallyWeaklyMixing.isTopologicallyTransitive_pi`, `Dynamics.IsTopologicallyWeaklyMixing.hasLongReturnIntervals_of_dense_range`, `Dynamics.IsTopologicallyWeaklyMixing.hasLongReturnIntervals_clm`, `Dynamics.isTopologicallyWeaklyMixing_clm_iff_hasLongReturnIntervals`: Furstenberg's $2$-implies-$k$ theorem and long return interval characterization of weak mixing.
- `Dynamics.IsStronglyHypercyclic`, `Dynamics.IsUltraHypercyclicFor`, `Dynamics.isUltraHypercyclicFor_iff_iUnion_iInter`, `Dynamics.IsUltraHypercyclic`, `Dynamics.IsHypermixing`, `Dynamics.isHypermixing_iff_forall`, `Dynamics.IsSupermixing`, `Dynamics.isSupermixing_iff_closure_eq_univ`: hypercyclicity and mixing hierarchy.
- `Dynamics.IsHypermixing.isUltraHypercyclic`, `Dynamics.IsHypermixing.isSupermixing`, `Dynamics.IsSupermixing.isTopologicallyMixing`, `Dynamics.IsUltraHypercyclicFor.surjective`, `Dynamics.IsUltraHypercyclic.surjective`, `Dynamics.IsUltraHypercyclicFor.isStronglyHypercyclic`, `Dynamics.IsUltraHypercyclic.isStronglyHypercyclic`, `Dynamics.IsStronglyHypercyclic.surjective`, `Dynamics.IsStronglyHypercyclic.isTopologicallyTransitive`, `Dynamics.IsStronglyHypercyclic.isHypercyclic`, `Dynamics.IsUltraHypercyclicFor.isTopologicallyWeaklyMixing`, `Dynamics.IsUltraHypercyclic.isTopologicallyWeaklyMixing`, `Dynamics.IsUltraHypercyclicFor.hasLongReturnIntervals`, `Dynamics.IsUltraHypercyclic.hasLongReturnIntervals`: diagram implications and surjectivity.
- `Dynamics.isUltraHypercyclicFor_iff_exists_ker_tendsto`, `Dynamics.IsUltraHypercyclicFor.not_injective`, `Dynamics.IsUltraHypercyclic.not_injective`: kernel-convergence criterion and non-injectivity obstruction.
- `Dynamics.exists_nontrivial_isHypermixing_clm`, `Dynamics.exists_isHypermixing`, `Dynamics.exists_not_isHypermixing`, `Dynamics.exists_isUltraHypercyclic`, `Dynamics.exists_not_isUltraHypercyclic`, `Dynamics.exists_isSupermixing`, `Dynamics.exists_not_isSupermixing`, `Dynamics.exists_isStronglyHypercyclic`, `Dynamics.exists_not_isStronglyHypercyclic`, `Dynamics.exists_hasLongReturnIntervals`, `Dynamics.exists_not_hasLongReturnIntervals`, `Dynamics.exists_isUltraHypercyclicFor_exists_pos_not_surjective`: nontrivial witnesses.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Furstenberg 1967](https://doi.org/10.1007/bf01692494), *Disjointness in ergodic theory, minimal sets, and a problem in diophantine approximation*; [Costakis & Sambarino 2003](https://doi.org/10.1090/s0002-9939-03-07016-3), *Topologically mixing hypercyclic operators*; [Bès & Peris 1999](https://doi.org/10.1006/jfan.1999.3437), *Hereditarily Hypercyclic Operators*


### Universal Families, Mittag-Leffler Inverse Limits, and the Gethner--Shapiro Equivalence

`PaperLib.Dynamics.LinearDynamics.Chaos.Universality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Chaos/Universality.lean) · 33 public theorems · 9 definitions · 742 lines

Universal families of continuous maps, Mittag-Leffler inverse-limit density for continuous linear endomorphisms with dense range, and equivalence of the Hypercyclicity and Gethner--Shapiro Criteria on second-countable complete Hausdorff complex topological vector spaces.

**Main declarations**

- `Dynamics.IsUniversalPoint`, `Dynamics.IsUniversalFamily`, `Dynamics.IsTopologicallyTransitiveFamily`, `Dynamics.isGδ_universalPoints`, `Dynamics.IsTopologicallyTransitiveFamily.residual_universalPoints`, `Dynamics.dense_universalPoints_iff_isTopologicallyTransitiveFamily`, `Dynamics.IsTopologicallyTransitiveFamily.isUniversalFamily`: Universality Criterion.
- `Dynamics.inverseLimitSubmodule`, `Dynamics.isClosed_inverseLimitSubmodule`, `Dynamics.inverseLimitEquiv`, `Dynamics.dense_eval_zero_inverseLimitSubmodule`: backward-orbit inverse limit and Mittag-Leffler density.
- `Dynamics.SatisfiesHypercyclicityCriterion`, `Dynamics.SatisfiesGethnerShapiroCriterion`, `Dynamics.not_satisfiesHypercyclicityCriterion_of_finiteDimensional`, `Dynamics.satisfiesHypercyclicityCriterion_iff_satisfiesGethnerShapiroCriterion`, `Dynamics.exists_nontrivial_satisfiesGethnerShapiroCriterion`: Gethner--Shapiro equivalence and nontrivial witness on $\mathbb{C}^{\mathbb{N}}$.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*; [Gethner & Shapiro 1987](https://doi.org/10.1090/s0002-9939-1987-0884467-4), *Universal Vectors for Operators on Spaces of Holomorphic Functions*; [Bès & Peris 1999](https://doi.org/10.1006/jfan.1999.3437), *Hereditarily Hypercyclic Operators*


### Convex Cyclicity, Convex Transitivity, and Dual Point Spectrum

`PaperLib.Dynamics.LinearDynamics.ConvexCyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/ConvexCyclicity.lean) · 72 public theorems · 8 definitions · 1,421 lines

Flags: 1 formalization caveat

This module develops convex polynomials, real-polynomial functional calculus for continuous linear operators, convex orbits, convex-cyclicity, and convex-transitivity:

- Convex polynomials (`Dynamics.IsConvexPolynomial`): real polynomials $P \in \mathbb{R}[X]$ with nonnegative coefficients and $P(1) = 1$, closure under multiplication and convex combinations, and the geometric and Cesàro families (`Dynamics.geomConvexPoly`, `Dynamics.cesaroConvexPoly`) with their operator telescoping identities.
- Operator evaluation (`Dynamics.evalRealPoly`): algebraic, pointwise sum, and operator-norm estimates for evaluating $P \in \mathbb{R}[X]$ at a continuous $\mathbb{K}$-linear operator $T : X \to_L[\mathbb{K}] X$.
- Convex orbits, convex-cyclicity, and convex-transitivity (`Dynamics.convexOrbit`, `Dynamics.IsConvexCyclicVector`, `Dynamics.IsConvexCyclic`, `Dynamics.IsConvexTransitive`): identification of `Dynamics.convexOrbit T x` with the convex hull of the forward orbit, hypercyclicity and topological transitivity implications, and the Baire category $G_\delta$ / residuality theorem (`Dynamics.isGδ_convexCyclicVectors`, `Dynamics.IsConvexTransitive.residual_convexCyclicVectors`, `Dynamics.IsConvexTransitive.isConvexCyclic`).
- Hahn--Banach dual characterization (`Dynamics.isConvexCyclicVector_iff_forall_re_clm_not_bddAbove`) and Rezaei's dense-subset convex-transitivity criterion (`Dynamics.isConvexTransitive_of_dense_tendsto_zero`).
- Range density (`Dynamics.IsConvexCyclicVector.denseRange`), Feldman's shifted and high-degree convex polynomial approximation lemmas (`Dynamics.IsConvexCyclicVector.exists_convexPolynomial_X_pow_mul_norm_sub_lt`, `Dynamics.IsConvexCyclicVector.exists_convexPolynomial_deg_gt_norm_sub_lt`), Rezaei's density theorem for convex-cyclic vectors when the dual point spectrum is empty (`Dynamics.denseRange_aeval_of_empty_dual_pointSpectrum`, `Dynamics.IsConvexCyclic.dense_convexCyclicVectors_of_empty_dual_pointSpectrum`), contraction obstructions (`Dynamics.not_isConvexCyclic_of_norm_le`), and complex scalar realizations.

**Main declarations**

- `Dynamics.IsConvexPolynomial`, `Dynamics.evalRealPoly`, `Dynamics.geomConvexPoly`, `Dynamics.cesaroConvexPoly`: convex polynomials, real-polynomial operator evaluation, and concrete geometric and Cesàro convex polynomial families.
- `Dynamics.convexOrbit`, `Dynamics.convexOrbit_eq_convexHull_orbit`, `Dynamics.IsConvexCyclicVector`, `Dynamics.IsConvexCyclic`, `Dynamics.IsConvexTransitive`, `Dynamics.isGδ_convexCyclicVectors`, `Dynamics.IsConvexTransitive.isConvexCyclic`: convex orbits and topological/Baire theory of convex-cyclicity.
- `Dynamics.isConvexCyclicVector_iff_forall_re_clm_not_bddAbove`: Bermúdez--Bonilla--Feldman Hahn--Banach characterization of convex-cyclic vectors.
- `Dynamics.isConvexTransitive_of_dense_tendsto_zero`: Rezaei's convex-transitivity criterion.
- `Dynamics.IsConvexCyclicVector.denseRange`, `Dynamics.IsConvexCyclicVector.exists_convexPolynomial_X_pow_mul_norm_sub_lt`, `Dynamics.IsConvexCyclicVector.exists_convexPolynomial_deg_gt_norm_sub_lt`: range density and Feldman's shifted and high-degree convex approximation lemmas.
- `Dynamics.denseRange_aeval_of_empty_dual_pointSpectrum`, `Dynamics.IsConvexCyclic.dense_convexCyclicVectors_of_empty_dual_pointSpectrum`: Rezaei's empty dual point spectrum theorem.
- `Dynamics.not_isConvexCyclic_of_norm_le`, `Dynamics.not_isConvexCyclic_id_complex`, `Dynamics.exists_isConvexCyclic_scalar_complex`: contraction obstruction and complex scalar witnesses.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bermúdez, Bonilla & Feldman 2015](https://doi.org/10.1016/j.jmaa.2015.09.053), *On convex-cyclic operators*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*


### Linear Dynamics: Cyclicity, Supercyclicity, and the Hilden--Wallen Obstruction

`PaperLib.Dynamics.LinearDynamics.Cyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Cyclicity.lean) · 54 public theorems · 4 definitions · 975 lines

This module develops the theory of cyclic and supercyclic vectors and operators for continuous linear endomorphisms on topological modules, normed spaces, and complex Hilbert spaces, culminating in the Hilden--Wallen theorem that no bounded normal operator on a complex Hilbert space of dimension at least two is supercyclic (proved under standard Lean axioms via the Borel functional calculus without any finite-dimensionality assumption).

**Main declarations**

- `Dynamics.IsCyclicVector`, `Dynamics.IsCyclic`, `Dynamics.IsSupercyclicVector`, `Dynamics.IsSupercyclic`: cyclic and supercyclic vectors and operators, with `_def` and `@[simp, grind =]` `_iff` APIs.
- `Dynamics.isCyclicVector_iff_topologicalClosure_eq_top`, `Dynamics.isCyclicVector_iff_dense_range_aeval`, `Dynamics.isCyclicVector_iff_forall_inner_eq_zero`, `Dynamics.isCyclicVector_iff_forall_inner_left_eq_zero`, `Dynamics.isSupercyclicVector_iff_metric`: topological-closure, polynomial-evaluation, Hilbert-space orthogonality, and metric characterizations.
- `Dynamics.IsHypercyclicVector.isSupercyclicVector`, `Dynamics.IsHypercyclic.isSupercyclic`, `Dynamics.IsSupercyclicVector.isCyclicVector`, `Dynamics.IsSupercyclic.isCyclic`, `Dynamics.IsHypercyclicVector.isCyclicVector`, `Dynamics.IsHypercyclic.isCyclic`: the hypercyclic--supercyclic--cyclic hierarchy.
- `Dynamics.IsCyclicVector.map_continuousLinearEquiv`, `Dynamics.IsCyclic.conj_continuousLinearEquiv`, `Dynamics.IsSupercyclicVector.map_continuousLinearEquiv`, `Dynamics.IsSupercyclic.conj_continuousLinearEquiv`, together with `_iff`, `LinearIsometryEquiv`, and conjugate-linear (`≃ₗᵢ⋆[ℂ]`) conjugacy equivalences.
- `Dynamics.isSupercyclicVector_smul_iff`, `Dynamics.isSupercyclic_smul_iff`, `Dynamics.isCyclicVector_smul_iff`, `Dynamics.isCyclic_smul_iff`: invariance under nonzero scalar multiplication.
- `Dynamics.not_isCyclic_smul_one`, `Dynamics.not_isSupercyclic_smul_one`, `Dynamics.not_isCyclic_of_quadratic`, `Dynamics.not_isSupercyclic_of_quadratic`, `Dynamics.not_isCyclic_of_sq_eq_one`, `Dynamics.not_isSupercyclic_of_sq_eq_one`: low-degree polynomial obstructions on arbitrary normed spaces over `RCLike` fields.
- `Dynamics.IsStarNormal.not_isSupercyclic`, `Dynamics.IsStarNormal.not_isSupercyclic_of_exists_orthonormal_pair`: the Hilden--Wallen obstruction ruling out supercyclic normal operators on complex Hilbert spaces of dimension at least two.
- `Dynamics.isSupercyclic_id_complex`, `Dynamics.exists_isStarNormal_isCyclic_not_isSupercyclic`, `Dynamics.not_isCyclic_id_finTwo`: sharpness and separation witnesses.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Herrero 1991](https://doi.org/10.1016/0022-1236(91)90058-d), *Limits of hypercyclic and supercyclic operators*; [Ansari 1995](https://doi.org/10.1006/jfan.1995.1036), *Hypercyclic and Cyclic Vectors*; [Salas 1999](https://doi.org/10.4064/sm-135-1-55-74), *Supercyclicity and weighted shifts*


### Linear Dynamics: Seminorm Unit Spheres, Hypercyclicity, and Li-Yorke Chaos

`PaperLib.Dynamics.LinearDynamics.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Defs.lean) · 73 public theorems · 13 definitions · 948 lines

This module develops foundational definitions and characterizations for discrete topological dynamics and linear dynamics of continuous linear operators on topological modules, locally convex spaces, and seminormed or normed spaces:

- Unit spheres of seminorms (`Seminorm.unitSphere`), positivity (`Seminorm.pos_of_mem_unitSphere`), scalar normalizations and rescaling identities (`Seminorm.smul_inv_smul`, `Seminorm.cast_smul_inv_cast_smul`), and the metric unit sphere bridge (`Seminorm.unitSphere_normSeminorm`, `Seminorm.unitSphere_normSeminorm_eq_sphere`).
- Upward-directed seminorm families (`Dynamics.IsDirectedSeminormFamily`), bridged to `Subsingleton` (`Dynamics.isDirectedSeminormFamily_of_subsingleton`), `Directed`, `Monotone`, and finite suprema (`Dynamics.IsDirectedSeminormFamily.exists_finset_sup_le`).
- Discrete-time point transitivity, topological transitivity, topological mixing, and operator hypercyclicity (`Dynamics.IsTransitivePoint`, `Dynamics.IsPointTransitive`, `Dynamics.IsTopologicallyTransitive`, `Dynamics.IsTopologicallyMixing`, `Dynamics.IsHypercyclicVector`, `Dynamics.IsHypercyclic`), bridged to preimages, iterated operator powers (`Dynamics.clm_pow_apply_eq_iterate`), and monoid actions (`Dynamics.isTopologicallyTransitive_clm_iff_mulAction`).
- Li-Yorke pairs and Li-Yorke chaotic continuous linear operators (`Dynamics.IsLiYorkePair`, `Dynamics.IsLiYorkeChaotic`), including the `Filter.Frequently` proximal and Li-Yorke characterizations on $T_1$ spaces (`Dynamics.forall_nhds_exists_one_le_clm_pow_sub_mem_iff_frequently`, `Dynamics.isLiYorkePair_iff_frequently`) and nontrivial positive and negative witnesses.

**Main declarations**

- `Seminorm.unitSphere`: the unit sphere $\{x \in X \mid p(x) = 1\}$ of a seminorm $p$.
- `Dynamics.IsDirectedSeminormFamily`: upward directedness of a `SeminormFamily 𝕜 X ι`.
- `Dynamics.IsTransitivePoint`, `Dynamics.IsPointTransitive`: dense forward orbits for discrete maps $f : X \to X$.
- `Dynamics.IsTopologicallyTransitive`, `Dynamics.IsTopologicallyMixing`: topological transitivity and mixing for discrete maps $f : X \to X$.
- `Dynamics.clm_pow_apply_eq_iterate`: `(T ^ n) x = (⇑T)^[n] x` for continuous linear endomorphisms on topological modules.
- `Dynamics.IsHypercyclicVector`, `Dynamics.IsHypercyclic`: hypercyclic vectors and hypercyclic continuous linear operators $T : X \to_L[\mathbb{K}] X$ on topological modules.
- `Dynamics.isTopologicallyTransitive_clm_iff_mulAction`: equivalence between `Dynamics.IsTopologicallyTransitive (⇑T)` and `MulAction.IsTopologicallyTransitive (Submonoid.powers T.toLinearMap) X`.
- `Dynamics.IsLiYorkePair`, `Dynamics.IsLiYorkeChaotic`: Li-Yorke pairs and Li-Yorke chaotic continuous linear operators, together with `Dynamics.forall_nhds_exists_one_le_clm_pow_sub_mem_iff_frequently` and `Dynamics.isLiYorkePair_iff_frequently`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann 1999](https://doi.org/10.1090/s0273-0979-99-00788-0), *Universal families and hypercyclic operators*; [Bermúdez, Bonilla, Martínez-Giménez & Peris 2010](https://doi.org/10.1016/j.jmaa.2010.06.011), *Li–Yorke and distributionally chaotic operators*; [Bernardes, Bonilla, Müller & Peris 2014](https://doi.org/10.1017/etds.2014.20), *Li–Yorke chaos in linear dynamics*


### Linear Dynamics: Average Expansivity and Separation Witnesses

`PaperLib.Dynamics.LinearDynamics.Expansivity.Average` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/Average.lean) · 52 public theorems · 6 definitions · 1,118 lines

This module develops average expansivity for continuous linear automorphisms and average positive expansivity for continuous linear endomorphisms on topological modules, locally convex spaces generated by seminorm families, and seminormed or normed spaces, and constructs positive, negative, and separating witnesses for all linear expansivity notions (expansivity, positive expansivity, average expansivity, average positive expansivity, and uniform expansivity).

**Main declarations**

- `PaperLib.Dynamics.IsAverageExpansiveWithSeminorms`, `PaperLib.Dynamics.IsAverageExpansiveCLM`: two-sided Cesàro average expansivity of a continuous linear automorphism $T : X \simeq_L[\mathbb{K}] X$ via unboundedness of the symmetric averages $\frac{1}{2n+1} \sum_{j=-n}^{n} q(T^j x)$ over $n \in \mathbb{N}$ (equivalently $n \ge 1$).
- `PaperLib.Dynamics.IsAveragePositivelyExpansiveWithSeminorms`, `PaperLib.Dynamics.IsAveragePositivelyExpansiveCLM`: forward Cesàro average positive expansivity of a continuous linear endomorphism $S : X \to_L[\mathbb{K}] X$ via unboundedness of $\frac{1}{n+1} \sum_{j=0}^{n} q(S^j x)$ over $n \in \mathbb{N}$ (equivalently $\frac{1}{n} \sum_{j=0}^{n-1} q(S^j x)$ over $n \ge 1$).
- `PaperLib.Dynamics.isAverageExpansiveCLM_iff_withSeminorms`, `PaperLib.Dynamics.isAveragePositivelyExpansiveCLM_iff_withSeminorms`: unconditional seminorm-family independence on locally convex spaces generated by any seminorm family.
- `PaperLib.Dynamics.isAverageExpansiveCLM_normed_iff`, `PaperLib.Dynamics.isAveragePositivelyExpansiveCLM_normed_iff`: seminormed-space characterizations.
- `PaperLib.Dynamics.IsUniformlyExpansiveCLM.isAverageExpansiveCLM`, `PaperLib.Dynamics.IsAverageExpansiveCLM.isExpansiveCLM`, `PaperLib.Dynamics.IsAveragePositivelyExpansiveCLM.isPositivelyExpansiveCLM`: hierarchy implications between uniform expansivity, average expansivity, and expansivity.
- `PaperLib.Dynamics.isAverageExpansiveCLM_symm_iff`, `PaperLib.Dynamics.IsAveragePositivelyExpansiveCLM.isAverageExpansiveCLM`, `PaperLib.Dynamics.IsAveragePositivelyExpansiveCLM.isAverageExpansiveCLM_of_symm`, `PaperLib.Dynamics.hyperbolicDiagEquiv`: symmetry under inversion, implication from forward or backward average positive expansivity to average expansivity, and hyperbolic counterexample showing the converse fails.
- `PaperLib.Dynamics.exists_isPositivelyExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_not_isPositivelyExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_isPositivelyExpansiveCLM`, `PaperLib.Dynamics.exists_not_isPositivelyExpansiveCLM`, `PaperLib.Dynamics.exists_isExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_not_isExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_isExpansiveCLM`, `PaperLib.Dynamics.exists_not_isExpansiveCLM`, `PaperLib.Dynamics.exists_isUniformlyExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_not_isUniformlyExpansiveWithSeminorms`, `PaperLib.Dynamics.exists_isUniformlyExpansiveCLM`, `PaperLib.Dynamics.exists_not_isUniformlyExpansiveCLM`, `PaperLib.Dynamics.exists_isUniformlyExpansiveCLM_and_not_isPositivelyExpansiveCLM`, `PaperLib.Dynamics.exists_isAverageExpansiveCLM`, `PaperLib.Dynamics.exists_not_isAverageExpansiveCLM`, `PaperLib.Dynamics.exists_isAveragePositivelyExpansiveCLM`, `PaperLib.Dynamics.exists_not_isAveragePositivelyExpansiveCLM`: nontrivial positive, negative, and separating witnesses across `ℝ` and `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Non-vacuity and strict separation of uniform expansivity from positive expansivity for continuous linear operators (Eisenberg–Hedlund 1970; Bernardes–Cirilo–Darji–Messaoudi–Pujals 2018; Bernardes–Messaoudi 2020). (13 declarations; Eisenberg & Hedlund 1970; Bernardes, Cirilo, Darji et al. 2017; Bernardes & Messaoudi 2020; Bayart & Matheron 2009)

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*; [Eisenberg & Hedlund 1970](https://doi.org/10.2140/pjm.1970.34.647), *Expansive automorphisms of Banach spaces*


### Linear Dynamics: Expansivity Definitions and Seminorm Characterizations

`PaperLib.Dynamics.LinearDynamics.Expansivity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/Basic.lean) · 24 public theorems · 6 definitions · 526 lines

This module develops foundational definitions and seminorm-family characterizations for expansivity, positive expansivity, and uniform expansivity of continuous linear operators and continuous linear automorphisms on topological modules, locally convex spaces generated by seminorm families, and seminormed spaces.

**Main declarations**

- `Dynamics.toContinuousLinearMap_pow`, `Dynamics.cle_pow_apply_eq_clm_pow_apply`, `Dynamics.cle_pow_apply_eq_iterate`: compatibility of natural-number powers of `X ≃L[𝕜] X` with coercion to `X →L[𝕜] X` and functional iteration.
- `Dynamics.IsExpansiveWithSeminorms`, `Dynamics.IsExpansiveCLM`: two-sided expansivity of a continuous linear automorphism $T : X \simeq_L[\mathbb{K}] X$.
- `Dynamics.IsPositivelyExpansiveWithSeminorms`, `Dynamics.IsPositivelyExpansiveCLM`: forward positive expansivity of a continuous linear endomorphism $S : X \to_L[\mathbb{K}] X$.
- `Dynamics.IsUniformlyExpansiveWithSeminorms`, `Dynamics.IsUniformlyExpansiveCLM`: uniform expansivity of $T : X \simeq_L[\mathbb{K}] X$ via unit-sphere decompositions $S_q = S^+ \cup S^-$.
- `WithSeminorms.isExpansiveCLM_iff`, `WithSeminorms.isPositivelyExpansiveCLM_iff`, `WithSeminorms.isUniformlyExpansiveCLM_of_seminorms`, `WithSeminorms.isUniformlyExpansiveCLM_iff`: seminorm-family independence on locally convex spaces.
- `Dynamics.isExpansiveCLM_normed_iff`, `Dynamics.isPositivelyExpansiveCLM_normed_iff`, `Dynamics.isUniformlyExpansiveCLM_normed_iff`: seminormed-space characterizations.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Dynamical Obstructions and Exponential Growth for Uniformly Expansive Operators

`PaperLib.Dynamics.LinearDynamics.Expansivity.Obstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/Obstructions.lean) · 7 public theorems · 0 definitions · 518 lines

This module proves dynamical obstructions and exponential orbit growth for uniformly expansive continuous linear automorphisms on Hausdorff locally convex spaces and normed spaces, following Bernardes, Caraballo, Darji, Fávaro, and Peris and Bernardes, Cirilo, Darji, Messaoudi, and Pujals.

**Main declarations**

- `Dynamics.IsUniformlyExpansiveCLM.isExpansiveCLM`: every uniformly expansive automorphism on a Hausdorff locally convex space is expansive.
- `Dynamics.IsUniformlyExpansiveCLM.not_isLiYorkePair`, `Dynamics.IsUniformlyExpansiveCLM.not_isLiYorkeChaotic`, `Dynamics.IsUniformlyExpansiveCLM.not_isTopologicallyTransitive`, `Dynamics.IsUniformlyExpansiveCLM.not_isHypercyclic`: dynamical obstructions for uniformly expansive automorphisms on Hausdorff locally convex spaces.
- `Dynamics.IsUniformlyExpansiveCLM.exists_norm_sphere_exp_growth`, `Dynamics.IsUniformlyExpansiveCLM.exists_exp_orbit_growth`: uniform exponential orbit growth on normed spaces.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Permanence Properties of Linear Expansivity

`PaperLib.Dynamics.LinearDynamics.Expansivity.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/Permanence.lean) · 67 public theorems · 8 definitions · 1,001 lines

This module establishes permanence properties of expansivity, average expansivity, uniform expansivity, and their forward positive counterparts for continuous linear automorphisms and endomorphisms on topological modules and polynormable (locally convex) spaces:

1. **Inversion symmetry** (`T ↔ T.symm`) for `IsExpansiveCLM`, `IsAverageExpansiveCLM`, and `IsUniformlyExpansiveCLM` (and seminorm-family variants).
2. **Unimodular scalar multiplication** (`smulUnitCLE lam hlam T` and `lam • S` with `‖lam‖ = 1`) with direct equivalences and three-way `List.TFAE` characterizations for all six properties.
3. **Nonzero integer and positive natural powers** (`T ^ k` for `k ≠ 0 : ℤ` and `S ^ k` for `0 < k : ℕ`) with direct equivalences and three-way `List.TFAE` characterizations for all six properties.
4. **Invariant submodule restriction** (`invariantSubmoduleCLE`, `invariantSubmoduleCLEOfImageEq`, and `ContinuousLinearMap.restrict`) for all six properties (requiring `PolynormableSpace 𝕜 X` over an `RCLike` field for the two uniform notions).
5. **Topological linear conjugacy** (`φ (T x) = S (φ x)`) for all six properties.

**Main declarations**

- **Inversion symmetry**: `Dynamics.isExpansiveWithSeminorms_symm_iff`, `Dynamics.IsExpansiveCLM.symm`, `Dynamics.isExpansiveCLM_symm_iff`, `Dynamics.IsAverageExpansiveCLM.symm`, `Dynamics.isUniformlyExpansiveWithSeminorms_symm_iff`, `Dynamics.IsUniformlyExpansiveCLM.symm`, `Dynamics.isUniformlyExpansiveCLM_symm_iff`.
- **Unimodular scaling**: `Dynamics.smulUnitCLE`, `Dynamics.smulUnitCLE_def`, and `_iff` / `_tfae` equivalences for all six notions (`IsExpansiveCLM`, `IsAverageExpansiveCLM`, `IsUniformlyExpansiveCLM`, `IsPositivelyExpansiveCLM`, `IsAveragePositivelyExpansiveCLM`, `IsUniformlyPositivelyExpansiveCLM`).
- **Nonzero integer & positive natural powers**: `is*ExpansiveCLM_zpow_iff` / `_tfae` (two-sided) and `is*PositivelyExpansiveCLM_pow_iff` / `_tfae` (forward) for all six notions.
- **Invariant submodules**: `Dynamics.invariantSubmoduleCLE`, `Dynamics.invariantSubmoduleCLEOfImageEq`, `Dynamics.image_coe_eq_iff_mem_and_symm_mem`, `WithSeminorms.isUniformlyExpansiveCLM_invariantSubmoduleCLE`, and restriction theorems for all six notions.
- **Topological linear conjugacy**: `is*ExpansiveCLM_iff_of_conjugate` for all six notions.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Products, External Direct Sums, and Finite Topological Direct Sums

`PaperLib.Dynamics.LinearDynamics.Expansivity.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/Product.lean) · 51 public theorems · 10 definitions · 900 lines

This module establishes permanence of linear expansivity under arbitrary topological products, external direct sums endowed with the subspace topology of the product, and finite topological direct sums:

1. **Arbitrary products and external direct sums**: for any family $(X_\ell)_{\ell \in L}$ of topological $\mathbb{K}$-modules and coordinatewise automorphisms $T_\ell : X_\ell \simeq_L X_\ell$, the product operator $\prod_{\ell \in L} T_\ell$ (`Dynamics.piCLE T`), its restriction to the finitely supported external direct sum $\bigoplus_{\ell \in L} X_\ell$ (`Dynamics.directSumCLE T`), and the family $(T_\ell)_{\ell \in L}$ are simultaneously expansive, average expansive, and (on polynormable spaces over `RCLike` fields) uniformly expansive. The analogous three-way equivalences hold for forward positive, average positive, and uniform positive expansivity of coordinatewise endomorphisms `ContinuousLinearMap.piMap S` and `Dynamics.directSumCLM S`.
2. **Finite topological direct sums**: if $X = Y_1 \oplus \cdots \oplus Y_m$ is a finite topological direct sum (`Dynamics.IsTopologicalDirectSum Y`) and $T : X \simeq_L X$ satisfies $T(Y_i) \subseteq Y_i$ for every $i$, then automatically $T^{-1}(Y_i) \subseteq Y_i$ (hence $T(Y_i) = Y_i$) for every $i$, and $T$ has any of the expansivity properties if and only if each restriction $T|_{Y_i}$ does. The analogous equivalences hold for forward-invariant endomorphisms $S : X \to_L X$ and the three positive expansivity properties.

**Main declarations**

- `Dynamics.piCLE`, `Dynamics.piCLE_def`, `Dynamics.piCLE_apply`, `Dynamics.piCLE_symm_apply`, `Dynamics.piCLE_pow_apply`, `Dynamics.piCLE_symm_pow_apply`, `Dynamics.piCLE_zpow_apply`: coordinatewise product automorphism $\prod_{\ell \in L} T_\ell$ and `@[simp]` iterate API.
- `Dynamics.finiteSupportSubmodule`, `Dynamics.finiteSupportSubmodule_def`, `Dynamics.mem_finiteSupportSubmodule_iff`: the external direct sum $\bigoplus_{\ell \in L} X_\ell$ realized as a submodule of $\prod_{\ell \in L} X_\ell$ with the induced product topology.
- `Dynamics.directSumCLE`, `Dynamics.directSumCLE_def`, `Dynamics.coe_directSumCLE_apply`, `Dynamics.coe_directSumCLE_symm_apply`, `Dynamics.coe_directSumCLE_pow_apply`, `Dynamics.coe_directSumCLE_symm_pow_apply`, `Dynamics.coe_directSumCLE_zpow_apply`, `Dynamics.directSumCLM`, `Dynamics.coe_directSumCLM_apply`: coordinatewise automorphisms and endomorphisms on the finitely supported external direct sum.
- `Dynamics.isExpansiveCLM_piCLE_tfae`, `Dynamics.isExpansiveCLM_piCLE_iff`, `Dynamics.isExpansiveCLM_directSumCLE_iff`, `Dynamics.isAverageExpansiveCLM_piCLE_tfae`, `Dynamics.isAverageExpansiveCLM_piCLE_iff`, `Dynamics.isAverageExpansiveCLM_directSumCLE_iff`, `Dynamics.isUniformlyExpansiveCLM_piCLE_tfae`, `Dynamics.isUniformlyExpansiveCLM_piCLE_iff`, `Dynamics.isUniformlyExpansiveCLM_directSumCLE_iff`, `WithSeminorms.isUniformlyExpansiveCLM_piCLE_tfae`.
- `Dynamics.isPositivelyExpansiveCLM_piMap_tfae`, `Dynamics.isPositivelyExpansiveCLM_piMap_iff`, `Dynamics.isAveragePositivelyExpansiveCLM_piMap_tfae`, `Dynamics.isAveragePositivelyExpansiveCLM_piMap_iff`, `Dynamics.isUniformlyPositivelyExpansiveCLM_piMap_tfae`, `Dynamics.isUniformlyPositivelyExpansiveCLM_piMap_iff`.
- `Dynamics.IsTopologicalDirectSum`, `Dynamics.IsTopologicalDirectSum.equiv`, `Dynamics.IsTopologicalDirectSum.symm_mem_of_mem`, `Dynamics.IsTopologicalDirectSum.image_coe_eq`, `Dynamics.IsTopologicalDirectSum.isExpansiveCLM_iff`, `Dynamics.IsTopologicalDirectSum.isAverageExpansiveCLM_iff`, `Dynamics.IsTopologicalDirectSum.isUniformlyExpansiveCLM_iff`, `Dynamics.IsTopologicalDirectSum.isPositivelyExpansiveCLM_iff`, `Dynamics.IsTopologicalDirectSum.isAveragePositivelyExpansiveCLM_iff`, `Dynamics.IsTopologicalDirectSum.isUniformlyPositivelyExpansiveCLM_iff`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Uniform Positive Expansivity and the Directed-Seminorm Counterexample

`PaperLib.Dynamics.LinearDynamics.Expansivity.UniformPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Expansivity/UniformPositive.lean) · 25 public theorems · 4 definitions · 658 lines

This module develops uniform positive expansivity for continuous linear endomorphisms on topological modules, locally convex spaces generated by seminorm families, and seminormed spaces, establishes its position in the linear expansivity hierarchy, and constructs the coordinate-seminorm counterexample proving that upward directedness of the generating seminorm family is strictly necessary for seminorm-family independence of both uniform expansivity and uniform positive expansivity.

**Main declarations**

- `Dynamics.IsUniformlyPositivelyExpansiveWithSeminorms`, `Dynamics.IsUniformlyPositivelyExpansiveCLM`: uniform positive expansivity of a continuous linear endomorphism $S : X \to_L[\mathbb{K}] X$ via uniform divergence on seminorm unit spheres.
- `WithSeminorms.isUniformlyPositivelyExpansiveCLM_of_seminorms`, `WithSeminorms.isUniformlyPositivelyExpansiveCLM_iff`, `Dynamics.isUniformlyPositivelyExpansiveCLM_normed_iff`: unconditional upgrade from any generating family, bidirectional equivalence for upward-directed families, and seminormed-space characterization.
- `Dynamics.IsUniformlyPositivelyExpansiveCLM.isAveragePositivelyExpansiveCLM`, `Dynamics.IsUniformlyPositivelyExpansiveCLM.isPositivelyExpansiveCLM`, `Dynamics.IsUniformlyPositivelyExpansiveWithSeminorms.isUniformlyExpansiveWithSeminorms`, `Dynamics.isUniformlyExpansiveWithSeminorms_of_symm`, `Dynamics.IsUniformlyPositivelyExpansiveCLM.isUniformlyExpansiveCLM`, `Dynamics.IsUniformlyPositivelyExpansiveCLM.isUniformlyExpansiveCLM_of_symm`: hierarchy implications connecting uniform positive expansivity to average positive expansivity, positive expansivity, and two-sided uniform expansivity.
- `Dynamics.planeCoordSeminorm`, `Dynamics.withSeminorms_planeCoordSeminorm`, `Dynamics.not_isDirectedSeminormFamily_planeCoordSeminorm`, `Dynamics.doubleSwapPlaneEquiv`, `Dynamics.isUniformlyPositivelyExpansiveCLM_doubleSwapPlaneEquiv`, `Dynamics.isUniformlyExpansiveCLM_doubleSwapPlaneEquiv`, `Dynamics.not_isUniformlyPositivelyExpansiveWithSeminorms_planeCoord_doubleSwapPlaneEquiv`, `Dynamics.not_isUniformlyExpansiveWithSeminorms_planeCoord_doubleSwapPlaneEquiv`: counterexample on $\mathbb{R} \times \mathbb{R}$ showing that upward directedness cannot be omitted from seminorm-family independence for uniform positive expansivity or uniform expansivity.
- `Dynamics.exists_isUniformlyPositivelyExpansiveCLM`, `Dynamics.exists_not_isUniformlyPositivelyExpansiveCLM`: nontrivial positive and negative witnesses.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Frequent Hypercyclicity, Linear Devaney Chaos, and Criteria

`PaperLib.Dynamics.LinearDynamics.FrequentHypercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/FrequentHypercyclicity.lean) · 28 public theorems · 10 definitions · 1,111 lines

This module develops continuous-linear-operator Devaney chaos bridges and criteria (reusing the canonical `Dynamics.IsDevaneyChaotic`), frequent hypercyclicity (`Dynamics.IsFrequentlyHypercyclicVector`, `Dynamics.IsFrequentlyHypercyclic`), conjugacy invariance, the subset-map Hypercyclicity Criterion, the TVS Godefroy--Shapiro Criterion, the Frequent Hypercyclicity Criterion via a pairwise-disjoint positive-lower-density separation lemma, the ergodic implication for full-support Borel probability measures, and concrete Banach-space and real witnesses.

**Main declarations**

- `Dynamics.isDevaneyChaotic_clm_iff_isHypercyclic`, `Dynamics.IsDevaneyChaotic.of_continuousLinearEquiv`, `Dynamics.span_rootOfUnity_eigenvectors_subset_periodicPts`, `Dynamics.isDevaneyChaotic_of_isHypercyclic_of_dense_span_rootOfUnity_eigenvectors`.
- `Dynamics.IsFrequentlyHypercyclicVector`, `Dynamics.isFrequentlyHypercyclicVector_def`, `Dynamics.isFrequentlyHypercyclicVector_iff`, `Dynamics.IsFrequentlyHypercyclic`, `Dynamics.isFrequentlyHypercyclic_def`, `Dynamics.isFrequentlyHypercyclic_iff`, `Dynamics.isFrequentlyHypercyclicVector_iff_liminf_prefixCard_succ`, `Dynamics.IsFrequentlyHypercyclicVector.isHypercyclicVector`, `Dynamics.IsFrequentlyHypercyclic.isHypercyclic`, `Dynamics.IsHypercyclicVector.of_continuousLinearEquiv`, `Dynamics.IsHypercyclic.of_continuousLinearEquiv`, `Dynamics.IsFrequentlyHypercyclicVector.of_continuousLinearEquiv`, `Dynamics.IsFrequentlyHypercyclic.of_continuousLinearEquiv`.
- `Dynamics.isHypercyclic_of_dense_tendsto_zero_on`, `Dynamics.isTopologicallyMixing_of_dense_span_eigenspaces`, `Dynamics.isHypercyclic_of_dense_span_eigenspaces`, `Dynamics.span_iUnion_ker_eq_span_eigenvectors`, `Dynamics.isTopologicallyMixing_of_dense_span_ker`, `Dynamics.isHypercyclic_of_dense_span_ker`.
- `Dynamics.exists_pairwise_disjoint_lowerNaturalDensity_pos_sep`, `Dynamics.isFrequentlyHypercyclic_of_criterion`, `Dynamics.ae_isFrequentlyHypercyclicVector_of_ergodic`, `Dynamics.isFrequentlyHypercyclic_of_ergodic`.
- `Dynamics.exists_isFrequentlyHypercyclic_and_isDevaneyChaotic_lp`, `Dynamics.not_isFrequentlyHypercyclic_two_smul_id`, `Dynamics.not_isDevaneyChaotic_two_smul_id`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*; [Bonilla & Grosse-Erdmann 2007](https://doi.org/10.1017/s014338570600085x), *Frequently hypercyclic operators and vectors*; [Menet 2015](https://doi.org/10.1090/tran/6808), *Linear chaos and frequent hypercyclicity*


### Positive-Iterate Orbits, Conjugacy Invariances, and Hypercyclic Subspaces

`PaperLib.Dynamics.LinearDynamics.FrequentHypercyclicity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/FrequentHypercyclicity/Basic.lean) · 36 public theorems · 2 definitions · 506 lines

This module develops positive-iterate orbit equivalence on perfect $T_1$ spaces (`Dynamics.dense_range_pow_succ_iff_isHypercyclicVector`, `Dynamics.exists_dense_range_pow_succ_iff_isHypercyclic`), CLM characterizations and conjugacy invariances for hypercyclicity, frequent hypercyclicity (`Dynamics.IsFrequentlyHypercyclicVector`, `Dynamics.IsFrequentlyHypercyclic`), Devaney chaos (`Dynamics.isDevaneyChaotic_clm_iff_isHypercyclic_and_dense_periodicPts`), and hypercyclic subspaces (`Dynamics.IsHypercyclicSubspace`, `Dynamics.HasHypercyclicSubspace`), together with topological and continuous linear conjugacy equivalences.

**Main declarations**

- `Dynamics.dense_range_iterate_succ_iff_isTransitivePoint`, `Dynamics.dense_range_pow_succ_iff_isHypercyclicVector`, `Dynamics.exists_dense_range_pow_succ_iff_isHypercyclic`, `Dynamics.dense_range_pow_succ_iff_isHypercyclicVector_of_tvs`, `Dynamics.exists_dense_range_pow_succ_iff_isHypercyclic_of_tvs`.
- `Dynamics.isFrequentlyHypercyclicVector_iff_pos_iterates`.
- `Dynamics.IsHypercyclicVector.map_conj`, `Dynamics.isHypercyclicVector_iff_of_conjugate`, `Dynamics.isHypercyclic_iff_of_conjugate`, `Dynamics.IsFrequentlyHypercyclicVector.map_conj`, `Dynamics.isFrequentlyHypercyclicVector_iff_of_conjugate`, `Dynamics.isFrequentlyHypercyclic_iff_of_conjugate`, `ContinuousLinearEquiv.isHypercyclic_conj_iff`, `ContinuousLinearEquiv.isHypercyclic_arrowCongr_iff`, `ContinuousLinearEquiv.isFrequentlyHypercyclic_conj_iff`, `ContinuousLinearEquiv.isFrequentlyHypercyclic_arrowCongr_iff`.
- `Dynamics.isDevaneyChaotic_clm_iff_isHypercyclic_and_dense_periodicPts`, `Dynamics.isDevaneyChaotic_clm_iff_of_tvs`, `Dynamics.isTopologicallyTransitive_iff_of_conjugate`, `Dynamics.isTopologicallyMixing_iff_of_conjugate`, `Dynamics.dense_periodicPts_iff_of_conjugate`, `Dynamics.isDevaneyChaotic_iff_of_conjugate`, `Homeomorph.isDevaneyChaotic_conj_iff`, `ContinuousLinearEquiv.isTopologicallyMixing_conj_iff`, `ContinuousLinearEquiv.dense_periodicPts_conj_iff`, `ContinuousLinearEquiv.isDevaneyChaotic_conj_iff`, `ContinuousLinearEquiv.isDevaneyChaotic_arrowCongr_iff`.
- `Dynamics.IsHypercyclicSubspace`, `Dynamics.isHypercyclicSubspace_def`, `Dynamics.isHypercyclicSubspace_iff`, `Dynamics.HasHypercyclicSubspace`, `Dynamics.hasHypercyclicSubspace_def`, `Dynamics.hasHypercyclicSubspace_iff`, `Dynamics.HasHypercyclicSubspace.isHypercyclic`, `Dynamics.IsHypercyclicSubspace.map_conj`, `Dynamics.hasHypercyclicSubspace_iff_of_conjugate`, `ContinuousLinearEquiv.hasHypercyclicSubspace_conj_iff`, `ContinuousLinearEquiv.hasHypercyclicSubspace_arrowCongr_iff`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bourdon 1993](https://doi.org/10.1090/s0002-9939-1993-1148021-4), *Invariant Manifolds of Hypercyclic Vectors*; [Bès 1999](https://doi.org/10.1090/s0002-9939-99-04720-6), *Invariant manifolds of hypercyclic vectors for the real scalar case*; [Ansari 1995](https://doi.org/10.1006/jfan.1995.1036), *Hypercyclic and Cyclic Vectors*


### The Bonilla--Grosse-Erdmann Frequent Hypercyclicity Criterion

`PaperLib.Dynamics.LinearDynamics.FrequentHypercyclicity.Criterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/FrequentHypercyclicity/Criterion.lean) · 14 public theorems · 1 definitions · 414 lines

This module defines the Frequent Hypercyclicity Criterion (`Dynamics.SatisfiesFrequentHypercyclicityCriterion`) for continuous linear operators on topological modules, establishes its ambient-map, permutation-convergence, and topological linear conjugacy equivalences, and proves its core dynamical consequences: topological mixing, topological transitivity, dense periodic points (Grosse-Erdmann--Peris), Devaney chaos, frequent hypercyclicity, and hypercyclicity on separable Banach spaces.

**Main declarations**

- `Dynamics.SatisfiesFrequentHypercyclicityCriterion`, `Dynamics.satisfiesFrequentHypercyclicityCriterion_def`, `Dynamics.satisfiesFrequentHypercyclicityCriterion_iff`, `Dynamics.satisfiesFrequentHypercyclicityCriterion_iff_mapsTo`, `Dynamics.satisfiesFrequentHypercyclicityCriterion_of_mapsTo`, `Dynamics.satisfiesFrequentHypercyclicityCriterion_iff_perm`.
- `Dynamics.satisfiesFrequentHypercyclicityCriterion_iff_of_conjugate`, `ContinuousLinearEquiv.satisfiesFrequentHypercyclicityCriterion_conj_iff`, `ContinuousLinearEquiv.satisfiesFrequentHypercyclicityCriterion_arrowCongr_iff`.
- `Dynamics.SatisfiesFrequentHypercyclicityCriterion.isTopologicallyMixing`, `Dynamics.SatisfiesFrequentHypercyclicityCriterion.isTopologicallyTransitive`, `Dynamics.SatisfiesFrequentHypercyclicityCriterion.dense_periodicPts`, `Dynamics.SatisfiesFrequentHypercyclicityCriterion.isDevaneyChaotic`, `Dynamics.SatisfiesFrequentHypercyclicityCriterion.isFrequentlyHypercyclic`, `Dynamics.SatisfiesFrequentHypercyclicityCriterion.isHypercyclic`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bonilla & Grosse-Erdmann 2007](https://doi.org/10.1017/s014338570600085x), *Frequently hypercyclic operators and vectors*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*; [Bonilla & Grosse-Erdmann 2018](https://doi.org/10.1007/s13163-018-0260-y), *Upper frequent hypercyclicity and related notions*


### Rolewicz Shifts on $C_0(\mathbb{N}, \mathbb{K})$ and Contraction Obstructions

`PaperLib.Dynamics.LinearDynamics.FrequentHypercyclicity.RolewiczShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/FrequentHypercyclicity/RolewiczShift.lean) · 14 public theorems · 1 definitions · 293 lines

This module defines the unweighted backward shift `Dynamics.c0BackwardShift` on $C_0(\mathbb{N}, \mathbb{K})$, establishes separability `Dynamics.separableSpace_c0_nat`, proves that the Rolewicz shift $c \cdot B$ satisfies the Frequent Hypercyclicity Criterion (and is hence frequently hypercyclic, topologically mixing, Devaney chaotic, and hypercyclic) whenever $1 < \|c\|$ over a complete separable normed field, establishes contraction obstructions against the Frequent Hypercyclicity Criterion and frequent hypercyclicity, and constructs a joint `[Nontrivial]` Banach-space witness `Dynamics.exists_nontrivial_rolewicz_and_contraction_c0`.

**Main declarations**

- `Dynamics.c0BackwardShift`, `Dynamics.c0BackwardShift_apply`, `Dynamics.c0BackwardShift_def`, `Dynamics.norm_c0BackwardShift_le`.
- `Dynamics.separableSpace_c0_nat`.
- `Dynamics.satisfiesFrequentHypercyclicityCriterion_smul_c0BackwardShift`, `Dynamics.isTopologicallyMixing_smul_c0BackwardShift`, `Dynamics.dense_periodicPts_smul_c0BackwardShift`, `Dynamics.isDevaneyChaotic_smul_c0BackwardShift`, `Dynamics.isFrequentlyHypercyclic_smul_c0BackwardShift`, `Dynamics.isHypercyclic_smul_c0BackwardShift`.
- `Dynamics.not_satisfiesFrequentHypercyclicityCriterion_of_norm_apply_le`, `Dynamics.not_satisfiesFrequentHypercyclicityCriterion_of_opNorm_le_one`, `Dynamics.not_isFrequentlyHypercyclic_of_opNorm_le_one`.
- `Dynamics.exists_nontrivial_rolewicz_and_contraction_c0`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Rolewicz 1969](https://doi.org/10.4064/sm-32-1-17-22), *On orbits of elements*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*; [Bayart & Ruzsa 2013](https://doi.org/10.1017/etds.2013.77), *Difference sets and frequently hypercyclic weighted shifts*


### Unconditional Series Convergence and Permutation Equivalences

`PaperLib.Dynamics.LinearDynamics.FrequentHypercyclicity.Unconditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/FrequentHypercyclicity/Unconditional.lean) · 4 public theorems · 1 definitions · 241 lines

This module establishes the permutation characterization of unconditional series convergence on complete seminormed additive commutative groups: a series `∑' n, u n` converges unconditionally if and only if the rearranged partial sums `∑ k ∈ Finset.range N, u (σ k)` converge for every permutation `σ : Equiv.Perm ℕ`, together with the three-way equivalence `Dynamics.unconditional_summable_tfae` combining net summability, Cauchy finite-subset norm vanishing, and permutation convergence.

**Main declarations**

- `HasSum.tendsto_sum_perm_nat`: every unconditionally convergent series converges under every permutation of `ℕ`.
- `Dynamics.summable_of_forall_perm_tendsto_sum_nat`: Riemann--Orlicz converse on complete seminormed additive commutative groups.
- `Dynamics.summable_iff_forall_perm_tendsto_sum_nat`: biconditional between `Summable u` and convergence of all rearranged partial sums.
- `Dynamics.unconditional_summable_tfae`: three-way TFAE linking `Summable u`, Cauchy finite-subset vanishing, and permutation convergence.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bonilla & Grosse-Erdmann 2007](https://doi.org/10.1017/s014338570600085x), *Frequently hypercyclic operators and vectors*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*


### Bayart–Grivaux Gaussian Ergodicity Theorem

`PaperLib.Dynamics.LinearDynamics.GaussianErgodicity.Ergodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/GaussianErgodicity/Ergodicity.lean) · 8 public theorems · 2 definitions · 1,214 lines

This module proves the Bayart–Grivaux Gaussian ergodicity theorem: every continuous $\mathbb{C}$-linear operator on a separable complex Hilbert space admitting a perfectly spanning set of unimodular eigenvectors supports a full-support centered complex Gaussian invariant ergodic Borel probability measure, and is consequently frequently hypercyclic with a full-measure set of frequently hypercyclic vectors.

**Main declarations**

- `Dynamics.measure_prod_diagonal_eq_zero`: the diagonal of `Circle × Circle` has product measure zero under any atomless probability measure.
- `Dynamics.tendsto_cesaro_doubleIntegral_circle`: Cesàro averages of $\iint (\overline{\mu}\nu)^n h(\mu, \nu) \, d(\sigma \otimes \sigma)$ converge to $0$ for integrable $h$ and atomless probability $\sigma$.
- `Dynamics.tendsto_cesaro_norm_sq_integral_circle`: Cesàro averages of $\left|\int \overline{\mu}^n \varphi(\mu) \, d\sigma(\mu)\right|^2$ converge to $0$ for integrable $\varphi$ and atomless probability $\sigma$.
- `Dynamics.exists_complexGaussian_ergodic_of_perfectlySpanning`: Bayart–Grivaux theorem producing a full-support complex Gaussian invariant ergodic Borel probability measure.
- `Dynamics.exists_complexGaussian_ae_isFrequentlyHypercyclicVector_of_perfectlySpanning`: full-support complex Gaussian invariant ergodic Borel probability measure whose almost every vector is frequently hypercyclic.
- `Dynamics.isFrequentlyHypercyclic_of_perfectlySpanning`: frequent hypercyclicity from a perfectly spanning set of unimodular eigenvectors.
- `Dynamics.exists_complexGaussian_ergodic_l2Nat`: positive infinite-dimensional realization on $\ell^2(\mathbb{N}, \mathbb{C})$.
- `Dynamics.not_exists_openPos_ergodic_id_complex`: negative witness on $\mathbb{C}$ for $\mathrm{id}_{\mathbb{C}}$.

**Sources**: [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Grivaux 2006](https://doi.org/10.1112/plms/pdl013), *Invariant Gaussian measures for operators on Banach spaces and linear dynamics*; [Grivaux & Matheron 2014](https://doi.org/10.1016/j.aim.2014.08.002), *Invariant measures for frequently hypercyclic operators*; [Flytzanis 1995](https://doi.org/10.1007/bf01928214), *Unimodular eigenvalues and linear chaos in Hilbert spaces*


### Complex Gaussian Measures, Perfectly Spanning Eigenvectors, and Measurable Selection

`PaperLib.Dynamics.LinearDynamics.GaussianErgodicity.Selection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/GaussianErgodicity/Selection.lean) · 27 public theorems · 5 definitions · 809 lines

This module develops the measure-theoretic and Hilbert-space foundations for Gaussian ergodicity in linear dynamics: complex symmetric Gaussian random variables, complex Gaussian Borel probability measures on complex Hilbert spaces and their transport under continuous linear equivalences, the normalized Haar probability measure on `Circle`, perfectly spanning sets of unimodular eigenvectors, measurable eigenvector field extraction via Kuratowski–Ryll-Nardzewski selection on weak-* compact metrizable balls, and concrete positive and negative witnesses (including the weighted backward shift $2B$ on $\ell^2(\mathbb{N}, \mathbb{C})$).

**Main declarations**

- `Dynamics.IsComplexSymmetricGaussian`, `Dynamics.isComplexSymmetricGaussian_iff_indepFun`, `Dynamics.isComplexSymmetricGaussian_zero`, `Dynamics.IsComplexSymmetricGaussian.conj`, `Dynamics.IsComplexSymmetricGaussian.stdComplexGaussianMeasure`.
- `Dynamics.IsComplexGaussianMeasure`, `Dynamics.isComplexGaussianMeasure_iff_inner_left`, `Dynamics.IsComplexGaussianMeasure.map_continuousLinearEquiv`, `Dynamics.isOpenPosMeasure_map_continuousLinearEquiv`, `Dynamics.measurePreserving_map_continuousLinearEquiv`, `Dynamics.ergodic_map_continuousLinearEquiv`.
- `Dynamics.haarCircleProb`, `Dynamics.dense_of_haarCircleProb_eq_one`.
- `Dynamics.HasPerfectlySpanningUnimodularEigenvectors`, `Dynamics.hasPerfectlySpanningUnimodularEigenvectors_iff_nullMeasurableSet`, `Dynamics.hasPerfectlySpanningUnimodularEigenvectors_of_forall_dense`, `Dynamics.HasPerfectlySpanningUnimodularEigenvectors.of_continuousLinearEquiv`.
- `Dynamics.exists_measurable_eigenvectorFields_of_perfectlySpanning`.
- `Dynamics.not_isComplexSymmetricGaussian_const_one`, `Dynamics.not_isComplexSymmetricGaussian_ofReal_gaussianReal`, `Dynamics.isComplexGaussianMeasure_stdComplexGaussianMeasure`, `Dynamics.not_isComplexGaussianMeasure_dirac_one`, `Dynamics.not_hasPerfectlySpanningUnimodularEigenvectors_id`, `Dynamics.exists_hasPerfectlySpanningUnimodularEigenvectors`.

**Sources**: [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Grivaux 2006](https://doi.org/10.1112/plms/pdl013), *Invariant Gaussian measures for operators on Banach spaces and linear dynamics*; [Flytzanis 1995](https://doi.org/10.1007/bf01928214), *Unimodular eigenvalues and linear chaos in Hilbert spaces*; [Grivaux & Matheron 2014](https://doi.org/10.1016/j.aim.2014.08.002), *Invariant measures for frequently hypercyclic operators*


### Hilbert-Space Right-Spectrum Criterion for Linear Shadowing

`PaperLib.Dynamics.LinearDynamics.HilbertShadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/HilbertShadowing.lean) · 3 public theorems · 0 definitions · 462 lines

This module establishes the complex Hilbert-space sufficiency criterion for the two-sided linear shadowing property in terms of the right spectrum: if an invertible bounded linear operator $U$ on a complex Hilbert space has right spectrum disjoint from the unit circle, then $U$ possesses the linear shadowing property (`Dynamics.HasLinearShadowing`).

**Main declarations**

- `ContinuousLinearMap.IsRightInvertible.isUnit_comp_adjoint`: on a complex Hilbert space, any right-invertible bounded linear operator $A$ has invertible self-adjoint product $A A^\dagger$.
- `Dynamics.hasLinearShadowing_of_disjoint_rightSpectrum`: any invertible operator $U$ on a complex Hilbert space whose right spectrum is disjoint from the unit circle has the linear shadowing property.
- `Dynamics.hasLinearShadowing_smul_refl_complex`: scalar dilation witnesses on $\mathbb{C}$ with modulus $\neq 1$ satisfying the criterion.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Linear Dynamics: Permanence Properties of Recurrence and Rigidity

`PaperLib.Dynamics.LinearDynamics.Rigidity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Rigidity/Basic.lean) · 27 public theorems · 4 definitions · 636 lines

This module establishes permanence and invariance properties for recurrence, super-recurrence, rigidity, and uniform rigidity of continuous linear operators $T : X \to_L[\mathbb{K}] X$:

1. **Topological linear conjugacy** (`e : X ≃L[𝕜] Y` with `S (e x) = e (T x)`): invariance of `IsRecurrentCLM`, `IsSuperRecurrentVector`, `IsSuperRecurrent`, `IsRigidCLM`, and `IsUniformlyRigidCLM`.
2. **Nonzero scalar scaling invariance** (`c • T` for `c ≠ 0`): invariance of `IsSuperRecurrent`.
3. **Complexification transfer** (`T.complexify`): forward preservation of `IsRigidCLM` and `IsUniformlyRigidCLM` from real normed spaces to their Taylor-normed complexifications.
4. **Power equivalences** (`T ^ p` for `p : ℕ` forward, `1 ≤ p` downward, and `∀ p ≥ 2`): forward preservation of uniform rigidity and rigidity for all `p : ℕ` (via bounded witnesses or `banach_steinhaus`), downward transfer `T ^ p → T` for `1 ≤ p` without completeness, and full positive-power equivalences.
5. **Concrete `[Nontrivial]` witnesses**: realizations for `2 • id`, shear conjugacy on $\mathbb{R} \times \mathbb{R}$, nonzero scalar multiples, complexification, and powers.

**Main declarations**

- **Topological linear conjugacy**: `Dynamics.clm_conjugate_comp_iff`, `Dynamics.clm_conjugate_eq_iff`, `Dynamics.isRecurrentCLM_iff_of_conjugate`, `Dynamics.isRecurrentCLM_iff_of_conjugate_comp`, `Dynamics.isSuperRecurrentVector_iff_of_conjugate`, `Dynamics.isSuperRecurrent_iff_of_conjugate`, `Dynamics.isSuperRecurrent_iff_of_conjugate_comp`, `Dynamics.isRigidCLM_iff_of_conjugate`, `Dynamics.isRigidCLM_iff_of_conjugate_comp`, `Dynamics.isUniformlyRigidCLM_iff_of_conjugate`, `Dynamics.isUniformlyRigidCLM_iff_of_conjugate_comp`.
- **Nonzero scalar scaling**: `Dynamics.isSuperRecurrent_smul_iff`.
- **Complexification transfer**: `Dynamics.IsRigidCLM.complexify`, `Dynamics.IsUniformlyRigidCLM.complexify`.
- **Power equivalences**: `Dynamics.isRigidCLM_of_pow`, `Dynamics.IsRigidCLM.pow_of_bdd`, `Dynamics.IsRigidCLM.pow`, `Dynamics.isRigidCLM_pow_iff`, `Dynamics.isRigidCLM_iff_forall_pow`, `Dynamics.IsUniformlyRigidCLM.pow`, `Dynamics.isUniformlyRigidCLM_of_pow`, `Dynamics.isUniformlyRigidCLM_pow_iff`, `Dynamics.isUniformlyRigidCLM_iff_forall_pow`.
- **Concrete witnesses**: `Dynamics.exists_nontrivial_rigidity_conjugate_witness`, `Dynamics.exists_nontrivial_rigidity_smul_witness`, `Dynamics.exists_nontrivial_rigidity_complexify_witness`, `Dynamics.exists_nontrivial_rigidity_pow_witness`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Costakis, Manoussos & Parissis 2013](https://doi.org/10.1007/s11785-013-0348-9), *Recurrent Linear Operators*; [Bonilla, Grosse-Erdmann, López-Martínez & Peris 2022](https://doi.org/10.1016/j.jfa.2022.109713), *Frequently recurrent operators*; [Costakis & Parissis 2012](https://doi.org/10.7146/math.scand.a-15207), *Szemerédi's theorem, frequent hypercyclicity and multiple recurrence*


### Linear Dynamics: Recurrence, Super-Recurrence, and Rigidity Definitions

`PaperLib.Dynamics.LinearDynamics.Rigidity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Rigidity/Defs.lean) · 31 public theorems · 8 definitions · 492 lines

This module introduces the foundational definitions, equivalence characterizations, hierarchy theorems, and nontrivial positive and negative witnesses for recurrence, super-recurrence, rigidity, and uniform rigidity of continuous linear operators $T : X \to_L[\mathbb{K}] X$.

**Main declarations**

- `Dynamics.IsRecurrentCLM`, `Dynamics.IsSuperRecurrentVector`, `Dynamics.IsSuperRecurrent`: recurrent operators, super-recurrent vectors, and super-recurrent operators.
- `Dynamics.IsRigidCLM`, `Dynamics.IsUniformlyRigidCLM`: rigid and uniformly rigid continuous linear operators.
- `Dynamics.IsUniformlyRigidCLM.isRigidCLM`, `Dynamics.IsRigidCLM.isRecurrentCLM`, `Dynamics.IsRecurrentCLM.isSuperRecurrent`, `Dynamics.IsHypercyclic.isRecurrentCLM`, `Dynamics.isRecurrentCLM_of_dense_recurrentSet`, `Dynamics.isSuperRecurrent_of_dense_isSuperRecurrentVector`: hierarchy implications.
- `Dynamics.exists_isRecurrentCLM`, `Dynamics.exists_not_isRecurrentCLM`, `Dynamics.exists_isSuperRecurrent`, `Dynamics.exists_not_isSuperRecurrent`, `Dynamics.exists_isRigidCLM`, `Dynamics.exists_not_isRigidCLM`, `Dynamics.exists_isUniformlyRigidCLM`, `Dynamics.exists_not_isUniformlyRigidCLM`: positive and negative `[Nontrivial]` realizations.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Costakis, Manoussos & Parissis 2013](https://doi.org/10.1007/s11785-013-0348-9), *Recurrent Linear Operators*; [Bonilla, Grosse-Erdmann, López-Martínez & Peris 2022](https://doi.org/10.1016/j.jfa.2022.109713), *Frequently recurrent operators*; [Costakis & Parissis 2012](https://doi.org/10.7146/math.scand.a-15207), *Szemerédi's theorem, frequent hypercyclicity and multiple recurrence*


### Linear Dynamics: Countable Tori, Diagonal Rigidity, and Real Rotation-Dilation Blocks

`PaperLib.Dynamics.LinearDynamics.Rigidity.Diagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Rigidity/Diagonal.lean) · 25 public theorems · 2 definitions · 574 lines

This module develops simultaneous return on countable tori, recurrence, rigidity, uniform rigidity, and point-spectrum properties for diagonal operators on sequence spaces $\ell^p(\iota, \mathbb{K})$, together with the algebra of real $2 \times 2$ rotation-dilation blocks representing multiplication by $a + b i$:

1. **Simultaneous return on countable tori**: for any countable family $u : \iota \to \mathbb{T}$ in `Circle`, sequential compactness of the countable product $\mathbb{T}^\iota$ yields a strictly increasing sequence $n_k \ge 1$ such that $(u_i)^{n_k} \to 1$ for every $i \in \iota$.
2. **Diagonal operators on $\ell^p(\iota, \mathbb{K})$**:
- Unimodular diagonal multipliers (`∀ i, ‖d i‖ = 1`) on $\ell^p(\iota, \mathbb{C})$ for countable $\iota$ and $1 \le p < \infty$ are rigid (`lp.isRigidCLM_diagonalCLM_of_norm_eq_one`).
- For nonempty $\iota$, constant-modulus diagonal multipliers (`∀ i, ‖d i‖ = R` with $R > 0$) on $\ell^p(\iota, \mathbb{C})$ ($1 \le p < \infty$, countable $\iota$) are recurrent or rigid if and only if $R = 1$ (`lp.isRecurrentCLM_diagonalCLM_iff_norm_eq_one`, `lp.isRigidCLM_diagonalCLM_iff_norm_eq_one`).
- Exact characterizations of uniform rigidity (`lp.isUniformlyRigidCLM_diagonalCLM_iff`) and point spectrum (`lp.hasEigenvalue_diagonalCLM_iff`).
3. **Real $2 \times 2$ rotation-dilation blocks**:
- `Dynamics.realTwoByTwoRotBlock a b` representing $\begin{pmatrix} a & b \\ -b & a \end{pmatrix}$ with addition, subtraction, scalar multiplication, multiplication, and complex-power formula `Dynamics.realTwoByTwoRotBlock_pow`.
4. **Concrete `[Nontrivial]` witnesses**: dyadic root-of-unity separation of rigidity and recurrence from uniform rigidity on `lp (fun _ : ℕ ↦ ℂ) 2`, and the $\pi/2$-rotation witness on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- **Countable torus return**: `Dynamics.exists_strictMono_circle_pow_tendsto_one`.
- **Sequence-space diagonal operators**: `lp.diagonalCLM_sub`, `lp.diagonalCLM_pow`, `lp.isRigidCLM_diagonalCLM_of_norm_eq_one`, `lp.eq_one_of_isRecurrentCLM_diagonalCLM`, `lp.isRecurrentCLM_diagonalCLM_iff_norm_eq_one`, `lp.isRigidCLM_diagonalCLM_iff_norm_eq_one`, `lp.isUniformlyRigidCLM_diagonalCLM_iff`, `lp.hasEigenvalue_diagonalCLM_iff`.
- **Real $2 \times 2$ rotation-dilation blocks**: `Dynamics.realTwoByTwoRotBlock`, `Dynamics.realTwoByTwoRotBlock_def`, `Dynamics.realTwoByTwoRotBlock_add`, `Dynamics.realTwoByTwoRotBlock_sub`, `Dynamics.realTwoByTwoRotBlock_smul`, `Dynamics.realTwoByTwoRotBlock_mul`, `Dynamics.realTwoByTwoRotBlock_pow`.
- **Concrete witnesses**: `Dynamics.exists_nontrivial_lp_diagonal_rigidity_witness`, `Dynamics.exists_nontrivial_realTwoByTwoRotBlock_rigid_witness`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Costakis, Manoussos & Parissis 2013](https://doi.org/10.1007/s11785-013-0348-9), *Recurrent Linear Operators*; [Bonilla, Grosse-Erdmann, López-Martínez & Peris 2022](https://doi.org/10.1016/j.jfa.2022.109713), *Frequently recurrent operators*


### Linear Dynamics: Shadowing on Locally Convex and Fréchet Spaces

`PaperLib.Dynamics.LinearDynamics.Shadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/Shadowing.lean) · 14 public theorems · 4 definitions · 657 lines

This module develops the linear shadowing property (`Dynamics.HasLinearShadowing`) for continuous linear automorphisms `T : X ≃L[𝕜] X` on topological modules, locally convex spaces generated by seminorm families, polynormable spaces, and Fréchet spaces:

- Neighborhood-based definitions of `U`-pseudotrajectories (`Dynamics.IsLinearPseudoTrajectory`), `V`-shadowing by exact two-sided orbits (`Dynamics.LinearShadows`), and the linear shadowing property (`Dynamics.HasLinearShadowing`).
- Seminorm-ball characterizations `WithSeminorms.hasLinearShadowing_iff` and `WithSeminorms.hasLinearShadowing_iff_of_directed` on spaces with generating seminorm families.
- The summable-seminorm shadowing criterion `Dynamics.HasLinearShadowing.of_seminorm_summable` on complete Hausdorff polynormable uniform additive groups and its Fréchet-space specialization `IsFrechetSpace.hasLinearShadowing_of_seminorm_summable`.
- Nontrivial positive and negative witnesses on `ℝ`: the contraction `Dynamics.halfIdCLE` (`Dynamics.hasLinearShadowing_halfIdCLE`) and the identity automorphism `ContinuousLinearEquiv.refl ℝ ℝ` (`Dynamics.not_hasLinearShadowing_refl_real`).

**Main declarations**

- `Dynamics.IsLinearPseudoTrajectory`, `Dynamics.isLinearPseudoTrajectory_def`, `Dynamics.isLinearPseudoTrajectory_iff`: two-sided `U`-pseudotrajectories of `T : X ≃L[𝕜] X`.
- `Dynamics.LinearShadows`, `Dynamics.linearShadows_def`, `Dynamics.linearShadows_iff`: `V`-shadowing of a two-sided sequence by the exact integer orbit of `x₀ : X`.
- `Dynamics.HasLinearShadowing`, `Dynamics.hasLinearShadowing_def`, `Dynamics.hasLinearShadowing_iff`: the linear shadowing property for `T : X ≃L[𝕜] X`.
- `WithSeminorms.hasLinearShadowing_iff`, `WithSeminorms.hasLinearShadowing_iff_of_directed`: seminorm-ball characterizations of `Dynamics.HasLinearShadowing`.
- `Dynamics.HasLinearShadowing.of_seminorm_summable`, `IsFrechetSpace.hasLinearShadowing_of_seminorm_summable`: sufficient summability criterion for linear shadowing on complete Hausdorff polynormable spaces and Fréchet spaces.
- `Dynamics.halfIdCLE`, `Dynamics.halfIdCLE_apply`, `Dynamics.halfIdCLE_symm_apply`, `Dynamics.hasLinearShadowing_halfIdCLE`, `Dynamics.not_hasLinearShadowing_refl_real`: positive and negative linear shadowing witnesses on `ℝ`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Peris 2024](https://doi.org/10.1016/j.aim.2024.109539), *On shadowing and chain recurrence in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*


### Expansivity, Hyperbolicity, and the Spectral Conjecture for Topological Shadowing

`PaperLib.Dynamics.LinearDynamics.TopologicalShadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/TopologicalShadowing.lean) · 11 public theorems · 2 definitions · 528 lines

Flags: states conjecture(s)

This module develops normed unit-sphere characterizations of expansive and uniformly expansive continuous linear automorphisms (`Dynamics.IsExpansiveCLM` and `Dynamics.IsUniformlyExpansiveCLM`), hyperbolic continuous linear automorphisms on complex normed spaces (`Dynamics.IsHyperbolicCLM`), Gelfand spectral-radius power decay and spectral inversion across the unit circle, and the open spectral characterization conjecture for topological shadowing of invertible bounded linear operators on complex Banach spaces:

1. **Unit-sphere normed characterizations of `IsExpansiveCLM` and `IsUniformlyExpansiveCLM` (`Dynamics.isExpansiveCLM_iff_forall_norm_eq_one`, `Dynamics.isUniformlyExpansiveCLM_iff_exists_forall_norm_eq_one`)**: equivalence between seminorm-based linear expansivity / uniform expansivity and the unit-sphere norm conditions `∀ x, ‖x‖ = 1 → ∃ n : ℤ, 2 ≤ ‖(L ^ n) x‖` and `∃ m : ℕ, ∀ x, ‖x‖ = 1 → 2 ≤ ‖(L ^ m) x‖ ∨ 2 ≤ ‖(L.symm ^ m) x‖`.
2. **Hyperbolic linear automorphisms and spectral-radius decay (`Dynamics.IsHyperbolicCLM`, `Dynamics.exists_norm_pow_le_of_spectrum_subset_ball`, `Dynamics.spectrum_symm_subset_ball_of_subset_compl_closedBall`, `Dynamics.spectrum_symm_subset_compl_closedBall_of_subset_ball`)**: hyperbolicity (`Disjoint (spectrum ℂ (L : X →L[ℂ] X)) (Metric.sphere 0 1)`), exponential norm decay when `spectrum ℂ B ⊆ Metric.ball 0 1`, and inversion of spectral containment between `Metric.ball 0 1` and `(Metric.closedBall 0 1)ᶜ`.
3. **Open spectral conjecture (`Dynamics.TopologicalShadowingSpectrumConjecture`)**: the conjecture that `L : X ≃L[ℂ] X` on a nontrivial complex Banach space has the topological shadowing property if and only if its spectrum lies either inside `Metric.ball 0 1` or outside `Metric.closedBall 0 1`.

**Main declarations**

- `Dynamics.isExpansiveCLM_iff_forall_norm_eq_one`: unit-sphere characterization of `Dynamics.IsExpansiveCLM` on normed spaces over `ℝ` or `ℂ`.
- `Dynamics.isUniformlyExpansiveCLM_iff_exists_forall_norm_eq_one`: unit-sphere characterization of `Dynamics.IsUniformlyExpansiveCLM` on normed spaces over `ℝ` or `ℂ`.
- `Dynamics.IsHyperbolicCLM`, `Dynamics.isHyperbolicCLM_iff_forall_norm_ne_one`: hyperbolic continuous linear automorphisms on complex normed spaces.
- `Dynamics.exists_norm_pow_le_of_spectrum_subset_ball`, `Dynamics.spectrum_symm_subset_ball_of_subset_compl_closedBall`, `Dynamics.spectrum_symm_subset_compl_closedBall_of_subset_ball`: Gelfand spectral-radius decay and spectral inversion across the unit circle.
- `Dynamics.TopologicalShadowingSpectrumConjecture`: open conjecture characterizing topological shadowing of linear automorphisms on nontrivial complex Banach spaces via their spectrum.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bernardes, Cirilo, Darji et al. 2017](https://doi.org/10.1016/j.jmaa.2017.11.059), *Expansivity and shadowing in linear dynamics*; [Bernardes & Messaoudi 2020](https://doi.org/10.1017/etds.2019.107), *Shadowing and structural stability for operators*; [Yang & Morales 2026](https://doi.org/10.48550/arxiv.2608.12862), *Topological shadowing for linear operators*


### Prefix Counting and Upper Natural Density Foundations

`PaperLib.Dynamics.LinearDynamics.UpperDensity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/UpperDensity/Basic.lean) · 51 public theorems · 3 definitions · 634 lines

Decidability-free prefix counting functions (`Dynamics.prefixCard` on `[0, n)` and `Dynamics.prefixCardIcc` on `[1, N]`) and upper natural density (`Dynamics.upperNaturalDensity`) on `Set ℕ`: unit-interval bounds, `Filter.IsBoundedUnder`/`Filter.IsCoboundedUnder` guards on `ℝ`, convention equivalence, finite perturbations, asymptotic/subsequence bounds, and attainment.

**Main declarations**

- `Dynamics.prefixCard`, `Dynamics.prefixCardIcc`, `Dynamics.upperNaturalDensity` (with `_def`, `_zero`, `_empty`, `_univ`, `_le`, `_mono`, `_eq_card_filter`, complementation, subadditivity).
- `Dynamics.prefixCardIcc_div_{nonneg,le_one}`, `Dynamics.prefixCard_div_{nonneg,le_one}`, `Dynamics.abs_prefixCard_sub_prefixCardIcc_le_one`, `Dynamics.upperNaturalDensity_eq_limsup_prefixCard`, and explicit `isBoundedUnder_*` / `isCoboundedUnder_*` guards for `Filter.limsup` and subsequence `Filter.liminf` on `ℝ`.
- `Dynamics.upperNaturalDensity_{nonneg,le_one,empty,univ,mono,eq_zero_of_finite,diff_finite, union_finite}`, `Dynamics.infinite_of_upperNaturalDensity_pos`.
- `Dynamics.upperNaturalDensity_le_of_eventually_le_{limsup,const_Icc,const}`, `Dynamics.le_upperNaturalDensity_of_le_liminf_subseq{_Icc,}`, `Dynamics.exists_strictMono_pos_tendsto_upperNaturalDensity{_Icc,_both,}`, `Dynamics.le_upperNaturalDensity_of_{eventually_le,tendsto_subseq_eventually, tendsto_subseq_eventually_Icc}`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bonilla & Grosse-Erdmann 2018](https://doi.org/10.1007/s13163-018-0260-y), *Upper frequent hypercyclicity and related notions*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*; [Bonilla & Grosse-Erdmann 2007](https://doi.org/10.1017/s014338570600085x), *Frequently hypercyclic operators and vectors*


### Shift Invariance, Diagonal Level-Set Extraction, and Density Witnesses

`PaperLib.Dynamics.LinearDynamics.UpperDensity.Extraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/UpperDensity/Extraction.lean) · 9 public theorems · 0 definitions · 496 lines

This module builds on `PaperLib.Dynamics.LinearDynamics.UpperDensity.Basic` to establish translation invariance of upper natural density, finite-shift intersection closure of density-`1` sets, interval-block density criteria, diagonal block extraction of density-`1` sets along which a real sequence converges to `0` or `+∞`, and intermediate/extremal `[Nontrivial]` density witnesses.

**Main declarations**

- `Dynamics.upperNaturalDensity_preimage_add`, `Dynamics.upperNaturalDensity_biInter_preimage_add_eq_one`: translation invariance and finite shift intersections of density-`1` sets.
- `Dynamics.upperNaturalDensity_of_contains_intervals`, `Dynamics.upperNaturalDensity_eq_one_of_eventually_inf_principal`, `Dynamics.exists_upperNaturalDensity_one_tendsto_zero_of_forall`, `Dynamics.exists_upperNaturalDensity_one_tendsto_atTop_of_forall`: interval-block criteria and diagonal extraction of density-`1` sets.
- `Dynamics.upperNaturalDensity_even`, `Dynamics.exists_upperNaturalDensity_eq_one`, `Dynamics.exists_upperNaturalDensity_ne_one`: intermediate and extremal `[Nontrivial]` density witnesses.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bonilla & Grosse-Erdmann 2018](https://doi.org/10.1007/s13163-018-0260-y), *Upper frequent hypercyclicity and related notions*; [Bernardes, Bonilla, Müller & Peris 2013](https://doi.org/10.1016/j.jfa.2013.06.019), *Distributional chaos for linear operators*; [Bayart & Ruzsa 2013](https://doi.org/10.1017/etds.2013.77), *Difference sets and frequently hypercyclic weighted shifts*


### Lower Natural Density

`PaperLib.Dynamics.LinearDynamics.UpperDensity.Lower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LinearDynamics/UpperDensity/Lower.lean) · 27 public theorems · 0 definitions · 654 lines

Further calculus for `Dynamics.lowerNaturalDensity` (defined together with its basic unit-interval bounds and monotonicity in `PaperLib.Combinatorics.Additive.UnrestrictedSumsetDensity`), complementing `PaperLib.Dynamics.LinearDynamics.UpperDensity.Basic` and `PaperLib.Dynamics.LinearDynamics.UpperDensity.Extraction`: zero-based `[0, n)` boundedness and coboundedness guards on conditionally complete `ℝ`, equivalence of the one-based `[1, N]` and zero-based `[0, n)` conventions, complement duality with `Dynamics.upperNaturalDensity`, finite-perturbation invariance, asymptotic and subsequence bounds, simultaneous strictly monotone subsequence attainment, translation invariance, superadditivity and intersection laws, and extremal separation witnesses.

**Main declarations**

- `Dynamics.isBoundedUnder_ge_prefixCard_div`, `Dynamics.isCoboundedUnder_ge_prefixCard_div`, `Dynamics.lowerNaturalDensity_eq_liminf_prefixCard`.
- `Dynamics.lowerNaturalDensity_compl`, `Dynamics.upperNaturalDensity_compl`, `Dynamics.lowerNaturalDensity_eq_zero_of_finite`, `Dynamics.lowerNaturalDensity_diff_finite`, `Dynamics.lowerNaturalDensity_union_finite`, `Dynamics.infinite_of_lowerNaturalDensity_pos`.
- `Dynamics.lowerNaturalDensity_eq_of_tendsto_prefixCardIcc`, `Dynamics.lowerNaturalDensity_eq_of_tendsto_prefixCard`, `Dynamics.upperNaturalDensity_eq_of_tendsto_prefixCardIcc`, `Dynamics.upperNaturalDensity_eq_of_tendsto_prefixCard`, `Dynamics.le_lowerNaturalDensity_of_eventually_le_liminf`, `Dynamics.le_lowerNaturalDensity_of_eventually_le_const_Icc`, `Dynamics.le_lowerNaturalDensity_of_eventually_le_const`, `Dynamics.lowerNaturalDensity_le_of_tendsto_subseq_Icc`, `Dynamics.lowerNaturalDensity_le_of_tendsto_subseq`, `Dynamics.exists_strictMono_pos_tendsto_lowerNaturalDensity_Icc`, `Dynamics.exists_strictMono_pos_tendsto_lowerNaturalDensity_both`, `Dynamics.exists_strictMono_pos_tendsto_lowerNaturalDensity`, `Dynamics.lowerNaturalDensity_preimage_add`.
- `Dynamics.add_sub_one_le_lowerNaturalDensity_inter`, `Dynamics.add_le_lowerNaturalDensity_union_of_disjoint`, `Dynamics.lowerNaturalDensity_inter_eq_left_of_eq_one`.
- `Dynamics.lowerNaturalDensity_even`, `Dynamics.exists_lowerNaturalDensity_eq_zero_and_upperNaturalDensity_eq_one`.

**Sources**: [Grosse-Erdmann & Peris Manguillot 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Bayart & Grivaux 2006](https://doi.org/10.1090/s0002-9947-06-04019-0), *Frequently hypercyclic operators*; [Bonilla & Grosse-Erdmann 2007](https://doi.org/10.1017/s014338570600085x), *Frequently hypercyclic operators and vectors*; [Bonilla & Grosse-Erdmann 2018](https://doi.org/10.1007/s13163-018-0260-y), *Upper frequent hypercyclicity and related notions*


