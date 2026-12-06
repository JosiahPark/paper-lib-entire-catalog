# Laurent Series

Area `PaperLib.RingTheory.LaurentSeries` of DeepMind's PaperLib: 44 modules, 2,238 public theorems, 444 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmiceRing` | 89 | The Amice Ring of Bounded-Positive, Negatively Null Ultrametric Laurent Series |
| `AnalyticElement` | 59 | Krasner Analytic Elements and Open-Disc Analytic Elements |
| `Automorphism` | 13 | Classification and Rigidity of Continuous Endomorphisms and Automorphisms of `K⸨X⸩` |
| `ChristolTransfer` | 21 | Christol's Regular-Singular Disc Transfer Theorem for Analytic Elements |
| `ChristolUniformPart` | 5 | Christol Regular-Singular Uniform Part and Generic-Disc Transfer |
| `CoeffDerivation` | 47 | Coefficientwise Derivations on Hahn Series, Formal Power Series, and Formal Laurent Series |
| `ContinuedFraction` | 124 | Continued Fractions, Non-Archimedean Valuation, and Lagrange Constants in $K((z^{-1}))$ |
| `ContinuedFractionAlg` | 24 | Continued Fraction Expansion Algorithm in $K((z^{-1}))$ |
| `ContinuedFractionMetric` | 71 | Metric Theory of Continued Fractions on $z^{-1} K[\![z^{-1}]\!]$ |
| `ContouCarrere` | 26 | Rational Nilpotent Exponentials, Polar Logarithms, and the Full Contou-Carrère Symbol |
| `DifferentialCartier` | 55 | Positive-Characteristic Differential Calculus and Cartier's Logarithmic Derivative Theorem |
| `DiophantineExponent` | 65 | Diophantine Approximation Exponents in Formal Laurent Series $K((z^{-1}))$ |
| `DworkRobbaBound` | 4 | Dwork–Robba Effective Coefficient Bounds |
| `ExponentialShift` | 36 | Coefficient Transposition and Exponential Euler Shifts on Formal Laurent-Power Series |
| `FormalDiffOp` | 82 | Formal Differential Operators on Formal Laurent Series |
| `FuchsCriterion` | 11 | Fuchs' Valuation Criterion and Rank-2 Nilpotent Residue Obstructions |
| `FuchsianSystem` | 21 | Formal Fuchsian Differential Systems and Sibuya Splitting |
| `Hankel` | 15 | Hankel Determinants and Convergent Degrees in $K((z^{-1}))$ |
| `JacobiContinuedFraction` | 75 | Jacobi Continued Fractions, Bordered Hankel Determinants, and Discrete Toda Systems |
| `LagrangeInversion` | 26 | Formal Lagrange Inversion for Laurent and Power Series |
| `Legendre` | 18 | Finite Continued Fractions and Legendre's Theorem in $K((z^{-1}))$ |
| `MeromorphicConnection` | 95 | Formal Meromorphic Connections, Iwasawa Factorization, and Diagonal Shearing |
| `NilssonExponential` | 49 | Nilsson-Class Formal Exponential Differential Ring |
| `NilssonRing` | 68 | Nilsson-Class Formal Differential Ring |
| `OpenDiscWeierstrass` | 6 | Weierstrass Division, Multiplicative Shifts, and Maximum Modulus on the Open Unit Disc |
| `ParshinResidue` | 97 | Univariate Residues, Iterated Laurent Series, and Parshin Constant-Term Theory |
| `PeriodicContinuedFraction` | 22 | Periodic Continued Fractions, Infinite Series, and Frobenius Linearity in $K((z^{-1}))$ |
| `PolarDecomposition` | 147 | Polar–Holomorphic Decomposition, Weight $-1$ Rota–Baxter Operators, and Residue Duality |
| `QAdicNorm` | 99 | $q$-Adic Norm on Formal Laurent Series and Finite-Rank Free Modules |
| `RingSubstitution` | 58 | Ring-Level Coordinate Substitutions and Nilpotent Taylor Shifts on Formal Laurent Series |
| `RobbaRing/AnalyticDuality` | 20 | Topological and Analytic Residue Duality on the Robba Ring |
| `RobbaRing/Annulus` | 85 | Analytic Annulus Rings and the Robba Ring |
| `RobbaRing/Residue` | 78 | Derivations, Frobenius, Left Inverse `ψ`, and Analytic Residue Pairings on the Robba Ring |
| `RobbaRing/Topology` | 50 | Locally Convex Topologies on the Robba Ring |
| `SatoGrassmannian/Basic` | 33 | Commensurable Subspaces, Tate Lattices, and the Algebraic Sato Grassmannian |
| `SatoGrassmannian/FermionFock` | 96 | Fermionic Fock Space, Maya States, and Boson–Fermion Rim-Hook Action |
| `SatoGrassmannian/Index` | 24 | Virtual-Dimension Formulas, Multiplication Shifts, and Residue Orthogonality on `Gr(K)` |
| `SatoGrassmannian/Maya` | 13 | Maya Combinatorics and Rational Witnesses on the Sato Grassmannian |
| `SquareRoot` | 29 | Square Roots in Formal Laurent Series |
| `TameSymbol` | 54 | Explicit Laurent Tame Symbols and Characteristic-Free Dual-Number Pairings |
| `TurrittinLevelt` | 11 | Formal Hukuhara–Turrittin–Levelt Theorem |
| `Units` | 106 | Units of Formal Laurent Series, Birkhoff Factorization, and Logarithmic Derivatives |
| `Virasoro` | 80 | Witt Mode Derivations and the Division-Free Gelfand–Fuks Virasoro Cocycle |
| `W3Boson` | 31 | Bosonic $W^{(3)}$-Algebra Operators on Formal KP Tau-Functions |

### The Amice Ring of Bounded-Positive, Negatively Null Ultrametric Laurent Series

`PaperLib.RingTheory.LaurentSeries.AmiceRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/AmiceRing.lean) · 89 public theorems · 12 definitions · 1,314 lines

Over an ultrametric normed field $K$, the *Amice ring* $\mathcal{A}_K$ consists of formal two-sided Laurent series $f = \sum_{n \in \mathbb{Z}} a_n Z^n$ whose coefficients are bounded in norm and tend to zero as $n \to -\infty$. Equipped with the Gauss norm $\lVert f \rVert = \sup_n \lVert a_n \rVert$ and Cauchy convolution (over complete $K$), $\mathcal{A}_K$ is a complete ultrametric Banach $K$-algebra and an integral domain with multiplicative Gauss norm, containing $K[X]$, $K(X)$, and bounded formal power series isometrically.

**Main declarations**

- `LaurentSeries.AmiceRing`, `LaurentSeries.AmiceRing.monomial`, `LaurentSeries.AmiceRing.Z`, `LaurentSeries.AmiceRing.ZInv`: the Amice ring $\mathcal{A}_K$, Gauss norm (`norm_def`), and Banach algebra instances (`instNormedAddCommGroup`, `instIsUltrametricDist`, `instCompleteSpace`, `instNormedCommRing`, `instNormOneClass`, `instNormedAlgebra`).
- `LaurentSeries.AmiceRing.norm_mul`, `LaurentSeries.AmiceRing.instNormMulClass`, `LaurentSeries.AmiceRing.instIsDomain`: multiplicativity of the Gauss norm and domain structure.
- `LaurentSeries.AmiceRing.ofBoundedPowerSeries`, `LaurentSeries.AmiceRing.isUnit_iff_exists_norm_coeff_eq_norm`: bounded power series embedding and Christol's unit criterion.
- `LaurentSeries.AmiceRing.ofPolynomial`, `LaurentSeries.AmiceRing.ofRatFunc`, `LaurentSeries.AmiceRing.map`, `LaurentSeries.AmiceRing.deriv`, `LaurentSeries.AmiceRing.eulerDeriv`, `LaurentSeries.AmiceRing.deriv_eq_zero_iff`: embeddings, functoriality, and continuous $K$-derivations.
- `LaurentSeries.AmiceRing.ZInv_notMem_range_ofBoundedPowerSeries_padic`, `LaurentSeries.AmiceRing.isUnit_one_add_Z_padic`, `LaurentSeries.AmiceRing.exists_ne_zero_not_isUnit_padicComplex`: concrete $p$-adic witnesses.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1), *Fonctions et éléments algébriques*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Krasner Analytic Elements and Open-Disc Analytic Elements

`PaperLib.RingTheory.LaurentSeries.AnalyticElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/AnalyticElement.lean) · 59 public theorems · 16 definitions · 1,368 lines

Over a complete ultrametric normed field $K$, the *field of Krasner analytic elements* $E_K$ is the topological closure of $\mathrm{RatFunc}\,K$ inside the Amice ring $\mathcal{A}_K$. Equipped with the restricted Gauss norm, $E_K$ is a complete ultrametric normed extension field of $K$ stable under the derivations $\frac{d}{dZ}$, $Z \frac{d}{dZ}$, monomial substitutions $Z \mapsto Z^m$, and isometric Frobenius lifts. Relative to an algebraically closed complete ultrametric extension $L / K$ with isometric inclusion, completing the subalgebra $K_0(X) \subseteq K(X)$ of rational functions regular on the open unit disc $\{x \in L \mid \lVert x \rVert < 1\}$ yields the subalgebra $E_{0, K}$ of open-disc analytic elements, characterized by the Mittag-Leffler theorem $E_{0, K} = \{f \in E_K \mid \forall n < 0,\; f_n = 0\} = E_K \cap K\llbracket Z \rrbracket$ and stable under residue-zero Cartier operators.

**Main declarations**

- `LaurentSeries.AnalyticElement`: the complete ultrametric normed field $E_K$ of Krasner analytic elements (`instNormedField`, `instIsUltrametricDist`, `instCompleteSpace`, `instNormedAlgebra`), with isometric inclusion `toAmice` and dense rational embedding `ofRatFunc`.
- `LaurentSeries.AnalyticElement.map`, `LaurentSeries.AnalyticElement.deriv`, `LaurentSeries.AnalyticElement.eulerDeriv`, `LaurentSeries.AnalyticElement.expand`, `LaurentSeries.AnalyticElement.frobeniusLift`: isometric functoriality, continuous derivations, monomial expansion, and Frobenius lifts on $E_K$.
- `RatFunc.isRegularOnOpenUnitDiscSubalgebra`, `RatFunc.mem_isRegularOnOpenUnitDiscSubalgebra_iff_denom`, `LaurentSeries.norm_coeff_zero_eq_gaussNorm_of_aeval_ne_zero`: open-disc rational functions $K_0(X)$ and boundary Gauss-norm attainment at degree $0$.
- `LaurentSeries.DiscAnalyticElement`, `LaurentSeries.mem_discAnalyticElement_iff`: open-disc analytic elements $E_{0, K}$ and their Mittag-Leffler characterization.
- `LaurentSeries.DiscAnalyticElement.toPowerSeries`, `LaurentSeries.DiscAnalyticElement.cartier`, `LaurentSeries.DiscAnalyticElement.toPowerSeries_cartier`, `LaurentSeries.DiscAnalyticElement.norm_cartier_le`: formal power series embedding and stability under derivations, expansion, and residue-zero Cartier operators.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1), *Fonctions et éléments algébriques*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Classification and Rigidity of Continuous Endomorphisms and Automorphisms of `K⸨X⸩`

`PaperLib.RingTheory.LaurentSeries.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/Automorphism.lean) · 13 public theorems · 3 definitions · 531 lines

Over a field `K`, equip `K⸨X⸩` with its `X`-adic valuation topology (`LaurentSeries.valued`). In contrast to `K⟦X⟧` (where every `K`-algebra endomorphism is automatically continuous and given by substitution), `K⸨X⸩` is a transcendental field extension of `K` admitting discontinuous algebra automorphisms. Working under standard Lean axioms, this module establishes the complete topological classification and automatic rigidity of continuous `K`-algebra endomorphisms and automorphisms of `K⸨X⸩`:

1. **Continuous endomorphisms (`PaperLib.LaurentSeries.continuous_algHom_tfae`)**: a `K`-algebra endomorphism `ψ : K⸨X⸩ →ₐ[K] K⸨X⸩` is continuous iff it maps `powerSeries_as_subring K` (equivalently `lattice K K 0`) into itself with `Valued.v (ψ (single 1 1)) < 1`, iff `ψ = TauCeti.LaurentSeries.substAlgHom hφ hφ₀` for a unique nonzero `φ : K⟦X⟧` with zero constant coefficient.
2. **Continuous automorphisms and automatic rigidity (`PaperLib.LaurentSeries.continuous_algEquiv_tfae`)**: for a `K`-algebra automorphism `σ : K⸨X⸩ ≃ₐ[K] K⸨X⸩`, continuity of `σ` alone automatically implies continuity of `σ.symm` (homeomorphism rigidity), `X`-adic valuation and `orderTop` isometry rigidity, surjectivity onto the valuation subring `powerSeries_as_subring K`, and unique representation `σ = TauCeti.LaurentSeries.substAlgEquiv φ` for `φ : TauCeti.FormalCoordinate K`.
3. **Group isomorphism (`PaperLib.FormalCoordinate.continuousLaurentAutMulEquiv`)**: `φ ↦ op (substAlgEquiv φ)` gives a canonical group isomorphism `TauCeti.FormalCoordinate K ≃* (PaperLib.LaurentSeries.continuousLaurentAutSubgroup K)ᵐᵒᵖ`.

**Main definitions**

- `PaperLib.LaurentSeries.continuousLaurentAutSubgroup`: subgroup of continuous `K`-algebra automorphisms of `K⸨X⸩`.
- `PaperLib.FormalCoordinate.continuousLaurentAutMulEquiv`: canonical group isomorphism `TauCeti.FormalCoordinate K ≃* (PaperLib.LaurentSeries.continuousLaurentAutSubgroup K)ᵐᵒᵖ`.

**Main results**

- `PaperLib.LaurentSeries.continuous_algHom_tfae`, `PaperLib.LaurentSeries.continuous_algHom_iff_existsUnique_substAlgHom`: `TFAE` and `∃!` characterization of continuous `K`-algebra endomorphisms of `K⸨X⸩`.
- `PaperLib.LaurentSeries.substAlgEquiv_injective`, `PaperLib.LaurentSeries.continuous_algEquiv_tfae`, `PaperLib.LaurentSeries.continuous_algEquiv_iff_existsUnique_substAlgEquiv`, `PaperLib.LaurentSeries.continuous_symm_of_continuous_algEquiv`, `PaperLib.LaurentSeries.valuation_eq_of_continuous_algEquiv`: injectivity of `substAlgEquiv`, `TFAE`, `∃!`, automatic homeomorphism rigidity, and automatic isometry rigidity for continuous automorphisms of `K⸨X⸩`.
- `PaperLib.LaurentSeries.mem_continuousLaurentAutSubgroup_iff`: membership characterization for `continuousLaurentAutSubgroup K`.
- `PaperLib.FormalCoordinate.coe_unop_continuousLaurentAutMulEquiv`, `PaperLib.FormalCoordinate.substAlgEquiv_continuousLaurentAutMulEquiv_symm`, `PaperLib.FormalCoordinate.coe_toPowerSeries_continuousLaurentAutMulEquiv_symm`: evaluation API for `continuousLaurentAutMulEquiv` and its inverse.
- `PaperLib.LaurentSeries.continuous_not_surjective_subst_X_sq_rat`, `PaperLib.LaurentSeries.nontrivial_continuousLaurentAutSubgroup_rat`: concrete separating and nontriviality realizations over `ℚ`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*


### Christol's Regular-Singular Disc Transfer Theorem for Analytic Elements

`PaperLib.RingTheory.LaurentSeries.ChristolTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ChristolTransfer.lean) · 21 public theorems · 8 definitions · 964 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Generic-disc Taylor shift $\iota_1 : E_L \to \mathcal{O}(D(t, 1^-))$, generic-disc solvability of linear Euler differential systems $\delta X = A X$, Cartier stability of convergence on the open unit disc, and Christol's regular-singular disc transfer theorem (`Astérisque` 119–120 (1984), pp. 151–168, Théorème 2) equating generic-disc solvability at $|z| = 1^-$ with open-unit-disc convergence of the uniform part $Y_A$ at $z = 0$ when all eigenvalues of $A(0)$ vanish.

**Megatheorems (literature results taken as axioms)**

- `mem_of_eulerDeriv_eq_mul_sub_mul` — Christol's analytic-element regularity for regular-singular intertwining systems [Christol 1986; Kedlaya 2010]

**Main declarations**

