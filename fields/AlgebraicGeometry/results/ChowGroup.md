# Chow Group

Area `PaperLib.AlgebraicGeometry.ChowGroup` of DeepMind's PaperLib: 12 modules, 370 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineBundleSurjectivity` | 8 | Surjectivity of Flat Pullback for Zariski Affine Bundles (Fulton Prop. 1.9) |
| `CartierDescent` | 17 | Cartier Divisor Descent and Two-Dimensional Normal Local Reciprocity |
| `ChernCompatibility` | 24 | Proper Projection Formula and Rational Equivalence Compatibility of `c₁(𝒪(1))` |
| `Cycles` | 69 | Cycle Groups, Thickening Invariance, Flat Local Length, and Flat Pullback Functoriality |
| `FlatPullback` | 41 | Flat Pullback on Chow Groups and Finite Flat Push-Pull |
| `HomotopyInvariance` | 22 | Homotopy Invariance of Chow Groups (Fulton Theorem 3.3 / Stacks 02TX) |
| `LocalizationHomotopy` | 34 | Chow Localization Exactness, Excision, and Zariski Affine Bundles |
| `OrderOfVanishing` | 25 | Herbrand Quotients, Two-Dimensional Order Symmetry, and Principal Cycles |
| `ProperDivisorPushforward` | 5 | Proper Pushforward of Principal Divisors (Fulton Proposition 1.4) |
| `ProperPushforward` | 28 | Proper Pushforward on Chow Groups and Proper Zero-Cycle Degree |
| `PushforwardPullback` | 27 | Proper–Flat Base Change on Algebraic Cycles and Chow Groups (Fulton Prop. 1.7) |
| `RationalEquivalence` | 70 | Linear Universal Properties, Thickening Invariance, Coproduct Additivity, and Top Chow Groups |

### Surjectivity of Flat Pullback for Zariski Affine Bundles (Fulton Prop. 1.9)

`PaperLib.AlgebraicGeometry.ChowGroup.AffineBundleSurjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/AffineBundleSurjectivity.lean) · 8 public theorems · 2 definitions · 1,473 lines

Following Fulton's *Intersection Theory* (Proposition 1.9), this module proves surjectivity of flat pullback on integral and rational Chow groups for arbitrary Zariski-locally trivial affine `r`-bundles over Noetherian `κ`-schemes locally of finite type:

1. **General Zariski affine `r`-bundles**: `flatPullback_surjective_of_isZariskiAffineBundle` and `rationalFlatPullback_surjective_of_isZariskiAffineBundle`, proved by double induction on the fiber rank `r` and Noetherian closed subsets `Z ⊆ X` together with polynomial localization on `Spec A[X]` over generic points of integral closed subschemes.
2. **Geometric vector bundles and relative affine spaces**: specializations `flatPullback_surjective_totalSpaceScheme`, `rationalFlatPullback_surjective_totalSpaceScheme`, `flatPullback_surjective_affineSpace`, and `rationalFlatPullback_surjective_affineSpace`.
3. **Non-degenerate witnesses**: explicit verification on `𝔸^r_κ ↘ Spec κ` and on the total space of the non-trivial line bundle `𝒪_{ℙ¹_κ}(1)` over `ℙ¹_κ`.

**Main declarations**

- `AlgebraicGeometry.Chow.flatPullback_surjective_of_isZariskiAffineBundle`, `rationalFlatPullback_surjective_of_isZariskiAffineBundle`.
- `AlgebraicGeometry.Chow.flatPullback_surjective_totalSpaceScheme`, `rationalFlatPullback_surjective_totalSpaceScheme`, `flatPullback_surjective_affineSpace`, `rationalFlatPullback_surjective_affineSpace`.
- `AlgebraicGeometry.Chow.flatPullback_affineSpace_spec_witness`, `flatPullback_totalSpace_projectiveLine_witness`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of flat pullback on CH_* and CH_*_Q for Zariski affine r-bundles, geometric vector bundles, and relative affine spaces. (6 declarations; Fulton 1998; Rost 1996; Vistoli 1989)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### Cartier Divisor Descent and Two-Dimensional Normal Local Reciprocity

`PaperLib.AlgebraicGeometry.ChowGroup.CartierDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/CartierDescent.lean) · 17 public theorems · 4 definitions · 1,373 lines

Following Fulton's *Intersection Theory* (Theorem 2.4, Lemma A.2.6) and Stacks Project Tag 02R9, this module establishes consecutive-degree homogeneous prime avoidance over arbitrary commutative rings, two-dimensional normal local domain coprime factorization and divisor-order reciprocity, and Cartier–principal cycle vanishing `c₁([𝒪_W(I)]) ∩_cyc div_W(r) = 0` on normal schemes.

