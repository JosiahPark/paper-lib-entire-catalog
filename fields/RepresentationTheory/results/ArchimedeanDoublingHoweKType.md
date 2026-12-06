# Archimedean Doubling Howe K Type

Area `PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType` of DeepMind's PaperLib: 11 modules, 344 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArchimedeanDoublingGamma` | 31 | Archimedean Doubling Gamma Factors, Multivariate $\Gamma_{\mathbb{C}}$, and Hua Ratios |
| `ArchimedeanDoublingHowe` | 10 | Archimedean Doubling Integrals and Unitary Howe $K$-Type Synthesis |
| `GaussianSiegelSection` | 26 | Gaussian Siegel Sections and Archimedean Doubling Embedding |
| `HoweInfinitesimalCharacter` | 27 | Degree-Minimality and Capelli–Casimir Infinitesimal Character Matching for Unitary Howe Duality |
| `HuaMatrixBall` | 18 | Hua Matrix-Ball Generic-Norm Zeta Integrals on $I_{p, q}$ |
| `IndefiniteUnitaryGroup` | 59 | General-Signature Indefinite Unitary Groups $\mathrm{U}(p, q)$ and Harish-Chandra Splitting |
| `JointHarmonicDecomposition` | 37 | Joint Harmonics and Compact Dual-Pair Stability on Bargmann–Fock Space |
| `OscillatorDualPair` | 50 | Bargmann–Fock Realization for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ |
| `SiegelInducedSection` | 17 | Siegel Induced Sections, $K$-Types, and Higher-Rank Archimedean Doubling Integrals |
| `SignedWeightBijection` | 39 | Bi-Partition Lowest $K$-Type Bijection for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ |
| `UnitaryHoweDuality` | 30 | Lowest $K$-Type Howe Duality for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ |

### Archimedean Doubling Gamma Factors, Multivariate $\Gamma_{\mathbb{C}}$, and Hua Ratios

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.ArchimedeanDoublingGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/ArchimedeanDoublingGamma.lean) · 31 public theorems · 5 definitions · 505 lines

Flags: 1 formalization caveat

This module develops the archimedean Gamma-factor identities underlying the unitary doubling method for $\mathrm{U}(p, q) \subset \mathrm{U}(m, m)$ ($m = p + q$) under standard Lean axioms:

1. **Multivariate complex Gamma function**: `ArchimedeanDoubling.multivariateComplexGamma` $\Gamma_m^{\mathbb{C}}(s) = \prod_{i=0}^{m-1} \Gamma_{\mathbb{C}}(s - i)$, its splitting law `ArchimedeanDoubling.multivariateComplexGamma_add`, nonvanishing on right half-planes `ArchimedeanDoubling.multivariateComplexGamma_ne_zero_of_lt_re`, and shift recurrence `ArchimedeanDoubling.multivariateComplexGamma_add_one`.
2. **Hua matrix-ball Beta-Gamma ratio**: `ArchimedeanDoubling.huaGammaRatio` $B_{p,q}^{\mathbb{C}}(s) = \Gamma_p^{\mathbb{C}}(s - q) / \Gamma_p^{\mathbb{C}}(s)$, exact $p \leftrightarrow q$ symmetry `ArchimedeanDoubling.huaGammaRatio_comm`, comparison with ordinary `Complex.Gamma` and Lebesgue volume normalization `ArchimedeanDoubling.huaGammaRatio_eq_pi_mul_gamma`, and rank-one specialization `ArchimedeanDoubling.huaGammaRatio_one_left`.
3. **Scalar holomorphic $L$-factor, Siegel–Godement factor, and cancellation identity**: `ArchimedeanDoubling.scalarHolomorphicLFactor`, `ArchimedeanDoubling.siegelGodementFactor`, `ArchimedeanDoubling.doublingNormalizingFactor`, and the exact cancellation theorem `ArchimedeanDoubling.siegelGodementFactor_mul_huaGammaRatio`, together with half-plane nonvanishing bounds and concrete witnesses.

**Main declarations**

- `ArchimedeanDoubling.multivariateComplexGamma`, `ArchimedeanDoubling.multivariateComplexGamma_add`, `ArchimedeanDoubling.multivariateComplexGamma_ne_zero_of_lt_re`, `ArchimedeanDoubling.multivariateComplexGamma_add_one`.
- `ArchimedeanDoubling.huaGammaRatio`, `ArchimedeanDoubling.huaGammaRatio_comm`, `ArchimedeanDoubling.huaGammaRatio_eq_pi_mul_gamma`, `ArchimedeanDoubling.huaGammaRatio_one_left`, `ArchimedeanDoubling.huaGammaRatio_one_right`.
- `ArchimedeanDoubling.scalarHolomorphicLFactor`, `ArchimedeanDoubling.siegelGodementFactor`, `ArchimedeanDoubling.doublingNormalizingFactor`, `ArchimedeanDoubling.siegelGodementFactor_mul_huaGammaRatio`, `ArchimedeanDoubling.scalarHolomorphicLFactor_ne_zero_of_lt_re`, `ArchimedeanDoubling.doublingNormalizingFactor_ne_zero_of_lt_re`.
- `ArchimedeanDoubling.witness_archimedean_doubling_gamma_u21`.

**Literature-linked results**

