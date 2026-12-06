# Banach Biorthogonal Consistency

Area `PaperLib.SetTheory.BanachBiorthogonalConsistency` of DeepMind's PaperLib: 14 modules, 477 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biorthogonal` | 81 | Biorthogonal, Minimal, Markushevich, and Auerbach Systems |
| `Compactum` | 35 | Transfinite Half-Biorthogonal Sequences and Kunen's Finite-Power Spread Obstruction |
| `Consistency` | 21 | Support-Separated Forcing under Martin's Axiom and the Independence Dichotomy |
| `DeltaSystem` | 41 | Shanin's Uncountable Delta-System Lemma |
| `FiberReflection` | 4 | Fiber Reflection and ZFC Semibiorthogonal Systems for Compacta of High Density |
| `ForcingPoset` | 51 | Biorthogonal Clique Posets and Shanin–Knaster Support-Disjoint Posets |
| `ForcingSeparations` | 36 | Canonical Forcing-Separation Pillars for Biorthogonal Systems in Banach Spaces |
| `KunenLine` | 1 | Kunen's `CH` Scattered Compact Strong S-Space Construction |
| `MartinsAxiom` | 87 | Chain Conditions, Rasiowa–Sikorski, and Martin's Axiom |
| `MartinsMaximum` | 27 | Forcing $\omega_1$-Club Names, Stationary-Preserving Preorders, and Martin's Maximum |
| `ScatteredDual` | 1 | Norm-Dense Dirac Span in the Dual of `C(K, ℝ)` for Scattered Compacta |
| `Semibiorthogonal` | 54 | Scattered Spaces, Semibiorthogonal Systems, and Kunen Compacta |
| `StoneIrredundance` | 30 | Irredundant Boolean Families, Stone Nice-Biorthogonal Transfer, and Spectral Weight |
| `TodorcevicIrredundant` | 8 | Todorcevic's `MA(ℵ₁)` Boolean Irredundance Dichotomy, Free Sequences, and Malykhin–Arhangel'skii |

### Biorthogonal, Minimal, Markushevich, and Auerbach Systems

`PaperLib.SetTheory.BanachBiorthogonalConsistency.Biorthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/Biorthogonal.lean) · 81 public theorems · 10 definitions · 960 lines

This module develops the foundational linear-algebraic and Banach-analytic theory of biorthogonal systems, bounded biorthogonal systems, Auerbach systems, minimal families, fundamental families, total dual families, Markushevich bases, and half-biorthogonal systems over arbitrary index types.

**Main declarations**

- `Module.IsBiorthogonal`, `Module.IsHalfBiorthogonal`, `Module.IsBiorthogonal.linearIndependent_left`, `Module.IsBiorthogonal.linearIndependent_right`, `Module.IsBiorthogonal.linearIndependent_right_op`
- `NormedSpace.IsBiorthogonal`, `NormedSpace.IsBoundedBiorthogonal`, `NormedSpace.IsAuerbach`, `NormedSpace.IsMinimalFamily`, `NormedSpace.IsFundamental`, `NormedSpace.IsTotalDual`, `NormedSpace.IsMarkushevichBasis`, `NormedSpace.IsHalfBiorthogonal`
- `NormedSpace.IsBiorthogonal.one_le_norm_mul_norm_sub`, `NormedSpace.IsBiorthogonal.inv_le_norm_sub_of_norm_le`, `NormedSpace.IsAuerbach.one_le_norm_sub`, `NormedSpace.IsHalfBiorthogonal.one_le_norm_sub_of_norm_le_one`
- `NormedSpace.IsBiorthogonal.isMinimalFamily`, `NormedSpace.IsMinimalFamily.infDist_span_pos`, `NormedSpace.IsMinimalFamily.exists_isBiorthogonal_norm_eq`, `NormedSpace.exists_isBiorthogonal_iff_isMinimalFamily`
- `NormedSpace.IsBiorthogonal.discreteTopology_range`, `NormedSpace.IsBiorthogonal.countable_of_separableSpace`, `NormedSpace.IsBiorthogonal.not_separableSpace_of_uncountable`, `NormedSpace.IsBiorthogonal.exists_uncountable_unit_isBoundedBiorthogonal`
- `GeneralSchauderBasis.isBiorthogonal`, `GeneralSchauderBasis.isMarkushevichBasis`, `Orthonormal.isAuerbach_innerSL`, `OrthonormalBasis.isMarkushevichBasis_innerSL`

**Literature-linked results**

- *theorem, exact match* — Definitions of biorthogonal, bounded biorthogonal, Auerbach, minimal, fundamental, total-dual, Markushevich-basis, and half-biorthogonal systems. (9 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Singer 1970)
- *theorem, exact match* — Countability of biorthogonal systems in separable Banach spaces, Hahn-Banach characterization of minimal families, and normalization to uncountable unit-bounded systems. (4 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Singer 1970; Ovsepyan & Pełczyński 1975)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; Singer 1970, *Bases in Banach spaces*; Albiac & Kalton 2016, *Topics in Banach Space Theory*; [Ovsepyan & Pełczyński 1975](https://doi.org/10.4064/sm-54-2-149-159), *On the existence of a fundamental total and bounded biorthogonal sequence in every separable Banach space, and related constructions of uniformly bounded orthonormal systems in L²*


### Transfinite Half-Biorthogonal Sequences and Kunen's Finite-Power Spread Obstruction

`PaperLib.SetTheory.BanachBiorthogonalConsistency.Compactum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/Compactum.lean) · 35 public theorems · 4 definitions · 942 lines

This module establishes the universal ZFC existence of $\omega_1$-indexed half-biorthogonal systems in nonseparable normed spaces, Tietze lifting of discrete subspaces of compact Hausdorff spaces to Auerbach systems in $C(K, \mathbb{R})$, and Kunen's finite-power weak$^*$ spread obstruction to uncountable continuous biorthogonal systems:

1. **Universal ZFC $\omega_1$ half-biorthogonal construction**: in any nonseparable normed space $E$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, transfinite recursion along $\alpha < \omega_1$ paired with quotient Hahn–Banach extension produces $(x_\alpha, f_\alpha)_{\alpha < \omega_1}$ in $E \times E^*$ that is half-biorthogonal along $(\omega_1, <)$ with $1 \le \lVert x_\alpha \rVert \le 2$, $\lVert f_\alpha \rVert = 1$, and $1 \le \lVert x_\alpha - x_\beta \rVert$ for all $\alpha \ne \beta$.
2. **Lifting discrete subspaces of compacta to Auerbach systems**: for every discrete subspace $D \subseteq K$ of a compact Hausdorff space $K$, each singleton $\{t\}$ ($t \in D$) is clopen in $\overline{D}$, and Tietze extension of the indicator maps $1_{\{t\}} : \overline{D} \to [0, 1]$ paired with the Dirac evaluations $\delta_t \in C(K, \mathbb{R})^*$ produces an Auerbach system indexed by $D$ (hence an uncountable Auerbach system whenever $K$ contains an uncountable discrete subspace).
3. **Countable spread, hereditary separability, and Kunen's finite-power dual obstruction**: we formalize `TopologicalSpace.HasCountableSpread` and `TopologicalSpace.IsHereditarilySeparable`, prove that hereditary separability implies countable spread and both pull back under topological embeddings, and prove Kunen's dual theorem: if $E$ is a real normed space and $K \subseteq E^*$ is norm-bounded with norm-dense real linear span, any uncountable continuous biorthogonal system in $E$ forces some finite weak$^*$ power $K^n$ ($n \ge 1$) to contain an uncountable discrete subspace. Specializing to the homeomorphic Dirac image $X \simeq \{\delta_x : x \in X\} \subseteq C(X, \mathbb{R})^*$ shows that whenever a compact Hausdorff space $X$ has norm-dense Dirac span in $C(X, \mathbb{R})^*$ and every finite power $X^n$ ($n \ge 1$) has countable spread, every continuous biorthogonal system in $C(X, \mathbb{R})$ is countable even when $C(X, \mathbb{R})$ is nonseparable.

**Main declarations**

