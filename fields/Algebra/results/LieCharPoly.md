# Lie Char Poly

Area `PaperLib.Algebra.LieCharPoly` of DeepMind's PaperLib: 9 modules, 337 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Multivariable Characteristic Polynomial of a Lie Module |
| `BorelSpectral` | 32 | Borel Subalgebras, Spectral Matrices, and Linear Splitting of Parabolic Subalgebras |
| `Characters` | 27 | Formal Characters, Weyl-Alternating Inversion, and Cartan Resolution Compatibility |
| `DynkinRootMultiplicities` | 40 | Root-Coroot Pairing Multiplicities Across Irreducible Dynkin Types |
| `HighestWeightCharacters` | 18 | Split-Field Highest-Weight Decomposition and Weyl Character Formula |
| `LinearFactors` | 106 | Linear Factors, Weight Polynomials, and the Resolution Monoid |
| `Sl2CharPoly` | 18 | Multivariable Characteristic Polynomial of `sl₂` and Embedded `sl₂`-Triples |
| `Solvable` | 12 | Hu--Zhang Solvability Criterion via Multivariable Characteristic Polynomials |
| `SolvableSplitting` | 22 | Flag Factorization and Solvable Linear Splitting of `LieModule.charPoly` |

### Multivariable Characteristic Polynomial of a Lie Module

`PaperLib.Algebra.LieCharPoly.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/Basic.lean) · 62 public theorems · 8 definitions · 1,216 lines

Given a commutative ring `R`, a Lie algebra `L` over `R` with finite basis `B : Module.Basis ι R L`, and a finite free `L`-module `V`, this file defines the multivariable characteristic matrix `LieModule.genericCharMatrix` and the multivariable characteristic polynomial `LieModule.charPoly R L V B` in `MvPolynomial (Option ι) R`, corresponding to $\det(x_0 \cdot \mathrm{id}_V + \sum_{i \in \iota} x_i \cdot \rho_V(B_i))$.

**Main declarations**

- `Matrix.charPolyBlockMatrix`, `Matrix.charPolyBlockMatrix_mul`, `Matrix.isUnit_charPolyBlockMatrix`, `Matrix.inv_charPolyBlockMatrix`: block-diagonal extension of a change-of-basis matrix on `ι` to `Option ι`, sending `none` to `1`.
- `MvPolynomial.charPolyRename`, `MvPolynomial.eval_charPolyRename`: `R`-algebra endomorphism on `MvPolynomial (Option ι) R` induced by a linear transformation of basis coordinates, and its duality with `Matrix.vecMul` under evaluation.
- `MvPolynomial.projectiveSpectrum`, `MvPolynomial.mem_projectiveSpectrum_iff`: zero locus of a multivariate polynomial over `R`.
- `LieModule.genericCharMatrix`, `LieModule.det_genericCharMatrix_eq`, `LieModule.charPoly`, `LieModule.charPoly_eq_det_genericCharMatrix`: basis-independent definition of the multivariable characteristic polynomial of a finite free Lie module `V` relative to an `R`-basis `B` of `L`.
- `LieModule.eval₂_charPoly`, `LieModule.aeval_charPoly`, `LieModule.eval_charPoly`, `LieModule.eval_charPoly_optionElim_zero`, `LieModule.eval_charPoly_optionElim_one`, `LieModule.charPoly_ne_zero`, `LieModule.isHomogeneous_charPoly`, `LieModule.totalDegree_charPoly_le`, `LieModule.totalDegree_charPoly`: evaluation formulas, nonvanishing over nontrivial rings, and homogeneity of degree `Module.finrank R V`.
- `LieModule.charPoly_basisChange`, `LieModule.eval_charPoly_basisChange`, `LieModule.projectiveSpectrum_charPoly_basisChange`, `LieModule.charPolyBasisChangeLinearEquiv`, `LieModule.projectiveSpectrumEquiv`, `LieModule.projectiveSpectrumHomeomorph`: covariance under change of basis on `L` and the induced equivalence and homeomorphism on projective spectra.
- `LieModule.charPoly_congr`, `LieModule.charPoly_compLieHom`, `LieModule.charPoly_map_lieEquiv`, `LieModule.charPoly_map_lieEquiv_eq_of_equiv`, `LieModule.charPoly_map_adAct`, `LieModule.charPoly_adjoint_map_lieEquiv`: invariance under module isomorphisms, Lie algebra pullbacks, coupled inner automorphisms (`LieModule.InnerAutGroup`), and adjoint automorphisms.
- `LieModule.charPoly_eq_mul_of_free`, `LieModule.charPoly_eq_mul_of_exact`, `LieModule.charPoly_prod`, `LieModule.charPoly_directSum`, `LieModule.charPoly_pi`, `LieModule.charPoly_of_isTrivial`, `LieModule.charPoly_compLieHom_of_apply_eq`, `LieModule.charPoly_compLieHom_aeval`, `LieModule.charPoly_restrict_sum`, `LieModule.map_charPoly_baseChange`: multiplicativity on exact sequences, binary products, finite direct sums and products, trivial-module powers, subalgebra restriction, and scalar base change.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bourbaki 1989](https://openalex.org/W3174989280), *Lie Groups and Lie Algebras: Chapters 1-3*; [Yang 2009](https://doi.org/10.1142/s1793525309000126), *Projective spectrum in Banach algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*


### Borel Subalgebras, Spectral Matrices, and Linear Splitting of Parabolic Subalgebras

`PaperLib.Algebra.LieCharPoly.BorelSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/BorelSpectral.lean) · 32 public theorems · 9 definitions · 1,206 lines

