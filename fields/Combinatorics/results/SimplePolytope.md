# Simple Polytope

Area `PaperLib.Combinatorics.SimplePolytope` of DeepMind's PaperLib: 11 modules, 651 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 85 | Combinatorial Simple Polytopes, Eulerian Sphere Closure, Faces, Products, and Standard Models |
| `DelzantChop` | 66 | Unimodular Integer Bases, Delzant $H$-Polytopes, Smooth Face Chops, and Hyperplane Polytopes |
| `FaceVector` | 78 | Face Vectors, `f`-, `h`-, and Bivariate `H`-Polynomials of Simple Polytopes |
| `GTheorem` | 31 | McMullen's $g$-Theorem for Simple Convex Polytopes |
| `GammaPoly` | 80 | `γ`-Polynomials, Unique `γ`-Expansions, and Gal's Conjecture for Simple Polytopes |
| `Homeomorph` | 30 | Standard Simplices, Products of Simplices, and Facet-Preserving Polytope Homeomorphisms |
| `NormalFan` | 62 | Normal Fans and Nerve Rigidity of Simple $H$-Polytopes |
| `Permutohedron` | 45 | Permutohedron γ-Polynomials, Buchstaber's Differential Recursion, and Eulerian Polynomials |
| `ShaveGamma` | 51 | Face-Shaving `f`-, `h`-, `H`-, and `γ`-Polynomials and Cube-Shaving Nonnegativity |
| `Shaving` | 64 | Combinatorial Face Shaving, Cut-Off Polytopes, Flagness, and Cube-Shaving Classes |
| `ShavingSequence` | 59 | Iterated Face Shavings, List-Driven Shaving, and Geometric Hyperplane Shaving Bridge |

### Combinatorial Simple Polytopes, Eulerian Sphere Closure, Faces, Products, and Standard Models

`PaperLib.Combinatorics.SimplePolytope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/Basic.lean) · 85 public theorems · 18 definitions · 1,324 lines

Closure properties of `PreAbstractSimplicialComplex.IsEulerianSphere` under links, injective relabelings, and simplicial joins; core theory of combinatorial simple polytopes (`CombPolytope`, `IsSimpleCombPolytope`, `IsFlagPolytope`), combinatorial equivalences (`CombEquiv`, `IsCombEquiv`), face links (`face`), Cartesian products via joins (`prod`), standard models (`intervalCombPolytope`, `cubeCombPolytope`, `simplexCombPolytope`), and `[Nontrivial]` separation witnesses.

**Main declarations**

- `PreAbstractSimplicialComplex.IsEulerianSphere.link`, `PreAbstractSimplicialComplex.isEulerianSphere_map_iff_of_injective`, `PreAbstractSimplicialComplex.IsEulerianSphere.join`: Eulerian sphere closure.
- `CombPolytope`, `CombPolytope.IsDownwardClosed`, `CombPolytope.toPreAbstractSimplicialComplex`, `CombPolytope.IsSimpleCombPolytope`, `CombPolytope.IsFlagPolytope`, `CombPolytope.isFlagPolytope_iff_isFlag`: polytope nerves, simplicity, and flagness.
- `CombPolytope.mapEquiv`, `CombPolytope.CombEquiv`, `CombPolytope.IsCombEquiv`: facet relabeling and combinatorial equivalence.
- `CombPolytope.FaceFacet`, `CombPolytope.face`, `CombPolytope.prod`, `CombPolytope.IsSimpleCombPolytope.face`, `CombPolytope.IsFlagPolytope.face`, `CombPolytope.IsSimpleCombPolytope.prod`, `CombPolytope.IsFlagPolytope.prod`, `CombPolytope.isCombEquiv_face_prod`: face links and join products.
- `CombPolytope.intervalCombPolytope`, `CombPolytope.cubeCombPolytope`, `CombPolytope.simplexCombPolytope`, `CombPolytope.isSimpleCombPolytope_cubeCombPolytope`, `CombPolytope.isFlagPolytope_cubeCombPolytope`, `CombPolytope.isSimpleCombPolytope_simplexCombPolytope`, `CombPolytope.isFlagPolytope_simplexCombPolytope_iff`, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for combinatorial simple polytopes, Eulerian sphere closure, flag polytopes, faces, products, and standard models. (85 declarations; McMullen 1993; Kalai 1988; Barnette 1971)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [McMullen 1993](https://doi.org/10.1007/bf01244313), *On simple polytopes*; [Kalai 1988](https://doi.org/10.1016/0097-3165(88)90064-7), *A simple way to tell a simple polytope from its graph*; [Barnette 1971](https://doi.org/10.1007/bf02771522), *The minimum number of vertices of a simple polytope*


### Unimodular Integer Bases, Delzant $H$-Polytopes, Smooth Face Chops, and Hyperplane Polytopes

`PaperLib.Combinatorics.SimplePolytope.DelzantChop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/DelzantChop.lean) · 66 public theorems · 18 definitions · 1,446 lines

This module develops unimodular integer bases, Delzant $H$-polytopes (`GeomHPolytope`), their exact bridge to `TauCeti.Toric.IsDelzant`, smooth geometric face chops preserving simplicity and Delzantness while realizing combinatorial shaving, and an affine-hyperplane adapter (`HyperplaneHPolytope`) for polytopes in $\{x : V \to \mathbb{R} \mid \sum_v x_v = c\}$.

**Main declarations**

