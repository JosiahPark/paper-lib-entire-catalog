# Amenable

Area `PaperLib.GroupTheory.Amenable` of DeepMind's PaperLib: 40 modules, 1,927 public theorems, 312 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmenableRadical` | 58 | The Amenable Radical, Probability States on Compact Spaces, and Boundary Actions |
| `ArensDayMazur` | 29 | Left Arens Convolution, Idempotent Diffuse Means, and Day–Mazur `ℓ¹` Approximation |
| `BJMConvolution` | 60 | Arens–Berglund–Junghenn–Milnes Convolution, Measure Embedding, and Topological Centres |
| `BiInvariant` | 114 | Right-Invariant and Bi-Invariant Means, Arens Convolution, and Two-Sided Symmetrization |
| `CoSpectralRadius` | 48 | Schreier Markov Operators and Co-Spectral Radius of Subgroups |
| `Coamenable` | 63 | Amenable Group Actions, Action Tarski Alternative, and Co-Amenable Subgroups |
| `CogrowthConjecture` | 42 | Cogrowth Series, Rationality Conjectures, and the Cogrowth Equality Conjecture |
| `CompactDensity` | 47 | Radon–Nikodym Densities of Invariant Means on Compact Closures |
| `CompactFixedPoint` | 24 | Compact-Space Fixed-Point Characterization of Extreme Amenability |
| `CompactMetrizable` | 1 | Compact-Metrizable Reduction of Amenability for Countable Discrete Groups |
| `ControlledFoelner` | 96 | Controlled Følner Sequences, Cayley Word Diameter, and Growth-Følner Bounds |
| `CrossStackInterop/MeanFolnerBridge` | 32 | Cross-Stack Amenability Bridge: Means, Følner Nets, Day Fixed Points, and Growth |
| `DayFixedPoint` | 74 | Day's Fixed-Point Theorem Without Local Convexity, Permanence, and Topological Monoids |
| `DiscreteMean` | 97 | Discrete Means, Subset Correspondence, Weak-`*` Compactness, and Diffuse Means |
| `Elementary` | 56 | Solvable and Finite-Index Permanence, Elementary Amenable Groups, and Chou's Theorem |
| `ExtensiveAmenability` | 93 | Extensive Amenability, Piecewise Actions, and Recurrent Schreier Graphs |
| `FixedPoint` | 44 | Furstenberg's Compact-Space Criterion, State Barycenters, and Day's Fixed-Point Theorem |
| `FoelnerFunction` | 26 | The Følner Function, Generator Invariance, and Superexponential Obstructions |
| `FourRegularForest` | 2 | Spanning 4-Regular Forests and Free `FreeGroup (Fin 2)` Actions |
| `FreeTiling` | 7 | Chou's Property (P) for Free Groups, Free Products, and Ascending HNN Extensions |
| `FurstenbergBoundary` | 16 | Furman's Separation Theorem, the Universal Furstenberg Boundary, and the BDL Lemma |
| `Growth` | 55 | Word-Ball Growth, Subexponential Growth Amenability, and Baumslag–Solitar Separation |
| `HaagerupProperty/Basic` | 50 | Foundations of the Haagerup Property and Conditionally Negative-Definite Kernels |
| `HaagerupProperty/Characterization` | 46 | Sequential, Conditionally Negative-Definite, Hilbert, and Word-Length Characterizations |
| `InnerAmenable` | 43 | Locally Finite Amenability, Stabilizer Descent, and Inner Amenable Groups |
| `Kesten` | 24 | Hulanicki–Reiter Weak Containment, Spectral Gap, and Kesten's Criterion |
| `MarkovOperator` | 46 | Symmetric Random Walks, Return Probabilities, and Markov Averaging Operators |
| `MeanConvolution` | 112 | Extremal Left-Invariant Means, Mean Correlation, and Mean Convolution |
| `MonoidSemidirect` | 101 | Semidirect Products of Monoids and Klawe's Strong-Følner Obstruction |
| `Monotileable` | 28 | Monotileable Groups and Weiss's Monotileability Theorem |
| `OpenSubgroup` | 8 | Amenability of Open Subgroups of Topological Groups |
| `PestovOrder` | 19 | Finite-Oscillation Criterion and Pestov's Extreme Amenability Theorem |
| `PositiveDefiniteDecomp` | 67 | Null Functions, Discrete Wiener Lemma, and Positive-Definite Decomposition |
| `StronglyAmenable` | 18 | Strongly Amenable Groups, Minimal Proximal Flows, and Completely Syndetic Return Times |
| `SubgroupDensity` | 26 | Subgroup Mean Extensions, Density Scaling Laws, and Mean–Compact Convolution |
| `Tiling` | 32 | Left Tiles, Two-Element Orbit Partitions, and Chou's Property (P) |
| `TranslationLike` | 15 | Translation-Like Actions of Non-Abelian Free Groups and Whyte's Criterion |
| `UEB` | 122 | Complex RUCB $C^*$-Algebra, UEB Topology, Samuel Compactification, and Topological Day Theorem |
| `UniformInnerAmenable` | 57 | Uniformly Amenable and Uniformly Inner-Amenable Groups |
| `WreathProduct` | 29 | Amenability, Følner Sets, and Elementary Amenability of Restricted Wreath Products |

### The Amenable Radical, Probability States on Compact Spaces, and Boundary Actions

`PaperLib.GroupTheory.Amenable.AmenableRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/AmenableRadical.lean) · 58 public theorems · 15 definitions · 1,029 lines

This module establishes the foundations of the amenable radical and topological boundary actions for discrete groups, proved under standard Lean axioms:

1. **The amenable radical** (`Group.amenableRadical`): the unique largest normal amenable subgroup of a group `G`, defined as the supremum of all normal subgroups admitting counting-measure Følner sets (`TauCeti.HasFoelnerSets`). By Day's lemma (`Group.hasFoelnerSets_sup_of_normal`), this family is upward directed, so `Group.amenableRadical G` is itself normal and amenable, and the quotient `G ⧸ Group.amenableRadical G` has trivial amenable radical. Concrete sharpness benchmarks establish `Group.amenableRadical (Multiplicative ℤ) = ⊤` and `Group.amenableRadical (FreeGroup (Fin 2)) ≠ ⊤` with nontrivial radical-free quotient.
2. **Continuous probability states** (`ContinuousMap.probStateSet`, `ContinuousMap.ProbState`, `ContinuousMap.diracState`, `ContinuousMap.ProbState.map`): the weak-$*$ compact convex space of normalized positive linear functionals on `C(X, ℝ)` for a compact space `X`, Dirac point evaluations, extreme-point and Hahn–Banach convex-hull density theorems, metrizability for second-countable compact Hausdorff `X`, and the dual continuous affine `G`-action.
3. **Topological boundary actions** (`MulAction.IsStronglyProximal`, `MulAction.IsBoundaryAction`): characterization of boundary actions as nonempty minimal strongly proximal actions, affine irreducibility on `probStateSet X`, and triviality of every normal amenable subgroup (in particular `Group.amenableRadical G`) on every compact Hausdorff `G`-boundary.

**Main declarations**

- `Group.amenableRadical`, `Group.amenableRadical_def`, `Group.hasFoelnerSets_sup_of_normal`, `Group.instNormalAmenableRadical`, `Group.hasFoelnerSets_amenableRadical`, `Group.amenable_amenableRadical`, `Group.le_amenableRadical_of_normal_of_hasFoelnerSets`, `Group.le_amenableRadical_of_normal_of_amenable`, `Group.amenableRadical_eq_top_iff_hasFoelnerSets`, `Group.amenableRadical_eq_top_iff_amenable`, `Group.amenableRadical_quotient_eq_bot`, `Group.amenableRadical_multiplicative_int`, `Group.amenableRadical_freeGroup_ne_top`, `Group.nontrivial_quotient_amenableRadical_freeGroup`.
- `ContinuousMap.probStateSet`, `ContinuousMap.ProbState`, `ContinuousMap.isCompact_probStateSet`, `ContinuousMap.convex_probStateSet`, `ContinuousMap.diracState`, `ContinuousMap.diracState_mem_extremePoints`, `ContinuousMap.closure_convexHull_range_diracState`, `ContinuousMap.weakDualSMul`, `ContinuousMap.weakDualSMulCLM`, `ContinuousMap.ProbState.map`, `ContinuousMap.ProbState.eq_diracState_of_map_eq_diracState`, `ContinuousMap.CompactConvexProbStates`, `ContinuousMap.CompactConvexProbStates.top`.
- `MulAction.IsStronglyProximal`, `MulAction.IsBoundaryAction`, `MulAction.isBoundaryAction_iff_isMinimal_and_isStronglyProximal`, `MulAction.IsBoundaryAction.eq_probStateSet_of_isClosed_convex_invariant`, `MulAction.IsBoundaryAction.smul_eq_self_of_normal_of_hasFoelnerSets`, `MulAction.IsBoundaryAction.amenableRadical_le_ker`.

**Sources**: [Glasner 1976](https://doi.org/10.1007/bfb0080139), *Proximal Flows*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Furstenberg 1973](https://doi.org/10.1090/pspum/026/0352328), *Boundary theory and stochastic processes on homogeneous spaces*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*; [Breuillard, Kalantar, Kennedy & Ozawa 2017](https://doi.org/10.1007/s10240-017-0091-2), *C*-simplicity and the unique trace property for discrete groups*


### Left Arens Convolution, Idempotent Diffuse Means, and Day–Mazur `ℓ¹` Approximation

`PaperLib.GroupTheory.Amenable.ArensDayMazur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/ArensDayMazur.lean) · 29 public theorems · 8 definitions · 567 lines

This module develops multiplicative and additive left Arens convolution (`lp.DiscreteMean.mulConv`, `lp.DiscreteMean.addConv`) on discrete means `lp.DiscreteMean`, establishes the induced semigroup and monoid structures, proves that every additively idempotent discrete mean on `ℕ+` is diffuse and constructs shift-invariant additively idempotent diffuse means on `ℕ+` and `ℕ`, and proves the Day–Mazur Hahn–Banach `ℓ¹` approximation theorem for finitely many co-invariant pushforwards. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `lp.DiscreteMean.mulIntrovert`, `lp.DiscreteMean.mulConv`, `lp.DiscreteMean.mulConv_assoc`, `lp.DiscreteMean.eval_mulConv_eval`, `lp.DiscreteMean.instSemigroup`, `lp.DiscreteMean.eval_one_mulConv`, `lp.DiscreteMean.mulConv_eval_one`, `lp.DiscreteMean.instMonoid`: right-orbit introversion, multiplicative left Arens convolution, and the induced semigroup and monoid structures on `lp.DiscreteMean`.
- `lp.DiscreteMean.addIntrovert`, `lp.DiscreteMean.addConv`, `lp.DiscreteMean.addConv_assoc`, `lp.DiscreteMean.eval_addConv_eval`, `lp.DiscreteMean.eval_zero_addConv`, `lp.DiscreteMean.addConv_eval_zero`, `lp.DiscreteMean.IsAddIdempotent`, `lp.DiscreteMean.isAddIdempotent_of_forall_map_add_left`: additive left Arens convolution, two-sided identity `eval 0`, additively idempotent discrete means, and left-translation invariance implying additive idempotence.
- `lp.DiscreteMean.IsAddIdempotent.isDiffuse_pnat`, `lp.DiscreteMean.exists_shiftInvariant_pnat`, `lp.DiscreteMean.exists_shiftInvariant_nat`, `lp.DiscreteMean.not_isAddIdempotent_eval_pnat`: diffuseness of every additively idempotent discrete mean on `ℕ+`, existence of shift-invariant additively idempotent diffuse means on `ℕ+` and `ℕ`, and non-idempotence of `eval x` on `ℕ+`.
- `lp.DiscreteMean.exists_finsupp_map_sub_l1_lt`, `lp.DiscreteMean.exists_finsupp_map_l1_lt`: Day–Mazur Hahn–Banach `ℓ¹` approximation for co-invariant pushforwards and invariant discrete means.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1991, *Functional analysis*; [Arens 1951](https://doi.org/10.1090/s0002-9939-1951-0045941-1), *The adjoint of a bilinear operation*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*


### Arens–Berglund–Junghenn–Milnes Convolution, Measure Embedding, and Topological Centres

`PaperLib.GroupTheory.Amenable.BJMConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/BJMConvolution.lean) · 60 public theorems · 9 definitions · 1,452 lines

This module develops the Arens–Berglund–Junghenn–Milnes (BJM) convolution product on `StrongDual ℂ (ComplexUCB G)`, its restriction to the compact Hausdorff right topological monoids `ComplexMean G` and `WeakDual.characterSpace ℂ (ComplexUCB G)`, the Borel probability measure embedding `ComplexMean.ofMeasure`, Pachl's injectivity theorems, the Ferri–Neufang and Pachl (extended to $\omega$-bounded groups) topological centre theorems, and the orbit-map characterization of introverted subsets of `ComplexUCB G`.

**Main declarations**

- `TauCeti.ComplexUCB.leftIntrovert`, `TauCeti.ComplexUCB.leftIntrovert_apply`, `TauCeti.ComplexUCB.opNorm_leftIntrovert_eq`, `TauCeti.ComplexUCB.leftIntrovert_leftTranslation`, `TauCeti.ComplexUCB.leftIntrovert_dualLeftAction`, `TauCeti.ComplexUCB.leftIntrovert_one`, `TauCeti.ComplexUCB.leftIntrovert_ofReal_nonneg`, `TauCeti.ComplexUCB.leftIntrovert_mul_of_character`, `TauCeti.ComplexUCB.leftIntrovert_star_of_character`, `TauCeti.ComplexMean.leftIntrovert`
- `TauCeti.ComplexUCB.bjmMul`, `TauCeti.ComplexUCB.bjmMul_apply`, `TauCeti.ComplexUCB.norm_bjmMul_le`, `TauCeti.ComplexUCB.leftIntrovert_bjmMul`, `TauCeti.ComplexUCB.bjmMul_assoc`, `TauCeti.ComplexUCB.bjmMul_dirac_one`, `TauCeti.ComplexUCB.dirac_one_bjmMul`, `TauCeti.ComplexUCB.dirac_bjmMul_eq_dualLeftAction`, `TauCeti.ComplexUCB.continuous_bjmMul_left_weakStar`
- `TauCeti.ComplexMean.instMonoid`, `TauCeti.ComplexMean.mul_apply`, `TauCeti.ComplexMean.one_apply`, `TauCeti.ComplexMean.toStrongDual_mul`, `TauCeti.ComplexMean.dirac_mul_eq_smul`, `TauCeti.ComplexMean.instIsRightTopologicalSemigroup`, `TauCeti.ComplexUCB.characterMul`, `TauCeti.ComplexUCB.instMonoidCharacterSpace`, `TauCeti.ComplexUCB.instIsRightTopologicalSemigroupCharacterSpace`, `TauCeti.ComplexUCB.characterToComplexMean_mul`, `TauCeti.ComplexUCB.characterToComplexMean_one`
- `TauCeti.ComplexMean.ofMeasure`, `TauCeti.ComplexMean.ofMeasure_apply`, `TauCeti.ComplexMean.ofMeasure_dirac`, `TauCeti.ComplexMean.ofMeasure_mconv`, `TauCeti.ComplexMean.innerRegular_mconv`, `TauCeti.ComplexMean.ofMeasure_injective_of_innerRegular`, `TauCeti.ComplexMean.ofMeasure_injective_of_firstCountable`
- `TauCeti.ComplexMean.ofMeasure_mem_topologicalCentre_of_innerRegular`, `TauCeti.ComplexMean.ofMeasure_mem_topologicalCentre_of_isOmegaBounded`, `TauCeti.ComplexMean.ofMeasure_mem_topologicalCentre_of_separableSpace`
- `TauCeti.ComplexUCB.orbitMap`, `TauCeti.ComplexUCB.continuous_orbitMap_pointwise`, `TauCeti.ComplexUCB.orbitMap_image_complexMean_eq_pointwiseClosure_convexHull`, `TauCeti.ComplexUCB.isRUEB_orbitMap_image_of_isBounded`, `TauCeti.ComplexUCB.IsRightTranslationClosed`, `TauCeti.ComplexUCB.IsIntroverted`, `TauCeti.ComplexUCB.IsIntroverted.isRightTranslationClosed`, `TauCeti.ComplexUCB.isIntroverted_of_isRightTranslationClosed`
- Concrete `[Nontrivial]` witnesses on `Multiplicative ℤ`, `Multiplicative ℝ`, and `Multiplicative (ZMod 2)`.

**Sources**: [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Arens 1951](https://doi.org/10.1090/s0002-9939-1951-0045941-1), *The adjoint of a bilinear operation*; [Ferri & Neufang 2007](https://doi.org/10.1016/j.jfa.2006.11.011), *On the topological centre of the algebra LUC(G)* for general topological groups*


### Right-Invariant and Bi-Invariant Means, Arens Convolution, and Two-Sided Symmetrization

`PaperLib.GroupTheory.Amenable.BiInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/BiInvariant.lean) · 114 public theorems · 12 definitions · 970 lines

For a topological group `G`, left and right translations act isometrically and order-automorphically on the Banach lattice-algebra `TauCeti.UCB G` of bounded functions uniformly continuous under small left multiplication by `(L_g f)(x) = f (g⁻¹ * x)` and `(R_g f)(x) = f (x * g)`. Because `L_g` and `R_h` commute, `C_g = L_g ∘ R_g` defines an isometric linear conjugation action `(C_g f)(x) = f (g⁻¹ * x * g)` on `UCB G`.

**Main declarations**

