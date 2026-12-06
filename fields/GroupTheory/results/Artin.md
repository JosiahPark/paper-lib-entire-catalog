# Artin

Area `PaperLib.GroupTheory.Artin` of DeepMind's PaperLib: 14 modules, 617 public theorems, 222 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrieskornSaitoParabolic/DeligneCenterParabolic` | 75 | Deligne's Center, Garside Torsion-Freeness, and Van der Lek Parabolic Embeddings |
| `BrieskornSaitoParabolic/SphericalFolding/OrbitFolding` | 52 | Charney's Unique GCD-Free Fractions, Parabolic Containment, and Crisp's Orbit-Folding |
| `BrieskornSaitoParabolic/SphericalFolding/TypeBFolding` | 25 | Crisp's Symmetrical Subgroup Theorem for `A(Bₙ) → A(A_{2n-1})` |
| `GarsideGreedyNormalForm/ElrifaiMortonConjugacy` | 89 | Group-of-Fractions Word Problem and Elrifai--Morton Super-Summit-Set Conjugacy |
| `GarsideGreedyNormalForm/GarsideNormalForm` | 110 | Left-Greedy and Right-Greedy Normal Forms in Garside Monoids |
| `RAAGCliqueHilbertServat/SalvettiGrowthServatius` | 35 | RAAG Cartier--Foata Growth, Salvetti Euler Characteristic, and Servatius Decomposition |
| `RightAngledArtin/AbelianBlock` | 1 | Simultaneous Block Decomposition of Abelian Subgroups in Right-Angled Artin Groups |
| `RightAngledArtin/OuterAut/CycleObstruction` | 1 | Cycle Obstruction for Pure Symmetric Outer Automorphism Groups |
| `RightAngledArtin/OuterAut/DayWadeEquiv` | 1 | Day--Wade Isomorphism for Acyclic Support Graphs |
| `RightAngledArtin/OuterAut/PartialConjRewrite` | 60 | Word Length, Minimal Conjugators, and Laurence's Generation Theorem for `PSA(A(Γ))` |
| `RightAngledArtin/OuterAut/ToinetPresentation` | 11 | Toinet's Presentation of the Pure Symmetric Automorphism Group `PSA(A(Γ))` |
| `RightAngledInvolutionWord/InvolutionNormalForm` | 71 | Universal Coxeter Involution Words, Parity Kernel, and Torsion Classification |
| `RightAngledInvolutionWord/RightAngledTrace` | 21 | Right-Angled Coxeter Quotients and Tits Commutation-Trace Normal Forms |
| `RightAngledPositive/TraceMonoid` | 65 | Positive Right-Angled Artin (Cartier--Foata Trace) Monoids and Artin--Tits Groups |

### Deligne's Center, Garside Torsion-Freeness, and Van der Lek Parabolic Embeddings

`PaperLib.GroupTheory.Artin.BrieskornSaitoParabolic.DeligneCenterParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/BrieskornSaitoParabolic/DeligneCenterParabolic.lean) · 75 public theorems · 16 definitions · 1,387 lines

This module establishes three structural theorems for spherical Artin–Tits groups and positive Artin–Tits monoids over standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Deligne–Brieskorn–Saito center** (`sphericalArtin_deligneDelta_centralPower`): LCM properties of `deligneDeltaMonoid`, Garside conjugation, center iff, and infinite-order central square.
2. **Garside torsion-freeness** (`sphericalArtin_torsionFree_garside`): `LeftGroupDvd M` admits finite nonempty infima `leftGroupFinsetInf`, yielding `IsMulTorsionFree (ArtinGroup M)`.
3. **Van der Lek & LCM-closed parabolic embeddings** (`artinParabolic_retraction_injective`): injectivity, divisor/GCD/LCM closure, left retraction, even-label and spherical injectivity. Witnesses and sharpness examples are provided for $A_1$, $A_2$, $A_3$, $I_2(\infty)$, and rank 0.

**Public declarations** (extracted from source; the module docstring lists none)

`longestElement`, `length_mul_longestElement_add_length`, `length_longestElement_mul_add_length`, `longestElement_eq_of_forall_length_add`, `longestElement_mul_self`, `inv_longestElement`, `matsumotoLift`, `matsumotoLift_def`, `matsumotoLift_simple`, `toCoxeterGroup_matsumotoLift`, `deligneDeltaMonoid`, `deligneDeltaMonoid_def`, `deligneDelta`, `deligneDelta_def`, `toCoxeterGroup_deligneDelta`, `wordLen_deligneDeltaMonoid`, `deligneDeltaMonoid_isRightLcmSet_range_gen`, `deligneDeltaMonoid_isLeftLcmSet_range_gen`, `deligneDeltaMonoid_mul_simpleLift`, `deligneDelta_mul_matsumotoLift`, `deligneDelta_mem_center_iff`, `deligneDelta_sq_mem_center`, `orderOf_deligneDelta_sq`, `infinite_zpowers_deligneDelta_sq`, `sphericalArtin_deligneDelta_centralPower`, `deligneDelta_mem_center_A1`, `deligneDelta_A2_witness`, `deligneDelta_isEmpty_sharpness`, `LeftGroupDvd`, `leftGroupDvd_def`, `leftGroupDvd_iff`, `leftGroupDvd_refl`, `leftGroupDvd_trans`, `leftGroupDvd_mul_left_iff`, `leftGroupDvd_antisymm_of_injective`, `leftGroupPartialOrder`, `leftGroupPartialOrder_le`, `leftGroupPartialOrder_le_iff`, `isLeftGcd_mul_left`, `leftGroupInf` …

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Davis 2008](https://doi.org/10.1515/9781400845941), *The Geometry and Topology of Coxeter Groups*; [Brieskorn & Saito 1972](https://doi.org/10.1007/bf01406235), *Artin-Gruppen und Coxeter-Gruppen*; [Deligne 1972](https://doi.org/10.1007/bf01406236), *Les immeubles des groupes de tresses généralisés*; [Paris 2002](https://doi.org/10.1007/s00014-002-8353-z), *Artin monoids inject in their groups*


### Charney's Unique GCD-Free Fractions, Parabolic Containment, and Crisp's Orbit-Folding

`PaperLib.GroupTheory.Artin.BrieskornSaitoParabolic.SphericalFolding.OrbitFolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/BrieskornSaitoParabolic/SphericalFolding/OrbitFolding.lean) · 52 public theorems · 17 definitions · 1,489 lines

