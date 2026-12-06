# Hom Lie

Area `PaperLib.Algebra.HomLie` of DeepMind's PaperLib: 9 modules, 479 public theorems, 157 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | Hom-Lie Algebras, Morphisms, Equivalences, and Canonical Constructions |
| `CentralExtension` | 73 | Central Extensions and Second Cohomology of Hom-Lie Algebras |
| `Derivation` | 52 | Alpha-k Derivations and First Cohomology of Hom-Lie Algebras |
| `GenDerivation` | 18 | Generalized Derivations, Quasi-Centroids, and Centroids of Hom-Lie Algebras |
| `Nilpotent` | 45 | Lower Central Series and Nilpotent Hom-Lie Algebras |
| `Quotient` | 16 | Quotient Hom-Lie Algebras and Isomorphism Theorems |
| `Representation` | 49 | Representations and Graded Modules of Hom-Lie Algebras |
| `Solvable` | 49 | Derived Series and Solvable Hom-Lie Algebras |
| `Subalgebra` | 90 | Hom-Lie Subalgebras, Ideals, and Bracket Submodules |

### Hom-Lie Algebras, Morphisms, Equivalences, and Canonical Constructions

`PaperLib.Algebra.HomLie.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Basic.lean) · 87 public theorems · 35 definitions · 1,224 lines

Foundational theory of Hom-Lie algebras over an arbitrary commutative ring `R`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), including multiplicativity, alternativity, regularity, abelian Hom-Lie algebras, morphisms and equivalences, Lie-algebra untwisted and Yau-twisted Hom-Lie algebras, zero-twist skew-symmetric algebras, and binary and indexed direct products.

**Main definitions**

- `PaperLib.HomLieAlgebra`: an `R`-module equipped with an `R`-linear twisting endomorphism `twist` and a skew-symmetric `R`-bilinear bracket satisfying the Hom-Jacobi identity.
- `PaperLib.HomLieAlgebra.IsMultiplicative`, `PaperLib.HomLieAlgebra.IsAlternating`, `PaperLib.HomLieAlgebra.IsRegular`, `PaperLib.HomLieAlgebra.IsAbelian`: structural typeclasses for multiplicative, alternating (`[x, x] = 0`), regular (`twist` bijective), and abelian Hom-Lie algebras.
- `PaperLib.HomLieAlgebra.toHomAlgebra`, `PaperLib.HomLieAlgebra.toAlternatingMap`, `PaperLib.HomLieAlgebra.IsRegular.twistEquiv`: embedding into multiplicative `HomAlgebra`, `2`-variable alternating map view, and linear automorphism bundled from regularity.
- `PaperLib.HomLieAlgebra.ofAlternating`, `PaperLib.HomLieAlgebra.ofLieAlgebra`, `PaperLib.HomLieAlgebra.ofLieAlgebraTwist`, `PaperLib.HomLieAlgebra.yauTwist`, `PaperLib.HomLieAlgebra.ofZeroTwist`, `PaperLib.HomLieAlgebra.abelian`, `PaperLib.HomLieAlgebra.zero`, `PaperLib.HomLieAlgebra.prod`, `PaperLib.HomLieAlgebra.pi`: canonical Hom-Lie algebra constructions.
- `PaperLib.HomLieHom`, `PaperLib.HomLieEquiv`: bundled Hom-Lie algebra morphisms and equivalences, embedding into `HomAlgebraHom`, product projections and injections (`PaperLib.HomLieHom.fst`, `PaperLib.HomLieHom.snd`, `PaperLib.HomLieHom.inl`, `PaperLib.HomLieHom.inr`), and equivalence transfer theorems.

**Main results**

- `PaperLib.HomLieAlgebra.bracket_skew`, `PaperLib.HomLieAlgebra.bracket_add_symm`, `PaperLib.HomLieAlgebra.bracket_self`, `PaperLib.HomLieAlgebra.hom_jacobi`, `PaperLib.HomLieAlgebra.hom_jacobi_right`: skew-symmetry, alternativity when `2` is invertible, and left/right Hom-Jacobi identities.
- `PaperLib.HomLieAlgebra.IsMultiplicative.map_twistPow_bracket`: `α^n [x, y] = [α^n x, α^n y]` for all `n : ℕ`.
- `PaperLib.HomLieAlgebra.yauTwist`: Yau twisting of an arbitrary Hom-Lie algebra along a commuting bracket-preserving linear endomorphism.
- `PaperLib.HomLieEquiv.isMultiplicative_iff`, `PaperLib.HomLieEquiv.isAlternating_iff`, `PaperLib.HomLieEquiv.isRegular_iff`, `PaperLib.HomLieEquiv.isAbelian_iff`: transfer of structural properties along Hom-Lie equivalences.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Jin & Li 2008](https://doi.org/10.1016/j.jalgebra.2007.12.005), *Hom-Lie algebra structures on semi-simple Lie algebras*; [Yau 2009](https://doi.org/10.5802/jolt.560), *Hom-Algebras and Homology*


### Central Extensions and Second Cohomology of Hom-Lie Algebras

`PaperLib.Algebra.HomLie.CentralExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/CentralExtension.lean) · 73 public theorems · 18 definitions · 983 lines

