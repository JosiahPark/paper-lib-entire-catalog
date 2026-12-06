# Wonderful Model

Area `PaperLib.AlgebraicGeometry.WonderfulModel` of DeepMind's PaperLib: 12 modules, 193 public theorems, 142 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtlasGluing` | 26 | Open-Atlas Gluing and Permutohedral Complex Analytification Charts |
| `Basic` | 44 | Coordinate Subspace Arrangements and Partial Hessenberg Varieties |
| `BettiPillars` | 17 | Betti-Number Pillars, Corollaries, Base Cases, and Sharpness for Wonderful Models |
| `BlowupHomology` | 3 | Division-Ring Singular Homology of Projective Bundles and Blowup Steps |
| `CenterNeighborhood` | 2 | Single-Center Neighborhood and Blowup Homotopy Equivalences |
| `DescentRecurrence` | 6 | Two-Variable Recurrence for Partial Permutation Descents and Gaiffi Monomials |
| `IteratedBlowup` | 34 | Iterated Blowup Towers for Permutohedral and Wonderful Models |
| `MonomialBasis` | 29 | Gaiffi's Nested Monomial Basis and Hook-Factorization Bijection |
| `PermutohedralCharts` | 19 | Partial Coordinate Blowup Charts and the Permutohedral Atlas |
| `ProjCharts` | 10 | Flat Base Change of Saturation and Standard Projective Charts |
| `StepBetti` | 1 | Permutohedral Step Betti-Number Recurrence Across Disjoint Centers |
| `TowerComparison` | 2 | Flat Base-Change Tower Comparison and Radial Homotopy Equivalence |

### Open-Atlas Gluing and Permutohedral Complex Analytification Charts

`PaperLib.AlgebraicGeometry.WonderfulModel.AtlasGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/AtlasGluing.lean) · 26 public theorems · 8 definitions · 675 lines

This module develops two general tools for complex analytifications in the projective permutohedral iterated blowup tower:

1. **Open-embedding atlas gluing via dense-open Hausdorff overlap (`glueOpenEmbeddings`, `overlap_of_dense_open_overlap`, `affineTorus`)**: glues continuous maps `C(X, Y)` along covering families of open embeddings `e i : A i → X`, extends overlap compatibility from dense open subsets `T i ⊆ A i` whenever `Y` is `T2Space`, and verifies openness and density of the complex algebraic torus `affineTorus σ`.
2. **Complex analytification open-subscheme homeomorphisms and stage chart embeddings (`opensAnalytificationHomeomorph`, `restrictAnalytificationHomeomorph`, `mvPolyAnalytificationHomeo`, `stageChartEmbed`, `projChartEmbed`)**: establishes separatedness and `T2Space` on `((permutohedralStage ℂ m r).scheme).Analytification ℂ`, constructs open-embedding polynomial chart atlases on `((permutohedralStage ℂ m r).scheme).Analytification ℂ` and `(projectiveSpace ℂ d).Analytification ℂ`, and characterizes chart overlaps over the projective torus by projective proportionality of `chartHomogCoords`.

**Main declarations**

- `AlgebraicGeometry.glueOpenEmbeddings`, `AlgebraicGeometry.glueOpenEmbeddings_apply`, `AlgebraicGeometry.overlap_of_dense_open_overlap`, `AlgebraicGeometry.affineTorus`, `AlgebraicGeometry.isOpen_affineTorus`, `AlgebraicGeometry.dense_affineTorus`, `AlgebraicGeometry.dense_compl_zero_complex`, `AlgebraicGeometry.isOpen_unitInterval_ne_zero`, `AlgebraicGeometry.dense_unitInterval_ne_zero`
- `AlgebraicGeometry.isSeparated_permutohedralStage_over`, `AlgebraicGeometry.t2Space_permutohedralStage_analytification`, `AlgebraicGeometry.opensAnalytificationHomeomorph`, `AlgebraicGeometry.opensAnalytificationHomeomorph_coe`, `AlgebraicGeometry.restrictAnalytificationHomeomorph`, `AlgebraicGeometry.restrictAnalytificationHomeomorph_coe`, `AlgebraicGeometry.analytificationMap_injective_of_isIso_restrict`, `AlgebraicGeometry.mvPolyAnalytificationHomeo`, `AlgebraicGeometry.mvPolyAnalytificationHomeo_apply`, `AlgebraicGeometry.specMap_algHom_isOver`, `AlgebraicGeometry.specMap_algHom_analytificationMap_symm`, `AlgebraicGeometry.notMem_support_partialCoordIdealSheaf`, `AlgebraicGeometry.stageChartEmbed`, `AlgebraicGeometry.stageChartEmbed_apply`, `AlgebraicGeometry.isOpenEmbedding_stageChartEmbed`, `AlgebraicGeometry.range_stageChartEmbed`, `AlgebraicGeometry.exists_stageChartEmbed`, `AlgebraicGeometry.chartHomogCoords`, `AlgebraicGeometry.chartHomogCoords_of_eq`, `AlgebraicGeometry.chartHomogCoords_of_ne`, `AlgebraicGeometry.stageChartEmbed_eq_iff_of_homog_ne_zero`, `AlgebraicGeometry.chartHomogCoords_ne_zero_of_affineTorus`, `AlgebraicGeometry.projChartEmbed`, `AlgebraicGeometry.isOpenEmbedding_projChartEmbed`, `AlgebraicGeometry.exists_projChartEmbed`

**Literature-linked results**

- *theorem, close match* — Dense-overlap Hausdorff gluing lemmas and complex analytification chart compatibility across stages of the permutohedral blowup tower. (26 declarations; Serre 1956; De Concini & Procesi 1995; Gaiffi 1997)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*


### Coordinate Subspace Arrangements and Partial Hessenberg Varieties

`PaperLib.AlgebraicGeometry.WonderfulModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/Basic.lean) · 44 public theorems · 13 definitions · 848 lines

