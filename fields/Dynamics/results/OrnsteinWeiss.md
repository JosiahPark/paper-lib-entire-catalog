# Ornstein Weiss

Area `PaperLib.Dynamics.OrnsteinWeiss` of DeepMind's PaperLib: 3 modules, 90 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 49 | Mod-Zero Measurable Factors, Conjugacy, and Amenable Kolmogorov–Sinai Entropy |
| `BernoulliShift` | 40 | Generalized Bernoulli Shifts and Exact Amenable Entropy Formulas |
| `CountableFactorEntropy` | 1 | Amenable Kolmogorov–Sinai Entropy under Countable-to-One Factors |

### Mod-Zero Measurable Factors, Conjugacy, and Amenable Kolmogorov–Sinai Entropy

`PaperLib.Dynamics.OrnsteinWeiss.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrnsteinWeiss/Basic.lean) · 49 public theorems · 6 definitions · 935 lines

Flags: 1 formalization caveat

Mod-zero measurable factor maps (`MulAction.IsModZeroFactorMap`), mod-zero measurable factorhood (`MulAction.IsModZeroFactor`), mod-zero measurable conjugacy (`MulAction.IsModZeroConjugate`), strict `G`-invariant conull Borel realization for countable group actions on standard Borel probability spaces, factor transfer of ergodicity (`ErgodicSMul`) and essential freeness (`MulAction.IsEssentiallyFree`), finite-subset dynamical partition refinements (`Finpartition.groupRefinement`), and Ornstein–Weiss amenable Kolmogorov–Sinai entropy (`MeasureTheory.amenablePartitionEntropy`, `MeasureTheory.amenableKSEntropy`) with Rokhlin–Sinai conditional subadditivity, factor monotonicity, mod-zero conjugacy invariance, and vanishing on trivial actions of infinite groups.

**Main declarations**

- `MulAction.IsModZeroFactorMap`, `MulAction.IsModZeroFactor`, `MulAction.IsModZeroConjugate`: mod-zero measurable factor maps, factorhood, and conjugacy for group actions on measure spaces.
- `MulAction.isModZeroConjugate_iff_exists_invariant_conull_equiv`: invariant conull measurable realization of mod-zero measurable conjugacy on standard Borel probability spaces.
- `MulAction.IsModZeroFactorMap.ergodicSMul`, `MulAction.IsModZeroFactorMap.isEssentiallyFree`, `MulAction.IsModZeroConjugate.ergodicSMul_iff`, `MulAction.IsModZeroConjugate.isEssentiallyFree_iff`: downward ergodicity transfer and upward essential-freeness transfer along mod-zero factor maps.
- `Finpartition.groupRefinement`: finite-subset dynamical refinement `P^F = ⨅_{g ∈ F} P.preimage (g • ·)`.
- `MeasureTheory.amenablePartitionEntropy`, `MeasureTheory.amenableKSEntropy`: Ornstein–Weiss amenable dynamical partition entropy and amenable Kolmogorov–Sinai entropy.
- `MeasureTheory.partitionEntropy_groupRefinement_le_add`, `MeasureTheory.amenablePartitionEntropy_le_add`, `MeasureTheory.partitionEntropy_groupRefinement_preimage_eq`, `MeasureTheory.amenableKSEntropy_le_of_isModZeroFactor`, `MeasureTheory.amenableKSEntropy_congr`, `MeasureTheory.amenableKSEntropy_eq_zero_of_trivial`: fundamental conditional-entropy, factor-monotonicity, conjugacy-invariance, and trivial-action laws.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between mod-zero conjugacy and invariant conull Borel isomorphism, downward transfer of ergodicity and upward transfer of essential freeness along factor maps, subadditivity, and monotonicity/invariance of amenable Kolmogorov–Sinai entropy. (7 declarations; Ornstein & Weiss 1987; Kerr & Li 2016)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*


### Generalized Bernoulli Shifts and Exact Amenable Entropy Formulas

`PaperLib.Dynamics.OrnsteinWeiss.BernoulliShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrnsteinWeiss/BernoulliShift.lean) · 40 public theorems · 7 definitions · 994 lines

