# Bi Hom Lie

Area `PaperLib.Algebra.BiHomLie` of DeepMind's PaperLib: 11 modules, 381 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 90 | Multiplicative BiHom-Lie Algebras |
| `ChevalleyEilenbergNR` | 19 | Chevalley–Eilenberg Differential via Nijenhuis–Richardson Brackets |
| `Cohomology` | 29 | BiHom-Lie Equivariant Cochains, Frölicher–Nijenhuis Bracket, and Nijenhuis Cohomology |
| `FrolicherNijenhuis` | 8 | Frölicher–Nijenhuis Graded Lie Algebra on Lie Algebra Cochains |
| `LieWedge` | 15 | Pointwise Lie-Wedge Graded Lie Algebra and Right-Insertion Identities |
| `Nijenhuis` | 116 | Nijenhuis Operators and BiHom-NS-Lie Algebras |
| `NijenhuisRichardson` | 34 | Nijenhuis–Richardson Graded Lie Algebra and Circle Product |
| `Simple3D` | 39 | Classification of Three-Dimensional Simple Multiplicative BiHom-Lie Algebras |
| `Sl2Automorphisms` | 13 | Low-Dimensional Simple Lie Algebras, `𝔰𝔩₂` Automorphisms, and Yau Twisting |
| `Unshuffle` | 14 | Alternating Unshuffle Contraction, Block-Swap Signs, and Associativity |
| `UnshuffleCurry` | 4 | Currying and Zero-Arity Identities for Unshuffle Contraction |

### Multiplicative BiHom-Lie Algebras

`PaperLib.Algebra.BiHomLie.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Basic.lean) · 90 public theorems · 24 definitions · 1,223 lines

Foundational theory of multiplicative BiHom-Lie algebras over an arbitrary commutative ring `R`, built directly on the canonical `PaperLib.BiHomModule`, `PaperLib.BiHomAlgebra`, `PaperLib.BiHomAlgebra.IsMultiplicative`, `PaperLib.BiHomAlgebra.IsRegular`, `PaperLib.BiHomAlgebraHom`, and `PaperLib.BiHomAlgebraEquiv` carriers from `PaperLib.Algebra.NonAssociative.BiHomAlgebra.Basic`, with canonical bridges to `PaperLib.BiHomLieAlgebra` from `PaperLib.Algebra.NonAssociative.BiHomAlgebra.LieLeibnizPoisson`:

1. **Multiplicative BiHom-Lie algebras (`PaperLib.BiHomAlgebra.IsBiHomLieAlgebra`)**: the `Prop` mixin extending `PaperLib.BiHomAlgebra.IsMultiplicative` with BiHom-skew-symmetry $[\beta x, \alpha y] = -[\beta y, \alpha x]$ and the BiHom-Jacobi identity $\sum_{\mathrm{cyc}} [\beta^2 x, [\beta y, \alpha z]] = 0$, together with canonical bridges `PaperLib.BiHomAlgebra.toBiHomLieAlgebra` and `PaperLib.BiHomLieAlgebra.toBiHomAlgebra`.
2. **Regularity, BiHom-ideals, and simplicity**: `PaperLib.BiHomAlgebra.equivLeft` and `PaperLib.BiHomAlgebra.equivRight` for regular BiHom-algebras, `PaperLib.BiHomAlgebra.BiHomIdeal`, `PaperLib.BiHomAlgebra.IsSimple` (nontrivial, non-abelian, no proper nonzero BiHom-ideals), and `PaperLib.BiHomAlgebra.kerLeftIdeal` / `PaperLib.BiHomAlgebra.kerRightIdeal`.
3. **Isomorphism invariants**: transport of `IsBiHomLieAlgebra`, `IsRegular`, and `IsSimple` along `PaperLib.BiHomAlgebraEquiv`, and invariance of the joint fixed-point subspace $\ker(\alpha - \mathrm{id}) \cap \ker(\beta - \mathrm{id})$.
4. **Yau twisting and untwisting**: `PaperLib.BiHomAlgebra.ofLieAlgebra` (untwisted Lie algebra), `PaperLib.BiHomAlgebra.yauTwistLie` (Yau twist of an ordinary Lie algebra along commuting Lie endomorphisms $\alpha, \beta$ via $[x, y]_{\alpha,\beta} = \llbracket \alpha x, \beta y \rrbracket$), and the untwisted Lie algebra `PaperLib.BiHomAlgebra.toLieRing` / `PaperLib.BiHomAlgebra.toLieAlgebra` of a regular BiHom-Lie algebra defined by $\llbracket u, v \rrbracket = [\alpha^{-1} u, \beta^{-1} v]$, with equivalence of simplicity under perfection.

**Main declarations**

- `PaperLib.BiHomAlgebra.zero`, `PaperLib.BiHomAlgebra.jacobi`, `PaperLib.BiHomAlgebra.IsBiHomLieAlgebra`, `PaperLib.BiHomAlgebra.isBiHomLieAlgebra_iff`: zero BiHom-algebra, BiHom-Jacobiator, and BiHom-Lie mixin.
- `PaperLib.BiHomAlgebra.toBiHomLieAlgebra`, `PaperLib.BiHomLieAlgebra.toBiHomAlgebra`: canonical bridges between `PaperLib.BiHomAlgebra` + `IsBiHomLieAlgebra` and `PaperLib.BiHomLieAlgebra`.
- `PaperLib.BiHomAlgebra.equivLeft`, `PaperLib.BiHomAlgebra.equivRight`, `PaperLib.BiHomAlgebra.BiHomIdeal`, `PaperLib.BiHomAlgebra.IsSimple`, `PaperLib.BiHomAlgebra.isSimple_iff`, `PaperLib.BiHomAlgebra.IsSimple.isRegular_of_ne_zero`: regularity equivalences, BiHom-ideals, and simplicity.
- `PaperLib.BiHomAlgebra.ofLieAlgebra`, `PaperLib.BiHomAlgebra.yauTwistLie`, `PaperLib.BiHomAlgebra.isBiHomLieAlgebra_yauTwistLie`, `PaperLib.BiHomAlgebra.toLieAlgebra`, `PaperLib.BiHomAlgebra.IsSimple.liePerfect_toLieAlgebra`: Yau twisting and untwisting between ordinary Lie algebras and regular multiplicative BiHom-Lie algebras.
- `PaperLib.BiHomAlgebra.fixedSubmodule`, `PaperLib.BiHomAlgebraEquiv.map_fixedSubmodule`: isomorphism invariance of $\ker(\alpha - \mathrm{id}) \cap \ker(\beta - \mathrm{id})$.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Graziani, Makhlouf, Menini & Panaite 2015](https://doi.org/10.3842/sigma.2015.086), *BiHom-Associative Algebras, BiHom-Lie Algebras and BiHom-Bialgebras*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Cheng & Qi 2022](https://doi.org/10.1142/s1005386722000104), *Representations of Bihom-Lie Algebras*; [Kitouni, Silvestrov & Makhlouf 2020](https://doi.org/10.1007/978-3-030-41850-2_5), *On n-ary Generalization of BiHom-Lie Algebras and BiHom-Associative Algebras*


### Chevalley–Eilenberg Differential via Nijenhuis–Richardson Brackets

`PaperLib.Algebra.BiHomLie.ChevalleyEilenbergNR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/ChevalleyEilenbergNR.lean) · 19 public theorems · 4 definitions · 605 lines