- `IsUnimodularBasis`, `IsZBasis`, `isUnimodularBasis_iff_abs_det_eq_one`, `isUnimodularBasis_iff_det_eq_one_or_neg_one`, `isUnimodularBasis_pi_single_one`, `isUnimodularBasis_neg_single`, `IsUnimodularBasis.comp_equiv`, `IsUnimodularBasis.update_add_sum`, `IsUnimodularBasis.update_add`, `isZBasis_iff_isUnimodularBasis`, `isUnimodularBasis_iff_exists_basis`.
- `GeomHPolytope.IsDelzantInStdBasis`, `GeomHPolytope.IsDelzantPolytope`, `GeomHPolytope.isDelzantInStdBasis_iff_tauCeti_isDelzant`.
- `GeomHPolytope.chop`, `GeomHPolytope.mem_chop_carrier_iff`, `GeomHPolytope.IsCompactSimpleHPolytope.exists_chop_good`, `GeomHPolytope.IsDelzantInStdBasis.exists_chop_good`.
- `HyperplaneHPolytope`, `HyperplaneHPolytope.toGeomHPolytope`, `HyperplaneHPolytope.nonempty_faceSet_toGeomHPolytope_iff`, `HyperplaneHPolytope.nonempty_faceSet_iff_of_hasCompleteNormalFan`.
- `GeomHPolytope.stdCube`, `GeomHPolytope.isCompactSimpleHPolytope_stdCube`, `GeomHPolytope.isDelzantInStdBasis_stdCube`, and `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unimodular integer bases, Delzant H-polytopes, smooth geometric face chops, and hyperplane polytopes. (66 declarations; Delzant 1988; Brion & Vergne 1997; McMullen 1993)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [McMullen 1993](https://doi.org/10.1007/bf01244313), *On simple polytopes*


### Face Vectors, `f`-, `h`-, and Bivariate `H`-Polynomials of Simple Polytopes

`PaperLib.Combinatorics.SimplePolytope.FaceVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/FaceVector.lean) · 78 public theorems · 7 definitions · 993 lines

Flags: 1 formalization caveat

Enumerative face-polynomial invariants of combinatorial simple polytopes: face vectors (`fVector`), `f`-polynomials (`fPoly`), `h`-vectors and `h`-polynomials (`hVector`, `hPoly`), degree-`n` bivariate homogenization (`homogenizePoly`), homogeneous bivariate `H`-polynomials (`biHPoly`) and their ring evaluations (`evalBiHPoly`), Dehn–Sommerville reciprocity via `PreAbstractSimplicialComplex.IsEulerianSphere`, combinatorial invariance, Cartesian product multiplicativity, standard interval/cube/simplex formulas, and Buchstaber's boundary derivative identities `(∂_α + ∂_t) H(P) = ∑_F H(G_F)`.

**Main declarations**

- `homogenizePoly`, `homogenizePoly_mul`, `rename_swap_homogenizePoly_of_palindromic`, `pderiv_add_pderiv_homogenizePoly`: bivariate homogenization of degree-bounded integer polynomials, swap symmetry, and Buchstaber's total derivative operator `∂_α + ∂_t`.
- `CombPolytope.fVector`, `CombPolytope.fPoly`, `CombPolytope.hPoly`, `CombPolytope.hVector`, `CombPolytope.fPoly_eq_hPoly_comp_add_one`, `CombPolytope.hPoly_eq_fPoly_comp_sub_one`, `CombPolytope.hPoly_eval_one_eq_fVector_zero`: face counts and univariate `f`/`h`-polynomials.
- `CombPolytope.biHPoly`, `CombPolytope.biHPoly_eq_sum_fVector`, `CombPolytope.evalBiHPoly`, `CombPolytope.evalBiHPoly_eq_sum_hVector`, `CombPolytope.evalBiHPoly_eq_sum_fVector`: homogeneous bivariate `H`-polynomial and its evaluation in any commutative ring.
- `CombPolytope.IsSimpleCombPolytope.hVector_sub_eq`, `CombPolytope.IsSimpleCombPolytope.hPoly_reciprocal`, `CombPolytope.IsSimpleCombPolytope.biHPoly_swap`, `CombPolytope.IsSimpleCombPolytope.evalBiHPoly_swap`: Dehn–Sommerville reciprocity.
- `CombPolytope.IsCombEquiv.fVector_eq`, `CombPolytope.IsCombEquiv.fPoly_eq`, `CombPolytope.IsCombEquiv.hPoly_eq`, `CombPolytope.IsCombEquiv.hVector_eq`, `CombPolytope.IsCombEquiv.biHPoly_eq`, `CombPolytope.IsCombEquiv.evalBiHPoly_eq`, `CombPolytope.fPoly_prod`, `CombPolytope.hPoly_prod`, `CombPolytope.biHPoly_prod`, `CombPolytope.evalBiHPoly_prod`: equivalence invariance and product multiplicativity.
- `CombPolytope.fPoly_intervalCombPolytope`, `CombPolytope.hPoly_intervalCombPolytope`, `CombPolytope.fPoly_cubeCombPolytope`, `CombPolytope.hPoly_cubeCombPolytope`, `CombPolytope.biHPoly_cubeCombPolytope`, `CombPolytope.evalBiHPoly_cubeCombPolytope`, `CombPolytope.X_mul_fPoly_simplexCombPolytope`, `CombPolytope.hPoly_simplexCombPolytope`, `CombPolytope.hVector_simplexCombPolytope`, `CombPolytope.hPoly_simplexCombPolytope_sub_one`: standard interval, hypercube, and simplex formulas.
- `CombPolytope.IsSimpleCombPolytope.sum_fPoly_face_singleton`, `CombPolytope.IsSimpleCombPolytope.sum_hPoly_face_singleton`, `CombPolytope.IsSimpleCombPolytope.pderiv_add_pderiv_biHPoly`: Buchstaber's boundary derivative relations.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for face vectors, f-polynomials, h-vectors, h-polynomials, and bivariate H-polynomials of simple polytopes. (78 declarations; Stanley 1980; McMullen 1993; Buchstaber 2008)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Stanley 1980](https://doi.org/10.1016/0001-8708(80)90050-x), *The number of faces of a simplicial convex polytope*; [McMullen 1993](https://doi.org/10.1007/bf01244313), *On simple polytopes*; [Buchstaber 2008](https://doi.org/10.1134/s0081543808040032), *Ring of simple polytopes and differential equations*


