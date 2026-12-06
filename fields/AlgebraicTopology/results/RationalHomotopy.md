# Rational Homotopy

Area `PaperLib.AlgebraicTopology.RationalHomotopy` of DeepMind's PaperLib: 21 modules, 919 public theorems, 309 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChevalleyEilenbergDuality` | 18 | Connected Differential Graded Lie Algebras and Chevalley–Eilenberg CDGA Duality |
| `CochainCdga` | 32 | Cochain CDGAs, Minimal Sullivan Algebras, and Homogeneous Nilpotence Filtration |
| `EllipticDichotomy` | 36 | Friedlander–Halperin Euler Characteristic Dichotomy for Elliptic Spaces |
| `EllipticSpace` | 136 | Rational Homotopy Invariants, Rationally Elliptic Spaces, and the Hilali Conjecture |
| `Halperin` | 57 | Complete-Intersection Quotients and Halperin's Parity Theorem |
| `HomotopyGrowth` | 103 | Cumulative Homotopy Ranks and the Elliptic–Hyperbolic Growth Dichotomy |
| `MinimalSullivanModel` | 1 | Inductive Hirsch Tower and Existence of Minimal Sullivan Models |
| `PoincareSeries` | 77 | Graded Vector Spaces, Hilbert–Poincaré Polynomials, and Künneth Convolution |
| `PolynomialDeRham` | 35 | Sullivan's Simplicial Polynomial de Rham Forms $A_{\mathrm{PL}}$ and Simplicial Extendability |
| `PolynomialPoincare` | 5 | Polynomial Poincaré Lemma for Simplicial Polynomial de Rham Forms $(A_{\mathrm{PL}})_n$ |
| `RationalHomotopyStability` | 5 | Rational Homotopy Spaces and Contractible Vanishing |
| `Rationalization/Basic` | 40 | Rationalization of Abelian Groups |
| `Rationalization/FieldEquiv` | 23 | Field Homology Equivalences and Künneth Betti Numbers |
| `Rationalization/Hurewicz` | 25 | Flat Base Change on Singular Homology and Rationalized Hurewicz Maps |
| `SphereHomotopy` | 88 | Rational Homology and Homotopy Invariants of Spheres, Tori, and $\mathbb{RP}^2$ |
| `SphereProjective` | 32 | Explicit Sullivan Algebras of Spheres and Complex Projective Spaces |
| `SphereProjectiveModels` | 7 | Explicit Minimal Sullivan Models and Formality of Spheres and Complex Projective Spaces |
| `StringTopology` | 89 | String Topology: Free Loop Spaces, Vigué-Poirrier–Sullivan Models, and BV Algebras |
| `SullivanAlgebra` | 80 | Minimal Sullivan Algebras and Two-Stage Differentials |
| `SullivanQuillenDuality` | 11 | Topological Polynomial de Rham Forms, Intrinsic Formality, and Sharpness Witnesses |
| `WhiteheadSerre` | 19 | Fiber-Acyclic Serre Fibrations, Torsion Eilenberg--Mac Lane Spaces, and Whitehead--Serre |

### Connected Differential Graded Lie Algebras and Chevalley–Eilenberg CDGA Duality

`PaperLib.AlgebraicTopology.RationalHomotopy.ChevalleyEilenbergDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/ChevalleyEilenbergDuality.lean) · 18 public theorems · 30 definitions · 1,471 lines

This module formalizes connected homologically graded differential graded Lie algebras (`RationalHomotopy.DGLieAlgebra`), their homology (`RationalHomotopy.dgLieHomology`), and the Chevalley–Eilenberg cochain CDGA functor $\mathcal{C}^*(L) = (\Lambda (sL)^\vee, d_1 + d_2)$ (`RationalHomotopy.chevalleyEilenbergCdga`) on finite-type connected DGLAs over fields of characteristic zero, proving $d^2 = 0$ and the minimality characterization $\text{minimal} \iff \partial = 0$ (`RationalHomotopy.chevalleyEilenberg_d_sq_eq_zero`), following Quillen (*Ann. of Math.* 90 (1969), 205–295) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, §§21–23, Proposition 23.1).

**Main declarations**

- `RationalHomotopy.DGLieAlgebra`, `RationalHomotopy.IsFiniteTypeDGLA`, `RationalHomotopy.dgLieHomology`: connected rational DGLAs $L = \bigoplus_{k \ge 1} L_k$ built on `TauCeti.IsDGLieAlgebra`.
- `RationalHomotopy.chevalleyEilenbergCdga`, `RationalHomotopy.chevalleyEilenberg_d_sq_eq_zero`, `RationalHomotopy.chevalleyEilenbergMinimalAlgebra`: Chevalley–Eilenberg cochain CDGA $(\Lambda(sL)^\vee, d_1 + d_2)$, proof of $(d_1 + d_2)^2 = 0$ via graded Leibniz and cyclic Jacobi, and equivalence between Sullivan minimality and vanishing linear differential $\partial = 0$.

**Literature-linked results**

- *theorem, exact match* — Degree-1 homogeneity, decomposability of quadratic differential, d^2 = 0, and minimal Sullivan algebra structure on C*(L). (4 declarations; Félix, Halperin & Thomas 2001; Quillen 1969)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Quillen 1969](https://doi.org/10.2307/1970725), *Rational Homotopy Theory*


### Cochain CDGAs, Minimal Sullivan Algebras, and Homogeneous Nilpotence Filtration

`PaperLib.AlgebraicTopology.RationalHomotopy.CochainCdga` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/CochainCdga.lean) · 32 public theorems · 33 definitions · 1,174 lines

This module establishes the foundational carrier structures and homological algebra of commutative differential graded algebras (`CochainCDGA`), quasi-isomorphisms (`QuasiIso`), formal CDGAs (`IsFormalCdga`), homogeneous Sullivan nilpotence filtrations (`sullivanFiltration`, `IsSullivanNilpotent`), and minimal Sullivan algebras (`MinimalSullivanAlgebra`, `SullivanModel`), following Sullivan (1977) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, §§10–12). It also proves automatic Sullivan nilpotence in the simply connected case ($V^{\le 1} = 0$) and exhibits the non-nilpotent Chevalley–Eilenberg minimal algebra of $\mathfrak{so}(3)$ showing sharpness of the Sullivan nilpotence condition when $V^1 \ne 0$.

**Main declarations**

- `RationalHomotopy.CochainCDGA`, `RationalHomotopy.cohomology`, `RationalHomotopy.IsUnitCohomologyZero`, `RationalHomotopy.IsQuasiIso`, `RationalHomotopy.QuasiIso`, `RationalHomotopy.cohomologyCdga`.
- `RationalHomotopy.sullivanFiltration`, `RationalHomotopy.IsSullivanNilpotent`, `RationalHomotopy.isSullivanNilpotent_of_piece_le_one_eq_bot`.
- `RationalHomotopy.MinimalSullivanAlgebra`, `RationalHomotopy.SullivanModel`, `RationalHomotopy.IsFormalCdga`, `RationalHomotopy.cdgaGradedLift`, `RationalHomotopy.cdgaDGLift`.
- `RationalHomotopy.soThree_minimal_not_sullivanNilpotent`: sharpness of Sullivan nilpotence on degree-`1` generators.

**Literature-linked results**

- *theorem, exact match* — Nilpotence criterion for connected CDGAs (piece &lt;= 1 trivial), two-stage nilpotence, and minimal non-nilpotent SO(3)-type witness. (4 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### Friedlander–Halperin Euler Characteristic Dichotomy for Elliptic Spaces

`PaperLib.AlgebraicTopology.RationalHomotopy.EllipticDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/EllipticDichotomy.lean) · 36 public theorems · 7 definitions · 844 lines

Flags: **1 megatheorem** (stated, not proved) · 11 results depend on megatheorems

This module states the Friedlander–Halperin Euler characteristic dichotomy for simply connected rationally elliptic topological spaces as a canonical missing-pillar megatheorem together with its `@[megatheorem_corollary]` consequences, alongside unconditional base cases and sharpness obstructions proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `elliptic_euler_dichotomy` — Friedlander–Halperin Euler characteristic dichotomy [Félix, Halperin & Thomas 2001; Friedlander & Halperin 1979]

**Main results**

