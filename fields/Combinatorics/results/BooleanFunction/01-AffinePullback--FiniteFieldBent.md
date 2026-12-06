# Boolean Function — AffinePullback – FiniteFieldBent

Area `PaperLib.Combinatorics.BooleanFunction` of DeepMind's PaperLib: 97 modules, 4,213 public theorems, 822 definitions. This file is part 1 of 2 (31 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffinePullback` | 15 | Affine Pullbacks and Mod-q Fourier Mass on Boolean Functions |
| `AlgebraicNormalForm` | 134 | Algebraic Normal Form, Boolean Ring Join Calculus, and Dual CNF Encoding |
| `AlmostPerfectNonlinear` | 21 | Almost Perfect Nonlinear Functions, EA/CCZ Equivalence, and Ortho-Derivatives |
| `ApproximateDegree` | 64 | Multilinear Lagrange Interpolation, Approximate Degree, and Linear Programming Duality |
| `BellThreshold` | 9 | Bell's Optimal Constants and $\varepsilon$-Dependent Park–Pham Bounds |
| `BentDegree` | 17 | Rothaus's Algebraic Degree Bound for Bent Functions and Tokareva's Conjecture |
| `BentDuality` | 26 | Bent Boolean Function Duality, Walsh–Hadamard Involutivity, and Recursive Constructions |
| `BentFunction` | 33 | Walsh–Hadamard Transform, Quadratic Bent Functions, and Hyperbolic Block Splitting |
| `BiasedFKN` | 27 | Log-Measure Monotonicity and the Biased Friedgut–Kalai–Naor Theorem |
| `BlockProjectionTail` | 21 | Certificate-Complexity Tail Bounds under Independent Block Projections |
| `BlockSensitivity` | 48 | Block Sensitivity, Composition Amplification, and the Quartic Sensitivity Bound |
| `BooleanCube` | 94 | Boolean Cube Vectors, Uniform Measures, and Linear Forms Modulo $p$ |
| `CNFFormula` | 102 | Boolean CSPs, $k$-CNF Formulas, and Distributive Clause Padding |
| `CNFRename` | 42 | CNF Variable Renaming and Boolean Gadget Clauses |
| `Canalizing` | 39 | Canalizing Boolean Functions, $k$-Canalization, and Canalizing Depth |
| `CanalizingLayers` | 23 | Canalizing Layers, Layer Peeling, and Layer Count Bounds |
| `CanalizingSegments` | 23 | Multivalued Segments, Nested Canalizing Functions, and $\mathbb{Z}/k\mathbb{Z}$ Lifts |
| `CertificateComplexity` | 49 | Certificates, Certificate Complexity, Sensitivity Chains, and Average Sensitivity |
| `CertificateSwitching` | 26 | Certificate-Complexity Switching, Truncated Decision Trees, and Entropy Bounds |
| `ChangLemma` | 9 | Chang's Lemma for Boolean Functions |
| `CharacteristicPoly` | 59 | Integer Characteristic Polynomials of Boolean Functions |
| `ConstantSubspace` | 17 | Constant Affine Subspaces and Parity-Fiber Averaging for Boolean Functions |
| `CriticalIndexRegularity` | 38 | Critical-Index Decision-Tree Regularity Lemma for Multilinear Polynomials |
| `CyclicRegularity` | 39 | Cyclic Fourier Regularity, Dyadic Parity Correlation, and Walsh–Fourier Bridges |
| `CyclicSubgroupRigidity` | 14 | Bounded Bit Supports, Characteristic-Two Monomials, and Cyclic Subgroup-Minus-One Rigidity |
| `DNFFormula` | 100 | Disjunctive Normal Form Formulas, Uniform-Width Normalization, and Dictatorships |
| `DirectionalDerivative` | 116 | Directional Derivatives, Linear Structures, Algebraic Degree, and Extended Affine Equivalence |
| `EssentialVariables` | 47 | Essential Variables, Non-Degenerate Boolean Functions, and Subcube Factorization |
| `ExpectationThreshold` | 81 | Expectation Thresholds, Coupon-Collector Sharpness, and the Park–Pham Theorem |
| `FiniteFieldBent/Basic` | 52 | Finite-Field Forward Differences, Planar Functions, and Bent Functions |
| `FiniteFieldBent/Salem` | 39 | Finite-Field Salem Sets, Uniform Salem Families, Graph Carriers, and Witnesses |

### Affine Pullbacks and Mod-q Fourier Mass on Boolean Functions

`PaperLib.Combinatorics.BooleanFunction.AffinePullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/AffinePullback.lean) · 15 public theorems · 14 definitions · 797 lines

This module develops affine pullbacks of functions on the Boolean cube over `ZMod 2`, cumulative low-degree Fourier mass (both mod-2 and mod-`q`), and noise stability preservation on top of `Cslib.BitString`.

**Main definitions**

- `PaperLib.Combinatorics.BooleanFunction.affineMap`: the $\mathbb{F}_2$-affine map `T(x) = A x ⊕ r` on Boolean cubes.
- `PaperLib.Combinatorics.BooleanFunction.rowSupport`, `PaperLib.Combinatorics.BooleanFunction.outputFanIn`, and `PaperLib.Combinatorics.BooleanFunction.pullbackSupport`: row supports, maximum fan-in $\Delta$, and character pullback support `J(S)`.
- `PaperLib.Combinatorics.BooleanFunction.lowDegreeMass`: cumulative mod-2 Fourier mass up to degree `k`, `∑_{|S| ≤ k} f̂(S)²`.
- `PaperLib.Combinatorics.BooleanFunction.supNorm`: supremum norm on finite Boolean cubes.
- `PaperLib.Combinatorics.BooleanFunction.modQChar`, `PaperLib.Combinatorics.BooleanFunction.modQFourierCoeff`, and `PaperLib.Combinatorics.BooleanFunction.modQLowDegreeMass`: cumulative mod-`q` Fourier mass over `(ι → ZMod q)`.

**Main results**

- `PaperLib.Combinatorics.BooleanFunction.totalDegree_comp_affineMap_le` and `PaperLib.Combinatorics.BooleanFunction.totalDegree_comp_affineMap_perm_eq`: degree expansion `deg(p ∘ T) ≤ Δ * deg(p)` and exact preservation under coordinate permutations.
- `PaperLib.Combinatorics.BooleanFunction.supNorm_comp_le` and `PaperLib.Combinatorics.BooleanFunction.supNorm_comp_bijective_eq`: supremum norm contraction and bijective preservation.
- `PaperLib.Combinatorics.BooleanFunction.lowDegreeMass_comp_perm_eq`, `PaperLib.Combinatorics.BooleanFunction.lowDegreeMass_comp_disjoint_le`, `PaperLib.Combinatorics.BooleanFunction.lowDegreeMass_comp_le_mul_collision`, and `PaperLib.Combinatorics.BooleanFunction.noiseStability_comp_perm_eq`: low-degree Fourier mass and noise stability under affine pullbacks (permutation, disjoint row-supports, and collision-aware bounded fan-in).
- `PaperLib.Combinatorics.BooleanFunction.modQLowDegreeMass_comp_perm_shift_eq`: exact invariance of cumulative mod-`q` Fourier mass under signed coordinate permutations and shifts.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Affine Pullbacks and Mod-q Fourier Mass on Boolean Functions. (15 declarations; O'Donnell 2014)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Algebraic Normal Form, Boolean Ring Join Calculus, and Dual CNF Encoding

`PaperLib.Combinatorics.BooleanFunction.AlgebraicNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/AlgebraicNormalForm.lean) · 134 public theorems · 27 definitions · 1,213 lines

Develops $\mathbb{F}_2$-algebraic bridges for Boolean functions, general Boolean ring join calculus, Zhegalkin / Algebraic Normal Form (ANF) inversion, Post–Quine DNF completeness, and the dual polynomial encoding of clauses and CNF formulas.

**Main declarations**

- `BooleanFunction.boolEquivZMod2`, `BooleanFunction.boolEquivZMod2Dual`, `BooleanFunction.boolFunEquivZMod2`, `BooleanFunction.boolFunEquivZMod2Dual`, `BooleanFunction.asBoolRingEquivZMod2`, `BooleanFunction.asBoolRingFunEquivZMod2`: standard and dual `Bool` ↔ `ZMod 2` bridges and ring isomorphisms.
- `BooleanFunction.boolJoin`, `BooleanFunction.finBoolJoin`, `BooleanFunction.listBoolJoin`, `BooleanFunction.finBoolJoin_eq_sum_of_pairwise_mul_eq_zero`, `BooleanFunction.listBoolJoin_eq_sum_of_pairwise_mul_eq_zero`: Boolean ring join calculus and orthogonal sum reduction.
- `BooleanFunction.mintermPoly`, `BooleanFunction.mintermFun`, `BooleanFunction.IsMultilinearPoly`, `BooleanFunction.anfCoeff`, `BooleanFunction.anfPoly`, `BooleanFunction.eval_anfPoly`, `BooleanFunction.eq_of_isMultilinearPoly_of_eval_eq`, `BooleanFunction.booleanizationMvPolynomialEquiv`, `BooleanFunction.DNFFormula.fullMinterm`, `BooleanFunction.DNFFormula.ofTruthTable`, `BooleanFunction.DNFFormula.computes_ofTruthTable`: Zhegalkin / ANF Möbius inversion, Booleanization isomorphism, and Post–Quine DNF completeness.
- `BooleanFunction.literalDualPoly`, `BooleanFunction.clauseDualPoly`, `BooleanFunction.cnfDualPoly`, `BooleanFunction.literalDualFun`, `BooleanFunction.clauseDualFun`, `BooleanFunction.cnfDualFun`, `BooleanFunction.IsPairwiseComplementary`, `BooleanFunction.IsCNFSatisfiable`, `BooleanFunction.isCNFSatisfiable_iff_exists_cnfDualFun_eq_zero`, `BooleanFunction.cnfDualFun_eq_sum_of_isPairwiseComplementary`, `BooleanFunction.cnfDualFun_eq_mul_of_mem_all`: dual polynomial encoding of clauses and CNFs.

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Carlet, Charpin & Zinoviev 1998](https://doi.org/10.1023/a:1008344232130), *Codes, Bent Functions and Permutations Suitable For DES-like Cryptosystems*; [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*


### Almost Perfect Nonlinear Functions, EA/CCZ Equivalence, and Ortho-Derivatives

`PaperLib.Combinatorics.BooleanFunction.AlmostPerfectNonlinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/AlmostPerfectNonlinear.lean) · 21 public theorems · 3 definitions · 929 lines

Flags: 1 formalization caveat

This module develops characterizations and invariants of almost perfect nonlinear (`Function.IsAPN`) functions between vector spaces over $\mathbb{F}_2 = \mathrm{ZMod}\,2$ and extended affine (`Function.IsEAEquiv`) / Carlet--Charpin--Zinoviev (`Function.IsCCZEquiv`) equivalences, building on `PaperLib.FieldTheory.Finite.DifferentialUniformity` and `PaperLib.FieldTheory.Finite.DifferentialSpectrum`:

- Finite-fiber cardinality (`BooleanFunction.isAPN_iff_card_le_two`), four-sum (`BooleanFunction.isAPN_iff_four_sum`), and quadratic polar-form characterizations (`BooleanFunction.isAPN_iff_polar_eq_zero`, `BooleanFunction.isAPN_iff_ker_polarBilin`).
- Equivalence properties (`BooleanFunction.isEAEquiv_refl`, `BooleanFunction.isEAEquiv_symm`, `BooleanFunction.isEAEquiv_trans`, `BooleanFunction.isEAEquiv_symm_iff`) for `Function.IsEAEquiv`.
- Ortho-derivatives (`BooleanFunction.orthoDerivative`) of quadratic APN maps over finite fields of characteristic $2$, uniqueness and trace-orthogonality (`BooleanFunction.existsUnique_orthoDerivative`, `BooleanFunction.orthoDerivative_ne_zero`, `BooleanFunction.trace_orthoDerivative_mul_polar`, `BooleanFunction.orthoDerivative_eq_of_ne_zero`), and EA-invariance of the full differential spectrum `FiniteField.fullDiffSpectrum` (`BooleanFunction.count_fullDiffSpectrum_eq_card_filter`, `BooleanFunction.isEAEquiv_count_fullDiffSpectrum_eq`, `BooleanFunction.isEAEquiv_fullDiffSpectrum_eq`, `BooleanFunction.orthoDerivative_isEAEquiv`, `BooleanFunction.isEAEquiv_orthoDerivative_fullDiffSpectrum_eq`).
- Quadratic-map bundling of the Gold cube (`BooleanFunction.goldCubeQuadraticMap`) and non-vacuity / sharpness witnesses on $\mathbb{F}_{16} = \mathrm{GaloisField}\,2\,4$ (`BooleanFunction.goldCube_isAPN_galoisField_two_four`, `BooleanFunction.id_not_isAPN_galoisField_two_four`).

**Public declarations** (extracted from source; the module docstring lists none)

`isAPN_iff_card_le_two`, `isAPN_iff_four_sum`, `isAPN_iff_polar_eq_zero`, `isAPN_iff_ker_polarBilin`, `isEAEquiv_refl`, `isEAEquiv_symm`, `isEAEquiv_trans`, `isEAEquiv_symm_iff`, `orthoDerivative`, `orthoDerivative_zero`, `existsUnique_orthoDerivative`, `orthoDerivative_ne_zero`, `trace_orthoDerivative_mul_polar`, `orthoDerivative_eq_of_ne_zero`, `count_fullDiffSpectrum_eq_card_filter`, `isEAEquiv_count_fullDiffSpectrum_eq`, `isEAEquiv_fullDiffSpectrum_eq`, `orthoDerivative_isEAEquiv`, `isEAEquiv_orthoDerivative_fullDiffSpectrum_eq`, `goldCubeQuadraticMap`, `goldCubeQuadraticMap_apply`, `goldCube_isAPN_galoisField_two_four`, `id_not_isAPN_galoisField_two_four`

**Sources**: [Carlet, Charpin & Zinoviev 1998](https://doi.org/10.1023/a:1008344232130), *Codes, Bent Functions and Permutations Suitable For DES-like Cryptosystems*; [Yoshiara 2011](https://doi.org/10.1007/s10801-011-0309-1), *Equivalences of quadratic APN functions*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Multilinear Lagrange Interpolation, Approximate Degree, and Linear Programming Duality

`PaperLib.Combinatorics.BooleanFunction.ApproximateDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/ApproximateDegree.lean) · 64 public theorems · 6 definitions · 725 lines

Flags: 1 formalization caveat

This module formalizes real multivariate polynomial evaluation on the Boolean hypercube $\Omega_\iota = \{0, 1\}^\iota$, multilinear Lagrange basis and interpolating polynomials, the polynomial $\alpha$-approximate degree $\deg_\alpha(f)$, affine sign-encoding invariance, the Walsh polynomial bridge to Walsh–Fourier characters on $\Omega_k = \{0, 1\}^{[k]}$, equivalence with Walsh–Fourier approximate degree, and strong Hahn–Banach linear programming duality:

1. **Real bit encoding and sign bridges**: `Bool.toReal`, negation and idempotence identities, and the bridge `boolSign_eq_one_sub_two_mul_toReal` to `CommunicationComplexity.boolSign`.
2. **Multivariate polynomial evaluation and squarefree monomial expansion**: `evalBool`, algebraic evaluation simp lemmas, and squarefree support expansion `evalBool_eq_sum_support_prod_toReal`.
3. **Multilinear Lagrange basis and interpolating polynomials**: `lagrangeBasisPoly` and `interpPoly` over arbitrary finite index types `[Fintype ι]`, exact Kronecker/pointwise evaluation, and total-degree bounds.
4. **Polynomial approximate degree and affine sign invariance**: `approxDegree` over arbitrary `ι` (with attainment and affine sign invariance over `[Finite ι]`), infimum attainment and antitonicity, affine sign conversion $\deg_{2\alpha}(2 f - 1) = \deg_\alpha(f)$, and constant-function / nonconstancy criteria.
5. **Walsh polynomial bridge, Fourier degree equivalence, and strong LP duality**: `walshPoly`, bounded Walsh–Fourier degree `hasDegreeLE_evalBool`, equality `approxDegree_eq_commApproxDegree` with `CommunicationComplexity.approxDegree`, and strong Hahn–Banach dual witness characterizations `succ_le_approxDegree_iff_exists_isDualWitness`, `exists_isDualWitness`, and `exists_dual_witness_of_le_approxDegree`.

**Main declarations**

- `Bool.toReal`, `BooleanFunction.boolSign_eq_one_sub_two_mul_toReal`: real $\{0, 1\}$ bit encoding and affine bridge $\sigma(b) = 1 - 2\,\rho(b)$ to `CommunicationComplexity.boolSign`.
- `BooleanFunction.evalBool`, `BooleanFunction.evalBool_eq_sum_support_prod_toReal`: evaluation of real multivariate polynomials on $\iota \to \mathrm{Bool}$ and squarefree monomial expansion.
- `BooleanFunction.lagrangeBasisPoly`, `BooleanFunction.interpPoly`: multilinear Lagrange basis and interpolating polynomials on $\Omega_\iota$.
- `BooleanFunction.approxDegree`, `BooleanFunction.isLeast_approxDegree`, `BooleanFunction.approxDegree_two_mul_sub_one`, `BooleanFunction.approxDegree_const`: polynomial $\alpha$-approximate degree $\deg_\alpha(f)$, attainment, affine sign invariance, and constant functions.
- `BooleanFunction.walshPoly`, `BooleanFunction.hasDegreeLE_evalBool`, `BooleanFunction.approxDegree_eq_commApproxDegree`, `BooleanFunction.succ_le_approxDegree_iff_exists_isDualWitness`, `BooleanFunction.exists_isDualWitness`, `BooleanFunction.exists_dual_witness_of_le_approxDegree`: multilinear Walsh polynomials, equivalence with Walsh–Fourier approximate degree, and strong LP duality on $\Omega_k$.

**Sources**: [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Rubinstein 1995](https://doi.org/10.1007/bf01200762), *Sensitivity vs. block sensitivity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Bell's Optimal Constants and $\varepsilon$-Dependent Park–Pham Bounds

`PaperLib.Combinatorics.BooleanFunction.BellThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BellThreshold.lean) · 9 public theorems · 8 definitions · 1,135 lines

Flags: 1 formalization caveat

Finite-combinatorial proofs under standard Lean axioms of Tolson Bell's explicit-constant refinements of the Park–Pham theorem (Bell, *The Electronic Journal of Combinatorics* 30(2), 2023, P2.25):

1. **Minimum $q$-cover cost** (`BooleanFunction.minCoverCost`) and its capped form on finite set families $\mathcal{H} \subseteq \mathcal{P}(X)$.
2. **Optimal-constant Park–Pham threshold bound** (`BooleanFunction.bell_park_pham_criticalProb` and `BooleanFunction.criticalProb_le_bell`): for every finite ground type $X$ and every nontrivial upper set $\mathcal{F} \subseteq \mathcal{P}(X)$, $$q(\mathcal{F}) \le p_c(\mathcal{F}) \le 8\,q(\mathcal{F})\,\log_2\bigl(2\ell_0(\mathcal{F})\bigr).$$
3. **$\varepsilon$-dependent high-probability Park–Pham bound** (`BooleanFunction.bell_park_pham_eps_bound`): for every finite ground type $X$, every nontrivial upper set $\mathcal{F} \subseteq \mathcal{P}(X)$, every $\varepsilon \in (0, 1)$, and every $p \in [0, 1]$ with $p > 48\,q(\mathcal{F})\,\log_2(\ell_0(\mathcal{F}) / \varepsilon)$, $$\mu_p(\mathcal{F}) > 1 - \varepsilon.$$

**Main declarations**

- `BooleanFunction.minCoverCost`, `BooleanFunction.minCoverCost_def`, `BooleanFunction.minCoverCost_le_of_cover`, `BooleanFunction.exists_cover_eq_minCoverCost`, `BooleanFunction.lt_minCoverCost_of_not_isPSmall`
- `BooleanFunction.maxMinimalCard_pos`
- `BooleanFunction.criticalProb_le_bell`, `BooleanFunction.bell_park_pham_criticalProb`, `BooleanFunction.one_half_lt_pBiasedMeasure_of_bell`
- `BooleanFunction.bell_park_pham_eps_bound`

**Sources**: [Bell 2023](https://doi.org/10.37236/11600), *The Park-Pham Theorem with Optimal Convergence Rate*; [Park & Pham 2023](https://doi.org/10.1090/jams/1028), *A proof of the Kahn-Kalai conjecture*; [Alweiss, Lovett, Wu & Zhang 2021](https://doi.org/10.4007/annals.2021.194.3.5), *Improved bounds for the sunflower lemma*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*


### Rothaus's Algebraic Degree Bound for Bent Functions and Tokareva's Conjecture

`PaperLib.Combinatorics.BooleanFunction.BentDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BentDegree.lean) · 17 public theorems · 8 definitions · 931 lines

Flags: states conjecture(s)

This module develops the $\mathbb{F}_2$-valued Walsh–Hadamard bridge for bent Boolean functions, explicit Algebraic Normal Form (ANF) degree characterizations and degree-bounded counting, Rothaus's algebraic degree bound for bent functions in $n \ge 4$ variables (with sharpness at $n = 2$), and Tokareva's bent-sum decomposition conjecture:

1. **$\mathbb{F}_2$–`Bool` bent bridge and even-dimension parity**: `BooleanFunction.zmod2FunEquivBoolFun` identifying $(\mathrm{Fin}\,n \to \mathbb{Z}/2\mathbb{Z}) \to \mathbb{Z}/2\mathbb{Z}$ with $(\mathrm{Fin}\,n \to \mathrm{Bool}) \to \mathrm{Bool}$, the unnormalized $\mathbb{F}_2$ Walsh–Hadamard transform `BooleanFunction.walshHadamardZMod2`, the spectral flatness equivalence `BooleanFunction.isBentFunction_zmod2FunEquivBoolFun_iff`, and even-dimension parity `BooleanFunction.even_of_isBentFunction`.
2. **ANF coefficient characterization of algebraic degree and counting**: universe-polymorphic identification of `BooleanFunction.algebraicDegree` as the supremum of cardinalities of nonzero `BooleanFunction.anfCoeff` supports (`BooleanFunction.algebraicDegree_eq_sup_card_anfCoeff`), the vanishing criterion `BooleanFunction.algebraicDegree_le_iff_anfCoeff`, and the exact count $2^{\sum_{i=0}^d \binom{|\sigma|}{i}}$ of Boolean functions of algebraic degree at most $d$ (`BooleanFunction.card_filter_algebraicDegree_le`).
3. **Rothaus's algebraic degree bound**: `BooleanFunction.algebraicDegree_le_half_of_isBentFunction` proving $\deg(b) \le n / 2$ for every bent Boolean function $b$ in $n \ge 4$ variables (O. S. Rothaus, *J. Combin. Theory Ser. A* 20(3), 1976, pp. 300–305), together with sharpness at $n = 2$ (`BooleanFunction.algebraicDegree_eq_two_of_isBentFunction_fin_two`).
4. **Tokareva's bent-sum decomposition conjecture**: the open-conjecture predicate `BooleanFunction.TokarevaBentSumConjecture` (N. Tokareva, *Adv. Math. Commun.* 5(4), 2011, pp. 609–621), its unconditional base case at $n = 2$ (`BooleanFunction.tokarevaBentSumConjecture_two`), its failure in odd dimensions (`BooleanFunction.not_tokarevaBentSumConjecture_of_odd`), and the conditional cardinality lower bound `BooleanFunction.two_pow_sum_choose_le_sq_card_bent_of_tokareva`.

**Main declarations**

- `BooleanFunction.zmod2FunEquivBoolFun`, `BooleanFunction.walshHadamardZMod2`, `BooleanFunction.walshHadamardTransform_zmod2FunEquivBoolFun`, `BooleanFunction.isBentFunction_zmod2FunEquivBoolFun_iff`, `BooleanFunction.even_of_isBentFunction`: $\mathbb{F}_2$ Walsh–Hadamard bridge and parity of bent function dimension.
- `BooleanFunction.algebraicDegree_eq_sup_card_anfCoeff`, `BooleanFunction.algebraicDegree_le_iff_anfCoeff`, `BooleanFunction.card_filter_algebraicDegree_le`: ANF support degree characterization and exact count of degree-bounded Boolean functions.
- `BooleanFunction.algebraicDegree_le_half_of_isBentFunction`, `BooleanFunction.algebraicDegree_eq_two_of_isBentFunction_fin_two`: Rothaus's algebraic degree bound for $n \ge 4$ and sharpness at $n = 2$.
- `BooleanFunction.TokarevaBentSumConjecture`, `BooleanFunction.tokarevaBentSumConjecture_two`, `BooleanFunction.not_tokarevaBentSumConjecture_of_odd`, `BooleanFunction.two_pow_sum_choose_le_sq_card_bent_of_tokareva`: Tokareva's bent-sum conjecture, base-case verification, odd-dimension separation, and conditional lower bound.

**Literature-linked results**

- *conjecture, exact match* — Open Tokareva bent-sum decomposition conjecture parameterized by dimension n, asserting that every Boolean function of algebraic degree at most n/2 is a sum of two bent functions. (1 declaration; Tokareva 2011; Carlet & Mesnager 2015)

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [Tokareva 2011](https://doi.org/10.3934/amc.2011.5.609), *On the number of bent functions from iterative constructions: lower bounds and hypotheses*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Bent Boolean Function Duality, Walsh–Hadamard Involutivity, and Recursive Constructions

`PaperLib.Combinatorics.BooleanFunction.BentDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BentDuality.lean) · 26 public theorems · 4 definitions · 464 lines

This module extends `PaperLib.Combinatorics.BooleanFunction.BentFunction` with real-valued Walsh–Hadamard duality, character orthogonality and block factorization, the dual characterization of bent Boolean functions, and explicit recursive bent constructions in every even dimension:

1. **Walsh character orthogonality, block factorization, and real-valued Walsh–Hadamard transform**: evaluation on the all-`false` vector (`BooleanFunction.walshChar_boolSupport_zero`), block factorization across `Fin (n₁ + n₂)` (`BooleanFunction.walshChar_boolSupport_add`, `BooleanFunction.walshChar_boolSupport_addCases`), character orthogonality (`BooleanFunction.sum_walshChar_boolSupport_mul`), the normalized real-valued Walsh–Hadamard transform `BooleanFunction.walshHadamardTransformReal`, Plancherel and Parseval identities (`BooleanFunction.sum_walshHadamardTransformReal_mul`, `BooleanFunction.sum_walshHadamardTransformReal_sq`, `BooleanFunction.sum_walshHadamardTransform_mul`), and pointwise involutivity (`BooleanFunction.walshHadamardTransformReal_involutive`).
2. **Bent function duality and unnormalized spectral flatness**: the unit-magnitude sign characterization (`BooleanFunction.abs_eq_one_iff_exists_boolSign`), existence of a Boolean Walsh–Hadamard dual (`BooleanFunction.isBentFunction_iff_exists_dual`), duality reciprocity and closure under duality (`BooleanFunction.walshHadamardTransform_dual_of_dual`, `BooleanFunction.isBentFunction_dual_of_dual`), and unnormalized spectral flatness (`BooleanFunction.abs_sum_boolSign_mul_walshChar_of_isBentFunction`).
3. **Canonical bent constructions, direct sums, and even-dimension existence**: the self-dual $2$-variable conjunction `BooleanFunction.andTwoBent`, direct sums of Boolean functions (`BooleanFunction.directSumBent`) with multiplicativity of the normalized Walsh–Hadamard transform (`BooleanFunction.walshHadamardTransform_directSumBent`) and closure of bentness (`BooleanFunction.isBentFunction_directSumBent`), the recursive quadratic inner-product family `BooleanFunction.innerProdBent`, and existence of bent Boolean functions in every even dimension $2m$ (`BooleanFunction.exists_isBentFunction`).

**Main declarations**

- `BooleanFunction.walshChar_boolSupport_zero`, `BooleanFunction.walshChar_boolSupport_add`, `BooleanFunction.walshChar_boolSupport_addCases`, `BooleanFunction.sum_walshChar_boolSupport_mul`: Walsh character evaluation on zero, block factorization across `Fin (n₁ + n₂)`, and orthogonality.
- `BooleanFunction.walshHadamardTransformReal`, `BooleanFunction.sum_walshHadamardTransformReal_mul`, `BooleanFunction.sum_walshHadamardTransformReal_sq`, `BooleanFunction.sum_walshHadamardTransform_mul`, `BooleanFunction.walshHadamardTransformReal_involutive`: real-valued normalized Walsh–Hadamard transform, Plancherel and Parseval identities, and involutivity.
- `BooleanFunction.abs_eq_one_iff_exists_boolSign`, `BooleanFunction.isBentFunction_iff_exists_dual`, `BooleanFunction.walshHadamardTransform_dual_of_dual`, `BooleanFunction.isBentFunction_dual_of_dual`, `BooleanFunction.abs_sum_boolSign_mul_walshChar_of_isBentFunction`: dual bent function characterization, reciprocity, and unnormalized spectral flatness.
- `BooleanFunction.andTwoBent`, `BooleanFunction.walshHadamardTransform_andTwoBent`, `BooleanFunction.isBentFunction_andTwoBent`, `BooleanFunction.directSumBent`, `BooleanFunction.walshHadamardTransform_directSumBent`, `BooleanFunction.isBentFunction_directSumBent`, `BooleanFunction.innerProdBent`, `BooleanFunction.isBentFunction_innerProdBent`, `BooleanFunction.exists_isBentFunction`: canonical $2$-variable bent function, direct sums, inner-product bent functions, and even-dimension existence.

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [McFarland 1973](https://doi.org/10.1016/0097-3165(73)90031-9), *A family of difference sets in non-cyclic groups*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Walsh–Hadamard Transform, Quadratic Bent Functions, and Hyperbolic Block Splitting

`PaperLib.Combinatorics.BooleanFunction.BentFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BentFunction.lean) · 33 public theorems · 5 definitions · 877 lines

This module formalizes the normalized Walsh–Hadamard transform and bent Boolean functions on the $m$-dimensional Boolean hypercube, the recursive hyperbolic-plane block decomposition over $\mathbb{F}_2^{n+2}$, the level-set recurrence of quadratic-plus-linear forms, and the affine Hamming weight distributions and Walsh–Hadamard bentness of Rifà–Zinoviev weight-modulo-$4$ Boolean functions:

1. **Normalized Walsh–Hadamard transform and bent Boolean functions**: `BooleanFunction.walshHadamardTransform`, symmetry of `CommunicationComplexity.walshChar` across `BooleanFunction.boolSupport`, the unnormalized `CommunicationComplexity.walshCoeff` bridge, the Parseval identity `BooleanFunction.sum_walshHadamardTransform_sq`, the bentness predicate `BooleanFunction.IsBentFunction`, and non-bentness of constant functions for $m \ge 1$.
2. **Hyperbolic plane block splitting and quadratic-plus-linear forms**: the linear isomorphism `BooleanFunction.symplecticBlockSplit` ($\Phi_n : \mathbb{F}_2^{n+2} \simeq_{\mathbb{F}_2} \mathbb{F}_2^n \times \mathbb{F}_2^2$), orthogonal block splitting of `BooleanFunction.offDiagSymplecticForm`, the quadratic-plus-linear form `BooleanFunction.quadLinearForm` ($q_c(x) = q_{\mathrm{up}}(x) + c\,\ell_m(x)$), and its level-set cardinality recurrence and even-dimension spectrum $2^{m-1} \pm 2^{m/2 - 1}$.
3. **Affine Hamming weight distributions and Walsh–Hadamard bentness**: exact affine Hamming weight spectra of $f_{i_1, i_2}(x) + a \cdot x + b$ for odd-difference residue pairs ($2^{m-1} \pm 2^{m/2 - 1}$) and degree-$1$ pairs $f_{1, 3}$ and $f_{0, 2}$ ($\{0, 2^{m-1}\}$ and $\{2^{m-1}, 2^m\}$), the coordinate encoding equivalence `BooleanFunction.boolVecEquivZMod2`, the unnormalized Walsh–Hamming weight identity `BooleanFunction.sum_boolSign_mul_walshChar_eq_two_pow_sub_two_mul_hammingNorm`, and bentness of weight-modulo-$4$ Boolean functions `BooleanFunction.isBentFunction_weightModFourBool` alongside nontrivial witnesses on $\mathrm{Fin}\,2 \to \mathrm{Bool}$.

**Main declarations**

- `BooleanFunction.walshHadamardTransform`, `BooleanFunction.sum_walshHadamardTransform_sq`, `BooleanFunction.IsBentFunction`, `BooleanFunction.not_isBentFunction_const`: normalized Walsh–Hadamard transform, Parseval identity, bent Boolean functions, and non-bentness of constant functions.
- `BooleanFunction.symplecticBlockSplit`, `BooleanFunction.offDiagSymplecticForm_symplecticBlockSplit_symm`, `BooleanFunction.offDiagSymplecticForm_symplecticBlockSplit`, `BooleanFunction.quadLinearForm`, `BooleanFunction.quadLinearForm_symplecticBlockSplit_symm`, `BooleanFunction.card_filter_quadLinearForm_add_two`, `BooleanFunction.card_filter_quadLinearForm_even_eq`: hyperbolic-plane block decomposition and quadratic-plus-linear level-set recurrences.
- `BooleanFunction.hammingNorm_weightModFourBool_add_dotProduct_add_const_eq`, `BooleanFunction.exists_hammingNorm_weightModFourBool_add_dotProduct_eq_sub`, `BooleanFunction.exists_hammingNorm_weightModFourBool_add_dotProduct_eq_add`, `BooleanFunction.hammingNorm_weightModFourBool_one_three_add_dotProduct_eq_ite`, `BooleanFunction.hammingNorm_weightModFourBool_zero_two_add_dotProduct_eq_ite`: affine Hamming weight distributions of weight-modulo-$4$ functions.
- `BooleanFunction.boolVecEquivZMod2`, `BooleanFunction.sum_boolSign_mul_walshChar_eq_two_pow_sub_two_mul_hammingNorm`, `BooleanFunction.sum_boolSign_weightModFourBool_mul_walshChar_eq`, `BooleanFunction.isBentFunction_weightModFourBool`, `BooleanFunction.exists_isBentFunction_fin_two`, `BooleanFunction.exists_not_isBentFunction_fin_two`: coordinate encoding bijection, Walsh–Hamming weight bridge, bentness of weight-modulo-$4$ functions, and $\mathrm{Fin}\,2 \to \mathrm{Bool}$ witnesses.

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Log-Measure Monotonicity and the Biased Friedgut–Kalai–Naor Theorem

`PaperLib.Combinatorics.BooleanFunction.BiasedFKN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BiasedFKN.lean) · 27 public theorems · 7 definitions · 1,201 lines

Structural theory for set families $\mathcal{F} \subseteq \mathcal{P}(X)$ under the $p$-biased product measure $\mu_p$ on a finite ground type $X$:

1. **Principal stars, anti-stars, and monotone separation**: dictator stars $\mathcal{S}_x = \{A \subseteq X \mid x \in A\}$ (`BooleanFunction.principalStar`) and anti-stars $\mathcal{A}_x = \{A \subseteq X \mid x \notin A\}$ (`BooleanFunction.principalAntiStar`) have $\mu_p$-measures $p$ and $1 - p$, and every upward-closed family satisfies $\mu_p(\mathcal{F} \triangle \mathcal{A}_x) \ge \min(p, 1 - p)$ (`BooleanFunction.min_le_pBiasedMeasure_symmDiff_principalAntiStar`).
2. **Log-measure comparison for increasing families**: for $0 < p \le q < 1$ and upward-closed $\mathcal{F}$, $\mu_p(\mathcal{F}) \le \mu_q(\mathcal{F})^{\log p / \log q}$ (`BooleanFunction.pBiasedMeasure_le_rpow_div_log_of_isUpperSet`) via the two-point power inequality (`BooleanFunction.twoPoint_pBiased_rpow_le`), with equality on principal upper sets (`BooleanFunction.pBiasedMeasure_principalUpper_eq_rpow_div_log`) and a non-monotone counterexample (`BooleanFunction.exists_not_isUpperSet_pBiasedMeasure_gt_rpow_div_log`).
3. **Kindler–Safra $p$-biased Friedgut–Kalai–Naor (FKN) theorem**: any family with degree-$\ge 2$ Fourier tail `BooleanFunction.pBiasedFourierTail` at most $\varepsilon$ lies within $\mu_p$-symmetric difference $O_p(\varepsilon)$ of $\emptyset$, `Set.univ`, a star, or an anti-star (`BooleanFunction.exists_dictator_or_const_of_pBiasedFourierTail_le`), and for upward-closed families anti-stars absorb into constants (`BooleanFunction.exists_star_or_const_of_isUpperSet_pBiasedFourierTail_le`).

**Main declarations**

- `BooleanFunction.principalStar`, `BooleanFunction.principalAntiStar`, `BooleanFunction.pBiasedMeasure_principalStar`, `BooleanFunction.pBiasedMeasure_principalAntiStar`, `BooleanFunction.min_le_pBiasedMeasure_symmDiff_principalAntiStar`
- `BooleanFunction.twoPoint_pBiased_rpow_le`, `BooleanFunction.pBiasedMeasure_le_rpow_div_log_of_isUpperSet`, `BooleanFunction.pBiasedMeasure_principalUpper_eq_rpow_div_log`, `BooleanFunction.exists_not_isUpperSet_pBiasedMeasure_gt_rpow_div_log`
- `BooleanFunction.pBiasedFourierTail`, `BooleanFunction.pBiasedFourierTail_nonneg`, `BooleanFunction.pBiasedFourierTail_principalStar_eq_zero`, `BooleanFunction.exists_isUpperSet_pBiasedFourierTail_pos`, `BooleanFunction.pBiasedExpect_pow_four_le_of_degree_le_two`
- `BooleanFunction.biasedFKNConst`, `BooleanFunction.biasedFKNConst_pos`, `BooleanFunction.monotoneBiasedFKNConst`, `BooleanFunction.monotoneBiasedFKNConst_pos`, `BooleanFunction.exists_dictator_or_const_of_pBiasedFourierTail_le`, `BooleanFunction.exists_star_or_const_of_isUpperSet_pBiasedFourierTail_le`

**Sources**: [Friedgut, Kalai & Naor 2002](https://doi.org/10.1016/s0196-8858(02)00024-6), *Boolean functions whose Fourier transform is concentrated on the first two levels*; [Friedgut 1998](https://doi.org/10.1007/pl00009809), *Boolean Functions With Low Average Sensitivity Depend On Few Coordinates*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Certificate-Complexity Tail Bounds under Independent Block Projections

`PaperLib.Combinatorics.BooleanFunction.BlockProjectionTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BlockProjectionTail.lean) · 21 public theorems · 15 definitions · 1,447 lines

This module proves a general tail bound on the 1-certificate complexity of a width-`W` CNF formula under a product of `K` independent single-free-leaf block projections (`BlockProj`). Whenever every width-`W` DNF supported on `r` blocks (`1 ≤ r ≤ W`) accepts and is sensitive to all `r` blocks with probability at most `2 ^ (-γ * r)` uniformly over free values, the probability that the projected CNF accepts a fixed input `z` with 1-certificate complexity exceeding `q` is at most `∑_{Λ = ⌈(q+1)/(2W+1)⌉}^K 2 ^ (-(γ - 2 log₂ K) * Λ)`.

**Main definitions**

- `PaperLib.BooleanFunction.BlockProj`: single-block projection with one free leaf and fixed values on all other leaves.
- `PaperLib.BooleanFunction.applyBlockProjs`, `PaperLib.BooleanFunction.projectClause`, `PaperLib.BooleanFunction.projectCNF`: applying and projecting CNFs through block projections.
- `PaperLib.BooleanFunction.clauseBlockSupport`, `PaperLib.BooleanFunction.clauseSatSet`: block support `B(c)` and satisfying coordinate set `S(c)` of a clause.
- `PaperLib.BooleanFunction.flipOn`, `PaperLib.BooleanFunction.IsSensitiveOnBlocks`: block sensitivity for DNF formulas.

**Main results**

- `PaperLib.BooleanFunction.isOneCertificate_projectCNF_iff`: transversal characterization of 1-certificates of a projected CNF.
- `PaperLib.BooleanFunction.card_disjoint_families_le`: at most `K ^ (2 * Λ)` families of pairwise disjoint nonempty subsets of `Fin K` have union cardinality `Λ`.
- `PaperLib.BooleanFunction.certOne_tail_of_sensitivity_bound`: certificate-complexity tail bound under independent single-free-leaf block projections.

**Sources**: [Håstad, Rossman, Servedio & Tan 2017](https://doi.org/10.1145/3095799), *An Average-Case Depth Hierarchy Theorem for Boolean Circuits*; [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*


### Block Sensitivity, Composition Amplification, and the Quartic Sensitivity Bound

`PaperLib.Combinatorics.BooleanFunction.BlockSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BlockSensitivity.lean) · 48 public theorems · 8 definitions · 963 lines

This module (`PaperLib.Combinatorics.BooleanFunction.BlockSensitivity`) develops block flips $x^S$, sensitive disjoint block families, pointwise and global block sensitivity $\mathrm{bs}(f, x)$ and $\mathrm{bs}(f)$, the Minsky--Papert / Nisan--Szegedy coarse polynomial bound $\mathrm{bs}(f) \le 16\,\deg(f)^2$, Boolean function composition and Tal's sharp amplification $\mathrm{bs}(f) \le \deg(f)^2$, and Hao Huang's quartic block sensitivity theorem $\mathrm{bs}(f) \le s(f)^4$. All results are proved under standard Lean axioms inside `namespace PaperLib`.

**Main declarations**

- `PaperLib.BooleanFunction.flipBlock`, `PaperLib.BooleanFunction.flipBlockEquiv`: block negation $x^S$ flipping all coordinates in $S \subseteq \iota$.
- `PaperLib.BooleanFunction.IsSensitiveBlockFamily`, `PaperLib.BooleanFunction.pointwiseBlockSensitivity`, `PaperLib.BooleanFunction.blockSensitivity`: sensitive disjoint block families and local/global block sensitivity.
- `PaperLib.BooleanFunction.booleanSensitivity_le_blockSensitivity`, `PaperLib.BooleanFunction.blockSensitivity_le_sixteen_mul_realDegree_sq`: $s(f) \le \mathrm{bs}(f)$ and the coarse bound $\mathrm{bs}(f) \le 16\,\deg(f)^2$.
- `PaperLib.BooleanFunction.compBoolFun`, `PaperLib.BooleanFunction.realDegree_compBoolFun_le`, `PaperLib.BooleanFunction.mul_le_pointwiseBlockSensitivity_compBoolFun_false`: Boolean composition degree submultiplicativity and zero-input block-sensitivity supermultiplicativity.
- `PaperLib.BooleanFunction.blockSensitivity_le_realDegree_sq`, `PaperLib.BooleanFunction.blockSensitivity_le_two_mul_realDegree_sq`: Tal's bound $\mathrm{bs}(f) \le \deg(f)^2$ and Nisan--Szegedy's bound $\mathrm{bs}(f) \le 2\,\deg(f)^2$.
- `PaperLib.BooleanFunction.blockSensitivity_le_booleanSensitivity_pow_four`, `PaperLib.BooleanFunction.blockSensitivity_le_booleanSensitivity_pow_four_fin`: Huang's quartic block sensitivity bound $\mathrm{bs}(f) \le s(f)^4$.

**Literature-linked results**

- *theorem, close match* — Proves dominance of sensitivity by block sensitivity, quadratic upper bounds on block sensitivity in terms of real multilinear polynomial degree, and polynomial upper bounds on block sensitivity in terms of sensitivity. (48 declarations; Nisan & Szegedy 1992; Rubinstein 1995; Gotsman & Linial 1992)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Rubinstein 1995](https://doi.org/10.1007/bf01200762), *Sensitivity vs. block sensitivity of Boolean functions*; [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Gotsman & Linial 1992](https://doi.org/10.1016/0097-3165(92)90060-8), *The equivalence of two problems on the cube*


### Boolean Cube Vectors, Uniform Measures, and Linear Forms Modulo $p$

`PaperLib.Combinatorics.BooleanFunction.BooleanCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/BooleanCube.lean) · 94 public theorems · 14 definitions · 1,125 lines

This module develops the foundational finite-probability, subset-density, and linear-form metric infrastructure on the Boolean hypercube $\{0, 1\}^\iota$ modulo $p$:

1. **Boolean-to-`ZMod` embeddings (`BooleanCube.boolToZMod`, `BooleanCube.cubeVec`)**: embeds `Bool` and `ι → Bool` into `ZMod p` and `ι → ZMod p` (`false ↦ 0`, `true ↦ 1`), with full injectivity, update, and single-coordinate decomposition APIs.
2. **Hypercube probability and subset measures**:
- `BooleanCube.cubeProb`: normalized counting probability `#(univ.filter E) / 2 ^ |ι|`,
- `BooleanCube.uniformCubePMF`, `BooleanCube.uniformCubeMeasure`: the uniform `PMF` and probability measure on `ι → Bool` via `PMF.uniformFintype (ι → Bool)`, bridged to `cubeProb`,
- `BooleanCube.subsetDensity`, `BooleanCube.subsetUniformPMF`, `BooleanCube.subsetUniformMeasure`: subset density `#A / 2 ^ |ι|` and the uniform probability measure on a nonempty subset `A : Finset (ι → Bool)`, together with its conditional-measure identification `(uniformCubeMeasure ι)[|(A : Set (ι → Bool))] = subsetUniformMeasure A hA`.
3. **Modulo-$p$ linear forms, support distance, and support balls**:
- `BooleanCube.coordForm`: the coordinate projection linear form `LinearMap.proj i`,
- `BooleanCube.linearFormEquivPi`: canonical linear equivalence between `(ι → ZMod p) →ₗ[ZMod p] ZMod p` and `ι → ZMod p`,
- `BooleanCube.linearFormSupport`: the support `{i ∈ ι | φ (Pi.single i 1) ≠ 0}` of a linear form,
- `BooleanCube.supportDist`, `BooleanCube.supportBall`, `BooleanCube.supportBallFinset`: the Hamming support distance `supportDist φ ψ = #(linearFormSupport (φ - ψ))` with metric laws, closed support balls, and finite cardinality bounds when `[NeZero p]`.
4. **Nontrivial witnesses**: explicit verification on `Fin 3` over `ZMod 3`.

