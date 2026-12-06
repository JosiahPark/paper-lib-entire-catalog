# Shimura Variety — UnitaryShimura – UnitarySpecialCycle

Area `PaperLib.NumberTheory.ShimuraVariety` of DeepMind's PaperLib: 93 modules, 2,726 public theorems, 815 definitions. This file is part 2 of 2 (15 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UnitaryShimura/AbelianLogDeriv` | 26 | Conductor-Uniform Logarithmic-Derivative Bounds for Abelian Dirichlet Characters |
| `UnitaryShimura/BergmanCauchyPair` | 10 | Radial Bergman Weights, Hyperbolic Logarithmic Potentials, and Polydisc Cauchy Pairing |
| `UnitaryShimura/CmReflexSubgroup` | 22 | Inflated CM Galois Subgroups, Reflex Partners, and Frobenius–Inertia Cosets |
| `UnitaryShimura/CosetCharParseval` | 14 | Fourier-Dirichlet Transforms and Invertible-Residue Character Parseval Identities |
| `UnitaryShimura/EigenpacketSupAgg` | 7 | Fiberwise Supremum Aggregation of Logarithmic Prime-Depth Sums |
| `UnitaryShimura/ImaginaryCmDescent` | 3 | Universe-Polymorphic CM Fixed-Field Descent and Quotient Artin Reciprocity |
| `UnitaryShimura/KroneckerConductor` | 4 | Kronecker–Weber Conductor Bounds and Cyclotomic Artin Surjections for Abelian CM Fields |
| `UnitaryShimura/NormRepHyperbola` | 7 | Dirichlet Character Partial-Sum Truncations and Hyperbola Asymptotics for `normRepCount` |
| `UnitaryShimura/QuadraticPrimeSplit` | 45 | Prime Splitting Trichotomy and Kronecker Reciprocity for Quadratic Characters |
| `UnitaryShimura/SturmBasisBound` | 25 | Dedekind Psi Index, Sturm Valence Threshold, and Finite-Prefix Determination |
| `UnitaryShimura/ThetaPoissonLaw` | 1 | Binary Norm-Form Theta Series: 2D Poisson Functional Equation and Cusp Tail Bounds |
| `UnitaryShimura/WeilGaussNorm` | 6 | Character Orthogonality and Gauss-Sum Norm Squared for Primitive Dirichlet Characters |
| `UnitarySpecialCycle/KudlaRallisSiegel` | 67 | Unitary `U(1, 1)` Degenerate Principal Series, Siegel–Weil Sections, and Casimir Regularizers |
| `UnitarySpecialCycle/QuadraticLogDeriv` | 35 | Explicit Siegel-Free Logarithmic-Derivative Bounds for Quadratic Dirichlet L-Functions |
| `UnitarySpecialCycle/TiledGmaSha` | 23 | Tiled Generalized Matrix Algebras and Plus-Part Shafarevich–Tate Length Bounds |

### Conductor-Uniform Logarithmic-Derivative Bounds for Abelian Dirichlet Characters

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.AbelianLogDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/AbelianLogDeriv.lean) · 26 public theorems · 5 definitions · 1,468 lines

Unconditional conductor-uniform bounds at `s = 1` for `|(logDeriv χ.LFunction 1).re|` across all non-principal primitive and imprimitive Dirichlet characters modulo `cond` under `IsArtinFrobeniusLift` (Davenport, *Multiplicative Number Theory*, 3rd ed., 2000, Ch. 14; Colmez, *Ann. of Math.* (2) **138** (1993), 625–683).

**Public declarations** (extracted from source; the module docstring lists none)

`threeFourOneCosine`, `threeFourOneCosine_eq_sq`, `threeFourOneCosine_nonneg`, `threeFourOneCosine_evals`, `three_four_one_unit_nonneg`, `exists_neg_of_const_lt_three`, `exists_neg_of_four_lt_linear`, `IsZeroFreeLogDisk`, `isZeroFreeLogDisk_exp`, `norm_logDeriv_of_zeroFreeDisk`, `landau_neg_re_logDeriv_center`, `exists_nonquad_zeroFreeDisk`, `norm_logDeriv_one_le_sq_log`, `eulerFactorShift`, `eulerFactorShift_evals`, `logDeriv_changeLevel_one`, `logDeriv_one_eq_prim_add_shift`, `norm_eulerShift_le_log_rad`, `conductor_dvd_four_rad_of_sq`, `chiModThree`, `chiModThree_apply_values`, `eulerFactorShift_chiThree_six`, `imprimitive_logDeriv_ne_prim`, `exists_trivChar_logDeriv_gt`, `condLogDerivEnvelope`, `isBoundedCondLogDeriv_iff_env`, `two_le_condEnvelope_and_eval`, `not_isBoundedCond_of_neg`, `not_forall_cond_isBounded`, `cond_le_condEnvelope_of_dvd`, `exists_isBoundedCondLogDeriv_of_hasse_dvd`

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Colmez 1993](https://doi.org/10.2307/2946559), *Periodes des Varietes Abeliennes a Multiplication Complexe*


### Radial Bergman Weights, Hyperbolic Logarithmic Potentials, and Polydisc Cauchy Pairing

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.BergmanCauchyPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/BergmanCauchyPair.lean) · 10 public theorems · 5 definitions · 707 lines

This module develops classical radial Bergman weights and hyperbolic logarithmic potentials on the open unit disc together with discrete Cauchy-Schwarz pairing and polydisc rate inequalities:

1. Unit-disc radial Bergman weight `bergmanDiscWeight` ($1 - r^2$) and hyperbolic logarithmic potential `bergmanLogPotential` ($1 - \log(1 - r^2)$), normalized at the origin via `bergmanLogPotential_zero` and bounded on $[0, 1)$ via `bergmanDiscWeight_pos_and_potential_ge_one`.
2. Universal scalar logarithmic-product estimate `one_add_log_le_mul_bergmanLogPotential` showing $1 + \log K \le (1 + (1 - r^2) K)(1 - \log(1 - r^2))$ for $0 \le r < 1$ and $1 \le K$.
3. Polydisc regularized and shifted Bergman average operators `polydiscRegularizedRate` and `polydiscShiftedRate`, discrete finite-sum Cauchy-Schwarz inequality `finset_sum_mul_sq_le_sq_mul_sq`, and geometric-mean Bergman-Cauchy pairing bound `polydisc_bergman_cauchy_pair_le`.
4. Polydisc Bergman-Cauchy rate sandwich `polydisc_bergman_cauchy_rate_bounds` and closed evaluations over finite index sets `polydisc_rates_ground_fin2_zero_and_fin3_half`.

**Main declarations**

- `BergmanCauchyPair.bergmanDiscWeight`
- `BergmanCauchyPair.bergmanLogPotential`
- `BergmanCauchyPair.bergmanLogPotential_zero`
- `BergmanCauchyPair.bergmanDiscWeight_pos_and_potential_ge_one`
- `BergmanCauchyPair.one_add_log_le_mul_bergmanLogPotential`
- `BergmanCauchyPair.polydiscRegularizedRate`
- `BergmanCauchyPair.polydiscShiftedRate`
- `BergmanCauchyPair.finset_sum_mul_sq_le_sq_mul_sq`
- `BergmanCauchyPair.polydisc_bergman_cauchy_pair_le` - `BergmanCauchyPair.polydisc_bergman_cauchy_rate_bounds`
- `BergmanCauchyPair.polydisc_rates_ground_fin2_zero_and_fin3_half`

**Sources**: [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*; [Bost 2001](https://mathscinet.ams.org/mathscinet-getitem?mr=1863738), *Algebraic leaves of algebraic foliations over number fields*


### Inflated CM Galois Subgroups, Reflex Partners, and Frobenius–Inertia Cosets

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.CmReflexSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/CmReflexSubgroup.lean) · 22 public theorems · 10 definitions · 873 lines

Under standard Lean axioms, this module develops the Galois theory of complex-multiplication subgroups, reflex-partner coset duality, finite-place unramified abelian CM extensions, Stirling factorial upper bounds, finite-modulus quadratic real-zero-free intervals, Artin Frobenius–inertia cosets, squarefree radicals, and descended CM half-degrees.

**Main definitions**

- `CmReflexSubgroup.cmConjAut`, `cmInflatedSubgroup`, `cmReflexPartner`, `IsCMUnramifiedExtension`.
- `CmReflexSubgroup.isPrimePowFrobeniusCoset`, `primeInertiaOrder`, `natRadical`, `descendedCmDegree`, `IsArtinFrobeniusLift`.
- `CmReflexSubgroup.quadNeg3ToCyclotomicTwelve`.

**Main results**

- `cmConjAut_notMem_cmInflatedSubgroup`, `cmReflexPartner_mem_cmInflatedSubgroup_iff`.
- `isCMUnramifiedExtension_of_coprime_conj_diff`, `isCMUnramifiedExtension_cyclotomicTwelve`, `not_isCMUnramifiedExtension_cyclotomicFour`.
- `log_natFactorial_floor_le_stirling`, `exists_quad_real_zero_free_interval_le`, `one_le_primeInertiaOrder`, `one_le_natRadical`, `one_le_descendedCmDegree`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Colmez 1993](https://doi.org/10.2307/2946559), *Periodes des Varietes Abeliennes a Multiplication Complexe*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*


### Fourier-Dirichlet Transforms and Invertible-Residue Character Parseval Identities

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.CosetCharParseval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/CosetCharParseval.lean) · 14 public theorems · 4 definitions · 488 lines

For a positive modulus `cond`, the finite abelian group `(ZMod cond)ˣ` carries a dual group of complex Dirichlet characters `DirichletCharacter ℂ cond` of cardinality `φ(cond)`. Given a real-valued weight `w : (ZMod cond)ˣ → ℝ`, its conjugate Fourier-Dirichlet character transform is `unitCharTransform w χ = ∑ u, (w u : ℂ) * star (χ u)`.

**Main declarations**

- `unitCharTransform`: conjugate Fourier-Dirichlet transform of `w : (ZMod cond)ˣ → ℝ`.
- `nonPrincipalCharEnergy`: non-principal character spectral energy over `χ ≠ 1`.
- `zeroMeanShift`: orthogonal projection subtracting the uniform group mean of `w`.
- `unitDipoleWeight`: signed indicator `δ_{u₀} - δ_{u₁}` on `(ZMod cond)ˣ`.
- `sum_star_char_mul_char_eq`: character orthogonality `∑ χ, star (χ u) * χ v = φ(cond) δ_{u,v}`.
- `sum_unit_star_char_of_ne_one`: vanishing sum `∑ u, star (χ u) = 0` for `χ ≠ 1`.
- `unitCharTransform_one_right`, `unitCharTransform_zero_left`: scoped simp evaluations.
- `full_parseval_unitCharTransform`: full-group Parseval identity over all `χ`.
- `nonPrincipalCharEnergy_eq_sub_sq`: exact variance formula `φ(cond) ∑ w(u)² - (∑ w(u))²`.
- `nonPrincipal_char_parseval_of_zero_sum`: exact non-principal Parseval identity for zero-mean real weights.
- `zeroMeanShift_zero`, `zeroMeanShift_properties`: zero-mean projection invariance.
- `nonPrincipalCharEnergy_iff_sum_zero`, `strict_gap_const_one`: necessity and sharpness of the zero-mean condition.
- `unitDipoleWeight_self`, `nonPrincipalCharEnergy_dipole`, `concrete_moduli_dipole_parseval`: dipole Parseval energy and explicit evaluations at moduli `3`, `4`, `5`, and `8`.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Fiberwise Supremum Aggregation of Logarithmic Prime-Depth Sums

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.EigenpacketSupAgg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/EigenpacketSupAgg.lean) · 7 public theorems · 2 definitions · 612 lines

