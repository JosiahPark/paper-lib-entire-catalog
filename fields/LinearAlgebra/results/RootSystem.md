# Root System

Area `PaperLib.LinearAlgebra.RootSystem` of DeepMind's PaperLib: 42 modules, 2,003 public theorems, 423 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlcoveInterop/AffineAlcoveBridge` | 38 | Affine Weyl Group, Alcove Path, Cartan Kernel, and Kostant Partition Bridges |
| `AlcovePath` | 102 | Weight-Space Alcove Paths and the Affine Coxeter Bijection |
| `AlcovePathYBD` | 26 | Yang–Baxter and Deletion Moves on Weight-Space Alcove Paths |
| `BadPrime` | 134 | Bad-Prime Products, Weyl Group Orders, and Centralizer Bad-Prime Closure |
| `BipartiteSpectral` | 63 | Bipartite Reflection Spectral Geometry and Lexicographic Coweight Filtrations |
| `ConvexRootOrdering` | 39 | Convex Normal Orderings, Circular Normal Orderings, and Bipartite Inversion Shifts |
| `DominantWeightOrder/CosetLattice` | 47 | Dominance Order on Dominant Weights and Coset Lattices |
| `DominantWeightOrder/Covering` | 5 | Stembridge's Covering Theorem for Dominant Integral Weights |
| `DominantWeightOrder/TypeA` | 15 | Covering Relations in Cartan Type `Aₙ` |
| `EndoscopicInvolution` | 24 | Endoscopic Coroot-Kernel Subsystems and Restriction of Root Involutions |
| `EuclideanHarmonic` | 97 | Euclidean Root Systems, Harmonic Root Products, and Weyl-Chamber Barrier Equations |
| `ExceptionalExponents` | 30 | Coxeter Exponents and Exceptional Root-Height Layer Counts |
| `ExponentHeightConjugacy` | 13 | Root-Height Partitions, Exponent Conjugacy, and Macdonald's Product Formula |
| `ExponentialInvariant` | 67 | Exponential Invariants, Bourbaki's Polynomiality Theorem, and Steinberg's Basis |
| `IteratedReflection` | 43 | Iterated Reflections, Pairing Path-Product Sums, and Dual Root Heights |
| `KostantQPartition` | 23 | The $q$-Analog of Kostant's Partition Function and Weight Multiplicity |
| `LeviCharacteristic` | 99 | Levi Characteristic Vectors, Canonical Dominant Representatives, and Classical Closed Subsystems |
| `MinusculeStem` | 17 | Minuscule-Weight Generation of Simply-Laced Weight Lattices and `E₈` Sharpness |
| `NonReduced` | 91 | Indivisible and Unmultipliable Roots and the Non-Reduced Root System `BC_n` |
| `ParabolicWeyl` | 110 | Parabolic Weyl Groups, Kostant Minimal Representatives, and Associate Levi Subsystems |
| `Prod` | 79 | External Orthogonal Direct Sums of Root Pairings, Bases, Cartan Matrices, and Weyl Groups |
| `QuantumBruhat` | 61 | The Quantum Bruhat Graph of a Finite Weyl Group |
| `QuantumBruhatPaths` | 49 | Rank-Two ($A_2$) Paths in the Quantum Bruhat Graph |
| `RestrictedRoot/Base` | 14 | Restricted Simple Bases and Non-Reducedness |
| `RestrictedRoot/Basic` | 83 | Strong Orthogonality, Coroot Lattice Minimality, and Root Involution Objects |
| `RestrictedRoot/Boundary` | 8 | Boundary Simple-Root Sums and Parabolic Weyl Shifts |
| `RestrictedRoot/Coefficients` | 2 | Unit Coefficients of Exceptional Simple Roots in `Θ` and `Θ̄^∨` |
| `RestrictedRoot/Exceptional` | 18 | Weyl-Ascent Negation Criteria, Exceptional Simple Roots, and Satake Characterization |
| `RestrictedRoot/Longest` | 10 | Irreducibility, Highest Restricted Root, and Longest-Element Commutation |
| `RestrictedRoot/Minimality` | 2 | Global Coroot Lattice Minimality for `Θ̄^∨` |
| `RestrictedRoot/Primitivity` | 6 | Adjoint Simple Roots, Orthogonal Subsystems, and Primitivity of `Θ̄^∨` |
| `RestrictedRoot/Satake` | 28 | Split Involutions, Satake Diagram Automorphisms, and Restricted Root Trichotomy |
| `RestrictedRoot/Structure` | 7 | Restricted Root Pairings and Restricted Root Systems |
| `RestrictedRoot/Witnesses` | 37 | Concrete Restricted Root System, Satake, and Coroot Examples |
| `RootStringWeight` | 65 | Root-String Weight Filtrations and Short-Root Chevalley Arithmetic |
| `SolomonPoincare` | 10 | Solomon's Theorem, Poincaré Polynomials of Weyl Groups, and Macdonald's Identity |
| `Subsystem` | 69 | Closed, Additively Closed, and Standard Levi Root Subsystems |
| `ThicknessWeight` | 105 | Thickness Weights and Multiplicative Characters on Euclidean Root Pairings |
| `TitsIndex` | 128 | Tits Indices, Diagram Symmetries, Serre Torsion Primes, and $p$-Special Elimination |
| `TorsionPrime` | 69 | Torsion Primes, Good Springer Exponents, and Rather Good Coefficient Rings |
| `TypeBWeyl` | 25 | Type-$B_{m+1}$ Weyl Group, Hyperoctahedral Action, Weyl Vector, and Weyl Denominator |
| `WeightLattice` | 45 | Weight Lattices, Fundamental Weights, the Connection Index, and Minuscule Weights |

### Affine Weyl Group, Alcove Path, Cartan Kernel, and Kostant Partition Bridges

`PaperLib.LinearAlgebra.RootSystem.AlcoveInterop.AffineAlcoveBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/AlcoveInterop/AffineAlcoveBridge.lean) · 38 public theorems · 5 definitions · 728 lines

This module establishes interoperability bridges connecting `TauCeti`'s affine root system, affine Cartan matrix, affine Weyl group, and dot-alternating Weyl numerator machinery with `PaperLib`'s weight-space alcove paths, iterated root reflections, and `q`-analog Kostant partition polynomials.

**Main declarations**

- `LinearAlgebra.RootSystem.AlcoveInterop.alcoveStepRefl`, `LinearAlgebra.RootSystem.AlcoveInterop.alcoveHyperplaneCrossings`, `LinearAlgebra.RootSystem.AlcoveInterop.alcovePathReflProd`, `LinearAlgebra.RootSystem.AlcoveInterop.alcovePathReflProd_linear_root`, `LinearAlgebra.RootSystem.AlcoveInterop.alcovePath_endAlcove_in_affineWeylGroup`: explicit sequence of affine hyperplane crossings `(γ_t, l_t)` and folded product of affine reflections in `P.flip.affineWeylGroup` transporting an alcove along an alcove walk, whose linear part acts on roots via `RootPairing.listReflect`.
- `LinearAlgebra.RootSystem.AlcoveInterop.affineLength_le_length_hyperplaneCrossings`, `LinearAlgebra.RootSystem.AlcoveInterop.exists_hyperplaneCrossings_walk_eq_affineLength`, and `LinearAlgebra.RootSystem.AlcoveInterop.hyperplaneCrossings_eq_affineLength`: lower bound and attainment of `RootPairing.AffineCoxeter.alcoveLength` by affine hyperplane-crossing walks, and exact equivalence with reducedness for alcove paths to weight-lattice translates.
- `LinearAlgebra.RootSystem.AlcoveInterop.affineCartanLeftKernel`, `LinearAlgebra.RootSystem.AlcoveInterop.affineMarks_nullVector_cartanKernel`: characterization of the left null space of `b.affineCartanMatrix` as the rank-one `ℤ`-submodule spanned by the positive primitive null-root vector `b.affineMarks`.
- `LinearAlgebra.RootSystem.AlcoveInterop.kostantQAlternatingPairing`, `LinearAlgebra.RootSystem.AlcoveInterop.weylAlternating_kostantPartition_formula`: compatibility of `TauCeti.weylNumeratorBasis` and `TauCeti.IsDotAlternating` with `RootPairing.kostantQPartition` and `RootPairing.kostantQMultiplicity` at `q = 1`.

**Sources**: [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Weight-Space Alcove Paths and the Affine Coxeter Bijection

`PaperLib.LinearAlgebra.RootSystem.AlcovePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/AlcovePath.lean) · 102 public theorems · 21 definitions · 1,220 lines

Develops the weight-space geometry of alcoves and alcove paths for a finite reduced irreducible crystallographic root pairing `P : RootPairing ι R M N` with base `b : P.Base` over an Archimedean linearly ordered field `R`, by instantiating `TauCeti` and `AffineCoxeter` on the dual pairing `P.flip` and base `b.flip`.

**Main declarations**

- `RootPairing.AlcovePath.weightAlcove`, `weightAffineWall`, `weightAffineRefl`, `weightAlcoveShift`, `corootInt`, `IsAlcove`, `alcoveTranslation`
- `RootPairing.AlcovePath.IsAlcoveStep`, `IsAlcovePathFrom`, `IsAlcovePath`, `alcoveStepLevels`, `alcoveStepCoLevels`, `IsAlcovePath.append`, `alcoveStepLevels_append`, `alcoveStepCoLevels_append`
- `RootPairing.AlcovePath.wordToAlcoveRoots`, `alcovePathEquivAffineWord`, `IsReducedAlcovePath`, `isReducedAlcovePath_iff_isReduced` (YBD moves are in `PaperLib.LinearAlgebra.RootSystem.AlcovePathYBD`)

