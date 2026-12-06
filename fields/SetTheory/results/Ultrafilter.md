# Ultrafilter

Area `PaperLib.SetTheory.Ultrafilter` of DeepMind's PaperLib: 6 modules, 412 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EllisIdempotentHindman` | 77 | Stone-Cech Ultrafilter Semigroups, the Ellis-Numakura Lemma, and Hindman's Theorem |
| `NormalUltrafilter` | 62 | Uniform Filters, Filter Fubini Products, and Scott's Normal Ultrafilter Theorem |
| `RudinFrolikTensor` | 72 | Katětov Rigidity, Booth–Kunen Equivalences, Ultrafilter Tensor Products, and Stone–Čech |
| `RudinKeislerCompleteness` | 65 | Rudin–Keisler Order, Principal/Countably Complete Ultrafilters, Selectivity, and Normality |
| `RudinKeislerSelective` | 43 | Ramsey Ultrafilters, Kunen–Booth Equivalences, Katětov Rigidity, and Covering Constructions |
| `SelectiveGermBridge` | 93 | Selective, P-Point, and Q-Point Ultrafilters via Filter Germs |

### Stone-Cech Ultrafilter Semigroups, the Ellis-Numakura Lemma, and Hindman's Theorem

`PaperLib.SetTheory.Ultrafilter.EllisIdempotentHindman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/EllisIdempotentHindman.lean) · 77 public theorems · 8 definitions · 1,132 lines

This module develops the algebraic-topological theory of ultrafilter semigroups on discrete semigroups via the Stone-Cech compactification, proves the Ellis-Numakura idempotent lemma for compact Hausdorff right-topological semigroups, and derives the Galvin-Glazer proof of Hindman's finite-sums theorem together with its Ramsey-type partition corollaries.

**Main Definitions**

- `PaperLib.SetTheory.Ultrafilter.ultrafilterRightSemigroupMul` and `PaperLib.SetTheory.Ultrafilter.ultrafilterRightSemigroupAdd`: the right-topological semigroup operations on `Ultrafilter S` extending multiplication and addition on `S`.
- `PaperLib.SetTheory.Ultrafilter.ultrafilterHomeomorphStoneCech`: the canonical homeomorphism `Ultrafilter S ≃ₜ StoneCech S` for any discrete topological space `S`, carrying `pure x` to `stoneCechUnit x`.
- `PaperLib.SetTheory.Ultrafilter.stoneCechRightSemigroupMul` and `PaperLib.SetTheory.Ultrafilter.stoneCechRightSemigroupAdd`: the transported right-topological semigroup operations on `StoneCech S`.
- `PaperLib.SetTheory.Ultrafilter.pnatFinsetSum` and `PaperLib.SetTheory.Ultrafilter.finiteSumSet`: nonempty finite sums of a sequence `x : ℕ → ℕ+` and the associated IP-set `FS(x) ⊆ ℕ+`.

**Main Results**

- `PaperLib.SetTheory.Ultrafilter.ellisNumakura_compactSubsemigroup_idempotent` and `PaperLib.SetTheory.Ultrafilter.ellisNumakura_compactRightTopo_idempotent`: every nonempty compact Hausdorff right-topological semigroup (and every nonempty compact subsemigroup of a Hausdorff right-topological semigroup) contains an idempotent.
- `PaperLib.SetTheory.Ultrafilter.exists_ultrafilterRightSemigroupMul_idempotent` and `PaperLib.SetTheory.Ultrafilter.exists_ultrafilterRightSemigroupAdd_idempotent`: existence of idempotent ultrafilters on any nonempty semigroup or additive semigroup, with nonprincipality and cofinite-tail membership for additive idempotents on `ℕ+`.
- `PaperLib.SetTheory.Ultrafilter.galvinGlazer_extract_finiteSumSet_of_idempotent` and `PaperLib.SetTheory.Ultrafilter.galvinGlazer_hindman_finiteSumsTheorem`: the Galvin-Glazer extraction of monochromatic strictly increasing sequences of finite sums, yielding Hindman's finite-sums theorem on `ℕ+` and `ℕ`.
- `PaperLib.SetTheory.Ultrafilter.schur_monochromatic_sum_distinct`, `PaperLib.SetTheory.Ultrafilter.folkman_finite_monochromatic_sums`, `PaperLib.SetTheory.Ultrafilter.exists_idempotent_mem_iff_exists_finiteSumSet`, and `PaperLib.SetTheory.Ultrafilter.hindman_partition_regular_finiteSumSet`: Schur's theorem, Folkman's finite-sums theorem, the ultrafilter characterization of IP-sets, and partition regularity of finite-sum sets.
- Non-vacuity and sharpness witnesses for principal vs. nonprincipal idempotents, parity separation of finite-sum sets, and the necessity of compactness in the Ellis-Numakura lemma.
- All proofs use standard Lean axioms only.

**Literature-linked results**

- *theorem, exact match* — Associativity and left-variable Stone–Čech continuity establishing that Ultrafilter S and StoneCech S form compact Hausdorff right-topological semigroups. (8 declarations; Hindman & Strauss 2011; Comfort & Negrepontis 1974)
- *theorem, exact match* — Ellis–Numakura idempotent theorem for nonempty compact Hausdorff right-topological semigroups and existence of nonprincipal additive idempotent ultrafilters on ℕ+. (9 declarations; Ellis 1958; Numakura 1952; Hindman & Strauss 2011)
- *theorem, exact match* — Galvin–Glazer ultrafilter proof of Hindman's finite-sums theorem, Schur's and Folkman's theorems, characterization of IP-sets as members of additive idempotent ultrafilters, and partition regularity of FS(x). (9 declarations; Hindman 1974; Hindman & Strauss 2011; Graham, Rothschild & Spencer 1990)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Ellis 1958](https://doi.org/10.2140/pjm.1958.8.401), *Distal transformation groups*; [Numakura 1952](https://doi.org/10.18926/mjou/33720), *On bicompact semigroups*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*


### Uniform Filters, Filter Fubini Products, and Scott's Normal Ultrafilter Theorem

`PaperLib.SetTheory.Ultrafilter.NormalUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/NormalUltrafilter.lean) · 62 public theorems · 4 definitions · 879 lines

