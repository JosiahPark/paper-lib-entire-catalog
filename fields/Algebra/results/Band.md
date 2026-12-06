# Band

Area `PaperLib.Algebra.Band` of DeepMind's PaperLib: 11 modules, 581 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 28 | Bands, Idylls, and Null-Set Calculus |
| `Examples` | 26 | Canonical Examples of Bands and Idylls |
| `FormalSum` | 42 | Pointed Formal Sums over Commutative Monoids with Zero |
| `Hyperring` | 87 | Bands Associated with Commutative Krasner Hyperrings and Non-Hyperring Idylls |
| `KrasnerQuotient` | 40 | Krasner Quotient Comparison for Ring Bands |
| `Limits` | 49 | Category of Bands and General Small Limits |
| `Morphisms` | 72 | Null Ideals, Band Morphisms, and Band Equivalences |
| `Quotient` | 75 | Unit-Subgroup Quotient Bands and Transition Morphisms |
| `Rings` | 35 | Commutative Ring Bands, Full Faithfulness, and Sign Subbands |
| `Subband` | 53 | Pointed Submonoids and Subbands |
| `Tower` | 74 | Inverse Systems of Bands, Unit Limits, and Directed Idyll Decomposition |

### Bands, Idylls, and Null-Set Calculus

`PaperLib.Algebra.Band.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Defs.lean) · 28 public theorems · 6 definitions · 323 lines

This module defines the algebraic hierarchy of bands and idylls (Baker–Lorscheid) together with their fundamental null-set, additive-inverse, sign-unit, null-family, and formal-orthogonality calculus:

1. **`Band` and `Band.IsIdyll`**: a `Band` equips a `CommMonoidWithZero` with a `nullSet` of multisets closed under empty sum, zero-insertion/removal, multiset addition, and scalar multiplication, together with unique additive inverses (`existsUnique_add_mem_nullSet`). A `Band.IsIdyll` is a nontrivial band in which every nonzero element is a multiplicative unit.
2. **Additive inversion and fundamental involution `eps`**: `Band.addInv` and `Band.eps` (`-₁`), with `addInv a = eps B * a`, involutivity, `eps ^ 2 = 1`, and unit membership.
3. **Null families and formal orthogonality**: `Band.IsNullFamily` on finite indexed sets and `Band.IsOrthogonal` on `Fin n → B`, with empty, singleton, pair, disjoint-union, scaling, congruence, reindexing, and zero-padding/filtering calculus.

**Main declarations**

- `Band`: typeclass of bands extending `CommMonoidWithZero`.
- `Band.addInv`, `Band.eps`: unique additive inverse and fundamental involution `-_B 1`.
- `Band.add_addInv_mem_nullSet`, `Band.addInv_eq_iff`, `Band.singleton_mem_nullSet_iff`, `Band.addInv_zero`, `Band.addInv_mul_left`, `Band.addInv_eq_eps_mul`, `Band.addInv_addInv`, `Band.eps_mul_eps`, `Band.eps_sq`, `Band.eps_pow_mod_two`, `Band.isUnit_eps`: null-set and involution calculus.
- `Band.IsNullFamily`, `Band.isNullFamily_empty`, `Band.isNullFamily_singleton`, `Band.isNullFamily_pair_eps`, `Band.isNullFamily_union_disjoint`, `Band.isNullFamily_mul_left`, `Band.isNullFamily_congr`, `Band.isNullFamily_equiv`, `Band.isNullFamily_filter_ne_zero`, `Band.isNullFamily_subset_of_zero_off`: finite null-family API.
- `Band.IsOrthogonal`, `Band.isOrthogonal_def`, `Band.isOrthogonal_symm`: formal orthogonality.
- `Band.IsIdyll`, `Band.isUnit_iff`: idyll typeclass and unit characterization.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Bowler 2018](https://doi.org/10.1063/1.5043953), *Matroids over hyperfields*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Baker & Lorscheid 2020](https://doi.org/10.1016/j.jalgebra.2020.10.024), *Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*


### Canonical Examples of Bands and Idylls

`PaperLib.Algebra.Band.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Examples.lean) · 26 public theorems · 3 definitions · 627 lines

