# Four Manifold

Area `PaperLib.LowDimTopology.FourManifold` of DeepMind's PaperLib: 13 modules, 585 public theorems, 196 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BauerFurutaMonopole` | 66 | Kronheimer–Mrowka Monopole Floer Triads, Framed Instanton Surgery, and Bauer–Furuta Bounds |
| `CharacteristicWuRokhlin/WuSignatureCongruence` | 86 | Unimodular Intersection Forms, Wu Characteristic Elements, and Signature Modulo 8 |
| `ComplexHyp2Curvature` | 4 | Curvature and Local Symmetry of Complex Hyperbolic 2-Space `ℂℍ²` |
| `FourManifoldClassification` | 75 | Classification of Closed Simply Connected 4-Manifolds (Freedman and Donaldson) |
| `FourManifoldIrreducibility` | 58 | Four-Manifold Irreducibility Obstructions and Hyperbolic–Diagonal Lattices |
| `Geometry` | 134 | Four-Dimensional Geometric Manifolds and Model Spaces |
| `IntersectionFormRokhlin/UnimodularFormParity` | 104 | Unimodular Symmetric Intersection Forms, Parity, Wu Elements, and Stabilization |
| `ModelQuotients` | 13 | Quotient Realizations of Hyperbolic Surfaces, Tori, and Klein Bottles |
| `NonAsphericalDomination` | 6 | Non-Domination from Non-Aspherical Four-Geometries to Aspherical Manifolds |
| `SteinCohomologyPillar` | 5 | Andreotti–Frankel–Eliashberg–Gompf Stein Homological Dimension Theorem |
| `Trisection` | 15 | Four-Dimensional 1-Handlebodies and Gay–Kirby Trisections |
| `TrisectionPillar` | 6 | Gay–Kirby Balanced Trisection Existence Theorem |
| `UnimodularE8SpinCChar/UnimodularWuCharacteristic` | 13 | Unimodular Lattices, Van der Blij's Theorem, `E₈`, and Indefinite Odd Classification |

### Kronheimer–Mrowka Monopole Floer Triads, Framed Instanton Surgery, and Bauer–Furuta Bounds

`PaperLib.LowDimTopology.FourManifold.BauerFurutaMonopole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/BauerFurutaMonopole.lean) · 66 public theorems · 16 definitions · 1,365 lines

Flags: **2 megatheorems** (stated, not proved) · 7 results depend on megatheorems

This module formalizes the algebraic and geometric-topological foundations of Kronheimer and Mrowka's monopole Floer homology triad $(\check{\mathrm{HM}}_*, \hat{\mathrm{HM}}_*, \overline{\mathrm{HM}}_*)$, framed $\mathrm{SO}(3)$ instanton surgery exact triangles, and the Furuta and Bauer–Furuta $\mathrm{Pin}(2)$-equivariant stable cohomotopy $10/8$ bounds on spin four-manifolds:

1. **Monopole Floer triads and reduced homology** (`MonopoleFloerTriad`): universe-polymorphic $R[U]$-module exact triangles $\overline{\mathrm{HM}}_* \xrightarrow{i_*} \check{\mathrm{HM}}_* \xrightarrow{j_*} \hat{\mathrm{HM}}_* \xrightarrow{p_*} \overline{\mathrm{HM}}_*$ (Kronheimer–Mrowka 2007, Theorem 3.1.1 Eq. (3.4) and Prop. 22.2.1) with invertible $U$-action on $\overline{\mathrm{HM}}_*$, reduced monopole Floer homology $\mathrm{HM}^{\mathrm{red}} = \ker(p_*) = \mathrm{im}(j_*) \subseteq \hat{\mathrm{HM}}_*$, the monopole $L$-space characterizations ($j_* = 0 \iff p_* \text{ injective} \iff i_* \text{ surjective} \iff \mathrm{HM}^{\mathrm{red}} = 0$), and linear equivalence transport.
2. **Concrete Laurent-tower models under standard Lean axioms**: the uncompleted $S^3$ Laurent model triad `sphereThreeMonopoleTriad` with $\check{\mathrm{HM}}_*(S^3; R) \cong R[T, T^{-1}]/R[T]$ (locally nilpotent $U$-action), $\hat{\mathrm{HM}}_*(S^3; R) \cong R[T]$ (injective $U$-action), $\overline{\mathrm{HM}}_*(S^3; R) \cong R[T, T^{-1}]$, and $j_* = 0$, together with the non-$L$-space model `reducedRankOneMonopoleTriad` ($\mathrm{HM}^{\mathrm{red}} \cong R$).
3. **Framed instanton surgery exact triangles** (`FramedInstantonSurgeryTriangle`): exact triangles linking $I^\#(Y)$, $I^\#(Y_0(K))$, and $I^\#(Y_1(K))$, together with rank-nullity subadditivity and total-dimension evenness over division rings.
4. **Even unimodular lattice families $(-E_8)^{2k} \oplus H^m$ and $\mathrm{Pin}(2)$-equivariant $10/8$ bounds**: indefinite even unimodular lattices `negE8EvenPowPlusHyp`, K3 optimality at $k = 1, m = 3$, lattice witnesses on $4(-E_8) \oplus mH$ and $6(-E_8) \oplus mH$, and the atomic published `megatheorem` pillars of Kronheimer–Mrowka (2004) and Furuta (2001), Furuta–Kametani–Matsue (2001), Bauer–Furuta (2004), and Hopkins–Lin–Shi–Xu (2022) with their `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `kronheimer_mrowka_property_p` — Kronheimer–Mrowka Property P Theorem [Kronheimer & Mrowka 2004]
- `bauer_furuta_stolz_bound` — $\mathrm{Pin}(2)$-Equivariant Stable Cohomotopy $10/8 + 4$ Refinement [Furuta 2001]

**Main definitions**

- `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.reducedFrom`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.uReduced`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.quotRangeIMapEquivReduced`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.IsMonopoleLSpace`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.transport`.
- `PaperLib.LowDimTopology.FourManifold.nonnegLaurentSubmodule`, `PaperLib.LowDimTopology.FourManifold.sphereThreeMonopoleTriad`, `PaperLib.LowDimTopology.FourManifold.reducedRankOneMonopoleTriad`, `PaperLib.LowDimTopology.FourManifold.reducedFromEquivRankOne`.
- `PaperLib.LowDimTopology.FourManifold.FramedInstantonSurgeryTriangle`.
- `PaperLib.LowDimTopology.FourManifold.negE8EvenPowPlusHyp`.

**Main results**

