# Dyer Lashof

Area `PaperLib.AlgebraicTopology.DyerLashof` of DeepMind's PaperLib: 10 modules, 474 public theorems, 176 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AllowableBasis` | 112 | May's Dyer–Lashof Algebra, Rewriting Termination, and Strictly Allowable Basis |
| `BullettMacdonald` | 55 | Bullett–Macdonald Symmetry, Multivariate Steenrod Adem Relations, and Serre Triangularity |
| `Defs` | 114 | Allowable Multi-Indices, Kudo–Araki–May Coefficients, and Graded Dyer–Lashof Algebras |
| `InfiniteLoopSpace` | 6 | Reduced Suspension, Pointed Spheres, and the Infinite Loop Space $QS^0$ |
| `KahnPriddy` | 9 | Lucas Complement Congruence and Kudo–Araki Structure on the Kahn–Priddy Transfer Model |
| `KroneckerSteenrod` | 48 | Mod-$2$ Steenrod Algebra $\mathcal{A}$, Mod-$2$ Singular Homology, and Kronecker Duality |
| `MadsenPrimitive` | 30 | Nonnegative-Excess Kudo–Araki Subalgebras and Madsen's Skew-Primitives |
| `MayHopf` | 29 | Allowable Basis Theorem and May's Length-Graded Dyer–Lashof Bialgebra |
| `Nishida` | 44 | Nishida Algebras, Projective Transfer Modules, and Kochman's $\mathrm{SO}$ Homology Model |
| `UnstableAlgebra` | 27 | Kochman's Kudo–Araki Algebra and May's Free Unstable Dyer–Lashof Algebra $\mathbb{P}_0$ |

### May's Dyer–Lashof Algebra, Rewriting Termination, and Strictly Allowable Basis

