# Uniformly S Injective

Area `PaperLib.RingTheory.UniformlySInjective` of DeepMind's PaperLib: 4 modules, 191 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 76 | Uniformly `S`-Torsion Modules, `u`-`S`-Morphisms, and `u`-`S`-Exact Sequences |
| `CommutativeQI` | 5 | Semisimple Modules, Left `QI`-Rings, and Byrd's Theorem for Commutative Rings |
| `Injective` | 63 | Uniformly `S`-Injective, Relatively `u`-`S`-Injective, and `u`-`S`-Semisimple Modules |
| `PseudoInjective` | 47 | Relative Injectivity, Pseudo-Injective Modules, Jain–Singh's Theorem, and Left `QI`-Rings |

### Uniformly `S`-Torsion Modules, `u`-`S`-Morphisms, and `u`-`S`-Exact Sequences

`PaperLib.RingTheory.UniformlySInjective.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniformlySInjective/Basic.lean) · 76 public theorems · 9 definitions · 880 lines

Foundational definitions and permanence results for uniformly $S$-torsion ($u$-$S$-torsion) modules, $u$-$S$-monomorphisms, $u$-$S$-epimorphisms, $u$-$S$-isomorphisms, $u$-$S$-exact and short $u$-$S$-exact sequences, $u$-$S$-split sequences, and $u$-$S$-direct summands over a commutative ring $R$ with respect to a multiplicative submonoid $S \subseteq R$.

**Main declarations**

- `Module.IsUSTorsion`, `Module.isUSTorsion_def`, `Module.isUSTorsion_iff`: modules annihilated uniformly by some element $s \in S$, together with permanence under submonoid enlargement, submodules, quotients, injective preimages, surjective images, linear equivalences, binary and finite products, three-term exact extensions (`Module.IsUSTorsion.of_exact`), and collapse to `Subsingleton` when $S$ consists of units (`Module.isUSTorsion_iff_subsingleton_of_isUnit`).
- `LinearMap.IsUSMono`, `LinearMap.IsUSEpi`, `LinearMap.IsUSIso`, `Module.IsUSIsomorphic`: $u$-$S$-monomorphisms, $u$-$S$-epimorphisms (including the Hom-precomposition criterion `LinearMap.isUSEpi_lcomp_iff`), $u$-$S$-isomorphisms, Zhang--Qi quasi-inverses (`LinearMap.IsUSIso.exists_isUSIso_comp_eq_smul_id`), and the $u$-$S$-isomorphism equivalence relation on $R$-modules.
- `LinearMap.IsUSExact`, `LinearMap.IsUSShortExact`, `LinearMap.IsUSSplit`: $u$-$S$-exact, short $u$-$S$-exact, and $u$-$S$-split sequences, simultaneous uniform annihilator witnesses (`LinearMap.IsUSShortExact.exists_uniform_mem`), and the Kim--Mahdou--Oubouhou--Zhang right $u$-$S$-splitting and direct-sum decomposition theorems (`LinearMap.IsUSShortExact.exists_right_split`, `LinearMap.IsUSShortExact.isUSIsomorphic_prod`).
- `Submodule.IsUSDirectSummand`, `Submodule.isUSDirectSummand_of_isUSSplit_subtype`, `Submodule.isUSDirectSummand_of_isCompl`: $u$-$S$-direct summands of $R$-modules.
- `Module.isUSTorsion_zmod_two_powers_two`, `Module.not_isUSTorsion_int_powers_two`: concrete positive and negative $\mathbb{Z}$-module witnesses with respect to powers of $2$.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Baeck 2023](https://doi.org/10.1007/s13398-023-01514-7), *S-injective modules*


### Semisimple Modules, Left `QI`-Rings, and Byrd's Theorem for Commutative Rings

`PaperLib.RingTheory.UniformlySInjective.CommutativeQI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniformlySInjective/CommutativeQI.lean) · 5 public theorems · 0 definitions · 175 lines

Over an associative unital ring `R`, every semisimple left `R`-module is quasi-injective: any `R`-linear homomorphism from a submodule `K ≤ M` to `M` extends to an endomorphism of `M` by choosing a direct complement of `K`. Consequently, every left `QI`-ring (every quasi-injective left module is injective) is a left `V`-ring, and every commutative left `QI`-ring is von Neumann regular.

**Main declarations**

- `IsSemisimpleModule.isQuasiInjective`: every semisimple left `R`-module is quasi-injective.
- `Ring.IsQIRing.isLeftVRing`: every left `QI`-ring is a left `V`-ring.
- `Ring.IsQIRing.isVonNeumannRegular`: every commutative left `QI`-ring is von Neumann regular.
- `Ring.IsQIRing.not_exists_isOrthogonalIdempotentSeq`: a commutative left `QI`-ring admits no infinite sequence of nonzero pairwise orthogonal idempotents.
- `Ring.isQIRing_iff_isSemisimpleRing`: Byrd's theorem—a commutative ring `R` is a left `QI`-ring if and only if `R` is semisimple.

