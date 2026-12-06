# Newton Okounkov

Area `PaperLib.AlgebraicGeometry.NewtonOkounkov` of DeepMind's PaperLib: 10 modules, 499 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KhovanskiiBasis` | 42 | Khovanskii Bases, Subduction, and Graded Semigroup Generation |
| `LinearValuation/Basic` | 110 | Linear Valuations, Leaf Spaces, Adapted Bases, and Algebra Valuations |
| `LinearValuation/FlagValuation` | 18 | Polynomial Flag Valuations and Minimal Total-Degree Valuations |
| `MonomialValuation/SAGBI` | 19 | Dickson Well-Foundedness, Monomial-Order Valuations, SAGBI Equivalence, and Robbiano–Sweedler |
| `MonomialValuation/SignedOrder` | 39 | Signed Monomial Orders and Opposite-Degree Valuations from Additive Equivalences |
| `RationalFunctionInitial` | 112 | Rational-Function $t$-Adic Initial Forms, Initial Algebras, and Khovanskii Bases |
| `SemigroupBody/Basic` | 69 | Graded Semigroups, Okounkov Cones, and Newton–Okounkov Bodies |
| `SemigroupBody/Polyhedral` | 20 | Polyhedral Slice Reduction and Canonical Newton–Okounkov Semigroup Examples |
| `VolumeAsymptotics/Series` | 38 | Graded Linear Series, Valuation Semigroups, and Hilbert Realization |
| `VolumeAsymptotics/Volume` | 32 | Asymptotic Volumes and Brunn–Minkowski Concavity for Newton–Okounkov Bodies |

### Khovanskii Bases, Subduction, and Graded Semigroup Generation

`PaperLib.AlgebraicGeometry.NewtonOkounkov.KhovanskiiBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/KhovanskiiBasis.lean) · 42 public theorems · 6 definitions · 680 lines

When `v : AlgebraValuation k A Γ` has leaves of dimension at most one over `k`, Kaveh–Manon's Khovanskii subduction principle lifts additive generators of `v.semigroup` to `k`-algebra generators of `A` under `WellFoundedGT v.semigroup`, or on locally finite `ℕ`-graded algebras. On the local ring `ℚ[X]_{(X)}` equipped with the `X`-adic valuation, `{X}` is a Khovanskii basis that fails to generate `ℚ[X]_{(X)}` as a `ℚ`-algebra, demonstrating the necessity of well-founded ascent.

**Main declarations**

- `AlgebraValuation`: `IsKhovanskiiBasis`, `IsSubalgebraKhovanskiiBasis`, `isSubalgebraKhovanskiiBasis_top_iff`, `isSubalgebraKhovanskiiBasis_iff_closure_eq`, `isSubalgebraKhovanskiiBasis_image_val_iff`, `isKhovanskiiBasis_iff_forall_exists_mem_closure`, `isKhovanskiiBasis_iff_leafMk_ne_zero`, `isKhovanskiiBasis_iff_leaf_span_of_hasOneDimLeaves`, `mem_span_closure_of_isKhovanskiiBasis`, `adjoin_eq_top_of_isKhovanskiiBasis`, `adjoin_eq_of_isSubalgebraKhovanskiiBasis`, `gradedAlgebraSemigroup`, `adjoin_eq_top_of_closure_eq_gradedAlgebraSemigroup`, `fg_gradedAlgebraSemigroup_iff`, `finiteType_of_fg_gradedAlgebraSemigroup`.
- `Polynomial`: `LocalX`, `ordX`, `localXValuation`, `hasOneDimLeaves_localXValuation`, `semigroup_localXValuation_eq_closure_one`, `isKhovanskiiBasis_singleton_X_localXValuation`, `adjoin_singleton_X_ne_top_localX`.
- `MvPolynomial`: `isKhovanskiiBasis_range_X_lexFlagValuation`, `isSubalgebraKhovanskiiBasis_range_X_top_lexFlagValuation`, `not_isKhovanskiiBasis_empty_lexFlagValuation`, `not_isKhovanskiiBasis_singleton_X_zero_lexFlagValuation`, `not_isSubalgebraKhovanskiiBasis_singleton_X_zero_top_lexFlagValuation`.

**Literature-linked results**

- *theorem, exact match* — Proves Kaveh–Manon's Khovanskii subduction generation theorem under well-founded semigroup ascent or locally finite N-gradings, finite-type transfer from finitely generated value semigroups, and the local Q[X]_{(X)} counterexample without well-foundedness. (42 declarations; Kaveh & Manon 2019; Kaveh & Khovanskii 2012)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Kaveh & Manon 2019](https://doi.org/10.1137/17m1160148), *Khovanskii Bases, Higher Rank Valuations, and Tropical Geometry*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*


### Linear Valuations, Leaf Spaces, Adapted Bases, and Algebra Valuations

`PaperLib.AlgebraicGeometry.NewtonOkounkov.LinearValuation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/LinearValuation/Basic.lean) · 110 public theorems · 24 definitions · 927 lines

