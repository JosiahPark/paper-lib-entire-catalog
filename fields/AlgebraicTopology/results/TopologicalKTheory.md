# Topological K Theory

Area `PaperLib.AlgebraicTopology.TopologicalKTheory` of DeepMind's PaperLib: 9 modules, 442 public theorems, 146 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Topological Complex $K$-Theory of Finite-Rank Vector Bundles |
| `BimonoidalSmallModel` | 11 | Two-Categorical Operations, Small-Model Conjugation, and Grothendieck-Ring Sharpness |
| `CyclicGysin/Basic` | 95 | Connective $K$-Theory Gysin Resolutions of Cyclic $p$-Groups: Core Modules and Künneth Bridge |
| `CyclicGysin/DualCriterion` | 28 | Connective $K$-Theory Gysin Resolutions: Dual Annihilation Criterion and Homogeneous Degree Pieces |
| `QuadricOdd` | 50 | Odd-Dimensional Quadric $K$-Theory Ring Model and $m = 3$ Künneth Isomorphism |
| `QuadricRing` | 51 | The Topological $K$-Theory Ring of a Smooth Complex Quadric |
| `TopologicalFieldTheory/FiniteFieldExample` | 38 | Finite-Field Group-Algebra Frobenius Coalgebras and Sphere-Counting 2D TQFTs |
| `TwistedKroneckerInterop/RelativeKroneckerBridge` | 88 | Relative Twisted Cohomology, Direct Cochains, and Singular Kronecker Duality Bridge |
| `VectRig` | 23 | Commutative Rig of Finite-Rank Vector Bundle Isomorphism Classes |

### Topological Complex $K$-Theory of Finite-Rank Vector Bundles

`PaperLib.AlgebraicTopology.TopologicalKTheory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/Basic.lean) · 58 public theorems · 23 definitions · 1,044 lines

This module constructs the topological complex Grothendieck ring `PaperLib.TopKZero B` of a topological space `B` as the split Grothendieck ring `TauCeti.SplitK0 (FiniteRankBundleCore ℂ B)`, together with its rank augmentation over nonempty bases (and vanishing of $K^0(\varnothing)$ over empty bases), contravariant pullback functoriality, dual involution, line-bundle invertibility, stable triviality criterion over compact normal bases, abstract first Chern class parity calculus, and concrete line-bundle and dual-number models over complex projective spaces `TauCeti.ComplexProjectiveSpace n`.

**Main declarations**

- `PaperLib.instEssentiallySmallFiniteRankBundleCore`: essential smallness of `FiniteRankBundleCore 𝕜 B` in universe `max u v`.
- `PaperLib.FiniteRankBundleCore.pullback_tensorObj`, `PaperLib.FiniteRankBundleCore.dualTensorIso`, `PaperLib.FiniteRankBundleCore.tensorDualIsoTrivialOfRankEqOne`: bundle-level pullback/duality tensor compatibilities and rank-one evaluation pairing.
- `PaperLib.TopKZero`, `PaperLib.TopKZero.of`, `PaperLib.TopKZero.rankHom`, `PaperLib.TopKZero.pullbackHom`, `PaperLib.TopKZero.dualHom`, `PaperLib.TopKZero.nontrivial_topKZero_iff`: topological complex $K^0(B)$ ring, class map, rank augmentation, contravariant pullback, dual involution, and empty/nonempty dichotomy.
- `PaperLib.FiniteRankBundleCore.IsStablyTrivial`, `PaperLib.TopKZero.isStablyTrivial_iff_of_eq_natCast`: stable triviality and its $K^0$-ring characterization over compact normal spaces.
- `PaperLib.IsFirstChernHom`, `PaperLib.IsFirstChernHom.two_dvd_of_one_add_mul_eq`, `PaperLib.IsFirstChernHom.two_dvd_of_eq_dual_mul`: axiomatic first Chern class derivation calculus and parity extraction theorems.
- `PaperLib.ComplexProjectiveSpace.tautologicalLineCore`, `PaperLib.ComplexProjectiveSpace.hyperplaneLineCore`, `PaperLib.instIsFirstChernHomDualNumber`, `PaperLib.not_isFirstChernHom_idDual`: canonical rank-one bundle cores over $\mathbb{CP}^n$ and dual-number Chern class model.

**Literature-linked results**

- *theorem, exact match* — Topological complex Grothendieck ring TopKZero B, rank/pullback/dualization ring homomorphisms, stable triviality, and canonical CP^n line bundles. (8 declarations; Karoubi 1978; Husemöller 1994)
- *theorem, exact match* — Whitney-sum/tensor ring laws in TopKZero B, involutivity of duality, duality between tautological and hyperplane bundles on CP^n, and nontriviality of O(-1) for n >= 1. (6 declarations; Karoubi 1978; Husemöller 1994; Atiyah 1966)

**Sources**: [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Switzer 2002](https://doi.org/10.1007/978-3-642-61923-6_12), *Vector Bundles and K-Theory*; [Atiyah 1966](https://doi.org/10.1093/qmath/17.1.367), *K-Theory and Reality*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*


### Two-Categorical Operations, Small-Model Conjugation, and Grothendieck-Ring Sharpness

`PaperLib.AlgebraicTopology.TopologicalKTheory.BimonoidalSmallModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/BimonoidalSmallModel.lean) · 11 public theorems · 7 definitions · 391 lines

