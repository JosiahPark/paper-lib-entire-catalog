# Boolean Algebra

Area `PaperLib.Order.BooleanAlgebra` of DeepMind's PaperLib: 44 modules, 2,859 public theorems, 573 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostPermutation` | 16 | Almost Permutations and Trivial Automorphisms of $\mathcal{P}(\alpha)/\mathrm{Fin}$ |
| `Atomic` | 102 | Atomic and Finite Boolean Algebras, Minterms, and Local Finiteness |
| `BellSubalgebras` | 8 | Bell's $\sigma$-$n$-Linked Boolean Subalgebras of $\mathcal{P}(\mathbb{N})/\mathrm{fin}$ |
| `BooleanPoset/Basic` | 51 | Extremal-Cone Calculus, Saturated Reduction, Products, and Subset-Family Boolean Posets |
| `BooleanPoset/Defs` | 85 | Boolean Posets and Symmetric Difference Operators |
| `BooleanPoset/Witnesses` | 54 | Separation Witnesses for Boolean Posets and Poset Symmetric Difference |
| `BooleanPoset/ZeroDivisorGraph` | 89 | Zero-Divisor Graphs, Section Semi-Complementedness, and Atomic Weights on Boolean Posets |
| `CanonicalExtension` | 44 | Canonical Extensions of Boolean Algebras and Free Complete Atomic Boolean Algebras |
| `CardinalInvariants` | 90 | Boolean Cardinal Invariants, Rothberger Gaps, and Standard Lean axioms Relations |
| `ChargeProduct` | 3 | Product Charges on Boolean Algebras |
| `Charges` | 48 | Finitely Additive Charges and Extension Theorems on Boolean Algebras |
| `ContactAlgebra` | 61 | Boolean Contact Algebras, Clans, and the Dimov–Vakarelov Topological Representation Theorem |
| `ContactAlgebra/Basic` | 99 | Boolean Contact Algebras, Morphisms, and First-Order Padoa Invariance |
| `ContactAlgebra/Grzegorczyk` | 78 | Grzegorczyk Contact Algebras, Grzegorczyk Points, and Concentric Spatial Duality |
| `ContactAlgebra/Topological` | 39 | Topological Regular Closed Contact Algebras and Internal Connectedness |
| `ContactAlgebra/Whitehead` | 54 | Whitehead Abstractive Sets, Whitehead Points, and the Biacino–Gerla–Gruszczyński Theorem |
| `DeVriesAlgebra/Basic` | 87 | De Vries Algebras, Contact Bridges, and Regular Open Models |
| `DeVriesAlgebra/Duality` | 65 | De Vries Ends, End Space Topology, and De Vries Duality |
| `FilterClosed` | 74 | Filter–Closed Stone Duality, Clopen Basis Criteria, and Cofinite Remainders |
| `FirstOrder` | 51 | First-Order Language of Boolean Algebras and Tarski's Atomic Theorem |
| `FreeAtomless` | 85 | Free Boolean Algebras, Cantor Cubes, and Cantor–Huntington Atomless Categoricity |
| `FreeProduct` | 76 | Free Products and Finite Free Powers of Boolean Algebras |
| `GeneralizedBoolean/Basic` | 90 | Generalized Boolean Algebras: Relative Complements, Proper Homomorphisms, and Ultrafilters |
| `GeneralizedBoolean/StoneDuality` | 79 | Stone–Doctor Duality for Generalized Boolean Algebras and Boolean Spaces |
| `GeneralizedBoolean/SubalgebraQuotient` | 108 | Generalized Boolean Subalgebras, Finite Disjoint Refinements, and Ideal Quotients |
| `Grill` | 96 | Inclusion-Ordered Stacks and Choquet–Thron Boolean Grills |
| `Homogeneous` | 22 | Homogeneous Boolean Algebras |
| `ImplicationAlgebra` | 109 | Implication Algebras and Principal-Filter Boolean Algebras |
| `IndependentFamily` | 18 | Independent Families in Boolean Algebras and Stone Cantor-Cube Quotients |
| `IntervalAlgebra` | 41 | Interval Boolean Algebras, Stone Spectrum, and Lexicographic Chain Families |
| `MonotoneClass` | 84 | Ambient Monotone Classes and Halmos's Theorem in General Boolean Algebras |
| `OperatorDuality` | 69 | Operator Duality for Boolean Algebras with Possibility and Sufficiency Operators |
| `Prealgebra` | 95 | Boolean Prealgebras, Morphisms, and Antisymmetrization |
| `Probability` | 98 | Finitely Additive Probability Measures on Boolean Algebras |
| `ProductInvariants` | 21 | Free Product Cardinal Invariants and Jardón's Lower Bound |
| `Quotient` | 84 | Relative Principal-Interval Algebras, Direct-Factor Splitting, and Boolean Ideal Quotients |
| `QuotientStone` | 25 | Quotient Stone Spectra, Closed Spectral Subspaces, and Non-Principal Ultrafilters |
| `SemiBoolean` | 76 | Semi-Boolean Algebras and Abbott's Equivalence with Implication Algebras |
| `SigmaComplete` | 94 | $\sigma$-Complete Boolean Algebras and Countable Grids |
| `SigmaLinked` | 24 | Sigma-n-Linked Boolean Algebras |
| `Sikorski` | 76 | Regular Completions, Normal Ideals, and Sikorski's Injectivity Theorem |
| `StoneCategory` | 22 | Categorical Stone Duality Between Boolean Algebras and Profinite Spaces |
| `StoneDuality` | 85 | Boolean Ultrafilters, Stone Spaces, and Stone's Representation and Duality |
| `TarskiDuality` | 84 | Complete Atomic Boolean Algebras, Complete Congruences, and Categorical Tarski Duality |

### Almost Permutations and Trivial Automorphisms of $\mathcal{P}(\alpha)/\mathrm{Fin}$

`PaperLib.Order.BooleanAlgebra.AlmostPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/AlmostPermutation.lean) · 16 public theorems · 4 definitions · 306 lines

An *almost permutation* of a type $\alpha$ (canonically $\alpha = \mathbb{N}$) is a bijection between cofinite subsets of $\alpha$, represented as a `PartialEquiv α α` whose `source` and `target` have finite complements (`Set.IsAlmostPermutation`). Every almost permutation $f$ induces a canonical Boolean algebra automorphism $\alpha_f$ of `(Order.Ideal.finiteIdeal α).BooleanQuotient` ($\mathcal{P}(\alpha)/\mathrm{Fin}$) via $[A]_{\mathrm{Fin}} \mapsto [f'' A]_{\mathrm{Fin}}$ (`Order.Ideal.almostPermAut`). Automorphisms arising in this way are called *trivial* (`Order.Ideal.IsTrivialBooleanQuotientAut`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Set.IsAlmostPermutation`: predicate for partial bijections between cofinite subsets of `α`.
- `Order.Ideal.almostPermAut`: the induced order automorphism of `(Order.Ideal.finiteIdeal α).BooleanQuotient` for any `f : PartialEquiv α α` with `Set.IsAlmostPermutation f`.
- `Order.Ideal.IsTrivialBooleanQuotientAut`: predicate asserting that an order automorphism of `(Order.Ideal.finiteIdeal α).BooleanQuotient` is induced by an almost permutation.
- `Order.Ideal.shiftNatPartialEquiv`: forward shift `n ↦ n + 1` as a `PartialEquiv ℕ ℕ` between `Set.univ` and `{n : ℕ | 1 ≤ n}`.

**Main results**

- `Set.isAlmostPermutation_refl`, `Set.IsAlmostPermutation.symm`, `Set.IsAlmostPermutation.trans`, `Set.isAlmostPermutation_toPartialEquiv`: identity, inverse, and composition closure of almost permutations, and embedding of total permutations.
- `Order.Ideal.almostPermAut_mk`, `Order.Ideal.almostPermAut_refl`, `Order.Ideal.almostPermAut_symm`, `Order.Ideal.almostPermAut_trans`: evaluation on quotient classes and groupoid functoriality of `Order.Ideal.almostPermAut`.
- `Order.Ideal.isTrivialBooleanQuotientAut_refl`, `Order.Ideal.IsTrivialBooleanQuotientAut.symm`, `Order.Ideal.IsTrivialBooleanQuotientAut.trans`: identity, inverse, and composition closure of trivial automorphisms of `(Order.Ideal.finiteIdeal α).BooleanQuotient`.
- `Order.Ideal.not_exists_perm_restrict_shiftNat`: positive/negative witness showing that the shift partial equivalence `n ↦ n + 1` on `ℕ` is an almost permutation that does not extend to any total permutation of `ℕ`.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Atomic and Finite Boolean Algebras, Minterms, and Local Finiteness

