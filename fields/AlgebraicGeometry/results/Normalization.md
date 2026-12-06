# Normalization

Area `PaperLib.AlgebraicGeometry.Normalization` of DeepMind's PaperLib: 6 modules, 310 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Absolute` | 49 | Absolute Normalization of Integral Schemes and its Universal Property |
| `Conductor` | 64 | Conductor Ideal Sheaves, Closed Conductor Squares, and Split Nodal Normalization |
| `GaussianOrder` | 46 | Affine Normalization and Gaussian Orders `ℤ[n i]` |
| `Nagata` | 36 | Nagata schemes, open normal loci, and finiteness of normalization |
| `NormalLocus` | 69 | The normal locus of commutative rings and schemes |
| `Relative` | 46 | Square Functoriality, Idempotence, and Integral Towers for Relative Normalization |

### Absolute Normalization of Integral Schemes and its Universal Property

`PaperLib.AlgebraicGeometry.Normalization.Absolute` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/Absolute.lean) · 49 public theorems · 10 definitions · 969 lines

Let $X$ be an integral scheme with generic point $\eta_X \in X$, function field $k(X) = \mathcal{O}_{X, \eta_X}$, and canonical generic-point morphism $\gamma_X = \mathrm{fromSpecStalk}(\eta_X) : \mathrm{Spec}\,k(X) \to X$. This module constructs the absolute normalization $X^{\nu}$ of $X$ as the relative normalization of $X$ along $\gamma_X$, establishes its structural, generic-fiber, affine-section, and open-subscheme properties without any Noetherian, quasi-compactness, separatedness, or finiteness assumptions, proves the universal property and functoriality of normalization for arbitrary normal integral schemes and dominant morphisms, and exhibits domain-authentic nontrivial positive and negative witnesses.

**Main declarations**

- `AlgebraicGeometry.Scheme.isAffineHom_fromSpecStalk_genericPoint`, `AlgebraicGeometry.Scheme.normalization`, `AlgebraicGeometry.Scheme.fromNormalization`, `AlgebraicGeometry.Scheme.toNormalization`, `AlgebraicGeometry.Scheme.toNormalization_fromNormalization`
- `AlgebraicGeometry.Scheme.isNormalScheme_normalization`, `AlgebraicGeometry.Scheme.isIntegral_normalization`, `AlgebraicGeometry.Scheme.normalizationSectionAlgEquiv`, `AlgebraicGeometry.Scheme.normalizationSectionRingEquiv`
- `AlgebraicGeometry.Scheme.toNormalization_genericPoint`, `AlgebraicGeometry.Scheme.fromNormalization_genericPoint`, `AlgebraicGeometry.Scheme.fromNormalization_eq_genericPoint_iff`, `AlgebraicGeometry.Scheme.preimage_fromNormalization_singleton_genericPoint`, `AlgebraicGeometry.Scheme.isDominant_comp_fromNormalization_iff`
- `AlgebraicGeometry.Scheme.isIso_morphismRestrict_fromNormalization_iff_subset_normalLocus`, `AlgebraicGeometry.Scheme.isIso_morphismRestrict_fromNormalization_iff_isNormalScheme`, `AlgebraicGeometry.Scheme.isIso_fromNormalization_iff_isNormalScheme`, `AlgebraicGeometry.Scheme.isIso_fromNormalization`, `AlgebraicGeometry.Scheme.opensNormalizationIso`
- `AlgebraicGeometry.Scheme.Hom.liftNormalization`, `AlgebraicGeometry.Scheme.Hom.eq_liftNormalization`, `AlgebraicGeometry.Scheme.Hom.cancel_fromNormalization`, `AlgebraicGeometry.Scheme.Hom.existsUnique_liftNormalization`, `AlgebraicGeometry.Scheme.dominantToNormalizationEquiv`, `AlgebraicGeometry.Scheme.Hom.normalizationDomMap`

**Literature-linked results**

- *theorem, exact match* — Proves that `X.fromNormalization : X^ν → X` is an isomorphism iff `X` is normal (and over `U ⊆ X` iff `U ⊆ X.normalLocus`), establishes unique factorization of dominant morphisms from normal integral schemes, and verifies non-normality of the cuspidal cubic `Spec ℚ[t², t³]`. (6 declarations; Hartshorne 1977; Liu 2002; Görtz & Wedhorn 2010)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*


