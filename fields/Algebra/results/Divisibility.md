# Divisibility

Area `PaperLib.Algebra.Divisibility` of DeepMind's PaperLib: 5 modules, 436 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 94 | Units, Cancellativity, Word Representations, and Alternating Products in Monoids |
| `Garside` | 79 | Garside Monoids, Gaussian Monoids, and Garside Groups |
| `GrothendieckRank` | 69 | Grothendieck Group Rank, Rank-Zero Rigidity, and Cofinal Free Bases |
| `Lcm` | 146 | Divisibility, Greatest Common Divisors, and Least Common Multiples in Monoids |
| `PreSchreier` | 48 | Primal Elements, Pre-Schreier Monoids, Coprimality, and Square-Free Factorizations |

### Units, Cancellativity, Word Representations, and Alternating Products in Monoids

`PaperLib.Algebra.Divisibility.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Divisibility/Defs.lean) · 94 public theorems · 14 definitions · 794 lines

Flags: 1 formalization caveat

This module develops one-sided units, unit-freeness, generating families, word representations, reduced word representations, minimal word length, generator-preserving monoid system isomorphisms, and alternating braid products in multiplicative monoids, together with explicit positive and negative witnesses on additive monoids of natural numbers and integers.

**Main declarations**

- `Monoid.IsLeftUnit`, `Monoid.IsRightUnit`, `Monoid.HasNoNontrivialUnit`, `Monoid.hasNoNontrivialUnit_of_length`: one-sided units and unit-freeness via additive length functions.
- `Monoid.IsGeneratingFamily`, `Monoid.IsWordRep`, `Monoid.IsReducedWordRep`, `Monoid.wordLength`, `Monoid.wordLength_eq_zero_of_not_exists_isWordRep`, `Monoid.wordLength_eq_of_additive_length`: generating families, word representations, reduced word representations, and minimal word length.
- `Monoid.IsMonoidSystemIso`, `Monoid.MonoidSystemIso`: generator-preserving monoid system isomorphisms and equivalence of monoid systems.
- `Monoid.alternatingWord`, `Monoid.alternatingProd`, `MonoidHom.map_alternatingProd`, `MulEquiv.map_alternatingProd`: alternating words and alternating products $\Pi_n(x, y)$.

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Dehornoy, Dynnikov, Rolfsen & Wiest 2008](https://doi.org/10.1090/surv/148), *Ordering Braids*; [Dehornoy & Paris 1999](https://doi.org/10.1112/s0024611599012071), *Gaussian Groups and Garside Groups, Two Generalisations of Artin Groups*


### Garside Monoids, Gaussian Monoids, and Garside Groups

`PaperLib.Algebra.Divisibility.Garside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Divisibility/Garside.lean) · 79 public theorems · 18 definitions · 1,346 lines

This module develops the foundational theory of atomic monoids, lcm-monoids, Gaussian monoids, quasi-Garside and Garside monoids, groups of fractions via left Ore localization, and Gaussian and Garside groups, following Dehornoy--Paris (1999) and Dehornoy (2002). All results are proved under standard Lean axioms.

**Main declarations**