This module develops cardinal-completeness bridges between `Filter.IsKappaComplete` and `CardinalInterFilter`, uniform filters and ultrafilters (`PaperLib.Filter.IsUniform`), the general iterated Fubini (tensor) product of filters (`PaperLib.Filter.fubiniProd`) and its $\kappa$-completeness and ultrafilter compatibility, the structural theory of normal nonprincipal ultrafilters on initial ordinals `κ.ord.ToType` (automatic uncountability, regularity, club-filter containment, stationarity of members, and the equivalence between uniformity and $\kappa$-completeness), and Dana Scott's Normal Ultrafilter Theorem (`PaperLib.Cardinal.IsMeasurable.exists_isNormal_ultrafilter`).

**Main declarations**

- `PaperLib.Filter.isKappaComplete_iff_cardinalInterFilter`, `PaperLib.Filter.IsKappaComplete.cardinalInterFilter`, `PaperLib.Filter.IsKappaComplete.of_cardinalInterFilter`, `PaperLib.Filter.IsKappaComplete.map`, `PaperLib.Filter.isKappaComplete_pure`: equivalence and functoriality for $\kappa$-complete filters.
- `PaperLib.Filter.IsUniform`, `PaperLib.Filter.isUniform_def`, `PaperLib.Filter.isUniform_iff`, `PaperLib.Ultrafilter.isUniform_iff_forall_mem_card_eq`, `PaperLib.Filter.IsUniform.Ioi_mem_ord_toType`, `PaperLib.Filter.IsUniform.Ici_mem_ord_toType`: uniform filters, full-cardinality ultrafilter criterion, and upper-ray membership on initial ordinals.
- `PaperLib.Filter.fubiniProd`, `PaperLib.Filter.mem_fubiniProd_iff`, `PaperLib.Filter.fubiniProd_neBot`, `PaperLib.Ultrafilter.coe_fubiniProd_eq_filter_fubiniProd`, `PaperLib.Filter.IsKappaComplete.fubiniProd`: general filter Fubini products, compatibility with `Ultrafilter.fubiniProd`, and preservation of $\kappa$-completeness.
- `PaperLib.Ultrafilter.not_isNormal_of_isNonprincipal_nat`, `PaperLib.Ultrafilter.aleph0_lt_of_isNormal_of_isNonprincipal`, `PaperLib.Ultrafilter.isKappaComplete_iff_isUniform_of_isNormal`, `PaperLib.Ultrafilter.isClub_mem_of_isNormal_of_isUniform`, `PaperLib.Ultrafilter.isMeasurable_of_isNormal_of_isKappaComplete`, `PaperLib.Ultrafilter.isMeasurable_of_isNormal_of_isUniform`: nonexistence of normal nonprincipal ultrafilters on $\mathbb{N}$, automatic uncountability, equivalence of uniformity and $\kappa$-completeness, club containment, and deduction of measurability.
- `PaperLib.Filter.wellFounded_ltMod`, `PaperLib.Cardinal.IsMeasurable.exists_isNormal_ultrafilter`, `PaperLib.Cardinal.isMeasurable_iff_exists_isNormal_isKappaComplete`, `PaperLib.Cardinal.isMeasurable_iff_exists_isNormal_isUniform`: Scott's Normal Ultrafilter Theorem and equivalent characterizations of measurable cardinals.

