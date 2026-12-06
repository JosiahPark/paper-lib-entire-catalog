# Quasi Split Unitary Endoscopy

Area `PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy` of DeepMind's PaperLib: 11 modules, 372 public theorems, 140 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EllipticEndoscopicUnitary` | 28 | Elliptic Endoscopic Triples and Outer Automorphism Groups for $U_{E/F}(n)$ |
| `EndoscopicEmbeddings` | 71 | Endoscopic Embeddings and Ellipticity for $U_{E/F}(n)$ |
| `EndoscopicNormData` | 24 | Endoscopic Norm Data and Classification Summary for $U_{E/F}(n)$ |
| `FieldConjugacyDescent` | 12 | Field-Extension Conjugacy Descent and Strongly Regular Semisimple Matrices |
| `HyperbolicHermitian` | 30 | Hyperbolic Decomposition and Congruences of Hermitian Forms for $U_{E/F}(n)$ |
| `PinnedUnitaryTheta` | 51 | Pinned Outer Automorphism and Quasi-Split Unitary Groups |
| `SelfReciprocalRealization` | 16 | Realization of Separable $\sigma$-Self-Reciprocal Polynomials in $U_{E/F}(n)$ |
| `TwistedNormBijection` | 16 | Stable Twisted Norm Bijection for $U_{E/F}(n)$ |
| `TwistedNormMap` | 47 | Twisted Norm Map, Base Change, and $\sigma$-Self-Reciprocity for $U_{E/F}(n)$ |
| `UnitaryInnerForms` | 31 | Hilbert's Theorem 90 for $\mathrm{GL}_n(E)$ and Inner Forms of $U_{E/F}(n)$ |
| `WeilRestrictionEndoscopy` | 46 | Twisted Endoscopy for $(\mathrm{Res}_{E/F}\mathrm{GL}_n, \theta, \omega)$ |

### Elliptic Endoscopic Triples and Outer Automorphism Groups for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.EllipticEndoscopicUnitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/EllipticEndoscopicUnitary.lean) · 28 public theorems · 16 definitions · 1,085 lines

This module classifies elliptic endoscopic triples and computes outer automorphism groups for the quasi-split unitary group $U_{E/F}(n)$ on the dual side $\widehat{G^*} = \mathrm{GL}_n(\mathbb{C})$ under standard Lean axioms, building on `EndoscopicEmbeddings`:

1. **Classification of elliptic endoscopic triples**: defines `EllipticEndoscopicTriple`, `canonicalEllipticTriple`, and `AreIsoEndoscopicTriples`, and proves `ellipticEndoscopicClassEquiv` onto `{ p : ℕ × ℕ // p.1 ≤ p.2 ∧ p.1 + p.2 = n }`.
2. **Outer automorphism groups and concrete witnesses**: defines `endoscopicAutSubgroup`, `endoscopicInnerSubgroup`, and `EndoscopicOut`, proves `unitaryEndoscopicOutEquiv`, `unitaryEndoscopicOutTrivialEquiv`, and `unitaryEndoscopicOut_dichotomy`, and establishes the $n = 2$, $W = \mathbb{Z}/4\mathbb{Z}$ non-vacuity witness `exists_nontrivial_u2_endoscopic_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`EllipticEndoscopicTriple`, `EllipticEndoscopicTriple.ext`, `canonicalEllipticTriple`, `canonicalEllipticTriple_n₁`, `canonicalEllipticTriple_n₂`, `canonicalEllipticTriple_s`, `canonicalEllipticTriple_u₀`, `AreIsoEndoscopicTriples`, `areIsoEndoscopicTriples_iff`, `AreIsoEndoscopicTriples.refl`, `AreIsoEndoscopicTriples.symm`, `AreIsoEndoscopicTriples.trans`, `areIsoEndoscopicTriplesSetoid`, `areIsoEndoscopicTriplesSetoid_iff`, `EllipticEndoscopicClass`, `areIsoEndoscopicTriples_iff_pair`, `ellipticEndoscopicClassEquiv`, `ellipticEndoscopicClassEquiv_apply`, `ellipticEndoscopicClassEquiv_symm_apply`, `endoscopicAutSubgroup`, `mem_endoscopicAutSubgroup_iff`, `blockDiagGL_range_le_endoscopicAutSubgroup`, `endoscopicInnerSubgroup`, `endoscopicInnerSubgroup_def`, `mem_endoscopicInnerSubgroup_iff`, `EndoscopicOut`, `unitaryEndoscopicOutTrivialEquiv`, `unitaryEndoscopicOutTrivialEquiv_apply`, `unitaryEndoscopicOutTrivialEquiv_symm_apply`, `subsingleton_endoscopicOut`, `natCard_endoscopicOut_of_ne_or_zero`, `blockSwapGL_mem_endoscopicAutSubgroup`, `unitaryEndoscopicOutEquiv`, `unitaryEndoscopicOutEquiv_mk_blockSwapGL`, `unitaryEndoscopicOutEquiv_symm_ofAdd_one`, `unitaryEndoscopicOutEquiv_eq_one_iff`, `natCard_endoscopicOut_of_eq_pos`, `unitaryEndoscopicOut_dichotomy`, `exists_nontrivial_u2_endoscopic_witness`

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Endoscopic Embeddings and Ellipticity for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.EndoscopicEmbeddings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/EndoscopicEmbeddings.lean) · 71 public theorems · 16 definitions · 1,474 lines

This module develops the dual-side endoscopic embeddings and ellipticity theory for the quasi-split unitary group $U_{E/F}(n)$ with dual group $\widehat{G^*} = \mathrm{GL}_n(\mathbb{C})$ under standard Lean axioms:

1. **Endoscopic semisimple element $s_{n_1, n_2}$, dual centralizer, and intertwining twist**: constructs `blockDiagGL`, `endoscopicSignMatrix` ($s_{n_1, n_2}$), proves the exact centralizer characterization `g * s = s * g ↔ g ∈ (blockDiagGL ℂ n₁ n₂).range`, defines `endoscopicTwistingElement` ($u_0 = \mathrm{diag}(\Phi_{n_1}, \Phi_{n_2}) \Phi_n^{-1}$), and proves `pinnedTheta`-intertwining on `blockDiagGL`, conjugation invariance of $s_{n_1, n_2}$, and the exact parity cocycle law $u_0 \theta(u_0) = \mathrm{diag}((-1)^{n_2} I_{n_1}, (-1)^{n_1} I_{n_2})$.
2. **Ellipticity theorem for diagonal semisimple elements in $\mathrm{GL}_n(\mathbb{C})$**: characterizes elliptic diagonal matrices up to center, proves every normalized elliptic diagonal matrix with eigenvalues in $\{1, -1\}$ is conjugate in $\mathrm{GL}_n(\mathbb{C})$ to `endoscopicSignMatrix n₁ n₂` for a unique ordered pair $(n_1, n_2)$ summing to $n$, and relates $(n_1, n_2)$ to $(n_2, n_1)$ via `blockSwapGL` and $-1 \in Z(\mathrm{GL}_n(\mathbb{C}))$.
3. **Explicit $L$-embeddings ${}^L(U(n_1) \times U(n_2)) \to {}^L U(n)$ and parity law**: constructs `prodUnitaryDualGaloisAction`, `ProdUnitaryLGroup`, `unitaryEndoscopicCocycle`, proves necessity and sufficiency (`isCrossedCocycle_unitaryEndoscopicCocycle_iff`) for conjugate-inverse-equivariance and $\mu_i(w_0^2) = (-1)^{n - n_i}$, and builds `unitaryEndoscopicLHom` and `unitaryEndoscopicEmbedding`.

**Public declarations** (extracted from source; the module docstring lists none)

`fin_castAdd_ne_natAdd`, `gl_smul_one_apply`, `elemTransvectionGL`, `coe_elemTransvectionGL`, `coe_elemTransvectionGL_inv`, `trace_conj_gl`, `trace_reindex_finCongr`, `units_sq_eq_one_iff`, `blockDiagGL`, `coe_blockDiagGL`, `blockDiagGL_apply`, `blockDiagGL_apply_castAdd_castAdd`, `blockDiagGL_apply_castAdd_natAdd`, `blockDiagGL_apply_natAdd_castAdd`, `blockDiagGL_apply_natAdd_natAdd`, `blockDiagGL_injective`, `blockDiagGL_diagGL`, `blockDiagGL_smul`, `blockDiagGL_central_comm`, `sigmaTransposeGL_blockDiagGL`, `sigmaTransposeGL_blockDiagGL_pinnedAntidiagGL`, `blockDiagGL_pinnedAntidiagGL`, `endoscopicSignMatrix`, `endoscopicSignMatrix_def`, `endoscopicSignMatrix_eq_blockDiagGL`, `endoscopicSignMatrix_mul_self`, `endoscopicSignMatrix_inv`, `endoscopicSignMatrix_apply_castAdd`, `endoscopicSignMatrix_apply_natAdd`, `trace_endoscopicSignMatrix`, `commute_endoscopicSignMatrix_iff_mem_range`, `endoscopicTwistingElement`, `endoscopicTwistingElement_def`, `endoscopicTwistingElement_intertwine_blockDiagGL`, `endoscopicTwistingElement_intertwine_sign`, `endoscopicTwistingElement_parity`, `permGL`, `permGL_apply`, `permGL_inv_apply`, `permGL_mul_diagGL_mul_inv` …

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Endoscopic Norm Data and Classification Summary for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.EndoscopicNormData` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/EndoscopicNormData.lean) · 24 public theorems · 12 definitions · 1,092 lines

