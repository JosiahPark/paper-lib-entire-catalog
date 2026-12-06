# Nilpotent

Area `PaperLib.RingTheory.Nilpotent` of DeepMind's PaperLib: 13 modules, 601 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FrobeniusIso` | 95 | Quillen `F`-Isomorphisms of Rings and Algebras |
| `HeisenbergAlgebra` | 65 | Strictly Upper-Triangular Subalgebras and the Associative Heisenberg Matrix Algebra |
| `IReversible` | 19 | I-Reversible Rings, Idempotent Corners, Direct Products, and Upper-Triangular Matrices |
| `IdealChain` | 32 | Ideal Nilpotency Indices, Relative Characteristics, and CNC Ideal Chains |
| `Levitzki` | 37 | Locally Nilpotent Ideals, the Levitzki Radical, and Kőthe's Upper Nilradical |
| `MonoidAlgebraIdeal` | 30 | Extended Ideals and CNC Ideal Chains in Monoid and Group Algebras |
| `NilIdeal` | 19 | Nil Ideals, Unit Reflection, and Product Quotient Isomorphisms |
| `Nilperiod` | 21 | Nilperiod Rings, Non-Unital NI-Rings, and the Nilperiod-NI Conjecture |
| `NilpotencyClass` | 65 | Nilpotency Class, Unipotent Geometric Inverses, and Corner Compatibility |
| `PrimeRadical` | 47 | McCoy `m`-Systems, Strongly Nilpotent Elements, and the Baer–McCoy Prime Radical |
| `QuadraticResidues` | 35 | Quadratic Residue Units, Solution Fibers, and Direct Products |
| `ReducedHierarchy` | 77 | Symmetric, Reversible, Semicommutative, `2`-Primal, and NI Rings |
| `UpperTriangular` | 59 | Strictly Block-Triangular Matrices, Nilpotency Bounds, and Triangular Invertibility |

### Quillen `F`-Isomorphisms of Rings and Algebras

`PaperLib.RingTheory.Nilpotent.FrobeniusIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/FrobeniusIso.lean) · 95 public theorems · 10 definitions · 1,057 lines

This module develops Quillen's theory of characteristic-`p` `F`-monomorphisms, `F`-epimorphisms, and `F`-isomorphisms of commutative semirings, commutative rings, and commutative algebras, proved unconditionally under standard Lean axioms and bridging to `RingHom.Radicial`, `IsPRadical`, `PrimeSpectrum`, reduced rings, `TrivSqZeroExt`, and Serre-perfect rings:

1. **`F`-monomorphisms, `F`-epimorphisms, and `F`-isomorphisms**:
- `PaperLib.RingHom.IsFMono`, `PaperLib.RingHom.IsFEpi`, and `PaperLib.RingHom.IsFIso` over commutative semirings, with kernel-nilradical characterization `PaperLib.RingHom.isFMono_iff_ker_le_nilradical`, `IsPRadical` bridge `PaperLib.RingHom.isFIso_iff_isPRadical` for `1 < p`, reduced-source injectivity characterization `PaperLib.RingHom.isFMono_iff_injective_of_isReduced`, `AlgHom` bridges (`PaperLib.AlgHom.IsFMono`, `PaperLib.AlgHom.IsFEpi`, `PaperLib.AlgHom.IsFIso`), and subring/subalgebra inclusion characterizations (`PaperLib.Subring.isFIso_subtype_iff`, `PaperLib.Subalgebra.isFIso_val_iff`).
2. **Functoriality, Frobenius morphisms, and 2-out-of-3 cancellation**:
- Identity, isomorphism, injectivity/surjectivity bridges, composition closure, left cancellation for `IsFMono`, right cancellation for `IsFEpi`, `IsFIso` of `frobenius` and `iterateFrobenius` in exponential characteristic `p`, and full 2-out-of-3 cancellation for `IsFIso` in prime characteristic `p` (`PaperLib.RingHom.IsFIso.isFMono_of_comp`, `PaperLib.RingHom.IsFIso.of_comp_left`, `PaperLib.RingHom.IsFIso.of_comp_right`).
3. **Integrality, radiciality, and spectral homeomorphisms**:
- Every `F`-epimorphism with `0 < p` is integral (`PaperLib.RingHom.IsFEpi.isIntegral`).
- Every `F`-epimorphism into a ring of prime characteristic `p` is radicial (`PaperLib.RingHom.IsFEpi.radicial`).
- Every `F`-isomorphism with `0 < p` induces a Zariski homeomorphism on prime spectra (`PaperLib.RingHom.IsFIso.isHomeomorph_comap`) and, in prime characteristic `p`, a universal spectral homeomorphism (`PaperLib.RingHom.IsFIso.isHomeomorph_comap_tensorProduct`).
4. **Universal hom-set properties into reduced and perfect rings**:
- Precomposition along an `F`-epimorphism into any reduced characteristic-`p` ring is injective (`PaperLib.RingHom.IsFEpi.comp_injective_of_isReduced`).
- Precomposition along an `F`-isomorphism with target of prime characteristic `p` into any perfect characteristic-`p` ring (or reduced characteristic-`p` ring with surjective Frobenius) is bijective, packaged as explicit inverse homomorphisms and equivalences (`PaperLib.RingHom.IsFIso.liftPerfect`, `PaperLib.RingHom.IsFIso.compEquivPerfect`, `PaperLib.RingHom.IsFIso.comp_bijective_of_perfectRing`, `PaperLib.RingHom.IsFIso.comp_bijective_of_surjective_frobenius`, `PaperLib.AlgHom.IsFIso.compEquivPerfect`).
5. **Trivial square-zero extensions and separation theorems**:
- For any module `M` over `A`, `TrivSqZeroExt.fstHom R A M` is `IsFIso p` for all `p : ℕ` (`PaperLib.TrivSqZeroExt.isFIso_fstHom`) and non-injective when `Nontrivial M` (`PaperLib.TrivSqZeroExt.not_injective_fstHom`).
- General polynomial Frobenius non-surjectivity, diagonal non-`F`-epimorphism, and product projection non-`F`-monomorphism separation theorems over arbitrary nontrivial rings, together with explicit `ZMod 2` instances.

**Main definitions**

- `PaperLib.RingHom.IsFMono`, `PaperLib.RingHom.IsFEpi`, `PaperLib.RingHom.IsFIso`: `F`-monomorphisms, `F`-epimorphisms, and `F`-isomorphisms of commutative semiring homomorphisms.
- `PaperLib.AlgHom.IsFMono`, `PaperLib.AlgHom.IsFEpi`, `PaperLib.AlgHom.IsFIso`: `AlgHom` counterparts.
- `PaperLib.RingHom.IsFIso.liftPerfect`, `PaperLib.RingHom.IsFIso.compEquivPerfect`: canonical lift and hom-set bijection into Serre-perfect rings of prime characteristic `p`.
- `PaperLib.AlgHom.IsFIso.liftPerfect`, `PaperLib.AlgHom.IsFIso.compEquivPerfect`: `R`-algebra lift and hom-set bijection into Serre-perfect `R`-algebras.

**Main results**

- `PaperLib.RingHom.isFMono_iff_ker_le_nilradical`, `PaperLib.RingHom.isFIso_iff_isPRadical`, `PaperLib.RingHom.isFMono_iff_injective_of_isReduced`, `PaperLib.Subring.isFIso_subtype_iff`, `PaperLib.Subalgebra.isFIso_val_iff`.
- `PaperLib.RingHom.IsFMono.comp`, `PaperLib.RingHom.IsFMono.of_comp`, `PaperLib.RingHom.IsFEpi.comp`, `PaperLib.RingHom.IsFEpi.of_comp_right`, `PaperLib.RingHom.IsFIso.comp`, `PaperLib.RingHom.IsFIso.frobenius`, `PaperLib.RingHom.IsFIso.iterateFrobenius`, `PaperLib.RingHom.IsFIso.isFMono_of_comp`, `PaperLib.RingHom.IsFIso.of_comp_left`, `PaperLib.RingHom.IsFIso.of_comp_right`.
- `PaperLib.RingHom.IsFEpi.isIntegral`, `PaperLib.RingHom.IsFEpi.radicial`, `PaperLib.RingHom.IsFIso.isHomeomorph_comap`, `PaperLib.RingHom.IsFIso.isHomeomorph_comap_tensorProduct`.
- `PaperLib.RingHom.IsFEpi.ext_of_isReduced`, `PaperLib.RingHom.IsFEpi.comp_injective_of_isReduced`, `PaperLib.RingHom.IsFIso.comp_bijective_of_perfectRing`, `PaperLib.RingHom.IsFIso.comp_bijective_of_surjective_frobenius`, `PaperLib.AlgHom.IsFEpi.comp_injective_of_isReduced`, `PaperLib.AlgHom.IsFIso.comp_bijective_of_perfectRing`.
- `PaperLib.TrivSqZeroExt.isFIso_fstHom`, `PaperLib.TrivSqZeroExt.not_injective_fstHom`, `PaperLib.DualNumber.isFIso_fstHom_zmodTwo`, `PaperLib.DualNumber.not_injective_fstHom_zmodTwo`, `PaperLib.RingHom.not_surjective_frobenius_polynomial`, `PaperLib.RingHom.isFIso_frobenius_polynomial_zmodTwo`, `PaperLib.RingHom.not_surjective_frobenius_polynomial_zmodTwo`, `PaperLib.RingHom.isFMono_algebraMap_prod`, `PaperLib.RingHom.not_isFEpi_algebraMap_prod`, `PaperLib.RingHom.isFMono_and_not_isFEpi_algebraMap_zmodTwo_prod`, `PaperLib.RingHom.isFEpi_fst_prod`, `PaperLib.RingHom.not_isFMono_fst_prod`, and `PaperLib.RingHom.isFEpi_and_not_isFMono_fst_zmodTwo_prod`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Strictly Upper-Triangular Subalgebras and the Associative Heisenberg Matrix Algebra

`PaperLib.RingTheory.Nilpotent.HeisenbergAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/HeisenbergAlgebra.lean) · 65 public theorems · 19 definitions · 1,077 lines

