# Pseudocomplemented

Area `PaperLib.Order.Pseudocomplemented` of DeepMind's PaperLib: 12 modules, 454 public theorems, 162 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 144 | Pseudocomplemented Posets, Lattices, and the Glivenko–Frink Boolean Skeleton |
| `Distributive` | 33 | Distributive $p$-Algebras, Morphisms, and Ribenboim's Equational Basis |
| `FreeAlgebra` | 26 | Free Distributive $p$-Algebras and Finite-Generator Combinatorial Duality |
| `FreePoset` | 38 | Combinatorial Dual Poset of Finitely Generated Free Distributive $p$-Algebras |
| `LeePoset` | 14 | Explicit Spectrum of `LeeAlgebra n` and Splitting Quasi-Identity Duality |
| `LeeVarieties` | 28 | Lee Algebras and Lee's Classification of Distributive $p$-Algebra Subvarieties |
| `OmegaSemilattice` | 29 | Preordered $\omega$-Complete Pseudocomplemented Semilattices |
| `PPMorphism` | 34 | Maximal Majorants, Dual $p$-Algebras, and $\mathrm{pp}$-Morphisms |
| `PriestleyDuality` | 20 | Prime Filter Spectrum and Finite Priestley Duality for Distributive $p$-Algebras |
| `SplittingQuasiIdentity` | 17 | Splitting Quasi-Identities $\mathbf{qb}_n$ and Quasivariety Closure |
| `Stone` | 41 | Stone Lattices, Dense Filters, and Pseudocomplemented Lattice Congruences |
| `Subvariety` | 30 | Classification of Distributive $p$-Algebra Subvarieties and Free Quasivarieties |

### Pseudocomplemented Posets, Lattices, and the Glivenko–Frink Boolean Skeleton

`PaperLib.Order.Pseudocomplemented.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/Basic.lean) · 144 public theorems · 27 definitions · 1,358 lines

This module develops both general pseudocomplemented posets `(P, ≤, ᶜ, ⊥)` satisfying `lowerBounds {x, y} = {⊥} ↔ y ≤ xᶜ` (without binary meets or joins) and general (not necessarily distributive or modular) pseudocomplemented lattices `(L, ⊔, ⊓, ᶜ, ⊥)` satisfying `x ⊓ y = ⊥ ↔ y ≤ xᶜ`, constructs the canonical bridge `ComplPseudocomplementedLattice.toPseudocomplementedPoset`, proves order-determination extensionality and the non-distributive pseudocomplement calculus (including `(x ⊔ y)ᶜ = xᶜ ⊓ yᶜ` and `(x ⊓ y)ᶜᶜ = xᶜᶜ ⊓ yᶜᶜ`), develops regular and dense elements alongside the Glivenko–Frink Boolean skeleton `Skeleton L`, and constructs the `PentagonN5` and `DiamondM3` separation witnesses, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.PseudocomplementedPoset`, `Order.PseudocomplementedPoset.ofIsGreatest`, `Prod.instPseudocomplementedPoset`, `Pi.instPseudocomplementedPoset`, `OrderIso.pseudocomplementedPoset`, `Order.PseudocomplementedPoset.toOrderTop`, `Order.PseudocomplementedPoset.toBoundedOrder`, `Order.PseudocomplementedPoset.IsRegular`, `Order.PseudocomplementedPoset.IsDense`: pseudocomplemented posets, constructions, bounds, regularity, and density.
- `ComplPseudocomplementedLattice`, `HeytingAlgebra.toComplPseudocomplementedLattice`, `BooleanAlgebra.toComplPseudocomplementedLattice`, `Prod.instComplPseudocomplementedLattice`, `Pi.instComplPseudocomplementedLattice`, `OrderIso.complPseudocomplementedLattice`, `ComplPseudocomplementedLattice.toPseudocomplementedPoset`, `ComplPseudocomplementedLattice.toOrderTop`, `ComplPseudocomplementedLattice.toBoundedOrder`, `ComplPseudocomplementedLattice.IsRegular`, `ComplPseudocomplementedLattice.IsDense`: pseudocomplemented lattices, Heyting/Boolean/product/isomorphism constructions, poset bridge, bounds, regularity, and density.
- `ComplPseudocomplementedLattice.Skeleton`, `ComplPseudocomplementedLattice.toSkeleton`, `ComplPseudocomplementedLattice.toSkeletonLatticeHom`, `ComplPseudocomplementedLattice.toBooleanAlgebraOfForallIsRegular`: the Glivenko–Frink Boolean skeleton, double-complement retraction, and Boolean characterization.
- `PentagonN5.complFun`, `PentagonN5.instCompl`, `PentagonN5.instComplPseudocomplementedLattice`, `PentagonN5.skeletonOrderIsoBoolProdBool`: pseudocomplemented structure on `PentagonN5` and explicit skeleton isomorphism with `Bool × Bool`.

**Main results**