Theory of the center, short exact sequences (extensions), central extensions, equivalence of extensions, scalar `2`-cocycles, `2`-coboundaries, second cohomology `H²(H, R)`, and `1`-dimensional central extensions `L × R` of Hom-Lie algebras over an arbitrary commutative ring `R`.

**Main declarations**

- `HomLieAlgebra.center`, `HomLieAlgebra.mem_center_iff`, `HomLieAlgebra.centerIdeal`: the center of a Hom-Lie algebra as an `R`-submodule (and as a Hom-Lie ideal when `H` is multiplicative with surjective twisting map).
- `HomLieExtension`, `HomLieExtension.IsCentral`, `HomLieExtension.IsEquivalent`, `HomLieExtension.isEquivalent_equivalence`, `HomLieExtension.trivial`: short exact sequences of Hom-Lie algebras, centrality, equivalence of extensions, and trivial product extensions.
- `HomLieAlgebra.IsTwoCocycle`, `HomLieAlgebra.twoCocycles`, `HomLieAlgebra.coboundaryTwoCocycle`, `HomLieAlgebra.coboundaryHom`, `HomLieAlgebra.twoCoboundaries`, `HomLieAlgebra.SecondCohomology`, `HomLieAlgebra.SecondCohomology.mk`: scalar `2`-cocycles, `2`-coboundaries, and second cohomology `H²(H, R)` with trivial coefficients.
- `HomLieAlgebra.centralExtTwist`, `HomLieAlgebra.centralExtBracket`, `HomLieAlgebra.centralExt_axioms_iff_isTwoCocycle`, `HomLieAlgebra.centralExt`, `HomLieAlgebra.isMultiplicative_centralExt_iff`, `HomLieAlgebra.centralExtension`, `HomLieAlgebra.centralExtension_isCentral`, `HomLieAlgebra.centralExtension_isEquivalent_of_sub_mem`, `HomLieAlgebra.centralExtension_isEquivalent_iff`, `HomLieAlgebra.centralExtension_splits_iff`: the `1`-dimensional central extension on `L × R` induced by a `2`-cocycle and its exact equivalence classification via twist-invariant coboundaries.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.02.032), *Quasi-hom-Lie algebras, central extensions and 2-cocycle-like identities*; [Sigurdsson & Silvestrov 2008](https://doi.org/10.1007/978-3-540-85332-9_21), *Lie Color and Hom-Lie Algebras of Witt Type and Their Central Extensions*


### Alpha-k Derivations and First Cohomology of Hom-Lie Algebras

`PaperLib.Algebra.HomLie.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Derivation.lean) · 52 public theorems · 17 definitions · 820 lines

Foundational theory of $\alpha^k$-derivations, inner $\alpha^k$-derivations, first cohomology $H^1(H, M)$, the commutator Lie algebra of derivations, and homogeneous decomposition of graded derivations for Hom-Lie algebras over an arbitrary commutative ring `R`:

- `HomLieDerivation M k`: an `R`-linear map `D : L →ₗ[R] V` commuting with twists `D (H.twist x) = M.twist (D x)` and satisfying `D [x, y] = M.act (H.twistPow k x) (D y) - M.act (H.twistPow k y) (D x)`.
- `HomLieDerivation.IsInner`, `HomLieDerivation.innerSubmodule`, `HomLieDerivation.FirstCohomology`: inner $\alpha^k$-derivations form a submodule $\mathrm{Inn}_{\alpha^k}(H, M) \le \mathrm{Der}_{\alpha^k}(H, M)$, and $H^1(H, M) = \mathrm{Der}_{\alpha^0}(H, M) / \mathrm{Inn}_{\alpha^0}(H, M)$.
- `HomLieDerivation.commutator`, `HomLieDerivation.totalLieSubalgebra`: `[D₁, D₂]` maps $\mathrm{Der}_{\alpha^k}(H, H) \times \mathrm{Der}_{\alpha^l}(H, H)$ into $\mathrm{Der}_{\alpha^{k+l}}(H, H)$ for any Hom-Lie algebra `H` (without multiplicativity), so $\sum_{k \ge 0} \mathrm{Der}_{\alpha^k}(H, H)$ is a Lie subalgebra of `Module.End R L`.
- `HomLieDerivation.HasDegree`, `HomLieDerivation.degreeSubmodule`, `HomLieDerivation.degComponent`, `HomLieDerivation.finsum_degComponent_eq`: for an abelian group `G`, every $\alpha^k$-derivation between `G`-graded `H` and `M` decomposes pointwise as a finite sum of homogeneous $\alpha^k$-derivations of degrees `g : G`.

**Main declarations**

- `HomLieDerivation`, `HomLieDerivation.toLinearMapHom`, `HomLieDerivation.toEnd`
- `HomLieDerivation.IsInner`, `HomLieDerivation.innerSubmodule`, `HomLieDerivation.FirstCohomology`, `HomLieDerivation.firstCohomologyMap`
- `HomLieDerivation.commutator`, `HomLieDerivation.zeroLieSubalgebra`, `HomLieDerivation.totalLieSubalgebra`
- `HomLieDerivation.HasDegree`, `HomLieDerivation.degreeSubmodule`, `HomLieDerivation.degComponent`, `HomLieDerivation.degComponent_hasDegree`, `HomLieDerivation.degComponent_support_finite`, `HomLieDerivation.finsum_degComponent_eq`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Ammar, Ejbehi & Makhlouf 2011](https://doi.org/10.5802/jolt.650), *Cohomology and Deformations of Hom-algebras*


### Generalized Derivations, Quasi-Centroids, and Centroids of Hom-Lie Algebras

`PaperLib.Algebra.HomLie.GenDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/GenDerivation.lean) · 18 public theorems · 9 definitions · 291 lines

