# Derived

Area `PaperLib.AlgebraicGeometry.Derived` of DeepMind's PaperLib: 7 modules, 229 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentedKaehler` | 36 | Comonadic Simplicial Augmentations and Slice Kähler Differential Complexes |
| `DerivedIntersection` | 16 | Koszul Complete Intersections, Principal Cartier Divisors, and Excess `Tor` Separation |
| `ObstructionTheory` | 23 | Algebraic `[-1, 0]`-Obstruction Theories, `Exal` Obstructions, and Double-Point Witnesses |
| `SerreMultiplicity` | 38 | Serre `Tor`-Admissibility, Balanced `Tor` Symmetry, and Short-Exact Biadditivity |
| `SimplicialCotangent` | 26 | The Quillen–Illusie Simplicial Cotangent Complex and Degree-Zero Homology |
| `TorAmplitude` | 49 | Tor-Amplitude, Derived Base Change, and Characterization of Perfect Complexes |
| `VirtualDimension` | 41 | Strict Perfect Amplitude `[a, b]`, Virtual Rank, and Two-Term `[-1, 0]`-Complexes |

### Comonadic Simplicial Augmentations and Slice Kähler Differential Complexes

`PaperLib.AlgebraicGeometry.Derived.AugmentedKaehler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/AugmentedKaehler.lean) · 36 public theorems · 18 definitions · 614 lines

This module develops canonical augmentations of comonadic simplicial resolutions, covariant base-changed Kähler differential functors on slice categories `Over B` of commutative `R`-algebras, their scalar-extension transformations along `g : B ⟶ B'`, and the associated alternating face map and normalized Moore chain complexes:

1. **Canonical augmentation of comonadic simplicial resolutions** (`CategoryTheory.Comonad.resolutionAugmentationNatTrans`, `CategoryTheory.Comonad.simplicialResolutionAugmentation`, `CategoryTheory.Comonad.simplicialResolutionAugmentationNatTrans`): for any category `C` and comonad `G : Comonad C`, the iterated counits `G.resolutionStage n ⟶ 𝟭 C` equalize every resolution face and degeneracy and assemble into a canonical augmentation `G.simplicialResolution.obj X ⟶ (SimplicialObject.const C).obj X` natural in `X : C`.
2. **Base-changed Kähler differentials on slice categories and simplicial modules** (`CommAlgCat.baseChangeKaehlerMap`, `CommAlgCat.overKaehlerFunctor`, `CommAlgCat.overKaehlerGen`, `CommAlgCat.simplicialToOver`, `CommAlgCat.augmentedSimplicialKaehler`, `CommAlgCat.augmentedKaehlerComplex`, `CommAlgCat.normalizedAugmentedKaehlerComplex`, `CommAlgCat.overKaehlerRestrictNatTrans`, `CommAlgCat.overKaehlerExtendScalarsNatTrans`): sending `(A, π : A ⟶ B)` in `Over B` to `B ⊗[A] Ω[A⁄R]` defines a covariant functor `Over B ⥤ ModuleCat B` compatible with scalar extension along `g : B ⟶ B'`, whose postcomposition yields `B ⊗_{A_•} Ω[A_•⁄R]` and its unnormalized and normalized chain complexes.

**Main declarations**

- `CategoryTheory.Comonad.resolutionAugmentationNatTrans`
- `CategoryTheory.Comonad.resolutionFace_comp_resolutionAugmentationNatTrans`
- `CategoryTheory.Comonad.resolutionDegeneracy_comp_resolutionAugmentationNatTrans`
- `CategoryTheory.Comonad.simplicialResolutionAugmentation`
- `CategoryTheory.Comonad.simplicialResolutionAugmentationNatTrans`
- `CommAlgCat.baseChangeKaehlerMap`
- `CommAlgCat.overKaehlerFunctor`
- `CommAlgCat.overKaehlerGen`
- `CommAlgCat.overKaehlerObj_hom_ext`
- `CommAlgCat.simplicialToOver`
- `CommAlgCat.augmentedSimplicialKaehler`
- `CommAlgCat.augmentedKaehlerComplex`
- `CommAlgCat.normalizedAugmentedKaehlerComplex`
- `CommAlgCat.overKaehlerRestrictNatTrans`
- `CommAlgCat.overKaehlerExtendScalarsNatTrans`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*