- `Order.PseudocomplementedPoset.ext`, `Order.PseudocomplementedPoset.ext_of_toLE_eq`, `Order.PseudocomplementedPoset.isGreatest_compl`, `Order.PseudocomplementedPoset.lowerBounds_pair_eq_singleton_bot_iff_isGLB_bot`, `Order.PseudocomplementedPoset.le_compl_comm`, `Order.PseudocomplementedPoset.compl_compl_compl`, `Order.PseudocomplementedPoset.isRegular_and_isDense_iff`: order determination, calculus, and regular/dense characterizations on pseudocomplemented posets.
- `ComplPseudocomplementedLattice.ext`, `ComplPseudocomplementedLattice.ext_of_toLE_eq`, `ComplPseudocomplementedLattice.compl_sup_eq`, `ComplPseudocomplementedLattice.compl_inf_compl_compl`: order determination, De Morgan law, and double-complement meet multiplicativity on pseudocomplemented lattices.
- `ComplPseudocomplementedLattice.Skeleton.gi`, `ComplPseudocomplementedLattice.Skeleton.instBooleanAlgebra`, `ComplPseudocomplementedLattice.Skeleton.coe_sup_eq_compl_inf_compl`, `ComplPseudocomplementedLattice.Skeleton.orderIsoOfForallIsRegular`: Glivenko–Frink Boolean skeleton theorem and Galois insertion API.
- `PentagonN5.not_exists_heyting_himp`, `PentagonN5.not_isRegular_a`, `PentagonN5.isDense_iff_eq_top`, `DiamondM3.not_exists_pseudocomplement`, `ComplPseudocomplementedLattice.exists_not_isModularLattice`: separation between pseudocomplemented, Heyting, modular, and distributive lattices.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Halaš 1993](https://openalex.org/W6995884377), *Pseudocomplemented ordered sets*; [Chajda & Länger 2025](https://doi.org/10.1007/s00500-025-10924-1), *Filters and ideals in pseudocomplemented posets*; [Frink 1962](https://doi.org/10.1215/s0012-7094-62-02951-4), *Pseudo-complements in semi-lattices*


### Distributive $p$-Algebras, Morphisms, and Ribenboim's Equational Basis

`PaperLib.Order.Pseudocomplemented.Distributive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/Distributive.lean) · 33 public theorems · 34 definitions · 675 lines

Morphisms, first-order algebraic semantics, product compatibility, and Ribenboim's finite equational basis for distributive pseudocomplemented lattices (distributive $p$-algebras):

1. **Pseudocomplemented Lattice Morphisms (`ComplPseudocomplementedLattice.PAlgHom`, `ComplPseudocomplementedLattice.PAlgEquiv`)**: Bundled homomorphisms (`A →ₚ B`) and order-isomorphisms (`A ≃ₚ B`) preserving `⊔`, `⊓`, `⊥`, and `ᶜ`.
2. **First-Order Language and Ribenboim Variety (`FirstOrder.Language.pAlgVariety`)**: The algebraic language `pAlgLanguage`, structures `pAlgStructure A`, categorical equivalences with `PAlgHom` and `PAlgEquiv`, product compatibility (`Pi.pAlgStructure`), Ribenboim's equational basis `pAlgVariety`, and `models_pAlgVariety_iff`.

**Main declarations**

- `ComplPseudocomplementedLattice.PAlgHom`, `ComplPseudocomplementedLattice.PAlgEquiv`, `ComplPseudocomplementedLattice.PAlgHom.languageHomEquiv`, `ComplPseudocomplementedLattice.PAlgEquiv.languageEquivEquiv`, `Pi.pAlgStructure`
- `FirstOrder.Language.PAlgFunc`, `FirstOrder.Language.pAlgLanguage`, `FirstOrder.Language.pAlgStructure`, `FirstOrder.Language.pAlgStructure_pi_eq`, `FirstOrder.Language.PAlgEquationalAxiom`, `FirstOrder.Language.instFintypePAlgEquationalAxiom`, `FirstOrder.Language.pAlgVariety`, `FirstOrder.Language.models_pAlgVariety_of_complPseudocomplementedLattice`, `FirstOrder.Language.pAlgVariety.toComplPseudocomplementedLattice`, `FirstOrder.Language.pAlgVariety.toOrderTop`, `FirstOrder.Language.pAlgVariety.toIsDistribLattice`, `FirstOrder.Language.models_pAlgVariety_iff`

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Grätzer 2003](https://zbmath.org/?q=an%3A1152.06300), *General lattice theory*; [Ribenboim 1949](https://zbmath.org/?q=an%3A0040.01003), *Characterization of the sup-complement in a distributive lattice with last element*


### Free Distributive $p$-Algebras and Finite-Generator Combinatorial Duality

`PaperLib.Order.Pseudocomplemented.FreeAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/FreeAlgebra.lean) · 26 public theorems · 16 definitions · 1,031 lines

Canonical free algebras in the Lee varieties $\mathsf{Pa}_m$ (`FirstOrder.Language.leeFreeAlgebra`) and in the variety $\mathsf{Pa}$ of all distributive $p$-algebras (`FirstOrder.Language.freePAlgebra`), finite-variable factorization of homomorphisms out of finite structures into quasivariety free objects, and explicit $p$-algebra isomorphisms between finitely generated free algebras and the dual upper-set algebras of `FreePAlgebraPoset`:

1. **Poset Width Bound for Lee Varieties (`UpperSet.models_leeVariety_of_card_maxAboveFinset_le`)**: Whenever a finite partial order `X` satisfies `(Order.maxAboveFinset x).card ≤ m` for `1 ≤ m`, `(UpperSet X)ᵒᵈ` models `leeVariety m`.
2. **Combinatorial Dual Generators (`ComplPseudocomplementedLattice.FreePAlgebraPoset.genDual`)**: `(UpperSet (ComplPseudocomplementedLattice.FreePAlgebraPoset m k))ᵒᵈ` models `leeVariety m` for every `m, k : ℕ` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.dual_models_leeVariety`) and is generated as a `pAlgLanguage`-algebra by the $k$-element family `ComplPseudocomplementedLattice.FreePAlgebraPoset.genDual m k` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.evalHom_genDual_surjective`).
3. **Free Algebras, Finite-Variable Factorization, and Combinatorial Duality**: Finite-variable factorization (`FirstOrder.Language.Quasivariety.exists_fin_factorization_of_finite`) on `Quasivariety.freeObj`, universe-polymorphic free algebras `leeFreeAlgebra` and `freePAlgebra` (with comparison `leeFreeAlgebraEquivFreeAlgebra` to `FreeAlgebra`), and the finite-generator duality equivalences `leeFreeFinEquiv` and `freePAlgFinEquiv`.

**Main declarations**

- `UpperSet.models_leeVariety_of_card_maxAboveFinset_le`
- `ComplPseudocomplementedLattice.FreePAlgebraPoset.genDual`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.genDual_def`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.mem_genDual_iff`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.dual_models_leeVariety`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.evalHom_genDual_surjective`
- `FirstOrder.Language.Quasivariety.exists_fin_factorization_of_finite`
- `FirstOrder.Language.leeFreeAlgebra`, `FirstOrder.Language.leeFreeVar`, `FirstOrder.Language.leeFreeLift`, `FirstOrder.Language.leeFreeAlgebraEquivFreeObj`, `FirstOrder.Language.leeFreeAlgebraEquivFreeAlgebra`
- `FirstOrder.Language.freePAlgebra`, `FirstOrder.Language.freePAlgVar`, `FirstOrder.Language.freePAlgLift`, `FirstOrder.Language.freePAlgebraEquivFreeObj`
- `FirstOrder.Language.leeFreeFinEquiv`, `FirstOrder.Language.leeFreeFinEquiv_leeFreeVar`, `FirstOrder.Language.freePAlgFinEquiv`, `FirstOrder.Language.freePAlgFinEquiv_freePAlgVar`

**Sources**: [Lee 1970](https://doi.org/10.4153/cjm-1970-101-4), *Equational Classes of Distributive Pseudo-Complemented Lattices*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1016/j.apal.2025.103610), *Free p-algebras revisited: An algebraic investigation of implication-free intuitionism*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*


### Combinatorial Dual Poset of Finitely Generated Free Distributive $p$-Algebras

`PaperLib.Order.Pseudocomplemented.FreePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/FreePoset.lean) · 38 public theorems · 5 definitions · 527 lines

The finite combinatorial dual poset `ComplPseudocomplementedLattice.FreePAlgebraPoset m k` representing the prime filter spectrum $\delta(\mathbf{F}_m(k))$ of the $k$-generated free algebra in the $m$-th Lee variety $\mathsf{Pa}_m$, together with the combinatorial properties of Kowalski–Słomczyńska (2025), Lemma 2.5:

1. **Poset Carrier (`ComplPseudocomplementedLattice.FreePAlgebraPoset m k`)**: Pairs `(vals, gens)` where `vals : Finset (Fin k → Bool)` is a nonempty set of Boolean valuations of cardinality at most `max m 1` and `gens : Finset (Fin k)` is a subset of generators forced true on every valuation in `vals` (all such generators when `m = 0`), ordered by reverse inclusion on `vals` and inclusion on `gens`.
2. **Maximal Elements and Maximal Majorants (`ComplPseudocomplementedLattice.FreePAlgebraPoset.ofVal`)**: Characterization of maximality (`ComplPseudocomplementedLattice.FreePAlgebraPoset.isMax_iff`), computation of `Order.maxFinset` and `Order.maxAboveFinset` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxFinset`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset`), and explicit order-antichain equivalence at `m = 0` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.card_freePAlgebraPoset_zero`).
3. **Kowalski–Słomczyńska Lemma 2.5**: Size bounds `1 ≤ (Order.maxAboveFinset p).card ≤ max m 1` and `(Order.maxAboveFinset p).card ≤ 2 ^ k` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.one_le_card_maxAboveFinset`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_le_max`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_le_pow`), collapse to `1` for `m ≤ 1` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_eq_one_of_le_one`), and realization of every nonempty subset of maximal elements of cardinality at most `m` (for `m ≥ 1`) as `Order.maxAboveFinset z` (`ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAboveFinset_eq`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAbove_eq_pair`).

**Main declarations**

- `ComplPseudocomplementedLattice.FreePAlgebraPoset`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.ext`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.instDecidableEq`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.instLE`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.le_iff`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.instDecidableLE`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.instPartialOrder`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.instFintype`
- `ComplPseudocomplementedLattice.FreePAlgebraPoset.ofVal`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.ofVal_injective`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.le_ofVal_iff`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.ofVal_le_iff`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.isMax_iff`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.maxFinset_eq_image`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxFinset`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.maxAbove_eq_image`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.maxAboveFinset_eq_image`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset`
- `ComplPseudocomplementedLattice.FreePAlgebraPoset.one_le_card_maxAboveFinset`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_le_max`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_le`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_eq_one_of_le_one`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.card_maxAboveFinset_le_pow`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.ofVals`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAboveFinset_eq`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAbove_eq`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAboveFinset_eq_of_le_max`, `ComplPseudocomplementedLattice.FreePAlgebraPoset.exists_maxAbove_eq_pair`

**Sources**: [Kowalski & Słomczyńska 2025](https://doi.org/10.1016/j.apal.2025.103610), *Free p-algebras revisited: An algebraic investigation of implication-free intuitionism*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*


### Explicit Spectrum of `LeeAlgebra n` and Splitting Quasi-Identity Duality

`PaperLib.Order.Pseudocomplemented.LeePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/LeePoset.lean) · 14 public theorems · 6 definitions · 398 lines