Valuation-like functions (`LinearValuation`) on vector spaces over division rings and multiplicative-additive valuations (`AlgebraValuation`) on commutative algebras over fields, providing the core algebraic foundations of Newton–Okounkov theory.

**Main declarations**

- `LinearValuation`, `comap`, `restrict`, `filtration`, `strictFiltration`, `leaf`, `leafMk`, `valueSet`, `IsAdaptedBasis`, `isAdaptedBasis_iff_map_eq_inf`, `IsAdaptedBasis.exists_mem_support_map_eq`, `isAdaptedBasis_iff_exists_mem_support_map_eq`, `isAdaptedBasis_iff_filtration_eq_span`, `IsAdaptedBasis.filtrationBasis`, `IsAdaptedBasis.strictFiltrationBasis`, `exists_isAdaptedBasis_and_not`, `HasOneDimLeaves`, `adaptedBasisOfSection`, `ncard_valueSet_eq_finrank_iff_hasOneDimLeaves`.
- `AlgebraValuation`, `toAddValuation`, `ofAddValuation`, `isDomain`, `semigroup`, `restrictSubalgebra`, `valuationSubring`, `leafLinearEquivResidueField`, `hasOneDimLeaves_iff_surjective_algebraMap_residueField`.

**Literature-linked results**

