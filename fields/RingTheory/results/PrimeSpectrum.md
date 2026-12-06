# Prime Spectrum

Area `PaperLib.RingTheory.PrimeSpectrum` of DeepMind's PaperLib: 10 modules, 521 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConstructibleGITLocusInterop/ConstructibleStabilitySpectrum` | 24 | Constructible Weight Stability, Orbit-Closure Specialization, and Prime-Spectrum Bridges |
| `ConstructibleGoingUpDown/PatchCohenSeidenberg` | 64 | Constructible (Patch) Topology, Spectral Axioms, and Cohen–Seidenberg Theorems |
| `DenseUtumiCompleteQuotInterop/DenseQuotientBridge` | 39 | Dense Ideals, Gabriel Filters, Utumi Complete Quotients, and Total Fraction Rings |
| `GeomPointSpecFactorInterop/GeometricPointSpectrum` | 52 | Geometric Points, Contraction Surjectivity, and Affine Prime Spectrum Factorizations |
| `GeometricPoint` | 50 | Geometric Points, Intrinsic Nullstellensatz, Zariski Density, and Range Dichotomy |
| `HochsterPatchIdempotent/HochsterPatchClopen` | 48 | Hochster Spectral Spaces, Patch Profiniteness, Cornish Duality, and Pierce Clopens |
| `RealSpectrum/Basic` | 113 | The Real Spectrum of a Commutative Ring: Prime Cones, Harrison Topology, and Functoriality |
| `RealSpectrum/Compact` | 5 | Compactness, Hausdorffness, and Extremal Disconnectedness of Spectra |
| `RealSpectrum/SeparatingIdeal` | 76 | Constructible Compactness, Tilde Extension, and Madden Separating Ideals |
| `SquareZero` | 50 | Radicals, Prime Ideals, and Zariski Spectra of Trivial Square-Zero Extensions |

### Constructible Weight Stability, Orbit-Closure Specialization, and Prime-Spectrum Bridges

`PaperLib.RingTheory.PrimeSpectrum.ConstructibleGITLocusInterop.ConstructibleStabilitySpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/ConstructibleGITLocusInterop/ConstructibleStabilitySpectrum.lean) · 24 public theorems · 6 definitions · 1,059 lines

This module bridges Geometric Invariant Theory (GIT) stability predicates (`IsGroupWeightStable`, `IsTorusWeightStable`), Chevalley constructibility (`Topology.IsConstructibleImageMap`, `Topology.IsTopConstructible`), and Zariski prime-spectrum orbit closures (`PrimeSpectrum`, `TauCeti.AffineInvariantQuotient`):

1. **Group-weight vs. torus-weight stability and orbit invariance**: Implication `IsGroupWeightStable → IsTorusWeightStable`, orbit invariance `isGroupWeightStable_smul_iff`, `G`-invariance and `orbitSaturation` idempotence of stable loci, finite-group closedness and subspace openness `torusWeightStable_orbitSaturation_closed`, and the non-finite Chevalley counterpart `isTopConstructible_orbitSaturation_torusUnstable`.
2. **Constructibility permanence under pullback, finite unions, and Chevalley maps**: Identity and composition for `Topology.IsConstructibleImageMap`, finite union preservation, arbitrary `PrimeSpectrum.comap` topological-constructibility pullback permanence (`isTopConstructible_preimage_comap_primeSpectrum`, complementing retrocompact pullback permanence), and Noetherian finite-presentation image permanence `isTopConstructible_image_biUnion_comap_of_finitePresentation`.
3. **Zariski orbit closures on affine prime spectra and constructible compatibility**: `PrimeSpectrum.comap` realization of scalar action and `TauCeti.AffineInvariantQuotient.specAction` (reusing `TauCeti.RingTheory.Spectrum.Prime.Action` for `ContinuousConstSMul G (PrimeSpectrum R)`), specialization characterization of finite-group orbit closures `closure_primeSpectrum_orbit_of_finite`, invariant zero-locus containment, specialization monotonicity along `FixedPoints.subring R G →+* R` and `TauCeti.AffineInvariantQuotient.projection`, and equivariant/spectral orbit-closure compatibility.
4. **Sign-involution example on `PrimeSpectrum ℚ[X]`**: Explicit construction of the finite-presentation invariant inclusion `ℚ[Y] →+* ℚ[X]` (`Y ↦ X ^ 2`) under `Multiplicative (ZMod 2)` (`X ↦ -X`), verification of the 2-point orbit `{⟨X - 1⟩, ⟨X + 1⟩}` and fixed ideal `⟨X⟩`, Zariski orbit closures, an orbit-invariant `IsGroupWeightStable` configuration, and a strict separation between `IsTorusWeightStable` and `IsGroupWeightStable`.

**Main results**

- `PaperLib.RingTheory.PrimeSpectrum.groupWeightStable_implies_torusWeightStable`, `PaperLib.RingTheory.PrimeSpectrum.isGroupWeightStable_smul_iff`, `PaperLib.RingTheory.PrimeSpectrum.isGroupWeightStable_iff_of_mem_orbit`, `PaperLib.RingTheory.PrimeSpectrum.isInvariantSet_groupStableLocus`, `PaperLib.RingTheory.PrimeSpectrum.isInvariantSet_groupStableLocus_inter`, `PaperLib.RingTheory.PrimeSpectrum.orbitSaturation_groupStableLocus_eq`, `PaperLib.RingTheory.PrimeSpectrum.orbit_subset_torusStableLocus_of_isGroupWeightStable`, `PaperLib.RingTheory.PrimeSpectrum.isClosed_orbitSaturation_of_finite`, `PaperLib.RingTheory.PrimeSpectrum.isClosed_orbitSaturation_torusUnstable_of_finite`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_orbitSaturation_torusUnstable`, `PaperLib.RingTheory.PrimeSpectrum.isOpen_subtype_preimage_sdiff_of_isClosed`, `PaperLib.RingTheory.PrimeSpectrum.torusWeightStable_orbitSaturation_closed`: orbit invariance, conjugacy complementation, closedness, and Chevalley constructibility of weight-stable loci.
- `PaperLib.RingTheory.PrimeSpectrum.isConstructibleImageMap_id`, `PaperLib.RingTheory.PrimeSpectrum.isConstructibleImageMap_comp`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_image_biUnion_of_isConstructibleImageMap`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_image_iUnion_of_isConstructibleImageMap`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_preimage_comap_primeSpectrum`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_image_biUnion_comap_of_finitePresentation`: permanence of constructibility under composition, finite unions, spectral pullbacks, and Noetherian finite-presentation Chevalley maps.
- `PaperLib.RingTheory.PrimeSpectrum.primeSpectrum_smul_eq_comap_inv`, `PaperLib.RingTheory.PrimeSpectrum.specAction_apply_eq_comap_inv`, `PaperLib.RingTheory.PrimeSpectrum.closure_primeSpectrum_orbit_of_finite`, `PaperLib.RingTheory.PrimeSpectrum.closure_primeSpectrum_orbit_subset_zeroLocus`, `PaperLib.RingTheory.PrimeSpectrum.comap_fixedPoints_le_of_mem_closure_orbit`, `PaperLib.RingTheory.PrimeSpectrum.primeSpectrum_comap_invariant_of_closure_orbit`, `PaperLib.RingTheory.PrimeSpectrum.image_orbit_eq_of_equivariant`, `PaperLib.RingTheory.PrimeSpectrum.image_closure_orbit_subset_of_continuous_equivariant`, `PaperLib.RingTheory.PrimeSpectrum.image_orbitSaturation_eq_of_equivariant`, `PaperLib.RingTheory.PrimeSpectrum.isTopConstructible_image_orbitSaturation`, `PaperLib.RingTheory.PrimeSpectrum.constructibleImageMap_orbitClosure_compat`, `PaperLib.RingTheory.PrimeSpectrum.constructibleImageMap_primeSpectrum_orbitClosure_compat`, `PaperLib.RingTheory.PrimeSpectrum.primeSpectrum_comap_orbitClosure_eq_of_isClosedMap`: Zariski orbit closures on `PrimeSpectrum`, invariant quotient specialization, and constructible compatibility.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Constructible (Patch) Topology, Spectral Axioms, and Cohen–Seidenberg Theorems

