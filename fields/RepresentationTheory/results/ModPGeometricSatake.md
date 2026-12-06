# Mod P Geometric Satake

Area `PaperLib.RepresentationTheory.ModPGeometricSatake` of DeepMind's PaperLib: 40 modules, 1,069 public theorems, 415 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineBruhat` | 12 | Affine Simple Reflections, Iwahori Splitting, and Tits Axioms |
| `AffineCoxeter` | 58 | The Affine Coxeter System on `P.affineWeylGroup` |
| `AffineDominance` | 9 | Extended Demazure Multiplicativity and Bruhat–Dominance Equivalence |
| `AffineIwahori` | 52 | Iwahori Subgroup, Extended Affine Weyl Projection, and Mod-`p` Index |
| `AffineTits` | 25 | Affine Tits System, Extended Iwahori–Bruhat Decomposition, and Cartan Decomposition |
| `AffineWeyl` | 42 | Extended Affine Weyl Group and Iwahori–Matsumoto Length Formula |
| `Alcove` | 84 | `p`-Restricted Weights, Steinberg Weights, and the Bottom `p`-Alcove |
| `ChevalleyBigCell` | 35 | Universal Big Cell of a Chevalley Group Scheme |
| `ChevalleyBruhat` | 36 | Finite Tits system, Bruhat decomposition, and valuation-ring Iwasawa decomposition |
| `ChevalleyCollection` | 39 | All-type Chevalley root collection and weight-block triangularity |
| `ChevalleyCoords` | 18 | Integral primitivity of root operators and functorial coordinate extraction |
| `ChevalleyCoweight` | 54 | Coweight Embedding, Finite Weyl Action, Longest Involution, and Cocharacter Duality |
| `ChevalleyPoints` | 11 | Local-Ring Generation, Iwasawa Decomposition, and Hyperspecial Hecke Triple |
| `ColonCapture` | 1 | F-Rational Quotients of Cohen–Macaulay Rings Are Cohen–Macaulay |
| `ColonCaptureHomology` | 23 | Elementary Chain Complexes, Mapping Cones, and `Ext` Dimension Shifting |
| `EmertonKisin` | 41 | Emerton–Kisin Mod-`p` Riemann–Hilbert Correspondence and Unit `𝒪_{F,X}`-Modules |
| `EtaleDomain` | 11 | Topological invariance for Frobenius morphisms, birational conductors, and Noetherian domains |
| `EtaleFerrand` | 1 | Ferrand patching for étale algebras across Cartesian ring squares |
| `EtaleGlue` | 13 | Zariski Gluing and Thickening Reduction for Small Étale Base Change |
| `EtaleInvariance` | 1 | Grothendieck Topological Invariance of the Small Étale Site |
| `EtaleLimit` | 2 | Noetherian finite limit descent for affine universal homeomorphisms |
| `EtalePatchShrink` | 18 | Ferrand Shrinking, Quotient Pullbacks, and Local Lifting Helpers |
| `FRationalNormal` | 13 | Normality, Single-Parameter-Ideal Criterion, and Faithfully Flat Descent for $F$-Rational Rings |
| `FRegularVanishing` | 1 | Projective Serre Vanishing and Frobenius-Split Cohomology Vanishing |
| `FerrandHomology` | 8 | Homological algebra for Ferrand patching |
| `FrobeniusTwist/Corestrict` | 45 | Strong Monoidality, Exactness, and Functoriality of Comodule Corestriction |
| `FrobeniusTwist/Twist` | 37 | Frobenius Twist Functors, Torus Weight Dilation, and Formal Character Frobenius Law |
| `GabberPerverse` | 63 | Gabber's Mod-`p` Perverse `t`-Structure and Étale Mod-`p` Sheaf Foundations |
| `IwahoriHecke` | 17 | Mod-`p` Iwahori–Hecke Algebra and Extended Demazure Basis |
| `LocalSatake` | 59 | The Herzig–Henniart–Vignéras Local Mod-`p` Spherical Satake Isomorphism |
| `ModPSatake` | 26 | Mod-`p` Spherical Satake Isomorphism |
| `NormalEtaleProof` | 1 | Open-Dense Étale Local-System Constancy on Integral Normal Schemes |
| `Reconstruction/DualCoalgebra` | 33 | Finite-Projective Dual Coalgebra Comodule Equivalence and Transition Compatibility |
| `Singularities` | 54 | Positive-Characteristic Singularities, Strict Henselization Ascent, and Rational Pushforward |
| `Steinberg/Basic` | 53 | Unitriangular Highest-Weight Characters, Root-Cone Dominance, and Basis Transition |
| `Steinberg/Factorization` | 22 | Donkin–Steinberg Character Factorization and Base-`p` Digit Formulas |
| `Steinberg/Tilting` | 4 | Highest-Weight Tilting Summand Multiplicity and Single-Summand Extraction |
| `VelezSmoothAscent` | 3 | Vélez Smooth Ascent for $F$-Rational Rings |
| `WeightFunctor/Basic` | 35 | Mirković–Vilonen Total Fiber Functors and Dual-Torus Comodule Lifts |
| `WeightFunctor/TorusEquivalence` | 9 | Ambient Dual-Torus Equivalence and Strong Braided Monoidality |

### Affine Simple Reflections, Iwahori Splitting, and Tits Axioms

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineBruhat.lean) · 12 public theorems · 3 definitions · 1,353 lines

Establishes the local structure of the Iwahori subgroup `I = D.iwahoriSubgroup F` relative to the affine simple reflection lifts `n_a = D.affineSimpleRep F π a`:

1. **Root conjugacy and centrality of `U_{-θ}`**: every root is `W₀`-conjugate to a simple root, and `U_{-θ}` commutes with all negative root subgroups.
2. **Exact Iwahori root-subgroup criteria**: `x_γ(c) ∈ I ↔ c ∈ 𝒪[F]` for positive roots `γ` and `x_γ(c) ∈ I ↔ c ∈ maximalIdeal 𝒪[F]` for negative roots `γ`.
3. **Affine simple lifts and wall conjugation**: constructs `affineSimpleRep F π a ∈ N(F)` lifting each affine wall reflection `s_a`, proves `n_a x_{p_a}(π^{-k_a} c) n_a⁻¹ ∈ I ↔ c ∈ 𝔪`, rank-one exchange, Iwahori splitting `g = g' * u`, `(I n_a I)(I n I) ⊆ I (n_a n) I ∪ I n I`, and nondegeneracy `n_a I n_a⁻¹ ≠ I`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_weylGroupToPerm_simpleIndex_eq`, `commute_rootSubgroup_negHighestRoot`, `rootSubgroupPoints_mem_iwahoriSubgroup_iff_pos`, `rootSubgroupPoints_mem_iwahoriSubgroup_iff_neg`, `affineSimpleRep`, `affineSimpleRep_some`, `affineWeylProj_affineSimpleRep`, `affineSimpleRep_mul_self_mem_iwahoriSubgroup`, `conj_wallPosRoot_mem_iwahoriSubgroup_iff`, `exists_rankOne_exchange`, `exists_iwahori_split`, `mul_doubleCoset_subset_affineSimpleRep`, `exists_conj_not_mem_affineSimpleRep`

**Literature-linked results**

- *theorem, exact match* — Iwahori splitting across affine walls and the Tits BN-pair axioms for Iwahori double cosets. (4 declarations; Iwahori & Matsumoto 1965; Bruhat & Tits 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### The Affine Coxeter System on `P.affineWeylGroup`

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineCoxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineCoxeter.lean) · 58 public theorems · 14 definitions · 1,104 lines

Establishes the Coxeter presentation of `P.affineWeylGroup` for a finite reduced crystallographic irreducible root pairing `P` over an Archimedean ordered field `R` with base `b`:

1. **Affine roots and coreflections**: `affRootNeg`, `affRootAct`, and conjugation of `P.affineCoreflection` by elements of `P.extendedAffineWeylGroup`.
2. **Hyperplane separation**: `affineSepSet P b y` and `alcoveLength P b f`, with the wall-crossing formula `ncard_affineSepSet_wallReflection` and inversion invariance `alcoveLength_inv_of_mem_extendedAffineWeylGroup`.
3. **Gallery lemma and Coxeter system**: `exists_word_eraseIdx_of_sep`, the Coxeter system `affineCoxeterSystem P b` via `CoxeterSystem.ofExchange`, length identification `length_affineCoxeterSystem`, reflection characterization `isReflection_affineCoxeterSystem_iff`, and Bruhat step iff hyperplane separation `bruhatStep_affineCoreflection_mul_iff`.

**Public declarations** (extracted from source; the module docstring lists none)

`affRootNeg`, `affRootNeg_invol`, `affRootNeg_injective`, `root'_affRootNeg_sub`, `affineCoreflection_reflectionPerm_self`, `affWallPerm`, `affWallPerm_invol`, `affWallPerm_injective`, `affWallPerm_wall`, `affWallPerm_wall'`, `exists_conj_affineCoreflection_of_mem_extendedAffineWeylGroup`, `affRoot_eq_of_forall_sub_eq`, `affRootAct`, `root'_affRootAct_sub`, `conj_affineCoreflection_eq_affRootAct`, `affRootAct_one`, `affRootAct_mul`, `affRootAct_symm_eq_inv`, `affRootAct_affineCoreflection`, `IsAffineRootPos`, `isAffineRootPos_iff`, `affineSepSet`, `affineSepSet_finite`, `isAffineRootPos_xor_neg`, `wallPosRoot`, `wallPosRoot_none`, `wallPosRoot_some`, `isAffineRootPos_wallPosRoot`, `wallParam`, `wallParam_none`, `wallParam_some`, `affineWallReflection_eq_wallParam`, `affineCoreflection_wallPosRoot`, `affineSimpleRefl`, `coe_affineSimpleRefl`, `affineSimpleRefl_mul_self`, `inv_affineSimpleRefl`, `alcoveBasepoint`, `alcoveBasepoint_mem`, `alcoveBasepoint_regular` …

**Literature-linked results**

- *theorem, exact match* — Equality of Coxeter word length with the number of separating affine walls, reflection classification, and affine Bruhat covering steps. (5 declarations; Bourbaki 2002; Humphreys 1990)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Extended Demazure Multiplicativity and Bruhat–Dominance Equivalence

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineDominance.lean) · 9 public theorems · 0 definitions · 1,135 lines

Establishes the key extended affine Weyl group combinatorics used in the mod-`p` spherical Satake isomorphism:

1. **Dominant orbit uniqueness and double-coset bijection**: proves `eq_of_weylActCoweight_dominant`, `exists_weylActCoweight_dominant`, and `existsUnique_antiDominant_doubleCoset` (`W_0 \ W_D / W_0 ≃ X_*(T)_-`).
2. **Maximality and extended Demazure multiplicativity**: proves that `w₀ * t_μ` is the unique longest element of `W_0 * t_μ * W_0` (`extLength_le_longest_mul_transAff_of_dominant`), `(w₀ * t_μ) ⋆ (w₀ * t_ν) = w₀ * t_{μ + ν}` (`extDemazureMul_longest_transAff_of_dominant`), and two-sided `W_0`-invariance of `{x | x ≤ w₀ * t_μ}` (`extBruhatLE_finWeylAff_mul_iff`).
3. **Bruhat–dominance equivalence**: proves that for anti-dominant `μ`, `x ≤ w₀ * t_{-μ}` holds in `ExtBruhatLE` iff `x ∈ W_0 * t_{-lam} * W_0` for some anti-dominant `lam` with `lam - μ ∈ Q_+^∨` (`extBruhatLE_longest_transAff_iff_antiDominant`).

**Public declarations** (extracted from source; the module docstring lists none)

`ratWeylCoweightHom_apply_le_of_dominant`, `eq_of_weylActCoweight_dominant`, `exists_weylActCoweight_dominant`, `existsUnique_antiDominant_doubleCoset`, `extLength_le_longest_mul_transAff_of_dominant`, `extDemazureMul_longest_transAff_of_dominant`, `extBruhatLE_finWeylAff_mul_iff`, `extBruhatLE_longest_transAff_iff_dominant`, `extBruhatLE_longest_transAff_iff_antiDominant`

**Literature-linked results**

- *theorem, exact match* — Uniqueness of dominant/anti-dominant W_0-coset representatives, Demazure multiplicativity, and equivalence of Bruhat order on w_0 t_μ with coweight dominance. (6 declarations; Iwahori & Matsumoto 1965; Herzig 2011; Henniart & Vignéras 2013)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Herzig 2011](https://doi.org/10.1112/s0010437x10004951), *A Satake isomorphism in characteristic p*; [Henniart & Vignéras 2013](https://doi.org/10.1515/crelle-2013-0021), *A Satake isomorphism for representations modulo p of reductive groups over local fields*


### Iwahori Subgroup, Extended Affine Weyl Projection, and Mod-`p` Index

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineIwahori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineIwahori.lean) · 52 public theorems · 8 definitions · 1,481 lines

Constructs the Iwahori subgroup `D.iwahoriSubgroup F ≤ G(𝒪[F]) ≤ G(F)` for a Chevalley datum `D` over a non-Archimedean local field `F`, proves its big-cell Iwahori factorization, establishes `IsHeckeTriple ⊤ I I` and `[K : I] ≡ 1 (mod p)`, defines the canonical uniformizer-independent projection `D.affineWeylProj F : D.weylSubgroup F →* D.extAffineWeylSubgroup`, and proves the affine root subgroup conjugation law together with `Ω_D`-normalization of `I`.

**Main declarations**

- `TauCeti.DynkinType.ChevalleyDatum.integralPointsHom`, `TauCeti.DynkinType.ChevalleyDatum.residuePointsHom`, `TauCeti.DynkinType.ChevalleyDatum.iwahoriIntegralSubgroup`, `TauCeti.DynkinType.ChevalleyDatum.iwahoriSubgroup`
- `TauCeti.DynkinType.ChevalleyDatum.exists_iwahoriIntegral_factorization`
- `TauCeti.DynkinType.ChevalleyDatum.isHeckeTriple_iwahoriSubgroup`, `TauCeti.DynkinType.ChevalleyDatum.relIndex_iwahoriSubgroup_modEq_one`, `TauCeti.DynkinType.ChevalleyDatum.cast_relIndex_iwahoriSubgroup_eq_one`
- `TauCeti.DynkinType.ChevalleyDatum.torusVal`, `TauCeti.DynkinType.ChevalleyDatum.affineWeylProj`, `TauCeti.DynkinType.ChevalleyDatum.affineWeylProj_eq_one_iff_mem_iwahoriSubgroup`
- `TauCeti.DynkinType.ChevalleyDatum.affRootSubgroup`, `TauCeti.DynkinType.ChevalleyDatum.conj_affRootSubgroup`, `TauCeti.DynkinType.ChevalleyDatum.mem_normalizer_iwahoriSubgroup_of_mem_alcoveStabSubgroup`

