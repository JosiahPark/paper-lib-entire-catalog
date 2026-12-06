# Galois Weil Selmer

Area `PaperLib.NumberTheory.GaloisWeilSelmer` of DeepMind's PaperLib: 8 modules, 389 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteGaloisFrobenius` | 93 | Local–Global Absolute Galois Subgroups, Upper Ramification, and Frobenius Density |
| `AdelesIdelesCFT` | 21 | Idelic Class Field Reciprocity and Class-Field Lattice |
| `CMReflexNorm` | 27 | CM Types, Reflex Subfields, and Algebraic and Idelic Reflex Norms |
| `ClassGroupMalle` | 17 | $\ell$-Primary Class Groups, Malle's Exponent, Extension Counting, and Conjectures |
| `GaloisCohomologyDuality` | 24 | Unramified Local Duality and Tate–Nakayama Torus Duality |
| `GlobalSelmer` | 52 | Global Arithmetic Selmer Groups, Linear Continuous Cohomology, and Minkowski Triviality |
| `MatrixGaloisRep` | 80 | Continuous Matrix Galois Representations, Kummer Duals, and Integral Lattices |
| `WeilGroups` | 75 | Archimedean and Global Weil Groups and Local Weil–Deligne Modules |

### Local–Global Absolute Galois Subgroups, Upper Ramification, and Frobenius Density

`PaperLib.NumberTheory.GaloisWeilSelmer.AbsoluteGaloisFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/AbsoluteGaloisFrobenius.lean) · 93 public theorems · 21 definitions · 1,439 lines

Profinite Galois-theoretic foundations connecting local and global absolute Galois groups of local fields and algebraic number fields, formalized under standard Lean axioms:

1. **Embedded local decomposition, inertia, and wild inertia subgroups**: separable-closure transport (`NumberTheory.Galois.sepClosureInertiaSubgroup`, `NumberTheory.Galois.sepClosureWildInertiaSubgroup`), embedded subgroups `NumberTheory.Galois.localDecompositionSubgroup`, `NumberTheory.Galois.localInertiaSubgroup`, `NumberTheory.Galois.localWildInertiaSubgroup`, and `NumberTheory.Galois.archimedeanDecompositionSubgroup`, existence and `G_K`-conjugacy uniqueness of local embeddings, closedness, normal subgroup chains, embedding-independence of normal-subgroup containment, and archimedean order bounds (`∣ 2`, trivial at complex places).
2. **Absolute upper-numbering ramification filtration and infinite Herbrand theorem**: `NumberTheory.Galois.finiteGaloisUpperRamificationGroup`, `NumberTheory.Galois.absoluteUpperRamificationGroup`, and `NumberTheory.Galois.sepClosureUpperRamificationGroup`, closedness, normality, antitonicity, infinite Herbrand surjectivity onto `Gal(L/F)^u`, and boundary identifications at `-1`, `0`, and `u > 0`.
3. **Global Galois group with restricted ramification**: `NumberTheory.Galois.unramifiedOutsideNormalKernel`, `NumberTheory.Galois.GaloisGroupUnramifiedOutside`, `NumberTheory.Galois.mkUnramifiedOutside`, and universal descent into Hausdorff topological groups (`NumberTheory.Galois.existsUnique_comp_mkUnramifiedOutside_iff`).
4. **Geometric Frobenius lifts, geometric Artin symbols, and profinite Chebotarev density**: `NumberTheory.Galois.IsGeomFrobeniusLift`, `NumberTheory.Galois.IsSepGeomFrobeniusLift`, `NumberTheory.Galois.isGeomFrobeniusLift_of_mk_eq_geometricArtinMap_uniformizer`, `NumberField.geomArtinSymbol` with tower and local uniformizer compatibility, profinite Chebotarev topological density in `G_K` and `G_{K, S_f}`, and explicit cyclotomic separation in `ℚ(ζ₅)/ℚ` at `(2)`.

**Main declarations**

- `NumberTheory.Galois.sepClosureInertiaSubgroup`, `NumberTheory.Galois.sepClosureWildInertiaSubgroup`, `NumberTheory.Galois.localDecompositionSubgroup`, `NumberTheory.Galois.localInertiaSubgroup`, `NumberTheory.Galois.localWildInertiaSubgroup`, `NumberTheory.Galois.archimedeanDecompositionSubgroup`.
- `NumberTheory.Galois.finiteGaloisUpperRamificationGroup`, `NumberTheory.Galois.absoluteUpperRamificationGroup`, `NumberTheory.Galois.map_restrictNormalHom_absoluteUpperRamificationGroup`, `NumberTheory.Galois.sepClosureUpperRamificationGroup`.
- `NumberTheory.Galois.unramifiedOutsideNormalKernel`, `NumberTheory.Galois.GaloisGroupUnramifiedOutside`, `NumberTheory.Galois.mkUnramifiedOutside`, `NumberTheory.Galois.liftUnramifiedOutside`, `NumberTheory.Galois.existsUnique_comp_mkUnramifiedOutside_iff`.
- `NumberTheory.Galois.IsGeomFrobeniusLift`, `NumberTheory.Galois.IsSepArithFrobeniusLift`, `NumberTheory.Galois.IsSepGeomFrobeniusLift`, `NumberTheory.Galois.isGeomFrobeniusLift_of_mk_eq_geometricArtinMap_uniformizer`, `NumberTheory.Galois.exists_isGeomFrobeniusLift_mk_eq_geometricArtinMap_uniformizer`, `NumberField.geomArtinSymbol`, `NumberTheory.Galois.arithFrobeniusElementSet`, `NumberTheory.Galois.geomFrobeniusElementSet`, `NumberTheory.Galois.dense_arithFrobeniusElementSet`, `NumberTheory.Galois.dense_geomFrobeniusElementSet`, `NumberField.artinSymbol_ne_geomArtinSymbol_cyclotomic_five_two`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Idelic Class Field Reciprocity and Class-Field Lattice

`PaperLib.NumberTheory.GaloisWeilSelmer.AdelesIdelesCFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/AdelesIdelesCFT.lean) · 21 public theorems · 6 definitions · 517 lines

