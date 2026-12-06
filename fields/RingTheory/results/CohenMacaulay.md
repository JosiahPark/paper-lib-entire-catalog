# Cohen Macaulay

Area `PaperLib.RingTheory.CohenMacaulay` of DeepMind's PaperLib: 36 modules, 928 public theorems, 291 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BuchsbaumEisenbud` | 12 | Peskine–Szpiro Acyclicity Lemma and Buchsbaum–Eisenbud Acyclicity Criterion |
| `Connectedness` | 45 | Hartshorne's Connectedness Theorem and Punctured Spectra |
| `CotangentComplex/KoszulObstruction/NonCompleteIntersection` | 28 | Non-Regular Koszul Obstructions over `k[ε]` and `k[X, Y]` |
| `CotangentComplex/KoszulObstruction/Pairing` | 34 | Kernel Characterization and Antisymmetric Koszul Pairing |
| `CotangentComplex/KoszulObstruction/TorOne` | 10 | Flat `Tor₁` Identification and Cokernel Formula for `H₂` |
| `CotangentComplex/KoszulObstruction/WeaklyRegular` | 19 | Weakly Regular Sequence Vanishing and Two-Term Collapse |
| `CotangentComplex/LichtenbaumSchlessinger` | 60 | Lichtenbaum–Schlessinger Truncated Cotangent Complexes |
| `DeterminantalSyzygy/Defs` | 58 | Determinantal Syzygies, Laplace Expansion Vectors, and Kurano Generators |
| `EagonNorthcott/Complex` | 14 | The Eagon–Northcott Complex and Unit-Minor Exactness |
| `EagonNorthcott/Theorem` | 13 | Peskine–Szpiro Acyclicity and the Eagon–Northcott Theorem |
| `Equidimensional` | 14 | Equidimensionality and Product Decomposition of Cohen–Macaulay Affine Algebras |
| `FiberProduct` | 32 | Fiber Products of Local Rings and Cohen–Macaulayness |
| `FiniteType` | 21 | Finite Cohen–Macaulay Type and the Auslander–Huneke–Leuschke Theorem |
| `HomogeneousSpecialization` | 25 | Homogeneous Specialization Height Bounds and Global Regularity |
| `Koszul/CoefficientComplex/Basic` | 33 | The Koszul complex with module coefficients: core complex and functoriality |
| `Koszul/CoefficientComplex/Homotopy` | 25 | Structural isomorphisms and homotopy annihilation for coefficient Koszul complexes |
| `Koszul/CoefficientComplex/LongExact` | 23 | Degree-zero homology, coefficient long exact sequence, and witnesses |
| `MiracleFlatness/Hironaka` | 16 | Hironaka's Miracle Flatness, Projectivity, and Freeness Criteria |
| `MiracleFlatness/HochsterEagon` | 24 | Hochster–Eagon Cyclically Pure, Split, and Finite-Group Invariant Descent |
| `MiracleFlatness/VeroneseWitness` | 19 | Quadratic Veronese Quadric Cone Witness and Sharpness of Hironaka Base Regularity |
| `Miyata` | 15 | Splitting-Lifting Modulo Ideal Powers and Miyata's Theorem |
| `PerfectModule` | 59 | Rees–Auslander–Buchsbaum Grade Inequality and Perfect Modules |
| `Permanence/Basic` | 20 | Globally Cohen–Macaulay Modules and Basic Permanence |
| `Permanence/Constructions` | 26 | Completion, Polynomial, Power Series, and Product Permanence for Cohen–Macaulay Rings |
| `Permanence/Flat` | 11 | Flat Base Change and Faithfully Flat Descent for Cohen–Macaulay Modules |
| `PfaffianResolution` | 21 | Explicit Buchsbaum–Eisenbud Minimal Free Resolution of a Codimension-3 Gorenstein Ideal |
| `RationalQuartic` | 24 | Macaulay's Rational Quartic: Determinantal Presentation and Non-Cohen–Macaulayness |
| `SemigroupRing` | 19 | Cohen–Macaulay Simplicial Affine Semigroup Rings |
| `SerreCondition` | 23 | Ambient Ring-Dimension Serre Condition `(S_n)` |
| `SerreCondition/ReflexiveExtension` | 33 | Depth-Two Reflexive Extension, Ambient `(S_2)` Hartogs Uniqueness, and Counterexample |
| `SerreCondition/ReflexiveModule` | 31 | Characterization of Reflexive Modules over Noetherian Normal Domains |
| `SimplicialSemigroup` | 30 | Cohen–Macaulay Simplicial Affine Semigroup Rings |
| `TwistedCubic` | 25 | The Twisted Cubic: Determinantal Presentation and Cohen–Macaulayness |
| `Unmixed/Defs` | 38 | Unmixed, Height-Unmixed, and Height-Generated Ideals |
| `Unmixed/Macaulay` | 21 | Grade–Height Equality, Catenary Complementarity, and Macaulay's Unmixedness Theorem |
| `Unmixed/Witness` | 7 | Concrete Unmixed and Embedded-Component Polynomial Witnesses |

### Peskine–Szpiro Acyclicity Lemma and Buchsbaum–Eisenbud Acyclicity Criterion

`PaperLib.RingTheory.CohenMacaulay.BuchsbaumEisenbud` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/BuchsbaumEisenbud.lean) · 12 public theorems · 2 definitions · 1,219 lines

This file establishes the Peskine–Szpiro acyclicity lemma for bounded complexes of finite modules over a Noetherian local ring and the Buchsbaum–Eisenbud acyclicity criterion for length-3 finite free complexes over a Noetherian commutative ring, together with perfection and Cohen–Macaulay consequences and nontrivial positive/negative witnesses.

**Main declarations**

- `IsLocalRing.ker_eq_bot_of_one_le_depth`: length-1 Peskine–Szpiro acyclicity lemma.
- `IsLocalRing.exact_two_of_depth_ge_of_depth_homology_eq_zero`: Peskine–Szpiro acyclicity lemma for a length-2 complex `0 → M₂ → M₁ → M₀` over a local ring.
- `IsLocalRing.exact_of_depth_ge_of_depth_homology_eq_zero`: Peskine–Szpiro acyclicity lemma for a length-3 complex `0 → M₃ → M₂ → M₁ → M₀` over a local ring.
- `IsLocalRing.exact_of_depth_ge_of_localized_exact`: punctured-spectrum form of the Peskine–Szpiro acyclicity lemma (exactness after localizing at all non-maximal primes).
- `RingTheory.buchsbaumEisenbud_exact_of_depth_minorsIdeal`: Buchsbaum–Eisenbud acyclicity criterion for a length-3 complex of finite free `R`-modules over a Noetherian ring `R`.
- `RingTheory.buchsbaumEisenbud_exact_matrix`: matrix form of the Buchsbaum–Eisenbud criterion stated via `Ideal.span` of `r × r` submatrix determinants.
- `RingTheory.hasProjectiveDimensionLE_quotient_of_buchsbaumEisenbud`: cyclic projective dimension bound `pd_R(R ⧸ I) ≤ 3` from a length-3 Buchsbaum–Eisenbud resolution.
- `RingTheory.isPerfect_of_buchsbaumEisenbud`: perfection of `I = LinearMap.range d₁` under the Buchsbaum–Eisenbud hypotheses with `grade I ≥ 3`.
- `RingTheory.isCohenMacaulay_quotient_of_buchsbaumEisenbud`: Cohen–Macaulayness of `R ⧸ I` when `R` is Cohen–Macaulay.
- `RingTheory.isPerfect_of_buchsbaumEisenbud_matrix`: matrix wrapper producing acyclicity, `pd ≤ 3`, and perfection of `I`.
- `RingTheory.koszulLengthThree_acyclic_and_isPerfect_rat`: positive witness on the length-3 Koszul complex for `(X₀, X₁, X₂)` in `ℚ[X₀, X₁, X₂]`.
- `RingTheory.buchsbaumEisenbud_grade_sharpness_witness_rat`: negative sharpness witness showing failure of acyclicity when the rank condition holds but the grade condition fails.

**Literature-linked results**

- *theorem, exact match* — Peskine–Szpiro acyclicity lemma, Buchsbaum–Eisenbud rank-and-grade acyclicity criterion, and perfection/Cohen–Macaulayness of the cokernel. (6 declarations; Peskine & Szpiro 1973; Buchsbaum & Eisenbud 1973; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Peskine & Szpiro 1973](https://doi.org/10.1007/bf02685877), *Dimension projective finie et cohomologie locale*; [Buchsbaum & Eisenbud 1973](https://doi.org/10.1016/0021-8693(73)90044-6), *What makes a complex exact?*


### Hartshorne's Connectedness Theorem and Punctured Spectra

`PaperLib.RingTheory.CohenMacaulay.Connectedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Connectedness.lean) · 45 public theorems · 6 definitions · 906 lines

In any Noetherian local ring `(R, 𝔪)` with `2 ≤ depth R`, the punctured spectrum `Spec(R) \ {𝔪}` is connected, and consequently in any Cohen–Macaulay local ring no decomposition of `Spec(R)` into two proper Zariski closed subsets intersects in codimension `2` or greater (Hartshorne 1962). We prove the algebraic ideal-sum obstruction directly from a length-`2` regular sequence and local idempotent rigidity (`IsIdempotentElem.eq_zero_or_eq_one_of_isLocalRing`), without assuming `R` is reduced, and construct the sharpness witness of two coordinate planes meeting at a point in `𝔸^4_k` (reduced, `(R_0)`, `(S_1)`, equidimensional of dimension `2`, disconnected punctured spectrum, `depth = 1`, not Cohen–Macaulay) alongside the positive depth-`2` witness `IsLocalRing.AffinePlaneLocalRing`.

**Main declarations**

- `IsLocalRing.le_nilradical_or_le_nilradical_of_two_le_depth`, `IsLocalRing.eq_bot_or_eq_bot_of_two_le_depth`, `PrimeSpectrum.zeroLocus_eq_univ_or_eq_univ_of_two_le_depth`: depth-`2` ideal-sum obstructions.
- `IsLocalRing.isConnected_compl_closedPoint_of_two_le_depth`, `IsLocalRing.connectedSpace_compl_closedPoint_of_two_le_depth`, `Module.IsCohenMacaulay.isConnected_compl_closedPoint`: punctured-spectrum connectedness.
- `Module.IsCohenMacaulay.height_sup_le_one`, `Module.IsCohenMacaulay.ringKrullDim_le_ringKrullDim_quotient_sup_add_one`, `PrimeSpectrum.height_sup_le_one_of_zeroLocus_union_eq_univ`: codimension-one connectedness.
- `IsLocalRing.TwoPlanesAlgebra`, `IsLocalRing.twoPlanesOriginIdeal`, `IsLocalRing.TwoPlanesLocalRing`, `IsLocalRing.twoPlanesLeftIdeal`, `IsLocalRing.twoPlanesRightIdeal`, `IsLocalRing.AffinePlaneLocalRing`: negative and positive punctured-spectrum connectedness witnesses over any field `k`.

**Literature-linked results**

- *theorem, exact match* — Disconnectedness of the punctured spectrum and depth-1 non-Cohen–Macaulayness of the two-planes local ring versus connectedness for the affine plane. (4 declarations; Hartshorne 1962; Eisenbud 1995)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1962](https://doi.org/10.2307/2372986), *Complete Intersections and Connectedness*


### Non-Regular Koszul Obstructions over `k[ε]` and `k[X, Y]`

`PaperLib.RingTheory.CohenMacaulay.CotangentComplex.KoszulObstruction.NonCompleteIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/CotangentComplex/KoszulObstruction/NonCompleteIntersection.lean) · 28 public theorems · 13 definitions · 539 lines

Over any nontrivial commutative ring `k`, this module constructs explicit non-regular presentations with nontrivial second Lichtenbaum–Schlessinger homology `H₂(T_•) ≠ 0`:

1. The dual-number zero-divisor presentation `0 → (ε) → k[ε] → k[ε] ⧸ (ε) → 0`, where `H₂(T_•(k[ε], k[ε], j)) ≃ₗ[k] k` and `H₂(T_•(k[ε], F', j'))` is nontrivial for every projective relation presentation `(F', j')`.
2. The polynomial non-complete-intersection presentation `0 → (X², X Y, Y²) → k[X, Y] → k[X, Y] ⧸ (X², X Y, Y²) → 0`, where `w = (Y², -X Y, 0)` gives a nonzero homology class in `H₂(T_•)` and `H₂(T_•(k[X, Y], F', j'))` is nontrivial for every projective relation presentation `(F', j')`.

**Main declarations**

- `PaperLib.Algebra.Extension.dualNumberIdeal`, `PaperLib.Algebra.Extension.dualNumberExtension`, `PaperLib.Algebra.Extension.dualNumberRelationMap`, `PaperLib.Algebra.Extension.dualNumber_koszulSyzygySubmodule_eq_bot`, `PaperLib.Algebra.Extension.dualNumberQuotEquiv`, `PaperLib.Algebra.Extension.kerSyzygyQuotLinearEquivOfKoszulEqBot`, `PaperLib.Algebra.Extension.dualNumberHomologyTwoEquivB`, `PaperLib.Algebra.Extension.dualNumberHomologyTwoEquiv`, `PaperLib.Algebra.Extension.nontrivial_dualNumber_homology_two`, `PaperLib.Algebra.Extension.nontrivial_dualNumber_homology_two_of_projective`, `PaperLib.Algebra.Extension.nontrivial_dualNumber_ker_lsDiffTwo`: dual-number obstruction.
- `PaperLib.Algebra.Extension.mvPolySqGen`, `PaperLib.Algebra.Extension.mvPolySqIdeal`, `PaperLib.Algebra.Extension.mvPolySqExtension`, `PaperLib.Algebra.Extension.mvPolySqRelationMap`, `PaperLib.Algebra.Extension.mvPolySqSyzygy`, `PaperLib.Algebra.Extension.mvPolySqSyzygy_mem_kerSmulSyzygySubmodule`, `PaperLib.Algebra.Extension.mvPolySqSyzygy_notMem_koszulSyzygySubmodule`, `PaperLib.Algebra.Extension.mvPolySqHomologyClass`, `PaperLib.Algebra.Extension.mvPolySqHomologyClass_ne_zero`, `PaperLib.Algebra.Extension.nontrivial_mvPolySq_ker_lsDiffTwo`, `PaperLib.Algebra.Extension.nontrivial_mvPolySq_homology_two`: polynomial non-complete-intersection Koszul obstruction.

**Literature-linked results**

- *theorem, close match* — Nonvanishing of second Lichtenbaum–Schlessinger homology for non-regular presentations. (2 declarations; Lichtenbaum & Schlessinger 1967)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Kernel Characterization and Antisymmetric Koszul Pairing