- *theorem, close match* — p ↔ q symmetry of Hua's Gamma ratio, cancellation against the Siegel–Godement factor to yield the archimedean doubling L-factor, and right-half-plane nonvanishing. (4 declarations; Lapid & Rallis 2005)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*


### Archimedean Doubling Integrals and Unitary Howe $K$-Type Synthesis

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.ArchimedeanDoublingHowe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/ArchimedeanDoublingHowe.lean) · 10 public theorems · 2 definitions · 460 lines

Flags: 1 formalization caveat

This synthesis module unites the archimedean doubling and Howe $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ lowest $K$-type foundations across the folder under the standard Lean axioms:

1. **Rank-one doubling zeta integral** `ArchimedeanDoubling.doublingZetaIntegral`: the integral over the complex unit ball `Metric.ball (0 : EuclideanSpace ℂ (Fin q)) 1` against the self-dual measure $2^q\,dZ$, evaluated explicitly as Hua's gamma ratio `huaGammaRatio 1 q (s + (l + 1 + q)/2)` and linked directly to the Gaussian Siegel section `siegelScalarSection 1 q n`.
2. **Godement normalization and nonvanishing** `ArchimedeanDoubling.godementNormalizedDoubling`: cancellation of the Siegel-Godement gamma factor against the denominator of Hua's ratio yields the scalar holomorphic $L$-factor `scalarHolomorphicLFactor 1 q l s`, together with nonvanishing throughout the closed right half-plane $\mathrm{Re}(s) \ge 0$ when $\mathrm{Re}(l) \ge q$.
3. **Combined Howe $K$-type and doubling theorem** `ArchimedeanDoubling.howeThetaCorrespondence_casimir_and_doubling`: simultaneously certifies joint-harmonic highest-weight vectors for all four compact factors, the quadratic Casimir transfer identity, the Siegel Levi property of the diagonal doubling embedding, and the archimedean doubling $L$-factor evaluation, witnessed concretely on $(\mathrm{U}(1, 1), \mathrm{U}(1, 1))$.
4. **Higher-rank doubling, Hua matrix-ball, and Howe infinitesimal-character synthesis** `ArchimedeanDoubling.higherRankDoubling_howeCorrespondence_synthesis`: unites minimal Howe degree, universal enveloping algebra Casimir transfer, central weight action, continuous $(-m, l - m)$-type Siegel induced sections and right $K_{p+q}$-equivariance, the exact matrix-ball doubling pairing on $I_{p, q}$, self-dual Hua ball integration, and Godement-normalized $L$-factor nonvanishing for $\mathrm{Re}(s) > -1/2$, with an explicit rank-$(2, 1)$ / $(\mathrm{U}(2, 1), \mathrm{U}(2, 1))$ witness `ArchimedeanDoubling.witness_higherRankDoubling_howe_u21`.

**Public declarations** (extracted from source; the module docstring lists none)

`doublingZetaIntegral`, `doublingZetaIntegral_def`, `doublingZetaIntegral_eq_huaGammaRatio`, `setIntegral_siegelScalarSection_mul_genericNorm`, `godementNormalizedDoubling`, `godementNormalizedDoubling_def`, `godementNormalizedDoubling_eq`, `archimedeanDoubling_nonvanishing_re_ge_zero`, `howeThetaCorrespondence_casimir_and_doubling`, `witness_archimedean_doubling_howe_u11`, `higherRankDoubling_howeCorrespondence_synthesis`, `witness_higherRankDoubling_howe_u21`

**Literature-linked results**

- *theorem, close match* — Explicit Hua Gamma-ratio evaluation and Godement normalization of archimedean unitary doubling integrals synthesized with unitary Howe K-type correspondence. (5 declarations; Lapid & Rallis 2005)

**Sources**: [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*


### Gaussian Siegel Sections and Archimedean Doubling Embedding

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.GaussianSiegelSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/GaussianSiegelSection.lean) · 26 public theorems · 9 definitions · 1,012 lines

This file constructs the local archimedean doubling infrastructure for $\mathrm{U}(p, q)$:

1. **Doubling embedding** `ArchimedeanDoubling.doublingEmbedding`: the canonical group monomorphism $\iota_{p,q} : \mathrm{U}(p, q) \times \mathrm{U}(p, q) \hookrightarrow \mathrm{U}(p + q, p + q)$, realizing the orthogonal direct sum $(\mathbb{C}^{p+q}, \Sigma_{p,q}) \oplus (\mathbb{C}^{p+q}, -\Sigma_{p,q})$ inside the split-signature space $(\mathbb{C}^{2(p+q)}, \Sigma_{p+q, p+q})$. We prove that $\iota_{p,q}$ preserves the maximal compact subgroup and maps the diagonal $(g, g)$ into the Siegel Levi subgroup (`toBlocks₂₁ = 0`, `toBlocks₁₂ = 0`) under the Cayley isomorphism `UnitaryHoweDuality.indefiniteUnitaryEquivHyperbolicUnitary`.
2. **Complex matrix Gaussian integral** `ArchimedeanDoubling.integral_cexp_neg_trace_posDef`: for every positive definite $p \times p$ Hermitian matrix $H$, $$\int_{\mathbb{C}^{p \times n}} \exp\bigl(-\mathrm{tr}(W^* H W)\bigr)\,dW = \pi^{pn} (\det H)^{-n}.$$
3. **Gaussian Siegel section** `ArchimedeanDoubling.siegelScalarSection`: evaluation on the contractive matrix domain $\{Z \in \mathrm{Mat}_{p \times q}(\mathbb{C}) : 1 - Z Z^* > 0\}$ in terms of $\det(1 - Z Z^*)$ and specialization to `Complex.unitBallGenericNorm` in rank one.
4. **Local spherical doubling / Hua integral** `ArchimedeanDoubling.integral_unitBall_genericNorm`: on the rank-one complex unit ball `Metric.ball (0 : EuclideanSpace ℂ (Fin q)) 1`, the generic-norm zeta integral equals $2^{-q} \cdot \mathrm{huaGammaRatio}\ 1\ q\ s$, yielding also the exact Euclidean volume $\pi^q / q!$.

