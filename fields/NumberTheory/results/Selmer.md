# Selmer

Area `PaperLib.NumberTheory.Selmer` of DeepMind's PaperLib: 13 modules, 585 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cocycle` | 109 | Non-Homogeneous 1-Cocycles, Principal 1-Coboundaries, and Additive Selmer Subgroups |
| `Complex` | 59 | Nekovář Selmer Complexes and Specialization Exact Sequences |
| `Defs` | 37 | Mazur–Rubin Selmer Structures, Selmer Modules, and Extremal Specializations |
| `Duality` | 66 | Dual Selmer Structures, Local Tate Galois Connection, and Poitou–Tate Orthogonality |
| `EulerCharacteristic` | 61 | Exact-Sequence Cardinality, Herbrand Euler Characteristics, and Iwasawa Control Formulas |
| `GreenbergComparison` | 34 | Direct-Sum Selmer Decompositions, Rank-Zero Vanishing, and Iwasawa–Greenberg Comparisons |
| `HeightPairing` | 17 | Poitou–Tate Selmer Pairings and Nekovář Height Pairings |
| `Lattice` | 53 | Complete Lattice of Selmer Structures and Relative Comparison Exact Sequences |
| `Modification` | 50 | Local Modifications of Mazur–Rubin Selmer Structures |
| `NonvanishingSelmerTriviality` | 29 | Kato's Explicit Reciprocity Law and Bloch–Kato Selmer Vanishing When `L(f, 1) ≠ 0` |
| `RubinFormula` | 8 | Rubin-Style Height Formulae |
| `SingularQuotient` | 15 | Singular Quotient Complexes, Connecting Maps, and Local Singular Pairings |
| `SingularSelmerPairing` | 47 | Poitou–Tate Reciprocity, Singular Quotient Pairings, and Euler-System Selmer Bounds |

### Non-Homogeneous 1-Cocycles, Principal 1-Coboundaries, and Additive Selmer Subgroups

`PaperLib.NumberTheory.Selmer.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Cocycle.lean) · 109 public theorems · 19 definitions · 1,044 lines

This module develops the algebraic degree-one inhomogeneous cochain formalism for a type `G` acting on an additive commutative group `M`, bridges it with `Mathlib`'s low-degree group cohomology predicates (`groupCohomology.IsCocycle₁`, `groupCohomology.IsCoboundary₁`) and `TauCeti`'s continuous cochain complex (`TauCeti.ContCohomology.d0`, `d1`, `Z1`, `B1`, `H1`), constructs the explicit algebraic first cohomology group and `R`-module `FirstCohomology G M` together with its four-term invariant-cocycle-cohomology exact sequence and discrete-topology comparison with `TauCeti.ContCohomology.H1 G M`, and bridges single-map and indexed additive Selmer subgroups and `TauCeti.ContCohomology.SelmerStructure` to `LinearSelmerStructure ℤ`.

**Main declarations**

- `NumberTheory.IsOneCocycle`, `NumberTheory.IsOneCocycle.map_one`, `NumberTheory.IsOneCocycle.smul_map_inv`, `NumberTheory.IsOneCocycle.map_inv`: the inhomogeneous 1-cocycle predicate `∀ g h : G, c (g * h) = c g + g • c h` and its identity and inversion laws.
- `NumberTheory.oneCocycleAddSubgroup`, `NumberTheory.oneCocycleAddSubgroup_eq_ker_d1`, `NumberTheory.oneCocycleSubmodule`: additive subgroup and `R`-submodule of 1-cocycles `Z¹(G, M) ≤ (G → M)` bridged to `(TauCeti.ContCohomology.d1 G M).ker`.
- `NumberTheory.principalOneCoboundary`, `NumberTheory.principalOneCoboundaryHom`, `NumberTheory.principalOneCoboundaryLinearMap`: the degree-0 coboundary map `m ↦ (g ↦ g • m - m)` backed directly by `TauCeti.ContCohomology.d0`.
- `NumberTheory.oneCoboundaryAddSubgroup`, `NumberTheory.oneCoboundarySubmodule`: additive subgroup and `R`-submodule `B¹(G, M) ≤ (G → M)` of principal 1-coboundaries, bridged to `TauCeti.ContCohomology.B1` and `FixedPoints.addSubgroup`.
- `NumberTheory.fixedPointsSubmodule`: the `R`-submodule `M^G ≤ M` of `G`-invariant elements when the `G`-action commutes with `R`-scalars.
- `NumberTheory.coboundaryToOneCocycleHom`, `NumberTheory.coboundaryToOneCocycleLinearMap`: the corestricted coboundary maps `M →+ Z¹(G, M)` and `M →ₗ[R] Z¹(G, M)`.
- `NumberTheory.FirstCohomology`, `NumberTheory.instModuleFirstCohomology`, `NumberTheory.firstCohomologyMk`, `NumberTheory.firstCohomologyLinearMk`: explicit algebraic quotient `Z¹(G, M) ⧸ B¹(G, M)`, its `R`-module structure over a ring `R`, and its additive and `R`-linear class projections.
- `NumberTheory.fixedPoints_subtype_injective`, `NumberTheory.exact_fixedPoints_coboundaryToOneCocycleHom`, `NumberTheory.exact_coboundaryToOneCocycleHom_firstCohomologyMk`, `NumberTheory.firstCohomology_fourTerm_exact`, `NumberTheory.firstCohomology_linear_fourTerm_exact`: exactness of the four-term sequence `0 → M^G → M → Z¹(G, M) → H¹(G, M) → 0` for additive groups and `R`-modules.
- `NumberTheory.oneCocycleAddSubgroup_eq_Z1`, `NumberTheory.firstCohomologyAddEquivContCohomologyH1`: discrete-topology identifications `Z¹(G, M) = TauCeti.ContCohomology.Z1 G M` and `FirstCohomology G M ≃+ TauCeti.ContCohomology.H1 G M`.
- `NumberTheory.selmerAddSubgroup`, `NumberTheory.tateShafarevichAddSubgroup`, `NumberTheory.selmerQuotientAddHom`, `NumberTheory.iInf_selmerAddSubgroup_eq_iInf_ker_selmerQuotientAddHom`, `NumberTheory.iInf_tateShafarevichAddSubgroup_le_iInf_selmerAddSubgroup`, `NumberTheory.toAddSubgroup_selmerModule_int_eq_iInf_selmerAddSubgroup`, `NumberTheory.toAddSubgroup_tateShafarevichModule_int_eq_iInf`, `NumberTheory.contCohomology_selmerGroup_eq_iInf_selmerAddSubgroup`, `TauCeti.ContCohomology.SelmerStructure.toLinearSelmerStructure`, `NumberTheory.toAddSubgroup_selmerModule_toLinearSelmerStructure`, `NumberTheory.toAddSubgroup_tateShafarevichModule_localization`: single-map and indexed additive Selmer and Tate–Shafarevich subgroups, local obstruction quotient maps, and bridges connecting `TauCeti.ContCohomology.SelmerStructure` and `NumberTheory.LinearSelmerStructure ℤ`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Nekovář Selmer Complexes and Specialization Exact Sequences

`PaperLib.NumberTheory.Selmer.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Complex.lean) · 59 public theorems · 43 definitions · 1,364 lines

