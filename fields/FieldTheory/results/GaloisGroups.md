# Galois Groups

Area `PaperLib.FieldTheory.GaloisGroups` of DeepMind's PaperLib: 21 modules, 495 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Alternating` | 27 | Alternating Galois Group Containment and Monic Coefficient Polynomials |
| `CompositeWreath` | 62 | Composite Polynomial Root Fibers, Imprimitivity, and Wreath Embeddings |
| `CompositionNorm` | 30 | Composition Irreducibility and Polynomial Extension Norms |
| `DisjointCritWreath/BranchLocus` | 13 | Recursive Branch Locus of Iterated Preimage Towers |
| `DisjointCritWreath/CoherentLabeling` | 11 | Coherent Preimage-Tree Labelings and First-Level Galois Action |
| `DisjointCritWreath/ConstantDescent` | 15 | Constant-Field Descent for Iterated Preimage Extensions |
| `DisjointCritWreath/GeometricTower` | 5 | Exact Geometric Tower Degrees under Disjoint Projective Critical Orbits |
| `DisjointCritWreath/PolynomialTower` | 5 | Tameness at Infinity and Exact Tower Degrees for Polynomial Maps |
| `DisjointCritWreath/Ramification` | 31 | Projective Critical Points, Characteristic-Free Separability, and Genus-Zero Ramification |
| `DisjointCritWreath/Witnesses` | 5 | Domain-Authentic Positive and Sharpness Witnesses for Disjoint-Orbit Wreath Products |
| `DisjointCritWreath/WreathIsomorphism` | 11 | Arboreal Galois Wreath Isomorphisms under Disjoint Critical Orbits |
| `IteratedGalois` | 66 | Iterated Galois Groups and Arboreal Representations of Rational Maps |
| `JordanCriterion` | 22 | Jordan's Prime-Cycle Criterion and the Newton Index |
| `NonMonicReduction` | 27 | Non-Monic Dedekind Reduction via Monicization |
| `RadicalAffine` | 46 | One-Dimensional Affine Galois Representations of Radical Polynomials |
| `SimpleResolvent/PairResultants` | 14 | Pair-Sum and Pair-Product Resolvents, Resultant Identities, and Quartic Sharpness |
| `SimpleResolvent/PermGroup` | 18 | Degree-`n` Permutation Galois Group Realization |
| `SimpleResolvent/SoicherTheorem` | 32 | Field-Coefficient Multivariable Resolvent Polynomial and Soicher's Orbit Theorem |
| `UnicriticalWreath/Basic` | 38 | Coset-Coupled Wreath Subgroups, Radical-Coherent Labelings, and Closedness |
| `UnicriticalWreath/Isomorphism` | 13 | Arboreal Galois Wreath Isomorphisms for Unicritical Polynomials |
| `UnicriticalWreath/Kummer` | 4 | Cyclotomic Invariance and $s$-Adic Kummer Independence for Unicritical Polynomials |

### Alternating Galois Group Containment and Monic Coefficient Polynomials

`PaperLib.FieldTheory.GaloisGroups.Alternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/Alternating.lean) · 27 public theorems · 3 definitions · 426 lines

This module develops paper-independent algebraic infrastructure for monic polynomials specified by coefficient sequences or finite coefficient tuples together with the alternating-group Galois containment predicate `Polynomial.ContainsAlternatingGaloisGroup`, proved strictly under standard Lean axioms:

1. **Monic polynomials from coefficient sequences (`Polynomial.monicOfCoeffs`) and finite tuples (`Polynomial.monicOfFinCoeffs`)**: constructs `X ^ n + ∑ k < n, C (c k) * X ^ k` over any semiring `R` with `@[simp, grind =]` API for coefficients, monicity, degree, base change, extensionality, and membership in `Polynomial.monicPolysOfNatDegree`.
2. **Alternating-group containment (`Polynomial.ContainsAlternatingGaloisGroup`)**: built directly on `Polynomial.HasFullSymmetricGaloisGroup` and the discriminant test `Polynomial.Separable.isSquare_discr_iff_range_le_alternatingGroup`. Proves the characteristic `≠ 2` bridge `hasFullSymmetricGaloisGroup_of_containsAlternating_of_not_isSquare_discr`, the converse `not_isSquare_discr_of_hasFullSymmetricGaloisGroup` for degrees `n ≥ 2`, the modular discriminant reduction `isSquare_discr_map_zmod_of_isSquare`, and the integral union reduction `not_containsAlternating_or_isSquare_discr_of_not_hasFullSymmetric`.
3. **Concrete rational witnesses**: verifies that `X ^ 2 - 2 : ℚ[X]` satisfies `ContainsAlternatingGaloisGroup`, `¬ IsSquare discr`, and `HasFullSymmetricGaloisGroup`, while `X ^ 2 - 1 : ℚ[X]` has square discriminant and fails `HasFullSymmetricGaloisGroup`.

**Main declarations**

- `Polynomial.monicOfCoeffs`, `Polynomial.monicOfCoeffs_def`, `Polynomial.monicOfCoeffs_zero`, `Polynomial.coeff_monicOfCoeffs`, `Polynomial.monicOfCoeffs_monic`, `Polynomial.natDegree_monicOfCoeffs`, `Polynomial.monicOfCoeffs_map`, `Polynomial.monicOfCoeffs_eq_iff`, `Polynomial.monicOfCoeffs_mem_monicPolysOfNatDegree`.
- `Polynomial.monicOfFinCoeffs`, `Polynomial.monicOfFinCoeffs_def`, `Polynomial.monicOfFinCoeffs_eq_monicOfCoeffs`, `Polynomial.coeff_monicOfFinCoeffs`, `Polynomial.monicOfFinCoeffs_monic`, `Polynomial.natDegree_monicOfFinCoeffs`, `Polynomial.monicOfFinCoeffs_map`.
- `Polynomial.ContainsAlternatingGaloisGroup`, `Polynomial.containsAlternatingGaloisGroup_def`, `Polynomial.ContainsAlternatingGaloisGroup.separable`, `Polynomial.ContainsAlternatingGaloisGroup.alternatingGroup_le`, `Polynomial.HasFullSymmetricGaloisGroup.containsAlternatingGaloisGroup`, `Polynomial.hasFullSymmetricGaloisGroup_of_containsAlternating_of_not_isSquare_discr`, `Polynomial.not_isSquare_discr_of_hasFullSymmetricGaloisGroup`, `Polynomial.isSquare_discr_map_zmod_of_isSquare`, `Polynomial.not_containsAlternating_or_isSquare_discr_of_not_hasFullSymmetric`.
- `Polynomial.not_isSquare_discr_X_sq_sub_two`, `Polynomial.containsAlternatingGaloisGroup_X_sq_sub_two`, `Polynomial.hasFullSymmetricGaloisGroup_X_sq_sub_two`, `Polynomial.isSquare_discr_X_sq_sub_one`, `Polynomial.not_hasFullSymmetricGaloisGroup_X_sq_sub_one`.

**Literature-linked results**

- *theorem, close match* — Discriminant parity criterion in characteristic != 2 bridging alternating Galois group containment and full symmetric Galois group S_n. (5 declarations; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Morandi 1996](https://doi.org/10.1007/978-1-4612-4040-2), *Field and Galois Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Composite Polynomial Root Fibers, Imprimitivity, and Wreath Embeddings

`PaperLib.FieldTheory.GaloisGroups.CompositeWreath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/CompositeWreath.lean) · 62 public theorems · 6 definitions · 929 lines

When `p.comp q` in `F[X]` has `p ≠ 0` and `1 ≤ q.natDegree`, evaluating `q` fibers the roots of `p.comp q` over the roots of `p`. This module constructs the composite root projection and fibers, proves their Galois equivariance and block imprimitivity, characterizes `(Gal.restrictComp).ker`, deduces the Galois primitivity obstruction to polynomial decomposability (with rational quartic witnesses `X ^ 4 - 2` and `X ^ 4 + X + 1`), and constructs injective embeddings into permutation wreath products attached to intermediate subfields of simple root extensions.

**Main declarations**

- `Polynomial.compRootProj`, `Polynomial.compRootFiber`: composite root projection and fibers.
- `Polynomial.splits_map_of_splits_map_comp`, `Polynomial.splits_map_sub_C_of_splits_map_comp`, `Polynomial.compRootProj_surjective_of_splits`, `Polynomial.Separable.of_comp_left`, `Polynomial.natCard_compRootFiber`, `Polynomial.compRootProj_smul_eq_restrictComp_smul`: splitting/separability descent, surjectivity, fiber cardinality, and Galois equivariance.
- `Polynomial.Gal.smul_compRootFiber`, `Polynomial.Gal.isBlock_compRootFiber`, `Polynomial.Gal.mem_ker_restrictComp_tfae`, `Polynomial.Gal.compKerToPiPerm`, `Polynomial.Gal.compKerToPiPerm_injective`, `Polynomial.Gal.natCard_ker_restrictComp_dvd`, `Polynomial.Gal.natCard_gal_comp_dvd`: fiber block property, kernel 3-way equivalence, injective fiberwise permutation embedding, and order divisibilities.
- `Polynomial.Gal.not_isPreprimitive_comp`, `Polynomial.IsIndecomposable.of_isPreprimitive_gal`, `Polynomial.isDecomposable_X_pow_four_sub_two`, `Polynomial.not_isPreprimitive_gal_X_pow_four_sub_two`, `Polynomial.isPreprimitive_gal_X_pow_four_add_X_add_one`, `Polynomial.isIndecomposable_X_pow_four_add_X_add_one`: primitivity obstruction to decomposability and concrete rational quartic witnesses over `ℚ`.
- `Polynomial.intermediateFieldRootBlock`, `Polynomial.intermediateFieldBlockOrbit`, `Polynomial.intermediateFieldWreathHom`, `Polynomial.natCard_intermediateFieldRootBlock`, `Polynomial.stabilizer_intermediateFieldRootBlock`, `Polynomial.natCard_intermediateFieldBlockOrbit`, `Polynomial.intermediateFieldWreathHom_injective`, `Polynomial.intermediateFieldWreathHom_right`, `Polynomial.comap_intermediateFieldWreathHom_range_inl`, `Polynomial.natDegree_eq_finrank_mul_finrank_of_le_adjoin`, `Polynomial.natCard_gal_dvd_factorial_pow_mul_factorial`: intermediate-field root blocks, wreath-product embeddings, and degree/order divisibility.