- *theorem, exact match* — Proves ultrametric sum/equality laws, adapted-basis characterizations, the equality |v(E ∖ {0})| = dim_k E under one-dimensional leaves, domain integrality, and residue-field leaf criteria for algebra valuations. (110 declarations; Kaveh & Khovanskii 2012; Kaveh & Manon 2019)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Kaveh & Manon 2019](https://doi.org/10.1137/17m1160148), *Khovanskii Bases, Higher Rank Valuations, and Tropical Geometry*


### Polynomial Flag Valuations and Minimal Total-Degree Valuations

`PaperLib.AlgebraicGeometry.NewtonOkounkov.LinearValuation.FlagValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/LinearValuation/FlagValuation.lean) · 18 public theorems · 4 definitions · 319 lines

Concrete polynomial `AlgebraValuation` witnesses built on `LinearValuation.Basic`: the lowest-term lexicographic flag valuation `MvPolynomial.lexFlagValuation` (which has leaves of dimension at most one and value semigroup `ℕ^d` inside `Lex (Fin d →₀ ℤ)`) and the minimal total-degree valuation `MvPolynomial.minTotalDegValuation` (which fails `HasOneDimLeaves` in two variables with a `2`-dimensional degree-one leaf).

**Main declarations**

- `MvPolynomial.lexExponent`, `MvPolynomial.lexFlagValuation`, `MvPolynomial.mem_semigroup_lexFlagValuation_iff`, `MvPolynomial.hasOneDimLeaves_lexFlagValuation`.
- `MvPolynomial.minTotalDegValuation`, `MvPolynomial.leafOneEquivFinTwo`, `MvPolynomial.finrank_leaf_one_minTotalDegValuation_fin_two`, `MvPolynomial.not_hasOneDimLeaves_minTotalDegValuation_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves that lexFlagValuation has one-dimensional leaves and value semigroup N^d, whereas minTotalDegValuation in two variables has a 2-dimensional degree-one leaf. (18 declarations; Lazarsfeld & Mustață 2009; Kaveh & Khovanskii 2012)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lazarsfeld & Mustață 2009](https://doi.org/10.24033/asens.2109), *Convex bodies associated to linear series*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*


### Dickson Well-Foundedness, Monomial-Order Valuations, SAGBI Equivalence, and Robbiano–Sweedler

`PaperLib.AlgebraicGeometry.NewtonOkounkov.MonomialValuation.SAGBI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/MonomialValuation/SAGBI.lean) · 19 public theorems · 3 definitions · 281 lines

When the variable index type `σ` is finite and an additive equivalence `e : (σ →₀ ℕ) ≃+ S` satisfies the positive-cone condition `0 ≤ e a` for all `a`, Dickson's lemma (`MonomialOrder.wellFoundedLT_of_addEquiv`) guarantees well-founded ascent on the valuation semigroup of `MvPolynomial.oppositeDegreeValuationOfAddEquiv e k` and identifies Khovanskii bases with SAGBI bases for `MonomialOrder.ofAddEquiv e h0`. Specializing to any `m : MonomialOrder σ` defines `m.oppositeDegreeValuation k`, establishes one-dimensional leaves, well-founded ascent, and the SAGBI–Khovanskii equivalence, and transports the Robbiano–Sweedler non-finiteness theorem to Khovanskii bases.

**Main declarations**

- `MvPolynomial`: `wellFoundedGT_semigroup_oppositeDegreeValuationOfAddEquiv`, `wellFoundedGT_semigroup_restrictSubalgebra_oppositeDegreeValuationOfAddEquiv`, `isSubalgebraKhovanskiiBasis_oppositeDegreeValuationOfAddEquiv_iff_isSAGBIBasis`, `not_isSubalgebraKhovanskiiBasis_finset_robbianoSweedlerSubalgebra`, `not_isKhovanskiiBasis_of_finite_robbianoSweedlerSubalgebra`, `not_isSubalgebraKhovanskiiBasis_finset_robbianoSweedlerSubalgebra_of_nonneg`, `not_isKhovanskiiBasis_of_finite_robbianoSweedlerSubalgebra_of_nonneg`.
- `MonomialOrder`: `SignedSyn`, `coeSignedSyn`, `degreeOfAddEquiv_toSyn_eq_degree`, `oppositeDegreeValuation`, `mem_semigroup_oppositeDegreeValuation_iff`, `hasOneDimLeaves_oppositeDegreeValuation`, `hasOneDimLeaves_restrictSubalgebra_oppositeDegreeValuation`, `wellFoundedGT_semigroup_oppositeDegreeValuation`, `wellFoundedGT_semigroup_restrictSubalgebra_oppositeDegreeValuation`, `isSubalgebraKhovanskiiBasis_oppositeDegreeValuation_iff_isSAGBIBasis`, `isKhovanskiiBasis_restrictSubalgebra_oppositeDegreeValuation_iff_isSAGBIBasis`.

**Literature-linked results**

- *theorem, exact match* — Proves Dickson well-founded ascent under positive-cone monomial orders, the equivalence between subalgebra Khovanskii bases and SAGBI bases, and the Robbiano–Sweedler non-finite Khovanskii-basis theorem. (19 declarations; Robbiano & Sweedler 1990; Kaveh & Manon 2019; Sturmfels & Xu 2010)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Robbiano & Sweedler 1990](https://doi.org/10.1007/bfb0085537), *Subalgebra bases*; [Kaveh & Manon 2019](https://doi.org/10.1137/17m1160148), *Khovanskii Bases, Higher Rank Valuations, and Tropical Geometry*; [Sturmfels & Xu 2010](https://doi.org/10.4171/jems/204), *Sagbi bases of Cox–Nagata rings*


### Signed Monomial Orders and Opposite-Degree Valuations from Additive Equivalences

`PaperLib.AlgebraicGeometry.NewtonOkounkov.MonomialValuation.SignedOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/MonomialValuation/SignedOrder.lean) · 39 public theorems · 8 definitions · 678 lines

Flags: 1 formalization caveat

For any index type `σ` and any additive equivalence `e : (σ →₀ ℕ) ≃+ S` onto a linearly ordered additive commutative monoid `S` (without assuming `WellFoundedLT S` or `0 ≤ e a`), cancellativity of `σ →₀ ℕ` makes the induced order strictly translation-invariant and extends it uniquely to the Grothendieck group `e.SignedSyn ≃+ (σ →₀ ℤ)` (`AddEquiv.SignedSyn`). Because every nonzero multivariate polynomial `f : MvPolynomial σ k` has finite nonempty support, its `e`-leading exponent `MvPolynomial.degreeOfAddEquiv e f` is well-defined without well-ordering, yielding the one-dimensional-leaves valuation `MvPolynomial.oppositeDegreeValuationOfAddEquiv e k` whose Khovanskii bases are governed by leading-exponent submonoids. On infinitely many variables `σ = ℕ`, `toLexAddEquiv (ℕ →₀ ℕ)` satisfies `0 ≤ e a` yet fails well-founded ascent on the valuation semigroup.