- `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_of_contractibleSpace`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_punit`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_real`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_circle`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_fin_circle`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_of_isRationalSphere`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_prod_isRationalSphere`, `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_of_halperin_presentation`: unconditional base cases under standard Lean axioms.
- `PaperLib.RationalHomotopy.not_simplyConnectedSpace_wedgeCircleBool`, `PaperLib.RationalHomotopy.bettiNumber_rat_wedgeCircleBool`, `PaperLib.RationalHomotopy.hasFiniteRationalHomology_wedgeCircleBool`, `PaperLib.RationalHomotopy.homotopicalBettiNumber_wedgeCircleBool`, `PaperLib.RationalHomotopy.hasFiniteRationalHomotopy_wedgeCircleBool`, `PaperLib.RationalHomotopy.not_isRationallyElliptic_wedgeCircleBool`, `PaperLib.RationalHomotopy.poincarePoly_wedgeCircleBool`, `PaperLib.RationalHomotopy.homotopicalPoincarePoly_wedgeCircleBool`, `PaperLib.RationalHomotopy.rationalEulerChar_wedgeCircleBool`, `PaperLib.RationalHomotopy.homotopicalEulerChar_wedgeCircleBool`, `PaperLib.RationalHomotopy.not_elliptic_euler_dichotomy_wedgeCircleBool`: unconditional sharpness witness on $S^1 \vee S^1$ showing that homotopy-simplicity and simple connectedness cannot be dropped (finite rational homology and finite abelianized rational homotopy hold, yet nonabelian $\pi_1 \cong F_2$ obstructs rational ellipticity and the dichotomy).
- `PaperLib.RationalHomotopy.simplyConnectedSpace_wedgeSphereThreeBool`, `PaperLib.RationalHomotopy.bettiNumber_rat_wedgeSphereThreeBool`, `PaperLib.RationalHomotopy.hasFiniteRationalHomology_wedgeSphereThreeBool`, `PaperLib.RationalHomotopy.poincarePoly_wedgeSphereThreeBool`, `PaperLib.RationalHomotopy.rationalEulerChar_wedgeSphereThreeBool`, `PaperLib.RationalHomotopy.not_euler_nonneg_wedgeSphereThreeBool`: unconditional sharpness witness on $S^3 \vee S^3$ showing that finite rational homotopy cannot be omitted even for simply connected spaces with finite rational homology.
- `PaperLib.RationalHomotopy.elliptic_euler_dichotomy`: canonical `megatheorem` (Félix–Halperin–Thomas 2001, Proposition 32.10; Friedlander–Halperin 1979, Theorem 1.2 / Corollary 1.3).
- `PaperLib.RationalHomotopy.elliptic_euler_dichotomy_dual`, `PaperLib.RationalHomotopy.rationalEulerChar_nonneg_of_elliptic`, `PaperLib.RationalHomotopy.homotopicalEulerChar_nonpos_of_elliptic`, `PaperLib.RationalHomotopy.homotopicalEulerChar_le_rationalEulerChar_of_elliptic`, `PaperLib.RationalHomotopy.rationalEulerChar_pos_iff_homotopicalEulerChar_eq_zero`, `PaperLib.RationalHomotopy.homotopicalEulerChar_lt_zero_iff_rationalEulerChar_eq_zero`, `PaperLib.RationalHomotopy.eval_neg_one_poincarePoly_nonneg_of_elliptic`, `PaperLib.RationalHomotopy.eval_neg_one_homotopicalPoincarePoly_nonpos_of_elliptic`, `PaperLib.RationalHomotopy.eval_neg_one_homotopicalPoincarePoly_le_poincarePoly_of_elliptic`, `PaperLib.RationalHomotopy.eval_neg_one_poincarePoly_pos_iff_of_elliptic`, `PaperLib.RationalHomotopy.eval_neg_one_homotopicalPoincarePoly_lt_zero_iff_of_elliptic`: `@[megatheorem_corollary]` consequences and `eval (-1)` polynomial forms.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Friedlander-Halperin Euler characteristic dichotomy: every simply connected rationally elliptic space satisfies chi(X) >= 0, chi^pi(X) &lt;= 0, and chi(X) > 0 iff chi^pi(X) = 0. (1 declaration; Félix, Halperin & Thomas 2001; Friedlander & Halperin 1979)
- *theorem, exact match* — Corollaries of the Friedlander-Halperin dichotomy, unconditional spherical/Halperin-presentation cases, and sharpness witnesses S^1 v S^1 (not_isRationallyElliptic_wedgeCircleBool, not_elliptic_euler_dichotomy_wedgeCircleBool: finite rational homology and abelianized rational homotopy, but nonabelian pi_1 = F_2 fails homotopy-simplicity and simple connectedness) and S^3 v S^3. (10 declarations; Félix, Halperin & Thomas 2001; Friedlander & Halperin 1979)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Friedlander & Halperin 1979](https://doi.org/10.1007/bf01390029), *An arithmetic characterization of the rational homotopy groups of certain spaces*


### Rational Homotopy Invariants, Rationally Elliptic Spaces, and the Hilali Conjecture

`PaperLib.AlgebraicTopology.RationalHomotopy.EllipticSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/EllipticSpace.lean) · 136 public theorems · 18 definitions · 1,370 lines

Flags: 7 formalization caveats · states conjecture(s)

Topological rational homotopy invariants of spaces `X : Type`: homotopical Betti numbers `dim_ℚ (π_n(X) ⊗ ℚ)` (`π₁` abelianized), finite rational homology/homotopy predicates, rationally elliptic spaces (path-connected, homotopy-simple, with finite rational homology and finite rational homotopy), Poincaré and homotopical Poincaré polynomials, total Betti numbers, rational and homotopical Euler characteristics, weak-homotopy invariance, product/power formulas, contractible evaluations, positive/negative witnesses, and the canonical open `HilaliConjecture`.

**Main definitions**

- `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber`: degreewise rational homotopy dimension.
- `PaperLib.AlgebraicTopology.RationalHomotopy.HasFiniteRationalHomology`, `PaperLib.AlgebraicTopology.RationalHomotopy.HasFiniteRationalHomotopy`, `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationallyElliptic`: rational finiteness predicates and rational ellipticity.
- `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalPoincarePoly`, `PaperLib.AlgebraicTopology.RationalHomotopy.totalRationalBetti`, `PaperLib.AlgebraicTopology.RationalHomotopy.totalHomotopicalBetti`, `PaperLib.AlgebraicTopology.RationalHomotopy.rationalEulerChar`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalEulerChar`: global rational invariants.
- `PaperLib.AlgebraicTopology.RationalHomotopy.HilaliConjectureFor`, `PaperLib.AlgebraicTopology.RationalHomotopy.StrictHilaliConjectureFor`, `PaperLib.AlgebraicTopology.RationalHomotopy.HilaliConjecture`: open Hilali conjecture predicates.

**Main results**

- `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_one_eq_bettiNumber`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_pi`: Hurewicz degree-`1` agreement and binary/finite product additivity.
- `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationallyElliptic.comm_fundamentalGroup`, `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationallyElliptic.pi`, `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly_pi`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalPoincarePoly_pi`, `PaperLib.AlgebraicTopology.RationalHomotopy.rationalEulerChar_pi`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalEulerChar_pi`: abelian fundamental group, weak-homotopy invariance, product/power formulas, contractible evaluations, and positive/negative witnesses.
- `PaperLib.AlgebraicTopology.RationalHomotopy.hilaliConjecture_homotopyRatio_mem_Icc`: conditional `[0, 1]` containment of the homotopical-to-homological Betti ratio.

**Literature-linked results**

- *theorem, close match* — Weak-homotopy invariance, product closure, and abelian fundamental group of homotopy-simple rationally elliptic spaces. (4 declarations; Félix, Halperin & Thomas 2001)
- *conjecture, exact match* — Open Hilali conjecture: for every simply connected rationally elliptic space X, sum dim_Q(pi_n(X) tensor Q) &lt;= sum dim_Q H_n(X; Q). (3 declarations; Hilali & Mamouni 2008; Amann 2016)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Hilali & Mamouni 2008](https://doi.org/10.1016/j.topol.2008.07.011), *A lower bound of cohomologic dimension for an elliptic space*; [Amann 2016](https://doi.org/10.1515/forum-2015-0078), *A note on the Hilali conjecture*


### Complete-Intersection Quotients and Halperin's Parity Theorem

`PaperLib.AlgebraicTopology.RationalHomotopy.Halperin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/Halperin.lean) · 57 public theorems · 4 definitions · 1,093 lines

This module formalizes the Hilbert–Poincaré series and polynomial identities for quotients of polynomial algebras by homogeneous weakly regular sequences, the Artinian complete-intersection balance theorem ($r = p$) via $(1 - X)$-cancellation and geometric-sum polynomials, Halperin's parity and Euler characteristic theorem (`List.TFAE` characterizations of positive and vanishing Euler characteristics together with rational Whitehead–Serre acyclicity), explicit Halperin invariants for spheres, complex projective spaces, and finite products, and the sharpness of finite-dimensionality on infinite complex projective space $\mathbb{CP}^\infty$.

**Main declarations**

