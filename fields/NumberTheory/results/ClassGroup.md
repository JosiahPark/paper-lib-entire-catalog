# Class Group

Area `PaperLib.NumberTheory.ClassGroup` of DeepMind's PaperLib: 4 modules, 206 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryQuadFormPicardInterop/NarrowPicardBridge` | 77 | Binary Quadratic Forms, Picard Groups, and Narrow Class Groups |
| `ClassNumberBounds` | 19 | Imaginary Quadratic Class Number Classification and Effective Lower Bounds |
| `MinkowskiIdealBound/MinkowskiNarrowClass` | 51 | Minkowski's Ideal-Norm Bound, Class-Number-One Fields, and the Narrow Class Group Exact Sequence |
| `RayModulusInterop/FormationModulusBridge` | 59 | Ray-Modulus Distributive Lattice and Class-Formation Inflation Bridge |

### Binary Quadratic Forms, Picard Groups, and Narrow Class Groups

`PaperLib.NumberTheory.ClassGroup.BinaryQuadFormPicardInterop.NarrowPicardBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassGroup/BinaryQuadFormPicardInterop/NarrowPicardBridge.lean) · 77 public theorems · 2 definitions · 997 lines

This module bridges the form-ideal correspondence for integral binary quadratic forms (`TauCeti`) with the Picard group `Pic`, the narrow Picard group `NarrowPic`, and real quadratic narrow class groups (`NumberField.NarrowClassGroup`, `NumberField.IsRealQuadraticClassNumberOneRadicand`) under standard Lean axioms:

1. **Generator and ideal bridge**: norm (`a * c`), trace (`-b`), conjugate sum `f.idealGenerator D + f.reflected.idealGenerator D = QuadraticAlgebra.omega`, carrier coincidence between `orderIdeal` and `fractionalIdeal`, unit-ideal identification for `principalForm`, and integrality of elements in `orderIdeal` and `fractionalIdeal`.
2. **Principal, opposite, and ambiguous forms**: `principalForm_mapsTo_trivialPicClass` (plus positive-definite, narrow, and `IsUnit f.a` generalizations), `oppositeForm_mapsTo_invPicClass` (plus positive-definite, narrow, and negation analogues), the predicate `IsAmbiguousProperForm` with `SL(2, ℤ)` and reflection invariance, boundary criteria (`b = 0`, `b = a`, `a = c`, `principalForm`), and the two-torsion equivalences `ambiguousForm_twoTorsion_picClass` and `ambiguousForm_twoTorsion_narrowPicClass`.
3. **Oriented ideals and narrow-to-wide compatibility**: `orientedIdeal_narrowPicard_signCompat`, positive-leading equality and negative-leading `√D` scaling of `orientedInvertibleFractionalIdeal`, positive-norm scaling of `orientedIdealChangeFactor`, and the `(-f).narrowPicClass` reflection-twist formula.
4. **Real quadratic radicands and narrow-to-wide index dichotomy**: `squarefreeRadicand_fundamentalDiscriminant` (with positivity, congruence modulo `4`, nonsquareness, and maximal-order identification), `realQuadratic_narrowClassGroup_index_dichotomy` (`Nat.card (MonoidHom.ker toClassGroup) ∈ {1, 2}` and `h⁺ = h` vs `h⁺ = 2 h` via units of norm `-1`), negative-Pell criterion `b² - d a² = -1 → h⁺ = h`, and `realQuadratic_classOne_narrowDichotomy`.
5. **Concrete non-vacuity and sharpness witnesses**: explicit certifications at `d = 2` (`h⁺ = 1` via `1 + √2`), `d = 5` (`h⁺ = 1` via `(1 + √5) / 2`), `d = 3` (`∀ u, N(u) ≠ -1` and `h⁺ = 2 h`), discriminant `-20` (`⟨1, 0, 5⟩` trivial vs `⟨2, 2, 3⟩` nontrivial 2-torsion), discriminant `-23` (`⟨2, 1, 3⟩` non-ambiguous), and negative-leading `⟨-1, 0, 2⟩` of discriminant `8`.

**Public declarations** (extracted from source; the module docstring lists none)

`omega_ne_zero`, `omegaUnit`, `coe_omegaUnit`, `idealGenerator_norm`, `algebra_norm_idealGenerator`, `idealGenerator_trace`, `algebra_trace_idealGenerator`, `idealGenerator_add_reflected`, `star_idealGenerator_eq_neg_reflected`, `idealGenerator_mul_reflected`, `idealGenerator_neg_form`, `mem_fractionalIdeal_iff_mem_orderIdeal`, `fractionalIdeal_coe_eq_orderIdeal`, `orderIdeal_mem_iff_span`, `fractionalIdeal_principalForm_eq_one`, `orderIdeal_principalForm_eq_order`, `mem_order_of_mem_orderIdeal`, `idealGenerator_isIntegral`, `idealGenerator_mem_numberFieldOrder`, `isIntegral_of_mem_orderIdeal`, `isIntegral_of_mem_fractionalIdeal`, `discrim_neg_form`, `isPrimitive_neg_form_iff`, `fractionalIdeal_neg_form`, `invertibleFractionalIdeal_neg_form`, `principalForm_mapsTo_trivialPicClass`, `principalForm_mapsTo_trivialPicClass_posDef`, `posDefProperClassToPic_bijective`, `principalForm_mapsTo_trivialNarrowPicClass`, `principalForm_properClassToNarrowPic_eq_one`, `principalForm_properClassEquivNarrowPic_eq_one`, `isUnit_a_mapsTo_trivialPicClass`, `a_eq_one_mapsTo_trivialNarrowPicClass`, `a_eq_neg_one_narrowPicClass`, `oppositeForm_mapsTo_invPicClass`, `oppositeForm_mapsTo_invPicClass_posDef`, `oppositeForm_mapsTo_invNarrowPicClass`, `oppositeForm_properClassToNarrowPic_eq_inv`, `negForm_mapsTo_invPicClass`, `IsAmbiguousProperForm` …

**Literature-linked results**

- *theorem, exact match* — Canonical quadratic order generator and predicate for ambiguous proper binary quadratic forms. (2 declarations; Buell 1989; Cox 2013; Cohen 1993)
- *theorem, exact match* — Concrete real and imaginary quadratic narrow class number and ambiguous-form witnesses (discriminants 8, 5, 12, -20, -23). (6 declarations; Buell 1989; Cox 2013; Cohen 1993)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Imaginary Quadratic Class Number Classification and Effective Lower Bounds

`PaperLib.NumberTheory.ClassGroup.ClassNumberBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassGroup/ClassNumberBounds.lean) · 19 public theorems · 1 definitions · 792 lines

