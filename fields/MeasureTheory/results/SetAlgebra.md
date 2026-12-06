# Set Algebra

Area `PaperLib.MeasureTheory.SetAlgebra` of DeepMind's PaperLib: 7 modules, 510 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Alternating` | 113 | Alternating Set Functions and Choquet's Finite Representation Theorem |
| `Basic` | 101 | Set Algebras: Boundedness, Sup-Norm, Submodularity, and Measurable Partitions |
| `Charges` | 97 | Set-Algebra Charges, Upper and Lower Bounding Charges |
| `Compactness` | 50 | Tychonoff Compactness for Decompositions of Set Functions |
| `Decompositions` | 62 | Monotonic Decompositions and Extremal Decomposition Norms |
| `Isomorphism` | 27 | Set-Function Isomorphisms and Intended-Domain Witnesses |
| `PartitionQuotient` | 60 | Partition Algebras, Quotient Set Functions, and Refinement Sums |

### Alternating Set Functions and Choquet's Finite Representation Theorem

`PaperLib.MeasureTheory.SetAlgebra.Alternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Alternating.lean) · 113 public theorems · 7 definitions · 1,460 lines

This module develops Choquet's hierarchy of $k$-alternating, $\infty$-alternating, weakly $k$-alternating, and weakly $\infty$-alternating set functions on set algebras `(α, ℬ)`, principal hit indicators, and Choquet's finite-domain representation and extreme-ray theorems:

- **Alternating sums**: `MeasureTheory.alternatingSum`, small-$k$ formulas, `Fin.last` recurrence (`alternatingSum_succ`), linearity, constant invariance, permutation symmetry, base disjointification, redundant/empty increment vanishing, union splitting (`alternatingSum_snoc_union`, `alternatingSum_update_union`), and `partitionQuotient` compatibility.
- **Strong and weak alternating hierarchies**: `IsKAlternatingOn`, `IsInfAlternatingOn`, `IsWeaklyKAlternatingOn`, `IsWeaklyInfAlternatingOn`, $k = 1, 2$ characterizations, downward monotonicity, finite measurable partition generation (`exists_isAlgebraPartition_fin`), finitariness, `AreSetFnIso` invariance, **equivalence of strong and weak alternating on arbitrary set algebras** (`isKAlternatingOn_iff_forall_isWeaklyKAlternatingOn`), and charge properties.
- **Hit indicators and Choquet's theorem**: `MeasureTheory.hitIndicator`, exact `alternatingSum` evaluation, `MeasureTheory.choquetCoeff`, hit-indicator basis expansion and uniqueness, Choquet's finite representation (`isInfAlternatingOn_univ_iff_existsUnique_hitIndicator`), extreme rays (`isExtreme_isInfAlternatingOn_univ_iff`), and hierarchy separation witnesses.

**Main declarations**

- `MeasureTheory.alternatingSum`, `MeasureTheory.alternatingSum_succ`, `MeasureTheory.alternatingSum_snoc_union`, `MeasureTheory.alternatingSum_partitionQuotient`.
- `MeasureTheory.IsKAlternatingOn`, `MeasureTheory.IsInfAlternatingOn`, `MeasureTheory.IsWeaklyKAlternatingOn`, `MeasureTheory.IsWeaklyInfAlternatingOn`, `MeasureTheory.exists_isAlgebraPartition_fin`, `MeasureTheory.isKAlternatingOn_iff_forall_isWeaklyKAlternatingOn`, `MeasureTheory.isInfAlternatingOn_iff_forall_isWeaklyKAlternatingOn`, `MeasureTheory.isInfAlternatingOn_iff_monotoneOn_and_isWeaklyInfAlternatingOn`.
- `MeasureTheory.hitIndicator`, `MeasureTheory.alternatingSum_hitIndicator`, `MeasureTheory.choquetCoeff`, `MeasureTheory.sum_choquetCoeff_hitIndicator`, `MeasureTheory.isInfAlternatingOn_univ_iff_existsUnique_hitIndicator`, `MeasureTheory.isExtreme_isInfAlternatingOn_univ_iff`, `MeasureTheory.alternating_hierarchy_separation_witness`.

**Literature-linked results**

- *theorem, exact match* — Alternating differences, strong/weak k-alternating and infinity-alternating predicates, principal hit indicators, and Mobius/Choquet coefficients. (7 declarations; Choquet 1954; Denneberg 1994; Grabisch 2016; Lovász 2023)
- *theorem, exact match* — Strong vs. weak alternating hierarchy equivalences, hit-indicator expansion and uniqueness, Choquet's finite representation theorem for infinity-alternating capacities, extreme-ray characterization, and strict hierarchy separation. (9 declarations; Choquet 1954; Denneberg 1994; Grabisch 2016; Bérczi, Gehér, Imolay et al. 2024)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Lovász 2023](https://doi.org/10.48550/arxiv.2302.04704), *Submodular setfunctions on sigma-algebras*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*


### Set Algebras: Boundedness, Sup-Norm, Submodularity, and Measurable Partitions

`PaperLib.MeasureTheory.SetAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Basic.lean) · 101 public theorems · 8 definitions · 923 lines

