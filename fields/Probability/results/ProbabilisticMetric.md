# Probabilistic Metric

Area `PaperLib.Probability.ProbabilisticMetric` of DeepMind's PaperLib: 10 modules, 349 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Archimedean` | 24 | Archimedean T-Conorms, Ordered-Monoid Isomorphisms, and Dyadic Representation |
| `CanonicalDistributions` | 36 | Canonical Distance Distribution Functions and Quasi-Inverses |
| `DistanceDistribution` | 22 | Distance Distribution Functions and Complete Lattice Structure |
| `IdempotentBlock` | 66 | Iterated Powers, Idempotent Enclosures, and Ordinal-Sum Splitting |
| `LingMostertShields` | 8 | Ling–Mostert–Shields Block Classification and Characterization of `(LS)` / `(LCS)` |
| `SibleyMetric` | 18 | Sibley's Modified Lévy Metric on Distance Distribution Functions |
| `TConormDuality` | 57 | Exponential–Logarithmic Duality and Canonical Triangular Conorms on `[0, ∞]` |
| `TNorm` | 64 | Triangular Pre-Operations, Left-Continuity Classes, and Triangular Conorms |
| `TriangleConvolution` | 12 | Sufficiency and Continuity Criteria for Supremum Convolutions |
| `TriangleFunction` | 42 | Triangle Functions, Pullback Transport, and Supremum Convolution Basics |

### Archimedean T-Conorms, Ordered-Monoid Isomorphisms, and Dyadic Representation

`PaperLib.Probability.ProbabilisticMetric.Archimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/Archimedean.lean) · 24 public theorems · 7 definitions · 662 lines

This module defines Archimedean triangular conorms (`ProbabilityTheory.IsArchimedeanTConorm`) on `ℝ≥0∞`, characterizes them via absence of nontrivial idempotents (`idempotentSet L = {0, ⊤}`) and strict diagonal growth `x < L x x` on `(0, ⊤)`, establishes strict cancellation (`IsTConorm.strictMono_left_of_lt_top`) when the upper value is finite, develops ordered-operation isomorphisms (`IsOrderedOpIso` and `OrderedOpIso`), and proves the Ling–Mostert–Shields representation theorem for continuous Archimedean t-conorms on `ℝ≥0∞` (isomorphic either to `(ℝ≥0∞, tconormAdd)` or to `(I, ⇑SNorm.lukasiewicz)` / `(ℝ≥0∞, tconormLukasiewicz)`).

**Main declarations**

- `ProbabilityTheory.IsArchimedeanTConorm`, `ProbabilityTheory.isArchimedeanTConorm_iff_idempotentSet_eq`, `ProbabilityTheory.isArchimedeanTConorm_iff_forall_not_isIdempotentElem`, `ProbabilityTheory.isArchimedeanTConorm_iff_lt_diag`, `ProbabilityTheory.tendsto_tconormIter_top_of_isArchimedean`, `ProbabilityTheory.IsTConorm.strictMono_left_of_lt_top`, `ProbabilityTheory.IsTConorm.strictMono_right_of_lt_top`: Archimedean t-conorms and strict cancellation.
- `ProbabilityTheory.IsOrderedOpIso`, `ProbabilityTheory.OrderedOpIso`, `ProbabilityTheory.isOrderedOpIso_truncAddIsoLukasiewicz`, `ProbabilityTheory.orderedOpIso_snormLukasiewicz_tconormLukasiewicz`: ordered-monoid isomorphisms.
- `ProbabilityTheory.ling_mostert_shields_archimedean`, `ProbabilityTheory.ling_mostert_shields_archimedean_lukasiewicz`, `ProbabilityTheory.orderedOpIso_tconormAdd_iff_forall_lt_top`, `ProbabilityTheory.orderedOpIso_snormLukasiewicz_iff_exists_eq_top`, `ProbabilityTheory.orderedOpIso_tconormLukasiewicz_iff_exists_eq_top`: Ling–Mostert–Shields classification for continuous Archimedean t-conorms.

**Literature-linked results**

- *theorem, exact match* — Proves the Archimedean Ling-Mostert-Shields representation theorem classifying continuous Archimedean t-conorms up to ordered isomorphism. (24 declarations; Ling 2022; Mostert & Shields 1957; Menger 1942)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Ling 2022](https://doi.org/10.5486/pmd.1965.12.1-4.19), *Representation of associative functions*; [Mostert & Shields 1957](https://doi.org/10.2307/1969668), *On the Structure of Semigroups on a Compact Manifold With Boundary*; [Menger 1942](https://doi.org/10.1073/pnas.28.12.535), *Statistical Metrics*


### Canonical Distance Distribution Functions and Quasi-Inverses

`PaperLib.Probability.ProbabilisticMetric.CanonicalDistributions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/CanonicalDistributions.lean) · 36 public theorems · 4 definitions · 517 lines

