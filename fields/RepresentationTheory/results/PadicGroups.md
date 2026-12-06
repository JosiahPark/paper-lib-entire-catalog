# Padic Groups

Area `PaperLib.RepresentationTheory.PadicGroups` of DeepMind's PaperLib: 32 modules, 1,083 public theorems, 345 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IwahoriBruhatDecomposition` | 34 | Iwahori Subgroup, Extended Affine Weyl Group, and the Bruhat–Iwahori Decomposition |
| `IwahoriHecke/AffineInversion` | 36 | Affine Root Hyperplanes, Finite Inversion Sets, and Metric Laws of Iwahori Length |
| `IwahoriHecke/AffineLength` | 39 | Reflection Dichotomies, Reduced Words, and Coweight Length Additivity |
| `IwahoriHecke/BasisUnits` | 52 | Iwahori–Matsumoto Basis Consequences, Descent Multiplication, and Invertibility |
| `IwahoriHecke/BernsteinCenter` | 31 | Bernstein's Center Theorem and the Spherical Hecke Corner Isomorphism |
| `IwahoriHecke/BernsteinLattice` | 11 | The Bernstein–Lusztig Bases and Faithfulness of the Coweight Subalgebra |
| `IwahoriHecke/ConvBasis` | 16 | Double-Coset Basis, Length-Additive Convolution, and the Concrete Iwahori–Matsumoto Basis |
| `IwahoriHecke/ConvRelations` | 13 | Concrete Quadratic Relations and Single-Step Iwahori Convolution |
| `IwahoriHecke/CosetDisjoint` | 47 | Bruhat–Iwahori Double-Coset Disjointness and Single-Step Left-Coset Decompositions |
| `IwahoriHecke/CosetModule` | 25 | Concrete Iwahori and Spherical Convolution Algebras, Spherical Corner, and Normalizer Shift |
| `IwahoriHecke/CosetValuation` | 24 | Valuation Uniqueness of Extended Affine Weyl Representatives in Bruhat–Iwahori Double Cosets |
| `IwahoriHecke/CoweightInvariants` | 26 | Weyl-Invariant Coweight Algebras, Lexicographic Torsion-Freeness, and Demazure Operators |
| `IwahoriHecke/Defs` | 34 | Foundational Carrier Definitions for Iwahori–Bruhat and Hecke Theory |
| `IwahoriHecke/DominantCoweight` | 26 | Dominant Coweights, Coxeter Descent, and Invertible Translation Basis Elements |
| `IwahoriHecke/ExtendedWeyl` | 104 | Semidirect Structure, Kottwitz Splitting, and Monomial Embedding of `ExtendedAffineWeyl` |
| `IwahoriHecke/IwahoriFactorization` | 42 | Matrix-Entry Characterizations, Pro-Unipotent Radical, and Iwahori Factorization |
| `IwahoriHecke/IwahoriSubgroup` | 32 | Root Subgroups, Integral Torus, and Hecke Commensurability of the Iwahori Subgroup |
| `IwahoriHecke/LatticeTwists` | 34 | Bernstein Coweight Elements, Demazure–Lusztig Operators, and Commutation Relations |
| `IwahoriHecke/PadicWitnesses` | 76 | Concrete $p$-Adic Witnesses and Hypothesis-Sharpness Counterexamples |
| `IwahoriHecke/PivotReduction` | 43 | Constructive Iwahori Gauss–Bruhat Elimination and Double-Coset Surjectivity |
| `IwahoriHecke/SphericalCorner` | 22 | General Open-Subgroup Spherical Idempotents and the Hecke Corner Isomorphism |
| `IwasawaConstantTransform` | 23 | The Normalized Harish-Chandra–Satake Constant-Term Transform |
| `LocalWhittakerUnique` | 78 | Local Whittaker Multiplicity One for General Linear Groups |
| `SatakeHecke/CongruenceAveraging` | 29 | Smooth Unramified Representations, Spherical Hecke Action, and Congruence Averaging |
| `SatakeHecke/ConvolutionAlgebra` | 27 | The Spherical Hecke Convolution Algebra and Cartan Basis |
| `SatakeHecke/DoubleCosetDecomposition` | 16 | Cartan Double-Coset Decomposition and Coweight Dominance |
| `SatakeHecke/IwasawaSubgroups` | 49 | Discrete Valuation Subgroups, Congruence Stabilization, and Iwasawa Decomposition |
| `SatakeHecke/MinisculeCosetCount` | 7 | Miniscule Double-Coset Criterion and Exact Miniscule Orbital Counts |
| `SatakeHecke/OrbitalCosetCount` | 8 | Unipotent Semidirect Decomposition and Cartan Orbital Coset Counts |
| `SatakeHecke/OrbitalMinorBounds` | 26 | Weyl Coweight Pairings and Unipotent Orbital Minor Bounds |
| `SatakeHecke/UnramifiedPrincipalSeries` | 27 | Normalized Unramified Principal Series and Canonical Irreducible Subquotients |
| `SphericalCharacterBijection` | 26 | The Satake Algebra Isomorphism, Spherical Characters, and Unramified Classification |

### Iwahori Subgroup, Extended Affine Weyl Group, and the Bruhat–Iwahori Decomposition