The $(n + 1)$-element dual poset `ComplPseudocomplementedLattice.LeePoset n` ($\mathbf{1} \oplus \overline{\mathbf{n}}$) of `ComplPseudocomplementedLattice.LeeAlgebra n`, the explicit order isomorphism `ComplPseudocomplementedLattice.LeeAlgebra.spectrumOrderIso n`, the $p$-algebra isomorphism `ComplPseudocomplementedLattice.LeeAlgebra.dualLeePosetEquiv n`, and Kowalski–Słomczyńska Lemma 2.3 (`FirstOrder.Language.holds_splittingQuasiIdentity_iff_not_exists_surjective_ppMorphism`).

**Main declarations**

- `ComplPseudocomplementedLattice.LeePoset`, `ComplPseudocomplementedLattice.LeePoset.instLE`, `ComplPseudocomplementedLattice.LeePoset.instDecidableLE`, `ComplPseudocomplementedLattice.LeePoset.instPartialOrder`, `ComplPseudocomplementedLattice.LeePoset.instFintype`, `ComplPseudocomplementedLattice.LeePoset.card_leePoset`, `ComplPseudocomplementedLattice.LeePoset.isMax_atom`, `ComplPseudocomplementedLattice.LeePoset.not_isMax_bot`, `ComplPseudocomplementedLattice.LeePoset.maxAbove_atom`, `ComplPseudocomplementedLattice.LeePoset.maxAbove_bot`, `ComplPseudocomplementedLattice.LeePoset.card_maxAboveFinset_leePoset`
- `ComplPseudocomplementedLattice.LeeAlgebra.primeOfLeePoset`, `ComplPseudocomplementedLattice.LeeAlgebra.spectrumOrderIso`, `ComplPseudocomplementedLattice.LeeAlgebra.dualLeePosetEquiv`, `FirstOrder.Language.holds_splittingQuasiIdentity_iff_not_exists_surjective_ppMorphism`

**Sources**: [Lee 1970](https://doi.org/10.4153/cjm-1970-101-4), *Equational Classes of Distributive Pseudo-Complemented Lattices*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*


### Lee Algebras and Lee's Classification of Distributive $p$-Algebra Subvarieties

`PaperLib.Order.Pseudocomplemented.LeeVarieties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/LeeVarieties.lean) · 28 public theorems · 11 definitions · 905 lines

Lee algebras $\overline{\mathbf{B}}_n$ and Lee's equational representation theorem for the chain of varieties $\mathsf{Pa}_n$ of distributive pseudocomplemented lattices (distributive $p$-algebras):

1. **Lee Algebras $\overline{\mathbf{B}}_n$ (`ComplPseudocomplementedLattice.LeeAlgebra`)**: The finite distributive $p$-algebras `LeeAlgebra n := WithTop (Finset (Fin n))` (isomorphic to $\mathbf{2}^n \oplus \mathbf{1}$ for $n \ge 1$ and $\mathbf{2}$ for $n = 0$), with canonical embeddings `LeeAlgebra.embedOfLE` for $m \le n$.
2. **Lee Varieties $\mathsf{Pa}_n$ and Lee's Theorem (`FirstOrder.Language.leeVariety`)**: Lee's identities `leeEquation n`, varieties `leeVariety n`, bundled classes `leeVarietyClass n`, satisfaction for $m \le n$ (`leeAlgebra_satisfies_leeEquation_of_le`), refutation for $m < n$ (`not_leeAlgebra_satisfies_leeEquation_of_lt`), and **Lee's Theorem** (`models_leeVariety_iff_mem_classS_classP`, `models_leeVariety_iff_mem_classHSP`, and universe-polymorphic `models_leeVariety_iff_mem_classS_classP_ulift`, `models_leeVariety_iff_mem_classHSP_ulift`).

**Main declarations**

- `ComplPseudocomplementedLattice.LeeAlgebra`, `ComplPseudocomplementedLattice.LeeAlgebra.ofFinset`, `ComplPseudocomplementedLattice.LeeAlgebra.embedOfLE`, `ComplPseudocomplementedLattice.LeeAlgebra.card_leeAlgebra`
- `FirstOrder.Language.leeEquationSucc`, `FirstOrder.Language.leeEquation`, `FirstOrder.Language.leeVariety`, `FirstOrder.Language.leeVarietyClass`, `FirstOrder.Language.leeAlgebra_satisfies_leeEquation_of_le`, `FirstOrder.Language.leeAlgebra_models_leeVariety`, `FirstOrder.Language.not_leeAlgebra_satisfies_leeEquation_of_lt`, `FirstOrder.Language.models_leeVariety_iff_mem_classS_classP`, `FirstOrder.Language.models_leeVariety_iff_mem_classHSP`

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Lee 1970](https://doi.org/10.4153/cjm-1970-101-4), *Equational Classes of Distributive Pseudo-Complemented Lattices*


### Preordered $\omega$-Complete Pseudocomplemented Semilattices

`PaperLib.Order.Pseudocomplemented.OmegaSemilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/OmegaSemilattice.lean) · 29 public theorems · 19 definitions · 504 lines

