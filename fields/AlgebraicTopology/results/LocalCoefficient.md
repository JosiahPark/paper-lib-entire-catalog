# Local Coefficient

Area `PaperLib.AlgebraicTopology.LocalCoefficient` of DeepMind's PaperLib: 11 modules, 364 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacterSystem` | 61 | Rank-One Character Local Systems and Circle Automorphism Systems |
| `CoveringBridge/DoubleCover` | 19 | Double-Cover Eigen-Decomposition and Circle Non-Splitting Sharpness |
| `CoveringBridge/QuotientCovering` | 26 | Quotient-Covering Monodromy Comparison and Associated Local Systems |
| `CoveringBridge/TransferSplitting` | 20 | Finite-Sheeted Transfer–Augmentation Identity and Maschke Splitting |
| `GlobalSection/Basic` | 47 | Parallel Global Sections, Constant-System Adjunction, and Groupoid Limits |
| `GlobalSection/CohomologyZero` | 14 | Zeroth Direct Singular Cohomology and Parallel Global Sections |
| `GlobalSection/MonodromyInvariants` | 20 | Path-Connected Monodromy Invariants and Constant-System Witnesses |
| `InternalHom/Adjunction` | 25 | Tensor-Hom Adjunction, Parallel Hom Sections, and Bidual Reflexivity |
| `InternalHom/Basic` | 44 | Internal Hom and Contragredient Dual Local Coefficient Systems |
| `InternalHom/Duality` | 17 | Dual-Chain vs. Direct-Cochain Comparison and Sign Local System Self-Duality |
| `MonodromyEquivalence` | 71 | Categorical Monodromy Equivalence, Path-Independence, and Simply Connected Trivialization |

### Rank-One Character Local Systems and Circle Automorphism Systems

`PaperLib.AlgebraicTopology.LocalCoefficient.CharacterSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/CharacterSystem.lean) · 61 public theorems · 25 definitions · 935 lines

Over a commutative ring $R$, each multiplicative character $\chi : G \to R^\times$ determines the rank-one representation `Representation.ofLinearCharacter χ` on $R$. On a path-connected space $X$ with basepoint $x$, reconstructing a local coefficient system from a character of $\pi_1(X, x)$ produces the rank-one character local system $\mathcal{L}_\chi$. On the complex unit circle $S^1$, winding-number powers $T^{\omega_1(\gamma)}$ of an $R$-linear module automorphism $T : V \xrightarrow{\sim} V$ define the circle automorphism local system $\mathcal{L}_T$, whose specialization to $-\mathrm{id}_R$ is the circle Möbius (sign) local system $\mathcal{M}_R$.

**Main declarations**

- `Representation.ofLinearCharacterTensorEquiv`, `Representation.ofLinearCharacterDualEquiv`, `Representation.nonempty_equiv_ofLinearCharacter_iff`, `Representation.isTrivial_ofLinearCharacter_iff`
- `characterLocalSystem`, `characterLocalSystemOneIso`, `characterLocalSystemTensorIso`, `characterLocalSystemDualIso`, `monodromyCharacter`, `isoCharacterLocalSystem`, `nonempty_iso_characterLocalSystem_iff`, `isConstant_characterLocalSystem_iff` (in `TauCeti.LocalCoefficientSystem`)
- `circleAutRepresentation`, `circleAutLocalSystem`, `transport_circleAutLocalSystem_expLoop`, `nonempty_iso_circleAutLocalSystem_iff`, `parallelSectionsCircleAutEquiv`, `cohomologyZeroCircleAutIso`, `circleAutCoinvariantsEquiv`, `twistedHomologyZeroCircleAutIso`
- `circleSignCharacter`, `circleMobiusSystem`, `circleMobiusSystemTensorIso`, `not_isConstant_circleMobiusSystem_int`, `not_isPathIndependent_circleMobiusSystem_int`, `subsingleton_parallelSections_circleMobiusSystem_int`, `isZero_cohomologyZero_circleMobiusSystem_int`, `twistedHomologyZeroCircleMobiusIsoInt`

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Double-Cover Eigen-Decomposition and Circle Non-Splitting Sharpness

`PaperLib.AlgebraicTopology.LocalCoefficient.CoveringBridge.DoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/CoveringBridge/DoubleCover.lean) · 19 public theorems · 7 definitions · 571 lines