**Literature-linked results**

- *theorem, close match* — Composite polynomial root fibers over roots of the outer factor form imprimitivity blocks and embed Gal(p o q) into a permutational wreath product. (8 declarations; Odoni 1985)
- *theorem, close match* — Functional decomposition of polynomials and the Galois primitivity obstruction to decomposability. (6 declarations; Ritt 1922)
- *theorem, close match* — Krasner--Kaloujnine wreath product embedding of an imprimitive permutation group attached to an intermediate subfield block system. (6 declarations; Dixon & Mortimer 1996)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; Wielandt 1964, *Finite Permutation Groups*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Odoni 1985](https://doi.org/10.1112/plms/s3-51.3.385), *The Galois Theory of Iterates and Composites of Polynomials*; [Ritt 1922](https://doi.org/10.1090/s0002-9947-1922-1501189-9), *Prime and Composite Polynomials*


### Composition Irreducibility and Polynomial Extension Norms

`PaperLib.FieldTheory.GaloisGroups.CompositionNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/CompositionNorm.lean) · 30 public theorems · 7 definitions · 1,020 lines

Flags: 1 formalization caveat

For a finite field extension `K / F`, lifting an `F`-basis of `K` coefficientwise equips `K[X]` with a finite free `F[X]`-algebra structure. This module defines the polynomial extension norm `Polynomial.algNorm F u : F[X]` of `u : K[X]` as the `F[X]`-algebra norm on `K[X]`, establishes its multiplicativity, constant/scalar specializations, leading-coefficient and monicity preservation, exact degree formula `[K : F] * u.natDegree`, and Cayley--Hamilton divisibility, and proves the Schinzel--Capelli composition irreducibility criterion together with Schinzel's norm identity and canonical factorization transfer for `f.comp g`, illustrated on the rational quartic witnesses `X ^ 4 + 1 = (X ^ 2 + 1).comp (X ^ 2)` and `X ^ 4 + 4 = (X ^ 2 + 4).comp (X ^ 2) = (X ^ 2 - 2 * X + 2) * (X ^ 2 + 2 * X + 2)`.

**Main declarations**

- `Polynomial.algNorm`, `Polynomial.algNormMonoidHom`: polynomial extension norm `K[X] → F[X]` for a finite field extension `K / F`.
- `Polynomial.algNorm_C`, `Polynomial.algNorm_map_algebraMap`, `Polynomial.leadingCoeff_algNorm`, `Polynomial.Monic.algNorm`, `Polynomial.natDegree_algNorm`, `Polynomial.dvd_map_algNorm`: scalar/base-polynomial specializations, leading coefficient, monicity preservation, degree multiplication, and Cayley--Hamilton divisibility.
- `Polynomial.irreducible_comp_iff_irreducible_map_sub_C`, `Polynomial.irreducible_comp_iff_irreducible_map_sub_root`: Schinzel--Capelli composition irreducibility over an arbitrary field `F`.
- `Polynomial.algNorm_map_sub_C_eq`, `Polynomial.irreducible_algNorm_of_dvd_map_sub_C`, `Polynomial.algNorm_eq_iff_of_monic_irreducible_dvd_map_sub_C`, `Polynomial.comp_eq_C_mul_prod_algNorm_pow`: Schinzel--Capelli norm identity and canonical factorization theorem.
- `Polynomial.irreducible_X_sq_sub_C_root_X_sq_add_one_rat`, `Polynomial.irreducible_X_sq_add_one_comp_X_sq_rat`, `Polynomial.exists_splittingField_algNorm_factorization_X_pow_four_add_four_rat`, `Polynomial.irreducible_X_sq_sub_two_mul_X_add_two_rat`, `Polynomial.irreducible_X_sq_add_two_mul_X_add_two_rat`, `Polynomial.X_pow_four_add_four_eq_comp_and_mul_rat`: concrete rational witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Capelli--Schinzel composition irreducibility criterion (f o g is irreducible over F iff g(X) - alpha is irreducible over F(alpha)), norm identity, and canonical factorization transfer. (6 declarations; Schinzel 2000)

**Sources**: [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Recursive Branch Locus of Iterated Preimage Towers

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.BranchLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/BranchLocus.lean) · 13 public theorems · 1 definitions · 1,021 lines

Let $K$ be a field and $(p, q) \in K[X]^2$ a coprime rational map pair of formal degree $d \ge 1$ with nonzero Wronskian $W(p, q) \ne 0$. This module establishes the valuation-theoretic ingredients governing the branch locus of the level-$n$ preimage splitting field over $\mathrm{RatFunc}\,K$:

1. **Orbit disjointness equivalence and projective functoriality**: `Set.forall_iterate_eq_iff_of_one_le` proves that pairwise disjointness and injectivity of postcritical orbits over all $m, n \in \mathbb{N}$ is equivalent to pairwise disjointness and injectivity over positive iterates $m, n \ge 1$. Along any $K$-algebra homomorphism of fields, `P1.map` commutes with `evalP1` and preserves/reflects membership in `criticalPointsP1`.
2. **Valuation-ring double-root specialization**: If two distinct level-$1$ preimages $u \ne v$ of a transcendental element $t \in M$ specialize to the same point $\gamma \in \mathbb{P}^1(K)$ modulo a place $Q$ of $M / K$, then $\gamma \in \mathrm{Crit}_{\mathbb{P}^1}(p, q; K)$ (`Polynomial.mem_criticalPointsP1_of_two_roots_same_ord`).
3. **Recursive level-$n$ branch-place bound**: Over an algebraically closed field $K$, every branch place of the level-$n$ Galois preimage splitting field $E_n = (\mathrm{RatFunc}\,K)(F_n^{-1}(0))$ over $\mathrm{RatFunc}\,K$ has the form `((evalP1 K d p q)^[m] a).ratFuncPlace` for some critical point $a \in \mathrm{Crit}_{\mathbb{P}^1}(p, q; K)$ and iterate index $1 \le m \le n$ (`Polynomial.branchPlaces_adjoin_rootSet_iteratedPreimagePoly_subset`).

**Main declarations**

- `Set.forall_iterate_eq_iff_of_one_le`
- `Polynomial.map_evalP1`, `Polynomial.map_evalP1_iterate`, `Polynomial.mem_criticalPointsP1_map_iff`, `Polynomial.image_map_criticalPointsP1`
- `Polynomial.mem_criticalPointsP1_of_two_roots_same_ord`
- `Polynomial.mem_rootSet_iteratedPreimagePoly_succ_iff`, `Polynomial.splits_iteratedPreimagePoly_one_of_splits`
- `Polynomial.algEquivAdjoinRootOne`, `Polynomial.algEquivAdjoinRootOne_X`, `Polynomial.restrict_map_ratFuncPlace_eq_evalP1`, `Polynomial.isUnramified_map_iff_of_isAlgClosed`, `Polynomial.iteratedPreimagePoly_dvd_succ_of_mem_rootSet_one`
- `Polynomial.branchPlaces_adjoin_rootSet_iteratedPreimagePoly_subset`

**Literature-linked results**

- *theorem, close match* — Double-root specialization to critical points and recursive containment of the level-n branch locus inside the postcritical orbits {f^m(a) : a in Crit, 1 &lt;= m &lt;= n}. (3 declarations; Juul, Kurlberg, Madhu & Tucker 2016)
- *theorem, close match* — Characteristic-free control of branch places for iterated rational-function preimage splitting fields. (2 declarations; Juul 2019)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*


### Coherent Preimage-Tree Labelings and First-Level Galois Action

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.CoherentLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/CoherentLabeling.lean) · 11 public theorems · 13 definitions · 1,189 lines

Let $K$ be an arbitrary field, $(p, q) \in K[X]^2$ a rational map pair of formal degree $d \ge 1$ with nonvanishing Wronskian $W(p, q) \ne 0$, and $E / \mathrm{RatFunc}\,K$ an extension generated by all iterated preimages $\bigcup_{n \ge 0} F_n^{-1}(0)$ over which every $F_n$ splits. Writing $F = L_1 \cap \overline{K}$ (`Polynomial.preimageConstField d p q E`), $F(t) = (\mathrm{RatFunc}\,K)(F)$ (`Polynomial.preimageConstFunctionField d p q E`), and $\mathcal{Q} = \mathrm{Gal}(L_1 / F(t))$ acting on the $d$ roots $F_1^{-1}(0)$ via a level-$1$ bijection $e_1 : \mathrm{Fin}\,d \simeq F_1^{-1}(0)$ (`Polynomial.preimageFirstLevelGalSubgroup`), this module proves:

1. **First-level Galois permutation subgroup (`Polynomial.preimageFirstLevelGalSubgroup`)**: Faithful identification $\mathrm{Gal}(L_1 / F(t)) \simeq \mathcal{Q} \le \mathrm{Sym}(\mathrm{Fin}\,d)$ (`Polynomial.preimageFirstLevelGalEquiv`) and exact cardinality $|\mathcal{Q}| = [L_1 : F(t)]$ (`Polynomial.card_preimageFirstLevelGalSubgroup`).
2. **Coherent preimage-tree labelings (`Polynomial.coherentPreimageTreeLabeling`)**: Lifting the base-change isomorphism $F(t) \simeq_F F(u)$ ($t \mapsto u$) through `IsSplittingField.lift` across each level-$n$ root $u \in F_n^{-1}(0)$ constructs a coherent infinite preimage-tree labeling $T$ such that every $\sigma \in \mathrm{Aut}_{F(t)}(E)$ maps under `Polynomial.arborealGalHom T` into `TreeAut.iteratedWreathSubgroup (Fin d) Q` (`Polynomial.fixingSubgroup_map_arborealGalHom_coherent_le`).

**Main declarations**

- `Polynomial.normal_of_adjoin_iUnion_iteratedPreimagePoly_eq_top`
- `Polynomial.preimageFirstLevelPermHom`, `Polynomial.preimageFirstLevelPermHom_apply`, `Polynomial.coe_e1_preimageFirstLevelPermHom_apply`, `Polynomial.preimageFirstLevelGalSubgroup`, `Polynomial.preimageFirstLevelGalSubgroup_def`, `Polynomial.mem_preimageFirstLevelGalSubgroup_iff`, `Polynomial.isSplittingField_extendScalars_of_splits`, `Polynomial.preimageFirstLevelGalEquiv`, `Polynomial.coe_e1_preimageFirstLevelGalEquiv_apply`, `Polynomial.coe_preimageFirstLevelGalEquiv_symm_apply`, `Polynomial.card_preimageFirstLevelGalSubgroup`
- `Polynomial.coherentPreimageTreeLabeling`, `Polynomial.coherentPreimageTreeLabeling_levelOne`, `Polynomial.fixingSubgroup_map_arborealGalHom_coherent_le`

**Literature-linked results**

- *theorem, close match* — Coherent labeling of the infinite preimage tree embedding the geometric arboreal Galois group Aut_{F(t)}(E) into the iterated wreath subgroup W_Q generated by the first-level Galois group Q. (7 declarations; Juul, Kurlberg, Madhu & Tucker 2016)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*


### Constant-Field Descent for Iterated Preimage Extensions

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.ConstantDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/ConstantDescent.lean) · 15 public theorems · 3 definitions · 1,182 lines

Let $K$ be an arbitrary field (of arbitrary characteristic, not necessarily perfect) and $(p, q) \in K[X]^2$ a rational map pair of formal degree $d \ge 1$ with nonvanishing Wronskian $W(p, q) \ne 0$. Given an overfield $E / \mathrm{RatFunc}\,K$ in which the level-$1$ preimage polynomial $F_1(X) = p(X) - t\,q(X)$ splits, write $L_n = (\mathrm{RatFunc}\,K)(F_n^{-1}(0)) \subseteq E$, let $F = L_1 \cap \overline{K}$ be the relative algebraic closure of $K$ in $L_1$ (`Polynomial.preimageConstField`), and let $F(t) = (\mathrm{RatFunc}\,K)(F) \subseteq L_1$ (`Polynomial.preimageConstFunctionField`).

**Main declarations**

- `Polynomial.preimageConstField`, `Polynomial.preimageConstField_def`, `Polynomial.mem_preimageConstField_iff`
- `Polynomial.preimageConstFunctionField`, `Polynomial.preimageConstFunctionField_def`
- `Polynomial.adjoin_rootSet_iteratedPreimagePoly_one_le`, `Polynomial.preimageConstFunctionField_le_adjoin_rootSet_one`, `Polynomial.preimageConstFunctionField_le_adjoin_rootSet`
- `Polynomial.finiteDimensional_preimageConstField`, `Polynomial.normal_preimageConstField`, `Polynomial.isSeparable_preimageConstField`
- `Polynomial.finrank_adjoin_rootSet_one_over_preimageConstFunctionField_eq`, `Polynomial.finrank_adjoin_rootSet_over_preimageConstFunctionField_ge`
- `Polynomial.pow_sum_finrank_le_finrank_of_disjoint_critOrbits`, `Polynomial.pow_sum_finrank_le_finrank_one_right_of_disjoint_affineCritOrbits`

**Literature-linked results**

- *theorem, close match* — Constant-field properties and Stichtenoth's degree preservation under separable and algebraic constant-field extensions of function fields. (7 declarations; Stichtenoth 2009)
- *theorem, close match* — Descending geometric tower-degree bounds over Kbar(t) down to the exact constant-extended function field F(t) under disjoint critical orbits. (2 declarations; Juul, Kurlberg, Madhu & Tucker 2016)
- *theorem, close match* — Characteristic-free constant-field descent across separable and purely inseparable constant extensions. (2 declarations; Juul 2019)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*


### Exact Geometric Tower Degrees under Disjoint Projective Critical Orbits

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.GeometricTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/GeometricTower.lean) · 5 public theorems · 0 definitions · 868 lines

Let $K$ be an algebraically closed field and $(p, q) \in K[X]^2$ a coprime rational map pair of formal degree $d \ge 1$ with $W(p, q) \ne 0$ whose critical orbits on $\mathbb{P}^1(K)$ are pairwise disjoint and injective: $$\forall a, b \in \mathrm{Crit}_{\mathbb{P}^1}(p, q; K),\;\forall m, n \in \mathbb{N},\quad f^{\circ m}(a) = f^{\circ n}(b) \iff m = n \land a = b.$$ Combining recursive branch-locus control (`Polynomial.branchPlaces_adjoin_rootSet_iteratedPreimagePoly_subset`), valuation-ring double-root specialization (`Polynomial.mem_criticalPointsP1_of_two_roots_same_ord`), genus-zero Hurwitz rigidity (`RatFunc.finrank_eq_one_of_forall_isUnramified`), and Galois diamond degree multiplicativity, this module proves that the $d$ depth-$n$ subtree splitting fields over $E_1$ are mutually linearly disjoint, yielding the exact geometric tower degree $$[E_n : \mathrm{RatFunc}\,K] = [E_1 : \mathrm{RatFunc}\,K]^{\sum_{k &lt; n} d^k}$$ for every $n \in \mathbb{N}$ (`Polynomial.finrank_adjoin_rootSet_iteratedPreimagePoly_of_disjoint_critOrbits`).

**Main declarations**

- `IntermediateField.finrank_sup_eq_mul_of_inf_eq_bot`
- `Polynomial.nu_over_bu_props`
- `Polynomial.ord_finite_pos_of_restrict_eq`, `Polynomial.ord_infty_pos_of_restrict_eq`
- `Polynomial.finrank_adjoin_rootSet_iteratedPreimagePoly_of_disjoint_critOrbits`

**Literature-linked results**

- *theorem, exact match* — Galois diamond (natural irrationalities) degree multiplicativity [K_1 K_2 : F] = [K_1 : F] [K_2 : F] when K_1/F is normal and K_1 cap K_2 = F. (1 declaration; Lang 2002)
- *theorem, exact match* — Exact geometric tower degree [E_n : K(t)] = [E_1 : K(t)]^(sum_{k&lt;n} d^k) via branch-disjoint linear disjointness of subtree splitting fields over algebraically closed K. (4 declarations; Juul, Kurlberg, Madhu & Tucker 2016)
- *theorem, close match* — Inductive geometric tower-degree calculation for iterated rational maps in arbitrary characteristic. (1 declaration; Juul 2019)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Völklein 1996](https://doi.org/10.1017/cbo9780511471117), *Groups as Galois Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*


### Tameness at Infinity and Exact Tower Degrees for Polynomial Maps

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.PolynomialTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/PolynomialTower.lean) · 5 public theorems · 0 definitions · 1,352 lines

Let $K$ be an algebraically closed field and $p \in K[X]$ a polynomial of degree $d \ge 2$ with $(d : K) \ne 0$. Viewing $p$ as the rational map $(p, 1)$ of formal degree $d$, every finite critical point $a \in K$ satisfies $p'(a) = 0$, while $\infty$ is always a fixed projective critical point ($p^{[m]}(\infty) = \infty$) whose preimage ramification is completely tame:

1. **Hurwitz tame-at-$\infty$ rigidity**: over an algebraically closed constant field $K$, any finite separable extension $F / \mathrm{RatFunc}\,K$ unramified at all finite places and tamely ramified over $\infty$ ($\mathrm{char}(K) \nmid e(Q \mid P_\infty)$ for all $Q \mid P_\infty$) must have $[F : \mathrm{RatFunc}\,K] = 1$ (`RatFunc.finrank_eq_one_of_forall_isUnramified_ne_infty_of_isTame`).
2. **Tame $\infty$-adic ramification in polynomial preimage splitting fields**: for every level $n \in \mathbb{N}$ and every place $Q$ of $M = (\mathrm{RatFunc}\,K)(F_n^{-1}(0))$ lying over $P_\infty$, $e(Q \mid P_\infty) \mid d^n$ by Newton-polygon valuation at $P_\infty$ and Abhyankar's lemma (`Polynomial.ramificationIdx_adjoin_rootSet_iteratedPreimagePoly_one_right_infty`).
3. **Exact geometric tower degree under disjoint affine critical orbits**: when $(d : K) \ne 0$ and the affine critical orbits $\{f^{\circ m}(a) : p'(a) = 0,\, m \in \mathbb{N}\}$ are pairwise disjoint and injective, the depth-$n$ preimage splitting field satisfies $[E_n : \mathrm{RatFunc}\,K] = [E_1 : \mathrm{RatFunc}\,K]^{\sum_{k < n} d^k}$ for every $n \in \mathbb{N}$ `Polynomial.finrank_adjoin_rootSet_iteratedPreimagePoly_one_right_of_disjoint_affineCritOrbits`.

**Main declarations**

- `RatFunc.finrank_eq_one_of_forall_isUnramified_ne_infty_of_isTame`
- `Polynomial.ramificationIdx_adjoin_rootSet_iteratedPreimagePoly_one_right_infty`
- `Polynomial.finrank_adjoin_rootSet_iteratedPreimagePoly_one_right_of_disjoint_affineCritOrbits`

**Literature-linked results**

- *theorem, close match* — Hurwitz rigidity for finite separable covers of P^1 unramified away from infinity and tamely ramified at infinity, plus Abhyankar's lemma bounding e(Q | P_infty) | d^n. (2 declarations; Stichtenoth 2009)
- *theorem, exact match* — Exact geometric tower degree for tame polynomials (char K does not divide d) whose affine critical orbits are pairwise disjoint and injective. (3 declarations; Juul, Kurlberg, Madhu & Tucker 2016)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; Serre 1968, *Corps locaux*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*


### Projective Critical Points, Characteristic-Free Separability, and Genus-Zero Ramification

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.Ramification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/Ramification.lean) · 31 public theorems · 6 definitions · 979 lines

Flags: 1 formalization caveat

Let $K$ be a field and $(p, q) \in K[X]^2$ a coprime rational map pair of formal degree $d \ge 1$ (`Polynomial.IsRationalMapPair d p q`) with nonvanishing Wronskian $W(p, q) \ne 0$ (equivalently $(p / q)' \ne 0$). This module develops the projective critical locus and function-field ramification infrastructure underlying arboreal Galois wreath product theorems for rational maps:

1. **Projective critical points and canonical `RatFunc` interface**: `Polynomial.criticalPointsP1 d p q L` defines the projective critical locus on $\mathbb{P}^1(L)$ ($W(p, q)(a) = 0$ at finite points $a \in L$ and $W(p, q)_{2d - 2} = 0$ at $\infty$), invariant under nonzero scalar rescaling and base change, nonempty over algebraically closed fields when $d \ge 2$, and always containing $\infty$ for polynomial maps $(p, 1)$ of degree $d \ge 2$. Specializing to reduced numerator and denominator yields `RatFunc.formalDegree`, `RatFunc.evalOnP1`, and `RatFunc.criticalPointsP1`, bridged to `RatFunc.deriv` via `RatFunc.deriv_ne_zero_iff_wronskian_ne_zero`.
2. **Characteristic-free separability of all iterated preimage polynomials**: When $d \ge 1$ and $W(p, q) \ne 0$, iterating the Wronskian composition law proves $W(p_n, q_n) \ne 0$ for every $n \in \mathbb{N}$ (`Polynomial.wronskian_iterate_ne_zero`), yielding separability of `Polynomial.iteratedPreimagePoly d p q n t` and exact $d^n$ preimage cardinality in arbitrary characteristic (`Polynomial.separable_iteratedPreimagePoly_of_wronskian_ne_zero`, `Polynomial.card_rootSet_iteratedPreimagePoly_of_wronskian_ne_zero`).
3. **Genus-zero Hurwitz rigidity and exact branch locus of rational covers**: Over an algebraically closed constant field $K$, `P1.ratFuncPlaceEquivAlgClosed K` identifies $\mathbb{P}^1(K)$ with `TauCeti.Place K (RatFunc K)`, Hurwitz's genus formula rules out nontrivial everywhere-unramified finite separable extensions of `RatFunc K` (`RatFunc.finrank_eq_one_of_forall_isUnramified`), and local valuation-order computation proves that the branch places of a single-step preimage extension $(\mathrm{RatFunc}\,K)(u_1)$ and of its Galois closure over `RatFunc K` lie inside the critical values $\phi(\mathrm{Crit}_{\mathbb{P}^1}(\phi))$ (`Polynomial.branchPlaces_of_adjoin_root_iteratedPreimagePoly_one_subset`, `Polynomial.branchPlaces_adjoin_rootSet_iteratedPreimagePoly_one_subset`).

**Main declarations**

- `Polynomial.criticalPointsP1`, `Polynomial.mem_criticalPointsP1_finite`, `Polynomial.mem_criticalPointsP1_infty`, `Polynomial.criticalPointsP1_C_mul`, `Polynomial.infty_mem_criticalPointsP1_one_right`, `Polynomial.criticalPointsP1_nonempty`
- `RatFunc.formalDegree`, `RatFunc.isRationalMapPair_formalDegree`, `RatFunc.evalOnP1`, `RatFunc.criticalPointsP1`, `RatFunc.deriv_ne_zero_iff_wronskian_ne_zero`, `RatFunc.formalDegree_div_of_isRationalMapPair`, `RatFunc.evalOnP1_div_of_isRationalMapPair`, `RatFunc.criticalPointsP1_div_of_isRationalMapPair`
- `Polynomial.IsRationalMapPair.right_ne_zero_of_pos`, `Polynomial.IsRationalMapPair.transcendental_div`, `Polynomial.wronskian_iterate_ne_zero`, `Polynomial.separable_iteratedPreimagePoly_of_wronskian_ne_zero`, `Polynomial.card_rootSet_iteratedPreimagePoly_of_wronskian_ne_zero`
- `P1.ratFuncPlace`, `P1.ratFuncPlaceEquivAlgClosed`, `RatFunc.finrank_eq_one_of_forall_isUnramified`, `Polynomial.branchPlaces_of_adjoin_root_iteratedPreimagePoly_one_subset`, `Polynomial.branchPlaces_adjoin_rootSet_iteratedPreimagePoly_one_subset`

**Literature-linked results**

- *theorem, close match* — Characteristic-free preservation of nonvanishing Wronskian under iteration, yielding separability and exact d^n preimage count. (3 declarations; Juul 2019)
- *theorem, close match* — Bijection between P^1(K) and places of K(X) over algebraically closed K, unramified rigidity of genus-zero covers, and containment of single-step branch places inside critical values. (5 declarations; Stichtenoth 2009)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*


### Domain-Authentic Positive and Sharpness Witnesses for Disjoint-Orbit Wreath Products

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/Witnesses.lean) · 5 public theorems · 0 definitions · 761 lines

This module provides concrete domain-authentic witnesses complementing `PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.WreathIsomorphism`:

1. **Positive witness (`X^2 + 1` over `ℚ`)**: `Polynomial.exists_X_sq_add_one_rat_wreath` and `Polynomial.exists_iteratedPreimageField_X_sq_add_one_rat_wreath` verify that $X^2 + 1 \in \mathbb{Q}[X]$ has disjoint injective affine critical orbit of $0$, hence satisfies the full tame polynomial wreath isomorphism $\mathrm{Aut}_{F(t)}(E) \simeq W_{\mathcal{Q}}$ over any $L = \mathbb{Q}(t)$ and inside `Polynomial.iteratedPreimageField`.
2. **Wild-characteristic sharpness witness (`X^2 + X + 1` over `𝔽_4`)**: `Polynomial.not_wreath_iso_X_sq_add_X_add_one_gf4` proves that $p(X) = X^2 + X + 1$ over $K = \mathbb{F}_4$ (`GaloisField 2 2`) satisfies $p' = 1 \ne 0$, has empty affine critical locus (hence vacuously disjoint and injective), and has full first-level group $\mathcal{Q} = \mathrm{Sym}(\mathrm{Fin}\,2)$ so $W_{\mathcal{Q}} = \mathrm{Aut}((\mathrm{Fin}\,2)^*)$, yet $(2 : \mathbb{F}_4) = 0$ forces $\mathrm{Aut}_{F(t)}(E)$ to be metabelian while $\mathrm{Aut}((\mathrm{Fin}\,2)^*)$ is non-metabelian, giving `IsEmpty ((E ≃ₐ[Ft] E) ≃* W_Q)`. Thus the tameness condition $(d : K) \ne 0$ in `Polynomial.range_fixingSubgroup_arborealGalHom_one_right_of_disjoint_affineCritOrbits` cannot be dropped.

**Main declarations**

- `Polynomial.exists_X_sq_add_one_charZero_wreath`
- `Polynomial.exists_X_sq_add_one_rat_wreath`
- `Polynomial.exists_iteratedPreimageField_X_sq_add_one_charZero_wreath`
- `Polynomial.exists_iteratedPreimageField_X_sq_add_one_rat_wreath`
- `Polynomial.not_wreath_iso_X_sq_add_X_add_one_gf4`

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Odoni 1985](https://doi.org/10.1112/plms/s3-51.3.385), *The Galois Theory of Iterates and Composites of Polynomials*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*


### Arboreal Galois Wreath Isomorphisms under Disjoint Critical Orbits

`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.WreathIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/DisjointCritWreath/WreathIsomorphism.lean) · 11 public theorems · 0 definitions · 936 lines