`PaperLib.Order.BooleanAlgebra.Atomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Atomic.lean) · 102 public theorems · 12 definitions · 953 lines

This module develops the atomic structure, finite Lindenbaum–Tarski power-set representation, elementary minterm disjunctive normal form, Boolean-independent generator families, and local finiteness of Boolean algebras:

1. **Boolean atom characterizations and coatom duality**: equivalence between `IsAtom a`, the dichotomy `∀ x, a ≤ x ∨ Disjoint a x` (or `a ≤ x ∨ a ≤ xᶜ`), and primality of the principal filter `Order.PFilter.principal a`, together with join-primality over finite suprema, the complement bijection `BooleanAlgebra.atomEquivCoatom`, and atom transport across order isomorphisms `BooleanAlgebra.orderIsoAtomEquiv`.
2. **Descending chain condition and finite Lindenbaum–Tarski representation**: under `[WellFoundedLT B]`, finiteness and join recovery of `BooleanAlgebra.atomsBelow x`, explicit order isomorphisms `BooleanAlgebra.finsetAtomOrderIso : B ≃o Finset {a : B // IsAtom a}` and `BooleanAlgebra.setAtomOrderIso : B ≃o Set {a : B // IsAtom a}`, the power-of-two cardinality formulas `BooleanAlgebra.card_eq_two_pow_card_atoms` and `BooleanAlgebra.natCard_eq_two_pow_natCard_atoms`, and impossibility of three-element Boolean algebras (`BooleanAlgebra.isEmpty_of_card_eq_three`).
3. **Polarized literals, minterms, DNF, and Boolean independence**: polarized literals `BooleanAlgebra.polarize`, elementary minterms `BooleanAlgebra.minterm` forming a pairwise disjoint partition of `⊤`, the disjunctive normal form bounded lattice homomorphism `BooleanAlgebra.mintermDNF` onto `BooleanSubalgebra.closure (Set.range x)`, and the equivalence between `BooleanAlgebra.IsIndepFamily x`, nonvanishing of all minterms, injectivity of `mintermDNF x`, and the order isomorphism `BooleanAlgebra.IsIndepFamily.mintermOrderIso`.
4. **Local finiteness and doubly-exponential bound**: every finitely generated Boolean subalgebra is finite (`BooleanSubalgebra.finite_closure`, `BooleanSubalgebra.finite_coe_closure`) of cardinality at most `2 ^ (2 ^ s.ncard)` (`BooleanSubalgebra.ncard_closure_le`, `BooleanSubalgebra.natCard_closure_le`), witnessed sharply at `16 = 2 ^ (2 ^ 2)` by coordinate half-cubes in `Set (Fin 2 → Bool)` (`BooleanAlgebra.ncard_closure_coordHalfCube_two`).

**Main declarations**

- `BooleanAlgebra.isAtom_iff_le_or_disjoint`, `BooleanAlgebra.isAtom_iff_le_or_le_compl`, `BooleanAlgebra.isAtom_iff_isPrime_principal`: characterizations of atoms in Boolean algebras.
- `BooleanAlgebra.atomEquivCoatom`, `BooleanAlgebra.orderIsoAtomEquiv`: atom–coatom complement bijection and atom transport across order isomorphisms.
- `BooleanAlgebra.atomsBelow`, `BooleanAlgebra.finsetAtomOrderIso`, `BooleanAlgebra.setAtomOrderIso`: finite atom decomposition and Lindenbaum–Tarski power-set order isomorphisms.
- `BooleanAlgebra.card_eq_two_pow_card_atoms`, `BooleanAlgebra.natCard_eq_two_pow_natCard_atoms`, `BooleanAlgebra.isEmpty_of_card_eq_three`: power-of-two cardinality law and `Fin 3` obstruction.
- `BooleanAlgebra.polarize`, `BooleanAlgebra.minterm`, `BooleanAlgebra.mintermDNF`, `BooleanAlgebra.mintermDNFToClosure`: polarized literals, minterms, and DNF homomorphisms.
- `BooleanAlgebra.IsIndepFamily`, `BooleanAlgebra.isIndepFamily_fin_iff`, `BooleanAlgebra.mintermDNF_injective_iff`, `BooleanAlgebra.IsIndepFamily.mintermOrderIso`: Boolean-independent families and free-subalgebra DNF order isomorphisms.
- `BooleanSubalgebra.finite_closure`, `BooleanSubalgebra.finite_coe_closure`, `BooleanSubalgebra.ncard_closure_le`, `BooleanSubalgebra.natCard_closure_le`: local finiteness and sharp `2 ^ (2 ^ |G|)` cardinality bound for generated Boolean subalgebras.

**Literature-linked results**

- *theorem, exact match* — Finite Boolean algebra power-set representation over atoms and 2^n cardinality formula under the descending chain condition. (4 declarations; Birkhoff 1937)
- *theorem, exact match* — Atom characterizations, minterm disjunctive normal form spanning generated subalgebras, local finiteness of Boolean algebras (|⟨S⟩| &lt;= 2^(2^n)), and exact 2^(2^n) size for independent generators. (8 declarations; Givant & Halmos 2009)

**Sources**: [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*


### Bell's $\sigma$-$n$-Linked Boolean Subalgebras of $\mathcal{P}(\mathbb{N})/\mathrm{fin}$

`PaperLib.Order.BooleanAlgebra.BellSubalgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BellSubalgebras.lean) · 8 public theorems · 18 definitions · 870 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

This module establishes Murray Bell's (1983) separating hierarchy of Boolean subalgebras of $\mathcal{P}(\mathbb{N})/\mathrm{fin}$ (`(Order.Ideal.finiteIdeal ℕ).BooleanQuotient`): for every `n ≥ 2`, we prove under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that `(finiteIdeal ℕ).BooleanQuotient` contains a Boolean subalgebra that is $\sigma$-$n$-linked (`BooleanAlgebra.IsSigmaLinked n`) yet fails to be $\sigma$-$(n + 1)$-linked, using an explicit finite-layer tree-avoidance construction and direct prefix diagonalization on `ℕ → Fin (n + 1)`. The module also records Bell's companion `megatheorem` separating the countable chain condition (`Order.PataraiaAntimatroidSikorski.IsBooleanCCC`) from $\sigma$-$2$-linkedness, derives the combined sequence and nontriviality corollaries, and establishes positive, negative, and finiteness-sharpness witnesses under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `bell_1983_exists_ccc_not_isSigmaLinked_two` — Bell's (1983) CCC Non-$\sigma$-$2$-Linked Subalgebra Theorem [Bell 1983]

**Main declarations**

- `Order.Ideal.bell_1983_exists_ccc_not_isSigmaLinked_two`: Bell's (1983) `megatheorem` constructing a `ccc` Boolean subalgebra of `(finiteIdeal ℕ).BooleanQuotient` that is not $\sigma$-$2$-linked.
- `Order.Ideal.bell_1983_exists_isSigmaLinked_not_succ`: standard Lean axioms proof of Bell's (1983) hierarchy theorem constructing, for every `n ≥ 2`, a $\sigma$-$n$-linked Boolean subalgebra of `(finiteIdeal ℕ).BooleanQuotient` that is not $\sigma$-$(n + 1)$-linked.
- `Order.Ideal.bell_1983_subalgebra_sequence`: `@[megatheorem_corollary]` packaging the full sequence of separating subalgebras.
- `Order.Ideal.bell_1983_exists_ccc_and_isSigmaLinked_not_succ`: standard Lean axioms corollary showing the `n ≥ 2` separating subalgebras are nontrivial, infinite, and satisfy `IsBooleanCCC`.
- `Order.Ideal.exists_nontrivial_isSigmaLinked_booleanSubalgebra_finiteIdeal_nat`: unmarked standard Lean axioms witness of a nontrivial Boolean subalgebra of `(finiteIdeal ℕ).BooleanQuotient` (order-isomorphic to `Set ℕ`) that is $\sigma$-$n$-linked for every `n : ℕ`.
- `Order.Ideal.not_isBooleanCCC_finiteIdeal_booleanQuotient_nat`, `Order.Ideal.not_isSigmaLinked_two_finiteIdeal_booleanQuotient_nat`, and `Order.Ideal.isSigmaLinked_one_finiteIdeal_booleanQuotient_nat`: unmarked standard Lean axioms witnesses showing the ambient quotient `(finiteIdeal ℕ).BooleanQuotient` is $\sigma$-$1$-linked yet fails `ccc` and $\sigma$-$2$-linkedness.
- `Order.Ideal.isSigmaLinked_finiteIdeal_booleanQuotient_fin_two`: unmarked standard Lean axioms sharpness witness showing `(finiteIdeal (Fin 2)).BooleanQuotient` collapses to a subsingleton and is $\sigma$-$n$-linked for every `n : ℕ`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Murray Bell's (1983) ccc Boolean subalgebra of P(ℕ)/fin that is not σ-2-linked. (1 declaration; Bell 1983)
- *theorem, exact match* — Proved unconditionally under standard Lean axioms. For every n >= 2, there exists a σ-n-linked Boolean subalgebra of P(ℕ)/fin that is not σ-(n+1)-linked. (1 declaration; Bell 1983)
- *theorem, close match* — Sequence packaging of Bell's (1983) strict hierarchy separating ccc and σ-n-linkedness for all n >= 2 inside P(ℕ)/fin (with bell_1983_exists_ccc_and_isSigmaLinked_not_succ proved under standard Lean axioms). (2 declarations; Bell 1983)
- *theorem, close match* — Failure of the countable chain condition and σ-2-linkedness for the ambient quotient algebra P(ℕ)/fin contrasted with its atomic subalgebra copies of P(ℕ). (3 declarations; Koppelberg 1989)

**Sources**: [Bell 1983](https://doi.org/10.4153/cjm-1983-047-7), *Two Boolean Algebras with Extreme Cellular and Compactness Properties*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Extremal-Cone Calculus, Saturated Reduction, Products, and Subset-Family Boolean Posets

`PaperLib.Order.BooleanAlgebra.BooleanPoset.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BooleanPoset/Basic.lean) · 51 public theorems · 3 definitions · 854 lines

This module develops reusable order-theoretic and Boolean-poset infrastructure building on `PaperLib.Order.BooleanAlgebra.BooleanPoset.Defs`:

1. **Extremal-cone singleton, pair, and lattice identities**: evaluations of `Order.minimalElements (upperBounds ·)` and `Order.maximalElements (lowerBounds ·)` on singletons `{a}`, pairs containing `⊥` or `⊤` (`{⊥, a}`, `{a, ⊥}`, `{⊤, a}`, `{a, ⊤}`), and arbitrary pairs `{x, y}` in a lattice (`{x ⊔ y}` and `{x ⊓ y}`).
2. **Saturated reduction and lattice/orthogonality specializations of `PaperLib.Order.symmDiffOp`**: in any saturated Boolean poset (and in particular any finite Boolean poset), `PaperLib.Order.symmDiffOp x y` reduces to the minimal upper bounds of `Order.maximalElements (lowerBounds {xᶜ, y}) ∪ Order.maximalElements (lowerBounds {x, yᶜ})`; on any lattice-ordered Boolean poset (`BooleanAlgebra`), it collapses to the singleton `{(xᶜ ⊓ y) ⊔ (x ⊓ yᶜ)}`; and on arbitrary Boolean posets, it satisfies `PaperLib.Order.symmDiffOp x y = {⊤} ↔ x = yᶜ`, antichainness, orthogonal-pair reduction, and nonemptiness under descending chain conditions.
3. **Direct products**: preservation of `Order.IsDistributivePoset` under bounded Cartesian products, the product `PaperLib.BooleanPoset (B₁ × B₂)` instance (`PaperLib.Prod.instBooleanPoset`), and componentwise factorization `PaperLib.BooleanPoset.symmDiffOp_prod`.
4. **Concrete subset-family Boolean poset constructors**: general set-representable constructor `PaperLib.BooleanPoset.ofSubsetFamily`, singleton-containing family constructor `PaperLib.BooleanPoset.ofSingletonSubsetFamily` with explicit `lowerBounds (upperBounds A)` union characterization, and field-of-sets constructor `PaperLib.BooleanPoset.ofFieldOfSets`.

**Main declarations**

- `PaperLib.Order.minimalElements_upperBounds_singleton_eq`, `PaperLib.Order.maximalElements_lowerBounds_singleton_eq`, `PaperLib.Order.minimalElements_upperBounds_pair_bot_left`, `PaperLib.Order.minimalElements_upperBounds_pair_bot_right`, `PaperLib.Order.maximalElements_lowerBounds_pair_top_left`, `PaperLib.Order.maximalElements_lowerBounds_pair_top_right`, `PaperLib.Order.maximalElements_lowerBounds_pair_bot_left`, `PaperLib.Order.minimalElements_upperBounds_pair_top_left`, `PaperLib.Order.maximalElements_lowerBounds_eq_singleton_inf`, `PaperLib.Order.minimalElements_upperBounds_eq_singleton_sup`: extremal-cone singleton, bounded-pair, and lattice pair identities.
- `PaperLib.BooleanPoset.symmDiffOp_eq_minimalElements_maximalElements`, `PaperLib.BooleanPoset.symmDiffOp_eq_singleton_sup_inf`, `PaperLib.BooleanPoset.symmDiffOp_compl_left`, `PaperLib.BooleanPoset.symmDiffOp_compl_right`, `PaperLib.BooleanPoset.symmDiffOp_eq_singleton_top_iff`, `PaperLib.BooleanPoset.symmDiffOp_eq_minimalElements_upperBounds_of_le_compl`, `PaperLib.BooleanPoset.isAntichain_symmDiffOp`, `PaperLib.BooleanPoset.symmDiffOp_nonempty_of_wellFoundedLT`: saturated reduction, lattice specialization, and structural properties of `PaperLib.Order.symmDiffOp`.
- `PaperLib.Order.instIsDistributivePosetProd`, `PaperLib.Prod.instBooleanPoset`, `PaperLib.BooleanPoset.symmDiffOp_prod`, `PaperLib.BooleanAlgebra.symmDiffOp_prod`: binary product Boolean posets and product symmetric difference.
- `PaperLib.BooleanPoset.ofSubsetFamily`, `PaperLib.BooleanPoset.lowerBounds_upperBounds_subsetFamily`, `PaperLib.BooleanPoset.upperBounds_lowerBounds_subsetFamily`, `PaperLib.BooleanPoset.ofSingletonSubsetFamily`, `PaperLib.BooleanPoset.ofFieldOfSets`: constructors for Boolean posets of subsets.

**Literature-linked results**

- *theorem, close match* — Componentwise factorization of lower/upper cones and minimal/maximal elements on Cartesian products of posets, and subset-inclusion cone identities. (5 declarations; Grabowski & Milewski 1997)
- *theorem, close match* — Properties of symmetric difference in Boolean posets: saturated extremal-cone reduction, collapse to {(xᶜ ⊓ y) ⊔ (x ⊓ yᶜ)} on Boolean algebras, complement criterion x ∆ y = {⊤} &lt;-> x = yᶜ, antichainness, and product compatibility. (5 declarations; Matoušek & Pták 2009)

**Sources**: [Grabowski & Milewski 1997](https://openalex.org/W2102291117), *Boolean Posets, Posets under Inclusion and Products of Relational Structures 1*; [Matoušek & Pták 2009](https://doi.org/10.1007/s11083-008-9102-8), *Orthocomplemented Posets with a Symmetric Difference*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Boolean Posets and Symmetric Difference Operators

`PaperLib.Order.BooleanAlgebra.BooleanPoset.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BooleanPoset/Defs.lean) · 85 public theorems · 10 definitions · 1,280 lines

This module develops complementation operations on bounded posets (`PaperLib.Order.IsComplementation`), the four equivalent Larmerová–Rachůnek cone identities characterizing distributive posets (`PaperLib.Order.isDistributivePoset_tfae`), the theory of *Boolean posets* (`PaperLib.BooleanPoset`)—distributive bounded partially ordered sets equipped with complementation—and Chajda–Länger's set-valued symmetric difference operator (`PaperLib.Order.symmDiffOp`).

**Main declarations**

- `PaperLib.Order.IsComplementation`, `PaperLib.Order.isComplementation_def`, `PaperLib.Order.isComplementation_iff`, `PaperLib.Order.isGLB_bot_iff_lowerBounds_eq_singleton`, `PaperLib.Order.isLUB_top_iff_upperBounds_eq_singleton`, `PaperLib.Order.isGLB_pair_bot_iff_lowerBounds_eq_singleton`, `PaperLib.Order.isLUB_pair_top_iff_upperBounds_eq_singleton`, `PaperLib.Order.isComplementation_iff_cone_eq`: complementation predicates on bounded posets and singleton cone-equality bridges.
- `PaperLib.Order.IsDistributivePoset.upperBounds_lowerBounds_union_singleton`, `PaperLib.Order.isDistributivePoset_iff_upperBounds_lowerBounds`, `PaperLib.Order.IsDistributivePoset.upperBounds_lowerBounds_pair_union_singleton`, `PaperLib.Order.isDistributivePoset_iff_upperBounds_lowerBounds_pair`, `PaperLib.Order.IsDistributivePoset.lowerBounds_upperBounds_lowerBounds_pair`, `PaperLib.Order.isDistributivePoset_iff_lowerBounds_upperBounds_lowerBounds_pair`, `PaperLib.Order.isDistributivePoset_tfae`: equivalence of the four Larmerová–Rachůnek cone laws for distributive posets.
- `PaperLib.Order.le_of_isGLB_bot_of_isLUB_top`, `PaperLib.Order.eq_of_isGLB_of_isLUB`, `PaperLib.Order.IsComplementation.unique`, `PaperLib.Order.IsComplementation.involutive`, `PaperLib.Order.IsComplementation.antitone`: uniqueness, automatic involution, and automatic order-reversal of complements in distributive bounded posets.
- `PaperLib.BooleanPoset`, `PaperLib.BooleanPoset.ofComplementation`, `PaperLib.BooleanPoset.ofConeEq`, `PaperLib.BooleanPoset.eq_compl_of_isGLB_of_isLUB`, `PaperLib.BooleanPoset.compl_involutive`, `PaperLib.BooleanPoset.compl_antitone`, `PaperLib.BooleanPoset.lowerBounds_compl`, `PaperLib.BooleanPoset.upperBounds_compl`, `PaperLib.BooleanPoset.complOrderIso`, De Morgan cone and bound laws: typeclass of Boolean posets and its involutive, order-reversing, and De Morgan calculus.
- `PaperLib.BooleanPoset.toOrthoposet`, `PaperLib.BooleanPoset.isLUB_of_le_of_isGLB`, `PaperLib.BooleanPoset.isGLB_of_le_of_isLUB`, `PaperLib.BooleanPoset.toOrthomodularPoset`, `PaperLib.OrthomodularPoset.toBooleanPoset`, `PaperLib.BooleanAlgebra.toBooleanPoset`, `PaperLib.BooleanPoset.toBooleanAlgebra`, `PaperLib.BooleanPoset.instOrderDual`, `PaperLib.BooleanPoset.orderDual_iff`: canonical bridges to `Orthoposet`, `OrthomodularPoset`, and `BooleanAlgebra`, together with order-dual permanence.
- `PaperLib.Order.symmDiffOp`, `PaperLib.Order.symmDiffOp_def`, `PaperLib.Order.mem_symmDiffOp_iff`, `PaperLib.Order.symmDiffOp_comm`, `PaperLib.BooleanPoset.symmDiffOp_self`, `PaperLib.BooleanPoset.symmDiffOp_eq_singleton_bot_iff`: Chajda–Länger symmetric difference on posets, commutativity, idempotence to `{⊥}`, and cancellation in arbitrary Boolean posets.
- `PaperLib.BooleanPoset.exists_nontrivial`, `PaperLib.Order.Fin4CardNeTwo`, `PaperLib.Order.Fin4CardNeTwo.instBooleanPoset`, `PaperLib.Order.Fin4CardNeTwo.symmDiffOp_singleton0_singleton1`, `PaperLib.Order.not_exists_lattice_fin4CardNeTwo`, `PaperLib.Order.not_exists_orthomodularPoset_fin4CardNeTwo`: nontriviality and 10-element non-lattice, non-orthomodular Boolean poset witness.

**Literature-linked results**

- *theorem, exact match* — Larmerová–Rachůnek equivalence of the four cone-distributivity identities on posets, uniqueness of complements in distributive bounded posets, automatic involution and order-antitonicity of complementation, De Morgan cone duality, and conditional orthomodularity. (6 declarations; Larmerová & Rachůnek 1988)
- *theorem, close match* — Identity, involution invariance, and cancellation characterization a ∆ b = {⊥} &lt;-> a = b for symmetric difference in Boolean posets, and proof that Fin4CardNeTwo is a Boolean poset that is neither a lattice nor an orthomodular poset. (6 declarations; Matoušek & Pták 2009)

**Sources**: [Larmerová & Rachůnek 1988](https://openalex.org/W2610241812), *Translations of distributive and modular ordered sets*; [Matoušek & Pták 2009](https://doi.org/10.1007/s11083-008-9102-8), *Orthocomplemented Posets with a Symmetric Difference*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Separation Witnesses for Boolean Posets and Poset Symmetric Difference

`PaperLib.Order.BooleanAlgebra.BooleanPoset.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BooleanPoset/Witnesses.lean) · 54 public theorems · 8 definitions · 698 lines

This module constructs two canonical separation witnesses in `namespace PaperLib.Order` demonstrating the sharpness of the distributivity and saturation hypotheses in the theory of Boolean posets and the poset symmetric difference operator `PaperLib.Order.symmDiffOp`:

1. **`PaperLib.Order.NonDistribComplPoset10` (10-element non-distributive orthoposet)**: an explicit 10-element inductive type (`bot, a, b, c, d, d', c', b', a', top`) with `Fintype` (`Fintype.card PaperLib.Order.NonDistribComplPoset10 = 10`), `DecidableEq`, `PartialOrder`, `BoundedOrder`, `Compl`, and `Orthoposet` instances (so `isGLB_compl`, `isLUB_compl`, `compl_compl`, and `compl_anti` all hold), which fails cone distributivity (`PaperLib.Order.not_isDistributivePoset_nonDistribComplPoset10`, witnessed explicitly at `(a, b, c)`) and satisfies `PaperLib.Order.symmDiffOp b c = {⊥}` despite `b ≠ c` (`PaperLib.Order.NonDistribComplPoset10.symmDiffOp_b_c`), showing that distributivity cannot be omitted from `PaperLib.BooleanPoset.symmDiffOp_eq_singleton_bot_iff`.
2. **`PaperLib.Order.InfBooleanPoset` (infinite unsaturated Boolean poset)**: the subtype of `Set (ℕ ⊕ Bool)` consisting of subsets `S` whose `ℕ`-part is finite when `S` omits at least one `Bool` element and cofinite in `Set.range Sum.inl` when `S` contains at least one `Bool` element. Equipped with `PaperLib.BooleanPoset.ofSingletonSubsetFamily` (`PaperLib.Order.InfBooleanPoset.instBooleanPoset`), it is an infinite Boolean poset (`PaperLib.Order.InfBooleanPoset.instInfinite`) that fails `PaperLib.Order.IsSaturatedPoset` (`PaperLib.Order.not_isSaturatedPoset_infBooleanPoset`) and witnesses that the saturated reduction formula `PaperLib.BooleanPoset.symmDiffOp_eq_minimalElements_maximalElements` fails in general unsaturated Boolean posets (`PaperLib.Order.InfBooleanPoset.symmDiffOp_ne_minimalElements_maximalElements`).

**Main declarations**

- `PaperLib.Order.NonDistribComplPoset10`, `PaperLib.Order.NonDistribComplPoset10.instFintype`, `PaperLib.Order.NonDistribComplPoset10.card`, `PaperLib.Order.NonDistribComplPoset10.instPartialOrder`, `PaperLib.Order.NonDistribComplPoset10.instBoundedOrder`, `PaperLib.Order.NonDistribComplPoset10.instCompl`, `PaperLib.Order.NonDistribComplPoset10.instOrthoposet`: 10-element non-distributive orthoposet.
- `PaperLib.Order.not_isDistributivePoset_nonDistribComplPoset10`, `PaperLib.Order.not_exists_booleanPoset_nonDistribComplPoset10`, `PaperLib.Order.NonDistribComplPoset10.symmDiffOp_b_c`, `PaperLib.Order.NonDistribComplPoset10.b_ne_c`: non-distributivity witness and non-cancellation of `PaperLib.Order.symmDiffOp` in a non-distributive orthoposet.
- `PaperLib.Order.infBooleanPosetCarrier`, `PaperLib.Order.InfBooleanPoset`, `PaperLib.Order.InfBooleanPoset.instBooleanPoset`, `PaperLib.Order.InfBooleanPoset.instInfinite`, `PaperLib.Order.InfBooleanPoset.lowerBounds_upperBounds_eq`: infinite unsaturated Boolean poset and its cone-closure characterization.
- `PaperLib.Order.not_isSaturatedPoset_infBooleanPoset`, `PaperLib.Order.InfBooleanPoset.maximalElements_lowerBounds_witnessX_compl_witnessY`, `PaperLib.Order.InfBooleanPoset.symmDiffOp_witnessX_witnessY`, `PaperLib.Order.InfBooleanPoset.minimalElements_upperBounds_maximalElements_witnessX_witnessY`, `PaperLib.Order.InfBooleanPoset.symmDiffOp_ne_minimalElements_maximalElements`: failure of saturation and separation of `PaperLib.Order.symmDiffOp` from its maximal-lower-bound approximation.

**Literature-linked results**

- *theorem, close match* — Sharpness witnesses showing that without cone distributivity an orthoposet can satisfy b ∆ c = {⊥} for b ≠ c, and without chain saturation the extremal-element formula for symmetric difference can fail in an infinite Boolean poset. (4 declarations; Matoušek & Pták 2009)

**Sources**: [Matoušek & Pták 2009](https://doi.org/10.1007/s11083-008-9102-8), *Orthocomplemented Posets with a Symmetric Difference*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Zero-Divisor Graphs, Section Semi-Complementedness, and Atomic Weights on Boolean Posets

`PaperLib.Order.BooleanAlgebra.BooleanPoset.ZeroDivisorGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BooleanPoset/ZeroDivisorGraph.lean) · 89 public theorems · 15 definitions · 1,423 lines

Flags: 1 formalization caveat

This module develops the zero-divisor graph of a bounded poset, graph complements and end vertices in simple graphs, section semi-complementedness and atomisticity of Boolean posets, atomic weight characterizations, and complete-bipartite realizations of zero-divisor graphs of direct products:

1. **Poset zero-divisors and the poset zero-divisor graph** (`PaperLib.Order`, `PaperLib.OrderIso`): for a poset `P` with least element `⊥`, `PaperLib.Order.zeroDivisors P` collects all elements `a` for which `lowerBounds {a, b} = {⊥}` for some `b ≠ ⊥`, `PaperLib.Order.ZeroDivisorVertex P` is the subtype of nonzero zero-divisors, and `PaperLib.Order.posetZeroDivisorGraph P` is the simple graph on `PaperLib.Order.ZeroDivisorVertex P` with adjacency `u ≠ v ∧ lowerBounds {u.1, v.1} = {⊥}` (equivalently `lowerBounds {u.1, v.1} = {⊥}`). In any atomic poset with `Nontrivial P`, `PaperLib.Order.zeroDivisors P = {⊥}` if and only if `P` has a unique atom (`PaperLib.Order.zeroDivisors_eq_singleton_bot_iff_unique_atom`). Order isomorphisms induce graph isomorphisms (`PaperLib.OrderIso.posetZeroDivisorGraphIso`).
2. **Graph complements and end vertices** (`PaperLib.SimpleGraph`): `PaperLib.SimpleGraph.IsGraphComplement G u v` expresses that `u` and `v` are adjacent in `G` with no common neighbor, and `PaperLib.SimpleGraph.IsEndVertex G v` expresses that `v` has a unique neighbor. Both notions are invariant under graph isomorphism (`PaperLib.SimpleGraph.Iso.isGraphComplement_iff`, `PaperLib.SimpleGraph.Iso.isEndVertex_iff`).
3. **Boolean poset zero-divisor graph theory** (`PaperLib.BooleanPoset`): in any Boolean poset `P`, `lowerBounds {a, b} = {⊥} ↔ a ≤ bᶜ`, nonzero zero-divisors are precisely elements `a ≠ ⊥, ⊤`, every vertex `u` has a unique graph complement `uᶜ` (`PaperLib.BooleanPoset.exists_unique_graphComplement`, `PaperLib.BooleanPoset.isGraphComplement_posetZeroDivisorGraph_iff`), and `u` is an atom if and only if `uᶜ` is an end vertex with unique neighbor `u` (`PaperLib.BooleanPoset.isAtom_iff_compl_isEndVertex_adj`).
4. **Section semi-complementedness, atomisticity, and atomic weights**: any bounded poset with unique complements is weakly section semi-complemented (`PaperLib.Order.isWeaklySectionSemiComplemented_of_unique_compl`), every Boolean poset is section semi-complemented (`PaperLib.BooleanPoset.isSectionSemiComplemented`), every atomic (in particular, every finite) Boolean poset is atomistic (`PaperLib.BooleanPoset.isAtomistic`, `PaperLib.BooleanPoset.isAtomistic_of_finite`), and in any finite Boolean poset `PaperLib.Order.weight P x` satisfies `y = xᶜ ↔ weight P y = weight P ⊤ - weight P x ∧ lowerBounds {x, y} = {⊥}` (`PaperLib.BooleanPoset.weight_compl`), strict monotonicity (`PaperLib.BooleanPoset.weight_lt_of_lt`), and the four-element/two-atom threshold (`PaperLib.BooleanPoset.two_le_card_atoms_iff_four_le_card`).
5. **Product posets and concrete examples**: for nontrivial posets `P₁, P₂` with `zeroDivisors = {⊥}`, `PaperLib.Order.posetZeroDivisorGraph (P₁ × P₂)` is isomorphic to `completeBipartiteGraph {x : P₁ // x ≠ ⊥} {y : P₂ // y ≠ ⊥}` (`PaperLib.Order.posetZeroDivisorGraphProdIso`, `PaperLib.Order.posetZeroDivisorGraph_prod_iso_completeBipartite`), illustrated alongside `PaperLib.Order.Fin4CardNeTwo` and `Bool × Bool`.

**Main declarations**

- `PaperLib.Order.zeroDivisors`, `PaperLib.Order.ZeroDivisorVertex`, `PaperLib.Order.posetZeroDivisorGraph`, `PaperLib.Order.zeroDivisors_eq_singleton_bot_iff_unique_atom`, `PaperLib.OrderIso.posetZeroDivisorGraphIso`: poset zero-divisors, zero-divisor graph, unique-atom characterization, and functoriality.
- `PaperLib.SimpleGraph.IsGraphComplement`, `PaperLib.SimpleGraph.IsEndVertex`, `PaperLib.SimpleGraph.Iso.isGraphComplement_iff`, `PaperLib.SimpleGraph.Iso.isEndVertex_iff`: graph complements and end vertices.
- `PaperLib.BooleanPoset.lowerBounds_pair_eq_bot_iff_le_compl`, `PaperLib.BooleanPoset.exists_unique_graphComplement`, `PaperLib.BooleanPoset.isGraphComplement_posetZeroDivisorGraph_iff`, `PaperLib.BooleanPoset.isAtom_iff_compl_isEndVertex_adj`: zero-divisor graph characterization of complements and atoms in Boolean posets.
- `PaperLib.Order.IsWeaklySectionSemiComplemented`, `PaperLib.Order.IsSectionSemiComplemented`, `PaperLib.Order.isWeaklySectionSemiComplemented_of_unique_compl`, `PaperLib.BooleanPoset.isSectionSemiComplemented`, `PaperLib.BooleanPoset.isAtomistic`, `PaperLib.BooleanPoset.isAtomistic_of_finite`: section semi-complementedness and atomisticity.
- `PaperLib.Order.atoms`, `PaperLib.Order.atomsBelow`, `PaperLib.Order.weight`, `PaperLib.BooleanPoset.weight_compl`, `PaperLib.BooleanPoset.weight_lt_of_lt`, `PaperLib.BooleanPoset.two_le_card_atoms_iff_four_le_card`: atomic weights and complement characterization in finite Boolean posets.
- `PaperLib.Order.posetZeroDivisorGraphProdIso`, `PaperLib.Order.posetZeroDivisorGraph_prod_iso_completeBipartite`: complete-bipartite decomposition for products of zero-divisor-trivial posets.

**Literature-linked results**

- *theorem, exact match* — Zero-divisor graph characterizations on Boolean posets: unique graph-theoretic complementation, correspondence between end vertices and coatoms, section semi-complementedness and atomisticity under DCC, additive atomic weight law w(x) + w(xᶜ) = w(⊤), and complete-bipartite realization on products. (10 declarations; Joshi & Khiste 2014)
- *theorem, close match* — Zero-divisor graph structure of Boolean algebras and direct products. (1 declaration; Anderson, Levy & Shapiro 2003)

**Sources**: [Halaš & Jukl 2009](https://doi.org/10.1016/j.disc.2009.02.024), *On Beck’s coloring of posets*; [Joshi & Khiste 2014](https://doi.org/10.2478/s12175-014-0221-y), *The zero divisor graphs of Boolean posets*; [Anderson, Levy & Shapiro 2003](https://doi.org/10.1016/s0022-4049(02)00250-5), *Zero-divisor graphs, von Neumann regular rings, and Boolean algebras*; [Schröder 2003](https://doi.org/10.1007/978-1-4612-0053-6), *Ordered Sets*


### Canonical Extensions of Boolean Algebras and Free Complete Atomic Boolean Algebras

`PaperLib.Order.BooleanAlgebra.CanonicalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/CanonicalExtension.lean) · 44 public theorems · 14 definitions · 917 lines

This module develops Jónsson–Tarski canonical extensions of Boolean algebras, proves existence via the Stone power-set embedding and uniqueness up to a unique order isomorphism (and complete lattice homomorphism), constructs the covariant canonical extension functor `BoolAlg.{u} ⥤ CompAtBoolAlg.{u}`, and realizes free complete atomic Boolean algebras as canonical extensions of free Boolean algebras:

1. **Canonical extension predicate, existence, and uniqueness**: Defines `BooleanAlgebra.IsCanonicalExtension` (injectivity, density, compactness), proves equivalence with `Set.range e` subset formulations (`BooleanAlgebra.canonicalDense_iff_range`, `BooleanAlgebra.canonicalCompact_iff_range`, `BooleanAlgebra.isCanonicalExtension_iff_range`), establishes existence via `StoneSpectrum.canonicalExtensionEmb` (`StoneSpectrum.isCanonicalExtension_canonicalExtensionEmb`), constructs the unique order isomorphism `BooleanAlgebra.IsCanonicalExtension.orderIsoStoneSpectrumSet` commuting with `e` (`BooleanAlgebra.IsCanonicalExtension.completeLatticeHom_eq_orderIsoStoneSpectrumSet`, `BooleanAlgebra.IsCanonicalExtension.orderIso_eq_orderIsoStoneSpectrumSet`, `BooleanAlgebra.IsCanonicalExtension.existsUnique_orderIso`), and deduces complete atomicity `BooleanAlgebra.IsCanonicalExtension.completeAtomicBooleanAlgebra`.
2. **Covariant canonical extension functor**: Constructs `BoolAlg.canonicalExtensionFunctor : BoolAlg.{u} ⥤ CompAtBoolAlg.{u}`, proves its strict factorization `BoolAlg.canonicalExtensionFunctor_eq_comp` through Stone and Tarski duality, and verifies naturality of `StoneSpectrum.canonicalExtensionEmb` (`BoolAlg.canonicalExtensionFunctor_map_canonicalExtensionEmb`).
3. **Free Boolean algebras and free complete atomic Boolean algebras**: Constructs `BoolAlg.free` and `BoolAlg.freeAdjunction`, proves `FreeBooleanAlgebra.stoneSpectrumEquiv`, establishes the universal lifting bijection `BooleanAlgebra.IsCanonicalExtension.freeCabaLiftEquiv` for any canonical extension of `FreeBooleanAlgebra X` into any `CompleteAtomicBooleanAlgebra`, defines `CompAtBoolAlg.free := BoolAlg.free ⋙ BoolAlg.canonicalExtensionFunctor` with `CompAtBoolAlg.freeAdjunction` and double-power-set isomorphism `CompAtBoolAlg.freeIsoDoublePowerset`, and exhibits surjectivity / non-surjectivity witnesses on `ULift Bool` and `ULift ℕ` under standard Lean axioms.

**Main declarations**

- `BooleanAlgebra.IsCanonicalExtension`, `BooleanAlgebra.canonicalDense_iff_range`, `BooleanAlgebra.canonicalCompact_iff_range`, `BooleanAlgebra.isCanonicalExtension_iff_range`: canonical extension predicate and range-subset equivalences.
- `StoneSpectrum.canonicalExtensionEmb`, `StoneSpectrum.isCanonicalExtension_canonicalExtensionEmb`: Stone power-set canonical extension of any Boolean algebra.
- `BooleanAlgebra.IsCanonicalExtension.orderIsoStoneSpectrumSet`, `BooleanAlgebra.IsCanonicalExtension.completeLatticeHom_eq_orderIsoStoneSpectrumSet`, `BooleanAlgebra.IsCanonicalExtension.orderIso_eq_orderIsoStoneSpectrumSet`, `BooleanAlgebra.IsCanonicalExtension.existsUnique_orderIso`, `BooleanAlgebra.IsCanonicalExtension.completeAtomicBooleanAlgebra`: uniqueness of canonical extensions up to a unique order isomorphism and induced `CompleteAtomicBooleanAlgebra` structure.
- `BoolAlg.canonicalExtensionFunctor`, `BoolAlg.canonicalExtensionFunctor_eq_comp`, `BoolAlg.canonicalExtensionFunctor_map_canonicalExtensionEmb`: covariant canonical extension functor `BoolAlg ⥤ CompAtBoolAlg` and Stone–Tarski factorization.
- `BoolAlg.free`, `BoolAlg.freeAdjunction`, `FreeBooleanAlgebra.stoneSpectrumEquiv`, `BooleanAlgebra.IsCanonicalExtension.freeCabaLiftEquiv`, `BooleanAlgebra.IsCanonicalExtension.existsUnique_completeLatticeHom_of_free`, `Order.CompAtBoolAlg.free`, `Order.CompAtBoolAlg.freeAdjunction`, `Order.CompAtBoolAlg.freeIsoDoublePowerset`: free Boolean algebra and free complete atomic Boolean algebra adjunctions.
- `StoneSpectrum.not_surjective_canonicalExtensionEmb_free_nat`, `StoneSpectrum.surjective_canonicalExtensionEmb_free_bool`: infinite non-surjectivity and finite surjectivity witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness up to a unique commuting order isomorphism of the canonical extension of a Boolean algebra, together with complete atomicity. (3 declarations; Jónsson & Tarski 1951)
- *theorem, close match* — Universal lifting property of free complete atomic Boolean algebras contrasted with strictness of the canonical extension embedding on FreeBooleanAlgebra ℕ (and non-existence of unrestricted free complete Boolean algebras). (2 declarations; Hales 1964)

**Sources**: [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Hales 1964](https://doi.org/10.4064/fm-54-1-45-66), *On the non-existence of free complete Boolean algebras*


### Boolean Cardinal Invariants, Rothberger Gaps, and Standard Lean axioms Relations

`PaperLib.Order.BooleanAlgebra.CardinalInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/CardinalInvariants.lean) · 90 public theorems · 13 definitions · 1,391 lines

Flags: 4 formalization caveats

This module develops the cardinal invariants of infinite Boolean algebras — the partition number `BooleanAlgebra.partitionNumber` ($\mathfrak{a}(B)$), pseudointersection number `BooleanAlgebra.pseudointersectionNumber` ($\mathfrak{p}(B)$), splitting number `BooleanAlgebra.splittingNumber` ($\mathfrak{s}(B)$), and Rothberger gap number `BooleanAlgebra.rothbergerGapNumber` ($\mathfrak{b}(B)$) — together with Monk's Problem 8, finite/degenerate zero characterizations, order-isomorphism invariance, inequalities (under standard Lean axioms), countable atomless evaluations, and Rothberger-gap separation witnesses.

**Main declarations**

- `BooleanAlgebra.IsDisjointFamily`, `BooleanAlgebra.IsPartition`, `BooleanAlgebra.IsCenteredFamily`, `BooleanAlgebra.IsPseudointersection`, `BooleanAlgebra.HasPseudointersection`, `BooleanAlgebra.IsSplittingFamily`, `BooleanAlgebra.IsRothbergerGap`, `BooleanAlgebra.HasRothbergerGap`: core combinatorial families and Rothberger gaps on Boolean algebras.
- `BooleanAlgebra.partitionNumber`, `BooleanAlgebra.pseudointersectionNumber`, `BooleanAlgebra.splittingNumber`, `BooleanAlgebra.rothbergerGapNumber`, `BooleanAlgebra.MonkFreeProductPartitionProblem`: Boolean cardinal invariants and Monk's Problem 8.
- `OrderIso.lift_partitionNumber_eq`, `OrderIso.lift_pseudointersectionNumber_eq`, `OrderIso.lift_splittingNumber_eq`, `OrderIso.lift_rothbergerGapNumber_eq`: cross-universe order-isomorphism invariance of all four invariants.
- `BooleanAlgebra.aleph0_le_pseudointersectionNumber`, `BooleanAlgebra.pseudointersectionNumber_le_partitionNumber`, `BooleanAlgebra.partitionNumber_eq_aleph0_iff_pseudointersectionNumber_eq_aleph0`, `BooleanAlgebra.pseudointersectionNumber_le_splittingNumber`, `BooleanAlgebra.hasRothbergerGap_of_aleph_one_le_partitionNumber`, `BooleanAlgebra.rothbergerGapNumber_le_partitionNumber`: inequalities (under standard Lean axioms) and Rothberger gap bounds.
- `BooleanAlgebra.pseudointersectionNumber_freeBooleanAlgebra_nat`, `BooleanAlgebra.partitionNumber_freeBooleanAlgebra_nat`, `BooleanAlgebra.splittingNumber_freeBooleanAlgebra_nat`, `BooleanAlgebra.not_hasRothbergerGap_of_complete`, `BooleanAlgebra.splittingNumber_set_nat_eq_zero`: countable atomless evaluations and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Fundamental ZFC inequalities p(B) &lt;= a(B), p(B) &lt;= s(B), b(B) &lt;= a(B), equivalence a(B) = ℵ₀ &lt;-> p(B) = ℵ₀, countable atomless evaluations, and absence of Rothberger gaps in complete Boolean algebras. (10 declarations; Monk 1996)

**Sources**: [Monk 1996](https://doi.org/10.1007/978-3-0346-0334-8), *Cardinal Invariants on Boolean Algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Product Charges on Boolean Algebras

`PaperLib.Order.BooleanAlgebra.ChargeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ChargeProduct.lean) · 3 public theorems · 2 definitions · 586 lines

This module constructs finitely additive product probability charges for Boolean-independent homomorphisms into a common ambient Boolean algebra:

- `BooleanAlgebra.Charge.exists_prod_charge`: given bounded lattice homomorphisms `f : BoundedLatticeHom α γ` and `g : BoundedLatticeHom β γ` satisfying Boolean independence (`f a ⊓ g b = ⊥ → a = ⊥ ∨ b = ⊥`), any two probability charges `μ₁ : Charge α` and `μ₂ : Charge β` admit a probability charge `ω : Charge γ` with `ω (f a ⊓ g b) = μ₁ a * μ₂ b` for all `a : α` and `b : β`.
- Nontrivial positive and sharpness witnesses on `Set (Fin 2 × Fin 2)` and `Set (Fin 2)`.

**Main declarations**

- `BooleanAlgebra.Charge.exists_prod_charge`: existence of finitely additive product charges for Boolean-independent bounded lattice homomorphisms.

**Literature-linked results**

- *theorem, close match* — Existence of finitely additive product probability charges ω(f(a) ⊓ g(b)) = μ₁(a) μ₂(b) for Boolean-independent homomorphisms into an ambient Boolean algebra, and necessity of Boolean independence. (3 declarations; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, close match* — Extension of finitely additive product measures across independent Boolean subalgebras. (1 declaration; Sikorski 1969)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*


### Finitely Additive Charges and Extension Theorems on Boolean Algebras

`PaperLib.Order.BooleanAlgebra.Charges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Charges.lean) · 48 public theorems · 14 definitions · 1,163 lines

This module develops the general theory of bounded nonnegative finitely additive measures (charges) on arbitrary Boolean algebras `α`, together with probability charges, convex combinations, localizations, Dirac charges, basis uniqueness, and the Bhaskara Rao–Bhaskara Rao / Horn–Tarski extension theorems:

1. **Charges and Basic Calculus** (`BooleanAlgebra.Charge`, `BooleanAlgebra.Charge.IsProb`): nonnegative finitely additive functions `α → ℝ` vanishing at `⊥`, monotonicity, upper bound `μ a ≤ μ ⊤`, complementation `μ aᶜ = μ ⊤ - μ a`, inclusion–exclusion `μ (a ⊔ b) + μ (a ⊓ b) = μ a + μ b`, finite disjoint additivity, symmetric-difference Lipschitz bound, subalgebra restriction (`Charge.restrict`), lattice-homomorphism pullback (`Charge.comap`), nonnegative linear combinations (`Charge.comb`), localization (`Charge.localize`), Dirac charges from points of `StoneSpectrum α` (`Charge.dirac`), and uniqueness on a meet-closed generating basis (`Charge.eq_of_eq_on_basis`).
2. **Common Extension Theorem (Bhaskara Rao–Bhaskara Rao Theorem 3.6.1 & Corollary)**: `BooleanAlgebra.Charge.exists_common_extension_iff` characterizes simultaneous extendability of charges `μ₁ : Charge A` and `μ₂ : Charge B` on Boolean subalgebras `A, B : BooleanSubalgebra α` to `α` by the mutual order inequalities `(a : α) ≤ b → μ₁ a ≤ μ₂ b` and `(b : α) ≤ a → μ₂ b ≤ μ₁ a`, deduced via M. Riesz's cone extension theorem (`riesz_extension`) and layer-cake decomposition on `StoneSpectrum α`. For probability charges, one direction suffices (`BooleanAlgebra.Charge.exists_common_prob_extension_of_le`).
3. **One-Step Value-Prescribing Extension Theorem (Bhaskara Rao–Bhaskara Rao Theorem 3.3.3)**: `BooleanAlgebra.Charge.innerBound`, `BooleanAlgebra.Charge.outerBound`, `BooleanAlgebra.Charge.innerBound_le_outerBound`, and `BooleanAlgebra.Charge.exists_extension_eq_at` prove that a charge `μ : Charge B` extends to a charge `ν : Charge α` taking any prescribed value `d ∈ [innerBound B μ x, outerBound B μ x]` at `x : α`.
4. **Nontrivial Positive and Sharpness Witnesses**: concrete probability charges and incompatible-charge counterexamples on `Set (Fin 2)`.

**Main declarations**

- `BooleanAlgebra.Charge`, `BooleanAlgebra.Charge.IsProb`, `BooleanAlgebra.Charge.restrict`, `BooleanAlgebra.Charge.comap`, `BooleanAlgebra.Charge.comb`, `BooleanAlgebra.Charge.localize`, `BooleanAlgebra.Charge.dirac`: finitely additive charges and basic operations.
- `BooleanAlgebra.Charge.eq_of_eq_on_basis`: uniqueness of charges agreeing on a meet-closed generating basis.
- `BooleanAlgebra.Charge.exists_common_extension_iff`, `BooleanAlgebra.Charge.exists_common_prob_extension_of_le`: Bhaskara Rao–Bhaskara Rao common extension theorem and probability-charge specialization.
- `BooleanAlgebra.Charge.innerBound`, `BooleanAlgebra.Charge.outerBound`, `BooleanAlgebra.Charge.innerBound_le_outerBound`, `BooleanAlgebra.Charge.exists_extension_eq_at`, `BooleanAlgebra.Charge.exists_extension`: Horn–Tarski / Bhaskara Rao–Bhaskara Rao extension theorem with prescribed value in `[innerBound, outerBound]`.

**Literature-linked results**

- *theorem, exact match* — Bhaskara Rao–Bhaskara Rao common extension theorem characterizing simultaneous extendability of charges on two Boolean subalgebras by mutual order bounds. (3 declarations; Bhaskara Rao & Bhaskara Rao 1983)
- *theorem, exact match* — Horn–Tarski extension theorem for nonnegative finitely additive measures from a Boolean subalgebra to the ambient Boolean algebra, attaining any prescribed value in [innerBound, outerBound]. (3 declarations; Horn & Tarski 1948)

**Sources**: [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Horn & Tarski 1948](https://doi.org/10.1090/s0002-9947-1948-0028922-8), *Measures in Boolean Algebras*


### Boolean Contact Algebras, Clans, and the Dimov–Vakarelov Topological Representation Theorem

`PaperLib.Order.BooleanAlgebra.ContactAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ContactAlgebra.lean) · 61 public theorems · 16 definitions · 931 lines

This module develops Boolean contact algebras in the sense of Dimov–Vakarelov (`ContactRel`, `IsContactAlgebra`), canonical topological and relational models (`TopologicalSpace.RegularCloseds`, `Set.OverlapContact`, `RelContact`), contact clans (`ContactClan`) on bounded join-semilattices with contact, the clan topology on `ContactClan B`, and a self-contained proof in Lean with standard axioms of the Dimov–Vakarelov (2006) Topological Representation Theorem: every Boolean contact algebra `(B, C)` embeds as a Boolean subalgebra with preserved contact into the topological contact algebra `TopologicalSpace.RegularCloseds X` of a compact, semiregular, $T_0$ topological space `X`.

**Main declarations**

- `ContactRel`, `IsContactAlgebra`, `IsContactAlgebra.isContactAlgebra_iff`, `IsContactAlgebra.of_orderIso`: contact relation typeclass and the five Boolean contact algebra axioms `(C1)–(C5)` together with derived monotonicity, symmetry, join-distributivity, and order-isomorphism transport.
- `TopologicalSpace.RegularCloseds.instContactRel`, `TopologicalSpace.RegularCloseds.instIsContactAlgebra`: canonical topological contact algebra on `TopologicalSpace.RegularCloseds X`.
- `Set.OverlapContact`, `RelContact`, `ContactRel.overlap`, `ContactRel.rel`, `Set.isContactAlgebra_rel`, `Set.isContactAlgebra_overlap`: relational and overlap contact algebra structures on `Set W`.
- `ContactClan`, `ContactClan.instSetLike`, `StoneSpectrum.toContactClan`, `IsContactAlgebra.exists_clan_mem_of_contact`: contact clans on bounded join-semilattices, ultrafilter inclusions, and two-ultrafilter clan existence for pairs in contact (via Grätzer's prime filter separation theorem).
- `ContactClan.instTopologicalSpace`, `ContactClan.basicOpen`, `ContactClan.basicClosed`, `ContactClan.interior_basicClosed`, `ContactClan.closure_basicOpen`, `ContactClan.instIsSemiregularSpace`, `ContactClan.instT0Space`, `ContactClan.instCompactSpace`: the clan space of a Boolean contact algebra as a compact, semiregular, $T_0$ space whose basic closed sets are regular closed.
- `IsContactAlgebra.regularClosedHom`, `IsContactAlgebra.exists_compact_semiregular_t0_embedding`: the Dimov–Vakarelov (2006) topological representation theorem for arbitrary Boolean contact algebras.
- `TopologicalSpace.RegularCloseds.contact_Icc_zero_one_one_two`, `Set.pathRelFin3`, `Set.isContactAlgebra_pathRelFin3`: nontrivial Euclidean and finite relational contact algebra witnesses.

**Literature-linked results**

- *theorem, exact match* — Dimov–Vakarelov topological representation theorem: every Boolean contact algebra embeds contact-preservingly into the Boolean contact algebra of regular closed subsets of a compact semiregular T₀ space of clans. (5 declarations; Dimov & Vakarelov 2006)
- *theorem, close match* — Relational and topological representation theory of Boolean contact algebras. (3 declarations; Düntsch & Winter 2005)

**Sources**: [Dimov & Vakarelov 2006](https://doi.org/10.3233/fun-2006-742-303), *Contact Algebras and Region-based Theory of Space: A Proximity Approach – I*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*; Johnstone 1982, *Stone Spaces*


### Boolean Contact Algebras, Morphisms, and First-Order Padoa Invariance

`PaperLib.Order.BooleanAlgebra.ContactAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ContactAlgebra/Basic.lean) · 99 public theorems · 18 definitions · 984 lines

This module develops the axiomatic foundation of **Boolean contact algebras** (BCAs), their extremal contact relations, connectedness properties, strong infinitary extensionality `(C4*)`, contact isomorphisms, and first-order Padoa invariance in the signature `PaperLib.FirstOrder.Language.booleanContact` ($\mathcal{L}_{\mathrm{BCA}}$).

**Main declarations**

- `PaperLib.BooleanContactAlgebra.IsContactRelation`, `PaperLib.BooleanContactAlgebra.isContactRelation_iff`: axiomatic characterization `(C0)`–`(C4)` and basic contact calculus (`not_contact_bot_left`, `not_contact_bot_right`, `ne_bot_of_contact`, `contact_mono`, `contact_sup_right_iff`, `contact_sup_left_iff`, `contact_finset_sup_right_iff`, `contact_of_inf_ne_bot`).
- `PaperLib.BooleanContactAlgebra.overlapContact`, `PaperLib.BooleanContactAlgebra.maxContact`, `PaperLib.BooleanContactAlgebra.IsOverlapContact`, `PaperLib.BooleanContactAlgebra.IsMaxContact`, `PaperLib.BooleanContactAlgebra.overlapContact_le`, `PaperLib.BooleanContactAlgebra.le_maxContact`, `PaperLib.BooleanContactAlgebra.exists_maxContact_not_overlapContact`, `PaperLib.BooleanContactAlgebra.overlapContact_lt_maxContact`, `PaperLib.BooleanContactAlgebra.overlapContact_lt_maxContact_of_four_le_card`, `PaperLib.BooleanContactAlgebra.exists_strict_overlap_lt_max_bool_prod`: extremal sandwich $\mathsf{C}_{\mathrm{min}} \le \mathsf{C} \le \mathsf{C}_{\mathrm{max}}$ and strict separation whenever $B$ has an element outside $\{\bot, \top\}$ (including $|B| \ge 4$ and $\mathrm{Bool} \times \mathrm{Bool}$).
- `PaperLib.BooleanContactAlgebra.IsBCAConnected`, `PaperLib.BooleanContactAlgebra.SatisfiesConnectednessAxiom`, `PaperLib.BooleanContactAlgebra.IsStrongContact`, `PaperLib.BooleanContactAlgebra.satisfiesConnectednessAxiom_iff_isBCAConnected_top`, `PaperLib.BooleanContactAlgebra.satisfiesConnectednessAxiom_maxContact`, `PaperLib.BooleanContactAlgebra.isBCAConnected_of_isAtom`, `PaperLib.BooleanContactAlgebra.isStrongContact_of_finite`: contact-connectedness, the connectedness axiom, and strong infinitary extensionality `(C4*)`.
- `PaperLib.BooleanContactAlgebra.ContactIso`: bundled contact isomorphisms extending `B₁ ≃o B₂` with `EquivLike`, `OrderIsoClass`, `refl`, `symm`, `trans`, and preservation of `IsContactRelation`, `IsOverlapContact`, `IsMaxContact`, `IsBCAConnected`, `SatisfiesConnectednessAxiom`, and `IsStrongContact`.
- `PaperLib.FirstOrder.Language.BooleanContactFunc`, `PaperLib.FirstOrder.Language.BooleanContactRel`, `PaperLib.FirstOrder.Language.booleanContact`, `PaperLib.FirstOrder.Language.booleanContactStructure`, `PaperLib.BooleanContactAlgebra.ContactIso.toLanguageEquiv`, `PaperLib.BooleanContactAlgebra.ContactIso.realize_formula_iff`, `PaperLib.BooleanContactAlgebra.ContactIso.realize_formula_fin_one_iff`, `PaperLib.BooleanContactAlgebra.ContactIso.not_firstOrder_definable_of_separating`: first-order language $\mathcal{L}_{\mathrm{BCA}}$, canonical structures, and Padoa invariance.

**Literature-linked results**

- *theorem, close match* — Elementary calculus of Boolean contact algebras, extremal sandwich between overlap contact and maximal contact, connectedness characterization, and automatic strong contact on finite Boolean algebras. (13 declarations; Düntsch & Winter 2005)
- *theorem, close match* — Separation of minimal (overlap) and maximal contact relations on Boolean algebras with nontrivial elements and connectedness properties of extremal contact relations. (5 declarations; Dimov & Vakarelov 2006)
- *theorem, narrower than source* — Specialization of first-order isomorphism invariance and Padoa's undefinability method to predicates on Boolean contact algebras. (4 declarations; Hodges 1997)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*; [Dimov & Vakarelov 2006](https://doi.org/10.3233/fun-2006-742-303), *Contact Algebras and Region-based Theory of Space: A Proximity Approach – I*; Hodges 1997, *A Shorter Model Theory*


### Grzegorczyk Contact Algebras, Grzegorczyk Points, and Concentric Spatial Duality

`PaperLib.Order.BooleanAlgebra.ContactAlgebra.Grzegorczyk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ContactAlgebra/Grzegorczyk.lean) · 78 public theorems · 16 definitions · 1,486 lines

This module develops the representation and duality theory of **Grzegorczyk contact algebras** (Grzegorczyk 1960; Roeper 1997; Düntsch–Winter 2005), connecting Grzegorczyk contact algebras `(B, C)` and concentric topological spaces `X` (with spatial duality `X ≃ₜ GrzPoint (RegularOpen X)` under the countable chain condition):

1. **Grzegorczyk representatives (`PaperLib.BooleanContactAlgebra.IsGRepresentative`)**: nonempty `⊥`-free chains under `wellInsideOfContact C` (`≪`) with no `≪`-minimum and the focal contact property, truncation `IsGRepresentative.trunc`, and `PaperLib.Order.PFilter.ofGRepresentative`.
2. **Grzegorczyk points (`PaperLib.BooleanContactAlgebra.IsGrzPoint`, `GrzPoint`)**: roundness, properness, Maltese-cross property, contact separation, De Vries end property (`IsGrzPoint.isDeVriesEnd`) without `(DV6)`, and the canonical embedding `GrzPoint.toDeVriesEnd`.
3. **Grzegorczyk contact algebras (`PaperLib.BooleanContactAlgebra.IsGrzegorczykContact`)**: axioms `(G1)` and `(G2)`, redundancy of join distributivity `(C4)` (`isContactRelation_of_G1_G2`), and redundancy of `(DV7)` (`exists_ne_bot_wellInside_of_isGrzegorczykContact`).
4. **Concentric space `GrzPoint C` & algebraic representation**: regular-open basis `GrzPoint.basicSet`, closure formula `GrzPoint.closure_basicSet_eq`, concentricity (`GrzPoint.instIsConcentricSpace`), dense De Vries embedding `GrzPoint.regularOpenEmbedding`, and complete-algebra isomorphism `GrzPoint.completeRegularOpenIso`.
5. **Concentric spaces, CCC transfer, and spatial duality**: canonical Grzegorczyk contact structures on `RegularOpen X` and `RegularCloseds X` for concentric spaces `X`, CCC transfer between `TopologicalSpace.HasSuslinProperty` and `Forcing.HasCCC`, mutual covering equivalence, spatial duality `PaperLib.TopologicalSpace.grzPointHomeomorph`, and witnesses on `ℝ`, `Bool²`.

**Main declarations**

- `PaperLib.BooleanContactAlgebra.IsGRepresentative`, `PaperLib.BooleanContactAlgebra.IsGRepresentative.trunc`, `PaperLib.Order.PFilter.ofGRepresentative`, `PaperLib.Order.PFilter.mem_ofGRepresentative_iff`
- `PaperLib.BooleanContactAlgebra.IsGrzPoint`, `PaperLib.BooleanContactAlgebra.IsGrzPoint.isRound`, `PaperLib.BooleanContactAlgebra.IsGrzPoint.isProper`, `PaperLib.BooleanContactAlgebra.IsGrzPoint.maltese`, `PaperLib.BooleanContactAlgebra.IsGrzPoint.compl_mem_of_not_contact`, `PaperLib.BooleanContactAlgebra.IsGrzPoint.isDeVriesEnd`, `PaperLib.BooleanContactAlgebra.GrzPoint`, `PaperLib.BooleanContactAlgebra.GrzPoint.toDeVriesEnd`
- `PaperLib.BooleanContactAlgebra.IsGrzegorczykContact`, `PaperLib.BooleanContactAlgebra.isContactRelation_of_G1_G2`, `PaperLib.BooleanContactAlgebra.exists_ne_bot_wellInside_of_isGrzegorczykContact`
- `PaperLib.BooleanContactAlgebra.GrzPoint.basicSet`, `PaperLib.BooleanContactAlgebra.GrzPoint.instTopologicalSpace`, `PaperLib.BooleanContactAlgebra.GrzPoint.closure_basicSet_eq`, `PaperLib.BooleanContactAlgebra.GrzPoint.isRegularOpen_basicSet`, `PaperLib.BooleanContactAlgebra.GrzPoint.contact_iff_nonempty_inter_closure_basicSet`, `PaperLib.BooleanContactAlgebra.GrzPoint.instIsConcentricSpace`, `PaperLib.BooleanContactAlgebra.GrzPoint.regularOpenEmbedding`, `PaperLib.BooleanContactAlgebra.GrzPoint.regularOpenEmbedding_isDense`, `PaperLib.BooleanContactAlgebra.GrzPoint.contact_regularOpenEmbedding_iff`, `PaperLib.BooleanContactAlgebra.GrzPoint.completeRegularOpenIso`
- `PaperLib.TopologicalSpace.RegularOpen.instIsGrzegorczykContact`, `PaperLib.TopologicalSpace.RegularCloseds.instIsGrzegorczykContact`, `PaperLib.Forcing.hasCCC_nonzero_of_hasSuslinProperty`, `PaperLib.BooleanContactAlgebra.GrzPoint.hasSuslinProperty_of_hasCCC`, `PaperLib.BooleanContactAlgebra.GrzPoint.ofGRepresentative_eq_iff_mutual_cover`, `PaperLib.TopologicalSpace.grzPointHomeomorph`, `PaperLib.BooleanContactAlgebra.GrzPoint.realHomeomorph`, `PaperLib.BooleanContactAlgebra.not_isGrzegorczykContact_maxContact_bool_prod`

**Literature-linked results**

- *theorem, close match* — Point generation from Grzegorczyk representatives, redundancy of join distributivity under (G2), and topological representation of contact via intersecting closures of basic open sets. (5 declarations; Grzegorczyk 1960)
- *theorem, close match* — Concentricity of the Grzegorczyk point space, regular-openness of basic sets, dense contact-preserving representation in regular open sets, and Grzegorczyk contact structure on concentric spaces. (9 declarations; Roeper 1997)
- *theorem, close match* — Filter characterizations of points in Boolean contact algebras, derivation of well-inside density (DV7) from Grzegorczyk axioms, and mutual-covering equivalence of representatives. (4 declarations; Düntsch & Winter 2005)
- *theorem, narrower than source* — Equivalence between the topological Suslin property and the countable chain condition on the forcing poset of nonzero regular open sets. (3 declarations; Jech 2003)

**Sources**: Engelking 1989, *General topology*; [Grzegorczyk 1960](https://doi.org/10.1007/bf00485101), *Axiomatizability of geometry without points*; [Roeper 1997](https://doi.org/10.1023/a:1017904631349), *Region-Based Topology*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Topological Regular Closed Contact Algebras and Internal Connectedness

`PaperLib.Order.BooleanAlgebra.ContactAlgebra.Topological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ContactAlgebra/Topological.lean) · 39 public theorems · 4 definitions · 693 lines

This module equips the complete Boolean algebra `TopologicalSpace.RegularCloseds X` ($\mathrm{RC}(X)$) of regular closed subsets of an arbitrary topological space $X$ with its canonical **topological contact relation** `PaperLib.TopologicalSpace.RegularCloseds.contact` ($U \mathbin{\mathsf{C}}_X V \iff U \cap V \neq \emptyset$) and develops **internal connectedness** (`PaperLib.TopologicalSpace.RegularCloseds.IsInternallyConnected`, meaning `IsConnected (interior U)`), together with the full equivalence suite relating BCA connectedness, topological connectedness, overlap contact, atoms, contact isomorphisms, and homeomorphism functoriality.

**Main declarations**

- `PaperLib.TopologicalSpace.RegularCloseds.contact`, `PaperLib.TopologicalSpace.RegularCloseds.contact_iff`, `PaperLib.TopologicalSpace.RegularCloseds.contact_of_mem`, `PaperLib.TopologicalSpace.RegularCloseds.isContactRelation_contact`, `PaperLib.TopologicalSpace.RegularCloseds.instIsContactRelationContact`, `PaperLib.TopologicalSpace.RegularCloseds.isMaxContact_of_exists_mem`, `PaperLib.TopologicalSpace.RegularCloseds.instFinite`: canonical topological contact relation on `RegularCloseds X`, `(C0)`–`(C4)` verification, focal-point criterion for maximal contact, and finiteness transfer.
- `PaperLib.TopologicalSpace.RegularCloseds.ofClopen`, `PaperLib.TopologicalSpace.RegularCloseds.coe_ofClopen`, `PaperLib.TopologicalSpace.RegularCloseds.ofClopen_compl`: canonical embedding of clopen subsets into `RegularCloseds X`.
- `PaperLib.TopologicalSpace.RegularCloseds.IsInternallyConnected`, `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_iff`, `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_top_iff`, `PaperLib.TopologicalSpace.RegularCloseds.IsInternallyConnected.isConnected_coe`, `PaperLib.TopologicalSpace.RegularCloseds.IsInternallyConnected.isBCAConnected`: internal connectedness $c^{\circ}(U)$ and its relation to `ConnectedSpace X`, `IsConnected`, and `PaperLib.BooleanContactAlgebra.IsBCAConnected`.
- `PaperLib.TopologicalSpace.RegularCloseds.isBCAConnected_iff_isPreconnected`, `PaperLib.TopologicalSpace.RegularCloseds.isBCAConnected_iff_isConnected`, `PaperLib.TopologicalSpace.RegularCloseds.satisfiesConnectednessAxiom_iff_preconnectedSpace`, `PaperLib.TopologicalSpace.RegularCloseds.satisfiesConnectednessAxiom_iff_connectedSpace`: topological characterization of contact-connectedness and the connectedness axiom.
- `PaperLib.TopologicalSpace.RegularCloseds.isOverlapContact_iff_forall_isClopen`, `PaperLib.TopologicalSpace.RegularCloseds.isOverlapContact_of_discreteTopology`, `PaperLib.TopologicalSpace.RegularCloseds.IsOverlapContact.interior_eq_coe`, `PaperLib.TopologicalSpace.RegularCloseds.IsInternallyConnected.of_isAtom`, `PaperLib.TopologicalSpace.RegularCloseds.exists_disjoint_split_of_not_isInternallyConnected`, `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_iff_isAtom_of_isOverlapContact`, and (in `PaperLib.TopologicalSpace.RegularCloseds`) `exists_noncontact_split_top_of_not_isInternallyConnected`, `ContactIso.isInternallyConnected_iff_of_isOverlapContact_left`, `ContactIso.isInternallyConnected_iff_of_isOverlapContact_right`: overlap-contact characterization via clopen regular closed sets, splitting theorems, atom characterization of internal connectedness under overlap contact, and contact-isomorphism invariance.
- `PaperLib.Homeomorph.regularClosedsContactIso`, `PaperLib.TopologicalSpace.RegularCloseds.coe_regularClosedsContactIso_apply`, `PaperLib.TopologicalSpace.RegularCloseds.coe_regularClosedsContactIso_symm_apply`, `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_regularClosedsContactIso_iff`: homeomorphism-induced contact isomorphism preserving internal connectedness.
- Concrete examples on `ℝ`: `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_Icc`, `PaperLib.TopologicalSpace.RegularCloseds.isInternallyConnected_Icc_zero_one`, `PaperLib.TopologicalSpace.RegularCloseds.isRegularClosed_Icc_zero_one_union_two_three`, `PaperLib.TopologicalSpace.RegularCloseds.isRegularClosed_Icc_union_not_isInternallyConnected`, `PaperLib.TopologicalSpace.RegularCloseds.overlapContact_lt_contact_lt_maxContact_real`.

**Literature-linked results**

- *theorem, close match* — Verification that regular closed subsets with nonempty intersection form a Boolean contact algebra, equivalence between BCA connectedness and topological connectedness, and characterization of overlap contact via clopenness. (7 declarations; Düntsch & Winter 2005)
- *theorem, close match* — Internal connectedness properties of regular closed sets, disjoint regular-closed splitting of non-internally-connected regions, and atom characterization under overlap contact. (6 declarations; Dimov & Vakarelov 2006)

**Sources**: Engelking 1989, *General topology*; [Roeper 1997](https://doi.org/10.1023/a:1017904631349), *Region-Based Topology*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*; [Dimov & Vakarelov 2006](https://doi.org/10.3233/fun-2006-742-303), *Contact Algebras and Region-based Theory of Space: A Proximity Approach – I*


### Whitehead Abstractive Sets, Whitehead Points, and the Biacino–Gerla–Gruszczyński Theorem

`PaperLib.Order.BooleanAlgebra.ContactAlgebra.Whitehead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ContactAlgebra/Whitehead.lean) · 54 public theorems · 18 definitions · 1,299 lines

This module develops Whitehead's point-free construction of spatial points via **abstractive sets** in Boolean contact algebras (Whitehead 1929; Biacino–Gerla 1996; Gruszczyński–Pietruszczak 2008) and proves the **Biacino–Gerla–Gruszczyński coincidence theorem** identifying Whitehead points and Grzegorczyk points (`WhiteheadPoint C ≃ GrzPoint C`) in atomless ccc Boolean contact algebras satisfying dense interpolation `(DV6)`, density `(DV7)`, and the connectedness axiom `(C5)`:

1. **Whitehead abstractive sets (`PaperLib.BooleanContactAlgebra.IsAbstractive`)**: nonempty `⊥`-free chains under `wellInsideOfContact C` (`≪`) with no `≤`-minimum element, total comparability `le_total`, strict descending predecessors `exists_lt` and `exists_wellInside`, atomless separation `exists_disjoint_wellInside_of_not_isAtom`, the inclusion `IsGRepresentative.isAbstractive` in atomless BCAs with `(DV7)`, and atomlessness of `TopologicalSpace.RegularOpen X` for Hausdorff spaces without isolated points (`PaperLib.TopologicalSpace.RegularOpen.forall_not_isAtom`).
2. **Covering, similarity, geometrical objects, and Whitehead points**: the mereological covering preorder `PaperLib.BooleanContactAlgebra.Covers`, similarity equivalence `PaperLib.BooleanContactAlgebra.IsSimilar`, the partially ordered quotient of geometrical objects `PaperLib.BooleanContactAlgebra.GeometricalObject` (`[A₁] ≤ [A₂] ↔ Covers A₂ A₁`), Whitehead representatives `PaperLib.BooleanContactAlgebra.IsWhiteheadRepresentative`, and Whitehead points `PaperLib.BooleanContactAlgebra.IsWhiteheadPoint` / `PaperLib.BooleanContactAlgebra.WhiteheadPoint` characterized as minimal geometrical objects (`isWhiteheadPoint_iff_minimal`), together with covering symmetry `IsGRepresentative.covers_symm` and `IsGRepresentative.isWhiteheadRepresentative`.
3. **$\omega$-abstractive sets, Biacino–Gerla–Gruszczyński coincidence, and Euclidean realization**: countable cofinal chains `PaperLib.BooleanContactAlgebra.IsOmegaAbstractive`, the non-tangential connectedness characterization `(C5) ↔ (C5*)` (`satisfiesConnectednessAxiom_iff_strict_lt_of_wellInside`), upgrade of $\omega$-abstractive W-representatives to G-representatives (`IsOmegaAbstractive.isGRepresentative_of_whitehead`), ccc cofinal chain extraction (`IsAbstractive.isOmegaAbstractive_of_hasCCC`), the coincidence theorem `isGRepresentative_iff_isWhiteheadRepresentative`, the point equivalence and homeomorphism `whiteheadPointEquivGrzPoint` / `whiteheadPointHomeomorph` inducing concentricity on `WhiteheadPoint C`, and full Euclidean realization on `EuclideanSpace ℝ (Fin n)` (`[NeZero n]`) alongside the `n = 0` atomic obstruction.

**Main declarations**

- `PaperLib.BooleanContactAlgebra.IsAbstractive`, `PaperLib.BooleanContactAlgebra.isAbstractive_def`, `PaperLib.BooleanContactAlgebra.isAbstractive_iff`, `PaperLib.BooleanContactAlgebra.IsAbstractive.nonempty`, `PaperLib.BooleanContactAlgebra.IsAbstractive.bot_notMem`, `PaperLib.BooleanContactAlgebra.IsAbstractive.linear`, `PaperLib.BooleanContactAlgebra.IsAbstractive.no_min`, `PaperLib.BooleanContactAlgebra.IsAbstractive.le_total`, `PaperLib.BooleanContactAlgebra.IsAbstractive.exists_lt`, `PaperLib.BooleanContactAlgebra.IsAbstractive.exists_wellInside`
- `PaperLib.BooleanContactAlgebra.forall_not_isAtom_iff`, `PaperLib.BooleanContactAlgebra.exists_disjoint_wellInside_of_not_isAtom`, `PaperLib.BooleanContactAlgebra.IsGRepresentative.isAbstractive`, `PaperLib.TopologicalSpace.RegularOpen.forall_not_isAtom`
- `PaperLib.BooleanContactAlgebra.Covers`, `PaperLib.BooleanContactAlgebra.covers_def`, `PaperLib.BooleanContactAlgebra.covers_iff`, `PaperLib.BooleanContactAlgebra.covers_refl`, `PaperLib.BooleanContactAlgebra.covers_trans`, `PaperLib.BooleanContactAlgebra.covers_of_subset`
- `PaperLib.BooleanContactAlgebra.IsSimilar`, `PaperLib.BooleanContactAlgebra.isSimilar_def`, `PaperLib.BooleanContactAlgebra.isSimilar_iff`, `PaperLib.BooleanContactAlgebra.isSimilar_refl`, `PaperLib.BooleanContactAlgebra.isSimilar_symm`, `PaperLib.BooleanContactAlgebra.isSimilar_trans`
- `PaperLib.BooleanContactAlgebra.AbstractiveSet`, `PaperLib.BooleanContactAlgebra.abstractiveSetoid`, `PaperLib.BooleanContactAlgebra.GeometricalObject`, `PaperLib.BooleanContactAlgebra.GeometricalObject.mk`, `PaperLib.BooleanContactAlgebra.GeometricalObject.instPartialOrder`, `PaperLib.BooleanContactAlgebra.GeometricalObject.coversRel_iff_le`
- `PaperLib.BooleanContactAlgebra.IsWhiteheadRepresentative`, `PaperLib.BooleanContactAlgebra.isWhiteheadRepresentative_def`, `PaperLib.BooleanContactAlgebra.isWhiteheadRepresentative_iff`, `PaperLib.BooleanContactAlgebra.IsWhiteheadRepresentative.isSimilar_of_covers`, `PaperLib.BooleanContactAlgebra.IsWhiteheadRepresentative.of_isSimilar`, `PaperLib.BooleanContactAlgebra.IsWhiteheadPoint`, `PaperLib.BooleanContactAlgebra.isWhiteheadPoint_iff_minimal`, `PaperLib.BooleanContactAlgebra.WhiteheadPoint`
- `PaperLib.BooleanContactAlgebra.IsGRepresentative.exists_not_contact_of_not_covers`, `PaperLib.BooleanContactAlgebra.IsGRepresentative.inf_ne_bot_of_covers`, `PaperLib.BooleanContactAlgebra.IsGRepresentative.covers_symm`, `PaperLib.BooleanContactAlgebra.IsGRepresentative.isWhiteheadRepresentative`
- `PaperLib.BooleanContactAlgebra.IsOmegaAbstractive`, `PaperLib.BooleanContactAlgebra.isOmegaAbstractive_def`, `PaperLib.BooleanContactAlgebra.isOmegaAbstractive_iff`, `PaperLib.BooleanContactAlgebra.wellInsideOfContact_inf_left_right`, `PaperLib.BooleanContactAlgebra.satisfiesConnectednessAxiom_iff_strict_lt_of_wellInside`, `PaperLib.BooleanContactAlgebra.IsOmegaAbstractive.isGRepresentative_of_whitehead`, `PaperLib.BooleanContactAlgebra.IsAbstractive.isOmegaAbstractive_of_hasCCC`, `PaperLib.BooleanContactAlgebra.isGRepresentative_iff_isWhiteheadRepresentative`, `PaperLib.BooleanContactAlgebra.WhiteheadPoint.basicSet`, `PaperLib.BooleanContactAlgebra.WhiteheadPoint.instTopologicalSpace`, `PaperLib.BooleanContactAlgebra.whiteheadPointEquivGrzPoint`, `PaperLib.BooleanContactAlgebra.whiteheadPointHomeomorph`, `PaperLib.BooleanContactAlgebra.WhiteheadPoint.isConcentricSpace`, `PaperLib.BooleanContactAlgebra.euclideanSpaceWhiteheadHomeomorph`, `PaperLib.BooleanContactAlgebra.euclideanSpace_regularOpen_whitehead_realization`, `PaperLib.BooleanContactAlgebra.isEmpty_whiteheadPoint_euclideanSpace_zero`

**Literature-linked results**

- *theorem, close match* — Inclusion of Grzegorczyk representatives among Whitehead representatives in atomless BCAs and the Biacino–Gerla–Gruszczyński coincidence theorem under the countable chain condition, dense interpolation, density, and connectedness. (7 declarations; Biacino & Gerla 1996)
- *theorem, close match* — Non-tangential characterization of connectedness, concentricity of the Whitehead point space, and Euclidean regular-open realization for positive dimensions. (4 declarations; Gruszczyński & Pietruszczak 2009)

**Sources**: Engelking 1989, *General topology*; [Biacino & Gerla 1996](https://doi.org/10.1305/ndjfl/1039886519), *Connection Structures: Grzegorczyk's and Whitehead's Definitions of Point*; [Gruszczyński & Pietruszczak 2008](https://doi.org/10.2178/bsl/1231081462), *Full Development of Tarski's Geometry of Solids*; [Gruszczyński & Pietruszczak 2009](https://doi.org/10.12775/llp.2009.009), *Space, points and mereology. On foundations of point-free Euclidean geometry*


### De Vries Algebras, Contact Bridges, and Regular Open Models

`PaperLib.Order.BooleanAlgebra.DeVriesAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/DeVriesAlgebra/Basic.lean) · 87 public theorems · 20 definitions · 1,253 lines

This module develops **De Vries algebras** (compingent Boolean algebras, de Vries 1962), their bidirectional correspondence with **Boolean contact algebras**, structure-preserving embeddings and isomorphisms, and their canonical topological realization on the complete Boolean algebra `TopologicalSpace.RegularOpen X` of regular open subsets of a $\kappa$-normal weakly regular space.

**Main declarations**

- `PaperLib.Order.DeVries.IsDeVriesRelation`, `PaperLib.Order.DeVries.isDeVriesRelation_def`, `PaperLib.Order.DeVries.isDeVriesRelation_iff`: axiomatization `(DV1)`–`(DV7)` of the well-inside relation $x \ll y$ on a Boolean algebra `B`, together with derived calculus (`bot_wellInside`, `wellInside_top`, `wellInside_trans`, `wellInside_mono_left`, `wellInside_mono_right`, `sup_wellInside`, `wellInside_inf_left_right`, `wellInside_sdiff`, `wellInside_compl_iff`) and transport along order isomorphisms (`PaperLib.Order.DeVries.isDeVriesRelation_of_orderIso`).
- `PaperLib.BooleanContactAlgebra.wellInsideOfContact`, `PaperLib.BooleanContactAlgebra.wellInsideOfContact_def`, `PaperLib.BooleanContactAlgebra.wellInsideOfContact_iff`, `PaperLib.Order.DeVries.contactOfWellInside`, `PaperLib.Order.DeVries.contactOfWellInside_def`, `PaperLib.Order.DeVries.contactOfWellInside_iff`, `PaperLib.BooleanContactAlgebra.isDeVriesRelation_wellInsideOfContact`, `PaperLib.Order.DeVries.isContactRelation_contactOfWellInside_of_axioms`, `PaperLib.Order.DeVries.instIsContactRelationContactOfWellInside`, `PaperLib.Order.DeVries.wellInsideOfContact_contactOfWellInside`, `PaperLib.Order.DeVries.contactOfWellInside_wellInsideOfContact`: duality between contact relations $x \mathbin{\mathsf{C}} y$ and well-inside relations $x \ll y \iff \neg(x \mathbin{\mathsf{C}} y^c)$.
- `PaperLib.Order.DeVries.DeVriesEmbedding`, `PaperLib.Order.DeVries.DeVriesEmbedding.IsDense`, `PaperLib.Order.DeVries.DeVriesIso`, `PaperLib.Order.DeVries.DeVriesIso.toContactIso`, `PaperLib.BooleanContactAlgebra.ContactIso.toDeVriesIso`: De Vries embeddings, dense De Vries embeddings, De Vries isomorphisms, and contact-isomorphism equivalences.
- `PaperLib.TopologicalSpace.IsKappaNormalSpace`, `PaperLib.TopologicalSpace.isKappaNormalSpace_iff`, `PaperLib.TopologicalSpace.isKappaNormalSpace_iff_regularOpen_interpolation`, `PaperLib.TopologicalSpace.instIsKappaNormalSpaceOfNormalSpace`: Ščepin's $\kappa$-normality (separation of disjoint regular closed sets by disjoint open sets), its regular-open interpolation characterization, and instantiation from `NormalSpace`.
- `PaperLib.TopologicalSpace.IsWeaklyRegularSpace`, `PaperLib.TopologicalSpace.isWeaklyRegularSpace_iff`, `PaperLib.TopologicalSpace.IsWeaklyRegularSpace.exists_regularOpen_closure_subset`, `PaperLib.TopologicalSpace.isWeaklyRegularSpace_iff_regularOpen`, `PaperLib.TopologicalSpace.instIsWeaklyRegularSpaceOfRegularSpace`: weak regularity, its regular-open characterization on semiregular spaces, and instantiation from `RegularSpace`.
- `PaperLib.TopologicalSpace.RegularOpen.wellInside`, `PaperLib.TopologicalSpace.RegularOpen.wellInside_iff`, `PaperLib.TopologicalSpace.RegularOpen.instIsDeVriesRelation`: the canonical well-inside relation $U \ll V \iff \overline{U} \subseteq V$ on `RegularOpen X`, forming a De Vries algebra whenever `X` is $\kappa$-normal and weakly regular.
- Positive and sharpness witnesses: `PaperLib.TopologicalSpace.RegularOpen.isDeVriesRelation_real`, `PaperLib.TopologicalSpace.RegularOpen.wellInside_Ioo_real`, `PaperLib.TopologicalSpace.threePointKappaTopology`, `PaperLib.TopologicalSpace.not_isWeaklyRegularSpace_prop_and_regularOpen_holds`.

**Literature-linked results**

- *theorem, close match* — Derived calculus of De Vries subordination relations and verification that RegularOpen X satisfies dense interpolation (DV6) under κ-normality and density (DV7) under weak regularity. (9 declarations; Bezhanishvili 2011)
- *theorem, close match* — Bijective correspondence between Boolean contact relations satisfying interpolation and density and De Vries relations. (4 declarations; Düntsch & Winter 2005)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Engelking 1989, *General topology*; [Bezhanishvili 2011](https://doi.org/10.1007/s10485-011-9252-5), *De Vries Algebras and Compact Regular Frames*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*


### De Vries Ends, End Space Topology, and De Vries Duality

`PaperLib.Order.BooleanAlgebra.DeVriesAlgebra.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/DeVriesAlgebra/Duality.lean) · 65 public theorems · 11 definitions · 1,393 lines

This module develops the representation and duality theory of **De Vries algebras** (compingent Boolean algebras, de Vries 1962), establishing the correspondence between De Vries algebras `(B, ≪)` and compact Hausdorff spaces `X` equipped with their regular-open well-inside relation $U \ll V \iff \overline{U} \subseteq V$:

1. **Round filters, dependent-choice chains, and round adjunctions**: `PaperLib.Order.PFilter.IsRound` ($x \in F \implies \exists y \in F,\, y \ll x$), closure under `⊤` and nonempty chain suprema (`PaperLib.Order.PFilter.isRound_sSup_chain`), dependent-choice construction of proper round filters containing any nonzero element (`PaperLib.Order.DeVries.exists_seq_wellInside`, `PaperLib.Order.DeVries.exists_isRound_isProper_mem`), and single-pair round adjunction `PaperLib.Order.PFilter.roundAdjoin`.
2. **De Vries ends and prime/contact characterizations**: maximal proper round filters `PaperLib.Order.PFilter.IsDeVriesEnd`, Zorn extension `PaperLib.Order.PFilter.IsRound.exists_le_isDeVriesEnd`, existence of ends containing any nonzero element (`PaperLib.Order.DeVries.exists_isDeVriesEnd_mem`), prime, contact, and $(\maltese)$ characterizations (`PaperLib.Order.PFilter.isDeVriesEnd_iff_wellInside_mem_or_compl_mem`, `PaperLib.Order.PFilter.isDeVriesEnd_iff_compl_mem_of_not_contact`, `PaperLib.Order.PFilter.forall_contact_iff_compl_notMem`, `PaperLib.Order.PFilter.isDeVriesEnd_iff_contact_of_forall_contact`), and the bundled spectrum type `PaperLib.Order.DeVries.DeVriesEnd`.
3. **End-space topology, compactness, Hausdorffness, boundary points, and connectedness**: the basis `PaperLib.Order.DeVries.DeVriesEnd.basicSet` generating a compact Hausdorff topology (`PaperLib.Order.DeVries.DeVriesEnd.instTopologicalSpace`, `PaperLib.Order.DeVries.DeVriesEnd.instT2Space`, `PaperLib.Order.DeVries.DeVriesEnd.instCompactSpace`), regular-openness (`PaperLib.Order.DeVries.DeVriesEnd.closure_basicSet_eq`, `PaperLib.Order.DeVries.DeVriesEnd.isRegularOpen_basicSet`), realization of contact via overlapping closures (`PaperLib.Order.DeVries.DeVriesEnd.contact_iff_nonempty_inter_closure_basicSet`), boundary ends (`PaperLib.Order.DeVries.DeVriesEnd.contact_compl_self_iff_exists_notMem`), and the connectedness characterization (`PaperLib.Order.DeVries.DeVriesEnd.connectedSpace_iff`).
4. **Algebraic and spatial De Vries duality**: the canonical dense and strongly $\ll$-dense De Vries embedding `PaperLib.Order.DeVries.DeVriesEnd.regularOpenEmbedding` into `TopologicalSpace.RegularOpen (PaperLib.Order.DeVries.DeVriesEnd wellInside)`, the complete-algebra De Vries isomorphism `PaperLib.Order.DeVries.DeVriesEnd.completeRegularOpenIso` when `[CompleteBooleanAlgebra B]`, and the spatial duality homeomorphism `PaperLib.TopologicalSpace.deVriesEndHomeomorph` for compact Hausdorff spaces.

**Main declarations**

- `PaperLib.Order.PFilter.IsRound`, `PaperLib.Order.PFilter.isRound_def`, `PaperLib.Order.PFilter.isRound_iff`, `PaperLib.Order.PFilter.isRound_top`, `PaperLib.Order.PFilter.isRound_sSup_chain`
- `PaperLib.Order.DeVries.exists_seq_wellInside`, `PaperLib.Order.DeVries.exists_isRound_isProper_mem`
- `PaperLib.Order.PFilter.roundAdjoin`, `PaperLib.Order.PFilter.mem_roundAdjoin_iff`, `PaperLib.Order.PFilter.le_roundAdjoin`, `PaperLib.Order.PFilter.right_mem_roundAdjoin`, `PaperLib.Order.PFilter.isRound_roundAdjoin`, `PaperLib.Order.PFilter.isProper_roundAdjoin_of_compl_notMem`
- `PaperLib.Order.PFilter.IsDeVriesEnd`, `PaperLib.Order.PFilter.isDeVriesEnd_def`, `PaperLib.Order.PFilter.isDeVriesEnd_iff`, `PaperLib.Order.PFilter.IsRound.exists_le_isDeVriesEnd`, `PaperLib.Order.DeVries.exists_isDeVriesEnd_mem`, `PaperLib.Order.PFilter.isDeVriesEnd_iff_wellInside_mem_or_compl_mem`, `PaperLib.Order.PFilter.isDeVriesEnd_iff_compl_mem_of_not_contact`, `PaperLib.Order.PFilter.forall_contact_iff_compl_notMem`, `PaperLib.Order.PFilter.isDeVriesEnd_iff_contact_of_forall_contact`
- `PaperLib.Order.DeVries.DeVriesEnd`, `PaperLib.Order.DeVries.DeVriesEnd.basicSet`, `PaperLib.Order.DeVries.DeVriesEnd.instTopologicalSpace`, `PaperLib.Order.DeVries.DeVriesEnd.instT2Space`, `PaperLib.Order.DeVries.DeVriesEnd.instCompactSpace`, `PaperLib.Order.DeVries.DeVriesEnd.closure_basicSet_eq`, `PaperLib.Order.DeVries.DeVriesEnd.isRegularOpen_basicSet`, `PaperLib.Order.DeVries.DeVriesEnd.contact_iff_nonempty_inter_closure_basicSet`, `PaperLib.Order.DeVries.DeVriesEnd.contact_compl_self_iff_exists_notMem`, `PaperLib.Order.DeVries.DeVriesEnd.connectedSpace_iff`
- `PaperLib.Order.DeVries.DeVriesEnd.basicRegularOpen`, `PaperLib.Order.DeVries.DeVriesEnd.regularOpenEmbedding`, `PaperLib.Order.DeVries.DeVriesEnd.regularOpenEmbedding_isDense`, `PaperLib.Order.DeVries.DeVriesEnd.exists_wellInside_regularOpenEmbedding_between`, `PaperLib.Order.DeVries.DeVriesEnd.completeRegularOpenIso`, `PaperLib.TopologicalSpace.deVriesEndHomeomorph`

**Literature-linked results**

- *theorem, close match* — Existence and prime-like characterization of De Vries ends, compact Hausdorff regularity of the end space, and dense De Vries representation into regular open subsets. (8 declarations; Bezhanishvili 2011)
- *theorem, close match* — Contact-separation and Maltese-cross characterizations of ends, realization of contact via intersecting closures in the end space, and connectedness characterization. (4 declarations; Dimov & Vakarelov 2006)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Engelking 1989, *General topology*; [Bezhanishvili 2011](https://doi.org/10.1007/s10485-011-9252-5), *De Vries Algebras and Compact Regular Frames*; [Dimov & Vakarelov 2006](https://doi.org/10.3233/fun-2006-742-303), *Contact Algebras and Region-based Theory of Space: A Proximity Approach – I*


### Filter–Closed Stone Duality, Clopen Basis Criteria, and Cofinite Remainders

`PaperLib.Order.BooleanAlgebra.FilterClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/FilterClosed.lean) · 74 public theorems · 7 definitions · 883 lines

This module extends Stone duality from clopen subsets to arbitrary closed subsets of the Stone spectrum `StoneSpectrum B` of a Boolean algebra `B`, establishes clopen-basis and clopen-preimage continuity criteria for compact Hausdorff totally disconnected spaces together with covariant closed-set direct images, and constructs the cofinite order filter and non-principal ultrafilter Stone–Čech remainder on `StoneSpectrum (Set α)` and `StoneSpectrum (Set ℕ)`.

**Main declarations**

- `Order.PFilter.coe_bot`, `Order.PFilter.principal_bot`, `Order.PFilter.coe_sup`, `Order.PFilter.mem_sup`, `Order.PFilter.coe_sup_eq`: carrier and membership characterizations for the complete lattice operations on `Order.PFilter`.
- `StoneSpectrum.closedOfPFilter`, `StoneSpectrum.pfilterOfClosed`, `StoneSpectrum.pfilterOfClosed_closedOfPFilter`, `StoneSpectrum.closedOfPFilter_pfilterOfClosed`, `StoneSpectrum.eq_biInter_pfilterOfClosed`, `StoneSpectrum.pfilterClosedsOrderIso`: order-reversing duality `Order.PFilter B ≃o (TopologicalSpace.Closeds (StoneSpectrum B))ᵒᵈ` between order filters on `B` and closed subsets of `StoneSpectrum B`.
- `StoneSpectrum.pfilterOfClosed_basicClopen`, `StoneSpectrum.closedOfPFilter_principal`, `StoneSpectrum.pfilterOfClosed_singleton`, `StoneSpectrum.closedOfPFilter_toPFilter`, `StoneSpectrum.pfilterOfClosed_bot`, `StoneSpectrum.pfilterOfClosed_top`, `StoneSpectrum.closedOfPFilter_bot`, `StoneSpectrum.closedOfPFilter_top`, `StoneSpectrum.nonempty_iff_isProper_pfilterOfClosed`, `StoneSpectrum.nonempty_closedOfPFilter_iff_isProper`, `StoneSpectrum.closedOfPFilter_sup`, `StoneSpectrum.closedOfPFilter_inf`, `StoneSpectrum.pfilterOfClosed_inf`, `StoneSpectrum.pfilterOfClosed_sup`: canonical specializations of filter–closed duality to principal filters, ultrafilter singletons, endpoints, nonemptiness, and binary joins and meets.
- `TopologicalSpace.isTopologicalBasis_isClopen_iff_totallyDisconnectedSpace`, `TopologicalSpace.continuous_iff_forall_clopens_preimage`, `TopologicalSpace.continuous_iff_forall_clopens_isOpen_preimage`, `TopologicalSpace.Closeds.mapContinuous`, `StoneSpectrum.mem_pfilterOfClosed_mapContinuous_comap`: clopen-basis and continuity criteria on compact Hausdorff spaces and closed direct-image pushforwards.
- `Order.PFilter.cofinite`, `Order.PFilter.isProper_cofinite_iff`, `Order.PFilter.not_isPrincipal_cofinite`, `StoneSpectrum.principalUltrafilter`, `StoneSpectrum.nonprincipalClosed`, `StoneSpectrum.mem_nonprincipalClosed_iff_not_isPrincipal`, `StoneSpectrum.compl_coe_nonprincipalClosed`, `StoneSpectrum.dense_compl_nonprincipalClosed`, `StoneSpectrum.nonempty_nonprincipalClosed_nat`, `StoneSpectrum.dense_compl_nonprincipalClosed_nat`: cofinite filters, non-principal ultrafilter closed remainders, and finite/infinite separation examples.

**Literature-linked results**

- *theorem, exact match* — Stone's duality between filters (dual to ideals) of a Boolean algebra and closed subsets of its Stone spectrum. (5 declarations; Stone 1936)
- *theorem, close match* — Zero-dimensional clopen-basis characterization for compact Hausdorff spaces and density of principal ultrafilters with non-empty closed remainder on infinite discrete sets. (3 declarations; Walker 1974)

**Sources**: [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; Walker 1974, *The Stone-Cech compactification*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; Johnstone 1982, *Stone Spaces*


### First-Order Language of Boolean Algebras and Tarski's Atomic Theorem

`PaperLib.Order.BooleanAlgebra.FirstOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/FirstOrder.lean) · 51 public theorems · 27 definitions · 1,181 lines

This module defines the first-order language of Boolean algebras, proves the Givant–Halmos characterization of atomic Boolean algebras, and establishes Tarski's Ehrenfeucht–Fraïssé back-and-forth theorem for atomic Boolean algebras, yielding elementary embeddings and elementary equivalence criteria in terms of atom counts. All results are proved under standard Lean axioms.

**Main definitions**

- `FirstOrder.BooleanAlgebraFunc`, `FirstOrder.Language.booleanAlgebra`: the algebraic first-order signature `(⊥, ⊤, ᶜ, ⊓, ⊔)` of Boolean algebras.
- `FirstOrder.BooleanAlgebra.CompatibleBooleanAlgebra`, `FirstOrder.BooleanAlgebra.compatibleBooleanAlgebraOfBooleanAlgebra`: compatibility between a `BooleanAlgebra` instance and a `FirstOrder.Language.booleanAlgebra.Structure` instance.
- `FirstOrder.BooleanAlgebra.botTerm`, `FirstOrder.BooleanAlgebra.topTerm`, `FirstOrder.BooleanAlgebra.complTerm`, `FirstOrder.BooleanAlgebra.infTerm`, `FirstOrder.BooleanAlgebra.supTerm`, `FirstOrder.BooleanAlgebra.leFormula`: term and order constructors in `FirstOrder.Language.booleanAlgebra`.
- `FirstOrder.BooleanAlgebra.languageHomOfBoundedLatticeHom`, `FirstOrder.BooleanAlgebra.languageEquivOfOrderIso`: first-order homomorphisms and isomorphisms induced by bounded lattice homomorphisms and order isomorphisms.
- `FirstOrder.BooleanAlgebra.termMinterms`, `FirstOrder.BooleanAlgebra.quantifierDepth`: canonical minterm DNF index sets for terms and quantifier depth of bounded formulas.
- `BooleanAlgebra.atomCount`, `BooleanAlgebra.MintermAtomEquiv`: extended-natural atom count below an element and Tarski's `k`-step truncated atom-count equivalence on tuples.
- `BooleanAlgebra.elementaryEmbeddingOfAtomCountEq`, `BooleanAlgebra.elementaryEmbeddingOfMapIsAtom`, `BooleanAlgebra.elementaryEmbeddingOfAtomCountLeIff`, `BooleanAlgebra.atomSetHom`, `BooleanAlgebra.atomSetElementaryEmbedding`: elementary embeddings constructed from atom-count preservation and the canonical embedding into the power set of atoms.

**Main results**

- `FirstOrder.BooleanAlgebra.card_booleanAlgebra`: the symbol set of `FirstOrder.Language.booleanAlgebra` has cardinality `5`.
- `FirstOrder.BooleanAlgebra.realize_term_eq_sup_minterm`, `FirstOrder.BooleanAlgebra.exists_finset_realize_eq_sup_minterm`: universal disjunctive normal form for Boolean algebra terms over minterms.
- `BooleanAlgebra.isAtomic_tfae`, `BooleanAlgebra.isLUB_atoms_le`, `BooleanAlgebra.isLUB_atoms_top`, `BooleanAlgebra.le_iff_forall_isAtom_le`, `BooleanAlgebra.eq_iff_forall_isAtom_le`: Givant–Halmos characterizations of atomic Boolean algebras via least upper bounds of atoms.
- `BooleanAlgebra.exists_le_atomCount_eq`, `BooleanAlgebra.exists_split_of_atomCount_add`, `BooleanAlgebra.atomCount_map_eq_of_map_isAtom`: extended-natural atom splitting and preservation under atom-preserving bounded lattice homomorphisms.
- `BooleanAlgebra.exists_snoc_mintermAtomEquiv`, `BooleanAlgebra.realize_boundedFormula_iff_of_mintermAtomEquiv`: Tarski's back-and-forth extension lemma and invariance of bounded formulas of quantifier depth at most `k`.
- `BooleanAlgebra.elementarilyEquivalent_of_atomCount_top_eq`: Tarski's elementary equivalence criterion for atomic Boolean algebras in terms of `BooleanAlgebra.atomCount ⊤`.

**Literature-linked results**

- *theorem, exact match* — Givant–Halmos equivalent characterizations of atomic Boolean algebras and Tarski's back-and-forth theorem establishing elementary embeddings and elementary equivalence of atomic Boolean algebras from atom-count agreement. (5 declarations; Givant & Halmos 2009)

**Sources**: [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; Hodges 1997, *A Shorter Model Theory*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Free Boolean Algebras, Cantor Cubes, and Cantor–Huntington Atomless Categoricity

`PaperLib.Order.BooleanAlgebra.FreeAtomless` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/FreeAtomless.lean) · 85 public theorems · 24 definitions · 1,021 lines

This module constructs free Boolean algebras modulo truth-table equivalence, establishes their universal property and Cantor-cube clopen realization `κ → Bool`, and proves Sikorski–Huntington one-step finite extension and Cantor–Huntington countable atomless categoricity (`A ≃o B`). For the exact bridge relating order-theoretic atomlessness `BooleanAlgebra.IsAtomless` on a measure algebra to intrinsic measure-theoretic atomlessness `MeasureTheory.IsAtomless`, see `MeasureTheory.isAtomless_iff_isSemifinite_and_measureAlgebra` in `PaperLib.MeasureTheory.Measure.MeasureAlgebra`.

**Main declarations**

- `FreeBooleanAlgebra.Term`, `FreeBooleanAlgebra.termSetoid`, `FreeBooleanAlgebra`, `FreeBooleanAlgebra.of`, `BooleanAlgebra.IsAtomless`: propositional Boolean terms, truth-table congruence, the free Boolean algebra quotient, its generator map, and atomless Boolean algebras.
- `FreeBooleanAlgebra.lift`, `FreeBooleanAlgebra.hom_ext`, `FreeBooleanAlgebra.map`: universal mapping equivalence `(κ → B) ≃ BoundedLatticeHom (FreeBooleanAlgebra κ) B` and functoriality.
- `FreeBooleanAlgebra.truthSetHom`, `FreeBooleanAlgebra.clopensOrderIso`, `FreeBooleanAlgebra.isIndepFamily_of`, `FreeBooleanAlgebra.setOrderIso`, `FreeBooleanAlgebra.natCard_eq`, `FreeBooleanAlgebra.instIsAtomless`: Cantor-cube clopen isomorphism, generator independence, `2 ^ (2 ^ |κ|)` finite size, and infinite atomlessness.
- `BooleanAlgebra.isAtomless_iff_isEmpty_atom`, `BooleanAlgebra.isAtomless_iff_exists_disjoint_sup`, `BooleanAlgebra.exists_adjoin_orderIso_extension`, `BooleanAlgebra.cantorHuntingtonOrderIso`, `BooleanAlgebra.orderIsoFreeNat`: atomless characterizations, Sikorski–Huntington one-step finite extension, and Cantor–Huntington countable categoricity.

**Literature-linked results**

- *theorem, exact match* — Cantor–Huntington theorem: any two nontrivial countable atomless Boolean algebras are isomorphic via finite back-and-forth subalgebra extensions. (2 declarations; Huntington 1904)
- *theorem, exact match* — Boolean independence of free generators, 2^(2^|κ|) cardinality of finite-generator free Boolean algebras, and atomlessness of infinite free Boolean algebras. (3 declarations; Givant & Halmos 2009)

**Sources**: [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Huntington 1904](https://doi.org/10.1090/s0002-9947-1904-1500675-4), *Sets of Independent Postulates for the Algebra of Logic*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*


### Free Products and Finite Free Powers of Boolean Algebras

`PaperLib.Order.BooleanAlgebra.FreeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/FreeProduct.lean) · 76 public theorems · 31 definitions · 1,300 lines

This module formalizes binary free products and finite iterated free powers of Boolean algebras via Stone duality, providing the algebraic and topological foundation for cardinal invariants of free products.

**Main declarations**

- `BooleanAlgebra.FreeProduct`, `BooleanAlgebra.FreeProduct.clopensOrderIso`, `BooleanAlgebra.FreeProduct.inlHom`, `BooleanAlgebra.FreeProduct.inrHom`, `BooleanAlgebra.FreeProduct.rect`, `BooleanAlgebra.FreeProduct.lift`, `BooleanAlgebra.FreeProduct.hom_ext`, `BooleanAlgebra.FreeProduct.comm`, `BooleanAlgebra.FreeProduct.orderIso`
- `BooleanAlgebra.FreeProduct.exists_fin_rect_eq`, `BooleanAlgebra.FreeProduct.exists_fin_disjoint_left_rect_eq`, `BooleanAlgebra.FreeProduct.exists_fin_disjoint_right_rect_eq`, `BooleanAlgebra.FreeProduct.exists_rect_le_of_ne_bot`
- `BooleanAlgebra.FreeProduct.restrictRectOrderIso`, `BooleanAlgebra.FreeProduct.restrictLeftOrderIso`, `BooleanAlgebra.FreeProduct.restrictRightOrderIso`
- `BooleanAlgebra.IsFreeProduct`, `BooleanAlgebra.IsFreeProduct.orderIsoFreeProduct`, `BooleanAlgebra.FreeProduct.binaryCofan`, `BooleanAlgebra.FreeProduct.isColimitBinaryCofan`
- `BooleanAlgebra.FreeProduct.infinite_of_left`, `BooleanAlgebra.FreeProduct.infinite_of_right`, `BooleanAlgebra.FreeProduct.isAtomless_of_left`, `BooleanAlgebra.FreeProduct.isAtomless_of_right`, `BooleanAlgebra.FreeProduct.mk_le`, `BooleanAlgebra.FreeProduct.mk_le_same`
- `BooleanAlgebra.FreePower`, `BooleanAlgebra.FreePower.rectPi`, `BooleanAlgebra.FreePower.zeroOrderIso`, `BooleanAlgebra.FreePower.oneOrderIso`, `BooleanAlgebra.FreePower.succOrderIso`, `BooleanAlgebra.FreePower.orderIso`, `BooleanAlgebra.FreePower.exists_fin_rectPi_eq`, `BooleanAlgebra.FreePower.isAtomless`

**Literature-linked results**

- *theorem, exact match* — Injectivity of canonical coproduct embeddings, disjoint rectangle normal forms, internal algebraic characterization of Boolean free products, and preservation of atomlessness. (7 declarations; Koppelberg 1989)

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Generalized Boolean Algebras: Relative Complements, Proper Homomorphisms, and Ultrafilters

`PaperLib.Order.BooleanAlgebra.GeneralizedBoolean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/GeneralizedBoolean/Basic.lean) · 90 public theorems · 20 definitions · 986 lines

This module develops the order-algebraic foundations of generalized Boolean algebras (relatively complemented distributive lattices with bottom element, not necessarily possessing a top element):

1. **Relative complement identities**: Identifies `e \ f` with the complement of `e ⊓ f` inside the unital principal-interval Boolean algebra `Set.Iic e` (`Set.Iic.instBooleanAlgebra`), characterizes `e \ f` as the greatest element below `e` disjoint from `f`, and establishes the relative complement calculus (`(e \ f) \ g = e \ (f ⊔ g) = (e \ f) ⊓ (e \ g)`, `(e ⊔ f) \ i = (e \ i) ⊔ (f \ i)`, `e \ (i ⊔ (j \ i)) = (e \ i) ⊓ (e \ j)`, `e = (e ⊓ f) ⊔ (e \ f)`, `e ⊔ (f \ e) = e ⊔ f`).
2. **Homomorphisms, proper homomorphisms, and isomorphisms**: Defines `PaperLib.GeneralizedBooleanAlgHom` (extending `LatticeHom` and `BotHom`, automatically preserving `\` via `PaperLib.GeneralizedBooleanAlgHom.map_sdiff`), the properness predicate `PaperLib.GeneralizedBooleanAlgHom.IsProper` (equivalently `rangeIdeal f = Set.univ`), bundled `PaperLib.ProperGeneralizedBooleanAlgHom`, and bundled isomorphisms `PaperLib.GeneralizedBooleanAlgEquiv` extending `OrderIso`, together with positive and negative witnesses on `Bool`.
3. **Maximal proper filters, prime filters/ideals, and ultrafilter separation**: Defines `PaperLib.Order.PFilter.IsMaximalProper` on general preorders via `Maximal _root_.Order.PFilter.IsProper`, bridges Mathlib's `Order.IsPFilter` and `Order.PFilter.IsPrime` to down-directed upper sets and disjunctive proper filters, proves the distributive-lattice Prime Ideal Separation Theorem via Zorn's lemma, and establishes all six parts of the generalized Boolean algebra ultrafilter and prime-ideal theory together with the bundled ultrafilter type `PaperLib.GenBoolUltrafilter` and its contravariant pullback `PaperLib.GenBoolUltrafilter.comap` along proper homomorphisms.

**Main definitions**

- `PaperLib.GeneralizedBooleanAlgHom`, `PaperLib.GeneralizedBooleanAlgHom.IsProper`, `PaperLib.GeneralizedBooleanAlgHom.rangeIdeal`, `PaperLib.ProperGeneralizedBooleanAlgHom`, `PaperLib.GeneralizedBooleanAlgEquiv`: homomorphisms, proper homomorphisms, and isomorphisms of generalized Boolean algebras.
- `PaperLib.Order.PFilter.IsMaximalProper`, `PaperLib.GenBoolUltrafilter`, `PaperLib.GenBoolUltrafilter.comap`: maximal proper filters, bundled ultrafilters on generalized Boolean algebras, and pullback along proper homomorphisms.

**Main results**

- `PaperLib.GeneralizedBooleanAlgebra.sdiff_eq_Iic_compl_inf`, `PaperLib.GeneralizedBooleanAlgebra.le_sdiff_iff_le_and_inf_eq_bot`, `PaperLib.GeneralizedBooleanAlgebra.isGreatest_sdiff`, `PaperLib.GeneralizedBooleanAlgebra.sdiff_sdiff_eq_sdiff_sup`, `PaperLib.GeneralizedBooleanAlgebra.sdiff_sup_eq_sdiff_inf_sdiff`, `PaperLib.GeneralizedBooleanAlgebra.sdiff_sdiff_eq_sdiff_inf_sdiff`, `PaperLib.GeneralizedBooleanAlgebra.sup_sdiff_distrib_right`, `PaperLib.GeneralizedBooleanAlgebra.sdiff_sup_sdiff_cancel_right`, `PaperLib.GeneralizedBooleanAlgebra.eq_inf_sup_sdiff`, `PaperLib.GeneralizedBooleanAlgebra.sup_sdiff_eq_sup`: relative complement identities.
- `PaperLib.GeneralizedBooleanAlgHom.map_sdiff`, `PaperLib.GeneralizedBooleanAlgHom.isProper_iff_rangeIdeal_eq_univ`: automatic relative complement preservation and image-ideal characterization of properness.
- `PaperLib.Order.isPFilter_iff_nonempty_directedOn_isUpperSet`, `PaperLib.Order.PFilter.isPrime_iff_isProper_and_sup`, `PaperLib.Order.Ideal.exists_maximal_disjoint_filter`, `PaperLib.Order.Ideal.isPrime_of_maximal_disjoint_filter`, `PaperLib.Order.PFilter.exists_isMaximalProper_le_and_disjoint_ideal`, `PaperLib.Order.PFilter.exists_isMaximalProper_mem_of_ne_bot`, `PaperLib.Order.PFilter.isMaximalProper_iff_isPrime`, `PaperLib.Order.PFilter.isMaximalProper_iff_inf_mem_or_sdiff_mem`, `PaperLib.Order.PFilter.tfae_isMaximalProper`, `PaperLib.Order.Ideal.isMaximal_iff_isPrime_of_generalizedBooleanAlgebra`, `PaperLib.Order.PFilter.exists_isPrime_coe_eq_iff_exists_isPrime_ideal_coe_eq_compl`: maximal proper filters, prime ideals, and separation theorems.
- `PaperLib.GenBoolUltrafilter.exists_mem_of_ne_bot`, `PaperLib.GenBoolUltrafilter.exists_le_and_disjoint_ideal`, `PaperLib.GenBoolUltrafilter.exists_mem_and_notMem_of_not_le`, `PaperLib.GenBoolUltrafilter.exists_mem_and_notMem_of_ne`: ultrafilter existence and separation.

**Literature-linked results**

- *theorem, close match* — Homomorphisms, ultrafilters (maximal proper filters), and ultrafilter separation for generalized Boolean algebras. (6 declarations; Stone 1936)
- *theorem, broader than source* — Representation and prime/maximal ideal separation in generalized Boolean rings and algebras. (2 declarations; McCoy & Montgomery 1937)

**Sources**: [Stone 1935](https://doi.org/10.2307/2371008), *Postulates for Boolean Algebras and Generalized Boolean Algebras*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [McCoy & Montgomery 1937](https://doi.org/10.1215/s0012-7094-37-00335-1), *A representation of generalized Boolean rings*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Stone–Doctor Duality for Generalized Boolean Algebras and Boolean Spaces

`PaperLib.Order.BooleanAlgebra.GeneralizedBoolean.StoneDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/GeneralizedBoolean/StoneDuality.lean) · 79 public theorems · 24 definitions · 985 lines

This module develops locally compact zero-dimensional Hausdorff spaces (Boolean spaces), proper continuous maps, the Stone spectrum `PaperLib.GenBoolUltrafilter B` of a generalized Boolean algebra, and the contravariant categorical equivalence (Stone–Doctor duality) between generalized Boolean algebras with proper homomorphisms and Boolean spaces with proper continuous maps:

1. **Boolean spaces and proper continuous maps**: Defines `PaperLib.IsBooleanSpace X` (Hausdorff spaces admitting a basis of compact-open sets), proves local compactness and the compact-preimage characterization of Mathlib's `IsProperMap` into a Boolean space, provides nontrivial positive and negative witnesses on `Bool` and `ℝ`, and bundles `PaperLib.ProperContinuousMap X Y`.
2. **Stone space `PaperLib.GenBoolUltrafilter B`**: Equips `PaperLib.GenBoolUltrafilter B` with the topology generated by the basic open sets `basicOpen a = {U | a ∈ U}`, proves that `Set.range basicOpen` is a basis of compact-open sets making `PaperLib.GenBoolUltrafilter B` a Boolean space, characterizes all compact-open subsets of `PaperLib.GenBoolUltrafilter B` as the sets `basicOpen a`, and constructs the generalized Boolean algebra isomorphism `PaperLib.GenBoolUltrafilter.stoneAlgEquiv`.
3. **Neighborhood ultrafilters and spatial Stone duality**: Associates to each point `x` of a Boolean space `X` its compact-open neighborhood ultrafilter `PaperLib.TopologicalSpace.CompactOpens.nhdsFilter x`, proves that `nhdsFilter` is a continuous open bijection, and bundles the spatial homeomorphism `PaperLib.TopologicalSpace.CompactOpens.stoneHomeomorph`.
4. **Contravariant functoriality and categorical equivalence**: Constructs the contravariant pullbacks `PaperLib.GenBoolUltrafilter.comapProperContinuousMap` and `PaperLib.TopologicalSpace.CompactOpens.comap`, bundles the categories `PaperLib.GenBoolAlgCat` and `PaperLib.BoolSpaceCat` with their contravariant Stone duality functors `PaperLib.genBoolAlgToBoolSpace` and `PaperLib.boolSpaceToGenBoolAlg`, constructs the unit and counit natural isomorphisms `PaperLib.stoneDualityUnitIso` and `PaperLib.stoneDualityCounitIso`, and proves the categorical duality equivalence `PaperLib.stoneDualityEquivalence : GenBoolAlgCat.{u}ᵒᵖ ≌ BoolSpaceCat.{u}`.

**Main definitions**

- `PaperLib.IsBooleanSpace`, `PaperLib.ProperContinuousMap`, `PaperLib.ProperContinuousMap.ofCompactPreimage`: Boolean spaces and proper continuous maps.
- `PaperLib.GenBoolUltrafilter.basicOpen`, `PaperLib.GenBoolUltrafilter.instTopologicalSpace`, `PaperLib.GenBoolUltrafilter.basicCompactOpen`, `PaperLib.GenBoolUltrafilter.stoneAlgEquiv`: Stone space topology and algebraic representation.
- `PaperLib.TopologicalSpace.CompactOpens.nhdsPFilter`, `PaperLib.TopologicalSpace.CompactOpens.nhdsFilter`, `PaperLib.TopologicalSpace.CompactOpens.stoneHomeomorph`: neighborhood ultrafilters and spatial duality.
- `PaperLib.GenBoolUltrafilter.comapProperContinuousMap`, `PaperLib.TopologicalSpace.CompactOpens.comap`, `PaperLib.GenBoolAlgCat`, `PaperLib.BoolSpaceCat`, `PaperLib.genBoolAlgToBoolSpace`, `PaperLib.boolSpaceToGenBoolAlg`, `PaperLib.stoneDualityUnitIso`, `PaperLib.stoneDualityCounitIso`, `PaperLib.stoneDualityEquivalence`: contravariant functoriality and categorical Stone–Doctor duality.

**Main results**

- `PaperLib.isBooleanSpace_iff`, `PaperLib.IsBooleanSpace.exists_isCompact_isOpen_subset`, `PaperLib.IsBooleanSpace.exists_compactOpens_subset`, `PaperLib.IsBooleanSpace.toLocallyCompactSpace`, `PaperLib.IsBooleanSpace.ofDiscrete`, `PaperLib.IsBooleanSpace.isProperMap_iff_isCompact_preimage`: characterization and properties of Boolean spaces and proper maps.
- `PaperLib.GenBoolUltrafilter.isTopologicalBasis_range_basicOpen`, `PaperLib.GenBoolUltrafilter.isOpen_basicOpen`, `PaperLib.GenBoolUltrafilter.instT2Space`, `PaperLib.GenBoolUltrafilter.isCompact_basicOpen`, `PaperLib.GenBoolUltrafilter.exists_basicOpen_eq_of_isCompact_isOpen`, `PaperLib.GenBoolUltrafilter.instIsBooleanSpace`: compact-open basis and Boolean-space structure of `PaperLib.GenBoolUltrafilter B`.
- `PaperLib.TopologicalSpace.CompactOpens.nonempty_sInter_ultrafilter`, `PaperLib.TopologicalSpace.CompactOpens.nhdsFilter_bijective`, `PaperLib.TopologicalSpace.CompactOpens.continuous_nhdsFilter`, `PaperLib.TopologicalSpace.CompactOpens.isOpenMap_nhdsFilter`: spatial duality properties.

**Literature-linked results**

- *theorem, exact match* — Stone's topological representation of generalized Boolean algebras as compact-open subsets of locally compact zero-dimensional Hausdorff (Boolean) spaces. (8 declarations; Stone 1937)
- *theorem, exact match* — Stone–Doctor categorical duality between generalized Boolean algebras with proper homomorphisms and locally compact Boolean spaces with proper continuous maps. (6 declarations; Doctor 1964)

**Sources**: [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Doctor 1964](https://doi.org/10.4153/cmb-1964-022-6), *The Categories of Boolean Lattices, Boolean Rings and Boolean Spaces*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Generalized Boolean Subalgebras, Finite Disjoint Refinements, and Ideal Quotients

`PaperLib.Order.BooleanAlgebra.GeneralizedBoolean.SubalgebraQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/GeneralizedBoolean/SubalgebraQuotient.lean) · 108 public theorems · 20 definitions · 1,136 lines

Subalgebra, finite disjoint refinement, and ideal-quotient theory for generalized Boolean algebras:

1. **Subalgebras (`PaperLib.GeneralizedBooleanSubalgebra B`)**: `SetLike`, induced `GeneralizedBooleanAlgebra`, injective `subtype`, `rangeGenBoolSubalgebra`, `codRestrict`, `CompleteLattice`, `closure` with `closure_induction`, `principalIic`, and `Bool × Bool` witnesses.
2. **Finite pairwise-disjoint refinement (`PaperLib.GeneralizedBooleanAlgebra.exists_finset_disjoint_refinement`)**: refines any `F : Finset B` inside `closure (F : Set B)` without decidability hypotheses on `B`.
3. **Ideal quotients (`PaperLib.Order.Ideal.GenBoolQuotient`)**: `∆`-subadditivity, join-perturbation criterion, constructive quotients, `liftGenBoolQuotient`, `mapGenBoolQuotient`, `kerIdeal`, First Isomorphism Theorem (`PaperLib.GeneralizedBooleanAlgHom.quotientKerEquivOfSurjective`), and ideal correspondence (`PaperLib.Order.Ideal.genBoolQuotientIdealOrderIso`).
4. **Unital bridge to Heyting filter quotients (`PaperLib.Order.Heyting.Subdirect`)**: Contrast with `HeytingHom.quotientKerEquivOfSurjective`, which quotients a `HeytingAlgebra` by the order filter `f.ker = {a | f a = ⊤}` via implication congruence `a ⇨ b ∈ F ∧ b ⇨ a ∈ F`. On a general `GeneralizedBooleanAlgebra`, neither `⊤` nor `⇨` exists, and a `PaperLib.GeneralizedBooleanAlgHom` need not preserve `⊤` even when both algebras have `⊤`. When `[BooleanAlgebra A]` and `[BooleanAlgebra B]` are present (via `GeneralizedBooleanAlgebra.toBooleanAlgebra` whenever `[OrderTop]`) and `f : PaperLib.GeneralizedBooleanAlgHom A B` is surjective, `f` preserves `⊤` and `⇨`, inducing `f.toHeytingHomOfSurjective hf : HeytingHom A B` and a canonical order isomorphism `GenBoolQuotient f.kerIdeal ≃o (f.toHeytingHomOfSurjective hf).ker.HeytingQuotient` commuting with `HeytingHom.quotientKerEquivOfSurjective`.

**Main definitions**

- `PaperLib.GeneralizedBooleanSubalgebra`, `PaperLib.GeneralizedBooleanSubalgebra.subtype`, `PaperLib.GeneralizedBooleanSubalgebra.closure`, `PaperLib.GeneralizedBooleanSubalgebra.principalIic`: subalgebras, generated subalgebras, and principal lower intervals.
- `PaperLib.GeneralizedBooleanAlgHom.rangeGenBoolSubalgebra`, `PaperLib.GeneralizedBooleanAlgHom.codRestrict`, `PaperLib.GeneralizedBooleanAlgHom.rangeRestrict`, `PaperLib.GeneralizedBooleanAlgHom.kerIdeal`: homomorphism ranges, corestrictions, and kernel ideals.
- `PaperLib.Order.Ideal.genBoolSymmDiffSetoid`, `PaperLib.Order.Ideal.GenBoolQuotient`, `PaperLib.Order.Ideal.mkGenBoolQuotient`, `PaperLib.Order.Ideal.liftGenBoolQuotient`, `PaperLib.Order.Ideal.mapGenBoolQuotient`, `PaperLib.GeneralizedBooleanAlgHom.quotientKerEquivRange`, `PaperLib.GeneralizedBooleanAlgHom.quotientKerEquivOfSurjective`, `PaperLib.Order.Ideal.comapGenBoolHom`, `PaperLib.Order.Ideal.genBoolQuotientIdealOrderIso`, `PaperLib.GeneralizedBooleanAlgHom.toHeytingHomOfSurjective`, `PaperLib.GeneralizedBooleanAlgHom.kerIdealGenBoolQuotientOrderIsoHeytingKerQuotient`: ideal quotients, descent, isomorphism theorems, ideal correspondence, and Heyting bridge.

**Main results**

- `PaperLib.GeneralizedBooleanSubalgebra.closure_induction`, `PaperLib.GeneralizedBooleanAlgHom.map_symmDiff`, `PaperLib.GeneralizedBooleanAlgEquiv.map_symmDiff`: structural induction and symmetric difference preservation.
- `PaperLib.GeneralizedBooleanAlgebra.exists_finset_disjoint_refinement`, `PaperLib.GeneralizedBooleanAlgebra.eq_sup_filter_of_refinement`, `PaperLib.GeneralizedBooleanAlgebra.subset_ideal_of_refinement`, `PaperLib.GeneralizedBooleanAlgebra.sup_symmDiff_sup_le`, `PaperLib.GeneralizedBooleanAlgebra.sdiff_symmDiff_sdiff_le`: finite disjoint refinements and symmetric-difference subadditivity.
- `PaperLib.Order.Ideal.symmDiff_mem_iff_exists_sup_eq`, `PaperLib.GeneralizedBooleanAlgHom.injective_iff_kerIdeal_eq_bot`, `PaperLib.Order.Ideal.nontrivial_genBoolQuotient_iff_isProper`, `PaperLib.GeneralizedBooleanAlgHom.toHeytingHomOfSurjective_surjective`, `PaperLib.GeneralizedBooleanAlgHom.quotientKerEquivOfSurjective_eq_heyting`: quotient characterizations and unital Heyting factorization.

**Literature-linked results**

- *theorem, close match* — Subalgebras, finite pairwise-disjoint refinements, ideal quotients by symmetric difference, First Isomorphism Theorem, and ideal correspondence for generalized Boolean algebras. (8 declarations; Stone 1936)

**Sources**: [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Inclusion-Ordered Stacks and Choquet–Thron Boolean Grills

`PaperLib.Order.BooleanAlgebra.Grill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Grill.lean) · 96 public theorems · 9 definitions · 900 lines

This module develops inclusion-ordered upward-closed subsets (`Order.Stack`) on preorders and partial orders, contrasting them with reverse-inclusion upper sets (`UpperSet`), together with Choquet–Thron proper grills (`BooleanAlgebra.IsGrill`, `BooleanAlgebra.Grill`) on Boolean algebras, their complement anti-isomorphism with proper order ideals, Vakarelov's Grill Lemma, Thron's ultrafilter-union characterization, the characterization of grills as the non-bottom meet-prime elements of `Order.Stack B`, and a concrete non-filter grill witness on `Bool × Bool`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.Stack`, `Order.Stack.instCompleteLattice`, `Order.Stack.instCompletelyDistribLattice`, `Order.Stack.orderIsoUpperSetDual`: inclusion-ordered stacks on a preorder `P`, their completely distributive lattice structure under `⊆`, and `Order.Stack P ≃o (UpperSet P)ᵒᵈ`.
- `Order.Stack.principal`, `Order.Stack.ofSet`: principal and subset-generated stacks.
- `BooleanAlgebra.IsGrill`, `BooleanAlgebra.Grill`, `BooleanAlgebra.Grill.toStack`: Choquet–Thron proper grills on a Boolean algebra `B`, bundled poset `BooleanAlgebra.Grill B`, and forgetful embedding into `Order.Stack B`.
- `BooleanAlgebra.IsGrill.complIdeal`, `BooleanAlgebra.Grill.orderIsoProperIdealDual`: complement proper order ideal and Thron's anti-isomorphism `Grill B ≃o {I : Order.Ideal B // I.IsProper}ᵒᵈ`.

**Main results**

- `Order.Stack.top_mem_of_ne_bot`, `Order.Stack.infPrime_bot`, `Order.Stack.isAtom_principal_top`, `Order.Stack.isAtom_iff`: top-element membership, meet-primality of `⊥`, and unique-atom characterization `{⊤}` on a partial order with top.
- `BooleanAlgebra.IsGrill.of_isUltrafilter`, `BooleanAlgebra.isGrill_iff_exists_proper_ideal`: inclusion of ultrafilters and complement characterization via proper ideals.
- `BooleanAlgebra.IsGrill.exists_ultrafilter_subset`, `BooleanAlgebra.IsGrill.exists_ultrafilter_mem`, `BooleanAlgebra.IsGrill.eq_biUnion_ultrafilters`, `BooleanAlgebra.isGrill_iUnion`, `BooleanAlgebra.isGrill_sUnion`, `BooleanAlgebra.isGrill_iUnion_of_isUltrafilter`, `BooleanAlgebra.isGrill_sUnion_of_isUltrafilter`: Vakarelov's Grill Lemma and Thron's ultrafilter-union theorem.
- `Order.Stack.infPrime_iff_eq_bot_or_isGrill`, `BooleanAlgebra.isGrill_iff_infPrime_and_ne_bot`: meet-prime characterization of grills in `Order.Stack B`.
- `BooleanAlgebra.not_isGrill_empty`, `BooleanAlgebra.not_isGrill_univ`, `BooleanAlgebra.isGrill_bool_prod_union_ici`, `BooleanAlgebra.inf_notMem_bool_prod_union_ici`, `BooleanAlgebra.not_isPFilter_bool_prod_union_ici`: boundary sharpness and non-filter grill witness on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Thron's fundamental theorems on grills: ultrafilter containment (Grill Lemma), characterization of proper grills as nonempty unions of ultrafilters, and identification with non-bottom meet-prime stacks. (6 declarations; Thron 1973)

**Sources**: [Thron 1973](https://doi.org/10.1007/bf01431527), *Proximity structures and grills*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Homogeneous Boolean Algebras

`PaperLib.Order.BooleanAlgebra.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Homogeneous.lean) · 22 public theorems · 7 definitions · 516 lines

This module defines homogeneous Boolean algebras—Boolean algebras in which every nonzero principal lower interval `[⊥, a]` (`Set.Iic a`, `a ≠ ⊥`) is order-isomorphic to the ambient algebra—and establishes their basic structural properties, closure under binary free products and finite free powers, and homogeneity of the quotient Boolean algebra $\mathcal{P}(\omega)/\mathrm{fin}$.

**Main declarations**

- `BooleanAlgebra.IsHomogeneous`, `BooleanAlgebra.isHomogeneous_def`, `BooleanAlgebra.isHomogeneous_iff`, `OrderIso.isHomogeneous_iff`, `BooleanAlgebra.IsHomogeneous.orderIsoIic`: the homogeneity typeclass, order-isomorphism invariance, and chosen interval isomorphism `Set.Iic a ≃o B`.
- `BooleanAlgebra.isHomogeneous_of_subsingleton`, `BooleanAlgebra.isHomogeneous_bool`, `BooleanAlgebra.not_isHomogeneous_prod_bool`, `BooleanAlgebra.IsHomogeneous.isAtomless`, `BooleanAlgebra.IsHomogeneous.instIsAtomless`, `BooleanAlgebra.IsHomogeneous.orderIsoBool_of_nontrivial_finite`: trivial and finite separation witnesses, atomlessness of infinite homogeneous Boolean algebras, and characterization of nontrivial finite homogeneous Boolean algebras as `Bool`.
- `BooleanAlgebra.piIicOrderIso`: finite Peirce direct-product splitting `Set.Iic (Finset.univ.sup d) ≃o ∀ i : ι, Set.Iic (d i)` for a pairwise disjoint family `d`.
- `BooleanAlgebra.FreeProduct.isHomogeneous`, `BooleanAlgebra.FreeProduct.instIsHomogeneous`, `BooleanAlgebra.FreePower.isHomogeneous`, `BooleanAlgebra.FreePower.instIsHomogeneous`: closure of homogeneity under binary free products and finite free powers.
- `BooleanAlgebra.finiteIdeal_nat_isProper`, `BooleanAlgebra.nontrivial_pomegaFin`, `BooleanAlgebra.isAtomless_pomegaFin`, `BooleanAlgebra.infinite_pomegaFin`, `BooleanAlgebra.isHomogeneous_pomegaFin`, `BooleanAlgebra.exists_infinite_isHomogeneous`, `BooleanAlgebra.exists_nontrivial_finite_not_isHomogeneous`: nontriviality, atomlessness, infiniteness, and homogeneity of $\mathcal{P}(\omega)/\mathrm{fin}$, together with positive and negative domain witnesses.

**Literature-linked results**

- *theorem, exact match* — Atomlessness of infinite homogeneous Boolean algebras, characterization of nontrivial finite homogeneous algebras as 2, closure of homogeneity under free products and free powers, and homogeneity of P(ω)/fin. (5 declarations; Koppelberg 1989)

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Implication Algebras and Principal-Filter Boolean Algebras

`PaperLib.Order.BooleanAlgebra.ImplicationAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ImplicationAlgebra.lean) · 109 public theorems · 11 definitions · 835 lines

This module develops J. C. Abbott's equational theory of implication algebras (also called Boolean implication algebras), their constant-free partial order and join-semilattice calculus, principal-filter Boolean algebras, the `Nonempty`-guarded greatest constant, and the bridge from `BooleanAlgebra`.

**Main declarations**

- `ImplicationAlgebra`, `ImplicationAlgebra.ext`: Equational typeclass and extensionality.
- Constant-free calculus: `ImplicationAlgebra.imp_imp_self_left`, `ImplicationAlgebra.imp_self_eq_imp_imp`, `ImplicationAlgebra.imp_self_eq`, `ImplicationAlgebra.imp_self_imp`, `ImplicationAlgebra.imp_imp_self_right`, `ImplicationAlgebra.imp_eq_imp_imp_of_imp_eq_self`.
- Induced order and join: `ImplicationAlgebra.impLe`, `ImplicationAlgebra.impSup`, `ImplicationAlgebra.toPartialOrder`, `ImplicationAlgebra.toSemilatticeSup`.
- Relative complement, relative meet, currying/residuation, De Morgan, and distributivity: `ImplicationAlgebra.impCompl`, `ImplicationAlgebra.impInf`, `ImplicationAlgebra.imp_impInf_eq_imp_imp`, `ImplicationAlgebra.impInf_impLe_iff`, `ImplicationAlgebra.impCompl_impSup`, `ImplicationAlgebra.impCompl_impInf`, `ImplicationAlgebra.impInf_impSup_left`, `ImplicationAlgebra.impSup_impInf_left`, `ImplicationAlgebra.le_impSup_impInf`, `ImplicationAlgebra.imp_eq_impSup_impCompl`.
- Principal-filter Boolean algebra: `ImplicationAlgebra.iciBooleanAlgebra` with `@[simp]` coercion and order lemmas.
- `Nonempty`-guarded greatest element: `ImplicationAlgebra.topElem`, `ImplicationAlgebra.imp_self`, `ImplicationAlgebra.imp_topElem`, `ImplicationAlgebra.topElem_imp`, `ImplicationAlgebra.existsUnique_topElem`, `ImplicationAlgebra.toOrderTop`, `ImplicationAlgebra.imp_eq_imp_imp_of_imp_eq_topElem`.
- Bridge from Boolean algebras: `BooleanAlgebra.toImplicationAlgebra` and evaluation lemmas.
- Empty instance and nontrivial separation witnesses: `Empty.instImplicationAlgebra`, `Empty.not_exists_implicationAlgebra_topElem`, `ImplicationAlgebra.exists_nontrivial_implicationAlgebra`, `ImplicationAlgebra.exists_nontrivial_not_contraction_binop`.

**Literature-linked results**

- *theorem, exact match* — Equational calculus of implication algebras: constancy of x · x on nonempty carriers, join-semilattice laws for (x · y) · y, and Boolean algebra laws on every principal filter ↑z. (6 declarations; Abbott 1967)
- *theorem, close match* — Equational identities and universal-algebraic structure of Abbott implication algebras. (3 declarations; Mitschke 1971)

**Sources**: [Abbott 1967](https://openalex.org/W3027962536), *Semi-boolean algebra*; [Mitschke 1971](https://doi.org/10.1007/bf02944976), *Implication algebras are 3-permutable and 3-distributive*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Independent Families in Boolean Algebras and Stone Cantor-Cube Quotients

`PaperLib.Order.BooleanAlgebra.IndependentFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/IndependentFamily.lean) · 18 public theorems · 1 definitions · 618 lines

This module develops infinite meet-join distributivity over existing least upper bounds, power-set embeddings induced by pairwise disjoint families, finite–cofinite Boolean subalgebras, Stone-space Cantor-cube quotients induced by Boolean-independent families, and unconditional existence and sharpness theorems for independent families in complete and $\sigma$-complete Boolean algebras under standard Lean axioms.

**Main declarations**

- `BooleanAlgebra.isLUB_inf_left`, `BooleanAlgebra.isLUB_inf_right`: binary meet distributes over any existing least upper bound in an arbitrary Boolean algebra.
- `BooleanAlgebra.isIndepFamily_of_boundedLatticeHom_injective`, `BooleanAlgebra.isIndepFamily_of_isIndependentFamily`: preservation of Boolean independence along injective bounded lattice homomorphisms and bridge from Hausdorff set-theoretic independent families `Set.IsIndependentFamily`.
- `BooleanAlgebra.exists_pairwise_disjoint_ne_bot_nat`, `BooleanAlgebra.exists_boundedLatticeHom_injective_set_of_isLUB`: countable cellular splitting in infinite Boolean algebras and injective `BoundedLatticeHom (Set ι) B` embeddings from pairwise disjoint nonzero families admitting subset least upper bounds.
- `BooleanAlgebra.exists_isIndepFamily_two_pow_of_disjoint`, `BooleanAlgebra.exists_isIndepFamily_continuum_of_sigma_lub`, `BooleanAlgebra.exists_isIndepFamily_full_card_set`: unconditional existence theorems under standard Lean axioms yielding independent families of size `2 ^ #α`, `2 ^ ℵ₀`, and `#(Set α)`.
- `BooleanAlgebra.not_exists_isIndepFamily_full_card_fin_two_bool`, `BooleanAlgebra.finCofinSubalgebra`, `BooleanAlgebra.not_exists_isIndepFamily_nat_finCofinSubalgebra`, `BooleanAlgebra.not_exists_isIndepFamily_full_card_finCofinSubalgebra_real`: sharpness counterexamples for finite complete Boolean algebras and incomplete infinite Boolean algebras.
- `BooleanAlgebra.IsIndepFamily.injective_lift`, `BooleanAlgebra.IsIndepFamily.exists_surjective_stoneSpectrum_cantorCube`: Stone-duality bridge producing a continuous surjection `C(StoneSpectrum B, ι → Bool)` from any Boolean-independent family `x : ι → B`.

**Literature-linked results**

- *theorem, close match* — Existence of independent families of size 2^κ and 2^ℵ₀ in complete and σ-complete Boolean algebras (including Hausdorff–Fichtenholz–Kantorovich full-cardinality independent families in P(X)) and Stone-space surjections onto Cantor cubes. (4 declarations; Balcar & Franěk 1982)
- *theorem, exact match* — Infinite meet-join distributivity in Boolean algebras, existence of countably infinite cellular families in infinite Boolean algebras, injective free-algebra lifts of independent families, and absence of infinite independent families in finite–cofinite algebras. (4 declarations; Koppelberg 1989)

**Sources**: [Balcar & Franěk 1982](https://doi.org/10.1090/s0002-9947-1982-0675069-3), *Independent Families in Complete Boolean Algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Interval Boolean Algebras, Stone Spectrum, and Lexicographic Chain Families

`PaperLib.Order.BooleanAlgebra.IntervalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/IntervalAlgebra.lean) · 41 public theorems · 17 definitions · 826 lines

This module develops half-open interval Boolean subalgebras of linear orders, identifies their Stone spectra with lower sets, constructs continuum-many pairwise non-isomorphic countable linear orders and rational suborders, and defines ordinal powers `ω^n` and Cantor–Bendixson block chains:

1. **Interval Boolean algebras (`BooleanAlgebra.intervalSubalgebra`)**: generated in `Set L` by upper rays `Set.Ici a`, containing `Set.Ici a`, `Set.Iio b`, and `Set.Ico a b`, nontrivial when `Nonempty L`, and countable when `Countable L`.
2. **Stone spectrum (`StoneSpectrum.intervalOrderEquiv`)**: explicit bijection `StoneSpectrum (BooleanAlgebra.intervalSubalgebra L) ≃ LowerSet L` for `[NoMinOrder L]` `[Nonempty L]`, with `@[simp, grind =]` membership APIs for `Set.Ici`, `Set.Iio`, and `Set.Ico`.
3. **Continuum-many countable chains (`Order.BlockFinChain`)**: countable block linear orders `Σₗ n : ℕ, ℚ ⊕ₗ Fin (2 + cond (f n) 1 0)` distinguished by `CovBy`, yielding continuum-many pairwise non-isomorphic nonempty suborders of `ℚ` (`Order.exists_continuum_suborders_rat`).
4. **Ordinal powers and Cantor–Bendixson chains (`Order.OmegaPow`, `Order.CBBlockTail`, `Order.CBBlockOrder`)**: finite ordinal powers `ω^n` and `ℚ`-padded tail block linear orders.

**Main definitions**

- `BooleanAlgebra.intervalSubalgebra`: Boolean subalgebra of `Set L` generated by `Set.Ici a`.
- `StoneSpectrum.toLowerSet`, `StoneSpectrum.intervalOrderEquiv`: explicit identification of `StoneSpectrum (BooleanAlgebra.intervalSubalgebra L)` with `LowerSet L`.
- `Order.BlockFinChain`, `Order.BlockFinChain.mkRat`, `Order.BlockFinChain.mkFin`: countable lexicographic block chains with finite tails of length `2` or `3`.
- `Order.OmegaPow`, `Order.CBBlockTail`, `Order.CBBlockOrder`: finite ordinal powers `ω^n` and Cantor–Bendixson block chains.

**Main results**

- `BooleanAlgebra.Ici_mem_intervalSubalgebra`, `BooleanAlgebra.Iio_mem_intervalSubalgebra`, `BooleanAlgebra.Ico_mem_intervalSubalgebra`, `BooleanAlgebra.instNontrivialIntervalSubalgebra`, `BooleanAlgebra.instCountableIntervalSubalgebra`: membership, nontriviality, and countability.
- `StoneSpectrum.ext_of_Ici_mem`, `StoneSpectrum.Ici_mem_iff_mem_intervalOrderEquiv`, `StoneSpectrum.Iio_mem_iff_notMem_intervalOrderEquiv`, `StoneSpectrum.Ico_mem_iff_mem_intervalOrderEquiv`: extensionality and interval membership in the Stone spectrum.
- `Order.BlockFinChain.covBy_iff`, `Order.BlockFinChain.eq_of_nonempty_orderIso`, `Order.exists_continuum_suborders_rat`: covering characterization, rigidity, and continuum-many non-isomorphic suborders of `ℚ`.
- `BooleanAlgebra.infinite_intervalSubalgebra_rat`, `BooleanAlgebra.singleton_zero_notMem_intervalSubalgebra_rat`, `BooleanAlgebra.natCard_intervalSubalgebra_fin_two`, `StoneSpectrum.infinite_intervalSubalgebra_rat`, `Order.BlockFinChain.isEmpty_orderIso_const_true_const_false`, `Order.CBBlockTail.nontrivial_two_and_isEmpty_three`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Countability of interval algebras over countable chains, lower-set description of their ultrafilters, and existence of 2^ℵ₀ pairwise non-isomorphic countable linear orders (and suborders of ℚ). (4 declarations; Koppelberg 1989)
- *theorem, close match* — Structural properties and Stone-space ultrafilter semantics of interval Boolean algebras of linear orders. (2 declarations; Rubin 1983)

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Rubin 1983](https://doi.org/10.1090/s0002-9947-1983-0697061-6), *A Boolean Algebra with Few Subalgebras, Interval Boolean Algebras and Retractiveness*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Ambient Monotone Classes and Halmos's Theorem in General Boolean Algebras

`PaperLib.Order.BooleanAlgebra.MonotoneClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/MonotoneClass.lean) · 84 public theorems · 10 definitions · 1,034 lines

This module develops ambient $\sigma$-complete Boolean subalgebras (`BooleanAlgebra.IsSigmaCompleteSubalgebra`), ambient monotone classes (`BooleanAlgebra.IsMonotoneClass`), ambient monotone closures (`BooleanAlgebra.monotoneClosure`), Halmos's monotone class theorem in arbitrary Boolean algebras without assuming ambient $\sigma$-completeness (`BooleanAlgebra.monotoneClosureSubalgebra`, `BooleanAlgebra.isSigmaCompleteSubalgebra_monotoneClosureSubalgebra`, `BooleanAlgebra.isLeast_monotoneClosureSubalgebra`), its specialization to $\sigma$-complete Boolean algebras (`BooleanAlgebra.sigmaClosure`, `BooleanAlgebra.coe_sigmaClosure_eq_monotoneClosure`), and concrete positive and sharpness witnesses separating intrinsic from ambient $\sigma$-completeness via free ultrafilters on `Set (Option ℕ)` and non-$\sigma$-complete ambient algebras via `BooleanAlgebra.FiniteCofiniteNat`.

**Main declarations**

- `BooleanAlgebra.IsSigmaCompleteSubalgebra`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff_forall_seq`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff_forall_isGLB`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff_forall_seq_isGLB`: ambient $\sigma$-completeness for a `BooleanSubalgebra B`, with sequential and De Morgan dual characterizations.
- `BooleanAlgebra.IsSigmaCompleteSubalgebra.isSigmaComplete`, `BooleanAlgebra.IsSigmaCompleteSubalgebra.isLUB_coe_cSup`, `BooleanAlgebra.IsSigmaCompleteSubalgebra.coe_cSup_eq_coe_cSup`, `BooleanAlgebra.isSigmaCompleteSubalgebra_of_finite`, `BooleanAlgebra.isSigmaCompleteSubalgebra_bot`, `BooleanAlgebra.isSigmaCompleteSubalgebra_top_iff`: intrinsic $\sigma$-completeness inheritance, unambiguous countable suprema across subalgebras, and finite / extremal criteria.
- `BooleanAlgebra.IsMonotoneClass`, `BooleanAlgebra.isMonotoneClass_iff`, `BooleanAlgebra.isMonotoneClass_sInter`, `BooleanAlgebra.isMonotoneClass_iInter`, `BooleanAlgebra.isMonotoneClass_compl_image_iff`, `BooleanAlgebra.isMonotoneClass_univ_iff`: ambient monotone classes, intersection and complement closure, and `Set.univ` criterion.
- `BooleanAlgebra.IsMonotoneClass.of_isSigmaCompleteSubalgebra`, `BooleanAlgebra.isSigmaCompleteSubalgebra_of_isMonotoneClass`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff_isMonotoneClass`, `BooleanAlgebra.isSigmaCompleteSubalgebra_iff_lub_of_monotone`: equivalence between ambient monotone classes and ambient $\sigma$-complete subalgebras for Boolean subalgebras.
- `BooleanAlgebra.monotoneClosure`, `BooleanAlgebra.isMonotoneClass_monotoneClosure`, `BooleanAlgebra.sdiff_mem_monotoneClosure`, `BooleanAlgebra.sup_mem_monotoneClosure`, `BooleanAlgebra.compl_mem_monotoneClosure`, `BooleanAlgebra.inf_mem_monotoneClosure`, `BooleanAlgebra.monotoneClosureSubalgebra`, `BooleanAlgebra.isSigmaCompleteSubalgebra_monotoneClosureSubalgebra`, `BooleanAlgebra.monotoneClosureSubalgebra_le_of_isSigmaCompleteSubalgebra`, `BooleanAlgebra.isLeast_monotoneClosureSubalgebra`: ambient monotone closure and Halmos's theorem in general Boolean algebras.
- `BooleanAlgebra.sigmaClosure`, `BooleanAlgebra.coe_sigmaClosure_eq_monotoneClosure`, `BooleanAlgebra.sigmaClosure_subset_of_isMonotoneClass`: generated $\sigma$-subalgebra and monotone closure equality in $\sigma$-complete Boolean algebras.
- `BooleanAlgebra.finiteCofiniteSubalgebra`, `BooleanAlgebra.ultrafilterOptionSubalgebra`, `BooleanAlgebra.monotoneClosure_finiteCofiniteSubalgebra_eq_univ`, `BooleanAlgebra.ultrafilterOptionSubalgebraOrderIso`, `BooleanAlgebra.hyperfilterOptionSubalgebra`, `BooleanAlgebra.not_isSigmaCompleteSubalgebra_hyperfilterOptionSubalgebra`, `BooleanAlgebra.coe_cSup_hyperfilterOptionSubalgebra_ne_cSup`, `BooleanAlgebra.not_isMonotoneClass_univ_finiteCofiniteNat`, `BooleanAlgebra.exists_nontrivial_monotoneClass_finiteCofiniteNat`: domain & sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Halmos's monotone class theorem generalized to arbitrary Boolean algebras without assuming ambient σ-completeness, together with its specialization equating the monotone closure and σ-closure of a Boolean subalgebra in σ-complete Boolean algebras. (4 declarations; Halmos 1950)
- *theorem, close match* — Distinction between intrinsic σ-completeness of a Boolean subalgebra and preservation of ambient countable suprema (regular/σ-subalgebras). (2 declarations; Sikorski 1969)

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*


### Operator Duality for Boolean Algebras with Possibility and Sufficiency Operators

`PaperLib.Order.BooleanAlgebra.OperatorDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/OperatorDuality.lean) · 69 public theorems · 10 definitions · 926 lines

This module develops Jónsson–Tarski Stone representation and morphism duality for Boolean algebras equipped with $n$-ary possibility operators, together with the complement-dual representation for $n$-ary sufficiency (window / co-possibility) operators, atomic and principal ultrafilter characterizations on finite and infinite Boolean algebras, power-set ultrafilter equivalence and principal frame embeddings, and bounded-morphism / generated-subframe duality along bounded lattice homomorphisms under standard Lean axioms.

**Main declarations**

- `BooleanAlgebra.IsPossibilityOp`, `BooleanAlgebra.IsSufficiencyOp`, `BooleanAlgebra.isSufficiencyOp_compl_iff`, `BooleanAlgebra.isPossibilityOp_compl_iff`: possibility and sufficiency operators and their Boolean complement duality.
- `BooleanAlgebra.possComplexOp`, `BooleanAlgebra.suffComplexOp`, `BooleanAlgebra.isPossibilityOp_possComplexOp`, `BooleanAlgebra.isSufficiencyOp_suffComplexOp`, `BooleanAlgebra.suffComplexOp_subset_possComplexOp`: relational complex operators on power sets.
- `StoneSpectrum.possCanonicalRel`, `StoneSpectrum.suffCanonicalRel`, `StoneSpectrum.basicSet_apply_of_isPossibilityOp`, `StoneSpectrum.setEmbedding_apply_of_isPossibilityOp`, `StoneSpectrum.basicSet_apply_of_isSufficiencyOp`, `StoneSpectrum.setEmbedding_apply_of_isSufficiencyOp`: canonical relations and Stone representation theorems for possibility and sufficiency operators.
- `StoneSpectrum.ofAtom`, `StoneSpectrum.exists_eq_ofAtom_of_finite`, `StoneSpectrum.exists_not_isAtom_mem_of_infinite`, `StoneSpectrum.principalPoint`, `StoneSpectrum.equivUltrafilter`, `StoneSpectrum.possCanonicalRel_possComplexOp_principalPoint_iff`, `StoneSpectrum.suffCanonicalRel_suffComplexOp_principalPoint_iff`: atomic/principal points, ultrafilter equivalence, and relational frame embeddings.
- `StoneSpectrum.possCanonicalRel_comap_forth`, `StoneSpectrum.possCanonicalRel_comap_back`, `StoneSpectrum.possCanonicalRel_comap_iff_of_surjective`, `StoneSpectrum.exists_comap_eq_of_possCanonicalRel_of_surjective`: bounded morphism and generated subframe duality for operator homomorphisms.

**Literature-linked results**

- *theorem, exact match* — Jónsson–Tarski Stone representation theorem embedding any Boolean algebra with n-ary possibility or sufficiency operators into the complex algebra of its canonical relational frame. (4 declarations; Jónsson & Tarski 1951)
- *theorem, close match* — Bounded-morphism and generated-subframe morphism duality along homomorphisms of Boolean algebras with operators. (4 declarations; Jónsson & Tarski 1952)

**Sources**: [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Jónsson & Tarski 1952](https://doi.org/10.2307/2372074), *Boolean Algebras with Operators*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Boolean Prealgebras, Morphisms, and Antisymmetrization

`PaperLib.Order.BooleanAlgebra.Prealgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Prealgebra.lean) · 95 public theorems · 10 definitions · 1,075 lines

This module develops **Boolean prealgebras** (`Order.BooleanPrealgebra`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): preorders equipped with distinguished bottom and top elements, binary meets and joins, and a complement operation such that distributivity and complementation laws hold up to the antisymmetrization equivalence `AntisymmRel (· ≤ ·)`.

**Main definitions**

- `Order.BooleanPrealgebra`: typeclass of Boolean prealgebras together with its induced `BoundedOrder` instance (`Order.BooleanPrealgebra.toBoundedOrder`).
- `Order.IsBooleanPreorder`, `Order.IsBooleanPreorder.toBooleanPrealgebra`: unbundled existential characterization of preorders admitting a compatible `Order.BooleanPrealgebra` structure and its choice-based reconstruction.
- `Order.BooleanPrealgebraHom`: bundled monotone homomorphisms preserving `⊥`, `⊤`, `⊓`, `⊔`, and `ᶜ` on the nose, with `FunLike`, `OrderHomClass`, `@[ext]`, `copy`, `id`, and `comp`.
- `BooleanAlgebra.toBooleanPrealgebra`: conversion from `BooleanAlgebra` to `Order.BooleanPrealgebra`.
- `Order.BooleanPrealgebra.antisymmetrizationBooleanAlgebra`: induced `BooleanAlgebra` structure on `Antisymmetrization α (· ≤ ·)` inheriting `PartialOrder` from `Antisymmetrization`.
- `Order.BooleanPrealgebra.boolProdFin2`: nontrivial, non-antisymmetric Boolean prealgebra on `Bool × Fin 2` whose preorder compares only the first coordinate.

**Main results**

- `Order.BooleanPrealgebra.le_inf_iff`, `Order.BooleanPrealgebra.sup_le_iff`, `Order.BooleanPrealgebra.inf_sup_antisymm`, `Order.BooleanPrealgebra.sup_inf_antisymm`, `Order.BooleanPrealgebra.inf_le_iff_le_compl_sup`, `Order.BooleanPrealgebra.compl_anti`, `Order.BooleanPrealgebra.compl_compl_antisymm`, `Order.BooleanPrealgebra.compl_inf_antisymm`, `Order.BooleanPrealgebra.compl_sup_antisymm`: preorder Boolean calculus, residuation, and De Morgan laws up to `AntisymmRel (· ≤ ·)`.
- `Order.BooleanPrealgebra.isBooleanPreorder`, `Order.isBooleanPreorder_iff_exists_booleanPrealgebra`: characterization showing a preorder is a Boolean preorder if and only if it extends to a `BooleanPrealgebra` with the same `Preorder`.
- `Order.BooleanPrealgebra.toAntisymmetrization_le_iff`, `Order.BooleanPrealgebra.toAntisymmetrization_compl`, `Order.BooleanPrealgebraHom.antisymmetrization_map_compl`: preservation of Boolean operations by the antisymmetrization quotient map and functoriality for `Order.BooleanPrealgebraHom`.
- `Order.BooleanPrealgebra.boolProdFin2_exists_antisymm_ne`, `Order.BooleanPrealgebra.boolProdFin2_exists_not_le`, `Order.BooleanPrealgebra.not_isBooleanPreorder_fin3`: nontrivial non-antisymmetric witness on `Bool × Fin 2` and three-element linear-order obstruction on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Preorder distributivity, De Morgan and double-complement laws up to antisymmetrization, and exact descent of Boolean operations to the Lindenbaum–Tarski antisymmetrization quotient. (5 declarations; Sikorski 1969)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Finitely Additive Probability Measures on Boolean Algebras

`PaperLib.Order.BooleanAlgebra.Probability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Probability.lean) · 98 public theorems · 15 definitions · 776 lines

Flags: 1 formalization caveat

This module develops finitely additive nonnegative measures and probability measures on abstract Boolean algebras, their valuation calculus, strict positivity, pullbacks and subalgebra restrictions, restriction of countably additive probability measures to measurable Boolean subalgebras, conditional probability, algebraic covariance, and Reichenbach's conditional-independence covariance factorization:

1. **Finitely additive nonnegative measures (`BooleanAlgebra.AddMeasure`)**: functions `μ : B → ℝ` satisfying `μ ⊥ = 0`, `0 ≤ μ a`, and `μ (a ⊔ b) = μ a + μ b` for `Disjoint a b`, equipped with `FunLike`, constructor `AddMeasure.ofDisjoint`, monotonicity, relative-difference identities, modular valuation `μ (a ⊔ b) + μ (a ⊓ b) = μ a + μ b`, subadditivity, finite pairwise-disjoint supremum additivity, pullbacks along `BoundedLatticeHom`, and restrictions to `BooleanSubalgebra`.
2. **Finitely additive probability measures (`BooleanAlgebra.ProbMeasure`)**: measures normalized by `p ⊤ = 1`, bounds `p a ∈ Set.Icc 0 1`, complementation `p aᶜ = 1 - p a`, strict positivity `ProbMeasure.IsStrictlyPositive` (`p a = 0 → a = ⊥`) and its order-reflection and strict monotonicity consequences, pullbacks and subalgebra restrictions, the bridge `ProbMeasure.ofMeasureSubalgebra` from `MeasureTheory.Measure` on measurable Boolean subalgebras, and the fundamental product inequality `p (a ⊔ b) * p (a ⊓ b) ≤ p a * p b`.
3. **Conditional probability and algebraic covariance (`ProbMeasure.condProb`, `ProbMeasure.cov`)**: conditional probability `p.condProb a b = p (a ⊓ b) / p b`, the law of total probability `ProbMeasure.total_prob`, covariance `p.cov a b = p (a ⊓ b) - p a * p b`, symmetry and complementation laws, positivity bounds for `0 < p.cov a b`, and Reichenbach's conditional-independence covariance factorization `ProbMeasure.cov_eq_of_cond_indep`.
4. **Finite weight measures and separation witnesses**: finite atomic probability measures on `Set α` (`ProbMeasure.ofWeights`), the strictly positive fair coin `ProbMeasure.fairCoinBool` on `Set Bool` witnessing positive self-covariance `1 / 4` and negative complement covariance `-1 / 4`, and the degenerate measure `ProbMeasure.twoPointFinThree` on `Set (Fin 3)` separating `ProbMeasure` from `ProbMeasure.IsStrictlyPositive`.

**Main declarations**

- `BooleanAlgebra.AddMeasure`, `BooleanAlgebra.AddMeasure.ofDisjoint`, `BooleanAlgebra.AddMeasure.mono`, `BooleanAlgebra.AddMeasure.map_sdiff_of_le`, `BooleanAlgebra.AddMeasure.map_sdiff`, `BooleanAlgebra.AddMeasure.map_sup_add_map_inf`, `BooleanAlgebra.AddMeasure.map_finset_sup_disjoint`, `BooleanAlgebra.AddMeasure.comap`, `BooleanAlgebra.AddMeasure.restrictSubalgebra`
- `BooleanAlgebra.ProbMeasure`, `BooleanAlgebra.ProbMeasure.ofDisjoint`, `BooleanAlgebra.ProbMeasure.map_compl`, `BooleanAlgebra.ProbMeasure.IsStrictlyPositive`, `BooleanAlgebra.ProbMeasure.IsStrictlyPositive.strictMono`, `BooleanAlgebra.ProbMeasure.comap`, `BooleanAlgebra.ProbMeasure.restrictSubalgebra`, `BooleanAlgebra.ProbMeasure.IsStrictlyPositive.restrictSubalgebra`, `BooleanAlgebra.ProbMeasure.ofMeasureSubalgebra`, `BooleanAlgebra.ProbMeasure.mul_sub_map_sup_mul_map_inf`, `BooleanAlgebra.ProbMeasure.map_sup_mul_map_inf_le`
- `BooleanAlgebra.ProbMeasure.condProb`, `BooleanAlgebra.ProbMeasure.total_prob`, `BooleanAlgebra.ProbMeasure.cov`, `BooleanAlgebra.ProbMeasure.cov_compl_right`, `BooleanAlgebra.ProbMeasure.cov_compl_left`, `BooleanAlgebra.ProbMeasure.one_add_map_inf_sub_pos_of_cov_pos`, `BooleanAlgebra.ProbMeasure.cov_eq_of_cond_indep`
- `BooleanAlgebra.ProbMeasure.ofWeights`, `BooleanAlgebra.ProbMeasure.fairCoinBool`, `BooleanAlgebra.ProbMeasure.fairCoinBool_isStrictlyPositive`, `BooleanAlgebra.ProbMeasure.twoPointFinThree`, `BooleanAlgebra.ProbMeasure.not_isStrictlyPositive_twoPointFinThree`

**Literature-linked results**

- *theorem, close match* — Modular valuation law, strict monotonicity of strictly positive Boolean probability measures, product inequality p(a ⊔ b)p(a ⊓ b) &lt;= p(a)p(b), and law of total probability. (4 declarations; Horn & Tarski 1948)
- *theorem, exact match* — Reichenbach's common-cause covariance factorization identity under screening-off conditional independence on a Boolean probability algebra. (1 declaration; Hofer-Szabó, Rédei & Szabó 1999)

**Sources**: [Horn & Tarski 1948](https://doi.org/10.1090/s0002-9947-1948-0028922-8), *Measures in Boolean Algebras*; [Hofer-Szabó, Rédei & Szabó 1999](https://doi.org/10.1093/bjps/50.3.377), *On Reichenbach's Common Cause Principle and Reichenbach's Notion of Common Cause*; [Bhaskara Rao & Bhaskara Rao 1983](https://doi.org/10.1016/s0079-8169(09)x6004-6), *Theory of Charges - A Study of Finitely Additive Measures*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


### Free Product Cardinal Invariants and Jardón's Lower Bound

`PaperLib.Order.BooleanAlgebra.ProductInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/ProductInvariants.lean) · 21 public theorems · 0 definitions · 835 lines

This module establishes the cardinal invariant theory for binary free products `BooleanAlgebra.FreeProduct A B` and finite free powers `BooleanAlgebra.FreePower B n` of infinite Boolean algebras:

1. **Partition upper bounds**: $\mathfrak{a}(A \oplus B) \le \min(\mathfrak{a}(A), \mathfrak{a}(B))$ via canonical embeddings of partitions along `FreeProduct.inlHom` and `FreeProduct.comm`.
2. **Pseudointersection product formula**: $\mathfrak{p}(A \oplus B) = \min(\mathfrak{p}(A), \mathfrak{p}(B))$ proved using compactness of the product Stone space `StoneSpectrum A × StoneSpectrum B`, basic rectangle decompositions `FreeProduct.exists_fin_rect_eq`, and prime-filter centeredness `BooleanAlgebra.IsCenteredFamily.of_mem_filter`.
3. **Splitting product and finite free-power formulas**: $\mathfrak{s}(A \oplus B) = \min(\mathfrak{s}(A), \mathfrak{s}(B))$ for infinite atomless Boolean algebras `A` and `B`, together with the finite free-power invariance $\mathfrak{s}(B^{\oplus n}) = \mathfrak{s}(B)$ for `1 ≤ n`.
4. **Jardón's lower bound and Monk Problem 8 constraints**: the lower bound $\min(\min(\mathfrak{a}(A), \mathfrak{a}(B)), \max(\mathfrak{p}(A), \mathfrak{p}(B))) \le \mathfrak{a}(A \oplus B)$ via Stone-space compactness over disjoint rectangle decompositions, and the forced uncountability constraints on any counterexample to Monk's Problem 8.
5. **Examples and sharpness of atomlessness hypotheses**: exact `ℵ₀` evaluations on `FreeProduct (FreeBooleanAlgebra ℕ) (FreeBooleanAlgebra ℕ)` confirming Monk's Problem 8 for countable atomless algebras, and examples on `FreeProduct (Set ℕ) (Set ℕ)` and `FreeProduct (Set ℕ) (FreeBooleanAlgebra ℕ)` demonstrating the necessity of `[IsAtomless]` for the splitting product formula.

**Main declarations**

- `BooleanAlgebra.partitionNumber_freeProduct_le_left`, `BooleanAlgebra.partitionNumber_freeProduct_le_right`, `BooleanAlgebra.partitionNumber_freeProduct_le_min`: upper bounds on `partitionNumber (FreeProduct A B)`.
- `BooleanAlgebra.pseudointersectionNumber_freeProduct_le_left`, `BooleanAlgebra.pseudointersectionNumber_freeProduct_le_right`, `BooleanAlgebra.pseudointersectionNumber_freeProduct_eq_min`: upper bounds and exact equality for `pseudointersectionNumber (FreeProduct A B)`.
- `BooleanAlgebra.splittingNumber_freeProduct_le_left`, `BooleanAlgebra.splittingNumber_freeProduct_le_right`, `BooleanAlgebra.splittingNumber_freeProduct_eq_min`, `BooleanAlgebra.splittingNumber_freePower_eq`: splitting product formula and finite free-power splitting invariance.
- `BooleanAlgebra.min_pseudointersectionNumber_partitionNumber_le_partitionNumber_freeProduct`, `BooleanAlgebra.jardon_partitionNumber_freeProduct_lower_bound`: Jardón's lower bound on `partitionNumber (FreeProduct A B)`.
- `BooleanAlgebra.max_pseudointersectionNumber_lt_of_partitionNumber_freeProduct_lt`, `BooleanAlgebra.monk_freeProduct_counterexample_bounds`: forced cardinal inequalities for any counterexample to Monk's Problem 8.
- `BooleanAlgebra.pseudointersectionNumber_freeProduct_freeBooleanAlgebra_nat`, `BooleanAlgebra.splittingNumber_freeProduct_freeBooleanAlgebra_nat`, `BooleanAlgebra.partitionNumber_freeProduct_freeBooleanAlgebra_nat`, `BooleanAlgebra.partitionNumber_freeProduct_freeBooleanAlgebra_nat_eq_min`, `BooleanAlgebra.not_isAtomless_freeProduct_set_nat`, `BooleanAlgebra.splittingNumber_freeProduct_set_nat_eq_zero`, `BooleanAlgebra.splittingNumber_freeProduct_set_nat_freeBooleanAlgebra_nat_ne_min`: countable atomless evaluations and examples illustrating the sharpness of `[IsAtomless]`.

**Literature-linked results**

- *theorem, exact match* — Free-product cardinal invariant formulas on infinite Boolean algebras: a(A ⊕ B) &lt;= min(a(A), a(B)), p(A ⊕ B) = min(p(A), p(B)), s(A ⊕ B) = min(s(A), s(B)) for atomless factors, and s(B^(⊕n)) = s(B). (4 declarations; Monk 1996)
- *theorem, exact match* — Jardón Santos's (2025) lower bound min(min(a(A), a(B)), max(p(A), p(B))) &lt;= a(A ⊕ B) for infinite partitions of free products of Boolean algebras and resulting constraints on Monk's Problem 8. (4 declarations; Jardón Santos 2025)

**Sources**: [Monk 1996](https://doi.org/10.1007/978-3-0346-0334-8), *Cardinal Invariants on Boolean Algebras*; [Jardón Santos 2025](https://doi.org/10.2140/pjm.2025.337.245), *A note on infinite partitions of free products of Boolean algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Relative Principal-Interval Algebras, Direct-Factor Splitting, and Boolean Ideal Quotients

`PaperLib.Order.BooleanAlgebra.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Quotient.lean) · 84 public theorems · 16 definitions · 954 lines

This module develops the relative interval, direct-factor splitting, congruence, and quotient theory of generalized Boolean algebras and Boolean algebras:

1. **Principal-interval algebras and Peirce splitting**: Lower intervals `Set.Iic a` (`[⊥, a]`) in generalized and complete Boolean algebras carry diamond-free `BooleanAlgebra` and `CompleteBooleanAlgebra` instances (`Set.Iic.instBooleanAlgebra`, `Set.Iic.instCompleteBooleanAlgebra`). Relativization `BooleanAlgebra.restrictIic a` (`x ↦ x ⊓ a`) is a surjective bounded lattice homomorphism and `BooleanAlgebra.splitIicOrderIso a` gives the Peirce order isomorphism `B ≃o Set.Iic a × Set.Iic aᶜ` with inverse `(u, v) ↦ u ⊔ v`.
2. **Symmetric-difference congruences and quotient Boolean algebras**: For `I : Order.Ideal B`, the relation `x ∆ y ∈ I` (`Order.Ideal.symmDiffSetoid`) equips `Order.Ideal.BooleanQuotient I` (`B / I`) with an explicit `BooleanAlgebra` structure, surjective projection `Order.Ideal.mkBooleanQuotient I`, and universal descent `Order.Ideal.liftBooleanQuotient`.
3. **Kernel ideals, Isomorphism Theorems, and Ideal Correspondence**: Every `BoundedLatticeHom` has kernel ideal `BoundedLatticeHom.kerIdeal` and range subalgebra `BoundedLatticeHom.rangeSubalgebra`, satisfying injectivity iff `f.kerIdeal = ⊥`, the First Isomorphism Theorem (`BoundedLatticeHom.quotientKerOrderIsoRange`, `BoundedLatticeHom.quotientKerOrderIsoOfSurjective`), the principal-factor isomorphism `BooleanAlgebra.quotientPrincipalComplOrderIso`, the Lattice Correspondence Theorem `Order.Ideal.quotientIdealOrderIso`, and the Third Isomorphism Theorem `Order.Ideal.quotientQuotientOrderIso`.
4. **Properness, simple quotients, and separation witnesses**: `I.BooleanQuotient` is nontrivial iff `I.IsProper`, and is simple (`IsSimpleOrder`, isomorphic to `Bool` via `Order.Ideal.booleanQuotientOrderIsoBool`) iff `I.IsPrime` (iff `I.IsMaximal`), separated on `Bool × Bool` by `Order.Ideal.principal (true, false)` versus `⊥`.

**Main declarations**

- `Set.Iic.instBooleanAlgebra`, `Set.Iic.instCompleteBooleanAlgebra`, `Set.Iic.coe_compl`, `Set.Iic.coe_sdiff`, `Set.Iic.coe_himp`, `Set.Iic.coe_symmDiff`
- `BooleanAlgebra.restrictIic`, `BooleanAlgebra.splitIicOrderIso`, `BooleanAlgebra.quotientPrincipalComplOrderIso`
- `Order.Ideal.symmDiffSetoid`, `Order.Ideal.BooleanQuotient`, `Order.Ideal.mkBooleanQuotient`, `Order.Ideal.liftBooleanQuotient`, `Order.Ideal.ext_booleanQuotient`
- `BoundedLatticeHom.kerIdeal`, `BoundedLatticeHom.rangeSubalgebra`, `BoundedLatticeHom.rangeRestrict`, `BoundedLatticeHom.injective_iff_kerIdeal_eq_bot`, `BoundedLatticeHom.quotientKerOrderIsoRange`, `BoundedLatticeHom.quotientKerOrderIsoOfSurjective`
- `Order.Ideal.comap`, `Order.Ideal.quotientIdealOrderIso`, `Order.Ideal.quotientQuotientOrderIso`
- `Order.Ideal.nontrivial_booleanQuotient_iff_isProper`, `Order.Ideal.isSimpleOrder_booleanQuotient_iff_isPrime`, `Order.Ideal.isSimpleOrder_booleanQuotient_iff_isMaximal`, `Order.Ideal.booleanQuotientOrderIsoBool`, `Order.Ideal.isPrime_principal_true_false`, `Order.Ideal.isProper_and_not_isSimpleOrder_bot_boolProd`

**Literature-linked results**

- *theorem, exact match* — Surjectivity of principal relativizations, kernel criterion for injectivity, equivalence between prime and maximal ideals in Boolean algebras, and simplicity of B / I iff I is prime. (5 declarations; Givant & Halmos 2009)

**Sources**: [Stone 1935](https://doi.org/10.2307/2371008), *Postulates for Boolean Algebras and Generalized Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*


### Quotient Stone Spectra, Closed Spectral Subspaces, and Non-Principal Ultrafilters

`PaperLib.Order.BooleanAlgebra.QuotientStone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/QuotientStone.lean) · 25 public theorems · 5 definitions · 300 lines

This module develops Stone duality for Boolean algebra quotients `Order.Ideal.BooleanQuotient I` along `I.mkBooleanQuotient : B → B / I`:

- `StoneSpectrum.comap I.mkBooleanQuotient` is a closed embedding inducing `StoneSpectrum.quotientHomeomorphRange` onto `{U : StoneSpectrum B | Disjoint (U : Set B) (I : Set B)}`, characterized by `∀ x ∈ I, x ∉ U` and `∀ x ∈ I, xᶜ ∈ U`.
- For `BooleanAlgebra.finiteSetIdeal X` (finite subsets of `X`), the quotient spectral range is `{U : StoneSpectrum (Set X) | ∀ x : X, {x} ∉ U}`, canonically equivalent to `{u : Ultrafilter X | ∀ x : X, u ≠ pure x}`.
- General `[Infinite X]` and `[Finite X]` corollaries for the quotient `Set X / finiteSetIdeal X` and existence of non-principal ultrafilters, together with specializations to `ℕ` and `Fin 2`.

**Main declarations**

- `StoneSpectrum.comap_mkBooleanQuotient_injective`, `StoneSpectrum.isClosedEmbedding_comap_mkBooleanQuotient`, `StoneSpectrum.mem_range_comap_mkBooleanQuotient_iff`, `StoneSpectrum.mem_range_comap_mkBooleanQuotient_iff_compl`, `StoneSpectrum.range_comap_mkBooleanQuotient`, `StoneSpectrum.quotientHomeomorphRange`
- `BooleanAlgebra.finiteSetIdeal`, `BooleanAlgebra.mem_finiteSetIdeal_iff`, `BooleanAlgebra.nontrivial_booleanQuotient_finiteSetIdeal_iff`, `BooleanAlgebra.nontrivial_booleanQuotient_finiteSetIdeal`, `BooleanAlgebra.subsingleton_booleanQuotient_finiteSetIdeal_iff`, `BooleanAlgebra.subsingleton_booleanQuotient_finiteSetIdeal`, `StoneSpectrum.range_comap_mkBooleanQuotient_finiteSetIdeal`, `StoneSpectrum.nonprincipalEquivNonprincipalUltrafilter`, `StoneSpectrum.quotientFiniteSetIdealEquivNonprincipalUltrafilter`, `StoneSpectrum.nonempty_nonprincipal_ultrafilter_iff`, `StoneSpectrum.nonempty_nonprincipal_ultrafilter`
- `BooleanAlgebra.nontrivial_booleanQuotient_finiteSetIdeal_nat`, `StoneSpectrum.nonempty_nonprincipal_ultrafilter_nat`, `BooleanAlgebra.subsingleton_booleanQuotient_finiteSetIdeal_fin_two`

**Literature-linked results**

- *theorem, exact match* — Stone duality for quotient Boolean algebras: Ult(B / I) -> Ult(B) is a closed topological embedding with image {U ∈ Ult(B) | U ∩ I = ∅}. (3 declarations; Stone 1936)
- *theorem, close match* — Nontriviality of P(X)/fin iff X is infinite and characterization of its spectral subspace in Ult(P(X)) as the non-principal ultrafilters. (3 declarations; Walker 1974)

**Sources**: [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; Walker 1974, *The Stone-Cech compactification*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Semi-Boolean Algebras and Abbott's Equivalence with Implication Algebras

`PaperLib.Order.BooleanAlgebra.SemiBoolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/SemiBoolean.lean) · 76 public theorems · 12 definitions · 852 lines

This module develops J. C. Abbott's theory of *semi-Boolean algebras*—join-semilattices with a greatest element $\top$ in which every principal filter $\uparrow z = \mathrm{Set.Ici}\ z$ carries a `BooleanAlgebra` structure compatible with the ambient partial order—and establishes their canonical bijection with nonempty `ImplicationAlgebra` structures on the same carrier.

**Main declarations**

- `SemiBooleanAlgebra`, `SemiBooleanAlgebra.ext`: Typeclass of semi-Boolean algebras and order-determined extensionality.
- Principal-filter compatibility & relative operations: `iciBooleanAlgebra_coe_sup`, `iciBooleanAlgebra_coe_top`, `iciBooleanAlgebra_coe_bot`, `relCompl`, `relInf`, `relCompl_unique`, and nested principal-filter coherence `relCompl_of_le`.
- Abbott's implication polynomial & conversions: `SemiBooleanAlgebra.imp`, `SemiBooleanAlgebra.imp_eq_relCompl_sup`, `SemiBooleanAlgebra.toImplicationAlgebra`, `SemiBooleanAlgebra.iciImplicationAlgebra` (the principal-filter implication algebra $(x, y) \mapsto x^{\mathrm{c}_z} \sqcup y = (x \sqcup y)^{\mathrm{c}_y}$), and `SemiBooleanAlgebra.not_implicationAlgebra_relNor_of_ne_top` (showing that the relative NOR $(x \sqcup y)^{\mathrm{c}_z}$ fails contraction whenever $z \ne \top$).
- Bridge from `BooleanAlgebra`: `BooleanAlgebra.iciBooleanAlgebra`, `BooleanAlgebra.toSemiBooleanAlgebra`, and triangle commutativity lemmas.
- Bridge from `ImplicationAlgebra`: `ImplicationAlgebra.toSemiBooleanAlgebra` and strict round-trip `ImplicationAlgebra.toImplicationAlgebra_toSemiBooleanAlgebra`.
- Round-trip identities & bijection: `toSemiBooleanAlgebra_toImplicationAlgebra_eq`, componentwise round-trip lemmas, and `SemiBooleanAlgebra.equivImplicationAlgebra`.
- Witnesses: `exists_nontrivial_semiBooleanAlgebra`, `exists_nontrivial_semiBooleanAlgebra_no_bot`, `not_nonempty_empty`, `exists_nontrivial_not_semiBooleanAlgebra`.

**Literature-linked results**

- *theorem, exact match* — Abbott's representation theorem establishing a bijective correspondence between semi-Boolean algebra structures and implication algebra structures on any nonempty carrier. (5 declarations; Abbott 1967)
- *theorem, close match* — Relative pseudo-complementation and implication laws in semi-Boolean algebras. (3 declarations; Rauszer 1974)

**Sources**: [Abbott 1967](https://openalex.org/W3027962536), *Semi-boolean algebra*; [Rauszer 1974](https://doi.org/10.4064/fm-83-3-219-249), *Semi-Boolean algebras and their applications to intuitionistic logic with dual operations*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### $\sigma$-Complete Boolean Algebras and Countable Grids

`PaperLib.Order.BooleanAlgebra.SigmaComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/SigmaComplete.lean) · 94 public theorems · 19 definitions · 1,019 lines

This module develops $\sigma$-complete Boolean algebras (`BooleanAlgebra.IsSigmaComplete`), countable suprema and infima (`BooleanAlgebra.cSup`, `BooleanAlgebra.cInf`), countable distributivity, countable partitions (`BooleanAlgebra.CountablePartition`), countable grids (`BooleanAlgebra.CountableGrid`), the existence of countable grids in every infinite $\sigma$-complete Boolean algebra (`BooleanAlgebra.exists_countableGrid`), and sharp domain witnesses on `Set ℕ` and the finite–cofinite algebra `BooleanAlgebra.FiniteCofiniteNat`.

**Main declarations**

- `BooleanAlgebra.IsSigmaComplete`, `BooleanAlgebra.isSigmaComplete_iff`, `BooleanAlgebra.isSigmaComplete_iff_forall_seq`, `BooleanAlgebra.isSigmaComplete_iff_forall_isGLB`, `BooleanAlgebra.isSigmaComplete_iff_forall_seq_isGLB`: $\sigma$-completeness predicate requiring every countable subset to admit a least upper bound, together with sequence and De Morgan dual characterizations.
- `BooleanAlgebra.cSup`, `BooleanAlgebra.cSup_def`, `BooleanAlgebra.isLUB_range_cSup`, `BooleanAlgebra.le_cSup`, `BooleanAlgebra.cSup_le`, `BooleanAlgebra.cSup_le_iff`, `BooleanAlgebra.cInf`, `BooleanAlgebra.cInf_def`, `BooleanAlgebra.isGLB_range_cInf`, `BooleanAlgebra.cInf_le`, `BooleanAlgebra.le_cInf`, `BooleanAlgebra.le_cInf_iff`, `BooleanAlgebra.compl_cSup`, `BooleanAlgebra.compl_cInf`: chosen countable supremum and infimum calculus.
- `BooleanAlgebra.isLUB_inf_of_isLUB`, `BooleanAlgebra.inf_cSup_eq_cSup_inf`, `BooleanAlgebra.cSup_inf_eq_cSup_inf`, `BooleanAlgebra.isGLB_sup_of_isGLB`, `BooleanAlgebra.sup_cInf_eq_cInf_sup`, `BooleanAlgebra.cInf_sup_eq_cInf_sup`: countable distributivity laws.
- `CompleteBooleanAlgebra.toIsSigmaComplete`, `Set.Iic.instIsSigmaComplete`, `Set.Iic.coe_cSup`, `OrderIso.isSigmaComplete`, `OrderIso.isSigmaComplete_iff`, `Prod.instIsSigmaComplete`, `BooleanAlgebra.prod_isSigmaComplete_iff`: closure under principal lower intervals, order isomorphisms, and binary products.
- `BooleanAlgebra.CountablePartition`, `BooleanAlgebra.CountableGrid`: countable partitions of an element and two-level countable grids in an arbitrary Boolean algebra.
- `BooleanAlgebra.exists_infinite_antichain_of_infinite`, `BooleanAlgebra.exists_countablePartition_top_infinite_iic`, `BooleanAlgebra.exists_countableGrid`: extraction of infinite disjoint antichains in infinite Boolean algebras, partitions of `⊤` into elements with infinite lower intervals, and countable grids in infinite $\sigma$-complete Boolean algebras.
- `BooleanAlgebra.isSigmaComplete_set_nat`, `BooleanAlgebra.nonempty_countableGrid_set_nat`, `BooleanAlgebra.FiniteCofiniteNat`, `BooleanAlgebra.not_isSigmaComplete_finiteCofiniteNat`, `BooleanAlgebra.nonempty_countablePartition_top_finiteCofiniteNat`, `BooleanAlgebra.isEmpty_countableGrid_finiteCofiniteNat`: positive completeness/grid witness on `Set ℕ` and sharpness counterexample on the finite–cofinite algebra of `ℕ`.

**Literature-linked results**

- *theorem, close match* — Sequential and dual characterizations of σ-completeness, countable meet-join distributivity, existence of infinite disjoint sequences in infinite Boolean algebras, existence of countable grids in infinite σ-complete Boolean algebras, and failure on FiniteCofiniteNat. (7 declarations; Sikorski 1969)
- *theorem, close match* — Countable De Morgan and infinite distributive laws in σ-complete Boolean algebras. (2 declarations; Loomis 1947)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Loomis 1947](https://doi.org/10.1090/s0002-9904-1947-08866-2), *On the representation of 𝜎-complete Boolean algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Sigma-n-Linked Boolean Algebras

`PaperLib.Order.BooleanAlgebra.SigmaLinked` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/SigmaLinked.lean) · 24 public theorems · 2 definitions · 417 lines