This module packages the Lie bracket of a Lie algebra `g` over any commutative ring `R` as an alternating `2`-cochain `LieAlgebra.bracketAlt R g : g [⋀^Fin 2]→ₗ[R] g`, proves `μ ∘_{NR} μ = 0` and `[μ, μ]_{NR} = 0`, defines the Nijenhuis–Richardson Chevalley–Eilenberg differential `LieAlgebra.nrDiffAt` / `LieAlgebra.nrDiff`, identifies it with `(-1)^(k+1) • d_k` of `TauCeti.LieModule.Cohomology`, proves `nrDiff ∘ nrDiff = 0` without dividing by `2`, and establishes `TauCeti.IsDGLieAlgebra (alternatingCochainPiece R g) (-1) (bracketNR R g) (nrDiff R g)`.

**Main declarations**

- `LieAlgebra.bracketAlt`, `LieAlgebra.bracketAlt_compNR_self`, `LieAlgebra.bracketNR_lof_bracketAlt_self`, `LieAlgebra.compNR_compLinearMap`.
- `LieAlgebra.nrDiffAt`, `LieAlgebra.nrDiff`, `LieAlgebra.nrDiff_lof`, `LieAlgebra.nrDiffAt_compLinearMap`, `LieAlgebra.nrDiffAt_eq_d`, `LieAlgebra.nrDiffAt_nrDiffAt`, `LieAlgebra.nrDiff_nrDiff`, `LieAlgebra.nrDiff_mem_piece`, `LieAlgebra.isDGLieAlgebra_bracketNR`, `LieAlgebra.nrDiffAt_one_apply`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Chevalley & Eilenberg 1948](https://doi.org/10.1090/s0002-9947-1948-0024908-8), *Cohomology theory of Lie groups and Lie algebras*; [Nijenhuis & Richardson 1966](https://doi.org/10.1090/s0002-9904-1966-11401-5), *Cohomology and deformations in graded Lie algebras*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*


### BiHom-Lie Equivariant Cochains, Frölicher–Nijenhuis Bracket, and Nijenhuis Cohomology

`PaperLib.Algebra.BiHomLie.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Cohomology.lean) · 29 public theorems · 21 definitions · 785 lines

This module constructs the equivariant cochain complex of a BiHom-algebra, the degree-`0` BiHom–Frölicher–Nijenhuis graded Lie algebra on regular multiplicative BiHom-Lie algebras, the Maurer–Cartan characterization of Nijenhuis operators, and the Nijenhuis differential graded Lie algebra and cohomology complex:

1. **Equivariant endomorphisms and alternating cochains** (`PaperLib.BiHomAlgebra.BiHomEnd`, `PaperLib.BiHomAlgebra.BiHomCochain`, `PaperLib.BiHomAlgebra.BiHomCochainComplex`, `PaperLib.BiHomAlgebra.biHomCochainPiece`): for any BiHom-algebra `B` over a commutative ring `R`, `BiHomCochain B n` is the `R`-submodule of alternating maps `f : L [⋀^Fin n]→ₗ[R] L` satisfying `f ∘ α^{\otimes n} = α ∘ f` and `f ∘ β^{\otimes n} = β ∘ f`, with `BiHomCochain B 1 ≃ₗ[R] BiHomEnd B` and internal `ℤ`-graded decomposition `DirectSum.Decomposition (biHomCochainPiece B)`.
2. **BiHom–Frölicher–Nijenhuis graded Lie algebra** (`PaperLib.BiHomAlgebra.fnBracketAt`, `PaperLib.BiHomAlgebra.fnBracket`, `PaperLib.BiHomAlgebra.isGradedLieAlgebra_fnBracket`): when `B` is regular multiplicative BiHom-Lie with `Invertible (2 : R)`, transports `LieAlgebra.fnBracket` across `PaperLib.BiHomAlgebra.UntwistedLie R L B` and proves closure on equivariant cochains via `LieAlgebra.fnBracketAt_compLinearMap`, establishing `TauCeti.IsGradedLieAlgebra (biHomCochainPiece B) 0 B.fnBracket`.
3. **Maurer–Cartan characterization and Nijenhuis cohomology** (`PaperLib.BiHomAlgebra.fnBracket_self_one_eq_zero_iff`, `PaperLib.BiHomAlgebra.isShiftedMaurerCartan_iff_isNijenhuis`, `PaperLib.BiHomAlgebra.nijenhuisDiff`, `PaperLib.BiHomAlgebra.isDGLieAlgebra_nijenhuisDiff`, `PaperLib.BiHomAlgebra.nijenhuisDiff_sq_zero`, `PaperLib.BiHomAlgebra.NijenhuisCohomology`): proves `[N, N]_{FN} = 0 ↔ B.IsNijenhuis N`, identifies Nijenhuis operators with shifted Maurer–Cartan elements in degree `1`, constructs the DG Lie differential `d_N = [N, -]_{FN}` with `d_N² = 0`, and defines the Nijenhuis cohomology `NijenhuisCohomology B N` together with nontrivial positive and negative witnesses.

**Main declarations**

- `PaperLib.BiHomAlgebra.BiHomEnd`, `PaperLib.BiHomAlgebra.BiHomCochain`, `PaperLib.BiHomAlgebra.biHomCochainOneEquiv`, `PaperLib.BiHomAlgebra.BiHomCochainComplex`, `PaperLib.BiHomAlgebra.biHomCochainPiece`, `PaperLib.BiHomAlgebra.instDecompositionBiHomCochainComplex`.
- `PaperLib.BiHomAlgebra.fnBracketAt`, `PaperLib.BiHomAlgebra.fnBracket`, `PaperLib.BiHomAlgebra.fnBracket_lof_lof`, `PaperLib.BiHomAlgebra.isGradedLieAlgebra_fnBracket`.
- `PaperLib.BiHomAlgebra.fnBracketAt_one_one_apply`, `PaperLib.BiHomAlgebra.fnBracket_self_one_eq_zero_iff`, `PaperLib.BiHomAlgebra.isShiftedMaurerCartan_iff_isNijenhuis`, `PaperLib.BiHomAlgebra.nijenhuisDiff`, `PaperLib.BiHomAlgebra.isDGLieAlgebra_nijenhuisDiff`, `PaperLib.BiHomAlgebra.nijenhuisDiff_sq_zero`, `PaperLib.BiHomAlgebra.NijenhuisCohomology`, `PaperLib.BiHomAlgebra.nijenhuisCohomologyMk`.
- `PaperLib.BiHomAlgebra.exists_nontrivial_fn_mc_and_non_mc_witness`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Graziani, Makhlouf, Menini & Panaite 2015](https://doi.org/10.3842/sigma.2015.086), *BiHom-Associative Algebras, BiHom-Lie Algebras and BiHom-Bialgebras*; [Cheng & Qi 2022](https://doi.org/10.1142/s1005386722000104), *Representations of Bihom-Lie Algebras*; [Das 2020](https://doi.org/10.1142/s0219498822500086), *Cohomology of BiHom-associative algebras*; [Frölicher & Nijenhuis 1956](https://doi.org/10.1016/s1385-7258(56)50046-7), *Theory of Vector-Valued Differential Forms*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*


### Frölicher–Nijenhuis Graded Lie Algebra on Lie Algebra Cochains

`PaperLib.Algebra.BiHomLie.FrolicherNijenhuis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/FrolicherNijenhuis.lean) · 8 public theorems · 3 definitions · 580 lines