This module establishes the explicit symmetric/antisymmetric decomposition of the permutation local system of a double cover when `2` is invertible, together with the sharpness counterexample on the connected circle squaring cover over `ℤ`:

- **Double-cover decomposition into constant and sign local systems** (`IsCoveringMap.doubleCoverSignProj`, `IsCoveringMap.doubleCoverSignIncl`, `IsCoveringMap.doubleCoverPermutationIso`): on a surjective double cover with fixed-point-free deck involution `σ` and `[Invertible (2 : R)]`, `permutationLocalSystem R` splits explicitly into `R̲ ⊞ signLocalSystem R σ hσ`.
- **Integral non-splitting sharpness on the connected circle double cover** (`LocalCoefficientSystem.circleSquaringHom`, `LocalCoefficientSystem.isCoveringMap_circleSquaringHom`, `LocalCoefficientSystem.not_isSplitEpi_circleSquaringAugmentation`, `LocalCoefficientSystem.isSplitEpi_circleSquaringAugmentation_rat`, `LocalCoefficientSystem.circleSquaringPermutationIsoRat`): for the two-sheeted covering `S¹ → S¹`, `z ↦ z²`, the integral augmentation morphism is not a split epimorphism in `LocalCoefficientSystem ℤ (TopCat.of Circle)` because half-turn monodromy swaps the sheets `{1, -1}` and `2` is not invertible in `ℤ`, whereas over `ℚ` the augmentation splits.

**Main declarations**

- `IsCoveringMap.doubleCoverSignProj`, `IsCoveringMap.doubleCoverSignIncl`, `IsCoveringMap.doubleCoverPermutationIso`
- `LocalCoefficientSystem.circleSquaringHom`, `LocalCoefficientSystem.isCoveringMap_circleSquaringHom`, `LocalCoefficientSystem.not_isSplitEpi_circleSquaringAugmentation`, `LocalCoefficientSystem.isSplitEpi_circleSquaringAugmentation_rat`, `LocalCoefficientSystem.circleSquaringPermutationIsoRat`

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Quotient-Covering Monodromy Comparison and Associated Local Systems