**Public declarations** (extracted from source; the module docstring lists none)

`doublingIndexEquiv`, `doublingIndexEquiv_inl_inl`, `doublingIndexEquiv_inl_inr`, `doublingIndexEquiv_inr_inl`, `doublingIndexEquiv_inr_inr`, `doublingIndexEquiv_swap`, `doublingEmbedding`, `doublingEmbedding_apply`, `doublingEmbedding_injective`, `doublingEmbedding_mem_maximalCompactSubgroup_iff`, `doublingCompactEmbedding`, `coe_doublingCompactEmbedding`, `indefiniteUnitaryEquivHyperbolicUnitary_doublingEmbedding_diag`, `posDef_det_im_eq_zero_and_re_pos`, `integral_cexp_neg_trace_posDef`, `integral_cexp_neg_trace_posDef_eq_inv_pow`, `siegelScalarSection`, `siegelScalarSection_def`, `siegelScalarSection_eq_det_inv_cpow`, `siegelScalarSection_eq_det_inv_pow`, `siegelScalarSection_zero`, `unitBallGenericNorm_self_eq`, `rowMatrix_posDef_iff_mem_ball`, `siegelScalarSection_rowMatrix_eq_unitBallGenericNorm`, `integrableOn_unitBall_genericNorm`, `integral_unitBall_genericNorm`, `integral_unitBall_genericNorm_selfDual`, `volumeReal_unitBall_euclideanSpace`, `witness_doubling_embedding_u11`, `witness_siegel_section_and_unitBall_integral`

**Literature-linked results**

- *theorem, close match* — Compatibility of the doubling embedding with maximal compact and Siegel Levi subgroups, complex matrix Gaussian integral π^{pn}(det H)^{-n}, and unit-ball generic-norm integral. (5 declarations; Hua 1963)

**Sources**: [Harris, Kudla & Sweet 1996](https://doi.org/10.1090/s0894-0347-96-00198-1), *Theta dichotomy for unitary groups*; [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*


### Degree-Minimality and Capelli–Casimir Infinitesimal Character Matching for Unitary Howe Duality

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.HoweInfinitesimalCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/HoweInfinitesimalCharacter.lean) · 27 public theorems · 4 definitions · 1,344 lines

This module completes the representation-theoretic side of the $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ Bargmann–Fock Howe correspondence under standard Lean axioms:

1. **Compact dual-pair group homomorphism** `UnitaryHoweDuality.compactDualPairFockHom`: promotes `compactDualPairFockAction` to a group homomorphism from $K_{p,q} \times K_{r,s}$ into linear endomorphisms of `MvPolynomial.FischerSpace (ModeIndex p q r s) ℂ`, preserving `jointHarmonicsSubmodule`, `traceIdealSubmodule`, and each `particleSector`.
2. **Degree-minimality of lowest $K$-types**: defines `UnitaryHoweDuality.howeMinDegree` and proves `UnitaryHoweDuality.howeMinDegree_le_of_weightVector_pq` and `UnitaryHoweDuality.howeMinDegree_le_of_weightVector_rs`, showing that every nonzero polynomial in Fock space transforming with the shifted $K$-weight of `w : AdmissibleKWeights p q r s` has particle degree at least `howeMinDegree p q r s w`, a bound attained by `howeHighestWeightPoly p q r s w`.
3. **Full $\mathfrak{gl}_{p+q} \times \mathfrak{gl}_{r+s}$ UEA Casimir and infinitesimal-character matching**: identifies the universal enveloping algebra action of `TauCeti.glCasimir` with `casimirPQ` and `casimirRS`, proves `UnitaryHoweDuality.howe_infinitesimal_character_match`, and computes explicit noncompact Casimir eigenvalues in the definite boundary cases $q = 0$ and $s = 0$.
4. **Explicit joint-harmonic highest-weight and Casimir tables**: verifies multi-weight tables for $(\mathrm{U}(2, 0), \mathrm{U}(1, 1))$ and $(\mathrm{U}(2, 1), \mathrm{U}(2, 1))$.

**Public declarations** (extracted from source; the module docstring lists none)