`PaperLib.RingTheory.PrimeSpectrum.ConstructibleGoingUpDown.PatchCohenSeidenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/ConstructibleGoingUpDown/PatchCohenSeidenberg.lean) · 64 public theorems · 9 definitions · 1,151 lines

This module develops three linked pillars of commutative algebra and affine spectral topology on prime spectra `PrimeSpectrum R`, proved unconditionally under standard Lean axioms:

1. **Constructible (patch) topology on `PrimeSpectrum R`**: we define the explicit subbasis `PaperLib.RingTheory.PrimeSpectrum.patchSubbasis` generated by principal opens `D(f) = PrimeSpectrum.basicOpen f` and their complements `V(f) = PrimeSpectrum.zeroLocus {f}`, together with the generated topology `PaperLib.RingTheory.PrimeSpectrum.patchTopology`. We prove the exact coincidence `patchTopology R = constructibleTopology (PrimeSpectrum R)`, deduce that `(PrimeSpectrum R, patchTopology R)` and `WithConstructibleTopology (PrimeSpectrum R)` are Stone spaces (compact, Hausdorff, totally separated, and totally disconnected), establish continuity and closedness of `PrimeSpectrum.comap φ` in the patch topology, characterize when the patch topology coincides with the Zariski topology over a commutative ring `R` by `Ring.KrullDimLE 0 R`, and exhibit `patchTopology_int_ne_zariski` over `ℤ`.
2. **Hochster spectral-space axioms for Zariski `PrimeSpectrum R`**: we summarize the spectral axioms (`T0Space`, `CompactSpace`, `QuasiSober`, `QuasiSeparatedSpace`, `PrespectralSpace`, `SpectralSpace`), the specialization preorder `x ⤳ y ↔ x.asIdeal ≤ y.asIdeal`, the order isomorphisms `PaperLib.RingTheory.PrimeSpectrum.zariskiIrredClosedsOrderIso` and `PaperLib.RingTheory.PrimeSpectrum.zariskiClopensIdempotentsOrderIso`, and the basis of quasi-compact principal opens `D(f)`.
3. **Complete Cohen–Seidenberg suite and Krull dimension preservation**: for an integral algebra `Algebra.IsIntegral R S`, we establish Lying-Over, surjectivity of `PrimeSpectrum.comap` under `FaithfulSMul R S`, Incomparability, single-step and `LTSeries` Going-Up, maximality preservation, closedness of `comap`, and Krull dimension preservation `ringKrullDim S = ringKrullDim R`; under `[IsDomain R] [IsDomain S] [FaithfulSMul R S] [IsIntegrallyClosed R]`, we establish Going-Down, prime height preservation `Q.height = (Q.under R).height`, and the counterexample `PaperLib.RingTheory.PrimeSpectrum.exists_isIntegral_not_hasGoingDown` showing that `[IsIntegrallyClosed R]` cannot be omitted.

**Main definitions**

- `PaperLib.RingTheory.PrimeSpectrum.patchSubbasis`: subbasis `{D(f) | f ∈ R} ∪ {V(f) | f ∈ R}`.
- `PaperLib.RingTheory.PrimeSpectrum.patchTopology`: topology on `PrimeSpectrum R` generated by `patchSubbasis R`.
- `PaperLib.RingTheory.PrimeSpectrum.zariskiIrredClosedsOrderIso`: order isomorphism `PrimeSpectrum R ≃o (TopologicalSpace.IrreducibleCloseds (PrimeSpectrum R))ᵒᵈ`.
- `PaperLib.RingTheory.PrimeSpectrum.zariskiClopensIdempotentsOrderIso`: order isomorphism `{e : R // IsIdempotentElem e} ≃o TopologicalSpace.Clopens (PrimeSpectrum R)`.

**Main results**

- `PaperLib.RingTheory.PrimeSpectrum.patchTopology_eq_constructibleTopology`, `PaperLib.RingTheory.PrimeSpectrum.patchConstructibleTopology_compactHausdorff`: equality with the constructible topology and Stone-space properties.
- `PaperLib.RingTheory.PrimeSpectrum.continuous_comap_patchTopology`, `PaperLib.RingTheory.PrimeSpectrum.isClosedMap_comap_patchTopology`, `PaperLib.RingTheory.PrimeSpectrum.patchTopology_comap_ringEquiv`: patch functoriality.
- `PaperLib.RingTheory.PrimeSpectrum.t1Space_zariski_iff_krullDimLE_zero`, `PaperLib.RingTheory.PrimeSpectrum.patchTopology_eq_zariski_iff_krullDimLE_zero`, `PaperLib.RingTheory.PrimeSpectrum.t2Space_zariski_iff_krullDimLE_zero`, `PaperLib.RingTheory.PrimeSpectrum.patchTopology_int_ne_zariski`: zero-dimensional characterization of patch–Zariski coincidence and separation over `ℤ`.
- `PaperLib.RingTheory.PrimeSpectrum.zariskiPrimeSpectrum_isSpectralSpace`, `PaperLib.RingTheory.PrimeSpectrum.zariskiPrimeSpectrum_specialization_iff_le`, `PaperLib.RingTheory.PrimeSpectrum.zariskiPrimeSpectrum_isClopen_iff_exists_idempotent`, `PaperLib.RingTheory.PrimeSpectrum.zariskiPrimeSpectrum_compactOpen_basis_inter`, `PaperLib.RingTheory.PrimeSpectrum.zariskiPrimeSpectrum_comap_isSpectralMap`: spectral axioms.
- `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_lyingOver`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_comap_surjective`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_incomparable`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_goingUp`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_goingUp_ltSeries`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_isMaximal_iff_under`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_isClosedMap_comap`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_lyingOver_goingUp_incomparable`: upward Cohen–Seidenberg suite.
- `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_goingDown_ltSeries`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_goingDown_of_integrallyClosed`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_krullDim_le`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_krullDim_eq`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_height_eq_of_goingDown`, `PaperLib.RingTheory.PrimeSpectrum.cohenSeidenberg_height_eq_of_integrallyClosed`, `PaperLib.RingTheory.PrimeSpectrum.exists_isIntegral_not_hasGoingDown`: Going-Down, Krull dimension, prime height preservation, and pinched-plane counterexample.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Dense Ideals, Gabriel Filters, Utumi Complete Quotients, and Total Fraction Rings

`PaperLib.RingTheory.PrimeSpectrum.DenseUtumiCompleteQuotInterop.DenseQuotientBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/DenseUtumiCompleteQuotInterop/DenseQuotientBridge.lean) · 39 public theorems · 5 definitions · 683 lines

