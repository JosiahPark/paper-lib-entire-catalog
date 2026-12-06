# Is Alg Closed

Area `PaperLib.FieldTheory.IsAlgClosed` of DeepMind's PaperLib: 24 modules, 891 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicSubfields` | 24 | Real and Complex Algebraic Subfields and the Algebraic Unit Circle |
| `Automorphism` | 31 | Automorphism Groups of Algebraically Closed Fields |
| `AxGrothendieck` | 38 | Lefschetz Transfer and the Ax–Grothendieck Theorem for Affine Varieties |
| `AxGrothendieckSurjectivity` | 77 | The Ax–Grothendieck Theorem for Polynomial Endomorphisms |
| `Basic/Characterization` | 52 | Characterizations, Transport, Roots of Unity, and Witnesses for Algebraically Closed Fields |
| `Basic/Closure` | 51 | Algebraic Closures, Lattice Stability, and Real-Closed Complexification |
| `BrauerC1` | 40 | Brauer Group Vanishing, Tsen–Wedderburn, Reduced Norm Surjectivity, and Cohomological Dimension |
| `Complex` | 49 | Complete Archimedean Characterization and Endomorphisms of the Complex Field |
| `Constructible` | 44 | Affine Constructible Sets, Chevalley's Image Theorem, and Univariate Dichotomy |
| `CurveEndomorphism` | 12 | Curve-Bounded Endomorphisms of the Complex Field |
| `HypersurfaceOrder` | 20 | Hypersurface Nullstellensatz Factorization and Rational Order |
| `LefschetzAxGrothendieck` | 43 | Model-Theoretic Lefschetz Transfer, Finite-Field Periodicity, and Ax–Grothendieck Bijection |
| `Nullstellensatz` | 58 | Affine Nullstellensatz, Zariski Topology, Maximal Spectrum, and Zero-Dimensional Quotients |
| `Projective` | 21 | Projective Nullstellensatz, Krull-Height Criterion, and Homogeneous Intersections |
| `QuantifierElimination` | 19 | Quantifier Elimination and Model Completeness for Algebraically Closed Fields |
| `QuasiAlgClosed` | 53 | Lang's $C_r$ and Strong $C_r$ Hierarchy, Lang–Nagata Multi-Form Theorem, and Algebraic Permanence |
| `RationalUnivariateRep` | 28 | Rational Univariate Representation (RUR) of Zero-Dimensional Ideals |
| `Roots` | 40 | Radical Polynomials, Univariate Nullstellensatz, Resultants, and Partial Fractions |
| `Steinitz` | 71 | Transcendence Degree, Steinitz Classification, and Automorphism Orbits |
| `TsenLang` | 24 | Tsen–Lang Transcendence Permanence and Strict Separation of Lang's $C_r$ Hierarchy |
| `Ultraproduct/Basic` | 24 | Bidirectional Criterion, Characteristic Shifting, and Ultrapowers of Algebraically Closed Fields |
| `Ultraproduct/Lefschetz` | 8 | Ultraproduct Polynomial-System Transfer and Algebraic Ax–Lefschetz Principle |
| `Ultraproduct/SteinitzAx` | 18 | Continuum Cardinality, Steinitz–Ax Isomorphisms, and Ultraproduct Separating Witnesses |
| `ZeroDimElimination` | 46 | Zero-Dimensional Ideals: Stickelberger's Theorem and Univariate Eliminants |

### Real and Complex Algebraic Subfields and the Algebraic Unit Circle

`PaperLib.FieldTheory.IsAlgClosed.AlgebraicSubfields` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/AlgebraicSubfields.lean) · 24 public theorems · 8 definitions · 370 lines

This module constructs the subfields of real and complex algebraic numbers inside `ℝ` and `ℂ`, together with the algebraic unit circle subgroup `AlgebraicCircle ≤ Circle`, establishing their countability, square-root and conjugation closure properties, and Euclidean density.

**Main declarations**

- `PaperLib.FieldTheory.realAlgebraicSubfield`, `PaperLib.FieldTheory.dense_realAlgebraicSubfield`, `PaperLib.FieldTheory.sqrt_mem_realAlgebraicSubfield`
- `PaperLib.FieldTheory.complexAlgebraicSubfield`, `PaperLib.FieldTheory.mem_complexAlgebraicSubfield_iff_re_im`, `PaperLib.FieldTheory.dense_complexAlgebraicSubfield`
- `PaperLib.FieldTheory.algebraicCircleSubgroup`, `PaperLib.FieldTheory.AlgebraicCircle`, `PaperLib.FieldTheory.algebraicCircleStereographic`, `PaperLib.FieldTheory.dense_coe_algebraicCircle_sphere`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Automorphism Groups of Algebraically Closed Fields

`PaperLib.FieldTheory.IsAlgClosed.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Automorphism.lean) · 31 public theorems · 1 definitions · 752 lines

This module complements `PaperLib.FieldTheory.IsAlgClosed.Steinitz` and `PaperLib.FieldTheory.IsAlgClosed.Complex` with the structural theory of the automorphism group `Ω ≃ₐ[K] Ω` of an arbitrary algebraically closed field extension `Ω / K` (with no perfection or algebraicity hypothesis on `K` or `Ω`):

1. **Extension of subfield isomorphisms via residual transcendence degree**: an isomorphism `σ : E₁ ≃ₐ[K] E₂` between intermediate fields of `Ω / K` extends to a `K`-automorphism of `Ω` if and only if `Algebra.trdeg E₁ Ω = Algebra.trdeg E₂ Ω` (`PaperLib.IsAlgClosed.exists_algEquiv_extends_iff_trdeg_eq`), unconditionally when `trdeg K E₁ < ℵ₀` (`PaperLib.IsAlgClosed.exists_algEquiv_extends_of_trdeg_lt_aleph0`) or `E₁ / K` is algebraic (`PaperLib.IsAlgClosed.exists_algEquiv_extends_of_isAlgebraic`), with an explicit countable-basis shift obstruction witnessing sharpness (`PaperLib.IsAlgClosed.exists_algEquiv_not_extends`).
2. **Finite `n`-transitivity and unified `minpoly` orbit classification**: transitivity on finite algebraically independent families (`PaperLib.IsAlgClosed.exists_algEquiv_comp_eq_of_algebraicIndependent`), unified orbit criterion `(∃ τ : Ω ≃ₐ[K] Ω, τ x = y) ↔ minpoly K x = minpoly K y` for all `x y : Ω` (`PaperLib.IsAlgClosed.exists_algEquiv_apply_eq_iff_minpoly_eq`, `PaperLib.IsAlgClosed.mem_orbit_iff_minpoly_eq`).
3. **Algebraic embedding extension and surjectivity of normal restriction**: extension of `K`-embeddings of algebraic intermediate fields (`PaperLib.IsAlgClosed.exists_algEquiv_comp_eq_of_isAlgebraic`, `PaperLib.IsAlgClosed.exists_algEquiv_comp_algHom_eq_of_isAlgebraic`), surjectivity of `AlgEquiv.restrictNormalHom` for every normal subextension `L / K` (`PaperLib.IsAlgClosed.surjective_restrictNormalHom`, `PaperLib.IsAlgClosed.surjective_restrictAlgebraicClosure`, `PaperLib.IsAlgClosed.surjective_algHom_restrictNormalHom`), and the quotient isomorphism `(Ω ≃ₐ[K] Ω) ⧸ L.fixingSubgroup ≃* (L ≃ₐ[K] L)` (`PaperLib.IsAlgClosed.quotientFixingSubgroupEquivOfNormal`).
4. **Unrestricted fixed-field map/comap, perfection criterion, and imperfect witnesses**: pullback and pushforward identifications of `fixedField ⊤` along `algebraicClosure K Ω → Ω` (`PaperLib.IsAlgClosed.comap_fixedField_top_eq_perfectClosure`, `PaperLib.IsAlgClosed.fixedField_top_eq_map_perfectClosure`), perfection characterization (`PaperLib.IsAlgClosed.perfectField_fixedField_top`, `PaperLib.IsAlgClosed.fixedField_top_eq_bot_iff_perfectField`, `PaperLib.IsAlgClosed.fixingSubgroup_eq_top_iff_le_perfectClosure`, `PaperLib.IsAlgClosed.fixingSubgroup_eq_top_iff_isPurelyInseparable`), explicit `p`-th root witness in `AlgebraicClosure (RatFunc (ZMod p))` (`PaperLib.IsAlgClosed.exists_fixed_notMem_range_algebraMap_ratFunc_zmod`), and the concrete characteristic-2 counterexample `PaperLib.IsAlgClosed.fixedField_top_ne_bot_ratFunc_zmod_two`.
5. **Cardinality of automorphism groups and wild discontinuous automorphisms of `ℂ`**: cardinality lower bounds `#Ω ≤ #(Ω ≃ₐ[K] Ω)` when `¬ Algebra.IsAlgebraic K Ω` and `#Ω ≤ #(Ω ≃+* Ω)` for uncountable `Ω`, classification of continuous ring automorphisms of `ℂ` (`PaperLib.Complex.continuous_ringEquiv_iff`), an explicit automorphism negating `√2` (`PaperLib.Complex.exists_ringEquiv_sqrt_two_eq_neg`), and infinitely many discontinuous automorphisms of `ℂ` (`PaperLib.Complex.exists_ringEquiv_ne_id_and_ne_conj`, `PaperLib.Complex.cardinalMk_le_ringEquiv`, `PaperLib.Complex.infinite_discontinuous_ringEquiv`).

**Main definitions**

- `PaperLib.IsAlgClosed.quotientFixingSubgroupEquivOfNormal`: canonical group isomorphism `(Ω ≃ₐ[K] Ω) ⧸ L.fixingSubgroup ≃* (L ≃ₐ[K] L)` induced by `AlgEquiv.restrictNormalHom L` for a normal intermediate field `L` of an algebraically closed extension `Ω / K`.

**Main results**

- `PaperLib.IsAlgClosed.exists_algEquiv_extends_iff_trdeg_eq`, `PaperLib.IsAlgClosed.exists_algEquiv_extends_of_trdeg_lt_aleph0`, `PaperLib.IsAlgClosed.exists_algEquiv_extends_of_isAlgebraic`, `PaperLib.IsAlgClosed.exists_algEquiv_not_extends`
- `PaperLib.IsAlgClosed.exists_algEquiv_comp_eq_of_algebraicIndependent`, `PaperLib.IsAlgClosed.exists_algEquiv_apply_eq_iff_minpoly_eq`, `PaperLib.IsAlgClosed.mem_orbit_iff_minpoly_eq`
- `PaperLib.IsAlgClosed.exists_algEquiv_comp_eq_of_isAlgebraic`, `PaperLib.IsAlgClosed.exists_algEquiv_comp_algHom_eq_of_isAlgebraic`, `PaperLib.IsAlgClosed.surjective_restrictNormalHom`, `PaperLib.IsAlgClosed.surjective_restrictAlgebraicClosure`, `PaperLib.IsAlgClosed.surjective_algHom_restrictNormalHom`
- `PaperLib.IsAlgClosed.comap_fixedField_top_eq_perfectClosure`, `PaperLib.IsAlgClosed.fixedField_top_eq_map_perfectClosure`, `PaperLib.IsAlgClosed.perfectField_fixedField_top`, `PaperLib.IsAlgClosed.fixedField_top_eq_bot_iff_perfectField`, `PaperLib.IsAlgClosed.fixingSubgroup_eq_top_iff_le_perfectClosure`, `PaperLib.IsAlgClosed.fixingSubgroup_eq_top_iff_isPurelyInseparable`, `PaperLib.IsAlgClosed.exists_fixed_notMem_range_algebraMap_ratFunc_zmod`, `PaperLib.IsAlgClosed.fixedField_top_ne_bot_ratFunc_zmod_two`
- `PaperLib.IsAlgClosed.cardinalMk_le_algEquiv_of_not_isAlgebraic`, `PaperLib.IsAlgClosed.infinite_algEquiv_of_not_isAlgebraic`, `PaperLib.IsAlgClosed.cardinalMk_le_ringEquiv_of_aleph0_lt`, `PaperLib.IsAlgClosed.infinite_ringEquiv_of_aleph0_lt`, `PaperLib.Complex.continuous_ringEquiv_iff`, `PaperLib.Complex.exists_ringEquiv_sqrt_two_eq_neg`, `PaperLib.Complex.exists_ringEquiv_ne_id_and_ne_conj`, `PaperLib.Complex.cardinalMk_le_ringEquiv`, `PaperLib.Complex.infinite_discontinuous_ringEquiv`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x) · ψ(x) = ψ(xy)*


### Lefschetz Transfer and the Ax–Grothendieck Theorem for Affine Varieties