- `Monoid.IsAtom`, `Monoid.IsAtomGenerated`, `Monoid.IsAtomic`, `Monoid.IsAtomic.atomBound`, `Monoid.IsAtomic.hasNoNontrivialUnit`, `Monoid.IsAtomic.isAtomGenerated`, `Monoid.isAtomic_of_length_function`: atoms, atom-generated monoids, bounded atomicity, and factorization into atoms.
- `Monoid.IsLcmMonoid`, `Monoid.IsRightDivLcmMonoid`, `Monoid.isRightDivLcmMonoid_mulOpposite_iff`, `Monoid.IsGaussianMonoid`: lcm-monoids, opposite duality, and Gaussian monoids.
- `Monoid.leftDivisors`, `Monoid.rightDivisors`, `Monoid.IsBalanced`, `Monoid.IsQuasiGarsideMonoid`, `Monoid.IsGarsideMonoid`: left and right divisor sets, balanced elements, quasi-Garside monoids, and Garside monoids.
- `Monoid.IsGroupOfFractions`, `Monoid.IsGroupOfFractions.mulEquivEnvelopingGroup`, `Monoid.oreSetTop`, `Monoid.oreGroupTop`, `Monoid.envelopingGroup_ofMonoidHom_injective`, `Monoid.isGroupOfFractions_envelopingGroup`, `Monoid.IsGaussianGroup`, `Monoid.IsGarsideGroup`: groups of fractions, Ore embedding into the universal enveloping group, and Gaussian and Garside groups.
- `Monoid.isGarsideMonoid_multiplicative_nat`, `Monoid.isGarsideMonoid_multiplicative_nat_prod`, `Monoid.isGarsideGroup_multiplicative_int`, `Monoid.isGaussianGroup_multiplicative_int`, `Monoid.isAtomGenerated_multiplicative_zmod_two`, `Monoid.not_isAtomic_multiplicative_zmod_two`, `Monoid.not_isLcmMonoid_numSemigroup`, `Monoid.not_isLcmMonoid_multiplicative_int`: concrete positive and separation witnesses.

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy, Dynnikov, Rolfsen & Wiest 2008](https://doi.org/10.1090/surv/148), *Ordering Braids*; [Dehornoy & Paris 1999](https://doi.org/10.1112/s0024611599012071), *Gaussian Groups and Garside Groups, Two Generalisations of Artin Groups*; [Dehornoy 2002](https://doi.org/10.1016/s0012-9593(02)01090-x), *Groupes de Garside*; [Garside 1969](https://doi.org/10.1093/qmath/20.1.235), *The braid group and other groups*


### Grothendieck Group Rank, Rank-Zero Rigidity, and Cofinal Free Bases

`PaperLib.Algebra.Divisibility.GrothendieckRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Divisibility/GrothendieckRank.lean) · 69 public theorems · 11 definitions · 1,010 lines

Flags: 2 formalization caveats

This module develops the Grothendieck group completion and rational rank of commutative monoids, the rank-zero finite group rigidity theorem for finitely generated cancellative commutative monoids, and the existence of full-rank cofinal free bases on finitely generated cancellative commutative monoids.

**Main declarations**

- `AddCommGroup.cardinalRatRank`, `AddCommGroup.ratRank`: cardinal and natural-number torsion-free rational rank $\dim_{\mathbb{Q}}(\mathbb{Q} \otimes_{\mathbb{Z}} G)$ of an additive commutative group $G$, proven equal whenever $\mathbb{Q} \otimes_{\mathbb{Z}} G$ is finite-dimensional.
- `AddCommMonoid.cardinalGrothendieckRank`, `AddCommMonoid.grothendieckRank`: cardinal and natural-number torsion-free rank of an additive commutative monoid $P$ via $\mathrm{Gp}(P)$.
- `AddSubmonoid.toAddSubgroupOfFinite`: promotion of an additive submonoid of a finite additive group to an additive subgroup.
- `Algebra.GrothendieckAddGroup.ofAddEquivOfRankZero`: canonical additive isomorphism $P \simeq_+ \mathrm{Gp}(P)$ when $P$ is finitely generated, cancellative, and of rank zero.
- `AddCommMonoid.freeSubmonoidEquivOfLinearIndependent`: canonical additive equivalence $(\iota \to \mathbb{N}) \simeq_+ \langle \mathrm{range}(q) \rangle_{\mathbb{N}}$ when the Grothendieck images of $q : \iota \to P$ are $\mathbb{Z}$-linearly independent.
- `AddCommMonoid.IsCofinalFreeBasis`, `AddCommMonoid.exists_isCofinalFreeBasis`, `AddCommMonoid.cofinalFreeBasis`: full-rank cofinal free basis property and canonical basis extraction for finitely generated cancellative commutative monoids.

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [García-Sánchez & Ojeda 2010](https://doi.org/10.2140/pjm.2010.248.91), *Uniquely presented finitely generated commutative monoids*


### Divisibility, Greatest Common Divisors, and Least Common Multiples in Monoids

`PaperLib.Algebra.Divisibility.Lcm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Divisibility/Lcm.lean) · 146 public theorems · 19 definitions · 1,043 lines

Flags: 4 formalization caveats

This module develops left and right divisibility preorders in multiplicative monoids, their antisymmetry in cancellative monoids without nontrivial units, subset and binary greatest common divisors and least common multiples, the conditional least common multiple step, existence and uniqueness of irreducible fractions, and concrete positive and negative witnesses on the additive monoid of natural numbers and the numerical submonoid $\{e^n \mid n \neq 1\}$.

**Main declarations**