- `TauCeti.UCB.conj`, `TauCeti.UCB.conj_apply`, `TauCeti.UCB.conj_symm`, `TauCeti.UCB.conj_apply_one`, `TauCeti.UCB.conj_le_conj_iff`, `TauCeti.UCB.sum_rightTranslation`: isometric conjugation action on `UCB G` and constant sum of right translates on a finite group.
- `TauCeti.Mean.IsRightInvariant`, `TauCeti.Mean.IsBiInvariant`, `TauCeti.Mean.IsConjInvariant`, `TauCeti.Mean.IsBiInvariant.isConjInvariant`, `TauCeti.Mean.isConjInvariant_eval_one`, `TauCeti.Mean.not_isLeftInvariant_eval`, `TauCeti.Mean.not_isRightInvariant_eval`, `TauCeti.Mean.exists_isConjInvariant_not_isLeftInvariant_not_isRightInvariant`, `TauCeti.Mean.exists_not_isConjInvariant_of_mul_ne`, `TauCeti.Mean.exists_not_isConjInvariant_perm_fin_add_three`: right-, bi-, and conjugation-invariant means with nontrivial discrete separation witnesses.
- `TauCeti.Mean.isRightInvariant_uniform`, `TauCeti.Mean.isBiInvariant_uniform`, `TauCeti.Mean.IsRightInvariant.eq_uniform`, `TauCeti.Mean.isRightInvariant_iff_eq_uniform`, `TauCeti.Mean.isBiInvariant_iff_eq_uniform`: uniqueness of right-invariant and bi-invariant means on finite topological groups.
- `TauCeti.UCB.orbitMean`, `TauCeti.Mean.IsRightInvariant.orbitMean_rightTranslation`, `TauCeti.Mean.conv`, `TauCeti.Mean.conv_assoc`, `TauCeti.Mean.instMonoid`, `TauCeti.Mean.evalMonoidHom`, `TauCeti.Mean.IsLeftInvariant.conv`, `TauCeti.Mean.IsRightInvariant.conv`, `TauCeti.Mean.IsLeftInvariant.isBiInvariant_conv`, `TauCeti.Mean.midpoint`: Arens orbit operators, the Arens convolution monoid on `Mean G`, invariance absorption, and midpoint means.
- `TauCeti.ucb_eq_rightUcb_of_discreteTopology`, `TauCeti.ucb_eq_rightUcb_of_commGroup`, `TauCeti.ucb_eq_rightUcb_of_compactSpace`, `TauCeti.UCB.invAlgEquivOfEq`, `TauCeti.Mean.invOfEq`, `TauCeti.tfae_amenable_of_ucb_eq_rightUcb`, `TauCeti.amenable_iff_exists_isRightInvariant_of_ucb_eq_rightUcb`, `TauCeti.amenable_iff_exists_isBiInvariant_of_ucb_eq_rightUcb`, `TauCeti.amenable_iff_exists_isBiInvariant_and_invOfEq_eq_of_ucb_eq_rightUcb`, `TauCeti.amenable_iff_exists_isRightInvariant`, `TauCeti.amenable_iff_exists_isBiInvariant`: two-sided uniform-continuity coincidence, inversion involutions on `UCB G` and `Mean G`, and the four-way von Neumann–Day bi-invariance equivalence.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*


### Schreier Markov Operators and Co-Spectral Radius of Subgroups

`PaperLib.GroupTheory.Amenable.CoSpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CoSpectralRadius.lean) · 48 public theorems · 7 definitions · 1,477 lines

For a group `G`, a subgroup `H ≤ G`, and a finite subset `S : Finset G`, this module develops the reusable $L^2(G / H)$ theory of left-translation operators `Subgroup.quotientLeftShift`, the Schreier Markov averaging operator `Subgroup.schreierMarkovOp`, the measurable-space-free co-spectral radius `Subgroup.coSpectralRadius`, and the $n$-step Schreier return probabilities `Subgroup.schreierReturnProb`.

**Main declarations**

- `Subgroup.quotientLeftShift`, `Subgroup.quotientLeftShift_def`, `Subgroup.coeFn_quotientLeftShift_apply`, `Subgroup.norm_quotientLeftShift_apply`, `Subgroup.quotientLeftShift_one`, `Subgroup.quotientLeftShift_mul`, `Subgroup.inner_quotientLeftShift_left`: unitary left translations on $L^2(G / H)$.
- `Subgroup.schreierMarkovOp`, `Subgroup.schreierMarkovOp_def`, `Subgroup.coeFn_schreierMarkovOp_apply`, `Subgroup.norm_schreierMarkovOp_le_one`, `Subgroup.inner_schreierMarkovOp_left`, `Subgroup.isSelfAdjoint_schreierMarkovOp`, `Subgroup.inner_sub_schreierMarkovOp_self`, `Subgroup.inner_sub_schreierMarkovOp_self_tsum`, `Subgroup.inner_sub_schreierMarkovOp_nonneg`, `Subgroup.inner_sub_schreierMarkovOp_abs_le`: Schreier Markov operator, self-adjointness, Dirichlet form, and absolute-value contraction.
- `Subgroup.coSpectralRadius`, `Subgroup.coSpectralRadius_def`, `Subgroup.coSpectralRadius_eq_norm_schreierMarkovOp`, `Subgroup.coSpectralRadius_nonneg`, `Subgroup.coSpectralRadius_le_one`, `Subgroup.forall_inner_sub_schreierMarkovOp_ge`, `Subgroup.lt_coSpectralRadius_of_finset_rayleigh`, `Subgroup.exists_finset_nonneg_rayleigh_gt`, `Subgroup.exists_orbit_finset_nonneg_rayleigh_gt`: co-spectral radius and Rayleigh criteria.
- `Subgroup.coSpectralRadius_map_mulEquiv`, `Subgroup.coSpectralRadius_conj`, `Subgroup.coSpectralRadius_mono`, `Subgroup.coSpectralRadius_eq_one_of_isCoamenable`, `Subgroup.isCoamenable_iff_coSpectralRadius_eq_one_of_closure`, `Subgroup.isCoamenable_iff_forall_coSpectralRadius_eq_one`, `Subgroup.exists_finset_lt_coSpectralRadius_of_agree`: invariance, monotonicity, co-amenability, and finite-cylinder lower semicontinuity.
- `Subgroup.schreierBaseMass`, `Subgroup.schreierReturnProb`, `Subgroup.schreierReturnProb_two_mul`, `Subgroup.tendsto_schreierReturnProb_two_mul_rpow`: return probabilities and convergence.
- `Subgroup.coSpectralRadius_eq_norm_markovAlgHom_bot`, `Subgroup.coSpectralRadius_top_eq_one`, `Subgroup.coSpectralRadius_bot_freeGroup_lt_one`, `Subgroup.coSpectralRadius_freeGroupParitySubgroup_eq_one`: bridge at `⊥` and witnesses.
- Following H. Kesten, *Full Banach mean values on countable groups*, Math. Scand. 7 (1959), 146–156, and P. Eymard, *Moyennes invariantes et représentations unitaires*, Lecture Notes in Math. 300, Springer, 1972.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Eymard 1972](https://doi.org/10.1007/bfb0060750), *Moyennes Invariantes et Représentations Unitaires*; [Kesten 1959](https://doi.org/10.1090/s0002-9947-1959-0109367-6), *Symmetric random walks on groups*; [Kesten 1959](https://doi.org/10.7146/math.scand.a-10568), *Full Banach Mean Values on Countable groups*


### Amenable Group Actions, Action Tarski Alternative, and Co-Amenable Subgroups

`PaperLib.GroupTheory.Amenable.Coamenable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Coamenable.lean) · 63 public theorems · 9 definitions · 964 lines

This module develops amenable left group actions (`MulAction.IsAmenable`) on arbitrary sets, establishes the topology-free five-way equivalence between invariant finitely additive probability contents, invariant normalized positive linear functionals on bounded functions `ℓ^∞(X, ℝ)`, Reiter's `ℓ¹(X)` condition, Følner's finite-subset condition, and the Rosenblatt–Tarski non-paradoxicality alternative, and formalizes Eymard's theory of co-amenable subgroups (`Subgroup.IsCoamenable`) including permanence, isomorphism/conjugation transport, and Eymard's transitivity theorem.

**Main declarations**

- `lp.compRightInfty`, `lp.compRightInfty_def`, `lp.compRightInfty_apply`, `lp.ofForallNormLe`, `lp.ofForallNormLe_def`, `lp.ofForallNormLe_apply`: arbitrary-map pullback and norm-bounded constructor on `ℓ^∞(X, B)` (re-exporting `lp.instPartialOrder`, `lp.le_def`, `lp.nonneg_def` from `LpOrder`).
- `MulAction.IsAmenable`, `MulAction.isAmenable_def`, `MulAction.isAmenable_iff`, `MulAction.IsAmenable.nonempty`, `MulAction.not_isAmenable_of_isEmpty`, `MulAction.isAmenable_of_fixedPoint`, `MulAction.isAmenable_of_trivialAction`, `MulAction.isAmenable_of_finite`, `MulAction.IsAmenable.of_equivariant_surjective`, `MulAction.IsAmenable.of_equivariant`, `MulAction.IsAmenable.of_mulActionHom`, `MulAction.isAmenable_iff_of_equiv_surjective`, `MulAction.isAmenable_iff_of_equiv`: amenable group actions, fixed-point and finite-set amenability, equivariant pushforward, and equivariant bijection invariance.
- `MulAction.tfae_isAmenable`, `MulAction.isAmenable_iff_exists_positiveLinearMap`, `MulAction.isAmenable_iff_reiter`, `MulAction.isAmenable_iff_foelner`, `MulAction.isAmenable_iff_foelner_set`, `MulAction.isAmenable_iff_nonempty_and_not_paradoxical`, `MulAction.isAmenable_iff_not_paradoxical`, `MulAction.isAmenable_self_iff_hasFoelnerSets`, `MulAction.isAmenable_self_iff_amenable`: five-way equivalence for amenable group actions and pairwise characterizations.
- `MulAction.freeGroupTrivialActionFinTwo`, `MulAction.isAmenable_freeGroup_fin_two_trivial`, `MulAction.not_isAmenable_freeGroup_self`, `MulAction.exists_nontrivial_isAmenable`, `MulAction.exists_nontrivial_not_isAmenable`: `[Nontrivial]` positive and negative action witnesses on `FreeGroup (Fin 2)`.
- `Subgroup.IsCoamenable`, `Subgroup.isCoamenable_def`, `Subgroup.isCoamenable_iff`, `Subgroup.isCoamenable_bot_iff_hasFoelnerSets`, `Subgroup.isCoamenable_bot_iff_amenable`, `Subgroup.isCoamenable_top`, `Subgroup.isCoamenable_of_finiteIndex`, `Subgroup.isCoamenable_normal_iff_hasFoelnerSets`, `Subgroup.isCoamenable_normal_iff_amenable`, `Subgroup.IsCoamenable.mono`, `Subgroup.isCoamenable_map_mulEquiv_iff`, `Subgroup.isCoamenable_conj_smul_iff`: co-amenable subgroups, trivial/top/finite-index/normal criteria, upward monotonicity, and isomorphism and conjugation invariance.
- `Subgroup.IsCoamenable.inf_of_subgroupOf`, `Subgroup.IsCoamenable.trans`, `Subgroup.IsCoamenable.hasFoelnerSets_iff`, `Subgroup.IsCoamenable.amenable_iff`, `Subgroup.freeGroupParityHom`, `Subgroup.freeGroupParitySubgroup`, `Subgroup.isCoamenable_freeGroupParitySubgroup`, `Subgroup.not_isCoamenable_bot_freeGroup`, `Subgroup.exists_nontrivial_coamenable_not_hasFoelnerSets`, `Subgroup.exists_nontrivial_not_isCoamenable`: Eymard's transitivity theorem, Følner/amenability descent along co-amenable subgroups, and `[Nontrivial]` proper finite-index co-amenable vs non-co-amenable witnesses.

**Sources**: [Eymard 1972](https://doi.org/10.1007/bfb0060750), *Moyennes Invariantes et Représentations Unitaires*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*


### Cogrowth Series, Rationality Conjectures, and the Cogrowth Equality Conjecture

`PaperLib.GroupTheory.Amenable.CogrowthConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CogrowthConjecture.lean) · 42 public theorems · 11 definitions · 958 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines the univariate and multivariate cogrowth series and directional cogrowth indicatrices for subgroups of free groups, together with the open cogrowth rationality conjectures of Darbinyan–Grigorchuk–Shaikh (2021) and Grigorchuk–Quint–Shaikh (2023) and the multivariate cogrowth amenability conjecture of Grigorchuk–Quint–Shaikh (2023). All definitions and results are established unconditionally under standard Lean axioms.

**Main definitions**

- `FreeGroup.symmGenFreq`: symmetrized generator-occurrence frequency vector of a reduced word in `FreeGroup α`, with `FreeGroup.symmGenFreq_def`, `FreeGroup.symmGenFreq_apply`, `FreeGroup.symmGenFreq_one`, `FreeGroup.symmGenFreq_inv`, `FreeGroup.symmGenFreq_eq_zero_iff`, and `FreeGroup.sum_symmGenFreq_eq_length`.
- `Subgroup.cogrowthCount`, `Subgroup.cogrowthModCount`: univariate and symmetrized multivariate cogrowth counting functions of a subgroup `H ≤ FreeGroup α`.
- `Subgroup.cogrowthPowerSeries`, `Subgroup.multivarCogrowthSeries`: formal univariate and multivariate cogrowth power series over `ℂ`.
- `Subgroup.CogrowthSeriesRational`, `Subgroup.MultivariateCogrowthSeriesRational`: rationality predicates for `H.cogrowthPowerSeries` and `H.multivarCogrowthSeries`.
- `Subgroup.CogrowthRationalityConjecture`, `Subgroup.MultivariateCogrowthRationalityConjecture`: open conjectures characterizing finite generation of `H ≤ FreeGroup (Fin m)` via rationality of the univariate and multivariate cogrowth series.
- `Subgroup.cogrowthGrowthIndicatrice`: Quint's directional cone growth indicatrice of `H ≤ FreeGroup α` on the discrete measure weighted by `H.cogrowthModCount`.
- `Subgroup.CogrowthEqualityConjecture`: open conjecture asserting that for `2 ≤ m` and a normal subgroup `N ⊴ FreeGroup (Fin m)`, `FreeGroup (Fin m) ⧸ N` admits Følner sets if and only if `N.cogrowthGrowthIndicatrice` matches `(⊤ : Subgroup (FreeGroup (Fin m))).cogrowthGrowthIndicatrice` everywhere.

**Main results**

- `Subgroup.cogrowthSeriesRational_bot`, `Subgroup.multivariateCogrowthSeriesRational_bot`: rationality of the univariate and multivariate cogrowth series of the trivial subgroup `⊥`.
- `Subgroup.hasFoelnerSets_quotient_top`, `Subgroup.cogrowthGrowthIndicatrice_top_self`: the `N = ⊤` boundary case of `Subgroup.CogrowthEqualityConjecture`.
- `Subgroup.cogrowthGrowthIndicatrice_bot_of_ne_zero`, `Subgroup.not_hasFoelnerSets_quotient_bot_of_two_le`, `Subgroup.one_le_cogrowthModCount_top_const`, `Subgroup.zero_le_cogrowthGrowthIndicatrice_top_const`, `Subgroup.cogrowthGrowthIndicatrice_bot_iff_top_of_two_le`: unconditional `N = ⊥` verification of `Subgroup.CogrowthEqualityConjecture` for every rank `m ≥ 2`.
- `Subgroup.cogrowthGrowthIndicatrice_top_one`, `Subgroup.not_eq_cogrowthGrowthIndicatrice_bot_top_one`: rank-one (`m = 1`) sharpness witness showing that the rank hypothesis `2 ≤ m` in `Subgroup.CogrowthEqualityConjecture` cannot be dropped.

**Literature-linked results**

- *conjecture, exact match* — Darbinyan-Grigorchuk-Shaikh (2021) univariate cogrowth rationality conjecture for finitely generated subgroups of free groups. (1 declaration; Darbinyan, Grigorchuk & Shaikh 2021)
- *conjecture, close match* — Multivariate cogrowth series rationality conjecture for finitely generated subgroups of finite-rank free groups. (1 declaration; Darbinyan, Grigorchuk & Shaikh 2021)
- *conjecture, broader than source* — Open multivariate cogrowth amenability conjecture extending the Grigorchuk-Cohen cogrowth criterion via Quint's directional growth indicatrice on normal subgroups of free groups of rank >= 2. (1 declaration; Cohen 1982; Quint 2002; Darbinyan, Grigorchuk & Shaikh 2021)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Cohen 1982](https://doi.org/10.1016/0022-1236(82)90090-8), *Cogrowth and amenability of discrete groups*; [Quint 2002](https://doi.org/10.1007/s00014-002-8352-0), *Divergence exponentielle des sous-groupes discrets en rang supérieur*; [Darbinyan, Grigorchuk & Shaikh 2021](https://doi.org/10.46298/jgcc.2021.13.2.7617), *Finitely generated subgroups of free groups as formal languages and their cogrowth*


### Radon–Nikodym Densities of Invariant Means on Compact Closures

`PaperLib.GroupTheory.Amenable.CompactDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CompactDensity.lean) · 47 public theorems · 11 definitions · 1,073 lines

Flags: 1 formalization caveat

Given discrete additive abelian `G`, compact Hausdorff Borel additive abelian `K`, dense-range `τ : G →ₜ+ K`, and left-invariant `ν : TauCeti.Mean (Multiplicative G)`, each `f : G → [0, 1]` determines a regular Borel measure `TopologicalAddGroup.rnMeasure τ ν f hf ≤ TopologicalAddGroup.addHaarProb K` and a measurable density `TopologicalAddGroup.rnDensity τ ν f hf : K → [0, 1]` (`TopologicalAddGroup.setRnDensity` for `1_A`). We prove existence, domination, uniqueness, support, partition/cover sums, pushforward and surjective Fourier equivariance, and endomorphism domination (with Bohr specialization); subgroup extensions, scaling laws, and the mean–compact convolution bridge appear in `PaperLib.GroupTheory.Amenable.SubgroupDensity`.

**Main declarations**

- `TauCeti.UCB.ofAddUnit`, `TopologicalAddGroup.setIndicatorUCB`, `TauCeti.ComplexUCB.compAddDenseHom`, `TopologicalAddGroup.conjCharCMap`.
- `TopologicalAddGroup.rnMeasure`, `TopologicalAddGroup.rnMeasure_le_addHaarProb`, `TopologicalAddGroup.rnDensity`, `TopologicalAddGroup.measurable_rnDensity`, `TopologicalAddGroup.rnDensity_mem_Icc`, `TopologicalAddGroup.memLp_rnDensity`, `TopologicalAddGroup.integral_mul_rnDensity`, `TopologicalAddGroup.integral_mul_rnDensity_complex`, `TopologicalAddGroup.rnDensity_ae_unique`, `TopologicalAddGroup.rnDensity_add_ae`, `TopologicalAddGroup.rnDensity_mono_ae`, `TopologicalAddGroup.rnDensity_zero_ae`, `TopologicalAddGroup.rnDensity_one_ae`, `TopologicalAddGroup.rnDensity_neg_invConj_ae`.
- `TopologicalAddGroup.setRnDensity`, `TopologicalAddGroup.integral_setRnDensity`, `TopologicalAddGroup.setRnDensity_ae_eq_zero_compl_closure`, `TopologicalAddGroup.sum_setRnDensity_ae_eq_one`, `TopologicalAddGroup.one_le_sum_setRnDensity_ae`.
- `TopologicalAddGroup.pushforwardAddMean`, `TauCeti.Mean.IsLeftInvariant.pushforwardAddMean`, `TopologicalAddGroup.rnDensity_comp_ae_eq_comp`, `TopologicalAddGroup.rangeClosedAddSubgroup`, `TopologicalAddGroup.setRnDensity_le_pushforward_comp_ae`, `TopologicalAddGroup.setRnDensity_le_pushforward_comp_ae_bohr`.

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*


