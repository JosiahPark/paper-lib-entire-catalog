# Pre Tannakian

Area `PaperLib.CategoryTheory.PreTannakian` of DeepMind's PaperLib: 7 modules, 203 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 54 | Pre-Tannakian and Tannakian Categories, Scalar Dimension, and Fiber Functors |
| `CommFrobeniusAlg` | 32 | Commutative Special Frobenius Algebras in Symmetric Monoidal Categories |
| `ExteriorPower` | 69 | Categorical Exterior Powers and Normalized Antisymmetrizers |
| `HopfGelfand` | 1 | Hopf–Gelfand Theorem for Commutative Special Frobenius Algebras |
| `HopfGroupPartition` | 8 | Orthogonal Hopf Group Partitions and Constant-Group Comodule Equivalence |
| `SuperVec` | 10 | Super-Vector Spaces as a Pre-Tannakian Sharpness Witness |
| `TraceAdditivity` | 29 | Simplicity of the Tensor Unit and Exact Additivity of Categorical Traces |

### Pre-Tannakian and Tannakian Categories, Scalar Dimension, and Fiber Functors

`PaperLib.CategoryTheory.PreTannakian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/Basic.lean) · 54 public theorems · 12 definitions · 1,081 lines

Over a field `k`, a *pre-Tannakian category* (or *symmetric tensor category* in the sense of Deligne and Etingof--Gelaki--Nikshych--Ostrik) is an abelian, `k`-linear, symmetric rigid monoidal category `C` with `k`-bilinear tensor product such that the canonical `k`-algebra homomorphism `algebraMap k (End (𝟙_ C))` is bijective and every object of `C` has finite length (`IsArtinianObject` and `IsNoetherianObject`). A *fiber functor* on `C` over `k` is an exact, faithful, `k`-linear braided strong monoidal functor `C ⥤ FGModuleCat k`, and `C` is *Tannakian* (neutral over `k`) when it is pre-Tannakian and admits a fiber functor over `k`.

**Main declarations**

- `CategoryTheory.isNoetherianObject_of_preservesMono_of_reflectsIsomorphisms`, `CategoryTheory.isArtinianObject_of_preservesMono_of_reflectsIsomorphisms`, `CategoryTheory.isNoetherianObject_of_faithful_of_preservesFiniteLimits`, `CategoryTheory.isArtinianObject_of_faithful_of_preservesFiniteLimits`: subobject chain-condition descent.
- `CategoryTheory.IsPreTannakian`: `Prop`-valued mixin class for pre-Tannakian categories over `k`, with unit endomorphism `k`-algebra equivalence `CategoryTheory.IsPreTannakian.unitEndAlgEquiv` and scalar dimension `CategoryTheory.IsPreTannakian.scalarDim` (including `CategoryTheory.IsPreTannakian.map_scalarDim` and `CategoryTheory.IsPreTannakian.scalarDim_shortExact`).
- `CategoryTheory.FiberFunctor`, `CategoryTheory.IsTannakian`: exact faithful `k`-linear braided strong monoidal fiber functors into `FGModuleCat k` and neutral Tannakian categories over `k`.
- `CategoryTheory.faithful_of_exact_monoidal`, `CategoryTheory.FiberFunctor.ofExact`, `CategoryTheory.FiberFunctor.ofPreTannakian`, `CategoryTheory.not_nonempty_abelian_of_map_isZero`: automatic faithfulness of exact monoidal functors and characteristic-zero obstruction to abelianness.
- `FGModuleCat.instIsPreTannakian`, `FGModuleCat.idFiberFunctor`, `FGModuleCat.isTannakian`, `FGModuleCat.scalarDim_eq_finrank`, `FDRep.instIsPreTannakian`, `FDRep.forgetFiberFunctor`, `FDRep.isTannakian`, `FDRep.scalarDim_eq_finrank`, `TauCeti.FGComoduleCat.instMonoidalPreadditive`, `TauCeti.FGComoduleCat.instMonoidalLinear`, `TauCeti.FGComoduleCat.forgetToFGModuleCat`, `TauCeti.FGComoduleCat.instIsPreTannakian`, `TauCeti.FGComoduleCat.forgetFiberFunctor`, `TauCeti.FGComoduleCat.isTannakian`, `TauCeti.FGComoduleCat.scalarDim_eq_finrank`: canonical Tannakian categories and vector-space rank formulas.

**Literature-linked results**

- *theorem, exact match* — Simplicity of the monoidal unit in a pre-Tannakian category and Tannakian structure of finite-dimensional k-vector spaces with categorical dimension equal to vector-space dimension. (3 declarations; Deligne 2007; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Commutative Special Frobenius Algebras in Symmetric Monoidal Categories

`PaperLib.CategoryTheory.PreTannakian.CommFrobeniusAlg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/CommFrobeniusAlg.lean) · 32 public theorems · 22 definitions · 1,330 lines

