# Quantum Flag

Area `PaperLib.AlgebraicGeometry.QuantumFlag` of DeepMind's PaperLib: 7 modules, 384 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlcoveFloorSum` | 20 | Alcove Separation Floor-Sum Formulas and Parabolic Dimension-Zero Characterization |
| `LaurentBundle` | 68 | Two-Chart Algebraic Laurent Bundles and Diagonal Splitting Cohomology |
| `LaurentExtension` | 37 | Upper-Triangular Laurent Extensions and Nodal Tree Gluing |
| `NilHecke` | 66 | Level-Zero Kostant–Kumar Affine Nil-Hecke Generators and Subword Localization |
| `NilHeckeBraid` | 25 | Affine Nil-Hecke Braid Invariance, Matsumoto Operators, and Affine Schubert Classes |
| `ParabolicAffineWeyl` | 62 | Parabolic Affine Weyl Coset Representatives, Chamber Criteria, and Coroot-Lattice Bijection |
| `QuantumModule` | 106 | Curve-Class Lattices, Quantum Schubert Modules, and Constructive Rank-One `QH_T(ℙ¹)` |

### Alcove Separation Floor-Sum Formulas and Parabolic Dimension-Zero Characterization

`PaperLib.AlgebraicGeometry.QuantumFlag.AlcoveFloorSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/AlcoveFloorSum.lean) · 20 public theorems · 5 definitions · 1,122 lines

Let `P : RootPairing ι R M N` be a finite reduced crystallographic irreducible root pairing over a linearly ordered field `R` equipped with a `FloorRing R` structure and base `b : P.Base`, open fundamental alcove `RootPairing.fundamentalAlcove P b`, finite Weyl group `P.weylGroup`, coroot lattice `P.corootSpan ℤ`, and affine Weyl group `P.affineWeylGroup` endowed with the Coxeter system `RootPairing.AffineCoxeter.affineCoxeterSystem P b`.

**Main declarations**

- `RootPairing.Base.parabolicSignA`, `RootPairing.Base.parabolicSignB`, `RootPairing.Base.negEvalSet_coweightAct_eq`, `RootPairing.Base.mapsTo_leviPosRoots_posRoots_of_isMinimalCosetRep`, `RootPairing.Base.length_eq_neg_sum_floor_neg_of_isMinimalCosetRep`.
- `RootPairing.AffineCoxeter.intCast_length_weylPointTrans_eq_sum_floor`, `RootPairing.AffineCoxeter.intRootEval`, `RootPairing.AffineCoxeter.parabolicDegreeDefect`, `RootPairing.AffineCoxeter.parabolicDegreeDefectSummand`, `RootPairing.AffineCoxeter.parabolicDegreeDefect_eq_sum`, `RootPairing.AffineCoxeter.parabolicDegreeDefect_summand_nonneg`, `RootPairing.AffineCoxeter.parabolicDegreeDefect_nonneg`, `RootPairing.AffineCoxeter.parabolicDegreeDefect_eq_zero_iff`, `RootPairing.AffineCoxeter.eq_and_sub_mem_leviCorootSpan_of_parabolicDegreeDefect_eq_zero`.
- `RootPairing.AffineCoxeter.a2_alcoveFloorSum_dimensionZero_witness`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Shi 1987](https://doi.org/10.1112/jlms/s2-35.1.42), *Alcoves Corresponding to an Affine Weyl Group*; [Woodward 2005](https://doi.org/10.1090/s0002-9939-05-07709-9), *On D. Peterson's comparison formula for Gromov-Witten invariants of G/P*; [Fulton & Woodward 2004](https://doi.org/10.1090/s1056-3911-04-00365-0), *On the quantum product of Schubert classes*


### Two-Chart Algebraic Laurent Bundles and Diagonal Splitting Cohomology

`PaperLib.AlgebraicGeometry.QuantumFlag.LaurentBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/LaurentBundle.lean) · 68 public theorems · 33 definitions · 833 lines