- `Polynomial.geomSumPoly`, `Polynomial.one_sub_X_mul_geomSumPoly`, `Polynomial.eval_one_geomSumPoly`, `Polynomial.length_eq_of_mul_prod_one_sub_X_pow_eq`, `Polynomial.card_eq_of_mul_prod_one_sub_X_pow_eq`: geometric-sum polynomial $\Phi^{(m)}(X) = \sum_{s = 0}^{m - 1} X^s \in \mathbb{Z}[X]$, $(1 - X)$-factorization, Artinian relation-count balance ($r = p$), cancelled polynomial identity, and total-dimension product.
- `TauCeti.GradedAlgebra.moduleFinite_piece_of_bijective_aeval`, `TauCeti.GradedAlgebra.moduleFinite_quotientPiece_of_bijective_aeval`, `TauCeti.GradedAlgebra.mk_finrank_quotientPiece_mul_prod_one_sub_X_pow`: degreewise finite-dimensionality and formal power series Hilbert identity in $\mathbb{Z}[\![X]\!]$.
- `TauCeti.GradedAlgebra.finrank_quotientPiece_zero_eq_one`, `TauCeti.GradedAlgebra.hilbertPoincarePoly_quotientPiece_mul_prod_one_sub_X_pow`, `TauCeti.GradedAlgebra.length_eq_of_hasFiniteGradedDim_quotientPiece`, `TauCeti.GradedAlgebra.hilbertPoincarePoly_quotientPiece_mul_geomSumPoly`, `TauCeti.GradedAlgebra.eval_one_hilbertPoincarePoly_quotientPiece_mul_prod`: connected degree-zero normalization, lifted $\mathbb{Z}[X]$ Hilbert–Poincaré identity, relation-count equality `fs.length = p`, cancelled geometric-sum identity, and total-dimension product formula.
- `TauCeti.halperin_base_even_concentration`, `TauCeti.halperin_parity_and_euler_inequalities`, `TauCeti.halperin_pos_euler_tfae`, `TauCeti.halperin_zero_euler_tfae`, `TauCeti.prod_lt_prod_of_forall_lt_equiv`, `TauCeti.halperin_eval_one_eq_one_iff`: Halperin's even-degree base concentration, parity and Euler characteristic inequalities ($p \le r + k$, $\chi_\pi = -k \le 0$, $\chi \ge 0$), `List.TFAE` equivalences for $\chi > 0$ and $\chi = 0$, and rational Whitehead–Serre acyclicity ($P(1) = 1 \iff p = 0 \wedge r + k = 0$).
- `TauCeti.oddSpherePoincarePoly`, `TauCeti.evenSpherePoincarePoly`, `TauCeti.complexProjPoincarePoly`, `TauCeti.halperin_oddSphere`, `TauCeti.halperin_evenSphere`, `TauCeti.halperin_complexProj`, `TauCeti.halperin_prod_euler_tfae`: explicit Hilbert–Poincaré polynomials and Halperin invariants of $S^{2m+1}$, $S^{2m}$, $\mathbb{CP}^n$, and finite products.
- `TauCeti.not_exists_poly_mul_one_sub_X_pow_eq_one`, `TauCeti.not_exists_poly_mul_one_sub_X_sq_eq_one`, `TauCeti.not_hasFiniteGradedDim_infiniteComplexProj`, `TauCeti.not_hasFiniteGradedDim_weightedPolynomial`: algebraic obstruction to polynomial balance when $p = 1 > 0 = r$ and infinite graded cohomology dimension of $\mathbb{CP}^\infty$.

**Literature-linked results**

- *theorem, exact match* — Halperin's theorem on Artinian complete intersections: balance r = p, parity/Euler TFAE (chi > 0 iff odd generators absent iff chi^pi = 0), and sphere/CP^n applications. (8 declarations; Halperin 1977; Félix, Halperin & Thomas 2001)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Halperin 1977](https://doi.org/10.1090/s0002-9947-1977-0461508-8), *Finiteness in the Minimal Models of Sullivan*


### Cumulative Homotopy Ranks and the Elliptic–Hyperbolic Growth Dichotomy

`PaperLib.AlgebraicTopology.RationalHomotopy.HomotopyGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/HomotopyGrowth.lean) · 103 public theorems · 11 definitions · 1,154 lines

This module formalizes cumulative, even cumulative, and odd cumulative rank functions on `ℕ`-indexed rank sequences `r : ℕ → ℕ`, elliptic (bounded-support) and unbounded-support dichotomy, elliptic cumulative stabilization and graded Euler characteristic specialization, the strict linear/exponential cumulative and pointwise growth hierarchy, explicit separation witnesses (`squareRank`, `unitTailRank`, and `binaryExpRank`), cumulative Halperin parity inequalities above the generator degree bound, and concrete generator-rank evaluations on the canonical Sullivan algebras of spheres and finite/infinite complex projective spaces.

**Main declarations**

- `PaperLib.cumulativeRank`, `PaperLib.evenCumulativeRank`, `PaperLib.oddCumulativeRank`: cumulative, even cumulative, and odd cumulative sums of a rank sequence `r : ℕ → ℕ` up to degree `N`, together with degree-`0` / successor recurrences, additivity, scalar multiplication, parity decomposition `PaperLib.evenCumulativeRank_add_oddCumulativeRank`, and monotonicity.
- `PaperLib.IsEllipticRank`, `PaperLib.IsUnboundedRank`, `PaperLib.HasLinearCumulativeGrowth`, `PaperLib.HasExpPointwiseGrowth`, `PaperLib.HasExpCumulativeGrowth`: elliptic support, unbounded support, linear cumulative growth, exponential pointwise growth, and exponential cumulative growth predicates on `r : ℕ → ℕ`, together with `Function.support` finiteness/infinitude equivalences and closure under addition and Cauchy–Künneth convolution.
- `PaperLib.forall_eq_zero_of_gt_iff_cumulativeRank_eq`, `PaperLib.evenCumulativeRank_finrank_eq_evenGradedDim`, `PaperLib.oddCumulativeRank_finrank_eq_oddGradedDim`, `PaperLib.gradedEulerChar_eq_evenCumulativeRank_sub_oddCumulativeRank`: elliptic stabilization characterizations and agreement of stabilized cumulative `finrank` sums with `evenGradedDim`, `oddGradedDim`, and `gradedEulerChar`.
- `PaperLib.isEllipticRank_iff_not_isUnboundedRank`, `PaperLib.HasExpPointwiseGrowth.hasExpCumulativeGrowth`, `PaperLib.HasExpCumulativeGrowth.hasLinearCumulativeGrowth`, `PaperLib.HasLinearCumulativeGrowth.isUnboundedRank`: elliptic–unbounded dichotomy and strict implication chain across growth regimes.
- `PaperLib.squareRank`, `PaperLib.unitTailRank`, `PaperLib.binaryExpRank`: explicit rank sequences separating elliptic, unbounded sublinear, linear cumulative, and exponential growth regimes, including `PaperLib.cumulativeRank_binaryExpRank_add_two` and superlinear dominance `PaperLib.exists_mul_lt_cumulativeRank_binaryExpRank`.
- `PaperLib.evenCumulativeRank_le_oddCumulativeRank_of_gt_eq_zero`, `PaperLib.evenCumulativeRank_oddSphereGrading`, `PaperLib.evenCumulativeRank_evenSphereGrading`, `PaperLib.evenCumulativeRank_complexProjGrading`, `PaperLib.oddCumulativeRank_lt_evenCumulativeRank_infiniteComplexProjGrading`: cumulative parity inequality above the generator bound and concrete generator-rank evaluations on `S^(2m+1)`, `S^(2m)`, `ℂP^n`, and `ℂP^∞`.

**Literature-linked results**

- *theorem, close match* — Elliptic-hyperbolic rank dichotomy, graded Euler characteristic stabilization, strict linear/exponential growth separation, and Halperin cumulative parity bound. (7 declarations; Félix, Halperin & Thomas 2001)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### Inductive Hirsch Tower and Existence of Minimal Sullivan Models

`PaperLib.AlgebraicTopology.RationalHomotopy.MinimalSullivanModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/MinimalSullivanModel.lean) · 1 public theorems · 42 definitions · 1,409 lines

This module proves Sullivan's inductive Hirsch existence theorem for minimal Sullivan models of simply connected cochain CDGAs over fields of characteristic zero (`RationalHomotopy.exists_minimalSullivanModel_simplyConnected`), following Sullivan (1977) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, Proposition 12.2).

**Main declarations**

- `RationalHomotopy.exists_minimalSullivanModel_simplyConnected`: every cochain CDGA `A` over a characteristic-zero field `K` with $H^0(A) \cong K$ and $H^1(A) = 0$ admits a minimal Sullivan model $m : (\Lambda V, d) \xrightarrow{\sim} A$.

**Literature-linked results**