This module formalizes Charney's unique GCD-free fraction theorem, parabolic containment of canonical fractions, and Crisp's orbit-folding theorem for spherical Artin--Tits groups over standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Charney's unique GCD-free positive-monoid fraction theorem**: every element `h` of a spherical Artin--Tits group `ArtinGroup M` admits a unique right fraction `ι(h₁) * ι(h₂)⁻¹` with `IsRightGcd h₁ h₂ 1` (`charneyRightNum`, `charneyRightDen`) and a unique left fraction `ι(g₁)⁻¹ * ι(g₂)` with `IsLeftGcd g₁ g₂ 1` (`charneyLeftDen`, `charneyLeftNum`).
2. **Parabolic containment and automorphism equivariance**: `h` lies in the standard parabolic subgroup generated by `T` iff its numerator and denominator lie in the parabolic positive submonoid `Set.range (parabolicMonoidHom M T)` (`mem_parabolicSubgroup_iff_charneyRight`), and diagram automorphisms commute with the canonical fraction maps (`charneyRight_reindexEquiv`).
3. **Crisp's orbit-folding theorem**: for any group `G` acting by diagram automorphisms on a spherical Coxeter matrix `M` with orbit fundamental elements `orbitDeltaMonoid`, the fixed-point submonoid is generated by the orbit fundamental elements, the induced monoid folding map is injective onto `A⁺(M)^G`, and whenever the quotient matrix `M'` is spherical the group folding map gives `ArtinGroup M' ≃* A(M)^G` (`orbitFoldingGroupEquiv`).

**Public declarations** (extracted from source; the module docstring lists none)