- `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.isMonopoleLSpace_iff_injective_pMap`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.isMonopoleLSpace_iff_surjective_iMap`, `PaperLib.LowDimTopology.FourManifold.MonopoleFloerTriad.isMonopoleLSpace_iff_reducedFrom_eq_bot`.
- `PaperLib.LowDimTopology.FourManifold.isMonopoleLSpace_sphereThreeMonopoleTriad`, `PaperLib.LowDimTopology.FourManifold.injective_uFrom_sphereThreeMonopoleTriad`, `PaperLib.LowDimTopology.FourManifold.exists_uTo_pow_eq_zero_sphereThreeMonopoleTriad`, `PaperLib.LowDimTopology.FourManifold.not_isMonopoleLSpace_reducedRankOneMonopoleTriad`.
- `PaperLib.LowDimTopology.FourManifold.FramedInstantonSurgeryTriangle.finrank_iy_le_add`, `PaperLib.LowDimTopology.FourManifold.FramedInstantonSurgeryTriangle.even_sum_finrank`.
- `PaperLib.LowDimTopology.FourManifold.isEven_negE8EvenPowPlusHyp`, `PaperLib.LowDimTopology.FourManifold.isUnimodular_negE8EvenPowPlusHyp`, `PaperLib.LowDimTopology.FourManifold.signature_negE8EvenPowPlusHyp`.
- `PaperLib.LowDimTopology.FourManifold.kronheimer_mrowka_property_p`, `PaperLib.LowDimTopology.FourManifold.bauer_furuta_stolz_bound`, `PaperLib.LowDimTopology.FourManifold.hasPropertyP_rightHandedTrefoil`, `PaperLib.LowDimTopology.FourManifold.not_hasPropertyP_iff_smoothAmbientIsotopic_unknot`, `PaperLib.LowDimTopology.FourManifold.furuta_10_8_k3_optimality`, `PaperLib.LowDimTopology.FourManifold.bauer_ten_eighths_plus_four_of_mod_four_eq_two`, `PaperLib.LowDimTopology.FourManifold.ten_eighths_plus_four_of_mod_four_eq_three`, `PaperLib.LowDimTopology.FourManifold.kronheimer_mrowka_furuta_bauer`.

**Literature-linked results**

- *theorem, close match* — Axiomatized as a PaperLib megatheorem. Kronheimer and Mrowka's theorem that the three-manifold obtained by +1 surgery on a nontrivial knot in the three-sphere has fundamental group admitting a nontrivial homomorphism to SO(3), hence is not a homotopy sphere, which establishes Property P for every nontrivial knot. (1 declaration; Kronheimer & Mrowka 2004)
- *theorem, narrower than source* — Furuta's 10/8 theorem: a closed smooth spin four-manifold with indefinite intersection form satisfies b_2 >= (10/8)|signature| + 2. The Lean statement is restricted to simply connected manifolds with even intersection form and signature -16k, giving b_2^+ >= 2k + 1, together with the sharpness example of the K3 form. (1 declaration; Furuta 2001)
- *theorem, close match* — Axiomatized as a PaperLib megatheorem. Furuta's 10/8 inequality (Theorem 1) proves the offset 1 case (10|signature| + 16 &lt;= 8 b_2) for all k >= 1; the Lean statement additionally records the proved offset 2 (10/8 + 4) refinement for k congruent to 2 and 3 modulo 4 from Furuta-Kametani-Matsue (2001) and Hopkins-Lin-Shi-Xu (2022, Theorem 1.2), restricted to simply connected manifolds with even intersection form. (1 declaration; Furuta 2001)

**Sources**: [Kronheimer & Mrowka 2007](https://doi.org/10.1017/cbo9780511543111), *Monopoles and Three-Manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Scorpan 2005](https://openalex.org/W1534400662), *The wild world of 4-manifolds*; [Kronheimer & Mrowka 2011](https://doi.org/10.1112/jtopol/jtr024), *Knot homology groups from instantons*; [Scaduto 2015](https://doi.org/10.1112/jtopol/jtv012), *Instantons and odd Khovanov homology*; [Kronheimer & Mrowka 2004](https://doi.org/10.2140/gt.2004.8.295), *Witten's conjecture and Property P*; [Furuta 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a5), *Monopole equation and the 11/8-conjecture*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*; [Bauer & Furuta 2004](https://doi.org/10.1007/s00222-003-0288-5), *A stable cohomotopy refinement of Seiberg-Witten invariants: I*; [Furuta, Kametani & Matsue 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a6), *Spin 4-manifolds with signature = -32*; …


### Unimodular Intersection Forms, Wu Characteristic Elements, and Signature Modulo 8

`PaperLib.LowDimTopology.FourManifold.CharacteristicWuRokhlin.WuSignatureCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/CharacteristicWuRokhlin/WuSignatureCongruence.lean) · 86 public theorems · 28 definitions · 1,392 lines

This module develops the mod-2 reduction `L / 2L`, Wu characteristic-element theory, `ℤ/4ℤ`-valued quadratic Gauss sums on `L / 2L`, van der Blij's signature congruence modulo `8`, blowup invariants under `Q ⊕ ⟨±1⟩`, and indefinite odd stabilization isometries for `E₈` and the hyperbolic plane `H`, all under standard Lean axioms.

**Main results**

- `LowDimTopology.WuCerfSeifertPlumb.modTwoQuotient`, `modTwoForm`, `modTwoWuFunctional`, `isCharacteristicVector_iff_modTwoForm`: mod-2 reduction `L / 2L`, nondegeneracy of the induced `ZMod 2`-bilinear form for unimodular `L`, and representability of the Wu functional.
- `LowDimTopology.WuCerfSeifertPlumb.modTwoQuadMod4`, `modTwoGaussSum`, `modTwoGaussSum_sq_eq`: the `ℤ/4ℤ`-valued quadratic refinement on `L / 2L` and the Gauss-sum identity `G(L)² = 2 ^ rank(L) · i ^ Q(w, w)` for every characteristic vector `w`, together with explicit evaluations on `⟨+1⟩`, `⟨-1⟩`, `H`, and `E₈`.
- `LowDimTopology.WuCerfSeifertPlumb.isCharacteristicElement_vanDerBlij_modEight`, `bilinForm_isCharacteristic_vanDerBlij_modEight`, `evenUnimodularLattice_signatureDivByEight`: Wu--van der Blij's congruence `σ(L) ≡ Q(w, w) (mod 8)` and `8 ∣ σ(L)` for even unimodular forms.
- `LowDimTopology.WuCerfSeifertPlumb.posBlowup`, `negBlowup`, `unitBlowup`: signature, parity, unimodularity, and characteristic-vector behavior under `Q ⊕ ⟨±1⟩` blowups.
- `LowDimTopology.WuCerfSeifertPlumb.indefiniteOdd_addOneNegOne_e8PlusH_iso`: explicit stabilization isometries `(-E₈) ⊕ ⟨+1⟩ ≅ ⟨+1⟩ ⊕ 8⟨-1⟩`, `E₈ ⊕ ⟨-1⟩ ≅ 8⟨+1⟩ ⊕ ⟨-1⟩`, `H ⊕ ⟨-1⟩ ≅ ⟨+1⟩ ⊕ 2⟨-1⟩`, and `(E₈ ⊕ H) ⊕ ⟨-1⟩ ≅ 9⟨+1⟩ ⊕ 2⟨-1⟩`.
- Non-vacuity and sharpness witnesses for `⟨±1⟩`, `H`, `E₈`, `(-E₈) ⊕ ⟨+1⟩`, `⟨2⟩`, and `I₁`.

**Literature-linked results**