- `LaurentSeries.AnalyticElement.scaledHasse`: continuous $L$-linear Hasse-Euler operator $\Delta_k$ on `AnalyticElement L`.
- `LaurentSeries.AnalyticElement.genericDiscHom`: generic-disc Taylor shift $\iota_1 : E_L \to \mathrm{OnOpenDisc.subring}\, E_L\, 1$.
- `LaurentSeries.AnalyticElement.genericDiscEulerDeriv`: shifted Euler derivation $(1 + X)\frac{d}{dX}$ on `OnOpenDisc.subring (AnalyticElement L) 1` intertwining $\delta$.
- `LaurentSeries.AnalyticElement.HasGenericDiscSolution`: existence of an invertible fundamental solution matrix over `OnOpenDisc.subring (AnalyticElement L) 1`.
- `LaurentSeries.DiscAnalyticElement.hasGenericDiscSolution_iff_exists_onOpenDisc_uniformPart`: Christol's regular-singular disc transfer theorem, proved unconditionally under standard Lean axioms via `DworkRobbaBound`, `OpenDiscWeierstrass`, and `ChristolUniformPart`.
- `LaurentSeries.DiscAnalyticElement.hasGenericDiscSolution_zero`, `LaurentSeries.DiscAnalyticElement.hasGenericDiscSolution_unipotent_monomial`: unconditional base and non-constant unipotent witnesses proved under standard Lean axioms.
- `LaurentSeries.DiscAnalyticElement.not_hasGenericDiscSolution_inv_natCast_prime`: sharpness counterexample proved under standard Lean axioms when nilpotency of $A(0)$ is omitted.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1), *Fonctions et éléments algébriques*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Christol Regular-Singular Uniform Part and Generic-Disc Transfer

`PaperLib.RingTheory.LaurentSeries.ChristolUniformPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ChristolUniformPart.lean) · 5 public theorems · 14 definitions · 1,482 lines

Formal existence, uniqueness, and Christol's generic-disc transfer equivalence for the regular-singular uniform part of a $p$-adic linear differential system with nilpotent residue matrix at the origin, strictly under standard Lean axioms.

**Main declarations**

- `LaurentSeries.ChristolUniformPart.exists_uniformPart` and `eq_of_eulerDeriv_eq_mul_sub_mul`: existence and uniqueness of formal solutions $Y$ to $X Y' = A Y - Y A(0)$ when $A(0)^n = 0$.
- `LaurentSeries.ChristolUniformPart.exists_rootsOfUnity_primePow` and `norm_sub_one_le_of_pow_prime_eq_one`: prime-power roots of unity, orthogonality, and distance to $1$.
- `LaurentSeries.ChristolUniformPart.hasGenericDiscSolution_iff_exists_onOpenDisc_uniformPart_core`: equivalence between invertible generic-disc solutions and open-unit-disc analyticity of $Y$.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1), *Fonctions et éléments algébriques*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Coefficientwise Derivations on Hahn Series, Formal Power Series, and Formal Laurent Series

`PaperLib.RingTheory.LaurentSeries.CoeffDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/CoeffDerivation.lean) · 47 public theorems · 6 definitions · 609 lines

Given a commutative semiring `R`, a commutative `R`-algebra `A`, and an `R`-derivation `D : Derivation R A A`, applying `D` term-by-term to coefficients induces canonical `R`-derivations under standard Lean axioms:

1. `HahnSeries.coeffDerivation D : Derivation R (HahnSeries Γ A) (HahnSeries Γ A)` for any partially ordered cancellative commutative additive monoid `Γ`;
2. `PowerSeries.coeffDerivation D : Derivation R A⟦X⟧ A⟦X⟧` on univariate formal power series;
3. `LaurentSeries.coeffDerivation D : Derivation R A⸨X⸩ A⸨X⸩` on formal Laurent series, respecting the `R`-algebra structure inherited from `A⟦X⟧` via `HahnSeries.ofPowerSeries`.

**Main definitions**

- `HahnSeries.coeffDerivation`, `HahnSeries.coeffDerivationLieHom`: termwise derivation lift and induced `R`-Lie algebra homomorphism on `HahnSeries Γ A`.
- `PowerSeries.coeffDerivation`, `PowerSeries.coeffDerivationLieHom`: termwise derivation lift and induced `R`-Lie algebra homomorphism on `A⟦X⟧`.
- `LaurentSeries.coeffDerivation`, `LaurentSeries.coeffDerivationLieHom`: termwise derivation lift and induced `R`-Lie algebra homomorphism on `A⸨X⸩`.
- `LaurentSeries.instDerivationSMulCommClass`, `LaurentSeries.instDerivationBracket`, `LaurentSeries.instDerivationLieRing`, `LaurentSeries.instDerivationLieAlgebra`: scoped Lie algebra structure on `Derivation R A⸨X⸩ A⸨X⸩`.

**Main results**

- `HahnSeries.coeff_coeffDerivation`, `HahnSeries.coeffDerivation_single`, `HahnSeries.coeffDerivation_C`, `HahnSeries.support_coeffDerivation_subset`, `HahnSeries.coeffDerivation_apply_eq_zero_iff`, `HahnSeries.coeffDerivation_eq_zero_iff`, `HahnSeries.coeffDerivation_commutator`: coefficient formulas, kernel characterization, and commutator preservation on Hahn series.
- `PowerSeries.coeff_coeffDerivation`, `PowerSeries.coeffDerivation_X`, `PowerSeries.coeffDerivation_C`, `PowerSeries.coeffDerivation_monomial`, `PowerSeries.coeffDerivation_apply_eq_zero_iff`, `PowerSeries.coeffDerivation_eq_zero_iff`, `PowerSeries.coeffDerivation_commutator`: coefficient formulas, kernel characterization, and commutator preservation on formal power series.
- `LaurentSeries.coeff_coeffDerivation`, `LaurentSeries.coeffDerivation_single`, `LaurentSeries.coeffDerivation_C`, `LaurentSeries.coeffDerivation_ofPowerSeries`, `LaurentSeries.coeffDerivation_apply_eq_zero_iff`, `LaurentSeries.coeffDerivation_eq_zero_iff`, `LaurentSeries.coeffDerivation_commutator`: coefficient formulas, compatibility with power series inclusion, kernel characterization, and commutator preservation on formal Laurent series.
- `LaurentSeries.coeffDerivation_pderiv_single_neg_one_one`, `LaurentSeries.coeffDerivation_pderiv_single_neg_one_X`, `LaurentSeries.coeffDerivation_pderiv_ne_zero`, `LaurentSeries.lie_coeffDerivation_pderiv_ne_zero`: concrete witnesses on `(MvPolynomial ℕ ℚ)⸨X⸩`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Aparicio Monforte & Kauers 2013](https://doi.org/10.1016/j.exmath.2013.01.004), *Formal Laurent series in several variables*


### Continued Fractions, Non-Archimedean Valuation, and Lagrange Constants in $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.ContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ContinuedFraction.lean) · 124 public theorems · 15 definitions · 1,310 lines

Flags: 5 formalization caveats

This module develops the theory of formal Laurent series at infinity $K((z^{-1}))$ over an arbitrary field $K$ (modeled canonically on `LaurentSeries K = HahnSeries ℤ K`, where `single (-1) 1` plays the role of $z$ and `single 1 1` plays the role of $z^{-1}$), including:

1. **Embedding at infinity $K[z] \hookrightarrow K(z) \hookrightarrow K((z^{-1}))$**: `polyAtInf`, `polyPartAtInf`, and `ratFuncAtInf`.
2. **Derivation $d/dz$ at infinity**: `derivAtInf`, via `TauCeti.laurentSeriesDerivation K`.
3. **Non-Archimedean absolute value and fractional distance**: `infAbs` and `infFracAbs`.
4. **Regular continued fractions $[a_0; a_1, a_2, \dots]$**: `cfStepMat`, `cfMat`, `cfNum`, `cfDen`, `cfConv`, `cfLimit`, irrationality, best-approximation bounds, and exact `lagrangeConst` values.
5. **Non-vacuity concrete witness**: over `ZMod 2`, $[0; z, z, \dots]$ satisfies $\xi^2 + z\xi = 1$ and has Lagrange constant $1/2$ at base $q = 2$.

**Main declarations**

- `LaurentSeries.polyAtInf`, `LaurentSeries.polyPartAtInf`, `LaurentSeries.ratFuncAtInf`
- `LaurentSeries.derivAtInf`, `LaurentSeries.derivAtInf_polyAtInf`, `LaurentSeries.derivAtInf_sq_of_charTwo`, `LaurentSeries.derivAtInf_inv`, `LaurentSeries.derivAtInf_div`
- `LaurentSeries.infAbs`, `LaurentSeries.infFracAbs`, `LaurentSeries.infAbs_add_le_max`, `LaurentSeries.infAbs_add_eq_max_of_ne`, `LaurentSeries.infFracAbs_le_infAbs_sub_polyAtInf`
- `LaurentSeries.cfStepMat`, `LaurentSeries.cfMat`, `LaurentSeries.cfNum`, `LaurentSeries.cfDen`, `LaurentSeries.cfConv`, `LaurentSeries.cfLimit`, `LaurentSeries.cfLimit_eq_add_inv_shift`, `LaurentSeries.cfLimit_not_mem_range_ratFuncAtInf`
- `LaurentSeries.infFracAbs_mul_cfLimit_ge_of_natDegree_lt`, `LaurentSeries.infAbs_mul_infFracAbs_cfLimit_ge`, `LaurentSeries.lagrangeConst`, `LaurentSeries.lagrangeConst_cfLimit_of_bounded`, `LaurentSeries.lagrangeConst_cfLimit_eq_zero_of_unbounded`, `LaurentSeries.lagrangeConst_eq_zero_of_tendsto`
- `LaurentSeries.cfLimit_zmodTwo_X_sq_add_mul`, `LaurentSeries.lagrangeConst_zmodTwo_X`

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Continued Fraction Expansion Algorithm in $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.ContinuedFractionAlg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ContinuedFractionAlg.lean) · 24 public theorems · 3 definitions · 452 lines

Flags: 2 formalization caveats

This module develops the continued-fraction expansion algorithm on formal Laurent series $K((z^{-1}))$ over an arbitrary field $K$, extracting remainders $r_n(\theta)$, polynomial partial quotients $a_n(\theta) \in K[z]$, and cumulative denominator degree sums $\sum_{n=1}^k \deg a_n(\theta)$:

1. **Remainder and partial-quotient recursion**: `cfRem θ n` and `cfPartialQuot θ n`, defined via `tailCutoffProj K 1` and `polyPartAtInf`, together with tail-invariance lemmas.
2. **Cumulative denominator degree sums**: `cfDenDegSum θ k`, matching `(cfDen (cfPartialQuot θ) k).natDegree` and strictly increasing for irrational $\theta \notin K(z)$.
3. **Order, irrationality, and convergence**: positive order of nonzero tails, degree and splitting of `polyPartAtInf r⁻¹`, nonvanishing and positivity of orders along the expansion of any irrational $\theta \notin K(z)$, and reconstruction `cfLimit (cfPartialQuot θ) = θ` (as well as the converse `cfPartialQuot (cfLimit a) = a`).
4. **Non-vacuity concrete witness**: over `ZMod 2`, $\xi = [0; z, z, \dots]$ is irrational, recovers `cfPartialQuot ξ = cfSeqZModTwoX`, and has `cfDenDegSum ξ k = k`.

**Main declarations**

- `LaurentSeries.cfRem`, `LaurentSeries.cfRem_zero`, `LaurentSeries.cfRem_succ`, `LaurentSeries.cfRem_eq_sub_polyAtInf`, `LaurentSeries.cfRem_eq_of_eq_tailCutoffProj`
- `LaurentSeries.cfPartialQuot`, `LaurentSeries.cfPartialQuot_zero`, `LaurentSeries.cfPartialQuot_succ`, `LaurentSeries.cfPartialQuot_succ_eq_of_eq_tailCutoffProj`
- `LaurentSeries.cfDenDegSum`, `LaurentSeries.cfDenDegSum_def`, `LaurentSeries.cfDenDegSum_zero`, `LaurentSeries.cfDenDegSum_succ`, `LaurentSeries.cfDenDegSum_eq_of_eq_tailCutoffProj`
- `LaurentSeries.order_tailCutoffProj_pos`, `LaurentSeries.order_polyPartAtInf_inv`, `LaurentSeries.cfRem_ne_zero_of_irrational`, `LaurentSeries.order_cfRem_pos_of_irrational`, `LaurentSeries.one_le_natDegree_cfPartialQuot_of_irrational`, `LaurentSeries.cfLimit_cfPartialQuot_eq_of_irrational`, `LaurentSeries.natDegree_cfDen_cfPartialQuot`, `LaurentSeries.cfDenDegSum_strictMono`
- `LaurentSeries.cfPartialQuot_cfLimit`
- `LaurentSeries.cfPartialQuot_zmodTwo_X`, `LaurentSeries.cfDenDegSum_zmodTwo_X`

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Metric Theory of Continued Fractions on $z^{-1} K[\![z^{-1}]\!]$

`PaperLib.RingTheory.LaurentSeries.ContinuedFractionMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ContinuedFractionMetric.lean) · 71 public theorems · 16 definitions · 1,479 lines

Topological, measure-theoretic, and probabilistic theory of regular continued fractions in $z^{-1} K[\![z^{-1}]\!] = U_1(K) \subseteq K(\!(z^{-1})\!)$ over any field $K$ and over a finite field $F$, under standard Lean axioms: the carrier `LaurentSeries.FracIdeal`, the normalized additive Haar probability measure `LaurentSeries.haarFracIdeal`, the Berthé–Nakada cylinder law `LaurentSeries.cfCylinder_eq_coset_lattice` / `LaurentSeries.haarFracIdeal_cfCylinder`, mutual independence of partial quotients, exact geometric degree distribution, expectation $|F| / (|F| - 1)$, and the positive-characteristic Khinchin strong law.

**Public declarations** (extracted from source; the module docstring lists none)

`FracIdeal`, `val`, `ext`, `coe_injective`, `coe_mem_lattice`, `coe_zero`, `coe_eq_zero`, `coe_add`, `coe_neg`, `coe_sub`, `coe_smul`, `coeff_coe_of_lt_one`, `tailCutoffProj_coe`, `polyPartAtInf_coe`, `cfPartialQuot_zero_coe`, `ofLaurent`, `coe_ofLaurent`, `ofLaurent_coe`, `equivLattice`, `equivLattice_apply`, `equivLattice_symm_apply`, `homeomorphLattice`, `homeomorphLattice_apply`, `homeomorphLattice_symm_apply`, `continuous_coe`, `coeffNat`, `coeffNat_zero`, `coeffNat_add`, `coeffNat_neg`, `coeffNat_sub`, `coeffNat_smul`, `coeffNat_ofLaurent`, `ext_coeffNat`, `coeffEquiv`, `coeffEquiv_eq_coeffNat`, `coeffEquiv_apply`, `coeffNat_coeffEquiv_symm`, `coeff_coe_coeffEquiv_symm`, `isOpen_coset_lattice`, `isOpen_coeffNat_eq` …

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Nakada 1981](https://doi.org/10.3836/tjm/1270215165), *Metrical Theory for a Class of Continued Fraction Transformations and Their Natural Extensions*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Rational Nilpotent Exponentials, Polar Logarithms, and the Full Contou-Carrère Symbol

`PaperLib.RingTheory.LaurentSeries.ContouCarrere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ContouCarrere.lean) · 26 public theorems · 3 definitions · 976 lines

Over commutative `ℚ`-algebras and commutative `ℚ`-algebras with connected prime spectrum, this module develops the polar formal logarithm `PaperLib.LaurentSeries.polarLog` on `LaurentSeries.negNilpotentUnits R`, the nilpotent residue pairing `PaperLib.LaurentSeries.contouCarrereTheta`, and the four-factor Birkhoff Contou-Carrère symbol `PaperLib.LaurentSeries.contouCarrereSymbol` (built with `TauCeti.nilpotentExpUnit`), together with all algebraic, functorial, specialization, and formal coordinate-invariance properties:

1. **Polar formal logarithm (`[CommRing R] [Algebra ℚ R]`)**: `PaperLib.LaurentSeries.polarLog` on `LaurentSeries.negNilpotentUnits R` with cutoff-independent finite series expansion, membership in `LaurentSeries.polarSubmodule R R`, coefficientwise and global nilpotency, `derivative_polarLog` (`D(polarLog u) = dlog u`), homomorphism law `polarLog (u * v) = polarLog u + polarLog v`, and exact inverse identity `TauCeti.nilpotentExpUnit (isNilpotent_polarLog u) = u`.
2. **Full Contou-Carrère symbol (`[CommRing R] [Algebra ℚ R] [ConnectedSpace (PrimeSpectrum R)]`)**: `PaperLib.LaurentSeries.contouCarrereTheta` and `PaperLib.LaurentSeries.contouCarrereSymbol`, satisfying bimultiplicativity, skew-symmetry, diagonal law `⟨f, f⟩_CC = (-1)^{ν(f)}`, alternating law `⟨f, -f⟩_CC = 1`, functoriality along ring homomorphisms of connected `ℚ`-algebras, reduction to `LaurentSeries.laurentTameSymbol` over characteristic-zero fields, exact specialization to `LaurentSeries.dualContouCarrere` on `DualNumber K`, formal coordinate-change invariance under `TauCeti.FormalCoordinate.laurentSubstAlgEquiv`, and a private `[Nontrivial]` pure-polar verification on `(DualNumber ℚ)⸨X⸩ˣ`.

**Main definitions**