`PaperLib.FieldTheory.IsAlgClosed.AxGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/AxGrothendieck.lean) · 38 public theorems · 11 definitions · 839 lines

This module develops universe-polymorphic Lefschetz transfer for algebraically closed fields, constructs a first-order encoding of bounded-degree polynomial endomorphisms of affine varieties over the language of rings, and proves the Ax–Grothendieck theorem together with sharp separating counterexamples over non-algebraically-closed fields.

**Main declarations**

- `FirstOrder.Field.realize_sentence_iff_models_ACF`, `FirstOrder.Field.elementarilyEquivalent_of_charP`, `FirstOrder.Field.realize_sentence_iff_of_charP`, `FirstOrder.Field.realize_sentence_iff_of_charZero`, `FirstOrder.Field.realize_sentence_algebraicClosure_zmod_iff`, `FirstOrder.Field.realize_sentence_charZero_iff_infinite_ACF_prime`, `FirstOrder.Field.realize_sentence_charZero_iff_cofinite_ACF_prime`, `FirstOrder.Field.realize_sentence_charZero_iff_infinite_prime`, `FirstOrder.Field.realize_sentence_charZero_iff_cofinite_prime`, `FirstOrder.Field.realize_sentence_charZero_of_eventually_prime`, `FirstOrder.Field.realize_sentence_of_forall_prime`
- `FirstOrder.Field.BoundedExponents`, `FirstOrder.Field.boundedExponentsEquiv`, `FirstOrder.Field.instFintypeBoundedExponents`, `FirstOrder.Field.mvPolyOfCoeff`, `FirstOrder.Field.boundedTotalDegreeEquiv`, `FirstOrder.Field.genericMvPoly`, `FirstOrder.Field.evalGenericPolyTerm`, `FirstOrder.Field.axGrothendieckVarietySentence`, `FirstOrder.Field.realize_axGrothendieckVarietySentence`
- `MvPolynomial.surjOn_eval_algebraicClosure_zmod_of_injOn`, `FirstOrder.Field.realize_axGrothendieckVarietySentence_algebraicClosure_zmod`, `FirstOrder.Field.realize_axGrothendieckVarietySentence_of_isAlgClosed`, `MvPolynomial.surjOn_eval_setOf_of_injOn`, `MvPolynomial.surjOn_eval_zeroLocus_of_injOn`, `MvPolynomial.bijOn_eval_zeroLocus_of_injOn`, `MvPolynomial.surjective_eval_of_injective`, `MvPolynomial.bijective_eval_of_injective`, `Complex.surjOn_eval_zeroLocus_of_injOn`, `Complex.surjective_eval_of_injective`
- `Rat.exists_injective_not_surjective_mvPolynomial_eval`, `RatFunc.exists_injective_not_surjective_mvPolynomial_eval`

**Sources**: [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Grothendieck 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Ax 1969](https://doi.org/10.2140/pjm.1969.31.1), *Injective endomorphisms of varieties and schemes*; [Borel 1969](https://doi.org/10.1007/bf01899460), *Injective endomorphisms of algebraic varieties*


### The Ax–Grothendieck Theorem for Polynomial Endomorphisms

`PaperLib.FieldTheory.IsAlgClosed.AxGrothendieckSurjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/AxGrothendieckSurjectivity.lean) · 77 public theorems · 7 definitions · 928 lines

This module develops a self-contained API for polynomial endomorphisms `polyMapOfTuple f` of affine `n`-space `(Fin n → R) → (Fin n → R)` associated with a tuple `f : Fin n → MvPolynomial (Fin n) R`, and proves the Ax–Grothendieck theorem across finite rings, locally finite algebraic extensions of finite fields, algebraic closures of finite fields, and arbitrary algebraically closed fields (both in characteristic zero and in arbitrary characteristic, on affine space and on Zariski-closed affine varieties `MvPolynomial.zeroLocus K I`), together with non-vacuity and sharpness witnesses.

**Main declarations**

- **Polynomial endomorphism API**:
- `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_def`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_apply`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_id`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_comp`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_const`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_baseChange`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_subring_mapsTo`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_subalgebra_mapsTo`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_leftInverse_injective`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_bijective_of_left_right_inverse`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyTupleIterate`, `PaperLib.FieldTheory.AxTranscendenceNormal.polyMapOfTuple_iterate`.
- **Finite and locally finite Ax–Grothendieck**:
- `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_finite`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_finite_bijective`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_finite_on`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_locallyFinite`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_locallyFinite_bijective`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_locallyFinite_on`.
- **Algebraic closures of finite fields**:
- `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_finiteField_algClosure`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_finiteField_algClosure_bijective`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_zmod_algClosure`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_zmod_algClosure_bijective`.
- **Algebraically closed fields, varieties, iteration, and `ℂ`**:
- `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_zeroLocus_algClosed`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_zeroLocus_algClosed_bijOn`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_algClosed`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_algClosed_bijective`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieckAlgClosedEquiv`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_algClosed_charZero`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_algClosed_iterate`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_algClosed_rightInverse_of_leftInverse`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_complex`, `PaperLib.FieldTheory.AxTranscendenceNormal.axGrothendieck_complex_zeroLocus`.
- **Non-vacuity and sharpness witnesses**:
- `PaperLib.FieldTheory.AxTranscendenceNormal.triangularShearTuple`, `PaperLib.FieldTheory.AxTranscendenceNormal.triangularShearInvTuple`, `PaperLib.FieldTheory.AxTranscendenceNormal.triangularShear_bijective`, `PaperLib.FieldTheory.AxTranscendenceNormal.ratCubeTuple`, `PaperLib.FieldTheory.AxTranscendenceNormal.ratCubeTuple_injective`, `PaperLib.FieldTheory.AxTranscendenceNormal.ratCubeTuple_not_surjective`, `PaperLib.FieldTheory.AxTranscendenceNormal.exists_injective_not_surjective_rat`, `PaperLib.FieldTheory.AxTranscendenceNormal.squareTuple`, `PaperLib.FieldTheory.AxTranscendenceNormal.squareTuple_surjective`, `PaperLib.FieldTheory.AxTranscendenceNormal.squareTuple_not_injective`, `PaperLib.FieldTheory.AxTranscendenceNormal.exists_surjective_not_injective_algClosed_charZero`, `PaperLib.FieldTheory.AxTranscendenceNormal.exists_surjective_not_injective_complex`.

**Literature-linked results**

- *theorem, close match* — Ax–Grothendieck surjectivity and bijectivity theorem for injective polynomial endomorphisms over algebraically closed fields (affine space and Zariski-closed affine varieties). (7 declarations; Ax 1968; Grothendieck 1966)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Grothendieck 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*


### Characterizations, Transport, Roots of Unity, and Witnesses for Algebraically Closed Fields

`PaperLib.FieldTheory.IsAlgClosed.Basic.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Basic/Characterization.lean) · 52 public theorems · 1 definitions · 637 lines

This module extends `Mathlib.FieldTheory.IsAlgClosed.Basic`, `Mathlib.FieldTheory.IsSepClosed`, `TauCeti.FieldTheory.IsAlgClosed.Units`, and `PaperLib.FieldTheory.Galois.PClosedField` with:

1. **Equivalence and surjective-hom transport**: universe-polymorphic transport of `IsAlgClosed` and `IsAlgClosure` along ring equivalences, surjective ring homomorphisms, and algebra equivalences (`RingEquiv.isAlgClosed`, `RingHom.isAlgClosed_of_surjective`, `AlgEquiv.isAlgClosed`, `IsAlgClosure.of_ringEquiv`, `AlgEquiv.isAlgClosure`, and their `_iff` equivalences).
2. **Nine-way `List.TFAE`, coprime $p$-closed criterion, and integral/division-algebra rigidity**: the nine-way omnibus characterization `IsAlgClosed.tfae`, coprime $m$- and $n$-closedness (`Field.isAlgClosed_of_isPClosed_of_coprime`, `Field.isAlgClosed_iff_forall_prime_isPClosed`), and canonical isomorphism `IsAlgClosed.algEquivOfIsIntegral` onto any integral domain algebra in any universe, yielding `IsAlgClosed.isField_of_isIntegral`, `IsAlgClosed.finrank_eq_one_of_isIntegral`, `IsAlgClosed.instUniqueAlgHomOfIsIntegral`, and commutativity of algebraic division algebras (`IsAlgClosed.mul_comm_of_isAlgebraic`).
3. **Multiplicative divisibility, $\mathbb{Z}$-rootability, and roots of unity in all characteristics**: power surjectivity (`IsAlgClosed.pow_surjective`, `IsAlgClosed.units_powMonoidHom_surjective`, `IsAlgClosed.unitsRootableByInt`, `IsAlgClosed.units_zpow_surjective`), cyclotomic root counts when `(n : K) ≠ 0`, prime-characteristic `p`-power collapse (`rootsOfUnity_mul_charP_pow`, `rootsOfUnity_eq_ordCompl`), exact prime-characteristic count `ordCompl[p] n` (`IsAlgClosed.natCard_rootsOfUnity_charP`, `IsAlgClosed.natCard_rootsOfUnity_eq_iff_ne_zero`).
4. **Separating `[Nontrivial]` witnesses**: concrete witnesses on `ℂ`, `ℝ`, `ℚ`, `ZMod p`, and `SeparableClosure (RatFunc (ZMod p))`.

**Main declarations**

- `RingEquiv.isAlgClosed`, `RingEquiv.isAlgClosed_iff`, `RingHom.isAlgClosed_of_surjective`, `AlgEquiv.isAlgClosed`, `AlgEquiv.isAlgClosed_iff`, `IsAlgClosure.of_ringEquiv`, `IsAlgClosure.iff_of_ringEquiv`, `AlgEquiv.isAlgClosure`, `AlgEquiv.isAlgClosure_iff`
- `IsAlgClosed.iff_forall_degree_pos_exists_isRoot`, `IsAlgClosed.iff_forall_monic_natDegree_pos_exists_isRoot`, `IsAlgClosed.iff_forall_irreducible_degree_eq_one`, `IsAlgClosed.iff_forall_natDegree_ne_zero_eval_surjective`, `IsAlgClosed.iff_forall_isAlgebraic_bijective_algebraMap`, `IsAlgClosed.iff_forall_finiteDimensional_finrank_eq_one`, `IsAlgClosed.iff_forall_algebraicClosure_eq_bot`, `IsAlgClosed.iff_perfectField_and_isSepClosed`, `IsAlgClosed.tfae`, `Field.isAlgClosed_of_isPClosed_of_coprime`, `Field.isAlgClosed_iff_forall_prime_isPClosed`
- `IsAlgClosed.algEquivOfIsIntegral`, `IsAlgClosed.isField_of_isIntegral`, `IsAlgClosed.finrank_eq_one_of_isIntegral`, `IsAlgClosed.instUniqueAlgHomOfIsIntegral`, `IsAlgClosed.mul_comm_of_isAlgebraic`
- `IsAlgClosed.not_finite`, `IsAlgClosed.pow_surjective`, `IsAlgClosed.units_powMonoidHom_surjective`, `IsAlgClosed.unitsRootableByInt`, `IsAlgClosed.units_zpow_surjective`, `IsAlgClosed.separable_X_pow_sub_one`, `IsAlgClosed.splits_X_pow_sub_one`, `IsAlgClosed.isCyclic_rootsOfUnity`, `IsAlgClosed.natCard_rootsOfUnity`, `IsAlgClosed.exists_isPrimitiveRoot`, `IsAlgClosed.exists_isPrimitiveRoot_iff_ne_zero`, `IsAlgClosed.card_primitiveRoots`, `IsAlgClosed.natCard_isPrimitiveRoot`, `IsAlgClosed.pow_prime_pow_eq_one_iff`, `IsAlgClosed.rootsOfUnity_prime_pow_eq_bot`, `IsAlgClosed.natCard_rootsOfUnity_prime_pow`, `rootsOfUnity_mul_charP_pow`, `rootsOfUnity_eq_ordCompl`, `IsAlgClosed.natCard_rootsOfUnity_charP`, `IsAlgClosed.natCard_rootsOfUnity_eq_iff_ne_zero`
- `IsAlgClosed.complex_isAlgClosed_and_perfectField_and_isSepClosed`, `IsAlgClosed.zmod_perfectField_and_not_isSepClosed_and_not_isAlgClosed`, `IsAlgClosed.rat_perfectField_and_not_isSepClosed_and_not_isAlgClosed`, `IsAlgClosed.separableClosure_ratFunc_zmod_not_perfectField`, `IsAlgClosed.real_isPClosed_two_and_not_isAlgClosed`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Algebraic Closures, Lattice Stability, and Real-Closed Complexification

`PaperLib.FieldTheory.IsAlgClosed.Basic.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Basic/Closure.lean) · 51 public theorems · 5 definitions · 753 lines

This module extends `Mathlib.FieldTheory.IsAlgClosed.Basic`, `Mathlib.FieldTheory.IsSepClosed`, `Mathlib.FieldTheory.PurelyInseparable.PerfectClosure`, and `TauCeti.FieldTheory.RealClosure` with:

1. **Algebraic closures, five-way `IsAlgClosure.tfae`, rigidity, and separable–inseparable decomposition**: tower laws (`IsAlgClosure.tower_top`, `isAlgClosure_tower_iff`), five-way `IsAlgClosure.tfae`, range identification (`IsAlgClosure.fieldRange_algHom_eq_algebraicClosure`), bijectivity and equivalence upgrade of homomorphisms between algebraic closures (`IsAlgClosure.algHom_bijective`, `IsAlgClosure.algEquivOfAlgHom`, `IsAlgClosure.algHomEquivAlgEquiv`), perfection criteria for separable closures (`IsSepClosure.isAlgClosed_iff_perfectField`, `SeparableClosure.isAlgClosed_iff_perfectField`), separable–inseparable decomposition (`perfectClosure.isAlgClosure`, `perfectClosure.isSepClosure`, `perfectClosure.isGalois`, `separableClosure_sup_perfectClosure_eq_top`, `separableClosure_sup_perfectClosure_eq_algebraicClosure`), and automorphism restriction (`IsAlgClosure.autRestrictSeparableClosureMulEquiv`).
2. **Subfield and intermediate-field lattice stability**: root closure (`IsAlgClosed.mem_subfield_of_isRoot_map`, `IsAlgClosed.mem_intermediateField_of_isRoot_map`), stability under nonempty infima and nonempty directed suprema, minimality of `algebraicClosure F E` (`IntermediateField.isLeast_isAlgClosed_algebraicClosure`, `IntermediateField.sInf_isAlgClosed_eq_algebraicClosure`), and sharpness of `[Nonempty ι]` on `ℚ` (`IsAlgClosed.not_isAlgClosed_iInf_empty_rat`, `IsAlgClosed.not_isAlgClosed_iSup_empty_rat`).
3. **Real-closed complexification bridge**: coordinate compatibility for `QuadraticAlgebra.equivComplex`, algebraic closure of real closed fields via `QuadraticAlgebra R (-1) 0` (`IsRealClosed.isAlgClosure_quadraticAlgebra`, `IsRealClosed.algEquivComplexOfIsAlgClosure`, `IsAlgClosure.real_complex`).

**Main declarations**

