# Complete Boolean Algebra

Area `PaperLib.Order.CompleteBooleanAlgebra` of DeepMind's PaperLib: 4 modules, 288 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LoomisSikorskiBalcarFranek/LoomisSikorskiRepresentation` | 80 | Loomis–Sikorski Borel Representation, Sikorski Injectivity, Cardinality, and Weak Distributivity |
| `MeasureAlgebraGaifman/MeasureAlgebraGaifman` | 65 | Maharam Measure Algebras, Weak Distributivity, and the Gaifman–Hales Theorem |
| `RegularOpenSikorski/GlivenkoLoomisSikorski` | 76 | Regular Open Boolean Algebras, Glivenko Regularization, Sikorski Injectivity, and Loomis–Sikorski |
| `SikorskiInjectiveCCC/SikorskiCellularityMeasures` | 67 | Sikorski Injectivity, Dedekind–MacNeille Completions, and Cellularity |

### Loomis–Sikorski Borel Representation, Sikorski Injectivity, Cardinality, and Weak Distributivity

`PaperLib.Order.CompleteBooleanAlgebra.LoomisSikorskiBalcarFranek.LoomisSikorskiRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteBooleanAlgebra/LoomisSikorskiBalcarFranek/LoomisSikorskiRepresentation.lean) · 80 public theorems · 18 definitions · 1,427 lines

Four pillars of $\sigma$-complete and complete Boolean algebra theory under standard Lean axioms: Baire and full Borel Loomis–Sikorski representations modulo meagre sets, Sikorski injectivity and its completeness converse via retracts, the continuum bound $|B| \ge 2^{\aleph_0}$ via independent families, and weak $(\omega, \omega)$-distributivity (`Order.GanterMeasureArguesian`) of finite measure algebras separated from full $(\omega, \omega)$-distributivity and Baire regular opens.

**Main declarations**

- `sigmaBooleanAlgebraOfIsSigmaComplete`, `isSigmaComplete_of_sigmaBooleanAlgebra`, `baireMeasurableSpace_le_borel`, `loomisSikorski_sigmaBoolean_borelModMeager_iso`, `stoneSpectrum_extremallyDisconnected`, `BorelSet`, `meagerBorelIdeal`, `loomisSikorskiCompleteBorelIso`: Baire and full Borel Loomis–Sikorski representations.
- `sikorskiExtension_completeBoolean_isInjective`, `sikorskiExtension_subalgebra`, `sikorskiRetract_of_injective_into_booleanAlgebra`, `completeBoolean_of_monotone_retract`, `isComplete_iff_injective`: Sikorski injectivity and retract characterizations of completeness.
- `completeBoolean_infinite_uncountableCard_2Aleph0`, `sigmaBoolean_infinite_card_ge_twoAleph0`, `not_exists_countablyInfinite_sigmaBooleanAlgebra`, `completeBoolean_twoPow_indepFamily_of_disjoint`, `finiteCofiniteNat_countablyInfinite_and_not_isSigmaComplete`: continuum bounds and sharpness.
- `IsOmegaDistributive`, `isWeaklyOmegaDistributive_iff_eq`, `isWeaklyOmegaDistributive_iff_monotone`, `MeasureNullQuotient`, `isWeaklyOmegaDistributive_measureNullQuotient`, `atomless_measureAlgebra_weaklyOmegaDistributive_witness`, `not_isWeaklyOmegaDistributive_regularOpen_natFun`: weak distributivity and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines Borel sets and meagre sigma-ideals on Stone spaces, Loomis-Sikorski Borel-modulo-meagre isomorphisms, monotone-retract completeness, (omega, omega)-distributivity, and measure-null quotient Boolean algebras. (12 declarations; Loomis 1947; Sikorski 1948; Sikorski 1969; Koppelberg 1989)
- *theorem, exact match* — Proves extremal disconnectedness of the Stone space of a complete Boolean algebra, the Loomis-Sikorski representation theorem modulo meagre sets, and Sikorski's theorem that a Boolean algebra is complete iff it is injective. (8 declarations; Loomis 1947; Sikorski 1948; Sikorski 1948; Sikorski 1969)
- *theorem, exact match* — Proves the 2^aleph_0 independent-family and cardinality lower bounds for infinite sigma-complete and complete Boolean algebras, weak (omega, omega)-distributivity of finite measure algebras, and failure of weak (omega, omega)-distributivity on RO(N^N). (8 declarations; Balcar & Franěk 1982; Koppelberg 1989; Balcar & Jech 2006; Halmos 1950)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*; [Balcar & Jech 2006](https://doi.org/10.2178/bsl/1146620061), *Weak Distributivity, A Problem of Von Neumann and the Mystery of Measurability*; [Loomis 1947](https://doi.org/10.1090/s0002-9904-1947-08866-2), *On the representation of 𝜎-complete Boolean algebras*; [Sikorski 1948](https://doi.org/10.4064/fm-35-1-247-258), *On the representation of Boolean algebras as fields of sets*; [Sikorski 1948](https://openalex.org/W2279637828), *A theorem on extension of homomorphisms*; [Stone 1938](https://doi.org/10.21136/cpmf.1938.124080), *Topological representations of distributive lattices and Brouwerian logics*; [Balcar & Franěk 1982](https://doi.org/10.1090/s0002-9947-1982-0675069-3), *Independent Families in Complete Boolean Algebras*; …


### Maharam Measure Algebras, Weak Distributivity, and the Gaifman–Hales Theorem

`PaperLib.Order.CompleteBooleanAlgebra.MeasureAlgebraGaifman.MeasureAlgebraGaifman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteBooleanAlgebra/MeasureAlgebraGaifman/MeasureAlgebraGaifman.lean) · 65 public theorems · 20 definitions · 1,396 lines

