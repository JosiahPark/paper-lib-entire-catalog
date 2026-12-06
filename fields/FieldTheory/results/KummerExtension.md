# Kummer Extension

Area `PaperLib.FieldTheory.KummerExtension` of DeepMind's PaperLib: 15 modules, 334 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Capelli` | 20 | Capelli's Divisor Criterion, Cyclic Extensions of Exponent Dividing `n`, and Quadratic Bridge |
| `Correspondence` | 22 | The Galois--Kummer Correspondence, Intersection Law, and Abelian Exponent-`n` Classification |
| `KummerPairingDuality/KummerPontryaginPairing` | 28 | Abelian Exponent-`n` Kummer Theory, Tower Functoriality, and Annihilator Orthogonality |
| `MaximalAbelian` | 8 | Maximal Abelian Extensions of Given Exponent via Kummer Theory |
| `MultiQuadraticKummerInterop/MultiQuadraticGalois` | 28 | Multi-Quadratic Kummer Duality and Biquadratic Subfield Enumeration |
| `Pairing` | 36 | The Base-Valued Kummer Pairing and Pontryagin Character Duality |
| `PontryaginPairing/KummerGaloisBijection` | 47 | Abelian Kummer Theory, Pontryagin Duality, and Galois Correspondence |
| `RadicalExtension/AbelianRadical` | 1 | Characterization of Abelian Radical Extensions |
| `RadicalExtension/Basic` | 46 | Radical Extensions, Coherent Roots of Unity, and Exact Index Identities |
| `RadicalExtension/CyclicCriterion` | 15 | Cyclic Quotients and Capelli Irreducibility for Radical Extensions |
| `RadicalExtension/Kneser` | 3 | Kneser's Theorem on Degrees of Radical Extensions |
| `RadicalExtension/KummerDecomp` | 9 | Kummer Theory and Prime-Power Decomposition for Radical Extensions |
| `RadicalExtension/TwoPowerKernel` | 20 | Two-Power Real Traces and the Power-Class Kernel of `K(ζ₄) / K` |
| `RadicalExtension/TwoPowerOrder` | 4 | Order Criterion for the Schinzel Kernel Generator and Totally Real Intersections |
| `Subgroup` | 47 | Kummer Radicand Subgroups, Galois Adjunction, and Maximal Kummer Extensions |

### Capelli's Divisor Criterion, Cyclic Extensions of Exponent Dividing `n`, and Quadratic Bridge