`PaperLib.RingTheory.CohenMacaulay.CotangentComplex.KoszulObstruction.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/CotangentComplex/KoszulObstruction/Pairing.lean) · 34 public theorems · 18 definitions · 605 lines

For `P : Algebra.Extension R B` (`0 → I → P → B → 0`, `I = P.ker`) and `j : F →ₗ[P.Ring] P.ker`, this module characterizes `ker(∂₂)` and `H₂(T_•(P, F, j))` as `(U(j) ⊓ I F) / U₀(j)` and constructs the exact Koszul obstruction sequence `⋀[B]^2 (I / I²) → (U(j) ⊓ I F) / (I • U(j)) → ker(∂₂) → 0` (and onto `H₂(T_•)`).

**Main declarations**

- `PaperLib.Algebra.Extension.kerSmulSyzygySubmodule`, `PaperLib.Algebra.Extension.torSyzygyRel`, `PaperLib.Algebra.Extension.TorSyzygy`, `PaperLib.Algebra.Extension.kerSyzygyRel`, `PaperLib.Algebra.Extension.KerSyzygyQuot`, `PaperLib.Algebra.Extension.kerSyzygyQuotEquivQuotient`: `U(j) ⊓ I F` and its `B`-module quotients `(U(j) ⊓ I F) / (I • U(j))` and `(U(j) ⊓ I F) / U₀(j)`.
- `PaperLib.Algebra.Extension.one_tmul_eq_zero_iff_mem_ker_smul_top`, `PaperLib.Algebra.Extension.mk_mem_ker_lsDiffTwo_iff`, `PaperLib.Algebra.Extension.kerLsDiffTwoEquivKerSyzygyQuot`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyTwoEquivKerSyzygyQuot`: kernel and `H₂` identifications with `(U(j) ⊓ I F) / U₀(j)`.
- `PaperLib.Algebra.Extension.koszulCotangentPairing`, `PaperLib.Algebra.Extension.torSyzygyToKerLsDiffTwo`, `PaperLib.Algebra.Extension.torSyzygyToHomologyTwo`, `PaperLib.Algebra.Extension.exact_koszulCotangentPairing_torSyzygyToKerLsDiffTwo`, `PaperLib.Algebra.Extension.exact_koszulCotangentPairing_torSyzygyToHomologyTwo`: antisymmetric Koszul pairing and right-exact Koszul obstruction sequences.

**Literature-linked results**

- *theorem, exact match* — Exactness of the Koszul obstruction sequence identifying H₂(T_•(P, F, j)) as the cokernel of the exterior-square pairing on I / I². (4 declarations; Lichtenbaum & Schlessinger 1967; Illusie 1971)

**Sources**: [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Flat `Tor₁` Identification and Cokernel Formula for `H₂`

`PaperLib.RingTheory.CohenMacaulay.CotangentComplex.KoszulObstruction.TorOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/CotangentComplex/KoszulObstruction/TorOne.lean) · 10 public theorems · 9 definitions · 501 lines

For a surjective `R`-algebra presentation `P : Algebra.Extension R B` (`0 → I → P → B → 0`, `I = P.ker`) and a surjective relation presentation `j : F →ₗ[P.Ring] P.ker` with `[Module.Flat P.Ring F]`, this module follows Lichtenbaum and Schlessinger (1967) in identifying `Tor₁^P(B, M)` with `ker(I ⊗[P] M → P ⊗[P] M)`, upgrading `Tor₁^P(B, I)` to a `B`-linear isomorphism `Tor₁^P(B, I) ≃ₗ[B] (U(j) ⊓ I F) / (I • U(j))`, transporting the antisymmetric Koszul pairing to `⋀[B]^2 (I / I²) →ₗ[B] Tor₁^P(B, I)`, and proving the cokernel identification `H₂(T_•(P, F, j)) ≃ₗ[B] coker(⋀[B]^2 (I / I²) → Tor₁^P(B, I))`.

**Main definitions**

- `PaperLib.Algebra.Extension.torOneEquivKerRTensor`: canonical `P.Ring`-linear isomorphism `Tor₁^P(B, M) ≃ₗ[P.Ring] ker(I ⊗[P] M → P ⊗[P] M)`.
- `PaperLib.Algebra.Extension.torOneKerModuleB`: canonical `B`-module structure on `Tor₁^P(B, I)` induced by `P.Ring → B`.
- `PaperLib.Algebra.Extension.torOneKerEquivTorSyzygy`, `PaperLib.Algebra.Extension.torOneKerLinearEquivB`: flat `P.Ring`-linear and `B`-linear identifications `Tor₁^P(B, I) ≃ₗ[B] (U(j) ⊓ I F) / (I • U(j))`.
- `PaperLib.Algebra.Extension.koszulCotangentToTorOne`: transported antisymmetric Koszul pairing `⋀[B]^2 (I / I²) →ₗ[B] Tor₁^P(B, I)`.
- `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyTwoEquivTorOneCoker`: canonical `B`-linear cokernel identification `H₂(T_•(P, F, j)) ≃ₗ[B] coker(⋀[B]^2 (I / I²) → Tor₁^P(B, I))`.

**Main results**

- `PaperLib.Algebra.Extension.smul_torOne_eq_zero_of_mem_ker`: every element of `P.ker` annihilates `Tor₁^P(B, M)`.
- `PaperLib.Algebra.Extension.torOneKerModuleB_smul`, `PaperLib.Algebra.Extension.torOneKerModuleB_algebraMap_smul`, `PaperLib.Algebra.Extension.torOneKerIsScalarTower`: scalar action and scalar tower compatibility laws for the induced `B`-module structure on `Tor₁^P(B, I)`.
- `PaperLib.Algebra.Extension.torOneKerLinearEquivB_apply`, `PaperLib.Algebra.Extension.torOneKerLinearEquivB_symm_apply`: evaluation formulas relating `torOneKerLinearEquivB` and `torOneKerEquivTorSyzygy`.
- `PaperLib.Algebra.Extension.koszulCotangentToTorOne_apply`, `PaperLib.Algebra.Extension.torOneKerLinearEquivB_koszulCotangentToTorOne`: evaluation and intertwining laws for `koszulCotangentToTorOne`.
- `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyTwoEquivTorOneCoker_symm_mk` and `lichtenbaumSchlessingerHomologyTwoEquivTorOneCoker_apply_torSyzygyToHomologyTwo` (in `PaperLib.Algebra.Extension`): canonical quotient evaluation and section formulas for `lichtenbaumSchlessingerHomologyTwoEquivTorOneCoker`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*


### Weakly Regular Sequence Vanishing and Two-Term Collapse

`PaperLib.RingTheory.CohenMacaulay.CotangentComplex.KoszulObstruction.WeaklyRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/CotangentComplex/KoszulObstruction/WeaklyRegular.lean) · 19 public theorems · 15 definitions · 431 lines

For a surjective `R`-algebra extension `0 → I → P → B → 0` (`P : Algebra.Extension R B`) whose kernel `I = P.ker` is generated by a weakly regular sequence `f : Fin r → P.Ring`, this module proves vanishing of `Ū(j)`, `ker(∂₂)`, and `H₂(T_•(P, F', j'))` for every projective relation presentation, constructs the free `B`-basis of `P.Cotangent = I / I²`, establishes the chain isomorphism `T_•(P, P^r, j) ≅ naiveCotangentComplex P`, and upgrades `T_•(P, P^r, j)` to a projective resolution of `Ω[B⁄R]`.

**Main declarations**

- `PaperLib.Algebra.Extension.ofQuotient`, `PaperLib.Algebra.Extension.ofQuotient_ker`, `PaperLib.Algebra.Extension.ofQuotientCotangentEquiv`: canonical quotient extension `0 → I → A → A ⧸ I → 0` and its conormal identification `(ofQuotient R I).Cotangent ≃ₗ[A ⧸ I] I.Cotangent`.
- `PaperLib.Algebra.Extension.seqRelationMap`, `PaperLib.Algebra.Extension.seqRelationMap_surjective`, `PaperLib.Algebra.Extension.subsingleton_reducedSyzygy_of_isWeaklyRegular`, `PaperLib.Algebra.Extension.subsingleton_ker_lsDiffTwo_of_isWeaklyRegular`, `PaperLib.Algebra.Extension.lsToCotangentEquivOfSubsingleton`, `PaperLib.Algebra.Extension.cotangentBasisOfIsWeaklyRegular`, `PaperLib.Algebra.Extension.cotangentBasisOfIsWeaklyRegular_eq_toCotangent`: weakly regular vanishing of `Ū(j)` and `ker(∂₂)`, and the conormal basis of `I / I²`.
- `PaperLib.Algebra.Extension.subsingleton_homology_two_of_isWeaklyRegular`, `PaperLib.Algebra.Extension.isZero_homology_two_of_isWeaklyRegular`, `PaperLib.Algebra.Extension.naiveCotangentComplex`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerIsoNaive`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerIsoNaiveOfIsWeaklyRegular`, `PaperLib.Algebra.Extension.projectiveResolutionOfSubsingleton`, `PaperLib.Algebra.Extension.projectiveResolutionOfIsWeaklyRegular`: vanishing of `H₂`, two-term collapse, and projective resolution of `Ω[B⁄R]`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of U / U₀, ker(∂₂), and H₂(T_•) when the defining ideal of a presentation is generated by a weakly regular sequence. (4 declarations; Lichtenbaum & Schlessinger 1967; Illusie 1971; Eisenbud 1995)

**Sources**: [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Lichtenbaum–Schlessinger Truncated Cotangent Complexes

`PaperLib.RingTheory.CohenMacaulay.CotangentComplex.LichtenbaumSchlessinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/CotangentComplex/LichtenbaumSchlessinger.lean) · 60 public theorems · 36 definitions · 1,071 lines

For a surjective `R`-algebra presentation `0 → I → P → B → 0` (`P : Algebra.Extension R B`) and `j : F →ₗ[P.Ring] P.ker`, this module constructs the Lichtenbaum–Schlessinger complex `T_•(P, F, j)` and proves its `H₀, H₁, H₂` identifications, lift homotopies, and projective `H₂` invariance.

**Main declarations**

- `PaperLib.Algebra.Extension.syzygySubmodule`, `PaperLib.Algebra.Extension.koszulSyzygyMap`, `PaperLib.Algebra.Extension.koszulSyzygySubmodule`: first syzygies `U(j) = ker j`, degree-two Koszul differential `κ_j : ⋀[P.Ring]^2 F →ₗ[P.Ring] F`, and Koszul syzygy submodule `U₀(j) = im(κ_j)`.
- `PaperLib.Algebra.Extension.ReducedSyzygy`, `PaperLib.Algebra.Extension.reducedSyzygyEquivQuotient`, `PaperLib.Algebra.Extension.syzygyQuotKoszulEquivKoszulHomologyOne`, `PaperLib.Algebra.Extension.reducedSyzygyEquivKoszulHomologyOne`: reduced syzygy quotient `Ū(j)` with its `B`-module structure and `P.Ring`-linear identification `Ū(j) ≃ₗ[P.Ring] H₁(K_•(j°))`.
- `PaperLib.Algebra.Extension.lsDiffTwo`, `PaperLib.Algebra.Extension.lsToCotangent`, `PaperLib.Algebra.Extension.lsDiffOne`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerComplex`: differentials `∂₂`, `∂₁`, conormal map `j̄`, and three-term chain complex `T_•(P, F, j)` in `ChainComplex (ModuleCat B) ℕ`.
- `PaperLib.Algebra.Extension.lsToCotangent_surjective`, `PaperLib.Algebra.Extension.exact_lsDiffTwo_lsToCotangent`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyZeroEquiv`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyOneEquiv`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyOneEquivOfFormallySmooth`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyTwoEquiv`: conormal exactness and `H₀, H₁, H₂`.
- `PaperLib.Algebra.Extension.reducedSyzygyMap`, `PaperLib.Algebra.Extension.lsHomotopyComponent`, `PaperLib.Algebra.Extension.kerLsDiffTwoMap`, `PaperLib.Algebra.Extension.kerLsDiffTwoEquiv`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerMap`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomotopy`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomotopyEquiv`, `PaperLib.Algebra.Extension.lichtenbaumSchlessingerHomologyTwoCongr`: lift homotopy and `H₂` invariance.

**Literature-linked results**

- *theorem, exact match* — Chain-map functoriality, chain-homotopy independence of presentation lifts, and canonical identification of H₂(T_•). (5 declarations; Lichtenbaum & Schlessinger 1967; Weibel 1994)

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Determinantal Syzygies, Laplace Expansion Vectors, and Kurano Generators

`PaperLib.RingTheory.CohenMacaulay.DeterminantalSyzygy.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/DeterminantalSyzygy/Defs.lean) · 58 public theorems · 21 definitions · 982 lines

This module develops the foundational algebra of determinantal syzygies of a matrix `D : Matrix (Fin M) (Fin N) S` over a commutative ring `S`. Given a minor size `t : ℕ`, we index the `t × t` minors of `D` by `PaperLib.Matrix.MinorIdx M N t`, construct the minor evaluation linear map `PaperLib.Matrix.minorEvalLinearMap` and its kernel `PaperLib.Matrix.minorSyzygyModule`, formalize the row and column Laplace expansion vectors together with Type I (repeated-row and repeated-column) and Type II (row-difference and row-column-difference) determinantal syzygies, and define the four Kurano generator sets `PaperLib.Matrix.kuranoS1`, `PaperLib.Matrix.kuranoS2`, `PaperLib.Matrix.kuranoS3`, `PaperLib.Matrix.kuranoS4` and their union `PaperLib.Matrix.kuranoGeneratorSet`.

**Main declarations**

- `PaperLib.Matrix.MinorIdx`: index structure `(I, J)` of `t`-element row and column subsets of `Fin M` and `Fin N`, with `PaperLib.Matrix.MinorIdx.equivPowersetCardProd` and `PaperLib.Matrix.MinorIdx.card`.
- `PaperLib.Matrix.MinorIdx.IsBottomBlock`, `PaperLib.Matrix.SupportMinorIdx`: predicate and subtype for `(r + 1) × (r + 1)` minors of an `(m + r) × n` matrix that involve all of the last `r` rows, with `PaperLib.Matrix.MinorIdx.isBottomBlock_iff_exists_topRow`, `PaperLib.Matrix.MinorIdx.isBottomBlock_iff_existsUnique_topRow'`, and `PaperLib.Matrix.card_supportMinorIdx`.
- `PaperLib.Matrix.orderedSubmatrix`, `PaperLib.Matrix.minorAt`: the `t × t` ordered submatrix and minor determinant associated to sorted row and column finsets, with ring-homomorphism compatibility `PaperLib.Matrix.map_orderedSubmatrix` and `PaperLib.Matrix.map_minorAt`.
- `PaperLib.Matrix.minorEvalLinearMap`, `PaperLib.Matrix.minorSyzygyModule`: the `S`-linear evaluation map sending a formal linear combination of `t × t` minors to `S` and its syzygy kernel submodule.
- `PaperLib.Matrix.eraseOrderEmb`, `PaperLib.Matrix.card_eraseOrderEmb`, `PaperLib.Matrix.orderEmbOfFin_eraseOrderEmb`, `PaperLib.Matrix.eraseOrderEmb_injective`: erasing the `a`-th element of a sorted `(t + 1)`-element finset and identifying its order embedding with `a.succAboveOrderEmb.trans (I.orderEmbOfFin hI)`.
- `PaperLib.Matrix.repeatedRowSyzygy`, `PaperLib.Matrix.repeatedColSyzygy`, `PaperLib.Matrix.rowExpansionVec`, `PaperLib.Matrix.colExpansionVec`, `PaperLib.Matrix.rowDiffSyzygy`, `PaperLib.Matrix.rowColDiffSyzygy`: formal Laplace expansion vectors and Type I / Type II determinantal syzygies, together with their Laplace evaluation identities and syzygy-module membership theorems.
- `PaperLib.Matrix.sum_rowExpansionVec_eq_sum_colExpansionVec`, `PaperLib.Matrix.rowColDiffSyzygy_zero_eq_sub_sum`, `PaperLib.Matrix.rowExpansionVec_sub_colExpansionVec_mem_span`: double-counting identity for row and column Laplace expansion vectors and reduction of all Type II syzygies to the reduced `a ≠ 0`, `b ≠ 0` differences.
- `PaperLib.Matrix.kuranoS1`, `PaperLib.Matrix.kuranoS2`, `PaperLib.Matrix.kuranoS3`, `PaperLib.Matrix.kuranoS4`, `PaperLib.Matrix.kuranoGeneratorSet`, `PaperLib.Matrix.kuranoGeneratorSet_subset_minorSyzygyModule`, `PaperLib.Matrix.image_comp_kuranoGeneratorSet`: the four Kurano generator families, their inclusion in the determinantal syzygy module, and their invariance under ring specialization.

