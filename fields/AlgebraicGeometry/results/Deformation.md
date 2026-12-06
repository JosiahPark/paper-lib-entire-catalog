# Deformation

Area `PaperLib.AlgebraicGeometry.Deformation` of DeepMind's PaperLib: 11 modules, 568 public theorems, 208 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinianThickening` | 40 | Artinian Coefficient Algebras, Square-Zero Extensions, and Affine Infinitesimal Thickenings |
| `CotangentWitt` | 60 | Illusie Cotangent Obstructions, Frobenius Differentials, and Length-Two Witt Extensions |
| `CuspVersal` | 68 | Versal Cusp Deformations, Double-Cover Presentations, Weierstrass Fibers, and Tjurina Strata |
| `CyclicCoverDescent` | 47 | Cyclic Cover Descent, Obstruction Traces, and Twisted Rigidity |
| `FormalAlgebraization` | 27 | Grothendieck's Existence / Formal Algebraization Theorem (ÉGA III₁ Thm. 5.4.5) |
| `FormalTower` | 61 | Infinitesimal Subscheme Towers, Adic Formal Deformations, and Henselian Kummer Covers |
| `InfinitesimalLifting` | 50 | Infinitesimal Lifting, Obstructed Additive Torsors, and Scaled-Trace Splittings |
| `KuranishiRigidity` | 72 | Pointed Kuranishi Germs, Zero-Dimensional Tensor Products, and Equivariant Rigidity |
| `LocallyTrivial` | 13 | Infinitesimal Scheme Deformations and Locally Trivial Deformation Functors |
| `SchlessingerFunctor` | 47 | Schlessinger Conditions, Tangent Vector Spaces, and Point-Deformation Functors |
| `TacnodeVersal` | 83 | Caporaso–Harris Versal Deformations of $m$-Tacnodes, Discriminant Bijection, and Jet Filtrations |

### Artinian Coefficient Algebras, Square-Zero Extensions, and Affine Infinitesimal Thickenings

`PaperLib.AlgebraicGeometry.Deformation.ArtinianThickening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/ArtinianThickening.lean) · 40 public theorems · 11 definitions · 720 lines

This module develops the algebraic, topological, and affine scheme-theoretic foundations of infinitesimal deformation theory over the Artinian coefficient category `TauCeti.Deformation.ArtinLocalAlg W k` and scheme thickenings `TauCeti.AlgebraicGeometry.IsThickening` / `TauCeti.AlgebraicGeometry.IsFirstOrderThickening`:

1. **Local-ring jet quotients and $p$-typical Witt vector residue algebras** (`IsLocalRing`, `WittVector`): locality of `W ⧸ maximalIdeal W ^ (n + 1)` for every commutative local ring `W` (`instIsLocalRingQuotientMaximalIdealPow`), Artinianity when `W` is Noetherian (`instIsArtinianRingQuotientMaximalIdealPow`), the `(WittVector p R)`-algebra structure on `R` via the zeroth Witt coordinate (`instAlgebraConstantCoeff`, in scope `WittVector.ConstantCoeff`), and equality of `RingHom.ker WittVector.constantCoeff` with `maximalIdeal (WittVector p k)` over a perfect field `k` of characteristic `p` (`ker_constantCoeff_eq_maximalIdeal`).
2. **Nilpotency, adic completeness, Henselianity, square-zero extensions, and jet towers** (`TauCeti.Deformation.ArtinLocalAlg`): nilpotency of the maximal and augmentation ideals, maximal-adic completeness (`instIsAdicCompleteMaximalIdeal`) and Henselianity (`instHenselianLocalRing`), the residue-field `W`-algebra isomorphism (`residueFieldAlgEquiv`), nilpotency of morphism kernels (`ker_hom_le_maximalIdeal`, `isNilpotent_ker_hom`), square-zero extensions (`IsSquareZeroHom`) and their implication from `IsSmallExtension`, positive (`dualNumbers`) and negative (`cubeAlg`) `[Nontrivial]` witnesses, local-ring jet quotients (`jetQuotient`, `jetTransition`), and mixed-characteristic $p$-typical Witt vector jet quotients (`wittJet`, `wittJetTransition`).
3. **Contravariant affine scheme thickenings** (`specAug`, `specMap`, `specStruct`): the canonical special-fiber thickening `Spec k ⟶ Spec A` (`instIsThickeningSpecAug`), functoriality and structural compatibility over `Spec W`, the exact characterizations `IsThickening (specMap f) ↔ Function.Surjective f.hom.left.hom` and `IsFirstOrderThickening (specMap f) ↔ IsSquareZeroHom f`, and `[Nontrivial]` first-order thickening witnesses on `dualNumbers` and `cubeAlg`.

**Main declarations**

- `IsLocalRing.instIsLocalRingQuotientMaximalIdealPow`, `IsLocalRing.instIsArtinianRingQuotientMaximalIdealPow`, `WittVector.instAlgebraConstantCoeff`, `WittVector.algebraMap_eq_constantCoeff`, `WittVector.algebraMap_apply`, `WittVector.ker_constantCoeff_eq_maximalIdeal`.
- `TauCeti.Deformation.ArtinLocalAlg.isNilpotent_maximalIdeal`, `TauCeti.Deformation.ArtinLocalAlg.isNilpotent_ker_augmentation`, `TauCeti.Deformation.ArtinLocalAlg.isNilpotent_of_mem_maximalIdeal`, `TauCeti.Deformation.ArtinLocalAlg.instIsAdicCompleteMaximalIdeal`, `TauCeti.Deformation.ArtinLocalAlg.instHenselianLocalRing`, `TauCeti.Deformation.ArtinLocalAlg.residueFieldAlgEquiv`, `TauCeti.Deformation.ArtinLocalAlg.ker_hom_le_maximalIdeal`, `TauCeti.Deformation.ArtinLocalAlg.isNilpotent_ker_hom`.
- `TauCeti.Deformation.ArtinLocalAlg.IsSquareZeroHom`, `TauCeti.Deformation.ArtinLocalAlg.isSquareZeroHom_iff`, `TauCeti.Deformation.ArtinLocalAlg.IsSmallExtension.isSquareZeroHom`, `TauCeti.Deformation.ArtinLocalAlg.instIsSquareZeroHomId`, `TauCeti.Deformation.ArtinLocalAlg.instIsSquareZeroHomToResidueDualNumbers`, `TauCeti.Deformation.ArtinLocalAlg.ker_toResidue_dualNumbers_ne_bot`, `TauCeti.Deformation.ArtinLocalAlg.cubeAlg`, `TauCeti.Deformation.ArtinLocalAlg.not_isSquareZeroHom_toResidue_cubeAlg`.
- `TauCeti.Deformation.ArtinLocalAlg.jetQuotient`, `TauCeti.Deformation.ArtinLocalAlg.jetTransition`, `TauCeti.Deformation.ArtinLocalAlg.instIsSquareZeroHomJetTransition`, `TauCeti.Deformation.ArtinLocalAlg.wittJet`, `TauCeti.Deformation.ArtinLocalAlg.wittJetTransition`, `TauCeti.Deformation.ArtinLocalAlg.instIsSquareZeroHomWittJetTransition`.
- `TauCeti.Deformation.ArtinLocalAlg.specAug`, `TauCeti.Deformation.ArtinLocalAlg.specMap`, `TauCeti.Deformation.ArtinLocalAlg.specStruct`, `TauCeti.Deformation.ArtinLocalAlg.instIsThickeningSpecAug`, `TauCeti.Deformation.ArtinLocalAlg.isThickening_specMap_of_surjective`, `TauCeti.Deformation.ArtinLocalAlg.isThickening_specMap_iff`, `TauCeti.Deformation.ArtinLocalAlg.instIsFirstOrderThickeningSpecMap`, `TauCeti.Deformation.ArtinLocalAlg.isFirstOrderThickening_specMap_iff`, `TauCeti.Deformation.ArtinLocalAlg.instIsFirstOrderThickeningSpecAugDualNumbers`, `TauCeti.Deformation.ArtinLocalAlg.not_isFirstOrderThickening_specAug_cubeAlg`.

**Literature-linked results**

- *theorem, close match* — Proves nilpotency of maximal ideals and augmentation kernels in Artin local algebras and characterizes affine scheme thickenings and first-order thickenings. (4 declarations; Schlessinger 1968; Grothendieck & Dieudonné 1971; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Illusie Cotangent Obstructions, Frobenius Differentials, and Length-Two Witt Extensions

`PaperLib.AlgebraicGeometry.Deformation.CotangentWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/CotangentWitt.lean) · 60 public theorems · 14 definitions · 998 lines

