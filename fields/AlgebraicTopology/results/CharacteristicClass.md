# Characteristic Class

Area `PaperLib.AlgebraicTopology.CharacteristicClass` of DeepMind's PaperLib: 29 modules, 1,829 public theorems, 497 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelMusinBridge` | 14 | Borel–Musin Ideal Bridge via Complete Homogeneous Polynomials and Pieri Interlacing |
| `BundleClasses` | 35 | Stiefel–Whitney and Dual Stiefel–Whitney Characteristic Classes of Finite-Rank Vector Bundles |
| `ChernPolynomial` | 130 | Chern Polynomials, Pontryagin Classes, Chern Character, and Girard–Newton Identities |
| `ChernSlant` | 52 | Künneth Slant Pairings, Chern Slant Products, and Singular Euler Slants |
| `DualStiefelWhitney` | 94 | Universal Dual Stiefel–Whitney Polynomials, Borel Ideals, and Oriented Reductions |
| `DyerLashof` | 123 | Dual Steenrod Homology, Steinberger's Inverse Series, Dyer–Lashof Operations, and Thom Orientation |
| `EquivariantFormality` | 67 | Borel Circle-Equivariant Cohomology and Equivariant Formality |
| `ExteriorChern` | 43 | Exterior-Power Chern Roots, the Borel–Serre Identity, and Twisted Alternating Sums |
| `GrassmannGroebner` | 45 | Oriented Grassmannian Gröbner Bases and Monic Polynomial Extensions |
| `GysinTorsion` | 23 | Gysin Low-Degree Pullback, Integral Torsion Quotient, and Mod-2 Spin Criteria |
| `HirzebruchGenus` | 71 | Hirzebruch Characteristic Series, Mischenko's Logarithm Theorem, and Projective Genera |
| `LensBockstein` | 89 | Lens Space Cohomology, Bockstein Derivations, Cyclic Fourier Blocks, and Steenrod Sign Factors |
| `MilnorBasis` | 115 | The Milnor Basis of $\mathcal{A}(2)$ and $\mathcal{B}(2)$ |
| `MilnorHopf` | 62 | Milnor Hopf Algebra Structure, Ordered-Partition Antipode, and Finite Truncation Quotients |
| `OrthogonalCocycle` | 105 | Orthogonal Cocycles, Clutched Sphere Bundles, Čech Orientability, and Frame Homotopy Vanishing |
| `ProjectiveTruncation` | 95 | Nilpotent Formal Group Evaluation and Projective Cohomology Truncations |
| `RelativeSteenrod` | 17 | Relative Mod-2 Steenrod Squares, Adem Relations, and Module Cartan Formula |
| `RelativeSteenrodCup` | 16 | Open-Pair Relative Cup Compatibilities and Cartan Formulas for Steenrod Squares |
| `SegreEmbedding` | 85 | Coordinate Inclusions and Segre Embeddings of Complex Projective Spaces |
| `SimilitudeGysin` | 66 | Circle-Bundle Gysin Low-Degree Cohomology, Mod-2 Cup-Square Persistence, and Cutoff Transfer |
| `SplittingPrinciple` | 66 | The Splitting Principle and Mod-$2$ Chern Reduction |
| `SplittingPullback` | 48 | Diagonal Splitting Pullbacks, $\mathrm{SU}(2)$ Identities, and Parity Reflections |
| `StableInverse` | 65 | Stable Inverse Stiefel–Whitney Sequences, Truncated Polynomial Models, and Mod-2 Reduction Parity |
| `SteenrodSquare` | 82 | Graded Steenrod Squares, Polynomial Steenrod Algebra, Wu Formula, and Adem Relations |
| `StiefelWhitney` | 106 | Graded Stiefel–Whitney Sequences, Whitney Product Theorem, and Wu's Power-of-Two Theorem |
| `SymmetricPowerChern` | 59 | Symmetric-Power Chern Polynomials and Line-Bundle Twists |
| `SymmetricSteenrod` | 32 | Steenrod Algebra Action on Symmetric Functions, Wu's Formula, and the Thom Module |
| `ThomStiefelWhitney` | 9 | Stiefel–Whitney Characteristic Classes from the Thom Isomorphism and Steenrod Squares |
| `WuAdemIdentity` | 15 | Wu's Formula from the Adem Recurrence via the Thom Module |

### Borel–Musin Ideal Bridge via Complete Homogeneous Polynomials and Pieri Interlacing

`PaperLib.AlgebraicTopology.CharacteristicClass.BorelMusinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/BorelMusinBridge.lean) · 14 public theorems · 2 definitions · 657 lines

Connects the mod-`2` Borel ideal `AlgebraicTopology.borelIdeal` in the dual Stiefel–Whitney algebra `(ZMod 2)[w₁, …, wₖ]` to Musin's Stiefel truncation ideal `PaperLib.MvPolynomial.musinIdeal` in `(ZMod 2)[x₁, …, xₖ]` via the fundamental isomorphism `MvPolynomial.esymmAlgEquiv`:

1. **Dual Stiefel–Whitney polynomials as complete homogeneous symmetric polynomials**: identifies the image of `dualSWPoly k r` under `MvPolynomial.esymmAlgEquiv` with `MvPolynomial.hsymm (Fin k) (ZMod 2) r` by applying `PowerSeries.map` to `totalSWPowerSeries_mul_dualSWPowerSeries`.
2. **Integral Vandermonde, alternants, and alternating expansions**: defines the integral Vandermonde polynomial `AlgebraicTopology.vdmInt`, identifies it with `TauCeti.alternant (Fin k) ℤ (fun i ↦ k - 1 - i.1)`, reduces `vdmInt k` modulo `2` to `PaperLib.MvPolynomial.subsetSumFactor k 2`, and expands every `ℤ`-alternating polynomial in strictly decreasing `TauCeti.alternant`s.
3. **Pieri's interlacing identity and Borel–Musin bridge**: proves Pieri's rule `TauCeti.alternant (Fin k) ℤ θ * MvPolynomial.hsymm (Fin k) ℤ R =` `∑ μ ∈ pieriFinset k θ R, TauCeti.alternant (Fin k) ℤ μ`, bounds the leading exponent `μ ⟨0, hk⟩ ≥ R + k - 1`, and proves that whenever `k ≥ 1`, `k ≤ d`, and a symmetric polynomial `f` pulls back along `MvPolynomial.esymmAlgEquiv` into `borelIdeal (d + 1) k`, the product `PaperLib.MvPolynomial.subsetSumFactor k 2 * f` lies in `PaperLib.MvPolynomial.musinIdeal k d`.

**Main declarations**

- `AlgebraicTopology.esymmAlgEquiv_dualSWPoly`.
- `AlgebraicTopology.vdmInt`, `AlgebraicTopology.vdmInt_def`, `AlgebraicTopology.vdmInt_eq_alternant`, `AlgebraicTopology.rename_vdmInt`, `AlgebraicTopology.map_vdmInt_eq_subsetSumFactor`, `AlgebraicTopology.exists_eq_sum_alternant_of_alternating`.
- `AlgebraicTopology.pieriFinset`, `AlgebraicTopology.pieriFinset_def`, `AlgebraicTopology.mem_pieriFinset_iff`, `AlgebraicTopology.mem_pieriFinset_iff_pos`, `AlgebraicTopology.alternant_mul_hsymm`, `AlgebraicTopology.le_head_of_mem_pieriFinset`, `AlgebraicTopology.map_alternant_mem_musinIdeal`, `AlgebraicTopology.subsetSumFactor_mul_symm_mul_hsymm_mem_musinIdeal`, `AlgebraicTopology.subsetSumFactor_mul_mem_musinIdeal_of_symm_mem_borelIdeal`.

**Literature-linked results**

- *theorem, close match* — Identification of dual Stiefel–Whitney polynomials with complete homogeneous symmetric functions `h_r`, Pieri interlacing for alternants, and the Borel-to-Musin ideal transfer. (3 declarations; Macdonald 1995; Borel 1953; Musin 2011)

**Sources**: [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*; [Musin 2011](https://doi.org/10.17323/1609-4514-2011-11-1-139-147), *On Rigid Hirzebruch Genera*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*


### Stiefel–Whitney and Dual Stiefel–Whitney Characteristic Classes of Finite-Rank Vector Bundles

`PaperLib.AlgebraicTopology.CharacteristicClass.BundleClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/BundleClasses.lean) · 35 public theorems · 4 definitions · 511 lines

Flags: 21 results depend on megatheorems

This module establishes the Milnor–Stasheff characteristic class theory for point-indexed real finite-rank vector bundles (`TauCeti.FiniteRankBundleCore ℝ B`) valued in mod-$2$ singular cohomology `(TopCat.of B).modTwoCohomology`:

1. **Graded cohomology pullback of Stiefel–Whitney operations (standard Lean axioms)**:
- Proves that `TopCat.modTwoCohomologyMap` preserves `GradedMonoid.GOne.one`, `GradedMonoid.GMul.mul`, `trivialSWSeq`, `swWhitneySum`, `totalStiefelWhitney`, and the recursive stable inverse `invSWSeq`.
2. **Axiomatic consequences of a natural Stiefel–Whitney assignment (standard Lean axioms)**:
- Defines the predicate `AlgebraicTopology.IsNaturalBundleStiefelWhitney` for an assignment `w : ∀ {B : Type} [TopologicalSpace B], TauCeti.FiniteRankBundleCore ℝ B → ∀ i : ℕ, (TopCat.of B).modTwoCohomology i` satisfying rank bounds (`IsStiefelWhitneySeq`), isomorphism invariance, pullback naturality, Whitney sum multiplicativity (`swWhitneySum`), nontriviality on $\gamma_1^1 \to \mathbb{R}\mathrm{P}^1$, and Wu's Steenrod formula (`IsWuStiefelWhitney`).
- Proves under standard Lean axioms that any such assignment automatically vanishes on all trivial bundles (`trivialSWSeq`), satisfies nontriviality on $\gamma_n^1 \to \mathbb{R}\mathrm{P}^n$ for every $n \ge 1$, computes powers under `iteratedWhitneySum`, and satisfies complementary-rank vanishing `invSWSeq E.rank (w E) r = 0` for all $r > m$ whenever `E.AdmitsInverseOfRank m`.
3. **Thom–Steenrod existence theorem and canonical bundle characteristic classes**:
- Proves `AlgebraicTopology.milnor_stasheff_bundle_stiefelWhitney_existence` (Milnor & Stasheff 1974, Theorem 4.1 & Theorem 8.1) under standard Lean axioms via the Thom-isomorphism construction `thomBundleSW` from `PaperLib.AlgebraicTopology.CharacteristicClass.ThomStiefelWhitney`, and derives `@[megatheorem_corollary]` canonical characteristic classes `bundleStiefelWhitney`, `bundleTotalStiefelWhitney`, and `bundleDualStiefelWhitney` together with their Whitney product, pullback, Wu, and inverse-rank obstruction theorems.

**Main declarations**

- `TopCat.modTwoCohomologyMap_gOne`
- `TopCat.modTwoCohomologyMap_gMul`
- `TopCat.modTwoCohomologyMap_swWhitneySum`
- `TopCat.modTwoCohomologyMap_invSWSeq`
- `AlgebraicTopology.IsNaturalBundleStiefelWhitney`
- `AlgebraicTopology.IsNaturalBundleStiefelWhitney.eq_trivialSWSeq_trivial`
- `AlgebraicTopology.IsNaturalBundleStiefelWhitney.tautologicalLineCore_one_ne_zero`
- `AlgebraicTopology.IsNaturalBundleStiefelWhitney.invSWSeq_eq_zero_of_admitsInverseOfRank`
- `AlgebraicTopology.milnor_stasheff_bundle_stiefelWhitney_existence`
- `AlgebraicTopology.bundleStiefelWhitney`
- `AlgebraicTopology.bundleTotalStiefelWhitney`
- `AlgebraicTopology.bundleDualStiefelWhitney`
- `AlgebraicTopology.bundleDualStiefelWhitney_eq_zero_of_admitsInverseOfRank`

**Literature-linked results**

- *theorem, exact match* — Existence of natural Stiefel–Whitney classes for real vector bundles and immersion/stable-inverse vanishing of dual Stiefel–Whitney classes. (3 declarations; Milnor & Stasheff 1974; Thom 1952; Wu 1950)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*; [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; Hatcher 2002, *Algebraic topology*


### Chern Polynomials, Pontryagin Classes, Chern Character, and Girard–Newton Identities

`PaperLib.AlgebraicTopology.CharacteristicClass.ChernPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/ChernPolynomial.lean) · 130 public theorems · 16 definitions · 964 lines

This module develops the symmetric-polynomial calculus of formal Chern and Pontryagin splitting roots, power-sum and rational Chern characters, dual bundle sign involutions and weight-$n$ Chern monomials, and the Girard–Newton and sphere factorial identities.

**Main declarations**

- `totalChernPoly`, `chernClass`, `firstChernClass`, `topChernClass`, `HasTrivialFirstChern`: total Chern polynomial, Chern classes, trace and top classes, and trivial-first-Chern predicate.
- `tensorRoots`, `chernCharPow`, `chernChar`, `chernChar_tensorRoots`: pairwise-sum tensor roots, power-sum and rational Chern character components, and Cauchy multiplicativity.
- `totalPontryaginPoly`, `pontryaginClass`, `pontryaginClass_eq_chernClass_sq`, `chernClass_sumElim_neg_even`, `chernClass_sumElim_neg_odd`: total Pontryagin polynomial, Pontryagin classes, squared-root Chern reduction, and complexified paired-root identities.
- `signedChernVal`, `dualChernSeq`, `chernMonomial`, `topChernPartition`, `unitChernPartition`, `weightNormPartition`: dual bundle Chern signs, Chern monomials, and weight-$n$ partitions.
- `sum_chernClass_mul_chernCharPow_eq`, `chernClass_eq_factorial_mul_chernChar_of_vanishing`, `pontryaginClass_sumElim_of_vanishing`, `pontryaginClass_eq_factorial_mul_chernChar_of_vanishing`: Girard–Newton recurrence and sphere factorial formulas.

**Literature-linked results**

- *theorem, exact match* — Girard–Newton recurrence between Chern classes and power sums, and the factorial identities `c_n = (-1)^{n-1}(n-1)! ch_n` and `p_k = (-1)^{k-1}(2k-1)! ch_{2k}` when lower classes vanish. (3 declarations; Hirzebruch 1966; Milnor & Stasheff 1974; Macdonald 1995)

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Künneth Slant Pairings, Chern Slant Products, and Singular Euler Slants

`PaperLib.AlgebraicTopology.CharacteristicClass.ChernSlant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/ChernSlant.lean) · 52 public theorems · 14 definitions · 811 lines

