# Core Inverse

Area `PaperLib.RingTheory.CoreInverse` of DeepMind's PaperLib: 7 modules, 309 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 48 | Core and Dual Core Inverses in Monoids and Rings with Involution |
| `DrazinMoorePenrose` | 37 | Involution and Compound Identities for Group and Moore–Penrose Inverses |
| `EP` | 27 | EP Element API and Projection Characterizations of Core Inverses |
| `PseudoCore` | 49 | Pseudo-Core and Dual Pseudo-Core Inverses in Monoids with Involution |
| `StarDMP` | 57 | EP and `⋆`-DMP Elements in Rings with Involution |
| `StarPenrose` | 59 | Penrose `{1,3}`-, `{1,4}`-, and Moore–Penrose Inverses and Star Projections |
| `StronglyEP` | 32 | EP Elements and Strongly EP (SEP) Elements in Rings with Involution |

### Core and Dual Core Inverses in Monoids and Rings with Involution

`PaperLib.RingTheory.CoreInverse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/Basic.lean) · 48 public theorems · 6 definitions · 629 lines

Flags: 2 formalization caveats

This module develops Rakić–Dinčić–Djordjević core and dual core inverses across `StarMul` monoids, `StarMul` monoids with zero, and unital `StarRing`s:

1. **Five-equation and three-equation characterizations**: `StarRing.IsCoreInverseOf`, `StarRing.IsCoreInvertible`, `StarRing.IsDualCoreInverseOf`, `StarRing.IsDualCoreInvertible`, the Xu–Chen–Zhang three-equation reductions (`isCoreInverseOf_iff_three_eqs`, `isDualCoreInverseOf_iff_three_eqs`), and involution duality (`isDualCoreInverseOf_iff_isCoreInverseOf_star`).
2. **Uniqueness and group-inverse plus Penrose decompositions**: every core inverse `x` of `a` is a `{1,3}`-inverse whose product `x ^ 2 * a` is the group inverse of `a`, yielding uniqueness, chosen witnesses `StarRing.coreInverse` and `StarRing.dualCoreInverse`, and the decomposition characterizations `a ∈ R^{#⃝} ↔ a ∈ R^# ∩ R^{1,3}` (`a^{#⃝} = a^# * a * a^{(1,3)}`) and `a ∈ R_{#⃝} ↔ a ∈ R^# ∩ R^{1,4}` (`a_{#⃝} = a^{(1,4)} * a * a^#`).
3. **Baksalary–Trenkler principal-ideal characterizations in `StarRing`s**: equivalence with `a * x * a = a ∧ x R = a R ∧ R x = R a*` (`isCoreInverseOf_iff_span`) and its dual (`isDualCoreInverseOf_iff_span`).

**Main declarations**

- `StarRing.IsCoreInverseOf`, `StarRing.IsCoreInvertible`, `StarRing.coreInverse`, `StarRing.IsDualCoreInverseOf`, `StarRing.IsDualCoreInvertible`, `StarRing.dualCoreInverse`.
- `StarRing.isCoreInverseOf_iff_three_eqs`, `StarRing.isDualCoreInverseOf_iff_three_eqs`, `StarRing.isDualCoreInverseOf_iff_isCoreInverseOf_star`, `StarRing.IsCoreInverseOf.unique`, `StarRing.IsDualCoreInverseOf.unique`, `StarRing.dualCoreInverse_eq_star_coreInverse_star`.
- `StarRing.isCoreInverseOf_mul_of_isDrazinInverseOf_one`, `StarRing.isCoreInvertible_iff_isGroupInvertible_and_isOneThreeInvertible`, `StarRing.IsCoreInvertible.coreInverse_eq_drazinInverse_mul_of_isOneThreeInverse`, `StarRing.isCoreInvertible_group_tfae`, `StarRing.isDualCoreInvertible_iff_isGroupInvertible_and_isOneFourInvertible`.
- `StarRing.isCoreInverseOf_iff_span`, `StarRing.isDualCoreInverseOf_iff_span`.

**Literature-linked results**

- *theorem, close match* — Core inverse factorization a^{⧟} = a^# a a^{(1,3)}, dual core formula via a^{(1,4)} a a^#, *-duality, and principal-ideal characterizations. (6 declarations; Baksalary & Trenkler 2009; Drazin 1958)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Baksalary & Trenkler 2009](https://doi.org/10.1080/03081080902778222), *Core inverse of matrices*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Involution and Compound Identities for Group and Moore–Penrose Inverses

`PaperLib.RingTheory.CoreInverse.DrazinMoorePenrose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/DrazinMoorePenrose.lean) · 37 public theorems · 0 definitions · 561 lines

This module establishes basic projection/partial-isometry characterizations and involution and composition formulas for group (`a#`) and Moore–Penrose (`a†`) inverses in involutive semigroups, monoids, and `StarRing`s:

1. **Star projections and partial isometries**: `StarRing.isStarProjection_iff_eq_mul_star_self`, `StarRing.isStarProjection_iff_eq_star_mul_self`, `StarRing.isPartialIsometry_iff_isMoorePenroseInvertible_and_star_eq`, and Mosić's projection characterization `StarRing.IsMoorePenroseInvertible.isPartialIsometry_iff_isStarProjection_mul_star`.
2. **Involution and double-inverse identities**: involution symmetry of Moore–Penrose and Drazin/group inverses (`StarRing.moorePenroseInverse_star`, `StarRing.IsMoorePenroseInvertible.moorePenroseInverse_moorePenroseInverse`, `StarRing.drazinInverse_star`), together with the explicit formulas `(a#)† = a† * a ^ 3 * a†` (`StarRing.moorePenroseInverse_drazinInverse`) and `(a†)# = star (a * a#) * a * star (a * a#)` (`StarRing.drazinInverse_moorePenroseInverse`) whenever `a` is both group invertible and Moore–Penrose invertible.

**Main declarations**

- `StarRing.isStarProjection_iff_eq_mul_star_self`, `StarRing.isStarProjection_iff_eq_star_mul_self`.
- `StarRing.isPartialIsometry_iff_isMoorePenroseInvertible_and_star_eq`, `StarRing.IsMoorePenroseInvertible.isPartialIsometry_iff_star_eq`, `StarRing.IsMoorePenroseInvertible.isPartialIsometry_iff_isStarProjection_mul_star`, `StarRing.IsMoorePenroseInvertible.isPartialIsometry_iff_isStarProjection_star_mul`.
- `StarRing.moorePenroseInverse_star`, `StarRing.IsMoorePenroseInvertible.moorePenroseInverse_moorePenroseInverse`, `StarRing.drazinInverse_star`.
- `StarRing.moorePenroseInverse_drazinInverse`, `StarRing.drazinInverse_mul_moorePenroseInverse_drazinInverse`, `StarRing.moorePenroseInverse_drazinInverse_mul_drazinInverse`, `StarRing.drazinInverse_moorePenroseInverse`.

**Literature-linked results**

- *theorem, exact match* — Absorption identities between a^# and a†, Moore–Penrose inverse of a^#, and group inverse of a† in *-rings. (7 declarations; Ben-Israel & Greville 2003; Penrose 1955; Drazin 1958)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### EP Element API and Projection Characterizations of Core Inverses

`PaperLib.RingTheory.CoreInverse.EP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/EP.lean) · 27 public theorems · 2 definitions · 428 lines

This module supplements `PaperLib.RingTheory.CoreInverse.StarDMP` with dot-notation API and additional characterizations for EP elements (`StarRing.IsEP`) together with projection and left-ideal characterizations of core invertibility in unital `StarRing`s:

1. **EP dot-notation API and three-equation criterion**: direct projection lemmas on `StarRing.IsEP` (`isMoorePenroseInvertible`, `drazinInverse_eq_moorePenroseInverse`, `isCoreInvertible`, `coreInverse_eq_drazinInverse`, `isDualCoreInvertible`, `dualCoreInverse_eq_drazinInverse`, spectral idempotent annihilation and projection lemmas, `isEP_zero`), the Xu–Chen–Benítez three-equation criterion (`∃ x, x * a ^ 2 = a ∧ a * x ^ 2 = x ∧ star (x * a) = x * a`), and the four-way equivalence `StarRing.isEP_tfae`.
2. **Projection and left-ideal characterizations of core invertibility**: in any unital `StarRing`, `a` is `{1,3}`-invertible iff `R a = R a^* a`, and `a` is core invertible iff there exists a star projection `p` with `p * a = 0` and `IsUnit (a + p)` (bundled in `StarRing.isCoreInvertible_five_tfae`).
3. **Concrete `2 × 2` witnesses**: over `ℚ`, `finTwoProjQ` (`diag(1, 0)`) is EP whereas `finTwoRowQ` is core invertible with core inverse `finTwoProjQ` yet not EP.

**Main declarations**

- `StarRing.IsEP.isMoorePenroseInvertible`, `StarRing.IsEP.drazinInverse_eq_moorePenroseInverse`, `StarRing.IsEP.isMoorePenroseInverse_drazinInverse`, `StarRing.IsEP.isDrazinInverseOf_drazinInverse`, `StarRing.IsEP.isStarProjection_mul_drazinInverse`, `StarRing.IsEP.isStarProjection_drazinInverse_mul`, `StarRing.IsEP.isCoreInvertible`, `StarRing.IsEP.coreInverse_eq_drazinInverse`, `StarRing.IsEP.isDualCoreInvertible`, `StarRing.IsEP.dualCoreInverse_eq_drazinInverse`, `StarRing.IsEP.star`, `StarRing.isEP_zero`, `StarRing.isEP_one`.
- `StarRing.IsEP.isStarProjection_drazinSpectralIdempotent`, `StarRing.IsEP.isSelfAdjoint_drazinSpectralIdempotent`, `StarRing.IsEP.drazinSpectralIdempotent_mul_eq_zero`, `StarRing.IsEP.mul_drazinSpectralIdempotent`.
- `StarRing.isEP_iff_exists_three_eqs`, `StarRing.isEP_tfae`.
- `StarRing.isOneThreeInvertible_iff_span_left_eq_span_star_mul_self`, `StarRing.isCoreInvertible_iff_exists_isStarProjection_mul_eq_zero_isUnit_add`, `StarRing.isCoreInvertible_five_tfae`.
- `StarRing.finTwoProjQ`, `StarRing.finTwoRowQ`, `StarRing.finTwoProjQ_apply`, `StarRing.finTwoRowQ_apply`, `StarRing.isEP_finTwoProj`, `StarRing.isCoreInvertible_finTwoRow`, `StarRing.not_isEP_finTwoRow`.

**Literature-linked results**

- *theorem, close match* — Equivalent characterizations of EP elements and five-way equivalence for core invertibility, with 2 × 2 matrix witnesses. (8 declarations; Ben-Israel & Greville 2003; Baksalary & Trenkler 2009; Hartwig 1976)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Baksalary & Trenkler 2009](https://doi.org/10.1080/03081080902778222), *Core inverse of matrices*; [Hartwig 1976](https://doi.org/10.1007/bf00281485), *Block generalized inverses*


### Pseudo-Core and Dual Pseudo-Core Inverses in Monoids with Involution

`PaperLib.RingTheory.CoreInverse.PseudoCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/PseudoCore.lean) · 49 public theorems · 8 definitions · 732 lines

