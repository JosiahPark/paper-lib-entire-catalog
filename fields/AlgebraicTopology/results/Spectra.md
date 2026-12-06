# Spectra

Area `PaperLib.AlgebraicTopology.Spectra` of DeepMind's PaperLib: 32 modules, 1,118 public theorems, 523 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BimonoidalKTheory/Defs` | 50 | Tight Symmetric Bimonoidal Categories and Strong Bimonoidal Functors |
| `BimonoidalKTheory/GrothendieckRing` | 39 | Isomorphism-Class Semirings and Grothendieck Rings of Tight Symmetric Bimonoidal Categories |
| `BimonoidalKTheory/SymmetricSpectrum` | 21 | Universe-Polymorphic Symmetric Spectra, Geometric Realization, and $\pi_0^{\mathrm{st}}$ |
| `BimonoidalKTheory/Transport` | 8 | Faithful Induction and Equivalence Transport for Symmetric Bimonoidal Categories |
| `ChainConnectiveCover` | 36 | Connective Cover Bousfield–Friedlander Chain Spectra |
| `ChainFibrantReplacement` | 27 | Functorial Stemwise $\Omega$-Fibrant Replacement of Sequential Chain Spectra |
| `ChainSpectrum` | 80 | Bousfield–Friedlander Sequential Chain Spectra and Eilenberg–Mac Lane Chain Spectra |
| `ConnectiveTruncation` | 68 | Connective Cover Truncations and Postnikov Sequences on Integer Chain Complexes |
| `EilenbergMacLane/LoopSuspension` | 2 | Loop–Suspension Weak Homotopy Equivalence for Reduced Free Simplicial Modules |
| `EilenbergMacLane/OmegaSpectrum` | 5 | Eilenberg–MacLane `Ω`-Spectra and Non-Tautology of Stable Homotopy Equivalences |
| `EilenbergMacLane/SimplicialModule` | 41 | Interval Maximum, Circle Section, and Canonical Simplicial `R`-Modules |
| `FreeMappingSpace` | 17 | Free-Spectrum Mapping Spaces and Stabilization Characterization |
| `FreeSmash/Basic` | 24 | Block Transpositions, Mapping-Space Swaps, and Shifted Internal Hom of Free Symmetric Sequences |
| `FreeSmash/Multiplicativity` | 24 | Adjoint Structure Maps of Shift/Function Spectra and Free Smash Multiplicativity |
| `FreeSmash/Shift` | 35 | Shift Spectra, Mapping-Space Precomposition, and Higher Free Function Spectra |
| `HomotopyCofibrancy` | 54 | Pointed Homotopy Equivalences and Projective Cofibrancy of Symmetric Spectra |
| `LevelFibrancy` | 10 | Level Fibrancy of Symmetric Spectra |
| `MappingFibration` | 46 | Simplicial Mapping-Space Fibrations and SM7 for Symmetric Spectra |
| `OmegaSpectrum` | 21 | `Ω`-Spectra, Stabilization Localness, and Separation Witnesses |
| `Sequential/Basic` | 49 | Sequential Prespectra, Free Prespectra, and Sequential Stabilization |
| `Sequential/Comparison` | 15 | Underlying Sequential Prespectra of Symmetric Spectra and Free Comparison |
| `Sequential/Fibrancy` | 13 | Sequential Level Fibrancy, Sequential `Ω`-Prespectra, and Non-Vacuity Witnesses |
| `SequentialDirectLimit` | 55 | Step-Generated Sequential Direct Limits and Eventual Stabilization |
| `SequentialSpectrum` | 92 | Loop-Space Weak Equivalences, Topological Sequential Spectra, and $\Omega$-Spectra |
| `SimplicialChainComparison` | 38 | Geometric Morphisms and the Reduced-Free / Dold–Kan Singular-Chain Adjunction |
| `Stable/EquivariantSphereSpectrum` | 13 | The Equivariant Orthogonal Sphere Spectrum |
| `Stable/GenuineEquivariantSpectrum` | 14 | Pointed $G$-Spaces, Genuine $G$-Equivariant Orthogonal Spectra, and HHR Slice Bounds |
| `Stable/GenuineOmegaSpectrum` | 35 | Contractibility Criteria, Pullbacks, and Trivial-Action No-Go Theorems for Genuine `G`-`Ω`-Spectra |
| `Stable/OrthogonalGroupAction` | 34 | Orthogonal Group Actions, Block Embeddings, Smash Pairings, and Orthogonal Representations |
| `StableEquivalence` | 43 | Stable Homotopy Equivalences of Symmetric Spectra |
| `StableHomotopyGroup` | 86 | $\mathbb{Z}$-Graded Stable Homotopy Groups, Freudenthal Stabilization, and $H\mathbb{Z}$ |
| `SymmetricLevelFibrant` | 23 | Level-Fibrant Symmetric Spectra and Simplicial $\Omega$-Spectra |

### Tight Symmetric Bimonoidal Categories and Strong Bimonoidal Functors

`PaperLib.AlgebraicTopology.Spectra.BimonoidalKTheory.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/BimonoidalKTheory/Defs.lean) · 50 public theorems · 40 definitions · 1,197 lines

This module formalizes tight symmetric bimonoidal categories (symmetric rig categories with invertible distributors and zero absorbers) following Laplaza (1972), Elmendorf–Mandell (2006), and Johnson–Yau (2024), together with strong symmetric bimonoidal functors, symmetric bimonoidal natural isomorphisms, derived right coherences, composition, and monoidal transport helpers. Faithful induction and bimonoidal transport along categorical equivalences are developed in `PaperLib.AlgebraicTopology.Spectra.BimonoidalKTheory.Transport`.

**Main definitions**

- `PaperLib.CategoryTheory.SymmMonoidal`: bundled `MonoidalCategory` + `SymmetricCategory` structure on `C`, with operations, structural isomorphisms, four-fold interchange, coherence rewrites, and transport along categorical equivalences via `CategoryTheory.Monoidal.transport`.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory`: tight symmetric bimonoidal category with additive and multiplicative `SymmMonoidal` structures, natural zero-absorption isomorphisms `leftZeroMul` and `rightZeroMul`, natural distributivity isomorphisms `leftDistrib` and `rightDistrib`, and Laplaza's coherence axioms.
- `PaperLib.CategoryTheory.StrongSymmMonoidal`: strong symmetric monoidal structure on a functor between bundled symmetric monoidal structures, with identity, composition, and equivalence transport upgrades.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor`: strong symmetric bimonoidal functor between tight symmetric bimonoidal categories, with identity and composition.
- `PaperLib.CategoryTheory.SymmBimonoidalNatIso`: symmetric bimonoidal natural isomorphism between strong symmetric bimonoidal functors, with `refl`, `symm`, and `trans`.

**Main results**

- `PaperLib.CategoryTheory.SymmBimonoidalCategory.braiding_leftZeroMul`: derived braiding compatibility `(mul.braiding X 0).hom ≫ (leftZeroMul X).hom = (rightZeroMul X).hom`.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.map_rightZeroMul`: every strong symmetric bimonoidal functor automatically commutes with right zero absorption.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.map_rightDistrib`: every strong symmetric bimonoidal functor automatically commutes with right distributivity.

**Literature-linked results**

- *theorem, close match* — Derived right-distributor and zero-absorber coherence laws for tight symmetric bimonoidal categories and strong functors. (3 declarations; Laplaza 1972; Johnson & Yau 2024)

**Sources**: [Laplaza 1972](https://doi.org/10.1007/bfb0059555), *Coherence for distributivity*; [Elmendorf & Mandell 2006](https://doi.org/10.1016/j.aim.2005.07.007), *Rings, modules, and algebras in infinite loop space theory*; [Johnson & Yau 2024](https://doi.org/10.1090/surv/285), *Bimonoidal Categories, En-Monoidal Categories, and Algebraic K-Theory*


### Isomorphism-Class Semirings and Grothendieck Rings of Tight Symmetric Bimonoidal Categories

`PaperLib.AlgebraicTopology.Spectra.BimonoidalKTheory.GrothendieckRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/BimonoidalKTheory/GrothendieckRing.lean) · 39 public theorems · 18 definitions · 1,036 lines

For any `w`-essentially small tight symmetric bimonoidal category `C`, this module constructs:

1. Induced tight symmetric bimonoidal structures and essential smallness on groupoid cores `CategoryTheory.Core C`.
2. The commutative semiring `PaperLib.CategoryTheory.SymmBimonoidalCategory.IsoSemiring.{w} C` of isomorphism classes of objects of `C`, with `[X] + [Y] = [X ⊕ Y]`, `0 = [0_C]`, `[X] * [Y] = [X ⊗ Y]`, and `1 = [1_C]`.
3. Its Grothendieck ring completion `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.{w} C`, equipped with its canonical commutative ring structure, universal property `liftEquiv`, covariant functoriality `GrothendieckRing.map` under `StrongSymmBimonoidalFunctor`, and 2-invariance under `SymmBimonoidalNatIso`.
4. Base-case evaluations on the terminal category `Discrete PUnit` (`K_0(*) = 0`) and on the groupoid core of finite sets `Core FintypeCat.{w}` (`K_0(Fin^≃) ≃+* ℤ`), together with a sharpness theorem showing that omitting distributivity obstructs any ring structure on `ℤ` extending cardinality under disjoint union.

**Main definitions**

- `PaperLib.CategoryTheory.SymmMonoidal.core` and `PaperLib.CategoryTheory.SymmMonoidal.coreInclusionStrong`: restriction of symmetric monoidal structures to the groupoid core and strong monoidality of `Core.inclusion`.
- `PaperLib.CategoryTheory.Core.instSymmBimonoidalCategory` and `PaperLib.CategoryTheory.Core.instEssentiallySmall`: groupoid-core inheritance of tight symmetric bimonoidal structure and essential smallness.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.IsoSemiring`: commutative semiring of isomorphism classes of objects of an essentially small tight symmetric bimonoidal category.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing`: Grothendieck ring `K_0(C)` of an essentially small tight symmetric bimonoidal category `C`, with `BimonoidalInvariant`, `liftEquiv`, `map`, and `equivOfNatIso`.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.fintypeCoreEquivInt`: canonical ring isomorphism `K_0(Core FintypeCat.{w}) ≃+* ℤ`.

**Main results**

- `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.exists_eq_sub_of`: difference presentation of every element of `K_0(C)` as `[X] - [Y]`.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.map_id`, `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.map_comp`, and `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.map_eq_of_natIso`: functoriality and 2-invariance of `K_0`.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.instSubsingletonDiscretePUnit`, `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.instNontrivialCoreFintypeCat`, and `PaperLib.CategoryTheory.SymmBimonoidalCategory.GrothendieckRing.not_exists_ring_mul_card_coprod`: base-case evaluations `K_0(*) = 0`, `K_0(Core FintypeCat.{w}) ≃+* ℤ`, and distributivity sharpness.

**Literature-linked results**

- *theorem, close match* — Difference presentation of `K₀(C)`, invariance under symmetric bimonoidal natural isomorphism, and non-distributivity obstruction for coproduct cardinality. (3 declarations; May 2001; Johnson & Yau 2024)

**Sources**: [May 2001](https://doi.org/10.1006/aima.2001.1996), *Picard Groups, Grothendieck Rings, and Burnside Rings of Categories*; [Elmendorf & Mandell 2006](https://doi.org/10.1016/j.aim.2005.07.007), *Rings, modules, and algebras in infinite loop space theory*; [Johnson & Yau 2024](https://doi.org/10.1090/surv/285), *Bimonoidal Categories, En-Monoidal Categories, and Algebraic K-Theory*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Universe-Polymorphic Symmetric Spectra, Geometric Realization, and $\pi_0^{\mathrm{st}}$

`PaperLib.AlgebraicTopology.Spectra.BimonoidalKTheory.SymmetricSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/BimonoidalKTheory/SymmetricSpectrum.lean) · 21 public theorems · 25 definitions · 626 lines

This module develops universe-polymorphic symmetric spectra `PaperLib.SymmetricSpectrumUniv.{w}`, their levelwise pointed geometric realization functor `PaperLib.SymmetricSpectrumUniv.realizeTop` into `PaperLib.TopSequentialSpectrum.{w}`, level fibrancy and positive-$\Omega$ spectrum predicates, and the zeroth stable homotopy group functor `PaperLib.SymmetricSpectrumUniv.stablePiZero`.

**Main definitions**

- `PaperLib.SSet.S1Univ`, `PaperLib.PointedSSet.circleUniv`, `PaperLib.SymmetricSequence.sphereUniv`, `PaperLib.SymmetricSpectrumUniv`: universe-polymorphic simplicial circle, pointed simplicial circle, sphere symmetric sequence, and symmetric spectra `Mod SymmetricSequence.{w} PaperLib.SymmetricSequence.sphereUniv.{w}`.
- `PaperLib.PointedSSet.circleUnivZeroIso`, `PaperLib.SymmetricSpectrumUniv.zeroEquivalence`: universe-`0` comparisons with `TauCeti.PointedSSet.circle` and `TauCeti.SymmetricSpectrum`.
- `PaperLib.PointedSSet.toBasedTop`, `PaperLib.PointedSSet.toBasedTopMap`, `PaperLib.PointedSSet.toBasedTopFunctor`: pointed Milnor geometric realization functor `TauCeti.PointedSSet.{w} ⥤ TauCeti.BasedTopologicalSpace.{w}`.
- `PaperLib.SymmetricSpectrumUniv.IsLevelFibrant`, `PaperLib.SymmetricSpectrumUniv.IsPositiveOmega`: levelwise Kan-complex fibrancy and positive-$\Omega$ spectrum predicates.
- `PaperLib.SymmetricSpectrumUniv.realizeAdjointStructureMap`, `PaperLib.SymmetricSpectrumUniv.realizeTop`: levelwise geometric realization functor `PaperLib.SymmetricSpectrumUniv.{w} ⥤ PaperLib.TopSequentialSpectrum.{w}` via the triangulated prism cylinder `SSet.toTopCylinder`.
- `PaperLib.SymmetricSpectrumUniv.stablePiZero`, `PaperLib.SymmetricSpectrumUniv.stablePiZeroMap`, `PaperLib.SymmetricSpectrumUniv.stablePiZeroFunctor`: zeroth stable homotopy group functor $\pi_0^{\mathrm{st}} : \mathrm{Sp}^\Sigma_w \to \mathbf{Ab}$.