This module develops Illusie's algebraic cotangent morphism-lifting obstruction and its vanishing criterion, the Hom-tensor base-change linear equivalence along `IsBaseChange`, vanishing of derivations and Kähler differentials on $p$-th powers and along characteristic-$p$ Frobenius morphisms, the derivation-torsor bijection on algebra-lift fibers of arbitrary square-zero extensions (`TauCeti.SquareZeroExtension`), and the canonical length-two Witt square-zero $\mathbb{Z}$-algebra extension $0 \to F_* S \xrightarrow{V} W_2(S) \xrightarrow{R_W} S \to 0$.

**Main declarations**

- `Algebra.cotangentLiftObstruction`, `Algebra.cotangentLiftObstructionClass`, `Algebra.cotangentLiftObstructionClass_congr`, `Algebra.cotangentLiftObstructionClass_eq_zero_iff`, `Algebra.cotangentSectionObstruction_eq_of_df_eq_zero`, `Algebra.cotangentLiftObstructionClass_evenIdeal_id_ne_zero`, `Algebra.nontrivial_cotangentLiftObstructionQuotient_evenIdeal`, and `Algebra.exists_ne_zero_cotangentLiftObstructionClass_evenIdeal_eq_zero`: Illusie's cotangent lift obstruction map and residue class, torsor shift identities, vanishing criterion, source-lift independence when $df = 0$, and non-degenerate obstructed and unobstructed arithmetic witnesses over $\mathbb{Z}$.
- `IsBaseChange.liftLinearEquiv`: the $R'$-linear Hom-tensor adjunction isomorphism $\mathrm{Hom}_R(L, M') \simeq_{R'} \mathrm{Hom}_{R'}(L', M')$ associated to `IsBaseChange R' j`.
- `Derivation.apply_pow_charP`, `KaehlerDifferential.D_pow_charP`, `KaehlerDifferential.map_eq_zero_of_forall_exists_pow_charP`, `TruncatedWittVector.FrobeniusTwist`, `KaehlerDifferential.map_frobenius_eq_zero`, and `KaehlerDifferential.mapBaseChange_frobenius_eq_zero`: Frobenius-twisted commutative rings $F_* S$ and vanishing of derivations and Kähler differentials on $p$-th powers and Frobenius pullbacks.
- `SquareZeroExtension.algLiftFiberEquiv`: bijection between `Derivation A P₀ M` and the fiber of $A$-algebra lifts of $P_0 \to B$ into a square-zero extension `E` around a base lift.
- `TruncatedWittVector.coeffZeroHom`, `TruncatedWittVector.coeffZeroHom_surjective`, `TruncatedWittVector.verschiebungOne`, `TruncatedWittVector.verschiebungOne_injective`, `TruncatedWittVector.exact_verschiebungOne_coeffZeroHom`, `TruncatedWittVector.mul_verschiebungOne_charP`, `TruncatedWittVector.ker_coeffZeroHom_sq_eq_bot`, `TruncatedWittVector.wittTwoSquareZeroExtension`, `TruncatedWittVector.wittAlgLiftFiberEquiv`, `TruncatedWittVector.isEmpty_splitting_wittTwo_zmod`, and `TruncatedWittVector.nontrivial_wittAlgLiftFiber_polynomial`: the length-two Witt square-zero $\mathbb{Z}$-algebra extension $W_2(S) \twoheadrightarrow S$, its derivation-torsor lift fibers, non-splitting over $\mathbb{Z}/p\mathbb{Z}$, and nontrivial polynomial lift fibers.

**Literature-linked results**

- *theorem, close match* — Establishes vanishing criteria for cotangent lift obstructions, non-splitting of W_2(𝔽_p) → 𝔽_p, and derivation-torsor parameterizations of W_2-lifts. (3 declarations; Illusie 1971; Lichtenbaum & Schlessinger 1967)

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Versal Cusp Deformations, Double-Cover Presentations, Weierstrass Fibers, and Tjurina Strata