Flags: 4 formalization caveats

This module develops Gao–Chen pseudo-core and dual pseudo-core inverses across monoids and `StarMul` monoids:

1. **Monoid power-absorption identities**: `mul_pow_succ_eq_pow_of_mul_sq`, `pow_mul_pow_eq_mul_of_mul_sq`, `pow_mul_pow_succ_eq_of_mul_sq`, `mul_self_eq_of_pow_mul_and_mul_sq`, `mul_pow_succ_and_pow_mul_pow_of_pow_mul`, `pow_mul_pow_mul_pow_eq_of_pow_mul_and_mul_sq`, `isDrazinInverseOf_pow_succ_mul_pow`, and `eq_pow_succ_mul_pow_two_mul_pow_of_pow_mul_and_mul_sq`.
2. **Pseudo-core and dual pseudo-core inverses**: `StarRing.IsPseudoCoreInverseOf`, `StarRing.IsPseudoCoreInvertible`, `StarRing.pseudoCoreIndex`, `StarRing.pseudoCoreInverse`, `StarRing.IsDualPseudoCoreInverseOf`, `StarRing.IsDualPseudoCoreInvertible`, `StarRing.dualPseudoCoreIndex`, `StarRing.dualPseudoCoreInverse`, uniqueness, involution duality, and index-`1` coincidence with `StarRing.IsCoreInverseOf`.
3. **Drazin plus `{1,3}`-inverse characterization and index equality**: `StarRing.isPseudoCoreInverseOf_mul_pow_of_isDrazinInverseOf`, `StarRing.isPseudoCoreInvertible_and_index_eq_iff`, `StarRing.IsPseudoCoreInvertible.pseudoCoreIndex_eq_posDrazinIndex`, and `StarRing.IsDualPseudoCoreInvertible.dualPseudoCoreIndex_eq_posDrazinIndex`.