**Main results**

- `PaperLib.SSet.toTopCylinder_naturality`: naturality of the triangulated prism cylinder `SSet.toTopCylinder` with respect to morphisms of simplicial sets.
- `PaperLib.SSet.S1Univ_zero_eq`: definitional coincidence `S1Univ.{0} = SSet.S1` at universe `0`.
- `PaperLib.SymmetricSpectrumUniv.stablePiZero_id`, `PaperLib.SymmetricSpectrumUniv.stablePiZero_comp`: functoriality of `stablePiZeroMap`.
- `PaperLib.SymmetricSpectrumUniv.instSubsingletonStablePiZeroInitial`: vanishing of $\pi_0^{\mathrm{st}}$ on the initial symmetric spectrum $\bot$.

**Sources**: [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Milnor 1957](https://doi.org/10.2307/1969967), *The Geometric Realization of a Semi-Simplicial Complex*; [Elmendorf & Mandell 2006](https://doi.org/10.1016/j.aim.2005.07.007), *Rings, modules, and algebras in infinite loop space theory*


### Faithful Induction and Equivalence Transport for Symmetric Bimonoidal Categories

`PaperLib.AlgebraicTopology.Spectra.BimonoidalKTheory.Transport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/BimonoidalKTheory/Transport.lean) · 8 public theorems · 9 definitions · 1,136 lines

This module establishes faithful induction (`PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFaithful`), fully faithful pullback (`PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFullyFaithful`), and equivalence transport (`PaperLib.CategoryTheory.SymmBimonoidalCategory.ofEquivalence`) for tight symmetric bimonoidal categories, upgrading both halves of a categorical equivalence `e : C ≌ D` to strong symmetric bimonoidal functors connected to the identity functors by symmetric bimonoidal natural isomorphisms.

**Main definitions**

- `PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFaithful`: induces all Laplaza coherence axioms on `D` along a faithful functor `F : D ⥤ C` intertwining the additive and multiplicative symmetric monoidal structures, zero absorptions, and distributivities.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFullyFaithful`: pulls back zero absorptions and distributivities along a fully faithful functor `F : D ⥤ C` via `Functor.preimageIso`.
- `PaperLib.CategoryTheory.SymmBimonoidalCategory.ofEquivalence`: transports a `SymmBimonoidalCategory` structure along a categorical equivalence `e : C ≌ D`.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofNatIso`: transfers strong symmetric bimonoidal structure across a compatible natural isomorphism.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofCompFaithful`: cancels a postcomposed faithful strong symmetric bimonoidal functor to upgrade a functor equipped with additive and multiplicative strong symmetric monoidal structures.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofEquivalenceFunctor`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofEquivalenceInverse`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofEquivalenceUnitNatIso`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.ofEquivalenceCounitNatIso`: upgrades `e.functor`, `e.inverse`, `e.unitIso`, and `e.counitIso` to a strong symmetric bimonoidal equivalence.

**Main results**

- `PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFullyFaithful_map_leftZeroMul` and `PaperLib.CategoryTheory.SymmBimonoidalCategory.ofFullyFaithful_map_leftDistrib`: compatibility of the pulled-back zero absorber and left distributor with the ambient fully faithful functor.
- `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.toFunctor_ofNatIso`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.toFunctor_ofCompFaithful`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.toFunctor_ofEquivalenceInverse`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.toFunctor_ofEquivalenceFunctor`, `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.iso_ofEquivalenceUnitNatIso`, and `PaperLib.CategoryTheory.StrongSymmBimonoidalFunctor.iso_ofEquivalenceCounitNatIso`: underlying functor and natural isomorphism identifications for the transported structures.

**Sources**: [Johnson & Yau 2024](https://doi.org/10.1090/surv/285), *Bimonoidal Categories, En-Monoidal Categories, and Algebraic K-Theory*; [Laplaza 1972](https://doi.org/10.1007/bfb0059555), *Coherence for distributivity*; [Elmendorf & Mandell 2006](https://doi.org/10.1016/j.aim.2005.07.007), *Rings, modules, and algebras in infinite loop space theory*


### Connective Cover Bousfield–Friedlander Chain Spectra

`PaperLib.AlgebraicTopology.Spectra.ChainConnectiveCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/ChainConnectiveCover.lean) · 36 public theorems · 11 definitions · 561 lines

Levelwise `m`-connective subcomplexes `τ_{≥ m} C` of `ℤ`-graded chain complexes of `R`-modules, connective cover sequential chain spectra `τ_{≥ p} X` (`connectiveCover X p`) and their functorial levelwise monomorphic inclusions `ι_{≥ p}^X : τ_{≥ p} X ⟶ X`, induced `R`-linear stable homology isomorphisms `π_t(τ_{≥ p} X) ≃ₗ[R] π_t(X)` for `t ≥ p` and vanishing for `t < p`, preservation of `Ω`-fibrancy, and `[Nontrivial R]` separation on the constant Eilenberg–Mac Lane spectrum `H(R)`. All results are proved under standard Lean axioms.

**Main definitions**

- All public declarations live in `namespace PaperLib.AlgebraicTopology.ChainSpectrum`:
- `connectiveSubmodule`, `connectiveChainComplex`, `connectiveChainComplexIncl`, `connectiveChainComplexMap`: levelwise `m`-connective submodules, subcomplexes `τ_{≥ m} C`, monomorphic inclusions, and induced morphisms.
- `connectiveCover`, `connectiveCoverIncl`, `connectiveCoverMap`, `connectiveCoverFunctor`, `connectiveCoverInclNatTrans`: connective cover sequential chain spectra `τ_{≥ p} X`, monomorphic inclusions `ι_{≥ p}^X : τ_{≥ p} X ⟶ X`, functorial endofunctor, and natural transformation.
- `connectiveCoverStableHomologyEquiv`, `connectiveCoverZeroConstStableHomologyZeroEquiv`: canonical `R`-linear stable homology isomorphisms for `t ≥ p` and at `p = t = 0` on `H(R)`.

**Main results**

- `instMonoConnectiveChainComplexIncl`, `instMonoConnectiveCoverIncl`: monomorphism instances for the connective subcomplex and connective cover inclusions.
- `bijective_stableHomologyMap_connectiveCoverIncl_of_le`, `subsingleton_connectiveCover_stableHomology_of_lt`: bijectivity of the induced map on stable homology for `t ≥ p` and vanishing for `t < p`.
- `instIsOmegaFibrantConnectiveCover`: preservation of `Ω`-fibrancy by connective covers.
- `nontrivial_connectiveCoverZeroConst_zero_and_subsingleton_neg_one`: separation of `τ_{≥ 0} H(R)` from `H(R)` over any `[Nontrivial R]`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*


### Functorial Stemwise $\Omega$-Fibrant Replacement of Sequential Chain Spectra

`PaperLib.AlgebraicTopology.Spectra.ChainFibrantReplacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/ChainFibrantReplacement.lean) · 27 public theorems · 20 definitions · 918 lines

Over a commutative ring `R`, every Bousfield–Friedlander sequential chain spectrum `X : ChainSpectrum R` admits a functorial stemwise $\Omega$-fibrant replacement `X.fibrantReplacement` constructed by taking sequential `Module.DirectLimit` colimits along the stemwise chain bonding maps `X_{r, (k - n) + r} →ₗ[R] X_{r+1, (k - n) + (r + 1)}`, together with a natural colimit-insertion morphism `X.toFibrantReplacement : X ⟶ X.fibrantReplacement` that is unconditionally a stable weak equivalence. Over any nontrivial commutative ring `R`, truncating `constChainSpectrum R` at level `0` yields a non-$\Omega$-fibrant chain spectrum separated from its $\Omega$-fibrant replacement by a non-isomorphic stable weak equivalence.

**Main declarations**

- `AlgebraicTopology.ChainSpectrum.stemChainStep`, `stemChainModule`, `stemChainOf`, `stemChainDiff`, `stemChainModuleCongr`, `fibrantLevelComplex`: stemwise direct-limit `R`-modules, induced differentials, stem congruence isomorphisms, and level complexes `(X^{\mathrm{fib}})_n`.
- `AlgebraicTopology.ChainSpectrum.fibrantReplacement`, `instIsIsoFibrantReplacementBondingMap`, `instIsOmegaFibrantFibrantReplacement`: stemwise $\Omega$-fibrant replacement `X^{\mathrm{fib}}` and its bonding-isomorphism and `IsOmegaFibrant` instances.
- `AlgebraicTopology.ChainSpectrum.fibrantReplacementMap`, `fibrantReplacementFunctor`: functorial action of stemwise $\Omega$-fibrant replacement `ChainSpectrum R ⥤ ChainSpectrum R`.
- `AlgebraicTopology.ChainSpectrum.toFibrantReplacementApp`, `toFibrantReplacement`, `toFibrantReplacementNatTrans`, `stableWeakEquivalences_toFibrantReplacement`: natural colimit-insertion morphism $\eta_X : X \to X^{\mathrm{fib}}$ and unconditional proof that $\eta_X$ is a stable weak equivalence.
- `AlgebraicTopology.ChainSpectrum.positiveLevelTruncatedConst`, `not_isOmegaFibrant_positiveLevelTruncatedConst_and_fibrantReplacement`: finite-level truncation of `constChainSpectrum R` and `[Nontrivial R]` separation witness from its replacement.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bousfield & Friedlander 1978](https://doi.org/10.1007/bfb0068711), *Homotopy theory of Γ-spaces, spectra, and bisimplicial sets*


### Bousfield–Friedlander Sequential Chain Spectra and Eilenberg–Mac Lane Chain Spectra

`PaperLib.AlgebraicTopology.Spectra.ChainSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/ChainSpectrum.lean) · 80 public theorems · 32 definitions · 1,179 lines

Category `ChainSpectrum R` of sequential chain spectra over a commutative ring `R`, induced homology bonding homomorphisms, `Ω`-fibrancy, stable homology `R`-modules via `Module.DirectLimit`, closure and stabilization of stable weak equivalences, graded Eilenberg–Mac Lane chain spectra `H(M)`, and `[Nontrivial R]` positive and negative witnesses. All results are proved under standard Lean axioms.

**Main definitions**

- All public declarations live in `namespace PaperLib.AlgebraicTopology` (and `PaperLib.AlgebraicTopology.ChainSpectrum`):
- `PaperLib.AlgebraicTopology.stepLinearSystem`, `PaperLib.AlgebraicTopology.shortComplexHomologyConcreteEquiv`, `PaperLib.AlgebraicTopology.shortComplexOfStepDirectLimit`, `PaperLib.AlgebraicTopology.shortComplexOfStepDirectLimitOf`: single-step `ℕ`-systems in `Module.DirectLimit`, concrete homology quotients, and sequential direct limits of short complexes in `ModuleCat R`.
- `PaperLib.AlgebraicTopology.ChainSpectrum`, `PaperLib.AlgebraicTopology.ChainSpectrum.Hom`, `PaperLib.AlgebraicTopology.ChainSpectrum.homologyBondingMap`, `PaperLib.AlgebraicTopology.ChainSpectrum.IsOmegaFibrant`, `PaperLib.AlgebraicTopology.ChainSpectrum.stemHomologyStep`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomology`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomologyOf`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomologyMap`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomologyFunctor`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableWeakEquivalences`: sequential chain spectra, `Ω`-fibrancy, stable homology `R`-modules, functoriality, and stable weak equivalences.
- `PaperLib.AlgebraicTopology.ChainSpectrum.zeroDiffChainComplex`, `PaperLib.AlgebraicTopology.ChainSpectrum.homologyEquivOfZeroDiff`, `PaperLib.AlgebraicTopology.ChainSpectrum.eilenbergMacLane`, `PaperLib.AlgebraicTopology.ChainSpectrum.eilenbergMacLaneStableHomologyEquiv`, `PaperLib.AlgebraicTopology.ChainSpectrum.constChainSpectrum`, `PaperLib.AlgebraicTopology.ChainSpectrum.zeroBondingConstChainSpectrum`: graded Eilenberg–Mac Lane chain spectra `H(M)` and constant spectra.

**Main results**

- `PaperLib.AlgebraicTopology.compat_stepLinearSystem`, `PaperLib.AlgebraicTopology.bijective_directLimit_of_of_bijective`, `PaperLib.AlgebraicTopology.directLimit_of_step_succ`, `PaperLib.AlgebraicTopology.bijective_homologyOfStepDirectLimitFromColimit`: stabilization and exactness of sequential direct limits of short complexes in `ModuleCat R`.
- `PaperLib.AlgebraicTopology.ChainSpectrum.isOmegaFibrant_congr`, `PaperLib.AlgebraicTopology.ChainSpectrum.isOmegaFibrant_of_isIso_bondingMap`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableWeakEquivalences_of_two_out_of_six`, `PaperLib.AlgebraicTopology.ChainSpectrum.bijective_stableHomologyOf`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomologyEquivLevel`, `PaperLib.AlgebraicTopology.ChainSpectrum.stableHomologyEquivLevelZero`: 2-out-of-6 closure of stable weak equivalences and colimit stabilization for `Ω`-fibrant chain spectra.
- `PaperLib.AlgebraicTopology.ChainSpectrum.not_isOmegaFibrant_zeroBondingConstChainSpectrum`, `PaperLib.AlgebraicTopology.ChainSpectrum.not_stableWeakEquivalences_zero_constChainSpectrum`: `[Nontrivial R]` separation witnesses.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Bousfield & Friedlander 1978](https://doi.org/10.1007/bfb0068711), *Homotopy theory of Γ-spaces, spectra, and bisimplicial sets*


### Connective Cover Truncations and Postnikov Sequences on Integer Chain Complexes

`PaperLib.AlgebraicTopology.Spectra.ConnectiveTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/ConnectiveTruncation.lean) · 68 public theorems · 29 definitions · 875 lines