This module establishes the continuous global absolute Artin reciprocity map `globalAbsoluteArtinMap : C_K →ₜ* G_K^ab` of a number field $K$, its projections onto finite Galois layers, surjectivity on $C_K^1$ and $C_K$, vanishing on principal idèles, norm functoriality, local--global compatibility at finite and archimedean places, and the class-field inclusion lattice inside $K^{\mathrm{sep}}$ under standard Lean axioms.

**Main declarations**

- `NumberTheory.IdelicCFT.abGaloisGroupMap`, `NumberTheory.IdelicCFT.localToGlobalAbelianGaloisMap`, `NumberTheory.IdelicCFT.galAbelianizationRestrict`, `NumberTheory.IdelicCFT.galAbelianRestrict`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap`, `NumberTheory.IdelicCFT.eq_globalAbsoluteArtinMap_of_forall_galAbelianizationRestrict`, `NumberTheory.IdelicCFT.image_normOne_globalAbsoluteArtinMap`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap_surjective`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap_principal`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap_ideleClassNormMap`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap_ofAdicCompletion`, `NumberTheory.IdelicCFT.globalAbsoluteArtinMap_ofCompletion`, `NumberTheory.IdelicCFT.finrank_narrowHilbertClassField_over_hilbertClassField_dvd`, `NumberTheory.IdelicCFT.classField_lattice_inclusions_and_narrow_degree`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### CM Types, Reflex Subfields, and Algebraic and Idelic Reflex Norms

`PaperLib.NumberTheory.GaloisWeilSelmer.CMReflexNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/CMReflexNorm.lean) · 27 public theorems · 22 definitions · 1,266 lines

This module develops CM types of CM number fields, their reflex subfields, algebraic and continuous idelic CM reflex norms, and imaginary quadratic self-duality under standard Lean axioms:

1. `NumberField.CMType E Ω` as half-systems of $\mathbb{Q}$-embeddings, nonemptiness, finiteness, and exact cardinality $2^{[E : \mathbb{Q}]/2}$.
2. The reflex subfield $E^*(\Phi)$ generated by CM traces and its Galois fixed-field identification $E^*(\Phi) = L^H$.
3. The algebraic reflex norm `CMType.reflexNorm : (E*(Φ))ˣ →* Eˣ` and continuous idelic and idèle-class reflex norms `CMType.ideleReflexNorm` and `CMType.ideleClassReflexNorm`, together with the norm-conjugate identity $N_{\Phi^*}(x)\,\rho_E(N_{\Phi^*}(x)) = N_{E^*(\Phi)/\mathbb{Q}}(x)$ algebraically and on idèle classes.
4. Imaginary quadratic self-duality ($[E : \mathbb{Q}] = 2$) with a $\mathbb{Q}(\zeta_4)$ witness.

**Main declarations**

- `NumberField.CMType`, `NumberField.CMType.trace`, `NumberField.CMType.reflexField`, `NumberField.CMType.reflexStabilizer`, `NumberField.CMType.reflexField_eq_fixedField`, `NumberField.CMType.natCard_cmType`, `NumberField.CMType.reflexNorm`, `NumberField.CMType.reflexNorm_char`, `NumberField.CMType.reflexNorm_mul_complexConj`, `NumberField.CMType.ideleReflexNorm`, `NumberField.CMType.ideleClassReflexNorm`, `NumberField.CMType.ideleClassComplexConj`, `NumberField.CMType.ideleClassReflexNorm_mul_complexConj`, `NumberField.CMType.ofImaginaryQuadratic`, `NumberField.CMType.reflexField_imaginaryQuadratic`, `NumberField.CMType.reflexNorm_imaginaryQuadratic`, `NumberField.CMType.ideleClassReflexNorm_imaginaryQuadratic`, `NumberField.CMType.cyclotomicFour_selfDual_witness`.

