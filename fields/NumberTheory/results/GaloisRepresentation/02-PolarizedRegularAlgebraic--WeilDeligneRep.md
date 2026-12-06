# Galois Representation — PolarizedRegularAlgebraic – WeilDeligneRep

Area `PaperLib.NumberTheory.GaloisRepresentation` of DeepMind's PaperLib: 126 modules, 3,528 public theorems, 1,354 definitions. This file is part 2 of 2 (20 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PolarizedRegularAlgebraic/CharacterPeelingCarriers` | 60 | Matrix Trace, Character Peeling, and Biquadratic Covering Carriers |
| `PolarizedRegularAlgebraic/CompatibleSystemAssembly` | 25 | Weakly Compatible Galois Systems and Brauer–Nesbitt Semisimplification Uniqueness |
| `PolarizedRegularAlgebraic/FrobeniusTraceRationality` | 34 | Rationality of Frobenius Characteristic Polynomials and Traces over $\overline{\mathbb{Q}}$ |
| `PolarizedRegularAlgebraic/KottwitzTripleCarriers` | 64 | Kottwitz Triple, Orbital Integral, and Fixed-Point Factorization Carriers |
| `PolarizedRegularAlgebraic/KugaSatakeCarriers` | 51 | Bounded Hermitian Cochain Complexes and Kuga–Satake Casimir Carriers |
| `PolarizedRegularAlgebraic/NewtonTraceCarriers` | 39 | Artin–Lagrange Hecke Separation and Newton–Girard Trace Rigidity Carriers |
| `PolarizedRegularAlgebraic/PelCohomologyCarriers` | 17 | Discrete Automorphic Cohomology Bundles and Matsushima Decomposition Carriers |
| `PolarizedRegularAlgebraic/PelModuliCarriers` | 58 | PEL Unitary Moduli Algebraic Carriers |
| `PolarizedRegularAlgebraic/PelTangentCarriers` | 30 | PEL Hodge Tangent Spaces and Dual-Number Isotropic Flag Lift Carriers |
| `PolarizedRegularAlgebraic/PolarizedPairingCarriers` | 99 | Polarized Bilinear Pairings and Complex-Conjugation Oddness Carriers |
| `PolarizedRegularAlgebraic/SatakeCarriers` | 62 | Satake Multiset, Euler Polynomial, and Spherical Hecke Character Carriers |
| `PolarizedRegularAlgebraic/SimilitudeCore` | 139 | Conjugate-Self-Dual Representations, Character Twists, and Involution Norms |
| `PolarizedRegularAlgebraic/SolvableBaseChange` | 30 | Frobenius Power Laws and Finite-Extension Solvable Base-Change Patching |
| `PolarizedRegularAlgebraic/UnramifiedBaseCarriers` | 47 | Unramified Cyclic Base Change and Minuscule `GL_n` Satake Trace Carriers |
| `TateTwist` | 82 | Integer-Power Cyclotomic Characters, Tate Twists, and Elliptic and Rational Bridges |
| `TriangulineCrystabelline` | 14 | Trianguline and Crystabelline Local Galois Deformation Loci |
| `UnramifiedFrobenius` | 72 | Absolute Galois Primes, Arithmetic Frobenius Elements, and Unramified $\mathrm{GL}_2$ Invariants |
| `WeilDeligneRep/JordanMatrixPair` | 66 | Jordan Matrix Pairs, Frobenius Conventions, and Monodromy Step Weights |
| `WeilDeligneRep/WeilDeligneFactor` | 121 | Local Euler Factors, Steinberg Representations, and Conductors of Weil–Deligne Representations |
| `WeilDeligneRep/WeilDeligneModule` | 64 | Weil–Deligne Representations, Operations, and Deligne's Monodromy Weight Filtration |

### Matrix Trace, Character Peeling, and Biquadratic Covering Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.CharacterPeelingCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/CharacterPeelingCarriers.lean) · 60 public theorems · 5 definitions · 871 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`), this carrier module formalizes matrix traces (`matrixTraceFun`), reversed characteristic polynomial evaluations (`revCharPolyEval`), dense-locus trace/Euler rigidity, matrix character twisting (`twistMatrixRep`), and biquadratic Klein-$V_4$ quadratic base-change covering and sign pinning.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixTraceFun`, `matrixTraceFun_apply`, `matrixTraceFun_one`, `matrixTraceFun_trivial`, `matrixTraceFun_comp`, `matrixTraceFun_mul_comm`, `matrixTraceFun_conj`, `revCharPolyEval`, `revCharPolyEval_apply`, `revCharPolyEval_zero`, `revCharPolyEval_one_elem`, `revCharPolyEval_trivial`, `revCharPolyEval_comp`, `revCharPolyEval_eq_eval_charpolyRev`, `revCharPolyEval_conj`, `conjMatrixRep`, `conjMatrixRep_apply`, `matrixTraceFun_conjMatrixRep`, `revCharPolyEval_conjMatrixRep`, `continuous_matrixTraceFun`, `continuous_matrixTraceFun_of_continuous`, `continuous_revCharPolyEval`, `continuous_revCharPolyEval_of_continuous`, `matrixTraceFun_eq_of_eqOn_dense`, `revCharPolyEval_eq_of_eqOn_dense`, `charpolyRev_eq_of_matrixTraceFun_eqOn_dense`, `revCharPolyEval_eq_of_matrixTraceFun_eqOn_dense`, `twistMatrixRep`, `coe_twistMatrixRep`, `twistMatrixRep_one`, `twistMatrixRep_mul`, `twistMatrixRep_inv_self`, `twistMatrixRep_self_inv`, `twistMatrixRep_comp`, `conjMatrixRep_twistMatrixRep`, `matrixTraceFun_twistMatrixRep`, `inv_mul_matrixTraceFun_twistMatrixRep`, `revCharPolyEval_twistMatrixRep`, `revCharPolyEval_twistMatrixRep_inv_mul`, `det_twistMatrixRep` …

**Sources**: [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Weakly Compatible Galois Systems and Brauer–Nesbitt Semisimplification Uniqueness

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.CompatibleSystemAssembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/CompatibleSystemAssembly.lean) · 25 public theorems · 12 definitions · 1,176 lines

Under standard Lean axioms, this module develops the purely representation-theoretic assembly of weakly compatible $\ell$-adic Galois systems (`PaperLib.GaloisRep.IsWeaklyCompatibleSystem`) and profinite Chebotarev–Brauer–Nesbitt semisimplification and $\mathrm{GL}_n$-conjugacy uniqueness for families of Galois representations sharing a finite bad-place set $S_0$ and an $i_\infty$-rational Satake system $\alpha$, cleanly separated from any automorphic input:

1. **Profinite arithmetic Frobenius existence and Chebotarev density on $G_F$**: `PaperLib.GaloisRep.exists_prime_and_isArithFrobAt_algebraicClosure`, `PaperLib.GaloisRep.arithFrobSelector`, `PaperLib.GaloisRep.arithFrobSet`, `PaperLib.GaloisRep.dense_arithFrobSet_compl`, and `PaperLib.GaloisRep.finite_places_above_natPrime` lift finite-extension Frobenius elements via Krull compactness to prove unconditionally that arithmetic Frobenius elements outside any finite place set are dense in `Field.absoluteGaloisGroup F`.
2. **Choice-free and Serre weakly compatible Galois systems from shared Satake data**: `PaperLib.GaloisRep.PadicPrimeIndex`, `PaperLib.GaloisRep.IsWeaklyCompatibleSystem`, `PaperLib.GaloisRep.IsWeaklyCompatibleSystem.toRepresentationIsWeaklyCompatibleSystem`, `PaperLib.GaloisRep.HasUnramifiedSatakeFrobenius`, `PaperLib.GaloisRep.HasPolarizedSatakeFrobenius`, `PaperLib.GaloisRep.isWeaklyCompatibleSystem_of_unramifiedSatakeFrobenius`, and `PaperLib.GaloisRep.isWeaklyCompatibleSystem_of_polarizedSatakeFrobenius`.
3. **Brauer–Nesbitt semisimplification and $\mathrm{GL}_n(\overline{\mathbb{Q}}_\ell)$ conjugacy uniqueness**: `PaperLib.GaloisRep.IsSemisimplificationOf`, `PaperLib.GaloisRep.trace_eq_everywhere_of_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.semisimplification_equiv_of_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.semisimplification_equiv_of_polarizedSatakeFrobenius`, `PaperLib.GaloisRep.exists_conj_gl_of_semisimple_unramifiedSatakeFrobenius`, and `PaperLib.GaloisRep.exists_conj_gl_of_semisimple_polarizedSatakeFrobenius`, together with rank-one non-vacuity and unipotent semisimplification sharpness witnesses.