### Compact-Space Fixed-Point Characterization of Extreme Amenability

`PaperLib.GroupTheory.Amenable.CompactFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CompactFixedPoint.lean) · 24 public theorems · 3 definitions · 496 lines

This module formalizes the dynamical fixed-point characterization of extreme amenability for general topological groups under standard Lean axioms. First, we endow the Samuel compactification `WeakDual.characterSpace ℂ (ComplexUCB G)` with the jointly continuous left translation action `(g • χ) f = χ (ComplexUCB.leftTranslation g⁻¹ f)` (equivalently `χ (f ∘ λ_g)`), matching the dual action on `ComplexMean G` via the closed embedding `ComplexUCB.characterToComplexMean`.

**Main declarations**

- `TopologicalGroup.characterSpaceSMul`, `TopologicalGroup.instSMulCharacterSpace`, `TopologicalGroup.instMulActionCharacterSpace`, `TopologicalGroup.instContinuousSMulCharacterSpace`, `TopologicalGroup.characterSpace_smul_def`, `TopologicalGroup.characterSpace_smul_apply`, `TopologicalGroup.characterToComplexMean_smul`, `TopologicalGroup.smul_diracCharacter`, `TopologicalGroup.forall_smul_characterSpace_eq_self_iff`, `TopologicalGroup.mem_fixedPoints_characterSpace_iff`, `TopologicalGroup.isExtremelyAmenable_iff_nonempty_fixedPoints_characterSpace`: jointly continuous left action of `G` on its Samuel compactification `WeakDual.characterSpace ℂ (ComplexUCB G)` (scoped in `TopologicalGroup.SamuelAction`) and fixed-point characterization of extreme amenability.
- `TopologicalGroup.exists_forall_apply_eq_of_algHom`, `TopologicalGroup.IsExtremelyAmenable.exists_fixedPoint`, `TopologicalGroup.isExtremelyAmenable_of_forall_compact_exists_fixedPoint`, `TopologicalGroup.isExtremelyAmenable_iff_forall_compact_exists_fixedPoint`, `TopologicalGroup.not_isExtremelyAmenable_of_continuousAction_no_fixedPoint`, `TopologicalGroup.IsExtremelyAmenable.exists_isInvariantState_dirac`, `TopologicalGroup.IsExtremelyAmenable.of_subsingleton`, `TopologicalGroup.not_isExtremelyAmenable_of_compactSpace_of_t2Space_of_nontrivial`, `TopologicalGroup.IsExtremelyAmenable.of_continuousMulEquiv`, `TopologicalGroup.isExtremelyAmenable_iff_of_continuousMulEquiv`: compact-space evaluation representation, fixed-point characterization of extreme amenability, compact-group obstruction, and invariance under topological group isomorphisms.
- `TopologicalGroup.exists_fixedPoint_multiplicative_int_top`, `TopologicalGroup.isExtremelyAmenable_ulift_multiplicative_int_top`, `TopologicalGroup.not_isExtremelyAmenable_multiplicative_zmod_two_bool`, `TopologicalGroup.not_isExtremelyAmenable_perm_fin_two`, `TopologicalGroup.amenable_and_not_isExtremelyAmenable_circle`: concrete domain-authentic witnesses on indiscrete `Multiplicative ℤ` (and `ULift`), discrete `Multiplicative (ZMod 2)` acting on `Bool` by negation, `Equiv.Perm (Fin 2)` acting on `Fin 2`, and the compact connected abelian Lie group `Circle`.

**Sources**: [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*


### Compact-Metrizable Reduction of Amenability for Countable Discrete Groups

`PaperLib.GroupTheory.Amenable.CompactMetrizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CompactMetrizable.lean) · 1 public theorems · 4 definitions · 243 lines

For a countable discrete group `Q`, amenability (Furstenberg's compact-space fixed-state characterization) reduces to the existence of a `Q`-invariant state on `C(Z, ℝ)` for every nonempty compact Hausdorff second-countable `Q`-space `Z`.

**Main declarations**

- `PaperLib.GroupTheory.Amenable.amenable_of_forall_compact_secondCountable_exists_isInvariantState` shows countable discrete groups are amenable if every nonempty compact Hausdorff second-countable `Q`-space admits a `Q`-invariant state.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Furstenberg 1963](https://doi.org/10.2307/1970220), *A Poisson Formula for Semi-Simple Lie Groups*; [Bader & Shalom 2005](https://doi.org/10.1007/s00222-005-0469-5), *Factor and normal subgroup theorems for lattices in products of groups*


### Controlled Følner Sequences, Cayley Word Diameter, and Growth-Følner Bounds

`PaperLib.GroupTheory.Amenable.ControlledFoelner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/ControlledFoelner.lean) · 96 public theorems · 13 definitions · 1,270 lines

Flags: 2 formalization caveats

Right and left Følner boundaries, left- and right-invariant Cayley word diameters, symmetric difference estimates along Cayley generators, and controlled Følner sequences in finitely generated amenable groups, following Tessera (*Vanishing of the first reduced cohomology with values in an $L^p$-representation*, Ann. Inst. Fourier 59 (2009)) and Cornulier--Tessera (*On the vanishing of reduced $1$-cohomology for Banach representations*, Ann. Inst. Fourier 70 (2020)).

**Main declarations**

- `Group.wordDiam`, `Group.cayleyRightWordDist`, `Group.rightWordDiam`, `Group.wordDiam_inv`.
- `Group.folnerRightBoundary`, `Group.folnerRightBoundaryFinset`, `Group.folnerLeftBoundary`, `Group.folnerRightBoundary_inv`, `Group.card_mul_singleton_symmDiff_le`, `Group.card_mul_singleton_symmDiff_le_mul_wordLength`, `Group.invLeftTranslate`, `Group.cayleyWordLength_le_wordDiam_of_mem_invLeftTranslate`, `Group.card_smul_symmDiff_invLeftTranslate_le`.
- `Group.IsRightBoundaryFoelnerSeq`, `Group.IsLeftBoundaryFoelnerSeq`, `Group.isLeftBoundaryFoelnerSeq_inv_iff`, `Group.isRightBoundaryFoelnerSeq_iff_forall_tendsto_symmDiff`, `Group.IsRightBoundaryFoelnerSeq.hasFoelnerSets`, `Group.IsRightBoundaryFoelnerSeq.amenable`, `Group.IsControlledRightFoelnerSeq`, `Group.IsControlledLeftFoelnerSeq`, `Group.isControlledLeftFoelnerSeq_inv_iff`, `Group.HasControlledFoelnerSeq`, `Group.HasControlledFoelnerSeq.fg`, `Group.HasControlledFoelnerSeq.hasFoelnerSets`, `Group.HasControlledFoelnerSeq.amenable`, `Group.hasControlledFoelnerSeq_iff_left`.
- `Group.exists_wordLength_eq_of_infinite`, `Group.folnerRightBoundary_nonempty_of_infinite`, `Group.IsRightBoundaryFoelnerSeq.folnerRightBoundary_nonempty_of_infinite`, `Group.IsRightBoundaryFoelnerSeq.tendsto_card_atTop_of_infinite`, `Group.IsRightBoundaryFoelnerSeq.tendsto_wordDiam_atTop_of_infinite`, `Group.IsControlledRightFoelnerSeq.wordDiam_pos_of_infinite`, `Group.card_le_cayleyGrowth_wordDiam`, `Group.cayleyGrowth_le_ncard_pow`, `Group.card_le_exp_wordDiam`, `Group.cayleyWordLength_insert_one`, `Group.cayleyWordLength_eq_wordLength_of_inv_eq`, `Group.cayleyWordDist_insert_one`, `Group.wordDiam_insert_one`, `Group.folnerRightBoundary_insert_one`, `Group.folnerLeftBoundary_insert_one`, `Group.isFiniteSymmGenSet_insert_one`, `Group.isRightBoundaryFoelnerSeq_insert_one`, `Group.isControlledRightFoelnerSeq_insert_one`, `Group.hasControlledFoelnerSeq_iff_isSymmetricGeneratingSet`, `Group.card_le_exp_wordDiam_of_isSymmetricGeneratingSet`.
- `Group.hasControlledFoelnerSeq_multiplicative_int`, `Group.not_hasControlledFoelnerSeq_freeGroup`, `Group.not_hasControlledFoelnerSeq_freeGroup_fin2`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*; [Tessera 2009](https://doi.org/10.5802/aif.2449), *Vanishing of the first reduced cohomology with values in an L^p-representation*


### Cross-Stack Amenability Bridge: Means, Følner Nets, Day Fixed Points, and Growth

`PaperLib.GroupTheory.Amenable.CrossStackInterop.MeanFolnerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/CrossStackInterop/MeanFolnerBridge.lean) · 32 public theorems · 6 definitions · 556 lines

This module bridges the topological-group amenability hierarchy (`TauCeti.Amenable`, `TauCeti.Mean`, `TauCeti.ComplexMean`, `TauCeti.Mean.contentEquiv`, `TauCeti.Mean.ofIsFoelner`) with the discrete and functional-analytic amenability hierarchy in `PaperLib` (`lp.DiscreteMean`, `Semigroup.IsLeftAmenable`, `Monoid.IsTopologicallyAmenable`, `TauCeti.Mean.IsBiInvariant`, `Group.HasSubexponentialGrowth`, and `Group.IsElementaryAmenable`).

**Main declarations**

- `GroupTheory.Amenable.CrossStackInterop.tauCetiMeanEquivDiscreteMean`, `GroupTheory.Amenable.CrossStackInterop.discreteMeanEquivProbContent`, `GroupTheory.Amenable.CrossStackInterop.isLeftInvariant_tauCetiMean_iff_isLeftInvariantMean`, `GroupTheory.Amenable.CrossStackInterop.tauCetiAmenable_iff_discreteMean`: explicit bijections between `TauCeti.Mean G`, `lp.DiscreteMean G`, and finitely additive probability contents on any discrete group `G`, preserving left invariance and identifying `TauCeti.Amenable G` with `Semigroup.IsLeftAmenable G`.
- `GroupTheory.Amenable.CrossStackInterop.crossStack_amenable_tfae`, `GroupTheory.Amenable.CrossStackInterop.amenable_iff_dayFixedPoint_bridge`, `GroupTheory.Amenable.CrossStackInterop.amenable_iff_biInvariant_mean`, `GroupTheory.Amenable.CrossStackInterop.amenable_iff_foelner_net`, `GroupTheory.Amenable.CrossStackInterop.foelner_net_to_invariant_discreteMean`: eight-way cross-stack equivalence linking real and complex left-invariant means, inversion-symmetric bi-invariant means, finitely additive probability contents, discrete `ℓ^∞(G, ℝ)` means, Følner nets, Day's convex-combination fixed-point property without local convexity, and non-paradoxicality.
- `GroupTheory.Amenable.CrossStackInterop.subexponentialGrowth_implies_tauCetiAmenable`, `GroupTheory.Amenable.CrossStackInterop.elementaryAmenable_implies_tauCetiAmenable`, `GroupTheory.Amenable.CrossStackInterop.elementaryAmenable_closure_summary`, `GroupTheory.Amenable.CrossStackInterop.elementaryAmenable_of_directed_iSup`, `GroupTheory.Amenable.CrossStackInterop.containsFreeTwo_not_tauCetiAmenable`: cross-stack transfer of subexponential word growth and elementary amenability (with subgroup, quotient, extension, and directed-union closure) and von Neumann's non-amenability obstruction for groups containing `FreeGroup (Fin 2)`.
- `GroupTheory.Amenable.CrossStackInterop.witness_int_crossStack_amenable`, `GroupTheory.Amenable.CrossStackInterop.witness_freeGroup_finTwo_not_amenable`: non-degenerate positive and negative witnesses under standard Lean axioms.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*


### Day's Fixed-Point Theorem Without Local Convexity, Permanence, and Topological Monoids

`PaperLib.GroupTheory.Amenable.DayFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/DayFixedPoint.lean) · 74 public theorems · 10 definitions · 1,110 lines

This module develops left-invariant discrete means and left amenability of semigroups and monoids (`Semigroup.IsLeftInvariantMean`, `Semigroup.IsLeftAmenable`), Day's fixed-point and Reiter `ℓ¹` equivalence in Hausdorff real topological vector spaces without local convexity, Frey's one-sided Følner property (`Semigroup.IsLeftAmenable.exists_finset_card_image_sdiff_lt`), commutative amenability, Markov–Kakutani without local convexity, the right-absorbing power criterion, quotient and monoid semidirect permanence (`Monoid.SemidirectRight`, `Monoid.SemidirectLeft`), left-zero and disjoint-range non-amenability, and topological amenability (`Monoid.IsTopologicallyAmenable`). All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `Semigroup.IsLeftInvariantMean`, `Semigroup.IsLeftAmenable`, `Semigroup.IsConvexCombMap`, `Semigroup.IsConvexCombAction`, `Semigroup.IsAmbientAffineAction`, `Monoid.IsConvexCombAction`, `Monoid.IsAmbientAffineAction`, `Monoid.IsTopologicallyAmenable`.
- `Semigroup.exists_fixedPoint_of_reiter`, `Semigroup.day_tfae`, `Monoid.day_tfae`, `Semigroup.IsLeftAmenable.exists_finset_card_image_sdiff_lt`, `Semigroup.isLeftAmenable_of_commSemigroup`, `Semigroup.exists_common_fixedPoint_commuting`, `Monoid.isLeftAmenable_of_rightAbsorbing_pow`, `Monoid.isLeftAmenable_semidirectRight`, `Monoid.isLeftAmenable_semidirectLeft_of_surjective`.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1991, *Functional analysis*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*; [Day 1961](https://doi.org/10.1215/ijm/1255631582), *Fixed-point theorems for compact convex sets*


### Discrete Means, Subset Correspondence, Weak-`*` Compactness, and Diffuse Means

`PaperLib.GroupTheory.Amenable.DiscreteMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/DiscreteMean.lean) · 97 public theorems · 16 definitions · 901 lines

This module develops discrete means (`lp.DiscreteMean X`) on an arbitrary type `X` as normalized positive `ℝ`-linear functionals on `ℓ^∞(X, ℝ)`, requiring no topology or algebraic structure on `X`. We establish `1`-Lipschitz continuity and unit operator norm, finitely additive subset evaluation (`lp.DiscreteMean.setMeasure`), pushforward along arbitrary maps (`lp.DiscreteMean.map`), the canonical bijection between means on a subset `S : Set X` and means `m` on `X` satisfying `m.setMeasure S = 1` (`lp.DiscreteMean.subtypeEquiv`), Banach–Alaoglu weak-`*` compactness and asymptotic cluster-point invariance, and diffuse means (`lp.DiscreteMean.IsDiffuse`). All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `lp.DiscreteMean`, `lp.DiscreteMean.mk₀`, `lp.DiscreteMean.eval`, `lp.DiscreteMean.ofFinsupp`, `lp.DiscreteMean.finsetUniform`, `lp.DiscreteMean.combo`, `lp.DiscreteMean.midpoint`, `lp.DiscreteMean.finsetAvg`, `lp.DiscreteMean.isEmpty`, `lp.DiscreteMean.nonempty_iff`: normalized positive linear functionals on `ℓ^∞(X, ℝ)`, Dirac point masses, finitely supported probability distributions, finite uniform averages, and convex combinations.
- `lp.DiscreteMean.abs_apply_le_norm`, `lp.DiscreteMean.abs_apply_sub_apply_le`, `lp.DiscreteMean.lipschitzWith`, `lp.DiscreteMean.toContinuousLinearMap`, `lp.DiscreteMean.norm_toContinuousLinearMap`, `lp.DiscreteMean.mem_range_toContinuousLinearMap_iff`, `lp.DiscreteMean.convex_range_toContinuousLinearMap`: `1`-Lipschitz continuity, operator norm `1`, and dual convexity.
- `lp.DiscreteMean.indicatorInfty`, `lp.DiscreteMean.setMeasure`, `lp.DiscreteMean.setMeasure_univ`, `lp.DiscreteMean.setMeasure_empty`, `lp.DiscreteMean.setMeasure_mono`, `lp.DiscreteMean.setMeasure_union_disjoint`, `lp.DiscreteMean.setMeasure_compl`, `lp.DiscreteMean.setMeasure_biUnion_finset_disjoint`: bounded indicator functions and finitely additive subset measures.
- `lp.DiscreteMean.map`, `lp.DiscreteMean.map_apply`, `lp.DiscreteMean.map_id`, `lp.DiscreteMean.map_comp`, `lp.DiscreteMean.setMeasure_map`, `lp.DiscreteMean.map_eval`, `lp.DiscreteMean.extendZeroInfty`, `lp.DiscreteMean.subtypeEquiv`: pushforward along arbitrary maps and the canonical equivalence `{m : lp.DiscreteMean X // m.setMeasure S = 1} ≃ lp.DiscreteMean S`.
- `lp.DiscreteMean.toWeakDual`, `lp.DiscreteMean.instTopologicalSpace`, `lp.DiscreteMean.isEmbedding_toWeakDual`, `lp.DiscreteMean.instT2Space`, `lp.DiscreteMean.instCompactSpace`, `lp.DiscreteMean.tendsto_iff_forall_apply_tendsto`, `lp.DiscreteMean.continuous_map`, `lp.DiscreteMean.map_eq_of_mapClusterPt`, `lp.DiscreteMean.exists_mapClusterPt_map_eq`: weak-`*` topology, Banach–Alaoglu compactness (for both empty and nonempty `X`), continuity of pushforward, and asymptotic cluster-point invariance.
- `lp.DiscreteMean.IsDiffuse`, `lp.DiscreteMean.isDiffuse_iff_forall_singleton`, `lp.DiscreteMean.isClosed_setOf_isDiffuse`, `lp.DiscreteMean.isCompact_setOf_isDiffuse`, `lp.DiscreteMean.IsDiffuse.map_of_finite_preimage`, `lp.DiscreteMean.not_isDiffuse_eval`: diffuse means, weak-`*` closedness and compactness, finite-fiber pushforward preservation, and non-diffuseness of Dirac evaluations.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; Rudin 1991, *Functional analysis*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*


### Solvable and Finite-Index Permanence, Elementary Amenable Groups, and Chou's Theorem