This module develops bilinear Künneth slant pairings on tensor products of modules, Chern and first Chern slant products of formal root families over tensor-product algebras, homology-isomorphism slant descent on chain complexes, and singular Euler class slant naturality over product spaces. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.CharacteristicClass.tensorSlant`: Künneth slant pairing $(M \otimes_R N) \to_R P \to_R M$ induced by an $R$-bilinear pairing $N \to_R P \to_R R$.
- `PaperLib.AlgebraicTopology.CharacteristicClass.chernSlant`, `PaperLib.AlgebraicTopology.CharacteristicClass.firstChernSlant`: $k$-th and first Chern slant products of formal splitting roots $x : \iota \to A \otimes_R B$.
- `PaperLib.AlgebraicTopology.CharacteristicClass.homologyLinearEquivOfQuasiIsoAt`, `PaperLib.AlgebraicTopology.CharacteristicClass.homologyLinearEquivOfBijective`, `PaperLib.AlgebraicTopology.CharacteristicClass.slantDescent`: canonical $R_0$-linear homology equivalences and descended slant maps along degreewise quasi-isomorphisms.
- `PaperLib.AlgebraicTopology.CharacteristicClass.twoTorusZeroDiffComplex`, `PaperLib.AlgebraicTopology.CharacteristicClass.twoTorusSwapChainMap`, `PaperLib.AlgebraicTopology.CharacteristicClass.twoTorusFstProjChainMap`: zero-differential two-torus chain complex over $\mathbb{Z}$ together with its coordinate-swap automorphism and first-coordinate projection.
- `PaperLib.AlgebraicTopology.CharacteristicClass.uliftIntMod`, `PaperLib.AlgebraicTopology.CharacteristicClass.uliftIntMulHom`, `PaperLib.AlgebraicTopology.CharacteristicClass.toModuleCatIntCohomology`, `PaperLib.AlgebraicTopology.CharacteristicClass.ofModuleCatIntCohomology`, `PaperLib.AlgebraicTopology.CharacteristicClass.singularEulerSlant`: small integral coefficient object $\mathrm{ULift}\,\mathbb{Z}$, integer multiplication pairing, linear-enrichment transports, and singular Euler slant product $z \mapsto e(E, o) / z$.

**Main results**

- `PaperLib.AlgebraicTopology.CharacteristicClass.tensorSlant_tmul`, `PaperLib.AlgebraicTopology.CharacteristicClass.tensorSlant_map_left`, `PaperLib.AlgebraicTopology.CharacteristicClass.tensorSlant_map_right`: pure-tensor evaluation, left covariance, and right adjoint naturality of the Künneth slant pairing.
- `PaperLib.AlgebraicTopology.CharacteristicClass.chernSlant_zero`, `PaperLib.AlgebraicTopology.CharacteristicClass.chernSlant_one`, `PaperLib.AlgebraicTopology.CharacteristicClass.firstChernSlant_sumElim`, `PaperLib.AlgebraicTopology.CharacteristicClass.firstChernSlant_pullback`, `PaperLib.AlgebraicTopology.CharacteristicClass.chernSlant_comp_equiv`, `PaperLib.AlgebraicTopology.CharacteristicClass.chernSlant_pullback`: normalization, Whitney additivity, reindexing invariance, and pullback naturality of Chern slant products.
- `PaperLib.AlgebraicTopology.CharacteristicClass.quasiIsoAt_moduleCat_iff_bijective`, `PaperLib.AlgebraicTopology.CharacteristicClass.slantDescent_comp_homologyMap`, `PaperLib.AlgebraicTopology.CharacteristicClass.comp_homologyMap_eq_iff_eq_slantDescent`, `PaperLib.AlgebraicTopology.CharacteristicClass.exists_quasiIsoAt_twoTorus`, `PaperLib.AlgebraicTopology.CharacteristicClass.not_quasiIsoAt_twoTorusFstProj`, `PaperLib.AlgebraicTopology.CharacteristicClass.exists_not_quasiIsoAt_twoTorus`: homology-map bijectivity equivalence, uniqueness of descended slant maps, and positive and negative two-torus quasi-isomorphism witnesses.
- `PaperLib.AlgebraicTopology.CharacteristicClass.singularSlant_eulerClass_pullback`, `PaperLib.AlgebraicTopology.CharacteristicClass.singularEulerSlant_neg`, `PaperLib.AlgebraicTopology.CharacteristicClass.singularEulerSlant_pullback`: orientation reversal and pullback naturality of the singular Euler slant product.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Universal Dual Stiefel–Whitney Polynomials, Borel Ideals, and Oriented Reductions

`PaperLib.AlgebraicTopology.CharacteristicClass.DualStiefelWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/DualStiefelWhitney.lean) · 94 public theorems · 14 definitions · 1,097 lines

Flags: 1 formalization caveat

Constructs the universal dual Stiefel–Whitney polynomials `dualSWPoly k r ∈ (ZMod 2)[w₁, …, wₖ]` (`wᵢ = X (i - 1)` of weight `i`), proves power-series inversion `(1 + w₁ t + ⋯ + wₖ tᵏ)⁻¹ = ∑ r, w̄ᵣ tʳ`, derives their multinomial expansion and weighted homogeneity, and develops Borel ideals (`borelIdealOfCodim`, `borelIdeal`) and mod-`w₁` oriented reductions (`orientedDualSWPoly`, `orientedDualSWPolyInt`), including `2ⁱ`-step Frobenius recurrences, the shift identity `w₃^(2ⁱ - 1) * gᵣ^(2ⁱ) = g_{2ⁱ(r+3) - 3}`, Korbaš vanishing `g_{2ᵗ - 3} = 0`, `w₄`-free identities, rank-4 coefficients, and low-degree witnesses.

**Main declarations**

- `AlgebraicTopology.swWeight`, `AlgebraicTopology.dualSWPoly`, `AlgebraicTopology.totalSWPowerSeries`, `AlgebraicTopology.dualSWPowerSeries`, `AlgebraicTopology.totalSWPowerSeries_mul_dualSWPowerSeries`, `AlgebraicTopology.isWeightedHomogeneous_dualSWPoly`, `AlgebraicTopology.coeff_dualSWPoly`, `AlgebraicTopology.borelIdealOfCodim`, `AlgebraicTopology.borelIdeal`.
- `AlgebraicTopology.orientedSWWeight`, `AlgebraicTopology.killW1`, `AlgebraicTopology.killLast`, `AlgebraicTopology.orientedDualSWPoly`, `AlgebraicTopology.orientedDualSWPolyInt`, `AlgebraicTopology.orientedBorelIdealOfCodim`, `AlgebraicTopology.orientedBorelIdeal`, `AlgebraicTopology.orientedDualSWPolyInt_recurrence_pow_two`, `AlgebraicTopology.orientedDualSWPolyInt_three_frobenius_shift`, `AlgebraicTopology.orientedDualSWPoly_three_pow_two_sub_three`, `AlgebraicTopology.orientedDualSWPoly_three_eq_rename_two`.
- `PaperLib.MvPolynomial.subsetSumFactor`, `PaperLib.MvPolynomial.subsetSumFactor_def`, `PaperLib.MvPolynomial.subsetSumFactor_one`, `PaperLib.MvPolynomial.subsetSumFactor_ne_zero`, `PaperLib.MvPolynomial.isHomogeneous_subsetSumFactor`, `PaperLib.MvPolynomial.isSymmetric_subsetSumFactor`.

**Literature-linked results**

- *theorem, exact match* — Recurrence, formal power-series inversion, weighted homogeneity of dual Stiefel–Whitney polynomials, and properties of mod-2 subset-sum factors. (9 declarations; Borel 1953; Milnor & Stasheff 1974)

**Sources**: [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Dual Steenrod Homology, Steinberger's Inverse Series, Dyer–Lashof Operations, and Thom Orientation

`PaperLib.AlgebraicTopology.CharacteristicClass.DyerLashof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/DyerLashof.lean) · 123 public theorems · 23 definitions · 1,183 lines

As an $\mathcal{E}_\infty$-ring spectrum, $H\mathbb{F}_2$ endows $\mathcal{A}_* = \mathbb{F}_2[\xi_1, \xi_2, \dots]$ with Dyer–Lashof operations governed by Steinberger's inverse power series, while the Thom orientation sends positive-degree cobordism classes to decomposables.

**Main declarations**

- `AlgebraicTopology.DyerLashofOps`, `AlgebraicTopology.mvPolyTotalQ`, `AlgebraicTopology.mvPolyDyerLashof`, `AlgebraicTopology.DyerLashofOps.ofMvPolynomial`
- `AlgebraicTopology.SteenrodHomology`, `AlgebraicTopology.SteenrodHomology.xi`, `AlgebraicTopology.SteenrodHomology.xiBar`, `AlgebraicTopology.SteenrodHomology.steinbergerCoeff`, `AlgebraicTopology.SteenrodHomology.steinbergerSeries`, `AlgebraicTopology.SteenrodHomology.xiTotalSeries`, `AlgebraicTopology.SteenrodHomology.steinbergerSeries_mul_xiTotalSeries`
- `AlgebraicTopology.SteenrodHomology.IsDyerLashofSeries`, `AlgebraicTopology.SteenrodHomology.steenrodConjSeries`, `AlgebraicTopology.SteenrodHomology.steenrodGenSeries`, `AlgebraicTopology.SteenrodHomology.steenrodGenQ`, `AlgebraicTopology.SteenrodHomology.dyerLashof_xiBar`, `AlgebraicTopology.SteenrodHomology.dyerLashof_two_pow_xiBar`
- `AlgebraicTopology.SteenrodHomology.augmentationIdeal`, `AlgebraicTopology.SteenrodHomology.decomposableIdeal`, `AlgebraicTopology.SteenrodHomology.thomOrientationHom`, `AlgebraicTopology.SteenrodHomology.constantCoeff_pderiv_eq_zero_of_mem_decomposableIdeal`, `AlgebraicTopology.SteenrodHomology.xi_not_mem_decomposableIdeal`

**Literature-linked results**

- *theorem, exact match* — Milnor conjugate recurrence, Steinberger's inverse-series recurrence for `Qⁱ` on `H_* H𝔽₂`, and decomposability of positive-degree Thom orientation images. (4 declarations; Bruner, May, McClure & Steinberger 1986; Milnor 1958; Dyer & Lashof 1962)

**Sources**: [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*; [Araki & Kudo 1956](https://doi.org/10.2206/kyushumfs.10.85), *Topology of Hn-spaces and H-squaring operations*; [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Bruner, May, McClure & Steinberger 1986](https://doi.org/10.1007/bfb0075405), *H∞ Ring Spectra and their Applications*; [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*


### Borel Circle-Equivariant Cohomology and Equivariant Formality

`PaperLib.AlgebraicTopology.CharacteristicClass.EquivariantFormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/EquivariantFormality.lean) · 67 public theorems · 26 definitions · 873 lines

This module develops the polynomial classifying-space cohomology grading $H^*(BS^1; R) = R[u]$ ($\deg u = 2$), complex projective Hopf truncations $H^*(\mathbb{CP}^N; R) = R[u]/(u^{N+1})$, equivariant formality of graded $R$-modules with Euler multiplication and fiber restriction, iterated division by $u$, and the canonical graded $R$-linear formality decomposition:

1. **Borel $BS^1$ cohomological grading**: Over any semiring $R$, we define the degree-$k$ coefficient functional `bs1CoeffDeg`, the cohomological degree-$k$ submodule `bs1DegreeSubmodule`, and the degree-$k$ generator `uCohomDeg`.
2. **Projective Hopf truncations and transition maps**: Over any commutative ring $R$, we define `hopfIdeal`, the truncated polynomial cohomology ring `CPNCohomology`, the surjective quotient homomorphism `hopfTruncationHom` with exact kernel `hopfIdeal`, and compatible transition maps `hopfTransitionHom` for $N \le M$.
3. **Equivariant formality and graded module decomposition**: Over any associative ring $R$, we define the `Prop` typeclass `IsEquivariantlyFormal`, its section constructor, the unique degree-lowering division operator `divU`, iterated operators `mulUPow` and `divUPow`, component projections `decompComponent`, biorthogonality, reconstruction `formalityReconstruct`, and the canonical $R$-linear isomorphism `equivariantFormalityEquiv`.
4. **Classifying-space point fibration and non-vacuity witnesses**: We prove equivariant formality of the classifying-space point fibration on $H^*(BS^1; R)$ and of the coordinate-shift graded module over any $R$-module $M$, together with `[Nontrivial]` positive and zero-map negative witnesses.

**Main declarations**

- `AlgebraicTopology.bs1CoeffDeg`, `AlgebraicTopology.bs1DegreeSubmodule`, `AlgebraicTopology.uCohomDeg`: Borel $BS^1$ degree-$k$ coefficient extraction, homogeneous submodules, and canonical monomial generators.
- `AlgebraicTopology.hopfIdeal`, `AlgebraicTopology.CPNCohomology`, `AlgebraicTopology.hopfTruncationHom`, `AlgebraicTopology.hopfTransitionHom`: Hopf ideals $(u^{N+1})$, truncated projective cohomology rings, and truncation/transition homomorphisms.
- `AlgebraicTopology.IsEquivariantlyFormal`, `AlgebraicTopology.divU`, `AlgebraicTopology.mulUPow`, `AlgebraicTopology.divUPow`, `AlgebraicTopology.equivariantFormalityEquiv`: equivariant formality class, division by $u$, iterated shifts, and the canonical $R$-linear equivalence $(\forall j : \mathrm{Fin}(k / 2 + 1), H (k - 2 * j.\mathrm{val})) \simeq_R E^k$.
- `AlgebraicTopology.instIsEquivariantlyFormalBS1Point`, `AlgebraicTopology.bs1PointFormalityEquiv`, `AlgebraicTopology.instIsEquivariantlyFormalCoordShift`, `AlgebraicTopology.not_isEquivariantlyFormal_zero_mulU`, `AlgebraicTopology.not_isEquivariantlyFormal_zero_fStar`: classifying-space point fibration formality and nontrivial positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Section criterion for circle-equivariant formality and exact division by the equivariant Euler class `u`. (3 declarations; Goresky, Kottwitz & MacPherson 1998)