`compactDualPairMatrix_one`, `compactDualPairMatrix_mul`, `compactDualPairFockAction_one`, `compactDualPairFockAction_mul`, `compactDualPairFockHom`, `compactDualPairFockHom_apply`, `compactDualPairFockHom_isometry`, `compactDualPairFockHom_mem_jointHarmonicsSubmodule`, `compactDualPairFockHom_mem_traceIdealSubmodule`, `compactDualPairFockHom_mem_particleSector`, `howeMinDegree`, `howeMinDegree_def`, `howeMinDegree_howeLowestKTypeEquiv`, `howeHighestWeightPoly_mem_particleSector_minDegree`, `howeMinDegree_le_of_weightVector_pq`, `howeMinDegree_le_of_isGlHighestWeightVector_pq`, `howeMinDegree_le_of_weightVector_rs`, `howeMinDegree_le_of_isGlHighestWeightVector_rs`, `howeLieRingModulePQ`, `howeLieModulePQ`, `howeLieRingModuleRS`, `howeLieModuleRS`, `uea_glCasimir_pq_eq`, `uea_glCasimir_rs_eq`, `howe_infinitesimal_character_match`, `howe_infinitesimal_character_match_iff`, `fockRep_casimirPQ_and_casimirRS_of_q_zero`, `fockRep_casimirRS_and_casimirPQ_of_s_zero`, `centralPQ_eigenvalue_howeHighestWeightPoly`, `witness_howe_table_u20_u11`, `witness_howe_table_u21_u21`

**Literature-linked results**

- *theorem, exact match* — Degree-minimality of joint-harmonic lowest K-types in Fock space and Capelli–Casimir infinitesimal-character matching for the real unitary Howe correspondence. (5 declarations; Paul 1998)

**Sources**: [Paul 1998](https://doi.org/10.1006/jfan.1998.3330), *Howe Correspondence for Real Unitary Groups*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Hua Matrix-Ball Generic-Norm Zeta Integrals on $I_{p, q}$

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.HuaMatrixBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/HuaMatrixBall.lean) · 18 public theorems · 12 definitions · 1,403 lines

This module establishes the general higher-rank archimedean Hua integral over the rectangular contractive matrix domain $$I_{p, q} = \{ Z \in \mathrm{Mat}_{p \times q}(\mathbb{C}) : 1 - Z Z^* > 0 \}$$ in `EuclideanSpace ℂ (Fin p × Fin q)`:

1. **Matrix identification and operator-norm equivalence**: `ArchimedeanDoubling.toRectMatrix`, `ArchimedeanDoubling.rectGenericNorm`, and `ArchimedeanDoubling.contractiveMatrixBall`, proving the contractive operator-norm equivalence (`1 - Z Z^* > 0` iff `‖Z‖_{\mathrm{op}} < 1`), openness, and exact identification `contractiveMatrixBall 2 2 = Complex.matrixTwoBall`.
2. **Row-splitting and spectral square-root measure scaling**: splitting the first row $z \in B^q_{\mathbb{C}}$ from $Y \in \mathrm{Mat}_{p \times q}(\mathbb{C})$ and applying the Hermitian square-root substitution $Y = X (1 - z^* z)^{1/2}$ with exact Jacobian $(1 - \|z\|^2)^p$ and determinant factorization $\det(1 - Z Z^*) = (1 - \|z\|^2)\det(1 - X X^*)$.
3. **General $(p, q)$ Hua matrix-ball integral**: $$\int_{I_{p, q}} \det(1 - Z Z^*)^{s - p - q}\,dZ = 2^{-p q}\,\mathrm{huaGammaRatio}\ p\ q\ s$$ for all $p, q \in \mathbb{N}$ and $\mathrm{Re}(s) > p + q - 1$, together with the self-dual measure normalization, the exact Euclidean volume formula $$\mathrm{vol}_{\mathbb{R}}(I_{p, q}) = \pi^{p q} \frac{\prod_{i=0}^{p-1} i!}{\prod_{i=0}^{p-1} (q + i)!},$$ and a concrete `2 × 2` matrix-ball witness (`volume.real Complex.matrixTwoBall = π^4 / 12` and `∫ Z in Complex.matrixTwoBall, matrixTwoGenericNorm Z Z = π^4 / 72`).

**Public declarations** (extracted from source; the module docstring lists none)

`toRectMatrix`, `toRectMatrix_apply`, `ofLp_toRectMatrix_symm`, `toRectMatrix_symm_toRectMatrix`, `toRectMatrix_toRectMatrix_symm`, `rectGenericNorm`, `rectGenericNorm_def`, `contractiveMatrixBall`, `mem_contractiveMatrixBall_iff`, `zero_mem_contractiveMatrixBall`, `mem_contractiveMatrixBall_iff_norm_toEuclideanLin_lt_one`, `rectGenericNorm_two_two_eq_matrixTwoGenericNorm`, `contractiveMatrixBall_two_two_eq_matrixTwoBall`, `rectGenericNorm_pos_of_mem_contractiveMatrixBall`, `integrableOn_contractiveMatrixBall_genericNorm`, `integral_contractiveMatrixBall_genericNorm`, `integral_contractiveMatrixBall_genericNorm_selfDual`, `volumeReal_contractiveMatrixBall`, `integral_unitBall_dimOne_eq_pi_div`, `integral_matrixTwoBall_genericNorm`, `witness_matrixTwoBall_hua_integral`

**Literature-linked results**

- *theorem, exact match* — Operator-norm characterization ‖Z‖_{op} &lt; 1 of I_{p,q} and Hua's closed-form integral of det(I - Z Z*)^λ and Euclidean volume of the contractive matrix ball. (4 declarations; Hua 1963)

**Sources**: [Hua 1963](https://doi.org/10.1090/mmono/006), *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*


### General-Signature Indefinite Unitary Groups $\mathrm{U}(p, q)$ and Harish-Chandra Splitting

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.IndefiniteUnitaryGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/IndefiniteUnitaryGroup.lean) · 59 public theorems · 15 definitions · 1,094 lines