**Sources**: [Bruns & Vetter 1988](https://doi.org/10.1007/bfb0080378), *Determinantal Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Kurano 1989](https://doi.org/10.1016/0021-8693(89)90140-3), *The first syzygies of determinantal ideals*; [Akin, Buchsbaum & Weyman 1981](https://doi.org/10.1016/0001-8708(81)90055-4), *Resolutions of determinantal ideals: The submaximal minors*


### The Eagon–Northcott Complex and Unit-Minor Exactness

`PaperLib.RingTheory.CohenMacaulay.EagonNorthcott.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/EagonNorthcott/Complex.lean) · 14 public theorems · 15 definitions · 1,498 lines

This module constructs the Eagon–Northcott complex `E_•(M)` associated with an `r × n` matrix `M` over an arbitrary commutative ring `R`, verifies `d_k ∘ d_{k+1} = 0`, identifies `im d_1` with the ideal of `r × r` minors of `M`, establishes localization compatibility and `GL_r`-equivariance, and proves unit-minor exactness over any commutative ring `R`.

**Main declarations**

- `Matrix.ENIndex`, `Matrix.ENModule`: combinatorial basis indices and free modules of `E_•(M)`.
- `Matrix.enSign`, `Matrix.enDiffCoeff`, `Matrix.enDiffZero`, `Matrix.enDiffSucc`, `Matrix.enDiff`: differentials of `E_•(M)` with definitional unfolding and `@[simp, grind =]` lemmas.
- `Matrix.enDiff_comp_enDiff`: chain-complex identity `d_k ∘ d_{k+1} = 0`.
- `Matrix.range_enDiffZero`: `LinearMap.range (enDiffZero M) =` `(LinearMap.range Mᵀ.mulVecLin).minorsIdeal r`.
- `Matrix.exact_localizedModule_enDiff_iff`, `Matrix.injective_localizedModule_enDiff_iff`: base-change compatibility of exactness and injectivity under localization.
- `Matrix.exact_enDiff_of_isUnit_det_submatrix`: unit-minor exactness of `E_•(M)` over any commutative ring.

**Literature-linked results**

- *theorem, exact match* — Square-zero law d² = 0, identification of im(d₀) with the ideal of maximal r × r minors, and exactness when some r × r minor is a unit. (3 declarations; Eagon & Northcott 1962; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Eagon & Northcott 1962](https://doi.org/10.1098/rspa.1962.0170), *Ideals defined by matrices and a certain complex associated with them*


### Peskine–Szpiro Acyclicity and the Eagon–Northcott Theorem

`PaperLib.RingTheory.CohenMacaulay.EagonNorthcott.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/EagonNorthcott/Theorem.lean) · 13 public theorems · 2 definitions · 1,149 lines

This module proves the Peskine–Szpiro acyclicity lemma for bounded complexes of finite free modules over Noetherian local rings, derives the Eagon–Northcott height bound and exactness/perfection/Cohen–Macaulay/unmixedness theorem over Cohen–Macaulay rings using the Eagon–Northcott complex `PaperLib.RingTheory.CohenMacaulay.EagonNorthcott.Complex`, records the Serre `(R₁)` + Cohen–Macaulay normality and radicality bridge, and provides concrete `2 × 3` polynomial matrix witnesses.

**Main declarations**

- `IsLocalRing.exact_of_localizedModule_exact_of_le_depth`: Peskine–Szpiro acyclicity lemma for bounded complexes of finite free modules over a Noetherian local ring.
- `projectiveDimension_quotient_le_of_exact_projective`: bounded projective resolution yields `pd_R(F 0 ⧸ im d_0) ≤ s`.
- `Matrix.height_le_of_mem_minimalPrimes_minorsIdeal`, `Matrix.eagonNorthcott_exact`, `Matrix.height_minorsIdeal_eq`, `Matrix.isPerfect_minorsIdeal`, `Matrix.isCohenMacaulay_quotient_minorsIdeal`, `Matrix.isUnmixed_minorsIdeal`: the Eagon–Northcott theorems over Cohen–Macaulay rings.
- `TauCeti.Ring.IsCohenMacaulay.satisfiesSerreS`, `TauCeti.Ring.IsCohenMacaulay.isReduced_and_normal_of_satisfiesSerreR_one`, `Ideal.isRadical_of_isCohenMacaulay_quotient_of_satisfiesSerreR_one`: Serre `(R₁)` + Cohen–Macaulay bridge.
- `Matrix.eagonNorthcott_positive_witness_rat`, `Matrix.eagonNorthcott_negative_witness_rat`: concrete `2 × 3` polynomial matrix witnesses over `ℚ[X₀, X₁]`.

**Literature-linked results**

- *theorem, exact match* — Eagon–Northcott height bound, acyclicity of E_•(M), perfection, Cohen–Macaulayness of R / I_r(M), and unmixedness of maximal-minor ideals. (6 declarations; Eagon & Northcott 1962; Peskine & Szpiro 1973; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Eagon & Northcott 1962](https://doi.org/10.1098/rspa.1962.0170), *Ideals defined by matrices and a certain complex associated with them*; [Peskine & Szpiro 1973](https://doi.org/10.1007/bf02685877), *Dimension projective finie et cohomologie locale*


### Equidimensionality and Product Decomposition of Cohen–Macaulay Affine Algebras

`PaperLib.RingTheory.CohenMacaulay.Equidimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Equidimensional.lean) · 14 public theorems · 6 definitions · 626 lines

This file defines equidimensionality of commutative rings (`Ring.IsEquidimensional`), connects it to `TauCeti.IsPureDimensional` on `PrimeSpectrum`, proves that every connected Cohen–Macaulay finitely generated algebra over a field is equidimensional with constant maximal-ideal height, and establishes the finite product decomposition of every Cohen–Macaulay affine `k`-algebra into nontrivial equidimensional connected Cohen–Macaulay affine `k`-algebras.

**Main declarations**

- `Ring.IsEquidimensional`: a commutative ring `R` is equidimensional if every minimal prime `p ∈ minimalPrimes R` satisfies `ringKrullDim (R ⧸ p) = ringKrullDim R`.
- `Ring.isEquidimensional_def`, `Ring.isEquidimensional_iff`, `RingEquiv.isEquidimensional_iff`, `Ring.isEquidimensional_of_isDomain`, `Ring.isPureDimensional_primeSpectrum_iff_isEquidimensional`.
- `Ring.isEquidimensional_of_isCohenMacaulay_of_isLocalRing`: every Cohen–Macaulay local ring is equidimensional.
- `Ring.exists_dim_of_isCohenMacaulay_of_connectedSpace`, `Ring.isEquidimensional_of_isCohenMacaulay_of_connectedSpace`: a connected Cohen–Macaulay finitely generated `k`-algebra is equidimensional, pure-dimensional of some finite dimension `d : ℕ`, and all its maximal ideals have height `d`.
- `Ring.exists_equidimensional_quotient_prod_algEquiv_of_isCohenMacaulay`, `Ring.exists_equidimensional_prod_algEquiv_of_isCohenMacaulay`, `Ring.cohenMacaulay_prod_and_affine_decomposition`: binary product permanence and finite equidimensional product decomposition for Cohen–Macaulay affine `k`-algebras.
- `Ring.isCohenMacaulay_and_isEquidimensional_polynomial_rat`, `Ring.isCohenMacaulay_and_not_isEquidimensional_polynomial_rat_prod_rat`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Equidimensionality of local and connected affine Cohen–Macaulay rings and finite-product decomposition into equidimensional components. (4 declarations; Matsumura 1987; Bruns & Herzog 1998)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Fiber Products of Local Rings and Cohen–Macaulayness

`PaperLib.RingTheory.CohenMacaulay.FiberProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/FiberProduct.lean) · 32 public theorems · 1 definitions · 649 lines

Given commutative rings `R : Type u`, `S : Type v`, and `Q : Type w` across independent universes with ring homomorphisms `f : R →+* Q` and `g : S →+* Q`, let `T = f.pullback g` be their fiber product with projections `α = f.pullbackFst g : T →+* R` and `β = f.pullbackSnd g : T →+* S`. Building directly on `PaperLib.RingTheory.LocalRing.Pullback` and `Mathlib.RingTheory.LocalRing.Pullback`, this module establishes the structural, dimensional, depth, and Cohen–Macaulay properties of fiber products (Ananthnarayan–Avramov–Moore, 2012):

1. **Kernels, ideal sum, and closed-point overlap**: `ker α ⊓ ker β = ⊥`, `ker α * ker β = ⊥`, `ker (f.comp α) = ker α ⊔ ker β`, `T ⧸ (ker α ⊔ ker β) ≃+* Q` for surjective `f, g`, `V(ker α) ∪ V(ker β) = Spec(T)`, and `V(ker α) ∩ V(ker β) = {closedPoint T}` when `T` is local and `Q` is a nontrivial Artinian ring.
2. **Krull dimension**: `ringKrullDim (f.pullback g) = max (ringKrullDim R) (ringKrullDim S)` for arbitrary commutative rings `R, S` and surjective `f, g` onto a semiring `Q`, specializing to `dim T = 1` when `dim R = dim S = 1`.
3. **Positive depth and Cohen–Macaulayness**: when `R, S` are Noetherian local rings with `1 ≤ depth R` and `1 ≤ depth S` and `f, g` are surjective onto a nontrivial Artinian ring `Q`, nilpotency of `𝔪_Q` gives `k > 0` with `𝔪_Q ^ k = ⊥`, so lifting regular `x ∈ 𝔪_R`, `y ∈ 𝔪_S` yields regular `(x ^ k, y ^ k) ∈ 𝔪_T` and `1 ≤ depth T`. Combined with `dim T = 1`, this gives `Module.IsCohenMacaulay T T` and `TauCeti.Ring.IsCohenMacaulay T`.
4. **Concrete and sharpness witnesses**: over any field `K` (and `ℚ`), `K⟦X⟧ ×_K K⟦X⟧` is a non-domain, 1-dimensional Cohen–Macaulay Noetherian local ring with `depth = 1`, `ker α ≠ ⊥`, `ker β ≠ ⊥`, and `ker α ⊔ ker β = 𝔪_T`; conversely, `K⟦X⟧ ×_K K[ε]` has `dim = 1` and `depth = 0`, showing sharpness of the `1 ≤ depth S` hypothesis.

**Main declarations**

- `RingHom.ker_pullbackFst_inf_ker_pullbackSnd`, `RingHom.ker_pullbackFst_mul_ker_pullbackSnd`, `RingHom.ker_comp_pullbackFst_eq_sup`, `RingHom.quotientKerPullbackSupEquiv`, `RingHom.zeroLocus_ker_pullbackFst_union_ker_pullbackSnd`, `RingHom.zeroLocus_ker_pullbackFst_inter_ker_pullbackSnd`.
- `RingHom.ringKrullDim_pullback_eq_max`, `RingHom.ringKrullDim_pullback_eq_one`.
- `RingHom.exists_pow_mem_maximalIdeal_isSMulRegular_pullback`, `RingHom.one_le_depth_pullback`, `RingHom.isCohenMacaulay_self_pullback`, `RingHom.isCohenMacaulay_pullback`, `RingHom.isCohenMacaulay_pullback_of_isCohenMacaulay`.
- `PowerSeries.instIsLocalRingPullbackConstantCoeff`, `PowerSeries.ringKrullDim_pullback_constantCoeff`, `PowerSeries.depth_pullback_constantCoeff`, `PowerSeries.isCohenMacaulay_pullback_constantCoeff`, `PowerSeries.pullback_constantCoeff_rat_witness`, `PowerSeries.ringKrullDim_pullback_dualNumber`, `PowerSeries.depth_pullback_dualNumber`, `PowerSeries.not_isCohenMacaulay_pullback_dualNumber`, `PowerSeries.not_isCohenMacaulay_pullback_dualNumber_rat`.

**Literature-linked results**

- *theorem, close match* — Cohen–Macaulayness of 1D fiber products over a common residue field versus non-Cohen–Macaulayness over dual numbers. (3 declarations; Nasseh & Sather-Wagstaff 2017; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Nasseh & Sather-Wagstaff 2017](https://doi.org/10.1090/proc/13633), *Vanishing of Ext and Tor over fiber products*


### Finite Cohen–Macaulay Type and the Auslander–Huneke–Leuschke Theorem

`PaperLib.RingTheory.CohenMacaulay.FiniteType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/FiniteType.lean) · 21 public theorems · 10 definitions · 856 lines

This file defines **finite Cohen–Macaulay representation type** (`IsLocalRing.IsFiniteCMType`) for a commutative local ring `(R, 𝔪)` via representative sets of indecomposable maximal Cohen–Macaulay modules (`IsLocalRing.IsIndecomposableMCMRepSet`), without completeness, Henselianity, or algebraically closed residue field assumptions.

**Main declarations**

- `IsLocalRing.IsIndecomposableMCMRepSet`, `IsLocalRing.isIndecomposableMCMRepSet_iff`: representative set of indecomposable maximal Cohen–Macaulay `R`-modules in `ModuleCat.{u} R`.
- `IsLocalRing.IsFiniteCMType`, `IsLocalRing.isFiniteCMType_iff`: finite Cohen–Macaulay type.
- `IsLocalRing.IsFiniteCMType.exists_infinitely_many_linearEquiv`: pigeonhole principle for sequences of maximal Cohen–Macaulay modules with bounded minimal generator count.
- `IsLocalRing.pushoutRel`, `IsLocalRing.pushoutMod`, `IsLocalRing.pushoutIn`, `IsLocalRing.pushoutProj`, `IsLocalRing.IsFiniteCMType.exists_pushout_splits`: pushout along multiplication by `x ^ n` and splitting under finite CM type.
- `IsLocalRing.IsFiniteCMType.isRegularLocalRing_localization`: **isolated singularity theorem** (`R_𝔭` is a regular local ring for every prime `𝔭 ≠ 𝔪`).
- `IsLocalRing.IsFiniteCMType.satisfiesSerreR_one`, `IsLocalRing.IsFiniteCMType.isIntegrallyClosed`, `IsLocalRing.IsFiniteCMType.isDomain`, `IsLocalRing.IsFiniteCMType.minimalPrimes_eq_singleton`: normality and domain consequences when `2 ≤ ringKrullDim R`.
- `IsLocalRing.isFiniteCMType_of_field`, `IsLocalRing.isFiniteCMType_rat`, `IsLocalRing.not_isIndecomposableMCMRepSet_empty_rat`, `IsLocalRing.not_isIndecomposableMCMRepSet_prod_rat`: positive and negative examples.

**Literature-linked results**

- *theorem, exact match* — Auslander–Huneke–Leuschke isolated-singularity theorem: every non-maximal prime localization of a finite-CM-type local ring is regular. (4 declarations; Auslander 1986; Huneke & Leuschke 2002; Leuschke & Wiegand 2012)

**Sources**: [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Yoshino 1990](https://doi.org/10.1017/cbo9780511600685), *Cohen-Macaulay Modules over Cohen-Macaulay Rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander 1986](https://doi.org/10.1007/bfb0075297), *Isolated singularities and existence of almost split sequences*; [Huneke & Leuschke 2002](https://doi.org/10.1007/s00208-002-0343-3), *Two theorems about maximal Cohen-Macaulay modules*


### Homogeneous Specialization Height Bounds and Global Regularity

`PaperLib.RingTheory.CohenMacaulay.HomogeneousSpecialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/HomogeneousSpecialization.lean) · 25 public theorems · 1 definitions · 956 lines