`leftDvd_deligneDeltaMonoid_pow`, `rightDvd_deligneDeltaMonoid_pow`, `dvd_deligneDeltaMonoid_pow_max`, `hasRightLcm_of_finite`, `hasLeftLcm_of_finite`, `existsUnique_isRightLcm_of_finite`, `existsUnique_isLeftLcm_of_finite`, `existsUnique_charneyRightFraction`, `existsUnique_charneyLeftFraction`, `charneyRightNum`, `charneyRightDen`, `charneyLeftDen`, `charneyLeftNum`, `toArtinGroup_charneyRightNum_mul_inv`, `isRightGcd_charneyRightNum_charneyRightDen`, `rightGcd_charneyRightNum_charneyRightDen`, `charneyRightFraction_eq_of`, `inv_toArtinGroup_charneyLeftDen_mul`, `isLeftGcd_charneyLeftDen_charneyLeftNum`, `leftGcd_charneyLeftDen_charneyLeftNum`, `charneyLeftFraction_eq_of`, `charneyRightNum_toArtinGroup`, `charneyRightDen_toArtinGroup`, `charneyLeftDen_toArtinGroup`, `charneyLeftNum_toArtinGroup`, `parabolicSubgroup_eq_range`, `charneyRight_parabolicGroupHom`, `mem_parabolicSubgroup_iff_charneyRight`, `charneyLeft_parabolicGroupHom`, `mem_parabolicSubgroup_iff_charneyLeft`, `artinGroupReindexEquiv`, `artinGroupReindexEquiv_gen`, `artinGroupReindexEquiv_symm_gen`, `artinGroupReindexEquiv_toArtinGroup`, `charneyRight_reindexEquiv`, `charneyLeft_reindexEquiv`, `monoidPermAct`, `monoidPermAct_gen`, `groupPermAct`, `groupPermAct_gen` …

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Brieskorn & Saito 1972](https://doi.org/10.1007/bf01406235), *Artin-Gruppen und Coxeter-Gruppen*; [Deligne 1972](https://doi.org/10.1007/bf01406236), *Les immeubles des groupes de tresses généralisés*


### Crisp's Symmetrical Subgroup Theorem for `A(Bₙ) → A(A_{2n-1})`

`PaperLib.GroupTheory.Artin.BrieskornSaitoParabolic.SphericalFolding.TypeBFolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/BrieskornSaitoParabolic/SphericalFolding/TypeBFolding.lean) · 25 public theorems · 12 definitions · 1,089 lines

This module specializes Crisp's orbit-folding theorem (`OrbitFolding`) to the order-reversing diagram involution `reversalInvolution n` on `CoxeterMatrix.A (2 * n - 1)`, establishing Crisp's symmetrical subgroup isomorphism `ArtinGroup (CoxeterMatrix.B n) ≃* typeAFixedSubgroup n` (`typeBFoldingGroupEquiv`) together with low-rank, fraction-uniqueness, and parabolic sharpness witnesses, over standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`reversalInvolution`, `reversalInvolution_apply`, `reversalInvolution_apply_apply`, `coxeterMatrix_A_reversalInvolution`, `typeAFlipAutMonoid`, `typeAFlipAutGroup`, `typeAFlipAutMonoid_gen`, `typeAFlipAutGroup_gen`, `typeAFlipAutMonoid_sq`, `typeAFlipAutGroup_sq`, `typeAFixedSubmonoid`, `mem_typeAFixedSubmonoid_iff`, `typeAFixedSubgroup`, `mem_typeAFixedSubgroup_iff`, `typeBFoldGenMonoid`, `typeBFoldGenMonoid_eq`, `typeBFoldGen`, `typeBFoldGen_eq`, `typeBFoldGenMonoid_braid_and_lcm`, `typeBFoldingMonoidHom`, `typeBFoldingMonoidHom_gen`, `typeBFoldingGroupHom`, `typeBFoldingGroupHom_gen`, `typeBFoldingGroupHom_comp_toArtinGroup`, `typeAFlipAction`, `typeAFlipAction_apply`, `coxeterMatrix_A_typeAFlipAction`, `typeBFoldingProj`, `typeBFoldingProj_eq`, `typeBFoldingProj_orbit_match`, `typeBFoldingMonoidHom_injective_and_range`, `typeBFoldingGroupHom_injective_and_range`, `typeBFoldingGroupEquiv`, `coe_typeBFoldingGroupEquiv`, `typeBFolding_rank_one`, `typeBFolding_B2_A3_sym_and_asym`, `charneyRight_A2_parabolic_sharpness`

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Group-of-Fractions Word Problem and Elrifai--Morton Super-Summit-Set Conjugacy

`PaperLib.GroupTheory.Artin.GarsideGreedyNormalForm.ElrifaiMortonConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/GarsideGreedyNormalForm/ElrifaiMortonConjugacy.lean) · 89 public theorems · 25 definitions · 1,395 lines

Completes Garside algorithmic theory on `GarsideNormalForm` under standard Lean axioms:

1. **Fractions and Word Problem**: `leftGreedyNormalForm`, computable syntactic normal form `synthNormalForm` (`Computable (synthNormalForm tbl)`), Ore fractions, `Group.HasSolvableWordProblem`, and `garside_embedsIn_groupOfFractions_decidableWord`.
2. **Invariants and Duality**: `groupLeftDvd`, `garsideInf`, `garsideSup`, `garsideCanonLen`, inversion duality, and `garsideInf_le_garsideSup_of_isConj`.
3. **Super-Summit Conjugacy**: `cycling`, `decycling`, finite nonempty `SuperSummitSet`, `isConj_iff_superSummitSet_eq`, and witnesses (`TwistedNatProd`, `Multiplicative ℤ`).

**Public declarations** (extracted from source; the module docstring lists none)