**Main declarations**

- `AddEquiv`: `SignedSyn`, `instNontrivialSignedSyn`, `coeSignedSyn`, `exists_coeSignedSyn_sub_eq`, `signedLe`, `map_add_lt_map_add_iff_right`, `map_add_le_map_add_iff_right`, `coeSignedSyn_sub_le_coeSignedSyn_sub_iff`, `coeSignedSyn_nonneg`, `signedSyn_le_unique`.
- `MvPolynomial`: `degreeOfAddEquiv`, `degreeOfAddEquiv_mul`, `oppositeDegreeValuationOfAddEquiv`, `mem_semigroup_oppositeDegreeValuationOfAddEquiv_iff`, `hasOneDimLeaves_oppositeDegreeValuationOfAddEquiv`, `hasOneDimLeaves_restrictSubalgebra_oppositeDegreeValuationOfAddEquiv`, `isSubalgebraKhovanskiiBasis_oppositeDegreeValuationOfAddEquiv_iff`, `isKhovanskiiBasis_restrictSubalgebra_oppositeDegreeValuationOfAddEquiv_iff`, `nonneg_toLexAddEquiv`, `not_wellFoundedGT_semigroup_oppositeDegreeValuationOfAddEquiv_toLexAddEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of the translation-invariant order extension to Z^(σ), multiplicativity of leading exponents, one-dimensional leaves of opposite-degree valuations, and failure of well-founded ascent in infinitely many variables. (39 declarations; Kaveh & Manon 2019; Robbiano & Sweedler 1990)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Kaveh & Manon 2019](https://doi.org/10.1137/17m1160148), *Khovanskii Bases, Higher Rank Valuations, and Tropical Geometry*; [Robbiano & Sweedler 1990](https://doi.org/10.1007/bfb0085537), *Subalgebra bases*


### Rational-Function $t$-Adic Initial Forms, Initial Algebras, and Khovanskii Bases

`PaperLib.AlgebraicGeometry.NewtonOkounkov.RationalFunctionInitial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/RationalFunctionInitial.lean) · 112 public theorems · 12 definitions · 911 lines

Flags: 3 formalization caveats

This module develops the $t$-adic valuation, initial forms, initial algebras, moneric generating families, and rational-function Khovanskii bases for multivariate polynomials over `RatFunc 𝕂` (for an arbitrary field `𝕂`), following Sturmfels–Xu and Kaveh–Manon:

1. **Integer $t$-adic valuation and evaluation at $t = 0$ on `RatFunc 𝕂`**: `RatFunc.ordZero`, `RatFunc.ordZeroInt` (with bridge to `RatFunc.adicXAddValuation 𝕂` and uniqueness characterization), `RatFunc.evalZero` (ring hom on `{p | 0 ≤ ordZero 𝕂 p}`), and `RatFunc.leadingCoeffAtZero`.
2. **$t$-adic minimum order and initial form on `MvPolynomial σ (RatFunc 𝕂)`**: `MvPolynomial.minOrdZero`, `MvPolynomial.minOrdZeroInt`, `MvPolynomial.ratFuncInitialForm`, Gauss's lemma, multiplicativity, renaming equivariance, and unique-minimum monomial characterization (`MvPolynomial.IsNonzeroMonomial`).
3. **Initial algebras, moneric families, and rational-function Khovanskii bases**: `MvPolynomial.ratFuncInitialAlgebra`, `MvPolynomial.IsMonericOfWeight`, `MvPolynomial.IsMoneric`, `MvPolynomial.IsRatFuncKhovanskiiBasis`, and renaming equivariance.

**Main declarations**