`PaperLib.FieldTheory.KummerExtension.Capelli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/Capelli.lean) · 20 public theorems · 0 definitions · 560 lines

Building on `TauCeti.FieldTheory.Kummer.Capelli`, `TauCeti.FieldTheory.Kummer.Cyclic`, `TauCeti.FieldTheory.Kummer.Degree`, and `TauCeti.FieldTheory.IntermediateField.Quadratic`, this module establishes:

1. **Divisor-level and characteristic-specialized forms of Capelli's binomial irreducibility theorem**: equivalence between prime-divisor and arbitrary nontrivial-divisor formulations for `X ^ n - C a`, the two-power binomial irreducibility equivalence for `X ^ (2 ^ k) - C a`, characteristic-`2` simplifications where the `-4 * b ^ 4` obstruction vanishes automatically, and concrete rational separation witnesses (`X ^ 4 - C (-4)` vs `X ^ 4 - C 2` over `ℚ`).
2. **Characterization of cyclic Galois extensions of degree dividing `n`**: when `K` contains a primitive `n`-th root of unity (or `[HasEnoughRootsOfUnity K n]`), a field extension `L / K` is finite-dimensional, Galois, and cyclic of degree dividing `n` if and only if `L = K⟮α⟯` for an `n`-th root `α` of an element of `K` (or a unit `a : Kˣ`), if and only if `L` is a splitting field of `X ^ n - C (a : K)` for some unit `a : Kˣ`.
3. **Degree-`2` Kummer--quadratic extension bridge**: away from characteristic `2` (`[NeZero (2 : K)]`), integral domains automatically satisfy `HasEnoughRootsOfUnity R 2`, and `Algebra.IsQuadraticExtension K L` is equivalent to `L / K` being finite Galois of automorphism group order `2`, to simple generation by a square root of a nonsquare unit in `Kˣ`, and to the degree-`2` Kummer radicand presentation `kummerField L 2 Rad₂(L/K) = ⊤` with relative index `2`, together with unique Galois conjugation negating every square-root generator.

**Main declarations**

- `PaperLib.Polynomial.irreducible_X_pow_sub_C_iff_forall_dvd`, `PaperLib.Polynomial.irreducible_X_pow_two_pow_sub_C_iff`, `PaperLib.Polynomial.irreducible_X_pow_sub_C_iff_forall_prime_of_charP_two`, `PaperLib.Polynomial.irreducible_X_pow_sub_C_iff_forall_dvd_of_charP_two`: Capelli's binomial irreducibility equivalences in divisor, two-power, and characteristic-`2` forms.
- `PaperLib.Polynomial.forall_dvd_pow_ne_and_not_irreducible_X_pow_four_sub_C_neg_four_rat`, `PaperLib.Polynomial.irreducible_X_pow_four_sub_C_two_rat`: Sophie Germain's reducible quartic witness `X ^ 4 - C (-4)` and positive irreducible quartic witness `X ^ 4 - C 2` over `ℚ`.
- `PaperLib.IsGalois.isGalois_and_isCyclic_and_finrank_dvd_iff_exists_pow_eq`, `PaperLib.IsGalois.isGalois_and_isCyclic_and_finrank_dvd_iff_exists_units_pow_eq`, `PaperLib.IsGalois.isGalois_and_isCyclic_and_finrank_dvd_iff_exists_isSplittingField`, `PaperLib.IsGalois.isCyclic_finrank_dvd_tfae`: equivalences and four-way `List.TFAE` for cyclic Galois extensions of degree dividing `n` (plus `HasEnoughRootsOfUnity` corollaries).
- `PaperLib.HasEnoughRootsOfUnity.of_neZero_two`: canonical `HasEnoughRootsOfUnity R 2` instance on any integral domain with `2 ≠ 0`.
- `PaperLib.Algebra.isQuadraticExtension_iff_isGalois_and_card_aut_eq_two`, `PaperLib.Algebra.isQuadraticExtension_iff_exists_sq_eq_not_isSquare`, `PaperLib.Algebra.isQuadraticExtension_iff_kummerField_eq_top`, `PaperLib.Algebra.isQuadraticExtension_kummer_tfae`, `PaperLib.Algebra.IsQuadraticExtension.existsUnique_algEquiv_ne_refl_and_apply_eq_neg`: the four-way Kummer--quadratic extension bridge and unique Galois conjugation away from characteristic `2`, plus concrete positive and negative field witnesses over `ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cox 2012](https://doi.org/10.1002/9781118218457), *Galois Theory*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Tignol 2001](https://doi.org/10.1142/9789812384904), *Galois' Theory of Algebraic Equations*


### The Galois--Kummer Correspondence, Intersection Law, and Abelian Exponent-`n` Classification

`PaperLib.FieldTheory.KummerExtension.Correspondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/Correspondence.lean) · 22 public theorems · 3 definitions · 843 lines

Building on `PaperLib.FieldTheory.KummerExtension.Subgroup`, `PaperLib.FieldTheory.KummerExtension.Capelli`, `TauCeti.FieldTheory.Kummer.Degree`, and `TauCeti.FieldTheory.Kummer.IntermediateField`, this module establishes the full lattice correspondence of Kummer theory and the converse classification of finite abelian Galois extensions of exponent dividing `n`:

1. **Exact radicand closure on arbitrary Kummer fields**: without any finiteness assumption on `Δ ≤ Kˣ`, when `K` has enough `n`-th roots of unity (`n ≠ 0`) and every element of `Δ` admits an `n`-th root in `E`, `PaperLib.IntermediateField.radicandSubgroup n (TauCeti.kummerField E n Δ)` equals `Δ ⊔ TauCeti.powerSubgroup Kˣ n` (proved by compact reduction to finitely generated subgroups of `Kˣ` and `TauCeti.finrank_kummerField`).
2. **Order isomorphism of the Kummer correspondence, intersections, and linear disjointness**: for a finite-power-index subgroup `Δ ≤ Kˣ`, `PaperLib.IntermediateField.kummerSubgroupOrderIso` gives an explicit order-preserving lattice isomorphism between the subgroup interval `Set.Icc (Δ ⊓ TauCeti.powerSubgroup Kˣ n) Δ` and `Set.Iic (TauCeti.kummerField E n Δ)` with bottom and top degree formulas; for two subgroups `Δ₁, Δ₂ ≥ TauCeti.powerSubgroup Kˣ n` of finite relative index, `kummerField E n Δ₁ ⊓ kummerField E n Δ₂ = kummerField E n (Δ₁ ⊓ Δ₂)`, and `kummerField E n Δ₁` and `kummerField E n Δ₂` are linearly disjoint over `K` if and only if `Δ₁ ⊓ Δ₂ = TauCeti.powerSubgroup Kˣ n`.
3. **Classification of finite abelian extensions of exponent dividing `n`**: both for standalone finite extensions `L / K` (`PaperLib.Algebra.isAbelianGalois_and_exponent_dvd_tfae`) and inside a radical-closed or separably closed ambient extension `E / K` (`PaperLib.IntermediateField.finiteDimensional_and_isAbelianGalois_and_exponent_dvd_iff` and the bundled order isomorphism `PaperLib.IntermediateField.kummerFiniteAbelianOrderIso`), together with a concrete biquadratic linear-disjointness and degree-`4` witness over `ℚ` inside `AlgebraicClosure ℚ`.

**Main declarations**

- `PaperLib.IntermediateField.radicandSubgroup_kummerField`, `PaperLib.IntermediateField.radicandSubgroup_kummerField_eq_self`, `PaperLib.IntermediateField.inf_radicandSubgroup_kummerField`: unconditional radicand closure on arbitrary Kummer fields.
- `PaperLib.IntermediateField.kummerSubgroupOrderIso`, `PaperLib.IntermediateField.finrank_kummerSubgroupOrderIso`, `PaperLib.IntermediateField.finrank_extendScalars_kummerSubgroupOrderIso`: the finite-index order isomorphism of the Kummer correspondence and its tower degree formulas.
- `PaperLib.Subgroup.isFiniteRelIndex_sup`, `PaperLib.IntermediateField.kummerField_inf`, `PaperLib.IntermediateField.linearDisjoint_kummerField_iff`: finite relative index of joins in abelian groups, exact meet preservation for Kummer fields, and the linear-disjointness criterion.
- `PaperLib.Algebra.isAbelianGalois_and_exponent_dvd_tfae`, `PaperLib.Algebra.isAbelianGalois_and_exponent_dvd_iff_exists_kummerField`, `PaperLib.Algebra.isAbelianGalois_and_exponent_dvd_iff_kummerRadicandSubgroup`, `PaperLib.Algebra.isAbelianGalois_and_exponent_dvd_iff_exists_adjoin_range`: four-way classification of standalone finite abelian extensions of exponent dividing `n`.
- `PaperLib.IntermediateField.finiteDimensional_and_isAbelianGalois_and_exponent_dvd_iff`, `finiteDimensional_and_isAbelianGalois_and_exponent_dvd_iff_radicandSubgroup` (under `PaperLib.IntermediateField`), `PaperLib.IntermediateField.kummerFiniteAbelianOrderIso`, `PaperLib.IntermediateField.kummerFiniteAbelianOrderIsoOfIsSepClosed`: bijective classification and order isomorphism inside a radical-closed or separably closed ambient extension.
- `PaperLib.IntermediateField.linearDisjoint_and_finrank_biquadratic_kummerField_rat`: concrete biquadratic witness over `ℚ` inside `AlgebraicClosure ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Cox 2012](https://doi.org/10.1002/9781118218457), *Galois Theory*


### Abelian Exponent-`n` Kummer Theory, Tower Functoriality, and Annihilator Orthogonality

`PaperLib.FieldTheory.KummerExtension.KummerPairingDuality.KummerPontryaginPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/KummerPairingDuality/KummerPontryaginPairing.lean) · 28 public theorems · 0 definitions · 803 lines

This module extends `PaperLib.FieldTheory.KummerExtension.Subgroup`, `PaperLib.FieldTheory.KummerExtension.Correspondence`, `PaperLib.FieldTheory.KummerExtension.Pairing`, and `PaperLib.FieldTheory.KummerExtension.PontryaginPairing.KummerGaloisBijection` under standard Lean axioms, working directly on the canonical carriers `TauCeti.powerSubgroup`, `PaperLib.Algebra.kummerRadicandSubgroup`, `PaperLib.IntermediateField.radicandSubgroup`, `PaperLib.FieldTheory.KummerKrullRadical.kummerPairing`, `PaperLib.FieldTheory.KummerKrullRadical.kummerDualPairing`, and `PaperLib.FieldTheory.KummerKrullRadical.kummerFiniteSubgroupOrderIsoAbelianExtension`.

**Main results**

- `PaperLib.FieldTheory.KummerExtension.kummerRadicandSubgroup_mono`, `PaperLib.FieldTheory.KummerExtension.kummerRadicandSubgroup_congr`, `PaperLib.FieldTheory.KummerExtension.kummerRadicandQuotient_exponent_dvd`: functoriality, isomorphism invariance, and exponent-divisibility bounds for Kummer radicand subgroups.
- `PaperLib.FieldTheory.KummerExtension.kummerPairing_restrict`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_restrict_intermediateField`, `PaperLib.FieldTheory.KummerExtension.kummerDualPairing_restrict`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_pow_eq_one_and_order_dvd`: tower functoriality, inversion/power/zpower laws, and root-of-unity order divisibility for the Kummer pairing.
- `PaperLib.FieldTheory.KummerExtension.dedekind_linearIndependent_gal`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_nondegenerate_perfect`, `PaperLib.FieldTheory.KummerExtension.kummer_finrank_adjoin_eq_card_quotient`, `PaperLib.FieldTheory.KummerExtension.kummer_finrank_eq_card_radicandQuotient`, `PaperLib.FieldTheory.KummerExtension.kummer_subextension_isAbelianGalois_exponent_dvd`: Dedekind independence of Galois automorphisms, perfect Pontryagin duality, and exact degree formulas for intermediate fields.
- `PaperLib.FieldTheory.KummerExtension.kummerPairing_leftAnnihilator_iff`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_rightAnnihilator_iff`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_leftAnnihilator_eq_fixingSubgroup`, `PaperLib.FieldTheory.KummerExtension.kummerPairing_rightAnnihilator_eq_fixedField_radicand`, `PaperLib.FieldTheory.KummerExtension.kummer_fixingSubgroup_card_mul_radicand_card`, `PaperLib.FieldTheory.KummerExtension.kummerFiniteSubgroupOrderIsoAbelianExtension_bot`: Pontryagin annihilator orthogonality, degree-cardinality duality, and `⊥` lattice compatibility.
- `PaperLib.FieldTheory.KummerExtension.kummer_biquadratic_kleinFour_rat`, `PaperLib.FieldTheory.KummerExtension.kummer_annihilator_sqrt_two_rat`, `PaperLib.FieldTheory.KummerExtension.kummer_trivial_pairing_on_squares_rat`, `PaperLib.FieldTheory.KummerExtension.kummer_non_exponent_two_subextension_rat`: concrete positive and negative examples over `ℚ` (`n = 2`, `ζ = -1`).

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Morris 1977](https://doi.org/10.1017/cbo9780511600722), *Pontryagin Duality and the Structure of Locally Compact Abelian Groups*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Maximal Abelian Extensions of Given Exponent via Kummer Theory

`PaperLib.FieldTheory.KummerExtension.MaximalAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/MaximalAbelian.lean) · 8 public theorems · 0 definitions · 332 lines

Let $K$ be a field containing a primitive $m$-th root of unity ($m \ge 1$), and let $L / K$ be an arbitrary field extension. This module proves the fundamental maximality theorem of Kummer theory under standard Lean axioms: among all intermediate fields $E \subseteq L$ that are abelian Galois extensions of $K$ whose Galois group $\mathrm{Gal}(E / K)$ has exponent dividing $m$, the Kummer field $K((K^\times)^{1/m}) = K(a^{1/m} : a \in K) \subseteq L$ (`TauCeti.kummerField L m ⊤`) is the unique greatest element.

**Main results**

- `PaperLib.IntermediateField.kummerField_top_eq_adjoin`: identification of `TauCeti.kummerField L m ⊤` with `IntermediateField.adjoin K {x : L | ∃ a : K, x ^ m = algebraMap K L a}` for `m ≠ 0`.
- `PaperLib.IntermediateField.le_kummerField_top_of_isAbelianGalois`, `PaperLib.IntermediateField.le_kummerField_top_iff`: characterization of subextensions of `TauCeti.kummerField L m ⊤` as precisely the abelian Galois subextensions of $L / K$ of Galois exponent dividing $m$.
- `PaperLib.IntermediateField.isGreatest_kummerField_top`, `PaperLib.IntermediateField.isGreatest_adjoin_pow_eq_algebraMap`, `PaperLib.IntermediateField.le_adjoin_pow_eq_algebraMap_iff`: greatest-element and characterization results in both Kummer-field and radical-adjunction formulations.
- `PaperLib.IntermediateField.not_mem_kummerField_top_of_prime_dvd_finrank`: prime degree-divisor exclusion criterion for membership in `TauCeti.kummerField L m ⊤`.
- `PaperLib.IntermediateField.not_mem_kummerField_rat_two_of_cube_eq_two`: no cube root of $2$ in any extension $L / \mathbb{Q}$ belongs to $\mathbb{Q}((\mathbb{Q}^\times)^{1/2})$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Multi-Quadratic Kummer Duality and Biquadratic Subfield Enumeration

`PaperLib.FieldTheory.KummerExtension.MultiQuadraticKummerInterop.MultiQuadraticGalois` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/MultiQuadraticKummerInterop/MultiQuadraticGalois.lean) · 28 public theorems · 7 definitions · 1,308 lines

This module builds finite multi-quadratic Kummer duality and complete biquadratic intermediate subfield enumeration by bridging the `n = 2` Pontryagin Kummer pairing (`PaperLib.FieldTheory.KummerKrullRadical.kummerPairing`), the quadratic Galois-cohomological `μ₂` Kummer character API (`TauCeti.mu2EquivZMod2`, `TauCeti.kummerCharacter`, `TauCeti.galoisKummerCharacter`), and the square-class vector space (`TauCeti.SquareClassGroup`, `TauCeti.squareClass`).

**Main results**

- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.adjoin_range_eq_kummerField_closure`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.adjoin_range_radicandSubgroup_eq`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.isFiniteRelIndex_closure_sup_powerSubgroup`: identification of a finitely generated multi-quadratic extension `K(α₁, …, αᵣ)` with the Kummer field of `Δ = ⟨a₁, …, aᵣ⟩ ⊔ (Kˣ)²`, exact radicand-subgroup recovery, and finite relative index of `(Kˣ)²` inside `Δ`.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.multiQuadraticGaloisEquivElemTwoGroup` (with `_def`, `_apply`, `_symm_apply_eq_iff`, generator sign characterizations, `multiQuadratic_galois_exponent_dvd_two`, `multiQuadratic_galois_sq_eq_one`), and `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.multiQuadraticGaloisEquivElemTwoGroupFree`: canonical group isomorphism `Gal(K(α₁, …, αᵣ)/K) ≃* (Δ ⧸ (Δ ∩ (Kˣ)²) →* Multiplicative (ZMod 2))` over any field with `2` invertible, specializing under `ZMod 2`-linear independence of `TauCeti.squareClass (a i)` to `Gal(L/K) ≃* (Fin r → Multiplicative (ZMod 2))` of degree and order `2 ^ r`.
- `multiQuadratic_mu2EquivZMod2_kummerCharacter_compat`, `multiQuadratic_mu2EquivZMod2_galoisKummerCharacter_compat`: exact compatibility of `multiQuadraticGaloisEquivElemTwoGroup` with `TauCeti.mu2EquivZMod2`, `TauCeti.kummerCharacter`, and `TauCeti.galoisKummerCharacter`.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.biquadraticGaloisEquivKleinFour`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.biquadratic_intermediateField_eq_cases`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.biquadratic_threeIntermediateQuadratics`: Klein four-group Galois isomorphism and complete 5-subfield lattice enumeration for any non-degenerate biquadratic extension `K(√a, √b) / K` and specifically `ℚ(√2, √3) / ℚ`, paired with concrete positive existential and negative collapse sharpness witnesses over `ℚ`.
- All results are proved under standard Lean axioms.

**Sources**: [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cox 2012](https://doi.org/10.1002/9781118218457), *Galois Theory*; [Morris 1977](https://doi.org/10.1017/cbo9780511600722), *Pontryagin Duality and the Structure of Locally Compact Abelian Groups*


### The Base-Valued Kummer Pairing and Pontryagin Character Duality

`PaperLib.FieldTheory.KummerExtension.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/Pairing.lean) · 36 public theorems · 9 definitions · 704 lines

Let `K` be a field containing `n` distinct `n`-th roots of unity (`HasEnoughRootsOfUnity K n`) for `n ≠ 0`, let `E / K` be a field extension, and let `Δ ≤ Kˣ` be a subgroup whose elements admit `n`-th roots in `E`. Building on `TauCeti.kummerField` and `CommGroup` Pontryagin duality, this module constructs the canonical base-valued Kummer pairing on `K(Δ^{1/n}) / K`, proves its Galois action characterization and two-sided nondegeneracy at arbitrary rank without finiteness hypotheses on `Δ`, and upgrades both pairings to group isomorphisms when `[Δ : Δ ∩ (Kˣ)ⁿ] < ∞`.

**Main declarations**

- `PaperLib.Algebra.rootsOfUnityMapEquiv`, `PaperLib.Algebra.rootsOfUnityMapEquiv_def`, `PaperLib.Algebra.coe_rootsOfUnityMapEquiv_apply`, `PaperLib.Algebra.algebraMap_rootsOfUnityMapEquiv_symm_apply`: canonical isomorphism `rootsOfUnity n K ≃* rootsOfUnity n F` for any faithful domain `K`-algebra `F` when `HasEnoughRootsOfUnity K n`.
- `PaperLib.CommGroup.monoidHomRootsOfUnityEquiv`, `PaperLib.CommGroup.monoidHomRootsOfUnityEquiv_def`, `PaperLib.CommGroup.monoidHomRootsOfUnityEquiv_apply`, `PaperLib.CommGroup.monoidHomRootsOfUnityEquiv_symm_apply`: codomain-restriction isomorphism `(G →* rootsOfUnity n M) ≃* (G →* Mˣ)` when `Monoid.exponent G ∣ n`, together with `PaperLib.CommGroup.monoidHom_rootsOfUnity_mulEquiv_of_hasEnoughRootsOfUnity` and `PaperLib.CommGroup.card_monoidHom_rootsOfUnity_eq_card`.
- `PaperLib.KummerExtension.kummerUnitPairing`, `PaperLib.KummerExtension.kummerPairing`, `PaperLib.KummerExtension.kummerDualPairing`: the unit Kummer pairing `Gal(K(Δ^{1/n}) / K) →* (Δ →* rootsOfUnity n K)`, its descent `Gal(K(Δ^{1/n}) / K) →* (Δ ⧸ P_n(Δ) →* rootsOfUnity n K)` modulo `n`-th powers, and the dual evaluation homomorphism `Δ ⧸ P_n(Δ) →* (Gal(K(Δ^{1/n}) / K) →* rootsOfUnity n K)`.
- `PaperLib.KummerExtension.algebraMap_kummerUnitPairing_apply`, `PaperLib.KummerExtension.algebraMap_kummerUnitPairing_apply_of_pow_eq`, `PaperLib.KummerExtension.smul_eq_of_pow_eq_kummerUnitPairing`, `PaperLib.KummerExtension.eq_kummerUnitPairing_iff`: root-independent ratio formula and unique Galois-action characterization `σ y = ζ • y`.
- `PaperLib.KummerExtension.kummerPairing_injective`, `PaperLib.KummerExtension.kummerDualPairing_injective`, `PaperLib.KummerExtension.forall_kummerUnitPairing_eq_one_iff`: left and right nondegeneracy of the Kummer pairing without any finiteness assumption on `Δ`.
- `PaperLib.KummerExtension.kummerGalEquivMonoidHom`, `PaperLib.KummerExtension.kummerQuotientEquivMonoidHom`, `PaperLib.KummerExtension.nonempty_gal_mulEquiv_quotient`: Pontryagin character group isomorphisms (`≃*`) when `Δ ∩ (Kˣ)ⁿ` has finite index in `Δ`.
- `PaperLib.KummerExtension.exists_kummerPairing_zpowers_two_rat_ne_one`, `PaperLib.KummerExtension.natCard_gal_kummerField_zpowers_two_rat`: non-vacuity witnesses for `ℚ(√2) / ℚ` inside `AlgebraicClosure ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; Serre 1968, *Corps locaux*


### Abelian Kummer Theory, Pontryagin Duality, and Galois Correspondence

`PaperLib.FieldTheory.KummerExtension.PontryaginPairing.KummerGaloisBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/PontryaginPairing/KummerGaloisBijection.lean) · 47 public theorems · 12 definitions · 1,333 lines

This module develops the unified theory of Kummer pairings, multiplicative Hilbert's Theorem 90, cyclic radical extensions, Pontryagin character duality for finite abelian extensions of exponent dividing `n`, and the order-preserving correspondence between finite subgroups of the base power-class quotient `Kˣ ⧸ (Kˣ)ⁿ` and finite abelian subextensions of exponent dividing `n`.

**Main results**

- `PaperLib.FieldTheory.KummerKrullRadical.primRoot_hasEnoughRootsOfUnity`, `PaperLib.FieldTheory.KummerKrullRadical.primRoot_natCast_ne_zero`: bridge from `IsPrimitiveRoot ζ n` to `HasEnoughRootsOfUnity K n` and `(n : K) ≠ 0` (so `¬ ringChar K ∣ n` in positive characteristic).
- `PaperLib.FieldTheory.KummerKrullRadical.kummerPairing`, `PaperLib.FieldTheory.KummerKrullRadical.kummerDualPairing`, `PaperLib.FieldTheory.KummerKrullRadical.kummerPairing_nondegenerate`: the base-valued Kummer pairing and dual pairing for arbitrary extensions `L / K` in which `Δ` admits `n`-th roots, with root-independence, Galois-action characterization, bimultiplicativity, and two-sided nondegeneracy (with explicit left and right kernel characterizations).
- `PaperLib.FieldTheory.KummerKrullRadical.hilbert90_cyclic_norm_eq_one_iff`, `PaperLib.FieldTheory.KummerKrullRadical.cyclicExtension_iff_radical_of_primRoot`: multiplicative Hilbert's Theorem 90 in a finite cyclic Galois extension and the radical characterization of cyclic Galois extensions of degree `d ∣ n` (and without fixed degree).
- `PaperLib.FieldTheory.KummerKrullRadical.kummerExponentGaloisDualIso`, `PaperLib.FieldTheory.KummerKrullRadical.kummerExponentRadicandDualIso`: perfect Pontryagin duality group isomorphisms for any finite abelian Galois extension `L / K` of exponent dividing `n`.
- `PaperLib.FieldTheory.KummerKrullRadical.kummerFiniteSubgroupOrderIsoAbelianExtension`: order-preserving lattice bijection between finite subgroups of `Kˣ ⧸ (Kˣ)ⁿ` and finite abelian subextensions of exponent dividing `n`, with degree formula and preservation of `≤`, `⊔`, and `⊓`.
- Concrete non-vacuity witnesses over `ℚ` for `ℚ(√2) / ℚ` and biquadratic `ℚ(√2, √3) / ℚ`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Morris 1977](https://doi.org/10.1017/cbo9780511600722), *Pontryagin Duality and the Structure of Locally Compact Abelian Groups*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Characterization of Abelian Radical Extensions

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.AbelianRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/AbelianRadical.lean) · 1 public theorems · 0 definitions · 644 lines

This module proves Schinzel's characterization of abelian radical extensions `K(ζₙ, ⁿ√a) / K` away from characteristic dividing `n`: for `0 < n` coprime to `ringExpChar K`, a primitive `n`-th root of unity `ζ : Kbar`, and an `n`-th root `α : Kbar` of `a : Kˣ`, the extension `K(ζ, α) / K` is abelian Galois if and only if there exists `m ∣ n` such that `Kˣ` contains a primitive `m`-th root of unity and `a ^ m = b ^ n` for some `b : Kˣ`.

**Main declarations**

- `PaperLib.IntermediateField.isAbelianGalois_adjoin_zeta_root_iff`: necessary and sufficient condition for `K(ζₙ, ⁿ√a) / K` to be an abelian Galois extension.

**Literature-linked results**

- *theorem, exact match* — Exact formalization of Schinzel's Theorem 1 (1977): for n > 0 coprime to the exponential characteristic of K, K(ζ_n, α)/K with α^n = a ∈ Kˣ is abelian Galois iff there exists m ∣ n such that Kˣ contains a primitive m-th root of unity and a^m = b^n for some b ∈ Kˣ. (1 declaration; Schinzel 1977)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schinzel 1977](https://doi.org/10.4064/aa-32-3-245-274), *Abelian binomials, power residues and exponential congruences*


### Radical Extensions, Coherent Roots of Unity, and Exact Index Identities

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/Basic.lean) · 46 public theorems · 14 definitions · 1,043 lines

Flags: 1 formalization caveat

This module develops foundational infrastructure for radical field extensions `K(G) / K` inside an ambient extension `Kbar / K`, where `G ≤ Kbarˣ` is a subgroup of units whose `n`-th powers lie in `Kˣ`:

1. **Coherent systems of primitive roots of unity (`PaperLib.Algebra.CoherentRootsOfUnity`)**: bundles `zeta : ℕ → Kbarˣ` assigning to each `m > 0` coprime to `ringExpChar K` a primitive `m`-th root of unity with `zeta M ^ (M / m) = zeta m` for `m ∣ M`, plus basic arithmetic lemmas and existence over algebraically closed fields (`PaperLib.Algebra.CoherentRootsOfUnity.nonempty`).
2. **Radical groups, root-of-unity subgroups, radical exponents, and radical adjunctions**: `PaperLib.Algebra.baseUnitsSubgroup`, `PaperLib.Algebra.baseUnitsEquiv`, `PaperLib.Algebra.radicalGroup` (`GKˣ`), `PaperLib.Algebra.rootsOfUnitySubgroup` (`μ_m(H)`), `PaperLib.Algebra.radicalExponent`, and `PaperLib.Algebra.adjoinRadicalField` (`K(G)`).
3. **Exact sequences and exact index identity**: constructs the `MulEquiv`s for `1 → μ_n(GKˣ)Kˣ/Kˣ → GKˣ/Kˣ → G^n (Kˣ)^n / (Kˣ)^n → 1` and `1 → μ_n(Kˣ) → μ_n(GKˣ) → μ_n(GKˣ)Kˣ/Kˣ → 1` (`PaperLib.Algebra.radicalQuotientModRootsEquiv`, `PaperLib.Algebra.rootsOfUnityQuotientEquiv`) and deduces `PaperLib.Subgroup.relIndex_radicalGroup_eq_mul`: `|GKˣ : Kˣ| = |G^n (Kˣ)^n : (Kˣ)^n| · |μ_n(GKˣ) : μ_n(Kˣ)|`.
4. **Radical exponent divisibility and explicit example over `ℚ`**: `PaperLib.Algebra.dvd_radicalExponent_of_isPrimitiveRoot_mem`, `PaperLib.Algebra.four_dvd_radicalExponent_of_one_add_zeta_four_mem`, and `PaperLib.Algebra.radicalExponent_zpowers_one_add_zeta_four_rat`.

**Main declarations**

- `PaperLib.Algebra.CoherentRootsOfUnity`, `PaperLib.Algebra.CoherentRootsOfUnity.nonempty`
- `PaperLib.Algebra.baseUnitsSubgroup`, `PaperLib.Algebra.baseUnitsEquiv`, `PaperLib.Algebra.radicalGroup`, `PaperLib.Algebra.rootsOfUnitySubgroup`, `PaperLib.Algebra.radicalExponent`, `PaperLib.Algebra.adjoinRadicalField`
- `PaperLib.Algebra.radicalQuotientModRootsEquiv`, `PaperLib.Algebra.rootsOfUnityQuotientEquiv`, `PaperLib.Subgroup.relIndex_radicalGroup_eq_mul`
- `PaperLib.Algebra.dvd_radicalExponent_of_isPrimitiveRoot_mem`, `PaperLib.Algebra.four_dvd_radicalExponent_of_one_add_zeta_four_mem`, `PaperLib.Algebra.radicalExponent_zpowers_one_add_zeta_four_rat`

**Literature-linked results**

- *theorem, exact match* — Group isomorphisms realizing the exact sequences for GKˣ/Kˣ modulo roots of unity, yielding |GKˣ : Kˣ| = |G^n (Kˣ)^n : (Kˣ)^n| · |μ_n(GKˣ) : μ_n(Kˣ)| and divisibility criteria for the radical exponent. (6 declarations; Karpilovsky 1989)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Morandi 1996](https://doi.org/10.1007/978-1-4612-4040-2), *Field and Galois Theory*; [Kneser 1975](https://doi.org/10.4064/aa-26-3-307-308), *Lineare Abhängigkeit von Wurzeln*


### Cyclic Quotients and Capelli Irreducibility for Radical Extensions

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.CyclicCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/CyclicCriterion.lean) · 15 public theorems · 1 definitions · 1,308 lines

This module develops unit-subgroup relative-index infrastructure, general degree upper bounds, and the cyclic `p`-group / Capelli-norm irreducibility criterion used in Kneser's theorem.

**Main declarations**

- `PaperLib.IntermediateField.finiteDimensional_adjoin_radical`: `K(G) / K` is finite-dimensional whenever `[G Kˣ : Kˣ]` is finite.
- `PaperLib.IntermediateField.finrank_adjoin_radical_le`: general degree upper bound `[K(G) : K] ≤ [G Kˣ : Kˣ]` whenever `[G Kˣ : Kˣ]` is finite.
- `PaperLib.IntermediateField.isCyclic_of_pow_prime_pow_of_card_quotient_eq_prime`: a finite abelian `p`-group `Q` with `|Q / Q^p| = p` is cyclic.
- `PaperLib.IntermediateField.irreducible_pow_sub_C_of_relIndex_eq_prime`: Kneser's cyclic-quotient irreducibility criterion for `X ^ (p ^ r) - b` over the `ordProj[p] n`-th power subfield.

**Literature-linked results**

- *theorem, exact match* — Key inductive ingredients in Kneser's proof: a finite abelian p-group Q with |Q/Q^p| = p is cyclic, and X^{p^r} - b is irreducible over the p-primary power subfield under the prime relative-index hypothesis. (2 declarations; Kneser 1975)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kneser 1975](https://doi.org/10.4064/aa-26-3-307-308), *Lineare Abhängigkeit von Wurzeln*


### Kneser's Theorem on Degrees of Radical Extensions

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.Kneser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/Kneser.lean) · 3 public theorems · 0 definitions · 1,156 lines

This module formalizes **Kneser's theorem (1975)** on the degree of radical field extensions `K(G) / K`, where `Kbar / K` is a field extension and `G ≤ Kbarˣ` is a subgroup of units of finite exponent modulo `Kˣ` (or finite relative index `[G Kˣ : Kˣ]`) coprime to the exponential characteristic `ringExpChar K`. General upper bounds and the cyclic-quotient irreducibility criterion live in `PaperLib.FieldTheory.KummerExtension.RadicalExtension.CyclicCriterion`.

**Main declarations**

- `PaperLib.IntermediateField.finrank_adjoin_radical_eq_of_kneser_of_natCast_ne_zero`: characteristic-free formulation of Kneser's theorem assuming `(n : K) ≠ 0` (covering both `char K = 0` for all `n > 0` and `char K = p` for `p ∤ n`).
- `PaperLib.IntermediateField.finrank_adjoin_radical_eq_of_kneser`: **Kneser's theorem**, proving `[K(G) : K] = [G Kˣ : Kˣ]` when `Gⁿ ≤ Kˣ` for some `n > 0` coprime to `ringExpChar K` and Kneser's odd-prime and fourth-root conditions hold.
- `PaperLib.IntermediateField.finrank_adjoin_radical_eq_of_kneser_of_isFiniteRelIndex`: direct relative-index formulation assuming `[G Kˣ : Kˣ] < ∞` and `(ringExpChar K).Coprime [G Kˣ : Kˣ]`.

**Literature-linked results**

- *theorem, exact match* — Three equivalent formulations of Kneser's 1975 theorem: [K(G) : K] = [GKˣ : Kˣ] away from characteristic dividing the exponent/index provided no primitive odd-prime root of unity lies in GKˣ \ Kˣ and 1 ± ζ_4 ∉ GKˣ whenever ζ_4 ∉ Kˣ. (3 declarations; Kneser 1975)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Morandi 1996](https://doi.org/10.1007/978-1-4612-4040-2), *Field and Galois Theory*; [Kneser 1975](https://doi.org/10.4064/aa-26-3-307-308), *Lineare Abhängigkeit von Wurzeln*


### Kummer Theory and Prime-Power Decomposition for Radical Extensions

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.KummerDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/KummerDecomp.lean) · 9 public theorems · 8 definitions · 683 lines

This module builds on `PaperLib.FieldTheory.KummerExtension.RadicalExtension.Basic` and `PaperLib.FieldTheory.KummerExtension.Pairing` to establish Kummer theory and prime-power decompositions for radical field extensions `K(G) / K` inside an ambient extension `Kbar / K`:

1. **Kummer theory when `K` contains the `n`-th roots of unity**: bridges `PaperLib.Algebra.adjoinRadicalField K Kbar G` to the Kummer field construction to obtain the canonical Galois character isomorphisms `PaperLib.AlgEquiv.galRadicalMulEquiv`, `PaperLib.AlgEquiv.galRadicalMulEquivRootsOfUnity` (with evaluation formula `PaperLib.AlgEquiv.coe_galRadicalMulEquivRootsOfUnity_apply`), and `PaperLib.AlgEquiv.galRadicalMulEquivOfIsPrimitiveRoot`, together with the exact index collapse `PaperLib.Subgroup.relIndex_radicalGroup_eq_relIndex_powerSubgroup` and degree formulas `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex`, `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex_powerSubgroup`, and `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex_of_isPrimitiveRoot`.
2. **Prime-power decomposition**: for `n ≥ 2` with `G^n ≤ Kˣ`, decomposes `GKˣ / Kˣ` and `K(G)` into their primary components `G_p = G^{n / p^{v_p(n)}}`, proving `PaperLib.Subgroup.relIndex_radicalGroup_eq_prod_primeFactors`, `PaperLib.Algebra.adjoinRadicalField_iSup_primeFactors`, and `PaperLib.IntermediateField.finrank_adjoin_radical_eq_prod_primeFactors`.

**Main declarations**

- `PaperLib.HasEnoughRootsOfUnity.of_mem_baseUnitsSubgroup`
- `PaperLib.AlgEquiv.galRadicalMulEquiv`, `PaperLib.AlgEquiv.galRadicalMulEquivRootsOfUnity`, `PaperLib.AlgEquiv.coe_galRadicalMulEquivRootsOfUnity_apply`, `PaperLib.AlgEquiv.galRadicalMulEquivOfIsPrimitiveRoot`
- `PaperLib.Subgroup.relIndex_radicalGroup_eq_relIndex_powerSubgroup`
- `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex`, `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex_powerSubgroup`, `PaperLib.IntermediateField.finrank_adjoin_radical_eq_relIndex_of_isPrimitiveRoot`
- `PaperLib.Subgroup.relIndex_radicalGroup_eq_prod_primeFactors`, `PaperLib.Algebra.adjoinRadicalField_iSup_primeFactors`, `PaperLib.IntermediateField.finrank_adjoin_radical_eq_prod_primeFactors`

**Literature-linked results**

- *theorem, exact match* — Canonical Kummer duality isomorphisms identifying Gal(K(G)/K) with characters of GKˣ/Kˣ into μ_n(K) and yielding [K(G):K] = [GKˣ:Kˣ] = [G^n(Kˣ)^n:(Kˣ)^n]. (9 declarations; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*


### Two-Power Real Traces and the Power-Class Kernel of `K(ζ₄) / K`

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.TwoPowerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/TwoPowerKernel.lean) · 20 public theorems · 6 definitions · 1,267 lines

Flags: 1 formalization caveat

This module develops Schinzel's structural theory of two-power real traces and the two-power Kummer kernel in the quadratic cyclotomic extension `K(ζ₄) / K` away from characteristic `2`:

1. **Two-power real traces and the Schinzel kernel generator**: for a coherent system `ζ : ℕ → Kbarˣ` of primitive `2 ^ t`-th roots of unity (`ζ (t + 1) ^ 2 = ζ t`), defines the real trace `PaperLib.Algebra.twoPowerRealTrace ζ t = ζ_{2^t} + ζ_{2^t}⁻¹`, the trace level `PaperLib.Algebra.twoPowerRealTraceLevel K Kbar ζ : ℕ∞` (which always satisfies `2 ≤ w`), and the kernel generator `PaperLib.Algebra.schinzelKernelGen K Kbar ζ f : Kˣ` across the three regimes `f < w`, `w = f`, and `w = w₀ < f`.
2. **Trace–difference factorization**: proves `PaperLib.Algebra.exists_ne_zero_mem_range_mul_twoPowerRealTrace_eq`, expressing `ζ_4 * (ζ_{2^t} - ζ_{2^t}⁻¹)` as a nonzero `K`-multiple of `PaperLib.Algebra.twoPowerRealTrace ζ t` whenever `t ≥ 3` and `PaperLib.Algebra.twoPowerRealTrace ζ (t - 1) ∈ K`.
3. **Power-class kernel of `K(ζ₄) / K`**: proves `PaperLib.Subgroup.ker_powClass_adjoin_zeta_four`, `PaperLib.Subgroup.ker_powClass_adjoin_zeta_four_coe`, and `PaperLib.Subgroup.ker_powerClassMap_adjoin_zeta_four`, identifying the units of `Kˣ` that become `2 ^ f`-th powers in `K(ζ_4)` with the subgroup generated by `PaperLib.Algebra.schinzelKernelGen K Kbar ζ f` and `(Kˣ) ^ (2 ^ f)`.

**Main declarations**

- `PaperLib.Algebra.twoPowerRealTrace`, `PaperLib.Algebra.twoPowerRealTraceLevel`, `PaperLib.Algebra.schinzelKernelGen`: two-power real trace, trace level `w ≥ 2`, and Schinzel kernel generator.
- `PaperLib.Algebra.exists_ne_zero_mem_range_mul_twoPowerRealTrace_eq`: expresses `ζ_4 * (ζ_{2^t} - ζ_{2^t}⁻¹)` as a nonzero `K`-multiple of `PaperLib.Algebra.twoPowerRealTrace ζ t`.
- `PaperLib.Subgroup.ker_powClass_adjoin_zeta_four`, `PaperLib.Subgroup.ker_powClass_adjoin_zeta_four_coe`, `PaperLib.Subgroup.ker_powerClassMap_adjoin_zeta_four`: power-class kernel characterization in `K(ζ_4) / K`.

**Literature-linked results**

- *theorem, exact match* — Identifies the kernel of Kˣ/(Kˣ)^{2^f} → K(ζ_4)ˣ/(K(ζ_4)ˣ)^{2^f} (char K ≠ 2, ζ_4 ∉ Kˣ) as the cyclic subgroup generated by PaperLib.Algebra.schinzelKernelGen modulo (Kˣ)^{2^f}. (4 declarations; Schinzel 1977)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Schinzel 1977](https://doi.org/10.4064/aa-32-3-245-274), *Abelian binomials, power residues and exponential congruences*


### Order Criterion for the Schinzel Kernel Generator and Totally Real Intersections

`PaperLib.FieldTheory.KummerExtension.RadicalExtension.TwoPowerOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/RadicalExtension/TwoPowerOrder.lean) · 4 public theorems · 1 definitions · 1,435 lines

This module establishes Schinzel's order criterion determining when the kernel generator `PaperLib.Algebra.schinzelKernelGen K Kbar ζ f` fails to be a `2 ^ f`-th power in `Kˣ`, and relates this condition in characteristic `0` to the total reality of the cyclotomic intersection `K ∩ ℚ(ζ_{2^∞})`:

1. **Order criterion (`PaperLib.Algebra.schinzelKernelGen_not_mem_powerSubgroup_iff`)**: for `(ringExpChar K).Coprime 2`, a coherent family `ζ : ℕ → Kbarˣ` of primitive `2 ^ t`-th roots of unity with `ζ 2 = ζ_4 ∉ Kˣ`, and `f ≥ 1`, `PaperLib.Algebra.schinzelKernelGen K Kbar ζ f` fails to lie in `(Kˣ) ^ (2 ^ f)` if and only if either `(f : ℕ∞) ≤ PaperLib.Algebra.twoPowerRealTraceLevel K Kbar ζ`, or `ringChar K = 0` and `ζ_{2^t} - ζ_{2^t}⁻¹ ∉ K` for all `t ≥ 2`.
2. **Infinite two-power cyclotomic subfield and total reality**: defines `PaperLib.Algebra.cyclotomic2Inf Kbar ζ : Subfield Kbar`, proves `PaperLib.Algebra.isTotallyReal_inf_cyclotomic2Inf_iff` characterizing total reality of `K ∩ ℚ(ζ_{2^∞})` via `ζ_{2^t} - ζ_{2^t}⁻¹ ∉ K` for all `t ≥ 2`, and deduces `PaperLib.Algebra.schinzelKernelGen_not_mem_powerSubgroup_iff_isTotallyReal`.

**Main declarations**

- `PaperLib.Algebra.schinzelKernelGen_not_mem_powerSubgroup_iff`: order criterion for `PaperLib.Algebra.schinzelKernelGen`.
- `PaperLib.Algebra.cyclotomic2Inf`, `PaperLib.Algebra.cyclotomic2Inf_def`: the subfield generated over the prime subfield by a coherent family of `2 ^ t`-th roots of unity.
- `PaperLib.Algebra.isTotallyReal_inf_cyclotomic2Inf_iff`: equivalence between total reality of `K ∩ ℚ(ζ_{2^∞})` and non-membership of `ζ_{2^t} - ζ_{2^t}⁻¹` in `K` for all `t ≥ 2`.
- `PaperLib.Algebra.schinzelKernelGen_not_mem_powerSubgroup_iff_isTotallyReal`: order criterion phrased in terms of `NumberField.IsTotallyReal`.

**Literature-linked results**

- *theorem, exact match* — Schinzel's exact criterion deciding when the kernel generator fails to lie in (Kˣ)^{2^f} (giving kernel order 2 rather than 1), together with its characteristic-zero reformulation via total reality of K ∩ Q(ζ_{2^∞}). (4 declarations; Schinzel 1977)

**Sources**: [Karpilovsky 1989](https://openalex.org/W71160154), *Topics in field theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Schinzel 1977](https://doi.org/10.4064/aa-32-3-245-274), *Abelian binomials, power residues and exponential congruences*


### Kummer Radicand Subgroups, Galois Adjunction, and Maximal Kummer Extensions

`PaperLib.FieldTheory.KummerExtension.Subgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/KummerExtension/Subgroup.lean) · 47 public theorems · 4 definitions · 737 lines

This module builds directly on `TauCeti.kummerField` (`TauCeti.FieldTheory.Kummer.Degree` and `TauCeti.FieldTheory.Kummer.IntermediateField`), `TauCeti.powerSubgroup` (`TauCeti.Algebra.Group.PowerClassGroup.Basic`), and `TauCeti.maximalAbelianExtension` (`TauCeti.FieldTheory.Galois.Abelian.Maximal`) to develop the subgroup and subextension lattice of Kummer theory:

1. **Extension and intermediate radicand subgroups**: `PaperLib.Algebra.kummerRadicandSubgroup K E n` and `PaperLib.IntermediateField.radicandSubgroup n L` consisting of base units `a : Kˣ` that become `n`-th powers in `E` or `L`, together with `PaperLib.IntermediateField.IsKummerSubextension` and the maximal exponent-`n` Kummer extension `PaperLib.IntermediateField.maxKummerField K E n`.
2. **Basic functorial, boundary, intersection, and exponent-divisibility laws**: inclusion of the base `n`-th power subgroup `TauCeti.powerSubgroup Kˣ n`, boundary evaluations at `K`, `⊥`, `⊤`, `n = 0`, and `n = 1`, monotonicity, exact binary and nonempty-family intersection preservation under `HasEnoughRootsOfUnity K n`, collapse of `TauCeti.kummerField` at exponent `1` and on `TauCeti.powerSubgroup Kˣ n` and `⊥`, and divisibility scaling `d ∣ n`.
3. **Galois adjunction, composita, and maximal Kummer extensions**: the Galois adjunction `TauCeti.kummerField E n Δ ≤ L ↔ Δ ≤ PaperLib.IntermediateField.radicandSubgroup n L` under radical availability, the packaged `GaloisConnection` (in particular over separably closed ambient extensions), unconditional absorption of `TauCeti.powerSubgroup Kˣ n`, binary and indexed join (compositum) preservation, closure of `IsKummerSubextension`, abelian Galois and exponent-`n` properties of `maxKummerField` inside `TauCeti.maximalAbelianExtension`, and domain-authentic separation witnesses over `ℚ` inside `AlgebraicClosure ℚ`.

**Main declarations**

- `PaperLib.Algebra.kummerRadicandSubgroup`, `PaperLib.IntermediateField.radicandSubgroup`: the subgroup of `Kˣ` consisting of base units that become `n`-th powers in `E` or in an intermediate field `L`.
- `PaperLib.IntermediateField.IsKummerSubextension`, `PaperLib.IntermediateField.maxKummerField`: the predicate for intermediate fields of the form `TauCeti.kummerField E n Δ` and the maximal exponent-`n` Kummer extension `TauCeti.kummerField E n ⊤`.
- `PaperLib.IntermediateField.radicandSubgroup_inf`, `PaperLib.IntermediateField.radicandSubgroup_iInf`, `PaperLib.IntermediateField.kummerField_powerSubgroup`, `PaperLib.IntermediateField.kummerField_le_of_dvd`: exact intersection laws for radicand subgroups, triviality on `n`-th powers, and divisibility scaling.
- `PaperLib.IntermediateField.kummerField_le_iff_le_radicandSubgroup`, `PaperLib.IntermediateField.kummerGaloisConnection`, `PaperLib.IntermediateField.kummerGaloisConnection_of_isSepClosed`: the Kummer Galois adjunction.
- `PaperLib.IntermediateField.kummerField_sup_powerSubgroup`, `PaperLib.IntermediateField.kummerField_sup`, `PaperLib.IntermediateField.kummerField_iSup`, `PaperLib.IntermediateField.IsKummerSubextension.sup`: absorption of base `n`-th powers and preservation of composita.
- `PaperLib.IntermediateField.isAbelianGalois_maxKummerField`, `PaperLib.IntermediateField.exponent_algEquiv_maxKummerField_dvd`, `PaperLib.IntermediateField.maxKummerField_le_maximalAbelianExtension`, `PaperLib.IntermediateField.bot_lt_kummerField_two_zpowers_two_and_lt_maxKummerField_rat`, `PaperLib.IntermediateField.exists_isKummerSubextension_two_and_ne_bot_rat`, `PaperLib.IntermediateField.exists_not_isKummerSubextension_two_rat`: structural properties of the maximal Kummer extension and separation witnesses over `ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


