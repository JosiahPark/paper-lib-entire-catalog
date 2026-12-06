# Property Tau

Area `PaperLib.GroupTheory.PropertyTau` of DeepMind's PaperLib: 4 modules, 150 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 41 | Lubotzky's Property `(τ)` for Discrete Groups |
| `Family` | 66 | Property `(τ)` with Respect to a Subgroup Family, Unitary Induction, and Sanov's Theorem |
| `SL3ProjectivePlane` | 26 | Projective Plane Representations of `SL(3, ℤ)` and Elementary Transvection Generation |
| `SLZ` | 17 | Congruence Property `(τ)` for `SL(ι, ℤ)` and Arithmetic Expander Corollaries |

### Lubotzky's Property `(τ)` for Discrete Groups

`PaperLib.GroupTheory.PropertyTau.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PropertyTau/Basic.lean) · 41 public theorems · 4 definitions · 1,048 lines

This file introduces Lubotzky's property `(τ)` for discrete groups in the unitary representation and spectral-gap framework of `TauCeti.GroupTheory.PropertyT` and `TauCeti.RepresentationTheory.Continuous.SpectralGap`.

**Main declarations**

- `ContRepresentation.FactorsThroughFiniteQuotient`: predicate that a continuous representation factors through a finite quotient of `G`.
- `ContRepresentation.factorsThroughFiniteQuotient_iff_ker_finiteIndex`: characterization via finite index of the representation kernel.
- `ContRepresentation.ofPerm`: unitary permutation representation on `EuclideanSpace ℂ α` induced by a homomorphism `φ : G →* Equiv.Perm α`.
- `Group.IsTauPair`, `Group.HasPropertyTau`: `(τ)`-pairs and Lubotzky's property `(τ)`.
- `Group.IsTauPair.norm_sq_le`: universe-independent and completeness-free quadratic lower bound via finite-dimensional cyclic reduction.
- `Group.IsTauPair.schreier_spectral_gap_of_fintype`, `Group.IsTauPair.schreier_spectral_gap_sub_avg_of_fintype`, `Group.IsTauPair.schreier_spectral_gap`, `Group.IsTauPair.schreier_spectral_gap_sub_avg`: uniform $L^2$ Poincaré / spectral-gap inequalities on finite transitive `G`-sets and Schreier graphs.
- `Group.IsTauPair.schreier_cut_expansion_sdiff`, `Group.IsTauPair.schreier_cut_expansion_symmDiff`, `Group.IsTauPair.schreier_cheeger_expansion`: combinatorial `{0, 1}` cut and Cheeger edge-boundary expansion inequalities on finite transitive `G`-sets.
- `Group.HasPropertyTau.exists_isTauPair_of_closure_eq_top`: generating-set invariance of property `(τ)`.
- `Subgroup.IsKazhdanPair.isTauPair`, `Subgroup.RelativePropertyT.hasPropertyTau`: Kazhdan's property `(T)` implies Lubotzky's property `(τ)`.
- `Group.hasPropertyTau_of_finite`, `Group.HasPropertyTau.of_surjective`, `MulEquiv.hasPropertyTau_iff`: finiteness, quotient permanence, and isomorphism invariance.
- `Group.hasPropertyTau_multiplicative_zmod_two`, `Group.hasPropertyTau_perm_fin_three`, `Group.not_hasPropertyTau_multiplicative_int`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.PropertyTau.Basic` covering lubotzky's property (tau) for discrete groups via unitary representations factoring through finite quotients, (tau)-pairs, Schreier spectral gap, and cut expansion. (41 declarations; Lubotzky 1994; Bekka, de la Harpe & Valette 2008; Kassabov & Nikolov 2006)

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Kassabov & Nikolov 2006](https://doi.org/10.1007/s00222-005-0498-0), *Universal lattices and property tau*


### Property `(τ)` with Respect to a Subgroup Family, Unitary Induction, and Sanov's Theorem

`PaperLib.GroupTheory.PropertyTau.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PropertyTau/Family.lean) · 66 public theorems · 10 definitions · 1,279 lines

This module develops Lubotzky's property `(τ)` with respect to a family `L : Set (Subgroup G)` of subgroups of a discrete group `G` (Lubotzky, *Discrete Groups, Expanding Graphs and Invariant Measures*, Birkhäuser 1994, Definition 4.3.1), proves finite-index subgroup inheritance via finite-coset unitary induction on `ℓ²(G ⧸ H, V)`, proves Sanov's level-`4` congruence theorem `Γ(4) ≤ sanovSubgroup` in `SL(2, ℤ)`, and deduces that `SL(2, ℤ)` fails full property `(τ)`.

**Main declarations**

- `ContRepresentation.FactorsThroughFamily`: representations factoring through a finite-index member of `L : Set (Subgroup G)` via `G`-translates of `H`-fixed vectors (Lubotzky 1994, Definition 4.3.1).
- `Group.IsFamilyTauPair`, `Group.HasPropertyTauWRT`: family `(τ)`-pairs and property `(τ)` with respect to `L`, bridged at `Set.univ` (`Group.isFamilyTauPair_univ_iff`, `Group.hasPropertyTauWRT_univ_iff`), with cyclic reduction `Group.IsFamilyTauPair.norm_sq_le` and generating-set invariance `Group.HasPropertyTauWRT.exists_isFamilyTauPair_of_closure_eq_top`.
- `Group.IsFamilyTauPair.schreier_spectral_gap_of_fintype`, `Group.IsFamilyTauPair.schreier_cut_expansion_sdiff`, `Group.IsFamilyTauPair.schreier_cheeger_expansion`, `Group.IsFamilyTauPair.coset_cheeger_expansion`: Schreier $L^2$ spectral-gap and uniform Cheeger cut bounds on finite transitive `G`-sets and left-coset spaces `G ⧸ K` (without normality).
- `Group.IsFamilyTauPair.subgroup`, `Group.HasPropertyTauWRT.subgroup`, `Group.HasPropertyTau.subgroup`: finite-index subgroup inheritance via `ℓ²(G ⧸ H, V)`.
- `Matrix.SpecialLinearGroup.congruenceFamily`, `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_of_card_le_one`, `Matrix.SpecialLinearGroup.sanovSubgroup`, `Matrix.SpecialLinearGroup.sanovEquiv`, `Matrix.SpecialLinearGroup.principalCongruenceSubgroupZMod_four_le_sanovSubgroup`, `Matrix.SpecialLinearGroup.not_hasPropertyTau_fin_two_int`: congruence family on `SL(ι, ℤ)`, rank `≤ 1` base case, Sanov's free subgroup containing `Γ(4)`, and `¬ HasPropertyTau SL(2, ℤ)`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.PropertyTau.Family` covering lubotzky's property (tau) with respect to a subgroup family, finite-index subgroup inheritance via unitary induction, Sanov's level-4 congruence subgroup theorem, and failure of full property (tau) for SL_2(Z). (67 declarations; Lubotzky 1994; Bekka, de la Harpe & Valette 2008; Kassabov & Nikolov 2006)

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Kassabov & Nikolov 2006](https://doi.org/10.1007/s00222-005-0498-0), *Universal lattices and property tau*


### Projective Plane Representations of `SL(3, ℤ)` and Elementary Transvection Generation

`PaperLib.GroupTheory.PropertyTau.SL3ProjectivePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PropertyTau/SL3ProjectivePlane.lean) · 26 public theorems · 12 definitions · 1,135 lines

This module constructs the finite projective plane `ℙ²(𝔽_p)` over a prime field `𝔽_p = ZMod p`, the unitary permutation representation of `SL(Fin 3, ℤ)` on `ℓ²(ℙ²(𝔽_p), ℂ)` and its diagonal square `ℓ²(ℙ²(𝔽_p) × ℙ²(𝔽_p), ℂ)` factoring through the congruence subgroup family `congruenceFamily (Fin 3)`, finite generation of `SL(Fin 3, ℤ)` by the six elementary transvections `E_{ij}(1)` (`i ≠ j`), surjectivity of modulo-`p` reduction `SL(Fin 3, ℤ) →* SL(Fin 3, ZMod p)`, `2`-transitivity of `SL(Fin 3, ℤ)` on `ℙ²(𝔽_p)`, and the two-dimensional decomposition of the invariant subspace of `ℓ²(ℙ²(𝔽_p) × ℙ²(𝔽_p), ℂ)`.

**Main declarations**

- `Matrix.SpecialLinearGroup.projPlaneZMod`, `Matrix.SpecialLinearGroup.card_projPlaneZMod`: the projective plane `ℙ²(ZMod p)` and its cardinality `p * (p + 1) + 1`.
- `Matrix.SpecialLinearGroup.projPlanePerm`, `Matrix.SpecialLinearGroup.projPlaneRep`, `Matrix.SpecialLinearGroup.isUnitary_projPlaneRep`, `Matrix.SpecialLinearGroup.factorsThroughFamily_projPlaneRep`: the congruence-level-`p` permutation action and unitary `ℓ²` representation of `SL(Fin 3, ℤ)`.
- `Matrix.SpecialLinearGroup.sl3TransvectionGenerators`, `Matrix.SpecialLinearGroup.closure_sl3TransvectionGenerators`, `Matrix.SpecialLinearGroup.map_intCast_zmod_three_surjective`: finite generation of `SL(Fin 3, ℤ)` by the six elementary transvections and surjectivity of reduction modulo a prime `p`.
- `Matrix.SpecialLinearGroup.projPlanePerm_twoTransitive`, `Matrix.SpecialLinearGroup.projPlaneDiagRep`, `Matrix.SpecialLinearGroup.diagVec`, `Matrix.SpecialLinearGroup.allOnesMatVec`, `Matrix.SpecialLinearGroup.invariants_projPlaneDiagRep`, `Matrix.SpecialLinearGroup.finrank_invariants_projPlaneDiagRep`: `2`-transitivity of `SL(Fin 3, ℤ)` on `ℙ²(ZMod p)` and characterization of the `2`-dimensional invariant subspace of the diagonal permutation representation on `ℓ²(ℙ²(ZMod p) × ℙ²(ZMod p), ℂ)`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.PropertyTau.SL3ProjectivePlane` covering congruence permutation representations of SL_3(Z) on finite projective planes P^2(F_p) and P^2(F_p) x P^2(F_p), elementary transvection generation, mod-p surjectivity, and 2-transitivity. (26 declarations; Lubotzky 1994; Bekka, de la Harpe & Valette 2008; Kazhdan 1967)

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Kazhdan 1967](https://doi.org/10.1007/bf01075866), *Connection of the dual space of a group with the structure of its closed subgroups*


### Congruence Property `(τ)` for `SL(ι, ℤ)` and Arithmetic Expander Corollaries

`PaperLib.GroupTheory.PropertyTau.SLZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/PropertyTau/SLZ.lean) · 17 public theorems · 0 definitions · 393 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module develops congruence property `(τ)` for the integral special linear groups `SL(ι, ℤ)` and its arithmetic expander consequences:

1. **Base cases, non-degeneracy, and sharpness under standard Lean axioms**:
- Rank `≤ 1` base cases `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_punit` and `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_empty` in every universe.
- Non-degeneracy `Matrix.SpecialLinearGroup.nontrivial_specialLinearGroup_int`, `Matrix.SpecialLinearGroup.principalCongruenceSubgroupZMod_ne_top_of_two_le`, and `Matrix.SpecialLinearGroup.nontrivial_sanovSubgroup`.
- Sharpness counterexamples showing that unrestricted property `(τ)` fails for `sanovSubgroup` and `FreeGroup (Fin 2)`, and that the generating hypothesis `Subgroup.closure ↑S = ⊤` is necessary for family `(τ)`-pairs and uniform congruence Cheeger expansion.
2. **Selberg–Kazhdan–Lubotzky congruence property `(τ)` pillar (`megatheorem`)**:
- `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_int`: for every finite decidable index type `ι` with `2 ≤ Fintype.card ι`, `SL(ι, ℤ)` has property `(τ)` with respect to `congruenceFamily ι` (Selberg 1965 for `|ι| = 2`; Kazhdan 1967 for `|ι| ≥ 3`; Lubotzky 1994, Theorem 4.3.2).
3. **Unconditional `@[megatheorem_corollary]` consequences**:
- All-rank congruence property `(τ)` for both `congruenceFamily ι` and `{Γ | IsCongruenceSubgroup Γ}`.
- Uniform generating-set `(τ)`-pairs and Cheeger edge-boundary expansion across all congruence coset spaces `SL(ι, ℤ) ⧸ K` and principal congruence quotients `SL(ι, ℤ) ⧸ Γ(N)`.
- Lubotzky's Sanov free-group congruence expanders (Lubotzky 1994, Example 4.3.3) on `sanovSubgroup` and `FreeGroup (Fin 2)`.

**Megatheorems (literature results taken as axioms)**

- `hasPropertyTauWRT_congruenceFamily_int` — Selberg–Kazhdan–Lubotzky Congruence Property `(τ)` for `SL(ι, ℤ)` [Selberg 1965; Kazhdan 1967; Lubotzky 1994]

**Main results**

- `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_punit`, `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_empty`, `Matrix.SpecialLinearGroup.nontrivial_specialLinearGroup_int`, `Matrix.SpecialLinearGroup.principalCongruenceSubgroupZMod_ne_top_of_two_le`, `Matrix.SpecialLinearGroup.nontrivial_sanovSubgroup`, `Matrix.SpecialLinearGroup.not_hasPropertyTau_sanovSubgroup`, `Matrix.SpecialLinearGroup.not_hasPropertyTau_freeGroup_fin_two`, `Matrix.SpecialLinearGroup.not_exists_isFamilyTauPair_congruenceFamily_singleton_one`, `Matrix.SpecialLinearGroup.not_exists_congruence_cheeger_expansion_singleton_one`: base cases, non-degeneracy, and hypothesis-sharpness results under standard Lean axioms.
- `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_int`: canonical `megatheorem` pillar for congruence property `(τ)` of `SL(ι, ℤ)` when `2 ≤ Fintype.card ι`.
- `Matrix.SpecialLinearGroup.hasPropertyTauWRT_congruenceFamily_int_all`, `Matrix.SpecialLinearGroup.hasPropertyTauWRT_isCongruenceSubgroup_int`: unconditional all-rank `@[megatheorem_corollary]` congruence property `(τ)`.
- `Matrix.SpecialLinearGroup.exists_isFamilyTauPair_congruenceFamily_of_closure_eq_top`, `Matrix.SpecialLinearGroup.exists_congruence_cheeger_expansion_of_closure_eq_top`, `Matrix.SpecialLinearGroup.exists_principalCongruence_cheeger_expansion_of_closure_eq_top`: uniform Cheeger edge-boundary expansion across all congruence quotients of `SL(ι, ℤ)`.
- `Matrix.SpecialLinearGroup.hasPropertyTauWRT_sanovSubgroup_congruence`, `Matrix.SpecialLinearGroup.hasPropertyTauWRT_freeGroup_fin_two_sanovCongruence`, `Matrix.SpecialLinearGroup.exists_sanovSubgroup_congruence_cheeger_expansion`: congruence property `(τ)` and uniform 2-generator Cheeger expansion on Sanov's free subgroup `sanovSubgroup` and `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — States the Selberg–Kazhdan–Lubotzky congruence property (tau) theorem for SL_n(Z) (n >= 2) with respect to the principal congruence subgroup family. (1 declaration; Selberg 1965; Kazhdan 1967; Lubotzky 1994)
- *theorem, close match* — Proves the @[megatheorem_corollary] consequences in `PaperLib.GroupTheory.PropertyTau.SLZ` covering congruence property (tau) for SL_n(Z) across all ranks, uniform Schreier–Cheeger expansion of congruence quotients, and Sanov free-group congruence expanders. (8 declarations; Lubotzky 1994; Selberg 1965; Kazhdan 1967)
- *theorem, close match* — Proves the unmarked base cases (rank &lt;= 1 across universes), non-degeneracy of SL(iota, Z), properness of principal congruence subgroups, nontriviality of Sanov's subgroup, and hypothesis-sharpness counterexamples under standard Lean axioms. (9 declarations; Lubotzky 1994; Bekka, de la Harpe & Valette 2008)

**Sources**: [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Selberg 1965](https://doi.org/10.1090/pspum/008/0182610), *On the estimation of Fourier coefficients of modular forms*; [Kazhdan 1967](https://doi.org/10.1007/bf01075866), *Connection of the dual space of a group with the structure of its closed subgroups*


