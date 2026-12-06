# Ideal

Area `PaperLib.Order.Ideal` of DeepMind's PaperLib: 5 modules, 271 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 40 | Ideals on Power Sets, Admissibility, Maximal Dichotomy, and P-Ideals |
| `GratzerSchmidtStandardCon/StandardNeutralIdeals` | 74 | Grätzer–Schmidt Standard and Neutral Lattice Ideals and Hashimoto's Theorem |
| `GrilletStandardDistIdeal/StandardDistributiveNeutralLatticeIdealCongr` | 82 | Grätzer–Schmidt Standard, Distributive, and Neutral Ideals, Congruences, and Ideal Frames |
| `NachbinPrimeSeparation/BirkhoffNachbinSeparation` | 24 | Order Ideals, Prime Separation, and Nachbin's Theorem |
| `Submeasure` | 51 | Submeasures, Lower Semicontinuous Submeasures, and Exhaustive $P$-Ideals |

### Ideals on Power Sets, Admissibility, Maximal Dichotomy, and P-Ideals

`PaperLib.Order.Ideal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ideal/Basic.lean) · 40 public theorems · 8 definitions · 838 lines

This module develops foundational theory for ideals on power sets (`Order.Ideal (Set α)`), connecting `Order.Ideal.finite`, `Filter.negligibleIdeal`, and `Order.Ideal.complFilter` to admissibility (`Order.Ideal.IsAdmissible`), the maximal ideal dichotomy, $P$-ideals (`Order.Ideal.IsPIdeal`) and their equivalence with `Filter.HasCountablePseudointersections`, the natural density zero ideal (`Order.Ideal.densityZero`), summable ideals (`Order.Ideal.summableIdeal`), and analytic ideals on $\mathbb{N}$ (`Order.Ideal.IsAnalytic`).

**Main declarations**

- `Order.Ideal.finite_eq_negligibleIdeal_cofinite`: identification of `Order.Ideal.finite α` with `(Filter.cofinite : Filter α).negligibleIdeal`.
- `Order.Ideal.IsAdmissible`, `Order.Ideal.isAdmissible_iff`, `Order.Ideal.isAdmissible_iff'`, `Order.Ideal.IsAdmissible.mem_of_finite`, `Order.Ideal.IsAdmissible.singleton_mem`, `Order.Ideal.IsAdmissible.infinite_of_notMem`,
- `Order.Ideal.isAdmissible_iff_complFilter_isFree`, `Order.Ideal.isAdmissible_iff_complFilter_le_atTop`, `Order.Ideal.isAdmissible_finite`, `Order.Ideal.isAdmissible_negligibleIdeal_of_isFree`: proper ideals containing all finite subsets and their equivalence with free dual filters.
- `Order.Ideal.IsMaximal.mem_or_compl_mem`, `Order.Ideal.isMaximal_iff_mem_or_compl_mem`, `Order.Ideal.IsMaximal.notMem_compl_iff`, `Order.Ideal.IsMaximal.compl_notMem_iff`: maximal ideal dichotomy on `Set α`.
- `Order.Ideal.IsPIdeal`, `Order.Ideal.isPIdeal_def`, `Order.Ideal.isPIdeal_iff`, `Order.Ideal.isPIdeal_iff_complFilter_hasCountablePseudointersections`, `Order.Ideal.isPIdeal_finite`, `Order.Ideal.exists_isAdmissible_not_isPIdeal_nat`: $P$-ideals, duality with countable pseudo-intersections, $P$-idealness of the finite ideal, and an explicit admissible non-$P$-ideal on $\mathbb{N}$.
- `Order.Ideal.densityZero`, `Order.Ideal.densityZero_def`, `Order.Ideal.mem_densityZero_iff`, `Order.Ideal.mem_densityZero_iff_hasAsymptoticDensity`, `Order.Ideal.isAdmissible_densityZero`, `Order.Ideal.finite_lt_densityZero`, `Order.Ideal.not_isMaximal_densityZero`, `Order.Ideal.isPIdeal_densityZero`: properties of the upper natural density zero ideal on $\mathbb{N}$.
- `Order.Ideal.summableIdeal`, `Order.Ideal.summableIdeal_def`, `Order.Ideal.mem_summableIdeal_iff`, `Order.Ideal.isAdmissible_summableIdeal_iff`, `Order.Ideal.isAdmissible_summableIdeal_harmonic`, `Order.Ideal.finite_lt_summableIdeal_harmonic`, `Order.Ideal.not_isMaximal_summableIdeal_harmonic`: summable ideals dual to `Filter.summableFilter` and harmonic series witnesses.
- `Order.Ideal.IsAnalytic`, `Order.Ideal.isAnalytic_def`, `Order.Ideal.isAnalytic_iff`, `Order.Ideal.isAnalytic_iff_analyticSet_cantor`, `Order.Ideal.isAnalytic_of_isBoldfacePi0`, `Order.Ideal.isAnalytic_of_isBoldfaceSigma0`, `Order.Ideal.isAnalytic_finite`, `Order.Ideal.isAnalytic_summableIdeal`, `Order.Ideal.isAnalytic_densityZero`, `Order.Ideal.not_isAnalytic_of_isAdmissible_isMaximal`: analytic ideals on $\mathbb{N}$, Cantor-space and Borel criteria, analyticity of the finite, summable, and density-zero ideals, and non-analyticity of maximal admissible ideals.