This module develops Nekovář's mapping-cone Selmer complexes over arbitrary rings `R` using `CochainComplex (ModuleCat.{v} R) ℤ`, cohomology exact sequences, comparison with `selmerModule` and `tateShafarevichModule`, and base-change specialization `C / tC` over commutative rings:

1. **Product and shifted complexes (`ProductAndShift`)**:
- `NumberTheory.piComplex`, `NumberTheory.piComplexHomologyEquiv`: indexed product complex and cohomology product equivalence.
- `NumberTheory.shiftNegOne`, `NumberTheory.shiftNegOneHomologyEquiv`: degree-`(-1)` shift and cohomology shift equivalence.
2. **Selmer complexes and exact sequences (`SelmerComplex`)**:
- `NumberTheory.selmerComplex`, `NumberTheory.selmerH`, `NumberTheory.selmerToGlob`, `NumberTheory.selmerToLocalCond`, `NumberTheory.selmerRes`: explicit shifted mapping-cone Selmer complex, cohomology `R^iΓ`, projections, and localization maps.
- `NumberTheory.selmerConeShortComplex_shortExact`, `NumberTheory.selmer_cone_exact_left`, `NumberTheory.selmer_cone_exact_right`, `NumberTheory.selmer_cone_exact_next`: cone short exact sequence and cohomology exact sequence.
- `NumberTheory.range_selmerToGlob_one_eq_selmerModule`, `NumberTheory.selmer_one_injective_of_surjective`: degree-`1` comparison with `selmerModule` and `tateShafarevichModule`.
3. **Specialization, base-change exactness, and Bockstein homomorphisms (`Specialization`)**:
- `NumberTheory.quotComplex`, `NumberTheory.quotComplexShortExact`, `NumberTheory.homology_quotComplex_exact`: specialization `C / tC` and connecting sequence.
- `NumberTheory.quotSelmerComplexIso`, `NumberTheory.selmer_smul_injective`, `NumberTheory.selmer_quotComplex_exact`: isomorphism `(S•) / t(S•) ≅ S•(C / tC)` and base-change exact sequence `R^iΓ(C) →[t] R^iΓ(C) → R^iΓ(C / tC)`.
- `NumberTheory.bocksteinHom`, `NumberTheory.bocksteinHom_eq_quotSq_δ`, `NumberTheory.bocksteinHom_naturality`, `NumberTheory.descHomology`, `NumberTheory.quotBilin`, `NumberTheory.quotInv`, `NumberTheory.selmerBockstein`: Bockstein homomorphisms, `C / t²C` equivalence, naturality, descended specialization maps, and Selmer Bockstein endomorphisms.

**Public declarations** (extracted from source; the module docstring lists none)

`homologyMap_homologyπ_eq_zero_iff`, `descHomology`, `descHomology_homologyπ`, `piComplex`, `piComplex_d_apply`, `piComplexProj`, `piComplexMap`, `piComplexHomologyEquiv`, `piComplexHomologyEquiv_apply`, `shiftNegOne`, `shiftNegOne_d_apply`, `shiftNegOne_iCycles_d`, `shiftNegOneHomologyHom`, `shiftNegOneHomologyHom_homologyπ`, `shiftNegOne_liftCycles_i`, `shiftNegOneHomologyEquiv`, `shiftNegOneHomologyEquiv_homologyπ_moduleCatCyclesMk`, `globPlusLocalCondCochain`, `globPlusLocalCond`, `selmerCochain`, `selmerComplex`, `selmerMk`, `selmerFst`, `selmerSnd`, `selmerLam`, `selmerFst_selmerMk`, `selmerSnd_selmerMk`, `selmerLam_selmerMk`, `selmerComplex_X_ext`, `selmerComplex_d_apply`, `selmerFst_d`, `selmerSnd_d`, `selmerLam_d`, `selmerComplex_d_eq_zero_iff`, `selmerH`, `selmerToGlobChain`, `selmerToGlobChain_f_apply`, `selmerToGlob`, `selmerToGlob_homologyπ`, `selmerToLocalCondChain` …

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Nekovář 1993](https://doi.org/10.1007/978-1-4757-4271-8_8), *On p-adic height pairings*; [Nekovář 2000](https://doi.org/10.4310/ajm.2000.v4.n2.a11), *On the parity of ranks of Selmer groups*


### Mazur–Rubin Selmer Structures, Selmer Modules, and Extremal Specializations

`PaperLib.NumberTheory.Selmer.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Defs.lean) · 37 public theorems · 11 definitions · 437 lines

This module defines abstract `R`-linear Selmer structures `LinearSelmerStructure R Hloc` indexed by a type `V` of places, the associated global Selmer submodule `selmerModule loc F` and Tate–Shafarevich submodule `tateShafarevichModule loc`, the local-quotient exactness map `selmerQuotientMap loc F`, canonical/strict/`Σ`-strict Selmer structures, and covariant and contravariant propagation along families of local `R`-linear maps.

**Main declarations**

- `NumberTheory.LinearSelmerStructure`: family of local condition `R`-submodules `localCond v : Submodule R (Hloc v)` (with reverse-cone compatibility alias `NumberTheory.SelmerStructure`).
- `NumberTheory.selmerModule`, `NumberTheory.tateShafarevichModule`: global Selmer and Tate–Shafarevich `R`-submodules cut out by a family of localization maps `loc : ∀ v, Hglob →ₗ[R] Hloc v`.
- `NumberTheory.selmerQuotientMap`, `NumberTheory.selmerQuotientEquivRange`: product map to local quotients `∀ v, Hloc v ⧸ F.localCond v` and the induced `R`-linear equivalence on `Hglob ⧸ selmerModule loc F`.
- `NumberTheory.canonicalSelmerStructure`, `NumberTheory.strictSelmerStructure`, `NumberTheory.sigmaStrictSelmerStructure`: extremal and `Σ`-strict Selmer structures.
- `NumberTheory.LinearSelmerStructure.map`, `NumberTheory.LinearSelmerStructure.comap`: pushforward and pullback of Selmer structures along families of local `R`-linear maps.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Dual Selmer Structures, Local Tate Galois Connection, and Poitou–Tate Orthogonality

`PaperLib.NumberTheory.Selmer.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Duality.lean) · 66 public theorems · 8 definitions · 919 lines