**Sources**: [Goresky, Kottwitz & MacPherson 1998](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Exterior-Power Chern Roots, the Borel–Serre Identity, and Twisted Alternating Sums

`PaperLib.AlgebraicTopology.CharacteristicClass.ExteriorChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/ExteriorChern.lean) · 43 public theorems · 2 definitions · 1,026 lines

Formal exterior-power Chern roots $\Lambda^p(x)$ over arbitrary finite index sets and commutative rings, the integral and rational Borel–Serre identities, the index-weighted exterior Chern character formulas, the line-bundle twisted exterior sum reindexing and degree-$n$ evaluation, and `[Nontrivial R]` non-vacuity and sign-separation witnesses.

**Main declarations**

- `AlgebraicTopology.exteriorChernRoots`, `AlgebraicTopology.exteriorPowersetEquiv`, `AlgebraicTopology.exteriorChernRoots_comp_equiv`, `AlgebraicTopology.map_exteriorChernRoots`, `AlgebraicTopology.exteriorChernRoots_neg`, `AlgebraicTopology.firstChernClass_exteriorChernRoots`, `AlgebraicTopology.chernClass_one_exteriorChernRoots`: formal Chern roots of $\Lambda^p E$, functoriality, negation, and first Chern class.
- `AlgebraicTopology.sum_neg_one_pow_chernCharPow_exteriorChernRoots`, `AlgebraicTopology.sum_neg_one_pow_chernCharPow_exteriorChernRoots_of_lt`, `AlgebraicTopology.sum_neg_one_pow_chernCharPow_exteriorChernRoots_top`, `AlgebraicTopology.sum_neg_one_pow_chernChar_exteriorChernRoots`, `AlgebraicTopology.sum_neg_one_pow_chernChar_exteriorChernRoots_of_lt`, `AlgebraicTopology.sum_neg_one_pow_chernChar_exteriorChernRoots_top`: integral and rational Borel–Serre alternating exterior Chern character identities.
- `AlgebraicTopology.sum_index_neg_one_pow_chernCharPow_exterior_of_add_two_le`, `AlgebraicTopology.sum_index_neg_one_pow_chernCharPow_exterior_of_add_one_eq`, `AlgebraicTopology.two_mul_sum_index_neg_one_pow_chernCharPow_exterior`, `AlgebraicTopology.sum_index_neg_one_pow_chernChar_exterior_of_add_two_le`, `AlgebraicTopology.sum_index_neg_one_pow_chernChar_exterior_of_add_one_eq`, `AlgebraicTopology.sum_index_neg_one_pow_chernChar_exterior`: index-weighted alternating exterior Chern character identities ($p \le n - 2$, $p = n - 1$, $p = n$).
- `AlgebraicTopology.sum_neg_one_pow_succ_mul_twisted_step`, `AlgebraicTopology.chernClass_sumElim_unit`, `AlgebraicTopology.chernChar_tensorRoots_unit`, `AlgebraicTopology.sum_twisted_exterior_chernCharPow`, `AlgebraicTopology.sum_twisted_exterior_chernChar`, `AlgebraicTopology.sum_twisted_exterior_chernChar_of_lt`, `AlgebraicTopology.sum_twisted_exterior_chernChar_top`, `AlgebraicTopology.sum_twisted_exterior_chernChar_top_of_pos`: line-bundle twisted exterior sum reindexing and degree-$\le n$ evaluations.
- `AlgebraicTopology.exists_borelSerre_ne_zero`, `AlgebraicTopology.exists_twisted_exterior_ne_zero`, `AlgebraicTopology.twisted_step_sign_separation_int`, `AlgebraicTopology.index_weighted_exterior_sign_separation_rat`: `[Nontrivial R]` witnesses and concrete sign-separation evaluations.

**Literature-linked results**

- *theorem, exact match* — First Chern class of `Λ^p E`, index-weighted Borel–Serre exterior Chern character identity, and twisted alternating top-degree evaluation. (4 declarations; Borel & Serre 1953; Hirzebruch 1966; Fulton 1998)

**Sources**: [Borel & Serre 1953](https://doi.org/10.2307/2372495), *Groupes de Lie et puissances réduites de Steenrod*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Atiyah & Hirzebruch 1961](https://doi.org/10.1090/pspum/003/0139181), *Vector bundles and homogeneous spaces*


### Oriented Grassmannian Gröbner Bases and Monic Polynomial Extensions

`PaperLib.AlgebraicTopology.CharacteristicClass.GrassmannGroebner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/GrassmannGroebner.lean) · 45 public theorems · 17 definitions · 1,225 lines

Develops the Gröbner-basis theory for the oriented Grassmannian Borel ideals in ranks `3` and `4` over `ZMod 2` (`MvPolynomial (Fin 2) (ZMod 2)`, `MvPolynomial (Fin 3) (ZMod 2)`, and quadratic / monic polynomial extensions in `MvPolynomial (Fin (n + 1)) (ZMod 2)`), built on `PaperLib.AlgebraicTopology.CharacteristicClass.DualStiefelWhitney`, `TauCeti.RingTheory.MvPolynomial.Groebner`, and `PaperLib.RingTheory.Groebner`:

1. **Permuted lexicographic monomial orders** (`grassmannLex2`, `grassmannLex3`, `grassmannLex4`): `w₃ ≺ w₂`, `w₃ ≺ w₂ ≺ w₄`, and `w₃ ≺ w₂ ≺ w₄ ≺ a`, realized cleanly via `MonomialOrder.comapEquiv`, with `@[simp]` coordinate comparisons and `rename Fin.castSucc` compatibility.
2. **Colović–Prvulović standard-monomial exponent set** (`grassmannExpSet`, `grassmannExpFinset`): `T_t = {(b, c) | ∀ i < t, b < 2^(t-1) - 2^i ∨ c < 2^i - 1}` with explicit finiteness, membership characterization, and concrete cardinality `(grassmannExpFinset 3).card = 7`.
3. **Unconditional Colović–Prvulović rank-3 Gröbner basis** (`grassmannGroebnerSet2`): for `t ≥ 2`, `{g_{2^t - 3 + 2^i} | 0 ≤ i < t}` has leading monomials `w₂^(2^(t-1) - 2^i) w₃^(2^i - 1)`, forms a `grassmannLex2`-Gröbner basis of `orientedBorelIdealOfCodim (2^t - 3) 2` via telescoping S-polynomial standard representations, and yields an explicit `Module.Basis` indexed by `grassmannExpFinset t` with dimension `(grassmannExpFinset t).card`.
4. **General monic polynomial extension Gröbner basis theorem** (`isGroebnerBasis_insert_monic`, `isGroebnerBasis_insert_monic_quadratic`): adjoining any polynomial `f` with leading monomial `X (Fin.last n) ^ d` (`d ≥ 1`) under an elimination order putting `Fin.last n` above `Fin.castSucc '' univ` to a Gröbner basis `G₀` of `I₀` yields a Gröbner basis `insert f (rename Fin.castSucc '' G₀)` of `Ideal.map (rename Fin.castSucc) I₀ ⊔ Ideal.span {f}`, with standard monomials `Fin d × standardMonomials I₀` and quotient dimension `d * finrank (quotient I₀)`.
5. **Rank-4 oriented Borel Gröbner basis and dimension** (`grassmannGroebnerSet3`): for `t ≥ 2`, `{g_{2^t - 3 + 2^i} | 0 ≤ i < t} ∪ {g_{2^t}}` is a `grassmannLex3`-Gröbner basis of `orientedBorelIdealOfCodim (2^t - 4) 3`, giving an explicit `Module.Basis` of `MvPolynomial (Fin 3) (ZMod 2) ⧸ orientedBorelIdealOfCodim (2^t - 4) 3` indexed by `Fin (2 ^ (t - 2)) × grassmannExpFinset t`, dimension `2^(t - 2) * (grassmannExpFinset t).card`, and the concrete rank-4 witness `finrank = 14` at `t = 3`.

**Main declarations**

- `AlgebraicTopology.grassmannLex2`, `AlgebraicTopology.grassmannLex3`, `AlgebraicTopology.grassmannLex4`, `AlgebraicTopology.grassmannLex3_rename_castSucc_le_iff`, `AlgebraicTopology.grassmannLex4_rename_castSucc_le_iff`.
- `AlgebraicTopology.grassmannExpSet`, `AlgebraicTopology.grassmannExpFinset`, `AlgebraicTopology.mem_grassmannExpFinset_iff`, `AlgebraicTopology.card_grassmannExpFinset_three`.
- `AlgebraicTopology.grassmannGroebnerSet2`, `AlgebraicTopology.span_grassmannGroebnerSet2_eq`, `AlgebraicTopology.grassmannLex2_degree_gen2`, `AlgebraicTopology.isGroebnerBasis_grassmannGroebnerSet2`, `AlgebraicTopology.standardMonomials2Equiv`, `AlgebraicTopology.orientedBorelQuotient2Basis`, `AlgebraicTopology.finrank_orientedBorelQuotient2_eq`.
- `AlgebraicTopology.isGroebnerBasis_insert_monic`, `AlgebraicTopology.isGroebnerBasis_insert_monic_quadratic`, `AlgebraicTopology.standardMonomialsInsertMonicEquiv`, `AlgebraicTopology.basisQuotientInsertMonic`, `AlgebraicTopology.finrank_quotient_insert_monic`, `AlgebraicTopology.finrank_quotient_insert_monic_quadratic`.
- `AlgebraicTopology.grassmannGroebnerSet3`, `AlgebraicTopology.span_grassmannGroebnerSet3_eq`, `AlgebraicTopology.grassmannLex3_degree_gen3`, `AlgebraicTopology.grassmannLex3_degree_g_two_pow`, `AlgebraicTopology.isGroebnerBasis_grassmannGroebnerSet3`, `AlgebraicTopology.standardMonomials3Equiv`, `AlgebraicTopology.orientedBorelQuotient3Basis`, `AlgebraicTopology.finrank_orientedBorelQuotient3_eq`, `AlgebraicTopology.finrank_orientedBorelQuotient3_three`.

**Literature-linked results**

- *theorem, close match* — Monic-extension Gröbner basis theorem and explicit Gröbner bases and `𝔽₂`-dimensions for oriented Grassmannian Borel quotients in low ranks. (6 declarations; Cox, Little & O'Shea 2007; Borel 1953)

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*


### Gysin Low-Degree Pullback, Integral Torsion Quotient, and Mod-2 Spin Criteria

`PaperLib.AlgebraicTopology.CharacteristicClass.GysinTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/GysinTorsion.lean) · 23 public theorems · 3 definitions · 532 lines

This module establishes the low-degree pullback, integral torsion quotient, and mod-$2$ orientability and spin kernel consequences of the Gysin long exact sequence of a real vector bundle, all proved unconditionally under standard Lean axioms:

1. **Abstract Gysin Integral Torsion Quotient**: for any exact sequence of additive abelian groups $H_0 \xrightarrow{\mu} H_r \xrightarrow{p} H_S \to 0$ with $p$ surjective and additive equivalences $\alpha_0 : H_0 \simeq_+ \mathbb{Z}$ and $\alpha_r : H_r \simeq_+ \mathbb{Z}$ sending $\alpha_r(\mu(\alpha_0^{-1}(1))) = k$, `ker_comp_symm_eq_span_singleton` identifies $\ker(p \circ \alpha_r^{-1}) = (k)$ and `gysinTorsionAddEquiv` constructs the explicit additive isomorphism $H_S \simeq_+ \mathbb{Z}/|k|\mathbb{Z}$ (`ZMod k.natAbs`).
2. **Gysin Low-Degree Pullback and Degree-$r$ Surjectivity**: relative Thom-pair vanishing under $H^1(B; M) = 0$ (`isZero_thomPair_one_add_of_isZero_base_one`), low-degree injectivity (`gysinSlitPullback_injective_of_lt`), bijectivity (`gysinSlitPullback_bijective_of_add_one_lt`, bundled as `gysinSlitPullbackLinearEquiv`), degree-$r$ surjectivity (`gysinSlitPullback_surjective_of_isZero_base_one`), and degree-$r$ exactness (`exact_gysinCupEuler_zero_gysinSlitPullback`).
3. **Integral Bundle Torsion and Mod-$2$ Slit-Bundle Spin Criteria**: bundle specialization `gysinSlitTorsionAddEquiv` ($H^r(E^\times; \mathbb{Z}) \simeq_+ \mathbb{Z}/|k|\mathbb{Z}$) and mod-$2$ orientability and spin kernel characterizations in degree $1$ (`gysinSlitPullback_one_mod2_eq_zero_iff`, `gysinSlitPullback_one_mod2_eq_zero_iff_of_two_le`), rank $r = 2$ (`gysinSlitPullback_two_mod2_eq_zero_iff_of_rank_two`, `gysinSlitPullback_two_mod2_eq_zero_iff_of_rank_two_connected`), and degree $2$ / rank $r \ge 3$ (`gysinSlitPullback_two_mod2_eq_zero_iff`, `gysinSlitPullback_two_mod2_eq_zero_iff_of_three_le`).

**Main definitions**

- All public declarations live in `PaperLib.AlgebraicTopology.CharacteristicClass`:
- `gysinTorsionAddEquiv`: explicit additive isomorphism $H_S \simeq_+ \mathbb{Z}/|k|\mathbb{Z}$ from an exact sequence $H_0 \xrightarrow{\mu} H_r \xrightarrow{p} H_S \to 0$ with $H_0 \simeq_+ \mathbb{Z}$ and $H_r \simeq_+ \mathbb{Z}$.
- `gysinSlitPullbackLinearEquiv`: bundled $K$-linear equivalence $H^m(B; M) \simeq_K H^m(E^\times; M)$ for $m + 1 < r$ when $H^n(E, E^\times; M) = 0$ for all $n < r$.
- `gysinSlitTorsionAddEquiv`: integral Gysin torsion quotient $H^r(E^\times; \mathbb{Z}) \simeq_+ \mathbb{Z}/|k|\mathbb{Z}$.

**Main results**

- `ker_comp_symm_eq_span_singleton`, `gysinTorsionAddEquiv_apply`, `gysinTorsionAddEquiv_symm_intCast`: kernel identification and forward/inverse evaluation formulas for `gysinTorsionAddEquiv`.
- `isZero_thomPair_one_add_of_isZero_base_one`, `isZero_thomPair_add_one_of_isZero_base_one`, `gysinSlitPullback_injective_of_isZero`, `gysinSlitPullback_eq_zero_iff_of_isZero`, `gysinSlitPullback_surjective_of_isZero_succ`, `gysinSlitPullback_injective_of_lt`, `gysinSlitPullback_bijective_of_add_one_lt`, `gysinSlitPullbackLinearEquiv_apply`, `gysinSlitPullback_linearEquiv_symm`, `gysinSlitPullbackLinearEquiv_symm_apply`, `gysinSlitPullback_surjective_of_isZero_base_one`, `exact_gysinCupEuler_zero_gysinSlitPullback`: low-degree injectivity/bijectivity and degree-$r$ surjectivity/exactness of `gysinSlitPullback`.
- `gysinSlitTorsionAddEquiv_apply`, `gysinSlitTorsionAddEquiv_symm_intCast`, `gysinSlitPullback_one_mod2_eq_zero_iff`, `gysinSlitPullback_one_mod2_eq_zero_iff_of_two_le`, `gysinSlitPullback_two_mod2_eq_zero_iff_of_rank_two`, `gysinSlitPullback_two_mod2_eq_zero_iff_of_rank_two_connected`, `gysinSlitPullback_two_mod2_eq_zero_iff`, `gysinSlitPullback_two_mod2_eq_zero_iff_of_three_le`: bundle integral torsion formulas and mod-$2$ orientability and spin kernel criteria.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Hatcher 2002, *Algebraic topology*


### Hirzebruch Characteristic Series, Mischenko's Logarithm Theorem, and Projective Genera

`PaperLib.AlgebraicTopology.CharacteristicClass.HirzebruchGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/HirzebruchGenus.lean) · 71 public theorems · 9 definitions · 962 lines

Flags: 1 formalization caveat