**Sources**: [Farah 2000](https://doi.org/10.1090/memo/0702), *Analytic quotients: theory of liftings for quotients over analytic ideals on the integers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Solecki 1999](https://doi.org/10.1016/s0168-0072(98)00051-7), *Analytic ideals and their applications*


### Grätzer–Schmidt Standard and Neutral Lattice Ideals and Hashimoto's Theorem

`PaperLib.Order.Ideal.GratzerSchmidtStandardCon.StandardNeutralIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ideal/GratzerSchmidtStandardCon/StandardNeutralIdeals.lean) · 74 public theorems · 10 definitions · 1,226 lines

This module builds on the canonical lattice-ideal hierarchy (`Order.DavisBekicPriestley.IsDistributiveLatticeIdeal`, `Order.DavisBekicPriestley.IsStandardLatticeIdeal`, `Order.DavisBekicPriestley.IsNeutralLatticeIdeal`, and `Order.DavisBekicPriestley.standardIdealRel`) in an arbitrary lattice $L$ (without assuming a bottom element except when identifying ideal congruence classes with bottom-element classes). It establishes principal-ideal characterizations, meet closure of standard ideals, dual-distributive ideals and the four-way neutral factorization characterization, the bundled `LatticeCon L` congruence $\Theta_I$ with its injective kernel embedding, Hashimoto's characterization of distributive lattices via ideal congruence kernels, and sharp finite separation witnesses on $N_5$, $M_3$, and $\mathrm{Bool} \times \mathrm{Bool}$. All proofs use only standard Lean axioms.

**Main declarations**

- **Principal-ideal characterizations, dual-distributive ideals, and closure**:
- `principal_inf`, `isDistributiveLatticeIdeal_iff_principal`, `isDistributiveLatticeIdeal_iff_elem`, `isDistributiveLatticeIdeal_principal_iff`, `isDistributiveLatticeIdeal_sup`, `IsDualDistributiveIdeal`, `isDualDistributiveIdeal_principal_iff`, `IsDualDistributiveIdeal.inf`, `isStandardLatticeIdeal_principal_iff`, `isStandardLatticeIdeal_iff_isDistributive_and_injectivePair`, `isStandardLatticeIdeal_inf`, `isNeutralLatticeIdeal_iff_isNeutral`, and `isNeutralLatticeIdeal_principal_iff`.
- **Neutral ideals and triple-distributive factorization**:
- `neutralFactorHom` and `isNeutralLatticeIdeal_tripleDist_embedFactor`.
- **Bundled Grätzer–Schmidt congruence $\Theta_I$ and injective kernel embedding**:
- `standardIdealRel_iff_exists`, `IsIdealCongrClass`, `IsCongruenceKernel`, `congrBotIdeal`, `standardCongr`, `standardCongr_iff_exists_sup_eq`, `isStandardLatticeIdeal_iff_exists_latticeCon_standardIdealRel`, `gratzerSchmidt_standardIdeal_uniqueCongrKernel`, and `standardIdealCongrEmbedding`.
- **Hashimoto's theorem and congruence-lattice distributivity**:
- `not_isCongruenceKernel_principal_of_isPentagonConfig`, `not_isCongruenceKernel_principal_of_isDiamondTuple`, `standardCongrHomOfDistrib`, `standardCongrEmbeddingOfDistrib`, `hashimoto_distributive_tfae`, `isDistributiveLattice_latticeCon`, and `distributiveLattice_allIdealsStandard_congrLat`.
- **Sharp separation and non-vacuity witnesses**:
- Strict separations on `PentagonN5`, `ModularM (Fin 3)`, and `Bool × Bool`.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer & Schmidt 1964](https://doi.org/10.1007/bf02066675), *Standard ideals in lattices*


### Grätzer–Schmidt Standard, Distributive, and Neutral Ideals, Congruences, and Ideal Frames

`PaperLib.Order.Ideal.GrilletStandardDistIdeal.StandardDistributiveNeutralLatticeIdealCongr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ideal/GrilletStandardDistIdeal/StandardDistributiveNeutralLatticeIdealCongr.lean) · 82 public theorems · 12 definitions · 1,347 lines