- `NormedSpace.exists_omega_one_isHalfBiorthogonal`
- `ContinuousMap.isClopen_singleton_in_closure_of_discreteTopology`, `ContinuousMap.continuous_indicator_singleton_in_closure_of_discreteTopology`, `ContinuousMap.exists_isAuerbach_evalCLM_of_discreteTopology`, `ContinuousMap.exists_uncountable_isAuerbach_of_exists_uncountable_discrete`
- `TopologicalSpace.HasCountableSpread`, `TopologicalSpace.hasCountableSpread_iff`, `TopologicalSpace.IsHereditarilySeparable`, `TopologicalSpace.isHereditarilySeparable_iff`, `TopologicalSpace.IsHereditarilySeparable.hasCountableSpread`, `Topology.IsEmbedding.hasCountableSpread`, `Homeomorph.hasCountableSpread_iff`
- `NormedSpace.IsBiorthogonal.exists_uncountable_discrete_weakDual_power`, `NormedSpace.IsBiorthogonal.countable_of_forall_hasCountableSpread_weakDual_pi`, `NormedSpace.IsBiorthogonal.countable_of_forall_isHereditarilySeparable_weakDual_pi`
- `ContinuousMap.weakDualEval`, `ContinuousMap.weakDualEvalHomeomorph`, `ContinuousMap.countable_of_isBiorthogonal_of_forall_hasCountableSpread_pi`, `ContinuousMap.countable_of_isBiorthogonal_of_forall_isHereditarilySeparable_pi`, `ContinuousMap.exists_omega_one_isHalfBiorthogonal_and_forall_isBiorthogonal_countable`

**Literature-linked results**