This module formalizes preordered meet-semilattices, $\omega$-complete pseudocomplemented semilattices (where binary meets, countable infima, and pseudocomplements are specified up to antisymmetrization equivalence `AntisymmRel (· ≤ ·)`), their homomorphisms and equivalences, the induced `ComplPseudocomplementedLattice` structure on the poset quotient `Antisymmetrization M (· ≤ ·)`, product constructions, and canonical embeddings from complete Heyting algebras (`Order.Frame`) and complete Boolean algebras.

**Main declarations**

- `Order.PreorderSemilatticeInf`: preordered sets with binary meets satisfying `x ≤ a ⊓ b ↔ x ≤ a ∧ x ≤ b`.
- `Order.OmegaPseudocomplementedSemilattice`: preordered meet-semilattices equipped with pseudocomplement `ᶜ` (`x ≤ aᶜ ↔ IsBot (a ⊓ x)`) and countable infima `Order.omegaInf`.
- `Order.OmegaSemilatticeHom`, `Order.OmegaSemilatticeIso`: homomorphisms preserving equivalence, binary meets, pseudocomplements, and countable infima, together with induced monotonicity and isomorphisms up to `AntisymmRel (· ≤ ·)`.
- `Order.OmegaPseudocomplementedSemilattice.quotientSemilatticeInf`, `Order.OmegaPseudocomplementedSemilattice.quotientComplPseudocomplementedLattice`, `Order.OmegaSemilatticeIso.toAntisymmetrizationOrderIso`: poset-quotient bridge to `Antisymmetrization M (· ≤ ·)` and `ComplPseudocomplementedLattice`.
- `CompleteBooleanAlgebra.toOmegaPseudocomplementedSemilattice`, `Order.Frame.toOmegaPseudocomplementedSemilattice`, `Prod.omegaPseudocomplementedSemilattice`: canonical structures on complete Boolean algebras, frames, and direct products.