This module develops the structural theory of complete Boolean algebras carrying strictly positive $\sigma$-additive finite measures, Peirce atomic–atomless splitting, Stone-space infinite joins, weak $(\omega, \omega)$-distributivity and its separation from the Cohen algebra `RO(2^ℕ)`, Tarski's cardinality identity `#B ^ ℵ₀ = #B`, and the Gaifman–Hales theorem on countably completely generated complete Boolean algebras, proved entirely under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`SigmaAddMeasure`, `toFun_eq_coe`, `coe_toAddMeasure`, `ext`, `map_bot`, `nonneg`, `map_sup_disjoint`, `mono`, `map_sdiff_of_le`, `map_compl`, `map_finset_sup_disjoint`, `hasSum_of_pairwise_disjoint`, `summable_of_pairwise_disjoint`, `tsum_of_pairwise_disjoint`, `IsStrictlyPositive`, `isStrictlyPositive_def`, `isStrictlyPositive_iff`, `IsStrictlyPositive.map_eq_zero_iff`, `IsStrictlyPositive.map_pos_iff`, `IsStrictlyPositive.strictMono`, `tendsto_of_monotone`, `tendsto_of_antitone`, `map_le_tsum`, `IsStrictlyPositiveAddMeasure`, `isStrictlyPositiveAddMeasure_iff`, `ccc_of_strictlyPositive_addMeasure`, `isComplete_of_isSigmaComplete_of_ccc`, `completeBooleanAlgebraOfIsSigmaCompleteOfCCC`, `strictlyPositiveMeasure_implies_cccComplete`, `atomicPart`, `atomicPart_def`, `isAtom_le_atomicPart`, `iicAtomicPartOrderIsoSetAtoms`, `isAtomic_Iic_atomicPart`, `isAtomless_Iic_compl_atomicPart`, `peirceOrderIso`, `peirce_atomic_atomless_splitting`, `completeBoolean_infiniteJoin_stoneClopen`, `IsWeaklyOmegaDistributive`, `isWeaklyOmegaDistributive_def` …

**Literature-linked results**

