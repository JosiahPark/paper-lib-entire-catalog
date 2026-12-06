# Conditionally Free Probability

Area `PaperLib.Probability.ConditionallyFreeProbability` of DeepMind's PaperLib: 13 modules, 274 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Boolean/Basic` | 19 | Boolean Independence of Non-Unital Subalgebras and Elements |
| `Boolean/Characterization` | 12 | Mixed-Cumulant Characterization of Boolean Independence and Multiplicative Free Cumulants |
| `Boolean/Cumulant` | 19 | Interval Partitions and Boolean Cumulants |
| `Boolean/Product` | 14 | Boolean Cumulants with Products as Arguments |
| `Cumulant/Basic` | 28 | Conditionally Free Cumulants: Recursion, Specializations, and Multilinearity |
| `Cumulant/Characterization` | 10 | Mixed-Cumulant Characterization and Additivity of Conditionally Free Cumulants |
| `Cumulant/Product` | 7 | Conditionally Free Cumulants: Products as Arguments, Order-Three Formula, and Separation |
| `Independence` | 38 | Conditionally Free Independence of Subalgebras and Elements |
| `Series/Basic` | 19 | Multivariate Cumulant Generating Series and the Boolean Functional Equation |
| `Series/Convolution` | 52 | Moment-Series Duality, Point-Mass Characters, and Boolean/Free Convolutions |
| `Series/Functional` | 12 | Multivariate BLS and Voiculescu Functional Equations |
| `Series/Transform` | 24 | Conditionally Free and Monotone Convolutions and Two-State Transforms |
| `Series/Univariate` | 20 | Univariate Conditionally Free Cumulant Series and the C-Free R-Transform |

### Boolean Independence of Non-Unital Subalgebras and Elements

`PaperLib.Probability.ConditionallyFreeProbability.Boolean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Boolean/Basic.lean) · 19 public theorems · 8 definitions · 424 lines

This module defines Boolean independence for families of non-unital subalgebras and elements with respect to a linear functional over a commutative semiring, establishes its functoriality and low-order mixed-moment factorizations, and constructs $3 \times 3$ rational matrix witnesses showing non-vacuity, non-tautology, and strict separation from Voiculescu free independence.

**Main declarations**

- `ProbabilityTheory.IsBooleanIndependent`: Boolean independence of non-unital subalgebras `I : ι → NonUnitalSubalgebra R A` with respect to `φ : A →ₗ[R] R`.
- `ProbabilityTheory.IsBooleanIndependentElements`: Boolean independence of elements `a : ι → A` via their generated non-unital subalgebras `NonUnitalAlgebra.adjoin R {a i}`.
- `ProbabilityTheory.IsBooleanIndependent.mono`, `ProbabilityTheory.IsBooleanIndependent.comp`, `ProbabilityTheory.IsBooleanIndependent.map`, `ProbabilityTheory.IsBooleanIndependent.comap`: functorial stability of Boolean independence under subalgebra shrinking, injective reindexing, and non-unital algebra homomorphisms.
- `ProbabilityTheory.IsBooleanIndependent.apply_mul_of_ne` and `ProbabilityTheory.IsBooleanIndependent.apply_mul_mul_of_ne`: order-two and alternating order-three mixed-moment factorizations.
- `ProbabilityTheory.exists_isBooleanIndependent_and_not`, `ProbabilityTheory.exists_isBooleanIndependentElements_and_not_isFreelyIndependentElements`, and `ProbabilityTheory.exists_not_isBooleanIndependentElements`: $3 \times 3$ rational matrix witnesses for non-vacuity, separation from free independence, and non-tautology.

**Sources**: [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Mixed-Cumulant Characterization of Boolean Independence and Multiplicative Free Cumulants

`PaperLib.Probability.ConditionallyFreeProbability.Boolean.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Boolean/Characterization.lean) · 12 public theorems · 2 definitions · 446 lines

This module establishes multilinearity of Boolean cumulants, characterizes Boolean independence via the vanishing of mixed Boolean cumulants (without normalization `φ 1 = 1`), deduces additivity of Boolean cumulants on Boolean independent subalgebras and elements, and proves the vanishing of higher Voiculescu free cumulants for normalized multiplicative functionals.

**Main declarations**