Flags: 1 result depend on megatheorems

This module formalizes the Baker–Heegner–Stark class-number-one classification and the Goldfeld–Gross–Zagier–Oesterlé effective logarithmic class-number lower bound as a canonical published-pillar megatheorem in `PaperLib`, together with foundations under standard Lean axioms, base-case witnesses, hypothesis-sharpness counterexamples, and Siegel–Heilbronn lower bounds and finiteness for all negative quadratic orders derived from `NumberField.brauerSiegel`:

1. **Foundations (under standard Lean axioms), witnesses, and sharpness counterexamples** (proved under standard Lean axioms, unmarked):
- Oesterlé's finite Euler product `PaperLib.NumberTheory.ClassGroup.oesterleProduct` on `ℕ`, with positivity, upper bound `≤ 1`, and evaluation at `0`, `1`, and primes.
- Elementary power lower bound `φ(f) ≫_ε f^{1 - ε}` for Euler's totient function and the conductor-order class-number inequality `h(-n) · φ(f) ≤ 3 · h(-f² n)` via the relative Picard identity `card_pic_intAddMulOrder_mul_relIndex_mul_prod_eq`.
- Base-case witnesses at `Δ = 3, 4, 163`, small-discriminant completeness for `Δ < 51`, and concrete Goldfeld–Gross–Zagier verifications at `Δ = 3, 4, 7`.
- Hypothesis-sharpness counterexamples at `Δ = 12` (showing `Int.IsFundamentalDiscr (-Δ)` cannot be weakened to `Int.IsQuadraticDiscr (-Δ)` in the 9-element classification), `Δ = 20` (a fundamental discriminant outside `heegnerDiscriminants` with `2 ≤ h(-20)`), and `Δ = 0` (showing `Int.IsFundamentalDiscr (-Δ)` cannot be dropped in Goldfeld–Gross–Zagier).
2. **Effective imaginary quadratic class-number megatheorem** (`effective_imagQuad_classNumber_bounds`): combines the Baker–Heegner–Stark completeness of the nine fundamental Heegner discriminants (upgraded via `card_pic_intAddMulOrder_eq_one_iff_of_classNumber_eq_one_imp` to all thirteen imaginary quadratic order discriminants, the four non-fundamental order discriminants, `2 ≤ h(-Δ)` for `Δ > 163`, finiteness and exact cardinality `13`, arbitrary imaginary quadratic number fields, and degree-one Hilbert class polynomials) with the Goldfeld–Gross–Zagier–Oesterlé effective logarithmic lower bound `(1 / 7000) · log Δ · oesterleProduct Δ < h(-Δ)` (yielding prime specialization `p ≡ 3 (mod 4)` and the explicit exponential upper bound `p < exp(7000 H)` whenever `h(-p) ≤ H`).
3. **Siegel lower bounds and Gauss–Heilbronn finiteness for all negative quadratic orders** (derived from `NumberField.brauerSiegel` and bundled in `classNumberBounds_corollaries`): uniform and asymptotic lower bounds `c · Δ^{1/2 - ε} ≤ h(-Δ)` across all negative quadratic order discriminants `-Δ` and finiteness of `{Δ | Int.IsQuadraticDiscr (-Δ) ∧ h(-Δ) ≤ n}`.