This module serves as the unified entry point for quasi-split unitary endoscopy, combining the dual-side elliptic classification, the twisted norm bijection, and the Weil-restriction twisted endoscopic embeddings under standard Lean axioms:

1. **Endoscopic norm correspondence ($U(n_1) \times U(n_2) \to U(n)$) & classification summary**: defines $(G, H)$-regular semisimplicity (`IsGHRegularSemisimple`), the product stable conjugacy setoid (`stableProdUnitarySetoid`), the endoscopic norm transfer map (`endoscopicNormTransfer`) and its characteristic-polynomial matching, swap symmetry, and base-change matching along `stableThetaNormEquivStableUnitary`, together with the principal versus proper `EndoscopicOut` dichotomy summary (`ellipticEndoscopic_principal_and_proper_dichotomy`).
2. **Concrete non-vacuity and instantiated sanity witnesses**: provides complete workouts for $U_{E/F}(2)$ (`u2_endoscopic_classification_witness`) and $U_{E/F}(3)$ (`u3_endoscopic_classification_witness`), the rank-$1$ isomorphism $U_{E/F}(1) \simeq^* \mathrm{normOneUnits}\,\sigma$ (`u1EquivNormOneUnits`) and Hilbert 90 norm surjectivity (`u1_hilbert90_norm_matching`, `u1_hilbert90_norm_matching_witness`), and the explicit compact torus embedding `u2CompactTorusEmbed` into $U(2)$ realizing an anisotropic endoscopic transfer witness (`u2_anisotropic_torus_endoscopic_matching_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsGHRegularSemisimple`, `isGHRegularSemisimple_def`, `isGHRegularSemisimple_iff`, `isGHRegularSemisimple_iff_separable_coprime`, `isGHRegularSemisimple_of_isStablyConjugate`, `isGHRegularSemisimple_swap_iff`, `stableProdUnitarySetoid`, `stableProdUnitarySetoid_iff`, `isStablyConjugate_prod_iff_charpoly_eq`, `endoscopicNormTransfer`, `charpoly_endoscopicNormTransfer`, `endoscopicNormTransfer_eq_iff`, `endoscopicNormTransfer_swap`, `endoscopicNormTransfer_baseChange_match_iff`, `endoscopicNormTransfer_baseChange_match`, `ellipticEndoscopic_principal_and_proper_dichotomy`, `u2_endoscopic_classification_witness`, `u3_endoscopic_classification_witness`, `normOneUnits`, `mem_normOneUnits_iff`, `u1EquivNormOneUnits`, `coe_u1EquivNormOneUnits`, `coe_u1EquivNormOneUnits_symm`, `u1_hilbert90_norm_matching`, `u1_hilbert90_norm_matching_witness`, `u2CompactTorusEmbed`, `coe_u2CompactTorusEmbed`, `u2CompactTorusEmbed_injective`, `charpoly_u2CompactTorusEmbed`, `u2_anisotropic_torus_endoscopic_matching_witness`

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*


### Field-Extension Conjugacy Descent and Strongly Regular Semisimple Matrices

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.FieldConjugacyDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/FieldConjugacyDescent.lean) · 12 public theorems · 1 definitions · 972 lines

This module develops conjugacy descent across field extensions and the characteristic-polynomial conjugacy criterion for strongly regular semisimple matrices in $\mathrm{GL}_n(E)$ and $M_n(E)$, under standard Lean axioms.

**Main declarations**