**Sources**: [Lorenzen 1951](https://doi.org/10.2307/2266681), *Algebraische und logistische Untersuchungen über freie Verbände*; [Frink 1962](https://doi.org/10.1215/s0012-7094-62-02951-4), *Pseudo-complements in semi-lattices*


### Maximal Majorants, Dual $p$-Algebras, and $\mathrm{pp}$-Morphisms

`PaperLib.Order.Pseudocomplemented.PPMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/PPMorphism.lean) · 34 public theorems · 16 definitions · 617 lines

Maximal majorant operators `Order.maxSet` and `Order.maxAbove`, the canonical distributive $p$-algebra structure on inclusion-ordered upper sets `(UpperSet X)ᵒᵈ`, and pseudocomplement-preserving order morphisms (`ComplPseudocomplementedLattice.PPMorphism`, `X →ₚₚ Y`):

1. **Maximal Elements and Maximal Majorants (`Order.maxSet`, `Order.maxAbove`)**: Global maxima `Order.maxSet X`, maximal majorants `Order.maxAbove x`, antitonicity, singleton collapse at maximal points, existence of maximal majorants in finite posets (`Order.exists_le_isMax`, `Order.maxAbove_nonempty`), computable finset counterparts (`Order.maxFinset`, `Order.maxAboveFinset`), and disjoint-union formulas (`Order.isMax_sigma_iff`, `Order.maxAbove_sigma`).
2. **Dual $p$-Algebra on `(UpperSet X)ᵒᵈ`**: Inclusion-ordered upper sets `(UpperSet X)ᵒᵈ` equipped with `UpperSet.instCompl` and `UpperSet.instComplPseudocomplementedLattice`, modeling `pAlgVariety` (`UpperSet.models_pAlgVariety`), with finite poset identities `UpperSet.mem_dual_compl_iff_disjoint_maxAbove`, `UpperSet.mem_dual_compl_compl_iff_maxAbove_subset`, and `UpperSet.sigmaEquiv`.
3. **$\mathrm{pp}$-Morphisms (`ComplPseudocomplementedLattice.PPMorphism`, `X →ₚₚ Y`)**: Order-preserving maps commuting with `Order.maxAbove`, contravariant dual homomorphisms `ComplPseudocomplementedLattice.PPMorphism.dualHom` on finite posets, injectivity from surjectivity (`ComplPseudocomplementedLattice.PPMorphism.dualHom_injective_of_surjective`), and the converse `ComplPseudocomplementedLattice.PPMorphism.ofDualHom`.

**Main declarations**

- `Order.maxSet`, `Order.maxSet_def`, `Order.mem_maxSet_iff`, `Order.maxAbove`, `Order.maxAbove_def`, `Order.mem_maxAbove_iff`, `Order.maxAbove_anti`, `Order.mem_maxAbove_self_iff`, `Order.eq_of_mem_maxAbove`, `Order.maxAbove_eq_singleton`, `Order.exists_le_isMax`, `Order.maxAbove_nonempty`, `Order.maxFinset`, `Order.coe_maxFinset`, `Order.mem_maxFinset`, `Order.maxAboveFinset`, `Order.coe_maxAboveFinset`, `Order.mem_maxAboveFinset`, `Order.isMax_sigma_iff`, `Order.maxAbove_sigma`
- `UpperSet.instCompl`, `UpperSet.dual_compl_def`, `UpperSet.mem_dual_compl_iff`, `UpperSet.instComplPseudocomplementedLattice`, `UpperSet.instPAlgStructure`, `UpperSet.models_pAlgVariety`, `UpperSet.instFinite`, `UpperSet.mem_dual_compl_iff_disjoint_maxAbove`, `UpperSet.mem_dual_compl_compl_iff_maxAbove_subset`, `UpperSet.sigmaEquiv`, `UpperSet.sigmaEquiv_apply`, `UpperSet.sigmaEquiv_symm_apply`, `UpperSet.comapHom`, `UpperSet.mem_comapHom_iff`
- `ComplPseudocomplementedLattice.PPMorphism`, `ComplPseudocomplementedLattice.PPMorphism.instFunLike`, `ComplPseudocomplementedLattice.PPMorphism.instOrderHomClass`, `ComplPseudocomplementedLattice.PPMorphism.ext`, `ComplPseudocomplementedLattice.PPMorphism.map_maxAbove`, `ComplPseudocomplementedLattice.PPMorphism.map_isMax`, `ComplPseudocomplementedLattice.PPMorphism.id`, `ComplPseudocomplementedLattice.PPMorphism.id_apply`, `ComplPseudocomplementedLattice.PPMorphism.comp`, `ComplPseudocomplementedLattice.PPMorphism.comp_apply`, `ComplPseudocomplementedLattice.PPMorphism.ofOrderIso`, `ComplPseudocomplementedLattice.PPMorphism.ofOrderIso_apply`, `ComplPseudocomplementedLattice.PPMorphism.dualHom`, `ComplPseudocomplementedLattice.PPMorphism.dualHom_apply`, `ComplPseudocomplementedLattice.PPMorphism.dualHom_injective_of_surjective`, `ComplPseudocomplementedLattice.PPMorphism.ofDualHom`, `ComplPseudocomplementedLattice.PPMorphism.ofDualHom_apply`

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*


### Prime Filter Spectrum and Finite Priestley Duality for Distributive $p$-Algebras

`PaperLib.Order.Pseudocomplemented.PriestleyDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/PriestleyDuality.lean) · 20 public theorems · 6 definitions · 617 lines

Prime filter spectra `ComplPseudocomplementedLattice.PrimeFilterSpectrum A`, Birkhoff–Stone prime filter separation (`ComplPseudocomplementedLattice.PrimeFilterSpectrum.exists_mem_notMem`), maximal prime filter characterizations (`ComplPseudocomplementedLattice.PrimeFilterSpectrum.isMax_iff_mem_or_compl_mem`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.exists_le_isMax`), contravariant functoriality `ComplPseudocomplementedLattice.PrimeFilterSpectrum.comap`, finite Priestley representation (`UpperSet.evalIso`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.evalEquiv`), and Kowalski–Słomczyńska Lemma 1.7 (`ComplPseudocomplementedLattice.PPMorphism.exists_surjective_sigma_of_injective`, `ComplPseudocomplementedLattice.PPMorphism.exists_surjective_sigma_of_embedding`).

**Main declarations**

- `ComplPseudocomplementedLattice.PrimeFilterSpectrum`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.instSetLike`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.instPartialOrder`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.ext`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.le_iff_subset`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.mem_of_le`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.inf_mem_iff`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.sup_mem_iff`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.bot_notMem`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.top_mem`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.instFinite`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.exists_mem_notMem`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.isMax_iff_mem_or_compl_mem`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.exists_le_isMax`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.comap`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.mem_comap_iff`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.comap_surjective_of_injective`
- `UpperSet.evalIso`, `UpperSet.mem_evalIso_apply`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.evalEquiv`, `ComplPseudocomplementedLattice.PrimeFilterSpectrum.mem_evalEquiv_apply`, `ComplPseudocomplementedLattice.PPMorphism.exists_surjective_of_injective_dualHom`, `ComplPseudocomplementedLattice.PPMorphism.exists_surjective_sigma_of_injective`, `ComplPseudocomplementedLattice.PPMorphism.exists_surjective_sigma_of_embedding`

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*


### Splitting Quasi-Identities $\mathbf{qb}_n$ and Quasivariety Closure

`PaperLib.Order.Pseudocomplemented.SplittingQuasiIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/SplittingQuasiIdentity.lean) · 17 public theorems · 5 definitions · 415 lines