- *theorem, close match* — van der Blij's congruence: for a unimodular integral symmetric bilinear form, the norm of any characteristic element is congruent to the signature modulo 8. (2 declarations; van der Blij 1959)
- *theorem, close match* — van der Blij's lemma on characteristic elements and the signature modulo 8. (2 declarations; Milnor & Husemoller 1973)
- *theorem, close match* — For an even unimodular lattice the signature is divisible by 8; in particular the rank of a definite even unimodular lattice is divisible by 8. (3 declarations; Serre 1973)
- *theorem, narrower than source* — Structure theorem for indefinite odd unimodular lattices (they are orthogonal sums of copies of &lt;1> and &lt;-1>), verified here by explicit isometries for E8 and the hyperbolic plane stabilized by a rank-one summand. (5 declarations; Serre 1973)

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [van der Blij 1959](https://doi.org/10.1016/s1385-7258(59)50032-3), *An invariant of quadratic forms mod 8*


### Curvature and Local Symmetry of Complex Hyperbolic 2-Space `ℂℍ²`

`PaperLib.LowDimTopology.FourManifold.ComplexHyp2Curvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/ComplexHyp2Curvature.lean) · 4 public theorems · 11 definitions · 548 lines

This module computes the Levi-Civita connection, Riemann curvature tensor, parallel curvature (`∇R = 0`), non-positive sectional curvature (`K ≤ 0`, in fact `K ∈ [-4, -1]`), and Ricci tensor (`Ric = -6 g < 0`) of the Bergman metric on `PaperLib.LowDimTopology.ComplexHyp2`, `e^{2w}(dx² + dy²) + e^{4w}(dz - (x dy - y dx))² + dw²`, under standard Lean axioms.

**Main results**

- `PaperLib.LowDimTopology.ComplexHyp2.hasParallelCurvature`: `ComplexHyp2` is locally symmetric (`∇R = 0`).
- `PaperLib.LowDimTopology.ComplexHyp2.sectionalCurvature_le_zero`: every tangent two-plane of `ComplexHyp2` has non-positive sectional curvature (`K ≤ 0`).
- `PaperLib.LowDimTopology.ComplexHyp2.ricciTensor_self_eq`: the Ricci tensor of `ComplexHyp2` equals `-6 g`.
- `PaperLib.LowDimTopology.ComplexHyp2.ricciTensor_neg`: the Ricci tensor of `ComplexHyp2` is strictly negative definite.

**Literature-linked results**

- *theorem, close match* — Proved under standard Lean axioms: complex hyperbolic 2-space CH^2 with its Bergman metric is locally symmetric (nabla R = 0), has non-positive sectional curvature (K &lt;= 0), and is negatively Einstein with Ric(u, u) = -6 g(u, u) &lt; 0 for u != 0. (4 declarations; Kobayashi & Nomizu 1963; Besse 1987)

**Sources**: [Wall 1986](https://doi.org/10.1016/0040-9383(86)90035-2), *Geometric structures on compact complex analytic surfaces*; [Kobayashi & Nomizu 1963](https://openalex.org/W2089465567), *Foundations of Differential Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Classification of Closed Simply Connected 4-Manifolds (Freedman and Donaldson)

`PaperLib.LowDimTopology.FourManifold.FourManifoldClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/FourManifoldClassification.lean) · 75 public theorems · 19 definitions · 1,466 lines

Flags: **2 megatheorems** (stated, not proved) · 10 results depend on megatheorems · states conjecture(s)

This module develops the theory of integral intersection forms on closed oriented topological `4`-manifolds and the stabilized Kirby–Siebenmann triangulation obstruction under standard Lean axioms, states the open Smooth `4`-Dimensional Poincaré Conjecture as a pure `Prop` definition, proves base-case witnesses and hypothesis-sharpness counterexamples under standard Lean axioms, and registers the canonical published `megatheorem` pillars of Donaldson (1983, 1987) and Freedman (1982) together with their `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `freedman_classification_homeomorph` — Freedman's Topological Classification Theorem with Kirby–Siebenmann Invariant [Freedman 1982; Kirby & Siebenmann 1977]
- `donaldson_diagonalizability` — Donaldson's Diagonalizability Theorem [Donaldson 1983; Donaldson 1987]

**Main definitions**

- `PaperLib.LinearMap.BilinForm.descendTorsionFree`, `PaperLib.LinearMap.BilinForm.descendTorsionFreeIsometryEquiv`: torsion-free quotient descent of an integral bilinear form on `A ⧸ Submodule.torsion ℤ A`.
- `PaperLib.LinearMap.BilinForm.IsPosDefOnInt`, `PaperLib.LinearMap.BilinForm.IsNegDefOnInt`, `PaperLib.LinearMap.BilinForm.IsDefiniteOnInt`, `PaperLib.LinearMap.BilinForm.IsEvenInt`, `PaperLib.LinearMap.BilinForm.IsStandardPosDiagonal`, `PaperLib.LinearMap.BilinForm.IsStandardNegDiagonal`, `PaperLib.LinearMap.BilinForm.IsStandardDefiniteDiagonal`: definiteness, parity, and standard diagonal predicates on `ℤ`-bilinear forms.
- `PaperLib.HomologicalOrientation.intersectionForm`, `PaperLib.HomologicalOrientation.torsionFreeIntersectionForm`: canonical cup-product intersection form `Q_M(α, β) = ⟨α ⌣ β, [M]⟩` and its torsion-free descent.
- `PaperLib.LowDimTopology.FourManifold.SmoothFourDimensionalPoincareConjecture`: the open Smooth `4`-Dimensional Poincaré Conjecture stated strictly as a `Prop` definition.
- `PaperLib.LowDimTopology.FourManifold.hyperbolicPlaneForm`: the indefinite even unimodular hyperbolic plane form `H`.
- `PaperLib.LowDimTopology.FourManifold.HasVanishingKirbySiebenmann`: vanishing of the Kirby–Siebenmann obstruction of a topological space `M`, encoded via smoothability of the stabilized `5`-manifold `M × ℝ`.

**Main results**

- **Algebraic API & lattice bridges**: `PaperLib.LinearMap.BilinForm.isStandardPosDiagonal_iff_exists_basis`, `PaperLib.LinearMap.BilinForm.not_isStandardDefiniteDiagonal_of_isEvenInt_nontrivial`, `PaperLib.IntegralLattice.integralForm_isPosDefOnInt_iff`, `PaperLib.IntegralLattice.integralForm_isNegDefOnInt_iff`, `PaperLib.IntegralLattice.integralForm_isEvenInt_iff`, `PaperLib.IntegralLattice.integralForm_isStandardPosDiagonal_iff`, and `PaperLib.HomologicalOrientation.intersectionForm_eq_or_eq_neg_of_chartedSpace`.
- **Kirby–Siebenmann API (standard Lean axioms)** (in `PaperLib.LowDimTopology.FourManifold`): `hasVanishingKirbySiebenmann_iff`, `HasVanishingKirbySiebenmann.of_homeomorph`, `hasVanishingKirbySiebenmann_congr`, `hasVanishingKirbySiebenmann_of_isManifold`, and `hasVanishingKirbySiebenmann_of_isSmoothable`.
- **Base cases & sharpness counterexamples (standard Lean axioms)** (in `PaperLib.LowDimTopology.FourManifold`): `nonempty_diffeomorph_sphere_four_self`, `subsingleton_integralCohomology_two_sphere_four`, `isStandardPosDiagonal_intersectionForm_sphere_four`, `isEvenInt_intersectionForm_sphere_four`, `isStandardPosDiagonal_unitLattice`, `isStandardPosDiagonal_of_isPosDef_isUnimodular_finrank_le_five`, `not_isStandardPosDiagonal_typeE₈RootLattice`, `not_isStandardNegDiagonal_e8Plumbing`, `hyperbolicPlaneForm_not_isDefiniteOnInt`, `nontrivial_integralCohomology_two_complexProjectiveSpace_two`, `isEmpty_homeomorph_complexProjectiveSpace_two_sphere_four`, and `isEmpty_homeomorph_euclideanSpace_four_sphere_four`.
- **Canonical megatheorems & corollaries** (in `PaperLib.LowDimTopology.FourManifold`): `freedman_classification_homeomorph`, `donaldson_diagonalizability`, `freedman_classification_iff_kirbySiebenmann`, `freedman_classification_of_isSmoothable`, `freedman_kirbySiebenmann_iff_of_isEven`, `freedman_classification_even`, `freedman_classification_atMostTwo`, `donaldson_diagonalizability_negDef`, `donaldson_diagonalizability_definite`, `donaldson_not_isEven_of_definite_nontrivial`, `freedman_poincare_homeomorph`, and `smoothFourDimensionalPoincareConjecture_iff_subsingleton_integralCohomology_two`.

**Literature-linked results**

- *conjecture, close match* — Open Smooth 4-Dimensional Poincaré Conjecture: every closed simply connected smooth 4-manifold homeomorphic to S⁴ is smoothly diffeomorphic to S⁴. (1 declaration; Freedman 1982; Donaldson 1983)
- *theorem, exact match* — Donaldson's diagonalizability megatheorem: any closed connected oriented smooth 4-manifold with positive definite torsion-free intersection form has standard diagonal intersection form. (1 declaration; Donaldson 1983; Donaldson 1987)
- *theorem, exact match* — Unified Freedman classification megatheorem with Kirby–Siebenmann invariant: closed simply connected oriented topological 4-manifolds with isometric intersection forms are homeomorphic whenever the form is even or their Kirby–Siebenmann obstructions agree. (1 declaration; Freedman 1982; Kirby & Siebenmann 1977)
- *theorem, close match* — Kirby–Siebenmann obstruction API, non-diagonalizability of the E₈ lattice, definite Donaldson corollaries, unified Freedman classification consequences, Freedman's 4-dimensional topological Poincaré theorem, and cohomological reformulation of the Smooth 4D Poincaré Conjecture. (75 declarations; Freedman 1982; Donaldson 1983; Kirby & Siebenmann 1977)

**Sources**: [Freedman 1982](https://doi.org/10.4310/jdg/1214437136), *The topology of four-dimensional manifolds*; [Donaldson 1983](https://doi.org/10.4310/jdg/1214437665), *An application of gauge theory to four-dimensional topology*; [Donaldson 1987](https://doi.org/10.4310/jdg/1214441485), *The orientation of Yang-Mills moduli spaces and 4-manifold topology*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations. (AM-88)*; [Donaldson & Kronheimer 1990](https://doi.org/10.1093/oso/9780198535539.001.0001), *The Geometry of Four-Manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Four-Manifold Irreducibility Obstructions and Hyperbolic–Diagonal Lattices

`PaperLib.LowDimTopology.FourManifold.FourManifoldIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/FourManifoldIrreducibility.lean) · 58 public theorems · 9 definitions · 1,113 lines