- *theorem, exact match* — Existence of a minimal Sullivan model for every simply connected cochain CDGA (H^0 ~= K, H^1 = 0) over a field of characteristic zero. (1 declaration; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### Graded Vector Spaces, Hilbert–Poincaré Polynomials, and Künneth Convolution

`PaperLib.AlgebraicTopology.RationalHomotopy.PoincareSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/PoincareSeries.lean) · 77 public theorems · 17 definitions · 989 lines

Flags: 4 formalization caveats

This module develops Cauchy–Künneth convolution on `ℕ`-indexed rank sequences together with the linear-algebraic theory of finite-dimensional `ℕ`-graded vector spaces, bounded direct-sum truncations, graded tensor products, Hilbert–Poincaré polynomials, and graded Euler characteristics.

**Main declarations**

- `TauCeti.kunnethConv`, `TauCeti.kunnethUnit`, `TauCeti.kunnethListConv`: Cauchy–Künneth convolution of degree-indexed rank sequences `b c : ℕ → ℕ`, unit rank sequence `δ₀`, and iterated convolution of a list of rank sequences.
- `TauCeti.kunnethConv_comm`, `TauCeti.kunnethConv_assoc`, `TauCeti.kunnethUnit_kunnethConv`, `TauCeti.kunnethConv_kunnethUnit`: commutative monoid laws of Cauchy–Künneth convolution.
- `TauCeti.kunnethConv_eq_zero_of_gt`, `TauCeti.finite_support_kunnethConv`: support additivity and preservation of finite support under Cauchy–Künneth convolution.
- `TauCeti.add_le_kunnethConv`, `TauCeti.add_lt_kunnethConv_add`: positive-degree superadditivity and strict cross-term positivity for connected (`b 0 = 1`, `c 0 = 1`) rank sequences.
- `TauCeti.directSumTruncLinearEquiv`, `TauCeti.finrank_directSum_of_gt_subsingleton`: explicit `K`-linear truncation isomorphism `(⨁ n : ℕ, V n) ≃ₗ[K] (∀ i : Fin (N + 1), V i)` when `V n` is subsingleton above degree `N`, together with the resulting finite-sum `finrank` formula.
- `TauCeti.HasFiniteGradedDim`, `TauCeti.hasFiniteGradedDim_iff_finite_directSum`: finite graded dimension predicate for `V : ℕ → Type*` over a division ring `K` and its equivalence with `Module.Finite K (⨁ n : ℕ, V n)`.
- `TauCeti.GradedTensor`, `TauCeti.gradedTensorCommLinearEquiv`, `TauCeti.finrank_gradedTensor`: degree-`n` component `⨁ p : Fin (n + 1), (V p.1 ⊗[K] W (n - p.1))` of the graded tensor product, its involutive symmetry `K`-linear isomorphism, and its Künneth `finrank` formula.
- `TauCeti.hilbertPoincarePoly`, `TauCeti.evenGradedDim`, `TauCeti.oddGradedDim`, `TauCeti.gradedEulerChar`: intrinsic Hilbert–Poincaré polynomial in `ℤ[X]`, even and odd graded dimensions, and graded Euler characteristic, together with parity decomposition, additivity on degreewise products, and multiplicativity on graded tensor products.
- `TauCeti.SingleDegreeSpace`, `TauCeti.hasFiniteGradedDim_singleDegreeSpace`, `TauCeti.not_hasFiniteGradedDim_const`: concrete positive and negative non-vacuity witnesses for `TauCeti.HasFiniteGradedDim`.

**Literature-linked results**

- *theorem, close match* — Commutativity/associativity of Kunneth convolution, finrank of graded tensor products, and Euler parity identity. (4 declarations; Félix, Halperin & Thomas 2001)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Halperin 1977](https://doi.org/10.1090/s0002-9947-1977-0461508-8), *Finiteness in the Minimal Models of Sullivan*


### Sullivan's Simplicial Polynomial de Rham Forms $A_{\mathrm{PL}}$ and Simplicial Extendability

`PaperLib.AlgebraicTopology.RationalHomotopy.PolynomialDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/PolynomialDeRham.lean) · 35 public theorems · 22 definitions · 1,050 lines

This module constructs Sullivan's contravariant simplicial commutative differential graded algebra $A_{\mathrm{PL},\bullet}$ of polynomial differential forms (`RationalHomotopy.aplSimplex`, `RationalHomotopy.aplSimplicialCdga`), the global contravariant polynomial de Rham functor $A_{\mathrm{PL}}(X)$ on simplicial sets (`RationalHomotopy.aplForms`, `RationalHomotopy.aplFormsMap`), and proves simplicial boundary extendability (`RationalHomotopy.aplSimplex_isExtendable`) over any commutative ring `K` under standard Lean axioms, following Sullivan (*Publ. Math. IHÉS* 47 (1977), §7) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, §10(c), Lemma 10.7).

**Main declarations**

- `RationalHomotopy.aplSimplex`: polynomial de Rham CDGA $(A_{\mathrm{PL}})_n \cong \Lambda(t_1, \dots, t_n, dt_1, \dots, dt_n)$ on the standard $n$-simplex.
- `RationalHomotopy.baryCoord`, `RationalHomotopy.aplPullback`, `RationalHomotopy.aplSimplicialCdga`: barycentric coordinates summing to $1$, contravariant simplicial pullbacks, and the simplicial CDGA object in `CategoryTheory.SimplicialObject`.
- `RationalHomotopy.aplForms`, `RationalHomotopy.aplFormsMap`, `RationalHomotopy.aplBoundaryRestrict`: global polynomial de Rham cochain CDGA $A_{\mathrm{PL}}(X)$ on `X : SSet`, contravariant pullback along simplicial maps, and restriction to $\partial \Delta^n$.
- `RationalHomotopy.aplSimplex_isExtendable`: surjectivity of boundary restriction $(A_{\mathrm{PL}})_n^p \to A_{\mathrm{PL}}(\partial \Delta^n)^p$ for every $n \ge 0$ and $p \in \mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — DGA verification on (A_PL)_n, contravariant functoriality of A_PL, and Sullivan's boundary extendability property for (A_PL)_bullet. (4 declarations; Félix, Halperin & Thomas 2001; Bousfield & Gugenheim 1976)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*; [Bousfield & Gugenheim 1976](https://doi.org/10.1090/memo/0179), *On 𝑃𝐿 de Rham theory and rational homotopy type*


### Polynomial Poincaré Lemma for Simplicial Polynomial de Rham Forms $(A_{\mathrm{PL}})_n$

`PaperLib.AlgebraicTopology.RationalHomotopy.PolynomialPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/PolynomialPoincare.lean) · 5 public theorems · 16 definitions · 1,476 lines

This module proves the **Polynomial Poincaré Lemma** (`RationalHomotopy.aplSimplex_poincare`) over any field `K` of characteristic zero under standard Lean axioms, following Sullivan (*Publ. Math. IHÉS* 47 (1977), §7) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, §10(c), Lemma 10.4):

1. On the $1$-simplex $(A_{\mathrm{PL}})_1 \cong K[t] \oplus K[t]\,dt$ (modeled algebraically via `TrivSqZeroExt K[X] K[X]`), formal polynomial integration $h(t^r\,dt) = \frac{1}{r+1} t^{r+1}$ satisfies $d h + h d = \mathrm{id} - \eta \circ \mathrm{ev}_0$.
2. Inductively tensoring cochain contractions across $(A_{\mathrm{PL}})_{n+1} \cong (A_{\mathrm{PL}})_1 \mathbin{\widehat{\otimes}}_K (A_{\mathrm{PL}})_n$ via `TauCeti.SignedSym.ofProd` and `TauCeti.SignedSym.toProd` yields a global degree-`(-1)` cochain homotopy $d H_n + H_n d = \mathrm{id} - \eta \circ \varepsilon_0$ on $(A_{\mathrm{PL}})_n$ for every $n \ge 0$.
3. Consequently, both the unit inclusion `groundToCdga (aplSimplex K n) : groundCdga K → aplSimplex K n` (`RationalHomotopy.aplSimplex_poincare`) and the origin evaluation augmentation `aplOriginAug K n : aplSimplex K n → groundCdga K` (`RationalHomotopy.aplOriginAug_isQuasiIso`) are CDGA quasi-isomorphisms.

**Main declarations**

- `RationalHomotopy.aplOriginAug`: origin vertex augmentation $\varepsilon_0 : (A_{\mathrm{PL}})_n \to K$ sending $t_1, \dots, t_n, dt_1, \dots, dt_n \mapsto 0$.
- `RationalHomotopy.aplOriginAug_comp_groundToCdga`: retraction identity $\varepsilon_0 \circ \eta = \mathrm{id}_K$.
- `RationalHomotopy.aplSimplex_poincare`, `RationalHomotopy.aplOriginAug_isQuasiIso`, `RationalHomotopy.aplSimplex_quasiIso_ground`: the Polynomial Poincaré Lemma for $(A_{\mathrm{PL}})_n$.

**Literature-linked results**

- *theorem, exact match* — Polynomial Poincare lemma: positive cohomology of (A_PL)_n vanishes and origin evaluation is a quasi-isomorphism to K. (3 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977; Bousfield & Gugenheim 1976)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*; [Bousfield & Gugenheim 1976](https://doi.org/10.1090/memo/0179), *On 𝑃𝐿 de Rham theory and rational homotopy type*


### Rational Homotopy Spaces and Contractible Vanishing

`PaperLib.AlgebraicTopology.RationalHomotopy.RationalHomotopyStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/RationalHomotopyStability.lean) · 5 public theorems · 1 definitions · 117 lines

