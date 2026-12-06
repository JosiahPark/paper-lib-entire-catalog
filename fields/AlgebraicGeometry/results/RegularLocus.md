# Regular Locus

Area `PaperLib.AlgebraicGeometry.RegularLocus` of DeepMind's PaperLib: 4 modules, 101 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 28 | The regular locus of commutative rings and schemes |
| `Morphism` | 20 | Functoriality, descent, and ascent of the regular locus along morphisms |
| `Openness` | 38 | Openness of the regular locus and the J-conditions |
| `Smooth` | 15 | Smoothness over fields, generic regularity, and codimension one |

### The regular locus of commutative rings and schemes

`PaperLib.AlgebraicGeometry.RegularLocus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RegularLocus/Basic.lean) · 28 public theorems · 1 definitions · 371 lines

This module extends the ring-level regular locus `TauCeti.Excellence.regularLocus` with localization, principal-open, generization-stability, maximal-ideal, and reducedness properties, and defines the scheme-level regular locus `AlgebraicGeometry.Scheme.regularLocus` as the set of points `x : X` whose stalk `𝒪_{X,x}` is a regular local ring.

**Main declarations**

- `TauCeti.Excellence.comap_preimage_regularLocus_of_isLocalization`: localization identifies the regular locus with the preimage under `PrimeSpectrum.comap`.
- `TauCeti.Excellence.basicOpen_subset_regularLocus_of_isRegularRing` and `TauCeti.Excellence.basicOpen_subset_regularLocus_iff`: inclusion of `D(f)` in `regularLocus R` versus regularity of `Localization.Away f`.
- `TauCeti.Excellence.mem_regularLocus_of_le`, `TauCeti.Excellence.stableUnderGeneralization_regularLocus`, and `TauCeti.Excellence.stableUnderSpecialization_compl_regularLocus`: stability of the ring regular locus under generization.
- `TauCeti.Excellence.regularLocus_eq_univ_iff_forall_isMaximal` and `TauCeti.Excellence.isReduced_of_regularLocus_eq_univ`: maximal-ideal characterization and reducedness without Noetherian hypotheses.
- `AlgebraicGeometry.Scheme.regularLocus`: the set of points `x : X` with `IsRegularLocalRing` stalk `𝒪_{X,x}`.
- `AlgebraicGeometry.Scheme.regularLocus_Spec`, `AlgebraicGeometry.Scheme.preimage_fromSpec_regularLocus`, and `AlgebraicGeometry.Scheme.mem_regularLocus_iff_primeIdealOf_mem`: compatibility with `Spec` and affine opens.
- `AlgebraicGeometry.Scheme.regularLocus_eq_univ_iff`, `AlgebraicGeometry.Scheme.isRegular_opens_iff_subset_regularLocus`, and `AlgebraicGeometry.Scheme.isRegular_of_isOpen_regularLocus`: global and open-subscheme regularity on locally Noetherian schemes.
- `AlgebraicGeometry.Scheme.mem_regularLocus_of_specializes`, `AlgebraicGeometry.Scheme.stableUnderGeneralization_regularLocus`, and `AlgebraicGeometry.Scheme.stableUnderSpecialization_compl_regularLocus`: stability of the scheme regular locus under generization.
- `AlgebraicGeometry.Scheme.regularLocus_eq_univ_iff_closedPoints_subset_of_jacobsonSpace`, `AlgebraicGeometry.Scheme.regularLocus_eq_univ_iff_closedPoints_subset_of_compactSpace`, `AlgebraicGeometry.Scheme.isRegular_iff_closedPoints_of_jacobsonSpace`, and `AlgebraicGeometry.Scheme.isRegular_iff_closedPoints_of_compactSpace`: closed-point criteria for global regularity.
- `AlgebraicGeometry.Scheme.exists_mem_regularLocus_spec_int` and `AlgebraicGeometry.Scheme.exists_notMem_regularLocus_spec_trivSqZeroExt`: domain-authentic non-vacuity and non-tautology witnesses.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Auslander & Buchsbaum 1959](https://doi.org/10.1073/pnas.45.5.733), *Unique factorization in regular local rings*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Functoriality, descent, and ascent of the regular locus along morphisms

`PaperLib.AlgebraicGeometry.RegularLocus.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RegularLocus/Morphism.lean) · 20 public theorems · 0 definitions · 264 lines