Generalized Bernoulli shift spaces `MulAction.BernoulliShift G K` (`K^G`) with product σ-algebra, infinite product measure `MulAction.BernoulliShift.measure G ν` (`ν^{⊗ G}`), and left shift action `(g • ω) h = ω (g⁻¹ * h)`, together with base functoriality, product conjugacy, mixing, ergodicity, atomlessness, essential freeness, coordinate-partition entropy, infinite entropy over atomless standard Borel bases, exact Shannon entropy over finite alphabets for groups admitting Følner sets, and finite-alphabet probability measures realizing prescribed Shannon entropies.

**Main declarations**

- `MulAction.BernoulliShift`, `MulAction.BernoulliShift.ofFn`, `MulAction.BernoulliShift.measurableEquivPi`, `MulAction.BernoulliShift.measure`, `MulAction.BernoulliShift.measure_pi`: generalized Bernoulli shift `K^G` and law `ν^{⊗ G}`.
- `MulAction.BernoulliShift.mapBase`, `MulAction.BernoulliShift.isModZeroFactorMap_mapBase`, `MulAction.BernoulliShift.prodEquiv`, `MulAction.BernoulliShift.isModZeroConjugate_prod`: coordinatewise functoriality and product conjugacy.
- `MulAction.BernoulliShift.tendsto_measure_preimage_smul_inter`, `MulAction.BernoulliShift.nullSingletonClass_measure_of_exists_measure_lt_one`, `MulAction.BernoulliShift.measure_fixedBy_eq_zero_of_exists_measure_lt_one`, `MulAction.BernoulliShift.isEssentiallyFree_of_exists_measure_lt_one`: mixing, ergodicity, atomlessness, and essential freeness over infinite groups.
- `MulAction.BernoulliShift.coordPartition`, `MulAction.BernoulliShift.amenablePartitionEntropy_coordPartition`, `MulAction.BernoulliShift.amenableKSEntropy_eq_top_of_nullSingletonClass`, `MulAction.BernoulliShift.amenableKSEntropy_eq_of_hasFoelnerSets`, `MulAction.BernoulliShift.amenableKSEntropy_uniformOn_eq_log_card`: amenable entropy formulas.
- `MeasureTheory.exists_probabilityMeasure_fin_shannonEntropy_eq`, `MeasureTheory.exists_probabilityMeasure_bool_two_mul_shannonEntropy_le`: prescribed entropies.

**Literature-linked results**

- *theorem, exact match* — Proves asymptotic mixing, ergodicity, essential freeness for nontrivial bases, and exact equality between the amenable Kolmogorov–Sinai entropy of G ↷ (K^G, ν^{⊗ G}) and the Shannon/base entropy of (K, ν) under Følner sets. (7 declarations; Ornstein & Weiss 1987; Kerr & Li 2016; Krieger 1970)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Krieger 1970](https://doi.org/10.1090/s0002-9947-1970-0259068-3), *On Entropy and Generators of Measure-Preserving Transformations*


### Amenable Kolmogorov–Sinai Entropy under Countable-to-One Factors

`PaperLib.Dynamics.OrnsteinWeiss.CountableFactorEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/OrnsteinWeiss/CountableFactorEntropy.lean) · 1 public theorems · 1 definitions · 1,232 lines

This module proves that a countable-to-one `G`-equivariant measure-preserving factor map between probability-preserving actions of a countable infinite amenable group on standard Borel spaces preserves amenable Kolmogorov–Sinai entropy (`MeasureTheory.amenableKSEntropy_eq_of_countable_fibers`).

**Main declarations**

- `MeasureTheory.amenableKSEntropy_eq_of_countable_fibers`: if `π : X → Y` is a `G`-equivariant measure-preserving factor map between actions of a countable infinite group `G` admitting Følner sets on standard Borel probability spaces `(X, μ)` and `(Y, ν)` such that every fiber `π ⁻¹' {y}` is countable, then `amenableKSEntropy G μ = amenableKSEntropy G ν`.

**Literature-linked results**

- *theorem, close match* — Proves that any measure-preserving factor map between standard Borel probability actions of a countable infinite group with Følner sets whose fibers are countable with finite conditional fiber entropy preserves amenable Kolmogorov–Sinai entropy. (1 declaration; Ornstein & Weiss 1987; Kerr & Li 2016; Downarowicz 2011)

**Sources**: [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*