**Main declarations**

- `BooleanCube.boolToZMod`, `BooleanCube.cubeVec`
- `BooleanCube.cubeProb`, `BooleanCube.uniformCubePMF`, `BooleanCube.uniformCubeMeasure`
- `BooleanCube.subsetDensity`, `BooleanCube.subsetUniformPMF`, `BooleanCube.subsetUniformMeasure`
- `BooleanCube.coordForm`, `BooleanCube.linearFormEquivPi`, `BooleanCube.linearFormSupport`
- `BooleanCube.supportDist`, `BooleanCube.supportBall`, `BooleanCube.supportBallFinset`
- `BooleanCube.basic_fin_three_zmod_three_witness`

**Sources**: [Erdős 1945](https://doi.org/10.1090/s0002-9904-1945-08454-7), *On a lemma of Littlewood and Offord*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Boolean CSPs, $k$-CNF Formulas, and Distributive Clause Padding

`PaperLib.Combinatorics.BooleanFunction.CNFFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CNFFormula.lean) · 102 public theorems · 17 definitions · 1,093 lines

This module develops conjunction-closed Boolean function classes, general Boolean Constraint Satisfaction Problems ($\mathcal{D}$-CSPs), $k$-CNF and monotone $k$-CNF classes, and distributive clause padding over arbitrary domains and the $d$-dimensional Boolean hypercube $\Omega_d = (\mathrm{Fin}\,d \to \mathrm{Bool})$:

1. **Finite conjunctions, disjunctions, conjunction-closed classes, and $\mathcal{D}$-CSPs**: `BooleanFunction.boolConj` ($\bigwedge F$), `BooleanFunction.boolDisj` ($\bigvee F$), `BooleanFunction.IsConjClosed`, `BooleanFunction.cspClass`, Galois reconstruction via `BooleanFunction.satisfiedConstraints`, and the strict chain length bound $r \le |D|$.
2. **Disjunctive clauses, simple $k$-clauses, Sauer--Shelah prefix sums, and clause padding**: coordinate variables (`BooleanFunction.boolVar`, `BooleanFunction.negBoolVar`), disjunctive and monotone clauses (`BooleanFunction.evalClause`, `BooleanFunction.evalMonotoneClause`) with De Morgan bridges to `BooleanFunction.Term.eval`, simple $k$-clauses (`BooleanFunction.mkSimpleClause`, `BooleanFunction.simpleKClauses`) of cardinality $2^k \binom{d}{k}$, the Sauer--Shelah prefix sum `BooleanFunction.sauerBound` and monotone clauses `BooleanFunction.monotoneAtMostKClauses` (reusing `Finset.powersetCardLe`), distributive clause padding, and strict chain bounds for `BooleanFunction.kCNFClass` and `BooleanFunction.monotoneKCNFClass`.

**Main declarations**

- `BooleanFunction.boolConj`, `BooleanFunction.boolDisj`, `BooleanFunction.IsConjClosed`, `BooleanFunction.cspClass`, `BooleanFunction.satisfiedConstraints`, `BooleanFunction.strictChain_length_le_card_of_mem_cspClass`: finite conjunctions/disjunctions, conjunction-closed classes, $\mathcal{D}$-CSP Galois reconstruction, and chain bound $r \le |D|$.
- `BooleanFunction.boolVar`, `BooleanFunction.negBoolVar`, `BooleanFunction.evalClause`, `BooleanFunction.term_eval_image_negate`, `BooleanFunction.evalClause_image_negate`, `BooleanFunction.evalMonotoneClause`: clauses and De Morgan bridges to `BooleanFunction.Term.eval`.
- `BooleanFunction.mkSimpleClause`, `BooleanFunction.simpleKClauses`, `BooleanFunction.card_simpleKClauses`, `BooleanFunction.sauerBound`, `BooleanFunction.monotoneAtMostKClauses`, `BooleanFunction.card_monotoneAtMostKClauses`: simple $k$-clauses, Sauer--Shelah binomial prefix sums, and bounded-width monotone clauses.
- `BooleanFunction.kCNFClass`, `BooleanFunction.monotoneKCNFClass`, `BooleanFunction.evalClause_mkSimpleClause_eq_boolConj_padding`, `BooleanFunction.kCNFClass_eq_cspClass_simpleKClauses`, `BooleanFunction.strictChain_length_le_of_mem_kCNFClass`, `BooleanFunction.strictChain_length_le_sauerBound_of_mem_monotoneKCNFClass`, `BooleanFunction.strictChain_length_le_exp_mul_div_pow_of_mem_monotoneKCNFClass`: $k$-CNF and monotone $k$-CNF classes, distributive clause padding, and strict chain length bounds.

**Sources**: [Tovey 1984](https://doi.org/10.1016/0166-218x(84)90081-7), *A simplified NP-complete satisfiability problem*; [Krom 1967](https://doi.org/10.1002/malq.19670130104), *The Decision Problem for a Class of First-Order Formulas in Which all Disjunctions are Binary*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### CNF Variable Renaming and Boolean Gadget Clauses

`PaperLib.Combinatorics.BooleanFunction.CNFRename` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CNFRename.lean) · 42 public theorems · 5 definitions · 461 lines

This module develops variable renaming on `BooleanFunction.Literal` and `BooleanFunction.CNF` formulas together with standard binary and ternary CNF gadget clauses for Boolean equality, exclusive-or, and flag-guarded conditional equality:

1. **Literal and CNF variable renaming**: `BooleanFunction.Literal.map` and `BooleanFunction.CNF.mapVars`, functoriality and list algebraic laws (`var_map`, `polarity_map`, `negate_map`, `eval_map`, `map_id`, `map_comp`, `mapVars_def`, `mapVars_nil`, `mapVars_cons`, `mapVars_append`, `mapVars_id`, `mapVars_comp`, `length_mapVars`), the pullback evaluation identity `BooleanFunction.evalCNF_mapVars`, clause-width preservation `BooleanFunction.CNF.card_le_of_mem_mapVars`, and satisfiability transfer (`BooleanFunction.CNF.IsSatisfiable.of_mapVars`, `BooleanFunction.CNF.IsSatisfiable.mapVars_of_injective`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff_of_injective`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff_of_equiv`).
2. **Boolean equality, XOR, and conditional-equality CNF gadgets**: `BooleanFunction.equalClauses` ($x_u = x_v$), `BooleanFunction.xorClauses` ($x_u \ne x_v$), and `BooleanFunction.condEqualClauses` ($x_{\mathrm{flag}} = \mathrm{false} \implies x_u = x_v$), their semantic characterizations (`BooleanFunction.evalCNF_equalClauses_eq_true_iff`, `BooleanFunction.evalCNF_xorClauses_eq_true_iff`, `BooleanFunction.evalCNF_condEqualClauses_eq_true_iff`), clause lengths and width bounds, variable-renaming naturality, and concrete examples on `Fin 2` and `Fin 3`.

**Main definitions**

- `BooleanFunction.Literal.map`, `BooleanFunction.CNF.mapVars`: variable renaming on literals and syntactic CNF formulas.
- `BooleanFunction.equalClauses`: binary CNF equality gadget ($x_u = x_v$).
- `BooleanFunction.xorClauses`: binary CNF exclusive-or gadget ($x_u \ne x_v$).
- `BooleanFunction.condEqualClauses`: ternary CNF conditional-equality gadget ($x_{\mathrm{flag}} = \mathrm{false} \implies x_u = x_v$).

**Main results**

- `BooleanFunction.evalCNF_mapVars`: pullback evaluation law for `BooleanFunction.CNF.mapVars`.
- `BooleanFunction.CNF.IsSatisfiable.of_mapVars`, `BooleanFunction.CNF.IsSatisfiable.mapVars_of_eq_on_fibers`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff`, `BooleanFunction.CNF.IsSatisfiable.mapVars_of_injective`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff_of_injective`, `BooleanFunction.CNF.isSatisfiable_mapVars_iff_of_equiv`: satisfiability transfer and equisatisfiability under variable renaming.
- `BooleanFunction.evalCNF_equalClauses_eq_true_iff`, `BooleanFunction.evalCNF_xorClauses_eq_true_iff`, `BooleanFunction.evalCNF_condEqualClauses_eq_true_iff`: exact semantic characterizations of the equality, exclusive-or, and conditional-equality gadgets.
- `BooleanFunction.exists_evalCNF_equalClauses_fin_two`, `BooleanFunction.not_isSatisfiable_equalClauses_and_xorClauses_fin_two`, `BooleanFunction.exists_evalCNF_condEqualClauses_fin_three`, `BooleanFunction.exists_surjective_isSatisfiable_not_isSatisfiable_mapVars_fin_two`: concrete satisfiability, unsatisfiability, and counterexample results on `Fin 2` and `Fin 3`.

**Sources**: [Tovey 1984](https://doi.org/10.1016/0166-218x(84)90081-7), *A simplified NP-complete satisfiability problem*; [Krom 1967](https://doi.org/10.1002/malq.19670130104), *The Decision Problem for a Class of First-Order Formulas in Which all Disjunctions are Binary*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Canalizing Boolean Functions, $k$-Canalization, and Canalizing Depth

`PaperLib.Combinatorics.BooleanFunction.Canalizing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/Canalizing.lean) · 39 public theorems · 6 definitions · 981 lines

This module develops the foundational theory of canalizing and $k$-canalizing Boolean functions and their canalizing depth on finite Boolean hypercubes:

1. **Canalizing variables and canalizing Boolean functions**: `BooleanFunction.IsCanalizingVar` and `BooleanFunction.IsCanalizing`, together with equivalence to the residual subfunction formulation (`BooleanFunction.isCanalizing_iff_exists_subfun`), necessity of canalizing variables (`BooleanFunction.IsCanalizingVar.isEssential`), uniqueness of canalizing inputs, and invariance of the canalized output across distinct first-layer canalizing variables.
2. **Single-variable restriction and $k$-canalization**: `BooleanFunction.extendVar`, `BooleanFunction.restrictVar`, and `BooleanFunction.IsKCanalizing`, proving downward monotonicity, dimension upper bounds, commutation of first-layer canalizing variables (`BooleanFunction.isKCanalizing_restrictVar_of_canalizing`), and equivalence with ordered variable-sequence representations (`BooleanFunction.isKCanalizing_iff_exists_seq`).
3. **Canalizing depth, essential-variable bounds, and non-degenerate gap**: `BooleanFunction.canalizingDepth`, proving `canalizingDepth f ≤ numEssentialVars f`, invariance under subcube lifting (`BooleanFunction.canalizingDepth_embedSubcube`) and coordinate relabeling, and the structural non-degeneracy gap `BooleanFunction.canalizingDepth_ne_card_sub_one_of_isNonDegenerate` showing that no non-degenerate Boolean function on $n \ge 1$ variables has canalizing depth $n - 1$.

**Main declarations**

- `BooleanFunction.IsCanalizingVar`, `BooleanFunction.IsCanalizing`, `BooleanFunction.isCanalizing_iff_exists_subfun`, `BooleanFunction.IsCanalizingVar.isEssential`: canalizing variable and function predicates, subfunction equivalence, and essentiality.
- `BooleanFunction.extendVar`, `BooleanFunction.restrictVar`, `BooleanFunction.IsKCanalizing`, `BooleanFunction.isKCanalizing_restrictVar_of_canalizing`, `BooleanFunction.isKCanalizing_iff_exists_seq`: variable restriction, recursive $k$-canalization, commutation across first-layer variables, and sequence characterization.
- `BooleanFunction.canalizingDepth`, `BooleanFunction.isKCanalizing_iff_le_canalizingDepth`, `BooleanFunction.canalizingDepth_le_numEssentialVars`, `BooleanFunction.canalizingDepth_embedSubcube`, `BooleanFunction.canalizingDepth_ne_card_sub_one_of_isNonDegenerate`: canalizing depth, essential-variable bound, subcube invariance, and absence of depth $n - 1$ among non-degenerate functions.

**Sources**: [Just, Shmulevich & Konvalina 2004](https://doi.org/10.1016/j.physd.2004.07.002), *The number and probability of canalizing functions*; [He & Macauley 2015](https://doi.org/10.1016/j.physd.2015.09.016), *Stratification and enumeration of Boolean functions by canalizing depth*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Canalizing Layers, Layer Peeling, and Layer Count Bounds

`PaperLib.Combinatorics.BooleanFunction.CanalizingLayers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CanalizingLayers.lean) · 23 public theorems · 6 definitions · 725 lines

This module develops the canonical layer stratification of Boolean functions on finite hypercubes:

1. **First canalizing layer and canonical layer inputs/output**: `BooleanFunction.canalizingLayerSet`, `BooleanFunction.layerOutput`, and `BooleanFunction.layerInput`, proving that every variable in `canalizingLayerSet f` is essential and canalizes $f$ with its canonical input `layerInput f i` and shared output `layerOutput f`.
2. **Subset and full-layer peeling**: `BooleanFunction.peelLayerSubset` and `BooleanFunction.peelFirstLayer`, proving that fixing any subset $S \subseteq \mathrm{canalizingLayerSet}(f)$ to its non-canalizing inputs preserves all remaining first-layer canalizing variables and reduces `BooleanFunction.canalizingDepth` by $|S|$.
3. **Canalizing layer count, invariance, and nested canalizing bound**: `BooleanFunction.numCanalizingLayers`, proving `numCanalizingLayers f ≤ canalizingDepth f`, invariance under coordinate relabeling (`BooleanFunction.numCanalizingLayers_relabelVars`) and subcube lifting (`BooleanFunction.numCanalizingLayers_embedSubcube`), and the upper bound `BooleanFunction.numCanalizingLayers_le_card_sub_one_of_nested` showing that every nested canalizing function on $n \ge 2$ variables has at most $n - 1$ canalizing layers.

**Main definitions**

- `BooleanFunction.canalizingLayerSet`, `BooleanFunction.layerOutput`, `BooleanFunction.layerInput`: first canalizing layer and canonical canalizing inputs and output.
- `BooleanFunction.peelLayerSubset`, `BooleanFunction.peelFirstLayer`: subset and first-layer peeled restrictions.
- `BooleanFunction.numCanalizingLayers`: canalizing layer count obtained by recursive peeling.

**Main results**

- `BooleanFunction.isCanalizingVar_layerInput_layerOutput`: canonical canalizing input/output property on the first canalizing layer.
- `BooleanFunction.isCanalizingVar_peelLayerSubset`, `BooleanFunction.canalizingDepth_peelLayerSubset_add_card`, `BooleanFunction.canalizingDepth_peelFirstLayer_add_card`: layer peeling invariance and exact depth reduction.
- `BooleanFunction.numCanalizingLayers_le_canalizingDepth`, `BooleanFunction.numCanalizingLayers_relabelVars`, `BooleanFunction.numCanalizingLayers_embedSubcube`, `BooleanFunction.numCanalizingLayers_le_card_sub_one_of_nested`: canalizing layer count bounds, relabeling/subcube invariance, and the $1 \le r \le n - 1$ bound for nested canalizing functions.

**Sources**: [He & Macauley 2015](https://doi.org/10.1016/j.physd.2015.09.016), *Stratification and enumeration of Boolean functions by canalizing depth*; [Just, Shmulevich & Konvalina 2004](https://doi.org/10.1016/j.physd.2004.07.002), *The number and probability of canalizing functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Multivalued Segments, Nested Canalizing Functions, and $\mathbb{Z}/k\mathbb{Z}$ Lifts

`PaperLib.Combinatorics.BooleanFunction.CanalizingSegments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CanalizingSegments.lean) · 23 public theorems · 9 definitions · 364 lines