### McMullen's $g$-Theorem for Simple Convex Polytopes

`PaperLib.Combinatorics.SimplePolytope.GTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/GTheorem.lean) · 31 public theorems · 3 definitions · 856 lines

Flags: 1 formalization caveat

This module defines Brøndsted's $g$-vector $g_i(f) = \sum_{j = 0}^d (-1)^{i + j} \binom{j}{i} f_j$ and McMullen's numerical conditions (`CombPolytope.IsMcMullenFVector`), proves Barnette's lower bound inequality $f_0 \ge (d - 1) f_{d - 1} - (d + 1)(d - 2)$ and the vertex bound $f_0 \ge d + 1$ strictly under standard Lean axioms, establishes base-case witnesses on standard simplices and hypercubes together with hypothesis-sharpness counterexamples under standard Lean axioms, and records the Billera–Lee–Stanley $g$-theorem pillar (`GeomHPolytope.billera_lee_stanley_g_theorem`) characterizing the $f$-vectors of compact simple $H$-polytopes in $\mathbb{R}^d$ ($d \ge 1$).

**Main declarations**

- **Pure under standard Lean axioms definitions & consequences**:
- `CombPolytope.mcmullenG`, `CombPolytope.mcmullenG_def`, `CombPolytope.mcmullenG_fVector_eq_hVector`, `CombPolytope.mcmullenG_self`, `CombPolytope.mcmullenG_sub_one`, `CombPolytope.f_eq_sum_mcmullenG`, `CombPolytope.f0_eq_sum_mcmullenG`.
- `CombPolytope.IsMcMullenFVector`, `CombPolytope.isMcMullenFVector_def`, `CombPolytope.isMcMullenFVector_iff`, `CombPolytope.IsMcMullenFVector.symm_all`, `CombPolytope.IsMcMullenFVector.g_zero_eq_one`, `CombPolytope.IsMcMullenFVector.g_one_eq`, `CombPolytope.IsMcMullenFVector.g_one_le`, `CombPolytope.IsMcMullenFVector.g_one_le_interior`, `CombPolytope.lowerBound_f0_of_isMcMullenFVector`, `CombPolytope.dim_add_one_le_f0_of_isMcMullenFVector`.
- `GeomHPolytope.fVector`, `GeomHPolytope.fVector_def`, `GeomHPolytope.fVector_stdSimplex`.
- **Base cases and sharpness witnesses (under standard Lean axioms)**:
- `CombPolytope.isMcMullenFVector_simplexCombPolytope`: every standard combinatorial $d$-simplex ($d \ge 1$) satisfies `IsMcMullenFVector d`.
- `CombPolytope.isMcMullenFVector_cubeCombPolytope_four`: the 4-cube satisfies `IsMcMullenFVector 4` with strict Barnette inequality (`not_f0_eq_lowerBound_cube_four`).
- `GeomHPolytope.isMcMullenFVector_stdSimplex`: geometric base case on `stdSimplex d` ($d \ge 1$).
- `CombPolytope.not_isMcMullenFVector_macaulay_violation`: sharpness witness refuting `IsMcMullenFVector 4` when symmetry and unimodality hold but the Macaulay condition fails.
- **Canonical Billera–Lee–Stanley $g$-theorem and corollaries**:
- `GeomHPolytope.billera_lee_stanley_g_theorem`: a function `f : ℕ → ℤ` (with `f k = 0` for `d < k`) satisfies `CombPolytope.IsMcMullenFVector d f` ($d \ge 1$) if and only if there exists a compact simple $H$-polytope `P : GeomHPolytope (Fin m) d` with `∀ k ≤ d, (P.fVector k : ℤ) = f k`.
- `GeomHPolytope.IsCompactSimpleHPolytope.isMcMullenFVector`, `GeomHPolytope.IsCompactSimpleHPolytope.lowerBound_fVector_zero`, `GeomHPolytope.IsCompactSimpleHPolytope.dim_add_one_le_fVector_zero`, `GeomHPolytope.exists_isCompactSimpleHPolytope_of_isMcMullenFVector`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Brondsted's g-vector, McMullen's numerical conditions, Barnette's lower bound theorem, and the Billera-Lee-Stanley g-theorem. (30 declarations; Stanley 1980; Billera & Lee 1981; Billera & Lee 1980; Barnette 1973)
- *theorem, exact match* — Billera-Lee-Stanley g-theorem characterizing f-vectors of simple convex polytopes via McMullen's conditions. (1 declaration; Stanley 1980; Billera & Lee 1981; Billera & Lee 1980)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/0001-8708(80)90050-x), *The number of faces of a simplicial convex polytope*; [Billera & Lee 1981](https://doi.org/10.1016/0097-3165(81)90058-3), *A proof of the sufficiency of McMullen's conditions for f-vectors of simplicial convex polytopes*; [Billera & Lee 1980](https://doi.org/10.1090/s0273-0979-1980-14712-6), *Sufficiency of McMullen’s conditions for f-vectors of simplicial polytopes*; [Barnette 1973](https://doi.org/10.2140/pjm.1973.46.349), *A proof of the lower bound conjecture for convex polytopes*; [Barnette 1971](https://doi.org/10.1007/bf02771522), *The minimum number of vertices of a simple polytope*


### `γ`-Polynomials, Unique `γ`-Expansions, and Gal's Conjecture for Simple Polytopes

`PaperLib.Combinatorics.SimplePolytope.GammaPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/GammaPoly.lean) · 80 public theorems · 8 definitions · 946 lines

