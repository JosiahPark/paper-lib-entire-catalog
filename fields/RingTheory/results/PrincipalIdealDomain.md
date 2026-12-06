# Principal Ideal Domain

Area `PaperLib.RingTheory.PrincipalIdealDomain` of DeepMind's PaperLib: 5 modules, 196 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DedekindHasseDivisors` | 50 | Motzkin's Obstruction and Kaplansky Elementary Divisor Rings |
| `ModuleStructure` | 9 | Structure Theorems for Finitely Generated Modules over PIDs and Rational Canonical Form |
| `SmithNormalForm` | 34 | Smith Normal Form over PIDs and Determinantal Minor GCD Uniqueness |
| `TorsionInvariantFactors` | 27 | Invariant-Factor Decomposition and Divisibility over Principal Ideal Domains |
| `TransfiniteEuclidean` | 76 | Motzkin–Samuel Transfinite Derived Sets and Non-Euclidean PIDs |

### Motzkin's Obstruction and Kaplansky Elementary Divisor Rings

`PaperLib.RingTheory.PrincipalIdealDomain.DedekindHasseDivisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrincipalIdealDomain/DedekindHasseDivisors.lean) · 50 public theorems · 11 definitions · 1,258 lines

Building on Dedekind–Hasse norms, Motzkin's filtration, and the ring of integers $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})}$, this module develops two pillars of factorization and matrix reduction over commutative rings under standard Lean axioms:

1. **Motzkin's universal side-divisor obstruction**: universal side divisors (`PaperLib.Ring.IsUniversalSideDivisor`), their identification with $M_2(R) \setminus M_1(R)$ in Motzkin's filtration (`PaperLib.Ring.isUniversalSideDivisor_iff_mem_motzkinSet_two`), Motzkin's existence theorem for arbitrary Mathlib `EuclideanDomain`s (`PaperLib.EuclideanDomain.exists_isUniversalSideDivisor`), the resulting obstruction to Euclideanity (`PaperLib.Ring.not_exists_euclideanDomain_of_no_universalSideDivisor`, `PaperLib.Ring.isEmpty_euclideanDomain_of_no_universalSideDivisor`), and the Motzkin–Samuel non-Euclidean PID witness $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})}$.
2. **Kaplansky elementary divisor rings and $\mathrm{GL}_2$-row reduction**: rectangular Smith diagonal divisibility (`PaperLib.Matrix.IsDiagonalMatrixWithDivisibility`), diagonal reducibility (`PaperLib.Matrix.HasDiagonalReduction`), Kaplansky elementary divisor rings (`PaperLib.Ring.IsElementaryDivisorRing`), the $1 \times 2$ $\mathrm{GL}_2(R)$-row reduction equivalence with Kaplansky's scalar coprime-factorization criterion, Bézout domain row reduction, Kaplansky's 1949 Smith normal form theorem for principal ideal domains (`PaperLib.IsPrincipalIdealRing.isElementaryDivisorRing`), and ring-isomorphism / field permanence.
3. **Positive and negative witnesses**: `ℤ`, `ℚ[X]`, $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})}$, `ℤ[X]` (not Bézout and not an elementary divisor ring), and an explicit $2 \times 2$ integer matrix Smith reduction.

**Main definitions**

- `PaperLib.Ring.IsUniversalSideDivisor`: predicate that $x \in R$ is a nonzero non-unit modulo which every element of $R$ is congruent to $0$ or a unit.
- `PaperLib.Matrix.IsDiagonalMatrixWithDivisibility`: predicate that a rectangular matrix $D \in M_{m \times n}(R)$ is diagonal with $D_{k,k} \mid D_{k+1,k+1}$.
- `PaperLib.Matrix.HasDiagonalReduction`: existence of $P \in \mathrm{GL}_m(R)$ and $Q \in \mathrm{GL}_n(R)$ making $P A Q$ diagonal with divisibility.
- `PaperLib.Ring.IsElementaryDivisorRing`: predicate that every finite matrix over $R$ admits diagonal reduction.

**Main results**

- `PaperLib.Ring.isUniversalSideDivisor_iff_mem_motzkinSet_two`, `PaperLib.Ring.isUniversalSideDivisor_unit_mul_iff`, `PaperLib.Ring.isUniversalSideDivisor_neg_iff`: Motzkin filtration characterization and unit/negation invariance of universal side divisors.
- `PaperLib.EuclideanDomain.exists_isUniversalSideDivisor`, `PaperLib.Ring.not_exists_euclideanDomain_of_no_universalSideDivisor`, `PaperLib.Ring.isEmpty_euclideanDomain_of_no_universalSideDivisor`, `PaperLib.Ring.exists_isUniversalSideDivisor_of_isEuclideanFunction`: Motzkin's universal side-divisor criterion and Euclidean obstruction.
- `PaperLib.QuadraticAlgebra.isUnit_iff_eq_one_or_neg_one_neg_nineteen`, `PaperLib.QuadraticAlgebra.not_exists_isUniversalSideDivisor_neg_nineteen`, `PaperLib.QuadraticAlgebra.ringOfIntegers_neg_nineteen_isPID_and_notEuclidean`: non-Euclidean PID separation on $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})}$.
- `PaperLib.Matrix.hasDiagonalReduction_gl_mul_left_iff`, `PaperLib.Matrix.hasDiagonalReduction_mul_gl_right_iff`, `PaperLib.Ring.gl_row_reduction_iff_mul_factor_unimodular`, `PaperLib.Ring.IsElementaryDivisorRing.exists_gl_row_reduction`, `PaperLib.Ring.IsElementaryDivisorRing.isBezout`, `PaperLib.Ring.exists_gl_row_reduction_of_isBezout_isDomain`: $\mathrm{GL}$-invariance, Kaplansky's $1 \times 2$ row-reduction characterization, and Bézout implications.
- `PaperLib.IsPrincipalIdealRing.isElementaryDivisorRing`, `PaperLib.RingEquiv.isElementaryDivisorRing_iff`, `PaperLib.Ring.IsElementaryDivisorRing.of_field`: Kaplansky's theorem for PIDs, ring-equivalence invariance, and fields.
- `PaperLib.Ring.isElementaryDivisorRing_int`, `PaperLib.Ring.isElementaryDivisorRing_ratPoly`, `PaperLib.Ring.not_isPrincipal_span_two_X_intPoly`, `PaperLib.Ring.not_isBezout_intPoly`, `PaperLib.Ring.not_isElementaryDivisorRing_intPoly`, `PaperLib.QuadraticAlgebra.isElementaryDivisorRing_neg_nineteen`, `PaperLib.Matrix.smithReduction_twoFourSixEighteen_int`: concrete positive and negative elementary divisor witnesses.

**Sources**: [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1967](https://zbmath.org/?q=an%3A0146.06402), *Théorie algébrique des nombres*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Structure Theorems for Finitely Generated Modules over PIDs and Rational Canonical Form

`PaperLib.RingTheory.PrincipalIdealDomain.ModuleStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrincipalIdealDomain/ModuleStructure.lean) · 9 public theorems · 6 definitions · 1,256 lines