Flags: 1 formalization caveat

This module provides foundational infrastructure for real-valued set functions on a set algebra `(α, ℬ)` (`MeasureTheory.IsSetAlgebra ℬ`) and finite algebra-measurable partitions via Mathlib's `Finpartition S`:

- **Indexed finite partitions**: `Finpartition.ofIndexed`, `Finpartition.mem_ofIndexed_parts`, and `Finpartition.sum_parts_ofIndexed`, constructing a `Finpartition S` from an indexed finite family of pairwise disjoint sets with empty parts discarded.
- **Boundedness and sup-norm on a family**: `MeasureTheory.IsBoundedOn` and `MeasureTheory.supNormOn`, closure under algebraic operations and restriction, finite-domain automatic boundedness (`MeasureTheory.isBoundedOn_of_finite`, `MeasureTheory.isBoundedOn_univ_of_finite`), and guarded supremum bounds.
- **Modularity hierarchy and monotonicity bridges**: `MeasureTheory.IsSubmodularOn`, `MeasureTheory.IsSupermodularOn`, `MeasureTheory.IsModularOn`, and `MeasureTheory.IsModularPair`, closure properties, bridge to `TauCeti.IsSubmodular`, finite singleton diminishing-returns characterization (`isSubmodularOn_univ_iff_singleton_insert`), and `MonotoneOn` / `AntitoneOn` bridges.
- **Finite algebra partitions**: `MeasureTheory.IsAlgebraPartition` on `Finpartition S`, closure under `empty`, `indiscrete`, `⊤`, `⊓`, `bind`, `restrict`, `avoid`, coarsening, and `Finpartition.ofIndexed`.

**Main declarations**

- `Finpartition.ofIndexed`, `Finpartition.mem_ofIndexed_parts`, `Finpartition.sum_parts_ofIndexed`.
- `MeasureTheory.isSetAlgebra_univ`, `MeasureTheory.IsSetAlgebra.nonempty`, `MeasureTheory.IsBoundedOn`, `MeasureTheory.isBoundedOn_def`, `MeasureTheory.isBoundedOn_iff`, `MeasureTheory.isBoundedOn_of_finite`, `MeasureTheory.isBoundedOn_univ_of_finite`, `MeasureTheory.supNormOn`, `MeasureTheory.supNormOn_def`, `MeasureTheory.supNormOn_nonneg`, `MeasureTheory.abs_le_supNormOn`, `MeasureTheory.supNormOn_le`, `MeasureTheory.supNormOn_univ_eq_finset_sup'`.
- `MeasureTheory.IsSubmodularOn`, `MeasureTheory.IsSupermodularOn`, `MeasureTheory.IsModularOn`, `MeasureTheory.IsModularPair`, `MeasureTheory.isSubmodularOn_univ_iff_tauCeti`, `MeasureTheory.isSubmodularOn_univ_iff_singleton_insert`, `MeasureTheory.monotoneOn_neg_iff`, `MeasureTheory.antitoneOn_neg_iff`, `MeasureTheory.monotoneOn_add_const_iff`, `MeasureTheory.antitoneOn_add_const_iff`, `MeasureTheory.monotoneOn_smul_of_nonneg`, `MeasureTheory.antitoneOn_smul_of_nonneg`, `MeasureTheory.monotoneOn_add`, `MeasureTheory.antitoneOn_add`.
- `MeasureTheory.IsAlgebraPartition`, `MeasureTheory.isAlgebraPartition_def`, `MeasureTheory.isAlgebraPartition_iff`, `MeasureTheory.isAlgebraPartition_ofIndexed`.