`PaperLib.AlgebraicTopology.DyerLashof.AllowableBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/AllowableBasis.lean) · 112 public theorems · 29 definitions · 1,132 lines

Following May, this module constructs the untruncated Kudo–Araki quotient algebra $\mathcal{R}_{\mathrm{KA}}$ (`AlgebraicTopology.KudoArakiQuot`) and May's Dyer–Lashof algebra $\mathcal{R}$ (`AlgebraicTopology.DyerLashofAlgebra`) over $\mathbb{Z}/2\mathbb{Z}$, proves rewriting termination and allowable spanning via the word-moment functional, identifies the negative-excess subspace as a two-sided ideal with $\mathcal{R}_{\mathrm{KA}} / V_{< 0} \cong \mathcal{R}$, establishes universal lifts to endomorphism algebras of Kudo–Araki modules and unstable graded Kudo–Araki Dyer–Lashof algebras, and proves the doubling-prefix bijection.

**Main declarations**

- `wordMoment`, `wordMoment_eq_sum_fin`, `freeDLGen`, `freeDLWord`, `KudoArakiRel`, `DyerLashofRel`, `KudoArakiQuot`, `DyerLashofAlgebra`, `kudoArakiToMayAlgHom`, `AllowableBasisIndex`, `instNontrivialAllowableBasisIndex`, `StrictlyAllowableGen`, `instNontrivialStrictlyAllowableGen`, `rewriteAllowableFinsupp`, `negExcessSubmodule`, `negExcessIdeal`, `kudoArakiQuotNegExcessAlgEquiv`, `kudoArakiQuotLiftEnd`, `dlHomogeneousSup`, `mayLiftHomogeneousEnd`, `peelDoubling`, `doublingEquiv` (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, close match* — Moment-decreasing Adem rewriting termination, excess preservation, and unique doubling-prefix decomposition I = D_k(|J|) ++ J of allowable multi-indices. (4 declarations; Dyer & Lashof 1962; Cohen, Lada & May 1976; Curtis 1975)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Araki & Kudo 1956](https://doi.org/10.2206/kyushumfs.10.85), *Topology of Hn-spaces and H-squaring operations*; [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*; [Curtis 1975](https://doi.org/10.1215/ijm/1256050812), *The Dyer-Lashof algebra and the Λ-algebra*


### Bullett–Macdonald Symmetry, Multivariate Steenrod Adem Relations, and Serre Triangularity

`PaperLib.AlgebraicTopology.DyerLashof.BullettMacdonald` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/BullettMacdonald.lean) · 55 public theorems · 14 definitions · 1,052 lines

Bullett–Macdonald polynomial symmetry over $\mathbb{Z}/2\mathbb{Z}$, numerical and multivariate polynomial Steenrod Adem relations, and Serre's dyadic-monomial triangularity and linear independence for Cartan–Serre $2$-admissible chains of Steenrod squares.

**Main declarations**

- `bullettMacdonaldPoly`, `bullettMacdonaldPoly_swap`, `choose_two_pow_sub_one_sub_zmod_two`, `choose_two_pow_add_zmod_two`: Bullett–Macdonald polynomial $F_{m, N}(s, t)$, swap symmetry, and mod-$2$ Lucas congruences.
- `mvTotalSteenrodSq`, `mvSteenrodSq`, `mvSteenrodWord`, `mvSteenrodSq_adem`, `mvSteenrodSq_comp_adem`, `mvSteenrodWord_adem`, `choose_mul_choose_eq_sum_ademCoeff`, `mvSteenrodSq_sub_eq_sum_kudoArakiCoeff`: multivariate Steenrod squares, Adem relations, numerical Adem identity, and dyadic-shift Kudo–Araki bridge.
- `AdmissibleChainWord`, `serreAlpha`, `serreBlockOffset`, `serreBlock`, `serreExponent`, `mvFundamentalProd`, `coeff_serreExponent_mvSteenrodWord_self`, `reverse_lex_of_coeff_serreExponent_ne_zero`, `linearIndependent_mvSteenrodWord_fin`, `linearIndependent_mvSteenrodWord`: Serre block invariants, triangularity, and linear independence (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Cartan formula on polynomial rings, Bullett–Macdonald polynomial derivation of the Adem relations, and Serre's reverse-lexicographic triangularity proving linear independence of admissible Steenrod monomials. (4 declarations; Bullett & Macdonald 1982; Adem 1952; Serre 1953)

**Sources**: [Mosher & Tangora 2008](https://openalex.org/W1607948671), *Cohomology Operations and Applications in Homotopy Theory*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; Hatcher 2002, *Algebraic topology*; [Bullett & Macdonald 1982](https://doi.org/10.1016/0040-9383(82)90015-5), *On the adem relations*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*


### Allowable Multi-Indices, Kudo–Araki–May Coefficients, and Graded Dyer–Lashof Algebras

`PaperLib.AlgebraicTopology.DyerLashof.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/Defs.lean) · 114 public theorems · 24 definitions · 1,038 lines

Allowable multi-indices, homological excess invariants, mod-$2$ Kudo–Araki–May Adem binomial coefficients, and graded algebraic interfaces for unstable Dyer–Lashof algebras and Kudo–Araki modules over $\mathbb{Z}/2\mathbb{Z}$, extending `SteenrodAlgebra.Defs` and `CharacteristicClass.DyerLashof`.

**Main declarations**

