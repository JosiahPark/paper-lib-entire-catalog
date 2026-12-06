# Purely Inseparable

Area `PaperLib.FieldTheory.PurelyInseparable` of DeepMind's PaperLib: 9 modules, 359 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreier` | 44 | Invariance of the Artin–Schreier Cokernel under Purely Inseparable Extensions |
| `CartierDescent` | 45 | Cartier Descent, `p`-Curvature, Second Fundamental Forms, and Langer's Frobenius Slope Bounds |
| `CompletionSeparability` | 43 | Imperfection Degree under Separable Extensions, Completion Separability, and Rigid-Point Descent |
| `ConstExtSingularInterop/ConstantExtensionDivisorSingularityBridge` | 56 | Constant Extensions, Singularity Divisors, Affine Models, and Frobenius Differential Valuations |
| `ErshovDegree` | 13 | Ershov Degree of a Field |
| `ImperfectionDegree` | 25 | Intrinsic Imperfection Degree of a Field |
| `KaehlerPBasis` | 34 | Square-Zero Derivations and Matsumura's Differential $p$-Basis Theorem |
| `LogDifferential` | 27 | Frobenius Kähler Isomorphism and Logarithmic Exterior $p$-Independence |
| `PBasis` | 72 | Frobenius Subfields, $p$-Monomials, and $p$-Bases |

### Invariance of the Artin–Schreier Cokernel under Purely Inseparable Extensions

`PaperLib.FieldTheory.PurelyInseparable.ArtinSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/ArtinSchreier.lean) · 44 public theorems · 8 definitions · 627 lines

This module establishes functoriality of the Artin–Schreier cokernel `Field.ArtinSchreierCoker k p` under ring and algebra homomorphisms in prime characteristic `p`, proves its invariance under purely inseparable field extensions (including the absolute `PerfectClosure k p`), and provides non-vacuity and sharpness examples over `RatFunc (ZMod 2)` and `ZMod 2`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Functoriality of `Field.ArtinSchreierCoker`**: any ring homomorphism `φ : k →+* K` between fields of prime characteristic `p` induces an additive homomorphism `mapRingHom` and a `(ZMod p)`-linear map `mapLinearMap`, specializing along `algebraMap k K` to `mapAlg` and `mapAlgLinearMap`.
2. **Invariance under purely inseparable extensions**: when `K / k` is purely inseparable, any root in `K` of `Polynomial.artinSchreier p a` (`a : k`) is separable over `k` and hence lies in `k` by `IsPurelyInseparable.inseparable`, proving injectivity; conversely, every `b : K` satisfies `b ^ p ^ n ∈ k` for some `n` by `isPurelyInseparable_iff_pow_mem`, and telescoping via `ExpChar.artinSchreierHom_frobeniusTrace` places `b` in the same Artin–Schreier class as an element of `k`, proving surjectivity.
3. **Pure inseparability of `PerfectClosure`**: equips `PerfectClosure k p` with a scoped `k`-algebra structure via `PerfectClosure.of k p` (preventing global typeclass diamonds), proves `IsPurelyInseparable k (PerfectClosure k p)` from `PerfectClosure.mk_surjective` and `PerfectClosure.iterate_frobenius_mk`, and deduces invariance of `ArtinSchreierCoker` and `Field.IsArtinSchreierClosed` under passage to `PerfectClosure k p`.
4. **Non-vacuity and sharpness examples**: verifies that `artinSchreierCokerMk (RatFunc (ZMod 2)) 2 RatFunc.X ≠ 0` and maps under `algebraMapEquiv` to a nonzero class in `ArtinSchreierCoker (PerfectClosure (RatFunc (ZMod 2)) 2) 2` and in `ArtinSchreierCoker (AdjoinPthRoots (RatFunc (ZMod 2))) 2`, while separable and transcendental counterexamples over `ZMod 2` show that `IsPurelyInseparable` is necessary for both injectivity and surjectivity.

**Main definitions**

- `Field.ArtinSchreierCoker.mapRingHom`, `Field.ArtinSchreierCoker.mapLinearMap`, `Field.ArtinSchreierCoker.mapAlg`, `Field.ArtinSchreierCoker.mapAlgLinearMap`: functorial additive and `(ZMod p)`-linear maps on `Field.ArtinSchreierCoker`.
- `Field.ArtinSchreierCoker.algebraMapEquiv`, `Field.ArtinSchreierCoker.algebraMapLinearEquiv`: canonical additive and `(ZMod p)`-linear isomorphisms of Artin–Schreier cokernels along a purely inseparable field extension.
- `PerfectClosure.algebra`, `PerfectClosure.instIsPurelyInseparable`: scoped `k`-algebra and `IsPurelyInseparable` instances on `PerfectClosure k p`.
- `PerfectClosure.artinSchreierCokerEquiv`, `PerfectClosure.artinSchreierCokerLinearEquiv`: canonical Artin–Schreier cokernel isomorphisms from `k` to `PerfectClosure k p`.

**Main results**

- `Field.ArtinSchreierCoker.mapRingHom_mk`, `Field.ArtinSchreierCoker.mapRingHom_id`, `Field.ArtinSchreierCoker.mapRingHom_comp`, `Field.ArtinSchreierCoker.mapLinearMap_id`, `Field.ArtinSchreierCoker.mapLinearMap_comp`, `Field.ArtinSchreierCoker.mapAlg_self`, `Field.ArtinSchreierCoker.mapAlg_comp`: functoriality identities on `ArtinSchreierCoker`.
- `Field.ArtinSchreierCoker.mapAlg_injective_of_isPurelyInseparable`, `Field.ArtinSchreierCoker.mapAlg_surjective_of_isPurelyInseparable`, `Field.ArtinSchreierCoker.mapAlg_bijective_of_isPurelyInseparable`, `Field.ArtinSchreierCoker.subsingleton_iff_of_isPurelyInseparable`, `Field.isArtinSchreierClosed_iff_of_isPurelyInseparable`: invariance under purely inseparable extensions.
- `PerfectClosure.algebraMap_of_eq`, `PerfectClosure.isPurelyInseparable`, `PerfectClosure.isArtinSchreierClosed_iff`: pure inseparability and Artin–Schreier closedness equivalence for `PerfectClosure`.
- `Field.ArtinSchreierCoker.ratFunc_zmod_two_X_ne_zero`, `Field.ArtinSchreierCoker.nontrivial_ratFunc_zmod_two`, `PerfectClosure.algebraMapEquiv_ratFunc_zmod_two_X_ne_zero`, `AdjoinPthRoots.algebraMapEquiv_ratFunc_zmod_two_X_ne_zero`, `Field.ArtinSchreierCoker.not_injective_mapAlg_zmod_two_algebraicClosure`, `Field.ArtinSchreierCoker.not_surjective_mapAlg_zmod_two_ratFunc`: non-vacuity and sharpness examples.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Cartier Descent, `p`-Curvature, Second Fundamental Forms, and Langer's Frobenius Slope Bounds

`PaperLib.FieldTheory.PurelyInseparable.CartierDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/CartierDescent.lean) · 45 public theorems · 28 definitions · 1,461 lines