**Main declarations**

- `PaperLib.GaloisRep.exists_prime_and_isArithFrobAt_algebraicClosure`, `PaperLib.GaloisRep.arithFrobSelector`, `PaperLib.GaloisRep.arithFrobSet`, `PaperLib.GaloisRep.dense_arithFrobSet_compl`, `PaperLib.GaloisRep.finite_places_above_natPrime`.
- `PaperLib.GaloisRep.PadicPrimeIndex`, `PaperLib.GaloisRep.PadicPrimeIndex.CoeffField`, `PaperLib.GaloisRep.PadicPrimeIndex.ofPrime`, `PaperLib.GaloisRep.badPlaceSet`, `PaperLib.GaloisRep.IsWeaklyCompatibleSystem`, `PaperLib.GaloisRep.IsWeaklyCompatibleSystem.toRepresentationIsWeaklyCompatibleSystem`, `PaperLib.GaloisRep.HasUnramifiedSatakeFrobenius`, `PaperLib.GaloisRep.HasPolarizedSatakeFrobenius`, `PaperLib.GaloisRep.isWeaklyCompatibleSystem_of_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.isWeaklyCompatibleSystem_of_polarizedSatakeFrobenius`.
- `PaperLib.GaloisRep.nonempty_equiv_glRepresentation_iff_exists_conj_gl`, `PaperLib.GaloisRep.IsSemisimplificationOf`, `PaperLib.GaloisRep.trace_eq_everywhere_of_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.semisimplification_equiv_of_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.semisimplification_equiv_of_polarizedSatakeFrobenius`, `PaperLib.GaloisRep.exists_conj_gl_of_semisimple_unramifiedSatakeFrobenius`, `PaperLib.GaloisRep.exists_conj_gl_of_semisimple_polarizedSatakeFrobenius`, `PaperLib.GaloisRep.isWeaklyCompatibleSystem_trivial_one`, `PaperLib.GaloisRep.exists_unipotent_semisimplification_not_conj`.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*; [Caraiani 2012](https://doi.org/10.1215/00127094-1723706), *Local-global compatibility and the action of monodromy on nearby cycles*; [Chenevier & Harris 2013](https://doi.org/10.4310/cjm.2013.v1.n1.a2), *Construction of automorphic Galois representations, II*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Rationality of Frobenius Characteristic Polynomials and Traces over $\overline{\mathbb{Q}}$

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.FrobeniusTraceRationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/FrobeniusTraceRationality.lean) · 34 public theorems · 6 definitions · 632 lines

Under standard Lean axioms, this module develops the textbook rationality bridge from complex unramified Satake polynomials whose coefficients lie in the image of an embedding $i_\infty : \overline{\mathbb{Q}} \hookrightarrow \mathbb{C}$ to $\ell$-adic Frobenius reversed characteristic polynomials and traces across arbitrary rational primes $\ell$ and embeddings $j : \overline{\mathbb{Q}} \hookrightarrow \overline{\mathbb{Q}}_\ell$:

1. **Matrix-to-module representation invariants**: `PaperLib.GaloisRep.glRepresentation` attaches the canonical $k$-linear representation on $k^n$ to $\rho : G \to \mathrm{GL}_n(k)$ and identifies its module trace, character, characteristic polynomial, reversed characteristic polynomial, and conjugacy-class Euler invariants with the corresponding matrix invariants.
2. **Canonical $\overline{\mathbb{Q}}$-pullback of $i_\infty$-rational polynomials and Satake parameters**: `PaperLib.GaloisRep.rangeRingEquiv`, `PaperLib.GaloisRep.algebraicClosurePullback`, `PaperLib.GaloisRep.algebraicClosurePolyPullback`, `PaperLib.GaloisRep.satakeRationalPoly`, and `PaperLib.GaloisRep.satakeRationalTrace` construct total, proof-independent pullbacks depending solely on $(i_\infty, \beta)$ and prove equivalence between lifting along `i_inf`, coefficientwise membership in `i_inf.range`, and lifting to `i_inf.range[X]`.
3. **$(\ell, j)$-independence of $\ell$-adic Frobenius traces and non-vacuity witnesses**: `PaperLib.GaloisRep.padic_frobenius_trace_eq_map_satakeRationalTrace`, `PaperLib.GaloisRep.padic_frobenius_trace_eq_of_subringPoly`, `PaperLib.GaloisRep.existsUnique_rationalFrobeniusTrace_of_satake`, and `PaperLib.GaloisRep.arithFrob_trace_eq_map_satakeRationalTrace` prove that whenever the reversed characteristic polynomial of $\rho(\mathrm{Frob}_v) \in \mathrm{GL}_n(\overline{\mathbb{Q}}_\ell)$ matches the $j$-pushforward of the $\overline{\mathbb{Q}}$-pullback of `AutomorphicForm.unramifiedSatakeInvPoly β`, the matrix trace `Matrix.trace (ρ frob_v : Matrix (Fin n) (Fin n) (PadicAlgCl ℓ))` equals `j (satakeRationalTrace i_inf β)` for `satakeRationalTrace i_inf β ∈ AlgebraicClosure ℚ` depending only on $(i_\infty, \beta)$ and completely independent of $(\ell, j)$, accompanied by diagonal non-vacuity and rank-one necessity witnesses.

**Main declarations**