Upward connective covers `τ_{≥ p} K` and downward coconnective truncations `τ_{≤ q} K` on `ChainComplex C ℤ`, universal cycle-factorization, and the abelian Postnikov short exact sequence, developed in `namespace PaperLib` (`PaperLib.ComplexShape` and `PaperLib.ChainComplex`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ComplexShape.embeddingDownIntGE`, `PaperLib.ComplexShape.embeddingDownIntLE`: upward (`n ↦ p + n`) and downward (`n ↦ q - n`) shape embeddings into `ComplexShape.down ℤ`.
- `PaperLib.ChainComplex.IsStrictlyGE`, `PaperLib.ChainComplex.IsStrictlyLE`, `PaperLib.ChainComplex.IsGE`, `PaperLib.ChainComplex.IsLE`: strict and homological degree-bound classes on `ChainComplex C ℤ`.
- `PaperLib.ChainComplex.truncGE`, `PaperLib.ChainComplex.iotaTruncGE`, `PaperLib.ChainComplex.truncGEFunctor`, `PaperLib.ChainComplex.iotaTruncGENatTrans`: connective cover truncations `τ_{≥ p} K`, canonical monomorphic inclusions, and endofunctors.
- `PaperLib.ChainComplex.truncLE`, `PaperLib.ChainComplex.piTruncLE`, `PaperLib.ChainComplex.truncLEFunctor`, `PaperLib.ChainComplex.piTruncLENatTrans`: coconnective quotient truncations `τ_{≤ q} K`, canonical epimorphic projections, and endofunctors.
- `PaperLib.ChainComplex.truncGEHomologyIso`, `PaperLib.ChainComplex.truncLEHomologyIso`, `PaperLib.ChainComplex.liftTruncGE`: homology isomorphisms and universal cycle factorization through `iotaTruncGE`.
- `PaperLib.ChainComplex.shortComplexTruncGE`, `PaperLib.ChainComplex.cokernelIotaTruncGEToTruncLE`, `PaperLib.ChainComplex.homologyIsoCokernelIotaTruncGE`: abelian Postnikov short exact sequence and canonical cokernel-to-truncation comparison.

**Main results**

- `PaperLib.ComplexShape.Embedding.embeddingDownInt_areComplementary`: complementarity of `embeddingDownIntGE p` and `embeddingDownIntLE q` when `q + 1 = p`.
- `PaperLib.ChainComplex.quasiIsoAt_iotaTruncGE`, `PaperLib.ChainComplex.isZero_truncGE_homology`, `PaperLib.ChainComplex.quasiIsoAt_piTruncLE`, `PaperLib.ChainComplex.isZero_truncLE_homology`: degreewise quasi-isomorphism and homology vanishing for `truncGE` and `truncLE`.
- `PaperLib.ChainComplex.existsUnique_liftTruncGE`, `PaperLib.ChainComplex.exists_comp_iotaTruncGE_eq_iff`, `PaperLib.ChainComplex.existsUnique_liftTruncGE_of_isStrictlyGE`: universal factorization of chain maps through `iotaTruncGE`.
- `PaperLib.ChainComplex.shortComplexTruncGE_shortExact`, `PaperLib.ChainComplex.iotaTruncGE_comp_piTruncLE`, `PaperLib.ChainComplex.cokernelIotaTruncGEToTruncLE_def`, `PaperLib.ChainComplex.instQuasiIsoCokernelIotaTruncGEToTruncLE`, `PaperLib.ChainComplex.isZero_homology_cokernel_iotaTruncGE`: short exactness, cokernel descent characterization, and Postnikov quasi-isomorphism `cokernel (iotaTruncGE K p) ⟶ truncLE K q` for `q + 1 = p`.
- `PaperLib.ChainComplex.exists_nontrivial_isGE_and_isLE_zero`, `PaperLib.ChainComplex.exists_nontrivial_not_isGE_zero`: nontrivial `ModuleCat ℤ` chain complex witnesses separating truncated complexes from unbounded ones.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Loop–Suspension Weak Homotopy Equivalence for Reduced Free Simplicial Modules

`PaperLib.AlgebraicTopology.Spectra.EilenbergMacLane.LoopSuspension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/EilenbergMacLane/LoopSuspension.lean) · 2 public theorems · 7 definitions · 693 lines

This module proves the loop–suspension weak homotopy equivalences `R~[X] ⟶ Ω(R~[S¹ ∧ X])` (for any ring `R` and pointed simplicial set `X`) and `M~[X] ⟶ Ω(M~[S¹ ∧ X])` (for any commutative ring `R`, `R`-module `M`, and pointed simplicial set `X`).

**Main declarations**

- `TauCeti.PointedSSet.isWeakHomotopyEquivalence_reducedFree_loopSuspension`: loop–suspension weak homotopy equivalence `R~[X] ⟶ Ω(R~[S¹ ∧ X])` for any ring `R`.
- `TauCeti.PointedSSet.isWeakHomotopyEquivalence_reducedFreeTensor_loopSuspension`: loop–suspension weak homotopy equivalence `M~[X] ⟶ Ω(M~[S¹ ∧ X])` for any commutative ring `R` and `R`-module `M`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Eilenberg–MacLane `Ω`-Spectra and Non-Tautology of Stable Homotopy Equivalences

`PaperLib.AlgebraicTopology.Spectra.EilenbergMacLane.OmegaSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/EilenbergMacLane/OmegaSpectrum.lean) · 5 public theorems · 4 definitions · 255 lines

This module deduces from the loop–suspension weak homotopy equivalences in `PaperLib.AlgebraicTopology.Spectra.EilenbergMacLane.LoopSuspension` that the Eilenberg–MacLane symmetric spectra `HR` (for any commutative ring `R`) and `HM` (for any `R`-module `M`) are `Ω`-spectra, identifies level `0` of `HR` with the constant simplicial set on `R` (yielding `π₀((HR)_0) ≃ R` and `[Nontrivial]` `π₀((Hℤ)_0) ≃ ℤ`), and uses `Hℤ` to produce explicit `[Nontrivial]` negative witnesses showing that `IsStableHomotopyEquivalence` is non-tautological.

**Main declarations**

- `TauCeti.SymmetricSpectrum.isOmegaSpectrum_eilenbergMacLane`, `isOmegaSpectrum_eilenbergMacLaneModule`: `HR` and `HM` are `Ω`-spectra.
- `TauCeti.SymmetricSpectrum.eilenbergMacLaneLevelZeroRightIso`, `eilenbergMacLaneπ₀LevelZeroEquiv`, `eilenbergMacLaneIntπ₀LevelZeroEquiv`, `nontrivial_π₀_eilenbergMacLane_int_level_zero`: level `0` identification `(HR)_0 ≅ const R` and `π₀((Hℤ)_0) ≃ ℤ`.
- `TauCeti.SymmetricSpectrum.not_isStableHomotopyEquivalence_initial_to_unit`, `not_isStableHomotopyEquivalence_free_zero_unitBasepointEndo`, `exists_not_isStableHomotopyEquivalence`: `[Nontrivial]` negative witnesses separating `IsStableHomotopyEquivalence` from the total relation.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Eilenberg & Mac Lane 1953](https://doi.org/10.2307/1969820), *On the Groups H(Π, n), I*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Interval Maximum, Circle Section, and Canonical Simplicial `R`-Modules

`PaperLib.AlgebraicTopology.Spectra.EilenbergMacLane.SimplicialModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/EilenbergMacLane/SimplicialModule.lean) · 41 public theorems · 19 definitions · 656 lines

This module constructs the point-set simplicial algebra inputs underlying the loop–suspension weak homotopy equivalence for reduced free simplicial modules:

- The pointwise maximum morphism `intervalMax : I ⊗ I ⟶ I` on the pointed simplicial interval `I = (Δ[1], 1)` together with its vertex-`0` simplex `intervalZero`, pointwise maximum operation `maxSimplex`, and a degreewise section `liftInterval` of the circle quotient `I ⟶ S¹` (built via an explicit quotient model collapsing `{0_n, 1_n}`).
- The canonical based action `reducedFreeAct : K ⊗ R~[X] ⟶ R~[K ⊗ X]` over any ring `R` (matching `reducedFreeι ▷ R~[X] ≫ reducedFreeμ` when `R` is commutative).
- The canonical simplicial `R`-module structures `reducedFreeSimplicialModule`, `reducedFreeTensorSimplicialModule`, the underlying pointed simplicial set `simplicialModuleToPointed`, and the pointwise simplicial `R`-module `basedMapsSimplicialModule` on `Map_*(K, G)` together with contravariant precomposition `basedMapsPre` and evaluation at `0` `basedMapsEvalZero`.

**Main declarations**

- `TauCeti.PointedSSet.intervalZero`, `maxSimplex`, `intervalMax`: the `0`-simplex, pointwise maximum on simplices, and based maximum morphism `I ⊗ I ⟶ I`.
- `TauCeti.PointedSSet.liftInterval`, `circleQuotient_app_zero`, `circleQuotient_app_surjective`, `subsingleton_circle_zero`: degreewise section of `I ⟶ S¹` and uniqueness of `0`-simplices of `S¹`.
- `TauCeti.PointedSSet.reducedFreeAct`: canonical based action `K ⊗ R~[X] ⟶ R~[K ⊗ X]` over any ring `R`.
- `TauCeti.PointedSSet.reducedFreeSimplicialModule`, `reducedFreeTensorSimplicialModule`, `simplicialModuleToPointed`, `basedMapsType`, `basedMapsEval`, `basedMapsMk`, `basedMapsSimplicialModule`, `basedMapsForgetIso`, `basedMapsPre`, `basedMapsEvalZero`: canonical simplicial `R`-modules on `R~[X]`, `M~[X]`, and `Map_*(K, G)`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Free-Spectrum Mapping Spaces and Stabilization Characterization

`PaperLib.AlgebraicTopology.Spectra.FreeMappingSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/FreeMappingSpace.lean) · 17 public theorems · 3 definitions · 348 lines

This module develops functorial naturality, Kan-complex transfer, suspension--loop currying, and stabilization characterizations for free-spectrum mapping spaces of Hovey--Shipley--Smith symmetric spectra in pointed simplicial sets (`TauCeti.SymmetricSpectrum`). Building on `TauCeti.SymmetricSpectrum.freeMappingSpaceNatIso`, `freeUnitMappingSpaceIso`, `mappingSpacePre`, and `mappingSpacePre_freeStabilizationMap_comp_freeMappingSpaceIso`, it establishes contravariant naturality in `K`, Kan-complex transfer from `E_n` to `Map(F_n K, E)`, the suspension--loop currying natural isomorphism `Map_*(S¹ ∧ K, -) ≅ Map_*(K, Ω -)`, the suspended-unit isomorphism `Map(F_{1+n}(S¹ ∧ S⁰), E) ≅ Ω E_{1+n}` intertwining stabilization precomposition with the adjoint structure map `E_n ⟶ Ω E_{1+n}`, mapping-space characterizations of simplicial and positive simplicial $\Omega$-spectra, $\pi_0$-bijectivity for `IsOmegaSpectrum`, and explicit non-vacuity and separation witnesses.

**Main definitions**

- `PaperLib.AlgebraicTopology.Spectra.suspensionLoopCurryNatIso`: natural isomorphism `Map_*(S¹ ∧ K, -) ≅ Map_*(K, Ω -)` on `PointedSSet.{0}`.
- `PaperLib.AlgebraicTopology.Spectra.freeSuspendedUnitMappingSpaceNatIso`: natural isomorphism `Map(F_{1+n}(S¹ ∧ S⁰), -) ≅ Ω ((-)_{1+n})`.
- `PaperLib.AlgebraicTopology.Spectra.freeSuspendedUnitMappingSpaceIso`: component isomorphism `Map(F_{1+n}(S¹ ∧ S⁰), E) ≅ Ω E_{1+n}`, natural in `E`.

**Main results**

- `mappingSpacePreNatTrans_free_map_comp_freeMappingSpaceNatIso_hom`, `kanComplex_mappingSpace_free_obj`, and `mappingSpacePre_freeStabilizationMap_naturality_left` (in `PaperLib.AlgebraicTopology.Spectra`): functor-level contravariant naturality in `K` and Kan-complex transfer for `Map(F_n K, E)`.
- `ihomCurryIso_circle_hom_naturality`, `pre_whiskerLeft_comp_ihomCurryIso_circle_hom`, `freeSuspendedUnitMappingSpaceIso_hom_naturality`, and `mappingSpacePre_freeStabilizationMap_unit_comp_freeSuspendedUnitMappingSpaceIso_hom` (in `PaperLib.AlgebraicTopology.Spectra`): naturality of suspension--loop currying and direct `K = S⁰` stabilization intertwining.
- `weakEquivalence_mappingSpacePre_freeStabilizationMap_unit_iff`, `isSimplicialOmegaSpectrum_iff_freeStabilizationMap_unit`, `isPositiveSimplicialOmegaSpectrum_iff_freeStabilizationMap_unit`, and `IsOmegaSpectrum.bijective_mapPi0_mappingSpacePre_freeStabilizationMap_unit` (in `PaperLib.AlgebraicTopology.Spectra`): simplicial and positive simplicial $\Omega$-spectrum characterizations and $\pi_0$-bijectivity via `Map(λ_{n, S⁰}, E)`.
- `nontrivial_mappingSpace_free_zero_unit`, `weakEquivalence_mappingSpacePre_freeStabilizationMap_levelZeroSphere_succ`, `not_weakEquivalence_mappingSpacePre_freeStabilizationMap_levelZeroSphere_zero`, and `not_isWeakHomotopyEquivalence_mappingSpacePre_freeStabilizationMap_levelZeroSphere_zero` (in `PaperLib.AlgebraicTopology.Spectra`): non-vacuity and level-zero separation witnesses on `levelZeroSphereSpectrum`.

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Block Transpositions, Mapping-Space Swaps, and Shifted Internal Hom of Free Symmetric Sequences

`PaperLib.AlgebraicTopology.Spectra.FreeSmash.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/FreeSmash/Basic.lean) · 24 public theorems · 10 definitions · 526 lines