This module bridges dense ideals (`Ideal.IsDenseIdeal`), Mathlib's ideal-filter and Gabriel-filter framework (`IdealFilter`, `IdealFilter.IsUniform`, `IdealFilter.IsGabriel`), prime spectra (`PrimeSpectrum`), classical total rings of fractions (`FractionRing` / `IsFractionRing`), and Utumi--Lambek complete rings of quotients (`CommRing.CompleteQuotient`) for commutative rings:

1. **Dense ideals and Gabriel-filter closure**:
- Regular principal ideals (`regularPrincipal_isDenseIdeal_simp`), annihilator characterization (`isDenseIdeal_iff_annihilator_bot`), colon stability (`isDenseIdeal_colon`), and axiom T4 Gabriel saturation (`isDenseIdeal_of_forall_colon_isDenseIdeal`).
- The canonical filter of dense ideals `denseIdealFilter`, proof that it is a Gabriel filter (`isDenseIdeal_gabrielFilter_closure`), idempotence under Gabriel composition (`denseIdealFilter_gabrielComposition_self`), and Lambek's maximality theorem showing `denseIdealFilter R` is the largest ideal filter for which `R` is torsion-free (`idealFilter_le_denseIdealFilter_iff_torsionFree`).
2. **Utumi complete quotient and total ring of fractions bridge**:
- Canonical injective algebra embedding `totalFractionRingToCompleteQuotient R K` from any total ring of fractions `K` (`[IsFractionRing R K]`) into `CommRing.CompleteQuotient R` (`totalFractionRing_embedsIn_completeQuotient`), generalizing `CommRing.fractionRingToCompleteQuotient`.
- Over any integral domain `R`, the canonical `R`-algebra isomorphism `domainCompleteQuotientEquivFractionRing : CommRing.CompleteQuotient R ≃ₐ[R] FractionRing R` and `domainCompleteQuotientEquivIsFractionRing`, witnessing that `CompleteQuotient R` is a field (`domain_completeQuotient_isField`).
3. **Zariski density in `PrimeSpectrum R` and reduced Noetherian collapse**:
- Over a reduced commutative ring `R`, an ideal `I` is dense if and only if `(PrimeSpectrum.zeroLocus (I : Set R))ᶜ` is dense in `PrimeSpectrum R` (`isDenseIdeal_iff_dense_compl_zeroLocus`), equivalently `interior (zeroLocus I) = ∅` (`isDenseIdeal_iff_interior_zeroLocus_eq_empty`).
- Over a reduced Noetherian ring `R`, an ideal `I` is dense iff it is contained in no minimal prime (`isDenseIdeal_iff_forall_minimalPrimes_not_le`), every dense ideal contains a non-zero-divisor (`exists_mem_nonZeroDivisors_of_isDenseIdeal`), and `FractionRing R ≃ₐ[R] CommRing.CompleteQuotient R` (`reducedNoetherianFractionRingEquivCompleteQuotient`), making `CompleteQuotient R` Artinian (`reducedNoetherian_completeQuotient_isArtinianRing`).
- Density of `PrimeSpectrum.comap` for `R ↪ CompleteQuotient R` and `R ↪ FractionRing R`, plus non-domain reduced witness `ℤ × ℤ` and a sharp non-reduced witness separating `Dense (zeroLocus I)ᶜ` from `Ideal.IsDenseIdeal I`.

**Main declarations**