This module defines commutative (special) Frobenius algebras inside symmetric monoidal categories, establishes their pushforward, transport, and reflection/pullback along braided strong monoidal functors, and constructs the canonical permutation coordinate Frobenius algebra `k^S` in `FDRep k (Equiv.Perm S)` together with its functoriality under bijections `T ≃ S`.

**Main declarations**

- `CategoryTheory.CommFrobeniusAlg`: commutative Frobenius algebra in a symmetric monoidal category.
- `CategoryTheory.CommFrobeniusAlg.IsSpecial`, `IsHom`, `IsIso`: special (normalized separable) condition and morphisms/isomorphisms of commutative Frobenius algebras.
- `CategoryTheory.CommFrobeniusAlg.transport`, `map`, `reflectOfFullFaithful`, `pullbackOfFullFaithful`: transport along isomorphisms, pushforward along braided strong monoidal functors, and pullback along fully faithful braided strong monoidal functors.
- `FDRep.permFrobeniusAlg`, `FDRep.isSpecial_permFrobeniusAlg`: the canonical commutative special permutation coordinate Frobenius algebra on `S → k` in `FDRep k (Equiv.Perm S)`.
- `FDRep.permTransportFunctor`, `FDRep.permTransportIso`, `FDRep.isIso_permTransportIso`: transport of the permutation Frobenius algebra along a bijection `e : T ≃ S`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A survey of graphical languages for monoidal categories*


### Categorical Exterior Powers and Normalized Antisymmetrizers