This module formalizes the Hirzebruch characteristic-series correspondence between one-dimensional formal group laws over commutative $\mathbb{Q}$-algebras and normalized power series $Q \in 1 + T A\llbracket T \rrbracket$, Mischenko's logarithm theorem expressing the formal logarithm coefficients of a formal group law in terms of the Hirzebruch projective genus $\Phi_Q(\mathbb{CP}^n) = \mathrm{coeff}_n\bigl(Q(T)^{n+1}\bigr)$, the multiplicative-sequence specialization on $\mathbb{CP}^n$, and the exact projective-space evaluations for the additive, topological Euler, Bott-normalized Todd, and Hirzebruch $L$-signature genera.

**Main declarations**

- `PaperLib.PowerSeries.IsNormalizedGenusSeries`, `PaperLib.PowerSeries.hirzebruchCoordinate`, `PaperLib.PowerSeries.hirzebruchFormalGroup`: normalized Hirzebruch characteristic series $Q(0) = 1$, the strict formal coordinate $P_Q(T) = T \cdot Q(T)^{-1}$, and the associated commutative formal group law $F_Q(X, Y) = P_Q\bigl(L_Q(X) + L_Q(Y)\bigr)$ over arbitrary commutative rings.
- `PaperLib.FormalGroup.expDivX`, `PaperLib.FormalGroup.hirzebruchSeries`, `PaperLib.FormalGroup.eq_hirzebruchSeries_iff`, `PaperLib.FormalGroup.hirzebruchEquiv`: divided formal exponential $\widetilde{\exp}_F$, Hirzebruch characteristic series $Q_F(T) = \widetilde{\exp}_F(T)^{-1}$, unique characterization $Q_F(T) \cdot \exp_F(T) = T$, and the exact bijection `FormalGroup A ≃ {Q : A⟦X⟧ // PaperLib.PowerSeries.IsNormalizedGenusSeries Q}` over commutative $\mathbb{Q}$-algebras.
- `PaperLib.PowerSeries.projectiveGenus`, `PaperLib.PowerSeries.aeval_choose_multiplicativeSequence_eq_projectiveGenus`, `PaperLib.FormalGroup.todd`: the Hirzebruch projective genus $\Phi_Q(\mathbb{CP}^n)$, its agreement with Hirzebruch's multiplicative sequence evaluated at $c_j = \binom{n+1}{j}$, and the Bott-normalized Todd formal group law $F_{\mathrm{Td}}(X, Y) = X + Y - X Y$.
- `PaperLib.FormalGroup.nsmul_coeff_succ_log_eq_projectiveGenus`, `PaperLib.FormalGroup.coeff_succ_log_eq_projectiveGenus`, `PaperLib.FormalGroup.log_eq_mk_projectiveGenus`: Mischenko's theorem identifying $\mathrm{coeff}_{n+1}(\log_F)$ with $\frac{1}{n+1} \Phi_{Q_F}(\mathbb{CP}^n)$.
- `PaperLib.PowerSeries.artanhSeries`, `PaperLib.PowerSeries.projectiveGenus_one_add_X`, `PaperLib.PowerSeries.projectiveGenus_bernoulli'PowerSeries`, `PaperLib.PowerSeries.projectiveGenus_hirzebruchLSeries`: formal inverse hyperbolic tangent series $\mathrm{artanh}(X)$ and classical projective-space genus evaluations for ordinary cohomology, Euler characteristic, Todd genus, and Hirzebruch $L$-genus.

**Literature-linked results**