This module defines dual Selmer structures `dualSelmerStructure B F` and orthogonality predicates relative to families of local `R`-bilinear pairings `B : ∀ v, Hloc v →ₗ[R] HlocDual v →ₗ[R] D` on `LinearSelmerStructure R Hloc`, establishes the antitone Galois connection between primal and dual Selmer lattices together with unconditional and right-separable modification dualities, formulates global reciprocity `SatisfiesGlobalReciprocity` with explicit finite-support guards on `∑ᶠ`, and proves Poitou–Tate global orthogonality, single-place local orthogonality, and annihilation of relaxed global classes under the global Poitou–Tate duality pairing `poitouTatePairing`.

**Main declarations**

- `NumberTheory.dualSelmerStructure`: dual Selmer structure assigning to each place `v` the right orthogonal complement `(F.localCond v).orthogonalBilin (B v)`.
- `NumberTheory.AreMutuallyOrthogonalSelmer`, `NumberTheory.AreDualSelmer`, `NumberTheory.LinearSelmerStructure.IsSelfOrthogonal`, `NumberTheory.LinearSelmerStructure.IsLagrangian`: mutual orthogonality, exact duality, self-orthogonality, and Lagrangian predicates.
- `NumberTheory.dualSelmerStructure_gc`, `NumberTheory.le_dualSelmerStructure_flip_iff`, `NumberTheory.dualSelmerStructure_strictify`, `NumberTheory.dualSelmerStructure_relax_of_separatingRight`: antitone Galois connection and duality between strictification and relaxation.
- `NumberTheory.SatisfiesGlobalReciprocity`: global reciprocity predicate requiring placewise finite support `Function.HasFiniteSupport` and vanishing global sum `∑ᶠ v, B v (loc v x) (locDual v y) = 0`.
- `NumberTheory.finsum_subset_sum_eq_zero_of_mem_relax_selmerModule`, `NumberTheory.localPairing_eq_zero_of_mem_relax_singleton`: finite-set reciprocity reduction and single-place local orthogonality.
- `NumberTheory.poitouTateLocalPairing`, `NumberTheory.poitouTatePairing`, `NumberTheory.poitouTatePairing_relaxObstructionMap_eq_zero`, `NumberTheory.range_relaxObstructionMap_le_ker_poitouTatePairing`: induced `R`-bilinear Poitou–Tate pairings on local quotients against dual Selmer quotients and vanishing on global relaxed classes.
- `NumberTheory.exists_nontrivial_globalReciprocity_int`, `NumberTheory.exists_not_satisfiesGlobalReciprocity_int`, `NumberTheory.exists_not_areMutuallyOrthogonalSelmer_int`, `NumberTheory.exists_not_areDualSelmer_int`, `NumberTheory.exists_isLagrangian_int`, `NumberTheory.exists_not_isLagrangian_int`, `NumberTheory.exists_not_isSelfOrthogonal_int`: non-vacuity and non-tautology witnesses over `ℤ` and `ℤ × ℤ`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Exact-Sequence Cardinality, Herbrand Euler Characteristics, and Iwasawa Control Formulas

`PaperLib.NumberTheory.Selmer.EulerCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/EulerCharacteristic.lean) · 61 public theorems · 9 definitions · 1,444 lines

This module develops module-theoretic cardinality laws, Herbrand `x`-Euler characteristics, and Iwasawa specialization formulas for Selmer control theorems and Greenberg's Euler characteristic formula:

1. Short, five-term, and six-term exact-sequence cardinality formulas, the `3 × 2` Greenberg control diagram via the Snake Lemma, and Greenberg's image-subobject kernel comparison.
2. Herbrand `x`-Euler characteristics `HasFiniteEulerChar` and `eulerChar` over commutative rings, short exact sequence and product multiplicativity, finite-module triviality, and invariance under maps with finite kernel/cokernel and pseudo-isomorphisms.
3. Cyclic power-series quotients `O⟦X⟧ ⧸ (f)`, principal-quotient cardinality multiplicativity, and Greenberg's Iwasawa Euler characteristic formula in comparison, `charIdeal`, and DVR forms.
4. Rank-1 specialization non-torsion and rank-1 criteria for modules over `O⟦X⟧`, together with concrete `[Nontrivial]` witnesses over `ℤ⟦X⟧`.

**Main declarations**

- `NumberTheory.natCard_eq_mul_of_exact`, `NumberTheory.finite_iff_of_exact`, `NumberTheory.natCard_mul_card_mul_card_of_exact₅`, `NumberTheory.natCard_mul_card_mul_card_of_exact₆`, `NumberTheory.snakeDelta`, `NumberTheory.snake_sixTerm_exact`, `NumberTheory.natCard_ker_mul_coker_of_control_diagram`, `NumberTheory.natCard_mul_ker_eq_of_control_diagram_of_surjective`, `NumberTheory.greenberg_fiveTerm_exact`, `NumberTheory.natCard_ker_domRestrict_mul_quot_of_linearMap`
- `NumberTheory.range_lsmul_eq_span_smul_top`, `NumberTheory.HasFiniteEulerChar`, `NumberTheory.eulerChar`, `NumberTheory.HasFiniteEulerChar.of_exact`, `NumberTheory.natCard_coker_lsmul_mul_ker_of_exact`, `NumberTheory.eulerChar_of_exact`, `NumberTheory.eulerChar_of_finite`, `NumberTheory.eulerChar_eq_of_finite_ker_of_finite_coker`, `NumberTheory.eulerChar_eq_of_isPseudoIsomorphism`, `NumberTheory.eulerChar_eq_of_isPseudoIsomorphism_local`
- `NumberTheory.ker_lsmul_X_quotient_span_eq_bot`, `NumberTheory.cokerLsmulXQuotientSpanEquiv`, `NumberTheory.eulerChar_X_quotient_span`, `NumberTheory.natCard_quotient_span_mul`, `NumberTheory.natCard_quotient_span_prod`, `NumberTheory.greenberg_eulerChar_of_finite_ker_coker`, `NumberTheory.greenberg_natCard_coker_lsmul_X_of_finite_ker_coker`, `NumberTheory.greenberg_eulerChar_of_charIdeal_eq`, `NumberTheory.greenberg_natCard_coker_lsmul_X_of_charIdeal_eq`, `NumberTheory.greenberg_eulerChar_of_dvr`
- `NumberTheory.rankOneSpecializationMap`, `NumberTheory.not_isTorsion_coker_lsmul_X_of_isTorsion`, `NumberTheory.rank_coker_lsmul_X_eq_one_of_isTorsion`, `NumberTheory.finrank_tensorProduct_coker_lsmul_X_eq_one_of_isTorsion`, `NumberTheory.not_isTorsion_coker_lsmul_X_of_finite`, `NumberTheory.rank_coker_lsmul_X_eq_one_of_finite`, `NumberTheory.finrank_tensorProduct_coker_lsmul_X_eq_one_of_finite`
- `NumberTheory.exists_nontrivial_eulerChar_powerSeries_int`, `NumberTheory.exists_nontrivial_eulerChar_failure_powerSeries_int`, `NumberTheory.exists_nontrivial_rankOneSpecialization_int`

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Greenberg 1999](https://doi.org/10.1007/bfb0093453), *Iwasawa theory for elliptic curves*; [Greenberg 1989](https://doi.org/10.2969/aspm/01710097), *Iwasawa theory for p-adic representations*


### Direct-Sum Selmer Decompositions, Rank-Zero Vanishing, and Iwasawa–Greenberg Comparisons

`PaperLib.NumberTheory.Selmer.GreenbergComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/GreenbergComparison.lean) · 34 public theorems · 4 definitions · 965 lines

