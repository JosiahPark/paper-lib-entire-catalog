# Normal

Area `PaperLib.FieldTheory.Normal` of DeepMind's PaperLib: 3 modules, 132 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BelyiGaloisOrbitTowerInterop/BelyiOrbitBridge` | 55 | Algebraic Belyi Galois Orbits, Fields of Moduli, Normal Closures, and Degree-Bounded Towers |
| `MuTwoPontryaginKummerInterop/KummerCharPairing` | 51 | Quadratic `μ₂` Kummer Characters and Pontryagin Kummer Pairings |
| `NormalClosureRestrict/NormalClosureRestriction` | 26 | Normal Field Extensions, Normal Closures, and Automorphism Restriction |

### Algebraic Belyi Galois Orbits, Fields of Moduli, Normal Closures, and Degree-Bounded Towers

`PaperLib.FieldTheory.Normal.BelyiGaloisOrbitTowerInterop.BelyiOrbitBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Normal/BelyiGaloisOrbitTowerInterop/BelyiOrbitBridge.lean) · 55 public theorems · 0 definitions · 1,291 lines

This module bridges Tau Ceti's Galois action on algebraic Belyi pairs (`TauCeti.FieldTheory.FunctionField.Belyi.GaloisAction`, `TauCeti.FieldTheory.FunctionField.Belyi.FieldOfModuli`, `TauCeti.FieldTheory.FunctionField.Belyi.FiniteDescent`, `TauCeti.FieldTheory.FunctionField.Belyi.Polynomial.Bundled`) with degree-bounded intermediate field towers (`PaperLib.FieldTheory.IntermediateField.DegBoundedTower`):

1. **Functoriality of conjugation**: identity, composition, inverse, evaluation (`conjAlgEquiv_symm_conjRingEquiv`), and naturality identities for `conjAlgHom`, `conjAlgEquiv`, `conjCurveAlgEquiv`, `conjRefl`, and `conjTrans`.
2. **Galois `MulAction` and `IsoClass` bridges**: lift compatibility (`isoClass_smul_lift`), injectivity and bijectivity of `IsoClass.conj`, general `MulAction G (IsoClass k)` compatibility (`belyiConj_mulAction_isoClass`), equivariance under intertwined group actions and field isomorphisms, stabilizer conjugation (`stabilizer_isoClass_smul`), and invariance of `trueOrbitSize` under arbitrary field isomorphisms.
3. **Invariance of ramification indices, relative degrees, and local data**: invariance under `conjRingEquiv`, `conjAlgEquiv` (`ramificationIdx_conjAlgEquiv`, `relativeDegree_conjAlgEquiv`), and their composition (`ramificationIdx_conjRingEquiv_map_conjAlgEquiv`, `relativeDegree_conjRingEquiv_map_conjAlgEquiv`), together with local-data and degree invariance.
4. **Degree-bounded tower composita and normal closures**: symmetric compositum stability and transitivity, finite-dimensional degree-boundedness criteria, and preservation of `IsDegBoundedTower` and `IsDegBoundedSolvable` under normal closures.
5. **Belyi stabilizers, fields of moduli, and normal-closure towers**: identification of the fixing subgroup of the normal closure of the field of moduli as the intersection of conjugate orbit stabilizers, normality, factorial degree divisibility by `(c.trueOrbitSize)!`, degree-bounded tower bounds for the field of moduli, the curve field of moduli, and their normal closures, prime-divisor orbit bounds for fields of definition (both towers and degree-bounded solvable fields), and a bundled orbit/stabilizer/tower package.
6. **Non-vacuity witnesses**: concrete positive and negative witnesses via the cubic Belyi polynomial `B_{2,1}`, the cubic power map `y ^ 3 = t`, and the normal closure of `ℚ(2^{1/3})`.

**Public declarations** (extracted from source; the module docstring lists none)

`conjAlgHom_id`, `conjAlgHom_comp`, `conjAlgEquiv_refl`, `conjAlgEquiv_symm`, `belyiConjAlgEquiv_comp_simp`, `conjAlgEquiv_symm_conjRingEquiv`, `conjCurveAlgEquiv_refl`, `conjCurveAlgEquiv_symm`, `conjCurveAlgEquiv_trans`, `conjAlgHom_conjTrans`, `conjAlgEquiv_conjTrans`, `conjAlgEquiv_conjRefl`, `isoClass_conj_lift`, `isoClass_smul_lift`, `isoClass_conj_eq_iff`, `isoClass_conj_injective`, `isoClass_conj_bijective`, `isoClass_smul_eq_smul_iff`, `belyiConj_mulAction_isoClass`, `isoClass_conj_equivariant`, `stabilizer_isoClass_smul`, `trueOrbitSize_conj_eq`, `ramificationIdx_conjRingEquiv`, `relativeDegree_conjRingEquiv`, `ramificationIdx_conjAlgEquiv`, `relativeDegree_conjAlgEquiv`, `ramificationIdx_conjRingEquiv_map_conjAlgEquiv`, `relativeDegree_conjRingEquiv_map_conjAlgEquiv`, `localData_markedPlace_conj`, `localData_markedPlace_eq_of_algEquiv`, `localData_markedPlace_conjAlgEquiv`, `finrank_eq_of_conjAlgEquiv`, `isDegBoundedTower_sup_sup`, `isDegBoundedSolvable_sup`, `degBoundedTower_trans_compositum`, `degBoundedTower_trans_compositum_base`, `isDegBoundedTower_of_finiteDimensional_le`, `isDegBoundedTower_normalClosure_of_bot`, `isDegBoundedTower_normalClosure_of_finiteDimensional`, `isDegBoundedSolvable_normalClosure_of_bot` …

**Literature-linked results**

- *theorem, related* — Galois conjugation MulAction on isomorphism classes of algebraic Belyi pairs in characteristic zero, invariance of ramification indices, relative degrees, and marked-place local data, and finiteness of Galois orbits. (11 declarations; Belyĭ 1980)
- *theorem, close match* — Fields of moduli of branched covers and Belyi pairs, identification of the fixing subgroup of the normal closure of the field of moduli with the intersection of orbit stabilizers, factorial orbit-size divisibility, and prime-divisor bounds over degree-bounded/solvable towers. (8 declarations; Coombes & Harbater 1985)

**Sources**: [Belyĭ 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*; [Coombes & Harbater 1985](https://doi.org/10.1215/s0012-7094-85-05243-3), *Hurwitz families and arithmetic Galois groups*; [Girondo & González-Diez 2012](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d'Enfants*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Quadratic `μ₂` Kummer Characters and Pontryagin Kummer Pairings

`PaperLib.FieldTheory.Normal.MuTwoPontryaginKummerInterop.KummerCharPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Normal/MuTwoPontryaginKummerInterop/KummerCharPairing.lean) · 51 public theorems · 3 definitions · 1,225 lines