This module develops the coordinate subspace ideal sheaves on projective space `ℙᵐ_R` and affine space `𝔸ⁿ_R` together with the truncated-rank coordinate arrangement `𝒢_k` and the linear-algebraic partial Hessenberg varieties `ℋ_k(A)`:

1. **Coordinate subspaces in projective and affine space**: defines the homogeneous ideal `coordSubspaceHomogeneousIdeal R I` generated by `{Xᵢ | i ∈ I}` inside `R[X₀, …, Xₙ₋₁]`, the closed immersion `projCoordSubspaceι R m I` into `projectiveSpace R m` and its kernel ideal sheaf `projCoordSubspaceIdealSheaf R m I`, Noetherianity of `projectiveSpace R m` over Noetherian rings (`instIsNoetherianProjectiveSpace`), finite-type generation of `projCoordSubspaceIdealSheaf`, the affine coordinate ideal `affineCoordSubspaceIdeal R I` and ideal sheaf `affineCoordSubspaceIdealSheaf R n I`, the coordinate arrangement `coordArrangement n k`, and generic `[1 : … : 1]` / `(1, …, 1)` avoidance morphisms.
2. **Partial Hessenberg varieties**: defines `Module.partialHessenbergVariety k A` on `Module.PartialFlag K (fun j : Fin (k + 2) ↦ j.1) V`, proves `k = 0` specialization and the identification with `Projectivization K V`, establishes the comparison equivalence with `PaperLib.Module.hessenbergVariety (Matrix.tridiagonalHessenberg (k + 2)) A`, and supplies concrete positive and negative witnesses on `ℚ³`.

**Main declarations**

- `AlgebraicGeometry.coordSubspaceHomogeneousIdeal`: homogeneous ideal generated by `{Xᵢ | i ∈ I}`.
- `AlgebraicGeometry.projCoordSubspaceι`, `AlgebraicGeometry.projCoordSubspaceIdealSheaf`: projective coordinate subspace closed immersion and ideal sheaf on `projectiveSpace R m`.
- `AlgebraicGeometry.instIsNoetherianProjectiveSpace`, `AlgebraicGeometry.isFiniteType_projCoordSubspaceIdealSheaf`: Noetherianity of `ℙᵐ_R` and finite-type generation of coordinate subspace ideal sheaves over Noetherian rings.
- `AlgebraicGeometry.affineCoordSubspaceIdeal`, `AlgebraicGeometry.affineCoordSubspaceIdealSheaf`, `AlgebraicGeometry.isFiniteType_affineCoordSubspaceIdealSheaf`: affine coordinate subspace ideals and unconditional finite-type ideal sheaves on `𝔸ⁿ_R`.
- `AlgebraicGeometry.coordArrangement`: truncated coordinate subspace arrangement `𝒢_k`.
- `AlgebraicGeometry.projAllOnesPoint`, `AlgebraicGeometry.affineAllOnesPoint`: `R`-points away from every proper coordinate subspace.
- `Module.partialHessenbergVariety`, `Module.partialFlagTwoEquivProjectivization`, `Module.completeFlagEquivPartialFlag`, `Module.hessenbergVarietyTridiagonalEquivPartial`: partial Hessenberg varieties, `k = 0` projective-space equivalence, and tridiagonal Hessenberg comparison.

**Literature-linked results**