This module builds reusable Selmer comparison, Poitou–Tate rank-zero vanishing, and abstract Iwasawa–Greenberg Main Conjecture equivalence infrastructure directly on top of `PaperLib.NumberTheory.Selmer.{Defs,Lattice,Modification,Duality}` and `TauCeti.RingTheory.Iwasawa.Char.Ideal`:

1. **Direct-sum Selmer structures and product/Shapiro decompositions**: defines `prodSelmerStructure F₁ F₂` on product local modules `v ↦ Hloc₁ v × Hloc₂ v`, proves the submodule equality `selmerModule_prod_eq_prod`, constructs the explicit `R`-linear equivalences `selmerModuleProdEquiv` and `selmerModuleEquivProdOfEquiv` (the latter transferring across global and local `R`-linear equivalences intertwining localization), defines `prodLocalPairing` for local bilinear pairings into a common dualizing module, and proves that dualization commutes with products (`dualSelmerStructure_prodSelmerStructure`).
2. **Rank-zero Selmer vanishing from one-dimensional relaxed classes**: over a field `K`, proves that a one-dimensional relaxed Selmer subspace cut down by a local restriction that does not vanish on it has trivial strict intersection (`selmer_strict_eq_bot_of_span_eq_relax`, `selmer_strict_eq_bot_of_finrank_relax_eq_one`, `selmerModule_eq_bot_of_finrank_eq_one_of_localCond_eq_bot`), and deduces Poitou–Tate dual Selmer vanishing when the local target is one-dimensional and paired left-separatingly against the dual Selmer module (`dual_selmer_eq_bot_of_surjective_obstruction`, `selmer_eq_bot_of_pairing_injective_and_one_dim_target`).
3. **Abstract Iwasawa–Greenberg characteristic-ideal transfers and Main Conjecture equivalences**: establishes `charIdeal_prod`, `charIdeal_ne_bot`, principal-ideal cancellation for equality and divisibility (`ideal_mul_cancel_left_of_isPrincipal_ne_bot`, `charIdeal_mul_left_cancel`, `charIdeal_mul_le_mul_left_iff`), pseudo-null factor stripping (`charIdeal_le_of_prod_le_of_isPseudoNull`), regulator quotient transfer (`charIdeal_quotient_span_of_isPseudoIsomorphism`), and the three-sequence Iwasawa–Greenberg master identity and Main Conjecture equality/divisibility equivalences (`iwasawa_greenberg_master_identity`, `iwasawa_greenberg_main_conjecture_equiv`, `iwasawa_greenberg_divisibility_equiv`, `iwasawa_greenberg_reverse_divisibility_equiv`), accompanied by concrete `[Nontrivial]` witnesses over `ℤ` and `ℚ`.

**Main declarations**