**Literature-linked results**

- *theorem, exact match* — Exact sequence for the extended affine Weyl projection, containment of positive affine root subgroups in I, and normalization of I by the length-zero subgroup Ω. (4 declarations; Iwahori & Matsumoto 1965; Bruhat & Tits 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*; [Borel 1976](https://doi.org/10.1007/bf01390139), *Admissible representations of a semi-simple group over a local field with vectors fixed under an Iwahori subgroup*


### Affine Tits System, Extended Iwahori–Bruhat Decomposition, and Cartan Decomposition

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineTits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineTits.lean) · 25 public theorems · 8 definitions · 1,478 lines

Assembles the rank-one Iwahori–Bruhat axioms of `AffineBruhat` into a full `TauCeti.TitsSystem` on the affine Tits subgroup `G₀ = ⟨I, N₀⟩ ≤ G(F)`, extends Bruhat decomposition across the alcove stabilizer `Ω_D` to all of `G(F)`, computes `[I : I ∩ n_a I n_a⁻¹] = |𝓀[F]|`, and proves the spherical Cartan decomposition `G(F) = ⨆_{μ ∈ X_*(T)_-} K μ(π) K`.

**Public declarations** (extracted from source; the module docstring lists none)

`affineWeylSubgroupPoints`, `mem_affineWeylSubgroupPoints_iff`, `affineWeylSubgroupPoints_le_weylSubgroup`, `affineSimpleRep_mem_affineWeylSubgroupPoints`, `affineTitsGroup`, `iwahoriSubgroup_le_affineTitsGroup`, `affineWeylSubgroupPoints_le_affineTitsGroup`, `affineWeylSubgroupPointsProj`, `affineWeylSubgroupPointsProj_apply`, `affineWeylSubgroupPointsProj_surjective`, `ker_affineWeylSubgroupPointsProj`, `closure_iwahori_weylSubgroup_eq_top`, `extWeylRep`, `affineWeylProj_extWeylRep`, `doubleCoset_iwahori_eq_of_affineWeylProj_eq`, `affineSimpleExt`, `extAffineWeylEquiv_affineSimpleExt`, `affineWeylProj_affineSimpleRep_eq`, `conj_mem_affineTitsGroup_of_mem_alcoveStab`, `exists_affineTitsGroup_mul_alcoveStab`, `doubleCoset_iwahori_inj`, `doubleCoset_iwahori_eq_iff`, `existsUnique_mem_iwahoriBruhatCell`, `doubleCoset_affineSimpleRep_mul_eq`, `doubleCoset_affineSimpleRep_mul_self`, `natCard_decompQuotient_affineSimpleRep`, `doubleCoset_integralRange_eq_iUnion_iwahori`, `doubleCoset_integralRange_cocharacter_eq_iUnion_iwahori`, `existsUnique_antiDominant_mem_cartanCell`, `doubleCoset_cocharacter_weylAct`

**Literature-linked results**

- *theorem, exact match* — Extended Iwahori–Bruhat decomposition, index [I : I ∩ n_a I n_a⁻¹] = q, and Cartan decomposition of G(F) indexed by anti-dominant coweights. (6 declarations; Iwahori & Matsumoto 1965; Bruhat & Tits 1972; Borel 1976)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*; [Borel 1976](https://doi.org/10.1007/bf01390139), *Admissible representations of a semi-simple group over a local field with vectors fixed under an Iwahori subgroup*


### Extended Affine Weyl Group and Iwahori–Matsumoto Length Formula

`PaperLib.RepresentationTheory.ModPGeometricSatake.AffineWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/AffineWeyl.lean) · 42 public theorems · 13 definitions · 914 lines

Constructs the extended affine Weyl group `W_D` associated to a `ChevalleyDatum D` as a subgroup of `(Fin t.rank → ℚ) ≃ᵃ[ℚ] (Fin t.rank → ℚ)` and establishes its semidirect product decomposition and Iwahori–Matsumoto length formula:

1. **Extended affine Weyl semidirect product**: `D.extAffineWeylSubgroup` (`W_D`), `D.alcoveStabSubgroup` (`Ω_D`), the diagram-automorphism action `D.alcoveStabToPerm`, and `D.extAffineWeylEquiv : W_D ≃* P.affineWeylGroup ⋊ Ω_D`.
2. **Length, Bruhat order, and Demazure product**: `D.extLength`, `D.ExtBruhatLE`, and `D.extDemazureMul`, together with `extLength_eq_alcoveLength`.
3. **Iwahori–Matsumoto length formula**: proves `extLength_transAff_mul_finWeylAff`, `extLength_finWeylAff`, and length additivity for dominant/anti-dominant translations.

**Public declarations** (extracted from source; the module docstring lists none)

`nonempty_fin_numRoots`, `affineCoxeterMatrixD`, `affineCoxeterSystemD`, `coroot_rationalRootSystem_simpleIndex`, `mem_coweightEmbed_range_of_mem_corootSpan`, `mem_posCorootCone_of_mem_corootSpan_of_nonneg`, `extAffineWeylSubgroup`, `mem_extAffineWeylSubgroup_iff`, `affineWeylGroup_le_extAffineWeylSubgroup`, `transAff`, `coe_transAff`, `transAff_zero`, `transAff_add`, `transAff_neg`, `finWeylAff`, `coe_finWeylAff`, `finWeylAff_injective`, `finWeylAff_mem_affineWeylGroup`, `finWeylAff_mul_transAff_mul_inv`, `finWeylAff_mul_transAff`, `existsUnique_transAff_mul_finWeylAff`, `alcoveStabSubgroup`, `alcoveStabSubgroup_le_fundamentalAlcoveStabilizer`, `alcoveStabSubgroup_le_extAffineWeylSubgroup`, `alcoveStabToPerm`, `affineSimpleRoot_alcoveStabToPerm`, `conj_affineSimpleRefl_alcoveStab`, `isDiagramAutomorphism_alcoveStabToPerm`, `ExtAffineSemidirect`, `diagramAutHom_alcoveStab_coe`, `extAffineWeylEquiv`, `coe_extAffineWeylEquiv_symm`, `extAffineWeylEquiv_coe_mul`, `extAffineWeylEquiv_inl_of_mem_affineWeylGroup`, `extAffineWeylEquiv_inr_of_mem_alcoveStab`, `extLength`, `extLength_def`, `ExtBruhatLE`, `extBruhatLE_iff`, `extDemazureMul` …

**Literature-linked results**

- *theorem, exact match* — Diagram-automorphism action of Ω and the Iwahori–Matsumoto length formula for translations and products with the finite Weyl group. (5 declarations; Iwahori & Matsumoto 1965; Bourbaki 2002)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### `p`-Restricted Weights, Steinberg Weights, and the Bottom `p`-Alcove

`PaperLib.RepresentationTheory.ModPGeometricSatake.Alcove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Alcove.lean) · 84 public theorems · 15 definitions · 995 lines

This module develops the weight-lattice and affine-alcove combinatorics underlying modular representation theory and the mod-`p` geometric Satake equivalence for an integral root pairing `P : RootPairing ι ℤ M N` equipped with a simple-root base `b : P.Base`:

1. **`p`-restricted weights and base-`p` digit decomposition**: `PaperLib.RepresentationTheory.ModPGeometricSatake.IsPRestrictedWeight` cuts out weights `lam ∈ M` with `0 ≤ ⟨lam, α_i^∨⟩ < p` on all simple coroots `i ∈ b.support`. Whenever `lam = lam₀ + p • lam₁` with `lam₀` `p`-restricted (`0 < p`), the simple-coroot pairings of `lam₀` and `lam₁` are uniquely determined by Euclidean remainder and quotient modulo `p`. Given a family of dual fundamental weights `PaperLib.RepresentationTheory.ModPGeometricSatake.IsDualFundamentalWeights b ω` and simple coroots separating points of `M`, `pRestrictedPart`, `pQuotientPart`, `pBaseRem`, and `pBaseDigit` realize the canonical single-step and `r`-step base-`p` Steinberg digit expansions.
2. **Steinberg weights**: `IsSteinbergWeight` and the root-system-independent `steinbergWeight` (`(p ^ r - 1) • ρ₀`), together with evaluation at `r = 0, 1`, telescopic recursion `(p ^ (r + 1) - 1) • ρ₀ = (p - 1) • ρ₀ + p • (p ^ r - 1) • ρ₀`, geometric digit expansion, dominance, and `p ^ r`-restrictedness.
3. **Shifted coroot evaluation, `p`-dilated affine dot reflections, and the bottom `p`-alcove**: `dotCorootEval` (`⟨lam, α_j^∨⟩ + ht_{b^∨}(α_j^∨)`), its doubled intertwining with `TauCeti.twoWeylVector` and specialization to `b.highestRoot` via `b.dualCoxeterNumber`, `affineDotReflection` and `affineDotReflectionPerm`, comparison with `RootPairing.integralDotAction` at `m = 0`, involutivity, wall fixed-point characterization, and the open and closed bottom `p`-alcoves `bottomPAlcove` and `closedBottomPAlcove`. For the zero weight `0 : M`, `0 ∈ bottomPAlcove b p` holds if and only if `b.flip.height b.flip.highestRoot + 1 ≤ p` (`zero_mem_bottomPAlcove_iff_highestCoroot_le`), where `b.flip.height b.flip.highestRoot + 1` is the maximal coroot height plus one—equal to the **Coxeter number** `h` when `P` is irreducible. By contrast, `b.dualCoxeterNumber` equals `b.flip.height b.highestRoot + 1` (the **dual Coxeter number** `h^∨`), so `0 ∈ bottomPAlcove b p` always implies `b.dualCoxeterNumber ≤ p`, with equivalence when `b.highestRoot` also maximizes coroot height (for instance in simply laced types, whereas for non-simply-laced irreducible types such as `B₂`/`C₂` one has `h^∨ = 3 < 4 = h` and `0 ∉ bottomPAlcove b 3`). We also prove wall avoidance, Steinberg wall exclusion, and explicit rank-`1` `SL₂` specializations via `pglTwoRootPairing.flip` and `pglTwoBase.flip`.

**Main declarations**

- `PaperLib.RepresentationTheory.ModPGeometricSatake.IsPRestrictedWeight`, `PaperLib.RepresentationTheory.ModPGeometricSatake.IsDualFundamentalWeights`, `PaperLib.RepresentationTheory.ModPGeometricSatake.pRestrictedPart`, `PaperLib.RepresentationTheory.ModPGeometricSatake.pQuotientPart`, `PaperLib.RepresentationTheory.ModPGeometricSatake.pBaseRem`, `PaperLib.RepresentationTheory.ModPGeometricSatake.pBaseDigit`: `p`-restricted weights, dual fundamental weight families, and single-step / iterated base-`p` digit decompositions.
- `PaperLib.RepresentationTheory.ModPGeometricSatake.IsSteinbergWeight`, `PaperLib.RepresentationTheory.ModPGeometricSatake.steinbergWeight`: Steinberg weights `σ_r` satisfying `⟨σ_r, α_i^∨⟩ = p ^ r - 1` and explicit `(p ^ r - 1) • ρ₀` realization.
- `PaperLib.RepresentationTheory.ModPGeometricSatake.dotCorootEval`, `PaperLib.RepresentationTheory.ModPGeometricSatake.affineDotReflection`, `PaperLib.RepresentationTheory.ModPGeometricSatake.affineDotReflectionPerm`: integral `ρ`-shifted coroot evaluation and `p`-dilated affine dot reflections.
- `PaperLib.RepresentationTheory.ModPGeometricSatake.bottomPAlcove`, `PaperLib.RepresentationTheory.ModPGeometricSatake.closedBottomPAlcove`, `PaperLib.RepresentationTheory.ModPGeometricSatake.zero_mem_bottomPAlcove_iff_highestCoroot_le`: open and closed bottom `p`-alcoves, wall avoidance, sharp zero-weight Coxeter criterion, necessary dual-Coxeter bound, Steinberg wall exclusion, and `SL₂` specialization.

**Literature-linked results**

- *theorem, exact match* — Containment of the bottom p-alcove in X_1(T) and the criterion 0 ∈ C_0 ⟺ h ≤ p in terms of the Coxeter number. (4 declarations; Jantzen 2007; Humphreys 2006)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 2006](https://doi.org/10.1017/cbo9780511525940), *Modular Representations of Finite Groups of Lie Type*; [Steinberg 1963](https://doi.org/10.1017/s0027763000011016), *Representations of Algebraic Groups*


### Universal Big Cell of a Chevalley Group Scheme

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyBigCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyBigCell.lean) · 35 public theorems · 24 definitions · 1,497 lines

For a Chevalley datum `D` of valid Dynkin type `t`, this module establishes the scheme-theoretic identification of the principal open big cell `D.BigCellLoc ≃ₐ[ℤ] BigCellRing t ℤ` and deduces universal big-cell factorization over every commutative ring `A`:

1. **Weight-space ranking** (`D.weightRankEquiv`, `D.weightRankFun`) refining the opposite of `t.weightDegree ht`, making `D.positivePoints A` block upper unitriangular and `D.negativePoints A` block lower unitriangular.
2. **Longest Weyl element** (`t.longestWeylElement ht`) in the Weyl group of `t.simplyConnectedRootDatum ht` and the big-cell membership criterion `D.mem_bigCell_of_isUnit_leading_minors` over fields.
3. **Hopf-ideal identification** (`D.definingIdeal_toIdeal_eq_ker_bigCellAmbientHom`): the kernel of evaluation at the universal big-cell point `D.gBig ℤ` equals `D.definingIdeal.toIdeal`, so `D.coordRing` embeds into the integral domain `BigCellRing t ℤ` and is a `CharZero` domain.
4. **Universal big-cell isomorphism** (`D.bigCellLocEquiv`): inverting the leading-minor product `Δ` yields `D.BigCellLoc ≃ₐ[ℤ] BigCellRing t ℤ`, hence unique factorization `g = uNeg * D.torusPoints A s * uPos` over every commutative ring `A` whenever the leading weight-block minors of `g ∈ D.points A` are units.

**Public declarations** (extracted from source; the module docstring lists none)