`leftGreedyNormalForm`, `leftGreedyNormalForm_def`, `isLeftGreedyNormalForm_leftGreedyNormalForm`, `leftGreedyNormalForm_eq_of_isLeftGreedyNormalForm`, `eq_delta_zpow_mul_prod_leftGreedyNormalForm`, `leftGreedyNormalForm_injective`, `eq_iff_leftGreedyNormalForm_eq`, `evalSignedWord`, `evalSignedWord_def`, `evalSignedWord_nil`, `evalSignedWord_append`, `evalFinWord`, `evalFinWord_def`, `evalFinWord_nil`, `evalFinWord_cons`, `evalFinWord_append`, `evalNormalForm`, `evalNormalForm_def`, `exists_left_and_right_fraction`, `GarsideSimpleTable`, `synthTauPow`, `insertTable`, `synthInsertSimple`, `synthConsSigned`, `synthNormalForm`, `synthNormalForm_nil`, `synthNormalForm_cons`, `primrec_synthNormalForm`, `computable_synthNormalForm`, `garsideSimpleTable`, `garsideSimpleTable_oneIdx`, `garsideSimpleTable_deltaIdx`, `garsideSimpleTable_tau`, `garsideSimpleTable_tauInv`, `garsideSimpleTable_rcomp`, `garsideSimpleTable_split`, `isLeftGreedyNormalForm_synthNormalForm`, `evalNormalForm_synthNormalForm`, `evalFinWord_eq_iff_synthNormalForm_eq`, `garside_hasSolvableWordProblem` …

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Garside 1969](https://doi.org/10.1093/qmath/20.1.235), *The braid group and other groups*; [Dehornoy 2002](https://doi.org/10.1016/s0012-9593(02)01090-x), *Groupes de Garside*; [Elrifai & Morton 1994](https://doi.org/10.1093/qmath/45.4.479), *Algorithms for positive braids*; [Dehornoy & Paris 1999](https://doi.org/10.1112/s0024611599012071), *Gaussian Groups and Garside Groups, Two Generalisations of Artin Groups*


### Left-Greedy and Right-Greedy Normal Forms in Garside Monoids

`PaperLib.GroupTheory.Artin.GarsideGreedyNormalForm.GarsideNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/GarsideGreedyNormalForm/GarsideNormalForm.lean) · 110 public theorems · 17 definitions · 1,485 lines

Flags: 2 formalization caveats

This module develops the canonical left-greedy and right-greedy Garside normal-form theory for Garside monoids and their enveloping groups of fractions following Elrifai--Morton (1994), Dehornoy--Paris (1999), and Dehornoy (2002). All results are proved under standard Lean axioms.

**Main declarations**

- `Dynamics.SoficSturmianGarside.GarsideMonoid`, `toIsGarsideMonoid`, `nonempty_of_isGarsideMonoid`, `delta_ne_one_iff_nontrivial`, `rightComplement`, `leftComplement`, `garsideConjEquiv`, `garsideConjPow`, `garsideGroupConjAut`: explicit Garside monoid structure, bounded divisibility lattice properties, complements in `[1, Δ]`, injective enveloping-group embedding, and Garside conjugation automorphisms.
- `Dynamics.SoficSturmianGarside.leftGreedyHead`, `IsLeftGreedyNormalForm`, `garside_uniqueLeftGreedyNormalForm`, `rightGreedyTail`, `IsRightGreedyNormalForm`, `garside_uniqueRightGreedyNormalForm`: existence and uniqueness of canonical left-greedy and right-greedy normal forms in `M` and `Semigroup.EnvelopingGroup M`.
- See companion module `ElrifaiMortonConjugacy` for the decidable word problem and Elrifai--Morton cycling/decycling super-summit-set conjugacy theory.

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Garside 1969](https://doi.org/10.1093/qmath/20.1.235), *The braid group and other groups*; [Dehornoy & Paris 1999](https://doi.org/10.1112/s0024611599012071), *Gaussian Groups and Garside Groups, Two Generalisations of Artin Groups*; [Dehornoy 2002](https://doi.org/10.1016/s0012-9593(02)01090-x), *Groupes de Garside*; [Elrifai & Morton 1994](https://doi.org/10.1093/qmath/45.4.479), *Algorithms for positive braids*


### RAAG Cartier--Foata Growth, Salvetti Euler Characteristic, and Servatius Decomposition

`PaperLib.GroupTheory.Artin.RAAGCliqueHilbertServat.SalvettiGrowthServatius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RAAGCliqueHilbertServat/SalvettiGrowthServatius.lean) · 35 public theorems · 17 definitions · 950 lines

