# Chow

Area `PaperLib.AlgebraicGeometry.Chow` of DeepMind's PaperLib: 4 modules, 143 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChowGroup/Cellular` | 29 | Chow Groups of Affine Spaces and Cellular Schemes (Fulton Example 1.9.1) |
| `HigherChow/Basic` | 60 | Higher Chow Groups, Higher Chow–Künneth Quotients, Affine Bundles, and Finite Quotients |
| `HigherChow/ChowKunneth` | 26 | Chow–Künneth Propagation: Products, Proper Descent, Excision, Stratifications, and Quotients |
| `HigherChow/Excision` | 28 | Higher Chow Localization Sequences, Connecting Homomorphisms, and Scheme Excision |

### Chow Groups of Affine Spaces and Cellular Schemes (Fulton Example 1.9.1)

`PaperLib.AlgebraicGeometry.Chow.ChowGroup.Cellular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Chow/ChowGroup/Cellular.lean) · 29 public theorems · 9 definitions · 1,206 lines

Following Fulton (*Intersection Theory*, Example 1.9.1 and Theorem 3.3), this module computes the integral and rational Chow groups of affine spaces over an arbitrary field `κ`, constructs the coordinate hyperplane closed immersions and standard affine charts of `ℙⁿ_R`, and establishes finite generation by closed-subscheme fundamental classes for cellular schemes under standard Lean axioms:

1. **Chow groups of affine spaces**: homotopy invariance over `Spec κ` yields `CH_r(𝔸(I; Spec κ)) ≃ₗ[ℤ] ℤ` (sending `1` to `[𝔸(I; Spec κ)]`), `CH_r(𝔸(I; Spec κ))_ℚ ≃ₗ[ℚ] ℚ`, and vanishing `CH_m(𝔸(I; Spec κ)) = 0` for all `m ≠ r`, together with `Spec κ[X₀, …, X_{r-1}]` variants.
2. **Coordinate hyperplanes and standard affine cells in `ℙⁿ_R`**: transports `coordHyperplaneι` to `projectiveHyperplaneι R n i : projectiveSpace R n ⟶ projectiveSpace R (n + 1)` over `Spec R`, identifies its image with `(D₊(Zᵢ))ᶜ`, proves `D₊(Zⱼ) ≅ 𝔸ᵐ_R` over `Spec R`, and computes `ι_{n,i}^* [𝒪_{ℙ^{n+1}_R}(1)] = [𝒪_{ℙⁿ_R}(1)]` in `Pic(ℙⁿ_R)`.
3. **Cellular decompositions and Chow generation**: defines `IsCellularOver κ X`, proves invariance under `κ`-isomorphisms and binary coproducts, proves cellularity of affine spaces, projective spaces, and coordinate projective spaces, and proves that `CH_k(X)` is generated over `ℤ` by finitely many fundamental classes `[W_a]_X` of integral closed subschemes of dimension `k` (and is hence a finitely generated `ℤ`-module, with finite-dimensional `ℚ`-rationalization).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Chow.chowGroupAffineSpaceTopEquivInt`, `PaperLib.AlgebraicGeometry.Chow.rationalChowGroupAffineSpaceTopEquivRat`, `PaperLib.AlgebraicGeometry.Chow.chowGroupAffineSpaceFinTopEquivInt`, `PaperLib.AlgebraicGeometry.Chow.rationalChowGroupAffineSpaceFinTopEquivRat`, `PaperLib.AlgebraicGeometry.Chow.chowGroupMvPolynomialTopEquivInt`.
- `PaperLib.AlgebraicGeometry.projectiveHyperplaneι`, `PaperLib.AlgebraicGeometry.projectiveSpaceBasicOpenIsoAffineSpace`.
- `PaperLib.AlgebraicGeometry.Chow.IsCellularOver`.

**Main results**

- `PaperLib.AlgebraicGeometry.Chow.chowGroupAffineSpaceTopEquivInt_symm_one`, `PaperLib.AlgebraicGeometry.Chow.subsingleton_chowGroup_affineSpace_of_ne`, `PaperLib.AlgebraicGeometry.Chow.subsingleton_rationalChowGroup_affineSpace_of_ne`, `PaperLib.AlgebraicGeometry.Chow.subsingleton_chowGroup_mvPolynomial_of_ne`.
- `PaperLib.AlgebraicGeometry.range_projectiveHyperplaneι_eq_compl_basicOpen`, `PaperLib.AlgebraicGeometry.isCompl_range_projectiveHyperplaneι_chartι`, `PaperLib.AlgebraicGeometry.projectiveHyperplaneι_pullback_twistingOne`.
- `PaperLib.AlgebraicGeometry.Chow`: `IsCellularOver.of_iso`, `IsCellularOver.coprod`, `IsCellularOver.affineSpace`, `IsCellularOver.projectiveSpace`, `IsCellularOver.coordProjectiveSpace`, `range_pushforwardLinear_eq_top_of_isCompl_affineSpace_ne`, `exists_closedSubschemeClass_span_eq_top_of_isCompl_affineSpace`, `finite_chowGroup_of_isCellularOver`, `finite_rationalChowGroup_of_isCellularOver`, `exists_finset_closedSubschemeClass_span_eq_top_of_isCellularOver`.