**Sources**: [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Yang–Baxter and Deletion Moves on Weight-Space Alcove Paths

`PaperLib.LinearAlgebra.RootSystem.AlcovePathYBD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/AlcovePathYBD.lean) · 26 public theorems · 5 definitions · 1,072 lines

Develops the Yang–Baxter `(YB)` and deletion `(D)` moves on root-step sequences `Γ : List ι` for a finite reduced irreducible crystallographic root pairing `P : RootPairing ι R M N` with base `b : P.Base` over an Archimedean linearly ordered field `R`, and proves `prop:YBD`: every alcove path `Γ' ∈ AP(λ)` can be transformed into any reduced alcove path `Γ ∈ RAP(λ)` via a finite sequence of `(YB)` and `(D)` moves, with every intermediate step remaining in `AP(λ)`.

**Main declarations**

- `RootPairing.AlcovePath.yangBaxterSeq`, `RootPairing.AlcovePath.DeletionStep`, `RootPairing.AlcovePath.YangBaxterStep`, `RootPairing.AlcovePath.YBDMove`
- `RootPairing.AlcovePath.wallNegRoot_pairingIn_nonpos`, `RootPairing.AlcovePath.affineCoxeterMatrix_eq_weylGroup_orderOf`: explicit evaluation of the affine Coxeter matrix on `Option b.flip.support` via Weyl-group dihedral orders
- `RootPairing.AlcovePath.wordToAlcoveRootsFrom_cancel`, `RootPairing.AlcovePath.wordToAlcoveRootsFrom_braid`: transport of Coxeter cancellations and braid moves to `(D)` and `(YB)` moves
- `RootPairing.AlcovePath.IsAlcovePath.of_deletionStep`, `RootPairing.AlcovePath.IsAlcovePath.of_yangBaxterStep`, `RootPairing.AlcovePath.IsAlcovePath.of_ybdMove`, `RootPairing.AlcovePath.IsAlcovePath.of_reflTransGen_ybdMove`: preservation of `AP(λ)`
- `RootPairing.AlcovePath.reflTransGen_ybdMove_isAlcovePath_of_isReducedAlcovePath`, `RootPairing.AlcovePath.reflTransGen_ybdMove_of_isReducedAlcovePath`: `prop:YBD`
- `RootPairing.AlcovePath.alcovePathYBD_witness_A_two`: `[Nontrivial]` `A₂` non-vacuity witness

**Sources**: [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Bad-Prime Products, Weyl Group Orders, and Centralizer Bad-Prime Closure

`PaperLib.LinearAlgebra.RootSystem.BadPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/BadPrime.lean) · 134 public theorems · 9 definitions · 946 lines

This module develops explicit finite sets and squarefree products of Springer--Steinberg bad (torsion) primes on `TauCeti.DynkinType` and `Finset TauCeti.DynkinType`, Langlands/root-system duality invariance, Weyl group orders and the exact comparison between bad primes and Weyl prime divisors, and simple Lie algebra dimensions with Borel--de Siebenthal / Springer centralizer bad-prime monotonicity.

**Main declarations**

- `TauCeti.DynkinType.isBadPrime_dual_iff`, `TauCeti.DynkinType.isGoodCharacteristic_dual_iff`, `TauCeti.DynkinType.isGoodPrimeBound_dual_iff`: Langlands duality invariance of bad primes, good characteristics, and numerical good-prime bounds.
- `TauCeti.DynkinType.badPrimeFinset`, `TauCeti.DynkinType.badPrimeProd`: the explicit finite set and squarefree product (`1`, `2`, `6`, `30`) of bad primes of a Dynkin type, together with ring unit characterizations (`TauCeti.DynkinType.isUnit_natCast_badPrimeProd_iff`).
- `TauCeti.DynkinType.groupBadPrimeFinset`, `TauCeti.DynkinType.groupBadPrimeProd`: multi-factor finite union and squarefree product of bad primes across `Finset TauCeti.DynkinType`, with monotonicity (`TauCeti.DynkinType.dvd_groupBadPrimeProd_of_forall_imp`), duality invariance, type-`A` triviality, and universal ring-unit characterization (`TauCeti.DynkinType.isUnit_natCast_groupBadPrimeProd_iff`).
- `TauCeti.DynkinType.weylGroupOrder`: the order of the Weyl group of a Dynkin type, divisibility of `weylGroupOrder` by every bad prime (`TauCeti.DynkinType.IsBadPrime.dvd_weylGroupOrder`, `TauCeti.DynkinType.badPrimeProd_dvd_weylGroupOrder`), and the exact classification of valid Dynkin types (`B 2`, `F4`, `G2`) whose Weyl prime divisors coincide with their bad primes (`TauCeti.DynkinType.forall_prime_dvd_weylGroupOrder_iff_isBadPrime`).
- `TauCeti.DynkinType.lieDim`, `TauCeti.DynkinType.IsTypeA`, `TauCeti.DynkinType.IsClassical`, `TauCeti.DynkinType.IsAdmissibleCentralizerFactor`: simple Lie algebra dimensions, type-`A` and classical family predicates, Borel--de Siebenthal / Springer centralizer admissibility, and Springer's bad-prime closure (`TauCeti.DynkinType.IsAdmissibleCentralizerFactor.isBadPrime`, `TauCeti.DynkinType.dvd_groupBadPrimeProd_of_admissibleCentralizerFactors`).

**Sources**: [Springer & Steinberg 1970](https://doi.org/10.1007/bfb0081546), *Conjugacy classes*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*; [Steinberg 1975](https://doi.org/10.1016/0001-8708(75)90125-5), *Torsion in reductive groups*; [Malle & Testerman 2011](https://doi.org/10.1017/cbo9780511994777), *Linear Algebraic Groups and Finite Groups of Lie Type*


### Bipartite Reflection Spectral Geometry and Lexicographic Coweight Filtrations

`PaperLib.LinearAlgebra.RootSystem.BipartiteSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/BipartiteSpectral.lean) · 63 public theorems · 12 definitions · 1,428 lines

This module develops two general, reusable root-system and reflection-group constructions:

1. **Bipartite Reflection Spectral Geometry** (`RootPairing.BipartiteSpace`): Given a real vector space `E`, a symmetric bilinear form `B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ`, and a linearly independent family `v : ι₁ ⊕ ι₂ → E` of `B`-unit vectors (`B (v k) (v k) = 1`) that is pairwise `B`-orthogonal on `ι₁` and on `ι₂` and `B`-positive-definite on `span ℝ (range v)`:
- The block Gram matrix `M = d.gramMatrix` (`M_{pq} = B (v p) (v q)`) is symmetric with positive quadratic form `u ⬝ᵥ (M *ᵥ u) > 0` for `u ≠ 0` and nonzero determinant;
- The dual basis `f̂_p = d.dualVec p ∈ span ℝ (range v)` satisfies `B (f̂_p) (v_q) = δ_{pq}` and `B (f̂_p) (f̂_q) = M⁻¹_{pq}`;
- The commuting block involutions `s₁ = d.involution₁` and `s₂ = d.involution₂` preserve `B`, negate `v (.inl i)` (resp. `v (.inr j)`), fix `f̂ (.inr j)` (resp. `f̂ (.inl i)`), and their product `s = s₁ ∘ₗ s₂` has fixed-point locus `{x ∈ span ℝ (range v) | s x = x} = ⊥`;
- Every eigenvalue `λ` of `1 - M` satisfies `-1 < λ ∧ λ < 1` (`±1` excluded), with sign-flipped partner `d.flipSign u` of eigenvalue `-λ`;
- For eigenvectors `u` of `1 - M` with eigenvalue `λ` and components `a_u = d.aVec u`, `b_u = d.bVec u`:
- `b_u - λ • a_u = ∑ j, u (.inr j) • v (.inr j)` and `a_u - λ • b_u = ∑ i, u (.inl i) • v (.inl i)`;
- `s₂ a_u = a_u`, `s₁ b_u = b_u`, `s₂ b_u = (2 * λ) • a_u - b_u`, and `s₁ a_u = (2 * λ) • b_u - a_u` (so `span ℝ {a_u, b_u}` is `(s₁, s₂)`-invariant and `s` acts as rotation by `2 * arccos λ` for `0 < λ < 1`);
- For `λ ≠ 0`, `B a_{u₁} a_{u₂} = B b_{u₁} b_{u₂} = (u₁ ⬝ᵥ u₂) / (2 * (1 - λ ^ 2))` and `B a_{u₁} b_{u₂} = λ * B a_{u₁} a_{u₂}`; planes for distinct positive eigenvalues or orthogonal eigenvectors at the same `λ` are mutually `B`-orthogonal;
- At `λ = 0`, `ker (1 - M)` splits orthogonally across `ι₁` and `ι₂`, yielding an orthonormal basis whose nonzero `a_{u^k}, b_{u^k}` are mutually `B`-orthogonal and span `{x ∈ span ℝ (range v) | s x = -x}`;
- Acute-cone positivity: for `0 < λ < 1` and `h = c₁ • a_u + c₂ • b_u` (`c₁, c₂ > 0`), a strictly positive linear combination of `s₁ h` and `s₂ h` equals a positive multiple of `h`.
2. **Lexicographic Coweight Filtrations and Rescaled Regular Bases**: Given a finite crystallographic reduced root pairing `P : RootPairing ι R M N` over a linearly ordered field `R` (or `ℝ`) and a tuple of coweights `h : Fin (K + 1) → N`:
- Regular-coweight base existence (`exists_base_of_regular_coweight`): every coweight `h̄ : N` with `∀ i, P.root' i h̄ ≠ 0` cuts out a canonical base `b : P.Base` satisfying `∀ i, b.IsPos i ↔ 0 < P.root' i h̄`;
- Lexicographic strata `coweightLayer P h r` and Levi sublevels `coweightSublevel P h r`, positive rescaling existence (`exists_pos_rescaling_coweight_domination`) achieving strict tail domination `|∑_{l ≤ j < r} (h' j)(α)| < |(h' r)(α)|`, and standard Levi theorem (`isStandardLevi_coweightSublevel`): `coweightSublevel P h r = P.leviSet (b.support ∩ coweightSublevel P h r)`.

**Main declarations**

- `RootPairing.BipartiteSpace`, `RootPairing.BipartiteSpace.gramMatrix`, `RootPairing.BipartiteSpace.det_gramMatrix_ne_zero`, `RootPairing.BipartiteSpace.dualVec`, `RootPairing.BipartiteSpace.form_dualVec_vec`, `RootPairing.BipartiteSpace.form_dualVec_dualVec`.
- `RootPairing.BipartiteSpace.involution₁`, `RootPairing.BipartiteSpace.involution₂`, `RootPairing.BipartiteSpace.prodOp`, `RootPairing.BipartiteSpace.flipSign`, `RootPairing.BipartiteSpace.aVec`, `RootPairing.BipartiteSpace.bVec`, `RootPairing.BipartiteSpace.eigenvalue_abs_lt_one`, `RootPairing.BipartiteSpace.form_aVec_bVec_identities`, `RootPairing.BipartiteSpace.involution_aVec_bVec`, `RootPairing.BipartiteSpace.orthogonal_planes_of_pos_ne`, `RootPairing.BipartiteSpace.exists_zero_eigenspace_orthonormal_basis`, `RootPairing.BipartiteSpace.acute_cone_linear_combination`.
- `RootPairing.exists_base_of_regular_coweight`, `RootPairing.coweightLayer`, `RootPairing.coweightSublevel`, `RootPairing.exists_pos_rescaling_coweight_domination`, `RootPairing.Base.isStandardLevi_coweightSublevel`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Convex Normal Orderings, Circular Normal Orderings, and Bipartite Inversion Shifts

`PaperLib.LinearAlgebra.RootSystem.ConvexRootOrdering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ConvexRootOrdering.lean) · 39 public theorems · 10 definitions · 1,376 lines

Given a root pairing `P : RootPairing ι R M N` with base `b : P.Base`, this module develops the combinatorial and Weyl-group theory of convex (normal) orderings of positive roots, Khoroshkin-- Tolstoy circular normal orderings of the full root system, and bipartite Weyl involution inversion decompositions and circular shifts:

1. **Convex (Normal) Orderings of Positive Roots**:
- `RootPairing.Base.IsNormalRootList` and `RootPairing.Base.NormalRootOrdering`: duplicate-free enumerations `β₁, …, β_D` of `TauCeti.posRoots P b` satisfying strict betweenness `a < c < d` whenever `a < d` and `P.root β_c = P.root β_a + P.root β_d`;
- Extremal simple-root theorem (`head_mem_support_of_isNormalRootList`, `getLast_mem_support_of_isNormalRootList`): the first and last roots of any normal ordering are simple roots in `b.support`;
- Reflection rotation (`RootPairing.rotateNormalRootList`): moving the initial simple root `α_i` to the end while applying `s_i` to the remaining positive roots preserves `IsNormalRootList`;
- **Papi--Zhelobenko Reduced-Word Correspondence**: `wordPrefixRoot`, `isNormalRootList_ofFn_wordPrefixRoot` (every reduced word of `TauCeti.longestElement P b` enumerates `posRoots P b` in normal order, with Zhelobenko's reflection factorization `wordProd_eq_prod_reverse_ofIdx`), and the converse reconstruction `exists_reduced_longestElement_of_isNormalRootList` together with Matsumoto braid-equivalence connectedness `braidEquivalent_of_normalRootOrdering`.
2. **Khoroshkin--Tolstoy Circular Normal Orderings**:
- `RootPairing.circularRootList`, `RootPairing.Base.circularSteps`, `RootPairing.Base.IsMinimalCircularArc`: cyclic `2D`-root arrangement `(β₁, …, β_D, -β₁, …, -β_D)` around the circle with clockwise minimal arcs of step count `< D`;
- **Minimal-Arc Convexity** (`isMinimalCircularArc_root_add`, Khoroshkin--Tolstoy 1991, Proposition 3.3): if `[p, q]` is a minimal circular arc and `CL[r] = CL[p] + CL[q]` is a root, then `r` lies strictly inside the arc (`[p, r]` and `[r, q]` are minimal arcs with additive clockwise step counts);
- Half-circle positive systems (`RootPairing.circularHalfSystem`): every contiguous arc of length `D` on the circular normal ordering partitions `ι` into `S ⊔ (-S)` and is closed under root addition.
3. **Bipartite Weyl Involution Disjointness and Circular-Shift Length Invariance**:
- `inversions_mul_involutions_of_disjoint`: for involutions `s₁, s₂ : P.weylGroup` (`s₁² = 1`, `s₂² = 1`), `Disjoint (inversions P b s₁) (inversions P b s₂)` implies `inversions P b (s₁ * s₂) = inversions P b s₂ ∪ (s₂ '' inversions P b s₁)` (disjoint) and additivity `l(s₁ * s₂) = l(s₁) + l(s₂)`;
- `ncard_shiftedInversions_eq_ncard_inversions`: for any subset `A ⊆ inversions P b s₁` under a bipartite involution factorization `s = s₁ * s₂` with `s₂ '' inversions P b s₁ ⊆ posRoots P b \ (inversions P b s₁ ∪ inversions P b s₂)`, flipping `A ↦ -A` yields `(posRoots P b \ A) ∪ (-A)` with the exact same `s`-inversion count `l(s)`.

**Main declarations**

- `RootPairing.Base.IsNormalRootList`, `RootPairing.Base.NormalRootOrdering`, `RootPairing.Base.reverse_isNormalRootList`, `RootPairing.Base.head_mem_support_of_isNormalRootList`, `RootPairing.Base.getLast_mem_support_of_isNormalRootList`, `RootPairing.rotateNormalRootList`, `RootPairing.Base.isNormalRootList_rotateNormalRootList`.
- `RootPairing.Base.wordPrefixRoot`, `RootPairing.Base.wordProd_eq_prod_reverse_ofIdx`, `RootPairing.Base.isNormalRootList_ofFn_wordPrefixRoot`, `RootPairing.Base.exists_reduced_longestElement_of_isNormalRootList`, `RootPairing.Base.braidEquivalent_of_normalRootOrdering`.
- `RootPairing.circularRootList`, `RootPairing.Base.circularSteps`, `RootPairing.Base.IsMinimalCircularArc`, `RootPairing.Base.isMinimalCircularArc_root_add`, `RootPairing.circularHalfSystem`, `RootPairing.Base.add_mem_circularHalfSystem`.
- `RootPairing.Base.inversions_mul_involutions_of_disjoint`, `RootPairing.Base.ncard_inversions_mul_involutions_of_disjoint`, `RootPairing.setInversions`, `RootPairing.Base.shiftedPosSet`, `RootPairing.Base.shiftedInversions_eq`, `RootPairing.Base.ncard_shiftedInversions_eq_ncard_inversions`.

**Sources**: [Papi 1994](https://doi.org/10.1090/s0002-9939-1994-1169886-7), *A Characterization of a Special Ordering in a Root System*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Dominance Order on Dominant Weights and Coset Lattices

`PaperLib.LinearAlgebra.RootSystem.DominantWeightOrder.CosetLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/DominantWeightOrder/CosetLattice.lean) · 47 public theorems · 11 definitions · 1,294 lines

This module develops Stembridge's partial order of dominance on dominant integral weights of a finite reduced crystallographic root system `P : RootPairing ι R M N` with base `b : P.Base` over an integral domain `R` of characteristic zero:

1. **Dominance order and simple-root coordinates**: `dominanceLE`, `dominanceLT`, `DominanceCoversOn`, `DominantCovers`, and the dominant coset `dominantCoset b ν` (`(ν + Λ_R(P)) ∩ Λ⁺(P, b)`). We prove that `(P.root '' b.support)` gives a `ℤ`-basis `simpleRootSpanBasis` of `P.rootSpan ℤ`, characterize `Q⁺(b)` by nonnegative coordinates, show that `dominanceLE` defines a partial order with finite intervals, and prove that `dominantCoset b ν` is nonempty if and only if `ν ∈ P.weightLattice`.
2. **Coset lattice structure**: using off-diagonal nonpositivity of the Cartan matrix and invertibility of `b.cartanMatrix` (`cartanMatrix_det_ne_zero`), we construct a strictly positive dominant integral root vector `η₀ ∈ P.rootSpan ℤ ∩ Λ⁺(P, b)`, prove that the componentwise minimum `cosetMeet` in simple-root coordinates preserves `dominantCoset b ν` and gives the meet, prove existence of the join `cosetJoin`, package the resulting lattice `dominantCosetLattice`, and verify on rational `A₃` that joins need not coincide with componentwise maxima.

**Main definitions**

- `PaperLib.RootSystem.dominanceLE`, `PaperLib.RootSystem.dominanceLT`, `PaperLib.RootSystem.DominanceCoversOn`, `PaperLib.RootSystem.DominantCovers`, `PaperLib.RootSystem.dominantCoset`: dominance relation, covering relation, and dominant cosets.
- `PaperLib.RootSystem.simpleRootSpanBasis`, `PaperLib.RootSystem.dominancePartialOrder`: simple-root `ℤ`-basis of `P.rootSpan ℤ` and dominance partial order on `M`.
- `PaperLib.RootSystem.weightCorootInt`: integer-valued coroot pairing on `P.weightLattice`.
- `PaperLib.RootSystem.cosetMeet`, `PaperLib.RootSystem.cosetJoin`, `PaperLib.RootSystem.dominantCosetLattice`: coset lattice operations on `dominantCoset b ν`.

**Main results**

- `PaperLib.RootSystem.mem_posRootCone_iff_mem_closure_posRoots`, `PaperLib.RootSystem.mem_posRootCone_iff_forall_nonneg_repr`, `PaperLib.RootSystem.dominanceLE_iff_forall_repr_le`, `PaperLib.RootSystem.finite_dominance_interval`, `PaperLib.RootSystem.dominantCoset_nonempty_iff`: cone, coordinate, interval-finiteness, and coset-nonemptiness results.
- `PaperLib.RootSystem.cartanMatrix_det_ne_zero`, `PaperLib.RootSystem.exists_strictlyPos_dominantIntegral_mem_rootSpan`: Cartan determinant nonvanishing and strictly positive dominant integral root vector.
- `PaperLib.RootSystem.cosetMeet_mem_dominantCoset`, `PaperLib.RootSystem.le_cosetMeet`, `PaperLib.RootSystem.exists_least_upperBound_dominantCoset`, `PaperLib.RootSystem.join_ne_compMax_A_three`: Stembridge's dominant-coset lattice theorem and the `A₃` non-coincidence witness for joins.

**Literature-linked results**

- *theorem, close match* — Proves simple-root coordinate characterizations, interval finiteness, nonemptiness of dominant cosets on the weight lattice, nonvanishing Cartan determinant and strictly positive dominant root vector, Stembridge's dominant-coset lattice theorem with meet given by componentwise minimum, and the A₃ counterexample showing joins need not equal componentwise maxima. (19 declarations; Bourbaki 2002; Humphreys 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Stembridge's Covering Theorem for Dominant Integral Weights