This module constructs the non-unital subring and subalgebra of strictly upper-triangular `n × n` matrices and develops the structure theory of the associative `n × n` Heisenberg matrix algebra: strictly upper-triangular matrices supported in the first row and last column. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.strictlyUpperSubring`, `Matrix.strictlyUpperSubalgebra`, `Matrix.strictlyUpperMatrixAlgebra`, `Matrix.strictlyUpperUnit`, `Matrix.strictlyUpperPairs`: strictly upper-triangular matrix subrings and subalgebras, elementary matrix units, and upper index pairs.
- `Matrix.IsHeisenbergMatrix`, `Matrix.heisenbergSubring`, `Matrix.heisenbergSubalgebra`, `Matrix.heisenbergToStrictlyUpper`: the associative `n × n` Heisenberg matrix predicate, non-unital subring, non-unital subalgebra, and canonical embedding.
- `Matrix.heisenbergInteriorFinset`, `Matrix.heisenbergElem`, `Matrix.heisenbergRowUnit`, `Matrix.heisenbergColUnit`, `Matrix.heisenbergCornerUnit`: interior index set, coordinate parametrization, and first-row, last-column, and corner basis units.
- `Matrix.heisenbergCornerHom`, `Matrix.centerHeisenbergLinearEquiv`, `Matrix.heisenbergAntiTranspose`, `Matrix.heisenbergSubalgebraThreeEquivTauCeti`: the corner embedding into the center, center linear isomorphism, antitranspose involution, and canonical linear isomorphism at `n = 3` with `TauCeti.heisenberg`.

**Main results**

- `Matrix.eq_sum_strictlyUpperUnit`, `Matrix.strictlyUpper_corner_mul_eq_zero`, `Matrix.mem_center_strictlyUpperSubring_iff`: matrix-unit decomposition and the corner center characterization of `Matrix.strictlyUpperSubring`.
- `Matrix.IsHeisenbergMatrix.mul_apply_eq_zero_of_not_corner`, `Matrix.IsHeisenbergMatrix.mul_mul_eq_zero`, `Matrix.IsHeisenbergMatrix.antitranspose`: closure, two-step nilpotency (`X * Y * Z = 0`), and antitranspose symmetry.
- `Matrix.heisenbergSubalgebra_mul_apply_corner`, `Matrix.heisenbergSubalgebra_mul_eq_smul_corner`, `Matrix.heisenbergRowUnit_mul_eq_smul_corner`, `Matrix.mul_heisenbergColUnit_eq_smul_corner`: bilinear corner multiplication formula and basis-unit multiplication laws.
- `Matrix.mem_center_heisenbergSubalgebra_iff`, `Matrix.coe_center_heisenbergSubalgebra_eq_range`, `Matrix.mul_mem_center_heisenbergSubalgebra`, `Matrix.coe_heisenbergSubalgebraThreeEquivTauCeti`: center characterization, centrality of products, and preservation of underlying matrices under the `n = 3` isomorphism.

**Literature-linked results**

- *theorem, broader than source* — Proves nilpotency of class 3 (`abc = 0`) of the Heisenberg algebra, the corner-entry product formula, identification of its center with corner matrices, and equivalence of the `3 × 3` case with the canonical model. (7 declarations; Lam 2001; Bourbaki 1998)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### I-Reversible Rings, Idempotent Corners, Direct Products, and Upper-Triangular Matrices

`PaperLib.RingTheory.Nilpotent.IReversible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/IReversible.lean) · 19 public theorems · 1 definitions · 572 lines

This module develops the class of *I-reversible* (idempotent-reversible) rings introduced by Khurana–Khurana (2020) as a noncommutative generalization of Cohn's reversible rings: a magma with zero `R` is I-reversible if whenever `a * b` is a nonzero idempotent, `b * a` is also idempotent. Together with Cohn's idempotent characterization of reversibility (`a * b` idempotent implies `b * a` idempotent, including `a * b = 0`), we establish permanence under injective homomorphisms, multiplicative and ring equivalences, subsemirings, subrings, and opposite rings; prove the corner reversibility and central-idempotent splitting theorems of Khurana–Khurana; characterize I-reversibility of direct products of nontrivial rings and of `n × n` upper-triangular matrix subrings `Matrix.upperTriangularSubring (Fin n) R` for `1 < n`; and exhibit concrete `[Nontrivial]` separation witnesses over `ℤ`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Ring.IsIReversible`: typeclass for a magma with zero `R` in which `b * a` is idempotent whenever `a * b` is a nonzero idempotent.

**Main results**

- `Ring.isIReversible_iff`, `Ring.isIdempotentElem_and_mul_ne_zero_comm`, `Ring.isReversible_iff_isIdempotentElem_mul_comm`, `Ring.isIReversible_of_isReversible`, `Ring.IsReversible.toIsIReversible`, `Ring.isIReversible_of_idempotent_eq_zero_or_one`, `Ring.instIsIReversibleOfSubsingleton`: basic characterizations, Cohn's idempotent criterion for reversibility, and the trivial-idempotent criterion.
- `Ring.IsIReversible.of_injective`, `MulEquiv.isIReversible_iff`, `RingEquiv.isIReversible_iff`, `Subsemiring.instIsIReversible`, `Subring.instIsIReversible`, `Ring.instIsIReversibleMulOpposite`, `MulOpposite.isIReversible_iff`: permanence under injective multiplicative zero-preserving homomorphisms, equivalences, subsemirings, subrings, and opposite rings.
- `IsIdempotentElem.isReversible_corner_of_isIReversible`, `Ring.isReversible_of_isIReversible_of_central_idempotent`, `Prod.isIReversible_iff_of_nontrivial`: corner reversibility, central-idempotent splitting, and characterization of I-reversible direct products of nontrivial rings.
- `Matrix.not_isReversible_upperTriangularSubring_of_two_le`, `Matrix.isIReversible_upperTriangularSubring_two`, `Matrix.not_isIReversible_upperTriangularSubring_of_three_le`, `Matrix.isIReversible_upperTriangularSubring_iff`: exact `n = 2` upper-triangular matrix criterion for I-reversibility.
- `Matrix.isIReversible_and_not_isReversible_upperTriangularSubring_two_int`, `Matrix.not_isIReversible_upperTriangularSubring_three_int`, `Matrix.not_isIReversible_upperTriangularSubring_two_prod_int`: concrete `[Nontrivial]` separation witnesses over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves closure and corner-ring properties of I-reversible rings, direct-product characterization, and the exact threshold `n ≤ 2` for upper triangular matrix rings over domains. (8 declarations; Khurana & Khurana 2020; Cohn 1999)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*; [Khurana & Khurana 2020](https://doi.org/10.1142/s0219498820500760), *I-Reversible rings*; [Cohn 1999](https://doi.org/10.1112/s0024609399006116), *Reversible Rings*


### Ideal Nilpotency Indices, Relative Characteristics, and CNC Ideal Chains

`PaperLib.RingTheory.Nilpotent.IdealChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/IdealChain.lean) · 32 public theorems · 7 definitions · 547 lines