This module (`namespace PaperLib.GroupTheory.Artin`) develops functoriality, Cartier--Foata spherical growth, Salvetti Euler characteristics, and Servatius's centralizer, center, and dominating-vertex join decomposition for right-angled Artin groups `RightAngledArtinGroup Γ` and positive trace monoids `RightAngledArtinMonoid Γ` over arbitrary simple graphs `Γ : SimpleGraph V`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Artin.raagMapHom`, `PaperLib.GroupTheory.Artin.raagMapEquiv`: functorial group homomorphisms and isomorphisms induced by graph homomorphisms and isomorphisms.
- `PaperLib.GroupTheory.Artin.raagJoinInlHom`, `PaperLib.GroupTheory.Artin.raagJoinInrHom`, `PaperLib.GroupTheory.Artin.raagJoinEquivProd`: direct-product decomposition of `RightAngledArtinGroup (Γ₁.join Γ₂)`.
- `PaperLib.GroupTheory.Artin.raagToFinsuppInt`, `PaperLib.GroupTheory.Artin.raagCompleteEquivFinsupp`: exponent-sum abelianization homomorphism and complete-graph free abelian isomorphism.
- `PaperLib.GroupTheory.Artin.salvettiEulerChar`: Salvetti Euler characteristic `χ(S_Γ) = ∑ k, (-1)^k * c_k(Γ)` via `PaperLib.SimpleGraph.cliqueCount`.
- `PaperLib.GroupTheory.Artin.servatiusCentralizerEquiv`, `PaperLib.GroupTheory.Artin.servatiusCenterEquiv`, `PaperLib.GroupTheory.Artin.servatiusDominatingJoinIso`: Servatius's generator-centralizer, center, and dominating-vertex join splitting isomorphisms.

**Main results**

- `PaperLib.GroupTheory.Artin.raagTraceNormalForm_cartierFoata_growthSeries`: Cartier--Foata normal form existence/uniqueness, word-length layer sum formula, and Möbius reciprocal growth identity `H_{A⁺(Γ)}(t) * C_Γ(-t) = 1` in `PowerSeries ℤ`.
- `PaperLib.GroupTheory.Artin.raagSalvettiEulerChar_cliquePoly_negOne`, `PaperLib.GroupTheory.Artin.cliquePolynomial_join`, `PaperLib.GroupTheory.Artin.salvettiEulerChar_join`: clique-polynomial evaluation `C_Γ(-1)` and formulas for edgeless graphs, complete graphs, disjoint sums, and graph joins.
- `PaperLib.GroupTheory.Artin.raag_not_mem_support_of_commute_gen`, `PaperLib.GroupTheory.Artin.servatius_centralizer_raagGen`, `PaperLib.GroupTheory.Artin.servatius_center_eq_range`, `PaperLib.GroupTheory.Artin.servatius_center_eq_bot_iff`, `PaperLib.GroupTheory.Artin.servatiusCentralizer_joinDecomposition_raag`: support obstruction to commuting with a standard generator and Servatius's centralizer, center, and join decomposition theorems.

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; [Davis 2008](https://doi.org/10.1515/9781400845941), *The Geometry and Topology of Coxeter Groups*; [Salvetti 1987](https://doi.org/10.1007/bf01391833), *Topology of the complement of real hyperplanes in C^N*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*


### Simultaneous Block Decomposition of Abelian Subgroups in Right-Angled Artin Groups

`PaperLib.GroupTheory.Artin.RightAngledArtin.AbelianBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledArtin/AbelianBlock.lean) · 1 public theorems · 1 definitions · 660 lines

For a finite simple graph `Λ : SimpleGraph W`, this module establishes the simultaneous root-block decomposition of abelian subgroups of `Λ.RightAngledArtinGroup`: every abelian subgroup `M` conjugates into the free abelian subgroup generated by finitely many pairwise commuting cyclically reduced root blocks `u : Fin d → Λ.RightAngledArtinGroup` whose supports are pairwise disjoint, mutually adjacent, and complement-connected, so that an element `y ∈ A(Λ)` commutes with `h⁻¹ * x * h` (`x ∈ M`) if and only if `y` commutes with every block `u i` occurring with nonzero exponent in `h⁻¹ * x * h`.

**Main results**

- `PaperLib.RightAngledArtinGroup.exists_simultaneous_block_decomp`: simultaneous commuting root-block decomposition and exact centralizer support criterion for abelian subgroups of finite-graph right-angled Artin groups.

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*


### Cycle Obstruction for Pure Symmetric Outer Automorphism Groups

`PaperLib.GroupTheory.Artin.RightAngledArtin.OuterAut.CycleObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledArtin/OuterAut/CycleObstruction.lean) · 1 public theorems · 4 definitions · 953 lines

This module establishes the necessity direction of Day--Wade's characterization of when the pure symmetric outer automorphism group `PSO(A(Γ))` of a right-angled Artin group is itself isomorphic to a right-angled Artin group `A(Λ)` over a finite simple graph `Λ`: every support graph `supportGraph Γ v` must be acyclic.

**Main results**