- `ProbabilityTheory.booleanCumulant_update_add`, `ProbabilityTheory.booleanCumulant_eq_zero_of_apply_eq_zero`, and `ProbabilityTheory.booleanCumulant_update_smul`: multilinearity of Boolean cumulants.
- `ProbabilityTheory.IsBooleanIndependent.booleanCumulant_eq_zero`, `ProbabilityTheory.isBooleanIndependent_of_booleanCumulant_eq_zero`, and `ProbabilityTheory.isBooleanIndependent_iff_booleanCumulant_eq_zero`: characterization of Boolean independence via vanishing of mixed Boolean cumulants.
- `ProbabilityTheory.IsBooleanIndependent.booleanCumulant_sum`, `ProbabilityTheory.IsBooleanIndependent.booleanCumulant_add`, `ProbabilityTheory.IsBooleanIndependentElements.booleanCumulant_sum`, and `ProbabilityTheory.IsBooleanIndependentElements.booleanCumulant_add`: additivity of Boolean cumulants on Boolean independent families.
- `ProbabilityTheory.freeCumulant_eq_zero_of_map_mul` and `ProbabilityTheory.freeCumulant_eq_zero_of_map_mul_of_apply_eq_zero`: vanishing of free cumulants of order at least two (and all orders on centered elements) for multiplicative normalized functionals.

**Sources**: [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


### Interval Partitions and Boolean Cumulants

`PaperLib.Probability.ConditionallyFreeProbability.Boolean.Cumulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Boolean/Cumulant.lean) · 19 public theorems · 5 definitions · 727 lines

This module enumerates interval partitions of a finite linearly ordered set and develops interval-partition Boolean cumulants, their multiplicative partition extension, the first-element recurrence, the Boolean moment–cumulant bijection, uniqueness of Boolean cumulants, and order-preserving reindexing invariance.

**Main declarations**

- `ProbabilityTheory.card_filter_isIntervalPartition`: enumeration $\#\{\pi \in \mathrm{Part}(s) \mid \pi \in \mathrm{Int}(s)\} = 2^{\#s - 1}$ for nonempty `s`.
- `ProbabilityTheory.booleanCumulant`: interval-partition Boolean cumulants $b_s^\varphi(a)$ defined by explicit Möbius inversion over `Finpartition.IsIntervalPartition`.
- `ProbabilityTheory.partitionBooleanCumulant`: multiplicative extension $b_\pi^\varphi(a)$ of Boolean cumulants over blocks of a partition.
- `ProbabilityTheory.booleanCumulant_eq_sub`: first-element recurrence for Boolean cumulants.
- `ProbabilityTheory.booleanCumulant_pair` and `ProbabilityTheory.booleanCumulant_const_of_card_eq_two`: second-order covariance and variance formulas.
- `ProbabilityTheory.apply_prod_eq_sum_prod_booleanCumulant`, `ProbabilityTheory.apply_prod_eq_sum_partitionBooleanCumulant`, `ProbabilityTheory.apply_prod_ofFn_eq_sum_prod_booleanCumulant`, `ProbabilityTheory.apply_pow_card_eq_sum_prod_booleanCumulant`, and `ProbabilityTheory.booleanCumulant_eq_of_forall_apply_prod_eq_sum_prod`: the Boolean moment–cumulant formula and uniqueness of Boolean cumulants.
- `ProbabilityTheory.booleanCumulant_comp_of_strictMonoOn` and `ProbabilityTheory.booleanCumulant_eq_booleanCumulant_comp_orderEmbOfFin`: invariance of Boolean cumulants under strictly monotone reindexing and reduction to `Fin #s`.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Boolean Cumulants with Products as Arguments

`PaperLib.Probability.ConditionallyFreeProbability.Boolean.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Boolean/Product.lean) · 14 public theorems · 9 definitions · 632 lines

Let `φ : A → R` be a function on a monoid with values in a commutative ring, `a : α → A` a word indexed by a finite set `s` of positions in a linear order, and `f : α → β` a map to a linear order that is monotone on `s`. Grouping consecutive letters of `a` along the fibres of `f` yields the grouped word `TauCeti.fiberProd a s f` on `s.image f`, while pulling back the discrete partition `⊥` along `f` yields the interval partition `σ_f = TauCeti.NoncrossingPartition.comap hf ⊥` of `s` into the fibres of `f`.

**Main declarations**

- `Finpartition.isIntervalPartition_comap_iff`, `Finpartition.IsIntervalPartition.comap`, `Finpartition.IsIntervalPartition.inf`, `Finpartition.IsIntervalPartition.restrict`, `Finpartition.IsIntervalPartition.bind`, and `Finpartition.IsIntervalPartition.sup`: stability of interval partitions under monotone pullbacks, meets, restrictions, juxtapositions, and joins in `TauCeti.NoncrossingPartition s`.
- `TauCeti.NoncrossingPartition.comapIntervalOrderIso`: order isomorphism between interval partitions of `s.image f` and interval partitions of `s` above `comap hf ⊥`.
- `ProbabilityTheory.partitionMoment_eq_sum_partitionBooleanCumulant`: moment–cumulant expansion of `partitionMoment φ a ρ.1` over interval partitions refining an interval partition `ρ`.
- `ProbabilityTheory.partitionBooleanCumulant_fiberProd`, `ProbabilityTheory.booleanCumulant_fiberProd`, and `ProbabilityTheory.booleanCumulant_fiberProd_eq_sum_prod`: Boolean cumulants with products as arguments along any map monotone on `s`.
- `ProbabilityTheory.booleanCumulant_mul_pair_eq_sum`: adjacent-pair specialization expanding `booleanCumulant φ (fun k ↦ w (2 * k) * w (2 * k + 1)) univ` over interval partitions complementary to `TauCeti.NoncrossingPartition.pairComap n ⊥`.
- `ProbabilityTheory.exists_booleanCumulant_mul_pair_witness`: non-commutative $2 \times 2$ rational matrix witness confirming non-vacuity of the adjacent-pair Boolean product formula.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Krawczyk & Speicher 2000](https://doi.org/10.1006/jcta.1999.3032), *Combinatorics of Free Cumulants*


### Conditionally Free Cumulants: Recursion, Specializations, and Multilinearity

`PaperLib.Probability.ConditionallyFreeProbability.Cumulant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Cumulant/Basic.lean) · 28 public theorems · 3 definitions · 534 lines