Characteristic-`p` Cartier descent for flat zero-`p`-curvature connections, the second fundamental form measuring failure of descent, Shepherd-Barron and Langer's sharp slope-gap bound, and monotone convergence with effective bounds for Langer's asymptotic slopes `L_max(E)` and `L_min(E)`.

**Main Definitions & Results**

- `frobeniusSubring`, `derivationPowPrime`, `DerivationConnection` (`IsFlat`, `pCurvature`, `IsZeroPCurvature`, `horizontalSubmodule`), `cartierCanonicalConnection`, `FinitePBasis`, `secondFundamentalForm`, `normalizedMaxSlope`, `asymptoticMaxSlope`, `normalizedMinSlope`, `asymptoticMinSlope`.
- `cartierConnection_pCurvatureZero_descent`: Katz's Cartier descent equivalence.
- `secondFundamentalForm_eq_zero_iff`, `secondFundamentalForm_eq_zero_iff_descends`: transversality-descent characterization of the second fundamental form.
- `shepherdBarronLanger_frobeniusSlopeGap_le`, `hnSlopeSpread_le_of_gap_bound`, `frobeniusPullback_slopeSpread_oneStep`, `normalizedMaximalSlope_monotoneConverge`, `normalizedMinimalSlope_antitoneConverge`, `asymptoticSlopeSpread_le`.
- `polynomialFinitePBasis` and `exists_nonvanishing_secondFundamentalForm_witness` on `(ZMod p)[X]`.

**Literature-linked results**

- *theorem, exact match* — Algebraic connections in characteristic p, p-curvature, canonical Frobenius connection, and Cartier's descent equivalence for flat zero-p-curvature connections over a finite p-basis. (9 declarations; Katz 1970)
- *theorem, close match* — Second fundamental form obstructing Frobenius descent of subbundles/submodules and Frobenius pullback slope-gap bound. (3 declarations; Shepherd-Barron 1998)
- *theorem, close match* — Langer's Harder–Narasimhan Frobenius slope-gap and spread bounds, monotone convergence of normalized maximal/minimal Frobenius slopes L_max and L_min, and effective asymptotic spread bound. (10 declarations; Langer 2004)