`longestWeylWord`, `longestWeylElement`, `weylGroupToPerm_longestWeylElement`, `weylGroupToPerm_longestWeylElement_mem_negRoots`, `definingIdeal`, `coordRing`, `weightKey`, `weightKey_injective`, `WeightRank`, `weightRankEquiv`, `weightRankFun`, `weightRankFun_eq_iff`, `weightDegree_ge_of_weightRankFun_le`, `positivePoints_blockUnitriangular`, `negativePoints_blockUnitriangular_toDual`, `torusPoints_blockTriangular`, `torusPoints_blockTriangular_toDual`, `borelSubgroup_blockTriangular`, `mem_bigCell_of_isUnit_leading_minors`, `bigCellTorusProd`, `BigCellRing`, `bigCellTorusProd_ne_zero`, `powers_bigCellTorusProd_le_nonZeroDivisors`, `isDomain_bigCellRing`, `charZero_bigCellRing`, `bigCellTorusUnit`, `coe_bigCellTorusUnit`, `bigCellRootVar`, `evalBigCell`, `evalBigCell_bigCellRootVar`, `evalBigCell_bigCellTorusUnit`, `bigCellTensorEquiv`, `bigCellTensorEquiv_tmul_one`, `bigCellTensorEquiv_one_tmul`, `uNegBig`, `tBig`, `uPosBig`, `gBig`, `uNegBig_mem_negativePoints`, `uPosBig_mem_positivePoints` …

**Literature-linked results**

- *theorem, exact match* — Integrality of Z[G] and existence/uniqueness of U^- T U^+ factorization over any commutative ring when the fundamental leading minors are units. (4 declarations; Jantzen 2007; Kostant 2009; Steinberg 2016)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Kostant 2009](https://doi.org/10.1007/b94535_21), *Groups Over Z*


### Finite Tits system, Bruhat decomposition, and valuation-ring Iwasawa decomposition

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyBruhat.lean) · 36 public theorems · 4 definitions · 1,462 lines

For any valid Dynkin type `t` and Chevalley datum `D`, we study the subgroup `D.generatedSubgroup A ≤ D.points A` generated by all root subgroups `x_γ(A)` and the actual character-lattice torus `T_D(A)`.

**Public declarations** (extracted from source; the module docstring lists none)

`generatedSubgroup`, `generatedSubgroup_def`, `rootSubgroupPoints_mem_generatedSubgroup`, `torusPoints_mem_generatedSubgroup`, `generatedSubgroup_le_iff`, `positivePoints_le_generatedSubgroup`, `negativePoints_le_generatedSubgroup`, `borelSubgroup_le_generatedSubgroup`, `weylElement_mem_generatedSubgroup`, `weylSubgroup_le_generatedSubgroup`, `borelSubgroup_sup_weylSubgroup_eq_generatedSubgroup`, `map_generatedSubgroup_le`, `map_weylSubgroup_le`, `rootSubgroupPoints_injective`, `positivePoints_entry_eq_one_of_weightDegree_le`, `negativePoints_entry_eq_one_of_weightDegree_ge`, `negativePoints_inf_borelSubgroup_eq_bot`, `positivePoints_inf_negativePoints_sup_torus_eq_bot`, `weylSubgroup_conj_rootSubgroupPoints`, `borelSubgroup_inf_weylSubgroup_eq_range_torusPoints`, `finiteTitsSystem`, `mem_finiteTitsSystem_subgroupB`, `mem_finiteTitsSystem_subgroupN`, `weylProjection_eq_one_iff_mem_range_torusPoints`, `weylWordRep`, `weylWordRep_nil`, `weylWordRep_cons`, `weylWordRep_mem_weylSubgroup`, `map_weylWordRep`, `weylRep`, `weylRep_def`, `weylRep_mem_weylSubgroup`, `weylRep_mem_generatedSubgroup`, `map_weylRep`, `weylProjection_weylRep`, `weylRep_conj_rootSubgroupPoints`, `weylRep_inv_conj_rootSubgroupPoints`, `exists_bruhat_of_mem_generatedSubgroup`, `exists_weylRep_inv_mul_mem_bigCell`, `exists_iwasawa_of_mem_generatedSubgroup` …

**Literature-linked results**

- *theorem, exact match* — Bruhat decomposition G(K) = B W B over arbitrary fields, Weyl-translated big-cell covering, and Iwasawa decomposition G(F) = G(O_F) B(F). (4 declarations; Chevalley 1955; Steinberg 2016; Borel 1991)

**Sources**: [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Chevalley 1955](https://doi.org/10.2748/tmj/1178245104), *Sur certains groupes simples*


### All-type Chevalley root collection and weight-block triangularity

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyCollection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyCollection.lean) · 39 public theorems · 7 definitions · 1,429 lines

For any valid Dynkin type `t`, Chevalley datum `D : t.ChevalleyDatum ht`, and commutative ring `A`, this module establishes all-type Chevalley commutator containment, ordered-product collection for root subgroups, weight-block triangularity, and `U⁻(A) ⊓ B(A) = ⊥`.

**Main definitions**

- `TauCeti.DynkinType.ChevalleyDatum.negativePoints`: the negative-root point subgroup `U⁻(A) ≤ D.points A`.
- `AlgebraicGeometry.Parahoric.dynkinPosRootsFinset`, `AlgebraicGeometry.Parahoric.dynkinNegRootsFinset`: finite sets of positive and negative roots.
- `AlgebraicGeometry.Parahoric.negativePoints`: alias for `D.negativePoints A`.
- `AlgebraicGeometry.Parahoric.positiveExcludingSimple`: subgroup generated by all positive root subgroups other than the `i`-th simple root subgroup.
- `AlgebraicGeometry.Parahoric.weightBlockEquiv`, `AlgebraicGeometry.Parahoric.weightBlockRank`: canonical numbering of the distinct weights of `D` by decreasing `t.weightDegree ht`.

**Main results**

- `TauCeti.DynkinType.ChevalleyDatum.commutatorElement_rootSubgroupPoints_mem_closure_posComb`: all-type Chevalley commutator containment in positive integral root combinations.
- `TauCeti.DynkinType.ChevalleyDatum.mem_positivePoints_iff_exists_prod`, `TauCeti.DynkinType.ChevalleyDatum.mem_negativePoints_iff_exists_prod`, `TauCeti.DynkinType.ChevalleyDatum.exists_mul_of_mem_positivePoints_partition`, `TauCeti.DynkinType.ChevalleyDatum.exists_mul_of_mem_negativePoints_partition`: ordered-product collection and partition factorizations of `U⁺(A)` and `U⁻(A)`.
- `AlgebraicGeometry.Parahoric.commutator_range_rootSubgroupPoints_le_of_closed`, `AlgebraicGeometry.Parahoric.mem_biSup_rootSubgroupPoints_iff_exists_list_prod`: all-type commutator bounds and ordered-product collection on root-sum-closed subsets.
- `AlgebraicGeometry.Parahoric.exists_positiveExcludingSimple_mul_rootSubgroupPoints`, `AlgebraicGeometry.Parahoric.weylElement_conj_mem_positiveExcludingSimple`, `AlgebraicGeometry.Parahoric.exists_positiveExcludingSimple_mul_torus_mul_simpleRoot`: punctured positive-unipotent and Borel decompositions relative to a simple root.
- `AlgebraicGeometry.Parahoric.blockUnitriangular_of_mem_positivePoints`, `AlgebraicGeometry.Parahoric.blockUnitriangular_toDual_of_mem_negativePoints`, `AlgebraicGeometry.Parahoric.blockTriangular_of_mem_borelSubgroup`, `AlgebraicGeometry.Parahoric.negativePoints_inf_borelSubgroup_eq_bot`: weight-block triangularity of `U⁺(A)`, `U⁻(A)`, and `B(A)`, and `U⁻(A) ⊓ B(A) = ⊥`.

**Literature-linked results**

- *theorem, exact match* — Chevalley commutator containment for root subgroups and ordered product decomposition of U^+(A) and U^-(A). (4 declarations; Chevalley 1955; Steinberg 2016)
- *theorem, close match* — All-type commutator containment, list-product collection for closed root subsets, block unitriangularity, and trivial intersection of U^- with B. (7 declarations; Steinberg 2016)

**Sources**: [Chevalley 1955](https://doi.org/10.2748/tmj/1178245104), *Sur certains groupes simples*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Integral primitivity of root operators and functorial coordinate extraction

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyCoords` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyCoords.lean) · 18 public theorems · 5 definitions · 1,129 lines

For any valid Dynkin type `t`, Chevalley datum `D : ChevalleyDatum t ht`, and commutative ring `A`:

1. Integral primitivity of every root operator `E_γ` on `D.lattice`: there exist integer coefficients supported on weight-shift `γ` whose linear combination of matrix entries of `E_γ` equals `1`.
2. Uniqueness of ordered positive and negative root products over every commutative ring `A`.
3. Functorial coordinate extractors `peelRootCoords` and `extractTorusCoord` recovering positive, negative, and torus parameters from matrices over any commutative ring `A`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_coeff_sum_toMatrix_rootOperator_eq_one`, `smul_baseChange_kostantRootOperator_eq_zero_iff`, `list_prod_map_rootSubgroupPoints_pos_inj`, `list_prod_map_rootSubgroupPoints_neg_inj`, `rootLinearFunctional`, `map_rootLinearFunctional`, `peelRootCoords`, `map_peelRootCoords`, `peelRootCoords_list_prod`, `sortedPosRoots`, `sortedPosRoots_nodup`, `mem_sortedPosRoots_iff`, `sortedPosRoots_pairwise`, `sortedNegRoots`, `sortedNegRoots_nodup`, `mem_sortedNegRoots_iff`, `sortedNegRoots_pairwise`, `peelRootCoords_sortedPosRoots_prod`, `peelRootCoords_sortedNegRoots_prod`, `exists_torusCoordCoeffs`, `extractTorusCoord`, `map_extractTorusCoord`, `extractTorusCoord_torusCharacter`

**Literature-linked results**

- *theorem, exact match* — Uniqueness of ordered root-subgroup parameterizations over arbitrary rings A via integral primitivity of Kostant root operators. (4 declarations; Kostant 2009; Steinberg 2016)

**Sources**: [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Kostant 2009](https://doi.org/10.1007/b94535_21), *Groups Over Z*


### Coweight Embedding, Finite Weyl Action, Longest Involution, and Cocharacter Duality

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyCoweight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyCoweight.lean) · 54 public theorems · 15 definitions · 1,435 lines

Connects the integral cocharacter lattice `Fin t.rank → ℤ` of a `ChevalleyDatum D` to the rational root system `P = t.rationalRootSystem ht`, and establishes integer-matrix and Pontryagin duality properties of the weight and coroot lattices:

**Main definitions**

- `TauCeti.DynkinType.ChevalleyDatum.weightBasisMatrix`, `TauCeti.DynkinType.ChevalleyDatum.coweightEmbed`, `TauCeti.DynkinType.ChevalleyDatum.simpleCorootCoord`, `TauCeti.DynkinType.ChevalleyDatum.simpleReflCoweight`: rational weight-basis matrix, cocharacter embedding into `Fin t.rank → ℚ`, simple coroot coordinates, and simple reflections.
- `TauCeti.DynkinType.ChevalleyDatum.ratWeylCoweightHom`, `TauCeti.DynkinType.ChevalleyDatum.scToRatWeylEquiv`, `TauCeti.DynkinType.ChevalleyDatum.weylActCoweight`: finite Weyl group isomorphism between integral and rational root data and its induced action on `Fin t.rank → ℤ`.
- `TauCeti.DynkinType.ChevalleyDatum.longestWeylInvolution`, `TauCeti.DynkinType.ChevalleyDatum.posRootFinset`, `TauCeti.DynkinType.ChevalleyDatum.twoRhoRat`: longest Weyl involution, positive root set, and rational sum of positive roots `2ρ`.
- `AlgebraicGeometry.Parahoric.weightBasisMatrix`, `AlgebraicGeometry.Parahoric.cocharRat`: integral weight-basis matrix (transpose of `D.weightBasisMatrix` over `ℤ`) and the `ℤ`-linear rational cocharacter embedding.

**Main results**

- `TauCeti.DynkinType.ChevalleyDatum.weylRep_conj_cocharacter`: conjugation of torus cocharacters by `D.weylRep A w` via `D.weylActCoweight`.
- `TauCeti.DynkinType.ChevalleyDatum.longestWeylInvolution_dominant_iff`, `TauCeti.DynkinType.ChevalleyDatum.longestWeylInvolution_posCorootCone_iff`, `TauCeti.DynkinType.ChevalleyDatum.twoRhoRat_dotProduct_simpleCoroot`, `TauCeti.DynkinType.ChevalleyDatum.finite_antiDominant_upperInterval`: dominance-flip and order-reversal properties of `w₀`, `⟨2ρ, α_i∨⟩ = 2`, and finiteness of anti-dominant upper dominance intervals.
- `AlgebraicGeometry.Parahoric.range_transpose_weightBasisMatrix_eq_weightLattice`, `AlgebraicGeometry.Parahoric.weightBasisMatrix_det_ne_zero`, `AlgebraicGeometry.Parahoric.cocharRat_mem_coweightLattice`, `AlgebraicGeometry.Parahoric.cocharRat_mem_corootSpan_iff`: identification of `D.weightLattice` and `P.corootSpan ℤ` via `weightBasisMatrix D` and `cocharRat D`.
- `AlgebraicGeometry.Parahoric.nonempty_coker_transpose_equiv`, `AlgebraicGeometry.Parahoric.nontrivial_coker_two_mul_one`: Pontryagin duality equivalence between `coker B` and `coker Bᵀ` for nonsingular integer matrices `B`, with a concrete witness.

**Literature-linked results**

- *theorem, exact match* — Weyl equivariance of cocharacter conjugation, dominant/anti-dominant swap under -w_0, ⟨2ρ, α_i∨⟩ = 2, and finiteness of anti-dominant dominance intervals. (4 declarations; Bourbaki 2002; Humphreys 1972)
- *theorem, close match* — Nonvanishing determinant of the weight-basis matrix, identification of the coroot lattice inside rational cocharacters, and finite abelian duality for transpose cokernels. (6 declarations; Springer 1998)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Local-Ring Generation, Iwasawa Decomposition, and Hyperspecial Hecke Triple

`PaperLib.RepresentationTheory.ModPGeometricSatake.ChevalleyPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ChevalleyPoints.lean) · 11 public theorems · 3 definitions · 976 lines

Completes the structure theory of the integral Chevalley group scheme `D` built in `ChevalleyBigCell`:

1. **Step C (`generatedSubgroup_eq_top_of_charZero`)**: for every field `K` of characteristic `0`, every point `g : D.points K` lies in `D.generatedSubgroup K`.
2. **Step D (`span_weylTranslateDenom_eq_top`)**: the left Weyl translates `{D.weylTranslateDenom w | w ∈ W}` of the big-cell denominator generate the unit ideal of `D.coordRing`.
3. **Step E (`generatedSubgroup_eq_top_of_isLocalRing`, `exists_iwasawa`)**: over EVERY local commutative ring `A` (in particular every field `F` of arbitrary characteristic and every valuation subring `V`, including `𝒪[F]`), `D.generatedSubgroup A = ⊤`; hence full Iwasawa decomposition `G(F) = B⁺(F) * G(V)` holds over every valued field `F`.
4. **Hyperspecial Hecke triple (`isHeckeTriple_integralPoints`)**: for a non-Archimedean local field `F`, the integral points `G(𝒪[F]) ≤ G(F)` form a compact open subgroup, hence a diagonal Hecke triple `IsHeckeTriple ⊤ G(𝒪[F]) G(𝒪[F])`.

**Public declarations** (extracted from source; the module docstring lists none)

`mulEquiv_symm_map`, `map_mem_generatedSubgroup`, `isUnit_leading_minors_of_bigCell`, `generatedSubgroup_eq_top_of_charZero`, `weylTranslateDenom`, `eval_weylTranslateDenom`, `mem_borelSubgroup_of_map_mem_borelSubgroup`, `span_weylTranslateDenom_eq_top`, `generatedSubgroup_eq_top_of_isLocalRing`, `exists_iwasawa`, `mem_range_map_integer_iff`, `isHeckeTriple_integralPoints`

**Literature-linked results**

- *theorem, exact match* — Open covering of Z[G] by Weyl translates of the big cell, generation of G(A) by root subgroups and T(A) over any local ring A, Iwasawa decomposition, and hyperspecial Hecke pair. (5 declarations; Jantzen 2007; Steinberg 2016; Bruhat & Tits 1972)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### F-Rational Quotients of Cohen–Macaulay Rings Are Cohen–Macaulay

`PaperLib.RepresentationTheory.ModPGeometricSatake.ColonCapture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ColonCapture.lean) · 1 public theorems · 0 definitions · 1,111 lines