### Conductor Ideal Sheaves, Closed Conductor Squares, and Split Nodal Normalization

`PaperLib.AlgebraicGeometry.Normalization.Conductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/Conductor.lean) · 64 public theorems · 13 definitions · 1,000 lines

For a finite morphism of schemes `f : X ⟶ Y` with conductor ideal sheaf `f.conductor`, this module develops the open conductor locus `f.conductorOpen`, the Cartesian closed-subscheme conductor square, the identification of the conductor open locus of normalization with `AlgebraicGeometry.Scheme.normalLocus`, and the normalization of the affine split nodal curve:

1. **Conductor open locus (`ConductorOpen`)**: `f.conductorOpen` is the open complement of `f.conductor.support`. When `f` is scheme-theoretically dominant, `f ∣_ f.conductorOpen` is an isomorphism, `f ∣_ W` is an isomorphism iff `W ≤ f.conductorOpen`, `f` is an isomorphism iff `f.conductor = ⊤` (or `f.conductorOpen = ⊤`), and normal `X` implies `(f.conductorOpen : Set Y) ⊆ Y.normalLocus`.
2. **Closed conductor square (`ConductorSquare`)**: `f.conductorSubscheme` (`V(𝒞_f) ↪ Y`) and `f.extendedConductorSubscheme` (`V(f^* 𝒞_f) ↪ X`) form a pullback square along `f` with finite induced morphism `f.conductorSubschemeMap`.
3. **Normalization conductor locus (`IntegralScheme`, `AffineNormalization`)**: On any integral scheme `X` (without Noetherian assumptions) with finite normalization `ν_X`, `ν_X.conductorOpen` equals `X.normalLocus` and `ν_X.conductor.support` equals `X.normalLocusᶜ`. Likewise, for any reduced Noetherian N-1 commutative ring `R`, `(affineNormalizationHom R).conductorOpen` equals `(Spec (.of R)).normalLocus`.
4. **Split nodal curve (`NodeAlgebra`)**: Over any commutative ring `R`, `branchSpecHom R` is finite, scheme-theoretically dominant, and surjective with conductor `jacobianIdeal 0`, and over nontrivial `R` has disconnected source, proper conductor (`≠ ⊤`), and is not an isomorphism. Over an integrally closed domain `R`, `nodeIntegralClosureEquiv R` and `branchSpecIso R` identify `branchSpecHom R` with `affineNormalizationHom (NodeAlgebra R 0)` and prove normal source and `IsN1`. Over a field `k`, `(branchSpecHom k).conductorOpen` and `(Spec (.of (NodeAlgebra k 0))).normalLocus` both equal `{nodePoint k}ᶜ`. Domain-authentic nontrivial witnesses separate `f.conductor = ⊤` on `Spec ℤ` from `f.conductor ≠ ⊤` on `Spec (NodeAlgebra ℚ 0)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.conductorOpen`, `isIso_morphismRestrict_conductorOpen`, `isIso_morphismRestrict_iff_le_conductorOpen`, `isIso_iff_conductor_eq_top`, `conductorOpen_eq_top_iff_isIso`, `coe_conductorOpen_subset_normalLocus`.
- `AlgebraicGeometry.Scheme.Hom.conductorSubscheme`, `extendedConductor`, `extendedConductorSubscheme`, `conductorSubschemeMap`, `isPullback_conductorSubscheme`, `isFinite_conductorSubschemeMap`.
- `AlgebraicGeometry.coe_conductorOpen_fromNormalization`, `support_conductor_fromNormalization`, `isOpen_normalLocus_of_isFinite_fromNormalization`, `conductor_fromNormalization_eq_top_iff`, `affineNormalizationHom`, `conductor_SpecMap`, `coe_conductorOpen_affineNormalizationHom`, `support_conductor_affineNormalizationHom`.
- `NodeAlgebra.branchSpecHom`, `conductor_branchSpecHom`, `conductor_branchSpecHom_ne_top`, `conductorOpen_branchSpecHom_ne_top`, `not_connectedSpace_spec_prod_polynomial`, `isNormalScheme_spec_prod_polynomial`, `nodeIntegralClosureEquiv`, `branchSpecIso`, `isN1_nodeAlgebra`, `nodePoint`, `coe_conductorOpen_branchSpecHom_eq_normalLocus`, `normalLocus_spec_nodeAlgebra_eq_compl_singleton`.
- `AlgebraicGeometry.conductorOpen_affineNormalizationHom_int`, `conductor_affineNormalizationHom_int`, `exists_nontrivial_conductor_eq_top`, `exists_nontrivial_conductor_ne_top`.

**Literature-linked results**

- *theorem, close match* — Proves that a finite scheme-theoretically dominant morphism restricts to an isomorphism over `U` iff `U ≤ f.conductorOpen`, establishes the Cartesian conductor square and `X.fromNormalization.conductorOpen = X.normalLocus`, and computes the Jacobian conductor and normal locus of the nodal cubic. (7 declarations; Eisenbud 1995; Liu 2002; Matsumura 1987)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Affine Normalization and Gaussian Orders `ℤ[n i]`

`PaperLib.AlgebraicGeometry.Normalization.GaussianOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/GaussianOrder.lean) · 46 public theorems · 21 definitions · 1,305 lines