Following Bożejko, Leinert, and Speicher (1996), the *conditionally free cumulants* $K_{\varphi, \psi, s}(a)$ and *inner–outer partition cumulants* $K_{\varphi, \psi, \pi}(a)$ of a word `a : α → A` along a finite subset `s` of a linear order `α` with respect to `φ, ψ : A → R` are defined by strong recursion on `#s` via the non-crossing moment–cumulant relation $$ \varphi\!\left(\prod_{x \in s}^{\to} a_x\right) = \sum_{\pi \in \mathrm{NC}(s)} \left(\prod_{B \in \mathrm{Outer}(\pi)} K_{\varphi, \psi, B}(a)\right) \left(\prod_{B \in \mathrm{Inner}(\pi)} \kappa^\psi_B(a)\right). $$ This module establishes the recursive definition, the moment–cumulant formula and uniqueness, first- and second-order formulas, the free (`φ = ψ`) and Boolean (vanishing inner `ψ`-cumulants) specializations, multilinearity in each entry, unit vanishing, and scalar-shift invariance.

**Main declarations**

- `ProbabilityTheory.cFreeCumulant`, `ProbabilityTheory.partitionCFreeCumulant`, `ProbabilityTheory.apply_prod_eq_sum_partitionCFreeCumulant`, `ProbabilityTheory.apply_prod_ofFn_eq_sum_partitionCFreeCumulant`, `ProbabilityTheory.apply_pow_card_eq_sum_partitionCFreeCumulant`, `ProbabilityTheory.cFreeCumulant_eq_of_forall_apply_prod_eq_sum`: inner–outer moment–cumulant bijection and uniqueness.
- `ProbabilityTheory.cFreeCumulant_empty`, `ProbabilityTheory.cFreeCumulant_singleton`, `ProbabilityTheory.cFreeCumulant_pair`, `ProbabilityTheory.cFreeCumulant_const_of_card_eq_two`: low-order formulas of orders zero, one, and two.
- `ProbabilityTheory.cFreeCumulant_self`, `ProbabilityTheory.cFreeCumulant_eq_booleanCumulant_of_freeCumulant_eq_zero`, `ProbabilityTheory.cFreeCumulant_eq_booleanCumulant_of_map_mul`: diagonal free specialization and Boolean specializations.
- `ProbabilityTheory.cFreeCumulant_update_add`, `ProbabilityTheory.cFreeCumulant_update_zero`, `ProbabilityTheory.cFreeCumulant_eq_zero_of_apply_eq_zero`, `ProbabilityTheory.cFreeCumulant_update_smul`, `ProbabilityTheory.cFreeCumulantMultilinear`: entrywise additivity, homogeneity, and multilinear bundling.
- `ProbabilityTheory.cFreeCumulant_eq_zero_of_apply_eq_one`, `ProbabilityTheory.cFreeCumulant_add_algebraMap`, `ProbabilityTheory.cFreeCumulant_algebraMap`: unit vanishing and scalar-shift invariance.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