This module constructs the degree-`0` Frölicher–Nijenhuis graded Lie algebra on the alternating cochain space `AlternatingCochain R g := ⨁ n : ℕ, g [⋀^Fin n]→ₗ[R] g` of any Lie algebra `g` over a commutative ring `R`, building on `PaperLib.Algebra.BiHomLie.LieWedge`:

1. **Homogeneous and total Frölicher–Nijenhuis bracket** (`LieAlgebra.fnBracketAt`, `LieAlgebra.fnBracket`): defined in three-term form as `[K, L]_{FN} = [K, L]_∧ + (-1)^{kl} • (K ∘_{NR} dL) - (L ∘_{NR} dK)`.
2. **Derived-bracket and differential intertwining identities** (`LieAlgebra.fnBracket_lof_eq_derived`, `LieAlgebra.nrDiff_fnBracket_lof`): proves `[K, L]_{FN} = (-1)^{k(l+1)} • ([dK, L]_{NR} - d(K ∘_{NR} L))` and `d([K, L]_{FN}) = (-1)^{kl} • [dK, dL]_{NR}`.
3. **Graded Lie algebra theorem, `(1, 1)` Nijenhuis torsion, and naturality** (`LieAlgebra.isGradedLieAlgebra_fnBracket`, `LieAlgebra.fnBracketAt_one_one_apply`, `LieAlgebra.fnBracketAt_compLinearMap`): proves `TauCeti.IsGradedLieAlgebra ... 0 (fnBracket R g)` over any commutative ring `R`, evaluates `[N, N]_{FN}(x, y) = 2 • ([N x, N y]
- N([N x, y] + [x, N y] - N[x, y]))`, and shows equivariance under every Lie endomorphism.