- `RingTheory.UtumiStorrerBaerInterop.regularPrincipal_isDenseIdeal_simp`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_iff_annihilator_bot`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_colon`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_of_forall_colon_isDenseIdeal`
- `RingTheory.UtumiStorrerBaerInterop.denseIdealFilter`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_gabrielFilter_closure`
- `RingTheory.UtumiStorrerBaerInterop.idealFilter_le_denseIdealFilter_iff_torsionFree`
- `RingTheory.UtumiStorrerBaerInterop.totalFractionRingToCompleteQuotient`
- `RingTheory.UtumiStorrerBaerInterop.totalFractionRing_embedsIn_completeQuotient`
- `RingTheory.UtumiStorrerBaerInterop.domainCompleteQuotientEquivFractionRing`
- `RingTheory.UtumiStorrerBaerInterop.domainCompleteQuotientEquivIsFractionRing`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_iff_dense_compl_zeroLocus`
- `RingTheory.UtumiStorrerBaerInterop.isDenseIdeal_iff_forall_minimalPrimes_not_le`
- `RingTheory.UtumiStorrerBaerInterop.reducedNoetherianFractionRingEquivCompleteQuotient`
- `RingTheory.UtumiStorrerBaerInterop.nonReduced_denseCompl_not_isDenseIdeal_witness`

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Geometric Points, Contraction Surjectivity, and Affine Prime Spectrum Factorizations

`PaperLib.RingTheory.PrimeSpectrum.GeomPointSpecFactorInterop.GeometricPointSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/GeomPointSpecFactorInterop/GeometricPointSpectrum.lean) · 52 public theorems · 14 definitions · 797 lines

This module bridges the category `TauCeti.AlgebraicGeometry.Scheme.GeometricPoint` of étale geometric points with contraction morphisms `AlgebraicGeometry.Scheme.Hom.IsContraction` and the prime-spectrum description of geometric points on affine schemes `Spec R`.

**Main definitions**

- `PaperLib.RingTheory.PrimeSpectrum.geometricPointPushforward`, `PaperLib.RingTheory.PrimeSpectrum.geometricPointPushforwardCompForget`, `PaperLib.RingTheory.PrimeSpectrum.geometricPointPushforwardId`, `PaperLib.RingTheory.PrimeSpectrum.geometricPointPushforwardComp`: covariant pushforward functor on geometric points along a scheme morphism, with forgetful compatibility and unit/composition natural isomorphisms.
- `PaperLib.RingTheory.PrimeSpectrum.geometricPointOfAlgClosure`: geometric point of `X` centered at `x : X` via `AlgebraicClosure (X.residueField x)`.
- `PaperLib.RingTheory.PrimeSpectrum.specHomEquivSigmaResidueFieldHom`: equivalence between morphisms `Spec (.of Ω) ⟶ Spec (.of R)` and pairs `(p, ι)` with `p : PrimeSpectrum R` and `ι : p.asIdeal.ResidueField →+* Ω` (complementing `AlgebraicGeometry.Spec.homEquivRingHom`).
- `PaperLib.RingTheory.PrimeSpectrum.affineSpecGeometricPointHomEquiv` and `PaperLib.RingTheory.PrimeSpectrum.affineSpecGeometricPointIsoEquiv`: canonical equivalences for morphisms and isomorphisms of geometric points over `Spec (.of R)`.
- `PaperLib.RingTheory.PrimeSpectrum.geometricPointOfResidueEmbedding`, `PaperLib.RingTheory.PrimeSpectrum.geometricPointOfPrimeAlgClosure`, and `PaperLib.RingTheory.PrimeSpectrum.fieldSpecCanonicalGeometricPoint`: affine geometric points constructed from residue-field embeddings, prime ideals, and separably closed fields.

**Main results**

- `PaperLib.RingTheory.PrimeSpectrum.geometricPoint_surj_apply`, `PaperLib.RingTheory.PrimeSpectrum.geometricPoint_comp_surj_iff`, `PaperLib.RingTheory.PrimeSpectrum.geometricPoint_comp_contraction_surj`, `PaperLib.RingTheory.PrimeSpectrum.exists_geometricPoint_morphism_over_contraction`, `PaperLib.RingTheory.PrimeSpectrum.nonempty_iso_toPointFunctor_pushforward_contraction`: surjectivity on underlying points and geometric-point lifting along contractions.
- `PaperLib.RingTheory.PrimeSpectrum.geometricPoint_homMk_isoMk_naturality`: naturality of `GeometricPoint.homMk` and `GeometricPoint.isoMk` under pushforward functors and the étale point functor `GeometricPoint.toPointFunctor`.
- `PaperLib.RingTheory.PrimeSpectrum.specMap_default_asIdeal`, `PaperLib.RingTheory.PrimeSpectrum.ker_specPreimage_hom`, `PaperLib.RingTheory.PrimeSpectrum.affineSpec_geometricPoint_primeIdeal_lift`: prime-ideal kernel formulas and lifting of arbitrary prime ideals of `R` to geometric points of `Spec R`.
- `PaperLib.RingTheory.PrimeSpectrum.subsingleton_end_fieldSpecCanonicalGeometricPoint` and `PaperLib.RingTheory.PrimeSpectrum.not_geometricPoint_comp_surj_chart`: triviality of endomorphisms of `fieldSpecCanonicalGeometricPoint` and non-surjectivity of the standard affine chart `𝔸¹_k ↪ ℙ¹_k` on geometric points over any field `k`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Geometric Points, Intrinsic Nullstellensatz, Zariski Density, and Range Dichotomy