### Koszul Complete Intersections, Principal Cartier Divisors, and Excess `Tor` Separation

`PaperLib.AlgebraicGeometry.Derived.DerivedIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/DerivedIntersection.lean) · 16 public theorems · 2 definitions · 647 lines

Building on `PaperLib.AlgebraicGeometry.Derived.SerreMultiplicity`, this module proves acyclicity of tensored Koszul complexes along weakly `N`-regular sequences, deduces higher-`Tor` vanishing and classical colength agreement for proper complete intersections, computes `Tor` and Serre's intersection multiplicity for principal effective Cartier divisors (exhibiting improper self-intersection cancellation `χ^R(R ⧸ (f), R ⧸ (f)) = 0` against positive classical colength), and constructs concrete proper vs improper intersection witnesses on `Spec ℤ` and `𝔸²_k`.

**Main declarations**

- `TauCeti.koszulTensorExactAt_of_isWeaklyRegular`, `ModuleCat.koszulProjectiveResolution`, `ModuleCat.isZero_Tor_succ_quotient_span_of_isWeaklyRegular`, `ModuleCat.isSerreTorAdmissible_quotient_span_of_isWeaklyRegular`, `ModuleCat.serreIntersectionMultiplicity_quotient_span_of_isWeaklyRegular`.
- `ModuleCat.torZeroQuotientSpanSingletonEquiv`, `ModuleCat.isSerreTorAdmissible_quotient_span_singleton`, `ModuleCat.serreIntersectionMultiplicity_quotient_span_singleton`, `ModuleCat.serreIntersectionMultiplicity_quotient_span_singleton_self`, `ModuleCat.length_tensor_quotient_span_singleton_self_pos`.
- `ModuleCat.serreIntersectionMultiplicity_int_quotient_distinct_primes`, `ModuleCat.isZero_Tor_succ_mvPolynomial_axes`, `ModuleCat.serreIntersectionMultiplicity_mvPolynomial_axes`, `ModuleCat.serreIntersectionMultiplicity_int_quotient_prime_self`, `ModuleCat.exists_nontrivial_serreTorAdmissible_and_not_admissible`.

**Sources**: [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Roberts 1985](https://doi.org/10.1090/s0273-0979-1985-15394-7), *The vanishing of intersection multiplicities of perfect complexes*; [Avramov, Buchweitz, Iyengar & Miller 2009](https://doi.org/10.1016/j.aim.2009.10.009), *Homology of perfect complexes*


### Algebraic `[-1, 0]`-Obstruction Theories, `Exal` Obstructions, and Double-Point Witnesses

`PaperLib.AlgebraicGeometry.Derived.ObstructionTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/ObstructionTheory.lean) · 23 public theorems · 30 definitions · 791 lines

Building on `PaperLib.AlgebraicGeometry.Derived.VirtualDimension`, this module develops Behrend–Fantechi-style algebraic `[-1, 0]`-obstruction theories over naive cotangent complexes of surjective `R`-algebra presentations `P : Algebra.Extension R B`, finite polynomial presentation models of virtual dimension `r₀ - r₁`, the tangent isomorphism and injective `Exal` obstruction map, formal smoothness under vanishing obstructions, and the obstructed affine double point `k[X] ⧸ (X²)` over any field `k`.

**Main declarations**