- *theorem, exact match* — Countable spread, hereditary separability, and the weak-* continuous evaluation embedding of K into C(K)^*. (4 declarations; Arkhangel'skii 1992; Comfort & Negrepontis 1982)
- *theorem, exact match* — Existence of omega_1 half-biorthogonal systems, Auerbach families from uncountable discrete subspaces of K, and countability obstructions via finite powers K^n. (7 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Arkhangel'skii 1992](https://doi.org/10.1007/978-94-011-2598-7), *Topological Function Spaces*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*


### Support-Separated Forcing under Martin's Axiom and the Independence Dichotomy

`PaperLib.SetTheory.BanachBiorthogonalConsistency.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/Consistency.lean) · 21 public theorems · 8 definitions · 683 lines

This module completes the forcing side of the consistency and independence phenomenon for uncountable biorthogonal systems in Banach spaces and synthesizes all five sections of the chapter into a single unified dichotomy theorem:

1. **Support-separated `MA(ℵ₁)` biorthogonal extraction**: combining `Order.SupportDisjointPoset.hasCountableChainCondition` with `Order.exists_aleph_one_subset_biUnion_pfilter_of_martinsAxiom` extracts, under `MA(ℵ₁)`, an `ℵ₁`-sized pairwise footprint-disjoint biorthogonal subfamily from any diagonally normalized candidate family `(x, f)` governed by finite coordinate footprints `S, F : ι → Set Γ` with point-countable diagonal overlap and uncountably many disjoint-support one-point extensions.
2. **Explicit `ℓ^∞(ℕ ⊕ ω₁, ℝ)` candidate model**: decomposing each countable ordinal `α < ω₁` as `α = ω * (α / ω) + n(α)` (`n(α) ∈ ℕ`), we define footprints `S(α) = {inl n(α), inr α}` and `F(α) = {inl (n(α) + 1), inr α}` together with unit-norm vectors `x_α = e_{inl n(α)} + e_{inr α}` and norm-`2` continuous functionals `f_α = ev_{inl (n(α) + 1)} + ev_{inr α}` in `ℓ^∞(ℕ ⊕ ω₁, ℝ)`. We prove in ZFC that this model satisfies every forcing hypothesis (a)–(d) while failing biorthogonality across all `ℵ₁` countable limit ordinals `λ < ω₁` (`f_λ(x_{λ + 1}) = 1`).
3. **Unified consistency and independence dichotomy**: `NormedSpace.banach_biorthogonal_consistency_dichotomy` packages the ZFC baseline, the `CH` versus `MA(ℵ₁)` cardinal dichotomy, Kunen's finite-power dual spread obstruction, and `MA(ℵ₁)` forcing extraction into a single theorem, alongside `[Nontrivial]` positive and negative `ccc` witnesses for `NormedSpace.BiorthogonalPoset`.

**Main declarations**

- `Module.exists_mk_eq_aleph_one_isBiorthogonal_of_supportDisjoint_of_martinsAxiom`, `NormedSpace.exists_mk_eq_aleph_one_isBiorthogonal_of_supportDisjoint_of_martinsAxiom`
- `NormedSpace.omegaOneNatPart`, `NormedSpace.omegaOneLimitPart`, `NormedSpace.omegaOneLimitPart_add_omegaOneNatPart`, `NormedSpace.omegaOnePrimalFootprint`, `NormedSpace.omegaOneDualFootprint`, `NormedSpace.lpInftyEvalCLM`, `NormedSpace.omegaOneSupportVec`, `NormedSpace.omegaOneSupportDual`, `NormedSpace.omegaOneSupportModel_spec`
- `NormedSpace.banach_biorthogonal_consistency_dichotomy`, `NormedSpace.exists_nontrivial_biorthogonalPoset_knaster_and_not_ccc`

**Literature-linked results**

- *theorem, exact match* — Banach-space model l^infinity(X) with an omega_1 biorthogonal system under MA(aleph_1), Knaster vs non-CCC separation, and model-level consistency dichotomy. (5 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006; Martin & Solovay 1970)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Fremlin 1984](https://doi.org/10.1017/cbo9780511896972), *Consequences of Martin's Axiom*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*


### Shanin's Uncountable Delta-System Lemma

`PaperLib.SetTheory.BanachBiorthogonalConsistency.DeltaSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/DeltaSystem.lean) · 41 public theorems · 3 definitions · 802 lines

This module develops uncountability pigeonhole principles, Zorn-based maximal pairwise disjoint extraction, and Shanin's uncountable `Δ`-system (sunflower) root lemma for finite sets over arbitrary ground types, building directly on `PaperLib.Sunflower.IsSunflowerWithCore` and `PaperLib.Sunflower.IsSunflower` from `PaperLib.Combinatorics.SetFamily.Sunflower` and `ω₁`-rank cardinality estimates from `TauCeti.SetTheory.Cardinal.AlephOne`:

1. **Uncountability pigeonhole and `ℵ₁`-subset extraction**: a countable bounded or indexed union is uncountable only if some constituent is uncountable, any map from an uncountable set into a countable or finite codomain has an uncountable fiber, and every uncountable set contains a subset of exact cardinality `ℵ₁`.
2. **Zorn disjoint extraction and Shanin's uncountable `Δ`-system lemma on `Finset`**: if an uncountable family of nonempty finite sets has countable point-containers `{A ∈ 𝒮 | x ∈ A}` for all `x`, Zorn's lemma extracts an uncountable pairwise disjoint subfamily (a sunflower with core `∅`). Induction on uniform set size `k` then yields an uncountable sunflower inside any uncountable `k`-uniform family, countable-fiber stratification over `ℕ` extends this to arbitrary uncountable `Finset` families (together with `ℵ₁`-sized subfamilies), and preimage selection yields uncountable constant-intersection subfamilies for arbitrary maps `F : ι → Finset α`.
3. **Decidability-free finite-subset formulations and nontrivial `ω₁`-witnesses**: lifting via `Set.Finite.toFinset` and coercion transfer `iff`s eliminates `[DecidableEq α]` for families in `Set (Set α)` and indexed maps `F : ι → Set α` with finite values. Over the `[Nontrivial]` ground sum `ℕ ⊕ Set.Iio (Ordinal.omega 1 : Ordinal.{0})`, we construct an explicit `ℵ₁`-sized `2`-uniform sunflower `Finset.omegaOneSunflower` with nonempty core `{Sum.inl 0}` and an explicit uncountable `2`-uniform family `Finset.omegaOneNonSunflower` that fails to be a sunflower prior to passing to an uncountable subfamily.

**Main declarations**

- `Set.exists_uncountable_mem_of_not_countable_biUnion`, `Set.exists_uncountable_of_not_countable_iUnion`, `Set.exists_uncountable_fiber_of_countable`, `Set.exists_uncountable_fiber_of_finite`, `Set.exists_mk_eq_aleph_one_subset_of_not_countable`: uncountability pigeonhole principles and `ℵ₁`-subset extraction.
- `Set.IsSunflowerWithCore.image_finset_insert`, `Set.IsSunflower.image_finset_insert`, `Set.IsSunflowerWithCore.image_set_insert`, `Set.IsSunflower.image_set_insert`, `Finset.isSunflowerWithCore_image_coe_iff`, `Finset.isSunflower_image_coe_iff`: point-insertion lifting and `Finset`-to-`Set` coercion transfer `iff`s for sunflowers.
- `Finset.exists_uncountable_pairwiseDisjoint_of_countable_mem`, `Finset.exists_uncountable_isSunflowerWithCore_of_card_eq`, `Finset.exists_uncountable_isSunflowerWithCore`, `Finset.exists_uncountable_isSunflower`, `Finset.exists_mk_eq_aleph_one_isSunflowerWithCore`: Zorn disjoint extraction and Shanin's uncountable `Δ`-system root lemma on `Finset α`.
- `Finset.exists_uncountable_pairwise_inter_eq`, `Finset.exists_mk_eq_aleph_one_pairwise_inter_eq`: indexed uncountable and `ℵ₁`-sized `Finset` families with constant pairwise intersection.
- `Set.exists_uncountable_pairwiseDisjoint_of_finite_of_countable_mem`, `Set.exists_uncountable_isSunflowerWithCore_of_ncard_eq`, `Set.exists_uncountable_isSunflowerWithCore_of_ncard_eq`, `Set.exists_uncountable_isSunflowerWithCore_of_finite`, `Set.exists_uncountable_isSunflower_of_finite`, `Set.exists_mk_eq_aleph_one_isSunflowerWithCore_of_finite`, `Set.exists_uncountable_pairwise_inter_eq_of_finite`, `Set.exists_mk_eq_aleph_one_pairwise_inter_eq_of_finite`: `[DecidableEq α]`-free finite-subset and indexed `Δ`-system theorems on `Set α`.
- `Finset.omegaOnePetal`, `Finset.omegaOnePetal_def`, `Finset.mem_omegaOnePetal`, `Finset.card_omegaOnePetal`, `Finset.omegaOnePetal_injective`, `Finset.omegaOneSunflower`, `Finset.omegaOneSunflower_def`, `Finset.mem_omegaOneSunflower`, `Finset.not_countable_omegaOneSunflower`, `Finset.mk_omegaOneSunflower`, `Finset.isSunflowerWithCore_omegaOneSunflower`, `Finset.omegaOneNonSunflower`, `Finset.omegaOneNonSunflower_def`, `Finset.mem_omegaOneNonSunflower`, `Finset.card_eq_two_of_mem_omegaOneNonSunflower`, `Finset.not_countable_omegaOneNonSunflower`, `Finset.not_isSunflower_omegaOneNonSunflower`, `Finset.exists_nontrivial_uncountable_sunflower_and_nonSunflower`, `Set.exists_nontrivial_uncountable_finite_sunflower_and_nonSunflower`: concrete `[Nontrivial]` positive and negative `ω₁`-indexed sunflower witnesses.

**Literature-linked results**

- *theorem, exact match* — Delta-system (sunflower) lemma for uncountable collections of finite sets, together with a sharpness non-sunflower witness. (7 declarations; Erdős & Rado 1960; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*


### Fiber Reflection and ZFC Semibiorthogonal Systems for Compacta of High Density

`PaperLib.SetTheory.BanachBiorthogonalConsistency.FiberReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/FiberReflection.lean) · 4 public theorems · 7 definitions · 897 lines

This module proves Todorcevic's unconditional ZFC theorem (formalized under standard Lean axioms) that every compact Hausdorff space `K : Type u` with `ℵ₁ < d(C(K, ℝ))` admits an `ω₁`-indexed semibiorthogonal system in `C(K, ℝ) × StrongDual ℝ C(K, ℝ)`.

**Main declarations**

- `TopologicalSpace.OpenUnionCountable`
- `ContinuousMap.exists_omega_one_isSemibiorthogonal_of_not_openUnionCountable`
- `ContinuousMap.exists_omega_one_isBiorthogonal_of_openUnionCountable_of_aleph_one_lt_density`
- `ContinuousMap.exists_omega_one_isSemibiorthogonal_of_aleph_one_lt_density`

**Literature-linked results**

- *theorem, exact match* — Todorcevic's open-union countability reflection property on compact Hausdorff spaces. (1 declaration; Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007)
- *theorem, exact match* — Existence of omega_1 semibiorthogonal systems in any C(K) with density > aleph_1 (and biorthogonal systems when open-union countability holds). (3 declarations; Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*


### Biorthogonal Clique Posets and Shanin–Knaster Support-Disjoint Posets

`PaperLib.SetTheory.BanachBiorthogonalConsistency.ForcingPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/ForcingPoset.lean) · 51 public theorems · 13 definitions · 916 lines

This module develops finite biorthogonal clique posets (`Module.BiorthogonalPoset`, `NormedSpace.BiorthogonalPoset`) and finite support-disjoint posets (`Order.SupportDisjointPoset`) ordered by reverse inclusion without decidable-equality assumptions, establishes the Zorn maximal strong antichain refinement lemma and transfinite $\mathsf{MA}(\aleph_1)$ extraction principle for `ccc` finite-set forcing preorders, proves `MA(ℵ₁)` extraction of `ℵ₁`-sized biorthogonal systems from `ccc` clique posets, and proves via Shanin's uncountable $\Delta$-system lemma that support-disjoint posets satisfy Knaster's condition (`Order.HasKnasterCondition`) whenever diagonal footprint overlaps are point-countable:

1. **Zorn antichain refinement and transfinite `MA(ℵ₁)` subset extraction**: `Order.exists_countable_isForcingAntichain_subset_and_isDenseSet` refines any downward-dense set in a `ccc` preorder to the downward cone of a countable strong antichain, and `Order.exists_aleph_one_subset_biUnion_pfilter_of_martinsAxiom` extracts under `MA(ℵ₁)` an `ℵ₁`-sized subset of the union of a generic filter whenever every condition admits uncountably many one-point extensions.
2. **Algebraic and continuous finite biorthogonal clique posets**: `Module.BiorthogonalPoset` and `NormedSpace.BiorthogonalPoset` (related by the order isomorphism `NormedSpace.BiorthogonalPoset.toModuleOrderIso`) characterize compatibility by union closure, convert filters into biorthogonal subfamilies on their union, and extract `ℵ₁`-sized biorthogonal subsystems under `MA(ℵ₁)`.
3. **Support-disjoint posets and Shanin–Knaster theorem**: `Order.SupportDisjointPoset S F` satisfies `Order.HasKnasterCondition` and `Order.HasCountableChainCondition` whenever all footprints `S i, F i : Set Γ` are finite and every diagonal overlap fiber `{i : ι | γ ∈ F i ∩ S i}` is countable, paired with a `[Nontrivial]` sharpness counterexample when point-countable diagonal overlap is omitted.

**Main declarations**

- `Order.exists_countable_isForcingAntichain_subset_and_isDenseSet`, `Order.exists_aleph_one_subset_biUnion_pfilter_of_martinsAxiom`
- `Module.BiorthogonalPoset`, `Module.compatible_biorthogonalPoset_iff`, `Module.BiorthogonalPoset.pfilterUnion`, `Module.BiorthogonalPoset.isBiorthogonal_pfilterUnion`, `Module.BiorthogonalPoset.exists_mk_eq_aleph_one_isBiorthogonal_of_martinsAxiom`
- `NormedSpace.BiorthogonalPoset`, `NormedSpace.BiorthogonalPoset.toModuleOrderIso`, `NormedSpace.compatible_biorthogonalPoset_iff`, `NormedSpace.BiorthogonalPoset.pfilterUnion`, `NormedSpace.BiorthogonalPoset.isBiorthogonal_pfilterUnion`, `NormedSpace.BiorthogonalPoset.exists_mk_eq_aleph_one_isBiorthogonal_of_martinsAxiom`
- `Order.SupportDisjointPoset`, `Order.compatible_supportDisjointPoset_iff`, `Order.SupportDisjointPoset.hasKnasterCondition`, `Order.SupportDisjointPoset.hasCountableChainCondition`, `Order.exists_nontrivial_supportDisjointPoset_not_ccc`

**Literature-linked results**

- *theorem, exact match* — Finite-approximation forcing posets for generic omega_1 biorthogonal systems and disjointly supported families. (3 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)
- *theorem, exact match* — Generic filter extraction under MA(aleph_1) yielding uncountable biorthogonal systems and Delta-system Knaster/CCC verification. (5 declarations; Todorčević 2006; Fremlin 1984; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Fremlin 1984](https://doi.org/10.1017/cbo9780511896972), *Consequences of Martin's Axiom*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*


### Canonical Forcing-Separation Pillars for Biorthogonal Systems in Banach Spaces

`PaperLib.SetTheory.BanachBiorthogonalConsistency.ForcingSeparations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/ForcingSeparations.lean) · 36 public theorems · 0 definitions · 1,022 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module brings together the four canonical peer-reviewed ZFC and forcing-axiom pillar theorems governing set-theoretic independence of uncountable biorthogonal and semibiorthogonal systems in nonseparable Banach spaces and Boolean algebras, pairs each pillar with unconditional base-case witnesses and hypothesis-sharpness counterexamples (proved under standard Lean axioms), and derives their full suite of corollaries:

1. **Base cases and sharpness (12 theorems under standard Lean axioms)** (`\label{prop:bbc-fs-base-and-sharpness}`): discrete one-point compactifications of $\omega_1$ and $\omega_2$, $\ell^\infty(\omega_1, \mathbb{R})$, $C(\mathrm{OnePoint}(\omega_1), \mathbb{R})$, power-set Boolean algebras on $\mathrm{Fin}\, 3$, $\omega_1$, and $\omega_2$, and their Stone spaces, paired with sharpness counterexamples for each critical hypothesis.
2. **Four canonical pillar theorems (3 proved theorems under standard Lean axioms + 1 `megatheorem` pillar)**:
- Kunen's $\mathsf{CH}$ scattered compact strong S-space theorem (proved under standard Lean axioms via `KunenLine`);
- Todorčević's $\mathsf{MA}(\aleph_1)$ Boolean irredundance theorem (proved under standard Lean axioms via `TodorcevicIrredundant`);
- Todorčević's $\mathsf{MM}$ nonseparable Banach space biorthogonal theorem (`megatheorem` pillar);
- Todorčević's ZFC $d(C(K, \mathbb{R})) > \aleph_1$ semibiorthogonal density theorem (proved under standard Lean axioms via `FiberReflection`).
3. **Corollaries (15 proved corollaries under standard Lean axioms + 6 `@[megatheorem_corollary]` corollaries)**: Kunen $\mathsf{CH}$ Banach obstructions (3 proved); $\mathsf{MA} + \neg\mathsf{CH}$ / $\mathsf{MM}$ irredundance, nice $2$-supported Stone biorthogonal systems, and spatial Stone duality (8 proved); unit-bounded biorthogonal systems, minimal families, refutation of Kunen compacta under $\mathsf{MM}$, and the $\mathsf{CH}$ vs. $\mathsf{MM}$ dichotomy (6 `@[megatheorem_corollary]`); and ZFC weight, contrapositive density/weight, and Stone-spectrum semibiorthogonal bounds (4 proved).

**Megatheorems (literature results taken as axioms)**

- `NormedSpace.todorcevic_exists_omega_one_isBiorthogonal_of_mm` — Todorčević's `MM` Nonseparable Banach Space Biorthogonal Theorem [Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007; Foreman, Magidor & Shelah 1988]

**Main results**

- Base-case and sharpness witnesses (under standard Lean axioms): `ContinuousMap.exists_compact_t2_scattered_omega_one_semibiorthogonal_base`, `ContinuousMap.exists_nonseparable_omega_one_halfBiorthogonal_base`, `ContinuousMap.not_isKunenCompactum_secondCountable_and_unitInterval`, `BooleanAlgebra.exists_uncountable_isIrredundant_and_stone_biorthogonal_base`, `BooleanAlgebra.exists_finite_isIrredundant_base`, `BooleanAlgebra.not_exists_omega_one_isIrredundant_countable_sharpness`, `NormedSpace.exists_nonseparable_banach_omega_one_isBiorthogonal_base`, `NormedSpace.exists_compact_continuousMap_omega_one_isBiorthogonal_base`, `NormedSpace.not_exists_omega_one_isBiorthogonal_of_separable_sharpness`, `ContinuousMap.exists_compact_density_gt_aleph_one_semibiorthogonal_base`, `ContinuousMap.exists_stoneSpectrum_density_gt_aleph_one_semibiorthogonal_base`, `ContinuousMap.not_exists_omega_one_isSemibiorthogonal_density_le_aleph_one_sharpness`.
- Proved canonical pillar theorems (under standard Lean axioms): `ContinuousMap.kunen_exists_isKunenCompactum_of_ch`, `BooleanAlgebra.todorcevic_exists_omega_one_isIrredundant_of_ma_aleph_one`, `ContinuousMap.todorcevic_exists_omega_one_isSemibiorthogonal_of_aleph_one_lt_density`.
- Axiomatized canonical `megatheorem` pillar: `NormedSpace.todorcevic_exists_omega_one_isBiorthogonal_of_mm`.
- Proved corollaries of Kunen's `CH` theorem (under standard Lean axioms): `ContinuousMap.exists_nonseparable_continuousMap_forall_isBiorthogonal_countable_of_ch`, `ContinuousMap.exists_continuousMap_semibiorthogonal_not_uncountable_biorthogonal_of_ch`, `NormedSpace.exists_nonseparable_banach_forall_isBiorthogonal_countable_of_ch`.
- Proved corollaries of Todorčević's `MA(ℵ₁)` theorem (under standard Lean axioms): `BooleanAlgebra.exists_omega_one_isIrredundant_of_martinsAxiomFull_not_ch`, `BooleanAlgebra.exists_omega_one_isIrredundant_of_martinsMaximum`, `BooleanAlgebra.exists_omega_one_isIrredundant_of_aleph_one_le_mk_of_martinsAxiom`, `StoneSpectrum.exists_omega_one_nice_biorthogonal_of_martinsAxiom`, `StoneSpectrum.exists_omega_one_isBoundedBiorthogonal_of_not_separable_of_martinsAxiom`, `ContinuousMap.exists_omega_one_boundedBiorthogonal_of_totallyDisconnected_of_ma`, `ContinuousMap.tfae_not_separable_of_totallyDisconnected_of_ma`, `ContinuousMap.separable_iff_forall_isBiorthogonal_countable_of_totallyDisconnected_of_ma`.
- `@[megatheorem_corollary]` consequences of Todorčević's `MM` theorem: `NormedSpace.exists_omega_one_isBiorthogonal_of_aleph_one_le_density_of_martinsMaximum`, `NormedSpace.exists_omega_one_unit_isBoundedBiorthogonal_of_martinsMaximum`, `NormedSpace.exists_omega_one_isMinimalFamily_of_martinsMaximum`, `NormedSpace.separableSpace_iff_forall_isBiorthogonal_countable_of_martinsMaximum`, `NormedSpace.banach_biorthogonal_ch_vs_mm_separation`, `ContinuousMap.not_exists_isKunenCompactum_of_martinsMaximum`.
- Proved corollaries of Todorčević's ZFC semibiorthogonal theorem (under standard Lean axioms): `ContinuousMap.exists_omega_one_isSemibiorthogonal_of_aleph_one_lt_weight`, `ContinuousMap.topologicalDensity_le_aleph_one_of_not_exists_semibiorthogonal`, `ContinuousMap.topologicalWeight_le_aleph_one_of_not_exists_semibiorthogonal`, `StoneSpectrum.exists_omega_one_isSemibiorthogonal_of_aleph_one_lt_mk`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem stating Todorčević's Martin's Maximum theorem: under MM, every nonseparable real Banach space admits an omega_1-indexed continuous biorthogonal system. (1 declaration; Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007; Foreman, Magidor & Shelah 1988)
- *theorem, close match* — Corollaries of Todorčević's axiomatized MM biorthogonal megatheorem: density-aleph_1 formulation, unit-vector bounded biorthogonal systems, minimal families, separability equivalence, refutation of Kunen compacta under MM, and the unified CH vs MM independence separation. (6 declarations; Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007; Foreman, Magidor & Shelah 1988; Kunen 1981)
- *theorem, exact match* — Proves under standard Lean axioms Kunen's CH scattered compact strong S-space theorem and its Banach-space obstructions (nonseparable C(K) and Banach spaces of density aleph_1 with only countable biorthogonal systems yet omega_1 semibiorthogonal systems). (4 declarations; Kunen 1981; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)
- *theorem, exact match* — Proves under standard Lean axioms Todorčević's MA(aleph_1) Boolean algebra irredundance theorem and Stone-duality transfers, together with Todorčević's ZFC d(C(K, R)) > aleph_1 semibiorthogonal density theorem and its weight and Stone-spectrum corollaries. (14 declarations; Todorčević 2006; Todorčević 1989; Hájek, Santalucía, Vanderwerff & Zizler 2007)
- *theorem, close match* — Proves under standard Lean axioms unconditional base-case witnesses and hypothesis-sharpness counterexamples for all four forcing-separation pillar theorems. (12 declarations; Todorčević 2006; Hájek, Santalucía, Vanderwerff & Zizler 2007)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*; [Kunen 1981](https://doi.org/10.1016/0166-8641(81)90006-7), *A compact L-space under CH*


### Kunen's `CH` Scattered Compact Strong S-Space Construction

`PaperLib.SetTheory.BanachBiorthogonalConsistency.KunenLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/KunenLine.lean) · 1 public theorems · 17 definitions · 1,146 lines

Under the Continuum Hypothesis (`CH`), this module constructs a Kunen compactum `K : Type u` satisfying `ContinuousMap.IsKunenCompactum K` as the one-point compactification of a locally compact Hausdorff scattered topology on `ω₁` refining the Cantor topology (Kunen 1981).

**Main declarations**

- `ContinuousMap.exists_isKunenCompactum_of_ch`

**Literature-linked results**

- *theorem, exact match* — Kunen's CH construction of a non-metrizable compact scattered space whose finite powers are hereditarily separable. (1 declaration; Kunen 1981; Hájek, Santalucía, Vanderwerff & Zizler 2007)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*; [Kunen 1981](https://doi.org/10.1016/0166-8641(81)90006-7), *A compact L-space under CH*


### Chain Conditions, Rasiowa–Sikorski, and Martin's Axiom

`PaperLib.SetTheory.BanachBiorthogonalConsistency.MartinsAxiom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/MartinsAxiom.lean) · 87 public theorems · 16 definitions · 938 lines

This module develops forcing preorders (oriented downward so `q ≤ p` means that `q` extends or strengthens `p`), compatibility and forcing antichains, downward-dense sets and generic order filters, the countable chain condition (`ccc`) and Knaster's condition (Property K) together with product permanence, Cohen's partial order of finite partial functions without decidable-equality restrictions, the Rasiowa–Sikorski theorem, Martin's Axiom `MA(κ)`, Cohen's diagonalization refutation at the continuum `𝔠 = 2 ^ ℵ₀`, and the ZFC dichotomy between the Continuum Hypothesis `CH` (`𝔠 = ℵ₁`) and `MA(ℵ₁)`:

1. **Forcing preorders, compatibility, dense sets, generic filters, `ccc`, Knaster's condition, and `Forcing` bridges**: `Order.Compatible`, `Order.Incompatible`, `Order.IsForcingAntichain`, `Order.IsDenseSet` (with duality bridge `Order.isDenseSet_iff_isCofinal_ofDual` to `IsCofinal`), `Order.PFilter.IsGeneric` on `Order.PFilter`, `Order.HasCountableChainCondition`, and `Order.HasKnasterCondition` (at `[LE P]` generality), together with canonical bridge equivalences and conversions on `[Preorder P]` identifying them with `Forcing.Compat`, `IsAntichain Forcing.Compat`, `Forcing.IsDense`, `Forcing.HasCCC`, `Forcing.HasChainCondition P (Cardinal.aleph 1)`, and `Forcing.IsKnaster`.
2. **Countable preorders, the Knaster–`ccc` hierarchy, and product permanence**: every countable type with `[LE P]` satisfies `Order.HasKnasterCondition`, Knaster's condition unconditionally implies `Order.HasCountableChainCondition`, and `Order.HasKnasterCondition` is preserved under coordinatewise products `P × Q` of preorders (delegating to `Forcing.instIsKnasterProd` from `PaperLib.SetTheory.Forcing.ChainCondition`), yielding `ccc` for products of Knaster preorders in ZFC.
3. **Cohen finite partial functions without `[DecidableEq]`**: `Order.FinPartialFun I J` models finite partial assignments `p : I → Option J` with finite active domain `p.domSet = {i | (p i).isSome}`, ordered by reverse extension `q ≤ p`. Using the `[DecidableEq]`-free indexed `Δ`-system theorem `Set.exists_uncountable_pairwise_inter_eq_of_finite` and uncountable pigeonhole `Set.exists_uncountable_fiber_of_countable`, `Order.FinPartialFun I J` satisfies `Order.HasKnasterCondition` and `Order.HasCountableChainCondition` for every index type `I` and countable value type `J`.
4. **Rasiowa–Sikorski, Martin's Axiom, Cohen refutation at `𝔠`, and the `CH` vs. `MA(ℵ₁)` dichotomy**: `Order.exists_pfilter_isGeneric_of_countable` (delegating to `Forcing.exists_generic_pfilter`) constructs a `𝒟`-generic `Order.PFilter P` containing any prescribed condition `p₀ : P` for any countable family `𝒟` of downward-dense sets. We define `Cardinal.MartinsAxiom κ` (`MA(κ)`) and `Cardinal.ContinuumHypothesis` (`CH`), prove `MA(κ)` for all `κ ≤ ℵ₀` and monotonicity in `κ`, refute `MA(𝔠)` in ZFC via finite binary prefix forcing (`Cardinal.not_martinsAxiom_continuum`), and establish the sharp dichotomy between `CH` and `MA(ℵ₁)` together with `[Nontrivial]` uncountable positive and negative witnesses on `Order.FinPartialFun ℝ Bool` and `Order.DiscretePoset ℝ`.

**Main declarations**

- `Order.Compatible`, `Order.Incompatible`, `Order.IsForcingAntichain`, `Order.IsDenseSet`, `Order.isDenseSet_iff_isCofinal_ofDual`, `Order.PFilter.IsGeneric`, `Order.PFilter.compatible_of_mem`: forcing compatibility, strong antichains, downward-dense sets, and `𝒟`-generic order filters.
- `Order.HasCountableChainCondition`, `Order.HasKnasterCondition`, `Order.compatible_iff_forcingCompat`, `Order.isForcingAntichain_iff_isAntichain_forcingCompat`, `Order.isDenseSet_iff_forcingIsDense`, `Order.hasCountableChainCondition_iff_forcingHasCCC`, `Order.hasCountableChainCondition_iff_forcingHasChainCondition_aleph_one`, `Order.hasKnasterCondition_iff_forcingIsKnaster`, `Order.HasCountableChainCondition.toForcingHasCCC`, `Order.HasCountableChainCondition.ofForcingHasCCC`, `Order.HasKnasterCondition.toForcingIsKnaster`, `Order.HasKnasterCondition.ofForcingIsKnaster`, `Order.HasKnasterCondition.of_countable`, `Order.HasKnasterCondition.hasCountableChainCondition`, `Order.HasKnasterCondition.prod`, `Order.HasCountableChainCondition.prod_of_hasKnasterCondition`: the countable chain condition, Knaster's condition, canonical bridges to `PaperLib.SetTheory.Forcing.ChainCondition`, and product permanence.
- `Order.FinPartialFun`, `Order.FinPartialFun.domSet`, `Order.FinPartialFun.empty`, `Order.FinPartialFun.single`, `Order.compatible_finPartialFun_iff`, `Order.FinPartialFun.instHasKnasterCondition`, `Order.FinPartialFun.hasCountableChainCondition`, `Order.FinPartialFun.not_countable`: Cohen's poset of finite partial functions and its Knaster and `ccc` properties.
- `Order.exists_pfilter_isGeneric_of_countable`: the Rasiowa–Sikorski generic-filter theorem.
- `Cardinal.MartinsAxiom`, `Cardinal.MartinsAxiomFull`, `Cardinal.ContinuumHypothesis`, `Cardinal.continuumHypothesis_iff_continuum_eq_aleph_one`, `Cardinal.MartinsAxiom.mono`, `Cardinal.martinsAxiom_of_le_aleph0`, `Cardinal.martinsAxiom_aleph0`, `Cardinal.not_martinsAxiom_continuum`, `Cardinal.MartinsAxiom.lt_continuum`, `Cardinal.MartinsAxiom.aleph_one_lt_continuum`, `Cardinal.MartinsAxiom.not_continuumHypothesis`, `Cardinal.ContinuumHypothesis.not_martinsAxiom_aleph_one`, `Cardinal.ContinuumHypothesis.forall_lt_continuum_martinsAxiom`: Martin's Axiom, Cohen's ZFC refutation at `𝔠`, and the `CH` vs. `MA(ℵ₁)` dichotomy.
- `Order.DiscretePoset`, `Order.DiscretePoset.equiv`, `Order.DiscretePoset.not_hasCountableChainCondition`, `Order.DiscretePoset.not_hasKnasterCondition`, `Order.exists_nontrivial_uncountable_knaster_and_non_ccc`, `Cardinal.exists_martinsAxiom_and_not_martinsAxiom`: concrete `[Nontrivial]` positive and negative witnesses for chain conditions and `Cardinal.MartinsAxiom`.

**Literature-linked results**

- *theorem, exact match* — CCC and Knaster conditions, finite-partial-function posets (with Knaster instance), and Martin's Axiom MA(kappa) / full MA. (11 declarations; Martin & Solovay 1970; Fremlin 1984; Kunen 1980)
- *theorem, exact match* — Productivity of Knaster's property, CCC for finite-partial-function posets, Rasiowa-Sikorski generic filter lemma, basic properties and failure at continuum of MA(kappa), and MA(aleph_1) under not-CH. (9 declarations; Martin & Solovay 1970; Fremlin 1984; Tall 1974)

**Sources**: [Fremlin 1984](https://doi.org/10.1017/cbo9780511896972), *Consequences of Martin's Axiom*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*; [Tall 1974](https://doi.org/10.1016/0016-660x(74)90010-5), *The countable chain condition versus separability - applications of Martin's Axiom*


### Forcing $\omega_1$-Club Names, Stationary-Preserving Preorders, and Martin's Maximum

`PaperLib.SetTheory.BanachBiorthogonalConsistency.MartinsMaximum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/MartinsMaximum.lean) · 27 public theorems · 8 definitions · 946 lines