Defines the rationalized higher homotopy $\mathbb{Q}$-vector spaces $\mathbb{Q} \otimes_{\mathbb{Z}} \pi_{j+2}(X, x_0)$ of a pointed topological space and proves contractible-space triviality, finite-dimensionality, and vanishing of $\mathbb{Q}$-dimension under standard Lean axioms inside `PaperLib.AlgebraicTopology.RationalHomotopy`.

**Main definitions**

- `PaperLib.AlgebraicTopology.RationalHomotopy.RationalHomotopySpace`: the rationalized higher homotopy $\mathbb{Q}$-vector space $\mathbb{Q} \otimes_{\mathbb{Z}} \pi_{j+2}(X, x_0)$.

**Main results**

- `subsingleton_rationalHomotopySpace_of_contractible`: triviality (`Subsingleton`) of `RationalHomotopySpace j X x₀` for any contractible space $X$.
- `finite_rationalHomotopySpace_of_contractible`: finite-dimensionality of `RationalHomotopySpace j X x₀` over $\mathbb{Q}$ when $X$ is contractible.
- `finrank_rationalHomotopySpace_of_contractible`: vanishing of `Module.finrank ℚ (RationalHomotopySpace j X x₀)` for any contractible space $X$.
- `subsingleton_rationalHomotopySpace_of_equiv_zero`: triviality (`Subsingleton`) of `RationalHomotopySpace j X x₀` from a $\mathbb{Q}$-linear equivalence to `Fin 0 → ℚ`.
- `finrank_fin_fun_rat`: finite rank formula $\dim_{\mathbb{Q}}(\mathrm{Fin}\,n \to \mathbb{Q}) = n$.

**Literature-linked results**

- *theorem, close match* — Definition of the rationalized higher homotopy Q-vector space Q tensor_Z pi_{j+2}(X, x_0). (1 declaration; Igusa 1988)
- *theorem, close match* — Triviality, finite-dimensionality, and vanishing Q-dimension of RationalHomotopySpace on contractible spaces, zero-equivalence triviality, and finite coordinate space rank. (5 declarations; Igusa 1988)

**Sources**: [Igusa 1988](https://doi.org/10.1007/bf00533643), *The stability theorem for smooth pseudoisotopies*


### Rationalization of Abelian Groups

`PaperLib.AlgebraicTopology.RationalHomotopy.Rationalization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/Rationalization/Basic.lean) · 40 public theorems · 7 definitions · 416 lines

This module develops the rationalization $\mathbb{Q} \otimes_{\mathbb{Z}} A$ of additive commutative groups, including functoriality on additive homomorphisms and equivalences, torsion vanishing, compatibility with binary and finite indexed products, and explicit rational identifications and dimension formulas on $\mathbb{Z}$, $\iota \to \mathbb{Z}$, and $\iota \to_0 \mathbb{Z}$.

**Main declarations**

- `AddMonoidHom.ratTensorMap`: rationalization $\mathrm{id}_{\mathbb{Q}} \otimes_{\mathbb{Z}} f : (\mathbb{Q} \otimes_{\mathbb{Z}} A) \to_{\mathbb{Q}} (\mathbb{Q} \otimes_{\mathbb{Z}} B)$ of an additive group homomorphism $f : A \to+ B$.
- `AddEquiv.ratTensorEquiv`: $\mathbb{Q}$-linear isomorphism $(\mathbb{Q} \otimes_{\mathbb{Z}} A) \simeq_{\mathbb{Q}} (\mathbb{Q} \otimes_{\mathbb{Z}} B)$ induced by an additive group isomorphism $e : A \simeq+ B$, preserving finite-dimensionality and $\mathrm{finrank}_{\mathbb{Q}}$.
- `TensorProduct.tmul_eq_zero_of_zsmul_eq_zero`, `TensorProduct.tmul_eq_zero_of_nsmul_eq_zero`, `TensorProduct.finrank_ratTensor_eq_zero_of_isAddTorsion`: torsion vanishing under rationalization.
- `TensorProduct.ratTensorProdEquiv`, `TensorProduct.ratTensorPiEquiv`: compatibility of rationalization with binary and finite indexed products, together with finite-dimensionality and `finrank` additivity.
- `TensorProduct.ratTensorIntEquiv`, `TensorProduct.ratTensorPiIntEquiv`, `TensorProduct.ratTensorFinsuppIntEquiv`, `TensorProduct.not_finite_ratTensor_finsupp_nat`, `TensorProduct.not_finite_ratTensor_finsupp_prod`: explicit rationalizations of standard free abelian groups and infinite-rank witnesses.

**Literature-linked results**

- *theorem, close match* — Vanishing of rationalization on torsion groups and exact Q-dimension additivity on products and free abelian groups. (4 declarations; Félix, Halperin & Thomas 2001; Serre 1953)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Serre 1953](https://doi.org/10.2307/1969789), *Groupes D'Homotopie Et Classes De Groupes Abéliens*


### Field Homology Equivalences and Künneth Betti Numbers

`PaperLib.AlgebraicTopology.RationalHomotopy.Rationalization.FieldEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/Rationalization/FieldEquiv.lean) · 23 public theorems · 3 definitions · 411 lines

This module develops field-coefficient singular homology equivalences (specializing to rational homology equivalences at $k = \mathbb{Q}$), preservation of Betti numbers, cohomology dimensions, and Euler characteristics of finite CW types, the Künneth convolution formula for singular Betti numbers over a field, and explicit Betti-number evaluations on spheres and complex projective spaces.

**Main declarations**

- `ContinuousMap.IsFieldHomologyEquiv`: predicate asserting that $f : C(X, Y)$ induces an isomorphism on singular homology with coefficients in a division ring $k$ in every degree, preserving finite-dimensionality, Betti numbers, cohomology dimensions, and Euler characteristics of finite CW types.
- `TopCat.finite_singularHomology_prod`: preservation of degreewise finite-dimensional singular homology under binary products over a field.
- `TauCeti.bettiNumber_prod_eq_sum_antidiagonal`, `TauCeti.bettiNumber_prod`: Künneth Betti-number convolution over a field.
- `TauCeti.bettiNumber_topCatSphere`, `TauCeti.bettiNumber_sphere_of_finrank_eq_succ`, `TauCeti.bettiNumber_sphere`, `TauCeti.bettiNumber_complexProjectiveSpace`: explicit Betti numbers of spheres and complex projective spaces.

**Literature-linked results**

- *theorem, close match* — Homotopy and Betti/Euler invariance of field-homology equivalences, Kunneth Betti convolution, and Betti numbers of S^n and CP^n. (7 declarations; Félix, Halperin & Thomas 2001; Hatcher 2002)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; Hatcher 2002, *Algebraic topology*


### Flat Base Change on Singular Homology and Rationalized Hurewicz Maps

`PaperLib.AlgebraicTopology.RationalHomotopy.Rationalization.Hurewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/Rationalization/Hurewicz.lean) · 25 public theorems · 12 definitions · 485 lines

This module develops scalar extension of singular homology along $\mathbb{Z} \hookrightarrow \mathbb{Q}$ and the resulting rationalized Hurewicz $\mathbb{Q}$-linear maps and isomorphisms in all positive degrees, including degree one via the abelianized fundamental group.

**Main declarations**

- `ModuleCat.ofAddMonoidHomInt`, `ModuleCat.ofAddEquivInt`: promotion of additive homomorphisms and equivalences into objects of $\mathsf{Mod}_{\mathbb{Z}}$ to $\mathbb{Z}$-linear maps and equivalences.
- `TopCat.ratSingularHomologyNatIso`, `TopCat.ratTensorSingularHomologyEquiv`, `TopCat.ratTensorSingularHomologyEquiv_naturality`: natural flat scalar-extension isomorphism and $\mathbb{Q}$-linear equivalence $(\mathbb{Q} \otimes_{\mathbb{Z}} H_n(X; \mathbb{Z})) \simeq_{\mathbb{Q}} H_n(X; \mathbb{Q})$.
- `HomotopyGroup.hurewiczAbIntHom`, `HomotopyGroup.rationalHurewiczAbHom`, `HomotopyGroup.rationalHurewiczHom`, `HomotopyGroup.rationalHurewiczEquiv`: rationalized Hurewicz $\mathbb{Q}$-linear maps and the $\mathbb{Q}$-linear isomorphism $(\mathbb{Q} \otimes_{\mathbb{Z}} \pi_{n+2}(X, x)) \simeq_{\mathbb{Q}} H_{n+2}(X; \mathbb{Q})$ for $(n + 1)$-connected spaces.
- `TauCeti.HurewiczOne.h₁SingularHomologyAddEquiv`, `TauCeti.HurewiczOne.hurewiczSingularHomologyOneAddEquiv`, `TauCeti.HurewiczOne.rationalHurewiczOneHom`, `TauCeti.HurewiczOne.rationalHurewiczOneEquiv`: degree-one rationalized Hurewicz $\mathbb{Q}$-linear map $(\mathbb{Q} \otimes_{\mathbb{Z}} \pi_1(X, x)^{\mathrm{ab}}) \to_{\mathbb{Q}} H_1(X; \mathbb{Q})$ and its $\mathbb{Q}$-linear equivalence for path-connected spaces.

**Literature-linked results**

- *theorem, close match* — Naturality of the universal-coefficient rationalization isomorphism on singular homology and rational Hurewicz maps. (4 declarations; Félix, Halperin & Thomas 2001; Serre 1953)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Serre 1953](https://doi.org/10.2307/1969789), *Groupes D'Homotopie Et Classes De Groupes Abéliens*; Hatcher 2002, *Algebraic topology*


### Rational Homology and Homotopy Invariants of Spheres, Tori, and $\mathbb{RP}^2$

`PaperLib.AlgebraicTopology.RationalHomotopy.SphereHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/SphereHomotopy.lean) · 88 public theorems · 6 definitions · 1,210 lines