This module develops the basic order-theoretic API for `n`-linked subsets and `σ`-`n`-linked Boolean algebras, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main Definitions**

- `BooleanAlgebra.IsNLinked`: `n`-linkedness of a subset of a Boolean algebra.
- `BooleanAlgebra.IsSigmaLinked`: `σ`-`n`-linkedness of a Boolean algebra.

**Main Results**

- `BooleanAlgebra.isNLinked_one_iff`, `BooleanAlgebra.isNLinked_two_iff`: explicit characterizations of `1`-linked and `2`-linked subsets.
- `BooleanAlgebra.isNLinked_of_exact_card`: exact-cardinality criterion for `n`-linkedness.
- `BooleanAlgebra.isSigmaLinked_iff_univ_cover_eq_card` and `BooleanAlgebra.isSigmaLinked_iff_sdiff_bot_cover_eq_card`: equivalent characterizations of `σ`-`n`-linkedness via countable covers with nonvanishing `n`-fold infima.
- `BooleanAlgebra.isSigmaLinked_of_injective_hom`, `BooleanAlgebra.IsSigmaLinked.booleanSubalgebra`, and `OrderIso.isSigmaLinked_iff`: heredity under injective bounded lattice homomorphisms, Boolean subalgebras, and order isomorphisms.
- `BooleanAlgebra.IsSigmaLinked.to_isBooleanCCC`: every `σ`-`n`-linked Boolean algebra (`2 ≤ n`) satisfies the countable chain condition.
- `BooleanAlgebra.isSigmaLinked_of_countable`, `BooleanAlgebra.isSigmaLinked_bool`, `BooleanAlgebra.isSigmaLinked_set_nat`, and `BooleanAlgebra.not_isSigmaLinked_set_set_nat`: canonical positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Monotonicity in n, subalgebra heredity, implication from σ-n-linkedness (n >= 2) to the countable chain condition, σ-n-linkedness of P(ℕ), and failure on P(P(ℕ)). (6 declarations; Bell 1983)

