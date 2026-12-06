# Analytic Space

Area `PaperLib.AlgebraicGeometry.AnalyticSpace` of DeepMind's PaperLib: 6 modules, 170 public theorems, 116 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticSpaces` | 51 | Complex Analytic Spaces, Subspaces, and the Universal Property of `ℂⁿ` |
| `AnalyticZariski` | 14 | Analytic Subsets and the Analytic Zariski Topology on Complex Analytic Spaces |
| `CoherenceTransfer` | 15 | Coherence and Oka-Coherence Transfer on Locally Ringed Spaces |
| `CoherentSheaves` | 13 | Coherent Sheaves, Weak Serre Closure, and Abelianity |
| `LocalModels` | 53 | Ideal Sheaves on Locally Ringed Spaces and Local Analytic Model Spaces |
| `RegularityLoci` | 24 | Regularity, Normality, and Reducedness Loci of Complex Analytic Spaces |

### Complex Analytic Spaces, Subspaces, and the Universal Property of `ℂⁿ`

`PaperLib.AlgebraicGeometry.AnalyticSpace.AnalyticSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/AnalyticSpaces.lean) · 51 public theorems · 40 definitions · 1,481 lines

This module defines general complex analytic spaces (`ComplexAnalyticSpace`) as locally ringed spaces over `Spec ℂ` locally isomorphic to local analytic model spaces in `ℂⁿ`, constructs their category, canonical `ℂ`-algebra structure, chart-independent residue-field identification `κ(x) ≃+* ℂ`, open and closed analytic subspaces, the full faithful embedding of boundaryless finite-dimensional complex manifolds, stalk Noetherianity, and the universal property of `ℂⁿ` under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.IsComplexAnalytic`, `AlgebraicGeometry.ComplexAnalyticSpace`: complex analytic spaces and their category.
- `AlgebraicGeometry.ComplexAnalyticSpace.residueFieldEquivComplex`, `stalkEval`, `evalAt`: intrinsic `ℂ`-residue field isomorphism and point evaluation.
- `AlgebraicGeometry.ComplexAnalyticSpace.restrictOpen`, `AlgebraicGeometry.LocallyRingedSpace.IdealSheaf.IsLocallyFinitelyGenerated`, `AlgebraicGeometry.ComplexAnalyticSpace.closedSubspace`: open and closed analytic subspaces.
- `AlgebraicGeometry.ComplexAnalyticSpace.ofManifold`, `ofManifoldHomEquiv`, `affineSpaceHomEquivSections`, `affineSpaceUniversalEquiv`: manifold embedding and universal property of `ℂⁿ`.

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*


### Analytic Subsets and the Analytic Zariski Topology on Complex Analytic Spaces

`PaperLib.AlgebraicGeometry.AnalyticSpace.AnalyticZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/AnalyticZariski.lean) · 14 public theorems · 2 definitions · 235 lines

This module defines analytic subsets (`IsAnalyticSubset`) of a complex analytic space, establishes their closedness and stability under finite unions, finite intersections, and holomorphic preimages under standard Lean axioms, and constructs the analytic Zariski topology (`analyticZariskiTopology`) together with strict coarseness relative to the Euclidean topology on `ℂ`.

**Main declarations**

- `AlgebraicGeometry.ComplexAnalyticSpace.IsAnalyticSubset`, `isAnalyticSubset_empty`, `isAnalyticSubset_univ`, `IsAnalyticSubset.isClosed`, `IsAnalyticSubset.inter`, `IsAnalyticSubset.union`, `IsAnalyticSubset.preimage`: analytic subsets and closure operations.
- `AlgebraicGeometry.ComplexAnalyticSpace.analyticZariskiTopology`, `IsAnalyticSubset.isClosed_analyticZariskiTopology`, `le_analyticZariskiTopology`, `continuous_analyticZariskiTopology`: analytic Zariski topology and functoriality.
- `AlgebraicGeometry.ComplexAnalyticSpace.not_isOpen_analyticZariskiTopology_unitBall`, `carrier_lt_analyticZariskiTopology_complex`: strict coarseness on `ℂ^an`.

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*


### Coherence and Oka-Coherence Transfer on Locally Ringed Spaces

`PaperLib.AlgebraicGeometry.AnalyticSpace.CoherenceTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/CoherenceTransfer.lean) · 15 public theorems · 19 definitions · 1,126 lines