- `IsAllowableStep`, `IsAllowableMultiIndex`, `allowableExcess`, `natAllowableExcess`, `HasAllowableExcessGe`, `HasAllowableExcessGt`, `dyadicShiftWord`, `kudoArakiCoeff`, `doublingPrefix`, `dyerLashofWord`, `DyerLashofGrading`, `IsUnstableDyerLashofAlgebra`, `KudoArakiOps`, `IsKudoArakiModule`, `IsKudoArakiAlgebra` (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Iterated top-operation squaring Q^{D_k(n)}(x) = x^{2^k}, equivalence between Kudo–Araki and Dyer–Lashof module/algebra axiomatizations, and the Frobenius model of an unstable Dyer–Lashof algebra. (4 declarations; Araki & Kudo 1956; Dyer & Lashof 1962; Cohen, Lada & May 1976)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Araki & Kudo 1956](https://doi.org/10.2206/kyushumfs.10.85), *Topology of Hn-spaces and H-squaring operations*; [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*


### Reduced Suspension, Pointed Spheres, and the Infinite Loop Space $QS^0$

`PaperLib.AlgebraicTopology.DyerLashof.InfiniteLoopSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/InfiniteLoopSpace.lean) · 6 public theorems · 22 definitions · 612 lines

Constructs the forgetful functor $U \colon \mathsf{Top}_* \to \mathsf{Top}$, the reduced suspension $\Sigma X$ of a pointed topological space $X$ with its loop-space adjunction curry, the pointed Euclidean spheres $(S^n, e_n)$ and their explicit reduced suspension homeomorphisms $\Sigma(S^n, e_n) \xrightarrow{\sim} S^{n+1}$, the topological sphere sequential spectrum $\mathbb{S} = ((S^n, e_n), \tilde{\sigma}_n)_{n \ge 0}$, the zero-th infinite loop space $\Omega^\infty E = \mathrm{colim}_{n \in \mathbb{N}}\, U(\Omega^n E_n)$ of any topological sequential spectrum $E$, and $QS^0 = \Omega^\infty \mathbb{S} = \mathrm{colim}_{n \in \mathbb{N}}\, \Omega^n S^n$ with its canonical stage maps and distinguished component points $[0]_{\mathrm{pt}}$ and $[1]_{\mathrm{pt}}$.

**Main declarations**

- `TauCeti.BasedTopologicalSpace.forgetToTopCat`, `TauCeti.BasedTopologicalSpace.IsCollapsed`, `TauCeti.BasedTopologicalSpace.reducedSuspensionSetoid`, `TauCeti.BasedTopologicalSpace.ReducedSuspension`, `TauCeti.BasedTopologicalSpace.ReducedSuspension.mk`, `TauCeti.BasedTopologicalSpace.ReducedSuspension.desc`, `TauCeti.BasedTopologicalSpace.ReducedSuspension.curry`: forgetful functor, reduced suspension, and loop-suspension curry.
- `TauCeti.BasedTopologicalSpace.pointedSphere`, `TauCeti.BasedTopologicalSpace.spherePinchMap`, `TauCeti.BasedTopologicalSpace.sphereReducedSuspensionPinch`, `TauCeti.BasedTopologicalSpace.sphereReducedSuspensionHomeomorph`, `TauCeti.BasedTopologicalSpace.sphereAdjointStructureMap`: pointed Euclidean spheres, explicit reduced suspension homeomorphism $\Sigma S^n \simeq_{\mathrm{top}} S^{n+1}$, and adjoint bonding maps.
- `TauCeti.TopSequentialSpectrum.zeroSpaceDiagram`, `TauCeti.TopSequentialSpectrum.omegaInfty`, `TauCeti.TopSequentialSpectrum.omegaInftyStage`, `AlgebraicTopology.sphereSequentialSpectrum`, `AlgebraicTopology.QSZero`, `AlgebraicTopology.qsZeroStage`, `AlgebraicTopology.qsZeroPointZero`, `AlgebraicTopology.qsZeroPointOne`: sequential zero-th infinite loop space $\Omega^\infty E$ and $QS^0 = \mathrm{colim}_n\, \Omega^n S^n$.

**Literature-linked results**

- *theorem, close match* — Loop-suspension adjunction evaluation for ΣX, basepoint preservation of ΣS^n ≅ S^{n+1}, and realization of QS^0 as Ω^∞ of the topological sphere spectrum. (3 declarations; May 1972; Adams 1978)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; Hatcher 2002, *Algebraic topology*


### Lucas Complement Congruence and Kudo–Araki Structure on the Kahn–Priddy Transfer Model

`PaperLib.AlgebraicTopology.DyerLashof.KahnPriddy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/KahnPriddy.lean) · 9 public theorems · 0 definitions · 233 lines