### Mixed-Cumulant Characterization and Additivity of Conditionally Free Cumulants

`PaperLib.Probability.ConditionallyFreeProbability.Cumulant.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Cumulant/Characterization.lean) · 10 public theorems · 0 definitions · 539 lines

Following Bożejko, Leinert, and Speicher (1996, Theorem 3.1 and Proposition 3.2), this module characterizes conditional freeness of a family of unital subalgebras `B : ι → Subalgebra R A` with respect to normalized linear functionals `(φ, ψ)` (`φ 1 = 1`, `ψ 1 = 1`) by the simultaneous vanishing of all mixed Voiculescu `ψ`-free cumulants and all mixed `(φ, ψ)`-conditionally free cumulants (`ProbabilityTheory.isConditionallyFree_iff_cFreeCumulant_eq_zero`), extends this criterion to generating sets (`ProbabilityTheory.isConditionallyFree_adjoin_iff_cFreeCumulant_eq_zero`) and elements (`ProbabilityTheory.isConditionallyFreeElements_iff_cFreeCumulant_eq_zero`), and deduces the additivity of conditionally free cumulants on conditionally free families (`ProbabilityTheory.IsConditionallyFree.cFreeCumulant_sum`, `ProbabilityTheory.IsConditionallyFree.cFreeCumulant_add`, `ProbabilityTheory.IsConditionallyFreeElements.cFreeCumulant_sum`, `ProbabilityTheory.IsConditionallyFreeElements.cFreeCumulant_add`).

**Main declarations**

- `ProbabilityTheory.IsConditionallyFree.cFreeCumulant_eq_zero`: vanishing of mixed conditionally free cumulants along any finite index set `s` for conditionally free subalgebras.
- `ProbabilityTheory.isConditionallyFree_of_cFreeCumulant_eq_zero`: sufficiency of vanishing mixed `ψ`-free and `(φ, ψ)`-conditionally free cumulants (with no normalization assumption).
- `ProbabilityTheory.isConditionallyFree_iff_cFreeCumulant_eq_zero`: full equivalence between conditional freeness and vanishing of mixed cumulants for normalized `(φ, ψ)`.
- `ProbabilityTheory.isConditionallyFree_adjoin_of_cFreeCumulant_eq_zero`, `ProbabilityTheory.isConditionallyFree_adjoin_iff_cFreeCumulant_eq_zero`: generator test for conditional freeness of `Algebra.adjoin R (G i)`.
- `ProbabilityTheory.isConditionallyFreeElements_iff_cFreeCumulant_eq_zero`: mixed-cumulant characterization for families of elements.
- `ProbabilityTheory.IsConditionallyFree.cFreeCumulant_sum`, `ProbabilityTheory.IsConditionallyFree.cFreeCumulant_add`, `ProbabilityTheory.IsConditionallyFreeElements.cFreeCumulant_sum`, `ProbabilityTheory.IsConditionallyFreeElements.cFreeCumulant_add`: additivity of conditionally free cumulants on conditionally free subalgebras and elements.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


### Conditionally Free Cumulants: Products as Arguments, Order-Three Formula, and Separation

`PaperLib.Probability.ConditionallyFreeProbability.Cumulant.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Cumulant/Product.lean) · 7 public theorems · 1 definitions · 707 lines

For any map `f : α → β` monotone on a finite subset `s : Finset α`, this module proves the Krawczyk–Speicher / Bożejko–Leinert–Speicher formula for conditionally free cumulants and inner–outer partition cumulants with products as arguments (`ProbabilityTheory.cFreeCumulant_fiberProd` and `ProbabilityTheory.partitionCFreeCumulant_fiberProd`), deduces strictly monotone reindexing invariance (`ProbabilityTheory.cFreeCumulant_comp_of_strictMonoOn`) and scalar scaling (`ProbabilityTheory.cFreeCumulant_smul`), establishes the explicit third-order conditionally free cumulant formula (`ProbabilityTheory.cFreeCumulant_triple`) in which the first inner `ψ`-cumulant appears on the partition `{{i, k}, {j}}`, and exhibits an explicit rational witness on `ℚ × ℚ` separating conditionally free, free, and Boolean cumulants at order three.

**Main declarations**