Flags: 3 formalization caveats

This module develops ideal nilpotency indices `Ideal.nilpotencyClass N`, relative nilpotency indices `Ideal.relNilpotencyClass I J`, relative characteristics `Ideal.relChar I J`, quotient-ideal characterizations, nil ideal chains `Ideal.IsNilChain N`, Chain-Nilpotent-Characteristic (CNC) ideal chains `Ideal.IsCNCChain N`, chain characteristic products `Ideal.chainCharProd N`, and nilpotent-power chains `Ideal.powChain N k`, together with a concrete `[Nontrivial]` witness on `ZMod 125`.

**Main declarations**

- `Ideal.nilpotencyClass`, `Ideal.nilpotencyClass_def`, `Ideal.pow_nilpotencyClass`, `Ideal.IsNilpotent.nilpotencyClass_le_iff`, `Ideal.IsNilpotent.lt_nilpotencyClass_iff`, `Ideal.nilpotencyClass_span_singleton`: nilpotency index of an ideal and coincidence with element nilpotency class on principal ideals.
- `Ideal.relNilpotencyClass`, `Ideal.relNilpotencyClass_def`, `Ideal.two_le_relNilpotencyClass`, `Ideal.pow_relNilpotencyClass_le`, `Ideal.relNilpotencyClass_le`, `Ideal.relChar`, `Ideal.relChar_def`, `Ideal.one_le_relChar`, `Ideal.relChar_smul_mem`, `Ideal.relChar_dvd_of_smul_mem`, `Ideal.relNilpotencyClass_le_of_dvd_relChar`, `Ideal.pow_map_quotient_eq_bot_iff`, `Ideal.nsmul_map_quotient_eq_zero_iff`: relative nilpotency indices, relative characteristics, and quotient-ideal characterizations.
- `Ideal.IsNilChain`, `Ideal.isNilChain_def`, `Ideal.isNilChain_iff`, `Ideal.IsNilChain.antitone`, `Ideal.IsNilChain.isNilpotent_apply`, `Ideal.IsNilChain.isNil_apply`, `Ideal.IsCNCChain`, `Ideal.isCNCChain_def`, `Ideal.isCNCChain_iff`, `Ideal.chainCharProd`, `Ideal.chainCharProd_def`: nil ideal chains, CNC ideal chains, and chain characteristic products.
- `Ideal.powChain`, `Ideal.powChain_def`, `Ideal.powChain_apply`, `Ideal.isNilChain_powChain`, `Ideal.isCNCChain_powChain`, `Ideal.isCNCChain_powChain_of_natCast_mem`, `Ideal.chainCharProd_powChain_dvd`, `Ideal.chainCharProd_powChain_dvd_of_natCast_mem`: nilpotent-power ideal chains and characteristic divisibility bounds.
- `Ideal.zmod_125_cnc_chain_witness`: concrete `[Nontrivial]` 3-step CNC-chain witness on `ZMod 125`.

**Literature-linked results**

- *theorem, broader than source* — Proves guarded characterizations of `nilpotencyClass`, `relNilpotencyClass`, and `relChar`, nilpotency of every step in a finite nil chain, and CNC properties of ideal power chains. (9 declarations; Lam 2001; Gardner & Wiegandt 2003)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*


### Locally Nilpotent Ideals, the Levitzki Radical, and Kőthe's Upper Nilradical

`PaperLib.RingTheory.Nilpotent.Levitzki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/Levitzki.lean) · 37 public theorems · 5 definitions · 701 lines

We develop locally nilpotent ideals, Kőthe's nil-sum property, Levitzki's locally nilpotent sum theorem, the Levitzki locally nilpotent radical, Kőthe's upper nilradical, the four-tier noncommutative radical chain, noncommutative Levitzki's theorem for left Noetherian rings, and Artinian radical collapse:

1. **Locally nilpotent ideals and sum theorems (`Ideal.IsLocallyNilpotent`)**:
- Definition, monotonicity, and bridges between nilpotent ideals, locally nilpotent ideals, and nil ideals (`Ideal.isLocallyNilpotent_bot`, `Ideal.IsLocallyNilpotent.mono`, `Ideal.IsLocallyNilpotent.isNilpotent_of_mem`, `Ideal.IsLocallyNilpotent.of_isNilpotent`).
- Kőthe's nil-sum property `Ideal.isNilpotent_mem_sup` for the sum of a two-sided nil ideal and a nil left ideal, and Levitzki's locally nilpotent sum theorem `Ideal.IsLocallyNilpotent.sup` for the sum of a locally nilpotent two-sided ideal and a locally nilpotent left ideal.
2. **Levitzki radical, Kőthe upper nilradical, and the four-tier radical chain**:
- `Ring.levitzkiRadical` and `Ring.upperNilradical` with their greatest-ideal characterizations (`Ring.le_levitzkiRadical_iff`, `Ring.le_upperNilradical_iff`), self-closure theorems (`Ring.isLocallyNilpotent_levitzkiRadical`, `Ring.isNilpotent_of_mem_upperNilradical`), and two-sided semiprimality `Ring.instIsTwoSidedSemiprimeLevitzkiRadical`.
- The global four-tier chain `Ring.primeRadical R ≤ Ring.levitzkiRadical R ≤ Ring.upperNilradical R ≤ Ring.jacobson R` (`Ring.primeRadical_le_levitzkiRadical`, `Ring.levitzkiRadical_le_upperNilradical`, `Ring.upperNilradical_le_jacobson`) and commutative collapses (`Ring.upperNilradical_eq_nilradical`, `Ring.levitzkiRadical_eq_nilradical`).
3. **Noncommutative Levitzki's theorem, Artinian collapse, and `[Nontrivial]` witnesses**:
- Nilpotency of `Ring.upperNilradical R` and equality of the three nil radicals in any left Noetherian ring (`IsNoetherianRing.isNilpotent_upperNilradical`, `IsNoetherianRing.primeRadical_eq_upperNilradical`, `IsNoetherianRing.levitzkiRadical_eq_upperNilradical`, `IsNoetherianRing.isNilpotent_primeRadical`, `IsNoetherianRing.isNilpotent_levitzkiRadical`).
- Collapse of all four radicals onto `Ring.jacobson R` in any left Artinian ring (`IsArtinianRing.primeRadical_eq_jacobson`, `IsArtinianRing.levitzkiRadical_eq_jacobson`, `IsArtinianRing.upperNilradical_eq_jacobson`).
- Concrete `[Nontrivial]` evaluations and separation witnesses on `ℤ` and `ZMod 4` (`Ring.levitzkiRadical_int`, `Ring.upperNilradical_int`, `Ring.levitzkiRadical_zmod_four`, `Ring.upperNilradical_zmod_four`, `Ring.upperNilradical_zmod_four_ne_bot`, `Ideal.exists_isLocallyNilpotent_and_not_isLocallyNilpotent_zmod_four`).

**Main declarations**

- `Ideal.IsLocallyNilpotent`, `Ideal.isLocallyNilpotent_bot`, `Ideal.IsLocallyNilpotent.mono`, `Ideal.IsLocallyNilpotent.isNilpotent_of_mem`, `Ideal.IsLocallyNilpotent.of_isNilpotent`: locally nilpotent ideals.
- `Ideal.isNilpotent_mem_sup`, `Ideal.IsLocallyNilpotent.sup`: Kőthe's nil-sum theorem and Levitzki's locally nilpotent sum theorem.
- `Ring.levitzkiRadical`, `Ring.upperNilradical`, `Ring.isLocallyNilpotent_levitzkiRadical`, `Ring.isNilpotent_of_mem_upperNilradical`, `Ring.le_levitzkiRadical_iff`, `Ring.le_upperNilradical_iff`, `Ring.instIsTwoSidedSemiprimeLevitzkiRadical`: the Levitzki locally nilpotent radical and Kőthe's upper nilradical.
- `Ring.primeRadical_le_levitzkiRadical`, `Ring.levitzkiRadical_le_upperNilradical`, `Ring.upperNilradical_le_jacobson`, `Ring.levitzkiRadical_eq_nilradical`, `Ring.upperNilradical_eq_nilradical`: the four-tier radical chain and commutative collapses.
- `IsNoetherianRing.isNilpotent_upperNilradical`, `IsNoetherianRing.primeRadical_eq_upperNilradical`, `IsNoetherianRing.levitzkiRadical_eq_upperNilradical`, `IsNoetherianRing.isNilpotent_primeRadical`, `IsNoetherianRing.isNilpotent_levitzkiRadical`: noncommutative Levitzki's theorem for left Noetherian rings.
- `IsArtinianRing.primeRadical_eq_jacobson`, `IsArtinianRing.levitzkiRadical_eq_jacobson`, `IsArtinianRing.upperNilradical_eq_jacobson`: Artinian radical collapse.
- `Ring.levitzkiRadical_int`, `Ring.upperNilradical_int`, `Ring.levitzkiRadical_zmod_four`, `Ring.upperNilradical_zmod_four`, `Ring.upperNilradical_zmod_four_ne_bot`, `Ideal.exists_isLocallyNilpotent_and_not_isLocallyNilpotent_zmod_four`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves that the sum of locally nilpotent ideals is locally nilpotent, the radical chain `primeRadical ≤ levitzkiRadical ≤ upperNilradical ≤ jacobson`, Levitzki's nilpotency theorem in Noetherian rings, and coincidence with the Jacobson radical in Artinian rings. (9 declarations; Levitzki 1943; Lam 2001; Jacobson 1956; Goodearl & Warfield 2004)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Levitzki 1943](https://doi.org/10.1090/s0002-9904-1943-07959-1), *On the radical of a general ring*


### Extended Ideals and CNC Ideal Chains in Monoid and Group Algebras

`PaperLib.RingTheory.Nilpotent.MonoidAlgebraIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/MonoidAlgebraIdeal.lean) · 30 public theorems · 4 definitions · 543 lines