**Sources**: [Bell 1983](https://doi.org/10.4153/cjm-1983-047-7), *Two Boolean Algebras with Extreme Cellular and Compactness Properties*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*


### Regular Completions, Normal Ideals, and Sikorski's Injectivity Theorem

`PaperLib.Order.BooleanAlgebra.Sikorski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/Sikorski.lean) · 76 public theorems · 13 definitions · 983 lines

This module develops Glivenko–Tarski complete Boolean algebras of double-negation regular elements in frames, dense embeddings and endomorphism rigidity of Boolean algebras, the Dedekind–MacNeille completion via disjoint-polar normal ideals, subalgebra adjunction normal forms, Sikorski's one-step and transfinite extension/injectivity theorems, complete retracts, and uniqueness up to unique isomorphism of Dedekind–MacNeille completions.

**Main declarations**

- `Heyting.isRegular_sInf`, `Heyting.Regular.instCompleteLattice`, `Heyting.Regular.instCompleteBooleanAlgebra`, `Heyting.Regular.opensCompleteBooleanAlgebra`: Glivenko–Tarski complete Boolean algebra on `Heyting.Regular α` for `[Order.Frame α]`, extending `BooleanAlgebra (Heyting.Regular α)` without diamonds, and specialization to `Heyting.Regular (TopologicalSpace.Opens X)`.
- `BoundedLatticeHom.IsJoinDense`, `BoundedLatticeHom.IsDenseEmbedding`, `BoundedLatticeHom.IsJoinDense.injective_of_comp`, `BoundedLatticeHom.IsJoinDense.injective_iff`, `BoundedLatticeHom.IsDenseEmbedding.injective_iff`, `BoundedLatticeHom.IsDenseEmbedding.eq_id_of_comp_eq_self`, `BoundedLatticeHom.IsDenseEmbedding.orderIso_eq_of_comp_eq`: join-dense homomorphisms, dense embeddings, kernel-detection injectivity transfer, and endomorphism/isomorphism rigidity.
- `BooleanAlgebra.disjointPolar`, `BooleanAlgebra.NormalIdeal`, `BooleanAlgebra.NormalIdeal.instCompleteBooleanAlgebra`, `BooleanAlgebra.NormalIdeal.ofElem`, `BooleanAlgebra.NormalIdeal.isDenseEmbedding_ofElem`, `BooleanAlgebra.NormalIdeal.isLUB_image_ofElem`, `BooleanAlgebra.NormalIdeal.isGLB_image_ofElem`: disjoint polars, normal ideals ordered by inclusion as a complete Boolean algebra, and the sup/inf-preserving dense principal normal-ideal embedding.
- `BooleanSubalgebra.adjoin`, `BooleanSubalgebra.mem_adjoin_iff`, `BooleanSubalgebra.sikorskiLower`, `BooleanSubalgebra.sikorskiUpper`, `BooleanSubalgebra.sikorskiLower_le_sikorskiUpper`, `BooleanSubalgebra.exists_adjoin_extension_iff`: single-element Boolean subalgebra adjunction, its `(m₁ ⊓ x) ⊔ (m₂ ⊓ xᶜ)` normal form, Sikorski bounds, and the one-step extension criterion.
- `CompleteBooleanAlgebra.exists_boundedLatticeHom_extension`, `CompleteBooleanAlgebra.exists_boundedLatticeHom_comp_eq`, `CompleteBooleanAlgebra.exists_retraction_of_injective`, `CompleteBooleanAlgebra.existsUnique_orderIso_of_isDenseEmbedding`: Sikorski's extension and injectivity theorems, complete retracts of injective embeddings, and uniqueness up to a unique order isomorphism of dense completions.

**Literature-linked results**

- *theorem, exact match* — Sikorski's extension and injectivity theorem: every bounded lattice homomorphism from a Boolean subalgebra into a complete Boolean algebra extends to the ambient Boolean algebra, making complete Boolean algebras injective objects and retracts under embeddings. (5 declarations; Sikorski 1948)
- *theorem, exact match* — Glivenko–Tarski complete Boolean algebra of regular elements of a frame, dense-embedding rigidity, density of B -> NormalIdeal(B), and uniqueness of the Dedekind–MacNeille completion of a Boolean algebra up to a unique commuting isomorphism. (4 declarations; Sikorski 1969)

**Sources**: [Sikorski 1948](https://openalex.org/W2279637828), *A theorem on extension of homomorphisms*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Categorical Stone Duality Between Boolean Algebras and Profinite Spaces

`PaperLib.Order.BooleanAlgebra.StoneCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/StoneCategory.lean) · 22 public theorems · 5 definitions · 356 lines

