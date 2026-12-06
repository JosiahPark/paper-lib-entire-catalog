# Geometric Kazhdan Lusztig

Area `PaperLib.RepresentationTheory.GeometricKazhdanLusztig` of DeepMind's PaperLib: 34 modules, 1,271 public theorems, 451 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernsteinCenter` | 40 | Categorical Bernstein Center, Higher $\mathrm{Ext}^\bullet$-Orthogonality, and Orbit Separation |
| `BottSamelsonBimodule` | 104 | Soergel Wall Bimodules, Quadratic Bott–Samelson Splittings, and Homomorphism Duality |
| `IntermediateExtension` | 66 | BBDG Intermediate Extensions Across Triangulated Recollements |
| `KazhdanLusztigPolynomial/BruhatKernel` | 73 | Bruhat Poset, Bruhat $R$-Polynomials, $P$-Kernels, and Kazhdan--Lusztig Polynomials |
| `KlVerma/DeformedHyperplane` | 29 | Formal, Generic, and Codimension-1 Hyperplane Deformed Verma Modules |
| `KlVerma/DeformedTensor` | 44 | Deformed Tensor Products, Exact Bézout Idempotents, and Central Polynomial Action |
| `KlVerma/DeformedVerma` | 36 | General Deformed Verma Modules Over Commutative Algebras |
| `KlVerma/FormalInverse` | 31 | Formal Inverse Function Theorem, Linear Form Primality, and Reflection Invariants |
| `KlVerma/HyperplaneEmbedding` | 2 | Codimension-1 Verma Embeddings over Hyperplane Fields |
| `KlVerma/MathieuTwist` | 43 | Mathieu's Localization-and-Twisting Functor on Lie Algebra Representations |
| `KlVerma/SoergelAmple` | 43 | Ample Cones, Wall-Descent Vanishing, Weak Lefschetz, and the Left-Tensor Hard Lefschetz Engine |
| `KlVerma/SoergelBimodule` | 22 | Wall-Crossing, Bott–Samelson, and Soergel Bimodules |
| `KlVerma/SoergelCodim` | 3 | Codimension-2 Geometry of Non-Reflection Weyl Elements |
| `KlVerma/SoergelForm` | 80 | Left Specialization and Invariant Bilinear Forms on Soergel Bimodules |
| `KlVerma/SoergelFormBridge` | 20 | Left–Right Form Comparison (Lemma 0) and Real Hodge–Riemann Bridge |
| `KlVerma/SoergelFormLoc` | 39 | Adjoints, Opposite Bimodules, and Left Frobenius Tensors |
| `KlVerma/SoergelGradedBimodule` | 47 | Graded `(R, R)`-Bimodules over the Soergel Polynomial Ring |
| `KlVerma/SoergelGradedModule` | 24 | Graded Left `R`-Modules, Direct-Summand Freeness, and Graded Rank |
| `KlVerma/SoergelLefschetz` | 44 | Graded Linear Algebra for Hard Lefschetz and Hodge–Riemann Relations |
| `KlVerma/SoergelRing` | 42 | The Graded Polynomial Ring for Soergel Bimodules |
| `KlVerma/SoergelSignature` | 24 | Sylvester Signature and Continuity of Real Bilinear Forms |
| `KlVerma/SoergelStandard` | 4 | Standard Bimodules `R_w` and Codimension-2 Splitting |
| `KlVerma/SoergelSupport` | 59 | Generic Localization, Weyl Eigenspaces, and Support Functors |
| `KlVerma/SoergelTensor` | 26 | Graded Tensor Product of `(R, R)`-Bimodules |
| `KlVerma/WeylCoinvariant` | 13 | Weyl Coinvariant Algebra: Wall Decomposition and Frobenius Duality |
| `KlVerma/WeylFrobenius` | 14 | Chevalley--Shephard--Todd, Determinant Identity, and Frobenius Property of `C` |
| `KlVerma/WeylGlueing` | 23 | Soergel's Hyperplane-Glueing Theorem (`V₁ = V₂`) and Formal IFT at Regular & Wall Weights |
| `KlVerma/WeylReflections` | 39 | Weyl Action on `S(H)`, Pseudoreflection Classification, and the Weyl Discriminant |
| `KlvCohomology/KlPolyTransport` | 5 | Transport of Coxeter Combinatorics, Kazhdan--Lusztig Polynomials, and Weyl Groups |
| `LefschetzHodge` | 52 | Abstract Graded Pairing Spaces, Hard Lefschetz, and Hodge–Riemann Relations |
| `SoergelHodge/Lefschetz` | 44 | Graded Bilinear Spaces, Hard Lefschetz, and Hodge--Riemann Relations |
| `SoergelHodge/Perturbation` | 2 | Hyperbolic Graded Bilinear Spaces and the Tiny-`ε` Perturbation Theorem |
| `Subexpression` | 119 | Deodhar Subexpressions, Defect Polynomials, and Bott--Samelson Word Expansions |
| `SylvesterSignature` | 15 | Sylvester Positive Inertia Index for Finite-Dimensional Real Bilinear Forms |

### Categorical Bernstein Center, Higher $\mathrm{Ext}^\bullet$-Orthogonality, and Orbit Separation

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.BernsteinCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/BernsteinCenter.lean) · 40 public theorems · 14 definitions · 901 lines

Foundations (under standard Lean axioms) for the categorical Bernstein center and block decompositions in abelian categories and categories of smooth representations:

1. **Central idempotent blocks and $\mathrm{Ext}^\bullet$-orthogonality**: Using Mathlib's `CategoryTheory.CatCenter C` (`End (𝟭 C)`) with its `CommRing` and `Algebra R` structures (`PaperLib.CategoryTheory.Preadditive.CatCenter`, `PaperLib.RingTheory.Morita.Invariants`), we define central blocks `InCentralBlock e X` (`e.app X = 𝟙 X`), prove closure under zero objects, isomorphisms, subobjects, quotients, biproducts, and extensions (`e * e = e`), prove `Hom`-orthogonality, short-exact splitting, higher $\mathrm{Ext}^\bullet$-vanishing for both `Abelian.Ext X Y n` (`[HasExt C]`) and `Ext R C n`, and construct the finite central-idempotent block decomposition `X ≅ ⨁ i, Limits.image ((e i).app X)`.
2. **Bernstein center of `Rep.Smooth k G` and infinitesimal characters**: We define `Rep.Smooth.BernsteinCenter k G := CatCenter (Rep.Smooth k G)`, construct the Bernstein Schur infinitesimal character `Rep.Smooth.bernsteinInfinitesimalChar A hA` for real-type smooth representations, prove its uniqueness, block evaluation, invariance under nonzero intertwiners, and specialization to irreducible admissible representations over algebraically closed fields.
3. **Characteristic-free finite-group invariant orbit separation and `[Nontrivial]` witnesses**: We prove `MulAction.mem_orbit_iff_forall_invariant_eval_eq` over an arbitrary field `E` and give (under standard Lean axioms) separation witnesses on `Rep.Smooth ℚ (Multiplicative (ZMod 2))` and `Equiv.Perm (Fin 2)` acting on `Fin 2 → ℚ`.

**Main declarations**

- `CategoryTheory.InCentralBlock`, `inCentralBlock_iff`, `inCentralBlock_of_isZero`, `inCentralBlock_zero`, `inCentralBlock_of_iso`, `inCentralBlock_iff_of_iso`, `inCentralBlock_of_mono`, `inCentralBlock_of_epi`, `inCentralBlock_biprod`, `inCentralBlock_biprod_iff`, `inCentralBlock_biproduct_iff`, `not_inCentralBlock_of_app_eq_zero`, `inCentralBlock_of_shortExact`.
- `CategoryTheory.hom_eq_zero_of_natEnd_id_zero`, `hom_eq_zero_of_natEnd_zero_id`, `ShortComplex.ShortExact.splittingOfNatEndIdZero`, `split_of_natEnd_id_zero`, `splittingOfNatEndZeroId`, `split_of_natEnd_zero_id`.
- `CategoryTheory.Abelian.Ext.comp_mk₀_catCenter_eq_mk₀_comp`, `ext_eq_zero_of_natEnd_id_zero`, `ext_eq_zero_of_natEnd_zero_id`, `subsingleton_ext_of_natEnd_id_zero`, `subsingleton_ext_of_natEnd_zero_id`, `isZero_ext_of_natEnd_id_zero`, `isZero_ext_of_natEnd_zero_id`, `inCentralBlock_image_of_centralIdempotent`, `app_image_eq_zero_of_mul_eq_zero`, `isoBiproductOfCentralIdempotents`.
- `Rep.Smooth.BernsteinCenter`, `evalIntertwiningAlgHom`, `bernsteinInfinitesimalChar`, `bernsteinInfinitesimalChar_spec`, `bernsteinInfinitesimalChar_unique`, `bernsteinInfinitesimalChar_apply_of_inCentralBlock`, `bernsteinInfinitesimalChar_apply_of_app_eq_zero`, `bernsteinInfinitesimalChar_eq_of_nonzero_hom`, `bernsteinInfinitesimalCharOfAdmissible`.
- `MulAction.mem_orbit_iff_forall_invariant_eval_eq`, `Rep.Smooth.exists_bernsteinCenter_block_separation_zmod2`, `Rep.Smooth.exists_inCentralBlock_and_not_inCentralBlock_zmod2`, `MulAction.exists_invariant_orbit_separation_perm_fin2`.

**Literature-linked results**

- *theorem, close match* — Hom and higher Ext^n vanishing between distinct central blocks, uniqueness and intertwining invariance of Bernstein's infinitesimal character, and finite-group orbit separation by polynomial invariants. (5 declarations; Roche 2009; Helm 2016; Bushnell & Henniart 2003)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Roche 2009](https://doi.org/10.1090/fim/026/01), *The Bernstein decomposition and the Bernstein centre*; [Helm 2016](https://doi.org/10.1017/fms.2016.10), *The Bernstein center of the category of smooth W(k)[G(F)]-modules*; [Bushnell & Henniart 2003](https://doi.org/10.1353/ajm.2003.0015), *Generalized Whittaker models and the Bernstein center*


### Soergel Wall Bimodules, Quadratic Bott–Samelson Splittings, and Homomorphism Duality

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.BottSamelsonBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/BottSamelsonBimodule.lean) · 104 public theorems · 34 definitions · 1,179 lines

Characteristic-free Soergel bimodule theory for `D : NilHecke.DemazureOperator R` over `CommRing R`: wall and two-step Bott–Samelson bimodules, Frobenius rank-two left/right bases, quadratic splitting with `ℤ`-grading, rank-one `(R, R)`-bimodule `Hom` spaces, and concrete witnesses on `prodSwap ℤ`.

**Main declarations**

- `NilHecke.DemazureOperator.WallBimodule`, `NilHecke.DemazureOperator.wallTmul`, `NilHecke.DemazureOperator.mulHom`, `NilHecke.DemazureOperator.twistedDiag`, `NilHecke.DemazureOperator.TwoStepBottSamelson`, `NilHecke.DemazureOperator.twoStepTmul`
- `NilHecke.DemazureOperator.wallLeftEquiv`, `NilHecke.DemazureOperator.wallLeftBasis`, `NilHecke.DemazureOperator.wallRightEquiv`, `NilHecke.DemazureOperator.wallRightBasis`
- `NilHecke.DemazureOperator.bottSamelsonSplitEquiv`, `NilHecke.IsWallBimoduleHom`, `NilHecke.wallBimoduleHomSubmodule`, `NilHecke.DemazureOperator.homWallToRingEquiv`, `NilHecke.DemazureOperator.central_wallBimodule_iff`, `NilHecke.DemazureOperator.homRingToWallEquiv`, `NilHecke.DemazureOperator.mem_twoStepDegreeSubgroup_iff`