- *theorem, exact match* — Miščenko's logarithm theorem (published in Appendix 1 of Novikov 1967): the formal logarithm of a formal group law over a ℚ-algebra satisfies log_F(X) = ∑_{n ≥ 0} (Φ_Q(ℂP^n) / (n + 1)) X^{n+1}. (3 declarations; Novikov 1967; Quillen 1969; Adams 1974)
- *theorem, exact match* — Multiplicative-sequence evaluation on ℂP^n and classical projective evaluations of the Euler, Todd, and Hirzebruch L-signature genera. (4 declarations; Hirzebruch 1966; Hirzebruch 1992)

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Hirzebruch 1992](https://doi.org/10.1007/978-3-663-14045-0), *Manifolds and Modular Forms*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Novikov 1967](https://doi.org/10.1070/im1967v001n04abeh000591), *The methods of algebraic topology from the viewpoint of cobordism theory*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; Hazewinkel 1978, *Formal Groups and Applications*


### Lens Space Cohomology, Bockstein Derivations, Cyclic Fourier Blocks, and Steenrod Sign Factors

`PaperLib.AlgebraicTopology.CharacteristicClass.LensBockstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/LensBockstein.lean) · 89 public theorems · 27 definitions · 1,013 lines

This module develops unit pullback scaling factors for weighted lens spaces (`AlgebraicTopology.stdLensWeights`, `AlgebraicTopology.lensPullbackScaleUnit`, `AlgebraicTopology.lensPullbackScale`), graded Bockstein operators, differentials, and cellular lens space bases (`AlgebraicTopology.BocksteinOperator`, `AlgebraicTopology.IsBocksteinDifferential`, `AlgebraicTopology.IsLensCellularBasis`), bridges `TauCeti`'s singular cohomology connecting morphism (`TopCat.singularCohomologyBockstein`) to reduced Bockstein differentials (`TopCat.singularCohomologyReducedBockstein`, `TopCat.isBocksteinDifferential_singularCohomologyReducedBockstein`), constructs the canonical graded commutative lens space cohomology algebra `AlgebraicTopology.LensCohomology` with its Koszul-signed graded Leibniz derivation, and formalizes cyclic coordinate shifts, barycentric diagonal projections, real Discrete Fourier Transform rotation blocks, and Steenrod's invertible prime sign-factorial coefficient (`AlgebraicTopology.steenrodNu`), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicTopology.stdLensWeights`, `AlgebraicTopology.lensPullbackScaleUnit`, `AlgebraicTopology.lensPullbackScale`: unit weights and pullback scaling factors.
- `AlgebraicTopology.BocksteinOperator`, `AlgebraicTopology.IsBocksteinDifferential`, `AlgebraicTopology.IsLensCellularBasis`: Bockstein operators, cochain differentials, and cellular lens space bases.
- `TopCat.singularCohomologyReducedBockstein`, `TopCat.singularCohomologyReducedBocksteinOperator`: reduced singular Bockstein operator `g_* ∘ δ_n` on `X.singularCohomology R k Q` for any short exact coefficient sequence `0 ⟶ M ⟶ M ⟶ Q ⟶ 0`.
- `AlgebraicTopology.LensCohomology`, `AlgebraicTopology.LensCohomology.ofRing`, `AlgebraicTopology.LensCohomology.toRing`, `AlgebraicTopology.LensCohomology.omega`: canonical graded commutative lens space cohomology `R`-algebra (`DirectSum.GCommRing` and `DirectSum.GAlgebra`) and its cellular generators.
- `AlgebraicTopology.cyclicShiftLinear`, `AlgebraicTopology.diagEmbed`, `AlgebraicTopology.diagSubmodule`, `AlgebraicTopology.coordSumLinear`, `AlgebraicTopology.zeroSumSubmodule`, `AlgebraicTopology.barycenterLinear`, `AlgebraicTopology.diagProjLinear`: cyclic coordinate shift, diagonal/zero-sum submodules, and barycentric diagonal projection.
- `AlgebraicTopology.dftConst`, `AlgebraicTopology.dftCos`, `AlgebraicTopology.dftSin`: real Discrete Fourier Transform entries.
- `AlgebraicTopology.steenrodNu`, `AlgebraicTopology.steenrodNuLinearEquiv`, `AlgebraicTopology.negSteenrodNuLinearEquiv`: Steenrod's prime sign-factorial factor and `(ZMod p)`-linear automorphisms.

**Main results**

- `AlgebraicTopology.lensPullbackScaleUnit_mul_prod`, `AlgebraicTopology.lensPullbackScale_mul_prod`: inverse identities for pullback scaling factors and unit weights.
- `TopCat.singularCohomologyReducedBockstein_comp`, `TopCat.isBocksteinDifferential_singularCohomologyReducedBockstein`: exactness gives `β_{n+1} ∘ β_n = 0` for reduced singular Bockstein operators.
- `AlgebraicTopology.LensCohomology.instGCommRing`, `AlgebraicTopology.LensCohomology.instGAlgebra`, `AlgebraicTopology.LensCohomology.instIsBocksteinDifferential`, `AlgebraicTopology.LensCohomology.bockstein_gMul`, `AlgebraicTopology.LensCohomology.instIsLensCellularBasis`: graded commutative `R`-algebra structure, Koszul-signed graded Leibniz derivation rule, and cellular basis structure on `LensCohomology R`, together with positive and negative witnesses.
- `AlgebraicTopology.coordSumLinear_cyclicShiftLinear`, `AlgebraicTopology.barycenterLinear_diagEmbed`, `AlgebraicTopology.diagProjLinear_idempotent`, `AlgebraicTopology.sub_diagProjLinear_mem_zeroSumSubmodule`: cyclic invariance and idempotent barycentric decomposition.
- `AlgebraicTopology.dftConst_sq_sum`, `AlgebraicTopology.dftCos_sq_add_dftSin_sq`, `AlgebraicTopology.dftCos_succ`, `AlgebraicTopology.dftSin_succ`: real DFT `ℓ²`-norms and `2 × 2` orthogonal rotation laws.
- `AlgebraicTopology.steenrodNu_ne_zero`: nonvanishing of Steenrod's sign-factorial factor in `ZMod p` for prime `p`.

**Literature-linked results**

- *theorem, close match* — Lens-space Bockstein action `β(ω₁) = ω₂`, cup-product power structure, and `β ∘ β = 0` for reduced singular Bockstein. (3 declarations; Steenrod & Epstein 1962; Hatcher 2002)

**Sources**: [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; Hatcher 2002, *Algebraic topology*; [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*


### The Milnor Basis of $\mathcal{A}(2)$ and $\mathcal{B}(2)$

`PaperLib.AlgebraicTopology.CharacteristicClass.MilnorBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/MilnorBasis.lean) · 115 public theorems · 49 definitions · 1,056 lines

This module formalizes the Milnor basis of `𝒜(2) = ⟨Sq¹, Sq², Sq⁴⟩` and `ℬ(2) = 𝒜(2)//E(Q₂)`, homogeneous basis lists and Adams transition counts (`28, 66, 1, 24`), right `Q₂`-multiplication, the split short exact sequence `0 ⟶ ℬ(2) ⟶ 𝒜(2) ⟶ ℬ(2) ⟶ 0`, left Milnor trinomial operators `milnorSqA2` and `milnorSqB2`, their Adem relations via `ademCoeff`, and `Sqᵃ`-equivariance.

**Main declarations**

- `AlgebraicTopology.MilnorBasisA2`, `AlgebraicTopology.MilnorBasisB2`, `AlgebraicTopology.bBasB2`, `AlgebraicTopology.bBas`, `AlgebraicTopology.qBas`, `AlgebraicTopology.aBas`: finite Milnor basis index types (`deg ≤ 23` and `deg ≤ 16`), homogeneous basis lists, and the four Adams transition counts (`28, 66, 1, 24`).
- `AlgebraicTopology.SteenrodA2`, `AlgebraicTopology.SteenrodB2`, `AlgebraicTopology.mulQ2`, `AlgebraicTopology.imQ2`, `AlgebraicTopology.projB2`, `AlgebraicTopology.embedB2`, `AlgebraicTopology.coeffQ2`, `AlgebraicTopology.iotaQ2`, `AlgebraicTopology.iotaQ2Equiv`, `AlgebraicTopology.quotImQ2EquivB2`, `AlgebraicTopology.splitA2Equiv`: `𝔽₂`-vector spaces, right `Q₂`-multiplication, short exact sequence, and linear splitting equivalences.
- `AlgebraicTopology.milnorSqA2`, `AlgebraicTopology.milnorSqB2`, `AlgebraicTopology.milnorSqA2_comp_eq_sum_ademCoeff`, `AlgebraicTopology.milnorSqB2_comp_eq_sum_ademCoeff`, `AlgebraicTopology.projB2_comp_milnorSqA2`, `AlgebraicTopology.milnorSqA2_comp_iotaQ2`, `AlgebraicTopology.milnorSqA2_comp_mulQ2`: left Milnor `Sqᵃ` operators, Adem relations, and `Q₂`-splitting equivariance.

**Literature-linked results**

- *theorem, exact match* — Exterior relation `Q₂² = 0` and Adem relations for left `Sqᵃ` multiplication in the Milnor basis of `A(2)` and `B(2)`. (3 declarations; Milnor 1958; Adem 1952)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Monks 1994](https://doi.org/10.1090/s0002-9939-1994-1207540-3), *Polynomial Modules Over the Steenrod Algebra and Conjugation in the Milnor Basis*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Milnor Hopf Algebra Structure, Ordered-Partition Antipode, and Finite Truncation Quotients

`PaperLib.AlgebraicTopology.CharacteristicClass.MilnorHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/MilnorHopf.lean) · 62 public theorems · 20 definitions · 1,111 lines

Dualizing the mod-$2$ Steenrod algebra endows $\mathcal{A}_* = \mathbb{F}_2[\xi_1, \xi_2, \dots]$ with Milnor's commutative, non-cocommutative $\mathbb{F}_2$-Hopf algebra structure, an explicit ordered-partition (`Composition`) formula for the antipode $\chi(\xi_i) = \overline{\xi}_i$, and Frobenius $2^j$-power coproduct and antipode formulas showing that the truncation ideals $I(n)$ are Hopf ideals whose quotients $\mathcal{A}_*(n) = \mathcal{A}_* / I(n)$ admit canonical finite monomial bases, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.SteenrodHomology.comulAlgHom`, `counitAlgHom`, `antipodeAlgHom`, `instBialgebra`, `instHopfAlgebra`: Milnor $\mathbb{F}_2$-Hopf algebra structure on `SteenrodHomology`.
- `PaperLib.AlgebraicTopology.SteenrodHomology.compositionMonomial`: Frobenius-shifted composition monomial $M_j(\pi) \in \mathcal{A}_*$.
- `PaperLib.AlgebraicTopology.SteenrodHomology.truncIdeal`, `instIsHopfIdealTruncIdeal`, `Truncated`, `mkTrunc`, `mkTruncBialgHom`, `xiTrunc`: $n$-th Milnor truncation Hopf ideal $I(n)$ and quotient Hopf algebra $\mathcal{A}_*(n) = \mathcal{A}_* / I(n)$.
- `PaperLib.AlgebraicTopology.SteenrodHomology.TruncatedExp`, `truncMonomial`, `truncCoordEquiv`, `truncBasis`: finite truncated exponent box $E(n)$ and canonical monomial $\mathbb{F}_2$-basis of $\mathcal{A}_*(n)$.

**Main results**

- `PaperLib.AlgebraicTopology.SteenrodHomology.sum_xi_pow_mul_xiBar_eq_zero`, `sum_xi_pow_mul_antipode_xi_eq_zero`, `antipode_antipode`: right convolution identity and antipode involutivity $\chi^2 = \mathrm{id}$.
- `PaperLib.AlgebraicTopology.SteenrodHomology.xiBar_eq_sum_composition`, `antipode_xi_eq_sum_composition`, `comul_xi_pow_two_pow`, `comul_xi_pow_two_pow_of_pos`, `antipode_xi_pow_two_pow`: Milnor's ordered-partition antipode formula and Frobenius $2^j$-power coproduct and antipode identities.
- `PaperLib.AlgebraicTopology.SteenrodHomology.monomial_one_mem_truncIdeal_iff`, `truncMonomial_injective`, `truncMonomial_ne_zero`, `xiTrunc_pow_two_pow_ne_zero`: monomial-ideal membership characterization for $I(n)$ and linear independence/nonvanishing of the truncated monomial basis.
- `PaperLib.AlgebraicTopology.SteenrodHomology.comul_xiTrunc_one_two_ne_comm`, `comul_xi_two_ne_comm`: non-cocommutativity of $\mathcal{A}_*(1)$ and $\mathcal{A}_*$.

**Literature-linked results**

- *theorem, exact match* — Antipode defining recurrence, involutivity `χ² = id`, explicit composition-sum formula for `χ(ξ_n)`, and Frobenius coproduct identity. (4 declarations; Milnor 1958; Monks 1994)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Monks 1994](https://doi.org/10.1090/s0002-9939-1994-1207540-3), *Polynomial Modules Over the Steenrod Algebra and Conjugation in the Milnor Basis*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Orthogonal Cocycles, Clutched Sphere Bundles, Čech Orientability, and Frame Homotopy Vanishing

`PaperLib.AlgebraicTopology.CharacteristicClass.OrthogonalCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/OrthogonalCocycle.lean) · 105 public theorems · 36 definitions · 1,169 lines

Real orthogonal vector bundles of rank $l$ and their associated standard linear $S^{l-1}$-bundles are governed by continuous $O(l)$-valued transition cocycles, whose orientability is classified by the topological Čech first Stiefel–Whitney class in $\check{H}^1(U; \mathbb{Z}/2\mathbb{Z})$, while exactness of the orthogonal frame fibration tower forces $\pi_2(SO(l)) = 0$ for all $l \ge 1$.

**Main declarations**

- `AlgebraicTopology.orthogonalEuclideanIsometry`, `AlgebraicTopology.orthogonalSphereHomeomorph`, `AlgebraicTopology.euclidSphereTangentProj`, `AlgebraicTopology.orthogonalDetBit`, `AlgebraicTopology.orthogonalCoordRefl`, `AlgebraicTopology.orthogonalBlockDiag`, `AlgebraicTopology.so2Rotation`
- `AlgebraicTopology.IsTopOrthogonalCocycle`, `AlgebraicTopology.AreTopOrthogonalGaugeEquiv`, `AlgebraicTopology.IsTopOrthogonalOrientable`, `AlgebraicTopology.IsTopOrthogonalCocycle.sphereBundleCore`, `AlgebraicTopology.IsTopOrthogonalCocycle.sphereBundleHomeomorphOfGaugeEquiv`
- `AlgebraicTopology.TopCechH1`, `AlgebraicTopology.firstCechSW`, `AlgebraicTopology.isTopOrthogonalOrientable_iff_firstCechSW_eq_zero`, `AlgebraicTopology.firstCechSW_whitneySum`, `AlgebraicTopology.orthogonalCircleMobiusCocycle`, `AlgebraicTopology.not_isTopOrthogonalOrientable_circleMobiusCocycle`
- `AlgebraicTopology.IsLongExactGroupSeq`, `AlgebraicTopology.IsExactSOFrameSeq`, `AlgebraicTopology.uniquePointedMapSpecialOrthogonalGroupFinOne`, `AlgebraicTopology.IsExactSOFrameSeq.pi1SO2AddEquiv`, `AlgebraicTopology.IsExactSOFrameSeq.subsingleton_pi2_so`

**Literature-linked results**

- *theorem, close match* — Additivity of `w₁` under Whitney sum, orientability equivalence `w₁ = 0`, and vanishing of `π₂(SO(l))` from the orthogonal frame fibration sequence. (4 declarations; Milnor & Stasheff 1974; Bott & Tu 1982; Whitehead 1978)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Nilpotent Formal Group Evaluation and Projective Cohomology Truncations

`PaperLib.AlgebraicTopology.CharacteristicClass.ProjectiveTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/ProjectiveTruncation.lean) · 95 public theorems · 19 definitions · 1,141 lines

Over any commutative ring $R$, a one-dimensional formal group law $F \in R\llbracket X, Y \rrbracket$ evaluates algebraically via finite sums on nilpotent elements of any commutative $R$-algebra $A$. In $H_R^*(\mathbb{CP}^N) = R[X] / (X^{N+1})$, the orientation class $\xi_N = \pi_N^*(X)$ satisfies $\xi_N^{N+1} = 0$, making formal group laws, coordinate reorientations, and line-bundle orientation classes computable by bounded polynomial truncations.

**Main declarations**

- `PaperLib.FormalGroup.evalNilpotent1`, `PaperLib.FormalGroup.evalNilpotent2`, `PaperLib.FormalGroup.NilpotentPoint`, `PaperLib.FormalGroup.NilpotentPoint.instAddGroup`, `PaperLib.FormalGroup.NilpotentPoint.instAddCommGroup`, `PaperLib.FormalGroup.NilpotentPoint.map`, `PaperLib.FormalGroupHom.toNilpotentPointHom`, `PaperLib.FormalGroupIso.toNilpotentPointEquiv`, `PaperLib.FormalGroup.additiveNilpotentPointEquiv`, `PaperLib.FormalGroup.unipotentSubgroup`, `PaperLib.FormalGroup.multiplicativeNilpotentPointEquiv`.
- `PaperLib.AlgebraicTopology.projectiveOrientationClass`, `PaperLib.AlgebraicTopology.projectiveOrientationPoint`, `PaperLib.AlgebraicTopology.lineBundleOrientationClass`, `PaperLib.AlgebraicTopology.reorientedProjectiveClass`, `PaperLib.AlgebraicTopology.hopfTransitionAlgHom`, `PaperLib.AlgebraicTopology.reorientProjectiveAlgEquiv`, `PaperLib.AlgebraicTopology.one_sub_mul_lineBundleOrientationClass_natCast`, `PaperLib.AlgebraicTopology.one_sub_mul_lineBundleOrientationClass_neg_one`, `PaperLib.AlgebraicTopology.lineBundleOrientationClass_one`, `PaperLib.AlgebraicTopology.lineBundleOrientationClass_two_two_int`, `PaperLib.AlgebraicTopology.lineBundleOrientationClass_two_two_int_ne`.

**Literature-linked results**

- *theorem, close match* — Functoriality of nilpotent formal-group evaluation and compatibility of projective line-bundle orientation classes under coordinate reorientation. (3 declarations; Adams 1974; Quillen 1971; Hazewinkel 1978)

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; [Quillen 1971](https://doi.org/10.1016/0001-8708(71)90041-7), *Elementary proofs of some results of cobordism theory using Steenrod operations*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*


### Relative Mod-2 Steenrod Squares, Adem Relations, and Module Cartan Formula

`PaperLib.AlgebraicTopology.CharacteristicClass.RelativeSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/RelativeSteenrod.lean) · 17 public theorems · 26 definitions · 813 lines

Constructs relative mod-$2$ Steenrod squares $\mathrm{Sq}^k_n \colon H^n(X, A; \mathbb{Z}/2\mathbb{Z}) \to H^{n+k}(X, A; \mathbb{Z}/2\mathbb{Z})$ for arbitrary topological pairs $(X, A)$ in `TopCat.{0}` via the mapping-cone cohomology identification $H^n(X, A; \mathbb{Z}/2\mathbb{Z}) \simeq \widetilde{H}^n(\mathrm{C}_A; \mathbb{Z}/2\mathbb{Z})$ and its canonical split embedding into $H^n(\mathrm{C}_A; \mathbb{Z}/2\mathbb{Z})$, establishes identity, unstability, naturality, restriction compatibility, graded Adem relations, and the module Cartan formula for $H^*(X) \otimes H^*(X, A) \to H^*(X, A)$ under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.relModTwoCohomology`: degree-$n$ relative mod-$2$ singular cohomology $H^n(P; \mathbb{Z}/2\mathbb{Z})$ of a topological pair `P : TopPair.{0}`.
- `PaperLib.AlgebraicTopology.cylProjPair`: canonical morphism of pairs $(\mathrm{M}_{i_A}, \mathrm{range}(\mathrm{incl}_{i_A})) \to (X, A)$ induced by the mapping cylinder projection.
- `PaperLib.AlgebraicTopology.relConeApexIso`, `PaperLib.AlgebraicTopology.relConeIso`: canonical $\mathbb{Z}/2\mathbb{Z}$-linear identifications $H^n(X, A; \mathbb{Z}/2\mathbb{Z}) \simeq H^n(\mathrm{C}_A, \{v_A\}; \mathbb{Z}/2\mathbb{Z}) \simeq \widetilde{H}^n(\mathrm{C}_A; \mathbb{Z}/2\mathbb{Z})$.
- `PaperLib.AlgebraicTopology.relConeEmb`, `PaperLib.AlgebraicTopology.relConeProj`: split embedding $H^n(X, A; \mathbb{Z}/2\mathbb{Z}) \hookrightarrow H^n(\mathrm{C}_A; \mathbb{Z}/2\mathbb{Z})$ and its left-inverse projection.
- `PaperLib.AlgebraicTopology.relSq`: relative mod-$2$ Steenrod square $\mathrm{Sq}^k_n \colon H^n(X, A; \mathbb{Z}/2\mathbb{Z}) \to_{\mathbb{Z}/2\mathbb{Z}} H^{n+k}(X, A; \mathbb{Z}/2\mathbb{Z})$.

**Main results**

- `PaperLib.AlgebraicTopology.relConeIso_naturality`, `PaperLib.AlgebraicTopology.relConeEmb_naturality`: naturality of the mapping-cone identification and embedding.
- `PaperLib.AlgebraicTopology.relConeProj_relConeEmb`, `PaperLib.AlgebraicTopology.relConeEmb_relConeProj_succ`, `PaperLib.AlgebraicTopology.relConeEmb_injective`: splitting and injectivity of `relConeEmb`.
- `PaperLib.AlgebraicTopology.relSq_zero`, `PaperLib.AlgebraicTopology.relSq_of_gt`, `PaperLib.AlgebraicTopology.relSq_naturality`, `PaperLib.AlgebraicTopology.relSq_singularCohomologyπ`: identity, unstability, naturality, and compatibility with restriction to $H^*(X; \mathbb{Z}/2\mathbb{Z})$.
- `PaperLib.AlgebraicTopology.relSq_adem`: graded mod-$2$ Adem relations for `relSq`.
- `PaperLib.AlgebraicTopology.relSq_module_cartan`: module Cartan formula for the cup-product action of $H^*(X; \mathbb{Z}/2\mathbb{Z})$ on $H^*(X, A; \mathbb{Z}/2\mathbb{Z})$.

**Literature-linked results**

- *theorem, exact match* — Normalization `Sq⁰ = id`, instability `Sqᵏ(x) = 0` for `k > deg(x)`, naturality, and compatibility with absolute Steenrod squares. (4 declarations; Steenrod 1947; Adem 1952; Steenrod & Epstein 1962)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; Hatcher 2002, *Algebraic topology*


### Open-Pair Relative Cup Compatibilities and Cartan Formulas for Steenrod Squares

`PaperLib.AlgebraicTopology.CharacteristicClass.RelativeSteenrodCup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/RelativeSteenrodCup.lean) · 16 public theorems · 44 definitions · 1,483 lines

Develops small-singular-subcomplex Alexander--Whitney diagonal compatibilities for open pairs $(U, V)$, proves module and pullback compatibilities for `TauCeti.TopCat.singularRelativeCup` and `TauCeti.TopCat.singularRelativeCupPullback`, constructs `PaperLib.AlgebraicTopology.coneSubspace` and its mapping-cone excision isomorphism, and proves the open-pair pullback Cartan formula, open-pair cup Cartan formula, and top-degree square formula $\mathrm{Sq}^p_p(a) = a \smile_{\mathrm{rel}} a$ under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.coneSubspace`: open-cone subspace $\{v_U\} \cup \mathrm{mkCyl}(I \times U) \subseteq \mathrm{C}_U$.

**Main results**

- `PaperLib.AlgebraicTopology.singularRelativeCup_singularCup_left`, `PaperLib.AlgebraicTopology.modTwo_singularRelativeCup_cup_left_right`, `PaperLib.AlgebraicTopology.modTwo_singularRelativeCupPullback_cup`, `PaperLib.AlgebraicTopology.singularCup_singularCohomologyπ_eq_singularRelativeCup_right`, `PaperLib.AlgebraicTopology.modTwo_singularCohomologyMap_singularRelativeCup_left`: cup compatibilities and restrictions; `isOpen_coneSubspace`, `contractibleSpace_coneSubspace`, `isIso_singularHomologyMap_mkBase_coneSubspace`, `isIso_singularCohomologyMap_mkBase_coneSubspace`, `isIso_singularCohomologyMap_apex_coneSubspace`: mapping-cone excision; `relSq_open_cupPullback_cartan`, `relSq_open_cup_cartan`, `relSq_open_self`: Cartan and top-degree square formulas.

**Literature-linked results**

- *theorem, exact match* — Module associativity of the relative cup product and relative Cartan formula for open pairs. (3 declarations; Steenrod 1947; Steenrod & Epstein 1962; Hatcher 2002)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; Hatcher 2002, *Algebraic topology*


### Coordinate Inclusions and Segre Embeddings of Complex Projective Spaces

`PaperLib.AlgebraicTopology.CharacteristicClass.SegreEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SegreEmbedding.lean) · 85 public theorems · 18 definitions · 1,004 lines

Finite-dimensional complex projective space `ComplexProjectiveSpace n` ($\mathbb{CP}^n$) is modeled as the circle quotient of the unit sphere $S^{2n+1} \subset \mathbb{C}^{n+1}$ (`TauCeti.ComplexProjectiveSpace`). Skeletal inclusions $\mathbb{CP}^m \hookrightarrow \mathbb{CP}^n$ ($m \le n$) arise by zero-padding homogeneous coordinates, while external tensor products of tautological complex line bundles over $\mathbb{CP}^m \times \mathbb{CP}^n$ are classified geometrically by the Segre outer-product embedding $\sigma_{m,n} : \mathbb{CP}^m \times \mathbb{CP}^n \to \mathbb{CP}^{mn + m + n}$.

**Main declarations**

- `PaperLib.ComplexProjectiveSpace.coordLinearIsometry`, `PaperLib.ComplexProjectiveSpace.coordSphereMap`, `PaperLib.ComplexProjectiveSpace.coordInclusion`, `PaperLib.ComplexProjectiveSpace.coordInclusionContinuousMap`: zero-padded $\mathbb{C}$-linear isometry $\mathbb{C}^{m+1} \to \mathbb{C}^{n+1}$ ($m \le n$), sphere map, and projective inclusion $\iota_{m,n}$.
- `PaperLib.ComplexProjectiveSpace.segreIndex`, `PaperLib.ComplexProjectiveSpace.segreEuclidean`, `PaperLib.ComplexProjectiveSpace.segreSphere`, `PaperLib.ComplexProjectiveSpace.segre`, `PaperLib.ComplexProjectiveSpace.segreContinuousMap`: lexicographic index equivalence, Euclidean outer product $\Sigma_{m,n}$, sphere restriction, and projective Segre map $\sigma_{m,n}$.
- `PaperLib.ComplexProjectiveSpace.IsSegreDecomposable`, `PaperLib.ComplexProjectiveSpace.segreQuadricLocus`: homogeneous $2 \times 2$ Segre Plücker equations and their descended quadric locus in $\mathbb{CP}^{mn + m + n}$.
- `PaperLib.ComplexProjectiveSpace.segreSliceLeft`, `PaperLib.ComplexProjectiveSpace.segreSliceRight`, `PaperLib.ComplexProjectiveSpace.castHomeomorph`: basepoint Segre slice maps and dimension-transport homeomorphism.
- `PaperLib.ComplexProjectiveSpace.isClosedEmbedding_coordInclusion`, `PaperLib.ComplexProjectiveSpace.mem_range_coordInclusion_iff`, `PaperLib.ComplexProjectiveSpace.isClosedEmbedding_segre`, `PaperLib.ComplexProjectiveSpace.range_segre_eq_segreQuadricLocus`, `PaperLib.ComplexProjectiveSpace.segreHomeomorphQuadricLocus`, `PaperLib.ComplexProjectiveSpace.segreDiagPoint`: closed embeddings, exact image descriptions, quadric homeomorphism, and normalized diagonal non-surjectivity witness.

**Literature-linked results**

- *theorem, exact match* — Injectivity and closed-embedding properties of projective coordinate inclusions and Segre maps, identification of the image of σ_{m,n} with the Segre quadric locus, and non-surjectivity for m, n ≥ 1. (5 declarations; Hartshorne 1977; Griffiths & Harris 1994)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; Hatcher 2002, *Algebraic topology*


### Circle-Bundle Gysin Low-Degree Cohomology, Mod-2 Cup-Square Persistence, and Cutoff Transfer

`PaperLib.AlgebraicTopology.CharacteristicClass.SimilitudeGysin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SimilitudeGysin.lean) · 66 public theorems · 18 definitions · 907 lines

This module develops, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), algebraic topology infrastructure for classifying-space circle-bundle Gysin computations, mod-$2$ cup-square persistence under pullbacks, equivariant complement / Lefschetz connectivity cutoff propagation, and concrete polynomial models of $H^*(B\mathrm{SO}(4); \mathbb{Z})$ and $H^*(B\mathrm{SO}(4); \mathbb{Z}/2\mathbb{Z})$:

1. **Abstract Circle-Bundle Gysin Low-Degree Cohomology**: for exact sequences of additive abelian groups modeling the Gysin sequence $\cdots \to H^i(B; \mathbb{Z}) \xrightarrow{\pi^*} H^i(E; \mathbb{Z}) \xrightarrow{\pi_*} H^{i-1}(B; \mathbb{Z}) \xrightarrow{\delta} H^{i+1}(B; \mathbb{Z}) \to \cdots$ of an $S^1$- or $\mathbb{C}^*$-bundle $\pi \colon E \to B$ (such as $B\mathrm{SO}(2k) \to B\mathrm{GO}(2k)^\circ$), vanishing of $H^1(E)$ and $H^2(E)$ together with $H^0(B) \simeq_+ \mathbb{Z}$ and torsion $H^3(E)$ yields $H^1(B) = 0$ (`AlgebraicTopology.subsingleton_of_exact_subsingleton`), $H^0(B) \simeq_+ H^2(B) \simeq_+ \mathbb{Z}$ (`AlgebraicTopology.gysinDegreeTwoAddEquiv`, `AlgebraicTopology.gysinDegreeTwoIntEquiv`), vanishing of $\pi_{*,3} \colon H^3(E) \to H^2(B)$ (`AlgebraicTopology.addMonoidHom_eq_zero_of_isTorsion`), and $H^3(B) \simeq_+ H^3(E)$ (`AlgebraicTopology.gysinDegreeThreeAddEquiv`, `AlgebraicTopology.gysinDegreeThreeZModEquiv`).
2. **Mod-$2$ Cup-Square Persistence**: if a cohomology class pulls back under a ring homomorphism $\pi^*$ to a class with nonzero mod-$2$ cup square, then its own mod-$2$ cup square is nonzero (`AlgebraicTopology.modTwo_sq_ne_zero_of_pullback`), and any further pullback $f^*$ whose mod-$2$ counterpart is injective on the degree-$6$ slice preserves nonvanishing of the mod-$2$ cup square (`AlgebraicTopology.modTwo_sq_ne_zero_of_injOn`, `AlgebraicTopology.modTwo_cupSquare_transfer`).
3. **Connectivity Cutoff Propagation and Similitude Cutoffs**: for $\mathbb{N}$-graded families of additive homomorphisms satisfying isomorphism below degree $N$ and injectivity at degree $N$ (`AlgebraicTopology.IsIsoBelowInjAt`), we establish downward monotonicity (`AlgebraicTopology.IsIsoBelowInjAt.mono`), composition with cutoff $\min(N_1, N_2)$ (`AlgebraicTopology.IsIsoBelowInjAt.comp`, `AlgebraicTopology.IsIsoBelowInjAt.comp_three`), and sharp arithmetic characterizations of the complement/Lefschetz cutoff $N(r, n, c) = \min\bigl(2(n - r + 2) - 1,\, rn - \tfrac{1}{2}r(r - 1) - 1 - c\bigr)$ (`AlgebraicTopology.similitudeConnectivityCutoff`), including the exact $r = 4$ equivalences $3 < N(4, n, c) \iff 5 \le n \land c \le 4n - 11$ and $6 \le N(4, n, c) \iff 6 \le n \land c \le 4n - 13$.
4. **Concrete `[Nontrivial]` Models of $H^*(B\mathrm{SO}(4))$ and Sharpness**: we construct $\mathbb{Z}[\nu, e, p]/(2\nu)$ (`AlgebraicTopology.bso4IntIdeal`, `AlgebraicTopology.bso4Nu`, `AlgebraicTopology.bso4Euler`, `AlgebraicTopology.bso4Pontryagin`) and its mod-$2$ reduction to $(\mathbb{Z}/2\mathbb{Z})[w_2, w_3, w_4]$ (`AlgebraicTopology.bso4ModTwoReduction`) sending $\nu \mapsto w_3$, $e \mapsto w_4$, $p \mapsto w_2^2$, proving $2\nu = 0$, $\nu \ne 0$, and $\bar\nu^2 = w_3^2 \ne 0$, alongside negative counterexamples for $2$-divisible classes and degree-cutoff sharpness.

**Main definitions**

- `AlgebraicTopology.gysinDegreeTwoAddEquiv`, `AlgebraicTopology.gysinDegreeTwoIntEquiv`, `AlgebraicTopology.gysinDegreeThreeAddEquiv`, `AlgebraicTopology.gysinDegreeThreeZModEquiv`: explicit degree-$2$ and degree-$3$ additive equivalences extracted from exact sequences modeling circle-bundle Gysin sequences.
- `AlgebraicTopology.IsIsoBelowInjAt`, `AlgebraicTopology.IsIsoBelowInjAt.addEquiv`: graded cutoff isomorphism/injectivity predicate and extracted degreewise equivalences.
- `AlgebraicTopology.similitudeComplementCutoff`, `AlgebraicTopology.similitudeLocusDim`, `AlgebraicTopology.similitudeConnectivityCutoff`: equivariant-complement and Lefschetz connectivity cutoff arithmetic functions.
- `AlgebraicTopology.bso4IntIdeal`, `AlgebraicTopology.bso4Nu`, `AlgebraicTopology.bso4Euler`, `AlgebraicTopology.bso4Pontryagin`, `AlgebraicTopology.bso4W2`, `AlgebraicTopology.bso4W3`, `AlgebraicTopology.bso4W4`, `AlgebraicTopology.bso4ModTwoLift`, `AlgebraicTopology.bso4ModTwoReduction`: polynomial ring models for $H^*(B\mathrm{SO}(4); \mathbb{Z})$ and $H^*(B\mathrm{SO}(4); \mathbb{Z}/2\mathbb{Z})$ and the canonical mod-$2$ reduction homomorphism.

**Main results**

- `AlgebraicTopology.subsingleton_of_exact_subsingleton`, `AlgebraicTopology.gysinDegreeTwo_bijective`, `AlgebraicTopology.addMonoidHom_eq_zero_of_isTorsion`, `AlgebraicTopology.gysinDegreeThree_bijective`, `AlgebraicTopology.circleGysin_lowDegree`, `AlgebraicTopology.eq_symm_one_of_addEquiv_zmodTwo`: low-degree circle-bundle Gysin bijectivity, torsion-vanishing, and generator recovery theorems.
- `AlgebraicTopology.modTwo_pullback_ne_zero_of_comm`, `AlgebraicTopology.modTwo_pushforward_ne_zero_of_injOn`, `AlgebraicTopology.modTwo_sq_ne_zero_of_pullback`, `AlgebraicTopology.modTwo_sq_ne_zero_of_injOn`, `AlgebraicTopology.modTwo_cupSquare_transfer`: mod-$2$ cup-square persistence under pullbacks and degree-sliced injective transfers.
- `AlgebraicTopology.IsIsoBelowInjAt.mono`, `AlgebraicTopology.IsIsoBelowInjAt.comp`, `AlgebraicTopology.IsIsoBelowInjAt.comp_three`, `AlgebraicTopology.three_lt_similitudeConnectivityCutoff_four_iff`, `AlgebraicTopology.six_le_similitudeConnectivityCutoff_four_iff`, `AlgebraicTopology.similitudeComplementCutoff_lt_two_mul_sub_one`: cutoff propagation and exact $r = 4$ connectivity thresholds.
- `AlgebraicTopology.two_mul_bso4Nu`, `AlgebraicTopology.bso4Nu_ne_zero`, `AlgebraicTopology.bso4Nu_sq_ne_zero`, `AlgebraicTopology.bso4ModTwoReduction_bso4Nu_sq_ne_zero`, `AlgebraicTopology.nontrivial_bso4IntRing`, `AlgebraicTopology.bso4ModTwoReduction_two_mul_euler_sq_eq_zero`, `AlgebraicTopology.cutoffSharpness_exists_not_injective_six`: nontriviality, nonvanishing of $\bar\nu^2 = w_3^2$, and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Low-degree Gysin sequence bijections for oriented circle bundles and mod-2 cup-square persistence transfer. (4 declarations; Milnor & Stasheff 1974; Bott & Tu 1982; Hatcher 2002)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*


### The Splitting Principle and Mod-$2$ Chern Reduction

`PaperLib.AlgebraicTopology.CharacteristicClass.SplittingPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SplittingPrinciple.lean) · 66 public theorems · 26 definitions · 976 lines

This module develops scalar and diagonal transition cocycles and finite direct sums of topological vector bundle cores, the Grothendieck–Borel–Hirzebruch algebraic splitting principle, and mod-$2$ Chern reduction together with characteristic-$2$ Frobenius polynomial squaring identities.

**Main declarations**

- `IsScalarTransitionCocycle`, `IsLinearTransitionCocycle`, `diagTransition`, `IsDiagonalTransition`, `VectorBundleCore.pi`: scalar and linear Čech transition cocycles, coordinatewise diagonal transitions, and finite direct sums of `VectorBundleCore`s.
- `borelHirzebruchEval`, `formalChernPoly`, `reciprocalChernPoly`, `IsChernSplittingExtension`, `ChernSplitAlgebra`, `chernSplitRoots`, `borelHirzebruchEval_eq_of_aeval_chernSplitRoots_eq`: Borel–Hirzebruch symmetric evaluation, iterated `AdjoinRoot` projective-bundle splitting algebra, and universal splitting-principle identity reduction.
- `modTwoChernRoots`, `modTwo_chernClass`, `coeff_sq_two_mul_of_charTwo`, `coeff_sq_two_mul_add_one_of_charTwo`, `chernClass_sumElim_self_even`, `chernClass_sumElim_self_odd`: mod-$2$ Chern reduction and Frobenius squaring identities.

**Literature-linked results**

- *theorem, exact match* — Algebraic splitting principle, mod-2 Chern reduction, and characteristic-2 doubling identity `c(E ⊕ E) ≡ c(E)² (mod 2)`. (6 declarations; Grothendieck 1958; Borel & Hirzebruch 1958; Milnor & Stasheff 1974)

**Sources**: [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Borel & Hirzebruch 1958](https://doi.org/10.2307/2372795), *Characteristic Classes and Homogeneous Spaces, I*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Diagonal Splitting Pullbacks, $\mathrm{SU}(2)$ Identities, and Parity Reflections

`PaperLib.AlgebraicTopology.CharacteristicClass.SplittingPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SplittingPullback.lean) · 48 public theorems · 4 definitions · 515 lines

