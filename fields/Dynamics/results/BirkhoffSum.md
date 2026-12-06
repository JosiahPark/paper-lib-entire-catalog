# Birkhoff Sum

Area `PaperLib.Dynamics.BirkhoffSum` of DeepMind's PaperLib: 5 modules, 181 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 40 | Algebraic, Order, and Asymptotic Properties of Birkhoff Sums and Averages |
| `Defs` | 15 | Multifractal Birkhoff Level Sets and Irregular Sets |
| `IrregularSet` | 32 | Birkhoff Irregular Sets, Divergence Criteria, and Product Systems |
| `LevelSet` | 31 | Invariance, Cohomology, and Structure of Multifractal Birkhoff Level Sets |
| `RepeatedAverage` | 63 | Repeated Time Averages and Uniformly Historic Behavior |

### Algebraic, Order, and Asymptotic Properties of Birkhoff Sums and Averages

`PaperLib.Dynamics.BirkhoffSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BirkhoffSum/Basic.lean) · 40 public theorems · 0 definitions · 467 lines

This module develops general algebraic, order-theoretic, and topological/normed-space properties of Birkhoff sums (`birkhoffSum`) and Birkhoff averages (`birkhoffAverage`) for discrete-time dynamical systems `T : X → X`:

- Sum recovery from Birkhoff averages (`smul_birkhoffAverage_eq_birkhoffSum`, `mul_birkhoffAverage_eq_birkhoffSum`), evaluation on constant potentials (`birkhoffSum_const`, `birkhoffAverage_const`), and scalar homogeneity (`birkhoffSum_smul`, `birkhoffAverage_smul`).
- Pullback invariance along semiconjugacies (`Function.Semiconj.birkhoffSum_comp`, `Function.Semiconj.birkhoffAverage_comp`), factor projections and additive potentials on product dynamical systems (`birkhoffSum_prod_fst`, `birkhoffSum_prod_snd`, `birkhoffSum_prod_add`, `birkhoffAverage_prod_fst`, `birkhoffAverage_prod_snd`, `birkhoffAverage_prod_add`), and telescoping coboundary identities (`birkhoffSum_sub_comp`, `birkhoffAverage_sub_comp`).
- Pointwise and finite-orbit monotonicity and upper and lower bounds (`birkhoffSum_mono_of_forall_le`, `birkhoffSum_mono`, `birkhoffSum_le_nsmul_of_forall_le`, `nsmul_le_birkhoffSum_of_forall_le`, `birkhoffAverage_mono_of_forall_le`, `birkhoffAverage_mono`, `birkhoffAverage_le_of_forall_le`, `le_birkhoffAverage_of_forall_le`).
- One-step shift recurrences (`birkhoffAverage_succ_nsmul`, `birkhoffAverage_succ_eq_smul_add`, `birkhoffAverage_apply_eq_of_ne_zero`), asymptotic shift equivalence along orbits in topological vector spaces (`tendsto_birkhoffAverage_apply_iff`, `tendsto_birkhoffAverage_iterate_iff`), asymptotic vanishing of bounded coboundaries (`tendsto_birkhoffAverage_coboundary_of_isBounded_range`, `tendsto_birkhoffAverage_coboundary_of_norm_le`), and periodic-orbit multi-period identities and convergence (`Function.IsPeriodicPt.birkhoffSum_mul`, `Function.IsPeriodicPt.birkhoffAverage_mul`, `Function.IsPeriodicPt.tendsto_birkhoffAverage`).

**Main declarations**

- `smul_birkhoffAverage_eq_birkhoffSum`, `birkhoffSum_const_apply`, `birkhoffAverage_const_apply`, `birkhoffSum_smul`, `birkhoffAverage_smul`: sum recovery, constant potentials, and scalar homogeneity.
- `Function.Semiconj.birkhoffSum_comp`, `Function.Semiconj.birkhoffAverage_comp`, `birkhoffSum_prod_add`, `birkhoffAverage_prod_add`, `birkhoffSum_sub_comp`, `birkhoffAverage_sub_comp`: semiconjugacy pullbacks, product systems, and telescoping coboundaries.
- `birkhoffSum_mono_of_forall_le`, `birkhoffSum_mono`, `birkhoffAverage_mono_of_forall_le`, `birkhoffAverage_mono`, `birkhoffAverage_le_of_forall_le`, `le_birkhoffAverage_of_forall_le`: order monotonicity and finite-orbit bounds.
- `tendsto_birkhoffAverage_apply_iff`, `tendsto_birkhoffAverage_iterate_iff`, `tendsto_birkhoffAverage_coboundary_of_isBounded_range`, `Function.IsPeriodicPt.tendsto_birkhoffAverage`: shift invariance of convergence, vanishing of bounded coboundaries, and convergence along periodic orbits.

**Literature-linked results**

- *theorem, close match* — Proves algebraic, order-theoretic, semiconjugacy pullback, and coboundary asymptotic properties of Birkhoff sums and averages. (40 declarations; Birkhoff 1931; Walters 1982; Krengel 1985)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*


### Multifractal Birkhoff Level Sets and Irregular Sets

`PaperLib.Dynamics.BirkhoffSum.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BirkhoffSum/Defs.lean) · 15 public theorems · 3 definitions · 198 lines