**Literature-linked results**

- *theorem, close match* — Rank-two left and right Frobenius freeness over R^s, twisted-diagonal formula, graded bimodule linearity of B_s ⊗_R B_s ≅ B_s(1) ⊕ B_s(-1), characterization of central elements, and rank-one identifications of Hom_{(R,R)}(B_s, R) and Hom_{(R,R)}(R, B_s). (7 declarations; Soergel 1992; Soergel 2006; Elias, Makisumi, Thiel & Williamson 2020)

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Soergel 1992](https://doi.org/10.1515/crll.1992.429.49), *The combinatorics of Harish-Chandra bimodules*; [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*


### BBDG Intermediate Extensions Across Triangulated Recollements

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.IntermediateExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/IntermediateExtension.lean) · 66 public theorems · 27 definitions · 1,226 lines

Beilinson–Bernstein–Deligne–Gabber intermediate extension `j_{!*}`, Goresky–MacPherson stalk-costalk characterization, uniqueness, simplicity preservation, Verdier heart duality commutation, and product-recollement realizations across a triangulated recollement.

**Main declarations**

- `CategoryTheory.Triangulated.Recollement.jStarHeart`, `iLowerStarHeart`, `heartJShriek`, `heartJLowerStar`, `jShriekToJLowerStar`, `heartStdToCostd`, `intermediateExtension`, `intermediateExtensionπ`, `intermediateExtensionι`, `adjHeartJShriekJStarHeart`, `adjJStarHeartHeartJLowerStar`, `jStarIntermediateExtensionIso`, `HasICStalkCostalkBounds`, `hasICStalkCostalkBounds_intermediateExtension`, `intermediateExtensionUniqueIso`, `existsUnique_hom_intermediateExtension_of_bounds`, `simple_intermediateExtension`, `tExact_gluedTStructure_of_verdierDuality`, `hasICStalkCostalkBounds_dualHeart`, `dualHeartCompJStarHeartIso`, `dualHeartIntermediateExtensionIso`, `prodHeartJShriekIso`, `prodHeartJLowerStarIso`, `prodIntermediateExtensionIso`.
- `CategoryTheory.instSimpleModuleCatSelf`, `simple_derivedCategory_heart_singleFunctor_zero`, `CategoryTheory.Triangulated.Recollement.rat_prod_intermediateExtension_witness`.

**Literature-linked results**

- *theorem, exact match* — Unique characterization of j_{!*}F by stalk/costalk vanishing (i^* X ∈ D^{≤ -1} and i^! X ∈ D^{≥ 1}), preservation of simple objects, t-exactness of Verdier duality on glued t-structures, and stability of IC stalk/costalk bounds under duality. (5 declarations; Beilinson, Bernstein, Deligne & Gabber 2018; Goresky & MacPherson 1983; Achar 2021)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Goresky & MacPherson 1983](https://doi.org/10.1007/bf01389130), *Intersection homology II*


### Bruhat Poset, Bruhat $R$-Polynomials, $P$-Kernels, and Kazhdan--Lusztig Polynomials

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KazhdanLusztigPolynomial.BruhatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KazhdanLusztigPolynomial/BruhatKernel.lean) · 73 public theorems · 11 definitions · 817 lines

Flags: 1 formalization caveat

For any Coxeter system `cs : CoxeterSystem M W`, this module equips the Bruhat partial order on `W` with unconditional local finiteness and `ℕ`/`ℤ` length gradings (`cs.BruhatPoset`), constructs Soergel $R$-Laurent polynomials `cs.soergelRPoly`, classical Bruhat $R$-polynomials `cs.bruhatRPoly`, and two-sided Stanley $P$-kernels `cs.signedBruhatPKernel` / `cs.bruhatPKernel`, and derives Kazhdan--Lusztig polynomials `cs.klPoly` via Stanley's KLS theorem with strict half-rank degree bounds, reflection identities, and constant-term normalization $P_{x, w}(0) = 1$.

**Main declarations**

- `CoxeterSystem.bruhatIioFinset`, `CoxeterSystem.bruhatIccFinset`, `CoxeterSystem.BruhatPoset`, `CoxeterSystem.toBruhatPoset`: finite Bruhat ideals/intervals, local finiteness, covering relation, and `ℕ`/`ℤ` length gradings.
- `CoxeterSystem.soergelRPoly`, `CoxeterSystem.bruhatRPoly`, `CoxeterSystem.signedBruhatPKernel`, `CoxeterSystem.bruhatPKernel`: Soergel/Bruhat $R$-polynomials and two-sided Stanley $P$-kernels.
- `CoxeterSystem.klIncidence`, `CoxeterSystem.klPoly`: Kazhdan--Lusztig incidence function and polynomials via Stanley's KLS theorem, with degree bounds and $P_{x, w}(0) = 1$.

**Literature-linked results**

- *theorem, exact match* — Local finiteness and length grading of Bruhat order, bar-involution and simple-reflection recurrences for `R_{x, y}`, Stanley `P`-kernel axioms, existence/uniqueness and degree bound `2 deg P_{x, w} < ℓ(w) - ℓ(x)` (`x < w`), and `P_{x, w}(0) = 1`. (80 declarations; Kazhdan & Lusztig 1979; Soergel 1997; Stanley 1992; Björner & Brenti 2005)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*; [Soergel 1997](https://doi.org/10.1090/s1088-4165-97-00021-6), *Kazhdan-Lusztig polynomials and a combinatoric for tilting modules*; [Stanley 1992](https://doi.org/10.1090/s0894-0347-1992-1157293-9), *Subdivisions and local ℎ-vectors*


### Formal, Generic, and Codimension-1 Hyperplane Deformed Verma Modules

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.DeformedHyperplane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/DeformedHyperplane.lean) · 29 public theorems · 13 definitions · 976 lines

Building on `LieModule.DeformedVerma`, this module develops the formal, generic, and codimension-1 hyperplane fibers of deformed Verma modules for a finite-dimensional semisimple Lie algebra `L` with non-degenerate Killing form over an algebraically closed field `K` of characteristic zero, Cartan subalgebra `H`, base `b`, and basis `B : Fin r → H`:

1. **Formal deformed Verma modules** `LieModule.FormalVerma b B lam` over `Rhat := MvPowerSeries (Fin (Module.finrank K H)) K`, central character computation via `embedAt B (w • (lam + ρ)) (hcProjectionLinear b z)`, and degree-1 extraction `rhatDeg1`.
2. **Generic fiber** `LieModule.GenericVerma b B lam` over `Q := FractionRing Rhat`: pairwise distinct central characters (`deformedCentralCharacter_genericWeight_injective`), zero `Hom` between distinct generic Vermas (`genericVerma_hom_eq_zero_of_ne`), irreducibility (`isSimpleModule_genericVerma`), and `genericVermaPiEndEquiv : End (∏ w, M_Q(w · lam)) ≃ₐ[Q] (W → Q)`.
3. **Codimension-1 hyperplane localization** `LocalRingAtRoot B α` (`Rhat_α`) and residue field `HyperplaneField B α` (`L_α`): central character equality iff `v = u ∨ v = s_α * u` (`deformedCentralCharacter_hyperplaneWeight_eq_iff`), Casimir classification of singular vectors (`eq_smul_root_of_singular_hyperplaneVerma`), and irreducibility when `w⁻¹(α) < 0` (`isSimpleModule_hyperplaneVerma_of_isNeg`).

**Public declarations** (extracted from source; the module docstring lists none)

`embedAt_eq_toMvPowerSeries_translation`, `formalWeight`, `formalWeight_apply`, `lift_formalWeight_eq_embedAt`, `FormalVerma`, `weylAct_translation`, `deformedCentralCharacter_formalWeight_dotAction`, `deformedCentralCharacter_formalWeight_eq_weylAct`, `rhatDeg1`, `rhatDeg1_C`, `rhatDeg1_toMvPowerSeries_ι`, `rhatDeg1_mul`, `rhatDeg1_weylAct`, `span_rhatDeg1_embedAt_regular`, `genericWeight`, `genericWeight_apply`, `GenericVerma`, `deformedCentralCharacter_genericWeight`, `eq_of_forall_smul_dual_eq`, `eq_of_weylCorootRep_eq`, `deformedCentralCharacter_genericWeight_injective`, `genericVerma_hom_eq_zero_of_ne`, `isSimpleModule_genericVerma`, `genericVermaPiEndEquiv`, `formalCoroot`, `formalCoroot_def`, `constantCoeff_formalCoroot`, `prime_formalCoroot`, `formalCorootPrime`, `LocalRingAtRoot`, `HyperplaneField`, `hyperplaneQuotMap`, `hyperplaneQuotMap_eq_zero_iff`, `hyperplaneWeight`, `hyperplaneWeight_apply`, `HyperplaneVerma`, `deformedCentralCharacter_hyperplaneWeight`, `hyperplaneWeight_coroot`, `exists_smul_coroot_of_formalCoroot_dvd`, `deformedCentralCharacter_hyperplaneWeight_eq_iff` …

**Sources**: [Soergel 1990](https://doi.org/10.1090/s0894-0347-1990-1029692-5), *Kategorie O, perverse Garben und Moduln über den Koinvarianten zur Weylgruppe*; [Soergel 1992](https://doi.org/10.1515/crll.1992.429.49), *The combinatorics of Harish-Chandra bimodules*; [Fiebig 2008](https://doi.org/10.1016/j.aim.2007.08.008), *Sheaves on moment graphs and a localization of Verma flags*; [Jantzen 1979](https://doi.org/10.1007/bfb0069521), *Moduln mit einem höchsten Gewicht*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*


### Deformed Tensor Products, Exact Bézout Idempotents, and Central Polynomial Action

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.DeformedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/DeformedTensor.lean) · 44 public theorems · 13 definitions · 1,203 lines

This module provides the ring-theoretic and module-theoretic building blocks for deformed projective modules over an arbitrary commutative `K`-algebra `A`:

1. **Exact polynomial Bézout idempotents** (`splitLinearProd`, `exists_bezout_poly_of_isUnit_sub`, `exists_eval_ne_of_finset_ne`): constructs universal Bézout relations `U * P + V * Q = 1` in `A[X]` whenever all root differences between `P` and `Q` are units in `A`.
2. **Central polynomial action and filtration-idempotent splitting** (`evalCenterAlg`, `evalCenterAlg_commutes`, `evalCenterAlg_smul_deformedVerma`, `evalCenterAlg_splitLinearProd_annihilates`, `filtrationIdempotentUniqueStepEquiv`): evaluates polynomials in `A[X]` at `1 ⊗ₜ z ∈ Z(A ⊗[K] U(L))`, proving centrality, base-change compatibility, annihilation of filtered modules, and that an idempotent preserving a filtration and acting by `1` on a single step `k₀` and `0` on all others yields an isomorphism from its range onto the `k₀`-th subquotient.
3. **Diagonal `(A ⊗[K] U(L))`-module structure on `DeformedTensor K M E`** (`DeformedTensor`, `DeformedTensor.mapLeft`, `DeformedTensor.evalCounit`, `DeformedTensor.dualHomEquiv`, `DeformedTensor.assocEquiv`): wraps `M ⊗[K] E` in a 1-field structure (avoiding any typeclass diamond with Mathlib's `TensorProduct.leftModule`), equips it with the diagonal `(A ⊗[K] U(L))`-action, and proves the tensor–dual hom adjunction and associativity equivalence.

**Public declarations** (extracted from source; the module docstring lists none)

`splitLinearProd`, `exists_bezout_poly_of_isUnit_sub`, `exists_eval_ne_of_finset_ne`, `evalCenterAlg`, `evalCenterAlg_C`, `evalCenterAlg_X`, `evalCenterAlg_commutes`, `evalCenterAlg_map`, `evalCenterEnd`, `evalCenterEnd_apply`, `evalCenterEnd_mul`, `evalCenterEnd_one`, `evalCenterAlg_smul_deformedVerma`, `evalCenterAlg_splitLinearProd_annihilates`, `filtrationIdempotentUniqueStepEquiv`, `filtrationIdempotentUniqueStepEquiv_apply`, `DeformedTensor`, `tmul`, `val_zero`, `val_add`, `val_neg`, `val_sub`, `val_tmul`, `val_smul_K`, `val_sum`, `tmul_zero`, `zero_tmul`, `add_tmul`, `tmul_add`, `sub_tmul`, `tmul_neg`, `smul_tmul_K`, `tmul_smul_K`, `sum_tmul`, `tmul_sum`, `inductionOn`, `val_smul_A`, `smul_tmul_A`, `valEquiv`, `valEquiv_apply` …

**Sources**: [Jantzen 1979](https://doi.org/10.1007/bfb0069521), *Moduln mit einem höchsten Gewicht*; [Soergel 1992](https://doi.org/10.1515/crll.1992.429.49), *The combinatorics of Harish-Chandra bimodules*; [Fiebig 2008](https://doi.org/10.1016/j.aim.2007.08.008), *Sheaves on moment graphs and a localization of Verma flags*


### General Deformed Verma Modules Over Commutative Algebras

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.DeformedVerma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/DeformedVerma.lean) · 36 public theorems · 17 definitions · 1,125 lines

For a finite-dimensional semisimple Lie algebra `L` with non-degenerate Killing form over a field `K` of characteristic zero, a splitting Cartan subalgebra `H`, and a base `b` of `RS := LieAlgebra.IsKilling.rootSystem H`, this module develops the general theory of deformed Verma modules `LieModule.DeformedVerma b A μ` over any commutative `K`-algebra `A` with a `K`-linear weight `μ : H →ₗ[K] A`:

- Universal property (`existsUnique_deformedVermaHom`).
- PBW freeness `A ⊗[K] U(n⁻) ≃ₗ[A] DeformedVerma b A μ` (`deformedVermaEquiv`) and PBW `A`-basis (`deformedVermaBasis`).
- Weight-space decomposition (`lie_deformedVermaBasis`, `repr_deformedVermaBasis_eq_zero_of_ne`, `eq_smul_deformedVermaGenerator_of_weight`).
- Endomorphism algebra `Module.End (A ⊗[K] U(L)) (DeformedVerma b A μ) ≃ₐ[A] A` (`deformedVermaEndEquiv`).
- Deformed Harish-Chandra central character action (`deformedCentralCharacter`, `center_smul_deformedVerma`).
- Base change (`deformedVermaBaseChange`) and specialization to `TauCeti.VermaModule` (`deformedVermaEquivVermaModule`).
- Casimir difference identity (`hcProjection_casimir_sub_translation`, `deformedCentralCharacter_casimir_sub`) and singular vectors in nonzero submodules over fields (`exists_singular_vector_of_ne_bot`, `casimir_eq_zero_of_singular_vector`).

**Public declarations** (extracted from source; the module docstring lists none)

`casimirCenter`, `deformedVermaRelations`, `deformedVermaIdeal`, `DeformedVerma`, `deformedVerma_lie_def`, `deformedVerma_lie_smul`, `deformedVerma_tmul_smul`, `deformedVermaMk`, `deformedVermaMk_surjective`, `deformedVermaMk_eq_iff`, `deformedVermaMk_eq_zero_iff`, `smul_deformedVermaMk`, `deformedVermaGenerator`, `smul_deformedVermaGenerator`, `smul_deformedVermaGenerator_eq_mk`, `lie_deformedVermaGenerator_eq_smul`, `lie_deformedVermaGenerator_eq_zero_of_mem_positiveNilradical`, `span_deformedVermaGenerator_eq_top`, `existsUnique_deformedVermaHom`, `map_smul_algebra_deformedVermaHom`, `map_lie_deformedVermaHom`, `cartanEvalAlg`, `cartanEvalAlg_ι`, `deformedVermaEquiv`, `deformedVermaEquiv_tmul`, `deformedVermaEquiv_one_tmul_one`, `deformedVermaGenerator_ne_zero`, `deformedVermaBasis`, `pbwWeightShift`, `pbwWeightShift_mem_posRootCone`, `pbwWeightShift_eq_zero_iff`, `lie_deformedVermaBasis`, `repr_deformedVermaBasis_eq_zero_of_ne`, `deformedVermaWeightSpace`, `deformedVermaBasis_zero`, `eq_smul_deformedVermaGenerator_of_weight`, `deformedVermaEndEquiv`, `deformedVermaEndEquiv_symm_apply`, `deformedVermaEndEquiv_apply_smul`, `deformedCentralCharacter` …

**Sources**: [Jantzen 1979](https://doi.org/10.1007/bfb0069521), *Moduln mit einem höchsten Gewicht*; [Harish-Chandra 1951](https://doi.org/10.1090/s0002-9947-1951-0044515-0), *On some applications of the universal enveloping algebra of a semisimple Lie algebra*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*


### Formal Inverse Function Theorem, Linear Form Primality, and Reflection Invariants

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.FormalInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/FormalInverse.lean) · 31 public theorems · 12 definitions · 907 lines

This module develops four commutative-algebraic tools for multivariate formal power series `MvPowerSeries σ K` over a field `K`:

1. **Linear changes of variables (`MvPowerSeries.linSubst`, `MvPowerSeries.linSubstAlgEquiv`)**: an invertible matrix `A : Matrix σ σ K` induces a `K`-algebra automorphism of `MvPowerSeries σ K` sending `X i ↦ ∑ j, C (A i j) * X j`.
2. **Multivariate Formal Inverse Function Theorem (`MvPowerSeries.formalInverseEquiv`)**: a family `g : σ → MvPowerSeries σ K` with vanishing constant terms and invertible linear-part Jacobian matrix `J i j = constantCoeff (pderiv j (g i))` induces a `K`-algebra automorphism `MvPowerSeries σ K ≃ₐ[K] MvPowerSeries σ K` via substitution.
3. **Primality of nonzero linear forms (`MvPowerSeries.prime_X`, `MvPowerSeries.prime_linearForm`, `MvPowerSeries.prod_prime_pow_dvd`)**: every nonzero linear form `∑ i, C (c i) * X i` is a prime element of `MvPowerSeries σ K`, and divisibility by powers of pairwise non-associated primes combines into divisibility by their product in any integral domain.
4. **Single-coordinate sign-reflection invariants (`MvPowerSeries.negCoordEquiv`, `MvPowerSeries.evenCoordSubalgebra`, `MvPowerSeries.sqCoordAlgEquiv`)**: over a field with `(2 : K) ≠ 0`, the subalgebra fixed by `X i₀ ↦ -X i₀` is isomorphic to `MvPowerSeries σ K` via `X i₀ ↦ (X i₀)^2`, with exact Jacobian chain-rule factorization `det (∂(sqCoord (G i))/∂X_j) = (2 * X i₀) * sqCoord (det (∂G_i/∂X_j))`.

**Public declarations** (extracted from source; the module docstring lists none)

`linSubst`, `constantCoeff_linSubst`, `hasSubst_linSubst`, `subst_linSubst_X`, `subst_linSubst_linSubst`, `substAlgHom_linSubst_comp`, `substAlgHom_linSubst_one`, `linSubstAlgEquiv`, `linSubstAlgEquiv_apply`, `linSubstAlgEquiv_X`, `linSubstAlgEquiv_symm_apply`, `constantCoeff_pderiv_eq_coeff_single`, `formalInverseEquiv`, `formalInverseEquiv_apply`, `formalInverseEquiv_X`, `prime_X`, `prime_linearForm`, `linearForm_dvd_linearForm_iff`, `prod_prime_pow_dvd`, `negCoordSubst`, `constantCoeff_negCoordSubst`, `hasSubst_negCoordSubst`, `negCoordEquiv`, `negCoordEquiv_X_self`, `negCoordEquiv_X_of_ne`, `coeff_negCoordEquiv`, `evenCoordSubalgebra`, `mem_evenCoordSubalgebra_iff`, `sqCoordSubst`, `constantCoeff_sqCoordSubst`, `hasSubst_sqCoordSubst`, `sqCoordAlgHom`, `sqCoordAlgHom_X_self`, `sqCoordAlgHom_X_of_ne`, `constantCoeff_sqCoordAlgHom`, `coeff_sqCoordAlgHom`, `sqCoordAlgHom_mem_evenCoordSubalgebra`, `sqCoordAlgEquiv`, `coe_sqCoordAlgEquiv_apply`, `det_pderiv_sqCoordAlgHom` …

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Codimension-1 Verma Embeddings over Hyperplane Fields

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.HyperplaneEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/HyperplaneEmbedding.lean) · 2 public theorems · 1 definitions · 1,496 lines

Using Mathieu's localization-and-twisting functor from `MathieuTwist.lean` and the hyperplane fiber results from `DeformedHyperplane.lean`, this module proves the codimension-1 Verma embedding theorem:

- `LieModule.exists_injective_hom_hyperplaneVerma`: for a dominant integral weight `lam`, positive root `α`, and Weyl group element `w` with `w⁻¹(α) > 0`, there exists an injective `(L_α ⊗[K] U(L))`-linear homomorphism `HyperplaneVerma b B α ((s_α * w) · lam) →ₗ[L_α ⊗[K] U(L)] HyperplaneVerma b B α (w · lam)`.

**Public declarations** (extracted from source; the module docstring lists none)

`weylCorootRep_coroot`, `exists_injective_hom_hyperplaneVerma`

**Sources**: [Verma 1968](https://doi.org/10.1090/s0002-9904-1968-11921-4), *Structure of certain induced representations of complex semisimple Lie algebras*; [Jantzen 1979](https://doi.org/10.1007/bfb0069521), *Moduln mit einem höchsten Gewicht*; [Fiebig 2008](https://doi.org/10.1016/j.aim.2007.08.008), *Sheaves on moment graphs and a localization of Verma flags*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*


### Mathieu's Localization-and-Twisting Functor on Lie Algebra Representations

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.MathieuTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/MathieuTwist.lean) · 43 public theorems · 16 definitions · 1,363 lines

For a Lie algebra `L` over a field `K`, a `K`-field `F` of characteristic zero, an `F`-linear `L`-module `M`, and an `ad`-nilpotent element `f : L` whose action `T m = ⁅f, m⁆` on `M` is injective, this module constructs Mathieu's localization `LocMod T hT` (`M[f⁻¹]`) and its one-parameter family of twisted `L`-actions `twistAct ... z` (`z : F`):