This module develops the formal characteristic-class calculus for diagonal splitting pullbacks $U(1) \xrightarrow{\Delta} U(1)^n$, universal oriented rational characteristic polynomial evaluation on monomials, $\mathrm{SU}(2)$ Chern–Pontryagin identities, rational two-torsion cancellation and Pontryagin degree weights, and Morita parity-reflection linear independence. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.diagRoots`: constant diagonal splitting root family modeling $U(1) \xrightarrow{\Delta} U(1)^n$.
- `PaperLib.AlgebraicTopology.orientedDiagPullback`: universal oriented rational characteristic polynomial evaluation $\mathbb{Q}[e, p_1, \dots, p_{n-1}] \to_{\mathbb{Q}} \mathbb{Q}[X]$.
- `PaperLib.AlgebraicTopology.su2SplitRoots`: formal Chern splitting roots `![c, -c]` of an $\mathrm{SU}(2)$-bundle.
- `PaperLib.AlgebraicTopology.pontryaginMonomialDeg`: cohomological degree weight $4 \sum_i k_i$ of a Pontryagin monomial $\prod_i p_{k_i}$.

**Main results**

- `PaperLib.AlgebraicTopology.firstChernClass_diagRoots`, `PaperLib.AlgebraicTopology.totalChernPoly_diagRoots`, `PaperLib.AlgebraicTopology.chernClass_diagRoots`, `PaperLib.AlgebraicTopology.topChernClass_diagRoots`, `PaperLib.AlgebraicTopology.totalPontryaginPoly_diagRoots`, `PaperLib.AlgebraicTopology.pontryaginClass_diagRoots`: binomial Chern and Pontryagin evaluations on constant diagonal splitting roots.
- `PaperLib.AlgebraicTopology.orientedDiagPullback_X_none_eq_topChernClass`, `PaperLib.AlgebraicTopology.orientedDiagPullback_X_some_eq_pontryaginClass`, `PaperLib.AlgebraicTopology.orientedDiagPullback_monomial_eq`, `PaperLib.AlgebraicTopology.orientedDiagPullback_monomial`, `PaperLib.AlgebraicTopology.orientedDiagPullback_monomial_ne_zero`, `PaperLib.AlgebraicTopology.ne_zero_of_algHom_comp_ne_zero`, `PaperLib.AlgebraicTopology.ne_zero_of_ringHom_comp_ne_zero`: universal oriented pullback on $H^*(BSO(2n); \mathbb{Q})$, positivity and non-vanishing on monomials, and non-kernel propagation along homomorphism factorizations.
- $\mathrm{SU}(2)$ Chern–Pontryagin relations and nonzero polynomial powers: `HasTrivialFirstChern.pontryaginClass_one_eq_neg_two_mul_chernClass_two`, `PaperLib.AlgebraicTopology.topChernClass_su2SplitRoots`, `PaperLib.AlgebraicTopology.chernClass_su2SplitRoots_two`, `PaperLib.AlgebraicTopology.pontryaginClass_su2SplitRoots_one`, `PaperLib.AlgebraicTopology.pow_X_ne_zero`, and `PaperLib.AlgebraicTopology.pow_neg_two_smul_X_ne_zero`.
- `PaperLib.AlgebraicTopology.two_smul_eq_zero_iff`, `PaperLib.AlgebraicTopology.two_nsmul_eq_zero_iff`, `PaperLib.AlgebraicTopology.two_mul_two_mul_lt_pontryaginMonomialDeg_iff`, `PaperLib.AlgebraicTopology.algHom_pow_of_map_neg`, `PaperLib.AlgebraicTopology.algHom_pow_of_map_neg_of_odd`, `PaperLib.AlgebraicTopology.algHom_eq_self_of_mem_adjoin`, `PaperLib.AlgebraicTopology.disjoint_eigenspaces_of_ratAlgHom`, `PaperLib.AlgebraicTopology.isCompl_eigenspaces_of_involution`, `PaperLib.AlgebraicTopology.linearIndependent_pair_of_disjoint`, `PaperLib.AlgebraicTopology.linearIndependent_odd_pow_of_parity`: rational two-torsion cancellation, Pontryagin degree weights, Morita parity reflection, eigenspace splitting, and linear independence of odd Euler powers against invariant subalgebra elements.

**Literature-linked results**

- *theorem, close match* — Diagonal splitting-root formulas for total Chern/Pontryagin polynomials and `p₁ = -2 c₂` when `c₁ = 0`. (5 declarations; Milnor & Stasheff 1974; Borel & Hirzebruch 1958; Morita 1987)

**Sources**: [Borel & Hirzebruch 1958](https://doi.org/10.2307/2372795), *Characteristic Classes and Homogeneous Spaces, I*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Morita 1987](https://doi.org/10.1007/bf01389178), *Characteristic classes of surface bundles*


### Stable Inverse Stiefel–Whitney Sequences, Truncated Polynomial Models, and Mod-2 Reduction Parity

`PaperLib.AlgebraicTopology.CharacteristicClass.StableInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/StableInverse.lean) · 65 public theorems · 29 definitions · 1,468 lines