**Literature-linked results**

- *theorem, close match* — Equivalence of indexed and family kappa-completeness, uniformity laws, and properness, associativity, projections, nonprincipality, and kappa-completeness of Fubini filter products. (48 declarations; Comfort & Negrepontis 1974; Kanamori 1997; Jech 2003)
- *theorem, exact match* — Uncountability, regularity, equivalence of uniformity and kappa-completeness, club-filter containment for normal ultrafilters on kappa, well-foundedness modulo countably complete filters, and Dana Scott's Normal Ultrafilter Theorem. (16 declarations; Scott 2003; Kanamori 1997; Jech 2003)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Scott 2003](https://doi.org/10.1142/9789812564894_0020), *Measurable Cardinals and Constructible Sets*


### Katětov Rigidity, Booth–Kunen Equivalences, Ultrafilter Tensor Products, and Stone–Čech

`PaperLib.SetTheory.Ultrafilter.RudinFrolikTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/RudinFrolikTensor.lean) · 72 public theorems · 5 definitions · 1,224 lines

Noncommutativity

**Main definitions**

- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.IsRamseyUltrafilter`: free ultrafilters on `ℕ` for which every `2`-coloring of `[ℕ]^2` admits a monochromatic member `H ∈ U`.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.IsRKMinimal`: free ultrafilters on `ℕ` minimal among free ultrafilters in the Rudin–Keisler preorder.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensor`: the ultrafilter tensor product `U ⊗ V` on `α × β` via `Ultrafilter.fubiniProd`.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterNatTensor`: the Cantor-paired tensor product on `ℕ` obtained by pushing `ultrafilterTensor U V` along `Nat.pair`.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensorAdd`: the additive tensor pushforward `U +_β V` on an additive magma `S`.

**Main results**

- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.katetov_threeColoring_partition`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.rudinKeisler_selfMap_identity_rigidity`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.rudinKeisler_antisymm_equiv`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.rudinFrolik_antisymm_rudinKeislerEquiv`: Katětov's functional-graph $3$-coloring, self-map fixed-point rigidity, Rudin–Keisler antisymmetry up to filter isomorphism and $\mathbb{N}$-permutation, and Rudin–Frolík antisymmetry up to Rudin–Keisler equivalence.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.boothKunen_selective_tfae`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.selectiveUltrafilter_iff_rkMinimal_ramsey`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.IsRamseyUltrafilter.exists_homogeneous_finset_card`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.exists_isRamseyUltrafilter_of_continuum_eq_aleph_one`: Booth–Kunen's $4$-way `List.TFAE` equivalence among selective, Ramsey, Rudin–Keisler minimal, and $p$-point $\wedge$ $q$-point ultrafilters on `ℕ`, finite-color $n$-subset Ramsey extensions, Continuum Hypothesis existence, and unconditional non-Ramsey free witnesses.
- `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensor_assoc`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensorAdd_eq_rightSemigroupAdd`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterHomeomorphStoneCech_ultrafilterTensorAdd`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.hindmanStrauss_center_stoneCechAdd_iff`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensor_noncommutative_betaN`, `PaperLib.SetTheory.Ultrafilter.RudinFrolik.ultrafilterTensorAdd_succ_comm`: associativity and functoriality of `ultrafilterTensor`, agreement with right-topological addition on $\beta\mathbb{N}$, Hindman–Strauss's center theorem via $\lfloor \log_2 n \rfloor \bmod 4$, strict noncommutativity, and the successor-shift commutation boundary.