**Main declarations**

- `AlgebraicGeometry.Chow.exists_consecutive_degree_mem_basicOpen`: consecutive-degree homogeneous prime avoidance on `Proj 𝒜` over an arbitrary commutative ring.
- `IsLocalRing.krullDimLE_one_localizationAtPrime`, `IsLocalRing.ordFracAddAtPrime`, `IsLocalRing.ordFracAddAtPrime_def`, `IsLocalRing.ordFracAddAtPrime_zero`, `IsLocalRing.ordFracAddAtPrime_one`, `IsLocalRing.ordFracAddAtPrime_mul`, `IsLocalRing.ordFracAddAtPrime_inv`, `IsLocalRing.ordFracAddAtPrime_div`, `IsLocalRing.ordFracAddAtPrime_algebraMap`: additive order at height-one primes.
- `IsLocalRing.exists_unit_algebraMap_eq_of_ordFracAdd_eq_zero`, `IsLocalRing.exists_div_coprime_of_ordFracAdd_eq_zero`, `IsLocalRing.krullDimLE_one_quotient_of_height_eq_one`, `IsLocalRing.localizationToFractionQuotient`, `IsLocalRing.localizationToFractionQuotient_algebraMap`, `IsLocalRing.residueAtPrime`, `IsLocalRing.residueAtPrime_eq_div`, `IsLocalRing.sum_ordFracAddAtPrime_mul_ord_quotient_eq_div`, `IsLocalRing.sum_ordFracAdd_mul_ord_quotient_eq`: coprime factorization and two-dimensional normal local reciprocity.
- `AlgebraicGeometry.Chow.intersectCycle_principalCycle_eq_zero_of_disjoint`: Cartier–principal cycle vanishing on normal schemes.

**Literature-linked results**

- *theorem, close match* — Two-dimensional normal local reciprocity and vanishing of c_1(O_W(I)) cap div_W(r) for disjoint Cartier and principal divisors. (6 declarations; Fulton 1998; Serre 2000; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


### Proper Projection Formula and Rational Equivalence Compatibility of `c₁(𝒪(1))`

`PaperLib.AlgebraicGeometry.ChowGroup.ChernCompatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/ChernCompatibility.lean) · 24 public theorems · 3 definitions · 999 lines

Following Fulton's *Intersection Theory* (Proposition 2.3(c), Theorem 2.4) and Stacks Project Tag `02RA`, this module establishes:

1. **General proper projection formula** for `LineBundleClass.intersectCycle` and `chernOneCap`, together with `ℤ`-linear and `ℚ`-linear wrappers `chernOneCapLinear` and `rationalChernOneCap`, compatibility with `1`, `*`, `⁻¹`, proper pushforward, and closed-immersion pushforward.
2. **Unconditional rational equivalence compatibility** (`IsRatCompatible`) of `𝒪(1)` and `𝒪(n)` on `Proj 𝒜` and their pullbacks along arbitrary morphisms `p : X ⟶ Proj 𝒜`, specialized to `projectiveSpace R m₀`, `coordProjectiveSpace R ι`, `projectiveLine R`, and arbitrary globally generated invertible sheaves (`IsGeneratingSectionFamily`).
3. **Non-degenerate witnesses on `ℙ¹_κ`** verifying `IsRatCompatible` in dimensions `1` and `0`, nontriviality and degree `1` of `c₁(𝒪(1)) ∩ [ℙ¹_κ]`, and proper projection compatibility along `ℙ¹_κ ↘ Spec κ`.

**Main declarations**

- `AlgebraicGeometry.Chow.properPushforward_intersectCycle`, `AlgebraicGeometry.Chow.properPushforward_chernOneCap`
- `AlgebraicGeometry.Chow.chernOneCapLinear`, `AlgebraicGeometry.Chow.chernOneCapLinear_def`, `AlgebraicGeometry.Chow.chernOneCapLinear_apply`, `AlgebraicGeometry.Chow.chernOneCap_one`, `AlgebraicGeometry.Chow.chernOneCap_mul`, `AlgebraicGeometry.Chow.chernOneCap_inv`
- `AlgebraicGeometry.Chow.rationalChernOneCap`, `AlgebraicGeometry.Chow.rationalChernOneCap_def`, `AlgebraicGeometry.Chow.rationalChernOneCap_tmul`, `AlgebraicGeometry.Chow.rationalProperPushforward_rationalChernOneCap`, `AlgebraicGeometry.Chow.rationalPushforward_rationalChernOneCap`
- `AlgebraicGeometry.Chow.RatEquivFamily.finite_index`, `AlgebraicGeometry.Chow.twistingSheaf_isInvertible_of_iSup_eq_top`, `AlgebraicGeometry.Chow.isRatCompatible_pullback_twistingSheaf_one`, `AlgebraicGeometry.Chow.isRatCompatible_pullback_twistingSheaf`, `AlgebraicGeometry.Chow.isRatCompatible_twistingSheaf`, `AlgebraicGeometry.Chow.isRatCompatible_pullback_projectiveSpaceTwistingOne`, `AlgebraicGeometry.Chow.isRatCompatible_projectiveSpaceTwistingOne`, `AlgebraicGeometry.Chow.isRatCompatible_pullback_coordProjectiveSpace_twistingSheaf`, `AlgebraicGeometry.Chow.isRatCompatible_coordProjectiveSpace_twistingSheaf`, `AlgebraicGeometry.Chow.isRatCompatible_pullback_projectiveLine_twistingLineBundleClass`, `AlgebraicGeometry.Chow.isRatCompatible_projectiveLine_twistingLineBundleClass`, `AlgebraicGeometry.Chow.isRatCompatible_of_isGeneratingSectionFamily`
- `AlgebraicGeometry.Chow.projectiveLine_chernOneCap_witness`

**Literature-linked results**

- *theorem, close match* — Proper projection formula and rational-equivalence compatibility of globally generated and twisting invertible sheaves. (8 declarations; Fulton 1998; Vistoli 1989; Fulton 1975)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Roberts 1998](https://doi.org/10.1017/cbo9780511529986), *Multiplicities and Chern Classes in Local Algebra*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Fulton 1975](https://doi.org/10.1007/bf02684300), *Rational equivalence on singular varieties*


### Cycle Groups, Thickening Invariance, Flat Local Length, and Flat Pullback Functoriality

`PaperLib.AlgebraicGeometry.ChowGroup.Cycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/Cycles.lean) · 69 public theorems · 15 definitions · 1,018 lines