- `RatFunc`: `ordZero`, `adicXAddValuation_eq_map_ordZero`, `adicXAddValuation_apply_eq_ordZero`, `ordZero_C_of_ne_zero`, `ordZero_zpow`, `ordZero_add_ge_min`, `ordZero_add_of_lt`, `ordZero_add_of_ne`, `ordZero_sub_of_ne`, `ordZeroInt`, `ordZero_eq_coe_ordZeroInt`, `ordZeroInt_mul`, `existsUnique_ordZero_zpow_neg_mul_eq_zero`, `ordZeroInt_unique_iff_denom_and_eval_ne_zero`, `evalZero`, `denom_eval_zero_ne_zero_of_zero_le_ordZero`, `evalZero_eq_zero_of_pos_ordZero`, `evalZero_ne_zero_of_ordZero_eq_zero`, `evalZero_add`, `evalZero_mul`, `evalZero_neg`, `evalZero_sub`, `evalZero_sum`, `leadingCoeffAtZero`, `leadingCoeffAtZero_ne_zero`, `leadingCoeffAtZero_mul`.
- `MvPolynomial`: `IsNonzeroMonomial`, `isNonzeroMonomial_iff_support_card_eq_one`, `IsNonzeroMonomial.mul`, `IsNonzeroMonomial.rename`, `IsNonzeroMonomial.smul_C`, `minOrdZero`, `minOrdZeroInt`, `minOrdZero_eq_coe_minOrdZeroInt`, `minOrdZero_le_coeff`, `exists_mem_support_ordZero_eq_minOrdZero`, `minOrdZero_add_ge_min`, `minOrdZero_mul`, `ratFuncInitialForm`, `coeff_ratFuncInitialForm`, `coeff_ratFuncInitialForm_eq_zero_iff`, `support_ratFuncInitialForm`, `ratFuncInitialForm_mul`, `ratFuncInitialForm_prod`, `ratFuncInitialForm_smul_C`, `minOrdZero_rename`, `ratFuncInitialForm_rename`, `isNonzeroMonomial_ratFuncInitialForm_iff`, `ratFuncInitialForm_eq_monomial_of_unique_min`, `ratFuncInitialAlgebra`, `ratFuncInitialAlgebra_map_rename`, `IsMonericOfWeight`, `IsMoneric`, `isMoneric_iff_exists_weight`, `IsMoneric.rename`, `IsMoneric.of_unique_min`, `IsMonericOfWeight.unique_weight`, `IsRatFuncKhovanskiiBasis`, `IsRatFuncKhovanskiiBasis.rename`.

**Literature-linked results**

- *theorem, exact match* — Proves Gauss's lemma and multiplicativity for t-adic initial forms, monomial initial-form characterizations of moneric families, renaming equivariance, and rational-function Khovanskii basis properties. (116 declarations; Sturmfels & Xu 2010; Kaveh & Manon 2019)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Sturmfels & Xu 2010](https://doi.org/10.4171/jems/204), *Sagbi bases of Cox–Nagata rings*; [Kaveh & Manon 2019](https://doi.org/10.1137/17m1160148), *Khovanskii Bases, Higher Rank Valuations, and Tropical Geometry*


### Graded Semigroups, Okounkov Cones, and Newton–Okounkov Bodies