This module formalizes the Grätzer–Schmidt hierarchy of ideals in arbitrary lattices and the algebraic coherent frame structure of the ideal lattice of a bounded distributive lattice:

1. **Grätzer–Schmidt ideal hierarchy (`[Lattice L]`)**:
- Defines `IsDistributiveLatticeIdeal`, `IsStandardLatticeIdeal`, `IsDuallyStandardLatticeIdeal`, and `IsNeutralLatticeIdeal` on `Order.Ideal L`, together with `_def` / `@[simp, grind =] _iff` APIs, closure properties (`⊤`, `⊥`, distributive lattices, meets/joins of neutral ideals, joins of standard ideals), cancellation, the implication chain `IsNeutralLatticeIdeal → IsStandardLatticeIdeal → IsDistributiveLatticeIdeal`, `isNeutralLatticeIdeal_iff_standard_and_duallyStandard`, `isNeutralLatticeIdeal_iff_latticeEmbedding`, and Grätzer's elementwise characterization `isStandardLatticeIdeal_iff_elementwise`.
2. **Grätzer–Schmidt congruence kernel (`grätzerSchmidt_standardIdeal_congrKernel`)**:
- Defines `IsLatticeCongr` and `standardIdealRel I`, and proves `IsStandardLatticeIdeal I ↔ IsLatticeCongr (standardIdealRel I)` together with the `[OrderBot L]` reformulation, identification of `I` as a congruence class, and minimality among lattice congruences collapsing `I`.
3. **Pentagon separation witnesses (`PentagonLattice`)**:
- Constructs the five-element non-modular pentagon lattice $N_5$ and proves strict separation witnesses showing `Neutral ⊊ Standard ⊊ Distributive ⊊ All Ideals`, alongside nontrivial neutral ideal witnesses on `Fin 3` and `Bool × Bool`.
4. **Ideal frame of a distributive lattice (`distributiveLattice_idealLattice_frame`)**:
- Characterizes `sSup` in `Order.Ideal L`, proves the infinite frame distributive law `inf_sSup_ideal_eq`, constructs the non-instance `idealFrame`, characterizes compact ideals as principal ideals (`isCompactElement_ideal_iff_principal`), proves `isCompactlyGenerated_ideal` and coherence (`isCompactElement_ideal_inf`, `isCompactElement_ideal_top`), and packages `distributiveLattice_idealLattice_frame` with concrete `Fin 3` and `Bool` witnesses.

**Main declarations**