- `LieModule.LocMod`: localization `M[T⁻¹]` as a quotient of `M × ℕ`, with `LocMod.mk`, `LocMod.shift` (`T`), `LocMod.invShift` (`T⁻¹`), `LocMod.map`, and `LocMod.extend`.
- `LieModule.twistAct`: Mathieu's `z`-twisted action `x ★_z (mk m k) = ∑_{j=0}^N p_j(z + k) • mk (T^{N-j} ⁅(ad f)^j x, m⁆) (k + N)`, verified at negative integers `z = -(n : F)` via `LieModule.twistAct_neg_nat` and extended to arbitrary `z : F` by polynomial interpolation.
- `LieModule.twistAct_lie`, `LieModule.twistAct_shift_pow`, `LieModule.twistAct_add_param`, `LieModule.LocMod.map_twistAct`: Lie bracket, shift equivariance, two-parameter composition (giving untwisting `★_{-z} ∘ ★_z = ★_0`), and functoriality.
- `LieModule.TwistedLoc` and `LieModule.twistedLocModule`: the bundled `(F ⊗[K] UniversalEnvelopingAlgebra K L)`-module structure on `LocMod T hT`.

**Public declarations** (extracted from source; the module docstring lists none)

`normAscPoch`, `normAscPoch_zero`, `normAscPoch_one`, `normAscPoch_two`, `normAscPoch_eval_neg_nat`, `locSetoid`, `LocMod`, `LocMod.mk`, `LocMod.ind`, `LocMod.ind₂`, `LocMod.mk_eq_iff`, `LocMod.mk_pow_add`, `locAdd`, `locNeg`, `LocMod.mk_add`, `LocMod.mk_add_same`, `LocMod.mk_zero`, `LocMod.mk_neg`, `LocMod.mk_sub_same`, `locSmul`, `LocMod.smul_mk`, `LocMod.mk_zero_eq_zero_iff`, `LocMod.shift`, `LocMod.shift_mk`, `LocMod.invShift`, `LocMod.invShift_mk`, `LocMod.shift_pow_mk`, `LocMod.invShift_pow_mk`, `LocMod.shift_invShift`, `LocMod.invShift_shift`, `LocMod.shift_pow_invShift_pow`, `LocMod.invShift_pow_shift_pow`, `LocMod.shift_injective`, `LocMod.shift_invShift_pow`, `LocMod.map`, `LocMod.map_mk`, `LocMod.extend`, `LocMod.extend_mk`, `LocMod.extend_shift`, `LocMod.extend_invShift` …

**Sources**: [Mathieu 2000](https://doi.org/10.5802/aif.1765), *Classification of irreducible weight modules*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*


### Ample Cones, Wall-Descent Vanishing, Weak Lefschetz, and the Left-Tensor Hard Lefschetz Engine

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelAmple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelAmple.lean) · 43 public theorems · 10 definitions · 1,223 lines

This file supplies the geometric and algebraic engine for the Elias–Williamson Hodge–Riemann induction on Soergel bimodules:

- **Part 1 — Ample & wall-ample cones and Coxeter left-descent lemma**: `IsAmple`, `IsWallAmple`, existence (`exists_isAmple`, `exists_isWallAmple`), segment convexity (`IsAmple.segment`, `IsAmple.segment_to_wall`), wall-to-ample perturbation (`IsWallAmple.exists_pos_perturb_ample`), root positivity on `inversions`, `inversions_mul_ofIdx_right`, and `coxeter_left_descent_of_right_ascent`.
- **Part 2 — Wall-descent vanishing lemma**: `lefschetzForm_frobRightSpace_diag_eq_zero_of_ker`, `lefschetzForm_frobRight_diag_eq_zero_of_ker`, and its form-preserving morphism corollary `lefschetzForm_eq_zero_of_hom_frobRight_ker`.
- **Part 3 — `WeakLefschetz`, right-tensor propagation, and isotropicity**: `frobRightCounit`, `frobRightLeftForm_rsmul_ι`, `WeakLefschetz`, `WeakLefschetz.regular`, `WeakLefschetz.pullback`, `WeakLefschetz.frobTensorRight_eq`, and `leftForm_comp_eq_zero_of_adjoint_zero`.
- **Part 4 — Left-tensor global Hard Lefschetz engine and segment homotopy**: `frobLeftShiftMap`, `leftSpec_frobLeft_pow_diag_of_wl`, `hardLefschetz_of_leftTensor_wl`, `satisfiesHR_ample_of_exists_and_forall_HL`, `satisfiesHR_wall_of_ample_and_HL`, and `exists_ample_satisfiesHR_frobTensorRight`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAmple`, `IsWallAmple`, `isAmple_iff`, `isWallAmple_iff`, `IsAmple.root'_pos`, `IsWallAmple.root'_eq_zero`, `IsWallAmple.root'_pos_of_ne`, `exists_isAmple`, `exists_isWallAmple`, `IsAmple.segment`, `IsAmple.segment_to_wall`, `IsAmple.segment_from_ample_to_wall`, `IsWallAmple.exists_pos_perturb_ample`, `root'_weylCoweightEquiv`, `IsAmple.root'_pos_of_isPos`, `IsAmple.root'_pos_of_mem_inversions`, `IsWallAmple.root'_pos_of_isPos_of_ne`, `inversions_mul_ofIdx_right`, `coxeter_left_descent_of_right_ascent`, `lefschetzForm_frobRightSpace_diag_eq_zero_of_ker`, `leftSpecFrobRightEquiv_lefschetz_of_root_eq_zero`, `lefschetzForm_frobRight_diag_eq_zero_of_ker`, `lefschetzForm_eq_zero_of_hom_frobRight_ker`, `frobRightCounit`, `frobRightCounit_apply`, `frobRightShiftMap`, `frobRightShiftMap_fst`, `frobRightShiftMap_snd`, `frobRightLeftForm_rsmul_ι`, `WeakLefschetz`, `WeakLefschetz.regular`, `WeakLefschetz.regular_m`, `WeakLefschetz.pullback`, `WeakLefschetz.pullback_m`, `WeakLefschetz.frobTensorRight_eq`, `leftForm_comp_eq_zero_of_adjoint_zero`, `leftForm_comp_eq_zero_of_subsingleton_hom`, `frobLeftShiftMap`, `frobLeftShiftMap_fst`, `leftSpecShiftEquiv` …

**Sources**: [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Wall-Crossing, Bott–Samelson, and Soergel Bimodules

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelBimodule.lean) · 22 public theorems · 13 definitions · 1,206 lines

For a root pairing `P : RootPairing ι F M N` over a field `F` of characteristic zero with base `b : P.Base`, this file constructs:

- the Frobenius right tensor functor `frobTensorRight P B i` (`B ⊗_R B_i`) and elementary wall-crossing bimodule `wallBimodule P i` (`B_i`),
- the quadratic isomorphism `B_i ⊗_R B_i ≅ B_i(1) ⊕ B_i(-1)`,
- the Frobenius biadjunction `(B ⊗_R B_i ⟶ C) ≃ₗ[F] (B ⟶ C ⊗_R B_i)`,
- the two exact standard/costandard sequences for `R_w ⊗_R B_i`,
- Bott–Samelson bimodules `bottSamelson P b l` and the Karoubi-closed category of Soergel bimodules `IsSoergelBimodule P b`, together with tensor closure, finite-dimensional pieces, left-finiteness, finite-dimensional degree-0 `Hom` spaces, and bounded-below gradings.

**Public declarations** (extracted from source; the module docstring lists none)

`frobTensorRight`, `wallBimodule`, `frob_piece_iff`, `frob_rsmul_inv`, `tensorWallRightIso`, `wallBimoduleTensorSelfIso`, `frobAdjRightEquiv`, `tensorWallRightAdjEquiv`, `standardWallProjId`, `standardWallProjId_apply`, `standardWallInclRefl`, `standardWallInclRefl_apply`, `standardWallProjId_surjective`, `standardWallInclRefl_injective`, `standardWall_exact_id`, `standardWallProjRefl`, `standardWallProjRefl_apply`, `standardWallInclId`, `standardWallInclId_apply`, `standardWallProjRefl_surjective`, `standardWallInclId_injective`, `standardWall_exact_refl`, `bottSamelson`, `bottSamelson_nil`, `bottSamelson_cons`, `bottSamelsonAppendIso`, `IsSoergelBimodule`, `IsSoergelBimodule.of_iso`, `IsSoergelBimodule.regular`, `IsSoergelBimodule.wall`, `IsSoergelBimodule.tensor`, `IsSoergelBimodule.finiteDimensional_piece`, `IsSoergelBimodule.leftFinite`, `IsSoergelBimodule.finiteDimensional_hom`, `IsSoergelBimodule.bounded_below`

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Soergel 1992](https://doi.org/10.1515/crll.1992.429.49), *The combinatorics of Harish-Chandra bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Codimension-2 Geometry of Non-Reflection Weyl Elements

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelCodim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelCodim.lean) · 3 public theorems · 2 definitions · 721 lines

For a finite crystallographic reduced root system `P : RootPairing ι F M N` over a field `F` of characteristic zero with base `b : P.Base`, this file proves that every Weyl group element `w ≠ 1` that is not a Coxeter reflection satisfies `dim_F(im(1 - w_N)) ≥ 2`.

**Main results**

- `SoergelBimodule.two_le_finrank_range_sub_weylCoweightEquiv`: if `w ≠ 1` and `w` is not a Coxeter reflection, then `2 ≤ Module.finrank F (LinearMap.range (1 - weylCoweightEquiv P w))`.
- `SoergelBimodule.exists_linearIndependent_sub_weylCoweightEquiv`: yields two linearly independent elements of `im(weylCoweightEquiv P x - weylCoweightEquiv P y)`.
- `SoergelBimodule.not_isReflection_inv_mul_of_incomparable`: Bruhat-incomparable elements `x, y` satisfy `x ≠ y` and `¬ IsReflection (x⁻¹ * y)`.

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Deodhar 1977](https://doi.org/10.1007/bf01390109), *Some characterizations of Bruhat ordering on a Coxeter group and determination of the relative Möbius function*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Left Specialization and Invariant Bilinear Forms on Soergel Bimodules

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelForm.lean) · 80 public theorems · 28 definitions · 1,184 lines

This file constructs left specialization and graded `(R, R)`-invariant `R`-valued bilinear forms on graded `(R, R)`-bimodules:

- **Augmentation ideal and left specialization**: `soergelAugIdeal F N`, `leftAugSub B`, and `leftSpec B := B ⧸ leftAugSub B`, equipped with its internal `ℤ`-grading `leftSpecGrading B`, right `R`-action `leftSpecRsmul B`, functoriality `leftSpecMap`, and `F`-basis descent from graded free `R`-bases (`leftSpecBasis`).
- **Explicit identifications**: `leftSpecRegularEquiv` for `regularBimodule F N` and `leftSpecFrobRightEquiv` for `frobTensorRight P B i`, together with the explicit formula for right multiplication by `SymmetricAlgebra.ι F N y`.
- **Invariant `R`-valued bilinear forms**: `InvariantForm B`, descent to a degree-`0` symmetric bilinear form `specBilin` on `leftSpec B`, canonical forms on `regularBimodule`, `frobTensorRight`, and `bottSamelson`, plus pullback/scaling/direct sum.