This module lifts point-set and algebraic Stone duality from `PaperLib.Order.BooleanAlgebra.StoneDuality` to the categorical duality equivalence `BoolAlg.{u}ᵒᵖ ≌ Profinite.{u}` between the opposite of the category of Boolean algebras and the category of profinite (compact Hausdorff totally disconnected) topological spaces. As immediate categorical consequences of the completeness and cocompleteness of `Profinite.{u}`, we obtain unconditional completeness (`CategoryTheory.Limits.HasLimits BoolAlg.{u}`) and cocompleteness (`CategoryTheory.Limits.HasColimits BoolAlg.{u}`) of `BoolAlg.{u}`, accompanied by concrete nontrivial object witnesses.

**Main declarations**

- `BoolAlg.stoneSpecFunctor`: contravariant Stone spectrum functor `BoolAlg.{u}ᵒᵖ ⥤ Profinite.{u}` sending `B ↦ Profinite.of (StoneSpectrum B.unop)` and `f ↦ CompHausLike.ofHom _ (StoneSpectrum.comap f.unop.hom)`.
- `Profinite.clopensFunctor`: contravariant clopen Boolean algebra functor `Profinite.{u} ⥤ BoolAlg.{u}ᵒᵖ` sending `X ↦ Opposite.op (BoolAlg.of (TopologicalSpace.Clopens X))` and `g ↦ (BoolAlg.ofHom (TopologicalSpace.Clopens.comap g.hom.hom)).op`.
- `BoolAlg.stoneDualityUnitIso`: unit natural isomorphism `𝟭 BoolAlg.{u}ᵒᵖ ≅ BoolAlg.stoneSpecFunctor.{u} ⋙ Profinite.clopensFunctor.{u}` induced pointwise by `(BoolAlg.Iso.mk (StoneSpectrum.clopensOrderIso B.unop)).symm.op`.
- `BoolAlg.stoneDualityCounitIso`: counit natural isomorphism `Profinite.clopensFunctor.{u} ⋙ BoolAlg.stoneSpecFunctor.{u} ≅ 𝟭 Profinite.{u}` induced pointwise by `(CompHausLike.isoOfHomeo (StoneSpectrum.evalHomeomorph X)).symm`.
- `BoolAlg.stoneDualityEquivalence`: the categorical Stone duality equivalence `BoolAlg.{u}ᵒᵖ ≌ Profinite.{u}` satisfying the triangle identity strictly on `BoolAlg.stoneDualityUnitIso` and `BoolAlg.stoneDualityCounitIso`.
- `BoolAlg.instIsEquivalenceStoneSpecFunctor`, `Profinite.instIsEquivalenceClopensFunctor`: equivalence-functor instances for both directions of Stone duality.
- `BoolAlg.instHasLimits`, `BoolAlg.instHasColimits`: unconditional completeness and cocompleteness of `BoolAlg.{u}` transported from `Profinite.hasColimits` and `Profinite.hasLimits`.
- `BoolAlg.stoneDualityUnitIso_twoElem_nontrivial`, `BoolAlg.stoneDualityCounitIso_uliftBool_nontrivial`: concrete nontrivial object witnesses on `BoolAlg.of (PUnit.{u + 1} → Bool)` and `Profinite.of (ULift.{u} Bool)`.