- `PaperLib.RightAngledArtinGroup.isAcyclic_supportGraph_of_raag_equiv`: necessity of acyclic support graphs when `PSO(A(Γ)) ≃* A(Λ)` for a finite simple graph `Λ`.

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Droms 1987](https://doi.org/10.1090/s0002-9939-1987-0891135-1), *Isomorphisms of graph groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*; [Day & Wade 2018](https://doi.org/10.4171/ggd/442), *Subspace arrangements, BNS invariants, and pure symmetric outer automorphisms of right-angled Artin groups*


### Day--Wade Isomorphism for Acyclic Support Graphs

`PaperLib.GroupTheory.Artin.RightAngledArtin.OuterAut.DayWadeEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledArtin/OuterAut/DayWadeEquiv.lean) · 1 public theorems · 29 definitions · 1,473 lines

For a finite simple graph `Γ : SimpleGraph V` whose support graphs `supportGraph Γ v` are all acyclic (forests), this module constructs an explicit group isomorphism `dayWadeEquiv Γ hacyc : pureSymmetricOuterSubgroup Γ ≃* (dayWadeGraph Γ).RightAngledArtinGroup` under standard Lean axioms.

**Main results**

- `PaperLib.RightAngledArtinGroup.dayWadeEquiv`: explicit group isomorphism `pureSymmetricOuterSubgroup Γ ≃* (dayWadeGraph Γ).RightAngledArtinGroup` when `V` is finite and every `supportGraph Γ v` is acyclic.
- `PaperLib.RightAngledArtinGroup.pureSymmetricOuterSubgroup_equiv_dayWade_of_isAcyclic` (existence form): `Nonempty (pureSymmetricOuterSubgroup Γ ≃* (dayWadeGraph Γ).RightAngledArtinGroup)`.

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*; [Day 2009](https://doi.org/10.2140/gt.2009.13.817), *Peak reduction and finite presentations for automorphism groups of right-angled Artin groups*; [Day & Wade 2018](https://doi.org/10.4171/ggd/442), *Subspace arrangements, BNS invariants, and pure symmetric outer automorphisms of right-angled Artin groups*


### Word Length, Minimal Conjugators, and Laurence's Generation Theorem for `PSA(A(Γ))`

`PaperLib.GroupTheory.Artin.RightAngledArtin.OuterAut.PartialConjRewrite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledArtin/OuterAut/PartialConjRewrite.lean) · 60 public theorems · 13 definitions · 1,478 lines

For a simple graph `Γ : SimpleGraph V`, this module develops the syllable-sum word length `wordLength`, left/right vertex divisibility (`HasLeftDiv`, `HasRightDiv`, `NoLeftDivIn`, `NoRightDivIn`), link factorizations, unique left vertex-exponent decompositions (`leftVertexExp`), no-cancellation concatenation lemmas, minimal conjugators `minConj`, the pure symmetric word norm `psaWordNorm`, the deleted-star component exponent `compLeftExp`, and Laurence's generation theorem that for finite `V`, `pureSymmetricAutSubgroup Γ` is generated by `partialConj Γ v C`.

**Public declarations** (extracted from source; the module docstring lists none)