`PaperLib.AlgebraicGeometry.NewtonOkounkov.SemigroupBody.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/SemigroupBody/Basic.lean) · 69 public theorems · 10 definitions · 708 lines

Given an additive commutative monoid `M`, a real vector space `E`, a graded additive submonoid `S : AddSubmonoid (M × ℕ)`, and an additive homomorphism `ι : M →+ E`, this module constructs `S.gradedLevel m`, `S.veronese p`, `S.scaledLevel ι m = (m : ℝ)⁻¹ • (ι '' S_m)`, `S.rescaledPoints ι`, `S.okounkovCone ι`, `S.newtonOkounkovCore ι`, and `S.newtonOkounkovBody ι = closure (S.newtonOkounkovCore ι)`, and establishes directed convex-hull unions, Minkowski superadditivity, Veronese homogeneity, rational density, height-one and height-zero closed-cone slices, and `ConvexBody E` bundling.

**Main declarations**

- `AddSubmonoid.gradedLevel`, `AddSubmonoid.HasZeroDegreeBase`, `AddSubmonoid.veronese`, `AddSubmonoid.okounkovEmbed`, `AddSubmonoid.scaledLevel`, `AddSubmonoid.rescaledPoints`, `AddSubmonoid.okounkovCone`, `AddSubmonoid.newtonOkounkovCore`, `AddSubmonoid.newtonOkounkovBody`: graded levels, zero-degree base, Veronese submonoids, positive-degree rescaled points, Okounkov cone, algebraic core, and closed body.
- `AddSubmonoid.scaledLevel_subset_mul`, `AddSubmonoid.newtonOkounkovCore_eq_iUnion_convexHull`, `AddSubmonoid.weighted_add_convexHull_scaledLevel_subset`, `AddSubmonoid.newtonOkounkovCore_add_subset`, `AddSubmonoid.newtonOkounkovBody_add_subset`, `AddSubmonoid.newtonOkounkovCore_veronese`, `AddSubmonoid.newtonOkounkovBody_veronese`, `AddSubmonoid.rat_combo_mem_rescaledPoints`, `AddSubmonoid.newtonOkounkovBody_eq_closure_rescaledPoints`, `AddSubmonoid.newtonOkounkovBody_eq_slice_closure_okounkovCone`, `AddSubmonoid.isExtreme_slice_closure_okounkovCone`, `AddSubmonoid.zero_slice_closure_okounkovCone_eq_singleton`, `AddSubmonoid.toConvexBody`: directed unions, superadditivity, Veronese homogeneity, rational density, height-one and height-zero closed-cone slices, and `ConvexBody E` bundling.

**Literature-linked results**

- *theorem, exact match* — Proves Minkowski superadditivity, Veronese homogeneity, rational-point density, and height-one closed-cone slice characterizations of Newton–Okounkov bodies. (69 declarations; Kaveh & Khovanskii 2012; Lazarsfeld & Mustață 2009; Okounkov 1996)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Lazarsfeld & Mustață 2009](https://doi.org/10.24033/asens.2109), *Convex bodies associated to linear series*; [Okounkov 1996](https://doi.org/10.1007/s002220050081), *Brunn-Minkowski inequality for multiplicities*


### Polyhedral Slice Reduction and Canonical Newton–Okounkov Semigroup Examples

`PaperLib.AlgebraicGeometry.NewtonOkounkov.SemigroupBody.Polyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/SemigroupBody/Polyhedral.lean) · 20 public theorems · 4 definitions · 438 lines

Finitely generated graded semigroups with trivial zero-degree base produce polyhedral Newton–Okounkov bodies via height-one cone slices. Alongside the polyhedral reduction, this module provides coordinate cast homomorphisms and two canonical witnesses: the finitely generated standard simplex semigroup (`AddSubmonoid.stdSimplexSemigroup`) whose body is the scaled coordinate simplex, and the round quarter-disk semigroup (`AddSubmonoid.quarterDiskSemigroup`) whose body has infinitely many extreme points and is therefore neither polyhedral nor finitely generated.

**Main declarations**

- `AddSubmonoid.slice_okounkovCone_eq_convexHull_of_closure_finset`, `AddSubmonoid.exists_finset_newtonOkounkovBody_eq_convexHull_of_fg`: height-one cone slice and polyhedral Newton–Okounkov body characterization for finitely generated graded semigroups under `AddSubmonoid.HasZeroDegreeBase`.
- `natPiCastAddHom`, `intPiCastAddHom`: coordinatewise additive casts `(Fin r → ℕ) →+ (Fin r → ℝ)` and `(Fin r → ℤ) →+ (Fin r → ℝ)`.
- `AddSubmonoid.stdSimplexSemigroup`, `AddSubmonoid.hasZeroDegreeBase_stdSimplexSemigroup`, `AddSubmonoid.newtonOkounkovBody_stdSimplexSemigroup`, `AddSubmonoid.newtonOkounkovBody_stdSimplexSemigroup_eq_convexHull`: standard degree-`d` exponent semigroup, half-space simplex identification, and finite-vertex convex-hull presentation.
- `AddSubmonoid.quarterDiskSemigroup`, `AddSubmonoid.hasZeroDegreeBase_quarterDiskSemigroup`, `AddSubmonoid.not_hasZeroDegreeBase_top_finTwoInt`, `AddSubmonoid.newtonOkounkovBody_quarterDiskSemigroup`, `AddSubmonoid.arc_mem_extremePoints_newtonOkounkovBody_quarterDiskSemigroup`, `AddSubmonoid.infinite_extremePoints_newtonOkounkovBody_quarterDiskSemigroup`, `AddSubmonoid.ne_convexHull_finset_newtonOkounkovBody_quarterDiskSemigroup`, `AddSubmonoid.not_fg_quarterDiskSemigroup`: quarter-disk semigroup, trivial zero-degree base vs. `⊤` counterexample, round body identification, infinitely many boundary extreme points, non-polyhedrality, and non-finite generation.