Flags: 2 formalization caveats · states conjecture(s)

The `γ`-basis and unique `γ`-expansion of palindromic polynomials (`gammaBasisPoly`, `gammaExpand`, `polyGammaCoeff`, `polyGammaPoly`), its identification with `permutohedronGammaPoly` on Eulerian polynomials `permutohedronEulerianPoly`, the `γ`-vector and `γ`-polynomial of combinatorial simple polytopes (`CombPolytope.gammaVector`, `CombPolytope.gammaPoly`), combinatorial invariance, product multiplicativity, standard interval/cube/simplex evaluations, and the canonical open-conjecture formulation of Gal's nonnegativity conjecture (`CombPolytope.GalConjectureFor`, `CombPolytope.GalConjecture`) following the `Mathlib` `RiemannHypothesis` / `PaperLib/CONJECTURES.md` pattern, together with unconditional low-dimensional (`dim ≤ 3`) and hypercube witnesses and sharp non-flag simplex counterexamples (`γ₁(Δ²) = -1 < 0`).

**Main declarations**

- `gammaBasisPoly`, `gammaExpand`, `polyGammaCoeff`, `polyGammaPoly`, `gammaExpand_injective`, `gammaExpand_polyGammaPoly_of_palindromic`, `eq_polyGammaPoly_of_gammaExpand_eq`: degree-`n` `γ`-basis, expansion map, recursive `γ`-coefficient extraction, and existence/uniqueness of `γ`-expansions for palindromic polynomials.
- `gammaExpand_permutohedronGammaPoly`, `polyGammaPoly_permutohedronEulerianPoly`, `polyGammaCoeff_permutohedronEulerianPoly`, `coeff_permutohedronEulerianPoly_sub`: bridge to permutohedron `γ`-polynomials and Eulerian polynomials from `Permutohedron`.
- `CombPolytope.gammaVector`, `CombPolytope.gammaPoly`, `CombPolytope.eq_gammaPoly_of_gammaExpand_eq`, `CombPolytope.IsSimpleCombPolytope.gammaExpand_gammaPoly`, `CombPolytope.IsSimpleCombPolytope.hPoly_eq_sum_gammaVector`, `CombPolytope.IsSimpleCombPolytope.biHPoly_eq_sum_gammaVector`, `CombPolytope.IsSimpleCombPolytope.evalBiHPoly_eq_sum_gammaVector`, `CombPolytope.IsSimpleCombPolytope.gammaVector_zero`, `CombPolytope.IsSimpleCombPolytope.gammaVector_one`, `CombPolytope.IsSimpleCombPolytope.eval_neg_one_hPoly_even`, `CombPolytope.IsSimpleCombPolytope.eval_neg_one_hPoly_odd`: `γ`-vectors, `γ`-polynomials, univariate/bivariate `γ`-decompositions, and low-degree / `t = -1` evaluations.
- `CombPolytope.IsCombEquiv.gammaVector_eq`, `CombPolytope.IsCombEquiv.gammaPoly_eq`, `CombPolytope.IsSimpleCombPolytope.gammaPoly_prod`, `CombPolytope.IsSimpleCombPolytope.gammaVector_prod_nonneg`, `CombPolytope.gammaPoly_intervalCombPolytope`, `CombPolytope.gammaPoly_cubeCombPolytope`, `CombPolytope.gammaVector_cubeCombPolytope`, `CombPolytope.gammaVector_simplexCombPolytope_one`, `CombPolytope.gammaPoly_simplexCombPolytope_two`, `CombPolytope.gammaVector_simplexCombPolytope_two_one`: invariance, product multiplicativity, and standard cube/simplex evaluations.
- `CombPolytope.GalConjectureFor`, `CombPolytope.GalConjecture`, `CombPolytope.GalConjectureFor.hVector_nonneg`, `CombPolytope.GalConjectureFor.charneyDavis_nonneg`, `CombPolytope.GalConjecture.galConjectureFor`, `CombPolytope.galConjectureFor_of_dim_le_one`, `CombPolytope.galConjectureFor_of_dim_eq_two`, `CombPolytope.galConjectureFor_of_dim_eq_three`, `CombPolytope.galConjectureFor_of_dim_le_three`, `CombPolytope.galConjectureFor_cubeCombPolytope`, `CombPolytope.not_galConjectureFor_simplexCombPolytope_two`, `CombPolytope.exists_galConjectureFor_fin_four`, `CombPolytope.exists_not_galConjectureFor_fin_four`: canonical Gal conjecture predicate, (under standard Lean axioms) conditional corollaries, unconditional low-dimensional/cube witnesses, and sharp non-flag witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for gamma-basis expansions of palindromic polynomials, gamma-vectors of simple polytopes, and Gal's nonnegativity conjecture. (80 declarations; Gal 2005; Postnikov, Reiner & Williams 2008; Volodin 2010)
- *conjecture, exact match* — Object-level Gal nonnegativity property asserting all gamma-vector entries of a combinatorial polytope are nonnegative. (1 declaration; Gal 2005; Postnikov, Reiner & Williams 2008)
- *conjecture, exact match* — Gal's conjecture that every flag simple combinatorial polytope has a nonnegative gamma-vector. (1 declaration; Gal 2005; Postnikov, Reiner & Williams 2008; Volodin 2010)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Gal 2005](https://doi.org/10.1007/s00454-005-1171-5), *Real Root Conjecture Fails for Five- and Higher-Dimensional Spheres*; [Postnikov, Reiner & Williams 2008](https://doi.org/10.4171/dm/248), *Faces of generalized permutohedra*; [Volodin 2010](https://doi.org/10.1070/rm2010v065n01abeh004667), *Cubical realizations of flag nestohedra and proof of Gal's conjecture for them*