**Main declarations**

- `LieAlgebra.fnBracketAt`, `LieAlgebra.fnBracket`, `LieAlgebra.fnBracket_lof_eq_three_term`, `LieAlgebra.fnBracket_lof_eq_derived`, `LieAlgebra.nrDiff_fnBracket_lof`, `LieAlgebra.fnBracketAt_compLinearMap`, `LieAlgebra.isGradedLieAlgebra_fnBracket`, `LieAlgebra.fnBracketAt_one_one_apply`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Frölicher & Nijenhuis 1956](https://doi.org/10.1016/s1385-7258(56)50046-7), *Theory of Vector-Valued Differential Forms*; [Frölicher & Nijenhuis 1956](https://doi.org/10.1016/s1385-7258(56)50047-9), *Theory of Vector-Valued Differential Forms*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*


### Pointwise Lie-Wedge Graded Lie Algebra and Right-Insertion Identities

`PaperLib.Algebra.BiHomLie.LieWedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/LieWedge.lean) · 15 public theorems · 3 definitions · 1,455 lines

This module develops the degree-`0` pointwise Lie-wedge graded Lie algebra (`LieAlgebra.wedgeLie`, `LieAlgebra.wedgeLieDS`) on alternating cochains `AlternatingCochain R g := ⨁ n : ℕ, g [⋀^Fin n]→ₗ[R] g` of any Lie algebra `g` over a commutative ring `R`, together with its fundamental interaction laws with the Nijenhuis–Richardson composition product:

1. **Pointwise Lie-wedge graded Lie algebra** (`LieAlgebra.wedgeLie`, `LieAlgebra.wedgeLieDS`): defines the degree-`0` shuffle-Lie bracket `wedgeLie p q A B`, proves Koszul skew-symmetry, first-argument currying, and graded Jacobi (`LieAlgebra.isGradedLieAlgebra_wedgeLieDS`).
2. **Nijenhuis–Richardson interaction laws** (`LieAlgebra.compNR_bracketAlt_assoc`, `LieAlgebra.wedgeLie_compNR`): proves the associator identity `(μ ∘_{NR} K) ∘_{NR} L - μ ∘_{NR} (K ∘_{NR} L) = (-1)^{k(l+1)} • [K, L]_∧` and the right-insertion derivation law `[A, B]_∧ ∘_{NR} C = [A ∘_{NR} C, B]_∧ + (-1)^{p(r-1)} • [A, B ∘_{NR} C]_∧`.

**Main declarations**

- `LieAlgebra.wedgeLie`, `LieAlgebra.wedgeLie_skew`, `LieAlgebra.curryLeft_wedgeLie_succ_succ`, `LieAlgebra.wedgeLie_jacobi`, `LieAlgebra.wedgeLieDS`, `LieAlgebra.isGradedLieAlgebra_wedgeLieDS`.
- `LieAlgebra.compNR_bracketAlt_assoc`, `LieAlgebra.wedgeLie_compNR`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Frölicher & Nijenhuis 1956](https://doi.org/10.1016/s1385-7258(56)50046-7), *Theory of Vector-Valued Differential Forms*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*


### Nijenhuis Operators and BiHom-NS-Lie Algebras

`PaperLib.Algebra.BiHomLie.Nijenhuis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Nijenhuis.lean) · 116 public theorems · 27 definitions · 1,471 lines