Let $K$ be a field and $(p, q) \in K[X]^2$ a coprime rational map pair of formal degree $d \ge 1$ with $W(p, q) \ne 0$. Combining constant-field descent (`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.ConstantDescent`) with coherent preimage-tree labelings (`PaperLib.FieldTheory.GaloisGroups.DisjointCritWreath.CoherentLabeling`) and finite-depth truncation cardinality matching, this module proves the Juul–Tucker iterated wreath product theorem ($\mathrm{Gal}(L_\infty / F(t)) \simeq W_{\mathcal{Q}}$) in full generality:

1. **Projective critical-orbit wreath theorem (arbitrary characteristic)**: For any rational map pair $(p, q)$ of formal degree $d \ge 1$ with $W(p, q) \ne 0$ whose projective critical orbits on $\mathbb{P}^1(\overline{K})$ are pairwise disjoint and injective, along `Polynomial.coherentPreimageTreeLabeling` the image of `Ft.fixingSubgroup` under `Polynomial.arborealGalHom` equals `TreeAut.iteratedWreathSubgroup (Fin d) (preimageFirstLevelGalSubgroup d p q e₁)`, giving $\mathrm{Aut}_{F(t)}(E) \simeq W_{\mathcal{Q}}$ over `RatFunc K`, over `iteratedPreimageField`, and over any purely transcendental extension $L = K(t)$ (`RatFunc` interface included).
2. **Tame affine critical-orbit polynomial wreath theorem**: For a polynomial $p \in K[X]$ of degree $d \ge 2$ with $(d : K) \ne 0$ whose affine critical orbits in $\overline{K}$ are pairwise disjoint and injective, $\mathrm{Aut}_{F(t)}(E) \simeq W_{\mathcal{Q}}$ holds unconditionally.