**Main definitions**

- `PaperLib.NumberTheory.ClassGroup.oesterleProduct`: Oesterlé's finite Euler product `∏_{p ∣ n, p ≠ n} (1 - ⌊2 √p⌋ / (p + 1))`.

**Main results**

- Foundations (under standard Lean axioms), witnesses, and sharpness counterexamples (unmarked):
- `PaperLib.NumberTheory.ClassGroup.oesterleProduct_def`, `PaperLib.NumberTheory.ClassGroup.oesterleProduct_zero`, `PaperLib.NumberTheory.ClassGroup.oesterleProduct_one`, `PaperLib.NumberTheory.ClassGroup.oesterleProduct_pos`, `PaperLib.NumberTheory.ClassGroup.oesterleProduct_le_one`, `PaperLib.NumberTheory.ClassGroup.oesterleProduct_prime`
- `PaperLib.NumberTheory.ClassGroup.exists_pos_mul_rpow_le_totient`, `PaperLib.NumberTheory.ClassGroup.card_primitiveReducedForms_mul_totient_le_three_mul`
- `PaperLib.NumberTheory.ClassGroup.baker_heegner_stark_witness_three`, `PaperLib.NumberTheory.ClassGroup.baker_heegner_stark_witness_four`, `PaperLib.NumberTheory.ClassGroup.baker_heegner_stark_witness_one_sixty_three`, `PaperLib.NumberTheory.ClassGroup.mem_heegnerDiscriminants_of_lt_fifty_one`
- `PaperLib.NumberTheory.ClassGroup.goldfeld_gross_zagier_witness_three`, `PaperLib.NumberTheory.ClassGroup.goldfeld_gross_zagier_witness_four`, `PaperLib.NumberTheory.ClassGroup.goldfeld_gross_zagier_witness_seven`
- `PaperLib.NumberTheory.ClassGroup.sharpness_baker_heegner_stark_twelve`, `PaperLib.NumberTheory.ClassGroup.sharpness_baker_heegner_stark_twenty`, `PaperLib.NumberTheory.ClassGroup.sharpness_goldfeld_gross_zagier_zero`
- Published-pillar megatheorem:
- `PaperLib.NumberTheory.ClassGroup.effective_imagQuad_classNumber_bounds`
- Bundled `@[megatheorem_corollary]` consequences (Baker–Heegner–Stark order, number-field, and Hilbert-class-polynomial classifications; Siegel order lower bounds and Gauss–Heilbronn finiteness from `NumberField.brauerSiegel`; Goldfeld–Gross–Zagier prime lower and exponential upper bounds):
- `PaperLib.NumberTheory.ClassGroup.classNumberBounds_corollaries`