`PaperLib.RepresentationTheory.PadicGroups.IwahoriBruhatDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriBruhatDecomposition.lean) · 34 public theorems · 18 definitions · 1,448 lines

This headline textbook module unifies the foundational theory of the Iwahori subgroup $I_n(F) \le \mathrm{GL}_n(\mathcal{O}_F) \le \mathrm{GL}_n(F)$, the extended affine Weyl group $\widetilde{W}_n = X_*(T_n) \rtimes S_n$, the affine root hyperplane length function $\ell(w)$, the disjoint Bruhat–Iwahori double-coset decomposition $\mathrm{GL}_n(F) = \bigsqcup_{w \in \widetilde{W}_n} I_n(F) \dot{w}_\varpi I_n(F)$, and the affine Schubert cell equivalence $I_n(F) \dot{w}_\varpi I_n(F) / I_n(F) \simeq k_F^{\ell(w)}$ with index $[I_n(F) \dot{w}_\varpi I_n(F) : I_n(F)] = q^{\ell(w)}$ across all ranks $n \in \mathbb{N}$:

1. **Bruhat–Iwahori quotient (`IwahoriDoubleCosetQuotient`, `iwahoriBruhatEquiv`, `iwahoriBruhatIndex`, `iwahoriBruhatDecomposition`)**: double-coset bijection.
2. **Affine root transvections (`affineRootTransvection`, `monomialGL_conj_affineRootTransvection`, `oppSimpleFiniteRootTransvection_mem_doubleCoset`, `oppLowestAffineRootTransvection_mem_doubleCoset_of_irreducible`)**: Steinberg reflection law.
3. **Schubert cells (`iwahoriDoubleCosetLeftQuotientEquivFinFun`, `iwahoriDoubleCosetLeftQuotient_natCard`)**: $I_n \dot{w}_\varpi I_n / I_n \simeq k_F^{\ell(w)}$.
4. **$p$-Adic witnesses and sharpness (`padicIwahoriBruhatEquiv`, `sharpness_borel_mul_iwahori_ne_univ`)**: $\mathbb{Q}_p$ indices and $P_{(0\,1)} \notin B_2 I_2$.

**Public declarations** (extracted from source; the module docstring lists none)

`iwahoriDoubleCosetSetoid`, `IwahoriDoubleCosetQuotient`, `iwahoriDoubleCosetMk`, `iwahoriDoubleCosetMk_eq_iff`, `iwahoriGaussDoubleCoset_eq_iwahoriDoubleCosetSet`, `iwahoriBruhat_existsUnique_of_irreducible`, `iwahoriBruhatEquivOfIrreducible`, `iwahoriBruhatEquivOfIrreducible_apply`, `iwahoriBruhat_existsUnique_doubleCoset`, `iwahoriBruhatEquiv`, `iwahoriBruhatEquiv_apply`, `iwahoriBruhatIndex`, `mem_iwahoriDoubleCosetSet_iwahoriBruhatIndex`, `iwahoriBruhatIndex_eq_iff`, `iwahoriBruhatIndex_monomialGL`, `iwahoriBruhatIndex_one`, `iwahoriBruhatIndex_eq_one_iff`, `iwahoriBruhatIndex_inv`, `iwahoriBruhatIndex_mul_left_of_mem`, `iwahoriBruhatIndex_mul_right_of_mem`, `mem_integralGLSubgroup_iff_iwahoriBruhatIndex_coweight_eq_zero`, `iwahoriBruhatDecomposition`, `affineRootTransvection`, `affineRootTransvection_zero`, `affineRootTransvection_mul`, `affineRootTransvection_inv`, `monomialGL_conj_affineRootTransvection`, `affineRootTransvection_mem_iwahoriSubgroup_of_irreducible`, `affineRootTransvection_mem_iwahoriSubgroup`, `oppSimpleFiniteRootTransvection_mem_doubleCoset`, `oppLowestAffineRootTransvection_mem_doubleCoset_of_irreducible`, `simpleReflRoot`, `simpleReflCosetRep`, `simpleReflRoot_spec`, `monomialGL_inv_of_isSimpleAffineRefl`, `iwahoriDoubleCosetSet_simple_mul_eq_of_irreducible`, `iwahoriDoubleCosetLeftQuotientSimpleMulEquivOfIrreducible`, `iwahoriDoubleCosetLeftQuotientMulOmegaShiftZpowEquivOfIrreducible`, `uniqueIwahoriDoubleCosetLeftQuotientOne`, `iwahoriDoubleCosetSchubertEquivOfLength` …

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Renard 2010](https://openalex.org/W597199548), *Représentations des groupes réductifs p-adiques*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Affine Root Hyperplanes, Finite Inversion Sets, and Metric Laws of Iwahori Length

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.AffineInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/AffineInversion.lean) · 36 public theorems · 10 definitions · 632 lines

This module constructs the affine root system $\Phi_{\mathrm{aff}}$ of $\mathrm{GL}_n$, its Iwahori positivity partition $\Phi_{\mathrm{aff}} = \Phi_{\mathrm{aff}}^+ \sqcup (-\Phi_{\mathrm{aff}}^+)$, the left action of the extended affine Weyl group $\widetilde{W}_n = X_*(T_n) \rtimes S_n$, and the explicit finite root inversion set `PadicGroups.affineInversionSet` whose cardinality equals `PadicGroups.iwahoriLength`. From this combinatorial realization we deduce inversion symmetry `ℓ(w⁻¹) = ℓ(w)`, triangle subadditivity `ℓ(w₁ w₂) ≤ ℓ(w₁) + ℓ(w₂)`, and the exact root-inversion criteria for length additivity.

**Main declarations**

- `PadicGroups.AffineRoot`, `PadicGroups.IsPositiveAffineRoot`, `PadicGroups.oppAffineRoot`, `PadicGroups.simpleFiniteRoot`, `PadicGroups.lowestAffineRoot`
- `PadicGroups.affineRootAct`, `PadicGroups.affineRootAct_one`, `PadicGroups.affineRootAct_mul`, `PadicGroups.affineRootAct_oppAffineRoot`
- `PadicGroups.affinePairInversionSet`, `PadicGroups.affineInversionSet`, `PadicGroups.mem_affineInversionSet_iff`, `PadicGroups.card_affineInversionSet_eq_iwahoriLength`
- `PadicGroups.iwahoriLength_inv`, `PadicGroups.iwahoriLength_mul_le`, `PadicGroups.iwahoriLength_mul_eq_add_iff`, `PadicGroups.iwahoriLength_mul_eq_add_iff_forall_inv`

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Reflection Dichotomies, Reduced Words, and Coweight Length Additivity

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.AffineLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/AffineLength.lean) · 39 public theorems · 4 definitions · 1,262 lines

Building on the finite affine root inversion set from `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.AffineInversion`, this module proves the single-step reflection dichotomies for `PadicGroups.simpleFiniteRefl` and `PadicGroups.affineRefl`, characterizes the length-zero subgroup as the cyclic group generated by `PadicGroups.omegaShift`, establishes reduced-word generation of `PadicGroups.ExtendedAffineWeyl`, and proves the dominant, strictly dominant, and fundamental coweight length-additivity identities underlying Bernstein's presentation of the Iwahori–Hecke algebra.

**Main declarations**

- `PadicGroups.affineInversionSet_simpleFiniteRefl`, `PadicGroups.iwahoriLength_simpleFiniteRefl`, `PadicGroups.affineInversionSet_affineRefl`, `PadicGroups.iwahoriLength_affineRefl`, `PadicGroups.iwahoriLength_simpleFiniteRefl_mul`, `PadicGroups.iwahoriLength_affineRefl_mul`
- `PadicGroups.iwahoriLength_omegaShift_zpow`, `PadicGroups.iwahoriLength_eq_zero_iff_exists_omegaShift_zpow`, `PadicGroups.IsSimpleAffineRefl`, `PadicGroups.iwahoriLength_exists_reduced_word_mul_omegaShift_zpow`, `PadicGroups.iwahoriLength_le_length_of_eq_prod_mul_omegaShift_zpow`
- `PadicGroups.iwahoriLength_coweightElem_of_isDominant`, `PadicGroups.iwahoriLength_coweightElem_add_of_isDominant`, `PadicGroups.iwahoriLength_dominant_mul_finiteWeylElem`, `PadicGroups.iwahoriLength_strictDominant_mul_finiteWeylElem`, `PadicGroups.iwahoriLength_finiteWeylElem_mul_strictDominant`
- `PadicGroups.fundamentalCoweight`, `PadicGroups.isDominantCoweight_fundamentalCoweight`, `PadicGroups.twoRhoEval_fundamentalCoweight`, `PadicGroups.iwahoriLength_coweightElem_fundamentalCoweight`, `PadicGroups.fundamentalCoweight_refl_mul_sq`, `PadicGroups.iwahoriLength_fundamentalCoweight_refl_mul_sq`

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Iwahori–Matsumoto Basis Consequences, Descent Multiplication, and Invertibility

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.BasisUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/BasisUnits.lean) · 52 public theorems · 8 definitions · 1,406 lines

This module establishes the standalone reflection-step and reduced-word properties of `PadicGroups.iwahoriLength` on `PadicGroups.ExtendedAffineWeyl n` and derives the fundamental algebraic consequences of `PadicGroups.IwahoriMatsumotoBasis`:

1. **Standalone length and descent properties**: shift invariance `heckePres_iwahoriLength_omega_mul` and `heckePres_iwahoriLength_mul_omega`, length-zero characterization `heckePres_iwahoriLength_eq_zero_iff`, reflection lengths `heckePres_iwahoriLength_simple` and `heckePres_iwahoriLength_affine`, inversion symmetry `heckePres_iwahoriLength_inv`, submultiplicativity `heckePres_iwahoriLength_mul_le`, and reflection step dichotomies and descent existence.
2. **Quadratic, shift, and descent formulas on `IwahoriMatsumotoBasis`**: quadratic expansions `IwahoriMatsumotoBasis.basis_simpleFiniteRefl_sq` and `IwahoriMatsumotoBasis.basis_affineRefl_sq`, shift multiplicativity and the unconditional unit `PadicGroups.iwahoriBasisOmegaUnit` (valid for arbitrary `q ∈ R`), and the simple-reflection descent multiplication formulas `PadicGroups.iwahoriBasis_simpleFiniteRefl_mul_of_descent` and `PadicGroups.iwahoriBasis_affineRefl_mul_of_descent`.
3. **Invertibility of all basis elements when `q ∈ Rˣ`**: explicit reflection units `PadicGroups.iwahoriBasisSimpleUnit` and `PadicGroups.iwahoriBasisAffineUnit` with inverse `q⁻¹ T_s - (1 - q⁻¹) 1`, deduced invertibility `PadicGroups.iwahoriBasisUnit` of every basis element `T_w`, and the rank-one basis witness `PadicGroups.rankOneIwahoriBasis` for arbitrary `q ∈ R`.

**Main declarations**

- `PadicGroups.IwahoriMatsumotoBasis.basis_simpleFiniteRefl_sq`, `PadicGroups.IwahoriMatsumotoBasis.basis_affineRefl_sq`
- `PadicGroups.iwahoriBasis_omegaShift_mul`, `PadicGroups.iwahoriBasis_mul_omegaShift`, `PadicGroups.iwahoriBasisOmegaUnit`
- `PadicGroups.iwahoriBasis_eq_simpleFiniteRefl_mul_of_descent`, `PadicGroups.iwahoriBasis_simpleFiniteRefl_mul_of_descent`, `PadicGroups.iwahoriBasis_eq_affineRefl_mul_of_descent`, `PadicGroups.iwahoriBasis_affineRefl_mul_of_descent`
- `PadicGroups.iwahoriBasisSimpleUnit`, `PadicGroups.iwahoriBasisAffineUnit`, `PadicGroups.isUnit_iwahoriBasis`, `PadicGroups.iwahoriBasisUnit`, `PadicGroups.rankOneIwahoriBasis`

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*


### Bernstein's Center Theorem and the Spherical Hecke Corner Isomorphism

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.BernsteinCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/BernsteinCenter.lean) · 31 public theorems · 23 definitions · 1,188 lines

Building on `PadicGroups.wInvariantCoweightSubalgebra` and `PadicGroups.coweightDemazureOp` from `CoweightInvariants`, this module establishes the Bernstein–Lusztig center theorem and the Bernstein–Satake spherical corner isomorphism for the Iwahori–Matsumoto Hecke algebra of $\mathrm{GL}_n(F)$:

1. **Finite inversion count and Bernstein–Lusztig presentation**: inversion count `PadicGroups.permInvCount`, the decoupled presentation `PadicGroups.BernsteinLusztigPresentation K q n A`, and concrete unconditional witnesses `PadicGroups.groupAlgebraBernsteinPresentation` (at `q = 1` for every `n : ℕ`) and `PadicGroups.rankOneBernsteinPresentation` / `PadicGroups.lowRankBernsteinPresentation` (for arbitrary `q : K` when `n ≤ 1`).
2. **Bernstein's center theorem**: the `K`-algebra isomorphism `PadicGroups.BernsteinLusztigPresentation.bernsteinCenterAlgEquiv` identifying `Z(A)` with `K[X_*(T_n)]^{S_n}` unconditionally for every parameter `q : K` (including `q = 1` and all prime powers `q ≥ 2`).
3. **Bernstein–Satake center-to-corner isomorphism**: the Poincaré sum `PadicGroups.poincareSum`, the normalized spherical idempotent `PadicGroups.BernsteinLusztigPresentation.sphericalIdem`, and the `K`-algebra isomorphism `PadicGroups.BernsteinLusztigPresentation.centerToSphericalCornerAlgEquiv` identifying `Z(A)` with `e_K A e_K` whenever `q ≠ 0` and `poincareSum q n ≠ 0`, together with unconditional specializations over `ℂ` for all natural `m ≥ 1` and positive reals `r > 0`.

**Main declarations**

- `PadicGroups.permInvCount`, `PadicGroups.permInvCount_adjacent_swap`
- `PadicGroups.BernsteinLusztigPresentation`, `PadicGroups.groupAlgebraBernsteinPresentation`, `PadicGroups.lowRankBernsteinPresentation`, `PadicGroups.rankOneBernsteinPresentation`
- `PadicGroups.BernsteinLusztigPresentation.bernsteinCenterAlgEquiv`, `PadicGroups.groupAlgebraBernsteinCenterAlgEquiv`, `PadicGroups.rankOneBernsteinCenterAlgEquiv`
- `PadicGroups.poincareSum`, `PadicGroups.poincareSum_natCast_ne_zero`, `PadicGroups.poincareSum_complex_ofReal_ne_zero`
- `PadicGroups.BernsteinLusztigPresentation.heckeSphericalIdem`, `PadicGroups.BernsteinLusztigPresentation.sphericalIdem`, `PadicGroups.BernsteinLusztigPresentation.isIdempotentElem_sphericalIdem`, `PadicGroups.BernsteinLusztigPresentation.centerToSphericalCornerAlgEquiv`, `PadicGroups.BernsteinLusztigPresentation.sphericalCornerToWInvariantAlgEquiv`, `PadicGroups.BernsteinLusztigPresentation.sphericalCorner_mul_comm`

**Sources**: [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*; [Borel 1976](https://doi.org/10.1007/bf01390139), *Admissible representations of a semi-simple group over a local field with vectors fixed under an Iwahori subgroup*


### The Bernstein–Lusztig Bases and Faithfulness of the Coweight Subalgebra

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.BernsteinLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/BernsteinLattice.lean) · 11 public theorems · 5 definitions · 1,123 lines

This module completes the Bernstein–Lusztig structure theorem for any `R`-algebra `A` equipped with an `IwahoriMatsumotoBasis R ((qHalf : R) ^ 2) n A` over an arbitrary commutative ring `R` and unit `qHalf : Rˣ`:

1. **Dominant and alcove-shift factorizations**: for every dominant coweight `ν` (and in particular every strictly dominant coweight) and permutation `σ ∈ S_n`, `H.basis (coweightElem ν) * H.basis (finiteWeylElem σ) = H.basis ⟨ν, σ⟩`, while `T_{omegaShift n}` and `T_{(omegaShift n)⁻¹}` factor as single monomials `qHalf^c • Θ_{±e_k} * T_{γ^{±1}}`.
2. **Unitriangular finite-Weyl length filtration**: with respect to the finite Weyl length filtration `F_{< m} = span { Θ_ν T_τ | ℓ(τ) < m }`, every right product `T_σ Θ_lam` is congruent modulo `F_{< ℓ(σ)}` to `Θ_{σ(lam)} T_σ`.
3. **Left and right Bernstein–Lusztig bases and injectivity**: `(lam, σ) ↦ Θ_lam T_σ` and `(σ, lam) ↦ T_σ Θ_lam` form `R`-linear bases `PadicGroups.bernsteinLeftBasis` and `PadicGroups.bernsteinRightBasis` of `A`, and `PadicGroups.bernsteinSubalgHom` is injective (`PadicGroups.bernsteinSubalgHom_injective`).

**Main declarations**

- `PadicGroups.bernsteinBasis_coweight_mul_finiteWeyl`, `PadicGroups.bernsteinBasis_strictDominant_mul_finiteWeyl`
- `PadicGroups.bernsteinBasis_omegaShift`, `PadicGroups.bernsteinBasis_omegaShift_inv`
- `PadicGroups.bernsteinLeftFamily`, `PadicGroups.bernsteinLeftBasis`
- `PadicGroups.bernsteinRightFamily`, `PadicGroups.bernsteinRightBasis`
- `PadicGroups.bernsteinSubalgHom_injective`

**Sources**: [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*


### Double-Coset Basis, Length-Additive Convolution, and the Concrete Iwahori–Matsumoto Basis

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.ConvBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/ConvBasis.lean) · 16 public theorems · 5 definitions · 486 lines

Combining the Bruhat–Iwahori double-coset bijection and Schubert cardinality formulas of `PaperLib.RepresentationTheory.PadicGroups.IwahoriBruhatDecomposition` with the reflection quadratic and single-step convolution relations of `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.ConvRelations`, this module establishes that the characteristic double-coset operators `PadicGroups.heckeConvT F ϖ R w` form an `IwahoriMatsumotoBasis` of the concrete convolution algebra `PadicGroups.IwahoriConvHecke F n R` at parameter `q = Nat.card 𝓀[F]` over any commutative ring `R`:

1. **Double-coset bijection and general degree formula**: the canonical equivalence `PadicGroups.heckeConvCosetEquiv` identifying `ExtendedAffineWeyl n` with `HeckeCoset (⊤) (iwahoriSubgroup F n) (iwahoriSubgroup F n)`, and the general degree identity `PadicGroups.heckeConvCoset_degree_eq` proving `(heckeConvCoset F ϖ w).degree = q^{ℓ(w)}` for all `w ∈ W̃_n`.
2. **Length-additive braid multiplication**: root-transvection conjugation bridges discharging the positivity hypotheses of `heckeConvT_simpleFiniteRefl_mul_of_conj_mem` and `heckeConvT_affineRefl_mul_of_conj_mem`, subadditivity `PadicGroups.iwahoriLength_mul_le`, and the general length-additive convolution law `PadicGroups.heckeConvT_mul_of_length_add` (`ℓ(w₁ * w₂) = ℓ(w₁) + ℓ(w₂) → T_{w₁} * T_{w₂} = T_{w₁ * w₂}`).
3. **Bundled `IwahoriMatsumotoBasis`**: the `R`-linear basis `PadicGroups.iwahoriConvBasis` and the bundled structure `PadicGroups.iwahoriConvMatsumotoBasis` on `IwahoriConvHecke F n R`.

**Main declarations**

- `PadicGroups.heckeConvCosetEquiv`, `PadicGroups.heckeConvCoset_injective`, `PadicGroups.heckeConvCoset_surjective`, `PadicGroups.heckeConvCoset_eq_iff`
- `PadicGroups.heckeConvLeftQuotientEquiv`, `PadicGroups.heckeConvCoset_degree_eq`
- `PadicGroups.heckeConvT_simpleFiniteRefl_mul_of_length_succ`, `PadicGroups.heckeConvT_affineRefl_mul_of_length_succ`, `PadicGroups.heckeConvT_simple_mul_of_length_succ`, `PadicGroups.iwahoriLength_simple_mul_le`, `PadicGroups.heckeConvT_mul_of_length_add`
- `PadicGroups.iwahoriConvLinearEquiv`, `PadicGroups.iwahoriConvBasis`, `PadicGroups.iwahoriConvMatsumotoBasis`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Renard 2010](https://openalex.org/W597199548), *Représentations des groupes réductifs p-adiques*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Concrete Quadratic Relations and Single-Step Iwahori Convolution

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.ConvRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/ConvRelations.lean) · 13 public theorems · 2 definitions · 1,218 lines

Building on `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.CosetModule`, this module proves the degree formulas `(heckeConvCoset F ϖ s).degree = Nat.card 𝓀[F]`, the concrete finite and affine reflection quadratic relations `(T_s + 1)(T_s - q) = 0` at `q = Nat.card 𝓀[F]`, and the single-step length-increasing convolution laws `heckeConvT_simpleFiniteRefl_mul_of_conj_mem` and `heckeConvT_affineRefl_mul_of_conj_mem` in `PadicGroups.IwahoriConvHecke F n R` via the faithful right action on `LeftCosetModule`.

**Public declarations** (extracted from source; the module docstring lists none)

`glTransv_mem_iwahoriSubgroup_of_lt`, `glAffineRootTransv_mem_iwahoriSubgroup`, `heckeConvCoset_degree_simpleFiniteRefl`, `heckeConvCoset_degree_affineRefl`, `heckeConvT_mul_self_simpleFiniteRefl`, `heckeConvT_quadratic_finite`, `heckeConvT_quadratic_affine`, `heckeConvT_simpleFiniteRefl_mul_of_conj_mem`, `heckeConvT_affineRefl_mul_of_conj_mem`, `heckeConvT_simpleFiniteRefl_mul_one`, `heckeConvT_affineRefl_mul_one`, `heckeConvT_padicTwo_glTwo_relations`, `heckeConvT_padicThree_glThree_relations`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Bruhat–Iwahori Double-Coset Disjointness and Single-Step Left-Coset Decompositions

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.CosetDisjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/CosetDisjoint.lean) · 47 public theorems · 7 definitions · 1,374 lines

Building on the valuation uniqueness theory of `CosetValuation`, this module proves pairwise disjointness of Bruhat–Iwahori double cosets $I_n(F) \dot{w}_\varpi I_n(F) \subseteq \mathrm{GL}_n(F)$ across $\widetilde{W}_n = X_*(T_n) \rtimes S_n$, constructs the induced left-coset quotient family $I_n(F) \dot{w}_\varpi I_n(F) / I_n(F) \subseteq \mathrm{GL}_n(F) / I_n(F)$, and establishes explicit residue-field-indexed left-coset decompositions for every simple finite reflection $s_i$ and the lowest-alcove affine reflection $s_{\mathrm{aff}}$ across all ranks $n \in \mathbb{N}$:

1. **Double-coset sharpness and pairwise disjointness**: exact equality characterization `PadicGroups.iwahoriDoubleCosetSet_eq_iff` ($I_n(F) \dot{w}_{1,\varpi} I_n(F) = I_n(F) \dot{w}_{2,\varpi} I_n(F) \iff w_1 = w_2$), pairwise disjointness `PadicGroups.pairwiseDisjoint_iwahoriDoubleCosetSet`, and the left-coset quotient carrier `PadicGroups.iwahoriDoubleCosetLeftQuotient` with `PadicGroups.pairwiseDisjoint_iwahoriDoubleCosetLeftQuotient`.
2. **Pointed residue lift and finite simple-reflection left cosets**: a pointed section `PadicGroups.simpleReflCosetResidueLift` ($k_F \to \mathcal{O}_F$ with $0 \mapsto 0$), the upper root transvection `PadicGroups.simpleReflCosetFiniteUpper` ($1 + \widetilde{x} E_{i, i+1}$), unique factorization `PadicGroups.simpleReflCosetFinite_existsUnique` of every element in $I_n(F) \dot{s}_i I_n(F)$, and the canonical bijection `PadicGroups.simpleReflCosetFiniteQuotientEquiv` ($k_F \simeq I_n(F) \dot{s}_i I_n(F) / I_n(F)$).
3. **Lowest-alcove affine simple-reflection left cosets**: for $2 \le n$, the lower affine root transvection `PadicGroups.simpleReflCosetAffineLower` ($1 + \widetilde{x} \varpi E_{n-1, 0}$), unique factorization `PadicGroups.simpleReflCosetAffine_existsUnique_of_irreducible` and `PadicGroups.simpleReflCosetAffine_existsUnique` of every element in $I_n(F) \dot{s}_{\mathrm{aff},\varpi} I_n(F)$, and the canonical bijection `PadicGroups.simpleReflCosetAffineQuotientEquiv` ($k_F \simeq I_n(F) \dot{s}_{\mathrm{aff},\varpi} I_n(F) / I_n(F)$).

**Main declarations**

- `PadicGroups.iwahoriDoubleCosetSet_eq_iff_of_irreducible`, `PadicGroups.iwahoriDoubleCosetSet_eq_iff`, `PadicGroups.disjoint_iwahoriDoubleCosetSet`, `PadicGroups.pairwiseDisjoint_iwahoriDoubleCosetSet`
- `PadicGroups.iwahoriDoubleCosetLeftQuotient`, `PadicGroups.pairwiseDisjoint_iwahoriDoubleCosetLeftQuotient`
- `PadicGroups.simpleReflCosetResidueLift`, `PadicGroups.simpleReflCosetFinite_index_ne`, `PadicGroups.simpleReflCosetFiniteUpper`, `PadicGroups.simpleReflCosetFinite_existsUnique_of_section`, `PadicGroups.simpleReflCosetFinite_existsUnique`, `PadicGroups.simpleReflCosetFiniteQuotientEquiv`, `PadicGroups.simpleReflCosetFinite_natCard_leftQuotient`
- `PadicGroups.simpleReflCosetAffine_index_ne`, `PadicGroups.simpleReflCosetAffineLower`, `PadicGroups.simpleReflCosetAffine_existsUnique_of_section_of_irreducible`, `PadicGroups.simpleReflCosetAffine_existsUnique_of_irreducible`, `PadicGroups.simpleReflCosetAffine_existsUnique`, `PadicGroups.simpleReflCosetAffineQuotientEquivOfIrreducible`, `PadicGroups.simpleReflCosetAffineQuotientEquiv`, `PadicGroups.simpleReflCosetAffine_natCard_leftQuotient`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Concrete Iwahori and Spherical Convolution Algebras, Spherical Corner, and Normalizer Shift

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.CosetModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/CosetModule.lean) · 25 public theorems · 9 definitions · 810 lines

Building on `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.IwahoriSubgroup` and `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.SphericalCorner`, this module equips `PadicGroups.IwahoriConvHecke F n R` and `PadicGroups.SphericalConvHecke F n R` with `Algebra R` instances, constructs the complex spherical corner isomorphism `PadicGroups.iwahoriSphericalCornerAlgEquiv`, defines the concrete Iwahori double-coset operators `PadicGroups.heckeConvT F ϖ R w`, and proves that `monomialGL ϖ (omegaShift n)` normalizes `iwahoriSubgroup F n`.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_iwahoriSubgroup_iff_integral_and_valuation`, `IwahoriConvHecke`, `SphericalConvHecke`, `iwahoriSphericalRelIndex_ne_zero`, `iwahoriSphericalRelIndexUnit`, `iwahoriSphericalRelIndexUnit_coe`, `iwahoriSphericalIdem`, `isIdempotentElem_iwahoriSphericalIdem`, `iwahoriSphericalCornerAlgEquiv`, `iwahoriSphericalCornerAlgEquiv_apply`, `iwahoriSphericalCornerAlgEquiv_symm_one_val`, `iwahoriSphericalCorner_padicTwo`, `iwahoriSphericalCorner_padicThree`, `heckeConvCoset`, `heckeConvT`, `heckeConvT_def`, `heckeConvCoset_one`, `heckeConvT_one`, `glTransv`, `glTransv_def`, `glAffineRootTransv`, `glTransv_zero`, `glTransv_add`, `glAffineRootTransv_zero`, `glAffineRootTransv_add`, `heckeConv_monomialGL_apply_eq`, `heckeConv_monomialGL_omegaShift_mem_normalizer`, `heckeConvT_omegaShift_zpow_mul`, `heckeConvT_mul_omegaShift_zpow`, `heckeConvT_omegaShift_mul`, `heckeConvT_mul_omegaShift`, `heckeConv_affineRefl_eq_omegaShift_conj`, `heckeConvT_affineRefl_eq_conj`, `heckeConv_omegaShift_conj_glTransv_zero`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Renard 2010](https://openalex.org/W597199548), *Représentations des groupes réductifs p-adiques*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Borel 1976](https://doi.org/10.1007/bf01390139), *Admissible representations of a semi-simple group over a local field with vectors fixed under an Iwahori subgroup*


### Valuation Uniqueness of Extended Affine Weyl Representatives in Bruhat–Iwahori Double Cosets

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.CosetValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/CosetValuation.lean) · 24 public theorems · 1 definitions · 548 lines