- *theorem, close match* — Lattice, codimension, and intersection properties of coordinate subspace arrangements and partial Hessenberg subschemes. (44 declarations; De Concini & Procesi 1995; De Mari, Procesi & Shayman 1992; Feichtner & Kozlov 2004)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [De Mari, Procesi & Shayman 1992](https://doi.org/10.1090/s0002-9947-1992-1043857-6), *Hessenberg Varieties*; [Feichtner & Kozlov 2004](https://doi.org/10.1007/s00029-004-0298-1), *Incidence combinatorics of resolutions*


### Betti-Number Pillars, Corollaries, Base Cases, and Sharpness for Wonderful Models

`PaperLib.AlgebraicGeometry.WonderfulModel.BettiPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/BettiPillars.lean) · 17 public theorems · 0 definitions · 528 lines

This module proves the De Concini--Procesi and Gaiffi cohomology and Betti-number theorem for affine coordinate wonderful models `wonderfulCoordModel ℂ n k` ($Y_{n, k}$) and projective permutohedral iterated blowups `permutohedralBlowup ℂ n k` ($\mathcal{X}_{n, k}$) over arbitrary division rings `F : Type`, deduces Lin's Betti-number formula for `permutohedralBlowup ℂ n k` via homotopy invariance and the combinatorial two-variable recurrence from `PaperLib.AlgebraicGeometry.WonderfulModel.DescentRecurrence`, and proves the $k = 0$ base cases together with sharpness counterexamples unconditionally under standard Lean axioms:

1. **De Concini--Procesi / Gaiffi theorem (`deConciniProcesi_gaiffi_wonderfulCoordModel_bettiNumber`)**: For $k < n$, `(wonderfulCoordModel ℂ n k).Analytification ℂ` is homotopy equivalent to `(permutohedralBlowup ℂ n k).Analytification ℂ`, has degreewise finite-dimensional singular homology over any division ring $F : \mathrm{Type}$, vanishes in odd degrees, and has $2i$-th Betti number equal to the count of Gaiffi monomials in `GaiffiMonomial n k` of degree `i`.
2. **Lin's Betti-number theorem (`lin2024_permutohedralBlowup_bettiNumber`)**: Combining the homotopy equivalence `(wonderfulCoordModel ℂ n k).Analytification ℂ ≃ₕ (permutohedralBlowup ℂ n k).Analytification ℂ` with `ContinuousMap.HomotopyEquiv.isFieldHomologyEquiv` and the combinatorial identity `partialPermDescentCard_eq_card_gaiffiMonomial` establishes that for $k < n$ and any division ring $F : \mathrm{Type}$, `(permutohedralBlowup ℂ n k).Analytification ℂ` has degreewise finite-dimensional singular homology over $F$, vanishing odd Betti numbers, and even Betti numbers equal to `partialPermDescentCard n k i` ($D(n, k, i)$).
3. **Rightmost-hook Betti corollaries**: Composing `permutohedralBlowup_bettiNumber_even_eq_gaiffiMonomial` with `GaiffiMonomial.card_deg_eq` and `GaiffiMonomial.card_deg_eq_nontrivial` expresses the even Betti numbers of `(permutohedralBlowup ℂ n k).Analytification ℂ` in terms of `PaperLib.Equiv.Perm.lec` and `PaperLib.Equiv.Perm.rightmostHook` / `PaperLib.Equiv.Perm.rightmostHook?`.
4. **Base cases ($k = 0$) and sharpness counterexamples**:
- `permutohedralBlowup_zero_bettiNumber` and `wonderfulCoordModel_zero_bettiNumber` prove the $k = 0$ ($0 < n$) finite-dimensionality, odd vanishing, and even Betti formulas over any division ring `F`.
- `permutohedralBlowup_bettiNumber_sharpness_n_zero`, `permutohedralBlowup_bettiNumber_sharpness_k_eq_n`, and `wonderfulCoordModel_codimension_bound_sharpness_fin2` verify the necessity of $0 < n$, $k < n$, and the codimension-$> 1$ exponent bounds.

**Main declarations**

- `AlgebraicGeometry.deConciniProcesi_gaiffi_wonderfulCoordModel_bettiNumber`: De Concini--Procesi (1995) and Gaiffi (1997) homotopy-equivalence and Gaiffi monomial-basis theorem for `wonderfulCoordModel ℂ n k`.
- `AlgebraicGeometry.lin2024_permutohedralBlowup_bettiNumber`: Lin (2024) Betti-number theorem for `permutohedralBlowup ℂ n k`.
- `AlgebraicGeometry.permutohedralBlowup_finite_singularHomology`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_odd`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_even`, `AlgebraicGeometry.wonderfulCoordModel_homotopyEquiv_permutohedralBlowup`, `AlgebraicGeometry.wonderfulCoordModel_finite_singularHomology`, `AlgebraicGeometry.wonderfulCoordModel_bettiNumber_odd`, `AlgebraicGeometry.wonderfulCoordModel_bettiNumber_even`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_even_eq_gaiffiMonomial`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_even_eq_lec_rightmostHook`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_even_eq_lec_nontrivialHook`: ergonomic accessors and rightmost-hook Betti formulas.
- `AlgebraicGeometry.permutohedralBlowup_zero_bettiNumber`, `AlgebraicGeometry.wonderfulCoordModel_zero_bettiNumber`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_sharpness_n_zero`, `AlgebraicGeometry.permutohedralBlowup_bettiNumber_sharpness_k_eq_n`, `AlgebraicGeometry.wonderfulCoordModel_codimension_bound_sharpness_fin2`: base cases and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Odd-degree vanishing and explicit combinatorial even Betti-number formulas for truncated coordinate wonderful models and projective permutohedral iterated blowups. (17 declarations; De Concini & Procesi 1995; Gaiffi 1997; Postnikov 2009; Huh & Katz 2012)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Huh & Katz 2012](https://doi.org/10.1007/s00208-011-0777-6), *Log-concavity of characteristic polynomials and the Bergman fan of matroids*


### Division-Ring Singular Homology of Projective Bundles and Blowup Steps

`PaperLib.AlgebraicGeometry.WonderfulModel.BlowupHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/BlowupHomology.lean) · 3 public theorems · 13 definitions · 1,424 lines

This module establishes the singular homology tools over arbitrary division rings `F : Type` needed to compute the Betti numbers of projective permutohedral iterated blowups without appealing to commutative Künneth formulas, Thom classes, or manifold orientations:

1. **Punctured complex projective space (`complexProjectivePuncturedHomotopyEquiv`)**: Constructs an explicit homotopy equivalence between `TauCeti.ComplexProjectiveSpace d` and the punctured projective space `{TauCeti.ComplexProjectiveSpace.basePoint (d + 1)}ᶜ` in `TauCeti.ComplexProjectiveSpace (d + 1)` via coordinate-hyperplane inclusion and normalized linear projection on the unit sphere.
2. **Trivial complex projective bundles (`prodComplexProjectiveSpace_bettiNumber`)**: For any topological space `Z` with degreewise finite-dimensional singular homology over a division ring `F` and vanishing odd Betti numbers, proves by induction on `d` (via relative excision on the zeroth affine chart and `TauCeti.prodThomPairSingularHomologyIso`) that `Z × TauCeti.ComplexProjectiveSpace d` has degreewise finite-dimensional singular homology over `F`, vanishing odd Betti numbers, and even Betti numbers `∑ α ∈ Finset.range (min (d + 1) (i + 1)), b_{2(i - α)}(Z; F)`.
3. **Mayer--Vietoris single-center blowup step (`blowupMayerVietoris_bettiNumber`)**: Given open covers `X' = U' ∪ V'` and `X = U ∪ V` intertwined by `π : C(X', X)` such that `π` induces `F`-homology equivalences on `U' → U` and `U' ∩ V' → U ∩ V` while `V ≃ₕ Z` and `V' ≃ₕ Z × ℂP^d` intertwine `π|_{V'}` with `Prod.fst` up to homotopy, proves by a direct Mayer--Vietoris diagram chase that `X'` inherits degreewise finite-dimensional homology over `F`, vanishing odd Betti numbers, and even Betti numbers `b_{2i}(X; F) + ∑ α ∈ Finset.Ico 1 (min (d + 1) (i + 1)), b_{2(i - α)}(Z; F)`.

**Main declarations**

- `AlgebraicGeometry.complexProjectivePuncturedHomotopyEquiv`
- `AlgebraicGeometry.prodComplexProjectiveSpace_bettiNumber`
- `AlgebraicGeometry.prodComplexProjectiveSpace_fin1_witness`
- `AlgebraicGeometry.blowupMayerVietoris_bettiNumber`

**Literature-linked results**

- *theorem, close match* — Division-ring singular Betti-number formulas for products of complex projective spaces and Mayer–Vietoris blowup steps. (3 declarations; De Concini & Procesi 1995; Gaiffi 1997)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*


### Single-Center Neighborhood and Blowup Homotopy Equivalences

`PaperLib.AlgebraicGeometry.WonderfulModel.CenterNeighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/CenterNeighborhood.lean) · 2 public theorems · 18 definitions · 1,208 lines

This module proves the deformation retraction of each single-center isolating chart union `W_I(ℂ)` in `((permutohedralStage ℂ m k).scheme).Analytification ℂ` onto `((permutohedralStage ℂ k k).scheme).Analytification ℂ` together with the compatible projective bundle homotopy equivalence on any blowup of `W_I` along `centerBlowupSheaf hk I`.

**Main declarations**

- `AlgebraicGeometry.centerBlowupSheaf`, `AlgebraicGeometry.centerChartOpenHomotopyEquiv`, `AlgebraicGeometry.centerBlowupHomotopyEquiv`, `AlgebraicGeometry.centerBlowupHomotopyEquiv_fst`

**Literature-linked results**

- *theorem, close match* — Deformation retraction of isolating chart neighborhoods and compatible projective-bundle homotopy equivalences along single-center blowups. (2 declarations; De Concini & Procesi 1995; Gaiffi 1997; Gaiffi 2002)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Gaiffi 2002](https://doi.org/10.1155/s1073792803209077), *Models for real subspace arrangements and stratified manifolds*


### Two-Variable Recurrence for Partial Permutation Descents and Gaiffi Monomials

`PaperLib.AlgebraicGeometry.WonderfulModel.DescentRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/DescentRecurrence.lean) · 6 public theorems · 10 definitions · 960 lines

This module proves unconditionally under standard Lean axioms that for every `k < n` and `i : ℕ`, the partial permutation descent count `partialPermDescentCard n k i` ($D(n, k, i)$) coincides with the degree-`i` Gaiffi monomial count `(Finset.univ.filter fun m : GaiffiMonomial n k ↦ m.deg = i)` (and hence with the rightmost-hook Foata--Han `lec` permutation counts):

1. **Step recurrence for `partialPermDescentCard` (`partialPermDescentCard_succ`)**: Fiberwise decomposition of `f : Fin (k + 2) ↪ Fin n` over its tail `g : Fin (k + 1) ↪ Fin n` and initial value `f 0 ∈ Finset.univ \ im(g)` (`k + 1 < n`) isolates a canonical pivot index preserving `partialPermDescentCount g` while bijecting the remaining `n - k - 2` complement choices onto shifts `adjDes(g) + α` (`1 ≤ α ≤ n - k - 2`), yielding $$D(n, k + 1, i) = D(n, k, i) + \binom{n}{k + 1} \sum_{\alpha = 1}^{\min(n - k - 2, i)} D(k + 1, k, i - \alpha).$$
2. **Matching step recurrence for `GaiffiMonomial` (`GaiffiMonomial.card_succ_deg_eq`)**: Partitioning `GaiffiMonomial n (k + 1)` into chains already admissible at truncation `k` and chains starting with `I₀` of minimal cardinality `|I₀| = n - (k + 1)` (`s ≥ 2`, whose tails are in degree-preserving bijection with `GaiffiMonomial (k + 1) k` on `Finset.univ \ I₀`) yields the identical step recurrence for degree-`i` Gaiffi monomials.
3. **Unconditional combinatorial equicardinality (`partialPermDescentCard_eq_card_gaiffiMonomial`)**: Strong induction on `n` and inner induction on `k` from the `k = 0` base cases (`partialPermDescentCard_zero` and `GaiffiMonomial.card_zero_deg_eq`) proves equality for all `k < n` and `i : ℕ`, together with the permutation `lec` / `rightmostHook` corollaries and a concrete `Fin 4` verification witness.