- `NumberTheory.prodSelmerStructure`, `NumberTheory.selmerModule_prod_eq_prod`, `NumberTheory.selmerModuleProdEquiv`, `NumberTheory.selmerModuleEquivProdOfEquiv`: direct-sum Selmer structure and explicit global product/Shapiro `R`-linear equivalences.
- `NumberTheory.prodLocalPairing`, `NumberTheory.dualSelmerStructure_prodSelmerStructure`: product of local bilinear pairings and commutation of `dualSelmerStructure` with `prodSelmerStructure`.
- `NumberTheory.selmer_strict_eq_bot_of_span_eq_relax`, `NumberTheory.selmer_strict_eq_bot_of_finrank_relax_eq_one`, `NumberTheory.selmerModule_eq_bot_of_finrank_eq_one_of_localCond_eq_bot`: rank-zero vanishing of strict Selmer submodules inside one-dimensional relaxed Selmer spaces over a field.
- `NumberTheory.dual_selmer_eq_bot_of_surjective_obstruction`, `NumberTheory.selmer_eq_bot_of_pairing_injective_and_one_dim_target`: Poitou–Tate dual Selmer vanishing under a left-separating pairing with a one-dimensional local target.
- `NumberTheory.charIdeal_prod`, `NumberTheory.charIdeal_ne_bot`, `NumberTheory.ideal_mul_cancel_left_of_isPrincipal_ne_bot`, `NumberTheory.charIdeal_mul_left_cancel`, `NumberTheory.charIdeal_mul_le_mul_left_iff`, `NumberTheory.charIdeal_le_of_prod_le_of_isPseudoNull`, `NumberTheory.charIdeal_quotient_span_of_isPseudoIsomorphism`: characteristic-ideal product, non-vanishing, principal-ideal cancellation, unit/pseudo-null stripping, and regulator quotient transfer lemmas.
- `NumberTheory.iwasawa_greenberg_master_identity`, `NumberTheory.iwasawa_greenberg_main_conjecture_equiv`, `NumberTheory.iwasawa_greenberg_divisibility_equiv`, `NumberTheory.iwasawa_greenberg_reverse_divisibility_equiv`: abstract three-sequence Iwasawa–Greenberg master identity and Main Conjecture equality and divisibility equivalences.
- `NumberTheory.exists_nontrivial_iwasawa_greenberg_witness_int`, `NumberTheory.exists_nontrivial_iwasawa_greenberg_failure_int`, `NumberTheory.exists_nontrivial_rank_zero_vanishing_rat`: concrete `[Nontrivial]` positive and negative witnesses over `ℤ` and `ℚ`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Greenberg 1999](https://doi.org/10.1007/bfb0093453), *Iwasawa theory for elliptic curves*; [Greenberg 1989](https://doi.org/10.2969/aspm/01710097), *Iwasawa theory for p-adic representations*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*


### Poitou–Tate Selmer Pairings and Nekovář Height Pairings

`PaperLib.NumberTheory.Selmer.HeightPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/HeightPairing.lean) · 17 public theorems · 8 definitions · 1,451 lines

This module develops global Poitou–Tate Selmer pairings and Nekovář's height pairing via Bockstein homomorphisms on top of `PaperLib.NumberTheory.Selmer.Complex`:

1. **Descended Leibniz, compatibility, and reciprocity lemmas (`PoitouTateCore`)**:
- `NumberTheory.cup_three_cocycle_d`, `NumberTheory.quot_hglobLeibniz`, `NumberTheory.quot_hlocLeibniz`, `NumberTheory.quot_hresCup`, `NumberTheory.quot_horth`, `NumberTheory.quot_hinv_d`, `NumberTheory.quot_hrec`.
2. **Poitou–Tate Selmer pairings and Nekovář height pairings (`PoitouTateSetup`)**:
- `NumberTheory.poitouTateRaw`, `NumberTheory.poitouTateRaw_coboundary_indep`, `NumberTheory.poitouTateSelmerPairing`, `NumberTheory.poitouTateSelmerPairing_homologyπ`: global Selmer pairing `R^iΓ(C_dual) →ₗ[R] R^{3-i}Γ(C) →ₗ[R] D` under local Leibniz, cup-product compatibility, local orthogonality, and global reciprocity.
- `NumberTheory.selmerHeightPairing`, `NumberTheory.poitouTateSelmerPairing_bockstein_adj`, `NumberTheory.selmerHeightPairing_adj`: Nekovář's height pairing and Bockstein adjunction `⟨β y, z⟩ + (-1)^i ⟨y, β z⟩ = 0` in `D ⧸ t D`.
3. **Concrete `[Nontrivial]` witnesses (`Witnesses`)**:
- `NumberTheory.exists_nontrivial_selmer_complex_int`, `NumberTheory.exists_nontrivial_poitouTateSelmerPairing_quotPoly`, `NumberTheory.exists_not_selmer_smul_injective_quotPoly`, `NumberTheory.exists_not_selmerToGlob_injective_int`.

**Public declarations** (extracted from source; the module docstring lists none)

`cup_three_cocycle_d`, `quot_hglobLeibniz`, `quot_hlocLeibniz`, `quot_hresCup`, `quot_horth`, `quot_hinv_d`, `quot_hrec`, `poitouTateRaw`, `poitouTateRaw_def`, `poitouTateRaw_coboundary_indep`, `poitouTateSelmerPairing`, `poitouTateSelmerPairing_homologyπ`, `selmerHeightPairing`, `selmerHeightPairing_apply`, `poitouTateSelmerPairing_bockstein_adj`, `selmerHeightPairing_adj`, `exists_nontrivial_selmer_complex_int`, `exists_nontrivial_poitouTateSelmerPairing_quotPoly`, `exists_not_selmer_smul_injective_quotPoly`, `exists_not_selmerToGlob_injective_int`

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Nekovář 1993](https://doi.org/10.1007/978-1-4757-4271-8_8), *On p-adic height pairings*; [Nekovář 2000](https://doi.org/10.4310/ajm.2000.v4.n2.a11), *On the parity of ranks of Selmer groups*


### Complete Lattice of Selmer Structures and Relative Comparison Exact Sequences

`PaperLib.NumberTheory.Selmer.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Lattice.lean) · 53 public theorems · 6 definitions · 660 lines

This module equips Mazur–Rubin Selmer structures `LinearSelmerStructure R Hloc` with their pointwise complete lattice structure, establishes the order isomorphism with `∀ v : V, Submodule R (Hloc v)` and the Galois connection between `map` and `comap`, proves monotonicity, meet/infimum preservation, join superadditivity, and `S`-strict De Morgan laws for global Selmer modules `selmerModule loc F`, constructs relative localization maps and comparison exact sequences comparing `selmerModule loc F₁` and `selmerModule loc F₂` both globally across `V` and restricted to subsets `Δ : Set V` containing the disagreement locus, and exhibits an explicit counterexample to join additivity of global Selmer modules on `ℤ × ℤ` over `Bool`.

**Main declarations**

