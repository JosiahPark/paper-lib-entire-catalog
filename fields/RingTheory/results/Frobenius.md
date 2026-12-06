# Frobenius

Area `PaperLib.RingTheory.Frobenius` of DeepMind's PaperLib: 32 modules, 1,031 public theorems, 197 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Arithmetic` | 57 | Arithmetic Frobenius Elements, Inertia Cosets, and Tower Compatibility |
| `BracketPower/Basic` | 44 | Frobenius Bracket Powers, Frobenius Closure, and Flat Frobenius Commutation |
| `BracketPower/TightClosure` | 29 | Minimal-Prime Multipliers and Hochster–Huneke Tight Closure |
| `BracketPower/Witnesses` | 16 | Separation Witnesses for Frobenius Closure and Tight Closure |
| `CartierJumpingFoundation` | 19 | Scheme-Level Discreteness, Rationality, and Mod-$p$ Threshold Limits |
| `CartierJumpingFoundation/CartierModuleDCC` | 2 | DCC up to Nilpotence for Finitely Generated Cartier Modules |
| `CartierJumpingFoundation/CartierModuleReduction` | 35 | Cartier Actions, Generic Cartier Frames, and Reduction to Integral Domains |
| `CartierJumpingFoundation/CartierOperator` | 60 | Cartier Operators, Cartier Frames, Cartier Subalgebras, and Polynomial Trace Duality |
| `CartierJumpingFoundation/DiagonalThreshold` | 7 | $F$-Pure Thresholds of Diagonal and Deformed Plane Hypersurfaces |
| `CartierJumpingFoundation/GaugeBounded` | 26 | Skoda's Theorem, Frobenius Gauges, and Discreteness and Rationality of $F$-Jumping Numbers |
| `CartierJumpingFoundation/HypersurfaceDiscreteness` | 1 | Discreteness of $F$-Jumping Numbers of Hypersurfaces on General $F$-Finite Regular Rings |
| `CartierJumpingFoundation/SmoothOriginThreshold` | 15 | Smooth-Locus Thresholds, Socle Criterion, and Monomial $F$-Pure Thresholds |
| `FJumpingNumbersFdn/FrobeniusRootIdeals` | 29 | F-Finite Regular Rings and Frobenius Root Ideals |
| `FThreshold` | 53 | Frobenius Thresholds, Differential-Operator Invariance, and Root Congruences |
| `Fedder` | 27 | Cartier Trace–Colon Duality, Fedder's Criterion, and Coordinate-Axes Colength |
| `HilbertKunz/Basic` | 72 | Hilbert–Kunz Multiplicity, Frobenius Splitting Ideals, and $F$-Signature |
| `HilbertKunz/FacetCone` | 19 | Real Cones, Hilbert–Kunz Polytopes, and Primitive Facet Presentations |
| `HilbertKunz/FlatBaseChange` | 29 | Flat Local Base Change and Polynomial Invariance for Hilbert–Kunz Multiplicity and $F$-Signature |
| `HilbertKunz/LatticeCount` | 59 | Gauss–Dirichlet Lattice-Point Counting and Null-Frontier Polyhedral Utilities |
| `HilbertKunz/Localization` | 39 | Localization of Hilbert–Kunz Multiplicity, $F$-Signature, and Strong $F$-Regularity |
| `HilbertKunz/MonoidAlgebra` | 39 | Hilbert–Kunz Multiplicity and $F$-Signature of Affine Monoid Algebras |
| `Kunz/Basic` | 5 | Lech's Colength Formula and Herzog–Peskine–Szpiro Syzygy Vanishing |
| `Kunz/Regularity` | 15 | Kunz's Regularity Theorem and Non-Regular Witnesses |
| `Perfect/BaseChange` | 15 | Base-Change Stability of $p$-Radical Maps and Étale Perfection Isomorphism |
| `Perfect/Etale` | 43 | Infinitesimal Rigidity, Formal Étaleness, and Étale Permanence of Perfect Rings |
| `Perfect/Permanence` | 50 | Categorical Permanence, Zariski Locality, and Inverse-Limit Perfection |
| `Perfect/RadicalIdeal` | 41 | Radical Ideals, Frobenius-Root Lattice Calculus, and Noetherian Perfect Rings |
| `Purity` | 63 | Frobenius Pushforwards, $F$-Purity, Cyclic $F$-Purity, and Permanence |
| `RootClosed` | 32 | Frobenius Root-Closed Ring Homomorphisms and Splitting Descent |
| `TestIdeal` | 38 | Frobenius Roots, Generalized Test Ideals, and $F$-Jumping Numbers |
| `TestIdealDiscreteness` | 19 | Discreteness, Rationality, and Explicit Formulas for $F$-Jumping Numbers and $F$-Pure Thresholds |
| `TestIdealScheme` | 33 | $F$-Pure Thresholds, Finite-Field Base Change, and Scheme-Level Test Ideals |

### Arithmetic Frobenius Elements, Inertia Cosets, and Tower Compatibility

`PaperLib.RingTheory.Frobenius.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Arithmetic.lean) · 57 public theorems · 9 definitions · 824 lines

This module develops the ring-theoretic API of arithmetic Frobenius endomorphisms `AlgHom.IsArithFrobAt` and monoid/group Frobenius elements `IsArithFrobAt` at an ideal $Q \subseteq S$ of a commutative $R$-algebra $S$, extending `Mathlib.RingTheory.Frobenius`, `TauCeti.RingTheory.Frobenius`, and `TauCeti.RingTheory.Frobenius.PowerResidue`.

**Main declarations**

- `Ideal.arithFrobSet`, `AlgHom.isArithFrobAt_top`, `isArithFrobAt_top`, `Ideal.arithFrobSet_top`: the arithmetic Frobenius locus $\mathrm{Frob}_R(M, Q) \subseteq M$ and its unit-ideal boundary.
- `AlgHom.IsArithFrobAt.mk_pow_apply`, `AlgHom.IsArithFrobAt.pow_sub_pow_mem`, `AlgHom.isArithFrobAt_id_iff`, `isArithFrobAt_one_iff`, `AlgHom.tfae_isArithFrobAt_id`, `AlgHom.isArithFrobAt_id_iff_card_eq`, `AlgHom.isArithFrobAt_id_iff_bijective_quotientMap`, `isArithFrobAt_one_iff_card_eq`, `isArithFrobAt_one_iff_bijective_quotientMap`: iterate congruences $\varphi^n(x) \equiv x^{q^n} \pmod{Q}$ and identity Frobenius characterizations.
- `IsArithFrobAt.mul_of_mem_inertia_left`, `IsArithFrobAt.iff_mul_inv_mem_inertia`, `IsArithFrobAt.inertiaLeftCosetEquiv`, `IsArithFrobAt.iff_inv_mul_mem_inertia_of_mem_stabilizer`, `IsArithFrobAt.inertiaRightCosetEquivOfMemStabilizer`, `IsArithFrobAt.iff_inv_mul_mem_inertia`, `IsArithFrobAt.inertiaRightCosetEquiv`, `IsArithFrobAt.pow_mem_inertia_iff`, `isArithFrobAt_conj_iff`, `Ideal.arithFrobSetConjEquiv`: left/right inertia coset torsor bijections, iterate inertia criterion, and conjugation equivariance.
- `AlgHom.IsArithFrobAt.of_card_eq_pow`, `AlgHom.IsArithFrobAt.of_restrictScalars_eq_pow`, `IsArithFrobAt.of_card_eq_pow`, `IsArithFrobAt.pow_of_card_eq_pow`, `AlgHom.IsArithFrobAt.iff_eq_of_isUnramifiedAt`, `IsArithFrobAt.iff_eq_of_isUnramifiedAt`, `AlgHom.IsArithFrobAt.of_intertwine_under`, `IsArithFrobAt.quotientGroup_mk_fixedPoints_under`, `AlgHom.isArithFrobAt_inf_iff`, `isArithFrobAt_inf_iff`: tower base-extension power laws, unramified uniqueness, invariant subalgebra descent, and ideal intersections.
- `GaussianInt.starAlgHom`, `GaussianInt.starAlgEquiv`, `GaussianInt.idealThree`, `GaussianInt.instIsPrimeIdealThree`, `GaussianInt.isArithFrobAt_starAlgHom_idealThree`, `GaussianInt.not_isArithFrobAt_id_idealThree`, `GaussianInt.idealTwoAddI`, `GaussianInt.instIsPrimeIdealTwoAddI`, `GaussianInt.isArithFrobAt_id_idealTwoAddI`, `GaussianInt.not_isArithFrobAt_starAlgHom_idealTwoAddI`: Gaussian integer witnesses at inert and split primes.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Serre 1968, *Corps locaux*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Frobenius Bracket Powers, Frobenius Closure, and Flat Frobenius Commutation

`PaperLib.RingTheory.Frobenius.BracketPower.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/BracketPower/Basic.lean) · 44 public theorems · 4 definitions · 377 lines

Let `R` be a commutative semiring or ring of exponential characteristic `p`. Extending `I : Ideal R` along `iterateFrobenius R p e` (`x ↦ x ^ p ^ e`) produces the `e`-th *Frobenius bracket power* `I.frobeniusBracketPow p e` (`I^[p^e]`), contracting back gives `I.frobeniusContraction p e`, and taking the directed supremum over `e : ℕ` yields the *Frobenius closure* `I.frobeniusClosure p` (`I^F`) and `I.IsFrobeniusClosed p`.

**Main declarations**

- `Ideal.frobeniusBracketPow`, `Ideal.frobeniusContraction`, `Ideal.frobeniusClosure`, `Ideal.IsFrobeniusClosed`.
- `Ideal.frobeniusBracketPow_frobeniusBracketPow`, `Ideal.frobeniusBracketPow_span`, `Ideal.pow_le_frobeniusBracketPow_span_finset`, `Ideal.exists_pow_le_frobeniusBracketPow`, `Ideal.radical_frobeniusBracketPow`.
- `Ideal.frobeniusClosure_frobeniusClosure`, `Ideal.forall_isFrobeniusClosed_iff`, `RingHom.faithfullyFlat_iterateFrobenius_iff_flat`, `Ideal.inf_frobeniusBracketPow_of_flat`, `Ideal.colon_frobeniusBracketPow_of_flat`, `Ideal.isFrobeniusClosed_of_flat`, `Ideal.frobeniusClosure_eq_self_of_flat`.

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*; [Kunz 1969](https://doi.org/10.2307/2373351), *Characterizations of Regular Local Rings of Characteristic p*


### Minimal-Prime Multipliers and Hochster–Huneke Tight Closure

`PaperLib.RingTheory.Frobenius.BracketPower.TightClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/BracketPower/TightClosure.lean) · 29 public theorems · 3 definitions · 568 lines

Over a commutative ring `R`, elements outside all minimal primes form the multiplicative submonoid `Ring.minimalPrimeCompl R` (`R^∘`). In exponential characteristic `p`, uniform multipliers in `R^∘` define the Hochster–Huneke *tight closure* `I.tightClosure p` (`I^*`) and `I.IsTightlyClosed p`.

**Main declarations**

- `Ring.minimalPrimeCompl`, `Ring.zero_notMem_minimalPrimeCompl`, `Ring.mem_minimalPrimeCompl_iff_ne_zero`.
- `Ideal.tightClosure`, `Ideal.IsTightlyClosed`, `Ideal.frobeniusClosure_le_tightClosure`, `Ideal.le_tightClosure`, `Ideal.tightClosure_tightClosure_of_fg`, `Ideal.tightClosure_tightClosure`, `Ideal.IsTightlyClosed.colon`.
- `Ideal.bot_tightClosure`, `Ideal.Quotient.instCharPOfIsPrime`, `Ideal.IsPrime.isTightlyClosed`, `Ideal.tightClosure_le_radical`, `Ideal.radical_tightClosure`, `Ideal.IsRadical.isTightlyClosed`, `Ideal.mem_tightClosure_iff_forall_minimalPrimes`, `Ideal.isTightlyClosed_of_flat_frobenius`, `Ideal.isTightlyClosed_span_singleton_of_isIntegrallyClosed`, `IsRegularRing.isTightlyClosed`.

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*


### Separation Witnesses for Frobenius Closure and Tight Closure

`PaperLib.RingTheory.Frobenius.BracketPower.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/BracketPower/Witnesses.lean) · 16 public theorems · 15 definitions · 576 lines

This module constructs `[Nontrivial]` separation witnesses for the chain `I ≤ I^F ≤ I^*` in prime characteristic:

- On the plane cusp subalgebra `(ZMod p)[X^2, X^3] ⊆ (ZMod p)[X]` for every prime `p`, `X^3` lies in the Frobenius closure of `(X^2)` but not in `(X^2)`, yielding `I < I^F`.
- On the Fermat cubic domain `(ZMod 7)[X_0, X_1, X_2] / (X_0^3 + X_1^3 - X_2^3)`, `X_2^2` lies in the tight closure of `J = (X_0, X_1)` but not in its Frobenius closure, yielding `J^F < J^*`.

**Main declarations**

- `Ring.planeCuspSubalgebra`, `Ring.planeCuspSq`, `Ring.planeCuspCube`, `Ring.instNontrivialPlaneCuspSubalgebra`, `Ring.planeCuspCube_notMem_span_sq`, `Ring.planeCuspCube_mem_frobeniusClosure_span_sq`, `Ring.planeCuspIdeal_lt_frobeniusClosure`, `Ring.not_isFrobeniusClosed_planeCuspIdeal`.
- `Ring.fermatCubicSevenPoly`, `Ring.FermatCubicSeven`, `Ring.fermatCubicSevenVar`, `Ring.fermatCubicSevenIdeal`, `Ring.fermatCubicSevenZSq`, `Ring.isDomain_fermatCubicSeven`, `Ring.nontrivial_fermatCubicSeven`, `Ring.fermatCubicSevenZSq_mem_tightClosure`, `Ring.fermatCubicSevenZSq_notMem_frobeniusClosure`, `Ring.fermatCubicSeven_frobeniusClosure_lt_tightClosure`, `Ring.not_isTightlyClosed_fermatCubicSevenIdeal`.

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hochster & Huneke 1990](https://doi.org/10.1090/s0894-0347-1990-1017784-6), *Tight closure, invariant theory, and the Briançon-Skoda theorem*


### Scheme-Level Discreteness, Rationality, and Mod-$p$ Threshold Limits

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation.lean) · 19 public theorems · 1 definitions · 558 lines

This module builds on the gauge-bounded Cartier theory in `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.GaugeBounded` and the explicit diagonal and deformed hypersurface computations in `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.DiagonalThreshold` to establish:

1. **Rationality of $F$-pure thresholds on essentially finite-type regular $F$-finite rings**: for every faithful proper ideal $I$ in a finite-type $k$-algebra $R$ with flat and finite Frobenius over an $F$-finite field $k$ of prime characteristic $p$ (`Ideal.fPureThreshold_rat_of_finiteType`), or in any localization $S$ of $R$ (`IsLocalization.fPureThreshold_rat_of_finiteType`), the $F$-pure threshold `fPureThreshold p` is a positive rational number.
2. **Scheme-level discreteness and rationality of $F$-jumping numbers**: for any quasi-compact scheme $Y$ that is locally isomorphic to localizations of finite-type regular $F$-finite algebras over $F$-finite fields of characteristic $p$ (`AlgebraicGeometry.Scheme.IsEssentiallyFiniteTypeFFiniteRegularOfChar`), the global $F$-jumping numbers of every ideal sheaf `I : Y.IdealSheafData` are positive rational numbers with only finitely many lying in $(-\infty, B]$ for every $B \in \mathbb{R}$ (`AlgebraicGeometry.Scheme.fJumpingNumbers_discrete_and_rat_of_essFiniteType`), and the global $F$-pure threshold of any faithful proper ideal sheaf is a positive rational number (`AlgebraicGeometry.Scheme.fPureThreshold_rat_of_essFiniteType`), together with non-vacuity witnesses (`AlgebraicGeometry.Scheme.spec_of_isFFiniteRegularOfChar_isEssentiallyFiniteType`, `AlgebraicGeometry.Scheme.spec_zmod_isEssentiallyFiniteTypeFFiniteRegularOfChar`).
3. **Characteristic-zero / mod-$p$ asymptotic comparison for explicit plane singularities**: upper bounds, sharp equality characterizations at $p \equiv 1$, strict separation, and $\lim_{p \to \infty}$ convergence to the log canonical threshold for the cusp $x^2 + y^3$, the diagonal curves $x^a + y^b$, and the deformed curve $x^5 + x^3 y^2 + y^4$.

**Main declarations**

- `Ideal.fPureThreshold_rat_of_finiteType`, `IsLocalization.fPureThreshold_rat_of_finiteType`
- `AlgebraicGeometry.Scheme.IsEssentiallyFiniteTypeFFiniteRegularOfChar`, `AlgebraicGeometry.Scheme.isEssentiallyFiniteTypeFFiniteRegularOfChar_def`, `AlgebraicGeometry.Scheme.isEssentiallyFiniteTypeFFiniteRegularOfChar_iff`, `AlgebraicGeometry.Scheme.IsEssentiallyFiniteTypeFFiniteRegularOfChar.isFFiniteRegularOfChar`, `AlgebraicGeometry.Scheme.fJumpingNumbers_discrete_and_rat_of_essFiniteType`, `AlgebraicGeometry.Scheme.fPureThreshold_rat_of_essFiniteType`, `AlgebraicGeometry.Scheme.spec_of_isFFiniteRegularOfChar_isEssentiallyFiniteType`, `AlgebraicGeometry.Scheme.spec_zmod_isEssentiallyFiniteTypeFFiniteRegularOfChar`
- `MvPolynomial.fPureThreshold_cusp_le`, `MvPolynomial.fPureThreshold_cusp_eq_five_sixths_iff`, `MvPolynomial.fPureThreshold_cusp_tendsto`, `MvPolynomial.fPureThreshold_diagonal_le`, `MvPolynomial.fPureThreshold_diagonal_eq_lct_iff`, `MvPolynomial.fPureThreshold_diagonal_tendsto`, `MvPolynomial.fPureThreshold_deformed_four_five_le`, `MvPolynomial.fPureThreshold_deformed_four_five_eq_lct_iff`, `MvPolynomial.fPureThreshold_five_four_lt_deformed_lt_lct`, `MvPolynomial.fPureThreshold_deformed_four_five_tendsto`

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*; [Mustață, Takagi & Watanabe 2009](https://doi.org/10.4171/009-1/22), *F-thresholds and Bernstein–Sato Polynomials*


### DCC up to Nilpotence for Finitely Generated Cartier Modules

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.CartierModuleDCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/CartierModuleDCC.lean) · 2 public theorems · 0 definitions · 1,287 lines

This module completes the proof of the descending chain condition up to nilpotence for finitely generated Cartier modules of positive level $k \ge 1$ over arbitrary Noetherian $F$-finite commutative rings of prime characteristic $p$ (Blickle--Böckle 2011, Theorem 4.13; Blickle 2013, Proposition 2.13), and specializes it to the ideal operator $I \mapsto (h \cdot I)^{[1/p^k]}$ on Noetherian $F$-finite regular rings.

**Main results**

- `PaperLib.Ring.CartierAction.hasDCCUpToNilpotence`: every finitely generated Cartier module of positive level $k \ge 1$ over a Noetherian $F$-finite commutative ring of prime characteristic $p$ satisfies DCC up to nilpotence.
- `PaperLib.Ideal.frobeniusRoot_mul_dcc_up_to_nilpotence`: specialization to descending chains of ideals $J_0 \supseteq J_1 \supseteq \cdots$ satisfying $(h \cdot J_n)^{[1/p^k]} \subseteq J_n$ in a Noetherian $F$-finite ring with flat Frobenius.

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms: DCC up to nilpotence for finitely generated Cartier modules over F-finite Noetherian rings and its specialization to twisted Frobenius roots. (2 declarations; Blickle 2012; Blickle, Mustață & Smith 2009)

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*


### Cartier Actions, Generic Cartier Frames, and Reduction to Integral Domains

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.CartierModuleReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/CartierModuleReduction.lean) · 35 public theorems · 12 definitions · 1,337 lines

This module lays the algebraic foundation for the Cartier-module descending chain condition up to nilpotence (Blickle--Böckle 2011, Theorem 4.13) over arbitrary Noetherian $F$-finite commutative rings of prime characteristic $p$:

- `PaperLib.Ring.CartierAction`: a finite family of $p^{-k}$-linear additive endomorphisms on an $R$-module $M$, with submodule image operator `Phi`, iterates `PhiIter`, stability predicate `IsStable`, and DCC-up-to-nilpotence predicate `HasDCCUpToNilpotence`.
- `PaperLib.Ring.CartierAction.hasDCCUpToNilpotence_of_submodule`: extension property of DCC-up-to-nilpotence along a stable submodule and its quotient.
- `PaperLib.Ring.CartierAction.exists_generic_cartierFrame`: existence of a generic Cartier frame over any Noetherian $F$-finite integral domain.
- `PaperLib.Ring.CartierAction.exists_testElem_of_generic_cartierFrame`: uniform test-element descent for nonzero ideals stable under a generic Cartier frame.
- `PaperLib.Ring.CartierAction.exists_eq_mulRight_of_ne_zero`: one-dimensionality of Cartier operators over an $F$-finite field.
- `PaperLib.Ring.CartierAction.hasDCCUpToNilpotence_of_domain_case`: Noetherian radical and prime reduction of DCC-up-to-nilpotence from general Noetherian $F$-finite rings to integral domains.

**Public declarations** (extracted from source; the module docstring lists none)

`CartierAction`, `map_pow_smul`, `opImage`, `mem_opImage_iff`, `Phi`, `phi_def`, `phi_mono`, `op_mem_phi`, `phi_bot`, `phi_sup`, `phi_iSup`, `PhiIter`, `phiIter_zero`, `phiIter_succ`, `phiIter_mono`, `phiIter_add`, `phiIter_sup`, `phiIter_bot`, `IsStable`, `isStable_def`, `isStable_iff`, `phiIter_le_of_isStable`, `phiIter_anti_of_isStable`, `isStable_iSup_phiIter`, `iSup_phiIter_le_of_isStable`, `isStable_annihilator_ideal`, `HasDCCUpToNilpotence`, `hasDCCUpToNilpotence_def`, `restrict`, `quotient`, `map_subtype_phi_restrict`, `map_subtype_phiIter_restrict`, `map_mkQ_phi`, `map_mkQ_phiIter`, `hasDCCUpToNilpotence_of_submodule`, `hasDCCUpToNilpotence_of_subsingleton`, `ofSurjectiveRingHom`, `hasDCCUpToNilpotence_of_surjectiveRingHom`, `frobenius_finite_fractionRing`, `exists_common_denom` …

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*


### Cartier Operators, Cartier Frames, Cartier Subalgebras, and Polynomial Trace Duality

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.CartierOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/CartierOperator.lean) · 60 public theorems · 17 definitions · 1,439 lines

This module develops the general algebraic theory of graded $p^{-e}$-linear Cartier operators `Ring.CartierOperator`, finite dual Cartier frames `Ring.CartierFrame`, Cartier subalgebras `Ring.CartierSubalgebra`, localization and projective lifting of Cartier operators, and iterated multivariate polynomial Frobenius traces `MvPolynomial.iteratedFrobeniusTrace`.

**Main declarations**

- `Ring.CartierOperator`: additive endomorphisms $\varphi : R \to R$ satisfying $\varphi(r^{p^e} x) = r \varphi(x)$, equipped with graded composition, right multiplication, left $R$-module structure, and ideal images `Ring.CartierOperator.imageIdeal`.
- `Ring.CartierFrame`, `Ring.exists_cartierFrame`, `Ideal.frobeniusRoot_eq_iSup_imageIdeal`: finite dual Cartier frames characterizing bracket powers and Frobenius roots, and existence over Noetherian rings of prime characteristic $p$ with flat and finite Frobenius.
- `Ring.CartierOperator.localize`, `Ring.CartierOperator.localize_unique`, `Ring.CartierFrame.localize`, `Ideal.map_frobeniusRoot_localization`, `Ideal.map_testIdeal_localization`, `Ideal.fJumpingNumbers_localization_subset`, `Ring.CartierOperator.liftOfSurjective`: arbitrary localization of Cartier operators, frames, Frobenius roots, test ideals, and $F$-jumping numbers, together with projective lifting across surjective ring homomorphisms.
- `Ring.CartierSubalgebra`, `Ring.CartierSubalgebra.IsCompatible`, `Ring.CartierSubalgebra.full`, `Ring.CartierSubalgebra.exists_stabilize_ascending`: graded Cartier subalgebras, compatible ideals, and Noetherian stabilization.
- `MvPolynomial.iteratedFrobeniusTrace`, `MvPolynomial.coeff_iteratedFrobeniusTrace`, `MvPolynomial.existsUnique_eq_iteratedFrobeniusTrace_mul`: iterated polynomial Frobenius trace, coefficient formula, rank-1 trace duality, and concrete witnesses over `MvPolynomial (Fin 2) (ZMod p)`.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Fedder 1983](https://doi.org/10.2307/1999165), *F-Purity and Rational Singularity*


### $F$-Pure Thresholds of Diagonal and Deformed Plane Hypersurfaces

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.DiagonalThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/DiagonalThreshold.lean) · 7 public theorems · 1 definitions · 1,170 lines

This module develops explicit $F$-pure threshold computations for diagonal plane curves $x^a + y^b$ and the deformed hypersurface $x^5 + x^3 y^2 + y^4$ over prime fields $\mathbb{F}_p$:

1. **Binomial-power bracket-power criterion** (`MvPolynomial.pow_add_notMem_originMaximalIdeal_bracketPow_iff`): characterizes `(X 0 ^ a + X 1 ^ b) ^ m ∉ originMaximalIdeal.bracketPow (p ^ e)` in terms of the existence of a binomial index `j ≤ m` with `¬ (p ∣ Nat.choose m j)`, `a * j < p ^ e`, and `b * (m - j) < p ^ e`.
2. **Unified diagonal hypersurface thresholds** (`MvPolynomial.fPureThreshold_diagonal_of_mod_eq_one`, `MvPolynomial.fPureThreshold_diagonal_of_mod_eq_pred`): for `2 ≤ a`, `2 ≤ b`, `a + b < a * b`, computes `(Ideal.span {X 0 ^ a + X 1 ^ b}).fPureThreshold p` when `p % (a * b) = 1` (giving `(a + b) / (a * b)`) and when `p % (a * b) = a * b - 1` (giving `((a + b) * p - (a * b - a - b)) / (a * b * p)`), via Lucas's theorem in base `p`.
3. **Exact hypersurface formulas and separation** (`MvPolynomial.fPureThreshold_cusp`, `MvPolynomial.fPureThreshold_five_four`, `MvPolynomial.fPureThreshold_deformed_four_five`, `MvPolynomial.fPureThreshold_five_four_lt_deformed`): derives the exact $F$-pure thresholds of the cusp `x^2 + y^3`, the diagonal curve `x^5 + y^4`, and the deformed curve `x^5 + x^3 y^2 + y^4`, together with the strict separation at `p % 20 = 19`.

**Public declarations** (extracted from source; the module docstring lists none)

`pow_add_notMem_originMaximalIdeal_bracketPow_iff`, `fPureThreshold_diagonal_of_mod_eq_one`, `fPureThreshold_diagonal_of_mod_eq_pred`, `fPureThreshold_cusp`, `fPureThreshold_five_four`, `fPureThreshold_deformed_four_five`, `fPureThreshold_five_four_lt_deformed`

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hernández 2014](https://doi.org/10.1090/s0002-9939-2014-12260-x), *F-invariants of diagonal hypersurfaces*; [Hernández 2014](https://doi.org/10.1090/s0002-9939-2014-11941-1), *F-pure thresholds of binomial hypersurfaces*; [Mustață, Takagi & Watanabe 2009](https://doi.org/10.4171/009-1/22), *F-thresholds and Bernstein–Sato Polynomials*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*


### Skoda's Theorem, Frobenius Gauges, and Discreteness and Rationality of $F$-Jumping Numbers

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.GaugeBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/GaugeBounded.lean) · 26 public theorems · 14 definitions · 1,452 lines

This module develops the gauge-bounded Cartier framework for discreteness and rationality of $F$-jumping numbers of generalized test ideals in prime characteristic $p$, following Blickle–Mustață–Smith (*Michigan Math. J.* **57**, 2008):

1. **Skoda's theorem for finitely generated ideals and abstract discreteness-implies-rationality**: for $I = (g_1, \dots, g_r)$, $I^m = I^{[q]} I^{m-q}$ whenever $m \ge r(q - 1) + 1$, yielding $\tau(I^\alpha) = I \cdot \tau(I^{\alpha - 1})$ for $\alpha \ge \max(1, r)$ (`Ideal.testIdeal_skoda`), integer downward shift of $F$-jumping numbers above $r$ (`Ideal.sub_one_mem_fJumpingNumbers_of_card_lt`), and rationality of all $F$-jumping numbers whenever the set of $F$-jumping numbers is locally finite (`Ideal.fJumpingNumbers_rat_of_locallyFinite`).
2. **Frobenius gauges and uniform test-ideal generation bounds**: an exhaustive, submultiplicative, finite-dimensional $k$-filtration `Ring.FrobeniusGauge` on $R$ with a single-step Cartier contraction bound iterates via a geometric series to a uniform generation degree bound for $I^{[1/p^e]}$ (`Ring.FrobeniusGauge.frobeniusRoot_generated`) and for all test ideals $\tau(I^c)$ with $c \le B$ (`Ring.FrobeniusGauge.testIdeal_generated_uniform`), giving an explicit finite-dimensional upper bound on the number of $F$-jumping numbers in $(-\infty, B]$ (`Ring.FrobeniusGauge.ncard_fJumpingNumbers_le`), local finiteness (`Ring.FrobeniusGauge.fJumpingNumbers_locallyFinite`), and rationality (`Ring.FrobeniusGauge.fJumpingNumbers_rat`).
3. **Instantiations for $F$-finite polynomial rings, finite-type regular $k$-algebras, and arbitrary localizations**: lifting a finite $k$-basis of $F_* k$ to an explicit level-$1$ Cartier frame on `MvPolynomial σ k` yields flatness and finiteness of Frobenius (`MvPolynomial.flat_frobenius_of_fFinite`, `MvPolynomial.finite_frobenius_of_fFinite`), a total-degree `Ring.FrobeniusGauge` (`MvPolynomial.fFiniteFrobeniusGauge`), and a degree-contraction bound for every level-$1$ Cartier operator. Quotient lifting via `Ring.CartierOperator.liftOfSurjective` extends `FrobeniusGauge`, local finiteness, and rationality to every finite-type $k$-algebra with flat and finite Frobenius (`Algebra.FiniteType.exists_frobeniusGauge`, `Algebra.FiniteType.fJumpingNumbers_locallyFinite`, `Algebra.FiniteType.fJumpingNumbers_rat`), and arbitrary localization yields the same for essentially finite-type regular $F$-finite rings (`IsLocalization.fJumpingNumbers_locallyFinite_of_finiteType`, `IsLocalization.fJumpingNumbers_rat_of_finiteType`).