This module constructs block-transposition bijections in `FiniteBijection`, the pointed mapping-space swap isomorphism `Map_*(K, Map_*(L, Z)) ≅ Map_*(L, Map_*(K, Z))` in `PointedSSet`, the `m`-shifted levelwise internal hom functor `Sh_m^K` on symmetric sequences, and the natural isomorphism `Hom(G_m(K), -) ≅ Sh_m^K` computing Day internal homs out of free symmetric sequences `G_m(K)` in arbitrary degree `m : ℕ`.

**Main declarations**

- `TauCeti.FiniteBijection.blockTransposition`, `TauCeti.FiniteBijection.rightUnitor_hom_mk`: leading-block transposition `mk (p + (m + n)) ≅ mk (m + (p + n))` and right-unitor identity.
- `TauCeti.PointedSSet.ihomSwapIso`: swap isomorphism `Map_*(K, Map_*(L, Z)) ≅ Map_*(L, Map_*(K, Z))`.
- `TauCeti.SymmetricSequence.shiftedIhom`, `TauCeti.SymmetricSequence.η_app_comp_map_rightUnitor`, `TauCeti.SymmetricSequence.dayPre_app_natTrans_app_comp_π`, `TauCeti.SymmetricSequence.freeIhomLevelHom`, `TauCeti.SymmetricSequence.freeIhomLevelIso`, `TauCeti.SymmetricSequence.freeIhomIso`: shifted levelwise internal hom `Sh_m^K`, Day internal hom isomorphism `Hom(G_m(K), -) ≅ Sh_m^K`, and compatibility with `freeZeroIhomLevelIso` at `m = 0`.

**Sources**: [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Adjoint Structure Maps of Shift/Function Spectra and Free Smash Multiplicativity

`PaperLib.AlgebraicTopology.Spectra.FreeSmash.Multiplicativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/FreeSmash/Multiplicativity.lean) · 24 public theorems · 3 definitions · 619 lines

This module computes the adjoint structure maps of higher free function spectra `Hom_S(F_m(K), E)`, cotensors `E^K`, and `m`-fold shift spectra `sh_m E`, and proves the balanced smash multiplicativity isomorphism `F_m(K) ∧_S F_n(L) ≅ F_{m+n}(K ∧ L)` together with its naturality, universal property, and specialization to suspension spectra `F_0(K) ∧_S F_0(L) ≅ F_0(K ∧ L)`.

**Main declarations**

- `TauCeti.SymmetricSpectrum.uncurry_smashPowStructureMap_comp_freeInternalHomLevelIso_hom`, `TauCeti.SymmetricSpectrum.freeInternalHom_smashPowAdjointStructureMap`, `TauCeti.SymmetricSpectrum.cotensor_smashPowAdjointStructureMap`, `TauCeti.SymmetricSpectrum.shift_smashPowAdjointStructureMap`: structure and adjoint structure maps of higher free function spectra, cotensors, and shifts.
- `TauCeti.SymmetricSpectrum.freeSmashHomEquiv`, `TauCeti.SymmetricSpectrum.freeSmashIso`, `TauCeti.SymmetricSpectrum.freeSmashHomEquiv_eq_inv_comp`, `TauCeti.SymmetricSpectrum.freeSmashHomEquiv_symm_eq_hom_comp`, `TauCeti.SymmetricSpectrum.eq_freeSmashIso_inv_of_forall_comp_eq`, `TauCeti.SymmetricSpectrum.eq_freeSmashIso_hom_of_forall_comp_eq`, `TauCeti.SymmetricSpectrum.freeSmashIso_hom_naturality`, `TauCeti.SymmetricSpectrum.suspensionSmashIso`: balanced smash multiplicativity `F_m(K) ∧_S F_n(L) ≅ F_{m+n}(K ∧ L)` and strong monoidal multiplicativity of suspension spectra.

**Sources**: [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Shift Spectra, Mapping-Space Precomposition, and Higher Free Function Spectra

`PaperLib.AlgebraicTopology.Spectra.FreeSmash.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/FreeSmash/Shift.lean) · 35 public theorems · 11 definitions · 475 lines

This module constructs the `m`-fold shift functors `sh_m = Hom_S(F_m(S⁰), -)` on symmetric spectra, their adjunction `F_m(S⁰) ∧_S - ⊣ sh_m`, contravariant mapping-space precomposition `Map(B, E) ⟶ Map(A, E)` and its compatibility with `levelSmashMappingSpaceAdjunction` and `unitHomMappingSpaceEquiv`, and explicit level formulas for higher free function spectra `Hom_S(F_m(K), E)_n ≅ Map_*(K, E_{m+n})`, free mapping spaces `Map(F_m(K), E) ≅ Map_*(K, E_m)` and `Map(F_m(S⁰), E) ≅ E_m`, and shift spectra `(sh_m E)_n ≅ E_{m+n}`.

**Main declarations**

- `TauCeti.SymmetricSpectrum.shift`, `TauCeti.SymmetricSpectrum.freeUnitTensorShiftAdjunction`: the `m`-fold shift functor `sh_m = Hom_S(F_m(S⁰), -)` and its left adjoint `F_m(S⁰) ∧_S -`.
- `TauCeti.SymmetricSpectrum.mappingSpacePre`, `TauCeti.SymmetricSpectrum.mappingSpacePreNatTrans`: contravariant precomposition `Map(B, E) ⟶ Map(A, E)` on pointed mapping spaces.
- `TauCeti.SymmetricSpectrum.freeInternalHomUnderlyingIso`, `TauCeti.SymmetricSpectrum.freeInternalHomLevelIso`, `TauCeti.SymmetricSpectrum.freeMappingSpaceIso`, `TauCeti.SymmetricSpectrum.freeMappingSpaceNatIso`, `TauCeti.SymmetricSpectrum.freeUnitMappingSpaceIso`, `TauCeti.SymmetricSpectrum.freeUnitMappingSpaceNatIso`, `TauCeti.SymmetricSpectrum.shiftLevelIso`: level isomorphisms for higher free function spectra, free mapping spaces, and shift spectra.

**Sources**: [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Pointed Homotopy Equivalences and Projective Cofibrancy of Symmetric Spectra

`PaperLib.AlgebraicTopology.Spectra.HomotopyCofibrancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/HomotopyCofibrancy.lean) · 54 public theorems · 25 definitions · 1,024 lines

This module develops pointed simplicial homotopy equivalences in `PointedSSet` (unified onto `CategoryTheory.SimplicialCategory.HomotopyEquiv` and `IsHomotopyEquiv`), projective cofibrancy and functorial projective cofibrant replacement in `SymmetricSpectrum`, the counit pushout presentation of based maps, the canonical sphere-augmentation trivial-action functor, projective cofibrancy of free spectra and the sphere spectrum, and an explicit non-cofibrant symmetric spectrum concentrated in degree `2`.

**Main declarations**

- `TauCeti.PointedSSet.homEquivZeroSimplices`, `HomotopyEquiv`, `IsHomotopyEquivalence`: based simplicial homotopy equivalences unified directly as `abbrev`s onto `CategoryTheory.SimplicialCategory.{HomotopyEquiv, IsHomotopyEquiv}`, closure under isomorphisms, symmetry, `ihom`, `MonoidalClosed.pre`, and smashing, and forgetfulness to unpointed simplicial homotopy equivalences and weak equivalences; `[Nontrivial]` positive (`codiscreteBoolCollapse`) and negative (`unitBasepointEndo`) witnesses.
- `TauCeti.PointedSSet.isPushout_addBasepointForgetAdjunction_counit`, `TauCeti.PointedSSet.addBasepointObj₀Iso`: counit naturality pushout and canonical isomorphism `Δ[0]₊ ≅ 𝟙_ PointedSSet`.
- `TauCeti.SymmetricSpectrum.IsProjectivelyCofibrant`, `isProjectivelyCofibrant_initial`, `cofibrantReplacement`, `cofibrantReplacementπ`: projective cofibrancy, cofibrancy of the initial spectrum, and functorial replacement.
- `TauCeti.SymmetricSpectrum.projectiveCofibrations_free_map`, `llp_levelFibrations_free_map`, `isProjectivelyCofibrant_free_obj`, `isProjectivelyCofibrant_unit`, `isInitialSmashPowBasepointSucc`, `unitToSmashPowBasepoint`, `isIso_unitToSmashPowBasepoint`, `unitSmashPowBasepointIso`, `sphereToUnit`, `trivialActionFunctor`, `trivialSigmaTwoSpectrum`, `not_isProjectivelyCofibrant_trivialSigmaTwoSpectrum`: free spectra, the sphere spectrum, the sphere-augmentation trivial-action functor, and the non-cofibrant degree-`2` spectrum.

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Level Fibrancy of Symmetric Spectra

`PaperLib.AlgebraicTopology.Spectra.LevelFibrancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/LevelFibrancy.lean) · 10 public theorems · 4 definitions · 244 lines

A symmetric spectrum `E` is *level fibrant* (`TauCeti.SymmetricSpectrum.IsLevelFibrant E`) when the underlying simplicial set of every level `E_n` is a Kan complex. This module develops the basic API, recognizes level fibrancy via level fibrations to terminal spectra and via the underlying sequential spectrum, establishes permanence under terminal spectra, cotensors, higher free function spectra, and shifts, proves that Eilenberg–MacLane symmetric spectra `HR` and `HM` are level fibrant via Moore's theorem (with a `[Nontrivial]` witness on `Hℤ`), and shows that the sphere spectrum `𝕊` (and `F₀(S⁰)`) is not level fibrant because its level `1` is isomorphic to `S¹`.

**Main declarations**

- `TauCeti.SymmetricSpectrum.IsLevelFibrant`, `isLevelFibrant_iff`, `kanComplex_right_of_iso`, `IsLevelFibrant.of_iso`, `isLevelFibrant_iff_of_iso`: level fibrancy of symmetric spectra and invariance under isomorphism.
- `TauCeti.SymmetricSpectrum.isLevelFibrant_iff_levelFibrations_of_isTerminal`, `isLevelFibrant_iff_levelFibrations_terminal_from`, `isLevelFibrant_iff_toSequentialSpectrum`, `isLevelFibrant_toSequentialSpectrum`: characterization via level fibrations to a terminal spectrum and agreement with sequential level fibrancy.
- `TauCeti.SymmetricSpectrum.isLevelFibrant_of_isTerminal`, `isLevelFibrant_terminal`, `isLevelFibrant_cotensor`, `isLevelFibrant_freeInternalHom`, `isLevelFibrant_shift`: permanence of level fibrancy under terminal objects, cotensors, higher free function spectra, and shifts.
- `TauCeti.SymmetricSpectrum.isLevelFibrant_eilenbergMacLane`, `isLevelFibrant_eilenbergMacLaneModule`, `nontrivial_eilenbergMacLane_int_level_zero`: level fibrancy of Eilenberg–MacLane ring and module spectra `HR` and `HM`, with a `[Nontrivial]` witness on `Hℤ`.
- `TauCeti.SymmetricSpectrum.not_isLevelFibrant_unit`, `not_isLevelFibrant_free_zero_unit`: non-fibrancy of the sphere spectrum `𝕊` and `F₀(S⁰)`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Simplicial Mapping-Space Fibrations and SM7 for Symmetric Spectra