Given two finite families of arithmetic eigenpackets of cardinalities `N₁` and `N₂` bounded by a common dimension bound `B_dim`, where each index `r` carries a natural-number weight `wᵢ r`, a finite prime support `sᵢ r : Finset Nat.Primes`, and a prime-indexed congruence-depth profile `dᵢ r : Nat.Primes → ℕ`, this module constructs the combined fiberwise prime support `aggPrimeSupport` and congruence-depth supremum `aggDepthSup` at each weight `j` and establishes:

- fiberwise support membership, pointwise supremum domination, and vanishing outside the support (`aggPrimeSupport_mem_and_le_aggDepthSup`);
- the necessary and sufficient pigeonhole attainment characterization equating membership in `aggPrimeSupport` with existence of a supporting index attaining `aggDepthSup` (`mem_aggPrimeSupport_iff_exists_attaining`);
- a sharp fiber-multiplicity domination inequality bounding weighted logarithmic prime-depth sums by the fiber cardinalities `# {r | wᵢ r = j}` (`sum_weighted_log_le_sum_fiber_card_mul`);
- uniform `(B_dim : ℝ)` domination across odd weights in `Ico 1 r_hc` and primes coprime to `2 * N_lvl`, together with fiberwise attainment;
- closed evaluation at the primes `3` and `5` (`aggSupport_and_depth_three_five_eval`), optimality of the `(B_dim : ℝ)` factor on constant-weight families (`sum_const_odd_weight_eq_dim_mul`), and necessity of the unramified prime filter (`sum_unfiltered_pos_of_dvd_two_mul_level`).

**Public declarations** (extracted from source; the module docstring lists none)

`aggPrimeSupport`, `aggDepthSup`, `aggPrimeSupport_mem_and_le_aggDepthSup`, `mem_aggPrimeSupport_iff_exists_attaining`, `sum_weighted_log_le_sum_fiber_card_mul`, `weighted_log_prime_sum_le_dim_mul_sup`, `aggSupport_and_depth_three_five_eval`, `sum_const_odd_weight_eq_dim_mul`, `sum_unfiltered_pos_of_dvd_two_mul_level`

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Bellaïche & Chenevier 2009](https://zbmath.org/?q=an:1192.11035), *Families of Galois representations and Selmer groups*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*


### Universe-Polymorphic CM Fixed-Field Descent and Quotient Artin Reciprocity

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.ImaginaryCmDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/ImaginaryCmDescent.lean) · 3 public theorems · 0 definitions · 380 lines

Bridges universe-polymorphic finite abelian CM extensions `{K E : Type u}` containing an imaginary quadratic subfield `K` (`NumberField.discr K < 0`) to `Type 0` Kronecker–Weber Artin reciprocity:

1. **CM Quotient Half-Degree and Universe-`0` Fixed-Field Descent**: proves `two_mul_cmSubgroupQuotientDegree_eq_card_quotient` and `exists_fixedField_typeZero_cm_descent`, descending `IntermediateField.fixedField H_sub` for `H_sub ≤ cmInflatedSubgroup ιK` to a `Type 0` abelian CM number field `L₀` with `2 * d = Module.finrank ℚ L₀` and `|discr L₀| ∣ |discr E|`.
2. **Quotient Artin Frobenius Compatibility**: proves `exists_quotient_artin_hom_of_cm_descent`, constructing a surjective Artin homomorphism from `(ZMod cond)ˣ` onto `(E ≃ₐ[ℚ] E) ⧸ H_sub` compatible with complex conjugation and Frobenius–inertia cosets.

**Main declarations**

- In `namespace PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.ImaginaryCmDescent`:
- `two_mul_cmSubgroupQuotientDegree_eq_card_quotient`
- `exists_fixedField_typeZero_cm_descent`
- `exists_quotient_artin_hom_of_cm_descent`

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Colmez 1993](https://doi.org/10.2307/2946559), *Periodes des Varietes Abeliennes a Multiplication Complexe*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*


### Kronecker–Weber Conductor Bounds and Cyclotomic Artin Surjections for Abelian CM Fields

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.KroneckerConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/KroneckerConductor.lean) · 4 public theorems · 0 definitions · 843 lines

Establishes the Hasse conductor-discriminant divisibility, wild-inertia radical bound, and cyclotomic Artin reciprocity homomorphism for finite abelian CM number fields `L / ℚ`:

1. **Prime-Power Unit-Kernel Order Bounds**: proves `prime_pow_dvd_eight_mul_halfDegree_of_ker_nontrivial` and `conductor_dvd_eight_mul_natRadical_of_forall_ker`, bounding every prime-power factor of a minimal cyclotomic level `cond` in terms of `8 * d * CmReflexSubgroup.natRadical (2 * N_disc)` when `Fintype.card G = 2 * d`.
2. **Kronecker–Weber Conductor Divisibility and Artin Surjection**: proves `conductor_dvd_discr_and_wild_radical` and `exists_cm_cyclotomic_artin_surjection` on `Ideal.absNorm (TauCeti.ClassFieldTheory.abelianConductor ℚ L).finitePart`.

**Main declarations**

- In `namespace PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.KroneckerConductor`:
- `prime_pow_dvd_eight_mul_halfDegree_of_ker_nontrivial`, `conductor_dvd_eight_mul_natRadical_of_forall_ker`.
- `conductor_dvd_discr_and_wild_radical`, `exists_cm_cyclotomic_artin_surjection`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Colmez 1993](https://doi.org/10.2307/2946559), *Periodes des Varietes Abeliennes a Multiplication Complexe*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*


### Dirichlet Character Partial-Sum Truncations and Hyperbola Asymptotics for `normRepCount`

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.NormRepHyperbola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/NormRepHyperbola.lean) · 7 public theorems · 0 definitions · 675 lines