This module constructs the five standard families of bands and idylls on genuine mathematical carriers:

1. **Commutative rings and fields**: `Band.ofCommRing` equips any `CommRing R` with the null set `{s | s.sum = 0}` (`Band.eps R = -1`), and `IsIdyll.ofField` upgrades any `Field K` to `Band.IsIdyll K`.
2. **Krasner band $\mathbb{K}$ (`KrasnerBand`)**: the two-element idyll `{0, 1}` with `eps = 1` whose null set consists of multisets not containing a unique `1`.
3. **Tropical band $\mathbb{T}$ (`TropicalBand`)**: `ℝ≥0` as a `CommGroupWithZero` and `LinearOrder` with `eps = 1` whose null set consists of multisets where every nonzero element is attained or exceeded elsewhere in the multiset.
4. **Sign band $\mathbb{S}$ (`SignType`)**: `Band.instSignType` and `IsIdyll.instSignType` on `SignType` (`{-1, 0, 1}`), with `eps = -1` and null set `{s | 1 ∈ s ↔ -1 ∈ s}`.
5. **Triangular hyperfield $\mathbb{T}_2$ (`TriangularBand`)**: `ℝ≥0` as a `CommGroupWithZero` and `LinearOrder` with `eps = 1` whose null set consists of multisets satisfying the triangle inequality `∀ a ∈ s, a ≤ (s.erase a).sum`.

**Main declarations**