Develops classical multivalued canalizing functions, initial and final segments on $\mathrm{Fin}\,k$, uniform- and mixed-arity multivalued nested canalizing (NC) functions, the 1-variable fiber bound `PaperLib.MultivaluedFunction.IsMixedNC.card_image_fiber_le_two`, and canonical lifts from $(\mathbb{Z}/k\mathbb{Z})^n$ via `ZMod.finEquiv`.

**Main definitions**

- `PaperLib.MultivaluedFunction.IsCanalizingAt`, `PaperLib.MultivaluedFunction.IsCanalizing`: classical multivalued canalizing predicates on `(Fin n → Fin k) → Fin k`.
- `PaperLib.MultivaluedFunction.IsSegment`: nonempty proper initial or final segments of `Fin k`.
- `PaperLib.MultivaluedFunction.IsMultivaluedNCWith`, `PaperLib.MultivaluedFunction.IsMultivaluedNC`, `PaperLib.MultivaluedFunction.IsMixedNCWith`, `PaperLib.MultivaluedFunction.IsMixedNC`: uniform- and mixed-arity multivalued NC predicates.
- `PaperLib.MultivaluedFunction.liftZModFun`, `PaperLib.MultivaluedFunction.zmodFunToFin`: canonical lifts from `Fin n → ZMod k` via `ZMod.finEquiv`.

**Main results**

- `PaperLib.MultivaluedFunction.isSegment_iff`, `PaperLib.MultivaluedFunction.card_isSegment_lt`, `PaperLib.MultivaluedFunction.two_le_of_isSegment`, `PaperLib.MultivaluedFunction.isSegment_compl_nonempty`: characterizations and cardinality bounds for initial and final segments.
- `PaperLib.MultivaluedFunction.IsMultivaluedNC.isMixedNC`, `PaperLib.MultivaluedFunction.IsMixedNC.two_le_arity`, `PaperLib.MultivaluedFunction.IsMixedNC.two_le_codomain`: equivalence of uniform and mixed-arity NC predicates and arity lower bounds.
- `PaperLib.MultivaluedFunction.IsMixedNC.card_image_fiber_le_two`: fixing all coordinates except one, any mixed-arity NC function takes at most two values.