`PaperLib.CategoryTheory.PreTannakian.ExteriorPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/ExteriorPower.lean) · 69 public theorems · 16 definitions · 1,196 lines

Over a field `k` of characteristic zero, every object `X` of a `k`-linear symmetric monoidal abelian category `C` admits categorical exterior powers $\Lambda^N X$ defined as the categorical images of the normalized alternating projectors

**Main declarations**

- `CategoryTheory.Functor.Monoidal.mapTensorPowIso`: canonical isomorphism `F.obj (TauCeti.tensorPow X N) ≅ TauCeti.tensorPow (F.obj X) N` for a strong monoidal functor `F`, intertwining `TauCeti.tensorPowMap` and (when `F` is braided) `TauCeti.tensorPowPerm`.
- `CategoryTheory.antisymmetrizerLinear`: normalized alternating idempotent projector on `TauCeti.tensorPow X N` over a characteristic-zero field `k`, with equivariance `CategoryTheory.tensorPowPerm_comp_antisymmetrizerLinear`, `CategoryTheory.antisymmetrizerLinear_comp_tensorPowPerm`, idempotence `CategoryTheory.antisymmetrizerLinear_idem`, and braided monoidal functor transport `CategoryTheory.map_antisymmetrizerLinear`.
- `CategoryTheory.exteriorPowerObj`: the categorical exterior power `Limits.image (antisymmetrizerLinear k X N)` in a `k`-linear symmetric monoidal abelian category, with canonical split factors `CategoryTheory.exteriorPowerObjι` and `CategoryTheory.exteriorPowerObjπ`, functoriality `CategoryTheory.exteriorPowerObjMap` and `CategoryTheory.exteriorPowerObjMapIso`, base-degree isomorphisms `CategoryTheory.exteriorPowerObjZeroIso` and `CategoryTheory.exteriorPowerObjOneIso`, and functor preservation `CategoryTheory.mapExteriorPowerObjIso`.
- `CategoryTheory.isZero_exteriorPowerObj_iff`, `CategoryTheory.isZero_exteriorPowerObj_of_le`, `CategoryTheory.isZero_exteriorPowerObj_map`, `CategoryTheory.isZero_exteriorPowerObj_map_iff`: characterization, degreewise monotonicity, functorial preservation, and faithful reflection of vanishing of categorical exterior powers.
- `FGModuleCat.isZero_exteriorPowerObj_iff`, `FDRep.isZero_exteriorPowerObj_iff`, `TauCeti.FGComoduleCat.isZero_exteriorPowerObj_iff`: concrete rank characterizations `IsZero (exteriorPowerObj k V N) ↔ Module.finrank k V < N` for finite-dimensional vector spaces, monoid/group representations, and comodules over commutative bialgebras.

**Literature-linked results**

- *theorem, close match* — Preservation of normalized antisymmetrizers under braided k-linear monoidal functors and upward propagation of exterior-power vanishing Λ^N X = 0. (3 declarations; Deligne 2002; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Hopf–Gelfand Theorem for Commutative Special Frobenius Algebras

`PaperLib.CategoryTheory.PreTannakian.HopfGelfand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/HopfGelfand.lean) · 1 public theorems · 8 definitions · 964 lines

Let `k` be an algebraically closed field and `H` a commutative Hopf `k`-algebra. Any commutative special Frobenius algebra `A` in `TauCeti.FGComoduleCat k H` splits as a finite-dimensional étale `k`-algebra `A ≃ₐ[k] (S → k)` for a finite set `S` (the maximal spectrum of `A`), and the right `H`-coaction on `A` produces an orthogonal Hopf group partition `P : CategoryTheory.OrthogonalHopfGroupPartition k H (Equiv.Perm S)` such that `P.toFGComoduleCat` maps the permutation coordinate Frobenius algebra `FDRep.permFrobeniusAlg k S` isomorphically onto `A`.

**Main declarations**

- `CategoryTheory.exists_orthogonalHopfGroupPartition_of_commFrobeniusAlg`: the Hopf–Gelfand theorem for commutative special Frobenius algebras in `TauCeti.FGComoduleCat k H` over an algebraically closed field `k`, indexed by `Fin (Module.finrank k A)`.

**Literature-linked results**

- *theorem, close match* — Any commutative special Frobenius algebra in FGComoduleCat k H over an algebraically closed field splits as k^S with an equivariant Perm(S) orthogonal idempotent partition in H. (1 declaration; Waterhouse 1979; Deligne & Milne 1982)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Orthogonal Hopf Group Partitions and Constant-Group Comodule Equivalence

