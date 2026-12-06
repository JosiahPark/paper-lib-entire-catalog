# Blasius Rogawski Eichler Shimura

Area `PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura` of DeepMind's PaperLib: 7 modules, 168 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrauerNesbittReciprocity` | 9 | Dual Eichler–Shimura Reciprocity and Topological Brauer–Nesbitt Reconstruction |
| `EichlerShimuraCongruence` | 20 | Eichler–Shimura Congruence Relations, Kottwitz Equivalence, and Wedderburn Constituent Rigidity |
| `FrobeniusSatakeRamanujan` | 39 | Frobenius–Satake Characteristic Polynomials, Tate Twists, and Ramanujan–Petersson Purity |
| `HeckeSatakeCharpoly` | 48 | Eichler–Shimura Characteristic Polynomials, Reciprocity, and Spherical Satake Factorization |
| `MinusculeSatakeTransform` | 19 | Minuscule Satake Transform Formula, Hecke Commutativity, and Contragredient Evaluation |
| `SphericalMinusculeHecke` | 20 | Minuscule Spherical Hecke Operators and Contragredient Involution for $\mathrm{GL}_n$ |
| `UnitaryEichlerShimura` | 13 | Unitary Eichler–Shimura Congruence, Local Langlands Matching, CM Reciprocity, and Purity |

### Dual Eichler–Shimura Reciprocity and Topological Brauer–Nesbitt Reconstruction

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.BrauerNesbittReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/BrauerNesbittReciprocity.lean) · 9 public theorems · 2 definitions · 800 lines

Building on `EichlerShimuraCongruence`, this module proves contragredient / conjugate-twist reciprocity and dense-locus topological Brauer–Nesbitt reconstruction for representations satisfying Eichler–Shimura congruence relations:

1. **Dual / conjugate operator reciprocity**: contragredient characteristic polynomial reciprocity (`charpoly_smul_dualMap_symm_eq_dualEichlerShimuraPoly`) and Galois-conjugate character-twist reciprocity (`charpoly_equiv_dual_charTwist_eq_dualEichlerShimuraPoly`).
2. **Topological Brauer–Nesbitt reconstruction on dense subsets**: trace, rank, and characteristic polynomial recovery from reversed characteristic polynomials (`trace_eq_of_projectiveCharpolyRev_eq`, `finrank_eq_of_projectiveCharpolyRev_eq`, `charpoly_eq_of_projectiveCharpolyRev_eq`), and dense-locus Brauer–Nesbitt reconstruction for continuous semisimple representations (`nonempty_equiv_of_projectiveCharpolyRev_eqOn_dense`, `nonempty_equiv_of_eichlerShimura_eqOn_dense`).
3. **Non-vacuity & sharpness witnesses**: explicit `GL_2`-type rational witnesses for Kottwitz equivalence, dual reciprocity, and Brauer–Nesbitt equivalence (`exists_eichlerShimura_brauerNesbitt_witness`), and a non-semisimple shear obstruction (`exists_nonSemisimple_eichlerShimura_obstruction_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`charpoly_smul_dualMap_symm_eq_dualEichlerShimuraPoly`, `charpoly_equiv_dual_charTwist_eq_dualEichlerShimuraPoly`, `trace_eq_of_projectiveCharpolyRev_eq`, `finrank_eq_of_projectiveCharpolyRev_eq`, `charpoly_eq_of_projectiveCharpolyRev_eq`, `nonempty_equiv_of_projectiveCharpolyRev_eqOn_dense`, `nonempty_equiv_of_eichlerShimura_eqOn_dense`, `exists_eichlerShimura_brauerNesbitt_witness`, `exists_nonSemisimple_eichlerShimura_obstruction_witness`

**Literature-linked results**

- *theorem, close match* — Contragredient and conjugate-twist reciprocity of Eichler-Shimura characteristic polynomials, dense-locus topological Brauer-Nesbitt reconstruction for semisimple representations, and non-semisimple obstruction witness. (9 declarations; Blasius & Rogawski 1994)

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Blasius & Rogawski 1994](https://doi.org/10.1090/pspum/055.2/1265563), *Zeta functions of Shimura varieties*


### Eichler–Shimura Congruence Relations, Kottwitz Equivalence, and Wedderburn Constituent Rigidity

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.EichlerShimuraCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/EichlerShimuraCongruence.lean) · 20 public theorems · 1 definitions · 894 lines

This module establishes the spectral, exact-sequence, trace-polynomial, and Wedderburn-constituent theorems for linear operators satisfying Eichler–Shimura congruence polynomial relations:

1. **Spectral annihilation & exact sequences**: Satake specialization factoring (`map_evalSatake_eichlerShimuraPoly`), eigenvalue containment (`hasEigenvalue_mem`), characteristic-polynomial divisibility (`charpoly_dvd`), characteristic root containment (`roots_subset`), conjugation invariance (`aeval_conj_equiv`), short exact sequence multiplicativity and annihilation descent (`charpoly_shortExact`, `aeval_shortExact`), splitting (`splits_charpoly`), root-multiset factorization (`charpoly_eq_pow_of_roots`), irreducible power factorization (`exists_charpoly_eq_pow_of_irreducible`), and spectral mapping for characteristic polynomials and traces (`charpoly_aeval`, `trace_aeval`).
2. **Full 4-way Kottwitz equivalence, Satake representation & Wedderburn constituent rigidity**: the general 4-way Kottwitz equivalence (`kottwitz_eichlerShimura_tfae`), the distinct-root eigenspace refinement (`kottwitz_eichlerShimura_distinct_tfae`, and multiplicity-one form `kottwitz_eichlerShimura_multiplicityOne_tfae`), the unramified Satake representation characteristic polynomial (`charpoly_unramifiedSatakeRep`), and Wedderburn central-idempotent block factorization (`wedderburn_charpoly_block_prod`).

**Public declarations** (extracted from source; the module docstring lists none)

`map_evalSatake_eichlerShimuraPoly`, `hasEigenvalue_mem`, `charpoly_dvd`, `roots_subset`, `aeval_conj_equiv`, `charpoly_shortExact`, `aeval_shortExact`, `splits_charpoly`, `charpoly_eq_pow_of_roots`, `exists_charpoly_eq_pow_of_irreducible`, `charpoly_aeval`, `trace_aeval`, `kottwitz_eichlerShimura_tfae`, `kottwitz_eichlerShimura_distinct_tfae`, `kottwitz_eichlerShimura_multiplicityOne_tfae`, `charpoly_unramifiedSatakeRep`, `wedderburnCentralIdempotent`, `wedderburnCentralIdempotent_def`, `wedderburnBlock_invariant`, `wedderburn_charpoly_block_prod`, `wedderburn_charpoly_single_block`

**Literature-linked results**

- *theorem, close match* — Spectral factorization of Eichler-Shimura polynomials under Satake evaluation, short-exact invariance, equivalence with Kottwitz trace conditions, and Wedderburn block characteristic polynomial decompositions. (11 declarations; Kottwitz 1992)

**Sources**: [Kottwitz 1992](https://doi.org/10.1007/bf02100620), *On the λ-adic representations associated to some simple Shimura varieties*; [Blasius & Rogawski 1993](https://doi.org/10.1007/bf01232663), *Motives for Hilbert modular forms*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Frobenius–Satake Characteristic Polynomials, Tate Twists, and Ramanujan–Petersson Purity

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.FrobeniusSatakeRamanujan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/FrobeniusSatakeRamanujan.lean) · 39 public theorems · 4 definitions · 1,391 lines

Building on `HeckeSatakeCharpoly`, `SatakeParameter`, `LFactor`, `WeilDeligne`, `FrobeniusWeight`, `CMConjugateSplitting`, and `WeilNumber`, this module connects the unramified automorphic Satake formalism and the spherical Eichler–Shimura congruence polynomial with local Galois representations, $p$-adic cyclotomic Tate twists, and Deligne $\iota$-punctual Frobenius weights:

1. **Weyl permutation uniqueness (`AlgebraicGeometry`)**: characterizes equality of `Multiset.ofList (List.ofFn x)` via `Equiv.Perm (Fin n)` and proves permutation uniqueness of roots of split monic products over integral domains.
2. **Unramified Frobenius–Satake characteristic polynomials (`HeckeCosetModule`)**: defines `unramifiedSatakeFrobCharpoly s χ μ = ∏ i : I, (X - C (s * (χ (μ i) : k)))`, establishes monicity, evaluation, degree, exact reflection correspondence with `satakeInvLPoly`, and Weyl permutation uniqueness over integral domains.
3. **Spherical Eichler–Shimura matching (`Matrix.GeneralLinearGroup`)**: defines the spherical Satake scaling character `sphericalSatakeScaledChar` and identifies the degree-$n$ reflection of `Representation.weilDeligneInvLFactor` for the associated unramified Satake representation with the specialized `sphericalEichlerShimuraPoly` and `sphericalDualEichlerShimuraPoly`.
4. **Cyclotomic Tate twists (`Representation`, `HeckeCosetModule`)**: defines `localCyclotomicPowChar` from `TauCeti.localCyclotomicCharacter` and proves inertia-kernel containment, reversed characteristic polynomial scaling, monodromy invariance, unramified submodule invariance, and `weilDeligneInvLFactor` / `unramifiedSatakeFrobCharpoly` twist formulas.
5. **Clozel–Harris–Taylor temperedness, weight shifts, and Weil trace bounds (`Module.End`)**: equates $\iota$-punctual purity of weight $n - 1 + w_\xi$ (both pointwise and universally over all embeddings $\iota : E \hookrightarrow \mathbb{C}$) with Satake temperedness, establishes `sqrtQ`-power weight shifts and Weil trace bounds, and proves dual-weight product cancellation.
6. **Quadratic Weil numbers and CM conjugate-place dual purity (`WeilNumber`, `NumberField.IsCMField`)**: bridges `IsWeilQNumber` roots to `IsIotaPunctuallyPure` and combines conjugate prime pairing over split primes in CM fields with contragredient dual purity and weight-shift cancellation.
7. **Nontrivial witnesses**: constructs a CM Satake purity witness on $\mathbb{Q}(i)$ at $\ell = 5$ over $\mathbb{Q}_5$ and a non-tempered Steinberg purity-obstruction witness over $\mathbb{Q}_2$.

**Public declarations** (extracted from source; the module docstring lists none)

`multiset_ofList_ofFn_eq_iff_exists_perm`, `satakeParameters_perm_unique_of_charpoly_eq`, `unramifiedSatakeFrobCharpoly`, `unramifiedSatakeFrobCharpoly_def`, `unramifiedSatakeFrobCharpoly_empty`, `monic_unramifiedSatakeFrobCharpoly`, `eval_unramifiedSatakeFrobCharpoly`, `natDegree_unramifiedSatakeFrobCharpoly`, `unramifiedSatakeFrobCharpoly_eq_reflect_satakeInvLPoly`, `reflect_satakeInvLPoly_eq_unramifiedSatakeFrobCharpoly_one`, `satakeParameters_perm_unique_of_unramifiedSatakeFrobCharpoly_eq`, `sphericalSatakeScaledChar`, `sphericalSatakeScaledChar_def`, `sphericalSatakeScaledChar_apply`, `coe_sphericalSatakeScaledChar_single`, `weilDeligneInvLFactor_eq_satakeInvLPoly_spherical`, `weilDeligneInvLFactor_eq_satakeInvLPoly_sphericalDual`, `localCyclotomicPowChar`, `localCyclotomicPowChar_def`, `localCyclotomicPowChar_apply`, `ker_localCyclotomicCharacter_le_ker_localCyclotomicPowChar`, `projectiveCharpolyRev_charTwist_localCyclotomic`, `isMonodromy_charTwist_localCyclotomic_iff`, `unramifiedMonodromySubmodule_charTwist_localCyclotomic_eq`, `weilDeligneInvLFactor_charTwist_localCyclotomic_unramified`, `reflect_weilDeligneInvLFactor_charTwist_localCyclotomic_unramifiedSatakeRep`, `isIotaPunctuallyPure_iff_satakeTempered_weight`, `isIotaPunctuallyPure_iff_satakeTempered`, `isIotaPunctuallyPure_iff_satakeTempered_of_charpoly_eq`, `forall_isIotaPunctuallyPure_iff_satakeTempered_weight`, `forall_isIotaPunctuallyPure_iff_satakeTempered_of_charpoly_eq`, `norm_pow_sub_one_of_sq_eq`, `isIotaPunctuallyPure_pow_shift_weight`, `isIotaPunctuallyPure_pow_shift_weight_zero`, `norm_trace_le_of_isIotaPunctuallyPure`, `norm_trace_le_of_isIotaPunctuallyPure_of_isAlgClosed`, `norm_mul_eq_one_of_isIotaPunctuallyPure_neg`, `isIotaPunctuallyPure_zpow_smul_neg_weight`, `isIotaPunctuallyPure_of_isWeilQNumber_root`, `conjPlace_dual_purity_prod` …

**Literature-linked results**

- *theorem, close match* — Weyl-permutation uniqueness of Satake parameters, reflection identity with local L-factors, Ramanujan-Petersson trace bounds under iota-punctual purity, CM conjugate-place purity, and Steinberg non-tempered obstruction witness. (9 declarations; Deligne 1980)

**Sources**: [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l-adic lifts of automorphic mod l Galois representations*


### Eichler–Shimura Characteristic Polynomials, Reciprocity, and Spherical Satake Factorization

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.HeckeSatakeCharpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/HeckeSatakeCharpoly.lean) · 48 public theorems · 6 definitions · 1,001 lines

Flags: 1 formalization caveat

Building on `MinusculeSatakeTransform`, this module defines and analyzes the monic degree-$n$ Eichler–Shimura congruence polynomial and its contragredient dual over an arbitrary ring $A$ and over the spherical Hecke algebra $\mathcal{H}(\mathrm{GL}_n(F), K_F; R)$:

1. **Abstract Eichler–Shimura congruence polynomial** (`AlgebraicGeometry.eichlerShimuraPoly`): $H(q, T; X) = \sum_{j=0}^n (-1)^j q^{\binom{j}{2}} T_j X^{n - j}$ together with coefficient, degree, monicity, base-change, and small-rank ($n = 0, 1, 2, 3$) formulas, the quadratic Satake exponent identity $2\binom{j}{2} + j(n - j) = j(n - 1)$, and the Satake factorization `AlgebraicGeometry.evalSatake_eichlerShimuraPoly`.
2. **Contragredient Eichler–Shimura polynomial and exact reciprocity** (`AlgebraicGeometry.dualHeckeCoeffs`, `AlgebraicGeometry.dualEichlerShimuraPoly`): for $T^\vee_j = T_{\mathrm{top}}^{-1} T_{n - j}$, proves both the cleared-denominator ring reciprocity identity `AlgebraicGeometry.dualEichlerShimuraPoly_mul_eq_reflect_scale` and the unit-$q$ formula `AlgebraicGeometry.dualEichlerShimuraPoly_eq_reflect_scale`, plus the inverse Satake factorization `AlgebraicGeometry.evalSatake_dualEichlerShimuraPoly`.
3. **Spherical Hecke Eichler–Shimura polynomials** (`Matrix.GeneralLinearGroup`): `sphericalEichlerShimuraPoly` and `sphericalDualEichlerShimuraPoly`, proving $H_\varpi^\vee(X) = \iota_0(H_\varpi)(X)$ and the universal Satake factorizations $S(H_\varpi)(X) = \prod_{i=0}^{n-1}(X - (\sqrt{q_F})^{n-1} X_i)$ and $S(H_\varpi^\vee)(X) = \prod_{i=0}^{n-1}(X - (\sqrt{q_F})^{n-1} X_i^{-1})$, together with non-vacuity witnesses for $n = 2$ and $n = 3$ ($\mathrm{GL}_2(\mathbb{Q}_2)$ and $\mathrm{GL}_3(\mathbb{Q}_5)$).

**Public declarations** (extracted from source; the module docstring lists none)

`eichlerShimuraPoly`, `eichlerShimuraPoly_def`, `coeff_eichlerShimuraPoly`, `coeff_sub_eichlerShimuraPoly`, `coeff_lead_eichlerShimuraPoly`, `coeff_zero_eichlerShimuraPoly`, `degree_eichlerShimuraPoly_le`, `natDegree_eichlerShimuraPoly_le`, `monic_eichlerShimuraPoly`, `natDegree_eichlerShimuraPoly`, `map_eichlerShimuraPoly`, `eichlerShimuraPoly_zero`, `eichlerShimuraPoly_one`, `eichlerShimuraPoly_two`, `eichlerShimuraPoly_three`, `satakeExponentIdentity`, `satakeExponentIdentity_mul`, `evalSatake_eichlerShimuraPoly`, `dualHeckeCoeffs`, `dualHeckeCoeffs_of_le`, `dualHeckeCoeffs_of_gt`, `dualHeckeCoeffs_zero`, `dualEichlerShimuraPoly`, `dualEichlerShimuraPoly_def`, `coeff_dualEichlerShimuraPoly`, `monic_dualEichlerShimuraPoly`, `natDegree_dualEichlerShimuraPoly`, `map_dualEichlerShimuraPoly`, `dualEichlerShimuraPoly_mul_eq_reflect_scale`, `dualEichlerShimuraPoly_eq_reflect_scale`, `prod_inv_mul_esymm_sub`, `evalSatake_dualEichlerShimuraPoly`, `evalSatake_dualEichlerShimuraPoly_of_units`, `exists_eichlerShimuraPoly_n2_n3_witness`, `sphericalEichlerShimuraPoly`, `sphericalEichlerShimuraPoly_def`, `coeff_sphericalEichlerShimuraPoly`, `degree_sphericalEichlerShimuraPoly_le`, `natDegree_sphericalEichlerShimuraPoly_le`, `monic_sphericalEichlerShimuraPoly` …

**Literature-linked results**

- *theorem, close match* — Monicity, contragredient involution reciprocity, spherical Satake transform factorization into linear Satake factors, and p-adic GL_2/GL_3 witnesses. (8 declarations; Gross 1998)

**Sources**: [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*; [Blasius & Rogawski 1994](https://doi.org/10.1090/pspum/055.2/1265563), *Zeta functions of Shimura varieties*


### Minuscule Satake Transform Formula, Hecke Commutativity, and Contragredient Evaluation

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.MinusculeSatakeTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/MinusculeSatakeTransform.lean) · 19 public theorems · 13 definitions · 1,467 lines

Building on `SphericalMinusculeHecke` and `CartanDecomposition`, this module defines the square-root Borel modular character `Matrix.GeneralLinearGroup.glBorelModulusSqrt`, the normalized spherical Satake transform `Matrix.GeneralLinearGroup.glSphericalSatakeTransform`, and the monomial elementary symmetric sums `elemSymmMonoid` / `elemSymmInvMonoid`, proves:

1. **Commutativity of the spherical Hecke algebra** over every commutative semiring $R$ (`Matrix.GeneralLinearGroup.glSphericalHecke_mul_comm`) via Cartan decomposition and transposition, making `(sphericalAntiInvolution F n).onHeckeRing R` a ring automorphism `Matrix.GeneralLinearGroup.glSphericalInvRingEquiv`.
2. **Minuscule Satake transform formula**: $S(T_\varpi^{(j)}) = (\sqrt{q_F})^{j(n - j)} e_j(X_0, \dots, X_{n-1})$ for all $j \in \mathbb{N}$ (`Matrix.GeneralLinearGroup.satakeTransform_minusculeHeckeElem`).
3. **Contragredient Satake transform formula**: $S\bigl((T_\varpi^{(n)})^{-1} T_\varpi^{(n - j)}\bigr) = S(\iota_0(T_\varpi^{(j)})) = (\sqrt{q_F})^{j(n - j)} e_j(X_0^{-1}, \dots, X_{n-1}^{-1})$ for all $j \le n$ (`Matrix.GeneralLinearGroup.satakeTransform_contragredient_minusculeHeckeElem`).

**Public declarations** (extracted from source; the module docstring lists none)

`glBorelModulusSqrt`, `glBorelModulusSqrt_apply`, `sq_glBorelModulusSqrt_eq_borelModularChar`, `glSphericalSatakeTransform`, `glSphericalSatakeTransform_def`, `glSphericalSatakeTransform_single_smulOrbit`, `glSphericalSatakeTransform_single`, `glSphericalSatakeTransform_single_one`, `elemSymmMonoid`, `elemSymmInvMonoid`, `elemSymmMonoid_zero`, `elemSymmInvMonoid_zero`, `elemSymmMonoid_of_gt`, `elemSymmInvMonoid_of_gt`, `elemSymmMonoid_eq_esymm`, `elemSymmInvMonoid_eq_esymm`, `single_neg_ones_mul_elemSymmMonoid`, `glSphericalHecke_mul_comm`, `glSphericalInvRingEquiv`, `glSphericalInvRingEquiv_apply`, `satakeTransform_minusculeHeckeElem`, `satakeTransform_minusculeHeckeElem_top`, `satakeTransform_minusculeHeckeElem_top_inv`, `satakeTransform_contragredient_minusculeHeckeElem`

**Literature-linked results**

- *theorem, close match* — Commutativity of the spherical Hecke algebra of GL_n over arbitrary commutative semirings and exact Satake transform evaluation on minuscule Hecke operators and their contragredients. (7 declarations; Gross 1998)

**Sources**: [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Minuscule Spherical Hecke Operators and Contragredient Involution for $\mathrm{GL}_n$

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.SphericalMinusculeHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/SphericalMinusculeHecke.lean) · 20 public theorems · 7 definitions · 622 lines

Building directly on the canonical local-field Iwasawa/Cartan infrastructure `Matrix.GeneralLinearGroup.integralSubgroup`, `Matrix.GeneralLinearGroup.isHeckeTriple_integralSubgroup`, `Matrix.GeneralLinearGroup.cartanDiag`, and `HeckeAntiInvolution.inv`, this module constructs the minuscule spherical Hecke operators $T_\varpi^{(j)} \in \mathcal{H}(\mathrm{GL}_n(F), \mathrm{GL}_n(\mathcal{O}_F); R)$, proves that $T_\varpi^{(n)}$ is a unit with explicit inverse $[K_F \varpi_n^{-1} K_F]$, and proves the conjugate-contragredient anti-involution formula $\iota_{\mathrm{inv}}(T_\varpi^{(j)}) = (T_\varpi^{(n)})^{-1} T_\varpi^{(n - j)}$ for all $0 \le j \le n$, all strictly from standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `Matrix.GeneralLinearGroup.minusculeCoweight`: the $j$-th minuscule coweight $(1,\dots,1,0,\dots,0)$ in `Multiplicative (Fin n → ℤ)`.
- `Matrix.GeneralLinearGroup.minusculeDiag`: the minuscule diagonal matrix `cartanDiag ϖ (minusculeCoweight n j)` in `GL (Fin n) F`.
- `Matrix.GeneralLinearGroup.minusculeHeckeElem`: the minuscule spherical Hecke operator $T_\varpi^{(j)}$.
- `Matrix.GeneralLinearGroup.mul_central_single`, `Matrix.GeneralLinearGroup.isUnit_minusculeHeckeElem_top`: central double-coset action and invertibility of $T_\varpi^{(n)}$.
- `Matrix.GeneralLinearGroup.sphericalInv_minusculeHeckeElem`: exact contragredient Hecke identity $\iota_{\mathrm{inv}}(T_\varpi^{(j)}) = (T_\varpi^{(n)})^{-1} T_\varpi^{(n - j)}$ for all $j \le n$.
- `Matrix.GeneralLinearGroup.exists_sphericalMinuscule_gl2_padic_witness`, `Matrix.GeneralLinearGroup.exists_sphericalMinuscule_gl3_contragredient_witness`: non-vacuity witnesses on $\mathrm{GL}_2(\mathbb{Q}_2)$ and $\mathrm{GL}_3(\mathbb{Q}_5)$.

**Literature-linked results**

- *theorem, close match* — Invertibility of the top central minuscule operator, contragredient involution formula on minuscule operators, and explicit p-adic GL_2/GL_3 witnesses. (6 declarations; Cartier 1979)

**Sources**: [Cartier 1979](https://doi.org/10.1090/pspum/033.1/546593), *Representations of p-adic groups: a survey*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*


### Unitary Eichler–Shimura Congruence, Local Langlands Matching, CM Reciprocity, and Purity

`PaperLib.AlgebraicGeometry.BlasiusRogawskiEichlerShimura.UnitaryEichlerShimura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BlasiusRogawskiEichlerShimura/UnitaryEichlerShimura.lean) · 13 public theorems · 4 definitions · 1,484 lines