This module proves Part 2 of the Hochster–Huneke–Vélez theorem: every F-rational local ring `R` of characteristic `p` that is a homomorphic image of a Cohen–Macaulay ring `A` is Cohen–Macaulay (`RingTheory.IsFRationalLocal.isCohenMacaulay_of_surjective_isCohenMacaulay`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsFRationalLocal.isCohenMacaulay_of_surjective_isCohenMacaulay`

**Literature-linked results**

- *theorem, exact match* — Every F-rational local ring of prime characteristic that is a quotient of a Cohen–Macaulay ring is Cohen–Macaulay (via uniform colon capturing). (1 declaration; Hochster & Huneke 1990; Hochster & Huneke 1994; Vélez 1995)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*; [Hochster & Huneke 1994](https://doi.org/10.2307/2154942), *F-Regularity, Test Elements, and Smooth Base Change*; [Vélez 1995](https://doi.org/10.1016/s0021-8693(05)80010-9), *Openness of the F-rational locus and smooth base change*


### Elementary Chain Complexes, Mapping Cones, and `Ext` Dimension Shifting

`PaperLib.RepresentationTheory.ModPGeometricSatake.ColonCaptureHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ColonCaptureHomology.lean) · 23 public theorems · 19 definitions · 1,309 lines

This module provides the homological engine used for uniform colon capturing over a regular local ring `T` of dimension `m`:

1. An `ℕ`-indexed chain-complex structure `ChainCpx T`, its sign-free mapping cone `cone` and iterated cone `coneList`, cohomology annihilation `KillsCohomology`, and null-homotopy lifting.
2. Construction of finite free resolutions over `T` (`exists_finiteFreeResolution`) and the identification of their dual cohomology with `Ext` (`cohomSuccEquivExt`).
3. Dimension shifting for complexes with finite-length homology (`extMaxEquivCohomSucc`), yielding `Extᵐ_T(H₁(D), T) ≃ₗ[T] H^{m+1}(Hom_T(D, T))`.
4. The null-homotopy annihilation lemma (`annihilates_of_annihilates_extMax`): if a finite `T`-module `L` has `Extᵖ_T(L, T) = 0` for all `p < m` and `a : T` kills `Extᵐ_T(L, T)`, then `a` annihilates `L`.

**Public declarations** (extracted from source; the module docstring lists none)

`ChainCpx`, `dualD`, `cohomSucc`, `cyclesSub`, `boundariesSub`, `homol`, `KillsCohomology`, `cone`, `coneList`, `coneListX0Equiv`, `IsNullHomotopic`, `cohomSuccEquivExt`, `extMaxEquivCohomSucc`

**Literature-linked results**

- *theorem, exact match* — Existence of finite free resolutions over regular local rings (Hilbert–Serre syzygy) and top-Ext annihilation lemma for colon capturing. (4 declarations; Weibel 1994; Bruns & Herzog 1998; Hochster & Huneke 1990)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*


### Emerton–Kisin Mod-`p` Riemann–Hilbert Correspondence and Unit `𝒪_{F,X}`-Modules

`PaperLib.RepresentationTheory.ModPGeometricSatake.EmertonKisin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EmertonKisin.lean) · 41 public theorems · 38 definitions · 1,382 lines

Ring-level and scheme-level `𝒪_{F,X}`-modules, abelianness of `Endofunctor.Algebra` for additive left adjoint endofunctors (yielding `Abelian (FModuleCat X p hX)` and the canonical full subcategory `D^b_lfgu(𝒪_{F,X}) ⊂ D^b(Mod(𝒪_{F,X}))`), contravariant abelian/heart duality, Emerton–Kisin's mod-`p` Riemann–Hilbert correspondence (`megatheorem`), its `@[megatheorem_corollary]` consequences, and (under standard Lean axioms) base-case witnesses and counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`frobeniusFixedSubmodule`, `IsUnitFrobeniusEnd`, `isUnitFrobeniusEnd_of_bijective`, `isUnitFrobeniusEnd_powRingHom`, `subobjectOrderIsoOfEquivalence`, `quotientSubobjectOrderIsoOfAntiEquiv`, `subobjectOrderIsoDualOfAntiEquiv`, `simple_antiEquiv_iff`, `isArtinianNoetherianObject_antiEquiv_iff`, `antiEquivHeartEquivalence`, `antiEquivHeartEquivalence_shortExact`, `natCast_eq_zero_of_over_field`, `FModuleCat`, `pullback`, `IsUnitFModule`, `IsUnitFModule.of_iso`, `IsUnitFModule.pullback`, `IsLocallyFinitelyGeneratedUnit`, `IsLocallyFinitelyGeneratedUnit.of_iso`, `lfguObjectProperty`, `LFGUModCat`, `IsMinimalExtLFGU`, `HasDenseSupportLFGU`, `isFiniteType_unit`, `structureSheafFModule`, `isUnitFModule_structureSheafFModule`, `isLocallyFinitelyGeneratedUnit_structureSheafFModule`, `isLocallyFinitelyGeneratedUnit_of_isZero`, `isLocallyFinitelyGeneratedUnit_zero`, `isFiniteConstantEtaleModPSheaf_zero`, `IsFiniteConstantEtaleModPSheaf.biprod`, `IsLocalSystemEtaleModP.biprod`, `IsLocalSystemEtaleModP.kernel`, `IsLocalSystemEtaleModP.cokernel`, `localSystemEtaleModPProperty`, `LocalSystemEtaleModPCat`, `simple_localSystemEtaleModPCat_iff`, `IsConstructibleEtaleModP.biprod`, `boundedConstructibleObjectProperty`, `BoundedConstructibleDerived` …

**Literature-linked results**

- *theorem, exact match* — Simplicity criterion for mod-p étale local systems, finite length (Artinian and Noetherian) of the perverse heart, and embedding of lfgu modules in D^b_lfgu. (3 declarations; Emerton & Kisin 2018; Gabber 2004)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Emerton & Kisin 2018](https://doi.org/10.24033/ast.620), *The Riemann-Hilbert correspondence for unit F-crystals*; [Gabber 2004](https://doi.org/10.1515/9783110198133.2.711), *Notes on some t-structures*; [Beilinson, Bernstein & Deligne 2018](https://doi.org/10.24033/ast.1042), *Faisceaux Pervers*


### Topological invariance for Frobenius morphisms, birational conductors, and Noetherian domains

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtaleDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtaleDomain.lean) · 11 public theorems · 2 definitions · 1,427 lines

This module develops the Frobenius, fraction-field, birational-conductor, and Noetherian-domain steps of Grothendieck's topological invariance of the small étale site, proved purely under standard Lean axioms:

1. **Affine étale base change and localization helpers** (`smallEtaleBaseChange_Spec_iso_of_algEquiv`, `algebra_etale_localizationAway`, `baseChangeLocalizationAwayAlgEquiv`, `baseChangeLocalizationAwayAlgEquiv_apply_tmul`, `universallyInjective_of_comp`, `algEquiv_localizationAway_of_isOpenImmersion`, `local_lift_of_openImmersion_algEquiv`): identifying base changes and principal localizations of affine étale morphisms and open immersions.
2. **Iterated Frobenius and `p^e`-power invariance** (`essSurj_smallEtaleBaseChange_iterateFrobenius`, `essSurj_smallEtaleBaseChange_Spec_of_pow_mem`): essential surjectivity of `smallEtaleBaseChange` for iterated absolute Frobenius morphisms and characteristic-`p` extensions `T ↪ S` with `s ^ (p ^ e) ∈ T`.
3. **Fraction field pure inseparability** (`isPurelyInseparable_fractionRing_of_uh`): for an injective affine universal homeomorphism `R ↪ S` of domains, the induced fraction-field extension `FractionRing R →+* FractionRing S` is purely inseparable.
4. **Birational conductor reduction and Noetherian domain case** (`essSurj_smallEtaleBaseChange_Spec_of_birational`, `essSurj_smallEtaleBaseChange_Spec_of_domain`): conductor-ideal Ferrand patching for birational finite universal homeomorphisms and the prime/zero characteristic reduction for Noetherian domains.

**Public declarations** (extracted from source; the module docstring lists none)

`baseChangeLocalizationAwayAlgEquiv`, `essSurj_smallEtaleBaseChange_iterateFrobenius`, `essSurj_smallEtaleBaseChange_Spec_of_pow_mem`, `isPurelyInseparable_fractionRing_of_uh`, `essSurj_smallEtaleBaseChange_Spec_of_birational`, `essSurj_smallEtaleBaseChange_Spec_of_domain`

**Literature-linked results**

- *theorem, exact match* — Essential surjectivity of small étale base change along iterated Frobenius, birational universal homeomorphisms, and finite universal homeomorphisms of Noetherian domains. (4 declarations; Grothendieck 1971; Milne 1980; Ferrand 2003)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### Ferrand patching for étale algebras across Cartesian ring squares

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtaleFerrand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtaleFerrand.lean) · 1 public theorems · 9 definitions · 1,482 lines

Given a Cartesian square of commutative rings ``` R --> R₁ | | v v R₂ --> R₀ ``` with `R` Noetherian, `R → R₁` and `R₂ → R₀` surjective, and `R₂` finite over `R`, `AlgebraicGeometry.Scheme.Hom.ferrandPatchEtale` glues any pair of étale algebras `B₁ / R₁` and `B₂ / R₂` equipped with an `R₀`-algebra isomorphism `θ : R₀ ⊗[R₁] B₁ ≃ₐ[R₀] R₀ ⊗[R₂] B₂` to an étale `R`-algebra `B = {(b₁, b₂) ∈ B₁ × B₂ | θ (1 ⊗ₜ b₁) = 1 ⊗ₜ b₂}` whose base changes along `R → R₁` and `R → R₂` recover `B₁` and `B₂` compatibly with `θ`.

**Public declarations** (extracted from source; the module docstring lists none)

`ferrandPatchEtale`

**Literature-linked results**

- *theorem, exact match* — Ferrand patching theorem for étale algebras over Cartesian squares R → R_1 × R_2 → R_0 with R_1, R_0 quotients and R_2 finite over R. (1 declaration; Ferrand 2003)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### Zariski Gluing and Thickening Reduction for Small Étale Base Change

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtaleGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtaleGlue.lean) · 13 public theorems · 12 definitions · 1,236 lines

This module establishes the Zariski gluing, affine reduction, thickening, two-out-of-three, and nilradical reduction infrastructure for Grothendieck's topological invariance of the small étale site along universal homeomorphisms, under standard Lean axioms:

1. **Helpers on `X.Etale` and base change**: private categorical and pullback utilities for `Etale.forget`, `smallEtaleBaseChange`, and `Scheme.GlueData`.
2. **Zariski gluing of local étale lifts** (`exists_smallEtaleBaseChange_iso_of_local_lifts`, `essSurj_smallEtaleBaseChange_of_local_lifts`): for a universal homeomorphism `f : X ⟶ Y`, an étale `X`-scheme `Wh : WL ⟶ X` lies in the essential image of `f.smallEtaleBaseChange` whenever every point of `WL` admits an open neighborhood that lifts along `f`.
3. **Affine chart reduction and thickenings** (`essSurj_smallEtaleBaseChange_of_affine_lifts`, `essSurj_smallEtaleBaseChange_Spec_of_affine`, `essSurj_smallEtaleBaseChange_of_forall_Spec`, `essSurj_smallEtaleBaseChange_of_isThickening`): essential surjectivity of `f.smallEtaleBaseChange` reduces to lifting affine étale schemes along affine universal homeomorphisms `Spec.map φ`, and holds unconditionally for every thickening `i : X₀ ⟶ X`.
4. **Two-out-of-three and nilradical reduction** (`essSurj_smallEtaleBaseChange_of_iso`, `essSurj_smallEtaleBaseChange_comp`, `essSurj_smallEtaleBaseChange_of_comp_left`, `essSurj_smallEtaleBaseChange_of_comp_right`, `nilradical_le_comap`, `isUniversalHomeomorphism_Spec_quotient_nilradical`, `essSurj_smallEtaleBaseChange_Spec_of_quotient_nilradical`): essential surjectivity satisfies closure under isomorphisms and composition as well as left and right cancellation (when the first factor is a universal homeomorphism), reducing affine universal homeomorphisms to injective universal homeomorphisms between reduced rings.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_smallEtaleBaseChange_iso_of_local_lifts`, `essSurj_smallEtaleBaseChange_of_local_lifts`, `essSurj_smallEtaleBaseChange_of_affine_lifts`, `essSurj_smallEtaleBaseChange_Spec_of_affine`, `essSurj_smallEtaleBaseChange_of_forall_Spec`, `essSurj_smallEtaleBaseChange_of_isThickening`, `essSurj_smallEtaleBaseChange_of_iso`, `essSurj_smallEtaleBaseChange_comp`, `essSurj_smallEtaleBaseChange_of_comp_left`, `essSurj_smallEtaleBaseChange_of_comp_right`, `isUniversalHomeomorphism_Spec_quotient_nilradical`, `essSurj_smallEtaleBaseChange_Spec_of_quotient_nilradical`

**Literature-linked results**

- *theorem, exact match* — Zariski-local gluing of étale lifts and invariance of the small étale site under nilpotent thickenings / nilradical quotients. (4 declarations; Grothendieck 1971; Milne 1980)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*


### Grothendieck Topological Invariance of the Small Étale Site

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtaleInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtaleInvariance.lean) · 1 public theorems · 3 definitions · 1,370 lines