**Main declarations**

- `Ideal.pow_eq_bracketPow_mul_pow_of_card_le`, `Ideal.testIdeal_skoda`, `Ideal.sub_one_mem_fJumpingNumbers_of_card_lt`, `Ideal.fJumpingNumbers_rat_of_locallyFinite`
- `Ring.FrobeniusGauge`, `Ring.FrobeniusGauge.ofCartierFrame`, `Ring.FrobeniusGauge.frobeniusRoot_generated`, `Ring.FrobeniusGauge.testIdeal_generated_uniform`, `Ring.FrobeniusGauge.ncard_fJumpingNumbers_le`, `Ring.FrobeniusGauge.fJumpingNumbers_locallyFinite`, `Ring.FrobeniusGauge.fJumpingNumbers_rat`
- `MvPolynomial.flat_frobenius_of_fFinite`, `MvPolynomial.finite_frobenius_of_fFinite`, `MvPolynomial.fFiniteCartierFrame`, `MvPolynomial.totalDegree_cartierFrame_le`, `MvPolynomial.degreeFilt`, `MvPolynomial.fFiniteFrobeniusGauge`, `MvPolynomial.exists_totalDegree_cartierOperator_le`
- `Algebra.FiniteType.exists_frobeniusGauge`, `Algebra.FiniteType.fJumpingNumbers_locallyFinite`, `Algebra.FiniteType.fJumpingNumbers_rat`
- `IsLocalization.fJumpingNumbers_locallyFinite_of_finiteType`, `IsLocalization.fJumpingNumbers_rat_of_finiteType`
- `MvPolynomial.exists_frobeniusGauge_fin_two_zmod`, `MvPolynomial.fJumpingNumbers_maxIdeal_fin_two_zmod_locallyFinite_and_rat`

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*


### Discreteness of $F$-Jumping Numbers of Hypersurfaces on General $F$-Finite Regular Rings

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.HypersurfaceDiscreteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/HypersurfaceDiscreteness.lean) · 1 public theorems · 0 definitions · 1,029 lines

This module proves Theorem 1.1 of Blickle–Mustață–Smith (2009) under standard Lean axioms: over any Noetherian commutative ring `R` of prime characteristic `p` whose Frobenius endomorphism `frobenius R p` is flat and finite, for every `g : R` and every `B : ℝ`, the set of $F$-jumping numbers of the principal ideal `Ideal.span {g}` in `(-∞, B]` is finite.

**Main results**

- `PaperLib.Ideal.fJumpingNumbers_span_singleton_locallyFinite`: bounded-interval finiteness of `(Ideal.span {g}).fJumpingNumbers p` on an arbitrary Noetherian $F$-finite regular ring `R`.

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms: bounded-interval finiteness (discreteness) of F-jumping numbers for principal ideals on arbitrary Noetherian F-finite regular rings (Blickle–Mustață–Smith 2009, Theorem 1.1). (1 declaration; Blickle, Mustață & Smith 2009; Blickle 2012)

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*; [Blickle 2012](https://doi.org/10.1090/s1056-3911-2012-00576-1), *Test ideals via algebras of p^{-e}-linear maps*


### Smooth-Locus Thresholds, Socle Criterion, and Monomial $F$-Pure Thresholds

`PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.SmoothOriginThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/CartierJumpingFoundation/SmoothOriginThreshold.lean) · 15 public theorems · 1 definitions · 907 lines

This module establishes foundational tools for computing $F$-pure thresholds and $F$-thresholds of hypersurfaces and monomial ideals in positive characteristic:

1. **Smooth-locus derivation non-vanishing** (`Ideal.pow_prime_pow_sub_one_notMem_bracketPow_of_derivation_notMem`): if a derivation `D` satisfies `D f ∉ M` at a prime ideal `M`, then `f ^ (p ^ e - 1) ∉ M.bracketPow (p ^ e)` for all `e : ℕ`, proved via an iterated Leibniz congruence and Wilson's theorem.
2. **Origin maximal ideal and monomial bracket powers** on `MvPolynomial σ k` (`MvPolynomial.originMaximalIdeal`, `MvPolynomial.mem_originMaximalIdeal_iff`, `MvPolynomial.isMaximal_originMaximalIdeal`, `MvPolynomial.mem_originMaximalIdeal_bracketPow_prime_pow_iff`).
3. **Flatness and finiteness of Frobenius** on `MvPolynomial σ k` over a `p`-perfect commutative ring `k` with `[Finite σ]` (`MvPolynomial.flat_frobenius_of_perfect`, `MvPolynomial.finite_frobenius_of_perfect`), derived from `MvPolynomial.frobeniusBasis`.
4. **Isolated-origin-singularity equality** (`MvPolynomial.fPureThreshold_eq_fThreshold_origin`): for a nonzero polynomial `f` vanishing at the origin whose singular locus meets the maximal spectrum only at `originMaximalIdeal σ k`, `(Ideal.span {f}).fPureThreshold p` coincides with `Ideal.fThreshold p f (originMaximalIdeal σ k)`.
5. **Socle criterion** (`MvPolynomial.fPureThreshold_eq_div_sub_one_of_socle`): if `f ^ a` lies in the socle modulo `originMaximalIdeal.bracketPow p` without lying inside it, then `(Ideal.span {f}).fPureThreshold p = a / (p - 1)`.
6. **Exact monomial $F$-pure threshold** (`MvPolynomial.fPureThreshold_monomial`): for any nonzero multi-index `d : σ →₀ ℕ`, the $F$-pure threshold of `monomial d 1` equals `min_{i ∈ d.support} 1 / d i`.

**Public declarations** (extracted from source; the module docstring lists none)

`pow_prime_pow_sub_one_notMem_bracketPow_of_derivation_notMem`, `originMaximalIdeal`, `originMaximalIdeal_def`, `X_mem_originMaximalIdeal`, `mem_originMaximalIdeal_iff`, `isMaximal_originMaximalIdeal`, `originMaximalIdeal_bracketPow_prime_pow`, `mem_originMaximalIdeal_bracketPow_prime_pow_iff`, `flat_frobenius_of_perfect`, `finite_frobenius_of_perfect`, `fPureThreshold_eq_fThreshold_origin`, `fPureThreshold_eq_div_sub_one_of_socle`, `fPureThreshold_eq_div_sub_one_of_forall_mul_X`, `fPureThreshold_monomial`, `fPureThreshold_X_pow`, `fPureThreshold_X_pow_mul_X_pow`

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Mustață, Takagi & Watanabe 2009](https://doi.org/10.4171/009-1/22), *F-thresholds and Bernstein–Sato Polynomials*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*


### F-Finite Regular Rings and Frobenius Root Ideals

`PaperLib.RingTheory.Frobenius.FJumpingNumbersFdn.FrobeniusRootIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/FJumpingNumbersFdn/FrobeniusRootIdeals.lean) · 29 public theorems · 15 definitions · 1,407 lines

This module develops the foundational theory of F-finite regular rings of prime characteristic `p > 0` and Frobenius root ideals `I^{[1/p^e]}`:

1. **Frobenius pushforward and F-finiteness**: For a commutative ring `R` of exponential characteristic `p`, `FrobPushforward p e R` is `R` regarded as an `R`-module via the `e`-th iterated Frobenius endomorphism `r ↦ r^{p^e}`. A ring `R` is `F`-finite (`IsFFinite p R`) if `FrobPushforward p 1 R` is a finitely generated `R`-module.
2. **Frobenius powers and Frobenius root ideals**: For an ideal `I` of `R`, `frobPow p e I` is the Frobenius power `I^{[p^e]}` and `frobRoot p e I` is the intersection of all ideals `J` with `I ≤ J^{[p^e]}`. When `FrobPushforward p e R` is a free `R`-module, `frobRoot p e I` is the unique smallest ideal `J` with `I ≤ J^{[p^e]}`, yielding a Galois connection with `frobPow p e`, functorial composition `(I^{[1/p^e]})^{[1/p^{e'}]} = I^{[1/p^{e+e'}]}`, and the projection formula `(I * J^{[p^e]})^{[1/p^e]} = I^{[1/p^e]} * J`.
3. **Explicit free bases for polynomial and formal power series rings**: Over an F-finite field `K` of prime characteristic `p`, both `MvPolynomial σ K` and `MvPowerSeries σ K` (for finite `σ`) are F-finite with explicit finite free `R^{p^e}`-module bases.
4. **Generator degree bounds**: If `I ⊆ MvPolynomial σ K` is generated by polynomials of total degree at most `d`, then `I^{[1/p^e]}` is generated by polynomials of total degree at most `d / p^e`.

**Public declarations** (extracted from source; the module docstring lists none)

`FrobPushforward`, `IsFFinite`, `frobPushforward_finite_of_isFFinite`, `isFFinite_of_perfectField`, `frobPow`, `frobPow_zero`, `frobPow_add`, `frobPow_mono`, `frobPow_mul`, `frobPow_le_self`, `frobRoot`, `coordIdeal`, `frobRoot_mono`, `le_frobRoot`, `frobRoot_eq_coordIdeal`, `frobRoot_galoisConnection`, `frobRoot_comp`, `frobRoot_frobPow`, `frobRoot_mul_frobPow`, `frobRoot_span`, `mvPolyFrobBasis`, `mvPoly_isFFinite`, `mvPoly_frobPushforward_free`, `mvPolyFrobBasis_repr_totalDegree_le`, `frobRoot_mvPoly_generator_degree_bound`, `frobRoot_mvPoly_eq_top_of_totalDegree_lt`, `mvPowerSeriesFrobBasis`, `mvPowerSeries_isFFinite`, `mvPowerSeries_frobPushforward_free`

**Literature-linked results**

- *theorem, exact match* — Wave-D textbook foundation module (FrobeniusRootIdeals): F-Finite Regular Rings and Frobenius Root Ideals I{[1/pe]} (1398 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; source)

**Sources**: source


### Frobenius Thresholds, Differential-Operator Invariance, and Root Congruences

`PaperLib.RingTheory.Frobenius.FThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/FThreshold.lean) · 53 public theorems · 3 definitions · 978 lines

Flags: 2 formalization caveats

This module develops the theory of $F$-thresholds (`Ideal.nuThreshold`, `Ideal.fThreshold`) in commutative rings of prime characteristic `p`, together with differential-operator invariance of bracket powers (`DifferentialOperator.apply_mem_bracketPow_of_mem`) and the Mustață–Takagi–Watanabe root congruence for Bernstein–Sato-type differential equations (`Ideal.evalScalar_eval_nuThreshold_eq_zero`).

**Main declarations**

- `DifferentialOperator.derivation_apply_mem_bracketPow_of_cast_eq_zero`, `DifferentialOperator.apply_mem_bracketPow_of_cast_eq_zero`, `DifferentialOperator.apply_mem_bracketPow_of_mem`, `DifferentialOperator.apply_mem_bracketPow_of_charP`, `DifferentialOperator.apply_mem_frobeniusBracketPow_of_mem`: invariance of `J.bracketPow (p ^ e)` (`1 ≤ e`) under `DifferentialOperator.derivationMulSubalgebra`.
- `DifferentialOperator.evalScalar`: evaluation of operator polynomials `P : (derivationMulSubalgebra K R)[X]` at base scalars `c : K`.
- `Ideal.nuThreshold`, `Ideal.fThreshold`: the discrete $\nu$-thresholds $\nu_J(g, p^e)$ and the $F$-threshold $c_J(g)$.
- `Ideal.pow_nuThreshold_notMem`, `Ideal.pow_nuThreshold_succ_mem`, `Ideal.le_nuThreshold_iff`, `Ideal.nuThreshold_lt_iff`, `Ideal.nuThreshold_mul_le_nuThreshold_succ`, `Ideal.nuThreshold_succ_add_one_le`, `Ideal.bddAbove_nuThreshold_div`, `Ideal.nuThreshold_div_le_fThreshold`, `Ideal.nuThreshold_div_lt_fThreshold`, `Ideal.fThreshold_le_nuThreshold_add_one_div`, `Ideal.nuThreshold_add_one_eq_ceil_fThreshold_mul`, `Ideal.fThreshold_bracketPow`: basic calculus, strict lower bound (`eq1_F`), upper bound (`eq2_F`), ceiling identity, and bracket-power scaling.
- `Ideal.evalScalar_eval_nuThreshold_eq_zero`: root congruence for functional equations $P(m) g^{m+1} = b(m) g^m$ at $m = \nu_J(g, p^e)$ (`1 ≤ e`).
- `Polynomial.nuThreshold_X_span_X`, `Polynomial.fThreshold_X_span_X`, `Polynomial.fThreshold_X_span_X_bracketPow`, `DifferentialOperator.not_apply_mem_bracketPow_zero_zmod_three`: concrete `(ZMod p)[X]` calculations and sharpness of `1 ≤ e`.

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Mustață, Takagi & Watanabe 2009](https://doi.org/10.4171/009-1/22), *F-thresholds and Bernstein–Sato Polynomials*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*


### Cartier Trace–Colon Duality, Fedder's Criterion, and Coordinate-Axes Colength

`PaperLib.RingTheory.Frobenius.Fedder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Fedder.lean) · 27 public theorems · 8 definitions · 748 lines

This module establishes Cartier trace–colon duality over `p`-perfect base rings, Fedder's criterion for Frobenius splitting and $F$-purity of localized polynomial quotients `(k[X_i]_𝔪) ⧸ I` over a perfect field `k` of characteristic `p`, the hypersurface specialization, and `[Nontrivial]` coordinate-axes (`LocalCoordinateAxes p`) vs. plane-cusp (`LocalPlaneCusp p`) witnesses in every prime characteristic `p`, including the non-flatness of Frobenius and exact Frobenius colength `2 * p - 1 ≠ p` on the $F$-pure non-regular local ring `LocalCoordinateAxes p`.

**Main declarations**