`PaperLib.AlgebraicTopology.Spectra.MappingFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/MappingFibration.lean) · 46 public theorems · 11 definitions · 804 lines

This module develops the simplicial pullback-hom and pushout-product lifting properties for symmetric spectra (`SymmetricSpectrum`). Starting from the natural isomorphism `Map_*(K₊, Z) ≅ Fun(K, Z)` between based mapping spaces out of disjoint-basepoint simplicial sets and unpointed function complexes, we assemble the simplicial tensor, cotensor, and mapping-space bifunctors into two parametrized adjunctions (`simplicialTensor ⊣₂ simplicialCotensor` and `simplicialTensor.flip ⊣₂ simplicialMappingSpace`), identify the levelwise cotensor pullback-hom corner with the unpointed cartesian pullback-hom corner in `SSet`, and deduce all four assertions of the simplicial mapping-space fibration theorem.

**Main declarations**

- `SSet.isWeakHomotopyEquivalence_of_rlp_monomorphisms`, `SSet.mono_pushoutObjObjι`, `SSet.rlp_monomorphisms_pullbackObjObjπ_of_rlp`: trivial fibrations are weak homotopy equivalences, and pushout-products/pullback-homs preserve monomorphisms and trivial fibrations.
- `TauCeti.PointedSSet.ihomAddBasepointRightIso`: natural isomorphism `((ihom (addBasepoint.obj K)).obj Z).right ≅ (ihom K).obj Z.right`.
- `TauCeti.SymmetricSpectrum.simplicialTensor`, `simplicialCotensor`, `simplicialMappingSpace`, `simplicialTensorCotensorAdjunction₂`, `simplicialTensorMappingSpaceAdjunction₂`: two-variable simplicial adjunction and three-way lifting equivalences.
- `TauCeti.SymmetricSpectrum.cotensorLevelRightIso`, `cotensorPullbackLevelArrowIso`: levelwise cotensor pullback-hom identification and its three lifting regimes.
- `TauCeti.SymmetricSpectrum.fibration_mappingSpacePullback_π`, `rlp_monomorphisms_mappingSpacePullback_π_of_llp`, `rlp_monomorphisms_mappingSpacePullback_π_of_trivial`, `projectiveCofibrations_simplicialTensor_pushoutObjObj_ι`: general SM7 pullback-hom and pushout-product theorems.
- `TauCeti.SymmetricSpectrum.fibration_mappingSpacePre_right`, `fibration_mappingSpace_map_right`, `kanComplex_mappingSpace_right`, `projectiveCofibrations_levelSmash_addBasepoint_map` (with trivial-fibration, weak-equivalence, and terminal-fibration counterparts): the four conclusions of the mapping-space fibration theorem.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### `Ω`-Spectra, Stabilization Localness, and Separation Witnesses

`PaperLib.AlgebraicTopology.Spectra.OmegaSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/OmegaSpectrum.lean) · 21 public theorems · 13 definitions · 942 lines

This module defines `Ω`-spectra of symmetric spectra (extending `IsLevelFibrant`), establishes their five equivalent characterizations (weak homotopy equivalence, simplicial homotopy equivalence, underlying sequential `Ω`-prespectrum, unit stabilization localness, and general `A₊` stabilization localness), proves permanence under simplicial cotensors `E^{A_+}`, shifts `sh_m(E)`, levelwise pointed homotopy equivalences, and isomorphisms, and exhibits explicit `[Nontrivial]` separation witnesses.

**Main declarations**

- `SSet.exists_homotopy_inverse_of_bijective_mapπ₀_ihom_map`: Yoneda simplicial homotopy-equivalence upgrade for morphisms between Kan complexes inducing bijections on `π₀(Fun(A, -))`.
- `TauCeti.SequentialSpectrum.isOmegaPrespectrum_of_iso`, `TauCeti.SequentialSpectrum.isOmegaPrespectrum_iff_of_iso`: isomorphism invariance of sequential `Ω`-prespectra.
- `TauCeti.SymmetricSpectrum.IsOmegaSpectrum`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff`: `Ω`-spectra of symmetric spectra extending `IsLevelFibrant`.
- `TauCeti.SymmetricSpectrum.mappingSpacePre_freeStabilizationMap_comp_freeMappingSpaceIso`, `SymmetricSpectrum.mappingSpacePre_freeStabilizationMap_unit_comp_freeUnitMappingSpaceIso`, `TauCeti.SymmetricSpectrum.isWeakHomotopyEquivalence_mappingSpacePre_unit_iff`: intertwining of stabilization precomposition with adjoint structure maps on mapping spaces.
- `TauCeti.SymmetricSpectrum.weakEquivalence_adjointStructureMap_of_isOmegaSpectrum`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_tfae`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_exists_homotopy_inverse`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_toSequentialSpectrum`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_freeStabilizationMap_unit`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_freeStabilizationMap_addBasepoint`: five equivalent characterizations of `Ω`-spectra and geometric-realization weak equivalence of adjoint structure maps.
- `TauCeti.SymmetricSpectrum.isOmegaSpectrum_cotensor_addBasepoint`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_shift`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_of_levelwise_homotopyEquivalence`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_iff_of_iso`: permanence of `Ω`-spectra under cotensors by `A₊`, shifts, levelwise pointed homotopy equivalences, and isomorphisms.
- `TauCeti.SymmetricSpectrum.codiscreteIntSpectrum`, `TauCeti.SymmetricSpectrum.isOmegaSpectrum_codiscreteIntSpectrum`, `TauCeti.SymmetricSpectrum.truncatedDiscreteIntSpectrum`, `TauCeti.SymmetricSpectrum.isLevelFibrant_truncatedDiscreteIntSpectrum`, `TauCeti.SymmetricSpectrum.kanComplex_truncatedDiscreteIntSpectrum_level`, `TauCeti.SymmetricSpectrum.not_isOmegaSpectrum_truncatedDiscreteIntSpectrum`: explicit symmetric spectra separating `Ω`-spectra from level-fibrant symmetric spectra.
- `TauCeti.SymmetricSpectrum.not_levelEquivalences_freeStabilizationMap_zero_unit`: the `0`-th unit stabilization morphism `F_1(S¹ ∧ S⁰) ⟶ F_0(S⁰)` is not a level equivalence.

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Sequential Prespectra, Free Prespectra, and Sequential Stabilization

`PaperLib.AlgebraicTopology.Spectra.Sequential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Sequential/Basic.lean) · 49 public theorems · 21 definitions · 619 lines

For an arbitrary pointed simplicial set `K : PointedSSet.{u}`, a *sequential `K`-prespectrum* (`TauCeti.SequentialPrespectrum K`) consists of a sequence of pointed simplicial sets `level (n : ℕ)` together with based structure morphisms `structureMap n : K ⊗ level n ⟶ level (n + 1)`. Morphisms commute with the structure morphisms in every degree. Specializing to the pointed simplicial circle `K = PointedSSet.circle` in universe `0` yields the category `TauCeti.SequentialSpectrum` of Bousfield–Friedlander sequential spectra.

**Main declarations**

- `SSet.isWeakHomotopyEquivalence_iff_of_comm`, `SSet.π₀EquivOfIso`: two-out-of-three transfer across commuting squares and `π₀` equivalence induced by an isomorphism of simplicial sets.
- `TauCeti.SequentialPrespectrum`, `TauCeti.SequentialPrespectrum.Hom`, `TauCeti.SequentialPrespectrum.evaluation`, `TauCeti.SequentialPrespectrum.adjointStructureMap`, `TauCeti.SequentialPrespectrum.point`, `TauCeti.SequentialPrespectrum.isZero_point`, `TauCeti.SequentialSpectrum`: sequential `K`-prespectra, adjoint structure maps, zero object, and Bousfield–Friedlander sequential spectra.
- `TauCeti.SequentialPrespectrum.freeLevel`, `TauCeti.SequentialPrespectrum.freeObj`, `TauCeti.SequentialPrespectrum.free`, `TauCeti.SequentialPrespectrum.freeEvaluationAdjunction`, `TauCeti.SequentialPrespectrum.freeStabilization`, `TauCeti.SequentialPrespectrum.isIso_adjointStructureMap_iff`: free sequential `K`-prespectra, free–evaluation adjunction, sequential stabilization, and strict stabilization recognition.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Bousfield & Friedlander 1978](https://doi.org/10.1007/bfb0068711), *Homotopy theory of Γ-spaces, spectra, and bisimplicial sets*; [Hovey 2001](https://doi.org/10.1016/s0022-4049(00)00172-9), *Spectra and symmetric spectra in general model categories*


### Underlying Sequential Prespectra of Symmetric Spectra and Free Comparison

`PaperLib.AlgebraicTopology.Spectra.Sequential.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Sequential/Comparison.lean) · 15 public theorems · 13 definitions · 539 lines

Connecting symmetric spectra (`Mod SymmetricSequence (SymmetricSequence.smashPow K)`) with sequential `K`-prespectra (`TauCeti.SequentialPrespectrum K`), we define the forgetful functor `SequentialPrespectrum.forgetMod K` using the order-preserving reindexing `FiniteBijection.oneAddIso n : mk (1 + n) ≅ mk (n + 1)`, specialize at `K = S¹` to `SymmetricSpectrum.toSequentialSpectrum`, and construct the free comparison mate `SymmetricSpectrum.freeComparison m`.

**Main declarations**

- `TauCeti.FiniteBijection.oneAddIso`, `CategoryTheory.Mod.toSequentialPrespectrum`, `TauCeti.SequentialPrespectrum.forgetMod`, `TauCeti.SequentialPrespectrum.forgetModCompEvaluationIso`: underlying sequential `K`-prespectrum of a symmetric `K`-module.
- `TauCeti.SymmetricSpectrum.toSequentialSpectrum`, `TauCeti.SymmetricSpectrum.toSequentialSpectrumCompEvaluationIso`, `TauCeti.SymmetricSpectrum.toSequentialSpectrum_adjointStructureMap`, `TauCeti.SymmetricSpectrum.freeComparison`, `TauCeti.SymmetricSpectrum.freeComparison_eq_mateEquiv_symm`: forgetful functor from symmetric to sequential spectra and the free comparison mate.
- `TauCeti.SymmetricSpectrum.isIso_freeComparison_zero`, `TauCeti.SymmetricSpectrum.freeComparisonZeroIso`, `TauCeti.SymmetricSpectrum.not_isIso_freeComparison_one_unit`: degree-`0` suspension agreement and degree-`1` non-isomorphism at `S⁰`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Sequential Level Fibrancy, Sequential `Ω`-Prespectra, and Non-Vacuity Witnesses

`PaperLib.AlgebraicTopology.Spectra.Sequential.Fibrancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Sequential/Fibrancy.lean) · 13 public theorems · 7 definitions · 475 lines

This module proves that the minimal simplicial circle `SSet.S1 = Δ[1]/∂Δ[1]` is not a Kan complex (`TauCeti.not_kanComplex_S1`), defines level fibrancy (`TauCeti.SequentialSpectrum.IsLevelFibrant`) and sequential `Ω`-prespectra (`TauCeti.SequentialSpectrum.IsOmegaPrespectrum`), and constructs domain-authentic `[Nontrivial]` witnesses separating arbitrary sequential spectra, level-fibrant sequential spectra, and sequential `Ω`-prespectra (`truncatedDiscreteInt`, `pointedCodiscreteInt`, and `codiscreteInt`).

**Main declarations**