`PaperLib.AlgebraicGeometry.Deformation.CuspVersal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/CuspVersal.lean) · 68 public theorems · 28 definitions · 1,491 lines

This module develops the commutative-algebraic elimination theory, flat double-cover presentation, short-Weierstrass coordinate bridge, Tjurina / Jacobian algebra stratification, central cusp normalization, universal two-parameter total space, and field smoothness characterization of the planar $A_2$ versal cusp unfolding $F_{s, t}(x, y) = y^2 - x^3 - s x - t$ over a commutative ring $R$, proved unconditionally under standard Lean axioms:

1. **Versal cusp polynomial, Jacobian singular locus, and discriminant**: formal partial derivatives $\partial_{X_0}\mathcal{F}_{s, t} = -3 X_0^2 - s$ and $\partial_{X_1}\mathcal{F}_{s, t} = 2 X_1$, elimination to $4 s^3 + 27 t^2 = 0$ when $2 \in R^\times$, exact characterization at the central cusp $(s, t) = (0, 0)$ and nodal stratum $s \in R^\times$, root multiplicity $3$ of $\Delta(0)(X) = 4 X^3$ at $X = 0$, and field solvability when $\mathrm{char}(K) \neq 2, 3$.
2. **Nominal wrapper fiber algebra and flat double-cover presentation**: the nominal wrapper $R$-algebra `CuspFiberAlg s t`, its quotient isomorphism `cuspFiberAlgEquivQuot`, the scoped $R[X]$-algebra structure via $X \mapsto \bar{X}_0$, the monic quadratic presentation $A_{s, t} \simeq_{R[X]} \mathrm{AdjoinRoot}(Y^2 - (X^3 + s X + t))$ built via `PaperLib.RingTheory.MvPolynomial.bivarAlgEquivAdjoinRoot`, rank-$2$ power basis, and freeness, finiteness, and flatness over $R[X]$ and $R$.
3. **Weierstrass curve bridge and domain property**: identification with Mathlib's `WeierstrassCurve R` model $W_{s, t} = (0, 0, 0, s, t)$, short-normal-form discriminant $\Delta(W_{s, t}) = -16(4 s^3 + 27 t^2)$, ellipticity criterion, affine nonsingularity bridge, isomorphism `A_{s, t} ≃ₐ[R] (cuspWeierstrass s t).toAffine.CoordinateRing`, and `IsDomain` for every fiber over an integral domain $R$.
4. **Tjurina stratification, central normalization, universal total space, and smoothness TFAE**: Jacobian-to-Tjurina algebra equivalence $R[X_0, X_1] / J_{s, t} \simeq_R R[X] / \langle 3 X^2 + s,\, 2 s X + 3 t \rangle$ for $2, 3 \in R^\times$, the central $A_2$ cusp quotient $\mathrm{AdjoinRoot}(X^2)$ of rank $2$, the injective non-surjective normalization `CuspFiberAlg 0 0 →ₐ[R] R[X]` sending $(\bar{X}_0, \bar{X}_1) \mapsto (X^2, X^3)$, the nodal $A_1$ quotient $R$ of rank $1$, the unit-ideal criterion on the smooth locus, the universal total-space isomorphism over $R[S_0, S_1]$, and the four-way field smoothness TFAE.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Deformation.cuspVersalEval`, `PaperLib.AlgebraicGeometry.Deformation.cuspVersalMvPoly`, `PaperLib.AlgebraicGeometry.Deformation.IsCuspSingularPoint`, `PaperLib.AlgebraicGeometry.Deformation.cuspDiscriminantPoly`: versal cusp evaluation, formal polynomial, Jacobian singular-point predicate, and discriminant polynomial.
- `PaperLib.AlgebraicGeometry.Deformation.CuspFiberAlg`, `PaperLib.AlgebraicGeometry.Deformation.cuspFiberMk`, `PaperLib.AlgebraicGeometry.Deformation.cuspFiberAlgEquivQuot`, `PaperLib.AlgebraicGeometry.Deformation.cuspBranchAlgHom`, `PaperLib.AlgebraicGeometry.Deformation.cuspQuadPoly`, `PaperLib.AlgebraicGeometry.Deformation.cuspFiberAdjoinRootAlgEquiv`, `PaperLib.AlgebraicGeometry.Deformation.cuspFiberBasis`: opaque fiber algebra, quotient map and equivalence, $R[X]$-branch map with scoped module instances, quadratic polynomial, and rank-$2$ $R[X]$-basis.
- `PaperLib.AlgebraicGeometry.Deformation.cuspWeierstrass`, `PaperLib.AlgebraicGeometry.Deformation.cuspFiberAlgEquivWeierstrass`: short Weierstrass curve model and affine coordinate ring isomorphism.
- `PaperLib.AlgebraicGeometry.Deformation.cuspJacobianIdeal`, `PaperLib.AlgebraicGeometry.Deformation.cuspTjurinaIdeal`, `PaperLib.AlgebraicGeometry.Deformation.cuspJacobianQuotEquivTjurina`, `PaperLib.AlgebraicGeometry.Deformation.cuspJacobianQuotZeroEquivAdjoinRoot`, `PaperLib.AlgebraicGeometry.Deformation.cuspCentralNormalizationHom`, `PaperLib.AlgebraicGeometry.Deformation.cuspJacobianQuotNodalEquiv`, `PaperLib.AlgebraicGeometry.Deformation.cuspUniversalAlgEquiv`: Jacobian and Tjurina ideals, stratum isomorphisms, central normalization, and universal total-space isomorphism.

**Main results**

- `PaperLib.AlgebraicGeometry.Deformation.cuspDiscriminant_eq_zero_of_isCuspSingularPoint`, `PaperLib.AlgebraicGeometry.Deformation.isCuspSingularPoint_zero_iff`, `PaperLib.AlgebraicGeometry.Deformation.isCuspSingularPoint_iff_of_isUnit`, `PaperLib.AlgebraicGeometry.Deformation.exists_isCuspSingularPoint_iff`, `PaperLib.AlgebraicGeometry.Deformation.rootMultiplicity_cuspDiscriminantPoly_zero`: Jacobian elimination, stratum characterizations, field solvability, and discriminant multiplicity $3$.
- `PaperLib.AlgebraicGeometry.Deformation.moduleFree_polynomial_cuspFiberAlg`, `PaperLib.AlgebraicGeometry.Deformation.moduleFinite_polynomial_cuspFiberAlg`, `PaperLib.AlgebraicGeometry.Deformation.moduleFlat_polynomial_cuspFiberAlg`, `PaperLib.AlgebraicGeometry.Deformation.moduleFlat_cuspFiberAlg`, `PaperLib.AlgebraicGeometry.Deformation.finrank_polynomial_cuspFiberAlg`: freeness, finiteness, flatness over $R[X]$ and $R$, and rank $2$ over $R[X]$.
- `PaperLib.AlgebraicGeometry.Deformation.isElliptic_cuspWeierstrass_iff`, `PaperLib.AlgebraicGeometry.Deformation.cuspWeierstrass_nonsingular_iff`, `PaperLib.AlgebraicGeometry.Deformation.isDomain_cuspFiberAlg`: Weierstrass ellipticity, affine nonsingularity, and integral-domain property of every fiber over an integral domain.
- `PaperLib.AlgebraicGeometry.Deformation.finrank_cuspJacobianQuot_zero`, `PaperLib.AlgebraicGeometry.Deformation.cuspCentralNormalizationHom_injective`, `PaperLib.AlgebraicGeometry.Deformation.X_notMem_range_cuspCentralNormalizationHom`, `PaperLib.AlgebraicGeometry.Deformation.finrank_cuspJacobianQuot_nodal`, `PaperLib.AlgebraicGeometry.Deformation.cuspJacobianIdeal_eq_top_iff_isUnit`, `PaperLib.AlgebraicGeometry.Deformation.subsingleton_cuspJacobianQuot_iff_isUnit`, `PaperLib.AlgebraicGeometry.Deformation.cuspVersal_smooth_tfae`: $A_2$/$A_1$/smooth stratification, normalization properties, and four-way field smoothness TFAE.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*