- `Localization.AtPrime.instCharP`, `MvPolynomial.mem_frobeniusBracketPow_one_iff_forall_frobeniusTrace`, `MvPolynomial.mem_colon_frobeniusBracketPow_one_iff`, `MvPolynomial.mem_idealOfVars_frobeniusBracketPow_one_iff`.
- `MvPolynomial.tfae_fedder_criterion`, `MvPolynomial.isFPure_quotient_localization_idealOfVars_iff`, `MvPolynomial.isRingFrobeniusSplit_quotient_localization_idealOfVars_iff`, `MvPolynomial.isFPure_quotient_span_localization_idealOfVars_iff`, `MvPolynomial.isRingFrobeniusSplit_quotient_span_localization_idealOfVars_iff`.
- `MvPolynomial.LocalCoordinateAxes`, `MvPolynomial.instNontrivialLocalCoordinateAxes`, `MvPolynomial.instIsLocalRingLocalCoordinateAxes`, `MvPolynomial.instIsNoetherianRingLocalCoordinateAxes`, `MvPolynomial.isCyclicallyFPure_localCoordinateAxes`, `MvPolynomial.isReduced_localCoordinateAxes`, `MvPolynomial.not_flat_frobenius_localCoordinateAxes`, `MvPolynomial.length_quotient_maximalIdeal_map_frobenius_localCoordinateAxes`, `MvPolynomial.length_quotient_maximalIdeal_map_frobenius_localCoordinateAxes_ne`.
- `MvPolynomial.LocalPlaneCusp`, `MvPolynomial.isDomain_localPlaneCusp`, `MvPolynomial.not_isFPure_localPlaneCusp`, `MvPolynomial.not_isCyclicallyFPure_planeCusp`, `MvPolynomial.not_isCyclicallyFPure_localPlaneCusp`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Fedder 1983](https://doi.org/10.2307/1999165), *F-Purity and Rational Singularity*; [Hochster & Roberts 1976](https://doi.org/10.1016/0001-8708(76)90073-6), *The purity of the Frobenius and local cohomology*


### Hilbert–Kunz Multiplicity, Frobenius Splitting Ideals, and $F$-Signature

`PaperLib.RingTheory.Frobenius.HilbertKunz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/Basic.lean) · 72 public theorems · 11 definitions · 936 lines

Flags: 4 formalization caveats

General commutative-algebraic foundations of **Hilbert–Kunz multiplicity** (Monsky 1983, Huneke 2013), **Frobenius splitting ideals** (Yao 2005, Aberbach–Enescu 2005, Tucker 2012), and **$F$-signature** (Huneke–Leuschke 2002) over arbitrary commutative rings, reusing `Ideal.bracketPow` from `PaperLib.RingTheory.FrobeniusSplitting.BracketPower`.

**Main definitions**

- `PaperLib.Ideal.hilbertKunzRatio`: the `e`-th Hilbert–Kunz ratio of an ideal `I` at base `p` and dimension `d`.
- `PaperLib.Ideal.HasHilbertKunzMultiplicity`: predicate asserting finite colengths and limit convergence of `PaperLib.Ideal.hilbertKunzRatio`.
- `PaperLib.Ideal.hilbertKunzMultiplicity`: canonical real-valued Hilbert–Kunz multiplicity.
- `PaperLib.Ideal.frobeniusSplittingIdeal`: the `e`-th Frobenius splitting ideal `I_e(I)`.
- `PaperLib.Ring.fSignatureRatio`, `PaperLib.Ring.HasFSignature`, `PaperLib.Ring.fSignature`: the `e`-th $F$-signature ratio, limit predicate, and real-valued $F$-signature.

**Main results**

- `PaperLib.Ideal.length_quotient_map_equiv`, `PaperLib.Ideal.hilbertKunzRatio_map_equiv`, `PaperLib.Ideal.hasHilbertKunzMultiplicity_map_equiv_iff`, `PaperLib.Ideal.hilbertKunzMultiplicity_map_equiv`, `PaperLib.Ideal.map_frobeniusSplittingIdeal_equiv`, `PaperLib.Ring.fSignatureRatio_map_equiv`, `PaperLib.Ring.hasFSignature_map_equiv_iff`, `PaperLib.Ring.fSignature_map_equiv`: ring-isomorphism invariance of quotient lengths, Hilbert–Kunz invariants, Frobenius splitting ideals, and $F$-signature.
- `PaperLib.Ideal.bracketPow_le_frobeniusSplittingIdeal`, `PaperLib.Ring.fSignatureRatio_le_hilbertKunzRatio`, `PaperLib.Ring.fSignature_le_hilbertKunzMultiplicity`: fundamental inclusion `I^[p^e] ≤ I_e(I)` and inequality `s(R) ≤ e_HK(I; R)`.
- `PaperLib.Module.length_eq_length_of_pow_ker_annihilate`, `PaperLib.Ideal.length_quotient_eq_finrank_of_pow_ker_le`: length equals residue-field `finrank` bridge for augmented `k`-algebras.
- `PaperLib.Field.exists_addMonoidHom_frobenius_apply_one`: existence of `p ^ (-e)`-linear functionals over arbitrary (possibly imperfect) fields of exponential characteristic `p`.
- `PaperLib.Polynomial.hasHilbertKunzMultiplicity_span_X_pow`, `PaperLib.Polynomial.frobeniusSplittingIdeal_span_X`, `PaperLib.Polynomial.hasFSignature_span_X`, `PaperLib.Polynomial.not_hasHilbertKunzMultiplicity_bot`, `PaperLib.Polynomial.not_hasFSignature_bot`, `PaperLib.Polynomial.fSignature_lt_hilbertKunzMultiplicity_dualNumbers`: nontrivial positive, negative, and strict-separation witnesses on `k[X]` and `k[X] ⧸ (X ^ 2)`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Monsky 1983](https://doi.org/10.1007/bf01457082), *The Hilbert-Kunz function*; [Huneke & Leuschke 2002](https://doi.org/10.1007/s00208-002-0343-3), *Two theorems about maximal Cohen-Macaulay modules*; [Aberbach & Enescu 2005](https://doi.org/10.1007/s00209-005-0776-y), *The structure of F-pure rings*; [Yao 2005](https://doi.org/10.1016/j.jalgebra.2005.08.013), *Observations on the F-signature of local rings of characteristic p*; [Tucker 2012](https://doi.org/10.1007/s00222-012-0389-0), *F-signature exists*


### Real Cones, Hilbert–Kunz Polytopes, and Primitive Facet Presentations

`PaperLib.RingTheory.Frobenius.HilbertKunz.FacetCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/FacetCone.lean) · 19 public theorems · 9 definitions · 848 lines

This module develops the polyhedral and convex-geometric infrastructure underlying Eto's Hilbert–Kunz cone-complement volume theorem and von Korff's $F$-signature polytope volume theorem for finitely generated lattice submonoids `S : AddSubmonoid (Fin d → ℤ)`.

**Main declarations**

- Full-rank characterization: `PaperLib.AddSubmonoid.closure_addSubgroup_eq_top_iff`.
- Real cone API: `PaperLib.AddMonoidAlgebra.realCone`, `PaperLib.AddMonoidAlgebra.realCone_def`, `PaperLib.AddMonoidAlgebra.intCast_mem_realCone`, `PaperLib.AddMonoidAlgebra.smul_mem_realCone_iff`, `PaperLib.AddMonoidAlgebra.realCone_eq_hull_of_closure_eq`, `PaperLib.AddMonoidAlgebra.fg_realCone_of_fg`, `PaperLib.AddMonoidAlgebra.isClosed_realCone_of_fg`.
- Hilbert–Kunz polytope: `PaperLib.AddMonoidAlgebra.hilbertKunzPolytope`, `PaperLib.AddMonoidAlgebra.hilbertKunzPolytope_def`, `PaperLib.AddMonoidAlgebra.mem_hilbertKunzPolytope_iff`, `PaperLib.AddMonoidAlgebra.hilbertKunzPolytope_eq_sdiff_biUnion`, `PaperLib.AddMonoidAlgebra.isBounded_hilbertKunzPolytope`, `PaperLib.AddMonoidAlgebra.volume_frontier_hilbertKunzPolytope_eq_zero`.
- $F$-signature polytope & facet presentation: `PaperLib.AddMonoidAlgebra.fSignaturePolytope`, `PaperLib.AddMonoidAlgebra.fSignaturePolytope_def`, `PaperLib.AddMonoidAlgebra.mem_fSignaturePolytope_iff`, `PaperLib.AddMonoidAlgebra.fSignaturePolytope_subset_hilbertKunzPolytope`, `PaperLib.AddMonoidAlgebra.isBounded_fSignaturePolytope`, `PaperLib.AddMonoidAlgebra.exists_primitive_facets_realCone`, `PaperLib.AddMonoidAlgebra.convex_fSignaturePolytope`, `PaperLib.AddMonoidAlgebra.volume_frontier_fSignaturePolytope_eq_zero`.

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eto 2002](https://doi.org/10.3836/tjm/1244208851), *Multiplicity and Hilbert-Kunz Multiplicity of Monoid Rings*; [von Korff 2011](https://doi.org/10.48550/arxiv.1110.0552), *F-Signature of Affine Toric Varieties*; [Singh 2004](https://doi.org/10.1016/j.jpaa.2004.08.001), *The F-signature of an affine semigroup ring*


### Flat Local Base Change and Polynomial Invariance for Hilbert–Kunz Multiplicity and $F$-Signature

`PaperLib.RingTheory.Frobenius.HilbertKunz.FlatBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/FlatBaseChange.lean) · 29 public theorems · 0 definitions · 1,417 lines

Base-change invariance of **Hilbert–Kunz multiplicity** and **$F$-signature**:

1. **Regular local ring baseline and fiber-regular flat quotients**: on a regular local ring `(R, 𝔪)` with `[ExpChar R p]`, `length_R (R ⧸ 𝔪^[p^e]) = (p ^ e) ^ 𝔪.spanFinrank` and `e_HK(𝔪) = 1`; along a flat local homomorphism `(R, 𝔪) → (S, 𝔫)` of Noetherian local rings, quotienting `S` by elements of `𝔫` forming a weakly regular sequence on `S ⧸ 𝔪 S` preserves flatness over `R`.
2. **Kunz's flat local base-change theorem** (Kunz 1976, Proposition 3.9(b)): for any flat local homomorphism `(R, 𝔪) → (S, 𝔫)` of Noetherian local rings with regular closed fiber `F = S ⧸ 𝔪 S` and `[ExpChar R p]`, every `e : ℕ` satisfies `length_S (S ⧸ 𝔫^[p^e]) = (p ^ e) ^ 𝔪_F.spanFinrank * length_R (R ⧸ 𝔪^[p^e])` and `PaperLib.Ideal.hilbertKunzRatio` / `PaperLib.Ideal.HasHilbertKunzMultiplicity` / `PaperLib.Ideal.hilbertKunzMultiplicity` are invariant (without perfection, excellence, or $F$-finiteness hypotheses).
3. **Multivariate polynomial invariance**: over any commutative ring `R` with `[ExpChar R p]` and any ideal `I : Ideal R`, adjoining variables preserves both bracket powers and Frobenius splitting ideals (`I.map C ⊔ span (range X)`), multiplies quotient length by `(p ^ e) ^ n`, and leaves `PaperLib.Ideal.hilbertKunzRatio`, `PaperLib.Ideal.HasHilbertKunzMultiplicity`, `PaperLib.Ideal.hilbertKunzMultiplicity`, `PaperLib.Ring.fSignatureRatio`, `PaperLib.Ring.HasFSignature`, and `PaperLib.Ring.fSignature` invariant.
4. **Concrete examples**: flat regular-fiber base change on `(ZMod p)[X]_{(X)} → (ZMod p)[X, Y]_{(X, Y)}` (`e_HK = 1`) and on the non-regular dual numbers `(ZMod p)[X]/(X^2) → ((ZMod p)[X]/(X^2))[Y]_{(X̄, Y)}` (`e_HK = 2`), plus `MvPolynomial` $F$-signature and Hilbert–Kunz invariance on `(ZMod p)[X] → (ZMod p)[X, Y]` (`s = 1`) and `MvPolynomial (Fin n) ((ZMod p)[X] ⧸ (X ^ 2))` (`s = 0 < 2 = e_HK`).

**Main results**

- Regular baseline & flat quotients: `PaperLib.IsRegularLocalRing.length_quotient_maximalIdeal_bracketPow`, `PaperLib.IsRegularLocalRing.hasHilbertKunzMultiplicity_maximalIdeal`, `PaperLib.IsRegularLocalRing.hilbertKunzMultiplicity_maximalIdeal`, `PaperLib.Module.Flat.quotient_ofList_of_isWeaklyRegular_fiber`.
- Kunz flat local base change: `PaperLib.Ideal.length_quotient_bracketPow_of_flat_regularFiber`, `PaperLib.Ideal.hilbertKunzRatio_eq_of_flat_regularFiber`, `PaperLib.Ideal.hasHilbertKunzMultiplicity_iff_of_flat_regularFiber`, `PaperLib.Ideal.hilbertKunzMultiplicity_eq_of_flat_regularFiber`, `PaperLib.Ideal.hilbertKunzRatio_ringKrullDim_eq_of_flat_regularFiber`, `PaperLib.Ideal.hasHilbertKunzMultiplicity_ringKrullDim_iff_of_flat_regularFiber`, `PaperLib.Ideal.hilbertKunzMultiplicity_ringKrullDim_eq_of_flat_regularFiber`.
- Multivariate polynomial invariance: `PaperLib.Ideal.mem_map_C_sup_span_X_pow_iff`, `PaperLib.Ideal.mem_map_C_sup_span_X_iff`, `PaperLib.Ideal.isMaximal_map_C_sup_span_X`, `PaperLib.Ideal.bracketPow_mvPolynomial_maximalIdeal`, `PaperLib.Ideal.frobeniusSplittingIdeal_mvPolynomial_maximalIdeal`, `PaperLib.Ideal.length_quotient_map_C_sup_span_X_pow`, `PaperLib.Ideal.hilbertKunzRatio_mvPolynomial_maximalIdeal`, `PaperLib.Ideal.hasHilbertKunzMultiplicity_mvPolynomial_maximalIdeal_iff`, `PaperLib.Ideal.hilbertKunzMultiplicity_mvPolynomial_maximalIdeal`, `PaperLib.Ring.fSignatureRatio_mvPolynomial_maximalIdeal`, `PaperLib.Ring.hasFSignature_mvPolynomial_maximalIdeal_iff`, `PaperLib.Ring.fSignature_mvPolynomial_maximalIdeal`.
- Examples: `PaperLib.MvPolynomial.exists_flat_regularFiber_localization_X_Y`, `PaperLib.MvPolynomial.exists_flat_regularFiber_dualNumbers_localization_Y`, `PaperLib.MvPolynomial.hasFSignature_span_X_fin_two`, `PaperLib.MvPolynomial.fSignature_span_X_fin_two`, `PaperLib.MvPolynomial.hasFSignature_dualNumbers_mvPolynomial`, `PaperLib.MvPolynomial.hasHilbertKunzMultiplicity_dualNumbers_mvPolynomial`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Kunz 1969](https://doi.org/10.2307/2373351), *Characterizations of Regular Local Rings of Characteristic p*; [Kunz 1976](https://doi.org/10.2307/2374038), *On Noetherian Rings of Characteristic p*; [Monsky 1983](https://doi.org/10.1007/bf01457082), *The Hilbert-Kunz function*; [Watanabe & Yoshida 2000](https://doi.org/10.1006/jabr.1999.7956), *Hilbert–Kunz Multiplicity and an Inequality between Multiplicity and Colength*; [Yao 2005](https://doi.org/10.1016/j.jalgebra.2005.08.013), *Observations on the F-signature of local rings of characteristic p*


### Gauss–Dirichlet Lattice-Point Counting and Null-Frontier Polyhedral Utilities

`PaperLib.RingTheory.Frobenius.HilbertKunz.LatticeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/LatticeCount.lean) · 59 public theorems · 2 definitions · 838 lines