This module develops the general-signature indefinite unitary groups $\mathrm{U}(p, q)$ and their maximal compact subgroups and Harish-Chandra Lie algebra decompositions under standard Lean axioms:

1. **General-signature indefinite unitary groups $\mathrm{U}(p, q)$**: signature matrix `UnitaryHoweDuality.sigMatrix`, group `UnitaryHoweDuality.indefiniteUnitaryGroup` with `Group` and `IsTopologicalGroup` instances, maximal compact subgroup `UnitaryHoweDuality.maximalCompactSubgroup`, topological group isomorphism `maximalCompactContinuousMulEquivProd : K_{p,q} ≃ₜ* U(p) × U(q)`, and `CompactSpace`.
2. **Cayley equivalence**: the Cayley involution `UnitaryHoweDuality.cayleySigMatrix` and group isomorphism `UnitaryHoweDuality.indefiniteUnitaryEquivHyperbolicUnitary` from $\mathrm{U}(n, n)$ to `PaperLib.Matrix.hyperbolicUnitaryGroup n ℂ`, intertwining maximal compact subgroups.
3. **Harish-Chandra decomposition, Cartan involution, and real form $\mathfrak{u}(p, q)$**: the complexified Lie algebra splitting $\mathfrak{gl}_{p+q}(\mathbb{C}) = \mathfrak{k}_{\mathbb{C}} \oplus \mathfrak{p}^+ \oplus \mathfrak{p}^-$ (`DirectSum.IsInternal (harishChandraPiece p q)`), the conjugate-linear Cartan involution `UnitaryHoweDuality.sigConjLieInvolution` as a `starRingEnd ℂ`-semilinear map with `UnitaryHoweDuality.sigConjRealLieEquiv`, and the real form Lie subalgebra `UnitaryHoweDuality.indefiniteUnitaryLieSubalgebra` verified via `UnitaryHoweDuality.isBaseChange_indefiniteUnitaryLieSubalgebra`.

**Main declarations**

- `UnitaryHoweDuality.sigMatrix`, `UnitaryHoweDuality.indefiniteUnitaryGroup`, `UnitaryHoweDuality.maximalCompactSubgroup`, `UnitaryHoweDuality.maximalCompactMulEquivProd`, `UnitaryHoweDuality.maximalCompactContinuousMulEquivProd`.
- `UnitaryHoweDuality.cayleySigMatrix`, `UnitaryHoweDuality.indefiniteUnitaryEquivHyperbolicUnitary`, `UnitaryHoweDuality.mem_maximalCompactSubgroup_iff_mem_hyperbolicCompactSubgroup`.
- `UnitaryHoweDuality.compactLieSubalgebra`, `UnitaryHoweDuality.holomorphicTangentSubmodule`, `UnitaryHoweDuality.antiholomorphicTangentSubmodule`, `UnitaryHoweDuality.harishChandraPiece`, `UnitaryHoweDuality.directSum_isInternal_harishChandra`, `UnitaryHoweDuality.sigConjLieInvolution`, `UnitaryHoweDuality.sigConjRealLieEquiv`, `UnitaryHoweDuality.indefiniteUnitaryLieSubalgebra`, `UnitaryHoweDuality.isBaseChange_indefiniteUnitaryLieSubalgebra`.

**Literature-linked results**

- *theorem, exact match* — Topological isomorphism K_{p,q} ≃ U(p) × U(q), Cayley intertwining of maximal compact subgroups, internal Harish-Chandra root-block decomposition, and complexification of 𝔲(p, q). (4 declarations; Knapp 1996)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Knapp 1986](https://doi.org/10.1515/9781400883974), *Representation Theory of Semisimple Groups*


### Joint Harmonics and Compact Dual-Pair Stability on Bargmann–Fock Space

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.JointHarmonicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/JointHarmonicDecomposition.lean) · 37 public theorems · 10 definitions · 978 lines

This module develops the Kashiwara–Vergne / Howe joint-harmonic theory on the Bargmann–Fock space `MvPolynomial.FischerSpace (ModeIndex p q r s) ℂ` for the reductive dual pair $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ under standard Lean axioms:

1. **Four contraction Laplacians and dual quadratic invariants**: the operators `contractionLaplacian{PQPos,PQNeg,RSPos,RSNeg}` and `quadraticInvariant{PQPos,PQNeg,RSPos,RSNeg}` arising in the $\mathfrak{p}^{\pm}$-blocks of `weilLieHomPQ` and `weilLieHomRS`, with exact `weylAdjoint` duality, joint-harmonics kernel `jointHarmonicsSubmodule`, trace ideal `traceIdealSubmodule = jointHarmonicsSubmoduleᗮ`, and degree-wise orthogonal decomposition `particleSector_eq_sup_harmonics_trace`.
2. **Compact dual-pair $K_{p,q} \times K_{r,s}$ stability**: the unitary Fock action `compactDualPairFockAction` preserves `traceIdealSubmodule`, `jointHarmonicsSubmodule`, and each `particleSector`.

**Main declarations**