**Literature-linked results**

- *theorem, close match* — Elementary properties of Oesterlé's product, conductor-order class-number inequalities, small Heegner witnesses, and non-fundamental sharpness counterexamples. (18 declarations; Baker 1966; Stark 1967; Goldfeld 1985; Oesterlé 1985)
- *theorem, exact match* — Baker-Heegner-Stark nine-discriminant class-number-one theorem and Goldfeld-Gross-Zagier-Oesterlé effective logarithmic lower bound for imaginary quadratic class numbers. (1 declaration; Heegner 1952; Baker 1966; Stark 1967; Goldfeld 1976)
- *theorem, close match* — Thirteen imaginary quadratic order class-number-one classification, Hilbert class polynomial degree-one characterization, Siegel order bounds, and exponential prime bounds. (1 declaration; Heegner 1952; Baker 1966; Stark 1967; Siegel 1935)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Goldfeld 1985](https://doi.org/10.1090/s0273-0979-1985-15352-2), *Gauss’ class number problem for imaginary quadratic fields*; [Oesterlé 1985](https://www.numdam.org/item/SB_1983-1984__26__309_0/), *Nombres de classes des corps quadratiques imaginaires*; [Gross & Zagier 1986](https://doi.org/10.1007/bf01388809), *Heegner points and derivatives of L-series*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Heegner 1952](https://doi.org/10.1007/bf01174749), *Diophantische Analysis und Modulfunktionen*; [Goldfeld 1976](https://www.numdam.org/item/ASNSP_1976_4_3_4_623_0/), *The class number of quadratic fields and the conjectures of Birch and Swinnerton-Dyer*; …


### Minkowski's Ideal-Norm Bound, Class-Number-One Fields, and the Narrow Class Group Exact Sequence

`PaperLib.NumberTheory.ClassGroup.MinkowskiIdealBound.MinkowskiNarrowClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassGroup/MinkowskiIdealBound/MinkowskiNarrowClass.lean) · 51 public theorems · 4 definitions · 1,206 lines

This module develops three foundational results on ideal class groups and narrow class groups of number fields, proved completely under standard Lean axioms:

1. **Minkowski's convex-body norm bound and finiteness of the ideal class group**: For any number field `K` of degree `n = [K : ℚ]`, with `r₂` complex places and absolute discriminant `d_K`, we define the Minkowski constant `M_K = (4 / π)^{r₂} · (n! / n^n) · √|d_K|`, identify it with the normalized lattice-to-convex-body volume ratio in the canonical mixed embedding, and show that every ideal class in `ClassGroup (𝓞 K)` is represented by a nonzero integral ideal of absolute norm at most `M_K`. From this bound and the finiteness of ideals of a given norm we deduce the finiteness of `ClassGroup (𝓞 K)`, an explicit upper bound on the class number `h_K`, and the criterion `M_K < 2 → IsPrincipalIdealRing (𝓞 K)` (and `h_K = 1`).
2. **Explicit class-number-one verifications**: Applying the Minkowski criterion `M_K < 2`, we prove `h_K = 1` for `ℚ`, the Gaussian field `ℚ(i) = CyclotomicField 4 ℚ`, the Eisenstein field `ℚ(√-3) = CyclotomicField 3 ℚ`, and the real quadratic field `ℚ(√2) = AdjoinRoot (X ^ 2 - 2 : ℚ[X])`. For the alternate realization `FractionRing GaussianInt` of `ℚ(i)`, we also prove `h_K = 1` directly from `GaussianInt` being a PID via `isPrincipalIdealRing_fractionRing_gaussianInt`.
3. **Narrow class group exact sequence and cardinality formula**: Extending the canonical `NumberField.NarrowClassGroup K` carrier via the ray-class equivalence for the narrow modulus `∞_K` (all real infinite places, trivial finite part), we construct the unit signature homomorphism `(𝓞 K)ˣ → ({w // w.IsReal} → ℤˣ)` and the sign-to-narrow-class homomorphism `({w // w.IsReal} → ℤˣ) → NumberField.NarrowClassGroup K`, prove exactness at every term of the five-term exact sequence `1 → (𝓞 K)ˣ⁺ → (𝓞 K)ˣ → {±1}^{r₁} → Cl^+(K) → Cl(K) → 1`, identify `im(signToNarrowClass K)` with the principal narrow classes `(NumberField.NarrowClassGroup.mkPrincipal).range`, deduce the exact cardinality formula `h_K⁺ · |im(sgn)| = 2^{r₁} · h_K`, and compute concrete non-vacuous examples: `h_ℚ⁺ = 1`, `Cl^+(K) ≃ Cl(K)` for totally complex fields (hence `h_{ℚ(i)}⁺ = 1`), `h_{ℚ(√2)}⁺ = 1` via the norm-`-1` unit `1 + √2`, and `h_{ℚ(√3)}⁺ = 2` since no unit of `ℤ[√3]` has norm `-1`.

**Main definitions**

- `PaperLib.NumberTheory.ClassGroup.minkowskiClassConstant`: the Minkowski constant `M_K`.
- `PaperLib.NumberTheory.ClassGroup.unitSignatureHom`: signs of integer units at all real places.
- `PaperLib.NumberTheory.ClassGroup.signToNarrowClass`: principal narrow classes of prescribed real signs in `NumberField.NarrowClassGroup K`.

**Main results**

- `PaperLib.NumberTheory.ClassGroup.exists_integralIdeal_norm_le_minkowski`: Minkowski's ideal-class representative bound.
- `PaperLib.NumberTheory.ClassGroup.finite_classGroup_of_minkowskiBound`: finiteness of the ideal class group from Minkowski's bound.
- `PaperLib.NumberTheory.ClassGroup.isPrincipalIdealRing_of_minkowskiClassConstant_lt_two`: `M_K < 2 → IsPrincipalIdealRing (𝓞 K)`.
- `PaperLib.NumberTheory.ClassGroup.classNumber_rat_eq_one`, `PaperLib.NumberTheory.ClassGroup.discr_gaussianField`, `PaperLib.NumberTheory.ClassGroup.classNumber_gaussianField_eq_one`, `PaperLib.NumberTheory.ClassGroup.classNumber_fractionRing_gaussianInt_eq_one`, `PaperLib.NumberTheory.ClassGroup.classNumber_eisensteinField_eq_one`, `PaperLib.NumberTheory.ClassGroup.classNumber_sqrtTwoField_eq_one`: explicit `h_K = 1` verifications.
- `PaperLib.NumberTheory.ClassGroup.narrowClassGroup_surj_exactSequence`: the full five-term narrow class group exact sequence.
- `PaperLib.NumberTheory.ClassGroup.card_narrowClassGroup_mul_card_unitSignature_range`: `h_K⁺ · |im(unitSignatureHom K)| = 2^{r₁} · h_K`.
- `PaperLib.NumberTheory.ClassGroup.card_narrowClassGroup_rat_eq_one`, `PaperLib.NumberTheory.ClassGroup.card_narrowClassGroup_gaussianField_eq_one`, `PaperLib.NumberTheory.ClassGroup.card_narrowClassGroup_sqrtTwo_eq_one`, `PaperLib.NumberTheory.ClassGroup.card_narrowClassGroup_sqrtThree_eq_two`: concrete narrow class number computations.

**Literature-linked results**

- *theorem, exact match* — Minkowski bound constant, real-embedding unit signature homomorphism, and sign map into the narrow class group. (3 declarations; Neukirch 1999; Marcus 1977; Narkiewicz 2004)
- *theorem, exact match* — Exact narrow/ordinary class number ratio via unit signatures and concrete evaluations for Q, Q(i), Q(sqrt 2), and Q(sqrt 3). (6 declarations; Neukirch 1999; Marcus 1977; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Ray-Modulus Distributive Lattice and Class-Formation Inflation Bridge

`PaperLib.NumberTheory.ClassGroup.RayModulusInterop.FormationModulusBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassGroup/RayModulusInterop/FormationModulusBridge.lean) · 59 public theorems · 5 definitions · 968 lines

This module develops the order-theoretic, multiplicative, and cohomological bridges connecting the divisibility lattice of moduli of a number field `K` to ray class groups, ray class fields, and the fixed-module / inflation / restriction calculus of abstract class formations.

**Main definitions**

- `NumberTheory.HerbrandRayInterop.modulusDistribLattice`: the explicit distributive lattice structure on `Modulus K` under divisibility, with infimum `Modulus.gcd` and supremum `Modulus.lcm`.
- `NumberTheory.HerbrandRayInterop.modulusOrderBot`: the bottom element `Modulus.one K` for the divisibility lattice on `Modulus K`.
- `NumberTheory.HerbrandRayInterop.modulusMul` and `NumberTheory.HerbrandRayInterop.modulusCommMonoid`: the componentwise multiplication of moduli (ideal product on finite parts, union on infinite parts) forming a commutative monoid with identity `Modulus.one K`.
- `NumberTheory.HerbrandRayInterop.rayClassNormalLayer`: the finite normal layer `V_m ◁ TauCeti.AbsoluteGaloisGroup K` attached by global class field theory to the ray class field of a modulus `m`.

**Main results**

- `NumberTheory.HerbrandRayInterop.modulus_eq_of_forall_exponent_eq` and `NumberTheory.HerbrandRayInterop.modulus_dvd_iff_exponent_le`: prime-exponent extensionality and divisibility characterization for moduli.
- `NumberTheory.HerbrandRayInterop.rayModulus_lattice_divisibilityOrder`: complete characterization of the divisibility distributive lattice `(Modulus K, ∣, gcd, lcm, one)`, including both universal properties and both distributivity laws.
- `NumberTheory.HerbrandRayInterop.modulus_gcd_mul_lcm`: the Dedekind-domain product identity `gcd m n * lcm m n = m * n` for moduli.
- `NumberTheory.HerbrandRayInterop.rayModulus_support_sup_inf`: compatibility of the modulus lattice operations `lcm` and `gcd` with supports, prime exponents, congruence subgroups, prime-to subgroups, integral prime-to ideal monoids, and the commuting ray-class transition diamond.
- `NumberTheory.HerbrandRayInterop.rayClassField_gcd_eq_inf`, `NumberTheory.HerbrandRayInterop.rayClassField_sup_le_lcm`, `NumberTheory.HerbrandRayInterop.rayClassNormalLayer_cohomologyInfl_diamond`, and `NumberTheory.HerbrandRayInterop.rayClassNormalLayer_galHom_diamond`: lattice behavior of ray class fields and commuting Galois / cohomology-inflation diamonds on ray-class normal layers.
- `NumberTheory.HerbrandRayInterop.formation_fixedModule_galoisInflation` and `NumberTheory.HerbrandRayInterop.formation_fixedModule_galoisRestriction`: compatibility of formation fixed-point levels, Galois-invariant identifications, degree-0 and degree-2 inflation and restriction maps, and norm subgroups along `LayerRefinement` and `LayerRestriction`.
- `NumberTheory.HerbrandRayInterop.exists_nontrivial_rat_modulus_lattice_witness` and `NumberTheory.HerbrandRayInterop.exists_nontrivial_formation_refinement_witness`: concrete non-vacuity witnesses over `ℚ` using rational ray moduli and `globalFormation ℚ`.
- All proofs use standard Lean axioms only.

**Literature-linked results**

- *theorem, exact match* — Distributive lattice and commutative monoid structures on global moduli and ray-class normal formation layers. (5 declarations; Neukirch 1999; Neukirch, Schmidt & Wingberg 2008; Gras 2003)
- *theorem, exact match* — Inflation-restriction commutativity, class formation refinement compatibility, and norm-subgroup reciprocity bridge. (6 declarations; Neukirch 1999; Neukirch, Schmidt & Wingberg 2008; Gras 2003)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*