Characteristic-free theory of Nijenhuis operators on multiplicative BiHom-Lie algebras, compatible BiHom-algebra pencils, the polynomial operator hierarchy, and BiHom-NS-Lie algebras over an arbitrary commutative ring `R`.

**Main declarations**

- `PaperLib.BiHomAlgebra.IsNijenhuis`, `PaperLib.BiHomAlgebra.isNijenhuis_def`, `PaperLib.BiHomAlgebra.isNijenhuis_iff`, `PaperLib.BiHomAlgebra.isNijenhuis_basis_iff`, `PaperLib.BiHomAlgebraEquiv.isNijenhuis_conj_iff`: Nijenhuis operator predicate, closure under scalar shifts and inversion, equivalence conjugation, and basis verification criterion.
- `PaperLib.BiHomAlgebra.IsCompatibleNijenhuis`, `PaperLib.BiHomAlgebra.isNijenhuis_add_iff_compatible`: compatible pairs of Nijenhuis operators characterizing when `P + Q` is Nijenhuis.
- `PaperLib.BiHomAlgebra.deformedBracket`, `PaperLib.BiHomAlgebra.deformedAlgebra`, `PaperLib.BiHomAlgebra.nijenhuisHom`, `PaperLib.BiHomAlgebra.IsNijenhuis.isBiHomLieAlgebra_deformedAlgebra`: deformed bracket $[x, y]_N = [N x, y] + [x, N y] - N[x, y]$, Nijenhuis morphism $N : B_N \to B$, and the characteristic-free proof that $B_N$ is a multiplicative BiHom-Lie algebra.
- `PaperLib.BiHomAlgebra.pencil`, `PaperLib.BiHomAlgebra.mixedJacobi`, `PaperLib.BiHomAlgebra.deformedPencil`, `PaperLib.BiHomAlgebra.IsNijenhuis.isBiHomLieAlgebra_deformedPencil`: compatible BiHom-Lie algebra pencils and compatibility of $B$ with $B_N$.
- `PaperLib.BiHomAlgebra.IsNijenhuis.bracket_pow_pow`, `PaperLib.BiHomAlgebra.IsNijenhuis.pow`, `PaperLib.BiHomAlgebra.IsNijenhuis.aeval`, `PaperLib.BiHomAlgebra.deformedAlgebraPow`, `PaperLib.BiHomAlgebra.IsNijenhuis.isNijenhuis_pow_deformedAlgebra_pow`, `PaperLib.BiHomAlgebra.nijenhuisPowHom`: characteristic-free Nijenhuis hierarchy for powers $N^k$, polynomial evaluations $P(N)$, and iterated deformations.
- `PaperLib.BiHomNSLieAlgebra`, `PaperLib.BiHomNSLieAlgebra.IsBiHomNSLieAlgebra`, `PaperLib.BiHomNSLieAlgebra.IsRegular`, `PaperLib.BiHomNSLieAlgebra.nsBracket`, `PaperLib.BiHomNSLieAlgebra.toBiHomAlgebra`, `PaperLib.BiHomAlgebra.toBiHomNSLieAlgebra`: BiHom-NS-Lie algebras, the induced BiHom-Lie algebra on a regular BiHom-NS-Lie algebra, and the BiHom-NS-Lie structure induced by a Nijenhuis operator.
- Nontrivial positive, negative, and separation witnesses on $\mathrm{aff}(1)$ and the 3-dimensional Heisenberg BiHom-Lie algebra over $\mathbb{Z}$.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Das 2021](https://doi.org/10.1063/5.0051142), *Twisted Rota–Baxter operators and Reynolds operators on Lie algebras and NS-Lie algebras*; [Liu, Makhlouf, Menini & Panaite 2023](https://doi.org/10.1007/s00025-023-02024-z), *BiHom-NS-Algebras, Twisted Rota–Baxter Operators and Generalized Nijenhuis Operators*; [Wang, Sheng, Bai & Liu 2018](https://doi.org/10.1142/s0219199718500505), *Nijenhuis operators on pre-Lie algebras*; [Leroux 2004](https://doi.org/10.1155/s0161171204402117), *Construction of Nijenhuis operators and dendriform trialgebras*; [Graziani, Makhlouf, Menini & Panaite 2015](https://doi.org/10.3842/sigma.2015.086), *BiHom-Associative Algebras, BiHom-Lie Algebras and BiHom-Bialgebras*


### Nijenhuis–Richardson Graded Lie Algebra and Circle Product

`PaperLib.Algebra.BiHomLie.NijenhuisRichardson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/NijenhuisRichardson.lean) · 34 public theorems · 13 definitions · 1,472 lines

This module constructs the Nijenhuis–Richardson circle composition `AlternatingMap.compNR` and graded Lie bracket `AlternatingMap.bracketNR` of shifted degree `-1` on the graded `R`-module `AlternatingCochain R M := ⨁ n : ℕ, M [⋀^Fin n]→ₗ[R] M` over an arbitrary commutative ring `R`.

**Main declarations**

- `AlternatingMap.compNRSucc`, `AlternatingMap.compNR`, `AlternatingMap.toEndOfOne`: circle insertion of alternating maps and the `1`-ary endomorphism identification.
- `AlternatingMap.curryLeft_compNRSucc`, `AlternatingMap.curryLeft_compNR`: first-argument currying identities for `compNR`.
- `AlternatingMap.AlternatingCochain`, `AlternatingMap.alternatingCochainPiece`, `AlternatingMap.compNRDS`, `AlternatingMap.compNRDS_right_preLie`: total graded cochain space and the right pre-Lie identity.
- `AlternatingMap.bracketNR`, `AlternatingMap.isGradedLieAlgebra_bracketNR`: Nijenhuis–Richardson bracket and proof of `TauCeti.IsGradedLieAlgebra ... (-1)`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Nijenhuis & Richardson 1966](https://doi.org/10.1090/s0002-9904-1966-11401-5), *Cohomology and deformations in graded Lie algebras*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*


### Classification of Three-Dimensional Simple Multiplicative BiHom-Lie Algebras

`PaperLib.Algebra.BiHomLie.Simple3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Simple3D.lean) · 39 public theorems · 22 definitions · 1,417 lines