### Cyclic Cover Descent, Obstruction Traces, and Twisted Rigidity

`PaperLib.AlgebraicGeometry.Deformation.CyclicCoverDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/CyclicCoverDescent.lean) · 47 public theorems · 11 definitions · 803 lines

This module develops three reusable categorical and algebraic deformation-theoretic tools:

1. **Simple-object cyclic cover descent** (`HasScalarEnd`, `iteratedTwistIso`, `HasCyclicCoverLift`, `hasCyclicCoverLift_iff_nonempty_iso`): in an `A`-linear category `C`, given an `A`-linear autoequivalence `L : C ≌ C` with trivialization `σ : PaperLib.CategoryTheory.Functor.iter L.functor n ≅ 𝟭 C`, an object `E` with scalar endomorphisms (`HasScalarEnd A E`) admits a coherent cyclic-cover lift whenever `E ≅ L.functor.obj E` and `Aˣ` admits `n`-th roots. We specialize to Henselian local rings with algebraically closed residue field and to `ArtinLocalAlg W k`, and establish a sharpness counterexample over `ℚ` at `n = 2`.
2. **Obstruction trace cancellation and finite-degree pullback descent** (`eq_zero_of_injective_pullback_and_trace_split`): over a commutative ring `R` in which the degree `m` is a unit, proves simultaneous vanishing of an element `x` and a family `w` from injective `pullback`, injective componentwise `trace`, zero trace sum, and constant traces, accompanied by three sharp `[Nontrivial]` counterexamples dropping each hypothesis in turn.
3. **Twisted deformation functor rigidity and DVR Brauer pullback specialization** (`twistedDefFunctor`, `twistedDefForget`, `twistedDefForgetIso`, `isIso_twistedDefForget_of_bijective_res`, `brauer_pullback_special_eq_of_dvr_iso`): proves that twisting a pointed deformation functor `DefX : ArtinLocalAlg W k ⥤ Type w` by a fiberwise coefficient system whose augmentation restrictions are bijective leaves the deformation functor naturally isomorphic via the forgetful morphism, exhibits positive and negative `[Nontrivial]` witnesses on `maximalIdealFunctor`, and derives DVR Brauer pullback specialization along injective generic-fiber restriction.

**Main declarations (in `PaperLib.AlgebraicGeometry.Deformation`)**

- `HasScalarEnd`, `HasScalarEnd.endRingEquiv`, `HasScalarEnd.autEquivUnits`, `hasScalarEnd_moduleCat_self`, `not_hasScalarEnd_moduleCat_prod`.
- `unitSmulIso`, `scaleIdNatIso`, `iteratedTwistIso`, `iteratedTwistIso_unitSmulIso_hom`, `HasCyclicCoverLift`, `hasCyclicCoverLift_iff_nonempty_iso`, `hasCyclicCoverLift_iff_of_henselianLocalRing`, `hasCyclicCoverLift_iff_of_artinLocalAlg`, `not_hasCyclicCoverLift_rat_scale_two`.
- `eq_zero_of_isUnit_card_sum_eq_zero`, `eq_zero_of_injective_pullback_and_trace_split`, `exists_counterexample_obstruction_trace_not_isUnit`, `exists_counterexample_obstruction_trace_not_injective_pullback`, `exists_counterexample_obstruction_trace_not_injective_trace`.
- `twistedDefFunctor`, `twistedDefForget`, `isIso_twistedDefForget_of_bijective_res`, `twistedDefForgetIso`, `isIso_twistedDefForget_maximalIdealFunctor_const`, `not_isIso_twistedDefForget_maximalIdealFunctor_ring`, `brauer_pullback_special_eq_of_dvr_iso`, `exists_counterexample_brauer_pullback_not_injective`.

**Literature-linked results**

- *theorem, close match* — Proves Henselian and Artinian cyclic-cover lifting criteria, twisted deformation forgetful equivalences, and DVR special-fiber pullback comparisons. (4 declarations; Artin, Grothendieck & Verdier 1972; Sernesi 2006; Artin 1969)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*


### Grothendieck's Existence / Formal Algebraization Theorem (ÉGA III₁ Thm. 5.4.5)

`PaperLib.AlgebraicGeometry.Deformation.FormalAlgebraization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/FormalAlgebraization.lean) · 27 public theorems · 40 definitions · 1,419 lines

Grothendieck (1961) §5.4 & Illusie (1971): Mittag–Leffler, `artinRees_pow_inf_eq_pow_smul`, `FormalCoherentSystem`, `grothendieck_formal_algebraization`, witnesses, and counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMittagLefflerSystem`, `isMittagLefflerSystem_of_isArtinian`, `isArtinian_of_finite_of_pow_smul_eq_bot`, `isMittagLefflerSystem_of_finite_quotient_maximalIdeal_pow`, `exact_adicProjectiveLimitMap_of_isMittagLeffler`, `artinRees_pow_inf_eq_pow_smul`, `isBaseChange_quotient_of_surjective_ker`, `bijective_linearMap_adicReduction`, `FormalGradedRing`, `FormalCoherentModule`, `FormalCoherentSystem`, `FormalCoherentHom`, `FormalProjectiveTower`, `gradedLimitSub`, `gradedLimitEquiv`, `IsGradedTransition`, `degTransition`, `IsAdic`, `IsDegOneGeneratedZero`, `limitGradeSub`, `limitRing`, `limitRing_compat`, `limitGrade`, `gradedAlgebraLimitGrade`, `limitGradeEquiv`, `limitProj`, `limitGradeEquiv_apply`, `quotAlgebra`, `quotGrade`, `gradedAlgebraQuotGrade`, `asCoherentSystem`, `twist`, `levelSheaf`, `IsGradedSemilinear`, `degTransition`, `IsAdicCoherent`, `twist_isAdicCoherent`, `limitGradeSub`, `limitModule`, `limitGrade` …

**Literature-linked results**

- *theorem, close match* — Proves Mittag–Leffler exactness, Artin–Rees comparison, complete Hom rigidity, Nakayama lifting of homogeneous generators, Serre twisting surjectivity on projective space, and the graded-coordinate-ring realization of Grothendieck's Existence / Formal Algebraization Theorem (EGA III_1 §5.4 Thm. 5.4.5): projective algebraization via Proj(S_∞), full faithfulness on graded module homomorphisms, and essential surjectivity with levelwise module and sheaf recovery. (22 declarations; Grothendieck 1961; Illusie 1971)
- *theorem, related* — Closed ground witnesses on P^1_{Z_2} and P^2_{Q[[X]]} (via mvPolyFormalRing_isAdic_and_gen and grothendieck_formal_algebraization), sharpness counterexample showing failure of full adic reduction over non-complete Z_{(2)}, and witness on P^1_Q showing non-triviality of IsAmple (O_{P^1_Q} = 1 is not ample) and sharpness of serre_twist_sections_surjective at k = 0, m = -2. (5 declarations; Grothendieck 1961; Hartshorne 2009)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*


### Infinitesimal Subscheme Towers, Adic Formal Deformations, and Henselian Kummer Covers

`PaperLib.AlgebraicGeometry.Deformation.FormalTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/FormalTower.lean) · 61 public theorems · 20 definitions · 1,036 lines