**Main declarations**

- `Polynomial.range_fixingSubgroup_arborealGalHom_of_disjoint_critOrbits`
- `Polynomial.exists_preimageTreeLabeling_wreath_of_disjoint_critOrbits`
- `Polynomial.exists_iteratedPreimageField_wreath_of_disjoint_critOrbits`
- `Polynomial.exists_wreath_of_adjoin_eq_top_of_disjoint_critOrbits`
- `RatFunc.exists_wreath_of_disjoint_critOrbits`
- `RatFunc.exists_wreath_of_adjoin_eq_top_of_disjoint_critOrbits`
- `RatFunc.exists_iteratedPreimageField_wreath_of_disjoint_critOrbits`
- `Polynomial.wronskian_one_right_ne_zero`
- `Polynomial.range_fixingSubgroup_arborealGalHom_one_right_of_disjoint_affineCritOrbits`
- `Polynomial.exists_wreath_of_adjoin_eq_top_one_right_of_disjoint_affineCritOrbits`
- `Polynomial.exists_iteratedPreimageField_one_right_wreath_of_disjoint_affineCritOrbits`

**Literature-linked results**

- *theorem, exact match* — Juul--Kurlberg--Madhu--Tucker iterated wreath product isomorphism Aut_{F(t)}(E) =~ W_Q for rational functions with pairwise disjoint injective projective critical orbits, and its tame polynomial specialization. (10 declarations; Juul, Kurlberg, Madhu & Tucker 2016)
- *theorem, close match* — Characteristic-free iterated wreath product realizations for iterated rational functions and tame polynomials. (3 declarations; Juul 2019)
- *theorem, broader than source* — Foundational iterated wreath product Galois theorem for polynomials over function fields. (2 declarations; Odoni 1985)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Juul, Kurlberg, Madhu & Tucker 2016](https://doi.org/10.1093/imrn/rnv273), *Wreath Products and Proportions of Periodic Points*; [Juul 2019](https://doi.org/10.1090/tran/7229), *Iterates of generic polynomials and generic rational functions*; [Odoni 1985](https://doi.org/10.1112/plms/s3-51.3.385), *The Galois Theory of Iterates and Composites of Polynomials*


### Iterated Galois Groups and Arboreal Representations of Rational Maps

`PaperLib.FieldTheory.GaloisGroups.IteratedGalois` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/IteratedGalois.lean) · 66 public theorems · 15 definitions · 1,457 lines