**Sources**: [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*; [Shepherd-Barron 1998](https://doi.org/10.1016/s0040-9383(97)00038-4), *Semi-stability and reduction mod p*; [Langer 2004](https://doi.org/10.4007/annals.2004.159.251), *Semistable sheaves in positive characteristic*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Imperfection Degree under Separable Extensions, Completion Separability, and Rigid-Point Descent

`PaperLib.FieldTheory.PurelyInseparable.CompletionSeparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/CompletionSeparability.lean) · 43 public theorems · 3 definitions · 1,015 lines

This module develops three foundational interactions between Frobenius subfields, intrinsic imperfection degree, separable algebraic extensions, and Galois descent. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Invariance of imperfection and Ershov degrees under separable algebraic extensions**: for any separable algebraic extension $S / K$ of exponential characteristic $p$, $S$ is generated over $S^p$ by $K$ (`Field.sup_frobeniusSubfield_eq_top_of_isSeparable`), while $K^p$-linear independence lifts to $S^p$-linear independence across geometrically reduced extensions (`Field.linearIndependent_frobeniusSubfield_map_of_isGeometricallyReduced`), yielding $[S : S^p] = [K : K^p]$ (`Field.imperfectionDegree_le_of_isSeparable`, `Field.imperfectionDegree_eq_of_isSeparable`, `Field.HasImperfectionDegreeAtMost.of_isSeparable`) and $e(S) = e(K)$ (`Field.ershovDegree_eq_of_isSeparable`).
2. **Automatic separability over imperfection-degree-$p$ fields omitting a $p$-th root**: if $[S : S^p] \le p$ in prime characteristic $p$ and $\beta \in M \setminus S$ satisfies $\beta^p \in S$, every element of $S$ has a $p$-th root in $S(\beta)$ (`Field.exists_pow_eq_of_hasImperfectionDegreeAtMost_one`). Propagating $[K : K^p] \le p$ to `separableClosure K L` shows that if some $\varpi \in K$ has no $p$-th root in $M$, every algebraic extension $L / K$ in a tower $K \to L \to M$ is separable (`Algebra.isSeparable_of_hasImperfectionDegreeAtMost_one_of_not_exists_pow_eq`).
3. **Local-to-global Galois descent for geometrically unique points and Laurent series witnesses**: in reduced rings of exponential characteristic $p$, $x^{p^n} = 1 \implies x = 1$ (`Field.eq_one_of_pow_prime_pow_eq_one`). Along separable algebraic $L / K \le \Omega$ with $\Omega$ algebraically closed, any $\varphi : A \to_K L$ with $\mathrm{Subsingleton}\;(A \to_K \Omega)$ descends uniquely to $A \to_K K$ (`AlgHom.descentOfSubsingletonAlgClosure`, `AlgHom.nonempty_of_subsingleton_algClosure_of_isSeparable`), giving local-to-global descent (`AlgHom.nonempty_of_completion_hom_of_subsingleton_algClosure`) and concrete witnesses on $\mathbb{F}_p(X) \hookrightarrow \mathbb{F}_p(\!(X)\!)$.

**Main definitions**

- `AlgHom.descentOfSubsingletonAlgClosure`: explicit descent of a $K$-algebra homomorphism $A \to_K L$ to $A \to_K K$ along a separable algebraic extension $L / K \le \Omega$ when $\mathrm{Subsingleton}\;(A \to_K \Omega)$.
- `AlgHom.descentOfCompletionHom`: explicit local-to-global descent of a $K$-algebra homomorphism $A \to_K M$ to $A \to_K K$ for an integral commutative $K$-algebra $A$ when $[K : K^p] \le p$, some $\varpi \in K$ has no $p$-th root in $M$, and $\mathrm{Subsingleton}\;(A \to_K \overline{M})$.
- `LaurentSeries.artinSchreierSeries`: the formal power series $\sum_{k=0}^\infty X^{p^k} \in \mathbb{F}_p\llbracket X \rrbracket$ satisfying $\sigma^p - \sigma + X = 0$.

**Main results**

- `Field.frobeniusAdjoin_range_algebraMap_eq_top_of_isSeparable`, `Field.sup_frobeniusSubfield_eq_top_of_isSeparable`, `Field.span_frobeniusSubfield_range_algebraMap_eq_top_of_isSeparable`, `Field.linearIndependent_frobeniusSubfield_map_of_isGeometricallyReduced`, `Field.imperfectionDegree_le_of_isGeometricallyReduced`, `Field.rank_frobeniusSubfield_le_of_isSeparable`, `Field.imperfectionDegree_le_of_isSeparable`, `Field.imperfectionDegree_eq_of_isSeparable`, `Field.HasImperfectionDegreeAtMost.of_isSeparable`, `Field.hasImperfectionDegreeAtMost_iff_of_isSeparable`, `Field.ershovDegree_eq_of_isSeparable`: Frobenius generation and invariance of imperfection and Ershov degrees under separable algebraic extensions.
- `Field.exists_pow_eq_of_hasImperfectionDegreeAtMost_one`, `Algebra.isSeparable_of_hasImperfectionDegreeAtMost_one_of_forall_pow_ne`, `Algebra.isSeparable_of_hasImperfectionDegreeAtMost_one_of_not_exists_pow_eq`, `Algebra.isSeparable_of_finiteDimensional_of_not_exists_pow_eq`, `IntermediateField.isSeparable_of_finiteDimensional_of_not_exists_pow_eq`: radical exhaustion and automatic separability when $[K : K^p] \le p$ and some $\varpi \in K$ omits a $p$-th root.
- `Field.eq_one_of_pow_prime_pow_eq_one`, `Field.pow_expChar_pow_eq_one_iff`, `AlgHom.subsingleton_adjoinRoot_X_pow_prime_pow_sub_one`, `AlgHom.mem_range_algebraMap_of_subsingleton_algClosure_of_isSeparable`, `AlgHom.existsUnique_comp_eq_of_subsingleton_algClosure_of_isSeparable`, `AlgHom.nonempty_of_subsingleton_algClosure_of_isSeparable`, `AlgHom.mem_range_algebraMap_of_completion_hom_of_subsingleton_algClosure`, `AlgHom.nonempty_of_completion_hom_of_subsingleton_algClosure`: infinitesimal roots of unity and local-to-global Galois descent for geometrically unique points.
- `LaurentSeries.pow_ne_X_of_one_lt`, `LaurentSeries.pow_prime_ne_X`, `LaurentSeries.algebraMap_ratFunc_X`, `LaurentSeries.pow_ne_algebraMap_ratFunc_X_of_one_lt`, `LaurentSeries.pow_prime_ne_algebraMap_ratFunc_X`, `LaurentSeries.isSeparable_of_isAlgebraic_ratFunc_zmod`, `LaurentSeries.artinSchreierSeries_pow_sub_self_add_X`, `LaurentSeries.exists_nontrivial_finiteDimensional_isSeparable_ratFunc_zmod`, `Field.exists_finiteDimensional_not_isSeparable_ratFunc_zmod_algClosure`, `Field.rigid_point_descent_ratFunc_zmod_witness`, `Field.not_nonempty_algHom_adjoinRoot_pth_root_X_ratFunc_zmod_witness`: formal Laurent series non-$p$-th-root lemmas and concrete non-vacuity and sharpness witnesses over $\mathbb{F}_p(X)$.

**Literature-linked results**

- *theorem, close match* — Invariance of p-independence, imperfection degree [S : S^p] = [K : K^p], and p-basis cardinality across separable algebraic extensions, and automatic separability of algebraic subextensions inside completions omitting a p-th root when [K : K^p] = p. (7 declarations; Mac Lane 1939)

**Sources**: [Mac Lane 1939](https://doi.org/10.1215/s0012-7094-39-00532-6), *Modular fields. I. Separating transcendence bases*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Constant Extensions, Singularity Divisors, Affine Models, and Frobenius Differential Valuations

`PaperLib.FieldTheory.PurelyInseparable.ConstExtSingularInterop.ConstantExtensionDivisorSingularityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/ConstExtSingularInterop/ConstantExtensionDivisorSingularityBridge.lean) · 56 public theorems · 3 definitions · 1,058 lines

This module builds a bridge between the singularity-degree theory of algebraic constant-field extensions of regular one-variable function fields `F / K` and the divisor, affine-model, class-group, and Kähler differential machinery. All theorems are proved under standard Lean axioms.

**Main declarations**

- **Section 1 (Finite singular locus, Rosenlicht genus drop, and degree bounds)**: `FieldTheory.DivisorKaehlerInterop.genus_algClosureExt_le`, `FieldTheory.DivisorKaehlerInterop.sum_geomSingularityDegree_eq_genus_drop`, `FieldTheory.DivisorKaehlerInterop.geomSingularityDegree_le_genus_drop`, `FieldTheory.DivisorKaehlerInterop.algClosureExt_singularSet_finite_bound`, `FieldTheory.DivisorKaehlerInterop.ncard_singularSet_le_genus`, `FieldTheory.DivisorKaehlerInterop.singularSet_eq_empty_iff_genus_eq`, `FieldTheory.DivisorKaehlerInterop.not_isSingular_of_genus_zero`, `FieldTheory.DivisorKaehlerInterop.not_isSingular_of_isSeparable`, `FieldTheory.DivisorKaehlerInterop.not_isSingular_of_perfectField`, `FieldTheory.DivisorKaehlerInterop.genus_algClosureExt_eq_of_perfectField`, `FieldTheory.DivisorKaehlerInterop.two_le_degree_of_isSingular`.
- **Section 2 (Geometric singularity divisor and affine-model restriction)**: `FieldTheory.DivisorKaehlerInterop.geomSingularityDivisor`, `FieldTheory.DivisorKaehlerInterop.geomSingularityDivisorInf`, `FieldTheory.DivisorKaehlerInterop.two_mul_genus_drop_le_degree_geomSingularityDivisor`, `FieldTheory.DivisorKaehlerInterop.finite_affine_singularPrimes_bound`, `FieldTheory.DivisorKaehlerInterop.geomSingularityDivisor_affine_inf_decomp`, `FieldTheory.DivisorKaehlerInterop.classGroupHom_geomSingularityDivisor_eq_zero_of_inf_singular`, `FieldTheory.DivisorKaehlerInterop.geomSingularityDivisor_eq_zero_iff_restrict_and_inf`.
- **Section 3 (Constant-extension divisor conorm, separable preservation, and class groups)**: `FieldTheory.DivisorKaehlerInterop.genus_eq_of_isSeparable_constantExt`, `FieldTheory.DivisorKaehlerInterop.conormClassGroup_canonicalClass_of_isSeparable`, `FieldTheory.DivisorKaehlerInterop.conormClassGroup_injective_of_isSeparable`, `FieldTheory.DivisorKaehlerInterop.restrict_conorm_principal`, `FieldTheory.DivisorKaehlerInterop.conorm_principal_in_ker_classGroupHom`, `FieldTheory.DivisorKaehlerInterop.ncard_fibre_algClosureExt_le_degree`, and the geometrically-reduced no-genus-drop conorm preservation theorems.
- **Section 4 (Characteristic-`p` Tate divisibility, Frobenius singularity divisor, and differential valuations)**: `FieldTheory.DivisorKaehlerInterop.mul_pred_dvd_two_mul_genus_drop`, `FieldTheory.DivisorKaehlerInterop.mul_pred_mul_ncard_singularSet_le_two_mul_genus_drop`, `FieldTheory.DivisorKaehlerInterop.frobSingularityDivisor`, `FieldTheory.DivisorKaehlerInterop.frobSingularityDivisor_le_geomSingularityDivisor`, `FieldTheory.DivisorKaehlerInterop.support_frobSingularityDivisor_eq_geom`, `FieldTheory.DivisorKaehlerInterop.two_mul_frobSingularityDrop_eq_differential_ord`, `FieldTheory.DivisorKaehlerInterop.frobSingularityDegree_eq_mul_iff_differential_ord_eq_zero`, `FieldTheory.DivisorKaehlerInterop.not_isSingular_iff_frobSingularity_and_differential_ord_zero`, `FieldTheory.DivisorKaehlerInterop.exists_localFrobeniusGenerator_kaehlerD_ne_zero`.
- **Section 5 (Concrete non-vacuity witnesses)**: `FieldTheory.DivisorKaehlerInterop.ratFunc_geomSingularityDivisor_eq_zero`, `FieldTheory.DivisorKaehlerInterop.ratFunc_geomSingularityDivisor_witness`, `FieldTheory.DivisorKaehlerInterop.ratFunc_charTwo_frobSingularity_witness`.

**Literature-linked results**

- *theorem, close match* — Genus change under inseparable constant-field extensions of one-variable function fields, Tate's divisibility (p - 1) ∣ 2(g - g') of the genus drop, and genus invariance over separable constant extensions and perfect fields. (7 declarations; Tate 1952)
- *theorem, close match* — Rosenlicht's genus-drop formula ∑ δ_P = g - ḡ in terms of local geometric singularity degrees under constant-field extension, finiteness of non-smooth places, and Frobenius Kähler-differential valuation formulas. (9 declarations; Rosenlicht 1952)