This module develops extended ideals `MonoidAlgebra.idealExtension N G` in monoid and group rings under standard Lean axioms, including the canonical quotient ring isomorphism `(MonoidAlgebra R G ⧸ idealExtension N G) ≃+* MonoidAlgebra (R ⧸ N) G`, ideal products and powers, invariance of nilpotency class, relative nilpotency class, relative characteristic, and ring characteristic, finite cardinality formulas `Nat.card (idealExtension N G) = (Nat.card N) ^ Nat.card G` and `Nat.card (MonoidAlgebra R G) = (Nat.card R) ^ Nat.card G`, unit lifting and cardinality formulas, transfer of nil and CNC ideal chains to `MonoidAlgebra R G`, and a concrete `[Nontrivial]` witness over `MonoidAlgebra (ZMod 9) (Multiplicative (ZMod 2))`.

**Main definitions**

- `MonoidAlgebra.idealExtension`: extended ideal `N G` in `MonoidAlgebra R G`.
- `MonoidAlgebra.quotientIdealExtensionEquiv`: canonical quotient ring isomorphism `(MonoidAlgebra R G ⧸ idealExtension N G) ≃+* MonoidAlgebra (R ⧸ N) G`.
- `MonoidAlgebra.idealExtensionEquivPi`: coordinate bijection `idealExtension N G ≃ (G → N)` for finite `G`.
- `MonoidAlgebra.idealExtensionChain`: chain of extended ideals `i ↦ idealExtension (N i) G`.

**Main results**

- `MonoidAlgebra.idealExtension_def`, `MonoidAlgebra.mem_idealExtension_iff`, `MonoidAlgebra.instIsTwoSidedIdealExtension`, `MonoidAlgebra.idealExtension_mono`, `MonoidAlgebra.idealExtension_le_iff`, `MonoidAlgebra.idealExtension_bot`, `MonoidAlgebra.idealExtension_eq_bot_iff`, `MonoidAlgebra.idealExtension_top`: coefficientwise membership, two-sidedness, and order/lattice properties of extended ideals.
- `MonoidAlgebra.quotientIdealExtensionEquiv_mk`, `MonoidAlgebra.quotientIdealExtensionEquiv_symm_mapRingHom`, `MonoidAlgebra.idealExtension_mul`, `MonoidAlgebra.idealExtension_pow`, `MonoidAlgebra.nilpotencyClass_idealExtension`, `MonoidAlgebra.relNilpotencyClass_idealExtension`, `MonoidAlgebra.relChar_idealExtension`, `MonoidAlgebra.idealExtensionEquivPi_apply`, `MonoidAlgebra.idealExtensionEquivPi_symm_apply`, `MonoidAlgebra.card_idealExtension`, `MonoidAlgebra.card_monoidAlgebra`, `MonoidAlgebra.ringChar_monoidAlgebra`: quotient isomorphism evaluation, ideal products/powers, invariant preservation, ring characteristic, and finite cardinalities.
- `MonoidAlgebra.isNil_idealExtension`, `MonoidAlgebra.isNilpotent_idealExtension`, `MonoidAlgebra.isUnit_mapRingHom_quotient_mk_iff`, `MonoidAlgebra.card_units_idealExtension`, `MonoidAlgebra.idealExtensionChain_def`, `MonoidAlgebra.idealExtensionChain_apply`, `MonoidAlgebra.isNilChain_idealExtensionChain`, `MonoidAlgebra.isCNCChain_idealExtensionChain`, `MonoidAlgebra.chainCharProd_idealExtensionChain`, `MonoidAlgebra.isNil_idealExtensionChain`: nil/nilpotent ideal transfer, unit reflection and cardinality, and nil/CNC ideal-chain transfer to commutative monoid algebras.
- `MonoidAlgebra.zmod_9_cyclicTwo_idealExtension_witness`: concrete `[Nontrivial]` witness on `MonoidAlgebra (ZMod 9) (Multiplicative (ZMod 2))`.

**Literature-linked results**

- *theorem, broader than source* — Proves preservation of ideal products, powers, nilpotency class, relative characteristic, unit lifting, finite unit counts, and CNC ideal chains under `idealExtension`. (9 declarations; Passman 1977; Lam 2001)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Nil Ideals, Unit Reflection, and Product Quotient Isomorphisms