This module formalizes Foreman–Magidor–Shelah's forcing axiom **Martin's Maximum** ($\mathrm{MM}$), parameterized as $\mathrm{MM}(\kappa)$ (`Forcing.MartinsMaximumAt`) and $\mathrm{MM} = \mathrm{MM}(\aleph_1)$ (`Forcing.MartinsMaximum`), on top of an order-theoretic theory of forcing $\omega_1$-club names (`Forcing.IsForcingClubName`) and stationary-preserving preorders (`Forcing.PreservesStationaryOmegaOne`). We prove unconditionally in ZFC (formalized in Lean with standard axioms) that both ccc (`Order.HasCountableChainCondition`) and $\omega$-closed (`Forcing.IsOmegaClosed`) preorders preserve stationary subsets of $\omega_1$, exhibit `Forcing.BinaryTreeCond` as a `[Nontrivial]` positive witness and the countable Lévy collapse `Order.FinPartialFun ℕ (Set.Iio (ω_ 1))` as a negative witness, derive $\mathrm{MM}(\kappa) \implies \mathrm{MA}(\kappa)$ and $\mathrm{MM} \implies \neg\mathsf{CH} \land \aleph_2 \le 2^{\aleph_0} \land \neg\Diamond_{\omega_1}$, and establish the sharp ZFC cutoff $\mathrm{MM}(\kappa) \implies \kappa \le \aleph_1$ via $\neg\mathrm{MM}(2^{\aleph_0})$ and $\neg\mathrm{MM}(\aleph_2)$.