- `Algebra.Extension.cotangentTwoTermComplex`, `Algebra.Extension.cotangentH0EquivKaehler`, `Algebra.Extension.derivationEquivCotangentTangentModule`
- `Algebra.Presentation.finiteFreeTwoTermComplex`, `Algebra.Presentation.toCotangentTwoTermHom`, `Algebra.Presentation.virtualDim_finiteFreeTwoTermComplex`
- `Module.TwoTermHom.exalObstructionMap`, `Module.TwoTermHom.IsObstructionTheory.tangentEquiv`, `Module.TwoTermHom.IsObstructionTheory.exalObstructionMap_injective`, `Module.TwoTermHom.IsObstructionTheory.nonempty_splitting_iff_exalObstructionMap_eq_zero`, `Module.TwoTermHom.IsObstructionTheory.formallySmooth_of_forall_subsingleton_obstructionModule`, `Module.TwoTermHom.IsObstructionTheory.formallySmooth_of_subsingleton_negOne`
- `Algebra.DoublePoint`, `Algebra.TriplePoint`, `Algebra.doublePointTwoTermComplex`, `Algebra.doublePointObstructionHom`, `Algebra.doublePointTripleSquareZeroExtension`, `Algebra.finrank_tangentModule_doublePoint`, `Algebra.finrank_obstructionModule_doublePoint`, `Algebra.finrank_exal_doublePoint`, `Algebra.bijective_exalObstructionMap_doublePoint`, `Algebra.exalObstructionMap_doublePointTriple_ne_zero`, `Algebra.isEmpty_splitting_doublePointTriple`, `Algebra.not_formallySmooth_doublePoint`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Li & Tian 1998](https://doi.org/10.1090/s0894-0347-98-00250-1), *Virtual moduli cycles and Gromov-Witten invariants of algebraic varieties*; [Schürg, Toën & Vezzosi 2013](https://doi.org/10.1515/crelle-2013-0037), *Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories for maps and complexes*


### Serre `Tor`-Admissibility, Balanced `Tor` Symmetry, and Short-Exact Biadditivity

`PaperLib.AlgebraicGeometry.Derived.SerreMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/SerreMultiplicity.lean) · 38 public theorems · 14 definitions · 872 lines

For modules `M` and `N` over a commutative ring `R`, `Tor_n^R(M, N)` computes the homology of `M ⊗_R^L N`. When every `Tor_n^R(M, N)` has finite Jordan–Hölder length over `R` and vanishes in large degrees (`ModuleCat.IsSerreTorAdmissible`), Serre's derived intersection multiplicity (`ModuleCat.serreIntersectionMultiplicity`) is `χ^R(M, N) = ∑_{n < B} (-1)^n ℓ_R(Tor_n^R(M, N))`. This module establishes cutoff independence, flat collapse, balanced `Tor` symmetry, Euler–Poincaré realization on bounded projective resolutions, and short-exact two-out-of-three and biadditivity.

**Main declarations**

- `ModuleCat.IsSerreTorBoundedBy`, `ModuleCat.IsSerreTorAdmissible`, `ModuleCat.truncatedSerreMultiplicity`, `ModuleCat.serreIntersectionMultiplicity`, `ModuleCat.exists_nontrivial_serreTorBoundedBy_witnesses`.
- `ModuleCat.torZeroEquiv`, `ModuleCat.torSymmIso`, `ModuleCat.torSymmEquiv`, `ModuleCat.torIsoLeftResolutionHomology`.
- `ModuleCat.serreIntersectionMultiplicity_eq_truncated`, `ModuleCat.serreIntersectionMultiplicity_of_boundedBy_one`, `ModuleCat.serreIntersectionMultiplicity_of_flat_left`, `ModuleCat.serreIntersectionMultiplicity_of_flat_right`.
- `ModuleCat.isSerreTorAdmissible_of_projectiveResolution_right`, `ModuleCat.serreIntersectionMultiplicity_eq_sum_projectiveResolution_right`, `ModuleCat.isSerreTorAdmissible_of_projectiveResolution_left`, `ModuleCat.serreIntersectionMultiplicity_eq_sum_projectiveResolution_left`.
- `ModuleCat.IsSerreTorAdmissible.symm`, `ModuleCat.serreIntersectionMultiplicity_comm`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_left_X₂`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_left_X₁`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_left_X₃`, `CategoryTheory.ShortComplex.ShortExact.serreIntersectionMultiplicity_left`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_right_X₂`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_right_X₁`, `CategoryTheory.ShortComplex.ShortExact.isSerreTorAdmissible_right_X₃`, `CategoryTheory.ShortComplex.ShortExact.serreIntersectionMultiplicity_right`.

**Sources**: [Serre 2000](https://doi.org/10.1007/978-3-662-04203-8), *Local Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Roberts 1985](https://doi.org/10.1090/s0273-0979-1985-15394-7), *The vanishing of intersection multiplicities of perfect complexes*; [Avramov, Buchweitz, Iyengar & Miller 2009](https://doi.org/10.1016/j.aim.2009.10.009), *Homology of perfect complexes*


### The Quillen–Illusie Simplicial Cotangent Complex and Degree-Zero Homology

`PaperLib.AlgebraicGeometry.Derived.SimplicialCotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/SimplicialCotangent.lean) · 26 public theorems · 19 definitions · 810 lines

Building on `PaperLib.AlgebraicGeometry.Derived.AugmentedKaehler`, this module specializes the augmented slice Kähler differential complex to the comonadic polynomial simplicial resolution `P_•(B) = (CommAlgCat.polynomialSimplicialResolution R).obj B`, establishing termwise freeness and projectivity, Dold–Kan homology comparison, functorial base change, degree-zero homology identification with `Ω[B⁄R]`, and characteristic-`2` separation witnesses

**Main declarations**

- `CommAlgCat.polynomialOverResolution`, `CommAlgCat.simplicialCotangentModule`, `CommAlgCat.simplicialCotangentComplex`, `CommAlgCat.normalizedSimplicialCotangentComplex`, `CommAlgCat.quillenCotangentHomology`
- `CommAlgCat.simplicialCotangentTermBasis`, `CommAlgCat.simplicialCotangentTermEquivFinsupp`, `CommAlgCat.quillenCotangentToNormalizedHomologyEquiv`
- `CommAlgCat.simplicialCotangentBaseChange`, `CommAlgCat.simplicialCotangentBaseChange_id`, `CommAlgCat.simplicialCotangentBaseChange_comp`, `CommAlgCat.quillenCotangentHomologyMap`
- `CommAlgCat.simplicialCotangentAugmentationZero`, `CommAlgCat.exact_simplicialCotangent_d_one_zero_augmentationZero`, `CommAlgCat.quillenCotangentHomologyZeroEquiv`, `CommAlgCat.normalizedQuillenCotangentHomologyZeroEquiv`, `CommAlgCat.quillenCotangentHomologyZeroEquiv_naturality`
- `CommAlgCat.quillenCotangentHomologyZeroPolynomialEquiv`, `CommAlgCat.quillenCotangentHomologyZeroZModTwoQuotXSqEquiv`, `CommAlgCat.zmodTwoQuotientXSq_cotangent_witnesses`

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Iyengar 2007](https://doi.org/10.1090/conm/436/08410), *André-Quillen homology of commutative algebras*


### Tor-Amplitude, Derived Base Change, and Characterization of Perfect Complexes

`PaperLib.AlgebraicGeometry.Derived.TorAmplitude` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/TorAmplitude.lean) · 49 public theorems · 10 definitions · 985 lines

This module develops Tor-amplitude of bounded-above flat cochain complexes and objects of `DerivedCategory (ModuleCat.{u} R)` over a commutative ring `R`, proves permanence under interval enlargement, shifts, binary biproducts, distinguished triangles, and ring base change, and proves flatness in degree zero, strict flat truncation, and strict perfect amplitude `[a, b]`.

**Main declarations**

- `CochainComplex.HasFlatTorAmplitude`, `DerivedCategory.HasTorAmplitude`, `DerivedCategory.HasFiniteTorAmplitude`: flat and derived Tor-amplitude in `[a, b]`.
- `DerivedCategory.hasTorAmplitude_iff_isZero_of_lt`, `DerivedCategory.hasTorAmplitude_shift_iff`, `DerivedCategory.HasTorAmplitude.biprod`: empty-interval collapse, shift law, and biproducts.
- `DerivedCategory.HasTorAmplitude.obj₃_of_distTriang`, `DerivedCategory.HasTorAmplitude.obj₂_of_distTriang`, `CochainComplex.HasFlatTorAmplitude.map_extendScalars`: triangle bounds and ring base change.
- `DerivedCategory.hasTorAmplitude_singleFunctor_zero_iff_flat`, `CochainComplex.hasFlatTorAmplitude_iff_exists_zigzag_strict`, `CochainComplex.hasFlatTorAmplitude_iff_exists_strict_iso_Q`: degree-zero flatness and strict flat truncation into `[a, b]`.
- `CochainComplex.isPerfect_and_hasTorAmplitude_of_strict_projective`, `DerivedDeRham.IsPerfect.hasFiniteTorAmplitude`, `DerivedCategory.exists_strict_finite_projective_of_hasTorAmplitude`, `DerivedCategory.zmodFourQuotientTwo_not_hasFiniteTorAmplitude`: perfect amplitude `[a, b]` and the `ZMod 4` separation witness.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Avramov, Buchweitz, Iyengar & Miller 2009](https://doi.org/10.1016/j.aim.2009.10.009), *Homology of perfect complexes*


### Strict Perfect Amplitude `[a, b]`, Virtual Rank, and Two-Term `[-1, 0]`-Complexes

`PaperLib.AlgebraicGeometry.Derived.VirtualDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Derived/VirtualDimension.lean) · 41 public theorems · 26 definitions · 933 lines

Flags: 2 formalization caveats

This module develops strict perfect amplitude `[a, b]` and virtual rank for cochain complexes of modules over a commutative ring `B`, bundled two-term `[-1, 0]`-complexes (`Module.TwoTermComplex`) and their tangent and obstruction modules, and abstract homological criteria for two-term obstruction theories (`Module.TwoTermHom.IsObstructionTheory`).

**Main declarations**

- `CochainComplex.IsStrictlyPerfectOfAmplitude`, `CochainComplex.IsStrictlyPerfectOfAmplitude.isPerfect`, `CochainComplex.virtualRank`, `CochainComplex.virtualRank_eq_virtualRank`, `CochainComplex.virtualRank_extendScalars`, `CochainComplex.virtualRank_eq_sum_finrank_homology`, `CochainComplex.virtualRank_eq_of_quasiIso`, `CochainComplex.virtualRank_eq_of_derivedIso`
- `DerivedCategory.isPerfect_iff_exists_isStrictlyPerfectOfAmplitude`
- `Module.TwoTermComplex`, `Module.TwoTermComplex.IsPerfect`, `Module.TwoTermComplex.IsFiniteFree`, `Module.TwoTermComplex.virtualDim`, `Module.TwoTermComplex.toCochainComplex`, `Module.TwoTermComplex.IsPerfect.isPerfect_Q_toCochainComplex`, `Module.TwoTermComplex.virtualDim_eq_of_derivedIso`, `Module.TwoTermComplex.tangentModule`, `Module.TwoTermComplex.obstructionModule`, `Module.TwoTermComplex.forall_subsingleton_obstructionModule_iff_exists_retraction`
- `Module.TwoTermHom`, `Module.TwoTermHom.h0Map`, `Module.TwoTermHom.hNegOneMap`, `Module.TwoTermHom.IsObstructionTheory`, `Module.TwoTermHom.IsPerfectObstructionTheory`, `Module.TwoTermHom.isObstructionTheory_iff_surjective_of_bijective`, `Module.TwoTermHom.IsObstructionTheory.tangentModuleEquiv`, `Module.TwoTermHom.IsObstructionTheory.obstructionMap_injective`
- `Module.exists_nontrivial_twoTerm_witnesses`

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Li & Tian 1998](https://doi.org/10.1090/s0894-0347-98-00250-1), *Virtual moduli cycles and Gromov-Witten invariants of algebraic varieties*; [Schürg, Toën & Vezzosi 2013](https://doi.org/10.1515/crelle-2013-0037), *Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories for maps and complexes*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