Flags: 1 formalization caveat

Dimension-graded cycle groups `Z_k(X)` on quasi-compact schemes, thickening invariance, dimension-graded fundamental cycles, flat local length multiplicativity, and functoriality and fundamental/subscheme-cycle compatibility of flat pullback.

**Main declarations**

- `AlgebraicGeometry.Chow`: `cyclesOfDimensionEquivFinsupp`, `cyclesOfDimensionBasis`, `cyclesOfDimension_free`, `cyclesPushforwardLinear`, `cyclesMapLinear`, `cyclesOfDimensionThickeningEquiv`, `cyclesOfDimensionReducedEquiv`, `cyclesOfDimensionEquivOfIso`, `fundamentalCycleOfDim`, `cycleDimPart`, `subschemeCycleOfDim`, `subschemeCycleDimPart`, `cyclesFlatPullbackLinear`, `cyclesFlatPullback_id`, `cyclesFlatPullback_comp`, and witnesses on `Spec(K[ε])` and `Spec(K[T])`.
- `IsLocalRing`: `length_quotient_map_eq_mul_of_flat`, `length_self_eq_mul_fiber_of_flat`, `toNat_length_self_eq_mul_fiber_of_flat`.
- `AlgebraicGeometry.Scheme.Hom` & `AlgebraicCycle`: `fiberMultiplicity_comp`, `ker_stalkMap_of_isClosedImmersion_cycles`, `fiberMultiplicity_of_isPullback_isClosedImmersion`, `flatPullback_comp`, `flatPullback_fundamentalCycle`, `flatPullback_subschemeCycle`.

**Literature-linked results**

- *theorem, close match* — Multiplicativity of Artinian local lengths along flat local homomorphisms and functoriality and subscheme compatibility of flat cycle pullback. (6 declarations; Fulton 1998; Matsumura 1987; Vistoli 1989)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### Flat Pullback on Chow Groups and Finite Flat Push-Pull