- `ProbabilityTheory.cFreeCumulant_fiberProd`, `ProbabilityTheory.partitionCFreeCumulant_fiberProd`: products-as-arguments formulas along monotone maps on finite sets.
- `ProbabilityTheory.cFreeCumulant_comp_of_strictMonoOn`, `ProbabilityTheory.cFreeCumulant_eq_cFreeCumulant_comp_orderEmbOfFin`: order-preserving reindexing invariance and reduction to `Fin #s`.
- `ProbabilityTheory.cFreeCumulant_smul`: simultaneous scalar multiplication of all letters.
- `ProbabilityTheory.cFreeCumulant_triple`: explicit third-order conditionally free cumulant formula for `i < j < k`.
- `ProbabilityTheory.exists_cFreeCumulant_ne_freeCumulant_and_ne_booleanCumulant`: explicit witness on `ℚ × ℚ` separating `cFreeCumulant φ ψ`, `freeCumulant φ`, and `booleanCumulant φ` at order 3.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*; [Krawczyk & Speicher 2000](https://doi.org/10.1006/jcta.1999.3032), *Combinatorics of Free Cumulants*


### Conditionally Free Independence of Subalgebras and Elements

`PaperLib.Probability.ConditionallyFreeProbability.Independence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Independence.lean) · 38 public theorems · 6 definitions · 1,037 lines

Let `A` be a unital algebra over a commutative semiring `R` equipped with a pair of linear functionals `(φ, ψ)` (`φ, ψ : A →ₗ[R] R`). Following Bożejko, Leinert, and Speicher (1996), a family of unital subalgebras `B : ι → Subalgebra R A` is *conditionally freely independent* (or *c-free*) with respect to `(φ, ψ)` if:

1. the family `B` is freely independent with respect to the conditioning functional `ψ` (`TauCeti.IsFreelyIndependent ψ B`), and
2. for every nonempty alternating word `w = [(i₁, a₁), …, (iₙ, aₙ)]` whose letters satisfy `aⱼ ∈ B iⱼ` and are `ψ`-centered (`ψ aⱼ = 0`), the primary functional `φ` factorizes across the letters: `φ (a₁ * ⋯ * aₙ) = φ a₁ * ⋯ * φ aₙ`.

**Main declarations**

- `ProbabilityTheory.IsConditionallyFree`, `ProbabilityTheory.isConditionallyFree_def`, `ProbabilityTheory.isConditionallyFree_iff`, `ProbabilityTheory.IsConditionallyFree.isFreelyIndependent`, `ProbabilityTheory.IsConditionallyFree.apply_prod_eq_prod`, `ProbabilityTheory.IsConditionallyFree.apply_prod_eq_prod_of_one`: conditional free independence of subalgebras `B : ι → Subalgebra R A` with respect to `(φ, ψ)`.
- `ProbabilityTheory.IsConditionallyFreeElements`, `ProbabilityTheory.isConditionallyFreeElements_def`, `ProbabilityTheory.isConditionallyFreeElements_iff`, `ProbabilityTheory.IsConditionallyFreeElements.isFreelyIndependentElements`, `ProbabilityTheory.isConditionallyFreeElements_iff_polynomial`: conditional free independence of elements `a : ι → A` and its univariate polynomial characterization.
- `ProbabilityTheory.isConditionallyFree_self_iff`, `ProbabilityTheory.isConditionallyFreeElements_self_iff`, `ProbabilityTheory.isConditionallyFree_of_subsingleton`, `ProbabilityTheory.isConditionallyFreeElements_of_subsingleton`: diagonal specialization to `TauCeti.IsFreelyIndependent` and automatic conditional freeness over subsingleton index types.
- `ProbabilityTheory.IsConditionallyFree.mono`, `ProbabilityTheory.IsConditionallyFree.comp`, `ProbabilityTheory.IsConditionallyFree.map`, `ProbabilityTheory.IsConditionallyFree.comap`, `ProbabilityTheory.isConditionallyFree_domRestrict_iff`, `ProbabilityTheory.IsConditionallyFreeElements.comp`, `ProbabilityTheory.IsConditionallyFreeElements.map`, `ProbabilityTheory.isConditionallyFreeElements_map_iff`, `ProbabilityTheory.isConditionallyFreeElements_domRestrict_iff`: functoriality and scalar restriction.
- `ProbabilityTheory.IsConditionallyFree.apply_mul_of_ne`, `ProbabilityTheory.IsConditionallyFree.apply_mul_mul_of_ne`, `ProbabilityTheory.IsConditionallyFree.apply_mul_mul_mul_of_ne`, `ProbabilityTheory.IsConditionallyFreeElements.apply_mul_of_ne`, `ProbabilityTheory.IsConditionallyFreeElements.apply_mul_mul_of_ne`, `ProbabilityTheory.IsConditionallyFreeElements.apply_mul_mul_mul_of_ne`: alternating mixed-moment identities of orders two, three, and four.
- `ProbabilityTheory.IsConditionallyFree.eqOn_iSup`, `ProbabilityTheory.IsConditionallyFree.eq_of_iSup_eq_top`, `ProbabilityTheory.IsConditionallyFree.iSup_fiber`, `ProbabilityTheory.IsConditionallyFreeElements.iSup_fiber`, `ProbabilityTheory.IsConditionallyFreeElements.adjoin_image_fiber`, `ProbabilityTheory.IsConditionallyFreeElements.eqOn_adjoin_range`, `ProbabilityTheory.IsConditionallyFreeElements.eq_of_adjoin_range_eq_top`: uniqueness on generated subalgebras and associativity under fiber grouping.
- `ProbabilityTheory.exists_isConditionallyFree_and_not`, `ProbabilityTheory.exists_isConditionallyFreeElements_and_not_isFreelyIndependentElements`, `ProbabilityTheory.exists_not_isConditionallyFreeElements`: domain-authentic `4 × 4` rational matrix separation and non-tautology witnesses.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


### Multivariate Cumulant Generating Series and the Boolean Functional Equation

`PaperLib.Probability.ConditionallyFreeProbability.Series.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Series/Basic.lean) · 19 public theorems · 2 definitions · 533 lines