`syllableWordLength`, `syllableWordLength_def`, `syllableWordLength_nil`, `syllableWordLength_cons`, `syllableWordLength_singleton`, `syllableWordLength_append`, `SyllableShuffleEquiv.syllableWordLength_eq`, `wordLength`, `wordLength_def`, `wordLength_evalSyllableWord_of_isReducedSyllableWord`, `wordLength_evalSyllableWord_le`, `wordLength_one`, `wordLength_eq_zero_iff`, `wordLength_inv`, `wordLength_mul_le`, `wordLength_raagGen_zpow`, `wordLength_raagGen`, `HasRightDiv`, `hasRightDiv_iff`, `HasLeftDiv`, `hasLeftDiv_iff`, `NoRightDivIn`, `noRightDivIn_iff`, `NoLeftDivIn`, `noLeftDivIn_iff`, `hasLeftDiv_iff_hasRightDiv_inv`, `hasRightDiv_iff_hasLeftDiv_inv`, `noLeftDivIn_iff_noRightDivIn_inv`, `noRightDivIn_iff_noLeftDivIn_inv`, `not_hasLeftDiv_one`, `not_hasRightDiv_one`, `noLeftDivIn_one`, `noRightDivIn_one`, `hasLeftDiv_iff_of_isReducedSyllableWord`, `hasRightDiv_iff_of_isReducedSyllableWord`, `isReducedSyllableWord_append_of_noRightDivIn`, `isReducedSyllableWord_append_of_noLeftDivIn`, `isReducedSyllableWord_concat_closedStar`, `wordLength_concat_closedStar`, `wordLength_conj_zpow_mul_lt` …

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Servatius 1989](https://doi.org/10.1016/0021-8693(89)90319-0), *Automorphisms of graph groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*; [Toinet 2013](https://doi.org/10.4171/ggd/205), *Conjugacy p-separability of right-angled Artin groups and applications*


### Toinet's Presentation of the Pure Symmetric Automorphism Group `PSA(A(Γ))`

`PaperLib.GroupTheory.Artin.RightAngledArtin.OuterAut.ToinetPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledArtin/OuterAut/ToinetPresentation.lean) · 11 public theorems · 7 definitions · 1,374 lines

For a simple graph `Γ : SimpleGraph V`, this module defines Toinet's presentation `PresentedGroup (toinetRelators Γ)` on partial conjugation generators `PartialConjGen Γ`, establishes the canonical homomorphism `toinetHom Γ` into `pureSymmetricAutSubgroup Γ`, classifies the nesting relations between deleted-star components of nonadjacent vertices, and proves Toinet's Presentation Theorem (`toinetEquiv`) that for finite `V`, `toinetHom Γ` is a group isomorphism `PresentedGroup (toinetRelators Γ) ≃* pureSymmetricAutSubgroup Γ` via bounded-height confluence on `psaWordNorm`.

**Main definitions**

- `PaperLib.RightAngledArtinGroup.PartialConjGen`: generator index type `Σ v : V, (deletedStar Γ v).ConnectedComponent`.
- `PaperLib.RightAngledArtinGroup.IsToinetCommPair`, `PaperLib.RightAngledArtinGroup.toinetRelators`: the five commuting configurations `(R1)` and the SIL-pair relations `(R2)`.
- `PaperLib.RightAngledArtinGroup.toinetHom`: canonical presentation homomorphism.

**Main results**

- `PaperLib.RightAngledArtinGroup.commute_of_isToinetCommPair`, `PaperLib.RightAngledArtinGroup.commute_sil_of_toinetRelators`, `PaperLib.RightAngledArtinGroup.commute_pconjSub_of_isToinetCommPair`, `PaperLib.RightAngledArtinGroup.commute_pconjSub_sil`: commutation relations in the presented group and in `pureSymmetricAutSubgroup Γ`.
- `PaperLib.RightAngledArtinGroup.deletedStarComponentSet_cases_of_not_adj`: exhaustive classification of pairs of deleted-star components for distinct nonadjacent vertices.
- `PaperLib.RightAngledArtinGroup.toinetEquiv`: Toinet's isomorphism theorem for finite `V` under standard Lean axioms.

**Sources**: [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Laurence 1995](https://doi.org/10.1112/jlms/52.2.318), *A Generating Set for the Automorphism Group of a Graph Group*; [Day 2009](https://doi.org/10.2140/gt.2009.13.817), *Peak reduction and finite presentations for automorphism groups of right-angled Artin groups*; [Toinet 2013](https://doi.org/10.4171/ggd/205), *Conjugacy p-separability of right-angled Artin groups and applications*


### Universal Coxeter Involution Words, Parity Kernel, and Torsion Classification

`PaperLib.GroupTheory.Artin.RightAngledInvolutionWord.InvolutionNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledInvolutionWord/InvolutionNormalForm.lean) · 71 public theorems · 19 definitions · 1,065 lines

Word-combinatorial and structural theory of universal Coxeter groups `W_I = *_{i ∈ I} (ℤ/2ℤ)`:

1. `UniversalCoxeterWord I`: adjacent-distinct reduced words with universal property `lift` and canonical isomorphisms `alternatingWord_reducedNormalForm_equiv` and `universalCoxeterNormalFormEquiv`.
2. Exact parity homomorphism `parityHom` and index-`2` kernel `parityKer I ≃* FreeGroup {i : I // i ≠ i₀}` (`rank = |I| - 1` for finite `I`).
3. Finite-order classification `universalCoxeter_torsionConjugateGenerator`: order `2`, unique simple conjugacy class, odd-palindrome normal form, and cyclic centralizer `Subgroup.zpowers w`.

**Main declarations**

- `GroupTheory.InvolutionCoxeterTree.UniversalCoxeterWord`
- `GroupTheory.InvolutionCoxeterTree.alternatingWord_reducedNormalForm_equiv`
- `GroupTheory.InvolutionCoxeterTree.universalCoxeterNormalFormEquiv`
- `GroupTheory.InvolutionCoxeterTree.UniversalCoxeterWord.parityKerFreeGroupEquiv`
- `GroupTheory.InvolutionCoxeterTree.universalCoxeter_torsionConjugateGenerator`