- `Band.ofCommRing`, `eps_ofCommRing`, `isNullFamily_ofCommRing_iff`, `IsIdyll.ofField`: band and idyll instances for commutative rings and fields.
- `KrasnerBand`, `eps_krasnerBand`: the two-element Krasner idyll.
- `TropicalBand`, `TropicalBand.ext`, `TropicalBand.val_zero`, `TropicalBand.val_one`, `TropicalBand.val_mul`, `TropicalBand.val_inv`, `eps_tropicalBand`: the tropical idyll.
- `Band.instSignType`, `IsIdyll.instSignType`, `eps_signType`: the sign idyll.
- `TriangularBand`, `TriangularBand.ext`, `TriangularBand.val_zero`, `TriangularBand.val_one`, `TriangularBand.val_mul`, `TriangularBand.val_inv`, `eps_triangularBand`: the triangular idyll.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Bowler 2018](https://doi.org/10.1063/1.5043953), *Matroids over hyperfields*; [Baker & Lorscheid 2020](https://doi.org/10.1016/j.jalgebra.2020.10.024), *Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*


### Pointed Formal Sums over Commutative Monoids with Zero

`PaperLib.Algebra.Band.FormalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/FormalSum.lean) · 42 public theorems · 6 definitions · 558 lines

This module constructs the commutative semiring `PointedFormalSum B` ($B^+$) of finite formal sums of elements of a commutative monoid with zero `B`, in which `0 : B` is identified with the empty formal sum `0 : PointedFormalSum B`:

1. **Carrier and semiring structure (`PointedFormalSum B`)**: finitely supported `ℕ`-valued multiplicity functions on `{x : B // x ≠ 0}`, equipped with pointwise addition and Cauchy convolution multiplication discarding zero products.
2. **Canonical embedding (`PointedFormalSum.of`)**: injective pointed multiplicative map `B →*₀ PointedFormalSum B` generating `PointedFormalSum B` additively, with induction principle `PointedFormalSum.induction_on` and homomorphism extensionality `PointedFormalSum.hom_ext`.
3. **Universal property and functoriality (`PointedFormalSum.lift`, `PointedFormalSum.map`)**: the canonical equivalence `(B →*₀ S) ≃ (PointedFormalSum B →+* S)` into any commutative semiring `S`, and pushforward `PointedFormalSum.map` along pointed monoid homomorphisms.
4. **Multiset and finite-sum bridge (`PointedFormalSum.toMultiset`)**: canonical nonzero-element multiset `s.toMultiset`, recovery `(s.toMultiset.map of).sum = s`, filter bridge `toMultiset_sum_map_of_eq_filter`, left-multiplication filter law `toMultiset_mul_left_of`, and finite `Fin r`-indexed representations `exists_fin_sum_of_nonzero` and `exists_fin_sum_of`.

**Main declarations**

- `PointedFormalSum`, `PointedFormalSum.toFinsupp_injective`, `PointedFormalSum.instCommSemiring`: carrier and commutative semiring structure of $B^+$.
- `PointedFormalSum.of`, `PointedFormalSum.of_eq_zero_iff`, `PointedFormalSum.of_injective`, `PointedFormalSum.induction_on`, `PointedFormalSum.hom_ext`: canonical embedding and generation.
- `PointedFormalSum.lift`, `PointedFormalSum.map`, `PointedFormalSum.map_surjective`, `PointedFormalSum.map_injective`: universal property and functoriality.
- `PointedFormalSum.toMultiset`, `PointedFormalSum.sum_map_of_toMultiset`, `PointedFormalSum.toMultiset_sum_map_of_eq_filter`, `PointedFormalSum.toMultiset_mul_left_of`, `PointedFormalSum.toMultiset_map`, `PointedFormalSum.exists_fin_sum_of_nonzero`, `PointedFormalSum.exists_fin_sum_of`: multiset and finite-tuple correspondence.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*


### Bands Associated with Commutative Krasner Hyperrings and Non-Hyperring Idylls

`PaperLib.Algebra.Band.Hyperring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Hyperring.lean) · 87 public theorems · 16 definitions · 744 lines

This module constructs the canonical band functor `HyperringBand` from commutative Krasner hyperrings to bands (after Baker--Jin--Lorscheid), proves its full faithfulness, identifies `HyperringBand (DiscreteHyper R)` with `Band.ofCommRing R`, and constructs a three-element idyll not arising from any commutative Krasner hyperring.

**Main declarations**

- `UnitalKrasnerInclHom`, `KrasnerEquiv.toUnitalInclHom`, `Polygroup.haddList_zero_cons`, `AddCanonicalHypergroup.haddLeft_comm`, `AddCanonicalHypergroup.haddList_perm`
- `HyperringBand`, `HyperringBand.evalHyper`, `HyperringBand.instBand`, `HyperringBand.addInv_of`, `HyperringBand.eps_eq`, `HyperringBand.isIdyll_iff`, `HyperringBand.instIsIdyll`, `HyperringBand.mapHom`, `HyperringBand.mapEquiv`, `HyperringBand.toUnitalInclHom`, `HyperringBand.inclHomEquivBandHom`, `HyperringBand.toKrasnerEquiv`, `HyperringBand.krasnerEquivEquivBandEquiv`, `HyperringBand.nonempty_krasnerEquiv_iff_nonempty_bandEquiv`
- `HyperringBand.discreteEquivCommRing`, `Band.isEmpty_bandEquiv_hyperringBand_of_add_notMem`, `Band.isEmpty_bandEquiv_hyperringBand_of_add_notMem'`, `Band.pmOneSubband_isEmpty_bandEquiv_hyperringBand`, `Band.pmOneSubband_isEmpty_bandEquiv_hyperfieldBand`, `Band.isEmpty_signSubbandRat_bandEquiv_hyperringBand`, `Band.isEmpty_signSubbandRat_bandEquiv_hyperfieldBand`, `Band.exists_idyll_not_bandEquiv_hyperringBand`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Baker & Bowler 2018](https://doi.org/10.1063/1.5043953), *Matroids over hyperfields*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker, Lorscheid & Zhang 2025](https://doi.org/10.5070/c65165012), *Foundations of matroids Part 2: Further theory, examples, and computational methods*


### Krasner Quotient Comparison for Ring Bands

`PaperLib.Algebra.Band.KrasnerQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/KrasnerQuotient.lean) · 40 public theorems · 9 definitions · 726 lines

Establishes the canonical band isomorphism `QuotientBand R U ≃ᵇ HyperringBand (KrasnerQuotient U)` identifying the unit-subgroup quotient band $R / U$ of a commutative ring `R` modulo `U : Subgroup Rˣ` with the hyperring band $B_{R / U}$ of Krasner's quotient hyperring `KrasnerQuotient U`:

1. **Finite-tuple hypersums and unital morphisms (`namespace KrasnerQuotient`)**: `KrasnerQuotient.mem_haddList_ofFn_mk_iff`, `KrasnerQuotient.zero_mem_haddList_ofFn_mk_iff`, `KrasnerQuotient.mkUnitalInclHom`, `KrasnerQuotient.mapUnitalInclHom`, and `KrasnerQuotient.transitionUnitalInclHom`.
2. **Comparison isomorphism and naturality (`Band.quotientBandEquivKrasnerQuotient`)**: explicit isomorphism `QuotientBand R U ≃ᵇ HyperringBand (KrasnerQuotient U)`, formal-sum and null-family characterizations, and compatibility with quotient projections, subgroup transitions `V ≤ U`, ring homomorphisms `Band.ofRingHom f`, and the trivial subgroup `⊥`.
3. **Concrete realizations on `ℤ / ℤˣ` and fields `K / Kˣ`**: `Band.quotientIntTopEquivNatSignHyper`, positive/negative nullity checks on `ℤ / ℤˣ`, the universal null-reflection criterion `KrasnerBand.map_mem_nullSet_iff`, and field specializations identifying `QuotientBand K (⊤ : Subgroup Kˣ)` with `KrasnerBand` iff `∃ x : K, x ≠ 0 ∧ x ≠ 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_haddList_ofFn_mk_iff`, `zero_mem_haddList_ofFn_mk_iff`, `mkUnitalInclHom`, `mapUnitalInclHom`, `mapUnitalInclHom_id`, `mapUnitalInclHom_comp`, `transitionUnitalInclHom`, `transitionUnitalInclHom_refl`, `transitionUnitalInclHom_comp`, `sum_of_quotientBand_mk_mem_nullIdeal_iff`, `isNullFamily_quotientBand_mk_iff`, `quotientBandEquivKrasnerQuotient`, `quotientBandEquivKrasnerQuotient_mk`, `quotientBandEquivKrasnerQuotient_symm_of_mk`, `quotientBandEquivKrasnerQuotient_comp_mkBandHom`, `val_quotientBandEquivKrasnerQuotient_mkBandHom`, `quotientBandEquivKrasnerQuotient_naturality_transition`, `quotientBandEquivKrasnerQuotient_transition_apply`, `quotientBandEquivKrasnerQuotient_naturality_map`, `quotientBandEquivKrasnerQuotient_map_apply`, `quotientBandEquivKrasnerQuotient_bot_comp`, `quotientIntTopEquivNatSignHyper`, `quotientIntTopEquivNatSignHyper_mk`, `quotientIntTopEquivNatSignHyper_symm_of`, `pair_one_addInv_two_mem_intTop_nullSet`, `pair_one_addInv_zero_mem_intTop_nullSet`, `pair_one_addInv_three_notMem_intTop_nullSet`, `map_mem_nullSet_iff`, `quotientBandEquivKrasnerQuotient_mk_inv`, `eq_zero_or_eq_one_of_quotientBand_top`, `hadd_one_one_krasnerQuotient_top_of_exists_ne_zero_ne_one`, `one_add_one_add_one_mem_krasnerQuotientTop_nullSet`, `krasnerQuotientTopBandEquivKrasnerBand`, `krasnerQuotientTopBandEquivKrasnerBand_mk_of_ne_zero`, `quotientBandTopEquivKrasnerBand`, `quotientBandTopEquivKrasnerBand_mk_of_ne_zero`, `quotientBandTopEquivKrasnerBandOfTwoNeZero`, `quotientBandTopEquivKrasnerBandOfCharZero`, `nonempty_quotientBandTop_bandEquiv_krasnerBand_iff`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Baker & Bowler 2018](https://doi.org/10.1063/1.5043953), *Matroids over hyperfields*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Lorscheid 2020](https://doi.org/10.1016/j.jalgebra.2020.10.024), *Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*


### Category of Bands and General Small Limits

`PaperLib.Algebra.Band.Limits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Limits.lean) · 49 public theorems · 17 definitions · 536 lines

Categorical theory of bands (`BandCat`) and small limits via compatible sections (`BandCat.Sections`):

1. **Bundled category `BandCat`**: objects `(B, [Band B])`, bundled morphisms `BandCat.Hom` wrapping `BandHom`, concrete category structure, equivalences `BandEquiv.toBandCatIso` and `CategoryTheory.Iso.toBandEquiv`, and the characterization `BandCat.isIso_iff_bijective_and_reflectsNull`.
2. **Compatible sections `BandCat.Sections`**: the band structure on compatible sections of any diagram `F : J ⥤ BandCat.{w}` with multiset null set defined coordinatewise along projections `sectionsProj`, universal lifting `sectionsLift`, unit characterization `Sections.isUnit_iff`, and functoriality under natural transformations and isomorphisms.
3. **Small limits and forgetful preservation**: explicit limit cone `BandCat.limitCone`, limit witness `BandCat.limitConeIsLimit`, completeness `BandCat.instHasLimits`, and limit preservation `BandCat.instPreservesLimitsForget` by `forget BandCat`.

**Main declarations**

- `BandCat`, `BandCat.of`, `BandCat.Hom`, `BandCat.ofHom`, `BandEquiv.toBandCatIso`, `CategoryTheory.Iso.toBandEquiv`, `BandCat.isIso_iff_bijective_and_reflectsNull`: bundled category of bands and isomorphism characterization.
- `BandCat.Sections`, `BandCat.sectionsProj`, `BandCat.sectionsLift`, `BandCat.Sections.mem_nullSet_iff`, `BandCat.Sections.mem_nullIdeal_iff`, `BandCat.Sections.isNullFamily_iff`, `BandCat.Sections.sum_of_mem_nullIdeal_iff`, `BandCat.Sections.isUnit_iff`, `BandCat.Sections.mapNatTrans`, `BandCat.Sections.equivOfNatIso`, `BandCat.sectionsEquivForgetSections`: compatible sections.
- `BandCat.limitCone`, `BandCat.limitConeIsLimit`, `BandCat.instHasLimit`, `BandCat.instHasLimitsOfShape`, `BandCat.instHasLimitsOfSize`, `BandCat.instHasLimits`, `BandCat.instPreservesLimitForget`, `BandCat.instPreservesLimitsOfShapeForget`, `BandCat.instPreservesLimitsOfSizeForget`, `BandCat.instPreservesLimitsForget`: limits and preservation by the forgetful functor.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Lorscheid 2024](https://doi.org/10.1016/j.jctb.2024.08.004), *Lift theorems for representations of matroids over pastures*


### Null Ideals, Band Morphisms, and Band Equivalences

`PaperLib.Algebra.Band.Morphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Morphisms.lean) · 72 public theorems · 18 definitions · 896 lines

This module establishes the ideal-theoretic reformulation of band null sets via `PointedFormalSum`, together with the morphism (`BandHom`, `→ᵇ`) and isomorphism (`BandEquiv`, `≃ᵇ`) API for `Band` and `Band.IsIdyll`:

1. **Null ideals (`Band.nullIdeal`, `Band.ofNullIdeal`)**: equivalence between the multiset formulation `Band.nullSet` (`Band.Defs`) and ideals `I : Ideal (PointedFormalSum B)` admitting unique additive inverses `PointedFormalSum.of a + PointedFormalSum.of b ∈ I`.
2. **Idyll and nontriviality characterizations**: `Band.isIdyll_iff`, `Band.IsIdyll.nontrivial`, and characterization of `Nontrivial B` via `{1} ∉ Band.nullSet` (`1 ∉ Band.nullIdeal B`).
3. **Band morphisms (`BandHom`, `B →ᵇ C`)**: pointed multiplicative homomorphisms preserving `Band.nullSet`, automatically preserving `Band.addInv` and `Band.eps`, inducing `unitsMap`, and reflecting zeros out of idylls (`BandHom.map_eq_zero_iff`).
4. **Null reflection and band isomorphisms (`BandHom.ReflectsNull`, `BandEquiv`, `B ≃ᵇ C`)**: equivalence between two-sided invertibility and bijectivity plus null reflection (`BandHom.exists_inv_iff_bijective_and_reflectsNull`, `BandEquiv.ofBijectiveReflects`), mutual inverse constructor `BandEquiv.ofBandHom`, and transport of `Band.IsIdyll` along `≃ᵇ`.

**Main declarations**

- `Band.filter_ne_zero_mem_nullSet`, `Band.nullIdeal`, `Band.mem_nullIdeal_iff`, `Band.multiset_sum_map_of_mem_nullIdeal_iff`, `Band.sum_of_mem_nullIdeal_iff`, `Band.ofNullIdeal`, `Band.nullIdeal_ofNullIdeal`: null-ideal correspondence.
- `Band.IsIdyll.nontrivial`, `Band.isIdyll_iff`, `Band.nontrivial_iff_one_notMem_nullSet`, `Band.nontrivial_iff_one_notMem_nullIdeal`: idyll and nontriviality characterizations.
- `BandHom`, `BandHom.map_nullSet`, `BandHom.map_null`, `BandHom.map_isNullFamily`, `BandHom.ofNullIdeal`, `BandHom.map_addInv`, `BandHom.map_eps`, `BandHom.id`, `BandHom.comp`, `BandHom.unitsMap`, `BandHom.ReflectsNull`, `BandHom.reflectsNull_iff_forall_fin`, `BandHom.map_eq_zero_iff`, `BandHom.exists_inv_iff_bijective_and_reflectsNull`.
- `BandEquiv`, `BandEquiv.toBandHom`, `BandEquiv.refl`, `BandEquiv.symm`, `BandEquiv.trans`, `BandEquiv.unitsEquiv`, `BandEquiv.ofBandHom`, `BandEquiv.ofBijectiveReflects`, `BandEquiv.ofNullSet`, `BandEquiv.ofNullIdeal`, `BandEquiv.isIdyll`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Bowler 2018](https://doi.org/10.1063/1.5043953), *Matroids over hyperfields*


### Unit-Subgroup Quotient Bands and Transition Morphisms

`PaperLib.Algebra.Band.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Quotient.lean) · 75 public theorems · 13 definitions · 740 lines

