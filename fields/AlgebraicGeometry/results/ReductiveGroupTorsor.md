# Reductive Group Torsor

Area `PaperLib.AlgebraicGeometry.ReductiveGroupTorsor` of DeepMind's PaperLib: 16 modules, 477 public theorems, 181 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohomologicalInvariant/Basic` | 52 | Pointed Field Functors, Cohomological Invariants, and Decomposable / Semi-Decomposable Subgroups |
| `CohomologicalInvariant/ReductiveComparison` | 50 | Reductive Pushforward Comparison, Order-2 Rigidity, and Canonical Milnor $K$-Theory Witnesses |
| `CotensorPushforward` | 9 | Cotensor Pushforward of Hopf–Galois Torsors and Normalized Brauer Invariants |
| `EssentialDimension/AlgClass` | 51 | Essential Dimension of Pointed Field Functors and Central Simple Algebra Classes |
| `EssentialDimension/Basic` | 26 | Essential Dimension and Essential $p$-Dimension: Foundations and Base-Field Monotonicity |
| `EssentialDimension/SubgroupBounds` | 20 | Essential Dimension and Essential $p$-Dimension: Subgroup Bounds, Vanishing, and Witnesses |
| `HopfGaloisTorsor/CocycleTwist` | 56 | Cocycle-Twisted Smooth Finite Hopf Algebras, Classification, and Galois Twisting |
| `HopfGaloisTorsor/ConstantGroup` | 4 | Constant Finite Group Galois Torsors and Artin–Schreier Curve Descent |
| `HopfGaloisTorsor/GaloisDescent` | 50 | Galois Descent Classification of Smooth Finite Hopf–Galois Torsors |
| `HopfGaloisTorsor/SemidirectLift` | 9 | Semidirect Cocycle Lifting and Hilbert 90 Linear Twists |
| `NormalBorel` | 3 | Normal Closed Subgroups Containing a Borel Subgroup |
| `ParabolicProduct` | 44 | Brauer Cohomology Functors and Product Parabolics |
| `ParabolicProductProjection` | 18 | Product Parabolic Projections and Factor Normality |
| `PrimeClosure` | 18 | $p$-Closed Fields, Prime-to-$p$ Closures, and Bivariate Artin--Schreier Norm Obstructions |
| `QuasiAlgClosed` | 19 | Quasi-Algebraically Closed ($C_1$) Fields, Tsen's Theorem, and Étale Norm Surjectivity |
| `SpecialityObstruction` | 48 | Speciality, Grothendieck–Merkurjev Torsion Primes, and Smooth-Reduction Obstructions |

### Pointed Field Functors, Cohomological Invariants, and Decomposable / Semi-Decomposable Subgroups

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.CohomologicalInvariant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/CohomologicalInvariant/Basic.lean) · 52 public theorems · 20 definitions · 700 lines

Develops Serre's functorial cohomological invariants on pointed field functors over a base field `F` (evaluated on genuine field extensions `K / F` and `F`-algebra homomorphisms `σ : K →ₐ[F] L`), the canonical normalized splitting $\mathrm{Inv}(T, H) \simeq_+ \mathrm{Inv}(T, H)_{\mathrm{norm}} \times H(F)$, splitting-extension vanishing, biadditive cup-product pairings generating decomposable invariants $\mathrm{Dec}(T)$ and indecomposable invariants $\mathrm{Inv}^3(T)_{\mathrm{ind}}$, and Merkurjev–Neshitov–Zainoulline semi-decomposable invariants $\mathrm{Sdec}(T)$ together with the canonical short exact sequence $0 \to \mathrm{Sdec}(T)/\mathrm{Dec}(T) \to \mathrm{Inv}^3(T)_{\mathrm{ind}} \to \mathrm{Inv}^3(T)_{\mathrm{norm}}/\mathrm{Sdec}(T) \to 0$.

**Main declarations**

- **Pointed field functors, cohomology functors, and invariants**: `AlgebraicGeometry.PointedFieldFunctor`, `AlgebraicGeometry.CohomologyFunctor`, `AlgebraicGeometry.TorsorFunctorMorphism`, `AlgebraicGeometry.CohomologicalInvariant`, `AlgebraicGeometry.evalTrivialHom`, `AlgebraicGeometry.constInvariantHom`, `AlgebraicGeometry.IsNormalizedInvariant`, `AlgebraicGeometry.isNormalizedInvariant_iff_forall_triv`, `AlgebraicGeometry.normalizedInvariants`, `AlgebraicGeometry.invariantDecompAddEquiv`, `AlgebraicGeometry.subsingleton_normalizedInvariants_of_splitting`.
- **Cup-product pairings, decomposable, semi-decomposable, and indecomposable invariants**: `AlgebraicGeometry.CohomologyCupPairing`, `AlgebraicGeometry.cupConstInvariant`, `AlgebraicGeometry.decInvariants`, `AlgebraicGeometry.IndInv3`, `AlgebraicGeometry.eval_eq_zero_of_mem_decInvariants`, `AlgebraicGeometry.not_mem_decInvariants_of_eval_ne_zero`, `AlgebraicGeometry.localCupSubgroup`, `AlgebraicGeometry.sdecInvariants`, `AlgebraicGeometry.decInvariants_le_sdecInvariants`, `AlgebraicGeometry.SdecQuotDec`, `AlgebraicGeometry.sdecQuotDecToIndHom`, `AlgebraicGeometry.sdecQuotDecToIndHom_injective`, `AlgebraicGeometry.mem_range_sdecQuotDecToIndHom_iff`, `AlgebraicGeometry.indToQuotSdecHom`, `AlgebraicGeometry.indToQuotSdecHom_surjective`, `AlgebraicGeometry.ker_indToQuotSdecHom_eq_range`.

**Sources**: [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Blinstein & Merkurjev 2013](https://doi.org/10.2140/ant.2013.7.1643), *Cohomological invariants of algebraic tori*; [Garibaldi 2001](https://doi.org/10.1007/s00014-001-8325-8), *The Rost invariant has trivial kernel for quasi-split groups of low rank*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*


### Reductive Pushforward Comparison, Order-2 Rigidity, and Canonical Milnor $K$-Theory Witnesses

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.CohomologicalInvariant.ReductiveComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/CohomologicalInvariant/ReductiveComparison.lean) · 50 public theorems · 12 definitions · 825 lines

Builds on `CohomologicalInvariant.Basic` to establish:

1. **Contravariant pullback and Baek's reductive pushforward comparison diagram**: pullback homomorphisms `pullbackInvHom`, `pullbackNormHom`, `pullbackIndHom`, and `pullbackSdecQuotDecHom` along a torsor functor morphism $\varphi : T_H \to T_G$, preservation and reflection of $\mathrm{Dec}$ and $\mathrm{Sdec}$ under surjectivity of $\varphi$ and degree-2 normalized pullback, commutativity of the comparison square, and exactness of the comparison row (`ker_comp_pullbackIndHom_eq_range`).
2. **Under standard Lean axioms, exact-sequence equivalences and order-2 ($\mathbb{Z}/2\mathbb{Z}$) rigidity**: short-exact-sequence bijectivity and injectivity criteria, finite cardinality collapse, and isomorphism rigidity `addEquivZModTwoOfInjectiveOfNontrivial` for nontrivial subgroups of $\mathbb{Z}/2\mathbb{Z}$.
3. **Canonical instantiations and genuinely non-zero witnesses**: the Hopf–Galois torsor functor `hopfTorsorFunctor`, the mod-$m$ Milnor $K$-theory cohomology functor `milnorKModCohomologyFunctor` with graded cup-product pairing `milnorKModCup`, non-zero cup products over $\mathbb{R}$ and $\mathbb{Q}$, and genuinely non-zero normalized witnesses separating $\mathrm{Sdec}$, $\mathrm{Dec}$, and general normalized invariants (using genuinely non-zero cup-product pairings throughout).

**Main declarations**

- **Pullback along torsor morphisms and reductive comparison diagram**: `AlgebraicGeometry.pullbackInvHom`, `AlgebraicGeometry.pullbackNormHom`, `AlgebraicGeometry.pullbackInvHom_injective_of_surjective`, `AlgebraicGeometry.pullbackNormHom_injective_of_surjective`, `AlgebraicGeometry.pullbackNormHom_mem_decInvariants`, `AlgebraicGeometry.pullbackNormHom_mem_sdecInvariants`, `AlgebraicGeometry.map_decInvariants_eq`, `AlgebraicGeometry.mem_decInvariants_iff_pullback_mem`, `AlgebraicGeometry.mem_sdecInvariants_iff_pullback_mem`, `AlgebraicGeometry.pullbackIndHom`, `AlgebraicGeometry.pullbackIndHom_injective`, `AlgebraicGeometry.pullbackSdecQuotDecHom`, `AlgebraicGeometry.pullbackSdecQuotDecHom_injective`, `AlgebraicGeometry.pullbackIndHom_comp_sdecQuotDecToIndHom`, `AlgebraicGeometry.ker_comp_pullbackIndHom_eq_range`.
- **Under standard Lean axioms, exact-sequence equivalences and order-2 rigidity**: `AlgebraicGeometry.subsingleton_iff_bijective_of_exact`, `AlgebraicGeometry.addEquivOfExactSubsingleton`, `AlgebraicGeometry.injective_iff_subsingleton_of_exact`, `AlgebraicGeometry.subsingleton_of_exact_of_natCard_eq`, `AlgebraicGeometry.addEquivZModTwoOfInjectiveOfNontrivial`.
- **Canonical instantiations and non-zero witnesses**: `AlgebraicGeometry.hopfTorsorFunctor`, `AlgebraicGeometry.hopfTorsorFunctor_normalized_eval_eq_zero_of_isSepClosed`, `AlgebraicGeometry.milnorKModCohomologyFunctor`, `AlgebraicGeometry.milnorKModCup`, `AlgebraicGeometry.milnorKModCup_real_one_one_two_ne_zero`, `AlgebraicGeometry.milnorKModCup_rat_one_one_two_ne_zero`, `AlgebraicGeometry.exists_nonzero_normalized_sdec_invariant`, `AlgebraicGeometry.exists_nonzero_normalized_sdec_not_dec_invariant`, `AlgebraicGeometry.exists_nonzero_normalized_not_sdec_invariant`.

**Sources**: [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Blinstein & Merkurjev 2013](https://doi.org/10.2140/ant.2013.7.1643), *Cohomological invariants of algebraic tori*; [Garibaldi 2001](https://doi.org/10.1007/s00014-001-8325-8), *The Rost invariant has trivial kernel for quasi-split groups of low rank*; [Merkurjev 2013](https://doi.org/10.1007/s00031-013-9216-y), *Essential dimension: a survey*


### Cotensor Pushforward of Hopf–Galois Torsors and Normalized Brauer Invariants

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.CotensorPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/CotensorPushforward.lean) · 9 public theorems · 23 definitions · 1,486 lines

Develops the (under standard Lean axioms) cotensor pushforward of commutative Hopf–Galois torsors along bialgebra homomorphisms `f : Q →ₐc[k] H` (corresponding to affine group-scheme homomorphisms $\mathrm{Spec}\,H \to \mathrm{Spec}\,Q$), functoriality as a `TorsorFunctorMorphism`, normalized Brauer invariants `NormBrauerInv`, and the (under standard Lean axioms) Brauer invariant descent criterion.

**Main declarations (`namespace AlgebraicGeometry`)**

- **Cotensor pushforward**: `coactAlgHomK`, `cotensorLeftMapK`, `cotensorRightMapK`, `cotensorCarrier`, `cotensorComoduleAlgebra`, `hopfTorsorPushforward`, `hopfTorsorPushforwardCongr`, `hopfTorsorPushforward_trivial`, `hopfTorsorPushforwardBaseChange`, `torsorPushforward`, `torsorPushforward_mk`, `torsorPushforward_one`, `torsorPushforwardMorphism`.
- **Normalized Brauer invariants and descent**: `NormBrauerInv`, `NormBrauerInv.eval`, `NormBrauerInv.eval_one`, `NormBrauerInv.eval_mul`, `NormBrauerInv.eval_triv`, `NormBrauerInv.evalHom`, `NormBrauerInv.pullbackHom`, `NormBrauerInv.pullbackHom_eval`, `HasInjectiveVersalBrauerEval`, `NormBrauerInv.eq_one_of_eval_versal_eq_one_of_pullback_injective`.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Schneider 1990](https://doi.org/10.1007/bf02764619), *Principal homogeneous spaces for arbitrary Hopf algebras*; [Blinstein & Merkurjev 2013](https://doi.org/10.2140/ant.2013.7.1643), *Cohomological invariants of algebraic tori*; [Duncan & Reichstein 2015](https://doi.org/10.1090/s1056-3911-2015-00644-0), *Versality of algebraic group actions and rational points on twisted varieties*


### Essential Dimension of Pointed Field Functors and Central Simple Algebra Classes

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.EssentialDimension.AlgClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/EssentialDimension/AlgClass.lean) · 51 public theorems · 14 definitions · 747 lines