This module develops standalone 2-categorical operations on symmetric bimonoidal natural isomorphisms, small-model transport and conjugation for essentially small tight symmetric bimonoidal categories, underlying spectrum maps of commutative symmetric ring spectra, and uniqueness and sharpness theorems for `K_0(Core FintypeCat)` and the initial symmetric spectrum.

**Main definitions**

- `PaperLib.CategoryTheory.SymmBimonoidalNatIso.leftUnitor`, `rightUnitor`, `associator`, `whiskerLeft`, `whiskerRight`: 2-categorical unitors, associator, and whiskering on symmetric bimonoidal natural isomorphisms.
- `PaperLib.BimonoidalKTheory.commMonHom`: underlying morphism of symmetric spectra for a morphism in `CommMon PaperLib.SymmetricSpectrumUniv.{w}`.
- `PaperLib.BimonoidalKTheory.instSymmBimonoidalCategorySmallModel`, `PaperLib.BimonoidalKTheory.instIsGroupoidSmallModel`, `PaperLib.BimonoidalKTheory.smallModelConjugate`: small-model transport of tight symmetric bimonoidal categories, groupoids, and strong symmetric bimonoidal functors.

**Main results**

- `PaperLib.BimonoidalKTheory.unique_ring_mul_extending_add_fintypeCore`: uniqueness of the ring multiplication on `GrothendieckRing.{w} (Core FintypeCat.{w})` extending its addition.
- `PaperLib.BimonoidalKTheory.not_isGroupoid_fintypeCat`: sharpness witness showing `FintypeCat.{w}` is not a groupoid.
- `PaperLib.BimonoidalKTheory.isEmpty_ringEquiv_initial_fintypeCore`: no multiplication structure on `(⊥_ PaperLib.SymmetricSpectrumUniv.{w}).stablePiZero` yields a ring equivalence with `GrothendieckRing.{w} (Core FintypeCat.{w})`.

**Literature-linked results**

- *theorem, close match* — Two-categorical coherence operations on symmetric bimonoidal natural isomorphisms and small-model conjugation of strong symmetric bimonoidal functors. (6 declarations; Johnson & Yau 2024)
- *theorem, close match* — Uniqueness of the ring multiplication on `K₀(FinSet≃)`, non-groupoid witness `FintypeCat`, and non-existence of a ring equivalence from `π₀ˢᵗ(⊥)` to `K₀(FinSet≃)`. (3 declarations; Elmendorf & Mandell 2006; Hovey, Shipley & Smith 1999)