- `IsAlgClosure.tower_top`, `isAlgClosure_tower_iff`, `IsAlgClosure.tfae`, `IsAlgClosure.iff_isAlgebraic_and_forall_splits`, `IsAlgClosure.iff_isAlgebraic_and_forall_monic_irreducible_splits`, `IsAlgClosure.fieldRange_algHom_eq_algebraicClosure`, `IsAlgClosure.algHom_bijective`, `IsAlgClosure.algEquivOfAlgHom`, `IsAlgClosure.algHomEquivAlgEquiv`, `IsSepClosure.isAlgClosed_iff_perfectField`, `IsSepClosure.isAlgClosure_iff_perfectField`, `SeparableClosure.isAlgClosed_iff_perfectField`, `perfectClosure.isAlgClosure`, `perfectClosure.isSepClosure`, `perfectClosure.isGalois`, `separableClosure_sup_perfectClosure_eq_top`, `separableClosure_sup_perfectClosure_eq_algebraicClosure`, `IsAlgClosure.autRestrictSeparableClosureMulEquiv`
- `IsAlgClosed.mem_subfield_of_isRoot_map`, `IsAlgClosed.mem_intermediateField_of_isRoot_map`, `IsAlgClosed.subfield_iInf`, `IsAlgClosed.subfield_sInf`, `IsAlgClosed.subfield_inf`, `IsAlgClosed.intermediateField_iInf`, `IsAlgClosed.intermediateField_sInf`, `IsAlgClosed.intermediateField_inf`, `IsAlgClosed.subfield_iSup_directed`, `IsAlgClosed.subfield_sSup_directedOn`, `IsAlgClosed.intermediateField_iSup_directed`, `IsAlgClosed.intermediateField_sSup_directedOn`, `IntermediateField.isAlgClosed_iff_forall_isAlgebraic_mem`, `IntermediateField.algebraicClosure_le_of_isAlgClosed`, `IntermediateField.isLeast_isAlgClosed_algebraicClosure`, `IntermediateField.sInf_isAlgClosed_eq_algebraicClosure`, `IsAlgClosed.not_isAlgClosed_iInf_empty_rat`, `IsAlgClosed.not_isAlgClosed_iSup_empty_rat`
- `QuadraticAlgebra.equivComplex_apply`, `QuadraticAlgebra.equivComplex_symm_apply`, `QuadraticAlgebra.re_equivComplex_symm`, `QuadraticAlgebra.im_equivComplex_symm`, `QuadraticAlgebra.equivComplex_omega`, `QuadraticAlgebra.equivComplex_symm_I`, `IsRealClosed.isAlgClosure_quadraticAlgebra`, `IsRealClosed.algEquivComplexOfIsAlgClosure`, `IsRealClosed.nonempty_algEquiv_quadraticAlgebra_of_isAlgClosure`, `IsAlgClosure.real_complex`

**Sources**: [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*


### Brauer Group Vanishing, Tsen–Wedderburn, Reduced Norm Surjectivity, and Cohomological Dimension

`PaperLib.FieldTheory.IsAlgClosed.BrauerC1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/BrauerC1.lean) · 40 public theorems · 3 definitions · 1,075 lines

Building on `Field.IsC1` (`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.QuasiAlgClosed`) and `TauCeti.Algebra.reducedNorm` (`PaperLib.Algebra.CentralSimple.ReducedCharpoly`), this module develops the Galois-cohomological, Brauer-group, division-algebra, and reduced-norm consequences of the $C_1$ property, proved unconditionally under standard Lean axioms:

1. **Norm surjectivity and polynomial Tsen theorem**: `Algebra.norm`, `TauCeti.Algebra.normUnits`, and `TauCeti.normGroup K L = ⊤` for arbitrary finite field extensions `L / K` of a $C_1$ field (without separability hypotheses), together with the polynomial Tsen theorem over `k[X]`.
2. **Degree-two Galois cohomology vanishing**: `H²(Gal(L/K), Lˣ) = 0` for every finite or profinite Galois extension `L / K` of a $C_1$ field `K`, hence `H²(G_K, (Kˢ)ˣ) = 0` in both the explicit model and Mathlib's `continuousCohomology`.
3. **Tsen–Wedderburn and Brauer vanishing**: every finite-dimensional central simple algebra over a $C_1$ field splits over `K`, has Schur index `1`, and is isomorphic to `M_n(K)`; `BrauerGroup K` is trivial in all universes; every finite-dimensional central division `K`-algebra is canonically isomorphic to `K` (`PaperLib.Field.IsC1.baseFieldAlgEquiv`); and every finite-dimensional division `K`-algebra (not assumed central) is commutative (`PaperLib.Field.IsC1.isMulCommutative_of_divisionRing`).
4. **Reduced-norm polynomiality and $C_1$ surjectivity**: in any `K`-basis, the reduced norm `TauCeti.Algebra.reducedNorm K A` is a homogeneous polynomial of degree `TauCeti.Algebra.deg K A` (`PaperLib.Algebra.exists_homogeneous_mvPolynomial_reducedNorm`), and over a $C_1$ field both `reducedNorm` and `reducedNormUnits` are surjective (contrasted with Hamilton's quaternions `ℍ[ℝ]`).
5. **Serre's theorem on cohomological dimension**: `cd_ℓ(G_K) ≤ 1` for every prime `ℓ` invertible in a $C_1$ field `K`, hence `cd(G_K) ≤ 1` in characteristic zero and for `RatFunc k` over any algebraically closed field `k` of characteristic zero.

**Main definitions**

- `PaperLib.Field.IsC1.baseFieldAlgEquiv`: canonical `K`-algebra equivalence `D ≃ₐ[K] K` for a finite-dimensional central division algebra `D` over a $C_1$ field `K`.

**Main results**

- `PaperLib.Field.IsC1.surjective_norm`, `PaperLib.Field.IsC1.surjective_normUnits`, `PaperLib.Field.IsC1.normGroup_eq_top`, `PaperLib.Polynomial.exists_ne_zero_eval_eq_zero_of_isHomogeneous`: norm surjectivity and the polynomial Tsen theorem.
- `PaperLib.Field.IsC1.subsingleton_H2_additive_units_of_isCyclic`, `PaperLib.Field.IsC1.subsingleton_H2_additive_units_of_isPGroup`, `PaperLib.Field.IsC1.subsingleton_H2_additive_units_of_finiteDimensional`, `PaperLib.Field.IsC1.subsingleton_H2_additive_units`, `PaperLib.Field.IsC1.subsingleton_H2_unitsCoeff`, `PaperLib.Field.IsC1.isZero_continuousCohomology_two_unitsCoeff`: degree-two Galois cohomology vanishing.
- `PaperLib.Field.IsC1.isSplittingField_self`, `PaperLib.Field.IsC1.subsingleton_brauerGroup`, `PaperLib.Field.IsC1.nonempty_algEquiv_baseField`, `PaperLib.Algebra.deg_eq_one_of_isC1_of_divisionRing`, `PaperLib.Field.IsC1.finrank_eq_one_of_centralDivisionRing`, `PaperLib.Field.IsC1.algebraMap_surjective_of_centralDivisionRing`, `PaperLib.Field.IsC1.center_eq_top_of_divisionRing`, `PaperLib.Field.IsC1.subring_center_eq_top_of_divisionRing`, `PaperLib.Field.IsC1.mul_comm_of_divisionRing`, `PaperLib.Field.IsC1.isMulCommutative_of_divisionRing`, `PaperLib.IsSimpleRing.exists_algEquiv_matrix_of_isC1`, `PaperLib.Algebra.index_eq_one_of_isC1`, `PaperLib.CSA.isBrauerTrivial`, `PaperLib.IsAlgClosed.subsingleton_brauerGroup_ratFunc`, `PaperLib.IsAlgClosed.subsingleton_brauerGroup_of_trdeg_le_one`: Brauer vanishing and Tsen–Wedderburn structure theorems.
- `PaperLib.Algebra.exists_homogeneous_mvPolynomial_reducedNorm`, `PaperLib.Field.IsC1.nonempty_algEquiv_matrix_deg`, `PaperLib.Field.IsC1.surjective_reducedNorm`, `PaperLib.Field.IsC1.surjective_reducedNormUnits`, `PaperLib.Algebra.not_surjective_reducedNorm_quaternion_real`: reduced-norm polynomiality, $C_1$ surjectivity, and real quaternionic contrast.
- `PaperLib.Field.IsC1.cohomologicalDimensionAt_absoluteGaloisGroup_le_one`, `PaperLib.Field.IsC1.cohomologicalDimensionAt_fieldAbsoluteGaloisGroup_le_one`, `PaperLib.Field.IsC1.cohomologicalDimension_absoluteGaloisGroup_le_one_of_charZero`, `PaperLib.IsAlgClosed.cohomologicalDimension_absoluteGaloisGroup_ratFunc_le_one_of_charZero`, `PaperLib.RatFunc.subsingleton_brauerGroup_algebraicClosure_rat`, `PaperLib.RatFunc.cohomologicalDimension_absoluteGaloisGroup_algebraicClosure_rat_le_one`, `PaperLib.Real.not_isC1_and_nontrivial_brauerGroup`: Serre's cohomological dimension bound and concrete witnesses.

**Sources**: Serre 1968, *Corps locaux*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*


### Complete Archimedean Characterization and Endomorphisms of the Complex Field

`PaperLib.FieldTheory.IsAlgClosed.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Complex.lean) · 49 public theorems · 5 definitions · 969 lines

This module formalizes the analytic-topological and Steinitz-cardinal characterizations of `ℂ`, together with Darboux–Ostrowski rigidity of continuous complex endomorphisms and the existence of nonsurjective self-embeddings and discontinuous automorphisms:

1. **Archimedean normed fields**: `NormedField.IsArchimedean F` (`∃ n : ℕ, 1 < ‖(n : F)‖`) holds iff `norm : F → ℝ` fails `IsNonarchimedean` (`NormedField.isArchimedean_iff_not_isNonarchimedean`), forces `CharZero F` (`NormedField.IsArchimedean.charZero`), and separates `ℝ`, `ℂ`, `ℚ` from every `ℚ_[p]` (`NormedField.not_isArchimedean_padic`).
2. **Ostrowski–Gelfand–Mazur classification**: for any complete archimedean normed field `F`, Ostrowski's theorem on `ℚ` yields a unique `c = NormedField.archimedeanExponent F ∈ (0, 1]` (`Real.logb 2 ‖(2 : F)‖`) with `‖(q : F)‖ = |(q : ℝ)| ^ c`, and uniform extension yields a unique continuous `NormedField.realRingHom F : ℝ →+* F` with `‖φ r‖ = |r| ^ c`. A clopen quadratic-minimum argument proves `Algebra.IsAlgebraic ℝ F`, classifying `F` up to homeomorphic ring isomorphism and `c`-power norm law as `ℝ` or `ℂ` (`NormedField.ostrowski_archimedean`, `NormedField.isAlgClosed_iff_nonempty_ringEquiv_complex_of_isArchimedean`).
3. **Steinitz self-embeddings and Darboux–Ostrowski rigidity on `ℂ`**: `K ≃+* ℂ` exists iff `CharZero K`, `IsAlgClosed K`, and `#K = Cardinal.lift.{u} Cardinal.continuum` (`Complex.nonempty_ringEquiv_iff`), yielding `AlgebraicClosure (RatFunc ℂ) ≃+* ℂ` and nonsurjective endomorphisms `ℂ →+* ℂ` (`Complex.exists_ringHom_not_surjective`). Continuity, being `RingHom.id ℂ` or `starRingEnd ℂ`, preserving `ℝ`, preserving norms, and boundedness on a nonempty open disk are equivalent (`Complex.continuous_ringHom_tfae`), while transcendental lifting yields wild automorphisms (`Complex.exists_ringEquiv_not_continuous`).

**Main declarations**

- `NormedField.IsArchimedean`, `NormedField.isArchimedean_def`, `NormedField.isArchimedean_iff`, `NormedField.not_isArchimedean_iff`, `NormedField.isArchimedean_iff_of_ringEquiv_of_norm_rpow`, `NormedField.instIsArchimedeanReal`, `NormedField.instIsArchimedeanComplex`, `NormedField.instIsArchimedeanRat`, `NormedField.not_isArchimedean_padic`, `NormedField.not_isArchimedean_padic_two`: archimedean normed fields and `p`-adic separation.
- `NormedField.isArchimedean_iff_not_isNonarchimedean`, `NormedField.not_isArchimedean_iff_isNonarchimedean`, `NormedField.isArchimedean_iff_not_isUltrametricDist`, `NormedField.IsArchimedean.charZero`, `NormedField.IsArchimedean.one_lt_norm_natCast`, `NormedField.IsArchimedean.one_lt_norm_two`: equivalence with failure of `IsNonarchimedean`, characteristic zero, and growth on `ℕ`.
- `NormedField.archimedeanExponent`, `NormedField.archimedeanExponent_def`, `NormedField.archimedeanExponent_mem_Ioc`, `NormedField.norm_ratCast_eq_rpow`, `NormedField.existsUnique_archimedean_exponent`, `NormedField.realRingHom`, `NormedField.continuous_realRingHom`, `NormedField.norm_realRingHom`, `NormedField.eq_realRingHom_of_continuous`, `NormedField.existsUnique_continuous_ringHom_real`: Ostrowski exponent and continuous `ℝ →+* F`.
- `Real.instSubsingletonRingEquiv`, `NormedField.norm_eq_rpow_of_ringEquiv_real`, `NormedField.isHomeomorph_of_ringEquiv_real`, `NormedField.ostrowski_archimedean_of_isAlgClosed`, `NormedField.ostrowski_archimedean_of_not_isAlgClosed`, `NormedField.ostrowski_archimedean`, `NormedField.isAlgClosed_iff_nonempty_ringEquiv_complex_of_isArchimedean`, `NormedField.isAlgClosed_iff_exists_isHomeomorph_ringEquiv_complex_of_isArchimedean`: Ostrowski–Gelfand–Mazur classification of complete archimedean normed fields.
- `Complex.nonempty_ringEquiv_iff`, `Complex.nonempty_ringEquiv_algebraicClosure_ratFunc`, `Complex.exists_ringHom_not_surjective`, `Complex.mapsTo_range_ofReal_iff`, `Complex.continuous_ringHom_tfae`, `Complex.continuous_ringHom_iff_eq_id_or_conj`, `Complex.continuous_ringHom_iff_mapsTo_range_ofReal`, `Complex.continuous_ringHom_iff_forall_ofReal`, `Complex.continuous_ringHom_iff_norm_eq`, `Complex.continuous_ringHom_iff_exists_isBounded_image_ball`, `Complex.not_isBounded_image_ball_of_not_continuous`, `Complex.exists_ringEquiv_not_continuous`, `Complex.exists_ringEquiv_not_isBounded_image_ball`: Steinitz classification, self-embeddings, Darboux–Ostrowski rigidity, and wild automorphisms of `ℂ`.