This module completes the pure-proof under standard Lean axioms of `AlgebraicGeometry.Scheme.Hom.essSurj_smallEtaleBaseChange_of_isUniversalHomeomorphism`:

1. Reduced Noetherian non-domain splitting (`essSurj_smallEtaleBaseChange_Spec_of_nondomain`).
2. Noetherian induction (`essSurj_smallEtaleBaseChange_Spec_of_noetherian_finite`) and full global assembly (`essSurj_smallEtaleBaseChange_of_isUniversalHomeomorphism_proof`).

**Public declarations** (extracted from source; the module docstring lists none)

`essSurj_smallEtaleBaseChange_of_isUniversalHomeomorphism_proof`

**Literature-linked results**

- *theorem, exact match* — Essential surjectivity of small étale base change along any universal homeomorphism of schemes. (1 declaration; Grothendieck 1971; Milne 1980; Ferrand 2003)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### Noetherian finite limit descent for affine universal homeomorphisms

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtaleLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtaleLimit.lean) · 2 public theorems · 16 definitions · 1,096 lines

This module reduces essential surjectivity of `smallEtaleBaseChange` for injective affine universal homeomorphisms between arbitrary reduced rings to the Noetherian finite case.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_noetherian_finite_universalHomeomorphism_etale_descent`, `essSurj_smallEtaleBaseChange_Spec_of_forall_noetherian_finite`

**Literature-linked results**

- *theorem, exact match* — Reduction of essential surjectivity of small étale base change to finite universal homeomorphisms of Noetherian rings via filtered colimits. (2 declarations; Grothendieck 1971; Milne 1980)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*


### Ferrand Shrinking, Quotient Pullbacks, and Local Lifting Helpers

`PaperLib.RepresentationTheory.ModPGeometricSatake.EtalePatchShrink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/EtalePatchShrink.lean) · 18 public theorems · 3 definitions · 1,432 lines

This module provides affine-patching, shrinking, local-lifting, and closed-quotient gluing infrastructure for étale morphisms of schemes, proved purely under standard Lean axioms:

1. **Quotient pullback, flat fiber-product, domain-transfer, and localization helpers**: base change along closed immersions (`isPullback_Spec_quotient_ideal`), universal homeomorphism and finiteness preservation, flat fiber products (`flat_fiberProduct_of_quotient_inf_eq_bot`), reduced domain transfer (`isDomain_of_reduced_uh_domain`), and `pbLiftTensor` localization maps.
2. **Ferrand's common-affine-open shrinking lemma** (`ferrand_shrink_common_open`, Ferrand Lemme 5.2): shrinking étale neighborhoods over `Spec R₁` and `Spec R₂` to matching affine charts over `Spec R₀`.
3. **Local lifting along `Localization.Away a`** (`localizationAwayEquivQuotient`, `isPullback_Spec_localizationAway`, `local_lift_away_categorical`, `local_lift_away_of_mul_eq_zero`): lifting étale neighborhoods when `a * b = 0` from the quotient `R ⧸ span {b}`.
4. **Non-domain closed-quotient gluing** (`nondomain_build_glue_hom`): gluing compatible ring maps on closed quotients `S ⧸ J₁` and `S ⧸ J₂` with `J₁ ⊓ J₂ = ⊥` and `J₀ = J₁ ⊔ J₂` into an `S`-algebra map `C →ₐ[S] S ⊗[R] B`.

**Public declarations** (extracted from source; the module docstring lists none)

`pbLiftTensor`, `localizationAwayEquivQuotient`, `nondomain_build_glue_hom`

**Literature-linked results**

- *theorem, close match* — Flatness of fiber products across vanishing-intersection quotient squares and shrinking/gluing lemmas for Ferrand étale descent. (4 declarations; Ferrand 2003; Grothendieck 1971)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### Normality, Single-Parameter-Ideal Criterion, and Faithfully Flat Descent for $F$-Rational Rings

`PaperLib.RepresentationTheory.ModPGeometricSatake.FRationalNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/FRationalNormal.lean) · 13 public theorems · 1 definitions · 847 lines

This module establishes the first pillar of Hochster–Huneke's and Vélez's theory of $F$-rational local rings in prime characteristic `p`:

1. Every ideal generated by a subsystem of parameters in an $F$-rational local ring is tightly closed, whence every $F$-rational local ring is reduced, an integral domain, and integrally closed.
2. In a Cohen–Macaulay local ring of prime characteristic `p`, tight closedness of a single parameter ideal implies tight closedness of every parameter ideal (Hochster–Huneke 1994, Theorem 4.2(b)), proved via power permanence, single-generator regular-sequence colon exchange, and prime avoidance.
3. Faithfully flat local descent of $F$-rationality along flat local homomorphisms of Noetherian local rings.

**Public declarations** (extracted from source; the module docstring lists none)

`isTightlyClosed_iInf`, `frobeniusBracketPow_ofList`, `map_frobeniusBracketPow`, `isTightlyClosed_map_ringEquiv_iff`, `IsFRationalLocal`, `IsFRationalLocal.isNoetherianRing`, `IsFRationalLocal.isTightlyClosed_of_isListSystemOfParameters`, `isFRationalLocal_iff_of_ringEquiv`, `IsFRationalLocal.isTightlyClosed_of_isSubsystemOfParameters`, `IsFRationalLocal.isReduced`, `IsFRationalLocal.isDomain`, `IsFRationalLocal.isIntegrallyClosed`, `isFRationalLocal_of_isCohenMacaulay_of_exists_isTightlyClosed`, `IsFRationalLocal.of_flat_localHom`

**Literature-linked results**

- *theorem, exact match* — Every F-rational local ring is a normal domain; single parameter-ideal criterion for Cohen–Macaulay local rings; and descent along flat local homomorphisms. (5 declarations; Hochster & Huneke 1990; Hochster & Huneke 1994; Vélez 1995)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*; [Hochster & Huneke 1994](https://doi.org/10.2307/2154942), *F-Regularity, Test Elements, and Smooth Base Change*; [Vélez 1995](https://doi.org/10.1016/s0021-8693(05)80010-9), *Openness of the F-rational locus and smooth base change*


### Projective Serre Vanishing and Frobenius-Split Cohomology Vanishing

`PaperLib.RepresentationTheory.ModPGeometricSatake.FRegularVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/FRegularVanishing.lean) · 1 public theorems · 12 definitions · 1,003 lines