`PaperLib.RingTheory.PrimeSpectrum.GeometricPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/GeometricPoint.lean) · 50 public theorems · 3 definitions · 722 lines

For a `k`-algebra `A` and a target `k`-algebra `K`, the type `A →ₐ[k] K` of `K`-valued points supports an intrinsic Galois connection between ideals of `A` and subsets of `A →ₐ[k] K` via `PaperLib.AlgHom.zeroLocus` and `PaperLib.AlgHom.vanishingIdeal`. When `K` is an integral domain, taking kernels defines a natural spectral map `PaperLib.AlgHom.toPrimeSpectrum : (A →ₐ[k] K) → PrimeSpectrum A`.

**Main definitions**

- `PaperLib.AlgHom.zeroLocus`: the set of `K`-valued `k`-algebra homomorphisms annihilating an ideal `I`.
- `PaperLib.AlgHom.vanishingIdeal`: the ideal of elements of `A` vanishing on a set of `K`-points.
- `PaperLib.AlgHom.toPrimeSpectrum`: the spectral map sending `f : A →ₐ[k] K` to `ker f` in `PrimeSpectrum A`.

**Main results**

- `PaperLib.AlgHom.gc_zeroLocus_vanishingIdeal`: the antitone Galois connection between `PaperLib.AlgHom.zeroLocus` and `PaperLib.AlgHom.vanishingIdeal`.
- `PaperLib.AlgHom.vanishingIdeal_zeroLocus_eq_radical`: intrinsic strong Nullstellensatz.
- `PaperLib.AlgHom.zeroLocus_eq_empty_iff`: `PaperLib.AlgHom.zeroLocus k K I = ∅ ↔ I = ⊤`.
- `PaperLib.AlgHom.isUnit_iff_forall_apply_ne_zero`: an element of a finite-type `k`-algebra is a unit iff it is nonvanishing at every `K`-point.
- `PaperLib.AlgHom.span_eq_top_iff_forall_exists_apply_ne_zero`: `Ideal.span S = ⊤` iff `S` has no common `K`-point zero.
- `PaperLib.AlgHom.nonempty_iff_nontrivial`, `PaperLib.AlgHom.isEmpty_iff_subsingleton`: `Nonempty (A →ₐ[k] K) ↔ Nontrivial A` and `IsEmpty (A →ₐ[k] K) ↔ Subsingleton A`.
- `PaperLib.AlgHom.denseRange_toPrimeSpectrum`: `K`-valued points are Zariski dense in `PrimeSpectrum A`.
- `PaperLib.AlgHom.ker_le_nilradical_iff_forall_comp_apply_eq_zero`: nil-kernel criterion via `K`-points.
- `PaperLib.AlgHom.injective_iff_forall_ne_zero_exists_comp_apply_ne_zero`: injectivity criterion out of a reduced `k`-algebra via `K`-points.
- `PaperLib.AlgHom.ext_of_forall_comp_eq`: morphisms into a reduced finite-type `k`-algebra are determined by composition with `K`-points.
- `PaperLib.AlgHom.injective_comp_not_surjective_localizationAway_X`: localization sharpness witness showing injective precomposition on `K`-points does not imply surjectivity of a finite-type algebra map.
- `PaperLib.Polynomial.injective_aeval_of_not_isIntegral`: `aeval a` is injective over a field when `a` is not integral.
- `PaperLib.AlgHom.exists_ne_zero_setOf_aeval_ne_zero_subset_range_of_not_isIntegral`: non-integral elements attain all values in a nonempty principal open subset of `K`.
- `PaperLib.AlgHom.finite_range_eval_iff_isIntegral`: the `K`-point evaluation range of `a : A` is finite iff `a` is integral over `k`.
- `PaperLib.AlgHom.finite_or_compl_finite_range_eval`: the `K`-point evaluation range of `a : A` is either finite or cofinite in `K`.
- `PaperLib.AlgHom.forall_apply_eq_algebraMap_iff`: scalar constancy criterion on reduced finite-type `k`-algebras.
- `PaperLib.AlgHom.finite_range_eval_adjoinRoot_X_sq_add_one_not_mem_range_algebraMap`: sharpness witness on `AdjoinRoot (X ^ 2 + 1 : Polynomial ℚ)` showing finite `ℚ`-bar evaluation range does not imply scalar constancy when the base field is not algebraically closed.

**Literature-linked results**

- *theorem, exact match* — Proves the Galois connection between zero loci and vanishing ideals, the intrinsic Nullstellensatz identifying I(V(J)) with the radical, Zariski density of geometric points, and the finite-or-cofinite evaluation range dichotomy. (7 declarations; Eisenbud 1995)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Hochster Spectral Spaces, Patch Profiniteness, Cornish Duality, and Pierce Clopens

`PaperLib.RingTheory.PrimeSpectrum.HochsterPatchIdempotent.HochsterPatchClopen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/HochsterPatchIdempotent/HochsterPatchClopen.lean) · 48 public theorems · 18 definitions · 1,249 lines

This module develops Stone–Pierce–Hochster–Cornish duality linking ring idempotents and clopen decompositions of prime spectra, profiniteness of the constructible patch topology, Cornish's categorical equivalence between spectral spaces and compact Priestley spaces, and the Hochster-dual bridge to `TauCeti.inverseTopology`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.PrimeSpectrum.ringEquivPiQuotientOfClopenPartition`: Pierce product ring isomorphism $R \simeq+* \prod_i R / (1 - e_i)$ associated with a finite clopen partition of `PrimeSpectrum R`.
- `PaperLib.TopologicalSpace.priestleySpectralTopology`, `PaperLib.TopologicalSpace.PriestleySpectral`: the open-upper spectral topology on a preordered topological space `P` and its wrapped type synonym, with witness topology `PaperLib.TopologicalSpace.PriestleySpectral.witnessTopology`.
- `PaperLib.TopologicalSpace.SpectralSpaceCat`, `PaperLib.TopologicalSpace.spectralToPriestleyFunctor`, `PaperLib.TopologicalSpace.priestleyToSpectralFunctor`, `PaperLib.TopologicalSpace.spectralPriestleyEquivalence`: concrete category of spectral spaces and Cornish's categorical equivalence `SpectralSpaceCat.{u} ≌ Order.PriestleySpaceCat.{u}`.
- `PaperLib.TopologicalSpace.inverseTopologyHomeomorphPriestleySpectralOrderDual`, `PaperLib.TopologicalSpace.inverseTopologySpectralIso`: canonical homeomorphism and categorical isomorphism bridging `TauCeti.inverseTopology X` to `PriestleySpectral (PriestleyDual X)ᵒᵈ`.

**Main results**