Flags: 2 formalization caveats

This module develops the general Gauss–Dirichlet / Davenport lattice-point counting theorem in Euclidean space `Fin d → ℝ` equipped with Lebesgue product measure `MeasureTheory.volume`, together with unit-cube tilings, measure-zero frontier closure rules, affine hyperplane nullity, and nontrivial positive and sharpness witnesses.

**Main declarations**

- **Scaled lattice sets**: `PaperLib.MeasureTheory.scaledLatticeSet`, `PaperLib.MeasureTheory.scaledLatticeSet_def`, `PaperLib.MeasureTheory.mem_scaledLatticeSet_iff`, `PaperLib.MeasureTheory.scaledLatticeSet_mono`, `PaperLib.MeasureTheory.scaledLatticeSet_empty`, `PaperLib.MeasureTheory.scaledLatticeSet_inter`, `PaperLib.MeasureTheory.scaledLatticeSet_union`, `PaperLib.MeasureTheory.scaledLatticeSet_sdiff`, `PaperLib.MeasureTheory.finite_scaledLatticeSet_of_isBounded`.
- **Scaled unit-cube tiling**: `PaperLib.MeasureTheory.scaledCube`, `PaperLib.MeasureTheory.scaledCube_def`, `PaperLib.MeasureTheory.mem_scaledCube_iff`, `PaperLib.MeasureTheory.left_mem_scaledCube`, `PaperLib.MeasureTheory.measurableSet_scaledCube`, `PaperLib.MeasureTheory.volume_scaledCube`, `PaperLib.MeasureTheory.volume_real_scaledCube`, `PaperLib.MeasureTheory.pairwiseDisjoint_scaledCube`, `PaperLib.MeasureTheory.eq_floor_of_mem_scaledCube`, `PaperLib.MeasureTheory.mem_scaledCube_floor`, `PaperLib.MeasureTheory.dist_le_of_mem_scaledCube`, `PaperLib.MeasureTheory.dist_floor_div_le`, `PaperLib.MeasureTheory.mem_biUnion_scaledCube_iff`, `PaperLib.MeasureTheory.volume_biUnion_scaledCube`, `PaperLib.MeasureTheory.volume_real_biUnion_scaledCube`.
- **Lattice-point counting**: `PaperLib.MeasureTheory.nullMeasurableSet_of_volume_frontier_eq_zero`, `PaperLib.MeasureTheory.volume_interior_eq_of_frontier_zero`, `PaperLib.MeasureTheory.volume_closure_eq_of_frontier_zero`, `PaperLib.MeasureTheory.volume_real_interior_eq_of_frontier_zero`, `PaperLib.MeasureTheory.volume_real_closure_eq_of_frontier_zero`, `PaperLib.MeasureTheory.tendsto_ncard_scaledLatticeSet_div_pow`, `PaperLib.MeasureTheory.tendsto_ncard_scaledLatticeSet_pow_div_pow`.
- **Frontier & hyperplane utilities**: `PaperLib.MeasureTheory.volume_frontier_inter_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_union_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_compl_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_sdiff_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_biUnion_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_biInter_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_translate_eq_zero`, `PaperLib.MeasureTheory.volume_linear_hyperplane_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_halfspace_ge_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_halfspace_le_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_halfspace_gt_eq_zero`, `PaperLib.MeasureTheory.volume_frontier_halfspace_lt_eq_zero`, `PaperLib.MeasureTheory.volume_coord_eq_zero`, `PaperLib.MeasureTheory.volume_coord_linear_eq_zero`, `PaperLib.MeasureTheory.volume_eq_of_subset_union_null`, `PaperLib.MeasureTheory.volume_real_eq_of_subset_union_null`.
- **Witnesses**: `PaperLib.MeasureTheory.isBounded_unitCube`, `PaperLib.MeasureTheory.volume_frontier_unitCube`, `PaperLib.MeasureTheory.volume_real_pi_Ico_zero_one`, `PaperLib.MeasureTheory.scaledLatticeSet_unitCube`, `PaperLib.MeasureTheory.ncard_scaledLatticeSet_unitCube`, `PaperLib.MeasureTheory.tendsto_ncard_scaledLatticeSet_unitCube`, `PaperLib.MeasureTheory.infinite_scaledLatticeSet_singleton_zero_at_zero`, `PaperLib.MeasureTheory.isBounded_rationalSliceUnitSquare`, `PaperLib.MeasureTheory.volume_rationalSliceUnitSquare_eq_zero`, `PaperLib.MeasureTheory.volume_real_rationalSliceUnitSquare_eq_zero`, `PaperLib.MeasureTheory.scaledLatticeSet_rationalSliceUnitSquare`, `PaperLib.MeasureTheory.ncard_scaledLatticeSet_rationalSliceUnitSquare`, `PaperLib.MeasureTheory.not_tendsto_ncard_scaledLatticeSet_rationalSliceUnitSquare`, `PaperLib.MeasureTheory.volume_frontier_rationalSliceUnitSquare_ne_zero`.

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*


### Localization of Hilbert–Kunz Multiplicity, $F$-Signature, and Strong $F$-Regularity

`PaperLib.RingTheory.Frobenius.HilbertKunz.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/Localization.lean) · 39 public theorems · 8 definitions · 1,302 lines

This module develops localization invariance of Hilbert–Kunz multiplicity and $F$-signature at maximal ideals, permanence of $F$-finiteness (`(frobenius R p).Finite`), and strong $F$-regularity (`PaperLib.Ring.IsStronglyFRegular`) for normal affine monoid algebras and their tensor products.

**Main definitions**

- `PaperLib.Ideal.quotientLocalizationAtPrimeEquiv`: canonical ring isomorphism `(R ⧸ I) ≃+* (Localization.AtPrime 𝔪 ⧸ I.map (algebraMap R _))` when `𝔪 ^ N ≤ I`.
- `PaperLib.Ring.localizePowInvAddHom`: unique `q⁻¹`-linear extension of `φ : R →+ R` to any localization `S` of `R` at `M`.
- `PaperLib.Ring.IsStronglyFRegular`: strong $F$-regularity of a commutative ring at prime `p`.
- `PaperLib.AddMonoidAlgebra.tensorProductAlgEquiv`: `k`-algebra isomorphism `AddMonoidAlgebra k M ⊗[k] AddMonoidAlgebra k N ≃ₐ[k] AddMonoidAlgebra k (M × N)`.

**Main results**

- Quotient-localization & Hilbert–Kunz: `PaperLib.Ideal.isUnit_quotientMk_of_mem_primeCompl`, `PaperLib.Ideal.length_quotient_map_localizationAtPrime`, `PaperLib.Ideal.map_bracketPow_maximalIdeal_localizationAtPrime`, `PaperLib.Ideal.hilbertKunzRatio_maximalIdeal_localizationAtPrime`, `PaperLib.Ideal.hasHilbertKunzMultiplicity_maximalIdeal_localizationAtPrime_iff`, `PaperLib.Ideal.hilbertKunzMultiplicity_maximalIdeal_localizationAtPrime`.
- $F$-finiteness permanence: `PaperLib.RingHom.finite_iterateFrobenius_of_finite`, `PaperLib.MvPolynomial.finite_frobenius_of_perfectField`, `PaperLib.Algebra.FiniteType.finite_frobenius_of_perfectField`, `PaperLib.Localization.finite_frobenius_of_finite`, `PaperLib.AddMonoidAlgebra.finite_frobenius_of_fg`.
- Localization of `p ^ e`-linear maps & $F$-signature: `PaperLib.Ideal.frobeniusSplittingIdeal_maximalIdeal_localizationAtPrime_le`, `PaperLib.Ideal.frobeniusSplittingIdeal_maximalIdeal_localizationAtPrime`, `PaperLib.Ring.fSignatureRatio_maximalIdeal_localizationAtPrime`, `PaperLib.Ring.hasFSignature_maximalIdeal_localizationAtPrime_iff`, `PaperLib.Ring.fSignature_maximalIdeal_localizationAtPrime`.
- Strong $F$-regularity: `PaperLib.Ring.IsStronglyFRegular.isReduced`, `PaperLib.RingEquiv.isStronglyFRegular_iff`, `PaperLib.AddMonoidAlgebra.isStronglyFRegular_of_saturated`, `PaperLib.AddMonoidAlgebra.isStronglyFRegular_tensorProduct_of_saturated`.
- Witnesses: `PaperLib.Polynomial.isMaximal_span_X_zmod`, `PaperLib.Polynomial.hasHilbertKunzMultiplicity_localizationAtPrime_span_X_zmod`, `PaperLib.Polynomial.hilbertKunzMultiplicity_localizationAtPrime_span_X_zmod`, `PaperLib.Polynomial.hasFSignature_localizationAtPrime_span_X_zmod`, `PaperLib.Polynomial.fSignature_localizationAtPrime_span_X_zmod`, `PaperLib.AddMonoidAlgebra.isStronglyFRegular_quadricCone_zmod`, `PaperLib.TrivSqZeroExt.not_isStronglyFRegular_zmod`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Hochster & Huneke 1989](https://doi.org/10.24033/msmf.343), *Tight closure and strong F-regularity*; [Hochster & Huneke 1994](https://doi.org/10.2307/2154942), *F-Regularity, Test Elements, and Smooth Base Change*; [Monsky 1983](https://doi.org/10.1007/bf01457082), *The Hilbert-Kunz function*; [Huneke & Leuschke 2002](https://doi.org/10.1007/s00208-002-0343-3), *Two theorems about maximal Cohen-Macaulay modules*; [Aberbach & Enescu 2005](https://doi.org/10.1007/s00209-005-0776-y), *The structure of F-pure rings*


### Hilbert–Kunz Multiplicity and $F$-Signature of Affine Monoid Algebras

`PaperLib.RingTheory.Frobenius.HilbertKunz.MonoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/HilbertKunz/MonoidAlgebra.lean) · 39 public theorems · 8 definitions · 994 lines

This module proves **Eto's Hilbert–Kunz cone-complement volume theorem** (Eto 2002) and **von Korff's $F$-signature polytope volume theorem** (von Korff 2012) for pointed, finitely generated, saturated (normal) lattice submonoids `S : AddSubmonoid (Fin d → ℤ)` over **any** field `k` of prime characteristic `p > 0` (`[Field k] [ExpChar k p]` with `1 < p`), without perfectness or $F$-finiteness hypotheses on `k`.

**Main declarations**