`PaperLib.LinearAlgebra.RootSystem.DominantWeightOrder.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/DominantWeightOrder/Covering.lean) · 5 public theorems · 0 definitions · 651 lines

This module establishes Stembridge's covering theorem for the dominance partial order on dominant integral weights of a finite reduced crystallographic root system:

1. **Minimal-length positive-root decomposition**: every nonzero element `η ∈ Q⁺(b)` decomposes as a nonempty sum of positive roots with pairwise nonnegative `posRootForm` (and hence nonnegative coroot pairings `P.pairingIn ℤ β γ ≥ 0`).
2. **Stembridge's covering theorem**: for any strict dominance relation `μ <_b λ` between dominant integral weights, there exist a positive root `β ∈ Φ⁺(b)` with `⟨λ, α_β^∨⟩_ℤ ≥ 2` and a dominant integral weight `γ = w • (λ - α_β)` satisfying `μ ≤_b λ - α_β ≤_b γ <_b λ`. Consequently, every covering difference `λ - μ` in `Λ⁺(P, b)` is a positive root.

**Main results**

- `PaperLib.RootSystem.exists_posRoots_list_sum_eq_posForm`, `PaperLib.RootSystem.exists_posRoots_list_sum_eq_pairingIn`: minimal-length positive-root decomposition with pairwise nonnegative root-form pairings.
- `PaperLib.RootSystem.exists_dominantIntegral_between_sub_posRoot`, `PaperLib.RootSystem.exists_posRoot_dominant_between_of_dominanceLT`, `PaperLib.RootSystem.sub_eq_posRoot_of_dominantCovers`: Stembridge's covering theorem.

**Literature-linked results**

- *theorem, close match* — Proves minimal-length positive-root decompositions with pairwise nonnegative pairings, Weyl-dominant projections below lambda, and Stembridge's covering theorem: every covering difference lambda - mu in the dominance poset of dominant integral weights is a positive root (Stembridge, Adv. Math. 136 (1998), 340–364). (5 declarations; Bourbaki 2002; Humphreys 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Covering Relations in Cartan Type `Aₙ`

`PaperLib.LinearAlgebra.RootSystem.DominantWeightOrder.TypeA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/DominantWeightOrder/TypeA.lean) · 15 public theorems · 1 definitions · 1,388 lines

This module classifies all positive roots and all covering relations `μ ⋖ λ` in the dominance partial order on dominant integral weights `Λ⁺(P, b)` when the base `b` has Cartan type `Aₙ`:

1. **Positive roots as contiguous simple-root sums**: every positive root `β ∈ Φ⁺(b)` is uniquely a contiguous sum `typeASumRoot b e i j = ∑ r ∈ Finset.Icc i j, α_r` (`i ≤ j`).
2. **Coroot pairings and dominant subtraction**: explicit evaluation of `⟨typeASumRoot b e i j, α_k^∨⟩_ℤ` and characterization of when `λ - typeASumRoot b e i j` remains dominant integral.
3. **Type-`Aₙ` covering criterion**: for `μ, λ ∈ Λ⁺(P, b)`, `μ ⋖ λ` holds if and only if either `λ - μ = αᵢ` with `⟨λ, αᵢ^∨⟩_ℤ ≥ 2`, or `λ - μ = αᵢ + ⋯ + αⱼ` (`i < j`) with `⟨λ, αᵢ^∨⟩_ℤ = ⟨λ, αⱼ^∨⟩_ℤ = 1` and `⟨λ, αₖ^∨⟩_ℤ = 0` for all `i < k < j`.

**Main definitions**

- `PaperLib.RootSystem.typeASumRoot`: contiguous simple-root sums `∑ r ∈ Finset.Icc i j, α_r` relative to an identification `e : b.support ≃ Fin n`.

**Main results**

- `PaperLib.RootSystem.weightCorootInt_typeASumRoot_self`, `PaperLib.RootSystem.weightCorootInt_typeASumRoot_of_lt`: coroot pairings of contiguous simple-root sums in type `Aₙ`.
- `PaperLib.RootSystem.existsUnique_posRoot_eq_typeASumRoot`, `PaperLib.RootSystem.existsUnique_fin_pair_of_posRoot_typeA`: bijection between `Φ⁺(b)` and pairs `i ≤ j` in `Fin n`.
- `PaperLib.RootSystem.sub_typeASumRoot_isDominantIntegral_iff_self`, `PaperLib.RootSystem.sub_typeASumRoot_isDominantIntegral_iff_of_lt`: dominant-subtraction conditions in type `Aₙ`.
- `PaperLib.RootSystem.sub_posRoot_dominantCovers_iff_typeA`, `PaperLib.RootSystem.dominantCovers_iff_typeA`: complete classification of covering relations in type `Aₙ`.

**Literature-linked results**

- *theorem, close match* — Classifies positive roots in Cartan type A_n as contiguous simple-root sums, evaluates their coroot pairings and dominant-subtraction conditions, and proves the complete covering criterion in type A_n (Stembridge, Adv. Math. 136 (1998), 340–364). (15 declarations; Bourbaki 2002; Humphreys 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Endoscopic Coroot-Kernel Subsystems and Restriction of Root Involutions

`PaperLib.LinearAlgebra.RootSystem.EndoscopicInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/EndoscopicInvolution.lean) · 24 public theorems · 7 definitions · 511 lines

Given a root pairing `P : RootPairing ι R M N` and an additive group homomorphism `χ : P.corootSpan ℤ →+ A` on the integral coroot lattice `Q^∨` valued in an arbitrary abelian group `A` (including torsion groups such as `ℤ / mℤ` or `ℚ / ℤ` modeling semisimple torus elements), the kernel subset of root indices `P.endoscopicSet χ := {i : ι | χ (P.corootLatticeMem i) = 0}` is always symmetric and, whenever `P` is crystallographic, reflection-closed (`RootPairing.isReflectionClosed_endoscopicSet`). Over a linearly ordered field, `P.endoscopicSet χ` canonically carries an induced root system `P.endoscopicSubsystem χ` with an injective Weyl group homomorphism into `P.weylGroup`.

**Main definitions**

- `RootPairing.corootLatticeMem`: embeds `P.coroot i` into the integral coroot lattice `P.corootSpan ℤ`.
- `RootPairing.corootLatticeAut`: additive automorphism of `P.corootSpan ℤ` induced by `g : P.Aut`.
- `RootPairing.endoscopicSet`: endoscopic coroot-kernel root subset `{i : ι | χ (αᵢ^∨) = 0}`.
- `RootPairing.endoscopicSubsystem`, `RootPairing.endoscopicWeylGroupHom`: induced endoscopic root system and canonical Weyl group homomorphism over a linearly ordered field.
- `RootPairing.restrictInvolutionToSubsystem`: restriction of a root involution `σ : P.Aut` to a `σ`-stable closed subsystem `P.subsystem hΨ hCompl`.
- `RootPairing.a2EndoscopicChar`: explicit rational coroot-lattice character on type `A₂` cutting out a proper nonempty endoscopic subsystem.

**Main results**

- `RootPairing.coweightEquiv_mem_corootSpan`, `RootPairing.corootLatticeAut_corootLatticeMem`: invariance of `P.corootSpan ℤ` under `P.Aut` and root-involution action on `corootLatticeMem`.
- `RootPairing.isSymmetricSet_endoscopicSet`, `RootPairing.isReflectionClosed_endoscopicSet`, `RootPairing.endoscopicWeylGroupHom_injective`: symmetry, crystallographic reflection-closure, and Weyl group injectivity of endoscopic subsystems.
- `RootPairing.endoscopicSet_invariant_of_corootLatticeAut_eq`, `RootPairing.endoscopicSet_invariant_of_corootLatticeAut_neg`, `RootPairing.Base.fixedRoots_subset_endoscopicSet_of_isSplitInvolution`: `σ`-stability under fixed or anti-fixed characters and containment of `σ`-fixed roots for split involutions.
- `RootPairing.isRootInvolution_restrictInvolutionToSubsystem`, `RootPairing.isNormalInvolution_restrictInvolutionToSubsystem`, `RootPairing.coe_subsystem_restrictedRoot`, `RootPairing.subsystem_mem_fixedRoots_iff`, `RootPairing.map_subsystem_restrictedRootSpan_le`: preservation of root/normal involutions and compatibility of restricted roots and their `ℤ`-lattices under subsystem restriction.
- `RootPairing.isRootInvolution_negAut`, `RootPairing.isNormalInvolution_negAut`, `RootPairing.nonempty_and_ne_univ_a2EndoscopicSet`: universal normality of `-id_P` (when `2 ≠ 0`) and concrete type-`A₂` proper nonempty endoscopic subsystem with normal restricted involution.

**Sources**: [Kottwitz 1984](https://doi.org/10.1215/s0012-7094-84-05129-9), *Stable trace formula: Cuspidal tempered terms*; [Langlands & Shelstad 1987](https://doi.org/10.1007/bf01458070), *On the definition of transfer factors*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Euclidean Root Systems, Harmonic Root Products, and Weyl-Chamber Barrier Equations

`PaperLib.LinearAlgebra.RootSystem.EuclideanHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/EuclideanHarmonic.lean) · 97 public theorems · 24 definitions · 1,449 lines

Flags: 1 formalization caveat

Finite reduced root systems in `EuclideanSpace ℝ ι`, Weyl groups, multiplicity functions, positive systems, open Weyl chambers, Dunkl--Xu harmonicity, cross-orbit orthogonality, multiplicity-weighted rational identities, barrier equations, and types $A_1, A_{d-1}, B_d$.

**Public declarations** (extracted from source; the module docstring lists none)

`euclideanReflection`, `euclideanReflectionₗᵢ`, `IsEuclideanRootSystem`, `weylGroup`, `IsMultiplicityFun`, `IsPositiveSystem`, `openWeylChamber`, `rootLinearPoly`, `rootProdPoly`, `eval_rootProdPoly_reflection`, `laplacian_rootProdPoly_eq_zero`, `sum_norm_sq_div_inner_sq_eq`, `analytic_laplacian_rootProd_eq_zero`, `sum_pderiv_mul_pderiv_eq_zero`, `sum_cross_orbit_inner_div_eq_zero`, `sum_multiplicity_norm_sq_div_inner_sq_eq`, `norm_sub_le_of_weylChamber_implicit_eq`, `existsUnique_weylChamber_implicit_eq`, `weylChamberImplicitSol`, `norm_weylChamberImplicitSol_sub_le`, `lipschitzWith_weylChamberImplicitSol`, `continuous_weylChamberImplicitSol`, `measurable_weylChamberImplicitSol`, `rootSystemTypeAPos`, `rootSystemTypeA`, `isEuclideanRootSystem_typeA`, `isPositiveSystem_typeA`, `rootSystemTypeBShortPos`, `rootSystemTypeBShort`, `rootSystemTypeBLongPos`, `rootSystemTypeBLong`, `rootSystemTypeBPos`, `rootSystemTypeB`, `isEuclideanRootSystem_typeB`, `isPositiveSystem_typeB`, `rootSystemA1Pos`, `rootSystemA1`, `isEuclideanRootSystem_A1`, `isPositiveSystem_A1`, `weylGroup_typeB_transitive_short` …

**Sources**: [Dunkl 1989](https://doi.org/10.1090/s0002-9947-1989-0951883-8), *Differential-Difference Operators Associated to Reflection Groups*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Coxeter Exponents and Exceptional Root-Height Layer Counts

`PaperLib.LinearAlgebra.RootSystem.ExceptionalExponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ExceptionalExponents.lean) · 30 public theorems · 11 definitions · 523 lines

Defines `TauCeti.DynkinType.exponent`, `exponentList`, and `exponentPartition`, proves basic positivity and sum identities for Coxeter exponents, provides shared height-counting lemmas on simply connected root data, and establishes the height-layer vs. Coxeter-exponent equality for the five exceptional Dynkin types `E₆`, `E₇`, `E₈`, `F₄`, and `G₂`.

**Public declarations** (extracted from source; the module docstring lists none)

`exponent`, `exponent_A`, `exponent_B`, `exponent_C`, `exponent_D`, `exponent_D_of_lt`, `exponent_D_last`, `exponent_E6`, `exponent_E7`, `exponent_E8`, `exponent_F4`, `exponent_G2`, `exponentList`, `exponentList_length`, `getD_exponentList`, `exponentList_E6`, `exponentList_E7`, `exponentList_E8`, `exponentList_F4`, `exponentList_G2`, `one_le_exponent`, `sum_exponent_eq_ncard_posRoots`, `exponentPartition`, `exponentPartition_parts`, `card_posRootsFinset_simplyConnected`, `height_eq_sum_simpleIndex`, `height_simplyLaced`, `card_filter_height_eq_of_bij`, `simplyConnected_card_posRootsFinset_height_eq_E6`, `simplyConnected_card_posRootsFinset_height_eq_E7`, `simplyConnected_card_posRootsFinset_height_eq_E8`, `simplyConnected_card_posRootsFinset_height_eq_F4`, `simplyConnected_card_posRootsFinset_height_eq_G2`

**Sources**: [Kostant 1959](https://doi.org/10.2307/2372999), *The Principal Three-Dimensional Subgroup and the Betti Numbers of a Complex Simple Lie Group*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Root-Height Partitions, Exponent Conjugacy, and Macdonald's Product Formula

`PaperLib.LinearAlgebra.RootSystem.ExponentHeightConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ExponentHeightConjugacy.lean) · 13 public theorems · 6 definitions · 1,214 lines

Proves the classical Dynkin-type (`A`, `B`, `C`, `D`) root-height layer identities, combines them with the exceptional types from `PaperLib.LinearAlgebra.RootSystem.ExceptionalExponents`, transfers to arbitrary finite crystallographic root systems via base change and isomorphism, proves `RootPairing.Base.rootHeightPartition_conjugate`, and deduces telescoping and Macdonald product identities.

**Public declarations** (extracted from source; the module docstring lists none)

`simplyConnected_card_posRootsFinset_height_eq`, `card_posRootsFinset_height_eq`, `rootHeightPartition`, `card_posRootsFinset_eq_sum_exponents`, `rootHeightPartition_conjugate`, `prod_posRoots_height_div_eq_prod_exponents`, `sum_posRoots_height_diff_eq_sum_exponents`, `prod_posRoots_height_div_eq_prod_exponents_field`, `prod_exponents_add_one_mul_prod_height`, `macdonald_prod_exponents_eq_prod_posRoots`, `macdonald_q_prod_eq`, `witness_exponentHeight_G2`, `witness_exponentHeight_A3`, `witness_exponentHeight_E6`