**Sources**: [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x) · ψ(x) = ψ(xy)*; [Yale 1966](https://doi.org/10.1080/0025570x.1966.11975699), *Automorphisms of the Complex Numbers*; [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Serre 1968, *Corps locaux*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Affine Constructible Sets, Chevalley's Image Theorem, and Univariate Dichotomy

`PaperLib.FieldTheory.IsAlgClosed.Constructible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Constructible.lean) · 44 public theorems · 6 definitions · 1,063 lines

Building on `PaperLib.FieldTheory.IsAlgClosed.QuantifierElimination`, this module develops the Boolean subalgebra `MvPolynomial.constructibleBooleanSubalgebra C σ` of $C$-constructible subsets of affine space `σ → K`, proves its locally closed disjunctive normal form over integral domains and its exact coincidence with `Set.IsQFDefinable Language.ring` over arbitrary commutative rings and with `Set.Definable Language.ring` over algebraically closed fields, derives Chevalley's constructible image theorem and coordinate-projection stability, establishes the univariate finite/cofinite dichotomy, and exhibits separating witnesses over `ℝ` and `ℂ`.

**Main declarations**

- `MvPolynomial.constructibleBooleanSubalgebra`, `MvPolynomial.IsConstructibleOver`, `MvPolynomial.isAffineConstructible_iff_isConstructibleOver_univ`, `MvPolynomial.isConstructibleOver_iff_exists_locallyClosed_dnf`.
- `FirstOrder.Field.isQFDefinable_iff_isConstructibleOver`, `IsAlgClosed.definable_iff_isQFDefinable`, `IsAlgClosed.definable_iff_isConstructibleOver`, `IsAlgClosed.definable_isQFDefinable_isConstructibleOver_tfae`.
- `MvPolynomial.IsConstructibleOver.image_polynomialMap`, `MvPolynomial.IsAffineConstructible.image_polynomialMap`, `MvPolynomial.IsConstructibleOver.image_sumInl`, `MvPolynomial.isAffineConstructible_unit_iff_finite_or_cofinite`, `IsAlgClosed.definable₁_univ_iff_isAffineConstructible_unit`, `IsAlgClosed.definable₁_univ_iff_finite_or_cofinite`.
- `Set.IsQFDefinable.ax_grothendieck_of_isAlgClosed`, `FirstOrder.Field.real_not_hasQuantifierElimination`, `FirstOrder.Field.rat_not_hasQuantifierElimination`, `FirstOrder.Field.field_not_hasQuantifierElimination`, `FirstOrder.Field.fieldOfChar_zero_not_hasQuantifierElimination`, `FirstOrder.Field.ratFunc_zmod_not_hasQuantifierElimination`, `FirstOrder.Field.separableClosure_ratFunc_zmod_not_hasQuantifierElimination`, `FirstOrder.Field.fieldOfChar_prime_not_isModelComplete`, `FirstOrder.Field.fieldOfChar_prime_not_hasQuantifierElimination`, `FirstOrder.Field.complex_hasQuantifierElimination`, `FirstOrder.Field.complex_im_eq_zero_not_definable₁`.

**Sources**: [Grothendieck & Dieudonné 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Curve-Bounded Endomorphisms of the Complex Field

`PaperLib.FieldTheory.IsAlgClosed.CurveEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/CurveEndomorphism.lean) · 12 public theorems · 0 definitions · 293 lines

This module strengthens Darboux–Ostrowski rigidity (`Complex.continuous_ringHom_tfae` in `PaperLib.FieldTheory.IsAlgClosed.Complex`) using the Simon–Taylor difference-interior theorem and four-side strip loop separation (`PaperLib.Topology.JordanCurve.DifferenceInterior`): any ring endomorphism `σ : ℂ →+* ℂ` that is bounded on a non-constant continuous path trace, on a non-constant continuous curve `r '' Set.Icc a b`, or on a compact connected set `K ⊆ ℂ` with nonempty bounded complementary region `(TauCeti.filledHull K \ K).Nonempty` is automatically continuous and therefore equal to `RingHom.id ℂ` or `starRingEnd ℂ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Complex.continuous_of_ringHom_isBounded_image_range_path`, `Complex.eq_id_or_conj_of_ringHom_isBounded_image_range_path`: continuity and `id`/`conj` rigidity for ring endomorphisms bounded on the range of any non-constant path in `ℂ`.
- `Complex.continuous_of_ringHom_isBounded_image_Icc`, `Complex.eq_id_or_conj_of_ringHom_isBounded_image_Icc`, `Complex.continuous_of_ringHom_exists_norm_le_Icc`, `Complex.eq_id_or_conj_of_ringHom_exists_norm_le_Icc`: continuity and `id`/`conj` rigidity for ring endomorphisms bounded on the image of a nontrivial continuous curve on `Set.Icc a b`.
- `Complex.continuous_of_ringHom_isBounded_image_of_nonempty_filledHull_sdiff`, `Complex.eq_id_or_conj_of_ringHom_isBounded_image_of_nonempty_filledHull_sdiff`: continuity and `id`/`conj` rigidity for ring endomorphisms bounded on any planar continuum with nonempty bounded complementary region.
- `Complex.isBounded_conj_image_semicircle`, `Complex.eq_id_or_conj_of_isBounded_semicircle`: positive semicircle witnesses on `t ↦ Complex.exp ((t : ℂ) * Complex.I)` (`0 ≤ t ≤ π`).
- `Complex.exists_ringHom_isBounded_image_refl_not_continuous`, `Complex.exists_addMonoidHom_isBounded_unitInterval_unitSphere_not_mul`: sharpness witnesses showing neither nontriviality of the curve range nor multiplicativity can be omitted.

**Sources**: [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x) · ψ(x) = ψ(xy)*; [Yale 1966](https://doi.org/10.1080/0025570x.1966.11975699), *Automorphisms of the Complex Numbers*


### Hypersurface Nullstellensatz Factorization and Rational Order

`PaperLib.FieldTheory.IsAlgClosed.HypersurfaceOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/HypersurfaceOrder.lean) · 20 public theorems · 0 definitions · 623 lines

This module develops Nullstellensatz-driven UFD factorization for multivariate polynomials nonvanishing off an irreducible hypersurface over an algebraically closed field `K`, the resulting `Z(R)`-adic order representation for rational functions `P / Q`, homogeneous scaling and degree relations, and separating witnesses for both irreducibility and algebraic closedness.

**Main declarations**

- `MvPolynomial.exists_eval_ne_zero_of_ne_zero`, `MvPolynomial.eq_zero_of_forall_eval_eq_zero_of_isAlgClosed`, `MvPolynomial.funext_eval`, `MvPolynomial.dvd_pow_of_forall_eval_eq_zero`, `MvPolynomial.dvd_of_prime_of_forall_eval_eq_zero`.
- `MvPolynomial.eq_C_mul_pow_of_irreducible_of_forall_eval_ne_zero`, `MvPolynomial.eq_C_mul_pow_of_irreducible_of_zeroLocus_subset`, `MvPolynomial.existsUnique_C_mul_pow_iff_forall_eval_ne_zero`, `MvPolynomial.existsUnique_C_mul_pow_iff_zeroLocus_subset`.
- `MvPolynomial.existsUnique_zpow_of_irreducible_of_forall_eval_ne_zero`, `MvPolynomial.eq_C_mul_mul_pow_of_zpow_nonneg`, `MvPolynomial.eq_C_mul_mul_pow_of_zpow_nonpos`, `MvPolynomial.eq_C_mul_of_zpow_eq_zero`.
- `MvPolynomial.zpow_mul_totalDegree_eq_of_isHomogeneous`, `MvPolynomial.zpow_mul_deg_eq_of_isHomogeneous`, `MvPolynomial.zpow_eq_zero_iff_eq_of_isHomogeneous`.
- `MvPolynomial.irreducible_X_zero_sub_X_one`, `MvPolynomial.exists_hypersurface_order_witness`, `MvPolynomial.reducible_hypersurface_not_eq_C_mul_pow`, `MvPolynomial.real_hypersurface_not_eq_C_mul_pow`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Model-Theoretic Lefschetz Transfer, Finite-Field Periodicity, and Ax–Grothendieck Bijection

`PaperLib.FieldTheory.IsAlgClosed.LefschetzAxGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/LefschetzAxGrothendieck.lean) · 43 public theorems · 3 definitions · 1,325 lines

This module unifies first-order model-theoretic Lefschetz transfer for algebraically closed fields, Steinitz–Ax ultraproduct transfer, finite-field pigeonhole periodicity in positive characteristic, the Ax–Grothendieck theorem for affine spaces and closed affine varieties, and sharp separating witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`acfLefschetz_charZeroFinitePrime_transfer`, `acfLefschetz_acfZero_iff_complex`, `acfLefschetz_complex_iff_forall_charZero`, `acfLefschetz_complex_iff_eventually_acfPrime`, `acfLefschetz_complex_iff_eventually_algClosureZMod`, `acfLefschetz_complex_iff_finite_not_acfPrime`, `acfLefschetz_complex_iff_infinite_acfPrime`, `acfLefschetz_eventually_prime_iff_infinite_prime`, `acfLefschetz_exists_transfer`, `acfLefschetz_exists_charZero_iff_acfZero`, `acfLefschetz_forall_prime_transfer`, `intMvPolyTerm`, `intMvPolyTerm_def`, `realize_intMvPolyTerm`, `polySystemExistSentence`, `polySystemExistSentence_def`, `realize_polySystemExistSentence`, `steinitzAx_ultraproduct_sentence_iff`, `steinitzAx_ultraproduct_field_iso_complex`, `realize_polySystemExistSentence_iff_ideal_ne_top`, `acfZero_models_polySystem_iff_complex`, `polySystem_acfLefschetz_ultraproduct_tfae`, `locallyClosedVariety_nonempty_lefschetz_tfae`, `finiteField_injOn_bijOn_and_periodic`, `algClosureZMod_injOn_eventually_periodic`, `algClosureZMod_injOn_bijOn`, `algClosureZMod_injOn_periodic`, `axGrothendieck_fin_setOf_bijOn`, `axGrothendieck_zeroLocus_bijOn`, `axGrothendieck_injectivePolyMap_surjective`, `axGrothendieck_injectivePolyMap_bijective`, `axGrothendieck_fin_bijective`, `complex_axGrothendieck_bijective`, `complex_axGrothendieck_zeroLocus_bijOn`, `axGrothendieck_algHom_pointMap_bijective`, `axGrothendieck_algEnd_injective_of_pointMap_injective`, `axGrothendieck_algEnd_zeroLocus_bijOn`, `rat_cube_injective_not_surjective`, `ratFunc_frobenius_injective_not_surjective`, `ratFunc_zmod_frobenius_injective_not_surjective` …

**Literature-linked results**

- *theorem, close match* — First-order Lefschetz transfer principle for ACF across characteristic zero and sufficiently large prime characteristics, together with ultraproduct transfer. (4 declarations; Marker 2002; Tent & Ziegler 2012)
- *theorem, close match* — Ax–Grothendieck theorem: every injective polynomial self-map of affine space or a closed affine variety over an algebraically closed field is surjective. (5 declarations; Ax 1968; Grothendieck 1966)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Grothendieck 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*


### Affine Nullstellensatz, Zariski Topology, Maximal Spectrum, and Zero-Dimensional Quotients