`PaperLib.GroupTheory.Amenable.Elementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Elementary.lean) · 56 public theorems · 3 definitions · 764 lines

Nilpotent, finite-index, and abstract commensurability permanence for counting-measure Følner sets (`TauCeti.HasFoelnerSets`) and topological-group amenability (`TauCeti.Amenable`), virtual solvability (`Group.IsVirtuallySolvable`), Day's class $\mathcal{EG}$ of elementary amenable groups (`Group.IsElementaryAmenable`), Chou's restricted hierarchy $\mathcal{EG}_0$ (`Group.IsChouElementaryAmenable`), Chou's reduction theorem $\mathcal{EG} = \mathcal{EG}_0$, permanence of $\mathcal{EG}$ under direct products, exact sequences, finite-index subgroups and overgroups, abstract commensurability, and local finite generation, membership of virtually solvable, virtually polycyclic, and dihedral groups, and `[Nontrivial]` separation witnesses on `Multiplicative ℤ`, `DihedralGroup 0`, and `FreeGroup α`.

**Main declarations**

- `Group.IsVirtuallySolvable`, `Group.isVirtuallySolvable_iff`, `Group.instIsVirtuallySolvableOfIsSolvable`, `Group.instIsVirtuallySolvableOfFinite`, `Group.instIsVirtuallySolvableOfIsVirtuallyPolycyclic`, `Group.IsVirtuallySolvable.of_isVirtuallyNilpotent`, `Group.isVirtuallySolvable_congr`, `Group.IsVirtuallySolvable.subgroup`, `Group.IsVirtuallySolvable.of_surjective`, `Group.instIsVirtuallySolvableQuotient`, `Group.isVirtuallySolvable_iff_of_finiteIndex`, `Group.IsAbstractlyCommensurable.isVirtuallySolvable_iff`, `Group.not_isVirtuallySolvable_freeGroup_two`.
- `TauCeti.HasFoelnerSets.of_isNilpotent`, `TauCeti.Amenable.of_isNilpotent`, `TauCeti.amenable_iff_of_finiteIndex`, `TauCeti.hasFoelnerSets_iff_of_finiteIndex`, `Group.IsAbstractlyCommensurable.hasFoelnerSets_iff`, `Group.IsAbstractlyCommensurable.amenable_iff`, `TauCeti.HasFoelnerSets.of_isVirtuallySolvable`, `TauCeti.Amenable.of_isVirtuallySolvable`, `TauCeti.HasFoelnerSets.of_isVirtuallyNilpotent`, `TauCeti.Amenable.of_isVirtuallyNilpotent`, `TauCeti.HasFoelnerSets.of_isPolycyclic`, `TauCeti.Amenable.of_isPolycyclic`, `TauCeti.HasFoelnerSets.of_isVirtuallyPolycyclic`, `TauCeti.Amenable.of_isVirtuallyPolycyclic`.
- `Group.IsElementaryAmenable`, `Group.IsElementaryAmenable.of_commGroup`, `Group.IsElementaryAmenable.of_directed_iSup`, `Group.IsChouElementaryAmenable`, `Group.IsChouElementaryAmenable.of_commGroup`, `Group.IsChouElementaryAmenable.of_directed_iSup`.
- `Group.IsChouElementaryAmenable.isElementaryAmenable`, `Group.IsChouElementaryAmenable.subgroup`, `Group.IsChouElementaryAmenable.of_surjective`, `Group.IsElementaryAmenable.isChouElementaryAmenable`, `Group.isElementaryAmenable_iff_isChouElementaryAmenable`.
- `Group.isElementaryAmenable_congr`, `Group.IsElementaryAmenable.quotient`, `Group.IsElementaryAmenable.of_injective`, `Group.IsElementaryAmenable.of_ker_le_range`, `Group.isElementaryAmenable_iff_subgroup_quotient`, `Group.IsElementaryAmenable.prod`, `Group.isElementaryAmenable_prod_iff`, `Group.IsElementaryAmenable.pi`, `Group.isElementaryAmenable_pi_iff`, `Group.isElementaryAmenable_iff_of_finiteIndex`, `Group.IsAbstractlyCommensurable.isElementaryAmenable_iff`, `Group.IsElementaryAmenable.of_forall_fg`, `Group.IsElementaryAmenable.of_isSolvable`, `Group.IsElementaryAmenable.of_isNilpotent`, `Group.IsElementaryAmenable.of_isVirtuallySolvable`, `Group.IsElementaryAmenable.of_isVirtuallyNilpotent`, `Group.IsElementaryAmenable.of_isPolycyclic`, `Group.IsElementaryAmenable.of_isVirtuallyPolycyclic`, `DihedralGroup.isElementaryAmenable`.
- `Group.IsChouElementaryAmenable.hasFoelnerSets`, `Group.IsElementaryAmenable.hasFoelnerSets`, `Group.IsElementaryAmenable.amenable`, `Group.not_isElementaryAmenable_freeGroup`, `Group.isElementaryAmenable_multiplicative_int`, `Group.exists_nontrivial_isElementaryAmenable`, `Group.exists_nontrivial_not_isElementaryAmenable`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*; [Chou 1980](https://doi.org/10.1215/ijm/1256047608), *Elementary amenable groups*


### Extensive Amenability, Piecewise Actions, and Recurrent Schreier Graphs

`PaperLib.GroupTheory.Amenable.ExtensiveAmenability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/ExtensiveAmenability.lean) · 93 public theorems · 14 definitions · 1,482 lines

Left-action Schreier graphs (`SimpleGraph.leftSchreier`), extensively amenable group actions (`MulAction.IsExtensivelyAmenable`), the Reiter `ℓ¹` characterization, symmetric-difference cocycles with amenable kernel, piecewise groups (`MulAction.piecewiseSubgroup`), full-group embeddings, the Juschenko–Matte Bon–Monod–de la Salle Dirichlet-potential and effective-conductance criteria, and `[Nontrivial]` witnesses on `Multiplicative ℤ` and `FreeGroup (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`leftSchreier`, `leftSchreier_def`, `leftSchreier_adj`, `leftSchreier_adj_of_symm`, `leftSchreier_mono`, `leftSchreier_inv`, `leftSchreier_union_inv`, `finite_neighborSet_leftSchreier`, `locallyFiniteLeftSchreier`, `degree_leftSchreier_le`, `degree_leftSchreier_le_of_symm`, `isLocallyFiniteConductance_unitConductance_leftSchreier`, `preconnected_leftSchreier`, `connected_leftSchreier`, `closure_preimage_val_eq_top`, `connected_leftSchreier_orbit`, `leftSchreier_orbit_adj_iff`, `mem_orbit_iff_of_leftSchreier_adj`, `smulFinset`, `smulFinset_def`, `mem_smulFinset`, `mem_smulFinset_iff_inv_smul_mem`, `smulFinset_empty`, `smulFinset_one`, `smulFinset_mul`, `smulFinset_inv_smulFinset`, `smulFinset_smulFinset_inv`, `card_smulFinset`, `smulFinset_subset_smulFinset`, `coe_smulFinset`, `smulFinset_eq_smul`, `smulFinset_injective`, `smulFinset_symmDiff`, `supersetFinsetIndicator`, `supersetFinsetIndicator_def`, `supersetFinsetIndicator_apply_of_subset`, `supersetFinsetIndicator_apply_of_not_subset`, `zero_le_supersetFinsetIndicator`, `supersetFinsetIndicator_le_one`, `IsExtensivelyAmenable` …

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Juschenko, Matte Bon, Monod & de la Salle 2016](https://doi.org/10.1017/etds.2016.32), *Extensive amenability and an application to interval exchanges*


### Furstenberg's Compact-Space Criterion, State Barycenters, and Day's Fixed-Point Theorem

`PaperLib.GroupTheory.Amenable.FixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/FixedPoint.lean) · 44 public theorems · 10 definitions · 950 lines

This module formalizes the jointly continuous weak-$*$ translation action of a topological group $G$ on its compact Hausdorff space $\mathfrak{M}(G)$ of means (`TauCeti.Mean G`), orbit pullbacks into $\mathrm{UCB}(G)$ and $G$-invariant states on $C(X, \mathbb{R})$, Furstenberg's three-way equivalence between amenability, $G$-invariant states on nonempty compact Hausdorff $G$-spaces, and regular $G$-invariant Borel probability measures, existence and uniqueness of compact-convex state barycenters in Hausdorff locally convex real topological vector spaces, Day's locally convex fixed-point theorem, and the Markov–Kakutani fixed-point theorem.

**Main declarations**

- `TauCeti.Mean.instSMul`, `TauCeti.Mean.instMulAction`, `TauCeti.Mean.instContinuousSMul`, `TauCeti.Mean.smul_def`, `TauCeti.Mean.smul_apply`, `TauCeti.Mean.toContinuousLinearMap_smul`, `TauCeti.Mean.toWeakDual_smul`, `TauCeti.Mean.forall_smul_eq_self_iff_isLeftInvariant`, `TauCeti.Mean.mem_fixedPoints_iff_isLeftInvariant`: jointly continuous left action of `G` on `Mean G` by `(g • m) f = m (UCB.leftTranslation g⁻¹ f)` and characterization of its fixed points as the left-invariant means.
- `TauCeti.UCB.orbitAlgHom`, `TauCeti.UCB.orbitAlgHom_def`, `TauCeti.UCB.orbitAlgHom_apply`, `TauCeti.UCB.orbitAlgHom_comp_smul`: the unital `ℝ`-algebra homomorphism `C(X, ℝ) →ₐ[ℝ] UCB G` sending `f` to `g ↦ f (g • x₀)` on a compact `G`-space `X`, and its equivariance under left translation.
- `ContinuousMap.IsInvariantState`, `ContinuousMap.isInvariantState_iff`, `ContinuousMap.boolUniformState`, `ContinuousMap.boolEvalState`, `ContinuousMap.isInvariantState_boolUniformState`, `ContinuousMap.not_isInvariantState_boolEvalState`: `G`-invariant states on `C(X, ℝ)` together with domain-authentic positive and negative witnesses on `Bool` under `Bool ≃ₜ Bool`.
- `TauCeti.Amenable.exists_isInvariantState`, `TauCeti.Amenable.exists_isProbabilityMeasure_regular_smulInvariantMeasure`, `TauCeti.furstenberg_tfae`, `TauCeti.amenable_iff_forall_compact_exists_isInvariantState`, `TauCeti.amenable_iff_forall_compact_borel_exists_invariant_probabilityMeasure`, `TauCeti.forall_compact_exists_isInvariantState_iff_exists_invariant_probabilityMeasure`: Furstenberg's universe-polymorphic forward theorems and three-way equivalence (`List.TFAE` and pairwise `iff`s).
- `ContinuousLinearMap.restrictContinuousMap`, `existsUnique_stateBarycenter`, `PositiveLinearMap.stateBarycenter`, `PositiveLinearMap.stateBarycenter_mem`, `PositiveLinearMap.apply_stateBarycenter`, `PositiveLinearMap.eq_stateBarycenter_of_forall_dual_eq`: existence, uniqueness, and extracted witness for compact-convex state barycenters in Hausdorff locally convex real topological vector spaces.
- `ContinuousAffineMap.IsContinuousAffineAction`, `TauCeti.Amenable.exists_fixedPoint_continuousAffineMap`, `TauCeti.Amenable.exists_fixedPoint_smul`, `TauCeti.amenable_iff_forall_locallyConvex_exists_fixedPoint`, `exists_fixedPoint_of_commGroup_continuousAffineMap`, `exists_fixedPoint_of_commGroup_smul`, `exists_fixedPoint_continuousAffineMap`, `exists_common_fixedPoint_commuting_continuousAffineMap`: Day's locally convex fixed-point theorem (universe-polymorphic forward directions and full `iff` characterization of amenability) and Markov–Kakutani fixed-point corollaries for commutative topological group actions, single continuous affine maps, and commuting families.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1991, *Functional analysis*; [Glasner 1976](https://doi.org/10.1007/bfb0080139), *Proximal Flows*; [Day 1961](https://doi.org/10.1215/ijm/1255631582), *Fixed-point theorems for compact convex sets*; [Furstenberg 1963](https://doi.org/10.2307/1970220), *A Poisson Formula for Semi-Simple Lie Groups*


### The Følner Function, Generator Invariance, and Superexponential Obstructions

`PaperLib.GroupTheory.Amenable.FoelnerFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/FoelnerFunction.lean) · 26 public theorems · 3 definitions · 647 lines

Flags: 1 formalization caveat

Generator-change invariance for right Følner boundaries, Cayley word diameters, and controlled Følner sequences, together with the group Følner function `PaperLib.Group.foelnerFunction`, the exponential subsequence upper bound along controlled Følner sequences, and the obstruction for groups with superexponential Følner function (`PaperLib.Group.HasSuperexponentialFoelnerFunction`).

**Main definitions**

- `PaperLib.Group.foelnerFunction`: the right-boundary Følner function $\mathrm{Føl}_{G, S}(k)$ measuring the minimum cardinality of a nonempty finite subset `F ⊆ G` with `k · |∂_S^R F| ≤ |F|`.
- `PaperLib.Group.HasSuperexponentialFoelnerFunction`: superexponential growth of `PaperLib.Group.foelnerFunction S k` as `k → ∞`.

**Main results**

- `PaperLib.Group.IsFiniteSymmGenSet.isSymmetricGeneratingSet`, `PaperLib.Group.IsSymmetricGeneratingSet.exists_ncard_folnerRightBoundary_le`, `PaperLib.Group.IsSymmetricGeneratingSet.exists_cayleyWordLength_le`, `PaperLib.Group.IsSymmetricGeneratingSet.exists_wordDiam_le`, `PaperLib.Group.IsControlledRightFoelnerSeq.of_isSymmetricGeneratingSet`, `PaperLib.Group.HasControlledFoelnerSeq.exists_isControlledRightFoelnerSeq`: generator-change invariance across arbitrary finite symmetric generating sets.
- `PaperLib.Group.foelnerFunction_zero`, `PaperLib.Group.foelnerFunction_insert_one`, `PaperLib.Group.foelnerFunction_le_card`, `PaperLib.Group.one_le_foelnerFunction_of_exists`, `PaperLib.Group.exists_card_eq_foelnerFunction_of_exists`, `PaperLib.Group.foelnerFunction_mono_of_exists`, `PaperLib.Group.le_foelnerFunction_of_infinite`, `PaperLib.Group.foelnerFunction_le_card_of_finite`, `PaperLib.Group.exists_foelner_witness_of_hasFoelnerSets`, `PaperLib.Group.le_foelnerFunction_of_hasFoelnerSets_of_infinite`: elementary bounds, attainment, monotonicity, linear lower bounds on infinite groups, and finite-group saturation.
- `PaperLib.Group.IsControlledRightFoelnerSeq.exists_foelnerFunction_subseq_le_exp`, `PaperLib.Group.HasSuperexponentialFoelnerFunction.eventually_exp_lt`, `PaperLib.Group.not_hasSuperexponentialFoelnerFunction_of_finite`, `PaperLib.Group.HasSuperexponentialFoelnerFunction.not_hasControlledFoelnerSeq`, `PaperLib.Group.HasSuperexponentialFoelnerFunction.of_isSymmetricGeneratingSet`: subsequence exponential bound along controlled Følner sequences, generator invariance, and non-existence of controlled Følner sequences under superexponential Følner growth.
- `PaperLib.Group.foelnerFunction_intSymmGenSet_le`, `PaperLib.Group.not_hasSuperexponentialFoelnerFunction_intSymmGenSet`: linear-growth witness on `Multiplicative ℤ`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Erschler 2003](https://doi.org/10.1023/a:1025849602376), *On Isoperimetric Profiles of Finitely Generated Groups*; [Tessera 2009](https://doi.org/10.5802/aif.2449), *Vanishing of the first reduced cohomology with values in an L^p-representation*


### Spanning 4-Regular Forests and Free `FreeGroup (Fin 2)` Actions

`PaperLib.GroupTheory.Amenable.FourRegularForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/FourRegularForest.lean) · 2 public theorems · 12 definitions · 1,473 lines

This module establishes two combinatorial tools used in the construction of paradoxical decompositions and free actions of the non-abelian free group of rank 2 on metric spaces:

1. A bounded-choice Cantor–Schröder–Bernstein theorem: any injection `φ : X × Fin n → X` (with `n ≠ 0`) can be upgraded to a bijection `β : X × Fin n ≃ X` such that every `β (x, i)` equals either `φ (x, i)` or `x`.
2. From any bijection `β : X × Fin 3 ≃ X` with bounded displacement `dist x (β (x, i)) ≤ R`, every connected component of the induced 3-to-1 functional graph carries a spanning 4-regular rooted tree whose edges have length at most `2 * max R 0`. Identifying each tree with the Cayley graph of `FreeGroup (Fin 2)` yields a free `MulAction (FreeGroup (Fin 2)) X` with linear displacement bound `dist x (γ • x) ≤ 2 * max R 0 * FreeGroup.norm γ`.

**Main results**

- `PaperLib.Group.exists_equiv_fin_of_injective`: bounded-choice Cantor–Schröder–Bernstein bijection from an injection `X × Fin n → X`.
- `PaperLib.Group.exists_free_bounded_freeGroup_action_of_equiv_fin3`: free `MulAction (FreeGroup (Fin 2)) X` with linear displacement bound from a bounded-displacement bijection `X × Fin 3 ≃ X`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Whyte 1999](https://doi.org/10.1215/s0012-7094-99-09904-0), *Amenability, bilipschitz equivalence, and the von Neumann conjecture*; [Seward 2014](https://doi.org/10.2140/gt.2014.18.179), *Burnside's Problem, spanning trees and tilings*


### Chou's Property (P) for Free Groups, Free Products, and Ascending HNN Extensions

`PaperLib.GroupTheory.Amenable.FreeTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/FreeTiling.lean) · 7 public theorems · 5 definitions · 757 lines

This module extends `PaperLib.GroupTheory.Amenable.Tiling` by establishing Chou's tiling property (`Group.HasTilingProperty`) for free groups (`FreeGroup α`), binary and arbitrary indexed free products (`Monoid.Coprod` and `Monoid.CoprodI`), directed-union extensions by `ℤ`, and ascending HNN extensions (`HNNExtension G ⊤ B e`).

**Main declarations**

- Free groups & free products: `Group.hasTilingProperty_freeGroup`, `Group.hasTilingProperty_coprod`, `Group.hasTilingProperty_coprodI`.
- Directed-union & HNN permanence: `Group.hasTilingProperty_of_directed_union_by_int`, `Group.hasTilingProperty_hnnExtension_top`, `Group.hasTilingProperty_ascendingHNN`.
- Concrete witness: `Group.hasTilingProperty_freeGroup_fin_two`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Chou 1980](https://doi.org/10.1215/ijm/1256047608), *Elementary amenable groups*


### Furman's Separation Theorem, the Universal Furstenberg Boundary, and the BDL Lemma

`PaperLib.GroupTheory.Amenable.FurstenbergBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/FurstenbergBoundary.lean) · 16 public theorems · 5 definitions · 1,460 lines