**Sources**: [Kostant 1959](https://doi.org/10.2307/2372999), *The Principal Three-Dimensional Subgroup and the Betti Numbers of a Complex Simple Lie Group*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Solomon 1966](https://doi.org/10.1016/0021-8693(66)90007-x), *The orders of the finite Chevalley groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Exponential Invariants, Bourbaki's Polynomiality Theorem, and Steinberg's Basis

`PaperLib.LinearAlgebra.RootSystem.ExponentialInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ExponentialInvariant.lean) · 67 public theorems · 23 definitions · 1,465 lines

Develops the Weyl-group exponential algebra `AddMonoidAlgebra k P.weightLattice`, its invariant subalgebra `P.weylExpInvariants k`, the orbit-sum `k`-basis `b.expOrbitSumBasis k`, Bourbaki's polynomial-algebra isomorphism `b.mvPolynomialEquivWeylExpInvariants k` (with normalized-average variant and Krull dimension corollary), Steinberg's unique decomposition and `k[Λ_W]^W`-basis `b.steinbergBasis k`, and the exponential coinvariant regular representation theorem `b.nonempty_equiv_expCoinvariantRep_leftRegular` (with concrete `A₂` witness).

**Main declarations**

- Action and invariants: `RootPairing.weylWeightLatticeAction`, `RootPairing.coe_weylGroup_smul`, `RootPairing.weylWeightLatticeEquiv`, `RootPairing.weylExpAlgEquiv`, `RootPairing.weylExpRep`, `RootPairing.weylExpInvariants`, `RootPairing.weylExpOverInvariants`, `RootPairing.isIntegral_addMonoidAlgebra_weightLattice`, `RootPairing.expAugmentation`.
- Orbit sums and basis: `RootPairing.weylWeightLatticeOrbit`, `RootPairing.expOrbitSum`, `RootPairing.avgExpOrbitSum`, `RootPairing.avgExpOrbitSum_def`, `RootPairing.avgExpOrbitSum_eq_inv_card_weylGroup_smul`, `RootPairing.avgExpOrbitSum_eq_inv_card_smul_expOrbitSum`, `RootPairing.Base.expOrbitSumBasis`.
- Bourbaki's theorem: `RootPairing.Base.mvPolynomialEquivWeylExpInvariants`, `RootPairing.Base.mvPolynomialEquivWeylExpInvariantsAvg`, `RootPairing.Base.ringKrullDim_weylExpInvariants`.
- Steinberg's theorem: `RootPairing.Base.stabilizer_eq_parabolic_of_isDominantIntegral`, `RootPairing.Base.steinbergDominantWeight`, `RootPairing.Base.steinbergExpWeight`, `RootPairing.Base.existsUnique_steinberg_decomp`, `RootPairing.Base.steinbergBasis`, `RootPairing.Base.free_addMonoidAlgebra_weightLattice_over_invariants`, `RootPairing.Base.finite_addMonoidAlgebra_weightLattice_over_invariants`, `RootPairing.Base.finrank_addMonoidAlgebra_weightLattice_over_invariants`.
- Exponential coinvariants: `RootPairing.expCoinvariantIdeal`, `RootPairing.map_weylExpAlgEquiv_expCoinvariantIdeal`, `RootPairing.expCoinvariantRep`, `RootPairing.Base.expCoinvariantBasis`, `RootPairing.Base.finrank_expCoinvariant`, `RootPairing.Base.trace_weylExpOverInvariants_eq_zero`, `RootPairing.Base.trace_expCoinvariantRep`, `RootPairing.Base.character_expCoinvariantRep`, `RootPairing.Base.nonempty_equiv_expCoinvariantRep_leftRegular`.
- Witness: `RootPairing.exponentialInvariant_witness_A_two`.

**Sources**: [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Steinberg 1975](https://doi.org/10.1016/0040-9383(75)90025-7), *On a theorem of Pittie*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Kane 2001](https://doi.org/10.1007/978-1-4757-3542-0), *Reflection Groups and Invariant Theory*


### Iterated Reflections, Pairing Path-Product Sums, and Dual Root Heights

`PaperLib.LinearAlgebra.RootSystem.IteratedReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/IteratedReflection.lean) · 43 public theorems · 2 definitions · 923 lines

This module develops root-system infrastructure for iterated reflections along a finite sequence of root indices, generic pairing path-product sums, coroot scaling under invariant bilinear forms, and the dual-height alternating-sum identity.

**Main declarations**

- `RootPairing.listReflect`, `listReflect_def`, `listReflect_nil`, `listReflect_cons`, `listReflect_append`, `listReflect_reverse_listReflect`, `listReflect_listReflect_reverse`, `listReflect_flip`, `coroot_reflectionPerm_eq_flip_reflection`, `root_listReflect`, `coroot_listReflect`, `weylGroupToPerm_wordProd`.
- `RootPairing.InvariantForm.smul_coroot_eq_sum_of_root_eq_sum`, `coroot_eq_sum_div_of_root_eq_sum`, `coroot_eq_sum_int_of_root_eq_sum_of_eq`, `height_flip_eq_height_of_eq_on_support`.
- `RootPairing.Base.height_flip_eq_height_of_isSymm`, `height_flip_eq_height_of_hasCartanType`, `map_flip_eq_of_forall_mem_support`, `height_flip_eq_height_of_equiv`.
- `RootPairing.pathProductSum`, `pathProductSum_def`, `pathProductSum_zero`, `pathProductSum_zero_of_lt`, `pathProductSum_succ_eq`, `pathProductSum_succ`, `pathProductSum_eq_zero_of_ge`, `pathProductSum_eq_zero_of_length_le`, `map_pathProductSum`, `pathProductSum_drop`, `pathProductSum_drop_sub`, `pathProductSum_tail`, `pathProductSum_take`, `pathProductSum_succ_right`, `pathProductSum_reverse`, `sum_alt_pathProductSum_eq`.
- `RootPairing.root_listReflect_take_pred`, `root_listReflect_take_pred_int`, `pairing_listReflect_drop_take`, `pairingIn_listReflect_drop_take`, `RootPairing.Base.height_listReflect_take_pred`, `RootPairing.Base.height_listReflect_take_pred_of_mem_support`, `RootPairing.Base.height_flip_listReflect_drop_reverse`.
- `TauCeti.DynkinType.height_flip_eq_height_rationalBase_A_two`, `exists_height_flip_ne_height_rationalBase_B_two`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### The $q$-Analog of Kostant's Partition Function and Weight Multiplicity

`PaperLib.LinearAlgebra.RootSystem.KostantQPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/KostantQPartition.lean) · 23 public theorems · 4 definitions · 928 lines

Lusztig's $q$-analog of Kostant's partition function $\wp_q(\nu)$ and of Kostant's weight multiplicity formula $m_q(\lambda, \mu)$ for a finite root pairing with a base, together with the Weyl alternation set $\mathcal{A}(\lambda, \mu)$.

**Main definitions**

- `RootPairing.kostantPartitionPartCount`: total multiplicity $\sum_{\alpha \in \Phi^+} c(\alpha)$ of a Kostant partition.
- `RootPairing.kostantQPartition`: the $q$-analog polynomial $\wp_q(\nu) \in \mathbb{Z}[X]$.
- `RootPairing.weylAlternationSet`: the finite set $\mathcal{A}(\lambda, \mu) \subseteq W$ of Weyl-group elements with $\wp(w \cdot \lambda - \mu) > 0$.
- `RootPairing.kostantQMultiplicity`: Lusztig's $q$-weight multiplicity $m_q(\lambda, \mu) \in \mathbb{Z}[X]$.

**Main results**

- `RootPairing.eval_one_kostantQPartition`: $\wp_1(\nu) = \wp(\nu)$.
- `RootPairing.coeff_kostantQPartition`: the $X^k$-coefficient of $\wp_q(\nu)$ counts Kostant partitions of $\nu$ into $k$ positive roots.
- `RootPairing.kostantQPartition_zero`, `RootPairing.kostantQPartition_simple_root`: base values $\wp_q(0) = 1$ and $\wp_q(\alpha_i) = X$ for simple roots.
- `RootPairing.kostantQPartition_add_of_nonStraddling`: multiplicativity $\wp_q(\nu_1 + \nu_2) = \wp_q(\nu_1) \wp_q(\nu_2)$ across non-straddling simple-root blocks.
- `RootPairing.kostantQPartition_map_equiv`, `RootPairing.weylAlternationSet_map_equiv`, `RootPairing.kostantQMultiplicity_map_equiv`: invariance under equivalences of root pairings.
- `RootPairing.kostantQPartition_rootPairingBaseChange`, `RootPairing.weylAlternationSet_rootPairingBaseChange`, `RootPairing.kostantQMultiplicity_rootPairingBaseChange`: invariance under scalar base change.
- `RootPairing.eval_one_kostantQMultiplicity`: $m_1(\lambda, \mu) = m(\lambda, \mu)$.

**Sources**: [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Levi Characteristic Vectors, Canonical Dominant Representatives, and Classical Closed Subsystems

`PaperLib.LinearAlgebra.RootSystem.LeviCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/LeviCharacteristic.lean) · 99 public theorems · 15 definitions · 922 lines

Constructs Levi characteristic vectors separating `P.leviSet J` from roots outside it, defines the canonical Weyl-chamber projection `RootPairing.dominantRep` onto `P.dominantChamber b` with orbit, translation, and scaling equivariance, and develops the classical root subsets `Dₙ`, `Bₙ`, `Cₙ` in `Fin n → R` with sharp closure laws, orthogonality obstructions, exact cardinalities, and witnesses.

**Main declarations**

- Levi vectors: `root'_eq_zero_of_mem_leviSet`, `Base.IsLeviCharacteristic` (and sign `iff` API), `Base.exists_leviCharacteristic`, `Base.exists_leviCharacteristic_empty`, `Base.exists_leviCharacteristic_coroot`, `Base.exists_leviCharacteristic_coroot_flip`.
- Weyl projection: `forall_weylGroup_smul_eq_self_iff_forall_coroot'_eq_zero`, `dominantRep` (orbit, chamber, invariance, idempotence, Weyl-fixed translation, nonneg scaling, regularity).
- Classical subsets: `IsClosedRootSubset`, `isClosedRootSubset_image_iff_isAddClosed`, `rootsD`, `shortRootsB`, `longRootsC`, `rootsB`, `rootsC`, `signedPairSumSet`, disjointness, negation symmetry, sharp closure `iff` laws, orthogonality obstruction, `ncard_*` cardinalities.
- Witnesses: `exists_isLeviCharacteristic_and_not_a2`, `exists_nontrivial_dominantRep_translation_witness`, `classical_root_subsets_witnesses`.

**Sources**: [Collingwood & McGovern 2017](https://doi.org/10.1201/9780203745809), *Nilpotent Orbits in Semisimple Lie Algebras*; [Borel & de Siebenthal 1949](https://doi.org/10.1007/bf02565599), *Les sous-groupes fermés de rang maximum des groupes de Lie clos*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Dynkin 1957](https://doi.org/10.1090/trans2/006/02), *Semisimple subalgebras of semisimple Lie algebras*


### Minuscule-Weight Generation of Simply-Laced Weight Lattices and `E₈` Sharpness

`PaperLib.LinearAlgebra.RootSystem.MinusculeStem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/MinusculeStem.lean) · 17 public theorems · 1 definitions · 727 lines

For every finite reduced crystallographic irreducible root system `P` over an integral domain `R` of characteristic zero whose Cartan-Killing type is simply laced and different from `E₈` (that is, types `Aₙ` (`n ≥ 1`), `Dₙ` (`n ≥ 4`), `E₆`, and `E₇`), the minuscule weights of `P` generate the entire weight lattice `P.weightLattice` additively: every `λ ∈ P.weightLattice` is a finite sum of minuscule weights of `P`.

**Main declarations**

- `RootPairing.Base.isMinusculeWeight_of_mem_invariant_of_forall_mem_support`: simple-reflection invariance plus `{-1, 0, 1}` simple-coroot pairings forces minusculeness on all coroots.
- `RootPairing.exists_list_isMinusculeWeight_sum_eq_of_mem_span`: any element of the `ℤ`-span of a set of minuscule weights is a finite list sum of minuscule weights.
- `RootPairing.Equiv.weightEquiv_mem_weightLattice_iff`, `RootPairing.Equiv.isMinusculeWeight_weightEquiv_iff`: invariance of weight lattices and minuscule weights under root-pairing equivalences.
- `TauCeti.DynkinType.isMinusculeWeight_single_typeA`, `TauCeti.DynkinType.isMinusculeWeight_typeDSpinWeight`, `TauCeti.DynkinType.isMinusculeWeight_e6MinusculeWeight`, `TauCeti.DynkinType.isMinusculeWeight_e7MinusculeWeight`, `TauCeti.DynkinType.exists_list_isMinusculeWeight_sum_eq_simplyConnectedRootDatum`: minusculeness and additive generation on the simply connected `A`, `D`, `E₆`, `E₇` root data.
- `RootPairing.Base.exists_list_isMinusculeWeight_sum_eq_of_hasCartanType`, `RootPairing.Base.exists_list_isMinusculeWeight_sum_eq`: every integral weight of a finite reduced crystallographic irreducible simply-laced root system of type `≠ E₈` is a finite sum of minuscule weights.
- `RootPairing.Base.rootSpan_eq_weightLattice_of_hasCartanType_E8`, `RootPairing.Base.eq_zero_of_isMinusculeWeight_of_hasCartanType_E8`, `RootPairing.Base.exists_not_sum_isMinusculeWeight_of_hasCartanType_E8`, `RootPairing.Base.exists_not_sum_isMinusculeWeight_of_classifiedDynkinType_E8`, `TauCeti.DynkinType.eq_zero_of_isMinusculeWeight_rationalRootSystem_E8`, `TauCeti.DynkinType.not_exists_list_isMinusculeWeight_sum_eq_E8`: sharpness of excluding `E₈`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Indivisible and Unmultipliable Roots and the Non-Reduced Root System `BC_n`

`PaperLib.LinearAlgebra.RootSystem.NonReduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/NonReduced.lean) · 91 public theorems · 25 definitions · 1,150 lines

We classify collinear root multiples in finite crystallographic root pairings in characteristic zero, extract the ambient reduced pairings `P.indivisiblePairing` and `P.unmultipliablePairing` with canonical Weyl group isomorphisms, and construct `bcRootPairing n` (`BC_n`) over `ℚ`.

**Main declarations (`RootPairing`)**

- `IsDivisibleRoot`, `IsIndivisibleRoot`, `indivisibleRoots`, `IsMultipliableRoot`, `IsUnmultipliableRoot`, `unmultipliableRoots`: divisibility/multipliability predicates and sets.
- `not_linearIndependent_root_iff`, `four_smul_root_notMem_range`, `not_isDivisibleRoot_and_isMultipliableRoot`, `isMultipliableRoot_iff_flip_isDivisibleRoot`, `isReduced_iff_indivisibleRoots_eq_univ`, `isReduced_iff_unmultipliableRoots_eq_univ`.
- `indivisiblePairing`, `unmultipliablePairing`, `indivisibleWeylGroupEquiv`, `unmultipliableWeylGroupEquiv`: ambient reduced pairings and Weyl group isomorphisms.
- `IsBCRoot`, `bcRootSet`, `bcRootFinset`, `bcRootPairing`, `bcDualIndexEquiv`, `bcSelfDualEquiv`, `bcIndSimpleVec`, `bcIndSimpleIdx`, `bcIndivisibleBase`, `bcIndivisibleBase_support`, `hasCartanType_bcIndivisibleBase`, `instIsEmptyBaseBcRootPairing`: `BC_n` (`2 * n ^ 2 + 2 * n`).
- `instNontrivialBcRootSubtype`, `exists_isBCRoot_and_not_isBCRoot`, `exists_divisible_indivisible_multipliable_unmultipliable_bcRootPairing`: nontrivial witnesses.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*


### Parabolic Weyl Groups, Kostant Minimal Representatives, and Associate Levi Subsystems