`PaperLib.RingTheory.Nilpotent.NilIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/NilIdeal.lean) · 19 public theorems · 3 definitions · 287 lines

This module develops basic theory for nil ideals `Ideal.IsNil N`: inclusion of two-sided nil ideals in the Jacobson radical `Ring.jacobson R`, unit reflection across `R ⧸ N`, explicit unit-group decomposition `Rˣ ≃ (R ⧸ N)ˣ × N`, unit cardinality identities, finite-product nil ideals `Ideal.pi N`, and the canonical quotient isomorphism `((∀ i, R i) ⧸ Ideal.pi N) ≃+* ∀ i, R i ⧸ N i`, together with a concrete `[Nontrivial]` witness on `ZMod 27`.

**Main declarations**

- `Ideal.IsNil`, `Ideal.isNil_def`, `Ideal.isNil_iff`, `Ideal.isNil_bot`, `Ideal.IsNil.mono`, `Ideal.IsNil.of_isNilpotent`: nil ideals in unital semirings.
- `Ideal.IsNil.le_jacobson`, `Ideal.IsNil.isUnit_quotient_mk_iff`, `Ideal.IsNil.isUnit_coset_iff`, `Ideal.IsNil.unitsEquivProd`, `Ideal.IsNil.unitsEquivProd_apply`, `Ideal.IsNil.coe_unitsEquivProd_symm_apply`, `Ideal.IsNil.card_units_eq_mul_card_quotient`: Jacobson inclusion, unit lifting/reflection, unit-group decomposition, and unit cardinality modulo two-sided nil ideals over associative rings.
- `Pi.isNil_pi`, `Pi.quotientPiRingEquiv`, `Pi.quotientPiRingEquiv_apply`, `Pi.isUnit_quotient_pi_iff`, `Pi.card_units_of_isNil`: finite direct products of rings modulo nil ideals.
- `Ideal.span_three_zmod_27_sq_ne_bot`, `Ideal.span_three_zmod_27_cube_eq_bot`, `Ideal.isNil_span_three_zmod_27`, `Ideal.zmod_27_nil_units_witness`: concrete `[Nontrivial]` nil-ideal and unit-count witnesses on `ZMod 27`.

**Literature-linked results**

- *theorem, exact match* — Proves that every nil ideal lies in the Jacobson radical, that units lift along quotients by nil ideals, and the cardinality formula `|Rˣ| = |(R/N)ˣ| · |N|` and its product version. (6 declarations; Lam 2001; Jacobson 1956)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Nilperiod Rings, Non-Unital NI-Rings, and the Nilperiod-NI Conjecture

`PaperLib.RingTheory.Nilpotent.Nilperiod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/Nilperiod.lean) · 21 public theorems · 4 definitions · 378 lines

This module defines nilperiod associative non-unital rings (`PaperLib.Ring.IsNilperiod`), non-unital NI-rings (`PaperLib.Ring.IsNonUnitalNI`), the canonical two-sided ideal of nilpotent elements (`PaperLib.Ring.nonUnitalNilpotentIdeal`), and the open nilperiod-NI conjecture (`PaperLib.Ring.NilperiodIsNIConjecture`), together with separating examples (`ZMod 4`, `DualNumber ℤ`, and `Matrix (Fin 2) (Fin 2) ℚ`). The open conjecture `PaperLib.Ring.NilperiodIsNIConjecture` is formulated as a `Prop` predicate passed explicitly as an assumption in conditional results.

**Main definitions**

- `PaperLib.Ring.IsNilperiod`: a non-unital ring in which every nonzero nilpotent element `r` satisfies `(x + r) ^ n = x ^ n` for some `n : ℕ+` and all `x`.
- `PaperLib.Ring.IsNonUnitalNI`: a non-unital ring whose nilpotent elements form the carrier of a two-sided ideal.
- `PaperLib.Ring.nonUnitalNilpotentIdeal`: the canonical two-sided ideal of nilpotent elements in a non-unital NI-ring.
- `PaperLib.Ring.NilperiodIsNIConjecture`: the open conjecture asserting that every nilperiod associative non-unital ring is a non-unital NI-ring.

**Main results**

- `PaperLib.Ring.isNilperiod_def`, `PaperLib.Ring.isNilperiod_iff`, `PaperLib.Ring.isNilperiod_iff_forall_nilpotent`, `PaperLib.Ring.IsNilperiod.of_isNonUnitalReduced`: characterizations of nilperiod rings and vacuous validity for non-unital reduced rings.
- `PaperLib.Ring.isNonUnitalNI_def`, `PaperLib.Ring.isNonUnitalNI_iff_closure`, `PaperLib.Ring.isNonUnitalNI_iff_add_and_mul_mem`, `PaperLib.Ring.isNonUnitalNI_iff_isNI`, `PaperLib.Ring.IsNonUnitalNI.of_nonUnitalCommRing`, `PaperLib.Ring.coe_nonUnitalNilpotentIdeal`, `PaperLib.Ring.mem_nonUnitalNilpotentIdeal_iff`: ideal-closure characterizations of non-unital NI-rings, agreement with `Ring.IsNI` on unital rings, and validity for commutative non-unital rings.
- `PaperLib.Ring.nilperiodIsNIConjecture_def`, `PaperLib.Ring.nilperiodIsNIConjecture_iff`, `PaperLib.Ring.isNI_of_isNilperiod_of_nilperiodIsNIConjecture`: characterization of the conjecture and its conditional unital consequence.
- `PaperLib.Ring.isNilperiod_zmod_four`, `PaperLib.Ring.isNonUnitalNI_zmod_four`, `PaperLib.Ring.exists_ne_zero_nilpotent_zmod_four`, `PaperLib.Ring.isNonUnitalNI_dualNumber_int`, `PaperLib.Ring.not_isNilperiod_dualNumber_int`, `PaperLib.Ring.not_isNonUnitalNI_matrix_fin_two_rat`, `PaperLib.Ring.not_isNilperiod_matrix_fin_two_rat`: base-case and strict-separation witnesses.

**Literature-linked results**

- *theorem, broader than source* — Proves ideal-closure characterizations of non-unital NI-rings, coincidence with unital `Ring.IsNI`, and the separation example `M_2(ℚ)`. (3 declarations; Marks 2003)