For a commutative ring `R` and an `R`-module `V`, we model algebraic vector bundles on $\mathbb{P}^1_R = \mathrm{Spec}\,R[z] \cup \mathrm{Spec}\,R[z^{-1}]$ trivialized on the two standard affine charts and glued along $\mathbb{G}_m = \mathrm{Spec}\,R[z, z^{-1}]$ via Laurent modules `LaurentModule V = (ℤ →₀ V)` and two-chart Čech complexes (`cechDiff`, `laurentH0`, `laurentH1`, `posTransition`), proving positive-power kernel/cokernel reductions, monomial shift bases, and diagonal weight bundle $H^1$ bases on $V_1 = A \to_0 R$.

**Main declarations**

- `AlgebraicGeometry.LaurentBundle.LaurentModule`, `posChartSubmodule`, `negChartSubmodule`, `strictPosSubmodule`, `projStrictPos`, `projNegChart`, `cechDiff`, `laurentH0`, `laurentH1`, `posTransition`, `laurentH0EquivKerPos`, `cokerPosEquivLaurentH1`
- `AlgebraicGeometry.LaurentBundle.monomialShift`, `laurentH0MonomialShiftBasis`, `laurentH1MonomialShiftBasis`, `diagonalTransition`, `LaurentObstructionIdx`, `projDiagObs`, `liftDiagObs`, `laurentH1DiagonalEquiv`, `laurentH1DiagonalBasis`, `finrank_laurentH1_diagonalTransition`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1957](https://doi.org/10.2307/2372388), *Sur La Classification Des Fibres Holomorphes Sur La Sphere de Riemann*; [Backelin & Kremnizer 2005](https://doi.org/10.1016/j.aim.2005.04.012), *Quantum flag varieties, equivariant quantum D-modules, and localization of quantum groups*


### Upper-Triangular Laurent Extensions and Nodal Tree Gluing

`PaperLib.AlgebraicGeometry.QuantumFlag.LaurentExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/LaurentExtension.lean) · 37 public theorems · 13 definitions · 645 lines

Building on the two-chart Laurent bundle framework in `PaperLib.AlgebraicGeometry.QuantumFlag.LaurentBundle`, we formalize:

- **Upper-triangular block-extension vanishing, $H^0$ kernel splitting, and sharpness**: For $\Psi(u_1, u_2) = (A(z) u_1 + B(z) u_2,\; u_2)$ (`upperTriangularTransition`), surjectivity of the truncated positive-mode evaluation map `truncatedEval d B` implies surjectivity of $\Psi_{> 0}$ and kills $H^1(\mathbb{P}^1; \mathcal{E}(\Psi))$ over any commutative ring `R` (`subsingleton_laurentH1_upperTriangularTransition`); the composition `truncatedEval d B ∘ₗ h0ToBase d B` vanishes (`truncatedEval_comp_h0ToBase`); under the degree bound $B(\zeta)_m(\alpha) \neq 0 \implies m < d(\alpha)$, $H^0(\mathbb{P}^1; \mathcal{E}(\Psi))$ splits canonically as $H^0(\mathbb{P}^1; \mathcal{E}(A)) \oplus \ker(\mathrm{truncatedEval})$ (`upperTriangularH0Equiv`, `range_h0ToBase_eq_ker_truncatedEval`); when $B = 0$ and some $d(\alpha) \ge 2$, $H^1$ is nontrivial (`nontrivial_laurentH1_upperTriangularTransition_zero`).
- **Nodal tree attachment cohomology vanishing**: For nodal evaluation maps $\mathrm{ev}_0, \mathrm{ev}_T$, surjectivity of every tree evaluation $\mathrm{ev}_{T, j}$ implies surjectivity of `nodalGluingDiff ev₀ evT`, kills `nodalGluingCoker`, and forces $H^1$ of the attached nodal curve to vanish via the normalization exact sequence (`subsingleton_of_nodalGluingCoker_exact`, `subsingleton_of_nodalGluing_exact`).

**Main declarations**

- `AlgebraicGeometry.LaurentBundle.extB`, `truncatedEval`, `upperTriangularTransition`, `h0ToBase`
- `AlgebraicGeometry.LaurentBundle.upperTriangularH0Equiv`, `range_h0ToBase_eq_ker_truncatedEval`
- `AlgebraicGeometry.LaurentBundle.surjective_posTransition_upperTriangularTransition`, `subsingleton_laurentH1_upperTriangularTransition`, `laurentH1UpperTriangularZeroEquiv`, `nontrivial_laurentH1_upperTriangularTransition_zero`, `card_obstruction_le_finrank_quotient_h0ToBase`
- `AlgebraicGeometry.LaurentBundle.nodalGluingDiff`, `nodalGluingH0`, `nodalGluingCoker`, `surjective_nodalGluingDiff`, `subsingleton_nodalGluingCoker`, `subsingleton_of_nodalGluingCoker_exact`, `subsingleton_of_nodalGluing_exact`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Grothendieck 1957](https://doi.org/10.2307/2372388), *Sur La Classification Des Fibres Holomorphes Sur La Sphere de Riemann*; [Fulton & Woodward 2004](https://doi.org/10.1090/s1056-3911-04-00365-0), *On the quantum product of Schubert classes*


### Level-Zero Kostant–Kumar Affine Nil-Hecke Generators and Subword Localization

`PaperLib.AlgebraicGeometry.QuantumFlag.NilHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/NilHecke.lean) · 66 public theorems · 16 definitions · 969 lines