This module constructs and analyzes the standard families of elements in $\Delta^+$ (`ProbabilityTheory.DistanceDistributionFun`):

1. Unit step distributions $\varepsilon_r$ (`DistanceDistributionFun.step`) and their order-reversing complete lattice embedding $[0, \infty] \hookrightarrow \Delta^+$;
2. Interior-constant distributions $V_p$ (`DistanceDistributionFun.constInterior`) and their order-preserving complete lattice embedding $[0, 1] \hookrightarrow \Delta^+$;
3. Piecewise-linear ramp distributions $R_{a, p}$ (`DistanceDistributionFun.ramp`);
4. Left-continuous quasi-inverses $f^\wedge$ (`DistanceDistributionFun.quasiInv`).

**Main declarations**

- `ProbabilityTheory.DistanceDistributionFun.step`, `ProbabilityTheory.DistanceDistributionFun.step_injective`, `ProbabilityTheory.DistanceDistributionFun.step_antitone`, `ProbabilityTheory.DistanceDistributionFun.step_le_step_iff`, `ProbabilityTheory.DistanceDistributionFun.step_sSup`, `ProbabilityTheory.DistanceDistributionFun.step_sInf`, `ProbabilityTheory.DistanceDistributionFun.step_iSup`, `ProbabilityTheory.DistanceDistributionFun.step_iInf`: unit step distributions $\varepsilon_r$ and their order-reversing complete lattice embedding $[0, \infty] \hookrightarrow \Delta^+$.
- `ProbabilityTheory.DistanceDistributionFun.constInterior`, `ProbabilityTheory.DistanceDistributionFun.constInterior_injective`, `ProbabilityTheory.DistanceDistributionFun.constInterior_monotone`, `ProbabilityTheory.DistanceDistributionFun.constInterior_le_constInterior_iff`, `ProbabilityTheory.DistanceDistributionFun.constInterior_sSup`, `ProbabilityTheory.DistanceDistributionFun.constInterior_sInf`, `ProbabilityTheory.DistanceDistributionFun.constInterior_iSup`, `ProbabilityTheory.DistanceDistributionFun.constInterior_iInf`, `ProbabilityTheory.DistanceDistributionFun.constInterior_one_eq_step_zero`, `ProbabilityTheory.DistanceDistributionFun.constInterior_zero_eq_step_top`: interior-constant distributions $V_p$ and their order-preserving complete lattice embedding $[0, 1] \hookrightarrow \Delta^+$.
- `ProbabilityTheory.DistanceDistributionFun.ramp`: piecewise-linear ramp distributions connecting $0$ to $p$ over $[0, a]$.
- `ProbabilityTheory.DistanceDistributionFun.quasiInv`: left-continuous quasi-inverse $f^\wedge(y) = \sup \{t \in [0, \infty] \mid f(t) < y\}$.

**Literature-linked results**

- *theorem, close match* — Proves injectivity, monotonicity, extreme-value limits, and Galois inequalities for canonical distance distributions and quasi-inverses. (36 declarations; Schweizer 1975; Sibley 1971; Menger 1942)