This module defines generalized derivation triples `(d, d', d'')` (`HomLieAlgebra.IsGenDerivTriple`), generalized derivations (`HomLieAlgebra.IsGenDerivation`), `α`-derivations (`HomLieAlgebra.IsAlphaDerivation`), quasi-centroids (`HomLieAlgebra.IsQuasiCentroid`), and centroids (`HomLieAlgebra.IsCentroid`) of a Hom-Lie algebra `H = (L, [-,-], α)` over an arbitrary commutative ring `R`, together with their `R`-submodule structures and inclusions, under standard Lean axioms.

**Main declarations**

- `HomLieAlgebra.IsGenDerivTriple`, `HomLieAlgebra.genDerivTripleSubmodule`: triples `(d, d', d'')` commuting with `H.twist` and satisfying `[d a, α b] + [α a, d' b] = d'' [a, b]`.
- `HomLieAlgebra.IsGenDerivation`: predicate `∃ d' d'', H.IsGenDerivTriple d d' d''`.
- `HomLieAlgebra.IsAlphaDerivation`, `HomLieAlgebra.alphaDerivationSubmodule`, `HomLieAlgebra.isAlphaDerivation_iff_genDerivTriple`: `α`-derivations `(d, d, d)`.
- `HomLieAlgebra.IsQuasiCentroid`, `HomLieAlgebra.quasiCentroidSubmodule`, `HomLieAlgebra.isQuasiCentroid_iff_diag`: quasi-centroids `(κ, -κ, 0)` and equivalence with diagonal vanishing `[α a, κ a] = 0` when `2` is invertible.
- `HomLieAlgebra.IsCentroid`, `HomLieAlgebra.centroidSubmodule`, `HomLieAlgebra.centroid_le_quasiCentroid`: centroids `(0, κ, κ)` and the inclusion `C(H) ≤ QC(H)`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Leger & Luks 2000](https://doi.org/10.1006/jabr.1999.8250), *Generalized Derivations of Lie Algebras*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*


### Lower Central Series and Nilpotent Hom-Lie Algebras

`PaperLib.Algebra.HomLie.Nilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Nilpotent.lean) · 45 public theorems · 10 definitions · 674 lines

Theory of the lower central series, nilpotency, nilpotency class, and central series for multiplicative Hom-Lie algebras over an arbitrary commutative ring `R`.

**Main declarations**

- `HomLieIdeal.bracketTop`: the Hom-Lie ideal `[L, I]` for a Hom-Lie ideal `I` in a multiplicative Hom-Lie algebra.
- `HomLieAlgebra.lowerCentralSeries`: the lower central series `L^i` of a multiplicative Hom-Lie algebra, satisfying `L^(i) ≤ L^i` and `L^{i+1} ≤ L^i`.
- `HomLieAlgebra.IsNilpotent`, `HomLieAlgebra.IsNilpotentOfClass`, `HomLieAlgebra.IsNilpotentOfClassLe`: nilpotency and exact/bounded nilpotency class.
- `HomLieAlgebra.DescendingSeries.IsCentral`, `HomLieAlgebra.IsCentralSeries`: finite and infinite central series, minimality of `lowerCentralSeries`, and central-series characterization of nilpotency.
- `HomLieAlgebra.lowerCentralSeries_map`, `HomLieEquiv.isNilpotentOfClass_iff`, `HomLieAlgebra.IsNilpotentOfClassLe.subalgebra`, `HomLieAlgebra.IsNilpotentOfClassLe.quotient`, `HomLieAlgebra.lowerCentralSeries_prod`, `HomLieAlgebra.isNilpotentOfClass_prod`, `HomLieAlgebra.IsNilpotent.isSolvable`: functoriality, subalgebras, quotients, direct products (exact class `max k m`), and nilpotency implies solvability.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Yau 2008](https://doi.org/10.4303/jglta/s070209), *Enveloping algebra of Hom-Lie algebras*


### Quotient Hom-Lie Algebras and Isomorphism Theorems

`PaperLib.Algebra.HomLie.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Quotient.lean) · 16 public theorems · 11 definitions · 434 lines