Using the Smith normal form existence theorem from `PaperLib.RingTheory.PrincipalIdealDomain.SmithNormalForm`, this module derives the invariant-factor and elementary-divisor structure theorems for finitely generated modules over a principal ideal domain, proves uniqueness of free rank and invariant factors up to associates, and specializes to finitely generated abelian groups and the Frobenius rational canonical form of endomorphisms over a field.

**Main Definitions**

- `PaperLib.RingTheory.InjectiveSpecSmith.companion`: the `n × n` Frobenius companion matrix of a polynomial `p : R[X]`.

**Main Results**

- `PaperLib.RingTheory.InjectiveSpecSmith.fgModule_invariantFactor_decomposition_pid`: invariant-factor decomposition of finitely generated modules over a PID.
- `PaperLib.RingTheory.InjectiveSpecSmith.fgModule_invariantFactor_uniqueness_pid`: uniqueness of free rank and invariant factors up to associates.
- `PaperLib.RingTheory.InjectiveSpecSmith.fgModule_elementaryDivisor_decomposition_pid`: primary cyclic elementary-divisor decomposition for finitely generated modules over a PID.
- `PaperLib.RingTheory.InjectiveSpecSmith.fgAddCommGroup_invariantFactor_and_elementaryDivisor`: specialization to finitely generated abelian groups.
- `PaperLib.RingTheory.InjectiveSpecSmith.charpoly_companion`: characteristic polynomial of `companion n p` for a monic polynomial `p` of degree `n`.
- `PaperLib.RingTheory.InjectiveSpecSmith.minpoly_companion`: minimal polynomial of `companion` for a monic polynomial over a field.
- `PaperLib.RingTheory.InjectiveSpecSmith.frobenius_rationalCanonicalForm_over_field`: rational canonical form via `Module.AEval` and companion blocks `companion`.

**Literature-linked results**

- *theorem, exact match* — Invariant-factor and elementary-divisor structure theorems for finitely generated modules over a PID and abelian groups (4 declarations; Jacobson 1974)
- *theorem, exact match* — Characteristic and minimal polynomials of companion matrices and Frobenius rational canonical form over a field via K[X]-module structure (3 declarations; Lang 2002)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Jacobson 1989, *Basic algebra. II*; Jacobson 1974, *Basic algebra. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Smith Normal Form over PIDs and Determinantal Minor GCD Uniqueness

