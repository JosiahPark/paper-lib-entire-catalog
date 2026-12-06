# Crystalline GMA Selmer Fitting

Area `PaperLib.NumberTheory.CrystallineGMASelmerFitting` of DeepMind's PaperLib: 7 modules, 204 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FontaineAdmissibleSelmer` | 14 | Fontaine Period-Admissible Exact Categories |
| `OrdinaryCrystallineSelmer` | 29 | Cocycle Extensions, Baer Sum, and Exact-Category Crystalline GMA Realization |
| `OrdinaryFiltrationSelmer` | 38 | Greenberg Ordinary Filtrations, Sah's Lemma, and Ordinary GMA Purity |
| `PuritySelmerBounds` | 13 | End-to-End Multi-Place Ordinary Local Purity and Selmer Rank / Fitting Lower Bounds |
| `SelmerFittingBound` | 32 | GMA-to-Selmer Rank, Fitting Ideal, and Iwasawa Characteristic-Ideal Lower Bounds |
| `SemidirectGMAWitness` | 32 | Concrete Semidirect Block GMA and Exact Cohomological Selmer Equivalence |
| `UnramifiedCocyclePurity` | 46 | Unramified Inertia Cocycle Purity and Tame Monodromy Vanishing |

### Fontaine Period-Admissible Exact Categories

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.FontaineAdmissibleSelmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/FontaineAdmissibleSelmer.lean) · 14 public theorems · 9 definitions · 844 lines

This module develops Fontaine's Dieudonné functor `fontaineDieudonne B ρ = (B ⊗_F V)^G`, proves Artin–Fontaine comparison injectivity and the dimension bound `dim_{B^G} D_B(ρ) ≤ dim_F V`, defines `IsPeriodAdmissible B ρ`, proves that `B`-admissible representations form a closed exact category `periodAdmissibleCategory`, and provides a concrete sharpness witness over `ℚ`, strictly under standard Lean axioms.

**Main declarations**

- `periodFixedField`, `periodElemLin`, `periodDiagLin`, `fontaineDieudonne`, `fontaineComparisonMap`, `injective_fontaineComparisonMap`, `finiteDimensional_fontaineDieudonne`, `finrank_fontaineDieudonne_le`, `IsPeriodAdmissible`, `isPeriodAdmissible_trivial`, `exists_not_isPeriodAdmissible`: self-contained Fontaine Dieudonné functor and `B`-admissibility.
- `periodAdmissibleCategory`, `periodAdmissibleCategory_mem_def`, `periodAdmissibleCategory_mem_iff`: Fontaine's exact category of `B`-admissible representations.
- `exists_periodAdmissibleCategory_rat_witness`: non-vacuity and sharpness witness over `ℚ`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*


### Cocycle Extensions, Baer Sum, and Exact-Category Crystalline GMA Realization

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.OrdinaryCrystallineSelmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/OrdinaryCrystallineSelmer.lean) · 29 public theorems · 13 definitions · 1,034 lines

This module constructs the genuine block-upper-triangular extension space `CocycleExtSpace` with Baer sum, defines the category-cut local cohomology subspace `categorySelmerH1` for any closed exact category `ExactRepCategory`, and proves Bellaïche–Chenevier Lemma 1.5.8 / Urban Prop. 3.2 via `GMAQuotientRep`, strictly under standard Lean axioms.

**Main declarations**

- `MatrixRepSpace`, `CocycleExtSpace`, `cocycleExtRep`, `cocycleExtEquivOfCoboundary`, `baerPullbackFiltration`, `baerSumSurjection`, `categorySelmerH1`: genuine block-upper-triangular extension representations, Baer sum, and the `k`-subspace `H¹_𝒞(G, Ad(ρ₁, ρ₂; k))`.
- `gmaCocycleInK`, `GMAQuotientRep`, `gmaCocycleClass_mem_categorySelmerH1`, `gmaCocycleClass_mem_categorySelmerH1_of_quotient`: ambient GMA quotient realization theorem.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


### Greenberg Ordinary Filtrations, Sah's Lemma, and Ordinary GMA Purity

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.OrdinaryFiltrationSelmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/OrdinaryFiltrationSelmer.lean) · 38 public theorems · 13 definitions · 765 lines