This module establishes the general invariance and descent properties of coherent `𝒪_Z`-modules (`PaperLib.AlgebraicGeometry.LocallyRingedSpace.Modules.IsCoherent`) and Oka-coherent locally ringed spaces (`PaperLib.AlgebraicGeometry.LocallyRingedSpace.IsOkaCoherent`) under standard Lean axioms:

- Module pullback `f.pullbackModule` along any morphism of locally ringed spaces `f : Y ⟶ Z` and its adjunction `f.pullbackModule ⊣ f.pushforwardModule`.
- Open-immersion restriction `M.restrict j` along `j : Y ⟶ Z`, preserving freeness, `SheafOfModules.IsFiniteType`, and `PaperLib.AlgebraicGeometry.LocallyRingedSpace.Modules.IsCoherent`, and compatible with identity, composition, and `inv f` for isomorphisms.
- Invariance of `IsCoherent` and `IsOkaCoherent` under isomorphisms and open-cover descent (`⨆ i, U i = ⊤`).

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.Hom.pullbackModule`, `AlgebraicGeometry.LocallyRingedSpace.Hom.pullbackPushforwardAdjunction`: module pullback and adjunction on locally ringed spaces.
- `AlgebraicGeometry.LocallyRingedSpace.Modules.restrictFunctor`, `restrict`, `restrictAdjunction`, `restrictFunctorIsoPullback`, `restrictUnitIso`: open-immersion module restriction and identification with pullback.
- `AlgebraicGeometry.LocallyRingedSpace.Modules.instIsCoherentRestrict`, `IsCoherent.of_lrsIso`, `isCoherent_restrict_iff_of_isIso`, `IsCoherent.pushforward_of_isIso`, `IsCoherent.of_iSup_eq_top`, `isCoherent_iff_of_iSup_eq_top`: invariance and open-cover descent for coherence.
- `AlgebraicGeometry.LocallyRingedSpace.IsOkaCoherent.restrict`, `of_iso`, `iff_of_iso`, `of_iSup_eq_top`, `iff_of_iSup_eq_top`: invariance and open-cover descent for Oka coherence.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Oka 1950](https://doi.org/10.24033/bsmf.1408), *Sur les fonctions analytiques de plusieurs variables. VII. Sur quelques notions arithmétiques*


### Coherent Sheaves, Weak Serre Closure, and Abelianity

`PaperLib.AlgebraicGeometry.AnalyticSpace.CoherentSheaves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/CoherentSheaves.lean) · 13 public theorems · 3 definitions · 1,393 lines

This module develops the abelian theory of coherent sheaves of `𝒪_Z`-modules on a general locally ringed space `Z : LocallyRingedSpace.{u}` under standard Lean axioms:

- **Stalkwise exactness criteria and finite-type descent**: `epi_of_surjective_moduleStalkMap`, `epi_iff_surjective_moduleStalkMap`, `mono_of_injective_moduleStalkMap`, `mono_iff_injective_moduleStalkMap`, `isFiniteType_of_iSup_eq_top`, `isFiniteType_of_epi`, and `IsCoherent.of_mono_of_isFiniteType`.
- **Weak Serre closure of `Coh(Z)`**: for any `Z : LocallyRingedSpace.{u}`, `PaperLib.AlgebraicGeometry.LocallyRingedSpace.Modules.isCoherent Z` is closed under kernels (`IsCoherent.kernel`, `instIsCoherentKernel`, `instIsClosedUnderKernelsIsCoherent`), cokernels (`isCoherent_cokernel_of_isFiniteType`, `instIsCoherentCokernel`, `instIsClosedUnderCokernelsIsCoherent`), images (`instIsCoherentImage`), finite products and biproducts (`instIsClosedUnderBinaryProductsIsCoherent`, `instIsClosedUnderFiniteProductsIsCoherent`, `instIsCoherentBiprod`), and short exact sequences (`isFiniteType_X₂_of_shortExact`, `isCoherent_X₂_of_shortExact`, `isCoherent_X₁_of_shortExact`, `isCoherent_X₃_of_shortExact`, `instIsClosedUnderExtensionsIsCoherent`), forming a weak Serre class (`instIsWeakSerreClassIsCoherent`).
- **Abelianity of `CoherentSheaf Z`**: `PaperLib.AlgebraicGeometry.LocallyRingedSpace.CoherentSheaf Z` is an abelian category (`LocallyRingedSpace.CoherentSheaf.abelian`) whose inclusion into `Z.Modules` preserves finite limits and finite colimits (`LocallyRingedSpace.CoherentSheaf.preservesFiniteLimits_ι`, `LocallyRingedSpace.CoherentSheaf.preservesFiniteColimits_ι`).