- `PaperLib.PrimeSpectrum.localization_away_comap_range_eq_zeroLocus_of_idempotent`, `PaperLib.PrimeSpectrum.preconnectedSpace_iff_trivial_idempotents`, `PaperLib.PrimeSpectrum.connectedSpace_iff_trivial_idempotents`: localization image of an idempotent and idempotent characterizations of (pre)connectedness of `PrimeSpectrum R`.
- `PaperLib.PrimeSpectrum.completeOrthogonalIdempotents_of_clopenPartition`, `PaperLib.PrimeSpectrum.ringEquivPiQuotientOfClopenPartition_apply`, `PaperLib.PrimeSpectrum.ringEquivPiQuotientOfClopenPartition_symm_mk`: complete orthogonal idempotents and Pierce product evaluation formulas from a finite clopen partition.
- `PaperLib.TopologicalSpace.constructiblePatchTopology_profinite`: profiniteness of `WithConstructibleTopology X` for any spectral space `X`.
- `PaperLib.TopologicalSpace.PriestleySpectral.specializes_iff_ge`, `PaperLib.TopologicalSpace.PriestleySpectral.instSpectralSpace`, `PaperLib.TopologicalSpace.PriestleySpectral.isCompact_and_isOpen_iff_clopenUpperSet`, `PaperLib.TopologicalSpace.PriestleySpectral.priestleySpectralTopology_priestleyDual_eq`, `PaperLib.TopologicalSpace.PriestleySpectral.constructibleTopology_priestleySpectral_eq`: spectrality of `PriestleySpectral P` and Cornish's two-sided object recovery identities.
- `PaperLib.TopologicalSpace.isSpectralMap_iff_priestleyDual_continuous_monotone`: Cornish's morphism bijection for spectral maps.
- `PaperLib.TopologicalSpace.priestleySpectralTopology_orderDual_priestleyDual_eq`, `PaperLib.TopologicalSpace.spectralSpace_withTopology_inverseTopology`, `PaperLib.TopologicalSpace.inverseTopology_spectral_duality_summary`: Hochster's order-reversing involution bridge on `TauCeti.inverseTopology`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to lattices and order*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### The Real Spectrum of a Commutative Ring: Prime Cones, Harrison Topology, and Functoriality

`PaperLib.RingTheory.PrimeSpectrum.RealSpectrum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/RealSpectrum/Basic.lean) · 113 public theorems · 14 definitions · 931 lines

This module introduces the real spectrum `PaperLib.RealSpectrum R` ($\mathrm{Sper}(R)$) of a commutative ring $R$ as the bundled type of prime cones (ring orderings $\alpha \subseteq R$ satisfying `Subsemiring.IsOrdering`), equips `PaperLib.RealSpectrum R` with its prime-cone inclusion partial order, support map `PaperLib.RealSpectrum.support : RealSpectrum R → PrimeSpectrum R`, characterizations of semireal and formally real rings, strict positivity / nonnegativity / real zero loci, Harrison (spectral) topology, specialization order equivalence, contravariant functoriality `PaperLib.RealSpectrum.comap` along ring homomorphisms, ordered-domain canonical points `PaperLib.RealSpectrum.ofLinearOrder`, and prime-ring witnesses on $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{Z}/2\mathbb{Z}$.

**Main definitions**

- `PaperLib.RealSpectrum`, `PaperLib.RealSpectrum.supportIdeal`, `PaperLib.RealSpectrum.support`: bundled prime-cone carrier with `SetLike`, `SubsemiringClass`, inclusion `PartialOrder`, `equivSubtype`, prime and real support ideal, and support map to `PrimeSpectrum R`.
- `PaperLib.RealSpectrum.posLocus`, `PaperLib.RealSpectrum.basicOpen`, `PaperLib.RealSpectrum.nonnegLocus`, `PaperLib.RealSpectrum.zeroLocus`, `PaperLib.RealSpectrum.instTopologicalSpace`, `PaperLib.RealSpectrum.comap`, `PaperLib.RealSpectrum.comapEquiv`, `PaperLib.RealSpectrum.homeomorphOfRingEquiv`, `PaperLib.RealSpectrum.ofLinearOrder`, `PaperLib.RealSpectrum.ofRingHom`: loci, Harrison topology, contravariant functoriality, and canonical points from ordered rings.

**Main results**

- `PaperLib.RealSpectrum.nonempty_iff_isSemireal`, `PaperLib.RealSpectrum.instIsEmptyOfSubsingleton`, `PaperLib.RealSpectrum.isFormallyReal_iff_isReal_bot`, `PaperLib.RealSpectrum.iInf_supportIdeal_eq_realRadical_bot`, `PaperLib.RealSpectrum.isFormallyReal_iff_iInf_supportIdeal_eq_bot`, `PaperLib.RealSpectrum.tfae_isFormallyReal`: nonemptiness criterion via `IsSemireal R` and three-way characterization of `IsFormallyReal R`.
- `PaperLib.RealSpectrum.isTopologicalBasis_range_basicOpen`, `PaperLib.RealSpectrum.continuous_support`, `PaperLib.RealSpectrum.specializes_iff_le`, `PaperLib.RealSpectrum.instT0Space`, `PaperLib.RealSpectrum.continuous_comap`: Harrison topological basis, continuity of `support` and `comap`, specialization order $\alpha \leadsto \beta \iff \alpha \le \beta$, and $T_0$ separation.
- `PaperLib.RealSpectrum.instUniqueInt`, `PaperLib.RealSpectrum.instUniqueRat`, `PaperLib.RealSpectrum.instIsEmptyZModTwo`: prime-ring witnesses on $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{Z}/2\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Nonemptiness of Sper(R) iff R is semireal (-1 not a sum of squares), real-radical intersection formula, Harrison topological basis, specialization order, and continuity of support and pullback maps (8 declarations; Bochnak, Coste & Roy 1998)
- *theorem, exact match* — Specialization chains and functorial topology of the real spectrum (2 declarations; Coste & Roy 1982)

**Sources**: [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*; Jacobson 1989, *Basic algebra. II*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Coste & Roy 1982](https://doi.org/10.1090/conm/008/653174), *La topologie du spectre réel*


### Compactness, Hausdorffness, and Extremal Disconnectedness of Spectra

`PaperLib.RingTheory.PrimeSpectrum.RealSpectrum.Compact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/RealSpectrum/Compact.lean) · 5 public theorems · 0 definitions · 363 lines