This module develops the explicit four-family classification of regular three-dimensional simple multiplicative BiHom-Lie algebras over an algebraically closed field of characteristic zero, together with pairwise isomorphism invariants and Nijenhuis classification.

**Main declarations**

- `PaperLib.BiHomAlgebra.mkFin3Bracket`: coordinatewise bilinear bracket constructor on `Fin 3 → K`.
- `PaperLib.BiHomAlgebra.simple3DL1`, `PaperLib.BiHomAlgebra.simple3DL2`, `PaperLib.BiHomAlgebra.simple3DL3`, `PaperLib.BiHomAlgebra.simple3DL4`: the four explicit `3`-dimensional multiplicative BiHom-Lie families on `Fin 3 → K`, proved regular and simple whenever `(2 : K) ≠ 0` (and `a, b ≠ 0` for `L₁`).
- `PaperLib.BiHomAlgebra.exists_bihomAlgebraEquiv_simple3D`: classification showing every regular simple `3`-dimensional multiplicative BiHom-Lie algebra over an algebraically closed field of characteristic zero is isomorphic to one of `simple3DL1 a b`, `simple3DL2`, `simple3DL3 a`, or `simple3DL4`.
- `PaperLib.BiHomAlgebra.fixedSubmodule_simple3DL1_eq_top`, `PaperLib.BiHomAlgebra.fixedSubmodule_simple3DL1_eq_span`, `PaperLib.BiHomAlgebra.fixedSubmodule_simple3DL2`, `PaperLib.BiHomAlgebra.fixedSubmodule_simple3DL3`, `PaperLib.BiHomAlgebra.fixedSubmodule_simple3DL4`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL1_simple3DL2`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL1_simple3DL3`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL1_simple3DL4`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL2_simple3DL3`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL2_simple3DL4`, `PaperLib.BiHomAlgebra.not_isomorphic_simple3DL3_simple3DL4`, `PaperLib.BiHomAlgebra.simple3DL1_equiv_iff`, `PaperLib.BiHomAlgebra.simple3DL3_equiv_iff`: fixed-point subspaces, pairwise family separation, and parameter isomorphism invariants.
- `PaperLib.BiHomAlgebra.simple3DL4_isNijenhuis_iff`: every Nijenhuis operator on `simple3DL4` is scalar whenever `(2 : K) ≠ 0`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Graziani, Makhlouf, Menini & Panaite 2015](https://doi.org/10.3842/sigma.2015.086), *BiHom-Associative Algebras, BiHom-Lie Algebras and BiHom-Bialgebras*; [Calderón & Sánchez 2016](https://doi.org/10.1016/j.geomphys.2016.08.004), *The structure of split regular BiHom-Lie algebras*; [García-Delgado, Salgado & Sánchez-Valenzuela 2020](https://doi.org/10.1016/j.jalgebra.2020.03.005), *On 3-dimensional complex Hom-Lie algebras*; [Fernández-Culma & Rojas 2022](https://doi.org/10.1016/j.jpaa.2022.107272), *On the classification of 3-dimensional complex hom-Lie algebras*


### Low-Dimensional Simple Lie Algebras, `𝔰𝔩₂` Automorphisms, and Yau Twisting

`PaperLib.Algebra.BiHomLie.Sl2Automorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Sl2Automorphisms.lean) · 13 public theorems · 2 definitions · 506 lines