Establishes unconditional partial-sum truncations at `s = 1` for non-principal Dirichlet `L`-functions and their derivatives together with the Dirichlet hyperbola identity and the unconditional square-root hyperbola remainder for the imaginary-quadratic norm-representation multiplicity `normRepCount D hD n = (1 ⋆ χ_{-D})(n)`, following Peter Gustav Lejeune Dirichlet (*Abh. Königl. Preuß. Akad. Wiss. Berlin*, 1849, pp. 69–83) and Sarvadaman Chowla and Atle Selberg (*J. Reine Angew. Math.* **227**, 1967, pp. 86–110).

**Main declarations**

- `NormRepHyperbola.norm_char_partial_sum_le`: periodicity character sum bound `‖∑_{k < n} χ(k + 1)‖ ≤ cond` for `χ ≠ 1`.
- `NormRepHyperbola.norm_char_Icc_sum_le`: interval character sum bound `‖∑_{k ∈ Icc A B} χ k‖ ≤ 2 * cond` for `χ ≠ 1` and `1 ≤ A`.
- `NormRepHyperbola.norm_LFunction_one_sub_partial_le`: unconditional `s = 1` truncation `‖L(1, χ) - ∑_{k=1}^U χ(k)/k‖ ≤ 2 * cond / U`.
- `NormRepHyperbola.norm_deriv_LFunction_one_add_partial_le`: Cauchy-circle `s = 1` derivative truncation `‖L'(1, χ) + ∑_{k=1}^U χ(k) log k / k‖ ≤ 16 * cond * (1 + log U) / U`.
- `NormRepHyperbola.sum_Icc_divisors_hyperbola_eq`: combinatorial Dirichlet hyperbola identity over `Finset.Icc 1 M`.
- `NormRepHyperbola.nat_sqrt_div_bounds`: elementary integer square-root sandwich `√M / 2 ≤ ⌊√M⌋ ≤ √M`.
- `NormRepHyperbola.normRepCount_sum_hyperbola_bound`: unconditional hyperbola asymptotic `|∑_{n=1}^M normRepCount D hD n - M * Re L(1, χ_{-D})| ≤ 7 * D * √M`.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*


### Prime Splitting Trichotomy and Kronecker Reciprocity for Quadratic Characters

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.QuadraticPrimeSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/QuadraticPrimeSplit.lean) · 45 public theorems · 5 definitions · 646 lines

Develops the order-`2` unit value dichotomy, prime ramified/split/inert trichotomy, dyadic mod-`8` splitting law, odd-prime Kronecker quadratic reciprocity, local logarithmic derivative weight bounds, and ground sharpness witnesses for the primitive imaginary-quadratic Dirichlet character `_root_.UnitaryShimura.quadChar D hD` modulo `D` attached to a negative fundamental discriminant `-D < 0` (Henryk Iwaniec and Emmanuel Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications **53**, 2004, §3.3–3.5, and Jan Hendrik Bruinier, Benjamin Howard, Stephen S. Kudla, Michael Rapoport, and Tonghai Yang, *Modularity of Generating Series of Divisors on Unitary Shimura Varieties*, *Astérisque* **421**, 2020, §4.2–4.3):

1. **Odd negative fundamental discriminants**: proves `D % 4 = 3` (`mod_four_eq_three_of_odd`), `3 ≤ D` (`three_le_of_odd`), squarefreeness of `D` (`squarefree_of_odd`), the mod-`8` dichotomy `D % 8 = 3 ∨ D % 8 = 7` (`mod_eight_eq_three_or_seven_of_odd`), refutes `-1` as a fundamental discriminant (`not_isFundamentalDiscr_neg_one`), and constructs odd negative fundamental discriminants `-q` for every prime `q ≡ 3 (mod 4)` (`isFundamentalDiscr_neg_of_prime_mod_four`).
2. **Order-`2` unit value dichotomy on `ZMod D`**: proves exact vanishing on non-units (`quadChar_eq_zero_iff_not_isUnit`), `{1, -1}` dichotomy on `(ZMod D)ˣ` (`quadChar_unit_eq_one_or_neg_one`, `quadChar_eq_one_or_neg_one_of_isUnit`), indicator square law (`quadChar_sq_eq_ite`), real-valuedness (`quadChar_im_eq_zero`, `quadChar_eq_ofReal_re`), and coprimality criteria on natural casts (`quadChar_natCast_eq_zero_iff`, `quadChar_natCast_eq_one_or_neg_one_of_coprime`).
3. **Prime trichotomy, dyadic mod-`8` criterion, and odd-prime Kronecker reciprocity**: proves the general prime trichotomy (`quadChar_prime_trichotomy`) and its odd-discriminant classical specialization (`quadChar_odd_prime_trichotomy`), pairwise branch disjointness, the dyadic mod-`8` equivalences (`quadChar_two_eq_one_iff_mod_eight_eq_seven`, `quadChar_two_eq_neg_one_iff_mod_eight_eq_three`), odd-prime Kronecker reciprocity `quadChar D hD (p : ZMod D) = (legendreSym p (-D) : ℂ)` (`quadChar_odd_prime_eq_legendreSym`), and nonnegativity/upper bounds on the prime-power local logarithmic weight (`local_quad_log_weight_bounds`).
4. **Ground witnesses and hypothesis sharpness**: exhibits explicit `0`-binder ground witnesses across all three prime-splitting branches (`D = 3`, `D = 7` at `p = 2, 3, 7`) and refutes relaxations omitting `hp : p.Prime` (`not_prime_trichotomy_at_composite_six`) or `hodd : Odd D` in the dyadic unramified criterion (`dyadic_ramified_for_even_discr_neg_four`).