Splitting quasi-identities `splittingQuasiIdentity n`, subquasivarieties `paMinus n`, Jankov-style splitting equivalence (`not_holds_splittingQuasiIdentity_iff_exists_embedding`), semantic quasivariety closure (`quasivarietyClosure`, `quasivarietyOf`), Mal'cev's finite-algebra $\mathbf{ISP}_{\mathrm{fin}}$ lemma (`exists_finite_pi_embedding_of_models_quasivarietyOf`), and strict monotonicity of the Lee variety chain (`strictMono_leeVarietyClass`).

**Main declarations**

- `FirstOrder.Language.splittingQuasiIdentity`, `FirstOrder.Language.qbQuasivariety`, `FirstOrder.Language.paMinus`, `FirstOrder.Language.holds_splittingQuasiIdentity_iff`, `FirstOrder.Language.not_holds_splittingQuasiIdentity_iff_exists_embedding`
- `FirstOrder.Language.quasivarietyClosure`, `FirstOrder.Language.quasivarietyOf`, `FirstOrder.Language.holds_of_mem_classISP`, `FirstOrder.Language.exists_finite_pi_embedding_of_models_quasivarietyOf`, `FirstOrder.Language.leeAlgebra_holds_splittingQuasiIdentity_of_lt`, `FirstOrder.Language.not_leeAlgebra_holds_splittingQuasiIdentity`, `FirstOrder.Language.leeAlgebra_models_qb3_of_lt`, `FirstOrder.Language.strictMono_leeVarietyClass`, `FirstOrder.Language.leeVariety_strictMono`