### Standard Simplices, Products of Simplices, and Facet-Preserving Polytope Homeomorphisms

`PaperLib.Combinatorics.SimplePolytope.Homeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/Homeomorph.lean) · 30 public theorems · 9 definitions · 1,006 lines

Constructs the standard geometric $n$-simplex `stdSimplex` and finite Cartesian products `prodSimplex` as compact simple facet $H$-polytopes (`GeomHPolytope`), establishes their facet nerves and product homeomorphism, and proves by conical radial induction on face codimension that any two combinatorially equivalent compact simple $H$-polytopes in $\mathbb{R}^n$ are related by a facet-preserving homeomorphism.

**Main declarations**

- `stdSimplex`, `mem_stdSimplex_carrier_iff`, `mem_stdSimplex_facet_castSucc_iff`, `mem_stdSimplex_facet_last_iff`, `mem_geomNerve_stdSimplex_iff`, `geomNerve_stdSimplex`, `isCompactSimpleHPolytope_stdSimplex` (in `GeomHPolytope`): standard geometric $n$-simplex.
- `prodSimplex`, `prodSimplexCoord`, `prodSimplexCarrierHomeomorph`, `prodSimplexCarrierHomeomorph_mem_facet_iff`, `mem_geomNerve_prodSimplex_iff`, `isCompactSimpleHPolytope_prodSimplex`: Cartesian products of standard simplices.
- `IsCompactSimpleHPolytope.exists_activeFacets_eq`, `exists_facetPreserving_homeomorph_of_geomNerve_equiv`: relative interior points and facet-preserving homeomorphisms of combinatorially equivalent compact simple $H$-polytopes.
- `nontrivial_stdSimplex_one_carrier`, `nontrivial_prodSimplex_one_two_carrier`, `exists_facetPreserving_homeomorph_stdSimplex_two_rescale`, `not_isCompactSimpleHPolytope_stdSimplex_zero`, `exists_not_facetPreserving_homeomorph_prodSimplex_one_one`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for standard geometric simplices, Cartesian products of simplices, and facet-preserving polytope homeomorphisms. (30 declarations; McMullen 1993; Kalai 1988; Williamson Hoke 1988)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [McMullen 1993](https://doi.org/10.1007/bf01244313), *On simple polytopes*; [Kalai 1988](https://doi.org/10.1016/0097-3165(88)90064-7), *A simple way to tell a simple polytope from its graph*; [Williamson Hoke 1988](https://doi.org/10.1016/0166-218x(88)90042-x), *Completely unimodal numberings of a simple polytope*


### Normal Fans and Nerve Rigidity of Simple $H$-Polytopes

`PaperLib.Combinatorics.SimplePolytope.NormalFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/NormalFan.lean) · 62 public theorems · 13 definitions · 1,090 lines

This module develops the convex-geometric theory of facet $H$-polytopes in $\mathbb{R}^n$, vertex representations of faces, completeness of outer normal fans, and normal-fan nerve rigidity for compact simple facet $H$-polytopes.

**Main declarations**