`PaperLib.FieldTheory.IsAlgClosed.Nullstellensatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Nullstellensatz.lean) · 58 public theorems · 5 definitions · 1,117 lines

This module develops Hilbert's affine Nullstellensatz, the Zariski topology, the maximal-spectrum bijection, irreducible decompositions, and zero-dimensional quotient point counts on `σ → K` over a field extension `K / k`, building on `Mathlib.RingTheory.Nullstellensatz`, `TauCeti.RingTheory.Nullstellensatz`, `TauCeti.RingTheory.MvPolynomial.ZariskiClosure`, and `PaperLib.RingTheory.Jacobian.ZariskiTangent`.

**Main declarations**

- `MvPolynomial.mem_radical_iff_one_mem_map_rename_some_sup`, `MvPolynomial.zeroLocus_nonempty_iff`, `MvPolynomial.mem_radical_iff_forall_aeval_eq_zero`, `MvPolynomial.mem_radical_iff_forall_eval_eq_zero`, `MvPolynomial.mem_radical_iff_zeroLocus_map_rename_some_sup_eq_empty`, `MvPolynomial.exists_aeval_eq_zero_iff_one_notMem_span`, `MvPolynomial.forall_exists_aeval_ne_zero_iff_one_mem_span`, `MvPolynomial.not_exists_aeval_eq_zero_iff_exists_linearCombination_eq_one`, `MvPolynomial.forall_exists_eval_ne_zero_iff_exists_finset_sum_eq_one`, `IsAlgClosed.iff_forall_zeroLocus_nonempty_fin_one`, `IsAlgClosed.iff_forall_zeroLocus_nonempty`.
- `MvPolynomial.vanishingIdeal_singleton_eq_ker_eval`, `MvPolynomial.vanishingIdeal_singleton_eq_span`, `MvPolynomial.vanishingIdeal_singleton_injective`, `MvPolynomial.maximalSpectrumEquiv`, `MvPolynomial.maximalSpectrumEquiv_apply_asIdeal`, `MvPolynomial.maximalSpectrumEquiv_apply_asIdeal_eq_span`, `MvPolynomial.vanishingIdeal_singleton_maximalSpectrumEquiv_symm`, `MvPolynomial.maximalSpectrumEquiv_symm_apply_eq_iff`, `MvPolynomial.zeroLocus_asIdeal_eq_singleton`, `MvPolynomial.mem_asIdeal_iff_eval_symm_eq_zero`, `MvPolynomial.X_sub_C_mem_asIdeal_iff` (reusing `zeroLocus_vanishingIdeal_singleton` from `PaperLib.RingTheory.Nullstellensatz.Rabinowitsch`).
- `MvPolynomial.vanishingIdeal_iUnion`, `MvPolynomial.vanishingIdeal_zeroLocus_vanishingIdeal`, `MvPolynomial.zeroLocus_vanishingIdeal_union`, `MvPolynomial.zeroLocus_eq_biUnion_minimalPrimes` (reusing `zeroLocus_{sup,iSup,sSup,inf,mul}`, `vanishingIdeal_union`, and `zariskiClosure_union` from `PaperLib.Geometry.RealAlgebraic.AlgebraicSet`, and `zeroLocus_{pow,radical}`, `vanishingIdeal_isRadical`, and `zeroLocus_vanishingIdeal_zeroLocus` from `PaperLib.RingTheory.Nullstellensatz.Rabinowitsch`).
- `MvPolynomial.relZariskiTopology`, `MvPolynomial.isClosed_relZariskiTopology_iff`, `MvPolynomial.isClosed_zeroLocus_relZariskiTopology`, `MvPolynomial.isClosed_relZariskiTopology_iff_exists_zeroLocus`, `MvPolynomial.isOpen_relZariskiTopology_iff`, `MvPolynomial.closure_relZariskiTopology_eq`, `MvPolynomial.isClosed_relZariskiTopology_iff_isClosed_zariskiClosure`, `MvPolynomial.closure_relZariskiTopology_eq_zariskiClosure`, `MvPolynomial.dense_relZariskiTopology_iff_zariskiClosure_eq_univ`, `MvPolynomial.isIrreducible_relZariskiTopology_iff_isPrime_vanishingIdeal`.
- `MvPolynomial.finite_minimalPrimes`, `MvPolynomial.radical_le_radical_iff_zeroLocus_subset`, `MvPolynomial.radical_eq_radical_iff_zeroLocus_eq`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_self_iff`, `MvPolynomial.zeroLocus_eq_univ_iff_eq_bot`, `MvPolynomial.radicalIdealOrderIsoZariskiClosed`, `MvPolynomial.radicalIdealOrderIsoZariskiClosed_apply`, `MvPolynomial.radicalIdealOrderIsoZariskiClosed_symm_apply`, `MvPolynomial.coe_ofDual_radicalIdealOrderIsoZariskiClosed_apply`, `MvPolynomial.coe_radicalIdealOrderIsoZariskiClosed_symm_apply`, `MvPolynomial.isIrreducible_zeroLocus_iff_isPrime_radical`, `MvPolynomial.IsPrime.isIrreducible_zeroLocus`, `MvPolynomial.isClosed_and_isIrreducible_zeroLocus_of_mem_minimalPrimes`.
- `MvPolynomial.zeroLocusEquivAlgHom`, `MvPolynomial.zeroLocusEquivAlgHom_apply_coe`, `MvPolynomial.zeroLocusEquivAlgHom_symm_comp_mkₐ`, `MvPolynomial.zeroLocusEquivAlgHom_symm_apply_mk`, `MvPolynomial.finite_zeroLocus_of_finiteDimensional`, `MvPolynomial.ncard_zeroLocus_le_finrank`, `MvPolynomial.IsMaximal.finiteDimensional_quotient`, `MvPolynomial.finiteDimensional_quotient_iff_finite_zeroLocus`, `MvPolynomial.ncard_zeroLocus_eq_finrank_of_isRadical`.
- `MvPolynomial.not_isClosed_relZariskiTopology_coord_ne_zero`, `MvPolynomial.complex_fin2_radical_zeroLocus_ncard_eq_finrank`, `MvPolynomial.complex_fin1_sq_zeroLocus_ncard_lt_finrank`, `MvPolynomial.real_sum_sq_add_one_zeroLocus_empty`.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to Commutative Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*


### Projective Nullstellensatz, Krull-Height Criterion, and Homogeneous Intersections

`PaperLib.FieldTheory.IsAlgClosed.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Projective.lean) · 21 public theorems · 0 definitions · 480 lines

This module develops the homogeneous (projective) Nullstellensatz, the Krull-height criterion for nontrivial affine cone zeros, and the projective hypersurface intersection theorem over algebraically closed fields, building on `PaperLib.FieldTheory.IsAlgClosed.Nullstellensatz`, `Mathlib.RingTheory.MvPolynomial.Ideal`, `TauCeti.RingTheory.MvPolynomial.Ideal`, and `TauCeti.RingTheory.KrullDimension.FiniteType`.

**Main declarations**

- `MvPolynomial.mem_idealOfVars_iff_eval_zero`, `MvPolynomial.toIdeal_irrelevant_homogeneousSubmodule`, `MvPolynomial.isHomogeneous_idealOfVars`, `MvPolynomial.zeroLocus_idealOfVars`, `MvPolynomial.vanishingIdeal_singleton_zero`, `MvPolynomial.smul_mem_zeroLocus_of_isHomogeneous`, `MvPolynomial.le_idealOfVars_iff_ne_top_of_isHomogeneous`, `MvPolynomial.zero_mem_zeroLocus_iff_ne_top_of_isHomogeneous`.
- `MvPolynomial.projective_nullstellensatz_tfae`, `MvPolynomial.zeroLocus_eq_singleton_zero_iff_radical_eq_idealOfVars`, `MvPolynomial.exists_ne_zero_mem_zeroLocus_iff_not_le_radical`, `MvPolynomial.zeroLocus_eq_singleton_zero_iff_forall_exists_X_pow_mem`, `MvPolynomial.vanishingIdeal_zeroLocus_sdiff_zero_eq_radical`, `MvPolynomial.mem_radical_iff_forall_ne_zero_zeroLocus`, `MvPolynomial.exists_ne_zero_mem_zeroLocus_iff_radical_ne_idealOfVars`.
- `MvPolynomial.exists_ne_zero_mem_zeroLocus_of_height_lt_natCard`, `MvPolynomial.exists_ne_zero_mem_zeroLocus_of_height_lt`, `IsAlgClosed.exists_aeval_eq_zero_of_isHomogeneous_of_card_lt`, `IsAlgClosed.exists_eval_eq_zero_of_isHomogeneous_of_card_lt`.
- `MvPolynomial.zeroLocus_real_sum_two_sq_eq_singleton_zero`, `MvPolynomial.complex_sum_sq_has_nonzero_zero_and_real_only_zero`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Quantifier Elimination and Model Completeness for Algebraically Closed Fields

`PaperLib.FieldTheory.IsAlgClosed.QuantifierElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/QuantifierElimination.lean) · 19 public theorems · 10 definitions · 686 lines

This module establishes the characteristic-free first-order theory `FirstOrder.Language.Theory.algClosedField` ($T_{\mathrm{ACF}}$) in `FirstOrder.Language.ring`, Hilbert's Nullstellensatz existential transfer across algebraically closed extensions, Tarski's quantifier elimination and Robinson's model completeness for `Theory.algClosedField` and every fixed-characteristic theory `Theory.ACF p`, structure-level quantifier elimination and elementary ring homomorphisms for algebraically closed fields, and partial elementarity over common subrings.

**Main declarations**

- `FirstOrder.Language.Theory.algClosedField`, `FirstOrder.Field.models_algClosedField_iff`, `FirstOrder.Field.fieldOfModelAlgClosedField`, `FirstOrder.Field.isAlgClosed_of_model_algClosedField`, `FirstOrder.Language.Theory.algClosedField_subset_ACF`.
- `MvPolynomial.exists_aeval_eq_zero_and_ne_zero_iff_notMem_radical`, `MvPolynomial.exists_aeval_eq_zero_and_ne_zero_iff`, `FirstOrder.Ring.embeddingOfRingHom`, `FirstOrder.Ring.mvPolynomialOfTerm`, `IsAlgClosed.elementaryEmbeddingOfRingHom`, `IsAlgClosed.realize_formula_of_subring_injective`.
- `FirstOrder.Language.BoundedFormula.IsQF.mapTermRelEquiv`, `FirstOrder.Field.algClosedField_hasQuantifierElimination`, `FirstOrder.Field.algClosedField_isModelComplete`, `FirstOrder.Field.ACF_hasQuantifierElimination`, `FirstOrder.Field.ACF_isModelComplete`, `IsAlgClosed.hasQuantifierElimination`.

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Lang's $C_r$ and Strong $C_r$ Hierarchy, Lang–Nagata Multi-Form Theorem, and Algebraic Permanence

`PaperLib.FieldTheory.IsAlgClosed.QuasiAlgClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/QuasiAlgClosed.lean) · 53 public theorems · 4 definitions · 999 lines

This module develops Lang's Diophantine dimension hierarchy (`Field.IsCr` and `Field.IsStrongCr`) on top of `Field.IsC1` from `PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.QuasiAlgClosed`:

1. **Definitions, bridges, and invariance**: `Field.IsCr r K` (single homogeneous form of degree `d > 0` in `n > d ^ r` variables) and `Field.IsStrongCr r K` (finite systems in `n > ∑ j, d j ^ r` variables), monotonicity in `r`, level-`0` equivalence with `IsAlgClosed`, level-`1` equivalence with `Field.IsC1`, ring/algebra equivalence invariance, and finite-index invariance across arbitrary finite types.
2. **Chevalley–Warning for systems**: every finite field is strongly $C_1$ (`Field.IsStrongCr.of_finite`).
3. **Semireal obstructions and Artin–Schreier rigidity**: in every $C_1$ field `-1` is a sum of two squares, no semireal, strictly ordered, or real-closed field is $C_r$ for any `r` (in particular `ℝ` and `ℚ`), and any $C_1$ field of finite codimension inside an algebraically closed field is already algebraically closed.
4. **Normic forms and the Lang–Nagata multi-form theorem**: coefficientwise linear pushforward `MvPolynomial.mapLinear`, left-multiplication matrix `MvPolynomial.leftMulMatrix`, iterated anisotropic normic forms over non-algebraically-closed fields, and the Lang–Nagata equivalence between `Field.IsCr r K` and common nontrivial zeros for equal-degree systems of `s` forms in `n > s * d ^ r` variables (`Field.IsCr.exists_common_ne_zero_eval_eq_zero`, `Field.isCr_iff_multiform`).
5. **Lang's algebraic permanence**: algebraic extensions preserve both `Field.IsCr r` (via Lang–Nagata) and `Field.IsStrongCr r` (via Weil restriction along a finite basis).

**Main declarations**

- `MvPolynomial.IsHomogeneous.eval_zero`, `Field.IsCr`, `Field.isCr_iff`, `Field.IsStrongCr`, `Field.isStrongCr_iff`, `Field.IsStrongCr.isCr`, `Field.instIsCrOfIsStrongCr`.
- `Field.IsCr.mono`, `Field.IsStrongCr.mono`, `Field.isStrongCr_zero_iff_isAlgClosed`, `Field.isCr_zero_iff_isAlgClosed`, `Field.instIsStrongCrOfIsAlgClosed`, `Field.isCr_one_iff_isC1`, `Field.IsCr.isC1`, `Field.instIsCrOneOfIsC1`.
- `RingEquiv.isCr`, `RingEquiv.isCr_iff`, `AlgEquiv.isCr`, `AlgEquiv.isCr_iff`, `RingEquiv.isStrongCr`, `RingEquiv.isStrongCr_iff`, `AlgEquiv.isStrongCr`, `AlgEquiv.isStrongCr_iff`.
- `Field.IsCr.exists_ne_zero_eval_eq_zero_of_fintype`, `Field.isCr_iff_forall_fintype`, `Field.IsC1.exists_ne_zero_eval_eq_zero_of_fintype`, `Field.isC1_iff_forall_fintype`, `Field.IsStrongCr.exists_ne_zero_eval_eq_zero_of_fintype`, `Field.isStrongCr_iff_forall_fintype`.
- `Field.IsStrongCr.of_finite`, `Field.instIsStrongCrOneOfFinite`.
- `Field.IsC1.exists_sq_add_sq_eq_neg_one`, `Field.not_isCr_of_isSemireal`, `Field.not_isCr_of_isStrictOrderedRing`, `Field.not_isCr_of_isRealClosed`, `Field.IsC1.not_isSemireal`, `Field.IsC1.not_isRealClosed`, `Real.not_isCr`, `Rat.not_isCr`, `Field.IsC1.finrank_eq_one_of_isAlgClosed`, `Field.IsC1.isAlgClosed_of_finiteDimensional`.
- `MvPolynomial.mapLinear`, `MvPolynomial.leftMulMatrix`, `MvPolynomial.det_isHomogeneous_of_entries`, `MvPolynomial.IsHomogeneous.det_leftMulMatrix`, `MvPolynomial.eval_det_leftMulMatrix`, `IsAlgClosed.exists_anisotropic_pow_of_not_isAlgClosed`.
- `Field.IsCr.exists_common_ne_zero_eval_eq_zero`, `Field.isCr_iff_multiform`.
- `Field.IsCr.of_finiteDimensional`, `Field.IsCr.of_isAlgebraic`, `Field.IsStrongCr.of_finiteDimensional`, `Field.IsStrongCr.of_isAlgebraic`.

**Sources**: [Lang 1952](https://doi.org/10.2307/1969785), *On Quasi Algebraic Closure*; [Chevalley 1935](https://doi.org/10.1007/bf02940714), *Démonstration d’une hypothèse de M. Artin*; [Warning 1935](https://doi.org/10.1007/bf02940715), *Bemerkung zur vorstehenden Arbeit von Herrn Chevalley*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; Serre 1968, *Corps locaux*


### Rational Univariate Representation (RUR) of Zero-Dimensional Ideals

`PaperLib.FieldTheory.IsAlgClosed.RationalUnivariateRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/RationalUnivariateRep.lean) · 28 public theorems · 8 definitions · 1,117 lines