**Sources**: [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer 1975](https://doi.org/10.1007/bf01834043), *Multiplications on the space of probability distribution functions*; [Sibley 1971](https://doi.org/10.1216/rmj-1971-1-3-427), *A metric for weak convergence of distribution functions*; [Menger 1942](https://doi.org/10.1073/pnas.28.12.535), *Statistical Metrics*


### Distance Distribution Functions and Complete Lattice Structure

`PaperLib.Probability.ProbabilisticMetric.DistanceDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/DistanceDistribution.lean) · 22 public theorems · 2 definitions · 349 lines

This module defines the space $\Delta^+$ (`ProbabilityTheory.DistanceDistributionFun`) of distance distribution functions on $[0, \infty]$ taking values in $[0, 1]$, characterizes left-continuity on $(0, \infty)$ via the left-supremum identity $f(x) = \sup_{t < x} f(t)$, and establishes the complete lattice structure on $\Delta^+$ under the pointwise order.

**Main declarations**

- `ProbabilityTheory.continuousWithinAt_Iio_iff_eq_iSup_lt`: equivalence between left-continuity and the left-supremum identity $f(x) = \sup_{t < x} f(t)$ on $(0, \infty)$.
- `ProbabilityTheory.DistanceDistributionFun`: bundled monotone functions $f : [0, \infty] \to [0, 1]$ with $f(0) = 0$, $f(\infty) = 1$, and left-continuity on $(0, \infty)$.
- `ProbabilityTheory.DistanceDistributionFun.apply_eq_iSup_lt`, `ProbabilityTheory.DistanceDistributionFun.ofISupLt`: left-supremum characterization and constructor for $\Delta^+$.
- `ProbabilityTheory.DistanceDistributionFun.instPartialOrder`, `ProbabilityTheory.DistanceDistributionFun.instCompleteLattice`: complete lattice structure on $\Delta^+$ under the pointwise order, with pointwise binary lattice operations and arbitrary suprema, and left-continuous regularization for arbitrary infima.

**Literature-linked results**

- *theorem, exact match* — Establishes left-continuity characterizations and complete lattice axioms for distance distribution functions. (22 declarations; Schweizer 1975; Sibley 1971; Menger 1942)

**Sources**: [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer 1975](https://doi.org/10.1007/bf01834043), *Multiplications on the space of probability distribution functions*; [Sibley 1971](https://doi.org/10.1216/rmj-1971-1-3-427), *A metric for weak convergence of distribution functions*; [Menger 1942](https://doi.org/10.1073/pnas.28.12.535), *Statistical Metrics*


### Iterated Powers, Idempotent Enclosures, and Ordinal-Sum Splitting

`PaperLib.Probability.ProbabilisticMetric.IdempotentBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/IdempotentBlock.lean) · 66 public theorems · 10 definitions · 563 lines

This module develops iterated powers `x^{(n)}_L` and `x^{(n)}_T` of triangular conorms on `ℝ≥0∞` and triangular norms on `unitInterval` together with their exponential–logarithmic duality, idempotent elements `E(S)` and closedness of `E(S)` for jointly continuous operations, lower and upper idempotent enclosures `a_x` and `b_x` on `ℝ≥0∞` and `unitInterval`, ordinal-sum splitting `L(u, v) = max u v` across idempotents, and restrictions `tconormRestrict` and `tnormRestrict` onto idempotent intervals `[a, b]`.

**Main declarations**