This module establishes the canonical identification of the absolute normalization of an integral affine scheme with the spectrum of its integral closure, and develops the arithmetic and scheme-theoretic normalization theory of the Gaussian orders `ℤ[n i] = {a + n b i | a, b ∈ ℤ} ⊆ ℤ[i]`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Normalization.specNormalizationIso`, `specNormalizationIso_inv_specMap`, `specNormalizationIso_hom_fromNormalization`, `specNormalizationIso_hom_eq_liftNormalization`, `isIso_liftNormalization_of_isIntegralClosure`: canonical isomorphism `Spec B ≅ (Spec A).normalization` whenever `B` is the integral closure of an integral domain `A` in a fraction field `K` of `A`.
- `PaperLib.AlgebraicGeometry.Normalization.GaussianOrder.order`, `gen`, `normalizationMap`, `normalizationHom`, `basicOpen`: the subring `ℤ[n i] ⊆ ℤ[i]`, its generator `n i`, the induced morphism `Spec ℤ[i] ⟶ Spec ℤ[n i]`, and the distinguished open `D(n)`.
- `PaperLib.AlgebraicGeometry.Normalization.GaussianOrder.mem_order_iff`, `conductor_set_eq`, `conductor_order_eq`, `conductorIdeal_order_eq`, `ringNormalLocus_order_eq`, `normalLocus_spec_order_eq`, `conductorOpen_normalizationHom_eq`, `isIso_morphismRestrict_normalizationHom_basicOpen`, `normalizationIso`, `unique_fiber_outside`, `not_isNormalScheme_spec_order`: integral closure, conductor ideals, normal locus `D(n)`, unique unramified fibers outside `V(n)`, and non-normality for `n > 1`.
- `PaperLib.AlgebraicGeometry.Normalization.GaussianOrder.prime3`, `prime5`, `fifteen_mem_iff_prime3_or_prime5`, `fiber_prime5_iff`, `fiber_prime5_encard`, `fiber_prime3_iff`, `existsUnique_fiber_prime3`, `fiber_prime3_encard`, `normalization_spec_order15`: explicit singular-fiber analysis for `n = 15`, contrasting the inert singleton fiber `(3)` over `p₃ = (3, 15i)` with the split two-point fiber `(2 ± i)` over `p₅ = (5, 15i)`.

**Literature-linked results**

- *theorem, close match* — Proves the canonical isomorphism `Spec B ≅ (Spec A).normalization` for the integral closure `B` of a domain `A`, shows `ℤ[i]` is the integral closure of `ℤ[n i]` with conductor `n ℤ[i]` and normal locus `D(n)` (`n ≠ 0`), establishes non-normality for `n > 1`, and computes the inert singleton fiber over `(3, 15i)` versus the two-point split fiber `(2 ± i)` over `(5, 15i)` for `n = 15`. (10 declarations; Neukirch 1999; Cox 1997; Liu 2002)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 1997](https://doi.org/10.1002/9781118032756), *Primes of the Form x² + ny²: Fermat, Class Field Theory, and Complex Multiplication*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Nagata schemes, open normal loci, and finiteness of normalization

`PaperLib.AlgebraicGeometry.Normalization.Nagata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/Nagata.lean) · 36 public theorems · 1 definitions · 587 lines