Constructs the unit-subgroup quotient band `QuotientBand B U` ($B / U$) of a band `B` modulo `U : Subgroup Bˣ`, its `Band` structure via the pushforward null ideal, universal property, functoriality, subgroup transitions, unit-group isomorphism $(B / U)^\times \cong B^\times / U$, and preservation of `Band.IsIdyll`, with non-vacuity benchmarks on `KrasnerBand`.

**Main declarations**

- `QuotientBand`, `QuotientBand.unitOrbitRel`, `QuotientBand.unitOrbitSetoid`, `QuotientBand.mk`: $U$-orbit relation, quotient carrier $B / U$, and pointed projection.
- `QuotientBand.instBand`, `QuotientBand.nullIdeal_eq`, `QuotientBand.mem_nullIdeal_iff_exists_map`, `QuotientBand.mem_nullSet_iff_exists_map`, `QuotientBand.sum_of_mk_mem_nullIdeal_iff`, `QuotientBand.finset_sum_of_mk_mem_nullIdeal_iff`, `QuotientBand.isNullFamily_mk_iff`, `QuotientBand.fin_isNullFamily_mk_iff`, `QuotientBand.addInv_mk`, `QuotientBand.eps_eq`.
- `QuotientBand.mkBandHom`, `QuotientBand.lift`, `QuotientBand.liftEquiv`, `QuotientBand.hom_ext`, `QuotientBand.map`, `QuotientBand.mapEquiv`, `QuotientBand.transition`, `QuotientBand.botEquiv`.
- `QuotientBand.isUnit_mk_iff`, `QuotientBand.unitsEquiv`, `QuotientBand.unitsMap_transition_comp_unitsEquiv`, `QuotientBand.instIsIdyll`.
- `KrasnerBand.instSubsingletonUnits`, `KrasnerBand.quotientTopEquiv`, `KrasnerBand.pair_one_mem_quotient_nullSet`, `KrasnerBand.zero_one_not_mem_quotient_nullSet`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Lorscheid 2024](https://doi.org/10.1016/j.jctb.2024.08.004), *Lift theorems for representations of matroids over pastures*


### Commutative Ring Bands, Full Faithfulness, and Sign Subbands

`PaperLib.Algebra.Band.Rings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Rings.lean) · 35 public theorems · 11 definitions · 360 lines

This module develops the band theory of commutative rings on the canonical instance `Band.ofCommRing` (`PaperLib.Algebra.Band.Examples`), establishing:

1. **Evaluation and null-ideal correspondence**: the formal-sum evaluation ring homomorphism `Band.evalSum : PointedFormalSum R →+* R`, null-set and null-ideal characterizations (`Band.mem_nullSet_ofCommRing_iff`, `Band.mem_nullIdeal_ofCommRing_iff`, `Band.sum_of_mem_nullIdeal_ofCommRing_iff`), additive inversion (`Band.addInv_ofCommRing`), and the idyll criterion (`Band.isIdyll_ofCommRing_iff`).
2. **Full faithfulness of `Band.ofCommRing`**: functorial maps `Band.ofRingHom` and `Band.ofRingEquiv`, inverse extractions `Band.toRingHom` and `Band.toRingEquiv`, and canonical bijections `Band.ringHomEquivBandHom : (R →+* S) ≃ (R →ᵇ S)` and `Band.ringEquivEquivBandEquiv : (R ≃+* S) ≃ (R ≃ᵇ S)`.
3. **Sign subbands `{0, 1, -1}`**: the bottom subband `Band.pmOneSubband R` of a commutative ring, its `Band.IsIdyll` instance when `[Nontrivial R]`, three-element equivalence `Band.pmOneSubbandEquivFinThree` when `(2 : R) ≠ 0`, and the rational sign idyll `Band.signSubbandRat`.

**Main declarations**

- `Band.evalSum`, `Band.mem_nullSet_ofCommRing_iff`, `Band.mem_nullIdeal_ofCommRing_iff`, `Band.sum_of_mem_nullIdeal_ofCommRing_iff`, `Band.addInv_ofCommRing`, `Band.isIdyll_ofCommRing_iff`: ring-band evaluation, null ideal, and idyll characterization.
- `Band.ofRingHom`, `Band.ofRingEquiv`, `Band.toRingHom`, `Band.ringHomEquivBandHom`, `Band.toRingEquiv`, `Band.ringEquivEquivBandEquiv`, `Band.nonempty_ringEquiv_iff_nonempty_bandEquiv`: full faithfulness of `Band.ofCommRing`.
- `Band.pmOneSubband`, `Band.pmOneSubband_eq_bot`, `Band.instIsIdyllPmOneSubband`, `Band.pmOneSubbandEquivFinThree`, `Band.signSubbandRat`, `Band.signSubbandRatEquivFinThree`: sign subbands `{0, 1, -1}` and the rational three-element sign idyll.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Lorscheid 2020](https://doi.org/10.1016/j.jalgebra.2020.10.024), *Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*


### Pointed Submonoids and Subbands

`PaperLib.Algebra.Band.Subband` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Subband.lean) · 53 public theorems · 9 definitions · 621 lines

This module defines `SubmonoidWithZeroClass`, bundled `SubmonoidWithZero`, and `Subband C` over any band `C`:

1. **`SubmonoidWithZeroClass` and `SubmonoidWithZero`**: mixin class extending `SubmonoidClass` and `ZeroMemClass`, sharing `SubmonoidClass.toCommMonoid` cleanly in `SubmonoidWithZeroClass.toCommMonoidWithZero` to avoid `One`/`Mul`/`Pow`/`CommMonoid` diamonds, together with the bundled `SubmonoidWithZero` structure and its canonical inclusion `→*₀`.
2. **Subbands (`Subband C`)**: pointed submonoids of `C` containing `Band.eps C`, hence closed under `Band.addInv`, carrying the induced `Band` structure with multiset null set `{m | m.map Subtype.val ∈ Band.nullSet}` and null-reflecting inclusion `Subband.subtypeBandHom`.
3. **Complete lattice, functoriality, and idylls**: `CompleteLattice (Subband C)` with `⊥ = {0, 1, Band.eps C}`, pullback `Subband.comap`, pushforward `Subband.map`, inclusion maps, and `Band.IsIdyll` criteria (`Subband.instIsIdyllBot`, `Subband.isIdyll`).

**Main declarations**

- `SubmonoidWithZeroClass`, `SubmonoidWithZeroClass.toCommMonoidWithZero`, `SubmonoidWithZeroClass.subtype`, `SubmonoidWithZero`, `SubmonoidWithZero.subtype`.
- `Subband`, `Subband.eps_mem`, `Subband.addInv_mem`, `Subband.addInv_mem_iff`, `Subband.instBand`, `Subband.mem_nullSet_iff`, `Subband.mem_nullIdeal_iff`, `Subband.isNullFamily_iff`, `Subband.sum_of_mem_nullIdeal_iff`, `Subband.coe_addInv`, `Subband.coe_eps`.
- `Subband.subtypeBandHom`, `Subband.subtypeBandHom_reflectsNull`, `Subband.inclusion`, `Subband.instCompleteLattice`, `Subband.mem_bot`, `Subband.comap`, `Subband.map`, `Subband.instIsIdyllBot`, `Subband.isIdyll`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker & Lorscheid 2024](https://doi.org/10.1016/j.jctb.2024.08.004), *Lift theorems for representations of matroids over pastures*


### Inverse Systems of Bands, Unit Limits, and Directed Idyll Decomposition

`PaperLib.Algebra.Band.Tower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Band/Tower.lean) · 74 public theorems · 29 definitions · 797 lines