This module establishes the entrywise algebraic and valuation-theoretic structure of the Iwahori subgroup $I_n(F) \le \mathrm{GL}_n(F)$, evaluates multiplication by extended affine Weyl monomial matrices $\dot{w}_\varpi$ in single-term matrix form, proves uniqueness of the Weyl representative $w \in \widetilde{W}_n = X_*(T_n) \rtimes S_n$ inside each Bruhat–Iwahori double coset $I_n(F) \dot{w}_\varpi I_n(F)$, and develops the core invariance API of the double-coset carrier `PadicGroups.iwahoriDoubleCosetSet` across all ranks $n \in \mathbb{N}$:

1. **Single-term monomial matrix entry formulas and Iwahori entrywise criteria**: exact single-term identities `PadicGroups.iwahoriDoubleCoset_mul_monomialGL_apply` and `PadicGroups.iwahoriDoubleCoset_monomialGL_mul_apply`, diagonal-unit and subdiagonal maximal-ideal properties of elements in `PadicGroups.iwahoriIntSubgroup`, and the converse integral matrix-lift criterion `PadicGroups.iwahoriDoubleCoset_mem_iwahoriSubgroup_of_matrix_lift`.
2. **Bruhat–Iwahori double-coset uniqueness**: discrete-valuation proof via `Ring.ordFrac 𝒪[F]` that $h_1 \dot{w}_{1,\varpi} h_2 = h_1' \dot{w}_{2,\varpi} h_2'$ with $h_1, h_2, h_1', h_2' \in I_n(F)$ forces $w_1 = w_2$, both over general discrete valuation rings (`PadicGroups.eq_of_iwahori_mul_monomialGL_mul_iwahori_eq_of_irreducible`) and specialized to non-archimedean local fields (`PadicGroups.eq_of_iwahori_mul_monomialGL_mul_iwahori_eq`).
3. **Bruhat–Iwahori double-coset carrier and invariance**: the double-coset set `PadicGroups.iwahoriDoubleCosetSet`, membership of monomial representatives `PadicGroups.monomialGL_mem_iwahoriDoubleCosetSet`, identity evaluation, left and right $I_n(F)$-invariance, inversion compatibility `PadicGroups.iwahoriDoubleCosetSet_inv`, and equality of overlapping double cosets.