**Sources**: [Tate 1952](https://doi.org/10.1090/s0002-9939-1952-0047631-9), *Genus Change in Inseparable Extensions of Function Fields*; [Rosenlicht 1952](https://doi.org/10.2307/1969773), *Equivalence Relations on Algebraic Curves*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*


### Ershov Degree of a Field

`PaperLib.FieldTheory.PurelyInseparable.ErshovDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/ErshovDegree.lean) · 13 public theorems · 1 definitions · 250 lines

This module defines the Ershov degree (imperfection invariant) `Field.ershovDegree` of a field $F$ of exponential characteristic $p$ in $\mathbb{N}_\infty$, records the nonemptiness of its index set of $p$-independent tuple lengths and its agreement with `sSup`, establishes its characterizations in terms of tuple $p$-bases and arbitrary-length $p$-independent tuples across all exponential characteristics, proves invariance under identifying $p$ with `ringExpChar F`, and evaluates $e(\mathbb{F}_p) = 0$ and $e(\mathbb{F}_p(X)) = 1$ for every prime $p$.

**Main declarations**

- `Field.ershovDegree`, `Field.ershovDegree_def`, `Field.nonempty_setOf_exists_isPIndependent`, `Field.ershovDegree_eq_sSup`, `Field.ershovDegree_le_iff`, `Field.le_ershovDegree_of_isPIndependent`: the Ershov degree $e(F) \in \mathbb{N}_\infty$ of a field $F$ of exponential characteristic $p$, nonemptiness of its index set $S_p(F)$, agreement with `sSup`, and universal order bounds.
- `Field.ershovDegree_eq_coe_of_isTuplePBasis`, `Field.ershovDegree_eq_coe_iff`, `Field.ershovDegree_eq_top_iff`: characterization of finite Ershov degree $e(F) = n$ via $n$-tuple $p$-bases and infinite Ershov degree $e(F) = \infty$ via $p$-independent tuples of every finite length.
- `Field.ershovDegree_ringExpChar`, `Field.ershovDegree_eq_zero_of_surjective_frobenius`, `Field.ershovDegree_one`, `Field.ershovDegree_zmod`, `Field.ershovDegree_ratFunc_zmod`: invariance under `ringExpChar F`, vanishing of the Ershov degree when Frobenius is surjective (including characteristic zero and $\mathbb{F}_p$), and $e(\mathbb{F}_p(X)) = 1$ for prime $p$.

**Sources**: [Wood 1979](https://doi.org/10.2307/2273133), *Notes on the stability of separably closed fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Intrinsic Imperfection Degree of a Field

`PaperLib.FieldTheory.PurelyInseparable.ImperfectionDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/ImperfectionDegree.lean) · 25 public theorems · 2 definitions · 351 lines