- **GL/Matrix conjugacy and rank invariance**: `UnitaryEndoscopy.gl_isConj_iff_matrix_isConj`, `UnitaryEndoscopy.rank_map_eq_of_field`, `UnitaryEndoscopy.matrix_aeval_map`, `UnitaryEndoscopy.finrank_ker_aeval_eq_of_isConj_map`, `UnitaryEndoscopy.isConj_iff_exists_aeval_linearEquiv`, `UnitaryEndoscopy.finrank_torsionBy_pow_of_irreducible`.
- **Field-extension conjugacy descent**: `UnitaryEndoscopy.isConj_map_iff_of_field` proves that for any field homomorphism $\iota : E \to K$, two matrices $A, B \in M_n(E)$ are conjugate over $K$ if and only if they are conjugate over $E$.
- **Strongly regular semisimple matrices**: `UnitaryEndoscopy.IsStronglyRegularSemisimple` (separable characteristic polynomial) and `UnitaryEndoscopy.isConj_iff_charpoly_eq_of_isStronglyRegularSemisimple`, proving that two matrices with a strongly regular semisimple first matrix are conjugate over $E$ if and only if they have the same characteristic polynomial.
- **Non-vacuity and sharpness witness**: `UnitaryEndoscopy.fieldConjugacyDescent_witness`, exhibiting rational conjugacy descent from $\mathbb{C}$ to $\mathbb{Q}$ for a non-split irreducible characteristic polynomial $X^2 + 1$ together with a non-semisimple counterexample for equal characteristic polynomials.