`PaperLib.RingTheory.PrincipalIdealDomain.SmithNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrincipalIdealDomain/SmithNormalForm.lean) · 34 public theorems · 9 definitions · 1,041 lines

This module develops the theory of Smith normal form for arbitrary rectangular matrices over a principal ideal domain (without assuming a Euclidean algorithm), characterizes the invariant factors via determinantal minor ideals and minor GCDs, and proves associate-uniqueness.

**Main Definitions**

- `PaperLib.RingTheory.InjectiveSpecSmith.rectDiagonal`: rectangular `k × m` diagonal matrix carrying `d : Fin r → R` along its leading main diagonal.
- `PaperLib.RingTheory.InjectiveSpecSmith.IsDivisibilityChain`: predicate that a finite tuple `d : Fin r → R` satisfies `d i ∣ d j` for all `i ≤ j`.
- `PaperLib.RingTheory.InjectiveSpecSmith.minorIdeal`: the `k`-th determinantal ideal of a matrix `A : Matrix (Fin m) (Fin n) R`, generated by all `k × k` minors of `A`.
- `PaperLib.RingTheory.InjectiveSpecSmith.minorGcdK`: the greatest common divisor of all `k × k` minors of `A` in a `NormalizedGCDMonoid`.

**Main Results**

- `PaperLib.RingTheory.InjectiveSpecSmith.exists_smithNormalForm_pid`: every `m × n` matrix over a PID is unimodularly equivalent to a rectangular diagonal matrix whose nonzero diagonal entries form a divisibility chain.
- `PaperLib.RingTheory.InjectiveSpecSmith.invariantFactor_uniqueness_detGcd`: determinantal-minor characterization and associate-uniqueness of Smith normal form invariant factors.
- All proofs in this module use only standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Existence of Smith normal form over a PID and uniqueness of invariant factors via determinantal minor ideals and minor GCD quotients (6 declarations; Jacobson 1974)
- *theorem, exact match* — Invariance of k-th determinantal ideals under two-sided GL-equivalence and minor-GCD formulas for invariant factors (2 declarations; Lang 2002)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Jategaonkar 1970](https://doi.org/10.1007/bfb0060430), *Left principal ideal rings*; Jacobson 1974, *Basic algebra. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Invariant-Factor Decomposition and Divisibility over Principal Ideal Domains

`PaperLib.RingTheory.PrincipalIdealDomain.TorsionInvariantFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrincipalIdealDomain/TorsionInvariantFactors.lean) · 27 public theorems · 14 definitions · 1,000 lines

This module develops invariant-factor chains for finitely generated torsion modules over an arbitrary principal ideal domain `R`, establishes existence and uniqueness (up to associates and exact equality of generated ideals) of invariant-factor decompositions, and proves Jacobson's invariant-factor divisibility theorem for homomorphic images of torsion modules over a PID (Jacobson, *Basic Algebra I*, Exercise 3.9.4), together with concrete `ℤ`-module examples and non-surjectivity obstructions.

**Main declarations**

- `PaperLib.Module.IsPIDInvariantFactorChain` and API (`isPIDInvariantFactorChain_def`, `isPIDInvariantFactorChain_iff`, `isPIDInvariantFactorChain_nil`, `isPIDInvariantFactorChain_singleton_iff`, `isPIDInvariantFactorChain_cons_cons_iff`, `ne_zero`, `not_isUnit`, `dvd_of_le`, `head_dvd`, `dvd_getLast`, `span_antitone`): divisibility chains of nonzero non-unit elements over a commutative ring.
- `PaperLib.Module.isTorsion_of_surjective`, `PaperLib.Module.isTorsion_of_equiv_pi_quotient`: closure of torsion modules under surjections and torsion property of finite products of cyclic quotients.
- `PaperLib.Module.invariantFactors_length_le_of_surjective_pid`, `PaperLib.Module.invariantFactors_dvd_of_surjective_pid`, `PaperLib.Module.invariantFactors_ideal_le_of_surjective_pid`: length monotonicity and tail-aligned invariant-factor divisibility (and ideal containment) under surjective `R`-linear maps.
- `PaperLib.Module.invariantFactors_associated_of_linearEquiv_pid`, `PaperLib.Module.invariantFactors_span_eq_of_linearEquiv_pid`: uniqueness of PID invariant factors up to associates and exact equality of invariant-factor ideal lists under `R`-linear isomorphism.
- `PaperLib.Module.exists_invariantFactors_of_isTorsion_pid`, `PaperLib.Module.exists_invariantFactors_dvd_of_surjective_pid`: existence of invariant-factor decompositions for finitely generated torsion modules over a PID and combined existence-plus- divisibility for arbitrary homomorphic images.
- `PaperLib.Module.isPIDInvariantFactorChain_int_two_six`, `PaperLib.Module.not_isPIDInvariantFactorChain_int_four_six`, `PaperLib.Module.not_isPIDInvariantFactorChain_int_one_two`, `PaperLib.Module.not_isPIDInvariantFactorChain_int_zero`, `PaperLib.Module.exists_surjective_int_two_six_to_three`, `PaperLib.Module.not_exists_surjective_int_six_to_two_two`, `PaperLib.Module.not_exists_surjective_int_two_six_to_four`: concrete `ℤ`-module examples and non-surjectivity obstructions.