- `TauCeti.simplicialCircleLoop`, `TauCeti.circle_one_simplex_eq_point_or_circleLoop`, `TauCeti.circleLoop_ne_point`, `TauCeti.not_kanComplex_S1`: the non-degenerate `1`-simplex of `SSet.S1`, its dichotomy with the basepoint, and non-Kan-fibrancy of `S¹`.
- `TauCeti.SequentialSpectrum.IsLevelFibrant`, `TauCeti.SequentialSpectrum.isLevelFibrant_iff_of_iso`, `TauCeti.SequentialSpectrum.IsOmegaPrespectrum`: level fibrancy and sequential `Ω`-prespectra.
- `TauCeti.SequentialSpectrum.not_isLevelFibrant_free_zero_circle`, `TauCeti.SequentialSpectrum.truncatedDiscreteInt`, `TauCeti.SequentialSpectrum.not_isOmegaPrespectrum_truncatedDiscreteInt`, `TauCeti.SequentialSpectrum.pointedCodiscreteInt`, `TauCeti.SequentialSpectrum.codiscreteInt`, `TauCeti.SequentialSpectrum.isOmegaPrespectrum_codiscreteInt`: `[Nontrivial]` positive and negative witnesses separating level fibrancy and the sequential `Ω`-prespectrum condition.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Bousfield & Friedlander 1978](https://doi.org/10.1007/bfb0068711), *Homotopy theory of Γ-spaces, spectra, and bisimplicial sets*


### Step-Generated Sequential Direct Limits and Eventual Stabilization

`PaperLib.AlgebraicTopology.Spectra.SequentialDirectLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/SequentialDirectLimit.lean) · 55 public theorems · 15 definitions · 685 lines

Step-generated sequential direct systems of abelian groups `(A_n, g_n)_{n ∈ ℕ}` and their sequential direct limits `PaperLib.AddCommGroup.StepDirectLimit A g` on Mathlib's `_root_.DirectLimit`: iterated transition homomorphisms `stepTransition`, canonical insertions `of`, universal lifts `lift`, induced maps `map`, stagewise equivalences `congrAddEquiv`, eventual stabilization `ofAddEquivOfEventuallyBijective`, cofinal index shifts `shiftAddEquiv`/`shiftRightAddEquiv`/`shiftOneAddEquiv`, the step-map isomorphism `stepMapAddEquiv`, eventual-bijectivity transfer for `map`, and `[Nontrivial]` separation witnesses on `ℤ`.

**Main definitions**

- `PaperLib.AddCommGroup.stepTransition`, `PaperLib.AddCommGroup.instDirectedSystemStepTransition`: iterated transition homomorphisms and the resulting `ℕ`-indexed directed system.
- `PaperLib.AddCommGroup.StepDirectLimit`, `PaperLib.AddCommGroup.StepDirectLimit.of`, `PaperLib.AddCommGroup.StepDirectLimit.lift`, `PaperLib.AddCommGroup.StepDirectLimit.map`, `PaperLib.AddCommGroup.StepDirectLimit.congrAddEquiv`, `PaperLib.AddCommGroup.StepDirectLimit.ofAddEquivOfEventuallyBijective`, `PaperLib.AddCommGroup.StepDirectLimit.shiftAddEquiv`, `PaperLib.AddCommGroup.StepDirectLimit.shiftRightAddEquiv`, `PaperLib.AddCommGroup.StepDirectLimit.shiftOneAddEquiv`, `PaperLib.AddCommGroup.StepDirectLimit.stepMapAddEquiv`: step-generated sequential direct limits, universal properties, functorial maps, cofinal shift equivalences, and step isomorphism.
- `PaperLib.AddCommGroup.StepDirectLimit.intZeroAtZeroStep`, `PaperLib.AddCommGroup.StepDirectLimit.intDoublingStep`: explicit step systems on `ℤ` providing `[Nontrivial]` separation witnesses.

**Main results**

- `PaperLib.AddCommGroup.StepDirectLimit.of_eq_of_iff`, `PaperLib.AddCommGroup.StepDirectLimit.of_eq_zero_iff`: eventual-equality and eventual-zero characterizations in sequential direct limits.
- `PaperLib.AddCommGroup.StepDirectLimit.bijective_of_of_eventually_bijective`, `PaperLib.AddCommGroup.StepDirectLimit.bijective_stepMap`, `PaperLib.AddCommGroup.StepDirectLimit.bijective_map_of_eventually_bijective`: eventual stabilization, self-equivalence of the step shift, and eventual-bijectivity transfer under `map` (proved under standard Lean axioms).
- `PaperLib.AddCommGroup.StepDirectLimit.not_surjective_of_intZeroAtZeroStep_zero`, `PaperLib.AddCommGroup.StepDirectLimit.not_injective_of_intZeroAtZeroStep_zero`, `PaperLib.AddCommGroup.StepDirectLimit.not_surjective_of_intDoublingStep`: non-stabilization and sharpness witnesses on `ℤ`.

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*; [Rotman 2008](https://doi.org/10.1007/b98977), *An Introduction to Homological Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Loop-Space Weak Equivalences, Topological Sequential Spectra, and $\Omega$-Spectra

`PaperLib.AlgebraicTopology.Spectra.SequentialSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/SequentialSpectrum.lean) · 92 public theorems · 23 definitions · 1,171 lines

Right-concatenation homotopy equivalences on fixed-interval based loop spaces, exact characterization and iterated-loop preservation of weak homotopy equivalences of based loop maps, topological sequential spectra in pointed topological spaces, and closure, invariance, and separation of $\Omega$-spectra, positive $\Omega$-spectra, and levelwise weak equivalences under standard Lean axioms.

**Main definitions**

- `PaperLib.Path.loopAppend`, `PaperLib.Path.loopAppendHomotopyEquiv`: right-concatenation map and homotopy equivalence on based loop spaces.
- `PaperLib.BasedTopologicalSpace.loopFunctor`, `PaperLib.BasedTopologicalSpace.iteratedLoopFunctor`: based loop and $k$-fold iterated loop endofunctors on `TauCeti.BasedTopologicalSpace`.
- `PaperLib.TopSequentialSpectrum`, `PaperLib.TopSequentialSpectrum.Hom`, `PaperLib.TopSequentialSpectrum.iteratedAdjointStructureMap`, `PaperLib.TopSequentialSpectrum.loopFunctor`, `PaperLib.TopSequentialSpectrum.shiftFunctor`, `PaperLib.TopSequentialSpectrum.stabilizationHom`, `PaperLib.TopSequentialSpectrum.stabilizationNatTrans`: topological sequential spectra, iterated bonding maps, loop and shift endofunctors, and the canonical stabilization transformation.
- `PaperLib.TopSequentialSpectrum.IsOmegaSpectrum`, `PaperLib.TopSequentialSpectrum.IsPositiveOmegaSpectrum`, `PaperLib.TopSequentialSpectrum.levelWeakEquivalences`, `PaperLib.TopSequentialSpectrum.positiveLevelWeakEquivalences`: $\Omega$-spectra, positive $\Omega$-spectra, and levelwise weak equivalences.
- `PaperLib.TopSequentialSpectrum.unitIntervalSpectrum`, `PaperLib.TopSequentialSpectrum.boolZeroUnitIntervalSpectrum`, `PaperLib.TopSequentialSpectrum.boolZeroToUnitIntervalSpectrum`: nontrivial separation witnesses.

**Main results**

- `PaperLib.Path.isWeakHomotopyEquivalence_loopAppend`, `PaperLib.Path.joined_loopAppend_refl`, `PaperLib.ContinuousMap.loopMap_comp_loopAppend`, `PaperLib.ContinuousMap.isWeakHomotopyEquivalence_loopMap_iff`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.loopMap`: right-concatenation weak homotopy equivalences and characterization/preservation of loop-space weak homotopy equivalences.
- `PaperLib.BasedTopologicalSpace.isWeakHomotopyEquivalence_iteratedLoopFunctor_map`: preservation of weak homotopy equivalences under iterated loop functors.
- `PaperLib.TopSequentialSpectrum.isOmegaSpectrum_iff_of_levelWeakEquivalence`, `PaperLib.TopSequentialSpectrum.isPositiveOmegaSpectrum_iff_of_positiveLevelWeakEquivalence`, `PaperLib.TopSequentialSpectrum.levelWeakEquivalences_two_out_of_six`, `PaperLib.TopSequentialSpectrum.positiveLevelWeakEquivalences_two_out_of_six`: closure, two-out-of-three, two-out-of-six, and invariance of (positive) $\Omega$-spectra.

**Sources**: [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Switzer 1975](https://doi.org/10.1007/978-3-642-61923-6), *Algebraic Topology — Homotopy and Homology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Geometric Morphisms and the Reduced-Free / Dold–Kan Singular-Chain Adjunction

`PaperLib.AlgebraicTopology.Spectra.SimplicialChainComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/SimplicialChainComparison.lean) · 38 public theorems · 14 definitions · 795 lines

This module formalizes two complementary bridges connecting tensor-triangulated spectra with simplicial and homological algebra:

1. **Geometric morphisms of tensor-pretriangulated categories (`CategoryTheory.Adjunction`)**: following Hovey–Palmieri–Strickland (§3.4), an adjunction `adj : F ⊣ G` between tensor-pretriangulated categories with strong monoidal and `ℤ`-shift-commuting left adjoint `F` is a *geometric morphism* (`CategoryTheory.Adjunction.IsGeometricMorphism`) when `F` is triangulated (`F.IsTriangulated`). It is closed under identities and composition, induces exactness of the right adjoint `G` and lax monoidality, induces the continuous Balmer-spectrum map `IsGeometricMorphism.balmerComap : C(BalmerSpectrum D, BalmerSpectrum C)` via `BalmerSpectrum.comap F`, and admits explicit `[Nontrivial]` positive and negative witnesses on `PeriodicVectorCat ℚ` and `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.
2. **Genuine Salch reduced-free and Dold–Kan singular-chain adjunction (`TauCeti.PointedSSet`, `TauCeti.SymmetricSpectrum`)**: packaging `PointedSSet.reducedFreeSimplicialModule` and `PointedSSet.simplicialModuleToPointed` into functors `reducedFreeSimplicialObj R` and `simplicialModuleToPointedFunctor R`, we construct the genuine adjunction `reducedFreeAdjunction R : reducedFreeSimplicialObj R ⊣ simplicialModuleToPointedFunctor R`, compose with `CategoryTheory.Abelian.DoldKan.equivalence (A := ModuleCat.{0} R)` to obtain the singular-chain adjunction `reducedFreeChainAdjunction R : reducedFreeChainFunctor R ⊣ doldKanToPointedFunctor R`, identify level `0` of `SymmetricSpectrum.eilenbergMacLane R` with `(simplicialModuleToPointedFunctor R).obj ((reducedFreeSimplicialObj R).obj (𝟙_ PointedSSet))`, and witness that over `R = ℤ` neither adjunction is an equivalence (`2 • [e]` lies outside the unit image on `S⁰`).

**Main declarations**

- `CategoryTheory.Adjunction.IsGeometricMorphism`, `isGeometricMorphism_iff`, `IsGeometricMorphism.id`, `IsGeometricMorphism.comp`, `IsGeometricMorphism.rightAdjoint_isTriangulated`, `IsGeometricMorphism.rightAdjoint_isTriangulated_of_rightAdjointCommShift`, `IsGeometricMorphism.toIsTriangulatedAdjunction`, `IsGeometricMorphism.balmerComap`, `IsGeometricMorphism.preimage_balmerSupport`: geometric morphisms of tensor-pretriangulated categories and their induced Balmer spectrum maps.
- `CategoryTheory.Adjunction.isGeometricMorphism_id_periodicVectorCat`, `CategoryTheory.Adjunction.diagBiprodAdjunction`, `CategoryTheory.Adjunction.isGeometricMorphism_diagBiprodAdjunction_rat`, `CategoryTheory.Adjunction.balmerComap_diagBiprodAdjunction_fst_eq_snd`, `CategoryTheory.Adjunction.constUnitFunctor`, `CategoryTheory.Adjunction.not_isTriangulated_constUnitFunctor`, `CategoryTheory.Adjunction.sectLFstAdjunction`, `CategoryTheory.Adjunction.isTriangulated_sectLFstAdjunction`, `CategoryTheory.Adjunction.not_nonempty_monoidal_sectL`: `[Nontrivial]` positive and separation witnesses on `PeriodicVectorCat ℚ`.
- `TauCeti.PointedSSet.reducedFreeSimplicialObj`, `TauCeti.PointedSSet.simplicialModuleToPointedFunctor`, `TauCeti.PointedSSet.reducedFreeIsoSimplicialModuleToPointed`, `TauCeti.PointedSSet.reducedFreeAdjunction`: reduced-free / underlying-pointed simplicial module adjunction.
- `TauCeti.PointedSSet.reducedFreeChainFunctor`, `TauCeti.PointedSSet.doldKanToPointedFunctor`, `TauCeti.PointedSSet.reducedFreeChainAdjunction`: Dold–Kan singular-chain adjunction between pointed simplicial sets and nonnegatively graded chain complexes of `R`-modules.
- `TauCeti.SymmetricSpectrum.eilenbergMacLaneLevelZeroIsoSimplicialModuleToPointed`, `TauCeti.PointedSSet.not_surjective_reducedFreeAdjunction_unit_tensorUnit`, `TauCeti.PointedSSet.not_isIso_reducedFreeAdjunction_unit_tensorUnit`, `TauCeti.PointedSSet.not_surjective_reducedFreeChainAdjunction_unit_tensorUnit`, `TauCeti.PointedSSet.not_isIso_reducedFreeChainAdjunction_unit_tensorUnit`: Eilenberg–MacLane level-`0` comparison and `[Nontrivial]` non-equivalence witnesses over `ℤ`.

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*


### The Equivariant Orthogonal Sphere Spectrum

`PaperLib.AlgebraicTopology.Spectra.Stable.EquivariantSphereSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Stable/EquivariantSphereSpectrum.lean) · 13 public theorems · 13 definitions · 740 lines

Under standard Lean axioms, this module constructs the genuine $G$-equivariant orthogonal sphere spectrum $\mathbb{S}_G$ for an arbitrary group $G$, establishes its categorical fixed-point homeomorphisms and subgroup-restriction isomorphisms, proves that $\mathbb{S}_G$ is not a genuine $G$-$\Omega$-spectrum, and determines the negative stems and canonical degree-$0$ unit class of its categorical fixed-point spectra.

**Main definitions**

- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrum`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrumFixedPointsHomeomorph`
- `PaperLib.AlgebraicTopology.sphereFixedInclusion`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroStageAddEquiv`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroStageGen`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroGen`

**Main results**

- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrum_level_basepoint`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrum_smul`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrum_orthAct_apply`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrumFixedPointsHomeomorph_apply`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrumFixedPointsHomeomorph_symm_apply`
- `PaperLib.AlgebraicTopology.sphereEquivOrthogonalSpectrumFixedPointsHomeomorph_basepoint`
- `PaperLib.AlgebraicTopology.isIso_sphereFixedInclusion`
- `PaperLib.AlgebraicTopology.not_isGenuineOmegaSpectrum_sphereEquiv_of_group`
- `PaperLib.AlgebraicTopology.subsingleton_stableHomotopyGroup_neg_sphereEquiv`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroStageAddEquiv_apply_gen`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroStageGen_ne_zero`
- `PaperLib.AlgebraicTopology.zmultiples_sphereFixedStemZeroStageGen_eq_top`
- `PaperLib.AlgebraicTopology.sphereFixedStemZeroGen_def`
- `PaperLib.AlgebraicTopology.stableHomotopyGroupMap_sphereFixedInclusion_sphereFixedStemZeroGen`

