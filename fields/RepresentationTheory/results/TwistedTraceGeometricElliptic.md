# Twisted Trace Geometric Elliptic

Area `PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic` of DeepMind's PaperLib: 5 modules, 194 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdelicTwistedAutomorphisms` | 41 | Adelic Algebraic Twists, Galois Automorphisms, and Unitary Transpose-Inverse Involution |
| `EllipticTwistedTrace` | 47 | Central-Character Twisted Kernels, Orbital Integrals, and Elliptic Trace Decomposition |
| `SupercuspidalParabolicKiller` | 20 | Dynamic Cocharacter Parabolic Twists and Supercuspidal Annihilation |
| `ThetaStableParabolic` | 33 | Theta-Stable Subgroups, Dynamic Cocharacters, and Twisted Constant Terms |
| `TwistedAutomorphicKernel` | 53 | Twisted Conjugacy, Compact Fundamental Domains, and Twisted Automorphic Kernels |

### Adelic Algebraic Twists, Galois Automorphisms, and Unitary Transpose-Inverse Involution

`PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic.AdelicTwistedAutomorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TwistedTraceGeometricElliptic/AdelicTwistedAutomorphisms.lean) · 41 public theorems · 19 definitions · 1,266 lines

For a number field $F$, an affine algebraic $F$-group $G = \mathrm{Spec}(H)$, and a finite extension $E/F$, this module constructs the continuous adelic and Galois automorphisms feeding into the twisted trace formula under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Adelic and norm-one automorphisms**: an $F$-bialgebra automorphism $\sigma \in \mathrm{Aut}_{\mathrm{Bialg}}(H)$ induces `AutomorphicForm.rationalPointAut`, `AutomorphicForm.adelicPointAut`, `AutomorphicForm.archimedeanPointAut`, `AutomorphicForm.finiteAdelicPointAut`, `AutomorphicForm.adelicNormOneAut`, and the induced homeomorphism `AutomorphicForm.automorphicQuotientTwist` on $[G]$.
2. **Galois twists and Weil restriction**: for $\sigma \in \mathrm{Aut}_F(E)$, constructs `AutomorphicForm.galoisPointAut` (characterizing $G(F)$ as Galois fixed points for Galois $E/F$), `AutomorphicForm.adeleGaloisPointAut` on $G_E(\mathbb{A}_E)$, and `AutomorphicForm.baseChangeAdelicPoint`.
3. **$\mathrm{GL}_n$ Galois and conjugate-transpose-inverse involutions**: constructs `AutomorphicForm.glGaloisAut`, `AutomorphicForm.glAdelicGaloisAut`, and `AutomorphicForm.glStarTransposeInvAut` ($\theta(g) = (g^{-1})^{\mathrm{H}}$), proving that the $\theta$-twisted centralizer of $1$ equals `UnitarySimilitude.U 1`, plus a non-abelian $\mathrm{GL}_2(\mathbb{Z}/3\mathbb{Z})$ twisted-kernel separation witness.

**Public declarations** (extracted from source; the module docstring lists none)

`rationalPointAut`, `rationalPointAut_ofConv_apply`, `symm_rationalPointAut_apply`, `adelicPointAut`, `adelicPointAut_ofConv_apply`, `symm_adelicPointAut_apply`, `archimedeanPointAut`, `archimedeanPointAut_ofConv_apply`, `symm_archimedeanPointAut_apply`, `finiteAdelicPointAut`, `finiteAdelicPointAut_ofConv_apply`, `symm_finiteAdelicPointAut_apply`, `adelicPointAut_adelicDiagHom`, `map_principalAdelicSubgroup_adelicPointAut`, `forall_ideleNorm_adelicPointAut_iff`, `exists_subgroup_forall_ideleNorm_eq_one`, `adelicPointAut_mem_normOneSubgroup_iff`, `map_normOneSubgroup_adelicPointAut`, `adelicNormOneAut`, `coe_adelicNormOneAut_apply`, `symm_adelicNormOneAut_apply`, `coe_adelicNormOneAut_symm_apply`, `automorphicQuotientTwist`, `automorphicQuotientTwist_mk`, `automorphicQuotientTwist_symm_mk`, `principalAdelicSubgroup_le_of_forall_ideleNorm_eq_one`, `principalAdelicNormOneSubgroup`, `principalAdelicNormOneSubgroup_def`, `mem_principalAdelicNormOneSubgroup_iff`, `map_principalAdelicNormOneSubgroup_adelicNormOneAut`, `automorphicNormOneQuotientTwist`, `automorphicNormOneQuotientTwist_mk`, `automorphicNormOneQuotientTwist_symm_mk`, `galoisPointAut`, `galoisPointAut_ofConv_apply`, `symm_galoisPointAut_apply`, `galoisPointAut_eq_self_iff`, `adeleGaloisPointAut`, `adeleGaloisPointAut_ofConv_apply`, `adeleGaloisPointAut_ofConv_tmul` …

**Literature-linked results**

- *theorem, close match* — Continuity and group-automorphism laws on adelic points, preservation of principal rational and norm-one subgroups, induced homeomorphisms on G(F)\G(A), and involutivity of conjugate-transpose-inverse. (41 declarations; Arthur & Clozel 1989; Kottwitz & Shelstad 2018; Mok 2014)

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*


### Central-Character Twisted Kernels, Orbital Integrals, and Elliptic Trace Decomposition

`PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic.EllipticTwistedTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TwistedTraceGeometricElliptic/EllipticTwistedTrace.lean) · 47 public theorems · 10 definitions · 1,390 lines