Flags: 1 formalization caveat

This module develops Borel and parabolic subalgebras of Lie algebras together with spectral matrices of Lie algebras whose adjoint multivariable characteristic polynomial splits linearly:

1. `LieSubalgebra.IsBorelSubalgebra` and `LieSubalgebra.IsParabolicSubalgebra`, proved to include `TauCeti.borelSubalgebra H b` for finite-dimensional Killing Lie algebras in characteristic zero with splitting Cartan subalgebra `H` and base `b`, plus nilradical and dimension formulas.
2. `LieModule.IsSpectralMatrix` and `LieModule.spectralMatrix`, rank invariance across spectral matrices and basis changes, the factorization `LieModule.charPoly_borelSubalgebra`, and the identity equating the spectral rank of `TauCeti.borelSubalgebra H b` to `finrank K H`.
3. Characterizations of Borel subalgebras among parabolic subalgebras in characteristic zero via linear splitting of multivariable characteristic polynomials over an algebraically closed field.
4. The Cartan integer bound `|P.pairingIn ℤ i j| ≤ 3` (`RootPairing.abs_pairingIn_le_three`).

**Main declarations**

- `IsSl2Triple.not_isSolvable_toLieSubalgebra`
- `LieSubalgebra.IsBorelSubalgebra`, `LieSubalgebra.IsParabolicSubalgebra`
- `LieSubalgebra.isBorelSubalgebra_borelSubalgebra`, `LieSubalgebra.nilradical_borelSubalgebra`
- `LieSubalgebra.finrank_borelSubalgebra`, `LieSubalgebra.finrank_nilradical_borelSubalgebra`
- `LieModule.IsSpectralMatrix`, `LieModule.spectralMatrix`, `LieModule.rank_spectralMatrix_eq_of_isSpectralMatrix`
- `LieModule.charPoly_borelSubalgebra`, `LieModule.rank_spectralMatrix_borelSubalgebra`
- `LieModule.isBorelSubalgebra_iff_splitsLinear_map_charPoly_of_isParabolicSubalgebra`
- `RootPairing.abs_pairingIn_le_three`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*; [Korkeathikhun, Khuhirun, Sriwongsa & Wiboonton 2024](https://doi.org/10.1016/j.jalgebra.2023.12.024), *More on characteristic polynomials of Lie algebras*; [Bourbaki 2008](https://openalex.org/W2564051375), *Lie Groups and Lie Algebras: Chapters 7-9 (Elements of Mathematics)*


### Formal Characters, Weyl-Alternating Inversion, and Cartan Resolution Compatibility

`PaperLib.Algebra.LieCharPoly.Characters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/Characters.lean) · 27 public theorems · 3 definitions · 678 lines

This module develops formal character injectivity via Weyl-alternating inversion and multivariable characteristic-polynomial rigidity over a splitting Cartan subalgebra of a finite-dimensional Killing Lie algebra in characteristic zero, without assuming algebraic closure of the base field.

**Main declarations**

- `RootPairing.weylAlternatingSum`, `RootPairing.det_weylGroup_coe_eq_weylSign`, `LieModule.weylAlternatingSum_weylVector_mul_formalCharacter`, `LieModule.coeff_weylAlternatingSum_weylVector_mul_formalCharacter`, `LieModule.nonempty_lieModuleEquiv_iff_formalCharacter_eq`: symmetric Weyl-alternating sums, explicit multiplicity inversion, and injectivity of formal characters on finite-dimensional representations.
- `LieModule.cartanWeightMult`, `LieModule.charPoly_restrict_cartan`, `LieModule.charPoly_cartan_eq_weightPoly`, `LieModule.nonempty_lieModuleEquiv_tfae`, `LieModule.charPoly_cartan_tensorProduct`: Cartan restriction, representation isomorphism rigidity, and tensor-product compatibility with the resolution product `MvPolynomial.resolutionMul`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*; [Bourbaki 2008](https://openalex.org/W2564051375), *Lie Groups and Lie Algebras: Chapters 7-9 (Elements of Mathematics)*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*


### Root-Coroot Pairing Multiplicities Across Irreducible Dynkin Types

`PaperLib.Algebra.LieCharPoly.DynkinRootMultiplicities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/DynkinRootMultiplicities.lean) · 40 public theorems · 3 definitions · 1,459 lines