This module bridges the quadratic Galois-cohomological `μ₂` Kummer character API (`TauCeti.mu2EquivZMod2`, `TauCeti.kummerCoeffEquiv`, `TauCeti.rootSign`, `TauCeti.kummerCharacter`, `TauCeti.galoisKummerCharacter`) with the `n = 2` specialization of the general Pontryagin Kummer pairing (`PaperLib.FieldTheory.KummerKrullRadical.kummerUnitPairing`, `PaperLib.FieldTheory.KummerKrullRadical.kummerPairing`, `PaperLib.FieldTheory.KummerKrullRadical.kummerDualPairing`) over any field `K` in which `2` is invertible.

**Main results**

- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.rootsOfUnityTwoEquivZMod2`: canonical multiplicative equivalence `rootsOfUnity 2 K ≃* Multiplicative (ZMod 2)` compatible with `PaperLib.Algebra.rootsOfUnityMapEquiv`, `TauCeti.mu2EquivZMod2`, and `TauCeti.kummerCoeffEquiv`.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.rootSign_cocycle_multiplicative`: multiplicativity of `TauCeti.rootSign` in the radical argument, yielding functoriality of `TauCeti.kummerCharacter` and `TauCeti.galoisKummerCharacter`.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.kummerCharacterHom`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.kummerCharacter_kernel_eq_squares`: root-independent homomorphism `Kˣ →* (AbsoluteGaloisGroup K →* Multiplicative (ZMod 2))` with exact kernel `Subgroup.square Kˣ`.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.mu2EquivZMod2_kummerUnitPairing_compat`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.kummerCharacter_eq_kummerPairingTwo`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.galoisKummerCharacter_eq_kummerPairingTwo`: exact compatibility between quadratic Kummer characters and the `n = 2` Pontryagin Kummer pairing over both `K` and finite extensions `L / K` (plus factorization through finite Galois quotients).
- `ker_kummerCharacter_eq_galoisSubgroup_of_quadratic`, `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.galoisGroupMulEquivZMod2OfQuadratic`: normal quadratic splitting characterization identifying the kernel of `TauCeti.kummerCharacter` with `TauCeti.galoisSubgroup` and realizing `Gal(L/K) ≃* Multiplicative (ZMod 2)` via the Kummer pairing.
- `PaperLib.FieldTheory.MuTwoPontryaginKummerInterop.mu2_kummerCharacter_pontryagin_witness_rat`: concrete non-vacuity and sharpness witnesses over `ℚ` using `2 ∉ (ℚˣ)²` and `4 ∈ (ℚˣ)²`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Quadratic μ₂ Galois-cohomological Kummer character homomorphism Kˣ →* Hom(G_K, μ₂) with exact kernel (Kˣ)² and compatibility with the n = 2 Pontryagin Kummer pairing. (11 declarations; Neukirch, Schmidt & Wingberg 2008)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Normal Field Extensions, Normal Closures, and Automorphism Restriction

`PaperLib.FieldTheory.Normal.NormalClosureRestrict.NormalClosureRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Normal/NormalClosureRestrict/NormalClosureRestriction.lean) · 26 public theorems · 3 definitions · 714 lines