**Main declarations**

- `Forcing.IsForcingClubName`, `Forcing.isForcingClubName_def`, `Forcing.isForcingClubName_iff`, `Forcing.isForcingClubName_const_univ`, `Forcing.not_isForcingClubName_const_empty`: forcing $\omega_1$-club names with positive and negative witnesses.
- `Forcing.PreservesStationaryOmegaOne`, `Forcing.preservesStationaryOmegaOne_def`, `Forcing.preservesStationaryOmegaOne_iff`, `Order.HasCountableChainCondition.preservesStationaryOmegaOne`, `Forcing.instPreservesStationaryOmegaOneOfCCC`, `Forcing.IsOmegaClosed.preservesStationaryOmegaOne`, `Forcing.instPreservesStationaryOmegaOneOfIsOmegaClosed`, `Forcing.preservesStationaryOmegaOne_binaryTreeCond`, `Forcing.not_preservesStationaryOmegaOne_finPartialFun_nat_omega_one`: stationary-preserving forcing preorders, ccc and $\omega$-closed preservation, and `[Nontrivial]` witnesses.
- `Forcing.MartinsMaximumAt`, `Forcing.martinsMaximumAt_def`, `Forcing.martinsMaximumAt_iff`, `Forcing.MartinsMaximum`, `Forcing.martinsMaximum_def`, `Forcing.martinsMaximum_iff`, `Forcing.MartinsMaximumAt.mono`, `Forcing.martinsMaximumAt_of_le_aleph0`, `Forcing.martinsMaximumAt_aleph0`, `Forcing.MartinsMaximumAt.martinsAxiom`, `Forcing.MartinsMaximum.martinsAxiom_aleph_one`: Martin's Maximum, unconditional ZFC range $\kappa \le \aleph_0$, and $\mathrm{MM}(\kappa) \implies \mathrm{MA}(\kappa)$.
- `Forcing.MartinsMaximum.not_continuumHypothesis`, `Forcing.MartinsMaximum.aleph_two_le_continuum`, `Forcing.MartinsMaximum.not_hasDiamond_aleph_one`, `Forcing.not_martinsMaximumAt_continuum`, `Forcing.not_martinsMaximumAt_aleph_two`, `Forcing.MartinsMaximumAt.le_aleph_one`, `Forcing.martinsMaximumAt_aleph0_and_not_aleph_two_and_not_continuum`, `Forcing.exists_martinsMaximumAt_and_not_martinsMaximumAt`: combinatorial consequences of $\mathrm{MM}$, sharp ZFC cutoff $\kappa \le \aleph_1$, and concrete ZFC witnesses.