**Sources**: [Shimura 1998](https://doi.org/10.1515/9781400883943), *Abelian Varieties with Complex Multiplication and Modular Functions*; [Lang 1983](https://doi.org/10.1007/978-1-4612-5485-0), *Complex Multiplication*


### $\ell$-Primary Class Groups, Malle's Exponent, Extension Counting, and Conjectures

`PaperLib.NumberTheory.GaloisWeilSelmer.ClassGroupMalle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/ClassGroupMalle.lean) · 17 public theorems · 8 definitions · 530 lines

Flags: states conjecture(s)

This module develops class-group $\ell$-primary torsion, exact Malle $a$-invariants and exponents on canonical permutation carriers, Hermite--Minkowski finiteness and polynomial upper bounds for abstract Galois extension counting, equivalence with canonical permutation Galois extension counting for regular permutation groups, and canonical open-conjecture `Prop` predicates for the imaginary quadratic Cohen--Lenstra heuristic under standard Lean axioms:

1. `NumberField.lPrimaryClassGroup` and `NumberField.natCard_lPrimaryClassGroup`: the $\ell$-primary ideal class subgroup $\mathrm{Cl}(K)[\ell^\infty]$ has order $\ell^{v_\ell(h(K))}$.
2. `Equiv.Perm.one_le_permIndex_of_ne_one`, `Subgroup.malleA_regularPermSubgroup_prime`, and `Subgroup.malleA_top`: exact minimal positive indices $a_{\mathbb{N}}(C_p) = p - 1$ and $a_{\mathbb{N}}(S_n) = 1$ ($n \ge 2$) on `Subgroup.malleA` and `Subgroup.regularPermSubgroup`.
3. `NumberField.abstractGaloisExtensionSet`, `NumberField.abstractGaloisExtensionCount`, Hermite--Minkowski finiteness, effective polynomial upper bound $N_{\mathrm{Gal}}(K, \Gamma; X) \le C X^B$, trivial-group witness $N_{\mathrm{Gal}}(K, 1; X) = 1$, and equivalence with canonical `NumberField.galoisExtensionCount` for regular permutation groups.
4. Canonical open-conjecture `Prop` predicates `NumberField.CohenLenstraImagQuadConjectureAt` and `NumberField.CohenLenstraImagQuadConjecture`.

**Main declarations**

- `NumberField.lPrimaryClassGroup`, `NumberField.mem_lPrimaryClassGroup_iff`, `NumberField.natCard_lPrimaryClassGroup`.
- `Equiv.Perm.one_le_permIndex_of_ne_one`, `Subgroup.malleA_regularPermSubgroup_prime`, `Subgroup.malleA_top`.
- `NumberField.abstractGaloisExtensionSet`, `NumberField.abstractGaloisExtensionSet_def`, `NumberField.abstractGaloisExtensionCount`, `NumberField.abstractGaloisExtensionCount_def`, `NumberField.finite_abstractGaloisExtensionSet`, `NumberField.exists_abstractGaloisExtensionCount_le_pow`, `NumberField.abstractGaloisExtensionCount_punit`, `NumberField.galoisExtensionCount_eq_abstractGaloisExtensionCount_of_regular`.
- `NumberField.negFundDiscrCount`, `NumberField.negFundDiscrCount_def`, `NumberField.negFundDiscrClassGroupCount`, `NumberField.negFundDiscrClassGroupCount_def`, `NumberField.CohenLenstraImagQuadConjectureAt`, `NumberField.CohenLenstraImagQuadConjecture`.

**Literature-linked results**

- *conjecture, close match* — States the imaginary quadratic Cohen-Lenstra conjecture at a fixed odd prime p predicting the asymptotic distribution of p-primary ideal class groups. (1 declaration; Cohen & Lenstra 1984)
- *conjecture, close match* — States the imaginary quadratic Cohen-Lenstra conjecture uniformly across all odd primes. (1 declaration; Cohen & Lenstra 1984)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Malle 2002](https://doi.org/10.1006/jnth.2001.2713), *On the Distribution of Galois Groups*; [Cohen & Lenstra 1984](https://doi.org/10.1007/bfb0099440), *Heuristics on class groups of number fields*; [Malle 2004](https://doi.org/10.1080/10586458.2004.10504527), *On the Distribution of Galois Groups, II*


### Unramified Local Duality and Tate–Nakayama Torus Duality

`PaperLib.NumberTheory.GaloisWeilSelmer.GaloisCohomologyDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/GaloisCohomologyDuality.lean) · 24 public theorems · 24 definitions · 1,486 lines

Arithmetic Galois cohomology and local–global duality over nonarchimedean local fields and number fields, formalized under standard Lean axioms:

1. Continuous `H¹` of `zHat` via Frobenius coinvariants (`H¹(zHat, M) ≃+ M ⧸ (gen - 1)M`).
2. Unramified local cohomology `H¹_ur(G_F, A)`, inflation from `G_F / I_F`, Frobenius-coinvariant cardinality `#H¹_ur(G_F, A) = #H⁰(G_F, A)`, Tate–Milne mutual orthogonality when `n ∈ 𝒪[F]ˣ`, and the dyadic sharpness witness over `ℚ_[2]` at `n = 2`.
3. Contragredient integral lattices `X^*`, Pontryagin duality `CharacterModule (Ĥ⁻¹(G, X)) ≃+ H¹(G, X^*)`, class-formation cup-product bijectivity, local and global Tate–Nakayama torus isomorphisms, and local torus `H¹` Pontryagin duality.

**Main declarations**