Global and affine tower infrastructure for formal deformation theory on schemes, two-chart Čech module gluing and cohomology, and equivariant Kummer cyclic cover re-trivialization:

1. **Adic thickening functors and formal-completion towers** (`TauCeti.AlgebraicGeometry.AdicThickeningSystem`, `AlgebraicGeometry.Scheme`): functor `toFunctor : ℕ ⥤ Scheme.{u}` on `AdicThickeningSystem`, composite transition compatibility and `isFirstOrderThickening_formalCompletion_transition_iff` on `X.formalCompletion I`, and `[Nontrivial R]` origin witnesses on `Spec R[X]`.
2. **Adic formal deformation towers** (`TauCeti.AlgebraicGeometry.AdicThickeningSystem`, `TauCeti.Deformation`): `spfZeroIso`, flat Cartesian towers `FormalDeformationTower` over `(AdicThickeningSystem.spf I).X n`, `ofFlatFamily`, `baseChange` along `spfMap`, and `IsEquivariantTowerAction` / `EquivariantTowerAction`.
3. **Two-chart Čech cohomology** (`AlgebraicGeometry.Scheme.Modules`): `Γ(X, ⊤)`-linear `δ⁰`, `Ȟ⁰`, `Ȟ¹`, `twoChartCocycleMap`, and binary sheaf gluing `twoChartUnionLinearEquiv`.
4. **Henselian Kummer covers** (`HenselianLocalRing`, `TauCeti`, `TauCeti.Deformation.ArtinLocalAlg`): tame unit roots (`exists_unit_pow_eq_of_isAlgClosed`) and `rootsOfUnity n`-equivariant re-trivialization of `TauCeti.standardTameCover`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AdicThickeningSystem`: `toFunctor`, `instIsFirstOrderThickeningTransitionSucc`, `instIsThickeningToFunctorMap`, `instIsFirstOrderThickeningToFunctorMapSucc`, `isFirstOrderThickening_spf_transition_iff`, `spfZeroIso`, `spfCentralMap`.
- `AlgebraicGeometry.Scheme`: `formalCompletion.transition_toScheme`, `isFirstOrderThickening_formalCompletion_transition_iff`, `IdealSheafData.affineOriginIdealSheaf`, `IdealSheafData.instIsFirstOrderThickeningAffineOriginZeroOne`, `IdealSheafData.not_isFirstOrderThickening_affineOrigin_zero_two`.
- `TauCeti.Deformation`: `FormalDeformationTower`, `FormalDeformationTower.instIsThickeningMap`, `FormalDeformationTower.instIsFirstOrderThickeningMapSucc`, `FormalDeformationTower.ofFlatFamily`, `FormalDeformationTower.baseChange`, `IsEquivariantTowerAction`, `EquivariantTowerAction`.
- `AlgebraicGeometry.Scheme.Modules`: `instModuleTop`, `resLinearMap`, `twoChartCoboundary`, `twoChartH0`, `twoChartH1`, `twoChartCocycleMap`, `twoChartCocycleMap_surjective`, `twoChartUnionLinearEquiv`.
- `HenselianLocalRing`: `exists_unit_pow_eq_of_isAlgClosed`, `not_exists_rat_units_sq_eq_two`.
- `TauCeti`: `standardTameCoverScaleAlgHom`, `standardTameCoverScaleAlgEquiv`, `eq_standardTameCoverScaleAlgEquiv_of_map_root`, `existsUnique_standardTameCoverScaleAlgEquiv`, `standardTameCoverScaleAlgEquiv_comp_standardTameCoverAut`, `standardTameCoverProj`, `standardTameCoverDeckIso`, `exists_equivariant_standardTameCoverAlgEquiv_of_henselian`, `exists_equivariant_standardTameCoverSpecIso_of_henselian`.
- `TauCeti.Deformation.ArtinLocalAlg`: `exists_unit_pow_eq_of_isAlgClosed`, `exists_equivariant_standardTameCoverSpecIso_of_isAlgClosed`.

**Literature-linked results**

- *theorem, close match* — Establishes Spf transition properties, two-chart Čech exactness, and equivariant Henselian/Artinian re-trivialization of tame Kummer cyclic covers. (4 declarations; Grothendieck & Dieudonné 1971; Artin, Grothendieck & Verdier 1972; Artin 1969)

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*


### Infinitesimal Lifting, Obstructed Additive Torsors, and Scaled-Trace Splittings

`PaperLib.AlgebraicGeometry.Deformation.InfinitesimalLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/InfinitesimalLifting.lean) · 50 public theorems · 14 definitions · 970 lines

This module develops obstructed additive torsors and equivariant deformation-fiber comparisons, explicit $R$-linear direct-sum splittings from unit-scaled trace sections, and relative lifting of scheme morphisms along thickenings (`TauCeti.AlgebraicGeometry.IsThickening` and `TauCeti.AlgebraicGeometry.IsFirstOrderThickening`) together with affine square-zero derivation torsors.

**Main declarations**

- `TauCeti.Deformation.IsObstructedAddTorsor`, `TauCeti.Deformation.obstructedTorsorEquiv`, `TauCeti.Deformation.obstructedAddTorsor`, `TauCeti.Deformation.ObstructedTorsorHom`, `TauCeti.Deformation.ObstructedTorsorHom.IsDeformationEquivalence`, and `TauCeti.Deformation.ObstructedTorsorHom.IsDeformationEquivalence.liftEquiv`: obstructed additive torsors, equivariant comparison morphisms, and standard deformation fiber equivalences.
- `TauCeti.Deformation.sub_inv_smul_mem_ker`, `TauCeti.Deformation.traceSplittingLinearEquiv`, `TauCeti.Deformation.eq_zero_iff_traceFree_eq_zero_and_trace_eq_zero`, `TauCeti.Deformation.eq_zero_iff_trace_eq_zero_of_subsingleton_ker`, and `TauCeti.Deformation.nonempty_of_scaledSection_of_subsingleton_ker_of_trace_eq_zero`: explicit $R$-linear direct-sum splitting $E \simeq_R \ker(\mathrm{tr}) \times H$ associated to a scaled section $\mathrm{tr}(\iota(h)) = u \cdot h$ with invertible scalar $u \in R^\times$, and the resulting fixed-trace vanishing and unobstructedness criteria.
- `AlgebraicGeometry.Scheme.RelativeMorphismLift`, `AlgebraicGeometry.Scheme.subsingleton_relativeMorphismLift_of_isNilpotent_ker`, `AlgebraicGeometry.Scheme.subsingleton_relativeMorphismLift_of_isFirstOrderThickening`, `AlgebraicGeometry.Scheme.subsingleton_relativeMorphismLift_of_isThickening`, `Scheme.subsingleton_relativeMorphismLift_of_isThickening_of_locallyOfFinitePresentation`, `AlgebraicGeometry.Scheme.uniqueRelativeMorphismLiftOfEtale`, `AlgebraicGeometry.Scheme.specRelativeMorphismLiftEquivAlgHom`, `AlgebraicGeometry.Scheme.nonempty_specRelativeMorphismLift_of_isFirstOrderThickening`, `AlgebraicGeometry.Scheme.nonempty_specRelativeMorphismLift_of_isThickening`, `AlgebraicGeometry.Scheme.uniqueSpecRelativeMorphismLiftOfFormallyEtale`, `AlgebraicGeometry.Scheme.isFirstOrderThickening_specMap_quotientMk`, `AlgebraicGeometry.Scheme.derivationEquivSpecRelativeMorphismLift`, `AlgebraicGeometry.Scheme.nontrivial_specRelativeMorphismLift_affineLine`, and `AlgebraicGeometry.Scheme.isEmpty_specRelativeMorphismLift_zmodTwo_zmodFour`: relative morphism lifts of schemes along thickenings, formal unramifiedness/smoothness/étaleness criteria, and affine square-zero derivation torsors.