**Main declarations**

- `PadicGroups.iwahoriDoubleCoset_mul_monomialGL_apply`, `PadicGroups.iwahoriDoubleCoset_monomialGL_mul_apply`, `PadicGroups.iwahoriDoubleCoset_isUnit_diag_of_mem_int`, `PadicGroups.iwahoriDoubleCoset_subdiag_mem_maximalIdeal_of_mem_int`, `PadicGroups.iwahoriDoubleCoset_mem_iwahoriSubgroup_of_matrix_lift`
- `PadicGroups.eq_of_iwahori_mul_monomialGL_eq_monomialGL_mul_iwahori_of_irreducible`, `PadicGroups.eq_of_iwahori_mul_monomialGL_mul_iwahori_eq_of_irreducible`, `PadicGroups.eq_of_iwahori_mul_monomialGL_injective_of_irreducible`, `PadicGroups.eq_of_iwahori_mul_monomialGL_eq_monomialGL_mul_iwahori`, `PadicGroups.eq_of_iwahori_mul_monomialGL_mul_iwahori_eq`, `PadicGroups.eq_of_iwahori_mul_monomialGL_injective`
- `PadicGroups.iwahoriDoubleCosetSet`, `PadicGroups.monomialGL_mem_iwahoriDoubleCosetSet`, `PadicGroups.iwahoriDoubleCosetSet_one`, `PadicGroups.iwahoriDoubleCosetSet_mul_left_iff`, `PadicGroups.iwahoriDoubleCosetSet_mul_right_iff`, `PadicGroups.iwahoriDoubleCosetSet_inv`, `PadicGroups.iwahoriDoubleCosetSet_eq_of_not_disjoint`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Weyl-Invariant Coweight Algebras, Lexicographic Torsion-Freeness, and Demazure Operators

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.CoweightInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/CoweightInvariants.lean) · 26 public theorems · 8 definitions · 682 lines

This module establishes the commutative-algebraic foundations on the coweight group algebra $R[X_*(T_n)] = \text{MonoidAlgebra } R\ (\text{Multiplicative } (\text{CoweightLattice } n))$ underlying the Bernstein–Lusztig presentation and Bernstein's center theorem for $\mathrm{GL}_n(F)$:

1. **Weyl action and invariant subalgebra**: the `R`-algebra automorphism action `PadicGroups.coweightGroupAlgAct` of `S_n` on `R[X_*(T_n)]`, the invariant subalgebra `PadicGroups.wInvariantCoweightSubalgebra R n`, the adjacent-transposition criterion `PadicGroups.mem_wInvariantCoweightSubalgebra_iff_adjacent`, and generation over arbitrary commutative rings by distinct-element orbit sums `PadicGroups.coweightOrbitSum`.
2. **Lexicographic non-zero-divisor lemma**: over any integral domain `R`, binomials `1 - c e^δ` (`δ ≠ 0`, `c ≠ 0`) and `e^μ - e^ν` (`μ ≠ ν`) are non-zero-divisors in `R[X_*(T_n)]` (`PadicGroups.one_sub_single_mul_eq_zero_iff`, `PadicGroups.single_sub_single_mul_eq_zero_iff`).
3. **Simple coroots and Demazure–Lusztig operators**: simple coroots `PadicGroups.simpleCoroot` and the explicit `R`-linear divided-difference operator `PadicGroups.coweightDemazureOp` satisfying `(1 - e^{-α_i^∨}) Δ_i(f) = f - s_i(f)` (`PadicGroups.coweightDemazureOp_spec`).

**Main declarations**

- `PadicGroups.coweightPermMulEquiv`, `PadicGroups.coweightGroupAlgAct`, `PadicGroups.wInvariantCoweightSubalgebra`, `PadicGroups.mem_wInvariantCoweightSubalgebra_iff_adjacent`
- `PadicGroups.coweightOrbit`, `PadicGroups.coweightOrbitSum`, `PadicGroups.wInvariantCoweightSubalgebra_toSubmodule_eq_span_orbitSum`, `PadicGroups.wInvariantCoweightSubalgebra_eq_adjoin_orbitSum`
- `PadicGroups.one_sub_single_mul_eq_zero_iff`, `PadicGroups.single_sub_single_mul_eq_zero_iff`
- `PadicGroups.simpleCoroot`, `PadicGroups.coweightDemazureOp`, `PadicGroups.coweightDemazureOp_spec`, `PadicGroups.coweightDemazureOp_eq_zero_iff`

**Sources**: [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*


### Foundational Carrier Definitions for Iwahori–Bruhat and Hecke Theory

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/Defs.lean) · 34 public theorems · 25 definitions · 603 lines

This module establishes the shared foundational structures and homomorphisms for the Bruhat–Iwahori double-coset decomposition and the Iwahori–Matsumoto Hecke algebra of $\mathrm{GL}_n(F)$ over discretely valued and non-archimedean local fields:

1. **Integral and Iwahori subgroups**: scalar-extension embedding `PadicGroups.integralGLHom : GL (Fin n) 𝒪[F] →* GL (Fin n) F`, its range `PadicGroups.integralGLSubgroup F n`, reduction modulo the maximal ideal `PadicGroups.residueGLHom : GL (Fin n) 𝒪[F] →* GL (Fin n) 𝓀[F]`, the integral Iwahori preimage `PadicGroups.iwahoriIntSubgroup F n`, and the embedded Iwahori subgroup `PadicGroups.iwahoriSubgroup F n ≤ GL (Fin n) F`.
2. **Coweights and extended affine Weyl group**: the diagonal cocharacter lattice `PadicGroups.CoweightLattice n`, dominant coweights `PadicGroups.IsDominantCoweight`, the `2ρ`-pairing `PadicGroups.twoRhoEval`, the semidirect extended affine Weyl group `PadicGroups.ExtendedAffineWeyl n = X_*(T_n) ⋊ S_n`, and its monomial matrix homomorphism `PadicGroups.monomialGL ϖ : ExtendedAffineWeyl n →* GL (Fin n) F`.
3. **Iwahori–Matsumoto length, reflections, and Hecke basis structure**: closed-form length `PadicGroups.iwahoriLength`, simple finite reflections `PadicGroups.simpleFiniteRefl`, the lowest-alcove affine reflection `PadicGroups.affineRefl`, the length-zero shift `PadicGroups.omegaShift`, and the axiomatic basis interface `PadicGroups.IwahoriMatsumotoBasis` with concrete group-algebra witnesses at `q = 1`.

**Main declarations**

- `PadicGroups.integralGLHom`, `PadicGroups.integralGLSubgroup`, `PadicGroups.residueGLHom`, `PadicGroups.iwahoriIntSubgroup`, `PadicGroups.iwahoriSubgroup`
- `PadicGroups.CoweightLattice`, `PadicGroups.IsDominantCoweight`, `PadicGroups.coweightPermAct`, `PadicGroups.twoRhoEval`
- `PadicGroups.ExtendedAffineWeyl`, `PadicGroups.monomialGL`, `PadicGroups.coweightElem`, `PadicGroups.finiteWeylElem`, `PadicGroups.simpleFiniteRefl`, `PadicGroups.affineRefl`, `PadicGroups.omegaShift`
- `PadicGroups.iwahoriPairLength`, `PadicGroups.iwahoriLength`, `PadicGroups.IwahoriMatsumotoBasis`, `PadicGroups.groupAlgebraIwahoriBasis`, `PadicGroups.intGroupAlgebraIwahoriBasis`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Dominant Coweights, Coxeter Descent, and Invertible Translation Basis Elements

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.DominantCoweight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/DominantCoweight.lean) · 26 public theorems · 3 definitions · 1,319 lines

This module establishes the Iwahori–Matsumoto length combinatorics, extended affine Coxeter descent, and invertibility of Hecke basis elements inside any `R`-algebra `A` equipped with an `IwahoriMatsumotoBasis R ((qHalf : R) ^ 2) n A` over an arbitrary commutative ring `R` and unit `qHalf : Rˣ`:

1. **Length additivity and Coxeter descent**: dominant translations satisfy `(iwahoriLength (coweightElem μ) : ℤ) = twoRhoEval μ` and `iwahoriLength ⟨μ, σ⟩ = iwahoriLength (coweightElem μ) + iwahoriLength (finiteWeylElem σ)`. Length-zero elements of `ExtendedAffineWeyl n` (`n ≥ 1`) are powers of `omegaShift n`, and every positive-length element admits a right simple-reflection descent before or after `(omegaShift n)⁻¹`.
2. **Invertible Hecke basis elements and dominant coweight units**: every basis element `T_w` is a unit in `A` (`PadicGroups.bernsteinIsUnitBasis`), yielding the multiplicative dominant coweight units `PadicGroups.dominantCoweightUnit` and length-additive multiplication on dominant translations.

**Main declarations**

- `PadicGroups.bernsteinIsDominant_add`, `PadicGroups.bernsteinIsDominant_of_adjacent`
- `PadicGroups.bernsteinIwahoriLength_coweight_of_isDominant`, `PadicGroups.bernsteinIwahoriLength_coweight_mul_finiteWeyl`
- `PadicGroups.bernsteinIwahoriLength_eq_zero_iff`, `PadicGroups.bernsteinRightCoxeterDescent`, `PadicGroups.bernsteinFiniteWeyl_right_descent`
- `PadicGroups.bernsteinIsUnitBasis`, `PadicGroups.dominantCoweightUnit`, `PadicGroups.bernsteinDominantBasis_mul_add`, `PadicGroups.bernsteinDominantBasis_comm`

**Sources**: [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*


### Semidirect Structure, Kottwitz Splitting, and Monomial Embedding of `ExtendedAffineWeyl`

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.ExtendedWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/ExtendedWeyl.lean) · 104 public theorems · 11 definitions · 1,372 lines

This module develops the algebraic, combinatorial, and matrix-theoretic structure of the extended affine Weyl group $\widetilde{W}_n = X_*(T_n) \rtimes S_n$ (`PadicGroups.ExtendedAffineWeyl n`) and its monomial embedding into $\mathrm{GL}_n(F)$ (`PadicGroups.monomialGL`):

1. **Semidirect product $\widetilde{W}_n \simeq X_*(T_n) \rtimes S_n$ and translation subgroup**: the permutation automorphism action `PadicGroups.coweightMulAut`, the group isomorphism `PadicGroups.extendedWeylSemidirectEquiv`, the normal translation embedding `PadicGroups.coweightNormalHom`, the finite Weyl section `PadicGroups.finiteWeylSectionHom`, the permutation projection `PadicGroups.extendedWeylPermHom`, exactness identifying the kernel of the projection with the normal abelian coweight subgroup `PadicGroups.coweightNormalSubgroup`, the semidirect conjugation law, and centrality of constant coweights `coweightElem (fun _ ↦ c)`.
2. **Kottwitz homomorphism, affine Weyl subgroup $W_{\mathrm{aff}}$, and $\Omega \cong \mathbb{Z}$ splitting**: the coordinate-sum invariant `PadicGroups.kottwitzSum`, its bundled homomorphism `PadicGroups.kottwitzHom`, the normal subgroup `PadicGroups.affineWeylSubgroup` containing all simple finite and affine reflections, the infinite-order splitting `PadicGroups.omegaZPowHom` generated by `PadicGroups.omegaShift`, unique factorization `PadicGroups.existsUnique_affineWeyl_mul_omegaShift_zpow`, the central uniformizer power identity `(omegaShift n) ^ n = coweightElem (fun _ ↦ 1)`, and the $n$-cycle conjugation of the simple affine Coxeter generators by `omegaShift n`.
3. **Monomial matrix embedding and Iwahori normalizer action**: explicit matrix entries and signed uniformizer-power determinant of `PadicGroups.monomialGL`, injectivity `monomialGL_injective` whenever $\varpi$ has trivial $\mathbb{Z}$-power kernel (instantiated unconditionally over discrete valuation rings and non-archimedean local fields), entrywise characterizations of `PadicGroups.integralGLSubgroup` and `PadicGroups.iwahoriSubgroup`, and normalization of `PadicGroups.iwahoriSubgroup F n` by `monomialGL ϖ (omegaShift n)`.