This module defines the multifractal Birkhoff level sets, simultaneous family Birkhoff level sets, and Birkhoff irregular sets of dynamical systems $T : X \to X$ for observables valued in any topological $\mathbb{R}$-module $E$, and establishes their set-theoretic partition and nontrivial separation properties:

- Single-observable level sets (`birkhoffLevelSet`), indexed family level sets (`birkhoffFamilyLevelSet`), and irregular sets (`birkhoffIrregularSet`) of points whose Birkhoff averages fail to converge to any limit in $E$.
- Representation of family level sets as indexed intersections (`birkhoffFamilyLevelSet_eq_iInter`, `birkhoffFamilyLevelSet_empty`) and the multifractal decomposition of the phase space $X$ into regular level sets and the irregular set (`birkhoffIrregularSet_eq_compl_iUnion`, `disjoint_birkhoffLevelSet_birkhoffIrregularSet`, `iUnion_birkhoffLevelSet_union_birkhoffIrregularSet`).
- Positive and negative separation witnesses on any nontrivial Hausdorff topological $\mathbb{R}$-module (`exists_mem_and_notMem_birkhoffLevelSet_id`, `exists_mem_and_notMem_birkhoffFamilyLevelSet_id`).

**Main declarations**

- `birkhoffLevelSet`: the level set $\{x \in X \mid \frac{1}{n} S_n \varphi(x) \to \alpha\}$ of an observable $\varphi : X \to E$.
- `birkhoffFamilyLevelSet`: the simultaneous level set $\{x \in X \mid \forall i,\, \frac{1}{n} S_n \varphi_i(x) \to \alpha_i\}$ of an indexed family of observables $\varphi : \iota \to X \to E$.
- `birkhoffIrregularSet`: the irregular set of points $x \in X$ at which the Birkhoff averages of $\varphi$ do not converge to any $\alpha \in E$.
- `birkhoffFamilyLevelSet_eq_iInter`: simultaneous family level sets as indexed intersections `⋂ i, birkhoffLevelSet T (φ i) (α i)`.
- `birkhoffIrregularSet_eq_compl_iUnion`: irregular sets as complements `(⋃ α, birkhoffLevelSet T φ α)ᶜ`.
- `iUnion_birkhoffLevelSet_union_birkhoffIrregularSet`: the union of all Birkhoff level sets and the irregular set exhausts `Set.univ`.
- `exists_mem_and_notMem_birkhoffLevelSet_id`, `exists_mem_and_notMem_birkhoffFamilyLevelSet_id`: nontrivial positive and negative membership witnesses in Hausdorff topological $\mathbb{R}$-modules.

**Literature-linked results**