This module defines the multivariate Boolean and conditionally free cumulant generating series in the noncommutative word-series ring `TauCeti.WordSeries ι R`, establishes their coefficient APIs, diagonal free and multiplicative Boolean specializations, moment-determination bijections, and proves the multivariate Boolean functional equation `(1 - η^φ) * M^φ = 1` (equivalently `η^φ = 1 - (M^φ)⁻¹` and `M^φ = (1 - η^φ)⁻¹`).

**Main declarations**

- `ProbabilityTheory.jointBooleanCumulantSeries`, `ProbabilityTheory.jointCFreeCumulantSeries`, `ProbabilityTheory.coeff_jointBooleanCumulantSeries`, `ProbabilityTheory.coeff_jointCFreeCumulantSeries`, `ProbabilityTheory.coeff_jointBooleanCumulantSeries_ofFn`, `ProbabilityTheory.coeff_jointCFreeCumulantSeries_ofFn`, `ProbabilityTheory.jointCFreeCumulantSeries_self`, `ProbabilityTheory.jointCFreeCumulantSeries_eq_jointBooleanCumulantSeries_of_map_mul`, `ProbabilityTheory.jointBooleanCumulantSeries_congr`, `ProbabilityTheory.jointMomentSeries_eq_of_jointBooleanCumulantSeries_eq`, `ProbabilityTheory.jointCFreeCumulantSeries_congr`, `ProbabilityTheory.jointMomentSeries_eq_of_jointCFreeCumulantSeries_eq`: multivariate Boolean and conditionally free cumulant generating series, specializations, and determination of moments.
- `ProbabilityTheory.jointMomentSeries_eq_one_add_jointBooleanCumulantSeries_mul`, `ProbabilityTheory.one_sub_jointBooleanCumulantSeries_mul_jointMomentSeries`, `ProbabilityTheory.jointMomentSeries_mul_one_sub_jointBooleanCumulantSeries`, `ProbabilityTheory.jointBooleanCumulantSeries_eq_one_sub_invUnit`, `ProbabilityTheory.jointMomentSeries_eq_invOneSub_jointBooleanCumulantSeries`: the multivariate Boolean functional equation `η^φ = 1 - (M^φ)⁻¹`.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Moment-Series Duality, Point-Mass Characters, and Boolean/Free Convolutions

