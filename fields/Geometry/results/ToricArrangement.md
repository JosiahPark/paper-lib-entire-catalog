# Toric Arrangement

Area `PaperLib.Geometry.ToricArrangement` of DeepMind's PaperLib: 3 modules, 163 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 43 | Toric Arrangements in Complex Algebraic Tori: Characters, Subtori, and Complements |
| `Minimality` | 35 | Minimality of Complexified Toric Arrangements, Integral Cohomology, and Sharpness |
| `Transformations` | 85 | Coordinate Permutations, Unimodular Monomial Maps, and Translations of Toric Arrangements |

### Toric Arrangements in Complex Algebraic Tori: Characters, Subtori, and Complements

`PaperLib.Geometry.ToricArrangement.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToricArrangement/Defs.lean) · 43 public theorems · 9 definitions · 382 lines

This module formalizes toric arrangements in the $n$-dimensional complex algebraic torus $(\mathbb{C}^\ast)^n$, represented canonically as the commutative Lie group `(Fin n → ℂ)ˣ` of units of the finite-dimensional commutative Banach algebra `Fin n → ℂ`. Through `Mathlib.Geometry.Manifold.Instances.UnitsOfNormedAlgebra`, `(Fin n → ℂ)ˣ` carries automatic global Hausdorff manifold (`ChartedSpace (Fin n → ℂ) (Fin n → ℂ)ˣ`, `IsManifold 𝓘(𝕜, Fin n → ℂ) r`) and Lie group (`LieGroup 𝓘(𝕜, Fin n → ℂ) r`) instances over every nontrivially normed field `𝕜` with `[NormedAlgebra 𝕜 ℂ]` (covering both smooth real manifolds at `𝕜 = ℝ, r = ∞` and complex analytic manifolds at `𝕜 = ℂ, r = ω`).

**Main declarations**

- `ToricArrangement`: structure packaging `matrix : Matrix (Fin m) (Fin n) ℤ` and `param : Fin m → ℂˣ`.
- `ToricArrangement.evalCharacter`, `ToricArrangement.evalCharacterMonoidHom`, `ToricArrangement.contMDiff_coe_evalCharacter`, `ToricArrangement.contMDiff_evalCharacter`, `ToricArrangement.continuous_evalCharacter`: Laurent monomial character evaluation on `(Fin n → ℂ)ˣ`, its multiplicative homomorphism laws in torus points and additive homomorphism laws in exponent rows, and `C^r` regularity over `𝕜`.
- `ToricArrangement.subtorus`, `ToricArrangement.isClosed_subtorus`, `ToricArrangement.subtorusUnion`, `ToricArrangement.isClosed_subtorusUnion`, `ToricArrangement.complement`, `ToricArrangement.complement_eq_top_of_isEmpty`, `ToricArrangement.isEmpty_complement_of_zero_row`: individual subtori, arrangement union, open complement submanifold, and empty/degenerate-row characterizations.
- `ToricArrangement.IsComplexified`, `ToricArrangement.IsCentered`, `ToricArrangement.IsCentered.isComplexified`, `ToricArrangement.centered`: complexified (unit-circle parameters) and centered (`param = 1`) toric arrangements.

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [De Concini & Procesi 2010](https://doi.org/10.1007/978-0-387-78963-7), *Topics in Hyperplane Arrangements, Polytopes and Box-Splines*; [De Concini & Procesi 2005](https://doi.org/10.1007/s00031-005-0403-3), *On the geometry of toric arrangements*; [Moci 2011](https://doi.org/10.1090/s0002-9947-2011-05491-7), *A Tutte polynomial for toric arrangements*


### Minimality of Complexified Toric Arrangements, Integral Cohomology, and Sharpness

`PaperLib.Geometry.ToricArrangement.Minimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToricArrangement/Minimality.lean) · 35 public theorems · 26 definitions · 1,225 lines

Flags: **1 megatheorem** (stated, not proved) · 12 results depend on megatheorems

This module states the published minimality pillar of d'Antonio and Delucchi for complexified toric arrangements (`ToricArrangement.IsComplexified.isMinimalCWSpace_complement`), derives its standard homotopy, homeomorphism, diffeomorphism, and integral homology/cohomology freeness and torsion-freeness corollaries, and establishes five unconditional base-case and hypothesis-sharpness witnesses under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `IsComplexified.isMinimalCWSpace_complement` — Minimality of complexified toric arrangement complements [d'Antonio & Delucchi 2015]

**Main declarations**