This module establishes the behaviour of `AlgebraicGeometry.Scheme.regularLocus` along open immersions, isomorphisms, open covers, flat morphisms, étale morphisms, and smooth morphisms, with no Noetherian hypotheses on the schemes involved.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.preimage_regularLocus_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.Hom.image_regularLocus_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.regularLocus_opens`, `AlgebraicGeometry.Scheme.Hom.preimage_regularLocus_of_isIso`, and `AlgebraicGeometry.Scheme.Iso.image_regularLocus`: behaviour of the regular locus under open immersions, open subschemes, and scheme isomorphisms.
- `AlgebraicGeometry.Scheme.mem_regularLocus_iff_openCover` and `AlgebraicGeometry.Scheme.regularLocus_eq_iUnion_image_openCover`: stalkwise and union characterizations of `X.regularLocus` along an open cover.
- `AlgebraicGeometry.Scheme.isOpen_regularLocus_iff_openCover` and `AlgebraicGeometry.Scheme.isOpen_regularLocus_iff_forall_affineOpens`: Zariski locality of openness of `X.regularLocus` on open covers and affine open subschemes.
- `AlgebraicGeometry.Scheme.Hom.image_regularLocus_subset_of_flat`, `AlgebraicGeometry.Scheme.Hom.regularLocus_subset_preimage_of_flat`, and `AlgebraicGeometry.Scheme.Hom.regularLocus_eq_univ_of_flat_of_surjective`: flat descent of the regular locus without Noetherian assumptions.
- `AlgebraicGeometry.Scheme.Hom.preimage_regularLocus_of_flat_of_formallyUnramified`, `AlgebraicGeometry.Scheme.Hom.preimage_regularLocus_of_etale`, `AlgebraicGeometry.Scheme.Hom.image_regularLocus_of_etale_of_surjective`, and `AlgebraicGeometry.Scheme.Hom.isOpen_regularLocus_iff_of_etale_of_surjective`: invariance of the regular locus and descent of its openness along flat formally unramified and étale morphisms.
- `AlgebraicGeometry.Scheme.Hom.inter_smoothLocus_regularLocus_eq`, `AlgebraicGeometry.Scheme.Hom.preimage_regularLocus_of_smooth`, `AlgebraicGeometry.Scheme.Hom.image_regularLocus_of_smooth_of_surjective`, and `AlgebraicGeometry.Scheme.Hom.isOpen_regularLocus_iff_of_smooth_of_surjective`: agreement on the relative smooth locus and invariance along smooth morphisms.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Openness of the regular locus and the J-conditions

`PaperLib.AlgebraicGeometry.RegularLocus.Openness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RegularLocus/Openness.lean) · 38 public theorems · 10 definitions · 825 lines

Unlike smoothness of a finitely presented morphism, regularity of stalks is not automatically an open condition in the Zariski topology. Following Grothendieck (EGA $\mathrm{IV}_2$, §6.12; Stacks Project, Section 15.48), this module formalizes the openness hierarchy J-0, J-1, and J-2 for arbitrary (not necessarily Noetherian) commutative rings, globalizes the J-2 condition to schemes, and constructs an explicit non-open regular locus counterexample on the subring of eventually rational-constant sequences in the dual numbers $\mathbb{Q}[\varepsilon]/(\varepsilon^2)$.

**Main declarations**