Let $K$ be a field, let $(p, q) \in K[X]^2$ be a coprime rational map pair of formal degree $d$ (`Polynomial.IsRationalMapPair d p q`), and let $t$ be transcendental over $K$ in an extension $L / K$. Writing $(p_n, q_n)$ for the $n$-th dehomogenized iterate pair (`Polynomial.iterateP`, `Polynomial.iterateQ`), the $n$-th iterated preimage polynomial $F_n(X) := p_n(X) - t\,q_n(X)$ (`Polynomial.iteratedPreimagePoly`) governs the $n$-th preimage fiber of $t$ under $\phi = p/q$:

1. **Iterated preimage polynomials, degree $d^n$, and affine fibers**: nonvanishing, degree $d^n$, identification of `rootSet` with `Polynomial.iteratedPreimage`, finiteness of projective preimages of $t$, and transcendence over $K$ of every iterated preimage.
2. **Irreducibility, separability, and exact $d^n$ preimage count**: irreducibility over `RatFunc K` and $K(t)$ for $1 \le d^n$ via Gauss's lemma and bivariate swap; characteristic-free separability criterion `F_n.Separable ↔ p_n' ≠ 0 ∨ q_n' ≠ 0`; unconditional separability and `# f^{-n}(t) = d^n` in characteristic zero, for $p' \neq 0$, and for $X^d + c$ when $\mathrm{char}(K) \nmid d$.
3. **Preimage-tree parent map and regular $d$-ary branching**: Galois-equivariant parent map $z \mapsto p(z)/q(z)$, fiber divisibility $(p - w q) \mid F_{n+1}$, downward inheritance of splitting and separability, and exact $d$-element child fibers.
4. **Preimage-tree labelings, infinite preimage field, and arboreal Galois homomorphisms**: `Polynomial.PreimageTreeLabeling`, `Polynomial.TruncatedPreimageTreeLabeling`, the normal infinite preimage field `Polynomial.iteratedPreimageField`, and the arboreal representations `Polynomial.arborealGalHom : (E ≃ₐ[L] E) →* TreeAut (Fin d)` and `Polynomial.truncatedArborealGalHom : (E ≃ₐ[L] E) →* TruncatedTreeAut (Fin d) n`, with faithfulness, level-transitivity from irreducibility, and `TreeAut.truncHom` compatibility.
5. **Positive and sharpness witnesses**: $X^2 + 1$ over $\mathbb{Q}(t)$ and $\mathbb{F}_3(t)$, plus degree-$0$, non-coprime, and characteristic-$2$ sharpness counterexamples.

**Main declarations**

- `Polynomial.iteratedPreimagePoly`, `Polynomial.iteratedPreimagePoly_ne_zero`, `Polynomial.natDegree_iteratedPreimagePoly`, `Polynomial.rootSet_iteratedPreimagePoly_eq_iteratedPreimage`, `Polynomial.transcendental_of_mem_rootSet_iteratedPreimagePoly`
- `Polynomial.irreducible_iteratedPreimagePoly_ratFunc`, `Polynomial.irreducible_iteratedPreimagePoly_adjoin`, `Polynomial.separable_iteratedPreimagePoly_iff`, `Polynomial.separable_iteratedPreimagePoly_of_charZero`, `Polynomial.separable_iteratedPreimagePoly_one_right_of_derivative_ne_zero`, `Polynomial.separable_iteratedPreimagePoly_X_pow_add_C`, `Polynomial.card_rootSet_iteratedPreimagePoly`, `Polynomial.card_iteratedPreimage_eq_pow`, `Polynomial.card_rootSet_iteratedPreimagePoly_of_charZero`, `Polynomial.card_rootSet_iteratedPreimagePoly_X_pow_add_C`
- `Polynomial.iteratedPreimageParent`, `Polynomial.iteratedPreimageParent_algEquiv`, `Polynomial.iteratedPreimageParent_eq_iff`, `Polynomial.iteratedPreimagePoly_one_dvd_map_succ`, `Polynomial.splits_iteratedPreimagePoly_of_succ`, `Polynomial.separable_iteratedPreimagePoly_of_succ`, `Polynomial.card_fiber_iteratedPreimageParent`
- `Polynomial.PreimageTreeLabeling`, `Polynomial.TruncatedPreimageTreeLabeling`, `Polynomial.nonempty_preimageTreeLabeling`, `Polynomial.nonempty_truncatedPreimageTreeLabeling`, `Polynomial.iteratedPreimageField`, `Polynomial.normal_iteratedPreimageField`, `Polynomial.arborealGalHom`, `Polynomial.truncatedArborealGalHom`, `Polynomial.truncHom_arborealGalHom`, `Polynomial.arborealGalHom_injective`, `Polynomial.truncatedArborealGalHom_injective`, `Polynomial.Gal.truncatedArborealHom`, `Polynomial.Gal.truncatedArborealHom_injective`, `Polynomial.isPretransitive_level_arborealGalHom_range`, `Polynomial.isPretransitive_bottom_truncatedArborealGalHom_range`, `Polynomial.Gal.truncHom_arborealGalHom_eq_restrict`

**Literature-linked results**

- *theorem, close match* — Iterated preimage towers for unicritical polynomials X^d + c and X^2 + 1. (3 declarations; Stoll 1992)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Odoni 1985](https://doi.org/10.1112/plms/s3-51.3.385), *The Galois Theory of Iterates and Composites of Polynomials*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*; [Stoll 1992](https://doi.org/10.1007/bf01197321), *Galois groups over Q of some iterated polynomials*


### Jordan's Prime-Cycle Criterion and the Newton Index

`PaperLib.FieldTheory.GaloisGroups.JordanCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/JordanCriterion.lean) · 22 public theorems · 4 definitions · 734 lines

Flags: 1 formalization caveat

This module establishes Jordan's prime-cycle criterion for permutation groups without explicit primitivity assumptions and proves Jordan's `p`-adic Newton polygon criterion over `ℚ` via the Newton index.

**Main declarations**

- `MulAction.isPreprimitive_of_isCycle_mem_of_card_lt`: a transitive finite permutation group containing a cycle of prime length `p` with `Nat.card α < 2 * p` acts primitively.
- `Equiv.Perm.exists_isCycle_pow_of_prime_dvd_orderOf_of_card_lt`: any permutation `σ` on fewer than `2 * p` points whose order is divisible by a prime `p` has a power `σ ^ (orderOf σ / p)` that is a `p`-cycle.
- `Equiv.Perm.alternatingGroup_le_of_isPretransitive_of_isCycle_mem`, `Equiv.Perm.alternatingGroup_le_of_isPretransitive_of_prime_dvd_orderOf`, `Equiv.Perm.eq_top_of_alternatingGroup_le_of_not_le`: Jordan's prime-cycle criterion for transitive subgroups containing a prime cycle (or an element of order divisible by `p`) with `p + 3 ≤ Nat.card α < 2 * p`, promotion to the full symmetric group, and sharpness at `Nat.card α = 2 * p` in `Equiv.Perm.not_forall_alternatingGroup_le_of_isPretransitive_of_isCycle_mem_of_card_eq_two_mul`.
- `Polynomial.padicRatValuation`, `Polynomial.exists_int_padicRatValuation`: real-valued `p`-adic additive valuation on `ℚ`.
- `Polynomial.coeffSupportBound`, `Polynomial.newtonIndex`, `Polynomial.newtonIndex_pos`, `Polynomial.prime_dvd_newtonIndex_iff`: the Newton index of a rational polynomial and its prime divisors.
- `Polynomial.Gal.alternatingGroup_le_range_galActionHom_of_prime_dvd_newtonIndex`, `Polynomial.Gal.surjective_galActionHom_of_prime_dvd_newtonIndex_of_not_isSquare_discr`: Jordan's `p`-adic Newton polygon criterion for `Aₙ ≤ Gal(f/ℚ)` and `Gal(f/ℚ) ≅ Sₙ`, together with the degree-8 realization `Polynomial.Gal.surjective_galActionHom_X_pow_eight_add_six_mul_X_pow_three_add_twelve`.

**Literature-linked results**

- *theorem, exact match* — Jordan's prime-cycle criterion: a primitive (hence any transitive with n &lt; 2p) subgroup of S_n containing a p-cycle with p &lt;= n - 3 contains A_n; sharpness at n = 2p. (6 declarations; Wielandt 1964)
- *theorem, exact match* — Jordan's theorem on finite primitive permutation groups containing a cycle of prime length p &lt;= n - 3. (2 declarations; Dixon & Mortimer 1996)
- *theorem, close match* — Original theorem of Camille Jordan on primitive permutation groups containing a prime-length cycle. (1 declaration; Jordan 1871)
- *theorem, close match* — Camille Jordan's prime-cycle bound on non-alternating primitive permutation groups. (1 declaration; Jordan 1873)
- *theorem, exact match* — Hajir's Newton index N_f (lcm of all p-adic Newton polygon slope denominators) and Jordan--Newton polygon criterion for A_n and S_n Galois groups over Q. (6 declarations; Hajir 2009)
- *theorem, close match* — Coleman's p-adic Newton polygon method for deducing large prime-cycle Galois actions over Q. (2 declarations; Coleman 1987)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Jordan 1871](https://openalex.org/W2602100462), *Théorèmes sur les groupes primitifs*; [Jordan 1873](https://doi.org/10.24033/bsmf.7), *Sur la limite de transitivité des groupes non alternés*; [Hajir 2009](https://doi.org/10.4153/cjm-2009-031-6), *Algebraic Properties of a Family of Generalized Laguerre Polynomials*; [Coleman 1987](https://doi.org/10.5169/seals-87891), *On the Galois groups of the exponential Taylor polynomials*


### Non-Monic Dedekind Reduction via Monicization

`PaperLib.FieldTheory.GaloisGroups.NonMonicReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/NonMonicReduction.lean) · 27 public theorems · 4 definitions · 771 lines