**Literature-linked results**

- *theorem, exact match* — Proves that finitely generated graded semigroups with trivial zero-degree base have polyhedral Newton–Okounkov bodies, identifies the standard coordinate simplex body, and proves non-polyhedrality and non-finite generation of the quarter-disk semigroup. (20 declarations; Kaveh & Khovanskii 2012; Lazarsfeld & Mustață 2009)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Lazarsfeld & Mustață 2009](https://doi.org/10.24033/asens.2109), *Convex bodies associated to linear series*; [Kaveh 2015](https://doi.org/10.1215/00127094-3146389), *Crystal bases and Newton–Okounkov bodies*


### Graded Linear Series, Valuation Semigroups, and Hilbert Realization

`PaperLib.AlgebraicGeometry.NewtonOkounkov.VolumeAsymptotics.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/VolumeAsymptotics/Series.lean) · 38 public theorems · 7 definitions · 342 lines

Given a graded linear series `W : ℕ → Submodule k A` in a commutative `k`-algebra `A` with a `k`-algebra valuation `v : AlgebraValuation k A Γ`, this module defines `IsGradedLinearSeries`, coordinate transport equivalences (`lexPiToPiIntAddEquiv`, `lexFinsuppToPiIntAddEquiv`, `lexPiCastAddHom`), and the graded valuation semigroup `v.seriesSemigroup W`, Okounkov cone `v.seriesOkounkovCone W ι`, and Newton–Okounkov body `v.seriesNewtonOkounkovBody W ι`, together with the exact Hilbert realization `|(v.seriesSemigroup W)_m| = finrank k (W m)` under one-dimensional leaves.

**Main declarations**

- `IsGradedLinearSeries`, `isGradedLinearSeries_def`, `isGradedLinearSeries_iff`, `IsGradedLinearSeries.algebraMap_mem_zero`, `IsGradedLinearSeries.mul_le`, `IsGradedLinearSeries.pow_mem`, `IsGradedLinearSeries.comp_mul_left`, `IsGradedLinearSeries.inf`, `IsGradedLinearSeries.comap`, `IsGradedLinearSeries.prod_mem`, `instIsGradedLinearSeriesConstTop`, `Submodule.instIsGradedLinearSeriesPow`, `not_isGradedLinearSeries_const_bot`, `MvPolynomial.instIsGradedLinearSeriesRestrictTotalDegreeMul`, `MvPolynomial.instIsGradedLinearSeriesRestrictTotalDegree`, `MvPolynomial.exists_nontrivial_isGradedLinearSeries`, `Polynomial.not_isGradedLinearSeries_degreeLE_succ`.
- `lexPiToPiIntAddEquiv`, `lexFinsuppToPiIntAddEquiv`, `lexPiCastAddHom`, `AddSubmonoid.gradedLevel_map_prodMap`, `AddSubmonoid.scaledLevel_map_prodMap`, `AddSubmonoid.rescaledPoints_map_prodMap`, `AddSubmonoid.okounkovCone_map_prodMap`, `AddSubmonoid.newtonOkounkovBody_map_prodMap`.
- `AlgebraValuation.seriesSemigroup`, `AlgebraValuation.gradedLevel_seriesSemigroup`, `AlgebraValuation.hasZeroDegreeBase_seriesSemigroup_of_le_one`, `AlgebraValuation.seriesOkounkovCone`, `AlgebraValuation.mem_seriesOkounkovCone_iff`, `AlgebraValuation.seriesNewtonOkounkovBody`, `AlgebraValuation.mem_seriesNewtonOkounkovBody_iff`, `AlgebraValuation.finite_gradedLevel_seriesSemigroup`, `AlgebraValuation.ncard_gradedLevel_seriesSemigroup_le_finrank`, `AlgebraValuation.ncard_gradedLevel_seriesSemigroup_eq_finrank`, `AlgebraValuation.finite_and_ncard_gradedLevel_seriesSemigroup_eq_finrank`, `AlgebraValuation.seriesSemigroup_mono`.

**Literature-linked results**

- *theorem, exact match* — Proves closure properties of graded linear series, equivariance of Okounkov cones and bodies under additive maps, and the exact Hilbert level-cardinality formula |(v.seriesSemigroup W)_m| = finrank k (W m) under one-dimensional leaves. (38 declarations; Kaveh & Khovanskii 2012; Lazarsfeld & Mustață 2009)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Lazarsfeld & Mustață 2009](https://doi.org/10.24033/asens.2109), *Convex bodies associated to linear series*


### Asymptotic Volumes and Brunn–Minkowski Concavity for Newton–Okounkov Bodies

`PaperLib.AlgebraicGeometry.NewtonOkounkov.VolumeAsymptotics.Volume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NewtonOkounkov/VolumeAsymptotics/Volume.lean) · 32 public theorems · 5 definitions · 795 lines