This module develops reusable rational homotopy invariants for Euclidean unit spheres $S^n = \mathrm{sphere}(0, 1) \subseteq \mathbb{R}^{n+1}$, the complex circle $S^1$, finite tori $(S^1)^r$, the real projective plane $\mathbb{RP}^2$, and topological spaces realizing rational odd-sphere and even-sphere profiles:

1. **Euclidean sphere rational homology**: degreewise finite-dimensionality, Poincaré polynomials $P_{S^n}(t) = t^n + 1$ ($n \ge 1$) and $P_{S^0}(t) = 2$, total rational Betti number $\sum b_i(S^n; \mathbb{Q}) = 2$, and rational Euler characteristics $\chi(S^{2k+1}) = 0$ and $\chi(S^{2k}) = 2$.
2. **Complete rational homotopy of $S^1$ and finite tori**: unconditional computation of all homotopical Betti numbers, rational ellipticity, Poincaré and homotopical Poincaré polynomials, Euler characteristics, and strict Hilali inequalities on `Circle`, `S¹`, and `Fin r → Circle`.
3. **Low-degree and Hopf rational homotopy of higher spheres**: vanishing of `homotopicalBettiNumber S^n i` for $i < n$ ($n \ge 2$), unit rank in degree $n$, unit rank in degree $3$ for $S^2$, and the Hopf isomorphism $\beta^\pi_{m+3}(S^2) = \beta^\pi_{m+3}(S^3)$.
4. **Abelian fundamental groups and $\mathbb{RP}^2$ covering transfer**: direct rationalization formula for abelian $\pi_1(X, x)$, commutativity of $\pi_1(\mathbb{RP}^2, x)$, rational homology invariants of $\mathbb{RP}^2$, covering agreement $\beta^\pi_{m+2}(\mathbb{RP}^2) = \beta^\pi_{m+2}(S^2)$ (hence $\beta^\pi_3(\mathbb{RP}^2) = 1$), and equivalence of finite rational homotopy between $\mathbb{RP}^2$ and $S^2$.
5. **Rational odd and even sphere profiles**: intrinsic `Prop` predicates `IsRationalOddSphere` and `IsRationalEvenSphere`, complete polynomial/Betti/Euler/Hilali evaluations, homotopy invariance, unconditional `[Nontrivial]` positive and negative witnesses, and minimal higher-vanishing bridges to Euclidean spheres.

**Main definitions**

- `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationalOddSphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationalEvenSphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.IsRationalSphere`: rational odd-sphere, even-sphere, and general sphere profiles.

**Main results**

- `PaperLib.AlgebraicTopology.RationalHomotopy.hasFiniteRationalHomology_sphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly_sphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly_sphere_zero`, `PaperLib.AlgebraicTopology.RationalHomotopy.totalRationalBetti_sphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.rationalEulerChar_sphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.rationalEulerChar_oddSphere`, `PaperLib.AlgebraicTopology.RationalHomotopy.rationalEulerChar_evenSphere`: rational homology invariants of Euclidean spheres.
- `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationallyElliptic_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalPoincarePoly_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.strictHilaliConjectureFor_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationallyElliptic_sphere_one`, `PaperLib.AlgebraicTopology.RationalHomotopy.strictHilaliConjectureFor_sphere_one`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationallyElliptic_fin_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.strictHilaliConjectureFor_fin_circle`: complete rational invariants of circles and tori.
- `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_sphere_of_lt`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_sphere_self`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_sphere_two_three`, `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_sphere_two_eq_sphere_three`: low-degree and Hopf sphere homotopy.
- `PaperLib.AlgebraicTopology.RationalHomotopy.homotopicalBettiNumber_one_eq_finrank_of_comm`, `PaperLib.AlgebraicTopology.RationalHomotopy.fundamentalGroup_realProjectiveSpace_two_comm`, `PaperLib.AlgebraicTopology.RationalHomotopy.hasFiniteRationalHomology_realProjectiveSpace_two`, `PaperLib.AlgebraicTopology.RationalHomotopy.poincarePoly_realProjectiveSpace_two`: abelian $\pi_1$ formula, $\mathbb{RP}^2$ rational homology, and $S^2 \to \mathbb{RP}^2$ covering transfer ($\beta^\pi_3(\mathbb{RP}^2) = 1$, `2 ≤ totalHomotopicalBetti (RealProjectiveSpace 2)`, and finite rational homotopy equivalence with $S^2$).
- `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalOddSphere_circle`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalOddSphere_sphere_one`, `PaperLib.AlgebraicTopology.RationalHomotopy.not_isRationalOddSphere_real`, `PaperLib.AlgebraicTopology.RationalHomotopy.not_isRationalEvenSphere_real`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalOddSphere_sphere_of_vanish`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalEvenSphere_sphere_of_serre`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalEvenSphere_sphere_two_of_vanish`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalOddSphere_sphere_iff_vanish`, `PaperLib.AlgebraicTopology.RationalHomotopy.isRationalEvenSphere_sphere_iff_serre`: rational sphere profile invariants, witnesses, and unconditional Euclidean sphere characterizations.

**Literature-linked results**

- *theorem, close match* — Unconditional equivalences between rational sphere profiles on S^{2k+1} and S^{2(k+1)} and Serre's rationalized homotopy conditions. (2 declarations; Serre 1951; Serre 1953)
- *theorem, close match* — Rational Poincare/homotopy calculations for S^n, (S^1)^r, and RP^2, Hopf fibration pi_3(S^2) ~= Z rank transfer, and Hilali bounds on rational spheres. (6 declarations; Félix, Halperin & Thomas 2001; Serre 1951)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; [Serre 1953](https://doi.org/10.2307/1969789), *Groupes D'Homotopie Et Classes De Groupes Abéliens*


### Explicit Sullivan Algebras of Spheres and Complex Projective Spaces

`PaperLib.AlgebraicTopology.RationalHomotopy.SphereProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/SphereProjective.lean) · 32 public theorems · 12 definitions · 413 lines

This module constructs the canonical minimal and pure Sullivan differential graded algebras over an arbitrary commutative ring `R` for odd-dimensional spheres `S^(2m+1)`, even-dimensional spheres `S^(2m)`, finite complex projective spaces `ℂP^n`, and infinite complex projective space `ℂP^∞`, establishing their differential graded algebra structures, minimality characterizations, and non-vanishing generator cohomology classes over `[Nontrivial R]`.

**Main declarations**

- `TauCeti.SignedSym.oddSphereGrading`, `TauCeti.SignedSym.oddSphereGenerator`, `TauCeti.SignedSym.isDGAlgebra_oddSphere`, `TauCeti.SignedSym.isMinimalDifferential_oddSphere`, `TauCeti.SignedSym.oddSphereGenerator_sq_eq_zero`, `TauCeti.SignedSym.oddSphereGenerator_cohomology_ne_zero`: minimal Sullivan algebra of `S^(2m+1)`.
- `TauCeti.SignedSym.evenSphereEvenGrading`, `TauCeti.SignedSym.evenSphereOddGrading`, `TauCeti.SignedSym.evenSphereDifferential`, `TauCeti.SignedSym.isDGAlgebra_evenSphereDifferential`, `TauCeti.SignedSym.isMinimalDifferential_evenSphereDifferential`, `TauCeti.SignedSym.evenSphereEvenGenerator_cohomology_ne_zero`: minimal Sullivan algebra of `S^(2m)`.
- `TauCeti.SignedSym.complexProjEvenGrading`, `TauCeti.SignedSym.complexProjOddGrading`, `TauCeti.SignedSym.complexProjDifferential`, `TauCeti.SignedSym.isDGAlgebra_complexProjDifferential`, `TauCeti.SignedSym.isMinimalDifferential_complexProjDifferential_iff`, `TauCeti.SignedSym.complexProjEvenGenerator_cohomology_ne_zero`: pure Sullivan algebra of `ℂP^n` (minimal if and only if `1 ≤ n` over `[Nontrivial R]`).
- `TauCeti.SignedSym.infiniteComplexProjGrading`, `TauCeti.SignedSym.infiniteComplexProjGenerator`, `TauCeti.SignedSym.isDGAlgebra_infiniteComplexProj`, `TauCeti.SignedSym.isMinimalDifferential_infiniteComplexProj`, `TauCeti.SignedSym.infiniteComplexProjGenerator_cohomology_ne_zero`: minimal Sullivan algebra of `ℂP^∞`.

**Literature-linked results**

- *theorem, close match* — Verification of differential graded algebra laws, minimality conditions, and generator cohomology non-vanishing. (6 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### Explicit Minimal Sullivan Models and Formality of Spheres and Complex Projective Spaces

`PaperLib.AlgebraicTopology.RationalHomotopy.SphereProjectiveModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/SphereProjectiveModels.lean) · 7 public theorems · 13 definitions · 756 lines