`PaperLib.LinearAlgebra.RootSystem.ParabolicWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ParabolicWeyl.lean) · 110 public theorems · 21 definitions · 1,443 lines

Flags: 1 formalization caveat

Develops the combinatorics and geometry of standard parabolic subsets `J : Set b.support` of a finite reduced crystallographic root pairing `P : RootPairing ι R M N` with base `b : P.Base`: Levi and unipotent radical roots, Kostant minimal right-coset representatives `W^J`, the embedded Levi longest element `w_{L_J}`, the dual Kostant involution `w ↦ w_{L_J} w w₀`, the longest Kostant representative `w^J` and intertwining element `w_J`, associate Levi subsystems `J'` and the length-complementing bijection `W^J ≃ W^{J'}`, reduced-word enumeration of `Φ(P_J)`, the parabolic half-sum `ρ_P` and maximal parabolic grading `γ_P`, direct-sum compatibility, and a concrete `A₂` non-vacuity witness.

**Main declarations**

- Roots: `Base.leviPosRoots`, `Base.unipotentRadicalRoots`, `Base.unipotentRadicalCard`, `Base.leviPosRoots_singleton`, `Base.ncard_leviPosRoots_add_unipotentRadicalCard`.
- Kostant reps & Levi longest: `Base.IsMinimalRightCosetRep`, `Base.isMinimalRightCosetRep_iff_pos`, `Base.length_mul_of_isMinimalRightCosetRep`, `Base.existsUnique_mem_parabolic_mul_isMinimalRightCosetRep`, `Base.leviLongestElement`, `Base.leviLongestElement_mem_parabolic`, `Base.inversions_leviLongestElement`, `Base.leviLongestElement_inv`, `Base.leviLongestElement_sq`, `Base.length_leviLongestElement`, `Base.leviLongestElement_mapsTo_unipotentRadicalRoots`, `Base.leviLongestElement_maps_simple_to_neg_simple`.
- Dual Kostant & associate Levi: `Base.dualKostant`, `Base.dualKostant_isMinimalRightCosetRep`, `Base.dualKostant_involutive`, `Base.length_add_length_dualKostant`, `Base.longestKostantRep`, `Base.intertwiningWeyl`, `Base.longestKostantRep_isMinimalRightCosetRep`, `Base.length_longestKostantRep`, `Base.length_le_unipotentRadicalCard_of_isMinimalRightCosetRep`, `Base.length_eq_unipotentRadicalCard_iff_of_isMinimalRightCosetRep`, `Base.intertwiningWeyl_inv`, `Base.length_intertwiningWeyl`, `Base.inversions_intertwiningWeyl`, `Base.associateLevi`, `Base.intertwiningWeyl_image_simple`, `Base.longestKostantRep_image_simple`, `Base.leviPosRoots_ncard_associateLevi`, `Base.unipotentRadicalCard_associateLevi`, `Base.associateKostantEquiv`, `Base.length_add_length_intertwiningWeyl_mul`.
- Reduced-word enumeration: `Base.wordSuffixProd`, `Base.reducedWordRoot`, `Base.reducedWordRootRev`, `Base.reducedWordRootRev_injective`, `Base.range_reducedWordRootRev_intertwiningWeyl`, `Base.prod_reducedWordRootRev_eq_prod_unipotentRadicalRoots`.
- Parabolic half-sum & grading: `Base.twoLeviWeylVector`, `Base.twoParabolicWeylVector`, `Base.leviWeylVector`, `Base.parabolicWeylVector`, `Base.parabolicWeylVector_eq_sub`, `Base.coroot'_parabolicWeylVector_eq_zero_of_mem`, `Base.coroot'_parabolicWeylVector_pos`, `Base.maximalGradingVec`, `Base.coroot'_maximalGradingVec_eq_zero`, `Base.coroot'_maximalGradingVec_self`, `Base.exists_pos_nat_coroot'_maximalGradingVec`, `Base.unipotentRadicalLevel`, `Base.unipotentRadicalLevel_zero`, `Base.pairwiseDisjoint_unipotentRadicalLevel`, `Base.iUnion_pos_unipotentRadicalLevel`.
- Product & witness: `Base.length_weylGroupProdEquiv`, `Base.isMinimalRightCosetRep_prod_iff`, `Base.a2_maximalParabolic_witness`.

**Sources**: [Kostant 1961](https://doi.org/10.2307/1970237), *Lie Algebra Cohomology and the Generalized Borel-Weil Theorem*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*


### External Orthogonal Direct Sums of Root Pairings, Bases, Cartan Matrices, and Weyl Groups

`PaperLib.LinearAlgebra.RootSystem.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/Prod.lean) · 79 public theorems · 10 definitions · 912 lines

We construct the direct-sum bilinear pairing `LinearMap.prodPairing` over commutative semirings (preserving `LinearMap.IsPerfPair` and `LinearMap.flip`) and the external orthogonal direct sum `RootPairing.prod` of two root pairings over a commutative ring `R` with `2 ≠ 0`. We establish block-diagonal pairings and Coxeter weights, componentwise reflections and coreflections, permanence and reflection of `RootPairing.IsValuedIn`, `RootPairing.IsRootSystem`, and `RootPairing.IsReduced`, reducibility on nontrivial carriers, direct-sum bases `RootPairing.Base.prod` with block-diagonal Cartan matrices and determinant factorization, and the Weyl group isomorphism `RootPairing.weylGroupProdEquiv : P₁.weylGroup × P₂.weylGroup ≃* (P₁.prod P₂).weylGroup`.

**Main declarations**

- `LinearMap.prodPairing`, `LinearMap.IsPerfPair.prodPairing`: direct-sum bilinear pairing and perfection on product modules.
- `RootPairing.prod`, `RootPairing.flip_prod`, `RootPairing.isValuedIn_prod_iff`, `RootPairing.rootSpan_prod`, `RootPairing.corootSpan_prod`, `RootPairing.isRootSystem_prod_iff`, `RootPairing.isReduced_prod_iff`, `RootPairing.not_isIrreducible_prod`: external orthogonal direct sum of root pairings, permanence laws, and reducibility on nontrivial weight spaces.
- `RootPairing.Base.prod`, `RootPairing.Base.prodSupportEquiv`, `RootPairing.Base.cartanMatrixIn_prod_reindex`, `RootPairing.Base.det_cartanMatrixIn_prod`, `RootPairing.Base.det_cartanMatrix_prod`: direct-sum bases and block-diagonal Cartan matrices.
- `RootPairing.Hom.prod`, `RootPairing.Equiv.prod`, `RootPairing.autProdHom`, `RootPairing.map_autProdHom_weylGroup_prod`, `RootPairing.weylGroupProdEquiv`: product morphisms, automorphism product embedding, and Weyl group isomorphism.
- `RootPairing.a1ProdRationalRootSystem`, `RootPairing.exists_nontrivial_isRootSystem_isReduced_not_isIrreducible`: nontrivial rational `A₁ ⊕ A₁` witness separating `IsRootSystem ∧ IsReduced ∧ IsCrystallographic` from `IsIrreducible`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### The Quantum Bruhat Graph of a Finite Weyl Group

`PaperLib.LinearAlgebra.RootSystem.QuantumBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/QuantumBruhat.lean) · 61 public theorems · 4 definitions · 847 lines

This module introduces the quantum Bruhat graph $\mathrm{QBG}(W)$ of a finite reduced crystallographic root pairing `P : RootPairing ι R M N` with base `b : P.Base`, together with the positive-root representative `|α|`, the Bruhat/length/sign correspondence (`lem:ell`), the symmetry of Cartan pairings in simply-laced types, the reflection length formula $\ell(s_\gamma) = 2\mathrm{ht}(\gamma^\vee) - 1$, and the simply-laced quantum-edge characterization $\ell(x s_\gamma) = \ell(x) - \ell(s_\gamma)$.

**Main declarations**

- `TauCeti.posRootAbs`, `TauCeti.posRootAbs_def`, `TauCeti.posRootAbs_of_isPos`, `TauCeti.posRootAbs_of_isNeg`, `TauCeti.isPos_posRootAbs`, `TauCeti.ofIdx_posRootAbs`, `TauCeti.posRootAbs_posRootAbs`, `TauCeti.posRootAbs_reflectionPerm_self`, `TauCeti.height_posRootAbs`, `TauCeti.height_flip_posRootAbs`.
- `TauCeti.IsBruhatEdge`, `TauCeti.isBruhatEdge_iff`, `TauCeti.isBruhatEdge_iff_bruhatCovBy`, `TauCeti.IsQuantumEdge`, `TauCeti.isQuantumEdge_iff`, `TauCeti.not_isQuantumEdge_of_isBruhatEdge`, `TauCeti.QBGEdge`, `TauCeti.qbgEdge_iff`.
- `TauCeti.length_lt_length_mul_ofIdx_iff`, `TauCeti.length_mul_ofIdx_lt_length_iff`, `TauCeti.bruhatStep_mul_ofIdx_iff`, `TauCeti.bruhatStep_mul_ofIdx_left_iff`, `TauCeti.bruhatLE_mul_ofIdx_iff`, `TauCeti.bruhatLE_mul_ofIdx_left_iff`, `TauCeti.IsBruhatEdge.isPos_weylGroupToPerm`, `TauCeti.IsQuantumEdge.not_isPos_weylGroupToPerm`, `TauCeti.length_mul_ofIdx_ge_sub`.
- `TauCeti.pairingIn_comm_of_isSymm_cartanMatrix`, `TauCeti.pairingIn_comm_of_isSimplyLaced_cartanMatrix`, `TauCeti.pairingIn_comm_of_isSimplyLaced`, `TauCeti.pairingIn_mem_neg_one_zero_one_of_comm`, `TauCeti.pairingIn_mem_neg_one_zero_one_of_isSimplyLaced`, `TauCeti.height_flip_eq_height_of_comm`, `TauCeti.intCast_length_ofIdx_eq_two_mul_height_flip_sub_one`, `TauCeti.length_reflection_eq_two_mul_height_sub_one`, `TauCeti.isQuantumEdge_iff_length_add_eq`, `TauCeti.isQuantumEdge_iff_length_eq_sub`.
- Non-vacuity and non-tautology witnesses on `A₂`: `TauCeti.exists_isBruhatEdge_typeA_two`, `TauCeti.exists_isQuantumEdge_typeA_two`, `TauCeti.exists_not_qbgEdge_typeA_two`.