**Main declarations**

- `PadicGroups.coweightMulAut`, `PadicGroups.extendedWeylSemidirectEquiv`, `PadicGroups.coweightNormalHom`, `PadicGroups.finiteWeylSectionHom`, `PadicGroups.extendedWeylPermHom`, `PadicGroups.coweightNormalSubgroup`
- `PadicGroups.kottwitzSum`, `PadicGroups.kottwitzHom`, `PadicGroups.affineWeylSubgroup`, `PadicGroups.omegaZPowHom`, `PadicGroups.affineWeylPart`, `PadicGroups.existsUnique_affineWeyl_mul_omegaShift_zpow`, `PadicGroups.omegaShift_pow_self`
- `PadicGroups.monomialGL_coe_apply`, `PadicGroups.monomialGL_det`, `PadicGroups.monomialGL_injective`, `PadicGroups.monomialGL_injective_of_exists_irreducible`, `PadicGroups.monomialGL_injective_of_isUniformizer`, `PadicGroups.monomialGL_omegaShift_conj_mem_iwahoriSubgroup`, `PadicGroups.monomialGL_omegaShift_mem_normalizer_iwahoriSubgroup`

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Kottwitz 1997](https://doi.org/10.1023/a:1000102604688), *Isocrystals with additional structure. II*


### Matrix-Entry Characterizations, Pro-Unipotent Radical, and Iwahori Factorization

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.IwahoriFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/IwahoriFactorization.lean) · 42 public theorems · 15 definitions · 1,198 lines

This module establishes the matrix-entry and valuation characterizations of the integral general linear group and Iwahori subgroup, constructs the pro-unipotent radical and its reductive torus quotient, and proves existence and uniqueness of the Iwahori triangular factorization over any field `F` equipped with a `ValuativeRel`:

1. **Matrix-entry and valuation characterizations**: multiplicative equivalence `PadicGroups.integralGLSubgroupEquiv` with `GL_n(𝒪_F)`, explicit entrywise criteria `PadicGroups.mem_integralGLSubgroup_iff_entries`, `PadicGroups.mem_iwahoriIntSubgroup_iff_entries`, and `PadicGroups.mem_iwahoriSubgroup_iff_entries`, automatic unit diagonal `PadicGroups.iwahoriInt_isUnit_diag` and `PadicGroups.iwahoriSubgroup_valuation_diag_eq_one`, and valuation criteria `PadicGroups.mem_integralGLSubgroup_iff_valuation` and `PadicGroups.mem_iwahoriSubgroup_iff_valuation`.
2. **Pro-unipotent radical and residue-torus quotient**: the pro-unipotent radical `PadicGroups.proUnipotentIwahoriInt` and `PadicGroups.proUnipotentIwahori`, entrywise criteria `PadicGroups.mem_proUnipotentIwahoriInt_iff_entries` and `PadicGroups.mem_proUnipotentIwahori_iff_entries`, normality inside the Iwahori subgroup (`PadicGroups.proUnipotentIwahoriInt_normal`, `PadicGroups.proUnipotentIwahori_normal`), and the residue-torus isomorphism `PadicGroups.iwahoriIntQuotientProUnipotentEquiv`.
3. **Iwahori triangular factorization**: lower-unitriangular matrices `PadicGroups.IsLowerUnitriangular`, `PadicGroups.lowerUnitriangularSubgroup`, and the lower pro-unipotent subgroup `PadicGroups.iwahoriLowerIntSubgroup` and `PadicGroups.iwahoriLowerSubgroup`, together with Gaussian pivot-elimination existence and uniqueness `PadicGroups.iwahoriInt_factorization` and `PadicGroups.iwahoriInt_factorization_unique`.

**Main declarations**

- `PadicGroups.integralGLSubgroupEquiv`, `PadicGroups.mem_integralGLSubgroup_iff_entries`, `PadicGroups.mem_integralGLSubgroup_iff_valuation`, `PadicGroups.integralGLSubgroup_valuation_det_eq_one`, `PadicGroups.mem_iwahoriIntSubgroup_iff_entries`, `PadicGroups.iwahoriInt_isUnit_diag`, `PadicGroups.mem_iwahoriSubgroup_iff_entries`, `PadicGroups.mem_iwahoriSubgroup_iff_valuation`
- `PadicGroups.proUnipotentIwahoriInt`, `PadicGroups.proUnipotentIwahori`, `PadicGroups.mem_proUnipotentIwahoriInt_iff_entries`, `PadicGroups.mem_proUnipotentIwahori_iff_entries`, `PadicGroups.iwahoriIntDiagResidueHom`, `PadicGroups.proUnipotentIwahoriInt_normal`, `PadicGroups.proUnipotentIwahori_normal`, `PadicGroups.iwahoriIntQuotientProUnipotentEquiv`
- `PadicGroups.IsLowerUnitriangular`, `PadicGroups.lowerUnitriangularSubgroup`, `PadicGroups.iwahoriLowerIntSubgroup`, `PadicGroups.iwahoriLowerSubgroup`, `PadicGroups.iwahoriInt_factorization`, `PadicGroups.iwahoriInt_factorization_unique`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Renard 2010](https://openalex.org/W597199548), *Représentations des groupes réductifs p-adiques*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Root Subgroups, Integral Torus, and Hecke Commensurability of the Iwahori Subgroup

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.IwahoriSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/IwahoriSubgroup.lean) · 32 public theorems · 5 definitions · 652 lines

Building on `PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.IwahoriFactorization`, this module establishes the root-theoretic and topological Hecke-pair structure of `PadicGroups.iwahoriSubgroup F n` and `PadicGroups.integralGLSubgroup F n` inside `GL_n(F)`:

1. **Root transvections, integral diagonal torus, and Weyl permutations**: elementary transvections `PadicGroups.glTransvection`, their one-parameter group law `PadicGroups.glTransvection_mul`, the exact Iwahori root-subgroup criterion `PadicGroups.glTransvection_mem_iwahoriSubgroup_iff`, the integral diagonal torus `PadicGroups.integralTorusSubgroup` inside `iwahoriSubgroup`, embedded Iwahori triangular factorization `PadicGroups.iwahoriSubgroup_factorization` and `PadicGroups.iwahoriSubgroup_factorization_unique`, and the monomial Weyl-permutation criterion `PadicGroups.permutationGL_mem_iwahoriSubgroup_iff`.
2. **Compact-openness and Hecke commensurability over non-archimedean local fields**: openness and compactness of `𝒪[F]` and `𝓂[F]` (`PadicGroups.isOpen_integerSet`, `PadicGroups.isCompact_integerSet`, `PadicGroups.isOpen_maximalIdealSet`, `PadicGroups.isClosed_maximalIdealSet`), compact-openness of `integralGLSubgroup`, `iwahoriSubgroup`, and `proUnipotentIwahori` (`PadicGroups.isOpen_integralGLSubgroup`, `PadicGroups.isCompact_integralGLSubgroup`, `PadicGroups.isOpen_iwahoriSubgroup`, `PadicGroups.isCompact_iwahoriSubgroup`, `PadicGroups.isOpen_proUnipotentIwahori`, `PadicGroups.isCompact_proUnipotentIwahori`), bundled open subgroups `PadicGroups.integralGLOpenSubgroup` and `PadicGroups.iwahoriOpenSubgroup`, and Hecke commensurability (`PadicGroups.isHeckeTriple_integralGLSubgroup`, `PadicGroups.isHeckeTriple_iwahoriSubgroup`, `PadicGroups.isHeckeTriple_iwahori_integralGL`).

**Main declarations**