**Public declarations** (extracted from source; the module docstring lists none)

`soergelAugIdeal`, `mem_soergelAugIdeal_iff`, `mem_soergelAugIdeal_of_pos`, `ι_mem_soergelAugIdeal`, `sub_algebraMap_soergelAug_mem`, `soergelAug_eq_comp_zero`, `decompose_zero_eq_zero_of_mem_soergelAugIdeal`, `soergelAugIdeal_isHomogeneous`, `leftAugSub`, `mem_leftAugSub_lsmul`, `leftAugSub_lsmul_mem`, `leftAugSub_rsmul_mem`, `map_mem_leftAugSub`, `decompose_finset_sum_val`, `leftAugSub_isHomogeneous`, `leftSpec`, `leftSpecGrading`, `leftSpecMk`, `leftSpecMk_surjective`, `leftSpecMk_eq_zero_iff`, `leftSpecMk_lsmul_eq_smul`, `mem_leftSpecGrading_piece_iff`, `leftSpecMk_mem_piece`, `leftSpecRsmul`, `leftSpecRsmul_mk`, `leftSpecRsmul_one`, `leftSpecRsmul_mul`, `leftSpecRsmul_add`, `leftSpecRsmul_smul`, `leftSpecRsmul_algebraMap`, `leftSpecRsmul_mem_piece`, `leftSpecMap`, `leftSpecMap_mk`, `leftSpecMap_id`, `leftSpecMap_comp`, `leftSpecMap_rsmul`, `leftSpecMap_mem_piece`, `leftSpecEquiv`, `leftSpecEquiv_mk`, `leftSpecEquiv_mem_piece_iff` …

**Sources**: [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Left–Right Form Comparison (Lemma 0) and Real Hodge–Riemann Bridge

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelFormBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelFormBridge.lean) · 20 public theorems · 10 definitions · 1,498 lines

Provides `bsRightForm`, left–right Frobenius compatibility (`frobLeftRightSwapIso`, `bsLeftFrobIso`, `bsRightForm_cons_eq_frobLeftLeftForm`), **Lemma 0** (`bs_adjoint_right_iff_left`), and the real Hodge–Riemann bridge (`InvariantForm.toGradedFormSpace`, `regularForm_satisfiesHR`, `exists_pos_satisfiesHR_frobTensorRight`, `satisfiesHR_of_selfAdj_idempotent`).

**Public declarations** (extracted from source; the module docstring lists none)

`opBimOpIso`, `frobRightMap`, `frobRightIso`, `frobLeftMap`, `frobLeftIso`, `frobRightForm_pullback_frobRightMap`, `frobLeftLeftForm_pullback_frobLeftMap`, `frobLeftRightSwapIso`, `frobLeftRight_form_comm`, `wallOpIso_form_eq`, `tensorWallRightIso_naturality`, `bsLeftFrobIso`, `frobLeftLeftForm_bottSamelson_eq`, `tensorWallLeftIso_comp_bsLeftFrobIso`, `bsRightForm_cons_eq_frobLeftLeftForm`, `coxeterSign`, `coxeterSign_one`, `coxeterSign_ne_zero`, `coxeterSign_mul_simple`, `bsRightForm_eq_coxeterSign_weylInv_bsLeftForm`, `bs_adjoint_right_iff_left`, `InvariantForm.toGradedFormSpace`, `leftSpecLefschetz`, `leftSpecLefschetz_mk`, `isLefschetzOp_leftSpecLefschetz`, `regularForm_satisfiesHR`, `exists_pos_satisfiesHR_frobTensorRight`, `isHomogeneous_range_leftSpecMap`, `leftSpecLefschetz_mem_range_leftSpecMap`, `satisfiesHR_of_selfAdj_idempotent`

**Sources**: [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Adjoints, Opposite Bimodules, and Left Frobenius Tensors

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelFormLoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelFormLoc.lean) · 39 public theorems · 21 definitions · 1,227 lines

This file develops the algebraic bimodule-form machinery built on `SoergelForm`:

- **Graded Gram matrix and `R`-valued bimodule adjoints**: `gramMatrix`, `isUnit_det_gramMatrix`, `InvariantForm.adjoint`, `adjoint_spec`, `adjoint_unique`, and `specBilin_adjoint`.
- **Opposite bimodules and right-`R`-bilinear forms**: `GradedRBimodule.opBim`, `wallOpIso`, `tensorOpIso`, `bottSamelsonOpIso`, and `bsRightForm`.
- **Left Frobenius tensor `frobTensorLeft` and its left-`R`-bilinear form**: `tensorWallLeftIso`, `frobLeftLeftForm`, the Leibniz specialization identity `soergelAug_demazureOp_ι_mul`, and the short exact sequence `0 → leftSpec B (-1) → leftSpec (frobTensorLeft P i B) → leftSpec B (+1) → 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`gramMatrix`, `gramMatrix_mem`, `sum_deg_eq_zero_of_specBilin_nondegenerate`, `det_gramMatrix_mem_zero`, `isUnit_det_gramMatrix`, `eq_zero_of_toFun_eq_zero_of_isGradedFree`, `adjointFun`, `adjointFun_spec`, `InvariantForm.adjoint`, `InvariantForm.adjoint_spec`, `InvariantForm.adjoint_unique`, `InvariantForm.specBilin_adjoint`, `InvariantForm.adjoint_id`, `InvariantForm.adjoint_comp`, `InvariantForm.adjoint_adjoint`, `GradedRBimodule.opBim`, `toOp`, `ofOp`, `ofOp_toOp`, `toOp_ofOp`, `opBim_lsmul`, `opBim_rsmul`, `opBim_opBim`, `opBimHom`, `opBimHom_apply`, `opBimIso`, `regularOpIso`, `tensorOpIso`, `tensorOpIso_hom_tmul`, `wallOpIso`, `bottSamelsonOpIso`, `bsRightForm`, `bsRightForm_specBilin_nondegenerate`, `frobTensorLeft`, `frobLeftMk`, `frobLeftFst`, `frobLeftSnd`, `frobLeftFst_mk`, `frobLeftSnd_mk`, `frobLeft_piece_iff` …

**Sources**: [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Graded `(R, R)`-Bimodules over the Soergel Polynomial Ring

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelGradedBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelGradedBimodule.lean) · 47 public theorems · 30 definitions · 1,020 lines

For a vector space `N` over a field `F`, this file constructs the `F`-linear additive, idempotent-complete category `GradedRBimodule F N` of `ℤ`-graded `(R, R)`-bimodules over `R := soergelRing F N`, together with:

- degree shift functors `shift B n` (with `(B.shift n).piece k = B.piece (k + n)`),
- zero object, binary and finite biproducts, homogeneous subbimodules and quotients,
- idempotent completeness via homogeneous image subbimodules,
- lightweight `LeftMod B` / `RightMod B` wrappers avoiding left/right `Module` diamonds,
- the regular bimodule `regularBimodule F N`, and
- finite-dimensionality of degree-0 morphism spaces `Hom(B, C)` when `B` is left-finitely generated and `C` has finite-dimensional homogeneous pieces.

**Main definitions**

- `SoergelBimodule.GradedRBimodule`: `ℤ`-graded `(R, R)`-bimodules over `R = soergelRing F N`.
- `SoergelBimodule.GradedRBimoduleHom`: degree-0 `(R, R)`-bimodule homomorphisms.
- `SoergelBimodule.GradedRBimodule.shift`, `SoergelBimodule.shiftFunctor`: grading shift `B(n)`.
- `SoergelBimodule.regularBimodule`: the unit `(R, R)`-bimodule `R`.
- `SoergelBimodule.LeftMod`, `SoergelBimodule.RightMod`: diamond-free left and right `R`-module views of a graded bimodule.

**Main results**

- `SoergelBimodule.instHasFiniteBiproductsGradedRBimodule`: finite biproducts exist.
- `SoergelBimodule.instIsIdempotentCompleteGradedRBimodule`: all idempotents split.
- `SoergelBimodule.finiteDimensional_hom_of_leftFinite`: `FiniteDimensional F (B ⟶ C)` when `B` is finitely generated as a left `R`-module and `C` has finite-dimensional graded pieces.

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Graded Left `R`-Modules, Direct-Summand Freeness, and Graded Rank

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelGradedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelGradedModule.lean) · 24 public theorems · 16 definitions · 1,065 lines

Flags: 1 formalization caveat

This file develops the graded left `R`-module (`R := soergelRing F N`) infrastructure used across Soergel's (2007) support filtration and Hom formula theory:

- `SoergelBimodule.GradedRModule`: `ℤ`-graded left modules over `soergelRing F N`, together with graded morphisms (`Hom`), graded equivalences (`Equiv`), shifts (`shift`), direct sums (`prod`), and forgetful functors (`ofBimodule`, `homOfBimodule`, `equivOfBimoduleIso`).
- `SoergelBimodule.GradedRModule.IsGradedFree`: graded finite-freeness (existence of a finite homogeneous `R`-basis), with closure under shifts, direct sums, graded extensions (`IsGradedFree.of_exact_middle`), kernels of surjections onto free modules (`IsGradedFree.of_exact_left`), and graded direct summands (`IsGradedFree.of_retract`, proved via degree-block diagonalization of the augmented idempotent matrix and unitriangular lifting).
- `SoergelBimodule.GradedRModule.gradedRank`: well-defined graded rank in `LaurentPolynomial ℤ` with `gradedRank (R(a)) = T (-a)`, additivity on direct sums and short exact sequences, and vanishing characterization.

**Public declarations** (extracted from source; the module docstring lists none)

`soergelAug`, `soergelAug_eq_zero_of_pos`, `algebraMap_soergelAug_of_mem_zero`, `GradedRModule`, `piece`, `Hom`, `Hom.map_piece`, `Hom.isHomogeneous`, `Equiv`, `Equiv.symm`, `equivOfBijective`, `shift`, `shift_piece`, `prod`, `regular`, `ofBimodule`, `homOfBimodule`, `equivOfBimoduleIso`, `IsGradedFree`, `IsGradedFree.of_equiv`, `IsGradedFree.regular`, `IsGradedFree.shift`, `IsGradedFree.prod`, `mem_piece_iff_repr`, `IsGradedFree.finrank_piece_eq`, `finrank_soergelGrading_zero`, `sum_T_eq_of_finrank_eq`, `gradedRank`, `gradedRank_eq_sum_T`, `gradedRank_regular`, `gradedRank_shift`, `gradedRank_prod`, `gradedRank_of_equiv`, `subsingleton_of_isGradedFree_of_gradedRank_eq_zero`, `IsGradedFree.of_retract`, `exists_splitOfExactFree`, `IsGradedFree.of_exact_middle`, `IsGradedFree.of_exact_left`, `gradedRank_exact`

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Graded Linear Algebra for Hard Lefschetz and Hodge–Riemann Relations

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelLefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelLefschetz.lean) · 44 public theorems · 18 definitions · 1,203 lines

This file develops the graded linear algebra underlying the Elias–Williamson Hodge theory of Soergel bimodules on top of `SoergelSignature`:

- **Graded form spaces and Lefschetz operators**: `GradedFormSpace V`, `IsLefschetzOp`, `lefschetzPow`, `lefschetzForm`, `primitiveSubspace`, `SatisfiesHL`, and `SatisfiesHR`.
- **Lefschetz decomposition**: nondegeneracy of `lefschetzForm`, the orthogonal splitting `V_{-k} = P^{-k} ⊕ L(V_{-(k+2)})`, and the signature recurrence.
- **Continuity and inheritance of Hodge–Riemann**: constancy along continuous Hard Lefschetz paths (`hodgeRiemann_of_continuous_hardLefschetz`), equivariant transport, orthogonal summand inheritance, and signed orthogonal direct sums.
- **The perturbation lemma**: `exists_pos_hodgeRiemann_frobRight_perturb`, proving `SatisfiesHR` at degree `d + 1` on `V(1) ⊕ V(-1)` for sufficiently small `ε > 0` under `(a, b) ↦ (L₀ a + ε Q b, L₀ b + ε a)`.

**Public declarations** (extracted from source; the module docstring lists none)

`GradedFormSpace`, `GradedFormSpace.piece`, `IsLefschetzOp`, `IsLefschetzOp.pow_mem_piece`, `IsLefschetzOp.pow_selfAdj`, `lefschetzPow`, `coe_lefschetzPow`, `lefschetzForm`, `lefschetzForm_apply`, `lefschetzForm_symm`, `primitiveSubspace`, `mem_primitiveSubspace_iff`, `SatisfiesHL`, `SatisfiesHR`, `eq_zero_of_form_piece_eq_zero`, `finrank_piece_neg_eq`, `ker_lefschetzForm_eq_ker_lefschetzPow`, `lefschetzForm_nondegenerate_iff_inj`, `satisfiesHL_iff_inj_pow`, `satisfiesHL_iff_ker_pow_eq_bot`, `satisfiesHL_iff_nondegenerate_lefschetzForm`, `SatisfiesHL.lefschetzForm_nondegenerate`, `lefschetzStepNeg`, `coe_lefschetzStepNeg`, `lefschetzStepNeg_isometry`, `SatisfiesHL.lefschetzStepNeg_injective`, `SatisfiesHL.orthogonal_range_lefschetzStepNeg`, `SatisfiesHL.isCompl_primitive_range`, `SatisfiesHL.primitive_ortho_range`, `SatisfiesHL.primitive_nondegenerate`, `SatisfiesHL.finrank_primitive_add`, `SatisfiesHL.signature_lefschetzForm_eq_add`, `signInt`, `signInt_cast_real`, `signInt_add`, `signInt_sub_one`, `signInt_eq_one_or_neg_one`, `SatisfiesHL.hr_at_iff_signature`, `continuousOn_pow_of_continuousOn`, `hodgeRiemann_of_continuous_hardLefschetz` …

**Sources**: [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [de Cataldo & Migliorini 2005](https://doi.org/10.1016/j.ansens.2005.07.001), *The Hodge theory of algebraic maps*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### The Graded Polynomial Ring for Soergel Bimodules

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelRing.lean) · 42 public theorems · 12 definitions · 645 lines

For a vector space `N` over a field `F`, this file sets up the `ℤ`-graded polynomial ring `soergelRing F N := SymmetricAlgebra F N` with linear forms `N` placed in degree `2`: `R = ⨁_{n ≥ 0} R^{2n}`, where `R^{2n} = Sym^n(N)`.

**Main definitions**

- `SoergelBimodule.soergelRing`: the polynomial ring `SymmetricAlgebra F N`.
- `SoergelBimodule.soergelGrading`: the `ℤ`-grading of `soergelRing F N` with `N` in degree `2`, obtained via `TauCeti.coarsenGrading` along `n ↦ 2 * (n : ℤ)`.
- `SoergelBimodule.weylCoweightEquiv`, `SoergelBimodule.weylAlgEquiv`: the faithful left action of `P.weylGroup` on `N` and by degree-preserving `F`-algebra automorphisms on `soergelRing F N`.
- `SoergelBimodule.demazureOp`, `SoergelBimodule.halfCoroot`, `SoergelBimodule.invariantsSubalgebra`: the simple Demazure operators `∂_i` (homogeneous of degree `-2`), the Frobenius element `Λ_i = (1/2) α_i^∨ ∈ R^2` with `∂_i(Λ_i) = 1`, and the `s_i`-invariant subalgebra `R^{s_i}`.

**Main results**

- `SoergelBimodule.finiteDimensional_soergelGrading`: every homogeneous piece `R^k` is finite-dimensional.
- `SoergelBimodule.frobenius_decomp`: every `f ∈ R` decomposes uniquely as `a + b * Λ_i` with `a, b ∈ R^{s_i}`, given explicitly by `b = ∂_i(f)` and `a = ∂_i(f * Λ_i)`.
- `SoergelBimodule.dvd_mul_iff_of_linearIndependent_ι`: linearly independent linear forms in `N` are coprime in `soergelRing F N`.

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Demazure 1973](https://doi.org/10.1007/bf01418790), *Invariants symétriques entiers des groupes de Weyl et torsion*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Sylvester Signature and Continuity of Real Bilinear Forms

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelSignature.lean) · 24 public theorems · 3 definitions · 459 lines

This file develops Sylvester signature and continuous-family invariance for real bilinear forms:

- `SoergelKV.signature`: Sylvester signature `sigPos - sigNeg` of a real bilinear form.
- Invariance under positive scaling (`signature_smul_pos`) and isometries (`signature_congr`), characterization of definite forms (`signature_eq_finrank_iff_posDef`, `signature_eq_neg_finrank_iff_negDef`), vanishing on forms with half-dimensional totally isotropic subspaces (`signature_eq_zero_of_totally_isotropic`), additivity over orthogonal splittings (`signature_add_of_isCompl_ortho`, `signature_prodBilinForm`), and hyperbolic forms (`signature_hyperbolicBilinForm`).
- Openness of positive definiteness and nondegeneracy along continuous families (`eventually_posDef_of_posDef`, `eventually_nondegenerate_and_signature_eq`), and constancy of signature along continuous nondegenerate paths on `[0, 1]` (`signature_const_of_continuous_nondegenerate`).

**Public declarations** (extracted from source; the module docstring lists none)

`signature`, `nondegenerate_of_ker_eq_bot`, `nondegenerate_smul`, `radical_toQuadraticMap_eq_ker`, `sigPos_add_sigNeg_eq_finrank`, `signature_neg`, `signature_eq_zero_of_finrank_zero`, `sigPos_smul_pos`, `signature_smul_pos`, `signature_congr`, `nondegenerate_congr`, `signature_eq_finrank_iff_posDef`, `signature_eq_neg_finrank_iff_negDef`, `signature_eq_zero_of_totally_isotropic`, `nondegenerate_restrict_of_isCompl_ortho`, `signature_add_of_isCompl_ortho`, `prodBilinForm`, `prodBilinForm_apply`, `prodBilinForm_nondegenerate`, `signature_prodBilinForm`, `hyperbolicBilinForm`, `hyperbolicBilinForm_apply`, `hyperbolicBilinForm_nondegenerate`, `signature_hyperbolicBilinForm`, `eventually_posDef_of_posDef`, `eventually_nondegenerate_and_signature_eq`, `signature_const_of_continuous_nondegenerate`

**Sources**: [Bourbaki 2007](https://leanprover-community.github.io/mathlib4_docs/references.html#bourbaki2007), *Algèbre. Chapitre IX: Formes sesquilinéaires et formes quadratiques*; [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Standard Bimodules `R_w` and Codimension-2 Splitting

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelStandard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelStandard.lean) · 4 public theorems · 4 definitions · 563 lines

For a root pairing `P : RootPairing ι F M N`, this file constructs the standard graded `(R, R)`-bimodules `standardBimodule P w` (`R_w` for `w : P.weylGroup`), proves their tensor multiplication `R_x ⊗_R R_y ≅ R_{x * y}`, computes all graded morphism spaces `Hom•(R_x, R_y)`, and proves the codimension-2 splitting theorem: every short exact sequence `0 → R_y(m) → E → R_x(n) → 0` splits whenever `x ≠ y` and `¬ IsReflection (x⁻¹ * y)`.

**Main definitions**

- `SoergelBimodule.standardBimodule`: standard bimodule `R_w`.
- `SoergelBimodule.standardBimoduleTensorIso`: `R_x ⊗_R R_y ≅ R_{x * y}`.
- `SoergelBimodule.homStandardBimoduleSelf`: `Hom_0(R_x, R_x(d)) ≃ₗ[F] R^d`.

**Main results**

- `SoergelBimodule.hom_standardBimodule_eq_zero_of_ne`: `Hom_0(R_x, R_y(d)) = 0` for `x ≠ y`.
- `SoergelBimodule.split_of_not_isReflection`: codimension-2 splitting of extensions between standard bimodules whose ratio is not a Coxeter reflection.

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Generic Localization, Weyl Eigenspaces, and Support Functors

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelSupport.lean) · 59 public theorems · 20 definitions · 1,385 lines

For a root pairing `P : RootPairing ι F M N` over a field `F`, this file develops Soergel's (2007) Section 5 localization and support-functor machinery for graded `(R, R)`-bimodules:

- Generic localization `LocLeft B := K ⊗_R B` (`K := FractionRing (soergelRing F N)`), Weyl eigenspaces `eigenspace P B x`, linear independence `eigenspace_iSupIndep`, and generic semisimplicity `HasWeylSupport P B` (proved for all standard and Soergel bimodules).
- Homogeneous support subbimodules `supportSub` (`Γ_A B`) and support quotients `supportQuot` (`Γ^A B`), relative subquotients `supportSlice`, singleton bimodule structure (`supportedOnSingleton_equiv_standardBimodule`), and the explicit wall-crossing equivalences `frobTensorRight_pair_equiv` on `s_i`-pairs `{x, x * s_i}`.

**Public declarations** (extracted from source; the module docstring lists none)

`soergelFrac`, `LocLeft`, `toLeftMod`, `leftLinearMap`, `rightMulLeftLinear`, `locMap`, `locMapHom`, `locRsmulLinear`, `locRsmul`, `locMap_zero`, `locMap_add`, `locMap_sub`, `locMap_lsmul`, `locMapHom_tmul`, `locMapHom_locMap`, `locMapHom_id`, `locMapHom_comp`, `locRsmul_tmul`, `locRsmul_locMap`, `locRsmul_zero`, `locRsmul_add`, `locRsmul_sub`, `locRsmul_smul`, `locRsmul_mul`, `locRsmul_comm`, `locMapHom_locRsmul`, `IsLeftTorsionFree`, `isLeftTorsionFree_of_isGradedFree`, `locMap_eq_zero_iff`, `locMap_injective_of_isLeftTorsionFree`, `locMapHom_eq_localizedMap`, `locMapHom_injective`, `locMapHom_surjective`, `locMapHom_exact`, `exists_ι_weylAlgEquiv_ne`, `eigenspace`, `mem_eigenspace_iff`, `locMapHom_mem_eigenspace`, `eigenspace_iSupIndep`, `HasWeylSupport` …

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Graded Tensor Product of `(R, R)`-Bimodules

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.SoergelTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/SoergelTensor.lean) · 26 public theorems · 15 definitions · 1,107 lines

This file constructs the graded balanced tensor product `tensorBimodule B C` (`B ⊗_R C`) of two graded `(R, R)`-bimodules as the homogeneous quotient of `B ⊗[F] C` by the balancing submodule generated by `(b · r) ⊗ c - b ⊗ (r · c)`.

**Main definitions**

- `SoergelBimodule.tensorBimodule`: graded tensor product `B ⊗_R C`.
- `SoergelBimodule.tensorLift`: universal property out of `B ⊗_R C`.
- `SoergelBimodule.tensorMap` / `SoergelBimodule.tensorIso`: functoriality on morphisms and isos.
- `SoergelBimodule.tensorAssoc`: associativity isomorphism `(A ⊗_R B) ⊗_R C ≅ A ⊗_R (B ⊗_R C)`.
- `SoergelBimodule.tensorLeftUnitor` / `SoergelBimodule.tensorRightUnitor`: unitors with `R`.
- `SoergelBimodule.tensorShiftLeftIso` / `SoergelBimodule.tensorShiftRightIso`: shift distributivity.
- `SoergelBimodule.tensorProdLeftIso` / `SoergelBimodule.tensorProdRightIso`: biproduct distributivity.

**Sources**: [Soergel 2006](https://doi.org/10.1017/s1474748007000023), *Kazhdan-Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Weyl Coinvariant Algebra: Wall Decomposition and Frobenius Duality

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.WeylCoinvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/WeylCoinvariant.lean) · 13 public theorems · 6 definitions · 538 lines

For a finite-dimensional semisimple Lie algebra `L` with non-degenerate Killing form over an algebraically closed field `K` of characteristic zero, a Cartan subalgebra `H`, and a base `b` of `RS := LieAlgebra.IsKilling.rootSystem H` with Weyl group `W := RS.weylGroup`, let `C := weylCoinvariant H = S(H) ⧸ weylHilbertIdeal H`.

**Public declarations** (extracted from source; the module docstring lists none)

`weylCoinvariantAct`, `weylCoinvariantAct_mk`, `weylWallCoinvariant`, `mem_weylWallCoinvariant`, `weylDividedDiff`, `ι_coroot_mul_weylDividedDiff`, `weylDividedDiff_mul_of_weylAct_eq`, `weylDividedDiff_mem_weylWallInvariants`, `weylDividedDiff_mem_weylHilbertIdeal`, `weylCoinvariantDividedDiff`, `weylCoinvariantDividedDiff_mk`, `weylCoinvariantWallEquiv`, `weylCoinvariantWallEquiv_symm_apply`, `finrank_weylWallCoinvariant`, `weylWallCoinvariantFrobeniusEquiv`, `weylWallCoinvariantFrobeniusEquiv_apply`, `finrank_hom_of_frobenius`, `finrank_hom_weylCoinvariant`, `finrank_hom_weylWallCoinvariant`

**Sources**: [Demazure 1973](https://doi.org/10.1007/bf01418790), *Invariants symétriques entiers des groupes de Weyl et torsion*; [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Soergel 1990](https://doi.org/10.1090/s0894-0347-1990-1029692-5), *Kategorie O, perverse Garben und Moduln über den Koinvarianten zur Weylgruppe*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*


### Chevalley--Shephard--Todd, Determinant Identity, and Frobenius Property of `C`

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.WeylFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/WeylFrobenius.lean) · 14 public theorems · 6 definitions · 1,178 lines

For a finite-dimensional semisimple Lie algebra `L` with non-degenerate Killing form over an algebraically closed field `K` of characteristic zero, a Cartan subalgebra `H`, and a base `b` of `RS := LieAlgebra.IsKilling.rootSystem H` with Weyl group `W := RS.weylGroup`, let `R := SymmetricAlgebra K H`, `RW := TauCeti.linearInvariants H`, and `C := weylCoinvariant H`.

**Public declarations** (extracted from source; the module docstring lists none)

`pullBasisFromEval`, `pullBasisFromEval_apply`, `finrank_weylCoinvariant`, `free_symmetricAlgebra_over_linearInvariants`, `exists_basicInvariants_and_jacobian`, `exists_homogeneous_basis_weylCoinvariant`, `ι_coroot_dvd_sub_weylAct_ofIdx`, `two_dvd_card_weylGroup_of_nonempty`, `pow_card_div_two_dvd_det_of_involution`, `exists_det_weylAct_basis_eq`, `weylSkewSymmetrizer`, `weylSkewSymmetrizer_weylAct`, `weylDiscriminant_dvd_weylSkewSymmetrizer`, `weylDiscriminantDiv`, `weylDiscriminant_mul_weylDiscriminantDiv`, `weylCoinvariantTrace`, `weylCoinvariantTrace_mk`, `weylCoinvariantFrobeniusEquiv`, `weylCoinvariantFrobeniusEquiv_apply`

**Sources**: [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Kostant 1963](https://doi.org/10.2307/2373130), *Lie Group Representations on Polynomial Rings*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Soergel's Hyperplane-Glueing Theorem (`V₁ = V₂`) and Formal IFT at Regular & Wall Weights

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.WeylGlueing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/WeylGlueing.lean) · 23 public theorems · 11 definitions · 1,022 lines

For a finite-dimensional semisimple Lie algebra `L` with non-degenerate Killing form over an algebraically closed field `K` of characteristic zero, a Cartan subalgebra `H`, and a base `b` of `RS := LieAlgebra.IsKilling.rootSystem H` with Weyl group `W := RS.weylGroup`, let `R := SymmetricAlgebra K H`, `RW := TauCeti.linearInvariants H`, and `Rhat := MvPowerSeries (Fin (Module.finrank K H)) K`.

**Public declarations** (extracted from source; the module docstring lists none)

`toMvPowerSeries`, `toMvPowerSeries_ι_basis`, `toMvPowerSeries_ι`, `toMvPowerSeries_injective`, `constantCoeff_toMvPowerSeries`, `pderiv_toMvPowerSeries`, `embedAt`, `embedAt_zero`, `embedAt_ι`, `constantCoeff_embedAt`, `pderiv_embedAt`, `det_pderiv_embedAt`, `embedAt_weylVector_hcProjectionLinear`, `weylDiag`, `weylDiag_tmul`, `weylGlueSubmodule`, `weylDiag_injective_and_range_eq`, `mvPowerSeriesAlgInvariants`, `weylDiagHat`, `weylGlueSubmoduleHat`, `weylDiagHat_injective_and_range_eq`, `weylWallInvariants`, `mem_weylWallInvariants`, `weylWallInvariantsAlgInvariants`, `weylDiagHatWall`, `weylDiagHatWall_injective_and_range_eq`, `exists_formalInverseEquiv_regular`, `exists_formalInverseEquiv_weylVector`, `finrank_pos_of_root`, `wallAdaptedBasis`, `wallAdaptedBasis_zero`, `wallAdaptedBasis_mem_ker`, `embedAt_weylAct_wall`, `exists_formalInverseEquiv_wall`

**Sources**: [Soergel 1990](https://doi.org/10.1090/s0894-0347-1990-1029692-5), *Kategorie O, perverse Garben und Moduln über den Koinvarianten zur Weylgruppe*; [Fiebig 2008](https://doi.org/10.1016/j.aim.2007.08.008), *Sheaves on moment graphs and a localization of Verma flags*; [Braden & MacPherson 2001](https://doi.org/10.1007/s002080100232), *From moment graphs to intersection cohomology*; [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Weyl Action on `S(H)`, Pseudoreflection Classification, and the Weyl Discriminant

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlVerma.WeylReflections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlVerma/WeylReflections.lean) · 39 public theorems · 8 definitions · 1,000 lines

For a finite-dimensional Lie algebra `L` with non-degenerate Killing form over an algebraically closed field `K` of characteristic zero and a Cartan subalgebra `H` with root system `RS := LieAlgebra.IsKilling.rootSystem H` and Weyl group `W := RS.weylGroup`, this module sets up:

1. **Left Weyl action on `SymmetricAlgebra K H`**: `weylCorootRep H`, `weylAct H`, the double-dual intertwining isomorphism `symEvalEquiv H : S(H) ≃ₐ[K] S(H**)`, `weylHilbertIdeal H`, and `weylCoinvariant H := S(H) ⧸ weylHilbertIdeal H`.
2. **Pseudoreflection classification and inertia**: every pseudoreflection of `RS.weylGroupRootRep` is a root reflection `ofIdx RS α` for a unique positive root `α`, every reflecting hyperplane `ker (coroot' α)` has inertia group `{1, ofIdx RS α}` of order `2`, and the number of pseudoreflections equals `|Φ⁺|`.
3. **Weyl discriminant**: `weylDiscriminant b = ∏_{α > 0} ι (coroot α)` is nonzero, homogeneous of degree `|Φ⁺|`, and transforms under `weylAct H w` by `weylSign RS b w`.

**Public declarations** (extracted from source; the module docstring lists none)

`weylCorootRep`, `apply_weylCorootRep`, `evalEquiv_weylCorootRep`, `weylCorootRep_ofIdx`, `weylGroup_ofIdx_ne_one`, `weylAct`, `weylAct_def`, `weylAct_eq_symmetricAlgebra`, `weylAct_ι`, `weylAct_one`, `weylAct_mul`, `weylAct_symm`, `lift_weylAct`, `symmetricAlgebraInvariants_weylCorootRep_eq`, `weylAct_of_mem_linearInvariants`, `symEvalEquiv`, `symEvalEquiv_symm_def`, `symEvalEquiv_ι`, `symEvalEquiv_weylAct`, `algebraMapInv_symEvalEquiv`, `map_symEvalEquiv_linearInvariants`, `linearInvariantsEvalEquiv`, `coe_linearInvariantsEvalEquiv`, `weylHilbertIdeal`, `weylCoinvariant`, `map_symEvalEquiv_weylHilbertIdeal`, `weylHilbertIdeal_def`, `weylCoinvariantEvalEquiv`, `weylCoinvariantEvalEquiv_mk`, `weylGroupRootRep_injective`, `coroot'_apply_root_self`, `coroot_ne_zero`, `fixedSubmodule_weylGroupRootRep_ofIdx`, `finrank_quotient_fixedSubmodule_ofIdx`, `pseudoreflectionSubgroup_weylGroupRootRep_eq_top`, `exists_ofIdx_of_finrank_quotient_fixedSubmodule_eq_one`, `card_inertia_coroot_eq_two`, `reflectingHyperplanes_weylGroupRootRep`, `ker_coroot'_injOn_posRoots`, `coroot_not_smul_of_ne_posRoots` …

**Sources**: [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Transport of Coxeter Combinatorics, Kazhdan--Lusztig Polynomials, and Weyl Groups

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.KlvCohomology.KlPolyTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/KlvCohomology/KlPolyTransport.lean) · 5 public theorems · 4 definitions · 376 lines

This module transports Coxeter lengths, Bruhat order, Kazhdan--Lusztig polynomials `cs.klPoly`, longest elements, and Weyl-group isomorphisms across bijections of simple indices and root systems.

**Public declarations** (extracted from source; the module docstring lists none)

`coxeter_length_map_of_mulEquiv`, `coxeter_bruhatLE_map_iff_of_mulEquiv`, `coxeter_klPoly_map_of_mulEquiv`, `coxeter_isLongest_map_of_mulEquiv`, `weylGroupEquivOfIndexEquiv`, `weylGroupEquivOfIndexEquiv_ofIdx`

**Literature-linked results**

- *theorem, close match* — Transport of Coxeter length, Bruhat order, longest elements, and Kazhdan–Lusztig polynomials across simple-generator-preserving group equivalences. (4 declarations; Kazhdan & Lusztig 1979; Björner & Brenti 2005)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Abstract Graded Pairing Spaces, Hard Lefschetz, and Hodge–Riemann Relations

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.LefschetzHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/LefschetzHodge.lean) · 52 public theorems · 15 definitions · 1,070 lines