Let `P : RootPairing ι R M N` be a finite crystallographic root pairing over an ordered field `R` with simple base `b : P.Base`, building on `PaperLib.AlgebraicGeometry.QuantumFlag.ParabolicAffineWeyl`. Following Kostant–Kumar and Peterson–Lam, this module develops the level-zero twisted group algebra, simple nil-Hecke generators, and subword localization formula:

1. **Linear projection and coroot-lattice action**: `affineLinearProj : P.affineWeylGroup →* P.weylGroup` compatible with `P.coweightAct` and `P.weylPointTransEquiv`, plus the `P.affineWeylGroup` action on `P.corootSpan ℤ`.
2. **Admissible weight lattices and twisted group algebra**: `IsWeightLattice` on a free `R₀`-submodule `Λ ⊆ M` (instantiated for `P.rootSpan ℤ`, `P.flip.coweightLattice`, and `⊤`), level-zero `P.affineWeylGroup` actions on `S = SymmetricAlgebra R₀ Λ` and `K = FractionRing (SymmetricAlgebra R₀ Λ)`, and `nilHeckeActHom` on `AddMonoidAlgebra K (P.corootSpan ℤ)` with basepoint generator `etaZero`.
3. **Demazure divided differences, nil-Hecke generators, and subword localization**: simple divided-difference operators `affineDividedDifference`, generators `nilHeckeGen`, quadratic nilpotency `nilHeckeGen_mul_self`, reflection identity `single_affineSimpleRefl_eq`, Leibniz commutation `nilHeckeGen_mul_scalar`, word products `nilHeckeWordProd`, and the Kostant–Kumar subword localization formulas `nilHeckeWordProd_eq_sum_subword` and `nilHeckeWordProd_smul_etaZero`.

**Main declarations**