Flags: 1 formalization caveat

This module defines polynomial monicization `f.monicize = X^n + ∑ i < n, aᵢ aₙ^{n-1-i} X^i` and extends Dedekind's modular reduction criterion to non-monic integral polynomials over `ℚ`.

**Main declarations**

- `Polynomial.monicize`, `Polynomial.monicize_comp_C_mul_X`, `Polynomial.map_monicize`, `Polynomial.irreducible_monicize_iff`, `Polynomial.factorDegrees_monicize_eq`, `Polynomial.not_dvd_discr_monicize`, `Polynomial.irreducible_map_rat_of_irreducible_map_zmod`: monicization `aₙ^{n - 1} f(X / aₙ)` and preservation of irreducibility, good primes, and modular factor degrees.
- `Polynomial.Gal.rootSetMonicizeEquiv`, `Polynomial.Gal.galMonicizeMulEquiv`, `Polynomial.Gal.natCard_gal_monicize`, `Polynomial.Gal.cycleTypes_monicize`, `Polynomial.Gal.alternatingGroup_le_range_galActionHom_monicize_iff`, `Polynomial.Gal.surjective_galActionHom_monicize_iff`: root bijection `r ↦ aₙ r`, Galois group isomorphism, and invariance of alternating/symmetric Galois images.
- `Polynomial.Gal.alternatingGroup_le_range_galActionHom_of_not_dvd_discr_of_prime_dvd_lcm`, `Polynomial.Gal.alternatingGroup_le_range_galActionHom_of_monic_of_prime_dvd_lcm`, `Polynomial.Gal.surjective_galActionHom_of_not_dvd_discr_of_prime_dvd_lcm_of_irreducible_map`: non-monic and monic Dedekind-Jordan criteria over `ℚ`, with non-monic quintic witnesses.

**Literature-linked results**

- *theorem, close match* — Dedekind's modular reduction theorem combined with Jordan's prime-cycle criterion extended to non-monic integral polynomials via monicization. (5 declarations; Serre 2008)
- *theorem, close match* — Jordan's prime-cycle criterion invoked on the Frobenius cycle extracted by Dedekind reduction. (2 declarations; Dixon & Mortimer 1996)
- *theorem, broader than source* — Interaction of Frobenius cycle types modulo good primes with permutation group criteria. (1 declaration; Serre 2003)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; Serre 2008, *Topics in Galois Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Serre 2003](https://doi.org/10.1090/s0273-0979-03-00992-3), *On a theorem of Jordan*


### One-Dimensional Affine Galois Representations of Radical Polynomials

`PaperLib.FieldTheory.GaloisGroups.RadicalAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/RadicalAffine.lean) · 46 public theorems · 8 definitions · 904 lines

Let `F` be a field, `n : ℕ` (`[NeZero n]`), and `a ∈ F` (`a ≠ 0`). When `(n : F) ≠ 0`, adjoining all roots of the radical binomial `X ^ n - C a` in any splitting extension `E / F` automatically adjoins a primitive `n`-th root of unity `ζ ∈ E`. Choosing a root `α` of `X ^ n - C a` and a primitive `n`-th root of unity `ζ` in `(X ^ n - C a).SplittingField` parameterizes the root set bijectively over `ZMod n` via `k ↦ ζ ^ k.val * α` and embeds the polynomial Galois group `(X ^ n - C a).Gal` faithfully and equivariantly into the one-dimensional affine general linear group `TauCeti.AffineGroup (ZMod n) = Multiplicative (ZMod n) ⋊ (ZMod n)ˣ` of order `n * φ(n)`.

**Main declarations**

- `Polynomial.exists_root_and_isPrimitiveRoot_of_splits_X_pow_sub_C`, `Polynomial.exists_root_X_pow_sub_C_of_splits`, `Polynomial.exists_isPrimitiveRoot_of_splits_X_pow_sub_C`, `Polynomial.exists_root_X_pow_sub_C_splittingField`, `Polynomial.exists_isPrimitiveRoot_splittingField_X_pow_sub_C`: nonzero roots and primitive `n`-th roots of unity in radical splitting extensions.
- `Polynomial.radicalRootEquiv`, `Polynomial.radicalRootEquiv_bijective`: parameterized bijection `ZMod n ≃ (X ^ n - C a).rootSet E` sending `k` to `ζ ^ k.val * α`.
- `Polynomial.Gal.radicalAffineHom`, `Polynomial.Gal.radicalRootEquiv_radicalAffineHom_smul`, `Polynomial.Gal.radicalAffineHom_injective`: the faithful equivariant homomorphism `(X ^ n - C a).Gal →* TauCeti.AffineGroup (ZMod n)`.
- `Polynomial.Gal.radicalAffineHom_mem_affineTranslationSubgroup_iff`, `Polynomial.Gal.comap_affineTranslationSubgroup_radicalAffineHom`, `Polynomial.Gal.normal_fixingSubgroup_adjoin_isPrimitiveRoot`, `Polynomial.Gal.isCyclic_fixingSubgroup_adjoin_isPrimitiveRoot`, `Polynomial.Gal.card_fixingSubgroup_adjoin_isPrimitiveRoot_dvd`, `Polynomial.Gal.radicalAffineHom_mem_affineLinearSubgroup_iff`, `Polynomial.Gal.comap_affineLinearSubgroup_radicalAffineHom`: the translation and linear subgroup dictionary.
- `TauCeti.isSolvable_affineGroup`, `TauCeti.card_affineGroup_zmod`, `Polynomial.Gal.isSolvable_X_pow_sub_C`, `Polynomial.Gal.card_X_pow_sub_C_dvd_mul_totient`, `Polynomial.Gal.surjective_radicalAffineHom_iff_card_eq`, `Polynomial.Gal.radicalAffineMulEquiv`, `Polynomial.Gal.card_X_pow_sub_C_eq_mul_totient_of_coprime`, `Polynomial.Gal.bijective_radicalAffineHom_of_coprime`, `Polynomial.Gal.radicalAffineMulEquivOfCoprime`: solvability, order divisibility, and full affine isomorphism criteria.
- `Nat.Prime.coprime_totient`, `Polynomial.Gal.radicalAffineMulEquivRatPrime`, `Polynomial.Gal.nonempty_mulEquiv_affineGroup_rat_of_prime`, `Polynomial.Gal.card_X_pow_sub_C_rat_of_prime`, `Polynomial.irreducible_X_pow_prime_sub_C_prime_rat`, `Polynomial.Gal.radicalAffineMulEquivRatPrimeNatCast`, `Polynomial.Gal.nonempty_mulEquiv_affineGroup_rat_prime_natCast`, `Polynomial.Gal.card_X_pow_prime_sub_C_prime_rat`, `Polynomial.Gal.card_X_pow_three_sub_C_one_rat`, `Polynomial.Gal.not_surjective_radicalAffineHom_X_pow_three_sub_C_one_rat`: rational prime-degree realizations, Eisenstein primes, and the reducible cubic contrast witness.

**Literature-linked results**

- *theorem, close match* — Faithful embedding of Gal_F(X^n - a) into the one-dimensional affine group AGL_1(Z/nZ) = (Z/nZ) rtimes (Z/nZ)^x combining the Kummer cocycle and cyclotomic character, yielding solvability and order divisibility. (9 declarations; Lang 2002)
- *theorem, close match* — Exact isomorphism Gal_F(X^n - a) =~ AGL_1(Z/nZ) under coprime degree criteria and prime-degree realizations over Q. (7 declarations; Morandi 1996)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Morandi 1996](https://doi.org/10.1007/978-1-4612-4040-2), *Field and Galois Theory*; [Völklein 1996](https://doi.org/10.1017/cbo9780511471117), *Groups as Galois Groups*


### Pair-Sum and Pair-Product Resolvents, Resultant Identities, and Quartic Sharpness

`PaperLib.FieldTheory.GaloisGroups.SimpleResolvent.PairResultants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/SimpleResolvent/PairResultants.lean) · 14 public theorems · 5 definitions · 1,082 lines