Standalone pure-proof under standard Lean axioms of higher structure-sheaf cohomology vanishing for projective schemes over a field of characteristic $p$ whose global sections of invertible sheaves split iterated Frobenius pushforwards (the cohomological half of K. E. Smith's theorem on globally $F$-regular projective varieties).

**Main results**

- `AlgebraicGeometry.subsingleton_cohomology_succ_of_projectiveOver_split`: for a nonempty projective scheme $X$ over a field $k$ of prime characteristic $p$ such that every nonzero morphism $\mathcal{O}_X \to L$ into an invertible sheaf splits after some iterated Frobenius pushforward, $H^{i+1}(X, \mathcal{O}_X) = 0$ for all $i \in \mathbb{N}$. Proved directly via projective Serre vanishing on $\mathrm{Proj}(\mathrm{Sym}_k M)$ (Serre's Theorem A and descending induction on cohomological degree).

**Literature-linked results**

- *theorem, exact match* — Vanishing of H^{i+1}(X, O_X) for projective varieties in characteristic p whose iterated Frobenius pushforwards split via Serre vanishing. (1 declaration; Mehta & Ramanathan 1985; Smith 2000; Brion & Kumar 2005)

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mehta & Ramanathan 1985](https://doi.org/10.2307/1971368), *Frobenius Splitting and Cohomology Vanishing for Schubert Varieties*; [Smith 2000](https://doi.org/10.1307/mmj/1030132733), *Globally F-regular varieties: applications to vanishing theorems for quotients of Fano varieties*


### Homological algebra for Ferrand patching

`PaperLib.RepresentationTheory.ModPGeometricSatake.FerrandHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/FerrandHomology.lean) · 8 public theorems · 7 definitions · 771 lines

This module isolates the homological algebra and diagram chases underlying Ferrand's flatness criterion for the pullback algebra `B = B₁ ×_{B₀} B₂` across a Cartesian square of rings `R → R₁ × R₂ → R₀` with `R₂ → R₀` surjective:

- `lTensor_rTensor_apply`: commutation of `lTensor` and `rTensor` on tensor elements.
- `complexBoundaries` and `complexHomology`: boundaries and homology `ker f / im g` of a 3-term complex `A →ₗ[S] C →ₗ[S] D`.
- `homologyLTensorEquiv`: flat left tensoring commutes with homology of a 3-term complex.
- `homologyBaseChangeMap` and `homologyRTensorMap`: functorial maps on homology induced by base change `S → T` and by `R`-linear maps `M₁ →ₗ[R] M₀`.
- `ferrandMap1`, `ferrandMap2`, and `ferrand_diff_inj_surj`: if `f₁ - f₂ : T₁ × T₂ → T₀` is injective (resp. bijective) and `B₁`, `B₂` are flat with `θ : R₀ ⊗[R₁] B₁ ≃ₐ[R₀] R₀ ⊗[R₂] B₂`, then the induced base-change difference map `(B₁ ⊗[R₁] T₁) × (B₂ ⊗[R₂] T₂) → (R₀ ⊗[R₂] B₂) ⊗[R₀] T₀` is injective (resp. surjective).
- `ferrand_ring_homology_exact`: diagram chase on a 3-step exact complex of flat `R`-modules giving injectivity on `H₁` and bijectivity on `H₂` for `R → R₁ × R₂ → R₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`complexBoundaries`, `complexHomology`, `homologyLTensorEquiv`, `homologyBaseChangeMap`, `homologyRTensorMap`, `ferrandMap1`, `ferrandMap2`

**Literature-linked results**

- *theorem, close match* — Exactness of the Ferrand pullback complex across a Milnor Cartesian square of rings. (2 declarations; Ferrand 2003; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### Strong Monoidality, Exactness, and Functoriality of Comodule Corestriction

`PaperLib.RepresentationTheory.ModPGeometricSatake.FrobeniusTwist.Corestrict` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/FrobeniusTwist/Corestrict.lean) · 45 public theorems · 16 definitions · 759 lines

This module equips the ambient comodule category `TauCeti.ComoduleCat R C` with its diagonal monoidal and symmetric monoidal structures and develops the categorical properties of comodule corestriction along coalgebra and bialgebra homomorphisms on both `TauCeti.ComoduleCat` and `TauCeti.FGComoduleCat`:

1. **Monoidal and symmetric monoidal structure on `ComoduleCat R C`**: for any `R`-bialgebra `C`, `ComoduleCat.{u, v, u} R C` carries the diagonal tensor product monoidal structure (`TauCeti.ComoduleCat.instMonoidalCategory`), and when `C` is commutative it inherits the tensor-product swap symmetric monoidal structure (`TauCeti.ComoduleCat.instBraidedCategory`, `TauCeti.ComoduleCat.instSymmetricCategory`) compatible with `forget₂` to `SemimoduleCat R`.
2. **Functoriality and module-theoretic preservation of corestriction**: for any coalgebra homomorphism `f : C →ₗc[R] D`, corestriction on `ComoduleCat` and `FGComoduleCat` commutes strictly with `forget₂` to `SemimoduleCat R` and `ModuleCat R`, preserves `Module.Free`, `Module.Finite`, `Module.Projective`, and `Module.finrank`, and satisfies natural identity and composition isomorphisms (`corestrictIdIso`, `corestrictCompIso`) whose components act as the identity on underlying carriers.
3. **Exactness and strong monoidality of corestriction**: over a commutative ring `R`, corestriction is additive and preserves finite colimits unconditionally, and preserves finite limits (hence is exact) over `R`-flat coalgebras (with `IsNoetherianRing R` on `FGComoduleCat`). Along any `R`-bialgebra homomorphism `F : H₁ →ₐc[R] H₂`, `corestrict F.toCoalgHom` carries a canonical strong monoidal functor structure on both `ComoduleCat` and `FGComoduleCat` (`instMonoidalCorestrict`, `corestrictMonoidalFunctor`) whose unit and tensorator comparisons (`corestrictEpsilonIso`, `corestrictMuIso`) act as identities on underlying carriers.

**Main declarations**

- `TauCeti.ComoduleCat.instMonoidalCategory`, `TauCeti.ComoduleCat.instBraidedCategory`, `TauCeti.ComoduleCat.instSymmetricCategory`: diagonal monoidal and symmetric monoidal structures on `ComoduleCat R C`.
- `TauCeti.ComoduleCat.corestrictIdIso`, `TauCeti.ComoduleCat.corestrictCompIso`, `TauCeti.ComoduleCat.instPreservesFiniteColimitsCorestrict`, `TauCeti.ComoduleCat.instPreservesFiniteLimitsCorestrict`, `TauCeti.ComoduleCat.instMonoidalCorestrict`: functoriality, exactness, and strong monoidality of `ComoduleCat.corestrict`.
- `TauCeti.FGComoduleCat.corestrictIdIso`, `TauCeti.FGComoduleCat.corestrictCompIso`, `TauCeti.FGComoduleCat.instPreservesFiniteColimitsCorestrict`, `TauCeti.FGComoduleCat.instPreservesFiniteLimitsCorestrict`, `TauCeti.FGComoduleCat.corestrictEpsilonIso`, `TauCeti.FGComoduleCat.corestrictMuIso`, `TauCeti.FGComoduleCat.instMonoidalCorestrict`, `TauCeti.FGComoduleCat.corestrictMonoidalFunctor`: functoriality, exactness, and strong monoidality of `FGComoduleCat.corestrict` along `BialgHom`.

**Literature-linked results**

- *theorem, exact match* — Preservation of underlying projective modules and finite ranks under comodule corestriction. (3 declarations; Montgomery 1993; Waterhouse 1979)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Frobenius Twist Functors, Torus Weight Dilation, and Formal Character Frobenius Law

`PaperLib.RepresentationTheory.ModPGeometricSatake.FrobeniusTwist.Twist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/FrobeniusTwist/Twist.lean) · 37 public theorems · 11 definitions · 665 lines

This module develops finite-field Frobenius twist functors on comodules, torus weight-scaling bialgebra endomorphisms, exact weight-space dilation under corestriction, and the modulo-`p` formal character Frobenius power law:

1. **Iterated Frobenius bialgebra endomorphisms and Frobenius twist functors**: `TauCeti.iterateFrobeniusBialgHom K S r : S →ₐc[K] S` raises elements of a commutative `K`-bialgebra over a finite field `K` to the `(#K) ^ r`-th power, inducing the strong monoidal Frobenius twist endofunctors `TauCeti.ComoduleCat.frobeniusTwist`, `TauCeti.ComoduleCat.frobeniusTwistIter`, `TauCeti.FGComoduleCat.frobeniusTwist`, and `TauCeti.FGComoduleCat.frobeniusTwistIter` with natural unit and additive-composition isomorphisms (`frobeniusTwistIterZeroIso`, `frobeniusTwistIterAddIso`).
2. **Torus weight-scaling bialgebra endomorphisms and characteristic-`p` Frobenius coincidence**: `MonoidAlgebra.powBialgHom R G n` (sending `single g r ↦ single (g ^ n) r`) and its additive counterpart `AddMonoidAlgebra.nsmulBialgHom R Λ n` (sending `single lam r ↦ single (n • lam) r`) coincide over `ZMod p` for `[Fact p.Prime]` with `TauCeti.frobeniusBialgHom` and `TauCeti.iterateFrobeniusBialgHom` at exponents `p` and `p ^ r`.
3. **Weight-space dilation, formal character Frobenius law, and rank-`1` torus witnesses**: transport of group-like elements `CoalgHom.mapGroupLike` with `GroupLike.weightSpace c ≤ GroupLike.weightSpace (f.mapGroupLike c)` under `Comodule.Corestrict`, exact weight-projection summation and weight-space supremum decomposition `weightSpace R H (Corestrict (mapDomainBialgHom R φ).toCoalgHom M) h = ⨆ (g : G) (_ : φ g = h), weightSpace R G M g` over any `CommSemiring R` (specializing to `powBialgHom` and injective weight-scaling maps), the modulo-`p` formal character Frobenius power law on `AddMonoidAlgebra ℤ Λ` (contrasted with non-equality over `ℤ`), and `[Nontrivial]` positive/negative witnesses on `G = Multiplicative ℤ` showing weight dilation `{1, -1} ↦ {p, -p}` and vanishing at weight `1`.

**Main declarations**

- `TauCeti.iterateFrobeniusBialgHom`, `TauCeti.ComoduleCat.frobeniusTwist`, `TauCeti.ComoduleCat.frobeniusTwistIter`, `TauCeti.FGComoduleCat.frobeniusTwist`, `TauCeti.FGComoduleCat.frobeniusTwistIter`, `TauCeti.FGComoduleCat.frobeniusTwistIterZeroIso`, `TauCeti.FGComoduleCat.frobeniusTwistIterAddIso`: iterated finite-field Frobenius bialgebra endomorphisms and strong monoidal Frobenius twist functors on `ComoduleCat` and `FGComoduleCat`.
- `MonoidAlgebra.powBialgHom`, `AddMonoidAlgebra.nsmulBialgHom`, `TauCeti.frobeniusBialgHom_monoidAlgebra_zmod_eq_powBialgHom`, `TauCeti.iterateFrobeniusBialgHom_monoidAlgebra_zmod_eq_powBialgHom`, `TauCeti.frobeniusBialgHom_addMonoidAlgebra_zmod_eq_nsmulBialgHom`, `TauCeti.iterateFrobeniusBialgHom_addMonoidAlgebra_zmod_eq_nsmulBialgHom`: torus weight-scaling bialgebra endomorphisms and characteristic-`p` Frobenius coincidence over `ZMod p`.
- `CoalgHom.mapGroupLike`, `GroupLike.weightSpace_le_corestrict`, `TauCeti.Comodule.weightProj_corestrict_mapDomainBialgHom`, `TauCeti.Comodule.weightSpace_corestrict_mapDomainBialgHom`, `TauCeti.Comodule.weightSpace_corestrict_powBialgHom`, `AddMonoidAlgebra.mapRingHom_zmod_mapDomain_nsmul_eq_pow`, `AddMonoidAlgebra.mapDomain_nsmul_one_add_single_ne_pow`, `TauCeti.Comodule.multiplicativeInt_powBialgHom_weight_witness`: exact weight-space dilation under corestriction, modulo-`p` formal character Frobenius power law, and torus witnesses.

**Literature-linked results**

- *theorem, exact match* — Weight-space scaling V^[r]_{p^r λ} = V_λ under Frobenius twist and the Freshman's-dream formal character power law. (3 declarations; Jantzen 2007; Steinberg 1963)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Steinberg 1963](https://doi.org/10.1017/s0027763000011016), *Representations of Algebraic Groups*


### Gabber's Mod-`p` Perverse `t`-Structure and Étale Mod-`p` Sheaf Foundations

`PaperLib.RepresentationTheory.ModPGeometricSatake.GabberPerverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/GabberPerverse.lean) · 63 public theorems · 25 definitions · 1,244 lines

Canonical étale mod-`p` sheaf, local-system, retrocompact constructibility, Artinian–Noetherian heart, and Gabber middle-perverse `t`-structure foundations over `Mathlib`/`TauCeti`/`PaperLib`, including unconditional proofs (under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`) of Grothendieck's topological invariance of the small étale site, open-dense local-system constancy on integral normal schemes, uniqueness of Gabber's middle-perverse `t`-structure, base-case witnesses, and sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`IsArtinianNoetherianObject`, `IsArtinianNoetherianObject.of_iso`, `isArtinianNoetherianObject_iff_of_iso`, `IsSubquotient`, `IsSubquotient.refl`, `IsSubquotient.of_mono`, `IsSubquotient.of_epi`, `IsSubquotient.of_iso_left`, `IsSubquotient.of_iso_right`, `instPreservesFilteredColimitsOfSizeForgetModuleCat`, `instAB5OfSizeModuleCat`, `subsingleton_H1_smallEtaleZMod_of_artinSchreier`, `subsingleton_H_succ_smallEtaleZMod_of_artinSchreier`, `EtaleModPSheaf`, `instAdditiveSmallEtalePushforward`, `instAdditiveSmallEtalePullback`, `instPreservesFiniteColimitsSmallEtalePullback`, `smallEtalePushforwardIdIso`, `smallEtalePushforwardCompIso`, `smallEtalePullbackIdIso`, `smallEtalePullbackCompIso`, `IsConstantEtaleModPSheaf`, `IsConstantEtaleModPSheaf.of_iso`, `IsConstantEtaleModPSheaf.pullback`, `IsFiniteConstantEtaleModPSheaf`, `IsFiniteConstantEtaleModPSheaf.isConstant`, `IsFiniteConstantEtaleModPSheaf.of_iso`, `IsFiniteConstantEtaleModPSheaf.pullback`, `IsLocalSystemEtaleModP`, `IsLocalSystemEtaleModP.of_iso`, `IsFiniteConstantEtaleModPSheaf.isLocalSystem`, `IsLocalSystemEtaleModP.pullback`, `IsConstructibleEtaleModP`, `IsConstructibleEtaleModP.of_iso`, `IsLocalSystemEtaleModP.isConstructible`, `IsBoundedConstructibleEtaleModP`, `IsBoundedConstructibleEtaleModP.of_iso`, `IsIntermediateExtPerverse`, `IsMiddlePerverseLE`, `isMiddlePerverseLE_spec_field_iff` …

**Literature-linked results**

- *theorem, exact match* — Uniqueness of aisles, co-aisles, and heart for Gabber's mod-p middle-perverse t-structure. (3 declarations; Gabber 2004; Beilinson, Bernstein & Deligne 2018)
- *theorem, exact match* — Grothendieck's topological invariance of the small étale site, induced equivalence of étale sheaf categories and cohomology along universal homeomorphisms, and constancy of mod-p local systems extending across open dense subsets of normal schemes. (6 declarations; Grothendieck 1971; Milne 1980)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*; [Gabber 2004](https://doi.org/10.1515/9783110198133.2.711), *Notes on some t-structures*; [Beilinson, Bernstein & Deligne 2018](https://doi.org/10.24033/ast.1042), *Faisceaux Pervers*


### Mod-`p` Iwahori–Hecke Algebra and Extended Demazure Basis

`PaperLib.RepresentationTheory.ModPGeometricSatake.IwahoriHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/IwahoriHecke.lean) · 17 public theorems · 5 definitions · 894 lines

Constructs the standard Iwahori–Bruhat basis `T_x = [I n_x I]` of the mod-`p` Iwahori–Hecke algebra `𝕋 ⊤ I (ZMod p)` for a `ChevalleyDatum D` over a non-Archimedean local field `F` of residue characteristic `p`, establishes its Iwahori–Matsumoto relations, lifts `PaperLib.ZeroHeckeAlgebra` into `𝕋 ⊤ I (ZMod p)`, and constructs the extended Demazure basis `iwahoriDemazureBasis`:

1. **Iwahori–Matsumoto relations**:
- `iwahoriHeckeBasis_simple_mul_eq`: `T_{s_a} * T_x = T_{s_a x}` when `ℓ(x) ≤ ℓ(s_a x)`.
- `iwahoriHeckeBasis_simple_mul_self`: `T_{s_a} * T_{s_a} = -T_{s_a}` in `𝕋 ⊤ I (ZMod p)`.
- `iwahoriHeckeBasis_mul_alcoveStab_right`, `iwahoriHeckeBasis_alcoveStab_mul_left`: `T_x * T_ω = T_{x ω}` and `T_ω * T_x = T_{ω x}` for `ω ∈ Ω_D`.
2. **Zero-Hecke algebra lift**: `iwahoriZeroHeckeHom` sending `barPiW cs u ↦ T_u` and `piW cs u ↦ ∑_{v ≤ u} T_v`.
3. **Extended Demazure basis**: `iwahoriDemazureBasis F p x = ∑_{y ≤_ext x} T_y` satisfying `iwahoriDemazureBasis_mul : D_x * D_y = D_{x ⋆ y}`.

**Public declarations** (extracted from source; the module docstring lists none)

`iwahoriHeckeBasis`, `iwahoriHeckeBasis_def`, `heckeCoset_iwahori_eq_of_affineWeylProj_eq`, `iwahoriHeckeBasis_eq_single_of_affineWeylProj_eq`, `iwahoriHeckeBasis_one`, `heckeCoset_iwahori_injective`, `iwahoriHeckeBasis_injective`, `iwahoriHeckeBasis_simple_mul_eq`, `iwahoriHeckeBasis_simple_mul_self`, `iwahoriHeckeBasis_mul_alcoveStab_right`, `iwahoriHeckeBasis_alcoveStab_mul_left`, `iwahoriZeroHeckeHom`, `iwahoriZeroHeckeHom_barPi`, `iwahoriZeroHeckeHom_barPiW`, `iwahoriZeroHeckeHom_piW`, `extBruhatIicFinset`, `mem_extBruhatIicFinset`, `iwahoriDemazureBasis`, `iwahoriDemazureBasis_def`, `iwahoriDemazureBasis_eq_zeroHecke_mul`, `iwahoriDemazureBasis_mul`

**Literature-linked results**

- *theorem, exact match* — Mod-p Iwahori–Matsumoto relations T_s T_x = T_{sx} (l(sx) > l(x)) and T_s^2 = -T_s (since q ≡ 0 mod p), identifying the affine subalgebra with the 0-Hecke algebra. (5 declarations; Iwahori & Matsumoto 1965; Norton 1979; Vignéras 2005)

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Norton 1979](https://doi.org/10.1017/s1446788700012453), *0-Hecke algebras*; [Vignéras 2005](https://doi.org/10.1007/s00208-004-0592-4), *Pro-p-Iwahori Hecke ring and supersingular F̄_p-representations*


### The Herzig–Henniart–Vignéras Local Mod-`p` Spherical Satake Isomorphism

`PaperLib.RepresentationTheory.ModPGeometricSatake.LocalSatake` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/LocalSatake.lean) · 59 public theorems · 29 definitions · 983 lines

Formalizes the local mod-`p` spherical Satake isomorphism for split reductive groups over non-Archimedean local fields on canonical `Mathlib`/`TauCeti` carriers (`RootPairing.Base`, `HeckeCosetModule` / `𝕋 Δ H R`, `TauCeti.DynkinType.ChevalleyDatum`, `IsNonarchimedeanLocalField`).

**Public declarations** (extracted from source; the module docstring lists none)

`dominantCoweightSubmonoid`, `mem_dominantCoweightSubmonoid_iff`, `antiDominantCoweightSubmonoid`, `mem_antiDominantCoweightSubmonoid_iff`, `neg_mem_antiDominantCoweightSubmonoid_iff`, `CoweightDominanceLE`, `coweightDominanceLE_def`, `coweightDominanceLE_iff`, `coweightDominanceLE_refl`, `CoweightDominanceLE.trans`, `CoweightDominanceLE.antisymm`, `IsLongestWeylInvolution`, `isLongestWeylInvolution_def`, `isLongestWeylInvolution_iff`, `apply_apply`, `mem_dominant_iff`, `mem_antiDominant_iff`, `coweightDominanceLE_iff`, `antiDominantDominantEquiv`, `coe_antiDominantDominantEquiv_apply`, `coe_antiDominantDominantEquiv_symm_apply`, `dominantToAntiDominantAlgEquiv`, `dominantToAntiDominantAlgEquiv_single`, `lowerIntervalOfUpper`, `mem_lowerIntervalOfUpper_iff`, `dominantSatakeEquiv`, `dominantSatakeEquiv_single_one`, `mul_comm_of_satakeEquiv`, `mul_smul_comm`, `subsingleton_decompQuotient_of_normal`, `single_mul_single_of_normal`, `hyperspecialSubgroup`, `mem_hyperspecialSubgroup_iff`, `cocharacterElement`, `cocharacterElement_zero`, `cocharacterElement_add`, `cocharacterElement_mul`, `cocharacterElement_unit_mem_hyperspecialSubgroup`, `coordinateSimpleCoroot`, `cocharacterElement_coordinateSimpleCoroot` …

**Literature-linked results**

- *theorem, exact match* — The Herzig–Henniart–Vignéras mod-p spherical Satake algebra isomorphism between the mod-p spherical Hecke algebra and the dominant coweight monoid algebra. (4 declarations; Herzig 2011; Henniart & Vignéras 2013; Gross 1998)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Herzig 2011](https://doi.org/10.1112/s0010437x10004951), *A Satake isomorphism in characteristic p*; [Henniart & Vignéras 2013](https://doi.org/10.1515/crelle-2013-0021), *A Satake isomorphism for representations modulo p of reductive groups over local fields*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*


### Mod-`p` Spherical Satake Isomorphism

`PaperLib.RepresentationTheory.ModPGeometricSatake.ModPSatake` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/ModPSatake.lean) · 26 public theorems · 12 definitions · 1,257 lines

Establishes the Herzig–Henniart–Vignéras mod-`p` spherical Satake isomorphism for a `ChevalleyDatum D` over a non-Archimedean local field `F` of residue characteristic `p`:

1. **Spherical-to-Iwahori embedding** (`sphericalToIwahori`): maps each spherical double coset `[K g K]` to the sum of the Iwahori double cosets `[I x I]` partitioning `K g K`. Using `[K : I] ≡ 1 (mod p)` (`cast_relIndex_iwahoriSubgroup_eq_one`) and the left-coset module pullback `leftCosetPullback`, we prove that `sphericalToIwahori` is an injective, multiplicative `ZMod p`-linear map `𝕋 ⊤ K (ZMod p) →ₗ[ZMod p] 𝕋 ⊤ I (ZMod p)`.
2. **Lusztig–Kato elements and Demazure identification** (`sphericalToIwahori_sum_upperInterval`): for each anti-dominant coweight `μ ∈ X_*(T)_-`, the spherical Lusztig–Kato sum `∑_{lam ≥ μ} [K lam(π) K]` maps under `sphericalToIwahori` to the extended Demazure basis element `D_{w₀ t_{-μ}} ∈ 𝕋 ⊤ I (ZMod p)`.
3. **Mod-`p` Satake isomorphism** (`modPSatakeAlgEquiv`): from the Demazure multiplication law `D_{w₀ t_{-μ}} * D_{w₀ t_{-ν}} = D_{w₀ t_{-(μ+ν)}}` and upper-triangularity for coroot dominance, `AddMonoidAlgebra (ZMod p) D.antiDomSubmonoid →ₐ[ZMod p] 𝕋 ⊤ K (ZMod p)` is a `ZMod p`-algebra isomorphism whose inverse is the mod-`p` Satake transform `𝒮`.

**Public declarations** (extracted from source; the module docstring lists none)

`iwahoriCellsOf`, `mem_iwahoriCellsOf_iff`, `mem_iwahoriCellsOf_iff_mk_eq`, `sphericalToIwahoriFun`, `sphericalToIwahoriFun_apply`, `sphericalToIwahori`, `sphericalToIwahori_apply`, `sphericalToIwahori_single`, `sphericalToIwahori_injective`, `sphericalToIwahori_mul`, `antiDomSubmonoid`, `mem_antiDomSubmonoid_iff`, `antiDomUpperInterval`, `mem_antiDomUpperInterval`, `mem_antiDomUpperInterval_self`, `antiDomUpperInterval_zero`, `card_antiDomUpperInterval_lt`, `cartanBasis`, `cartanBasis_def`, `cartanBasis_zero`, `longestWeylAct`, `longestWeylAct_apply_self`, `longestWeylAct_trans_self`, `longestWeylAct_simpleCorootCoord`, `longestWeylAct_dominant_iff`, `longestWeylAct_posCorootCone_iff`, `cartanBasis_longestWeylAct`, `sphericalToIwahori_sum_upperInterval`, `sum_upperInterval_zero`, `sum_upperInterval_mul`, `satakeInvHom`, `satakeInvHom_single`, `satakeInvHom_bijective`, `modPSatakeAlgEquiv`, `modPSatakeAlgEquiv_symm_single`

**Literature-linked results**

- *theorem, exact match* — Injectivity of the spherical-to-Iwahori map (since [K : I] ≡ 1 mod p), upper-interval expansion of inverse Satake elements, and bijectivity of the mod-p Satake map. (4 declarations; Herzig 2011; Henniart & Vignéras 2013)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Herzig 2011](https://doi.org/10.1112/s0010437x10004951), *A Satake isomorphism in characteristic p*; [Henniart & Vignéras 2013](https://doi.org/10.1515/crelle-2013-0021), *A Satake isomorphism for representations modulo p of reductive groups over local fields*


### Open-Dense Étale Local-System Constancy on Integral Normal Schemes

`PaperLib.RepresentationTheory.ModPGeometricSatake.NormalEtaleProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/NormalEtaleProof.lean) · 1 public theorems · 15 definitions · 958 lines

This module proves that on an integral normal scheme `X`, any small étale `ZMod p`-sheaf `F` that is locally constant in the étale topology and becomes constant on a nonempty open subscheme `j : U ⟶ X` is already constant on `X`.

**Main declarations**

- `AlgebraicGeometry.Scheme.exists_iso_constantSheaf_of_isOpenImmersion_normal`

**Literature-linked results**

- *theorem, exact match* — An étale local system on an integral normal scheme that restricts to a constant sheaf on a nonempty open subscheme is globally constant (surjectivity of π_1(U) → π_1(X)). (1 declaration; Grothendieck 1971; Milne 1980)

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Étales et Groupe Fondamental (SGA 1)*


### Finite-Projective Dual Coalgebra Comodule Equivalence and Transition Compatibility

`PaperLib.RepresentationTheory.ModPGeometricSatake.Reconstruction.DualCoalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Reconstruction/DualCoalgebra.lean) · 33 public theorems · 18 definitions · 622 lines

Duality between left modules over a finite projective `k`-algebra `E` and right comodules over its convolution dual coalgebra `TauCeti.ConvolutionDual k E`, together with functoriality under algebra transition maps and the Tannakian comodule comparison functor:

- Proves the module finiteness equivalence `Module.Finite.iff_base_of_finite` over finite `k`-algebras and upgrades double-dual evaluation to the `k`-algebra isomorphism `TauCeti.ConvolutionDual.evalAlgEquiv : E ≃ₐ[k] ConvolutionDual k (ConvolutionDual k E)`.
- Constructs `TauCeti.Comodule.ofDualCoalgModule`, the category equivalences `TauCeti.ComoduleCat.dualCoalgEquivalence` (`ModuleCat E ≌ ComoduleCat k E*`) and `TauCeti.FGComoduleCat.dualCoalgEquivalence` (`FGModuleCat E ≌ FGComoduleCat k E*`) preserving underlying `k`-modules and `k`-linear maps, and the `k`-linear morphism equivalence `TauCeti.ComoduleCat.dualCoalgHomLinearEquiv`.
- Proves exact and natural compatibility between scalar restriction along `φ : E₁ →ₐ[k] E₂` and comodule corestriction along `TauCeti.ConvolutionDual.mapAlgHom k φ`, and defines the Tannakian comodule comparison functor `CategoryTheory.tannakianComoduleFunctor`.

**Main declarations**

- `Module.Finite.iff_base_of_finite`: equivalence between `Module.Finite E M` and `Module.Finite k M` over a finite `k`-algebra `E`.
- `TauCeti.ConvolutionDual.evalLinearEquiv`, `TauCeti.ConvolutionDual.evalAlgEquiv`: double-dual evaluation `k`-algebra isomorphism for finite projective `k`-algebras.
- `TauCeti.Comodule.ofDualCoalgModule`, `TauCeti.Comodule.ofDualCoalgModule_restrictScalars_eq_corestrict`: canonical dual-coalgebra comodule structure and object-level compatibility with corestriction.
- `TauCeti.ComoduleCat.fromModuleCatFunctor`, `TauCeti.ComoduleCat.toModuleCatFunctor`, `TauCeti.ComoduleCat.dualCoalgEquivalence`, `TauCeti.ComoduleCat.dualCoalgHomLinearEquiv`, `TauCeti.ComoduleCat.restrictScalarsFromModuleCatIso`, `TauCeti.ComoduleCat.restrictScalars_comp_fromModuleCatFunctor_eq`: bundled comodule equivalence and transition compatibility.
- `TauCeti.FGComoduleCat.fromFGModuleCatFunctor`, `TauCeti.FGComoduleCat.toFGModuleCatFunctor`, `TauCeti.FGComoduleCat.dualCoalgEquivalence`, `TauCeti.FGComoduleCat.fgRestrictScalarsFunctor`, `TauCeti.FGComoduleCat.restrictScalarsFromFGModuleCatIso`: finitely generated comodule equivalence and transition compatibility.
- `CategoryTheory.instProjectiveEndMulOpposite`, `CategoryTheory.tannakianComoduleFunctor`, `CategoryTheory.instAdditiveTannakianComoduleFunctor`: Tannakian comodule comparison functor.

**Literature-linked results**

- *theorem, exact match* — Compatibility intertwining restriction of scalars along algebra maps E_1 → E_2 with corestriction of comodules along dual coalgebra maps E_2^* → E_1^*. (2 declarations; Deligne & Milne 1982; Montgomery 1993)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Positive-Characteristic Singularities, Strict Henselization Ascent, and Rational Pushforward

`PaperLib.RepresentationTheory.ModPGeometricSatake.Singularities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Singularities.lean) · 54 public theorems · 9 definitions · 1,129 lines