- `PaperLib.AddMonoidAlgebra.expChar_addMonoidAlgebra`, `PaperLib.AddMonoidAlgebra.constantCoeffAlgHom` (`_def`, `_apply`, `_single_zero`, `_single_of_ne`, `_surjective`), `PaperLib.AddMonoidAlgebra.irrelevantIdeal` (`_def`, `mem_irrelevantIdeal_iff`, `single_mem_irrelevantIdeal_iff`, `irrelevantIdeal_eq_span_nonzero`, `irrelevantIdeal_eq_span_of_closure_eq_top`, `fg_irrelevantIdeal_of_fg`, `isMaximal_irrelevantIdeal`).
- `PaperLib.AddMonoidAlgebra.quotientMonomialIdealEquiv`, `PaperLib.AddMonoidAlgebra.finrank_quotient_eq_ncard`.
- `PaperLib.AddMonoidAlgebra.mem_bracketPow_irrelevantIdeal_iff`, `PaperLib.AddMonoidAlgebra.finrank_quotient_bracketPow_irrelevantIdeal`, `PaperLib.AddMonoidAlgebra.mem_frobeniusSplittingIdeal_irrelevantIdeal_iff`, `PaperLib.AddMonoidAlgebra.finrank_quotient_frobeniusSplittingIdeal_irrelevantIdeal`.
- `PaperLib.AddMonoidAlgebra.hasHilbertKunzMultiplicity_irrelevantIdeal_volume_real`, `PaperLib.AddMonoidAlgebra.hilbertKunzMultiplicity_irrelevantIdeal_eq_volume_real` (**Eto's theorem**).
- `PaperLib.AddMonoidAlgebra.hasFSignature_irrelevantIdeal_volume_real`, `PaperLib.AddMonoidAlgebra.fSignature_irrelevantIdeal_eq_volume_real` (**von Korff's theorem**).
- Witnesses: `PaperLib.AddSubmonoid.nonnegOrthant` (`e_HK = s = 1`) and `PaperLib.AddSubmonoid.quadricCone` (`A₁`-singularity `k[x^2, xy, y^2]`, `s = 1/2 < 1 < 3/2 = e_HK`).

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eto 2002](https://doi.org/10.3836/tjm/1244208851), *Multiplicity and Hilbert-Kunz Multiplicity of Monoid Rings*; [Singh 2004](https://doi.org/10.1016/j.jpaa.2004.08.001), *The F-signature of an affine semigroup ring*; [Huneke & Leuschke 2002](https://doi.org/10.1007/s00208-002-0343-3), *Two theorems about maximal Cohen-Macaulay modules*; [Tucker 2012](https://doi.org/10.1007/s00222-012-0389-0), *F-signature exists*; [Monsky 1983](https://doi.org/10.1007/bf01457082), *The Hilbert-Kunz function*; [Watanabe & Yoshida 2000](https://doi.org/10.1006/jabr.1999.7956), *Hilbert–Kunz Multiplicity and an Inequality between Multiplicity and Colength*


### Lech's Colength Formula and Herzog–Peskine–Szpiro Syzygy Vanishing

`PaperLib.RingTheory.Frobenius.Kunz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Kunz/Basic.lean) · 5 public theorems · 3 definitions · 581 lines

This module establishes the homological and length-theoretic foundations for Kunz's regularity theorem: Lech's flat base-change length formula for finite-length modules over a local ring, Frobenius colength multiplicativity for `𝔪`-primary ideals under flat Frobenius, and the Herzog–Peskine–Szpiro syzygy vanishing lemma bounding the projective dimension of the residue field `R ⧸ maximalIdeal R` when an iterated Frobenius endomorphism `iterateFrobenius R p e` (`1 ≤ e`) is flat.

**Main declarations**

- `IsLocalRing.length_tensorProduct_of_flat`, `IsLocalRing.length_quotient_map_of_flat`: Lech's flat base-change length formula for finite-length modules and ideals of finite colength over a local ring.
- `IsLocalRing.length_quotient_map_iterateFrobenius_of_flat`, `IsLocalRing.length_quotient_maximalIdeal_map_iterateFrobenius_of_flat`: Frobenius colength multiplicativity for `𝔪`-primary ideals under flat Frobenius.
- `IsLocalRing.hasProjectiveDimensionLE_residueField_of_flat_iterateFrobenius`: Herzog–Peskine–Szpiro syzygy vanishing lemma bounding the projective dimension of the residue field under flat iterated Frobenius.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lech 1960](https://doi.org/10.1007/bf02591323), *Note on multiplicities of ideals*; [Herzog 1974](https://doi.org/10.1007/bf01218647), *Ringe der Charakteristik p und Frobeniusfunktoren*; [Peskine & Szpiro 1973](https://doi.org/10.1007/bf02685877), *Dimension projective finie et cohomologie locale*; [Kunz 1969](https://doi.org/10.2307/2373351), *Characterizations of Regular Local Rings of Characteristic p*


### Kunz's Regularity Theorem and Non-Regular Witnesses

`PaperLib.RingTheory.Frobenius.Kunz.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Kunz/Regularity.lean) · 15 public theorems · 1 definitions · 600 lines

This module proves Kunz's 1969 local and global regularity theorems characterizing regular Noetherian rings of prime characteristic `p` via flatness and faithful flatness of the absolute Frobenius endomorphism `frobenius R p : R →+* R`, `x ↦ x ^ p`, together with the exact regular Frobenius colength formula `p ^ (dim R * e)`, faithfully flat descent of regularity and Frobenius flatness, and `[Nontrivial]` non-regular witnesses showing the sharpness of each hypothesis.

**Main declarations**

- `IsRegularLocalRing.of_flat_iterateFrobenius`, `IsRegularLocalRing.of_flat_frobenius`, `IsLocalRing.tfae_isRegularLocalRing_flat_frobenius`, `IsLocalRing.isRegularLocalRing_iff_flat_frobenius`, `IsLocalRing.isRegularLocalRing_iff_faithfullyFlat_frobenius`, `IsRegularLocalRing.length_quotient_map_iterateFrobenius`: local Kunz theorem, five-way `TFAE` equivalence, and exact Frobenius colength formula `p ^ (dim R * e)`.
- `IsRegularRing.of_flat_iterateFrobenius`, `IsRegularRing.of_flat_frobenius`, `tfae_isRegularRing_flat_frobenius`, `isRegularRing_iff_flat_frobenius`, `isRegularRing_iff_faithfullyFlat_frobenius`, `IsRegularRing.flat_frobenius_of_faithfullyFlat`: global Kunz regularity theorem, five-way `TFAE` equivalence, and faithfully flat descent of regularity and Frobenius flatness.
- `Polynomial.instExpCharQuotientSpanXSq`, `Polynomial.not_flat_frobenius_quotient_span_X_sq`, `Polynomial.instExpCharOneRatQuotientSpanXSq`, `Polynomial.flat_frobenius_one_and_not_isRegularRing_rat_quotient_span_X_sq`, `MvPolynomial.instCharPPlaneCusp`, `MvPolynomial.instExpCharPlaneCusp`, `MvPolynomial.injective_and_not_flat_frobenius_plane_cusp`: domain-authentic `[Nontrivial]` witnesses on `(ZMod p)[X] ⧸ (X ^ 2)`, `ℚ[X] ⧸ (X ^ 2)`, and the plane cusp `(ZMod p)[X₀, X₁] ⧸ (X₀ ^ 2 - X₁ ^ 3)`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kunz 1969](https://doi.org/10.2307/2373351), *Characterizations of Regular Local Rings of Characteristic p*; [Herzog 1974](https://doi.org/10.1007/bf01218647), *Ringe der Charakteristik p und Frobeniusfunktoren*; [Peskine & Szpiro 1973](https://doi.org/10.1007/bf02685877), *Dimension projective finie et cohomologie locale*


### Base-Change Stability of $p$-Radical Maps and Étale Perfection Isomorphism

`PaperLib.RingTheory.Frobenius.Perfect.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Perfect/BaseChange.lean) · 15 public theorems · 5 definitions · 569 lines

This module establishes the base-change permanence of $p$-radical ring homomorphisms (`IsPRadical`) and proves Bhatt and Scholze's base-change perfection theorem (`etaleBaseChangeEquiv`):

1. **Base-change stability of `IsPRadical`**:
- Bijective ring homomorphisms are `p`-radical for every exponent `p : ℕ` (`IsPRadical.of_bijective`).
- Tensoring a `p`-radical algebra map `A →+* A'` with any `A`-algebra `B` over `(p : A) = 0` (`p` prime) yields `p`-radical inclusions `B →+* A' ⊗[A] B` (`IsPRadical.includeRight`) and `B →+* B ⊗[A] A'` (`IsPRadical.includeLeft`), and tensor products of `p`-radical `A`-algebra homomorphisms remain `p`-radical (`IsPRadical.tensorProductMap`).
2. **Bhatt–Scholze étale base-change perfection isomorphism**:
- Combining étale permanence of perfection (`Algebra.Etale.perfectRing`) with base-change stability of `IsPRadical` yields the canonical `B`-algebra isomorphism `B ⊗[A] A^{perf} ≃ₐ[B] B^{perf}` along any étale `A`-algebra `B`, both for `TauCeti.ColimitPerfection` under `(p : A) = 0` (`ColimitPerfection.etaleBaseChangeEquiv`) and for `PerfectClosure` in prime characteristic `p` (`PerfectClosure.etaleBaseChangeEquiv`).
3. **Nontrivial example**:
- `Localization.Away Polynomial.X` over `Polynomial (ZMod 2)` is a nontrivial étale extension of imperfect characteristic-`2` rings satisfying the base-change colimit perfection isomorphism.

**Main declarations**

- `IsPRadical.of_bijective`, `IsPRadical.includeRight`, `IsPRadical.includeLeft`, `IsPRadical.tensorProductMap`: invariance and base-change stability of `IsPRadical`.
- `ColimitPerfection.instPerfectRingTensorLeft`, `ColimitPerfection.etaleBaseChangeEquiv`, `ColimitPerfection.etaleBaseChangeEquiv_def`, `ColimitPerfection.etaleBaseChangeEquiv_tmul`, `ColimitPerfection.etaleBaseChangeEquiv_tmul_mk`, `ColimitPerfection.etaleBaseChangeEquiv_symm_of`, `ColimitPerfection.etaleBaseChangeEquiv_symm_mk_algebraMap`, `ColimitPerfection.etaleBaseChangeEquiv_symm_mk_pow_pow`: base-change `B`-algebra isomorphism for `TauCeti.ColimitPerfection` along étale `A → B`.
- `PerfectClosure.instPerfectRingTensorLeft`, `PerfectClosure.etaleBaseChangeEquiv`, `PerfectClosure.etaleBaseChangeEquiv_def`, `PerfectClosure.etaleBaseChangeEquiv_tmul`, `PerfectClosure.etaleBaseChangeEquiv_tmul_mk`, `PerfectClosure.etaleBaseChangeEquiv_symm_of`, `PerfectClosure.etaleBaseChangeEquiv_symm_mk_algebraMap`: base-change `B`-algebra isomorphism for `PerfectClosure` along étale `A → B` in prime characteristic `p`.

**Literature-linked results**

- *theorem, exact match* — Proves p-radical ring homomorphisms are preserved by bijections and tensor products and evaluates the étale base-change equivalence on elementary tensors. (6 declarations; Bhatt & Scholze 2016)

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Infinitesimal Rigidity, Formal Étaleness, and Étale Permanence of Perfect Rings

`PaperLib.RingTheory.Frobenius.Perfect.Etale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Perfect/Etale.lean) · 43 public theorems · 10 definitions · 1,060 lines

This module develops the differential, infinitesimal, relative Frobenius, and étale permanence theory of commutative rings in prime characteristic:

1. **Vanishing of derivations, Kähler differentials, and formal unramifiedness**: over any commutative semiring `R`, any commutative `R`-algebra `A` with `(p : A) = 0` and surjective `x ↦ x ^ p` has zero `R`-derivations (`Derivation.eq_zero_of_surjective_pow`), trivial `Ω[A⁄R]` (`KaehlerDifferential.subsingleton_of_surjective_pow`), and is formally unramified over `R` (`Algebra.FormallyUnramified.of_surjective_pow`).
2. **Infinitesimal rigidity and formal étaleness between perfect rings**: when `p` is prime and both `A` and `B` are perfect with `(p : A) = 0`, restriction modulo any nilpotent ideal `I` of `C` is an explicit equivalence `(B →ₐ[A] C) ≃ (B →ₐ[A] C ⧸ I)` (`PerfectRing.algHomQuotientEquiv`), so `B` is formally étale, formally smooth, and has `Subsingleton (Algebra.H1Cotangent A B)`.
3. **Étale `p`-radical isomorphisms, relative Frobenius, and étale permanence**: every étale `p`-radical ring homomorphism with `(p : R) = 0` (`p` prime) is a ring isomorphism (`IsPRadical.bijective_of_etale`, `IsPRadical.ringEquivOfEtale`); on the Frobenius twist `A ⊗[PaperLib.FrobeniusBase A p hA] B`, the relative Frobenius `PaperLib.relativeFrobeniusAlgHom` (`a ⊗ₜ b ↦ algebraMap A B a * b ^ p`) becomes an `A`-algebra equivalence for étale `B` (`PaperLib.relativeFrobeniusAlgEquiv`), yielding `PaperLib.powRingHom_etale_iff_perfectRing` and `Algebra.Etale.perfectRing`.
4. **Nontrivial witnesses**: `PerfectClosure (Polynomial (ZMod 2)) 2` separates formal unramifiedness from formal smoothness, and `Localization.Away Polynomial.X` witnesses a nontrivial relative Frobenius equivalence over an imperfect base.

**Main declarations**

- `Derivation.apply_eq_zero_of_surjective_pow`, `Derivation.eq_zero_of_surjective_pow`, `Derivation.subsingleton_of_surjective_pow`, `KaehlerDifferential.D_eq_zero_of_surjective_pow`, `KaehlerDifferential.subsingleton_of_surjective_pow`: vanishing of all `R`-derivations into arbitrary `A`-modules and triviality of `Ω[A⁄R]` when `(p : A) = 0` and `x ↦ x ^ p` is surjective on `A`.
- `Algebra.FormallyUnramified.of_surjective_pow`, `Algebra.FormallyUnramified.of_perfectRing`, `Algebra.FormallyUnramified.of_perfectRing_of_expChar`: formal unramifiedness of power-surjective and perfect `R`-algebras with no perfection hypothesis on `R`.
- `PerfectRing.algHomQuotientEquiv`, `PerfectRing.algHomQuotientEquiv_def`, `PerfectRing.algHomQuotientEquiv_apply`, `PerfectRing.comp_algHomQuotientEquiv_symm`, `PerfectRing.mk_algHomQuotientEquiv_symm_apply`: explicit equivalence `(B →ₐ[A] C) ≃ (B →ₐ[A] C ⧸ I)` across nilpotent ideals `I` for perfect `A` and `B`.
- `Algebra.FormallyEtale.of_perfectRing`, `Algebra.FormallyEtale.of_perfectRing_of_expChar`, `Algebra.FormallySmooth.of_perfectRing`, `Algebra.FormallySmooth.of_perfectRing_of_expChar`, `Algebra.H1Cotangent.subsingleton_of_perfectRing`, `Algebra.H1Cotangent.subsingleton_of_perfectRing_of_expChar`: formal étaleness, formal smoothness, and vanishing of `H¹(L_{B/A})` between perfect rings.
- `IsPRadical.bijective_of_etale`, `IsPRadical.ringEquivOfEtale`, `IsPRadical.ringEquivOfEtale_def`, `IsPRadical.ringEquivOfEtale_apply`, `IsPRadical.ringEquivOfEtale_symm_apply`: étale `p`-radical ring homomorphisms are ring isomorphisms.
- `PaperLib.FrobeniusBase`, `PaperLib.instCommRingFrobeniusBase`, `PaperLib.instNontrivialFrobeniusBase`, `PaperLib.toFrobeniusBase`, `PaperLib.nontrivial_frobeniusBase_iff`, `PaperLib.instAlgebraFrobeniusBaseSelf`, `PaperLib.algebraMap_frobeniusBase_self_eq`, `PaperLib.algebraMap_frobeniusBase_self`, `PaperLib.toFrobeniusBase_smul_self`, `PaperLib.FrobeniusTwistFactor`, `PaperLib.instCommRingFrobeniusTwistFactor`, `PaperLib.instNontrivialFrobeniusTwistFactor`, `PaperLib.toFrobeniusTwistFactor`, `PaperLib.instAlgebraFrobeniusTwistFactor`, `PaperLib.algebraMap_frobeniusTwistFactor_eq`, `PaperLib.algebraMap_frobeniusTwistFactor_apply`, `PaperLib.toFrobeniusBase_smul_frobeniusTwistFactor`, `PaperLib.relativeFrobeniusAlgHom`, `PaperLib.relativeFrobeniusAlgHom_def`, `PaperLib.relativeFrobeniusAlgHom_tmul`, `PaperLib.instIsPRadicalRelativeFrobeniusAlgHom`, `PaperLib.instEtaleFrobeniusTwistFactor`, `PaperLib.instEtaleTensorFrobeniusTwistFactor`, `PaperLib.etale_relativeFrobeniusAlgHom`, `PaperLib.bijective_relativeFrobeniusAlgHom`, `PaperLib.relativeFrobeniusAlgEquiv`, `PaperLib.relativeFrobeniusAlgEquiv_def`, `PaperLib.relativeFrobeniusAlgEquiv_tmul`, `PaperLib.relativeFrobeniusAlgEquiv_symm_pow`: diamond-free Frobenius twist carriers and relative Frobenius `A`-algebra isomorphism for étale algebras.
- `PaperLib.instIsPRadicalPowRingHom`, `PaperLib.powRingHom_etale_iff_perfectRing`, `frobenius_etale_iff_perfectRing`, `Algebra.Etale.perfectRing`, `Algebra.Etale.perfectRing_of_expChar`: étale Frobenius characterization of perfection and étale permanence of perfect rings.
- `formallyUnramified_and_not_formallySmooth_perfectClosure_polynomial`, `relativeFrobeniusAlgEquiv_self_polynomial_zmod_two`, `etale_and_not_isPRadical_localizationAway_laurent`: concrete separation and non-vacuity witnesses over `Polynomial (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing of Ω¹_{R/𝔽_p} and H¹(L_{R/𝔽_p}), formal unramifiedness/smoothness/étaleness of perfect rings, bijectivity of étale p-radical maps, equivalence of étaleness of Frobenius with perfection, and that étale algebras over perfect rings are perfect. (8 declarations; Bhatt & Scholze 2016)

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Categorical Permanence, Zariski Locality, and Inverse-Limit Perfection

`PaperLib.RingTheory.Frobenius.Perfect.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Perfect/Permanence.lean) · 50 public theorems · 8 definitions · 991 lines

This module establishes the categorical permanence, Zariski local-to-global principles, inverse-limit perfection and perfect-core structure, $F$-surjective colimit collapse, and concrete nontrivial positive and negative witnesses for `PerfectRing`:

1. **Categorical permanence**: `PerfectRing M p` holds unconditionally on subsingleton carriers (`Subsingleton.instPerfectRing`), characterizes subsingletons at exponent `0` (`perfectRing_zero_iff`), holds at exponent `1` and is closed under products and powers of exponents on arbitrary (not necessarily commutative) monoids (`PerfectRing.of_one`, `PerfectRing.of_mul`, `PerfectRing.of_pow`), transfers across multiplicative and ring equivalences (`MulEquiv.perfectRing`, `MulEquiv.perfectRing_iff`, `RingEquiv.perfectRing`, `RingEquiv.perfectRing_iff`), passes to and from arbitrary indexed products (`Pi.instPerfectRing`, `Pi.perfectRing_iff`), is preserved under filtered colimits of commutative monoids (`DirectLimit.instPerfectRing`), and localizes to arbitrary commutative semiring localizations without characteristic or primality assumptions (`IsLocalization.perfectRing`, `Localization.instPerfectRing`).
2. **Zariski local-to-global principle**: for any commutative ring `R` and arbitrary exponent `p : ℕ` (with no exponential characteristic or primality assumption), `PerfectRing R p` descends along any Zariski-open cover whose elements span the unit ideal (`PerfectRing.of_localizationSpan`, `perfectRing_iff_forall_localizationAway_of_span_eq_top`) and is equivalent to perfection at all prime ideals and at all maximal ideals (`perfectRing_tfae_atPrime`, `perfectRing_iff_forall_isPrime`, `perfectRing_iff_forall_isMaximal`).
3. **Inverse-limit perfection, perfect core, and $F$-surjective colimit collapse**: coordinate maps of `Perfection` are bijective if and only if the base carrier is perfect (`Perfection.bijective_coeffMonoidHom_iff`, `Perfection.mulEquivOfPerfectRing`, `Perfection.coeffMulEquivOfPerfectRing`, `Perfection.bijective_coeff_iff`, `Perfection.ringEquivOfPerfectRing`, `Perfection.coeffRingEquivOfPerfectRing`). Over a commutative ring of exponential characteristic `p`, the intersection of iterated Frobenius images defines the perfect core subring (`perfectCoreSubring`), which contains every perfect subring (`Subring.le_perfectCoreSubring_of_perfectRing`) and equals `⊤` precisely when Frobenius is surjective (`perfectCoreSubring_eq_top_iff`). When `R` is reduced of prime characteristic `p`, `Perfection R p` embeds via `coeff R p 0` isomorphically onto `perfectCoreSubring R p` (`Perfection.coeff_injective`, `Perfection.range_coeff_zero_eq_perfectCoreSubring`, `Perfection.ringEquivPerfectCoreSubring`, `PerfectRing.instPerfectRingPerfectCoreSubring`). Dually, when `(p : R) = 0` for prime `p`, `TauCeti.ColimitPerfection.of` is bijective iff `R` is perfect (`PaperLib.ColimitPerfection.bijective_of_iff`), its kernel is `nilradical R` (`PaperLib.ColimitPerfection.ker_of_eq_nilradical`), and surjectivity of `x ↦ x ^ p` collapses the colimit perfection to `R ⧸ nilradical R` (`PaperLib.ColimitPerfection.surjective_of_of_surjective_pow`, `PaperLib.ColimitPerfection.ringEquivQuotientNilradical`, `PaperLib.ColimitPerfection.perfectRing_quotient_nilradical_of_surjective_pow`, `PerfectClosure.ringEquivQuotientNilradical`).
4. **Nontrivial witnesses**: infinite product perfection on `ℕ → ZMod 2` (`perfectRing_nat_pi_zmod_two`), reduced imperfection on `Polynomial (ZMod 2)` with constant perfect core (`not_perfectRing_polynomial_zmod_two`, `perfectCoreSubring_polynomial_zmod_two`, `perfectCoreSubring_polynomial_zmod_two_ne_top`), and a nontrivial non-reduced ring with surjective Frobenius that is not perfect (`exists_surjective_frobenius_not_perfectRing`).

**Main declarations**

- `Subsingleton.instPerfectRing`, `perfectRing_zero_iff`, `PerfectRing.of_one`, `PerfectRing.of_mul`, `PerfectRing.of_pow`
- `MulEquiv.perfectRing`, `MulEquiv.perfectRing_iff`, `RingEquiv.perfectRing`, `RingEquiv.perfectRing_iff`
- `Pi.instPerfectRing`, `Pi.perfectRing_iff`
- `DirectLimit.instPerfectRing`
- `IsLocalization.perfectRing`, `Localization.instPerfectRing`
- `PerfectRing.of_localizationSpan`, `perfectRing_iff_forall_localizationAway_of_span_eq_top`, `perfectRing_tfae_atPrime`, `perfectRing_iff_forall_isPrime`, `perfectRing_iff_forall_isMaximal`
- `Perfection.bijective_coeffMonoidHom_iff`, `Perfection.mulEquivOfPerfectRing`, `Perfection.mulEquivOfPerfectRing_def`, `Perfection.mulEquivOfPerfectRing_apply`, `Perfection.mulEquivOfPerfectRing_symm_coeffMonoidHom`, `Perfection.coeffMulEquivOfPerfectRing`, `Perfection.coeffMulEquivOfPerfectRing_def`, `Perfection.coeffMulEquivOfPerfectRing_apply`, `Perfection.coeffMonoidHom_coeffMulEquivOfPerfectRing_symm_self`
- `Perfection.bijective_coeff_iff`, `Perfection.ringEquivOfPerfectRing`, `Perfection.ringEquivOfPerfectRing_def`, `Perfection.ringEquivOfPerfectRing_apply`, `Perfection.coeff_ringEquivOfPerfectRing_symm`, `Perfection.coeffRingEquivOfPerfectRing`, `Perfection.coeffRingEquivOfPerfectRing_def`, `Perfection.coeffRingEquivOfPerfectRing_apply`, `Perfection.coeff_coeffRingEquivOfPerfectRing_symm_self`
- `perfectCoreSubring`, `perfectCoreSubring_def`, `mem_perfectCoreSubring`, `perfectCoreSubring_eq_top_iff`, `Subring.le_perfectCoreSubring_of_perfectRing`
- `Perfection.coeff_injective`, `Perfection.range_coeff_zero_eq_perfectCoreSubring`, `Perfection.ringEquivPerfectCoreSubring`, `Perfection.ringEquivPerfectCoreSubring_def`, `Perfection.coe_ringEquivPerfectCoreSubring_apply`, `PerfectRing.instPerfectRingPerfectCoreSubring`
- `PaperLib.ColimitPerfection.bijective_of_iff`, `PaperLib.ColimitPerfection.ker_of_eq_nilradical`, `PaperLib.ColimitPerfection.surjective_of_of_surjective_pow`, `PaperLib.ColimitPerfection.ringEquivQuotientNilradical`, `PaperLib.ColimitPerfection.ringEquivQuotientNilradical_def`, `PaperLib.ColimitPerfection.ringEquivQuotientNilradical_mk`, `PaperLib.ColimitPerfection.perfectRing_quotient_nilradical_of_surjective_pow`, `PerfectClosure.ringEquivQuotientNilradical`, `PerfectClosure.ringEquivQuotientNilradical_def`, `PerfectClosure.ringEquivQuotientNilradical_mk`
- `perfectRing_nat_pi_zmod_two`, `not_perfectRing_polynomial_zmod_two`, `perfectCoreSubring_polynomial_zmod_two`, `perfectCoreSubring_polynomial_zmod_two_ne_top`, `exists_surjective_frobenius_not_perfectRing`

**Literature-linked results**

- *theorem, exact match* — Proves perfection passes to arbitrary products, localizations, and Zariski covers, establishes TFAE at primes and maximal ideals, characterizes bijectivity of R♭ → R, and separates semiperfect/polynomial counterexamples. (7 declarations; Bhatt & Scholze 2016)

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Radical Ideals, Frobenius-Root Lattice Calculus, and Noetherian Perfect Rings

`PaperLib.RingTheory.Frobenius.Perfect.RadicalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Perfect/RadicalIdeal.lean) · 41 public theorems · 1 definitions · 750 lines

For a perfect ring `R` of prime characteristic `p`, this module characterizes perfection of quotients `R ⧸ I` by radicality of `I` (including the degenerate case `(p : R) = 0` where `R` or `R ⧸ I` may be the zero ring), shows that radical ideals of `R` form a sub-frame of `Ideal R` in which ideal multiplication coincides with intersection (`I * J = I ⊓ J`, idempotence, stability under arbitrary suprema), and proves that scalar extension along an algebra map `A → C` of perfect rings identifies `C ⊗[A] I` linearly with the extended ideal `I.map (algebraMap A C)` and makes `(A ⧸ I) ⊗[A] C` perfect even when `I = ⊤`.

**Main declarations**

- `Ideal.Quotient.surjective_pow_of_perfectRing`, `Ideal.Quotient.perfectRing_tfae`, `Ideal.Quotient.perfectRing_iff_isRadical`, `Ideal.Quotient.perfectRing_iff_isReduced`: surjectivity of `p`-th powers on quotients and equivalence of perfection of `R ⧸ I`, radicality of `I`, and reducedness of `R ⧸ I` when `(p : R) = 0`.
- `Ideal.IsRadical.perfectRing_quotient_of_natCast_eq_zero`, `Ideal.IsRadical.perfectRing_quotient`, `Ideal.IsPrime.perfectRing_quotient_of_natCast_eq_zero`, `Ideal.Quotient.instPerfectRingOfIsPrime`, `Ideal.IsMaximal.perfectField_quotient_of_natCast_eq_zero`, `Ideal.IsMaximal.perfectField_quotient`: perfection of radical, prime, and maximal quotients.
- `Ideal.IsRadical.mul_eq_inf`, `Ideal.IsRadical.mul`, `Ideal.IsRadical.isIdempotentElem`, `Ideal.IsRadical.pow_eq_self`, `Ideal.IsRadical.iSup`: multiplicative-infimum collapse, idempotence, and frame supremum stability of radical ideals in perfect rings.
- `Ideal.IsRadical.liftBaseChange_idealMap_bijective`, `Ideal.IsRadical.baseChangeEquivMap`, `Ideal.IsRadical.baseChangeEquivMap_def`, `Ideal.IsRadical.baseChangeEquivMap_tmul`, `Ideal.IsRadical.baseChangeEquivMap_symm_idealMap`, `Ideal.IsRadical.perfectRing_quotient_tensorProduct`: base-change linear isomorphism `C ⊗[A] I ≃ₗ[C] I.map (algebraMap A C)` and perfection of `(A ⧸ I) ⊗[A] C`.
- `RadicalIdeal.frobeniusRootIdeal_iterateFrobeniusEquiv_symm`, `RadicalIdeal.frobeniusRootIdeal_eq_top_iff`, `RadicalIdeal.frobeniusRootIdeal_eq_bot_iff`, `RadicalIdeal.frobeniusRootIdeal_isRadical`, `RadicalIdeal.frobeniusRootIdeal_pow`, `RadicalIdeal.frobeniusRootIdeal_pow_eq_pow`, `RadicalIdeal.frobeniusRootIdeal_mul_eq_inf`, `RadicalIdeal.frobeniusRootIdeal_mul_eq_mul`, `RadicalIdeal.frobeniusRootIdeal_le_iff`: Frobenius-root ideal lattice and multiplicative calculus.
- `PerfectRing.isField_iff_isNoetherianRing_of_isDomain`, `PerfectRing.isMaximal_of_isPrime_of_isNoetherianRing`, `PerfectRing.krullDimLE_zero_of_isNoetherianRing`, `PerfectRing.isArtinianRing_of_isNoetherianRing`, `PerfectRing.forall_ideal_isRadical_of_isNoetherianRing`, `PerfectRing.exists_isIdempotentElem_span_of_isNoetherianRing`, `PerfectRing.noetherian_tfae`, `PerfectRing.noetherian_and_perfectRing_iff_artinian`, `PerfectRing.noetherian_and_perfectRing_iff_artinian_isReduced_perfectField`, `PerfectRing.artinian_and_perfectRing_iff_isReduced_perfectField`: Noetherian perfect rings are reduced Artinian rings with perfect residue fields and idempotent-generated ideals.
- `PerfectRing.isArtinianRing_and_perfectRing_zmod_two_prod`, `PerfectRing.not_isNoetherianRing_perfectClosure_polynomial_zmod_two`, `PerfectRing.exists_isRadical_not_isIdempotentElem_polynomial_zmod_two`: concrete positive and negative witnesses over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Proves R / I is perfect iff I is radical, proves radical ideals in perfect rings satisfy I·J = I ∩ J, I^n = I, and closure under arbitrary suprema, proves perfection of tensor-product quotients, proves Noetherian perfect domains are fields, and characterizes Noetherian perfect rings as Artinian. (9 declarations; Bhatt & Scholze 2016)

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Frobenius Pushforwards, $F$-Purity, Cyclic $F$-Purity, and Permanence

`PaperLib.RingTheory.Frobenius.Purity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/Purity.lean) · 63 public theorems · 5 definitions · 797 lines

This module develops `Ring.FrobeniusPushforward R p hp` ($F_* R$), the normalized linear retraction equivalence `Ring.frobeniusSplittingEquivLinearRetraction`, Lazard–Hochster–Roberts finite-presentation splitting, binary product / localization / fraction-root permanence, regular-ring Frobenius purity and Frobenius-closure corollaries, and `[Nontrivial]` positive and negative witnesses in every prime characteristic `p`, building on and re-exporting `TauCeti.FrobeniusSplitting`, `TauCeti.IsRingFrobeniusSplit` (`PaperLib.AlgebraicGeometry.FlagVarieties.FrobeniusSplitting`), and `Ring.IsFPure` / `Ring.IsCyclicallyFPure` (`PaperLib.RingTheory.FrobeniusSplitting.{Basic,FPurity}`).

**Main declarations**

- Local constructions and splitting/purity theorems: `Ring.FrobeniusPushforward`, `Ring.frobeniusSplittingEquivLinearRetraction`, `Algebra.IsPure.isLinearlySplit_of_finitePresentation`, `Ring.isRingFrobeniusSplit_iff_isFPure_of_finitePresentation`, `TauCeti.isRingFrobeniusSplit_prod_iff`, `Ring.isFPure_prod_iff`, `Ring.isCyclicallyFPure_prod_iff`, `IsLocalization.surj_pow_prime`, `Ring.localizePInvLinearMap`, `IsRegularRing.isCyclicallyFPure`, `IsRegularRing.isFrobeniusClosed`, `IsRegularRing.pow_dvd_pow_iff`.
- Local witnesses: `Polynomial.isFPure_zmod`, `Polynomial.isCyclicallyFPure_zmod`, `TauCeti.not_isCyclicallyFPure_trivSqZeroExt_zmod`, `TauCeti.not_isFPure_trivSqZeroExt_zmod`.
- Re-exported from `PaperLib.RingTheory.FrobeniusSplitting.{Basic,FPurity}`: `Ring.IsFPure`, `Ring.IsCyclicallyFPure`, `TauCeti.FrobeniusSplitting.localization`, `Ring.IsFPure.of_isLocalization`, `Ring.IsCyclicallyFPure.of_isLocalization`, `IsRegularRing.isFPure`.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Hochster & Roberts 1976](https://doi.org/10.1016/0001-8708(76)90073-6), *The purity of the Frobenius and local cohomology*; [Hochster 1977](https://doi.org/10.1090/s0002-9947-1977-0463152-5), *Cyclic Purity Versus Purity in Excellent Noetherian Rings*; [Fedder 1983](https://doi.org/10.2307/1999165), *F-Purity and Rational Singularity*


### Frobenius Root-Closed Ring Homomorphisms and Splitting Descent

`PaperLib.RingTheory.Frobenius.RootClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/RootClosed.lean) · 32 public theorems · 6 definitions · 995 lines