Flags: 1 formalization caveat

This module develops Rouillier's Rational Univariate Representation for a zero-dimensional polynomial ideal `I ⊆ MvPolynomial σ K` over a field `K` of characteristic zero and an algebraically closed extension `Ω / K`, proved unconditionally under standard Lean axioms:

1. **Monic squarefree part**: `Polynomial.monicSquarefreePart`, preservation under field homomorphisms (`Polynomial.monicSquarefreePart_map`) and nonzero scalar multiples (`Polynomial.monicSquarefreePart_C_mul`), identity on squarefree monic polynomials, and explicit factorization `Polynomial.monicSquarefreePart_eq_prod_roots` over algebraically closed fields of characteristic zero.
2. **RUR polynomials and separating-form certification**: `MvPolynomial.rurSquarefreePart`, `MvPolynomial.rurTracePoly`, `MvPolynomial.rurDenom`, `MvPolynomial.rurCoord`, equality of the monic squarefree parts of the eliminant and multiplication characteristic polynomial (`MvPolynomial.monicSquarefreePart_eliminant_eq_rurSquarefreePart`, `MvPolynomial.natDegree_monicSquarefreePart_eliminant_eq_natDegree_rurSquarefreePart`), and the unconditioned image factorization and degree criterion for separating polynomials (`MvPolynomial.map_rurSquarefreePart_eq_prod_image`, `MvPolynomial.natDegree_rurSquarefreePart_eq_card_image`, `MvPolynomial.injOn_eval_zeroLocus_iff_natDegree_rurSquarefreePart_eq_card`).
3. **Main RUR theorems**: Horner-trace expansion `MvPolynomial.map_rurTracePoly_eq_sum`, isolated point evaluation `MvPolynomial.eval_map_rurTracePoly`, non-vanishing denominator `MvPolynomial.eval_map_rurDenom_ne_zero`, rational coordinate recovery `MvPolynomial.eval_map_rurCoord_div_rurDenom`, bijection `MvPolynomial.rurRootEquivZeroLocus`, exact multiplicity matching `MvPolynomial.rootMultiplicity_charpoly_lmul_eq_pointMultiplicity`, and formal-derivative denominator identities in the squarefree and radical cases.
4. **Non-vacuity witnesses**: non-radical one-point and two-point ideals in `ℚ[X₀, X₁]` exhibiting non-vanishing RUR denominators at multiple roots and separating-degree certification.

**Main definitions**

- `Polynomial.monicSquarefreePart`: monic squarefree part `normalize (p / gcd p p')`.
- `MvPolynomial.rurSquarefreePart`, `MvPolynomial.rurTracePoly`, `MvPolynomial.rurDenom`, `MvPolynomial.rurCoord`: RUR polynomials of a zero-dimensional ideal.
- `MvPolynomial.rurRootEquivZeroLocus`: RUR bijection between roots of the characteristic polynomial of multiplication by a separating polynomial and `zeroLocus Ω I`.

**Main results**

- `Polynomial.monicSquarefreePart_eq_prod_roots`: root-set factorization of the monic squarefree part over algebraically closed fields of characteristic zero.
- `MvPolynomial.monicSquarefreePart_eliminant_eq_rurSquarefreePart`, `MvPolynomial.natDegree_monicSquarefreePart_eliminant_eq_natDegree_rurSquarefreePart`: equality of monic squarefree parts of the eliminant and multiplication characteristic polynomial.
- `MvPolynomial.map_rurSquarefreePart_eq_prod_image`, `MvPolynomial.natDegree_rurSquarefreePart_eq_card_image`, `MvPolynomial.injOn_eval_zeroLocus_iff_natDegree_rurSquarefreePart_eq_card`: unconditioned image factorization and separating-form degree criterion.
- `MvPolynomial.map_rurTracePoly_eq_sum`, `MvPolynomial.eval_map_rurDenom_ne_zero`, `MvPolynomial.eval_map_rurCoord_div_rurDenom`, `MvPolynomial.rootMultiplicity_charpoly_lmul_eq_pointMultiplicity`, `MvPolynomial.rurDenom_eq_derivative_of_squarefree`, `MvPolynomial.rurDenom_eq_derivative_of_isRadical`: main RUR parametrization theorems.