**Main declarations**

- `mul_pow_succ_eq_pow_of_mul_sq`, `pow_mul_pow_eq_mul_of_mul_sq`, `mul_self_eq_of_pow_mul_and_mul_sq`, `isDrazinInverseOf_pow_succ_mul_pow`, `eq_pow_succ_mul_pow_two_mul_pow_of_pow_mul_and_mul_sq`.
- `StarRing.IsPseudoCoreInverseOf`, `StarRing.IsPseudoCoreInvertible`, `StarRing.pseudoCoreIndex`, `StarRing.pseudoCoreInverse`, `StarRing.IsDualPseudoCoreInverseOf`, `StarRing.IsDualPseudoCoreInvertible`, `StarRing.dualPseudoCoreIndex`, `StarRing.dualPseudoCoreInverse`.
- `StarRing.IsPseudoCoreInverseOf.unique`, `StarRing.IsDualPseudoCoreInverseOf.unique`, `StarRing.isCoreInverseOf_iff_isPseudoCoreInverseOf_one`, `StarRing.isPseudoCoreInvertible_and_index_eq_one_iff`, `StarRing.isPseudoCoreInverseOf_mul_pow_of_isDrazinInverseOf`, `StarRing.isPseudoCoreInvertible_and_index_eq_iff`, `StarRing.IsPseudoCoreInvertible.pseudoCoreIndex_eq_posDrazinIndex`, `StarRing.IsDualPseudoCoreInvertible.dualPseudoCoreIndex_eq_posDrazinIndex`.