**Literature-linked results**

- *theorem, exact match* — Proves bijectivity of lifting fibers under tangent-injective/obstruction-injective torsor maps, unique étale lifting, and affine square-zero derivation torsor formulas. (4 declarations; Grothendieck & Dieudonné 1971; Illusie 1971; Hartshorne 2009)

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*


### Pointed Kuranishi Germs, Zero-Dimensional Tensor Products, and Equivariant Rigidity

`PaperLib.AlgebraicGeometry.Deformation.KuranishiRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/KuranishiRigidity.lean) · 72 public theorems · 9 definitions · 1,017 lines

This module develops local commutative-algebraic, homological, and representation-theoretic rigidity criteria underlying pointed Kuranishi deformation germs over a field $K$:

1. **Pointed local $K$-algebras and Nakayama Kuranishi rigidity** (`IsLocalRing`): surjectivity and kernel of $K$-algebra augmentations $\varepsilon : R \to_K K$, the canonical residue-field isomorphism `ResidueField R ≃ₐ[K] K`, first-order classifying homomorphisms into `DualNumber K`, finite-dimensionality and rank equality under a Kuranishi tangent identification $\kappa : (\mathfrak{m}_R / \mathfrak{m}_R^2)^\vee \simeq_K H_1$, the four-way Nakayama rigidity equivalence (`List.TFAE`), equivalence of zero Krull dimension and vanishing $H_1$ on regular local rings, and separation of local vs infinitesimal rigidity on `DualNumber K`.
2. **Zero-dimensional pointed local tensor products** (`TauCeti.Deformation`): elementwise nilpotency characterization of zero-dimensional local rings, maximal-ideal and augmentation-kernel formulas on $R_1 \otimes_K R_2$, locality and zero Krull dimension of $R_1 \otimes_K R_2$ for nilpotent pointed local germs, slice retractions `pointedTensorFst` and `pointedTensorSnd`, the $K$-linear cotangent decomposition `pointedTensorCotangentLinearEquiv`, and the `DualNumber K ⊗[K] DualNumber K` cotangent rank-$2$ witness.
3. **Tangent–normal duality, involution $\pm 1$-eigenspaces, and Reynolds splittings** (`LinearMap`, `Module.End`, `DistribMulAction`): exactness duality `Surjective g ↔ Injective e` in four-term module sequences, canonical $R$-linear decomposition into `Module.End.eigenspace` at $+1$ and $-1$ for module involutions when $2 \in R^\times$ (bridged to `Module.End.eigenProjOfInvolutive`), and finite-group Reynolds averaging projectors splitting $W \simeq_R W^G \times \ker(\pi_G)$ when $|G| \in R^\times$.

**Main declarations**

- `IsLocalRing.instIsScalarTowerResidueFieldCotangentSpaceOfAlgebra`, `IsLocalRing.surjective_pointedAugmentation`, `IsLocalRing.ker_pointedAugmentation`, `IsLocalRing.sub_algebraMap_pointedAugmentation_mem_maximalIdeal`, `IsLocalRing.pointedResidueFieldAlgEquiv`, `IsLocalRing.finrank_cotangentSpace_eq_of_pointedAugmentation`, `IsLocalRing.pointedDualNumberHom`, `IsLocalRing.maximalIdeal_eq_bot_iff_bijective_pointedAugmentation`, `IsLocalRing.finite_cotangentSpace_of_pointedAugmentation`, `IsLocalRing.finite_of_kuranishiEquiv`, `IsLocalRing.finrank_cotangentSpace_eq_finrank_of_kuranishiEquiv`, `IsLocalRing.tfae_subsingleton_of_kuranishiEquiv`, `IsLocalRing.subsingleton_iff_maximalIdeal_eq_bot_of_kuranishiEquiv`, `IsLocalRing.subsingleton_iff_bijective_of_kuranishiEquiv`, `IsLocalRing.subsingleton_iff_forall_dualNumberHom_eq_zero_of_kuranishiEquiv`, `IsLocalRing.maximalIdeal_eq_bot_iff_forall_dualNumberHom_eq_zero`, `IsLocalRing.bijective_pointedAugmentation_iff_forall_dualNumberHom_eq_zero`, `IsLocalRing.ringKrullDim_eq_zero_iff_subsingleton_of_kuranishiEquiv`, `IsLocalRing.ringKrullDim_dualNumber`, `IsLocalRing.finrank_cotangentSpace_dualNumber`, `IsLocalRing.nontrivial_cotangentSpace_dualNumber`.
- `TauCeti.Deformation.ringKrullDim_eq_zero_iff_forall_mem_maximalIdeal_isNilpotent`, `TauCeti.Deformation.pointedTensorFst`, `TauCeti.Deformation.pointedTensorSnd`, `TauCeti.Deformation.maximalIdeal_tensorProduct_eq_ker`, `TauCeti.Deformation.maximalIdeal_le_comap_pointedTensorFst`, `TauCeti.Deformation.maximalIdeal_le_comap_pointedTensorSnd`, `TauCeti.Deformation.ker_productLeftAlgHom_eq_sup`, `TauCeti.Deformation.isLocalRing_tensorProduct`, `TauCeti.Deformation.ringKrullDim_tensorProduct_eq_zero`, `TauCeti.Deformation.maximalIdeal_le_comap_includeLeft`, `TauCeti.Deformation.maximalIdeal_le_comap_includeRight`, `TauCeti.Deformation.pointedTensorCotangentLinearEquiv`, `TauCeti.Deformation.instIsLocalRingTensorProductDualNumber`, `TauCeti.Deformation.finrank_cotangentSpace_tensorProduct_dualNumber`.
- `LinearMap.surjective_iff_injective_of_exact`, `LinearMap.exact_surjective_and_nonSurjective_int_witnesses`.
- `Module.End.smul_add_mem_eigenspace_one`, `Module.End.smul_sub_mem_eigenspace_neg_one`, `Module.End.involutionEigenspaceLinearEquiv`, `Module.End.fst_involutionEigenspaceLinearEquiv_eq_eigenProjOfInvolutive`, `Module.End.snd_involutionEigenspaceLinearEquiv_eq_eigenProjOfInvolutive`, `Module.End.nontrivial_eigenspace_one_and_neg_one_prodComm_rat`.
- `DomMulAct.instFintype`, `DomMulAct.card_eq`, `DistribMulAction.fixedSubmodule`, `DistribMulAction.reynoldsProj`, `DistribMulAction.smul_reynoldsProj_apply`, `DistribMulAction.reynoldsProj_smul`, `DistribMulAction.reynoldsProj_mem_fixedSubmodule`, `DistribMulAction.reynoldsProj_apply_of_mem_fixedSubmodule`, `DistribMulAction.reynoldsProj_idem`, `DistribMulAction.range_reynoldsProj_eq_fixedSubmodule`, `DistribMulAction.sub_reynoldsProj_mem_ker`, `DistribMulAction.reynoldsSplittingLinearEquiv`, `DistribMulAction.subsingleton_fixedSubmodule_iff_reynoldsProj_eq_zero`, `DistribMulAction.subsingleton_fixedSubmodule_units_int_rat`, `DistribMulAction.not_subsingleton_fixedSubmodule_domMulAct_units_int_rat`.

**Literature-linked results**

- *theorem, close match* — Proves Nakayama rigidity of pointed local K-algebras, locality and zero Krull dimension of Artinian tensor products, and Reynolds fixed-submodule vanishing criteria. (4 declarations; Kuranishi 1962; Schlessinger 1968; Eisenbud 1995)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Kuranishi 1962](https://doi.org/10.2307/1970211), *On the Locally Complete Families of Complex Analytic Structures*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Infinitesimal Scheme Deformations and Locally Trivial Deformation Functors

`PaperLib.AlgebraicGeometry.Deformation.LocallyTrivial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/LocallyTrivial.lean) · 13 public theorems · 26 definitions · 940 lines