Flags: 1 result depend on megatheorems

This module develops rational inertia and signature bounds under standard Lean axioms for integral bilinear forms and closed oriented `4`-manifolds, derives Furuta's spin obstruction for `b₂⁺ = 1 < b₂⁻`, formalizes orthogonal splittings along `(-1)`-classes and blowup-pair criteria, and builds the negative-diagonal (`-I_k`) and hyperbolic–diagonal (`H^m ⊕ (-I_k)`) unimodular lattice infrastructure.

**Main definitions**

- `PaperLib.LinearMap.BilinForm.SplitsNegUnitSummand`: predicate expressing that an integral bilinear form represents `-1` on some vector.
- `PaperLib.LowDimTopology.FourManifold.negDiagForm`: the standard negative-diagonal integral bilinear form `-I_k` on `Fin k → ℤ`.
- `PaperLib.LowDimTopology.FourManifold.hyperbolicNegDiagForm`, `PaperLib.LowDimTopology.FourManifold.hypBaseX`, `PaperLib.LowDimTopology.FourManifold.hypBaseY`, `PaperLib.LowDimTopology.FourManifold.negDiagBaseQ`: the unimodular lattice `H^m ⊕ (-I_k)` on `(Fin m → ℤ × ℤ) × (Fin k → ℤ)` together with its standard hyperbolic and diagonal generators.

**Main results**

- **Signature-inertia bounds** (`PaperLib.LinearMap.BilinForm`): `sigPosInt_add_sigNegInt_le_rankInt`, `signatureInt_abs_le_rankInt`, `sigPosInt_add_sigNegInt_eq_rankInt_of_nondegenerate`.
- **Orthogonal splittings, blowup pairs & characteristic inequalities** (`PaperLib.LinearMap.BilinForm`): `splitsNegUnitSummand_iff`, `IsometryEquiv.splitsNegUnitSummand_iff`, `orthogonal_splitting_of_apply_self_eq_neg_one`, `isCompl_span_orthogonal_of_apply_self_eq_neg_one`, `no_blowup_pair_of_diff_self_ne_neg_four`, `apply_self_reflection_neg_unit`, `diff_reflection_neg_unit_self`, `forall_diff_self_ne_neg_four_of_pair_neg`, `odd_apply_of_isCharacteristic_of_odd_self`, `mul_apply_self_le_two_mul_of_ortho_nonpos`.
- **4-manifold Betti bounds & Furuta spin obstruction** (`PaperLib.HomologicalOrientation`): `b2Pos_add_b2Neg_le_b2`, `abs_signature_le_b2`, `b2Pos_add_b2Neg_eq_b2`, `not_isEvenInt_of_b2Pos_eq_one_of_one_lt_b2Neg`.
- **Negative-diagonal forms `-I_k`** (`PaperLib.LowDimTopology.FourManifold`): `negDiagForm_apply`, `negDiagForm_isSymm`, `negDiagForm_isNegDefOnInt`, `negDiagForm_odd_of_isCharacteristic`, `negDiagForm_isCharacteristic_iff`, `negDiagForm_apply_self_le_neg_of_isCharacteristic`, `negDiagForm_apply_self_eq_neg_of_abs_eq_one`, `negDiagForm_scaled_apply_self_le_of_isCharacteristic`.
- **Hyperbolic–diagonal lattices `H^m ⊕ (-I_k)`** (`PaperLib.LowDimTopology.FourManifold`): basis pairings, `hyperbolicNegDiagForm_isSymm`, `hyperbolicNegDiagForm_bijective`, `hyperbolicNegDiagForm_baseChange_nondegenerate`, `hyperbolicNegDiagForm_sigPosInt`, `hyperbolicNegDiagForm_rankInt`, `hyperbolicNegDiagForm_sigNegInt`, `hyperbolicNegDiagForm_signatureInt`, `hyperbolicNegDiagForm_apply_self`, `hyperbolicNegDiagForm_odd_negDiagBaseQ_of_isCharacteristic`, `hyperbolicNegDiagForm_isCharacteristic_iff`, `hyperbolicNegDiagForm_isEvenInt_iff`, `hyperbolicNegDiagForm_splitsNegUnitSummand_iff`, `hyperbolicNegDiagForm_isNegDefOnInt_iff`, `hyperbolicNegDiagForm_apply_self_le_of_vanish_pairs`, `hyperbolicNegDiagForm_apply_self_le_zero_of_vanish_y`, `hyperbolicNegDiagForm_apply_self_le_of_isotropic_pair`, `hyperbolicNegDiagForm_apply_self_le_of_vanish_pairs_of_isCharacteristic`.