**Literature-linked results**

- *theorem, exact match* — Indexed finite partitions, boundedness and sup-norm on a set algebra, submodular/supermodular/modular set functions, and algebra-measurable finite partitions. (8 declarations; Bhaskara Rao & Bhaskara Rao 1983; Fujishige 2005; Lovász 1983)
- *theorem, exact match* — Basic sup-norm, modularity, diminishing-returns submodularity characterization, and closure of algebra-measurable finite partitions under refinement and binding. (6 declarations; Bhaskara Rao & Bhaskara Rao 1983; Fujishige 2005; Lovász 1983)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*


### Set-Algebra Charges, Upper and Lower Bounding Charges

`PaperLib.MeasureTheory.SetAlgebra.Charges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Charges.lean) · 97 public theorems · 12 definitions · 1,242 lines

Flags: 1 formalization caveat

This module formalizes finitely additive signed and nonnegative set functions (charges) on a set algebra `(α, ℬ)`, the upper bounding charge `upperCharge` ($\overbracket{\varphi}$), strong boundedness `IsStronglyBoundedOn`, the generalized matroid duality `etaDual` and canonical dual `canonDual`, and the lower bounding charge `lowerChargeOn` ($\underbracket{\varphi}$):

- **Charges and nonnegative charges**: `MeasureTheory.IsChargeOn` and `MeasureTheory.IsNonnegChargeOn`, closure under algebraic operations, restriction, and partition quotients, equivalence with modularity vanishing at `∅` (`MeasureTheory.isChargeOn_iff_isModularOn`), complement and difference laws, and monotonicity / submodularity of nonnegative charges.
- **Upper bounding charge**: `MeasureTheory.upperChargeENNReal`, `MeasureTheory.IsStronglyBoundedOn`, and `MeasureTheory.upperCharge`, proving finite additivity for nonnegative submodular functions vanishing at `∅` (`MeasureTheory.upperChargeENNReal_disjoint_union`), minimality among majorizing nonnegative charges, and the canonical sum-decomposition `upperCharge_spec` together with finite-domain singleton evaluation (`MeasureTheory.upperCharge_eq_sum_singletons`).
- **Duality and lower bounding charge**: `MeasureTheory.IsMSF`, `MeasureTheory.etaDual`, `MeasureTheory.canonDual`, `MeasureTheory.lowerChargeOn`, and `MeasureTheory.IsDivergingOn`, proving involution and `IsMSF` invariance of `etaDual`, the representation `lowerChargeOn_eq_sub_upperCharge`, and the strongly bounded characterization `MeasureTheory.lowerChargeOn_spec`.
- **Non-strongly-bounded separation and positive witnesses**: `MeasureTheory.natIndicatorNonempty` and `MeasureTheory.not_isChargeOn_lowerChargeOn_natIndicatorNonempty` on `ℕ`, together with nontrivial finite (`MeasureTheory.finThreeCapTwo`, `MeasureTheory.finThreeCapTwo_witness`) and infinite (`MeasureTheory.natTwoPlusOne`, `MeasureTheory.natTwoPlusOne_witness`) positive witnesses.

**Main declarations**

- `MeasureTheory.IsChargeOn`, `MeasureTheory.isChargeOn_def`, `MeasureTheory.isChargeOn_iff`, `MeasureTheory.isChargeOn_iff_isModularOn`, `MeasureTheory.IsNonnegChargeOn`, `MeasureTheory.isNonnegChargeOn_def`, `MeasureTheory.isNonnegChargeOn_iff`.
- `MeasureTheory.upperChargeENNReal`, `MeasureTheory.upperChargeENNReal_def`, `MeasureTheory.upperChargeENNReal_disjoint_union`, `MeasureTheory.IsStronglyBoundedOn`, `MeasureTheory.isStronglyBoundedOn_def`, `MeasureTheory.isStronglyBoundedOn_iff`, `MeasureTheory.upperCharge`, `MeasureTheory.upperCharge_def`, `MeasureTheory.upperCharge_singleton_eq_max`, `MeasureTheory.upperCharge_spec`, `MeasureTheory.upperCharge_le_of_isSumDecompOn`, `MeasureTheory.eq_upperCharge_of_minimal`, `MeasureTheory.upperCharge_eq_self_of_isNonnegChargeOn`, `MeasureTheory.upperCharge_eq_sum_singletons`.
- `MeasureTheory.IsMSF`, `MeasureTheory.isMSF_def`, `MeasureTheory.isMSF_iff`, `MeasureTheory.etaDual`, `MeasureTheory.etaDual_def`, `MeasureTheory.etaDual_apply`, `MeasureTheory.etaDual.isMSF`, `MeasureTheory.etaDual_etaDual`, `MeasureTheory.canonDual`, `MeasureTheory.canonDual_def`, `MeasureTheory.canonDual_apply`, `MeasureTheory.lowerChargeOn`, `MeasureTheory.lowerChargeOn_def`, `MeasureTheory.lowerChargeOn_apply`, `MeasureTheory.lowerChargeOn_eq_sub_upperCharge`, `MeasureTheory.monotoneOn_sub_charge_iff_le_univ`, `MeasureTheory.lowerChargeOn_spec`, `MeasureTheory.eq_lowerChargeOn_of_maximal`, `MeasureTheory.IsDivergingOn`, `MeasureTheory.isDivergingOn_def`, `MeasureTheory.isDivergingOn_iff`.
- `MeasureTheory.finThreeCapTwo`, `MeasureTheory.finThreeCapTwo_witness`, `MeasureTheory.natTwoPlusOne`, `MeasureTheory.natTwoPlusOne_witness`.

**Literature-linked results**

- *theorem, exact match* — Finitely additive charges, strong boundedness, upper and lower bounding charges, monotone submodular functions (MSF), and eta/canonical duality. (10 declarations; Bhaskara Rao & Bhaskara Rao 1983; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024)
- *theorem, exact match* — Equivalence of charges and modular functions, involutive eta-duality for monotone submodular functions, maximality of the lower bounding charge, and diverging-pair characterizations. (12 declarations; Bhaskara Rao & Bhaskara Rao 1983; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Lovász 2023](https://doi.org/10.48550/arxiv.2302.04704), *Submodular setfunctions on sigma-algebras*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*


### Tychonoff Compactness for Decompositions of Set Functions

`PaperLib.MeasureTheory.SetAlgebra.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Compactness.lean) · 50 public theorems · 5 definitions · 957 lines