This module establishes the fundamental topological separation and compactness theorems for the real spectrum `PaperLib.RealSpectrum R` and prime spectrum `PrimeSpectrum B`:

1. **Coste--Roy compactness (`PaperLib.RealSpectrum.instCompactSpace`)**: for every commutative ring $R$, the real spectrum `PaperLib.RealSpectrum R` equipped with the Harrison topology is compact, proved by exhibiting `PaperLib.RealSpectrum R` as the continuous image of a closed (hence Tychonoff-compact) subset of `R → Bool`.
2. **Hausdorffness for von Neumann regular rings (`PaperLib.PrimeSpectrum.t2Space_of_isVonNeumannRegular`, `PaperLib.RealSpectrum.t2Space_of_isVonNeumannRegular`)**: if $B$ is a commutative von Neumann regular ring, then both `PrimeSpectrum B` and `PaperLib.RealSpectrum B` are Hausdorff (`T2Space`).
3. **Extremal disconnectedness for Baer rings (`PaperLib.PrimeSpectrum.extremallyDisconnected_of_isBaer`, `PaperLib.PrimeSpectrum.extremallyDisconnected_of_isBaer_of_isVonNeumannRegular`)**: if $B$ is a commutative Baer ring, then the closure of any open set $U \subseteq \mathrm{Spec}(B)$ is the clopen locus $D(1 - e)$ for an annihilator idempotent $e$, so `PrimeSpectrum B` is extremally disconnected; when $B$ is also von Neumann regular, `PrimeSpectrum B` is compact, Hausdorff, extremally disconnected, and hence projective (`CompactT2.Projective`).

**Main results**

- `PaperLib.RealSpectrum.instCompactSpace`, `PaperLib.RealSpectrum.t2Space_of_isVonNeumannRegular`.
- `PaperLib.PrimeSpectrum.t2Space_of_isVonNeumannRegular`, `PaperLib.PrimeSpectrum.extremallyDisconnected_of_isBaer`, `PaperLib.PrimeSpectrum.extremallyDisconnected_of_isBaer_of_isVonNeumannRegular`, `PaperLib.PrimeSpectrum.projective_of_isBaer_of_isVonNeumannRegular`.

**Literature-linked results**

- *theorem, exact match* — Compactness of Sper(R) via the constructible topology and Hausdorffness of Sper(R) over commutative von Neumann regular rings (3 declarations; Coste & Roy 1982)
- *theorem, close match* — Hausdorff zero-dimensionality, extremal disconnectedness over Baer commutative rings, and Gleason projectivity in CompHaus of Spec(R) (3 declarations; Henriksen & Jerison 1965)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Borceux & Van den Bossche 1983](https://doi.org/10.1007/bfb0073030), *Algebra in a Localic Topos with Applications to Ring Theory*; [Coste & Roy 1982](https://doi.org/10.1090/conm/008/653174), *La topologie du spectre réel*; [Henriksen & Jerison 1965](https://doi.org/10.1090/s0002-9947-1965-0194880-9), *The space of minimal prime ideals of a commutative ring*


### Constructible Compactness, Tilde Extension, and Madden Separating Ideals

`PaperLib.RingTheory.PrimeSpectrum.RealSpectrum.SeparatingIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/RealSpectrum/SeparatingIdeal.lean) · 76 public theorems · 9 definitions · 1,216 lines

This module develops the constructible (patch) topology on `PaperLib.RealSpectrum R`, the Artin–Lang tilde extension operator on semialgebraic sets over real closed fields, and Madden's separating-ideal machinery for pointwise `max`/`min` representations.

**Main definitions**

- `PaperLib.RealSpectrum.charMap`, `PaperLib.RealSpectrum.constructibleTopology`: characteristic Boolean embedding into `R → Bool` and the induced constructible (patch) topology on `PaperLib.RealSpectrum R`.
- `PaperLib.RealSpectrum.evalPoint`, `PaperLib.RealSpectrum.signAt`, `PaperLib.RealSpectrum.tilde`: point evaluation prime cones on `MvPolynomial σ R`, prime-cone sign maps, and the Artin–Lang tilde extension on subsets of `σ → R`.
- `PaperLib.RealSpectrum.separatingGenerators`, `PaperLib.RealSpectrum.separatingIdeal`, `PaperLib.RealSpectrum.setSeparatingGenerators`, `PaperLib.RealSpectrum.setSeparatingIdeal`: Madden's separating ideals $\langle \alpha, \beta \rangle$ and semialgebraic separating ideals $\langle U, V \rangle$.

**Main results**

- `PaperLib.RealSpectrum.isClosedEmbedding_charMap`, `PaperLib.RealSpectrum.isCompact_univ_constructible`, `PaperLib.RealSpectrum.t2Space_constructible`, `PaperLib.RealSpectrum.compactSpace_constructible`, `PaperLib.RealSpectrum.isSetAlgebra_isClopen_constructible`: compactness, Hausdorffness, and constructible-clopen set algebra of `PaperLib.RealSpectrum R`.
- `PaperLib.RealSpectrum.exists_sign_eval_eq_signAt`, `PaperLib.RealSpectrum.mem_tilde_iff_of_presentation`, `PaperLib.RealSpectrum.tilde_compl`, `PaperLib.RealSpectrum.tilde_union`, `PaperLib.RealSpectrum.tilde_inter`, `PaperLib.RealSpectrum.tilde_sdiff`, `PaperLib.RealSpectrum.tilde_eq_empty_iff`, `PaperLib.RealSpectrum.isClopen_constructible_tilde`: Artin–Lang sign realization, Boolean homomorphism laws, monotonicity, and constructible clopenness of `tilde`.
- `PaperLib.RealSpectrum.mem_separatingIdeal_of_sandwich`, `PaperLib.RealSpectrum.mem_separatingIdeal_iff_exists_sub`, `PaperLib.RealSpectrum.sub_mem_separatingIdeal_of_max_min`, `PaperLib.RealSpectrum.exists_max_min_of_sub_mem_separatingIdeal`, `PaperLib.RealSpectrum.exists_max_min_eval_eq_of_sub_mem_separatingIdeal`, `PaperLib.RealSpectrum.setSeparatingIdeal_le_separatingIdeal`: order-convexity, difference of generators, Madden's abstract and semialgebraic `max_i min_j` sandwich criteria, and comparison with semialgebraic separating ideals.

**Literature-linked results**

- *theorem, exact match* — Compactness and Stone-space structure of the constructible topology and Boolean-algebra/clopen properties of the semialgebraic tilde operator over real closed fields (6 declarations; Bochnak, Coste & Roy 1998)
- *theorem, exact match* — Madden's separating-ideal properties and piecewise polynomial compatibility criteria for Pierce–Birkhoff rings (5 declarations; Madden 1989)

**Sources**: [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*; Jacobson 1989, *Basic algebra. II*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Madden 1989](https://doi.org/10.1007/bf01199816), *Pierce-Birkhoff rings*


### Radicals, Prime Ideals, and Zariski Spectra of Trivial Square-Zero Extensions

`PaperLib.RingTheory.PrimeSpectrum.SquareZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrimeSpectrum/SquareZero.lean) · 50 public theorems · 7 definitions · 651 lines