Mod-$2$ Lucas complement binomial congruence $\binom{2^L - 1 - v}{2^L - u} \equiv \binom{u - 1}{v} \pmod 2$, the numerical Kudo–Araki–May Adem binomial identity deduced by dyadic shift from the Steenrod Adem identity, and the `IsKudoArakiModule` structure on the Kahn–Priddy projective suspension model $(\mathbb{N} \to_0 \mathbb{Z}/2\mathbb{Z}, Q_{\mathrm{KP}}^\bullet)$.

**Main declarations**

- `choose_two_pow_sub_one_sub_eq_choose_sub_one_zmod_two`: mod-$2$ Lucas complement congruence.
- `choose_sub_one_mul_choose_eq_sum_kudoArakiCoeff`: numerical Kudo–Araki–May Adem binomial convolution over $\mathbb{Z}/2\mathbb{Z}$.
- `kahnPriddyQ_zero`, `kahnPriddyQ_single_one_of_one_le`, `kahnPriddyQ_adem`, `kahnPriddyOps_kudoArakiQ`, `isKudoArakiModule_kahnPriddy`, `kahnPriddyQ_four_one_single_zero`, `kahnPriddyQ_four_one_single_zero_ne_zero` (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Lucas–Vandermonde mod-2 binomial identity and verification of the Kudo–Araki Adem relations for the Dyer–Lashof operations Q^s(e_i) = binom(s - 1, i) e_{i + s} on H̃_*(ℝP^∞; 𝔽_2). (4 declarations; Kahn & Priddy 1972; Priddy 1975; Cohen, Lada & May 1976)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Kahn & Priddy 1972](https://doi.org/10.1090/s0002-9904-1972-13076-3), *Applications of the transfer to stable homotopy theory*; [Priddy 1975](https://doi.org/10.1093/qmath/26.1.179), *Dyer-Lashof operations for the classifying spaces of certain matrix groups*


### Mod-$2$ Steenrod Algebra $\mathcal{A}$, Mod-$2$ Singular Homology, and Kronecker Duality

`PaperLib.AlgebraicTopology.DyerLashof.KroneckerSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/KroneckerSteenrod.lean) · 48 public theorems · 27 definitions · 1,085 lines

Constructs the mod-$2$ Steenrod algebra $\mathcal{A}$ via its Adem quotient presentation on `FreeAlgebra (ZMod 2) ℕ` together with its augmentation ideal $\overline{\mathcal{A}}$ and right $\mathcal{A}$-module representation on modules with opposite-Adem downward Steenrod operations, equips topological spaces $X \in \mathsf{Top}$ with externally graded mod-$2$ singular homology $H_*(X; \mathbb{Z}/2\mathbb{Z}) = \bigoplus_n H_n(X; \mathbb{Z}/2\mathbb{Z})$ and the universal coefficient Kronecker pairing $\langle -, - \rangle_{X, n}$, proves Kronecker point-separation, uniqueness and dual Steenrod properties of Kronecker-dual downward operations, transfer of graded Adem relations to `SatisfiesOppositeAdemRelations`, and the standard Lean axioms one-point base case and $P_0 = 0$ sharpness counterexample.

**Main declarations**

- **Mod-$2$ Steenrod algebra $\mathcal{A}$ (`namespace AlgebraicTopology`)**:
- `ModTwoSteenrodRel`, `ModTwoSteenrodAlgebra`, `steenrodSqGen`, `satisfiesAdemRelations_steenrodSqGen`, `modTwoSteenrodLift`, `steenrodSqGen_one_mul_two_ne`, `steenrodAugmentation`, `steenrodAugmentationIdeal`, `modTwoSteenrodRightEndHom`, `modTwoSteenrodRightModule`, `IsModTwoSteenrodAnnihilated`, `isModTwoSteenrodAnnihilated_iff_isSteenrodAnnihilated`.
- **Mod-$2$ singular homology and Kronecker Steenrod duality (`namespace TopCat`)**:
- `modTwoHomologyObj`, `modTwoHomology`, `ModTwoHomology`, `modTwoHomologyPiece`, `modTwoHomologyPieceEquiv`, `modTwoHomologyMap`, `modTwoPointClass`, `modTwoGradedSqModule`, `AlgebraicTopology.qsZeroClassZero`, `AlgebraicTopology.qsZeroClassOne`, `modTwoKroneckerEquiv`, `modTwoKronecker`, `modTwoTotalKronecker`, `eq_of_forall_modTwoKronecker_eq`, `IsKroneckerDualSteenrod`, `IsKroneckerDualSteenrod.eq_of_isKroneckerDualSteenrod`, `IsKroneckerDualSteenrod.isDualSteenrodModule`, `IsKroneckerDualSteenrod.steenrodP_mem_piece_zero_eq_zero`, `IsKroneckerDualSteenrod.steenrodP_eq_zero_of_two_mul_gt`, `IsKroneckerDualSteenrod.satisfiesOppositeAdemRelations`.
- **One-point base case and sharpness counterexample (`namespace TopCat`) (under standard Lean axioms)**:
- `nontrivial_modTwoHomology_of_unique`, `subsingleton_modTwoHomology_of_unique_of_pos`, `punitModTwoSteenrodSquares`, `isSteenrodAlgebra_punitModTwoSteenrodSquares`, `satisfiesGradedAdem_punitModTwoSteenrodSquares`, `punitModTwoDualSteenrodOps`, `isKroneckerDualSteenrod_punit`, `not_isKroneckerDualSteenrod_zeroDualSteenrodOps_punit`.

**Literature-linked results**

- *theorem, exact match* — Opposite Adem relations for the Kronecker-transpose homology operations ⟨Sq^r α, x⟩ = ⟨α, Sq_*^r x⟩ making mod-2 homology a right A_2-module. (4 declarations; Adem 1952; Steenrod & Epstein 1962; Nishida 1968)

**Sources**: [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Mosher & Tangora 2008](https://openalex.org/W1607948671), *Cohomology Operations and Applications in Homotopy Theory*; [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Nishida 1968](https://doi.org/10.3792/pja/1195521291), *Cohomology operations in iterated loop spaces*


### Nonnegative-Excess Kudo–Araki Subalgebras and Madsen's Skew-Primitives

`PaperLib.AlgebraicTopology.DyerLashof.MadsenPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/MadsenPrimitive.lean) · 30 public theorems · 9 definitions · 549 lines