- `PadicGroups.glTransvection`, `PadicGroups.glTransvection_zero`, `PadicGroups.glTransvection_mul`, `PadicGroups.glTransvection_inv`, `PadicGroups.glTransvection_mem_integralGLSubgroup_iff`, `PadicGroups.glTransvection_mem_iwahoriIntSubgroup_iff`, `PadicGroups.glTransvection_mem_iwahoriSubgroup_iff`
- `PadicGroups.integralTorusSubgroup`, `PadicGroups.diagGL_mem_integralTorusSubgroup_iff`, `PadicGroups.mem_integralTorusSubgroup_iff`, `PadicGroups.integralTorusSubgroup_le_iwahoriSubgroup`, `PadicGroups.integralTorusSubgroup_eq_diagonalTorus_inf_iwahoriSubgroup`, `PadicGroups.iwahoriSubgroup_factorization`, `PadicGroups.iwahoriSubgroup_factorization_unique`, `PadicGroups.permutationGL_mem_integralGLSubgroup`, `PadicGroups.permutationGL_mem_iwahoriSubgroup_iff`
- `PadicGroups.isOpen_integerSet`, `PadicGroups.isCompact_integerSet`, `PadicGroups.isOpen_maximalIdealSet`, `PadicGroups.isClosed_maximalIdealSet`, `PadicGroups.isOpen_integralGLSubgroup`, `PadicGroups.isCompact_integralGLSubgroup`, `PadicGroups.isOpen_iwahoriSubgroup`, `PadicGroups.isCompact_iwahoriSubgroup`, `PadicGroups.isOpen_proUnipotentIwahori`, `PadicGroups.isCompact_proUnipotentIwahori`, `PadicGroups.integralGLOpenSubgroup`, `PadicGroups.iwahoriOpenSubgroup`, `PadicGroups.isHeckeTriple_integralGLSubgroup`, `PadicGroups.isHeckeTriple_iwahoriSubgroup`, `PadicGroups.isHeckeTriple_iwahori_integralGL`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Bernstein Coweight Elements, Demazure–Lusztig Operators, and Commutation Relations

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.LatticeTwists` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/LatticeTwists.lean) · 34 public theorems · 12 definitions · 1,439 lines

This module constructs Joseph Bernstein's commutative coweight subalgebra embedding and proves the polynomial Bernstein–Lusztig commutation relation over any commutative ring `R`, unit `qHalf : Rˣ` with `q = (qHalf : R) ^ 2`, and `H : IwahoriMatsumotoBasis R ((qHalf : R) ^ 2) n A`:

1. **Bernstein coweight elements and group-algebra homomorphism**: decomposing each coweight as `bernsteinDomPos lam - bernsteinDomNeg lam` defines `PadicGroups.bernsteinTheta`, independent of the dominant decomposition (`PadicGroups.bernsteinTheta_eq_of_isDominant_sub`), assembling into `PadicGroups.bernsteinThetaUnit` and `PadicGroups.bernsteinSubalgHom`.
2. **Simple coroots and fundamental coweights**: `PadicGroups.bernsteinCoroot i hi` satisfies `twoRhoEval (bernsteinCoroot i hi) = 2` and governs adjacent coordinate reflections. Fundamental coweights `PadicGroups.bernsteinFundamentalCoweight` satisfy the quadratic conjugation identity `T_{s_i} Θ_{s_i(ϖ_{i+1})} T_{s_i} = q Θ_{ϖ_{i+1}}`.
3. **Demazure–Lusztig divided-difference operators and Bernstein–Lusztig commutation**: `PadicGroups.bernsteinDemazure R i hi` satisfies the exact polynomial division identity against `1 - e^{-α_i^∨}`, the twisted Leibniz rule `PadicGroups.bernsteinDemazure_mul`, and the commutation relation `PadicGroups.bernsteinLusztig_commutation`.

**Main declarations**

- `PadicGroups.bernsteinDomNeg`, `PadicGroups.bernsteinDomPos`, `PadicGroups.bernsteinTheta`, `PadicGroups.bernsteinTheta_eq_of_isDominant_sub`, `PadicGroups.bernsteinThetaUnit`, `PadicGroups.bernsteinSubalgHom`
- `PadicGroups.bernsteinCoroot`, `PadicGroups.bernsteinFundamentalCoweight`, `PadicGroups.bernsteinPermAlgHom`
- `PadicGroups.demazureCoweight`, `PadicGroups.bernsteinDemazure`, `PadicGroups.bernsteinDemazure_mul_one_sub_coroot`, `PadicGroups.bernsteinDemazure_mul`, `PadicGroups.bernsteinLusztig_commutation`, `PadicGroups.bernsteinTheta_commutation_single`

**Sources**: [Chriss & Ginzburg 2009](https://doi.org/10.1007/978-0-8176-4938-8), *Representation Theory and Complex Geometry*; [Lusztig 1989](https://doi.org/10.1090/s0894-0347-1989-0991016-9), *Affine Hecke Algebras and Their Graded Version*


### Concrete $p$-Adic Witnesses and Hypothesis-Sharpness Counterexamples

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.PadicWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/PadicWitnesses.lean) · 76 public theorems · 12 definitions · 1,121 lines

This module instantiates the Iwahori–Bruhat subgroup hierarchy, extended affine Weyl group, Iwahori–Matsumoto length, and Hecke basis axioms concretely over the $p$-adic fields $\mathbb{Q}_p$ (`ℚ_[p]`) for $\mathrm{GL}_2(\mathbb{Q}_p)$ and $\mathrm{GL}_3(\mathbb{Q}_p)$, and establishes six compiled sharpness counterexamples demonstrating the necessity of the structural hypotheses in Iwahori–Bruhat and Iwahori–Matsumoto–Bernstein theory:

1. **Concrete $p$-adic local field instantiation (`padic*`)**: explicit uniformizer `PadicGroups.padicUniformizer`, uniformizer proof `PadicGroups.isUniformizer_padicUniformizer`, residue-field cardinality `PadicGroups.natCard_residueField_padic_eq`, lower bound `PadicGroups.padic_two_le_natCard_residueField`, and closed specializations at $p = 2, 3, 5$ with zero `Fact` binders.
2. **Explicit Iwahori matrix witnesses (`gl2Witness*`, `padicGL3*`)**: upper-unitriangular and subdiagonal-uniformizer unipotent matrices in `iwahoriSubgroup ℚ_[p] 2` and `iwahoriSubgroup ℚ_[p] 3`, proving non-commutativity of the Iwahori subgroups.
3. **Affine Weyl length and infinite-order calculations (`padicWeyl2*`, `padicWeyl3*`)**: explicit length evaluations on `simpleFiniteRefl`, `affineRefl`, `omegaShift`, `s₁ * s₀`, and dominant coweights in ranks $2$ and $3$, together with infinite order of `s₁ * s₀` and infinitude of `ExtendedAffineWeyl 2` and `ExtendedAffineWeyl 3`.
4. **Compiled hypothesis-sharpness counterexamples (`sharpness_*`, `zeroHecke*`)**:
- `PadicGroups.sharpness_swap_not_mem_iwahoriSubgroup_padic`: strictness of $I_2(\mathbb{Q}_p) < \mathrm{GL}_2(\mathbb{Z}_p)$.
- `PadicGroups.sharpness_diag_uniformizer_not_mem_integralGLSubgroup_padic`: strictness of $\mathrm{GL}_2(\mathbb{Z}_2) < \mathrm{GL}_2(\mathbb{Q}_2)$.
- `PadicGroups.sharpness_iwahoriLength_not_additive_opposite_coweights`: failure of coweight length additivity without joint dominance.
- `PadicGroups.sharpness_basis_mul_ne_of_length_drop`: failure of $T_{w_1} T_{w_2} = T_{w_1 w_2}$ when length drops and $q - 1 \ne 0$.
- `PadicGroups.sharpness_zeroHecke_not_isUnit`: failure of invertibility of $T_s$ at $q = 0$ on a concrete rank-$2$ $0$-Hecke algebra witness `PadicGroups.zeroHeckeGen`.
- `PadicGroups.sharpness_hecke_not_mul_comm_rank_two`: non-commutativity of any rank-$2$ Iwahori–Matsumoto Hecke algebra over $\mathbb{Z}$.

**Main declarations**

- `PadicGroups.padicUniformizer`, `PadicGroups.isUniformizer_padicUniformizer`, `PadicGroups.padic_residue_natCast_self`, `PadicGroups.natCard_residueField_padic_eq`, `PadicGroups.padic_two_le_natCard_residueField`
- `PadicGroups.gl2WitnessIntUpper`, `PadicGroups.gl2WitnessUpper`, `PadicGroups.gl2WitnessIntLowerUnif`, `PadicGroups.gl2WitnessLowerUnif`, `PadicGroups.gl2Witness_iwahoriSubgroup_noncomm`
- `PadicGroups.padicGL3IntUpper`, `PadicGroups.padicGL3Upper`, `PadicGroups.padicGL3IntLowerUnif`, `PadicGroups.padicGL3LowerUnif`, `PadicGroups.padicGL3_iwahoriSubgroup_noncomm`
- `PadicGroups.padicWeyl2_simple_mul_affine_pow`, `PadicGroups.padicWeyl2_infinite`, `PadicGroups.padicWeyl3_infinite`
- `PadicGroups.sharpness_swap_not_mem_iwahoriSubgroup_padic`, `PadicGroups.sharpness_diag_uniformizer_not_mem_integralGLSubgroup_padic`, `PadicGroups.sharpness_iwahoriLength_not_additive_opposite_coweights`, `PadicGroups.sharpness_basis_mul_ne_of_length_drop`, `PadicGroups.zeroHeckeGen`, `PadicGroups.zeroHeckeBasis`, `PadicGroups.sharpness_zeroHecke_not_isUnit`, `PadicGroups.sharpness_hecke_not_mul_comm_rank_two`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Constructive Iwahori Gauss–Bruhat Elimination and Double-Coset Surjectivity

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.PivotReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/PivotReduction.lean) · 43 public theorems · 8 definitions · 1,440 lines

This module develops constructive Gauss–Bruhat pivot elimination in `GL_n(F)` over any discretely valued field `F` with discrete valuation ring `𝒪[F]`, proving surjectivity of the Bruhat–Iwahori double-coset cover together with the integral Bruhat, Iwahori–Iwasawa, Iwasawa, and Cartan decompositions:

1. **Elementary Iwahori generators**: `PadicGroups.pivotTransvection`, `PadicGroups.pivotRowScale`, `PadicGroups.pivotDiagGL_mem_iwahoriSubgroup`, `PadicGroups.pivotPerm_mem_integralGLSubgroup`.
2. **Global-minimum-valuation pivot reduction**: fixed-size `Fin n × Fin n` constructive row and column elimination over `𝒪[F]` by shears in `PadicGroups.iwahoriSubgroup F n`.
3. **Bruhat–Iwahori, Iwasawa, and Cartan decompositions**: `PadicGroups.iwahoriGaussDoubleCoset`, `PadicGroups.exists_iwahori_bruhat_decomposition`, `PadicGroups.exists_iwahori_bruhat_integral`, `PadicGroups.iwahori_iwasawa_bruhat_decomposition`, `PadicGroups.iwahori_iwasawa_decomposition`, and `PadicGroups.iwahori_cartan_decomposition`.

**Public declarations** (extracted from source; the module docstring lists none)

`pivotTransvection`, `pivotTransvection_val`, `pivotTransvection_zero`, `pivotTransvection_mul_same`, `pivotTransvection_inv`, `pivotTransvection_mul_left_same`, `pivotTransvection_mul_left_of_ne`, `pivotTransvection_mul_right_same`, `pivotTransvection_mul_right_of_ne`, `pivotTransvection_mem_upperTriangularGroup`, `pivotRowScale`, `pivotRowScale_val`, `pivotRowScale_one`, `pivotRowScale_mul`, `pivotRowScale_inv`, `pivotRowScale_mul_left_same`, `pivotRowScale_mul_left_of_ne`, `pivotRowScale_mem_upperTriangularGroup`, `pivotTransvection_mem_integralGLSubgroup`, `pivotTransvection_mem_iwahoriSubgroup_of_lt`, `pivotTransvection_mem_iwahoriSubgroup_of_gt`, `pivotTransvection_mem_iwahoriSubgroup`, `pivotDiagGL_mem_iwahoriSubgroup`, `pivotRowScale_mem_iwahoriSubgroup`, `pivotPerm_mem_integralGLSubgroup`, `iwahoriGaussDoubleCoset`, `iwahoriGaussDoubleCoset_mem_iff`, `iwahoriGaussDoubleCoset_self_mem`, `iwahoriGaussDoubleCoset_one`, `exists_iwahori_bruhat_decomposition_of_irreducible`, `iwahoriGauss_iUnion_doubleCoset_of_irreducible`, `exists_iwahori_bruhat_integral_of_dvr`, `exists_iwahori_bruhat_decomposition`, `iwahoriGauss_iUnion_doubleCoset`, `exists_iwahori_bruhat_integral`, `iwahori_iwasawa_bruhat_decomposition_of_dvr`, `iwahori_iwasawa_bruhat_left_of_dvr`, `iwahori_iwasawa_decomposition_of_dvr`, `iwahori_iwasawa_borel_left_of_dvr`, `iwahori_iwasawa_bruhat_decomposition` …

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; Serre 1968, *Corps locaux*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### General Open-Subgroup Spherical Idempotents and the Hecke Corner Isomorphism

`PaperLib.RepresentationTheory.PadicGroups.IwahoriHecke.SphericalCorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwahoriHecke/SphericalCorner.lean) · 22 public theorems · 10 definitions · 1,121 lines

For any topological group `G` and nested open subgroups `I ≤ K` with `K` compact, the relative index `[K : I] = Subgroup.relIndex I.toSubgroup K.toSubgroup` is finite and nonzero (`openSubgroupCorner_one_le_relIndex`). Whenever a unit `u_KI : Rˣ` in a commutative ring `R` represents `[K : I]`, we construct the normalized indicator element `PadicGroups.openSubgroupSphericalIdem` in `𝕋 (⊤ : Submonoid G) I.toSubgroup R`, prove its idempotence `PadicGroups.isIdempotentElem_openSubgroupSphericalIdem` via the faithful right action on `LeftCosetModule`, and establish the canonical `R`-algebra isomorphism `PadicGroups.openSubgroupCornerAlgEquiv` identifying `e_K 𝕋 (⊤) I R e_K` with the `K`-spherical Hecke algebra `𝕋 (⊤ : Submonoid G) K.toSubgroup R`.

**Public declarations** (extracted from source; the module docstring lists none)