This module proves the explicit minimal Sullivan models, generator rank formulas, cohomology quasi-isomorphisms, and strict formality of odd-dimensional spheres $S^{2k+1}$, even-dimensional spheres $S^{2k}$, and complex projective spaces $\mathbb{C}P^n$ over fields of characteristic zero, following Sullivan (1977) and Félix–Halperin–Thomas (*Rational Homotopy Theory*, GTM 205, 2001, Examples 12.1–12.2).

**Main declarations**

- `RationalHomotopy.oddSphereMinimalAlgebra`, `RationalHomotopy.oddSphereCohomologyCdga`, `RationalHomotopy.minimalModel_oddSphere`: minimal Sullivan model $(\Lambda(x_{2k+1}), d = 0)$, generator rank formula, and formality of $S^{2k+1}$.
- `RationalHomotopy.truncatedEvenPolyCdga`, `RationalHomotopy.evenSphereMinimalAlgebra`, `RationalHomotopy.evenSphereCohomologyCdga`, `RationalHomotopy.minimalModel_evenSphere`: minimal Sullivan model $(\Lambda(x_{2k}, y_{4k-1}),\, dx = 0,\, dy = x^2)$, generator rank formula, and formality of $S^{2k}$.
- `RationalHomotopy.complexProjMinimalAlgebra`, `RationalHomotopy.complexProjCohomologyCdga`, `RationalHomotopy.minimalModel_complexProjective`: minimal Sullivan model $(\Lambda(x_2, y_{2n+1}),\, dx = 0,\, dy = x^{n+1})$, generator rank formula, and formality of $\mathbb{C}P^n$.

**Literature-linked results**

- *theorem, exact match* — Quasi-isomorphisms from the minimal Sullivan models of S^{2k+1}, S^{2k}, and CP^n to their cohomology CDGAs (proving formality). (3 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### String Topology: Free Loop Spaces, Vigué-Poirrier–Sullivan Models, and BV Algebras

`PaperLib.AlgebraicTopology.RationalHomotopy.StringTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/StringTopology.lean) · 89 public theorems · 30 definitions · 1,496 lines

This module develops the topological and algebraic foundations of string topology in rational homotopy theory on canonical free loop space, signed symmetric algebra, minimal Sullivan model, and Batalin–Vilkovisky (BV) algebra carriers:

1. The free loop space $LX = C(S^1, X)$ with continuous $S^1$-rotation action, evaluation at $1$, constant loops, equivariant functoriality, and the topological Chas–Sullivan figure-eight correspondence $LX \times LX \leftarrow LX \times_X LX \to LX$.
2. The Vigué-Poirrier–Sullivan (VPS) free loop space Sullivan model $(\Lambda(V \oplus \overline{V}), D)$ with canonical degree-`-1` shift derivation $s$ satisfying $s^2 = 0$, $Ds + sD = 0$, $D^2 = 0$, preserving minimality and Sullivan nilpotence, together with the CDGA inclusion and projection retract.
3. Gerstenhaber bracket identities, cohomology descent for general differential BV algebras, and specialization to the rational $S^1$-rotation operator on VPS cohomology.
4. Non-degenerate topological, $LS^2$, and genuine order-2 BV witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`freeLoopRotate`, `freeLoopRotate_apply`, `freeLoopRotate_one`, `freeLoopRotate_mul`, `freeLoopRotateHomeomorph`, `freeLoopRotateHomeomorph_apply`, `freeLoopRotateHomeomorph_symm_apply`, `freeLoopEval`, `freeLoopEval_apply`, `freeLoopConst`, `freeLoopConst_apply`, `freeLoopEval_comp_freeLoopConst`, `isFixed_freeLoopRotate_iff`, `freeLoopMap`, `freeLoopMap_apply`, `freeLoopMap_id`, `freeLoopMap_comp`, `freeLoopMap_freeLoopRotate`, `freeLoopEval_comp_freeLoopMap`, `freeLoopMap_comp_freeLoopConst`, `FigureEightSpace`, `figureEightIncl`, `figureEightFst`, `figureEightSnd`, `figureEightIncl_apply`, `figureEightFst_apply`, `figureEightSnd_apply`, `freeLoopEval_comp_figureEightFst_eq_snd`, `figureEightMap`, `figureEightMap_apply`, `figureEightConcat`, `figureEightConcat_unitToCircle`, `figureEightConcat_unitToCircle_eq_trans`, `figureEightConcat_apply_one`, `freeLoopEval_comp_figureEightConcat`, `figureEightConcat_const_const`, `figureEightConcat_const_right_joined`, `figureEightConcat_const_left_joined`, `freeLoopMap_figureEightConcat`, `liftOddDerivation` …

**Literature-linked results**

- *theorem, exact match* — Verification of the VPS differential d^2 = 0, anti-commutation ds + sd = 0, and descent of BV/Gerstenhaber algebra structures to cohomology. (4 declarations; Vigué-Poirrier & Sullivan 1976; Chas & Sullivan 1999)

**Sources**: [Vigué-Poirrier & Sullivan 1976](https://doi.org/10.4310/jdg/1214433729), *The homology theory of the closed geodesic problem*; [Chas & Sullivan 1999](https://doi.org/10.48550/arxiv.math/9911159), *String Topology*; [Cohen & Jones 2002](https://doi.org/10.1007/s00208-002-0362-0), *A homotopy theoretic realization of string topology*; [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*


### Minimal Sullivan Algebras and Two-Stage Differentials

`PaperLib.AlgebraicTopology.RationalHomotopy.SullivanAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/SullivanAlgebra.lean) · 80 public theorems · 10 definitions · 1,207 lines

This module develops minimal and two-stage differential graded algebra structures on free graded-commutative algebras (`TauCeti.SignedSym G`) over arbitrary commutative rings, together with the canonical linear retraction onto generators, coboundary decomposability, and graded tensor compatibility of product differentials.

**Main declarations**

- `TauCeti.SignedSym.linearRetract`, `TauCeti.SignedSym.generator_injective`, `TauCeti.SignedSym.generatorLinearEquivLengthOne`: canonical `R`-linear retraction `SignedSym G →ₗ[R] V` via `TrivSqZeroExt R V`, injectivity of `generator G`, and `V ≃ₗ[R] lengthPiece G 1`.
- `TauCeti.SignedSym.decomposableSubmodule`, `TauCeti.SignedSym.IsMinimalDifferential`: decomposable elements (`⨆ n ≥ 2, lengthPiece G n`) and minimal differentials.
- `TauCeti.SignedSym.signedSymPiece_eq_bot_of_neg`, `TauCeti.SignedSym.signedSymPiece_zero_eq_one`, `TauCeti.SignedSym.dgAlgAugmentationOfPosGrading`: connectedness and canonical `DGAlgAugmentation` when `G` is concentrated in positive degrees.
- `TauCeti.SignedSym.liftDerivation_mem_decomposableSubmodule`, `TauCeti.SignedSym.quotientMk_generator_eq_zero_iff`: coboundary decomposability under minimal differentials and injectivity of closed generators into cohomology.
- `TauCeti.SignedSym.IsTwoStageDifferential`, `TauCeti.SignedSym.twoStageDifferential`, `TauCeti.SignedSym.isDGAlgebra_of_isTwoStageDifferential`: two-stage differentials and automatic `d² = 0`.
- `TauCeti.SignedSym.prodDifferential`, `TauCeti.SignedSym.ofProdDGAlgHom`, `TauCeti.SignedSym.toProdDGAlgHom`: compatibility with `TauCeti.dgTensorDifferential`.