- *theorem, close match* — Proves family intersection identities, phase-space multifractal partitions, and nontrivial separation of level and irregular sets. (15 declarations; Barreira & Schmeling 2000; Thompson 2012; Takens 2008)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Barreira & Pesin 2001](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Barreira & Schmeling 2000](https://doi.org/10.1007/bf02773211), *Sets of "Non-typical" points have full topological entropy and full Hausdorff dimension*; [Thompson 2012](https://doi.org/10.1090/s0002-9947-2012-05540-1), *Irregular sets, the β-transformation and the almost specification property*; [Takens 2008](https://doi.org/10.1088/0951-7715/21/3/t02), *Orbits with historic behaviour, or non-existence of averages*


### Birkhoff Irregular Sets, Divergence Criteria, and Product Systems

`PaperLib.Dynamics.BirkhoffSum.IrregularSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BirkhoffSum/IrregularSet.lean) · 32 public theorems · 2 definitions · 628 lines

This module develops the theory of Birkhoff irregular (historic) sets `birkhoffIrregularSet` for discrete-time dynamical systems $T : X \to X$ and observables valued in topological $\mathbb{R}$-modules and real normed spaces:

- Semiconjugacy pullbacks (`Function.Semiconj.birkhoffIrregularSet_comp`), strict $T$-invariance and forward-iterate invariance (`preimage_birkhoffIrregularSet`, `mem_birkhoffIrregularSet_apply_iff`, `mem_birkhoffIrregularSet_iterate_iff`, `mapsTo_birkhoffIrregularSet`), vanishing on constant observables (`birkhoffIrregularSet_const`), exclusion of fixed and periodic points (`Function.IsFixedPt.notMem_birkhoffIrregularSet`, `Function.IsPeriodicPt.notMem_birkhoffIrregularSet`, `disjoint_periodicPts_birkhoffIrregularSet`), and invariance under affine transformations and bounded dynamical coboundaries (`birkhoffIrregularSet_neg`, `birkhoffIrregularSet_smul`, `birkhoffIrregularSet_add_const`, `birkhoffIrregularSet_add_coboundary_of_isBounded_range`, `birkhoffIrregularSet_add_coboundary_of_norm_le`, `birkhoffIrregularSet_coboundary_of_isBounded_range`, `birkhoffIrregularSet_coboundary_of_norm_le`).
- Subsequence divergence criteria via distinct Hausdorff subsequence limits (`mem_birkhoffIrregularSet_of_subseq_tendsto_ne`), separated asymptotic upper and lower bounds on $\mathbb{R}$ (`mem_birkhoffIrregularSet_of_subseq_le_ge`), and alternating-target convergence in normed spaces (`not_exists_tendsto_birkhoffAverage_of_tendsto_alternating`, `mem_birkhoffIrregularSet_of_tendsto_alternating`).
- Coordinate pullbacks, additive product inclusions, empty-factor characterizations, and nonemptiness propagation on product dynamical systems (`birkhoffIrregularSet_prod_fst`, `birkhoffIrregularSet_prod_snd`, `birkhoffIrregularSet_prod_add_subset`, `prod_birkhoffIrregularSet_subset_prod_add`, `birkhoffIrregularSet_prod_subset_prod_add`, `birkhoffIrregularSet_prod_add_eq_of_right_empty`, `birkhoffIrregularSet_prod_add_eq_of_left_empty`, `birkhoffIrregularSet_prod_add_eq_empty`, `birkhoffIrregularSet_prod_add_nonempty_of_left`, `birkhoffIrregularSet_prod_add_nonempty_of_right`), together with explicit positive and negative membership witnesses on the one-sided full shift over `Bool` (`exists_mem_birkhoffIrregularSet_shift_bool`, `notMem_birkhoffIrregularSet_const_false`).

**Main declarations**

- `Function.Semiconj.birkhoffIrregularSet_comp`, `preimage_birkhoffIrregularSet`, `mapsTo_birkhoffIrregularSet`, `disjoint_periodicPts_birkhoffIrregularSet`: pullback, strict invariance, and disjointness from periodic points.
- `birkhoffIrregularSet_neg`, `birkhoffIrregularSet_smul`, `birkhoffIrregularSet_add_const`, `birkhoffIrregularSet_add_coboundary_of_isBounded_range`, `birkhoffIrregularSet_coboundary_of_isBounded_range`: affine and bounded-coboundary invariance.
- `mem_birkhoffIrregularSet_of_subseq_tendsto_ne`, `mem_birkhoffIrregularSet_of_subseq_le_ge`, `mem_birkhoffIrregularSet_of_tendsto_alternating`: subsequence criteria for membership in `birkhoffIrregularSet`.
- `birkhoffIrregularSet_prod_add_subset`, `birkhoffIrregularSet_prod_add_eq_of_right_empty`, `birkhoffIrregularSet_prod_add_eq_of_left_empty`, `exists_mem_birkhoffIrregularSet_shift_bool`, `notMem_birkhoffIrregularSet_const_false`: product-system decompositions and symbolic non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Proves semiconjugacy pullbacks, strict invariance, fixed/periodic-point exclusion, divergence criteria, and product laws for Birkhoff irregular sets. (32 declarations; Barreira & Schmeling 2000; Thompson 2012; Barreira, Li & Valls 2014; Li & Wu 2013)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Barreira & Pesin 2001](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Barreira & Schmeling 2000](https://doi.org/10.1007/bf02773211), *Sets of "Non-typical" points have full topological entropy and full Hausdorff dimension*; [Thompson 2012](https://doi.org/10.1090/s0002-9947-2012-05540-1), *Irregular sets, the β-transformation and the almost specification property*; [Barreira, Li & Valls 2014](https://doi.org/10.2748/tmj/1432229192), *Irregular sets are residual*; [Li & Wu 2013](https://doi.org/10.3934/dcds.2014.34.635), *Generic property of irregular sets in systems satisfying the specification property*; [Takens 2008](https://doi.org/10.1088/0951-7715/21/3/t02), *Orbits with historic behaviour, or non-existence of averages*


### Invariance, Cohomology, and Structure of Multifractal Birkhoff Level Sets

`PaperLib.Dynamics.BirkhoffSum.LevelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BirkhoffSum/LevelSet.lean) · 31 public theorems · 0 definitions · 420 lines