**Literature-linked results**

- *theorem, close match* — Naturality of Stone's clopen representation and evaluation homeomorphism realizing contravariant equivalence between Boolean algebras and compact Hausdorff totally disconnected spaces. (2 declarations; Stone 1936)

**Sources**: Johnstone 1982, *Stone Spaces*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; Riehl 2017, *Category theory in context*


### Boolean Ultrafilters, Stone Spaces, and Stone's Representation and Duality

`PaperLib.Order.BooleanAlgebra.StoneDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/StoneDuality.lean) · 85 public theorems · 16 definitions · 932 lines

This module develops Boolean ultrafilters and their equivalences with prime order filters, maximal proper order filters, and two-valued bounded lattice homomorphisms; constructs the Stone spectrum `StoneSpectrum B` of a Boolean algebra `B` as a compact Hausdorff zero-dimensional totally disconnected space; proves Stone's algebraic representation theorem `B ≃o TopologicalSpace.Clopens (StoneSpectrum B)` and set-algebra embedding; establishes contravariant functoriality and unconditional injective–surjective morphism duality between Boolean algebras and Stone spaces; proves spatial Stone duality `X ≃ₜ StoneSpectrum (TopologicalSpace.Clopens X)` for compact Hausdorff totally disconnected spaces; and provides concrete nontrivial positive and separation witnesses.

**Main declarations**

- `Order.PFilter.IsUltrafilter`, `Order.PFilter.isUltrafilter_iff`, `Order.PFilter.isUltrafilter_iff_isPrime`, `Order.PFilter.eq_of_le_of_isPrime`, `Order.PFilter.isUltrafilter_iff_maximal_proper`: Boolean ultrafilters and their prime and maximal-proper characterizations.
- `BooleanAlgebra.primePFilterEquivBoolHom`: explicit bijection between prime order filters on `B` and bounded lattice homomorphisms `B → Bool`.
- `StoneSpectrum`, `StoneSpectrum.basicSet`, `StoneSpectrum.basicClopen`, `StoneSpectrum.instTopologicalSpace`, `StoneSpectrum.instCompactSpace`, `StoneSpectrum.instT2Space`, `StoneSpectrum.instZeroDimensionalSpace`, `StoneSpectrum.nonempty_iff_nontrivial`: the Stone spectrum and its Stone space topological structure.
- `StoneSpectrum.clopensOrderIso`, `StoneSpectrum.setEmbedding`, `StoneSpectrum.setEmbedding_injective`: Stone's algebraic clopen representation and power-set embedding.
- `TopologicalSpace.Clopens.comap`, `StoneSpectrum.comap`, `StoneSpectrum.surjective_comap_iff_injective`, `StoneSpectrum.injective_comap_iff_surjective`: contravariant clopen and spectral pullbacks and unconditional injective–surjective morphism duality.
- `StoneSpectrum.evalPoint`, `StoneSpectrum.evalContinuousMap`, `StoneSpectrum.evalHomeomorph`, `StoneSpectrum.exists_nontrivial_compact_not_totallyDisconnected_not_injective_evalPoint`: spatial Stone duality and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence of ultrafilters, prime filters, and maximal proper filters; Stone's representation theorem B ≃o Clopens(Ult(B)); injective–surjective morphism duality; and spatial duality X ≃ₜ Ult(Clopens(X)) for compact Hausdorff totally disconnected spaces. (9 declarations; Stone 1936)

**Sources**: [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Complete Atomic Boolean Algebras, Complete Congruences, and Categorical Tarski Duality

`PaperLib.Order.BooleanAlgebra.TarskiDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/TarskiDuality.lean) · 84 public theorems · 26 definitions · 1,091 lines