`openSubgroupCorner_finite_quotient`, `openSubgroupCorner_relIndex_ne_zero`, `openSubgroupCorner_one_le_relIndex`, `openSubgroupCornerCosetFiber`, `mem_openSubgroupCornerCosetFiber_iff`, `card_openSubgroupCornerCosetFiber`, `openSubgroupCornerDoubleCosetsInSubgroup`, `mem_openSubgroupCornerDoubleCosetsInSubgroup_iff`, `openSubgroupCornerDoubleCosetsInSubgroup_self`, `openSubgroupCornerDoubleCosetsOver`, `mem_openSubgroupCornerDoubleCosetsOver_iff`, `openSubgroupCornerDoubleCosetsOver_one`, `openSubgroupSphericalIdem`, `openSubgroupSphericalIdem_apply_of_mem`, `openSubgroupSphericalIdem_apply_of_notMem`, `openSubgroupSphericalIdem_self`, `openSubgroupCornerInflateLinear`, `openSubgroupCornerInflateLinear_one`, `openSubgroupSphericalIdem_smul_single`, `isIdempotentElem_openSubgroupSphericalIdem`, `openSubgroupCornerInflateLinear_mul`, `openSubgroupCornerInflateLinear_mem_corner`, `openSubgroupCornerEmbed`, `openSubgroupCornerEmbed_bijective`, `openSubgroupCornerAlgEquiv`, `openSubgroupCornerAlgEquiv_symm_apply`, `openSubgroupCornerAlgEquiv_apply`, `sphericalCornerSubmoduleCongr`, `sphericalCornerSubmoduleCongr_symm`, `sphericalCornerSubmoduleCongr_coe_apply`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Renard 2010](https://openalex.org/W597199548), *Représentations des groupes réductifs p-adiques*; [Borel 1976](https://doi.org/10.1007/bf01390139), *Admissible representations of a semi-simple group over a local field with vectors fixed under an Iwahori subgroup*


### The Normalized Harish-Chandra–Satake Constant-Term Transform

`PaperLib.RepresentationTheory.PadicGroups.IwasawaConstantTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/IwasawaConstantTransform.lean) · 23 public theorems · 12 definitions · 1,434 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module defines the normalized Harish-Chandra–Satake constant-term transform `satakeConstantTransform` from `SphericalHeckeAlgebra 𝒪 F n` into the `n`-variable Laurent polynomial algebra `AddMonoidAlgebra ℂ (Fin n → ℤ)`, establishes its unipotent orbital coefficient formula, `ℂ`-algebra homomorphism property, dominance upper-triangularity, nonvanishing diagonal leading coefficient `(q^(1/2)) ^ τ(λ)`, injectivity, commutativity of the spherical Hecke algebra, explicit miniscule evaluations `𝒮(T_k) = (q^(1/2))^(k(n - k)) e_k(X)` and `𝒮(T_n⁻¹) = (X_0 ⋯ X_{n-1})⁻¹`, generation by `{T_1, ..., T_n, T_n⁻¹}`, `S_n`-symmetry of the image (`satakeSymmetricTransform`), concrete rank-`2` `2`-adic and `3`-adic evaluations, and unnormalized asymmetry sharpness for `n ≥ 2` under standard Lean axioms.

**Main declarations**

- `SphericalHecke.coweightPermAddEquiv`, `SphericalHecke.laurentPermEquiv`, `SphericalHecke.symmetricLaurentSubalgebra`: `S_n`-symmetric Laurent polynomial subalgebra.
- `SphericalHecke.sqrtResidueCard`, `SphericalHecke.modularHalfWeight`, `SphericalHecke.weightedConstantTransform`, `SphericalHecke.satakeConstantTransform`, `SphericalHecke.unnormalizedConstantTransform`.
- `SphericalHecke.coeff_satakeConstantTransform_doubleCosetIndicator`, `SphericalHecke.coweightDominates_of_coeff_satake_cartanHecke_ne_zero`, `SphericalHecke.coeff_self_satake_cartanHecke`, `SphericalHecke.satakeConstantTransform_injective`, `SphericalHecke.SphericalHeckeAlgebra.mul_comm`, `SphericalHecke.instCommRingSphericalHeckeAlgebra`.
- `SphericalHecke.esymmLaurent`, `SphericalHecke.satakeConstantTransform_minisculeHecke`, `SphericalHecke.satakeConstantTransform_centralInvHecke`, `SphericalHecke.adjoin_miniscule_and_centralInv_eq_top`, `SphericalHecke.satakeConstantTransform_mem_symmetric`, `SphericalHecke.satakeSymmetricTransform`, `SphericalHecke.satakeSymmetricTransform_injective`.
- `SphericalHecke.padicTwoSatakePolynomial`, `SphericalHecke.padicThreeSatakePolynomial`, `SphericalHecke.unnormalizedConstantTransform_minisculeOne_not_symmetric`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Normalized Harish-Chandra–Satake Constant-Term Transform. (23 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Local Whittaker Multiplicity One for General Linear Groups

`PaperLib.RepresentationTheory.PadicGroups.LocalWhittakerUnique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/LocalWhittakerUnique.lean) · 78 public theorems · 44 definitions · 1,412 lines

Develops the Gelfand–Kazhdan anti-involution, superdiagonal generic characters, Shalika–Bruhat Bessel invariance, and local Whittaker multiplicity one for general linear groups:

- J. A. Shalika, *The multiplicity one theorem for $\mathrm{GL}_n$*, Ann. of Math. (2) 100 (1974), 171–193, Theorems 1.1 and 3.1.
- I. M. Gelfand and D. A. Kazhdan, *Representations of the group $\mathrm{GL}(n, K)$ where $K$ is a local field*, Halsted Press, New York, 1975, pp. 95–118, Theorem 2.

**Public declarations** (extracted from source; the module docstring lists none)

`revFin`, `revFin_apply`, `revFin_symm`, `revFin_invol`, `longWeylMat`, `longWeylMat_mul_apply`, `mul_longWeylMat_apply`, `longWeylMat_mul_self`, `transpose_longWeylMat`, `isUnit_det_longWeylMat`, `longWeylGL`, `longWeylGL_mul_self`, `gkTranspose`, `gkTranspose_apply`, `gkTranspose_invol`, `gkTranspose_mul`, `gkTranspose_one`, `gkTranspose_add`, `gkTranspose_smul`, `det_gkTranspose`, `trace_gkTranspose`, `gkInvolutionGL`, `gkInvolutionGL_mul`, `gkInvolutionGL_invol`, `gkInvolutionGL_one`, `det_gkInvolutionGL`, `IsUpperUnip`, `isUpperUnip_mul`, `det_eq_one_of_isUpperUnip`, `isUpperUnip_gkTranspose`, `isUpperUnip_inv_val`, `isUpperUnip_one`, `upperUnipSubgroup`, `superdiagSum`, `superdiagSum_one`, `superdiagSum_mul`, `superdiagSum_gkTranspose`, `genericUnipChar`, `genericUnipChar_mul`, `genericUnipChar_gkTranspose` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Local Whittaker Multiplicity One for General Linear Groups. (78 declarations; Jacquet, Piatetski-Shapiro & Shalika 1981; Matringe 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.1007/bf01450798), *Conducteur des représentations du groupe linéaire*; [Matringe 2013](https://doi.org/10.4171/dm/425), *Essential Whittaker functions for GL(n)*


### Smooth Unramified Representations, Spherical Hecke Action, and Congruence Averaging

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.CongruenceAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/CongruenceAveraging.lean) · 29 public theorems · 12 definitions · 845 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2` and fraction field `F`, this module defines Laurent monomials and evaluation `laurentEval` at nonzero complex parameters `z : Fin n → ℂˣ`, smooth, unramified, and irreducible `GL_n(F)`-representations over `ℂ`, the `ℂ`-algebra representation `sphericalHeckeAction` of `SphericalHeckeAlgebra 𝒪 F n` on the `GL_n(𝒪)`-fixed subspace `sphericalSubspace 𝒪 F n V`, and the canonical congruence `GL_n(𝒪)`-averaging projection `sphericalProjection`, proving the double-coset averaging formula `sphericalHeckeAction_doubleCosetIndicator` under standard Lean axioms.

**Main declarations**

- `SphericalHecke.laurentMonomial`, `SphericalHecke.laurentEval`, `SphericalHecke.laurentEval_esymmLaurent`: Laurent evaluation at Satake parameters.
- `SphericalHecke.IsSmoothRep`, `SphericalHecke.sphericalSubspace`, `SphericalHecke.IsUnramifiedRep`, `SphericalHecke.IsGLInvariantSubmodule`, `SphericalHecke.IsIrreducibleRep`: smooth, unramified, and irreducible representation predicates.
- `SphericalHecke.sphericalHeckeAction`: `ℂ`-algebra action of `SphericalHeckeAlgebra` on `V^{K_n}`.
- `SphericalHecke.levelSphericalAverage`, `SphericalHecke.sphericalProjection`, `SphericalHecke.sphericalHeckeAction_doubleCosetIndicator`: congruence `GL_n(𝒪)`-averaging projection and double-coset averaging identity.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Smooth Unramified Representations, Spherical Hecke Action, and Congruence Averaging. (29 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### The Spherical Hecke Convolution Algebra and Cartan Basis

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.ConvolutionAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/ConvolutionAlgebra.lean) · 27 public theorems · 10 definitions · 957 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module constructs the spherical Hecke convolution algebra `SphericalHeckeAlgebra 𝒪 F n` of bi-`GL_n(𝒪)`-invariant complex-valued functions on `GL_n(F)` supported on finitely many left `GL_n(𝒪)`-cosets, defines double-coset indicator operators, the Cartan basis `cartanHecke`, miniscule operators `minisculeHecke`, and central shifts `centralHecke` / `centralInvHecke`, proves the finite Cartan basis expansion `eq_sum_cartanHecke` and central invertibility `T_n * T_n⁻¹ = 1`, and exhibits concrete rank-`2` `2`-adic and `3`-adic miniscule operators under standard Lean axioms.

**Main declarations**

- `SphericalHecke.SphericalHeckeAlgebra`: bi-`GL_n(𝒪)`-invariant finitely supported functions.
- `SphericalHecke.doubleCosetIndicator`, `SphericalHecke.cartanHecke`, `SphericalHecke.minisculeHecke`, `SphericalHecke.centralHecke`, `SphericalHecke.centralInvHecke`: indicator and standard Hecke operators.
- `SphericalHecke.minisculeHecke_self_mul_centralInvHecke`, `SphericalHecke.centralInvHecke_mul_minisculeHecke_self`: invertibility of `T_n`.
- `SphericalHecke.eq_sum_cartanHecke`: finite Cartan basis decomposition.
- `SphericalHecke.padicTwoMinisculeHecke`, `SphericalHecke.padicThreeMinisculeHecke`: closed concrete rank-`2` `2`-adic and `3`-adic miniscule Hecke operators.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Spherical Hecke Convolution Algebra and Cartan Basis. (27 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Cartan Double-Coset Decomposition and Coweight Dominance

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.DoubleCosetDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/DoubleCosetDecomposition.lean) · 16 public theorems · 3 definitions · 1,048 lines

For a discrete valuation ring `𝒪` with fraction field `F` and uniformizer `ϖ`, this module establishes the coweight dominance partial order on `Fin n → ℤ`, the all-rank Cartan decomposition `GL_n(F) = ⨆_{λ antitone} K_n ϖ^λ K_n`, and the Cauchy–Binet dominance bound on double-coset products under standard Lean axioms.

**Main declarations**

- `SphericalHecke.gl_isUnit_det`
- `SphericalHecke.CoweightDominates`, `SphericalHecke.coweightDominates_iff_dominates_rev`
- `SphericalHecke.existsUnique_antitone_mem_doubleCoset`, `SphericalHecke.cartanWeight`, `SphericalHecke.cartanWeight_spec`, `SphericalHecke.cartanWeight_eq_iff`
- `SphericalHecke.coweightDominates_of_mem_mul_doubleCoset`, `SphericalHecke.nonneg_of_mem_mul_doubleCoset`
- `SphericalHecke.padicTwo_cartan_doubleCoset_ne`, `SphericalHecke.padicThree_cartan_doubleCoset_ne`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Cartan Double-Coset Decomposition and Coweight Dominance. (16 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Discrete Valuation Subgroups, Congruence Stabilization, and Iwasawa Decomposition

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.IwasawaSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/IwasawaSubgroups.lean) · 49 public theorems · 15 definitions · 1,433 lines

For a discrete valuation ring `𝒪` with finite residue field `𝒪 ⧸ IsLocalRing.maximalIdeal 𝒪` of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module establishes the discrete valuation invariants, congruence subgroup finiteness, double-coset left-coset finiteness, and all-rank Iwasawa decomposition of `GL (Fin n) F` relative to `K_n = GL_n(𝒪)` and `B_n(F)` under standard Lean axioms.

**Main declarations**

- `SphericalHecke.residueCard`, `SphericalHecke.two_le_residueCard`, `SphericalHecke.natCard_quotient_span_pow`
- `SphericalHecke.uniformizerUnit`, `SphericalHecke.dvrValuation`, `SphericalHecke.dvrValuation_mul`, `SphericalHecke.dvrValuation_eq_zero_iff`
- `SphericalHecke.integralGL`, `SphericalHecke.borelGL`, `SphericalHecke.unipotentGL`, `SphericalHecke.integralUnipotentGL`, `SphericalHecke.uniformizerDiag`, `SphericalHecke.borelWeight`, `SphericalHecke.congruenceGL`, `SphericalHecke.glDoubleCoset`
- `SphericalHecke.finite_quotient_congruenceGL`, `SphericalHecke.exists_conj_congruenceGL_le`, `SphericalHecke.finite_leftCosets_of_doubleCoset`
- `SphericalHecke.exists_borel_mul_integralGL`, `SphericalHecke.iwasawaWeight`, `SphericalHecke.iwasawaWeight_smul_of_mem_borel`, `SphericalHecke.unipotentFiberEquiv`
- `SphericalHecke.padicTwo_iwasawaWeight_ne_zero`, `SphericalHecke.padicThree_iwasawaWeight_ne_zero`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Discrete Valuation Subgroups, Congruence Stabilization, and Iwasawa Decomposition. (49 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Miniscule Double-Coset Criterion and Exact Miniscule Orbital Counts

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.MinisculeCosetCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/MinisculeCosetCount.lean) · 7 public theorems · 1 definitions · 853 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module establishes the elementary matrix characterization of the `k`-th miniscule double coset `K_n ϖ^(ω_k) K_n` (`0 ≤ k ≤ n`), proves that its nonvanishing unipotent orbital fibers occur precisely at subset-indicator coweights `1_S` with `|S| = k`, and proves the exact orbital coset count `|𝒪_{1_S}(ϖ^(ω_{|S|}))| = q ^ A(S)` under standard Lean axioms.

**Main declarations**

- `SphericalHecke.mem_miniscule_doubleCoset_iff`
- `SphericalHecke.exists_finset_of_mem_miniscule_doubleCoset`
- `SphericalHecke.natCard_unipotentOrbitalSet_miniscule`
- `SphericalHecke.minisculeOrbitalSet`, `SphericalHecke.minisculeOrbitalSet_eq`
- `SphericalHecke.padicPrime_miniscule_orbital_card`, `SphericalHecke.padicTwo_miniscule_orbital_card`, `SphericalHecke.padicThree_miniscule_orbital_card`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Miniscule Double-Coset Criterion and Exact Miniscule Orbital Counts. (7 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Unipotent Semidirect Decomposition and Cartan Orbital Coset Counts

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.OrbitalCosetCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/OrbitalCosetCount.lean) · 8 public theorems · 6 definitions · 990 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module constructs the block-unipotent semidirect coset equivalence `(N_m(F) ⧸ N_m(𝒪)) × (F ⧸ 𝒪)^m ≃ N_{m+1}(F) ⧸ N_{m+1}(𝒪)`, computes the lattice coset index `|{r ∈ (F ⧸ 𝒪)^m | A r ∈ 𝒪^m}| = q ^ (∑ i, ν_i)` for `A ∈ K_m ϖ^ν K_m` (`ν ≥ 0`), and proves that the diagonal Cartan orbital fiber `𝒪_λ(ϖ^λ)` has exact cardinality `q ^ τ(λ)` for every antitone coweight `λ : Fin n → ℤ` under standard Lean axioms.

**Main declarations**

- `SphericalHecke.intAddSubgroup`, `SphericalHecke.integralCosetVecSet`, `SphericalHecke.natCard_integralCosetVecSet_of_mem_doubleCoset`
- `SphericalHecke.blockUnipMat`, `SphericalHecke.blockUnipElem`, `SphericalHecke.coe_blockUnipElem`, `SphericalHecke.unipStepEquiv`
- `SphericalHecke.natCard_unipotentOrbitalSet_cartan`
- `SphericalHecke.padicTwo_cartan_orbital_card`, `SphericalHecke.padicThree_cartan_orbital_card`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Unipotent Semidirect Decomposition and Cartan Orbital Coset Counts. (8 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Weyl Coweight Pairings and Unipotent Orbital Minor Bounds

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.OrbitalMinorBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/OrbitalMinorBounds.lean) · 26 public theorems · 6 definitions · 989 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2`, fraction field `F`, and uniformizer `ϖ`, this module defines the half-sum Weyl pairing `weylDoubleSum`, miniscule and subset-indicator coweights, and unipotent orbital fibers `unipotentOrbitalSet`, and proves the Cauchy–Binet dominance upper-triangularity bound on Cartan orbital fibers together with the exact conjugation characterization of the diagonal Cartan orbital fiber under standard Lean axioms.