**Literature-linked results**

- *theorem, close match* — Signature-inertia bounds, orthogonal splittings and blowup-pair criteria along (-1)-classes, Furuta spin obstruction for b₂⁺ = 1 &lt; b₂⁻, and characteristic-class and complement-vanishing bounds on -I_k and H^m ⊕ (-I_k). (58 declarations; Furuta 2001; Donaldson 1987)

**Sources**: [Furuta 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a5), *Monopole equation and the 11/8-conjecture*; [Donaldson 1987](https://doi.org/10.4310/jdg/1214441485), *The orientation of Yang-Mills moduli spaces and 4-manifold topology*; [Scorpan 2005](https://openalex.org/W1534400662), *The wild world of 4-manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Four-Dimensional Geometric Manifolds and Model Spaces

`PaperLib.LowDimTopology.FourManifold.Geometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/Geometry.lean) · 134 public theorems · 69 definitions · 1,482 lines

This module formalizes the nineteen closed-realizable four-dimensional model geometries in the Filipkiewicz--Wall--Hillman classification, extending `TauCeti.ModelGeometry`. We construct the five analytic left-invariant Riemannian 4-space models (`Nil4`, `Sol4Zero`, `Sol4One`, `Sol4mn p`, `ComplexHyp2`), assemble `PaperLib.LowDimTopology.FourDimGeometry` with its uniform manifold, Riemannian, dimension-four, and simple-connectedness instances, define `PaperLib.LowDimTopology.HasGeometricStructure4D`, and prove basic classification properties and finiteness of `FundamentalGroup M x` for compact geometries.

**Main declarations**

- `PaperLib.LowDimTopology.Sol4Param`: integer parameters `(m, n)` and distinct positive eigenvalues `λ₁ < λ₂ < λ₃` of `t³ - m t² + n t - 1 = 0`.
- `PaperLib.LowDimTopology.Nil4`, `PaperLib.LowDimTopology.Sol4Zero`, `PaperLib.LowDimTopology.Sol4One`, `PaperLib.LowDimTopology.Sol4mn`, `PaperLib.LowDimTopology.ComplexHyp2`: the five new analytic Riemannian 4-space models.
- `PaperLib.LowDimTopology.FourDimGeometry`: the 19 closed-realizable 4D geometries.
- `PaperLib.LowDimTopology.HasGeometricStructure4D`: geometric structures on `FourDimGeometry`.
- `PaperLib.LowDimTopology.FourDimGeometry.IsCompact`, `PaperLib.LowDimTopology.FourDimGeometry.IsAspherical`, `PaperLib.LowDimTopology.FourDimGeometry.IsSolvableOrVirtuallyAbelian`, `PaperLib.LowDimTopology.FourDimGeometry.IsHyperbolic`, `PaperLib.LowDimTopology.FourDimGeometry.tableAmenableCategory`: classification predicates and amenable category table values.
- `PaperLib.LowDimTopology.HasGeometricStructure4D.finite_fundamentalGroup_of_isCompact`: finiteness of `FundamentalGroup M x` for spaces modeled on a compact 4D geometry.

**Sources**: [Hillman 2002](https://doi.org/10.48550/arxiv.math/0212142), *Four-manifolds, geometries and knots*; [Wall 1986](https://doi.org/10.1016/0040-9383(86)90035-2), *Geometric structures on compact complex analytic surfaces*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### Unimodular Symmetric Intersection Forms, Parity, Wu Elements, and Stabilization

`PaperLib.LowDimTopology.FourManifold.IntersectionFormRokhlin.UnimodularFormParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/IntersectionFormRokhlin/UnimodularFormParity.lean) · 104 public theorems · 15 definitions · 1,265 lines

This module develops the foundational lattice-theoretic toolkit for symmetric unimodular intersection forms of closed oriented smooth 4-manifolds and involutive automorphisms arising from Akbulut corks, built directly on canonical `TauCeti.IntegralLattice` carriers under standard Lean axioms.

**Main declarations**

- `LowDimTopology.DehnWuHandle.IntersectionFormParity` and `formParity`: Type II (even) vs. Type I (odd) parity classification of integral symmetric bilinear forms, with invariance under isometry, negation, and orthogonal direct sums.
- `LowDimTopology.DehnWuHandle.signedSignature`: the signed signature `σ(L) = b₂⁺(L) - b₂⁻(L) ∈ ℤ`, with additivity under orthogonal sums, sign reversal under negation, definiteness characterizations, the rank bound `|σ(L)| ≤ rk(L)`, and the parity congruence `σ(L) ≡ rk(L) (mod 2)` for nondegenerate forms.
- `LowDimTopology.DehnWuHandle.IsCharacteristicWuElement`: characteristic (Wu) elements `w ∈ L` satisfying `Q(x, x) ≡ Q(x, w) (mod 2)` for all `x ∈ L`, proved equivalent to `TauCeti.IntegralLattice.IsCharacteristicVector`, together with existence and `2L`-coset uniqueness for unimodular forms and `mod 8` / `mod 16` shift congruences.
- `LowDimTopology.DehnWuHandle.vanDerBlij_characteristicSq_congr_signature_mod8` and `LowDimTopology.DehnWuHandle.evenUnimodularForm_signature_dvd_eight`: van der Blij's lemma `w² ≡ σ(L) (mod 8)`, divisibility `8 ∣ σ(L)` for even unimodular forms, evenness of the rank of every even unimodular form, divisibility `8 ∣ rk(L)` for definite even unimodular forms, and a non-unimodular sharpness witness (`⟨2⟩`).
- `LowDimTopology.DehnWuHandle.e8Lattice`, `evenUnimodularK3Lattice`, `evenUnimodular_isUnimodular_orthogonalSum_iff`, `evenUnimodular_isUnimodular_neg_iff`, `isEven_hyperbolicPlane`, and canonical 4-manifold intersection form invariants for `E₈`, `H`, `⟨±1⟩`, and the `K3` surface form `2(-E₈) ⊕ 3H` (even, unimodular, indefinite, rank 22, signature `-16`).
- `LowDimTopology.DehnWuHandle.oddStabilizationIsometry`, `oddStabilization_exists_isometry`, and `oddStabilization_finrank`: explicit integral lattice isometry `L ⊕ ⟨1⟩ ⊕ ⟨-1⟩ ≃ L ⊕ H` for any odd integral lattice `L` (containing a vector `v₀` of odd self-intersection), yielding `ℂP² # ℂP² # ℂP²̄ ≃ ℂP² # (S² × S²)` on intersection forms.
- `LowDimTopology.DehnWuHandle.IsLatticeInvolution`, `latticeInvolutionPosEigenspace`, `latticeInvolutionNegEigenspace`, and concrete Akbulut-style involution witnesses on `H`, `⟨1⟩ ⊕ ⟨1⟩`, and `E₈`: orthogonality and rational direct-sum decomposition of the `±1` eigenspaces, the index-two sublattice inclusion `2L ⊆ L₊ ⊕ L₋`, and preservation of characteristic Wu elements.