- `PaperLib.GaloisRep.glRepresentation`, `PaperLib.GaloisRep.projectiveCharpolyRev_glRepresentation`, `PaperLib.GaloisRep.charpoly_glRepresentation`, `PaperLib.GaloisRep.trace_glRepresentation`, `PaperLib.GaloisRep.character_glRepresentation`.
- `PaperLib.GaloisRep.rangeRingEquiv`, `PaperLib.GaloisRep.algebraicClosurePullback`, `PaperLib.GaloisRep.algebraicClosurePolyPullback`, `PaperLib.GaloisRep.satakeRationalPoly`, `PaperLib.GaloisRep.satakeRationalTrace`, `PaperLib.GaloisRep.exists_subringPoly_iff_exists_map_eq`, `PaperLib.GaloisRep.map_symm_subringPoly_eq_algebraicClosurePolyPullback`.
- `PaperLib.GaloisRep.trace_eq_map_satakeRationalTrace_of_charpolyRev`, `PaperLib.GaloisRep.padic_frobenius_trace_eq_map_satakeRationalTrace`, `PaperLib.GaloisRep.padic_frobenius_trace_eq_of_subringPoly`, `PaperLib.GaloisRep.existsUnique_rationalFrobeniusTrace_of_satake`, `PaperLib.GaloisRep.arithFrob_trace_eq_map_satakeRationalTrace`, `PaperLib.GaloisRep.exists_diagonal_padic_frobenius_trace`, `PaperLib.GaloisRep.unramifiedSatakeInvPoly_singleton_lifts_iff`.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Harris & Taylor 2001](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties. (AM-151)*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Chenevier & Harris 2013](https://doi.org/10.4310/cjm.2013.v1.n1.a2), *Construction of automorphic Galois representations, II*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*; [Caraiani 2012](https://doi.org/10.1215/00127094-1723706), *Local-global compatibility and the action of monodromy on nearby cycles*; [Fontaine 1982](https://doi.org/10.2307/2007012), *Sur certains types de représentations p-adiques du groupe de Galois d'un corps local; construction d'un anneau de Barsotti-Tate*


### Kottwitz Triple, Orbital Integral, and Fixed-Point Factorization Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.KottwitzTripleCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/KottwitzTripleCarriers.lean) · 64 public theorems · 48 definitions · 1,248 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`), this module provides discrete coset orbital integrals, `σ`-twisted orbital integrals, Kottwitz volume factors, single-isogeny-class fixed-point factorization, iterated Frobenius twisted norms, pre-Kottwitz and Kottwitz triples, and connected dual-center vanishing.

**Public declarations** (extracted from source; the module docstring lists none)

`centralizerSubgroup`, `centralizerSubgroup_def`, `mem_centralizerSubgroup_iff`, `inv_mul_conj_of_mem_centralizer`, `OrbitalCoset`, `mk`, `mk_def`, `mk_surjective`, `mk_eq_mk_iff`, `mk_centralizer_mul`, `TwistedCoset`, `orbitalIntegrand`, `orbitalIntegrand_mk`, `sigmaConj_mul_right_of_mem_sigmaCentralizer`, `twistedIntegrand`, `twistedIntegrand_mk`, `sigmaCentralizer_id_eq_centralizer`, `orbitalToTwistedIdEquiv`, `orbitalToTwistedIdEquiv_mk`, `orbitalIntegral`, `orbitalIntegral_def`, `fullOrbitalIntegral`, `fullOrbitalIntegral_def`, `twistedOrbitalIntegral`, `twistedOrbitalIntegral_def`, `fullTwistedOrbitalIntegral`, `fullTwistedOrbitalIntegral_def`, `orbitalIntegral_zero`, `orbitalIntegral_add`, `twistedOrbitalIntegral_zero`, `twistedOrbitalIntegral_add`, `map_orbitalIntegral`, `map_twistedOrbitalIntegral`, `fullTwistedOrbitalIntegral_id`, `IsBiInvariant`, `indicatorFn`, `indicatorFn_apply`, `isBiInvariant_indicatorFn`, `centralizerConjEquiv`, `coe_centralizerConjEquiv` …

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*; [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*


### Bounded Hermitian Cochain Complexes and Kuga–Satake Casimir Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.KugaSatakeCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/KugaSatakeCarriers.lean) · 51 public theorems · 18 definitions · 715 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this pure-Mathlib carrier module formalizes finite-dimensional Hermitian cochain complexes, discrete Hodge Laplacians, Kuga–Satake Casimir identities, Borel–Wallach vanishing, and Euler–Poincaré invariance.

**Public declarations** (extracted from source; the module docstring lists none)

`prevSpace`, `HermitianCochainComplex`, `d_apply_d`, `prevDiff`, `prevDiff_zero`, `prevDiff_succ`, `d_comp_prevDiff`, `d_prevDiff_apply`, `codiff`, `codiff_zero`, `codiff_succ`, `codiff_comp_codiff`, `upLaplacian`, `upLaplacian_def`, `downLaplacian`, `downLaplacian_def`, `hodgeLaplacian`, `hodgeLaplacian_def`, `hodgeLaplacian_congr`, `downLaplacian_zero`, `hodgeLaplacian_succ`, `codiff_comp_d_add_prevDiff_comp_codiff`, `harmonicSubspace`, `cocycleSubspace`, `coboundarySubspace`, `coboundarySubspace_zero`, `coboundarySubspace_succ`, `coboundary_le_cocycle`, `cohomology`, `inner_hodgeLaplacian_left`, `adjoint_hodgeLaplacian`, `inner_hodgeLaplacian_self`, `re_inner_hodgeLaplacian_self`, `re_inner_hodgeLaplacian_self_nonneg`, `mem_harmonicSubspace_iff`, `harmonic_le_cocycle`, `orthogonal_coboundarySubspace`, `harmonic_eq_cocycle_inf_orthogonal_coboundary`, `disjoint_harmonic_coboundary`, `harmonic_sup_coboundary_eq_cocycle` …

**Sources**: [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*


### Artin–Lagrange Hecke Separation and Newton–Girard Trace Rigidity Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.NewtonTraceCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/NewtonTraceCarriers.lean) · 39 public theorems · 12 definitions · 967 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`), this pure-Mathlib module formalizes separating Hecke idempotent families, Newton–Girard power-sum identities for inverse characteristic polynomials, endomorphism power-trace multiplicity extraction, and Satake multiset rigidity in characteristic zero.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSeparatingHeckeFamily`, `isSeparatingHeckeFamily_iff`, `IsSeparatingHeckeFamily.apply_self`, `IsSeparatingHeckeFamily.apply_of_ne`, `not_exists_isSeparatingHeckeFamily_of_not_injective`, `heckePairFactor`, `map_heckePairFactor_left`, `map_heckePairFactor_right`, `exists_separating_hecke_idempotents`, `spectralLinearForm`, `spectralLinearForm_apply`, `spectralLinearForm_apply_separating`, `isotypic_family_eq_of_forall_hecke_trace_eq`, `invCharPoly`, `invCharPoly_zero`, `invCharPoly_succ`, `monicCharPoly`, `elemSymm`, `elemSymm_of_gt`, `elemSymm_eq_multiset_esymm`, `powerSum`, `powerSum_zero`, `powerSum_one`, `powerSum_eq_multiset_sum`, `truncatedPowerSeries`, `coeff_truncatedPowerSeries`, `coeff_invCharPoly`, `monicCharPoly_eq_multiset_prod`, `coeff_monicCharPoly`, `reverse_monicCharPoly`, `invCharPoly_eq_iff_monicCharPoly_eq`, `neg_derivative_invCharPoly`, `invCharPoly_mul_truncatedPowerSeries_eq`, `newton_girard_invCharPoly`, `invCharPoly_eq_of_powerSum_eq`, `monicCharPoly_eq_of_powerSum_eq`, `multiset_eq_of_powerSum_eq`, `endCharPolyRev`, `endCharPolyRev_eq_matrix_charpolyRev`, `splits_and_roots_charpoly_pow` …

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*; [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*


### Discrete Automorphic Cohomology Bundles and Matsushima Decomposition Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.PelCohomologyCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/PelCohomologyCarriers.lean) · 17 public theorems · 35 definitions · 1,092 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `KugaSatakeCarriers`, this module formalizes discrete automorphic cohomology bundles, Hecke-equivariant Matsushima decomposition, Euler–Poincaré Hecke traces, and concrete two-component spectral realizations.

**Public declarations** (extracted from source; the module docstring lists none)

`AutomorphicCohomologyBundle`, `cohFinset`, `cohSpec`, `mem_cohFinset_iff`, `isotypicCochain`, `isotypicPrevCochain`, `totalCochain`, `totalPrevCochain`, `isotypicDiff`, `isotypicPrevDiff`, `totalDiff`, `totalPrevDiff`, `totalDiff_comp_totalDiff`, `totalDiff_comp_totalPrevDiff`, `totalCocycleSubspace`, `totalCoboundarySubspace`, `totalCoboundary_le_totalCocycle`, `totalCohomology`, `heckeEnd`, `totalCochainHeckeMap`, `totalPrevCochainHeckeMap`, `totalDiff_comp_heckeMap`, `totalPrevDiff_comp_heckeMap`, `totalCohomologyHeckeMap`, `cohTargetComp`, `cohSpecTarget`, `cohSpecHeckeMap`, `cohIsoCompEquiv`, `cochainProjCohTarget`, `cohTargetLiftCochain`, `cochainProjCohTarget_totalPrevDiff`, `totalDiff_cohTargetLiftCochain`, `proj_lift_id`, `sub_lift_proj_mem_coboundary`, `matsushimaCohomologyEquiv`, `matsushimaCohomologyEquiv_hecke_equivariant`, `matsushimaCohomologyEquiv_conj_hecke`, `matsushimaCochainEquiv`, `trace_totalCohomologyHeckeMap`, `eulerPoincareHeckeTrace` …

**Sources**: [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*


### PEL Unitary Moduli Algebraic Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.PelModuliCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/PelModuliCarriers.lean) · 58 public theorems · 26 definitions · 1,053 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this self-contained Layer-0 carrier module packages the pure-Mathlib algebraic foundations of simple unitary PEL (polarization, endomorphism, and level) Shimura data following Kottwitz (1992, §§1–2, 5), Harris and Taylor (2001, §§I.1, III.1, III.4), Minkowski (1887), and Serre (1960):

1. **Involutive division algebras and rank-`1` cusp vanishing**: left-regular traces, star-adjoint `B`-sesquilinear pairings `BSesquilinearForm`, skew-Hermitian symmetry `IsSkewHermitian`, isotropic submodules `IsIsotropicSubmodule`, proper isotropic carriers `ProperIsotropicBSubspace`, rank-`1` division-ring cusp vanishing `isEmpty_properIsotropicBSubspace_of_finrank_one` and `isotropic_eq_bot_of_divisionRing_finrank_one`, and the Gaussian rational skew pairing `gaussSkewPairing` on `GaussRat = ℚ[i]`.
2. **Unitary signatures and Kottwitz determinant condition**: fixed-point-free conjugation involutions `IsConjInvolution`, CM half-systems `IsCMHalfSystem`, unitary signatures `UnitarySignature`, simple Kottwitz–Harris–Taylor signatures `simpleKhtSignature`, Kottwitz characteristic polynomials `kottwitzCharPoly`, reflex stabilizers `reflexStabilizer`, the quadratic `n ≠ 2` trivial-stabilizer theorem `reflexStabilizer_quadSimpleSignature_eq_bot`, the module-level condition `HasKottwitzCharPoly`, and universal realization `hasKottwitzCharPoly_modelAction`.
3. **Minkowski–Serre principal congruence torsion-freeness**: level-`N` reduction homomorphisms `modLevelHom`, principal congruence subgroups `principalCongruenceSubgroup`, torsion-freeness `IsTorsionFreeSubgroup`, binomial valuation descent, and the unconditional theorem `isTorsionFreeSubgroup_principalCongruenceSubgroup` for `N ≥ 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`leftRegularTrace`, `leftRegularTrace_apply`, `leftRegularTrace_mul_comm`, `BSesquilinearForm`, `toBilin_apply`, `mk_apply`, `smul_left_star`, `map_zero_left`, `zero_apply`, `ne_zero_iff`, `IsSkewHermitian`, `IsIsotropicSubmodule`, `isIsotropicSubmodule_bot`, `ProperIsotropicBSubspace`, `rankOneTracePairing`, `rankOneTracePairing_apply`, `rankOneTracePairing_isSkewHermitian_of_skewAdjoint`, `eq_bot_or_eq_top_of_finrank_one`, `isEmpty_properIsotropicBSubspace_of_finrank_one`, `isEmpty_properIsotropicBSubspace_self`, `isotropic_eq_bot_of_divisionRing_finrank_one`, `leftRegularTrace_quadraticAlgebra_zero`, `GaussRat`, `not_isSquare_neg_one_rat`, `leftRegularTrace_gaussRat`, `star_smul_gaussRat`, `gaussSkewPairing`, `gaussSkewPairing_isSkewHermitian`, `gaussSkewPairing_ne_zero`, `IsConjInvolution`, `isConjInvolution_iff`, `IsConjInvolution.apply_apply`, `IsConjInvolution.ne_self`, `IsCMHalfSystem`, `isCMHalfSystem_iff`, `UnitarySignature`, `simpleKhtSignature`, `simpleKhtSignature_pMult_distinguished`, `simpleKhtSignature_pMult_conj_distinguished`, `simpleKhtSignature_pMult_of_mem_cmType` …

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*; [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*


### PEL Hodge Tangent Spaces and Dual-Number Isotropic Flag Lift Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.PelTangentCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/PelTangentCarriers.lean) · 30 public theorems · 32 definitions · 724 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this pure-Mathlib carrier module packages Grothendieck–Messing conjugate-paired PEL tangent spaces (`SimplePelTangent`, `PelPairTangent`, `finrank_simplePelTangent`) and dual-number isotropic flag lifts (`IsotropicFlagLift`, `dualNumberLiftEquivPelPairTangent`, `picardDualNumberLift`).

**Public declarations** (extracted from source; the module docstring lists none)

`stdDotPairing`, `stdDotPairing_apply`, `stdDotPairingModLeft`, `stdDotPairingModRight`, `stdDotPairingModLeft_apply`, `stdDotPairingModRight_apply`, `filPosSubmodule`, `filPos`, `filNegSubmodule`, `filNeg`, `inclPosMod`, `inclNegMod`, `inclPosMod_castAdd`, `inclPosMod_natAdd`, `inclNegMod_castAdd`, `inclNegMod_natAdd`, `eq_inclPosMod_add_inclNegMod`, `stdDotPairingModLeft_filPos_filNeg_eq_zero`, `stdDotPairingModRight_filPos_filNeg_eq_zero`, `stdDotPairing_eq_zero_of_mem_filPos_filNeg`, `filPosEquivPi`, `filPosEquivPi_apply`, `filPosEquivPi_symm_coe`, `quotFilPosEquivPi`, `quotFilPosEquivPi_mk`, `quotFilPosEquivPi_symm`, `quotFilNegEquivPi`, `quotFilNegEquivPi_mk`, `quotFilNegEquivPi_symm`, `quotPairingPosMod`, `quotPairingNegMod`, `quotPairingNegMod_mk`, `quotPairingNegMod_eq_sum_coords`, `pelModuleTangentSubmodule`, `PelModuleTangent`, `PelPairTangent`, `dualNegOfPosMod`, `filPos_eq_sum_basis`, `isotropy_dualNegOfPosMod`, `eq_dualNegOfPosMod_of_isotropy` …

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*; [Harris & Taylor 2001](https://zbmath.org/1036.11027), *The Geometry and Cohomology of Some Simple Shimura Varieties*


### Polarized Bilinear Pairings and Complex-Conjugation Oddness Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.PolarizedPairingCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/PolarizedPairingCarriers.lean) · 99 public theorems · 36 definitions · 1,379 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`) and pure Mathlib imports, this carrier module formalizes nondegenerate `τ`-polarized bilinear pairings (`PolarizedBilinForm`), signed polarization (`IsSignedPolarized`), the duality bijection between pairings and `ρ^c ≃ ρ^∨ ⊗ μ`, Taylor's complex-conjugation oddness mechanism (`plusEigenspace`, `minusEigenspace`), and the rank-2 dihedral symplectic realization.

**Public declarations** (extracted from source; the module docstring lists none)

`conjAction`, `conjAction_def`, `conjAction_apply`, `conjAction_apply_apply`, `conjAction_id`, `conjAction_comp`, `charScaledDual`, `charScaledDual_apply`, `charScaledDual_apply_apply`, `charScaledDual_one`, `charScaledDual_mul_apply`, `det_dual_mul_det`, `det_charScaledDual_mul_det`, `trace_charScaledDual`, `PolarizedBilinForm`, `ext`, `form_apply_conj_right`, `form_apply_left`, `smulUnits`, `smulUnits_form_apply`, `nondegenerate`, `separatingRight`, `toDualLeft`, `toDualLeft_apply`, `toDualRight`, `toDualRight_apply`, `flipOfInvolution`, `flipOfInvolution_form_apply`, `IsSignedPolarized`, `isSignedPolarized_def`, `smulUnits`, `cSq_injective`, `form_cSq_cSq`, `sign_sq_eq_one_of_id`, `eq_one_or_eq_neg_one_of_id`, `isSymm_of_id_one`, `isAlt_of_id_neg_one`, `PolarizedBilinForm.toPolarizedEquiv`, `PolarizedBilinForm.toPolarizedEquiv_apply`, `PolarizedBilinForm.toPolarizedEquiv_toLinearEquiv` …

**Sources**: [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Satake Multiset, Euler Polynomial, and Spherical Hecke Character Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.SatakeCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/SatakeCarriers.lean) · 62 public theorems · 12 definitions · 945 lines

Pure-Mathlib carriers and rigidity theorems for unramified Satake parameters of $\mathrm{GL}_n$ and quasi-split unitary groups $\mathrm{U}(n)$ over commutative rings and integral domains, together with Vieta reciprocal identities, hyperoctahedral $W_{B_m}$-orbit rigidity at inert places, conjugate-self-dual image characterizations at split places, and unramified spherical Hecke characters on free commutative Hecke monoids.

**Main definitions**

- `satakeMultiset`, `heckeEigenvalue`, `satakeCharPoly`, `satakeEulerPoly`: unordered Satake multisets in $L^\times$, elementary symmetric Hecke eigenvalues, monic characteristic polynomials $\prod_{u \in M} (X - u)$, and reciprocal inverse $L$-polynomials $\prod_{u \in M} (1 - u X)$.
- `HyperoctahedralEquiv`, `inertSatakeMultiset`, `splitSatakePair`: hyperoctahedral $W_{B_m}$ orbit equivalence, inert $\mathrm{U}(n)$ base-change multisets, and split $\mathrm{U}(n)$ conjugate-self-dual pairs $(M(\gamma), M(\gamma^{-1}))$.
- `SphericalHeckeMonoid`, `heckeGen`, `satakeHeckeChar`: free commutative monoid on $n + 1$ elementary spherical Hecke generators and the local unramified Hecke character attached to a Satake multiset.

**Main results**

- `coeff_satakeEulerPoly`, `coeff_satakeCharPoly`, `satakeEulerPoly_eq_iff_satakeCharPoly_eq`: Vieta coefficient formulas and degree-preserving reciprocal equivalence over nontrivial commutative rings.
- `satakeCharPoly_inj`, `satakeEulerPoly_inj`, `satakeMultiset_eq_iff_perm`, `heckeEigenvalues_eq_iff_perm`: multiset and symmetric-group orbit rigidity over integral domains.
- `inertSatakeMultiset_eq_iff`, `satakeEulerPoly_inertSatakeMultiset_eq_iff`, `splitSatakePair_eq_iff_perm`, `satakeEulerPoly_splitSatakePair_eq_iff_perm`, `range_splitSatakePair`: inert hyperoctahedral and split conjugate-self-dual base-change rigidity.
- `satakeEulerPoly_eq_of_satakeHeckeChar_eq`, `satakeHeckeChar_eq_iff`: separation of Satake multisets of cardinality at most $n$ by `satakeHeckeChar`.

**Sources**: [Clozel 1990](https://zbmath.org/?q=an:0705.11029), *Motifs et formes automorphes: applications du principe de fonctorialité*; [Labesse 2011](https://zbmath.org/?q=an:1255.11027), *Changement de base CM et séries discrètes*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Conjugate-Self-Dual Representations, Character Twists, and Involution Norms

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.SimilitudeCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/SimilitudeCore.lean) · 139 public theorems · 32 definitions · 1,332 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`) and pure Mathlib imports, this carrier module formalizes outer conjugation `conjRep`, character twisting `charTwist`, conjugate-self-duality with multiplier `IsConjugateSelfDualWith`, regular/polarized Hodge–Tate weights (`IsRegularWeight`, `shiftWeight`, `IsPolarizedWeight`), and abelian involution norms and character ratios (`involutionNorm`, `charRatio`, `IsNormTrivialChar`).

**Public declarations** (extracted from source; the module docstring lists none)

`conjRep`, `conjRep_def`, `conjRep_apply`, `conjRep_apply_apply`, `conjRep_comp`, `conjRep_id`, `conjRep_trivial`, `conjRep_conjRep_of_involutive`, `conjRep_mulEquiv_conjRep_of_involutive`, `conjRep_symm_conjRep`, `conjRep_conjRep_symm`, `conjRepIntertwiningMap`, `toLinearMap_conjRepIntertwiningMap`, `conjRepIntertwiningMap_apply`, `conjRepEquiv`, `conjRepEquiv_apply`, `toLinearEquiv_conjRepEquiv`, `conjRepEquiv_symm`, `conjRepEquiv_trans`, `conjRep_prod`, `conjRep_linHom`, `conjRep_dual`, `conjRepDualEquiv`, `conjRepDualEquiv_apply`, `charTwist`, `charTwist_apply`, `charTwist_apply_apply`, `charTwist_one`, `charTwist_mul`, `charTwist_charTwist`, `charTwist_inv_charTwist`, `charTwist_charTwist_inv`, `conjRep_charTwist`, `charTwist_prod`, `charTwistIntertwiningMap`, `charTwistEquiv`, `charTwistEquiv_apply`, `charTwistEquiv_symm`, `dualEquiv`, `dualEquiv_apply` …

**Sources**: [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Frobenius Power Laws and Finite-Extension Solvable Base-Change Patching

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.SolvableBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/SolvableBaseChange.lean) · 30 public theorems · 4 definitions · 956 lines

Under standard Lean axioms, this module develops the purely representation-theoretic and polynomial-algebraic foundations for restricting and patching $\ell$-adic Galois representations along finite Galois extensions $E' / E$ (Arthur–Clozel 1989; Clozel–Harris–Taylor 2008; Chenevier–Harris 2013), cleanly separated from automorphic input:

1. **Frobenius power law**: `PaperLib.GaloisRep.charpolyRev_pow_of_charpolyRev_eq_prod`, `PaperLib.GaloisRep.trace_pow_of_charpolyRev_eq_prod`, and `PaperLib.GaloisRep.padic_frobenius_pow_charpolyRev_and_trace_of_satake`.
2. **Finite Galois restriction and conjugate self-intertwining**: `PaperLib.GaloisRep.galoisFixingSubgroup`, `PaperLib.GaloisRep.conjSubgroupRep`, and `PaperLib.GaloisRep.padic_galois_conj_intertwining`.
3. **Chebotarev trace and Brauer–Nesbitt semisimplification uniqueness on $H$**: `PaperLib.GaloisRep.dense_fixingSubgroup_arithFrobSet`, `PaperLib.GaloisRep.trace_eq_on_fixingSubgroup_of_inter_arithFrobSet`, `PaperLib.GaloisRep.semisimplification_equiv_on_fixingSubgroup_of_inter_arithFrobSet`, and `PaperLib.GaloisRep.exists_conj_gl_on_fixingSubgroup_of_semisimple`.
4. **Concrete sharpness realizations**: `PaperLib.GaloisRep.exists_frob_square_rank_two_shear_sharpness` and `PaperLib.GaloisRep.exists_dihedral_sign_restriction_sharpness`.

**Public declarations** (extracted from source; the module docstring lists none)

`charpolyRev_comp`, `charpolyRev_one`, `comp_X_pow_injective`, `exists_list_prod_one_sub_C_mul_X_eq_one_sub_X_pow`, `charpolyRev_pow_of_charpolyRev_eq_prod`, `trace_pow_of_charpolyRev_eq_prod`, `projectiveCharpolyRev_pow_glRepresentation`, `trace_pow_glRepresentation`, `forall_mem_range_of_unramifiedSatakeInvPoly_lifts`, `exists_map_eq_unramifiedSatakeInvPoly_pow`, `satakeRationalPoly_pow_eq`, `satakeRationalTrace_pow_eq`, `padic_frobenius_pow_charpolyRev_and_trace_of_satake`, `restrictSubgroup`, `restrictSubgroup_apply`, `normalConjAut`, `normalConjAut_apply_coe`, `conjSubgroupRep`, `conjSubgroupRep_apply`, `apply_conj_eq_mul_inv_of_normal`, `conjSubgroupRep_restrict_intertwined`, `nonempty_equiv_conjSubgroupRep_restrict`, `galoisFixingSubgroup`, `isOpen_fixingSubgroup_finiteGalois`, `padic_galois_conj_intertwining`, `dense_preimage_subtype_of_isOpen`, `dense_fixingSubgroup_arithFrobSet`, `trace_eq_on_fixingSubgroup_of_subgroupReps`, `semisimplification_equiv_on_fixingSubgroup_of_subgroupReps`, `trace_eq_on_fixingSubgroup_of_inter_arithFrobSet`, `semisimplification_equiv_on_fixingSubgroup_of_inter_arithFrobSet`, `exists_conj_gl_on_fixingSubgroup_of_semisimple`, `exists_frob_square_rank_two_shear_sharpness`, `exists_dihedral_sign_restriction_sharpness`

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Chenevier & Harris 2013](https://doi.org/10.4310/cjm.2013.v1.n1.a2), *Construction of automorphic Galois representations, II*; [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*


### Unramified Cyclic Base Change and Minuscule `GL_n` Satake Trace Carriers

`PaperLib.NumberTheory.GaloisRepresentation.PolarizedRegularAlgebraic.UnramifiedBaseCarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/PolarizedRegularAlgebraic/UnramifiedBaseCarriers.lean) · 47 public theorems · 17 definitions · 710 lines

Under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`), this module provides coweight power base-change homomorphisms, Weyl-invariant spherical base change, Kottwitz minuscule Satake evaluation, split-CM contragredient matching, and Picard `GL_3` base-change trace evaluations.

**Public declarations** (extracted from source; the module docstring lists none)

`powMonoidHom`, `powMonoidHom_apply`, `powMonoidHom_one`, `powMonoidHom_mul`, `coweightBaseChangeAlgHom`, `coweightBaseChangeAlgHom_def`, `coweightBaseChangeAlgHom_single`, `coweightBaseChangeAlgHom_one`, `coweightBaseChangeAlgHom_mul`, `domCongr_coweightBaseChangeAlgHom`, `coweightBaseChangeAlgHom_mem_wInvariantSubalgebra`, `unramifiedBaseChangeHom`, `coe_unramifiedBaseChangeHom_apply`, `unramifiedBaseChangeHom_one`, `unramifiedBaseChangeHom_mul`, `sphericalBaseChangeHom`, `sphericalBaseChangeHom_apply`, `wOrbitChar_pow`, `satakeParameterPow`, `satakeParameterPow_mk`, `wOrbitAlgHom_unramifiedBaseChangeHom`, `wOrbitAlgHom_unramifiedBaseChangeHom_apply`, `kottwitzMinusculeSatake`, `kottwitzMinusculeSatake_def`, `baseChangeKottwitzMinuscule`, `baseChangeKottwitzMinuscule_def`, `sphericalKottwitzTestElem`, `sphericalBaseChangeKottwitzElem`, `sphericalBaseChangeKottwitzElem_eq_symm`, `wOrbitAlgHom_orbitSum`, `wOrbitAlgHom_kottwitzMinusculeSatake`, `wOrbitAlgHom_baseChangeKottwitzMinuscule`, `sphericalSatakeCharHom_baseChangeKottwitzElem`, `perm_smul_pi_apply`, `coordCoweight`, `coordCoweight_def`, `coordCoweight_apply`, `stdMinusculeCoweight`, `dualMinusculeCoweight`, `perm_smul_coordCoweight` …

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on some Shimura varieties over finite fields*; [Clozel 1990](https://zbmath.org/?q=an:0705.11029), *Motifs et formes automorphes: applications du principe de fonctorialité*


### Integer-Power Cyclotomic Characters, Tate Twists, and Elliptic and Rational Bridges

`PaperLib.NumberTheory.GaloisRepresentation.TateTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/TateTwist.lean) · 82 public theorems · 14 definitions · 976 lines

This module develops integer-power $A$-valued $p$-adic cyclotomic characters and $n$-th Tate twists ($n \in \mathbb{Z}$) of linear and jointly continuous representations of the absolute Galois group $G_K = \mathrm{Gal}(\overline{K} / K)$ over an arbitrary commutative $\mathbb{Z}_p$-algebra $A$, building directly on Layer 2's `TauCeti.localCyclotomicCharacter`, `Representation.charTwist`, `TauCeti.ContinuousRep`, `TauCeti.GaloisLattice.IntegralModel`, and `TauCeti.det_tateModuleGaloisRepresentation`.

**Main declarations**

- `TauCeti.cyclotomicCharacterPow`, `TauCeti.continuousCyclotomicCharacterPow`: $n$-th $A$-valued $p$-adic cyclotomic characters $\chi_{p, K, A}^{(n)} : G_K \to A^\times$ ($n \in \mathbb{Z}$).
- `Representation.tateTwist`, `Representation.tateLine`, `TauCeti.ContinuousRep.tateTwist`: algebraic and jointly continuous $n$-th Tate twists $\rho(n)$ and Tate lines $A(n)$.
- `Representation.IntertwiningMap.tateTwistEquiv`, `Representation.Equiv.tateTwist`, `TauCeti.ContinuousRep.Iso.tateTwist`, `Representation.baseChange_tateTwist`, `Representation.tateTwist_comp_map`: additive twist laws, intertwining invariance, scalar extension, and field-embedding naturality.
- `Representation.trace_tateTwist_apply`, `Representation.det_tateTwist_apply`, `Representation.tateTwistTprodEquiv`, `Representation.tateTwistLinHomEquiv`, `Representation.tateTwistDualEquiv`, `Representation.subrepresentationTateTwistOrderIso`, `Representation.isIrreducible_tateTwist_iff`, `TauCeti.GaloisLattice.IntegralModel.tateTwistOrderIso`: trace, determinant, monoidal, contragredient, subrepresentation, irreducibility, and integral-model laws.
- `TauCeti.det_tateTwist_tateModuleGaloisRepresentation`, `TauCeti.det_dual_tateModuleGaloisRepresentation`, `TauCeti.localCyclotomicCharacter_eq_one_of_isAlgClosed`, `Representation.nonempty_equiv_tateLine_rat_padicInt_iff`, `Representation.nonempty_equiv_tateLine_rat_padic_iff`: elliptic Tate-module determinants, algebraically closed collapse, and exact separation over $\mathbb{Q}$.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Trianguline and Crystabelline Local Galois Deformation Loci

`PaperLib.NumberTheory.GaloisRepresentation.TriangulineCrystabelline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/TriangulineCrystabelline.lean) · 14 public theorems · 8 definitions · 1,043 lines

Working directly on canonical local Galois representations `rBar : Field.absoluteGaloisGroup ℚ_[p] →* Matrix.GeneralLinearGroup (Fin 2) k`, smooth inertial character pairs `ℤ_[p]ˣ →* ℂ_[p]ˣ`, and crystalline Frobenius matrices `Φ : Matrix.GeneralLinearGroup (Fin 2) ℂ_[p]`, this module formalizes residual generic reducibility, conductor levels, weakly admissible Frobenius triples, ultrametric Frobenius trace-to-eigenvalue identities, and stretched positive ghost-slope predicates with explicit Bergdall–Pollack ghost Fredholm family witnesses (all proved under standard Lean axioms):

1. **Canonical predicates on `G_{ℚ_p}`-representations, inertial characters, and Frobenius** (`PaperLib.GaloisRepresentation.Trianguline.IsResidualGenericRep`, `PaperLib.GaloisRepresentation.Trianguline.splitResidualGenericRep`, `PaperLib.GaloisRepresentation.Trianguline.conductorLevel`, `PaperLib.GaloisRepresentation.Trianguline.IsWeaklyAdmissibleFrobenius`, `PaperLib.GaloisRepresentation.Trianguline.HasStretchedPositiveGhostSlopes`, `PaperLib.GaloisRepresentation.Trianguline.ghostFredholmFamily`).
2. **Unmarked theorems under standard Lean axioms** (`PaperLib.GaloisRepresentation.Trianguline.isResidualGenericRep_splitResidualGenericRep`, `PaperLib.GaloisRepresentation.Trianguline.conductorLevel_self`, `PaperLib.GaloisRepresentation.Trianguline.conductorLevel_unique`, `PaperLib.GaloisRepresentation.Trianguline.inv_eigenvalue_sum_eq_trace_div_det`, `PaperLib.GaloisRepresentation.Trianguline.trace_ne_zero_and_valuation_eq_of_slope_bound`, `PaperLib.GaloisRepresentation.Trianguline` `.exists_weaklyAdmissibleFrobenius_trace_zero_at_equal_slopes`): proves exact ultrametric non-cancellation `k - 1 + v_p(tr Φ) = min(-v_p(α₁), -v_p(α₂)) ≤ B` whenever `B < (k - 1) / 2`, together with an explicit sharpness counterexample at `B = (k - 1)/2` (`k = 3`, `α₁ = p⁻¹`, `α₂ = -p⁻¹`) where `tr Φ = 0`.
3. **Ghost Fredholm family construction and `purePositive` sharpness** (`PaperLib.GaloisRepresentation.Trianguline.ghostFredholmFamily`, `PaperLib.GaloisRepresentation.Trianguline.hasStretchedPositiveGhostSlopes_false_seven_two_zero`, `PaperLib.GaloisRepresentation.Trianguline` `.not_hasStretchedPositiveGhostSlopes_true_seven_two_zero`, `PaperLib.GaloisRepresentation.Trianguline.hasStretchedPositiveGhostSlopes_true_seven_two_four`): constructs the genuine entire Fredholm family `G_{a, s}(w_⋆, t)` on `{‖w_⋆‖ < 1}` for all `p ≥ 5`, `a : ℕ`, and `s < p - 1`, verifies `HasStretchedPositiveGhostSlopes` with `purePositive = false` at `(7, 2, 0)` and `purePositive = true` at `(7, 2, 4)`, and refutes `purePositive = true` at `(7, 2, 0)` (where `g_1 = 1` creates a slope-`0` segment).

**Main definitions**

- `PaperLib.GaloisRepresentation.Trianguline.IsResidualGenericRep`
- `PaperLib.GaloisRepresentation.Trianguline.splitResidualGenericRep`
- `PaperLib.GaloisRepresentation.Trianguline.conductorLevel`
- `PaperLib.GaloisRepresentation.Trianguline.IsWeaklyAdmissibleFrobenius`
- `PaperLib.GaloisRepresentation.Trianguline.HasStretchedPositiveGhostSlopes`
- `PaperLib.GaloisRepresentation.Trianguline.ghostFredholmFamily`

**Main results**

- `PaperLib.GaloisRepresentation.Trianguline.isResidualGenericRep_iff`
- `PaperLib.GaloisRepresentation.Trianguline.isResidualGenericRep_splitResidualGenericRep`
- `PaperLib.GaloisRepresentation.Trianguline.conductorLevel_iff`
- `PaperLib.GaloisRepresentation.Trianguline.conductorLevel_self`
- `PaperLib.GaloisRepresentation.Trianguline.conductorLevel_unique`
- `PaperLib.GaloisRepresentation.Trianguline.isWeaklyAdmissibleFrobenius_iff`
- `PaperLib.GaloisRepresentation.Trianguline.inv_eigenvalue_sum_eq_trace_div_det`
- `PaperLib.GaloisRepresentation.Trianguline.trace_ne_zero_and_valuation_eq_of_slope_bound`
- `PaperLib.GaloisRepresentation.Trianguline` `.exists_weaklyAdmissibleFrobenius_trace_zero_at_equal_slopes`
- `PaperLib.GaloisRepresentation.Trianguline.hasStretchedPositiveGhostSlopes_iff`
- `PaperLib.GaloisRepresentation.Trianguline.ghostFredholmFamily_series`
- `PaperLib.GaloisRepresentation.Trianguline.hasStretchedPositiveGhostSlopes_false_seven_two_zero`
- `PaperLib.GaloisRepresentation.Trianguline` `.not_hasStretchedPositiveGhostSlopes_true_seven_two_zero`
- `PaperLib.GaloisRepresentation.Trianguline.hasStretchedPositiveGhostSlopes_true_seven_two_four`

**Sources**: [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Colmez 2008](https://openalex.org/W2622672557), *Représentations triangulines de dimension 2*; [Kisin 2003](https://doi.org/10.1007/s00222-003-0293-8), *Overconvergent modular forms and the Fontaine-Mazur conjecture*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Absolute Galois Primes, Arithmetic Frobenius Elements, and Unramified $\mathrm{GL}_2$ Invariants

`PaperLib.NumberTheory.GaloisRepresentation.UnramifiedFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/UnramifiedFrobenius.lean) · 72 public theorems · 11 definitions · 1,290 lines

This module develops standard Lean axioms for primes and arithmetic Frobenius elements of $\mathcal{O}_{\overline{\mathbb{Q}}}$ above rational primes together with canonical Frobenius invariants of unramified two-dimensional representations of $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$:

1. **Primes, transitivity, arithmetic Frobenius elements, and finite-layer inertia in $\mathcal{O}_{\overline{\mathbb{Q}}}$**: existence of prime ideals above $(\ell)\mathbb{Z}$ (`AlgebraicClosure.exists_prime_liesOver_ratPrime`), transitivity of $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ on primes above $(\ell)\mathbb{Z}$ (`AlgebraicClosure.exists_smul_eq_of_liesOver_ratPrime`), Krull-compactness construction of arithmetic Frobenius elements (`AlgebraicClosure.exists_isArithFrobAt_above_ratPrime`, `AlgebraicClosure.exists_prime_and_isArithFrobAt_ratPrime`), and the dictionary between absolute inertia containment and number-field ramification (`AlgebraicClosure.inertia_le_fixingSubgroup_iff_notMem_ramifiedPrimes`).
2. **Unramified $\mathrm{GL}_2$ representations, canonical Frobenius invariants, and distinct eigenvalues**: representation transport across `Field.absoluteGaloisGroup.toAlgEquiv` (`Matrix.GeneralLinearGroup.ofAbsoluteGaloisGroupEquiv`), unramifiedness at a rational prime and outside an integer modulus (`Matrix.GeneralLinearGroup.IsUnramifiedAtRatPrime`, `Matrix.GeneralLinearGroup.IsUnramifiedOutsideNat`), inertia-coset uniqueness and global conjugacy of Frobenius images (`Matrix.GeneralLinearGroup.apply_eq_of_isArithFrobAt`, `Matrix.GeneralLinearGroup.exists_conj_apply_of_isArithFrobAt`), well-defined Frobenius trace, squared-Frobenius trace, determinant, characteristic polynomial, and discriminant (`Matrix.GeneralLinearGroup.frobTrace`, `Matrix.GeneralLinearGroup.frobSqTrace`, `Matrix.GeneralLinearGroup.frobDet`, `Matrix.GeneralLinearGroup.frobCharpoly`, `Matrix.GeneralLinearGroup.frobDiscr`) with the $2 \times 2$ identity `Matrix.GeneralLinearGroup.two_mul_trace_sq_sub_trace_sq`, functoriality, conjugation invariance, and the discriminant-diagonalizability criterion (`Matrix.GeneralLinearGroup.HasDistinctFrobEigenvaluesAt`).
3. **Non-vacuity and ramification-sharpness witnesses (under standard Lean axioms)**: the trivial representation over $\mathbb{Q}$ (scalar, zero Frobenius discriminant) and the $p$-adic cyclotomic diagonal representation $\mathrm{diag}(1, \chi_{\mathrm{cyc}, p})$ (`Matrix.GeneralLinearGroup.cyclotomicDiagRep`) over $\mathbb{Q}_p$, which at primes $\ell \ne p$ has trace $1 + \ell$, determinant $\ell$, nonzero discriminant $(1 - \ell)^2$, and distinct Frobenius eigenvalues, while at $\ell = p$ it is ramified.

**Main declarations**

- `AlgebraicClosure.exists_prime_liesOver_ratPrime`, `AlgebraicClosure.exists_smul_eq_of_liesOver_ratPrime`, `AlgebraicClosure.exists_isArithFrobAt_above_ratPrime`, `AlgebraicClosure.exists_prime_and_isArithFrobAt_ratPrime`, `AlgebraicClosure.inertia_le_fixingSubgroup_iff_notMem_ramifiedPrimes`.
- `Matrix.GeneralLinearGroup.ofAbsoluteGaloisGroupEquiv`, `Matrix.GeneralLinearGroup.IsUnramifiedAtRatPrime`, `Matrix.GeneralLinearGroup.isUnramifiedAtRatPrime_of_exists_prime`, `Matrix.GeneralLinearGroup.IsUnramifiedOutsideNat`, `Matrix.GeneralLinearGroup.apply_eq_of_isArithFrobAt`, `Matrix.GeneralLinearGroup.exists_conj_apply_of_isArithFrobAt`.
- `Matrix.GeneralLinearGroup.frobTrace`, `Matrix.GeneralLinearGroup.frobSqTrace`, `Matrix.GeneralLinearGroup.frobDet`, `Matrix.GeneralLinearGroup.frobCharpoly`, `Matrix.GeneralLinearGroup.frobDiscr`, `Matrix.GeneralLinearGroup.two_mul_trace_sq_sub_trace_sq`, `Matrix.GeneralLinearGroup.HasDistinctFrobEigenvaluesAt`, `Matrix.GeneralLinearGroup.hasDistinctFrobEigenvaluesAt_iff_frobDiscr_ne_zero`, `Matrix.GeneralLinearGroup.HasDistinctFrobEigenvaluesAt.exists_isDiag_conj`, `Matrix.GeneralLinearGroup.HasDistinctFrobEigenvaluesAt.not_isScalarGL2`.
- `Matrix.GeneralLinearGroup.diagOneGL2`, `Matrix.GeneralLinearGroup.cyclotomicDiagRep`, `Matrix.GeneralLinearGroup.isUnramifiedAtRatPrime_cyclotomicDiagRep_of_ne`, `Matrix.GeneralLinearGroup.frobTrace_cyclotomicDiagRep`, `Matrix.GeneralLinearGroup.frobDet_cyclotomicDiagRep`, `Matrix.GeneralLinearGroup.frobDiscr_cyclotomicDiagRep`, `Matrix.GeneralLinearGroup.hasDistinctFrobEigenvaluesAt_cyclotomicDiagRep_padic`, `Matrix.GeneralLinearGroup.not_isUnramifiedAtRatPrime_cyclotomicDiagRep_padic_self`.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*


### Jordan Matrix Pairs, Frobenius Conventions, and Monodromy Step Weights

`PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.JordanMatrixPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/WeilDeligneRep/JordanMatrixPair.lean) · 66 public theorems · 18 definitions · 1,270 lines

This module develops explicit matrix realizations of Weil–Deligne pairs `(Φ, N)` on standard nilpotent Jordan blocks (`TauCeti.superdiagonalShift`), reconciles the arithmetic (`Φ N = q N Φ`) and geometric (`q Φ N = N Φ`) Frobenius conventions under reversal conjugation (`PaperLib.Matrix.reversal`) and Frobenius inversion (`Φ ↦ Φ⁻¹`), bridges valid pairs to `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.WDRep`, and formalizes Jordan partitions together with integer monodromy step weights `k_r = 2r - (m - 1)` under standard Lean axioms.

**Main declarations**

- `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.jordanKernelVec`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.jordanLastVec`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.jordanSubdiagShift`: standard kernel basis vectors and subdiagonal shift transpose of `TauCeti.superdiagonalShift`.
- `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.arithJordanFrobMatrix`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.geomJordanFrobMatrix`: arithmetic and geometric diagonal Jordan Frobenius matrices.
- `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.WeilDeligneMatrixPair`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.IsArithWeilDelignePair`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.IsGeomWeilDelignePair`: matrix Weil–Deligne pairs with explicit residue invertibility `(d.residueCard : K) ≠ 0`, `steinbergArithMatrixPair`, `steinbergGeomMatrixPair`, direct sums, and `WDRep` realizations.
- `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.IsJordanPartition`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.IsInMonodromyWeightRange`, `PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.monodromyStepWeight`: Jordan partitions with `Equiv.Perm` invariance, symmetric monodromy step weights, multiset negation symmetry, and exact correspondence with graded pieces of `specialMonodromy`.

**Sources**: [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Local Euler Factors, Steinberg Representations, and Conductors of Weil–Deligne Representations

`PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.WeilDeligneFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/WeilDeligneRep/WeilDeligneFactor.lean) · 121 public theorems · 40 definitions · 1,480 lines