`PaperLib.AlgebraicTopology.LocalCoefficient.CoveringBridge.QuotientCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/CoveringBridge/QuotientCovering.lean) · 26 public theorems · 6 definitions · 397 lines

This module compares quotient-covering monodromy with basepoint monodromy of associated coinvariant local coefficient systems:

- **Quotient-covering monodromy homomorphism and group isomorphism** (`IsQuotientCoveringMap.monodromyGroupHom`, `IsQuotientCoveringMap.monodromyGroupMulEquiv`): for a quotient covering `p : E → B` with group `G` and chosen sheet `e ∈ p⁻¹(x)`, composing Mathlib's `fundamentalGroupToMulOpposite` with `(MulEquiv.inv' G).symm` produces a group homomorphism `π₁(B, x) →* G` uniquely characterized by `(μ γ)⁻¹ • e = γ_* e`, satisfying basepoint-sheet conjugation, surjective when `E` is path-connected, and a group isomorphism when `E` is simply connected.
- **Associated local system monodromy comparison and categorical equivalence** (`IsQuotientCoveringMap.associatedLocalSystem_map_comp_fiberIso`, `IsQuotientCoveringMap.associatedLocalSystemMonodromyIso`, `IsQuotientCoveringMap.associatedLocalSystemCompOfRepIso`, `IsQuotientCoveringMap.associatedLocalSystemIsoOfRepresentation`, `IsQuotientCoveringMap.associatedLocalSystemEquivalence`, `IsQuotientCoveringMap.isEquivalence_associatedLocalSystemFunctor`): for a commutative ring `k` and `A : Rep k G`, the sheet-coordinate isomorphism `associatedLocalSystemFiberIso` intertwines basepoint monodromy of `associatedLocalSystem k A` with `Rep.res (monodromyGroupHom e) A`, assembling into a natural isomorphism `associatedLocalSystemFunctor k ⋙ monodromyFunctor k B x ≅ Rep.resFunctor (monodromyGroupHom e)`, reconstructing `associatedLocalSystem k A` via `ofRepresentation` when `B` is path-connected, and promoting `associatedLocalSystemFunctor k` to an equivalence of categories `Rep k G ≌ LocalCoefficientSystem k B` when `B` is path-connected and `E` is simply connected.

**Main declarations**

- `IsQuotientCoveringMap.monodromyGroupHom`, `IsQuotientCoveringMap.monodromyGroupMulEquiv`
- `IsQuotientCoveringMap.associatedLocalSystem_map_comp_fiberIso`, `IsQuotientCoveringMap.associatedLocalSystemMonodromyIso`, `IsQuotientCoveringMap.associatedLocalSystemCompOfRepIso`, `IsQuotientCoveringMap.associatedLocalSystemIsoOfRepresentation`, `IsQuotientCoveringMap.associatedLocalSystemEquivalence`, `IsQuotientCoveringMap.isEquivalence_associatedLocalSystemFunctor`

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Finite-Sheeted Transfer–Augmentation Identity and Maschke Splitting

`PaperLib.AlgebraicTopology.LocalCoefficient.CoveringBridge.TransferSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/CoveringBridge/TransferSplitting.lean) · 20 public theorems · 6 definitions · 396 lines

This module establishes fibre cardinality invariance along paths and the Maschke-style transfer–augmentation splitting for finite-sheeted covering maps:

- **Fibre cardinality invariance along paths** (`IsCoveringMap.finite_fiber_iff_of_path`, `IsCoveringMap.natCard_fiber_eq_of_path`, `IsCoveringMap.natCard_fiber_eq`): covering monodromy induces fibre bijections along path homotopy classes, preserving finiteness and `Nat.card` along paths and globally on preconnected base spaces.
- **Finite-sheeted transfer–augmentation identity and Maschke splitting** (`IsCoveringMap.permutationLocalSystemTransfer_comp_augmentation_app`, `IsCoveringMap.permutationLocalSystemTransfer_comp_augmentation_eq_nsmul`, `IsCoveringMap.permutationLocalSystemNormalizedTransfer`, `IsCoveringMap.reducedPermutationLocalSystem`, `IsCoveringMap.permutationLocalSystemSplittingIso`, `IsCoveringMap.isSplitMono_cohomologyCoefficientMap_normalizedTransfer`, `IsCoveringMap.isSplitEpi_twistedHomologyCoefficientMap_augmentation`): on finite fibres, transfer followed by augmentation acts at `x` as multiplication by `Nat.card (p ⁻¹' {x})`, and globally as `n • 𝟙 _` on `n`-sheeted covers. When `(n : R)` is invertible in a general ring `R`, normalizing transfer splits augmentation, decomposing `permutationLocalSystem R ≅ R̲ ⊞ reducedPermutationLocalSystem R` and inducing split monomorphisms on direct twisted cohomology and split epimorphisms on twisted singular homology in all degrees.

**Main declarations**

- `IsCoveringMap.natCard_fiber_eq_of_path`, `IsCoveringMap.natCard_fiber_eq`
- `IsCoveringMap.permutationLocalSystemTransfer_comp_augmentation_app`, `IsCoveringMap.permutationLocalSystemTransfer_comp_augmentation_eq_nsmul`, `IsCoveringMap.permutationLocalSystemNormalizedTransfer`, `IsCoveringMap.permutationLocalSystemNormalizedTransfer_comp_augmentation`, `IsCoveringMap.isSplitEpi_permutationLocalSystemAugmentation`, `IsCoveringMap.reducedPermutationLocalSystem`, `IsCoveringMap.permutationLocalSystemSplittingIso`, `IsCoveringMap.isSplitMono_cohomologyCoefficientMap_normalizedTransfer`, `IsCoveringMap.isSplitEpi_twistedHomologyCoefficientMap_augmentation`

**Sources**: Hatcher 2002, *Algebraic topology*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Parallel Global Sections, Constant-System Adjunction, and Groupoid Limits

`PaperLib.AlgebraicTopology.LocalCoefficient.GlobalSection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/GlobalSection/Basic.lean) · 47 public theorems · 14 definitions · 672 lines

For a ring $R$, a topological space $X$, and a local coefficient system $L : \Pi_1(X) \to \mathsf{Mod}_R$ (`TauCeti.LocalCoefficientSystem R X`), this module develops the submodule $\Gamma(X, L)$ of parallel (flat) global sections, its functorial pushforward and pullback calculus, homotopy transport invariance, right-adjointness of $\Gamma(X, -)$ to the constant local system functor, and the limiting-cone identification $\Gamma(X, L) \cong \lim_{\Pi_1(X)} L$.

**Main declarations**

- `TauCeti.LocalCoefficientSystem.fundamentalGroup_inv_asHom`: categorical inversion of a loop in $\pi_1(X, x)$ matches group inversion.
- `TauCeti.LocalCoefficientSystem.parallelSections`, `TauCeti.LocalCoefficientSystem.parallelSectionsEval`, `TauCeti.LocalCoefficientSystem.parallelSectionsMap`, `TauCeti.LocalCoefficientSystem.globalSectionsFunctor`, `TauCeti.LocalCoefficientSystem.parallelSectionsPullback`: submodule $\Gamma(X, L)$ of parallel global sections, pointwise evaluation, covariant pushforward, global-sections functor, and contravariant pullback along continuous maps.
- `TauCeti.LocalCoefficientSystem.constantHomEquivParallelSections`, `TauCeti.LocalCoefficientSystem.constantHomAddEquivParallelSections`, `TauCeti.LocalCoefficientSystem.constantHomLinearEquivParallelSections`, `TauCeti.LocalCoefficientSystem.constantGlobalSectionsAdjunction`, `TauCeti.LocalCoefficientSystem.constantRingHomAddEquivParallelSections`, `TauCeti.LocalCoefficientSystem.constantRingHomLinearEquivParallelSections`: natural Hom identifications and right-adjointness of $\Gamma(X, -)$ to `constantFunctor X`.
- `TauCeti.LocalCoefficientSystem.parallelSectionsMap_pullbackHomotopyIso_hom_apply`, `TauCeti.LocalCoefficientSystem.parallelSectionsCone`, `TauCeti.LocalCoefficientSystem.isLimitParallelSectionsCone`, `TauCeti.LocalCoefficientSystem.parallelSectionsIsoLimit`: homotopy transport invariance of section pullback and limiting-cone identification $\Gamma(X, L) \cong \lim_{\Pi_1(X)} L$.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Zeroth Direct Singular Cohomology and Parallel Global Sections

`PaperLib.AlgebraicTopology.LocalCoefficient.GlobalSection.CohomologyZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/GlobalSection/CohomologyZero.lean) · 14 public theorems · 9 definitions · 455 lines

For a ring $R$, a topological space $X$, and a local coefficient system $L : \Pi_1(X) \to \mathsf{Mod}_R$, this module identifies the $0$-cocycles $\ker(d^0)$ and zeroth direct singular cohomology $H^0(X; L)$ with the $R$-module of parallel global sections $\Gamma(X, L)$ and with the categorical groupoid limit $\lim_{\Pi_1(X)} L$, naturally in coefficient morphisms and compatibly with continuous pullback.

**Main declarations**

- `TauCeti.LocalCoefficientSystem.cochainZeroPointEval`, `TauCeti.LocalCoefficientSystem.cochainZeroKerEquivParallelSections`: pointwise evaluation of $0$-cochains and canonical $R$-linear isomorphism $\ker(d^0) \simeq_R \Gamma(X, L)$.
- `TauCeti.LocalCoefficientSystem.cohomologyZeroEval`, `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoParallelSections`, `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoParallelSections_hom_naturality`, `TauCeti.LocalCoefficientSystem.cohomologyPullback_zero_comp_hom`: canonical isomorphism $H^0(X; L) \cong \Gamma(X, L)$, natural in $L$ and compatible with continuous pullback.
- `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoLimit`, `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoLimit_hom_naturality`: canonical groupoid-limit identification $H^0(X; L) \cong \lim_{\Pi_1(X)} L$.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Path-Connected Monodromy Invariants and Constant-System Witnesses

`PaperLib.AlgebraicTopology.LocalCoefficient.GlobalSection.MonodromyInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/GlobalSection/MonodromyInvariants.lean) · 20 public theorems · 8 definitions · 412 lines

For a ring $R$, a topological space $X$, and a local coefficient system $L : \Pi_1(X) \to \mathsf{Mod}_R$, this module defines basepoint monodromy invariants $L(x)^{\pi_1(X, x)}$, proves the path-connected identifications $H^0(X; L) \cong \Gamma(X, L) \cong L(x)^{\pi_1(X, x)}$ over both general and commutative rings, specializes to constant local systems, and provides non-vacuity and non-parallel witnesses on $\mathbb{R}$.

**Main declarations**

- `TauCeti.LocalCoefficientSystem.monodromyInvariants`, `TauCeti.LocalCoefficientSystem.monodromyInvariantsMap`, `TauCeti.LocalCoefficientSystem.parallelSectionsEquivMonodromyInvariants`, `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoMonodromyInvariants`: basepoint monodromy invariants and path-connected identifications over an arbitrary ring $R$.
- `TauCeti.LocalCoefficientSystem.parallelSectionsConstantEquiv`, `TauCeti.LocalCoefficientSystem.cohomologyZeroConstantIso`: constant-system specializations $\Gamma(X, \underline{M}) \simeq_R M$ and $H^0(X; \underline{M}) \cong M$ on path-connected spaces.
- `TauCeti.LocalCoefficientSystem.monodromyInvariants_eq_invariants`, `TauCeti.LocalCoefficientSystem.parallelSectionsEquivInvariants`, `TauCeti.LocalCoefficientSystem.cohomologyZeroIsoInvariants`: comparison with Mathlib's `Representation.invariants` and `Rep.invariantsFunctor` over a commutative ring $R$.
- `TauCeti.LocalCoefficientSystem.instNontrivialParallelSectionsConstantRealInt`, `TauCeti.LocalCoefficientSystem.instNontrivialCohomologyZeroConstantRealInt`, `TauCeti.LocalCoefficientSystem.exists_not_mem_parallelSections_constant_real_int`: non-vacuity and non-parallel witnesses on $\mathbb{R}$.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Tensor-Hom Adjunction, Parallel Hom Sections, and Bidual Reflexivity

`PaperLib.AlgebraicTopology.LocalCoefficient.InternalHom.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/InternalHom/Adjunction.lean) · 25 public theorems · 6 definitions · 395 lines