- `NumberTheory.GaloisDuality.evalGenZ1Equiv`, `NumberTheory.GaloisDuality.frobDiffHom`, `NumberTheory.GaloisDuality.h1QuotientFrobDiffEquiv`, `NumberTheory.GaloisDuality.natCard_h1_eq_natCard_h0`.
- `NumberTheory.GaloisDuality.IsUnramifiedGalRep`, `NumberTheory.GaloisDuality.unramifiedLocalH1`, `NumberTheory.GaloisDuality.unramifiedLocalH1InflEquiv`, `NumberTheory.GaloisDuality.unramifiedLocalH1_frobenius_coinvariants`, `NumberTheory.GaloisDuality.natCard_unramifiedLocalH1_eq_h0`, `NumberTheory.GaloisDuality.mem_unramifiedLocalH1_tateDual_iff_forall_pairing_eq_zero`, `NumberTheory.GaloisDuality.mem_unramifiedLocalH1_iff_forall_pairing_eq_zero`, `NumberTheory.GaloisDuality.unramifiedLocalH1_ne_orthogonal_padic_two`.
- `NumberTheory.GaloisDuality.contragredientLattice`, `NumberTheory.GaloisDuality.characterModuleHNegOneEquivH1Contragredient`, `NumberTheory.GaloisDuality.cup_bijective_of_classFormation_equiv`, `NumberTheory.GaloisDuality.localFundamentalClass`, `NumberTheory.GaloisDuality.localTateNakayamaEquiv`, `NumberTheory.GaloisDuality.globalFundamentalClass`, `NumberTheory.GaloisDuality.globalTateNakayamaEquiv`, `NumberTheory.GaloisDuality.localTorusH1PontryaginEquiv`, `NumberTheory.GaloisDuality.natCard_localTorusH1_eq_contragredient`.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Milne 1987](https://openalex.org/W3144374870), *Arithmetic Duality Theorems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Global Arithmetic Selmer Groups, Linear Continuous Cohomology, and Minkowski Triviality

`PaperLib.NumberTheory.GaloisWeilSelmer.GlobalSelmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/GlobalSelmer.lean) · 52 public theorems · 26 definitions · 1,435 lines

Global continuous Galois cohomology, Selmer and Tate–Shafarevich groups, `E`-linear continuous cohomology and Selmer submodules, and Minkowski triviality over `ℚ` under standard Lean axioms:

1. **Unramified local cohomology and Galois pullbacks**: `unramifiedLocalExplicitH1`, `GaloisPullback`, `galoisLocalMap`, conjugation compatibility, and embedding independence.
2. **Global Selmer and Tate–Shafarevich groups**: `unramifiedOutsideExplicitH1`, `tateShafarevichExplicitH1`, `globalSelmerStructure`, `globalSelmerExplicitH1`, inflation `unramifiedOutsideExplicitH1InflEquiv`, and unconditional finiteness for finite discrete modules.
3. **`E`-linear continuous cohomology and Selmer submodules**: `H0Submodule`, `Z1Submodule`, `B1Submodule`, `LinearH1`, `linearH1AddEquiv`, `unramifiedLocalLinearH1`, `galoisLocalLinearMap`, `unramifiedOutsideLinearH1`, and `globalSelmerLinearH1`.
4. **Minkowski's theorem on `G_ℚ`**: `unramifiedOutsideNormalKernel ℚ ∅ = ⊤`, triviality of `GaloisGroupUnramifiedOutside ℚ ∅`, and vanishing of `H¹_∅(ℚ, -)` for `T1` trivial modules.

**Public declarations** (extracted from source; the module docstring lists none)

`unramifiedLocalExplicitH1`, `unramifiedLocalExplicitH1_def`, `mem_unramifiedLocalExplicitH1_iff`, `explicitMap1_mem_unramifiedLocalExplicitH1`, `GaloisPullback`, `baseEquiv`, `baseEquiv_apply`, `baseEquiv_symm_apply`, `continuous_ofBase`, `continuous_baseEquiv`, `continuous_toBase`, `baseEquiv_smul`, `toBase_smul`, `smul_ofBase`, `galoisLocalMap`, `galoisLocalMap_def`, `conjGaloisPullbackEquiv`, `conjGaloisPullbackEquiv_smul`, `conjGaloisPullbackH1Equiv`, `conjGaloisPullbackH1Equiv_galoisLocalMap`, `galoisLocalMap_eq_zero_iff`, `mem_unramifiedLocalExplicitH1_galoisLocalMap_iff`, `explicitRes1_localInertiaSubgroup_eq_zero_iff`, `placeCompletion`, `placeLocalGroup`, `unramifiedOutsideExplicitH1`, `unramifiedOutsideExplicitH1_def`, `tateShafarevichExplicitH1`, `tateShafarevichExplicitH1_def`, `placeLocalEmb`, `placeLocalCoeff`, `mem_unramifiedOutsideExplicitH1_iff`, `mem_unramifiedOutsideExplicitH1_iff_of_embeddings`, `unramifiedOutsideExplicitH1_mono`, `mem_tateShafarevichExplicitH1_iff`, `mem_tateShafarevichExplicitH1_iff_of_embeddings`, `globalSelmerStructure`, `globalSelmerExplicitH1`, `globalSelmerExplicitH1_def`, `mem_globalSelmerExplicitH1_iff` …

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Milne 1987](https://openalex.org/W3144374870), *Arithmetic Duality Theorems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Continuous Matrix Galois Representations, Kummer Duals, and Integral Lattices

`PaperLib.NumberTheory.GaloisWeilSelmer.MatrixGaloisRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/MatrixGaloisRep.lean) · 80 public theorems · 22 definitions · 1,467 lines