Flags: 4 formalization caveats

Geometric side of the elliptic twisted Arthur–Selberg trace formula under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): central-character kernel, class decomposition, Weil quotient unfolding, finite-place products, supercuspidal vanishing, and `Multiplicative ℤ` witness.

**Public declarations** (extracted from source; the module docstring lists none)

`twistedCentralKernel`, `twistedCentralKernel_def`, `twistedCentralKernel_zero`, `twistedCentralKernel_mul_left_gamma`, `twistedCentralKernel_mul_right_gamma`, `twistedCentralKernel_mul_left_center`, `twistedCentralKernel_mul_right_center`, `twistedCentralKernelDiag_mul_center`, `twistedCentralKernel_bot_dirac_eq_twistedAutomorphicKernel`, `centralCharAvg`, `centralCharAvg_def`, `centralCharAvg_zero`, `twistedCentralKernel_eq_twistedAutomorphicKernel`, `continuous_centralCharAvg_of_compact`, `hasCompactSupport_centralCharAvg_of_compact`, `twistedOrbitalKernel`, `twistedOrbitalKernel_def`, `twistedOrbitalKernel_mul_left`, `twistedAutomorphicKernelDiag_eq_tsum_twistedOrbitalKernel`, `finite_twistedOrbitalKernel_support_compact`, `twistedAutomorphicKernelDiag_eq_sum_finset_classes_of_compact`, `twistedOrbitalIntegral`, `twistedOrbitalIntegral_def`, `twistedOrbitalIntegral_zero`, `twistedOrbitalIntegral_add`, `twistedOrbitalIntegral_smul`, `IsTwistedWeilQuotientMeasure`, `isTwistedWeilQuotientMeasure_iff`, `IsTwistedWeilQuotientMeasure.measure_eq_map`, `IsTwistedWeilQuotientMeasure.integral_eq`, `exists_isTwistedWeilQuotientMeasure_bot`, `integral_twistedOrbitalKernel_eq_vol_mul_orbitalIntegral`, `twistedCentralizerPiEquiv`, `rightCosetQuotientTwistedCentralizerPiEquiv`, `twistedCentralizerPiEquiv_apply`, `twistedCentralizerPiEquiv_symm_apply`, `rightCosetQuotientTwistedCentralizerPiEquiv_mk`, `rightCosetQuotientTwistedCentralizerPiEquiv_symm_mk`, `twistedOrbitalIntegral_pi_prod`, `twistedUnipotentCommutator` …

**Literature-linked results**