`PaperLib.AlgebraicGeometry.ChowGroup.FlatPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/FlatPullback.lean) · 41 public theorems · 9 definitions · 1,138 lines

Flat pullback `f^* : CH_m(Y) →ₗ[ℤ] CH_{m+d}(X)` and its rationalization `f^*_ℚ : CH_m(Y)_ℚ →ₗ[ℚ] CH_{m+d}(X)_ℚ` for flat morphisms `f : X ⟶ Y` of pure relative dimension `d` between schemes locally of finite type over a field `k` (Fulton, *Intersection Theory*, §1.7, Lemma 1.7.1, Theorem 1.7; Stacks Project, Tag `02R6`).

**Main declarations**

- `AlgebraicGeometry.Chow.chowGroupCongr`, `rationalChowGroupCongr`, `mem_pointsOfDimension_of_coheight_eq_zero_of_flat`: reindexing equivalences and flat dimension shift for codimension-zero points.
- `AlgebraicGeometry.Chow.flatPullback_div_mem_ratEquiv`, `cyclesFlatPullback_mem_ratEquiv`: preservation of principal cycles and rational equivalence under flat pullback.
- `AlgebraicGeometry.Chow.flatPullback`, `rationalFlatPullback`, `flatPullback_id`, `flatPullback_comp`, `flatPullback_eq_openPullback`, `flatPullback_fundamentalCycleOfDim`, `flatPullback_subschemeCycleOfDim`, `flatPullback_subschemeChowClass`, `flatPullback_closedSubschemeClass_subschemeι`, `flatPullback_fundamentalClass_of_isIntegral`, `flatPullback_fundamentalClass_of_isThickening`, `rationalFlatPullback_id`, `rationalFlatPullback_comp`, `rationalFlatPullback_eq_rationalOpenPullback`: functoriality, open-restriction agreement, and fundamental/closed-subscheme compatibility.
- `AlgebraicGeometry.Chow.finitePushforwardLinear`, `rationalFinitePushforward`, `finitePushforward_flatPullback_eq_smul`, `rationalFinitePushforward_rationalFlatPullback_eq_smul`, `rationalFlatPullback_injective_of_isFinite`: finite flat push-pull and rational injectivity.
- `AlgebraicGeometry.Chow.flatPullback_specDualNumberProj_witness`, `specPolynomialProj`, `flat_specPolynomialProj`, `pureRelativeDimension_specPolynomialProj`, `flatPullback_specPolynomialProj_equiv`: ramified and positive-relative-dimension witnesses.

**Literature-linked results**

- *theorem, close match* — Preservation of rational equivalence under flat pullback, functoriality, and finite flat push-pull injectivity on rational Chow groups. (7 declarations; Fulton 1998; Vistoli 1989; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


### Homotopy Invariance of Chow Groups (Fulton Theorem 3.3 / Stacks 02TX)

`PaperLib.AlgebraicGeometry.ChowGroup.HomotopyInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/HomotopyInvariance.lean) · 22 public theorems · 13 definitions · 1,455 lines

Following Fulton's *Intersection Theory* (Theorem 3.3, Proposition 1.9) and Stacks Project Tag `02TX`, this module proves full homotopy invariance of integral and rational Chow groups for arbitrary finite-rank relative affine spaces `𝔸(I; X) ↘ X` over Noetherian `κ`-schemes locally of finite type:

1. **The infinity Cartier divisor on `ℙ¹_κ` and the product `P(X) := X ×_κ ℙ¹_κ`**: the infinity section `i_∞ : Spec κ ↪ ℙ¹_κ` cuts out an effective Cartier divisor `I_∞ = (i_∞).ker` (`isEffectiveCartier_ker_infinitySection`) whose invertible ideal sheaf has Picard class `[𝒪_{ℙ¹_κ}(1)]⁻¹` (`mk_toInvertibleSheaf_ker_infinitySection`). Pulling back to `P(X) = X ×_κ ℙ¹_κ` exhibits `X` via `i_{∞,X}` and `𝔸¹_X` via `j_X` as complementary closed and open subschemes.
2. **Left inverse via `p_{X,*} (c₁(q_X^* 𝒪(1)) ∩ -)` and homotopy equivalence**: the linear map `P(X) → CH_m(X)` given by `γ ↦ p_{X,*} (c₁(q_X^* 𝒪(1)) ∩ γ)` vanishes on `range(i_{∞,X,*})`, hence descends across Chow localization to a `ℤ`-linear map `homotopyLeftInverse : CH_{m+1}(𝔸¹_X) →ₗ[ℤ] CH_m(X)` retracting `(𝔸¹_X ↘ X)^*`. Combined with surjectivity from `AffineBundleSurjectivity` and induction on `r = Nat.card I`, flat pullback induces `homotopyEquivAffineSpace : CH_m(X) ≃ₗ[ℤ] CH_{m + r}(𝔸(I; X))` and its `ℚ`-linear counterpart `rationalHomotopyEquivAffineSpace`.
3. **Non-degenerate homotopy witnesses**: explicit computations over `ℙ¹_κ` and `Spec κ` (`CH_2(𝔸¹_{ℙ¹_κ}) ≃ₗ[ℤ] CH_1(ℙ¹_κ) ≃ₗ[ℤ] ℤ`, `CH_1(𝔸¹_{ℙ¹_κ}) ≃ₗ[ℤ] CH_0(ℙ¹_κ)`, `CH_0(𝔸¹_{ℙ¹_κ}) = 0`, and `CH_r(𝔸^r_κ) ≃ₗ[ℤ] ℤ`).