**Sources**: [Kauffman, Peterson, Samuelsson & Troein 2004](https://doi.org/10.1073/pnas.0407783101), *Genetic networks with canalyzing Boolean rules are always stable*; [Murrugarra & Laubenbacher 2012](https://doi.org/10.1016/j.physd.2012.02.011), *The number of multistate nested canalyzing functions*; [Kadelka, Li, Kuipers et al. 2017](https://doi.org/10.1016/j.tcs.2017.01.031), *Multistate nested canalizing functions and their networks*


### Certificates, Certificate Complexity, Sensitivity Chains, and Average Sensitivity

`PaperLib.Combinatorics.BooleanFunction.CertificateComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CertificateComplexity.lean) · 49 public theorems · 4 definitions · 666 lines

This module develops certificate complexity on finite Boolean hypercubes $\iota \to \mathrm{Bool}$, the universal sensitivity--block-sensitivity--certificate complexity hierarchy $s(f) \le \mathrm{bs}(f) \le C(f)$, average sensitivity $\mathrm{as}(f) = \mathbb{E}_x[s(f, x)]$, the combinatorial sensitive-edge counting identity, and non-vacuity and separation witnesses:

1. **Certificates and certificate complexity**: `BooleanFunction.IsCertificate`, pointwise certificate complexity `BooleanFunction.pointwiseCertificateComplexity` ($C(f, x)$) defined via `Finset.inf'` over all certificates at $x$, and global certificate complexity `BooleanFunction.certificateComplexity` ($C(f) = \max_x C(f, x)$), together with attainment, dimension bounds, and characterizations of constant functions ($C(f) = 0$).
2. **Universal complexity chain $s(f) \le \mathrm{bs}(f) \le C(f)$**: every sensitive disjoint block family at $x$ intersects every certificate at $x$, yielding $|\mathcal{B}| \le |S|$ (`BooleanFunction.card_le_card_of_isSensitiveBlockFamily_of_isCertificate`) and the pointwise and global inequalities `BooleanFunction.pointwiseBlockSensitivity_le_pointwiseCertificateComplexity`, `BooleanFunction.blockSensitivity_le_certificateComplexity`, `BooleanFunction.pointwiseSensitivity_le_pointwiseCertificateComplexity`, and `BooleanFunction.booleanSensitivity_le_certificateComplexity`, with exact values $|\iota|$ for `BooleanFunction.orBool` and `BooleanFunction.parity`.
3. **Average sensitivity and sensitive-edge counting**: `BooleanFunction.averageSensitivity` defined as `BooleanFunction.cubeExpect (fun x ↦ (pointwiseSensitivity f x : ℝ))`, upper bounds by `BooleanFunction.booleanSensitivity` and $|\iota|$, the bridge `BooleanFunction.averageSensitivity_eq_totalInf_boolSign_comp` to total Walsh--Fourier influence of the $\pm 1$ encoding, the involution pairing identity `BooleanFunction.sum_pointwiseSensitivity_eq_two_mul_sum_card_filter`, the scaled edge-counting formula `BooleanFunction.averageSensitivity_eq_two_pow_one_sub_mul_sum_card_filter`, and exact evaluations on constants, `BooleanFunction.parity`, and `BooleanFunction.orBool`.
4. **Dictator evaluations and `Fin 2` witnesses**: exact sensitivity, certificate complexity, and average sensitivity of coordinate dictatorships, together with `Fin 2` non-vacuity and separation witnesses.

**Main declarations**

- `BooleanFunction.IsCertificate`, `BooleanFunction.isCertificate_def`, `BooleanFunction.isCertificate_iff`, `BooleanFunction.IsCertificate.mono`, `BooleanFunction.isCertificate_univ`, `BooleanFunction.isCertificate_const`, `BooleanFunction.instDecidablePredIsCertificate`, `BooleanFunction.inter_nonempty_of_isCertificate`: certificate predicate and basic API.
- `BooleanFunction.pointwiseCertificateComplexity`, `BooleanFunction.pointwiseCertificateComplexity_def`, `BooleanFunction.pointwiseCertificateComplexity_le_of_isCertificate`, `BooleanFunction.pointwiseCertificateComplexity_le_iff`, `BooleanFunction.le_pointwiseCertificateComplexity_iff`, `BooleanFunction.exists_isCertificate_card_eq`, `BooleanFunction.pointwiseCertificateComplexity_le_card`, `BooleanFunction.pointwiseCertificateComplexity_const`, `BooleanFunction.pointwiseCertificateComplexity_eq_zero_iff`: local certificate complexity $C(f, x)$.
- `BooleanFunction.certificateComplexity`, `BooleanFunction.certificateComplexity_def`, `BooleanFunction.pointwiseCertificateComplexity_le_certificateComplexity`, `BooleanFunction.certificateComplexity_le_iff`, `BooleanFunction.exists_pointwiseCertificateComplexity_eq_certificateComplexity`, `BooleanFunction.certificateComplexity_le_card`, `BooleanFunction.certificateComplexity_const`, `BooleanFunction.certificateComplexity_eq_zero_iff`: global certificate complexity $C(f)$.
- `BooleanFunction.card_le_card_of_isSensitiveBlockFamily_of_isCertificate`, `BooleanFunction.pointwiseBlockSensitivity_le_pointwiseCertificateComplexity`, `BooleanFunction.blockSensitivity_le_certificateComplexity`, `BooleanFunction.pointwiseSensitivity_le_pointwiseCertificateComplexity`, `BooleanFunction.booleanSensitivity_le_certificateComplexity`, `BooleanFunction.certificateComplexity_orBool`, `BooleanFunction.certificateComplexity_parity`: the universal hierarchy $s(f) \le \mathrm{bs}(f) \le C(f)$ and extremal disjunction/parity laws.
- `BooleanFunction.averageSensitivity`, `BooleanFunction.averageSensitivity_def`, `BooleanFunction.averageSensitivity_eq_sum_div`, `BooleanFunction.averageSensitivity_eq_two_pow_neg_mul_sum`, `BooleanFunction.averageSensitivity_nonneg`, `BooleanFunction.averageSensitivity_le_booleanSensitivity`, `BooleanFunction.averageSensitivity_le_card`, `BooleanFunction.averageSensitivity_const`, `BooleanFunction.averageSensitivity_parity`, `BooleanFunction.averageSensitivity_eq_totalInf_boolSign_comp`, `BooleanFunction.sum_pointwiseSensitivity_eq_two_mul_sum_card_filter`, `BooleanFunction.averageSensitivity_eq_two_pow_one_sub_mul_sum_card_filter`, `BooleanFunction.averageSensitivity_orBool`: average sensitivity and sensitive-edge counting.
- `BooleanFunction.isCertificate_eval_coord`, `BooleanFunction.pointwiseSensitivity_eval_coord`, `BooleanFunction.pointwiseCertificateComplexity_eval_coord`, `BooleanFunction.certificateComplexity_eval_coord`, `BooleanFunction.averageSensitivity_eval_coord`, `BooleanFunction.exists_certificateComplexity_fin_two_eq_two`, `BooleanFunction.exists_certificateComplexity_fin_two_eq_zero`, `BooleanFunction.exists_certificateComplexity_fin_two_eq_one`, `BooleanFunction.exists_not_isCertificate_fin_two`: dictator formulas and `Fin 2` witnesses.

**Sources**: [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Rubinstein 1995](https://doi.org/10.1007/bf01200762), *Sensitivity vs. block sensitivity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Certificate-Complexity Switching, Truncated Decision Trees, and Entropy Bounds

`PaperLib.Combinatorics.BooleanFunction.CertificateSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CertificateSwitching.lean) · 26 public theorems · 10 definitions · 1,108 lines

This module collects three general combinatorial tools for Boolean functions:

1. **Binomial-sum entropy bounds**: for `0 < β ≤ 1/2` and `k ≤ ⌊β m⌋`, the number of subsets of `Fin m` of size at most `k` satisfies `∑_{a ≤ k} C(m, a) ≤ exp (binEntropy β * m)`.
2. **Weighted degeneracy coloring**: every loopless directed graph on a finite vertex set with maximum outdegree at most `W` admits a proper `(2W + 1)`-coloring and an independent set of weight at least `(∑ w_v) / (2W + 1)`.
3. **Truncated decision trees from small certificates**: for any CNF `H` of width at most `W` on `Fin K → Bool` and any `q ≥ 1`, there exists a deterministic decision tree `T` of depth at most `W * q` (and hence a DNF of at most `2 ^ (W * q)` terms of width at most `W * q`) such that `T ≤ H` pointwise and `T z = true` whenever `H z = true` and `certOneAt H.eval z ≤ q`.

**Main definitions**

- `PaperLib.BooleanFunction.chooseSum`: `∑ a ∈ range (min m t + 1), m.choose a`.
- `PaperLib.BooleanFunction.cnfWidth`, `PaperLib.BooleanFunction.dnfWidth`: maximum clause/term length.
- `PaperLib.BooleanFunction.IsOneCertificate`, `PaperLib.BooleanFunction.certOneAt`: 1-certificate complexity of a Boolean function at an accepting input `z`.
- `PaperLib.BooleanFunction.substClause`, `PaperLib.BooleanFunction.substCNF`: normalized partial assignment substitution on CNF formulas.

**Main results**

- `PaperLib.BooleanFunction.chooseSum_le_exp_binEntropy`: binomial tail bound via binary entropy.
- `PaperLib.BooleanFunction.exists_indep_weight_ge_of_outdeg_le`: weighted `(2W+1)`-coloring lemma for bounded-outdegree directed graphs.
- `PaperLib.BooleanFunction.exists_truncated_decisionTree`, `PaperLib.BooleanFunction.exists_truncated_dnf`: truncated certificate-to-decision-tree theorem.

**Sources**: [Tardos 1989](https://doi.org/10.1007/bf02125350), *Query complexity, or why is it difficult to separateNP A ∩coNP A fromP A by random oraclesA?*; [Blum & Impagliazzo 1987](https://doi.org/10.1109/sfcs.1987.30), *Generic oracles and oracle classes*; [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*


### Chang's Lemma for Boolean Functions

`PaperLib.Combinatorics.BooleanFunction.ChangLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/ChangLemma.lean) · 9 public theorems · 0 definitions · 716 lines

This module proves Chang's lemma (Chang 2002) for Boolean functions `f : (ι → Bool) → Bool` over any finite index type `ι` under standard Lean axioms, in both its dimension-upper-bound form `dim(𝒮_t(f)) ≤ (8 ln 2) t^2 δ(f)^2 log₂(1 / δ(f))` and its equivalent weight-lower-bound form `δ(f) ≥ C √d / (t √(log₂(t^2 / d)))` for small weight `δ(f) < c`, together with the monotonicity of `η ↦ η log₂(1 / η)` on `(0, 1 / e]` used to pass between the two formulations.

**Main results**

- `PaperLib.BooleanFunction.parityDim_largeSpectrum_le`: sharp dimension form of Chang's lemma, `dim(𝒮_t(f)) ≤ 8 t^2 δ(f)^2 ln(1 / δ(f))`.
- `PaperLib.BooleanFunction.parityDim_largeSpectrum_le_logb`: base-2 logarithm form, `dim(𝒮_t(f)) ≤ (8 ln 2) t^2 δ(f)^2 log₂(1 / δ(f))`.
- `PaperLib.BooleanFunction.monotoneOn_mul_logb_inv`: `η ↦ η log₂(1 / η)` is monotone non-decreasing on `(0, e⁻¹]`.
- `PaperLib.BooleanFunction.weight_bound_of_dim_bound`: derivation of the weight-lower-bound form of Chang's lemma from any dimension-upper-bound constant `C₁ > 0`.
- `PaperLib.BooleanFunction.dim_bound_of_weight_bound`: converse derivation of the dimension-upper-bound form from the weight-lower-bound form.
- `PaperLib.BooleanFunction.chang_boolWeight_lower_bound`: unconditional weight-lower-bound form of Chang's lemma on arbitrary finite Boolean cubes.

**Sources**: [Chang 2002](https://doi.org/10.1215/s0012-7094-02-11331-3), *A polynomial bound in Freiman's theorem*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Integer Characteristic Polynomials of Boolean Functions

`PaperLib.Combinatorics.BooleanFunction.CharacteristicPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CharacteristicPoly.lean) · 59 public theorems · 5 definitions · 946 lines

This module develops multilinear integer polynomial representations of Boolean functions `φ : (ι → Bool) → Bool` on finite hypercubes under standard Lean axioms via Möbius inversion over `Finset ι`:

- integer bit encoding (`PaperLib.BooleanFunction.boolToInt`) and squarefree multilinearity (`PaperLib.BooleanFunction.IsMultilinearIntPoly`);
- Möbius-inversion characteristic coefficients (`PaperLib.BooleanFunction.charPolyCoeff`), characteristic polynomials (`PaperLib.BooleanFunction.charPoly`), and characteristic degree (`PaperLib.BooleanFunction.charDeg`);
- exact `{0, 1}`-cube evaluation, multilinear uniqueness, supremum degree formulas, Boolean negation identities (`PaperLib.BooleanFunction.charPoly_not`, `PaperLib.BooleanFunction.charDeg_not`), variable-substitution degree monotonicity (`PaperLib.BooleanFunction.charDeg_comp_le`), and the exponential coefficient bound `|c_S(φ)| ≤ 2 ^ deg_ℤ(φ)` (`PaperLib.BooleanFunction.abs_charPolyCoeff_le_two_pow_charDeg`);
- zero-pinning minimal-monomial degree reduction (`PaperLib.BooleanFunction.exists_pinZero_restrict_charDeg_eq`) and pure two-variable identification for degree-`2` Boolean functions (`PaperLib.BooleanFunction.exists_twoVarId_of_charDeg_eq_two`).

**Main definitions**

- `PaperLib.BooleanFunction.boolToInt`: canonical integer bit encoding (`true ↦ 1`, `false ↦ 0`).
- `PaperLib.BooleanFunction.IsMultilinearIntPoly`: squarefree multivariate integer polynomials.
- `PaperLib.BooleanFunction.charPolyCoeff`: Möbius-inversion characteristic coefficients `c_S(φ)`.
- `PaperLib.BooleanFunction.charPoly`: integer characteristic polynomial `χ_φ ∈ ℤ[X_i : i ∈ ι]`.
- `PaperLib.BooleanFunction.charDeg`: characteristic degree `deg_ℤ(φ) = (charPoly φ).totalDegree`.

**Main results**

- `PaperLib.BooleanFunction.coeff_charPoly`, `PaperLib.BooleanFunction.eval_charPoly`, `PaperLib.BooleanFunction.eq_of_isMultilinearIntPoly_of_eval_eq`, `PaperLib.BooleanFunction.charPoly_eq_of_isMultilinearIntPoly_of_eval_eq`.
- `PaperLib.BooleanFunction.charDeg_eq_sup`, `PaperLib.BooleanFunction.charPoly_not`, `PaperLib.BooleanFunction.charDeg_not`, `PaperLib.BooleanFunction.charPoly_comp_eq`, `PaperLib.BooleanFunction.charDeg_comp_le`.
- `PaperLib.BooleanFunction.abs_charPolyCoeff_le_two_pow_charDeg`, `PaperLib.BooleanFunction.exists_pinZero_restrict_charDeg_eq`, `PaperLib.BooleanFunction.exists_twoVarId_of_charDeg_eq_two`.

**Sources**: [Nisan & Szegedy 1994](https://doi.org/10.1007/bf01263419), *On the degree of boolean functions as real polynomials*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*


### Constant Affine Subspaces and Parity-Fiber Averaging for Boolean Functions

`PaperLib.Combinatorics.BooleanFunction.ConstantSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/ConstantSubspace.lean) · 17 public theorems · 15 definitions · 1,491 lines

This module proves the Tsang–Wong–Xie–Zhang constant affine subspace lemma (FOCS 2013, Lemma 28) and develops parity-fiber Boolean-cube parameterizations together with average weight and average non-empty Fourier sparsity bounds under random parity restrictions for Boolean functions `f : (ι → Bool) → Bool` over arbitrary finite index types `ι`, under standard Lean axioms.

**Main definitions**

- `PaperLib.BooleanFunction.IsConstantOnParityFiber`: `f` is constant on the affine subspace `{x : ∀ γ ∈ Γ, parityOn γ x = b γ}`.
- `PaperLib.BooleanFunction.supportCosets`, `PaperLib.BooleanFunction.numSupportCosets`: the equivalence classes of `boolSupport f` modulo `paritySpan Γ` and their cardinality.
- `PaperLib.BooleanFunction.ParityFiberBasis`: canonical Boolean-cube parameterization of the affine fibers of a parity set `Γ`, with Boolean restriction `ParityFiberBasis.restrict`.

**Main results**

- `PaperLib.BooleanFunction.exists_constant_parity_subspace_le_spectralNorm`: existence of an affine subspace of codimension at most `‖f̂‖₁` on which `f` is constant (Tsang et al. 2013).
- `PaperLib.BooleanFunction.exists_constant_parity_subspace_le_three_mul_sqrt`: codimension at most `3 √(δ(f) k(f))` when `0 < δ(f)`.
- `PaperLib.BooleanFunction.fourierRank_le_card_of_constant_on_all_fibers`: if `f` is constant on every assignment of `Γ`, then `r(f) ≤ |Γ|`.
- `PaperLib.BooleanFunction.ParityFiberBasis.expect_boolWeight_restrict`: the expected Boolean weight of `f|_b` over uniform fiber assignments `b` equals `δ(f)`.
- `PaperLib.BooleanFunction.ParityFiberBasis.le_expect_boolNonemptySparsity_restrict`: the expected non-empty Fourier sparsity of `f|_b` is at least `ℓ^2 / (4 k(f))` when `ℓ ≥ 2`.

**Sources**: [Tsang, Wong, Xie & Zhang 2013](https://doi.org/10.1109/focs.2013.76), *Fourier Sparsity, Spectral Norm, and the Log-Rank Conjecture*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Critical-Index Decision-Tree Regularity Lemma for Multilinear Polynomials

`PaperLib.Combinatorics.BooleanFunction.CriticalIndexRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CriticalIndexRegularity.lean) · 38 public theorems · 15 definitions · 1,498 lines

This module formalizes the Diakonikolas–Servedio–Tan–Wan critical-index decision-tree regularity lemma for degree-$d$ multilinear real polynomials on the Boolean hypercube, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.BooleanFunction.RestrictionTree`, `PaperLib.BooleanFunction.RestrictionTree.depth`, `PaperLib.BooleanFunction.RestrictionTree.toDTree`, `PaperLib.BooleanFunction.RestrictionTree.routedAssign`, `PaperLib.BooleanFunction.applyPartialAssign`, `PaperLib.BooleanFunction.restrictCoord`, `PaperLib.BooleanFunction.RestrictionTree.leafExpect`, `PaperLib.BooleanFunction.RestrictionTree.IsNonRedundant`: coordinate restriction decision trees, embedding into `QueryComplexity.DTree`, partial assignments, single-coordinate restrictions, recursive leaf expectations, and non-redundancy.
- `PaperLib.BooleanFunction.IsConstDominated`: `Λ * √Var(p) ≤ |𝔼[p]|`.
- `PaperLib.BooleanFunction.dstwStageTree`, `PaperLib.BooleanFunction.dstwRegularityTree`: greedy high-influence stage tree and iterated multistage regularity tree.

**Main results**

- `PaperLib.BooleanFunction.RestrictionTree.leafExpect_eq_expect`, `PaperLib.BooleanFunction.totalDegree_restrictCoord_le`, `PaperLib.BooleanFunction.influence_restrictCoord_self`, `PaperLib.BooleanFunction.expect_cubeVariance_restrictCoord`, `PaperLib.BooleanFunction.expect_totalInfluence_restrictCoord`: leaf-expectation identity and averaged variance / total-influence drop under single-coordinate restriction.
- `PaperLib.BooleanFunction.dstwStageTree_depth_le`, `PaperLib.BooleanFunction.dstwStageTree_nonRedundant`, `PaperLib.BooleanFunction.dstwStageTree_badVar_expect_le`, `PaperLib.BooleanFunction.dstwStageTree_failure_prob_le`: single-stage potential telescope and Markov + Chebyshev + Paley–Zygmund failure-probability contraction.
- `PaperLib.BooleanFunction.dstwRegularityTree_depth_le`, `PaperLib.BooleanFunction.dstwRegularityTree_nonRedundant`, `PaperLib.BooleanFunction.dstw_critical_index_regularity`, `PaperLib.BooleanFunction.dstw_critical_index_regularity_sign_almost_const`: Diakonikolas– Servedio–Tan–Wan critical-index regularity lemma (general and exponential sign-almost-constant form).

**Literature-linked results**

- *theorem, exact match* — Leaf-expectation identity, variance/influence drop identities, single-stage potential telescope and failure-probability contraction, and the Diakonikolas–Servedio–Tan–Wan critical-index decision-tree regularity lemma (general and exponential sign-almost-constant forms). (13 declarations; O'Donnell 2014)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Cyclic Fourier Regularity, Dyadic Parity Correlation, and Walsh–Fourier Bridges

`PaperLib.Combinatorics.BooleanFunction.CyclicRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CyclicRegularity.lean) · 39 public theorems · 7 definitions · 774 lines

Flags: states conjecture(s)

This module develops cyclic Fourier analysis on $\mathbb{Z}/2^n\mathbb{Z}$, the binary expansion transfer to the Boolean hypercube $\mathbb{F}_2^n$, the Chung–Graham dyadic parity correlation bound (Fan Chung and Ronald Graham, *J. Combin. Theory Ser. A* 61 (1992), 64–86, Proposition 6.2), low-degree Walsh–Fourier regularity (Ryan O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press, 2014), and the Chung–Sieger conjecture relating low-degree Walsh–Fourier regularity to cyclic $\mathbb{Z}/2^n\mathbb{Z}$-regularity:

1. **Binary expansion bijection**: `BooleanFunction.zmodTwoPowEquivBitVec` establishes the canonical equivalence $\mathbb{Z}/2^n\mathbb{Z} \simeq (\mathrm{Fin}\,n \to \mathbb{Z}/2\mathbb{Z})$ sending $z$ to its binary digits $z_i = \lfloor z / 2^i \rfloor \bmod 2$ and reconstructing $\sum_{i=0}^{n-1} u_i 2^i < 2^n$ (`BooleanFunction.val_zmodTwoPowEquivBitVec_symm`, `BooleanFunction.sum_bit_two_pow_val`).
2. **Cyclic $\mathbb{Z}/2^n\mathbb{Z}$-Fourier coefficients and regularity**: `BooleanFunction.cyclicTwoPowFourierCoeff` computes normalized character correlations on $\mathbb{Z}/2^n\mathbb{Z}$, satisfying complex conjugation under frequency negation (`BooleanFunction.cyclicTwoPowFourierCoeff_neg`, `BooleanFunction.norm_cyclicTwoPowFourierCoeff_neg`), unit norm bounds on $\{1, -1\}$-valued functions, and the pseudorandomness predicate `BooleanFunction.IsCyclicTwoPowRegular`.
3. **Chung–Graham dyadic parity correlation bound**: for the transferred parity character `BooleanFunction.dyadicParitySign`, all integer-frequency exponential expectations factor into explicit dyadic sine products (`BooleanFunction.norm_expect_dyadicParitySign_mul_exp`) bounded uniformly by $(2 / \sqrt{2 + \sqrt{2}}) \cdot (\sqrt{2 + \sqrt{2}} / 2)^n$ (`BooleanFunction.prod_abs_sin_div_two_pow_le`, `BooleanFunction.norm_cyclicTwoPowFourierCoeff_dyadicParitySign_le`, `BooleanFunction.isCyclicTwoPowRegular_dyadicParitySign`).
4. **Low-degree Walsh–Fourier regularity and open conjecture**: `BooleanFunction.walshFourierCoeff`, Parseval's identity (`BooleanFunction.sum_walshFourierCoeff_sq`), `BooleanFunction.IsLowDegreeWalshRegular`, the Chung–Sieger conjecture `BooleanFunction.LowDegreeImpliesCyclicRegularityConjecture`, the Parseval full-degree impossibility bound `BooleanFunction.not_isLowDegreeWalshRegular_of_le_two_rpow`, and the unconditional bounded-dimension transfer `BooleanFunction.isCyclicTwoPowRegular_of_isLowDegreeWalshRegular_of_le`.

**Main declarations**

- `BooleanFunction.zmodTwoPowEquivBitVec`, `BooleanFunction.val_zmodTwoPowEquivBitVec_symm`, `BooleanFunction.sum_bit_two_pow_val`: binary digit bijection between `ZMod (2 ^ n)` and `Fin n → ZMod 2`.
- `BooleanFunction.cyclicTwoPowFourierCoeff`, `BooleanFunction.cyclicTwoPowFourierCoeff_neg`, `BooleanFunction.norm_cyclicTwoPowFourierCoeff_neg`, `BooleanFunction.IsCyclicTwoPowRegular`: cyclic $\mathbb{Z}/2^n\mathbb{Z}$-Fourier transform and $\varepsilon$-regularity.
- `BooleanFunction.dyadicParitySign`, `BooleanFunction.norm_expect_dyadicParitySign_mul_exp`, `BooleanFunction.prod_abs_sin_div_two_pow_le`, `BooleanFunction.norm_cyclicTwoPowFourierCoeff_dyadicParitySign_le`, `BooleanFunction.isCyclicTwoPowRegular_dyadicParitySign`, `BooleanFunction.exists_const_isCyclicTwoPowRegular_dyadicParitySign`: dyadic parity sign character, exact sine-product factorization, and Chung–Graham exponential decay.
- `BooleanFunction.walshFourierCoeff`, `BooleanFunction.sum_walshFourierCoeff_sq`, `BooleanFunction.IsLowDegreeWalshRegular`, `BooleanFunction.LowDegreeImpliesCyclicRegularityConjecture`, `BooleanFunction.not_isLowDegreeWalshRegular_of_le_two_rpow`, `BooleanFunction.isCyclicTwoPowRegular_of_isLowDegreeWalshRegular_of_le`: Walsh–Fourier regularity, open transfer conjecture, Parseval obstruction, and bounded-dimension transfer.

**Literature-linked results**

- *conjecture, close match* — Open conjecture of Fan Chung and Nicholas Sieger asking whether uniform low-degree Walsh-Fourier regularity on the Boolean hypercube implies cyclic Fourier regularity modulo powers of two. (1 declaration; Chung & Graham 1992; Chung, Graham & Wilson 1989)

**Sources**: [Chung & Graham 1992](https://doi.org/10.1016/0097-3165(92)90053-w), *Quasi-random subsets of Zn*; [Chung, Graham & Wilson 1989](https://doi.org/10.1007/bf02125347), *Quasi-random graphs*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*


### Bounded Bit Supports, Characteristic-Two Monomials, and Cyclic Subgroup-Minus-One Rigidity

`PaperLib.Combinatorics.BooleanFunction.CyclicSubgroupRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/CyclicSubgroupRigidity.lean) · 14 public theorems · 2 definitions · 1,159 lines

This module develops bounded binary digit supports bridged to canonical `Nat.popcount`, characteristic-two Lucas–Frobenius monomial expansions, reduced polynomial evaluation uniqueness over finite fields of order $2^m$, and the subgroup-minus-one rigidity theorem in finite cyclic abelian groups under standard Lean axioms:

1. **Bounded bit supports and binary Hamming weight**: for $m, s \in \mathbb{N}$, `BooleanFunction.bitSupport` records the coordinates $b \in \mathrm{Fin}\,m$ where bit $b$ of $s$ is $1$. For $s < 2^m$, summing $2^b$ over `BooleanFunction.bitSupport` reconstructs $s$ (`BooleanFunction.sum_two_pow_bitSupport`), its cardinality equals `Nat.popcount` (`BooleanFunction.card_bitSupport_eq_popcount`), and weight-two exponents $s < 2^m$ are characterized as $2^j(2^i + 1)$ with $1 \le i$ and $j + i < m$ (`BooleanFunction.popcount_eq_two_iff_two_pow_mul_add_one`, with unbounded form `BooleanFunction.popcount_eq_two_iff`).
2. **Characteristic-two binomial expansion and polynomial uniqueness**: in any commutative ring of characteristic $2$, $(x + 1)^s$ expands over the powerset of `BooleanFunction.bitSupport` (`BooleanFunction.add_one_pow_eq_sum_powerset_bitSupport`), and over any finite field $F$ of cardinality $2^m$ a linear combination of bit-support products $\prod_{b \in A} x^{2^b}$ that vanishes identically on $F$ has all coefficients equal to zero (`BooleanFunction.eq_zero_of_sum_pow_bitSum_eq_zero'`, with compatibility wrapper `BooleanFunction.eq_zero_of_sum_pow_bitSum_eq_zero`).
3. **Subgroup-minus-one rigidity in finite cyclic abelian groups**: if a finite subset $B$ of a finite cyclic additive commutative group $G$ satisfies $|B| \ge 3$, trivial translation stabilizer, and the single-deletion translation property ($B \setminus \{x\} \subseteq B + r$ for some $r \ne 0$ at each $x \in B$), then $B = (g + H) \setminus \{g + y\}$ for a subgroup $H \le G$ and $y \in H$ (`BooleanFunction.exists_addSubgroup_sdiff_singleton_of_stepOne`), together with the converse for punctured subgroup cosets and a sharpness witness on $\mathbb{Z}/5\mathbb{Z}$ for $|B| = 2$.

**Main declarations**

- `BooleanFunction.bitSupport`, `BooleanFunction.bitSupport_def`, `BooleanFunction.mem_bitSupport`, `BooleanFunction.bitSupport_zero`, `BooleanFunction.bitSupport_two_pow_sub_one`, `BooleanFunction.bitSupport_sum_two_pow`, `BooleanFunction.sum_two_pow_bitSupport`: bounded bit support and binary subset reconstruction.
- `BooleanFunction.card_bitSupport_eq_popcount`, `BooleanFunction.popcount_eq_two_iff`, `BooleanFunction.popcount_eq_two_iff_two_pow_mul_add_one`: bridge to `Nat.popcount` and exact weight-two exponent decomposition.
- `BooleanFunction.add_one_pow_eq_sum_powerset_bitSupport`, `BooleanFunction.eq_zero_of_sum_pow_bitSum_eq_zero'`, `BooleanFunction.eq_zero_of_sum_pow_bitSum_eq_zero`: characteristic-two powerset expansion and reduced polynomial evaluation uniqueness over finite fields of cardinality $2^m$.
- `BooleanFunction.exists_addSubgroup_sdiff_singleton_of_stepOne`, `BooleanFunction.stab_and_stepOne_of_addSubgroup_sdiff_singleton`, `BooleanFunction.exists_card_two_stepOne_not_addSubgroup_sdiff_singleton`: cyclic subgroup-minus-one rigidity, punctured-coset converse, and $|B| \ge 3$ sharpness witness.

**Sources**: [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [Charpin & Kyureghyan 2010](https://doi.org/10.1090/conm/518/10199), *Monomial functions with linear structure and permutation polynomials*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Disjunctive Normal Form Formulas, Uniform-Width Normalization, and Dictatorships

`PaperLib.Combinatorics.BooleanFunction.DNFFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/DNFFormula.lean) · 100 public theorems · 14 definitions · 814 lines

This module develops disjunctive normal form (DNF) formulas over the $k$-dimensional Boolean hypercube $\Omega_k = \{0, 1\}^{[k]}$ (`Fin k → Bool`), structural width and distinct-variable predicates, contradictory-term deletion, iterative uniform-width normalization to exact width $W$, real-indicator product identities for conjunctive terms, and the dictatorship and $k$-variable disjunction DNF benchmarks together with their polynomial approximate degrees:

1. **Real-indicator bridge for conjunctive terms**: `BooleanFunction.Term.toReal_eval_eq_prod` and `BooleanFunction.Term.toReal_eval_eq_ite` expressing $(T(z)).\mathrm{toReal}$ as the product of literal real encodings and as a Kronecker indicator.
2. **DNF formulas and structural predicates**: `BooleanFunction.DNFFormula`, Boolean evaluation `BooleanFunction.DNFFormula.eval`, computation predicate `BooleanFunction.DNFFormula.Computes`, term count `BooleanFunction.DNFFormula.size`, maximum term cardinality `BooleanFunction.DNFFormula.width`, bounded and exact width predicates (`BooleanFunction.DNFFormula.HasWidthAtMost`, `BooleanFunction.DNFFormula.HasExactWidth`), and the equivalence between `BooleanFunction.DNFFormula.HasDistinctTermVars` and `BooleanFunction.DNFFormula.HasNoContradictoryTerm`.
3. **Contradictory-term deletion and uniform-width DNF normalization**: `BooleanFunction.DNFFormula.removeContradictoryTerms`, `BooleanFunction.DNFFormula.padToExactWidth`, and `BooleanFunction.DNFFormula.cleanAndPad` normalizing any DNF of width at most $W_0 \le W \le k$ into an equivalent DNF of exact width $W$ with distinct term variables and size at most $|D| \cdot 2^W$.
4. **Dictatorship and disjunction DNF benchmarks and approximate degree**: `BooleanFunction.DNFFormula.dictatorship`, `BooleanFunction.approxDegree_dictatorship_eq_one`, `BooleanFunction.approxDegree_one_third_dictatorship`, and `BooleanFunction.DNFFormula.orFormula` computing `BooleanFunction.orBool`, together with nontrivial positive and negative witnesses on `DNFFormula 2`.

**Main declarations**

- `BooleanFunction.Term.toReal_eval_eq_prod`, `BooleanFunction.Term.toReal_eval_eq_ite`: real product and indicator representations of conjunctive term evaluation.
- `BooleanFunction.DNFFormula`, `BooleanFunction.DNFFormula.eval`, `BooleanFunction.DNFFormula.Computes`, `BooleanFunction.DNFFormula.size`, `BooleanFunction.DNFFormula.width`: disjunctive normal form formulas, evaluation, computation predicate, size, and width.
- `BooleanFunction.DNFFormula.HasWidthAtMost`, `BooleanFunction.DNFFormula.HasExactWidth`, `BooleanFunction.DNFFormula.width_eq_of_hasExactWidth`, `BooleanFunction.DNFFormula.HasDistinctTermVars`, `BooleanFunction.DNFFormula.HasNoContradictoryTerm`, `BooleanFunction.DNFFormula.hasDistinctTermVars_iff_hasNoContradictoryTerm`: structural width and distinct-variable predicates on DNF formulas.
- `BooleanFunction.DNFFormula.removeContradictoryTerms`, `BooleanFunction.DNFFormula.padToExactWidth`, `BooleanFunction.DNFFormula.cleanAndPad`: contradictory-term deletion and uniform-width padding of DNF formulas to exact width $W$.
- `BooleanFunction.DNFFormula.dictatorship`, `BooleanFunction.approxDegree_dictatorship_eq_one`, `BooleanFunction.approxDegree_one_third_dictatorship`, `BooleanFunction.DNFFormula.orFormula`: coordinate dictatorship and $k$-variable disjunction DNF formulas and dictatorship approximate degree.

**Sources**: [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Tovey 1984](https://doi.org/10.1016/0166-218x(84)90081-7), *A simplified NP-complete satisfiability problem*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Directional Derivatives, Linear Structures, Algebraic Degree, and Extended Affine Equivalence

`PaperLib.Combinatorics.BooleanFunction.DirectionalDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/DirectionalDerivative.lean) · 116 public theorems · 21 definitions · 1,366 lines

Flags: 1 formalization caveat

This module develops $\mathbb{F}_2$-harmonic analysis, discrete differential calculus, Zhegalkin algebraic degree, and extended affine (EA) equivalence for Boolean and vectorial Boolean functions:

1. **Sign character, integer Walsh–Hadamard transform, balancedness, regular fibers, and bent duals over $\mathbb{F}_2^n$**: `BooleanFunction.zmod2SignInt`, `BooleanFunction.walshHadamardInt`, `BooleanFunction.walshHadamardNorm` (bridged to `BooleanFunction.walshHadamardTransform`), character orthogonality, the Hamming weight identity, Plancherel, Parseval, and Walsh inversion, `BooleanFunction.IsBalancedZMod2`, `BooleanFunction.IsRegularFiber`, `BooleanFunction.IsBentZMod2` (bridged to `BooleanFunction.IsBentFunction`), evenness of bent dimension, and involutive bent duality `BooleanFunction.bentDualZMod2`.
2. **Directional derivatives, linear structures, algebraic degree, and EA-equivalence**: `BooleanFunction.translateMap`, `BooleanFunction.firstDeriv`, `BooleanFunction.secondDeriv` over arbitrary $\mathbb{F}_2$-vector spaces, `BooleanFunction.IsConstDerivDir`, `BooleanFunction.IsLinearStructure`, `BooleanFunction.HasNoNonzeroLinearStructures`, `BooleanFunction.constDerivSubspace` ($L^{(\phi)}$); affine characterization by vanishing second derivatives; `BooleanFunction.algDeg` and `BooleanFunction.vecAlgDeg`; `BooleanFunction.dotProductAdjoint`, `BooleanFunction.vecMulLinearEquiv`, `BooleanFunction.vecMulUnitsEquiv`, `BooleanFunction.IsEAEquivalent`, its Walsh–Hadamard transformation law and bentness invariance, and `BooleanFunction.eaClosure`.

**Main declarations**

- `BooleanFunction.zmod2SignInt`, `BooleanFunction.walshHadamardInt`, `BooleanFunction.walshHadamardNorm`, `BooleanFunction.IsBalancedZMod2`, `BooleanFunction.IsRegularFiber`, `BooleanFunction.IsBentZMod2`, `BooleanFunction.bentDualZMod2`.
- `BooleanFunction.sum_zmod2SignInt_dotProduct`, `BooleanFunction.walshHadamardInt_eq_two_pow_sub_two_mul_hammingNorm`, `BooleanFunction.sum_walshHadamardInt_mul`, `BooleanFunction.sum_walshHadamardInt_sq`, `BooleanFunction.sum_walshHadamardInt_mul_zmod2SignInt`, `BooleanFunction.isRegularFiber_iff_forall_isBalancedZMod2_dotProduct`, `BooleanFunction.even_of_isBentZMod2`, `BooleanFunction.isBentZMod2_bentDualZMod2`, `BooleanFunction.bentDualZMod2_bentDualZMod2`.
- `BooleanFunction.translateMap`, `BooleanFunction.firstDeriv`, `BooleanFunction.secondDeriv`, `BooleanFunction.IsConstDerivDir`, `BooleanFunction.IsLinearStructure`, `BooleanFunction.HasNoNonzeroLinearStructures`, `BooleanFunction.constDerivSubspace`, `BooleanFunction.algDeg`, `BooleanFunction.vecAlgDeg`.
- `BooleanFunction.dotProductAdjoint`, `BooleanFunction.vecMulLinearEquiv`, `BooleanFunction.vecMulUnitsEquiv`, `BooleanFunction.IsEAEquivalent`, `BooleanFunction.eaClosure`, `BooleanFunction.forall_secondDeriv_eq_zero_iff_exists_linearMap`, `BooleanFunction.algDeg_le_one_iff_forall_secondDeriv_eq_zero`, `BooleanFunction.vecAlgDeg_le_one_iff_forall_secondDeriv_eq_zero`, `BooleanFunction.walshHadamardInt_comp_linearEquiv_add`, `BooleanFunction.IsEAEquivalent.isBentZMod2_iff`.

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Carlet, Charpin & Zinoviev 1998](https://doi.org/10.1023/a:1008344232130), *Codes, Bent Functions and Permutations Suitable For DES-like Cryptosystems*; [Carlet & Mesnager 2015](https://doi.org/10.1007/s10623-015-0145-8), *Four decades of research on bent functions*; [Mesnager 2016](https://doi.org/10.1007/978-3-319-32595-8), *Bent Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Essential Variables, Non-Degenerate Boolean Functions, and Subcube Factorization

`PaperLib.Combinatorics.BooleanFunction.EssentialVariables` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/EssentialVariables.lean) · 47 public theorems · 8 definitions · 634 lines

This module develops the theory of essential (active) variables, non-degenerate Boolean functions, and canonical subcube factorization on finite Boolean hypercubes:

1. **Essential variables and non-degeneracy**: `BooleanFunction.IsEssential`, `BooleanFunction.essentialVars`, `BooleanFunction.numEssentialVars`, and `BooleanFunction.IsNonDegenerate`, characterizing coordinates whose single-bit flip alters the output of a Boolean function $f : (\iota \to \mathrm{Bool}) \to \mathrm{Bool}$.
2. **Insensitivity invariance and extremal witnesses**: `BooleanFunction.eq_of_eq_on_essential`, proving that any two inputs agreeing on `BooleanFunction.essentialVars` yield identical function values, together with exact essential-variable characterizations for constant functions, global parity `BooleanFunction.parity`, and finite disjunction `BooleanFunction.orBool`.
3. **Subcube lifting, restriction, and canonical non-degenerate factorization**: `BooleanFunction.embedSubcube` and `BooleanFunction.restrictSubcube`, proving that every Boolean function factors uniquely through a non-degenerate function on its essential variable set (`BooleanFunction.existsUnique_nonDegenerate_factorization`), and deriving the exact binomial stratum count `BooleanFunction.card_numEssentialVars_eq_choose_mul`.

**Main declarations**

- `BooleanFunction.IsEssential`, `BooleanFunction.essentialVars`, `BooleanFunction.numEssentialVars`, `BooleanFunction.IsNonDegenerate`: essential-variable predicates, active support set, count, and non-degeneracy predicate.
- `BooleanFunction.eq_of_eq_on_essential`: coincidence of function values on inputs agreeing on all essential variables.
- `BooleanFunction.embedSubcube`, `BooleanFunction.restrictSubcube`, `BooleanFunction.relabelVars`, `BooleanFunction.relabelVarsEquiv`: subcube lifting, restriction, and coordinate relabeling equivalence.
- `BooleanFunction.existsUnique_nonDegenerate_factorization`, `BooleanFunction.card_essentialVars_eq`, `BooleanFunction.card_numEssentialVars_eq_choose_mul`: unique factorization onto essential variables and exact binomial enumeration of functions with $m$ essential variables.

**Sources**: [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [Rubinstein 1995](https://doi.org/10.1007/bf01200762), *Sensitivity vs. block sensitivity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Expectation Thresholds, Coupon-Collector Sharpness, and the Park–Pham Theorem

`PaperLib.Combinatorics.BooleanFunction.ExpectationThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/ExpectationThreshold.lean) · 81 public theorems · 9 definitions · 1,101 lines

Flags: 2 formalization caveats

Integral and fractional expectation thresholds for finite set families $\mathcal{F} \subseteq \mathcal{P}(X)$, minimal-element widths, first-moment lower bounds, pure base-case witnesses (principal upper sets, dictators, hitting families, and spanning cliques), coupon-collector $\Theta(\log n)$ sharpness and hypothesis-necessity counterexamples, and the Park–Pham theorem resolving the Kahn–Kalai expectation threshold conjecture together with its main corollaries.

**Main declarations**

- `BooleanFunction.upperClosureFamily`, `BooleanFunction.IsPSmall`, `BooleanFunction.expectationThreshold`, `BooleanFunction.isGreatest_expectationThreshold`, `BooleanFunction.expectationThreshold_le_criticalProb`
- `BooleanFunction.IsFractionallyPSmall`, `BooleanFunction.fractionalExpectationThreshold`, `BooleanFunction.expectationThreshold_le_fractionalExpectationThreshold`, `BooleanFunction.fractionalExpectationThreshold_le_criticalProb`
- `BooleanFunction.minimalElements`, `BooleanFunction.maxMinimalCard`, `BooleanFunction.ellParam`, `BooleanFunction.ellParam_principalUpper`, `BooleanFunction.ellParam_hittingFamily`, `BooleanFunction.ellParam_cliqueFamily`
- `BooleanFunction.expectationThreshold_principalUpper`, `BooleanFunction.park_pham_principalUpper`, `BooleanFunction.expectationThreshold_dictator`, `BooleanFunction.park_pham_dictator`, `BooleanFunction.expectationThreshold_hittingFamily`, `BooleanFunction.park_pham_hittingFamily`, `BooleanFunction.expectationThreshold_cliqueFamily_eq_of_card_eq`, `BooleanFunction.park_pham_cliqueFamily_of_card_eq`
- `BooleanFunction.couponCollectorFamily`, `BooleanFunction.pBiasedMeasure_couponCollectorFamily`, `BooleanFunction.le_expectationThreshold_couponCollectorFamily`, `BooleanFunction.expectationThreshold_couponCollectorFamily_le`, `BooleanFunction.le_criticalProb_couponCollectorFamily`, `BooleanFunction.couponCollectorFamily_log_factor_lower_bound`, `BooleanFunction.park_pham_log_factor_necessary`, `BooleanFunction.park_pham_ell_floor_necessary`, `BooleanFunction.not_exists_criticalProb_of_not_isUpperSet`
- `BooleanFunction.park_pham_kahn_kalai`, `BooleanFunction.talagrand_fractional_expectation_threshold`, `BooleanFunction.park_pham_kahn_kalai_card`, `BooleanFunction.park_pham_kahn_kalai_upperClosure`, `BooleanFunction.park_pham_kahn_kalai_sandwich`, `BooleanFunction.one_half_le_pBiasedMeasure_of_park_pham`, `BooleanFunction.park_pham_cliqueFamily`

**Sources**: [Park & Pham 2023](https://doi.org/10.1090/jams/1028), *A proof of the Kahn-Kalai conjecture*; [Alweiss, Lovett, Wu & Zhang 2021](https://doi.org/10.4007/annals.2021.194.3.5), *Improved bounds for the sunflower lemma*; [Bollobás & Thomason 1987](https://doi.org/10.1007/bf02579198), *Threshold functions*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*


### Finite-Field Forward Differences, Planar Functions, and Bent Functions

`PaperLib.Combinatorics.BooleanFunction.FiniteFieldBent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/FiniteFieldBent/Basic.lean) · 52 public theorems · 2 definitions · 887 lines

This module develops foundational theory for finite-field forward difference identities, perfect nonlinear and planar functions, bent functions over finite fields, and the equivalence between bentness and perfect nonlinearity:

1. **Forward difference identities (`fwdDiff`)**: additive sum linearity, value-shift invariance, homomorphism shift, increment negation, and increment cocycle and telescoping identities (`fwdDiff_add_increment`, `fwdDiff_sum_increment`, `fwdDiff_nsmul_increment`) complementing Mathlib's `Mathlib.Algebra.Group.ForwardDiff` and `PaperLib.Algebra.Group.ForwardDifference`.
2. **Perfect nonlinear and planar functions (`PaperLib.FiniteField.IsPerfectNonlinear`, `PaperLib.Function.IsPlanar`)**: uniform fiber cardinality `Nat.card {x // fwdDiff a f x = y} = |F| ^ (d - 1)` for `a ≠ 0`, bridge to `Finset.filter` cardinality, invariance under additive automorphisms, translations, constants, additive homomorphisms, and nonzero scaling, affine nonexistence, `d = 1` equivalence `isPlanar_iff_isPerfectNonlinear` with `PaperLib.Function.IsPlanar` from `PaperLib.FieldTheory.Finite.PlanarFunction.Basic`, translation/negation/affine-nonexistence laws for `PaperLib.Function.IsPlanar`, characteristic-`2` impossibility (`not_isPlanar_of_char_eq_two`), and odd-characteristic quadratic witnesses (`isPlanar_sq_iff_char_ne_two`, `isPerfectNonlinear_quadNormSq_of_char_ne_two`).
3. **Bent functions and PN–bent equivalence (`PaperLib.FiniteField.IsBent`)**: flatness of exponential sums `‖∑ x, χ (f x - x ⬝ᵥ m)‖ = |F| ^ (d / 2)` for all nontrivial additive characters `χ ≠ 1`, normalized Fourier reformulation via `PaperLib.FiniteFieldDistance.vecFourier`, character-scaling (`IsBent.sum_mulShift`), affine and additive-automorphism invariance, the Wiener–Khinchin autocorrelation identity (`sum_norm_addChar_sq_mul_eq`), the unconditional equivalence `isBent_iff_isPerfectNonlinear` across all finite fields and dimensions `d : ℕ`, the `d = 1` specialization `isPlanar_iff_isBent`, and odd-characteristic quadratic bentness (`isBent_quadNormSq_of_char_ne_two`).

**Main declarations**

- `PaperLib.FiniteField.fwdDiff_sum`, `PaperLib.FiniteField.fwdDiff_const_add`, `PaperLib.FiniteField.fwdDiff_add_const`, `PaperLib.FiniteField.fwdDiff_add_addMonoidHom`, `PaperLib.FiniteField.fwdDiff_neg_increment`, `PaperLib.FiniteField.fwdDiff_add_increment`, `PaperLib.FiniteField.fwdDiff_sum_increment`, `PaperLib.FiniteField.fwdDiff_nsmul_increment`.
- `PaperLib.FiniteField.IsPerfectNonlinear`, `PaperLib.FiniteField.isPerfectNonlinear_iff`, `PaperLib.FiniteField.isPerfectNonlinear_iff_card_filter`, `PaperLib.FiniteField.isPerfectNonlinear_fin_zero`, `PaperLib.FiniteField.IsPerfectNonlinear.comp_addEquiv`, `PaperLib.FiniteField.IsPerfectNonlinear.postcomp_addEquiv`, `PaperLib.FiniteField.IsPerfectNonlinear.comp_add_right`, `PaperLib.FiniteField.IsPerfectNonlinear.add_addMonoidHom`, `PaperLib.FiniteField.IsPerfectNonlinear.add_const`, `PaperLib.FiniteField.IsPerfectNonlinear.const_add`, `PaperLib.FiniteField.IsPerfectNonlinear.neg`, `PaperLib.FiniteField.IsPerfectNonlinear.smul`, `PaperLib.FiniteField.not_isPerfectNonlinear_addMonoidHom`, `PaperLib.FiniteField.not_isPerfectNonlinear_const`, `PaperLib.FiniteField.isPerfectNonlinear_quadNormSq_of_char_ne_two`.
- `PaperLib.FiniteField.isPlanar_iff_isPerfectNonlinear`, `PaperLib.FiniteField.isPlanar_comp_add_right`, `PaperLib.FiniteField.isPlanar_neg`, `PaperLib.FiniteField.not_isPlanar_addMonoidHom`, `PaperLib.FiniteField.not_isPlanar_const`, `PaperLib.FiniteField.isPlanar_sq_of_char_ne_two`, `PaperLib.FiniteField.not_isPlanar_of_char_eq_two`, `PaperLib.FiniteField.isPlanar_sq_iff_char_ne_two`.
- `PaperLib.FiniteField.IsBent`, `PaperLib.FiniteField.isBent_iff`, `PaperLib.FiniteField.isBent_iff_norm_sq`, `PaperLib.FiniteField.isBent_iff_norm_eq_sqrt`, `PaperLib.FiniteField.vecFourier_comp_addChar_apply`, `PaperLib.FiniteField.isBent_iff_norm_vecFourier`, `PaperLib.FiniteField.isBent_fin_zero`, `PaperLib.FiniteField.IsBent.sum_mulShift`, `PaperLib.FiniteField.IsBent.smul`, `PaperLib.FiniteField.IsBent.add_const`, `PaperLib.FiniteField.IsBent.const_add`, `PaperLib.FiniteField.IsBent.neg`, `PaperLib.FiniteField.IsBent.comp_add_right`, `PaperLib.FiniteField.IsBent.add_dotProduct`, `PaperLib.FiniteField.IsBent.add_linearMap`, `PaperLib.FiniteField.sum_norm_addChar_sq_mul_eq`, `PaperLib.FiniteField.isBent_iff_isPerfectNonlinear`, `PaperLib.FiniteField.isPlanar_iff_isBent`, `PaperLib.FiniteField.IsBent.comp_addEquiv`, `PaperLib.FiniteField.IsBent.postcomp_addEquiv`, `PaperLib.FiniteField.not_isBent_const`, `PaperLib.FiniteField.not_isBent_fin_one_of_char_eq_two`, `PaperLib.FiniteField.isBent_quadNormSq_of_char_ne_two`.

**Literature-linked results**

- *theorem, exact match* — Proves forward difference identities, Parseval and Wiener-Khinchin difference identities for additive characters, the equivalence between perfect nonlinearity and bentness over finite fields, planar characterizations in dimension one, and quadratic non-existence in characteristic two. (52 declarations; Rothaus 1976; Dembowski & Ostrom 1968; Coulter & Matthews 1997)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Logachev, Salnikov & Yashchenko 2012](https://doi.org/10.1090/mmono/241), *Boolean Functions in Coding Theory and Cryptography*; [Crama & Hammer 2011](https://doi.org/10.1017/cbo9780511852008), *Boolean Functions*; [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Dembowski & Ostrom 1968](https://doi.org/10.1007/bf01111042), *Planes of order n with collineation groups of order n²*; [Coulter & Matthews 1997](https://doi.org/10.1023/a:1008292303803), *Planar Functions and Planes of Lenz-Barlotti Class II*


### Finite-Field Salem Sets, Uniform Salem Families, Graph Carriers, and Witnesses

`PaperLib.Combinatorics.BooleanFunction.FiniteFieldBent.Salem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BooleanFunction/FiniteFieldBent/Salem.lean) · 39 public theorems · 5 definitions · 527 lines

This module develops paper-independent foundational theory for finite-field `C`-Salem sets, character-uniform `C`-Salem sets, uniform Salem families across varying finite fields (following Iosevich–Rudnev), the graph embedding `PaperLib.FiniteField.graphSet`, coordinate hyperplanes, and concrete positive and negative witnesses:

1. **Pointwise and character-uniform `C`-Salem sets (`PaperLib.FiniteField.IsSalemWith`, `PaperLib.FiniteField.IsUniformSalemWith`)**: Fourier decay bound `‖vecFourier e (finsetIndicator E) m‖ ≤ C * (|F| ^ d)⁻¹ * √|E|` at nonzero frequencies `m ≠ 0`, monotonicity in `C`, unnormalized exponential-sum characterization `isSalemWith_iff_norm_sum_le`, empty/singleton/full-space cases, and translation invariance.
2. **Uniform Salem families (`PaperLib.FiniteField.IsSalemFamily`)**: family-level Salem property requiring a single constant `C > 0` independent of `|F i|` across an indexed family `E : ∀ i, Finset (Fin (d i) → F i)` and all nontrivial additive characters `χ ≠ 1`, together with positive family lemmas (`of_isUniformSalemWith`, empty, singleton, full-space, translation invariance).
3. **Graph carrier (`PaperLib.FiniteField.graphSet`) and coordinate hyperplanes (`PaperLib.FiniteField.coordHyperplane`)**: graph embedding `x ↦ Fin.snoc x (f x)` in `Fin (d + 1) → F`, coordinate hyperplane `{z ∈ F ^ (d + 1) | z (Fin.last d) = 0} = graphSet 0`, exact exponential-sum evaluation along the normal frequency `(0, 1)`, quantitative failure of `IsUniformSalemWith C` when `C ^ 2 < |F| ^ d`, and the asymptotic negative benchmark `not_isSalemFamily_coordHyperplane_primes` proving that coordinate hyperplanes in `(ZMod p) ^ (d + 2)` over `p : Nat.Primes` do *not* form a Salem family.
4. **Concrete ternary and binary bent/planar witnesses**: `x ↦ x ^ 2` vs `x ↦ x ^ 3` on `ZMod 3`, `quadNormSq` on `Fin 2 → ZMod 3`, and `x ↦ x ^ 2` vs `(x₀, x₁) ↦ x₀ * x₁` on `ZMod 2`.

**Main declarations**

- `PaperLib.FiniteField.IsSalemWith`, `PaperLib.FiniteField.isSalemWith_iff`, `PaperLib.FiniteField.IsSalemWith.apply`, `PaperLib.FiniteField.IsSalemWith.mono`, `PaperLib.FiniteField.isSalemWith_iff_norm_sum_le`, `PaperLib.FiniteField.isSalemWith_empty`, `PaperLib.FiniteField.isSalemWith_singleton`, `PaperLib.FiniteField.isSalemWith_univ`, `PaperLib.FiniteField.isSalemWith_map_addRight_iff`.
- `PaperLib.FiniteField.IsUniformSalemWith`, `PaperLib.FiniteField.isUniformSalemWith_iff`, `PaperLib.FiniteField.IsUniformSalemWith.apply`, `PaperLib.FiniteField.IsUniformSalemWith.mono`, `PaperLib.FiniteField.isUniformSalemWith_empty`, `PaperLib.FiniteField.isUniformSalemWith_singleton`, `PaperLib.FiniteField.isUniformSalemWith_univ`, `PaperLib.FiniteField.isUniformSalemWith_map_addRight_iff`.
- `PaperLib.FiniteField.IsSalemFamily`, `PaperLib.FiniteField.isSalemFamily_iff`, `PaperLib.FiniteField.IsSalemFamily.of_isUniformSalemWith`, `PaperLib.FiniteField.isSalemFamily_empty`, `PaperLib.FiniteField.isSalemFamily_singleton`, `PaperLib.FiniteField.isSalemFamily_univ`, `PaperLib.FiniteField.isSalemFamily_map_addRight_iff`.
- `PaperLib.FiniteField.snoc_graph_inj`, `PaperLib.FiniteField.graphSet`, `PaperLib.FiniteField.mem_graphSet_iff`, `PaperLib.FiniteField.card_graphSet`, `PaperLib.FiniteField.sum_graphSet`, `PaperLib.FiniteField.coordHyperplane`, `PaperLib.FiniteField.mem_coordHyperplane_iff`, `PaperLib.FiniteField.card_coordHyperplane`, `PaperLib.FiniteField.norm_sum_coordHyperplane_last_one`, `PaperLib.FiniteField.not_isUniformSalemWith_coordHyperplane_of_lt`, `PaperLib.FiniteField.instFactPrimeNatPrimes`, `PaperLib.FiniteField.not_isSalemFamily_coordHyperplane_primes`.
- `PaperLib.FiniteField.isPlanar_sq_zmod_three`, `PaperLib.FiniteField.isPerfectNonlinear_sq_fin_one_zmod_three`, `PaperLib.FiniteField.isBent_sq_fin_one_zmod_three`, `PaperLib.FiniteField.isBent_quadNormSq_two_zmod_three`, `PaperLib.FiniteField.not_isPlanar_cube_zmod_three`, `PaperLib.FiniteField.not_isPerfectNonlinear_cube_fin_one_zmod_three`, `PaperLib.FiniteField.not_isBent_cube_fin_one_zmod_three`, `PaperLib.FiniteField.not_isPlanar_sq_zmod_two`, `PaperLib.FiniteField.isBent_mul_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Proves empty, singleton, full-space, and translation-invariance laws for Salem sets and uniform Salem families, exact normal-frequency exponential sums on coordinate hyperplanes refuting uniform Salem bounds, and concrete ternary and binary planar/bent witnesses. (40 declarations; Chen 2018; Hart, Iosevich, Koh & Rudnev 2010; Coulter & Matthews 1997)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Chen 2018](https://doi.org/10.4310/arkiv.2018.v56.n1.a4), *Salem sets in vector spaces over finite fields*; [Hart, Iosevich, Koh & Rudnev 2010](https://doi.org/10.1090/s0002-9947-2010-05232-8), *Averages over hyperplanes, sum-product theory in vector spaces over finite fields and the Erdős-Falconer distance conjecture*; [Coulter & Matthews 1997](https://doi.org/10.1023/a:1008292303803), *Planar Functions and Planes of Lenz-Barlotti Class II*