This file develops the purely linear-algebraic Hodge theory used in the Elias–Williamson proof of positivity of Kazhdan–Lusztig polynomials:

1. `GradedPairingSpace`, `IsLefschetzOp`, `IsHardLefschetz`, `primitiveSubspace`, `hodgeSign`, and `IsHodgeRiemann`.
2. Sylvester positive inertia index (`posIndex`) via the finite-dimensional real spectral theorem, including orthogonal additivity, isotropic-complement signature computation, and constancy along nondegenerate affine pencils on preconnected subsets of `ℝ`.
3. The exact extension theorem (`hodgeRiemann_of_extension`) for a short exact sequence `0 → U(-1) → V → U(1) → 0` with `N = j ∘ q`, and its split totally isotropic specialization (`hardLefschetz_of_split_extension`, `hodgeRiemann_of_split_extension`).
4. Orthogonal direct summand inheritance of Hard Lefschetz and Hodge–Riemann relations.

**Public declarations** (extracted from source; the module docstring lists none)

`GradedPairingSpace`, `finrank_deg_eq_neg`, `exists_deg_eq_bot`, `IsLefschetzOp`, `IsHardLefschetz`, `lefschetzDegMap`, `primitiveSubspace`, `primitiveDeg`, `stepDegMap`, `imageStepDeg`, `lefschetzForm`, `hodgeSign`, `IsHodgeRiemann`, `LefschetzExtension`, `nilpOp`, `jDeg`, `qDeg`, `hodgeRiemann_of_extension`, `hardLefschetz_of_split_extension`, `hodgeRiemann_of_split_extension`, `hardLefschetz_of_summand`, `hodgeRiemann_of_summand`