Flags: 1 formalization caveat

Following May and Madsen, this module proves that in any commutative Dyer–Lashof algebra over $\mathbb{Z}/2\mathbb{Z}$, the subset of elements satisfying nonnegative excess vanishing ($a < b$) and Kudo–Araki Adem relations ($r > 2 s$) forms a $\mathbb{Z}/2\mathbb{Z}$-subalgebra, deduces an algebra-generator criterion for unstable graded Kudo–Araki Dyer–Lashof algebras, and constructs the group-like powers $G_k = (Q^0)^k \in \mathcal{R}[k]$ together with Madsen's linearly independent family of $k$ $(G_k, G_k)$-skew-primitive elements $Q^{M_{k, j}} \in \mathcal{R}[k]$.

**Main declarations**

- `kudoArakiExcessSubalgebra`, `mem_kudoArakiExcessSubalgebra_iff`, `isKudoArakiAlgebra_of_adjoin_eq_top`: multiplicative closure of nonnegative excess vanishing and Kudo–Araki Adem relations, and algebra-generation criterion for `IsKudoArakiAlgebra`.
- `zeroAllowableBasisIndex`, `mayGroupLike`, `mayGroupLike_eq_mayWord_replicate`, `mayGroupLike_mem_mayLengthSubcoalgebra`, `comul_mayGroupLike`, `counit_mayGroupLike`, `isGroupLikeElem_mayGroupLike`: group-like powers $G_k = (Q^0)^k \in \mathcal{R}[k]$.
- `madsenCoreWord`, `madsenPrimitiveWord`, `madsenPrimitiveIndex`, `mayMadsenPrimitive`, `length_madsenPrimitiveIndex`, `multiIndexDegree_madsenPrimitiveIndex`, `mayMadsenPrimitive_mem_mayLengthSubcoalgebra`, `comul_mayMadsenPrimitive`, `counit_mayMadsenPrimitive`, `isSkewPrimitiveElem_mayMadsenPrimitive`, `linearIndependent_mayMadsenPrimitive`, `mayMadsenPrimitive_ne_zero`: Madsen's $k$ linearly independent non-vanishing $(G_k, G_k)$-skew-primitive elements in $\mathcal{R}[k]$ (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Skew-primitivity Δ(Q^{M_{k,j}}) = Q^{M_{k,j}} ⊗ Q_0^k + Q_0^k ⊗ Q^{M_{k,j}} and 𝔽_2-linear independence of Madsen's primitive elements in R[k]. (4 declarations; Madsen 1975; Curtis 1975)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Madsen 1975](https://openalex.org/W7007845045), *On the action of the Dyer-Lashof algebra in H_*(G)*; [Curtis 1975](https://doi.org/10.1215/ijm/1256050812), *The Dyer-Lashof algebra and the Λ-algebra*


### Allowable Basis Theorem and May's Length-Graded Dyer–Lashof Bialgebra

`PaperLib.AlgebraicTopology.DyerLashof.MayHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/MayHopf.lean) · 29 public theorems · 18 definitions · 1,084 lines

Following Priddy and May, this module establishes the allowable monomial basis theorems for the untruncated Kudo–Araki algebra $\mathcal{R}_{\mathrm{KA}}$ and May's Dyer–Lashof algebra $\mathcal{R}$, and constructs the cocommutative length-graded $\mathbb{Z}/2\mathbb{Z}$-bialgebra structure $\mathcal{R} = \bigoplus_{k \ge 0} \mathcal{R}[k]$ via Cartan comultiplication.

**Main declarations**

- `AllowableWord`, `kudoArakiQuotBasis`, `kudoArakiQuotLinearEquivFinsupp`, `linearIndependent_mayWord_allowableBasisIndex`, `mayAlgebraBasis`, `mayAlgebraLinearEquivFinsupp`: allowable monomial bases and finitely-supported coordinate equivalences for $\mathcal{R}_{\mathrm{KA}}$ and $\mathcal{R}$.
- `mayCounitAlgHom`, `mayComulAlgHom`, `instBialgebraDyerLashofAlgebra`, `instIsCocommDyerLashofAlgebra`, `mayLengthSubmodule`, `mayLengthSubcoalgebra`, `isInternal_mayLengthSubmodule`: cocommutative bialgebra structure and internal subcoalgebra decomposition $\mathcal{R} = \bigoplus_{k \ge 0} \mathcal{R}[k]$ (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Linear independence of allowable monomials Q^I in R, well-definedness of the cocommutative bialgebra structure under Adem and excess relations, and internal direct-sum decomposition R = ⨁_{k ≥ 0} R[k]. (4 declarations; Dyer & Lashof 1962; Cohen, Lada & May 1976; Curtis 1975)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*; [Curtis 1975](https://doi.org/10.1215/ijm/1256050812), *The Dyer-Lashof algebra and the Λ-algebra*


### Nishida Algebras, Projective Transfer Modules, and Kochman's $\mathrm{SO}$ Homology Model

`PaperLib.AlgebraicTopology.DyerLashof.Nishida` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/Nishida.lean) · 44 public theorems · 25 definitions · 1,103 lines

Nishida modules, Cartan dual Steenrod and Nishida algebras over $\mathbb{Z}/2\mathbb{Z}$, mod-$2$ Vandermonde convolution and Cartan stability, the Kahn–Priddy transfer module on $\mathbb{N} \to_0 \mathbb{Z}/2\mathbb{Z}$, and Kochman's exterior model $\Lambda_{\mathrm{SO}}$.

**Main declarations**

- `IsNishidaModule`, `IsCartanDualSteenrodAlgebra`, `IsNishidaAlgebra`, `nishidaSubalgebra`, `modTwoGenChoose_add_right`, `sum_modTwoGenChoose_mul_eq`, `isNishidaAlgebra_of_adjoin_eq_top`, `kahnPriddyQ`, `kahnPriddyOps`, `posProjectiveSubmodule`, `isNishidaModule_kahnPriddy`, `KochmanSO`, `kochmanLinearEquiv`, `kochmanBasis`, `kochmanGen`, `kochmanWeight`

**Literature-linked results**

- *theorem, exact match* — Algebra generation criterion for the Nishida relations via the Cartan formula, verification of the Nishida relations on H̃_*(ℝP^∞; 𝔽_2), and Kochman's formulas for Sq_*^r and Q^s on H_*(SO; 𝔽_2). (4 declarations; Nishida 1968; Kochman 1973; Priddy 1975; Cohen, Lada & May 1976)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Nishida 1968](https://doi.org/10.3792/pja/1195521291), *Cohomology operations in iterated loop spaces*; [Kochman 1973](https://doi.org/10.1090/s0002-9947-1973-0331386-2), *Homology of the classical groups over the Dyer-Lashof algebra*; [Priddy 1975](https://doi.org/10.1093/qmath/26.1.179), *Dyer-Lashof operations for the classifying spaces of certain matrix groups*


### Kochman's Kudo–Araki Algebra and May's Free Unstable Dyer–Lashof Algebra $\mathbb{P}_0$

`PaperLib.AlgebraicTopology.DyerLashof.UnstableAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DyerLashof/UnstableAlgebra.lean) · 27 public theorems · 8 definitions · 537 lines

