# Equivariant Cohomology

Area `PaperLib.AlgebraicGeometry.EquivariantCohomology` of DeepMind's PaperLib: 5 modules, 204 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FlagLocalization` | 51 | Partial-Flag Torus Localization, Iterated Laurent Constant Terms, and Grassmannian Pushforwards |
| `FlagSchubert` | 29 | Equivariant Schubert Classes on Complete Flag Manifolds |
| `FlagSchubertPieri` | 26 | Projective Pieri Residue Calculus and Graham Positivity |
| `FlagSchubertPushforward` | 47 | Equivariant Localization Pushforwards, Kronecker Duality, and `flagToProjPush` Recurrence |
| `ProjectiveCone` | 51 | Fehér–Némethi–Rimányi Projective Cone Substitution and Torus-Fixed-Point Restriction |

### Partial-Flag Torus Localization, Iterated Laurent Constant Terms, and Grassmannian Pushforwards

`PaperLib.AlgebraicGeometry.EquivariantCohomology.FlagLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EquivariantCohomology/FlagLocalization.lean) · 51 public theorems · 5 definitions · 1,468 lines

Algebraic Atiyah–Bott / Bérczi–Szenes $(1, d)$ partial-flag localization calculus, iterated multivariate Laurent constant-term (residue) theorem, divisorial constant-term extraction, and Grassmannian $\mathrm{Gr}(2, V)$ localization pushforward over arbitrary commutative rings and fields.

**Main declarations**

- `AlgebraicGeometry.dualVirtualChernSeries`, `AlgebraicGeometry.constantCoeff_dualVirtualChernSeries`, `AlgebraicGeometry.coeff_one_dualVirtualChernSeries`, `AlgebraicGeometry.mul_prod_one_sub_X_dualVirtualChernSeries`
- `AlgebraicGeometry.powerSeriesIntCoeff`, `AlgebraicGeometry.iteratedLaurentConstTerm`, `AlgebraicGeometry.iteratedLaurentConstTerm_of_natDegree_le_general`, `AlgebraicGeometry.iteratedLaurentConstTerm_of_natDegree_le`
- `AlgebraicGeometry.flagLocalizationSum`, `AlgebraicGeometry.flagLocalizationSum_eq_iteratedLaurentConstTerm`, `AlgebraicGeometry.flagLocalizationSum_of_natDegree_le`
- `AlgebraicGeometry.grassmannTwoLocalizationSum`, `AlgebraicGeometry.flagLocalizationSum_two_linear`, `AlgebraicGeometry.grassmannTwoLocalizationSum_linear_mul_prod`, `AlgebraicGeometry.grassmannTwoLocalizationSum_const_mul_prod`, `AlgebraicGeometry.grassmannTwoLocalizationSum_sum_mul_prod`, `AlgebraicGeometry.grassmannTwoLocalizationSum_linear_eq_of_exact_sum`

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*; [Bérczi & Szenes 2012](https://doi.org/10.4007/annals.2012.175.2.4), *Thom polynomials of Morin singularities*; [Duistermaat & Heckman 1982](https://doi.org/10.1007/bf01399506), *On the variation in the cohomology of the symplectic form of the reduced phase space*


### Equivariant Schubert Classes on Complete Flag Manifolds

`PaperLib.AlgebraicGeometry.EquivariantCohomology.FlagSchubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EquivariantCohomology/FlagSchubert.lean) · 29 public theorems · 5 definitions · 919 lines

Double Schubert polynomials $\mathfrak{S}_w(x; -t)$ and torus-equivariant Schubert localization classes $[X_w]_T$ and $[X^u]_T$ on the complete flag manifold $\mathrm{Fl}(n)$ over an arbitrary commutative ring $R$, constructed from Matsumoto divided-difference operators `PaperLib.MvPolynomial.permDividedDiff`.

**Main declarations**