This module develops the closed monoidal and section-theoretic properties of the internal Hom local coefficient system `TauCeti.LocalCoefficientSystem.homSystem` and the contragredient linear dual `TauCeti.LocalCoefficientSystem.linearDual`:

1. Pointwise evaluation `homSystemEval` and the $R$-linear tensor-Hom currying equivalence `tensorHomEquiv` $(M \otimes_R L \longrightarrow K) \simeq_R (M \longrightarrow \mathcal{H}\mathrm{om}_R(L, K))$, natural in all three local system arguments.
2. Identification `parallelSectionsHomSystemEquiv` of parallel global sections $\Gamma(X, \mathcal{H}\mathrm{om}_R(L, K))$ with morphisms $L \to K$, and the induced zeroth direct singular cohomology isomorphism `cohomologyZeroHomSystemIso` $H^0(X; \mathcal{H}\mathrm{om}_R(L, K)) \cong \mathrm{Hom}_{\mathsf{Loc}_R(X)}(L, K)$.
3. Natural pointwise bidual evaluation `doubleDualHom` $L \to (L^\vee)^\vee$ and the reflexive bidual isomorphism `doubleDualIso` when every fibre of $L$ is a reflexive $R$-module, together with the active `[Nontrivial]` witness `nonempty_doubleDualIso_constant_int`.