**Sources**: [Rouillier 1999](https://doi.org/10.1007/s002000050114), *Solving Zero-Dimensional Systems Through the Rational Univariate Representation*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*


### Radical Polynomials, Univariate Nullstellensatz, Resultants, and Partial Fractions

`PaperLib.FieldTheory.IsAlgClosed.Roots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Roots.lean) · 40 public theorems · 1 definitions · 806 lines

Flags: 1 formalization caveat

This module develops the root-theoretic, resultant, and rational partial-fraction infrastructure for univariate polynomials over algebraically closed fields and over arbitrary base fields equipped with an algebraically closed extension, without characteristic restrictions:

1. **Monic squarefree radical polynomial (`Polynomial.radicalPoly`)**: for any polynomial `p : K[X]` over a field `K`, `p.radicalPoly` is the monic product `∏ a : p.rootSet K, (X - C (a : K))` over the distinct roots of `p` in `K`. Over any field it is monic (`Polynomial.monic_radicalPoly`), separable (`Polynomial.separable_radicalPoly`), and squarefree (`Polynomial.squarefree_radicalPoly`), with natural degree `#(p.rootSet K)` (`Polynomial.natDegree_radicalPoly`), the same root set (`Polynomial.rootSet_radicalPoly`), and `p.radicalPoly ∣ p` for `p ≠ 0` (`Polynomial.radicalPoly_dvd`). When `K` is algebraically closed, `p ∣ p.radicalPoly ^ p.natDegree` for `p ≠ 0` (`Polynomial.dvd_radicalPoly_pow_natDegree`), and monic divisors of `p.radicalPoly` are characterized by squarefreeness and root-set inclusion (`Polynomial.monic_dvd_radicalPoly_iff`).
2. **Characteristic-free univariate Nullstellensatz (`Polynomial.exists_dvd_pow_tfae`)**: for any field extension `Ω / k` with `Ω` algebraically closed and any `p, q : k[X]` with `p ≠ 0`, `∃ m : ℕ, p ∣ q ^ m`, the explicit bound `p ∣ q ^ p.natDegree`, and the geometric inclusion `∀ α : Ω, aeval α p = 0 → aeval α q = 0` are equivalent.
3. **Resultant root-product formulas and common-root criteria**: for any `f, g : k[X]` and algebraically closed `Ω / k`, `algebraMap k Ω (f.resultant g)` equals both the root-evaluation product (`Polynomial.algebraMap_resultant_eq_prod_aroots_aeval`) and the symmetric root-difference product (`Polynomial.algebraMap_resultant_eq_prod_aroots_sub`). For `f ≠ 0` and `g ≠ 0`, `f.resultant g = 0` if and only if `f` and `g` share a root in `Ω` (`Polynomial.resultant_eq_zero_iff_exists_common_aroot`), equivalently `f.resultant g ≠ 0` if and only if `f.rootSet Ω` and `g.rootSet Ω` are disjoint (`Polynomial.resultant_ne_zero_iff_disjoint_rootSet`).
4. **Logarithmic derivative identity and complete partial fraction decomposition**: over an algebraically closed field `K`, `p.derivative.eval z / p.eval z` expands over `p.rootSet K` weighted by `p.rootMultiplicity` (`Polynomial.eval_derivative_div_eval_eq_sum_rootSet`), every pair `p, q : K[X]` with `q ≠ 0` and `p.degree < q.degree` admits a unique primary numerator family `r : q.rootSet K → K[X]` (`Polynomial.existsUnique_partial_fractions`) whose evaluations expand `p.eval z / q.eval z` (`Polynomial.eval_div_eval_eq_sum_rootSet_pow`, `Polynomial.forall_eval_div_eq_sum_rootSet_pow_iff`), and when `q` is separable the numerators specialize uniquely to the Lagrange residues `p.eval a / q.derivative.eval a` (`Polynomial.eq_sum_rootSet_lagrange`, `Polynomial.eval_div_eval_eq_sum_rootSet`, `Polynomial.eq_eval_div_derivative_of_forall_eval_div_eq`).
5. **Characteristic-sensitive witnesses**: contrasting `X ^ 2 - 1` over `ℂ` (`Separable`, `radicalPoly = X ^ 2 - 1` of degree `2`) against `X ^ 2 - 1` over `AlgebraicClosure (ZMod 2)` (`¬ Separable`, `radicalPoly = X + 1` of degree `1`, dividing `(X + 1) ^ 2` but not `X + 1`; `Polynomial.radicalPoly_X_sq_sub_one_char_zero_and_two_witness`).

**Main declarations**

- `Polynomial.radicalPoly`
- `Polynomial.monic_radicalPoly`
- `Polynomial.separable_radicalPoly`
- `Polynomial.squarefree_radicalPoly`
- `Polynomial.natDegree_radicalPoly`
- `Polynomial.isRoot_radicalPoly_iff`
- `Polynomial.rootSet_radicalPoly`
- `Polynomial.radicalPoly_dvd`
- `Polynomial.dvd_radicalPoly_pow_natDegree`
- `Polynomial.monic_dvd_radicalPoly_iff`
- `Polynomial.eq_radicalPoly_iff`
- `Polynomial.Monic.radicalPoly_eq_self_iff`
- `Polynomial.exists_dvd_pow_tfae`
- `Polynomial.exists_dvd_pow_iff_forall_aeval_eq_zero`
- `Polynomial.dvd_pow_natDegree_iff_forall_aeval_eq_zero`
- `Polynomial.algebraMap_resultant_eq_prod_aroots_aeval`
- `Polynomial.algebraMap_resultant_eq_prod_aroots_sub`
- `Polynomial.resultant_eq_zero_iff_exists_common_aroot`
- `Polynomial.resultant_ne_zero_iff_disjoint_rootSet`
- `Polynomial.eval_div_eval_eq_sum_rootSet_pow`
- `Polynomial.eval_derivative_div_eval_eq_sum_rootSet`
- `Polynomial.existsUnique_partial_fractions`
- `Polynomial.forall_eval_div_eq_sum_rootSet_pow_iff`
- `Polynomial.eq_sum_rootSet_lagrange`
- `Polynomial.eval_div_eval_eq_sum_rootSet`
- `Polynomial.eq_eval_div_derivative_of_forall_eval_div_eq`
- `Polynomial.radicalPoly_X_sq_sub_one_complex`
- `Polynomial.natDegree_radicalPoly_X_sq_sub_one_complex`
- `Polynomial.radicalPoly_X_sq_sub_one_algClosure_zmod_two`
- `Polynomial.natDegree_radicalPoly_X_sq_sub_one_algClosure_zmod_two`
- `Polynomial.radicalPoly_X_sq_sub_one_char_zero_and_two_witness`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms*


### Transcendence Degree, Steinitz Classification, and Automorphism Orbits

`PaperLib.FieldTheory.IsAlgClosed.Steinitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Steinitz.lean) · 71 public theorems · 2 definitions · 1,066 lines

This module develops the cardinal invariants, bidirectional Steinitz isomorphism classification, countable non-categoricity witnesses, and automorphism-orbit / fixed-field structure of algebraically closed fields, building directly on `Mathlib.FieldTheory.IsAlgClosed.Classification` and `TauCeti.FieldTheory.IsAlgClosed.Automorphism`:

1. **Absolute transcendence degree and exact cardinality formulas**:
- `Field.absTrdeg K` measures the transcendence degree of a field `K` over its canonical prime subring `ZMod (ringChar K)` (`ℤ` in characteristic `0`, `ZMod p` in prime characteristic `p`), invariant under algebraic closure (`Field.absTrdeg_algebraicClosure`) and ring equivalences (`RingEquiv.lift_absTrdeg_eq`, `RingEquiv.absTrdeg_eq`), and incremented by `1` under `RatFunc` (`Field.absTrdeg_ratFunc`).
- Upgrading Mathlib's upper bound `IsAlgClosed.cardinal_le_max_transcendence_basis` to an exact identity, every algebraically closed faithful `R`-algebra `K` satisfies `Cardinal.lift #K = max (max (Cardinal.lift #R) (Cardinal.lift (Algebra.trdeg R K))) ℵ₀` (`IsAlgClosed.lift_cardinalMk_eq_max`, `IsAlgClosed.cardinalMk_eq_max`). Over the prime subring this specializes to `#K = max (Field.absTrdeg K) ℵ₀` (`IsAlgClosed.cardinalMk_eq_max_absTrdeg`), yielding the countability criteria `#K = ℵ₀ ↔ Field.absTrdeg K ≤ ℵ₀` (`IsAlgClosed.cardinalMk_eq_aleph0_iff`) and `Countable K ↔ Field.absTrdeg K ≤ ℵ₀` (`IsAlgClosed.countable_iff_absTrdeg_le_aleph0`), as well as `#K = Field.absTrdeg K` whenever `ℵ₀ < #K` (`IsAlgClosed.cardinalMk_eq_absTrdeg_of_aleph0_lt`).
2. **Bidirectional Steinitz classification and countable non-categoricity**:
- Relative Steinitz theorem over a base field `k`: packaging `IsAlgClosed.equivOfTranscendenceBasis` as a `k`-algebra isomorphism `IsAlgClosed.algEquivOfTranscendenceBasis` sending basis elements `v i ↦ w (e i)`, two algebraically closed extensions `Ω` and `Ω'` of `k` are `k`-algebra isomorphic if and only if their lifted transcendence degrees over `k` coincide (`IsAlgClosed.nonempty_algEquiv_iff_lift_trdeg_eq`, `IsAlgClosed.nonempty_algEquiv_iff_trdeg_eq`).
- Absolute Steinitz theorem: two algebraically closed fields `K` and `L` (of arbitrary, possibly countable cardinalities) are ring-isomorphic if and only if `ringChar K = ringChar L` and their lifted absolute transcendence degrees coincide (`IsAlgClosed.nonempty_ringEquiv_iff_lift_absTrdeg_eq`, `IsAlgClosed.nonempty_ringEquiv_iff`).
- Bidirectional uncountable categoricity: when `ℵ₀ < #K` (or `ℵ₀ < #L`), `Nonempty (K ≃+* L)` holds if and only if `ringChar K = ringChar L` and `Cardinal.lift #K = Cardinal.lift #L` (`IsAlgClosed.nonempty_ringEquiv_iff_lift_cardinalMk_eq_of_aleph0_lt`, `IsAlgClosed.nonempty_ringEquiv_iff_cardinalMk_eq_of_aleph0_lt`).
- Failure of countable categoricity in every characteristic: `AlgebraicClosure ℚ` vs `AlgebraicClosure (RatFunc ℚ)` in characteristic `0`, and `AlgebraicClosure (ZMod p)` vs `AlgebraicClosure (RatFunc (ZMod p))` for prime `p`, both have cardinality `ℵ₀` yet have absolute transcendence degrees `0` and `1` and admit no ring isomorphism.
3. **Automorphism transitivity, orbit finiteness, and general fixed fields**:
- `Aut_k(Ω)` acts transitively on the set of elements of `Ω` transcendental over `k` (`Transcendental.exists_algEquiv_apply_eq`, `Transcendental.exists_algEquiv_apply_eq_iff`).
- Orbit dichotomy: for `x : Ω` algebraic over `k`, the `Aut_k(Ω)`-orbit of `x` equals `(minpoly k x).rootSet Ω` of finite size `(minpoly k x).natSepDegree`; for `x` transcendental over `k`, the orbit equals `{y : Ω | Transcendental k y}` and is infinite. Consequently, the `Aut_k(Ω)`-orbit of `x` is finite if and only if `IsAlgebraic k x` (`IsAlgClosed.finite_range_algEquiv_apply_iff_isAlgebraic`).
- Removing the `[PerfectField k]` hypothesis from `TauCeti.IsAlgClosed.fixedField_top_eq_bot`, the elements of `Ω` fixed by all `σ : Ω ≃ₐ[k] Ω` over an arbitrary base field `k` are precisely `perfectClosure k Ω` (`IsAlgClosed.forall_algEquiv_apply_eq_iff_mem_perfectClosure`, `IsAlgClosed.fixedField_top_eq_perfectClosure`), strictly larger than `⊥` over the imperfect function field `RatFunc (ZMod p)` (`RatFunc.perfectClosure_algebraicClosure_ne_bot`).

**Main declarations**

- `Field.absTrdeg`: absolute transcendence degree of a field over its prime subring `ZMod (ringChar K)`.
- `IsAlgClosed.lift_cardinalMk_eq_max`, `IsAlgClosed.cardinalMk_eq_max`, `IsAlgClosed.cardinalMk_eq_max_absTrdeg`, `IsAlgClosed.cardinalMk_eq_aleph0_iff`, `IsAlgClosed.countable_iff_absTrdeg_le_aleph0`, `IsAlgClosed.cardinalMk_eq_absTrdeg_of_aleph0_lt`: exact relative and absolute cardinal formulas for algebraically closed fields.
- `IsAlgClosed.algEquivOfTranscendenceBasis`: explicit `R`-algebra isomorphism between algebraically closed `R`-algebras induced by a bijection of transcendence bases.
- `IsAlgClosed.nonempty_algEquiv_iff_lift_trdeg_eq`, `IsAlgClosed.nonempty_algEquiv_iff_trdeg_eq`: relative Steinitz classification over a base field `k`.
- `IsAlgClosed.nonempty_ringEquiv_iff_lift_absTrdeg_eq`, `IsAlgClosed.nonempty_ringEquiv_iff`: absolute Steinitz classification of algebraically closed fields across all cardinalities.
- `IsAlgClosed.nonempty_ringEquiv_iff_lift_cardinalMk_eq_of_aleph0_lt`, `IsAlgClosed.nonempty_ringEquiv_iff_cardinalMk_eq_of_aleph0_lt`: bidirectional uncountable categoricity.
- `IsAlgClosure.lift_cardinalMk_eq`, `IsAlgClosure.cardinalMk_eq`, `AlgebraicClosure.cardinalMk_eq`: exact cardinality `max #R ℵ₀` of algebraic closures.
- `RingHom.ringChar_eq`, `RingHom.lift_absTrdeg_le`, `RingHom.absTrdeg_le`: monotonicity of characteristic and absolute transcendence degree along field homomorphisms.
- `IsAlgClosed.nonempty_algHom_iff_lift_trdeg_le`, `IsAlgClosed.nonempty_algHom_iff_trdeg_le`, `IsAlgClosed.nonempty_ringHom_iff_lift_absTrdeg_le`, `IsAlgClosed.nonempty_ringHom_iff`, `IsAlgClosed.nonempty_ringHom_or_nonempty_ringHom`, `IsAlgClosed.nonempty_ringEquiv_iff_nonempty_ringHom_and`: relative and absolute Steinitz embedding theorem, comparability, and Cantor–Schröder–Bernstein for algebraically closed fields.
- `IsAlgClosed.exists_trdeg_eq`, `IsAlgClosed.exists_char_and_absTrdeg_eq`, `IsAlgClosed.exists_char_and_cardinalMk_eq`, `IsAlgClosed.exists_countable_nonisomorphic_family`: Steinitz existence theorem across all characteristics, transcendence degrees, and infinite cardinalities, plus pairwise non-isomorphic countable families in every characteristic.
- `AlgebraicClosure.isEmpty_ringEquiv_rat_ratFunc`, `AlgebraicClosure.isEmpty_ringEquiv_zmod_ratFunc`: explicit countable non-isomorphic pairs of algebraically closed fields in characteristic `0` and prime characteristic `p`.
- `Transcendental.exists_algEquiv_apply_eq`, `Transcendental.range_algEquiv_apply`, `Transcendental.infinite_range_algEquiv_apply`, `IsAlgebraic.range_algEquiv_apply_eq_rootSet_minpoly`, `IsAlgebraic.natCard_range_algEquiv_apply_eq_natSepDegree`, `IsAlgClosed.finite_range_algEquiv_apply_iff_isAlgebraic`: transitivity on transcendentals and the orbit-finiteness criterion for algebraicity.
- `IsAlgClosed.forall_algEquiv_apply_eq_iff_mem_perfectClosure`, `IsAlgClosed.fixedField_top_eq_perfectClosure`, `RatFunc.perfectClosure_algebraicClosure_ne_bot`: fixed-field characterization over arbitrary (possibly imperfect) base fields and positive-characteristic nontriviality witness.

**Sources**: [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*


### Tsen–Lang Transcendence Permanence and Strict Separation of Lang's $C_r$ Hierarchy

`PaperLib.FieldTheory.IsAlgClosed.TsenLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/TsenLang.lean) · 24 public theorems · 5 definitions · 855 lines

Building on `Field.IsCr`, `Field.IsStrongCr`, Lang–Nagata's multi-form theorem, and algebraic permanence from `PaperLib.FieldTheory.IsAlgClosed.QuasiAlgClosed`, this module proves under standard Lean axioms:

1. **Tsen–Lang rational function field step**: both `Field.IsStrongCr r K → Field.IsStrongCr (r + 1) (RatFunc K)` and `Field.IsCr r K → Field.IsCr (r + 1) (RatFunc K)`.
2. **Transcendence-degree permanence**: if `Algebra.trdeg K L ≤ s`, then `Field.IsStrongCr r₀ K` implies `Field.IsStrongCr (r₀ + s) L` and `Field.IsCr r₀ K` implies `Field.IsCr (r₀ + s) L`, with corollaries over algebraically closed fields (`r` and `s`) and over finite fields (`s + 1`).
3. **Characteristic-free strict separation at every level**: for every base field `k`, `r : ℕ`, and every positive degree `d > 0`, the iterated rational function field `PaperLib.Field.IteratedRatFunc r k` admits an anisotropic homogeneous form of degree `d` in `d ^ r` variables, showing that `PaperLib.Field.IteratedRatFunc (r + 1) k` is strongly $C_{r + 1}$ (when `IsAlgClosed k`) yet not $C_r$, witnessed in characteristic `0` over `ℂ` and characteristic `2` over `AlgebraicClosure (ZMod 2)`.

**Main definitions**

- `PaperLib.Field.IteratedRatFunc.bundled`, `PaperLib.Field.IteratedRatFunc`, `PaperLib.Field.instFieldIteratedRatFunc`: `r`-fold iterated univariate rational function field over `k` together with its recursive `Field` structure.
- `PaperLib.Field.IteratedRatFunc.zeroRingEquiv`, `PaperLib.Field.IteratedRatFunc.succRingEquiv`: canonical ring equivalences identifying level `0` with `k` and level `r + 1` with `RatFunc` of level `r`.

**Main results**

- `PaperLib.Field.IsStrongCr.ratFunc_succ`, `PaperLib.Field.instIsStrongCrRatFuncSucc`, `PaperLib.Field.IsCr.ratFunc_succ`, `PaperLib.Field.instIsCrRatFuncSucc`.
- `PaperLib.Field.IsStrongCr.add_of_trdeg_le`, `PaperLib.Field.IsStrongCr.of_trdeg_le`, `PaperLib.Field.IsStrongCr.of_finite_of_trdeg_le`, `PaperLib.Field.IsCr.add_of_trdeg_le`, `PaperLib.Field.IsCr.of_trdeg_le`, `PaperLib.Field.IsCr.of_finite_of_trdeg_le`.
- `PaperLib.Field.IteratedRatFunc.zero_eq`, `PaperLib.Field.IteratedRatFunc.succ_eq`, `PaperLib.Field.IteratedRatFunc.zeroRingEquiv_apply`, `PaperLib.Field.IteratedRatFunc.zeroRingEquiv_symm_apply`, `PaperLib.Field.IteratedRatFunc.succRingEquiv_apply`, `PaperLib.Field.IteratedRatFunc.succRingEquiv_symm_apply`, `PaperLib.Field.IteratedRatFunc.ringChar_eq`.
- `PaperLib.Field.IsStrongCr.iteratedRatFunc`, `PaperLib.Field.instIsStrongCrIteratedRatFunc`.
- `PaperLib.Field.IteratedRatFunc.exists_isHomogeneous_eval_eq_zero_iff`, `PaperLib.Field.IteratedRatFunc.exists_isHomogeneous_forall_eval_ne_zero`, `PaperLib.Field.not_isCr_iteratedRatFunc_succ`, `PaperLib.Field.isStrongCr_succ_and_not_isCr_iteratedRatFunc`, `PaperLib.Field.isStrongCr_succ_and_not_isCr_iteratedRatFunc_complex`, `PaperLib.Field.isStrongCr_succ_and_not_isCr_iteratedRatFunc_algClosure_zmod_two`, `PaperLib.Field.exists_isStrongCr_succ_and_not_isCr`, `PaperLib.RatFunc.not_isC1_ratFunc`.

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Bidirectional Criterion, Characteristic Shifting, and Ultrapowers of Algebraically Closed Fields

`PaperLib.FieldTheory.IsAlgClosed.Ultraproduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Ultraproduct/Basic.lean) · 24 public theorems · 0 definitions · 595 lines

This module extends the dependent filter reduced product `Filter.Product` and filter-germ ultrapower `Filter.Germ` infrastructure from `PaperLib.FieldTheory.IsRealClosed.Ultraproduct` and `TauCeti.Order.Filter.Germ` with the sharp bidirectional Łoś-type criterion for algebraic closure, characteristic criteria for field ultraproducts, relative algebraic closure and proper transcendence of ultrapowers, and nonprincipal ultraproduct constructions over `Nat.Primes` shifting positive characteristic into characteristic zero:

1. **Bidirectional ultraproduct criterion for `IsAlgClosed`**: for any family of fields `K : α → Type*` and ultrafilter `φ : Ultrafilter α`, `Filter.Product.isAlgClosed_tfae` proves the three-way equivalence between:
- `IsAlgClosed ((φ : Filter α).Product K)`,
- `φ`-eventual existence of roots for all monic polynomials of positive natural degree `d`, and
- `φ`-eventual existence of roots for all polynomials of positive natural degree `d`, yielding `Filter.Product.isAlgClosed_iff_monic`, `Filter.Product.isAlgClosed_iff`, `Filter.Product.isAlgClosed_of_eventually`, and `Filter.Product.instIsAlgClosed`.
2. **Characteristic criteria for field ultraproducts**: `Filter.Product.natCast_eq_zero_iff`, `Filter.Product.charP_iff_eventually_ringChar_eq`, `Filter.Product.ringChar_eq_prime_iff`, `Filter.Product.charZero_iff`, `Filter.Product.ringChar_eq_zero_iff`, `Filter.Product.charZero_of_le_cofinite`, and `Filter.Product.charZero_of_le_cofinite_primes` characterize prime and zero characteristic of field ultraproducts.
3. **Ultrapowers `Filter.Germ` and relative algebraic closure**: for any field `K` and ultrafilter `φ : Ultrafilter α`, `Filter.Germ.isAlgClosed_iff` proves that `Germ (φ : Filter α) K` is algebraically closed if and only if `K` is algebraically closed (`Filter.Germ.instIsAlgClosed`). Moreover, for every field `K`, the constant scalar image is relatively algebraically closed inside `Germ (φ : Filter α) K` (`Filter.Germ.mem_range_constRingHom_of_isRoot_of_isDomain`, `Filter.Germ.mem_bot_iff_isAlgebraic`, `Filter.Germ.algebraicClosure_eq_bot`), whereas along any nonprincipal ultrafilter on `ℕ` over an infinite field `K`, `Germ (φ : Filter ℕ) K` is a proper transcendental extension of `K` (`Filter.Germ.exists_transcendental_of_le_cofinite`, `Filter.Germ.not_isAlgebraic_of_le_cofinite`).
4. **Characteristic shifting and separating pseudo-finite ultraproducts**: specializing to `Nat.Primes`, any cofinite-extending ultrafilter produces an algebraically closed field of characteristic zero from positive-characteristic factors `AlgebraicClosure (ZMod p)` (`Filter.Product.isAlgClosed_and_charZero_algebraicClosure_zmod`, `Filter.Product.exists_ultrafilter_primes_isAlgClosed_and_charZero`), whereas concentrating along the infinite set `{p : Nat.Primes | p.1 % 4 = 3}` produces a characteristic-zero ultraproduct of `ZMod p` that is not algebraically closed (`Nat.Primes.infinite_setOf_mod_four_eq_three`, `Filter.Product.charZero_and_not_isAlgClosed_zmod_of_mod_four_eq_three`, `Filter.Product.exists_ultrafilter_primes_charZero_and_not_isAlgClosed_zmod`).

**Main declarations**

- `Filter.Product.isAlgClosed_iff_monic`, `Filter.Product.isAlgClosed_iff`, `Filter.Product.isAlgClosed_tfae`, `Filter.Product.isAlgClosed_of_eventually`, `Filter.Product.instIsAlgClosed`
- `Filter.Product.natCast_eq_zero_iff`, `Filter.Product.charP_iff_eventually_ringChar_eq`, `Filter.Product.ringChar_eq_prime_iff`, `Filter.Product.charZero_iff`, `Filter.Product.ringChar_eq_zero_iff`, `Filter.Product.charZero_of_le_cofinite`, `Filter.Product.charZero_of_le_cofinite_primes`
- `Filter.Germ.instIsAlgClosed`, `Filter.Germ.isAlgClosed_iff`, `Filter.Germ.mem_range_constRingHom_of_isRoot_of_isDomain`, `Filter.Germ.mem_bot_iff_isAlgebraic`, `Filter.Germ.algebraicClosure_eq_bot`, `Filter.Germ.exists_transcendental_of_le_cofinite`, `Filter.Germ.not_isAlgebraic_of_le_cofinite`, `Filter.Germ.isAlgClosed_and_not_isAlgebraic_hyperfilter_algebraicClosure_rat`
- `Nat.Primes.infinite_setOf_mod_four_eq_three`, `Filter.Product.exists_ultrafilter_primes_le_cofinite`, `Filter.Product.isAlgClosed_and_charZero_algebraicClosure_zmod`, `Filter.Product.exists_ultrafilter_primes_isAlgClosed_and_charZero`, `Filter.Product.charZero_and_not_isAlgClosed_zmod_of_mod_four_eq_three`, `Filter.Product.exists_ultrafilter_primes_charZero_and_not_isAlgClosed_zmod`

**Sources**: [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts: An Introduction*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*


### Ultraproduct Polynomial-System Transfer and Algebraic Ax–Lefschetz Principle

`PaperLib.FieldTheory.IsAlgClosed.Ultraproduct.Lefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Ultraproduct/Lefschetz.lean) · 8 public theorems · 0 definitions · 465 lines

This module establishes multivariate polynomial-system transfer across ultraproducts and combines it with the Hilbert Nullstellensatz (`TauCeti.RingTheory.Nullstellensatz`) and the Steinitz–Ax isomorphism (`PaperLib.FieldTheory.IsAlgClosed.Ultraproduct.SteinitzAx`) to prove the algebraic Ax–Lefschetz transfer principle:

1. **Ultraproduct polynomial-system transfer**: `Filter.Product.exists_lift_mvPolynomial` lifts any multivariate polynomial over a reduced product `l.Product R` with uniformly bounded support, and `Filter.Product.exists_eval_iff` transfers solvability of finite polynomial systems `(P = 0, Q ≠ 0)` between an ultraproduct `(φ : Filter α).Product R` and `φ`-almost all fibers `R i`.
2. **Nullstellensatz transfer across algebraically closed fields of the same characteristic**: `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_algebra`, `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_charZero`, and `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_charP` establish solvability invariance for finite polynomial systems over any common base field, in characteristic zero, and in any fixed prime characteristic `p`.
3. **Algebraic Ax–Lefschetz transfer principle**: `Complex.exists_aeval_eq_zero_ne_zero_iff_finite_not_algebraicClosure_zmod`, `Complex.exists_aeval_eq_zero_ne_zero_iff_infinite_algebraicClosure_zmod`, and the five-way equivalence `Complex.exists_aeval_eq_zero_ne_zero_tfae` equate solvability of finite integer polynomial systems `(P = 0, Q ≠ 0)` over `ℂ`, over every algebraically closed field of characteristic `0`, over some algebraically closed field of characteristic `0`, over `AlgebraicClosure (ZMod p)` for cofinitely many primes `p`, and over `AlgebraicClosure (ZMod p)` for infinitely many primes `p`.

**Main declarations**

- `Filter.Product.exists_lift_mvPolynomial`, `Filter.Product.exists_eval_iff`
- `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_algebra`, `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_charZero`, `IsAlgClosed.exists_aeval_eq_zero_ne_zero_iff_of_charP`
- `Complex.exists_aeval_eq_zero_ne_zero_iff_finite_not_algebraicClosure_zmod`, `Complex.exists_aeval_eq_zero_ne_zero_iff_infinite_algebraicClosure_zmod`, `Complex.exists_aeval_eq_zero_ne_zero_tfae`

**Sources**: [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Continuum Cardinality, Steinitz–Ax Isomorphisms, and Ultraproduct Separating Witnesses

`PaperLib.FieldTheory.IsAlgClosed.Ultraproduct.SteinitzAx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/Ultraproduct/SteinitzAx.lean) · 18 public theorems · 1 definitions · 475 lines

This module establishes continuum cardinality bounds for countably incomplete ultraproducts, combines them with Steinitz uncountable categoricity (`IsAlgClosed.ringEquiv_of_equiv_of_charZero` and `IsAlgClosed.ringEquiv_of_equiv_of_char_eq`) to obtain the Steinitz–Ax isomorphisms, and records separating witnesses showing the sharpness of nonprincipality, ultrafilter maximality, and infinite-fiber hypotheses:

1. **Continuum cardinality of countably incomplete ultraproducts**: `Filter.Product.continuum_le_cardinalMk_of_countablyIncomplete`, `Filter.Product.cardinalMk_eq_continuum_of_countablyIncomplete`, `Filter.Product.cardinalMk_eq_continuum`, and `Filter.Product.cardinalMk_eq_continuum_of_infinite` show that countable nonprincipal ultraproducts of eventually unbounded fibers of cardinality at most `𝔠` have exact cardinality `𝔠`.
2. **Steinitz–Ax isomorphisms**: for any nonprincipal ultrafilter `φ` on `Nat.Primes`, `Filter.Product.nonempty_ringEquiv_complex_primes_of_cardinalMk_le` and `Filter.Product.nonempty_ringEquiv_complex_primes` identify the characteristic-zero ultraproduct of `AlgebraicClosure (ZMod p)` with `ℂ`; for any nonprincipal ultrafilter `φ` on `ℕ`, `Filter.Germ.nonempty_ringEquiv_complex_of_algebraicClosure_rat`, `Filter.Germ.nonempty_ringEquiv_complex`, `Filter.Germ.nonempty_ringEquiv_of_charP_of_cardinalMk_le_continuum`, and `Filter.Germ.nonempty_ringEquiv_algebraicClosure_laurentSeries` classify the ultrapowers of `AlgebraicClosure ℚ`, `ℂ`, and prime-characteristic algebraically closed fields of cardinality at most `𝔠`.
3. **Additional separating witnesses**: no ultraproduct of eventually finite fields is algebraically closed (`Filter.Product.not_isAlgClosed_of_eventually_finite`), cofinite reduced products of nontrivial rings admit zero divisors and are neither domains nor fields (`Filter.Product.cofinite_nat_exists_zero_divisor`, `Filter.Product.cofinite_nat_not_isDomain`, `Filter.Product.cofinite_complex_not_isDomain_and_not_isField`), and principal point-filter ultraproducts collapse to the chosen fiber (`Filter.Product.pureRingEquiv`, `Filter.Product.pure_nat_algebraicClosure_rat_iso_and_cardinalMk`).

**Main declarations**

- `Filter.Product.continuum_le_cardinalMk_of_countablyIncomplete`, `Filter.Product.cardinalMk_eq_continuum_of_countablyIncomplete`, `Filter.Product.cardinalMk_eq_continuum`, `Filter.Product.cardinalMk_eq_continuum_of_infinite`
- `Filter.Product.nonempty_ringEquiv_complex_primes_of_cardinalMk_le`, `Filter.Product.nonempty_ringEquiv_complex_primes`
- `Filter.Germ.nonempty_ringEquiv_complex_of_algebraicClosure_rat`, `Filter.Germ.nonempty_ringEquiv_complex`, `Filter.Germ.nonempty_ringEquiv_of_charP_of_cardinalMk_le_continuum`, `Filter.Germ.nonempty_ringEquiv_algebraicClosure_laurentSeries`
- `Filter.Product.not_isAlgClosed_of_eventually_finite`, `Filter.Product.cofinite_nat_exists_zero_divisor`, `Filter.Product.cofinite_nat_not_isDomain`, `Filter.Product.cofinite_complex_not_isDomain_and_not_isField`, `Filter.Product.pureRingEquiv`, `Filter.Product.pureRingEquiv_def`, `Filter.Product.pureRingEquiv_coe`, `Filter.Product.pureRingEquiv_symm_const`, `Filter.Product.pure_nat_algebraicClosure_rat_iso_and_cardinalMk`

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts: An Introduction*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*


### Zero-Dimensional Ideals: Stickelberger's Theorem and Univariate Eliminants

`PaperLib.FieldTheory.IsAlgClosed.ZeroDimElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/ZeroDimElimination.lean) · 46 public theorems · 13 definitions · 1,402 lines

Flags: 1 formalization caveat

This module develops the structure and elimination theory of zero-dimensional polynomial ideals `I ⊆ MvPolynomial σ K` (finite-dimensional quotients `MvPolynomial σ K ⧸ I`) over a base field `K` and an algebraically closed extension `Ω / K`:

1. **Base change**: `MvPolynomial.baseChangeQuotientEquiv` identifying `Ω ⊗[K] (MvPolynomial σ K ⧸ I)` with `MvPolynomial σ Ω ⧸ I.map (MvPolynomial.map (algebraMap K Ω))`, plus invariance of `zeroLocus`, `Module.finrank`, `charpoly`, and `Algebra.trace`.
2. **Local nilpotent-flag invariants**: for a finite-dimensional `Ω`-algebra `A` with an `Ω`-algebra character `ε : A →ₐ[Ω] Ω` whose kernel is nilpotent, `(Algebra.lmul Ω A a).charpoly = (X - C (ε a)) ^ finrank Ω A` and `Algebra.trace Ω A a = (finrank Ω A : Ω) * ε a`.
3. **Artinian decomposition and multiplicities**: `MvPolynomial.zeroLocusEquivMaximalSpectrum`, local factors `MvPolynomial.localFactor` with nilpotent-kernel evaluations `MvPolynomial.localFactorEval`, `MvPolynomial.pointMultiplicity`, `MvPolynomial.artinianProdEquiv`, and `MvPolynomial.sum_pointMultiplicity_eq_finrank`.
4. **Stickelberger's theorem**: `MvPolynomial.charpoly_lmul_eq_prod`, `MvPolynomial.rootMultiplicity_charpoly_lmul_eq_sum`, `MvPolynomial.isRoot_map_charpoly_lmul_iff`, `MvPolynomial.mem_eigenvalues_charpoly_lmul_iff`, `MvPolynomial.hasEigenvalue_lmul_map_iff`, `MvPolynomial.algebraMap_trace_lmul_eq_sum`, and unit multiplicities for radical ideals in characteristic zero (`MvPolynomial.pointMultiplicity_eq_one_of_isRadical`).
5. **Univariate eliminants, Galois groups, and separating linear forms**: `MvPolynomial.eliminant`, coordinate contractions `MvPolynomial.span_eliminant_X_eq_comap`, equal-degree isomorphism `MvPolynomial.adjoinRootEliminantEquiv`, automorphism and Galois group isomorphisms `MvPolynomial.autQuotientEquivAutAdjoinRoot`, `MvPolynomial.autQuotientEquivGalEliminant`, `MvPolynomial.autQuotientEquivGalEliminantOfSplits`, and `MvPolynomial.exists_separating_linearForm`.
6. **Non-vacuity witness**: a non-radical ideal in `ℚ[X₀, X₁]` exhibiting multiplicity `2` in Stickelberger's theorem and matching the univariate eliminant.

**Main declarations**

- `MvPolynomial.baseChangeQuotientEquiv`: scalar-extension isomorphism for polynomial quotients.
- `Algebra.charpoly_lmul_of_isNilpotent_ker`, `Algebra.trace_of_isNilpotent_ker`: local Artinian characteristic polynomial and trace formulas.
- `MvPolynomial.zeroLocusEquivMaximalSpectrum`, `MvPolynomial.artinianProdEquiv`, `MvPolynomial.pointMultiplicity`, `MvPolynomial.sum_pointMultiplicity_eq_finrank`: Artinian Chinese-remainder decomposition and algebraic multiplicities.
- `MvPolynomial.charpoly_lmul_eq_prod`, `MvPolynomial.rootMultiplicity_charpoly_lmul_eq_sum`, `MvPolynomial.hasEigenvalue_lmul_map_iff`, `MvPolynomial.algebraMap_trace_lmul_eq_sum`, `MvPolynomial.pointMultiplicity_eq_one_of_isRadical`: Stickelberger's theorem.
- `MvPolynomial.eliminant`, `MvPolynomial.span_eliminant_X_eq_comap`, `MvPolynomial.adjoinRootEliminantEquiv`, `MvPolynomial.autQuotientEquivGalEliminant`, `MvPolynomial.autQuotientEquivGalEliminantOfSplits`, `MvPolynomial.exists_separating_linearForm`: univariate elimination, Galois groups, and separating linear forms.

**Sources**: [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Becker & Weispfenning 1993](https://doi.org/10.1007/978-1-4612-0913-3), *Gröbner Bases*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to Commutative Algebra*