- `GeomHPolytope`: pure-data facet $H$-polytope `(normal, bound)` in `Fin n → ℝ`, with `carrier`, `facet`, `faceSet`, `strictInterior`, `activeFacets`, `geomNerve`, `vertices`, and `rescale`.
- `GeomHPolytope.normalCone`, `GeomHPolytope.inNormalCone`, `GeomHPolytope.HasCompleteNormalFan`, `GeomHPolytope.IsCompactSimpleHPolytope`: outer normal cones, complete normal fans, and compact simple facet $H$-polytopes.
- `GeomHPolytope.IsCompactSimpleHPolytope.faceSet_eq_convexHull_vertices`, `GeomHPolytope.IsCompactSimpleHPolytope.carrier_eq_convexHull_vertices`, `GeomHPolytope.IsCompactSimpleHPolytope.faceSet_eq_singleton`, `GeomHPolytope.IsCompactSimpleHPolytope.isMaxOn_sum_normal`, `GeomHPolytope.IsCompactSimpleHPolytope.hasCompleteVertexNormalFan`, `GeomHPolytope.IsCompactSimpleHPolytope.hasCompleteNormalFan`: vertex representation, unique vertex maximizers, and completeness of the normal fan of any compact simple $H$-polytope.
- `GeomHPolytope.geomNerve_eq_of_hasCompleteNormalFan_of_eq_normal`, `GeomHPolytope.geomNerve_eq_of_hasCompleteNormalFan`, `GeomHPolytope.nonempty_faceSet_iff_of_hasCompleteNormalFan`, `GeomHPolytope.IsCompactSimpleHPolytope.geomNerve_eq_of_normal_proportional`: nerve rigidity from equal or positively proportional outer normals, complete normal fan, and nerve containment.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for facet H-polytopes, vertex representations of faces, complete outer normal fans, and normal-fan nerve rigidity. (62 declarations; McMullen 1993; Brion & Vergne 1997; Kalai 1988)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [McMullen 1993](https://doi.org/10.1007/bf01244313), *On simple polytopes*; [Brion & Vergne 1997](https://doi.org/10.1090/s0894-0347-97-00229-4), *Lattice points in simple polytopes*; [Kalai 1988](https://doi.org/10.1016/0097-3165(88)90064-7), *A simple way to tell a simple polytope from its graph*


### Permutohedron γ-Polynomials, Buchstaber's Differential Recursion, and Eulerian Polynomials

`PaperLib.Combinatorics.SimplePolytope.Permutohedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/Permutohedron.lean) · 45 public theorems · 3 definitions · 683 lines

This module develops the $\gamma$-numbers and $\gamma$-polynomials of the $n$-dimensional permutohedron $Pe^n$, Buchstaber's differential recursion, positivity of $\gamma_i(Pe^n)$ (Gal's conjecture for permutohedra), Frobenius's differential recurrence for the $(n + 1)$-st Eulerian polynomial, and the exact $\gamma$-basis expansion identifying $\sum_{i=0}^{\lfloor n/2 \rfloor} \gamma_i(Pe^n) t^i (1 + t)^{n - 2i}$ with the Eulerian polynomial $A_{n+1}(t)$.

**Main declarations**

- `permutohedronGamma`, `permutohedronGamma_eq_zero_of_gt`, `permutohedronGamma_pos`, `permutohedronGamma_nonneg`, `permutohedronGamma_eq_zero_iff`, `permutohedronGamma_pos_iff`, `permutohedronGamma_one_eq`: the permutohedron $\gamma$-vector $\gamma_i(Pe^n)$ defined via the Buchstaber--Foata--Strehl recurrence in $\mathbb{Z}$, vanishing for $i > \lfloor n/2 \rfloor$, strict positivity for $0 \le i \le \lfloor n/2 \rfloor$, and closed form at $i = 1$.
- `permutohedronGammaPoly`, `coeff_permutohedronGammaPoly`, `coeff_permutohedronGammaPoly_nonneg`, `natDegree_permutohedronGammaPoly`, `permutohedronGammaPoly_zero`, `permutohedronGammaPoly_one`, `permutohedronGammaPoly_two`, `permutohedronGammaPoly_three`, `permutohedronGammaPoly_succ`: the univariate $\gamma$-polynomial $\gamma(Pe^n)(\tau) \in \mathbb{Z}[\tau]$, low-dimensional evaluations ($0 \le n \le 4$), and Buchstaber's differential recursion.
- `permutohedronEulerianPoly`, `permutohedronEulerianPoly_eq_eulerianPoly`, `permutohedronEulerianPoly_eq_sum_perm_descentCount`, `permutohedronEulerianPoly_succ`: the $(n + 1)$-st Eulerian polynomial $A_{n+1}(t) \in \mathbb{Z}[t]$ built on `Nat.eulerianNumber`, its bridge to `Equiv.Perm.eulerianPoly` and permutation descent/excedance counts, and Frobenius's differential recurrence.
- `sum_permutohedronGamma_mul_X_pow_mul_one_add_X_pow`, `sum_permutohedronGamma_mul_two_pow`: the exact $\gamma$-basis expansion of `permutohedronEulerianPoly n` and the $(n + 1)!$ specialization at $t = 1$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for permutohedron gamma-polynomials, Buchstaber's differential recursion, Eulerian polynomials, and gamma-positivity. (45 declarations; Postnikov, Reiner & Williams 2008; Buchstaber 2008; Gal 2005)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Postnikov, Reiner & Williams 2008](https://doi.org/10.4171/dm/248), *Faces of generalized permutohedra*; [Buchstaber 2008](https://doi.org/10.1134/s0081543808040032), *Ring of simple polytopes and differential equations*; [Gal 2005](https://doi.org/10.1007/s00454-005-1171-5), *Real Root Conjecture Fails for Five- and Higher-Dimensional Spheres*


### Face-Shaving `f`-, `h`-, `H`-, and `γ`-Polynomials and Cube-Shaving Nonnegativity

`PaperLib.Combinatorics.SimplePolytope.ShaveGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/ShaveGamma.lean) · 51 public theorems · 0 definitions · 822 lines

Exact enumerative polynomial transformation formulas under combinatorial face shaving (`CombPolytope.shaveFace`) for `f`-vectors, `f`-polynomials, `h`-polynomials, homogeneous bivariate `H`-polynomials (and their ring evaluations), and `γ`-polynomials of simple combinatorial polytopes; the codimension-`2` shaving increment `γ(Shave(P, σ))(τ) = γ(P)(τ) + τ · γ(P.face σ)(τ)` and coefficientwise monotonicity; nonnegativity of `γ`-vectors (`GalConjectureFor`) and monotonicity under codimension-`2` shavings on the cube-shaving class `InCubeShavingClass` (`𝒫^cube`); and concrete positive and sharp higher-codimension counterexample witnesses on `I³` and `I⁴`.

**Main declarations**

