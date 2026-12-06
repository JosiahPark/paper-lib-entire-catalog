# Coxeter — TriangleShortWords – Universal

Area `PaperLib.GroupTheory.Coxeter` of DeepMind's PaperLib: 87 modules, 3,957 public theorems, 806 definitions. This file is part 2 of 2 (6 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TriangleShortWords` | 4 | Short Alternating Words in `(2, k, g)` Triangle Groups |
| `TwistedBruhat` | 108 | The $J$-Twisted Bruhat Order on a Coxeter Group |
| `TwistedConjugacy` | 80 | Twisted Support, Elliptic Elements, Geck–Pfeiffer Reduction, and Straight Elements |
| `TwoColorQuantum` | 118 | Two-Colored Quantum Numbers, Twisted Variables, and Quantum Binomials |
| `TwoDimArtin` | 26 | Acylindrical Hyperbolicity of Two-Dimensional Artin–Tits Groups |
| `Universal` | 60 | Universal Coxeter Systems |

### Short Alternating Words in `(2, k, g)` Triangle Groups

`PaperLib.GroupTheory.Coxeter.TriangleShortWords` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TriangleShortWords.lean) · 4 public theorems · 15 definitions · 1,200 lines

This module classifies short alternating words `x * y ^ a₀ * x * y ^ a₁ * ⋯ * x * y ^ a_{L - 1} = 1` of length `1 ≤ L ≤ g` with `1 ≤ aᵢ < k` in `Δ(2, k, g)` for `k ≥ 3` and `g ≥ 6`: necessarily `L = g` and either all `aᵢ = 1` or all `aᵢ = k - 1`, corresponding to the two facial `g`-cycles sharing the base edge.

**Main results**

- `PaperLib.TriangleGroup.short_alternating_word_eq_one_iff`: classifies trivial alternating words of length `1 ≤ L ≤ g` with `1 ≤ aᵢ < k` in `Δ(2, k, g)` (`k ≥ 3`, `g ≥ 6`).
- `PaperLib.TriangleGroup.x_mul_y_pow_ne_one`: `x * y ^ a ≠ 1` in `Δ(2, k, g)` (`k ≥ 3`, `g ≥ 6`).
- `PaperLib.TriangleGroup.facial_word_one_prod`: `(x * y ^ 1) ^ g = 1` as a `List.ofFn` product.
- `PaperLib.TriangleGroup.facial_word_pred_prod`: `(x * y ^ (k - 1)) ^ g = 1` for `1 ≤ k`.

**Literature-linked results**

- *theorem, close match* — Classifies trivial alternating words of length at most g in Δ(2, k, g) (k ≥ 3, g ≥ 6) as the two facial g-cycles (xy)^g = 1 and (xy^{k-1})^g = 1. (3 declarations; Coxeter & Moser 1980)