Completes the Kudo–Araki Dyer–Lashof algebra structure on Kochman's exterior homology model $\Lambda_{\mathrm{SO}} = H_*(\mathrm{SO}; \mathbb{F}_2)$ and constructs May's free unstable graded Kudo–Araki Dyer–Lashof algebra $\mathbb{P}_0 = \mathbb{F}_2[X_J \mid J \in \mathcal{G}_0]$ generated by a single degree-$0$ basepoint variable $X_{[]}$, together with the injective $\mathcal{R}$-intertwining linear transport $\Psi \colon \mathcal{R} \to \mathbb{P}_0$.

**Main declarations**

- `dyerLashof_kochmanGen_of_one_le`, `KochmanSO.instIsKudoArakiAlgebra`, `dyerLashof_eight_three_kochmanGen_two`, `dyerLashof_eight_three_kochmanGen_two_ne_zero`: Kudo–Araki Dyer–Lashof algebra instance and non-vanishing Adem witness on `KochmanSO`.
- `MayFreeUnstableAlgebra`, `mayFreeGen`, `mayFreeBasepointIndex`, `mayFreeBasepoint`, `mayFreeWeight`, `mayToFreeUnstableLinear`, `mayToFreeUnstableLinear_injective`, `mayFreeGenQ`: polynomial carrier $\mathbb{P}_0$, strictly allowable generators, and linear transport from May's Dyer–Lashof algebra $\mathcal{R}$.
- `instDyerLashofOpsMayFreeUnstableAlgebra`, `instDyerLashofGradingMayFreeUnstableAlgebra`, `instIsUnstableDyerLashofAlgebraMayFreeUnstableAlgebra`, `mayToFreeUnstableLinear_mayQ_mul`, `mayToFreeUnstableLinear_mayWord_mul`, `dyerLashofWord_mayFreeBasepoint`, `dyerLashofWord_doublingEquiv_mayFreeBasepoint`, `instIsKudoArakiAlgebraMayFreeUnstableAlgebra` (in `namespace AlgebraicTopology`).

**Literature-linked results**

- *theorem, exact match* — Injectivity of R → MayFreeUnstableAlgebra sending Q^{D_k(|J|) ++ J} ↦ x_J^{2^k}, evaluation Q^J(x_∅) = x_J for positive-excess allowable words, and nontriviality of iterated Dyer–Lashof operations on H_*(SO; 𝔽_2). (4 declarations; Cohen, Lada & May 1976; Kochman 1973)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*; [Kochman 1973](https://doi.org/10.1090/s0002-9947-1973-0331386-2), *Homology of the classical groups over the Dyer-Lashof algebra*