**Public declarations** (extracted from source; the module docstring lists none)

`epi_of_surjective_moduleStalkMap`, `epi_iff_surjective_moduleStalkMap`, `mono_of_injective_moduleStalkMap`, `mono_iff_injective_moduleStalkMap`, `isFiniteType_of_iSup_eq_top`, `isFiniteType_of_epi`, `IsCoherent.of_mono_of_isFiniteType`, `isCoherent_cokernel_of_isFiniteType`, `IsCoherent.kernel`, `isFiniteType_X₂_of_shortExact`, `isCoherent_X₂_of_shortExact`, `isCoherent_X₁_of_shortExact`, `isCoherent_X₃_of_shortExact`

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Ideal Sheaves on Locally Ringed Spaces and Local Analytic Model Spaces

`PaperLib.AlgebraicGeometry.AnalyticSpace.LocalModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/LocalModels.lean) · 53 public theorems · 45 definitions · 1,050 lines

This module develops ideal sheaves and closed subspaces of locally ringed spaces over `CommRingCat`, specializes to ideal sheaves generated by global sections, and constructs local analytic model spaces `(V(f₁, …, fₘ), 𝒪_U / (f₁, …, fₘ))` on open subsets `U ⊆ ℂⁿ` under standard Lean axioms, together with affine polynomial comparisons over `Spec ℂ` and concrete witnesses (`openDomain`, non-reduced `fatPoint`, and `planeNode`).

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.IdealSheaf`: ideal subsheaf of `𝒪_X` (`stalkIdeal`, `CompleteLattice`, `support`, `subspace`, `subspaceι`, `ofSections`).
- `AlgebraicGeometry.LocalModelSpace`: local analytic model space in `ℂⁿ` (`toLocallyRingedSpace`, `ambientι`, `toSpecComplex`, `ofMvPolynomials`, `toSpecQuotient`, `openDomain`, `fatPoint`, `planeNode`).

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*


### Regularity, Normality, and Reducedness Loci of Complex Analytic Spaces

`PaperLib.AlgebraicGeometry.AnalyticSpace.RegularityLoci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticSpace/RegularityLoci.lean) · 24 public theorems · 7 definitions · 273 lines

This module defines the reduced, normal, regular, and singular loci of a complex analytic space (`reducedLocus`, `normalLocus`, `regularLocus`, `singularLocus`), proves the strict inclusions `regularLocus ⊆ normalLocus ⊆ reducedLocus` under standard Lean axioms, establishes stalk regularity for complex manifolds (`isRegularLocalRing_stalk_ofManifold`), and exhibits separation witnesses on `fatPoint` and `planeNode`.

**Main declarations**

- `AlgebraicGeometry.ComplexAnalyticSpace.reducedLocus`, `IsReducedSpace`, `normalLocus`, `IsNormalSpace`, `regularLocus`, `IsSmoothSpace`, `singularLocus`: point regularity loci.
- `AlgebraicGeometry.ComplexAnalyticSpace.regularLocus_subset_normalLocus`, `normalLocus_subset_reducedLocus`: inclusions among regular, normal, and reduced loci.
- `AlgebraicGeometry.ComplexAnalyticSpace.isRegularLocalRing_stalk_ofManifold`, `regularLocus_ofManifold`, `singularLocus_ofManifold`: smoothness of complex manifolds.
- `AlgebraicGeometry.ComplexAnalyticSpace.reducedLocus_fatPoint`, `not_isReducedSpace_fatPoint`, `mem_singularLocus_planeNodeOrigin`, `mem_regularLocus_planeNodeSmoothPt`, `normalLocus_ssubset_reducedLocus_planeNode`: non-degenerate separation witnesses.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