- **Published minimality pillar**:
- `ToricArrangement.IsComplexified.isMinimalCWSpace_complement`: for any complexified toric arrangement `A : ToricArrangement m n` (`‖(A.param i : ℂ)‖ = 1` for all `i`), the complement manifold `A.complement` is a minimal topological space (Giacomo d'Antonio and Emanuele Delucchi, *Minimality of toric arrangements*, J. Eur. Math. Soc. 17 (2015), no. 3, 483–521, Corollary 93).
- **Centered, invariance, and integral cohomology corollaries (`@[megatheorem_corollary]`)**:
- `ToricArrangement.IsCentered.isMinimalCWSpace_complement`, `ToricArrangement.isMinimalCWSpace_complement_centered`: centered complements are minimal.
- `ToricArrangement.IsComplexified.isMinimalCWSpace_of_homotopyEquiv`, `ToricArrangement.IsComplexified.isMinimalCWSpace_of_homeomorph`, `ToricArrangement.IsComplexified.isMinimalCWSpace_of_diffeomorph`, `ToricArrangement.IsCentered.isMinimalCWSpace_of_diffeomorph`: transfer of minimality across homotopy equivalences, homeomorphisms, and `C^r` diffeomorphisms.
- `ToricArrangement.IsComplexified.free_singularHomology_complement_int`, `ToricArrangement.IsComplexified.isTorsionFree_singularHomology_complement_int`, `ToricArrangement.IsComplexified.free_singularCohomology_complement_int`, `ToricArrangement.IsComplexified.isTorsionFree_singularCohomology_complement_int`, `ToricArrangement.IsCentered.free_singularCohomology_complement_int`, `ToricArrangement.IsCentered.isTorsionFree_singularCohomology_complement_int`: freeness and torsion-freeness of integral singular homology and cohomology of complexified and centered complements.
- **Unconditional base cases and hypothesis-sharpness witnesses (under standard Lean axioms)**:
- `ToricArrangement.isMinimalCWSpace_torus`, `ToricArrangement.isMinimalCWSpace_complement_of_isEmpty`: the ambient complex algebraic torus `(Fin n → ℂ)ˣ` and every empty toric arrangement (`m = 0`) are minimal topological spaces.
- `ToricArrangement.isMinimalCWSpace_complement_of_zero_row`: any arrangement with a zero row and unit parameter has empty (hence minimal) complement.
- `ToricArrangement.isMinimalCWComplex_wedgeCircles_two`, `ToricArrangement.puncturedOneTorusArrangement`, `ToricArrangement.isMinimalCWSpace_complement_puncturedOneTorusArrangement`: the figure-eight wedge `S¹ ∨ S¹` is a minimal CW complex and the centered punctured one-torus `ℂˣ \ {1}` is homotopy equivalent to `S¹ ∨ S¹`, hence minimal.
- `ToricArrangement.scaledOneTorusArrangement`, `ToricArrangement.not_isComplexified_scaledOneTorusArrangement`, `ToricArrangement.disjoint_subtorus_scaledOneTorusArrangement_unitTorus`, `ToricArrangement.scaledOneTorusComplementDiffeomorph`, `ToricArrangement.isMinimalCWSpace_complement_scaledOneTorusArrangement`: rank-one non-complexified arrangement `z₁ = 2` in `ℂˣ` whose subtorus misses the compact torus `S¹`, yet whose complement is `C^r` diffeomorphic to the centered punctured one-torus and minimal.
- `ToricArrangement.parallelOneTorusArrangement`, `ToricArrangement.rank_matrix_parallelOneTorusArrangement`, `ToricArrangement.not_isComplexified_parallelOneTorusArrangement`, `ToricArrangement.subtorus_inter_parallelOneTorusArrangement`, `ToricArrangement.not_exists_isCentered_subtorus_equiv_parallelOneTorusArrangement`: non-maximal rank (`1 < 2`) arrangement of two parallel subtori `{1}` and `{2}` in `ℂˣ` that cannot be mapped subtorus-by-subtorus to any centered arrangement by any bijection of `ℂˣ`.

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [De Concini & Procesi 2010](https://doi.org/10.1007/978-0-387-78963-7), *Topics in Hyperplane Arrangements, Polytopes and Box-Splines*; [d'Antonio & Delucchi 2015](https://doi.org/10.4171/jems/508), *Minimality of toric arrangements*; [De Concini & Procesi 2005](https://doi.org/10.1007/s00031-005-0403-3), *On the geometry of toric arrangements*; [Moci 2011](https://doi.org/10.1090/s0002-9947-2011-05491-7), *A Tutte polynomial for toric arrangements*


### Coordinate Permutations, Unimodular Monomial Maps, and Translations of Toric Arrangements

`PaperLib.Geometry.ToricArrangement.Transformations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToricArrangement/Transformations.lean) · 85 public theorems · 14 definitions · 971 lines

This module develops the three Lie-group transformation families on the ambient complex algebraic torus `(Fin n → ℂ)ˣ` that carry toric arrangements to toric arrangements and restrict via `Diffeomorph.restrictOpens` to global `C^r` diffeomorphisms between open complement submanifolds over any nontrivially normed field `𝕜` with `[NormedAlgebra 𝕜 ℂ]` and any regularity `r : ℕ∞ω` (simultaneously covering real smooth diffeomorphisms at `𝕜 = ℝ, r = ∞` and complex analytic biholomorphisms at `𝕜 = ℂ, r = ω`):

1. **Coordinate permutations**: `ToricArrangement.reindexCols` permutes columns of `A.matrix` along `σ : Equiv.Perm (Fin n)` while `ToricArrangement.torusPermDiffeomorph` permutes coordinates on `(Fin n → ℂ)ˣ` and restricts to `ToricArrangement.complementReindexColsDiffeomorph`.
2. **Unimodular monomial coordinate changes**: `ToricArrangement.torusMonomialMap` evaluates the rows of an integer matrix `M : Matrix (Fin n) (Fin n) ℤ`, satisfying functoriality and character pullback along `Matrix.vecMul`. For `U : Matrix.GeneralLinearGroup (Fin n) ℤ`, `ToricArrangement.torusMonomialDiffeomorph` (`z ↦ torusMonomialMap (↑U⁻¹) z`) carries `A` to `A.mulRightGL U` and restricts to `ToricArrangement.complementMulRightGLDiffeomorph`. For `m ≤ n`, `ToricArrangement.blockDiagGL` embeds `GL_m(ℤ)` into `GL_n(ℤ)` as $\mathrm{diag}(H, I)$.
3. **Torus translations, single-coordinate rescaling, and complex roots**: `ToricArrangement.torusTranslateDiffeomorph` (`t ↦ t * g⁻¹`) shifts parameters to `A.translate g` and restricts to `ToricArrangement.complementTranslateDiffeomorph`. `ToricArrangement.coordScale` rescales a single coordinate `j₀ : Fin n` by `γ : ℂˣ`, while `ToricArrangement.exists_unit_zpow_eq` and `ToricArrangement.exists_ne_unit_zpow_eq` establish existence of $d$-th roots in `ℂˣ` for $d \neq 0$ and non-uniqueness when $|d| \ge 2$.

**Main declarations**

- `ToricArrangement.reindexCols`, `ToricArrangement.torusPermDiffeomorph`, `ToricArrangement.complementReindexColsDiffeomorph`: column reindexing and coordinate-permutation diffeomorphisms on `(Fin n → ℂ)ˣ` and `A.complement`.
- `ToricArrangement.torusMonomialMap`, `ToricArrangement.evalCharacter_torusMonomialMap`, `ToricArrangement.torusMonomialMap_mul`, `ToricArrangement.contMDiff_torusMonomialMap`, `ToricArrangement.torusMonomialDiffeomorph`, `ToricArrangement.mulRightGL`, `ToricArrangement.complementMulRightGLDiffeomorph`, `ToricArrangement.blockDiagGL`: monomial maps, unimodular coordinate-change diffeomorphisms, right `GL_n(ℤ)` action, and block-diagonal `GL_m(ℤ) → GL_n(ℤ)` embedding with entrywise matrix formulas.
- `ToricArrangement.translate`, `ToricArrangement.torusTranslateDiffeomorph`, `ToricArrangement.complementTranslateDiffeomorph`, `ToricArrangement.coordScale`, `ToricArrangement.evalCharacter_coordScale`, `ToricArrangement.exists_unit_zpow_eq`, `ToricArrangement.exists_ne_unit_zpow_eq`: torus translations, single-coordinate rescalings, and existence / non-uniqueness of complex integer-power roots in `ℂˣ`.

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [De Concini & Procesi 2010](https://doi.org/10.1007/978-0-387-78963-7), *Topics in Hyperplane Arrangements, Polytopes and Box-Splines*; [De Concini & Procesi 2005](https://doi.org/10.1007/s00031-005-0403-3), *On the geometry of toric arrangements*; [Moci 2011](https://doi.org/10.1090/s0002-9947-2011-05491-7), *A Tutte polynomial for toric arrangements*; [d'Antonio & Delucchi 2015](https://doi.org/10.4171/jems/508), *Minimality of toric arrangements*