Develops the canonical functorial essential dimension and essential $p$-dimension for arbitrary `AlgebraicGeometry.PointedFieldFunctor`s over a field $F$ (covering descent, pushforward monotonicity along `TorsorFunctorMorphism`, base-field monotonicity, and Merkurjev's $p$-surjective comparison theorem), and specializes to the pointed functor `AlgebraicGeometry.algClassFunctor` of isomorphism classes of central simple algebras of degree $d$ and exponent dividing $e$.

**Main declarations**

- `AlgebraicGeometry.PointedFieldFunctor.DescendsTo`, `AlgebraicGeometry.PointedFieldFunctor.essentialDim`, `AlgebraicGeometry.PointedFieldFunctor.elemEssentialDimAt`, `AlgebraicGeometry.PointedFieldFunctor.supEssentialDim`, `AlgebraicGeometry.PointedFieldFunctor.supEssentialDimAt`: functorial descent, essential dimension, and essential $p$-dimension of pointed field functors.
- `AlgebraicGeometry.PointedFieldFunctor.essentialDim_le_of_map`, `AlgebraicGeometry.PointedFieldFunctor.essentialDim_pushforward_le`, `AlgebraicGeometry.PointedFieldFunctor.supEssentialDim_le_of_surjective`, `AlgebraicGeometry.PointedFieldFunctor.supEssentialDimAt_le_of_pSurjective`, `AlgebraicGeometry.PointedFieldFunctor.supEssentialDimAt_le_supEssentialDim`: pushforward, surjectivity, and $p$-surjectivity bounds.
- `AlgebraicGeometry.IsAlgClass`, `AlgebraicGeometry.AlgClass`, `AlgebraicGeometry.algClassFunctor`, `AlgebraicGeometry.algClassFunctor_supEssentialDim_baseChange_le`, `AlgebraicGeometry.algClassFunctor_supEssentialDimAt_baseChange_le`, `AlgebraicGeometry.algClassFunctor_triv_of_isAlgClosed`, `AlgebraicGeometry.realQuaternion_ne_triv_algClassFunctor`: central simple algebra functor $\mathrm{Alg}(d, e)$ and nontriviality witnesses.

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Berhuy & Favi 2003](https://doi.org/10.4171/dm/145), *Essential dimension: A functorial point of view (after A. Merkurjev)*; [Merkurjev 2013](https://doi.org/10.1007/s00031-013-9216-y), *Essential dimension: a survey*; [Karpenko & Merkurjev 2008](https://doi.org/10.1007/s00222-007-0106-6), *Essential dimension of finite p-groups*; [Reichstein 2000](https://doi.org/10.1007/bf01679716), *On the notion of essential dimension for algebraic groups*


### Essential Dimension and Essential $p$-Dimension: Foundations and Base-Field Monotonicity

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.EssentialDimension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/EssentialDimension/Basic.lean) · 26 public theorems · 14 definitions · 1,021 lines

Develops the canonical definitions and foundational API of essential dimension (`AlgebraicGeometry.HopfTorsorClass.essentialDim`, `HopfAlgebra.essentialDim`) and essential $p$-dimension (`HopfAlgebra.essentialDimAt`) for affine group schemes represented by commutative Hopf algebras over a field $F$, valued in `ℕ∞` (`ENat`), together with bialgebra-isomorphism invariance and base-field monotonicity.

**Main declarations**

- `AlgebraicGeometry.HopfTorsorClass.descendsTo_top`, `AlgebraicGeometry.HopfTorsorClass.essentialDim`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_def`, `AlgebraicGeometry.HopfTorsorClass.exists_descendsTo_essentialDim`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_le_of_descendsTo`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_le_trdeg`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_le_iff`, `AlgebraicGeometry.HopfTorsorClass.le_essentialDim_iff`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_one`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_eq_zero_iff`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_le_of_baseChange`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_baseChange_eq_of_algEquiv`: essential dimension of a Hopf–Galois torsor class and its descent, triviality, and base-change properties.
- `HopfAlgebra.essentialDim`, `HopfAlgebra.essentialDim_def`, `HopfAlgebra.essentialDimAt`, `HopfAlgebra.essentialDimAt_def`, `HopfAlgebra.essentialDim_le_iff`, `HopfAlgebra.essentialDimAt_le_iff`, `HopfAlgebra.essentialDim_le_essentialDim`, `HopfAlgebra.essentialDim_le_essentialDimAt`, `HopfAlgebra.essentialDimAt_le_essentialDim`, `HopfAlgebra.essentialDim_self`, `HopfAlgebra.essentialDimAt_self`: essential dimension and essential $p$-dimension of affine group schemes $\mathrm{Spec}\,H$.
- `HopfAlgebra.essentialDim_eq_of_bialgEquiv`, `HopfAlgebra.essentialDimAt_eq_of_bialgEquiv`, `HopfAlgebra.essentialDim_baseChange_le`, `HopfAlgebra.essentialDimAt_baseChange_le`, `HopfAlgebra.essentialDim_coordinateRing_le`, `HopfAlgebra.essentialDimAt_coordinateRing_le`: bialgebra-isomorphism invariance and base-field monotonicity.

**Sources**: [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Buhler & Reichstein 1997](https://doi.org/10.1023/a:1000144403695), *On the essential dimension of a finite group*; [Reichstein 2000](https://doi.org/10.1007/bf01679716), *On the notion of essential dimension for algebraic groups*; [Berhuy & Favi 2003](https://doi.org/10.4171/dm/145), *Essential dimension: A functorial point of view (after A. Merkurjev)*; [Merkurjev 2013](https://doi.org/10.1007/s00031-013-9216-y), *Essential dimension: a survey*


### Essential Dimension and Essential $p$-Dimension: Subgroup Bounds, Vanishing, and Witnesses

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.EssentialDimension.SubgroupBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/EssentialDimension/SubgroupBounds.lean) · 20 public theorems · 0 definitions · 895 lines

Develops subgroup monotonicity and prime-to-$p$ subgroup invariance of essential ($p$-)dimension for smooth finite commutative Hopf algebras, prime-to-$p$ vanishing and the divisibility lower bound $\mathrm{ed}_F(H; p) \ge 1$ when $p \mid \dim_F H$, and exact computations and non-vacuity witnesses for constant finite groups.

**Main declarations**