Develops Stiefel–Whitney stable inversion in characteristic-`2` graded rings, truncated polynomial mod-`2` cohomology sharpness models, specializations to topological mod-`2` singular cohomology rings, and the mod-`2` reduction parity theorem for integral singular cohomology and fundamental classes.

**Main declarations**

- `AlgebraicTopology.trivialSWSeq`, `AlgebraicTopology.invSWSeq`, `AlgebraicTopology.of_invSWSeq_eq_aeval_dualSWPoly`, `AlgebraicTopology.swWhitneySum_invSWSeq_eq_trivial`, `AlgebraicTopology.totalStiefelWhitney_mul_totalStiefelWhitney_invSWSeq_apply_of_le`, `AlgebraicTopology.totalStiefelWhitney_mul_totalStiefelWhitney_invSWSeq_eq_one_of_subsingleton`, `AlgebraicTopology.eq_invSWSeq_of_swWhitneySum_eq_zero`, `AlgebraicTopology.eq_invSWSeq_of_totalStiefelWhitney_mul_eq_one`, `AlgebraicTopology.complement_swSeq_eq`, `AlgebraicTopology.invSWSeq_eq_zero_of_rank_complement`, `AlgebraicTopology.invSWSeq_eq_zero_of_complement_splits_trivial`, `AlgebraicTopology.isOrientableSW_invSWSeq_iff`, `AlgebraicTopology.invSWSeq_swWhitneySum`.
- `AlgebraicTopology.lineSWSeq`, `AlgebraicTopology.singleDegTwoSWSeq`, `AlgebraicTopology.of_invSWSeq_singleDegTwoSWSeq_even`, `AlgebraicTopology.rp1Rp2SWSeq`, `AlgebraicTopology.totalStiefelWhitney_rp1Rp2SWSeq_sq`, `AlgebraicTopology.invSWSeq_rp1Rp2SWSeq`, `AlgebraicTopology.rp1Rp2CptSWSeq`, `AlgebraicTopology.of_invSWSeq_rp1Rp2CptSWSeq`, `AlgebraicTopology.monomial_notMem_span_X_pow`, `AlgebraicTopology.cpQuot_X_pow_ne_zero`, `AlgebraicTopology.cpGradedInvSW_ne_zero`, `AlgebraicTopology.rp1Rp2Quot_top_ne_zero`, `AlgebraicTopology.rp1Rp2GradedInvSW_three_ne_zero`, `AlgebraicTopology.rp1Rp2CptQuot_top_ne_zero`, `AlgebraicTopology.rp1Rp2CptGradedInvSW_ne_zero`.
- `TopCat.nontrivial_modTwoCohomology_zero_of_nonempty`, `TopCat.totalStiefelWhitney_ne_zero_of_isStiefelWhitneySeq`, `TopCat.nontrivial_modTwoCohomologyRing_sphere`, `TopCat.subsingleton_modTwoCohomology_of_compactSpace`, `TopCat.totalStiefelWhitney_mul_invSWSeq_eq_one_of_compactSpace`, `TopCat.invSWSeq_mul_totalStiefelWhitney_eq_one_of_compactSpace`.
- `TopCat.modTwoCohomologyReduction`, `TopCat.modTwoHomologyReduction`, `TopCat.singularKronecker_modTwoCohomologyReduction`, `TopCat.even_singularKronecker_of_modTwoCohomologyReduction_eq_zero`, `TopCat.modTwo_evalFundamentalClass`, `TopCat.even_evalFundamentalClass_of_modTwoCohomologyReduction_eq_zero`, `TopCat.modTwoHomologyReduction_fundamentalClass_ne_zero`, `TopCat.even_evalFundamentalClass_id_iff_of_projective_homology`, `TopCat.even_evalFundamentalClass_id_iff_of_le_one`, `TopCat.even_evalFundamentalClass_id_iff_of_poincareDuality`.

**Literature-linked results**

- *theorem, exact match* — Whitney-sum inversion `w · w̄ = 1`, uniqueness of normal Stiefel–Whitney classes `w(ν) = w̄(τ)`, and parity criterion for fundamental-class evaluation. (4 declarations; Milnor & Stasheff 1974; Hatcher 2002)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*


### Graded Steenrod Squares, Polynomial Steenrod Algebra, Wu Formula, and Adem Relations

`PaperLib.AlgebraicTopology.CharacteristicClass.SteenrodSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SteenrodSquare.lean) · 82 public theorems · 12 definitions · 886 lines

This module develops graded Steenrod square operations on `ℕ`-graded additive commutative monoids and graded multiplications (`AlgebraicTopology.SteenrodSquares`, `AlgebraicTopology.IsSteenrodAlgebra`), establishes their low-degree evaluations in degrees `0` and `1`, equips univariate polynomials `R[X]` with their canonical internal `ℕ`-graded `R`-algebra structure on monomial submodules (`Polynomial.monomialSubmodule`, `Polynomial.monomialLinearEquiv`, `Polynomial.instGradedAlgebraMonomialSubmodule`), constructs the mod-`2` polynomial Steenrod algebra via the total Steenrod endomorphism $X \mapsto X + X^2$ (`Polynomial.totalSteenrodSq`) and Vandermonde's convolution identity, formulates both the graded Wu formula (`AlgebraicTopology.SteenrodSquares.wuStiefelWhitney`) and the scalar polynomial Wu formula (`AlgebraicTopology.polyWuCoeff`), and develops mod-`2` Adem binomial coefficients (`AlgebraicTopology.ademCoeff`) together with the $\mathrm{Sq}^1$ Adem relations on $(\mathbb{Z}/2\mathbb{Z})[X]$.

**Main declarations**

- `AlgebraicTopology.SteenrodSquares`: typeclass equipping an `ℕ`-graded additive commutative monoid with additive homomorphisms $\mathrm{Sq}^i_n \colon A_n \to+ A_{n+i}$.
- `AlgebraicTopology.SteenrodSquares.cartanTerm`, `AlgebraicTopology.SteenrodSquares.cartanTermIdx`: the $i$-th Cartan product summand in $A_{p+q+k}$.
- `AlgebraicTopology.IsSteenrodAlgebra`: `Prop`-valued mixin encoding $\mathrm{Sq}^0 = \mathrm{id}$, $\mathrm{Sq}^p_p(x) = x \cdot x$, unstability $\mathrm{Sq}^i_p = 0$ for $p < i$, and the Cartan derivation formula.
- `AlgebraicTopology.SteenrodSquares.wuStiefelWhitney`, `AlgebraicTopology.polyWuCoeff`: the graded Wu Stiefel--Whitney class $w_k(v) = \sum_{i=0}^k \mathrm{Sq}^i_{k-i}(v_{k-i})$ and its scalar polynomial counterpart $w_k^{\mathrm{poly}}(c) = \sum_{i=0}^k \binom{k-i}{i} c_{k-i}$.
- `AlgebraicTopology.ademCoeff`: the mod-$2$ Adem binomial coefficient $c_{\mathrm{Adem}}(a, b, j) = \binom{b - 1 - j}{a - 2j} \bmod 2 \in \mathbb{Z}/2\mathbb{Z}$.
- `Polynomial.monomialSubmodule`, `Polynomial.monomialLinearEquiv`, `Polynomial.instGradedAlgebraMonomialSubmodule`: the homogeneous monomial submodules $R \cdot X^n \le R[X]$ and their internal `GradedAlgebra` decomposition.
- `Polynomial.totalSteenrodSq`, `Polynomial.instSteenrodSquaresMonomialSubmodule`, `Polynomial.instIsSteenrodAlgebraMonomialSubmodule`: the mod-$2$ polynomial Steenrod algebra on $(\mathbb{Z}/2\mathbb{Z})[X]$ and its $\mathrm{Sq}^1$ Adem relations `Polynomial.sq_one_sq_two_mul` and `Polynomial.sq_one_sq_two_mul_add_one`.

**Literature-linked results**

- *theorem, exact match* — Cartan product formula, `Sq(X) = X + X²` and `Sqᵏ(Xⁿ) = C(n, k) X^{n+k}`, and low-degree Adem relations `Sq¹ Sq^{2m} = Sq^{2m+1}` and `Sq¹ Sq^{2m+1} = 0`. (5 declarations; Steenrod 1947; Adem 1952; Milnor & Stasheff 1974; Wu 1950)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; [Wood 1989](https://doi.org/10.1017/s0305004100067797), *Steenrod squares of polynomials and the Peterson conjecture*; [Bullett & Macdonald 1982](https://doi.org/10.1016/0040-9383(82)90015-5), *On the adem relations*


### Graded Stiefel–Whitney Sequences, Whitney Product Theorem, and Wu's Power-of-Two Theorem

`PaperLib.AlgebraicTopology.CharacteristicClass.StiefelWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/StiefelWhitney.lean) · 106 public theorems · 22 definitions · 993 lines

This module develops sphere Euler characteristics, Stiefel obstruction moduli, graded Stiefel–Whitney sequences (`IsStiefelWhitneySeq`, `IsOrientableSW`, `IsSpinSW`), the total Whitney product theorem, graded Wu realization, mod-`2` power-of-two binomial congruences, Wu's unreduced formula (`IsWuStiefelWhitney`), Wu's power-of-two theorem, and polynomial splitting models.

**Main declarations**