Contravariant inverse systems of bands (`BandTower`), concrete limits (`BandTower.Limit`), categorical cones in `BandCat`, functoriality and reindexing, unit limits (`BandTower.UnitLimit`), and the directed idyll decomposition $\varprojlim_\Lambda B_\lambda \cong \{0\} \sqcup \varprojlim_\Lambda B_\lambda^\times$.

**Main declarations**

- `BandTower`, `BandTower.Limit`, `BandTower.proj`, `BandTower.lift`, `BandTower.coneEquiv`, `BandTower.diagram`, `BandTower.limitBandEquivSections`, `BandTower.cone`, `BandTower.coneIsLimit`
- `BandTower.mapLimit`, `BandTower.mapLimit_injective`, `BandTower.mapLimit_reflectsNull`, `BandTower.equivLimit`, `BandTower.reindexCofinalEquiv`, `BandTower.reindexOrderIsoLimitEquiv`, `BandTower.natPnatOrderIso`, `BandTower.UnitLimit`, `BandTower.unitsEquiv`, `BandTower.instIsIdyllLimit`, `Band.IsIdyll.withZeroUnitsEquiv`, `BandTower.idyllLimitMulEquivWithZero`, `BandTower.bijective_lift_iff_bijective_liftUnits`, `BandTower.bijective_lift_iff`, `BandTower.const`, `BandTower.exists_directed_idyll_tower_equiv`, `BandTower.subsingleton_limit_pempty`, `BandTower.exists_ne_zero_not_isUnit_of_not_isDirected`

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*; [Baker, Lorscheid & Zhang 2025](https://doi.org/10.5070/c65165012), *Foundations of matroids Part 2: Further theory, examples, and computational methods*; [Baker & Lorscheid 2024](https://doi.org/10.1016/j.jctb.2024.08.004), *Lift theorems for representations of matroids over pastures*