This module formalizes isomorphism-invariant, finitary, and product-closed properties of set functions on set algebras `(α, ℬ)` and proves the Tychonoff compactness transfer principles from finite measurable partition quotients to arbitrary (possibly infinite) set algebras:

- **Invariant, finitary, and closed set-function properties**: `MeasureTheory.IsSetFnProperty`, `MeasureTheory.IsFinitarySetFnProperty`, and `MeasureTheory.IsClosedSetFnProperty` (with respect to the product topology on `Set α → ℝ`), refinement transfer (`exists_finpartition_areSetFnIso_partitionQuotient_of_le`, `IsFinitarySetFnProperty.partitionQuotient_of_le`), and closure combinators (`.congr_algebra`, `.and`, `.neg`).
- **Compactness transfer for property decompositions**: `MeasureTheory.IsPropDecomposableOn`, the two-sided pointwise-bounded compactness theorem (`exists_propDecomp_abs_le_iff_forall_partitionQuotient`), the one-sided envelope compactness theorem (`isPropDecomposableOn_iff_forall_partitionQuotient`), and uniform `supNormOn` / `c`-bounded compactness corollaries.
- **Closedness of standard set-function classes and concrete corollaries**: `IsClosedSetFnProperty` for vanishing at `∅`, `MonotoneOn`, `AntitoneOn`, `IsSubmodularOn`, `IsSupermodularOn`, `IsModularOn`, nonnegativity/nonpositivity, `IsChargeOn`, `IsNonnegChargeOn`, nonpositive charges, increasing/decreasing submodular functions vanishing at `∅`, `IsKAlternatingOn`, `IsInfAlternatingOn`, `IsWeaklyKAlternatingOn`, and `IsWeaklyInfAlternatingOn`; specialization to `IsSumDecompOn`, `IsDiffDecompOn`, and `IsInfAlternatingOn` minus `IsNonnegChargeOn` decompositions, plus a non-degenerate infinite witness on `(ℕ, Set.univ)`.