- `CombPolytope.biHPoly_simplexCombPolytope`, `CombPolytope.evalBiHPoly_simplexCombPolytope`, `CombPolytope.fPoly_face_eq_sum_superset`, `CombPolytope.fPoly_face_empty`, `CombPolytope.fPoly_face_map_some_shaveFace`: simplex bivariate `H`-polynomials and face-link `f`-polynomial decomposition under shaving.
- `CombPolytope.fPoly_shaveFace`, `CombPolytope.IsSimpleCombPolytope.fPoly_shaveFace`, `CombPolytope.fPoly_shaveFace_eq_add_mul_sub_one`, `CombPolytope.fVector_shaveFace`, `CombPolytope.IsSimpleCombPolytope.fVector_shaveFace`, `CombPolytope.hPoly_shaveFace`, `CombPolytope.IsSimpleCombPolytope.hPoly_shaveFace`, `CombPolytope.biHPoly_shaveFace`, `CombPolytope.IsSimpleCombPolytope.biHPoly_shaveFace`, `CombPolytope.evalBiHPoly_shaveFace`, `CombPolytope.IsSimpleCombPolytope.evalBiHPoly_shaveFace`, `CombPolytope.IsSimpleCombPolytope.gammaPoly_shaveFace`: general codimension `≥ 2` shaving transformation formulas for `f`-, `h`-, `H`-, and `γ`-polynomials.
- `CombPolytope.hPoly_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.hPoly_shaveFace_of_card_eq_two`, `CombPolytope.biHPoly_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.biHPoly_shaveFace_of_card_eq_two`, `CombPolytope.evalBiHPoly_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.evalBiHPoly_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.gammaPoly_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.gammaVector_shaveFace_zero_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.gammaVector_shaveFace_succ_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.gammaVector_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.gammaVector_le_shaveFace_of_card_eq_two`, `CombPolytope.IsSimpleCombPolytope.galConjectureFor_shaveFace_of_card_eq_two`: codimension-`2` shaving increment formulas and coefficientwise monotonicity.
- `CombPolytope.InCubeShavingClass.gammaVector_nonneg`, `CombPolytope.InCubeShavingClass.coeff_gammaPoly_nonneg`, `CombPolytope.InCubeShavingClass.galConjectureFor`, `CombPolytope.InCubeShavingClass.hVector_nonneg`, `CombPolytope.InCubeShavingClass.charneyDavis_nonneg`, `CombPolytope.IsObtainedByCodimTwoShavings.inCubeShavingClass`, `CombPolytope.IsObtainedByCodimTwoShavings.gammaVector_le`, `CombPolytope.IsRawCodimTwoShaving.inCubeShavingClass`, `CombPolytope.IsRawCodimTwoShaving.gammaVector_le`, `CombPolytope.IsCodimTwoShaveList.gammaVector_le`, `CombPolytope.GalConjecture.gammaVector_le_of_isObtainedByCodimTwoShavings`: `γ`-nonnegativity and codimension-`2` shaving monotonicity on `\mathcal{P}^{cube}`.
- `CombPolytope.IsSimpleCombPolytope.gammaPoly_eq_one_of_dim_le_one`, `CombPolytope.gammaPoly_shaveFace_cubeCombPolytope_three_edge`, `CombPolytope.gammaVector_shaveFace_cubeCombPolytope_three_edge_pos`, `CombPolytope.gammaVector_cubeCombPolytope_three_lt_shaveFace_edge`, `CombPolytope.gammaPoly_shaveFace_cubeCombPolytope_four_vertex`, `CombPolytope.not_galConjectureFor_shaveFace_cubeCombPolytope_four_vertex`: positive edge-shaved `3`-cube witness (`γ = 1 + τ`) and sharp vertex-shaved `4`-cube counterexample (`γ = 1 + τ - τ²`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for face-shaving transformation laws for f-, h-, bivariate H-, and gamma-polynomials and cube-shaving gamma-nonnegativity. (51 declarations; Buchstaber 2008; Buchstaber & Volodin 2011; Gal 2005)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Buchstaber 2008](https://doi.org/10.1134/s0081543808040032), *Ring of simple polytopes and differential equations*; [Buchstaber & Volodin 2011](https://doi.org/10.1070/im2011v075n06abeh002566), *Sharp upper and lower bounds for nestohedra*; [Gal 2005](https://doi.org/10.1007/s00454-005-1171-5), *Real Root Conjecture Fails for Five- and Higher-Dimensional Spheres*


### Combinatorial Face Shaving, Cut-Off Polytopes, Flagness, and Cube-Shaving Classes

`PaperLib.Combinatorics.SimplePolytope.Shaving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/Shaving.lean) · 64 public theorems · 11 definitions · 1,481 lines

Combinatorial face shaving (`CombPolytope.shaveFace`) on facet-intersection nerves of simple combinatorial polytopes, the combinatorial cut-off piece (`CombPolytope.shaveCutOff`), face-link classifications (`face {none}`, `face (insertNone I)`, `face (I.map some)`), preservation of simplicity via the Eulerian sphere link condition, preservation of flagness under codimension-`2` shavings with a sharp `3`-cube vertex-shaving counterexample, congruence under combinatorial equivalences and Cartesian products, and the iterated codimension-`2` cube-shaving classes `IsObtainedByCodimTwoShavings`, `IsRawCubeShaving`, and `InCubeShavingClass`.

**Main declarations**

- `CombPolytope.shaveFace`, `shaveFace_def`, `dim_shaveFace`, `mem_nerve_shaveFace_iff`, `mem_nerve_shaveFace_map_some_iff`, `mem_nerve_shaveFace_insert_none_iff`, `IsDownwardClosed.shaveFace`, `shaveFace_mapEquiv`, `IsCombEquiv.shaveFace`.
- `CombPolytope.isCutOffFacet`, `CutOffFacet`, `shaveCutOff`, `shaveCutOff_def`, `isCombEquiv_shaveCutOff_prod_simplex`.
- `CombPolytope.isCombEquiv_face_insertNone_shaveFace`, `isCombEquiv_face_insertNone_shaveFace_of_sdiff_card_eq_one`, `isCombEquiv_face_singleton_none_shaveFace`, `IsSimpleCombPolytope.isCombEquiv_face_singleton_none_shaveFace`.
- `CombPolytope.IsSimpleCombPolytope.shaveFace`, `IsFlagPolytope.shaveFace`, `not_isFlagPolytope_shaveFace_cubeCombPolytope_three_vertex`.
- `CombPolytope.isCombEquiv_shaveFace_prod_left`, `isCombEquiv_shaveFace_prod_right`, `isCombEquiv_face_map_some_shaveFace_of_union_notMem`, `isCombEquiv_face_map_some_shaveFace_of_sdiff_card_eq_one`, `isCombEquiv_face_map_some_shaveFace_of_two_le_sdiff_card`.
- `CombPolytope.IsObtainedByCodimTwoShavings`, `IsRawCubeShaving`, `InCubeShavingClass`, `InCubeShavingClass.isSimpleCombPolytope`, `InCubeShavingClass.isFlagPolytope`, `InCubeShavingClass.prod`, `InCubeShavingClass.face`, and `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for combinatorial face shaving on facet-intersection nerves, cut-off polytopes, flagness preservation, and cube-shaving classes. (64 declarations; Buchstaber 2008; Erokhovets 2008; Buchstaber & Volodin 2011)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Buchstaber 2008](https://doi.org/10.1134/s0081543808040032), *Ring of simple polytopes and differential equations*; [Erokhovets 2008](https://doi.org/10.1070/rm2008v063n05abeh004565), *Buchstaber invariant of simple polytopes*; [Buchstaber & Volodin 2011](https://doi.org/10.1070/im2011v075n06abeh002566), *Sharp upper and lower bounds for nestohedra*


### Iterated Face Shavings, List-Driven Shaving, and Geometric Hyperplane Shaving Bridge

`PaperLib.Combinatorics.SimplePolytope.ShavingSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimplePolytope/ShavingSequence.lean) · 59 public theorems · 13 definitions · 739 lines

General iterated combinatorial face-shaving relations (`CombPolytope.IsRawFaceShaving`, `CombPolytope.IsObtainedByFaceShavings`), raw codimension-`2` shaving chains (`CombPolytope.IsRawCodimTwoShaving`) with bridges to `CombPolytope.IsObtainedByCodimTwoShavings`, `CombPolytope.IsRawCubeShaving`, and `CombPolytope.InCubeShavingClass` from `Shaving.lean`, explicit list-driven iterated shaving (`CombPolytope.shaveFaceList`, `CombPolytope.IsAdmissibleShaveList`, `CombPolytope.IsCodimTwoShaveList`), and the geometric hyperplane shaving bridge (`CombPolytope.geomShaveCarrier`, `CombPolytope.geomShaveFacet`, `CombPolytope.geomShaveFaceSet`, `CombPolytope.nonempty_geomShaveFaceSet_iff_mem_nerve_shaveFace`).

**Main declarations**

- `CombPolytope.IsRawFaceShaving`, `CombPolytope.IsObtainedByFaceShavings`, `CombPolytope.isObtainedByFaceShavings_def`, `CombPolytope.isObtainedByFaceShavings_iff`, `CombPolytope.IsObtainedByFaceShavings.trans`, `CombPolytope.IsObtainedByFaceShavings.isSimpleCombPolytope`: general iterated face-shaving relations (codimension `≥ 2`).
- `CombPolytope.IsRawCodimTwoShaving`, `CombPolytope.IsRawCodimTwoShaving.isRawFaceShaving`, `CombPolytope.IsRawCodimTwoShaving.isObtainedByCodimTwoShavings`, `CombPolytope.IsObtainedByCodimTwoShavings.isObtainedByFaceShavings`, `CombPolytope.IsRawCubeShaving.isRawCodimTwoShaving`, `CombPolytope.InCubeShavingClass.isObtainedByFaceShavings`: raw codimension-`2` shaving chains and bridges to `IsObtainedByCodimTwoShavings` / `InCubeShavingClass`.
- `CombPolytope.ShaveFaceListCarrier`, `CombPolytope.shaveFaceListAux`, `CombPolytope.shaveFaceList`, `CombPolytope.IsAdmissibleShaveList`, `CombPolytope.IsCodimTwoShaveList`, `CombPolytope.isCombEquiv_shaveFaceListAux`, `CombPolytope.IsCodimTwoShaveList.inCubeShavingClass`: explicit list-indexed iterated shaving and relabeling invariance.
- `CombPolytope.geomShaveCarrier`, `CombPolytope.geomShaveFacet`, `CombPolytope.geomShaveFaceSet`, `CombPolytope.nonempty_geomShaveFaceSet_iff_mem_nerve_shaveFace`: geometric hyperplane shaving and its combinatorial facet-intersection equivalence.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for iterated combinatorial face shavings, codimension-two shaving chains, and geometric hyperplane shaving bridges. (59 declarations; Buchstaber 2008; Erokhovets 2008; Buchstaber & Volodin 2011)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Buchstaber 2008](https://doi.org/10.1134/s0081543808040032), *Ring of simple polytopes and differential equations*; [Erokhovets 2008](https://doi.org/10.1070/rm2008v063n05abeh004565), *Buchstaber invariant of simple polytopes*; [Buchstaber & Volodin 2011](https://doi.org/10.1070/im2011v075n06abeh002566), *Sharp upper and lower bounds for nestohedra*