This module develops two-step ordinary filtrations, wrapped subrepresentations and quotients, functorial pushforward on algebraic `FirstCohomology`, Greenberg's ordinary and strict local Selmer subspaces, Sah's Lemma, automatic ordinary / unramified purity for Bellaïche–Chenevier GMA extension cocycle classes under separated inertial characters, and closed exact categories of representations, strictly under standard Lean axioms.

**Main declarations**

- `OrdinaryFiltration`, `SubRep`, `OrdinaryQuotient`: `G`-stable `R`-submodules `Fil⁺ V ≤ V` and wrapped subrepresentation / quotient carriers avoiding orphan instances on `Submodule.Quotient`.
- `cocycleMapLinearMap`, `cohomMapLinearMap`: functorial pushforward on `FirstCohomology`.
- `greenbergOrdinaryH1`, `greenbergStrictH1`, `greenbergStrictH1_le_greenbergOrdinaryH1`, `unramifiedH1_le_greenbergOrdinaryH1`: Greenberg ordinary and strict local conditions.
- `firstCohomology_eq_bot_of_central_aut`, `mem_greenbergOrdinaryH1_of_central_aut`: Sah's Lemma and automatic membership in `greenbergOrdinaryH1`.
- `gmaCocycleClass_mem_greenbergOrdinaryH1_of_upperRight_filPlus`, `gmaCocycleClass_mem_greenbergOrdinaryH1_of_separated_chars`, `gmaCocycleClass_mem_unramifiedH1_of_distinct_inertial_chars`: local ordinary and unramified purity for GMA extension classes.
- `exists_strict_lt_greenbergOrdinaryH1_and_sah_witness`: non-vacuity and sharpness witness.
- `RepObj`, `ExactRepCategory`: bundled `k`-linear `G`-representations and closed exact categories.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


### End-to-End Multi-Place Ordinary Local Purity and Selmer Rank / Fitting Lower Bounds

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.PuritySelmerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/PuritySelmerBounds.lean) · 13 public theorems · 5 definitions · 793 lines

This entry module assembles local unramified purity at places `v ∉ Σ`, tame weight-purity at bad places `v ∈ Σ \ {p}`, and Greenberg ordinary purity at `p`-adic places `v ∣ p` for Bellaïche–Chenevier generalized matrix algebra (GMA) extension classes into end-to-end global Selmer rank, discrete-valuation-ring Fitting-ideal, and Iwasawa characteristic-ideal lower bounds (Ribet, Bellaïche–Chenevier, Skinner–Urban, Hsieh), strictly under standard Lean axioms. Exact-category crystalline multi-place Selmer bounds live in `PaperLib.NumberTheory.CrystallineGMASelmerFitting.CrystallineSelmerBounds`, and concrete arithmetic non-vacuity witnesses live in `PaperLib.NumberTheory.CrystallineGMASelmerFitting.SemidirectGMAWitness`.

**Main declarations**

- **Multi-place local purity and global Ribet–Bellaïche–Chenevier ordinary Selmer rank bounds**:
- `MultiPlaceIdx`, `TameQRatioDisjoint`, `gmaMultiPlaceHloc`, `gmaMultiPlaceLoc`, `gmaOrdinarySelmerStructure`: unified multi-place localization and Greenberg ordinary Selmer structure across unramified places `v ∉ Σ`, tame monodromy-controlled bad places `v ∈ Σ \ {p}`, and `p`-adic ordinary places `v ∣ p`.
- `gmaCocycleClass_mem_gmaOrdinarySelmerStructure`, `algebraMap_residueField_eq_zero_of_mem`, `ribet_bellaicheChenevier_ordinary_selmer_nonvanishing`, `ribet_bellaicheChenevier_ordinary_selmer_rank_ge`: global non-vanishing and rank lower bounds under multi-place ordinary purity.
- **End-to-end DVR Fitting-ideal and Iwasawa characteristic-ideal lower bounds**:
- `skinnerUrban_dvr_fitting_and_card_lower_bound`: Fitting ideal `Fitt₀(X_S) ≤ (ϖ^m)` and cardinality bound `#(𝒪 / ϖ^m) ≤ #Sel_S` from multi-place GMA local purity.
- `skinnerUrban_hsieh_iwasawa_charIdeal_divisibility`: height-one prime-by-prime Iwasawa divisibility `char_Λ(X_S) ≤ (L_Eis)` and `Fitt₀(X_S) ≤ (L_Eis)` over any Noetherian UFD `Λ`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