**Main declarations**

- `AlgebraicGeometry.partialPermDescentCard_succ`: step recurrence for `partialPermDescentCard n (k + 1) i` when `k + 1 < n`.
- `AlgebraicGeometry.GaiffiMonomial.card_succ_deg_eq`: matching step recurrence for degree-`i` monomials in `GaiffiMonomial n (k + 1)` when `k + 1 < n`.
- `AlgebraicGeometry.partialPermDescentCard_eq_card_gaiffiMonomial`: unconditional equality between `partialPermDescentCard n k i` and the count of degree-`i` `GaiffiMonomial n k` for `k < n`.
- `AlgebraicGeometry.partialPermDescentCard_eq_card_lec_rightmostHook`, `AlgebraicGeometry.partialPermDescentCard_eq_card_lec_nontrivialHook`: unconditional equality with `PaperLib.Equiv.Perm.lec` and `PaperLib.Equiv.Perm.rightmostHook` / `PaperLib.Equiv.Perm.rightmostHook?` counts.
- `AlgebraicGeometry.partialPermDescentCard_fin4_witness`: concrete `n = 4, k = 1` intended-domain witness verifying the degree distribution `(1, 5, 5, 1)`.

**Literature-linked results**

- *theorem, close match* — Two-variable step recurrence identifying partial permutation descent counts with degree-graded Gaiffi wonderful monomials and hook-factorized `lec` counts. (6 declarations; Gaiffi 1997; Postnikov 2009; Foata & Han 2007)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Foata & Han 2007](https://doi.org/10.1007/s00605-007-0512-2), *Fix-mahonian calculus III; a quadruple distribution*


### Iterated Blowup Towers for Permutohedral and Wonderful Models

`PaperLib.AlgebraicGeometry.WonderfulModel.IteratedBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/IteratedBlowup.lean) · 34 public theorems · 22 definitions · 1,469 lines

Flags: 4 formalization caveats

For a commutative ring `R` and integers `n, k : ℕ`, this module constructs both:

1. **The projective permutohedral iterated blowup tower `permutohedralBlowup R n k`** (`𝒳_k`), starting from `projectiveSpace R (n - 1)` and blowing up the scheme-theoretic unions of strict transforms of coordinate subspaces of dimension `0, 1, …, k - 1` (`I.card = m - r` for `r < m = n - 1`). We prove unconditional separatedness of `permutohedralBlowupToProj R n k`, local Noetherianity and relative/global projectivity over `[IsNoetherianRing R]`, compactness and Hausdorffness of complex/proper-field analytifications, and nonemptiness over every nontrivial commutative ring `R`.
2. **The affine De Concini–Procesi coordinate wonderful model `wonderfulCoordModel R n k`** (`Y_k`), starting from `𝔸ⁿ_R = Spec (.of (MvPolynomial (Fin n) R))` and blowing up `0, 1, …, k`-dim coordinate subspace unions (`d < n`, `I.card = n - d`). We identify `wonderfulCoordModel R n 0 ≅ originBlowup R (n - 1)` for `0 < n`, prove unconditional separatedness, projectivity over `[IsNoetherianRing R]`, Hausdorffness of analytifications over `ℂ` (and topological fields), and nonemptiness over every nontrivial commutative ring `R`.
3. **Explicit `k = 0` homotopy equivalence (`ℂ`)**: using the incidence closed immersion `originBlowupIncidenceHom ℂ m` into `ℂ^{m+1} × (projectiveSpace ℂ m).Analytification ℂ` and radial scaling `(t, (x, q)) ↦ (t • x, q)` verified on the standard blowup charts `originBlowupChartι ℂ m i`, we construct a `ContinuousMap.HomotopyEquiv` from `(originBlowup ℂ m).Analytification ℂ` to `(projectiveSpace ℂ m).Analytification ℂ`, and deduce `Nonempty (ContinuousMap.HomotopyEquiv ((wonderfulCoordModel ℂ n 0).Analytification ℂ) ((permutohedralBlowup ℂ n 0).Analytification ℂ))` for `0 < n`.

**Main declarations**

- `AlgebraicGeometry.ProjBlowupStage`, `AlgebraicGeometry.permutohedralCenter`, `AlgebraicGeometry.permutohedralStage`, `AlgebraicGeometry.permutohedralStepProj`, `AlgebraicGeometry.permutohedralBlowup`, `AlgebraicGeometry.permutohedralBlowupToProj`.
- `AlgebraicGeometry.isSeparated_permutohedralBlowupToProj`, `AlgebraicGeometry.instIsLocallyNoetherianPermutohedralStage`, `AlgebraicGeometry.isProjective_permutohedralBlowupToProj`, `AlgebraicGeometry.instIsProjectiveOverPermutohedralBlowup`, `AlgebraicGeometry.instCompactSpaceAnalytificationPermutohedralBlowup`, `AlgebraicGeometry.t2Space_analytification_permutohedralBlowup`, `AlgebraicGeometry.nonempty_permutohedralBlowup`.
- `AlgebraicGeometry.AffineBlowupStage`, `AlgebraicGeometry.wonderfulCenter`, `AlgebraicGeometry.wonderfulStage`, `AlgebraicGeometry.wonderfulStepProj`, `AlgebraicGeometry.wonderfulCoordModel`, `AlgebraicGeometry.wonderfulCoordToAffine`, `AlgebraicGeometry.wonderfulCoordModelZeroIsoOriginBlowup`.
- `AlgebraicGeometry.isSeparated_wonderfulCoordToAffine`, `AlgebraicGeometry.isProjective_wonderfulCoordToAffine`, `AlgebraicGeometry.t2Space_analytification_wonderfulCoordModel`, `AlgebraicGeometry.nonempty_wonderfulCoordModel`.
- `AlgebraicGeometry.originBlowupAnalytificationHomotopyEquiv`, `AlgebraicGeometry.wonderfulCoordModel_zero_homotopyEquiv_permutohedralBlowup`.

**Literature-linked results**

- *theorem, close match* — Separatedness, properness, local Noetherianity, and strict-transform evolution along permutohedral and affine wonderful blowup towers. (34 declarations; De Concini & Procesi 1995; Feichtner & Kozlov 2004; Huh & Katz 2012)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Feichtner & Kozlov 2004](https://doi.org/10.1007/s00029-004-0298-1), *Incidence combinatorics of resolutions*; [Huh & Katz 2012](https://doi.org/10.1007/s00208-011-0777-6), *Log-concavity of characteristic polynomials and the Bergman fan of matroids*


### Gaiffi's Nested Monomial Basis and Hook-Factorization Bijection

`PaperLib.AlgebraicGeometry.WonderfulModel.MonomialBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/MonomialBasis.lean) · 29 public theorems · 12 definitions · 921 lines