For a valid irreducible crystallographic Dynkin type `t`, a root index `α : Fin t.numRoots`, and an integer `m : ℤ`, the **pairing multiplicity** `t.pairingMult ht α m` counts the roots `β` of `t.rationalRootSystem ht` whose Cartan integer `⟨β, α^∨⟩` equals `m`. In the adjoint representation of a split simple Lie algebra of type `t`, these multiplicities govern the eigenspace dimensions of each root coroot `h_α` on the root spaces and hence determine the multivariable characteristic polynomial restricted to embedded `𝔰𝔩₂`-triples.

**Main declarations**

- `TauCeti.DynkinType.pairingMult`, `TauCeti.DynkinType.pairingMult_def`: number of roots `β` satisfying `(t.rationalRootSystem ht).pairingIn ℤ β α = m`.
- `TauCeti.DynkinType.sum_pairingMult_eq_numRoots`, `TauCeti.DynkinType.pairingMult_neg_eq`, `TauCeti.DynkinType.pairingMult_weylGroup_smul`, `TauCeti.DynkinType.exists_simpleIndex_pairingMult_eq`: support in `{-3, -2, -1, 0, 1, 2, 3}`, reflection symmetry `m ↦ -m`, Weyl-group invariance, and reduction of arbitrary roots to Bourbaki simple roots.
- `TauCeti.DynkinType.pairingMult_A`, `TauCeti.DynkinType.pairingMult_B_long`, `TauCeti.DynkinType.pairingMult_B_short`, `TauCeti.DynkinType.pairingMult_C_long`, `TauCeti.DynkinType.pairingMult_C_short`, `TauCeti.DynkinType.pairingMult_D`, `TauCeti.DynkinType.pairingMult_G2_long`, `TauCeti.DynkinType.pairingMult_G2_short`, `TauCeti.DynkinType.pairingMult_F4_long`, `TauCeti.DynkinType.pairingMult_F4_short`, `TauCeti.DynkinType.pairingMult_E6`, `TauCeti.DynkinType.pairingMult_E7`, `TauCeti.DynkinType.pairingMult_E8`: exact closed-form pairing multiplicities at `m ∈ {0, 1, 2, 3}` for every Bourbaki simple root of each of the nine irreducible Dynkin families.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*; Bourbaki 2002, *Lie Groups and Lie Algebras. Chapters 4–6*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


### Split-Field Highest-Weight Decomposition and Weyl Character Formula