We define the pair-sum (`X 0 + X 1`) and pair-product (`X 0 * X 1`) multivariable invariants in `MvPolynomial (Fin n) K` (`2 ≤ n`), compute their exact `2`-set stabilizers and `S_n`-equivariant coset bijections to `{S : Finset (Fin n) // S.card = 2}`, prove the bivariate resultant square identities for `f.galoisResolvent (pairSumInv K n hn)` (when `ringChar K ≠ 2`) and `f.galoisResolvent (pairProdInv K n hn)` (over any field `K`), and establish the sharpness witness `X ^ 4 + 1` over `ℚ`:

- `(X ^ 4 + 1).galoisResolvent (pairSumInv ℚ 4 _) = X ^ 2 * (X ^ 2 - 2) * (X ^ 2 + 2)` (not separable),
- it has `2` multiplicity-one monic separable irreducible factors (`X ^ 2 - 2` and `X ^ 2 + 2`),
- whereas the Galois group (`4T2 ≃ V₄`) has `3` orbits on the `6` cosets of the pair-sum stabilizer (showing that the orbit-to-factor bijection in Soicher's theorem fails when the resolvent has repeated roots).

**Main declarations**

- `Polynomial.pairSumInv`, `Polynomial.pairSumInv_def`, `Polynomial.pairProdInv`, `Polynomial.pairProdInv_def`, `Polynomial.mem_renameStabilizer_pairSumInv_iff`, `Polynomial.mem_renameStabilizer_pairProdInv_iff`.
- `Polynomial.pairSumCosetEquiv`, `Polynomial.pairSumCosetEquiv_mk`, `Polynomial.pairSumCosetEquiv_smul`, `Polynomial.pairProdCosetEquiv`, `Polynomial.pairProdCosetEquiv_mk`, `Polynomial.pairProdCosetEquiv_smul`.
- `Polynomial.pairSum_galoisResolvent_sq_resultant`, `Polynomial.pairProd_galoisResolvent_sq_resultant`.
- `Polynomial.galoisResolvent_pairSumInv_X_pow_four_add_one`, `Polynomial.not_separable_galoisResolvent_pairSumInv_X_pow_four_add_one`, `Polynomial.natCard_galoisResolventSimpleFactor_pairSumInv_X_pow_four_add_one`, `Polynomial.natCard_orbitQuotient_pairSumInv_X_pow_four_add_one`.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Soicher & McKay 1985](https://doi.org/10.1016/0022-314x(85)90022-8), *Computing Galois groups over the rationals*


### Degree-`n` Permutation Galois Group Realization

`PaperLib.FieldTheory.GaloisGroups.SimpleResolvent.PermGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/SimpleResolvent/PermGroup.lean) · 18 public theorems · 1 definitions · 272 lines

For a separable polynomial `f` of degree `n` over a field `K` and a subgroup `H ≤ Equiv.Perm (Fin n)`, `Polynomial.HasPermGaloisGroup f H` asserts that some root numbering `e : f.rootSet f.SplittingField ≃ Fin n` identifies the image of `Gal.galActionHom f f.SplittingField` with `H`.

**Main declarations**

- `Polynomial.HasPermGaloisGroup`, `Polynomial.hasPermGaloisGroup_def`, `Polynomial.HasPermGaloisGroup.mk`, `Polynomial.HasPermGaloisGroup.separable`, `Polynomial.HasPermGaloisGroup.natDegree_eq`.
- `Polynomial.HasPermGaloisGroup.exists_map_conj_eq_of_equiv`, `Polynomial.hasPermGaloisGroup_iff_forall`, `Polynomial.hasPermGaloisGroup_map_conj_iff`, `Polynomial.HasPermGaloisGroup.exists_map_conj_eq`.
- `Polynomial.HasPermGaloisGroup.natCard_gal`, `Polynomial.HasPermGaloisGroup.range_le_alternatingGroup_iff`, `Polynomial.HasPermGaloisGroup.isSquare_discr_iff`, `Polynomial.HasPermGaloisGroup.irreducible_iff`, `Polynomial.HasPermGaloisGroup.irreducible`, `Polynomial.HasPermGaloisGroup.isSolvable_iff`, `Polynomial.HasPermGaloisGroup.isPreprimitive_iff`, `Polynomial.HasPermGaloisGroup.cycleTypes_eq`.
- `Polynomial.hasPermGaloisGroup_iff_splittingExtension`, `Polynomial.hasPermGaloisGroup_referenceSubgroup_iff`.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Stauduhar 1973](https://doi.org/10.1090/s0025-5718-1973-0327712-4), *The Determination of Galois Groups*


### Field-Coefficient Multivariable Resolvent Polynomial and Soicher's Orbit Theorem

`PaperLib.FieldTheory.GaloisGroups.SimpleResolvent.SoicherTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/SimpleResolvent/SoicherTheorem.lean) · 32 public theorems · 6 definitions · 860 lines

Flags: 1 formalization caveat

For a separable polynomial `f : K[X]` of degree `n` over a field `K` and a multivariable invariant `Φ : MvPolynomial (Fin n) K` with permutation stabilizer `H := MvPolynomial.renameStabilizer Φ`, `Polynomial.galoisResolvent f Φ` is the monic polynomial of degree `[S_n : H]` over `K` constructed by Galois descent, whose roots in any splitting extension `E` of `f` are the coset evaluations `Polynomial.galoisResolventCosetVal e Φ c`.

**Main declarations**

- `Polynomial.galoisResolventCosetVal`, `Polynomial.galoisResolventCosetVal_def`, `Polynomial.galoisResolventCosetVal_mk`, `Polynomial.galoisResolvent`, `Polynomial.galoisResolvent_of_not`, `Polynomial.map_galoisResolvent_eq_prod`, `Polynomial.galoisResolvent_def`, `Polynomial.monic_galoisResolvent`, `Polynomial.natDegree_galoisResolvent`, `Polynomial.galoisResolvent_ne_zero`, `Polynomial.splits_galoisResolvent`, `Polynomial.galoisResolvent_rename`, `Polynomial.galoisResolvent_map_spec_of_renameStabilizer_eq`, `Polynomial.renameStabilizer_map_intCastRingHom`, `Polynomial.galoisResolvent_map_spec`.
- `Polynomial.GaloisResolventSimpleFactor`, `Polynomial.mem_galoisResolventSimpleFactor_iff`, `Polynomial.GaloisResolventSimpleFactor.ofCharZero`, `Polynomial.galoisResolventSimpleFactorOrbit`, `Polynomial.orbit_galoisResolventSimpleFactorOrbit_eq`, `Polynomial.mem_orbit_galoisResolventSimpleFactorOrbit_iff`, `Polynomial.eq_galoisResolventSimpleFactorOrbit_iff`, `Polynomial.galoisResolventSimpleFactorOrbit_injective`, `Polynomial.galoisResolventSimpleFactorOrbit_bijective_of_separable`, `Polynomial.galoisResolventSimpleOrbitEquiv`, `Polynomial.coe_galoisResolventSimpleOrbitEquiv_apply`, `Polynomial.natCard_orbit_galoisResolventSimpleFactor`, `Polynomial.range_galActionHom_galoisResolventSimpleFactor`, `Polynomial.hasPermGaloisGroup_galoisResolventSimpleFactor`, `Polynomial.splits_galoisResolventSimpleFactor`.

**Literature-linked results**

- *theorem, exact match* — Soicher's multiplicity-one resolvent theorem: every multiplicity-one separable irreducible factor q of R_{f, Phi} isolates a unique G-orbit of size deg(q) on S_n / H and realizes the induced permutation image of G without requiring global squarefreeness of R_{f, Phi}. (9 declarations; Soicher & McKay 1985)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Stauduhar 1973](https://doi.org/10.1090/s0025-5718-1973-0327712-4), *The Determination of Galois Groups*; [Soicher & McKay 1985](https://doi.org/10.1016/0022-314x(85)90022-8), *Computing Galois groups over the rationals*


### Coset-Coupled Wreath Subgroups, Radical-Coherent Labelings, and Closedness

`PaperLib.FieldTheory.GaloisGroups.UnicriticalWreath.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/UnicriticalWreath/Basic.lean) · 38 public theorems · 13 definitions · 865 lines

Let $K$ be a field, $d \ge 1$, and $c \in K$, and consider the unicritical polynomial $f(X) = X^d + c \in K[X]$. This module develops the foundational tree-automorphism and radical-coherence infrastructure for the arboreal Galois theory of $f$:

1. **Coset-coupled iterated wreath subgroups $G_Q^P$ (`TreeAut.cosetWreathSubgroup`)**: For subgroups $Q, P \le \mathrm{Sym}(X)$ with $Q$ normalized by $P$, $G_Q^P = \{g \in W_P \mid \forall v \in X^*,\, \sigma_g^{-1} \sigma_{g|_v} \in Q\}$ is a closed, self-similar subgroup of `TreeAut X` whose depth-$n$ truncation ($n \ge 1$) has exact cardinality $[P : Q] \cdot |Q|^{\sum_{k=0}^{n-1} |X|^k}$.
2. **Affine permutation subgroups on `Fin d` (`TreeAut.unicriticalWreathSubgroup`)**: Transporting `TauCeti.AffineGroup (ZMod d)` along `zmodEquivFin d : ZMod d ≃ Fin d` defines `TreeAut.translationPermSubgroup d`, `TreeAut.affinePermSubgroup d I`, and the closed, self-similar unicritical affine wreath subgroup `TreeAut.unicriticalWreathSubgroup d I` with depth-$n$ cardinality $|I| \cdot d^{\sum_{k=0}^{n-1} d^k}$.
3. **Closedness of arboreal Galois images (`Polynomial.isClosed_range_arborealGalHom`)**: For any rational map pair of degree $d > 0$, if $E / L$ is generated by $\bigcup_{n \ge 0} f^{-n}(t)$, then `(arborealGalHom T).range` is closed in `TreeAut (Fin d)`.
4. **Radical-coherent preimage-tree labelings (`Polynomial.IsRadicalCoherent`)**: Existence of radical-coherent labelings adapted to a primitive $d$-th root of unity $\xi \in E$, exact affine vertex-permutation formula `restrict_firstLevelPerm_arborealGalHom_of_isRadicalCoherent`, containment in `TreeAut.unicriticalWreathSubgroup d (cyclotomicGalImage L hξ)`, and characterization of the preimage of `TreeAut.iteratedWreathSubgroup (Fin d) (translationPermSubgroup d)` as `L⟮ξ⟯.fixingSubgroup`.

**Main declarations**

- `TreeAut.cosetWreathSubgroup`, `TreeAut.isClosed_cosetWreathSubgroup`, `TreeAut.isSelfSimilar_cosetWreathSubgroup`, `TreeAut.constAction`, `TreeAut.card_map_truncHom_cosetWreathSubgroup`
- `TreeAut.zmodEquivFin`, `TreeAut.affinePermHom`, `TreeAut.translationPermSubgroup`, `TreeAut.affinePermSubgroup`, `TreeAut.unicriticalWreathSubgroup`, `TreeAut.isClosed_unicriticalWreathSubgroup`, `TreeAut.isSelfSimilar_unicriticalWreathSubgroup`, `TreeAut.card_map_truncHom_unicriticalWreathSubgroup`
- `Polynomial.isClosed_range_arborealGalHom`
- `Polynomial.IsRadicalCoherent`, `Polynomial.exists_isRadicalCoherent_preimageTreeLabeling`, `Polynomial.restrict_firstLevelPerm_arborealGalHom_of_isRadicalCoherent`, `Polynomial.cyclotomicGalImage`, `Polynomial.arborealGalHom_mem_unicriticalWreathSubgroup`, `Polynomial.arborealGalHom_mem_iteratedWreathSubgroup_translation_iff`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Hamblen, Jones & Madhu 2015](https://doi.org/10.1093/imrn/rnt349), *The Density of Primes in Orbits of z^d + c*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*


### Arboreal Galois Wreath Isomorphisms for Unicritical Polynomials

`PaperLib.FieldTheory.GaloisGroups.UnicriticalWreath.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/UnicriticalWreath/Isomorphism.lean) · 13 public theorems · 4 definitions · 1,118 lines