- `PaperLib.LaurentSeries.polarLog`: polar formal logarithm on `LaurentSeries.negNilpotentUnits R` over any commutative `ℚ`-algebra `R`.
- `PaperLib.LaurentSeries.contouCarrereTheta`: nilpotent residue exponent `[X⁻¹](log(f_-) * dlog(g_+) - log(g_-) * dlog(f_+)) ∈ R` of two Laurent units over a connected commutative `ℚ`-algebra.
- `PaperLib.LaurentSeries.contouCarrereSymbol`: four-factor Birkhoff Contou-Carrère symbol `⟨f, g⟩_CC ∈ Rˣ`.

**Main results**

- `PaperLib.LaurentSeries.polarLog_eq_sum`, `PaperLib.LaurentSeries.polarLog_mem_polarSubmodule`, `PaperLib.LaurentSeries.isNilpotent_coeff_polarLog`, `PaperLib.LaurentSeries.isNilpotent_polarLog`, `PaperLib.LaurentSeries.polarLog_mul`, `PaperLib.LaurentSeries.nilpotentExpUnit_polarLog`, `PaperLib.LaurentSeries.derivative_polarLog`: series expansion, polar nilpotency, logarithmic homomorphism, exponential inverse, and logarithmic derivative laws for `polarLog`.
- `PaperLib.LaurentSeries.isNilpotent_contouCarrereTheta`, `PaperLib.LaurentSeries.contouCarrereSymbol_mul_left`, `PaperLib.LaurentSeries.contouCarrereSymbol_mul_right`, `PaperLib.LaurentSeries.contouCarrereSymbol_symm`, `PaperLib.LaurentSeries.contouCarrereSymbol_self`, `PaperLib.LaurentSeries.contouCarrereSymbol_neg_self`: bimultiplicativity, skew-symmetry, diagonal, and alternating identities for `contouCarrereSymbol`.
- `PaperLib.LaurentSeries.contouCarrereSymbol_map`, `PaperLib.LaurentSeries.contouCarrereSymbol_eq_laurentTameSymbol`, `PaperLib.LaurentSeries.contouCarrereSymbol_dualNumberPerturbUnit`, `PaperLib.LaurentSeries.contouCarrereSymbol_laurentSubstAlgEquiv`: base-change functoriality, tame-symbol field specialization, dual-number specialization, and formal coordinate-change invariance.

**Sources**: [Deligne 1991](https://doi.org/10.1007/bf02699258), *Le symbole modéré*; Serre 1968, *Corps locaux*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Positive-Characteristic Differential Calculus and Cartier's Logarithmic Derivative Theorem

`PaperLib.RingTheory.LaurentSeries.DifferentialCartier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/DifferentialCartier.lean) · 55 public theorems · 6 definitions · 984 lines

Flags: 1 formalization caveat

In prime characteristic `p`, formal integration on `R⸨X⸩` acquires obstructions at every exponent congruent to `-1` modulo `p`, organized by Cartier's differential operator `diffCartier R p` (`Λ_{p, p - 1}`). Over arbitrary commutative `𝔽_p`-algebras `R`, this module establishes:

1. **Frobenius coefficient map, differential Cartier operator, and characteristic-`p` primitive**: `LaurentSeries.frobeniusMap R p`, `LaurentSeries.diffCartier R p`, and `LaurentSeries.charPPrimitive R p` (via modular inverses in `ZMod p`).
2. **Frobenius power law, exact kernel and image of `D`, and Wilson--Cartier identity**: `f ^ p = expand R ⟨p, _⟩ (frobeniusMap R p f)`, `𝒞_p(f ^ p * g) = Φ(f) * 𝒞_p(g)`, `ker(D) = im(E_p)` with explicit `R`-algebra isomorphism `expandKerDerivativeAlgEquiv`, homotopy identities for `charPPrimitive`, `im(D) = ker(𝒞_p)`, `R⸨X⸩ = im(D) ⊕ X^{p - 1} im(E_p)`, and Wilson's identity `D^[p - 1] f = -E_p(𝒞_p(f))`, `D ^ p = 0`.
3. **Hochschild's shifted-derivation formula and Cartier's logarithmic derivative theorem**: `(δ + L_b) ^ p = δ ^ p + L_{δ^[p - 1] b + b ^ p}`, the universal identities `𝒞_p(dlog u) = Φ(dlog u)` and `D^[p - 1](dlog u) + (dlog u) ^ p = 0`, Cartier's three-way equivalence (`List.TFAE`) over fields, and concrete `ZMod 3` separating witnesses.

**Main declarations**

- `LaurentSeries.frobeniusMap`, `LaurentSeries.diffCartier`, `LaurentSeries.charPPrimitive`: coefficientwise Frobenius endomorphism, differential Cartier operator, and normalized characteristic-`p` primitive on `R⸨X⸩`.
- `LaurentSeries.expandLinearMap`, `LaurentSeries.kerDerivativeSubalgebra`, `LaurentSeries.expandKerDerivativeAlgEquiv`: `R`-linear expansion, kernel subalgebra of `derivative R`, and explicit `R`-algebra isomorphism `R⸨X⸩ ≃ₐ[R] kerDerivativeSubalgebra R`.
- `LaurentSeries.pow_char_eq_expand_frobeniusMap`, `LaurentSeries.diffCartier_pow_char_mul`: universal Frobenius-expansion power formula and `p`-th power linearity of `diffCartier`.
- `LaurentSeries.ker_derivative_eq_range_expandLinearMap`, `LaurentSeries.derivative_charPPrimitive`, `LaurentSeries.charPPrimitive_derivative`, `LaurentSeries.range_derivative_eq_ker_diffCartier`, `LaurentSeries.isCompl_range_derivative_mulLeft_single_expand`: exact kernel, image, and direct-sum decomposition of `derivative R` in prime characteristic.
- `LaurentSeries.iterate_pred_derivative_eq_neg_expand_diffCartier`, `LaurentSeries.iterate_derivative_char_eq_zero`, `LaurentSeries.derivative_pow_char`: Wilson--Cartier `(p - 1)`-fold derivative identity and `p`-nilpotency of `derivative R`.
- `TauCeti.derivationLieAlgebra.add_mulLeft_pow_char`, `Derivation.toLinearMap_add_mulLeft_pow_char`, `Derivation.toIntLinearMap_add_mulLeft_pow_char`: Hochschild's shifted-derivation formula.
- `LaurentSeries.diffCartier_dlog`, `LaurentSeries.iterate_pred_derivative_dlog_add_pow`, `LaurentSeries.tfae_mem_range_dlog`, `LaurentSeries.exists_dlog_eq_iff_diffCartier_eq_frobeniusMap`, `LaurentSeries.exists_dlog_eq_iff_iterate_pred_derivative_add_pow_eq_zero`: Cartier's fixed-point law and logarithmic derivative characterization.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem : applications of a result of Turrittin*


### Diophantine Approximation Exponents in Formal Laurent Series $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.DiophantineExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/DiophantineExponent.lean) · 65 public theorems · 7 definitions · 1,254 lines

Flags: 3 formalization caveats

Higher-degree Diophantine approximation in $K((z^{-1}))$ over an arbitrary field $K$: polynomial evaluation and heights (`evalAtInf`, `polyLogHeight`, `polyHeight`), exponents `approxExpW` ($w_n(\xi)$) and `approxExpLambda` ($\lambda_n(\xi)$), characteristic-free Sylvester-resultant Liouville inequality ($w_n(\xi) \le d - 1$), rank-nullity Dirichlet theorem ($\lambda_n(\xi) \ge 1/n$), Aggarwal's transference inequality ($n \lambda_n(\xi) + n - 1 \le w_n(\xi)$), and a concrete witness over $\mathbb{F}_2$.

**Main declarations**

- `LaurentSeries.evalAtInf`, `LaurentSeries.polyLogHeight`, `LaurentSeries.polyHeight`, `LaurentSeries.polyHeight_eq_pow_polyLogHeight`, `LaurentSeries.infAbs_evalAtInf_le`
- `LaurentSeries.HasApproxPoly`, `LaurentSeries.HasSimultApprox`, `LaurentSeries.approxExpW`, `LaurentSeries.approxExpLambda`, `LaurentSeries.approxExpW_congr_base`, `LaurentSeries.approxExpLambda_congr_base`, `LaurentSeries.approxExpW_mono`, `LaurentSeries.approxExpLambda_antitone`, `LaurentSeries.hasApproxPoly_iff_infinite`, `LaurentSeries.hasSimultApprox_iff_infinite`
- `LaurentSeries.exists_sylvester_bezout_bound`, `LaurentSeries.liouville_evalAtInf_lower_bound`, `LaurentSeries.approxExpW_le_deg_sub_one`, `LaurentSeries.not_isAlgebraic_deg_le_of_lt_approxExpW`
- `LaurentSeries.exists_order_le_of_finDim`, `LaurentSeries.dirichlet_simultaneous_approx`, `LaurentSeries.approxExpLambda_ge_inv`
- `LaurentSeries.transference_step`, `LaurentSeries.aggarwal_transference`
- `LaurentSeries.approxExpW_zmodTwo_X_le_one`, `LaurentSeries.approxExpLambda_zmodTwo_X_ge_one`

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Dwork–Robba Effective Coefficient Bounds

`PaperLib.RingTheory.LaurentSeries.DworkRobbaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/DworkRobbaBound.lean) · 4 public theorems · 9 definitions · 1,378 lines

This module proves the Dwork–Robba effective polynomial coefficient bound for invertible open-disc solutions of bounded linear first-order differential systems over ultrametric fields containing `ℚ_[p]`, under standard Lean axioms.

**Main Results**

- `LaurentSeries.DworkRobba.norm_coeff_le_of_deriv_eq_mul`: for `U ∈ GL_n(𝒪(D(0, 1)))` with `U(0) = 1` and `U' = B * U` where all coefficients of `B` have norm at most `M ≥ 1`, every coefficient `m` of `U_{i, j}` satisfies `‖(U i j).coeff m‖ ≤ M ^ (n - 1) * (m + 1) ^ (n - 1)`.
- `LaurentSeries.DworkRobba.norm_coeff_le_of_deriv_eq_neg_mul`: the dual right-multiplication system `U' = -(U * B)`.
- `LaurentSeries.DworkRobba.norm_coeff_le_of_shiftedEulerDeriv_eq_mul`: the shifted Euler system `(1 + X) * U' = B * U`.
- `LaurentSeries.DworkRobba.norm_coeff_le_of_shiftedEulerDeriv_eq_neg_mul`: the dual shifted Euler system `(1 + X) * U' = -(U * B)`.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Coefficient Transposition and Exponential Euler Shifts on Formal Laurent-Power Series

`PaperLib.RingTheory.LaurentSeries.ExponentialShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ExponentialShift.lean) · 36 public theorems · 9 definitions · 836 lines

Over a commutative ring `R` (and commutative `ℚ`-algebra `A`), this module develops:

1. The partial Euler logarithmic derivation `MvPowerSeries.mvEulerTheta R α` (`X_α ∂_α`) and single-coordinate rescaling endomorphism `MvPowerSeries.mvRescaleCoord α u` (`X_α ↦ u X_α`) on multivariate formal power series `MvPowerSeries σ R`.
2. Injective coefficient transposition ring homomorphisms `LaurentSeries.laurentPowerTranspose A : A⟦X⟧⸨λ⸩ →+* (A⸨λ⸩)⟦X⟧` and `LaurentSeries.laurentMvPowerTranspose σ A : A⟦X_σ⟧⸨λ⸩ →+* (A⸨λ⸩)⟦X_σ⟧`.
3. Unit-rescaling `LaurentSeries.rescaleUnit u` (`λ ↦ u λ`) on `LaurentSeries A`, natural-number units `LaurentSeries.natUnit A hn`, and the exponential Laurent series `LaurentSeries.expLaurent` (`e^(c λ) ∈ A⸨λ⸩`) with its relation to `PowerSeries.sinSqSeries` and `LaurentSeries.sinSqInvLaurent`.
4. Univariate and multivariate exponential Euler-derivative shift operators `LaurentSeries.laurentPowerShift A c` (`F(λ, X) ↦ F(λ, X e^(c λ))`) and `LaurentSeries.laurentMvPowerShift A α c` (`X_α ↦ X_α e^(c λ)`), together with exact symmetric second-difference expansion formulas.

**Main definitions**

- `MvPowerSeries.mvEulerTheta`: partial Euler derivation `X_α ∂_α` on `MvPowerSeries σ R`.
- `MvPowerSeries.mvRescaleCoord`: single-coordinate rescaling `X_α ↦ u X_α`.
- `LaurentSeries.laurentPowerTranspose`, `LaurentSeries.laurentMvPowerTranspose`: coefficient transposition ring homomorphisms.
- `LaurentSeries.rescaleUnit`, `LaurentSeries.natUnit`, `LaurentSeries.expLaurent`: unit rescaling on `LaurentSeries A`, positive integer units, and `e^(c λ)`.
- `LaurentSeries.laurentPowerShift`, `LaurentSeries.laurentMvPowerShift`: univariate and multivariate exponential shift operators.

**Main results**

- `MvPowerSeries.coeff_mvEulerTheta`, `MvPowerSeries.coeff_pow_mvEulerTheta`, `MvPowerSeries.coeff_mvRescaleCoord`, `MvPowerSeries.mvRescaleCoord_eq_self_of_coeff_eq_zero`: coefficient formulas and invariance properties for `mvEulerTheta` and `mvRescaleCoord`.
- `LaurentSeries.laurentPowerTranspose_injective`, `LaurentSeries.laurentPowerTranspose_C`, `LaurentSeries.laurentMvPowerTranspose_injective`, `LaurentSeries.laurentMvPowerTranspose_C`: injectivity and constant-series compatibility of coefficient transposition.
- `LaurentSeries.expLaurent_add_neg_sub_two`, `LaurentSeries.expLaurent_nsmul_add_neg_sub_two`, `LaurentSeries.rescaleUnit_sinSqSeries_mul_sinSqInvLaurent`: unit-rescaling and exponential second-difference identities.
- `LaurentSeries.coeff_symmSecondDiff_laurentPowerShift`, `LaurentSeries.coeff_symmSecondDiff_laurentMvPowerShift`, `LaurentSeries.laurentMvPowerShift_eq_transpose_of_coeff_eq_zero`, `LaurentSeries.laurentPowerShift_symmSecondDiff_X_ne_zero`: symmetric second-difference Euler expansions and nontriviality witness.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Milas 2003](https://doi.org/10.1016/s0022-4049(03)00035-5), *Formal differential operators, vertex operator algebras and zeta-values, I*; [Aparicio Monforte & Kauers 2013](https://doi.org/10.1016/j.exmath.2013.01.004), *Formal Laurent series in several variables*


### Formal Differential Operators on Formal Laurent Series

`PaperLib.RingTheory.LaurentSeries.FormalDiffOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/FormalDiffOp.lean) · 82 public theorems · 18 definitions · 1,465 lines

Coordinate derivation $\partial_z = -X^2 \frac{d}{dX}$ on $K((X))$ ($z = X^{-1}$), the weight-filtered ring and $K$-algebra $\mathcal{D} = \mathrm{FormalDiffOp}(K)$ of formal differential operators $P = \sum_{k=0}^\infty a_k(X) \partial_z^k$ with $\lim_{k \to \infty} (\mathrm{ord}_X(a_k) + k) = +\infty$, canonical generators (`ofLaurent`, `dz`, `z`, `zInv`, `euler`), faithful representation on $K((X))$ in characteristic zero, and the direct-sum splitting $\mathcal{D} = \mathcal{D}_+ \oplus \mathcal{D}_-$.

**Main declarations**