- `RootPairing.AffineNilHecke.affineLinearProj`, `RootPairing.AffineNilHecke.IsWeightLattice`, `RootPairing.AffineNilHecke.nilHeckeActHom`, `RootPairing.AffineNilHecke.etaZero`.
- `RootPairing.AffineNilHecke.affineDividedDifference`, `RootPairing.AffineNilHecke.nilHeckeGen`, `RootPairing.AffineNilHecke.nilHeckeWordProd`, `RootPairing.AffineNilHecke.affineSubwordProd`, `RootPairing.AffineNilHecke.affineSubwordPrefixProd`, `RootPairing.AffineNilHecke.affineSubwordFactor`.
- `RootPairing.AffineNilHecke.nilHeckeGen_mul_self`, `RootPairing.AffineNilHecke.single_affineSimpleRefl_eq`, `RootPairing.AffineNilHecke.nilHeckeGen_mul_scalar`, `RootPairing.AffineNilHecke.nilHeckeWordProd_eq_sum_subword`, `RootPairing.AffineNilHecke.nilHeckeWordProd_smul_etaZero`, `RootPairing.AffineNilHecke.a2_isWeightLattice_witness`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kostant & Kumar 1986](https://doi.org/10.1016/0001-8708(86)90101-5), *The nil Hecke ring and cohomology of G/P for a Kac-Moody group G*; [Mihalcea 2007](https://doi.org/10.1215/s0012-7094-07-14024-9), *On equivariant quantum cohomology of homogeneous spaces: Chevalley formulae and algorithms*


### Affine Nil-Hecke Braid Invariance, Matsumoto Operators, and Affine Schubert Classes

`PaperLib.AlgebraicGeometry.QuantumFlag.NilHeckeBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/NilHeckeBraid.lean) · 25 public theorems · 5 definitions · 1,172 lines

Let `P : RootPairing ι R M N` be a finite reduced crystallographic irreducible root pairing over an Archimedean linearly ordered field `R` with simple base `b : P.Base`, and let `Λ ⊆ M` be a free `R₀`-submodule satisfying `RootPairing.AffineNilHecke.IsWeightLattice R₀ P Λ`, building on `PaperLib.AlgebraicGeometry.QuantumFlag.NilHecke`. Following Kostant–Kumar and Peterson–Lam, this module establishes the affine braid relations for simple nil-Hecke generators, constructs the reduced-word-independent basis operators `A_g`, and defines affine Schubert classes and the integral equivariant homology module of the affine Grassmannian:

1. **Dihedral and affine Coxeter braid relations**: rank-two Kostant–Kumar braid identities for Coxeter orders `m = 2, 3, 4, 6`, identification of finite entries of `affineCoxeterMatrix P b` with finite Weyl reflection orders via wall-intersection points, and the general braid theorem `prod_map_nilHeckeGen_braidWord`.
2. **Matsumoto operators and nil-Hecke subring**: well-defined operators `nilHeckeElem`, reduced-word evaluation `nilHeckeWordProd_eq_nilHeckeElem`, non-reduced vanishing `nilHeckeWordProd_eq_zero_of_not_isReduced`, product rules `nilHeckeElem_mul`, `nilHeckeGen_mul_nilHeckeElem_of_isLeftDescent`, and `nilHeckeGen_mul_nilHeckeElem_of_not_isLeftDescent`, and the integral nil-Hecke subring `nilHeckeSubring` containing all `nilHeckeElem` and group basis elements `SkewMonoidAlgebra.single g 1`.
3. **Affine Schubert classes and equivariant Grassmannian homology**: classes `affineSchubertClass` (`ξ_u = A_u • η_0`), reduced-word subword expansion `affineSchubertClass_eq_sum_subword`, the `S`-submodule `affineGrassmannianHomology` spanned by `{ξ_u | IsGrassmannianCosetRep P b u}`, and the rational `A_2` witness `a2_affineSchubertClass_witness`.

**Main declarations**

- `RootPairing.AffineNilHecke.prod_map_nilHeckeGen_braidWord`.
- `RootPairing.AffineNilHecke.nilHeckeElem`, `RootPairing.AffineNilHecke.nilHeckeWordProd_eq_nilHeckeElem`, `RootPairing.AffineNilHecke.nilHeckeWordProd_eq_zero_of_not_isReduced`, `RootPairing.AffineNilHecke.nilHeckeElem_mul`, `RootPairing.AffineNilHecke.nilHeckeGen_mul_nilHeckeElem_of_isLeftDescent`, `RootPairing.AffineNilHecke.nilHeckeGen_mul_nilHeckeElem_of_not_isLeftDescent`.
- `RootPairing.AffineNilHecke.nilHeckeSubring`, `RootPairing.AffineNilHecke.nilHeckeElem_mem_nilHeckeSubring`, `RootPairing.AffineNilHecke.single_mem_nilHeckeSubring`.
- `RootPairing.AffineNilHecke.affineSchubertClass`, `RootPairing.AffineNilHecke.affineSchubertClass_eq_nilHeckeWordProd_smul_etaZero`, `RootPairing.AffineNilHecke.affineSchubertClass_eq_sum_subword`.
- `RootPairing.AffineNilHecke.affineGrassmannianHomology`, `RootPairing.AffineNilHecke.affineSchubertClass_mem_affineGrassmannianHomology`, `RootPairing.AffineNilHecke.etaZero_mem_affineGrassmannianHomology`, `RootPairing.AffineNilHecke.a2_affineSchubertClass_witness`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kostant & Kumar 1986](https://doi.org/10.1016/0001-8708(86)90101-5), *The nil Hecke ring and cohomology of G/P for a Kac-Moody group G*; [Shi 1987](https://doi.org/10.1112/jlms/s2-35.1.42), *Alcoves Corresponding to an Affine Weyl Group*


### Parabolic Affine Weyl Coset Representatives, Chamber Criteria, and Coroot-Lattice Bijection

`PaperLib.AlgebraicGeometry.QuantumFlag.ParabolicAffineWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/ParabolicAffineWeyl.lean) · 62 public theorems · 12 definitions · 947 lines