Building on `PaperLib.FieldTheory.GaloisGroups.UnicriticalWreath.Kummer` and `PaperLib.FieldTheory.KummerExtension.Correspondence`, this module completes the arboreal Galois classification for unicritical polynomials $f(X) = X^d + c \in K[X]$ with $(d : K) \ne 0$ and wandering critical point $0$:

1. **Kummer step and exact level degree formulas**: Combining `Polynomial.unicritical_kummer_independence` with `TauCeti.finrank_kummerField` yields the step degree $[E_{n+1} : E_n] = d^{d^n}$ over $E_n = (\mathrm{RatFunc}\,K)(\xi)(f^{-n}(t))$ (`Polynomial.finrank_adjoin_iteratedPreimage_step`), the cyclotomic tower degree $[E_n : (\mathrm{RatFunc}\,K)(\xi)] = d^{\sum_{k=0}^{n-1} d^k}$ (`Polynomial.finrank_adjoin_iteratedPreimage_over_cyclotomic`), and for $n \ge 1$ the full level-$n$ degree $[(\mathrm{RatFunc}\,K)(f^{-n}(t)) : \mathrm{RatFunc}\,K] = |I_K(\xi)| \cdot d^{\sum_{k=0}^{n-1} d^k}$ (`Polynomial.finrank_adjoin_iteratedPreimage_ratFunc`).
2. **Exact arboreal Galois isomorphisms onto $G_Q^{P_I}$ and $W_Q$**: Comparing finite-depth truncations of the closed subgroups `(arborealGalHom T).range` and `TreeAut.unicriticalWreathSubgroup d (cyclotomicGalImage K hξ)` proves `Polynomial.range_arborealGalHom_unicritical_ratFunc` and yields the group isomorphisms `Polynomial.unicriticalArborealMulEquiv` onto $G_Q^{P_I}$ and `Polynomial.unicriticalArborealFixingMulEquiv` onto $W_Q$, together with their specializations to `Polynomial.iteratedPreimageField` and their transport to any purely transcendental extension $L = K(t)$ (`Polynomial.unicriticalArborealMulEquivOfAdjoinEqTop`, `Polynomial.unicriticalArborealFixingMulEquivOfAdjoinEqTop`).
3. **Positive and sharpness witnesses**: Wandering realization for $X^d + 1$ over $\mathbb{Q}$ ($d \ge 1$) and sharpness counterexamples showing that dropping the wandering hypothesis at $c = 0$ breaks Kummer independence for $X^2$ over $\mathbb{F}_5$.

**Main declarations**

- `Polynomial.adjoin_iteratedPreimage_le_succ`
- `Polynomial.finrank_adjoin_iteratedPreimage_step`
- `Polynomial.finrank_adjoin_iteratedPreimage_over_cyclotomic`
- `Polynomial.finrank_adjoin_iteratedPreimage_ratFunc`
- `Polynomial.range_arborealGalHom_unicritical_ratFunc`
- `Polynomial.unicriticalArborealMulEquiv`
- `Polynomial.map_fixingSubgroup_arborealGalHom_unicritical_ratFunc`
- `Polynomial.unicriticalArborealFixingMulEquiv`
- `Polynomial.exists_unicriticalArborealMulEquiv_iteratedPreimageField`
- `Polynomial.range_arborealGalHom_unicritical_of_adjoin_eq_top`
- `Polynomial.unicriticalArborealMulEquivOfAdjoinEqTop`
- `Polynomial.unicriticalArborealFixingMulEquivOfAdjoinEqTop`
- `Polynomial.injective_iterate_X_pow_add_one_zero_rat`
- `Polynomial.not_injective_iterate_X_pow_zero`
- `Polynomial.not_unicritical_kummer_independence_X_sq_zmod5`

**Literature-linked results**

- *theorem, close match* — Exact Kummer tower degrees and arboreal Galois wreath isomorphisms onto G_Q^{P_I} and W_Q for unicritical polynomials X^d + c with (d : K) != 0 and wandering critical point 0. (9 declarations; Hamblen, Jones & Madhu 2015)
- *theorem, close match* — Arboreal Galois group theorems for iterated unicritical polynomials X^d + c with wandering critical orbit. (3 declarations; Bridy, Doyle, Ghioca et al. 2020)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Hamblen, Jones & Madhu 2015](https://doi.org/10.1093/imrn/rnt349), *The Density of Primes in Orbits of z^d + c*; [Bridy, Doyle, Ghioca et al. 2020](https://doi.org/10.1090/tran/8242), *Finite index theorems for iterated Galois groups of unicritical polynomials*; [Bush, Hindes & Looper 2017](https://doi.org/10.4064/aa8599-8-2017), *Galois groups of iterates of some unicritical polynomials*


### Cyclotomic Invariance and $s$-Adic Kummer Independence for Unicritical Polynomials

`PaperLib.FieldTheory.GaloisGroups.UnicriticalWreath.Kummer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisGroups/UnicriticalWreath/Kummer.lean) · 4 public theorems · 0 definitions · 950 lines

Let $K$ be a field, $d \ge 1$ with $(d : K) \ne 0$, and $c \in K$, and consider the unicritical polynomial $f(X) = X^d + c \in K[X]$ over $\mathrm{RatFunc}\,K$. This module establishes the cyclotomic and $s$-adic Kummer independence pillars:

1. **Cyclotomic Galois invariance and irreducibility over $(\mathrm{RatFunc}\,K)(\xi)$**: `Polynomial.cyclotomicGalImage_ratFunc_eq` shows that adjoining a primitive $d$-th root of unity $\xi$ to `RatFunc K` produces the same cyclotomic Galois image in $(\mathbb{Z}/d\mathbb{Z})^\times$ as adjoining $\xi$ to $K$, `Polynomial.finrank_adjoin_isPrimitiveRoot_eq_card_cyclotomicGalImage` computes $[L(\xi) : L] = |I_L(\xi)|$, and `Polynomial.irreducible_iteratedPreimagePoly_over_adjoin_isPrimitiveRoot` proves that $f^{[n]}(X) - t$ remains irreducible over $(\mathrm{RatFunc}\,K)(\xi)$.
2. **$s$-adic Hensel lifting and Kummer independence (`Polynomial.unicritical_kummer_independence`)**: Assuming $0$ is wandering under $x \mapsto x^d + c$, $f^{[n]}(X) - f^{[n+1]}(0)$ is separable with simple root $c$ over $\overline{K}$. Lifting its $d^n$ roots via Hensel's lemma to `PowerSeries (AlgebraicClosure K)` and embedding into `LaurentSeries (AlgebraicClosure K)` via $t \mapsto f^{[n+1]}(0) + s$ produces a valuation sending exactly one factor $w - c$ to $\exp(-1)$ and all others to $1$, forcing $d \mid e(w)$ whenever $\prod_{w \in f^{-n}(t)} (w - c)^{e(w)} \in E_n^{\times d}$.

**Main declarations**

- `Polynomial.cyclotomicGalImage_ratFunc_eq`
- `Polynomial.finrank_adjoin_isPrimitiveRoot_eq_card_cyclotomicGalImage`
- `Polynomial.irreducible_iteratedPreimagePoly_over_adjoin_isPrimitiveRoot`
- `Polynomial.unicritical_kummer_independence`

**Literature-linked results**

- *theorem, close match* — Exact s-adic Kummer independence of the critical-value factors (w - c) across level-n preimages of X^d + c when 0 is wandering and char K does not divide d. (1 declaration; Hamblen, Jones & Madhu 2015)
- *theorem, close match* — Kummer independence along iterated preimage towers of unicritical polynomials over function fields. (1 declaration; Bridy, Doyle, Ghioca et al. 2020)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hamblen, Jones & Madhu 2015](https://doi.org/10.1093/imrn/rnt349), *The Density of Primes in Orbits of z^d + c*; [Bridy, Doyle, Ghioca et al. 2020](https://doi.org/10.1090/tran/8242), *Finite index theorems for iterated Galois groups of unicritical polynomials*