- `LaurentSeries.dzLinearMap`, `LaurentSeries.dzLinearMap_pow_mul`, `LaurentSeries.dzLinearMap_iterate_single_neg_nat`, `LaurentSeries.dzLinearMap_iterate_mem_lattice`, `LaurentSeries.dzLinearMap_iterate_mem_polarCutoffSubmodule_one`
- `LaurentSeries.FormalDiffOp`, `LaurentSeries.FormalDiffOp.exists_min_weight`, `LaurentSeries.FormalDiffOp.instRing`, `LaurentSeries.FormalDiffOp.instAlgebra`, `LaurentSeries.FormalDiffOp.instNontrivial`
- `LaurentSeries.FormalDiffOp.ofLaurent`, `LaurentSeries.FormalDiffOp.ofLaurent_injective`, `LaurentSeries.FormalDiffOp.dz`, `LaurentSeries.FormalDiffOp.dz_pow_mul_ofLaurent`, `LaurentSeries.FormalDiffOp.dz_mul_ofLaurent`, `LaurentSeries.FormalDiffOp.zPow`, `LaurentSeries.FormalDiffOp.z`, `LaurentSeries.FormalDiffOp.zInv`, `LaurentSeries.FormalDiffOp.z_mul_zInv`, `LaurentSeries.FormalDiffOp.zInv_mul_z`, `LaurentSeries.FormalDiffOp.dz_mul_z_sub`, `LaurentSeries.FormalDiffOp.lie_dz_z`, `LaurentSeries.FormalDiffOp.euler`
- `LaurentSeries.FormalDiffOp.act`, `LaurentSeries.FormalDiffOp.toEndAlgHom`, `LaurentSeries.FormalDiffOp.act_mul`, `LaurentSeries.FormalDiffOp.toEndAlgHom_injective`, `LaurentSeries.FormalDiffOp.ext_act_zPow`, `LaurentSeries.FormalDiffOp.ext_act`
- `LaurentSeries.FormalDiffOp.holoSubalgebra`, `LaurentSeries.FormalDiffOp.polarSubmodule`, `LaurentSeries.FormalDiffOp.holoProj`, `LaurentSeries.FormalDiffOp.polarOpProj`, `LaurentSeries.FormalDiffOp.isCompl_holoSubalgebra_polarSubmodule`, `LaurentSeries.FormalDiffOp.act_mem_polarCutoffSubmodule_one`

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Milas 2003](https://doi.org/10.1016/s0022-4049(03)00035-5), *Formal differential operators, vertex operator algebras and zeta-values, I*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*


### Fuchs' Valuation Criterion and Rank-2 Nilpotent Residue Obstructions

`PaperLib.RingTheory.LaurentSeries.FuchsCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/FuchsCriterion.lean) · 11 public theorems · 5 definitions · 869 lines

Formal valuation criterion of Fuchs for higher-order scalar linear differential operators over `ℂ((z))` and cyclic-vector residue obstructions for regular-singular connections:

1. **Row-companion connections**: `companionMatrix a` and its equivalence with the `r`-th order scalar differential equation `y^{(r)} + ∑ k, a_k y^{(r - 1 - k)} = 0` (`nabla_companionMatrix_eq_zero_iff`).
2. **Fuchs' valuation criterion**: `fuchs_criterion`, `fuchs_criterion_converse`, and `fuchs_criterion_iff`, characterizing formal regular singularity of `companionMatrix a` by the pole-order bounds `PoleOrderLe (k + 1) (a k)`.
3. **Cyclic-vector obstructions in rank 2**: `mat2`, `companion2_gauge_eq`, `companion2_obstruction`, and `nilpotent2_obstruction`.

**Main declarations**

- `LaurentSeries.companionMatrix`, `LaurentSeries.nabla_companionMatrix_eq_zero_iff`
- `LaurentSeries.fuchs_criterion`, `LaurentSeries.fuchs_criterion_converse`, `LaurentSeries.fuchs_criterion_iff`
- `LaurentSeries.mat2`, `LaurentSeries.companion2_gauge_eq`, `LaurentSeries.companion2_obstruction`, `LaurentSeries.nilpotent2_obstruction`

**Sources**: [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*


### Formal Fuchsian Differential Systems and Sibuya Splitting

`PaperLib.RingTheory.LaurentSeries.FuchsianSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/FuchsianSystem.lean) · 21 public theorems · 8 definitions · 1,491 lines

Formal theory of first-order linear differential systems over `LaurentSeries ℂ` with respect to the Euler derivation `θ = t d/dt`:

1. `LaurentSeries.eulerDerivLaurent`, `LaurentSeries.laurentOfPowerSeriesMatrix`, and `LaurentSeries.isUnit_of_coeff_zero_isUnit`.
2. `LaurentSeries.exists_powerSeries_fundamental_of_regular` (ordinary-point power-series solver).
3. `LaurentSeries.sylvester_bijective_of_coprime_charpoly` and `LaurentSeries.exists_conj_blockDiag_of_coprime_charpoly` (Sylvester & primary decomposition).
4. `LaurentSeries.IsFuchsian`, `LaurentSeries.exists_fuchsian_nonresonant_gauge`, `LaurentSeries.exists_constant_gauge_of_nonresonant`, `LaurentSeries.exists_fundamental_const_euler`, and `LaurentSeries.exists_fundamental_fuchsian`.
5. `LaurentSeries.exists_splitting_gauge_of_coprime_charpoly` (Sibuya–Wasow splitting lemma).

**Public declarations** (extracted from source; the module docstring lists none)

`eulerDerivLaurent`, `eulerDerivLaurent_def`, `eulerDerivLaurent_apply`, `coeff_eulerDerivLaurent`, `orderTop_eulerDerivLaurent_ge`, `laurentToNilsson_eulerDerivLaurent`, `laurentToExp_eulerDerivLaurent`, `laurentOfPowerSeriesMatrix`, `laurentOfPowerSeriesMatrix_def`, `coeff_laurentOfPowerSeriesMatrix_natCast`, `coeff_laurentOfPowerSeriesMatrix_of_neg`, `orderTop_laurentOfPowerSeriesMatrix_ge_zero`, `isUnit_of_coeff_zero_isUnit`, `exists_powerSeries_fundamental_of_regular`, `sylvester_bijective_of_coprime_charpoly`, `exists_conj_blockDiag_of_coprime_charpoly`, `IsFuchsian`, `isFuchsian_def`, `isFuchsian_iff`, `exists_fuchsian_nonresonant_gauge`, `exists_constant_gauge_of_nonresonant`, `exists_fundamental_const_euler`, `exists_fundamental_fuchsian`, `exists_splitting_gauge_of_coprime_charpoly`

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*


### Hankel Determinants and Convergent Degrees in $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.Hankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/Hankel.lean) · 15 public theorems · 6 definitions · 718 lines

This module develops the theory of Hankel matrices and Hankel determinants associated with sequences and formal Laurent series $K((z^{-1}))$, connecting the nonvanishing of $\Delta_h(\alpha) = \det(\alpha_{i+j+1})_{0 \le i,j < h}$ to the appearance of $h$ as a convergent denominator degree $\deg q_n(\alpha)$:

1. **Hankel matrices and determinants**: `hankelMatrix x h` and `hankelDet x h`, with symmetry, small-order formulas (`h = 0, 1, 2`), and prefix congruence `hankelDet_congr`.
2. **Last-entry expansion**: `hankelMinorRemainder x h` and `hankelDet_succ_eq_add`, decomposing $D_{h+1}(x_1, \dots, x_{2h+1}) = x_{2h+1} D_h(x_1, \dots, x_{2h-1}) + P_h(x_1, \dots, x_{2h})$.
3. **Characteristic-$2$ diagonal cancellation**: `hankelCharTwoRemainder x h` and `hankelMinorRemainder_eq_add_of_charTwo`, proving that in characteristic $2$ for $h \ge 1$, $P_h(x_1, \dots, x_{2h}) = x_{2h}^2 D_{h-1}(x_1, \dots, x_{2h-3}) + Q_h(x_1, \dots, x_{2h-1})$.
4. **Hankel–continued-fraction criterion**: `hankelDet_coeff_ne_zero_iff`, characterizing $\Delta_h(\alpha) \ne 0$ ($h \ge 1$) by the existence of $n \ge 1$ with `IsCfIndex α n` and `(cfDen (cfPartialQuot α) n).natDegree = h`.
5. **Concrete example over $\mathbb{F}_2$**: the continued fraction $\xi = [0; z, z, \dots]$ in $\mathbb{F}_2((z^{-1}))$ satisfies $\Delta_h(\xi) \ne 0$ for every $h \ge 1$.

**Main definitions**

- `LaurentSeries.hankelMatrix`: the $h \times h$ Hankel matrix $(x_{i+j+1})_{0 \le i,j < h}$.
- `LaurentSeries.hankelDet`: the $h \times h$ Hankel determinant $\det(x_{i+j+1})_{0 \le i,j < h}$.
- `LaurentSeries.hankelMinorRemainder`: the remainder $P_h(x_1, \dots, x_{2h})$ obtained by setting $x_{2h+1} = 0$ in $D_{h+1}$.
- `LaurentSeries.hankelCharTwoRemainder`: the characteristic-$2$ remainder $Q_h(x_1, \dots, x_{2h-1})$ obtained by setting $x_{2h} = x_{2h+1} = 0$ in $D_{h+1}$.

**Main results**

- `LaurentSeries.hankelMatrix_transpose`: every Hankel matrix is symmetric.
- `LaurentSeries.hankelDet_succ_eq_add`: last-entry expansion $D_{h+1}(x_1, \dots, x_{2h+1}) = x_{2h+1} D_h(x_1, \dots, x_{2h-1}) + P_h(x_1, \dots, x_{2h})$.
- `LaurentSeries.hankelMinorRemainder_eq_add_of_charTwo`: in characteristic $2$ for $h \ge 1$, $P_h(x_1, \dots, x_{2h}) = x_{2h}^2 D_{h-1}(x_1, \dots, x_{2h-3}) + Q_h(x_1, \dots, x_{2h-1})$.
- `LaurentSeries.hankelDet_coeff_ne_zero_iff`: Hankel–continued-fraction nonvanishing criterion.
- `LaurentSeries.hankelDet_zmodTwo_X_ne_zero`: nonvanishing of all Hankel determinants of $[0; z, z, \dots] \in \mathbb{F}_2((z^{-1}))$.

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Pommerenke 1967](https://doi.org/10.1112/s002557930000807x), *On the Hankel determinants of univalent functions*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*


### Jacobi Continued Fractions, Bordered Hankel Determinants, and Discrete Toda Systems

`PaperLib.RingTheory.LaurentSeries.JacobiContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/JacobiContinuedFraction.lean) · 75 public theorems · 10 definitions · 1,174 lines

Flags: 2 formalization caveats

Algebraic theory over commutative rings and fields linking formal power-series J-fractions (viewed as Laurent series in `z⁻¹` via the substitution `X = z⁻¹`), monic three-term orthogonal polynomials, ordinary and bordered Hankel determinants, and genus-$1$ quadratic-irrationality J-fractions from discrete Toda recursions.

**Main definitions**

- `PaperLib.Matrix.borderedHankel`, `PaperLib.Matrix.borderedHankelDet`: bordered Hankel matrices and `Δₙ^*`.
- `PaperLib.PowerSeries.momentSeries`, `PaperLib.PowerSeries.jacobiPoly`, `PaperLib.PowerSeries.IsJacobiFraction`: moment series, Jacobi polynomials, and J-fraction recurrences.
- `PaperLib.PowerSeries.jacobiQuarticRadicand`, `PaperLib.PowerSeries.jacobiQuarticSqrt`, `PaperLib.PowerSeries.IsDiscreteToda`, `PaperLib.PowerSeries.discreteTodaTail`: quartic square roots, discrete Toda recursions, and tail power series.

**Main results**

- `PaperLib.PowerSeries.sum_coeff_jacobiPoly_mul_eq`, `PaperLib.PowerSeries.det_hankel_succ_eq_mul_prod`, `PaperLib.PowerSeries.jacobi_d_eq_det_hankel_ratio`, `PaperLib.PowerSeries.jacobi_v_eq_borderedHankelDet_sub`: Stieltjes--Heine orthogonality and Hankel / bordered-Hankel formulas.
- `PaperLib.PowerSeries.discreteToda_invariant`, `PaperLib.PowerSeries.isJacobiFraction_discreteTodaTail`, `PaperLib.PowerSeries.discreteToda_d_eq_det_hankel_ratio`, `PaperLib.PowerSeries.discreteToda_v_eq_borderedHankelDet_sub`: discrete Toda invariant conservation and quadratic-irrationality J-fraction realization.

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Pommerenke 1967](https://doi.org/10.1112/s002557930000807x), *On the Hankel determinants of univalent functions*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


### Formal Lagrange Inversion for Laurent and Power Series

`PaperLib.RingTheory.LaurentSeries.LagrangeInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/LagrangeInversion.lean) · 26 public theorems · 2 definitions · 539 lines

This module establishes the Formal Lagrange Inversion Theorem over an arbitrary field `K` via invariance of the formal residue pairing `LaurentSeries.residuePairing` under substitution of a formal coordinate `F ∈ K⟦X⟧` (`constantCoeff F = 0` and `IsUnit (coeff 1 F)`), all unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LaurentSeries.laurentPowerMat`: lower-triangular `c`-rescaled falling-factorial power matrix entry (`c ^ (n - k) * n.descFactorial (n - k) * [X^n] (F ^ k)` for `k ≤ n`, `0` for `n < k`).
- `PaperLib.LaurentSeries.laurentInvPowerMat`: inverse lower-triangular `c`-rescaled falling-factorial matrix entry (`δ_{n, 0}` at `k = 0`, `c ^ (n - k) * (n - 1).descFactorial (n - k) * [X^(-k)] (F^(-n))` for `1 ≤ k ≤ n`, and `0` for `n < k`).

**Main results**

- `PaperLib.LaurentSeries.residuePairing_single_left`, `PaperLib.LaurentSeries.residuePairing_single_one_left`: evaluation of the residue pairing against a left Laurent monomial over any commutative ring.
- `PaperLib.LaurentSeries.nsmul_coeff_substInvOfIsUnit_pow`: torsion-free Formal Lagrange Inversion Theorem over any field `K`.
- `PaperLib.LaurentSeries.coeff_substInvOfIsUnit_pow`: Formal Lagrange Inversion Theorem in characteristic zero.
- `PaperLib.LaurentSeries.coeff_pow_eq_zero_of_constantCoeff_eq_zero`: lower-triangular vanishing `[X^n] (F ^ k) = 0` for `n < k` when `constantCoeff F = 0`.
- `PaperLib.LaurentSeries.sum_coeff_pow_mul_coeff_substInvOfIsUnit_pow`, `PaperLib.LaurentSeries.sum_coeff_substInvOfIsUnit_pow_mul_coeff_pow`: lower-triangular matrix orthogonality of power-series compositional inversion over any commutative ring.
- `PaperLib.LaurentSeries.laurentPowerMat_eq_factorial_div`, `PaperLib.LaurentSeries.laurentInvPowerMat_eq_factorial_div`, `PaperLib.LaurentSeries.laurentInvPowerMat_eq_laurentPowerMat_substInvOfIsUnit`, `PaperLib.LaurentSeries.sum_laurentPowerMat_mul_laurentInvPowerMat`, `PaperLib.LaurentSeries.sum_laurentInvPowerMat_mul_laurentPowerMat`: factorial-quotient representations and weighted lower-triangular matrix inversion in characteristic zero.
- `PaperLib.LaurentSeries.coeff_neg_zpow_of_eq_X_mul`: reduction of `[X^(-k)] (F^(-n))` for `F = X * F₁` to `[X^(n - k)] (F₁⁻¹)^n`.
- `PaperLib.LaurentSeries.coeff_pow_eq_zero_of_isOdd`, `PaperLib.LaurentSeries.coeff_neg_zpow_eq_zero_of_isOdd`: checkerboard parity vanishing for positive and negative powers of odd series.
- `PaperLib.LaurentSeries.coeff_substInvOfIsUnit_X_mul_one_sub`: Catalan generating-function formula for the compositional inverse of `X * (1 - X)` over `ℚ`.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Gessel 1980](https://doi.org/10.1016/0097-3165(80)90074-6), *A factorization for formal Laurent series and lattice path enumeration*


### Finite Continued Fractions and Legendre's Theorem in $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.Legendre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/Legendre.lean) · 18 public theorems · 2 definitions · 1,027 lines

This module extends `PaperLib.RingTheory.LaurentSeries.ContinuedFraction` and `PaperLib.RingTheory.LaurentSeries.ContinuedFractionAlg` to general (possibly rational) formal Laurent series $\alpha \in K((z^{-1}))$ over an arbitrary field $K$:

1. **Valid partial-quotient indices and continued-fraction length**: `IsCfIndex α n` and `cfLength α : ℕ∞`, characterizing when the $n$-th partial quotient $a_n(\alpha)$ is defined, downward closure, degree lower bound $\deg a_n(\alpha) \ge 1$ at valid positive indices, finitedimensional termination $\alpha = \mathrm{cfConv}\,(a(\alpha))\,L$ when `cfLength α = L`, and irrationality characterization `cfLength α = ⊤ ↔ α ∉ Set.range ratFuncAtInf`.
2. **Remainder decomposition and convergent error identity**: exact Möbius remainder formula linking $\alpha$ to `cfConv (cfPartialQuot α) n` and `cfRem α n`, yielding $|\alpha - p_n/q_n|_2 = (|q_n|_2 \, |q_{n+1}|_2)^{-1}$ whenever `IsCfIndex α (n + 1)`.
3. **Legendre's theorem and best rational approximations**: for any $p, q \in K[z]$ with $q \ne 0$, $|\alpha - p/q|_2 < |q|_2^{-2}$ implies $p/q = p_n(\alpha)/q_n(\alpha)$ for some valid index `IsCfIndex α n`; conversely, prefix agreement with a regular sequence `b` is characterized by $|\alpha - \mathrm{cfConv}\,b\,n|_2 < |q_n(b)|_2^{-2}$.

**Main declarations**

- `LaurentSeries.IsCfIndex`, `LaurentSeries.isCfIndex_zero`, `LaurentSeries.isCfIndex_succ_iff`, `LaurentSeries.IsCfIndex.anti`, `LaurentSeries.one_le_natDegree_cfPartialQuot`, `LaurentSeries.natDegree_cfDen_succ_of_isCfIndex`, `LaurentSeries.cfDen_ne_zero_of_isCfIndex`
- `LaurentSeries.cfLength`, `LaurentSeries.isCfIndex_iff_coe_le_cfLength`, `LaurentSeries.cfConv_cfPartialQuot_of_cfRem_eq_zero`, `LaurentSeries.cfLength_eq_top_iff`, `LaurentSeries.cfLimit_cfPartialQuot_of_cfLength_eq_top`
- `LaurentSeries.infAbs_sub_cfConv_cfPartialQuot`, `LaurentSeries.infFracAbs_mul_ge_of_natDegree_lt`, `LaurentSeries.legendre_cfConv_of_infAbs_sub_lt`, `LaurentSeries.isCfIndex_and_cfPartialQuot_eq_iff`

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Formal Meromorphic Connections, Iwasawa Factorization, and Diagonal Shearing

`PaperLib.RingTheory.LaurentSeries.MeromorphicConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/MeromorphicConnection.lean) · 95 public theorems · 18 definitions · 1,287 lines