This module defines the intrinsic imperfection degree $[K : K^p] \in \mathbb{N}_\infty$ of a field $K$ of exponential characteristic $p$ over its Frobenius subfield $K^p$ (`Field.imperfectionDegree`) together with the bound $[K : K^p] \le p^q$ (`Field.HasImperfectionDegreeAtMost`). It proves the bridges to `Field.ershovDegree` ($[K : K^p] \le p^q \iff e(K) \le q$, $[K : K^p] = p^{e(K)}$ for finite Ershov degree, and $[K : K^p] = \infty \iff e(K) = \infty$), characterizes perfection via $[K : K^p] = 1$ and $e(K / K^p) = 0$, proves `ringExpChar` invariance, and evaluates explicit witnesses on characteristic-zero fields, $\mathbb{F}_p$, and $\mathbb{F}_p(X)$.

**Main declarations**

- `Field.imperfectionDegree`, `Field.imperfectionDegree_def`, `Field.HasImperfectionDegreeAtMost`, `Field.hasImperfectionDegreeAtMost_iff`: $[K : K^p] \in \mathbb{N}_\infty$ and $[K : K^p] \le p^q$
- `Field.finiteDimensional_frobeniusSubfield_of_adjoin_eq_top`, `Field.finrank_frobeniusSubfield_le_pow_of_adjoin_eq_top`, `Field.imperfectionDegree_eq_finrank`, `Field.hasImperfectionDegreeAtMost_of_adjoin_eq_top`: degree bounds from finite tuple generation.
- `Field.imperfectionDegree_eq_pow_of_isTuplePBasis`, `Field.imperfectionDegree_eq_pow_of_ershovDegree_eq_coe`, `Field.ershovDegree_le_of_hasImperfectionDegreeAtMost`, `Field.hasImperfectionDegreeAtMost_iff_ershovDegree_le`, `Field.imperfectionDegree_eq_top_iff_ershovDegree_eq_top`, `Field.imperfectionDegree_eq_pow_iff_ershovDegree_eq_coe`: bridges with `Field.ershovDegree`.
- `Field.rank_frobeniusSubfield_eq_one_iff_eq_top`, `Field.one_le_imperfectionDegree`, `Field.perfectField_iff_imperfectionDegree_eq_one`, `Field.perfectField_iff_imperfectionDegree_le_one`, `Field.exponent_frobeniusSubfield_eq_zero_iff_perfectField`, `Field.imperfectionDegree_ringExpChar`, `Field.hasImperfectionDegreeAtMost_ringExpChar_iff`: perfection via $[K : K^p] = 1$ and `IsPurelyInseparable.exponent`, and `ringExpChar` invariance.
- `Field.imperfectionDegree_one`, `Field.imperfectionDegree_zmod`, `Field.hasImperfectionDegreeAtMost_zmod`, `Field.imperfectionDegree_ratFunc_zmod`, `Field.hasImperfectionDegreeAtMost_ratFunc_zmod_one`, `Field.not_hasImperfectionDegreeAtMost_ratFunc_zmod_zero`: characteristic-zero, $\mathbb{F}_p$, and $\mathbb{F}_p(X)$ witnesses.

**Literature-linked results**