Develops local L-factors, Steinberg representations `Sp(n)`, monodromy weight filtrations of `Sp(n)`, and Swan/Artin conductors for Weil–Deligne representations (Deligne 1973 §8.12, Tate 1979 §4.1.6, Deligne *Weil II* 1980 §1.6, Fontaine–Ouyang):

- **Invariant subspaces**: `V^{N=0} = ker N`, `V^I`, `V^{I, N=0}`, `W`-invariance via `I ◁ W` and `ρ(w) N = ν(w) N ρ(w)`, `N`-invariance of `V^I` when `I ≤ ker ν`, and functoriality under isomorphisms, direct sums, Tate twists, character twists, and Frobenius-semisimplification.
- **Local Euler polynomial `P_V(X)`**: `det(1 - X · ρ(Frob) | V^{I, N=0}) ∈ K[X]`, constant term `1`, exact degree `dim V^{I, N=0}`, invariance under isomorphism, Frobenius lift mod `I`, conjugation, and Frobenius-semisimplification, plus direct-sum multiplicativity and Tate twists.
- **Steinberg `Sp(n)` (`n : ℕ+`) & twists `Sp(n) ⊗ χ`**: `dim(ker N) = 1`, eigenvalue `ν(Frob)^{n - 1}` on `ker N`, `P_{Sp(n)}(X) = 1 - ν(Frob)^{n - 1} X`, and exact monodromy weight filtration `M_k(Sp(n))` with `dim gr_k^M(Sp(n)) ∈ {0, 1}`.
- **Conductors**: `a(V) = a_I(V) + dim(V^I / V^{I, N=0})`, additivity on direct sums, unramified vanishing `a(V) = 0 ↔ (I acts trivially ∧ N = 0)`, and `a(Sp(n)) = n - 1`.
- **Realizations & counterexamples**: Closed `0`-binder evaluations over `ℚ` (`q = 2, 3, 5`), principal series, ramified quadratic characters, wild filtrations, and four sharp counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`monodromyFixed`, `mem_monodromyFixed`, `monodromyFixed_map_rho`, `monodromyFixed_rho_mem`, `monodromyFixedSubrep`, `monodromyFixedSubrep_monodromy_eq_zero`, `inertiaFixed`, `mem_inertiaFixed`, `inertiaFixed_bot`, `inertiaFixed_eq_top_iff`, `inertiaFixed_rho_mem`, `inertiaFixed_map_rho`, `inertiaFixed_monodromy_mem`, `inertiaFixedSubrep`, `inertiaMonodromyFixed`, `mem_inertiaMonodromyFixed`, `inertiaMonodromyFixed_le_inertiaFixed`, `inertiaMonodromyFixed_bot`, `inertiaMonodromyFixed_rho_mem`, `inertiaMonodromyFixed_map_rho`, `inertiaMonodromySubrep`, `inertiaAction`, `inertiaAction_of_mem`, `inertiaMonodromyAction`, `inertiaMonodromyAction_of_mem`, `inertiaMonodromyAction_eq_of_leftCoset`, `directSumInertiaFixedEquiv`, `directSumInertiaMonodromyEquiv`, `directSumInertiaMonodromyEquiv_conj`, `inertiaFixed_tateTwist`, `inertiaMonodromyFixed_tateTwist`, `inertiaMonodromyAction_tateTwist`, `inertiaFixed_frobSemisimplify`, `inertiaMonodromyFixed_frobSemisimplify`, `inertiaFixed_ofChar_of_le`, `inertiaFixed_ofChar_of_not_le`, `inertiaMonodromyFixed_ofChar`, `twistByChar`, `twistByChar_rho_apply`, `twistByChar_monodromy` …