This module formalizes the combinatorial cohomology basis of De Concini--Procesi and Gaiffi for truncated coordinate wonderful models `wonderfulCoordModel R n k`, together with its bijection to permutations indexed by rightmost hook length and Gessel's `lec` statistic, and the partial permutation descent counts appearing in Lin's Betti-number formula:

1. **Gaiffi nested-chain monomials (`GaiffiMonomial n k`)**: Models monomials $\zeta_{I_0}^{\alpha_0} \cdots \zeta_{I_{r-1}}^{\alpha_{r-1}}$ in the cohomology basis of the wonderful model for `coordArrangement n k`: a strictly increasing chain $I_0 \subsetneq I_1 \subsetneq \dots \subsetneq I_{r-1} \subseteq \mathrm{Fin}\ n$ with `I₀ ∈ coordArrangement n k`, codimension-$> 1$ steps ($|I_0| \ge 2$ and $|I_{j+1}| - |I_j| \ge 2$), and exponent bounds $1 \le \alpha_0 < |I_0|$ and $1 \le \alpha_{j+1} < |I_{j+1}| - |I_j|$, together with unit monomial `1` (`factors = []`), degree `GaiffiMonomial.deg`, cumulative support `GaiffiMonomial.support`, and hook factor list `GaiffiMonomial.hookFactors`.
2. **Hook-factorization bijection (`GaiffiMonomial.hookPermEquiv`)**: Establishes an explicit equivalence for arbitrary `n, k : ℕ` between `GaiffiMonomial n k` and `{σ : Equiv.Perm (Fin n) // n - k ≤ σ.rightmostHook.length}`, sending `GaiffiMonomial.deg` to `σ.lec` (`GaiffiMonomial.lec_hookPermEquiv`) and admitting the exact one-line word formula `GaiffiMonomial.ofFn_hookPermEquiv`, yielding `Fintype` and exact fiber cardinality identities (`GaiffiMonomial.card_deg_eq`, `GaiffiMonomial.card_deg_eq_nontrivial`) as well as the `k = 0` evaluation for `0 < n` (`GaiffiMonomial.card_zero_deg_eq`).
3. **Partial permutation descent counts**: Defines `partialPermDescentCount f` on injective embeddings `f : Fin (k + 1) ↪ Fin n` and the counting function `partialPermDescentCard n k i` ($D(n, k, i)$), proving the `k = 0` evaluation `partialPermDescentCard_zero`.

**Main declarations**

- `AlgebraicGeometry.GaiffiMonomial`, `AlgebraicGeometry.GaiffiMonomial.ValidTail`, `AlgebraicGeometry.GaiffiMonomial.ValidFactors`, `AlgebraicGeometry.GaiffiMonomial.deg`, `AlgebraicGeometry.GaiffiMonomial.support`, `AlgebraicGeometry.GaiffiMonomial.hookFactors`: Gaiffi nested-chain monomials, admissibility predicates, unit element `1`, degree, support, and canonical hook-factor list.
- `AlgebraicGeometry.GaiffiMonomial.hookPermEquiv`, `AlgebraicGeometry.GaiffiMonomial.ofFn_hookPermEquiv`, `AlgebraicGeometry.GaiffiMonomial.lec_hookPermEquiv`, `AlgebraicGeometry.GaiffiMonomial.deg_hookPermEquiv_symm`: bijection between Gaiffi monomials and permutations with rightmost hook of length at least `n - k`.
- `AlgebraicGeometry.GaiffiMonomial.card_deg_eq`, `AlgebraicGeometry.GaiffiMonomial.card_deg_eq_nontrivial`, `AlgebraicGeometry.GaiffiMonomial.card_zero_deg_eq`: degreewise Gaiffi monomial counts and `k = 0` specialization.
- `AlgebraicGeometry.partialPermDescentCount`, `AlgebraicGeometry.partialPermDescentCard`, `AlgebraicGeometry.partialPermDescentCard_zero`: partial permutation descent statistic and counts `D(n, k, i)`.
- `AlgebraicGeometry.gaiffiMonomial_witness_fin4`: concrete `Fin 4` nested-chain witness.