**Sources**: [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Marks 2003](https://doi.org/10.1016/s0021-8693(03)00301-6), *A taxonomy of 2-primal rings*


### Nilpotency Class, Unipotent Geometric Inverses, and Corner Compatibility

`PaperLib.RingTheory.Nilpotent.NilpotencyClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/NilpotencyClass.lean) · 65 public theorems · 3 definitions · 744 lines

Flags: 1 formalization caveat

This module develops the order-theoretic, functorial, and arithmetic theory of Mathlib's nilpotency index `nilpotencyClass`, explicit truncated geometric-series inverses for unipotent perturbations `1 - x` and `1 + x`, nilpotency compatibility on Pierce corner rings `IsIdempotentElem.Corner`, and concrete `[Nontrivial]` arithmetic witnesses over `ZMod (p ^ m)`:

1. **Guarded characterization, functoriality, and symmetries of `nilpotencyClass`**:
- Characterization of the junk value `0` on non-nilpotent elements (`nilpotencyClass_eq_zero_of_not_isNilpotent`, `nilpotencyClass_eq_zero_iff_not_isNilpotent`, `nilpotencyClass_one_eq_zero`, `IsUnit.nilpotencyClass_eq_zero`) together with the explicit totalized-default guard witness `nilpotencyClass_one_int_le_two` on `ℤ`.
- Guarded order characterizations `IsNilpotent.nilpotencyClass_le_iff` and `IsNilpotent.lt_nilpotencyClass_iff` for nilpotent elements in a `MonoidWithZero`.
- Monotonicity along zero-preserving monoid homomorphisms (`IsNilpotent.nilpotencyClass_map_le`), unconditional invariance along injective homomorphisms and multiplicative/ring equivalences (`nilpotencyClass_map_eq_of_injective`, `MulEquiv.nilpotencyClass_eq`, `RingEquiv.nilpotencyClass_eq`), opposite-monoid and negation invariance (`nilpotencyClass_op`, `nilpotencyClass_unop`, `nilpotencyClass_neg`), and invariance under multiplication by commuting units (`IsUnit.nilpotencyClass_mul_of_commute`, `IsUnit.nilpotencyClass_unit_mul_of_commute`).
2. **Commuting arithmetic, Jacobson cyclic shifts, powers, and products**:
- Multiplicative and additive bounds under `Commute x y` (`Commute.nilpotencyClass_mul_le_left`, `Commute.nilpotencyClass_mul_le_right`, `Commute.nilpotencyClass_mul_le_min`, `Commute.nilpotencyClass_add_le`, `Commute.nilpotencyClass_sub_le`).
- Jacobson's cyclic symmetry `IsNilpotent (x * y) ↔ IsNilpotent (y * x)` (`IsNilpotent.mul_comm`, `isNilpotent_mul_comm_iff`) with the sharp `+ 1` index bound `IsNilpotent.nilpotencyClass_mul_comm_le`.
- Exact ceiling division formula `IsNilpotent.nilpotencyClass_pow` for positive powers `x ^ m` (`0 < m`), and exact supremum formulas on binary and finite indexed products (`Prod.isNilpotent_iff`, `IsNilpotent.nilpotencyClass_prod`, `Pi.isNilpotent_iff`, `IsNilpotent.nilpotencyClass_pi`).
3. **Truncated geometric-series inverses and Pierce corner compatibility**:
- The canonical truncated geometric series `Ring.oneSubNilpotentInv` with its evaluation, truncation-invariance, and homomorphism API (`Ring.oneSubNilpotentInv_def`, `Ring.oneSubNilpotentInv_zero`, `Ring.oneSubNilpotentInv_one`, `Ring.oneSubNilpotentInv_of_not_isNilpotent`, `Ring.oneSubNilpotentInv_eq_geom_sum`, `Ring.map_oneSubNilpotentInv`, `Ring.commute_oneSubNilpotentInv`), two-sided inverse identities (`Ring.one_sub_mul_oneSubNilpotentInv`, `Ring.oneSubNilpotentInv_mul_one_sub`, `Ring.one_add_mul_oneSubNilpotentInv_neg`, `Ring.oneSubNilpotentInv_neg_mul_one_add`), and explicit bundled units `IsNilpotent.oneSubUnit` and `IsNilpotent.oneAddUnit`.
- Compatibility of nontriviality, powers, `IsNilpotent`, `nilpotencyClass`, and `Ring.oneSubNilpotentInv` with `IsIdempotentElem.Corner` (`IsIdempotentElem.nontrivial_corner_iff`, `IsIdempotentElem.Corner.val_pow_succ`, `IsIdempotentElem.Corner.val_pow_of_ne_zero`, `IsIdempotentElem.Corner.val_sum`, `IsIdempotentElem.isNilpotent_corner_iff`, `IsIdempotentElem.isNilpotent_compress_iff`, `IsIdempotentElem.nilpotencyClass_corner_of_ne_zero`, `IsIdempotentElem.nilpotencyClass_corner`, `IsIdempotentElem.oneSubNilpotentInv_corner`).
4. **Concrete `[Nontrivial]` arithmetic witnesses on `ZMod (p ^ m)`**:
- Exact nilpotency class `m` for `(b : ZMod (b ^ m))` (`1 < b`, `0 < m`) and prime-power specialization `(p : ZMod (p ^ m))` (`ZMod.nontrivial_pow`, `ZMod.nontrivial_prime_pow`, `ZMod.isNilpotent_natCast_self_pow`, `ZMod.not_isNilpotent_one_pow`, `ZMod.nilpotencyClass_natCast_pow`, `ZMod.nilpotencyClass_natCast_prime_pow`), together with concrete `ZMod 8` witnesses (`ZMod.isNilpotent_two_eight`, `ZMod.not_isNilpotent_one_eight`, `ZMod.nilpotencyClass_two_eight`, `ZMod.oneSubNilpotentInv_two_eight`, `ZMod.one_sub_two_mul_oneSubNilpotentInv_eight`).

**Main declarations**

- `nilpotencyClass_eq_zero_of_not_isNilpotent`, `nilpotencyClass_eq_zero_iff_not_isNilpotent`, `nilpotencyClass_one_eq_zero`, `IsUnit.nilpotencyClass_eq_zero`, `nilpotencyClass_one_int_le_two`: junk-value characterizations and totalized-default guard witness for `nilpotencyClass`.
- `IsNilpotent.nilpotencyClass_le_iff`, `IsNilpotent.lt_nilpotencyClass_iff`: guarded order characterizations of `nilpotencyClass`.
- `IsNilpotent.nilpotencyClass_map_le`, `nilpotencyClass_map_eq_of_injective`, `MulEquiv.nilpotencyClass_eq`, `RingEquiv.nilpotencyClass_eq`, `nilpotencyClass_op`, `nilpotencyClass_unop`, `nilpotencyClass_neg`, `IsUnit.nilpotencyClass_mul_of_commute`, `IsUnit.nilpotencyClass_unit_mul_of_commute`: functoriality and symmetry laws.
- `Commute.nilpotencyClass_mul_le_left`, `Commute.nilpotencyClass_mul_le_right`, `Commute.nilpotencyClass_mul_le_min`, `Commute.nilpotencyClass_add_le`, `Commute.nilpotencyClass_sub_le`: bounds on `nilpotencyClass` for commuting elements.
- `IsNilpotent.mul_comm`, `isNilpotent_mul_comm_iff`, `IsNilpotent.nilpotencyClass_mul_comm_le`, `IsNilpotent.nilpotencyClass_pow`, `Prod.isNilpotent_iff`, `IsNilpotent.nilpotencyClass_prod`, `Pi.isNilpotent_iff`, `IsNilpotent.nilpotencyClass_pi`: cyclic symmetry, power ceiling formula, and product supremum formulas.
- `Ring.oneSubNilpotentInv`, `IsNilpotent.oneSubUnit`, `IsNilpotent.oneAddUnit`: explicit geometric-series inverses and bundled unipotent units.
- `IsIdempotentElem.nontrivial_corner_iff`, `IsIdempotentElem.isNilpotent_corner_iff`, `IsIdempotentElem.nilpotencyClass_corner_of_ne_zero`, `IsIdempotentElem.nilpotencyClass_corner`, `IsIdempotentElem.oneSubNilpotentInv_corner`: Pierce corner ring compatibility.
- `ZMod.isNilpotent_natCast_self_pow` (from `TauCeti.Data.ZMod.Nilpotent`), `ZMod.nilpotencyClass_natCast_pow`, `ZMod.nilpotencyClass_natCast_prime_pow`, `ZMod.nilpotencyClass_two_eight`, `ZMod.one_sub_two_mul_oneSubNilpotentInv_eight`: arithmetic witnesses over `ZMod (p ^ m)`.

**Literature-linked results**

- *theorem, exact match* — Proves nilpotency-class bounds for commuting products and sums, cyclic shifts `ab` vs `ba`, powers, products, corner rings `eRe`, two-sided inversion of `1 - x`, and prime-power modular witnesses. (10 declarations; Lam 2001; Atiyah & Macdonald 1969; Bourbaki 1998)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### McCoy `m`-Systems, Strongly Nilpotent Elements, and the Baer–McCoy Prime Radical

`PaperLib.RingTheory.Nilpotent.PrimeRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/PrimeRadical.lean) · 47 public theorems · 6 definitions · 591 lines

We develop the noncommutative prime radical and elementwise strong nilpotency theory for general (not necessarily commutative) associative unital semirings and monoids with zero:

1. **McCoy `m`-systems, `m`-sequences, and strongly nilpotent elements**:
- Multiplicative `m`-sequences (`Ring.IsMSequence`), the range bridge `Ring.IsMSequence.isMSystem_range` into `Ring.IsMSystem` (`PaperLib.RingTheory.TwoSidedIdeal.PrimeRadical`), and dyadic power instances (`Ring.isMSystem_singleton_one`, `Ring.isMSequence_pow_two_pow`).
- Strongly nilpotent elements (`IsStronglyNilpotent`), nilpotency implication `IsStronglyNilpotent.isNilpotent`, equivalence invariance `MulEquiv.isStronglyNilpotent_iff`, and commutative collapse `CommMonoidWithZero.isStronglyNilpotent_iff_isNilpotent`.
2. **Two-sided semiprime ideals and the Baer–McCoy prime radical**:
- Arbitrary-supremum closure `Ideal.isTwoSided_sSup` for two-sided ideals, complement `m`-system characterization `Ideal.isTwoSidedPrime_iff_compl_isMSystem` of `Ideal.IsTwoSidedPrime`, and ideal-power absorption `Ideal.IsTwoSidedPrime.le_of_pow_le`.
- Two-sided semiprime ideals (`Ideal.IsTwoSidedSemiprime`), McCoy's elementwise criterion `Ideal.isTwoSidedSemiprime_iff_forall_mul_mem`, and commutative radical equivalence `Ideal.isTwoSidedSemiprime_iff_isRadical`.
- The relative and absolute Baer–McCoy prime radicals (`Ideal.primeRadical`, `Ring.primeRadical`), Zorn separation from `m`-systems, the `m`-system and `m`-sequence Baer–McCoy theorems (`Ideal.mem_primeRadical_iff_forall_isMSystem`, `Ideal.mem_primeRadical_iff_forall_isMSequence`, `Ring.mem_primeRadical_iff_isStronglyNilpotent`), semiprime fixed-point characterization `Ideal.isTwoSidedSemiprime_iff_primeRadical_eq_self`, idempotence `Ideal.primeRadical_idem`, and commutative bridges `Ideal.primeRadical_eq_radical` and `Ring.primeRadical_eq_nilradical`.
3. **Concrete `[Nontrivial]` witnesses on `ℤ` and `ZMod 4`**:
- Positive and negative witnesses for `Ring.IsMSystem`, `Ring.IsMSequence`, `IsStronglyNilpotent`, `Ideal.IsTwoSidedSemiprime`, and explicit prime radical evaluations `Ring.primeRadical_int`, `Ring.primeRadical_zmod_four`, and `Ring.primeRadical_zmod_four_ne_bot`.