- `UnitaryHoweDuality.contractionLaplacianPQPos`, `UnitaryHoweDuality.contractionLaplacianPQNeg`, `UnitaryHoweDuality.contractionLaplacianRSPos`, `UnitaryHoweDuality.contractionLaplacianRSNeg`.
- `UnitaryHoweDuality.quadraticInvariantPQPos`, `UnitaryHoweDuality.quadraticInvariantPQNeg`, `UnitaryHoweDuality.quadraticInvariantRSPos`, `UnitaryHoweDuality.quadraticInvariantRSNeg`.
- `UnitaryHoweDuality.jointHarmonicsSubmodule`, `UnitaryHoweDuality.traceIdealSubmodule`, `UnitaryHoweDuality.jointHarmonicsSubmodule_eq_orthogonal_traceIdealSubmodule`, `UnitaryHoweDuality.particleSector_eq_sup_harmonics_trace`.
- `UnitaryHoweDuality.compactDualPairFockAction_mem_traceIdealSubmodule`, `UnitaryHoweDuality.compactDualPairFockAction_mem_jointHarmonicsSubmodule`, `UnitaryHoweDuality.compactDualPairFockAction_mem_particleSector`.

**Literature-linked results**

- *theorem, exact match* — Fischer–Fock orthogonal decomposition into joint harmonics and quadratic-invariant multiples, and K_{p,q} × K_{r,s}-invariance of the joint-harmonic subspace. (3 declarations; Kashiwara & Vergne 1978)
- *theorem, close match* — Dual-pair stability of joint harmonics and quadratic invariants in the oscillator representation. (1 declaration; Howe 1989)