Building on `VolumeAsymptotics.Series`, this module proves the Khovanskii–Lazarsfeld–Mustaţă asymptotic volume theorem (in both graded-semigroup and graded-linear-series forms), verifies the Euclidean volume `(d!)⁻¹` of the standard coordinate simplex via the lexicographic flag valuation on `MvPolynomial (Fin d) k`, and establishes Brunn–Minkowski `1 / d`-concavity and log-concavity for pointed-cone fiber slices and Newton–Okounkov bodies.

**Main declarations**

- `AddSubmonoid.finite_gradedLevel_of_isBounded`, `AddSubmonoid.isBoundedUnder_ncard_gradedLevel_div_pow`, `AddSubmonoid.isCoboundedUnder_ncard_gradedLevel_div_pow`, `AddSubmonoid.limsup_ncard_gradedLevel_div_pow_le_volume_real`, `AddSubmonoid.limsup_ennreal_ncard_gradedLevel_div_pow_le_volume`, `AddSubmonoid.tendsto_ncard_gradedLevel_div_pow_volume_real`.
- `AlgebraValuation.tendsto_finrank_div_pow_div_factorial_of_addEquiv`, `AlgebraValuation.tendsto_finrank_div_pow_div_factorial`.
- `MvPolynomial.seriesNewtonOkounkovBody_restrictTotalDegree_lexFlagValuation`, `MvPolynomial.tendsto_finrank_restrictTotalDegree_div_pow_div_factorial`, `MvPolynomial.volume_real_stdSimplex_eq_inv_factorial`, `MvPolynomial.volume_stdSimplex_eq_one_div_factorial`.
- `PointedCone.fiberSlice`, `PointedCone.fiberSlice_def`, `PointedCone.mem_fiberSlice_iff`, `PointedCone.zero_mem_fiberSlice_zero`, `PointedCone.smul_fiberSlice_subset`, `PointedCone.fiberSlice_add_subset`, `PointedCone.smul_fiberSlice_add_smul_fiberSlice_subset`, `PointedCone.convex_fiberSlice`, `PointedCone.fiberSlice_mono`, `PointedCone.nullMeasurableSet_fiberSlice`, `PointedCone.mul_volume_rpow_fiberSlice_add_le`, `PointedCone.volume_rpow_fiberSlice_add_le`, `PointedCone.mul_volume_real_rpow_fiberSlice_add_le`, `PointedCone.volume_rpow_mul_volume_rpow_fiberSlice_le`, `PointedCone.volume_real_rpow_mul_volume_real_rpow_fiberSlice_le`.
- `AddSubmonoid.newtonOkounkovBody_eq_fiberSlice_closure_okounkovCone`, `AddSubmonoid.volume_rpow_newtonOkounkovBody_add_le`, `AddSubmonoid.volume_real_rpow_newtonOkounkovBody_add_le`, `AddSubmonoid.volume_real_rpow_newtonOkounkovBody_add_le_of_isBounded`, `AlgebraValuation.gradedLevel_seriesSemigroup_add_subset_of_mul_le`, `AlgebraValuation.volume_real_rpow_seriesNewtonOkounkovBody_add_le`.

**Literature-linked results**

- *theorem, exact match* — Proves the Khovanskii–Lazarsfeld–Mustaţă asymptotic volume theorem relating graded-series growth to Euclidean volume of the Newton–Okounkov body, the simplex volume 1/d!, and Brunn–Minkowski 1/d-concavity. (32 declarations; Kaveh & Khovanskii 2012; Lazarsfeld & Mustață 2009; Okounkov 1996)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Lazarsfeld & Mustață 2009](https://doi.org/10.24033/asens.2109), *Convex bodies associated to linear series*; [Okounkov 1996](https://doi.org/10.1007/s002220050081), *Brunn-Minkowski inequality for multiplicities*