- `Order.DavisBekicPriestley.IsDistributiveLatticeIdeal`, `Order.DavisBekicPriestley.IsStandardLatticeIdeal`, `Order.DavisBekicPriestley.IsDuallyStandardLatticeIdeal`, `Order.DavisBekicPriestley.IsNeutralLatticeIdeal`: Grätzer–Schmidt ideal classes and API.
- `Order.DavisBekicPriestley.isNeutralLatticeIdeal_iff_standard_and_duallyStandard`, `Order.DavisBekicPriestley.isNeutralLatticeIdeal_iff_latticeEmbedding`, `Order.DavisBekicPriestley.isStandardLatticeIdeal_iff_elementwise`: characterizations.
- `Order.DavisBekicPriestley.IsLatticeCongr`, `Order.DavisBekicPriestley.standardIdealRel`, `Order.DavisBekicPriestley.grätzerSchmidt_standardIdeal_congrKernel`: congruence kernel theorem and minimality.
- `Order.DavisBekicPriestley.PentagonLattice`: explicit $N_5$ separation witnesses.
- `Order.DavisBekicPriestley.idealFrame`, `Order.DavisBekicPriestley.isCompactElement_ideal_iff_principal`, `Order.DavisBekicPriestley.distributiveLattice_idealLattice_frame`: algebraic coherent frame of ideals of a distributive lattice.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Grätzer & Schmidt 1964](https://doi.org/10.1007/bf02066675), *Standard ideals in lattices*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*


### Order Ideals, Prime Separation, and Nachbin's Theorem

`PaperLib.Order.Ideal.NachbinPrimeSeparation.BirkhoffNachbinSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ideal/NachbinPrimeSeparation/BirkhoffNachbinSeparation.lean) · 24 public theorems · 5 definitions · 683 lines

This module develops the lattice-theoretic foundations of order ideals and prime filters on lattices and distributive lattices inside `namespace PaperLib.Order.Ideal`, culminating in the algebraic frame structure of `Order.Ideal L`, Stone–Birkhoff prime filter separation and order recovery (reusing `DistribLattice.prime_ideal_of_disjoint_filter_ideal` from `Mathlib.Order.PrimeSeparator`), prime ideal / prime filter complementation duality, Nachbin's characterization of Boolean algebras among bounded distributive lattices, and non-distributive / non-Boolean separation counterexamples on `Fin 3` and `PaperLib.Order.DiamondM3`.

**Main definitions**

- `PaperLib.Order.Ideal.idealDistribLattice`: explicit `DistribLattice (Order.Ideal L)` structure for any distributive lattice `L`, extending the canonical lattice instance.
- `PaperLib.Order.Ideal.idealFrame`: explicit `Order.Frame (Order.Ideal L)` structure for any distributive lattice `L` with bottom, extending the canonical complete lattice instance.
- `PaperLib.Order.Ideal.primeIdealOrderIsoDualPrimeFilter`: order isomorphism between prime order ideals and the order dual of prime order filters on any preorder.

**Main results**

- `PaperLib.Order.Ideal.isIdeal_sUnion_of_isChain`, `PaperLib.Order.Ideal.coe_sSup_of_isChain`, `PaperLib.Order.Ideal.mem_ideal_sSup_iff`: chain unions and finite-join membership for arbitrary suprema in `Order.Ideal L`.
- `PaperLib.Order.Ideal.ideal_inf_sup_eq`, `PaperLib.Order.Ideal.ideal_inf_sSup_eq`, `PaperLib.Order.Ideal.idealDistribLattice_toLattice`, `PaperLib.Order.Ideal.idealFrame_toCompleteLattice`, `PaperLib.Order.Ideal.isCompact_principal_ideal`, `PaperLib.Order.Ideal.ideal_eq_iSup_principal`: binary and infinite frame distributivity, compactness of principal ideals, and principal generation in `Order.Ideal L`.
- `PaperLib.Order.Ideal.birkhoffStone_distributive_primeFilterSeparation`, `PaperLib.Order.Ideal.exists_primeIdeal_separating_of_not_le`, `PaperLib.Order.Ideal.le_iff_forall_primeIdeal_mem`: prime filter separation, element separation, and Stone order recovery on distributive lattices.
- `PaperLib.Order.Ideal.isPrime_ideal_iff_compl_isPrime_pfilter`, `PaperLib.Order.Ideal.isPrime_pfilter_iff_compl_isPrime_ideal`: set-theoretic complementation duality between prime ideals and prime filters on preorders.
- `PaperLib.Order.Ideal.nachbin_boundedDistribLattice_isBoolean_iff_prime_eq_maximal`, `PaperLib.Order.Ideal.nachbin_exists_booleanAlgebra_iff_prime_eq_maximal`: Nachbin's characterization that a bounded distributive lattice is complemented (equivalently, admits a compatible `BooleanAlgebra` structure) if and only if every prime order ideal is maximal.
- `PaperLib.Order.Ideal.not_complementedLattice_fin3`, `PaperLib.Order.Ideal.diamondM3_not_ideal_inf_sup_eq`, `PaperLib.Order.Ideal.diamondM3_no_primeIdeal`, `PaperLib.Order.Ideal.diamondM3_no_primeIdeal_separating`: sharpness counterexamples on the three-element chain `Fin 3` and the five-element diamond lattice `PaperLib.Order.DiamondM3`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Submeasures, Lower Semicontinuous Submeasures, and Exhaustive $P$-Ideals

`PaperLib.Order.Ideal.Submeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ideal/Submeasure.lean) · 51 public theorems · 8 definitions · 1,037 lines