- `AlgebraicGeometry.HopfTorsorClass.essentialDim_pushforward_le`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_le_pushforward_of_surjective`, `AlgebraicGeometry.HopfTorsorClass.essentialDim_pushforward_eq_of_surjective`, `AlgebraicGeometry.HopfTorsorClass.surjective_pushforward_of_isPClosed`: pushforward invariance of torsor-class essential dimension along closed subgroup schemes and surjectivity of pushforward over $p$-closed fields for prime-to-$p$ index subgroups.
- `HopfAlgebra.essentialDim_le_of_surjective`, `HopfAlgebra.essentialDimAt_le_of_surjective`, `HopfAlgebra.essentialDimAt_eq_of_surjective`, `HopfAlgebra.essentialDim_coordinateRing_subgroup_le`, `HopfAlgebra.essentialDimAt_coordinateRing_subgroup_le`, `HopfAlgebra.essentialDimAt_coordinateRing_subgroup_eq`: subgroup monotonicity and prime-to-$p$ subgroup invariance for smooth finite group schemes and constant finite groups.
- `HopfAlgebra.essentialDimAt_eq_zero_of_not_dvd_finrank`, `HopfAlgebra.one_le_essentialDimAt_of_dvd_finrank`, `HopfAlgebra.essentialDimAt_eq_zero_iff_not_dvd_finrank`: prime-to-$p$ vanishing and divisibility lower bound $\mathrm{ed}_F(H; p) \ge 1$ when $p \mid \dim_F H$.
- `HopfAlgebra.essentialDim_coordinateRing_punit`, `HopfAlgebra.essentialDimAt_coordinateRing_punit`, `HopfAlgebra.essentialDimAt_coordinateRing_zmodThree_two`, `HopfAlgebra.essentialDim_coordinateRing_zmod_le_one_of_charP`, `HopfAlgebra.essentialDimAt_coordinateRing_zmod_eq_one_of_charP`, `HopfAlgebra.essentialDim_coordinateRing_zmod_eq_one_of_charP`, `HopfAlgebra.essentialDim_zmodTwo_witnesses`: exact computations and non-vacuity witnesses.

**Sources**: [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Buhler & Reichstein 1997](https://doi.org/10.1023/a:1000144403695), *On the essential dimension of a finite group*; [Reichstein 2000](https://doi.org/10.1007/bf01679716), *On the notion of essential dimension for algebraic groups*; [Reichstein & Youssin 2000](https://doi.org/10.4153/cjm-2000-043-5), *Essential Dimensions of Algebraic Groups and a Resolution Theorem for G-Varieties*; [Karpenko & Merkurjev 2008](https://doi.org/10.1007/s00222-007-0106-6), *Essential dimension of finite p-groups*


### Cocycle-Twisted Smooth Finite Hopf Algebras, Classification, and Galois Twisting

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.HopfGaloisTorsor.CocycleTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/HopfGaloisTorsor/CocycleTwist.lean) · 56 public theorems · 44 definitions · 1,486 lines

1. Discrete type tags `HopfAlgebra.AutGroup Γ`, `HopfAlgebra.AutSemidirect Γ`, and `HopfAlgebra.TwistedGroup Γ τ` avoiding orphan instances on `MulAut Γ` and `SemidirectProduct`.

**Main declarations**

- `HopfAlgebra.AutGroup`, `HopfAlgebra.AutSemidirect`, `HopfAlgebra.TwistedGroup`: discrete topological group tags for automorphism groups, holomorphs, and Galois-twisted finite groups.
- `HopfAlgebra.twistedAlgebra`, `HopfAlgebra.twistedAlgebraBaseChangeEquiv`, `HopfAlgebra.twistedAlgebraMap`: Galois-twisted commutative algebras, base-change descent, and functoriality.
- `HopfAlgebra.twistedCoordinateRing`, `HopfAlgebra.twistedCoordinateBaseChangeEquiv`, `HopfAlgebra.finrank_twistedCoordinateRing`, `HopfAlgebra.sepClosedPointsTwistedEquiv`, `HopfAlgebra.sepClosedPointsTwistedEquivSelf`, `HopfAlgebra.twistedCoordinateRingOneEquiv`: cocycle-twisted smooth finite commutative Hopf algebras and their geometric points.
- `HopfAlgebra.galoisActionHom`, `HopfAlgebra.equivTwistedCoordinateRing`, `AlgebraicGeometry.HopfTorsorClass.congrBialgEquiv`: classification of smooth finite commutative Hopf algebras and induced bijection on torsor classes.
- `HopfAlgebra.realInvTwist`, `HopfAlgebra.realInvTwist_ne_one`, `HopfAlgebra.isEmpty_bialgEquiv_realInvTwist_constant`: non-constant smooth finite twist witness over `ℝ`.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Childs 2000](https://doi.org/10.1090/surv/080), *Taming Wild Extensions: Hopf Algebras and Local Galois Module Theory*; [Greither & Pareigis 1987](https://doi.org/10.1016/0021-8693(87)90029-9), *Hopf Galois theory for separable field extensions*; [Schneider 1990](https://doi.org/10.1007/bf02764619), *Principal homogeneous spaces for arbitrary Hopf algebras*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*


### Constant Finite Group Galois Torsors and Artin–Schreier Curve Descent

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.HopfGaloisTorsor.ConstantGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/HopfGaloisTorsor/ConstantGroup.lean) · 4 public theorems · 3 definitions · 668 lines

Specializes the coordinate-ring theory of smooth finite commutative Hopf–Galois torsors from `PaperLib.AlgebraicGeometry.Scheme.ReductiveGroupTorsor.HopfGaloisTorsor.Basic` to constant finite group schemes represented by `TauCeti.ConstantGroup.coordinateRing`: proves smoothness and module-finiteness of the coordinate Hopf algebra, surjectivity of the unit norm on trivial constant-group torsors, the canonical Hopf–Galois torsor associated to a finite Galois field extension, a non-descending $(\mathbb{Z}/2\mathbb{Z})_F$-torsor witness over $\overline{\mathbb{Q}}(t)$, and characteristic-$p$ Artin–Schreier curve descent to an intermediate field of transcendence degree at most $1$.

**Main declarations**

- `TauCeti.ConstantGroup.instIsSmoothFiniteCoordinateRing`: smoothness and module-finiteness of `TauCeti.ConstantGroup.coordinateRing R Γ` for finite groups `Γ`.
- `TauCeti.ConstantGroup.surjective_normUnits_trivial_torsor`: surjectivity of `normUnits K` on the trivial constant-group torsor over any field extension `K/F`.
- `TauCeti.ConstantGroup.galoisTorsor`, `TauCeti.ConstantGroup.galoisTorsor_carrier`: canonical `coordinateRing F Γ`-Hopf–Galois torsor attached to a finite Galois extension `L/K` with Galois group `Γ`.
- `TauCeti.ConstantGroup.exists_not_descendsTo`: explicit $(\mathbb{Z}/2\mathbb{Z})_F$-torsor over $\overline{\mathbb{Q}}(t)$ failing to descend to $\overline{\mathbb{Q}}$.
- `TauCeti.ConstantGroup.exists_descendsTo_trdeg_le_one_of_charP`: Artin–Schreier curve descent for $(\mathbb{Z}/p\mathbb{Z})_F$-torsors in characteristic $p$ to an intermediate field of transcendence degree $\le 1$.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Greither & Pareigis 1987](https://doi.org/10.1016/0021-8693(87)90029-9), *Hopf Galois theory for separable field extensions*; [Buhler & Reichstein 1997](https://doi.org/10.1023/a:1000144403695), *On the essential dimension of a finite group*


### Galois Descent Classification of Smooth Finite Hopf–Galois Torsors

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.HopfGaloisTorsor.GaloisDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/HopfGaloisTorsor/GaloisDescent.lean) · 50 public theorems · 28 definitions · 1,489 lines

Classifies fppf torsors under a smooth finite commutative Hopf algebra `H` over a field `F` across any field extension `K/F` by continuous nonabelian Galois cohomology.

**Main declarations**

- `HopfAlgebra.SepClosedPoints`, `HopfAlgebra.natCard_sepClosedPoints_eq_finrank`, `HopfAlgebra.sepClosedBaseChangeEquiv`, `HopfAlgebra.sepClosedPointsMapDomain`, `HopfAlgebra.sepClosedPointsMapValue`, `HopfAlgebra.sepClosedPointsMapValueEquiv`
- `AlgebraicGeometry.HopfGaloisTorsor.actPoint`, `AlgebraicGeometry.HopfGaloisTorsor.nonempty_algHom_separableClosure`, `AlgebraicGeometry.HopfGaloisTorsor.existsUnique_actPoint_eq`, `AlgebraicGeometry.HopfGaloisTorsor.cocycleOfPoint`
- `AlgebraicGeometry.hopfTorsorClassEquivNonabelianH1`, `AlgebraicGeometry.hopfTorsorClassEquivNonabelianH1_baseChange`
- `HopfAlgebra.sepClosedPointsCoordinateRingEquiv`, `AlgebraicGeometry.hopfTorsorClassCoordinateRingEquivConjContinuousHom`, `AlgebraicGeometry.HopfTorsorClass.pushforward`
- `AlgebraicGeometry.exists_hopfTorsorClass_ne_one_real`, `AlgebraicGeometry.nontrivial_hopfTorsorClass_real_zmodTwo`, `AlgebraicGeometry.subsingleton_hopfTorsorClass_algebraicClosure_rat`

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Greither & Pareigis 1987](https://doi.org/10.1016/0021-8693(87)90029-9), *Hopf Galois theory for separable field extensions*; [Schneider 1990](https://doi.org/10.1007/bf02764619), *Principal homogeneous spaces for arbitrary Hopf algebras*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Semidirect Cocycle Lifting and Hilbert 90 Linear Twists

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.HopfGaloisTorsor.SemidirectLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/HopfGaloisTorsor/SemidirectLift.lean) · 9 public theorems · 4 definitions · 288 lines

Develops the cocycle-lifting interface into the holomorph `HopfAlgebra.AutSemidirect Γ` and the Hilbert's Theorem 90 triviality of Galois-twisted finite-dimensional linear representations:

1. **Semidirect cocycle lifting**: continuous $1$-cocycles for `HopfAlgebra.TwistedGroup Γ τ` are in exact bijection with continuous homomorphisms `G →ₜ* HopfAlgebra.AutSemidirect Γ` lifting `τ` along `HopfAlgebra.AutSemidirect.rightHom`, yielding a natural cohomology map `HopfAlgebra.nonabelianH1ToConjSemidirect` to conjugacy classes of continuous homomorphisms.
2. **Hilbert 90 linear twist triviality**: for any finite-dimensional representation `ρ` of `HopfAlgebra.AutSemidirect Γ` over `F` and continuous homomorphism `τ : TauCeti.AbsoluteGaloisGroup F →ₜ* HopfAlgebra.AutGroup Γ`, the Galois-twisted `F`-vector space `HopfAlgebra.twistedModule F τ ρ` is `F`-linearly isomorphic to `V` and hence preserves dimension.

**Main declarations**

- `HopfAlgebra.cocycleToSemidirectHom`, `HopfAlgebra.cocycleEquivSemidirectHomFiber`, `HopfAlgebra.mk_eq_mk_iff_exists_inl_conj`, `HopfAlgebra.nonabelianH1ToConjSemidirect`, `HopfAlgebra.nonabelianH1ToConjSemidirect_map`: exact fiber bijection and natural cohomology lift from twisted cocycles into `HopfAlgebra.AutSemidirect Γ`.
- `HopfAlgebra.twistedModule`, `HopfAlgebra.mem_twistedModule_iff`, `HopfAlgebra.nonempty_linearEquiv_twistedModule`, `HopfAlgebra.finrank_twistedModule`: Galois-twisted linear representation modules and Hilbert 90 triviality.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Greither & Pareigis 1987](https://doi.org/10.1016/0021-8693(87)90029-9), *Hopf Galois theory for separable field extensions*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Normal Closed Subgroups Containing a Borel Subgroup

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.NormalBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/NormalBorel.lean) · 3 public theorems · 0 definitions · 823 lines

Proves under standard Lean axioms that over an algebraically closed field, any normal closed subgroup of a smooth connected finite-type affine algebraic group that contains a Borel subgroup coincides with the entire ambient group:

1. **Closed projective-orbit coinvariants (`TauCeti.HopfIdeal`)**: combines fpqc descent for global sections on a closed projective orbit with rigidity of global functions on reduced connected proper varieties over an algebraically closed field to show that the line-stabilizer coinvariants are trivial (`⊥`), and lifts coinvariance from the reduced closure `vanishingIdeal (D(k))` to `D` via a Frobenius power in positive characteristic.
2. **Main theorem (`eq_bot_of_isNormal_of_le_isBorelOverAlgClosed`)**: proves by strong induction on the Lie-algebra dimension that every normal Hopf ideal `N ≤ B` of a smooth geometrically connected finite-type affine group `H` over an algebraically closed field equals `⊥`.
3. **Active `[Nontrivial]` witness and disconnected counterexample**: instantiates the theorem on `GL₂` over `AlgebraicClosure ℚ` with the upper-triangular Borel `B ≠ ⊥`, and shows that the connectedness hypothesis is sharp via `N = B = augmentation` on `ConstantGroup (ZMod 2)`.

**Main declarations**

- `TauCeti.HopfIdeal.eq_bot_of_isNormal_of_le_isBorelOverAlgClosed`
- `TauCeti.HopfIdeal.exists_gl2_forall_isNormal_le_isBorel_eq_bot`
- `TauCeti.HopfIdeal.exists_disconnected_isNormal_le_isBorel_ne_bot`

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Borel & Tits 1965](https://doi.org/10.1007/bf02684375), *Groupes réductifs*


### Brauer Cohomology Functors and Product Parabolics

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.ParabolicProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/ParabolicProduct.lean) · 44 public theorems · 7 definitions · 1,153 lines

Provides the (under standard Lean axioms) Brauer-group cohomology functor, normalized Brauer invariant order comparison, and product Hopf-ideal theory for Borel and parabolic subgroups of direct products of finite-type affine group schemes:

1. **Brauer cohomology functor and normalized order preservation (`AlgebraicGeometry`)**: packages `K ↦ Additive (BrauerGroup.{u, u} K)` as a `CohomologyFunctor.{u, u + 1} F` (`brauerCohomologyFunctor`), provides `evalNormalizedHom`, proves order-divisibility and order-equality criteria for normalized Brauer invariants (including along pointwise-surjective `TorsorFunctorMorphism`s via `pullbackNormHom`), and records algebraic-closure vanishing.
2. **Product Hopf ideals, Borel subgroups, and parabolics (`TauCeti.HopfIdeal`)**: constructs the product Hopf ideal `prodIdeal I₁ I₂` cutting out $(H_1 \otimes H_2) / \mathrm{prodIdeal}(I_1, I_2) \cong (H_1 / I_1) \otimes (H_2 / I_2)$, establishes its factor retractions (`comap_includeLeft_prodIdeal`, `comap_includeRight_prodIdeal`), base-change compatibility (`map_baseChangeHopfIdeal_prodIdeal`), smoothness, closure of `IsBorelCandidate`, `IsBorelOverAlgClosed`, `IsBorel`, `IsParabolicOverAlgClosed`, and `IsParabolic` under `prodIdeal`, and the properness criterion `prodIdeal I₁ ⊥ ≠ ⊥ ↔ I₁ ≠ ⊥`.
3. **Active `[Nontrivial]` witnesses**: exhibits a nontrivial element of order $2$ in `(brauerCohomologyFunctor ℝ).obj ℝ` (from $[ℍ[\mathbb{R}]]$), vanishing over $\mathbb{C}$, a non-zero normalized Brauer invariant of exact order $2$, a proper parabolic subgroup `prodIdeal P₁ ⊥ ≠ ⊥` of $\mathrm{GL}_2 \times \mathrm{GL}_2$ over $\mathbb{Q}$, and a non-parabolic trivial subgroup `augmentation` of $\mathrm{GL}_2$.

**Main declarations**

- **Brauer cohomology functor (`namespace AlgebraicGeometry`)**: `AlgebraicGeometry.brauerCohomologyFunctor`, `AlgebraicGeometry.brauerCohomologyFunctor_def`, `AlgebraicGeometry.brauerCohomologyFunctor_obj`, `AlgebraicGeometry.brauerCohomologyFunctor_map`, `AlgebraicGeometry.brauerCohomologyFunctor_map_of_algebra`, `AlgebraicGeometry.evalNormalizedHom`, `AlgebraicGeometry.evalNormalizedHom_def`, `AlgebraicGeometry.evalNormalizedHom_apply`, `AlgebraicGeometry.brauerCohomologyFunctor_eval_eq_zero_of_isAlgClosed`, `AlgebraicGeometry.pow_eval_eq_one_of_nsmul_eq_zero`, `AlgebraicGeometry.pow_addOrderOf_eval_eq_one`, `AlgebraicGeometry.orderOf_eval_dvd_addOrderOf`, `AlgebraicGeometry.addOrderOf_eval_eq_of_injective`, `AlgebraicGeometry.orderOf_eval_eq_addOrderOf_of_injective`, `AlgebraicGeometry.addOrderOf_pullbackNormHom_dvd`, `AlgebraicGeometry.addOrderOf_pullbackNormHom_eq_of_surjective`.
- **Product Hopf ideals and parabolics (`namespace TauCeti.HopfIdeal`)**: `TauCeti.HopfIdeal.prodIdeal`, `TauCeti.HopfIdeal.prodIdeal_def`, `TauCeti.HopfIdeal.prodIdeal_toIdeal`, `TauCeti.HopfIdeal.prodIdeal_le_iff_toIdeal`, `TauCeti.HopfIdeal.prodIdeal_le_iff`, `TauCeti.HopfIdeal.comap_includeLeft_prodIdeal`, `TauCeti.HopfIdeal.comap_includeRight_prodIdeal`, `TauCeti.HopfIdeal.prodIdeal_le_prodIdeal_iff`, `TauCeti.HopfIdeal.prodIdeal_inj`, `TauCeti.HopfIdeal.prodIdeal_eq_bot_iff`, `TauCeti.HopfIdeal.prodIdeal_bot_ne_bot_iff`, `TauCeti.HopfIdeal.quotientProdIdealIso`, `TauCeti.HopfIdeal.quotientProdIdealFiniteTypeIso`, `TauCeti.HopfIdeal.smooth_quotient_prodIdeal`, `TauCeti.HopfIdeal.map_baseChangeHopfIdeal_prodIdeal`, `TauCeti.HopfIdeal.IsBorelCandidate.prodIdeal`, `TauCeti.HopfIdeal.IsBorelCandidate.comap_includeLeft`, `TauCeti.HopfIdeal.IsBorelCandidate.comap_includeRight`, `TauCeti.HopfIdeal.IsBorelOverAlgClosed.prodIdeal`, `TauCeti.HopfIdeal.IsBorel.prodIdeal`, `TauCeti.HopfIdeal.IsParabolicOverAlgClosed.prodIdeal`, `TauCeti.HopfIdeal.IsParabolic.prodIdeal`, `TauCeti.HopfIdeal.IsParabolic.prodIdeal_bot`, `TauCeti.HopfIdeal.IsParabolic.bot_prodIdeal`.
- **Active `[Nontrivial]` witnesses**: `AlgebraicGeometry.exists_brauerCohomologyFunctor_real_order_two`, `AlgebraicGeometry.brauerCohomologyFunctor_complex_subsingleton`, `AlgebraicGeometry.exists_brauerNormalizedInvariant_addOrderOf_eq_two`, `TauCeti.HopfIdeal.exists_nontrivial_isParabolic_prodIdeal_bot`, `TauCeti.HopfIdeal.exists_not_isParabolic`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Borel & Tits 1965](https://doi.org/10.1007/bf02684375), *Groupes réductifs*; [Blinstein & Merkurjev 2013](https://doi.org/10.2140/ant.2013.7.1643), *Cohomological invariants of algebraic tori*


### Product Parabolic Projections and Factor Normality

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.ParabolicProductProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/ParabolicProductProjection.lean) · 18 public theorems · 0 definitions · 1,040 lines

Proves under standard Lean axioms that any nontrivial parabolic subgroup of a direct product of smooth geometrically connected affine algebraic groups projects to a parabolic subgroup on each factor and cannot be simultaneously dominant onto both factors:

1. **Product projections and factor normality (`TauCeti.HopfIdeal`)**: establishes the coordinate projection identities `map_projectLeft_prodIdeal`, `map_projectRight_prodIdeal`, and `eq_bot_of_map_projectLeft_eq_bot_of_map_projectRight_eq_bot`, the Borel product decomposition `IsBorelOverAlgClosed.eq_prodIdeal`, `baseChangeHopfIdeal_comap` and its tensor-product compatibilities, parabolic projection stability (`IsParabolic.comap_includeLeft`, `IsParabolic.comap_includeRight`), and normality of dominant intersections (`isNormal_map_projectLeft_of_comap_includeLeft_eq_bot`, `isNormal_map_projectRight_of_comap_includeRight_eq_bot`).
2. **Parabolic projections of nontrivial product parabolics (`isParabolic_comap_includeLeft_and_right_of_ne_bot`)**: over an arbitrary field, for smooth geometrically connected `H₁, H₂`, any proper/nontrivial parabolic `Q ≠ ⊥` of `H₁ ⊗ H₂` has parabolic factor projections `Q.comap includeLeft`, `Q.comap includeRight`, at least one of which is nonzero (`≠ ⊥`), combining factor normality with `eq_bot_of_isNormal_of_le_isBorelOverAlgClosed` from `NormalBorel`.
3. **Active `[Nontrivial]` witness and disconnected counterexample**: instantiates `isParabolic_comap_includeLeft_and_right_of_ne_bot` on `GL₂ × GL₂` over `ℚ`, and exhibits the diagonal subgroup of `ConstantGroup (ZMod 2) × ConstantGroup (ZMod 2)` showing necessity of the connectedness hypotheses.

**Main declarations**

- **Product projections and normality (`namespace TauCeti.HopfIdeal`)**: `TauCeti.HopfIdeal.map_projectLeft_prodIdeal`, `TauCeti.HopfIdeal.map_projectRight_prodIdeal`, `TauCeti.HopfIdeal.eq_bot_of_map_projectLeft_eq_bot_of_map_projectRight_eq_bot`, `TauCeti.HopfIdeal.IsBorelOverAlgClosed.eq_prodIdeal`, `TauCeti.HopfIdeal.IsBorelOverAlgClosed.comap_includeLeft`, `TauCeti.HopfIdeal.IsBorelOverAlgClosed.comap_includeRight`, `TauCeti.HopfIdeal.baseChangeHopfIdeal_comap`, `TauCeti.HopfIdeal.baseChangeHopfIdeal_comap_includeLeft`, `TauCeti.HopfIdeal.baseChangeHopfIdeal_comap_includeRight`, `TauCeti.HopfIdeal.IsParabolicOverAlgClosed.comap_includeLeft`, `TauCeti.HopfIdeal.IsParabolicOverAlgClosed.comap_includeRight`, `TauCeti.HopfIdeal.IsParabolic.comap_includeLeft`, `TauCeti.HopfIdeal.IsParabolic.comap_includeRight`, `TauCeti.HopfIdeal.isNormal_map_projectLeft_of_comap_includeLeft_eq_bot`, `TauCeti.HopfIdeal.isNormal_map_projectRight_of_comap_includeRight_eq_bot`.
- **Main theorem under standard Lean axioms**: `TauCeti.HopfIdeal.isParabolic_comap_includeLeft_and_right_of_ne_bot`.
- **Active `[Nontrivial]` witness and counterexample**: `TauCeti.HopfIdeal.exists_gl2_prod_isParabolic_comap_ne_bot`, `TauCeti.HopfIdeal.exists_disconnected_isParabolic_ne_bot_comap_eq_bot`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Borel & Tits 1965](https://doi.org/10.1007/bf02684375), *Groupes réductifs*


### $p$-Closed Fields, Prime-to-$p$ Closures, and Bivariate Artin--Schreier Norm Obstructions

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.PrimeClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/PrimeClosure.lean) · 18 public theorems · 3 definitions · 686 lines

Develops $p$-closed field characterizations (`Field.isPClosed_tfae`), bivariate maximal prime-to-$p$ closures (`Field.BivarPClosure`) on top of `PaperLib.FieldTheory.Galois.PClosedField` (`Field.IsPClosed`, `Field.pClosure`), polynomial left-multiplication matrix determinant degrees (`Algebra.polyLeftMulMatrix`), and characteristic-$p$ Artin--Schreier norm obstructions.

**Main declarations**

- `Real.not_isPClosed_three`, `Rat.not_isPClosed`, `Field.IsPClosed.of_forall_finrank_not_dvd`, `Field.isPClosed_tfae`, `Field.BivarPClosure`, `Field.BivarPClosure.ringEquivPClosure`, `Field.BivarPClosure.isPClosed`.
- `Algebra.polyLeftMulMatrix`, `Algebra.det_polyLeftMulMatrix_ne_zero`, `Algebra.natDegree_det_polyLeftMulMatrix`, `RatFunc.dvd_of_norm_eq_X_zpow`, `RatFunc.dvd_of_norm_eq_X_pow`, `RatFunc.pow_sub_ne_X`, `Field.BivarPClosure.exists_cyclic_galois_notMem_range_normUnits`.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Karpenko & Merkurjev 2008](https://doi.org/10.1007/s00222-007-0106-6), *Essential dimension of finite p-groups*; [Berhuy & Favi 2003](https://doi.org/10.4171/dm/145), *Essential dimension: A functorial point of view (after A. Merkurjev)*; [Buhler & Reichstein 1997](https://doi.org/10.1023/a:1000144403695), *On the essential dimension of a finite group*


### Quasi-Algebraically Closed ($C_1$) Fields, Tsen's Theorem, and Étale Norm Surjectivity

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.QuasiAlgClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/QuasiAlgClosed.lean) · 19 public theorems · 1 definitions · 780 lines

Quasi-algebraically closed ($C_1$) fields in the sense of Chevalley, Tsen, and Lang: a field `K` satisfies `Field.IsC1 K` when every homogeneous polynomial of positive degree `d` in `n > d` variables over `K` admits a nonzero zero in `Fin n → K`.

**Main declarations**

- `Field.IsC1`, `Field.isC1_iff`: quasi-algebraically closed ($C_1$) field mixin and characterization.
- `RingEquiv.isC1`, `RingEquiv.isC1_iff`, `AlgEquiv.isC1`, `AlgEquiv.isC1_iff`: transfer of `Field.IsC1` across ring and algebra equivalences.
- `MvPolynomial.exists_ne_zero_eval_eq_zero_of_isAlgClosed`: common nonzero zero of `c < N` positive-degree homogeneous polynomials in `N` variables over an algebraically closed field.
- `Field.IsC1.of_isAlgClosed`, `Field.instIsC1OfIsAlgClosed`: algebraically closed fields are $C_1$.
- `Field.IsC1.of_finite`, `Field.instIsC1OfFinite`: finite fields are $C_1$ (Chevalley's theorem).
- `Field.IsC1.of_isAlgebraic`: algebraic extensions of $C_1$ fields are $C_1$ (Lang's theorem).
- `Field.IsC1.ratFunc`, `Field.instIsC1RatFunc`: rational function fields `RatFunc k` over an algebraically closed field `k` are $C_1$ (Tsen's theorem for `k(t)`).
- `Field.IsC1.of_trdeg_le_one`, `Field.IsC1.of_toENat_trdeg_le_one`: every field extension of transcendence degree at most `1` over an algebraically closed field is $C_1$ (full Tsen theorem).
- `Field.IsC1.exists_norm_eq`, `Field.IsC1.surjective_norm_of_etale`, `Field.IsC1.surjective_normUnits_of_etale`: surjectivity of field norms, nontrivial étale algebra norms, and finite étale unit norms over $C_1$ fields.
- `RatFunc.not_isAlgClosed`, `Field.exists_isC1_and_not_isAlgClosed`, `Real.not_isC1`, `Rat.not_isC1`: non-vacuity and non-tautology witnesses separating `IsAlgClosed`, `Field.IsC1`, and general fields.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Lang 1952](https://doi.org/10.2307/1969785), *On Quasi Algebraic Closure*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Speciality, Grothendieck–Merkurjev Torsion Primes, and Smooth-Reduction Obstructions

`PaperLib.AlgebraicGeometry.ReductiveGroupTorsor.SpecialityObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ReductiveGroupTorsor/SpecialityObstruction.lean) · 48 public theorems · 8 definitions · 576 lines