**Sources**: [Kottwitz 1982](https://doi.org/10.1215/s0012-7094-82-04939-0), *Rational conjugacy classes in reductive groups*; [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Hyperbolic Decomposition and Congruences of Hermitian Forms for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.HyperbolicHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/HyperbolicHermitian.lean) · 30 public theorems · 8 definitions · 1,460 lines

This module establishes the hyperbolic normal forms, Witt hyperbolic extraction, and congruence isomorphisms connecting the pinned quasi-split Hermitian form `scaledHermitianMatrix` to orthogonal sums of $2 \times 2$ hyperbolic planes $\mathbb{H}^k$ and diagonal rank-$1$ forms $\langle d \rangle$ over any separable quadratic field extension $E / F$ (in all characteristics, including characteristic $2$), under standard Lean axioms.

**Main declarations**

- **Trace surjectivity and skew units**: `UnitaryEndoscopy.exists_trace_eq_one`, `UnitaryEndoscopy.exists_skew_unit`.
- **Canonical hyperbolic and block-diagonal Hermitian forms**: `UnitaryEndoscopy.diag1Hermitian`, `UnitaryEndoscopy.hyperbolicHermMatrix`, `UnitaryEndoscopy.blockDiagHermitian`, `UnitaryEndoscopy.splitHyperbolicHermitian`, `UnitaryEndoscopy.oddQuasiSplitHermitian`, `UnitaryEndoscopy.exists_unitary_of_areHermitianCongruent`, `UnitaryEndoscopy.blockDiag_mem_unitaryGroup`, `UnitaryEndoscopy.areHermitianCongruent_scaledHermitian_even`, `UnitaryEndoscopy.areHermitianCongruent_scaledHermitian_odd`, `UnitaryEndoscopy.areHermitianCongruent_scale_split`, `UnitaryEndoscopy.areHermitianCongruent_one_neg_one_hyperbolic`.
- **Abstract $\sigma$-Hermitian spaces and Witt hyperbolic extraction**: `UnitaryEndoscopy.HermitianPairing`, `UnitaryEndoscopy.hermitianPairing_even_basis`, `UnitaryEndoscopy.hermitianPairing_odd_basis`, `UnitaryEndoscopy.herm_matrix_realization`.

**Sources**: [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The algebraic and geometric theory of quadratic forms*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Pinned Outer Automorphism and Quasi-Split Unitary Groups

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.PinnedUnitaryTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/PinnedUnitaryTheta.lean) · 51 public theorems · 22 definitions · 1,154 lines

This module develops the pinned outer automorphism and dual $L$-group for the quasi-split unitary group $U_{E/F}(n)$ under standard Lean axioms:

1. **Longest Weyl element and pinned antidiagonal matrix**: constructs `longestWeylMatrix` ($w_n$) and the sign-alternating matrix `pinnedAntidiagMatrix` ($\Phi_n = \mathrm{diag}(1, -1, \dots, (-1)^{n-1}) w_n$), together with its `GL (Fin n) R` lift `pinnedAntidiagGL` (reusing `TauCeti.permutationGL` for `longestWeylGL`), transpose/square formulas $\Phi_n^{\mathsf{T}} = (-1)^{n-1}\Phi_n = \Phi_n^{-1}$, and $\sigma$-Hermitian scalings `scaledHermitianMatrix`.
2. **Pinned outer automorphism $\theta$ on $\mathrm{GL}_n(E)$ and $\mathrm{Res}_{E/F}\mathrm{GL}_n$**: defines `pinnedTheta σ n g = Φ_n (σ(g)ᵀ)⁻¹ Φ_n⁻¹` using `BruhatTits.sigmaTransposeGL` (together with `antidiagTheta` and `galoisPinnedThetaAction`), proves involutivity `pinnedTheta_involutive`, determinant identity $\det(\theta(g)) = \sigma(\det g)^{-1}$, outer automorphism non-innerness `pinnedTheta_isOuter`, and the universe-polymorphic Weil-restriction coordinate bridge `weilResGLAlgebra` / `weilResGLPointsEquiv` via `TauCeti.Algebra.WeilRestriction`.
3. **Preservation of the standard pinning $(B_n, T_n, \{X_\alpha\})$**: specializes `TauCeti.upperTriangularGroup` (`upperBorelSubgroup`), `TauCeti.diagonalTorus` (`diagTorusSubgroup`), and `TauCeti.transvectionUnit` (`simpleRootUnipotent`), proving $\theta$-stability of $B_n$ and $T_n$, diagonal formula via `TauCeti.diagGL`, and the exact pinning permutation $\theta(X_{\alpha_i}(t)) = X_{\alpha_{n-2-i}}(\sigma(t))$.
4. **Fixed-point quasi-split unitary group and dual $L$-action**: identifies the fixed-point subgroup of `pinnedTheta` with `BruhatTits.unitaryGroup σ (pinnedAntidiagMatrix E n)` (`quasiSplitUnitaryGroup`), constructs the dual group action `unitaryDualGaloisAction` on $\mathrm{GL}_n(\mathbb{C})$ and semidirect $L$-group `UnitaryLGroup`, and proves pinning preservation on the dual side.

**Main declarations**

- `UnitaryEndoscopy.longestWeylMatrix`, `UnitaryEndoscopy.longestWeylGL`, `UnitaryEndoscopy.pinnedAntidiagMatrix`, `UnitaryEndoscopy.pinnedAntidiagGL`, `UnitaryEndoscopy.scaledHermitianMatrix`.
- `UnitaryEndoscopy.pinnedTheta`, `UnitaryEndoscopy.antidiagTheta`, `UnitaryEndoscopy.pinnedThetaMulEquiv`, `UnitaryEndoscopy.pinnedTheta_involutive`, `UnitaryEndoscopy.det_pinnedTheta`, `UnitaryEndoscopy.pinnedTheta_isOuter`, `UnitaryEndoscopy.galoisPinnedThetaAction`, `UnitaryEndoscopy.weilResGLAlgebra`, `UnitaryEndoscopy.weilResGLPointsEquiv`.
- `UnitaryEndoscopy.upperBorelSubgroup`, `UnitaryEndoscopy.diagTorusSubgroup`, `UnitaryEndoscopy.simpleRootUnipotent`, `UnitaryEndoscopy.pinnedTheta_mem_upperBorelSubgroup_iff`, `UnitaryEndoscopy.pinnedTheta_mem_diagTorusSubgroup_iff`, `UnitaryEndoscopy.pinnedTheta_diagGL`, `UnitaryEndoscopy.pinnedTheta_simpleRootUnipotent`.
- `UnitaryEndoscopy.quasiSplitUnitaryGroup`, `UnitaryEndoscopy.mem_quasiSplitUnitaryGroup_iff_pinnedTheta_eq`, `UnitaryEndoscopy.unitaryDualGaloisAction`, `UnitaryEndoscopy.UnitaryLGroup`.

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Realization of Separable $\sigma$-Self-Reciprocal Polynomials in $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.SelfReciprocalRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/SelfReciprocalRealization.lean) · 16 public theorems · 4 definitions · 1,443 lines

Flags: 1 formalization caveat

This module proves that every separable $\sigma$-self-reciprocal polynomial $P \in E[X]$ of degree $n$ over a separable quadratic field extension $E / F$ (in all characteristics, including characteristic $2$) is the characteristic polynomial of an element of the quasi-split unitary group $U_{E/F}(n)(F)$, under standard Lean axioms.

**Main declarations**