**Sources**: [Brenti, Fomin & Postnikov 1998](https://doi.org/10.48550/arxiv.math/9805079), *Mixed Bruhat operators and Yang-Baxter equations for Weyl groups*; [Postnikov 2004](https://doi.org/10.1090/s0002-9939-04-07614-2), *Quantum Bruhat graph and Schubert polynomials*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Rank-Two ($A_2$) Paths in the Quantum Bruhat Graph

`PaperLib.LinearAlgebra.RootSystem.QuantumBruhatPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/QuantumBruhatPaths.lean) · 49 public theorems · 0 definitions · 1,424 lines

Rank-2 ($A_2$) path combinatorics of the quantum Bruhat graph $\mathrm{QBG}(W)$ for a finite reduced crystallographic root pairing `P : RootPairing ι R M N` with base `b : P.Base` and symmetric integer Cartan pairing `hcomm : ∀ i j, P.pairingIn ℤ i j = P.pairingIn ℤ j i` (including all simply-laced types via `TauCeti.pairingIn_comm_of_isSimplyLaced`).

**Main declarations**

- Local rank-2 root, coroot, and braid identities (`namespace PaperLib`): `PaperLib.ofIdx_reflectionPerm_eq_mul_mul`, `PaperLib.ofIdx_mul_ofIdx_eq_left`, `PaperLib.root_reflectionPerm_of_pairingIn_neg_one`, `PaperLib.coroot_reflectionPerm_of_pairingIn_neg_one`, `PaperLib.coroot'_reflectionPerm_of_pairingIn_neg_one`, `PaperLib.reflectionPerm_comm_of_pairingIn_neg_one`, `PaperLib.ofIdx_braid_of_pairingIn_neg_one`, `PaperLib.ofIdx_mul_ofIdx_eq_right`.
- Rank-2 root, height, and Weyl-group identities: `TauCeti.ofIdx_reflectionPerm_eq_mul_mul`, `TauCeti.ofIdx_mul_ofIdx_eq_left`, `TauCeti.root_reflectionPerm_of_pairingIn_neg_one`, `TauCeti.reflectionPerm_comm_of_pairingIn_neg_one`, `TauCeti.ofIdx_braid_of_pairingIn_neg_one`, `TauCeti.ofIdx_mul_ofIdx_eq_right`, `TauCeti.height_reflectionPerm_of_pairingIn_neg_one`.
- Three-step $A_2$ QBG path characterizations and sign profiles: `TauCeti.qbg_qqq_iff`, `TauCeti.qbg_qqq_signs`, `TauCeti.qbg_bqbq_iff`, `TauCeti.qbg_bqbq_signs`, `TauCeti.qbg_bqbb_iff`, `TauCeti.qbg_bqbb_signs`, `TauCeti.qbg_qbbq_iff`, `TauCeti.qbg_qbbq_signs`, `TauCeti.qbg_bbqq_iff`, `TauCeti.qbg_bbqq_signs`, `TauCeti.qbg_bbqb_iff`, `TauCeti.qbg_bbqb_signs`, `TauCeti.qbg_qbbb_iff`, `TauCeti.qbg_qbbb_signs`, `TauCeti.not_qbg_qbq`, `TauCeti.qbg_bqq_iff`, `TauCeti.qbg_bqq_signs`, `TauCeti.qbg_bbb_iff`, `TauCeti.qbg_bbb_signs`.
- Two-step $A_2$ QBG path equivalences and mutual exclusion: `TauCeti.not_qbg_twoStep_qq_mid`, `TauCeti.not_qbg_twoStep_qq_sum`, `TauCeti.qbg_twoStep_bb_mid_iff`, `TauCeti.qbg_twoStep_bb_sum_iff`, `TauCeti.qbg_twoStep_bb_iff`, `TauCeti.qbg_twoStep_bq_iff`, `TauCeti.qbg_twoStep_qb_iff`, `TauCeti.qbg_twoStep_qq_mid_iff`, `TauCeti.qbg_twoStep_qq_sum_iff`, `TauCeti.qbg_twoStep_qq_iff`, `TauCeti.qbg_twoStep_mid_cases`, `TauCeti.qbg_twoStep_sum_cases`, `TauCeti.qbg_twoStep_iff`, `TauCeti.not_qbg_twoStep_mid_and_sum`.
- Type-$A_2$ counterexample to un-repaired `lem:bbqq`: `TauCeti.exists_counterexample_bbqq_unrepaired_typeA_two`.

**Sources**: [Brenti, Fomin & Postnikov 1998](https://doi.org/10.48550/arxiv.math/9805079), *Mixed Bruhat operators and Yang-Baxter equations for Weyl groups*; [Postnikov 2004](https://doi.org/10.1090/s0002-9939-04-07614-2), *Quantum Bruhat graph and Schubert polynomials*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Restricted Simple Bases and Non-Reducedness

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Base` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Base.lean) · 14 public theorems · 5 definitions · 928 lines

This module constructs canonical simple bases for the reduced extractions of the restricted root system and characterizes non-reducedness (`thm:restricted-root-system-structure` (2c, 4b)):

- `RootPairing.baseOfRootClosure`: constructs a `Q.Base` from a linearly independent finite set of roots whose `ℕ`-cone contains every root or its negation.
- `RootPairing.Base.isIndivisibleRoot_of_mem_restrictedSimpleSet`: every `v ∈ Δ̄` is indivisible.
- `RootPairing.Base.restrictedSimpleBase`: canonical simple base of `(P.restrictedRootPairing hnorm).indivisiblePairing` supported on `Δ̄`.
- `RootPairing.Base.even_repr_of_isUnmultipliableRoot`: parity invariance of multipliable simple root coordinates for unmultipliable restricted roots.
- `RootPairing.Base.unmultipliableSimpleBase`, `RootPairing.Base.coe_coroot_unmultipliableSimpleMap`: canonical simple base of `(P.restrictedRootPairing hnorm).unmultipliablePairing` whose simple coroots agree with `P.unmultipliableRestrictedCoroot`.
- `RootPairing.Base.not_isReduced_restrictedRootPairing_iff`: TFAE characterization of non-reducedness of `P.restrictedRootPairing hnorm`.

**Public declarations** (extracted from source; the module docstring lists none)

`baseOfRootClosure`, `isIndivisibleRoot_of_mem_restrictedSimpleSet`, `restrictedSimpleIndivisibleFinset`, `restrictedSimpleBase`, `unmultipliableSimpleMap`, `unmultipliableSimpleBase`, `coe_coroot_unmultipliableSimpleMap`, `not_isReduced_restrictedRootPairing_iff`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Strong Orthogonality, Coroot Lattice Minimality, and Root Involution Objects

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Basic.lean) · 83 public theorems · 18 definitions · 1,353 lines

This module develops the foundational infrastructure for involutions of root pairings and restricted root systems:

- **Strong orthogonality, long/short roots, and the highest short root**: symmetry, orthogonality, Bourbaki maximal-root uniqueness, Weyl transitivity on equal-length roots, and the strongly orthogonal long-root decomposition of short roots in non-simply-laced non-`G₂` root pairings.
- **Global minimality of the highest coroot**: `Θ^∨` (and `Θ_Q^∨` for non-reduced systems) is the unique minimal nonzero dominant element of the coroot lattice `Q^∨` under the positive coroot cone ordering, together with a sharpness witness showing `0` fails minimality only by vanishing.
- **Root involutions, restricted roots, and restricted coroots**: the central negation automorphism `-id_P`, normal root involutions, anti-fixed weight and coweight submodules `(M^{-σ}, N^{-σ})`, restricted roots `ᾱᵢ`, half-projected restricted roots, restricted coroots `ᾱᵢ^∨`, and unmultipliable restricted coroots `α̂ᵢ^∨`.

**Main declarations**

- `RootPairing.AreStronglyOrthogonal`: strong orthogonality `αᵢ ± αⱼ ∉ R`, `αᵢ ≠ ±αⱼ`.
- `RootPairing.Base.highestShortRoot`: the highest short root `θ` relative to a base and a root-positive form.
- `RootPairing.Base.exists_areStronglyOrthogonal_longRoots_of_isShortRoot`: every short root is half the sum of two strongly orthogonal long roots in non-simply-laced non-`G₂` root pairings.
- `RootPairing.Base.sub_coroot_highestRoot_mem_posRootCone_flip`: global minimality of `Θ^∨` in the coroot lattice `P.corootSpan ℤ`.
- `RootPairing.sub_coroot_highestRoot_unmultipliable_mem_posRootCone`: global minimality of `Θ_Q^∨` for possibly non-reduced crystallographic root systems.
- `RootPairing.negAut`, `RootPairing.IsRootInvolution`, `RootPairing.IsNormalInvolution`: involutive automorphisms of a root pairing and normality.
- `RootPairing.antiFixedWeightSubmodule`, `RootPairing.antiFixedCoweightSubmodule`, `RootPairing.restrictedRoot`, `RootPairing.restrictedRootSet`, `RootPairing.restrictedCoroot`, `RootPairing.unmultipliableRestrictedCoroot`: restricted root and coroot objects on `(M^{-σ}, N^{-σ})`.

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Satake 1960](https://doi.org/10.2307/1969880), *On Representations and Compactifications of Symmetric Riemannian Spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Boundary Simple-Root Sums and Parabolic Weyl Shifts

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Boundary.lean) · 8 public theorems · 0 definitions · 1,219 lines

(`thm:restricted-root-primitivity-minimality` (3))

**Public declarations** (extracted from source; the module docstring lists none)

`sum_pairingIn_highestRoot_eq_two_of_hasCartanType_A`, `sum_pairingIn_highestRoot_eq_two_iff_hasCartanType_A`, `sum_pairingIn_highestRoot_eq_ite`, `sum_pairingIn_restrictedSimpleBase_highestRestrictedRoot`, `toLinearMap_twoLeviWeylVector_restrictedCoroot_eq_zero`, `toLinearMap_twoParabolicWeylVector_restrictedCoroot`, `toLinearMap_leviWeylVector_restrictedCoroot_eq_zero`, `toLinearMap_parabolicWeylVector_restrictedCoroot`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Unit Coefficients of Exceptional Simple Roots in `Θ` and `Θ̄^∨`

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Coefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Coefficients.lean) · 2 public theorems · 0 definitions · 871 lines

This module formalizes:

- `RootPairing.Base.IsExceptionalSimpleRoot.highestRoot_coeff_eq_one`: under a Satake involution `σ` relative to `b`, the coefficient of any exceptional simple root `αᵢ` in the simple-root expansion of `α_Θ` equals `1`.
- `RootPairing.Base.IsExceptionalSimpleRoot.highestRestrictedCoroot_coeff_eq_one`: the coefficient of the unmultipliable simple coroot `α̂ᵢ^∨` in the simple-coroot expansion of `Θ̄^∨` equals `1`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsExceptionalSimpleRoot.highestRoot_coeff_eq_one`, `IsExceptionalSimpleRoot.highestRestrictedCoroot_coeff_eq_one`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Weyl-Ascent Negation Criteria, Exceptional Simple Roots, and Satake Characterization

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Exceptional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Exceptional.lean) · 18 public theorems · 0 definitions · 1,168 lines

This module formalizes `thm:restricted-root-exceptional-coefficients` (1)–(3a):

- **Weyl-ascent negation criteria (1)**: `RootPairing.Base.highestRoot_neg_iff_exists_isLongRoot_neg` and `RootPairing.Base.highestShortRoot_neg_iff_exists_isShortRoot_neg` characterize `σ(Θ) = -Θ` and `σ(θ) = -θ` via the existence of a negated long or short root.
- **Exceptional simple roots (2a–2b)**: `RootPairing.Base.IsExceptionalSimpleRoot.pairingIn_eq_one`, `RootPairing.Base.IsExceptionalSimpleRoot.root_ne_neg`, `RootPairing.Base.IsExceptionalSimpleRoot.two_smul_restrictedRoot_mem`, `RootPairing.Base.IsExceptionalSimpleRoot.satakeDiagramAut`, `RootPairing.Base.not_isReduced_of_isExceptionalInvolution`, `RootPairing.Base.unique_isMultipliableRoot_restrictedSimpleBase`, `RootPairing.Base.IsExceptionalSimpleRoot.eq_or_eq_satakeDiagramAut`, and `RootPairing.Base.isExceptionalInvolution_iff_satakeDiagramAut_ne_of_two_smul_mem`.
- **Satake exceptional characterization (3a)**: `RootPairing.Base.isExceptionalInvolution_tfae_of_not_isReduced` and `RootPairing.Base.isExceptionalInvolution_iff_isSimplyLaced_and_not_isReduced`.

**Public declarations** (extracted from source; the module docstring lists none)

`highestRoot_neg_iff_exists_isLongRoot_neg`, `highestShortRoot_neg_iff_exists_isShortRoot_neg`, `IsExceptionalSimpleRoot.pairingIn_eq_one`, `IsExceptionalSimpleRoot.root_ne_neg`, `IsExceptionalSimpleRoot.two_smul_restrictedRoot_mem`, `IsExceptionalSimpleRoot.satakeDiagramAut`, `not_isReduced_of_isExceptionalInvolution`, `unique_isMultipliableRoot_restrictedSimpleBase`, `IsExceptionalSimpleRoot.eq_or_eq_satakeDiagramAut`, `isExceptionalInvolution_iff_satakeDiagramAut_ne_of_two_smul_mem`, `isExceptionalInvolution_tfae_of_not_isReduced`, `isExceptionalInvolution_iff_isSimplyLaced_and_not_isReduced`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Satake 1960](https://doi.org/10.2307/1969880), *On Representations and Compactifications of Symmetric Riemannian Spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Irreducibility, Highest Restricted Root, and Longest-Element Commutation

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Longest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Longest.lean) · 10 public theorems · 0 definitions · 915 lines

This module formalizes the remaining parts of `thm:restricted-root-system-structure` (2c, 3):

- **Irreducibility & Highest Restricted Root (2c)**:
- `RootPairing.Base.highestRoot_mem_nonFixedRoots`: `Θ ∉ Φ₀` when `P` is irreducible and `Δ₁ ≠ ∅`.
- `RootPairing.Base.restrictedRoot_highestRoot_sub_mem`: `Θ̄ - v ∈ ℕ[Δ̄]` for all `v ∈ Φ̄`.
- `RootPairing.Base.isIrreducible_indivisible_restrictedRootPairing`, `RootPairing.Base.isIrreducible_restrictedRootPairing`, `RootPairing.Base.isIrreducible_unmultipliable_restrictedRootPairing`: irreducibility of `P_{Φ̄}` and its reduced extractions.
- `RootPairing.Base.isUnmultipliableRoot_restrictedRoot_highestRoot` and `RootPairing.Base.highestRoot_unmultipliableSimpleBase_eq`: `Θ̄` is unmultipliable and equals the highest root of `((P_{Φ̄})_{unm}, B̂)`.
- **Longest-Element Commutation & Opposition (3)**:
- `RootPairing.Base.commute_longestElement`: `w₀ * σ = σ * w₀` in `P.Aut`.
- `RootPairing.Base.opposition_mapsTo_compactSimpleSet`: opposition stabilizes `Δ₀`.
- `RootPairing.Base.longestElement_restrictedRoot_highestRoot`: `w₀ • Θ̄ = -Θ̄`.

**Public declarations** (extracted from source; the module docstring lists none)

`highestRoot_mem_nonFixedRoots`, `restrictedRoot_highestRoot_sub_mem`, `isIrreducible_indivisible_restrictedRootPairing`, `isIrreducible_restrictedRootPairing`, `isIrreducible_unmultipliable_restrictedRootPairing`, `isUnmultipliableRoot_restrictedRoot_highestRoot`, `highestRoot_unmultipliableSimpleBase_eq`, `commute_longestElement`, `opposition_mapsTo_compactSimpleSet`, `longestElement_restrictedRoot_highestRoot`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Global Coroot Lattice Minimality for `Θ̄^∨`

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Minimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Minimality.lean) · 2 public theorems · 0 definitions · 147 lines

This module specializes part `(4b)` of `thm:restricted-root-primitivity-minimality` from `PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Basic` directly to the restricted root system `(P.restrictedRootPairing hnorm, b.restrictedSimpleBase hnorm hsplit)` and the highest restricted coroot `Θ̄^∨ = P.restrictedCoroot σ b.highestRoot`:

- `RootPairing.Base.sub_restrictedCoroot_highestRoot_mem_posRootCone`: every nonzero `bInd`-dominant element `p` of `(P.restrictedRootPairing hnorm).corootSpan ℤ` satisfies `p - Θ̄^∨ ∈ posRootCone (Q_unm.flip) (b_unm.flip)`.
- `RootPairing.Base.eq_restrictedCoroot_highestRoot_iff_minimal_dominant`: `Θ̄^∨` is the unique minimal nonzero `bInd`-dominant element of `(P.restrictedRootPairing hnorm).corootSpan ℤ`.

**Public declarations** (extracted from source; the module docstring lists none)

`sub_restrictedCoroot_highestRoot_mem_posRootCone`, `eq_restrictedCoroot_highestRoot_iff_minimal_dominant`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Adjoint Simple Roots, Orthogonal Subsystems, and Primitivity of `Θ̄^∨`

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Primitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Primitivity.lean) · 6 public theorems · 0 definitions · 1,330 lines

This module formalizes parts `(1)` and `(2)`:

- **Adjoint simple roots and orthogonal subsystem `(1)`**: `RootPairing.Base.exists_support_pairingIn_highestRoot_eq_one`, `RootPairing.Base.highestRoot_ne_neg_tfae`, and `RootPairing.Base.stronglyOrthogonal_and_leviComp_of_highestRoot_ne_neg`.
- **Primitivity of `Θ̄^∨` and `2 Θ̄^∨` `(2)`**: `RootPairing.Base.exists_support_pairingIn_restrictedRoot_highestRoot_eq_one`, `RootPairing.Base.restrictedCoroot_highestRoot_indivisible_coweightLattice`, and `RootPairing.Base.two_smul_restrictedCoroot_highestRoot_indivisible_coweightLattice`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_support_pairingIn_highestRoot_eq_one`, `highestRoot_ne_neg_tfae`, `stronglyOrthogonal_and_leviComp_of_highestRoot_ne_neg`, `exists_support_pairingIn_restrictedRoot_highestRoot_eq_one`, `restrictedCoroot_highestRoot_indivisible_coweightLattice`, `two_smul_restrictedCoroot_highestRoot_indivisible_coweightLattice`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Split Involutions, Satake Diagram Automorphisms, and Restricted Root Trichotomy

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Satake` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Satake.lean) · 28 public theorems · 9 definitions · 1,068 lines

This module formalizes split involutions `b.IsSplitInvolution σ`, compact and split simple roots `(Δ₀, Δ₁)`, the Satake diagram automorphism `b.satakeDiagramAut σ = (-id_P) * w_{0, Δ₀} * σ`, Satake involutions `b.IsSatakeInvolution σ`, exceptional simple roots `b.IsExceptionalSimpleRoot σ`, and the domain-level structural properties of normal and split involutions:

- Fixed roots equal the standard Levi subsystem `P.leviSet (b.compactSimpleSet σ)` and every positive non-fixed root maps under `σ` to a negative root.
- `b.satakeDiagramAut σ ∈ b.basedAut`, `(b.satakeDiagramAut σ)^2 = 1`, `σ̄` commutes with `σ`, stabilizes `Δ₀` and `Δ₁`, acts as `-w_{0, Δ₀}` on `Δ₀`, and expands `-α_{σ(i)} = α_{σ̄(i)} + ∑_{k ∈ Δ₀} c_k α_k` with `c_k ∈ ℕ`.
- `P.restrictedRoot σ (σ̄ i) = P.restrictedRoot σ i`, fiber characterization on `Δ₁`, and `R`-linear independence of `Δ̄ = b.restrictedSimpleSet σ`.
- Compact orthogonality `⟨ᾱᵢ, α_k^∨⟩ = 0` (`k ∈ Δ₀`) and positive simple pairings `0 < 2 - ⟨αᵢ, α_{σ(i)}^∨⟩_ℤ` and `0 < 2 - ⟨α_{σ̄(i)}, α_{σ(σ̄(i))}^∨⟩_ℤ`.
- Three-case normal involution trichotomy (`trichotomy_of_isNormalInvolution`), squared-length formulas (`rootForm_restrictedRoot_self_of_*`), multipliability criterion `two_smul_restrictedRoot_mem_iff`, and equal-restriction classification `Base.restrictedRoot_eq_iff_of_ne`.

**Public declarations** (extracted from source; the module docstring lists none)

`compactSimpleSubtype`, `compactSimpleSet`, `splitSimpleSet`, `restrictedSimpleSet`, `IsSplitInvolution`, `satakeDiagramAut`, `IsSatakeInvolution`, `IsExceptionalSimpleRoot`, `IsExceptionalInvolution`, `fixedRoots_eq_leviSet_and_not_isPos_of_isSplitInvolution`, `satakeDiagramAut_mem_basedAut`, `satakeDiagramAut_mapsTo_and_expansion`, `satakeDiagramAut_apply_compact`, `restrictedRoot_satakeDiagramAut`, `restrictedRoot_eq_iff_and_linearIndepOn`, `pairing_restrictedRoot_compact_and_split`, `trichotomy_of_isNormalInvolution`, `rootForm_restrictedRoot_self_of_neg`, `rootForm_restrictedRoot_self_of_pairingIn_zero`, `rootForm_restrictedRoot_self_of_pairingIn_one`, `two_smul_restrictedRoot_mem_iff`, `Base.restrictedRoot_eq_iff_of_ne`