- `ProbabilityTheory.tconormIter`, `ProbabilityTheory.tnormIter`, `ProbabilityTheory.negLogUnit_tnormIter`, `ProbabilityTheory.expNegUnit_tconormIter`: iterated powers and duality.
- `ProbabilityTheory.IsIdempotentElem`, `ProbabilityTheory.idempotentSet`, `ProbabilityTheory.isClosed_idempotentSet`: idempotents and closedness.
- `ProbabilityTheory.lowerIdempotent`, `ProbabilityTheory.upperIdempotent`, `ProbabilityTheory.tnormLowerIdempotent`, `ProbabilityTheory.tnormUpperIdempotent`: idempotent enclosures in `ℝ≥0∞` and `unitInterval`.
- `ProbabilityTheory.IsTConorm.eq_max_of_le_idempotent_le`, `ProbabilityTheory.IsTConorm.exists_idempotent_between_or_mem_Ioo`, `ProbabilityTheory.IsTConorm.eq_max_of_not_same_interval`, `ProbabilityTheory.tconormRestrict`, `ProbabilityTheory.tnormRestrict`: ordinal-sum splitting and restrictions onto `Set.Icc a b`.

**Literature-linked results**

- *theorem, exact match* — Proves closedness of idempotent sets, convergence of iterated powers within blocks, and ordinal-sum splitting properties. (66 declarations; Mostert & Shields 1957; Ling 2022)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Mostert & Shields 1957](https://doi.org/10.2307/1969668), *On the Structure of Semigroups on a Compact Manifold With Boundary*; [Ling 2022](https://doi.org/10.5486/pmd.1965.12.1-4.19), *Representation of associative functions*


### Ling–Mostert–Shields Block Classification and Characterization of `(LS)` / `(LCS)`

`PaperLib.Probability.ProbabilisticMetric.LingMostertShields` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/LingMostertShields.lean) · 8 public theorems · 6 definitions · 454 lines

This module extends the Archimedean Ling–Mostert–Shields theorem to arbitrary continuous triangular conorms `L` on `ℝ≥0∞` and continuous triangular norms `T` on `unitInterval` by restricting to non-idempotent complementary blocks `(a_x, b_x)`, and characterizes conditions `(LS)` and `(LCS)` in terms of ordered-monoid isomorphisms of blocks with `(ℝ≥0∞, tconormAdd)`.

**Main declarations**

- `ProbabilityTheory.ling_mostert_shields_block`, `ProbabilityTheory.ling_mostert_shields_block_lukasiewicz`: classification of non-idempotent blocks `[a_x, b_x]` of a continuous t-conorm `L` on `ℝ≥0∞` as isomorphic either to `(ℝ≥0∞, tconormAdd)` or to `(I, ⇑SNorm.lukasiewicz)` / `(ℝ≥0∞, tconormLukasiewicz)`.
- `ProbabilityTheory.ling_mostert_shields_tnorm_block`, `ProbabilityTheory.ling_mostert_shields_tnorm`: dual classification of non-idempotent blocks and global Archimedean continuous t-norms on `unitInterval` as isomorphic either to `(I, ⇑TNorm.product)` or to `(I, ⇑TNorm.lukasiewicz)`.
- `ProbabilityTheory.satisfiesLCS_of_isArchimedeanTConorm`, `ProbabilityTheory.satisfiesLS_iff_orderedOpIso_tconormAdd_of_isArchimedean`, `ProbabilityTheory.satisfiesLS_iff_forall_block_orderedOpIso_tconormAdd`, `ProbabilityTheory.satisfiesLCS_iff_forall_block_orderedOpIso_tconormAdd`: characterization of conditions `(LS)` and `(LCS)` via additive blocks.

**Literature-linked results**