- *theorem, exact match* — Defines sigma-additive and strictly positive Boolean measures, atomic part and Peirce decomposition into atomic and atomless factors, weak (omega, omega)-distributivity, and complete Boolean subalgebra closures. (10 declarations; Maharam 1942; Maharam 1947; Koppelberg 1989; Balcar & Jech 2006)
- *theorem, exact match* — Proves that strictly positive sigma-additive measures enforce ccc, completeness, and weak (omega, omega)-distributivity, establishes Peirce atomic-atomless splitting and Tarski's cardinal power identity #B^aleph_0 = #B, and separates measure algebras from the Cohen algebra RO(2^N). (8 declarations; Maharam 1942; Maharam 1947; Kelley 1959; Balcar & Jech 2006)
- *theorem, exact match* — Proves the Gaifman-Hales theorem constructing arbitrarily large countably completely generated complete Boolean algebras (ruling out free countably generated complete Boolean algebras). (2 declarations; Gaifman 1964; Hales 1964; Koppelberg 1989)

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Maharam 1942](https://doi.org/10.1073/pnas.28.3.108), *On Homogeneous Measure Algebras*; [Maharam 1947](https://doi.org/10.2307/1969222), *An Algebraic Characterization of Measure Algebras*; [Balcar & Jech 2006](https://doi.org/10.2178/bsl/1146620061), *Weak Distributivity, A Problem of Von Neumann and the Mystery of Measurability*; Fremlin 2003, *Measure theory. Vol. 4*; [Kelley 1959](https://doi.org/10.2140/pjm.1959.9.1165), *Measures on Boolean algebras*; [Gaifman 1964](https://doi.org/10.4064/fm-54-3-229-250), *Infinite Boolean polynomials I*; [Hales 1964](https://doi.org/10.4064/fm-54-1-45-66), *On the non-existence of free complete Boolean algebras*


### Regular Open Boolean Algebras, Glivenko Regularization, Sikorski Injectivity, and Loomis–Sikorski

`PaperLib.Order.CompleteBooleanAlgebra.RegularOpenSikorski.GlivenkoLoomisSikorski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteBooleanAlgebra/RegularOpenSikorski/GlivenkoLoomisSikorski.lean) · 76 public theorems · 16 definitions · 1,067 lines

This module unifies four classical theorems connecting regular open algebras, intuitionistic double-negation regularization, complete Boolean injectivity, and $\sigma$-Boolean quotient representations, proved entirely under standard Lean axioms:

1. **Regular open complete Boolean algebra & MacNeille–Dedekind completion**: `Order.PriestleySikorski.RegularOpenSet X` wraps `TopologicalSpace.RegularOpen X` with its complete Boolean algebra structure `regularOpen_completeBooleanAlgebra`, explicit set-theoretic calculus, order isomorphism to `Heyting.Regular (TopologicalSpace.Opens X)`, and dense Stone embedding `stoneRegularOpenEmbedding B : BoundedLatticeHom B (RegularOpenSet (StoneSpectrum B))` preserving all existing suprema and infima and identifying `RegularOpenSet (StoneSpectrum B)` canonically with the Dedekind–MacNeille normal-ideal completion `BooleanAlgebra.NormalIdeal B`.
2. **Glivenko's double-negation homomorphism**: `glivenkoDoubleNegHom H : HeytingHom H (Heyting.Regular H)` sends every element $a$ of a Heyting algebra $H$ to its double pseudocomplement $a^{\mathrm{cc}}$, preserving joins, meets, bounds, and Heyting implication, surjecting onto the Boolean center `Heyting.Regular H`, and characterizing Booleanity by injectivity.
3. **Sikorski's injectivity and extension theorem**: Exposes the one-step adjunction cut criterion `sikorski_oneStep_cut_extension`, transfinite subalgebra extension `sikorski_subalgebra_extension`, injectivity of complete Boolean algebras `sikorski_completeBoolean_injective`, and complete retracts `sikorski_retract_of_injective`.
4. **Loomis–Sikorski representation theorem**: Constructs the Baire $\sigma$-algebra `BaireSet X` generated by clopen sets of `X`, the $\sigma$-ideal `meagerBaireIdeal X` of meagre Baire sets, proves `StoneSpectrum B` is a Baire space (`stoneSpectrum_baireSpace`), establishes unique clopen representatives modulo meagre sets (`existsUnique_clopen_symmDiff_isMeagre`) via `MeasurableSpace.generateFrom_induction`, and derives the $\sigma$-Boolean isomorphism `loomisSikorskiEquiv` and existential quotient representation `loomisSikorski_sigmaBoolean_quotient`.
5. **Non-vacuity and sharpness witnesses**: Separates regular open sets from general open sets on $\mathbb{R}$, verifies non-injective surjectivity of `glivenkoDoubleNegHom (Fin 3)`, and instantiates Sikorski extension and Loomis–Sikorski quotients on `Bool` and `Set ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`RegularOpenSet`, `regularOpen_completeBooleanAlgebra`, `regularOpenSet_interior_closure`, `regularOpenSet_coe_bot`, `regularOpenSet_coe_top`, `regularOpenSet_coe_inf`, `regularOpenSet_coe_sup`, `regularOpenSet_coe_compl`, `regularOpenSet_coe_sInf`, `regularOpenSet_coe_sSup`, `regularOpenSetOfClopen`, `regularOpenSetOfClopen_def`, `coe_regularOpenSetOfClopen`, `mem_regularOpenSetOfClopen`, `regularOpenOrderIsoHeytingRegularOpens`, `regularOpenOrderIsoHeytingRegularOpens_def`, `coe_regularOpenOrderIsoHeytingRegularOpens_apply`, `coe_regularOpenOrderIsoHeytingRegularOpens_symm_apply`, `stoneRegularOpenEmbedding`, `stoneRegularOpenEmbedding_def`, `stoneRegularOpenEmbedding_apply`, `coe_stoneRegularOpenEmbedding_apply`, `stoneRegularOpenEmbedding_injective`, `stoneRegularOpenEmbedding_isDenseEmbedding`, `stoneRegularOpenEmbedding_preserves_isLUB`, `stoneRegularOpenEmbedding_preserves_isGLB`, `regularOpenStoneOrderIsoNormalIdeal`, `regularOpenStoneOrderIsoNormalIdeal_apply_embedding`, `regularOpenStoneOrderIsoNormalIdeal_unique`, `mem_regularOpenStoneOrderIsoNormalIdeal_iff`, `glivenkoDoubleNegHom`, `glivenkoDoubleNegHom_def`, `glivenkoDoubleNegHom_apply`, `coe_glivenkoDoubleNegHom_apply`, `glivenkoDoubleNegHom_map_sup`, `glivenkoDoubleNegHom_map_inf`, `glivenkoDoubleNegHom_map_bot`, `glivenkoDoubleNegHom_map_top`, `glivenkoDoubleNegHom_map_himp`, `glivenkoDoubleNegHom_surjective` …

**Literature-linked results**

- *theorem, exact match* — Defines regular open complete Boolean algebras, the dense Stone regular-open embedding and normal-ideal isomorphism, Glivenko's double-negation homomorphism on Heyting algebras, and Baire sets modulo meagre sets on Stone spaces. (11 declarations; MacNeille 1937; Stone 1938; Sikorski 1969; Loomis 1947)
- *theorem, exact match* — Proves uniqueness of the Stone regular-open Dedekind-MacNeille completion, Glivenko regularization onto Heyting regular elements, Sikorski's one-step and Zorn extension theorems, and the Loomis-Sikorski Baire quotient representation. (11 declarations; MacNeille 1937; Stone 1938; Sikorski 1948; Loomis 1947)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*; [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Stone 1938](https://doi.org/10.21136/cpmf.1938.124080), *Topological representations of distributive lattices and Brouwerian logics*; [Loomis 1947](https://doi.org/10.1090/s0002-9904-1947-08866-2), *On the representation of 𝜎-complete Boolean algebras*; [Sikorski 1948](https://openalex.org/W2279637828), *A theorem on extension of homomorphisms*; [Sikorski 1948](https://doi.org/10.4064/fm-35-1-247-258), *On the representation of Boolean algebras as fields of sets*


### Sikorski Injectivity, Dedekind–MacNeille Completions, and Cellularity

`PaperLib.Order.CompleteBooleanAlgebra.SikorskiInjectiveCCC.SikorskiCellularityMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteBooleanAlgebra/SikorskiInjectiveCCC/SikorskiCellularityMeasures.lean) · 67 public theorems · 20 definitions · 1,394 lines

Develops Sikorski's extension and injectivity equivalence, Dedekind–MacNeille completion uniqueness via Stone regular open algebras, Tarski's disjoint-refinement lemma and `ccc`, the Erdős–Tarski cellularity theorem, Souslin and tree cone algebras, Maharam–Solovay Boolean measures, and sharpness witnesses under standard Lean axioms. Paired 1:1.

**Public declarations** (extracted from source; the module docstring lists none)

`IsInjectiveBooleanAlgebra`, `isInjectiveBooleanAlgebra_def`, `isInjectiveBooleanAlgebra_iff`, `isInjectiveBooleanAlgebra_of_complete`, `isInjectiveBooleanAlgebra_implies_isComplete`, `exists_completeBooleanAlgebra_of_isInjectiveBooleanAlgebra`, `isComplete_iff_isInjectiveBooleanAlgebra`, `isInjectiveBooleanAlgebra_of_orderIso`, `isInjectiveBooleanAlgebra_iff_of_orderIso`, `sikorski_subalgebra_extension_sandwich`, `sikorski_completeBooleanAlgebra_injective`, `IsDedekindMacNeilleCompletion`, `isDedekindMacNeilleCompletion_def`, `isDedekindMacNeilleCompletion_iff`, `isJoinDense_iff_isMeetDense`, `isDedekindMacNeilleCompletion_iff_joinDense_meetDense`, `isDedekindMacNeilleCompletion_iff_nonzero_below`, `normalCutIdeal`, `normalCutIdeal_def`, `mem_normalCutIdeal_iff`, `macNeilleCompletion_unique_orderIso_regularOpen`, `macNeilleCompletion_booleanAlgebra_regularOpen`, `IsBooleanCCC`, `isBooleanCCC_def`, `isBooleanCCC_iff`, `IsBooleanCCC.countable_index`, `isBooleanCCC_iff_forall_indexed`, `isBooleanCCC_of_injective_hom`, `isBooleanCCC_booleanSubalgebra`, `isBooleanCCC_iff_of_orderIso`, `IsBooleanCCC.countable_of_strictMono_wellFoundedLT`, `IsBooleanCCC.countable_of_strictAnti_wellFoundedLT`, `tarski_disjointRefinement`, `tarski_disjointRefinement_set`, `IsBooleanCCC.sigmaBooleanHom_preserves_sSup_sInf`, `completeBooleanAlgebra_ccc_countableAntichain`, `cellularity`, `cellularity_def`, `card_le_cellularity`, `cellularity_le_mk` …

**Literature-linked results**

- *theorem, exact match* — Defines injective Boolean algebras, Dedekind-MacNeille completions, ccc and cellularity of Boolean algebras, tree upper-set topologies and Souslin Boolean algebras, weak countable distributivity, and strictly positive Boolean measures. (11 declarations; Sikorski 1969; MacNeille 1937; Erdős & Tarski 1943; Jech 2003)
- *theorem, exact match* — Proves Sikorski's completeness-injectivity equivalence, Dedekind-MacNeille uniqueness, Tarski's disjoint-refinement lemma, the Erdos-Tarski cellularity theorem (unattained cellularity is weakly inaccessible; singular and successor cellularities are attained), tree regular-open ccc/atomlessness criteria, and measure-induced ccc and weak countable distributivity. (12 declarations; Sikorski 1948; MacNeille 1937; Erdős & Tarski 1943; Jech 2003)

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Erdős & Tarski 1943](https://doi.org/10.2307/1968767), *On Families of Mutually Exclusive Sets*; [Sikorski 1948](https://openalex.org/W2279637828), *A theorem on extension of homomorphisms*; [Kelley 1959](https://doi.org/10.2140/pjm.1959.9.1165), *Measures on Boolean algebras*