**Literature-linked results**

- *theorem, exact match* — Decomposability and linear-retract characterizations of minimal differentials, plus DGA laws for two-stage differentials. (4 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*


### Topological Polynomial de Rham Forms, Intrinsic Formality, and Sharpness Witnesses

`PaperLib.AlgebraicTopology.RationalHomotopy.SullivanQuillenDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/SullivanQuillenDuality.lean) · 11 public theorems · 8 definitions · 745 lines

This module develops Sullivan's contravariant polynomial de Rham CDGA $A_{\mathrm{PL}}(X)$ on topological spaces together with singular cohomology cup-product comparisons, intrinsic formality of even spheres, and hypothesis-sharpness witnesses under standard Lean axioms, following D. Sullivan (*Publ. Math. Inst. Hautes Études Sci.* 47 (1977), 269–331) and Y. Félix, S. Halperin, and J.-C. Thomas (*Rational Homotopy Theory*, Graduate Texts in Mathematics, vol. 205, Springer, 2001, Chapters 10 and 12):

1. **Topological $A_{\mathrm{PL}}(X)$ and singular cohomology cup-product interface**: `RationalHomotopy.spaceAplForms`, `RationalHomotopy.spaceAplFormsMap`, `RationalHomotopy.singularCohomologyMod`, `RationalHomotopy.singularCupProduct`, `RationalHomotopy.singularCupUnit`, and `RationalHomotopy.IsSingularCohomologyRingIso`.
2. **Theorems proved under standard Lean axioms**:
- *One-point base case*: `RationalHomotopy.spaceAplForms_point_quasiIso` and `RationalHomotopy.point_aplForms_singularCohomologyRingIso` prove unconditionally over any commutative ring `K` that on a one-point space `[Unique X]`, `groundToCdga (spaceAplForms K X)` is an isomorphism of CDGAs and $H^*(A_{\mathrm{PL}}(X); K) \cong H^*(X; K)$ as unital graded algebras.
- *Intrinsic formality of even-sphere cohomology CDGAs*: `RationalHomotopy.evenSphere_intrinsicFormality` proves unconditionally over any field `K` of characteristic zero that every cochain CDGA `B` whose cohomology has dimension `1` in degrees `0` and `2k` ($k \ge 1$) and `0` elsewhere admits a direct quasi-isomorphism from `evenSphereMinimalAlgebra K k hk`.
- *Sharpness of simple connectedness on $\mathbb{RP}^2$*: `RationalHomotopy.realProjectiveTwo_not_simplyConnected_sharpness` proves under standard Lean axioms that $\mathbb{RP}^2$ is path-connected with finite rational homology and vanishing positive rational singular cohomology, yet has $\beta^\pi_2(\mathbb{RP}^2) = 1$ and $\beta^\pi_3(\mathbb{RP}^2) = 1$, refuting Sullivan/Quillen homotopy-rank recovery when `SimplyConnectedSpace` is omitted.

**Main declarations**

- `RationalHomotopy.spaceAplForms`, `RationalHomotopy.spaceAplFormsMap`, `RationalHomotopy.singularCohomologyMod`, `RationalHomotopy.singularCupProduct`, `RationalHomotopy.singularCupUnit`, `RationalHomotopy.IsSingularCohomologyRingIso`.
- `RationalHomotopy.spaceAplForms_point_quasiIso`, `RationalHomotopy.point_aplForms_singularCohomologyRingIso`, `RationalHomotopy.evenSphere_intrinsicFormality`, `RationalHomotopy.realProjectiveTwo_not_simplyConnected_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Point normalization of A_PL, intrinsic formality of even spheres over characteristic zero, and RP^2 sharpness witness. (4 declarations; Félix, Halperin & Thomas 2001; Sullivan 1977)

**Sources**: [Sullivan 1977](https://doi.org/10.1007/bf02684341), *Infinitesimal computations in topology*; [Quillen 1969](https://doi.org/10.2307/1970725), *Rational Homotopy Theory*; [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*


### Fiber-Acyclic Serre Fibrations, Torsion Eilenberg--Mac Lane Spaces, and Whitehead--Serre

`PaperLib.AlgebraicTopology.RationalHomotopy.WhiteheadSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/RationalHomotopy/WhiteheadSerre.lean) · 19 public theorems · 7 definitions · 1,294 lines

This module proves four foundational results in rational homotopy theory:

1. **Fiber-acyclic Serre fibration comparison**: if $p : E \longrightarrow B$ is a Serre fibration over a path-connected base $B$ whose fibers are path-connected and $k$-acyclic in all positive degrees, then $p$ induces isomorphisms $H_n(E; k) \cong H_n(B; k)$ in every degree (via skeletal induction on a CW base and pullback along CW approximation in general).
2. **Rational acyclicity of torsion Eilenberg--Mac Lane spaces**: every $K(G, 1)$ for a locally finite group $G$, and every $K(G, n)$ ($n \ge 1$) for a torsion abelian group $G$, has vanishing positive-degree rational singular homology.
3. **Mod-torsion rational Hurewicz and the Rational Whitehead--Serre point theorem**: for a simply connected space $X$, if $\pi_{m+2}(X, x)$ is torsion for all $m < n$, then $H_k(X; \mathbb{Q}) = 0$ for $1 \le k < n + 2$ and $\mathbb{Q} \otimes_{\mathbb{Z}} \pi_{n+2}(X, x) \simeq_{\mathbb{Q}} H_{n+2}(X; \mathbb{Q})$. Consequently, all positive-degree rational homology of $X$ vanishes if and only if all higher rationalized homotopy groups vanish (equivalently, are torsion), and for rationally elliptic simply connected spaces, $\sum b_n(X; \mathbb{Q}) = 1 \iff \sum \dim_{\mathbb{Q}}(\pi_n(X) \otimes \mathbb{Q}) = 0$.
4. **Sharpness witness on $\mathbb{RP}^2$**: $\mathbb{RP}^2$ has trivial positive-degree rational homology ($\sum b_n(\mathbb{RP}^2; \mathbb{Q}) = 1$) while $\dim_{\mathbb{Q}}(\pi_2(\mathbb{RP}^2) \otimes \mathbb{Q}) = 1$, showing that simple connectedness cannot be dropped from the Rational Whitehead--Serre theorem.

**Main declarations**

- `TauCeti.isIso_singularHomologyMap_of_serreFibrations_acyclicFiber_cw`, `TauCeti.isIso_singularHomologyMap_of_serreFibrations_acyclicFiber`, `TauCeti.isFieldHomologyEquiv_of_serreFibrations_acyclicFiber`: homology comparison for Serre fibrations with path-connected acyclic fibers.
- `TauCeti.isZero_singularHomology_rat_of_isEilenbergMacLaneSpaceOne_torsion`, `TauCeti.isZero_singularHomology_rat_of_isEilenbergMacLaneSpace_torsion`: rational acyclicity of torsion Eilenberg--Mac Lane spaces.
- `TauCeti.nConnectedCoverProj_isFieldHomologyEquiv_rat_of_isOfFinOrder`, `TauCeti.modTorsion_rationalHurewicz_and_vanishing`, `TauCeti.simplyConnected_ratHomology_zero_iff_ratHomotopy_zero`, `TauCeti.simplyConnected_ratHomology_zero_iff_isOfFinOrder`, `TauCeti.simplyConnected_bettiNumber_rat_zero_iff_homotopicalBettiNumber_zero`, `TauCeti.simplyConnected_totalRationalBetti_eq_one_iff_totalHomotopicalBetti_eq_zero`, `TauCeti.simplyConnected_totalRationalBetti_eq_one_iff_forall_homotopicalBettiNumber`, `TauCeti.simplyConnected_two_le_totalRationalBetti_of_pos_totalHomotopicalBetti`, `TauCeti.simplyConnected_eval_one_poincarePoly_eq_one_iff`: mod-torsion rational Hurewicz and Rational Whitehead--Serre point theorem.
- `TauCeti.isZero_singularHomology_rat_realProjectiveSpace_two`, `TauCeti.bettiNumber_rat_realProjectiveSpace_two`, `TauCeti.totalRationalBetti_realProjectiveSpace_two`, `TauCeti.nontrivial_ratTensor_pi_two_realProjectiveSpace_two`, `TauCeti.homotopicalBettiNumber_two_realProjectiveSpace_two`: $\mathbb{RP}^2$ sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Fiber-acyclic Serre fibration homology isomorphism, rational acyclicity of torsion K(A, n), mod-torsion rational Hurewicz theorem, and Whitehead-Serre rational equivalence. (8 declarations; Serre 1951; Serre 1953; Félix, Halperin & Thomas 2001)

**Sources**: [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; [Serre 1953](https://doi.org/10.2307/1969789), *Groupes D'Homotopie Et Classes De Groupes Abéliens*