This module develops `p`-th-root-closed ring homomorphisms (`PaperLib.RingHom.IsFrobeniusRootClosed`) and Zink's Frobenius-module splitting descent (`PaperLib.Module.frobNilSubmodule`, `PaperLib.Module.frobBaseChange`), together with criteria for flat Frobenius endomorphisms, adic completions of regular and smooth domains over perfect fields, and explicit `(ZMod p)[X]` examples. All declarations live inside `namespace PaperLib` and are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.RingHom.IsFrobeniusRootClosed`: predicate asserting that a ring homomorphism is injective and `p`-th root closed.
- `PaperLib.Module.frobNilSubmodule`: the `Φ`-nilpotent submodule `{ m : M | ∃ N : ℕ, Φ^[N] m = 0 }` of a semilinear endomorphism `Φ`.
- `PaperLib.Module.frobBaseChange`: the base-changed Frobenius-semilinear endomorphism on `B ⊗[A] M`.

**Main results**

- `PaperLib.RingHom.IsFrobeniusRootClosed.localizationMap`, `PaperLib.RingHom.IsFrobeniusRootClosed.fractionRing_of_isIntegrallyClosed`: permanence under arbitrary localizations and `IsIntegrallyClosed` fraction rings.
- `PaperLib.RingHom.isFrobeniusRootClosed_of_flat_frobenius_of_reduced_tensor`, `PaperLib.RingHom.isRegularLocalRing_adicCompletion`, `PaperLib.RingHom.isFrobeniusRootClosed_adicCompletion_of_isRegularRing`, `PaperLib.RingHom.isFrobeniusRootClosed_adicCompletion_of_smooth`, `PaperLib.RingHom.isFrobeniusRootClosed_fractionRing_adicCompletion_of_smooth`: root-closure criteria for flat Frobenius, regular local completions, and smooth completions.
- `PaperLib.Module.sup_frobNilSubmodule_eq_top_of_baseChange`, `PaperLib.Module.sup_frobNilSubmodule_eq_top_iff_baseChange`, `PaperLib.Module.isCompl_frobNilSubmodule_of_baseChange`: Zink's Frobenius-module splitting descent across root-closed injections.
- `PaperLib.Polynomial.isFrobeniusRootClosed_coeToPowerSeries`, `PaperLib.Polynomial.not_isFrobeniusRootClosed_frobenius`: root-closure of `(ZMod p)[X] →+* (ZMod p)⟦X⟧` and failure for the Frobenius endomorphism.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Zink 2001](https://doi.org/10.1215/s0012-7094-01-10913-7), *On the slope filtration*; [Kunz 1969](https://doi.org/10.2307/2373351), *Characterizations of Regular Local Rings of Characteristic p*


### Frobenius Roots, Generalized Test Ideals, and $F$-Jumping Numbers

`PaperLib.RingTheory.Frobenius.TestIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/TestIdeal.lean) · 38 public theorems · 10 definitions · 1,416 lines

Flags: 1 formalization caveat

This module develops the constructive ring-level theory of Frobenius roots `I^{[1/p^e]}` (`Ideal.frobeniusRoot`), generalized test ideals `τ(I^c)` (`Ideal.testIdeal`), $F$-jumping numbers (`Ideal.fJumpingNumbers`), and $F$-pure thresholds (`Ideal.fPureThreshold`) on Noetherian rings with flat and finite Frobenius in prime characteristic `p`, following Blickle–Mustață–Smith (*Michigan Math. J.* **57**, 2008; *Trans. Amer. Math. Soc.* **361**, 2009) and Hara–Takagi (*Nagoya Math. J.* **175**, 2004).

**Main declarations**

- `Ideal.frobeniusRoot`, `Ideal.le_bracketPow_iff_frobeniusRoot_le`, `Ideal.frobeniusRoot_bracketPow_eq_self`, `Ideal.frobeniusRoot_frobeniusRoot`, `Ideal.frobeniusRoot_bracketPow_mul`, `Ideal.map_frobeniusRoot_localizationAway`, `Ideal.map_frobeniusRoot_finiteField_tensor`: Frobenius roots, Cartier-splitting Galois connection, iteration, Skoda projection, localization, and finite-field base change.
- `Ideal.testIdeal`, `Ideal.frobeniusRoot_pow_ceil_mono`, `Ideal.exists_forall_ge_testIdeal_eq`, `Ideal.testIdeal_span_le_of_mem_pow`, `Ideal.testIdeal_span_singleton_sub_one`, `Ideal.frobeniusRoot_testIdeal_mul_char`, `Ideal.exists_gt_testIdeal_eq_of_pos`, `Ideal.exists_gt_testIdeal_zero_eq_top`: generalized test ideals, Noetherian stabilization, ideal-power comparison, Skoda principal shift, `p`-scaling, and right-continuity.
- `Ideal.IsFJumpingNumber`, `Ideal.fJumpingNumbers`, `Ideal.fPureThreshold`, `Ideal.mem_fJumpingNumbers_span_singleton_iff_exists_fThreshold`, `Ideal.mul_char_mem_fJumpingNumbers`, `Ideal.pow_char_mul_mem_fJumpingNumbers`, `Ideal.mem_fJumpingNumbers_span_singleton_sub_one_iff`: $F$-jumping numbers, equivalence with positive $F$-thresholds (BMS1 Cor. 2.30), `p`-scaling, and integer shift.

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*; [Hara & Takagi 2004](https://doi.org/10.1017/s0027763000008904), *On a generalization of test ideals*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*


### Discreteness, Rationality, and Explicit Formulas for $F$-Jumping Numbers and $F$-Pure Thresholds

`PaperLib.RingTheory.Frobenius.TestIdealDiscreteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/TestIdealDiscreteness.lean) · 19 public theorems · 2 definitions · 894 lines