**Literature-linked results**

- *theorem, close match* — Coincidence of pseudo-core index with positive Drazin index, compatibility with the core inverse at index 1, Drazin–{1,3} factorization, and *-duality. (6 declarations; Baksalary & Trenkler 2009; Drazin 1958; Gao, Chen & Ke 2018)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Baksalary & Trenkler 2009](https://doi.org/10.1080/03081080902778222), *Core inverse of matrices*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Gao, Chen & Ke 2018](https://doi.org/10.2298/fil1809073g), **-DMP elements in *-semigroups and *-rings*


### EP and `⋆`-DMP Elements in Rings with Involution

`PaperLib.RingTheory.CoreInverse.StarDMP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/StarDMP.lean) · 57 public theorems · 3 definitions · 955 lines

This module develops EP (range-Hermitian) and `⋆`-DMP elements across `StarMul` monoids with zero and unital `StarRing`s, together with orthogonal and Zhuang–Chen commuting Drazin-sum formulas:

1. **Drazin helpers**: involution and power laws (`drazinInverse_star`, `drazinSpectralIdempotent_pow`), orthogonal sums (`IsDrazinInvertible.add_of_mul_eq_zero`, `drazinInverse_add_of_mul_eq_zero`), and Zhuang–Chen commuting perturbations (`isDrazinInvertible_add_iff_one_add_drazinInverse_mul`).
2. **EP elements (`StarRing.IsEP`)**: group/self-adjoint, spectral-projection, core-inverse, and `⋆`-DMP characterizations, involution/unitary invariance, and spectral annihilation.
3. **`⋆`-DMP elements (`StarRing.IsStarDMP`)**: five-way `List.TFAE` (`isStarDMP_tfae`), power/involution/unitary invariance, orthogonal sums, commuting products, Zhuang–Chen commuting sum reduction, and `2 × 2` integer matrix separation witnesses.

**Main declarations**

- `drazinInverse_star`, `drazinSpectralIdempotent_pow`, `IsDrazinInvertible.add_of_mul_eq_zero`, `drazinInverse_add_of_mul_eq_zero`, `isDrazinInvertible_add_iff_one_add_drazinInverse_mul`, `drazinInverse_one_add_drazinInverse_mul_of_commute`, `drazinInverse_add_of_commute`, `drazinSpectralIdempotent_one_add_drazinInverse_mul_of_commute`, `drazinSpectralIdempotent_add_of_commute`.
- `StarRing.IsEP`, `StarRing.isEP_iff_isGroupInvertible_and_isSelfAdjoint`, `StarRing.isEP_iff_isGroupInvertible_and_isStarProjection_drazinSpectralIdempotent`, `StarRing.isEP_iff_isCoreInvertible_and_eq`, `StarRing.isEP_iff_isStarDMP_and_isGroupInvertible`, `IsStarProjection.isEP`, `IsUnit.isEP`, `StarRing.isEP_star_iff`, `StarRing.IsEP.drazinSpectralIdempotent_mul_self`.
- `StarRing.IsStarDMP`, `StarRing.isStarDMP_tfae`, `StarRing.isStarDMP_star_iff`, `StarRing.isStarDMP_pow_iff`, `StarRingEquiv.isStarDMP_iff`, `StarRingEquiv.isEP_iff`, `StarRing.isStarDMP_unitary_conj_iff`, `StarRing.isEP_unitary_conj_iff`, `StarRing.IsStarDMP.add_of_mul_eq_zero`, `StarRing.IsStarDMP.mul_of_commute`, `StarRing.isStarDMP_add_iff_one_add_drazinInverse_mul_of_commute`, `StarRing.isGroupInvertible_and_not_isStarDMP_int_matrix`, `StarRing.isStarDMP_and_not_isEP_int_matrix`, `StarRing.isEP_int_matrix`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of *-DMP elements via Drazin invertibility and self-adjoint spectral idempotents, unitary invariance, and orthogonal/commuting sum criteria. (8 declarations; Gao, Chen & Ke 2018; Ben-Israel & Greville 2003)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Gao, Chen & Ke 2018](https://doi.org/10.2298/fil1809073g), **-DMP elements in *-semigroups and *-rings*


### Penrose `{1,3}`-, `{1,4}`-, and Moore–Penrose Inverses and Star Projections

`PaperLib.RingTheory.CoreInverse.StarPenrose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/StarPenrose.lean) · 59 public theorems · 10 definitions · 634 lines