**Sources**: [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*; [Mal'cev 1973](https://doi.org/10.1007/978-3-642-65374-2), *Algebraic Systems*


### Stone Lattices, Dense Filters, and Pseudocomplemented Lattice Congruences

`PaperLib.Order.Pseudocomplemented.Stone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/Stone.lean) · 41 public theorems · 6 definitions · 622 lines

This module develops Stone lattices (`PaperLib.IsStoneLattice`) as bounded distributive pseudocomplemented lattices satisfying the Stone identity $x^* \sqcup x^{**} = \top$, establishes the Stone–De Morgan law $(x \sqcap y)^* = x^* \sqcup y^*$ and double-complement join distributivity $(x \sqcup y)^{**} = x^{**} \sqcup y^{**}$, constructs the canonical dense-element filter (`PaperLib.ComplPseudocomplementedLattice.denseFilter`), proves equational characterizations of Stone lattices via implication operations (`PaperLib.ComplPseudocomplementedLattice.ofImp`, `PaperLib.IsStoneLattice.ofImp`, `PaperLib.IsStoneLattice.exists_isStoneLattice_compl_eq_imp_bot_iff`), defines congruences of pseudocomplemented lattices (`PaperLib.PseudocomplementedLatticeCon`) together with their complete lattice structure, and provides finite separation witnesses, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ComplPseudocomplementedLattice.inf_compl_inf_eq_self`, `PaperLib.ComplPseudocomplementedLattice.inf_compl_inf_eq`, `PaperLib.ComplPseudocomplementedLattice.denseElements`, `PaperLib.ComplPseudocomplementedLattice.denseFilter`: non-distributive absorption identities $a \sqcap (a^* \sqcap b)^* = a$ and $x \sqcap (x \sqcap y)^* = x \sqcap y^*$, and the canonical filter of dense elements.
- `PaperLib.IsStoneLattice`, `PaperLib.IsStoneLattice.compl_inf_eq`, `PaperLib.IsStoneLattice.compl_compl_sup_eq`, `PaperLib.BooleanAlgebra.isStoneLattice`, `PaperLib.IsStoneLattice.of_total`, `PaperLib.Prod.instIsStoneLattice`, `PaperLib.Pi.instIsStoneLattice`, `PaperLib.OrderIso.isStoneLattice`: Stone lattice typeclass, Stone–De Morgan and double-complement join identities, canonical instances, and closure under products and order isomorphisms.
- `PaperLib.ComplPseudocomplementedLattice.ofImp`, `PaperLib.IsStoneLattice.ofImp`, `PaperLib.IsStoneLattice.imp_identities`, `PaperLib.IsStoneLattice.exists_isStoneLattice_compl_eq_imp_bot_iff`: equational characterization of Stone lattices via a binary implication operation on a bounded distributive lattice.
- `PaperLib.PseudocomplementedLatticeCon`, `PaperLib.PseudocomplementedLatticeCon.instCompleteLattice`, `PaperLib.PseudocomplementedLatticeCon.oneClass`: congruences of pseudocomplemented lattices and their complete lattice structure.
- `PaperLib.WithTop.instComplPseudocomplementedLattice`, `PaperLib.ComplPseudocomplementedLattice.exists_nonBoolean_stone`, `PaperLib.ComplPseudocomplementedLattice.exists_distrib_not_stone`, `PaperLib.PentagonN5.forall_compl_sup_compl_compl`: separation witnesses between Boolean algebras, Stone lattices, distributive pseudocomplemented lattices, and non-distributive lattices satisfying the Stone identity.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Balbes & Horn 1970](https://doi.org/10.1215/s0012-7094-70-03768-3), *Stone lattices*; [Cornish 1973](https://doi.org/10.1017/s0004972700042404), *Congruences on distributive pseudocomplemented lattices*


### Classification of Distributive $p$-Algebra Subvarieties and Free Quasivarieties

`PaperLib.Order.Pseudocomplemented.Subvariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Pseudocomplemented/Subvariety.lean) · 30 public theorems · 11 definitions · 923 lines

Lee's subvariety classification for distributive pseudocomplemented lattices, local finiteness of $\mathsf{Pa}$, characterization of finite subdirectly irreducible distributive $p$-algebras, positivity of $\mathbf{qb}_n$ ($n \ge 3$) on all relatively free distributive $p$-algebras, and finite-product reduction for finite algebras in $Q(\mathcal{F})$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ambient Variety `pAlgClass`, Trivial Subvariety `trivialPAlgClass`, and Local Finiteness**: The variety `pAlgClass` is finitely based and locally finite (`isLocallyFiniteClass_pAlgClass`), and its least subvariety is `trivialPAlgClass` (`mem_trivialPAlgClass_iff`).
2. **Finite Subdirectly Irreducible Algebras and Lee's Classification**: Every finite partial order `X` with `(UpperSet X)ᵒᵈ` subdirectly irreducible is order-isomorphic to `LeePoset n` (`PaperLib.UpperSet.exists_orderIso_leePoset_of_isSubdirectlyIrreducible`), every finite subdirectly irreducible distributive $p$-algebra is isomorphic to `LeeAlgebra n` (`PaperLib.FirstOrder.Language.exists_equiv_leeAlgebra_of_isSubdirectlyIrreducible`), and every equational subvariety of `pAlgClass` is `trivialPAlgClass`, `leeVarietyClass n`, or `pAlgClass` (`PaperLib.FirstOrder.Language.lee_subvariety_classification`).
3. **Free Algebras, $\mathrm{Mod}(\mathbf{qb}_n)$ ($n \ge 3$), and Finite-Product Reduction**: Universal identification `PaperLib.FirstOrder.Language.freePAlgebraEquivFreeAlgebra` between `freePAlgebra X` and `FreeAlgebra pAlgClass X`, satisfaction of `splittingQuasiIdentity n` for `3 ≤ n` across all relatively free distributive $p$-algebras (`PaperLib.FirstOrder.Language.leeFreeAlgebra_holds_splittingQuasiIdentity`, `PaperLib.FirstOrder.Language.freePAlgebra_holds_splittingQuasiIdentity`, `PaperLib.FirstOrder.Language.relFreePAlgebraClass_models_qbQuasivariety`), and finite-product factorization into `FreePAlgebraPoset` duals (`PaperLib.FirstOrder.Language.exists_finite_pi_embedding_freePAlgebraPoset_of_models_relFree`).

**Main declarations**

- `PaperLib.FirstOrder.Language.pAlgClass`, `PaperLib.FirstOrder.Language.trivialPAlgEquation`, `PaperLib.FirstOrder.Language.trivialPAlgVariety`, `PaperLib.FirstOrder.Language.trivialPAlgClass`, `PaperLib.FirstOrder.Language.isLocallyFiniteClass_pAlgClass`
- `PaperLib.UpperSet.exists_orderIso_leePoset_of_isSubdirectlyIrreducible`, `PaperLib.FirstOrder.Language.exists_equiv_leeAlgebra_of_isSubdirectlyIrreducible`, `PaperLib.FirstOrder.Language.lee_subvariety_classification`
- `PaperLib.FirstOrder.Language.freePAlgebraEquivFreeAlgebra`, `PaperLib.FirstOrder.Language.not_exists_surjective_ppMorphism_freePAlgebraPoset_leePoset`, `PaperLib.FirstOrder.Language.leeFreeAlgebra_holds_splittingQuasiIdentity`, `PaperLib.FirstOrder.Language.freePAlgebra_holds_splittingQuasiIdentity`, `PaperLib.FirstOrder.Language.relFreePAlgebraClass`, `PaperLib.FirstOrder.Language.exists_finite_pi_embedding_freePAlgebraPoset_of_models_relFree`, `PaperLib.FirstOrder.Language.relFreePAlgebraClass_models_qbQuasivariety`, `PaperLib.FirstOrder.Language.models_qbQuasivariety_of_models_relFreePAlgebraClass`, `PaperLib.FirstOrder.Language.models_paMinus_of_models_leeFreeAlgebra`

**Sources**: [Lee 1970](https://doi.org/10.4153/cjm-1970-101-4), *Equational Classes of Distributive Pseudo-Complemented Lattices*; [Lakser 1971](https://doi.org/10.1090/s0002-9947-1971-0274358-7), *The Structure of Pseudocomplemented Distributive Lattices. I: Subdirect Decomposition*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1016/j.apal.2025.103610), *Free p-algebras revisited: An algebraic investigation of implication-free intuitionism*; [Kowalski & Słomczyńska 2025](https://doi.org/10.1007/s11225-025-10187-9), *Quasivarieties of p-Algebras: Some New Results*