`PaperLib.Probability.ConditionallyFreeProbability.Series.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Series/Convolution.lean) · 52 public theorems · 7 definitions · 640 lines

This module equips the linear dual `StarAlgebra.SelfAdjointFreeAlgebra R ι →ₗ[R] R` with its canonical multivariate moment-series isomorphism `WordSeries ι R`, characterizes point-mass characters `deltaFunctional`, constructs the inverse moment-series map `momentSeriesOfRSeries` from Voiculescu's left-shift inverse, and defines multivariate Boolean and free additive convolutions and convolution powers.

**Main declarations**

- `ProbabilityTheory.functionalEquivWordSeries`: canonical `R`-linear isomorphism `(StarAlgebra.SelfAdjointFreeAlgebra R ι →ₗ[R] R) ≃ₗ[R] TauCeti.WordSeries ι R` taking `φ` to `jointMomentSeries φ SelfAdjointFreeAlgebra.X`.
- `ProbabilityTheory.deltaFunctional`: point-mass character `δ_a` on `SelfAdjointFreeAlgebra R ι`, with explicit formulas for its moment, Boolean cumulant, and free cumulant series.
- `ProbabilityTheory.momentSeriesOfRSeries`: unique normalized moment series with prescribed free cumulant series `r` (`WordSeries.invLeft (WordSeries.invUnit (1 + r))`).
- `ProbabilityTheory.boolConv`, `ProbabilityTheory.boolConvPow`: multivariate Boolean convolution and convolution powers, with cumulant additivity, uniqueness, commutativity, associativity, and unit `deltaFunctional 0`.
- `ProbabilityTheory.freeConv`, `ProbabilityTheory.freeConvPow`: multivariate free convolution and convolution powers, with cumulant additivity, uniqueness, commutativity, associativity, and unit `deltaFunctional 0`.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Multivariate BLS and Voiculescu Functional Equations

`PaperLib.Probability.ConditionallyFreeProbability.Series.Functional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Series/Functional.lean) · 12 public theorems · 2 definitions · 762 lines

This module establishes the prime non-crossing partition expansion of Boolean cumulants in terms of conditionally free and free cumulants, the left/right multiplicative shift commutation law `s * substRight f s = substLeft f s * s`, the multivariate Bożejko–Leinert–Speicher (BLS) functional equations relating `jointBooleanCumulantSeries`, `jointCFreeCumulantSeries`, and `TauCeti.jointMomentSeries`, their formal compositional inversions, and Voiculescu's multivariate free functional equations.

**Main declarations**

- `ProbabilityTheory.booleanCumulant_eq_sum_isNCPrime_cFreeCumulant`: prime non-crossing partition expansion expressing Boolean cumulants via conditionally free and free cumulants.
- `ProbabilityTheory.mul_substRight_eq_substLeft_mul`: commutation law between left and right multiplicative shift substitutions on `TauCeti.WordSeries ι R`.
- `ProbabilityTheory.jointBooleanCumulantSeries_mul_jointMomentSeries_eq_substRight`, `ProbabilityTheory.jointMomentSeries_mul_jointBooleanCumulantSeries_eq_substLeft`, `ProbabilityTheory.jointBooleanCumulantSeries_eq_invUnit_mul_substLeft`, `ProbabilityTheory.jointBooleanCumulantSeries_eq_substRight_mul_invUnit`, `ProbabilityTheory.jointCFreeCumulantSeries_eq_substLeft_invLeft`, `ProbabilityTheory.jointCFreeCumulantSeries_eq_substRight_invRight`: multivariate BLS functional equations and formal inversions.
- `ProbabilityTheory.jointMomentSeries_eq_one_add_substRight_jointRSeries`, `ProbabilityTheory.jointMomentSeries_eq_one_add_substLeft_jointRSeries`, `ProbabilityTheory.jointRSeries_eq_substLeft_invLeft_sub_one`, `ProbabilityTheory.jointRSeries_eq_substRight_invRight_sub_one`: Voiculescu's multivariate free functional equations and inversions in both shift conventions.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


### Conditionally Free and Monotone Convolutions and Two-State Transforms