Flags: 1 formalization caveat

Formal theory of meromorphic connections on free `ℂ((z))`-modules `Fin r → LaurentSeries ℂ` (canonically isomorphic to `HahnModule ℤ ℂ (Fin r → ℂ)`):

1. **Connections & gauge transformations**: `FormalConnection r`, `nabla K := d + K dz`, Leibniz rule (`nabla_smul`), characterization (`eq_nabla_of_leibniz`), `hahnModuleEquivFun`, and right gauge action `gaugeAct K G = G⁻¹ * K * G + G⁻¹ * matDeriv G` (`gaugeAct_mul`, `nabla_gaugeAct`).
2. **Pole orders & regular singularity**: `IsIntegralSeries` (`ℂ⟦z⟧`, `mem_powerSeries_iff`), `IsLaurentPoly` (`ℂ[z, z⁻¹]`), `polarPart` (`polarCutoffProj ℂ 0`), `PoleOrderLe`, `HasPoleOrderLe`, and `FormalRegularSingular` (`formalRegularSingular_iff_lattice`).
3. **Triangular lattice reduction & Iwasawa factorization**: `diagSingle`, `triangularLatticeReduction`, `triangularLatticeReduction_unique`, and `iwasawa_factorization`.
4. **Diagonal polynomial shearing**: `shearingMatrix r N = diag(z^{N i})` (`hasPoleOrderLe_one_gaugeAct_shearingMatrix`, `formalRegularSingular_of_upperTriangular`).

**Main declarations**

- `LaurentSeries.FormalConnection`, `LaurentSeries.nabla`, `LaurentSeries.gaugeAct`
- `LaurentSeries.IsIntegralSeries`, `LaurentSeries.IsLaurentPoly`, `LaurentSeries.polarPart`, `LaurentSeries.PoleOrderLe`, `LaurentSeries.HasPoleOrderLe`, `LaurentSeries.FormalRegularSingular`
- `LaurentSeries.diagSingle`, `LaurentSeries.triangularLatticeReduction`, `LaurentSeries.triangularLatticeReduction_unique`, `LaurentSeries.iwasawa_factorization`
- `LaurentSeries.shearingMatrix`, `LaurentSeries.hasPoleOrderLe_one_gaugeAct_shearingMatrix`, `LaurentSeries.formalRegularSingular_of_upperTriangular`

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*


### Nilsson-Class Formal Exponential Differential Ring

`PaperLib.RingTheory.LaurentSeries.NilssonExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/NilssonExponential.lean) · 49 public theorems · 19 definitions · 1,122 lines

This module builds the formal Nilsson-exponential differential ring over `NilssonRing` (from `PaperLib.RingTheory.LaurentSeries.NilssonRing`):

1. **Irregular exponential polynomials and `NilssonExpRing`**:
- `IrregPoly := {q : ℚ // q < 0} →₀ ℂ` with Euler derivative `irregPolyEulerDeriv`, `NilssonExpRing := AddMonoidAlgebra NilssonRing IrregPoly`, canonical embeddings `nilssonToExp`, `laurentToExp`, `ratHahnToExp`, exponential basis `expFactor`, shifted operator `shiftedEulerOp`, and derivation `eulerDerivExp`.
2. **Homogeneous Wronskian non-vanishing, ultrametric valuation bounds, residue-valuation identity, and ramification**:
- `wronskian_eulerDerivExp_homog`, `wronskian_eulerDerivExp_homog_ne_zero`, `wronskian_smul_derivation`, `nilssonValReal_shiftedEulerOp_ge`, `nilssonValReal_shiftedEulerOp_iterate_ge`, `nilssonValReal_shiftedWronskian_ge`, and `coeff_zero_eq_of_eulerDerivExp_single_eq_mul`;
- ramification automorphisms `ramifyLexComplex`, `ramifyComplexHahn`, `ramifyNilsson`, `ramifyIrregPoly`, and `ramifyNilssonExp` intertwining `eulerDerivExp` and `LaurentSeries.ramifiedEmbedding` / `LaurentSeries.expand`.

**Main declarations**

- `HahnSeries.IrregPoly`, `HahnSeries.irregPolyEulerDeriv`, `HahnSeries.NilssonExpRing`, `HahnSeries.nilssonToExp`, `HahnSeries.laurentToExp`, `HahnSeries.ratHahnToExp`, `HahnSeries.expFactor`, `HahnSeries.shiftedEulerOp`, `HahnSeries.eulerDerivExp`
- `HahnSeries.wronskian_eulerDerivExp_homog`, `HahnSeries.wronskian_eulerDerivExp_homog_ne_zero`, `HahnSeries.wronskian_smul_derivation`, `HahnSeries.nilssonValReal_shiftedWronskian_ge`, `HahnSeries.coeff_zero_eq_of_eulerDerivExp_single_eq_mul`
- `HahnSeries.ramifyLexComplex`, `HahnSeries.ramifyComplexHahn`, `HahnSeries.ramifyNilsson`, `HahnSeries.ramifyIrregPoly`, `HahnSeries.ramifyNilssonExp`, `HahnSeries.ramifyNilssonExp_eulerDerivExp`, `HahnSeries.ramifyNilssonExp_laurentToExp`, `HahnSeries.ramifyNilssonExp_laurentToExp_expand`

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*


### Nilsson-Class Formal Differential Ring

`PaperLib.RingTheory.LaurentSeries.NilssonRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/NilssonRing.lean) · 68 public theorems · 18 definitions · 957 lines

Flags: 1 formalization caveat

This module develops the formal differential ring of polynomials in a formal logarithm over complex Hahn series with lexicographically ordered complex exponents:

1. **Lexicographic complex exponents and `ComplexHahn`**:
- `LexComplex := LexAddPair ℝ ℝ`, additive equivalences `toLexComplex` / `ofLexComplex` with `ℂ`, strictly monotone embeddings `intToLexComplex : ℤ →+o LexComplex` and `ratToLexComplex : ℚ →+o LexComplex`;
- `ComplexHahn := HahnSeries LexComplex ℂ`, injective embeddings `laurentToComplexHahn` and `ratHahnToComplexHahn`, and the Euler derivation `eulerDerivHahn = t d/dt` with constant field `ℂ`.
2. **Nilsson-class polynomial ring `NilssonRing = Polynomial ComplexHahn`**:
- `eulerDerivNilsson` extending `eulerDerivHahn` with `D(L) = 1` (`L = Polynomial.X`), its localization `fracNilssonEulerDeriv` on `RatFunc ComplexHahn`, and exact constant-field characterizations;
- the `LexComplex`-valued valuation `nilssonLexOrder` and real valuation `nilssonValReal`, multiplicativity, ultrametric bounds, non-decrease under `eulerDerivNilsson`, and the residue-valuation identity `coeff_zero_eq_of_eulerDerivNilsson_eq_mul`.

**Main declarations**

- `HahnSeries.LexComplex`, `HahnSeries.toLexComplex`, `HahnSeries.ofLexComplex`, `HahnSeries.intToLexComplex`, `HahnSeries.ratToLexComplex`
- `HahnSeries.ComplexHahn`, `HahnSeries.laurentToComplexHahn`, `HahnSeries.ratHahnToComplexHahn`, `HahnSeries.eulerDerivHahn`, `HahnSeries.eulerDerivHahn_eq_zero_iff`
- `HahnSeries.NilssonRing`, `HahnSeries.laurentToNilsson`, `HahnSeries.eulerDerivNilsson`, `HahnSeries.fracNilssonEulerDeriv`, `HahnSeries.eulerDerivNilsson_eq_zero_iff`, `HahnSeries.fracNilssonEulerDeriv_eq_zero_iff`
- `HahnSeries.nilssonLexOrder`, `HahnSeries.nilssonValReal`, `HahnSeries.nilssonLexOrder_mul`, `HahnSeries.nilssonValReal_prod`, `HahnSeries.nilssonValReal_sum_ge`, `HahnSeries.nilssonLexOrder_eulerDeriv_ge`, `HahnSeries.coeff_zero_eq_of_eulerDerivNilsson_eq_mul`

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*


### Weierstrass Division, Multiplicative Shifts, and Maximum Modulus on the Open Unit Disc

`PaperLib.RingTheory.LaurentSeries.OpenDiscWeierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/OpenDiscWeierstrass.lean) · 6 public theorems · 0 definitions · 903 lines

This module develops analytic tools for power series on the open unit disc over complete ultrametric normed fields, strictly under standard Lean axioms:

1. `weierstrass_division`: Euclidean-type Weierstrass division with sharp Gauss norm estimate on Tate algebras `PowerSeries.IsRestricted.subring (R := L) r`.
2. `isUnit_onOpenDisc_of_evalAt_ne_zero`: a power series on the open unit disc over an algebraically closed complete ultrametric field with no zeros on the open unit disc is a unit.
3. `shiftedEulerDeriv_affineAlgHom` and `hasSum_coeff_affineAlgHom`: Euler-derivative intertwining and infinite-sum coefficient expansion for the canonical `TauCeti` multiplicative shift `TauCeti.PowerSeries.OnOpenDisc.affineAlgHom ha (by simpa using ha.le)` (`f ↦ f(a (1 + X))`).
4. `isUnit_det_of_eulerDeriv_eq_mul_sub_mul`: invertibility of `det Y` for a fundamental-like matrix `Y` with `Y(0) = 1` solving `X Y' = A Y - Y A(0)` with nilpotent `A(0)`.
5. `norm_le_of_forall_evalAt_le`: the maximum-modulus bound on the Gauss norm of a `DiscAnalyticElement L L` from pointwise bounds on the punctured open unit disc.

**Public declarations** (extracted from source; the module docstring lists none)

`weierstrass_division`, `isUnit_onOpenDisc_of_evalAt_ne_zero`, `shiftedEulerDeriv_affineAlgHom`, `hasSum_coeff_affineAlgHom`, `isUnit_det_of_eulerDeriv_eq_mul_sub_mul`, `norm_le_of_forall_evalAt_le`

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1), *Fonctions et éléments algébriques*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Univariate Residues, Iterated Laurent Series, and Parshin Constant-Term Theory

`PaperLib.RingTheory.LaurentSeries.ParshinResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ParshinResidue.lean) · 97 public theorems · 27 definitions · 1,280 lines

Theory of constant terms and Cauchy residues on `R⸨X⸩` and `IteratedLaurentRing R n = R((x₁))⋯((xₙ))`: coordinate invariance, univariate polynomial Laurent units, preconnected-spectrum lifting, iterated constant terms/residues with explicit order-dependence examples, Parshin admissibility `IsAdmissibleMvPoly` (with `ZMod 6` counterexample), and binomial/Parshin cell identities.

**Public declarations** (extracted from source; the module docstring lists none)

`constTerm`, `constTerm_def`, `residue`, `residue_def`, `constTerm_zero`, `residue_zero`, `constTerm_single`, `residue_single`, `constTerm_add`, `residue_add`, `constTerm_one`, `residue_one`, `constTerm_neg`, `residue_neg`, `constTerm_sub`, `residue_sub`, `constTerm_smul`, `residue_smul`, `constTerm_C`, `residue_C`, `constTerm_ofPowerSeries`, `residue_ofPowerSeries`, `constTerm_C_mul`, `residue_derivative`, `constTerm_eq_residue_mul`, `coeff_eq_residue_mul`, `isUnit_coe_polynomial_of_isUnit_coeff_of_forall_lt_isNilpotent`, `isUnit_coe_polynomial_iff`, `divXPow`, `coeff_divXPow`, `X_pow_natTrailingDegree_mul_divXPow`, `isUnit_coe_polynomial_X_pow_mul`, `isUnit_coe_polynomial_of_ne_zero`, `isIdempotentElem_eq_zero_or_one`, `constantCoeff_linearSubst`, `constantCoeff_subst_of_zero`, `iteratedLaurentPair`, `IteratedLaurentRing`, `iteratedC`, `iteratedVarUnit` …

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Parshin 1976](https://doi.org/10.1070/im1976v010n04abeh001810), *On the arithmetic of two-dimensional schemes. I. Distributions and residues*; [Yekutieli 1992](https://openalex.org/W586361941), *An explicit construction of the Grothendieck residue complex*; [Aparicio Monforte & Kauers 2013](https://doi.org/10.1016/j.exmath.2013.01.004), *Formal Laurent series in several variables*


### Periodic Continued Fractions, Infinite Series, and Frobenius Linearity in $K((z^{-1}))$

`PaperLib.RingTheory.LaurentSeries.PeriodicContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/PeriodicContinuedFraction.lean) · 22 public theorems · 1 definitions · 770 lines

This module develops periodic continued fractions, valuation-topology infinite sums, and characteristic-$p$ Frobenius linearity over formal Laurent series at infinity $K((z^{-1}))$ under standard Lean axioms:

1. **Continuant-matrix bridges and characteristic-$2$ palindrome symmetry**: identification of `cfStepMat`, `cfMat`, `cfNum`, and `cfDen` with `GenContFract.simpStepMatrix`, `GenContFract.continuantMatrix`, and `GenContFract.continuant`, together with the characteristic-$2$ palindromic transfer-matrix formula `cfMat_palindrome_step_charTwo`.
2. **Convergence, infinite sums, and Frobenius linearity**: valuation convergence `cfConv a → cfLimit a`, leading order and nonvanishing of `cfLimit a` when $a_0 \ne 0$, convergence of partial sums to `HasSum`, Frobenius $p$-th power preservation on `HasSum` and iterated $2^i$-th power preservation on `tsum` in characteristic $2$, power-series `HasSum` representations, and geometric series `(1 - X^d)⁻¹`.
3. **Möbius shifts and quadraticity of periodic continued fractions**: exact Möbius transformation `cfLimit_eq_mobius_shift`, the quadratic relation for purely periodic continued fractions, and degree-$2$ algebraic equations over $K[z]$ for all purely and eventually periodic continued fractions (`isQuadratic_cfLimit_of_purelyPeriodic`, `isQuadratic_cfLimit_of_eventuallyPeriodic`).
4. **Concrete periodic witnesses**: purely periodic $[z; z, z, \dots]$ over any field $K$, eventually periodic `cfSeqZModTwoX` over $\mathbb{F}_2$, and eventually periodic $[0; z, z^2, z, z^2, \dots]$ (`cfSeqAltXSq`) over any field $K$.

**Main definitions**

- `LaurentSeries.cfSeqAltXSq`: alternating $[0; z, z^2, z, z^2, \dots]$ partial-quotient sequence over any semiring.

**Main results**

- `LaurentSeries.cfStepMat_eq_simpStepMatrix`, `LaurentSeries.cfMat_eq_continuantMatrix`, `LaurentSeries.cfNum_eq_continuant`, `LaurentSeries.cfDen_eq_continuant`, `LaurentSeries.cfMat_palindrome_step_charTwo`
- `LaurentSeries.tendsto_cfConv_cfLimit`, `LaurentSeries.order_cfLimit`, `LaurentSeries.cfLimit_ne_zero`, `LaurentSeries.tendsto_inv_cfConv_inv_cfLimit`, `LaurentSeries.hasSum_of_tendsto_partialSum`, `LaurentSeries.hasSum_pow_char`, `LaurentSeries.tsum_pow_two_pow`, `LaurentSeries.hasSum_single_ofPowerSeries`, `LaurentSeries.hasSum_geom_single_pow`
- `LaurentSeries.cfLimit_eq_mobius_shift`, `LaurentSeries.cfLimit_quadratic_eq_of_purelyPeriodic`, `LaurentSeries.isQuadratic_cfLimit_of_purelyPeriodic`, `LaurentSeries.isQuadratic_cfLimit_of_eventuallyPeriodic`
- `LaurentSeries.isQuadratic_cfLimit_const_X`, `LaurentSeries.isQuadratic_cfLimit_zmodTwo_X`, `LaurentSeries.isQuadratic_cfLimit_altXSq`