**Literature-linked results**

- *theorem, close match* — van der Blij's congruence: for a unimodular integral symmetric bilinear form, the norm of a characteristic element is congruent to the signature modulo 8. (3 declarations; van der Blij 1959)
- *theorem, close match* — van der Blij's lemma on characteristic elements and the signature modulo 8. (1 declaration; Milnor & Husemoller 1973)
- *theorem, close match* — For an even unimodular lattice the signature is divisible by 8; in particular the rank is even and the rank of a definite even unimodular lattice is divisible by 8. (4 declarations; Serre 1973)

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Scorpan 2005](https://openalex.org/W1534400662), *The wild world of 4-manifolds*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [van der Blij 1959](https://doi.org/10.1016/s1385-7258(59)50032-3), *An invariant of quadratic forms mod 8*


### Quotient Realizations of Hyperbolic Surfaces, Tori, and Klein Bottles

`PaperLib.LowDimTopology.FourManifold.ModelQuotients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/ModelQuotients.lean) · 13 public theorems · 17 definitions · 1,492 lines

This module constructs concrete orbit-space realizations of closed two-dimensional geometric factors and embeds their products into the four-dimensional `ℍ² × ℝ²` model geometry `PaperLib.LowDimTopology.FourDimGeometry.h2ProdR2`:

**Main definitions**

- `PaperLib.LowDimTopology.FourManifold.uhpToUhsHomeo`: canonical homeomorphism from `UpperHalfPlane` to `TauCeti.UpperHalfSpace ℝ`.
- `PaperLib.LowDimTopology.FourManifold.pslUpperHalfSpaceIsom`: group homomorphism from `PSL(2, ℝ)` to the Riemannian isometry group of `TauCeti.UpperHalfSpace ℝ`.
- `PaperLib.LowDimTopology.FourManifold.euclGlideCLM`, `PaperLib.LowDimTopology.FourManifold.euclGlideIsom`: Euclidean glide-reflection isometries of `EuclideanSpace ℝ (Fin 2)`.
- `PaperLib.LowDimTopology.FourManifold.torusLatSubgroup`, `PaperLib.LowDimTopology.FourManifold.torusQuotHomeo`: the integer translation lattice `ℤ²` and its quotient homeomorphism to `Circle × Circle`.
- `PaperLib.LowDimTopology.FourManifold.kleinSign`, `PaperLib.LowDimTopology.FourManifold.kleinIsom`, `PaperLib.LowDimTopology.FourManifold.kleinLatSubgroup`: the discrete glide-reflection lattice on `EuclideanSpace ℝ (Fin 2)` whose quotient is the Klein bottle.
- `PaperLib.LowDimTopology.FourManifold.hyperbolicSurfaceUhsGroup`, `PaperLib.LowDimTopology.FourManifold.hyperbolicSurfaceUhsQuotHomeo`: realization of a closed genus-`g` hyperbolic surface (`g ≥ 2`) as an orbit quotient of `TauCeti.UpperHalfSpace ℝ`.

**Main results**

- `PaperLib.LowDimTopology.FourManifold.torusLatSubgroup_properlyDiscontinuous`, `PaperLib.LowDimTopology.FourManifold.torusLatSubgroup_isCancel`: proper discontinuity and freeness of the `ℤ²` lattice action on `EuclideanSpace ℝ (Fin 2)`.
- `PaperLib.LowDimTopology.FourManifold.kleinLatSubgroup_properlyDiscontinuous`, `PaperLib.LowDimTopology.FourManifold.kleinLatSubgroup_isCancel`, `PaperLib.LowDimTopology.FourManifold.kleinQuot_compactSpace`, `PaperLib.LowDimTopology.FourManifold.kleinQuot_prod_not_homologicalOrientation`: proper discontinuity, freeness, compactness, and non-orientability of products with the Klein-bottle quotient.
- `PaperLib.LowDimTopology.FourManifold.isOpenMap_orbitRel_quotient`, `PaperLib.LowDimTopology.FourManifold.hasGeometricStructure4D_h2ProdR2_of_factors`: openness of orbit quotient maps and geometric structure on products of two-dimensional orbit quotients.
- `PaperLib.LowDimTopology.FourManifold.hyperbolicSurfaceUhsGroup_properlyDiscontinuous`, `PaperLib.LowDimTopology.FourManifold.hyperbolicSurfaceUhsGroup_isCancel`: proper discontinuity and freeness of `hyperbolicSurfaceUhsGroup`.

**Sources**: [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### Non-Domination from Non-Aspherical Four-Geometries to Aspherical Manifolds

`PaperLib.LowDimTopology.FourManifold.NonAsphericalDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/NonAsphericalDomination.lean) · 6 public theorems · 2 definitions · 679 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that no closed connected oriented four-dimensional topological manifold modeled on a non-aspherical four-dimensional geometry (`S⁴`, `ℂP²`, `S² × S²`, `S³ × ℝ`, `S² × ℝ²`, or `S² × ℍ²`) admits a continuous map of nonzero topological degree into a closed connected oriented four-manifold whose higher homotopy groups `π_k` (`k ≥ 2`) vanish.

**Main results**

- `PaperLib.LowDimTopology.FourManifold.` + `subsingleton_classifyingSpace_singularCohomology_of_isCompact`: `H^4(BΓ; ℝ) = 0` for any properly discontinuous subgroup `Γ` of isometries of a compact four-geometry (`S⁴`, `ℂP²`, or `S² × S²`).
- `PaperLib.LowDimTopology.FourManifold.subsingleton_classifyingSpace_singularCohomology_s3ProdR`: `H^4(BΓ; ℝ) = 0` for any properly discontinuous subgroup `Γ ≤ Isom(S³ × ℝ)`.
- `PaperLib.LowDimTopology.FourManifold.subsingleton_classifyingSpace_singularCohomology_s2ProdR2`: `H^4(BΓ; ℝ) = 0` for any properly discontinuous cocompact subgroup `Γ ≤ Isom(S² × ℝ²)`.
- `PaperLib.LowDimTopology.FourManifold.subsingleton_classifyingSpace_singularCohomology_s2ProdH2`: `H^4(BΓ; ℝ) = 0` for any properly discontinuous cocompact subgroup `Γ ≤ Isom(S² × ℍ²)`.
- `PaperLib.LowDimTopology.FourManifold.` + `subsingleton_classifyingSpace_singularCohomology_of_not_isAspherical`: `H^4(BΓ; ℝ) = 0` for any properly discontinuous cocompact subgroup `Γ ≤ Isom(G.Space)` when `¬ G.IsAspherical`.
- `PaperLib.LowDimTopology.FourManifold.degree_eq_zero_of_hasGeometricStructure4D_nonAspherical`: every continuous map `f : C(M, N)` from a closed connected oriented 4-manifold `M` modeled on a non-aspherical 4-geometry into a closed connected oriented 4-manifold `N` with `π_k(N) = 0` for all `k ≥ 2` has topological degree `0`.