This module globalizes Nagata's theory of pseudo-geometric rings (`TauCeti.Ring.IsNagata`) to schemes (`AlgebraicGeometry.IsNagataScheme`), establishes openness and density of the normal locus on arbitrary reduced Nagata schemes (without irreducibility hypotheses), and proves finiteness of both relative normalization along quasi-compact quasi-separated morphisms locally of finite type and absolute normalization of integral Nagata schemes.

**Main declarations**

- `TauCeti.Ring.IsNagata.isN1_of_isReduced`, `TauCeti.Ring.IsNagata.finite_integralClosure_fractionRing_of_isReduced`, `TauCeti.Ring.IsNagata.normalLocus_eq_compl_zeroLocus_conductorIdeal`, `TauCeti.Ring.IsNagata.isOpen_normalLocus_of_isReduced`, and `RingEquiv.isNagata_iff`: ring-level N-1 property, conductor complement formula, and openness of the normal locus for reduced Nagata rings.
- `AlgebraicGeometry.IsNagataScheme`, `AlgebraicGeometry.isNagataScheme_def`, `AlgebraicGeometry.isNagataScheme_iff_forall_affineOpens`, `AlgebraicGeometry.IsNagataScheme.isNagata_of_isAffineOpen`, `AlgebraicGeometry.IsNagataScheme.isNagata_top`, and `AlgebraicGeometry.IsNagataScheme.toIsLocallyNoetherian`: definition of Nagata schemes, section accessors, and local Noetherianity.
- `AlgebraicGeometry.isNagataScheme_of_affine_cover`, `AlgebraicGeometry.isNagataScheme_iff_of_iSup_eq_top`, `AlgebraicGeometry.isNagataScheme_Spec_commRingCat_iff`, `AlgebraicGeometry.isNagataScheme_Spec_iff`, `AlgebraicGeometry.isNagataScheme_Spec`, `AlgebraicGeometry.isNagataScheme_iff_of_isAffine`, `AlgebraicGeometry.IsNagataScheme.of_isOpenImmersion`, `AlgebraicGeometry.IsNagataScheme.opens`, `AlgebraicGeometry.IsNagataScheme.of_isIso`, `AlgebraicGeometry.Scheme.Iso.isNagataScheme_iff`, `AlgebraicGeometry.isNagataScheme_iff_forall_exists_affineOpens`, and `AlgebraicGeometry.isNagataScheme_iff_openCover`, and `AlgebraicGeometry.isNagataScheme_iff_exists_openCover`: affine characterization and Zariski locality.
- `AlgebraicGeometry.IsNagataScheme.of_isFinite`, `AlgebraicGeometry.IsNagataScheme.of_isClosedImmersion`, `AlgebraicGeometry.IsNagataScheme.of_locallyOfFiniteType_spec`, and `AlgebraicGeometry.IsNagataScheme.of_locallyOfFiniteType_field`: permanence under finite morphisms and morphisms locally of finite type over Noetherian universally Japanese bases.
- `AlgebraicGeometry.IsNagataScheme.isOpen_normalLocus`, `AlgebraicGeometry.IsNagataScheme.dense_and_isOpen_normalLocus`, and `AlgebraicGeometry.IsNagataScheme.isNormalScheme_normalLocus_opens`: openness and density of the normal locus on arbitrary reduced Nagata schemes.
- `AlgebraicGeometry.Scheme.Hom.isFinite_fromNormalization_of_locallyOfFiniteType` and `AlgebraicGeometry.Scheme.Hom.isNagataScheme_normalization_of_locallyOfFiniteType`: finiteness and Nagata permanence of relative normalization.
- `AlgebraicGeometry.IsNagataScheme.isJapanese_of_isAffineOpen`, `AlgebraicGeometry.IsNagataScheme.isFinite_fromNormalization_spec_extension`, `AlgebraicGeometry.IsNagataScheme.isNagataScheme_normalization_spec_extension`, `AlgebraicGeometry.IsNagataScheme.isFinite_fromNormalization`, `AlgebraicGeometry.IsNagataScheme.isModification_fromNormalization`, `AlgebraicGeometry.IsNagataScheme.isNagataScheme_normalization`, and `AlgebraicGeometry.IsNagataScheme.isRegular_normalization_of_topologicalKrullDim_le_one`: finite modification and curve-resolution properties of normalization on integral Nagata schemes.
- `AlgebraicGeometry.isNagata_nodeAlgebra_rat`, `AlgebraicGeometry.isNagataScheme_spec_nodeAlgebra_rat`, `AlgebraicGeometry.not_isNagata_mvPolynomial_nat_rat`, `AlgebraicGeometry.exists_nontrivial_isReduced_isNagataScheme_not_isNormalScheme`, `AlgebraicGeometry.not_isNagataScheme_spec_mvPolynomial_nat_rat`, `AlgebraicGeometry.exists_nontrivial_isNagataScheme`, and `AlgebraicGeometry.exists_nontrivial_not_isNagataScheme`: domain-authentic nontrivial positive and negative witnesses (using `AlgebraicGeometry.nontrivial_spec_mvPolynomial_nat_rat` from `PaperLib.AlgebraicGeometry.GoodQueryLocally.CanonicalProperties`).