- `AlgebraicGeometry.EquivariantFlag.doubleStaircase`, `AlgebraicGeometry.EquivariantFlag.doubleSchubertPoly`, `AlgebraicGeometry.EquivariantFlag.doubleSchubertPoly_revPerm`, `AlgebraicGeometry.EquivariantFlag.doubleSchubertPoly_sub_map_rename_swap`, `AlgebraicGeometry.EquivariantFlag.map_doubleSchubertPoly`.
- `AlgebraicGeometry.EquivariantFlag.evalAtPerm`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass`, `AlgebraicGeometry.EquivariantFlag.equivOppSchubertClass`, `AlgebraicGeometry.EquivariantFlag.map_equivSchubertClass`, `AlgebraicGeometry.EquivariantFlag.map_equivOppSchubertClass`.
- `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_sub_rename_swap`, `AlgebraicGeometry.EquivariantFlag.equivOppSchubertClass_sub_rename_swap`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_revPerm`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_eq_zero_of_not_bruhatLE`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_self`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_one`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_self_ne_zero`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_linearIndependent`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_isHomogeneous`.

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Manivel 2001](https://openalex.org/W620758547), *Symmetric Functions, Schubert Polynomials and Degeneracy Loci*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Lascoux & Schützenberger 1985](https://doi.org/10.1007/bf00398147), *Schubert polynomials and the Littlewood-Richardson rule*; [Billey 1999](https://doi.org/10.1215/s0012-7094-99-09606-0), *Kostant polynomials and the cohomology ring for G/B*; [Goresky, Kottwitz & MacPherson 1997](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*


### Projective Pieri Residue Calculus and Graham Positivity

`PaperLib.AlgebraicGeometry.EquivariantCohomology.FlagSchubertPieri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EquivariantCohomology/FlagSchubertPieri.lean) · 26 public theorems · 3 definitions · 842 lines

The Li–Ravikumar projective residue formula for intersections of $T$-invariant coordinate subspaces in $\mathbb{P}^{n - 1}$, its push-pull evaluation along $G(m, n) \xleftarrow{\pi} \mathrm{Fl}(1, m; n) \xrightarrow{\psi} \mathbb{P}^{n - 1}$, the Pascal recurrence for Pieri residue polynomials $P_{a, b, q}$, homogeneity, Graham positivity, non-vanishing, and concrete positive/negative witnesses.

**Main declarations**

- **Pieri residue polynomials**: `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_def`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_empty`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_eq_zero_of_card_ne`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_zero`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_singleton`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_pascal`.
- **Lagrange vanishing and Li–Ravikumar projective residue theorem**: `AlgebraicGeometry.EquivariantFlag.sum_inv_prod_X_sub_X_eq_zero`, `AlgebraicGeometry.EquivariantFlag.sum_prod_div_prod_eq_pieriResiduePoly`, `AlgebraicGeometry.EquivariantFlag.projPushPt_projSubspaceClass_mul`, `AlgebraicGeometry.EquivariantFlag.partialToGrassPushPull_projSubspaceClass`.
- **Graham positivity, homogeneity, and non-vanishing**: `AlgebraicGeometry.EquivariantFlag.grahamSubsemiring`, `AlgebraicGeometry.EquivariantFlag.IsGrahamPositive`, `AlgebraicGeometry.EquivariantFlag.isGrahamPositive_X_sub_X_of_lt`, `AlgebraicGeometry.EquivariantFlag.isGrahamPositive_pieriResiduePoly`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_isHomogeneous`, `AlgebraicGeometry.EquivariantFlag.pieriResiduePoly_ne_zero`, `AlgebraicGeometry.EquivariantFlag.not_isGrahamPositive_X_sub_X_of_gt`.

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Manivel 2001](https://openalex.org/W620758547), *Symmetric Functions, Schubert Polynomials and Degeneracy Loci*; [Graham 2001](https://doi.org/10.1215/s0012-7094-01-10935-6), *Positivity in equivariant Schubert calculus*; [Knutson & Tao 2003](https://doi.org/10.1215/s0012-7094-03-11922-5), *Puzzles and (equivariant) cohomology of Grassmannians*; [Sottile 1996](https://doi.org/10.5802/aif.1508), *Pieri's formula for flag manifolds and Schubert polynomials*


### Equivariant Localization Pushforwards, Kronecker Duality, and `flagToProjPush` Recurrence

`PaperLib.AlgebraicGeometry.EquivariantCohomology.FlagSchubertPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EquivariantCohomology/FlagSchubertPushforward.lean) · 47 public theorems · 22 definitions · 1,442 lines