**Main declarations**

- `QuadraticPrimeSplit.mod_four_eq_three_of_odd`, `QuadraticPrimeSplit.three_le_of_odd`, `QuadraticPrimeSplit.squarefree_of_odd`, `QuadraticPrimeSplit.mod_eight_eq_three_or_seven_of_odd`, `QuadraticPrimeSplit.isFundamentalDiscr_neg_of_prime_mod_four`.
- `QuadraticPrimeSplit.quadChar_eq_zero_iff_not_isUnit`, `QuadraticPrimeSplit.quadChar_eq_one_or_neg_one_of_isUnit`, `QuadraticPrimeSplit.quadChar_sq_eq_ite`, `QuadraticPrimeSplit.quadChar_natCast_eq_zero_iff`.
- `quadChar_prime_trichotomy`, `quadChar_odd_prime_trichotomy`, `quadChar_two_eq_one_iff_mod_eight_eq_seven`, `quadChar_two_eq_neg_one_iff_mod_eight_eq_three`, `quadChar_odd_prime_eq_legendreSym`, `local_quad_log_weight_bounds`.
- `QuadraticPrimeSplit.quadChar_three_ramified_at_three`, `QuadraticPrimeSplit.quadChar_three_inert_at_two`, `QuadraticPrimeSplit.quadChar_three_split_at_seven`, `QuadraticPrimeSplit.quadChar_seven_split_at_two`, `QuadraticPrimeSplit.not_prime_trichotomy_at_composite_six`, `QuadraticPrimeSplit.dyadic_ramified_for_even_discr_neg_four`.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Dedekind Psi Index, Sturm Valence Threshold, and Finite-Prefix Determination

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.SturmBasisBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/SturmBasisBound.lean) · 25 public theorems · 7 definitions · 706 lines

Arithmetic and linear-algebraic foundations for the Dedekind index function $$\psi(N) = \frac{N}{\prod_{p \mid N} p} \prod_{p \mid N} (p + 1) = [\mathrm{SL}_2(\mathbb{Z}) : \Gamma_0(N)]$$ and Sturm's finite Fourier-prefix basis bound for modular forms of weight $\kappa$ and congruence level $N$:

1. **Squarefree radical and Dedekind $\psi(N)$**: divisibility, positivity, coprime multiplicativity (`squarefreeRadical_coprime_mul`, `dedekindPsi_coprime_mul`), prime and prime-power evaluations (`dedekindPsi_prime`, `dedekindPsi_prime_pow`), unimodular bottom-row factorization $|\{(c, d) \in \{0, \dots, N - 1\}^2 : \gcd(\gcd(c, d), N) = 1\}| = \varphi(N)\,\psi(N)$ (`unimodularRowCount_eq_totient_mul_psi`), and sharp two-sided bounds $N \le \psi(N) \le N^2$ (`le_dedekindPsi`, `dedekindPsi_le_sq`).
2. **Sturm valence slope, prefix truncation, and dimension bound**: monotonicity and quadratic upper bounds (`sturmBasisDim_mono_left`, `sturmBasisDim_le_mul_sq_add_one`, `dedekindPsi_and_sturmBasisDim_le`), together with injectivity of `prefixTruncLinearMap` and finite dimensionality `Module.finrank K M ≤ sturmBasisDim κ N ≤ κ * (N ^ 2 + 1)` on any submodule satisfying the Sturm vanishing law (`sturm_submodule_finrank_bound`).
3. **Closed ground evaluations and hypothesis sharpness**: explicit evaluations at levels $N \in \{1, 2, 3, 4, 6, 12\}$ and weights $\kappa \in \{2, 4, 12\}$, plus sharpness witnesses for $1 \le \kappa$, coprimality in $\psi(m n) = \psi(m)\psi(n)$, and the $+ 1$ offset in `sturmBasisDim`.

**Main declarations**

- `SturmBasisBound.squarefreeRadical`, `SturmBasisBound.dedekindPsi`, `SturmBasisBound.unimodularRowCount`.
- `SturmBasisBound.dedekindPsi_coprime_mul`, `SturmBasisBound.unimodularRowCount_eq_totient_mul_psi`, `SturmBasisBound.le_dedekindPsi`, `SturmBasisBound.dedekindPsi_le_sq`.
- `SturmBasisBound.sturmValenceSlope`, `SturmBasisBound.sturmBasisDim`, `SturmBasisBound.prefixTruncLinearMap`, `SturmBasisBound.sturmBasisSpike`. - `SturmBasisBound.sturm_submodule_finrank_bound`, `SturmBasisBound.dedekindPsi_and_sturmBasisDim_le`.

**Sources**: [Sturm 1987](https://doi.org/10.1007/bfb0072985), *On the congruence of modular forms*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*


### Binary Norm-Form Theta Series: 2D Poisson Functional Equation and Cusp Tail Bounds

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.ThetaPoissonLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/ThetaPoissonLaw.lean) · 1 public theorems · 0 definitions · 275 lines

This module establishes the two-dimensional Poisson summation functional equation and explicit cusp exponential decay estimates for the binary diagonal norm-form theta product attached to a positive integer discriminant parameter `D ≥ 1` and real scale `t > 0`.

**Main declaration**

- `ThetaPoissonLaw.binary_theta_poisson_and_cusp_bounds`: for `1 ≤ D` and `0 < t`, proves the exact transformation identity relating the product of one-dimensional Gaussian theta sums at `(t, D * t)` to `(t * √D)⁻¹` times the dual product at `((D * t)⁻¹, D * (D * t)⁻¹)`, together with the lower bound `1 ≤ θ(t) * θ(D * t)` and explicit cusp tail estimate `θ(t) * θ(D * t) - 1 ≤ 8 * exp(-π * t)` for all `1 ≤ t`.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*