Foundations under standard Lean axioms for continuous matrix and module-level Galois representations, $p$-adic cyclotomic characters, unramified Frobenius Euler polynomials, Kummer duals, dual $\mathbb{Z}_p$-lattices, and discrete torsion quotients:

1. **Continuous homomorphisms on `GL (Fin n) R`**: ring pushforward `Matrix.GeneralLinearGroup.mapContinuousHom` and inner conjugation `Matrix.GeneralLinearGroup.conjContinuousHom`.
2. **Continuous matrix Galois representations and cyclotomic characters**: `NumberTheory.GaloisRep.MatrixGaloisRep`, functorial maps (`mapRingHom`, `conj`, `reduceModIdeal`), unramifiedness `IsUnramifiedAtPlace`, embedding- and lift-independent Frobenius invariants (`geomFrobEulerPoly`, `geomFrobTrace`, `geomFrobDet`), stable valuation lattices (`exists_galoisStableLattice`), the continuous $p$-adic cyclotomic character `padicCyclotomicChar` (unramified away from $p$, geometric Frobenius evaluation, surjectivity over $\mathbb{Q}$), and the diagonal cyclotomic representation `cyclotomicDiagMatrixRep`.
3. **Module-level unramified Frobenius Euler polynomials**: `IsUnramifiedModuleAtPlace`, `moduleGeomFrobEnd`, and basis-, embedding-, and lift-independent `moduleGeomFrobEulerPoly`.
4. **Canonical Kummer dual, dual $\mathbb{Z}_p$-lattice, and discrete torsion quotient**: `KummerDual` ($V^*(1) = \mathrm{Hom}_{\mathbb{Q}_p}(V, \mathbb{Q}_p(1))$) with pointwise and module topology, continuous $G_K$-action, unramifiedness preservation, and vanishing of $G_{\mathbb{Q}}$-invariants on trivial modules; `dualLattice` with stability and full-lattice preservation; openness of full $\mathbb{Z}_p$-lattices (`isOpen_of_isLattice_padicInt`); and `LatticeQuotient` with discrete topology, continuous $G_K$-action, $p$-divisibility, $p$-primary torsion, and $G_{\mathbb{Q}}$-invariant bounds on Kummer duals.

**Main declarations**