This module develops homogeneous specialization height and grade lower bounds and global regular-sequence criteria for positively weighted-homogeneous ideals in polynomial rings over a field:

- **Weighted-homogeneous prime containment in the irrelevant ideal**: For a positive weight function `w : σ → ℕ` (`∀ i, 0 < w i`) on `MvPolynomial σ K` over a field `K`, every element of positive weighted degree lies in the irrelevant maximal ideal `RingHom.ker (MvPolynomial.constantCoeff : MvPolynomial σ K →+* K)` (equal to `MvPolynomial.idealOfVars σ K`), every proper weighted-homogeneous ideal is contained in it, and consequently every minimal prime of a weighted-homogeneous ideal is weighted-homogeneous and lies in `RingHom.ker MvPolynomial.constantCoeff`. We also provide span and graded-matrix minor homogeneity lemmas (`Ideal.isHomogeneous_span_weightedHomogeneous`, `Matrix.isWeightedHomogeneous_det_submatrix_of_graded`, `Ideal.isHomogeneous_minorsIdeal_of_graded_matrix`).
- **Homogeneous specialization height and grade lower bounds**: If `φ : MvPolynomial σ K →ₐ[K] MvPolynomial τ K` is a surjective `K`-algebra homomorphism whose kernel lies in the irrelevant ideal and is generated by at most `Fintype.card σ - Fintype.card τ` elements, and `I` is a weighted-homogeneous ideal whose image `I.map φ.toRingHom` has radical containing the irrelevant ideal of `MvPolynomial τ K`, then `(Fintype.card τ : ℕ∞) ≤ I.height` and `(Fintype.card τ : ℕ∞) ≤ I.depth (ModuleCat.of (MvPolynomial σ K) (MvPolynomial σ K))` (with both radical and prime-ideal formulations, plus a concrete variable-specialization constructor `MvPolynomial.exists_finset_ker_aeval_of_injection`).
- **Global regularity from prefix heights and positive-weight homogeneity**: Over any Noetherian Cohen–Macaulay ring `R`, a list `rs : List R` with `Ideal.ofList rs ≠ ⊤` whose every prefix `rs.take k` has height at least `k` is a global `R`-regular sequence (`TauCeti.Ring.IsCohenMacaulay.isRegular_of_forall_take_le_height`). In positively weighted polynomial rings `MvPolynomial σ K`, any list `rs` of positive-weight homogeneous polynomials with `(rs.length : ℕ∞) ≤ (Ideal.ofList rs).height` is automatically globally regular (`MvPolynomial.isRegular_of_isWeightedHomogeneous_of_le_height`).
- **Nontrivial positive and negative witnesses**: A positive witness in `ℚ[x₀, x₁, x₂, x₃]` specializing `x₃ ↦ x₀` to certify height `≥ 3`, depth `≥ 3`, and global regularity for `[x₀ ^ 2 + x₁ * x₃, x₁ ^ 2, x₂ ^ 2]`, and a negative sharpness witness showing that dropping homogeneity fails for `(x₂ - 1)` in `ℚ[x₀, x₁, x₂]`.

**Main declarations**

- `MvPolynomial.ker_constantCoeff_eq_span_range_X`, `MvPolynomial.mem_ker_constantCoeff_of_isWeightedHomogeneous_of_pos`, `Ideal.IsHomogeneous.le_ker_constantCoeff_of_ne_top`, `Ideal.IsHomogeneous.mem_minimalPrimes_le_ker_constantCoeff`, `Ideal.isHomogeneous_span_weightedHomogeneous`, `Matrix.isWeightedHomogeneous_det_submatrix_of_graded`, `Matrix.isWeightedHomogeneous_det_submatrix_of_graded'`, `Ideal.isHomogeneous_minorsIdeal_of_graded_matrix`, `Ideal.isHomogeneous_minorsIdeal_of_graded_matrix'`.
- `MvPolynomial.surjective_aeval_of_injection`, `MvPolynomial.ker_aeval_le_ker_constantCoeff`, `MvPolynomial.exists_finset_ker_aeval_of_injection`, `MvPolynomial.exists_le_finset_ker_aeval_of_injection`, `Ideal.IsHomogeneous.card_le_height_of_specialization`, `Ideal.IsHomogeneous.card_le_height_of_specialization_prime`, `Ideal.IsHomogeneous.card_le_depth_of_specialization`, `Ideal.IsHomogeneous.card_le_depth_of_specialization_prime`, `Ideal.IsHomogeneous.card_le_height_of_aeval_injection_prime`, `Ideal.IsHomogeneous.card_le_depth_of_aeval_injection_prime`.
- `TauCeti.Ring.IsCohenMacaulay.isRegular_of_forall_take_le_height`, `MvPolynomial.isRegular_of_isWeightedHomogeneous_of_le_height`.
- `MvPolynomial.homogeneousSpecialization_witness_height`, `MvPolynomial.homogeneousSpecialization_witness_depth`, `MvPolynomial.homogeneousSpecialization_witness_isRegular`, `MvPolynomial.nonHomogeneous_specialization_counterexample`.

**Literature-linked results**

- *theorem, exact match* — Height and grade lower bounds under homogeneous specialization and equivalence between height and regularity for weighted-homogeneous sequences in polynomial rings. (4 declarations; Bruns & Herzog 1998; Eisenbud 1995)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### The Koszul complex with module coefficients: core complex and functoriality

`PaperLib.RingTheory.CohenMacaulay.Koszul.CoefficientComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Koszul/CoefficientComplex/Basic.lean) · 33 public theorems · 7 definitions · 476 lines

For a commutative ring `R`, an `R`-module `M`, an `R`-linear functional `φ : Module.Dual R M`, and a coefficient `R`-module `N`, tensoring the exterior Koszul complex `K(φ)` over `R` with `N` yields the homological Koszul complex `K(φ; N)` with `n`-th chain module `⋀[R]^n M ⊗[R] N` and boundary operator `koszulModuleDifferential φ N n = d_n^φ ⊗ id_N`.

**Main definitions**

- `PaperLib.koszulModuleDifferential`: the tensored Koszul differential `d_n^φ ⊗ id_N : (⋀[R]^(n + 1) M ⊗[R] N) →ₗ[R] (⋀[R]^n M ⊗[R] N)`.
- `PaperLib.koszulModuleComplex`: the `ℕ`-indexed homological chain complex `K(φ; N)` in `ChainComplex (ModuleCat R) ℕ`.
- `PaperLib.koszulModuleComplex.mapLeft` and `PaperLib.koszulModuleComplex.mapLeftIso`: covariant functoriality in `(M, φ)` for `R`-linear maps `g : M →ₗ[R] M'` satisfying `ψ ∘ₗ g = φ`.
- `PaperLib.koszulModuleComplex.mapRight` and `PaperLib.koszulModuleComplex.mapRightIso`: covariant functoriality in the coefficient `R`-module `N`.
- `PaperLib.koszulModuleFunctor`: the covariant `R`-linear additive functor `ModuleCat R ⥤ ChainComplex (ModuleCat R) ℕ`.

**Main results**

- `PaperLib.koszulModuleDifferential_comp_koszulModuleDifferential` and `PaperLib.koszulModuleComplex.exactAt_succ_iff`: square-zero differential law and positive-degree exactness criterion for `K(φ; N)`.
- `PaperLib.lid_zeroEquiv_rTensor_comp_koszulModuleDifferential_zero` and `PaperLib.map_range_koszulModuleDifferential_zero`: identification of the degree-zero differential and its image `LinearMap.range φ • (⊤ : Submodule R N)` under `⋀[R]^0 M ⊗[R] N ≃ₗ[R] N`.
- `PaperLib.koszulModuleDifferential_comp_map_left`, `PaperLib.lTensor_comp_koszulModuleDifferential`, and `PaperLib.koszulModuleComplex.mapLeft_comp_mapRight`: naturality of the differential and commutativity of left and right functoriality.
- `PaperLib.koszulModuleDifferential_comp_wedgeLeft_rTensor_zero` and `PaperLib.wedgeLeft_rTensor_comp_koszulModuleDifferential_add`: exterior-multiplication homotopy identities `d_0^{φ, N} ∘ (wedgeLeft m 0 ⊗ id_N) = φ(m) • id` and `(wedgeLeft m n ⊗ id_N) ∘ d_n^{φ, N} + d_{n+1}^{φ, N} ∘ (wedgeLeft m (n + 1) ⊗ id_N) = φ(m) • id`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Structural isomorphisms and homotopy annihilation for coefficient Koszul complexes

`PaperLib.RingTheory.CohenMacaulay.Koszul.CoefficientComplex.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Koszul/CoefficientComplex/Homotopy.lean) · 25 public theorems · 7 definitions · 467 lines

This file establishes canonical structural isomorphisms and exterior-multiplication homotopy annihilation for the coefficient Koszul complex `K(φ; N)`:

- unit coefficients `K(φ; R) ≅ K(φ)` and `H_n(K(φ; R)) ≃ₗ[R] H_n(K(φ))`;
- binary products `K(φ; N₁ × N₂) ≅ K(φ; N₁) ⊞ K(φ; N₂)` and `H_n(K(φ; N₁ × N₂)) ≃ₗ[R] H_n(K(φ; N₁)) × H_n(K(φ; N₂))`;
- reindexing permutations `K(x ∘ e; N) ≅ K(x; N)` and `H_n(K(x ∘ e; N)) ≃ₗ[R] H_n(K(x; N))`;
- the exterior-multiplication chain nullhomotopy `smulHomotopy φ N m` witnessing that both `LinearMap.range φ` and `Module.annihilator R N` annihilate `H_n(K(φ; N))`, together with comaximality, surjectivity, and Nakayama vanishing criteria.

**Main definitions**

- `PaperLib.koszulModuleComplex.unitIso` and `PaperLib.koszulModuleComplex.homologyUnitEquiv`: canonical identifications `K(φ; R) ≅ K(φ)` and `H_n(K(φ; R)) ≃ₗ[R] H_n(K(φ))` for unit coefficients `N = R`.
- `PaperLib.koszulModuleComplex.prodRightIso` and `PaperLib.koszulModuleComplex.homologyProdEquiv`: canonical identifications `K(φ; N₁ × N₂) ≅ K(φ; N₁) ⊞ K(φ; N₂)` and `H_n(K(φ; N₁ × N₂)) ≃ₗ[R] H_n(K(φ; N₁)) × H_n(K(φ; N₂))` for binary direct sums.
- `PaperLib.koszulModuleComplex.permIso` and `PaperLib.koszulModuleComplex.homologyPermEquiv`: reindexing invariance `K(x ∘ e; N) ≅ K(x; N)` and `H_n(K(x ∘ e; N)) ≃ₗ[R] H_n(K(x; N))` under bijections `e : α ≃ β` of finite index sets.
- `PaperLib.koszulModuleComplex.smulHomotopy`: the exterior-multiplication chain nullhomotopy of `φ m • 𝟙 (koszulModuleComplex φ N)` for `m : M`.

**Main results**

- `PaperLib.koszulModuleComplex.unitIso_hom_f`, `PaperLib.koszulModuleComplex.unitIso_inv_f`, `PaperLib.koszulModuleComplex.homologyUnitEquiv_apply`, and `PaperLib.koszulModuleComplex.homologyUnitEquiv_symm_apply`: degreewise evaluation and homology action of the unit-coefficient isomorphism.
- `PaperLib.koszulModuleComplex.prodRightIso_hom_comp_fst`, `PaperLib.koszulModuleComplex.prodRightIso_hom_comp_snd`, `PaperLib.koszulModuleComplex.inl_comp_prodRightIso_inv`, `PaperLib.koszulModuleComplex.inr_comp_prodRightIso_inv`, `PaperLib.koszulModuleComplex.homologyProdEquiv_apply`, and `PaperLib.koszulModuleComplex.homologyProdEquiv_symm_apply`: universal-property and homology evaluation identities for binary product splitting.
- `PaperLib.koszulModuleComplex.linearCombination_comp_funCongrLeft`, `PaperLib.koszulModuleComplex.permIso_hom`, `PaperLib.koszulModuleComplex.permIso_inv`, `PaperLib.koszulModuleComplex.homologyPermEquiv_apply`, and `PaperLib.koszulModuleComplex.homologyPermEquiv_symm_apply`: compatibility of finite linear combinations with reindexing and degreewise evaluation of `permIso`.
- `PaperLib.koszulModuleComplex.smulHomotopy_hom`, `PaperLib.koszulModuleComplex.smul_homology_eq_zero`, `PaperLib.koszulModuleComplex.range_le_annihilator_homology`, `PaperLib.koszulModuleComplex.span_le_annihilator_homology`, `PaperLib.koszulModuleComplex.annihilator_le_annihilator_homology`, `PaperLib.koszulModuleComplex.sup_annihilator_le_annihilator_homology`, and `PaperLib.koszulModuleComplex.primaryComponent_homology_eq_top`: degreewise homotopy formula, annihilation of `H_n(K(φ; N))` by `LinearMap.range φ ⊔ Module.annihilator R N`, and power-torsion of Koszul homology.
- `PaperLib.koszulModuleComplex.subsingleton_homology_of_sup_annihilator_eq_top`, `PaperLib.koszulModuleComplex.subsingleton_homology_of_range_eq_top`, and `PaperLib.koszulModuleComplex.subsingleton_homology_of_smul_top_eq_top`: comaximality, surjectivity, and Nakayama vanishing criteria for `H_n(K(φ; N))`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Degree-zero homology, coefficient long exact sequence, and witnesses

`PaperLib.RingTheory.CohenMacaulay.Koszul.CoefficientComplex.LongExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Koszul/CoefficientComplex/LongExact.lean) · 23 public theorems · 6 definitions · 538 lines

This file develops:

- the natural `R`-linear identifications `H₀(K(φ; N)) ≃ₗ[R] N ⧸ (LinearMap.range φ • ⊤)` and `H₀(K(x; N)) ≃ₗ[R] N ⧸ (Ideal.span (Set.range x) • ⊤)`, together with the equivalence `Subsingleton (H₀(K(φ; N))) ↔ LinearMap.range φ • ⊤ = ⊤`;
- exactness of `koszulModuleFunctor φ` on short exact sequences of coefficient modules when `M` is projective over `R`, the resulting connecting morphisms `δ` and long exact sequence on Koszul homology, and naturality of `δ`;
- the degree-one kernel identification `H₁(K(a; N)) ≃ₗ[R] ker (lsmul R N a)` for single-element functionals and explicit `[Nontrivial]` torsion and divisibility witnesses over `ℤ`, `ZMod 4`, and `ℚ ⧸ ℤ`.

**Main definitions**

- `PaperLib.koszulModuleComplex.homologyZeroEquiv`: the canonical `R`-linear isomorphism `H₀(K(φ; N)) ≃ₗ[R] N ⧸ (LinearMap.range φ • ⊤)`.
- `PaperLib.koszulModuleComplex.homologyZeroEquivSpan`: the specialization `H₀(K(x; N)) ≃ₗ[R] N ⧸ (Ideal.span (Set.range x) • ⊤)` for a finite family `x : ι → R`.
- `PaperLib.koszulModuleComplex.δ`: the connecting homomorphism `H_{n+1}(K(φ; S.X₃)) ⟶ H_n(K(φ; S.X₁))` attached to a short exact sequence `S` when `M` is projective over `R`.
- `PaperLib.koszulModuleComplex.homologyOneToSpanSingletonEquiv`: the canonical `R`-linear isomorphism `H₁(K(a; N)) ≃ₗ[R] ker (lsmul R N a)` for a scalar `a : R`.

**Main results**

- `PaperLib.koszulModuleComplex.homologyZeroEquiv_apply`, `PaperLib.koszulModuleComplex.homologyZeroEquiv_symm_mk`, `PaperLib.koszulModuleComplex.homologyZeroEquivSpan_apply`, `PaperLib.koszulModuleComplex.subsingleton_homology_zero_iff`, `PaperLib.koszulModuleComplex.homologyZeroEquiv_homologyMap_mapRight_apply`, `PaperLib.koszulModuleComplex.homologyZeroEquiv_comp_homologyMap_mapRight`, and `PaperLib.koszulModuleComplex.homologyMap_mapRight_zero_surjective`: evaluation formulas, vanishing equivalence, naturality in `N`, and surjectivity in degree zero.
- `PaperLib.shortExact_map_koszulModuleFunctor`, `PaperLib.koszulModuleComplex.δ_def`, `PaperLib.koszulModuleComplex.δ_comp`, `PaperLib.koszulModuleComplex.comp_δ`, `PaperLib.koszulModuleComplex.homology_exact₁`, `PaperLib.koszulModuleComplex.homology_exact₂`, `PaperLib.koszulModuleComplex.homology_exact₃`, `PaperLib.koszulModuleComplex.exact_δ_homologyMap`, `PaperLib.koszulModuleComplex.exact_homologyMap_homologyMap`, `PaperLib.koszulModuleComplex.exact_homologyMap_δ`, and `PaperLib.koszulModuleComplex.δ_naturality`: exactness of `koszulModuleFunctor φ` for projective `M`, categorical and elementwise exactness of the long exact homology sequence, and naturality of `δ`.
- `PaperLib.koszulModuleComplex.subsingleton_homology_one_int_two`, `PaperLib.koszulModuleComplex.nontrivial_homology_zero_int_two`, `PaperLib.koszulModuleComplex.nontrivial_homology_one_zmod_four_two`, `PaperLib.koszulModuleComplex.nontrivial_homology_zero_zmod_four_two`, and `PaperLib.koszulModuleComplex.exists_smul_top_eq_top_and_nontrivial_homology_one`: concrete torsion and divisibility witnesses over `ℤ`, `ZMod 4`, and `ℚ ⧸ ℤ`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Hironaka's Miracle Flatness, Projectivity, and Freeness Criteria

`PaperLib.RingTheory.CohenMacaulay.MiracleFlatness.Hironaka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/MiracleFlatness/Hironaka.lean) · 16 public theorems · 0 definitions · 356 lines

This module establishes automatic locality for integral and module-finite homomorphisms between local rings, local and finite four-way Hironaka miracle flatness and freeness `List.TFAE` equivalences over regular local rings, and global Hironaka projectivity and flatness criteria over regular rings and regular integral domains.

**Main declarations**

- `IsLocalRing.isLocalHom_of_isIntegral`, `IsLocalRing.isLocalHom_of_finite`: automatic locality of integral and module-finite homomorphisms between local rings.
- `IsRegularLocalRing.isCohenMacaulay_and_ringKrullDim_eq_iff_flat_module`, `IsRegularLocalRing.isCohenMacaulay_and_ringKrullDim_eq_iff_flat`, `IsRegularLocalRing.ring_isCohenMacaulay_and_ringKrullDim_eq_iff_flat`, `IsRegularLocalRing.finite_miracle_flatness_tfae`, `IsRegularLocalRing.finite_self_miracle_flatness_tfae`, `IsRegularLocalRing.isCohenMacaulay_iff_free_of_injective`, `IsRegularLocalRing.isCohenMacaulay_iff_free_of_faithfulSMul`: local and finite Hironaka miracle flatness and freeness criteria over regular local rings.
- `IsRegularRing.hironaka_projective_tfae`, `IsRegularRing.isCohenMacaulay_iff_projective`, `IsRegularRing.isCohenMacaulay_iff_flat`, `IsRegularRing.height_eq_height_under_of_isTorsionFree`, `IsRegularRing.isCohenMacaulay_tfae_of_isTorsionFree`, `IsRegularRing.isCohenMacaulay_iff_projective_of_isTorsionFree`, `IsRegularRing.isCohenMacaulay_iff_flat_of_isTorsionFree`: global Hironaka projectivity and flatness criteria over regular rings and regular integral domains.

**Literature-linked results**

- *theorem, exact match* — Local and global Hironaka miracle flatness, projectivity, and freeness equivalences for algebras over regular rings. (6 declarations; Matsumura 1987; Bruns & Herzog 1998; Eisenbud 1995)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Hochster–Eagon Cyclically Pure, Split, and Finite-Group Invariant Descent

`PaperLib.RingTheory.CohenMacaulay.MiracleFlatness.HochsterEagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/MiracleFlatness/HochsterEagon.lean) · 24 public theorems · 1 definitions · 550 lines

This module establishes Krull-dimension invariance and regular-sequence descent along cyclically pure homomorphisms, local and global Hochster–Eagon split integral descent of Cohen–Macaulayness, the Reynolds averaging operator for finite-group actions when `Nat.card G` is invertible, and the Hochster–Eagon theorem for finite-group invariant rings `FixedPoints.subring S G` and general `Algebra.IsInvariant` extensions.

**Main declarations**

- `RingHom.IsCyclicallyPure.ringKrullDim_eq_of_isIntegral`, `RingHom.IsCyclicallyPure.isWeaklyRegular_of_map`, `RingHom.IsCyclicallyPure.ofList_map_ne_top_iff`, `RingHom.IsCyclicallyPure.isRegular_of_map`: Krull-dimension and regular-sequence descent along cyclically pure homomorphisms.
- `RingHom.IsCyclicallyPure.isCohenMacaulay_of_isIntegral_of_ringKrullDim_eq`, `RingHom.IsCyclicallyPure.isCohenMacaulay_self_of_isIntegral_of_ringKrullDim_eq`, `RingHom.IsCyclicallyPure.isCohenMacaulay_of_isIntegral_of_isLocalRing`, `RingHom.IsCyclicallyPure.isCohenMacaulay_of_isIntegral_of_hasGoingDown`: local cyclically pure integral descent of Cohen–Macaulayness.
- `Algebra.IsLinearlySplit.isCohenMacaulay_of_isIntegral_of_ringKrullDim_eq`, `Algebra.IsLinearlySplit.instLocalization`, `Algebra.IsLinearlySplit.isCohenMacaulay_of_isIntegral_of_height_eq`, `Algebra.IsLinearlySplit.isCohenMacaulay_of_isIntegral_of_hasGoingDown`, `Algebra.IsLinearlySplit.isCohenMacaulay_of_isIntegral_of_isTorsionFree`: localization stability and global linearly split integral descent.
- `MulSemiringAction.reynoldsLinearMap`, `MulSemiringAction.isLinearlySplit_fixedPoints`, `MulSemiringAction.height_eq_height_under_fixedPoints`, `MulSemiringAction.ringKrullDim_fixedPoints_eq`, `MulSemiringAction.isNoetherianRing_fixedPoints`, `MulSemiringAction.isCohenMacaulay_fixedPoints`, `MulSemiringAction.isUniversallyCatenary_fixedPoints`, `MulSemiringAction.isIntegrallyClosed_fixedPoints`, `Algebra.IsInvariant.isCohenMacaulay`: Reynolds averaging operator and Hochster–Eagon theorem for finite-group invariant rings.

**Literature-linked results**

- *theorem, exact match* — Hochster–Eagon split integral descent and Cohen–Macaulayness of invariant subrings R^G of Cohen–Macaulay rings under finite groups in non-modular characteristic. (5 declarations; Hochster & Eagon 1971; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hochster & Eagon 1971](https://doi.org/10.2307/2373744), *Cohen-Macaulay Rings, Invariant Theory, and the Generic Perfection of Determinantal Loci*


### Quadratic Veronese Quadric Cone Witness and Sharpness of Hironaka Base Regularity

`PaperLib.RingTheory.CohenMacaulay.MiracleFlatness.VeroneseWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/MiracleFlatness/VeroneseWitness.lean) · 19 public theorems · 5 definitions · 650 lines

This module constructs the quadratic Veronese quadric cone invariant subring `ℚ[X₀, X₁]^{ℤˣ} = ℚ[X₀², X₀ X₁, X₁²] ⊆ ℚ[X₀, X₁]`, proving that it is a `2`-dimensional integrally closed Cohen–Macaulay domain whose localization at the origin ideal `(X₀², X₀ X₁, X₁²)` has Krull dimension `2` and Zariski cotangent dimension `3`, hence is neither regular nor flat (nor projective) as a base for the module-finite regular algebra `ℚ[X₀, X₁]`. This witnesses both the Hochster–Eagon invariant-ring theorem and the sharpness of base regularity in Hironaka's miracle flatness criterion.

**Main declarations**

- `MvPolynomial.instMulSemiringActionIntUnits`, `MvPolynomial.intUnits_smul_X`, `MvPolynomial.intUnits_smul_C`: sign-change `ℤˣ`-action on `MvPolynomial σ R`.
- `MvPolynomial.veroneseQuadricCone`, `MvPolynomial.mem_veroneseQuadricCone_iff`, `MvPolynomial.veroneseQuadric₀`, `MvPolynomial.veroneseQuadric₁`, `MvPolynomial.veroneseQuadric₂`, `MvPolynomial.adjoin_quadrics_eq_veroneseQuadricCone`, `MvPolynomial.instFiniteVeroneseQuadricCone`, `MvPolynomial.instIsCohenMacaulayVeroneseQuadricCone`, `MvPolynomial.ringKrullDim_veroneseQuadricCone`, `MvPolynomial.instIsIntegrallyClosedVeroneseQuadricCone`: the quadratic Veronese quadric cone subring and its algebraic and Cohen–Macaulay invariants.
- `MvPolynomial.veroneseOriginIdeal`, `MvPolynomial.veroneseOriginIdeal_eq_ker_constantCoeff`, `MvPolynomial.instIsMaximalVeroneseOriginIdeal`, `MvPolynomial.ringKrullDim_localization_veroneseOriginIdeal`, `MvPolynomial.finrank_cotangent_veroneseOriginIdeal`, `MvPolynomial.finrank_cotangentSpace_veroneseOriginIdeal`, `MvPolynomial.not_isRegularLocalRing_localization_veroneseOriginIdeal`, `MvPolynomial.not_isRegularRing_veroneseQuadricCone`, `MvPolynomial.not_flat_veroneseQuadricCone_mvPolynomial`, `MvPolynomial.not_projective_veroneseQuadricCone_mvPolynomial`, `MvPolynomial.veroneseQuadricCone_hochster_eagon_witness`: vertex singularity, failure of regularity and flatness, and bundled Hochster–Eagon / Hironaka sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Dimension 2, non-regularity at the origin, non-flatness of ℚ[X₀, X₁] over ℚ[X₀, X₁]^(2), and Cohen–Macaulay witness via Hochster–Eagon. (4 declarations; Bruns & Herzog 1998; Hochster & Eagon 1971)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hochster & Eagon 1971](https://doi.org/10.2307/2373744), *Cohen-Macaulay Rings, Invariant Theory, and the Generic Perfection of Determinantal Loci*


### Splitting-Lifting Modulo Ideal Powers and Miyata's Theorem

`PaperLib.RingTheory.CohenMacaulay.Miyata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Miyata.lean) · 15 public theorems · 3 definitions · 540 lines

Elementary, `Ext`-free splitting-lifting criterion over commutative Noetherian local rings (`Module.exists_section_of_forall_split_mod_pow`) and **Miyata's theorem (1967)** (`Module.exists_section_of_linearEquiv_prod`): a short exact sequence `0 → A → B → C → 0` of finitely generated modules over a Noetherian local ring splits whenever `B ≃ₗ[R] A × C`.

**Main declarations**

- `LinearMap.quotSMulTopMap`, `LinearEquiv.quotSMulTopMap`, `LinearEquiv.quotSMulTopProd`: induced maps modulo `I • ⊤`, right exactness (`LinearMap.ker_quotSMulTopMap_of_exact`), and injectivity criterion (`LinearMap.injective_quotSMulTopMap_iff`).
- `Module.exists_section_of_linearEquiv_prod_of_isFiniteLength`: Miyata's theorem for finite-length modules over any commutative ring.
- `Module.exists_section_of_forall_split_mod_pow`: unified splitting-lifting lemma via Artin–Rees and Krull's intersection theorem.
- `Module.exists_section_of_linearEquiv_prod`: **Miyata's theorem (1967)** over any commutative Noetherian local ring.
- `Module.zmod4_split_witness`, `Module.zmod4_not_split_witness`, `Module.zmod4_isEmpty_linearEquiv_prod`: positive and sharpness witnesses over `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Miyata's splitting theorem for short exact sequences of finite modules with B ≃ A ⊕ C over commutative Noetherian rings. (3 declarations; Miyata 1967; Leuschke & Wiegand 2012)

**Sources**: [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Miyata 1967](https://doi.org/10.1215/kjm/1250524308), *Note on direct summands of modules*


### Rees–Auslander–Buchsbaum Grade Inequality and Perfect Modules

`PaperLib.RingTheory.CohenMacaulay.PerfectModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/PerfectModule.lean) · 59 public theorems · 5 definitions · 1,055 lines

Develops Rees's grade inequality `grade_R(Ann_R M, R) ≤ pd_R M` and perfect modules/ideals (`Module.IsPerfect`, `Ideal.IsPerfect`), local and global perfection `TFAE`s over Cohen–Macaulay rings, perfection of regular-sequence ideals, and positive/negative witnesses.

**Main declarations**