**Literature-linked results**

- *theorem, close match* — Vanishing of non-top Chow groups of affine space, cellularity of projective spaces, and finite spanning of Chow groups of cellular schemes. (8 declarations; Fulton 1998; Bialynicki-Birula 1973; Rost 1996)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bialynicki-Birula 1973](https://doi.org/10.2307/1970915), *Some Theorems on Actions of Algebraic Groups*; [Rost 1996](https://doi.org/10.4171/dm/16), *Chow groups with coefficients*


### Higher Chow Groups, Higher Chow–Künneth Quotients, Affine Bundles, and Finite Quotients

`PaperLib.AlgebraicGeometry.Chow.HigherChow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Chow/HigherChow/Basic.lean) · 60 public theorems · 27 definitions · 1,030 lines

Foundational $\mathbb{Q}$-linear algebra for degree-one higher Chow groups, higher Chow–Künneth decompositions, projective and affine bundle excision, and finite-group invariant averaging over fields of characteristic zero.

**Main definitions**

- `PaperLib.Submodule.fixedPoints`: the $k$-submodule $M^G \subseteq M$ of $G$-invariant elements.
- `PaperLib.AlgebraicGeometry.HigherChow.higherKunnethRel` and `PaperLib.AlgebraicGeometry.HigherChow.higherKunnethLHS`: quotient of $(C_{X,1} \otimes_{\mathbb{Q}} C_{Y,0}) \oplus (C_{X,0} \otimes_{\mathbb{Q}} C_{Y,1})$ by base-action balancing relations $(\alpha \cdot \beta_X) \otimes \beta_Y - \beta_X \otimes (\alpha \cdot \beta_Y)$, with universal `lift` and functorial `map`.
- `PaperLib.AlgebraicGeometry.HigherChow.baseActionMap` and `PaperLib.AlgebraicGeometry.HigherChow.IndecomposableHigherChow`: cokernel $C_1 / (K_1 \cdot C_0)$.
- `PaperLib.AlgebraicGeometry.HigherChow.HasCKgP`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKP`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgPUpTo`, `PaperLib.AlgebraicGeometry.HigherChow.HasHigherCKgP`, and `PaperLib.AlgebraicGeometry.HigherChow.HasHigherCKP`: pure-`Prop` Chow–Künneth properties.
- `PaperLib.AlgebraicGeometry.HigherChow.higherKunnethLHSEquivRight` and `PaperLib.AlgebraicGeometry.HigherChow.HasHigherCKP.equivRight`: specialization $C_{X,0} \otimes_{\mathbb{Q}} C_{Y,1} \simeq_{\mathbb{Q}} C_{XY,1}$.
- `PaperLib.AlgebraicGeometry.HigherChow.affineBundleHigherChowEquiv` and `PaperLib.AlgebraicGeometry.HigherChow.affineBundleHigherChowEquivOfBasis`: affine bundle invariance from localization exactness and projective-bundle basis splitting.
- `PaperLib.AlgebraicGeometry.HigherChow.finiteQuotientAvgMap`, `PaperLib.AlgebraicGeometry.HigherChow.finiteQuotientPullbackEquiv`, `PaperLib.AlgebraicGeometry.HigherChow.tensorProductFixedPointsEquiv`, and `PaperLib.AlgebraicGeometry.HigherChow.tensorProductFixedPointsEquivLeft`: $G$-invariants over $\mathrm{char}(k)=0$ and tensor commutation.

**Main results**

- `PaperLib.Submodule.mem_fixedPoints`, `PaperLib.Submodule.fixedPoints_eq_top_of_trivial`.
- `PaperLib.AlgebraicGeometry.HigherChow.subsingleton_indecomposableHigherChow_iff`.
- `PaperLib.AlgebraicGeometry.HigherChow.injective_of_projectiveBundle_pushforward`, `PaperLib.AlgebraicGeometry.HigherChow.injective_of_projectiveBundle_pushforward_single`.
- `PaperLib.AlgebraicGeometry.HigherChow.finiteQuotientAvgMap_subtype`, `PaperLib.AlgebraicGeometry.HigherChow.finiteQuotient_pushforward_surjective`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Bloch 1986](https://doi.org/10.1016/0001-8708(86)90081-2), *Algebraic cycles and higher K-theory*; [Murre 1993](https://doi.org/10.1016/0019-3577(93)90038-z), *On a conjectural filtration on the Chow groups of an algebraic variety*; [Vial 2014](https://doi.org/10.1090/s1056-3911-2014-00616-0), *Chow–Künneth decomposition for 3- and 4-folds fibred by varieties with trivial Chow group of zero-cycles*; [Fu, Laterveer & Vial 2021](https://doi.org/10.1007/s10231-021-01070-0), *Multiplicative Chow–Künneth decompositions and varieties of cohomological K3 type*


### Chow–Künneth Propagation: Products, Proper Descent, Excision, Stratifications, and Quotients

`PaperLib.AlgebraicGeometry.Chow.HigherChow.ChowKunneth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Chow/HigherChow/ChowKunneth.lean) · 26 public theorems · 2 definitions · 877 lines