### Character Orthogonality and Gauss-Sum Norm Squared for Primitive Dirichlet Characters

`PaperLib.NumberTheory.ShimuraVariety.UnitaryShimura.WeilGaussNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitaryShimura/WeilGaussNorm.lean) · 6 public theorems · 0 definitions · 296 lines

For a positive modulus $D$ and a complex Dirichlet character $\chi$ modulo $D$, the classical Gauss sum attached to the canonical additive character $a \mapsto \exp(2\pi i a / D)$ on $\mathbb{Z}/D\mathbb{Z}$ governs the root number and functional equation of $L(s, \chi)$ as well as local Weil-index and lattice Gauss-sum norms. When $\chi$ is primitive and $D \ge 2$, the complete character sum over $\mathbb{Z}/D\mathbb{Z}$ vanishes and the Gauss sum has squared Euclidean norm equal to $D$.

**Main declarations**

- `WeilGaussNorm.sum_eq_zero_of_isPrimitive`: complete character-sum orthogonality $\sum_{a \in \mathbb{Z}/D\mathbb{Z}} \chi(a) = 0$ for primitive $\chi$ with $D \ge 2$.
- `WeilGaussNorm.sum_mul_exp_eq_gaussSum_stdAddChar`: identification of the exponential sum $\sum_{a \in \mathbb{Z}/D\mathbb{Z}} \chi(a) \exp(2\pi i a / D)$ with the character Gauss sum attached to the standard additive character on $\mathbb{Z}/D\mathbb{Z}$.
- `WeilGaussNorm.norm_gaussSum_sq_of_isPrimitive`: exact squared-norm identity $\|\tau(\chi)\|^2 = D$ for any primitive complex Dirichlet character modulo $D \ge 1$, proved via discrete Fourier inversion on $\mathbb{Z}/D\mathbb{Z}$.
- `WeilGaussNorm.primitive_char_sum_zero_and_gaussSum_norm_sq`: combined orthogonality and exponential Gauss-sum norm-squared theorem for primitive complex Dirichlet characters of modulus $D \ge 2$.
- `WeilGaussNorm.level_one_gaussSum_and_sum`: sharpness witness at modulus $D = 1$, where every Dirichlet character is primitive with Gauss-sum norm squared $1$ yet has complete character sum equal to $1 \ne 0$.
- `WeilGaussNorm.mod_four_principal_gaussSum_sq`: sharpness witness at composite modulus $D = 4$, where the principal character fails primitivity, has complete character sum $2 \ne 0$, and has vanishing exponential Gauss sum of squared norm $0 \ne 4$.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*


### Unitary `U(1, 1)` Degenerate Principal Series, Siegel–Weil Sections, and Casimir Regularizers

`PaperLib.NumberTheory.ShimuraVariety.UnitarySpecialCycle.KudlaRallisSiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitarySpecialCycle/KudlaRallisSiegel.lean) · 67 public theorems · 21 definitions · 834 lines

This module develops the foundational local and archimedean structures of the Kudla–Rallis–Ichino regularized Siegel–Weil formula for unitary dual reductive pairs `(U(1, 1), U(V))`:

1. **The Quasi-Split Unitary Group `U(1, 1)`, Siegel Parabolic, and Iwasawa Decomposition**: Defines the skew-Hermitian form `u11Form`, the group predicate `IsU11`, Siegel unipotent `siegelUnip b`, Siegel Levi `siegelLevi a`, compact rotation `siegelRot θ`, central phase `siegelCenter α`, Weyl element `siegelWeyl`, Iwasawa height `iwasawaY`, and automorphy factor `autFactor`. Proves the Siegel parabolic semidirect product relation, `P`-equivariance and `K`-invariance of `iwasawaY`, and explicit Iwasawa factorization for `SL_2(ℝ) ⊂ U(1, 1)`.
2. **Degenerate Principal Series `I(s, k)` and Parabolic Siegel–Weil Sections**: Defines `siegelCriticalPoint m = (m - 1) / 2`, the `U(1, 1)` degenerate principal series predicate `IsU11DegeneratePrincipalSeries s k` (and its global `M_2(ℂ)`-quantified counterpart `IsDegeneratePrincipalSeries s k`), spherical and weight-`k` standard flat sections `stdSphericalSection` and `stdWeightSection`, the parabolic Weil action `weilBorelAction`, and the weight-`k` `SO(2)`-eigenfunction parabolic evaluation section `siegelWeilSection`. Proves exact `P`-equivariance, `I_{U(1,1)}(s, k)` membership, right `SO(2)`-weight equivariance, invariance under zero-fixing precompositions, and parabolic Weil intertwining at `s = s_0(m)`.
3. **Maass–Casimir Regularizing Differential Operators**: Defines the radial hyperbolic Casimir operator `hypCasimir f y = -y^2 f''(y)`, the Kudla–Rallis regularizing operator `krRegOp s₁ = hypCasimir - (1/4 - s₁^2)`, the eigenvalue polynomial `krCasimirPoly s₁ s = s₁^2 - s^2`, and iterated regularizers `krIterRegOp`. Proves exact `HasDerivAt` and `deriv` eigenvalue laws on `(y : ℂ)^(s + 1/2)`, exact annihilation of divergent boundary modes `y^(±s₁ + 1/2)`, and formal self-adjointness of `hypCasimir` with respect to `y^(-2) dy` on `(0, ∞)`.

**Public declarations** (extracted from source; the module docstring lists none)