**Sources**: [Kashiwara & Vergne 1978](https://doi.org/10.1007/bf01389900), *On the Segal-Shale-Weil representations and harmonic polynomials*; [Howe 1989](https://doi.org/10.1090/s0894-0347-1989-0985172-6), *Transcending Classical Invariant Theory*; [Howe & Tan 1992](https://doi.org/10.1007/978-1-4613-9200-2), *Non-Abelian Harmonic Analysis*


### Bargmann–Fock Realization for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.OscillatorDualPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/OscillatorDualPair.lean) · 50 public theorems · 30 definitions · 1,491 lines

This module constructs the algebraic Bargmann–Fock oscillator realization of the reductive dual pair $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ inside `WeylAlgebra ℂ (ModeIndex p q r s)` and on the canonical Fischer–Fock space `MvPolynomial.FischerSpace (ModeIndex p q r s) ℂ` under standard Lean axioms:

1. **Bogoliubov mode-swap equivalence, Weyl adjoint, and Fischer–Fock representation**: `UnitaryHoweDuality.ModeIndex`, `UnitaryHoweDuality.modeIsPositive`, `UnitaryHoweDuality.bogoliubovDualPairEquiv`, the conjugate-linear Weyl adjoint `UnitaryHoweDuality.weylAdjoint`, the faithful representation `UnitaryHoweDuality.fockRep` on `MvPolynomial.FischerSpace`, and `UnitaryHoweDuality.fockUnitaryEquiv`.
2. **Commuting dual-pair Lie homomorphisms and Hermiticity**: `UnitaryHoweDuality.weilLieHomPQ` and `UnitaryHoweDuality.weilLieHomRS`, explicit block matrix unit formulas, mutual commutativity `UnitaryHoweDuality.commute_weilLieHomPQ_weilLieHomRS`, and contravariant Hermiticity with respect to `UnitaryHoweDuality.sigConjLieInvolution` (`UnitaryHoweDuality.weilLieHomPQ_sigConjLieInvolution`, `UnitaryHoweDuality.inner_fockRep_weilLieHomPQ_contravariant`).
3. **Central and Capelli–Casimir identity**: equality of central elements `UnitaryHoweDuality.centralPQ_eq_centralRS` and the exact quadratic Casimir difference `UnitaryHoweDuality.casimirPQ_sub_casimirRS`: $\Omega_{\mathrm{PQ}} - \Omega_{\mathrm{RS}} = \frac{(p + q)(r + s)((r + s) - (p + q))}{4} \cdot 1$.
4. **Compact unitary group action**: the unitary Fock action `UnitaryHoweDuality.compactDualPairFockAction` of $(\mathrm{U}(p) \times \mathrm{U}(q)) \times (\mathrm{U}(r) \times \mathrm{U}(s))$ preserving particle-number sectors `UnitaryHoweDuality.particleSector`.

**Main declarations**

- `UnitaryHoweDuality.ModeIndex`, `UnitaryHoweDuality.modeIsPositive`, `UnitaryHoweDuality.bogoliubovDualPairEquiv`, `UnitaryHoweDuality.weylAdjoint`, `UnitaryHoweDuality.fockRep`, `UnitaryHoweDuality.fockUnitaryEquiv`, `UnitaryHoweDuality.totalNumberOp`, `UnitaryHoweDuality.particleSector`.
- `UnitaryHoweDuality.weilLieHomPQ`, `UnitaryHoweDuality.weilLieHomRS`, `UnitaryHoweDuality.commute_weilLieHomPQ_weilLieHomRS`, `UnitaryHoweDuality.weilLieHomPQ_sigConjLieInvolution`, `UnitaryHoweDuality.weilLieHomRS_sigConjLieInvolution`, `UnitaryHoweDuality.inner_fockRep_weilLieHomPQ_contravariant`, `UnitaryHoweDuality.inner_fockRep_weilLieHomRS_contravariant`.
- `UnitaryHoweDuality.centralPQ`, `UnitaryHoweDuality.centralRS`, `UnitaryHoweDuality.centralPQ_eq_centralRS`, `UnitaryHoweDuality.casimirPQ`, `UnitaryHoweDuality.casimirRS`, `UnitaryHoweDuality.casimirPQ_sub_casimirRS`.
- `UnitaryHoweDuality.compactDualPairMatrix`, `UnitaryHoweDuality.compactDualPairFockAction`.
- `UnitaryHoweDuality.witness_oscillator_casimir_u21_u10`.

**Literature-linked results**

- *theorem, exact match* — Mutual commutativity and skew-Hermiticity of the dual-pair Lie actions on Fock space and the Capelli–Casimir identity relating the quadratic Casimirs of 𝔤𝔩_{p+q} and 𝔤𝔩_{r+s}. (4 declarations; Howe 1989)

**Sources**: [Howe 1989](https://doi.org/10.1090/s0002-9947-1989-0986027-x), *Remarks on Classical Invariant Theory*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Siegel Induced Sections, $K$-Types, and Higher-Rank Archimedean Doubling Integrals

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.SiegelInducedSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/SiegelInducedSection.lean) · 17 public theorems · 7 definitions · 1,297 lines

Flags: 1 formalization caveat

This module develops the archimedean Siegel parabolic induced representations of $\mathrm{U}_{\mathrm{hyp}}(n, n; \mathbb{C})$ ($n = p + q$), their scalar $(a, b)$-type sections on the maximal compact subgroup $K_n \simeq \mathrm{U}(n) \times \mathrm{U}(n)$, and the higher-rank doubling zeta integral pairing over the contractive matrix ball $I_{p, q}$:

1. **Siegel parabolic subgroup and induced space**: `ArchimedeanDoubling.siegelParabolicSubgroup`, `ArchimedeanDoubling.siegelInducedChar`, and `ArchimedeanDoubling.SiegelInducedSpace`, establishing multiplicativity of the parabolic character `siegelInducedChar_mul`.
2. **Continuous $(a, b)$-type Siegel sections**: `ArchimedeanDoubling.siegelSectionNormSq` (proving strict positivity everywhere via positive definiteness of $g_{22} g_{22}^* + g_{21} g_{21}^*$), `ArchimedeanDoubling.siegelScalarKTypeSection`, continuity (`siegelScalarKTypeSection_continuous`), membership in `SiegelInducedSpace n (a + b) s`, and right $K_n$-equivariance `siegelScalarKTypeSection_right_compact` with character $(\det u_1)^a (\det u_2)^b$.
3. **Higher-rank doubling pairing and Godement normalization**: `ArchimedeanDoubling.holomorphicDiscreteMatrixCoeff`, `ArchimedeanDoubling.doublingBallZetaIntegral`, the exact pairing identity `doubling_pairing_eq_rectGenericNorm_cpow` equating the product of the scalar holomorphic discrete-series coefficient and the $(-m, l - m)$-type Siegel section on $(g_1, 1)$ to $\det(1 - Z Z^*)^{s + (l + p + q)/2}$, Hua ratio evaluation `doublingBallZetaIntegral_eq_huaGammaRatio`, explicit Pochhammer polynomial cancellation of `doublingBallZetaIntegral * siegelGodementFactor / doublingNormalizingFactor`, half-plane nonvanishing `doublingBallZetaIntegral_mul_godement_div_normalizing_ne_zero`, and a non-compact rank-$(2, 1)$ witness.

**Public declarations** (extracted from source; the module docstring lists none)

`siegelParabolicSubgroup`, `mem_siegelParabolicSubgroup_iff`, `siegelInducedChar`, `siegelInducedChar_def`, `siegelInducedChar_mul`, `SiegelInducedSpace`, `mem_SiegelInducedSpace_iff`, `siegelSectionNormSq`, `siegelSectionNormSq_def`, `siegelSectionNormSq_pos`, `siegelScalarKTypeSection`, `siegelScalarKTypeSection_def`, `siegelScalarKTypeSection_continuous`, `siegelScalarKTypeSection_mem_SiegelInducedSpace`, `siegelScalarKTypeSection_right_compact`, `holomorphicDiscreteMatrixCoeff`, `holomorphicDiscreteMatrixCoeff_def`, `doublingBallZetaIntegral`, `doublingBallZetaIntegral_def`, `doubling_pairing_eq_rectGenericNorm_cpow`, `doublingBallZetaIntegral_eq_huaGammaRatio`, `doublingBallZetaIntegral_mul_godement_div_normalizing`, `doublingBallZetaIntegral_mul_godement_div_normalizing_ne_zero`, `witness_doubling_siegel_ktype_pairing`

**Literature-linked results**

- *theorem, close match* — Closed-form Hua Gamma-ratio evaluation and Godement-normalized nonvanishing of higher-rank archimedean doubling zeta integrals against scalar K-type Siegel sections. (4 declarations; Lapid & Rallis 2005)

**Sources**: [Harris, Kudla & Sweet 1996](https://doi.org/10.1090/s0894-0347-96-00198-1), *Theta dichotomy for unitary groups*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*


### Bi-Partition Lowest $K$-Type Bijection for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.SignedWeightBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/SignedWeightBijection.lean) · 39 public theorems · 18 definitions · 700 lines

This module constructs the algebraic bi-partition combinatorics of lowest $K$-types in the $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ Howe correspondence under standard Lean axioms:

1. **Signed Young-diagram decomposition**: splitting any `TauCeti.DominantWeight n` into disjoint positive and negative Young diagrams `posPart` and `negPart`, with full reconstruction `compositeWeight`.
2. **Admissible weights and Howe duality bijection**: the structure `AdmissibleKWeights p q r s` encoding `k₁ + l₁ ≤ r` and `k₂ + l₂ ≤ s`, and the involutive bijection `howeLowestKTypeEquiv : AdmissibleKWeights p q r s ≃ AdmissibleKWeights r s p q`.
3. **Shifted weights and exact Casimir matching**: shifted highest weights `howeWeightPQPos`, `howeWeightPQNeg`, `howeWeightRSPos`, `howeWeightRSNeg`, exact central eigenvalue matching `sum_howeWeightPQ_eq_sum_howeWeightRS`, and the quadratic Casimir transition formula `howeCasimirPQ_sub_howeCasimirRS_eq`.

**Main declarations**

- `UnitaryHoweDuality.posPart`, `UnitaryHoweDuality.negPart`, `UnitaryHoweDuality.compositeWeight`.
- `UnitaryHoweDuality.AdmissibleKWeights`, `UnitaryHoweDuality.howeLowestKTypeEquiv`.
- `UnitaryHoweDuality.howeWeightPQPos`, `UnitaryHoweDuality.howeWeightPQNeg`, `UnitaryHoweDuality.howeWeightRSPos`, `UnitaryHoweDuality.howeWeightRSNeg`.
- `UnitaryHoweDuality.sum_howeWeightPQ_eq_sum_howeWeightRS`, `UnitaryHoweDuality.howeCasimirPQ_sub_howeCasimirRS_eq`.
- `UnitaryHoweDuality.witness_bipartition_ktype_u21_u11`.

**Literature-linked results**

- *theorem, exact match* — Bijection of admissible lowest K-types and exact central/quadratic Casimir eigenvalue transition formula across the unitary Howe correspondence. (4 declarations; Paul 1998)

**Sources**: [Paul 1998](https://doi.org/10.1006/jfan.1998.3330), *Howe Correspondence for Real Unitary Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Lowest $K$-Type Howe Duality for $(\mathrm{U}(p, q), \mathrm{U}(r, s))$

`PaperLib.RepresentationTheory.ArchimedeanDoublingHoweKType.UnitaryHoweDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArchimedeanDoublingHoweKType/UnitaryHoweDuality.lean) · 30 public theorems · 17 definitions · 1,493 lines

This module constructs the explicit joint-harmonic highest-weight vectors and compact Casimir identities for the reductive dual pair $(\mathrm{U}(p, q), \mathrm{U}(r, s))$ on `MvPolynomial.FischerSpace (ModeIndex p q r s) ℂ` under standard Lean axioms:

1. **Explicit joint-harmonic highest-weight vector**: the minor-product polynomial `howeHighestWeightPoly` built from `blockMinor`, proved nonzero, homogeneous of exact particle degree, annihilated by all four contraction Laplacians (`jointHarmonicsSubmodule`), and a simultaneous `TauCeti.IsGlHighestWeightVector` for all four compact factors $\mathfrak{gl}_p$, $\mathfrak{gl}_q$, $\mathfrak{gl}_r$, $\mathfrak{gl}_s$ with explicit `TauCeti.glCasimir` eigenvalues.
2. **Non-vacuity witnesses**: explicit verification on $(\mathrm{U}(2, 0), \mathrm{U}(1, 1))$ and $(\mathrm{U}(2, 1), \mathrm{U}(2, 1))$.

**Main declarations**

- `UnitaryHoweDuality.blockMinor`, `UnitaryHoweDuality.howeHighestWeightPoly`, `UnitaryHoweDuality.howeHighestWeightPoly_ne_zero`, `UnitaryHoweDuality.howeHighestWeightPoly_mem_particleSector`, `UnitaryHoweDuality.howeHighestWeightPoly_mem_jointHarmonicsSubmodule`.
- `UnitaryHoweDuality.weilPQPosLieHom`, `UnitaryHoweDuality.weilPQNegLieHom`, `UnitaryHoweDuality.weilRSPosLieHom`, `UnitaryHoweDuality.weilRSNegLieHom`.
- `UnitaryHoweDuality.isGlHighestWeightVector_howeHighestWeightPoly_pqPos`, `UnitaryHoweDuality.isGlHighestWeightVector_howeHighestWeightPoly_pqNeg`, `UnitaryHoweDuality.isGlHighestWeightVector_howeHighestWeightPoly_rsPos`, `UnitaryHoweDuality.isGlHighestWeightVector_howeHighestWeightPoly_rsNeg`.
- `UnitaryHoweDuality.howeCasimirPQPos_eigenvalue`, `UnitaryHoweDuality.howeCasimirPQNeg_eigenvalue`, `UnitaryHoweDuality.howeCasimirRSPos_eigenvalue`, `UnitaryHoweDuality.howeCasimirRSNeg_eigenvalue`.

**Literature-linked results**

- *theorem, exact match* — Joint harmonicity, nonvanishing, simultaneous highest-weight property, and explicit compact Casimir eigenvalues of determinantal minor-product polynomials on Bargmann–Fock space. (5 declarations; Kashiwara & Vergne 1978)

**Sources**: [Kashiwara & Vergne 1978](https://doi.org/10.1007/bf01389900), *On the Segal-Shale-Weil representations and harmonic polynomials*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