Flags: 4 formalization caveats

This module develops `{1,3}`-inverses, `{1,4}`-inverses, and Moore–Penrose inverses across multiplicative `Star` carriers, involutive `StarMul` semigroups, `StarMul` monoids (together with the positive Drazin index `posDrazinIndex`), and unital `StarRing`s:

1. **Predicates and chosen witnesses**: `StarRing.IsOneThreeInverse`, `StarRing.IsOneThreeInvertible`, `StarRing.oneThreeInverse`, `StarRing.IsOneFourInverse`, `StarRing.IsOneFourInvertible`, `StarRing.oneFourInverse`, `StarRing.IsMoorePenroseInverse`, `StarRing.IsMoorePenroseInvertible`, and `StarRing.moorePenroseInverse`.
2. **Semigroup star projections, involution duality, and Penrose uniqueness**: projection invariance (`a * y₁ = a * y₂` and `y₁ * a = y₂ * a`), `{1,3}`–`{1,4}` involution duality, Kaplansky–Rickart self-adjoint cancellation criteria, uniqueness of the Moore–Penrose inverse, and the `{1,4}`–`{1,3}` product formula `y * a * x`.
3. **Positive Drazin index**: `posDrazinIndex` (`i(a) = max (drazinIndex a) 1` on Drazin-invertible elements), involution invariance `posDrazinIndex_star`, and group-invertibility characterization at `posDrazinIndex a = 1`.
4. **Hartwig–Chen star-projection characterizations in `StarRing`s**: uniqueness of star projections generating equal principal one-sided ideals (`eq_of_isStarProjection_of_span_right_eq`, `eq_of_isStarProjection_of_span_left_eq`) and characterization of `{1,3}`- and `{1,4}`-invertibility via unique star projections.

**Main declarations**