- `Ideal.depth_shrink_self`, `Module.IsPerfect`, `Module.isPerfect_iff`, `Module.isPerfect_iff_same_univ`, `Module.isPerfect_self_iff`, `LinearEquiv.isPerfect_iff`, `Ideal.IsPerfect`, `Ideal.isPerfect_iff`, `Ideal.isPerfect_bot_iff`, `RingEquiv.isPerfect_comap_iff`, `RingEquiv.isPerfect_map_iff`.
- `Module.annihilator_ne_top_of_nontrivial`, `Module.grade_annihilator_le_projectiveDimension`, `Module.grade_annihilator_self_le_projectiveDimension`, `Ideal.depth_self_le_projectiveDimension_quotient`.
- `Module.IsCohenMacaulay.projectiveDimension_add_depth_eq_ringKrullDim`, `Module.IsCohenMacaulay.grade_annihilator_add_supportDim_eq_ringKrullDim`, `Module.IsCohenMacaulay.height_annihilator_eq_grade`, `Module.IsCohenMacaulay.height_annihilator_le_projectiveDimension`, `Module.IsCohenMacaulay.perfect_tfae`, `Module.IsCohenMacaulay.isPerfect_iff_isCohenMacaulay`, `Module.IsCohenMacaulay.isPerfect_iff_height_annihilator_eq`, `TauCeti.Ring.IsCohenMacaulay.local_perfect_tfae`, `Ideal.local_perfect_tfae`.
- `TauCeti.Ring.IsCohenMacaulay.perfect_tfae`, `Module.IsPerfect.isGloballyCohenMacaulay`, `Module.IsPerfect.associatedPrimes_eq_minimalPrimes`, `Module.IsPerfect.height_eq_projectiveDimension_of_mem_associatedPrimes`, `Module.IsPerfect.isHeightUnmixed_annihilator`, `Ideal.isPerfect_tfae`, `Ideal.IsPerfect.isCohenMacaulay_quotient`, `Ideal.IsPerfect.isUnmixed`, `Ideal.hasProjectiveDimensionLE_quotient_ofList_of_isWeaklyRegular`, `Ideal.projectiveDimension_quotient_ofList_le_of_isWeaklyRegular`, `Ideal.depth_ofList_eq_length_of_isRegular`, `Ideal.projectiveDimension_quotient_ofList_eq_length_of_isRegular`, `Ideal.isPerfect_ofList_of_isRegular`.
- `Ideal.isPerfect_span_two_int`, `MvPolynomial.isPerfect_span_X_zero_X_one_rat`, `MvPolynomial.span_X_zero_sq_mul_not_isPerfect_rat`, `IsRegularRing.prod`, `Ideal.quotientProdBotSpanXEquivRat`, `Ideal.prod_bot_span_X_not_isPerfect_rat`.

**Literature-linked results**

- *theorem, exact match* — Equivalences for ideal perfection over Cohen–Macaulay rings, Cohen–Macaulayness and unmixedness of R / I, and perfection of ideals generated by regular sequences. (4 declarations; Bruns & Herzog 1998; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Globally Cohen–Macaulay Modules and Basic Permanence

`PaperLib.RingTheory.CohenMacaulay.Permanence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Permanence/Basic.lean) · 20 public theorems · 2 definitions · 383 lines

Defines globally Cohen–Macaulay finitely generated modules (`Module.IsGloballyCohenMacaulay`) over commutative rings and establishes linear-equivalence invariance, the four-way `List.TFAE` characterization (prime localizations, maximal localizations, support-maximal localizations, and Serre's conditions `(S_n)`), local-to-global and self-ring bridges, unmixedness of associated primes, localization permanence, surjective restriction-of-scalars equivalence, and quotient permanence along locally regular and weakly regular sequences.

**Main declarations**

- `Module.IsGloballyCohenMacaulay`, `Module.isGloballyCohenMacaulay_def`, `Module.isGloballyCohenMacaulay_iff`, `Module.IsGloballyCohenMacaulay.isNoetherianRing`, `Module.IsGloballyCohenMacaulay.finite`, `Module.IsGloballyCohenMacaulay.isCohenMacaulay_localizedModule`, `Module.isGloballyCohenMacaulay_of_subsingleton`, `LinearEquiv.isGloballyCohenMacaulay_iff`.
- `Module.isGloballyCohenMacaulay_tfae`, `Module.isGloballyCohenMacaulay_iff_forall_isMaximal`, `Module.isGloballyCohenMacaulay_iff_forall_isMaximal_mem_support`, `Module.isGloballyCohenMacaulay_iff_forall_satisfiesSerreS`, `Module.IsGloballyCohenMacaulay.satisfiesSerreS`, `Module.isGloballyCohenMacaulay_iff_isCohenMacaulay`, `Module.isGloballyCohenMacaulay_self_iff`, `Module.IsGloballyCohenMacaulay.associatedPrimes_eq_minimalPrimes`, `Module.IsGloballyCohenMacaulay.of_isLocalizedModule`, `Module.IsGloballyCohenMacaulay.localizedModule`.
- `Module.isGloballyCohenMacaulay_restrictScalars_iff_of_surjective`, `Module.IsGloballyCohenMacaulay.quotient_ofList_smul_of_locally_isRegular`, `Module.IsGloballyCohenMacaulay.quotient_ofList_smul_of_isWeaklyRegular`.

**Literature-linked results**

- *theorem, exact match* — Four-way localization TFAE, absence of embedded primes, localization stability, and regular-sequence quotient permanence for globally Cohen–Macaulay modules. (4 declarations; Bruns & Herzog 1998; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Completion, Polynomial, Power Series, and Product Permanence for Cohen–Macaulay Rings

`PaperLib.RingTheory.CohenMacaulay.Permanence.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Permanence/Constructions.lean) · 26 public theorems · 5 definitions · 601 lines

Establishes `𝔪`-adic completion invariance (`AdicCompletion.isCohenMacaulayRing_maximalIdeal_iff`, re-exporting module-level completion results from `PaperLib.RingTheory.AdicCompletion.Dimension`), unconditional two-way Cohen–Macaulay equivalences for univariate and multivariate polynomial rings, Laurent polynomial rings, univariate and multivariate formal power series rings (via maximal ideal classification and local quotient `R⟦X⟧_M ⧸ X R⟦X⟧_M ≃+* R_m`), binary and finite Cartesian products, universal catenarity of Cohen–Macaulay rings, and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `AdicCompletion.depth_maximalIdeal_eq`, `AdicCompletion.depth_self_maximalIdeal_eq`, `AdicCompletion.supportDim_maximalIdeal_eq`, `AdicCompletion.isCohenMacaulay_maximalIdeal_iff`, `AdicCompletion.isCohenMacaulayRing_maximalIdeal_iff`, `AdicCompletion.instIsCohenMacaulayMaximalIdeal`.
- `Polynomial.isCohenMacaulay_iff`, `Polynomial.instIsCohenMacaulay`, `MvPolynomial.isCohenMacaulay_iff`, `MvPolynomial.instIsCohenMacaulay`, `LaurentPolynomial.isCohenMacaulay_iff`, `LaurentPolynomial.instIsCohenMacaulay`.
- `PowerSeries.coeffIdeal`, `PowerSeries.coeffIdeal_def`, `PowerSeries.mem_coeffIdeal_iff`, `PowerSeries.comap_constantCoeff_eq_map_C_sup_span_X`, `PowerSeries.comap_constantCoeff_eq_coeffIdeal_sup_span_X`, `PowerSeries.isMaximal_iff_X_mem_and_isMaximal_map`, `PowerSeries.isMaximal_comap_constantCoeff_iff`, `PowerSeries.isMaximal_iff_existsUnique_comap_constantCoeff`, `PowerSeries.instIsPrimeComapConstantCoeff`, `PowerSeries.algebraMap_X_mem_maximalIdeal_localization`, `PowerSeries.isSMulRegular_algebraMap_X_localization`, `PowerSeries.localizationQuotientSpanXEquiv`, `PowerSeries.localizationQuotientSpanXEquiv_mk_algebraMap`, `PowerSeries.localizationQuotientSpanXEquiv_symm_algebraMap`, `PowerSeries.isCohenMacaulay_iff`, `PowerSeries.instIsCohenMacaulay`, `MvPowerSeries.isCohenMacaulay_iff`, `MvPowerSeries.instIsCohenMacaulay`.
- `Ideal.prodLocalizationInlEquiv`, `Ideal.prodLocalizationInlEquiv_algebraMap`, `Ideal.prodLocalizationInlEquiv_symm_algebraMap`, `Ideal.prodLocalizationInrEquiv`, `Ideal.prodLocalizationInrEquiv_algebraMap`, `Ideal.prodLocalizationInrEquiv_symm_algebraMap`, `TauCeti.Ring.isCohenMacaulay_prod_iff`, `TauCeti.Ring.instIsCohenMacaulayProd`, `TauCeti.Ring.isCohenMacaulay_pi_iff`, `TauCeti.Ring.instIsCohenMacaulayPi`, `TauCeti.Ring.IsCohenMacaulay.instIsUniversallyCatenary`.
- `Module.isGloballyCohenMacaulay_int_quotient_span_six`, `TauCeti.Ring.isCohenMacaulay_powerSeries_zmod_four`, `TauCeti.Ring.isCohenMacaulay_laurentPolynomial_int`, `Module.not_isGloballyCohenMacaulay_int_prod_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Equivalences: R is Cohen–Macaulay iff R[[X]] (or R[[X₁, …, X_n]]) is Cohen–Macaulay, and finite products are Cohen–Macaulay iff every factor is. (4 declarations; Bruns & Herzog 1998; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Flat Base Change and Faithfully Flat Descent for Cohen–Macaulay Modules

`PaperLib.RingTheory.CohenMacaulay.Permanence.Flat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Permanence/Flat.lean) · 11 public theorems · 2 definitions · 374 lines

Establishes module-level flat local depth and support-dimension additivity, local flat Cohen–Macaulay equivalences, global flat ascent of Serre's condition `(S_n)` and global Cohen–Macaulayness along flat algebras with `(S_n)` / Cohen–Macaulay fibres, and faithfully flat descent of `(S_n)`, `(R_n)`, globally Cohen–Macaulay modules, and Cohen–Macaulay rings.

**Main declarations**

- `IsLocalRing.depth_baseChange_eq_add_of_flat`, `Module.supportDim_tensorProduct_eq_add_of_flat`, `Module.isCohenMacaulay_tensorProduct_iff_isCohenMacaulay_of_flat`, `Module.isCohenMacaulay_tensorProduct_iff_of_flat`.
- `Module.SatisfiesSerreS.tensorProduct_of_flat`, `Module.IsGloballyCohenMacaulay.tensorProduct_of_flat`.
- `Module.SatisfiesSerreS.of_faithfullyFlat`, `Module.SatisfiesSerreS.self_of_faithfullyFlat`, `Ring.SatisfiesSerreR.of_faithfullyFlat`, `Module.IsGloballyCohenMacaulay.of_faithfullyFlat`, `TauCeti.Ring.IsCohenMacaulay.of_faithfullyFlat`.

**Literature-linked results**

- *theorem, exact match* — Depth/dimension additivity along flat local homomorphisms, flat ascent with Cohen–Macaulay fibers, and faithfully flat descent of (S_n), (R_n), and Cohen–Macaulayness. (7 declarations; Matsumura 1987; Bruns & Herzog 1998)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Explicit Buchsbaum–Eisenbud Minimal Free Resolution of a Codimension-3 Gorenstein Ideal

`PaperLib.RingTheory.CohenMacaulay.PfaffianResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/PfaffianResolution.lean) · 21 public theorems · 10 definitions · 744 lines

In the four-variable polynomial ring `S = k[x₀, x₁, x₂, x₃]` over any field `k`, consider the homogeneous ideal generated by five quadrics `I = (x₀² - x₂ x₃, x₀ x₁ - x₃², x₀ x₂ - x₁², x₁ x₃ - x₂², x₀ x₃ - x₁ x₂)`. This ideal is a prototype of the Buchsbaum–Eisenbud structure theorem for codimension-3 Gorenstein ideals: its minimal graded free resolution is self-dual of the form `0 → S(-5) →[d₃] S(-3)⁵ →[d₂] S(-2)⁵ →[d₁] S → S/I → 0`, where `d₂` is given by a `5 × 5` skew-symmetric matrix `M` of linear forms whose `4 × 4` Pfaffians recover the five generators `f₀, …, f₄`, and `d₃` is the transpose of `d₁`.

**Main declarations**

- `RingTheory.BuchsbaumEisenbud.generators`: the five quadric generators `f : Fin 5 → S`.
- `RingTheory.BuchsbaumEisenbud.ideal`: the ideal `I = (f₀, …, f₄) ⊆ k[x₀, x₁, x₂, x₃]`.
- `RingTheory.BuchsbaumEisenbud.irrelevantIdeal`: the homogeneous maximal ideal `𝔪 = (x₀, x₁, x₂, x₃)`.
- `RingTheory.BuchsbaumEisenbud.syzygyMatrix`: the `5 × 5` skew-symmetric matrix `M` of linear syzygies (constructed via `Matrix.of`).
- `RingTheory.BuchsbaumEisenbud.d₁`, `d₂`, `d₃`: the three differentials of the resolution.
- `RingTheory.BuchsbaumEisenbud.syzygyMatrix_transpose`, `syzygyMatrix_diag`: `Mᵀ = -M` and `M i i = 0` (alternating in every characteristic).
- `RingTheory.BuchsbaumEisenbud.minimal_free_resolution`: injectivity of `d₃`, exactness at `d₂` and `d₁`, `range d₁ = I`, minimality (all entries of `f` and `M` lie in `𝔪`), homogeneity of degrees `2` and `1`, and alternating symmetry (`Mᵀ = -M` and `M i i = 0`).
- `RingTheory.BuchsbaumEisenbud.minimal_free_resolution_rat`: concrete witness over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Alternating skew-symmetry and exactness of the length-3 self-dual Buchsbaum–Eisenbud minimal free resolution. (4 declarations; Buchsbaum & Eisenbud 1977; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Buchsbaum & Eisenbud 1977](https://doi.org/10.2307/2373926), *Algebra Structures for Finite Free Resolutions, and Some Structure Theorems for Ideals of Codimension 3*


### Macaulay's Rational Quartic: Determinantal Presentation and Non-Cohen–Macaulayness

`PaperLib.RingTheory.CohenMacaulay.RationalQuartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/RationalQuartic.lean) · 24 public theorems · 23 definitions · 1,059 lines

Let `k` be a field and let `R = k[s⁴, s³t, st³, t⁴] ⊆ k[s, t]` be the homogeneous coordinate ring of Macaulay's smooth rational quartic curve in `ℙ³_k`, with homogeneous maximal ideal `𝔪 = (s⁴, s³t, st³, t⁴)`. This file establishes:

1. **Determinantal presentation**: the evaluation `k`-algebra homomorphism `k[x₀, x₁, x₂, x₃] → R` sending `(x₀, x₁, x₂, x₃) ↦ (s⁴, s³t, st³, t⁴)` induces a `k`-algebra isomorphism `k[x₀, x₁, x₂, x₃] ⧸ J ≃ₐ[k] R`, where `J` is the ideal of `2 × 2` minors of the `2 × 4` matrix `((x₀, x₁², x₁ x₃, x₂), (x₁, x₀ x₂, x₂², x₃))`.
2. **Dimension and depth**: the local ring `R_𝔪` has Krull dimension `2`, yet admits no regular sequence of length `2` in `R_𝔪` (its depth is `1`, witnessed by the element `s²t² ∉ R` satisfying `s²t² · 𝔪 ⊆ R`).
3. **Failure of Cohen–Macaulayness**: neither `R_𝔪` nor `R` is Cohen–Macaulay.