This module develops submeasures on power sets (`Order.Submeasure`), lower semicontinuous submeasures (lscsms) on `ℕ` (`Order.Submeasure.IsLsc`), their exhaustive ideals (`Order.Submeasure.exhIdeal`), countable subadditivity of every lscsm, the $P$-ideal property and $\boldsymbol{\Pi}^0_3$ ($F_{\sigma\delta}$) analyticity of `φ.exhIdeal`, explicit lscsm realizations of `Order.Ideal.finite ℕ`, `Order.Ideal.densityZero`, and `Order.Ideal.summableIdeal s`, and the resulting class `Order.Ideal.IsLscExhIdeal` of exhaustive ideals of lower semicontinuous submeasures on `ℕ`. All results are proved in PaperLib under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.Submeasure`: submeasures `φ : Set α → ℝ≥0∞` vanishing on `∅`, monotone, finitely subadditive, and finite on singletons, with `FunLike`, `@[ext]`, and finite-union API.
- `Order.Submeasure.IsLsc`: lower semicontinuous submeasures on `ℕ`.
- `Order.Submeasure.exhIdeal`: the exhaustive ideal `Exh(φ)` on `Set ℕ`.
- `Order.Submeasure.finSubmeasure`, `Order.Submeasure.cardSubmeasure`, `Order.Submeasure.densitySubmeasure`, `Order.Submeasure.summableSubmeasure`: explicit lscsm realizations of the finite, density-zero, and summable ideals on `ℕ`.
- `Order.Ideal.IsLscExhIdeal`: ideals on `ℕ` realized as exhaustive ideals of lscsms.

**Main results**

- `Order.Submeasure.IsLsc.iUnion_le`: countable subadditivity of lower semicontinuous submeasures.
- `Order.Submeasure.IsLsc.isPIdeal_exhIdeal`: every `φ.exhIdeal` for an lscsm `φ` is a $P$-ideal.
- `Order.Submeasure.IsLsc.isBoldfacePi0_three_cantorSet_exhIdeal`, `Order.Submeasure.IsLsc.isAnalytic_exhIdeal`: $\boldsymbol{\Pi}^0_3$ Cantor-space Borel complexity and analyticity of `φ.exhIdeal`.
- `Order.Ideal.isLscExhIdeal_finite`, `Order.Ideal.isLscExhIdeal_densityZero`, `Order.Ideal.isLscExhIdeal_summableIdeal`, `Order.Ideal.not_isLscExhIdeal_of_isAdmissible_isMaximal`: positive realizations and exclusion of maximal admissible ideals.

**Sources**: [Farah 2000](https://doi.org/10.1090/memo/0702), *Analytic quotients: theory of liftings for quotients over analytic ideals on the integers*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Solecki 1999](https://doi.org/10.1016/s0168-0072(98)00051-7), *Analytic ideals and their applications*