`PaperLib.Algebra.LieCharPoly.HighestWeightCharacters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/HighestWeightCharacters.lean) · 18 public theorems · 1 definitions · 906 lines

This module generalizes highest-weight module decomposition, Weyl invariance of formal characters, and the Weyl character and denominator formulas from algebraically closed characteristic-zero fields to arbitrary characteristic-zero fields equipped with a splitting Cartan subalgebra `[IsTriangularizable K H L]`.

**Main declarations**

- `LieModule.exists_isHighestWeightVector_of_isTriangularizable`, `LieModule.exists_isDominantIntegral_lieModuleEquiv_irreducibleQuotient_of_split`, `LieModule.nonempty_lieModuleEquiv_directSum_irreducibleQuotient_of_isTriangularizable`, `LieModule.isotypicMultiplicity_eq_of_lieModuleEquiv_directSum_irreducibleQuotient`: complete reducibility and unique irreducible highest-weight decomposition over any split characteristic-zero field.
- `LieModule.splitIrreducibleFormalCharacter`, `LieModule.formalCharacter_eq_finsum_isotypicMultiplicity_smul_of_isTriangularizable`: character decomposition of finite-dimensional modules into split irreducible characters.
- `LieModule.finrank_weightSpace_sub_apply_coroot_smul_of_isTriangularizable`, `LieModule.finrank_weightSpace_weylGroup_smul_of_isTriangularizable`, `LieModule.isWeylInvariant_formalCharacter_of_isTriangularizable`, `LieModule.isDotAlternating_formalCharacter_mul_weylDenominator_of_isTriangularizable`: Weyl invariance of weight multiplicities and formal characters over a splitting Cartan subalgebra.
- `LieModule.formalCharacter_mul_weylDenominator_eq_weylNumerator_of_isTriangularizable`, `LieModule.weylDenominator_eq_weylNumerator_zero_of_isTriangularizable`: the Weyl character and denominator formulas over a splitting Cartan subalgebra.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*; [Bourbaki 2008](https://openalex.org/W2564051375), *Lie Groups and Lie Algebras: Chapters 7-9 (Elements of Mathematics)*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


### Linear Factors, Weight Polynomials, and the Resolution Monoid

`PaperLib.Algebra.LieCharPoly.LinearFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/LinearFactors.lean) · 106 public theorems · 7 definitions · 1,463 lines

Flags: 1 formalization caveat

This module develops multivariate polynomials splitting into linear factors over an auxiliary variable `none : Option ι`, weight polynomials indexed by finitely supported multisets of weights `AddMonoidAlgebra ℕ (ι → R)`, the commutative resolution monoid, and the quadratic irreducibility obstruction arising from `sl₂`.

**Main declarations**