Building on `PaperLib.GroupTheory.Amenable.AmenableRadical`, this module proves three major theorems in topological boundary theory for discrete groups under standard Lean axioms, together with subsingleton and nontrivial boundary characterizations for amenable and non-amenable groups:

1. **Furman's Separation Theorem** (`Group.exists_boundary_not_mem_ker`, `Group.exists_metrizable_boundary_not_mem_ker`): for any group `G` and any element `s ∉ Group.amenableRadical G`, there exists a compact Hausdorff `G`-boundary `X` (which is metrizable and second countable whenever `Countable G`) on which `s` acts nontrivially. The proof combines extreme-point rigidity for compact-convex state barycenters, Hahn–Banach extension on a shift orbit closure, Zorn's lemma for minimal invariant closed convex sets of probability states, and Milman's converse (`Convex.extremePoints_closure_convexHull_subset_closure`).
2. **Universal Furstenberg Boundary and Furman's Kernel Theorem** (`Group.FurstenbergBoundary`, `Group.isBoundaryAction_furstenbergBoundary`, `Group.FurstenbergBoundary.exists_continuous_equivariant_surjective`, `Group.ker_furstenbergBoundary_eq_amenableRadical`): products of strongly proximal compact Hausdorff `G`-spaces are strongly proximal (`MulAction.isStronglyProximal_pi`). Taking a minimal closed `G`-invariant subset of the product of all `G`-boundary quotients of `Ultrafilter G` produces the universal Furstenberg boundary `Group.FurstenbergBoundary G` in the same universe as `G`, mapping continuously, `G`-equivariantly, and surjectively onto every compact Hausdorff `G`-boundary in any universe, with kernel `Group.amenableRadical G`.
3. **Bader–Duchesne–Lécureux Lemma** (`MulAction.IsBoundaryAction.ae_eq_probStateSet_of_invariant_measure`, `MulAction.IsBoundaryAction.ae_eq_top_of_invariant_measure_compactConvexProbStates`): on a compact metrizable `G`-boundary `X`, any measurable `G`-equivariant family of nonempty closed convex subsets of `ProbState X` over a `G`-invariant probability space equals `probStateSet X` almost surely.
4. **Amenable vs. non-amenable boundary dichotomy** (`Group.subsingleton_furstenbergBoundary_of_hasFoelnerSets`, `Group.subsingleton_furstenbergBoundary_multiplicative_int`, `Group.nontrivial_furstenbergBoundary_of_not_hasFoelnerSets`, `Group.nontrivial_furstenbergBoundary_freeGroup_two`): `Group.FurstenbergBoundary G` is a singleton if `G` is amenable and nontrivial if `G` is non-amenable.

**Main declarations**

- `Group.exists_boundary_not_mem_ker`, `Group.exists_metrizable_boundary_not_mem_ker`
- `MulAction.isStronglyProximal_pi`
- `Group.FurstenbergBoundary`, `Group.isBoundaryAction_furstenbergBoundary`, `Group.FurstenbergBoundary.exists_continuous_equivariant_surjective`, `Group.ker_furstenbergBoundary_eq_amenableRadical`
- `MulAction.IsBoundaryAction.ae_eq_probStateSet_of_invariant_measure`, `MulAction.IsBoundaryAction.ae_eq_top_of_invariant_measure_compactConvexProbStates`
- `Group.subsingleton_furstenbergBoundary_of_hasFoelnerSets`, `Group.subsingleton_furstenbergBoundary_multiplicative_int`, `Group.nontrivial_furstenbergBoundary_of_not_hasFoelnerSets`, `Group.nontrivial_furstenbergBoundary_freeGroup_two`

**Sources**: [Glasner 1976](https://doi.org/10.1007/bfb0080139), *Proximal Flows*; [Furstenberg 1973](https://doi.org/10.1090/pspum/026/0352328), *Boundary theory and stochastic processes on homogeneous spaces*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Breuillard, Kalantar, Kennedy & Ozawa 2017](https://doi.org/10.1007/s10240-017-0091-2), *C*-simplicity and the unique trace property for discrete groups*


### Word-Ball Growth, Subexponential Growth Amenability, and Baumslag–Solitar Separation

`PaperLib.GroupTheory.Amenable.Growth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Growth.lean) · 55 public theorems · 7 definitions · 942 lines

Combinatorial word-ball growth (`Group.wordBall`, `Group.wordGrowth`), Fekete exponential growth rate (`Group.growthRate`), subexponential word growth (`Group.HasSubexponentialGrowth`), the Adel'son-Vel'skii–Shreider amenability theorem, and the exponential-growth separation on the metabelian Baumslag–Solitar group `BaumslagSolitarOne 2` ($\mathrm{BS}(1, 2) \cong \mathbb{Z}[1/2] \rtimes_2 \mathbb{Z}$).

**Main declarations**

- `Group.symmUnitFinset`, `Group.symmUnitFinset_def`, `Group.coe_symmUnitFinset`, `Group.mem_symmUnitFinset_iff`, `Group.wordBall`, `Group.wordBall_def`, `Group.wordBall_zero`, `Group.coe_wordBall`, `Group.mem_wordBall_iff`, `Group.wordBall_mono`, `Group.wordBall_add`, `Group.wordGrowth`, `Group.wordGrowth_def`, `Group.card_wordBall`, `Group.wordGrowth_zero`, `Group.one_le_wordGrowth`, `Group.wordGrowth_pos`, `Group.wordGrowth_mono`, `Group.wordGrowth_add_le`, `Group.submultiplicative_wordGrowth`.
- `Group.growthRate`, `Group.growthRate_def`, `Group.growthRate_eq_submultiplicative_lim`, `Group.growthRate_le_rpow`, `Group.one_le_growthRate`, `Group.growthRate_le_wordGrowth_one`, `Group.tendsto_wordGrowth_rpow_inv`, `Group.wordGrowth_le_of_subset_symmUnit_pow`, `Group.growthRate_le_pow_of_subset_symmUnit_pow`, `Group.growthRate_eq_one_iff_of_closure_eq_top`.
- `Group.HasSubexponentialGrowth`, `Group.hasSubexponentialGrowth_iff`, `Group.hasSubexponentialGrowth_iff_exists`, `Group.growthRate_map_le`, `Group.HasSubexponentialGrowth.of_surjective`, `Group.instHasSubexponentialGrowthQuotient`, `Group.hasSubexponentialGrowth_congr`, `Group.instHasSubexponentialGrowthOfFinite`, `Group.instHasSubexponentialGrowthOfIsMulCommutativeOfFG`, `Group.HasSubexponentialGrowth.of_commGroup_fg`.
- `Group.HasSubexponentialGrowth.hasFoelnerSets`, `Group.HasSubexponentialGrowth.amenable`, `Group.not_hasSubexponentialGrowth_freeGroup`.
- `BaumslagSolitarOne.bs12GenFinset`, `BaumslagSolitarOne.bs12GenFinset_def`, `BaumslagSolitarOne.closure_bs12GenFinset_eq_top`, `BaumslagSolitarOne.isElementaryAmenable_two`, `BaumslagSolitarOne.hasFoelnerSets_two`, `BaumslagSolitarOne.amenable`, `BaumslagSolitarOne.two_pow_le_wordGrowth_bs12GenFinset_mul`, `BaumslagSolitarOne.sqrt_two_le_growthRate_bs12GenFinset`, `BaumslagSolitarOne.one_lt_growthRate_bs12GenFinset`, `BaumslagSolitarOne.not_hasSubexponentialGrowth_two`, `Group.exists_nontrivial_hasSubexponentialGrowth`, `Group.exists_fg_solvable_isElementaryAmenable_not_hasSubexponentialGrowth`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*


### Foundations of the Haagerup Property and Conditionally Negative-Definite Kernels

`PaperLib.GroupTheory.Amenable.HaagerupProperty.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/HaagerupProperty/Basic.lean) · 50 public theorems · 4 definitions · 970 lines

This module develops the kernel-theoretic and group-theoretic foundations of the Haagerup property (`TauCeti.HasHaagerupProperty`) for discrete groups, formalized under standard Lean axioms:

1. **Complex Hermitian conditionally negative-definite kernels (`PaperLib.HaagerupProperty.IsComplexConditionallyNegDef`) and complex Schoenberg theorem**: conjugate-symmetric kernels $K : X \times X \to \mathbb{C}$ whose zero-sum Hermitian forms are real and nonpositive, equivalence with `TauCeti.IsConditionallyNegDef` for real-valued kernels, and Schoenberg's characterization $K$ complex conditionally negative definite iff $(x, y) \mapsto \exp(-t K(x, y))$ is positive semidefinite for all $t > 0$ (equivalently $t \ge 0$).
2. **Single-scale ($t = 1$) converse sharpness (`PaperLib.HaagerupProperty.schoenbergIntKernel`)**: an explicit symmetric, nonnegative, zero-diagonal, left-invariant kernel on `Multiplicative ℤ` lifted from $\mathbb{Z}/4\mathbb{Z}$ with values $(0, 1, 3, 1)$ for which $(g, h) \mapsto \exp(-K(g, h))$ is positive semidefinite at $t = 1$, yet $K$ fails conditional negative definiteness.
3. **Kolmogorov–Delorme–Guichardet Hilbert squared-distance realization**: a real kernel $K$ on $X$ is conditionally negative definite with vanishing diagonal iff $K(x, y) = \|R(x) - R(y)\|^2$ for a map $R : X \to \mathcal{H}$ into a real Hilbert space (with $R(x_0) = 0$ at any chosen basepoint $x_0 \in X$).
4. **Subgroup zero-extension, local-to-global permanence, and finite direct products**: `PaperLib.Subgroup.extendZero` preserves positive definiteness of left-invariant kernels and cofinite decay, yielding `TauCeti.HasHaagerupProperty G ↔ ∀ K : Subgroup G, K.FG → TauCeti.HasHaagerupProperty K` as well as stability under binary and finite indexed direct products.

**Main definitions**

- `PaperLib.HaagerupProperty.IsComplexConditionallyNegDef`: complex Hermitian conditionally negative-definite kernels $X \times X \to \mathbb{C}$.
- `PaperLib.HaagerupProperty.schoenbergModFourFun`: profile $(0, 1, 3, 1)$ on $\mathbb{Z}/4\mathbb{Z}$.
- `PaperLib.HaagerupProperty.schoenbergIntKernel`: left-invariant kernel on `Multiplicative ℤ` lifted from `PaperLib.HaagerupProperty.schoenbergModFourFun`.
- `PaperLib.Subgroup.extendZero`: zero-extension of a function $H \to \alpha$ on a subgroup $H \le G$ to the ambient group $G$.

**Main results**

- `PaperLib.HaagerupProperty.isComplexConditionallyNegDef_ofReal_iff`: equivalence between `PaperLib.HaagerupProperty.IsComplexConditionallyNegDef` for real-valued kernels and `TauCeti.IsConditionallyNegDef`.
- `PaperLib.HaagerupProperty.schoenberg_complex_exp_kernel_tfae`, `PaperLib.HaagerupProperty.isComplexConditionallyNegDef_iff_posSemidef_exp_pos`, `PaperLib.HaagerupProperty.isComplexConditionallyNegDef_iff_posSemidef_exp_nonneg`: Schoenberg's exponential theorem for complex Hermitian kernels.
- `PaperLib.HaagerupProperty.posSemidef_cexp_neg_schoenbergIntKernel`, `PaperLib.HaagerupProperty.not_isConditionallyNegDef_schoenbergIntKernel`, `PaperLib.HaagerupProperty.not_isComplexConditionallyNegDef_schoenbergIntKernel`: sharpness of all-scale quantification in Schoenberg's converse at $t = 1$.
- `PaperLib.HaagerupProperty.exists_hilbert_norm_sub_sq_pointed`, `PaperLib.HaagerupProperty.exists_hilbert_norm_sub_sq_iff`: Kolmogorov–Delorme–Guichardet real Hilbert squared-distance realization.
- `PaperLib.Subgroup.tendsto_extendZero_cofinite`, `PaperLib.Subgroup.posSemidef_extendZero`: cofinite decay and positive-definite zero-extension from a subgroup.
- `PaperLib.HaagerupProperty.hasHaagerupProperty_iff_forall_fg_subgroup`, `PaperLib.HaagerupProperty.hasHaagerupProperty_prod`, `PaperLib.HaagerupProperty.hasHaagerupProperty_pi`: local-to-global reduction to finitely generated subgroups and closure under finite products.

**Sources**: [Cherix, Cowling, Jolissaint et al. 2001](https://doi.org/10.1007/978-3-0348-8237-8), *Groups with the Haagerup Property: Gromov's a-T-menability*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Sequential, Conditionally Negative-Definite, Hilbert, and Word-Length Characterizations

`PaperLib.GroupTheory.Amenable.HaagerupProperty.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/HaagerupProperty/Characterization.lean) · 46 public theorems · 7 definitions · 807 lines

This module establishes the countable-group equivalence theory, word-length asymptotics, and countability sharpness for the Haagerup property (`TauCeti.HasHaagerupProperty`), formalized under standard Lean axioms:

1. **Sequential approximations, proper symmetric CND functions, and Hilbert realizations**: `PaperLib.HaagerupProperty.IsSequentialHaagerupApprox`, `PaperLib.HaagerupProperty.IsNormalizedSequentialHaagerupApprox`, `PaperLib.HaagerupProperty.HasSequentialHaagerup`, `PaperLib.HaagerupProperty.IsProperSymmetricCND`, `PaperLib.HaagerupProperty.HasProperSymmetricCND`, `PaperLib.HaagerupProperty.IsHaagerupRealization`, `PaperLib.HaagerupProperty.IsHaagerupHilbertMap`, together with unconditional normalization, basepoint shifting, and the implications `HasProperSymmetricCND G → HasSequentialHaagerup G → HasHaagerupProperty G` for arbitrary discrete groups.
2. **Cherix–Cowling–Jolissaint–Julg–Valette six-way equivalence on countable groups**: `PaperLib.HaagerupProperty.hasHaagerupProperty_countable_tfae` and pairwise `iff`s equating `HasHaagerupProperty G`, normalized and unnormalized sequential approximations, proper symmetric conditionally negative-definite functions (with or without `ψ 1 = 0`), and proper left-invariant Hilbert squared-distance realizations on any `[Countable G]`.
3. **Word-length filter bridge on finitely generated groups**: for any finite generating subset `A ⊆ G` (`Subgroup.closure A = ⊤`, `A.Finite`), `Filter.comap (Group.wordLength A) atTop` coincides with `cofinite : Filter G`, identifying decay or divergence in word length with decay or divergence outside finite subsets.
4. **Explicit witnesses and countability sharpness**: explicit Hilbert squared-distance realization on `Multiplicative ℤ`, sequential and proper CND consequences on countable free groups, and the uncountable Boolean group `Multiplicative (⨁ _ : ℝ, ZMod 2)` satisfying `HasHaagerupProperty` (since every finitely generated subgroup is finite) while admitting no proper function, proper symmetric CND function, or sequential Haagerup approximation.

**Main definitions**

- `PaperLib.HaagerupProperty.IsSequentialHaagerupApprox`: unnormalized sequential $c_0$ positive-definite approximation converging pointwise to $1$.
- `PaperLib.HaagerupProperty.IsNormalizedSequentialHaagerupApprox`: sequential Haagerup approximation normalized by `φ n 1 = 1`.
- `PaperLib.HaagerupProperty.HasSequentialHaagerup`: existence of a sequential Haagerup approximation on a discrete group `G`.
- `PaperLib.HaagerupProperty.IsProperSymmetricCND`: proper symmetric conditionally negative-definite function `ψ : G → ℝ`.
- `PaperLib.HaagerupProperty.HasProperSymmetricCND`: existence of a proper symmetric conditionally negative-definite function on a discrete group `G`.
- `PaperLib.HaagerupProperty.IsHaagerupRealization`: proper left-invariant squared-distance realization `ψ (h⁻¹ * g) = ‖R g - R h‖ ^ 2` with `R 1 = 0`.
- `PaperLib.HaagerupProperty.IsHaagerupHilbertMap`: proper `G`-invariant squared-distance map `R : G → H` with `R 1 = 0`.

**Main results**

- `PaperLib.HaagerupProperty.hasSequentialHaagerup_iff_exists_normalized`, `PaperLib.HaagerupProperty.hasProperSymmetricCND_iff_exists_map_one_zero`, `PaperLib.HaagerupProperty.IsProperSymmetricCND.nonneg_of_map_one_zero`, `PaperLib.HaagerupProperty.isHaagerupRealization_norm_sq_iff_isHaagerupHilbertMap`: normalization, basepoint shifting, and realization equivalence.
- `PaperLib.HaagerupProperty.IsProperSymmetricCND.isSequentialHaagerupApprox_exp`, `PaperLib.HaagerupProperty.HasProperSymmetricCND.hasSequentialHaagerup`, `PaperLib.HaagerupProperty.HasSequentialHaagerup.hasHaagerupProperty`, `PaperLib.HaagerupProperty.HasProperSymmetricCND.hasHaagerupProperty`: unconditional Schoenberg and sequential implications for arbitrary discrete groups.
- `PaperLib.HaagerupProperty.exists_isProperSymmetricCND_of_countable`, `PaperLib.HaagerupProperty.hasHaagerupProperty_countable_tfae`, `PaperLib.HaagerupProperty.hasHaagerupProperty_iff_hasSequentialHaagerup`, `PaperLib.HaagerupProperty.hasHaagerupProperty_iff_hasProperSymmetricCND`, `PaperLib.HaagerupProperty.hasHaagerupProperty_iff_exists_isHaagerupHilbertMap`, `PaperLib.HaagerupProperty.hasHaagerupProperty_iff_exists_isHaagerupRealization`: Cherix–Cowling–Jolissaint–Julg–Valette equivalences on countable discrete groups.
- `PaperLib.HaagerupProperty.countable_of_closure_eq_top_of_finite`, `PaperLib.HaagerupProperty.comap_wordLength_atTop_eq_cofinite`, `PaperLib.HaagerupProperty.tendsto_wordLength_atTop_iff_tendsto_cofinite`: word-length filter bridge on finitely generated groups.
- `PaperLib.HaagerupProperty.isHaagerupRealization_multiplicative_int`, `PaperLib.HaagerupProperty.hasHaagerupProperty_multiplicative_int`, `PaperLib.HaagerupProperty.hasProperSymmetricCND_freeGroup`, `PaperLib.HaagerupProperty.hasSequentialHaagerup_freeGroup`, `PaperLib.HaagerupProperty.hasHaagerupProperty_multiplicative_directSum_real_zmod_two`, `PaperLib.HaagerupProperty.not_hasProperSymmetricCND_multiplicative_directSum_real_zmod_two`, `PaperLib.HaagerupProperty.not_hasSequentialHaagerup_multiplicative_directSum_real_zmod_two`: explicit realizations on `Multiplicative ℤ` and countable free groups, and countability sharpness on `Multiplicative (⨁ _ : ℝ, ZMod 2)`.

**Sources**: [Cherix, Cowling, Jolissaint et al. 2001](https://doi.org/10.1007/978-3-0348-8237-8), *Groups with the Haagerup Property: Gromov's a-T-menability*


### Locally Finite Amenability, Stabilizer Descent, and Inner Amenable Groups

`PaperLib.GroupTheory.Amenable.InnerAmenable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/InnerAmenable.lean) · 43 public theorems · 3 definitions · 978 lines