**Main declarations**

- `Ring.IsMSequence`, `Ring.IsMSequence.isMSystem_range`: McCoy `m`-sequences and their range bridge to `Ring.IsMSystem` (`PaperLib.RingTheory.TwoSidedIdeal.PrimeRadical`).
- `IsStronglyNilpotent`, `IsStronglyNilpotent.isNilpotent`, `MulEquiv.isStronglyNilpotent_iff`, `CommMonoidWithZero.isStronglyNilpotent_iff_isNilpotent`: strongly nilpotent elements.
- `Ideal.isTwoSided_sSup`, `Ideal.isTwoSidedPrime_iff_compl_isMSystem`, `Ideal.IsTwoSidedPrime.isMSystem_compl`, `Ideal.IsTwoSidedPrime.le_of_pow_le`: two-sided ideal supremum closure and `m`-system complement characterization of two-sided prime ideals.
- `Ideal.IsTwoSidedSemiprime`, `Ideal.isTwoSidedSemiprime_iff_forall_mul_mem`, `Ideal.isTwoSidedSemiprime_iff_isRadical`: two-sided semiprime ideals.
- `Ideal.primeRadical`, `Ideal.mem_primeRadical_iff_forall_isMSystem`, `Ideal.mem_primeRadical_iff_forall_isMSequence`, `Ideal.isTwoSidedSemiprime_iff_primeRadical_eq_self`, `Ideal.primeRadical_idem`, `Ideal.primeRadical_eq_radical`: relative Baer–McCoy prime radical and characterizations.
- `Ring.primeRadical`, `Ring.mem_primeRadical_iff_isStronglyNilpotent`, `Ring.le_primeRadical_of_isNilpotent`, `Ring.primeRadical_le_of_isTwoSidedSemiprime`, `Ring.primeRadical_eq_nilradical`: absolute Baer–McCoy prime radical.
- `Ring.primeRadical_int`, `Ring.primeRadical_zmod_four`, `Ring.primeRadical_zmod_four_ne_bot`, `exists_isStronglyNilpotent_and_not_isStronglyNilpotent_zmod_four`, `Ring.exists_isMSystem_and_not_isMSystem_int`, `Ring.exists_isMSequence_and_not_isMSequence_int`, `Ideal.exists_isTwoSidedSemiprime_and_not_isTwoSidedSemiprime_int`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves McCoy's `m`-system and `m`-sequence characterizations of the prime radical, Levitzki's strongly-nilpotent element theorem, semiprimeness equivalence, and coincidence with the commutative nilradical. (7 declarations; McCoy 1949; Lam 2001; Gardner & Wiegandt 2003; Lam, Leroy & Matczuk 1997)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McCoy 1949](https://doi.org/10.2307/2372366), *Prime Ideals in General Rings*; [Lam, Leroy & Matczuk 1997](https://doi.org/10.1080/00927879708826000), *Primeness, semiprimeness and prime radical of Ore extensions*


### Quadratic Residue Units, Solution Fibers, and Direct Products

`PaperLib.RingTheory.Nilpotent.QuadraticResidues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/QuadraticResidues.lean) · 35 public theorems · 9 definitions · 434 lines

This module develops reusable, universe-polymorphic definitions and transport/product APIs for quadratic residue units `Ring.quadResUnits R`, square-root solution fibers `Ring.sqSolutions R a`, and two-sided ideal square-coset preimages `Ideal.sqCosetPreimage N a`, together with unit-group fiber partitions, square-root fiber equinumerosity across quadratic residue units, direct-product decompositions, and concrete examples over `ZMod 5` and `ZMod 8`.

**Main definitions**

- `Ring.quadResUnits`: the set `{a : R | IsSquare a ∧ IsUnit a}` of quadratic residue units in a monoid `R`.
- `Ring.sqSolutions`: the square-root solution fiber `{x : R | x ^ 2 = a}` of an element `a` in a monoid `R`.
- `Ring.unitsEquivSigmaSqSolutions`: partition equivalence `Aˣ ≃ Σ c : Ring.quadResUnits A, Ring.sqSolutions A c.1` for a monoid `A`.
- `Ring.sqSolutionsEquivOne`: fiber equinumerosity equivalence `Ring.sqSolutions A 1 ≃ Ring.sqSolutions A c` for `c ∈ Ring.quadResUnits A`.
- `RingEquiv.quadResUnitsEquiv`, `RingEquiv.sqSolutionsEquiv`: transport equivalences induced by a ring isomorphism `e : R ≃+* S`.
- `Ideal.sqCosetPreimage`: the preimage `{y : R | Ideal.Quotient.mk N (y ^ 2) = Ideal.Quotient.mk N a}` of a coset modulo a two-sided ideal `N` under squaring.
- `Pi.sqSolutionsEquiv`, `Pi.quadResUnitsEquiv`: componentwise equivalences over direct products of monoids.

**Main results**

- `Ring.mem_quadResUnits_iff_exists_isUnit`, `Ring.quadResUnits.mul_mem`, `Ring.quadResUnits.pow_mem`: unit-square characterization and multiplicative closure of `Ring.quadResUnits R`.
- `Ring.card_units_eq_sum_card_sqSolutions`, `Ring.card_sqSolutions_eq_one_of_mem_quadResUnits`: unit-group cardinality partition and constant fiber cardinality across quadratic residue units.
- `RingEquiv.map_quadResUnits_iff`, `RingEquiv.card_sqSolutions_eq`: invariance of quadratic residue units and solution fiber cardinalities under ring isomorphisms.
- `Ideal.mem_sqCosetPreimage_iff_sub_mem`, `Ideal.sqCosetPreimage_eq_biUnion_sqSolutions`, `Ideal.sqCosetPreimage_disjoint`: difference characterization, fiber union decomposition, and disjointness of square-coset preimages modulo a two-sided ideal.
- `Pi.mem_quadResUnits_iff`, `Pi.card_sqSolutions`, `Pi.card_quadResUnits`: componentwise characterization and cardinality multiplicativity over finite direct products.
- `Ring.one_mem_quadResUnits_zmod_five`, `Ring.not_two_mem_quadResUnits_zmod_five`, `Ring.card_sqSolutions_one_zmod_five`, `Ring.card_sqSolutions_one_zmod_eight`: concrete modular examples over `ZMod 5` and `ZMod 8`.

**Literature-linked results**

- *theorem, broader than source* — Proves cardinality identities partitioning `Rˣ` into square-root fibers, uniformity of fiber size over `quadResUnits`, multiplicativity across finite products, and modular witnesses (`ZMod 5`, `ZMod 8`). (7 declarations; Lang 2002; Bourbaki 1998)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Symmetric, Reversible, Semicommutative, `2`-Primal, and NI Rings

`PaperLib.RingTheory.Nilpotent.ReducedHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/ReducedHierarchy.lean) · 77 public theorems · 9 definitions · 944 lines