**Main declarations**

- `AlgebraicGeometry.Chow.isEffectiveCartier_ker_infinitySection`, `AlgebraicGeometry.Chow.mk_toInvertibleSheaf_ker_infinitySection`.
- `AlgebraicGeometry.Chow.projectiveLineProduct`, `AlgebraicGeometry.Chow.projectiveLineProduct_def`, `AlgebraicGeometry.Chow.projectiveLineProductProj`, `AlgebraicGeometry.Chow.projectiveLineProductToLine`, `AlgebraicGeometry.Chow.isPullback_projectiveLineProduct`, `AlgebraicGeometry.Chow.infinitySectionBaseChange`, `AlgebraicGeometry.Chow.infinitySectionBaseChange_proj`, `AlgebraicGeometry.Chow.infinitySectionBaseChange_toLine`, `AlgebraicGeometry.Chow.affineSpaceOneToProjectiveLineProduct`, `AlgebraicGeometry.Chow.affineSpaceOneToProjectiveLineProduct_proj`.
- `AlgebraicGeometry.Chow.homotopyIntersectionMap`, `AlgebraicGeometry.Chow.homotopyIntersectionMap_def`, `AlgebraicGeometry.Chow.homotopyIntersectionMap_apply`, `AlgebraicGeometry.Chow.homotopyIntersectionMap_pushforwardLinear_infinitySectionBaseChange`, `AlgebraicGeometry.Chow.homotopyLeftInverse`, `AlgebraicGeometry.Chow.homotopyLeftInverse_openPullbackLinear`, `AlgebraicGeometry.Chow.locallyOfFiniteType_affineSpace_toBase`.
- `AlgebraicGeometry.Chow.homotopyLeftInverse_flatPullback`, `AlgebraicGeometry.Chow.flatPullback_bijective_affineSpace`, `AlgebraicGeometry.Chow.homotopyEquivAffineSpace`, `AlgebraicGeometry.Chow.homotopyEquivAffineSpace_apply`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpace`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpace_apply`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpace_tmul`, `AlgebraicGeometry.Chow.homotopyEquivAffineSpaceFin`, `AlgebraicGeometry.Chow.homotopyEquivAffineSpaceFin_apply`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpaceFin`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpaceFin_apply`, `AlgebraicGeometry.Chow.rationalHomotopyEquivAffineSpaceFin_tmul`.
- `AlgebraicGeometry.Chow.homotopyEquivAffineSpace_projectiveLine_witness`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity of flat pullback along relative affine spaces A(I; X) -> X via P^1 compactification and localization. (5 declarations; Fulton 1998; Rost 1996; Fulton 1975)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*; [Fulton 1975](https://doi.org/10.1007/bf02684300), *Rational equivalence on singular varieties*


### Chow Localization Exactness, Excision, and Zariski Affine Bundles

`PaperLib.AlgebraicGeometry.ChowGroup.LocalizationHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/LocalizationHomotopy.lean) · 34 public theorems · 7 definitions · 717 lines

Following Fulton's *Intersection Theory* (§1.8–1.9), this module establishes:

1. **`ℤ`-linear and `ℚ`-linear localization exactness and open–flat base change**: linearized localization exactness, quotient identifications `CH_n(X) ⧸ range(i_*) ≃ₗ[ℤ] CH_n(U)`, low-dimension excision isomorphisms `CH_n(X) ≃ₗ[ℤ] CH_n(U)` (and `ℚ`-linear counterparts), and commutativity of open restriction with flat pullback.
2. **Zariski affine bundles**: `IsZariskiAffineBundle r π` (Zariski-local triviality over `𝔸^r_U`), structural isomorphism invariance, pullback stability, smoothness of relative dimension `r`, flatness, pure relative dimension `r`, locally-of-finite-type, affineness, and Noetherian permanence, instantiated for relative affine spaces `𝔸(ULift.{u} (Fin r); X) ↘ X` and rank-`r` geometric vector bundles `((totalSpaceScheme X).obj E.obj).hom`, together with `pureRelativeDimension_affineSpace` and `pureRelativeDimension_affineSpace_fin`.
3. **Non-degenerate witnesses**: excision `CH_1(ℙ¹_κ) ≃ₗ[ℤ] CH_1(Spec κ[X])` (sending `[ℙ¹_κ]` to `[Spec κ[X]] ≠ 0`), localization quotient `CH_0(ℙ¹_κ) ⧸ range(i_{∞,*}) ≃ₗ[ℤ] CH_0(Spec κ[X])`, and Zariski affine bundle structures over `ℙ¹_κ`.