**Main declarations**

- `LocalCoefficientSystem.homSystemEval`, `LocalCoefficientSystem.tensorHomEquiv`: pointwise evaluation morphism and tri-natural $R$-linear tensor-Hom currying equivalence.
- `LocalCoefficientSystem.parallelSectionsHomSystemEquiv`, `LocalCoefficientSystem.cohomologyZeroHomSystemIso`: parallel-section and zeroth direct-cohomology descriptions of morphisms between local coefficient systems.
- `LocalCoefficientSystem.doubleDualHom`, `LocalCoefficientSystem.doubleDualIso`, `LocalCoefficientSystem.isIso_doubleDualHom`, `LocalCoefficientSystem.nonempty_doubleDualIso_constant_int`: natural bidual evaluation, reflexive bidual isomorphism, and active witness over `ℤ`.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Internal Hom and Contragredient Dual Local Coefficient Systems

`PaperLib.AlgebraicTopology.LocalCoefficient.InternalHom.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/InternalHom/Basic.lean) · 44 public theorems · 11 definitions · 509 lines

Over a commutative ring $R$, invertibility of morphisms in the fundamental groupoid $\Pi_1(X)$ of a topological space $X$ equips the category of local coefficient systems with an internal Hom functor $\mathcal{H}\mathrm{om}_R(L, K)$ whose fibre over $x \in X$ is $\mathrm{Hom}_R(L(x), K(x))$ and whose parallel transport along $\gamma : x \to y$ acts by contragredient conjugation $\varphi \mapsto K(\gamma) \circ \varphi \circ L(\gamma^{-1})$. Specializing $K$ to a constant local system $\underline{M}$ yields the $M$-valued dual local system $D_M(L) = \mathcal{H}\mathrm{om}_R(L, \underline{M})$ and the contragredient linear dual $L^\vee = \mathcal{H}\mathrm{om}_R(L, \underline{R})$.

**Main declarations**

- `TauCeti.LocalCoefficientSystem.homSystem`, `TauCeti.LocalCoefficientSystem.homSystemMap`, `TauCeti.LocalCoefficientSystem.homSystemIso`, `TauCeti.LocalCoefficientSystem.pullbackHomSystemIso`, `TauCeti.LocalCoefficientSystem.monodromyRepresentation_homSystem`: internal Hom local system, bifunctoriality, pullback compatibility, and basepoint monodromy representation.
- `TauCeti.LocalCoefficientSystem.dualSystem`, `TauCeti.LocalCoefficientSystem.dualSystemCoefficientMap`, `TauCeti.LocalCoefficientSystem.dualSystemValueMap`, `TauCeti.LocalCoefficientSystem.pullbackDualSystemIso`, `TauCeti.LocalCoefficientSystem.monodromyRepresentation_dualSystem`: $M$-valued contragredient dual local system and its functoriality, pullback, and monodromy representation.
- `TauCeti.LocalCoefficientSystem.linearDual`, `TauCeti.LocalCoefficientSystem.linearDualMap`, `TauCeti.LocalCoefficientSystem.pullbackLinearDualIso`, `TauCeti.LocalCoefficientSystem.monodromyRepresentation_linearDual`: contragredient linear dual local system and its functoriality, pullback, and monodromy representation.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Dual-Chain vs. Direct-Cochain Comparison and Sign Local System Self-Duality

`PaperLib.AlgebraicTopology.LocalCoefficient.InternalHom.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/InternalHom/Duality.lean) · 17 public theorems · 6 definitions · 534 lines