- *theorem, exact match* — Proves block-level and global Ling-Mostert-Shields classification theorems for continuous t-norms and t-conorms and characterizes (LS) and (LCS). (8 declarations; Ling 2022; Mostert & Shields 1957; Moynihan 1978)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Ling 2022](https://doi.org/10.5486/pmd.1965.12.1-4.19), *Representation of associative functions*; [Mostert & Shields 1957](https://doi.org/10.2307/1969668), *On the Structure of Semigroups on a Compact Manifold With Boundary*; [Moynihan 1978](https://doi.org/10.1007/bf01818536), *On tau-T semigroups of probability distribution functions II*


### Sibley's Modified Lévy Metric on Distance Distribution Functions

`PaperLib.Probability.ProbabilisticMetric.SibleyMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/SibleyMetric.lean) · 18 public theorems · 2 definitions · 733 lines

This module constructs Sibley's modified Lévy distance $d_L$ (`ProbabilityTheory.DistanceDistributionFun.sibleyDist`) on $\Delta^+$ (`ProbabilityTheory.DistanceDistributionFun`), equips $\Delta^+$ with the induced `MetricSpace` structure, characterizes convergence in $(\Delta^+, d_L)$ as pointwise convergence at all interior continuity points of the limit (`tendsto_dist_iff_forall_continuousAt`), proves that $p \mapsto V_p$ (`constInterior`) is an isometric embedding $[0, 1] \hookrightarrow \Delta^+$, and computes exact distances between unit steps $\varepsilon_r$ to prove that $r \mapsto \varepsilon_r$ (`step`) is a closed topological embedding $[0, \infty] \hookrightarrow \Delta^+$.

**Main declarations**

- `ProbabilityTheory.DistanceDistributionFun.sibleyDist`, `ProbabilityTheory.DistanceDistributionFun.instMetricSpace`, `ProbabilityTheory.DistanceDistributionFun.sibleyDist_le_of_forall`, `ProbabilityTheory.DistanceDistributionFun.apply_le_of_sibleyDist_lt`: Sibley's modified Lévy metric $d_L$ on $\Delta^+$.
- `ProbabilityTheory.DistanceDistributionFun.tendsto_dist_iff_forall_continuousAt`: convergence in $(\Delta^+, d_L)$ is equivalent to pointwise convergence at every interior continuity point of the limit.
- `ProbabilityTheory.DistanceDistributionFun.dist_constInterior`, `ProbabilityTheory.DistanceDistributionFun.isometry_constInterior`: isometric embedding $[0, 1] \hookrightarrow (\Delta^+, d_L)$ via $V_p$.
- `ProbabilityTheory.DistanceDistributionFun.dist_step_of_le`, `ProbabilityTheory.DistanceDistributionFun.dist_step_top`, `ProbabilityTheory.DistanceDistributionFun.continuous_step`, `ProbabilityTheory.DistanceDistributionFun.isClosedEmbedding_step`, `ProbabilityTheory.DistanceDistributionFun.isEmbedding_step`: exact distances between unit steps $\varepsilon_r$ and closed topological embedding $[0, \infty] \hookrightarrow (\Delta^+, d_L)$.

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity, symmetry, the triangle inequality, separation, and metric-space axioms for Sibley's modified Levy distance. (18 declarations; Sibley 1971; Sherwood 1971)

**Sources**: [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Sibley 1971](https://doi.org/10.1216/rmj-1971-1-3-427), *A metric for weak convergence of distribution functions*; [Sherwood 1971](https://doi.org/10.1007/bf00536289), *Complete probabilistic metric spaces*


### Exponential–Logarithmic Duality and Canonical Triangular Conorms on `[0, ∞]`

`PaperLib.Probability.ProbabilisticMetric.TConormDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/TConormDuality.lean) · 57 public theorems · 11 definitions · 500 lines

Flags: 2 formalization caveats

This module constructs the order-reversing homeomorphism `x ↦ -ln x` (`negLogUnit`) and its inverse `t ↦ exp(-t)` (`expNegUnit`) between `unitInterval` and `ℝ≥0∞`, develops the duality correspondence `T ↔ T^*` (`tnormDual` and `tconormDual`) between binary operations on `[0, 1]` and `[0, ∞]`, instantiates the canonical dual triangular conorms `tconormMax`, `tconormAdd`, `tconormLukasiewicz`, and `tconormDrastic` with their universal bounds and `(LS)`/`(LCS)` strictness properties, and constructs the ordered-monoid isomorphism `truncAddIsoLukasiewicz : I ≃o ℝ≥0∞` identifying `(I, ⇑SNorm.lukasiewicz)` with `(ℝ≥0∞, tconormLukasiewicz)`.

**Main declarations**