**Sources**: [Lewis, May & Steinberger 1986](https://doi.org/10.1007/bfb0075778), *Equivariant Stable Homotopy Theory*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [Mandell & May 2002](https://openalex.org/W2075488415), *Equivariant Orthogonal Spectra and S-Modules*


### Pointed $G$-Spaces, Genuine $G$-Equivariant Orthogonal Spectra, and HHR Slice Bounds

`PaperLib.AlgebraicTopology.Spectra.Stable.GenuineEquivariantSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Stable/GenuineEquivariantSpectrum.lean) · 14 public theorems · 27 definitions · 1,044 lines

Under standard Lean axioms, this module develops genuine equivariant stable homotopical foundations extending `PaperLib.AlgebraicTopology.Spectra.Stable.OrthogonalGroupAction`, `PaperLib.AlgebraicTopology.Spectra.SequentialSpectrum`, and `PaperLib.AlgebraicTopology.Equivariant.TriangulatedSliceTower`:

1. **Pointed `G`-spaces and loop spaces**: `PaperLib.AlgebraicTopology.BasedGSpace`, morphisms and fixed-point functors `fixedPoints` / `fixedPointsMap`, based loop spaces `loopSpace`, the canonical pointed homeomorphism `(Ω X)^H ≅ Ω(X^H)` (`loopFixedPointsIso`), proper-family singular isotropy loci `properFamilyLocus`, Euclidean sphere loop spaces `basedLoopN` with the identification `basedLoopOneIsoLoopSpace`, and `RO(G)` representation loop spaces `repLoopSpace`.
2. **Genuine `G`-equivariant orthogonal spectra**: `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum` with jointly continuous commuting `O(n)`-actions and `(O(n) × O(m))`-equivariant iterated adjoint structure maps `E_n ⟶ Map_*(S^m, E_{n+m})`, twisted representation evaluation `eval`, representation-indexed adjoint maps `repAdjointStructureMap`, Lewis–May categorical fixed-point spectra `categoricalFixedSpectrumFunctor`, and `RO(G)`-delooping `IsGenuineOmegaSpectrum` implying that every `E^H` is a sequential `Ω`-spectrum.
3. **HHR regular-slice bounds**: Hill–Hopkins–Ravenel regular-slice dimension `k · |H|` (`hhrRegularSliceDim`) for finite groups `G`, subgroup monotonicity `hhrRegularSliceDim_mono_subgroup`, and downward slice propagation `isSliceGE_of_hhrRegularSliceDim` along `CategoryTheory.IsSliceFiltration`.

**Main definitions**

- `PaperLib.AlgebraicTopology.BasedGSpace`, `PaperLib.AlgebraicTopology.BasedGSpace.Hom`, `PaperLib.AlgebraicTopology.BasedGSpace.fixedPoints`, `PaperLib.AlgebraicTopology.BasedGSpace.loopSpace`, `PaperLib.AlgebraicTopology.BasedGSpace.loopFixedPointsIso`, `PaperLib.AlgebraicTopology.BasedGSpace.basedLoopN`, `PaperLib.AlgebraicTopology.BasedGSpace.repLoopSpace`
- `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum`, `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.Hom`, `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.eval`, `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.repAdjointStructureMap`, `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.categoricalFixedSpectrumFunctor`, `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.IsGenuineOmegaSpectrum`
- `PaperLib.AlgebraicTopology.hhrRegularSliceDim`

**Main results**

- `PaperLib.AlgebraicTopology.BasedGSpace.basedLoopOneIsoLoopSpace`, `PaperLib.AlgebraicTopology.BasedGSpace.basedLoopOneIsoLoopSpace_naturality`
- `PaperLib.AlgebraicTopology.BasedGSpace.subsingleton_fixedPoints_top_signReflect`, `PaperLib.AlgebraicTopology.BasedGSpace.nontrivial_fixedPoints_bot_signReflect`
- `PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum` (`isGenuineOmegaSpectrum_iff`, `isOmegaSpectrum_categoricalFixedSpectrum`)
- `PaperLib.AlgebraicTopology.hhrRegularSliceDim_mono_subgroup`, `PaperLib.AlgebraicTopology.isSliceGE_of_hhrRegularSliceDim`

**Sources**: [Lewis, May & Steinberger 1986](https://doi.org/10.1007/bfb0075778), *Equivariant Stable Homotopy Theory*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [Mandell & May 2002](https://openalex.org/W2075488415), *Equivariant Orthogonal Spectra and S-Modules*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### Contractibility Criteria, Pullbacks, and Trivial-Action No-Go Theorems for Genuine `G`-`Ω`-Spectra

`PaperLib.AlgebraicTopology.Spectra.Stable.GenuineOmegaSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Stable/GenuineOmegaSpectrum.lean) · 35 public theorems · 8 definitions · 1,473 lines

Under standard Lean axioms, this module develops positive criteria, canonical constructions, pullback functors, and trivial-action obstruction theorems for genuine `G`-equivariant orthogonal `Ω`-spectra (`PaperLib.AlgebraicTopology.EquivariantOrthogonalSpectrum.IsGenuineOmegaSpectrum`):

1. **Equivariant contractibility criteria**: general criteria deducing `IsGenuineOmegaSpectrum`, contractible fixed-point spaces `(E.eval V)^H`, `(repLoopSpace W (E(V ⊕ W)))^H`, and `(E_n)^H`, trivial fixed-point homotopy groups `π_k((E_n)^H, *)`, and vanishing categorical fixed-point stable homotopy groups `π_*^{st}(E^H) = 0` from contractible fixed-point spaces or levelwise pointed `(G × O(n))`-equivariant nullhomotopies.
2. **Canonical genuine `G`-`Ω`-spectra and pullbacks**: the terminal genuine `G`-`Ω`-spectrum `trivialGenuineOmegaSpectrum`, the representation-twisted nontrivial contractible spectrum `contractibleRepSpectrum U` for any orthogonal `G`-representation `U`, the canonical nontrivial witness `trivialEquivariantContractibleSpectrum`, and restriction `pullbackSpectrum φ E` along any group homomorphism `φ : G →* H` (preserving genuine `Ω`-spectra when `φ` is bijective, and for arbitrary `φ` whenever `E` is equivariantly contractible).
3. **Trivial-action no-go criterion and discrete witnesses**: classification of `O(1)` (`1` or `-1`), general trivial-action obstruction theorem over any group `G` admitting a nontrivial `1`-dimensional orthogonal representation (and in particular a surjective character onto the two-element group), and the nontrivial discrete degree-`0` separation witness `trivialDiscreteZeroSpectrum`.

**Main definitions**

- `PaperLib.AlgebraicTopology.trivialGenuineOmegaSpectrum`
- `PaperLib.AlgebraicTopology.contractibleRepSpectrum`
- `PaperLib.AlgebraicTopology.trivialEquivariantContractibleSpectrum`
- `PaperLib.AlgebraicTopology.pullbackSpectrum`
- `PaperLib.AlgebraicTopology.trivialDiscreteZeroSpectrum`

**Main results**

- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_of_contractibleFixedPoints`
- `PaperLib.AlgebraicTopology.contractibleSpace_eval_fixedPoints_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.contractibleSpace_repLoopSpace_fixedPoints_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.contractibleSpace_level_fixedPoints_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.subsingleton_homotopyGroup_fixedPoints_of_equivariantContractible`
- `subsingleton_stableHomotopyGroup_categoricalFixedSpectrum_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_trivial`
- `PaperLib.AlgebraicTopology.nontrivial_level_contractibleRepSpectrum`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_contractibleRepSpectrum`
- `PaperLib.AlgebraicTopology.nontrivial_level_trivialEquivariantContractibleSpectrum`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_trivialEquivariantContractibleSpectrum`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_pullbackSpectrum_of_isGenuineOmegaSpectrum`
- `PaperLib.AlgebraicTopology.isGenuineOmegaSpectrum_pullbackSpectrum_of_equivariantContractible`
- `PaperLib.AlgebraicTopology.linearIsometryEquiv_finOne_eq_one_or_neg`
- `PaperLib.AlgebraicTopology.not_isGenuineOmegaSpectrum_of_trivialAction`
- `PaperLib.AlgebraicTopology.not_isGenuineOmegaSpectrum_of_trivialAction_sign`
- `PaperLib.AlgebraicTopology.not_isGenuineOmegaSpectrum_trivialDiscrete`
- `PaperLib.AlgebraicTopology.not_isGenuineOmegaSpectrum_trivialDiscrete_of_surj`

**Sources**: [Lewis, May & Steinberger 1986](https://doi.org/10.1007/bfb0075778), *Equivariant Stable Homotopy Theory*; [Mandell & May 2002](https://openalex.org/W2075488415), *Equivariant Orthogonal Spectra and S-Modules*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*


### Orthogonal Group Actions, Block Embeddings, Smash Pairings, and Orthogonal Representations

`PaperLib.AlgebraicTopology.Spectra.Stable.OrthogonalGroupAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/Stable/OrthogonalGroupAction.lean) · 34 public theorems · 16 definitions · 825 lines

Under standard Lean axioms, this module provides foundational `O(n)`-equivariant and topological constructions on Euclidean spaces `EuclideanSpace ℝ (Fin n)`, their one-point compactifications `OnePoint (EuclideanSpace ℝ (Fin n))`, and orthogonal `G`-representations:

1. **Orthogonal matrix actions and linear isometry bridge**: `orthGroupToLinearIsometryEquiv`, `linearIsometryEquivToOrthGroup`, `continuous_orthEuclideanSmul`, `continuous_orthOnePointSmul`, and `exists_norm_gt_of_mem_nhds_infty`.
2. **Block-diagonal embeddings and vector concatenation**: `orthBlockDiag`, `appendEuclidean`, `appendEuclidean_orthBlockDiag`, and `continuous_appendEuclidean`.
3. **Continuous smash pairings on one-point compactifications**: `smashOnePoint`, `continuous_smashOnePoint`, `smashOnePoint_orthBlockDiag`, and `cast_ulift_onePoint_assoc`.
4. **Orthogonal `G`-representations**: `OrthogonalRep` (`add`, `pullback`, `fixedSubmodule`, `fixedDim`, `virtualFixedStem`, `trivial`, `zmod2SignRep`, `zmod8SignRep`).

**Main declarations**

- `PaperLib.AlgebraicTopology.orthGroupToLinearIsometryEquiv`
- `PaperLib.AlgebraicTopology.orthGroupToLinearIsometryEquiv_injective`
- `PaperLib.AlgebraicTopology.linearIsometryEquivToOrthGroup`
- `PaperLib.AlgebraicTopology.orthBlockDiag`
- `PaperLib.AlgebraicTopology.appendEuclidean`
- `PaperLib.AlgebraicTopology.smashOnePoint`
- `PaperLib.AlgebraicTopology.exists_norm_gt_of_mem_nhds_infty`
- `PaperLib.AlgebraicTopology.continuous_orthEuclideanSmul`
- `PaperLib.AlgebraicTopology.continuous_orthOnePointSmul`
- `PaperLib.AlgebraicTopology.continuous_smashOnePoint`
- `PaperLib.AlgebraicTopology.smashOnePoint_orthBlockDiag`
- `PaperLib.AlgebraicTopology.OrthogonalRep`
- `PaperLib.AlgebraicTopology.OrthogonalRep.pullback`
- `PaperLib.AlgebraicTopology.OrthogonalRep.zmod2SignRep`
- `PaperLib.AlgebraicTopology.OrthogonalRep.zmod8SignRep`

**Sources**: [Mandell & May 2002](https://openalex.org/W2075488415), *Equivariant Orthogonal Spectra and S-Modules*


### Stable Homotopy Equivalences of Symmetric Spectra

`PaperLib.AlgebraicTopology.Spectra.StableEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/StableEquivalence.lean) · 43 public theorems · 23 definitions · 1,038 lines

This module develops Hovey–Shipley–Smith stable homotopy equivalences of symmetric spectra (`TauCeti.SymmetricSpectrum.IsStableHomotopyEquivalence` and `stableHomotopyEquivalences`): monoidal isomorphisms for `addBasepoint` and `levelSmash`, the natural mapping-space cotensor adjunction `Fun(A, Map(Z, E)^un) ≅ Map(Z, E^{A₊})^un`, spectrum-level cylinders `A ∧ Δ[1]₊` and cylinder lifting over level trivial fibrations, unconditional cofibrant-object invariance of `Map(q_A, E)^un`, the simplicial mapping-space upgrade to weak homotopy equivalences and Kan–Quillen weak equivalences, two-out-of-three and closure under isomorphisms and level trivial fibrations, and the fundamental stabilization theorem with strict separation from level equivalences.

**Main declarations**