**Literature-linked results**

- *theorem, exact match* — Stationary-omega_1 preservation and Foreman-Magidor-Shelah Martin's Maximum (MM(kappa) and MM). (4 declarations; Foreman, Magidor & Shelah 1988; Shelah 1987)
- *theorem, exact match* — Stationary preservation by CCC and omega-closed forcing, MM -> MA(aleph_1), 2^aleph_0 >= aleph_2, failure of Diamond(omega_1), and sharpness at aleph_2. (9 declarations; Foreman, Magidor & Shelah 1988; Shelah 1987)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415), *Martin's Maximum, Saturated Ideals, and Non-Regular Ultrafilters. Part I*; [Shelah 1987](https://doi.org/10.2307/2274385), *Semiproper forcing axiom implies Martin maximum but not PFA+*


### Norm-Dense Dirac Span in the Dual of `C(K, ℝ)` for Scattered Compacta

`PaperLib.SetTheory.BanachBiorthogonalConsistency.ScatteredDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/ScatteredDual.lean) · 1 public theorems · 5 definitions · 672 lines

This module proves Rudin's atomic dual theorem for compact Hausdorff scattered spaces without requiring measure-theoretic Riesz–Markov–Kakutani machinery: for every compact Hausdorff scattered space `K : Type u`, the real linear span of the Dirac point-evaluation functionals `ContinuousMap.evalCLM ℝ x : StrongDual ℝ C(K, ℝ)` (`x : K`) is norm-dense in `StrongDual ℝ C(K, ℝ)`.

**Main declarations**

- `ContinuousMap.topologicalClosure_span_range_evalCLM_of_isScatteredSpace`

**Literature-linked results**

- *theorem, exact match* — Rudin's theorem: for a compact Hausdorff scattered space K, the linear span of point evaluation functionals delta_x is norm-dense in C(K)^*. (1 declaration; Rudin 1957; Hájek, Santalucía, Vanderwerff & Zizler 2007)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; Albiac & Kalton 2016, *Topics in Banach Space Theory*; [Rudin 1957](https://doi.org/10.1090/s0002-9939-1957-0085475-7), *Continuous Functions on Compact Spaces Without Perfect Subsets*


### Scattered Spaces, Semibiorthogonal Systems, and Kunen Compacta

`PaperLib.SetTheory.BanachBiorthogonalConsistency.Semibiorthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/Semibiorthogonal.lean) · 54 public theorems · 4 definitions · 872 lines

This module develops the topological, functional-analytic, and cardinal-invariant (in Lean with standard axioms) infrastructure bridging scattered compacta, semibiorthogonal and almost-biorthogonal systems, and Kunen compacta:

1. **Scattered topological spaces**: we define `TopologicalSpace.IsScatteredSpace` (every nonempty subset has an isolated point in its subspace topology), prove stability under discrete topologies, topological embeddings, homeomorphisms, and one-point compactifications of discrete spaces, show that nonempty spaces without isolated points are non-scattered, and exhibit concrete positive (`Fin 2`, `OnePoint ℕ`) and negative (`[0, 1]`) witnesses.
2. **Semibiorthogonal and almost-biorthogonal systems**: we define `NormedSpace.IsSemibiorthogonal` (half-biorthogonal real systems with $f_i(x_j) \ge 0$ for $i < j$) and `NormedSpace.IsAlmostBiorthogonal` ($f_i(x_i) = 1$ and $\|f_i(x_j)\| < \varepsilon$ for $i \ne j$), prove that linearly ordered half-biorthogonal and semibiorthogonal systems as well as $\varepsilon$-almost-biorthogonal systems with $\varepsilon < 1$ are countable in every separable normed space, and provide concrete separation witnesses on $\mathbb{R}^2$.
3. **Cardinal-invariant bridges**: we connect `SeparableSpace`, `IsHereditarilySeparable`, `SecondCountableTopology`, and `MetrizableSpace` to `topologicalDensity`, `hereditaryDensity`, and `topologicalWeight`, specialize the Stone–Weierstrass equality $d(C(K, \mathbb{R})) = w(K)$, and prove $d(C(K, \mathbb{R})^*) = \#K$ for every infinite compact Hausdorff space $K$ whose Dirac functionals have norm-dense real linear span.
4. **Kunen compactum predicate and structural consequences (under standard Lean axioms)**: we define `ContinuousMap.IsKunenCompactum` and derive its consequences under standard Lean axioms ($d(C(K, \mathbb{R})) = d(C(K, \mathbb{R})^*) = \aleph_1$, nonseparability of $C(K, \mathbb{R})$, non-metrizability of $K$, $hd(K^n) \le \aleph_0$, countability of every continuous biorthogonal system in $C(K, \mathbb{R})$, and existence of an $\omega_1$-indexed semibiorthogonal Dirac system) along with negative witnesses on second-countable spaces, $[0, 1]$, and `Fin 2`.
5. **Base-case and sharpness witnesses for $d(C(K, \mathbb{R})) > \aleph_1$**: on the one-point compactification $K = \mathrm{OnePoint}(\omega_2)$ of the discrete space $\omega_2$ we prove $\aleph_1 < d(C(K, \mathbb{R}))$ and construct an explicit $\omega_1$-indexed semibiorthogonal Dirac system in ZFC, contrasted with $d(C([0, 1], \mathbb{R})) \le \aleph_0$ and the absence of any $\omega_1$-indexed semibiorthogonal system in $C([0, 1], \mathbb{R})$.

**Main declarations**

- `TopologicalSpace.IsScatteredSpace`, `TopologicalSpace.IsScatteredSpace.of_discreteTopology`, `Topology.IsEmbedding.isScatteredSpace`, `Homeomorph.isScatteredSpace_iff`, `TopologicalSpace.isScatteredSpace_onePoint_of_discreteTopology`, `TopologicalSpace.not_isScatteredSpace_of_perfect_nonempty`, `TopologicalSpace.not_isScatteredSpace_unitInterval`
- `NormedSpace.IsSemibiorthogonal`, `NormedSpace.IsBiorthogonal.isSemibiorthogonal`, `NormedSpace.IsSemibiorthogonal.comp_strictMono`, `NormedSpace.IsHalfBiorthogonal.countable_of_separableSpace`, `NormedSpace.IsSemibiorthogonal.countable_of_separableSpace`
- `NormedSpace.IsAlmostBiorthogonal`, `NormedSpace.IsBiorthogonal.isAlmostBiorthogonal`, `NormedSpace.IsAlmostBiorthogonal.countable_of_separableSpace`
- `TopologicalSpace.separableSpace_iff_topologicalDensity_le_aleph0`, `TopologicalSpace.aleph_one_le_topologicalDensity_iff_not_separableSpace`, `TopologicalSpace.isHereditarilySeparable_iff_hereditaryDensity_le_aleph0`, `TopologicalSpace.not_secondCountableTopology_of_aleph0_lt_topologicalWeight`, `TopologicalSpace.not_metrizableSpace_of_compact_aleph0_lt_topologicalWeight`, `ContinuousMap.topologicalDensity_strongDual_eq_mk_of_diracSpan_dense`
- `ContinuousMap.IsKunenCompactum`, `ContinuousMap.IsKunenCompactum.topologicalDensity_continuousMap`, `ContinuousMap.IsKunenCompactum.topologicalDensity_strongDual`, `ContinuousMap.IsKunenCompactum.not_separableSpace_continuousMap`, `ContinuousMap.IsKunenCompactum.not_metrizableSpace`, `ContinuousMap.IsKunenCompactum.hereditaryDensity_pi_le_aleph0`, `ContinuousMap.IsKunenCompactum.countable_of_isBiorthogonal`, `ContinuousMap.IsKunenCompactum.exists_omega_one_isSemibiorthogonal`, `ContinuousMap.not_isKunenCompactum_of_secondCountable`
- `ContinuousMap.aleph_one_lt_topologicalDensity_onePoint_omega_two`, `ContinuousMap.exists_omega_one_isSemibiorthogonal_onePoint_omega_two`, `ContinuousMap.topologicalDensity_continuousMap_unitInterval_le_aleph0`, `ContinuousMap.not_exists_omega_one_isSemibiorthogonal_unitInterval`

**Literature-linked results**