- `Monoid.LeftDvd`, `Monoid.RightDvd`, `Monoid.leftDvd_iff_dvd`, `Monoid.rightDvd_iff_op_dvd`, `Monoid.rightDvd_iff_dvd_right`, `Monoid.leftDvd_antisymm`, `Monoid.rightDvd_antisymm`: left and right divisibility relations, divisibility bridges, and antisymmetry under cancellation and unit-freeness.
- `Monoid.IsLeftGcdSet`, `Monoid.IsRightLcmSet`, `Monoid.IsRightGcdSet`, `Monoid.IsLeftLcmSet`, `Monoid.IsLeftGcd`, `Monoid.IsRightLcm`, `Monoid.IsRightGcd`, `Monoid.IsLeftLcm`, `Monoid.HasLeftGcd`, `Monoid.HasRightLcm`, `Monoid.HasRightGcd`, `Monoid.HasLeftLcm`, `Monoid.leftGcd`, `Monoid.rightLcm`, `Monoid.rightGcd`, `Monoid.leftLcm`: subset and binary greatest common divisors and least common multiples, existence predicates, and totalized choice functions defaulting to $1$.
- `Monoid.isRightLcm_mul_left_iff`, `Monoid.hasRightLcm_mul_left_iff`, `Monoid.isLeftLcm_mul_right_iff`, `Monoid.hasLeftLcm_mul_right_iff`: conditional least common multiple step equivalences.
- `Monoid.IsLeftGcd.isLeftGcd_one_of_eq_mul`, `Monoid.IsLeftGcd.eq_denom_of_mul_eq_of_isRightLcm`, `Monoid.IsRightGcd.isRightGcd_one_of_eq_mul`, `Monoid.IsRightGcd.eq_denom_of_mul_eq_of_isLeftLcm`: existence and uniqueness of irreducible left and right fractions.

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Dehornoy & Paris 1999](https://doi.org/10.1112/s0024611599012071), *Gaussian Groups and Garside Groups, Two Generalisations of Artin Groups*


### Primal Elements, Pre-Schreier Monoids, Coprimality, and Square-Free Factorizations

`PaperLib.Algebra.Divisibility.PreSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Divisibility/PreSchreier.lean) · 48 public theorems · 0 definitions · 566 lines

This module develops square-free presentations, finite-product square-free projections, Zafrullah's nonzero-element characterizations of primal elements and pre-Schreier (decomposition) monoids, finite-product coprimality, full finite-product square-free characterizations, cross-product association cancellation, and coprime power and square decompositions in cancellative decomposition monoids with zero, together with concrete realizations over $\mathbb{Z}$ and $\mathbb{Z}[X]$.

**Main declarations**

- `squarefree_iff_forall_sq_mul`, `squarefree_iff_not_exists_sq_mul`, `squarefree_tfae`, `not_squarefree_iff_exists_sq_mul`: non-unit square-factor characterizations of `Squarefree`.
- `Units.squarefree_mul_right`, `IsUnit.squarefree_mul_right`, `Units.squarefree_mul_left`, `IsUnit.squarefree_mul_left`, `squarefree_neg_iff`: unit and distributive-negation invariance of `Squarefree`.
- `Squarefree.of_finset_prod`, `IsRelPrime.of_squarefree_finset_prod`, `Squarefree.pairwise_isRelPrime_of_finset_prod`, `Squarefree.of_prod`, `IsRelPrime.of_squarefree_prod`, `Squarefree.pairwise_isRelPrime_of_prod`: factor and pairwise relative-primality projections of square-free finite products in a `CommMonoid`.
- `isPrimal_iff_forall_ne_zero`, `decompositionMonoid_iff_forall_ne_zero_isPrimal`, `DecompositionMonoid.of_forall_ne_zero_isPrimal`, `decompositionMonoid_iff_forall_ne_zero`, `decompositionMonoid_iff_forall_mul_ne_zero`: Zafrullah's nonzero-element characterizations of `IsPrimal` and `DecompositionMonoid`.
- `IsRelPrime.fintype_prod_left`, `IsRelPrime.fintype_prod_right`, `IsRelPrime.fintype_prod_left_iff`, `IsRelPrime.fintype_prod_right_iff`, `IsRelPrime.prod_prod_iff`, `IsRelPrime.fintype_prod_fintype_prod_iff`, `IsRelPrime.dvd_of_mul_eq_mul_left`, `IsRelPrime.dvd_of_mul_eq_mul_right`: finite-product relative primality equivalences and cross-divisibility.
- `squarefree_finset_prod_iff`, `squarefree_fintype_prod_iff`: complete finite-product characterizations of `Squarefree` under `CommMonoidWithZero`, `IsCancelMulZero`, and `DecompositionMonoid`.
- `IsRelPrime.associated_left_of_mul_eq_mul`, `IsRelPrime.associated_right_of_mul_eq_mul`: cross-product association cancellation from $a b = c d$.
- `IsRelPrime.exists_associated_pow_of_mul_eq_pow`, `IsRelPrime.exists_associated_sq_of_mul_eq_sq`, `IsRelPrime.exists_associated_pow_of_finset_prod_eq_pow`, `IsRelPrime.exists_associated_sq_of_finset_prod_eq_sq`: coprime $n$-th power and square decompositions for binary and nonempty finite products.

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Zafrullah 1987](https://doi.org/10.1080/00927878708823512), *On a property of pre-schreier domains*; [Cohn 1968](https://doi.org/10.1017/s0305004100042791), *Bezout rings and their subrings*