**Literature-linked results**

- *theorem, close match* — Finiteness, recursive decompositions, and explicit bijections between Gaiffi wonderful monomials and hook-factorized permutations. (29 declarations; De Concini & Procesi 1995; Gaiffi 1997; Yuzvinsky 1997; Foata & Han 2007)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Yuzvinsky 1997](https://doi.org/10.1007/s002220050122), *Cohomology bases for the De Concini-Procesi models of hyperplane arrangements and sums over trees*; [Foata & Han 2007](https://doi.org/10.1007/s00605-007-0512-2), *Fix-mahonian calculus III; a quadruple distribution*


### Partial Coordinate Blowup Charts and the Permutohedral Atlas

`PaperLib.AlgebraicGeometry.WonderfulModel.PermutohedralCharts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/PermutohedralCharts.lean) · 19 public theorems · 25 definitions · 1,455 lines

This module constructs explicit polynomial charts for blowups of affine polynomial spaces along subsets of coordinate variables, inductively builds the injection-indexed polynomial chart atlas on `(permutohedralStage K m r).scheme` (`r ≤ m`), and proves torus birationality, the `r = m - 1` step isomorphism, sequential blowups of disjoint centers, and center-isolating open neighborhoods.

**Main declarations**

- `AlgebraicGeometry.partialCoordIdeal`, `AlgebraicGeometry.partialCoordIdealSheaf`, `AlgebraicGeometry.partialCoordIdealSheaf_def`, `AlgebraicGeometry.isEffectiveCartier_partialCoordIdealSheaf_singleton`, `AlgebraicGeometry.partialBlowupBaseSubst`, `AlgebraicGeometry.partialBlowupBaseSubst_apply`, `AlgebraicGeometry.partialBlowupChartι`, `AlgebraicGeometry.partialBlowupChartι_toSpecCoeff`, `AlgebraicGeometry.iSup_opensRange_partialBlowupChartι`, `AlgebraicGeometry.strictTransform_partialCoordIdealSheaf_comap_chart`
- `AlgebraicGeometry.PermutohedralChartVar`, `AlgebraicGeometry.permutohedralChartToProjAlgHom`, `AlgebraicGeometry.permutohedralChartToProjAlgHom_X`, `AlgebraicGeometry.permutohedralChart`, `AlgebraicGeometry.iSup_opensRange_permutohedralChart`, `AlgebraicGeometry.comap_subspaceSheaf_permutohedralChart`, `AlgebraicGeometry.permutohedralChart_comp_toProj`, `AlgebraicGeometry.projTorusOpen`, `AlgebraicGeometry.isIso_permutohedralStage_toProj_restrict_torus`, `AlgebraicGeometry.isIso_permutohedralStepProj_pred`, `AlgebraicGeometry.centerChartOpen`, `AlgebraicGeometry.Scheme.IdealSheafData.strictTransformAlong_of_disjoint_support`, `AlgebraicGeometry.Scheme.IdealSheafData.blowupInfDisjointIso`, `AlgebraicGeometry.disjoint_support_permutohedralStage_subspaceSheaf`, `AlgebraicGeometry.support_subspaceSheaf_le_centerChartOpen`, `AlgebraicGeometry.disjoint_centerChartOpen_support_subspaceSheaf`

**Literature-linked results**

- *theorem, close match* — Open-cover completeness, strict-transform monomialization, torus birationality, and disjointness of minimal centers in the permutohedral atlas. (19 declarations; De Concini & Procesi 1995; Postnikov 2009; Huh & Katz 2012)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Huh & Katz 2012](https://doi.org/10.1007/s00208-011-0777-6), *Log-concavity of characteristic polynomials and the Bergman fan of matroids*


### Flat Base Change of Saturation and Standard Projective Charts

`PaperLib.AlgebraicGeometry.WonderfulModel.ProjCharts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/ProjCharts.lean) · 10 public theorems · 8 definitions · 800 lines

This module proves flat base-change formulas for effective Cartier colon, saturation, and finite intersections of quasi-coherent ideal sheaves, and constructs the `m + 1` standard polynomial dehomogenization charts of `projectiveSpace R m` together with homogeneous-coordinate overlap criteria and the pullback formula for `projCoordSubspaceIdealSheaf K m I` over any field `K`:

1. **Flat base change (`comap_colon_of_flat`, `comap_saturation_of_flat`, `comap_finset_inf_of_flat`)**: along any flat morphism of schemes `f : X ⟶ Y`, inverse image of quasi-coherent ideal sheaves commutes with colon division and saturation by an effective Cartier divisor `D : Y.IdealSheafData`, as well as with finite infima.
2. **Standard polynomial charts of projective coordinate subspaces (`projStandardChart`, `projStandardChart_analytificationMap_eq_iff`, `comap_projCoordSubspaceIdealSheaf_projStandardChart`, `mvProjIsoProjectiveSpace`)**: constructs the `m + 1` explicit dehomogenization open immersions `Spec (.of (MvPolynomial (Fin m) R)) ⟶ projectiveSpace R m`, relates them to homogeneous localization lifts on `Proj (MvPolynomial.homogeneousSubmodule (Fin (m + 1)) R)`, proves the homogeneous-ratio equality criterion on `K`-analytifications, and computes the pullback of `projCoordSubspaceIdealSheaf K m I` over any field `K`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData.comap_colon_of_flat`, `AlgebraicGeometry.Scheme.IdealSheafData.comap_saturation_of_flat`, `AlgebraicGeometry.Scheme.IdealSheafData.comap_finset_inf_of_flat`
- `AlgebraicGeometry.projStandardChart`, `AlgebraicGeometry.opensRange_projStandardChart`, `AlgebraicGeometry.iSup_opensRange_projStandardChart`, `AlgebraicGeometry.projStandardChart_preimage_basicOpen_succAbove`, `AlgebraicGeometry.projStandardChart_analytificationMap_eq_iff`, `AlgebraicGeometry.comap_projCoordSubspaceIdealSheaf_projStandardChart`
- `AlgebraicGeometry.mvProjIsoProjectiveSpace`, `AlgebraicGeometry.mvProjIsoProjectiveSpace_hom_over`, `AlgebraicGeometry.specMap_awayLift_comp_mvProjIsoProjectiveSpace`

**Literature-linked results**

- *theorem, close match* — Flat base-change commutation for ideal-sheaf colon, saturation, and finite intersections, and coordinate-subspace pullback formulas on standard projective charts. (10 declarations; Grothendieck & Dieudonné 1971; De Concini & Procesi 1995)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique. I*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*


### Permutohedral Step Betti-Number Recurrence Across Disjoint Centers

`PaperLib.AlgebraicGeometry.WonderfulModel.StepBetti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/StepBetti.lean) · 1 public theorems · 0 definitions · 400 lines

This module combines the single-center neighborhood and blowup homotopy equivalences from `CenterNeighborhood` with sequential blowups of pairwise disjoint centers (`blowupInfDisjointIso`) and the division-ring Mayer--Vietoris single-center blowup theorem (`blowupMayerVietoris_bettiNumber`) to prove the step Betti-number formula from stage `k` to stage `k + 1` in the projective permutohedral tower.

**Main declarations**

- `AlgebraicGeometry.permutohedralStage_step_bettiNumber`

**Literature-linked results**

- *theorem, close match* — Stage-to-stage Betti-number recurrence across pairwise disjoint blowup centers in the projective permutohedral tower. (1 declaration; De Concini & Procesi 1995; Gaiffi 1997; Huh & Katz 2012)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Huh & Katz 2012](https://doi.org/10.1007/s00208-011-0777-6), *Log-concavity of characteristic polynomials and the Bergman fan of matroids*


### Flat Base-Change Tower Comparison and Radial Homotopy Equivalence

`PaperLib.AlgebraicGeometry.WonderfulModel.TowerComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WonderfulModel/TowerComparison.lean) · 2 public theorems · 13 definitions · 1,193 lines

This module proves that for `0 < n` and every truncation level `k : ℕ`, the complex analytification `(wonderfulCoordModel ℂ n k).Analytification ℂ` of the affine De Concini–Procesi coordinate wonderful model is homotopy equivalent to `(permutohedralBlowup ℂ n k).Analytification ℂ`:

1. **Flatness of radial projection (`originBlowupToProj`, `flat_originBlowupToProj`)**: constructs `originBlowupToProj R m : originBlowup R m ⟶ projectiveSpace R m` over `Spec (.of R)` and proves that it is flat by identifying it on standard charts with univariate polynomial extension.
2. **Fiber-product tower comparison and complex homotopy equivalence (`wonderfulStagePullbackIso`, `wonderfulCoordModel_homotopyEquiv_of_pos`)**: identifies `(wonderfulStage K (m + 1) (r + 1))` with `pullback (originBlowupToProj K m) (permutohedralStage K m r).toProj` over any field `K`, and deduces a fiberwise radial homotopy equivalence over `ℂ` for all `0 < n` and `k : ℕ`.

**Main declarations**

- `AlgebraicGeometry.originBlowupToProj`, `AlgebraicGeometry.flat_originBlowupToProj`
- `AlgebraicGeometry.wonderfulStagePullbackIso`
- `AlgebraicGeometry.wonderfulCoordModel_homotopyEquiv_of_pos`

**Literature-linked results**

- *theorem, close match* — Flatness of radial projection, pullback identification of the affine wonderful tower with the projective permutohedral tower, and complex homotopy equivalence. (2 declarations; De Concini & Procesi 1995; Gaiffi 1997; Serre 1956)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [De Concini & Procesi 1995](https://doi.org/10.1007/bf01589496), *Wonderful models of subspace arrangements*; [Gaiffi 1997](https://doi.org/10.1007/s000290050013), *Blowups and cohomology bases for De Concini-Procesi models of subspace arrangements*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