**Sources**: [Satake 1960](https://doi.org/10.2307/1969880), *On Representations and Compactifications of Symmetric Riemannian Spaces*; [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Restricted Root Pairings and Restricted Root Systems

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Structure.lean) · 7 public theorems · 3 definitions · 707 lines

This module formalizes parts (2a–b) (with parts (1a–c, 2a, 4a, 4c) exported from `RestrictedRoot.Satake`):

- **(2a–b)** Diagonal pairing `toLinearMap_restrictedRoot_restrictedCoroot`, perfect anti-fixed pairing (`isPerfPair_antiFixedSubmodules`), the crystallographic restricted root pairing `restrictedRootPairing` on `(M^{-σ}, N^{-σ})` with `σ`-commuting Weyl reflections (`exists_weylGroup_commute_and_smul_restricted`), `instIsRootSystemRestrictedRootPairing`, and the canonical equivalence `restrictedRootPairingEquivHalf` with `halfRestrictedRootPairing`.

**Public declarations** (extracted from source; the module docstring lists none)

`isPerfPair_antiFixedSubmodules`, `toLinearMap_restrictedRoot_restrictedCoroot`, `exists_weylGroup_commute_and_smul_restricted`, `restrictedRootPairing`, `halfRestrictedRootPairing`, `restrictedRootPairingEquivHalf`

**Sources**: [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Concrete Restricted Root System, Satake, and Coroot Examples

`PaperLib.LinearAlgebra.RootSystem.RestrictedRoot.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RestrictedRoot/Witnesses.lean) · 37 public theorems · 3 definitions · 1,476 lines

This module constructs explicit examples on rational root systems under standard Lean axioms (`0` `PaperLib.Meta` imports and `0` `megatheorem` axioms), illustrating key structural phenomena of restricted root systems, strongly orthogonal decompositions, and coroot lattice cones:

1. **Diagram-swap Satake involution on `A₂` (non-reduced, exceptional, rank `1`)**: `PaperLib.DynkinType.a2_swap_mem_diagramSymmetry` shows that the transposition `a2Swap` swapping the two simple nodes of `A₂` is a diagram symmetry; `PaperLib.RootSystem.a2SwapNegAut` (`(-id) * τ`) is a Satake involution on `A₂` whose restricted root system has rank `1`, is non-reduced and exceptional, and satisfies `ᾱ₀ = ᾱ₁ = α₀ + α₁` and `2 ᾱ₀ = Θ̄`.
2. **Negation Satake involution on `A₂` (reduced, non-exceptional, type `A₂`)**: `-id` is a Satake involution on `A₂` whose restricted root system is reduced, non-exceptional, and of Cartan type `A₂`.
3. **Highest short root decomposition on `B₂`**: on the rational `B₂` root system (`α₀` long, `α₁` short), the highest short root `θ = α₀ + α₁` and highest root `Θ = α₀ + 2 α₁` satisfy `2 θ = Θ + α₀` with `Θ` and `α₀` strongly orthogonal long roots.
4. **Incomparable dominant coroots on `A₁ ⊕ A₁`**: the two simple coroots of `A₁ ⊕ A₁` are nonzero dominant integral elements of the coroot lattice with neither difference lying in the positive coroot cone.

**Main definitions**

- `PaperLib.DynkinType.a2Swap`: the transposition swapping the two simple nodes of `A₂`.
- `PaperLib.RootSystem.a2SwapNegAut`: the Satake involution `(-id) * τ` on rational `A₂`.

**Main results**

- `PaperLib.DynkinType.a2_swap_mem_diagramSymmetry`
- `PaperLib.RootSystem.isSatakeInvolution_a2SwapNegAut`, `PaperLib.RootSystem.card_support_restrictedSimpleBase_a2SwapNegAut`, `PaperLib.RootSystem.not_isReduced_restrictedRootPairing_a2SwapNegAut`, `PaperLib.RootSystem.isExceptionalInvolution_a2SwapNegAut`, `PaperLib.RootSystem.two_smul_restrictedRoot_a2SwapNegAut_eq_highestRoot`
- `PaperLib.RootSystem.isSatakeInvolution_negAut_a2`, `PaperLib.RootSystem.isReduced_restrictedRootPairing_negAut_a2`, `PaperLib.RootSystem.not_isExceptionalInvolution_negAut_a2`, `PaperLib.RootSystem.hasCartanType_restrictedSimpleBase_negAut_a2`
- `PaperLib.RootSystem.isLongRoot_simpleZero_B2`, `PaperLib.RootSystem.areStronglyOrthogonal_highestRoot_simpleZero_B2`, `PaperLib.RootSystem.root_highestShortRoot_B2`, `PaperLib.RootSystem.root_highestRoot_B2`, `PaperLib.RootSystem.two_smul_root_highestShortRoot_B2`
- `PaperLib.RootSystem.isDominantIntegral_coroot_inl_a1Prod`, `PaperLib.RootSystem.isDominantIntegral_coroot_inr_a1Prod`, `PaperLib.RootSystem.coroot_inl_sub_inr_notMem_posRootCone_a1Prod`, `PaperLib.RootSystem.coroot_inr_sub_inl_notMem_posRootCone_a1Prod`

**Literature-linked results**

- *theorem, close match* — Theorems and structural examples for Satake involutions on A₂, highest short root decomposition on B₂, and incomparable dominant coroots on A₁ × A₁. (37 declarations; Satake 1960; Araki 1962)

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Satake 1960](https://doi.org/10.2307/1969880), *On Representations and Compactifications of Symmetric Riemannian Spaces*; [Araki 1962](https://openalex.org/W1522432433), *On root systems and an infinitesimal classification of irreducible symmetric spaces*


### Root-String Weight Filtrations and Short-Root Chevalley Arithmetic

`PaperLib.LinearAlgebra.RootSystem.RootStringWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/RootStringWeight.lean) · 65 public theorems · 4 definitions · 1,211 lines

Combinatorial root-string weight filtrations for positive non-simple roots and divisibility of Chevalley root-string coefficients under non-simply-laced root length ratios.

**Main declarations**

- `RootPairing.Base.IsNonSimplePosRoot`, `RootPairing.Base.isNonSimplePosRoot_def`, `RootPairing.Base.isNonSimplePosRoot_iff`, `RootPairing.Base.isNonSimplePosRoot_iff_mem_posRoots`, `RootPairing.Base.isNonSimplePosRoot_iff_two_le_height`, `RootPairing.Base.isNonSimplePosRoot_add`, `RootPairing.Base.isNonSimplePosRoot_map_iff`, `RootPairing.Base.isNonSimplePosRoot_flip_iff`, `RootPairing.Base.exists_mem_support_ne_of_posRoot_ne`, `RootPairing.Base.isNonSimplePosRoot_iff_exists_two_mem_support`, `RootPairing.Base.exists_mem_support_pairingIn_pos`, `RootPairing.Base.exists_mem_support_pairing_pos`: positive non-simple roots and support/pairing characterizations.
- `RootPairing.rankOneStringWeights`, `RootPairing.rankOneStringWeights_def`, `RootPairing.rankOneStringWeights_of_nonneg`, `RootPairing.rankOneStringWeights_of_le_neg_two`, `RootPairing.rankOneStringWeights_neg_one`, `RootPairing.rankOneStringWeights_zero`, `RootPairing.rankOneStringWeights_neg_two`, `RootPairing.rankOneStringWeights_nodup`: explicit rank-1 weight string multisets.
- `RootPairing.Base.root_add_nsmul_isNonSimplePosRoot_of_pairingIn_le_zero`, `RootPairing.Base.isNonSimplePosRoot_of_two_le_pairingIn`, `RootPairing.Base.root_sub_nsmul_isNonSimplePosRoot_of_two_le_pairingIn`, `RootPairing.Base.stepWeightMultiset`, `RootPairing.Base.stepWeightMultiset_def`, `RootPairing.Base.iteratedStepWeights`, `RootPairing.Base.iteratedStepWeights_zero`, `RootPairing.Base.iteratedStepWeights_neg_root_of_isNonSimplePosRoot`, `RootPairing.Base.iteratedStepWeights_neg_root_simple_of_mem`, `RootPairing.Base.iteratedStepWeights_neg_root_simple_of_notMem`, `RootPairing.Base.count_zero_iteratedStepWeights_neg_root_simple_of_mem`, `RootPairing.Base.count_iteratedStepWeights_neg_root_simple_of_notMem`: step pushforward weight multisets and iterated word induction.
- `RootPairing.InvariantForm.dvd_pairingIn_of_apply_root_self_eq_natCast_mul`, `RootPairing.InvariantForm.apply_root_self_ne_of_root_eq_add_of_natCast_mul`, `RootPairing.InvariantForm.apply_root_self_eq_short_of_root_eq_add_of_long`, `RootPairing.InvariantForm.apply_root_self_eq_short_of_root_eq_add_eq_long`, `RootPairing.InvariantForm.chainBotCoeff_add_one_eq_mul_chainTopCoeff_of_apply_root_self_eq`, `RootPairing.InvariantForm.chainCoeff_eq_of_short_add_eq_long`, `RootPairing.InvariantForm.dvd_chainBotCoeff_add_one_of_short_add_eq_long`, `RootPairing.InvariantForm.dvd_chainBotCoeff_add_one_of_isIrreducible`, `RootPairing.InvariantForm.root_add_two_smul_of_length_eq`, `RootPairing.InvariantForm.root_add_two_smul_notMem_range_of_two_lengths_two`, `RootPairing.factorial_dvd_ascFactorial_chainBotCoeff_add_one`, `TauCeti.IsChevalleySystem.dvd_intStructureConstant_of_short_add_eq_long`: short-root Chevalley ideal arithmetic and divisibility.
- `TauCeti.DynkinType.exists_isNonSimplePosRoot_A_two`, `TauCeti.DynkinType.not_isNonSimplePosRoot_simple_A_two`, `TauCeti.DynkinType.iteratedStepWeights_A_two_witness`, `TauCeti.DynkinType.dvd_chainBotCoeff_add_one_B_two`, `TauCeti.DynkinType.root_add_two_smul_notMem_range_B_two`, `TauCeti.DynkinType.dvd_chainBotCoeff_add_one_G_two`, `TauCeti.DynkinType.two_step_short_to_long_G_two`, `TauCeti.DynkinType.not_three_dvd_ascFactorial_two_G_two`: concrete `A₂`, `B₂`, `G₂` witnesses.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*


### Solomon's Theorem, Poincaré Polynomials of Weyl Groups, and Macdonald's Identity

`PaperLib.LinearAlgebra.RootSystem.SolomonPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/SolomonPoincare.lean) · 10 public theorems · 29 definitions · 1,490 lines

Proves Solomon's product formula for the Poincaré polynomial of every finite crystallographic Weyl group in terms of its Coxeter exponents, and deduces both the cleared-denominator and field forms of the Solomon–Macdonald identity.

**Public declarations** (extracted from source; the module docstring lists none)

`simplyConnected_poincarePolynomial_weylCoxeterSystem`, `poincarePolynomial_weylCoxeterSystem`, `macdonald_eq_aeval_poincarePolynomial_cleared`, `aeval_poincarePolynomial_eq_macdonald`, `witness_solomonPoincare_A3`, `witness_solomonPoincare_B3`, `witness_solomonPoincare_D4`, `witness_solomonPoincare_G2`, `witness_solomonPoincare_F4`, `witness_solomonPoincare_E6`

**Sources**: [Solomon 1966](https://doi.org/10.1016/0021-8693(66)90007-x), *The orders of the finite Chevalley groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Closed, Additively Closed, and Standard Levi Root Subsystems

`PaperLib.LinearAlgebra.RootSystem.Subsystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/Subsystem.lean) · 69 public theorems · 18 definitions · 999 lines

Defines symmetric, reflection-closed, additively closed, and standard Levi root subsets `Ψ ⊆ ι`, characterizes perfect complementarity via restricted perfect pairings, proves Bourbaki's closure theorem and automatic field complementarity of root and coroot spans, constructs `P.subsystem` with its Weyl group embedding and induced Levi bases, and exhibits type `A₂` separation witnesses.

**Main declarations**

- `RootPairing.IsSymmetricSet`, `RootPairing.IsReflectionClosed`, `RootPairing.IsAddClosed`, `RootPairing.IsReflectionClosed.reflectionPermEquiv`, `RootPairing.IsAddClosed.isReflectionClosed`
- `LinearMap.isPerfectCompl_iff_isPerfPair_compl₁₂`, `RootPairing.subrootSpan`, `RootPairing.subcorootSpan`, `RootPairing.isPerfectCompl_subrootSpan_subcorootSpan`, `RootPairing.isPerfectCompl_subrootSpan_subcorootSpan_of_linearOrder`
- `RootPairing.subsystem`, `RootPairing.subsystemWeylGroupHom`, `RootPairing.subsystemWeylGroupHom_injective`, `RootPairing.subsystemWeylGroupHom_ofIdx`
- `RootPairing.leviSet`, `RootPairing.Base.IsStandardLevi`, `RootPairing.Base.coroot_mem_span_int_iff_mem_leviSet`, `RootPairing.Base.leviBase`
- `RootPairing.a2HighestRootPair`, `RootPairing.not_isStandardLevi_a2HighestRootPair`, `RootPairing.isStandardLevi_univ_a2`, `RootPairing.not_isSymmetricSet_a2SimpleSingleton`, `RootPairing.not_isReflectionClosed_a2SimpleSingleton`, `RootPairing.not_isAddClosed_a2SimplePair`

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Borel & de Siebenthal 1949](https://doi.org/10.1007/bf02565599), *Les sous-groupes fermés de rang maximum des groupes de Lie clos*; [Dynkin 1957](https://doi.org/10.1090/trans2/006/02), *Semisimple subalgebras of semisimple Lie algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Thickness Weights and Multiplicative Characters on Euclidean Root Pairings

`PaperLib.LinearAlgebra.RootSystem.ThicknessWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/ThicknessWeight.lean) · 105 public theorems · 35 definitions · 1,468 lines

This file develops thickness-weighted root vectors `η`, multiplicative characters `χ₀`, Weyl-invariant thickness parameters `τ`, Poincaré sums `U(q⁻¹)`, and affine-building shell cardinalities `N_λ` for finite crystallographic (possibly non-reduced) Euclidean root pairings `P : RootPairing ι ℝ E E` equipped with a base `b : P.indivisiblePairing.Base`.

**Main declarations (`RootPairing`)**

- `simpleRootsFinset`, `posRootsInd`, `posRootsAll`, `posCorootCone`, `dominantCoweightLE`, `fundamentalSector`, `dominantCoweightCone`, `saturationSet`, `stronglyDominates`, `fundamentalCoweightBasis`, `IsEuclideanPairing`: positive roots, coweight cones, dominance orders, dual fundamental coweight basis in `E`, and Euclidean metric pairings.
- `doubleThickness`, `effThickness`, `IsThicknessParam`, `IsThickParam`: double-root factor `τ_{2α}`, effective thickness `τ_α τ_{2α}^2`, and Weyl-invariant building thickness predicates.
- `thicknessWeight`, `thicknessWeight_eq_indivisible_sum`, `inner_root_le_four_mul_inner_thicknessWeight`, `longestWeylElement`, `longestElement_smul_thicknessWeight`, `inner_thicknessWeight_simpleRoot`, `thicknessWeight_mem_fundamentalSector`, `inner_thicknessWeight_pos_of_mem_posRootsAll`, `inner_thicknessWeight_pos_of_mem_fundamentalSector`, `weyl_smul_thicknessWeight`, `inner_opposition_thicknessWeight`: properties and Weyl shifts of `η`.
- `thicknessChar`, `thicknessChar_eq_prod_rpow`, `thicknessChar_ge_one_of_mem_fundamentalSector`, `poincareSum`, `weylStabilizer`, `shellCard`, `thicknessChar_le_shellCard_and_le_poincareSum`: multiplicative character `χ₀`, Poincaré sums `U(q⁻¹)`, Weyl stabilizers `W_λ`, and shell cardinalities `N_λ`.
- `euclideanA1Pairing`, `euclideanA2Pairing`, `exists_isThickParam_and_not_isThicknessParam_euclideanA1`, `exists_counterexample_inv_weyl_smul_thicknessWeight_euclideanA2`: domain-authentic Euclidean `A₁` and `A₂` witnesses and explicit counterexample to the un-repaired `w⁻¹` inversion set.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Tits Indices, Diagram Symmetries, Serre Torsion Primes, and $p$-Special Elimination

`PaperLib.LinearAlgebra.RootSystem.TitsIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/TitsIndex.lean) · 128 public theorems · 52 definitions · 1,393 lines