Quotient Hom-Lie algebras `L ⧸ I` by a `HomLieIdeal I`, the canonical quotient morphism `mkQ`, the universal property `liftQ`, functoriality `mapQ`, the first isomorphism theorem `quotKerEquivRange`, quotient equivalences for products and trivial ideals, and the bridge to Mathlib's `LieSubmodule.Quotient`.

**Main declarations**

- `HomLieIdeal.Quotient.homLieAlgebra`: the quotient Hom-Lie algebra structure on `L ⧸ I.toSubmodule`.
- `HomLieIdeal.mkQ`, `HomLieIdeal.liftQ`, `HomLieIdeal.mapQ`: quotient morphism, universal property, and induced maps between quotients.
- `HomLieHom.quotKerEquivRange`, `HomLieHom.quotKerEquivOfSurjective`: first isomorphism theorem for Hom-Lie algebras.
- `HomLieIdeal.prodQuotientEquiv`, `HomLieIdeal.quotBotEquiv`, `HomLieIdeal.quotEquivOfEq`, `HomLieIdeal.quotientLieEquiv`: quotient isomorphism for products, quotient by `⊥`, and bridge to `L ⧸ I.toLieIdeal`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*


### Representations and Graded Modules of Hom-Lie Algebras

`PaperLib.Algebra.HomLie.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Representation.lean) · 49 public theorems · 19 definitions · 611 lines

Foundational representation theory of Hom-Lie algebras over an arbitrary commutative ring `R`, extending `PaperLib.Algebra.HomLie.Basic` and `PaperLib.Algebra.HomLie.Subalgebra`:

- `HomLieModule H V`: a representation `(V, ρ, β)` of a Hom-Lie algebra `H = (L, [·, ·], α)`, extending `HomModule R V` with an `R`-bilinear action `act : L →ₗ[R] V →ₗ[R] V` satisfying `act [x, y] (β v) = act (α x) (act y v) - act (α y) (act x v)`.
- Canonical constructions: the adjoint representation `HomLieModule.adjoint H`, trivial modules `HomLieModule.trivial H M`, restriction along a Hom-Lie morphism `HomLieModule.comap`, restriction to a Hom-Lie subalgebra `HomLieModule.restrictSubalgebra`, and invariant submodules `HomLieModule.submodule`.
- `HomLieModuleHom`, `HomLieModuleEquiv`: morphisms and equivalences of Hom-`H`-modules, with `R`-module structure on `HomLieModuleHom M₁ M₂`.
- `HomLieAlgebra.IsGraded`, `HomLieModule.IsGraded`: `G`-graded Hom-Lie algebras and `G`-graded Hom-`H`-modules (preserving grading under both `twist` and bracket/action), with extraction of the degree-`0` Hom-Lie subalgebra and degree-`g` Hom-`L₀`-module structures.

**Main declarations**

- `HomLieModule`, `HomLieModule.adjoint`, `HomLieModule.trivial`, `HomLieModule.comap`, `HomLieModule.restrictSubalgebra`, `HomLieModule.submodule`, `HomLieModule.restrictSubalgebraSubmodule`
- `HomLieModuleHom`, `HomLieModuleEquiv`
- `HomLieAlgebra.IsGraded`, `HomLieAlgebra.IsGraded.zeroSubalgebra`, `HomLieModule.IsGraded`, `HomLieModule.IsGraded.componentModule`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Ammar, Ejbehi & Makhlouf 2011](https://doi.org/10.5802/jolt.650), *Cohomology and Deformations of Hom-algebras*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Yau 2008](https://doi.org/10.4303/jglta/s070209), *Enveloping algebra of Hom-Lie algebras*


### Derived Series and Solvable Hom-Lie Algebras

`PaperLib.Algebra.HomLie.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Solvable.lean) · 49 public theorems · 11 definitions · 700 lines