- `ProbabilityTheory.negLogUnit`, `ProbabilityTheory.expNegUnit`, `ProbabilityTheory.negLogOrderIso`, `ProbabilityTheory.negLogHomeo`: order-reversing homeomorphism between `unitInterval` and `ℝ≥0∞`.
- `ProbabilityTheory.tnormDual`, `ProbabilityTheory.tconormDual`, `ProbabilityTheory.isTConorm_tnormDual_iff`, `ProbabilityTheory.continuous_tnormDual_iff`: involutive duality `T ↔ T^*` preserving t-norm / t-conorm axioms and joint continuity.
- `ProbabilityTheory.tconormMax`, `ProbabilityTheory.tconormAdd`, `ProbabilityTheory.tconormLukasiewicz`, `ProbabilityTheory.tconormDrastic`, `ProbabilityTheory.IsTConorm.max_le_and_le_drastic`: canonical t-conorms on `ℝ≥0∞`, universal bounds `M^* ≤ L ≤ D^*`, and strictness properties `(LS)` and `(LCS)`.
- `ProbabilityTheory.truncAddIsoLukasiewicz`, `ProbabilityTheory.truncAddIsoLukasiewicz_lukasiewicz`: order isomorphism `t ↦ -ln(1 - t)` identifying `(I, ⇑SNorm.lukasiewicz)` with `(ℝ≥0∞, tconormLukasiewicz)`.

**Literature-linked results**

- *theorem, close match* — Establishes homeomorphism, strict order-reversal, and algebraic isomorphism transporting t-norm classes to t-conorms. (57 declarations; Moynihan 1975; Moynihan 1978; Schweizer 1975)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Moynihan 1975](https://doi.org/10.1007/bf01836553), *On the class of tau-T semigroups of probability distribution functions*; [Moynihan 1978](https://doi.org/10.1007/bf01818536), *On tau-T semigroups of probability distribution functions II*; [Schweizer 1975](https://doi.org/10.1007/bf01834043), *Multiplications on the space of probability distribution functions*


### Triangular Pre-Operations, Left-Continuity Classes, and Triangular Conorms

`PaperLib.Probability.ProbabilisticMetric.TNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/TNorm.lean) · 64 public theorems · 9 definitions · 632 lines

This module develops class `𝒯` pre-operations on `unitInterval`, bridges to the canonical triangular norms `IsTNorm` and `TNorm` from `PaperLib.Order.Lattice.TriangularNormDuality`, left-continuity and weak left-continuity classes on `unitInterval` (including separation witnesses such as `tnormClosedNilpotentMin`), class `ℒ` operations and triangular conorms on `ℝ≥0∞`, automatic joint continuity from the zero-identity law, and the strictness conditions `(LS)` and `(LCS)`.

**Main declarations**

- `ProbabilityTheory.IsTNormPreOp`: monotone binary operations on `unitInterval` with `1` as two-sided identity (class `𝒯`), with universal bounds `IsTNormPreOp.drastic_le` and `IsTNormPreOp.le_min`.
- `IsTNorm.toIsTNormPreOp`, `IsTNorm.of_isTNormPreOp`: equivalence between `_root_.IsTNorm` and commutative, associative class `𝒯` operations.
- `ProbabilityTheory.IsLeftContinuousOp`, `ProbabilityTheory.IsWeaklyLeftContinuousOp`: left-continuity and weak left-continuity on `(0, 1]^2`, with supremum-preservation theorems and separation witnesses `ProbabilityTheory.isLeftContinuousOp_nilpotentMin`, `ProbabilityTheory.isWeaklyLeftContinuousOp_drastic`, `ProbabilityTheory.not_isLeftContinuousOp_drastic`, and `ProbabilityTheory.tnormClosedNilpotentMin`.
- `ProbabilityTheory.IsTConormPreOp`, `ProbabilityTheory.IsTConorm`, `ProbabilityTheory.continuous_of_isTConormPreOp_zero_id`: class `ℒ` operations, triangular conorms on `ℝ≥0∞`, and automatic joint continuity at `(0, ⊤)` and `(⊤, 0)` from the zero identity.
- `ProbabilityTheory.SatisfiesLS`, `ProbabilityTheory.SatisfiesLCS`, `ProbabilityTheory.SatisfiesLS.satisfiesLCS`: strict and conditionally strict monotonicity conditions `(LS)` and `(LCS)`.

**Literature-linked results**

- *theorem, exact match* — Proves supremum-preservation equivalences, associativity-monotonicity bridges, and algebraic properties of classical t-norm families. (64 declarations; Menger 1942; Ling 2022; Moynihan 1975; Moynihan 1978)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Menger 1942](https://doi.org/10.1073/pnas.28.12.535), *Statistical Metrics*; [Ling 2022](https://doi.org/10.5486/pmd.1965.12.1-4.19), *Representation of associative functions*; [Moynihan 1975](https://doi.org/10.1007/bf01836553), *On the class of tau-T semigroups of probability distribution functions*; [Moynihan 1978](https://doi.org/10.1007/bf01818536), *On tau-T semigroups of probability distribution functions II*


### Sufficiency and Continuity Criteria for Supremum Convolutions

`PaperLib.Probability.ProbabilisticMetric.TriangleConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/TriangleConvolution.lean) · 12 public theorems · 1 definitions · 419 lines