- `StarRing.IsOneThreeInverse`, `StarRing.IsOneThreeInvertible`, `StarRing.oneThreeInverse`, `StarRing.IsOneFourInverse`, `StarRing.IsOneFourInvertible`, `StarRing.oneFourInverse`, `StarRing.IsMoorePenroseInverse`, `StarRing.IsMoorePenroseInvertible`, `StarRing.moorePenroseInverse`.
- `StarRing.IsOneThreeInverse.isStarProjection_mul`, `StarRing.IsOneThreeInverse.mul_eq_mul`, `StarRing.IsOneFourInverse.isStarProjection_mul`, `StarRing.IsOneFourInverse.mul_eq_mul`, `StarRing.isOneFourInverse_iff_isOneThreeInverse_star`, `StarRing.isOneThreeInverse_star_iff`, `StarRing.IsMoorePenroseInverse.unique`, `StarRing.isMoorePenroseInverse_mul_of_oneFour_of_oneThree`, `StarRing.isMoorePenroseInvertible_iff_oneThree_and_oneFour`, `StarRing.isOneThreeInverse_star_of_eq_mul_star_self`, `StarRing.isOneFourInverse_star_of_eq_self_mul_star_mul`.
- `posDrazinIndex`, `IsDrazinInvertible.posDrazinIndex_eq_max_drazinIndex_one`, `posDrazinIndex_star`, `isGroupInvertible_iff_isDrazinInvertible_and_posDrazinIndex_eq_one`.
- `StarRing.eq_of_isStarProjection_of_span_right_eq`, `StarRing.eq_of_isStarProjection_of_span_left_eq`, `StarRing.isOneThreeInvertible_iff_existsUnique_isStarProjection_span_eq`, `StarRing.isOneFourInvertible_iff_existsUnique_isStarProjection_span_eq`.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of the Moore–Penrose inverse, unique star-projection characterizations of {1,3}- and {1,4}-invertibility, and positive Drazin index identities. (6 declarations; Penrose 1955; Drazin 1958; Ben-Israel & Greville 2003)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### EP Elements and Strongly EP (SEP) Elements in Rings with Involution

`PaperLib.RingTheory.CoreInverse.StronglyEP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CoreInverse/StronglyEP.lean) · 32 public theorems · 8 definitions · 705 lines

This module defines EP elements (`StarRing.IsEPElem`) and strongly EP elements (`StarRing.IsSEPElem`) in involutive monoids and `StarRing`s, proves their core/dual-core coincidence and involution invariance, establishes standard textbook characterizations due to Mosić (2018), Zhao–Wei (2022), and Zhang–Wang–Chen–Wei (2022), and supplies explicit 2 × 2 matrix separation and sharpness witnesses.

**Main declarations**

- `StarRing.IsEPElem`, `StarRing.isEPElem_def`, `StarRing.isEPElem_iff`, `StarRing.IsEPElem.isCoreInvertible`, `StarRing.IsEPElem.coreInverse_eq_moorePenroseInverse`, `StarRing.IsEPElem.dualCoreInverse_eq_moorePenroseInverse`, `StarRing.isEPElem_star_iff`.
- `StarRing.IsSEPElem`, `StarRing.isSEPElem_def`, `StarRing.isSEPElem_iff`, `StarRing.isSEPElem_iff_isEPElem_and_isPartialIsometry`, `StarRing.isSEPElem_star_iff`.
- `StarRing.isEPElem_iff_isStarProjection_drazinInverse_mul` (Mosić Theorem 1.1.3), `StarRing.isEPElem_iff_drazinInverse_eq_drazinInverse_mul_moorePenroseInverse` (Mosić Theorem 1.2.1), `StarRing.isEPElem_iff_eq_moorePenroseInverse_mul_sq`, `StarRing.moorePenroseInverse_mul_eq_of_sq_mul_eq` (Zhao–Wei Lemma 2.11), `StarRing.isPartialIsometry_of_star_mul_moorePenroseInverse_eq` (Zhao–Wei Corollary 2.10), `StarRing.isSEPElem_iff_moorePenroseInverse_eq_star_mul_moorePenroseInverse_mul` (Mosić Theorem 1.5.3), `StarRing.isSEPElem_iff_mul_star_drazinInverse_mul_moorePenroseInverse_eq` (Zhang–Wang–Chen–Wei Theorem 2.3).
- Matrix separation and sharpness witnesses: `StarRing.isSEPElem_projMatQ`, `StarRing.isEPElem_not_isSEPElem_twoProjMatQ`, `StarRing.isPartialIsometry_not_isGroupInvertible_nilpPiMatZ`, `StarRing.isPartialIsometry_and_isGroupInvertible_not_isEPElem_piNotEpMatQ`, `StarRing.isGroupInvertible_and_isMoorePenrose_neither_ep_nor_pi`, `StarRing.isMoorePenroseInvertible_zmod5NilpMat_not_isPartialIsometry`.

**Literature-linked results**

- *theorem, exact match* — Characterization of strongly EP elements as EP partial isometries, involution invariance, and equational criteria in terms of a^#, a†, and a*. (7 declarations; Zhao & Wei 2020; Ben-Israel & Greville 2003)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Zhao & Wei 2020](https://doi.org/10.1142/s0219498822500888), *Strongly EP elements in rings with involution*