- `TauCeti.Excellence.IsJ0`, `TauCeti.Excellence.IsJ1`, `TauCeti.Excellence.IsJ2`: the conditions J-0 (existence of a nonempty open subset inside `regularLocus R`), J-1 (openness of `regularLocus R`), and J-2 (openness of `regularLocus S` for every finite-type `R`-algebra `S`), together with `@[simp, grind =]` characterizations `TauCeti.Excellence.isJ0_iff`, `TauCeti.Excellence.isJ1_iff`, `TauCeti.Excellence.isJ2_iff`, `TauCeti.Excellence.isJ2_def`, and universe-polymorphic permanence `TauCeti.Excellence.IsJ2.isJ1_of_finiteType` and `TauCeti.Excellence.isJ2_iff_forall_finiteType`.
- `TauCeti.Excellence.IsJ0.of_ringEquiv`, `TauCeti.Excellence.IsJ1.of_ringEquiv`, `TauCeti.Excellence.IsJ2.of_ringEquiv`, `RingEquiv.isJ0_iff`, `RingEquiv.isJ1_iff`, `RingEquiv.isJ2_iff`: invariance of J-0, J-1, and J-2 under ring isomorphisms.
- `TauCeti.Excellence.IsJ1.of_isRegularRing`, `TauCeti.Excellence.IsJ1.of_isArtinianRing`, `TauCeti.Excellence.IsJ0.of_isJ1_of_isReduced`, `TauCeti.Excellence.not_isJ0_trivSqZeroExt`, `TauCeti.Excellence.isJ1_trivSqZeroExt`, `TauCeti.Excellence.isJ2_trivSqZeroExt_of_perfectField`, `TauCeti.Excellence.IsJ1.of_isLocalRing_of_krullDimLE_one`: elementary instances, dual-number separation of J-1/J-2 from J-0, and openness of the regular locus for reduced local rings of Krull dimension at most one.
- `TauCeti.Excellence.IsJ2.toIsJ1`, `TauCeti.Excellence.IsJ2.of_finiteType`, `TauCeti.Excellence.IsJ2.quotient`, `TauCeti.Excellence.IsJ2.mvPolynomial`, `TauCeti.Excellence.IsJ2.polynomial`, `TauCeti.Excellence.IsJ2.of_isLocalization`, `TauCeti.Excellence.IsJ2.localization`, `TauCeti.Excellence.IsJ2.of_perfectField`, `TauCeti.Excellence.IsJ2.of_essFiniteType_of_perfectField`: stability of J-2 under finite-type algebras, quotients, polynomial rings, arbitrary localizations, and algebras essentially of finite type over perfect fields.
- `TauCeti.Excellence.isJ1_iff_of_span_eq_top` and `TauCeti.Excellence.isJ2_iff_of_span_eq_top`: Zariski locality of J-1 and J-2 on principal open covers of `Spec R`.
- `AlgebraicGeometry.IsJ2Scheme`, `AlgebraicGeometry.isJ2Scheme_iff`, `AlgebraicGeometry.IsJ2Scheme.isOpen_regularLocus`, `AlgebraicGeometry.isJ2Scheme_Spec_iff`, `AlgebraicGeometry.IsJ2Scheme.of_isOpenImmersion`, `AlgebraicGeometry.IsJ2Scheme.opens`, `AlgebraicGeometry.isJ2Scheme_iff_openCover`, `AlgebraicGeometry.IsJ2Scheme.of_locallyOfFiniteType`, and `AlgebraicGeometry.Scheme.Hom.isOpen_regularLocus_of_isJ2Scheme`: J-2 schemes, openness of their regular locus, affine/open-cover locality, and permanence under morphisms locally of finite type.
- `TauCeti.Excellence.eventuallyConstDualSubring`, `TauCeti.Excellence.not_isOpen_regularLocus_eventuallyConstDualSubring`, `TauCeti.Excellence.exists_nontrivial_not_isOpen_regularLocus`, `TauCeti.Excellence.exists_nontrivial_not_isJ1`, `TauCeti.Excellence.exists_nontrivial_not_isJ2`, `AlgebraicGeometry.Scheme.exists_nonempty_not_isOpen_regularLocus`, and `AlgebraicGeometry.exists_nonempty_not_isJ2Scheme`: explicit counterexample and non-vacuity / non-tautology witnesses.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Nagata 1959](https://doi.org/10.1007/bf02684705), *On the closedness of singular loci*; [Hochster 1973](https://doi.org/10.1215/s0012-7094-73-04020-9), *Non-openness of loci in Noetherian rings*


### Smoothness over fields, generic regularity, and codimension one

`PaperLib.AlgebraicGeometry.RegularLocus.Smooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RegularLocus/Smooth.lean) · 15 public theorems · 0 definitions · 288 lines

This module compares the relative smooth locus with the regular locus for algebras and morphisms of schemes, establishes generic regularity on arbitrary reduced rings and schemes without Noetherian assumptions, and proves that the singular locus of a locally Noetherian normal scheme has codimension at least two.

**Main declarations**

- `TauCeti.Excellence.smoothLocus_subset_regularLocus` and `AlgebraicGeometry.Scheme.Hom.smoothLocus_subset_regularLocus`: inclusion of the relative smooth locus in the regular locus over a regular base.
- `TauCeti.Excellence.mem_smoothLocus_iff_mem_regularLocus`, `TauCeti.Excellence.smoothLocus_eq_regularLocus_of_perfectField`, and `TauCeti.Excellence.isOpen_regularLocus_of_finiteType_of_perfectField`: comparison of smooth and regular loci for algebras over fields and openness over perfect fields.
- `AlgebraicGeometry.Scheme.Hom.mem_smoothLocus_iff_mem_regularLocus`, `AlgebraicGeometry.Scheme.Hom.smoothLocus_eq_regularLocus_of_perfectField`, and `AlgebraicGeometry.Scheme.Hom.isOpen_regularLocus_of_perfectField`: comparison of smooth and regular loci for schemes over fields and openness over perfect fields.
- `TauCeti.Excellence.isField_localization_of_mem_minimalPrimes`, `TauCeti.Excellence.mem_regularLocus_of_mem_minimalPrimes`, and `TauCeti.Excellence.dense_regularLocus_of_isReduced`: minimal-prime localizations and topological density of the regular locus of a reduced commutative ring.
- `AlgebraicGeometry.Scheme.isRegularLocalRing_stalk_genericPoint`, `AlgebraicGeometry.Scheme.genericPoint_mem_regularLocus`, and `AlgebraicGeometry.Scheme.dense_regularLocus_of_isReduced`: generic regularity of integral and reduced schemes.
- `AlgebraicGeometry.Scheme.mem_regularLocus_of_coheight_le_one` and `AlgebraicGeometry.Scheme.two_le_coheight_of_notMem_regularLocus`: regularity in codimension at most one and codimension bound for the singular locus on locally Noetherian normal schemes.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