This module develops a universe-polymorphic theory of normal algebraic field extensions, normal closures, and the automorphism restriction homomorphism on top of `Mathlib.FieldTheory.Normal`, `Mathlib.FieldTheory.Galois.Basic`, `Mathlib.FieldTheory.SeparableDegree`, and `TauCeti.FieldTheory.Galois.Restriction`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FieldTheory.Normal.normalClosureUniqueAlgEquivAmbient`: canonical `K`-algebra isomorphism between the normal closures of `E` inside any two normal ambient extensions `Ω₁` and `Ω₂` of `K` containing `E`.
- `PaperLib.FieldTheory.Normal.normalExtensionAutQuotientMulEquiv`: first isomorphism theorem `(M ≃ₐ[K] M) ⧸ L.fixingSubgroup ≃* (L ≃ₐ[K] L)` for an arbitrary normal intermediate field `L` of a normal extension `M / K` (without finiteness or separability).
- `PaperLib.FieldTheory.Normal.normalSupRestrictProdMulEquivRange`: group isomorphism from `(↥(L₁ ⊔ L₂) ≃ₐ[K] ↥(L₁ ⊔ L₂))` onto the range of `IntermediateField.restrictNormalHomSupProd L₁ L₂` for normal intermediate fields `L₁` and `L₂`.

**Main results**

- **Characterizations of normality and automorphism orbits**:
- `PaperLib.FieldTheory.Normal.isNormal_iff_exists_isSplittingField`, `PaperLib.FieldTheory.Normal.isNormal_iff_splits_family`: splitting-field and splitting-family characterizations of normality.
- `PaperLib.FieldTheory.Normal.aut_orbit_eq_rootSet`, `PaperLib.FieldTheory.Normal.aut_transitive_on_minpoly_rootSet`, `PaperLib.FieldTheory.Normal.isNormal_iff_conjugate_roots_stable`, `PaperLib.FieldTheory.Normal.isNormal_iff_algHom_roots_in_orbit`: conjugate-root stability and transitive Galois action on `minpoly` root sets.
- `PaperLib.FieldTheory.Normal.natCard_aut_orbit_eq_natSepDegree`, `PaperLib.FieldTheory.Normal.minpoly_natDegree_eq_natSepDegree_mul_expChar_pow`, `PaperLib.FieldTheory.Normal.minpoly_natDegree_eq_natCard_aut_orbit_mul_expChar_pow`, `PaperLib.FieldTheory.Normal.natCard_aut_orbit_eq_natDegree_of_isSeparable`: orbit cardinality, separable degree, and exponential-characteristic degree factorization.
- `PaperLib.FieldTheory.Normal.normal_tfae_finite`, `PaperLib.FieldTheory.Normal.normal_tfae_algebraic`: four-way equivalence characterizing normality for finite and arbitrary algebraic intermediate fields.
- **Normal closures, automorphism restriction exact sequence, and composita**:
- `PaperLib.FieldTheory.Normal.normalClosure_minimal`, `PaperLib.FieldTheory.Normal.normalClosure_unique_minimal`, `PaperLib.FieldTheory.Normal.normalClosureUniversalLift_exists_of_normal`: universal minimality, uniqueness, and lifting of normal closures.
- `PaperLib.FieldTheory.Normal.normalExtension_autRestriction_exact`, `PaperLib.FieldTheory.Normal.normalExtension_lift_exists`, `PaperLib.FieldTheory.Normal.normalIntermediateField_lift_exists`: exactness of `1 → L.fixingSubgroup → (M ≃ₐ[K] M) → (L ≃ₐ[K] L) → 1` and lifting of intermediate automorphisms.
- `PaperLib.FieldTheory.Normal.normalClosure_sup`, `PaperLib.FieldTheory.Normal.normalClosure_iSup`, `PaperLib.FieldTheory.Normal.normal_sup_restrictProd_ker_bot`: compositum commutation of normal closures and injectivity kernel of the product restriction homomorphism.
- **Quadratic extensions**:
- `PaperLib.FieldTheory.Normal.quadraticExtension_aut_transitive_on_minpoly`: transitivity of the automorphism group on minimal polynomial roots in quadratic extensions.

**Sources**: [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