- `TauCeti.PointedSSet.addBasepointProdIso`, `TauCeti.SymmetricSequence.freeZeroTensorIso`, `TauCeti.SymmetricSpectrum.levelSmashAssocIso`: monoidal isomorphisms for `addBasepoint` and associativity of `levelSmash`.
- `TauCeti.SymmetricSpectrum.{mappingSpaceCotensorIso, ihom_map_mappingSpacePre_right_comp_mappingSpaceCotensorIso_hom}`: natural isomorphism `Fun(A, Map(Z, E)^un) ≅ Map(Z, E^{A₊})^un`.
- `TauCeti.SymmetricSpectrum.{levelSmashStdSimplexZeroIso, cylinderIotaZero, cylinderIotaOne, cylinderProj, mappingSpacePreHomotopyOfCylinder, exists_cylinder_homotopy_of_levelTrivialFibrations}`: spectrum cylinders, simplicial homotopies on mapping spaces, and cylinder lifting over level trivial fibrations.
- `TauCeti.SymmetricSpectrum.{exists_homotopy_inverse, isWeakHomotopyEquivalence, weakEquivalence, bijective_mapπ₀}_mappingSpacePre_cofibrantReplacementπ` and `*_map_of_ltf`: unconditional cofibrant-object invariance and level-trivial-fibration homotopy inverses on `Map(-, E)^un`.
- `TauCeti.SymmetricSpectrum.{IsStableHomotopyEquivalence, isStableHomotopyEquivalence_iff, stableHomotopyEquivalences, stableHomotopyEquivalences_iff}`: stable homotopy equivalences.
- `TauCeti.SymmetricSpectrum.{isStableHomotopyEquivalence_iff_isWeakHomotopyEquivalence, weakEquivalence_mappingSpacePre_cofibrantReplacement}`: simplicial mapping-space upgrade.
- `TauCeti.SymmetricSpectrum.{isStableHomotopyEquivalence_iff_of_cofibrant, isStableHomotopyEquivalence_iff_whe_of_cofibrant}`: direct testing on projectively cofibrant objects.
- `TauCeti.SymmetricSpectrum.{isStableHomotopyEquivalence_of_isIso, isStableHomotopyEquivalence_of_levelTrivialFibrations, isStableHomotopyEquivalence_comp, isStableHomotopyEquivalence_of_comp_left, isStableHomotopyEquivalence_of_comp_right, isMultiplicative_stableHomotopyEquivalences, hasTwoOutOfThreeProperty_stableHomotopyEquivalences}`: closure and two-out-of-three properties.
- `TauCeti.SymmetricSpectrum.{isStableHomotopyEquivalence_freeStabilizationMap_addBasepoint, isStableHomotopyEquivalence_freeStabilizationMap_unit, isStableHomotopyEquivalence_and_not_levelEquivalences_zero_unit}`: fundamental stabilization theorem and strict separation from level equivalences.

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### $\mathbb{Z}$-Graded Stable Homotopy Groups, Freudenthal Stabilization, and $H\mathbb{Z}$

`PaperLib.AlgebraicTopology.Spectra.StableHomotopyGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/StableHomotopyGroup.lean) · 86 public theorems · 39 definitions · 1,239 lines

$\mathbb{Z}$-graded stable homotopy groups $\pi_k^{\mathrm{st}}(E)$ of `PaperLib.TopSequentialSpectrum` via `PaperLib.AddCommGroup.StepDirectLimit`, stable $\pi_*$-equivalences, shift/loop natural isomorphisms, Freudenthal stabilization, $\Omega$-spectrum evaluation, the integral Eilenberg–Mac Lane spectrum $H\mathbb{Z}$, and separation witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.TopSequentialSpectrum.stemSpaceStart`, `PaperLib.TopSequentialSpectrum.stemDegOffset`: starting level $n_0(k) = \max(0, 2 - k)$ and degree offset $d_0(k) = \max(0, k - 2)$.
- `PaperLib.TopSequentialSpectrum.basedPiAddHom`, `PaperLib.TopSequentialSpectrum.basedLoopShiftAddEquiv`, `PaperLib.TopSequentialSpectrum.bondingHom`, `PaperLib.TopSequentialSpectrum.stemStageGroup`, `PaperLib.TopSequentialSpectrum.stemBondingHom`, `PaperLib.TopSequentialSpectrum.stableHomotopyGroup`, `PaperLib.TopSequentialSpectrum.stableHomotopyGroupOf`, `PaperLib.TopSequentialSpectrum.stemStageMap`, `PaperLib.TopSequentialSpectrum.stableHomotopyGroupMap`, `PaperLib.TopSequentialSpectrum.stableHomotopyGroupFunctor`: sequential direct-limit stable homotopy groups and induced functorial homomorphisms.
- `PaperLib.TopSequentialSpectrum.stablePiEquivalences`, `PaperLib.TopSequentialSpectrum.IsFreudenthalStabilized`: stable $\pi_*$-equivalences and Freudenthal $N$-stabilization.
- `PaperLib.TopSequentialSpectrum.shiftOneStableHomotopyGroupAddEquiv`, `PaperLib.TopSequentialSpectrum.shiftOneStableHomotopyGroupNatIso`, `PaperLib.TopSequentialSpectrum.loopStableHomotopyGroupAddEquiv`, `PaperLib.TopSequentialSpectrum.loopStableHomotopyGroupNatIso`, `PaperLib.TopSequentialSpectrum.freudenthalStageAddEquiv`, `PaperLib.TopSequentialSpectrum.omegaStageZeroAddEquiv`, `PaperLib.TopSequentialSpectrum.omegaStableHomotopyGroupNatAddTwoAddEquiv`, `PaperLib.TopSequentialSpectrum.omegaStableHomotopyGroupAddEquivOfTwoLe`, `PaperLib.TopSequentialSpectrum.omegaStableHomotopyGroupNegNatAddEquiv`, `PaperLib.TopSequentialSpectrum.positiveOmegaStageOneAddEquiv`, `PaperLib.TopSequentialSpectrum.positiveOmegaStageZeroAddEquiv`: shift, loop, Freudenthal, and $\Omega$-spectrum stage evaluations.
- `PaperLib.TopSequentialSpectrum.intEMSpectrum`, `PaperLib.TopSequentialSpectrum.intEMToUnitIntervalSpectrum`, `PaperLib.TopSequentialSpectrum.constantSphereTwoSpectrum`: concrete $H\mathbb{Z}$ and separation witnesses.

**Main results**

- `PaperLib.TopSequentialSpectrum.stablePiEquivalences_two_out_of_six`, `PaperLib.TopSequentialSpectrum.positiveLevelWeakEquivalences_le_stablePiEquivalences`, `PaperLib.TopSequentialSpectrum.levelWeakEquivalences_le_stablePiEquivalences`, `PaperLib.TopSequentialSpectrum.mem_stablePiEquivalences_stabilizationHom`: closure and two-out-of-six properties of stable $\pi_*$-equivalences and stabilization equivalence.
- `PaperLib.TopSequentialSpectrum.bijective_stableHomotopyGroupOf_of_isFreudenthalStabilized`, `IsOmegaSpectrum.bijective_stableHomotopyGroupOf_zero`, `IsPositiveOmegaSpectrum.bijective_stableHomotopyGroupOf_one`, `IsPositiveOmegaSpectrum.bijective_stableHomotopyGroupOf_zero_of_le_one`: Freudenthal and (positive) $\Omega$-spectrum stage stabilization.
- `PaperLib.TopSequentialSpectrum` concentration for Eilenberg–Mac Lane spectra and $H\mathbb{Z}$: `nonempty_stableHomotopyGroup_zero_addEquiv_of_isEilenbergMacLaneSpace`, `subsingleton_stableHomotopyGroup_of_isEilenbergMacLaneSpace`, `nonempty_stableHomotopyGroup_zero_intEMSpectrum`, `subsingleton_stableHomotopyGroup_intEMSpectrum`.
- `PaperLib.TopSequentialSpectrum` separation and non-stabilization witnesses: `not_mem_stablePiEquivalences_intEMToUnitIntervalSpectrum`, `mem_stablePiEquivalences_stabilizationHom_boolZeroUnitIntervalSpectrum`, `not_mem_levelWeakEquivalences_stabilizationHom_boolZeroUnitIntervalSpectrum`, `not_isFreudenthalStabilized_constantSphereTwoSpectrum`.

**Sources**: [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; Hatcher 2002, *Algebraic topology*; [Switzer 1975](https://doi.org/10.1007/978-3-642-61923-6), *Algebraic Topology — Homotopy and Homology*; [Freudenthal 1938](https://openalex.org/W2235676091), *Über die Klassen der Sphärenabbildungen I. Große Dimensionen*


### Level-Fibrant Symmetric Spectra and Simplicial $\Omega$-Spectra

`PaperLib.AlgebraicTopology.Spectra.SymmetricLevelFibrant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Spectra/SymmetricLevelFibrant.lean) · 23 public theorems · 10 definitions · 765 lines

Point-set fibrancy predicates, simplicial and positive simplicial $\Omega$-spectrum variants, bridging from canonical `IsOmegaSpectrum`, closure under terminal objects and binary products, levelwise equivalence closure, and the level-zero sphere truncation separating positive simplicial $\Omega$-spectra from simplicial and Kan-homotopy $\Omega$-spectra in `TauCeti.SymmetricSpectrum`.

**Main definitions**

- `PaperLib.SymmetricSpectrum.IsSimplicialOmegaSpectrum`, `PaperLib.SymmetricSpectrum.IsPositiveSimplicialOmegaSpectrum`: simplicial and positive simplicial $\Omega$-spectrum predicates extending `IsLevelFibrant`.
- `PaperLib.SymmetricSpectrum.levelKanHomotopyEquivalences`: levelwise Kan-homotopy equivalences of symmetric spectra.
- `PaperLib.SymmetricSpectrum.levelZeroSphereSpectrum`, `PaperLib.SymmetricSpectrum.evaluationZeroLevelZeroSphereSpectrumIso`: level-zero sphere truncation spectrum and its level-`0` identification with $S^0$.

**Main results**

- `PaperLib.SymmetricSpectrum.isSimplicialOmegaSpectrum_iff`, `PaperLib.SymmetricSpectrum.isPositiveSimplicialOmegaSpectrum_iff`, `PaperLib.SymmetricSpectrum.IsSimplicialOmegaSpectrum.toIsPositiveSimplicialOmegaSpectrum`, `PaperLib.SymmetricSpectrum.IsOmegaSpectrum.toIsSimplicialOmegaSpectrum`: characterizations and implications among $\Omega$-spectrum variants.
- `PaperLib.SymmetricSpectrum.isSimplicialOmegaSpectrum_iff_of_levelTrivialFibration`, `PaperLib.SymmetricSpectrum.isPositiveSimplicialOmegaSpectrum_iff_of_levelTrivialFibration`, `PaperLib.SymmetricSpectrum.isOmegaSpectrum_iff_of_levelTrivialFibration`, `PaperLib.SymmetricSpectrum.isSimplicialOmegaSpectrum_iff_of_iso`, `PaperLib.SymmetricSpectrum.isPositiveSimplicialOmegaSpectrum_iff_of_iso`: transfer across level trivial fibrations and isomorphisms (proved under standard Lean axioms).
- `PaperLib.SymmetricSpectrum.isSimplicialOmegaSpectrum_of_isTerminal`, `PaperLib.SymmetricSpectrum.isPositiveSimplicialOmegaSpectrum_of_isTerminal`, `PaperLib.SymmetricSpectrum.isOmegaSpectrum_of_isTerminal`, `PaperLib.SymmetricSpectrum.instIsSimplicialOmegaSpectrumTerminal`, `PaperLib.SymmetricSpectrum.instIsOmegaSpectrumTerminal`, `PaperLib.SymmetricSpectrum.kanComplex_loops_evaluation_obj`, `PaperLib.SymmetricSpectrum.instIsLevelFibrantProd`, `PaperLib.SymmetricSpectrum.instIsOmegaSpectrumProd`: closure under terminal objects, loop spaces, and binary products.
- `PaperLib.SymmetricSpectrum.levelKanHomotopyEquivalences_iff`, `PaperLib.SymmetricSpectrum.levelEquivalences_isomorphisms_le`, `PaperLib.SymmetricSpectrum.levelEquivalences_two_out_of_six`, `PaperLib.SymmetricSpectrum.instIsMultiplicativeLevelKanHomotopyEquivalences`, `PaperLib.SymmetricSpectrum.instHasTwoOutOfThreePropertyLevelKanHomotopyEquivalences`, `PaperLib.SymmetricSpectrum.instIsStableUnderRetractsLevelKanHomotopyEquivalences`, `PaperLib.SymmetricSpectrum.levelKanHomotopyEquivalences_isomorphisms_le`, `PaperLib.SymmetricSpectrum.levelKanHomotopyEquivalences_two_out_of_six`: closure and two-out-of-six properties.
- `PaperLib.SymmetricSpectrum.smashPowUnitIso_hom_comp_sphereToUnit_app_zero`, `PaperLib.SymmetricSpectrum.isIso_levelZeroSphereSpectrum_smashPowAdjointStructureMap_succ`, `PaperLib.SymmetricSpectrum.instIsPositiveSimplicialOmegaSpectrumLevelZeroSphereSpectrum`, `PaperLib.SymmetricSpectrum.not_isSimplicialOmegaSpectrum_levelZeroSphereSpectrum`, `PaperLib.SymmetricSpectrum.not_isOmegaSpectrum_levelZeroSphereSpectrum`, `PaperLib.SymmetricSpectrum.not_isPositiveSimplicialOmegaSpectrum_sphere`, `PaperLib.SymmetricSpectrum.not_levelEquivalences_terminalFrom_levelZeroSphereSpectrum`, `PaperLib.SymmetricSpectrum.not_levelKanHomotopyEquivalences_terminalFrom_levelZeroSphereSpectrum` : positive $\Omega$-spectrum and non-$\Omega$-spectrum separation witnesses.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*; [Mandell, May, Schwede & Shipley 2001](https://doi.org/10.1112/s0024611501012692), *Model Categories of Diagram Spectra*