**Sources**: [Bultheel 1987](https://doi.org/10.1007/978-3-0348-9306-0), *Laurent Series and their Padé Approximations*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Schmidt 2000](https://doi.org/10.4064/aa-95-2-139-166), *On continued fractions and diophantine approximation in power series fields*; [Larcher & Niederreiter 1995](https://doi.org/10.1090/s0002-9947-1995-1290724-1), *Generalized (t, s)-sequences, Kronecker-type sequences, and Diophantine approximations of formal Laurent series*


### Polar–Holomorphic Decomposition, Weight $-1$ Rota–Baxter Operators, and Residue Duality

`PaperLib.RingTheory.LaurentSeries.PolarDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/PolarDecomposition.lean) · 147 public theorems · 23 definitions · 1,208 lines

Additive, multiplicative, Rota–Baxter, and residue-duality structure of formal Laurent series at integer exponent cutoffs $a \in \mathbb{Z}$ and at the origin $a = 0$:

1. **Cutoff projections**: $\pi_{< a}$ (`polarCutoffProj`) and $\pi_{\ge a}$ (`tailCutoffProj`) are orthogonal complementary $R$-linear idempotents splitting $V((X)) = P_a(V) \oplus U_a(V)$, with finite support in $[\mathrm{ord}(f), a)$.
2. **Mittag-Leffler quotients**: `toPowerSeriesLinearMap`, `polarToPolyLinearMap`, and `polyToPolarLinearMap` yield $R((X)) / U_0(R) \simeq_R R((X))_- \simeq_R R[Y]$ and $R((X)) \simeq_R R[Y] \times R\llbracket X \rrbracket$.
3. **Weight $-1$ Rota–Baxter and Yang–Baxter structure**: $R((X))_- \cdot R((X))_- \subseteq P_{-1}(R) \subseteq R((X))_-$, $U_0(R) \simeq_{\text{$R$-alg}} R\llbracket X \rrbracket$, `polarProj` and `integralProj` are weight-$-1$ Rota–Baxter operators, and `polarYangBaxter` satisfies involutive modified Yang–Baxter identities.
4. **Lagrangian residue duality**: $(R((X))_-)^\perp = R((X))_-$, $(U_0(R))^\perp = U_0(R)$, and $R\llbracket X \rrbracket \simeq_R \mathrm{Hom}_R(R((X))_-, R) \simeq_R \mathrm{Hom}_R(R[Y], R)$.

**Main declarations**

- `polarCutoffProj`, `tailCutoffProj`, `polarCutoffSubmodule`, `polarProj`, `integralProj`, `polarSubmodule`
- `toPowerSeriesLinearMap`, `polarToPolyLinearMap`, `polyToPolarLinearMap`, `polarSubmoduleLinearEquivPoly`, `quotientLatticeZeroLinearEquivPolar`, `quotientLatticeZeroLinearEquivPoly`, `decompLinearEquiv`
- `polarNonUnitalSubsemiring`, `polarNonUnitalSubalgebra`, `polarNonUnitalSubring`, `latticeZeroSubalgebra`, `latticeZeroAlgEquivPowerSeries`
- `isRotaBaxterOperator_polarProj`, `polarRotaBaxterOperator`, `isRotaBaxterOperator_integralProj`, `integralRotaBaxterOperator`, `polarYangBaxter`, `isModifiedYangBaxter_polarYangBaxter`
- `residueForm_orthogonal_polarSubmodule`, `residueForm_orthogonal_lattice_zero`, `powerSeriesEquivDualPolar`, `powerSeriesEquivDualPoly`

**Sources**: [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*


### $q$-Adic Norm on Formal Laurent Series and Finite-Rank Free Modules

`PaperLib.RingTheory.LaurentSeries.QAdicNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/QAdicNorm.lean) · 99 public theorems · 8 definitions · 1,024 lines

This module develops the non-Archimedean $q$-adic norm (normalized by $\|q\|_q = 2^{-1}$ for $q = \mathrm{single}\;1\;1$) on `LaurentSeries R` over an arbitrary semiring or ring `R`, the supremum norm on finite-rank free modules `ι → LaurentSeries R`, $q$-adic convergence and Cauchy sequences, basis-independent operator bounds for linear and bilinear maps, and concrete examples over `LaurentSeries ℤ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `LaurentSeries.adicNNNorm`, `LaurentSeries.adicNorm`: `NNReal`- and `ℝ`-valued $q$-adic norms on `LaurentSeries R`, sending `0` to `0` and order `n` to `2 ^ (-n)`.
- `LaurentSeries.supNNNorm`, `LaurentSeries.supNorm`: `NNReal`- and `ℝ`-valued coordinatewise supremum norms on `ι → LaurentSeries R` for finite `ι`.
- `LaurentSeries.AdicTendsto`, `LaurentSeries.AdicCauchy`: $q$-adic convergence and Cauchy predicates on `ι → LaurentSeries R`.
- `LaurentSeries.linearMapBound`, `LaurentSeries.bilinearMulBound`: basis-entry supremum operator bounds for `LaurentSeries R`-linear and bilinear maps between finite-rank free modules.

**Main results**

- `LaurentSeries.adicNorm_le_iff_orderTop`, `LaurentSeries.adicNorm_lt_iff_orderTop`, `LaurentSeries.adicNorm_le_zpow_iff`, `LaurentSeries.adicNorm_lt_zpow_iff`, `LaurentSeries.adicNorm_le_zpow_iff_coeff_eq_zero`: order-top and coefficient-vanishing characterizations of `adicNorm`.
- `LaurentSeries.adicNNNorm_add_le`, `LaurentSeries.adicNorm_add_le`, `LaurentSeries.adicNorm_add_eq_of_lt`, `LaurentSeries.adicNNNorm_sum_le`, `LaurentSeries.adicNNNorm_mul_le`, `LaurentSeries.adicNNNorm_mul`, `LaurentSeries.adicNorm_pow_le`, `LaurentSeries.adicNorm_pow`: ultrametric inequalities, isosceles principle, and submultiplicativity / multiplicativity.
- `LaurentSeries.tendsto_adicNorm_zpow_atTop`, `LaurentSeries.tendsto_adicNorm_pow_of_lt_one`: $q$-adic power contraction.
- `LaurentSeries.adicTendsto_iff_forall`, `LaurentSeries.adicCauchy_iff_forall`, `LaurentSeries.adicTendsto_unique`, `LaurentSeries.AdicTendsto.adicCauchy`, `LaurentSeries.AdicCauchy.bounded`: coordinatewise characterizations, uniqueness of limits, algebraic closure, and boundedness of Cauchy sequences.
- `LaurentSeries.supNorm_linearMap_le`, `LaurentSeries.linearEquiv_supNorm_equiv`, `LaurentSeries.adicTendsto_linearEquiv_iff`, `LaurentSeries.supNorm_mul_le_of_bilinear`, `LaurentSeries.supNorm_bilinear_sub_le`, `LaurentSeries.AdicTendsto.bilinear`, `LaurentSeries.AdicCauchy.bilinear`: operator bounds, basis-change invariance, and preservation of $q$-adic convergence and Cauchy sequences under linear and bilinear maps.
- `LaurentSeries.adicNorm_q_int`, `LaurentSeries.adicNorm_q_add_qInv_int`: concrete evaluations over `LaurentSeries ℤ`.

**Sources**: [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Aparicio Monforte & Kauers 2013](https://doi.org/10.1016/j.exmath.2013.01.004), *Formal Laurent series in several variables*


### Ring-Level Coordinate Substitutions and Nilpotent Taylor Shifts on Formal Laurent Series

`PaperLib.RingTheory.LaurentSeries.RingSubstitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/RingSubstitution.lean) · 58 public theorems · 7 definitions · 911 lines

Over a commutative ring `R`, `R⸨X⸩` is the localization of `R⟦X⟧` at powers of `X` (`LaurentSeries.of_powerSeries_localization`). For any `φ : R⟦X⟧` with `PowerSeries.HasSubst φ` and `IsUnit (φ : R⸨X⸩)`, localization extends `PowerSeries.substAlgHom` uniquely to `LaurentSeries.ringSubstAlgHom : R⸨X⸩ →ₐ[R] R⸨X⸩`. Formal coordinates `TauCeti.FormalCoordinate R` induce the injective anti-homomorphism `laurentSubstAlgEquivHom` satisfying the chain rule, `dlog` covariance, and unconditional residue and `residuePairing` invariance. Using the Chu–Vandermonde Leibniz rule `LaurentSeries.hasseDeriv_mul`, we construct nilpotent Taylor shifts `LaurentSeries.taylorShift`, identify them with substitution at `X + c`, and bundle the injective homomorphism `LaurentSeries.nilradicalTaylorShiftHom`.

**Main declarations**

- `LaurentSeries.ringSubstAlgHom`, `LaurentSeries.derivative_ringSubstAlgHom`: localization substitution on `R⸨X⸩` and its formal chain rule.
- `TauCeti.FormalCoordinate.laurentSubstAlgEquiv`, `TauCeti.FormalCoordinate.laurentSubstAlgEquivHom`, `TauCeti.FormalCoordinate.coeff_neg_one_laurentSubstAlgEquiv_mul_derivative`, `TauCeti.FormalCoordinate.residuePairing_laurentSubstAlgEquiv`: formal coordinate automorphisms and characteristic-free residue invariance.
- `LaurentSeries.taylorShift`, `LaurentSeries.taylorShiftAlgHom`, `LaurentSeries.taylorShiftAlgEquiv`, `LaurentSeries.nilradicalTaylorShiftHom`: nilpotent Taylor-shift automorphisms.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Contou-Carrère 2013](https://doi.org/10.4171/rsmup/130-1), *Jacobienne locale d'une courbe formelle relative*


### Topological and Analytic Residue Duality on the Robba Ring

`PaperLib.RingTheory.LaurentSeries.RobbaRing.AnalyticDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/RobbaRing/AnalyticDuality.lean) · 20 public theorems · 11 definitions · 591 lines

Continuous `StrongDual K` linear equivalences induced by the untwisted coefficient pairing `laurentCoeffPairing` and the analytic residue pairing `resPairing` between `openDiscZeroConstSubmodule K`, `negPartSubmodule K`, and `zeroConstSubmodule K` over a complete ultrametric nontrivially normed field `K` satisfying `HasPolyInvNatGrowth K`, together with concrete `ℚ_[p]` witnesses.

**Main declarations**

- `LaurentSeries.RobbaRing.summable_norm_laurentCoeffPairing`, `LaurentSeries.RobbaRing.laurentCoeffPairing`, `LaurentSeries.RobbaRing.norm_laurentCoeffPairing_le`, `LaurentSeries.RobbaRing.negPartEquivStrongDualOpenDiscZeroConstUntwisted`, `LaurentSeries.RobbaRing.openDiscZeroConstEquivStrongDualNegPartUntwisted`.
- `LaurentSeries.RobbaRing.resPairing_ofOnOpenDisc_negPart_eq_laurentCoeffPairing`, `LaurentSeries.RobbaRing.continuous_negPart_weight_map`, `LaurentSeries.RobbaRing.logDerivNegPartContinuousEquiv`, `LaurentSeries.RobbaRing.negPartEquivStrongDualOpenDiscZeroConst`, `LaurentSeries.RobbaRing.openDiscZeroConstEquivStrongDualNegPart`, `LaurentSeries.RobbaRing.zeroConstEquivStrongDual`, `LaurentSeries.RobbaRing.resPairing_strongDual_padic_witness`, `LaurentSeries.RobbaRing.negPartEquivStrongDual_padic_witness`.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Crew 1998](https://doi.org/10.1016/s0012-9593(99)80001-9), *Finiteness theorems for the cohomology of an overconvergent isocrystal on a curve*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Analytic Annulus Rings and the Robba Ring

`PaperLib.RingTheory.LaurentSeries.RobbaRing.Annulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/RobbaRing/Annulus.lean) · 85 public theorems · 23 definitions · 1,026 lines

This module develops analytic Laurent series converging on open annuli `max 0 r < |T| < R` and the Robba ring `RobbaRing K = ⋃_{0 ≤ r < 1} O(A_{r, 1})` over a normed field `K` (with Cauchy convolution ring and algebra structures over complete normed fields). It also establishes the canonical direct-sum decompositions separating the open-unit-disc part, the strictly negative-degree part, and the constant term.

**Main declarations**