Theory of the derived series, solvability, solvability class, and solvable series for multiplicative Hom-Lie algebras over an arbitrary commutative ring `R`.

**Main declarations**

- `HomLieSubalgebra.derived`, `HomLieSubalgebra.derivedIdeal`: the commutator subalgebra `[S, S]` of a Hom-Lie subalgebra `S`, which is a Hom-Lie ideal of `S`.
- `HomLieAlgebra.derivedSeries`: the derived series `L^(i)` of a multiplicative Hom-Lie algebra.
- `HomLieAlgebra.IsSolvable`, `HomLieAlgebra.IsSolvableOfClass`, `HomLieAlgebra.IsSolvableOfClassLe`: solvability and exact/bounded solvability class.
- `HomLieAlgebra.DescendingSeries`, `HomLieAlgebra.DescendingSeries.IsSolvable`: finite descending chains and solvable series (`L_{i+1}` ideal in `L_i` with `L_i ⧸ L_{i+1}` abelian).
- `HomLieAlgebra.abelian_quotient_iff_bracketSubmodule_le`, `HomLieAlgebra.isSolvableOfClassLe_iff_exists_solvableSeries`, `HomLieAlgebra.isSolvableOfClass_one_iff_isAbelian`: characterization of solvable series and minimality of the derived series.
- `HomLieAlgebra.derivedSeries_map`, `HomLieEquiv.isSolvableOfClass_iff`, `HomLieAlgebra.IsSolvableOfClassLe.subalgebra`, `HomLieAlgebra.IsSolvableOfClassLe.quotient`, `HomLieAlgebra.isSolvableOfClassLe_add_of_ideal`, `HomLieAlgebra.derivedSeries_prod`, `HomLieAlgebra.isSolvableOfClassLe_prod_max`: functoriality, closure under subalgebras, quotients, extensions, and direct products.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Yau 2008](https://doi.org/10.4303/jglta/s070209), *Enveloping algebra of Hom-Lie algebras*


### Hom-Lie Subalgebras, Ideals, and Bracket Submodules

`PaperLib.Algebra.HomLie.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomLie/Subalgebra.lean) · 90 public theorems · 27 definitions · 1,165 lines

Substructures and bracket operations for Hom-Lie algebras over an arbitrary commutative ring `R`, including `HomLieSubalgebra`, `HomLieIdeal`, complete lattice structures, pushforward and pullback along `HomLieHom`, kernels, products, bracket submodules `[U, V]`, the theorem that `[H, K]` is a Hom-Lie subalgebra and an ideal of both `H` and `K` (and of `L` when `twist` is surjective), and bridges to Mathlib's `LieSubalgebra` and `LieIdeal`.

**Main declarations**

- `HomLieSubalgebra`: `R`-submodules closed under `twist` and `bracket`, with `CompleteLattice`, induced `HomLieAlgebra`, `HomLieSubalgebra.incl`, `HomLieSubalgebra.map`, `HomLieSubalgebra.comap`, and `HomLieHom.range`.
- `HomLieIdeal`: `R`-submodules closed under `twist` and ambient brackets, with `CompleteLattice`, `HomLieIdeal.toHomLieSubalgebra`, `HomLieIdeal.incl`, `HomLieIdeal.idealSpan`, `HomLieIdeal.map`, `HomLieIdeal.comap`, `HomLieHom.ker`, and `HomLieIdeal.prod`.
- `HomLieAlgebra.bracketSubmodule`: the `R`-submodule `[U, V]` spanned by brackets of `U` and `V`.
- `HomLieAlgebra.bracketSubalgebra`, `HomLieAlgebra.bracketIdealLeft`, `HomLieAlgebra.bracketIdealRight`, `HomLieAlgebra.bracketIdeal`: `[H, K]` for Hom-Lie ideals `H, K` of a multiplicative Hom-Lie algebra as a subalgebra of `L`, an ideal of `H` and of `K`, and an ideal of `L` when `H.twist` is surjective.
- `LieSubalgebra.toHomLieSubalgebra`, `LieIdeal.toHomLieIdeal`, `HomLieIdeal.toLieIdeal`: bridges with `Mathlib.Algebra.Lie`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*