**Main declarations**

- `RingTheory.RationalQuartic.coordRing`, `coordRing_def`: the coordinate subalgebra `k[s⁴, s³t, st³, t⁴] ⊆ k[s, t]`.
- `RingTheory.RationalQuartic.gen0`, `gen1`, `gen2`, `gen3`: the four monomial generators.
- `RingTheory.RationalQuartic.maxIdeal`, `maxIdeal_def`, `maxIdeal_isMaximal`: the homogeneous maximal ideal `𝔪 = (s⁴, s³t, st³, t⁴)`.
- `RingTheory.RationalQuartic.quarticMatrix`, `quarticMatrix_def`, `minorsIdeal`, `minorsIdeal_def`: the `2 × 4` defining matrix and its ideal of `2 × 2` minors.
- `RingTheory.RationalQuartic.evalHom`, `evalHom_def`, `evalHom_X0`, `evalHom_X1`, `evalHom_X2`, `evalHom_X3`, `ker_evalHom_eq_minorsIdeal`, `determinantalEquiv`, `determinantalEquiv_mk`: the determinantal `k`-algebra isomorphism.
- `RingTheory.RationalQuartic.ringKrullDim_localization_maxIdeal`, `not_isRegular_pair_localization_maxIdeal`, `depth_localization_maxIdeal`, `not_isCohenMacaulay_localization_maxIdeal`, `not_isCohenMacaulay_coordRing`: dimension `2`, depth `1`, absence of length-`2` regular sequences, and non-Cohen–Macaulayness.
- `RingTheory.RationalQuartic.nontrivial_coordRing_rat`, `RingTheory.RationalQuartic.not_isCohenMacaulay_coordRing_rat`: specializations over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Dimension 2 versus depth 1 at the homogeneous maximal ideal, proving Macaulay's rational quartic coordinate ring is not Cohen–Macaulay. (4 declarations; Eisenbud 1995; Bruns & Herzog 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Cohen–Macaulay Simplicial Affine Semigroup Rings

`PaperLib.RingTheory.CohenMacaulay.SemigroupRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/SemigroupRing.lean) · 19 public theorems · 6 definitions · 1,080 lines

Establishes finite-free Cohen–Macaulay permanence over multivariate polynomial rings and Goto–Suzuki–Watanabe's necessary condition for simplicial affine semigroup rings `k[S]` to be Cohen–Macaulay (`TauCeti.Ring.IsCohenMacaulay`), together with concrete Cohen–Macaulay and non-Cohen–Macaulay witnesses.

**Main declarations**

- `CommRing.isCohenMacaulay_mvPolynomial_of_field`, `CommRing.isCohenMacaulay_of_finite_free`, `CommRing.isCohenMacaulay_of_finite_free_mvPolynomial`, `AddMonoidAlgebra.isCohenMacaulay_of_moduleFinite_free`: multivariate polynomial rings over a field and finite-free algebras over a Cohen–Macaulay base are Cohen–Macaulay.
- `AffineAddMonoid.castIntHom`, `AddMonoidAlgebra.simplicialAlgHom`: canonical lattice embedding `(Fin p → ℕ) →+ (Fin p → ℤ)` and simplicial subalgebra homomorphism `MvPolynomial (Fin p) k →ₐ[k] AddMonoidAlgebra k M`.
- `AddMonoidAlgebra.ringKrullDim_eq_of_simplicial`: a simplicial affine semigroup ring in `ℕᵖ` has Krull dimension `p`.
- `AddMonoidAlgebra.mem_mrange_grothendieckOf_of_isCohenMacaulay`, `AddMonoidAlgebra.mem_of_mem_add_of_isCohenMacaulay`: Goto–Suzuki–Watanabe necessity for Cohen–Macaulay simplicial affine semigroup rings.
- `AddMonoidAlgebra.isCohenMacaulay_top_fin`, `AddMonoidAlgebra.isCohenMacaulay_top_fin_two`, `AffineAddMonoid.veroneseQuadricSubmonoid`, `AddMonoidAlgebra.isCohenMacaulay_veroneseQuadricSubmonoid`, `AffineAddMonoid.quarticSubmonoid`, `AddMonoidAlgebra.not_isCohenMacaulay_quarticSubmonoid`: concrete Cohen–Macaulay witnesses and Macaulay's non-Cohen–Macaulay quartic curve semigroup.

**Literature-linked results**

- *theorem, exact match* — Goto–Suzuki–Watanabe necessary criterion for Cohen–Macaulayness of simplicial affine semigroup rings, separating the Veronese quadric cone from Macaulay's quartic. (5 declarations; Goto, Suzuki & Watanabe 1976; Hochster 1972; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Goto, Suzuki & Watanabe 1976](https://doi.org/10.4099/math1924.2.1), *On affine semigroup rings*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*


### Ambient Ring-Dimension Serre Condition `(S_n)`

`PaperLib.RingTheory.CohenMacaulay.SerreCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/SerreCondition.lean) · 23 public theorems · 3 definitions · 401 lines

`TauCeti.RingTheory.SerreCondition.Basic` defines the Stacks Project (Tag 031P) Serre condition `(S_n)` for an `R`-module `M`: `min n (dim Supp M_p) ≤ depth_{R_p}(M_p)` for all primes `p` of `R`, under which `(S_1)` means `Ass(M) = Min(Ann(M))` (no embedded primes).

**Main declarations**

- `Module.SatisfiesAmbientSerreS`, `Module.satisfiesAmbientSerreS_def`, `Module.satisfiesAmbientSerreS_iff`, `Module.satisfiesAmbientSerreS_iff_height`, `Module.satisfiesAmbientSerreS_zero`, `Module.satisfiesAmbientSerreS_of_subsingleton`, `Module.SatisfiesAmbientSerreS.mono`, `LinearEquiv.satisfiesAmbientSerreS_iff`, `Module.satisfiesAmbientSerreS_prod_iff`, `Module.SatisfiesAmbientSerreS.prod`.
- `Module.SatisfiesAmbientSerreS.satisfiesSerreS`, `Module.satisfiesAmbientSerreS_self_iff`, `Module.satisfiesAmbientSerreS_self_iff_satisfiesSerreS`, `Module.SatisfiesAmbientSerreS.localization_self`, `IsRegularRing.satisfiesAmbientSerreS`.
- `Module.satisfiesAmbientSerreS_one_iff`, `Module.forall_satisfiesAmbientSerreS_iff_forall_isMaximalCohenMacaulay`, `Module.IsMaximalCohenMacaulay.satisfiesAmbientSerreS_one`, `Module.satisfiesAmbientSerreS_one_iff_isMaximalCohenMacaulay`, `Module.IsMaximalCohenMacaulay.localizedModule`, `Module.IsMaximalCohenMacaulay.satisfiesAmbientSerreS`.
- `Module.satisfiesAmbientSerreS_int_self`, `Module.satisfiesSerreS_one_zmod_two`, `Module.not_satisfiesAmbientSerreS_one_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Coincidence with standard (S_n) for M = R and equivalence between satisfying ambient (S_n) for all n and being locally maximal Cohen–Macaulay. (3 declarations; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Depth-Two Reflexive Extension, Ambient `(S_2)` Hartogs Uniqueness, and Counterexample

`PaperLib.RingTheory.CohenMacaulay.SerreCondition.ReflexiveExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/SerreCondition/ReflexiveExtension.lean) · 33 public theorems · 13 definitions · 979 lines

Extension of module homomorphisms and sheaf sections across closed subsets of codimension at least two under `Module.SatisfiesAmbientSerreS 2`, together with a sharp counterexample showing `(S_2)` cannot be omitted even over a two-dimensional affine domain satisfying `(R_1)`.

**Main declarations**

- Part 1 (codimension-two extension and ambient `(S_2)` Hartogs uniqueness): `PaperLib.LinearMap.bijective_of_localizedMap_bijective_of_height_lt_two`, `PaperLib.AlgebraicGeometry.StructureSheaf.toOpenₗ_bijective_of_satisfiesAmbientSerreS_two`, `PaperLib.AlgebraicGeometry.tilde_toOpen_bijective_of_satisfiesAmbientSerreS_two`, `PaperLib.LinearEquiv.ofToOpenEquivOfSerreSTwo`, `PaperLib.LinearEquiv.toOpenₗ_ofToOpenEquivOfSerreSTwo`, `PaperLib.LinearEquiv.ofToOpenEquivOfSerreSTwo_unique`.
- Part 2 (projective permanence, normal rings, and converse Hartogs normality): `PaperLib.Module.SatisfiesAmbientSerreS.of_projective`, `PaperLib.Module.satisfiesAmbientSerreS_two_of_isIntegrallyClosed`, `PaperLib.Module.satisfiesAmbientSerreS_two_projective_of_isIntegrallyClosed`, `PaperLib.LinearEquiv.ofToOpenEquivOfIsIntegrallyClosed`, `PaperLib.LinearEquiv.toOpenₗ_ofToOpenEquivOfIsIntegrallyClosed`, `PaperLib.LinearEquiv.ofToOpenEquivOfIsIntegrallyClosed_unique`, `PaperLib.SerreCondition.isIntegrallyClosed_of_normal_of_toOpenₗ_bijective`, `PaperLib.SerreCondition.isIntegrallyClosed_of_satisfiesSerreR_one_of_toOpenₗ_bijective`.
- Part 3 (glued-two-points affine surface counterexample & `ℚ` witness): `PaperLib.SerreCondition.gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.gluedOriginIdeal`, `PaperLib.SerreCondition.gluedRegularOpen`, `PaperLib.SerreCondition.algebra_finiteType_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.isNoetherianRing_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.module_finite_mvPolynomial_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.not_isIntegrallyClosed_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.bijective_localizedMap_inclusion_of_ne_gluedOriginIdeal`, `PaperLib.SerreCondition.two_le_height_gluedOriginIdeal`, `PaperLib.SerreCondition.isRegularLocalRing_localization_atPrime_of_ne_gluedOriginIdeal`, `PaperLib.SerreCondition.isIntegrallyClosed_localization_atPrime_of_ne_gluedOriginIdeal`, `PaperLib.SerreCondition.satisfiesSerreR_one_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.satisfiesAmbientSerreS_two_mvPolynomial_over_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.isEmpty_linearEquiv_mvPolynomial_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.sectionsEquivOfLocallyBijective`, `PaperLib.SerreCondition.gluedRegularOpenSectionsEquiv`, `PaperLib.SerreCondition.bijective_toOpenₗ_mvPolynomial_gluedRegularOpen`, `PaperLib.SerreCondition.not_bijective_toOpenₗ_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.not_surjective_toOpenₗ_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.not_satisfiesAmbientSerreS_two_gluedTwoPointsSubalgebra`, `PaperLib.SerreCondition.gluedTwoPointsSubalgebra_rat_counterexample`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Characterization of Reflexive Modules over Noetherian Normal Domains

`PaperLib.RingTheory.CohenMacaulay.SerreCondition.ReflexiveModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/SerreCondition/ReflexiveModule.lean) · 31 public theorems · 3 definitions · 1,006 lines

This module develops reflexive modules over Noetherian integrally closed (normal) domains:

1. **Localization of duals and reflexivity**: for finitely presented `M`, dualization commutes with localization (`PaperLib.IsLocalizedModule.dualLinearEquiv`, `PaperLib.LocalizedModule.dualLinearEquiv`), and reflexivity persists under localization when `M*` is also finitely presented (`PaperLib.Module.IsReflexive.of_isLocalizedModule`, `PaperLib.Module.IsReflexive.localizedModule`).
2. **Bruns–Herzog Proposition 1.4.1 / `(S_2)` equivalence**: over a Noetherian normal domain `R`, a finite `R`-module `M` is reflexive iff it is torsion-free and satisfies `Module.SatisfiesAmbientSerreS 2 R M` (equivalently `Module.SatisfiesSerreS 2 R M`).
3. **Samuel's height-1 intersection characterization**: embedding `M` and `M_p` into `K ⊗[R] M` (`PaperLib.LocalizedModule.toTensorFraction`), a finite `R`-module `M` over a Noetherian normal domain is reflexive iff it is torsion-free and $M = \bigcap_{\mathrm{ht}(\mathfrak{p}) = 1} M_{\mathfrak{p}}$ inside $K \otimes_R M$, packaged in `PaperLib.Module.isReflexive_tfae_of_isIntegrallyClosed`.
4. **Sharpness examples**: `MvPolynomial (Fin 2) ℚ` is reflexive and equals its height-1 intersection, whereas `Ideal.span {MvPolynomial.X 0, MvPolynomial.X 1}` agrees with `MvPolynomial (Fin 2) ℚ` at every height-1 prime yet fails the intersection property and reflexivity.

**Main declarations**

- `PaperLib.IsLocalizedModule.dualLinearEquiv`, `PaperLib.IsLocalizedModule.dualLinearEquiv_def`, `PaperLib.IsLocalizedModule.dualLinearEquiv_apply_mk`, `PaperLib.IsLocalizedModule.dualLinearEquiv_apply_mk_apply`, `PaperLib.IsLocalizedModule.dualLinearEquiv_symm_mapExtendScalars`, `PaperLib.LocalizedModule.dualLinearEquiv`, `PaperLib.LocalizedModule.dualLinearEquiv_def`, `PaperLib.LocalizedModule.dualLinearEquiv_apply_mk`, `PaperLib.LocalizedModule.dualLinearEquiv_apply_mk_mk`, `PaperLib.Module.IsReflexive.of_isLocalizedModule`, `PaperLib.Module.IsReflexive.localizedModule`, `PaperLib.Module.IsReflexive.of_isLocalizedModule_of_finite`, `PaperLib.Module.IsReflexive.localizedModule_of_finite`.
- `PaperLib.Module.IsTorsionFree.satisfiesAmbientSerreS_one`, `PaperLib.Module.satisfiesAmbientSerreS_one_iff_isTorsionFree`, `PaperLib.Module.satisfiesAmbientSerreS_two_dual`, `PaperLib.Module.IsReflexive.satisfiesAmbientSerreS_two`, `PaperLib.Module.satisfiesSerreS_iff_satisfiesAmbientSerreS_of_isTorsionFree`, `PaperLib.Module.isReflexive_iff_isTorsionFree_and_satisfiesAmbientSerreS_two`, `PaperLib.Module.isReflexive_iff_isTorsionFree_and_satisfiesSerreS_two`.
- `PaperLib.TensorProduct.mk_one_injective_of_isTorsionFree`, `PaperLib.LocalizedModule.toTensorFraction`, `PaperLib.LocalizedModule.toTensorFraction_def`, `PaperLib.LocalizedModule.toTensorFraction_mk`, `PaperLib.LocalizedModule.toTensorFraction_comp_mkLinearMap`, `PaperLib.LocalizedModule.range_tensorProduct_mk_one_le_range_toTensorFraction`, `PaperLib.LocalizedModule.toTensorFraction_injective`, `PaperLib.LocalizedModule.toTensorFraction_surjective_of_height_eq_zero`, `PaperLib.LocalizedModule.range_toTensorFraction_eq_top_of_height_eq_zero`, `PaperLib.LocalizedModule.toTensorFraction_bijective_of_height_eq_zero`, `PaperLib.Module.IsReflexive.mem_range_tensorFraction_of_forall_height_eq_one`, `PaperLib.Module.IsReflexive.range_tensorFraction_eq_iInf`, `PaperLib.Module.isReflexive_iff_isTorsionFree_and_forall_height_eq_one`, `PaperLib.Module.isReflexive_tfae_of_isIntegrallyClosed`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Cohen–Macaulay Simplicial Affine Semigroup Rings

`PaperLib.RingTheory.CohenMacaulay.SimplicialSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/SimplicialSemigroup.lean) · 30 public theorems · 11 definitions · 1,441 lines