**Sources**: [Elmendorf & Mandell 2006](https://doi.org/10.1016/j.aim.2005.07.007), *Rings, modules, and algebras in infinite loop space theory*; [Johnson & Yau 2024](https://doi.org/10.1090/surv/285), *Bimonoidal Categories, En-Monoidal Categories, and Algebraic K-Theory*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Connective $K$-Theory Gysin Resolutions of Cyclic $p$-Groups: Core Modules and Künneth Bridge

`PaperLib.AlgebraicTopology.TopologicalKTheory.CyclicGysin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/CyclicGysin/Basic.lean) · 95 public theorems · 26 definitions · 847 lines

Flags: 2 formalization caveats

Reusable algebraic infrastructure for the two-term connective complex $K$-theory Gysin resolutions of $B\mathbb{Z}_{p^n}$ over $ku_* = R_0[v]$ (`Polynomial R₀`, Bott element `Polynomial.X`):

1. Free module $F = \bigoplus_{i \ge 1} ku_* \alpha_i$, shifts `rawShift`/`vShift`, and polynomial actions `polyOpR`/`polyOp` with injectivity criteria.
2. Gysin differential $\partial_n$, cyclic module `kuCyclic`, quotient shifts/polynomial actions, truncated unit inversion `truncInvPoly`, and Eisenstein $p$-power inversion at $n = 2$.
3. Tensor module `kuTensor`, bracket generators `[a, b]`, differential `tensorDiff`, Smith morphisms `smithMap`, cokernel/`Tor₁` Künneth bridge, annihilators, and `kuSmash`.
4. Unconditional $p$-power torsion bounds over any `CommRing R₀`: $p^{n+k} e_{b,n} = 0$.

**Main declarations**

- `PaperLib.AlgebraicTopology.CyclicGysin.kuCoeff`, `PaperLib.AlgebraicTopology.CyclicGysin.kuFree`, `PaperLib.AlgebraicTopology.CyclicGysin.kuGen`, `PaperLib.AlgebraicTopology.CyclicGysin.rawShift`, `PaperLib.AlgebraicTopology.CyclicGysin.vShift`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOpR`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOp`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOpR_injective`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOp_injective`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDiff`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDiff_kuGen`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDiff_injective`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDiff_injective_atPrime`, `PaperLib.AlgebraicTopology.CyclicGysin.kuCyclic`, `PaperLib.AlgebraicTopology.CyclicGysin.kuCyclicGen`, `PaperLib.AlgebraicTopology.CyclicGysin.kuToral`, `PaperLib.AlgebraicTopology.CyclicGysin.rawShiftQuot`, `PaperLib.AlgebraicTopology.CyclicGysin.vShiftQuot`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOpQuotR`, `PaperLib.AlgebraicTopology.CyclicGysin.polyOpQuot`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDiff_quot_eq_zero`, `PaperLib.AlgebraicTopology.CyclicGysin.shiftedBinomPoly_quot_eq_zero_of_le`, `PaperLib.AlgebraicTopology.CyclicGysin.cyclotomic_prod_quot_eq_zero`, `PaperLib.AlgebraicTopology.CyclicGysin.gysin_relation_kuCyclic`, `PaperLib.AlgebraicTopology.CyclicGysin.truncInvPoly`, `PaperLib.AlgebraicTopology.CyclicGysin.prime_smul_shiftedCyclo_one_eq_neg_truncInv`, `PaperLib.AlgebraicTopology.CyclicGysin.prime_pow_smul_shiftedCyclo_one_eq`, `PaperLib.AlgebraicTopology.CyclicGysin.kuTensor`, `PaperLib.AlgebraicTopology.CyclicGysin.bracket`, `PaperLib.AlgebraicTopology.CyclicGysin.tensorDiff`, `PaperLib.AlgebraicTopology.CyclicGysin.tensorDiff_bracket`, `PaperLib.AlgebraicTopology.CyclicGysin.vShiftLeft`, `PaperLib.AlgebraicTopology.CyclicGysin.vShiftRight`, `PaperLib.AlgebraicTopology.CyclicGysin.smithMap`, `PaperLib.AlgebraicTopology.CyclicGysin.kuTensorCokerEquiv`, `PaperLib.AlgebraicTopology.CyclicGysin.kuTensorKerIsoTorOne`, `PaperLib.AlgebraicTopology.CyclicGysin.isZero_kuCyclic_tor_add_two`, `PaperLib.AlgebraicTopology.CyclicGysin.mem_torsionOf_toral_iff`, `PaperLib.AlgebraicTopology.CyclicGysin.torsionOf_toral_eq_coker`, `PaperLib.AlgebraicTopology.CyclicGysin.kuSmash`, `PaperLib.AlgebraicTopology.CyclicGysin.kunnethInl`, `PaperLib.AlgebraicTopology.CyclicGysin.kunnethShortComplex_shortExact`, `PaperLib.AlgebraicTopology.CyclicGysin.torsionOf_kunnethInl_toral`, `PaperLib.AlgebraicTopology.CyclicGysin.prime_pow_add_smul_kuCyclicGen_eq_zero`, `PaperLib.AlgebraicTopology.CyclicGysin.prime_pow_smul_kuCyclicGen_eq_zero`, `PaperLib.AlgebraicTopology.CyclicGysin.prime_pow_add_smul_bracket_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Injectivity of the Gysin differential, vanishing of higher Tor_{≥ 2}, short exactness of the Künneth sequence, and p-power torsion bounds on ku_*(Bℤ_{p^n}). (6 declarations; Bruner & Greenlees 2010; Atiyah 1961; Quillen 1971; Weibel 1994)

**Sources**: [Bruner & Greenlees 2010](https://doi.org/10.1090/surv/169), *Connective Real K-Theory of Finite Groups*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Quillen 1971](https://doi.org/10.1016/0001-8708(71)90041-7), *Elementary proofs of some results of cobordism theory using Steenrod operations*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Atiyah 1961](https://doi.org/10.1007/bf02698718), *Characters and cohomology of finite groups*


### Connective $K$-Theory Gysin Resolutions: Dual Annihilation Criterion and Homogeneous Degree Pieces

`PaperLib.AlgebraicTopology.TopologicalKTheory.CyclicGysin.DualCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/CyclicGysin/DualCriterion.lean) · 28 public theorems · 14 definitions · 890 lines

Companion module to `PaperLib.AlgebraicTopology.TopologicalKTheory.CyclicGysin.Basic`, establishing:

1. Dual polynomial annihilation criterion (`IsPIntegral`, `pIntSubring`, `atPrimeToRat`, `dualPolyMap`, `dualEval`, `dualQuotHom`, `not_mem_range_tensorDiff_of_dualPoly`, `not_mem_range_tensorDiff_of_dualPoly_shifted`).
2. Homogeneous degree-$N$ submodules (`kuCyclicDeg`, `gysinDegMap`, `kuTensorDeg`, `tensorDiffDeg`), finiteness, exact cardinalities $(p^n)^N$ and $(p^n)^{\binom{N}{2}}$, and general nontriviality results for arbitrary prime $p$ and $1 \le n$.

**Main declarations**

- `PaperLib.AlgebraicTopology.CyclicGysin.IsPIntegral`, `PaperLib.AlgebraicTopology.CyclicGysin.pIntSubring`, `PaperLib.AlgebraicTopology.CyclicGysin.atPrimeToRat`, `PaperLib.AlgebraicTopology.CyclicGysin.isPIntegral_iff_mem_range_atPrimeToRat`, `PaperLib.AlgebraicTopology.CyclicGysin.dualPolyMap`, `PaperLib.AlgebraicTopology.CyclicGysin.dualEval`, `PaperLib.AlgebraicTopology.CyclicGysin.dualQuotHom`, `PaperLib.AlgebraicTopology.CyclicGysin.isPIntegral_dualEval_of_mem_range_tensorDiff`, `PaperLib.AlgebraicTopology.CyclicGysin.not_mem_range_tensorDiff_of_dualPoly_shifted`, `PaperLib.AlgebraicTopology.CyclicGysin.not_mem_range_tensorDiff_of_dualPoly`, `PaperLib.AlgebraicTopology.CyclicGysin.embedDegFree`, `PaperLib.AlgebraicTopology.CyclicGysin.projDegFree`, `PaperLib.AlgebraicTopology.CyclicGysin.gysinDegMap`, `PaperLib.AlgebraicTopology.CyclicGysin.kuCyclicDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.kuCyclicDegEquiv`, `PaperLib.AlgebraicTopology.CyclicGysin.finite_and_natCard_kuCyclicDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.finite_kuCyclicDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.natCard_kuCyclicDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.kuTensorDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.tensorDiff_mem_kuTensorDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.tensorDiffDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.kuTensorDegEquiv`, `PaperLib.AlgebraicTopology.CyclicGysin.finite_kuTensorDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.natCard_kuTensorDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.nontrivial_kuCyclicDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.nontrivial_kuCyclic`, `PaperLib.AlgebraicTopology.CyclicGysin.nontrivial_kuTensorDeg`, `PaperLib.AlgebraicTopology.CyclicGysin.nontrivial_kuTensor`.

**Literature-linked results**

- *theorem, close match* — Dual p-integrality obstruction criterion for tensor boundaries and exact homogeneous cardinalities (p^n)^N and (p^n)^{N choose 2}. (4 declarations; Bruner & Greenlees 2010; Atiyah 1961)

**Sources**: [Bruner & Greenlees 2010](https://doi.org/10.1090/surv/169), *Connective Real K-Theory of Finite Groups*; [Atiyah 1961](https://doi.org/10.1007/bf02698718), *Characters and cohomology of finite groups*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*


### Odd-Dimensional Quadric $K$-Theory Ring Model and $m = 3$ Künneth Isomorphism

`PaperLib.AlgebraicTopology.TopologicalKTheory.QuadricOdd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/QuadricOdd.lean) · 50 public theorems · 17 definitions · 1,409 lines

This module constructs the canonical integral $K$-theory ring `TauCeti.OddQuadricKRing k` of a $2k$-dimensional smooth complex quadric ($m = 2k + 1$, $k \ge 1$), proves that it satisfies `TauCeti.IsOddQuadricKBasis`, establishes the canonical rank homomorphism `TauCeti.oddQuadricRankHom` forcing $\mathrm{rk}(X^+) = \mathrm{rk}(X^-) = 2^{(m-3)/2}$ (contrasting with the misprint $2^{(m-1)/2}$ in Nash, Appendix A), proves unified non-vacuity `TauCeti.exists_hasQuadricKRingStructure` for all $m \ge 3$, and constructs the explicit Künneth ring isomorphism `TauCeti.oddQuadricKRingOneEquivKunneth` between `OddQuadricKRing 1` and $\mathbb{Z}[u_1, u_2]/(u_1^2, u_2^2) \simeq K^0(\mathbb{CP}^1 \times \mathbb{CP}^1)$.

**Main declarations**

- `TauCeti.OddQuadricRatAlg`, `TauCeti.OddQuadricKRing`, `TauCeti.oddQuadricL`, `TauCeti.oddQuadricXPlus`, `TauCeti.oddQuadricXMinus`: rational ambient algebra and canonical integral subring model for $m = 2k + 1$ ($k \ge 1$).
- `TauCeti.isOddQuadricKBasis_oddQuadricKRing`, `TauCeti.oddQuadricRankHom`, `TauCeti.IsOddQuadricKBasis.map_eq_two_pow_of_ringHom`: integral basis verification and rank rigidity $\mathrm{rk}(X^\pm) = 2^{(m-3)/2} \ne 2^{(m-1)/2}$.
- `TauCeti.exists_hasQuadricKRingStructure`: unified positive non-vacuity witness of `HasQuadricKRingStructure m R h` for all $m \ge 3$.
- `TauCeti.KunnethCP1ProdRing`, `TauCeti.kunnethU1`, `TauCeti.kunnethU2`, `TauCeti.oddQuadricKRingOneEquivKunneth`: Künneth ring isomorphism for $m = 3$ ($Q^2 \simeq \mathbb{CP}^1 \times \mathbb{CP}^1$).

**Literature-linked results**

- *theorem, exact match* — Integral K-theory ring model OddQuadricKRing k for even-dimensional smooth complex quadrics with spinor classes X_+, X_- and k = 1 isomorphism to K^0(CP^1 × CP^1). (7 declarations; Swan 1985; Kapranov 1988)
- *theorem, exact match* — Spinor basis characterization, rank 2^k of spinor bundles, and Segre isomorphism K^0(Q_2) ≃ Z[u_1, u_2]/(u_1^2, u_2^2). (7 declarations; Swan 1985; Atiyah, Bott & Shapiro 1964; Karoubi 1978)

**Sources**: [Swan 1985](https://doi.org/10.2307/1971371), *K-Theory of Quadric Hypersurfaces*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*; [Kapranov 1988](https://doi.org/10.1007/bf01393744), *On the derived categories of coherent sheaves on some homogeneous spaces*; [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*


### The Topological $K$-Theory Ring of a Smooth Complex Quadric

`PaperLib.AlgebraicTopology.TopologicalKTheory.QuadricRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/QuadricRing.lean) · 51 public theorems · 17 definitions · 1,029 lines

This module develops the (under standard Lean axioms) algebraic theory of the $K$-theory ring of an $(m - 1)$-dimensional smooth complex quadric $F \subset \mathbb{P}^m$ ($m \ge 3$), including its integral basis characterization, equivalence of the spinor relation and alternating polynomial formula, non-zero-divisor and sharp $2$-adic divisibility theorems, canonical integral ring realization and rank homomorphism for even $m = 2k$ ($k \ge 2$), and the $\mathrm{Spin}(m+1)/\mathrm{Spin}^c(m-1)$ exterior-power recurrence elimination lemma. (The odd-dimensional realization $m = 2k + 1$ and the $m = 3$ Künneth isomorphism reside in `PaperLib.AlgebraicTopology.TopologicalKTheory.QuadricOdd`.)

**Main declarations**

- `TauCeti.evenQuadricBasisVec`, `TauCeti.IsEvenQuadricKBasis`, `TauCeti.oddQuadricBasisVec`, `TauCeti.IsOddQuadricKBasis`, `TauCeti.HasQuadricKRingStructure`: intrinsic `Prop` characterizations of the integral $K$-theory ring structure of a smooth complex quadric of dimension $m - 1 \ge 2$.
- `TauCeti.IsEvenQuadricKBasis.basis`, `TauCeti.IsOddQuadricKBasis.basis`, `TauCeti.IsEvenQuadricKBasis.moduleFree`, `TauCeti.IsOddQuadricKBasis.moduleFree`, `TauCeti.IsEvenQuadricKBasis.isTorsionFree`, `TauCeti.IsOddQuadricKBasis.isTorsionFree`, `TauCeti.IsEvenQuadricKBasis.finrank_eq`, `TauCeti.IsOddQuadricKBasis.finrank_eq`: freeness, torsion-freeness, and rank formulas (`m` for even `m`, `m + 1` for odd `m`).
- `TauCeti.two_pow_mul_eq_alt_sum_of_mul_eq`, `TauCeti.mul_eq_of_two_pow_mul_eq_alt_sum`, `TauCeti.IsEvenQuadricKBasis.two_pow_mul_eq_alt_sum`, `TauCeti.IsOddQuadricKBasis.two_pow_mul_add_eq_alt_sum`: equivalence between the spinor multiplication relation and the alternating polynomial expansion.
- `TauCeti.mul_left_eq_zero_of_one_add_mul`, `TauCeti.IsEvenQuadricKBasis.one_add_dvd_intCast_iff`, `TauCeti.IsOddQuadricKBasis.one_add_dvd_intCast_iff`, `TauCeti.HasQuadricKRingStructure.one_add_dvd_intCast_iff`: regularity of $1 + h$ and the sharp $2$-adic divisibility equivalence $(1 + h) \mid l \iff 2^{\lfloor (m+1)/2 \rfloor} \mid l$.
- `TauCeti.EvenQuadricRatAlg`, `TauCeti.EvenQuadricKRing`, `TauCeti.evenQuadricL`, `TauCeti.evenQuadricX`, `TauCeti.isEvenQuadricKBasis_evenQuadricKRing`, `TauCeti.evenQuadricRankHom`: canonical integral model and rank homomorphism for even $m = 2k$ ($k \ge 2$).
- `TauCeti.mem_adjoin_of_spinRecurrence`: $\mathrm{Spin}(m+1)/\mathrm{Spin}^c(m-1)$ exterior-power recurrence elimination lemma.

**Literature-linked results**

- *theorem, exact match* — Integral basis axioms for K^0(Q_{m-1}) (odd and even quadrics) and explicit integral K-theory ring model EvenQuadricKRing k. (7 declarations; Swan 1985; Kapranov 1988)
- *theorem, exact match* — Free Z-rank m / m+1, divisibility criteria in K^0(Q), and algebraic verification of EvenQuadricKRing. (6 declarations; Swan 1985; Atiyah, Bott & Shapiro 1964)

**Sources**: [Swan 1985](https://doi.org/10.2307/1971371), *K-Theory of Quadric Hypersurfaces*; [Kapranov 1988](https://doi.org/10.1007/bf01393744), *On the derived categories of coherent sheaves on some homogeneous spaces*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*


### Finite-Field Group-Algebra Frobenius Coalgebras and Sphere-Counting 2D TQFTs

`PaperLib.AlgebraicTopology.TopologicalKTheory.TopologicalFieldTheory.FiniteFieldExample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/TopologicalFieldTheory/FiniteFieldExample.lean) · 38 public theorems · 5 definitions · 639 lines

This module constructs the scaled Frobenius coalgebra structure on a finite-group algebra `R[G]` for any unit `c ∈ Rˣ` and uses it to study closed two-dimensional topological field theory (2D TQFT) partition functions over finite fields in modular characteristic, proved unconditionally under standard Lean axioms (following Kock, *Frobenius Algebras and 2D Topological Quantum Field Theories*, §§1.4 and 2.2):

- **Multiplicative closed-surface invariants for disconnected surfaces** (`PaperLib.Coalgebra.closedSurfaceMultisetScalar`): extending `Coalgebra.surfaceScalar` multiplicatively over multisets of component genera, with empty-manifold normalization, disjoint-union multiplicativity, pure-sphere power evaluation, and vanishing whenever a Frobenius coalgebra has trivial Euler element and the surface has a component of positive genus.
- **Scaled identity trace and Frobenius coalgebra on `R[G]`** (`PaperLib.MonoidAlgebra.scaledIdentityTrace`, `PaperLib.MonoidAlgebra.scaledFrobeniusCoalgebra`, `PaperLib.MonoidAlgebra.isFrobenius_scaledFrobeniusCoalgebra`, `PaperLib.MonoidAlgebra.isCocomm_scaledFrobeniusCoalgebra`): for any commutative semiring `R`, finite group `G`, and unit `c ∈ Rˣ`, the scaled trace `ε_c(x) = c * x.coeff 1` and comultiplication `Δ_c(x) = ∑ g : G, (x * single g 1) ⊗ₜ[R] single g⁻¹ c⁻¹` form a Frobenius coalgebra (cocommutative when `G` is abelian) whose Euler element is `(|G| * c⁻¹) • 1` and whose closed-surface scalar is `Z_c(Σ_g) = c * (|G| * c⁻¹) ^ g`.
- **Modular vanishing and prime-field sphere separation** (`PaperLib.MonoidAlgebra.eulerElem_scaledFrobeniusCoalgebra_of_card_eq_zero`, `PaperLib.MonoidAlgebra.surfaceScalar_scaledFrobeniusCoalgebra_eq_zero_of_pos`, `PaperLib.MonoidAlgebra.closedSurfaceMultisetScalar_zmod_sphere_injOn`): when `|G| = 0` in `R`, the Euler element vanishes identically, so every surface with a component of genus `≥ 1` evaluates to `0` while `m` disjoint `2`-spheres evaluate to `c ^ m`. Over `𝔽_p[C_p]` with a primitive root `c ∈ 𝔽_pˣ`, this yields a commutative Frobenius algebra distinguishing `1, ..., p - 1` disjoint `2`-spheres and vanishing on every higher-genus surface.
- **Concrete `𝔽₃₁[C₃₁]` TQFT witness and sharpness contrasts** (`PaperLib.MonoidAlgebra.f31CyclicFrobenius_distinguishes_thirty_spheres`, `PaperLib.MonoidAlgebra.f31CyclicFrobenius_unit_fails_to_distinguish_spheres`, `PaperLib.MonoidAlgebra.f31CyclicFrobenius_thirtyOne_spheres_eq_one_sphere`): specializing to `p = 31` and the primitive root `3 ∈ 𝔽₃₁ˣ` of multiplicative order `30`, together with negative contrasts showing that scaling by `c = 1` fails to separate spheres and that `30` is sharp because `3 ^ 31 = 3 ^ 1` in `𝔽₃₁`.

**Main definitions**

- `PaperLib.Coalgebra.closedSurfaceMultisetScalar`: multiplicative closed-surface partition scalar for disconnected oriented surfaces.
- `PaperLib.MonoidAlgebra.scaledIdentityTrace`: scaled identity-coefficient trace on `R[G]`.
- `PaperLib.MonoidAlgebra.scaledFrobeniusComul`, `PaperLib.MonoidAlgebra.scaledFrobeniusCoalgebra`: scaled Frobenius comultiplication and coalgebra structure on a finite-group algebra `R[G]`.
- `PaperLib.MonoidAlgebra.f31PrimitiveRoot`: the primitive root `3 ∈ (ZMod 31)ˣ` of order `30`.

**Main results**

- `PaperLib.Coalgebra.closedSurfaceMultisetScalar_add`, `PaperLib.Coalgebra.closedSurfaceMultisetScalar_replicate_zero`, `PaperLib.Coalgebra.closedSurfaceMultisetScalar_eq_zero_of_exists_pos`: multiplicativity, sphere power evaluation, and vanishing under trivial Euler element.
- `PaperLib.MonoidAlgebra.isSymmetricFrobeniusFunctional_scaledIdentityTrace`, `PaperLib.MonoidAlgebra.not_isFrobeniusFunctional_scaledIdentityTrace_zero`: Frobenius nondegeneracy for units and degeneracy contrast at `c = 0`.
- `PaperLib.MonoidAlgebra.isFrobenius_scaledFrobeniusCoalgebra`, `PaperLib.MonoidAlgebra.isCocomm_scaledFrobeniusCoalgebra`, `PaperLib.MonoidAlgebra.eulerElem_scaledFrobeniusCoalgebra`, `PaperLib.MonoidAlgebra.surfaceScalar_scaledFrobeniusCoalgebra`: scaled Frobenius coalgebra laws and explicit Euler element and surface-scalar formulas.
- `PaperLib.MonoidAlgebra.closedSurfaceMultisetScalar_zmod_sphere_injOn`, `PaperLib.MonoidAlgebra.exists_zmod_cyclicFrobenius_distinguishes_spheres`, `PaperLib.MonoidAlgebra.f31CyclicFrobenius_distinguishes_thirty_spheres`, `PaperLib.MonoidAlgebra.f31CyclicFrobenius_unit_fails_to_distinguish_spheres`, `PaperLib.MonoidAlgebra.f31CyclicFrobenius_thirtyOne_spheres_eq_one_sphere`: prime-field sphere separation, concrete `𝔽₃₁[C₃₁]` Frobenius algebra distinguishing `1, ..., 30` disjoint `2`-spheres while annihilating all surfaces with a component of genus `≥ 1`, and sharpness contrasts.

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Relative Twisted Cohomology, Direct Cochains, and Singular Kronecker Duality Bridge

`PaperLib.AlgebraicTopology.TopologicalKTheory.TwistedKroneckerInterop.RelativeKroneckerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/TwistedKroneckerInterop/RelativeKroneckerBridge.lean) · 88 public theorems · 26 definitions · 1,394 lines

This module unifies absolute and relative singular cohomology with local coefficients (`TauCeti.LocalCoefficientSystem.twistedCochainComplex`, `TauCeti.LocalCoefficientSystem.twistedCohomology`, `TopPair.twistedCochainComplex`, `TopPair.twistedCohomology`), direct local-coefficient singular cochains (`TauCeti.LocalCoefficientSystem.cochains`, `TauCeti.LocalCoefficientSystem.cochainsEval`, `TauCeti.LocalCoefficientSystem.cochainComplex`), and relative singular Kronecker universal coefficient duality (`TopPair.singularKroneckerEquiv`, `TopPair.singularExtToCohomology`, `TopPair.singularKroneckerSection`, `TopPair.singularKroneckerZeroEquiv`) under standard Lean axioms.

**Main declarations**

- `AlgebraicTopology.TwistedKroneckerInterop.relativeEmpty_twistedCohomologyIso`: empty-subspace reduction `P.twistedCohomology L k M n ≅ L.twistedCohomology k M n` when `IsEmpty P.snd`, with coefficient naturality and constant-system compatibility.
- `AlgebraicTopology.TwistedKroneckerInterop.relativeTwistedCohomologyCoefficientIso`, `AlgebraicTopology.TwistedKroneckerInterop.relativeTwistedCohomologyValueδ` (`relativeTwistedCohomologyValueδ_def`), `AlgebraicTopology.TwistedKroneckerInterop.relativeTwistedCohomologyCoeffδ` (`relativeTwistedCohomologyCoeffδ_def`): contravariant relative coefficient isomorphisms, relative twisted Bockstein connecting homomorphisms for projective-fibre local systems, and contravariant local-system connecting homomorphisms for injective value modules.
- `AlgebraicTopology.TwistedKroneckerInterop.directCochainsEval_coboundary_simp`: explicit splitting of direct local-coefficient cochain coboundary evaluation into the parallel-transported zeroth face and the alternating sum of initial-vertex-preserving higher faces.
- `AlgebraicTopology.TwistedKroneckerInterop.twistedKronecker`, `AlgebraicTopology.TwistedKroneckerInterop.relativeTwistedKronecker`, `AlgebraicTopology.TwistedKroneckerInterop.constantCoeff_kroneckerPairing_compat`: absolute and relative twisted Kronecker evaluation pairings and constant-system compatibility with `TopPair.singularKronecker`.
- `AlgebraicTopology.TwistedKroneckerInterop.singularKronecker_extExactSequence`, `AlgebraicTopology.TwistedKroneckerInterop.constantTwisted_singularKronecker_extExactSequence`: the split relative singular universal-coefficient short exact sequence and its transport to constant-coefficient relative twisted cohomology.

**Literature-linked results**

- *theorem, exact match* — Absolute and relative twisted Kronecker pairing homomorphisms and the Universal Coefficient short complex. (5 declarations; Whitehead 1978; Spanier 1981)
- *theorem, exact match* — Universal Coefficient Theorem split exactness connecting Ext^1_Z(H_{n-1}, A), H^n, and Hom_Z(H_n, A) for relative pairs. (5 declarations; Whitehead 1978; Spanier 1981; Hatcher 2002)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Commutative Rig of Finite-Rank Vector Bundle Isomorphism Classes

`PaperLib.AlgebraicTopology.TopologicalKTheory.VectRig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/TopologicalKTheory/VectRig.lean) · 23 public theorems · 11 definitions · 674 lines