- *theorem, close match* — Intrinsic degree of imperfection [K : K^p] ∈ ℕ ∪ {∞}, identity [K : K^p] = p^{e(K)} relating imperfection degree to p-basis cardinality, perfection characterization [K : K^p] = 1, and [𝔽_p(X) : 𝔽_p(X^p)] = p. (8 declarations; Mac Lane 1939)

**Sources**: [Mac Lane 1939](https://doi.org/10.1215/s0012-7094-39-00532-6), *Modular fields. I. Separating transcendence bases*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Square-Zero Derivations and Matsumura's Differential $p$-Basis Theorem

`PaperLib.FieldTheory.PurelyInseparable.KaehlerPBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/KaehlerPBasis.lean) · 34 public theorems · 2 definitions · 823 lines

This module develops square-zero derivation lifting and Matsumura's differential $p$-basis theory for fields of prime characteristic $p$:

1. In the trivial square-zero extension $R \oplus R \varepsilon$ over a commutative ring $R$ of prime characteristic $p$, $(x + w \varepsilon)^p = x^p$. Over a field $K$ of prime characteristic $p$, lifting ring homomorphisms into $K \oplus K \varepsilon$ across simple purely inseparable extensions and Zorn's lemma yields separating $K^p$-derivations `PaperLib.Field.exists_derivation_eq_one_of_notMem` over any intermediate field $K^p \le E \le K$.
2. Cartier exactness ($0 \to K^p \to K \xrightarrow{d} \Omega^1_{K/K^p}$ and $0 \to K^p \to K \xrightarrow{d} \Omega^1_{K/\mathbb{F}_p}$), the differential span criterion for membership and generation over $K^p$, and Matsumura's equivalence between algebraic $p$-independence (respectively, tuple $p$-bases) of $b : \mathrm{Fin}\, n \to K$ and $K$-linear independence (respectively, canonical $K$-bases `PaperLib.Field.IsTuplePBasis.kaehlerBasisFrobenius` and `PaperLib.Field.IsTuplePBasis.kaehlerBasis`) of $(d b_i)_{i < n}$.
3. Unconditional $\mathbb{N}_\infty$-valued Kähler rank identities $\dim_K \Omega^1_{K/K^p} = \dim_K \Omega^1_{K/\mathbb{F}_p} = e(K)$, finite-dimensionality characterizations via `Field.ershovDegree`, Matsumura's exterior logarithmic differential bound `PaperLib.Field.imperfectionDegree_le_pow_of_forall_not_isDiffPIndependent`, and explicit evaluations on $\mathbb{F}_p$ and $\mathbb{F}_p(X)$.

**Main definitions**

- `PaperLib.Field.IsTuplePBasis.kaehlerBasisFrobenius`: canonical $K$-basis $i \mapsto d_{K/K^p}(b_i)$ of $\Omega^1_{K/K^p}$ attached to a tuple $p$-basis $b : \mathrm{Fin}\, n \to K$.
- `PaperLib.Field.IsTuplePBasis.kaehlerBasis`: canonical $K$-basis $i \mapsto d_{K/\mathbb{F}_p}(b_i)$ of $\Omega^1_{K/\mathbb{F}_p}$ attached to a tuple $p$-basis $b : \mathrm{Fin}\, n \to K$.

**Main results**

- `PaperLib.Field.trivSqZeroExt_pow_char`, `PaperLib.Field.exists_derivation_eq_one_of_notMem`: $p$-th powers in $R \oplus R \varepsilon$ and separating $K^p$-derivations $\delta : K \to K$ vanishing on an intermediate field $E$ of $K / K^p$ with $\delta(y) = 1$ for $y \notin E$.
- `PaperLib.Field.kaehlerD_mem_of_mem_frobeniusAdjoin`, `PaperLib.Field.kaehlerD_mem_span_range_iff_mem_frobeniusAdjoin`, `PaperLib.Field.kaehlerD_zmod_mem_span_range_iff_mem_frobeniusAdjoin`, `PaperLib.Field.adjoin_frobeniusSubfield_eq_top_of_span_kaehlerD`, `PaperLib.Field.adjoin_frobeniusSubfield_eq_top_iff_span_kaehlerD`, `PaperLib.Field.adjoin_frobeniusSubfield_eq_top_iff_span_kaehlerD_zmod`, `PaperLib.Field.kaehlerD_frobeniusSubfield_eq_zero_iff`, `PaperLib.Field.kaehlerD_zmod_eq_zero_iff`: differential span characterizations of $K^p$-adjoining and Cartier exactness of $d_{K/K^p}$ and $d_{K/\mathbb{F}_p}$.
- `PaperLib.Field.linearIndependent_kaehlerD_frobenius_iff_isPIndependent`, `PaperLib.Field.linearIndependent_kaehlerD_zmod_iff_isPIndependent`, `PaperLib.Field.isTuplePBasis_iff_linearIndependent_and_span_kaehlerD_frobenius`, `PaperLib.Field.isTuplePBasis_iff_linearIndependent_and_span_kaehlerD_zmod`, `PaperLib.Field.IsTuplePBasis.kaehlerBasisFrobenius_apply`, `PaperLib.Field.IsTuplePBasis.kaehlerBasis_apply`, `PaperLib.Field.IsTuplePBasis.kaehlerBasis_map_kaehlerEquivFrobenius`, `PaperLib.Field.IsTuplePBasis.kaehlerBasisFrobenius_map_kaehlerEquivFrobenius_symm`: Matsumura's differential $p$-independence and $p$-basis equivalences and basis evaluations.
- `PaperLib.Field.finite_kaehlerDifferential_frobenius_of_isTuplePBasis`, `PaperLib.Field.finite_kaehlerDifferential_of_isTuplePBasis`, `PaperLib.Field.finrank_kaehlerDifferential_frobenius_eq_of_isTuplePBasis`, `PaperLib.Field.finrank_kaehlerDifferential_eq_of_isTuplePBasis`, `PaperLib.Field.rank_kaehlerDifferential_frobenius_toENat_eq_ershovDegree`, `PaperLib.Field.rank_kaehlerDifferential_toENat_eq_ershovDegree`, `PaperLib.Field.finite_kaehlerDifferential_frobenius_iff_ershovDegree_ne_top`, `PaperLib.Field.finite_kaehlerDifferential_iff_ershovDegree_ne_top`, `PaperLib.Field.ershovDegree_eq_finrank_kaehlerDifferential_frobenius`, `PaperLib.Field.ershovDegree_eq_finrank_kaehlerDifferential`, `PaperLib.Field.imperfectionDegree_le_pow_of_forall_not_isDiffPIndependent`: Kähler dimension identities with `Field.ershovDegree` and Matsumura's exterior differential bound on $[K : K^p]$.
- `PaperLib.Field.exists_derivation_X_eq_one_ratFunc_zmod`, `PaperLib.Field.finite_kaehlerDifferential_zmod`, `PaperLib.Field.finrank_kaehlerDifferential_zmod`, `PaperLib.Field.finite_kaehlerDifferential_ratFunc_zmod`, `PaperLib.Field.finrank_kaehlerDifferential_ratFunc_zmod`: concrete evaluations on $\mathbb{F}_p$ and $\mathbb{F}_p(X)$.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Frobenius Kähler Isomorphism and Logarithmic Exterior $p$-Independence

`PaperLib.FieldTheory.PurelyInseparable.LogDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/LogDifferential.lean) · 27 public theorems · 8 definitions · 385 lines