Let `k` be a field and `p₀ : X₀ ⟶ Spec (.of k)` a scheme over `k`. Over the Artinian coefficient category `TauCeti.Deformation.ArtinLocalAlg k k`, this module develops global and Zariski-locally trivial infinitesimal deformations of `X₀`. All definitions and results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Infinitesimal scheme deformations (`AlgebraicGeometry.Scheme.DeformationOver`)**: packages a flat total space `proj : scheme ⟶ Spec A` together with a closed immersion `closedImm : X₀ ⟶ scheme` forming a Cartesian square over `A.specAug : Spec k ⟶ Spec A`, proves that `closedImm` is automatically a thickening (`instIsThickeningClosedImm`), defines deformation isomorphisms `DeformationOver.Iso` and the isomorphism setoid `deformationSetoid`, constructs the trivial product deformation `DeformationOver.trivial`, and proves uniqueness up to isomorphism over the residue field `ArtinLocalAlg.residue k k`.
2. **Base change and Zariski-open restriction (`DeformationOver.baseChange`, `DeformationOver.restrict`)**: defines covariant base change along morphisms `f : A ⟶ B` in `ArtinLocalAlg k k`, proves functoriality isomorphisms up to `DeformationOver.Iso`, lifts every Zariski open `U : X₀.Opens` uniquely across the thickening `closedImm` to an open subscheme `D.liftOpens U` of `D.scheme`, constructs the restricted deformation `D.restrict U`, and proves compatibility of open restriction with `Iso`, `trivial`, and `baseChange`.
3. **Locally trivial deformations and Schlessinger functors (`DeformationOver.IsLocallyTrivial`, `deformationFunctor`, `locallyTrivialDeformationFunctor`)**: defines trivial and Zariski-locally trivial deformations, proves equivalence between pointwise open-neighborhood triviality and open-cover triviality (`isLocallyTrivial_iff_exists_iSup_eq_top`), proves stability of `IsLocallyTrivial` under `Iso` and `baseChange`, constructs the covariant functors $\mathrm{Def}_{X_0}$ and $\mathrm{Def}'_{X_0}$ on `ArtinLocalAlg k k` together with the injective forgetful transformation $\mathrm{Def}'_{X_0} \hookrightarrow \mathrm{Def}_{X_0}$, and proves Schlessinger's connectedness condition $(\mathrm{H}_0)$ for both functors.

**Main definitions**

- `AlgebraicGeometry.Scheme.DeformationOver`: flat infinitesimal deformations of `(X₀, p₀)` over `A : ArtinLocalAlg k k`.
- `AlgebraicGeometry.Scheme.DeformationOver.Iso`: isomorphisms of deformations over `A`, with `Iso.refl`, `Iso.symm`, and `Iso.trans`.
- `AlgebraicGeometry.Scheme.DeformationOver.trivial`: product deformation `X₀ ×_{Spec k} Spec A`.
- `AlgebraicGeometry.Scheme.DeformationOver.baseChange`, `AlgebraicGeometry.Scheme.DeformationOver.Iso.baseChange`: base change along `f : A ⟶ B`.
- `AlgebraicGeometry.Scheme.DeformationOver.liftOpens`, `AlgebraicGeometry.Scheme.DeformationOver.restrict`: Zariski-open lifting across thickenings and restricted deformations `D|_U`.
- `AlgebraicGeometry.Scheme.DeformationOver.IsTrivial`, `AlgebraicGeometry.Scheme.DeformationOver.IsLocallyTrivial`: trivial and Zariski-locally trivial deformations.
- `AlgebraicGeometry.Scheme.deformationSetoid`, `AlgebraicGeometry.Scheme.deformationFunctor`, `AlgebraicGeometry.Scheme.locallyTrivialSetoid`, `AlgebraicGeometry.Scheme.locallyTrivialDeformationFunctor`: isomorphism setoids and covariant deformation functors on `ArtinLocalAlg k k`.

**Main results**