**Literature-linked results**

- *theorem, exact match* — Proves that reduced Nagata rings are N-1 with Zariski-open normal locus, establishes affine-local/finite-type permanence of `IsNagataScheme`, proves openness and density of `X.normalLocus` on reduced Nagata schemes and finiteness of `X.fromNormalization`, and deduces regularity of `X^ν` in dimension `≤ 1`. (8 declarations; Matsumura 1987; Grothendieck & Dieudonné 1964; Liu 2002; Görtz & Wedhorn 2010)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Matsumura 1980, *Commutative Algebra*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*


### The normal locus of commutative rings and schemes

`PaperLib.AlgebraicGeometry.Normalization.NormalLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/NormalLocus.lean) · 69 public theorems · 2 definitions · 970 lines

This module develops the ring-level normal locus `Ring.normalLocus` and the scheme-level normal locus `AlgebraicGeometry.Scheme.normalLocus`, together with their functoriality, generization stability, conductor-complement description, openness criteria, and étale descent.

**Main declarations**

- `Ring.normalLocus`, `Ring.normalLocus_def`, `Ring.mem_normalLocus_iff`, `Ring.mem_normalLocus_iff_of_isLocalization`, and `Ring.mem_normalLocus_iff_of_isDomain`: definition and stalk/localization characterizations of the ring normal locus.
- `Ring.normalLocus_ringEquiv`, `Ring.regularLocus_subset_normalLocus`, `Ring.comap_preimage_normalLocus_of_isLocalization`, and `Ring.basicOpen_subset_normalLocus_iff`: isomorphism invariance, regular-locus inclusion, localization pullback, and principal-open normality criterion.
- `Ring.mem_normalLocus_of_le`, `Ring.stableUnderGeneralization_normalLocus`, `Ring.stableUnderSpecialization_compl_normalLocus`, `Ring.normalLocus_eq_univ_iff`, `Ring.normalLocus_eq_univ_iff_forall_isMaximal`, and `Ring.isReduced_of_normalLocus_eq_univ`: unconditional generization stability, global normality, maximal-ideal criterion, and reducedness.
- `Ring.normalLocus_eq_compl_zeroLocus_conductorIdeal_of_isDomain`, `Ring.normalLocus_eq_compl_zeroLocus_conductorIdeal`, `Ring.isOpen_normalLocus_of_isDomain_of_isN1`, and `Ring.isOpen_normalLocus_of_isReduced_of_isN1`: exact conductor-complement formulas and Zariski openness of the normal locus.
- `AlgebraicGeometry.Scheme.normalLocus`, `AlgebraicGeometry.Scheme.normalLocus_def`, `AlgebraicGeometry.Scheme.mem_normalLocus_iff`, `AlgebraicGeometry.Scheme.regularLocus_subset_normalLocus`, and `AlgebraicGeometry.Scheme.normalLocus_eq_regularLocus_of_topologicalKrullDim_le_one`: scheme-level normal locus and comparison with the regular locus.
- `AlgebraicGeometry.Scheme.normalLocus_Spec`, `AlgebraicGeometry.Scheme.preimage_fromSpec_normalLocus`, `AlgebraicGeometry.Scheme.mem_normalLocus_iff_primeIdealOf_mem`, `AlgebraicGeometry.Scheme.normalLocus_eq_univ_iff`, `AlgebraicGeometry.Scheme.isNormalScheme_opens_iff_subset_normalLocus`, and `AlgebraicGeometry.Scheme.isNormalScheme_of_isOpen_normalLocus`: compatibility with `Spec`, affine opens, and open subschemes.
- `AlgebraicGeometry.Scheme.mem_normalLocus_of_specializes`, `AlgebraicGeometry.Scheme.stableUnderGeneralization_normalLocus`, `AlgebraicGeometry.Scheme.stableUnderSpecialization_compl_normalLocus`, `AlgebraicGeometry.Scheme.normalLocus_eq_univ_iff_closedPoints_subset_of_jacobsonSpace`, `AlgebraicGeometry.Scheme.normalLocus_eq_univ_iff_closedPoints_subset_of_compactSpace`, `AlgebraicGeometry.Scheme.isNormalScheme_iff_closedPoints_of_jacobsonSpace`, and `AlgebraicGeometry.Scheme.isNormalScheme_iff_closedPoints_of_compactSpace`: generization stability and closed-point criteria on schemes.
- `AlgebraicGeometry.Scheme.Hom.preimage_normalLocus_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.Hom.image_normalLocus_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.normalLocus_opens`, `AlgebraicGeometry.Scheme.Iso.image_normalLocus`, `AlgebraicGeometry.Scheme.isOpen_normalLocus_iff_openCover`, `AlgebraicGeometry.Scheme.isOpen_normalLocus_iff_forall_affineOpens`, `AlgebraicGeometry.Scheme.Hom.preimage_normalLocus_of_etale`, `AlgebraicGeometry.Scheme.Hom.image_normalLocus_of_etale_of_surjective`, `AlgebraicGeometry.Scheme.Hom.isNormalScheme_iff_of_etale_of_surjective`, and `AlgebraicGeometry.Scheme.Hom.isOpen_normalLocus_iff_of_etale_of_surjective`: open immersions, covers, flat descent, and étale invariance/descent.
- `AlgebraicGeometry.Scheme.genericPoint_mem_normalLocus`, `AlgebraicGeometry.Scheme.dense_normalLocus_of_isReduced`, `AlgebraicGeometry.Scheme.nonempty_normalLocus_spec_int`, `AlgebraicGeometry.Scheme.nontrivial_spec_nodeAlgebra_rat`, `AlgebraicGeometry.Scheme.nonempty_normalLocus_spec_nodeAlgebra_rat`, and `AlgebraicGeometry.Scheme.normalLocus_spec_nodeAlgebra_rat_ne_univ`: generic points, topological density, and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Auslander–Buchsbaum–Serre inclusion `regularLocus ⊆ normalLocus` (with equality in dimension `≤ 1`), generization stability, density on reduced rings/schemes, equality with `(V(conductorIdeal))ᶜ` and openness on reduced N-1 rings, and `f⁻¹(Y.normalLocus) = X.normalLocus` for étale `f`. (9 declarations; Grothendieck & Dieudonné 1964; Matsumura 1987; Liu 2002; Görtz & Wedhorn 2010)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*


### Square Functoriality, Idempotence, and Integral Towers for Relative Normalization

`PaperLib.AlgebraicGeometry.Normalization.Relative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Normalization/Relative.lean) · 46 public theorems · 9 definitions · 945 lines