**Main declarations**

- `MeasureTheory.IsSetFnProperty`, `MeasureTheory.IsFinitarySetFnProperty`, `MeasureTheory.IsClosedSetFnProperty`, `MeasureTheory.IsPropDecomposableOn`.
- `MeasureTheory.exists_finpartition_areSetFnIso_partitionQuotient_of_le`, `MeasureTheory.IsFinitarySetFnProperty.partitionQuotient_of_le`.
- `MeasureTheory.exists_propDecomp_abs_le_iff_forall_partitionQuotient`, `MeasureTheory.isPropDecomposableOn_iff_forall_partitionQuotient`, `MeasureTheory.exists_propDecomp_supNormOn_le_iff_forall_partitionQuotient`, `MeasureTheory.exists_propDecomp_supNormOn_le_of_forall_partitionQuotient`.
- `MeasureTheory.isClosedSetFnProperty_empty_eq_zero`, `MeasureTheory.isClosedSetFnProperty_monotoneOn`, `MeasureTheory.isClosedSetFnProperty_antitoneOn`, `MeasureTheory.isClosedSetFnProperty_isSubmodularOn`, `MeasureTheory.isClosedSetFnProperty_isSupermodularOn`, `MeasureTheory.isClosedSetFnProperty_isModularOn`, `MeasureTheory.isClosedSetFnProperty_isChargeOn`, `MeasureTheory.isClosedSetFnProperty_isNonnegChargeOn`, `MeasureTheory.isClosedSetFnProperty_isNonposChargeOn`, `MeasureTheory.isClosedSetFnProperty_monotone_submodular_zero`, `MeasureTheory.isClosedSetFnProperty_antitone_submodular_zero`, `MeasureTheory.isClosedSetFnProperty_isKAlternatingOn`, `MeasureTheory.isClosedSetFnProperty_isInfAlternatingOn`, `MeasureTheory.isClosedSetFnProperty_isWeaklyKAlternatingOn`, `MeasureTheory.isClosedSetFnProperty_isWeaklyInfAlternatingOn`.
- `MeasureTheory.exists_isCBoundedSumDecompOn_of_forall_partitionQuotient`, `MeasureTheory.exists_isCBoundedDiffDecompOn_of_forall_partitionQuotient`, `MeasureTheory.exists_isInfAlternatingOn_sub_isNonnegChargeOn_iff`, `MeasureTheory.exists_isInfAlternatingOn_sub_isNonnegChargeOn_iff_univ_le`, `MeasureTheory.natAltMinusChargeWitness`, `MeasureTheory.natAltMinusChargeWitness_spec`.

**Literature-linked results**