- `MvPolynomial.monicLinearPoly`, `MvPolynomial.monicLinearPoly_def`, `MvPolynomial.eval_monicLinearPoly`, `MvPolynomial.monicLinearPoly_ne_zero`, `MvPolynomial.isHomogeneous_monicLinearPoly`, `MvPolynomial.totalDegree_monicLinearPoly`, `MvPolynomial.monicLinearPoly_injective`, `MvPolynomial.optionEquivLeft_monicLinearPoly`, `MvPolynomial.monicLinearPoly_dvd_monicLinearPoly_iff`, `MvPolynomial.prime_monicLinearPoly`, `MvPolynomial.irreducible_monicLinearPoly`.
- `MvPolynomial.weightPoly`, `MvPolynomial.weightPoly_def`, `MvPolynomial.weightPoly_zero`, `MvPolynomial.weightPoly_one`, `MvPolynomial.weightPoly_single`, `MvPolynomial.weightPoly_add`, `MvPolynomial.weightPoly_sum`, `MvPolynomial.weightPoly_eq_prod_monicLinearPoly`, `MvPolynomial.eval_weightPoly_optionElim_zero`, `MvPolynomial.isHomogeneous_weightPoly`, `MvPolynomial.weightPoly_ne_zero`, `MvPolynomial.totalDegree_weightPoly`, `MvPolynomial.monicLinearPoly_dvd_weightPoly_iff`, `MvPolynomial.weightPoly_injective`.
- `MvPolynomial.SplitsLinear`, `MvPolynomial.splitsLinear_def`, `MvPolynomial.splitsLinear_one`, `MvPolynomial.SplitsLinear.mul`, `MvPolynomial.splitsLinear_finsetProd`, `MvPolynomial.SplitsLinear.C_unit_mul`, `MvPolynomial.SplitsLinear.map`, `MvPolynomial.SplitsLinear.rename`, `MvPolynomial.splitsLinear_algEquiv_iff`, `MvPolynomial.splitsLinear_linearSubst_iff`, `MvPolynomial.splitsLinear_iff_exists_weightPoly`, `MvPolynomial.SplitsLinear.not_dvd_of_prime_of_two_le_totalDegree`, `MvPolynomial.SplitsLinear.not_dvd_aeval_of_prime_of_two_le_totalDegree`, `MvPolynomial.SplitsLinear.not_dvd_of_irreducible_of_two_le_totalDegree`, `MvPolynomial.SplitsLinear.not_dvd_aeval_of_irreducible_of_two_le_totalDegree`.
- `MvPolynomial.weightPolySet`, `MvPolynomial.resolutionMul`, `MvPolynomial.resolutionMul_weightPoly`, `MvPolynomial.resolutionMul_eq_prod_of_weightPoly`, `MvPolynomial.resolutionMul_assoc`, `MvPolynomial.resolutionMul_comm`, `MvPolynomial.resolutionMul_X_none`, `MvPolynomial.X_none_resolutionMul`, `MvPolynomial.instCommMonoidWeightPolySet`, `MvPolynomial.weightPolyMulEquiv`.
- `MvPolynomial.sl2QuadPoly`, `MvPolynomial.totalDegree_sl2QuadPoly`, `MvPolynomial.irreducible_sl2QuadPoly`, `MvPolynomial.prime_sl2QuadPoly`, `MvPolynomial.not_splitsLinear_sl2QuadPoly`, `MvPolynomial.not_sl2QuadPoly_dvd_of_splitsLinear`, `MvPolynomial.not_sl2QuadPoly_dvd_aeval_of_splitsLinear`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*; [Yang 2009](https://doi.org/10.1142/s1793525309000126), *Projective spectrum in Banach algebras*; [Korkeathikhun, Khuhirun, Sriwongsa & Wiboonton 2024](https://doi.org/10.1016/j.jalgebra.2023.12.024), *More on characteristic polynomials of Lie algebras*


### Multivariable Characteristic Polynomial of `sl₂` and Embedded `sl₂`-Triples

`PaperLib.Algebra.LieCharPoly.Sl2CharPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/Sl2CharPoly.lean) · 18 public theorems · 3 definitions · 837 lines

This module computes the multivariable characteristic polynomial of an arbitrary finite-dimensional module over `sl (Fin 2) K` and any embedded `IsSl2Triple` over a field `K` of characteristic zero:

1. `LieAlgebra.SpecialLinear.sl2StandardBasis`: the standard `(h₀, e₀, f₀)` basis of `sl₂(K)`.
2. `LieModule.finrank_eigenspace_sl2StandardBasis_neg` and `LieModule.charPoly_sl2StandardBasis_eq`: explicit formula `z₀^{d₀} ∏_{m ≥ 1} (z₀² - m² (z₁² + z₂ z₃))^{d_m}` via `InnerAutGroup` and Zariski density.
3. `LieModule.charPoly_compLieHom_isSl2Triple_eq` and `LieModule.not_splitsLinear_map_charPoly_of_isSl2Triple`: non-splitting obstruction from any embedded `sl₂`-triple acting nontrivially.

**Public declarations** (extracted from source; the module docstring lists none)

`sl2StandardBasis`, `sl2StandardBasis_zero`, `sl2StandardBasis_one`, `sl2StandardBasis_two`, `lie_sl2StandardBasis_zero_one`, `lie_sl2StandardBasis_zero_two`, `lie_sl2StandardBasis_one_two`, `isSl2Triple_sl2StandardBasis`, `toLieHom_sl2StandardBasis_zero`, `toLieHom_sl2StandardBasis_one`, `toLieHom_sl2StandardBasis_two`, `finrank_eigenspace_sl2StandardBasis_neg`, `charPoly_sl2StandardBasis_eq_of_bound`, `charPoly_sl2StandardBasis_eq`, `charPoly_compLieHom_isSl2Triple_eq_of_bound`, `charPoly_compLieHom_isSl2Triple_eq`, `exists_pos_finrank_eigenspace_of_isSl2Triple`, `not_splitsLinear_map_charPoly_compLieHom_isSl2Triple`, `not_splitsLinear_map_charPoly_of_isSl2Triple`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1987](https://doi.org/10.1007/978-1-4757-3910-7), *Complex Semisimple Lie Algebras*; [Bourbaki 2008](https://openalex.org/W2564051375), *Lie Groups and Lie Algebras: Chapters 7-9 (Elements of Mathematics)*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*; [Korkeathikhun, Khuhirun, Sriwongsa & Wiboonton 2024](https://doi.org/10.1016/j.jalgebra.2023.12.024), *More on characteristic polynomials of Lie algebras*


### Hu--Zhang Solvability Criterion via Multivariable Characteristic Polynomials

`PaperLib.Algebra.LieCharPoly.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/Solvable.lean) · 12 public theorems · 0 definitions · 438 lines