- `Matrix.GeneralLinearGroup.mapContinuousHom`, `Matrix.GeneralLinearGroup.conjContinuousHom`.
- `NumberTheory.GaloisRep.charpolyRev_conj_gl`, `NumberTheory.GaloisRep.MatrixGaloisRep`, `NumberTheory.GaloisRep.MatrixGaloisRep.IsUnramifiedAtPlace`, `NumberTheory.GaloisRep.MatrixGaloisRep.geomFrobEulerPoly`, `NumberTheory.GaloisRep.MatrixGaloisRep.geomFrobTrace`, `NumberTheory.GaloisRep.MatrixGaloisRep.geomFrobDet`, `NumberTheory.GaloisRep.exists_galoisStableLattice`, `NumberTheory.GaloisRep.diagTwoUnitsContinuousHom`, `NumberTheory.GaloisRep.padicCyclotomicChar`, `NumberTheory.GaloisRep.surjective_padicCyclotomicChar_rat`, `NumberTheory.GaloisRep.cyclotomicDiagMatrixRep`.
- `NumberTheory.GaloisRep.IsUnramifiedModuleAtPlace`, `NumberTheory.GaloisRep.moduleGeomFrobEnd`, `NumberTheory.GaloisRep.moduleGeomFrobEulerPoly`.
- `NumberTheory.GaloisRep.KummerDual`, `NumberTheory.GaloisRep.dualLattice`, `NumberTheory.GaloisRep.isLattice_dualLattice`, `NumberTheory.GaloisRep.isOpen_of_isLattice_padicInt`, `NumberTheory.GaloisRep.LatticeQuotient`.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Archimedean and Global Weil Groups and Local Weil–Deligne Modules

`PaperLib.NumberTheory.GaloisWeilSelmer.WeilGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisWeilSelmer/WeilGroups.lean) · 75 public theorems · 32 definitions · 1,116 lines

Under standard Lean axioms, this module develops:

1. **Archimedean Weil groups (`ComplexWeilGroup`, `RealWeilGroup`)**: the non-split extension `1 → ℂˣ → W_ℝ → Gal(ℂ/ℝ) → 1`, commutator `⁅W_ℝ, W_ℝ⁆ = U(1)`, and reciprocity isomorphism `W_ℝᵃᵇ ≃* ℝˣ`.
2. **Global relative Weil groups (`GlobalRelativeWeilGroup`, `globalRelativeWeilExtension`)**: realization via `globalClassFormation K`, Shafarevich tower compatibility, global Weil transfer and reciprocity isomorphism `W_{L/K}ᵃᵇ ≃* C_K` lifting `globalArtinMap`, commutator–norm-kernel theorem, splitting criterion (`[L : K] = 1`), and character correspondence with `HeckeCharacter K` (including Galois-factoring iff trivial on `N_{L/K}(C_L)`).
3. **Arithmetic local Weil–Deligne representations (`LocalWeilDeligneRep`, `localWeilNormChar`)**: the `E`-valued Weil norm character `w ↦ (q_F : E) ^ deg_F(w)` on `W_F`, unramified complex character `unramifiedWeilChar` matching `|x|_F^{-s}` on `weilArtinMap F x`, monodromy-kernel `W_F`-invariance, and the canonical local Weil–Deligne inverse Euler polynomial `LocalWeilDeligneRep.invEulerPoly` independent of geometric Frobenius lift and multiplicative on direct sums, with a `ℚ_[p]` Steinberg witness.

**Main declarations**

- `NumberTheory.WeilGroup.ComplexWeilGroup`, `NumberTheory.WeilGroup.RealWeilGroup`, `NumberTheory.WeilGroup.realWeilExtension`, `NumberTheory.WeilGroup.realWeilReciprocityEquiv`.
- `NumberTheory.WeilGroup.GlobalRelativeWeilGroup`, `NumberTheory.WeilGroup.globalRelativeWeilExtension`, `NumberTheory.WeilGroup.globalWeilTransferEquiv`, `NumberTheory.WeilGroup.globalWeilReciprocityEquiv`, `NumberTheory.WeilGroup.globalWeilCharEquiv`, `NumberTheory.WeilGroup.shafarevich_globalTowerClass`.
- `NumberTheory.WeilGroup.localWeilNormChar`, `NumberTheory.WeilGroup.unramifiedWeilChar`, `NumberTheory.WeilGroup.LocalWeilDeligneRep`, `NumberTheory.WeilGroup.LocalWeilDeligneRep.invEulerPoly`, `NumberTheory.WeilGroup.steinbergLocalWeilDeligneRep`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*