Amenability of locally finite groups (`TauCeti.Group.IsLocallyFinite`), Juschenko's stabilizer descent for amenable actions, and the structural theory of inner amenable (`Group.IsInnerAmenable`) and diffusely inner amenable (`Group.IsDiffuseInnerAmenable`) groups: conjugation Følner sets (`Group.IsCFolnerSet`), Reiter's `ℓ¹` criterion on `G \ {1}`, permanence for nontrivial amenable groups and finite conjugacy classes, centralizer and CT descent (yielding non-inner-amenability of non-abelian free groups), equivalence of diffuse inner amenability with arbitrarily large c-Følner sets and its coincidence with inner amenability for ICC groups (`Group.IsICC`), and the Duchesne–Tucker-Drob–Wesolek direct product theorem.

**Main declarations**

- `TauCeti.Group.IsLocallyFinite.amenable`, `TauCeti.Group.IsLocallyFinite.hasFoelnerSets`, `MulAction.IsAmenable.hasFoelnerSets_of_stabilizer`, `MulAction.IsAmenable.amenable_of_stabilizer`
- `ConjAct.instMulActionNonOne`, `ConjAct.coe_smul_nonOne`, `Group.IsInnerAmenable`, `Group.isInnerAmenable_def`, `Group.isInnerAmenable_iff`, `Group.isInnerAmenable_iff_exists_addContent`, `MulEquiv.isInnerAmenable_iff`, `Group.IsInnerAmenable.nontrivial`, `Group.not_isInnerAmenable_of_subsingleton`, `Group.IsCFolnerSet`, `Group.isCFolnerSet_def`, `Group.isCFolnerSet_iff`, `Group.isInnerAmenable_iff_cFolner`, `Group.isInnerAmenable_iff_reiter`, `Group.IsInnerAmenable.of_hasFoelnerSets`, `Group.IsInnerAmenable.of_amenable`, `Group.isInnerAmenable_of_finite_conjugatesOf`, `Group.isInnerAmenable_of_mem_center`, `Group.IsInnerAmenable.hasFoelnerSets_of_centralizer`, `Group.IsInnerAmenable.hasFoelnerSets_of_isCommTransitive`
- `Group.IsDiffuseInnerAmenable`, `Group.isDiffuseInnerAmenable_def`, `Group.isDiffuseInnerAmenable_iff`, `Group.isDiffuseInnerAmenable_iff_singleton`, `Group.IsDiffuseInnerAmenable.infinite`, `Group.not_isDiffuseInnerAmenable_of_finite`, `Group.IsDiffuseInnerAmenable.isInnerAmenable`, `Group.IsDiffuseInnerAmenable.of_hasFoelnerSets`, `MulEquiv.isDiffuseInnerAmenable_iff`, `Group.isDiffuseInnerAmenable_iff_arbitrarily_large_cFolner`, `Group.IsICC.isInnerAmenable_iff_isDiffuseInnerAmenable`, `Group.isInnerAmenable_prod_iff`, `Group.IsDiffuseInnerAmenable.of_prod_finite`, `Group.not_isInnerAmenable_freeGroup`, and `[Nontrivial]` separating witnesses.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Effros 1975](https://doi.org/10.1090/s0002-9939-1975-0355626-6), *Property Γ and inner amenability*; [Vaes 2012](https://doi.org/10.1007/s11511-012-0079-1), *An inner amenable group whose von Neumann algebra does not have property Gamma*; [Haagerup & Olesen 2017](https://doi.org/10.1016/j.jfa.2017.02.003), *Non-inner amenability of the Thompson groups T and V*


### Hulanicki–Reiter Weak Containment, Spectral Gap, and Kesten's Criterion

`PaperLib.GroupTheory.Amenable.Kesten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Kesten.lean) · 24 public theorems · 3 definitions · 814 lines

This module develops the $\ell^2$ representation-theoretic and random-walk characterizations of Følner sets and discrete amenability on arbitrary groups $G$:

1. **Hulanicki–Reiter $\ell^2$ equivalence and spectral-gap dichotomy**: The counting-measure left regular representation $\lambda_G$ on $\ell^2(G, \mathbb{K})$ admits almost-invariant unit vectors iff $G$ admits Følner sets (`TauCeti.HasFoelnerSets G`), and has spectral gap iff $G$ is finite or $G$ does not admit Følner sets.
2. **Kesten's spectral-radius and generating return-probability theorem**: Unconditionally, $(p_\mu^{(2n)})^{1/(2n)} \to \lVert M_\mu \rVert$ for every finitely supported symmetric probability distribution $\mu \in \mathbb{R}[G]$, and Følner sets imply $\lVert M_\mu \rVert = 1$. When $\mathrm{supp}(\mu)$ generates $G$, admitting Følner sets, $\lVert M_\mu \rVert = 1$, and $(p_\mu^{(2n)})^{1/(2n)} \to 1$ are equivalent; hence the uniform symmetric random walk `MonoidAlgebra.uniformFreeWalk` on any finite nontrivial alphabet satisfies $\lVert M_\mu \rVert < 1$.

**Main declarations**

- `MeasureTheory.Measure.hasFoelnerSets_of_hasAlmostInvariantVectors_count_leftRegular`, `MeasureTheory.Measure.hasAlmostInvariantVectors_count_leftRegular_iff`, `MeasureTheory.Measure.hasAlmostInvariantVectors_count_leftRegular_real_iff_complex`, `MeasureTheory.Measure.hasSpectralGap_count_leftRegular_iff`, `MeasureTheory.Measure.hasSpectralGap_count_leftRegular_iff_of_infinite`: Hulanicki–Reiter $\ell^2$ almost-invariant vector equivalence and left-regular spectral-gap dichotomy.
- `MonoidAlgebra.IsSymmetricProb.tendsto_returnProb_two_mul_rpow`, `MonoidAlgebra.IsSymmetricProb.norm_markovAlgHom_eq_one_of_hasFoelnerSets`, `MonoidAlgebra.IsSymmetricProb.hasFoelnerSets_of_norm_markovAlgHom_eq_one`, `MonoidAlgebra.IsSymmetricProb.kesten_tfae`, `MonoidAlgebra.IsSymmetricProb.hasFoelnerSets_iff_norm_markovAlgHom_eq_one`, `MonoidAlgebra.IsSymmetricProb.hasFoelnerSets_iff_tendsto_returnProb`, `MonoidAlgebra.uniformFreeWalk`, `MonoidAlgebra.isSymmetricProb_uniformFreeWalk`, `MonoidAlgebra.closure_support_uniformFreeWalk`, `MonoidAlgebra.norm_markovAlgHom_uniformFreeWalk_lt_one`: Kesten's unconditional return-probability limit, generating three-way amenability equivalence, and free-group strict contraction.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Kesten 1959](https://doi.org/10.1090/s0002-9947-1959-0109367-6), *Symmetric random walks on groups*; [Kesten 1959](https://doi.org/10.7146/math.scand.a-10568), *Full Banach Mean Values on Countable groups*; [Hulanicki 1966](https://doi.org/10.4064/sm-27-2-87-104), *Means and Følner condition on locally compact groups*


### Symmetric Random Walks, Return Probabilities, and Markov Averaging Operators

`PaperLib.GroupTheory.Amenable.MarkovOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/MarkovOperator.lean) · 46 public theorems · 4 definitions · 457 lines

For a group $G$, this module formalizes finitely supported symmetric probability distributions $\mu \in \mathbb{R}[G]$, $n$-step return probabilities $p_\mu^{(n)} = \mu^{* n}(1)$, the identity unit point mass $\mathrm{e}_1 \in \ell^2(G, \mathbb{R})$, and the Markov averaging algebra homomorphism $M_\mu : \ell^2(G, \mathbb{R}) \to \ell^2(G, \mathbb{R})$, establishing norm contraction, self-adjointness, the discrete Dirichlet form identity, the two-step contraction bound, and the $2n$-step return-probability identity $p_\mu^{(2n)} = \lVert M_\mu^n \mathrm{e}_1 \rVert_2^2$.

**Main declarations**

- `MeasureTheory.Measure.unitMassOne`, `MeasureTheory.Measure.unitMassOne_def`, `MeasureTheory.Measure.coeFn_unitMassOne_apply`, `MeasureTheory.Measure.norm_unitMassOne`, `MeasureTheory.Measure.inner_unitMassOne_left`: unit point mass $\mathrm{e}_1 \in \ell^2(G, \mathbb{R})$ at $1 \in G$.
- `MonoidAlgebra.IsSymmetricProb`, `MonoidAlgebra.isSymmetricProb_def`, `MonoidAlgebra.isSymmetricProb_iff`, `MonoidAlgebra.isSymmetricProb_one`, `MonoidAlgebra.IsSymmetricProb.pow`, `MonoidAlgebra.isSymmetricProb_mapDomainRingEquiv_iff`, `MonoidAlgebra.exists_isSymmetricProb`, `MonoidAlgebra.exists_not_isSymmetricProb`, `MonoidAlgebra.returnProb`, `MonoidAlgebra.returnProb_apply`: finitely supported symmetric probability distributions on $G$, convolution-power stability, isomorphism invariance, `[Nontrivial]` positive and negative witnesses, and return probabilities.
- `MonoidAlgebra.markovAlgHom`, `MonoidAlgebra.markovAlgHom_def`, `MonoidAlgebra.coeFn_markovAlgHom_apply`, `MonoidAlgebra.markovAlgHom_one`, `MonoidAlgebra.markovAlgHom_mul`, `MonoidAlgebra.markovAlgHom_pow`, `MonoidAlgebra.IsSymmetricProb.norm_markovAlgHom_le_one`, `MonoidAlgebra.IsSymmetricProb.isSelfAdjoint_markovAlgHom`, `MonoidAlgebra.IsSymmetricProb.inner_sub_markovAlgHom_self`, `MonoidAlgebra.IsSymmetricProb.norm_sub_markovAlgHom_sq_apply_sq_le`, `MonoidAlgebra.IsSymmetricProb.returnProb_two_mul`: Markov averaging operator algebra homomorphism, self-adjoint contraction, Dirichlet form identity, two-step contraction bound, and $2n$-step return-probability norm identity.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Kesten 1959](https://doi.org/10.1090/s0002-9947-1959-0109367-6), *Symmetric random walks on groups*


### Extremal Left-Invariant Means, Mean Correlation, and Mean Convolution

`PaperLib.GroupTheory.Amenable.MeanConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/MeanConvolution.lean) · 112 public theorems · 13 definitions · 999 lines

For a topological group `G`, `TauCeti.Mean.toWeakDual : Mean G → WeakDual ℝ (UCB G)` identifies left-invariant means on `TauCeti.UCB G` with a weak-*-compact convex subset `TauCeti.Mean.leftInvariantWeakDualSet G` of the dual closed unit ball. By Bauer's maximum principle (via weak-*-compact exposed faces and Krein–Milman), on any amenable topological group every `f : UCB G` attains both its supremum and its infimum over left-invariant means at an extremal left-invariant mean (`TauCeti.Mean.IsExtremalLeftInvariant`).

**Main declarations**

- `TauCeti.Mean.leftInvariantWeakDualSet`, `TauCeti.Mean.leftInvariantWeakDualSet_eq_setOf`, `TauCeti.Mean.convex_leftInvariantWeakDualSet`, `TauCeti.Mean.isCompact_leftInvariantWeakDualSet`
- `TauCeti.Mean.IsExtremalLeftInvariant`, `TauCeti.Mean.isExtremalLeftInvariant_iff_mem_extremePoints`, `TauCeti.Mean.exists_isExtremalLeftInvariant_apply_eq_sSup`, `TauCeti.Mean.exists_isExtremalLeftInvariant`, `TauCeti.Mean.isExtremalLeftInvariant_iff_eq_uniform`
- `TauCeti.UCB.ofBounded`, `TauCeti.UCB.invComp`, `TauCeti.Mean.invConj`, `TauCeti.Mean.IsLeftInvariant.invConj`, `TauCeti.Mean.IsExtremalLeftInvariant.invConj`
- `TauCeti.UCB.meanCorr`, `TauCeti.UCB.meanConv`, `TauCeti.Mean.IsExtremalLeftInvariant.apply_meanCorr`, `TauCeti.Mean.IsExtremalLeftInvariant.apply_meanCorr_of_commGroup`, `TauCeti.Mean.IsExtremalLeftInvariant.apply_meanConv`, `TauCeti.Mean.IsExtremalLeftInvariant.apply_meanConv_of_commGroup`
- `TauCeti.ComplexUCB.invComp`, `TauCeti.ComplexUCB.meanCorr`, `TauCeti.ComplexUCB.meanConv`, `TauCeti.Mean.IsExtremalLeftInvariant.toComplexMean_apply_meanCorr`, `TauCeti.Mean.IsExtremalLeftInvariant.toComplexMean_apply_meanConv`
- `TauCeti.Mean.exists_isExtremalLeftInvariant_multiplicative_int`, `TauCeti.Mean.exists_isLeftInvariant_not_isExtremalLeftInvariant_and_apply_meanCorr_ne`, `TauCeti.Mean.exists_isExtremalLeftInvariant_apply_meanConv_ne_mul_self`

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1991, *Functional analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*


### Semidirect Products of Monoids and Klawe's Strong-Følner Obstruction

`PaperLib.GroupTheory.Amenable.MonoidSemidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/MonoidSemidirect.lean) · 101 public theorems · 22 definitions · 938 lines

This module develops reusable algebraic and combinatorial infrastructure for semigroups and monoids underlying amenability of non-cancellative and one-sided cancellative semigroups:

1. **Opposite endomorphism actions**: `Monoid.End.opMulEquiv : Monoid.End T ≃* Monoid.End Tᵐᵒᵖ`, `MonoidHom.opAction : (M →* Monoid.End T) → (M →* Monoid.End Tᵐᵒᵖ)`, and the injective forgetful homomorphism `MulAut.toMonoidEnd : MulAut T →* Monoid.End T`.
2. **Left semidirect products (`Monoid.SemidirectLeft`)**: for monoids $T, S$ and a left action $\varphi : S \to \mathrm{End}(T)$ by monoid endomorphisms, $T \rtimes_\varphi S$ with product $(t_1, s_1)(t_2, s_2) = (t_1 \, \varphi(s_1)(t_2),\, s_1 s_2)$, canonical inclusions `inl` and `inr`, retraction `proj`, normal form, semiconjugation law, universal `lift`, and isomorphism `mulEquivSemidirectProduct` with Mathlib's group `SemidirectProduct`.
3. **Right semidirect products (`Monoid.SemidirectRight`) and opposite duality**: for monoids $S, T$ and $\psi : S^{\mathrm{op}} \to \mathrm{End}(T)$, $S \ltimes_\psi T$ with product $(s_1, t_1)(s_2, t_2) = (s_1 s_2,\, \psi(\mathrm{op}\, s_2)(t_1)\, t_2)$, inclusions, retraction, universal `lift`, and opposite duality `Monoid.SemidirectRight.mulEquivOpLeft` realizing $S \ltimes_\psi T \simeq^* (T^{\mathrm{op}} \rtimes_{\psi^{\mathrm{op}}} S^{\mathrm{op}})^{\mathrm{op}}$.
4. **Klawe's strong-Følner obstruction in right-cancellative semigroups**: for $s \ne t$ with $r s = r t$ and finite $A \subseteq S$, $|A| \le 2 |A \setminus r A| + |A \setminus s A| + |A \setminus t A|$ (hence the $(2, 1, 2)$, $(2, 2, 2)$, $(3, 1)$, and $(3, 2)$ bounds, plus the $1/4$ and $1/5$ boundary dichotomies).
5. **Witnesses and sharpness**: non-abelian monoid semidirect products by non-bijective endomorphisms, finite non-unital and infinite unital right-cancellative witnesses, and failure on $(\mathbb{Z}/2\mathbb{Z}, \cdot)$ without right cancellability.

**Main declarations**