**Literature-linked results**

- *theorem, exact match* — Orthogonal primitive decomposition, Elias–Williamson's Hodge–Riemann extension theorem from Hard Lefschetz on V and Hodge–Riemann on U, and direct-summand inheritance. (5 declarations; Elias & Williamson 2014; Elias, Makisumi, Thiel & Williamson 2020)

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*


### Graded Bilinear Spaces, Hard Lefschetz, and Hodge--Riemann Relations

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.SoergelHodge.Lefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/SoergelHodge/Lefschetz.lean) · 44 public theorems · 12 definitions · 1,376 lines

Flags: 1 formalization caveat

Real finite-dimensional Hodge theory for graded bilinear spaces, supporting the Elias--Williamson proof of Soergel's conjecture and Kazhdan--Lusztig positivity:

1. Signature additivity on orthogonal direct sums, orthonormal bases for positive-definite forms, and trace equals rank for idempotent endomorphisms.
2. Openness of nondegeneracy and continuity of `sigPos` along continuous families of symmetric bilinear forms.
3. Graded bilinear spaces (`GradedBilin`), Lefschetz operators (`IsLefschetzOp`), Hard Lefschetz (`IsHardLefschetz`), primitive subspaces (`primSub`), and Hodge--Riemann bilinear relations (`IsHodgeRiemann`).
4. Lefschetz decomposition, signature characterization of `IsHodgeRiemann`, continuity transport along `[0, 1]`, orthogonal summand inheritance, and transport across graded isometries.

**Public declarations** (extracted from source; the module docstring lists none)

`radical_toQuadraticMap_eq_ker`, `sigPos_add_sigNeg_of_separatingLeft`, `posDef_iff_sigPos_eq_finrank`, `negDef_iff_sigNeg_eq_finrank`, `sigPos_smul_pos`, `sigPos_smul_neg`, `sigPos_restrict_le_of_ortho`, `sigPos_add_of_isCompl_ortho`, `exists_orthonormal_basis_of_posDef`, `trace_eq_finrank_range_of_isIdempotentElem`, `exists_pos_forall_sigPos_eq`, `sigPos_eq_of_continuousOn_Icc`, `GradedBilin`, `GradedBilin.toDirectSum`, `GradedBilin.sum_comp_eq`, `IsLefschetzOp`, `IsLefschetzOp.pow_map_gr`, `IsLefschetzOp.pow_selfAdj`, `IsLefschetzOp.add`, `IsLefschetzOp.smul`, `form_sep_gr`, `finrank_gr_neg_eq`, `exists_gr_eq_bot_of_gt`, `lefForm`, `lefForm_apply`, `lefForm_isSymm`, `IsHardLefschetz`, `isHardLefschetz_iff_inj`, `IsHardLefschetz.inj_step`, `primSub`, `mem_primSub_iff`, `hrSign`, `hrSign_add_two`, `hrSign_parity_add_two`, `hrSign_add_one_succ`, `hrSign_add_one_zero`, `hrSign_eq_one_or_neg_one`, `hrSign_eq_one_iff`, `IsHodgeRiemann`, `lefStepMap` …

**Literature-linked results**

- *theorem, exact match* — Orthogonal primitive Lefschetz decomposition, Sylvester positive-signature characterization of the Hodge–Riemann relations, deformation invariance along continuous Hard Lefschetz families, and inheritance by orthogonal L-stable summands. (5 declarations; Elias & Williamson 2014; Elias, Makisumi, Thiel & Williamson 2020)

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*


### Hyperbolic Graded Bilinear Spaces and the Tiny-`ε` Perturbation Theorem

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.SoergelHodge.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/SoergelHodge/Perturbation.lean) · 2 public theorems · 4 definitions · 1,138 lines

Given a finite-dimensional graded bilinear space `(E, G)` and commuting Lefschetz operators `L₀, C` with `IsHodgeRiemann G L₀`, this file proves that the hyperbolic extension `E(+1) ⊕ E(-1)` (modeled on `E × E` with form `G.form a b' + G.form b a'`) satisfies `IsHodgeRiemann` for the perturbed Lefschetz operator `L_hyp(ε)(a, b) = (L₀ a + ε C² b, ε a + L₀ b)` for all sufficiently small `ε > 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`hypGradedBilin`, `hypOp`, `isLefschetzOp_hypOp`, `exists_pos_isHodgeRiemann_hyp`

**Literature-linked results**

- *theorem, exact match* — Elias–Williamson hyperbolic perturbation lemma: if (E, G, L_0) satisfies the Hodge–Riemann relations and [L_0, C] = 0, then (E(+1) ⊕ E(-1), hypOp(ε)) satisfies Hodge–Riemann for all sufficiently small ε > 0. (2 declarations; Elias & Williamson 2014; Elias, Makisumi, Thiel & Williamson 2020)

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Elias & Williamson 2014](https://doi.org/10.4007/annals.2014.180.3.6), *The Hodge theory of Soergel bimodules*


### Deodhar Subexpressions, Defect Polynomials, and Bott--Samelson Word Expansions

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.Subexpression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/Subexpression.lean) · 119 public theorems · 22 definitions · 1,176 lines

For any Coxeter system `cs : CoxeterSystem M W` on `B`, word `ω : List B`, and subexpression `σ : Fin ω.length → Bool`, we define right-to-left suffix products `cs.subexprSuffix ω σ k`, targets `cs.subexprProd ω σ`, Deodhar step types (`U₁, U₀, D₁, D₀`), step and total defects `cs.subexprStepDefect` and `cs.deodharDefect`, and `cs.defectLaurentPoly S ω x`. In `IwahoriHeckeAlgebra.SoergelHeckeAlgebra M S` ($c = v^{-1} - v$), we define `klSimpleElem`, `bottSamelsonElem`, and `klHeckeBar`, proving Deodhar's Bott--Samelson expansion, bar symmetry, functorial base change, and rank-two $A_2$ defect separation on `[0, 1, 0]`.

**Main declarations**

- `CoxeterSystem.subexprWord`, `CoxeterSystem.subexprSuffix`, `CoxeterSystem.subexprProd`, `CoxeterSystem.demazureBruhatFinset`: subwords, suffix products, targets, and Demazure Bruhat set.
- `CoxeterSystem.DeodharStepType`, `CoxeterSystem.subexprStepType`, `CoxeterSystem.subexprStepFilter`, `CoxeterSystem.subexprStepDefect`, `CoxeterSystem.deodharDefect`, `CoxeterSystem.defectLaurentPoly`: Deodhar step classification, step defect, total Deodhar defect, and defect Laurent polynomial.
- `IwahoriHeckeAlgebra.soergelParam`, `IwahoriHeckeAlgebra.SoergelHeckeAlgebra`, `IwahoriHeckeAlgebra.klSimpleElem`, `IwahoriHeckeAlgebra.bottSamelsonElem`, `IwahoriHeckeAlgebra.klHeckeBar`, `IwahoriHeckeAlgebra.klHeckeBarRingEquiv`, `IwahoriHeckeAlgebra.soergelRingMap`: Soergel-normalized Iwahori--Hecke algebra, Bott--Samelson elements, bar involution, and functorial base change.

**Literature-linked results**

- *theorem, exact match* — Parity/length identity for Deodhar defect, bar-invariance of Bott–Samelson elements b_{ω_1}⋯b_{ω_k}, and Deodhar's combinatorial formula b_{ω_1}⋯b_{ω_k} = ∑_x Δ_{ω, x}(v) H_x. (5 declarations; Deodhar 1990; Kazhdan & Lusztig 1979; Elias, Makisumi, Thiel & Williamson 2020)

**Sources**: [Elias, Makisumi, Thiel & Williamson 2020](https://doi.org/10.1007/978-3-030-48826-0), *Introduction to Soergel Bimodules*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Deodhar 1990](https://doi.org/10.1007/bf00181467), *A combinatorial setting for questions in Kazhdan–Lusztig theory*; [Soergel 1997](https://doi.org/10.1090/s1088-4165-97-00021-6), *Kazhdan-Lusztig polynomials and a combinatoric for tilting modules*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Sylvester Positive Inertia Index for Finite-Dimensional Real Bilinear Forms

`PaperLib.RepresentationTheory.GeometricKazhdanLusztig.SylvesterSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/SylvesterSignature.lean) · 15 public theorems · 3 definitions · 683 lines

Flags: 1 formalization caveat

This file establishes the basis-free Sylvester positive inertia index `posIndex` on finite-dimensional real vector spaces via the real spectral theorem, including orthogonal additivity, isotropic complement signature computation, and constancy along affine pencils.

**Public declarations** (extracted from source; the module docstring lists none)

`posIndex`, `restrictForm`, `restrictForm_apply`, `exists_spectral_split`, `posIndex_add_neg`, `posDef_of_posIndex_eq_finrank`, `posIndex_orth_decomp`, `posIndex_of_isotropic_posDef_comp`, `posIndex_const_of_nondegen_affine`, `exists_posDef_add_smul`

**Literature-linked results**

- *theorem, exact match* — Spectral orthogonal decomposition, orthogonal additivity p_+(B|_{W_1 ⊕ W_2}) = p_+(B|_{W_1}) + p_+(B|_{W_2}), hyperbolic isotropic signature formula, and constancy of p_+ along nondegenerate affine pencils. (4 declarations; Sylvester 1852; Horn & Johnson 1985; Bourbaki 2007)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Sylvester 1852](https://doi.org/10.1080/14786445208647087), *XIX. A demonstration of the theorem that every homogeneous quadratic polynomial is reducible by real orthogonal substitutions to the form of a sum of positive and negative squares*