Let $f : X \to Y$ be a quasi-compact and quasi-separated morphism of schemes, with relative normalization factorization $X \xrightarrow{\iota_f} Y^{\nu, f} \xrightarrow{\pi_f} Y$. This module develops the two-sided square functoriality, smooth base-change Cartesianness, idempotence, integral-tower invariance, affine coordinate-ring description, and dominant surjectivity of relative normalization:

1. **Square functoriality (`SquareFunctoriality`)**: Given quasi-compact quasi-separated morphisms $f_1 : X_1 \to Y_1$ and $f_2 : X_2 \to Y_2$ and a commutative square $f_1 \gg b = a \gg f_2$, we construct the unique induced morphism `AlgebraicGeometry.Scheme.Hom.normalizationMapSq` between relative normalizations commuting with both `toNormalization` and `fromNormalization`, establish identity, composition, and agreement with `AlgebraicGeometry.Scheme.Hom.normalizationMap` when $b = \mathrm{id}$, prove that smooth Cartesian squares induce Cartesian squares on normalizations (`AlgebraicGeometry.Scheme.Hom.isPullback_normalizationMapSq_of_smooth`), and package arrow isomorphisms via `AlgebraicGeometry.Scheme.Hom.normalizationCongrIso`.
2. **Idempotence and integral towers (`TowerAndIdempotence`)**: We prove that the relative normalization of $Y^{\nu, f}$ along $\iota_f = f.\mathrm{toNormalization}$ has an isomorphism as its structural projection (`AlgebraicGeometry.Scheme.Hom.isIso_fromNormalization_toNormalization`, `AlgebraicGeometry.Scheme.Hom.toNormalizationNormalizationIso`), and that post-composing $f$ with an integral morphism $g : Y \to Z$ leaves the relative normalization canonically unchanged (`AlgebraicGeometry.Scheme.Hom.normalizationCompIsoOfIsIntegralHom`).
3. **Affine description and dominant surjectivity (`AffineAndDominant`)**: We package the integral closure subring of a ring homomorphism $\varphi : A \to B$ (`RingHom.integralClosureRing`, `RingHom.integralClosureValRingHom`, `RingHom.integralClosureAlgebraMap`), establish canonical isomorphisms `AlgebraicGeometry.Scheme.Hom.normalizationToSpecIso` and `AlgebraicGeometry.Scheme.Hom.normalizationSpecIso` over affine targets, prove that dominant morphisms induce surjective (and dominant) normalization projections, and exhibit domain-authentic nontrivial positive and negative witnesses on $\mathrm{Spec}(\mathbb{Z})$ and $\mathrm{Spec}(\mathbb{Q}[t])$.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.normalizationMapSq`, `AlgebraicGeometry.Scheme.Hom.isPullback_normalizationMapSq_of_smooth`, `AlgebraicGeometry.Scheme.Hom.normalizationCongrIso`
- `AlgebraicGeometry.Scheme.Hom.isIso_fromNormalization_toNormalization`, `AlgebraicGeometry.Scheme.Hom.toNormalizationNormalizationIso`, `AlgebraicGeometry.Scheme.Hom.normalizationCompIsoOfIsIntegralHom`
- `RingHom.integralClosureRing`, `RingHom.integralClosureValRingHom`, `RingHom.integralClosureAlgebraMap`
- `AlgebraicGeometry.Scheme.Hom.normalizationToSpecIso`, `AlgebraicGeometry.Scheme.Hom.normalizationSpecIso`
- `AlgebraicGeometry.Scheme.Hom.isDominant_fromNormalization`, `AlgebraicGeometry.Scheme.Hom.surjective_fromNormalization`

**Literature-linked results**

- *theorem, close match* — Proves functoriality of `normalizationMapSq`, smooth base change for relative normalization, idempotence `(Y^{ν,f})^{ν, ι_f} ≅ Y^{ν,f}`, collapse of integral towers `(Z^{ν, g∘f}) ≅ Z^{ν, f}` when `g` is integral, and `Spec` compatibility with `RingHom.integralClosureRing`. (6 declarations; Grothendieck & Dieudonné 1964; Liu 2002; Görtz & Wedhorn 2010)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1964](http://www.numdam.org/item/PMIHES_1964__20__5_0/), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie)*