- `AlgebraicGeometry.Scheme.DeformationOver.instIsThickeningClosedImm`: the special-fiber closed immersion `D.closedImm` of any deformation is a scheme thickening.
- `AlgebraicGeometry.Scheme.DeformationOver.mem_liftOpens_closedImm_iff`, `AlgebraicGeometry.Scheme.DeformationOver.preimage_liftOpens`, `AlgebraicGeometry.Scheme.DeformationOver.liftOpens_preimage`: inverse bijection between open subsets of `X₀` and open subsets of `D.scheme`.
- `AlgebraicGeometry.Scheme.DeformationOver.baseChangeIdIso`, `AlgebraicGeometry.Scheme.DeformationOver.baseChangeCompIso`, `AlgebraicGeometry.Scheme.DeformationOver.baseChangeTrivialIso`: functoriality and triviality coherence isomorphisms for base change.
- `AlgebraicGeometry.Scheme.DeformationOver.restrictIso`, `AlgebraicGeometry.Scheme.DeformationOver.restrictTrivialIso`, `AlgebraicGeometry.Scheme.DeformationOver.restrictBaseChangeIso`: compatibility of open restriction with isomorphisms, trivial deformations, and base change.
- `AlgebraicGeometry.Scheme.DeformationOver.residueIsoTrivial`: uniqueness up to isomorphism over `ArtinLocalAlg.residue k k`.
- `AlgebraicGeometry.Scheme.DeformationOver.isLocallyTrivial_iff_exists_iSup_eq_top`, `AlgebraicGeometry.Scheme.DeformationOver.Iso.isLocallyTrivial_iff`, `AlgebraicGeometry.Scheme.DeformationOver.IsLocallyTrivial.baseChange`: cover characterization and stability of Zariski-local triviality.
- `AlgebraicGeometry.Scheme.locallyTrivialToDeformationNatTrans`, `AlgebraicGeometry.Scheme.locallyTrivialToDeformationNatTrans_injective`: componentwise injective forgetful natural transformation.
- `AlgebraicGeometry.Scheme.instHasSchlessingerH0DeformationFunctor`, `AlgebraicGeometry.Scheme.instHasSchlessingerH0LocallyTrivialDeformationFunctor`: Schlessinger's connectedness condition `(H0)` for both deformation functors.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Schlessinger Conditions, Tangent Vector Spaces, and Point-Deformation Functors

`PaperLib.AlgebraicGeometry.Deformation.SchlessingerFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/SchlessingerFunctor.lean) · 47 public theorems · 22 definitions · 933 lines

This module develops Schlessinger's axiomatic deformation framework on `TauCeti.Deformation.ArtinLocalAlg W k`, establishes the intrinsic `k`-vector space structure on first-order deformations over the dual numbers, constructs the coordinate-axes union counterexample to `(H2)`, and proves nilpotent open-immersion lifting and global Rim–Schlessinger pullback bijectivity for scheme-theoretic point-deformation functors.

**Main declarations**

- `TauCeti.Deformation.ArtinLocalAlg.maximalIdealDualNumbersEquiv`.
- `TauCeti.Deformation.schlessingerPullbackMap`, `bijective_schlessingerPullbackMap_of_iso`, `HasSchlessingerH0`–`HasSchlessingerH4`, `TangentSpace.equiv`, `TangentSpace.instAddCommGroup`, `TangentSpace.instModule`, `axesUnionFunctor`, `not_hasSchlessingerH2_axesUnionFunctor`.
- `AlgebraicGeometry.existsUnique_lift_of_isOpenImmersion_of_isThickening`, `not_exists_lift_id_spec_localization_away_two`, `Scheme.PointDeformation`, `Scheme.pointDeformationFunctor`, `Scheme.openImmersionPointDeformationEquiv`, `Scheme.openImmersionPointDeformationNatIso`, `Scheme.bijective_schlessingerPullbackMap_pointDeformationFunctor`, `Scheme.hasSchlessingerH1_pointDeformationFunctor`, `Scheme.hasSchlessingerH2_pointDeformationFunctor`, `Scheme.hasSchlessingerH4_pointDeformationFunctor`, `Scheme.affineLinePointDeformationEquiv`, `Scheme.hasSchlessingerH3_pointDeformationFunctor_affineLine`.

**Literature-linked results**

- *theorem, exact match* — Proves failure of Mayer–Vietoris (H2) on the coordinate-axes union functor, unique lifting along open immersions under thickenings, and Schlessinger's conditions for point deformations. (4 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Caporaso–Harris Versal Deformations of $m$-Tacnodes, Discriminant Bijection, and Jet Filtrations

`PaperLib.AlgebraicGeometry.Deformation.TacnodeVersal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Deformation/TacnodeVersal.lean) · 83 public theorems · 13 definitions · 933 lines

Commutative-algebraic versal deformation theory of planar $m$-tacnode ($A_{2m-1}$) singularities (Caporaso–Harris, 1998) over a commutative ring $R$: depressed unfolding $(\nu_\alpha, b_\beta, \Delta_{\alpha,\beta}, F_{\alpha,\beta})$ and Jacobian singular-point criterion; the Caporaso–Harris discriminant bijection onto `DepressedMonicPoly R (2 * m)` for $2 \in R^\times$; the $m$-plane slice $H_p$, coprime factorization, quasi-homogeneous rescaling, parity involution, and unibranch $A_{m-1}$ parabola; the jet tangency filtration $W_r$; and rational witnesses for $m = 2, 3$ and the $m = 5$ quintic Shabat polynomial.

**Main declarations**

- `TauCeti.Deformation.tacnodeNuPoly`, `tacnodeBetaPoly`, `tacnodeDiscriminant`, `tacnodeVersalMvPoly`, `four_mul_tacnodeVersalMvPoly`, `IsTacnodeSingularPoint`, `isTacnodeSingularPoint_iff_discriminant`, `exists_isTacnodeSingularPoint_iff`.
- `TauCeti.Deformation.DepressedMonicPoly`, `tacnodeInverseAlpha`, `tacnodeDiscriminantEquiv`.
- `TauCeti.Deformation.tacnodeSliceBeta`, `tacnodeDiscriminant_slice_eq_mul`, `isCoprime_tacnodeNuPoly_sub_add`, `rootMultiplicity_tacnodeDiscriminant_slice`, `tacnodeNuPoly_comp_C_mul_X`, `tacnodeDiscriminant_slice_comp_C_mul_X`, `tacnodeNuPoly_comp_neg_X`, `tacnodeConstAlpha`, `tacnodeDiscriminant_unibranch_parabola_pos`, `unibranch_parabola_of_tacnodeNuPoly_sub_eq_pow`.
- `TauCeti.Deformation.tacnodeBetaVanishSubspace`, `tacnodeBetaVanishSubspaceLinearEquiv`, `finrank_tacnodeBetaVanishSubspace`, `tacnodeBetaVanishSubspace_strictMono`.
- `TauCeti.Deformation.shabatQuinticAlpha`, `tacnodeDiscriminant_shabatQuintic`, `rootMultiplicity_tacnodeDiscriminant_shabatQuintic_one`, `rootMultiplicity_tacnodeDiscriminant_shabatQuintic_neg_one`, `separable_shabatQuintic_quartic_cofactor`.

**Literature-linked results**

- *theorem, exact match* — Proves the Caporaso–Harris discriminant bijection onto depressed monic polynomials of degree 2m, slice factorizations, and Shabat quintic discriminant root-multiplicity witnesses. (4 declarations; Caporaso & Harris 1998; Sernesi 2006)

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; [Caporaso & Harris 1998](https://doi.org/10.1007/s002220050208), *Counting plane curves of any genus*