`PaperLib.Probability.ConditionallyFreeProbability.Series.Transform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Series/Transform.lean) · 24 public theorems · 3 definitions · 529 lines

This module builds on `Series.Convolution` to define and establish the algebraic laws of:

- **Conditionally free convolution** `cFreeConv` ($\boxplus_c$) on `StarAlgebra.SelfAdjointFreeAlgebra R ι →ₗ[R] R`, characterized by additivity of the multivariate c-free cumulant series $R^{\varphi_1,\psi_1} + R^{\varphi_2,\psi_2}$ relative to $\psi_1 \boxplus \psi_2$.
- **Monotone convolution** `monotoneConv` ($\triangleright$), defined via left multiplicative shift composition $M^{\tau \triangleright \psi} = \mathrm{substLeft}(M^\tau, M^\psi) \cdot M^\psi$, associative with unit $\delta_0$, satisfying Anshelevich's point-mass Boolean identity $\delta_{\mathbf{a}} \triangleright \psi = \delta_{\mathbf{a}} \uplus \psi$, and proven non-commutative via an explicit witness.
- **Two-state transformation** `twoStatePhi` ($\Phi[\rho, \psi]$), mapping a pair of functionals to the unique normalized functional whose c-free cumulant series relative to $\psi$ equals the free cumulant series $R^\rho$, intertwining free and c-free convolution and recovering the Boolean–free correspondence at $\psi = \delta_0$.

**Main declarations**

- `ProbabilityTheory.cFreeConv`: multivariate conditionally free convolution, with cumulant additivity, uniqueness, commutativity, associativity, free and Boolean specializations, and unit.
- `ProbabilityTheory.monotoneConv`: multivariate monotone convolution, with associativity, unit `deltaFunctional 0`, point-mass Boolean identity `δ_a ▷ ψ = δ_a ⊎ ψ`, and non-commutativity witness `exists_monotoneConv_ne_comm`.
- `ProbabilityTheory.twoStatePhi`: two-state transformation `Φ[ρ, ψ]`, with cumulant characterization, uniqueness, diagonal/Boolean specializations, and c-free/free intertwining.
- `ProbabilityTheory.exists_monotoneConv_ne_comm`, `ProbabilityTheory.exists_freeConv_ne_boolConv`: explicit non-commutativity and separation witnesses on `SelfAdjointFreeAlgebra ℚ (Fin 1)`.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*; [Muraki 2001](https://doi.org/10.1142/s0219025701000334), *Monotonic independence, monotonic central limit theorem and monotonic law of small numbers*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Univariate Conditionally Free Cumulant Series and the C-Free R-Transform

`PaperLib.Probability.ConditionallyFreeProbability.Series.Univariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConditionallyFreeProbability/Series/Univariate.lean) · 20 public theorems · 3 definitions · 434 lines

This module specializes the multivariate cumulant generating series of `PaperLib.Probability.ConditionallyFreeProbability.Series.Basic` to a single variable in `PowerSeries R`, establishing the univariate Boolean and conditionally free cumulant series, the Bożejko–Leinert–Speicher (BLS) functional equation `M_φ(z) = 1 + z M_φ(z) R^c_{φ,ψ}(z M_ψ(z))`, uniqueness of the C-free R-series, free and Boolean specializations, additivity on conditionally free elements, scalar-shift invariance, dilation, and univariate and multivariate separation results.

**Main declarations**

- `ProbabilityTheory.booleanRSeries`, `ProbabilityTheory.cFreeCumulantSeries`, `ProbabilityTheory.cFreeRSeries`, `ProbabilityTheory.cFreeCumulantSeries_eq_one_add_X_mul_cFreeRSeries`, `ProbabilityTheory.cFreeRSeries_self`, `ProbabilityTheory.cFreeRSeries_eq_booleanRSeries_of_map_mul`: univariate Boolean and conditionally free cumulant series and their free and Boolean specializations.
- `ProbabilityTheory.jointBooleanCumulantSeries_unique`, `ProbabilityTheory.jointCFreeCumulantSeries_unique`: identification of one-letter multivariate cumulant series with univariate power series via `TauCeti.WordSeries.powerSeriesEquiv`.
- `ProbabilityTheory.momentSeries_mul_one_sub_X_mul_booleanRSeries`, `ProbabilityTheory.momentSeries_mul_one_sub_X_mul_cFreeRSeries_subst`, `ProbabilityTheory.momentSeries_eq_one_add_X_mul_momentSeries_mul_cFreeRSeries_subst`, `ProbabilityTheory.eq_cFreeRSeries_of_functional_eq`: univariate Boolean and BLS functional equations and uniqueness of the C-free R-series.
- `ProbabilityTheory.IsConditionallyFreeElements.cFreeRSeries_add`, `ProbabilityTheory.cFreeRSeries_add_algebraMap`, `ProbabilityTheory.cFreeRSeries_smul`: additivity on conditionally free elements, scalar shift, and dilation.
- `ProbabilityTheory.exists_cFreeRSeries_ne_rSeries_and_ne_booleanRSeries`, `ProbabilityTheory.exists_jointCFreeCumulantSeries_ne_jointRSeries_and_ne_boolean`: separation results distinguishing conditionally free, free, and Boolean cumulant series.

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