**Main declarations**

- `AlgebraicGeometry.Chow.openPullbackLinear_surjective`, `ker_openPullbackLinear_eq_range_pushforwardLinear`, `exact_pushforwardLinear_openPullbackLinear`, `quotientRangePushforwardLinearEquiv`, `openPullbackLinearEquiv`, `openPullbackLinearEquivOfTopologicalKrullDimLt`, `ker_rationalOpenPullback_eq_range_rationalPushforward`, `rationalQuotientRangePushforwardEquiv`, `rationalOpenPullbackEquiv`, `rationalOpenPullbackEquivOfTopologicalKrullDimLt`, `openPullbackLinear_flatPullback_of_isPullback`, `openPullbackLinear_comp_flatPullback_of_isPullback`, `rationalOpenPullback_rationalFlatPullback_of_isPullback`.
- `AlgebraicGeometry.Chow.IsZariskiAffineBundle`, `isZariskiAffineBundle_iff`, `IsZariskiAffineBundle.of_iso`, `IsZariskiAffineBundle.of_isPullback`, `IsZariskiAffineBundle.smoothOfRelativeDimension`, `IsZariskiAffineBundle.smooth`, `IsZariskiAffineBundle.flat`, `IsZariskiAffineBundle.pureRelativeDimension`, `IsZariskiAffineBundle.locallyOfFiniteType`, `IsZariskiAffineBundle.isAffineHom`, `IsZariskiAffineBundle.isNoetherian`, `isZariskiAffineBundle_affineSpace`, `isZariskiAffineBundle_totalSpaceScheme`, `pureRelativeDimension_affineSpace`, `pureRelativeDimension_affineSpace_fin`.
- `AlgebraicGeometry.Chow.openPullbackLinear_projectiveLine_witness`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the integral and rational Chow localization sequence, open-flat base change, and flatness of geometric vector bundles. (7 declarations; Fulton 1998; Rost 1996; Vistoli 1989)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### Herbrand Quotients, Two-Dimensional Order Symmetry, and Principal Cycles

`PaperLib.AlgebraicGeometry.ChowGroup.OrderOfVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/OrderOfVanishing.lean) · 25 public theorems · 8 definitions · 1,091 lines

Local commutative-algebraic length formulas and scheme-theoretic principal-cycle theorems for Chow theory: (1) Herbrand quotient `e_R(a, M) = length_R(M / aM) - length_R(M[a])`, six-term snake additivity, and the prime-filtration length formula on one-dimensional Noetherian local rings; (2) Fulton Lemma A.2.6 / Stacks 02R9 two-dimensional local domain intersection symmetry without regularity; (3) `div(r) ∈ Z_d(W)` and unconditional degree vanishing of principal zero-cycles on arbitrary proper integral curves via finite regular normalization; (4) concrete witnesses on `k⟦X⟧` and `ℙ¹_k`.

**Main declarations**

- `Module.herbrandQuotient`, `Module.herbrandQuotient_def`, `Module.herbrandQuotient_of_subsingleton`, `Module.herbrandQuotient_congr`, `Module.herbrandQuotient_of_isFiniteLength`, `Module.isFiniteLength_ker_lsmul_of_exact`, `Module.isFiniteLength_quotient_lsmul_of_exact`, `Module.herbrandQuotient_eq_add_of_exact`, `Module.kerLsmulQuotientSpanEquiv`, `Module.kerLsmulQuotientSpanEquiv_apply`
- `IsLocalRing.herbrandQuotient_eq_finsum_minimalPrimes`, `IsLocalRing.length_quotient_span_singleton_eq_sum_minimalPrimes`, `IsLocalRing.herbrandQuotient_quotient_span_singleton_comm`, `IsLocalRing.herbrandQuotient_quotient_span_singleton_eq_finsum`, `IsLocalRing.sum_ord_mul_ord_quotient_comm`, `IsLocalRing.herbrandQuotient_powerSeries_X`
- `AlgebraicGeometry.Chow.div_mem_cyclesOfDimension`, `AlgebraicGeometry.Chow.principalCycle`, `AlgebraicGeometry.Chow.coe_principalCycle`, `AlgebraicGeometry.Chow.principalCycle_apply`, `AlgebraicGeometry.Chow.principalCycle_mul`, `AlgebraicGeometry.Chow.principalCycle_inv`, `AlgebraicGeometry.Chow.principalCycle_one`, `AlgebraicGeometry.Chow.principalCycle_mem_ratEquiv`, `AlgebraicGeometry.Chow.principalCycleHom`, `AlgebraicGeometry.Chow.principalCycleHom_apply`, `AlgebraicGeometry.Chow.genericPoint_mem_pointsOfDimension_one_of_isCurveOver`, `AlgebraicGeometry.Chow.cyclesDegree_div_eq_zero_of_isCurveOver`, `AlgebraicGeometry.Chow.cyclesDegree_principalCycle_projectiveLine_witness`

**Literature-linked results**

- *theorem, close match* — Additivity of Herbrand quotients, two-dimensional local order symmetry without regularity, multiplicativity of div(r), and deg(div r) = 0 on proper curves. (6 declarations; Fulton 1998; Serre 2000; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


### Proper Pushforward of Principal Divisors (Fulton Proposition 1.4)

`PaperLib.AlgebraicGeometry.ChowGroup.ProperDivisorPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/ProperDivisorPushforward.lean) · 5 public theorems · 0 definitions · 1,064 lines