This module establishes the classical sufficiency and continuity theorems for Schweizer–Sklar supremum convolutions `tauOp T L` on `Δ⁺` (`ProbabilityTheory.DistanceDistributionFun`):

1. Strict-sublevel supremum representation `tauOp_eq_iSup_lt` whenever `tauOp T L` maps into `Δ⁺`;
2. Left-continuity of `T` and `(LCS)` of a continuous t-conorm `L` imply that `tauOp T L` maps `Δ⁺ × Δ⁺` into `Δ⁺` and defines a triangle function (`tauTriangleFun`, `isTriangleFunction_tauTriangleFun`, `isRawTriangleFunction_tauOp`);
3. Joint continuity of `T` and `(LCS)` of a continuous t-conorm `L` imply uniform continuity of `tauOp T L` on `(Δ⁺, d_L) × (Δ⁺, d_L)` (`uniformContinuous_of_eq_tauOp`, `uniformContinuous_tauTriangleFun`, `isContinuousRawTriangleFunction_tauOp`);
4. Conversely, joint continuity of any realization of `tauOp T L` on `(Δ⁺, d_L)` forces joint continuity of `T` on `[0, 1]^2` (`continuous_of_continuous_tauOp`).

**Main declarations**

- `ProbabilityTheory.tauOp_eq_iSup_lt_of_mapsInto`, `ProbabilityTheory.tauOp_eq_iSup_lt_of_isRawTriangleFunction`, `ProbabilityTheory.tauOp_eq_iSup_lt`: strict-sublevel supremum formula on `(0, ⊤)`.
- `ProbabilityTheory.mapsIntoDistanceDistribution_tauOp`, `ProbabilityTheory.tauTriangleFun`, `ProbabilityTheory.isTriangleFunction_tauTriangleFun`, `ProbabilityTheory.isRawTriangleFunction_tauOp`: triangle-function structure from left-continuity of `T` and `(LCS)` of continuous `L`.
- `ProbabilityTheory.uniformContinuous_of_eq_tauOp`, `ProbabilityTheory.uniformContinuous_tauTriangleFun`, `ProbabilityTheory.continuous_tauTriangleFun`, `ProbabilityTheory.isContinuousRawTriangleFunction_tauOp`, `ProbabilityTheory.continuous_of_continuous_tauOp`: uniform continuity and necessity of continuity of `T`.

**Literature-linked results**