Develops speciality, $C_1$-triviality, Grothendieck and Merkurjev torsion-prime predicates, and the Reichstein–Vistoli smooth-reduction obstruction theorem over `PointedFieldFunctor`, `TorsorFunctorMorphism`, `hopfTorsorFunctor`, `Field.IsC1`, and `Field.IsPClosed`.

**Main declarations (in `namespace AlgebraicGeometry`)**

- **Predicates**: `PointedFieldFunctor.IsSepClosedTrivial`, `PointedFieldFunctor.IsSpecial`, `PointedFieldFunctor.IsC1Trivial`, `TorsorFunctorMorphism.AdmitsStructureReduction`, `PointedFieldFunctor.HasGrothendieckTorsionPrimes`, `PointedFieldFunctor.HasMerkurjevTorsionPrimes` (`_def`/`_iff` APIs).
- **Vanishing, TFAE & Obstruction**: `PointedFieldFunctor.IsC1Trivial.of_isSpecial`, `PointedFieldFunctor.hopfTorsorFunctor_isSepClosedTrivial`, `PointedFieldFunctor.IsC1Trivial.eq_triv_of_finite`, `PointedFieldFunctor.IsC1Trivial.eq_triv_of_trdeg_le_one`, `PointedFieldFunctor.IsC1Trivial.eq_triv_of_toENat_trdeg_le_one`, `TorsorFunctorMorphism.app_eq_triv_of_descendsTo_trdeg_le_one`, `TorsorFunctorMorphism.app_eq_triv_of_descendsTo_toENat_trdeg_le_one`, `TorsorFunctorMorphism.app_eq_triv_of_forall_descendsTo_trdeg_le_one`, `PointedFieldFunctor.HasGrothendieckTorsionPrimes.eq_triv_of_isPClosed_of_notMem`, `PointedFieldFunctor.isSpecial_tfae`, `TorsorFunctorMorphism.not_admitsStructureReduction_of_forall_pClosed_descendsTo`, `TorsorFunctorMorphism.not_admitsStructureReduction_of_hasMerkurjevTorsionPrimes`, `TorsorFunctorMorphism.not_admitsStructureReduction_constantZMod_of_charP`.
- **Witnesses**: `PointedFieldFunctor.trivial`, `PointedFieldFunctor.trivial_isSpecial`, `PointedFieldFunctor.trivial_isC1Trivial`, `PointedFieldFunctor.trivial_hasGrothendieckTorsionPrimes_empty`, `PointedFieldFunctor.trivial_hasMerkurjevTorsionPrimes_empty`, `hopfTorsorFunctor_algClosure_rat_zmodTwo_isSepClosedTrivial`, `hopfTorsorFunctor_algClosure_rat_zmodTwo_not_isC1Trivial`, `hopfTorsorFunctor_algClosure_rat_zmodTwo_not_isSpecial`, `exists_not_isSepClosedTrivial`, `exists_admitsStructureReduction`, `exists_not_admitsStructureReduction`.

**Sources**: [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Reichstein 2000](https://doi.org/10.1007/bf01679716), *On the notion of essential dimension for algebraic groups*; [Berhuy & Favi 2003](https://doi.org/10.4171/dm/145), *Essential dimension: A functorial point of view (after A. Merkurjev)*; [Merkurjev 2013](https://doi.org/10.1007/s00031-013-9216-y), *Essential dimension: a survey*; [Reichstein & Youssin 2000](https://doi.org/10.4153/cjm-2000-043-5), *Essential Dimensions of Algebraic Groups and a Resolution Theorem for G-Varieties*; [Lang 1952](https://doi.org/10.2307/1969785), *On Quasi Algebraic Closure*