Proper local finiteness, dominant dimension bounds, and both cases of Fulton's Proposition 1.4 for the proper pushforward `f_*(div r)` of a principal divisor on an integral scheme locally of finite type over a field `k` (Fulton, *Intersection Theory*, §1.4, Proposition 1.4; Stacks Project, Tag `02R3`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.locallyFinite_image_of_isProper`
- `AlgebraicGeometry.Scheme.Hom.topologicalKrullDim_le_of_isDominant`
- `AlgebraicGeometry.Scheme.Hom.finiteDimensional_functionField_of_dim_eq`
- `AlgebraicGeometry.Scheme.Hom.map_height_div_eq_zero_of_isProper_of_dim_lt`
- `AlgebraicGeometry.Scheme.Hom.map_height_div_eq_div_functionFieldNorm_of_isProper`

**Literature-linked results**

- *theorem, exact match* — Proper divisor pushforward formula: f_*(div r) = 0 when dim f(W) &lt; dim W and f_*(div r) = div(N_{K(W)/K(V)}(r)) when dim f(W) = dim W for proper morphisms. (5 declarations; Fulton 1998; Rost 1996; Grothendieck 1961)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Proper Pushforward on Chow Groups and Proper Zero-Cycle Degree

`PaperLib.AlgebraicGeometry.ChowGroup.ProperPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/ProperPushforward.lean) · 28 public theorems · 4 definitions · 498 lines

General proper pushforward of rational equivalence and Chow groups `CH_n(X)` and `CH_n(X)_ℚ`, together with the general zero-cycle degree homomorphism on proper schemes over a field (Fulton, *Intersection Theory*, §1.4; Stacks Project, Tag `02R3`).

**Main declarations**

- `AlgebraicGeometry.Chow.specOverSpec_self_eq_id`, `isOver_structureMorphism`, `cyclesMap_mem_ratEquiv_of_isProper`, `properPushforward`, `rationalProperPushforward`.
- `AlgebraicGeometry.Chow.isProper_specOverSpec_self`, `cyclesDegree_eq_zero_of_mem_ratEquiv_of_isProper`, `chowDegree`, `rationalChowDegree`.
- `AlgebraicGeometry.Chow.properPushforward_projectiveLine_fundamentalClass`, `chowDegree_projectiveLine_infinity`, `chowDegree_spec_field_extension`.

**Literature-linked results**

- *theorem, exact match* — Preservation of rational equivalence under proper pushforward, functoriality, and invariance of zero-cycle degree under proper pushforward. (6 declarations; Fulton 1998; Fulton 1975; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Fulton 1975](https://doi.org/10.1007/bf02684300), *Rational equivalence on singular varieties*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


### Proper–Flat Base Change on Algebraic Cycles and Chow Groups (Fulton Prop. 1.7)

`PaperLib.AlgebraicGeometry.ChowGroup.PushforwardPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/PushforwardPullback.lean) · 27 public theorems · 0 definitions · 1,354 lines

Artinian tensor-length base change, scheme-theoretic fiber multiplicity identification, the fiberwise proper–flat base-change identity, and commutativity of proper pushforward and flat pullback on cycle groups `Z_*(X)`, integral Chow groups `CH_*(X)`, and rational Chow groups `CH_*(X)_ℚ` (Fulton, *Intersection Theory*, Proposition 1.7; Stacks Project, Tag `02RD`).

**Main declarations**