- *theorem, exact match* — Isomorphism-invariant, finitary, and product-closed set-function properties and property-constrained decomposition predicates. (4 declarations; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, exact match* — Tychonoff compactness transfer from finite partition quotients for general closed set-function properties, bounded monotonic sum/difference decompositions, and infinity-alternating-minus-charge decompositions. (10 declarations; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Lovász 2023](https://doi.org/10.48550/arxiv.2302.04704), *Submodular setfunctions on sigma-algebras*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*


### Monotonic Decompositions and Extremal Decomposition Norms

`PaperLib.MeasureTheory.SetAlgebra.Decompositions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Decompositions.lean) · 62 public theorems · 6 definitions · 726 lines

Flags: 2 formalization caveats

This module formalizes monotonic sum- and difference-decompositions of real-valued set functions on a set algebra `(α, ℬ)`, bounded decomposition predicates, finite-domain existence theorems, and the extremal decomposition quantities `‖φ‖_+` and `‖φ‖_-`:

- **Monotonic sum-decompositions**: `MeasureTheory.IsSumDecompOn` (`φ = φ₁ + φ₂` on `ℬ` with `φ₁` increasing submodular, `φ₂` decreasing submodular, and `φ₁ ∅ = φ₂ ∅ = 0`), implying `φ ∅ = 0`, `IsSubmodularOn ℬ φ`, and `φ ≤ φ₁` on `ℬ`, with closure under addition, nonnegative scaling, restriction, and partition quotients.
- **Monotonic diff-decompositions**: `MeasureTheory.IsDiffDecompOn` (`φ = φ₁ - φ₂` on `ℬ` with both `φ₁, φ₂` increasing submodular and vanishing at `∅`, without requiring `φ` to be submodular), with closure under addition, negation, subtraction, nonnegative scaling, restriction, and partition quotients.
- **`c`-bounded decompositions**: `MeasureTheory.IsCBoundedSumDecompOn` and `MeasureTheory.IsCBoundedDiffDecompOn`, linking `supNormOn ℬ φᵢ ≤ c * supNormOn ℬ φ` to boundedness of `φ` and partition-quotient bounds.
- **Finite-domain existence**: `MeasureTheory.exists_isSumDecompOn_of_finite` (for submodular `φ` with `φ ∅ = 0`) and `MeasureTheory.exists_isDiffDecompOn_of_finite` (for arbitrary `φ` with `φ ∅ = 0` via the strictly submodular quadratic cardinality compensator).
- **Extremal decomposition norms**: `MeasureTheory.sumDecompMin` (`‖φ‖_+`) and `MeasureTheory.diffDecompMin` (`‖φ‖_-`) with `BddBelow`, nonnegativity, guarded `sInf` bounds, and positive homogeneity.

**Main declarations**

- `MeasureTheory.IsSumDecompOn`, `MeasureTheory.isSumDecompOn_def`, `MeasureTheory.isSumDecompOn_iff`, `MeasureTheory.IsSumDecompOn.isSubmodularOn`, `MeasureTheory.IsSumDecompOn.partitionQuotient`.
- `MeasureTheory.IsDiffDecompOn`, `MeasureTheory.isDiffDecompOn_def`, `MeasureTheory.isDiffDecompOn_iff`, `MeasureTheory.IsDiffDecompOn.neg`, `MeasureTheory.IsDiffDecompOn.sub`, `MeasureTheory.IsDiffDecompOn.partitionQuotient`.
- `MeasureTheory.IsCBoundedSumDecompOn`, `MeasureTheory.isCBoundedSumDecompOn_def`, `MeasureTheory.isCBoundedSumDecompOn_iff`, `MeasureTheory.IsCBoundedDiffDecompOn`, `MeasureTheory.isCBoundedDiffDecompOn_def`, `MeasureTheory.isCBoundedDiffDecompOn_iff`.
- `MeasureTheory.exists_isSumDecompOn_of_finite`, `MeasureTheory.exists_isDiffDecompOn_of_finite`.
- `MeasureTheory.sumDecompMin`, `MeasureTheory.sumDecompMin_def`, `MeasureTheory.sumDecompMin_le_of_isSumDecompOn`, `MeasureTheory.le_sumDecompMin_of_forall`, `MeasureTheory.sumDecompMin_smul_of_nonneg`.
- `MeasureTheory.diffDecompMin`, `MeasureTheory.diffDecompMin_def`, `MeasureTheory.diffDecompMin_le_of_isDiffDecompOn`, `MeasureTheory.le_diffDecompMin_of_forall`, `MeasureTheory.diffDecompMin_smul_of_nonneg`.

**Literature-linked results**

- *theorem, exact match* — Monotonic sum-decomposition (increasing + decreasing submodular), monotonic difference-decomposition, c-bounded variants, and extremal decomposition norms. (6 declarations; Bérczi, Gehér, Imolay et al. 2024; Lovász 2023)
- *theorem, exact match* — Finite-domain existence of monotonic sum- and difference-decompositions, quotient stability, and variational bounds for the extremal decomposition norms. (9 declarations; Bérczi, Gehér, Imolay et al. 2024; Lovász 2023)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*; [Lovász 2023](https://doi.org/10.48550/arxiv.2302.04704), *Submodular setfunctions on sigma-algebras*


### Set-Function Isomorphisms and Intended-Domain Witnesses

`PaperLib.MeasureTheory.SetAlgebra.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/Isomorphism.lean) · 27 public theorems · 3 definitions · 718 lines

This module defines isomorphism of set functions on set algebras (`MeasureTheory.AreSetFnIso`), proves its equivalence-relation properties and invariance of all properties from the `PaperLib.MeasureTheory.SetAlgebra` hierarchy, and exhibits non-degenerate intended-domain positive and separation witnesses:

- **Set-function isomorphism**: `MeasureTheory.AreSetFnIso` (`∃ e : α ≃ β`, preserving measurability in both directions and intertwining the set functions), equivalence-relation API (`.refl`, `.symm`, `.trans`), preimage characterization `MeasureTheory.areSetFnIso_iff_preimage`, and invariance of `IsSetAlgebra`, `IsBoundedOn`, `supNormOn`, `MonotoneOn`, `AntitoneOn`, `IsSubmodularOn`, `IsSupermodularOn`, `IsModularOn`, `IsSumDecompOn`, `IsDiffDecompOn`, `IsCBoundedSumDecompOn`, `IsCBoundedDiffDecompOn`, `sumDecompMin`, and `diffDecompMin`.
- **Finite-cofinite algebra and infinite-domain witness**: `MeasureTheory.finiteCofiniteAlgebra`, a proper set algebra on `ℕ`, and `MeasureTheory.singleEdgeCutNat`, a bounded non-monotone non-modular submodular cut function on `ℕ` admitting a `1`-bounded sum-decomposition with `sumDecompMin Set.univ singleEdgeCutNat = 1` and strict partition-sum increase under refinement (`MeasureTheory.partitionSum_strict_witness`).

**Main declarations**

- `MeasureTheory.AreSetFnIso`, `MeasureTheory.areSetFnIso_def`, `MeasureTheory.areSetFnIso_iff`, `MeasureTheory.areSetFnIso_iff_mem_image`, `MeasureTheory.areSetFnIso_iff_preimage`, `MeasureTheory.AreSetFnIso.refl`, `MeasureTheory.AreSetFnIso.symm`, `MeasureTheory.AreSetFnIso.trans`, `MeasureTheory.AreSetFnIso.isSetAlgebra_iff`, `MeasureTheory.AreSetFnIso.isBoundedOn_iff`, `MeasureTheory.AreSetFnIso.supNormOn_eq`, `MeasureTheory.AreSetFnIso.monotoneOn_iff`, `MeasureTheory.AreSetFnIso.antitoneOn_iff`, `MeasureTheory.AreSetFnIso.isSubmodularOn_iff`, `MeasureTheory.AreSetFnIso.isSupermodularOn_iff`, `MeasureTheory.AreSetFnIso.isModularOn_iff`, `MeasureTheory.AreSetFnIso.exists_isSumDecompOn_iff`, `MeasureTheory.AreSetFnIso.exists_isDiffDecompOn_iff`, `MeasureTheory.AreSetFnIso.exists_isCBoundedSumDecompOn_iff`, `MeasureTheory.AreSetFnIso.exists_isCBoundedDiffDecompOn_iff`, `MeasureTheory.AreSetFnIso.sumDecompMin_eq`, `MeasureTheory.AreSetFnIso.diffDecompMin_eq`, `MeasureTheory.areSetFnIso_partitionQuotient_of_equiv`.
- `MeasureTheory.finiteCofiniteAlgebra`, `MeasureTheory.isSetAlgebra_finiteCofiniteAlgebra`, `MeasureTheory.finiteCofiniteAlgebra_nat_ne_univ`, `MeasureTheory.singleEdgeCutNat`, `MeasureTheory.singleEdgeCutNat_witness`, `MeasureTheory.partitionSum_strict_witness`.

**Literature-linked results**

- *theorem, exact match* — Set-function isomorphism relation on set algebras, the finite-cofinite algebra on N, and a single-edge cut witness. (3 declarations; Bérczi, Gehér, Imolay et al. 2024; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, exact match* — Isomorphism invariance of sup-norm, submodularity, monotonic sum/difference decompositions, and extremal decomposition norms. (8 declarations; Bérczi, Gehér, Imolay et al. 2024; Bhaskara Rao & Bhaskara Rao 1983)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*


### Partition Algebras, Quotient Set Functions, and Refinement Sums

`PaperLib.MeasureTheory.SetAlgebra.PartitionQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/SetAlgebra/PartitionQuotient.lean) · 60 public theorems · 5 definitions · 680 lines

This module builds the finite-partition quotient machinery on top of `PaperLib.MeasureTheory.SetAlgebra.Basic` for a set algebra `(α, ℬ)` and finite partitions `P : Finpartition S`:

- **Partition lifting and refinement maps**: `MeasureTheory.partitionLift` sends `A : Set P.parts` to the union `⋃ p ∈ A, p.1`, forming an order-preserving Boolean homomorphism into `Set α` (`partitionLift_union`, `partitionLift_inter`, `partitionLift_sdiff`, `partitionLift_compl`, `partitionLift_subset_iff`, `partitionLift_strictMono`), and `MeasureTheory.partitionRefineMap` sends parts of a refinement `Q ≤ P` to their containing parts in `P`.
- **Partition algebras**: `MeasureTheory.partitionAlgebra` (`ℬ_𝒬 = Set.range (partitionLift P)`), showing `isSetAlgebra_partitionAlgebra` on `Set.univ`, inclusion in `ℬ` for measurable partitions (`partitionAlgebra_subset`), and enlargement under refinement (`partitionAlgebra_mono`).
- **Quotient set functions**: `MeasureTheory.partitionQuotient` (`φ / 𝒬`), preserving vanishing at `∅`, `MonotoneOn`, `AntitoneOn`, `IsBoundedOn`, `supNormOn` bounds, `IsSubmodularOn`, `IsSupermodularOn`, `IsModularOn`, and finitariness of submodularity on set algebras (`isSubmodularOn_iff_forall_partitionQuotient`).
- **Refinement sums**: `MeasureTheory.partitionSum` (`∑ A ∈ P.parts, φ A`), finite disjoint subadditivity (`le_sum_of_pairwiseDisjoint_of_isSubmodularOn`), refinement monotonicity `MeasureTheory.partitionSum_le_of_le`, and exact equality for modular functions (`IsModularOn.partitionSum_eq`).

**Main declarations**

- `MeasureTheory.partitionLift`, `MeasureTheory.partitionLift_def`, `MeasureTheory.partitionLift_mem`, `MeasureTheory.partitionLift_subset_iff`, `MeasureTheory.partitionLift_injective`, `MeasureTheory.partitionLift_strictMono`.
- `MeasureTheory.partitionRefineMap`, `MeasureTheory.subset_partitionRefineMap`, `MeasureTheory.partitionRefineMap_eq_iff`, `MeasureTheory.partitionRefineMap_surjective`, `MeasureTheory.partitionLift_preimage_partitionRefineMap`.
- `MeasureTheory.partitionAlgebra`, `MeasureTheory.partitionAlgebra_def`, `MeasureTheory.mem_partitionAlgebra_iff`, `MeasureTheory.isSetAlgebra_partitionAlgebra`, `MeasureTheory.partitionAlgebra_subset`, `MeasureTheory.partitionAlgebra_mono`.
- `MeasureTheory.partitionQuotient`, `MeasureTheory.partitionQuotient_def`, `MeasureTheory.partitionQuotient_apply`, `MeasureTheory.supNormOn_partitionQuotient_eq`, `MeasureTheory.supNormOn_partitionQuotient_le`, `MeasureTheory.supNormOn_partitionQuotient_le_of_le`, `MeasureTheory.isSubmodularOn_partitionQuotient_iff`, `MeasureTheory.exists_isAlgebraPartition_pair`, `MeasureTheory.isSubmodularOn_iff_forall_partitionQuotient`.
- `MeasureTheory.partitionSum`, `MeasureTheory.partitionSum_def`, `MeasureTheory.le_sum_of_pairwiseDisjoint_of_isSubmodularOn`, `MeasureTheory.le_partitionSum`, `MeasureTheory.partitionSum_le_of_le`, `MeasureTheory.IsModularOn.partitionSum_eq`.

**Literature-linked results**

- *theorem, exact match* — Boolean partition lift homomorphism, refinement projection, generated finite subalgebra, quotient set function, and partition sum. (5 declarations; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, exact match* — Equivalence of submodularity with finite-partition-quotient submodularity and monotonicity of partition sums under refinement. (6 declarations; Lovász 2023; Bérczi, Gehér, Imolay et al. 2024; Fujishige 2005)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Lovász 2023](https://doi.org/10.48550/arxiv.2302.04704), *Submodular setfunctions on sigma-algebras*; [Bérczi, Gehér, Imolay et al. 2024](https://doi.org/10.48550/arxiv.2406.04728), *Monotonic Decompositions of Submodular Set Functions*