- `Monoid.End.opMulEquiv`, `MonoidHom.opAction`, `MulAut.toMonoidEnd`, `MulAut.toMonoidEnd_injective`
- `Monoid.SemidirectLeft`, `Monoid.SemidirectLeft.inl`, `Monoid.SemidirectLeft.inr`, `Monoid.SemidirectLeft.proj`, `Monoid.SemidirectLeft.lift`, `Monoid.SemidirectLeft.mulEquivProd`, `Monoid.SemidirectLeft.mulEquivSemidirectProduct`
- `Monoid.SemidirectRight`, `Monoid.SemidirectRight.inl`, `Monoid.SemidirectRight.inr`, `Monoid.SemidirectRight.proj`, `Monoid.SemidirectRight.lift`, `Monoid.SemidirectRight.mulEquivProd`, `Monoid.SemidirectRight.mulEquivOpLeft`
- `Semigroup.klawe_card_le_two_one_one`, `Semigroup.klawe_card_le_asymm`, `Semigroup.klawe_card_le`, `Semigroup.klawe_card_le_three_add_one`, `Semigroup.klawe_card_le_three_add_two`, `Semigroup.klawe_div_four_le_or`, `Semigroup.klawe_div_five_le_or`, `Semigroup.klawe_div_five_le_symmDiff_or`
- `Semigroup.exists_nontrivial_monoidSemidirect_nonBijective`, `Semigroup.exists_finite_rightCancel_klawe_witness`, `Semigroup.exists_infinite_monoid_rightCancel_klawe_witness`, `Semigroup.exists_not_klawe_without_isRightCancelMul`

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Klawe 1977](https://doi.org/10.2140/pjm.1977.73.91), *Semidirect product of semigroups in relation to amenability, cancellation properties, and strong Følner conditions*


### Monotileable Groups and Weiss's Monotileability Theorem

`PaperLib.GroupTheory.Amenable.Monotileable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Monotileable.lean) · 28 public theorems · 2 definitions · 1,059 lines

This module develops monotiles and monotileability (`Group.IsMonotile`, `Group.IsMonotileable`) for arbitrary groups and proves **Weiss's Monotileability Theorem**: every residually finite group admitting Følner sets (equivalently, every residually finite discrete amenable group) admits a Følner net consisting of complete finite-index normal subgroup transversals, and is therefore monotileable.

**Main declarations**

- `Group.IsMonotile`, `Group.isMonotile_def`, `Group.isMonotile_iff`, `Group.IsMonotile.nonempty`, `Group.isMonotile_singleton`, `Group.isMonotile_univ`, `Group.IsMonotile.smul`, `Group.IsMonotile.op_smul`, `Group.IsMonotile.map`, `Group.isMonotile_of_bijective_quotient_mk`: right-translate monotiles, permanence under translations and isomorphisms, and monotileability of complete finite subgroup transversals.
- `Group.IsMonotileable`, `Group.isMonotileable_def`, `Group.isMonotileable_iff`, `Group.IsMonotileable.congr`, `Group.isMonotileable_congr`, `Group.isMonotileable_of_finite`, `Group.hasFoelnerSets_of_isMonotileable`, `Group.amenable_of_isMonotileable`: monotileable groups and the implications `IsMonotileable G → TauCeti.HasFoelnerSets G` and `IsMonotileable G → TauCeti.Amenable G`.
- `Group.exists_normal_finiteIndex_transversal_foelner`, `Group.exists_normal_finiteIndex_transversal_foelner_of_amenable`: Weiss's finite-quotient Følner transversal theorem refining any finite-index normal subgroup `M ◁ Γ`.
- `Group.exists_proper_normal_finiteIndex_transversal_foelner_of_infinite`, `Group.exists_proper_normal_finiteIndex_transversal_foelner_of_infinite_amenable`, `Group.exists_normal_finiteIndex_index_ge_transversal_foelner_of_infinite`: strict normal refinement `N < M` and arbitrarily large index `K ≤ N.index` when `[Infinite Γ]`.
- `Group.isMonotileable_of_resFinite_hasFoelnerSets`, `Group.isMonotileable_of_resFinite_amenable`: Weiss's monotileability theorem for residually finite amenable groups.
- `Group.isMonotileable_multiplicative_int`, `Group.not_isMonotileable_freeGroup`, `Group.not_isMonotileable_freeGroup_two`, `Group.exists_nontrivial_isMonotileable`, `Group.exists_nontrivial_not_isMonotileable`: `[Nontrivial]` positive and negative witnesses on `Multiplicative ℤ` and `FreeGroup (Fin 2)`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Weiss 2001](https://doi.org/10.1090/trans2/202/18), *Monotileable amenable groups*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Downarowicz, Huczek & Zhang 2019](https://doi.org/10.1515/crelle-2016-0025), *Tilings of amenable groups*


### Amenability of Open Subgroups of Topological Groups

`PaperLib.GroupTheory.Amenable.OpenSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/OpenSubgroup.lean) · 8 public theorems · 2 definitions · 190 lines

Every open subgroup `H : OpenSubgroup G` of an amenable topological group `G` (`TauCeti.Amenable G`) is itself amenable (`PaperLib.OpenSubgroup.amenable`), without assuming discreteness, local compactness, or `σ`-compactness of `G`.

**Main definitions**

- `PaperLib.OpenSubgroup.pullbackRightCosetUCB`: unital `ℝ`-algebra homomorphism `TauCeti.UCB H →ₐ[ℝ] TauCeti.UCB G` induced by a continuous left-`H`-equivariant map `w : G → H`.
- `PaperLib.OpenSubgroup.meanPullbackRightCoset`: restriction of a mean on `G` to `H` along `w`.

**Main results**

- `PaperLib.OpenSubgroup.compContinuous_rightCoset_mem_ucb`: pulling back `f ∈ TauCeti.ucb H` along a continuous left-`H`-equivariant map `w : G → H` lands in `TauCeti.ucb G`.
- `PaperLib.OpenSubgroup.monotone_pullbackRightCosetUCB`: order preservation of `pullbackRightCosetUCB`.
- `PaperLib.OpenSubgroup.pullbackRightCosetUCB_leftTranslation`: equivariance of `pullbackRightCosetUCB` under left translation by `h : H`.
- `PaperLib.OpenSubgroup.isLeftInvariant_meanPullbackRightCoset`: pullback of a left-invariant mean along `w` is left-invariant.
- `PaperLib.OpenSubgroup.amenable`: every `H : OpenSubgroup G` of an amenable topological group `G` is amenable.
- `PaperLib.Subgroup.amenable_of_isOpen`: every open `H : Subgroup G` of an amenable topological group `G` is amenable.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Finite-Oscillation Criterion and Pestov's Extreme Amenability Theorem

`PaperLib.GroupTheory.Amenable.PestovOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/PestovOrder.lean) · 19 public theorems · 2 definitions · 484 lines

This module establishes the finite-oscillation criterion for extreme amenability of arbitrary topological groups and proves Pestov's 1998 theorem that every topological group whose topology is induced by a strongly transitive order-preserving action on a linearly ordered set (with the discrete topology) is extremely amenable. As immediate corollaries, we obtain extreme amenability (and hence amenability) for `OrderIso.permSubgroup DyadicRational`, `OrderIso.permSubgroup UnitDyadicRational`, Thompson's group $F$ in the pointwise convergence topologies on $\mathbb{Z}[1/2]$ and $D = (0, 1) \cap \mathbb{Z}[1/2]$, and the countable dense subgroup `dyadicDenseFreeSubgroup.map OrderIso.toPermHom` of $\mathrm{Aut}(\mathbb{Z}[1/2], \le)$, witnessing a strict separation between pointwise extreme amenability and discrete amenability on a countable group.

**Main declarations**

- `TauCeti.isExtremelyAmenable_iff_forall_finset_exists_oscillation`: finite-oscillation characterization of `TauCeti.IsExtremelyAmenable`.
- `MulAction.PreservesLinearOrder`, `MulAction.preservesLinearOrder_def`, `MulAction.preservesLinearOrder_iff`, `MulAction.PreservesLinearOrder.toOrderIso`, `MulAction.PreservesLinearOrder.eq_of_smul_finset_eq`, `MulAction.PreservesLinearOrder.smul_eq_self_of_finite`, `MulAction.PreservesLinearOrder.of_le_orderIso_permSubgroup`, `MulAction.not_preservesLinearOrder_perm_int`: order-preserving group actions, finite-set uniqueness, finite rigidity, and a negative witness on `Equiv.Perm ℤ`.
- `TauCeti.isExtremelyAmenable_of_orderPreserving_isStronglyTransitive`: Pestov's extreme amenability theorem for strongly transitive order-preserving actions (both finite and infinite carriers).
- `Subgroup.isExtremelyAmenable_of_le_orderIso_permSubgroup`, `TauCeti.isExtremelyAmenable_map_toPermHom_of_isStronglyTransitive`: specialization to subgroups of `OrderIso.permSubgroup X` with the pointwise convergence topology.
- `TauCeti.isExtremelyAmenable_orderIso_permSubgroup_dyadic`, `TauCeti.isExtremelyAmenable_orderIso_permSubgroup_unitDyadic`, `TauCeti.isExtremelyAmenable_thompsonGroupFReal_dyadic`, `TauCeti.isExtremelyAmenable_thompsonGroupFUnit_unitDyadic`, `TauCeti.isExtremelyAmenable_dyadicDenseFreeSubgroup_pointwise`, `TauCeti.exists_countable_subgroup_perm_extremelyAmenable_and_not_discrete_amenable`: applications to dyadic order automorphisms, Thompson's group $F$, and countable strict separation between pointwise extreme amenability and discrete amenability.

**Sources**: [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*


### Null Functions, Discrete Wiener Lemma, and Positive-Definite Decomposition

`PaperLib.GroupTheory.Amenable.PositiveDefiniteDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/PositiveDefiniteDecomp.lean) · 67 public theorems · 6 definitions · 1,451 lines

On a topological group `G`, a function `f : TauCeti.ComplexUCB G` is **mean-null** (`TopologicalGroup.IsMeanNull f`) if every left-invariant mean on `G` annihilates its pointwise modulus `TauCeti.ComplexUCB.normUCB f`. By the Cauchy–Schwarz inequality `(μ h) ^ 2 ≤ μ (h ^ 2)`, mean-nullness is equivalent to `μ (normUCB f ^ 2) = 0` for every left-invariant mean `μ`, forms a translation-invariant (and, on discrete abelian groups, inversion-invariant) ideal inside `ComplexUCB G`, and annihilates complex mean convolution from either side.

**Main definitions**

- `TauCeti.ComplexUCB.normUCB`: pointwise modulus `x ↦ ‖f x‖` in `TauCeti.UCB G`.
- `TauCeti.ComplexUCB.ofBounded`: constructor for bounded complex functions on discrete groups.
- `TauCeti.UCB.indicator`, `TauCeti.UCB.addIndicator`: indicator functions of subsets of discrete multiplicative and additive groups.
- `TopologicalGroup.IsMeanNull`: the predicate that every left-invariant mean annihilates `ComplexUCB.normUCB f`.
- `TopologicalGroup.pontryaginTransformUCB`: Fourier–Stieltjes transform of a finite Borel measure on `PontryaginDual (Multiplicative G)` viewed in `ComplexUCB (Multiplicative G)`.

**Main results**

- `TauCeti.Mean.sq_apply_le_apply_sq`, `TauCeti.Mean.norm_toComplexMean_le_apply_normUCB`: Cauchy–Schwarz inequality and complex triangle inequality for means.
- `TopologicalGroup.IsMeanNull.of_sq_zero`, `TopologicalGroup.isMeanNull_iff_forall_sq_eq_zero`, `TopologicalGroup.IsMeanNull.apply_toComplexMean_eq_zero`, `TopologicalGroup.IsMeanNull.meanConv_eq_zero`, `TopologicalGroup.isMeanNull_indicator_singleton_of_infinite`: ideal, `L²`, singleton, and mean-convolution annihilation properties of mean-null functions.
- `TopologicalGroup.apply_normUCB_pontryaginTransformUCB_sq_eq_zero_of_nullSingletonClass`, `TopologicalGroup.isMeanNull_pontryaginMeasureTransform_of_nullSingletonClass`: Discrete Wiener's Lemma on arbitrary discrete abelian groups.
- `TopologicalGroup.exists_bohrContinuous_add_isMeanNull_of_isPositiveDefiniteSub`: Bochner–Wiener Decomposition into a Bohr-continuous part with nonnegative summable Haar Fourier spectrum and a mean-null remainder.
- `TopologicalGroup.isPositiveDefiniteSub_meanCorr_self`, `TopologicalGroup.isPositiveDefiniteSub_meanConv_invComp`, `TopologicalGroup.isPositiveDefiniteSub_meanConv_indicator_neg`: positive definiteness of mean autocorrelations and indicator convolutions.
- `TopologicalGroup.isMeanNull_addIndicator_singleton_zero_int`, `TopologicalGroup.not_isMeanNull_one_int`, `TopologicalGroup.isPositiveDefiniteSub_one_and_bohrDecomp_int`, `TopologicalGroup.isPositiveDefiniteSub_diracZero_and_nullDecomp_int`, `TopologicalGroup.not_isMeanNull_pontryaginTransformUCB_dirac_int`: concrete `[Nontrivial]` witnesses and sharpness examples on `ℤ`.

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*


### Strongly Amenable Groups, Minimal Proximal Flows, and Completely Syndetic Return Times

`PaperLib.GroupTheory.Amenable.StronglyAmenable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/StronglyAmenable.lean) · 18 public theorems · 5 definitions · 1,043 lines

This module develops the theory of strongly amenable discrete groups (`PaperLib.Group.IsStronglyAmenable`) under standard Lean axioms:

1. **Definition and characterizations**: a discrete group $G : \mathrm{Type}\ u$ is *strongly amenable* if every nonempty compact Hausdorff uniform space $X : \mathrm{Type}\ u$ carrying a pointwise continuous proximal $G$-action has a $G$-fixed point. Via Birkhoff's minimal-set theorem and Stone–Čech quotient reduction, this is equivalent both to every nonempty minimal proximal compact Hausdorff flow of $G$ (in any universe $\mathrm{Type}\ v$) being a subsingleton, and to the fixed-point property for topological proximality on arbitrary compact Hausdorff $G$-spaces.
2. **Algebraic permanence**: finite groups, abelian groups, nilpotent groups, and virtually nilpotent groups are strongly amenable; strong amenability is preserved under surjective homomorphisms, quotients, and group isomorphisms.
3. **Return times and Stone–Čech dichotomy**: in any minimal proximal compact Hausdorff $G$-flow $(X, G)$, return-time sets `MulAction.returnTimes G x₀ U` into nonempty open sets `U` are completely syndetic (`Set.IsCompleteSyndeticSet`). Consequently, every non-strongly-amenable group admits a countably infinite sequence of pairwise disjoint completely syndetic subsets and infinitely many minimal closed right ideals in `StoneCech G`.
4. **Separation witnesses**: `FreeGroup (Fin 2)` is shown not to be strongly amenable via its proximal fixed-point-free Möbius action on `OnePoint ℝ`.

**Main definitions**

- `PaperLib.Group.IsStronglyAmenable`, `PaperLib.Group.isStronglyAmenable_def`, `PaperLib.Group.isStronglyAmenable_iff`, `PaperLib.Group.isStronglyAmenable_iff_forall_isMinimal_isProximal`, `PaperLib.Group.isStronglyAmenable_iff_forall_compact_t2_proximal`, `PaperLib.Group.IsStronglyAmenable.subsingleton_of_isMinimal_isProximal`, `PaperLib.Group.IsStronglyAmenable.exists_fixedPoint_of_isProximal`.

**Main results**

- `PaperLib.Group.IsStronglyAmenable.of_commGroup`, `PaperLib.Group.IsStronglyAmenable.of_finite`, `PaperLib.Group.IsStronglyAmenable.of_surjective`, `PaperLib.Group.IsStronglyAmenable.quotient`, `PaperLib.Group.isStronglyAmenable_congr`, `PaperLib.Group.IsStronglyAmenable.of_isNilpotent`, `PaperLib.Group.IsStronglyAmenable.of_isVirtuallyNilpotent`.
- `PaperLib.MulAction.exists_ellisSemigroup_eq_of_isProximalAction`, `PaperLib.MulAction.isCompleteSyndeticSet_returnTimes_of_isMinimal_isProximal`, `PaperLib.Group.exists_disjoint_completeSyndeticSet_of_not_isStronglyAmenable`, `PaperLib.Group.exists_infinite_isMinimalClosedRightIdeal_of_not_isStronglyAmenable`.
- `PaperLib.Group.not_isStronglyAmenable_freeGroup_fin_two`.

**Sources**: [Glasner 1976](https://doi.org/10.1007/bfb0080139), *Proximal Flows*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*


### Subgroup Mean Extensions, Density Scaling Laws, and Mean–Compact Convolution

`PaperLib.GroupTheory.Amenable.SubgroupDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/SubgroupDensity.lean) · 26 public theorems · 8 definitions · 972 lines

Invariant mean pullbacks along surjections, unique extremality-preserving finite-index subgroup mean extensions, the finite-index subgroup Radon–Nikodym scaling law (with Bohr compactification specialization), the mean-to-compact convolution bridge in both operand orders, and concrete `[Nontrivial]` witnesses and sharpness counterexamples (demonstrating necessity of `Mean.invConj` in the left-compact bridge and of the index ratio `[K : K_H] / [G : H]` in subgroup density extension). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TauCeti.UCB.restrictAddSubgroup`: restriction of `UCB (Multiplicative G)` to a subgroup `H : AddSubgroup G`.
- `TopologicalAddGroup.extendSubgroupMean`: canonical extension of a left-invariant mean on a finite-index subgroup `H ≤ G` to `Multiplicative G`.
- `TopologicalAddGroup.closureImageAddSubgroup`, `TopologicalAddGroup.restrictClosureImageHom`: closure `K_H = \overline{τ(H)}` in `K` and dense-range restriction `H →ₜ+ K_H`.

**Main results**

- `TopologicalAddGroup.exists_pushforwardAddMean_eq`: existence of invariant mean pullbacks along surjective group homomorphisms.
- `TopologicalAddGroup.isLeftInvariant_extendSubgroupMean`, `TopologicalAddGroup.extendSubgroupMean_apply_of_vanish_compl`, `TopologicalAddGroup.eq_extendSubgroupMean_of_vanish_compl`, `TopologicalAddGroup.existsUnique_extendSubgroupMean`, `TopologicalAddGroup.isExtremalLeftInvariant_extendSubgroupMean`: uniqueness and extremality preservation for finite-index subgroup mean extensions.
- `TopologicalAddGroup.denseRange_restrictClosureImageHom`, `TopologicalAddGroup.finiteIndex_closureImageAddSubgroup`, `TopologicalAddGroup.index_closureImageAddSubgroup_le`, `TopologicalAddGroup.index_closureImageAddSubgroup_bohr`, `TopologicalAddGroup.integral_indicator_closedAddSubgroup_addHaarProb`, `TopologicalAddGroup.setRnDensity_extendSubgroupMean_ae_eq`, `TopologicalAddGroup.setRnDensity_extendSubgroupMean_ae_eq_of_index_eq`, `TopologicalAddGroup.setRnDensity_extendSubgroupMean_ae_eq_bohr`: finite-index subgroup Radon–Nikodym density scaling laws and Bohr specialization.
- `TopologicalAddGroup.meanConv_compAddDenseHom_ofAddUnit_eq`, `TopologicalAddGroup.meanConv_ofAddUnit_compAddDenseHom_eq`, `TopologicalAddGroup.meanConv_compAddDenseHom_indicator_eq`, `TopologicalAddGroup.meanConv_indicator_compAddDenseHom_eq`: mean-to-compact convolution bridge in both operand orders.
- `TopologicalAddGroup.setRnDensity_singleton_one_zmodTwo`, `TopologicalAddGroup.exists_meanConv_compAddDenseHom_ne_haarRealConv_without_invConj`, `TopologicalAddGroup.exists_setRnDensity_extendSubgroupMean_ne_unscaled`: concrete evaluation on `ZMod 2` and sharpness counterexamples.

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1987, *Real and Complex Analysis*


### Left Tiles, Two-Element Orbit Partitions, and Chou's Property (P)

`PaperLib.GroupTheory.Amenable.Tiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/Tiling.lean) · 32 public theorems · 3 definitions · 891 lines

This module develops **left tiles** (`Group.IsLeftTile`) and **Chou's tiling property / Property (P)** (`Group.HasTilingProperty`), which asks that every finite subset of a group `G` be contained in a finite left tile of `G`. Unlike Weiss's Følner monotileability (`Group.IsMonotileable`, which requires Følner invariance and therefore fails for non-amenable groups such as `FreeGroup (Fin 2)`), Chou's Property (P) holds for all residually finite groups and all abelian and solvable groups, and is closed under extensions (further permanence for free groups, free products, directed unions, and ascending HNN extensions lives in `PaperLib.GroupTheory.Amenable.FreeTiling`).