**Literature-linked results**

- *theorem, exact match* — Invariant-factor decomposition of finitely generated torsion PID-modules and divisibility inequalities under surjective linear maps (6 declarations; Jacobson 1974)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Jacobson 1974, *Basic algebra. I*


### Motzkin–Samuel Transfinite Derived Sets and Non-Euclidean PIDs

`PaperLib.RingTheory.PrincipalIdealDomain.TransfiniteEuclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PrincipalIdealDomain/TransfiniteEuclidean.lean) · 76 public theorems · 6 definitions · 1,232 lines

Flags: 2 formalization caveats

This module develops Motzkin's and Samuel's transfinite Euclidean theory on commutative rings and integral domains, constructs the transfinite derived filtration $E_\alpha(R)$ indexed by ordinals, establishes the minimal transfinite Euclidean norm and its equivalence with `EuclideanDomain` structures compatible with the given ring operations, proves the universal side-divisor obstruction to transfinite Euclideanity, bridges the finite stages of $E_\alpha(R)$ to canonical `EuclideanDomain.motzkinSet`, and separates PIDs from Euclidean domains via the multiplicative Dedekind–Hasse norm on $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})} \cong \mathbb{Z}[(1 + \sqrt{-19})/2]$.

**Main definitions**

- `PaperLib.RingTheory.PrincipalIdealDomain.IsTransfiniteEuclideanFunction`, `PaperLib.RingTheory.PrincipalIdealDomain.IsTransfiniteEuclidean`: ordinal-valued Euclidean algorithms and transfinite Euclidean commutative rings.
- `PaperLib.RingTheory.PrincipalIdealDomain.motzkinDerivedSet`: the Motzkin–Samuel transfinite derived filtration $E_\alpha(R) \subseteq R \setminus \{0\}$ defined by well-founded recursion on `Ordinal.{u}`.
- `PaperLib.RingTheory.PrincipalIdealDomain.motzkinMinimalOrd`: the pointwise minimal ordinal-valued transfinite Euclidean norm on $R$.
- `PaperLib.RingTheory.PrincipalIdealDomain.IsUniversalSideDivisor`: Motzkin's universal side divisors characterizing the first derived stage $E_1(R) \setminus E_0(R)$.

**Main results**

- `PaperLib.RingTheory.PrincipalIdealDomain.mem_motzkinDerivedSet_of_mul_mem`: Samuel's divisor-closure lemma for transfinite derived sets in an integral domain.
- `PaperLib.RingTheory.PrincipalIdealDomain.motzkinDerivedTransfinite_euclidean_iff_exhaust`: characterization of transfinite Euclidean rings by exhaustion $\bigcup_\alpha E_\alpha(R) = R \setminus \{0\}$.
- `PaperLib.RingTheory.PrincipalIdealDomain.nonempty_euclideanDomain_iff_isTransfiniteEuclidean`: equivalence between transfinite Euclideanity and existence of a compatible `EuclideanDomain` structure on an integral domain.
- `PaperLib.RingTheory.PrincipalIdealDomain.motzkinDerivedSet_natCast_eq_motzkinSet_diff_zero`: agreement of finite stages of $E_\alpha(R)$ with `EuclideanDomain.motzkinSet`.
- `PaperLib.RingTheory.PrincipalIdealDomain.pidUniversalSideDivisor_implies_nonEuclidean`: collapse of the transfinite filtration in the absence of a universal side divisor and the resulting obstruction to Euclideanity on non-field integral domains.
- `PaperLib.RingTheory.PrincipalIdealDomain.motzkinSideDivisor_sqrtNeg19_notEuclidean`: proof that $\mathcal{O}_{\mathbb{Q}(\sqrt{-19})}$ is a PID admitting a multiplicative Dedekind–Hasse norm yet no universal side divisor, no transfinite Euclidean function, and no compatible `EuclideanDomain` structure.

**Literature-linked results**

- *theorem, exact match* — Samuel's transfinite exhaustion characterization of Euclidean rings and minimal ordinal Euclidean algorithm (4 declarations; Samuel 1971)
- *theorem, exact match* — Motzkin's derived-set criterion for Euclidean rings and proof that ℤ[(1+√-19)/2] has no universal side divisor and is a non-Euclidean PID (5 declarations; Motzkin 1949)

**Sources**: [Samuel 1967](https://zbmath.org/?q=an%3A0146.06402), *Théorie algébrique des nombres*; Jacobson 1974, *Basic algebra. I*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*