**Literature-linked results**

- *theorem, close match* — Vanishing of degree-four real classifying-space cohomology H^4(BGamma; R) across all four non-aspherical geometric regimes: compact geometries (S^4, CP^2, S^2 x S^2), S^3 x R, S^2 x R^2, and S^2 x H^2. (5 declarations; Brown 1982; Charlap 1986; Raghunathan 1972; Bridson & Haefliger 1999)
- *theorem, exact match* — Every continuous map from a closed connected oriented four-manifold modeled on a non-aspherical four-dimensional geometry into a closed connected oriented four-manifold with vanishing higher homotopy groups pi_k (k >= 2) has topological degree zero. (1 declaration; Neofytidis & Zhang 2021)

**Sources**: [Neofytidis & Zhang 2021](https://doi.org/10.2140/pjm.2021.315.209), *Geometric structures, the Gromov order, Kodaira dimensions and simplicial volume*; [Hillman 2002](https://doi.org/10.48550/arxiv.math/0212142), *Four-manifolds, geometries and knots*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Charlap 1986](https://doi.org/10.1007/978-1-4613-8687-2), *Bieberbach Groups and Flat Manifolds*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Andreotti–Frankel–Eliashberg–Gompf Stein Homological Dimension Theorem

`PaperLib.LowDimTopology.FourManifold.SteinCohomologyPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/SteinCohomologyPillar.lean) · 5 public theorems · 0 definitions · 142 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module isolates the Andreotti–Frankel–Eliashberg–Gompf homological dimension theorem for Stein complex manifolds (`PaperLib.LowDimTopology.FourManifold.andreotti_frankel_eliashberg_stein_cohomology_vanishing`), together with its positive Stein base cases and geometric non-Steinness obstructions proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and its cohomological corollaries.

**Megatheorems (literature results taken as axioms)**

- `andreotti_frankel_eliashberg_stein_cohomology_vanishing` — Andreotti–Frankel–Eliashberg–Gompf Stein Homological Dimension Theorem [Andreotti & Frankel 1959; Eliashberg 1990; Gompf 1998]

**Main results**

- Inside `namespace PaperLib.LowDimTopology.FourManifold`:
- `isSteinManifold_complex_plane_and_openBall`: standard-Lean-axioms verification that both `ℂⁿ` (`Fin n → ℂ`) and open polydiscs `Metric.ball z₀ r` (`r > 0`) are Stein manifolds.
- `not_isSteinManifold_puncturedComplexPlane2_open`: standard-Lean-axioms Hartogs / Kontinuitätssatz obstruction showing `ℂ² \ {0}` is not a Stein manifold.
- `not_isSteinManifold_compact_complex_manifold`: standard-Lean-axioms maximum-modulus obstruction showing no nontrivial compact preconnected boundaryless complex manifold is Stein.
- `andreotti_frankel_eliashberg_stein_cohomology_vanishing`: `megatheorem` asserting that every `n`-dimensional Stein complex manifold `W` has vanishing integral singular cohomology in all degrees `k > n`.
- `isSteinManifold_cohomology_vanishing_complex_plane2`: `@[megatheorem_corollary]` specializing Stein cohomology vanishing to `ℂ²` (`Fin 2 → ℂ`) in degrees `k > 2`.
- `not_isSteinManifold_of_nontrivial_cohomology_gt`: `@[megatheorem_corollary]` obstructing Stein structures on any complex `n`-manifold with nontrivial integral cohomology in some degree `k > n`.

**Literature-linked results**

- *theorem, close match* — Andreotti-Frankel-Eliashberg-Gompf theorem: an n-dimensional Stein complex manifold has vanishing integral singular cohomology in all degrees k > n. (1 declaration; Andreotti & Frankel 1959; Eliashberg 1990; Gompf 1998)
- *theorem, related* — Cohomological specialization to C^2 in degrees k > 2 and general topological obstruction to Stein structures from nontrivial H^k(W; Z) for k > n. (2 declarations; Andreotti & Frankel 1959; Eliashberg 1990; Gompf 1998)
- *theorem, related* — Positive Stein model spaces (C^n and open polydiscs) and standard-Lean-axioms sharpness obstructions (punctured complex 2-plane and nontrivial compact preconnected complex manifolds). (3 declarations; Andreotti & Frankel 1959; Eliashberg 1990; Gompf 1998)

**Sources**: [Andreotti & Frankel 1959](https://doi.org/10.2307/1970034), *The Lefschetz Theorem on Hyperplane Sections*; [Eliashberg 1990](https://doi.org/10.1142/s0129167x90000034), *Topological characterization of Stein manifolds of dimension > 2*; [Gompf 1998](https://doi.org/10.2307/121005), *Handlebody construction of Stein surfaces*


### Four-Dimensional 1-Handlebodies and Gay–Kirby Trisections

`PaperLib.LowDimTopology.FourManifold.Trisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/Trisection.lean) · 15 public theorems · 5 definitions · 289 lines

This module formalizes the topological foundations of standard $4$-dimensional orientable $1$-handlebodies and Gay–Kirby $(g; k_1, k_2, k_3)$-trisections of topological spaces under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.FourManifold.fourDimOneHandlebody`: standard $4$-dimensional $1$-handlebody $\natural^k(S^1 \times B^3)$, modeled as `TauCeti.handlebody k ×ˢ [-1, 1]`.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection`: topological Gay–Kirby $(g; k_1, k_2, k_3)$-trisection of a space `X` into three sectors homeomorphic to `fourDimOneHandlebody kᵢ` with pairwise disjoint interiors, pairwise intersections homeomorphic to `TauCeti.handlebody g`, and triple intersection homeomorphic to `frontier (TauCeti.handlebody g)`.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.IsBalanced`: balance predicate `k₁ = k₂ ∧ k₂ = k₃`.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.mapHomeomorph`: transport of a trisection along a homeomorphism `X ≃ₜ Y`.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.rotateSectors`: cyclic permutation of the three sectors from $(g; k_1, k_2, k_3)$ to $(g; k_2, k_3, k_1)$.

**Main results**

- `PaperLib.LowDimTopology.FourManifold.fourDimOneHandlebody_def`, `PaperLib.LowDimTopology.FourManifold.mem_fourDimOneHandlebody_iff`, `PaperLib.LowDimTopology.FourManifold.isCompact_fourDimOneHandlebody`, `PaperLib.LowDimTopology.FourManifold.isClosed_fourDimOneHandlebody`, `PaperLib.LowDimTopology.FourManifold.fourDimOneHandlebody_zero`, `PaperLib.LowDimTopology.FourManifold.nonempty_homeomorph_closedBall_fourDimOneHandlebody_zero`: compactness, closedness, and $k = 0$ closed $4$-ball identification for `fourDimOneHandlebody`.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isBalanced_iff`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isBalanced_same`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isBalanced_rotateSectors_iff`: balance characterizations and invariance under cyclic sector rotation.
- `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isCompact_sector`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isClosed_sector`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isCompact_inter`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isCompact_central`, `PaperLib.LowDimTopology.FourManifold.GayKirbyTrisection.isCompactSpace`: compactness and closedness of sectors, pairwise intersections, central surface, and ambient space.
- `PaperLib.LowDimTopology.FourManifold.isEmpty_gayKirbyTrisection_euclideanSpace_four`: sharpness witness showing Euclidean $4$-space admits no Gay–Kirby trisection.

**Sources**: [Gay & Kirby 2016](https://doi.org/10.2140/gt.2016.20.3097), *Trisecting 4-manifolds*


### Gay–Kirby Balanced Trisection Existence Theorem

`PaperLib.LowDimTopology.FourManifold.TrisectionPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/TrisectionPillar.lean) · 6 public theorems · 0 definitions · 178 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module isolates the Gay–Kirby balanced trisection existence theorem (`PaperLib.LowDimTopology.FourManifold.gay_kirby_balanced_trisection_existence`) for closed, connected, oriented smooth $4$-manifolds, together with standard-Lean-axioms compactness, closedness, non-compactness sharpness, and $4$-sphere orientation checks, as well as immediate balanced and topological-invariance corollaries.