- `PowerSeries.OnOpenDisc.instAlgebra`: `K`-algebra structure on `PowerSeries.OnOpenDisc.subring K R`.
- `LaurentSeries.IsOnAnnulus`, `LaurentSeries.AnnulusRing`: open-annulus analyticity and the commutative `K`-algebra `AnnulusRing K r R` (`monomial`, `T`, `TInv`, `isUnit_T`, `restrict`, `ofOnOpenDisc`).
- `LaurentSeries.IsRobba`, `LaurentSeries.RobbaRing`: the Robba ring `⋃_{0 ≤ r < 1} O(A_{r, 1})` (`monomial`, `T`, `TInv`, `isUnit_T`, `ofAnnulus`, `ofOnOpenDisc`, `negPartSubmodule`, `zeroConstSubmodule`, `openDiscZeroConstSubmodule`, `openDiscPart`, `negPart`, `decompOpenDiscEquiv`, `decompConstEquiv`, `zeroConstDecompEquiv`).

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Crew 1998](https://doi.org/10.1016/s0012-9593(99)80001-9), *Finiteness theorems for the cohomology of an overconvergent isocrystal on a curve*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Derivations, Frobenius, Left Inverse `ψ`, and Analytic Residue Pairings on the Robba Ring

`PaperLib.RingTheory.LaurentSeries.RobbaRing.Residue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/RobbaRing/Residue.lean) · 78 public theorems · 11 definitions · 923 lines

Flags: 1 formalization caveat

This module develops the differential, Frobenius, and residue-pairing structures on analytic annulus rings `AnnulusRing K r R` and the Robba ring `RobbaRing K`:

- The ordinary derivation `deriv` (`d/dT`) and the logarithmic derivation `logDeriv` (`T d/dT`), together with `res_deriv_eq_zero`, the characteristic-zero logarithmic antiderivative `logAntideriv`, and the automorphisms `logDerivZeroConstEquiv` and `logDerivNegPartEquiv`.
- The `q`-th power Frobenius endomorphism `frobenius q hq` (`T ↦ T ^ q`) and its canonical `K`-linear left inverse `psi q hq` (`ψ_q(∑ aₙ Tⁿ) = ∑ a_{qn} Tⁿ`), with `psi_frobenius`, `frobenius_injective`, `logDeriv_frobenius`, and `resPairing_frobenius`.
- The residue functional `res` (`f ↦ f.coeff (-1)`) and the alternating analytic residue pairing `resPairing` (`(f, g) ↦ res(f · dg) = [T^0](f · T g')`), its `ℤ`-indexed series expansion, skew-symmetry, isotropy of `ofOnOpenDisc` and `negPartSubmodule`, and algebraic separation (nondegeneracy) in characteristic zero.
- Concrete `ℚ_[p]` inverse-integer norm bounds and positive/negative non-vacuity witnesses.

**Main declarations**

- `LaurentSeries.AnnulusRing.logDeriv`, `LaurentSeries.AnnulusRing.logDeriv_mul`, `LaurentSeries.AnnulusRing.ker_logDeriv_eq_range_algebraMap`, `LaurentSeries.AnnulusRing.resPairing`, `LaurentSeries.AnnulusRing.resPairing_skew`.
- `LaurentSeries.RobbaRing.deriv`, `LaurentSeries.RobbaRing.deriv_mul`, `LaurentSeries.RobbaRing.res`, `LaurentSeries.RobbaRing.res_deriv_eq_zero`.
- `LaurentSeries.RobbaRing.logDeriv`, `LaurentSeries.RobbaRing.logDeriv_mul`, `LaurentSeries.RobbaRing.ker_logDeriv_eq_range_algebraMap`, `LaurentSeries.RobbaRing.logAntideriv`, `LaurentSeries.RobbaRing.logDerivZeroConstEquiv`, `LaurentSeries.RobbaRing.logDerivNegPartEquiv`.
- `LaurentSeries.RobbaRing.frobenius`, `LaurentSeries.RobbaRing.psi`, `LaurentSeries.RobbaRing.psi_frobenius`, `LaurentSeries.RobbaRing.frobenius_injective`, `LaurentSeries.RobbaRing.frobenius_mem_range_ofOnOpenDisc`, `LaurentSeries.RobbaRing.logDeriv_frobenius`.
- `LaurentSeries.RobbaRing.resPairing`, `LaurentSeries.RobbaRing.resPairing_eq_res_mul_deriv`, `LaurentSeries.RobbaRing.resPairing_eq_tsum`, `LaurentSeries.RobbaRing.resPairing_skew`, `LaurentSeries.RobbaRing.resPairing_ofOnOpenDisc_eq_zero`, `LaurentSeries.RobbaRing.resPairing_negPart_eq_zero`, `LaurentSeries.RobbaRing.resPairing_frobenius`, `LaurentSeries.RobbaRing.resPairing_zeroConst_left_nondegenerate`, `LaurentSeries.RobbaRing.resPairing_negPart_openDisc_left_nondegenerate`.
- `LaurentSeries.padic_norm_inv_natCast_le`, `LaurentSeries.norm_inv_natCast_le_of_normedAlgebra_padic`, `LaurentSeries.RobbaRing.resPairing_TInv_T_padic`, `LaurentSeries.RobbaRing.logDeriv_frobenius_T_padic`, `LaurentSeries.RobbaRing.logDerivZeroConstEquiv_padic_T`, `LaurentSeries.RobbaRing.TInv_not_mem_range_ofOnOpenDisc_padic`, `LaurentSeries.exists_not_isRobba_padic`.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Crew 1998](https://doi.org/10.1016/s0012-9593(99)80001-9), *Finiteness theorems for the cohomology of an overconvergent isocrystal on a curve*


### Locally Convex Topologies on the Robba Ring

`PaperLib.RingTheory.LaurentSeries.RobbaRing.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/RobbaRing/Topology.lean) · 50 public theorems · 13 definitions · 952 lines

This module equips `openDiscZeroConstSubmodule K`, `negPartSubmodule K`, and `zeroConstSubmodule K` over an ultrametric normed field `K` with their canonical locally convex topologies, and introduces the polynomial inverse-integer growth class `HasPolyInvNatGrowth K`:

1. **Polynomial inverse-integer growth `HasPolyInvNatGrowth K`**: states `∃ C > 0, ∃ k : ℕ, ∀ n : ℕ, 1 ≤ n → (n : K) ≠ 0 ∧ ‖(n : K)⁻¹‖ ≤ C * (n : ℝ) ^ k`, with instances for `ℚ_[p]` and every `[NormedSpace ℚ_[p] K]` field, plus negative witness in prime characteristic.
2. **Step radii `stepRadius m = 1 - 1 / (m + 2)`**: monotone cofinal sequence in `(0, 1)`.
3. **Gauss-seminorm Fréchet topology on `openDiscZeroConstSubmodule K`**: generated by the monotone sequence of ultrametric Gauss seminorms `openDiscGaussSeminorm K m f = ⨆ n : ℕ, ‖coeff n f‖ * (stepRadius m) ^ n`, with partial-sum convergence `tendsto_openDiscPartialSum` and single-seminorm continuity bounds.
4. **Annulus inductive-limit topology on `negPartSubmodule K`**: generated by all ultrametric seminorms on `negPartSubmodule K` whose restriction to every step normed space `NegPartStep K m` is continuous, with partial-sum convergence `NegPartStep.tendsto_partialSum` and universal continuity characterizations `continuous_linearMap_negPart_iff` and `continuous_linearMap_negPart_iff_step_bound`.
5. **Product locally convex topology on `zeroConstSubmodule K`**: induced along `zeroConstDecompEquiv : zeroConstSubmodule K ≃ₗ[K] openDiscZeroConstSubmodule K × negPartSubmodule K`.

**Main declarations**

- `LaurentSeries.HasPolyInvNatGrowth`, `LaurentSeries.hasPolyInvNatGrowth_iff`, `LaurentSeries.HasPolyInvNatGrowth.charZero`, `LaurentSeries.instHasPolyInvNatGrowthPadic`, `LaurentSeries.HasPolyInvNatGrowth.ofNormedSpacePadic`, `LaurentSeries.not_hasPolyInvNatGrowth_of_charP`.
- `LaurentSeries.RobbaRing.stepRadius`, `LaurentSeries.RobbaRing.openDiscMonomial`, `LaurentSeries.RobbaRing.openDiscGaussSeminorm`, `LaurentSeries.RobbaRing.instTopologicalSpaceOpenDiscZeroConst`, `LaurentSeries.RobbaRing.withSeminorms_openDiscZeroConst`, `LaurentSeries.RobbaRing.openDiscPartialSum`, `LaurentSeries.RobbaRing.tendsto_openDiscPartialSum`, `LaurentSeries.RobbaRing.exists_bound_of_continuous_openDiscZeroConst`.
- `LaurentSeries.RobbaRing.NegPartStep`, `LaurentSeries.RobbaRing.negPartMonomial`, `LaurentSeries.RobbaRing.negPartInductiveSeminorms`, `LaurentSeries.RobbaRing.instTopologicalSpaceNegPart`, `LaurentSeries.RobbaRing.withSeminorms_negPart`, `LaurentSeries.RobbaRing.continuous_linearMap_negPart_iff`, `LaurentSeries.RobbaRing.continuous_linearMap_negPart_iff_step_bound`, `LaurentSeries.RobbaRing.instTopologicalSpaceZeroConst`, `LaurentSeries.RobbaRing.zeroConstDecompContinuousEquiv`.

**Sources**: [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922), *p-adic Differential Equations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Crew 1998](https://doi.org/10.1016/s0012-9593(99)80001-9), *Finiteness theorems for the cohomology of an overconvergent isocrystal on a curve*; [Dwork & Robba 1980](https://doi.org/10.1090/s0002-9947-1980-0567097-1), *Effective p-adic bounds for solutions of homogeneous linear differential equations*


### Commensurable Subspaces, Tate Lattices, and the Algebraic Sato Grassmannian

`PaperLib.RingTheory.LaurentSeries.SatoGrassmannian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/SatoGrassmannian/Basic.lean) · 33 public theorems · 10 definitions · 547 lines

Over a field $K$, the shifted valuation lattices $U_a = X^a K\llbracket X \rrbracket$ ($a \in \mathbb{Z}$) form a decreasing chain of open bounded $K$-subspaces of $K((X))$ with finite-dimensional quotients $U_a / U_b \simeq_K K^{b - a}$ ($a \le b$). This module establishes the core definitions, topological characterizations, and Chasles cocycle law for the algebraic Sato Grassmannian $\mathrm{Gr}(K)$:

1. **Commensurable subspaces and relative virtual dimension**: `IsCommensurable`, equivalence relation laws (`isCommensurable_refl`, `IsCommensurable.symm`, `IsCommensurable.trans`, `equivalence_isCommensurable`), `relDim`, and the Chasles cocycle law `IsCommensurable.relDim_add_relDim`.
2. **Tate lattices, `SatoGrassmannian`, and `mayaSet`**: `IsSatoSubspace`, bundled `SatoGrassmannian K` with `SetLike`, `ofLattice`, `basePoint`, `Inhabited`, `Nontrivial`, virtual dimension `SatoGrassmannian.index`, and the order-profile Maya set `mayaSet`.
3. **Open-commensurable characterizations and cocycle laws**: `isOpen_submodule_iff_exists_lattice_le`, `isSatoSubspace_iff_exists_lattice_le_and_finiteDimensional`, `isSatoSubspace_iff_exists_lattice_le_and_isCommensurable`, `isSatoSubspace_iff_isOpen_and_isCommensurable`, mutual commensurability on `SatoGrassmannian K`, `SatoGrassmannian.relDim_cocycle`, and `SatoGrassmannian.relDim_eq_index_sub_index`.

**Main declarations**

- `LaurentSeries.IsCommensurable`, `LaurentSeries.equivalence_isCommensurable`, `LaurentSeries.relDim`, `LaurentSeries.IsCommensurable.relDim_add_relDim`
- `LaurentSeries.IsSatoSubspace`, `LaurentSeries.SatoGrassmannian`, `LaurentSeries.SatoGrassmannian.ofLattice`, `LaurentSeries.SatoGrassmannian.basePoint`, `LaurentSeries.SatoGrassmannian.index`, `LaurentSeries.mayaSet`
- `LaurentSeries.isOpen_submodule_iff_exists_lattice_le`, `LaurentSeries.isSatoSubspace_iff_exists_lattice_le_and_finiteDimensional`, `LaurentSeries.isSatoSubspace_iff_exists_lattice_le_and_isCommensurable`, `LaurentSeries.isSatoSubspace_iff_isOpen_and_isCommensurable`, `LaurentSeries.SatoGrassmannian.isCommensurable`, `LaurentSeries.SatoGrassmannian.relDim_cocycle`, `LaurentSeries.SatoGrassmannian.relDim_eq_index_sub_index`

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


### Fermionic Fock Space, Maya States, and Boson–Fermion Rim-Hook Action

`PaperLib.RingTheory.LaurentSeries.SatoGrassmannian.FermionFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/SatoGrassmannian/FermionFock.lean) · 96 public theorems · 21 definitions · 1,487 lines

This module develops the combinatorial Maya-state realization of the semi-infinite wedge (fermionic Fock) space over a commutative ring, the charge-zero bijection with Young diagrams and rim hooks, the canonical anticommutation relations (CAR), normal-ordered fermionic current modes, the Murnaghan–Nakayama rim-hook action identity, and the Heisenberg commutator relations.

**Main declarations**

- `LaurentSeries.MayaState`, `LaurentSeries.mayaBound`, `LaurentSeries.mayaOccWindow`
- `LaurentSeries.mayaOfYoungDiagram`, `LaurentSeries.youngDiagramOfChargeZeroMaya`, `LaurentSeries.youngDiagramEquivChargeZeroMaya`
- `LaurentSeries.mayaOfYoungDiagram_of_isRimHook`, `LaurentSeries.exists_isRimHook_of_maya_hop`, `LaurentSeries.rimHookMayaHopEquiv`, `LaurentSeries.rimHookMayaHopEquiv_fermion_sign`
- `LaurentSeries.FermionFock`, `LaurentSeries.fermBasis`, `LaurentSeries.fermVacuum`, `LaurentSeries.fermCreate`, `LaurentSeries.fermAnnih`
- `LaurentSeries.fermCreate_mul_fermCreate_add`, `LaurentSeries.fermCreate_sq`, `LaurentSeries.fermAnnih_mul_fermAnnih_add`, `LaurentSeries.fermAnnih_sq`, `LaurentSeries.fermCreate_mul_fermAnnih_add`
- `LaurentSeries.fermNormalPair`, `LaurentSeries.fermJ`, `LaurentSeries.fermJ_neg_mayaOfYoungDiagram`, `LaurentSeries.lie_fermJ`

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*


### Virtual-Dimension Formulas, Multiplication Shifts, and Residue Orthogonality on `Gr(K)`

`PaperLib.RingTheory.LaurentSeries.SatoGrassmannian.Index` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/SatoGrassmannian/Index.lean) · 24 public theorems · 5 definitions · 561 lines

Over a field $K$, this module establishes the lattice-quotient and Fredholm index formulas, the Laurent multiplication shift action, and the involutive residue-form orthogonal complement on the algebraic Sato Grassmannian `SatoGrassmannian K`:

1. **Lattice-quotient and Fredholm index formulas**: `SatoGrassmannian.index_ofLattice`, `SatoGrassmannian.index_basePoint`, `SatoGrassmannian.finiteDimensional_quotient_lattice`, `SatoGrassmannian.index_eq_finrank_quotient_sub`, `SatoGrassmannian.finiteDimensional_inf_polarSubmodule`, `SatoGrassmannian.finiteDimensional_quotient_map_integralProj`, and `SatoGrassmannian.index_eq_fredholm_integralProj`.
2. **Laurent multiplication shift**: `IsSatoSubspace.map_mulLeft`, `SatoGrassmannian.mulShift`, functoriality (`SatoGrassmannian.mulShift_one`, `SatoGrassmannian.mulShift_mul`), and `SatoGrassmannian.index_mulShift`.
3. **Residue-form orthogonality**: `IsSatoSubspace.orthogonal`, `SatoGrassmannian.orthogonal`, `SatoGrassmannian.index_orthogonal`, `SatoGrassmannian.orthogonal_orthogonal`, and the bundled involution `SatoGrassmannian.orthogonalEquiv`.

**Main declarations**

- `LaurentSeries.SatoGrassmannian.index_ofLattice`, `LaurentSeries.SatoGrassmannian.index_basePoint`, `LaurentSeries.SatoGrassmannian.finiteDimensional_quotient_lattice`, `LaurentSeries.SatoGrassmannian.index_eq_finrank_quotient_sub`, `LaurentSeries.SatoGrassmannian.finiteDimensional_inf_polarSubmodule`, `LaurentSeries.SatoGrassmannian.finiteDimensional_quotient_map_integralProj`, `LaurentSeries.SatoGrassmannian.index_eq_fredholm_integralProj`
- `LaurentSeries.IsSatoSubspace.map_mulLeft`, `LaurentSeries.SatoGrassmannian.mulShift`, `LaurentSeries.SatoGrassmannian.index_mulShift`
- `LaurentSeries.IsSatoSubspace.orthogonal`, `LaurentSeries.SatoGrassmannian.orthogonal`, `LaurentSeries.SatoGrassmannian.index_orthogonal`, `LaurentSeries.SatoGrassmannian.orthogonal_orthogonal`, `LaurentSeries.SatoGrassmannian.orthogonalEquiv`

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


### Maya Combinatorics and Rational Witnesses on the Sato Grassmannian

`PaperLib.RingTheory.LaurentSeries.SatoGrassmannian.Maya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/SatoGrassmannian/Maya.lean) · 13 public theorems · 1 definitions · 452 lines

Over a field $K$, the order-profile Maya set $\mathcal{M}(W) = \{\mathrm{ord}_{\mathbb{Z}}(w) \mid w \in W \setminus \{0\}\}$ encodes the filtration quotients and virtual dimension of every point $W \in \mathrm{Gr}(K)$. This module establishes Maya-diagram combinatorics and explicit rational non-vacuity and non-lattice witnesses, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `LaurentSeries.ratNonLatticeSatoWitness`: explicit index-zero non-lattice Sato subspace $\mathbb{Q} \cdot X^{-2} \oplus U_1(\mathbb{Q}) \in \mathrm{Gr}(\mathbb{Q})$.

**Main results**

- **Order-profile Maya combinatorics**: `LaurentSeries.SatoGrassmannian.Ici_subset_mayaSet`, `LaurentSeries.SatoGrassmannian.disjoint_mayaSet_Iio`, `LaurentSeries.SatoGrassmannian.finrank_quotient_eq_natCard_mayaSet_Ico`, `LaurentSeries.SatoGrassmannian.finite_mayaSet_inter_Iio_zero`, and `LaurentSeries.SatoGrassmannian.finite_Ici_zero_diff_mayaSet`.
- **Combinatorial Maya index formula**: `LaurentSeries.SatoGrassmannian.index_eq_maya_card`.
- **Rational witnesses**: `LaurentSeries.not_isCommensurable_top_lattice_zero_rat`, `LaurentSeries.not_isSatoSubspace_polarSubmodule_rat`, `LaurentSeries.ratNonLatticeSatoWitness_def`, `LaurentSeries.mayaSet_ratNonLatticeSatoWitness`, `LaurentSeries.index_ratNonLatticeSatoWitness`, `LaurentSeries.ratNonLatticeSatoWitness_ne_ofLattice`, and `LaurentSeries.ratNonLatticeSatoWitness_ne_basePoint`.

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


### Square Roots in Formal Laurent Series