Let `P : RootPairing ι R M N` be a finite reduced crystallographic irreducible root pairing over an Archimedean linearly ordered field `R` with base `b : P.Base`, open fundamental alcove `RootPairing.fundamentalAlcove P b`, flipped open dominant chamber `RootPairing.openDominantChamber P.flip b.flip`, finite Weyl group `P.weylGroup`, coroot lattice `P.corootSpan ℤ`, and affine Weyl group `P.affineWeylGroup` endowed with the Coxeter system `RootPairing.AffineCoxeter.affineCoxeterSystem P b` on `Option b.support`.

**Main declarations**

- `RootPairing.coweightAct`, `RootPairing.weylToAffine`, `RootPairing.corootTrans`, `RootPairing.weylPointTrans`, `RootPairing.weylPointTransEquiv`.
- `RootPairing.Base.leviCorootSpan`, `RootPairing.Base.coweightAct_inv_coweightAct_sub_mem_leviCorootSpan`, `RootPairing.Base.IsParabolicRootCondition`, `RootPairing.Base.IsParabolicAffine`, `RootPairing.Base.isParabolicRootCondition_iff_isParabolicAffine`, `RootPairing.Base.IsParabolicCoweight`, `RootPairing.Base.exists_isParabolicCoweight`.
- `RootPairing.AffineCoxeter.finiteSimpleSet`, `RootPairing.AffineCoxeter.IsGrassmannianCosetRep`, `RootPairing.AffineCoxeter.isGrassmannianCosetRep_iff_inv_apply_mem_openDominantChamber`, `RootPairing.AffineCoxeter.isGrassmannianCosetRep_weylPointTrans_iff_sub_mem`, `RootPairing.AffineCoxeter.isGrassmannianCosetRep_weylPointTrans_iff_intPair`, `RootPairing.AffineCoxeter.grassmannianCosetRepEquivCorootSpan`, `RootPairing.AffineCoxeter.apply_zero_ne_of_length_lt_of_isGrassmannianCosetRep`, `RootPairing.AffineCoxeter.posEvalSet_weylPointTrans_eq`.
- `RootPairing.AffineCoxeter.a2_parabolicAffine_grassmannian_witness`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Shi 1987](https://doi.org/10.1112/jlms/s2-35.1.42), *Alcoves Corresponding to an Affine Weyl Group*; [Woodward 2005](https://doi.org/10.1090/s0002-9939-05-07709-9), *On D. Peterson's comparison formula for Gromov-Witten invariants of G/P*


### Curve-Class Lattices, Quantum Schubert Modules, and Constructive Rank-One `QH_T(ℙ¹)`

`PaperLib.AlgebraicGeometry.QuantumFlag.QuantumModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/QuantumFlag/QuantumModule.lean) · 106 public theorems · 38 definitions · 1,034 lines

For a root pairing `P : RootPairing ι R M N` with base `b : P.Base` and parabolic subset `J : Set b.support`, this module constructs the curve-class lattice `b.CorootQuotient J`, effective curve monoid `b.effectiveCorootMonoid J`, parabolic minimal coset representatives `b.ParabolicCosetRep J`, equivariant/quantum/localized Schubert free modules, and constructive rank-one equivariant small quantum cohomology `AlgebraicGeometry.EquivariantQuantumP1`.

**Main declarations**

- `RootPairing.Base.leviCorootSubmodule`, `RootPairing.Base.CorootQuotient`, `RootPairing.Base.corootQuotientMk`, `RootPairing.Base.corootQuotientEmptyEquiv`, `RootPairing.Base.effectiveCorootMonoid`, `RootPairing.Base.mem_effectiveCorootMonoid_iff`, `RootPairing.Base.corootQuotientCoord`, `RootPairing.Base.eq_zero_of_mem_of_neg_mem_effectiveCorootMonoid`.
- `RootPairing.Base.ParabolicCosetRep`, `RootPairing.Base.minParabolicCosetRep`, `RootPairing.Base.EffectiveQuantumCoeff`, `RootPairing.Base.LocalizedQuantumCoeff`, `RootPairing.Base.quantumCoeffToLocalizedAlgHom`, `RootPairing.Base.EquivariantFlagModule`, `RootPairing.Base.QuantumSchubertModule`, `RootPairing.Base.LocalizedQuantumModule`, `RootPairing.Base.quantumToLocalizedLinearMap`, `RootPairing.Base.localizedGeneratingSeriesEquiv`.
- `AlgebraicGeometry.EquivariantQuantumP1`, `AlgebraicGeometry.EquivariantQuantumP1.sigmaS`, `AlgebraicGeometry.EquivariantQuantumP1.schubertBasis`, `AlgebraicGeometry.EquivariantQuantumP1.equivSmallQuantumP1`, `AlgebraicGeometry.EquivariantQuantumP1.quotientAlgEquiv`, `AlgebraicGeometry.EquivariantQuantumP1.toLocalizedAlgHom`, `AlgebraicGeometry.EquivariantQuantumP1.modQuantumIdealAlgEquiv`, `AlgebraicGeometry.EquivariantQuantumP1.isNilpotent_sigmaS_zero_iff`, `AlgebraicGeometry.EquivariantQuantumP1.not_isNilpotent_sigmaS_zero_of_ne_zero`.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Fulton & Woodward 2004](https://doi.org/10.1090/s1056-3911-04-00365-0), *On the quantum product of Schubert classes*; [Mihalcea 2007](https://doi.org/10.1215/s0012-7094-07-14024-9), *On equivariant quantum cohomology of homogeneous spaces: Chevalley formulae and algorithms*; [Kim 1999](https://doi.org/10.2307/121021), *Quantum Cohomology of Flag Manifolds G/B and Quantum Toda Lattices*; [Woodward 2005](https://doi.org/10.1090/s0002-9939-05-07709-9), *On D. Peterson's comparison formula for Gromov-Witten invariants of G/P*