**Sources**: [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*


### Weil–Deligne Representations, Operations, and Deligne's Monodromy Weight Filtration

`PaperLib.NumberTheory.GaloisRepresentation.WeilDeligneRep.WeilDeligneModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisRepresentation/WeilDeligneRep/WeilDeligneModule.lean) · 64 public theorems · 46 definitions · 1,485 lines

Develops the algebraic theory of Weil–Deligne representations `(ρ, N)` over a field `K` for a group `W` with norm character `ν : W →* Kˣ` (Deligne 1973 §8, Tate 1979 §4.1, Deligne *Weil II* 1980 §1.6.1, Fontaine–Ouyang):

- **Representations & automatic nilpotency**: `WDRep K ν V`, commutation forms, and unconditional automatic nilpotency (`N.charpoly = X ^ dim V`, `N ^ dim V = 0`) when some `ν(w)` is not a root of unity of order `≤ dim V` (in particular in char `0` with `ν(w) = q⁻¹`, `q ≥ 2`).
- **Morphisms, subrepresentations, quotients, & operations**: `WDHom`, `WDIso`, `WDSubrep`, kernels, images, quotients, first isomorphism theorem, direct sums, tensor products `(ρ₁ ⊗ ρ₂, N₁ ⊗ 1 + 1 ⊗ N₂)`, duals `(ρ*, -N*)` with canonical evaluation pairing `V* ⊗ V → 1`, and Tate twists `V(n) = (ν^n · ρ, N)`.
- **Frobenius-semisimplification**: Multiplicative Jordan–Chevalley decomposition `φ = φ_s * φ_u`, adjoint commutation `φ_s ∘ N = ν(Frob) • (N ∘ φ_s)`, and `WDRep.frobSemisimplify`.
- **Deligne's canonical monodromy weight filtration**: Explicit kernel–image formula `M_k`, monotonicity, exhaustiveness, separatedness, `N(M_k) ≤ M_{k-2}`, `ρ(w)(M_k) = M_k`, Hard Lefschetz isomorphisms `N^k : gr_k^M(V) ≃ₗ[K] gr_{-k}^M(V)`, and uniqueness.
- **Special representations `Sp(n)`, realizations, & counterexamples**: `specialRep K ν n`, `Sp(2) ⊗ Sp(2) ≃ Sp(3) ⊕ Sp(1)(1)`, `Sp(n)* ≃ Sp(n)(-(n - 1))`, closed `0`-binder realizations over `ℚ`, and sharp counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`WDRep`, `ext`, `rho_apply_monodromy`, `conj_monodromy`, `monodromy_comp_rho_inv`, `comm_monodromy_pow`, `rho_apply_monodromy_pow`, `ker_monodromy_pow_map_rho`, `range_monodromy_pow_map_rho`, `ofChar`, `trivial`, `ofChar_rho_apply`, `ofChar_monodromy`, `trivial_rho_apply`, `trivial_monodromy`, `ofConj`, `matrix_charpoly_smul_comp`, `end_charpoly_smul_comp`, `coeff_comp_C_mul_X`, `charpoly_eq_X_pow_of_conj_smul`, `pow_finrank_eq_zero_of_conj_smul`, `isNilpotent_of_conj_smul`, `inv_natCast_pow_ne_one`, `isNilpotent_of_conj_smul_inv_nat`, `WDRep.ofNoRootOfUnity`, `WDRep.ofCharZeroNormInvNat`, `WDHom`, `ext`, `id`, `comp`, `WDIso`, `toHom`, `refl`, `symm`, `trans`, `WDSubrep`, `restrictMonodromy`, `toRep`, `quotientMonodromy`, `quotient` …

**Sources**: [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*