### GMA-to-Selmer Rank, Fitting Ideal, and Iwasawa Characteristic-Ideal Lower Bounds

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.SelmerFittingBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/SelmerFittingBound.lean) · 32 public theorems · 4 definitions · 1,152 lines

This module connects Bellaïche–Chenevier block generalized matrix algebra (GMA) extension cocycles to Mazur–Rubin Selmer modules, Fitting ideals over discrete valuation ring quotients, and Iwasawa characteristic-ideal divisibility via height-one localization, using strictly standard Lean axioms.

**Main declarations**

- **Single-point Bloch–Kato Selmer rank and non-vanishing**:
- `gmaCocycleClassSLinear`, `gmaCocycleClassToSelmer`, `gmaCocycleClassToSelmerSLinear`, `gmaCocycleClassQuotientToSelmer` and their `_injective` theorems.
- `finrank_selmerModule_ge_of_gma_quotient`, `finrank_selmerModule_ge_of_gma`, `selmerModule_ne_bot_of_gma_nontrivial`, `selmerModule_ne_bot_of_local_gma_nontrivial`, `finrank_selmerModule_ge_of_linearIndependent_arcs`.
- **Fitting ideal and cardinality lower bounds over DVR quotients**:
- `fittingIdeal_zero_le_of_surjective`, `fittingIdeal_zero_le_ideal_of_surjective_quotient`, `card_selmerModule_ge_of_gma_surjection`.
- `module_baer_dvr_quotient`, `module_baer_dvr_quotient_pow`, `exists_linearMap_surjective_dual_of_dvr_quotient_embedding`, `exists_linearMap_surjective_dual_of_dvr_pow_embedding`, `exists_linearMap_surjective_dual_of_dvr_maximalIdeal_pow_embedding`.
- `fittingIdeal_zero_le_pow_of_gma`, `fittingIdeal_zero_le_pow_and_card_ge_of_gma`.
- **Iwasawa characteristic-ideal divisibility via height-one localization**:
- `le_length_of_surjective_quotient_maximalIdeal_pow`, `le_length_of_surjective_quotient_pow`, `charIdeal_le_span_of_heightOne_surjections`, `charIdeal_le_span_of_heightOne_gma_data`.
- **Non-vacuity witnesses**:
- `module_baer_padicInt_quotient_pow`, `padicInt_dvr_fitting_witness`, `int_quotient_twelve_heightOne_charIdeal_witness`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*


### Concrete Semidirect Block GMA and Exact Cohomological Selmer Equivalence

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.SemidirectGMAWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/SemidirectGMAWitness.lean) · 32 public theorems · 16 definitions · 728 lines

This module constructs the canonical semidirect upper-triangular group `UpperTriGroup R χ = R ⋊_χ H` for any commutative ring `R`, group `H`, and character `χ : H →* Rˣ`, equips it with a canonical unit representation (faithful whenever `χ` is injective) into the `1 × 1` block GMA `blockGMA (Fin 1) (Fin 1) ⊤ ⊥`, proves surjectivity of `R[UpperTriGroup R χ] → A` whenever `χ(u₀) - 1` is a unit in `R`, and establishes an exact `R`-linear equivalence `R ≃ₗ[R] selmerModule` for its canonical two-place cohomological Selmer structure (locally split on the diagonal subgroup `H` and `R`-linear on the abelian normal subgroup `R × {1}`), strictly under standard Lean axioms.

**Main declarations**