- `NumberTheory.LinearSelmerStructure.instCompleteLattice`: pointwise `CompleteLattice` structure on `LinearSelmerStructure R Hloc`, with `⊥ = strictSelmerStructure` and `⊤ = canonicalSelmerStructure`.
- `NumberTheory.LinearSelmerStructure.orderIsoPi`: order isomorphism `LinearSelmerStructure R Hloc ≃o ∀ v : V, Submodule R (Hloc v)`.
- `NumberTheory.LinearSelmerStructure.gc_map_comap`, `NumberTheory.LinearSelmerStructure.map_le_iff_le_comap`: Galois connection between covariant pushforward `LinearSelmerStructure.map` and contravariant pullback `LinearSelmerStructure.comap`.
- `NumberTheory.selmerModule_mono_of_le`, `NumberTheory.selmerModule_inf`, `NumberTheory.selmerModule_iInf`, `NumberTheory.selmerModule_sInf`, `NumberTheory.selmerModule_sup_ge`: monotonicity, meet and arbitrary infimum preservation, and join superadditivity of `selmerModule loc`.
- `NumberTheory.sigmaStrictSelmerStructure_anti`, `NumberTheory.sigmaStrictSelmerStructure_union`, `NumberTheory.sigmaStrictSelmerStructure_inter`: antitonicity and De Morgan laws for `sigmaStrictSelmerStructure`.
- `NumberTheory.relativeSelmerQuotientMap`, `NumberTheory.ker_relativeSelmerQuotientMap`, `NumberTheory.range_inclusion_eq_ker_relativeSelmerQuotientMap`, `NumberTheory.relativeSelmerQuotientEquivRange`: relative localization `R`-linear map on `selmerModule loc F₂`, its kernel `(selmerModule loc F₁).comap (selmerModule loc F₂).subtype`, exactness with `Submodule.inclusion`, and the induced `R`-linear equivalence onto its image.
- `NumberTheory.relativeSelmerQuotientMapOn`, `NumberTheory.relativeSelmerQuotientMapOn_apply_eq`, `NumberTheory.relativeSelmerComparisonMapOn`, `NumberTheory.relativeSelmerComparisonMapOn_injective`, `NumberTheory.relativeSelmerComparisonEquivRangeOn`: restricted relative localization map on `Δ : Set V`, its pointwise agreement with `relativeSelmerQuotientMap`, the induced comparison `R`-linear map, its injectivity when `F₁` and `F₂` agree outside `Δ`, and the resulting `R`-linear equivalence onto the restricted image.
- `NumberTheory.exists_selmerModule_sup_strict_gt`: concrete witness on `ℤ × ℤ` over `Bool` where `selmerModule loc F₁ ⊔ selmerModule loc F₂ < selmerModule loc (F₁ ⊔ F₂)`.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*


### Local Modifications of Mazur–Rubin Selmer Structures

`PaperLib.NumberTheory.Selmer.Modification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/Modification.lean) · 50 public theorems · 5 definitions · 556 lines

This module formalizes local modifications of `R`-linear Mazur–Rubin Selmer structures `LinearSelmerStructure R Hloc` along arbitrary subsets of places `V`: local replacement `F.replace C L`, relaxation `F.relax B`, and strictification `F.strictify A`. We establish their pointwise, lattice-level, and global submodule identities, empty/universal absorption and iterated union laws, commutativity on disjoint sets of places, exactness of the strictification evaluation map `strictifyEvalMap` and relaxation obstruction map `relaxObstructionMap`, transverse intersection identities `F ⊓ F[C ← L] = F_C` at local, lattice, and global Selmer levels, and concrete non-vacuity witnesses over `ℤ`.

**Main declarations**

- `NumberTheory.LinearSelmerStructure.replace`: local replacement `F.replace C L` taking `L.localCond v` for `v ∈ C` and `F.localCond v` for `v ∉ C`.
- `NumberTheory.LinearSelmerStructure.relax`: relaxation `F.relax B` defined as `F.replace B canonicalSelmerStructure`, imposing `⊤` at `v ∈ B` and retaining `F.localCond v` outside `B`.
- `NumberTheory.LinearSelmerStructure.strictify`: strictification `F.strictify A` defined as `F.replace A strictSelmerStructure`, imposing `⊥` at `v ∈ A` and retaining `F.localCond v` outside `A`.
- `NumberTheory.LinearSelmerStructure.strictify_eq_inf_sigmaStrict`, `NumberTheory.LinearSelmerStructure.strictify_le`, `NumberTheory.LinearSelmerStructure.strictify_le_sigmaStrict`, `NumberTheory.LinearSelmerStructure.le_relax`, `NumberTheory.LinearSelmerStructure.inf_replace_eq_strictify`: complete-lattice bridges for strictification, relaxation, and transverse local replacement.
- `NumberTheory.strictifyEvalMap`, `NumberTheory.ker_strictifyEvalMap`: `R`-linear evaluation map `selmerModule loc F →ₗ[R] ∀ v : A, F.localCond v.1` with kernel corresponding to `selmerModule loc (F.strictify A)`.
- `NumberTheory.relaxObstructionMap`, `NumberTheory.ker_relaxObstructionMap`: `R`-linear local obstruction map `selmerModule loc (F.relax B) →ₗ[R] ∀ v : B, Hloc v.1 ⧸ F.localCond v.1` with kernel corresponding to `selmerModule loc F`.
- `NumberTheory.LinearSelmerStructure.localCond_inf_replace_eq_strictify`, `NumberTheory.selmerModule_inf_replace_eq_strictify`: pointwise and global transverse intersection identities when `Disjoint (F.localCond v) (L.localCond v)` for all `v ∈ C`.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*


### Kato's Explicit Reciprocity Law and Bloch–Kato Selmer Vanishing When `L(f, 1) ≠ 0`

`PaperLib.NumberTheory.Selmer.NonvanishingSelmerTriviality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/NonvanishingSelmerTriviality.lean) · 29 public theorems · 15 definitions · 1,347 lines

This module formalizes Kato's explicit period–cotangent reciprocity law and deduces both the vanishing of the rational Bloch–Kato Selmer space `H¹_f(ℚ, V_f) = 0` (together with the vanishing of the rationalized integral Selmer module `K ⊗[𝒪] H¹_f(ℚ, T_f) = 0`) and the finiteness and explicit uniformizer-power annihilation of the `p`-primary discrete Bloch–Kato Selmer module `Sel(ℚ, W_f)` whenever the central or critical complex `L`-value `L(f, 1)` is nonzero, following K. Kato (*p-adic Hodge theory and values of zeta functions of modular forms*, *Astérisque*, vol. 295, Société Mathématique de France, 2004, Theorem 14.2) and K. Rubin (*Euler Systems*, Annals of Mathematics Studies, vol. 147, Princeton University Press, 2000, Theorem 3.5.4).

**Main declarations**