We formalize the noncommutative zero-product symmetry and nilpotency-radical hierarchy `IsReduced → Ring.IsSymmetric → Ring.IsReversible → Ring.IsSemicommutative → Ring.IsTwoPrimal → Ring.IsNI`, together with isomorphism invariance, direct product closure, ideal and quotient characterizations, and `[Nontrivial]` strict separation witnesses (`DualNumber ℤ`, `Matrix.blockTriangularSubalgebra ℚ ℚ (id : Fin 2 → Fin 2)`, and `Matrix (Fin 2) (Fin 2) ℚ`).

**Main declarations**

- `Ring.IsSymmetric`, `Ring.IsReversible`, `Ring.IsSemicommutative`, `Ring.IsTwoPrimal`, `Ring.IsNI`, `Ring.isTwoPrimal_iff_setOf_isNilpotent_eq`, `Ring.isNI_iff_setOf_isNilpotent_eq`, `Ring.isNI_iff_add_and_mul_mem`, `Ring.isNI_iff_exists_twoSided_ideal`, `Ring.nilpotentIdeal`, `Ring.nilpotentIdeal_eq_upperNilradical`, `Ring.isTwoPrimal_iff_isReduced_quotient`.
- `IsReduced.toIsSymmetric`, `Ring.IsSymmetric.toIsReversible`, `Ring.IsReversible.toIsSemicommutative`, `Ring.IsSemicommutative.foldl_mul_eq_zero`, `Ring.IsSemicommutative.isStronglyNilpotent_of_isNilpotent`, `Ring.IsSemicommutative.toIsTwoPrimal`, `Ring.IsTwoPrimal.toIsNI`.
- `MulEquiv.isSymmetric_iff`, `MulEquiv.isReversible_iff`, `MulEquiv.isSemicommutative_iff`, `RingEquiv.isSymmetric_iff`, `RingEquiv.isReversible_iff`, `RingEquiv.isSemicommutative_iff`, `RingEquiv.isTwoPrimal_iff`, `RingEquiv.isNI_iff`, `Prod.isSymmetric_iff`, `Prod.isReversible_iff`, `Prod.isSemicommutative_iff`, `Prod.isTwoPrimal_iff`, `Prod.isNI_iff`, `Pi.isSymmetric_iff`, `Pi.isReversible_iff`, `Pi.isSemicommutative_iff`, `Pi.isTwoPrimal_iff`, `Pi.isNI_iff`.
- `DualNumber.not_isReduced_int`, `DualNumber.isSymmetric_and_not_isReduced_int`, `Matrix.strictUpperTriangularIdealRat`, `Matrix.primeRadical_blockTriangularSubalgebra_fin_two_rat`, `Matrix.isTwoPrimal_and_not_isSemicommutative_fin_two_rat`, `Matrix.not_isNI_fin_two_rat`.

**Literature-linked results**

- *theorem, exact match* — Proves the full implication chain `reduced ⇒ symmetric ⇒ reversible ⇒ semicommutative ⇒ 2-primal ⇒ NI`, quotient/ideal characterizations, and strict separation counterexamples (`ℤ[ε]/(ε²)`, upper triangular matrices, and `M_2(ℚ)`). (10 declarations; Cohn 1999; Huh, Lee & Smoktunowicz 2002; Marks 2003)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 1999](https://doi.org/10.1112/s0024609399006116), *Reversible Rings*; [Huh, Lee & Smoktunowicz 2002](https://doi.org/10.1081/agb-120013179), *Armendariz rings and semicommutative rings*; [Marks 2003](https://doi.org/10.1016/s0021-8693(03)00301-6), *A taxonomy of 2-primal rings*


### Strictly Block-Triangular Matrices, Nilpotency Bounds, and Triangular Invertibility

`PaperLib.RingTheory.Nilpotent.UpperTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nilpotent/UpperTriangular.lean) · 59 public theorems · 3 definitions · 745 lines

This module develops the ring-theoretic nilpotency and invertibility theory of strictly block-triangular and upper-triangular square matrices over arbitrary (not necessarily commutative) semirings and rings.

**Main declarations**

- `Matrix.IsStrictlyBlockTriangular`, `Matrix.isStrictlyBlockTriangular_def`, `Matrix.isStrictlyBlockTriangular_iff`, `Matrix.IsStrictlyBlockTriangular.blockTriangular`, `Matrix.IsStrictlyBlockTriangular.mul_left`, `Matrix.IsStrictlyBlockTriangular.mul_right`, `Matrix.IsStrictlyBlockTriangular.transpose`, `Matrix.isStrictlyBlockTriangular_transpose_iff`: strictly block-triangular matrices and their two-sided ideal closure inside block-triangular matrices, scalar closure, submatrix/reindex compatibility, and transpose/order-dual symmetry.
- `Matrix.IsStrictlyUpperTriangular`, `Matrix.isStrictlyUpperTriangular_def`, `Matrix.isStrictlyUpperTriangular_iff`, `Matrix.isStrictlyUpperTriangular_iff_le`, `Matrix.isStrictlyUpperTriangular_iff_isUpperTriangular_and_diag`, `Matrix.isStrictlyUpperTriangular_sub_one_iff_isUpperUnitriangular`, `Matrix.exists_isStrictlyUpperTriangular_fin_two_int`, `Matrix.exists_not_isStrictlyUpperTriangular_fin_two_int`: strictly upper-triangular matrices, their bridge `(M - 1).IsStrictlyUpperTriangular ↔ M.IsUpperUnitriangular`, and concrete nontrivial positive and negative witnesses on `Matrix (Fin 2) (Fin 2) ℤ`.
- `Matrix.jordanShift`, `Matrix.jordanShift_def`, `Matrix.jordanShift_apply`, `Matrix.isStrictlyUpperTriangular_jordanShift`, `Matrix.jordanShift_pow_apply`, `Matrix.nilpotencyClass_jordanShift`: the `N × N` superdiagonal Jordan shift matrix, its exact `k`-th power formula, and sharpness `nilpotencyClass (Matrix.jordanShift R N) = N` over any nontrivial semiring for `0 < N`.
- `Matrix.IsStrictlyBlockTriangular.exists_lt_of_mul_apply_ne_zero`, `Matrix.IsStrictlyBlockTriangular.exists_strictChain_of_pow_apply_ne_zero`, `Matrix.IsStrictlyBlockTriangular.pow_card_eq_zero`, `Matrix.IsStrictlyBlockTriangular.isNilpotent`, `Matrix.IsStrictlyBlockTriangular.nilpotencyClass_le_card`, `Matrix.IsStrictlyUpperTriangular.pow_card_eq_zero`, `Matrix.IsStrictlyUpperTriangular.isNilpotent`, `Matrix.IsStrictlyUpperTriangular.nilpotencyClass_le_card`: strict chain propagation for nonzero entries of powers and the sharp cardinality bound `M ^ Fintype.card n = 0` over any semiring and any preorder.
- `Matrix.BlockTriangular.isNilpotent_iff_forall_diag` (building on `Matrix.pow_apply_diag_of_isUpperTriangular` from `TauCeti.LinearAlgebra.Matrix.Triangular`): over any (possibly noncommutative) semiring, an upper-triangular matrix `M` is nilpotent if and only if each diagonal entry `M i i` is nilpotent.
- `Matrix.BlockTriangular.isNilpotent_sub_one_of_diag`, `Matrix.BlockTriangular.isUnit_of_isNilpotent_diag_sub_one`, `Matrix.IsUpperUnitriangular.isUnit`, `Matrix.BlockTriangular.exists_blockTriangular_inv_iff_forall_diag`, `Matrix.BlockTriangular.isUnit_of_forall_isUnit_diag`, `Matrix.BlockTriangular.isUnit_iff_forall_isUnit_diag`: unipotent invertibility, two-sided upper-triangular inverse characterization over arbitrary rings, and the full diagonal unit criterion over commutative rings.

**Literature-linked results**

- *theorem, exact match* — Proves nilpotency and nilpotency-class bounds for strictly (block) upper triangular matrices, sharpness via `jordanShift`, invertibility of unitriangular matrices, and diagonal unit/nilpotency characterizations for block triangular matrices. (7 declarations; Lam 2001; Lang 2002; Bourbaki 1998)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