This module develops the Frobenius base-change isomorphism for Kähler differentials and the theory of logarithmic Kähler differentials and exterior differential $p$-independence over fields of exponential and prime characteristic $p$:

1. In prime characteristic $p$, the universal derivations into $\Omega^1_{K/\mathbb{F}_p}$ and $\Omega^1_{K/K^p}$ annihilate $p$-th powers and induce a canonical $K$-linear isomorphism `Field.kaehlerEquivFrobenius` ($\Omega^1_{K/\mathbb{F}_p} \simeq_K \Omega^1_{K/K^p}$) exchanging $d_{K/\mathbb{F}_p}(x)$ and $d_{K/K^p}(x)$.
2. For any field $K$ of exponential characteristic $p$, logarithmic Kähler differentials `Field.kaehlerDlog` ($\mathrm{dlog}_{K/K^p}(u) = u^{-1} d_{K/K^p}(u)$) assemble into an additive homomorphism `Field.kaehlerDlogHom` on $\mathrm{Additive}\;K^\times$, span $\Omega^1_{K/K^p}$ over $K$, and define exterior wedge symbols `Field.kaehlerWedge`, right exterior multiplication kernels `Field.wedgeKernelSubmodule`, and exterior differential $p$-independence `Field.IsDiffPIndependent`, which is equivalent to $K$-linear independence of logarithmic differentials and admits concrete negative and positive witnesses on $1 \in K^\times$ and $X \in \mathbb{F}_p(X)^\times$.

**Main declarations**

- `Field.kaehlerD_pow_char_eq_zero`, `Field.zmodDerivationToFrobenius`, `Field.frobeniusDerivationToZMod`, `Field.kaehlerEquivFrobenius`, `Field.kaehlerEquivFrobenius_D`, `Field.kaehlerEquivFrobenius_symm_D`: vanishing of Kähler differentials on $p$-th powers and the canonical $K$-linear isomorphism $\Omega^1_{K/\mathbb{F}_p} \simeq_K \Omega^1_{K/K^p}$ in prime characteristic $p$.
- `Field.kaehlerDlog`, `Field.kaehlerDlogHom`, `Field.kaehlerWedge`, `Field.wedgeKernelSubmodule`, `Field.IsDiffPIndependent`: logarithmic Kähler differentials $\mathrm{dlog}_{K/K^p}(u)$, bundled additive homomorphism on $\mathrm{Additive}\;K^\times$, exterior wedge symbols $\omega_q(x) \in \bigwedge^q_K \Omega^1_{K/K^p}$, right wedge kernels $K_u^q$, and exterior differential $p$-independence.
- `Field.wedgeKernel_mem_iff_wedge_eq_zero`, `Field.isDiffPIndependent_iff_linearIndependent`, `Field.span_range_kaehlerDlog_eq_top`: inductive wedge kernel criterion, equivalence between differential $p$-independence and $K$-linear independence of logarithmic differentials, and $K$-spanning of $\Omega^1_{K/K^p}$ by logarithmic differentials.
- `Field.not_isDiffPIndependent_one`, `Field.isDiffPIndependent_X_ratFunc_zmod`: negative and positive differential $p$-independence witnesses for $(1)$ over $K$ and $(X)$ over $\mathbb{F}_p(X)$.

**Literature-linked results**

- *theorem, close match* — Canonical K-linear isomorphism Ω¹_{K/𝔽_p} ≃ Ω¹_{K/K^p}, logarithmic Kähler differentials dlog(u) = u⁻¹ du spanning Ω¹_{K/K^p}, and equivalence of exterior wedge nonvanishing dlog(x₁) ∧ ⋯ ∧ dlog(x_q) ≠ 0 with K-linear independence of logarithmic differentials. (10 declarations; Cartier 1958)