- **$\sigma$-dual polynomials and factorization**: `UnitaryEndoscopy.sigmaDualPoly`, `UnitaryEndoscopy.sigmaDualPoly_monic`, `UnitaryEndoscopy.sigmaDualPoly_natDegree`, `UnitaryEndoscopy.sigmaDualPoly_irreducible`, `UnitaryEndoscopy.sigmaDualPoly_dvd`, `UnitaryEndoscopy.IsSigmaSelfReciprocal.of_mul_left`, `UnitaryEndoscopy.isSigmaSelfReciprocal_mul_sigmaDualPoly`, `UnitaryEndoscopy.isSigmaSelfReciprocal_of_sigmaDualPoly_eq`, `UnitaryEndoscopy.sigmaDualPoly_eq_of_isSigmaSelfReciprocal`, `UnitaryEndoscopy.sigmaDualPoly_eq_iff_isSigmaSelfReciprocal`.
- **Euler trace identity for primitive elements**: `UnitaryEndoscopy.euler_trace_inv_derivative`.
- **Hyperbolic and normal-form realization**: `UnitaryEndoscopy.realize_conjugate_pair_unitary`, `UnitaryEndoscopy.realize_self_dual_unitary`, `UnitaryEndoscopy.exists_unitary_charpoly_eq_normalForm`.

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz 1982](https://doi.org/10.1215/s0012-7094-82-04939-0), *Rational conjugacy classes in reductive groups*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Stable Twisted Norm Bijection for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.TwistedNormBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/TwistedNormBijection.lean) · 16 public theorems · 8 definitions · 1,384 lines

This module establishes the regular semisimple norm correspondence and stable conjugacy bijection between twisted $\theta$-conjugacy classes in $\mathrm{GL}_n(E)$ and stable conjugacy classes in the quasi-split unitary group $U_{E/F}(n)(F)$, under standard Lean axioms.

**Main declarations**

- **Section 1 (Étale Hilbert 90 for quadratic involutions)**: `UnitaryEndoscopy.field_involution_hilbert90`, `UnitaryEndoscopy.pi_field_involution_hilbert90`, `UnitaryEndoscopy.etale_quadratic_hilbert90`.
- **Section 2 (Surjectivity of $N_2$ on strongly regular semisimple elements)**: `UnitaryEndoscopy.minpoly_eq_charpoly_of_separable`, `UnitaryEndoscopy.exists_delta_twistedNorm_eq_of_mem_quasiSplitUnitaryGroup`.
- **Section 3 (Realization of separable $\sigma$-self-reciprocal polynomials in $U_{E/F}(n)(F)$)**: `UnitaryEndoscopy.exists_unitary_charpoly_eq`.
- **Section 4 (Stable twisted norm bijection and witnesses)**: `UnitaryEndoscopy.IsRegularSemisimpleDelta`, `UnitaryEndoscopy.IsRegularSemisimpleUnitary`, `UnitaryEndoscopy.stableThetaConjSetoid`, `UnitaryEndoscopy.stableUnitaryConjSetoid`, `UnitaryEndoscopy.isStablyThetaConjugate_iff_charpoly_twistedNorm_eq`, `UnitaryEndoscopy.isStablyConjugateUnitary_iff_charpoly_eq`, `UnitaryEndoscopy.stableThetaNormEquivStableUnitary`, `UnitaryEndoscopy.charpoly_stableThetaNormEquivStableUnitary`, `UnitaryEndoscopy.twistedNormBijection_u1_u2_witness`.

**Sources**: [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Twisted Norm Map, Base Change, and $\sigma$-Self-Reciprocity for $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.TwistedNormMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/TwistedNormMap.lean) · 47 public theorems · 15 definitions · 1,228 lines

This module develops the twisted norm correspondence and characteristic-polynomial self-reciprocity for the quasi-split unitary group $U_{E/F}(n)$ attached to a separable quadratic field extension $E / F$ with nontrivial Galois automorphism $\sigma \ne 1$, under standard Lean axioms.

**Main declarations**

- **Section 1 (Twisted conjugacy and base-change stable conjugacy)**: `UnitaryEndoscopy.IsThetaConjugate`, `UnitaryEndoscopy.equivalence_isThetaConjugate`, `UnitaryEndoscopy.weilResSigmaMap`, `UnitaryEndoscopy.weilResBaseChangeEquiv`, `UnitaryEndoscopy.quasiSplitUnitaryGroupBaseChangeEquiv`, `UnitaryEndoscopy.IsStablyThetaConjugate`, `UnitaryEndoscopy.IsStablyConjugateUnitary`, `UnitaryEndoscopy.isStablyConjugateUnitary_iff_isConj_baseChange`.
- **Section 2 (Twisted norm map and geometric conjugacy)**: `UnitaryEndoscopy.pinnedTwistedNorm`, `UnitaryEndoscopy.twistedNormIter`, `UnitaryEndoscopy.twistedNorm_conj`, `UnitaryEndoscopy.pinnedTheta_twistedNorm_eq_conj`, `UnitaryEndoscopy.det_twistedNorm`, `UnitaryEndoscopy.det_twistedNorm_mul_sigma`, `UnitaryEndoscopy.isStablyThetaConjugate_iff_isConj_twistedNorm_algebraicClosure`.
- **Section 3 (Inverse characteristic polynomial and $\sigma$-self-reciprocity)**: `UnitaryEndoscopy.charpoly_inv_mul_coeff_zero`, `UnitaryEndoscopy.charpoly_pinnedTheta`, `UnitaryEndoscopy.IsSigmaSelfReciprocal`, `UnitaryEndoscopy.charpoly_isSigmaSelfReciprocal_of_mem_quasiSplitUnitaryGroup`, `UnitaryEndoscopy.charpoly_twistedNorm_isSigmaSelfReciprocal`, `UnitaryEndoscopy.IsSigmaSelfReciprocal.mul`.

**Sources**: [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Arthur & Clozel 1989](https://doi.org/10.1515/9781400882403), *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula. (AM-120)*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Hilbert's Theorem 90 for $\mathrm{GL}_n(E)$ and Inner Forms of $U_{E/F}(n)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.UnitaryInnerForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/UnitaryInnerForms.lean) · 31 public theorems · 16 definitions · 948 lines

This module establishes Hilbert's Theorem 90 for $\mathrm{GL}_n(E)$ and the Galois-cohomological classification of inner forms of the quasi-split unitary group $U_{E/F}(n)$ for any separable quadratic extension $E / F$ under standard Lean axioms:

1. **Hilbert's Theorem 90 for $\mathrm{GL}_n(E)$** (`gl_hilbert90`): in arbitrary characteristic, every matrix $A \in \mathrm{GL}_n(E)$ satisfying $A \cdot \sigma(A) = I_n$ is a coboundary $A = B \cdot \sigma(B)^{-1}$ with $B \in \mathrm{GL}_n(E)$.
2. **Nonabelian Galois cohomology classification** (`nonabelianH1EquivHermitianFormClass`): equipping $U_{E/F}(n)(E) \simeq \mathrm{GL}_n(E)$ (`TwistedUnitaryPoints`) with the twisted Galois action $\sigma \cdot g = \theta(g)$ and discrete topology, the pointed cohomology set $H^1(\mathrm{Gal}(E/F), U_{E/F}(n)(E))$ (`TauCeti.NonabelianH1`) is in canonical bijection with congruence classes of rank-$n$ nondegenerate $\sigma$-Hermitian forms (`HermitianFormClass`), sending $1$ to the congruence class of `scaledNondegHermitianMatrix` for any skew unit $\tau$.
3. **Hermitian discriminant and non-vacuity** (`hermitianDiscriminant`, `exists_distinct_hermitianFormClass`): the determinant induces a well-defined invariant into $F^\times / N_{E/F}(E^\times)$ (`TauCeti.normGroup F E`) separating the split form $U(1,1)$ from the compact form $U(2)$ over $\mathbb{C}/\mathbb{R}$.

**Main declarations**

- `UnitaryEndoscopy.gl_hilbert90`: Hilbert's Theorem 90 for $\mathrm{GL}_n(E)$ over a separable quadratic extension.
- `UnitaryEndoscopy.TwistedUnitaryPoints`, `UnitaryEndoscopy.DiscreteGaloisGroup`: discrete Galois-module wrappers for continuous nonabelian cohomology.
- `UnitaryEndoscopy.NondegHermitianMatrix`, `UnitaryEndoscopy.AreHermitianCongruent`, `UnitaryEndoscopy.HermitianFormClass`, `UnitaryEndoscopy.scaledNondegHermitianMatrix`, `UnitaryEndoscopy.areHermitianCongruent_scaledNondegHermitianMatrix`: congruence classes of nondegenerate $\sigma$-Hermitian forms.
- `UnitaryEndoscopy.NondegHermitianMatrix.detUnit`, `UnitaryEndoscopy.hermitianDiscriminant`: determinant invariant into $F^\times / N_{E/F}(E^\times)$.
- `UnitaryEndoscopy.quasiSplitSkewUnit`, `UnitaryEndoscopy.nonabelianH1EquivHermitianFormClass`: canonical pointed bijection $H^1(\mathrm{Gal}(E/F), U_{E/F}(n)(E)) \simeq \mathrm{HermitianFormClass}\ \sigma\ n$.
- `UnitaryEndoscopy.exists_distinct_hermitianFormClass`: concrete separation of $U(1,1)$ and $U(2)$ over $\mathbb{C}/\mathbb{R}$ via `hermitianDiscriminant`.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Twisted Endoscopy for $(\mathrm{Res}_{E/F}\mathrm{GL}_n, \theta, \omega)$

`PaperLib.RepresentationTheory.QuasiSplitUnitaryEndoscopy.WeilRestrictionEndoscopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuasiSplitUnitaryEndoscopy/WeilRestrictionEndoscopy.lean) · 46 public theorems · 22 definitions · 1,484 lines

This module develops dual-side twisted endoscopic data and explicit $L$-embeddings for $(\mathrm{Res}_{E/F}\mathrm{GL}_n, \theta, \omega_{E/F})$ covering both sign choices $\kappa \in \{1, \omega_{E/F}\}$ under standard Lean axioms, building on `EndoscopicEmbeddings` and `TwistedNormMap`:

1. **Dual group, Galois action, and pinned involution** (`weilResDualGaloisAction`, `ResDualGroup`, `ResLGroup`, `weilResDualTheta`): acts on $\widehat{R} = \mathrm{GL}_n(\mathbb{C}) \times \mathrm{GL}_n(\mathbb{C})$, satisfies involutivity, commutes with the Galois action, and preserves $(B_n \times B_n, T_n \times T_n, \{u_{\alpha_i}(t)\})$.
2. **Twisted endoscopic data and sign inequivalence** (`resUnitaryEmbed`, `resProdUnitaryEmbed`, `resProdUnitaryEmbedReindex`, `TwistedEndoscopicTriple`, `simpleResTwistedDatum`, `prodResTwistedDatum`, `not_thetaConj_simpleRes_s_pos_neg`): enforces exact twisted centralizer equality $\{g \mid s \widehat{\theta}(g) s^{-1} = g\} = \mathrm{im}(\mathrm{resProdUnitaryEmbedReindex})$ and proves $(1, 1)$ and $(1, -1)$ are not $\widehat{\theta}$-conjugate modulo $(z, z)$ for $1 \le n$.
3. **Twisted endoscopic $L$-embeddings for both $\kappa \in \{1, \omega_{E/F}\}$** (`unitaryToResCocycle`, `isCrossedCocycle_unitaryToResCocycle_iff`, `unitaryToResLHom`, `unitaryToResEmbedding`, `twistedEndoscopic_unitaryToResEmbedding`, and product counterparts `prodUnitaryToRes*`), plus the concrete witness `weilRestrictionEndoscopy_kappa_witness` over $\Gamma = \mathbb{Z}/2\mathbb{Z}$ and $W = \mathbb{Z}/4\mathbb{Z}$.

**Public declarations** (extracted from source; the module docstring lists none)

`weilResDualGaloisAction`, `weilResDualGaloisAction_apply_of_eq_one`, `weilResDualGaloisAction_apply_of_ne_one`, `ResDualGroup`, `ResLGroup`, `weilResDualTheta`, `weilResDualTheta_apply`, `weilResDualTheta_symm`, `weilResDualTheta_involutive`, `weilResDualTheta_comm_galoisAction`, `weilResDualTheta_preserves_pinning`, `resUnitaryEmbed`, `resUnitaryEmbed_apply`, `resUnitaryEmbed_injective`, `weilResDualTheta_resUnitaryEmbed`, `resUnitaryEmbed_intertwine_galoisAction`, `resProdUnitaryEmbed`, `resProdUnitaryEmbed_apply`, `resProdUnitaryEmbed_injective`, `resProdUnitaryEmbedReindex`, `resProdUnitaryEmbedReindex_apply`, `resProdUnitaryEmbedReindex_injective`, `TwistedEndoscopicTriple`, `TwistedEndoscopicTriple.ext`, `simpleResTwistedDatum`, `simpleResTwistedDatum_n₁`, `simpleResTwistedDatum_n₂`, `simpleResTwistedDatum_s`, `prodResTwistedDatum`, `prodResTwistedDatum_n₁`, `prodResTwistedDatum_n₂`, `prodResTwistedDatum_s`, `not_thetaConj_simpleRes_s_pos_neg`, `unitaryToResCocycle`, `unitaryToResCocycle_mem`, `unitaryToResCocycle_mul_w0`, `isCrossedCocycle_unitaryToResCocycle_iff`, `unitaryToResLHom`, `isLHom_unitaryToResLHom`, `left_unitaryToResLHom` …

**Sources**: [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*