This module develops low-dimensional Lie classification results, the adjoint conjugation representation of `Aut(sl (Fin 2) K)` by `GL (Fin 2) K`, and simplicity of Yau twists of finite-dimensional simple Lie algebras:

1. **Low-dimensional solvable/perfect Lie classification** (`LieAlgebra.lieSolvable_of_finrank_le_two`, `LieAlgebra.isSimple_of_finrank_eq_three_of_perfect`, `LieAlgebra.nonempty_lieEquiv_slFinTwo`): any finite-dimensional Lie algebra of dimension `≤ 2` is solvable, any perfect `3`-dimensional Lie algebra is simple, and over an algebraically closed field of characteristic zero every `3`-dimensional perfect Lie algebra is isomorphic to `sl (Fin 2) K`.
2. **Adjoint automorphisms and simplicity of `sl (Fin 2) K`** (`LieAlgebra.SpecialLinear.slFinTwoAd`, `LieAlgebra.SpecialLinear.slFinTwoAd_eq_refl_iff`, `LieAlgebra.SpecialLinear.slFinTwo_lieEquiv_eq_ad`, `LieAlgebra.SpecialLinear.isSimple_slFinTwo`): conjugation `X ↦ g * X * g⁻¹` by `GL (Fin 2) R`, its scalar kernel, surjectivity onto `Aut(sl (Fin 2) K)` when `(2 : K) ≠ 0`, and simplicity of `sl (Fin 2) K` when `(2 : K) ≠ 0`.
3. **Simplicity of Yau twists** (`PaperLib.BiHomAlgebra.isSimple_yauTwist`): in finite dimensions, the Yau twist of any simple Lie algebra by two commuting Lie algebra automorphisms is a simple multiplicative BiHom-Lie algebra.

**Main declarations**