`PaperLib.CategoryTheory.PreTannakian.HopfGroupPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/HopfGroupPartition.lean) · 8 public theorems · 11 definitions · 639 lines

This module introduces orthogonal Hopf group partitions of commutative Hopf algebras together with their exact `k`-linear braided strong monoidal functors `FDRep k G ⥤ TauCeti.FGComoduleCat k H`, and proves the unconditional symmetric monoidal equivalence `FDRep k G ≌ TauCeti.FGComoduleCat k (TauCeti.ConstantGroup.coordinateRing k G)` for every finite group `G`.

**Main declarations**

- `CategoryTheory.OrthogonalHopfGroupPartition`: an orthogonal family `{p_g}_{g ∈ G}` of idempotents in a commutative Hopf `k`-algebra `H` summing to `1` and transforming under `Δ`, `ε`, and `S` like the indicator functions of a finite group `G`.
- `CategoryTheory.OrthogonalHopfGroupPartition.comapOfInjective`: restriction along an injective group homomorphism `ι : K →* G` whose image contains the support of `P`.
- `CategoryTheory.OrthogonalHopfGroupPartition.toFGComoduleCat`: the exact `k`-linear braided strong monoidal functor `FDRep k G ⥤ TauCeti.FGComoduleCat k H`.
- `CategoryTheory.ConstantGroup.deltaPartition`, `CategoryTheory.ConstantGroup.fdRepEquivFGComoduleCat`, `CategoryTheory.ConstantGroup.finiteType_coordinateRing`: unconditional `k`-linear braided strong monoidal equivalence `FDRep k G ≌ TauCeti.FGComoduleCat k (coordinateRing k G)` and finite-type property of `coordinateRing k G`.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Super-Vector Spaces as a Pre-Tannakian Sharpness Witness

`PaperLib.CategoryTheory.PreTannakian.SuperVec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/SuperVec.lean) · 10 public theorems · 15 definitions · 845 lines

Over a field `k` in which `2` is invertible (in particular, any field of characteristic zero), the category `SuperVecCat k` of finite-dimensional `ℤ/2ℤ`-graded vector spaces with the Koszul signed symmetric braiding is realized canonically by wrapping finite-dimensional representations `FDRep k (Multiplicative (ZMod 2))` and twisting the symmetric braiding by the central parity involution `Multiplicative.ofAdd (1 : ZMod 2)`.

**Main declarations**

- `CategoryTheory.SuperVecCat`: canonical category of finite-dimensional super-vector spaces over `k`, wrapping `FDRep k (Multiplicative (ZMod 2))` with the Koszul signed symmetric braiding.
- `CategoryTheory.SuperVecCat.instIsPreTannakian`: pre-Tannakian structure on `SuperVecCat k` whenever `Invertible (2 : k)`.
- `CategoryTheory.SuperVecCat.oddLine`: the odd one-dimensional super-line `k^{0|1}` in `SuperVecCat k`.
- `CategoryTheory.SuperVecCat.braiding_oddLine_eq_neg_id`, `CategoryTheory.SuperVecCat.quantumDim_oddLine`, `CategoryTheory.SuperVecCat.scalarDim_oddLine`: Koszul braiding `-𝟙`, quantum dimension `(-1 : k) • 𝟙`, and scalar dimension `-1` of `oddLine k`.
- `CategoryTheory.SuperVecCat.tensorPowPerm_oddLine`, `CategoryTheory.SuperVecCat.antisymmetrizerLinear_oddLine`, `CategoryTheory.SuperVecCat.not_isZero_exteriorPowerObj_oddLine`: every permutation acts on `(oddLine k)^{\otimes N}` by its sign, every antisymmetrizer is the identity, and no exterior power of `oddLine k` vanishes.
- `CategoryTheory.SuperVecCat.scalarDim_oddLine_ne_natCast`, `CategoryTheory.SuperVecCat.not_exists_comodule_realization_oddLine`: in characteristic zero, `oddLine k` has scalar dimension outside `ℕ` and cannot be realized via any `k`-linear braided strong monoidal functor `TauCeti.FGComoduleCat k H ⥤ SuperVecCat k`.

**Literature-linked results**