This module develops boundary, coordinate, sharpness, and explicit hypersurface results for $F$-jumping numbers and $F$-pure thresholds together with the hypersurface discreteness and rationality theorem of Blickle–Mustață–Smith (2009), all proved under standard Lean axioms:

1. **Boundary cases and complete coordinate spectrum under standard Lean axioms**:
- `PaperLib.Ideal.fJumpingNumbers_top_eq_empty` and `PaperLib.Ideal.fJumpingNumbers_bot_eq_empty`: sharpness of `I ≠ ⊤` and `I ≠ ⊥` for existence of $F$-jumping numbers.
- `PaperLib.Polynomial.testIdeal_span_X_eq_top_of_lt_one`, `PaperLib.Polynomial.mem_fJumpingNumbers_span_X`, `PaperLib.Polynomial.fPureThreshold_span_X`, `PaperLib.Polynomial.fJumpingNumbers_span_X`, `PaperLib.Polynomial.fJumpingNumbers_span_X_locallyFinite`, and `PaperLib.Polynomial.fJumpingNumbers_span_X_rat`: constructive proof that the smooth coordinate ideal `(X)` in `(ZMod p)[X]` has exact $F$-jumping number set `{1, 2, 3, ...}`, `fpt(X) = 1`, rationality, and bounded-interval finiteness.
2. **Non-Noetherian sharpness counterexample under standard Lean axioms**:
- `PaperLib.AddMonoidAlgebra.frobenius_bijective_nnrat`, `PaperLib.AddMonoidAlgebra.fJumpingNumbers_span_single_one_nnrat`, and `PaperLib.AddMonoidAlgebra.not_locallyFinite_fJumpingNumbers_span_single_one_nnrat`: over the non-Noetherian perfect monoid algebra `(ZMod p)[x^{ℚ≥0}]` (whose Frobenius endomorphism is bijective, hence both flat and finite), the principal ideal `(x)` has $F$-jumping number set `(0, ∞)`, demonstrating that `[IsNoetherianRing R]` is strictly necessary for both local finiteness and rationality.
3. **Hypersurface discreteness and rationality on general $F$-finite regular rings (BMS 2009)**:
- `PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_locallyFinite` (Blickle–Mustață–Smith, *Trans. Amer. Math. Soc.* **361** (2009), no. 12, 6549–6565, Theorem 1.1): bounded-interval finiteness of `(Ideal.span {g}).fJumpingNumbers p` on an arbitrary Noetherian $F$-finite regular ring `R` of prime characteristic `p`, proved under standard Lean axioms via `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.HypersurfaceDiscreteness`, together with its rationality and scheme-level corollaries (`PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_rat`, `PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_discrete_and_rat`, and `PaperLib.AlgebraicGeometry.Scheme.fJumpingNumbers_locallyPrincipal_discrete_and_rat`). For arbitrary (non-principal) ideals on regular $F$-finite rings essentially of finite type over an $F$-finite field (Blickle–Mustață–Smith, *Michigan Math. J.* **57** (2008), 43–61, Theorem 3.1), see the standard-Lean-axioms theorems in `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.GaugeBounded` and `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation`.
4. **Explicit two-variable hypersurface $F$-pure thresholds under standard Lean axioms**:
- `PaperLib.MvPolynomial.mtw_fPureThreshold_cusp` (Mustață–Takagi–Watanabe 2005, Example 4.3), `PaperLib.MvPolynomial.hernandez_fPureThreshold_five_four` (Hernández 2015, Theorem 3.1), `PaperLib.MvPolynomial.mtw_fPureThreshold_deformed_four_five` (Mustață–Takagi–Watanabe 2005, Example 4.5), and `PaperLib.MvPolynomial.fPureThreshold_five_four_lt_deformed_of_mod_twenty_eq_nineteen`: exact $F$-pure threshold formulas proved under standard Lean axioms via `PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.DiagonalThreshold`.

**Main results**

- `PaperLib.Ideal.fJumpingNumbers_top_eq_empty`, `PaperLib.Ideal.fJumpingNumbers_bot_eq_empty`
- `PaperLib.Polynomial.testIdeal_span_X_eq_top_of_lt_one`, `PaperLib.Polynomial.mem_fJumpingNumbers_span_X`, `PaperLib.Polynomial.fPureThreshold_span_X`, `PaperLib.Polynomial.fJumpingNumbers_span_X`, `PaperLib.Polynomial.fJumpingNumbers_span_X_locallyFinite`, `PaperLib.Polynomial.fJumpingNumbers_span_X_rat`
- `PaperLib.AddMonoidAlgebra.frobenius_bijective_nnrat`, `PaperLib.AddMonoidAlgebra.fJumpingNumbers_span_single_one_nnrat`, `PaperLib.AddMonoidAlgebra.not_locallyFinite_fJumpingNumbers_span_single_one_nnrat`
- `PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_locallyFinite`, `PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_rat`, `PaperLib.Ideal.bms_fJumpingNumbers_span_singleton_discrete_and_rat`, `PaperLib.AlgebraicGeometry.Scheme.fJumpingNumbers_locallyPrincipal_discrete_and_rat`
- `PaperLib.MvPolynomial.mtw_fPureThreshold_cusp`, `PaperLib.MvPolynomial.hernandez_fPureThreshold_five_four`, `PaperLib.MvPolynomial.mtw_fPureThreshold_deformed_four_five`, `PaperLib.MvPolynomial.fPureThreshold_five_four_lt_deformed_of_mod_twenty_eq_nineteen`

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms via PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.HypersurfaceDiscreteness (Blickle–Mustață–Smith 2009, Theorem 1.1). (1 declaration; Blickle, Mustață & Smith 2009)
- *theorem, exact match* — Standard-Lean-axioms boundary, coordinate, non-Noetherian sharpness results, and hypersurface rationality and scheme-level locally principal corollaries. (14 declarations; Blickle, Mustață & Smith 2008; Blickle, Mustață & Smith 2009)
- *theorem, exact match* — Proved under standard Lean axioms via Lucas-theorem binomial analysis in PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.DiagonalThreshold. (3 declarations; Mustață, Takagi & Watanabe 2009; Takagi & Watanabe 2004)
- *theorem, exact match* — Proved under standard Lean axioms via Lucas-theorem binomial analysis in PaperLib.RingTheory.Frobenius.CartierJumpingFoundation.DiagonalThreshold. (2 declarations; Hernández 2014)

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Mustață, Takagi & Watanabe 2009](https://doi.org/10.4171/009-1/22), *F-thresholds and Bernstein–Sato Polynomials*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*; [Hernández 2014](https://doi.org/10.1090/s0002-9939-2014-12260-x), *F-invariants of diagonal hypersurfaces*


### $F$-Pure Thresholds, Finite-Field Base Change, and Scheme-Level Test Ideals

`PaperLib.RingTheory.Frobenius.TestIdealScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Frobenius/TestIdealScheme.lean) · 33 public theorems · 5 definitions · 826 lines

Flags: 1 formalization caveat

This module extends `PaperLib.RingTheory.Frobenius.TestIdeal` with:

- Positivity, attainment, and the forbidden interval `(a / p^e, a / (p^e - 1))` for the $F$-pure threshold (`Ideal.fPureThreshold_spec`, `Ideal.fPureThreshold_notMem_Ioo`, BMS2 Prop. 4.3).
- Commutation of `Ideal.testIdeal` with ring isomorphisms, localization (`Localization.Away r`), and tensor products over finite extensions of finite fields (`k' ⊗[k] R`), together with equality of $F$-jumping numbers and $F$-pure thresholds (Hara–Takagi Thm. 3.3 / Mustață Prop. 2.1).
- Scheme-level generalized test ideal sheaves (`AlgebraicGeometry.Scheme.testIdeal`), $F$-jumping numbers (`AlgebraicGeometry.Scheme.fJumpingNumbers`), and $F$-pure thresholds (`AlgebraicGeometry.Scheme.fPureThreshold`), with affine agreement and open-cover union formulas.

**Main declarations**

- `Ideal.fPureThreshold_spec`, `Ideal.fPureThreshold_pos`, `Ideal.fPureThreshold_mem_fJumpingNumbers`, `Ideal.fPureThreshold_le_iff_testIdeal_ne_top`, `Ideal.fPureThreshold_notMem_Ioo`
- `Ideal.map_testIdeal_ringEquiv`, `Ideal.map_testIdeal_localizationAway`, `Ideal.map_testIdeal_finiteField_tensor`, `Ideal.fJumpingNumbers_finiteField_tensor`, `Ideal.fPureThreshold_finiteField_tensor`
- `AlgebraicGeometry.Scheme.testIdeal`, `AlgebraicGeometry.Scheme.ideal_testIdeal_eq`, `AlgebraicGeometry.Scheme.IsFJumpingNumber`, `AlgebraicGeometry.Scheme.fJumpingNumbers`, `AlgebraicGeometry.Scheme.fPureThreshold`, `AlgebraicGeometry.Scheme.fJumpingNumbers_eq_of_isAffine`, `AlgebraicGeometry.Scheme.fPureThreshold_eq_of_isAffine`, `AlgebraicGeometry.Scheme.fJumpingNumbers_eq_iUnion_of_iSup_eq_top`

**Sources**: [Huneke 1996](https://doi.org/10.1090/cbms/088), *Tight Closure and Its Applications*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Blickle, Mustață & Smith 2008](https://doi.org/10.1307/mmj/1220879396), *Discreteness and rationality of F-thresholds*; [Blickle, Mustață & Smith 2009](https://doi.org/10.1090/s0002-9947-09-04719-9), *F-thresholds of hypersurfaces*; [Hara & Takagi 2004](https://doi.org/10.1017/s0027763000008904), *On a generalization of test ideals*; [Takagi & Watanabe 2004](https://doi.org/10.1016/j.jalgebra.2004.07.011), *On F-pure thresholds*