For a ring or commutative ring `R` and a module `M`, this module develops the nilradical, Jacobson radical, prime and maximal ideal structure, and Zariski spectra of the trivial square-zero extension `TrivSqZeroExt R M` (`R ⊕ M`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) on `TauCeti.RingTheory.TrivSqZeroExt` and `Mathlib.Algebra.TrivSqZeroExt.Ideal`.

**Main definitions**

- `PaperLib.TrivSqZeroExt.instIsReduced`, `PaperLib.TrivSqZeroExt.instIsJacobsonRing`: reducedness and Jacobson-ring instances for `TrivSqZeroExt R M`.
- `PaperLib.TrivSqZeroExt.primeSpectrumOrderIso`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph`, `PaperLib.TrivSqZeroExt.maximalSpectrumHomeomorph`: specialization-order isomorphism and Zariski homeomorphisms `PrimeSpectrum (TrivSqZeroExt R M) ≃ₜ PrimeSpectrum R` and `MaximalSpectrum (TrivSqZeroExt R M) ≃ₜ MaximalSpectrum R`.
- `PaperLib.TrivSqZeroExt.intPrimeTwo`, `PaperLib.TrivSqZeroExt.intPrimeThree`, `PaperLib.TrivSqZeroExt.intMaximalTwo`, `PaperLib.TrivSqZeroExt.intMaximalThree`: explicit prime and maximal points `(2)` and `(3)` of `ℤ`.

**Main results**

- `PaperLib.TrivSqZeroExt.isReduced_iff`, `PaperLib.TrivSqZeroExt.not_isReduced_of_nontrivial`: reducedness criterion for `TrivSqZeroExt R M`.
- `PaperLib.TrivSqZeroExt.mem_nilradical_iff`, `PaperLib.TrivSqZeroExt.nilradical_eq_comap_fstHom`, `PaperLib.TrivSqZeroExt.kerIdeal_le_nilradical`, `PaperLib.TrivSqZeroExt.nilradical_eq_kerIdeal_iff`, `PaperLib.TrivSqZeroExt.nilradical_eq_kerIdeal_of_isReduced`: nilradical of `TrivSqZeroExt R M` and characterization of equality with `kerIdeal R M`.
- `PaperLib.TrivSqZeroExt.inr_mem_primeIdeal`, `PaperLib.TrivSqZeroExt.kerIdeal_le_primeIdeal`, `PaperLib.TrivSqZeroExt.mem_primeIdeal_iff_inl_fst_mem`, `PaperLib.TrivSqZeroExt.isPrime_comap_fstHom_iff`, `PaperLib.TrivSqZeroExt.isPrime_iff_kerIdeal_le_and_isPrime_comap_inlHom`, `PaperLib.TrivSqZeroExt.isMaximal_comap_fstHom_iff`, `PaperLib.TrivSqZeroExt.isMaximal_iff_kerIdeal_le_and_isMaximal_comap_inlHom`: prime and maximal ideal classifications in `TrivSqZeroExt R M`.
- `PaperLib.TrivSqZeroExt.mem_jacobson_iff`, `PaperLib.TrivSqZeroExt.jacobson_eq_comap_fstHom`, `PaperLib.TrivSqZeroExt.kerIdeal_le_jacobson`, `PaperLib.TrivSqZeroExt.isJacobsonRing_iff`: Jacobson radical and Jacobson ring permanence for `TrivSqZeroExt R M`.
- `PaperLib.TrivSqZeroExt.comap_inlHom_comp_comap_fstHom`, `PaperLib.TrivSqZeroExt.comap_fstHom_comp_comap_inlHom`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_symm_preimage_basicOpen`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_preimage_basicOpen`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_image_zeroLocus_compl`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_image_basicOpen`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_image_basicOpen_inl`, `PaperLib.TrivSqZeroExt.toPrimeSpectrum_maximalSpectrumHomeomorph`: mutual inverse, basic-open, and inclusion compatibility identities for the prime and maximal spectrum homeomorphisms.
- `PaperLib.TrivSqZeroExt.isReduced_int_punit`, `PaperLib.TrivSqZeroExt.not_isReduced_int_int`, `PaperLib.TrivSqZeroExt.isJacobsonRing_int_int`, `PaperLib.TrivSqZeroExt.primeSpectrumHomeomorph_symm_intPrimeTwo_ne_three`, `PaperLib.TrivSqZeroExt.maximalSpectrumHomeomorph_symm_intMaximalTwo_ne_three`, `PaperLib.TrivSqZeroExt.nontrivial_primeSpectrum_int_int`, `PaperLib.TrivSqZeroExt.nontrivial_maximalSpectrum_int_int`: concrete witnesses over `ℤ`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Jacobson 1989, *Basic algebra. II*; [Anderson & Winders 2008](https://doi.org/10.1216/jca-2009-1-1-3), *Idealization of a Module*