This module proves two duality theorems for internal Hom and contragredient dual local coefficient systems:

1. The explicit cochain-complex isomorphism `twistedCochainComplexIsoDirectDual` and induced cohomology isomorphism `twistedCohomologyIsoDirectDual` identifying dual-chain twisted singular cohomology $\mathrm{Hom}_R(C_\bullet(X; L), M)$ with direct singular cohomology valued in $D_M(L) = \mathcal{H}\mathrm{om}_R(L, \underline{M})$ in all degrees, naturally in $L$, $M$, and continuous maps $f : X \to Y$.
2. The canonical self-duality isomorphism `IsCoveringMap.signLocalSystemSelfDualIso` $\mathcal{L}_{\mathrm{sign}} \xrightarrow{\sim} \mathcal{L}_{\mathrm{sign}}^\vee$ for the sign local system of any surjective fixed-point-free double cover, obtained by currying `IsCoveringMap.signLocalSystemTensorIso` via `tensorHomEquiv`, together with the active `[Nontrivial]` witness `IsCoveringMap.nonempty_signLocalSystemSelfDualIso_discrete_int`.

**Main declarations**

- `LocalCoefficientSystem.twistedCochainDirectDualEquivAt`, `LocalCoefficientSystem.twistedCochainDirectDualXIso`, `LocalCoefficientSystem.twistedCochainComplexIsoDirectDual`, `LocalCoefficientSystem.twistedCohomologyIsoDirectDual`: explicit cochain-complex and cohomology comparison isomorphisms between dual-chain twisted cohomology and direct cohomology valued in `dualSystem L M`, with contravariant coefficient, covariant value, and spatial naturality.
- `IsCoveringMap.signLocalSystemSelfDualHom`, `IsCoveringMap.isIso_signLocalSystemSelfDualHom`, `IsCoveringMap.signLocalSystemSelfDualIso`, `IsCoveringMap.nonempty_signLocalSystemSelfDualIso_discrete_int`: canonical self-duality of the sign local system of a surjective fixed-point-free double cover and active witness over `ℤ`.

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