- *theorem, exact match* — The odd line in SuperVec_k has categorical dimension -1 and non-zero exterior powers Λ^N(k^{0|1}) ≠ 0 for all N, obstructing neutral Tannakian fiber functors. (3 declarations; Deligne 2007; Deligne 2002; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Simplicity of the Tensor Unit and Exact Additivity of Categorical Traces

`PaperLib.CategoryTheory.PreTannakian.TraceAdditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/PreTannakian/TraceAdditivity.lean) · 29 public theorems · 1 definitions · 739 lines

In a rigid monoidal abelian category `C` whose tensor product is additive in each variable, left and right tensoring preserve all limits, colimits, and short exact sequences, and right-dualization carries short exact sequences contravariantly to short exact sequences. Building on these exactness properties, this file proves two foundational theorems of Deligne for rigid monoidal abelian categories:

1. **Splitting of unit subobjects and simplicity of the monoidal unit**: every monomorphism `i : U ⟶ 𝟙_ C` into the monoidal unit satisfies `IsIso (i ≫ iᘁ)` and is therefore a split monomorphism; when `C` is `k`-linear over a field `k` and `algebraMap k (End (𝟙_ C))` is bijective, `𝟙_ C` is automatically simple and `X ⊗ Y` is nonzero whenever `X` and `Y` are nonzero.
2. **Exact additivity of categorical traces and dimensions**: in a pivotal (respectively spherical, respectively symmetric) rigid monoidal abelian category, the right and left categorical traces (and hence the pivotal, spherical, and symmetric quantum dimensions) are additive across any short exact sequence `0 ⟶ X ⟶ Y ⟶ Z ⟶ 0` equipped with compatible endomorphisms, proved via Deligne's intermediate kernel filtration on `Y ⊗ Yᘁ` without assuming projectivity of `𝟙_ C`.

**Main declarations**

- `CategoryTheory.epi_whiskerLeft`, `CategoryTheory.epi_whiskerRight`: whiskering preserves epimorphisms whenever the corresponding tensoring functor preserves epimorphisms.
- `CategoryTheory.preservesLimits_tensorLeft`, `CategoryTheory.preservesColimits_tensorLeft`, `CategoryTheory.preservesFiniteLimits_tensorLeft`, `CategoryTheory.preservesFiniteColimits_tensorLeft`, `CategoryTheory.preservesLimits_tensorRight`, `CategoryTheory.preservesColimits_tensorRight`, `CategoryTheory.preservesFiniteLimits_tensorRight`, `CategoryTheory.preservesFiniteColimits_tensorRight`: left and right tensoring in a rigid monoidal category preserve all limits and colimits.
- `CategoryTheory.ShortComplex.ShortExact.map_tensorLeft`, `CategoryTheory.ShortComplex.ShortExact.map_tensorRight`: left and right tensoring in a rigid monoidal abelian category preserve short exact sequences.
- `CategoryTheory.ShortComplex.rightDual`, `CategoryTheory.ShortComplex.ShortExact.rightDual`: contravariant exactness of right-dualization on short exact sequences (reusing `PaperLib.CategoryTheory.mono_rightAdjointMate_of_epi` and `PaperLib.CategoryTheory.epi_rightAdjointMate_of_mono` from `PaperLib.CategoryTheory.Monoidal.ProjectiveIdeal`).
- `CategoryTheory.isIso_comp_rightAdjointMate_of_mono_tensorUnit`, `CategoryTheory.isSplitMono_of_mono_tensorUnit`: every subobject inclusion `i : U ⟶ 𝟙_ C` into the monoidal unit satisfies `IsIso (i ≫ iᘁ)` and splits.
- `CategoryTheory.simple_tensorUnit_of_bijective_algebraMap`, `CategoryTheory.not_isZero_tensorObj_of_bijective_algebraMap`: bijectivity of `algebraMap k (End (𝟙_ C))` over a field `k` implies simplicity of `𝟙_ C` and nonvanishing of tensor products of nonzero objects.
- `CategoryTheory.rightTrace_shortExact`, `CategoryTheory.leftTrace_shortExact`, `CategoryTheory.rightDim_shortExact`, `CategoryTheory.leftDim_shortExact`, `CategoryTheory.trace_shortExact`, `CategoryTheory.quantumDim_shortExact`, `CategoryTheory.trace_shortExact_of_symmetric`, `CategoryTheory.quantumDim_shortExact_of_symmetric`: additivity of categorical traces and dimensions across short exact sequences.

**Literature-linked results**

- *theorem, exact match* — Deligne's lemmas in rigid abelian monoidal categories: simplicity of the unit object when k ≅ End(1) and additivity of categorical trace and quantum dimension across short exact sequences. (3 declarations; Deligne 2007; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*