Reusable $\mathbb{Q}$-linear propagation theorems for the Chow–Künneth generating property (`HasCKgP`, `HasCKgPUpTo`), the Chow–Künneth property (`HasCKP`), and the higher Chow–Künneth generating property (`HasHigherCKgP`):

1. **Product stability**: `HasCKgP.prod_tensor`, `HasCKgP.prod`, and `HasCKgPUpTo.prod`.
2. **Proper surjective descent**: `HasCKgP.of_proper_surj`, `HasCKgPUpTo.of_proper_surj`, `HasCKgPUpTo.of_proper_surj_add`.
3. **Excision descent (four-lemma)**: `HasCKgP.of_excision`, `HasCKgPUpTo.of_excision`.
4. **Stratified `HasCKP` propagation (five-lemma)**: `HasCKP.of_stratified_step_of_bdry_act`, `HasCKP.of_stratified_step`, and `HasCKP.of_filtration`.
5. **Finite-group invariant and quotient descent**: `HasCKP.fixedPoints`, `HasCKP.quotient`, `HasHigherCKgP.fixedPoints`, `HasHigherCKgP.quotient`.
6. **Pullback kernel non-increasing lemma**: `pullback_kernel_nonincreasing`, `ker_le_ker_of_pullback_kernel_nonincreasing`, `injective_of_pullback_kernel_nonincreasing`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.HigherChow.baseActionFixedPoints`: restriction of a $G$-equivariant base action to $G$-invariant submodules.
- `PaperLib.AlgebraicGeometry.HigherChow.higherKunnethLHSAvgMap`: averaging projection on `higherKunnethLHS` onto $G$-invariants.

**Main results**

- `PaperLib.AlgebraicGeometry.HigherChow.HasCKgP.prod_tensor`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgP.prod`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgPUpTo.prod`: product stability of `CKgP`.
- `PaperLib.AlgebraicGeometry.HigherChow.HasCKgP.of_proper_surj`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgPUpTo.of_proper_surj`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgPUpTo.of_proper_surj_add`: proper surjective descent of `CKgP`.
- `PaperLib.AlgebraicGeometry.HigherChow.HasCKgP.of_excision`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKgPUpTo.of_excision`: excision four-lemma descent.
- `PaperLib.AlgebraicGeometry.HigherChow.HasCKP.of_stratified_step`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKP.of_filtration`: modified five-lemma propagation of `CKP` across stratifications.
- `PaperLib.AlgebraicGeometry.HigherChow.HasCKP.fixedPoints`, `PaperLib.AlgebraicGeometry.HigherChow.HasCKP.quotient`, `PaperLib.AlgebraicGeometry.HigherChow.HasHigherCKgP.fixedPoints`, `PaperLib.AlgebraicGeometry.HigherChow.HasHigherCKgP.quotient`: finite-group invariant and quotient descent.
- `PaperLib.AlgebraicGeometry.HigherChow.pullback_kernel_nonincreasing`, `PaperLib.AlgebraicGeometry.HigherChow.ker_le_ker_of_pullback_kernel_nonincreasing`, `PaperLib.AlgebraicGeometry.HigherChow.injective_of_pullback_kernel_nonincreasing`: pullback kernel non-increasing lemma.

**Sources**: [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Murre 1993](https://doi.org/10.1016/0019-3577(93)90038-z), *On a conjectural filtration on the Chow groups of an algebraic variety*; [Vial 2014](https://doi.org/10.1090/s1056-3911-2014-00616-0), *Chow–Künneth decomposition for 3- and 4-folds fibred by varieties with trivial Chow group of zero-cycles*; [Iyer 2008](https://doi.org/10.1090/s0002-9947-08-04582-0), *Murre’s conjectures and explicit Chow–Künneth projectors for varieties with a nef tangent bundle*; [Iyer 2011](https://doi.org/10.1307/mmj/1301586305), *Absolute Chow-Künneth decomposition for rational homogeneous bundles and for log homogeneous varieties*; [Fu, Laterveer & Vial 2021](https://doi.org/10.1007/s10231-021-01070-0), *Multiplicative Chow–Künneth decompositions and varieties of cohomological K3 type*


### Higher Chow Localization Sequences, Connecting Homomorphisms, and Scheme Excision

`PaperLib.AlgebraicGeometry.Chow.HigherChow.Excision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Chow/HigherChow/Excision.lean) · 28 public theorems · 5 definitions · 605 lines