`PaperLib.RingTheory.LaurentSeries.SquareRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/SquareRoot.lean) · 29 public theorems · 2 definitions · 430 lines

Over a commutative ring or field, this module develops unit power-series-part factorizations and the complete square-root criterion for formal Laurent series `R⸨X⸩` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Quadratically closed fields away from characteristic `2` (`PaperLib.IsQuadClosedField.iff_forall_isSquare`)**: over a field `K` with `[NeZero (2 : K)]`, `IsQuadClosedField K` holds if and only if every element of `K` is a square. Over `ZMod 2`, every element is a square while `¬ IsQuadClosedField (ZMod 2)` (`PaperLib.IsQuadClosedField.exists_forall_isSquare_not_isQuadClosedField`).
2. **Unit power-series part factorization (`PaperLib.LaurentSeries.powerSeriesPartUnit`)**: for any nonzero `f : K⸨X⸩` over a field `K`, `f.powerSeriesPart` has nonzero constant term `f.coeff f.order`, yielding a bundled unit `powerSeriesPartUnit hf : K⟦X⟧ˣ` and factorizations `f = (single f.order 1 : K⸨X⸩) * (powerSeriesPartUnit hf : K⟦X⟧)` and `u = singleUnit K (u : K⸨X⸩).order * Units.map ... (powerSeriesPartUnit u.ne_zero)`.
3. **Square-root criterion in `K⸨X⸩` (`PaperLib.LaurentSeries.isSquare_iff_even_order`)**: over a field `K` with `2 ≠ 0` in which every scalar is a square (in particular whenever `IsQuadClosedField K`), a Laurent series `f : K⸨X⸩` is a square if and only if `Even f.order` (equivalently `f = 0 ∨ Even f.order`, since `(0 : K⸨X⸩).order = 0` is even). Necessity `Even f.order` holds for nonzero squares over any integral domain (`PaperLib.LaurentSeries.even_order_of_isSquare_ne_zero`).
4. **Explicit `(X - 1)^{1/2}` helper (`PaperLib.LaurentSeries.sqrtXSubOne`)**: over any commutative ring `R` with `Invertible (2 : R)` and any `i : R`, `sqrtXSubOne i := C i * posSqrt (1 - X)` has constant coefficient `i`; whenever `i ^ 2 = -1`, it is a unit in `R⟦X⟧` squaring to `X - 1` (`single 1 1 - 1` in `R⸨X⸩`).

**Main definitions**

- `PaperLib.LaurentSeries.powerSeriesPartUnit`: bundled unit `f.powerSeriesPart : K⟦X⟧ˣ` for a nonzero Laurent series `f : K⸨X⸩` over a field `K`.
- `PaperLib.LaurentSeries.sqrtXSubOne`: explicit power series `C i * posSqrt (1 - X)` squaring to `X - 1` whenever `i ^ 2 = -1`.

**Main results**

- `PaperLib.IsQuadClosedField.iff_forall_isSquare`, `PaperLib.IsQuadClosedField.forall_isSquare_zmod_two`, `PaperLib.IsQuadClosedField.exists_forall_isSquare_not_isQuadClosedField`: square characterization of `IsQuadClosedField` for `2 ≠ 0` and its characteristic-`2` separation witness.
- `PaperLib.LaurentSeries.val_powerSeriesPartUnit`, `PaperLib.LaurentSeries.constantCoeff_powerSeriesPartUnit`, `PaperLib.LaurentSeries.eq_single_order_mul_powerSeriesPartUnit`, `PaperLib.LaurentSeries.eq_singleUnit_mul_powerSeriesPartUnit`: unit power-series part API and factorization.
- `PaperLib.LaurentSeries.isSquare_of_constantCoeff_eq_one`, `PaperLib.LaurentSeries.even_order_of_isSquare_ne_zero`, `PaperLib.LaurentSeries.isSquare_iff_even_order_of_ne_zero`, `PaperLib.LaurentSeries.isSquare_iff_eq_zero_or_even_order`, `PaperLib.LaurentSeries.isSquare_iff_even_order`, `PaperLib.LaurentSeries.exists_sq_eq_of_even_order`, `PaperLib.LaurentSeries.isSquare_iff_even_order_of_isQuadClosedField`, `PaperLib.LaurentSeries.isSquare_coe_unit_iff_even_order`, `PaperLib.LaurentSeries.isSquare_unit_iff_even_order`, `PaperLib.LaurentSeries.exists_sq_eq_of_even_order_of_isQuadClosedField`: square-root criteria in `K⸨X⸩` and `K⸨X⸩ˣ`.
- `PaperLib.LaurentSeries.sqrtXSubOne_def`, `PaperLib.LaurentSeries.constantCoeff_sqrtXSubOne`, `PaperLib.LaurentSeries.isUnit_sqrtXSubOne`, `PaperLib.LaurentSeries.sqrtXSubOne_sq_powerSeries`, `PaperLib.LaurentSeries.sqrtXSubOne_sq`: explicit unit power series square root of `X - 1`.
- `PaperLib.LaurentSeries.not_isSquare_single_one`, `PaperLib.LaurentSeries.not_isSquare_one_add_single_one_of_two_eq_zero`, `PaperLib.LaurentSeries.not_isSquare_one_add_single_one_zmod_two`, `PaperLib.LaurentSeries.not_isSquare_one_add_single_one_algClosure_zmod_two`, `PaperLib.LaurentSeries.isSquare_single_two_rat`, `PaperLib.LaurentSeries.isSquare_one_add_X_rat`, `PaperLib.LaurentSeries.exists_sqrtXSubOne_algebraicClosure_rat`: concrete witnesses and sharpness counterexamples.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gessel 1980](https://doi.org/10.1016/0097-3165(80)90074-6), *A factorization for formal Laurent series and lattice path enumeration*


### Explicit Laurent Tame Symbols and Characteristic-Free Dual-Number Pairings

`PaperLib.RingTheory.LaurentSeries.TameSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/TameSymbol.lean) · 54 public theorems · 4 definitions · 837 lines

Over arbitrary fields and arbitrary commutative rings, this module develops the explicit Laurent tame symbol and the characteristic-free dual-number Contou-Carrère pairing on formal Laurent series `R⸨X⸩`:

1. **Explicit Laurent tame symbol over fields (`[Field K]`)**: the leading-coefficient unit `LaurentSeries.leadingCoeffUnit`, the explicit formula `LaurentSeries.laurentTameSymbol` (`(-1)^(p q) * lc(f)^q * lc(g)^(-p)`), exact agreement via Mathlib's canonical residue-field isomorphism `PowerSeries.residueFieldOfPowerSeries : IsLocalRing.ResidueField K⟦X⟧ ≃+* K` with Milnor's discrete-valuation tame symbol `TauCeti.tameSymbol K⟦X⟧ K⸨X⸩`, the Steinberg symbol law `LaurentSeries.isSteinbergSymbol_laurentTameSymbol`, formal coordinate-change invariance under both `TauCeti.LaurentSeries.substAlgEquiv` and `TauCeti.FormalCoordinate.laurentSubstAlgEquiv`, and a concrete `[Nontrivial]` witness over `ℚ`.
2. **Characteristic-free dual-number Contou-Carrère pairing (`[CommRing R]`)**: the infinitesimal perturbation unit `LaurentSeries.dualNumberPerturbUnit` (`1 + ε h ∈ (DualNumber R)⸨X⸩ˣ`), the pairing `LaurentSeries.dualContouCarrere` (`1 + ε * [X⁻¹](h * dlog u) ∈ (DualNumber R)ˣ`) with additive/multiplicative homomorphism laws, normalization at `X`, differential residue-pairing formula `1 + ε * Res(f u⁻¹ du)`, unconditional formal coordinate invariance, connected Zariski spectrum permanence `LaurentSeries.instConnectedSpacePrimeSpectrumDualNumber`, and explicit Birkhoff components of `dualNumberPerturbUnit` over connected bases.

**Main declarations**

- `LaurentSeries.leadingCoeffUnit`, `LaurentSeries.laurentTameSymbol`: explicit Laurent tame symbol over a field.
- `LaurentSeries.map_tameSymbol_eq_laurentTameSymbol`, `LaurentSeries.isSteinbergSymbol_laurentTameSymbol`, `LaurentSeries.laurentTameSymbol_map_substAlgEquiv`, `LaurentSeries.laurentTameSymbol_map_laurentSubstAlgEquiv`: DVR comparison, Steinberg symbol theorem, and formal coordinate invariance of `laurentTameSymbol`.
- `LaurentSeries.dualNumberPerturbUnit`, `LaurentSeries.dualContouCarrere`, `LaurentSeries.dualContouCarrere_laurentSubstAlgEquiv`: characteristic-free dual-number perturbation unit, dual-number Contou-Carrère pairing, and coordinate-change invariance.
- `TauCeti.nilpotentExpUnit_add_of_commute`, `LaurentSeries.dlog_nilpotentExpUnit`, `LaurentSeries.instConnectedSpacePrimeSpectrumDualNumber`, `LaurentSeries.windingNumber_dualNumberPerturbUnit`, `LaurentSeries.val_birkhoffConst_dualNumberPerturbUnit`: connected Zariski spectrum of `DualNumber R` and Birkhoff invariants of `1 + ε h`.

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Deligne 1991](https://doi.org/10.1007/bf02699258), *Le symbole modéré*; [Contou-Carrère 2013](https://doi.org/10.4171/rsmup/130-1), *Jacobienne locale d'une courbe formelle relative*


### Formal Hukuhara–Turrittin–Levelt Theorem

`PaperLib.RingTheory.LaurentSeries.TurrittinLevelt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/TurrittinLevelt.lean) · 11 public theorems · 3 definitions · 1,424 lines

Formal classification and existence of homogeneous fundamental solution matrices in `HahnSeries.NilssonExpRing` for arbitrary first-order linear Euler differential systems `θ Y = B Y` over `LaurentSeries ℂ` (`θ = t d/dt`), together with the corresponding basis theorem for monic scalar Euler differential operators.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHomogFundamentalEuler`, `isHomogFundamentalEuler_def`, `isHomogFundamentalEuler_iff`, `isHomogFundamentalEuler_iff_shiftedEulerOp`, `isHomogFundamentalEuler_of_gaugeEquiv`, `isHomogFundamentalEuler_of_gaugeEquiv_fwd`, `isHomogFundamentalEuler_fromBlocks_reindex`, `exists_homog_fundamental_fuchsian`, `isHomogFundamentalEuler_expShift`, `isHomogFundamentalEuler_of_ramify`, `exists_homog_fundamental_euler`, `exists_homog_basis_scalarDiffOp_euler`

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Sabbah 2007](https://doi.org/10.1007/978-1-84800-054-4), *Isomonodromic Deformations and Frobenius Manifolds: An Introduction*; [Turrittin 1955](https://doi.org/10.1007/bf02392519), *Convergent solutions of ordinary linear homogeneous differential equations in the neighborhood of an irregular singular point*; [Levelt 1975](https://doi.org/10.1007/bf02386195), *Jordan decomposition for a class of singular differential operators*


### Units of Formal Laurent Series, Birkhoff Factorization, and Logarithmic Derivatives

`PaperLib.RingTheory.LaurentSeries.Units` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/Units.lean) · 106 public theorems · 20 definitions · 1,164 lines

Over an integral domain `R`, `f : R⸨X⸩` is invertible iff its leading coefficient is a unit (`HahnSeries.isUnit_iff`). Over a general commutative ring `R`, nilpotents allow poles with non-unit coefficients (`1 + ε X⁻¹` over `DualNumber ℤ`) and nontrivial idempotents allow units without any unit coefficient (`(1, 0) X + (0, 1) X⁻¹` over `ℤ × ℤ`). We establish the clopen minimal-exponent partition on `PrimeSpectrum R`, the sharp connected-spectrum unit theorem and winding-number homomorphism, the subgroups `U₁⁺(R)` and `U₁⁻(R)`, the logarithmic derivative `dlog`, the unconditional four-factor Birkhoff group isomorphism over connected bases, its reduced three-factor collapse, and `[X⁻¹] dlog u = (windingNumber u : R)` in all characteristics.

**Main declarations**

- `LaurentSeries.singleUnit`, `LaurentSeries.constUnit`: monomial and constant units in `R⸨X⸩ˣ`.
- `LaurentSeries.isNilpotent_of_forall_nonneg_coeff_eq_zero`, `LaurentSeries.isUnit_of_isUnit_coeff_of_forall_lt_isNilpotent`: nilpotency of polar nilpotent series and sufficiency of the unit-plus-nilpotent-tail criterion over arbitrary commutative rings.
- `LaurentSeries.primeOrder`, `LaurentSeries.isClopen_primeOrder_eq`: minimal-exponent profile on `PrimeSpectrum R` and clopenness of its fibers.
- `LaurentSeries.isUnit_iff_exists_isUnit_coeff_forall_lt_isNilpotent`, `LaurentSeries.existsUnique_isUnit_coeff_forall_lt_isNilpotent`, `LaurentSeries.windingNumber`, `LaurentSeries.windingNumberHom`: sharp connected-spectrum unit criterion and winding number.
- `LaurentSeries.posPrincipalUnits`, `LaurentSeries.negNilpotentUnits`, `LaurentSeries.mkPosPrincipalUnit`, `LaurentSeries.mkNegNilpotentUnit`: principal subgroups `U₁⁺(R)` and `U₁⁻(R)` of `R⸨X⸩ˣ`.
- `LaurentSeries.dlog`, `LaurentSeries.dlogAddHom`, `LaurentSeries.coeff_neg_one_dlog`: logarithmic derivative `(D u) u⁻¹` and its characteristic-free residue formula.
- `LaurentSeries.birkhoffDecompMulEquiv`, `LaurentSeries.birkhoffNeg`, `LaurentSeries.birkhoffConst`, `LaurentSeries.birkhoffPos`, `LaurentSeries.reducedBirkhoffMulEquiv`: four-factor and reduced three-factor Birkhoff group isomorphisms.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Contou-Carrère 2013](https://doi.org/10.4171/rsmup/130-1), *Jacobienne locale d'une courbe formelle relative*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*


### Witt Mode Derivations and the Division-Free Gelfand–Fuks Virasoro Cocycle

`PaperLib.RingTheory.LaurentSeries.Virasoro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/Virasoro.lean) · 80 public theorems · 15 definitions · 1,058 lines

Every formal Laurent vector field `f • D` (`f ∈ R⸨X⸩`, where `D` is the formal derivative `TauCeti.laurentSeriesDerivation R`) is an `R`-derivation of `R⸨X⸩`, with commutator `⁅f • D, g • D⁆ = (f * D g - g * D f) • D`. Transporting this commutator bracket to `R⸨X⸩` defines the formal Witt Lie algebra `FormalWitt R` over an arbitrary commutative ring `R`, with continuous vector-field isomorphism `FormalWitt.continuousDerivationsLieEquiv` over any field `K`.

**Main declarations**

- `FormalWitt`, `FormalWitt.ofLaurent`, `FormalWitt.ofLaurentLinearEquiv`: the formal Witt Lie algebra carrier over `R⸨X⸩` with its additive, `R`-linear, `LieRing`, and `LieAlgebra R` structures.
- `FormalWitt.gen`, `LaurentSeries.wittDerivation`, `FormalWitt.toDerivation`, `FormalWitt.continuousDerivationsLieEquiv`, `FormalWitt.sl2Subalgebra`: Witt generators `ℓ_n`, mode derivations `L_n`, the embedding into `Derivation R R⸨X⸩ R⸨X⸩`, the continuous-derivation isomorphism over fields, and `span_R {ℓ_{-1}, ℓ_0, ℓ_1}`.
- `FormalWitt.gelfandFuksForm`, `FormalWitt.gelfandFuksTwoCochain`, `FormalWitt.gelfandFuksTwoCocycle`, `VirasoroLieAlgebra`, `virasoroExtension`: the division-free Gelfand–Fuks form, its `2`-cocycle, and the integral Virasoro central extension.
- `FormalWitt.gelfandFuksTwoCocycle_mem_range_d₁₂_iff`, `FormalWitt.exists_linearMap_gelfandFuksForm_eq_neg_lie_iff`, `FormalWitt.gelfandFuksTwoCocycle_notMem_range_d₁₂`: universal non-coboundary theorem in all characteristics (with `ℤ`, `ZMod 2`, and `ZMod 3` specializations).

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


### Bosonic $W^{(3)}$-Algebra Operators on Formal KP Tau-Functions

`PaperLib.RingTheory.LaurentSeries.W3Boson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/W3Boson.lean) · 31 public theorems · 6 definitions · 1,483 lines

Flags: 2 formalization caveats

Constructs the bosonic Heisenberg, Virasoro, and spin-$3$ $W^{(3)}$-algebra mode operators on the formal KP Fock space `MvPowerSeries ℕ+ K` (variable `k : ℕ+` represents the KP time $t_k$), proves their normal-ordered and differential-operator formulas, establishes all five central-extension $W^{(3)}$-algebra commutation relations, and exhibits a non-closure witness for $[\widehat{M}_1, \widehat{M}_{-1}]$.

**Main declarations**

- `LaurentSeries.bosonJ`, `LaurentSeries.bosonJ_def`, `LaurentSeries.coeff_bosonJ`: bosonic Heisenberg current modes $\widehat{J}_k$ (`k : ℤ`) on `MvPowerSeries ℕ+ K`.
- `LaurentSeries.normalBosonJ2`, `LaurentSeries.normalBosonJ2_def`, `LaurentSeries.normalBosonJ2_comm`: symmetric normal-ordered quadratic oscillators.
- `LaurentSeries.bosonL`, `LaurentSeries.bosonL_def`, `LaurentSeries.coeff_bosonL`, `LaurentSeries.coeff_bosonL_zero`, `LaurentSeries.coeff_bosonL_eq_sum_normal_bosonJ`: Virasoro modes $\widehat{L}_m$, Euler weight identity, and finite-cutoff Sugawara formula.
- `LaurentSeries.normalBosonJ3`, `LaurentSeries.normalBosonJ3_def`, `LaurentSeries.normalBosonJ3_comm_ab`, `LaurentSeries.normalBosonJ3_comm_bc`, `LaurentSeries.normalBosonJ3_comm_ac`: symmetric normal-ordered cubic oscillators.
- `LaurentSeries.bosonM`, `LaurentSeries.bosonM_def`, `LaurentSeries.coeff_bosonM`, `LaurentSeries.coeff_bosonM_eq_sum_normal_bosonJ3`: spin-$3$ $W^{(3)}$ modes $\widehat{M}_m$, differential-operator formula, and finite-cutoff cubic oscillator formula.
- `LaurentSeries.lie_bosonJ_bosonJ`, `LaurentSeries.lie_bosonJ_bosonL`, `LaurentSeries.lie_bosonL_bosonL`, `LaurentSeries.lie_bosonJ_bosonM`, `LaurentSeries.lie_bosonL_bosonM`: the five $W^{(3)}$-algebra commutation relations.
- `LaurentSeries.lie_bosonM_bosonM_notMem_span`: non-closure witness for $[\widehat{M}_1, \widehat{M}_{-1}]$.

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Zamolodchikov 1985](https://doi.org/10.1007/bf01036128), *Infinite additional symmetries in two-dimensional conformal quantum field theory*; [Date, Jimbo, Kashiwara & Miwa 1982](https://doi.org/10.1016/0167-2789(82)90041-0), *Transformation groups for soliton equations*