Atiyah–Bott torus localization pushforwards and pullbacks along the geometric correspondence $\mathrm{Fl}(n) \xrightarrow{\varphi} G(m, n) \xleftarrow{\pi} \mathrm{Fl}(1, m; n) \xrightarrow{\psi} \mathbb{P}^{n - 1}$, equivariant Kronecker duality for $[X_w]_T$ and $[X^u]_T$, integral equivariant Schubert structure constants $c_{w, v}^u \in R[t_0, \dots, t_{n-1}]$, projective subspace classes $[L_S]_T$, and divided-difference recurrences for $\psi_* \pi^* \varphi_*([X_w]_T [X^u]_T)$.

**Main declarations**

- **Tangent Euler classes and fixed-point projections**: `AlgebraicGeometry.EquivariantFlag.flagEulerClass`, `AlgebraicGeometry.EquivariantFlag.grassEulerClass`, `AlgebraicGeometry.EquivariantFlag.projEulerClass`, `AlgebraicGeometry.EquivariantFlag.grassFixedPt`, `AlgebraicGeometry.EquivariantFlag.flagToGrassFiberEuler`, `AlgebraicGeometry.EquivariantFlag.partialToProjFiberEuler`, `AlgebraicGeometry.EquivariantFlag.flagEulerClass_eq_mul_grassEulerClass`, `AlgebraicGeometry.EquivariantFlag.grassEulerClass_mul_projFiber_eq`.
- **Atiyah–Bott pushforward/pullback maps, projection formulas, and Kronecker duality**: `AlgebraicGeometry.EquivariantFlag.flagPushPt`, `AlgebraicGeometry.EquivariantFlag.grassPushPt`, `AlgebraicGeometry.EquivariantFlag.projPushPt`, `AlgebraicGeometry.EquivariantFlag.flagToGrassPull`, `AlgebraicGeometry.EquivariantFlag.flagToGrassPush`, `AlgebraicGeometry.EquivariantFlag.partialToGrassPull`, `AlgebraicGeometry.EquivariantFlag.partialToProjPull`, `AlgebraicGeometry.EquivariantFlag.partialToProjPush`, `AlgebraicGeometry.EquivariantFlag.partialToGrassPush`, `AlgebraicGeometry.EquivariantFlag.partialPushPt`, `AlgebraicGeometry.EquivariantFlag.flagPushPt_mul_flagToGrassPull`, `AlgebraicGeometry.EquivariantFlag.grassPushPt_mul_partialPushPull`, `AlgebraicGeometry.EquivariantFlag.flagPushPt_equivSchubertClass_mul_opp`, `AlgebraicGeometry.EquivariantFlag.equivSchubertCoeff`, `AlgebraicGeometry.EquivariantFlag.equivSchubertClass_mul_eq_sum`, `AlgebraicGeometry.EquivariantFlag.algebraMap_equivSchubertCoeff_eq_flagPushPt`.
- **Projective subspace classes and `flagToProjPush` recurrence**: `AlgebraicGeometry.EquivariantFlag.projSubspaceClass`, `AlgebraicGeometry.EquivariantFlag.projSubspaceClass_sub_rename_swap`, `AlgebraicGeometry.EquivariantFlag.flagToProjPush`, `AlgebraicGeometry.EquivariantFlag.flagToProjPush_revPerm_mul_opp`, `AlgebraicGeometry.EquivariantFlag.flagToProjPush_schubert_mul_opp_step`.

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Brion 1998](https://doi.org/10.1007/978-94-015-9131-7_1), *Equivariant cohomology and equivariant intersection theory*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*; [Goresky, Kottwitz & MacPherson 1997](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Billey 1999](https://doi.org/10.1215/s0012-7094-99-09606-0), *Kostant polynomials and the cohomology ring for G/B*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*


### Fehér–Némethi–Rimányi Projective Cone Substitution and Torus-Fixed-Point Restriction

`PaperLib.AlgebraicGeometry.EquivariantCohomology.ProjectiveCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EquivariantCohomology/ProjectiveCone.lean) · 51 public theorems · 10 definitions · 782 lines

This module develops the algebraic formalism of Fehér–Némethi–Rimányi projective cone substitution and torus-fixed-point restriction in equivariant cohomology of projective space:

1. **Torus weight tuples and the scalar-coweight condition** (`torusWeight`, `HasScalarCoweight`): for an integral weight matrix `s : Fin n → Fin k → ℤ`, the linear torus weights `torusWeight s j = ∑ i, (s j i : R) • MvPolynomial.X i` in `MvPolynomial (Fin k) R` and the condition `HasScalarCoweight s rVec r` expressing that `r ≠ 0` and the one-parameter coweight `rVec : Fin k → ℤ` pairs with every coordinate weight to the constant `r`.
2. **Equivariant cohomology of projective space** (`projEquivRelPoly`, `ProjEquivCohom`, `tautologicalClass`, `projEquivCohomBase`, `restrictFixedPtHom`, `restrictFixedPt_injective_of_pairwise_ne`): the monic universal relation polynomial $\prod_{j} (\xi - w_j)$ of degree $n$, the quotient ring $H^*_T(\mathbb{P}^{n-1}; R) = R[\alpha_1, \dots, \alpha_k][\xi] / \prod_j (\xi - w_j)$, the fixed-point restriction maps $\xi \mapsto w_j$, and equivariant localization injectivity over integral domains with pairwise distinct weights.
3. **Fehér–Némethi–Rimányi projective cone substitution** (`projConeShift`, `projConeSubstPoly`, `projConeSubst`, `restrictFixedPt_projConeSubst`, `projConeShift_torusWeight_self`, `projConeShift_torusWeight_apply`): over any commutative $\mathbb{Q}$-algebra $R$, the affine shift $\alpha_i \mapsto \alpha_i - \frac{r_i}{r} t$, the projective cone substitution $\alpha_i \mapsto \alpha_i - \frac{r_i}{r} \xi$, its commutation with fixed-point restriction, coordinate-axis vanishing and weight-difference formulas under `HasScalarCoweight`, homogeneous invariance under scalar shifts, and nontrivial positive and negative witnesses.

**Main declarations**

- `AlgebraicGeometry.torusWeight`, `AlgebraicGeometry.HasScalarCoweight`, `AlgebraicGeometry.HasScalarCoweight.comp`, `AlgebraicGeometry.HasScalarCoweight.smul`.
- `AlgebraicGeometry.projEquivRelPoly`, `AlgebraicGeometry.monic_projEquivRelPoly`, `AlgebraicGeometry.natDegree_projEquivRelPoly`, `AlgebraicGeometry.ProjEquivCohom`, `AlgebraicGeometry.tautologicalClass`, `AlgebraicGeometry.projEquivCohomBase`, `AlgebraicGeometry.projEquivCohomBase_injective`, `AlgebraicGeometry.prod_tautologicalClass_sub_projEquivCohomBase`, `AlgebraicGeometry.restrictFixedPtHom`, `AlgebraicGeometry.restrictFixedPt_injective_of_pairwise_ne`, `AlgebraicGeometry.injective_pi_restrictFixedPtHom`.
- `AlgebraicGeometry.projConeShift`, `AlgebraicGeometry.projConeSubstPoly`, `AlgebraicGeometry.projConeSubst`, `AlgebraicGeometry.restrictFixedPt_projConeSubst`, `AlgebraicGeometry.projConeShift_torusWeight`, `AlgebraicGeometry.projConeShift_torusWeight_apply`, `AlgebraicGeometry.projConeSubst_torusWeight`, `AlgebraicGeometry.projConeShift_torusWeight_self`, `AlgebraicGeometry.eval_projConeShift_smul_of_isHomogeneous`, `AlgebraicGeometry.eval_projConeShift_smul_of_isHomogeneous_one`, `AlgebraicGeometry.eval_restrictFixedPt_projConeSubst_smul`, `AlgebraicGeometry.isHomogeneous_projConeShift`.

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Brion 1998](https://doi.org/10.1007/978-94-015-9131-7_1), *Equivariant cohomology and equivariant intersection theory*; [Fehér & Rimányi 2003](https://doi.org/10.2478/bf02475176), *Schur and Schubert polynomials as Thom polynomials—cohomology of moduli spaces*; [Fehér & Rimányi 2004](https://doi.org/10.1090/conm/354/06475), *Calculation of Thom polynomials and other cohomological obstructions for group actions*; [Goresky, Kottwitz & MacPherson 1997](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Quillen 1971](https://doi.org/10.2307/1970770), *The Spectrum of an Equivariant Cohomology Ring: I*