This module develops exactness, tensor product compatibility, base-action vanishing, restriction naturality, and the rationalized scheme-level Chow localization sequence:

1. **Exact localization predicate (`IsExactLocalization`)**: bundles `Function.Surjective j^*`, `Function.Exact i_* j^*`, and `Function.Exact ∂ i_*` for a localization sequence $C_{U,1} \xrightarrow{\partial} C_{Z,0} \xrightarrow{i_*} C_{X,0} \xrightarrow{j^*} C_{U,0} \to 0$, together with preservation under tensoring (`rTensor`, `lTensor`).
2. **Connecting homomorphism tensor and product compatibility**:
- `connectingHom_tensor_wellDefined`: well-definedness of $z_1 \otimes \beta \mapsto i_{12,*}(\partial_1 \alpha \otimes \beta)$ on `C0_U2` when $i_{1,*}(\partial_1 \alpha) = 0$.
- `connectingHom_product_compat`: compatibility of the product connecting homomorphism with $(\partial_1 \otimes \mathrm{id}) \oplus (\mathrm{id} \otimes \partial_2)$.
3. **Base-action vanishing & indecomposable descent**:
- `connectingHom_eq_zero_of_subsingleton`, `connectingHom_baseAction_eq_zero`, `connectingHomLiftIndecomposable`: $\partial$ vanishes on base scalar products and factors through `IndecomposableHigherChow`.
4. **Restriction naturality**:
- `connectingHom_restriction_comm`: kernel and image consequences of $\partial \circ i^* = j'_* \circ \partial'$.
5. **Rationalized scheme-level Chow localization**:
- `rationalChowGroup`, `rationalPushforward`, `rationalOpenPullback`, `rationalOpenPullback_surjective`, `exact_rationalPushforward_rationalOpenPullback` lifted directly from `TauCeti.AlgebraicGeometry.Chow.ChowGroup`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.HigherChow.IsExactLocalization`: exactness predicate for a four-term rational Chow localization sequence.
- `PaperLib.AlgebraicGeometry.HigherChow.connectingHomLiftIndecomposable`: induced connecting homomorphism out of the indecomposable quotient.
- `PaperLib.AlgebraicGeometry.HigherChow.rationalChowGroup`, `PaperLib.AlgebraicGeometry.HigherChow.rationalPushforward`, `PaperLib.AlgebraicGeometry.HigherChow.rationalOpenPullback`: rationalized scheme-level Chow groups and localization maps.

**Main results**

- `PaperLib.AlgebraicGeometry.HigherChow.IsExactLocalization.rTensor`, `PaperLib.AlgebraicGeometry.HigherChow.IsExactLocalization.lTensor`: flatness preservation of exact localization sequences under tensoring over $\mathbb{Q}$.
- `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_tensor_wellDefined`, `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_product_compat`, `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_product_compat_lhs`: tensor and product compatibility of connecting homomorphisms.
- `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_eq_zero_of_subsingleton`, `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_baseAction_eq_zero`, `PaperLib.AlgebraicGeometry.HigherChow.connectingHom_restriction_comm`: base-action vanishing and restriction naturality.
- `PaperLib.AlgebraicGeometry.HigherChow.rationalOpenPullback_surjective`, `PaperLib.AlgebraicGeometry.HigherChow.exact_rationalPushforward_rationalOpenPullback`: surjectivity and exactness of the rationalized scheme-level Chow localization sequence.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Bloch 1986](https://doi.org/10.1016/0001-8708(86)90081-2), *Algebraic cycles and higher K-theory*; [Vial 2014](https://doi.org/10.1090/s1056-3911-2014-00616-0), *Chow–Künneth decomposition for 3- and 4-folds fibred by varieties with trivial Chow group of zero-cycles*