This module serves as the primary synthesis for the Blasius–Rogawski / Kottwitz / Harris–Taylor / Clozel–Harris–Taylor unitary Eichler–Shimura framework built in `SphericalMinusculeHecke`, `MinusculeSatakeTransform`, `HeckeSatakeCharpoly`, `FrobeniusSatakeRamanujan`, `EichlerShimuraCongruence`, and `BrauerNesbittReciprocity`:

1. **Classical `n = 2` and `n = 3` spherical operator equations**: explicit recovery of $\mathrm{Frob}_w^2 - T_w^{(1)} \mathrm{Frob}_w + q_w T_w^{(2)} = 0$ and $\mathrm{Frob}_w^3 - T_w^{(1)} \mathrm{Frob}_w^2 + q_w T_w^{(2)} \mathrm{Frob}_w - q_w^3 T_w^{(3)} = 0$, plus the exact integer exponent check $\binom{j}{2} + \frac{j(3 - j)}{2} = j$ for $0 \le j \le 3$.
2. **Wedderburn block descent and Kottwitz–Local-Langlands 4-way equivalence**: equivalence between (i) the Kottwitz power-sum trace formula, (ii) the characteristic-polynomial identity $\chi_{\mathrm{Frob}_w} = H_w^m$, (iii) Eichler–Shimura annihilation $H_w(\mathrm{Frob}_w) = 0$ with exact eigenspace dimensions, and (iv) explicit decomposition into $m$ copies of the unramified local Langlands Weil–Deligne constituent $\rho_0$ matching `weilDeligneInvLFactor`.
3. **Complex local `L`-factor weight shift**: exact equality of evaluations at $q_w^{-s}$ and $q_w^{-(s + (1 - n)/2)}$ between the Weil–Deligne inverse `L`-factor of $\rho_0$ and the automorphic inverse Satake `L`-factor.
4. **Geometric Frobenius cyclotomic evaluation and CM conjugate self-duality**: exact evaluation of `localCyclotomicPowChar` at geometric Frobenius lifts (`IsArithFrobeniusLift K_loc Φ⁻¹`) and conjugate-place Eichler–Shimura reciprocity for $\rho^c \simeq \rho^\vee \otimes \varepsilon_\ell^{1 - n}$ over split primes in CM fields.
5. **Clozel–Harris–Taylor Ramanujan–Petersson deduction**: equivalence between universal $\iota$-punctual purity of weight $n - 1 + w_\xi$ and Satake temperedness $|\iota(\alpha_i)| = 1$, together with Weil power-sum trace bounds.
6. **Instantiated non-vacuity witnesses**: concrete `GL_2(ℚ_[5])` and `GL_3(ℚ_[5])` operator witnesses and a rank-3 conjugate-reciprocity witness over `Field.absoluteGaloisGroup ℚ_[5]` at $\ell = 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`satakeExponentIdentity_three_div_two`, `aeval_sphericalEichlerShimuraPoly_two_iff`, `aeval_sphericalEichlerShimuraPoly_three_iff`, `aeval_eq_zero_of_iSupIndep_iSup_eq_top`, `aeval_wedderburnBlocks_iff`, `wedderburnBlocks_charpoly_eichlerShimura_pow`, `unitaryEichlerShimura_kottwitz_localLanglands_tfae`, `weilDeligneInvLFactor_eval_cpow_eq_satakeInvLPoly_shift`, `localCyclotomicPowChar_geomFrob_eq`, `unitaryCM_conjugateSelfDual_eichlerShimura`, `cht_ramanujanPetersson_of_eichlerShimura`, `exists_classical_eichlerShimura_gl2_gl3_operator_witness`, `exists_conjugate_reciprocity_n3_geomFrob_witness`

**Literature-linked results**

- *theorem, close match* — Classical GL_2 and GL_3 Eichler-Shimura equations, equivalence between unitary Eichler-Shimura relations, Kottwitz trace formulas, and unramified local Langlands matching, CM conjugate self-duality, and Ramanujan-Petersson purity. (11 declarations; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l-adic lifts of automorphic mod l Galois representations*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