**Megatheorems (literature results taken as axioms)**

- `gay_kirby_balanced_trisection_existence` — Gay–Kirby Balanced Trisection Existence Theorem [Gay & Kirby 2016]

**Main results**

- Inside `namespace PaperLib.LowDimTopology.FourManifold`:
- `compactness_and_closed_sectors_of_gayKirbyTrisection`: standard-Lean-axioms verification that any Gay–Kirby trisection of a Hausdorff space forces ambient compactness, closed sectors and pairwise intersections, and a compact central surface.
- `sharpness_noncompact_euclideanSpace_four_trisection`: standard-Lean-axioms sharpness check showing $\mathbb{R}^4$ admits no Gay–Kirby trisection, whereas the closed unit $4$-ball is homeomorphic to `fourDimOneHandlebody 0`.
- `sphere_four_orientable_manifold`: standard-Lean-axioms verification that the unit $4$-sphere $S^4 \subseteq \mathbb{R}^5$ satisfies all manifold and orientability hypotheses of the existence theorem.
- `gay_kirby_balanced_trisection_existence`: `megatheorem` asserting that every closed, connected, oriented smooth $4$-manifold $X$ admits a balanced $(g; k, k, k)$-trisection with $k \le g$.
- `exists_balanced_gayKirbyTrisection_isBalanced`: `@[megatheorem_corollary]` producing a balanced $(g; k, k, k)$-trisection `T` with `k ≤ g ∧ T.IsBalanced`.
- `exists_balanced_gayKirbyTrisection_of_homeomorph`: `@[megatheorem_corollary]` transporting balanced trisection existence along any homeomorphism `X ≃ₜ Y`.
- `exists_balanced_gayKirbyTrisection_sphere_four`: `@[megatheorem_corollary]` instantiating balanced trisection existence on the unit $4$-sphere $S^4$.

**Literature-linked results**

- *theorem, close match* — Gay and Kirby (2016), Theorem 1: every closed, connected, oriented smooth 4-manifold admits a balanced (g; k, k, k)-trisection with k &lt;= g. (1 declaration; Gay & Kirby 2016)
- *theorem, related* — Balancedness, homeomorphism transport, and unit 4-sphere corollaries of the Gay-Kirby balanced trisection existence theorem. (3 declarations; Gay & Kirby 2016)
- *theorem, related* — Standard-Lean-axioms compactness, closedness, non-compact R^4 sharpness, and S^4 manifold/orientation verification results. (3 declarations; Gay & Kirby 2016)

**Sources**: [Gay & Kirby 2016](https://doi.org/10.2140/gt.2016.20.3097), *Trisecting 4-manifolds*


### Unimodular Lattices, Van der Blij's Theorem, `E₈`, and Indefinite Odd Classification

`PaperLib.LowDimTopology.FourManifold.UnimodularE8SpinCChar.UnimodularWuCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/FourManifold/UnimodularE8SpinCChar/UnimodularWuCharacteristic.lean) · 13 public theorems · 5 definitions · 1,309 lines

This module develops foundational results on unimodular integral lattices over `ℤ` using the `TauCeti.IntegralLattice` framework under standard Lean axioms:

1. **Wu / Spinᶜ characteristic vectors and Van der Blij's theorem**: existence and coset structure of characteristic vectors on unimodular lattices, congruence of `L.integralNorm w` with `L.sigPos - L.sigNeg` modulo `8`, and divisibility `8 ∣ L.sigPos - L.sigNeg` for even unimodular lattices.
2. **Metabolic stabilization, `E₈`, and hyperbolic planes**: for every even unimodular lattice `L`, `L ⊕ (-L)` is isometric to an orthogonal sum of hyperbolic planes `H`, yielding `E₈ ⊕ (-E₈) ≅ 8H`, the four-manifold stabilization identity `⟨1⟩ ⊕ (-E₈) ≅ ⟨1⟩ ⊕ 8⟨-1⟩`, and the splitting identities `H ⊕ ⟨1⟩ ≅ 2⟨1⟩ ⊕ ⟨-1⟩` and `H ⊕ ⟨-1⟩ ≅ 2⟨-1⟩ ⊕ ⟨1⟩`.
3. **Classification of indefinite odd unimodular lattices**: every indefinite odd unimodular lattice `L` is isometric to `p⟨1⟩ ⊕ q⟨-1⟩` where `p = L.sigPos` and `q = L.sigNeg`, proved by strong induction on rank using Hasse–Minkowski isotropy for rank `≥ 5`, Minkowski's convex body theorem for ranks `3, 4`, and rational isotropic vectors for rank `2`.

**Public declarations** (extracted from source; the module docstring lists none)

`characteristicElement_sigCongr_modEight`, `vanDerBlij_evenUnimodular_sigModEight`, `evenUnimodular_orthogonalSum_neg_iso_hyperbolicPi`, `e8PlusNegE8_iso_eightHyperbolicPlanes`, `rankOne_one_orthogonalSum_negE8_iso`, `hyperbolicPlane_orthogonalSum_rankOne_one_iso`, `hyperbolicPlane_orthogonalSum_rankOne_neg_one_iso`, `evenIndefiniteUnimodular_rankTwo_iso_hyperbolicPlane`, `indefiniteOddUnimodular_diagonalIso`, `hyperbolicPlane_witness`, `typeE₈RootLattice_witness`, `rankOne_one_orthogonalSum_rankOne_neg_one_witness`, `rankOne_one_orthogonalSum_negE8_witness`

**Literature-linked results**

- *theorem, close match* — van der Blij's congruence: for a unimodular integral lattice the norm of any characteristic vector is congruent to the signature modulo 8. (1 declaration; van der Blij 1959)
- *theorem, close match* — For an even unimodular lattice the signature is divisible by 8. (1 declaration; Serre 1973)
- *theorem, close match* — Structure theorem for indefinite odd unimodular lattices: such a lattice is isometric to an orthogonal sum of p copies of &lt;1> and q copies of &lt;-1>, where (p, q) is its signature. (1 declaration; Serre 1973)
- *theorem, close match* — Classification of indefinite odd unimodular inner product spaces over the integers as orthogonal sums of rank-one spaces &lt;1> and &lt;-1>. (1 declaration; Milnor & Husemoller 1973)

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [van der Blij 1959](https://doi.org/10.1016/s1385-7258(59)50032-3), *An invariant of quadratic forms mod 8*