**Sources**: [Cartier 1958](https://doi.org/10.24033/bsmf.1503), *Questions de rationalité des diviseurs en géométrie algébrique*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative Algebra. Chapters 1--7*


### Frobenius Subfields, $p$-Monomials, and $p$-Bases

`PaperLib.FieldTheory.PurelyInseparable.PBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PurelyInseparable/PBasis.lean) · 72 public theorems · 15 definitions · 1,454 lines

This module develops the characteristic-$p$ and exponential-characteristic-$p$ field theory of $p$-monomials, the Frobenius subfield $F^p$ and iterated power subfields $F^{p^n}$, intermediate subfields $F^p(A)$, the $p$-monomial span identity $F^p(b_0, \dots, b_{n-1}) = \mathrm{span}_{F^p}(\text{$p$-monomials})$, the inseparability exponent bound $e(F / F^p) \le 1$, finite-dimensionality instances for finitely generated subfields over $F^p$, $p$-independence (`PaperLib.Field.IsPIndependent`, `PaperLib.Field.IsPIndependentSet`), $p$-bases (`PaperLib.Field.IsPBasis`, `PaperLib.Field.IsTuplePBasis`), the four-way equivalence `PaperLib.Field.isPIndependent_tfae`, existence of $p$-bases (`PaperLib.Field.exists_isPBasis`), iterated $F^{p^n}$-bases (`PaperLib.Field.IsPBasis.pPowBasis`), multivariate polynomial reduction modulo $X_b^q - c_b$ (`PaperLib.Field.exists_mvPolynomial_reduced`), bridges to `TauCeti.frobeniusPowers` and `TauCeti.IsPIndependentPair`, and concrete positive and negative witnesses over $\mathbb{F}_p(X)$.

**Main definitions**

- `PaperLib.Field.PMonomialIndex`, `PaperLib.Field.pMonomialEval`, `PaperLib.Field.pMonomialPoly`: $p$-monomial multi-indices $\mathrm{Fin}\,n \to \mathrm{Fin}\,p$, $p$-monomial evaluations, and universal multivariate $p$-monomial polynomials.
- `PaperLib.Field.frobeniusSubfield`, `PaperLib.Field.frobeniusAdjoin`, `PaperLib.Field.pMonomialSpan`: the Frobenius subfield $F^p$, intermediate fields $F^p(A)$, and $p$-monomial spans.
- `PaperLib.Field.IsPIndependent`, `PaperLib.Field.IsPIndependentSet`, `PaperLib.Field.IsPBasis`, `PaperLib.Field.IsTuplePBasis`: $p$-independent tuples and subsets, $p$-bases, and tuple $p$-bases.
- `PaperLib.Field.pPowSubfield`, `PaperLib.Field.iterateFrobeniusEquivPPowSubfield`, `PaperLib.Field.PMonomial`, `PaperLib.Field.evalPMonomial`, `PaperLib.Field.IsPBasis.pPowBasis`: iterated power subfields $k^{p^n}$, bounded-exponent monomials on sets, and canonical $k^{p^n}$-bases attached to a $p$-basis.

**Main results**

- `PaperLib.Field.frobeniusAdjoin_range_toSubmodule_eq_pMonomialSpan`, `PaperLib.Field.exponent_frobeniusSubfield_le_one`, `PaperLib.Field.finiteDimensional_frobeniusAdjoin_of_finite`: $p$-monomial span equality, inseparability exponent $\le 1$ of $F / F^p$, and finite-dimensionality over $F^p$.
- `PaperLib.Field.rank_frobeniusAdjoin_insert`, `PaperLib.Field.finrank_frobeniusAdjoin_insert`, `PaperLib.Field.finrank_adjoin_simple_of_frobeniusSubfield`, `PaperLib.Field.isPIndependent_snoc_iff`, `PaperLib.Field.isPIndependent_tfae`, `PaperLib.Field.finrank_frobeniusSubfield_eq_pow_of_isTuplePBasis`: tower formulas, simple extension dichotomy ($1$ vs. $p$), four-way `List.TFAE` equivalence, and $[F : F^p] = p^e$.
- `PaperLib.Field.isPIndependentSet_iff_linearIndependent_pPow`, `PaperLib.Field.isPBasis_iff_pPow`, `PaperLib.Field.exists_isPBasis`, `PaperLib.Field.IsPBasis.pPowBasis_apply`, `PaperLib.Field.exists_mvPolynomial_reduced`: bounded-monomial basis characterizations, Teichmüller existence of $p$-bases in characteristic $p$, evaluation of `pPowBasis`, and multivariate polynomial reduction modulo $X_b^q - c_b$.
- `PaperLib.Field.frobeniusPowers_one_toSubfield`, `PaperLib.Field.isPIndependent_pair_iff_isPIndependentPair`, `PaperLib.Field.isTuplePBasis_X_ratFunc_zmod`, `PaperLib.Field.isPBasis_singleton_X_ratFunc_zmod`: bridges to `TauCeti` and singleton $p$-basis witnesses on $\mathbb{F}_p(X)$.

**Literature-linked results**

- *theorem, exact match* — Frobenius subfield F^p, p-monomial span identity F^p(b₀, …, b_{n-1}) = span_{F^p}(∏ b_j^{m_j}), inseparability exponent ≤ 1, p-independence, p-bases, and the four-way equivalence for p-independent tuples. (14 declarations; Matsumura 1987)
- *theorem, close match* — Exchange property, simple-extension degree dichotomy (1 or p), and sequential/symmetric omission characterizations of Teichmüller–Mac Lane p-independence. (4 declarations; Mac Lane 1939)
- *theorem, exact match* — Existence of p-bases in arbitrary prime characteristic fields, bounded-monomial basis characterizations, and iterated k^{p^n}-basis construction. (8 declarations; Mac Lane 1939)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Mac Lane 1939](https://doi.org/10.1215/s0012-7094-39-00532-6), *Modular fields. I. Separating transcendence bases*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