- *theorem, exact match* — Proves left-continuity preservation, triangle-function axioms, and uniform continuity in Sibley's metric for tau_{T,L}. (12 declarations; Schweizer 1975; Moynihan 1975; Moynihan 1978)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer 1975](https://doi.org/10.1007/bf01834043), *Multiplications on the space of probability distribution functions*; [Moynihan 1975](https://doi.org/10.1007/bf01836553), *On the class of tau-T semigroups of probability distribution functions*; [Moynihan 1978](https://doi.org/10.1007/bf01818536), *On tau-T semigroups of probability distribution functions II*


### Triangle Functions, Pullback Transport, and Supremum Convolution Basics

`PaperLib.Probability.ProbabilisticMetric.TriangleFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilisticMetric/TriangleFunction.lean) · 42 public theorems · 9 definitions · 672 lines

This module constructs the pullback order isomorphism `comapOrderIso Φ` and homeomorphism `comapHomeomorph Φ` on `(Δ⁺, d_L)` induced by an order automorphism `Φ : ℝ≥0∞ ≃o ℝ≥0∞`, defines Šerstnev triangle functions (`IsTriangleFunction`) and Schweizer–Sklar supremum convolutions `tauOp T L` and `tauAddOp T` on `Δ⁺`, establishes monotonicity, boundary evaluations (on `ε₀`, `ε_⊤`, `V_p`, and `ε_a` vs `ε_b`), and proves isomorphism transport of `IsRawTriangleFunction` and `IsContinuousRawTriangleFunction`.

**Main declarations**

- `ProbabilityTheory.DistanceDistributionFun.comapOrderIso`, `ProbabilityTheory.DistanceDistributionFun.comapHomeomorph`: order-isomorphism and homeomorphism transport `f ↦ f ∘ Φ` induced by `Φ : ℝ≥0∞ ≃o ℝ≥0∞`.
- `ProbabilityTheory.IsTriangleFunction`, `ProbabilityTheory.tauOp`, `ProbabilityTheory.tauAddOp`, `ProbabilityTheory.MapsIntoDistanceDistribution`, `ProbabilityTheory.toTriangleOp`, `ProbabilityTheory.IsRawTriangleFunction`, `ProbabilityTheory.IsContinuousRawTriangleFunction`: triangle functions on `Δ⁺` and the raw supremum convolution `τ_{T, L}` together with predicates expressing membership in `Δ⁺` and the triangle-function axioms.
- `ProbabilityTheory.tauOp_mono_args`, `ProbabilityTheory.tauOp_top`, `ProbabilityTheory.tauOp_zero`, `ProbabilityTheory.tauOp_monotone`, `ProbabilityTheory.tauOp_step_zero_right`, `ProbabilityTheory.tauOp_step_zero_left`, `ProbabilityTheory.tauOp_step_top_right`, `ProbabilityTheory.tauOp_step_top_left`, `ProbabilityTheory.tauOp_constInterior`, `ProbabilityTheory.tauOp_step_step`, `ProbabilityTheory.tauOp_comapOrderIso`, `ProbabilityTheory.isRawTriangleFunction_tauOp_congr`, `ProbabilityTheory.isContinuousRawTriangleFunction_tauOp_congr`: monotonicity, boundary evaluations, and isomorphism transport for `τ_{T, L}`.

**Literature-linked results**

- *theorem, exact match* — Proves continuity of pullback transports, neutral-element identities, and monotonicity laws for supremum convolutions. (42 declarations; Schweizer 1975; Moynihan 1975; Sibley 1971; Sherwood 1971)

**Sources**: [Hadžić & Pap 2001](https://doi.org/10.1007/978-94-017-1560-7), *Fixed Point Theory in Probabilistic Metric Spaces*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer 1975](https://doi.org/10.1007/bf01834043), *Multiplications on the space of probability distribution functions*; [Moynihan 1975](https://doi.org/10.1007/bf01836553), *On the class of tau-T semigroups of probability distribution functions*; [Sibley 1971](https://doi.org/10.1216/rmj-1971-1-3-427), *A metric for weak convergence of distribution functions*; [Sherwood 1971](https://doi.org/10.1007/bf00536289), *Complete probabilistic metric spaces*