### Categorical Monodromy Equivalence, Path-Independence, and Simply Connected Trivialization

`PaperLib.AlgebraicTopology.LocalCoefficient.MonodromyEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LocalCoefficient/MonodromyEquivalence.lean) · 71 public theorems · 13 definitions · 995 lines

For a ring `R` and a topological space `X`, `TauCeti` models local coefficient systems of left `R`-modules as functors `LocalCoefficientSystem R X = FundamentalGroupoid X ⥤ ModuleCat R`, providing constant systems (`constantFunctor`), contravariant pullback (`pullback`), homotopy transport isomorphisms (`pullbackHomotopyIso`), basepoint monodromy (`monodromyRepresentation`, `monodromyFunctor`), and on path-connected spaces the object-level reconstruction `ofRepresentation` and basepoint comparison `ofRepresentationMonodromyIso`.

**Main declarations**

- `ofRepFunctor`, `ofRepCompMonodromyIso`, `monodromyCompOfRepIso`, `monodromyEquivalence`, `shortExact_monodromyFunctor`, `shortExact_ofRepFunctor`, `constantCompMonodromyIso`, `trivialCompOfRepIso` (in `TauCeti.LocalCoefficientSystem`)
- `homotopyEquivEquivalence`, `isEquivalence_pullback_of_homotopyEquiv`
- `IsPathIndependent`, `IsConstant`, `isPathIndependent_iff_forall_monodromy_isTrivial`, `isConstant_tfae`, `isConstant_iff_isPathIndependent`, `isConstant_ofRepresentation_iff`, `isConstant_iff_isTrivial_monodromyRepresentation`, `isPathIndependent_iff_isTrivial_monodromyRepresentation`
- `simplyConnectedTrivializationIso`, `isConstant_of_simplyConnectedSpace`, `isPathIndependent_of_simplyConnectedSpace`, `simplyConnectedEquivalence`
- `twoPointSplitSystem`, `isPathIndependent_twoPointSplitSystem`, `not_isConstant_twoPointSplitSystem`, `exists_isPathIndependent_and_not_isConstant_int`, `exists_pathConnected_not_isPathIndependent_int`

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*