**Literature-linked results**

- *theorem, exact match* — Katětov's 3-coloring partition of the non-fixed locus of a self-map, fixed-point rigidity map f U = U ↔ {x | f x = x} ∈ U, Rudin–Keisler antisymmetry up to permutation, and Rudin–Frolík antisymmetry up to RK-equivalence. (9 declarations; Katětov 1967; Rudin 1971; Frolík 1967)
- *theorem, exact match* — Booth–Kunen 4-way equivalence on ℕ uniting selective ultrafilters, Ramsey ultrafilters, Rudin–Keisler minimal free ultrafilters, and simultaneous P-points and Q-points, together with finite-color n-subset homogeneity, CH existence, and non-selectivity of Fubini products. (11 declarations; Booth 1970; Kunen 1976; Comfort & Negrepontis 1974)
- *theorem, exact match* — Identification of ultrafilterTensorAdd with right-topological addition on βℕ, strict noncommutativity via ⌊log₂ n⌋ mod 4 on separated dyadic sequences, and the Hindman–Strauss theorem identifying the algebraic center of (βℕ, +) with ℕ. (11 declarations; Hindman & Strauss 2011; Comfort & Negrepontis 1974)

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Katětov 1967](https://openalex.org/W2605124223), *A theorem on mappings*; [Rudin 1971](https://doi.org/10.1090/s0002-9947-1971-0273581-5), *Partial orders on the types in βN*; [Frolík 1967](https://doi.org/10.1090/s0002-9904-1967-11653-7), *Sums of ultrafilters*; [Booth 1970](https://doi.org/10.1016/0003-4843(70)90005-7), *Ultrafilters on a countable set*; [Kunen 1976](https://doi.org/10.1017/s0305004100053032), *Some points in βN*


### Rudin–Keisler Order, Principal/Countably Complete Ultrafilters, Selectivity, and Normality

`PaperLib.SetTheory.Ultrafilter.RudinKeislerCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/RudinKeislerCompleteness.lean) · 65 public theorems · 6 definitions · 890 lines

This module develops the Rudin–Keisler order on ultrafilters, principal ultrafilter minimality, Katětov rigidity and antisymmetry, strict ascent of Fubini products, $\kappa$-completeness and countably complete ultrafilters on small cardinals via Ulam matrices, general selectivity on arbitrary types, Kunen's characterization of selective ultrafilters via normal ultrafilters, uniqueness of normal ultrafilters per Rudin–Keisler equivalence class, and Rowbottom's two-coloring and finite-coloring Ramsey properties. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerLE`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerEquiv`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerLT`: Rudin–Keisler preorder, equivalence, and strict order on ultrafilters.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.IsPrincipalUltrafilter`: predicate characterizing principal ultrafilters `U = pure a`.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.IsSelectiveUltrafilter`: general selectivity (Ramsey property) for ultrafilters on arbitrary types.

**Main results**

- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerLE_of_isPrincipal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isPrincipal_of_rudinKeislerLE_principal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerEquiv_of_isPrincipal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerLT_of_isPrincipal_of_isNonprincipal`: minimality, downward closure, and mutual equivalence of principal ultrafilters.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.ultrafilter_rigidity_map_eq_self`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeisler_equiv_bijection_on_member`: Katětov rigidity and bijection-on-a-member antisymmetry characterization.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.rudinKeislerLT_fubiniProd_left`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.exists_strictly_ascending_rudinKeisler_chain`: strict ascent of Fubini products and an explicit strictly ascending chain on `ℕ`.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isKappaComplete_of_rudinKeislerLE`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isPrincipal_of_countableInterFilter_of_countable`: completeness preservation and Ulam-matrix principality on cardinals `≤ ℵ₁` (also `isPrincipal_of_countableInterFilter_of_card_le_aleph_one`).
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isSelectiveUltrafilter_iff_rkMinimal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isSelectiveUltrafilter_iff_partition_selector`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isSelectiveUltrafilter_nat_iff_isSelective`: Rudin–Keisler minimality, partition selectors, and bridge to `Ultrafilter.IsSelective`.
- `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isSelectiveUltrafilter_of_isNormal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.exists_normal_rudinKeislerLE_of_isKappaComplete`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.isSelectiveUltrafilter_iff_exists_normal_rkEquiv`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.eq_of_isNormal_of_rudinKeislerEquiv`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.exists_homogeneous_finite_of_isNormal`, `PaperLib.SetTheory.Ultrafilter.RudinKeisler.exists_homogeneous_of_isNormal`: normal ultrafilters, Kunen's theorem, uniqueness up to equality in an equivalence class, and Rowbottom's partition theorem.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Ramsey Ultrafilters, Kunen–Booth Equivalences, Katětov Rigidity, and Covering Constructions

`PaperLib.SetTheory.Ultrafilter.RudinKeislerSelective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/RudinKeislerSelective.lean) · 43 public theorems · 2 definitions · 1,142 lines

This module develops Ramsey ultrafilters on $\mathbb{N}$ (`PaperLib.SetTheory.Ultrafilter.IsRamseyUltrafilter`) and Rudin–Keisler minimal free ultrafilters (`PaperLib.SetTheory.Ultrafilter.IsRudinKeislerMinimal`) on top of the ultrafilter hierarchy of free, $p$-point, $q$-point, selective, and rapid ultrafilters, together with Katětov rigidity, additive idempotent obstructions, and existence under $\mathrm{cov}(\mathcal{M}) = \mathfrak{c}$ and the Continuum Hypothesis. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Ultrafilter.IsRamseyUltrafilter`: free ultrafilters on $\mathbb{N}$ admitting a monochromatic member for every $2$-coloring of $[\mathbb{N}]^2$.
- `PaperLib.SetTheory.Ultrafilter.IsRudinKeislerMinimal`: free ultrafilters on $\mathbb{N}$ minimal among free ultrafilters in the Rudin–Keisler preorder.

**Main results**

- `PaperLib.SetTheory.Ultrafilter.isRamseyUltrafilter_iff_pair`, `PaperLib.SetTheory.Ultrafilter.isRamseyUltrafilter_iff_of_rudinKeislerEquiv`, `PaperLib.SetTheory.Ultrafilter.IsRamseyUltrafilter.exists_monochromatic_kSubset`: ordered-pair characterization, Rudin–Keisler equivalence invariance, Rowbottom's arbitrary-exponent monochromatic extension, and principal and Fubini-product non-Ramsey witnesses.
- `PaperLib.SetTheory.Ultrafilter.kunenBooth_ultrafilter_tfae`, `PaperLib.SetTheory.Ultrafilter.isRamseyUltrafilter_iff_selective_pPointQPoint`, `PaperLib.SetTheory.Ultrafilter.selectiveUltrafilter_implies_rkMinimal_strict`, `PaperLib.SetTheory.Ultrafilter.isSelective_iff_no_isFree_rudinKeislerLt`: the Kunen–Booth four-way equivalence among Ramsey, selective, $p$-point $\wedge$ $q$-point, and free Rudin–Keisler minimal ultrafilters, and strict Rudin–Keisler minimality.
- `PaperLib.SetTheory.Ultrafilter.katetov_three_coloring_partition`, `PaperLib.SetTheory.Ultrafilter.rudinKeisler_noFixedPoint_nonIdentityMap`, `PaperLib.SetTheory.Ultrafilter.not_isQPoint_of_idempotent_add`, `PaperLib.SetTheory.Ultrafilter.not_isSelective_of_idempotent_add`, `PaperLib.SetTheory.Ultrafilter.exists_isFree_idempotent_add_not_isQPoint`: Katětov rigidity and hyperfilter witnesses, and failure of $q$-point, selective, and Ramsey properties for additive idempotent ultrafilters.
- `PaperLib.SetTheory.Ultrafilter.exists_isSelective_of_covMeager_eq_continuum`, `PaperLib.SetTheory.Ultrafilter.exists_ramseyUltrafilter_of_continuum_eq_aleph_one`: Baire-space existence of selective and Ramsey ultrafilters from $\mathrm{cov}(\mathcal{M}) = \mathfrak{c}$ and the Continuum Hypothesis.

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Selective, P-Point, and Q-Point Ultrafilters via Filter Germs

`PaperLib.SetTheory.Ultrafilter.SelectiveGermBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ultrafilter/SelectiveGermBridge.lean) · 93 public theorems · 4 definitions · 975 lines

This module builds a germ-theoretic bridge between filter-modulo-sets predicates (`Filter.IsInjMod`, `Filter.IsAlmostInjMod`, `Filter.IsBoundedMod`), finite partitions of $\mathbb{N}$ (`Filter.IsFiniteNatPartition`), and the P-point, Q-point, and Ramsey selective ultrafilter hierarchies (`Ultrafilter.IsPPointOn`, `Ultrafilter.IsPPoint`, `Ultrafilter.IsQPoint`, `Ultrafilter.IsSelectiveOn`, `Ultrafilter.IsSelective`).

**Main declarations**

- `PaperLib.SetTheory.Ultrafilter.IsGermInj`, `PaperLib.SetTheory.Ultrafilter.IsGermFiniteToOne`, `PaperLib.SetTheory.Ultrafilter.IsGermBounded`: germ-level lifts of injectivity, finite-to-one behavior, and upper boundedness modulo a filter, together with `_def`, `_iff`, `_coe`, filter-monotonicity, `Filter.Germ.compTendsto`, and `Filter.Germ.map` APIs, plus `PaperLib.SetTheory.Ultrafilter.isGermBounded_iff_isConstant_of_ultrafilter`.
- `PaperLib.SetTheory.Ultrafilter.partitionIndex`: canonical index map of a finite partition of $\mathbb{N}$ (`Filter.IsFiniteNatPartition`), proved to be finite-to-one as a germ at every filter and injective as a germ iff the filter contains a partition selector.
- `PaperLib.SetTheory.Ultrafilter.isSelective_iff_pPoint_and_qPoint`, `PaperLib.SetTheory.Ultrafilter.isSelective_iff_isPPointOn_and_isQPoint`, `PaperLib.SetTheory.Ultrafilter.isSelectiveOn_iff_isPPointOn_and_isQPoint`: Booth–Kunen equivalences linking `Ultrafilter.IsSelectiveOn`, `Ultrafilter.IsSelective`, `Ultrafilter.IsPPointOn`, `Ultrafilter.IsPPoint`, and `Ultrafilter.IsQPoint`.
- `PaperLib.SetTheory.Ultrafilter.pPoint_germSequence_almostMonochromaticOrFinite`, `PaperLib.SetTheory.Ultrafilter.qPoint_finiteToOne_germInjective`, `PaperLib.SetTheory.Ultrafilter.selectiveUltrafilter_germConstOrInjective`: canonical germ dichotomies and full iff characterizations on arbitrary carriers and on $\mathbb{N}$, countable germ-equality pseudo-intersections, Rudin–Keisler minimality of selective ultrafilters, and Rudin–Keisler transport of germ predicates along `Filter.Germ.compTendsto`.
- Non-vacuity, finite-partition, separation, and Continuum Hypothesis existence witnesses.

**Literature-linked results**

- *theorem, close match* — Booth–Kunen equivalence (selective ↔ P-point ∧ Q-point), P-point constant-or-finite-to-one germ dichotomy, Q-point finite-to-one-implies-injective germ theorem, selective constant-or-injective germ dichotomy, Rudin–Keisler minimality, and Rudin–Keisler invariance of germ predicates. (20 declarations; Booth 1970; Kunen 1976; Rudin 1956; Blass 1973)

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Blass 1973](https://doi.org/10.1090/s0002-9947-1973-0354350-6), *The Rudin-Keisler ordering of P-points*; [Booth 1970](https://doi.org/10.1016/0003-4843(70)90005-7), *Ultrafilters on a countable set*; [Kunen 1976](https://doi.org/10.1017/s0305004100053032), *Some points in βN*; [Rudin 1956](https://doi.org/10.1215/s0012-7094-56-02337-7), *Homogeneity problems in the theory of Čech compactifications*