This module establishes the dynamical, topological, and cohomological structure of single-potential Birkhoff level sets (`birkhoffLevelSet`) and simultaneous family Birkhoff level sets (`birkhoffFamilyLevelSet`) for discrete-time dynamical systems $T : X \to X$ and observables valued in topological $\mathbb{R}$-modules and real normed spaces:

- Pullback identities along semiconjugacies (`Function.Semiconj.birkhoffLevelSet_comp`, `Function.Semiconj.birkhoffFamilyLevelSet_comp`), strict preimage invariance, iterate membership equivalence, and forward invariance (`preimage_birkhoffLevelSet`, `mem_birkhoffLevelSet_apply_iff`, `mem_birkhoffLevelSet_iterate_iff`, `mapsTo_birkhoffLevelSet`, `preimage_birkhoffFamilyLevelSet`, `mem_birkhoffFamilyLevelSet_apply_iff`, `mem_birkhoffFamilyLevelSet_iterate_iff`, `mapsTo_birkhoffFamilyLevelSet`).
- Pairwise disjointness in Hausdorff codomains (`disjoint_birkhoffLevelSet`, `disjoint_birkhoffFamilyLevelSet`) and evaluation on constant potentials (`birkhoffLevelSet_const_eq_univ`, `birkhoffLevelSet_const_eq_empty_of_ne`).
- Affine transformation laws (`birkhoffLevelSet_neg`, `birkhoffLevelSet_smul`, `birkhoffLevelSet_add_const`) and invariance under addition of bounded dynamical coboundaries (`birkhoffLevelSet_coboundary_zero_of_isBounded_range`, `birkhoffLevelSet_coboundary_zero_of_norm_le`, `birkhoffLevelSet_add_coboundary_of_isBounded_range`, `birkhoffLevelSet_add_coboundary_of_norm_le`).
- Membership of fixed and periodic points (`Function.IsFixedPt.mem_birkhoffLevelSet`, `Function.IsPeriodicPt.mem_birkhoffLevelSet`), factor and additive potentials on product dynamical systems (`birkhoffLevelSet_prod_fst`, `birkhoffLevelSet_prod_snd`, `birkhoffLevelSet_prod_subset_prod_add`), closedness under $1$-Lipschitz maps and uniformly continuous observables (`isClosed_birkhoffLevelSet`), and nonlinear quadratic separation witnesses on $\mathbb{R}$ (`one_mem_birkhoffLevelSet_sq`, `zero_notMem_birkhoffLevelSet_sq`, `one_mem_birkhoffFamilyLevelSet_sq`, `zero_notMem_birkhoffFamilyLevelSet_sq`).

**Main declarations**