- `IsLocalRing.length_tensorProduct_eq_finrank_mul_length`, `IsLocalRing.length_tensorProduct_eq_finsum_primeSpectrum`, `IsLocalRing.finrank_mul_length_eq_finsum_primeSpectrum`: Artinian tensor-length base change.
- `AlgebraicGeometry.Scheme.Hom`: `length_stalk_fiber_asFiber`, `geometricMultiplicity_fiber_asFiber`, `finsum_fiberMultiplicity_mul_residueDegree_of_isPullback`, `preimage_genericPoint_eq_singleton_of_dim_eq`, `finsum_fiberMultiplicity_mul_residueDegree_genericPoint_of_isPullback`: fiber multiplicity on scheme-theoretic fibers and the fiberwise base-change identity.
- `AlgebraicGeometry.Chow`: `cyclesFlatPullback_cyclesMap_of_isPullback`, `cyclesFlatPullbackLinear_comp_cyclesMapLinear_of_isPullback`: cycle-level proper–flat base change.
- `AlgebraicGeometry.Chow`: `flatPullback_properPushforward_of_isPullback`, `flatPullback_comp_properPushforward_of_isPullback`, `rationalFlatPullback_rationalProperPushforward_of_isPullback`, `rationalFlatPullback_comp_rationalProperPushforward_of_isPullback`, `flatPullback_pushforwardLinear_of_isPullback`, `openPullbackLinear_properPushforward_of_isPullback`, `openPullbackLinear_pushforwardLinear_of_isPullback`, `properPushforward_flatPullback_structureMorphism_of_isPullback`, `chowDegree_flatPullback_spec_field_extension`: Chow-level base change, closed/open specializations, and proper degree base change.
- `AlgebraicGeometry.Chow`: `flatPullback_properPushforward_projectiveLine_dualNumber_witness`, `flatPullback_properPushforward_projectiveLine_polynomial_witness`: non-degenerate witnesses on `ℙ¹_k` under ramified and positive-relative-dimension base change.

**Literature-linked results**

- *theorem, exact match* — Cartesian commutativity of proper pushforward and flat pullback at the cycle, integral Chow, and rational Chow levels. (7 declarations; Fulton 1998; Vistoli 1989; Grothendieck 1964)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Linear Universal Properties, Thickening Invariance, Coproduct Additivity, and Top Chow Groups

`PaperLib.AlgebraicGeometry.ChowGroup.RationalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ChowGroup/RationalEquivalence.lean) · 70 public theorems · 32 definitions · 1,016 lines

Structural properties of rational equivalence and Chow groups $\mathrm{CH}_k(X)$ and $\mathrm{CH}_k(X)_{\mathbb{Q}}$ on canonical scheme-theoretic carriers (Fulton, *Intersection Theory*, §1.3–1.5, Examples 1.3.1(a)–(b); Stacks Project Section 42.19).

**Main declarations**

- `AlgebraicGeometry.Chow.cycleClassLinear`, `liftLinear`, `exact_ratEquiv_cycleClassLinear`, `rationalCycleClass`, `rationalLift`, `exact_ratEquiv_rationalCycleClass`, `rationalChowGroupEquivRatOfUnique`, `pushforwardLinear`, `equivOfIsoLinear`, `rationalEquivOfIso`, `openPullbackLinear`.
- `AlgebraicGeometry.Chow.thickeningLift`, `chowGroupThickeningEquiv`, `rationalChowGroupThickeningEquiv`, `chowGroupReducedEquiv`, `rationalChowGroupReducedEquiv`.
- `AlgebraicGeometry.Chow.cyclesClopenPullback`, `chowGroupCoprodEquiv`, `rationalChowGroupCoprodEquiv`.
- `AlgebraicGeometry.Chow.chowGroupTopEquivInt`, `rationalChowGroupTopEquivRat`, `classGroupEquivChowGroupLinear`, `rationalClassGroupEquivChowGroup`, `fundamentalClass`, `closedSubschemeClass`, `fundamentalClass_eq_geometricMultiplicity_smul_pushforward`.
- `AlgebraicGeometry.Chow.dualNumberReduction`, `fundamentalClass_spec_dualNumber_eq_two_smul`, `fundamentalClass_spec_dualNumber_ne_pushforward`, `chowGroupCoprodSpecFieldEquivIntProd`, `finrank_rationalChowGroup_coprod_spec_field`, `chowGroupSpecPolynomialTopEquivInt`.

**Literature-linked results**

- *theorem, close match* — Exactness of rational equivalence quotients, invariance of Chow groups under nilpotent thickenings, and geometric-multiplicity expansion of [X]. (6 declarations; Fulton 1998; Fulton 1975; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1975](https://doi.org/10.1007/bf02684300), *Rational equivalence on singular varieties*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