**Sources**: [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Byrd 1972](https://doi.org/10.1090/s0002-9939-1972-0310009-7), *Rings Whose Quasi-Injective Modules are Injective*


### Uniformly `S`-Injective, Relatively `u`-`S`-Injective, and `u`-`S`-Semisimple Modules

`PaperLib.RingTheory.UniformlySInjective.Injective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniformlySInjective/Injective.lean) · 63 public theorems · 6 definitions · 893 lines

Over a commutative ring $R$ in universe `u` with a multiplicative submonoid $S \subseteq R$, this module develops universal left $u$-$S$-exactness of contravariant $\mathrm{Hom}_R(-, E)$, uniformly $S$-injective modules (`Module.IsUSInjective`) with the Qi--Kim--Wang--Chen--Zhao four-way characterization and maximal- and prime-ideal local-global criteria for `Module.Injective`, Adarbeh--Saleh relative $u$-$S$-injectivity (`Module.IsUSRelInjective`) and $u$-$S$-quasi-injectivity (`Module.IsUSQuasiInjective`) with two-step direct-sum filtration permanence, $u$-$S$-semisimple modules and rings (`Module.IsUSSemisimpleModule`, `Ring.IsUSSemisimpleRing`), and separating $\mathbb{Z}$-module benchmarks.

**Main declarations**

- `LinearMap.IsUSShortExact.isUSMono_lcomp`, `LinearMap.IsUSShortExact.isUSExact_lcomp`, `Module.IsUSInjective`, `Module.isUSInjective_tfae`, `Module.Injective.instIsUSInjective`, `Module.IsUSInjective.of_isUSTorsion`, `Module.isUSInjective_iff_injective_of_isUnit`, `Module.IsUSIsomorphic.isUSInjective_iff`, `Module.isUSInjective_prod_iff`, `Module.IsUSInjective.isUSSplit_of_isUSMono`, `Module.injective_iff_forall_isMaximal_isUSInjective`, `Module.injective_iff_forall_isPrime_isUSInjective`.
- `Module.IsUSRelInjective`, `Module.IsUSQuasiInjective`, `Module.isUSRelInjective_tfae`, `Module.isUSQuasiInjective_tfae`, `Module.IsUSInjective.instIsUSRelInjective`, `Module.IsUSInjective.instIsUSQuasiInjective`, `Module.IsRelInjective.isUSRelInjective`, `Module.IsQuasiInjective.isUSQuasiInjective`, `Module.IsUSIsomorphic.isUSRelInjective_congr`, `Module.IsUSIsomorphic.isUSQuasiInjective_iff`, `Module.isUSRelInjective_prod_right_iff`, `Module.isUSRelInjective_prod_left_iff`, `Module.isUSQuasiInjective_prod_iff`, `Module.IsUSQuasiInjective.prod_self`, `Module.IsUSQuasiInjective.pi_fin`.
- `Module.IsUSSemisimpleModule`, `Module.isUSSemisimpleModule_iff_forall_submodule`, `Module.IsUSSemisimpleModule.instIsUSQuasiInjective`, `Module.IsUSSemisimpleModule.of_surjective`, `Ring.IsUSSemisimpleRing`, `IsSemisimpleRing.isUSSemisimpleRing`, `Ring.isUSSemisimpleRing_tfae`.
- `Module.isUSQuasiInjective_int_nonZeroDivisors`, `Ideal.isMaximal_span_two_int`, `Module.isUSQuasiInjective_zmod_two_span_two`, `Module.not_isUSInjective_zmod_two_span_two`.

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Baeck 2023](https://doi.org/10.1007/s13398-023-01514-7), *S-injective modules*


### Relative Injectivity, Pseudo-Injective Modules, Jain–Singh's Theorem, and Left `QI`-Rings

`PaperLib.RingTheory.UniformlySInjective.PseudoInjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniformlySInjective/PseudoInjective.lean) · 47 public theorems · 7 definitions · 783 lines

Over an associative unital ring `R` in universe `u`, this module develops the classical module- and ring-theoretic hierarchy surrounding relative injectivity, pseudo-injectivity, and left `QI`-rings:

1. **Azumaya–Harada relative injectivity (`Module.IsRelInjective`)**: `M`-injectivity of a left `R`-module `E` via extension along submodule inclusions (`LinearMap.IsRelInjective`), equivalence with extension along arbitrary `R`-linear monomorphisms into `M` (`Module.isRelInjective_iff_forall_injective`), identification of self-relative injectivity with quasi-injectivity (`Module.isQuasiInjective_iff_isRelInjective_self`), permanence under monomorphisms/retracts/summands/`LinearEquiv`, and the **Azumaya–Harada finite direct-sum theorem** (`Module.isRelInjective_prod_right_iff`, `Module.isRelInjective_prod_left_iff`) with corollaries on finite powers `Fin n → M` and direct products of quasi-injective modules (`Module.isQuasiInjective_prod_iff`, `Module.IsQuasiInjective.prod_self`, `Module.IsQuasiInjective.pi_fin`).
2. **Pseudo-injective modules (`Module.IsPseudoInjective`) and Jain–Singh's theorem**: extension of submodule monomorphisms to endomorphisms, general monomorphism lifting (`Module.isPseudoInjective_iff_forall_injective`), left invertibility of injective endomorphisms (`Module.IsPseudoInjective.exists_leftInverse_of_injective`), permanence under retracts, direct summands, and binary product factors, graph-monomorphism descent from `M × E` to `Module.IsRelInjective R M E` (`Module.IsPseudoInjective.isRelInjective_of_prod`), **Jain–Singh's square and finite-power characterizations of quasi-injectivity** (`Module.isQuasiInjective_iff_isPseudoInjective_prod`, `Module.isQuasiInjective_iff_isPseudoInjective_pi`), and concrete witnesses over `ℤ` (`Module.isPseudoInjective_int_zmod_four`, `Module.not_isPseudoInjective_int_prod_int`).
3. **Left `QI`-rings (`Ring.IsQIRing`)**: Boyle's rings over which every quasi-injective left module is injective, Osofsky semisimple instance (`IsSemisimpleRing.instIsQIRing`), `RingEquiv` invariance (`RingEquiv.isQIRing_iff`), quasi-injectivity of fully invariant submodules of injective modules (`Submodule.IsFullyInvariant.isQuasiInjective_of_injective`), the three-way characterization (`Ring.isQIRing_tfae`) via binary products of quasi-injective modules and complementation of fully invariant submodules of injective modules (using the Johnson–Wong theorem), and concrete witnesses on `ℚ` and `ℤ` (`Ring.isQIRing_rat`, `Ring.not_isQIRing_int`).

**Main declarations**

- `Module.IsRelInjective`, `Module.isRelInjective_iff_forall_injective`, `Module.isQuasiInjective_iff_isRelInjective_self`, `Module.Injective.instIsRelInjective`, `LinearEquiv.isRelInjective_left_iff`, `LinearEquiv.isRelInjective_right_iff`, `Module.isRelInjective_prod_right_iff`, `Module.isRelInjective_prod_left_iff`, `Module.IsRelInjective.pi_fin_left`, `Module.IsRelInjective.pi_fin_right`, `Module.isQuasiInjective_prod_iff`, `Module.IsQuasiInjective.prod_self`, `Module.IsQuasiInjective.pi_fin`.
- `Module.IsPseudoInjective`, `Module.isPseudoInjective_iff_forall_injective`, `Module.IsQuasiInjective.instIsPseudoInjective`, `LinearEquiv.isPseudoInjective_iff`, `Module.IsPseudoInjective.of_leftInverse`, `Module.IsPseudoInjective.of_isCompl`, `Module.IsPseudoInjective.prod_left`, `Module.IsPseudoInjective.prod_right`, `Module.IsPseudoInjective.exists_leftInverse_of_injective`, `Module.IsPseudoInjective.isRelInjective_of_prod`, `Module.isQuasiInjective_iff_isPseudoInjective_prod`, `Module.isQuasiInjective_iff_isPseudoInjective_pi`, `Module.isPseudoInjective_int_zmod_four`, `Module.not_isPseudoInjective_int_prod_int`.
- `Ring.IsQIRing`, `IsSemisimpleRing.instIsQIRing`, `RingEquiv.isQIRing_iff`, `Submodule.IsFullyInvariant.isQuasiInjective_of_injective`, `Ring.isQIRing_iff_forall_isQuasiInjective_prod`, `Ring.isQIRing_iff_forall_isFullyInvariant_exists_isCompl`, `Ring.forall_isQuasiInjective_prod_iff_forall_isFullyInvariant_exists_isCompl`, `Ring.isQIRing_tfae`, `Ring.isQIRing_rat`, `Ring.not_isQIRing_int`.

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Tsukerman 1970](https://doi.org/10.1007/bf01093119), *Pseudo-injective modules and self-pseudo-injective rings*; [Byrd 1972](https://doi.org/10.1090/s0002-9939-1972-0310009-7), *Rings Whose Quasi-Injective Modules are Injective*