**Sources**: [Davis 2008](https://doi.org/10.1515/9781400845941), *The Geometry and Topology of Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Right-Angled Coxeter Quotients and Tits Commutation-Trace Normal Forms

`PaperLib.GroupTheory.Artin.RightAngledInvolutionWord.RightAngledTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledInvolutionWord/RightAngledTrace.lean) · 21 public theorems · 11 definitions · 805 lines

This module (`namespace PaperLib.GroupTheory.Artin`) develops the universal-to-right-angled Coxeter quotient presentation, canonical graph-product isomorphism, Tits commutation-trace normal form, and Tits deletion and exchange properties for arbitrary right-angled Coxeter systems `(W, cs)` over an arbitrary index type `I : Type u`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Artin.racgCommGraph`: commutation simple graph of a Coxeter matrix.
- `PaperLib.GroupTheory.Artin.universalToRACG`: canonical quotient epimorphism `UniversalCoxeterWord I →* W`.
- `PaperLib.GroupTheory.Artin.RacgCommStep`, `PaperLib.GroupTheory.Artin.RacgCommEquiv`: elementary adjacent commutation swaps and commutation-trace equivalence on `List I`.
- `PaperLib.GroupTheory.Artin.IsTitsReduced`: Tits reducedness condition on words over `I`.
- `PaperLib.GroupTheory.Artin.racgCoxeterSystemEquivGraphProduct`: canonical isomorphism from a right-angled Coxeter system to `SimpleGraph.GraphProduct (racgCommGraph M) _`.

**Main results**

- `PaperLib.GroupTheory.Artin.universalToRACG_surjective`, `PaperLib.GroupTheory.Artin.ker_universalToRACG`: surjectivity and commutator-square kernel presentation of `universalToRACG`.
- `PaperLib.GroupTheory.Artin.RacgCommEquiv.length_eq`: length invariance along commutation-trace equivalence.
- `PaperLib.GroupTheory.Artin.racg_wordProd_eq_iff_racgCommEquiv`: Green–Tits commutation-trace normal form theorem for Tits-reduced words.
- `PaperLib.GroupTheory.Artin.isReduced_iff_isTitsReduced`: equivalence between Coxeter reducedness and Tits reducedness.
- `PaperLib.GroupTheory.Artin.rightAngledInvolution_titsDeletion_exchange`: characterization of non-reducedness, deletion of commuting duplicate pairs, normal form, and left-descent exchange.

**Sources**: Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*


### Positive Right-Angled Artin (Cartier--Foata Trace) Monoids and Artin--Tits Groups

`PaperLib.GroupTheory.Artin.RightAngledPositive.TraceMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Artin/RightAngledPositive/TraceMonoid.lean) · 65 public theorems · 34 definitions · 1,396 lines

Flags: 1 formalization caveat

For a simple graph `Γ : SimpleGraph V`, this module defines the positive right-angled Artin monoid (Cartier--Foata free partially commutative trace monoid) `A⁺(Γ)` as a `PresentedMonoid` over `FreeMonoid V` modulo edge-commutation relations `u * v = v * u` (`Γ.Adj u v`), and connects it to the right-angled Artin--Tits group `A(Γ)`.

**Main declarations**

- `GroupTheory.SylowSmithArtin.raagCommRel`, `RightAngledArtinMonoid`, `raagMonoidGen`, `commute_raagMonoidGen_of_adj`, `raagMonoidLift`, `raagMonoidLength`, `raagMonoidWordLength`, `raagMonoidMap`: presentation, universal property, word length, and functoriality of `A⁺(Γ)`.
- `RightAngledArtinGroup`, `raagGroupGen`, `commute_raagGroupGen_of_adj`, `raagGroupLift`, `raagGroup_hom_ext`, `raagMonoidToGroup`, `raagEquivGraphProduct`, `raagEvalWord`, `raag_wordProblem_reduced_iff`: realization of `A(Γ)` via the canonical graph product of infinite cyclic groups, its universal property, and solution of the word problem via shuffles.
- `raagMonoidToGroup_injective`, `instIsCancelMulRightAngledArtinMonoid`, `raagAbelianizationEquiv`, `raagAbelianizationFreeAbelianEquiv`, `raag_isMulTorsionFree`: canonical embedding `A⁺(Γ) ↪ A(Γ)`, two-sided cancellativity of `A⁺(Γ)`, exact abelianization `A(Γ)^ab ≃ ℤ^(V)`, and torsion-freeness of `A(Γ)` under standard Lean axioms.
- `IsCartierFoataNormalForm`, `cliqueProd`, `evalCartierFoata`, `existsUnique_cartierFoata_normalForm`: existence and uniqueness of the greedy Cartier--Foata clique-layer normal form in `A⁺(Γ)`.
- `raagMonoidGrowthSeries`, `cliqueAlternatingPoly`, `cliqueAlternatingPoly_mul_growthSeries_eq_one`, `raagMonoidGrowthSeries_eq_invOfUnit`: Möbius--clique inversion `H_{A⁺(Γ)}(t) = C_Γ(-t)⁻¹` in `ℤ⟦X⟧`.
- `raag_cartierFoata_normalForm_torsionFree` and `pathThreeGraph` witnesses: combined structural theorem and explicit verification on the 3-vertex path graph.

**Sources**: [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; [Charney 2007](https://doi.org/10.1007/s10711-007-9148-6), *An introduction to right-angled Artin groups*; [Paris 2002](https://doi.org/10.1007/s00014-002-8353-z), *Artin monoids inject in their groups*