This module constructs the commutative semiring (rig) `PaperLib.AlgebraicTopology.VectRig 𝕜 X` of isomorphism classes of point-indexed finite-rank `𝕜`-vector bundles over a topological space `X` for any nontrivially normed field `𝕜`, together with the complex specialization `PaperLib.AlgebraicTopology.ComplexVectRig X = VectRig ℂ X`, the canonical Grothendieck completion homomorphisms into `TauCeti.SplitK0` and `PaperLib.TopKZero`, the rank augmentation over nonempty bases, the rank semiring equivalence over one-point spaces, contravariant pullback functoriality along continuous maps, and empty-space, constant-pullback, and complex projective space witnesses.

**Main declarations**

- `PaperLib.AlgebraicTopology.VectRig`, `PaperLib.AlgebraicTopology.ComplexVectRig`: the type of isomorphism classes of finite-rank `𝕜`-vector bundles over `X` and its complex specialization `VectRig ℂ X`.
- `PaperLib.AlgebraicTopology.VectRig.ofCore`, `PaperLib.AlgebraicTopology.VectRig.ofCore_def`, `PaperLib.AlgebraicTopology.VectRig.ofCore_eq_iff`, `PaperLib.AlgebraicTopology.VectRig.ofCore_congr`, `PaperLib.AlgebraicTopology.VectRig.ofCore_surjective`: quotient map from `FiniteRankBundleCore 𝕜 X` to `VectRig 𝕜 X`, isomorphism characterization, and surjectivity.
- `PaperLib.AlgebraicTopology.VectRig.instZero`, `PaperLib.AlgebraicTopology.VectRig.instOne`, `PaperLib.AlgebraicTopology.VectRig.instAdd`, `PaperLib.AlgebraicTopology.VectRig.instMul`, `PaperLib.AlgebraicTopology.VectRig.instNatCast`, `PaperLib.AlgebraicTopology.VectRig.zero_def`, `PaperLib.AlgebraicTopology.VectRig.one_def`, `PaperLib.AlgebraicTopology.VectRig.ofCore_biprod`, `PaperLib.AlgebraicTopology.VectRig.ofCore_tensorObj`, `PaperLib.AlgebraicTopology.VectRig.ofCore_trivial`, `PaperLib.AlgebraicTopology.VectRig.instCommSemiring`, `PaperLib.AlgebraicTopology.VectRig.ringHom_ext`, `PaperLib.AlgebraicTopology.VectRig.instSubsingleton`: commutative semiring (`CommSemiring`) structure induced by binary biproducts and tensor products, hom extensionality, and empty-base subsingleton instance.
- `PaperLib.AlgebraicTopology.VectRig.toSplitK0`, `PaperLib.AlgebraicTopology.VectRig.toSplitK0_def`, `PaperLib.AlgebraicTopology.VectRig.toSplitK0_ofCore`, `PaperLib.AlgebraicTopology.VectRig.toTopKZero`, `PaperLib.AlgebraicTopology.VectRig.toTopKZero_def`, `PaperLib.AlgebraicTopology.VectRig.toTopKZero_ofCore`: canonical Grothendieck completion semiring homomorphisms into `SplitK0` and `TopKZero`.
- `PaperLib.AlgebraicTopology.VectRig.rankHom`, `PaperLib.AlgebraicTopology.VectRig.rankHom_def`, `PaperLib.AlgebraicTopology.VectRig.rankHom_ofCore`, `PaperLib.AlgebraicTopology.VectRig.instNontrivial`, `PaperLib.AlgebraicTopology.VectRig.bundleCoreIsoTrivialOfUnique`, `PaperLib.AlgebraicTopology.VectRig.rankEquivOfUnique`: rank semiring homomorphism over nonempty bases, nontriviality, triviality over one-point spaces, and the isomorphism `VectRig 𝕜 X ≃+* ℕ` for `Unique X`.
- `PaperLib.AlgebraicTopology.VectRig.pullback`, `PaperLib.AlgebraicTopology.VectRig.pullback_def`, `PaperLib.AlgebraicTopology.VectRig.pullback_ofCore`, `PaperLib.AlgebraicTopology.VectRig.pullback_id`, `PaperLib.AlgebraicTopology.VectRig.pullback_comp`, `PaperLib.AlgebraicTopology.VectRig.rankHom_pullback`, `PaperLib.AlgebraicTopology.VectRig.pullbackConstIso`: contravariant pullback semiring homomorphisms, functoriality, rank preservation, and triviality of constant-map pullbacks.
- `PaperLib.AlgebraicTopology.VectRig.ofCore_tautologicalLineCore_ne_one`, `PaperLib.AlgebraicTopology.VectRig.nontrivial_complexProjectiveSpace`: nontriviality of the tautological line bundle class in `ComplexVectRig (ComplexProjectiveSpace n)` for `n ≥ 1` and nontriviality of `ComplexVectRig (ComplexProjectiveSpace n)` for all `n`.

**Literature-linked results**

- *theorem, exact match* — Commutative rig VectRig k X under Whitney sum and tensor product together with completion to K^0(X), rank homomorphism, and pullback. (5 declarations; Karoubi 1978; Husemöller 1994)
- *theorem, exact match* — Rig homomorphism laws under Whitney sum, tensor product, pullback, and nontriviality of ComplexVectRig over CP^n. (4 declarations; Karoubi 1978; Husemöller 1994)

**Sources**: [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