- `NumberTheory.Selmer.cotangentEvalMap`, `NumberTheory.Selmer.cotangentEvalEquiv`, `NumberTheory.Selmer.algebraicLValue`, `NumberTheory.Selmer.period_and_algebraicLValue_ne_zero_of_lValue_ne_zero`, `NumberTheory.Selmer.expDual_ne_zero_of_lValue_ne_zero`, `NumberTheory.Selmer.span_expDual_eq_top_of_lValue_ne_zero`: de Rham cotangent evaluation, algebraic `L`-ratio, period transfer from `L(f, 1) ≠ 0`, and spanning of the one-dimensional `p`-adic tangent space by `exp*(∂_p(loc_p(z_{f,1})))`.
- `NumberTheory.Selmer.restrictScalarsSelmerStructure`, `NumberTheory.Selmer.integralBlochKatoStructure`, `NumberTheory.Selmer.discreteBlochKatoStructure`, `NumberTheory.Selmer.integralToRationalSelmerMap`, `NumberTheory.Selmer.rationalToDiscreteSelmerMap`, `NumberTheory.Selmer.eq_bot_of_subspace_le_noetherian_submodule_dvr`, `NumberTheory.Selmer.isTorsion_integralSelmer_of_rationalSelmer_eq_bot`, `NumberTheory.Selmer.subsingleton_tensorProduct_integralSelmer_of_rationalSelmer_eq_bot`: Bloch–Kato lattice propagation across `0 → T_f → V_f → W_f → 0`, Noetherian DVR divisibility vanishing of `K`-subspaces inside finitely generated `𝒪`-submodules, and `K ⊗[𝒪] H¹_f(T_f) = 0`.
- `NumberTheory.Selmer.locDual_at_p_eq_zero_of_lValue_ne_zero`, `NumberTheory.Selmer.rational_selmer_eq_strictify_at_p_of_lValue_ne_zero`, `NumberTheory.Selmer.blochKato_rational_selmer_eq_bot_of_lValue_ne_zero`, `NumberTheory.Selmer.blochKato_rational_selmer_subsingleton_of_lValue_ne_zero`: Kato's rational Bloch–Kato Selmer vanishing theorem `H¹_f(ℚ, V_f) = 0` when `L(f, 1) ≠ 0`.
- `NumberTheory.Selmer.discrete_selmer_annihilated_by_pow_of_lValue_ne_zero`, `NumberTheory.Selmer.discrete_selmer_finite_and_card_dvd_of_lValue_ne_zero`, `NumberTheory.Selmer.discrete_selmer_eq_bot_of_isUnit_lValue`, `NumberTheory.Selmer.kato_bloch_kato_tower_vanishing_of_lValue_ne_zero`: `p`-primary discrete Selmer finiteness, `ϖ^(v_p(L^alg) + c)`-annihilation, unit-valuation integral Selmer triviality, and unified `T_f → V_f → W_f` tower vanishing.
- `NumberTheory.Selmer.threeLocalDvr`, `NumberTheory.Selmer.fiveLocalDvr`, `NumberTheory.Selmer.exists_threeLocal_dvr_nontrivial_selmer_and_rational_vanishing`, `NumberTheory.Selmer.exists_fiveLocal_dvr_unit_lValue_integral_and_rational_vanishing`, `NumberTheory.Selmer.exists_rank_one_blochKato_selmer_when_lValue_eq_zero`: two concrete non-degenerate DVR realizations over `ℤ_{(3)}` and `ℤ_{(5)}` with nonzero complex periods in `ℂ`, and a rank-one sharpness counterexample when `L(f, 1) = 0`.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Rubin-Style Height Formulae