- `AlgebraicTopology.sphereEulerChar`, `AlgebraicTopology.stiefelModulus`: sphere Euler characteristic and Stiefel primary obstruction modulus.
- `AlgebraicTopology.IsStiefelWhitneySeq`, `AlgebraicTopology.IsOrientableSW`, `AlgebraicTopology.IsSpinSW`, `AlgebraicTopology.SatisfiesWuThreeSW`: graded Stiefel–Whitney sequence mixins.
- `AlgebraicTopology.topStiefelWhitney`, `AlgebraicTopology.totalStiefelWhitney`, `AlgebraicTopology.swWhitneySum`, `AlgebraicTopology.totalStiefelWhitney_swWhitneySum`: top class, total class, and the multiplicative total Whitney product theorem.
- `AlgebraicTopology.SteenrodSquares.isStiefelWhitneySeq_wuStiefelWhitney`: graded Wu realization.
- `AlgebraicTopology.powTwoRem`, `AlgebraicTopology.wuBinom` (with non-truncation lemma `wuBinom_sub_intCast`), `AlgebraicTopology.wuSummand`, `AlgebraicTopology.IsWuStiefelWhitney`, `AlgebraicTopology.IsWuStiefelWhitney.exists_pow_two_of_first_nonzero`: Wu's power-of-two theorem.
- `Polynomial.splittingSWSeq`, `Polynomial.sphereTwoSWSeq`, `Polynomial.tautologicalLineSWSeq`, `Polynomial.rankThreeSpinNonWuSeq`, `Polynomial.quatLineSWSeq`, `Polynomial.degreeSixSWSeq`: polynomial models and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Sphere Euler characteristics `χ(S^{2k}) = 2, χ(S^{2k+1}) = 0`, Whitney product for splitting sequences, and Wu power-of-two obstruction witness in degree 6. (4 declarations; Milnor & Stasheff 1974; Wu 1950)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; [Wu 1955](https://zbmath.org/?q=an:0057.39303), *On Pontryagin classes. II*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Symmetric-Power Chern Polynomials and Line-Bundle Twists

`PaperLib.AlgebraicTopology.CharacteristicClass.SymmetricPowerChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SymmetricPowerChern.lean) · 59 public theorems · 2 definitions · 849 lines

This module develops the formal Chern-root calculus for line-bundle twists on arbitrary finite index sets and for symmetric powers of rank-$2$ vector bundles under standard Lean axioms. In particular, it establishes the root-reversal dual-twist identity relating the dual of a twisted symmetric power to a determinant-twisted symmetric power, together with its consequences for total Chern polynomials, individual Chern classes, power-sum and rational Chern characters, Hirzebruch–Riemann–Roch degree pairings, low-degree explicit expansions, quadratic Chern character and Bogomolov discriminant identities, and concrete non-vacuity and sharpness examples.

**Main definitions**

- `PaperLib.AlgebraicTopology.twistRoots`: line-bundle twisted formal Chern roots $(x \otimes L)_i = x_i + l$.
- `PaperLib.AlgebraicTopology.symPowTwoRoots`: formal Chern roots $(k - i) x_0 + i x_1$ of the $k$-th symmetric power of a rank-$2$ root family.

**Main results**

- `PaperLib.AlgebraicTopology.firstChernClass_twistRoots`, `PaperLib.AlgebraicTopology.totalChernPoly_twistRoots`, `PaperLib.AlgebraicTopology.chernClass_twistRoots`, `PaperLib.AlgebraicTopology.chernCharPow_twistRoots`, `PaperLib.AlgebraicTopology.chernChar_twistRoots`: Chern polynomial, Chern class, and Chern character formulas for line-bundle twists.
- `PaperLib.AlgebraicTopology.symPowTwoRoots_zero`, `PaperLib.AlgebraicTopology.symPowTwoRoots_one`, `PaperLib.AlgebraicTopology.symPowTwoRoots_rev`, `PaperLib.AlgebraicTopology.symPowTwoRoots_twistRoots`, `PaperLib.AlgebraicTopology.symPowTwoRoots_add_rev`: base cases, reversal symmetry, and line-bundle twist equivariance of rank-$2$ symmetric powers.
- `PaperLib.AlgebraicTopology.neg_twistRoots_symPowTwoRoots_comp_rev`, `PaperLib.AlgebraicTopology.totalChernPoly_neg_symPowTwoRoots`, `PaperLib.AlgebraicTopology.totalChernPoly_neg_twistRoots_symPowTwoRoots`, `PaperLib.AlgebraicTopology.chernClass_neg_twistRoots_symPowTwoRoots`, `PaperLib.AlgebraicTopology.chernCharPow_neg_twistRoots_symPowTwoRoots`, `PaperLib.AlgebraicTopology.chernChar_neg_twistRoots_symPowTwoRoots`, `PaperLib.AlgebraicTopology.totalChernPoly_neg_symPowTwoRoots_sub_add_firstChernClass`, `PaperLib.AlgebraicTopology.chernClass_neg_symPowTwoRoots_sub_add_firstChernClass`, `PaperLib.AlgebraicTopology.chernCharPow_neg_symPowTwoRoots_sub_add_firstChernClass`, `PaperLib.AlgebraicTopology.chernChar_neg_symPowTwoRoots_sub_add_firstChernClass`, `PaperLib.AlgebraicTopology.sum_chernChar_neg_twistRoots_symPowTwoRoots_mul`, `PaperLib.AlgebraicTopology.linearMap_sum_chernChar_neg_twistRoots_symPowTwoRoots_mul`: dual-versus-determinant-twist splitting-principle identities for symmetric powers of rank-$2$ bundles and equality of linear degree pairings.
- `PaperLib.AlgebraicTopology.firstChernClass_symPowTwoRoots`, `PaperLib.AlgebraicTopology.two_mul_firstChernClass_symPowTwoRoots`, `PaperLib.AlgebraicTopology.HasTrivialFirstChern.symPowTwoRoots`, `PaperLib.AlgebraicTopology.totalChernPoly_symPowTwoRoots_zero`, `PaperLib.AlgebraicTopology.totalChernPoly_symPowTwoRoots_one`, `PaperLib.AlgebraicTopology.totalChernPoly_symPowTwoRoots_two`, `PaperLib.AlgebraicTopology.chernClass_symPowTwoRoots_two_two`, `PaperLib.AlgebraicTopology.topChernClass_symPowTwoRoots_two`, `PaperLib.AlgebraicTopology.chernClass_symPowTwoRoots_two_three`, `PaperLib.AlgebraicTopology.six_mul_chernCharPow_symPowTwoRoots_two`, `PaperLib.AlgebraicTopology.twentyFour_mul_chernClass_symPowTwoRoots_two`, `PaperLib.AlgebraicTopology.twelve_mul_bogomolov_symPowTwoRoots`: first Chern class, low-degree total Chern polynomials, quadratic power-sum, second Chern class, and Bogomolov discriminant scaling for symmetric powers of rank-$2$ root families.
- `PaperLib.AlgebraicTopology.exists_symPowTwoRoots_dual_twist_nontrivial_int`, `PaperLib.AlgebraicTopology.exists_symPowTwoRoots_dual_twist_sharp_int`, `PaperLib.AlgebraicTopology.exists_symPowTwoRoots_chernChar_twist_nontrivial_rat`: concrete non-vacuity and determinant-exponent sharpness examples over $\mathbb{Z}$ and $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Twist formulas for `c₁` and `ch`, `c₁(Symᵐ E) = (m(m+1)/2) c₁(E)`, dual-twist total Chern polynomial identity, and rank-2 symmetric-power Bogomolov discriminant scaling. (5 declarations; Hirzebruch 1966; Fulton 1998)

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*


### Steenrod Algebra Action on Symmetric Functions, Wu's Formula, and the Thom Module

`PaperLib.AlgebraicTopology.CharacteristicClass.SymmetricSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/SymmetricSteenrod.lean) · 32 public theorems · 9 definitions · 854 lines

This module endows the ring of symmetric functions `TauCeti.SymmetricFunction (ZMod 2)` (modeling $H^*(BO; \mathbb{F}_2) = \mathbb{F}_2[w_1, w_2, \dots]$) with the canonical Steenrod square action `symmSteenrodSq` and `ModTwoSteenrodAlgebra`-module structure, proves Wu's unreduced formula `IsWuStiefelWhitney` for the elementary symmetric sequence `w j = stableEsymm (ZMod 2) j`, and constructs the twisted Thom $\mathcal{A}$-module `SymmetricThom` ($U \cdot \Lambda_{\mathbb{F}_2}$) along with its Steenrod-closed ideal quotients `SymmetricThom ⧸ thomIdealSubmodule I`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicTopology.stableSymmetricSq`, `AlgebraicTopology.symmSteenrodSq`, `AlgebraicTopology.symmModTwoSteenrodHom`: graded and total Steenrod square operations on `TauCeti.SymmetricFunction (ZMod 2)` and the induced `ModTwoSteenrodAlgebra` action.
- `AlgebraicTopology.instSteenrodSquaresStableSymmetric`, `AlgebraicTopology.instIsSteenrodAlgebraStableSymmetric`, `AlgebraicTopology.instIsWuStiefelWhitneyStableEsymm`: scoped Steenrod square algebra and Wu Stiefel--Whitney instances on `TauCeti.stableSymmetricSubmodule (ZMod 2)`.
- `AlgebraicTopology.SymmetricThom`, `AlgebraicTopology.thomClass`, `AlgebraicTopology.thomMul`, `AlgebraicTopology.thomSq`, `AlgebraicTopology.thomModTwoSteenrodHom`, `AlgebraicTopology.thomIdealSubmodule`: the twisted Thom $\mathcal{A}$-module $U \cdot \Lambda_{\mathbb{F}_2}$ and its Steenrod-closed ideal submodules $U \cdot I$.

**Main results**

- `AlgebraicTopology.symmSteenrodSq_mul`, `AlgebraicTopology.satisfiesAdemRelations_symmSteenrodSq`: Cartan formula and mod-$2$ Adem relations on `TauCeti.SymmetricFunction (ZMod 2)`.
- `AlgebraicTopology.stableEsymmSq_eq_sum_wuSummand`, `AlgebraicTopology.symmSteenrodSq_stableEsymm`: Wu's unreduced formula on elementary symmetric functions `TauCeti.stableEsymm (ZMod 2)`.
- `AlgebraicTopology.mvSteenrodSq_mvFundamentalProd`, `AlgebraicTopology.specialization_thomSq`, `AlgebraicTopology.satisfiesAdemRelations_thomSq`, `AlgebraicTopology.thomSq_thomClass`, `AlgebraicTopology.thomSq_thomMul`: fundamental-product intertwining, Adem relations, and twisted Cartan formula on `SymmetricThom`.

**Literature-linked results**

- *theorem, exact match* — Cartan formula, Adem relations, and Wu's formula `Sqⁱ(w_j) = ∑ C(j - i + t - 1, t) w_{i-t} w_{j+t}` on `H*(BO; 𝔽₂)`. (3 declarations; Wu 1950; Adem 1952; Milnor & Stasheff 1974)

**Sources**: [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; [Wu 1955](https://zbmath.org/?q=an:0057.39303), *On Pontryagin classes. II*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Stiefel–Whitney Characteristic Classes from the Thom Isomorphism and Steenrod Squares

`PaperLib.AlgebraicTopology.CharacteristicClass.ThomStiefelWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/ThomStiefelWhitney.lean) · 9 public theorems · 3 definitions · 1,098 lines

Constructs the mod-$2$ Stiefel–Whitney characteristic classes `thomBundleSW` of finite-rank real coordinate vector bundles (`TauCeti.FiniteRankBundleCore ℝ B`) via Thom's formula $w_i(E) = \Phi_E^{-1}(\mathrm{Sq}^i(u_E))$ under any natural mod-$2$ Steenrod system `TopCat.IsNaturalModTwoSteenrodSystem`, and proves all six axioms of a natural Stiefel–Whitney assignment—rank bounds, isomorphism invariance, contravariant pullback naturality, the Whitney product formula, nontriviality on $\gamma_1^1 \to \mathbb{R}\mathrm{P}^1$ via path-connectedness of $\gamma_1^1 \setminus 0$ and the mod-$2$ Gysin sequence, and Wu's formula via the Adem–Wu recurrence—under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.thomBundleSW`: the $i$-th mod-$2$ Stiefel–Whitney class $\Phi_E^{-1}(\mathrm{Sq}^i(u_E)) \in H^i(B; \mathbb{Z}/2\mathbb{Z})$ of a finite-rank real bundle core `E`.

**Main results**

- `PaperLib.AlgebraicTopology.pathConnectedSpace_zeroSectionCompl_tautologicalLineCore_one`: path-connectedness of the deleted total space of the tautological line bundle $\gamma_1^1 \to \mathbb{R}\mathrm{P}^1$.
- `PaperLib.AlgebraicTopology.thomBundleSW_isStiefelWhitneySeq`: $w_0(E) = 1$ and $w_i(E) = 0$ for $i > \mathrm{rank}(E)$.
- `PaperLib.AlgebraicTopology.thomBundleSW_eq_of_iso`: bundle-isomorphism invariance of `thomBundleSW`.
- `PaperLib.AlgebraicTopology.thomBundleSW_pullback`: contravariant pullback naturality of `thomBundleSW`.
- `PaperLib.AlgebraicTopology.thomBundleSW_whitneySum`: the Whitney product theorem $w(E_1 \oplus E_2) = w(E_1) \smile w(E_2)$.
- `PaperLib.AlgebraicTopology.thomBundleSW_tautologicalLineCore_one_ne_zero`: nontriviality $w_1(\gamma_1^1) \ne 0$ over $\mathbb{R}\mathrm{P}^1$.
- `PaperLib.AlgebraicTopology.thomBundleSW_satisfiesAdemWuRecurrence` and `PaperLib.AlgebraicTopology.thomBundleSW_isWuStiefelWhitney`: verification of the Adem--Wu recurrence and Wu's unreduced Stiefel--Whitney formula for `thomBundleSW`.

**Literature-linked results**

- *theorem, exact match* — Verification of the Milnor–Stasheff axioms (dimension, naturality, Whitney sum, normalization on `γ¹₁`) and Wu's formula from Thom's definition. (6 declarations; Thom 1952; Milnor & Stasheff 1974; Wu 1950)

**Sources**: [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; [Wu 1955](https://zbmath.org/?q=an:0057.39303), *On Pontryagin classes. II*


### Wu's Formula from the Adem Recurrence via the Thom Module

`PaperLib.AlgebraicTopology.CharacteristicClass.WuAdemIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CharacteristicClass/WuAdemIdentity.lean) · 15 public theorems · 3 definitions · 454 lines

This module constructs the universal Adem--Wu recurrence polynomials $P_{j,k}$ in $\mathbb{F}_2[w_1, w_2, \dots]$, proves that the elementary symmetric generators $w_n = e_n$ in `TauCeti.SymmetricFunction (ZMod 2)` satisfy the Adem--Wu recurrence (`PaperLib.AlgebraicTopology.SatisfiesAdemWuRecurrence`) by lifting the Adem relations in the twisted Thom $\mathcal{A}$-module `SymmetricThom` under standard Lean axioms, deduces the polynomial identity equating $P_{j,k}$ with Wu's binomial expansion, and concludes that any Steenrod algebra sequence satisfying the Adem--Wu recurrence satisfies Wu's unreduced formula (`IsWuStiefelWhitney`).

**Main definitions**

- `PaperLib.AlgebraicTopology.ademWuVar`: polynomial variable generator corresponding to $w_m$ (`1` for $m = 0$, `MvPolynomial.X n` for $m = n + 1$).
- `PaperLib.AlgebraicTopology.ademWuPoly`: universal Adem--Wu recurrence polynomial $P_{j,k}$ defined by strong recursion on $k$.
- `PaperLib.AlgebraicTopology.SatisfiesAdemWuRecurrence`: predicate asserting $w_0 = 1$ and the Adem--Wu recurrence for all $1 \le k \le j$.

**Main results**

- `PaperLib.AlgebraicTopology.satisfiesAdemWuRecurrence_stableEsymm`: `TauCeti.stableEsymm (ZMod 2)` satisfies `SatisfiesAdemWuRecurrence`.
- `PaperLib.AlgebraicTopology.aeval_ademWuPoly`: for any Steenrod algebra satisfying `SatisfiesAdemWuRecurrence w`, evaluating `ademWuPoly j k` at `w` gives `Sq^k_j(w_j)`.
- `PaperLib.AlgebraicTopology.ademWuPoly_eq_sum_wuBinom`: polynomial identity in `MvPolynomial ℕ (ZMod 2)` equating `ademWuPoly j k` with Wu's binomial sum.
- `PaperLib.AlgebraicTopology.isWuStiefelWhitney_of_satisfiesAdemWuRecurrence`: derivation of `IsWuStiefelWhitney w` from `SatisfiesAdemWuRecurrence w`.

**Literature-linked results**

- *theorem, exact match* — Explicit binomial expansion of the Adem–Wu polynomials and deduction of Wu's unreduced formula from the Adem relations. (3 declarations; Wu 1950; Wu 1955; Adem 1952; Milnor & Stasheff 1974)

**Sources**: [Wu 1950](https://zbmath.org/?q=an:0035.11002), *Classes caractéristiques et i-carrés d'une variété*; [Wu 1955](https://zbmath.org/?q=an:0057.39303), *On Pontryagin classes. II*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*