**Sources**: [Coxeter & Moser 1980](https://doi.org/10.1007/978-3-662-21943-0), *Generators and Relations for Discrete Groups*; [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*


### The $J$-Twisted Bruhat Order on a Coxeter Group

`PaperLib.GroupTheory.Coxeter.TwistedBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TwistedBruhat.lean) · 108 public theorems · 16 definitions · 1,456 lines

Let `cs : CoxeterSystem M W` be an arbitrary (possibly infinite) Coxeter system on a group `W` with simple reflections indexed by `B`, and let `J : Set B` be a subset of simple indices. Every `w : W` factors uniquely along `W_J = cs.parabolic J` as `w = w_J * ʲw`, where `w_J = cs.leftParabolicPart J w ∈ W_J` and `ʲw = cs.minimalRightCosetRep J w` has no left descent in `J`, with additive lengths `ℓ(w) = ℓ(w_J) + ℓ(ʲw)`.

**Main declarations**

- `CoxeterSystem.minimalRightCosetRep`, `CoxeterSystem.leftParabolicPart`, `CoxeterSystem.parabolicSystem_bruhatLE_iff`: left parabolic factorization `w = w_J * ʲw`, nested compatibility for `I ⊆ K`, right-coset Deodhar lemma, and parabolic Bruhat restriction.
- `CoxeterSystem.bruhatLE_demazureMul_iff`, `CoxeterSystem.exists_bruhatLE_demazureMul_of_bruhatLE_mul`: Bruhat product characterization of $0$-Hecke multiplication and right-multiplication Demazure transfer.
- `CoxeterSystem.twistedLength`, `CoxeterSystem.TwistedBruhatLE`, `CoxeterSystem.TwistedBruhatLT`, `CoxeterSystem.twistedBruhatPartialOrder`, `CoxeterSystem.twistedBruhatOrderIsoOfFiniteParabolic`: partial order axioms, strict length monotonicity, boundary cases (`J = ∅`, `J = Set.univ`), coset characterizations, and the finite-parabolic order isomorphism `w ↦ w₀^J * w`.
- `CoxeterSystem.twistedBruhatInterval`, `CoxeterSystem.finite_twistedBruhatInterval`, `CoxeterSystem.IsTwistedRightDescent`, `CoxeterSystem.TwistedBruhatCovBy`, `CoxeterSystem.TwistedBruhatChain`, `CoxeterSystem.exists_twistedBruhatChain`: unconditional local finiteness, left/right lifting properties, Dyer's chain property, and gradedness.
- `CoxeterSystem.TwistedBruhatPoset`, `CoxeterSystem.TwistedBruhatIntervalPoset`: bundled locally finite posets `(W, ≤_J)` and `ʲQ = {(v, w) | v ≤_J w}` with graded covers on `ʲQ` and `WithBot (ʲQ)`, plus concrete `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Proves finiteness of closed J-twisted Bruhat intervals for finite W_J and characterizes covering relations by single-step twisted rank difference. (2 declarations; Dyer 1993; Dyer 1993)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Dyer 1993](https://doi.org/10.1007/bf01231299), *The nil Hecke ring and Deodhar's conjecture on Bruhat intervals*; [Dyer 1993](https://openalex.org/W2496965601), *Hecke algebras and shellings of Bruhat intervals*


### Twisted Support, Elliptic Elements, Geck–Pfeiffer Reduction, and Straight Elements

`PaperLib.GroupTheory.Coxeter.TwistedConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TwistedConjugacy.lean) · 80 public theorems · 14 definitions · 1,326 lines

Let `cs : CoxeterSystem M W` be an arbitrary Coxeter system on `(W, B)` and let `θ : Equiv.Perm B` be a permutation of `B` (often a diagram automorphism `hθ : M.IsDiagramAutomorphism θ`). This module develops the twisted-conjugacy and Geck–Pfeiffer reduction infrastructure for `W` and for the extended Coxeter semidirect product `W ⋊[diagramAutHom cs α hα] Ω`:

1. **Twisted parabolic support and twisted elliptic elements**: `cs.twistedSupport θ w := ⋃ n : ℤ, ⇑(θ ^ n) '' cs.support w` is the smallest `θ`-stable subset `J : Set B` with `w ∈ cs.parabolic J`, and `cs.IsTwistedElliptic θ w` holds if and only if `cs.twistedSupport θ w = Set.univ`.
2. **Twisted conjugacy and minimal-length representatives**: `cs.TwistedConj hθ w w'` (`w' = x * w * (cs.diagramAut hθ x)⁻¹`) is an equivalence relation, and every `θ`-twisted conjugacy class admits a minimal-length element `cs.IsMinTwistedConj hθ w'`.
3. **Simple conjugation trichotomy and strong Bruhat drop**: for all `i, j : B` and `w : W`, `cs.length (cs.simple i * w * cs.simple j)` equals `cs.length w + 2`, `cs.length w`, or `cs.length w - 2`; in the drop case `cs.length (cs.simple i * w * cs.simple j) + 2 = cs.length w`, both `cs.simple i * w` and `w * cs.simple j` drop length by `1`, and `cs.BruhatLT (cs.simple i * w * cs.simple j) w` is equivalent to `cs.length (cs.simple i * w * cs.simple j) + 2 = cs.length w`.
4. **Geck–Pfeiffer reduction and induction**: defines `cs.TwistedStep θ`, `cs.TwistedReduces θ`, `cs.TwistedCyclicStep θ`, and `cs.TwistedCyclicShift θ`, characterizes `TwistedCyclicShift` via length preservation and mutual reachability, establishes the step-before-drop lemma, and proves the Geck–Pfeiffer inductive eliminator `cs.twistedReduces_induction`.
5. **Extended Coxeter semidirect products and straight elements**: lifts strict Bruhat order (`ExtendedBruhatLT`), Geck–Pfeiffer reduction (`ExtendedSimpleStep`, `ExtendedReduces`, `ExtendedCyclicShift`), and `extendedReduces_induction` to `W ⋊[diagramAutHom cs α hα] Ω`, defines `IsExtendedStraight` (`ℓ(w ^ n) = n * ℓ(w)`), and proves that every straight element has minimal length in its conjugacy class (`IsExtendedStraight.length_le_conj`) and that straightness propagates to conjugates of at most the same length (`IsExtendedStraight.conj_of_length_le`).
6. **Concrete `[Nontrivial]` witnesses**: on `TauCeti.permCoxeterSystem 3` (`S₃`), exhibits elliptic vs. non-elliptic elements, a nontrivial `TwistedCyclicShift`, and a strict `+ 2` length drop; on `CoxeterMatrix.infiniteDihedral`, exhibits nontrivial positive-length straight elements (both in `W` and with nontrivial `Ω`-component) alongside a non-straight element.

**Main declarations**

- `CoxeterSystem.twistedSupport`, `CoxeterSystem.IsTwistedElliptic`, `CoxeterSystem.mem_parabolic_iff_twistedSupport_subset`, `CoxeterSystem.isTwistedElliptic_iff_twistedSupport_eq_univ`: twisted support and twisted elliptic elements.
- `CoxeterSystem.TwistedConj`, `CoxeterSystem.equivalence_twistedConj`, `CoxeterSystem.IsMinTwistedConj`, `CoxeterSystem.exists_isMinTwistedConj`: twisted conjugacy and existence of minimal-length twisted conjugates.
- `CoxeterSystem.length_simple_mul_mul_simple_trichotomy`, `CoxeterSystem.bruhatLT_simple_mul_mul_simple_iff`: simple-conjugation length trichotomy and strong Bruhat drop equivalence.
- `CoxeterSystem.TwistedStep`, `CoxeterSystem.TwistedReduces`, `CoxeterSystem.TwistedCyclicStep`, `CoxeterSystem.TwistedCyclicShift`, `CoxeterSystem.twistedCyclicShift_iff_twistedReduces_and_length_eq`, `CoxeterSystem.exists_twistedCyclicShift_length_add_two_of_length_lt`, `CoxeterSystem.twistedReduces_induction`: Geck–Pfeiffer reduction and induction.
- `AlgebraicGeometry.Parahoric.ExtendedBruhatLT`, `AlgebraicGeometry.Parahoric.ExtendedSimpleStep`, `AlgebraicGeometry.Parahoric.ExtendedReduces`, `AlgebraicGeometry.Parahoric.ExtendedCyclicStep`, `AlgebraicGeometry.Parahoric.ExtendedCyclicShift`, `AlgebraicGeometry.Parahoric.extendedBruhatLT_inl_simple_conj_iff`, `AlgebraicGeometry.Parahoric.extendedCyclicShift_iff_extendedReduces_and_length_eq`, `AlgebraicGeometry.Parahoric.extendedReduces_induction`: extended Geck–Pfeiffer theory.
- `AlgebraicGeometry.Parahoric.IsExtendedStraight`, `AlgebraicGeometry.Parahoric.extendedLength_pow_le`, `AlgebraicGeometry.Parahoric.IsExtendedStraight.length_le_conj`, `AlgebraicGeometry.Parahoric.IsExtendedStraight.conj_of_length_le`, `AlgebraicGeometry.Parahoric.IsExtendedStraight.of_extendedCyclicShift`: straight elements.

**Literature-linked results**

- *theorem, exact match* — Proves minimal-length and cyclic-shift invariance properties of extended straight elements. (2 declarations; He & Nie 2014; Geck, Kim & Pfeiffer 2000)

**Sources**: [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Geck, Kim & Pfeiffer 2000](https://doi.org/10.1006/jabr.1999.8253), *Minimal Length Elements in Twisted Conjugacy Classes of Finite Coxeter Groups*; [He & Nie 2014](https://doi.org/10.1112/s0010437x14007349), *Minimal length elements of extended affine Weyl groups*


### Two-Colored Quantum Numbers, Twisted Variables, and Quantum Binomials

`PaperLib.GroupTheory.Coxeter.TwoColorQuantum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TwoColorQuantum.lean) · 118 public theorems · 20 definitions · 1,117 lines

This module develops the foundational algebra of two-colored quantum numbers in the integral polynomial ring `ℤ[x, y] = MvPolynomial (Fin 2) ℤ`, together with `d`-twisted variables, two-colored quantum binomial coefficients, color-exchange symmetry, and ring-homomorphism specializations. All results are proved under standard Lean axioms.

**Main declarations**

- `TwoColorQuantum.varX`, `TwoColorQuantum.varY`: the two indeterminates `x, y ∈ ℤ[x, y]`.
- `TwoColorQuantum.swapColor`: the `ℤ`-algebra involution exchanging `x` and `y`.
- `TwoColorQuantum.quantumXNat`, `TwoColorQuantum.quantumYNat`: two-colored quantum numbers `[n]_x, [n]_y ∈ ℤ[x, y]` for `n : ℕ`.
- `TwoColorQuantum.quantumX`, `TwoColorQuantum.quantumY`: two-colored quantum numbers `[n]_x, [n]_y ∈ ℤ[x, y]` for `n : ℤ`, extended by `[-n]_x = -[n]_x` and `[-n]_y = -[n]_y`.
- `TwoColorQuantum.twistedVarX`, `TwoColorQuantum.twistedVarY`: the `d`-twisted variables `x(d) = [d + 1]_x - [d - 1]_x` and `y(d) = [d + 1]_y - [d - 1]_y` for `d : ℤ`.
- `TwoColorQuantum.twistSubst`: the `ℤ`-algebra endomorphism substituting `x ↦ x(d)`, `y ↦ y(d)`.
- `TwoColorQuantum.twistedQuantumX`, `TwoColorQuantum.twistedQuantumY`: the `d`-twisted two-colored quantum numbers `[n]_{x(d)}` and `[n]_{y(d)}`.
- `TwoColorQuantum.recTwistedVarX`, `TwoColorQuantum.recTwistedVarY`: the parity-branched recursive sequences `x'(d)` and `y'(d)` for `d : ℕ`.
- `TwoColorQuantum.quantumBinomX`, `TwoColorQuantum.quantumBinomY`: two-colored quantum binomial coefficients in `ℤ[x, y]`, with characterizing factorial-product identities `TwoColorQuantum.quantumBinomX_mul_prod` and `TwoColorQuantum.quantumBinomY_mul_prod`.
- `TwoColorQuantum.twistedQuantumBinomX`, `TwoColorQuantum.twistedQuantumBinomY`: `d`-twisted two-colored quantum binomial coefficients obtained via `twistSubst d`.
- `TwoColorQuantum.evalTwoColor`: evaluation homomorphism `ℤ[x, y] →+* k` sending `x ↦ a`, `y ↦ b`, with crystallographic specializations at `(-1, -1)`, `(-1, -2)`, and `(-1, -3)`.

**Literature-linked results**

- *theorem, exact match* — Proves two-step Chebyshev recurrences, color-swap symmetry, and dihedral root-system evaluations (A_2, B_2, G_2) where the m-th two-colored quantum number vanishes. (3 declarations; Elias 2015)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Elias 2015](https://doi.org/10.1112/s0010437x15007587), *The two-color Soergel calculus*


### Acylindrical Hyperbolicity of Two-Dimensional Artin–Tits Groups

`PaperLib.GroupTheory.Coxeter.TwoDimArtin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/TwoDimArtin.lean) · 26 public theorems · 4 definitions · 563 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module records Vaskou's Theorem A (`CoxeterMatrix.vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup`) on acylindrical hyperbolicity of irreducible two-dimensional Artin–Tits groups on at least three generators as a canonical `megatheorem`, together with its `@[megatheorem_corollary]` bridges, under standard Lean axioms free Artin-group base cases, and hypothesis-sharpness counterexamples (under standard Lean axioms) for all three hypotheses (`IsTwoDimensional`, `IsArtinIrreducible`, and `3 ≤ n`):

1. **statement (under standard Lean axioms) predicate, reindexing transfer, base case, and sharpness witnesses** (unmarked, zero `.megatheoremAx` dependencies):
- `CoxeterMatrix.TwoDimIrreducibleArtinAcylindricalProperty` and polymorphic finite-index transfer `CoxeterMatrix.TwoDimIrreducibleArtinAcylindricalProperty.of_finite`.
- **base case (under standard Lean axioms) (`CoxeterMatrix.freeMatrix`)**: the `∞`-labeled (off-diagonal `0`) Coxeter matrix `CoxeterMatrix.freeMatrix n` is two-dimensional and Artin-irreducible for every `n`, its Artin group `TauCeti.ArtinGroup (CoxeterMatrix.freeMatrix n)` is isomorphic to `FreeGroup (Fin n)`, and therefore `TauCeti.ArtinGroup (CoxeterMatrix.freeMatrix n)` is unconditionally acylindrically hyperbolic for every `n ≥ 2` (in particular `n = 3`).
- **Hypothesis-sharpness counterexamples**:
- Type `A₃` (`CoxeterMatrix.A 3`) is an Artin-irreducible Coxeter matrix on `Fin 3` (`3 ≤ 3`) that fails `IsTwoDimensional` (`CoxeterMatrix.isArtinIrreducible_A_three`, `CoxeterMatrix.not_isTwoDimensional_A_three`), and its Artin group `TauCeti.ArtinGroup (CoxeterMatrix.A 3) = TauCeti.BraidGroup 4` contains the infinite-order central full twist `(σ₀ σ₁ σ₀ σ₂ σ₁ σ₀)²` and is therefore not acylindrically hyperbolic (`TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_braidFour`).
- Both the commuting triple `(2, 2, 2)` (`CoxeterMatrix.commutingThree`) and the `(2, 2, 0)` join matrix `CoxeterMatrix.reducibleTwoDimThree` fail `IsArtinIrreducible`; moreover `CoxeterMatrix.reducibleTwoDimThree` is two-dimensional on `Fin 3` (`3 ≤ 3`) yet its Artin group contains a central generator of infinite order and is therefore not acylindrically hyperbolic (`CoxeterMatrix.reducibleTwoDimThree_isTwoDimensional`, `CoxeterMatrix.reducibleTwoDimThree_not_isArtinIrreducible`, `TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_reducibleTwoDimThree`).
- Type `A₂` (`CoxeterMatrix.A 2`) on `Fin 2` (`n = 2 < 3`) is both two-dimensional and Artin-irreducible (`CoxeterMatrix.isTwoDimensional_A_two`, `CoxeterMatrix.isArtinIrreducible_A_two`), yet its Artin group `TauCeti.ArtinGroup (CoxeterMatrix.A 2) = TauCeti.BraidGroup 3` contains the infinite-order central full twist `(σ₀ σ₁ σ₀)²` and is not acylindrically hyperbolic (`TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_braidThree`), proving sharpness of `3 ≤ n`.
2. **Canonical proved `megatheorem`**:
- `CoxeterMatrix.vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup` (Vaskou 2022, Thm. A): every Artin–Tits group `TauCeti.ArtinGroup M` of a two-dimensional, Artin-irreducible Coxeter matrix `M` on `Fin n` with `3 ≤ n` is acylindrically hyperbolic.
3. **`@[megatheorem_corollary]` consequences**:
- `CoxeterMatrix.twoDimIrreducibleArtinAcylindricalProperty`: proof of `CoxeterMatrix.TwoDimIrreducibleArtinAcylindricalProperty` from `CoxeterMatrix.vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup`.
- `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_of_isTwoDimensional_of_isArtinIrreducible`: acylindrical hyperbolicity of `TauCeti.ArtinGroup M` for any finite index type `B` with `3 ≤ Nat.card B` and any two-dimensional, Artin-irreducible `M : CoxeterMatrix B`.
- `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_triangleThreeThreeThree`: acylindrical hyperbolicity of the Euclidean `(3, 3, 3)` Artin–Tits group.

**Megatheorems (literature results taken as axioms)**

- `vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup` — Vaskou's Acylindrical Hyperbolicity Theorem for Two-Dimensional Artin–Tits Groups [Vaskou 2021]

**Main declarations**

- `CoxeterMatrix.TwoDimIrreducibleArtinAcylindricalProperty`, `CoxeterMatrix.twoDimIrreducibleArtinAcylindricalProperty_def`, `CoxeterMatrix.twoDimIrreducibleArtinAcylindricalProperty_iff`, `CoxeterMatrix.TwoDimIrreducibleArtinAcylindricalProperty.of_finite`
- `CoxeterMatrix.freeMatrix`, `CoxeterMatrix.freeMatrix_def`, `CoxeterMatrix.freeMatrix_apply`, `CoxeterMatrix.freeMatrix_isTwoDimensional`, `CoxeterMatrix.freeMatrix_isArtinIrreducible`, `TauCeti.ArtinGroup.freeMatrixEquiv`, `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_freeMatrix`, `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_freeMatrix_three`
- `CoxeterMatrix.isArtinIrreducible_A_three`, `CoxeterMatrix.isTwoDimensional_A_two`, `CoxeterMatrix.isArtinIrreducible_A_two`, `CoxeterMatrix.reducibleTwoDimThree`, `CoxeterMatrix.reducibleTwoDimThree_def`, `CoxeterMatrix.reducibleTwoDimThree_apply`, `CoxeterMatrix.reducibleTwoDimThree_isTwoDimensional`, `CoxeterMatrix.reducibleTwoDimThree_isArtinReducible`, `CoxeterMatrix.reducibleTwoDimThree_not_isArtinIrreducible`, `TauCeti.ArtinGroup.isMulCommutative_commutingThree`, `TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_commutingThree`, `TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_reducibleTwoDimThree`, `TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_braidThree`, `TauCeti.ArtinGroup.not_isAcylindricallyHyperbolic_braidFour`
- `CoxeterMatrix.vaskou_isAcylindricallyHyperbolic_twoDim_artinGroup`: canonical `megatheorem`
- `CoxeterMatrix.twoDimIrreducibleArtinAcylindricalProperty`, `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_of_isTwoDimensional_of_isArtinIrreducible`, `TauCeti.ArtinGroup.isAcylindricallyHyperbolic_triangleThreeThreeThree`: `@[megatheorem_corollary]` bridges

**Literature-linked results**

- *theorem, exact match* — States Vaskou's Theorem A (Geom. Dedicata 216, 2022): every Artin-irreducible two-dimensional Artin-Tits group on n ≥ 3 generators is acylindrically hyperbolic. (1 declaration; Vaskou 2021)
- *theorem, close match* — Derives arbitrary-finite-index acylindrical hyperbolicity from Vaskou's theorem, proves acylindrical hyperbolicity of the (3, 3, 3) Euclidean triangle Artin group, and establishes sharpness counterexamples for reducible, spherical (B_3, B_4), and rank-2 Artin groups. (4 declarations; Vaskou 2021; Osin 2015)

**Sources**: [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*; [Brieskorn & Saito 1972](https://doi.org/10.1007/bf01406235), *Artin-Gruppen und Coxeter-Gruppen*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Vaskou 2021](https://doi.org/10.1007/s10711-021-00664-5), *Acylindrical hyperbolicity for Artin groups of dimension 2*


### Universal Coxeter Systems

`PaperLib.GroupTheory.Coxeter.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coxeter/Universal.lean) · 60 public theorems · 10 definitions · 975 lines

Let `B` be an arbitrary index type and `M : CoxeterMatrix B` a Coxeter matrix. We say `M` is *universal* (`CoxeterMatrix.IsUniversal`) if `M i j = 0` (representing `∞` in the standard Coxeter convention) for all distinct `i, j : B`, so no off-diagonal braid relations are imposed between distinct simple reflections. The canonical universal Coxeter matrix on `B` is `CoxeterMatrix.universal B`.

**Main declarations**

- `CoxeterMatrix.IsUniversal`, `CoxeterMatrix.universal`: universal Coxeter matrices (`M i j = 0` for `i ≠ j`) and the canonical universal Coxeter matrix on any type `B`.
- `CoxeterSystem.universalCoprodIEquiv`: canonical group isomorphism `W ≃* Monoid.CoprodI (fun _ : B ↦ Multiplicative (ZMod 2))` for `M.IsUniversal`.
- `List.coxeterReduce`: computable adjacent equal-letter cancellation on `List B`.
- `CoxeterSystem.wordProd_coxeterReduce`: adjacent cancellation preserves `cs.wordProd` in an arbitrary Coxeter system.
- `CoxeterSystem.eq_of_isChain_ne_of_wordProd_eq`, `CoxeterSystem.isReduced_iff_isChain_ne`, `CoxeterSystem.eq_of_isReduced_of_wordProd_eq`, `CoxeterSystem.existsUnique_isReduced_wordProd_eq`: stutter-free reduced-word uniqueness and characterization in universal Coxeter systems.
- `CoxeterSystem.universalWord`: canonical reduced word of `w : W` in a universal Coxeter system.
- `CoxeterSystem.wordProd_ne_one_of_isChain_ne_of_infix`, `CoxeterSystem.wordProd_ne_one_of_isReduced_of_infix`: nonempty contiguous subwords of reduced words never spell `1`.
- `CoxeterSystem.isReflection_iff_mul_self_eq_one_and_ne_one`, `CoxeterSystem.isReflection_iff_orderOf_eq_two`, `CoxeterSystem.isReflection_wordProd_iff_odd_and_reverse`: involution and odd-palindrome characterizations of reflections in universal Coxeter systems.
- `CoxeterSystem.universal_fin_three_witness`, `CoxeterSystem.universal_hypothesis_sharpness_witness`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves unique adjacent-distinct reduced words in universal Coxeter groups and characterizes reflections as odd-length palindromic reduced words (equivalently, all involutions). (3 declarations; Davis 2025; Dyer 1988)

**Sources**: [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Dyer 1988](https://doi.org/10.1016/0021-8693(88)90223-2), *On some generalisations of the Kazhdan-Lusztig polynomials for “universal” Coxeter systems*