This module proves the Hu--Zhang solvability criterion (`LieModule.isSolvable_range_toEnd_iff_splitsLinear_map_charPoly` and its kernel/faithful/adjoint/algebraically-closed corollaries) together with non-vacuity and solvable-kernel sharpness witnesses on `TauCeti.Sl2Std ℚ 1` and `TauCeti.Sl2Std ℚ 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`isSolvable_range_toEnd_iff_splitsLinear_map_charPoly`, `isSolvable_range_toEnd_iff_splitsLinear_algClosure`, `isSolvable_iff_splitsLinear_map_charPoly`, `isSolvable_iff_splitsLinear_map_charPoly_of_isFaithful`, `isSolvable_iff_splitsLinear_map_charPoly_adjoint`, `isSolvable_range_toEnd_iff_splitsLinear_charPoly`, `isSolvable_iff_splitsLinear_charPoly`, `isSolvable_iff_splitsLinear_charPoly_of_isFaithful`, `isSolvable_iff_splitsLinear_charPoly_adjoint`, `charPoly_sl2_sl2Std_one_witness`, `not_isSolvable_sl2_via_huZhang_witness`, `splitsLinear_sl2_trivial_sl2Std_zero_witness`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bourbaki 1989](https://openalex.org/W3174989280), *Lie Groups and Lie Algebras: Chapters 1-3*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*; [Korkeathikhun, Khuhirun, Sriwongsa & Wiboonton 2024](https://doi.org/10.1016/j.jalgebra.2023.12.024), *More on characteristic polynomials of Lie algebras*


### Flag Factorization and Solvable Linear Splitting of `LieModule.charPoly`

`PaperLib.Algebra.LieCharPoly.SolvableSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieCharPoly/SolvableSplitting.lean) · 22 public theorems · 1 definitions · 521 lines

This module proves Lie-flag factorization and linear splitting for multivariable characteristic polynomials of solvable representations:

1. Basis-change invariance of `MvPolynomial.SplitsLinear` on `LieModule.charPoly`.
2. Rank-`1` character action and complete-flag factorization (`LieModule.charPoly_eq_prod_of_flag`).
3. Lie's theorem linear splitting (`LieModule.splitsLinear_charPoly_of_isTriangularizable`, `LieModule.splitsLinear_map_charPoly_of_isSolvable`, `LieModule.splitsLinear_algebraicClosure_charPoly_of_isSolvable`).

**Public declarations** (extracted from source; the module docstring lists none)

`splitsLinear_map_charPoly_basisChange_same_iff`, `splitsLinear_charPoly_basisChange_iff`, `splitsLinear_map_charPoly_basisChange_iff`, `charPoly_eq_monicLinearPoly_pow_of_lie_eq_smul`, `charPoly_eq_monicLinearPoly_of_finrank_eq_one`, `exists_lieCharacter_of_finrank_eq_one`, `exists_lieCharacter_charPoly_of_finrank_eq_one`, `charPoly_eq_prod_of_free_flag`, `charPoly_eq_prod_of_flag`, `exists_lieCharacter_charPoly_of_flag`, `isTriangularizable_quotient`, `exists_lieCharacter_charPoly_of_isSolvable_range`, `splitsLinear_charPoly_of_isSolvable_range`, `exists_weightPoly_charPoly_of_isSolvable_range`, `exists_lieCharacter_charPoly_of_isTriangularizable`, `splitsLinear_charPoly_of_isTriangularizable`, `exists_weightPoly_charPoly_of_isTriangularizable`, `splitsLinear_charPoly_of_isSolvable_of_isAlgClosed`, `exists_weightPoly_charPoly_of_isSolvable_of_isAlgClosed`, `splitsLinear_map_charPoly_of_isSolvable_range`, `splitsLinear_map_charPoly_of_isSolvable`, `splitsLinear_algebraicClosure_charPoly_of_isSolvable`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Serre 1992](https://doi.org/10.1007/978-3-540-70634-2), *Lie Algebras and Lie Groups*; [Hu & Zhang 2018](https://doi.org/10.1016/j.laa.2018.11.015), *Determinants and characteristic polynomials of Lie algebras*; [Bourbaki 1989](https://openalex.org/W3174989280), *Lie Groups and Lie Algebras: Chapters 1-3*