- `Function.Semiconj.birkhoffLevelSet_comp`, `Function.Semiconj.birkhoffFamilyLevelSet_comp`: semiconjugacy pullback formulas for Birkhoff level sets.
- `preimage_birkhoffLevelSet`, `mem_birkhoffLevelSet_iterate_iff`, `mapsTo_birkhoffLevelSet`, `preimage_birkhoffFamilyLevelSet`, `mem_birkhoffFamilyLevelSet_iterate_iff`, `mapsTo_birkhoffFamilyLevelSet`: strict and forward $T$-invariance of single-potential and simultaneous family level sets.
- `disjoint_birkhoffLevelSet`, `disjoint_birkhoffFamilyLevelSet`, `birkhoffLevelSet_const_eq_univ`, `birkhoffLevelSet_const_eq_empty_of_ne`: pairwise disjointness in Hausdorff spaces and constant-observable level sets.
- `birkhoffLevelSet_neg`, `birkhoffLevelSet_smul`, `birkhoffLevelSet_add_const`, `birkhoffLevelSet_coboundary_zero_of_isBounded_range`, `birkhoffLevelSet_add_coboundary_of_isBounded_range`: affine and bounded-coboundary transformations of Birkhoff level sets.
- `Function.IsFixedPt.mem_birkhoffLevelSet`, `Function.IsPeriodicPt.mem_birkhoffLevelSet`, `birkhoffLevelSet_prod_fst`, `birkhoffLevelSet_prod_snd`, `birkhoffLevelSet_prod_subset_prod_add`, `isClosed_birkhoffLevelSet`: fixed and periodic orbits, Cartesian product systems, and topological closedness under non-expansive dynamics.
- `one_mem_birkhoffLevelSet_sq`, `zero_notMem_birkhoffLevelSet_sq`, `one_mem_birkhoffFamilyLevelSet_sq`, `zero_notMem_birkhoffFamilyLevelSet_sq`: nonlinear quadratic separation witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves semiconjugacy pullbacks, strict invariance, disjointness, affine-cohomological transformations, and product identities for Birkhoff level sets. (31 declarations; Barreira & Schmeling 2000; Thompson 2012; Pesin 1997)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Barreira & Pesin 2001](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Barreira & Schmeling 2000](https://doi.org/10.1007/bf02773211), *Sets of "Non-typical" points have full topological entropy and full Hausdorff dimension*; [Thompson 2012](https://doi.org/10.1090/s0002-9947-2012-05540-1), *Irregular sets, the β-transformation and the almost specification property*


### Repeated Time Averages and Uniformly Historic Behavior

`PaperLib.Dynamics.BirkhoffSum.RepeatedAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BirkhoffSum/RepeatedAverage.lean) · 63 public theorems · 12 definitions · 1,442 lines

Iterated Cesàro averages (`Dynamics.repeatedCesaroAvg`), repeated Birkhoff time averages (`Dynamics.repeatedBirkhoffAverage`) of arbitrary integer order `s : ℕ`, proportional block-visit predicates (`Dynamics.HasProportionalBlockVisits`), trapping-escaping gap conditions (`Dynamics.IsTrappingEscapingSeq`, `Dynamics.HasTrappingEscapingGap`), asymptotic shift invariance, and the Repeated-Average Divergence Theorem across all orders `s ≥ 1`.

**Main declarations**

- `Dynamics.repeatedCesaroAvg`, `Dynamics.repeatedCesaroAvg_zero`, `Dynamics.repeatedCesaroAvg_one`, `Dynamics.repeatedCesaroAvg_succ_succ`, `Dynamics.repeatedCesaroAvg_const`, `Dynamics.norm_repeatedCesaroAvg_le`: iterated Cesàro averages, formulas, linearity, norm bounds.
- `Dynamics.repeatedBirkhoffAverage`, `Dynamics.repeatedBirkhoffAverage_def`, `Dynamics.repeatedBirkhoffAverage_one`, `Function.Semiconj.repeatedBirkhoffAverage_comp`, `Function.IsFixedPt.repeatedBirkhoffAverage_eq`: repeated Birkhoff averages & `s = 1` match.
- `Dynamics.HasProportionalBlockVisits`, `Dynamics.IsTrappingEscapingSeq`, `Dynamics.HasTrappingEscapingGap`, `Dynamics.HasTrappingEscapingGap.hasProportionalBlockVisits`, `Dynamics.HasTrappingEscapingGap.hasProportionalBlockVisits_compl`: proportional block visits and trapping-escaping gaps.
- `Dynamics.tendsto_repeatedCesaroAvg_shift_iff`, `Dynamics.tendsto_repeatedBirkhoffAverage_apply_iff`: asymptotic shift invariance.
- `Dynamics.mem_of_hasProportionalBlockVisits_of_tendsto_repeatedCesaroAvg`, `Dynamics.not_tendsto_repeatedCesaroAvg_of_hasProportionalBlockVisits`, `Dynamics.not_tendsto_repeatedBirkhoffAverage_of_hasTrappingEscapingGap`, `Dynamics.mem_birkhoffIrregularSet_of_hasTrappingEscapingGap`, `Dynamics.exists_not_tendsto_repeatedCesaroAvg_real`, `Dynamics.exists_not_tendsto_repeatedBirkhoffAverage_shift_bool`, `Dynamics.tendsto_repeatedCesaroAvg_const_zero`, `Dynamics.not_hasProportionalBlockVisits_const_zero_Ici_one`: divergence & witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves asymptotic shift invariance and the Repeated-Average Divergence Theorem establishing uniformly historic behavior across all orders s ≥ 1. (63 declarations; Takens 2008; Saburov 2021)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Takens 2008](https://doi.org/10.1088/0951-7715/21/3/t02), *Orbits with historic behaviour, or non-existence of averages*; [Saburov 2021](https://doi.org/10.1080/10236198.2021.1957858), *Uniformly historic behaviour in compact dynamical systems*