`PaperLib.NumberTheory.Selmer.RubinFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/RubinFormula.lean) · 8 public theorems · 34 definitions · 1,485 lines

This module develops Rubin-style sum and single-place height formulae via Bockstein-normalized derivatives on top of `PaperLib.NumberTheory.Selmer.HeightPairing` and `PaperLib.NumberTheory.Selmer.SingularQuotient`, together with concrete nontrivial examples over `ℤ[X]`:

1. **Local singular compatibility and Rubin-style formulae (`LocalSingularAndRubin`)**:
- `NumberTheory.poitouTateSelmerPairing_singularQuotientDelta`: compatibility of `poitouTateSelmerPairing ∘ singularQuotientDelta` with the sum of `localSingularPairing`.
- `NumberTheory.exists_bocksteinNormalizedDeriv`, `NumberTheory.bocksteinDeriv`, `NumberTheory.bocksteinDeriv_spec`, `NumberTheory.bocksteinDeriv_eq_of_subsingleton_h0`: Bockstein-normalized derivative `D z̃` and uniqueness under `H^0(Ũ_p / t) = 0`.
- `NumberTheory.rubinStyle_sum_formula`, `NumberTheory.rubinStyle_single_place_formula`: Rubin-style sum and single-place height formulae expressing `selmerHeightPairing` via `localSingularPairing`.
2. **Concrete examples (`Witnesses`)**:
- `NumberTheory.exists_nontrivial_rubinStyle_single_place_poly_int`, `NumberTheory.exists_not_rubinStyle_single_place_poly_int`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_bocksteinNormalizedDeriv`, `bocksteinDeriv`, `bocksteinDeriv_spec`, `bocksteinDeriv_eq_of_subsingleton_h0`, `poitouTateSelmerPairing_singularQuotientDelta`, `rubinStyle_sum_formula`, `rubinStyle_single_place_formula`, `exists_nontrivial_rubinStyle_single_place_poly_int`, `exists_not_rubinStyle_single_place_poly_int`

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Nekovář 1993](https://doi.org/10.1007/978-1-4757-4271-8_8), *On p-adic height pairings*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*


### Singular Quotient Complexes, Connecting Maps, and Local Singular Pairings

`PaperLib.NumberTheory.Selmer.SingularQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/SingularQuotient.lean) · 15 public theorems · 16 definitions · 607 lines

This module develops Nekovář's singular quotient complexes `cone(U →[-g] Cloc)`, global-to-singular localization maps, singular connecting homomorphisms into Selmer cohomology, local singular pairings, and specialization `C / tC` compatibility on top of `PaperLib.NumberTheory.Selmer.Complex`:

1. **Singular quotient complexes (`SingularQuotient`)**:
- `NumberTheory.singularQuotientComplex`, `NumberTheory.singMk`, `NumberTheory.singFst`, `NumberTheory.singSnd`, `NumberTheory.singularQuotient_X_ext`, `NumberTheory.singularQuotientComplex_d_apply`, `NumberTheory.singularQuotientComplex_d_eq_zero_iff`: singular quotient complex `cone(U →[-g] Cloc)` and its cochain API.
- `NumberTheory.globToSingular`, `NumberTheory.globToSingular_homologyπ`, `NumberTheory.singularQuotientToSelmer`, `NumberTheory.singularQuotientDelta`, `NumberTheory.singularQuotientDelta_homologyπ`: global-to-singular localization and singular connecting homomorphism `∂ : H^i(∏ v, Ũ_v) ⟶ R^{i+1}Γ(res, g)`.
2. **Local singular pairings (`LocalSingular`)**:
- `NumberTheory.localSingularPairing`, `NumberTheory.localSingularPairing_homologyπ`: local singular pairing `H^i(Ũ'_v) →ₗ[R] H^{2-i}(U_v) →ₗ[R] D`.
3. **Specialization of singular quotient complexes (`SingularSpecialization`)**:
- `NumberTheory.quotSingularFwd`, `NumberTheory.quotSingularIso`, `NumberTheory.singularQuotientToSq`, `NumberTheory.singularQuotientToSq_f_apply`, `NumberTheory.piComplexProj_singularQuotientToSq_f`: isomorphism `(Ũ_v) / t(Ũ_v) ≅ Ũ_v(g mod t)` and multiplication-by-`t` map `Ũ_v / t ⟶ Ũ_v / t²`.

**Public declarations** (extracted from source; the module docstring lists none)

`singularQuotientCochain`, `singularQuotientComplex`, `singMk`, `singFst`, `singSnd`, `singFst_singMk`, `singSnd_singMk`, `singularQuotient_X_ext`, `singularQuotientComplex_d_apply`, `singularQuotientComplex_d_eq_zero_iff`, `globToSingularHom`, `globToSingularHom_apply`, `globToSingularChain`, `globToSingularChain_f_apply`, `globToSingular`, `globToSingular_homologyπ`, `singularQuotientToSelmerHom`, `singularQuotientToSelmerHom_apply`, `singularQuotientToSelmerChain`, `singularQuotientToSelmerChain_f_apply`, `singularQuotientToSelmer`, `singularQuotientDelta`, `singularQuotientDelta_homologyπ`, `localSingularPairing`, `localSingularPairing_homologyπ`, `quotSingularFwd`, `quotSingularFwd_quotMk`, `quotSingularIso`, `singularQuotientToSq`, `singularQuotientToSq_f_apply`, `piComplexProj_singularQuotientToSq_f`

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Nekovář 1993](https://doi.org/10.1007/978-1-4757-4271-8_8), *On p-adic height pairings*; [Nekovář 2000](https://doi.org/10.4310/ajm.2000.v4.n2.a11), *On the parity of ranks of Selmer groups*


### Poitou–Tate Reciprocity, Singular Quotient Pairings, and Euler-System Selmer Bounds

`PaperLib.NumberTheory.Selmer.SingularSelmerPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Selmer/SingularSelmerPairing.lean) · 47 public theorems · 16 definitions · 1,372 lines

This module develops local singular residue projections, transverse Kolyvagin local modifications, induced local singular pairings, Poitou–Tate global reciprocity annihilation for Kolyvagin derivative classes and base zeta elements, Pontryagin–Matlis fraction-quotient torsion duality, and the resulting index divisibility, Jordan–Hölder length, annihilator, and unit-valuation vanishing theorems for Bloch–Kato Selmer modules, following K. Rubin (*Euler Systems*, Annals of Mathematics Studies, vol. 147, Princeton University Press, 2000, Theorem 2.2.3) and K. Kato (*p-adic Hodge theory and values of zeta functions of modular forms*, *Astérisque*, vol. 295, Société Mathématique de France, 2004, Theorem 14.2).

**Main declarations**

- `NumberTheory.Selmer.singularResidueProj`, `NumberTheory.Selmer.transverseSingularMap`, `NumberTheory.Selmer.transverseSingularEquiv`, `NumberTheory.Selmer.kolyvaginModifiedStructure`, `NumberTheory.Selmer.inducedSingularPairing`: local singular residue projections, transverse Kolyvagin complements, Kolyvagin-modified Selmer structures, and induced local singular pairings.
- `NumberTheory.Selmer.kolyvagin_reciprocity_sum_eq_zero`, `NumberTheory.Selmer.kolyvagin_strict_at_p_sum_eq_zero`, `NumberTheory.Selmer.kolyvagin_single_prime_reciprocity`, `NumberTheory.Selmer.kolyvagin_single_prime_strict_at_p_eq_zero`, `NumberTheory.Selmer.zeta_base_class_local_orthogonality_at_p`, `NumberTheory.Selmer.strict_at_p_selmer_eq_bot_of_kolyvagin_detection`, `NumberTheory.Selmer.strict_at_p_selmer_annihilated_of_kolyvagin_defect`: Poitou–Tate global reciprocity annihilation laws for multi-prime Kolyvagin derivatives, single-prime Kolyvagin derivatives, and base zeta elements.
- `NumberTheory.Selmer.fractionQuotient`, `NumberTheory.Selmer.quotientSpanToFractionTorsion`, `NumberTheory.Selmer.quotientSpanEquivFractionTorsion`, `NumberTheory.Selmer.natCard_fractionTorsion_eq_quotient_span`, `NumberTheory.Selmer.length_fractionTorsion_eq_quotient_span`: discrete Pontryagin–Matlis dualizing module `K ⧸ R` and canonical `R`-linear isomorphism `R ⧸ (a) ≃ₗ[R] (K ⧸ R)[a]`.
- `NumberTheory.Selmer.dualExpElement`, `NumberTheory.Selmer.localTateFunctional`, `NumberTheory.Selmer.selmerQuotientStrictifyToTorsion`, `NumberTheory.Selmer.finite_selmer_of_expDual_ne_zero`, `NumberTheory.Selmer.natCard_selmer_dvd_index_mul_strict`, `NumberTheory.Selmer.length_selmer_le_addVal_add_length_strict`, `NumberTheory.Selmer.selmer_annihilated_by_defect_mul_expDual`, `NumberTheory.Selmer.selmer_eq_bot_of_isUnit_expDual`: dual exponential torsion embedding, Selmer index divisibility, discrete valuation ring length bound, defect-product annihilation, and unit-valuation Selmer vanishing.
- `NumberTheory.Selmer.exists_zmodNine_nontrivial_singular_selmer_bound`, `NumberTheory.Selmer.exists_int_fractionQuotient_nontrivial_selmer_bound`, `NumberTheory.Selmer.exists_infinite_selmer_when_expDual_eq_zero`: two concrete non-degenerate ground realizations over `ZMod 9` and `ℤ` / `ℚ ⧸ ℤ`, together with a sharpness counterexample exhibiting an infinite Selmer group when `exp*(loc_p(z_1)) = 0`.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