This module develops the cone-theoretic geometry of simplicial affine submonoids of `Fin p → ℕ` and proves the Goto–Suzuki–Watanabe combinatorial criterion for Cohen–Macaulayness of a simplicial affine semigroup algebra `AddMonoidAlgebra K S` over a field `K`.

**Main declarations**

- `AddSubmonoid.rationalCone`, `AddSubmonoid.mem_rationalCone_iff`, `AddSubmonoid.rationalCone_nsmulQuotient`: the pointed rational cone generated by `S ≤ Fin p → ℕ` and its invariance under positive natural-multiple quotients `S.nsmulQuotient d`.
- `AddSubmonoid.IsSimplicialRayBasis`, `AddSubmonoid.IsSimplicialRayBasis.ray_isFaceOf`, `AddSubmonoid.IsSimplicialRayBasis.existsUnique_ray_eq_of_isFaceOf`, `AddSubmonoid.IsSimplicialRayBasis.replace`: simplicial ray bases, unique extremal ray faces, and replacement of ray generators along extremal rays.
- `AddSubmonoid.IsSimplicialSemigroup`, `AddSubmonoid.IsSimplicialSemigroup.nsmulQuotient`: finitely generated simplicial affine semigroups and stability under `S.nsmulQuotient d`.
- `AddSubmonoid.isCohenMacaulay_addMonoidAlgebra_iff_of_isSimplicialRayBasis`, `AddSubmonoid.isCohenMacaulay_addMonoidAlgebra_iff_sub_of_isSimplicialRayBasis`, `AddSubmonoid.isCohenMacaulay_nsmulQuotient_of_isSimplicialSemigroup`: the Goto–Suzuki–Watanabe Cohen–Macaulay characterization and inheritance of Cohen–Macaulayness by `S.nsmulQuotient d`.
- `AddSubmonoid.isSimplicialSemigroup_top`, `AddSubmonoid.isCohenMacaulay_addMonoidAlgebra_top`, `AddSubmonoid.quarticSubmonoid`, `AddSubmonoid.isSimplicialSemigroup_quarticSubmonoid`, `AddSubmonoid.not_isCohenMacaulay_addMonoidAlgebra_quarticSubmonoid`: positive and sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Goto–Suzuki–Watanabe combinatorial characterization of Cohen–Macaulay simplicial affine semigroup rings over a field. (3 declarations; Goto, Suzuki & Watanabe 1976; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Goto, Suzuki & Watanabe 1976](https://doi.org/10.4099/math1924.2.1), *On affine semigroup rings*


### The Twisted Cubic: Determinantal Presentation and Cohen–Macaulayness

`PaperLib.RingTheory.CohenMacaulay.TwistedCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/TwistedCubic.lean) · 25 public theorems · 18 definitions · 1,291 lines

Let `k` be a field and let `R = k[s³, s²t, st², t³] ⊆ k[s, t]` be the homogeneous coordinate ring of the twisted cubic curve in `ℙ³_k`, with homogeneous maximal ideal `𝔪 = (s³, s²t, st², t³)`. This file establishes:

1. **Determinantal presentation**: the evaluation `k`-algebra homomorphism `k[x₀, x₁, x₂, x₃] → R` sending `(x₀, x₁, x₂, x₃) ↦ (s³, s²t, st², t³)` induces a `k`-algebra isomorphism `k[x₀, x₁, x₂, x₃] ⧸ I₂ ≃ₐ[k] R`, where `I₂` is the ideal of `2 × 2` minors of the `2 × 3` catalecticant matrix `((x₀, x₁, x₂), (x₁, x₂, x₃))`.
2. **Explicit regular sequence**: `[s³, t³]` is a regular sequence on `R`, and its image is a regular sequence of length `2` in the maximal ideal of the local ring `R_𝔪`.
3. **Local and global Cohen–Macaulayness**: `R_𝔪` has Krull dimension `2`, depth `2`, and is a Cohen–Macaulay local ring; moreover, `R[s⁻³] ≃+* k[v][u, u⁻¹]` and `R[t⁻³] ≃+* k[v][u, u⁻¹]` are Cohen–Macaulay, so `R` is globally a Cohen–Macaulay ring.

**Main declarations**

- `RingTheory.TwistedCubic.coordRing`, `coordRing_def`: the coordinate subalgebra `k[s³, s²t, st², t³] ⊆ k[s, t]`.
- `RingTheory.TwistedCubic.gen0`, `gen1`, `gen2`, `gen3`: the four monomial generators.
- `RingTheory.TwistedCubic.maxIdeal`, `maxIdeal_def`, `maxIdeal_isMaximal`: the homogeneous maximal ideal `𝔪 = (s³, s²t, st², t³)`.
- `RingTheory.TwistedCubic.catalecticantMatrix`, `catalecticantMatrix_def`, `catalecticantMatrix_apply`, `minorsIdeal`, `minorsIdeal_def`: the `2 × 3` catalecticant matrix and its ideal of `2 × 2` minors.
- `RingTheory.TwistedCubic.evalHom`, `evalHom_def`, `evalHom_X0`, `evalHom_X1`, `evalHom_X2`, `evalHom_X3`, `evalHom_surjective`, `ker_evalHom_eq_minorsIdeal`, `determinantalEquiv`, `determinantalEquiv_mk`: the evaluation map, its kernel, and the determinantal `k`-algebra isomorphism.
- `RingTheory.TwistedCubic.isRegular_gen0_gen3`, `isRegular_localization_gen0_gen3`, `ringKrullDim_localization_maxIdeal`, `depth_localization_maxIdeal`, `isCohenMacaulay_localization_maxIdeal`, `isCohenMacaulay_coordRing`: regularity, dimension, depth, and local and global Cohen–Macaulayness.

**Literature-linked results**

- *theorem, exact match* — Identification of the defining ideal with the 2 × 2 minors of the catalecticant matrix and Cohen–Macaulayness of the twisted cubic. (4 declarations; Eisenbud 1995; Bruns & Herzog 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Unmixed, Height-Unmixed, and Height-Generated Ideals

`PaperLib.RingTheory.CohenMacaulay.Unmixed.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Unmixed/Defs.lean) · 38 public theorems · 4 definitions · 356 lines

This module defines unmixed ideals (`Ideal.IsUnmixed`), height-unmixed ideals (`Ideal.IsHeightUnmixed`), maximal-height sequences (`Ideal.IsMaximalHeightSeq`), and height-generated ideals (`Ideal.IsHeightGenerated`), establishes their basic arbitrary-ring and Noetherian-ring properties including the Serre `(S₁)` characterization `Ideal.isUnmixed_iff_satisfiesSerreS_one` and Krull height bounds for `Ideal.ofList`, and proves their invariance under ring isomorphisms (`RingEquiv`).

**Main declarations**

- `Ideal.IsUnmixed`, `Ideal.isUnmixed_def`, `Ideal.isUnmixed_iff`, `Ideal.IsUnmixed.associatedPrimes_eq`, `Ideal.isUnmixed_top`, `Ideal.isUnmixed_of_isPrimary`, `Ideal.isUnmixed_of_isPrime`: unmixed ideals over arbitrary commutative rings.
- `Ideal.IsHeightUnmixed`, `Ideal.isHeightUnmixed_def`, `Ideal.isHeightUnmixed_iff`, `Ideal.IsHeightUnmixed.isUnmixed`, `Ideal.IsHeightUnmixed.height_eq_of_mem_associatedPrimes`, `Ideal.IsHeightUnmixed.height_eq_of_mem_minimalPrimes`, `Ideal.isHeightUnmixed_iff_minimalPrimes`, `Ideal.IsHeightUnmixed.height_eq`, `Ideal.isHeightUnmixed_top`, `Ideal.isHeightUnmixed_of_isPrime`: height-unmixed ideals of height `k`.
- `Ideal.IsMaximalHeightSeq`, `Ideal.IsHeightGenerated`, `Ideal.isHeightGenerated_ofList_iff`, `Ideal.isUnmixed_iff_subset`, `Ideal.isUnmixed_iff_satisfiesSerreS_one`, `Ideal.height_le_length_of_mem_minimalPrimes_ofList`, `Ideal.height_ofList_le_length`, `Ideal.isMaximalHeightSeq_iff_le_height`, `Ideal.isHeightGenerated_iff_le_height`: Noetherian characterizations, Serre `(S₁)` bridge, and Krull height bounds.
- `RingEquiv.isUnmixed_comap_iff`, `RingEquiv.isUnmixed_map_iff`, `RingEquiv.isHeightUnmixed_comap_iff`, `RingEquiv.isHeightUnmixed_map_iff`, `RingEquiv.isMaximalHeightSeq_map_iff`, `RingEquiv.isHeightGenerated_map_iff`: ring-isomorphism invariance.

**Literature-linked results**

- *theorem, exact match* — Equivalence of unmixedness with Serre's condition (S₁) on R / I and Krull's height theorem bound ht(x₁, …, x_r) ≤ r. (3 declarations; Matsumura 1987; Bruns & Herzog 1998)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Grade–Height Equality, Catenary Complementarity, and Macaulay's Unmixedness Theorem

`PaperLib.RingTheory.CohenMacaulay.Unmixed.Macaulay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Unmixed/Macaulay.lean) · 21 public theorems · 1 definitions · 508 lines

This module proves grade–height equality `I.depth (ModuleCat.of R R) = I.height` over Cohen–Macaulay rings, catenary dimension complementarity `I.height + ringKrullDim (R ⧸ I) = ringKrullDim R` for arbitrary proper ideals of Cohen–Macaulay local rings, Macaulay's unmixedness theorem and quotient permanence for height-generated and regular-sequence ideals, and the converse four-way characterization of Cohen–Macaulay rings among Noetherian rings (`TauCeti.Ring.isCohenMacaulay_unmixed_tfae`).

**Main declarations**

- `TauCeti.Ring.IsCohenMacaulay.grade_eq_height`, `TauCeti.Ring.IsCohenMacaulay.grade_lt_top`, `TauCeti.Ring.IsCohenMacaulay.exists_isWeaklyRegular_iff_le_height`, `TauCeti.Ring.IsCohenMacaulay.exists_isRegular_iff_le_height`: grade–height equality and regular sequence existence over Cohen–Macaulay rings.
- `Module.IsCohenMacaulay.height_add_ringKrullDim_quotient_of_ne_top`, `Module.IsCohenMacaulay.isCatenaryComplementary_of_ne_top`, `Module.IsCohenMacaulay.depth_self_add_ringKrullDim_quotient_of_ne_top`, `TauCeti.Ring.IsCohenMacaulay.height_add_ringKrullDim_quotient_of_ne_top`, `TauCeti.Ring.IsCohenMacaulay.isCatenaryComplementary_of_ne_top`, `TauCeti.Ring.IsCohenMacaulay.depth_self_add_ringKrullDim_quotient_of_ne_top`: proper-ideal catenary complementarity in Cohen–Macaulay local rings.
- `TauCeti.Ring.IsCohenMacaulay.ofList_tfae`, `TauCeti.Ring.IsCohenMacaulay.quotient_ofList_of_le_height`, `TauCeti.Ring.IsCohenMacaulay.quotient_of_isWeaklyRegular`, `TauCeti.Ring.IsCohenMacaulay.quotient_of_isRegular`, `TauCeti.Ring.IsCohenMacaulay.isHeightUnmixed_ofList_of_le_height`, `TauCeti.Ring.IsCohenMacaulay.isHeightUnmixed_ofList_of_height_eq`, `TauCeti.Ring.IsCohenMacaulay.isUnmixed_ofList_of_le_height`, `TauCeti.Ring.IsCohenMacaulay.isHeightUnmixed_of_isHeightGenerated`, `TauCeti.Ring.IsCohenMacaulay.isHeightUnmixed_ofList_of_isWeaklyRegular`, `TauCeti.Ring.IsCohenMacaulay.isHeightUnmixed_ofList_of_isRegular`, `TauCeti.Ring.isCohenMacaulay_unmixed_tfae`: Macaulay's unmixedness theorem and converse `TFAE`.

**Literature-linked results**

- *theorem, exact match* — Catenary complementarity and Macaulay's unmixedness theorem: a Noetherian ring is Cohen–Macaulay iff every ideal generated by ht(I) elements is unmixed. (5 declarations; Matsumura 1987; Bruns & Herzog 1998; Eisenbud 1995)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Concrete Unmixed and Embedded-Component Polynomial Witnesses

`PaperLib.RingTheory.CohenMacaulay.Unmixed.Witness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/Unmixed/Witness.lean) · 7 public theorems · 1 definitions · 589 lines

This module constructs concrete positive and negative polynomial witnesses for Macaulay's unmixedness theorem over `ℚ[X₀, X₁]` — height-unmixed `(X₀, X₁)` of height `2`, height-unmixed `(X₀ X₁)` of height `1`, and non-unmixed `(X₀², X₀ X₁)` with embedded associated prime `(X₀, X₁)` — and exhibits the nontrivial `2`-dimensional non-Cohen–Macaulay quotient ring `ℚ[X₀, X₁, X₂] ⧸ (X₀², X₀ X₁)` whose principal height-`1` ideal `(X̄₂)` fails to be unmixed.

**Main declarations**

- `MvPolynomial.isHeightUnmixed_ofList_X_zero_X_one_rat`, `MvPolynomial.ofList_X_zero_X_one_unmixed_witness_rat`: height-`2` unmixed witness `(X₀, X₁)`.
- `MvPolynomial.isHeightUnmixed_span_X_zero_mul_X_one_rat`, `MvPolynomial.span_X_zero_mul_X_one_unmixed_witness_rat`: height-`1` unmixed witness `(X₀ X₁)`.
- `MvPolynomial.span_X_zero_sq_mul_witness_rat`, `MvPolynomial.span_X_zero_sq_mul_embedded_and_not_isUnmixed_rat`: embedded-component negative witness `(X₀², X₀ X₁)` in `ℚ[X₀, X₁]`.
- `MvPolynomial.not_isCohenMacaulay_and_principal_not_isUnmixed_quotient_three_rat`: failure of Macaulay's unmixedness for a principal height-`1` ideal in `ℚ[X₀, X₁, X₂] ⧸ (X₀², X₀ X₁)`.

**Literature-linked results**

- *theorem, close match* — Concrete witnesses verifying unmixedness of (X₀, X₁) and (X₀ X₁) versus embedded-prime non-unmixedness of (X₀², X₀ X₁). (4 declarations; Eisenbud 1995; Matsumura 1987)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