- `LieAlgebra.lieSolvable_of_finrank_le_two`
- `LieAlgebra.isSimple_of_finrank_eq_three_of_perfect`
- `LieAlgebra.nonempty_lieEquiv_slFinTwo`
- `LieAlgebra.SpecialLinear.slFinTwoAd`, `LieAlgebra.SpecialLinear.slFinTwoAd_val`, `LieAlgebra.SpecialLinear.slFinTwoAd_symm_val`, `LieAlgebra.SpecialLinear.slFinTwoAd_one`, `LieAlgebra.SpecialLinear.slFinTwoAd_mul`, `LieAlgebra.SpecialLinear.slFinTwoAd_symm_eq_inv`, `LieAlgebra.SpecialLinear.slFinTwoAd_scalar`, `LieAlgebra.SpecialLinear.slFinTwoAd_eq_refl_iff`, `LieAlgebra.SpecialLinear.slFinTwo_lieEquiv_eq_ad`, `LieAlgebra.SpecialLinear.isSimple_slFinTwo`
- `PaperLib.BiHomAlgebra.isSimple_yauTwist`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Graziani, Makhlouf, Menini & Panaite 2015](https://doi.org/10.3842/sigma.2015.086), *BiHom-Associative Algebras, BiHom-Lie Algebras and BiHom-Bialgebras*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [García-Delgado, Salgado & Sánchez-Valenzuela 2020](https://doi.org/10.1016/j.jalgebra.2020.03.005), *On 3-dimensional complex Hom-Lie algebras*; [Calderón & Sánchez 2016](https://doi.org/10.1016/j.geomphys.2016.08.004), *The structure of split regular BiHom-Lie algebras*


### Alternating Unshuffle Contraction, Block-Swap Signs, and Associativity

`PaperLib.Algebra.BiHomLie.Unshuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/Unshuffle.lean) · 14 public theorems · 12 definitions · 857 lines

This module develops combinatorial unshuffle contraction for curried alternating maps over any commutative ring `R`:

1. **Unshuffle evaluation of curried alternating maps** (`AlternatingMap.unshuffleAlternating`): sums `Perm.sign σ • Φ (v ∘ σ ∘ Sum.inl) (v ∘ σ ∘ Sum.inr)` over left cosets `σ : Equiv.Perm.ModSumCongr ιa ιb`, packaged with linear-map functoriality (`AlternatingMap.unshuffleAlternatingLM`, `AlternatingMap.compAlternatingMap_unshuffleAlternating`, `AlternatingMap.unshuffleAlternating_compLinearMap`).
2. **Block-swap symmetry and signs** (`AlternatingMap.flipAlternating`, `AlternatingMap.unshuffleAlternating_domDomCongr_sumComm`, `AlternatingMap.blockSwapEquiv`, `AlternatingMap.sign_blockSwap`): identifies `Equiv.sumComm` with `flipAlternating` and proves that `blockSwapEquiv a b` has sign `(-1) ^ (a * b)`.
3. **Three-fold associativity** (`AlternatingMap.sumCongr₃Hom`, `AlternatingMap.ModSumCongr₃`, `AlternatingMap.unshuffleAlternating_assoc`): establishes associativity of `unshuffleAlternating` across `Equiv.sumAssoc ιa ιb ιc` via three-block coset quotients.

**Main declarations**

- `AlternatingMap.uncurrySumEval`, `AlternatingMap.unshuffleSummand`, `AlternatingMap.unshuffleAlternating`, `AlternatingMap.unshuffleAlternatingLM`, `AlternatingMap.compAlternatingMap_unshuffleAlternating`, `AlternatingMap.unshuffleAlternating_compLinearMap`.
- `AlternatingMap.flipAlternating`, `AlternatingMap.unshuffleAlternating_domDomCongr_sumComm`, `AlternatingMap.blockSwapEquiv`, `AlternatingMap.sign_blockSwap`.
- `AlternatingMap.sumCongr₃Hom`, `AlternatingMap.ModSumCongr₃`, `AlternatingMap.unshuffleAlternating_assoc`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*; [Chevalley & Eilenberg 1948](https://doi.org/10.1090/s0002-9947-1948-0024908-8), *Cohomology theory of Lie groups and Lie algebras*


### Currying and Zero-Arity Identities for Unshuffle Contraction

`PaperLib.Algebra.BiHomLie.UnshuffleCurry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BiHomLie/UnshuffleCurry.lean) · 4 public theorems · 10 definitions · 681 lines

This module establishes the zero-arity reduction formulas and first-argument currying Leibniz law (`AlternatingMap.curryLeft_unshuffleAlternating`) for `AlternatingMap.unshuffleAlternating`, using an explicit Pascal bijection on unshuffle cosets.

**Main declarations**

- `AlternatingMap.curryLeftCodomain`: curries the first argument of the inner alternating map.
- `AlternatingMap.unshuffleAlternating_fin_zero_left`, `AlternatingMap.unshuffleAlternating_fin_zero_right`: zero-arity evaluations.
- `AlternatingMap.curryLeft_unshuffleAlternating`: first-argument currying formula for `unshuffleAlternating`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Nijenhuis & Richardson, Jr. 1967](https://doi.org/10.1512/iumj.1968.17.17005), *Deformations of Lie Algebra Structures*; [Lecomte, Michor & Schicketanz 1992](https://doi.org/10.1016/0022-4049(92)90032-b), *The multigraded Nijenhuis–Richardson algebra, its universal property and applications*