- *theorem, exact match* — Scattered topological spaces, semibiorthogonal and almost-biorthogonal systems in Banach spaces, and Kunen compacta (non-metrizable compacta with hereditarily separable finite powers). (4 declarations; Rudin 1957; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)
- *theorem, exact match* — Countability of semibiorthogonal/almost-biorthogonal systems in separable spaces, nonseparability and biorthogonal-countability vs semibiorthogonal-omega_1 behavior of Kunen compacta, and C([0,1]) vs C(omega_2+1) witnesses. (8 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006; Kunen 1981; Rudin 1957)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*; [Rudin 1957](https://doi.org/10.1090/s0002-9939-1957-0085475-7), *Continuous Functions on Compact Spaces Without Perfect Subsets*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*; [Kunen 1981](https://doi.org/10.1016/0166-8641(81)90006-7), *A compact L-space under CH*


### Irredundant Boolean Families, Stone Nice-Biorthogonal Transfer, and Spectral Weight

`PaperLib.SetTheory.BanachBiorthogonalConsistency.StoneIrredundance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/StoneIrredundance.lean) · 30 public theorems · 4 definitions · 712 lines

This module develops irredundant families in Boolean algebras, continuous clopen indicators and ultrafilter separation on Stone spectra, the Stone-duality transfer from irredundant Boolean families to `(1, 2)`-bounded biorthogonal systems of clopen indicators and Dirac differences on `C(StoneSpectrum B, ℝ)` and `C(K, ℝ)`, exact topological weight and second-countability characterizations for Stone spaces, and base-case and sharpness witnesses (in Lean with standard axioms):

1. **Irredundant families in Boolean algebras (`BooleanAlgebra.IsIrredundant`)**: an indexed family `a : ι → B` is irredundant if no `a i` belongs to the Boolean subalgebra generated by `{a j | j ≠ i}`. Irredundant families are injective, omit `⊥` and `⊤`, pull back along injections, and are countable whenever `B` is countable (in particular, no countable Boolean algebra admits an `ω₁`-indexed irredundant family).
2. **Clopen indicators, ultrafilter separation, and Stone nice-biorthogonal transfer**: every `a : B` defines a continuous clopen indicator `StoneSpectrum.clopenIndicator a` of norm at most `1` (and norm `1` whenever `a ≠ ⊥`). Whenever `b ∉ S` for a `BooleanSubalgebra B`, prime filter extension separates `b` by ultrafilters `x, y : StoneSpectrum B` agreeing on all of `S` with `b ∈ x` and `b ∉ y`. Applying this to each coordinate of an irredundant family `a : ι → B` produces points `x, y : ι → StoneSpectrum B` such that `clopenIndicator (a i)` and `evalCLM ℝ (x i) - evalCLM ℝ (y i)` form a `(1, 2)`-bounded biorthogonal system in `C(StoneSpectrum B, ℝ)`. Pulling back along `StoneSpectrum.evalContinuousMap K` and lifting via `StoneSpectrum.evalPoint_surjective` transfers irredundant clopen families on any compact space `K` to `(1, 2)`-bounded biorthogonal systems in `C(K, ℝ)`.
3. **Topological weight and second-countability of Stone spaces**: for every Boolean algebra `B`, `topologicalWeight (StoneSpectrum B) ≤ #B`, with equality `topologicalWeight (StoneSpectrum B) = #B` whenever `B` is infinite (by compactness, every basic clopen is a finite union from any basis). Moreover, `StoneSpectrum B` is second-countable if and only if `B` is countable; consequently, every non-second-countable compact Hausdorff totally disconnected space `K` has uncountably many clopen subsets.
4. **Base-case and sharpness witnesses (under standard Lean axioms)**: on every infinite type `α`, singletons `fun x ↦ ({x} : Set α)` are irredundant (certified via finite/cofinite Boolean subalgebras omitting each singleton), yielding an `ω₁`-indexed irredundant family on `Set (Set.Iio ω₁)` and an `ω₁`-indexed `(1, 2)`-bounded (in Lean with standard axioms) biorthogonal system on its Stone space, alongside finite `[Nontrivial]` positive and negative witnesses on `Set (Fin 3)` and sharpness counterexamples on `Set (Fin 2)`.

**Main declarations**

- `BooleanAlgebra.IsIrredundant`, `BooleanAlgebra.isIrredundant_def`, `BooleanAlgebra.isIrredundant_iff`, `BooleanAlgebra.IsIrredundant.injective`, `BooleanAlgebra.IsIrredundant.comp_injective`, `BooleanAlgebra.IsIrredundant.ne_bot`, `BooleanAlgebra.IsIrredundant.ne_top`, `BooleanAlgebra.IsIrredundant.countable_of_countable`, `BooleanAlgebra.not_exists_omega_one_isIrredundant_of_countable`
- `StoneSpectrum.clopenIndicator`, `StoneSpectrum.clopenIndicator_def`, `StoneSpectrum.clopenIndicator_apply_of_mem`, `StoneSpectrum.clopenIndicator_apply_of_notMem`, `StoneSpectrum.norm_clopenIndicator_le_one`, `StoneSpectrum.norm_clopenIndicator_eq_one_of_ne_bot`, `StoneSpectrum.clopenIndicator_bot`, `StoneSpectrum.clopenIndicator_top`
- `StoneSpectrum.exists_separating_of_notMem_booleanSubalgebra`, `StoneSpectrum.exists_separating_of_notMem_booleanSubalgebra_closure`
- `BooleanAlgebra.IsIrredundant.exists_nice_biorthogonal_stoneSpectrum`, `BooleanAlgebra.IsIrredundant.exists_isBoundedBiorthogonal_continuousMap_of_clopens`
- `StoneSpectrum.topologicalWeight_le_mk`, `StoneSpectrum.topologicalWeight_eq_mk`, `StoneSpectrum.secondCountableTopology_iff_countable`, `StoneSpectrum.uncountable_clopens_of_not_secondCountable`
- `BooleanAlgebra.isIrredundant_singleton`, `BooleanAlgebra.exists_isIrredundant_set_fin_three`, `BooleanAlgebra.exists_not_isIrredundant_set_fin_three`, `BooleanAlgebra.exists_omega_one_isIrredundant_set_omega_one`, `StoneSpectrum.exists_omega_one_isBoundedBiorthogonal_set_omega_one`, `BooleanAlgebra.not_exists_omega_one_isIrredundant_set_fin_two`, `StoneSpectrum.topologicalWeight_set_fin_two_lt_mk`

**Literature-linked results**

- *theorem, exact match* — Irredundant subsets of Boolean algebras and clopen indicator functions on the Stone spectrum. (2 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)
- *theorem, exact match* — Conversion from uncountable Boolean irredundant families to bounded biorthogonal systems in C(Stone(B)) and weight vs cardinality on Stone spectra. (5 declarations; Hájek, Santalucía, Vanderwerff & Zizler 2007; Todorčević 2006)

**Sources**: [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*; [Handbook of Boolean Algebras 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*


### Todorcevic's `MA(ℵ₁)` Boolean Irredundance Dichotomy, Free Sequences, and Malykhin–Arhangel'skii

`PaperLib.SetTheory.BanachBiorthogonalConsistency.TodorcevicIrredundant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/TodorcevicIrredundant.lean) · 8 public theorems · 5 definitions · 861 lines

This module proves Todorcevic's `MA(ℵ₁)` theorem that every uncountable Boolean algebra admits an `ω₁`-indexed irredundant family, via the countable-tightness / free-sequence dichotomy:

1. **Countable-ordinal helpers and half-irredundant `ω₁`-sequences**: for any uncountable Boolean algebra `B : Type u`, transfinite recursion along `Ω₁ = (Ordinal.omega 1 : Ordinal.{u}).ToType` combined with ultrafilter separation over generated Boolean subalgebras produces `b : Ω₁ → B` and `x, y : Ω₁ → StoneSpectrum B` with `b α ∈ x α`, `b α ∉ y α`, and `b β ∈ x α ↔ b β ∈ y α` for all `β < α`.
2. **Free sequences, Malykhin's product theorem, and Arhangel'skii's equivalence**: we define `TopologicalSpace.IsFreeSequence`, show that a compact space admitting an `ω₁`-free sequence fails `TopologicalSpace.IsCountablyTight`, prove Malykhin's theorem that countable tightness is preserved under finite products of compact Hausdorff spaces, prove Arhangel'skii's theorem that failure of countable tightness in a compact Hausdorff space yields an `ω₁`-free sequence, and convert any `ω₁`-free sequence in `StoneSpectrum B` into an `ω₁`-irredundant family in `B` by compact clopen separation.
3. **Forcing poset dichotomy (`ccc` vs. non-`ccc`)**: defining the reverse-inclusion forcing poset `P` of finite subsets of `Ω₁` on which `(x α, y α)` agrees on `b β` for `α < β`, either `P` is `ccc`—in which case `MA(ℵ₁)` below a suitable condition yields a cofinal generic subset of `Ω₁` supporting an irredundant family—or `P` has an uncountable antichain, from which Shanin's `Δ`-system lemma produces an `ω₁`-free sequence in a finite power `(StoneSpectrum B × StoneSpectrum B)^n`, whence Malykhin and Arhangel'skii produce an `ω₁`-free sequence in `StoneSpectrum B` and thus an `ω₁`-irredundant family in `B`.

**Main declarations**

- `TopologicalSpace.IsFreeSequence`, `TopologicalSpace.isFreeSequence_def`, `TopologicalSpace.isFreeSequence_iff`
- `TopologicalSpace.IsFreeSequence.not_isCountablyTight`
- `TopologicalSpace.IsCountablyTight.prod`, `TopologicalSpace.IsCountablyTight.pi_fin`
- `TopologicalSpace.exists_omega_one_isFreeSequence_of_not_isCountablyTight`
- `StoneSpectrum.exists_omega_one_isIrredundant_of_isFreeSequence`
- `BooleanAlgebra.exists_omega_one_isIrredundant_or_isFreeSequence_pi_of_ma_aleph_one`

**Literature-linked results**

- *theorem, exact match* — Free sequences in topological spaces. (1 declaration; Arkhangel'skii 1978; Arkhangel'skii 1992; Juhász & Szentmiklóssy 1992)
- *theorem, exact match* — Arhangel'skii's equivalence between uncountable tightness and omega_1 free sequences in compacta, stability of countable tightness under finite products, and Todorcevic's irredundant-family construction from free sequences / MA(aleph_1). (6 declarations; Arkhangel'skii 1978; Arkhangel'skii 1992; Todorčević 2006; Todorčević 1989)

**Sources**: [Todorčević 1989](https://doi.org/10.1090/conm/084), *Partition Problems in Topology*; [Arkhangel'skii 1992](https://doi.org/10.1007/978-94-011-2598-7), *Topological Function Spaces*; [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Arkhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *STRUCTURE AND CLASSIFICATION OF TOPOLOGICAL SPACES AND CARDINAL INVARIANTS*; [Juhász & Szentmiklóssy 1992](https://doi.org/10.1090/s0002-9939-1992-1137223-8), *Convergent Free Sequences in Compact Spaces*; [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7), *Biorthogonal systems and quotient spaces via baire category methods*