- *theorem, close match* — Decomposition of the central-character twisted kernel over twisted conjugacy classes, Weil quotient unfolding into orbital integrals, restricted-product factorization, and parabolic unipotent orbital vanishing. (47 declarations; Arthur & Clozel 1989; Kottwitz 1988; Labesse 2018; Rao 1972)

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Clozel, Harris, Labesse & Ngô 2011](https://openalex.org/W571835842), *On the stabilization of the trace formula.*; [Gelbart 1975](https://doi.org/10.1515/9781400881611), *Automorphic Forms on Adele Groups. (AM-83)*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*; [Kottwitz 1988](https://doi.org/10.2307/2007007), *Tamagawa Numbers*; [Rao 1972](https://doi.org/10.2307/1970822), *Orbital Integrals in Reductive Groups*


### Dynamic Cocharacter Parabolic Twists and Supercuspidal Annihilation

`PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic.SupercuspidalParabolicKiller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TwistedTraceGeometricElliptic/SupercuspidalParabolicKiller.lean) · 20 public theorems · 35 definitions · 1,351 lines

This module develops local parabolic intertwining vanishing and unipotent matrix-coefficient annihilation for supercuspidal representations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Dynamic Levi projections and twisted parabolic induction**: Defines the canonical retraction `AutomorphicForm.cocharacterLeviProj` from `TauCeti.Cocharacter.parabolic A l` onto `TauCeti.Cocharacter.levi A l`, constructs the induced Levi isomorphism `AutomorphicForm.cocharacterLeviEquiv` and twisted smooth parabolic induction equivalence `AutomorphicForm.smoothParabolicIndTwistEquiv`, defines `AutomorphicForm.IsCocharacterSupercuspidal`, and proves vanishing of intertwining maps from cocharacter-supercuspidal representations into twisted smooth parabolic induction (`intertwiningMap_to_smoothParabolicInd_comp_eq_zero_of_isCocharacterSupercuspidal`).
2. **Supercuspidal matrix-coefficient unipotent average vanishing**: Proves finite generation of coinvariant kernels in supercuspidal representations (`AutomorphicForm.exists_finset_unipotent_mem_coinvariantsKer`), derives vanishing of unipotent averages of smooth matrix coefficients (`AutomorphicForm.integral_unipotent_matrixCoeff_eq_zero` and `integral_unipotent_matrixCoeff_eq_zero_of_isCocharacterSupercuspidal`), and supplies a non-degenerate witness on `Multiplicative (ZMod 2)` (`AutomorphicForm.exists_supercuspidal_matrixCoeff_vanishing_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`cocharacterLeviProj`, `cocharacterLeviProj_def`, `coe_cocharacterLeviProj_apply`, `cocharacterLeviProj_incl_levi`, `cocharacterLeviProj_surjective`, `unipotentRad_cocharacterLeviProj`, `cocharacterLeviEquiv`, `coe_cocharacterLeviEquiv_apply`, `coe_cocharacterLeviEquiv_symm_apply`, `smoothParabolicIndTwistEquiv`, `coe_smoothParabolicIndTwistEquiv_apply`, `coe_smoothParabolicIndTwistEquiv_symm_apply`, `IsCocharacterSupercuspidal`, `isCocharacterSupercuspidal_def`, `isCocharacterSupercuspidal_iff`, `intertwiningMap_to_smoothParabolicInd_comp_eq_zero_of_isCocharacterSupercuspidal`, `exists_finset_unipotent_mem_coinvariantsKer`, `integral_unipotent_matrixCoeff_eq_zero_of_integrable`, `integral_unipotent_matrixCoeff_eq_zero`, `integral_unipotent_matrixCoeff_eq_zero_of_isCocharacterSupercuspidal`, `exists_supercuspidal_matrixCoeff_vanishing_witness`, `gl2ZMod3CuspidalRep`, `isSupercuspidalAlong_gl2ZMod3CuspidalRep`, `exists_gl2ZMod3_supercuspidal_witness`, `gl2ZMod3CuspidalRep_elliptic_matrixCoeff_sum_ne_zero`

**Literature-linked results**

- *theorem, close match* — Frobenius-reciprocity vanishing against twisted parabolic induction and annihilation of unipotent radical integrals of supercuspidal matrix coefficients. (20 declarations; Arthur & Clozel 1989; Bump 1997; Harish-Chandra 1966)

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Harish-Chandra 1966](https://doi.org/10.1007/bf02392813), *Discrete series for semisimple Lie groups. II: Explicit determination of the characters*


### Theta-Stable Subgroups, Dynamic Cocharacters, and Twisted Constant Terms

`PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic.ThetaStableParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TwistedTraceGeometricElliptic/ThetaStableParabolic.lean) · 33 public theorems · 5 definitions · 733 lines

Flags: 1 formalization caveat

This module establishes the $\theta$-stable subgroup, dynamic cocharacter naturality, and global twisted parabolic constant-term annihilation machinery needed for the elliptic geometric side of the twisted Arthur–Selberg trace formula under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Theta-stable subgroups**: Defines `AutomorphicForm.IsThetaStableSubgroup` ($\theta(H) = H$) together with pointwise membership characterizations, closure under inversion and intersection, restriction isomorphisms (`IsThetaStableSubgroup.restrictMulEquiv`, `IsThetaStableSubgroup.continuousAut`, `IsThetaStableSubgroup.rightCosetQuotientEquiv`), and non-degenerate positive/negative witnesses on `Multiplicative ℤ` and $\mathrm{GL}_2(\mathbb{Z}/3\mathbb{Z})$.
2. **Dynamic cocharacter naturality**: Proves pullback and $\theta$-stability directly for `TauCeti.Cocharacter.parabolic`, `TauCeti.Cocharacter.levi`, `TauCeti.Cocharacter.unipotent`, and `TauCeti.Cocharacter.limit` along Hopf-algebra automorphisms over an arbitrary commutative base ring.
3. **Twisted parabolic constant terms and kernel unipotent killing**: Defines `AutomorphicForm.twistedParabolicConstantTerm`, proves linearity and comparison with the untwisted constant term when $\theta$ stabilizes $(N, \Gamma_N, \mu_N)$, proves cuspidality preservation under `AutomorphicForm.twistedRightConv`, and proves unipotent integral annihilation for `AutomorphicForm.twistedAutomorphicKernel`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsThetaStableSubgroup`, `isThetaStableSubgroup_def`, `isThetaStableSubgroup_iff`, `IsThetaStableSubgroup.iff_forall_mem`, `IsThetaStableSubgroup.apply_mem`, `IsThetaStableSubgroup.symm_apply_mem`, `IsThetaStableSubgroup.refl`, `IsThetaStableSubgroup.symm`, `IsThetaStableSubgroup.inf`, `IsThetaStableSubgroup.restrictMulEquiv`, `IsThetaStableSubgroup.coe_restrictMulEquiv_apply`, `IsThetaStableSubgroup.coe_restrictMulEquiv_symm_apply`, `IsThetaStableSubgroup.continuousAut`, `IsThetaStableSubgroup.toMulEquiv_continuousAut`, `IsThetaStableSubgroup.coe_continuousAut_apply`, `IsThetaStableSubgroup.coe_continuousAut_symm_apply`, `IsThetaStableSubgroup.rightCosetQuotientEquiv`, `IsThetaStableSubgroup.rightCosetQuotientEquiv_mk`, `IsThetaStableSubgroup.rightCosetQuotientEquiv_symm_mk`, `mem_cocharacterParabolic_mapDomainMulEquiv_iff`, `mem_cocharacterLevi_mapDomainMulEquiv_iff`, `limit_cocharacter_mapDomainMulEquiv`, `limit_cocharacter_mapDomainMulEquiv_eq`, `mem_cocharacterUnipotent_mapDomainMulEquiv_iff`, `isThetaStableSubgroup_cocharacterParabolic`, `isThetaStableSubgroup_cocharacterLevi`, `isThetaStableSubgroup_cocharacterUnipotent`, `exists_isThetaStableSubgroup_witness`, `twistedParabolicConstantTerm`, `twistedParabolicConstantTerm_def`, `twistedParabolicConstantTerm_zero`, `twistedParabolicConstantTerm_add`, `twistedParabolicConstantTerm_smul`, `twistedParabolicConstantTerm_eq_refl`, `twistedParabolicConstantTerm_twistedRightConv_eq_zero`, `twistedParabolicConstantTerm_refl_twistedRightConv_eq_zero`, `twistedAutomorphicKernel_unipotent_integral_eq_zero`, `twistedAutomorphicKernel_unipotent_integral_eq_zero_of_compact`

**Literature-linked results**

- *theorem, close match* — Equivariance of dynamic parabolic, Levi, and unipotent radical subgroups under Hopf twists and global annihilation of twisted constant terms by local supercuspidal test factors. (33 declarations; Arthur & Clozel 1989; Kottwitz & Shelstad 2018; Labesse 2018)

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Clozel, Harris, Labesse & Ngô 2011](https://openalex.org/W571835842), *On the stabilization of the trace formula.*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*


### Twisted Conjugacy, Compact Fundamental Domains, and Twisted Automorphic Kernels

`PaperLib.RepresentationTheory.TwistedTraceGeometricElliptic.TwistedAutomorphicKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TwistedTraceGeometricElliptic/TwistedAutomorphicKernel.lean) · 53 public theorems · 14 definitions · 1,053 lines

Flags: 3 formalization caveats

For a topological group $G$, a discrete subgroup $\Gamma \le G$, and a continuous group automorphism $\theta \in \mathrm{Aut}_{\mathrm{cont}}(G)$ satisfying $\theta(\Gamma) = \Gamma$, this module establishes the foundational geometric machinery for the twisted Arthur–Selberg trace formula under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Twisted conjugacy, centralizers, and cyclic norm cocycles**: `AutomorphicForm.IsTwistedConjugate`, `AutomorphicForm.TwistedConjClasses`, `AutomorphicForm.twistedCentralizer`, `AutomorphicForm.twistedOrbitEquiv`, and the cyclic norm map `AutomorphicForm.twistedNormPow` satisfying $N_r(g^{-1} \gamma \theta(g)) = g^{-1} N_r(\gamma) g$ whenever $\theta^r = \mathrm{id}$.
2. **Non-abelian compact strict fundamental domains and right-coset bridge**: generalizes `exists_strict_compact_fundamentalDomain` from commutative to arbitrary non-commutative locally compact Hausdorff groups (`AutomorphicForm.exists_strict_compact_fundamentalDomain_noncomm`), and bridges `AutomorphicForm.RightCosetQuotient` with `MeasureTheory.RightCosetQuotient`.
3. **Twisted automorphic kernels and integral unfolding**: defines $K_{f,\theta}(x, y) = \sum_{\gamma \in \Gamma} f(x^{-1}\gamma\theta(y))$ via `AutomorphicForm.twistedAutomorphicKernel`, proves compact-support finiteness, joint continuity, left $\Gamma \times \Gamma$-invariance, and Haar-measure unfolding for twisted right convolution $\int_G f(z)\,\varphi(\theta^{-1}(x z))\,\mathrm{d}\mu_G(z)$ against $K_{f,\theta}$.
4. **Non-degenerate discrete reflection witness**: an explicit $\mathbb{Z}$-lattice reflection witness distinguishing twisted and untwisted kernels and verifying nontrivial twisted centralizers.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTwistedConjugate`, `isTwistedConjugate_def`, `isTwistedConjugate_iff`, `IsTwistedConjugate.refl`, `IsTwistedConjugate.symm`, `IsTwistedConjugate.trans`, `twistedConjSetoid`, `twistedConjSetoid_def`, `twistedConjSetoid_r`, `TwistedConjClasses`, `mk_twistedConjClasses_eq_iff`, `twistedCentralizer`, `twistedCentralizer_def`, `mem_twistedCentralizer_iff`, `mem_twistedCentralizer_iff_mul`, `mem_twistedCentralizer_one_iff`, `twistedCentralizer_refl_eq_centralizer`, `twistedConjOrbEval`, `twistedConjOrbEval_mk`, `isTwistedConjugate_twistedConjOrbEval`, `twistedConjOrbEval_injective`, `twistedOrbitEquiv`, `coe_twistedOrbitEquiv_mk`, `twistedNormPow`, `twistedNormPow_zero`, `twistedNormPow_succ`, `twistedNormPow_one`, `twistedNormPow_two`, `twistedNormPow_succ_right`, `twistedNormPow_map`, `twistedNormPow_twistedConj`, `twistedNormPow_twistedConj_of_iterate_eq_id`, `twistedCentralizer_le_centralizer_twistedNormPow`, `twistedNormPow_apply_eq_conj_of_iterate_eq_id`, `isClosed_twistedCentralizer`, `continuous_twistedConjOrbEval`, `rightCosetQuotientEquiv`, `rightCosetQuotientEquiv_mk`, `rightCosetQuotientEquiv_symm_mk`, `exists_strict_compact_fundamentalDomain_noncomm` …

**Literature-linked results**

- *theorem, exact match* — Equivalence-relation laws of twisted conjugacy, orbit-stabilizer bijections, twisted norm conjugacy covariance, bi-Gamma-twisted invariance of K_{f,theta}(x, y), and compact fundamental-domain summability. (53 declarations; Arthur & Clozel 1989; Kottwitz & Shelstad 2018; Duflo & Labesse 1971; Selberg 1956)

**Sources**: [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Clozel, Harris, Labesse & Ngô 2011](https://openalex.org/W571835842), *On the stabilization of the trace formula.*; [Gelbart 1975](https://doi.org/10.1515/9781400881611), *Automorphic Forms on Adele Groups. (AM-83)*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Selberg 1956](https://doi.org/10.18311/jims/1956/16985), *Harmonic Analysis and Discontinuous Groups in Weakly Symmetric Riemannian Spaces With Applications to Dirichlet Series*; [Duflo & Labesse 1971](https://doi.org/10.24033/asens.1210), *Sur la formule des traces de Selberg*