Positive-characteristic singularity theory on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers for mod-$p$ geometric Satake applications.

**Public declarations** (extracted from source; the module docstring lists none)

`ringKrullDim_algebra_eq`, `isCohenMacaulay_algebra_iff`, `isReduced_algebra_iff`, `isDomain_and_isIntegrallyClosed_algebra_iff`, `isCohenMacaulay_iff_of_smooth_surjective`, `isNormalScheme_iff_of_etale_surjective`, `frobeniusPowerIdeal`, `frobeniusPowerIdeal_def`, `pow_mem_frobeniusPowerIdeal`, `frobeniusPowerIdeal_bot`, `IsTightlyClosed`, `isTightlyClosed_iff`, `isTightlyClosed_of_isField`, `isTightlyClosed_field`, `IsParameterIdeal`, `isParameterIdeal_iff`, `isParameterIdeal_bot_of_ringKrullDim_eq_zero`, `IsFRationalLocalRing`, `isFRationalLocalRing_iff`, `isFRationalLocalRing_of_isField`, `isFRationalLocalRing_field`, `IsStronglyFRegularLocalRing`, `isStronglyFRegularLocalRing_iff`, `isStronglyFRegularLocalRing_of_isField`, `isStronglyFRegularLocalRing_field`, `Hom.pushforwardUnit`, `Hom.pushforwardUnit_def`, `Hom.pushforwardUnit_val_app_apply`, `Hom.isIso_pushforwardUnit_id`, `IsFRational`, `isFRational_iff`, `natCast_top_eq_zero_of_over_field`, `IsGloballyFRegular`, `isGloballyFRegular_iff`, `HasRationalSingularities`, `hasRationalSingularities_iff`, `exists_surjective_ringHom_isCohenMacaulay_stalk_of_locallyOfFiniteType`, `velez_hochster_huneke_fRational`, `smith_globallyFRegular_vanishing`, `isDomain` …

**Literature-linked results**

- *theorem, exact match* — Normality and Cohen–Macaulayness of F-rational schemes, smooth/étale invariance (Vélez), and implication from global F-regularity to F-rationality and higher cohomology vanishing (Smith). (6 declarations; Hochster & Huneke 1990; Vélez 1995; Smith 1997; Smith 2000)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*; [Hochster & Huneke 1994](https://doi.org/10.2307/2154942), *F-Regularity, Test Elements, and Smooth Base Change*; [Smith 1997](https://doi.org/10.1353/ajm.1997.0007), *F-rational rings have rational singularities*; [Smith 2000](https://doi.org/10.1307/mmj/1030132733), *Globally F-regular varieties: applications to vanishing theorems for quotients of Fano varieties*; [Vélez 1995](https://doi.org/10.1016/s0021-8693(05)80010-9), *Openness of the F-rational locus and smooth base change*


### Unitriangular Highest-Weight Characters, Root-Cone Dominance, and Basis Transition

`PaperLib.RepresentationTheory.ModPGeometricSatake.Steinberg.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Steinberg/Basic.lean) · 53 public theorems · 8 definitions · 608 lines

This module develops the foundational formal-character and root-cone order infrastructure underlying the Donkin–Steinberg theory in modular representation theory and the mod-`p` geometric Satake equivalence:

1. **Unitriangular highest-weight characters**: `Finsupp.IsUnitriangularBelow` and `AddMonoidAlgebra.IsUnitriangularBelow` cut out finitely supported formal characters `χ` with coefficient `1` at a highest weight `lam` and support bounded above by `lam`, while `Finsupp.IsHighestWeightCharOn` and `AddMonoidAlgebra.IsHighestWeightCharOn` package indexed highest-weight character systems over a subset `Ω ⊆ Λ`.
2. **Linear independence and unitriangular basis transition**: for any partial order `Λ` and ring `R` (specializing to `ℤ`), any nonempty finite linear combination of a highest-weight character system achieves a nonzero leading coefficient at a maximal active weight, establishing `R`-linear independence (`ℤ`-linear independence) and existence and uniqueness of unitriangular basis transition coefficients between two highest-weight character systems with matching span.
3. **Root-cone dominance partial order**: on the weight lattice `M` of an integral root pairing `P : RootPairing ι ℤ M N` equipped with a base `b : P.Base`, `RootPairing.Base.DominanceLE` (`μ ≤ lam ↔ lam - μ ∈ Q⁺`) and the type synonym `RootPairing.DominanceWeight` equip `M` with its canonical translation-invariant cancellative root-cone dominance partial order (`TauCeti.posRootCone`).

**Main declarations**

- `Finsupp.IsUnitriangularBelow`, `Finsupp.IsHighestWeightCharOn`, `AddMonoidAlgebra.IsUnitriangularBelow`, `AddMonoidAlgebra.IsHighestWeightCharOn`: unitriangular formal characters and highest-weight character systems.
- `Finsupp.apply_sum_eq_of_isUnitriangularBelow`, `Finsupp.exists_maximal_apply_sum_eq_of_isHighestWeightCharOn`, `Finsupp.linearIndependent_of_isHighestWeightCharOn`, `Finsupp.existsUnique_transition_of_isHighestWeightCharOn`, `AddMonoidAlgebra.exists_maximal_coeff_sum_eq_of_isHighestWeightCharOn`, `AddMonoidAlgebra.linearIndependent_of_isHighestWeightCharOn`, `AddMonoidAlgebra.linearIndependent_int_of_isHighestWeightCharOn`, `AddMonoidAlgebra.existsUnique_transition_of_isHighestWeightCharOn`, `AddMonoidAlgebra.existsUnique_transition_int_of_isHighestWeightCharOn`: maximal-weight leading term, linear independence, and unitriangular basis transition.
- `RootPairing.Base.DominanceLE`, `RootPairing.DominanceWeight`, `RootPairing.DominanceWeight.toDominance`, `RootPairing.DominanceWeight.ofDominance`: root-cone dominance relation and translation-invariant cancellative `PartialOrder` synonym on weights.

**Literature-linked results**

- *theorem, exact match* — Linear independence and unique unitriangular Z-basis transition between highest-weight character families. (4 declarations; Jantzen 2007; Humphreys 1972)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Humphreys 2006](https://doi.org/10.1017/cbo9780511525940), *Modular Representations of Finite Groups of Lie Type*


### Donkin–Steinberg Character Factorization and Base-`p` Digit Formulas

`PaperLib.RepresentationTheory.ModPGeometricSatake.Steinberg.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Steinberg/Factorization.lean) · 22 public theorems · 2 definitions · 476 lines

This module develops the multiplicative highest-weight closure, Donkin–Steinberg tensor character products, and base-`p` digit / Steinberg specializations over weight lattices:

1. **Donkin–Steinberg tensor character products**: for digit characters `digits : ℕ → AddMonoidAlgebra R Λ`, `AddMonoidAlgebra.donkinSteinbergChar p r digits` forms the tensor character product `∏ k ∈ Finset.range r, nsmulBialgHom R Λ (p ^ k) (digits k)`.
2. **Multiplicative closure and modulo-`p` Frobenius factorization**: over any additive commutative monoid `Λ` equipped with a translation-invariant cancellative partial order (`[IsCancelAdd Λ] [IsOrderedAddMonoid Λ]`, satisfied both by `ℕ` and by `RootPairing.DominanceWeight b`), `AddMonoidAlgebra.IsUnitriangularBelow` is closed under `1`, convolution multiplication, finite products, injective `n`-scaling `AddMonoidAlgebra.nsmulBialgHom`, and `r`-fold Donkin–Steinberg products `donkinSteinbergChar`, and modulo-`p` reduction turns `donkinSteinbergChar` into the product of `(p ^ k)`-th powers.
3. **Base-`p` digit and Steinberg specializations with `SL₂` witnesses**: transporting characters along `RootPairing.Base.dominanceCharEquiv` specializes `isUnitriangularBelow_donkinSteinbergChar` to `Alcove`'s base-`p` digit expansion `pBaseDigit b` and Steinberg weights `steinbergWeight p r ρ₀`, accompanied by `[Nontrivial]` positive and negative witnesses on `SL₂` (`slTwoBase`).

**Main declarations**

- `AddMonoidAlgebra.donkinSteinbergChar`, `AddMonoidAlgebra.donkinSteinbergChar_def`, `AddMonoidAlgebra.donkinSteinbergChar_zero`, `AddMonoidAlgebra.donkinSteinbergChar_succ`, `AddMonoidAlgebra.donkinSteinbergChar_one`: Donkin–Steinberg tensor character product and recursion API.
- `AddMonoidAlgebra.isUnitriangularBelow_one`, `AddMonoidAlgebra.IsUnitriangularBelow.mul`, `AddMonoidAlgebra.isUnitriangularBelow_prod`, `AddMonoidAlgebra.IsUnitriangularBelow.map_nsmulBialgHom`, `AddMonoidAlgebra.isUnitriangularBelow_donkinSteinbergChar`, `AddMonoidAlgebra.isUnitriangularBelow_donkinSteinbergChar_of_isAddTorsionFree`, `AddMonoidAlgebra.mapRingHom_zmod_donkinSteinbergChar`: multiplicative and scaling closure, Donkin–Steinberg highest-weight character theorem, and modulo-`p` Frobenius factorization.
- `RootPairing.Base.dominanceCharEquiv`, `RootPairing.Base.isUnitriangularBelow_donkinSteinbergChar_pBaseDigit`, `RootPairing.Base.isUnitriangularBelow_donkinSteinbergChar_steinbergWeight`, `RootPairing.Base.slTwo_dominanceLE_witness`, `RootPairing.Base.slTwo_donkinSteinberg_char_witness`: dominance character-ring transport, base-`p` digit and Steinberg specializations, and `SL₂` witnesses.

**Literature-linked results**

- *theorem, exact match* — Preservation of highest-weight unitriangularity under Steinberg–Donkin Frobenius-twisted tensor character products. (4 declarations; Steinberg 1963; Donkin 1993; Jantzen 2007)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 2006](https://doi.org/10.1017/cbo9780511525940), *Modular Representations of Finite Groups of Lie Type*; [Steinberg 1963](https://doi.org/10.1017/s0027763000011016), *Representations of Algebraic Groups*; [Donkin 1993](https://doi.org/10.1007/bf02571640), *On tilting modules for algebraic groups*


### Highest-Weight Tilting Summand Multiplicity and Single-Summand Extraction

`PaperLib.RepresentationTheory.ModPGeometricSatake.Steinberg.Tilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/Steinberg/Tilting.lean) · 4 public theorems · 0 definitions · 331 lines

This module develops the additive-categorical tilting multiplicity and single-summand extraction theorems on top of unitriangular formal characters:

1. **Additive biproduct character formula**: `CategoryTheory.map_biproduct_of_additive` evaluates any isomorphism-invariant additive invariant `ch : A → B` vanishing on zero objects on a finite biproduct `⨁ j : J, f j` as `∑ j : J, ch (f j)`.
2. **Highest-weight tilting summand multiplicity and single-summand extraction**: in any preadditive category `A` with finite biproducts and an isomorphism-invariant additive character `ch : A → AddMonoidAlgebra ℤ Λ`, if `M ≅ ⨁ (s : Σ i : I, Fin (m i)), T (μ s.1)` has unitriangular character below `lam` relative to a highest-weight object family `T`, then `lam` occurs with total multiplicity `1` and all active summand weights satisfy `μ i ≤ lam` (`CategoryTheory.tilting_multiplicity_of_isUnitriangularBelow`); if no strictly smaller weight occurs with positive multiplicity, all other multiplicities vanish, `ch M = ch (T lam)`, and `Nonempty (M ≅ T lam)` (`CategoryTheory.tilting_single_summand_iso_of_isUnitriangularBelow`).
3. **`[Nontrivial]` categorical witness in `FGModuleCat ℚ`**: `CategoryTheory.fgModuleCat_rat_tilting_single_summand_witness` instantiates single-summand extraction on finite-dimensional `ℚ`-vector spaces using the dimension character.

**Main declarations**

- `CategoryTheory.map_biproduct_of_additive`: additive invariant of a finite biproduct.
- `CategoryTheory.tilting_multiplicity_of_isUnitriangularBelow`: highest-weight summand multiplicity `1` and weight upper bound for biproduct decompositions.
- `CategoryTheory.tilting_single_summand_iso_of_isUnitriangularBelow`: single-summand categorical isomorphism extraction `Nonempty (M ≅ T lam)`.
- `CategoryTheory.fgModuleCat_rat_tilting_single_summand_witness`: `[Nontrivial]` witness in `FGModuleCat ℚ`.

**Literature-linked results**

- *theorem, close match* — Highest-weight multiplicity-one extraction and single-summand criterion for indecomposable tilting modules via unitriangular characters. (3 declarations; Donkin 1993; Jantzen 2007)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 2006](https://doi.org/10.1017/cbo9780511525940), *Modular Representations of Finite Groups of Lie Type*; [Donkin 1993](https://doi.org/10.1007/bf02571640), *On tilting modules for algebraic groups*


### Vélez Smooth Ascent for $F$-Rational Rings

`PaperLib.RepresentationTheory.ModPGeometricSatake.VelezSmoothAscent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/VelezSmoothAscent.lean) · 3 public theorems · 0 definitions · 1,486 lines

This file proves the smooth ascent half of Vélez's theorem on $F$-rational rings (J. D. Vélez, *J. Algebra* **172** (1995), Theorem 3.1):

1. **Polynomial ascent**: for any prime `Q` of `MvPolynomial (Fin n) A` lying over a prime `p` of `A`, if `A_p` is $F$-rational and Cohen–Macaulay, then `(A[X₁, …, Xₙ])_Q` is $F$-rational and Cohen–Macaulay.
2. **Étale ascent**: for any étale ring homomorphism `A → B` and prime `q` of `B` lying over `p` of `A`, if `A_p` is $F$-rational and Cohen–Macaulay, then `B_q` is $F$-rational.
3. **Smooth stalk ascent**: for any smooth morphism of schemes `f : X ⟶ Y` and point `x : X`, if `𝒪_{Y, f x}` is $F$-rational and Cohen–Macaulay (in characteristic `p`), then `𝒪_{X, x}` is $F$-rational.

**Public declarations** (extracted from source; the module docstring lists none)

`isFRationalLocal_and_isCohenMacaulay_localization_mvPolynomial`, `isFRationalLocal_localization_etale`, `isFRationalLocal_stalk_of_smooth`

**Literature-linked results**

- *theorem, exact match* — Ascent of F-rationality under polynomial extensions, étale ring homomorphisms, and smooth morphisms of schemes (Vélez 1995). (3 declarations; Vélez 1995; Hochster & Huneke 1994)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Vélez 1995](https://doi.org/10.1016/s0021-8693(05)80010-9), *Openness of the F-rational locus and smooth base change*; [Hochster & Huneke 1994](https://doi.org/10.2307/2154942), *F-Regularity, Test Elements, and Smooth Base Change*


### Mirković–Vilonen Total Fiber Functors and Dual-Torus Comodule Lifts

`PaperLib.RepresentationTheory.ModPGeometricSatake.WeightFunctor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/WeightFunctor/Basic.lean) · 35 public theorems · 14 definitions · 416 lines

This module constructs the Mirković–Vilonen total fiber functor attached to a coweight-graded weight functor together with the canonical right `MonoidAlgebra R (Multiplicative Λ)`-comodule structure on direct sums of weight spaces:

1. **Mirković–Vilonen total fiber functor**: for `F : C ⥤ GradedObject Λ D`, defines `F.mvTotalFiber := F ⋙ GradedObject.total Λ D`, the canonical weight-summand inclusions `F.ιMVWeight`, strong and braided monoidal functor structures inherited from `GradedObject.total`, and single-degree recovery isomorphisms `mvTotalFiberSingleIso` and `mvTotalFiberSingle₀Iso`.
2. **Canonical dual-torus comodule lift**: equips `⨁ μ : Λ, X μ` with the diagonal right `MonoidAlgebra R (Multiplicative Λ)`-coaction `DirectSum.torusCoact`, proves weight-space recovery (`DirectSum.torusWeightSpace_eq_range_lof`, `DirectSum.torusWeightSpaceLinearEquiv`), and lifts this construction to functors `CategoryTheory.GradedObject.torusComoduleFunctor` and `CategoryTheory.GradedObject.fgTorusComoduleFunctor` (via the finitely supported degreewise-finite object property `CategoryTheory.GradedObject.isFiniteGradedModule`).

**Main declarations**

- `CategoryTheory.Functor.mvTotalFiber`, `CategoryTheory.Functor.ιMVWeight`, `CategoryTheory.Functor.ιMVWeight_def`, `CategoryTheory.Functor.mvTotalFiberLaxMonoidal`, `CategoryTheory.Functor.mvTotalFiberMonoidal`, `CategoryTheory.Functor.mvTotalFiberBraided`, `CategoryTheory.GradedObject.mvTotalFiberSingleIso`, `CategoryTheory.GradedObject.mvTotalFiberSingle₀Iso`.
- `DirectSum.torusCoact`, `DirectSum.torusComodule`, `DirectSum.torusWeightSpace_eq_range_lof`, `DirectSum.torusWeightSpaceLinearEquiv`, `DirectSum.torusComoduleHom`.
- `CategoryTheory.GradedObject.directSumRestrictLinearEquiv`, `CategoryTheory.GradedObject.torusComoduleFunctor`, `CategoryTheory.GradedObject.isFiniteGradedModule`, `CategoryTheory.GradedObject.module_finite_directSum_of_isFiniteGradedModule`, `CategoryTheory.GradedObject.fgTorusComoduleFunctor`.

**Literature-linked results**

- *theorem, exact match* — Identification of dual-torus weight spaces with the graded summands F_μ and finite generation for finitely supported graded modules. (2 declarations; Mirković & Vilonen 2007; Waterhouse 1979)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mirković & Vilonen 2007](https://doi.org/10.4007/annals.2007.166.95), *Geometric Langlands duality and representations of algebraic groups over commutative rings*; [Zhu 2017](https://doi.org/10.1090/pcms/024/02), *An introduction to affine Grassmannians and the geometric Satake equivalence*; [Richarz 2014](https://doi.org/10.4171/dm/445), *A new approach to the geometric Satake equivalence*


### Ambient Dual-Torus Equivalence and Strong Braided Monoidality

`PaperLib.RepresentationTheory.ModPGeometricSatake.WeightFunctor.TorusEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ModPGeometricSatake/WeightFunctor/TorusEquivalence.lean) · 9 public theorems · 10 definitions · 653 lines

This module establishes the `R`-linear braided strong monoidal equivalence between coweight-graded `R`-modules and right `MonoidAlgebra R (Multiplicative Λ)`-comodules over any commutative ring `R`:

1. **Day-convolution compatibility**: constructs the canonical `R`-linear isomorphism `torusComoduleTensorLinearEquiv` identifying `(⨁ μ, X μ) ⊗[R] (⨁ ν, Y ν) ≃ₗ[R] ⨁ κ, (X ⊗ Y) κ`, verifies comodule-coaction compatibility (`torusComoduleTensorLinearEquiv_map_coact`), and packages the resulting comodule isomorphism `torusComoduleTensorIso`.
2. **Ambient dual-torus equivalence**: constructs the inverse weight-space grading functor `torusWeightFunctor`, proves `R`-linearity and additivity of both `torusComoduleFunctor` and `torusWeightFunctor`, constructs the unit and counit natural isomorphisms (`torusUnitIso`, `torusCounitIso`) via `weightSpaceDirectSumLinearEquiv`, and packages the categorical equivalence `torusComoduleEquivalence`.
3. **Strong and braided monoidal structure**: constructs the unit comparison isomorphism `torusComoduleEpsilonIso` and equips `torusComoduleFunctor R Λ` with its strong monoidal (`instMonoidalTorusComoduleFunctor`) and braided strong monoidal (`instBraidedTorusComoduleFunctor`) functor instances.

**Main declarations**

- `CategoryTheory.GradedObject.torusTensorFwd`, `CategoryTheory.GradedObject.torusTensorBwd`, `CategoryTheory.GradedObject.torusComoduleTensorLinearEquiv`, `CategoryTheory.GradedObject.torusComoduleTensorLinearEquiv_map_coact`, `CategoryTheory.GradedObject.torusComoduleTensorIso`.
- `CategoryTheory.GradedObject.instAdditiveTorusComoduleFunctor`, `CategoryTheory.GradedObject.instLinearTorusComoduleFunctor`, `CategoryTheory.GradedObject.torusWeightFunctor`, `CategoryTheory.GradedObject.instAdditiveTorusWeightFunctor`, `CategoryTheory.GradedObject.instLinearTorusWeightFunctor`, `CategoryTheory.GradedObject.weightSpaceDirectSumLinearEquiv`, `CategoryTheory.GradedObject.torusUnitIso`, `CategoryTheory.GradedObject.torusCounitIso`, `CategoryTheory.GradedObject.torusComoduleEquivalence`.
- `CategoryTheory.GradedObject.torusComoduleEpsilonIso`, `CategoryTheory.GradedObject.instMonoidalTorusComoduleFunctor`, `CategoryTheory.GradedObject.instBraidedTorusComoduleFunctor`.

**Literature-linked results**

- *theorem, exact match* — Coaction compatibility of the Day-convolution tensor isomorphism and direct-sum weight-space decomposition of comodules over R[Λ]. (2 declarations; Waterhouse 1979; Montgomery 1993)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