**Main declarations**

- Left tiles & Property (P): `Group.IsLeftTile`, `Group.isLeftTile_def`, `Group.isLeftTile_iff`, `Group.IsLeftTile.nonempty`, `Group.isLeftTile_singleton`, `Group.isLeftTile_univ`, `Group.IsLeftTile.smul`, `Group.IsLeftTile.op_smul`, `Group.IsLeftTile.map`, `Group.isLeftTile_coe_iff_isMonotile_inv`, `Group.isLeftTile_of_subgroup`, `Group.isLeftTile_of_bijective_quotient_mk`, `Group.HasTilingProperty`, `Group.hasTilingProperty_def`, `Group.hasTilingProperty_iff`, `Group.hasTilingProperty_iff_isMonotile`, `Group.HasTilingProperty.congr`, `Group.hasTilingProperty_congr`.
- Orbit tiling & counterexample: `MulAction.exists_disjoint_pair_partition_of_zpow_free`, `Group.exists_disjoint_pair_partition_of_mul_subset`, `Group.not_exists_pair_partition_zmod_three`.
- Permanence: `Group.hasTilingProperty_of_finite`, `Group.hasTilingProperty_of_residuallyFinite`, `Group.hasTilingProperty_of_forall_finset_exists_subgroup`, `Group.hasTilingProperty_of_isCyclic`, `Group.hasTilingProperty_of_commGroup`, `Group.hasTilingProperty_of_normal_quotient`, `Group.hasTilingProperty_of_shortExact`, `Group.hasTilingProperty_prod`, `Group.hasTilingProperty_of_isSolvable`.
- Witnesses: `Group.hasTilingProperty_multiplicative_int`, `Group.not_isLeftTile_empty`, `Group.not_isLeftTile_of_card_two_zmod_three`, `Group.not_isLeftTile_fin_two_zmod_three`.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Chou 1980](https://doi.org/10.1215/ijm/1256047608), *Elementary amenable groups*; [Weiss 2001](https://doi.org/10.1090/trans2/202/18), *Monotileable amenable groups*


### Translation-Like Actions of Non-Abelian Free Groups and Whyte's Criterion

`PaperLib.GroupTheory.Amenable.TranslationLike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/TranslationLike.lean) · 15 public theorems · 2 definitions · 584 lines

This module develops translation-like actions of groups on metric spaces (`Group.IsTranslationLikeAction` and `Group.HasTranslationLikeAction`) and proves Whyte's geometric criterion characterizing non-amenable finitely generated groups via translation-like actions of the rank-two free group $F_2 = \mathrm{FreeGroup}(\mathrm{Fin}\,2)$ under standard Lean axioms:

1. **Definitions and API**: a group action of $\Gamma$ on a metric space $X$ is *translation-like* (`Group.IsTranslationLikeAction`) if it is free ($\gamma \cdot x = x \implies \gamma = 1$) and every group element has uniformly bounded displacement ($\exists C \in \mathbb{R},\; \forall x \in X,\; d(x, \gamma \cdot x) \le C$).
2. **Self-actions and rank-two free group base case**: every group $G$ with generating set $A \subseteq G$ acts translation-like on `(Group.WithWordDist A)` via right multiplication $\gamma \cdot x = x \gamma^{-1}$ (`Group.hasTranslationLikeAction_self`), yielding the base case `Group.hasTranslationLikeAction_freeGroup_fin2_self` on `FreeGroup (Fin 2)`.
3. **Whyte's converse and $\mathbb{Z}$-sharpness**: any finitely generated group admitting a translation-like action of `FreeGroup (Fin 2)` on its word-metric space cannot admit Følner sets (`Group.not_hasFoelnerSets_of_hasTranslationLikeAction_freeGroup`) and is non-amenable in the discrete topology (`Group.not_amenable_of_hasTranslationLikeAction_freeGroup`). Consequently, `Multiplicative ℤ` admits no translation-like action of `FreeGroup (Fin 2)` (`Group.not_hasTranslationLikeAction_freeGroup_multiplicative_int`).
4. **Right-Følner doubling lemma**: every group without Følner sets (or non-amenable topological group) admits a finite subset $T_0$ doubling every nonempty finite subset on the right, $2 \lvert F \rvert < \lvert F \cdot T_0 \rvert$ (`Group.exists_finset_two_mul_lt_card_mul_of_not_hasFoelnerSets`, `Group.exists_finset_two_mul_lt_card_mul_of_not_amenable`).
5. **Whyte's theorem and criterion**: the forward direction of Whyte's theorem (`Group.whyte_not_hasFoelnerSets_hasTranslationLike_freeGroup`, following K. Whyte, *Amenability, bi-Lipschitz equivalence, and the von Neumann conjecture*, Duke Math. J. 99(1), 1999, 93–112, Theorem 6.1, and T. Ceccherini-Silberstein and M. Coornaert, *Cellular Automata and Groups*, 2010, Theorem 4.9.2), proved unconditionally via iterated right-Følner expansion, Hall's marriage theorem, Cantor–Schröder–Bernstein, and `PaperLib.Group.exists_free_bounded_freeGroup_action_of_equiv_fin3`, together with the resulting characterizations `Group.not_hasFoelnerSets_iff_hasTranslationLike_freeGroup` and `Group.not_amenable_iff_hasTranslationLike_freeGroup`.

**Main declarations**

- `Group.IsTranslationLikeAction`, `Group.isTranslationLikeAction_def`, `Group.isTranslationLikeAction_iff`.
- `Group.HasTranslationLikeAction`, `Group.hasTranslationLikeAction_def`, `Group.hasTranslationLikeAction_iff`.
- `Group.hasTranslationLikeAction_self`, `Group.hasTranslationLikeAction_freeGroup_fin2_self`.
- `Group.not_hasFoelnerSets_of_hasTranslationLikeAction_freeGroup`, `Group.not_amenable_of_hasTranslationLikeAction_freeGroup`, `Group.closure_singleton_multiplicative_int`, `Group.not_hasTranslationLikeAction_freeGroup_multiplicative_int`.
- `Group.exists_finset_two_mul_lt_card_mul_of_not_hasFoelnerSets`, `Group.exists_finset_two_mul_lt_card_mul_of_not_amenable`.
- `Group.whyte_not_hasFoelnerSets_hasTranslationLike_freeGroup`, `Group.not_hasFoelnerSets_iff_hasTranslationLike_freeGroup`, `Group.not_amenable_iff_hasTranslationLike_freeGroup`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Whyte 1999](https://doi.org/10.1215/s0012-7094-99-09904-0), *Amenability, bilipschitz equivalence, and the von Neumann conjecture*; [Seward 2014](https://doi.org/10.2140/gt.2014.18.179), *Burnside's Problem, spanning trees and tilings*


### Complex RUCB $C^*$-Algebra, UEB Topology, Samuel Compactification, and Topological Day Theorem

`PaperLib.GroupTheory.Amenable.UEB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/UEB.lean) · 122 public theorems · 20 definitions · 1,451 lines

Flags: 1 formalization caveat

Functional-analytic and dynamical foundations on `TauCeti.ComplexUCB G` and `TauCeti.ComplexMean G` for general topological groups `G`, following Pachl and Schneider–Thom: commutative unital $C^*$-algebra `ComplexUCB G`, right-uniformly equicontinuous bounded sets (`ComplexUCB.IsRUEB`), locally convex UEB topology (`ComplexUCB.uebTopology`), weak-$*$ compact state space `ComplexMean G` and Samuel compactification `WeakDual.characterSpace ℂ (ComplexUCB G)`, extreme amenability (`TauCeti.IsExtremelyAmenable`), and Schneider–Thom's Topological Day Theorem.

**Main declarations**

- `TauCeti.isClosed_complexUCB`, `TauCeti.star_mem_complexUCB`, `TauCeti.ComplexUCB.instCommCStarAlgebra`, `TauCeti.ComplexUCB.rightTranslation`, `TauCeti.ComplexUCB.continuous_leftTranslation_apply`, `TauCeti.ComplexUCB.IsRUEB`, `TauCeti.ComplexUCB.pointwiseClosure`, `TauCeti.ComplexUCB.IsRUEB.subset`, `TauCeti.ComplexUCB.IsRUEB.union`, `TauCeti.ComplexUCB.IsRUEB.smul`, `TauCeti.ComplexUCB.IsRUEB.add`, `TauCeti.ComplexUCB.IsRUEB.convexHull`, `TauCeti.ComplexUCB.IsRUEB.closure_pointwise`, `TauCeti.ComplexUCB.IsRUEB.leftTranslation`, `TauCeti.ComplexUCB.IsRUEB.rightTranslation`
- `TauCeti.ComplexUCB.uebSeminorm`, `TauCeti.ComplexUCB.uebTopology`, `TauCeti.ComplexUCB.withSeminorms_uebTopology`, `TauCeti.ComplexUCB.locallyConvexSpace_uebTopology`, `TauCeti.ComplexUCB.normTopology_le_uebTopology`, `TauCeti.ComplexUCB.uebTopology_le_weakStar`
- `TauCeti.ComplexMean.toStrongDual`, `TauCeti.ComplexMean.toWeakDual`, `TauCeti.ComplexMean.instTopologicalSpace`, `TauCeti.Mean.complexMeanHomeomorph`, `TauCeti.ComplexMean.dirac`, `TauCeti.ComplexMean.smul`, `TauCeti.ComplexMean.isLeftInvariant_iff_forall_smul_eq`, `TauCeti.ComplexMean.subset_closure_convexHull_range_dirac`, `TauCeti.ComplexMean.closure_convexHull_range_dirac_eq`
- `TauCeti.ComplexUCB.diracCharacter`, `TauCeti.ComplexUCB.denseRange_diracCharacter`, `TauCeti.ComplexUCB.characterToComplexMean`, `TauCeti.ComplexUCB.isClosedEmbedding_characterToComplexMean`, `TauCeti.IsExtremelyAmenable`, `TauCeti.IsExtremelyAmenable.amenable`, `TauCeti.IsExtremelyAmenable.of_denseRange`, `TauCeti.Amenable.exists_finset_weights_dirac_uebSeminorm_lt`, `TauCeti.Amenable.exists_finset_weights_dirac_pos_on_uebSeminorm_lt`, `TauCeti.amenable_iff_forall_rueb_exists_uebSeminorm_lt`, `TauCeti.amenable_iff_forall_rueb_exists_convexHull_dirac`, `TauCeti.ComplexMean.tendsto_uebSeminorm_smul_sub_iff_of_dense`

**Sources**: [Pachl 2013](https://doi.org/10.1007/978-1-4614-5058-0), *Uniform Spaces and Measures*; [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; Rudin 1991, *Functional analysis*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Day 1961](https://doi.org/10.1215/ijm/1255631582), *Fixed-point theorems for compact convex sets*


### Uniformly Amenable and Uniformly Inner-Amenable Groups

`PaperLib.GroupTheory.Amenable.UniformInnerAmenable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/UniformInnerAmenable.lean) · 57 public theorems · 10 definitions · 1,207 lines

This module develops uniform amenability (`Group.IsUniformlyAmenable`), uniform inner amenability (`Group.IsUniformlyInnerAmenable`), and uniform diffuse inner amenability (`Group.IsUniformlyDiffuseInnerAmenable`) in the first-order language of groups `Language.group`, following Isaac Goldbring (*A non-uniformly inner amenable group*) and Kerr–Tucker-Drob's conjugation Følner characterization. All results are proved under standard Lean axioms.

**Main definitions**

- `Group.IsUniformlyAmenable`: uniform `(S, 1/n)`-Følner sets with cardinality bounded by `f n`.
- `Group.IsUniformlyInnerAmenable`: uniform `(S, 1/n)`-c-Følner sets in `G \ {1}` with cardinality bounded by `f n`.
- `Group.IsUniformlyDiffuseInnerAmenable`: uniform `(S, 1/n)`-c-Følner sets in `G \ {1}` with cardinality in `[n, f n]`.
- `Group.cFolnerMatrix`, `Group.cFolnerFormula`, `Group.uniformCFolnerSentence`: quantifier-free matrix, existential formula, and first-order sentence encoding finite c-Følner sets in `Language.group`.

**Main results**

- `Group.isUniformlyAmenable_iff`, `Group.isUniformlyInnerAmenable_iff`, `Group.isUniformlyDiffuseInnerAmenable_iff`, `Group.IsCFolnerSet.mono`, `Group.IsCFolnerSet.erase_one`: characterizations, monotonicity, and identity removal.
- `Group.IsUniformlyAmenable.hasFoelnerSets`, `Group.IsUniformlyInnerAmenable.isInnerAmenable`, `Group.IsUniformlyDiffuseInnerAmenable.isUniformlyInnerAmenable`, `Group.IsUniformlyDiffuseInnerAmenable.isDiffuseInnerAmenable`, `MulEquiv.isUniformlyAmenable_iff`, `MulEquiv.isUniformlyInnerAmenable_iff`, `MulEquiv.isUniformlyDiffuseInnerAmenable_iff`, `Group.IsUniformlyInnerAmenable.prod_of_left`, `Group.IsUniformlyInnerAmenable.prod_of_right`: implications, isomorphism invariance, and direct products.
- `Group.exists_cFolner_of_realize_cFolnerFormula`, `Group.realize_cFolnerFormula_div_iff`, `Group.realize_uniformCFolnerSentence_iff`: semantic equivalence of the first-order c-Følner encoding.
- `Subgroup.IsExistentiallyClosed.isInnerAmenable`, `Subgroup.IsExistentiallyClosed.isDiffuseInnerAmenable`, `Group.IsInnerAmenable.of_elementaryEmbedding`, `Group.IsDiffuseInnerAmenable.of_elementaryEmbedding`: descent along existentially closed subgroups and elementary embeddings.
- `Group.tfae_isUniformlyInnerAmenable`, `Group.tfae_isUniformlyDiffuseInnerAmenable`, `Group.IsUniformlyInnerAmenable.of_elementarilyEquivalent`, `FirstOrder.Language.ElementarilyEquivalent.isUniformlyInnerAmenable_iff`, `Group.IsUniformlyDiffuseInnerAmenable.of_elementarilyEquivalent`, `FirstOrder.Language.ElementarilyEquivalent.isUniformlyDiffuseInnerAmenable_iff`, `Group.isInnerAmenable_of_elementarilyEquivalent_of_ultrapower`, `Group.isDiffuseInnerAmenable_of_elementarilyEquivalent_of_ultrapower`: model-theoretic `TFAE` characterizations and elementary-equivalence invariance.
- `Group.IsICC.of_elementarilyEquivalent`, `Group.IsICC.tfae_isUniformlyDiffuseInnerAmenable_isInnerAmenable`: elementary-equivalence invariance of ICC and the ICC specialization.
- Separation and non-vacuity witnesses on `Multiplicative ℤ`, `FreeGroup (Fin 2)`, `Multiplicative (ZMod 2)`, and `FreeGroup (Fin 2) × Multiplicative (ZMod 2)`.

**Sources**: [Paterson 1988](https://doi.org/10.1090/surv/029), *Amenability*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Effros 1975](https://doi.org/10.1090/s0002-9939-1975-0355626-6), *Property Γ and inner amenability*; [Vaes 2012](https://doi.org/10.1007/s11511-012-0079-1), *An inner amenable group whose von Neumann algebra does not have property Gamma*; [Haagerup & Olesen 2017](https://doi.org/10.1016/j.jfa.2017.02.003), *Non-inner amenability of the Thompson groups T and V*


### Amenability, Følner Sets, and Elementary Amenability of Restricted Wreath Products

`PaperLib.GroupTheory.Amenable.WreathProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Amenable/WreathProduct.lean) · 29 public theorems · 3 definitions · 565 lines

This module develops amenability (`TauCeti.Amenable`), counting-measure Følner sets (`TauCeti.HasFoelnerSets`), and Day's elementary amenability (`Group.IsElementaryAmenable`) for restricted direct products (`RestrictedBase A I`), permutational restricted wreath products (`RestrictedWreathProduct A Γ I`), and standard restricted wreath products (`StandardRestrictedWreathProduct A Γ`).

**Main declarations**

- `TauCeti.Amenable.restrictedBase`, `TauCeti.HasFoelnerSets.restrictedBase`, `Group.IsElementaryAmenable.ulift`, `Group.IsElementaryAmenable.restrictedBase`.
- `TauCeti.Amenable.restrictedWreathProduct`, `TauCeti.Amenable.standardRestrictedWreathProduct`, `TauCeti.HasFoelnerSets.restrictedWreathProduct`, `TauCeti.HasFoelnerSets.standardRestrictedWreathProduct`, `TauCeti.hasFoelnerSets_restrictedWreathProduct_iff`, `TauCeti.hasFoelnerSets_standardRestrictedWreathProduct_iff`, `TauCeti.hasFoelnerSets_restrictedWreathProduct_iff_of_isEmpty`, `TauCeti.amenable_restrictedWreathProduct_iff`, `TauCeti.amenable_standardRestrictedWreathProduct_iff`.
- `Group.IsElementaryAmenable.restrictedWreathProduct`, `Group.IsElementaryAmenable.standardRestrictedWreathProduct`, `Group.isElementaryAmenable_restrictedWreathProduct_iff`, `Group.isElementaryAmenable_standardRestrictedWreathProduct_iff`.
- `Group.IsElementaryAmenable.standardRestrictedWreathProduct_fin_int`, `TauCeti.HasFoelnerSets.standardRestrictedWreathProduct_fin_int`, `TauCeti.Amenable.standardRestrictedWreathProduct_fin_int`.
- `StandardRestrictedWreathProduct.lamplighter_infinite`, `StandardRestrictedWreathProduct.lamplighter_isElementaryAmenable`, `StandardRestrictedWreathProduct.lamplighter_hasFoelnerSets`, `StandardRestrictedWreathProduct.lamplighter_amenable`, `StandardRestrictedWreathProduct.lamplighter_nontrivial_witness`, `StandardRestrictedWreathProduct.not_hasFoelnerSets_int_freeGroup_two`, `StandardRestrictedWreathProduct.not_isElementaryAmenable_int_freeGroup_two`, `StandardRestrictedWreathProduct.not_amenable_int_freeGroup_two`, `StandardRestrictedWreathProduct.int_freeGroup_two_nontrivial_witness`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Day 1957](https://doi.org/10.1215/ijm/1255380675), *Amenable semigroups*; [Chou 1980](https://doi.org/10.1215/ijm/1256047608), *Elementary amenable groups*