**Main declarations**

- `SphericalHecke.weylDoubleSum`, `SphericalHecke.weylDoubleSum_eq_linear`, `SphericalHecke.weylDoubleSum_succ`
- `SphericalHecke.minisculeCoweight`, `SphericalHecke.indicatorCoweight`, `SphericalHecke.subsetInversionCount`, `SphericalHecke.subsetCoinversionCount`, `SphericalHecke.subsetInversion_add_coinversion`, `SphericalHecke.weylDoubleSum_indicatorCoweight`
- `SphericalHecke.unipotentOrbitalSet`, `SphericalHecke.mem_unipotentOrbitalSet_mk`, `SphericalHecke.finite_unipotentOrbitalSet`
- `SphericalHecke.coweightDominates_of_uniformizerDiag_mul_unipotent_mem`, `SphericalHecke.uniformizerDiag_mul_unipotent_mem_cartan_iff`
- `SphericalHecke.padicTwo_one_mem_unipotentOrbitalSet`, `SphericalHecke.padicThree_one_mem_unipotentOrbitalSet`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Weyl Coweight Pairings and Unipotent Orbital Minor Bounds. (26 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Normalized Unramified Principal Series and Canonical Irreducible Subquotients

`PaperLib.RepresentationTheory.PadicGroups.SatakeHecke.UnramifiedPrincipalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SatakeHecke/UnramifiedPrincipalSeries.lean) · 27 public theorems · 16 definitions · 809 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2` and fraction field `F`, this module constructs the normalized unramified principal series representation `UnramifiedPrincipalSeries 𝒪 F n z` attached to any tuple of nonzero Satake parameters `z : Fin n → ℂˣ`, proves that its `GL_n(𝒪)`-fixed subspace is `1`-dimensional (`sphericalLineEquiv`) spanned by `canonicalSphericalVec 𝒪 F n z` with joint spherical Hecke eigenvalue `laurentEval z (satakeConstantTransform 𝒪 F n h)`, constructs its canonical unramified irreducible smooth subquotient `CanonicalUnramifiedQuotient 𝒪 F n z` via Zorn's lemma, proves `1`-dimensionality and the joint Hecke eigenvalue formula on `J(z)^{GL_n(𝒪)}`, and exhibits closed rank-`2` `2`-adic and `3`-adic ground producers under standard Lean axioms.

**Main declarations**

- `SphericalHecke.unramifiedPrincipalSeriesSubmodule`, `SphericalHecke.UnramifiedPrincipalSeries`, `SphericalHecke.canonicalSphericalVec`, `SphericalHecke.sphericalLineEquiv`, `SphericalHecke.sphericalHeckeAction_canonicalSphericalVec`: normalized unramified principal series, `1`-dimensional spherical line, and Hecke eigenvalues.
- `SphericalHecke.sphericalGeneratedSubmodule`, `SphericalHecke.maxProperInvariantSubmodule`, `SphericalHecke.CanonicalUnramifiedQuotient`, `SphericalHecke.quotientSphericalVec`, `SphericalHecke.isIrreducibleRep_canonicalUnramifiedQuotient`, `SphericalHecke.quotientSphericalLineEquiv`, `SphericalHecke.sphericalHeckeAction_quotientSphericalVec`: canonical unramified irreducible smooth subquotient and joint Hecke eigenvalue theorem.
- `SphericalHecke.padicPrimeResidueFinite`, `SphericalHecke.padicTwoPrincipalSphericalVec`, `SphericalHecke.padicThreePrincipalSphericalVec`, `SphericalHecke.padicTwoQuotientSphericalVec`, `SphericalHecke.padicThreeQuotientSphericalVec`: closed concrete rank-`2` `2`-adic and `3`-adic ground producers.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Normalized Unramified Principal Series and Canonical Irreducible Subquotients. (27 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### The Satake Algebra Isomorphism, Spherical Characters, and Unramified Classification

`PaperLib.RepresentationTheory.PadicGroups.SphericalCharacterBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGroups/SphericalCharacterBijection.lean) · 26 public theorems · 19 definitions · 1,437 lines

For a discrete valuation ring `𝒪` with finite residue field of cardinality `q ≥ 2` and fraction field `F`, this module establishes the full all-rank Satake `ℂ`-algebra isomorphism `satakeAlgEquiv : SphericalHeckeAlgebra 𝒪 F n ≃ₐ[ℂ] symmetricLaurentSubalgebra n`, constructs the canonical equivalence `satakeOrbitEquivSym : SatakeParameterOrbit n ≃ Sym ℂˣ n` and Vieta's bijection `sphericalCharacterEquivSym : Sym ℂˣ n ≃ (SphericalHeckeAlgebra 𝒪 F n →ₐ[ℂ] ℂ)` onto all `ℂ`-algebra homomorphisms of the spherical Hecke algebra, proves via Zariski's lemma (`MvPolynomial.eq_vanishingIdeal_singleton_of_isMaximal ℂ`) and congruence `GL_n(𝒪)`-averaging that the `GL_n(𝒪)`-fixed subspace `V^{GL_n(𝒪)}` of any smooth unramified irreducible `GL_n(F)`-representation `V` is automatically `1`-dimensional (`finrank_sphericalSubspace_eq_one`), and establishes the complete equivariant isomorphism classification of smooth unramified irreducible `GL_n(F)`-representations (`nonempty_equivariantLinearEquiv_iff_satakeParameters_eq` and `unramifiedIrreducibleClassEquivSym`) together with concrete rank-`2` `2`-adic and `3`-adic evaluations and zero-parameter sharpness under standard Lean axioms.

**Main declarations**

- `SphericalHecke.satakeSymmetricTransform_surjective`, `SphericalHecke.satakeAlgEquiv`: full all-rank Satake `ℂ`-algebra isomorphism onto `ℂ[X_0^{±1}, ..., X_{n-1}^{±1}]^{S_n}`.
- `SphericalHecke.SatakeParameterOrbit`, `SphericalHecke.satakeOrbitEquivSym`: `S_n`-orbits of Satake `n`-tuples in `(ℂˣ)^n` and `Sym ℂˣ n`.
- `SphericalHecke.sphericalHeckeCharacter`, `SphericalHecke.sphericalCharacterEquivSym`, `SphericalHecke.sphericalCharacterEquivOrbit`: Vieta's bijection for spherical Hecke characters.
- `SphericalHecke.finrank_sphericalSubspace_eq_one`, `SphericalHecke.repSphericalCharacter`, `SphericalHecke.repSatakeParameters`: automatic `1`-dimensionality of `V^{GL_n(𝒪)}` and canonical Satake parameters of any smooth unramified irreducible representation.
- `SphericalHecke.EquivariantLinearEquiv`, `SphericalHecke.nonempty_equivariantLinearEquiv_iff_satakeParameters_eq`, `SphericalHecke.UnramifiedIrreducibleRepClass`, `SphericalHecke.unramifiedIrreducibleClassEquivSym`: complete Satake classification of smooth unramified irreducible `GL_n(F)`-representations.
- `SphericalHecke.padicTwoSampleCharacter`, `SphericalHecke.padicThreeSampleCharacter`, `SphericalHecke.not_exists_algHom_esymmLaurent_zero_at_top`: concrete rank-`2` `2`-adic/`3`-adic producers and zero-parameter sharpness.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Satake Algebra Isomorphism, Spherical Characters, and Unramified Classification. (26 declarations; Beuzart-Plessis 2016; Yamana 2013)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Beuzart-Plessis 2016](https://doi.org/10.24033/msmf.457), *La conjecture locale de Gross-Prasad pour les représentations tempérées des groupes unitaires*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