This module constructs the concrete category `CompAtBoolAlg` of complete atomic Boolean algebras and complete lattice homomorphisms, classifies complete Boolean congruences via kernel elements and principal ideals together with complete quotients, and establishes categorical Tarski duality `CompAtBoolAlg.{u}ᵒᵖ ≌ Type u` between complete atomic Boolean algebras and sets:

1. **Boolean preservation of `CompleteLatticeHom`**: Every `CompleteLatticeHom A B` between complete Boolean algebras preserves `ᶜ`, `\`, and `symmDiff` (`CompleteLatticeHom.map_compl`, `CompleteLatticeHom.map_sdiff`, `CompleteLatticeHom.map_symmDiff`).
2. **Bundled category `CompAtBoolAlg`**: Concrete category of `CompleteAtomicBooleanAlgebra`s with `CompleteLatticeHom` morphisms, `CompAtBoolAlg.Iso.mk`, and forgetful functors to `BoolAlg` and `CompleteLat`.
3. **Complete Boolean congruences and principal-ideal classification**: `CompleteBooleanCongruence` on any `CompleteBooleanAlgebra A` is completely determined by its kernel element `CompleteBooleanCongruence.kerElem`, yielding order isomorphisms with `A` (`CompleteBooleanCongruence.kerElemOrderIso`) and principal ideals (`CompleteBooleanCongruence.principalIdealOrderIso`), kernel congruences (`CompleteBooleanCongruence.ker`), complete (and complete atomic) Boolean quotients (`CompleteBooleanCongruence.Quotient`, `CompleteBooleanCongruence.mkHom`, `CompleteBooleanCongruence.lift`), and relativization order isomorphisms (`CompleteBooleanCongruence.quotientOrderIsoIic`).
4. **Categorical Tarski duality**: Left adjoints of complete lattice homomorphisms (`CompleteLatticeHom.leftAdjoint`, `CompleteLatticeHom.gc_leftAdjoint`) map atoms to atoms (`CompleteLatticeHom.isAtom_leftAdjoint`, `CompleteLatticeHom.atomPreimage`), assembling into the contravariant atom functor `CompAtBoolAlg.atomFunctor` and contravariant power-set functors `CompAtBoolAlg.powersetFunctorOp` and `CompAtBoolAlg.powersetFunctor`, whose unit `CompAtBoolAlg.tarskiUnitIso` and counit `CompAtBoolAlg.tarskiCounitIso` form the adjoint equivalence `CompAtBoolAlg.tarskiDualityEquivalence : CompAtBoolAlg.{u}ᵒᵖ ≌ Type u`.

**Main declarations**

- `CompleteLatticeHom.map_compl`, `CompleteLatticeHom.map_sdiff`, `CompleteLatticeHom.map_symmDiff`: Boolean preservation lemmas for `CompleteLatticeHom`.
- `Order.CompAtBoolAlg`, `Order.CompAtBoolAlg.Hom`, `Order.CompAtBoolAlg.ofHom`, `Order.CompAtBoolAlg.Iso.mk`, `Order.CompAtBoolAlg.instHasForgetToBoolAlg`, `Order.CompAtBoolAlg.instHasForgetToCompleteLat`: the category of complete atomic Boolean algebras.
- `Order.CompleteBooleanCongruence`, `Order.CompleteBooleanCongruence.kerElem`, `Order.CompleteBooleanCongruence.ofKerElem`, `Order.CompleteBooleanCongruence.kerElemOrderIso`, `Order.CompleteBooleanCongruence.principalIdealOrderIso`, `Order.CompleteBooleanCongruence.ker`, `Order.CompleteBooleanCongruence.Quotient`, `Order.CompleteBooleanCongruence.mkHom`, `Order.CompleteBooleanCongruence.lift`, `Order.CompleteBooleanCongruence.quotientOrderIsoIic`: complete Boolean congruences, principal-ideal classification, and complete quotients.
- `CompleteLatticeHom.leftAdjoint`, `CompleteLatticeHom.gc_leftAdjoint`, `CompleteLatticeHom.isAtom_leftAdjoint`, `CompleteLatticeHom.atomPreimage`: left adjoint and atom preimage of a complete lattice homomorphism.
- `Order.CompAtBoolAlg.atomFunctor`, `Order.CompAtBoolAlg.powersetFunctorOp`, `Order.CompAtBoolAlg.powersetFunctor`, `Set.singletonAtomEquiv`, `Order.CompAtBoolAlg.tarskiUnitIso`, `Order.CompAtBoolAlg.tarskiCounitIso`, `Order.CompAtBoolAlg.tarskiDualityEquivalence`, `Order.CompAtBoolAlg.tarskiDuality_setULiftBool_nontrivial`: categorical Tarski duality and nontrivial witness under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Complete-atomic power-set representation and complete-homomorphism duality via atom preimages. (2 declarations; Birkhoff 1937)
- *theorem, close match* — Bijection between complete congruences on a complete Boolean algebra and principal ideals (with quotient isomorphic to [⊥, cᶜ]) and preservation of atoms by lower adjoints of complete Boolean homomorphisms. (4 declarations; Givant & Halmos 2009)

**Sources**: [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; Johnstone 1982, *Stone Spaces*; Riehl 2017, *Category theory in context*