`u11Form`, `IsU11`, `siegelUnip`, `siegelLevi`, `siegelRot`, `siegelCenter`, `siegelWeyl`, `iwasawaY`, `autFactor`, `isU11_one`, `isU11_mul`, `isU11_siegelUnip`, `isU11_siegelLevi`, `isU11_siegelRot`, `isU11_siegelCenter`, `siegelWeyl_eq_u11Form`, `isU11_siegelWeyl`, `siegelUnip_zero`, `siegelUnip_add`, `siegelLevi_one`, `siegelLevi_mul`, `siegelRot_zero`, `siegelRot_add`, `siegelLevi_unip_comm`, `iwasawaY_unip_mul`, `iwasawaY_levi_mul`, `iwasawaY_mul_rot`, `iwasawaY_mul_center`, `iwasawaY_iwasawa`, `iwasawaY_pos_of_isU11`, `autFactor_unip_mul`, `autFactor_levi_mul`, `autFactor_mul_rot`, `iwasawa_factorization_sl2`, `siegelCriticalPoint`, `siegelCriticalPoint_apply`, `IsDegeneratePrincipalSeries`, `IsU11DegeneratePrincipalSeries`, `stdSphericalSection`, `stdWeightSection` …

**Sources**: [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*; [Kudla & Rallis 1994](https://doi.org/10.2307/2118540), *A Regularized Siegel-Weil Formula: The First Term Identity*


### Explicit Siegel-Free Logarithmic-Derivative Bounds for Quadratic Dirichlet L-Functions

`PaperLib.NumberTheory.ShimuraVariety.UnitarySpecialCycle.QuadraticLogDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitarySpecialCycle/QuadraticLogDeriv.lean) · 35 public theorems · 2 definitions · 1,243 lines

Develops explicit, Siegel-free Landau and Polya–Cauchy logarithmic-derivative bounds at `s = 1` for real and imaginary quadratic Dirichlet characters attached to fundamental discriminants, extending `UnitaryShimura.AbelianLogDeriv` and `UnitaryShimura.KroneckerConductor` and linking `|(L'/L)(1, χ_D)|` to discriminant log-scales and Chowla–Selberg periods, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Real Quadratic Fundamental Discriminants and Even Kronecker Characters (`realQuadChar`)**: Defines the canonical primitive even quadratic Dirichlet character `realQuadChar D hD` modulo `D` for every positive fundamental discriminant `D : ℕ` (`Int.IsFundamentalDiscr (D : ℤ)`). Proves `5 ≤ D` for every non-trivial positive fundamental discriminant (`2 ≤ D`), primitivity, quadratic order, even parity, root number `1`, Gauss sum `√D`, positivity on `[1, ∞)`, realness of `logDeriv`, and the sharp effective golden-ratio lower bound `2 / (3 * √D) ≤ 2 * log φ / √D ≤ Re L(1, χ_D)` via `TauCeti.Multiquadratic.two_mul_log_goldenRatio_div_sqrt_le_LFunction_one_re`.
2. **Explicit Polya–Abel Convexity and Cauchy Derivative Bounds at `s = 1`**: Using period-`q` Abel partial summation split at the modulus `q` and elementary telescoping bounds, proves for every non-principal Dirichlet character `χ : DirichletCharacter ℂ q` (`2 ≤ q`):
- `‖χ.LFunction w‖ ≤ 8 * (1 + log q)` on the closed disk `closedBall 1 (2 * (1 + log q))⁻¹`,
- `‖deriv χ.LFunction 1‖ ≤ 16 * (1 + log q) ^ 2` via Cauchy's integral formula.
3. **Unconditional Effective Siegel-Free Bounds and Conditional Zero-Free-Disk Refinements**: Combines the explicit derivative bound with Dirichlet's golden-ratio lower bound to prove the completely effective, Siegel-free inequality `‖logDeriv χ_D.LFunction 1‖ ≤ (8 / log φ) * √|D| * (1 + log |D|) ^ 2` and its explicit integer form `≤ 24 * √|D| * (1 + log |D|) ^ 2` for every fundamental discriminant `D ≠ 1` (both real quadratic `realQuadChar` and imaginary quadratic `quadChar`). Also establishes the optimal `O((1 + log D) ^ 2)` refinement under a zero-free-disk certificate `IsZeroFreeLogDisk`, imprimitive level-raise bounds via `eulerFactorShift`, domination by `quadLogDerivScale`, and a Hasse–Kronecker conductor bridge for abelian CM fields.
4. **Chowla–Selberg Period Bounds and Biquadratic CM Coupling**: Connects `|(logDeriv (quadChar D hD).LFunction 1).re|` directly to `chowlaSelbergLogPeriod D hD`, proving the unconditional effective envelope `|chowlaSelbergLogPeriod D hD - (γ + log(2π / √D))| ≤ 24 * √D * (1 + log D) ^ 2`, two-sided effective bounds on `chowlaSelbergLogPeriod`, and combined biquadratic `(-D₁, -D₁D₂)` envelopes, verified on closed `0`-binder witnesses (`D = 5, 8, 12, 13` and `ℚ(√-3, √5) / ℚ(√5)`).

**Main definitions**

- `realQuadChar`: primitive even quadratic Dirichlet character modulo `D` for a positive fundamental discriminant `D`.
- `effectiveQuadLogDerivBound`: explicit Siegel-free logarithmic-derivative envelope `24 * √D * (1 + log D) ^ 2`.

**Main results**

- `five_le_of_isFundamentalDiscr_pos`, `realQuadChar_isPrimitive`, `realQuadChar_even`, `realQuadChar_LFunction_pos`, `realQuadChar_gaussSum`, `one_third_le_log_goldenRatio`, `two_thirds_div_sqrt_le_realQuadL`.
- `norm_LFunction_le_of_dist_one_le`, `norm_LFunction_one_le`, `norm_deriv_LFunction_one_le`.
- `norm_logDeriv_fundamentalDiscr_one_le`, `norm_logDeriv_realQuadChar_one_le`, `norm_logDeriv_quadChar_one_le`, `norm_logDeriv_realQuadChar_of_zeroFreeDisk`, `norm_logDeriv_changeLevel_realQuadChar_one_le`, `realQuadChar_le_quadLogDerivScale_of_dvd`, `abelian_hasse_conductor_logDeriv_bound`.
- `abs_chowlaSelbergLogPeriod_sub_arch_eq`, `chowlaSelbergLogPeriod_effective_bounds`, `isFundamentalDiscr_neg_mul_of_coprime`, `biquadratic_chowlaSelberg_realQuad_bound`.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Colmez 1993](https://doi.org/10.2307/2946559), *Periodes des Varietes Abeliennes a Multiplication Complexe*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*


### Tiled Generalized Matrix Algebras and Plus-Part Shafarevich–Tate Length Bounds

`PaperLib.NumberTheory.ShimuraVariety.UnitarySpecialCycle.TiledGmaSha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShimuraVariety/UnitarySpecialCycle/TiledGmaSha.lean) · 23 public theorems · 6 definitions · 1,469 lines

Establishes the textbook bridge connecting structural tiled generalized matrix algebras (GMAs) over discrete valuation rings to Jordan–Hölder length bounds on plus-part Shafarevich–Tate and twisted Selmer groups, following J. Bellaïche and G. Chenevier (*Astérisque* **324**, 2009, §§1.3–1.5), H. Hida (*Invent. Math.* **64**, 1981), K. A. Ribet (*Invent. Math.* **34**, 1976), and J. Neukirch, A. Schmidt, and K. Wingberg (*Cohomology of Number Fields*, 2nd ed., Springer, 2008):

1. **Tiled GMA Reducibility Depth over DVRs**: defines `tiledGmaReducibilityLength` and proves exact additivity `length_R(R ⧸ I_red) = length_R(R ⧸ A₀₁) + length_R(R ⧸ A₁₀)` for rank-`2` tiled GMAs with nonzero corners, exact formulas for `depthTiledAlgebra`, `iwahoriTiledAlgebra`, `parabolicTiledAlgebra3`, `fullTiledAlgebra`, and `upperTriangularTiledAlgebra`, and canonical off-diagonal quotient isomorphisms `OffDiagQuot (tiledGma T) I i j ≃ₗ[R] (R ⧸ I)`.
2. **Off-Diagonal Cocycle Injection and `2 * length_{ℤ_ℓ}(plusSha)` Bounds**: combines `ExtensionCocycle` (`totalExtClassHom_injective`, `extClassHom_selmer_length_le`, `discreteExtClassHom_length_le`) and `DvrDualLength` with `EisensteinCongruence` and `HidaCongruenceIdeal` to prove both the two-corner off-diagonal injection bound and the block-determinant congruence bound `tiledGmaReducibilityLength ℤ_[ℓ] T ≤ 2 * len(plusSha)`.
3. **Radical-Level Reduction, $S$-Enlargement, and Minimal-$S_\ell$ Poitou–Tate Transfer**: proves `primesAboveSet E (2 * N * ℓ) = primesAboveSet E (natRadical (2 * N) * ℓ)`, transfers minimal-$S_\ell$ finiteness and cardinality across $S \supseteq S_\ell$ via `TateShafarevichEnlarge` and `ShafarevichDuality`, and bounds `log ℓ * depth` by `2 * log |Sha(S_ℓ)|`.
4. **Multi-Prime Logarithmic Depth Sums and Eigenpacket Aggregation**: bounds finite-prime logarithmic tiled-GMA depth sums via polynomial Hecke-rank packets (`EisensteinCongruenceRank`) and two-family odd-weight supremum aggregation (`EigenpacketSupAgg`).
5. **Ground Non-Vacuity and Sharpness Witnesses**: closed `0`-binder witnesses on `ℤ_[2]` (depth `1 + 2 = 3`, upper-triangular `⊤`-depth, full `0`-depth, parabolic strict gap) and `CyclotomicField 4 ℚ` at `ℓ = 5`, `q = 13`.

**Public declarations** (extracted from source; the module docstring lists none)

`tiledGmaReducibilityLength`, `tiledGmaReducibilityLength_def`, `tiledGmaReducibilityLength_anti`, `tiledGmaReducibilityLength_depthTiled`, `tiledGmaReducibilityLength_depthTiled_dvr_pow`, `tiledGma_fin2_totalReducibilityIdeal_eq`, `dvr_length_quotient_mul`, `tiledGmaReducibilityLength_fin2_add`, `tiledGmaReducibilityLength_canonical_models`, `tiledGmaReducibilityLength_lt_top_of_nonzero_pair`, `tiledGmaFin2OffDiagQuotEquiv`, `tiledGma_fin2_offDiagQuot_and_dual_length`, `tiledGma_fin2_corner_length_le_twistedH1`, `tiledGma_fin2_corner_length_le_twistedSelmer`, `tiledGma_fin2_corner_length_le_continuousH1`, `twistedH1PullbackEquiv`, `twistedH1LocalPullback`, `tiledGma_fin2_reducibilityLength_le_two_mul_plusSha`, `tiledGma_fin2_reducibilityLength_le_two_mul_plusSha_selmer`, `tiledGma_blockDet_reducibilityLength_le_two_mul_plusSha`, `hidaCongruenceIdeal_tiled_comparison`, `primesAboveSet_two_mul_eq_natRadical_mul`, `tiledGma_reducibilityLength_finite_and_log_le_card`, `tiledGma_reducibilityLength_finite_and_log_le_minimal_card_of_h2`, `sum_log_tiledGma_depth_le_two_mul_plusSha_sum`, `sum_log_tiledGma_depth_le_of_polynomial_packets`, `sum_log_depth_eigenpacket_agg_le`

**Sources**: [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Rogawski 1990](https://doi.org/10.1515/9781400882441), *Automorphic Representations of Unitary Groups in Three Variables*