Flags: 1 formalization caveat

Combinatorial and group-theoretic theory of Tits indices on `TauCeti.DynkinType` and `TauCeti.DynkinType.diagramSymmetry` in Bourbaki numbering `Fin t.rank` (node `i` at `i - 1`): coprime-part arithmetic and CRT torsion splitting, exact diagram symmetry groups and orders, abstract Tits indices with pro-`p` outer-degree bounds, center exponents / Serre torsion primes / dual Coxeter numbers / Rost orders, and classical & exceptional admissible Tits indices with `p`-special elimination.

**Public declarations** (extracted from source; the module docstring lists none)

`largestCoprimeDivisor`, `largestCoprimeDivisor_def`, `largestCoprimeDivisor_dvd`, `largestCoprimeDivisor_pos`, `coprime_largestCoprimeDivisor`, `dvd_largestCoprimeDivisor`, `largestCoprimeDivisor_mul_div`, `coprime_largestCoprimeDivisor_div`, `largestCoprimeDivisor_eq_of_mul_dvd_pow`, `largestCoprimeDivisor_eq_of_coprime`, `torsionByProdEquiv`, `torsionByProdEquiv_fst_add_snd`, `torsionByProdEquiv_eq_of_add`, `torsionByMulEquiv`, `graphPermA_mem_diagramSymmetry`, `graphPermD_mem_diagramSymmetry`, `graphPermE6_mem_diagramSymmetry`, `trialityPermD4_mem_diagramSymmetry`, `diagramSymmetry_A_eq`, `diagramSymmetry_A_one_eq_bot`, `card_diagramSymmetry_A`, `card_diagramSymmetry_A_one`, `card_diagramSymmetry_B`, `card_diagramSymmetry_C`, `diagramSymmetry_D_eq`, `card_diagramSymmetry_D`, `mem_diagramSymmetry_D4_iff`, `diagramSymmetry_D4_eq_closure`, `card_diagramSymmetry_D4`, `diagramSymmetry_E6_eq`, `card_diagramSymmetry_E6`, `diagramSymmetry_E7_eq_bot`, `card_diagramSymmetry_E7`, `card_diagramSymmetry_E8`, `card_diagramSymmetry_F4`, `card_diagramSymmetry_G2`, `card_diagramSymmetry_dvd_six`, `TitsIndex`, `innerTitsIndex`, `anisotropicKernel` …

**Sources**: [Tits 1966](https://doi.org/10.1090/pspum/009/0224710), *Classification of algebraic semisimple groups*; [Borel & Tits 1965](https://doi.org/10.1007/bf02684375), *Groupes réductifs*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Steinberg 1975](https://doi.org/10.1016/0001-8708(75)90125-5), *Torsion in reductive groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Torsion Primes, Good Springer Exponents, and Rather Good Coefficient Rings

`PaperLib.LinearAlgebra.RootSystem.TorsionPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/TorsionPrime.lean) · 69 public theorems · 6 definitions · 680 lines

This module develops exceptional Dynkin types, good Springer characteristic exponents, Steinberg torsion primes, nilpotent centralizer component-group primes, and rather good and easy coefficient semirings on `TauCeti.DynkinType` and `Finset TauCeti.DynkinType`, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DynkinType.IsExceptional`: predicate carving out the five exceptional Dynkin types (`E6`, `E7`, `E8`, `F4`, `G2`), defined as `¬ t.IsClassical`.
- `PaperLib.DynkinType.IsGoodSpringerChar`: characteristic-exponent hypothesis on a finite set of Dynkin factors `factors` and `p : ℕ` (`p = 1`, or `p` is prime, is a good characteristic for every classical factor in `factors`, and strictly exceeds `t.coxeterNumber` for every exceptional factor in `factors`).
- `PaperLib.DynkinType.torsionPrimes`: Steinberg torsion primes of the simply connected root system of a Dynkin type (`∅` for `A n`, `C n`, `B n` with `n < 3`, and `D n` with `n < 4`; `{2}` for `B n` with `3 ≤ n`, `D n` with `4 ≤ n`, and `G2`; `{2, 3}` for `E6`, `E7`, `F4`; and `{2, 3, 5}` for `E8`).
- `PaperLib.DynkinType.nilpotentCentralizerCompPrimes`: prime divisors of the nilpotent centralizer component groups `A_G(O)` for adjoint groups of a given Dynkin type.
- `PaperLib.DynkinType.IsRatherGoodRing`: predicate asserting that every bad prime of every Dynkin factor in `factors` is a unit in a commutative semiring `Λ`.
- `PaperLib.DynkinType.IsEasyRing`: predicate asserting that `Λ` is rather good for `factors` and the Weyl group order `|W(t)|` of every `t ∈ factors` is a unit in `Λ`.

**Main results**

- `PaperLib.DynkinType.isExceptional_dual_iff`
- `PaperLib.DynkinType.isGoodSpringerChar_of_charZero`, `PaperLib.DynkinType.IsGoodSpringerChar.expChar_is_prime_or_one`, `PaperLib.DynkinType.IsGoodSpringerChar.isGoodCharacteristic_of_mem`, `PaperLib.DynkinType.isGoodSpringerChar_typeA_any`, `PaperLib.DynkinType.isGoodSpringerChar_typeA_of_expChar`
- `PaperLib.DynkinType.isBadPrime_of_mem_torsionPrimes`, `PaperLib.DynkinType.prime_of_mem_torsionPrimes`, `PaperLib.DynkinType.nilpotentCentralizerCompPrimes_eq_badPrimeFinset`, `PaperLib.DynkinType.mem_nilpotentCentralizerCompPrimes_iff_isBadPrime`, `PaperLib.DynkinType.torsionPrimes_subset_nilpotentCentralizerCompPrimes`
- `PaperLib.DynkinType.isRatherGoodRing_iff_isUnit_groupBadPrimeProd`, `PaperLib.DynkinType.isEasyRing_of_isUnit_weylGroupOrder`, `PaperLib.DynkinType.isRatherGoodRing_of_algebra_localization_away`, `PaperLib.DynkinType.isRatherGood_int_typeA`, `PaperLib.DynkinType.isRatherGood_localization_two_classical`, `PaperLib.DynkinType.isRatherGood_localization_thirty_general`

**Sources**: [Steinberg 1975](https://doi.org/10.1016/0001-8708(75)90125-5), *Torsion in reductive groups*; [Humphreys 2011](https://doi.org/10.1090/surv/043), *Conjugacy Classes in Semisimple Algebraic Groups*; [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Springer & Steinberg 1970](https://doi.org/10.1007/bfb0081546), *Conjugacy classes*


### Type-$B_{m+1}$ Weyl Group, Hyperoctahedral Action, Weyl Vector, and Weyl Denominator

`PaperLib.LinearAlgebra.RootSystem.TypeBWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/TypeBWeyl.lean) · 25 public theorems · 9 definitions · 716 lines

Establishes the group-theoretic and root-system foundations for split type-$B_{m+1}$ root systems and odd orthogonal Lie algebras over a field `K` of characteristic zero:

1. **Hyperoctahedral action and sign homomorphism**: faithful linear representation `signedPermLinEquivHom` of `SignedPerm r` on `Fin r → R` over any commutative ring `R` with `2 ≠ 0`, together with the sign homomorphism `signedPermSignHom : SignedPerm r →* ℤˣ`.
2. **Abstract type-$B_{m+1}$ Weyl group isomorphism**: for any crystallographic reduced root pairing whose simple reflections act by adjacent swaps and the last-coordinate sign flip, `weylGroupMulEquivSignedPerm` upgrades the correspondence to a group isomorphism `P.weylGroup ≃* SignedPerm (m + 1)` intertwining the Weyl sign `TauCeti.weylSign` with `signedPermSign`.
3. **Split type-$B_{m+1}$ root system and Weyl denominator identity**: explicit evaluation of simple roots (`typeB_baseSupp_eq`), the Weyl vector `ρ` (`typeB_weylVector_eq`), the Weyl group isomorphism (`typeBWeylGroupMulEquivSignedPerm`), and the Weyl denominator identity `weylDenominator = weylNumerator 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`signedPermLinEquiv`, `signedPermLinEquivHom`, `signedPermLinEquivHom_injective`, `signedPermSign`, `signedPermSignHom`, `adjSwapSignedPerm`, `lastFlipSignedPerm`, `weylToLinEquiv`, `weylToLinEquiv_injective`, `weylGroupMulEquivSignedPerm`, `typeB_baseSupp_eq`, `typeB_weylVector_eq`, `typeB_reflection_baseSupportEquiv`, `typeBWeylGroupMulEquivSignedPerm`, `typeB_weylDenominator_eq_weylNumerator_zero`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Weight Lattices, Fundamental Weights, the Connection Index, and Minuscule Weights

`PaperLib.LinearAlgebra.RootSystem.WeightLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RootSystem/WeightLattice.lean) · 45 public theorems · 5 definitions · 924 lines

Dualizing the coweight lattice `RootPairing.coweightLattice` along `RootPairing.flip` equips the weight space `M` of any root pairing `P` over a commutative ring `R` with its integral weight lattice `P.weightLattice`, the fundamental-weight `R`-basis `b.fundamentalWeightBasis` and `ℤ`-basis `b.weightLatticeBasis` of a root system, the connection-index determinant formula `[Λ_W(P) : Λ_R(P)] = |det C(b)|`, and the order-free arithmetic theory of minuscule weights `P.IsMinusculeWeight` and dominant integral weights `b.IsDominantIntegral`.

**Main declarations**

- `RootPairing.weightLattice`, `RootPairing.weightLattice_def`, `RootPairing.mem_weightLattice`, `RootPairing.coweightLattice_flip`, `RootPairing.weightLattice_flip`: the weight lattice `Λ_W(P) ⊆ M` as a `ℤ`-submodule (`P.flip.coweightLattice`), with membership and flip dualities.
- `RootPairing.root_mem_weightLattice`, `RootPairing.rootSpan_le_weightLattice`, `RootPairing.weylGroup_smul_mem_weightLattice`, `RootPairing.weylGroup_smul_sub_mem_rootSpan`: crystallographic containment `Λ_R(P) ≤ Λ_W(P)`, Weyl-group stability, and displacement modulo `Λ_R(P)`.
- `RootPairing.Base.mem_weightLattice_iff`, `RootPairing.Base.fundamentalWeightBasis`, `RootPairing.Base.fundamentalWeightBasis_def`, `RootPairing.Base.fundamentalWeightBasis_repr`, `RootPairing.Base.toLinearMap_fundamentalWeightBasis_coroot`, `RootPairing.Base.fundamentalWeightBasis_mem_weightLattice`, `RootPairing.Base.reflection_fundamentalWeightBasis`, `RootPairing.Base.weylVector_eq_sum_fundamentalWeightBasis`: simple-coroot integrality, the fundamental-weight `R`-basis `(ϖᵢ)_{i ∈ b.support}`, Kronecker delta pairings, simple reflections `sⱼ(ϖᵢ) = ϖᵢ - δ_{i, j} αⱼ`, and `ρ_b = ∑ i, ϖᵢ`.
- `RootPairing.Base.weightLatticeBasis`, `RootPairing.Base.coe_weightLatticeBasis`, `RootPairing.Base.weightLatticeBasis_repr`, `RootPairing.Base.root_eq_sum_cartanMatrix_smul_fundamentalWeightBasis`, `RootPairing.Base.relIndex_rootSpan_weightLattice`: `ℤ`-basis of `P.weightLattice` in characteristic zero, Cartan-matrix expansion of simple roots, and `[Λ_W(P) : Λ_R(P)] = |det C|`.
- `RootPairing.IsMinusculeWeight`, `RootPairing.isMinusculeWeight_def`, `RootPairing.isMinusculeWeight_iff`, `RootPairing.isMinusculeWeight_iff_mem_pairings`, `RootPairing.isMinusculeWeight_zero`, `RootPairing.IsMinusculeWeight.mem_weightLattice`, `RootPairing.IsMinusculeWeight.neg`, `RootPairing.isMinusculeWeight_neg_iff`, `RootPairing.IsMinusculeWeight.reflection`, `RootPairing.IsMinusculeWeight.weylGroup_smul`, `RootPairing.isMinusculeWeight_weylGroup_smul_iff`, `RootPairing.eq_zero_of_mem_rootSpan_of_isMinusculeWeight`: minuscule weights, symmetry permanence, and order-free triviality on `P.rootSpan ℤ`.
- `RootPairing.Base.IsDominantIntegral`, `RootPairing.Base.isDominantIntegral_def`, `RootPairing.Base.isDominantIntegral_iff`, `RootPairing.Base.isDominantIntegral_zero`, `RootPairing.Base.IsDominantIntegral.mem_weightLattice`, `RootPairing.Base.isDominantIntegral_fundamentalWeightBasis`, `RootPairing.Base.eq_of_isDominantIntegral_of_isMinusculeWeight_of_sub_mem_rootSpan`, `RootPairing.Base.exists_weylGroup_smul_isDominantIntegral`, `RootPairing.Base.isMinusculeWeight_iff_forall_eq_of_isDominantIntegral`, `RootPairing.Base.isMinusculeWeight_iff_eq_zero_or_coroot'_highestRoot_flip_eq_one`: order-free dominant integral weights, coset uniqueness, Weyl orbit dominance, Stembridge's minimality characterization, and the highest-coroot criterion.
- `TauCeti.DynkinType.fundamentalWeightBasis_rationalBase_A_two`, `TauCeti.DynkinType.isMinusculeWeight_fundamentalWeight_A_two`, `TauCeti.DynkinType.not_isDominantIntegral_neg_fundamentalWeight_A_two`, `TauCeti.DynkinType.not_isMinusculeWeight_highestRoot_A_two`, `TauCeti.DynkinType.not_isMinusculeWeight_two_smul_fundamentalWeight_A_two`, `TauCeti.DynkinType.relIndex_rootSpan_weightLattice_A_two`: `A₂` witnesses on `Fin 2 → ℚ`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