- `UpperTriGroup`, `UpperTriGroup.diagHom`, `UpperTriGroup.normalHom`: the semidirect upper-triangular group `R ⋊_χ H` together with its diagonal (`H`) and abelian normal (`R × {1}`) subgroup embeddings.
- `UpperTriGroup.hBC_top_bot`, `UpperTriGroup.reducibilityIdeal_top_bot`, `UpperTriGroup.mkGMA`, `UpperTriGroup.gmaRep`: the canonical block-GMA representation `(b, u) ↦ [[1, b], [0, χ u]]` (faithful whenever `χ` is injective).
- `UpperTriGroup.monoidAlgebraLift_surjective`: surjectivity of `R[G] → A` when `IsUnit (χ u₀ - 1)`.
- `UpperTriGroup.normalScalarClassMap`, `UpperTriGroup.normalLinearH1`, `UpperTriGroup.normalEvalMap`: cohomological `R`-linearity submodule and evaluation functionals on `H¹(Multiplicative R, Ad|_N)`.
- `UpperTriGroup.UpperTriPlace`, `UpperTriGroup.upperTriHloc`, `UpperTriGroup.upperTriLoc`, `UpperTriGroup.upperTriSelmerStructure`, `UpperTriGroup.mem_upperTriSelmerModule_iff`: two-place cohomological Selmer system imposing local splitting on `diagHom` and `R`-linearity on `normalHom`.
- `UpperTriGroup.gmaCocycleClass_mem_upperTriSelmerStructure`, `UpperTriGroup.upperTriSelmerEquiv`: local purity and exact `R`-linear Selmer equivalence.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*


### Unramified Inertia Cocycle Purity and Tame Monodromy Vanishing

`PaperLib.NumberTheory.CrystallineGMASelmerFitting.UnramifiedCocyclePurity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CrystallineGMASelmerFitting/UnramifiedCocyclePurity.lean) · 46 public theorems · 14 definitions · 1,148 lines

This module develops functorial pullback on `FirstCohomology`, the unramified cohomology submodule `unramifiedH1` for an inertia homomorphism `ι : I →* D`, inflation–restriction exactness, local unramified purity of Bellaïche–Chenevier GMA extension cocycle classes, tame Frobenius–inertia monodromy vanishing under `q`-ratio disjointness, monodromy vanishing on `LocalWeilDeligneRep` over canonical `TauCeti.ClassFieldTheory.WeilGroup`, and weight-purity `H¹_f = H¹_ur` from vanishing dual invariants, strictly under standard Lean axioms.

**Main declarations**

- `PullbackAction`, `cocyclePullbackLinearMap`, `cohomPullbackLinearMap`, `cohomPullbackLinearMap_id`, `cohomPullbackLinearMap_comp`: functorial cohomology pullback.
- `unramifiedH1`, `inflation_restriction_exact`: unramified `H¹` and inflation–restriction.
- `gmaCocycleClass_mem_unramifiedH1_of_upperRight_zero`, `gmaCocycleClass_mem_unramifiedH1_of_inertia_trivial`, `gmaCocycleClass_pullback_mem_unramifiedH1_of_upperRight_zero`, `gmaCocycleClass_pullback_mem_unramifiedH1_of_inertia_trivial`: GMA unramified purity.
- `tame_monodromy_commutation`, `frobTwistedIntertwiner`, `tame_monodromy_eq_zero_of_q_ratio_disjoint`, `frobTwistedIntertwiner_injective_of_ne_q_mul`, `frobTwistedIntertwiner_injective_of_diag_eigenvalue_disjoint`: tame splitting under `q`-ratio disjointness.
- `localWeilNormChar`, `chosenGeomFrob`, `LocalWeilDeligneRep`, `localWeilDeligneRep_intertwiner_eq_zero_of_q_ratio_disjoint`, `localWeilDeligneRep_intertwiner_eq_zero_at_chosenGeomFrob`: Weil–Deligne monodromy vanishing.
- `h1f_eq_unramifiedH1_of_dual_invariants_zero`: weight-purity `H¹_f = H¹_ur`.
- `exists_tame_q_ratio_disjoint_splitting_and_sharpness_witness`, `exists_unramified_blockGMA_cocycle_witness`, `exists_localWeilDeligneRep_monodromy_vanishing_and_sharpness_witness`: non-vacuity and sharpness witnesses.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


