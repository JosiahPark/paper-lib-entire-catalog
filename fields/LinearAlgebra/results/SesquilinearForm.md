# Sesquilinear Form

Area `PaperLib.LinearAlgebra.SesquilinearForm` of DeepMind's PaperLib: 24 modules, 1,300 public theorems, 266 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjoint` | 81 | Sesquilinear Adjoint Pairs, Semilinear Riesz Duality, and Cayley Duality |
| `EpsilonHermitian` | 51 | `ε`-Hermitian Sesquilinear Forms, Characteristic-Free Polarization, and Orthogonal Diagonalization |
| `HermitianCharacter` | 17 | Hermitian Form Fiber Counts, Additive Characters, and Linear Rank-Distance Bounds |
| `HermitianModule` | 108 | $\varepsilon$-Hermitian Modules and Hermitian Witt Groups |
| `HermitianWittGroup` | 48 | Hermitian Monoid $SGW^\varepsilon$, Grothendieck–Witt Group $GW^\varepsilon$, and Witt Group |
| `HilbertForm` | 17 | Classical Hilbert Spaces over `ℝ`, `ℂ`, and `ℍ[ℝ]` as Orthomodular Spaces |
| `IndefiniteHermitian` | 117 | Indefinite Complex Hermitian Forms, Signatures, Generalized Balls, and Orthogonal Splittings |
| `OddUnitaryGroup/Basic` | 106 | Odd Unitary Groups, ESD Transvections, Hyperbolic Pairs, and Witt Index |
| `OddUnitaryGroup/Heisenberg` | 113 | The Heisenberg Group, Trace, and Odd Form Parameters |
| `OddUnitaryGroup/Hyperbolic` | 49 | Odd Hyperbolic Unitary Groups and Elementary Root Transvections |
| `OddUnitaryGroup/Pseudoinvolution` | 103 | Pseudoinvolutions and Twisted Sesquilinear Forms |
| `OddUnitaryGroup/RankOne` | 50 | Rank-One Generation of Odd Elementary Hyperbolic Groups and Concrete Witnesses |
| `OrthomodularSpace` | 91 | Anisotropic Hermitian Spaces, Orthomodular Spaces, Closed Subspaces, and Projective Orthosets |
| `PironSoler` | 13 | Piron–Maeda–Maeda and Solèr Representation Theorems for Orthomodular Spaces |
| `PolarityHermitian` | 2 | Orthocomplement Polarity and Birkhoff–von Neumann Hermitian Symmetrization |
| `PosDef` | 70 | Positive Definite Sesquilinear Forms, the Cauchy–Schwarz Inequality, and Induced Seminorms |
| `ProjectiveCoordinatization` | 5 | Synthetic Projective Geometry and Coordinatization of AC Orthomodular Lattices |
| `Reduction` | 61 | Numerical Quotient Rank Duality, Sesquilinear Coisotropic Reduction, and Laurent Specialization |
| `SigmaHermitian` | 96 | Congruence Diagonalization of `σ`-Hermitian Matrices and Gram Differences |
| `SkewlyLinked` | 26 | Skewly-Linked Neutral Subspaces and the Four-Block Witt Splitting |
| `SolerOrthomodular` | 2 | Solèr's Characterization of Classical Hilbert Spaces Among Orthomodular Spaces |
| `SolerRealCenter` | 1 | Archimedean Completeness and Centrality of Self-Adjoint Scalars |
| `SolerRieszFischer` | 4 | Swap Isometry, Unilateral Shift, and Orthomodular Riesz–Fischer Theorem |
| `WittExtension` | 69 | Characteristic-Free Hermitian Witt's Extension Theorem and Unitary Transvections |

### Sesquilinear Adjoint Pairs, Semilinear Riesz Duality, and Cayley Duality

`PaperLib.LinearAlgebra.SesquilinearForm.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/Adjoint.lean) · 81 public theorems · 8 definitions · 927 lines

For a $(\sigma, \mathrm{id}_R)$-sesquilinear pairing $H \colon M \times M \to P$ (and any $(\sigma_1, \sigma_2)$-sesquilinear map where scalar homogeneity is unused), operator adjointness twists scalars and polynomials by $\sigma$. This module develops the algebraic and spectral calculus of sesquilinear adjoint pairs, the finite-dimensional $\sigma$-semilinear right adjoint, Gram matrix conjugation, conjugate characteristic polynomials, generalized eigenspace dimension laws, and sesquilinear Cayley transform duality.

**Main declarations**

- `LinearMap.IsSesqAdjointPair`, `LinearMap.IsSesqSelfAdjoint`, `LinearMap.IsSesqSkewAdjoint`, `LinearMap.IsSesqIsometry`: sesquilinear adjoint-pair, self-adjoint, skew-adjoint, and isometry predicates, with `@[simp]` bridges to `IsAdjointPair`, `IsSelfAdjoint`, `IsSkewAdjoint`, and `IsOrthogonal` when $\sigma = \mathrm{id}_R$.
- `LinearMap.IsSesqAdjointPair.smul`, `LinearMap.IsSesqAdjointPair.sub_smul_one`, `LinearMap.IsSesqAdjointPair.aeval_map`, `LinearMap.IsSesqAdjointPair.apply_eq_zero_of_isCoprime_map`, `LinearMap.IsSesqAdjointPair.apply_eq_zero_of_mem_genEigenspace`: $\sigma$-twisted scalar and polynomial calculus and spectral orthogonality.
- `LinearMap.IsSesqSelfAdjoint.map_eigenvalue_eq_self`, `LinearMap.IsSesqSkewAdjoint.map_eigenvalue_eq_neg`, `LinearMap.IsSesqIsometry.map_mul_eigenvalue_eq_one`, `LinearMap.IsSesqIsometry.apply_eq_zero_of_eigenvalues`: eigenvalue constraints on anisotropic eigenvectors and unit-separated eigenspace orthogonality for isometries.
- `LinearMap.SeparatingRight.isUnit_toMatrix₂`, `LinearMap.SeparatingRight.sesqRightAdjoint`, `LinearMap.IsSesqAdjointPair.toMatrix₂_mul_toMatrix_eq`, `LinearMap.IsSesqAdjointPair.charpoly_eq_map`, `LinearMap.IsSesqSelfAdjoint.charpoly_map_eq_self`: finite-dimensional right sesquilinear adjoint, Gram matrix conjugation, and conjugate characteristic polynomials.
- `LinearMap.separatingLeft_iff_separatingRight_of_ringHomInvPair`, `LinearMap.nondegenerate_iff_separatingLeft_of_ringHomInvPair`, `LinearMap.nondegenerate_iff_separatingRight_of_ringHomInvPair`, `LinearMap.nondegenerate_iff_bijective_of_ringHomInvPair`, `LinearMap.IsSesqAdjointPair.finrank_ker_eq`, `LinearMap.IsSesqAdjointPair.finrank_genEigenspace_eq`: field automorphism nondegeneracy and generalized eigenspace multiplicity identities.
- `Module.End.isSesqIsometry_cayleyTransform_iff_isSesqSkewAdjoint`, `Module.End.isSesqSkewAdjoint_invCayleyTransform_iff_isSesqIsometry`: sesquilinear Cayley transform duality over commutative rings with `Invertible (2 : R)`.
- `LinearMap.complexSwapEndoFinTwo`, `LinearMap.complexSkewRotEndoFinTwo`, `LinearMap.complexShearEndoFinTwo`, `LinearMap.exists_nontrivial_isSesqAdjointPair_finTwo`, `LinearMap.exists_nontrivial_sesqAdjoint_witnesses_finTwo`: nontrivial endomorphism witnesses on `Fin 2 → ℂ` for the definite and indefinite Hermitian forms `LinearMap.stdHermitianFinTwo` and `LinearMap.lorentzHermitianFinTwo`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Gohberg, Lancaster & Rodman 2005](https://doi.org/10.1007/b137517), *Indefinite Linear Algebra and Applications*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### `ε`-Hermitian Sesquilinear Forms, Characteristic-Free Polarization, and Orthogonal Diagonalization

`PaperLib.LinearAlgebra.SesquilinearForm.EpsilonHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/EpsilonHermitian.lean) · 51 public theorems · 4 definitions · 671 lines

This module develops Dieudonné–Taylor `ε`-Hermitian sesquilinear forms (`σ (B x y) = ε * B y x`), their permanence properties, Hilbert-90 unit rescaling, reflexivity and one-sided nondegeneracy, involutive scalar rigidity (`σ ε * ε = 1`), star-semilinear balancing bridges, involutive basis and Gram-matrix criteria, characteristic-free diagonal polarization when `σ ≠ RingHom.id R`, orthogonal basis nondegeneracy over integral domains, explicit unit-norm orthogonal line projections `LinearMap.sesqLineProj`, characteristic-free orthogonal diagonalization of `σ`-symmetric forms over arbitrary fields with `σ ≠ RingHom.id K`, and concrete nontrivial witnesses together with the characteristic-`2` hyperbolic plane sharpness counterexample when `σ = RingHom.id (ZMod 2)`.

**Main declarations**

- `LinearMap.IsEpsilonHermitian`: predicate `∀ x y, σ (B x y) = ε * B y x` on a `σ`-sesquilinear form `B : M →ₛₗ[σ] M →ₗ[R] R`, with `isEpsilonHermitian_one_iff` (`B.IsSymm`) and `isEpsilonHermitian_neg_one_iff` (`B.IsSkewHermitian`).
- `LinearMap.IsEpsilonHermitian.units_smul`, `LinearMap.IsEpsilonHermitian.involutive_mul_eq_one`, `LinearMap.IsEpsilonHermitian.balance`, `LinearMap.isEpsilonHermitian_iff_basis`, `LinearMap.isEpsilonHermitian_iff_map_toMatrix₂_eq_smul_transpose`: Hilbert-90 unit cocycle rescaling, involutive norm constraint `σ ε * ε = 1`, `LinearMap.balance` preservation when `ε * ε = 1`, and involutive basis / Gram-matrix criteria.
- `LinearMap.IsAlt.eq_zero_of_ne_id`, `LinearMap.ext_diag_iff_of_ne_id`, `LinearMap.exists_apply_self_ne_zero_of_ne_id`: characteristic-free diagonal polarization of `σ`-sesquilinear forms over integral domains whenever `σ ≠ RingHom.id R`.
- `LinearMap.IsOrthoᵢ.separatingLeft_of_injective`, `LinearMap.IsOrthoᵢ.separatingRight_of_injective`, `LinearMap.IsOrthoᵢ.nondegenerate_of_injective`: nondegeneracy of `(σ₁, σ₂)`-sesquilinear maps admitting an anisotropic orthogonal basis over an integral domain.
- `LinearMap.sesqLineProj`, `LinearMap.isCompl_span_singleton_orthogonalBilin_of_isUnit`, `LinearMap.isCompl_span_singleton_orthogonalBilin`: explicit unit-norm orthogonal line projection `v ↦ (↑hx.unit⁻¹ * B x v) • x` and internal direct-sum splitting `M = (R ∙ x) ⊕ (R ∙ x)⊥`.
- `LinearMap.IsSymm.exists_isOrthoᵢ_finBasis_of_ne_id`: characteristic-free orthogonal diagonalization of finite-dimensional `σ`-symmetric sesquilinear forms when `σ ≠ RingHom.id K`.
- `LinearMap.f2HyperbolicBilin`, `LinearMap.not_exists_isOrthoᵢ_basis_f2HyperbolicBilin`: characteristic-`2` hyperbolic symmetric bilinear counterexample on `Fin 2 → ZMod 2` when `σ = RingHom.id (ZMod 2)`, alongside nontrivial complex witnesses on `Fin 2 → ℂ`.

**Sources**: [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Hermitian Form Fiber Counts, Additive Characters, and Linear Rank-Distance Bounds

`PaperLib.LinearAlgebra.SesquilinearForm.HermitianCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/HermitianCharacter.lean) · 17 public theorems · 4 definitions · 1,089 lines

This module develops the finite-field counting and additive-character theory of $\sigma$-Hermitian matrices $H_n(\mathbb{F}_{q^2}) = \mathrm{hermitianAddSubgroup}\,\sigma\,(\mathrm{Fin}\,n)$ associated with a quadratic finite-field involution $\sigma : E \to+* E$ (`FiniteField.IsQuadraticInvolution σ`), building on `PaperLib.FieldTheory.Finite.QuadraticInvolution` and `PaperLib.LinearAlgebra.SesquilinearForm.SigmaHermitian`:

1. **Hermitian form fiber counts $N_h(a)$**:
- `hermitianFiberCount σ h a`: the cardinality $\#\{w \in E^n \mid h(w) = a\}$, where $h(w) = \sigma(w) \cdot (h w) \in F = \mathrm{Fix}(\sigma)$.
- Congruence invariance (`hermitianFiberCount_sigmaCongruence_of_isUnit`) and reduction to the canonical diagonal projector `Matrix.canonicalHermitianProj E n k` via `Matrix.exists_sigmaCongruence_eq_canonicalHermitianProj`.
- Exact closed-form formulas in `ℤ` (**Lemma 3**): for $h \in H_n(E, \sigma)$ of rank $k$ over $E$ with $q = |\mathrm{Fix}(\sigma)|$, $$q \cdot N_h(0) = q^{2n - k}(q^k + (-1)^k (q - 1)), \qquad q \cdot N_h(a) = q^{2n - k}(q^k - (-1)^k) \quad (a \ne 0),$$ and $N_h(0) = q^{2n - k - 1}(q^k + (-1)^k (q - 1))$, $N_h(a) = q^{2n - k - 1}(q^k - (-1)^k)$ (for $n \ge 1$).
2. **Additive characters $\chi_w$ and $\chi = \sum_w \chi_w$**:
- Using the canonical primitive additive character `AddChar.FiniteField.stdAddChar` on the fixed field $F = \mathrm{Fix}(\sigma)$ (`σ.eqLocusField (RingHom.id E)`):
- `hermitianPointChar σ w`: the linear additive character $H_n(E, \sigma) \to \mathbb{C}$, $h \mapsto \psi(h(w))$.
- `hermitianTotalChar σ`: the character $\chi(h) = \sum_{w \in E^n} \chi_w(h)$.
- Exact evaluation (**Lemma 4**): for every $h \in H_n(E, \sigma)$ of rank $k$, $$\chi(h) = (-1)^k \cdot q^{2n - k}.$$
3. **Subgroup orthogonality, rank-count integrality, and linear constant rank-distance bounds**:
- **Integrality & nonnegativity** (**Lemma 5**): for EVERY additive subgroup $U \le H_n(E, \sigma)$ (with $A_k$ elements of rank $k$), there exists $m \in \mathbb{N}$ such that $\sum_{k = 0}^n (-1)^k A_k q^{2n - k} = |U| \cdot m$.
- **Linear constant rank-distance bounds** (**Theorem 1**): for EVERY additive subgroup $U \le H_n(E, \sigma)$ whose nonzero elements all have rank $k \ge 1$,
- if $k$ is odd, $|U| \le q^k$;
- if $k$ is even, $|U| \le q^{2n - k}$. No auxiliary prime-power hypotheses $|U| = p^d$ or $q = p^e$ are needed: $p$-power divisibility follows automatically from Lagrange's theorem ($|U| \mid |H_n| = q^{n^2}$).

**Main declarations**

- `Matrix.fixedFieldCard`, `Matrix.hermitianFiberCount`, `Matrix.hermitianFiberCount_def`, `Matrix.hermitianFiberCount_sigmaCongruence_of_isUnit`, `Matrix.mul_hermitianFiberCount_zero_int`, `Matrix.mul_hermitianFiberCount_of_ne_zero_int`, `Matrix.hermitianFiberCount_zero_int`, `Matrix.hermitianFiberCount_of_ne_zero_int`: fiber counts $N_h(a)$ of Hermitian forms over $\mathbb{F}_{q^2}$.
- `Matrix.hermitianPointChar`, `Matrix.hermitianTotalChar`, `Matrix.hermitianTotalChar_eq_neg_one_pow_mul_pow`: additive characters $\chi_w$ and $\chi = \sum_w \chi_w$ with evaluation $\chi(h) = (-1)^k q^{2n - k}$.
- `Matrix.sum_hermitianTotalChar_addSubgroup_eq_mul_card`, `Matrix.exists_nat_mul_eq_sum_rankCount_hermitianAddSubgroup`, `Matrix.natCard_hermitianAddSubgroup`, `Matrix.card_le_pow_of_isConstantRankDistSet_odd`, `Matrix.card_le_pow_of_isConstantRankDistSet_even`: subgroup character orthogonality, rank-count integrality, $|H_n(E, \sigma)| = q^{n^2}$, and linear constant rank-distance bounds for odd and even $k$.

**Sources**: [Delsarte 1978](https://doi.org/10.1016/0097-3165(78)90015-8), *Bilinear forms over a finite field, with applications to coding theory*; [Wan 1996](https://doi.org/10.1142/3080), *Geometry of Matrices*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### $\varepsilon$-Hermitian Modules and Hermitian Witt Groups

`PaperLib.LinearAlgebra.SesquilinearForm.HermitianModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/HermitianModule.lean) · 108 public theorems · 26 definitions · 1,461 lines

This file develops the theory of $\varepsilon$-hermitian forms over an associative ring with involution $(A, \sigma)$, acting on right $A$-modules (modeled as left $A^{\mathrm{op}}$-modules via `Module Aᵐᵒᵖ M`), following Knus (*Quadratic and Hermitian Forms over Rings*, Ch. I), Knus–Merkurjev–Rost–Tignol (*The Book of Involutions*, §4), and Scharlau (*Quadratic and Hermitian Forms*, Ch. 7).

**Main definitions**

- `HermitianForm.EpsilonHermitianForm`: an $\varepsilon$-hermitian sesquilinear form $h : M \times M \to A$ on a right $A$-module $M$ for $\varepsilon \in \{\pm 1\}$.
- `HermitianForm.EpsilonHermitianForm.toDual` and `IsNondegenerate`: the right-linear dual map $M \to \mathrm{Hom}_{A^{\mathrm{op}}}(M, A)$ and bijectivity (nondegeneracy).
- `HermitianForm.EpsilonHermitianForm.IsNondegenerate.adjoint` and `adjointStarRing`: the adjoint involution $\sigma_h$ on $\mathrm{End}_{A^{\mathrm{op}}}(M)$ for a nondegenerate form $h$.
- `HermitianForm.IsometryEquiv`, `orthSum`, `zeroForm`, `diagForm`, `unitForm`, `hyperbolicPlane`, `hyperbolicOnFree`: isometries, orthogonal sums, diagonal and hyperbolic forms.
- `HermitianForm.EpsilonHermitianForm.IsLagrangian`, `IsMetabolic`, and `IsHyperbolic`: direct-summand Lagrangian submodules ($L = L^\perp$), metabolic modules, and hyperbolic $\varepsilon$-hermitian modules.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Hermitian Monoid $SGW^\varepsilon$, Grothendieck–Witt Group $GW^\varepsilon$, and Witt Group

`PaperLib.LinearAlgebra.SesquilinearForm.HermitianWittGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/HermitianWittGroup.lean) · 48 public theorems · 24 definitions · 845 lines

This file constructs the commutative monoid $SGW^\varepsilon(A, \sigma)$ of isometry classes of finite-dimensional nondegenerate $\varepsilon$-hermitian modules over a $K$-algebra with involution $(A, \sigma)$, its Grothendieck group completion $GW^\varepsilon(A, \sigma)$, and the hermitian Witt group $W^\varepsilon(A, \sigma) = GW^\varepsilon(A, \sigma) / H$, following Knus (*Quadratic and Hermitian Forms over Rings*, Ch. I) and Scharlau (*Quadratic and Hermitian Forms*, Ch. 7).

**Main definitions**

- `HermitianForm.HermitianPresentation`: presentation of a finite-dimensional nondegenerate $\varepsilon$-hermitian right $A$-module on `Fin dim → K`.
- `HermitianForm.HermitianFormClass`: the commutative monoid $SGW^\varepsilon(A, \sigma)$ of isometry classes of finite-dimensional nondegenerate $\varepsilon$-hermitian modules, with $K$-dimension homomorphism `HermitianForm.dimK`.
- `HermitianForm.HermitianGrothendieckWitt`: the hermitian Grothendieck–Witt group $GW^\varepsilon(A, \sigma)$.
- `HermitianForm.hyperbolicSubgroup` and `HermitianForm.HermitianWittGroup`: the subgroup of hyperbolic classes and the quotient hermitian Witt group $W^\varepsilon(A, \sigma)$.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.31), *Theorie der quadratischen Formen in beliebigen Körpern.*


### Classical Hilbert Spaces over `ℝ`, `ℂ`, and `ℍ[ℝ]` as Orthomodular Spaces

`PaperLib.LinearAlgebra.SesquilinearForm.HilbertForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/HilbertForm.lean) · 17 public theorems · 2 definitions · 375 lines

For each associative real division `*`-algebra `k : StarAlgebra.RealDivKind` (`ℝ`, `ℂ`, `ℍ[ℝ]`) and index type `ι : Type*`, the square-summable sequence space `lp (fun _ : ι ↦ k.Carrier) 2` carries the canonical `k.Carrier`-valued Hermitian form `OrthomodularSpace.hilbertForm k ι x y = ∑' i, star (x i) * y i`.

**Public declarations** (extracted from source; the module docstring lists none)

`summable_hilbertForm`, `hilbertForm`, `hilbertForm_apply`, `hilbertForm_single_left`, `hilbertForm_single_right`, `hilbertForm_self`, `norm_hilbertForm_le`, `inner_one_hilbertForm_eq_inner`, `hilbertForm_eq_zero_iff_forall_inner`, `hilbertForm_isAnisotropic`, `mem_perpSubmodule_hilbertForm_iff`, `isClosedSubmodule_hilbertForm_iff_isClosed`, `hilbertForm_isOrthomodular`, `householderLinearEquiv`, `householderLinearEquiv_apply`, `hilbertForm_householderLinearEquiv`, `isTransitive_projective_hilbertForm`, `single_one_ne_zero`, `hilbertForm_single_one_pairwise`

**Sources**: [Holland 1995](https://doi.org/10.1090/s0273-0979-1995-00593-8), *Orthomodularity in infinite dimensions; a theorem of M. Solèr*; [Varadarajan 1968](https://doi.org/10.1007/978-1-4615-7706-5), *Geometry of Quantum Theory*; [Householder 1958](https://doi.org/10.1145/320941.320947), *Unitary Triangularization of a Nonsymmetric Matrix*; [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of Hilbert spaces by orthomodular spaces*; [Gross 1979](https://doi.org/10.1007/978-1-4757-1454-8), *Quadratic Forms in Infinite Dimensional Vector Spaces*


### Indefinite Complex Hermitian Forms, Signatures, Generalized Balls, and Orthogonal Splittings

`PaperLib.LinearAlgebra.SesquilinearForm.IndefiniteHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/IndefiniteHermitian.lean) · 117 public theorems · 12 definitions · 1,494 lines

Indefinite Hermitian sesquilinear forms over $\mathbb{C}$, Sylvester's law of inertia, projective orthogonality, generalized balls and boundaries, totally isotropic (null) subspaces, subspace signature inequalities, and orthogonal/radical splittings.

**Main declarations**

- `LinearMap.indefiniteHermitianForm`, `LinearMap.isSymm_indefiniteHermitianForm`, `LinearMap.finrank_leftRadical_indefiniteHermitianForm`, `LinearMap.nondegenerate_indefiniteHermitianForm_iff`: canonical `(r, s, t)` model on `Fin (r + s + t) → ℂ`.
- `LinearMap.hermitianQuad`, `LinearMap.IsSymm.polarization`, `LinearMap.continuous_hermitianQuad`, `Submodule.IsTotallyIsotropic`: real quadratic form, polarization, continuity, and total isotropy.
- `Projectivization.IsHermitianOrtho`, `Projectivization.hermitianOrthogonal`, `Projectivization.generalizedBall`, `Projectivization.generalizedNegBall`, `Projectivization.generalizedBallBoundary`, `Projectivization.frontier_generalizedBall`, `Projectivization.Subspace.IsNull`: projective orthogonality, generalized balls, and null subspaces.
- `LinearMap.HasHermitianSignature`, `LinearMap.HasHermitianSignature.eq_of_hasHermitianSignature`, `LinearMap.IsSymm.exists_hasHermitianSignature`, `LinearMap.HasHermitianSignature.domRestrict₁₂_le`, `LinearMap.HasHermitianSignature.domRestrict₁₂_nullity_le_one_of_hyperplane`: Sylvester's law of inertia, subspace signature inequalities, and hyperplane nullity bound.
- `LinearMap.isCompl_orthogonalBilin_of_nondegenerate_domRestrict₁₂`, `LinearMap.hermitianOrthoProj`, `LinearMap.hermitianOrthoComplProj`, `LinearMap.HasHermitianSignature.orthogonalBilin`, `LinearMap.HasHermitianSignature.exists_isCompl_nondegenerate_radical`, `LinearMap.HasHermitianSignature.exists_subspace_splitting`: orthogonal projections, complement signature, and radical splitting `W = W₀ ⊕ rad(W)`.

**Sources**: [Bognár 1974](https://doi.org/10.1007/978-3-642-65567-8), *Indefinite Inner Product Spaces*; [Gohberg, Lancaster & Rodman 2005](https://doi.org/10.1007/b137517), *Indefinite Linear Algebra and Applications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Odd Unitary Groups, ESD Transvections, Hyperbolic Pairs, and Witt Index

`PaperLib.LinearAlgebra.SesquilinearForm.OddUnitaryGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OddUnitaryGroup/Basic.lean) · 106 public theorems · 16 definitions · 1,474 lines

This module develops Petrov's odd unitary groups, Eichler--Siegel--Dickson (ESD) transvections, hyperbolic pairs, the Witt index, and orthogonal hyperbolic direct-sum splittings over an arbitrary associative unital ring `R` with pseudoinvolution `σ`:

1. **Isometries, parameter preservation, congruence, and `PaperLib.OddUnitary.Group`**: `IsIsometry`, `isometryGroup`, `PreservesOddForm` (compatible with `evenScalars` and `evenVectors`), `IsCongruentMod` (equivalence relation and `IsCongruentMod L f id → PreservesOddForm L L f`), `PaperLib.OddUnitary.Group L : Subgroup (V ≃ₗ[Rᵐᵒᵖ] V)`, monotonicity, and `Group (OddFormParameter.max hB) = isometryGroup B`.
2. **Eichler--Siegel--Dickson (ESD) transvections**: `esdTransvectionMap`, composition law, `esdTransvectionEquiv`, isometry and congruence proofs, `esdTransvectionEquiv_mem_group` (Petrov's Lemma 1), `esdTransvection`, inverse, conjugation, and left/right scalar shifts.
3. **Orthogonal complements, hyperbolic pairs, Witt index, and splitting**: `orthogonal`, `IsHyperbolicPair`, `IsOrthogonalHyperbolicFamily`, `wittIndex : ℕ∞`, linear independence, idempotent `hypProj`, `isCompl_span_hyperbolic_orthogonal`, and Heisenberg decomposition.
4. **Concrete witnesses over `ℤ` and `GaussianInt`**: ESD transvections and nontrivial elements in `Group (OddFormParameter.max ...)` for `PaperLib.Matrix.intSymmMatrix` and `PaperLib.Matrix.gaussianUnitIAntiHermMatrix`, nontrivial (`≠ 1`) ESD transvections over `ℤ` and `GaussianInt`, and a hyperbolic pair witness on `Fin 2 → ℤ` with `[[0, 1], [1, 0]]`.

**Main declarations**

- `PaperLib.OddUnitary.IsIsometry`, `PaperLib.OddUnitary.isometryGroup`, `PaperLib.OddUnitary.PreservesOddForm`, `PaperLib.OddUnitary.IsCongruentMod`, `PaperLib.OddUnitary.Group`, `PaperLib.OddUnitary.group_max_eq_isometryGroup`: isometries, congruence modulo an odd form parameter, and Petrov's odd unitary group.
- `PaperLib.OddUnitary.esdTransvectionMap`, `PaperLib.OddUnitary.esdTransvectionEquiv`, `PaperLib.OddUnitary.esdTransvectionEquiv_mem_group`, `PaperLib.OddUnitary.esdTransvection`, `PaperLib.OddUnitary.conj_esdTransvectionEquiv`, `PaperLib.OddUnitary.esdTransvectionMap_smul_left`, `PaperLib.OddUnitary.esdTransvectionMap_add_smul_right`: ESD transvections and Petrov's Lemma 1.
- `PaperLib.OddUnitary.orthogonal`, `PaperLib.OddUnitary.IsHyperbolicPair`, `PaperLib.OddUnitary.IsOrthogonalHyperbolicFamily`, `PaperLib.OddUnitary.wittIndex`, `PaperLib.OddUnitary.hypProj`, `PaperLib.OddUnitary.isCompl_span_hyperbolic_orthogonal`: hyperbolic pairs, Witt index, and splitting.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Petrov 2005](https://doi.org/10.1007/s10958-005-0372-z), *Odd Unitary Groups*


### The Heisenberg Group, Trace, and Odd Form Parameters

`PaperLib.LinearAlgebra.SesquilinearForm.OddUnitaryGroup.Heisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OddUnitaryGroup/Heisenberg.lean) · 113 public theorems · 15 definitions · 1,116 lines

This module develops Petrov's Heisenberg group attached to an anti-Hermitian twisted sesquilinear form, its trace homomorphism, extremal subgroups, odd form parameters, even parts, and orthogonal direct sums:

1. **Heisenberg group and right scalar action (`PaperLib.OddUnitary.Heisenberg`)**: `V × R` with `(u, r) * (v, s) = (u + v, r + s + B u v)`, inverse `(-u, -r + B u u)`, commutator `⁅(u, r), (v, s)⁆ = (0, B u v + σ (B u v))`, and right `R`-action `(u, r).act s = (op s • u, σ s * σ.invOne * r * s)` by group endomorphisms.
2. **Trace homomorphism (`PaperLib.OddUnitary.Heisenberg.trace`, `PaperLib.OddUnitary.Heisenberg.traceHom`)**: `tr(u, r) = r - σ r - B u u`, a group homomorphism into `(R, +)` satisfying `tr (ζ.act s) = σ s * σ.invOne * tr ζ * s` and the additive-deviation formula on `tr ζ = 0`.
3. **Minimal and maximal subgroups (`PaperLib.OddUnitary.Lmin`, `PaperLib.OddUnitary.Lmax`)**: the central `R`-stable subgroup `Lmin hB = {⟨0, r + σ r⟩ | r : R}` containing all commutators and the `R`-stable normal kernel `Lmax hB = ker tr` with `Lmin hB ≤ Lmax hB`.
4. **Odd form parameters (`PaperLib.OddUnitary.OddFormParameter`)**: `R`-stable subgroups `L` with `Lmin hB ≤ L ≤ Lmax hB`, carrying `SetLike`, `SubgroupClass`, `PartialOrder`, `BoundedOrder` (`min`, `max`), normality, `⟨-u, -σ r⟩ ∈ L`, even scalars `L.evenScalars : AddSubgroup R`, even vectors `L.evenVectors : Submodule Rᵐᵒᵖ V`, and orthogonal direct sums `L₁.prod L₂`.
5. **Concrete witnesses**: separation `Lmin < Lmax`, strictly intermediate parameters, even parts, and `prod_max` failure vs. validity over `ℤ` (`PaperLib.Ring.Pseudoinvolution.neg ℤ`, `PaperLib.Matrix.intSymmMatrix`, rank-`1` `intUnitForm`) and `GaussianInt` (`PaperLib.Ring.Pseudoinvolution.gaussianUnitI`, `PaperLib.Matrix.gaussianUnitIAntiHermMatrix`).

**Main declarations**

- `PaperLib.OddUnitary.Heisenberg`, `PaperLib.OddUnitary.Heisenberg.toProd`, `PaperLib.OddUnitary.Heisenberg.commutator_eq`, `PaperLib.OddUnitary.Heisenberg.act`, `PaperLib.OddUnitary.Heisenberg.actHom`, `PaperLib.OddUnitary.Heisenberg.act_add_of_trace_eq_zero`: Heisenberg group and right `R`-action.
- `PaperLib.OddUnitary.Heisenberg.trace`, `PaperLib.OddUnitary.Heisenberg.traceHom`, `PaperLib.OddUnitary.Heisenberg.trace_act`: trace homomorphism and right-action equivariance.
- `PaperLib.OddUnitary.Lmin`, `PaperLib.OddUnitary.Lmax`, `PaperLib.OddUnitary.Lmin_le_Lmax`, `PaperLib.OddUnitary.Lmin_central`, `PaperLib.OddUnitary.commutator_mem_Lmin`, `PaperLib.OddUnitary.commutator_le_Lmin`: extremal subgroups.
- `PaperLib.OddUnitary.OddFormParameter`, `PaperLib.OddUnitary.OddFormParameter.min`, `PaperLib.OddUnitary.OddFormParameter.max`, `PaperLib.OddUnitary.OddFormParameter.inv_scalar_of_mem`, `PaperLib.OddUnitary.OddFormParameter.normal`, `PaperLib.OddUnitary.OddFormParameter.evenScalars`, `PaperLib.OddUnitary.OddFormParameter.evenVectors`, `PaperLib.OddUnitary.OddFormParameter.prod`: odd form parameters, even parts, and orthogonal direct sums.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Petrov 2005](https://doi.org/10.1007/s10958-005-0372-z), *Odd Unitary Groups*


### Odd Hyperbolic Unitary Groups and Elementary Root Transvections

`PaperLib.LinearAlgebra.SesquilinearForm.OddUnitaryGroup.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OddUnitaryGroup/Hyperbolic.lean) · 49 public theorems · 13 definitions · 917 lines

This module develops Petrov's hyperbolic spaces `ℍ^m ⊕ V₀`, odd hyperbolic unitary groups `U_{2m}(R, L₀)`, $BC_m$ elementary root transvections, and the odd elementary hyperbolic unitary group `EU_{2m}(R, L₀)`:

1. **Standard hyperbolic plane `ℍ` and `m`-fold sum `ℍ^m`**: `hypPlaneForm` and `hypPlaneParam` on `R × R` (proving minimality among odd form parameters containing `(1, 0)` and `(0, 1)`), `hypSumForm` and `hypSumParam` on `Fin m → R × R`, and the orthogonal sum `hypSpaceForm` / `hypSpaceParam` on `(Fin m → R × R) × V₀`.
2. **Hyperbolic basis, `ε`-signs, and `EU_{2m}(R, L₀)`**: `OddHyperbolicGroup m L₀`, `hypBasis`, `hypEps`, `longRootTransvection` (`T_{i,j}(r)`), `shortRootTransvection` (`T_i(u, r)`), `doubleRootTransvection` (`T_{2χ_i}(r)`), `elementaryHyperbolicGroup`, basis actions, root symmetry `T_{i,j}(r) = T_{-j,-i}(ε_{-j} σ r ε_i)`, and Chevalley commutators.

**Main declarations**

- `PaperLib.OddUnitary.hypPlaneForm`, `PaperLib.OddUnitary.hypPlaneParam`, `PaperLib.OddUnitary.hypPlaneParam_le_of_mem`: standard hyperbolic plane `ℍ` and minimality of its odd form parameter.
- `PaperLib.OddUnitary.hypSumForm`, `PaperLib.OddUnitary.hypSumParam`, `PaperLib.OddUnitary.hypSpaceForm`, `PaperLib.OddUnitary.hypSpaceParam`, `PaperLib.OddUnitary.OddHyperbolicGroup`: `ℍ^m`, `ℍ^m ⊕ V₀`, and `U_{2m}(R, L₀)`.
- `PaperLib.OddUnitary.hypBasis`, `PaperLib.OddUnitary.hypEps`, `PaperLib.OddUnitary.longRootTransvection`, `PaperLib.OddUnitary.shortRootTransvection`, `PaperLib.OddUnitary.doubleRootTransvection`, `PaperLib.OddUnitary.elementaryHyperbolicGroup`: root transvections and `EU_{2m}(R, L₀)`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Petrov 2005](https://doi.org/10.1007/s10958-005-0372-z), *Odd Unitary Groups*


### Pseudoinvolutions and Twisted Sesquilinear Forms

`PaperLib.LinearAlgebra.SesquilinearForm.OddUnitaryGroup.Pseudoinvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OddUnitaryGroup/Pseudoinvolution.lean) · 103 public theorems · 14 definitions · 957 lines

This module develops pseudoinvolutions on associative unital rings and the twisted sesquilinear forms they govern, forming the algebraic foundation for Petrov's odd unitary groups:

1. **Pseudoinvolutions (`PaperLib.Ring.Pseudoinvolution`)**: an additive involution `σ : R → R` on a ring `R` with a bundled two-sided inverse `σ.invOne` of `σ 1` (`σ 1 * σ.invOne = 1` and `σ.invOne * σ 1 = 1`) satisfying `σ (x * y) = σ y * σ.invOne * σ x`. Includes `FunLike`, `AddMonoidHomClass`, extensionality, `σ.oneUnit : Rˣ`, `σ σ.invOne = σ 1 * σ 1`, bijectivity, and `σ.addEquiv : R ≃+ R`.
2. **Canonical constructors**: `PaperLib.Ring.Pseudoinvolution.id` and `PaperLib.Ring.Pseudoinvolution.neg` on commutative rings, `PaperLib.Ring.Pseudoinvolution.ofStarRing` on arbitrary star rings, `PaperLib.Ring.Pseudoinvolution.unitMul` (`r ↦ (u : R) * τ r` when `τ u * u = 1`), and `PaperLib.Ring.Pseudoinvolution.gaussianUnitI` on `GaussianInt` (`r ↦ ⟨0, 1⟩ * star r`, satisfying `σ.invOne ^ 2 = -1 ≠ 1`).
3. **Twisted sesquilinear and anti-Hermitian forms (`PaperLib.Ring.Pseudoinvolution.SesqForm`)**: biadditive pairings on a right `R`-module `[Module Rᵐᵒᵖ V]` with `B (op r • u) v = σ r * σ.invOne * B u v` and `B u (op s • v) = B u v * s`, `B.IsAntiHermitian` (`∀ u v, B u v = -σ (B v u)`), and orthogonal direct sums `B₁.prod B₂`.
4. **Matrix correspondence over commutative rings (`PaperLib.Matrix.toPseudoinvSesqForm`)**: the pairing `(x, y) ↦ σ.invOne * ∑ i, ∑ j, σ (x i) * Φ i j * y j` on `ι → R`, basis recovery `toPseudoinvSesqForm σ Φ (Pi.single i 1) (Pi.single j 1) = Φ i j`, anti-Hermiticity iff `Φᵀ = -Φ.map σ` (symmetric matrices for `neg`), matrix congruence pullback, isometry criterion `σ.invOne • ((M.map σ)ᵀ * Φ * M) = Φ`, and concrete `Fin 2` witnesses over `GaussianInt` and `ℤ`.

**Main declarations**

- `PaperLib.Ring.Pseudoinvolution`, `PaperLib.Ring.Pseudoinvolution.oneUnit`, `PaperLib.Ring.Pseudoinvolution.addEquiv`, `PaperLib.Ring.Pseudoinvolution.map_invOne`, `PaperLib.Ring.Pseudoinvolution.map_one_sq`: pseudoinvolutions on unital rings, the unit `σ 1`, additive automorphism `R ≃+ R`, and `σ σ.invOne = σ 1 * σ 1`.
- `PaperLib.Ring.Pseudoinvolution.id`, `PaperLib.Ring.Pseudoinvolution.neg`, `PaperLib.Ring.Pseudoinvolution.ofStarRing`, `PaperLib.Ring.Pseudoinvolution.unitMul`, `PaperLib.Ring.Pseudoinvolution.gaussianUnitI`: canonical constructors and the `GaussianInt` witness with `σ.invOne ^ 2 = -1 ≠ 1`.
- `PaperLib.Ring.Pseudoinvolution.SesqForm`, `PaperLib.Ring.Pseudoinvolution.SesqForm.IsAntiHermitian`, `PaperLib.Ring.Pseudoinvolution.SesqForm.prod`: twisted sesquilinear forms, anti-Hermiticity, and orthogonal direct sums.
- `PaperLib.Matrix.toPseudoinvSesqForm`, `PaperLib.Matrix.toPseudoinvSesqForm_single`, `PaperLib.Matrix.isAntiHermitian_toPseudoinvSesqForm_iff`, `PaperLib.Matrix.toPseudoinvSesqForm_mulVec`, `PaperLib.Matrix.toPseudoinvSesqForm_isometry_iff`: matrix-form bridge over commutative rings.
- `PaperLib.Matrix.gaussianUnitIAntiHermMatrix`, `PaperLib.Matrix.intSymmMatrix`: nontrivial `Fin 2` positive, isometry, and negative witnesses over `GaussianInt` and `ℤ`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Petrov 2005](https://doi.org/10.1007/s10958-005-0372-z), *Odd Unitary Groups*


### Rank-One Generation of Odd Elementary Hyperbolic Groups and Concrete Witnesses

`PaperLib.LinearAlgebra.SesquilinearForm.OddUnitaryGroup.RankOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OddUnitaryGroup/RankOne.lean) · 50 public theorems · 23 definitions · 1,419 lines

This module proves Petrov's rank-one generation theorem for `EU_{2m}(R, L₀)` and establishes concrete integral and Gaussian-integer hyperbolic witnesses:

1. **Maximal parameter splitting (`PaperLib.OddUnitary.hypSpaceParam_max`)**: `hypSpaceParam m (max hB₀)` equals `OddFormParameter.max (hypSpaceForm_isAntiHermitian σ m hB₀)`, and `OddHyperbolicGroup m (OddFormParameter.max hB₀)` equals `isometryGroup (hypSpaceForm σ m B₀)`.
2. **Short-root shift identities and rank-one generation (Petrov Proposition 1)**: `esdTransvection_hypBasis_inl_zero`, `esdTransvection_hypBasis_inr_zero`, `esdTransvection_hypBasis_inr_zero_comm`, `rankOneGenSubgroup`, `shortRootOneGenSubgroup`, `weylSwapOne`, and `elementaryHyperbolicGroup_eq_rankOneGenSubgroup` / `elementaryHyperbolicGroup_eq_shortRootOneGenSubgroup`.
3. **Integral and Gaussian-integer hyperbolic witnesses**: odd orthogonal spaces over `ℤ` (`d = 1` and `d = 2`), the symplectic plane over `ℤ` (`U₂(ℤ, L_{0,max}) ≃* SL₂(ℤ)`), and twisted Gaussian-integer hyperbolic space (`B₀ = (1 - i)`).

**Main declarations**

- `PaperLib.OddUnitary.hypSpaceParam_max`, `PaperLib.OddUnitary.oddHyperbolicGroup_max_eq_isometryGroup`
- `PaperLib.OddUnitary.esdTransvection_hypBasis_inl_zero`, `PaperLib.OddUnitary.esdTransvection_hypBasis_inr_zero`, `PaperLib.OddUnitary.esdTransvection_hypBasis_inr_zero_comm`
- `PaperLib.OddUnitary.rankOneGenSubgroup`, `PaperLib.OddUnitary.shortRootOneGenSubgroup`, `PaperLib.OddUnitary.weylSwapOne`, `PaperLib.OddUnitary.elementaryHyperbolicGroup_eq_rankOneGenSubgroup`, `PaperLib.OddUnitary.elementaryHyperbolicGroup_eq_shortRootOneGenSubgroup`
- `PaperLib.OddUnitary.intOrthWitnessOne`, `PaperLib.OddUnitary.intOrthWitnessTwo`, `PaperLib.OddUnitary.sympPlaneMatrixEquivSL2`, `PaperLib.OddUnitary.sympPlaneWitnessOne`, `PaperLib.OddUnitary.sympPlaneWitnessTwo`, `PaperLib.OddUnitary.gaussianTwistWitnessOne`, `PaperLib.OddUnitary.gaussianTwistWitnessTwo`

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Petrov 2005](https://doi.org/10.1007/s10958-005-0372-z), *Odd Unitary Groups*


### Anisotropic Hermitian Spaces, Orthomodular Spaces, Closed Subspaces, and Projective Orthosets

`PaperLib.LinearAlgebra.SesquilinearForm.OrthomodularSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/OrthomodularSpace.lean) · 91 public theorems · 14 definitions · 768 lines

For a `*`-ring (or division `*`-ring) `K` and a right `K`-module `H` (`Module Kᵐᵒᵖ H`) equipped with `h : TauCeti.StarHermitianForm K H`, develops `OrthomodularSpace.IsAnisotropic`, `perpSubmodule`, `IsClosedSubmodule`, `IsOrthomodular`, `IsOrthomodular.orthoProj`, `ClosedSubspace` (complete ortholattice, `spanSingleton`, `isACLattice`, Husimi equivalence `completeOrthomodularLattice_iff_isOrthomodular`), and `Projective h han` (`isPointClosed_projective`, `isIrreducible_projective`, `closedSubspaceOrderIsoOrthoClosed`, `isProductIrreducible_closedSubspace`, and `congrOfSemilinearEquiv`).

**Public declarations** (extracted from source; the module docstring lists none)

`apply_eq_zero_comm`, `IsAnisotropic`, `isAnisotropic_iff`, `IsAnisotropic.self_ne_zero`, `IsAnisotropic.eq_zero_of_forall_apply_eq_zero`, `isAnisotropic_neg_iff`, `perpSubmodule`, `mem_perpSubmodule_iff`, `perpSubmodule_anti`, `subset_perpSubmodule_perpSubmodule`, `le_perpSubmodule_perpSubmodule`, `perpSubmodule_perpSubmodule_perpSubmodule`, `perpSubmodule_empty`, `perpSubmodule_bot`, `perpSubmodule_univ_of_isAnisotropic`, `perpSubmodule_union`, `perpSubmodule_sup`, `IsClosedSubmodule`, `isClosedSubmodule_iff`, `isClosedSubmodule_perpSubmodule`, `isClosedSubmodule_top`, `isClosedSubmodule_bot_of_isAnisotropic`, `isClosedSubmodule_sInf`, `isClosedSubmodule_inf`, `inf_perpSubmodule_eq_bot_of_isAnisotropic`, `IsOrthomodular`, `isOrthomodular_iff`, `IsOrthomodular.isAnisotropic`, `IsOrthomodular.sup_perp_eq_top`, `isOrthomodular_neg_iff`, `ClosedSubspace`, `toSubmodule_injective`, `ext`, `mem_toSubmodule_iff`, `coe_toSubmodule`, `perpSubmodule_perpSubmodule`, `isClosedSubmodule`, `complOp`, `toSubmodule_compl`, `mem_compl_iff` …

**Sources**: [Gross 1979](https://doi.org/10.1007/978-1-4757-1454-8), *Quadratic Forms in Infinite Dimensional Vector Spaces*; [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*; [Kalmbach 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Birkhoff & von Neumann 1936](https://doi.org/10.2307/1968621), *The Logic of Quantum Mechanics*


### Piron–Maeda–Maeda and Solèr Representation Theorems for Orthomodular Spaces

`PaperLib.LinearAlgebra.SesquilinearForm.PironSoler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/PironSoler.lean) · 13 public theorems · 1 definitions · 666 lines

Establishes the two classical representation pillars characterizing orthomodular spaces and classical Hilbert spaces over `ℝ`, `ℂ`, and `ℍ[ℝ]`, together with bidirectional equivalences, projective-orthoset corollaries, witnesses, and hypothesis-sharpness counterexamples:

1. **Maeda–Maeda / Piron representation (`OrthomodularSpace.maeda_maeda_representation`)**: every complete, product-irreducible, AC orthomodular lattice `L` of height at least `4` is ortholattice-isomorphic to `ClosedSubspace h hom.isAnisotropic` for some orthomodular space `(K, H, h)` over an associative division `*`-ring `K` (F. Maeda & S. Maeda, *Theory of Symmetric Lattices*, Springer-Verlag, 1970, Theorems 34.2 & 34.5; C. Piron, *Helv. Phys. Acta* 37, 1964, 439–468).
2. **Solèr's theorem (`OrthomodularSpace.soler_orthomodular_hilbert`)**: every orthomodular space `(K, H, h)` over a division `*`-ring `K` admitting an infinite sequence of nonzero pairwise orthogonal vectors of equal length satisfies `K ≃⋆+* k.Carrier` for `k ∈ {ℝ, ℂ, ℍ[ℝ]}` (`StarAlgebra.RealDivKind`) and is semilinearly isomorphic to `lp (fun _ : ι ↦ k.Carrier) 2` for an infinite index type `ι`, intertwining `h` with `±φ ∘ hilbertForm k ι` (M. P. Solèr, *Commun. Algebra* 23, 1995, 219–243, Theorem 1).
3. **Corollaries, witnesses, and hypothesis-sharpness counterexamples**:
- Bidirectional Maeda–Maeda characterization (`closedSubspace_complete_irreducible_ac_oml_iff`) and projective-orthoset coordinatization (`exists_projective_orthoEquiv_of_isPointClosed`).
- Set-based formulation (`soler_orthomodular_hilbert_of_infinite_set`) and projective-orthoset consequence (`exists_hilbert_projective_of_equal_length`) of Solèr's theorem.
- Witnesses (`hilbertForm_fin4_maeda_maeda_witness`, `hilbertForm_nat_soler_witness`) and sharpness counterexamples dropping product irreducibility (`set_fin4_not_closedSubspace_sharpness`), dropping the `±` sign disjunction (`neg_hilbertForm_nat_soler_sign_sharpness`), and dropping infiniteness of the equal-length orthogonal family (`pi_rat_fin4_soler_infinite_sharpness`).

**Main declarations**

- `OrthomodularSpace.maeda_maeda_representation`
- `OrthomodularSpace.soler_orthomodular_hilbert`
- `OrthomodularSpace.exists_equalLength_seq_iff_infinite_set`
- `OrthomodularSpace.projective_orthoEquiv_hilbertForm_of_addEquiv`
- `OrthomodularSpace.closedSubspace_complete_irreducible_ac_oml_iff`
- `OrthomodularSpace.exists_projective_orthoEquiv_of_isPointClosed`
- `OrthomodularSpace.soler_orthomodular_hilbert_of_infinite_set`
- `OrthomodularSpace.exists_hilbert_projective_of_equal_length`
- `OrthomodularSpace.hilbertForm_fin4_maeda_maeda_witness`
- `OrthomodularSpace.set_fin4_not_closedSubspace_sharpness`
- `OrthomodularSpace.hilbertForm_nat_soler_witness`
- `OrthomodularSpace.neg_hilbertForm_nat_soler_sign_sharpness`
- `OrthomodularSpace.pi_rat_fin4_soler_infinite_sharpness`

**Sources**: [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*; [Piron 1964](https://doi.org/10.5169/seals-113494), *Axiomatique quantique*; [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of Hilbert spaces by orthomodular spaces*; [Holland 1995](https://doi.org/10.1090/s0273-0979-1995-00593-8), *Orthomodularity in infinite dimensions; a theorem of M. Solèr*; [Kalmbach 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Varadarajan 1968](https://doi.org/10.1007/978-1-4615-7706-5), *Geometry of Quantum Theory*


### Orthocomplement Polarity and Birkhoff–von Neumann Hermitian Symmetrization

`PaperLib.LinearAlgebra.SesquilinearForm.PolarityHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/PolarityHermitian.lean) · 2 public theorems · 8 definitions · 946 lines

Given a complete orthomodular AC lattice `L` and a line-preserving bijection `Φ : Order.Orthoset.AtomOrthoset L ≃ Projectivization Kᵐᵒᵖ H` onto the projective space of a right `K`-vector space `H` over a division ring `K`, we realize elements of `L` as right `K`-submodules of `H`, construct the left `K`-submodule of dual annihilators of polarity hyperplanes, prove that polarity induces a collineation onto its projectivization, and (for `3 ≤ Module.rank Kᵐᵒᵖ H`) apply the Fundamental Theorem of Projective Geometry and Birkhoff–von Neumann symmetrization to produce a `StarRing K` structure and an orthomodular `*`-Hermitian form `h` with `L ≃ₒ⊥ OrthomodularSpace.ClosedSubspace h hom.isAnisotropic`.

**Main definitions**

- `PaperLib.OrthomodularSpace.submoduleOfLatticeElem`: right `K`-submodule `{0} ∪ {v ≠ 0 | Φ⁻¹([v]) ≤ x}` of `H` associated to `x : L`.
- `PaperLib.OrthomodularSpace.dualAnnihilatorSubmodule`: left `K`-submodule of `H →ₗ[Kᵐᵒᵖ] K` spanned by right `K`-linear functionals annihilating polarity hyperplanes `M(Φ⁻¹(q)ᶜ)`.

**Main results**

- `PaperLib.OrthomodularSpace.exists_starHermitianForm_of_coordinatization`: when `3 ≤ Module.rank Kᵐᵒᵖ H`, constructs a `StarRing K` involution and an orthomodular `*`-Hermitian form `h : TauCeti.StarHermitianForm K H` together with an ortholattice isomorphism `L ≃ₒ⊥ OrthomodularSpace.ClosedSubspace h hom.isAnisotropic`.
- `PaperLib.OrthomodularSpace.exists_orthomodular_closedSubspace_iso`: every complete, product-irreducible, orthomodular AC lattice `L` of height `≥ 4` is ortholattice-isomorphic to `OrthomodularSpace.ClosedSubspace h hom.isAnisotropic` for some orthomodular space `(K, H, h)`.

**Sources**: [Birkhoff & von Neumann 1936](https://doi.org/10.2307/1968621), *The Logic of Quantum Mechanics*; [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*


### Positive Definite Sesquilinear Forms, the Cauchy–Schwarz Inequality, and Induced Seminorms

`PaperLib.LinearAlgebra.SesquilinearForm.PosDef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/PosDef.lean) · 70 public theorems · 5 definitions · 765 lines

Flags: 1 formalization caveat

This module develops strict positive definiteness (`LinearMap.IsPosDef`) for `σ`-sesquilinear forms `B : M →ₛₗ[σ] M →ₗ[R] R` over preordered and partially ordered commutative semirings and star rings, bridges positive definiteness to `TauCeti`'s balanced forms (`LinearMap.balance`) and Gram matrices (`Matrix.PosDef`, `Matrix.toLinearMapₛₗ₂`), and establishes over `RCLike` fields (`ℝ` and `ℂ` with `ComplexOrder`) diagonal reality, the sesquilinear Cauchy–Schwarz inequality, coincidence of the isotropic cone with the left and right radicals, positive definite descent to `TauCeti`'s left numerical quotient (`TauCeti.LeftNumericalQuotient`), the induced `Seminorm 𝕜 M`, and nontrivial complex separation witnesses on `Fin 2 → ℂ`.

**Main declarations**

- `LinearMap.IsPosDef`, `LinearMap.isPosDef_iff`: strict positive definiteness `B.IsSymm ∧ ∀ x ≠ 0, 0 < B x x` for `σ`-sesquilinear forms over `[Preorder R]`.
- `LinearMap.IsPosDef.isPosSemidef`, `LinearMap.IsPosDef.apply_self_eq_zero_iff`, `LinearMap.isPosDef_iff_isPosSemidef_and_eq_zero`, `LinearMap.IsPosDef.separatingLeft`, `LinearMap.IsPosDef.separatingRight`, `LinearMap.IsPosDef.nondegenerate`, `LinearMap.IsPosDef.ker_eq_bot`, `LinearMap.IsPosDef.ker_flip_eq_bot`: anisotropy, two-sided point separation, and nondegeneracy of positive definite forms.
- `LinearMap.IsPosDef.domRestrict`, `LinearMap.IsPosDef.compl₁₂_of_injective`, `LinearMap.IsPosDef.comp_compl₂_of_injective`, `LinearMap.IsPosDef.add_isPosSemidef`, `LinearMap.IsPosSemidef.add_isPosDef`, `LinearMap.IsPosDef.add`, `LinearMap.IsPosDef.smul_of_pos`, `LinearMap.IsPosDef.balance`: convex cone and functorial closure properties, including `TauCeti` star-semilinear balancing.
- `LinearMap.isPosDef_iff_posDef_toMatrix`, `Matrix.isPosDef_toLinearMapₛₗ₂_one`: equivalence between `LinearMap.IsPosDef` and `Matrix.PosDef` of the Gram matrix in any finite basis, and positive definiteness of the orthonormal-basis form `Matrix.toLinearMapₛₗ₂ (starRingEnd R) b b 1`.
- `LinearMap.IsPosSemidef.im_apply_self_eq_zero`, `LinearMap.IsPosSemidef.coe_re_apply_self`, `LinearMap.IsPosSemidef.re_apply_self_nonneg`, `LinearMap.IsPosDef.re_apply_self_pos`, `LinearMap.IsPosSemidef.star_mul_self_le`, `LinearMap.IsPosSemidef.norm_sq_apply_le`, `LinearMap.IsPosSemidef.norm_apply_le_sqrt`: diagonal reality and sesquilinear Cauchy–Schwarz inequalities over `[RCLike 𝕜]`.
- `LinearMap.IsPosSemidef.apply_self_eq_zero_iff_mem_ker`, `LinearMap.IsPosSemidef.apply_self_eq_zero_iff_mem_leftRadical`, `LinearMap.IsPosSemidef.apply_self_eq_zero_iff_mem_rightRadical`, `LinearMap.IsPosSemidef.apply_self_eq_zero_tfae`, `LinearMap.IsPosSemidef.nondegenerate_iff_isPosDef`, `LinearMap.IsPosSemidef.isPosDef_reflNumericalForm`: four-way isotropic radical equivalence and positive definite descent of `LinearMap.IsRefl.reflNumericalForm` (imported alongside `LinearMap.IsRefl.leftRadical_eq_rightRadical` from `PaperLib.LinearAlgebra.SesquilinearForm.Reduction`) to `TauCeti.LeftNumericalQuotient B`.
- `LinearMap.IsPosSemidef.sesqSeminorm`, `LinearMap.IsPosSemidef.sesqSeminorm_eq_zero_iff`, `LinearMap.IsPosSemidef.setOf_sesqSeminorm_eq_zero_eq_ker`, `LinearMap.IsPosSemidef.setOf_sesqSeminorm_eq_zero_eq_leftRadical`, `LinearMap.IsPosSemidef.sesqSeminorm_eq_zero_iff_eq_zero_of_isPosDef`, `LinearMap.IsPosSemidef.setOf_sesqSeminorm_eq_zero_eq_singleton_iff_isPosDef`: the `𝕜`-seminorm `x ↦ √(re (B x x))` and its kernel/point-separation dictionary.
- `LinearMap.stdHermitianFinTwo`, `LinearMap.rankOneHermitianFinTwo`, `LinearMap.lorentzHermitianFinTwo`: explicit complex witnesses on `Fin 2 → ℂ` separating `IsPosDef`, `IsPosSemidef`, and `IsSymm` (with non-subspace isotropic cone).

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Axler 2014](https://doi.org/10.1007/978-3-319-11080-6), *Linear Algebra Done Right*


### Synthetic Projective Geometry and Coordinatization of AC Orthomodular Lattices

`PaperLib.LinearAlgebra.SesquilinearForm.ProjectiveCoordinatization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/ProjectiveCoordinatization.lean) · 5 public theorems · 24 definitions · 1,461 lines

Establishes projective coordinatization for complete, product-irreducible, atomistic orthomodular lattices with the covering property (AC) of height at least `4`: bilateral semimodularity and complement covering reversal, irreducibility of the synthetic projective geometry on atoms, Spatial Desargues on the affine complement of a coatom hyperplane, and line-isomorphism of the atom space with `Projectivization Kᵐᵒᵖ H` over the trace-endomorphism division ring `K` (`4 ≤ rank`).

**Main results**

- `PaperLib.OrthomodularSpace.isUpperModularLattice_of_isACLattice`
- `PaperLib.OrthomodularSpace.covBy_compl_iff`
- `PaperLib.OrthomodularSpace.isLowerModularLattice_of_oml_isACLattice`
- `PaperLib.OrthomodularSpace.atomProjectiveGeometry`
- `PaperLib.OrthomodularSpace.isIrreducible_atomProjectiveGeometry`
- `PaperLib.OrthomodularSpace.exists_projective_coordinatization`

**Sources**: [Piron 1964](https://doi.org/10.5169/seals-113494), *Axiomatique quantique*; [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*


### Numerical Quotient Rank Duality, Sesquilinear Coisotropic Reduction, and Laurent Specialization

`PaperLib.LinearAlgebra.SesquilinearForm.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/Reduction.lean) · 61 public theorems · 11 definitions · 918 lines

This module connects left and right numerical quotients of asymmetric sesquilinear pairings to orthogonal codimension, Marsden--Weinstein--Meyer subquotient reduction of reflexive sesquilinear maps, and specialization of $q$-sesquilinear forms over Laurent polynomial rings $R[T; T^{-1}]$.

**Main declarations**

- `LinearMap.IsRefl.leftRadical_eq_rightRadical`, `LinearMap.IsRefl.nondegenerate_iff_separatingLeft_sesq`, `LinearMap.IsRefl.nondegenerate_iff_separatingRight_sesq`, `LinearMap.IsRefl.leftEquivRightNumericalQuotient`, `LinearMap.IsRefl.reflNumericalForm`, `LinearMap.IsRefl.numericalPairing_leftEquivRightNumericalQuotient`, `LinearMap.IsRefl.isRefl_reflNumericalForm`, `LinearMap.IsRefl.nondegenerate_reflNumericalForm`, `LinearMap.IsAlt.isAlt_reflNumericalForm`, `LinearMap.IsSymm.isSymm_reflNumericalForm`, `LinearMap.IsNonneg.isNonneg_reflNumericalForm`, `LinearMap.IsPosSemidef.isPosSemidef_reflNumericalForm`: reflexive radical equality, one-sided nondegeneracy equivalences for general sesquilinear maps, canonical left-to-right numerical quotient equivalence, and descended reflexive numerical quotient form.
- `LinearMap.nondegenerate_upperTriBilinFinTwo`, `LinearMap.leftRadical_upperTriBilinFinTwo`, `LinearMap.rightRadical_upperTriBilinFinTwo`, `LinearMap.not_isRefl_upperTriBilinFinTwo`, `LinearMap.exists_leftRadical_eq_rightRadical_and_not_isRefl`, `LinearMap.exists_leftRadical_eq_rightRadical_and_not_isRefl_rat`: sharpness counterexamples via `LinearMap.BilinForm.upperTriBilinFinTwo` on `Fin 2 → R` (`ℤ`, `ℚ`) showing `leftRadical B = rightRadical B` does not imply `B.IsRefl`.
- `TauCeti.finrank_leftNumericalQuotient_eq_finrank_rightNumericalQuotient`, `TauCeti.finrank_add_finrank_rightRadical_eq`: asymmetric numerical rank equality $\dim_K(L / \mathrm{rad}_L(b)) = \dim_K(M / \mathrm{rad}_R(b))$ and $\dim_K L + \dim_K \mathrm{rad}_R(b) = \dim_K M + \dim_K \mathrm{rad}_L(b)$, plus an asymmetric conjugate-linear witness on `(Fin 2 → ℂ) × (Fin 3 → ℂ)`.
- `Submodule.finrank_add_finrank_orthogonalBilin_sesq`, `Submodule.orthogonalBilin_flip_orthogonalBilin_sesq`, `LinearMap.IsRefl.orthogonalBilin_orthogonalBilin_sesq`: sesquilinear orthogonal codimension identity $\dim_K W + \dim_K W^\perp = \dim_K V$ and double-orthogonal involutions.
- `LinearMap.SesqReduced`, `LinearMap.sesqReducedMk`, `LinearMap.IsRefl.sesqReducedForm`, `LinearMap.IsRefl.nondegenerate_sesqReducedForm`, `LinearMap.finrank_sesqReduced_add_finrank_add_finrank_inf`, `LinearMap.finrank_sesqReduced_add_two_mul_finrank_of_isotropic`, `LinearMap.subsingleton_sesqReduced_iff_of_isotropic`, `LinearMap.eq_orthogonalBilin_iff_isotropic_and_two_mul_finrank`: Marsden--Weinstein--Meyer sesquilinear subquotient reduction $W^\perp / (W \cap W^\perp)$, nondegeneracy for arbitrary subspaces $W$, dimension formulas, Lagrangian characterization, and `Fin 2 → ℂ` witnesses.
- `LinearMap.map_mk_leftRadical_le_leftRadical_laurentSpecialize`, `LinearMap.map_mk_rightRadical_le_rightRadical_laurentSpecialize`, `LinearMap.laurentSpecializeLeftNumericalMap`, `LinearMap.laurentSpecializeRightNumericalMap`, `LinearMap.laurentSpecialize_swap_of_invert_eq`, `LinearMap.IsSymm.isSymm_laurentSpecialize`, `LinearMap.isSymm_laurentSpecialize_one_of_odd_shift`, `LinearMap.laurentSpecialize_neg_one_swap_of_odd_shift`: radical inclusions, surjective numerical quotient maps, and $q$-shifted parity symmetry under Laurent specialization, with `ℤ[T; T⁻¹]` witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Gohberg, Lancaster & Rodman 2005](https://doi.org/10.1007/b137517), *Indefinite Linear Algebra and Applications*


### Congruence Diagonalization of `σ`-Hermitian Matrices and Gram Differences

`PaperLib.LinearAlgebra.SesquilinearForm.SigmaHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/SigmaHermitian.lean) · 96 public theorems · 9 definitions · 1,005 lines

This module develops matrix theory for `σ`-Hermitian matrices over rings and fields in arbitrary characteristic, bridging `PaperLib.LinearAlgebra.SesquilinearForm.EpsilonHermitian` with block-partitioned matrix rank factorization and finite-field Galois norm surjectivity:

1. **`σ`-conjugate transpose, `σ`-Hermitian matrices, and congruence (`Matrix.sigmaConjTranspose`, `Matrix.IsSigmaHermitian`, `Matrix.hermitianAddSubgroup`, `Matrix.hermitianSubmodule`, `Matrix.sigmaCongruence`)**: additive and fixed-subfield submodule structure of `σ`-Hermitian matrices, congruence permanence, and rank invariance under unit congruence.
2. **Hermitian quadratic evaluation (`Matrix.hermitianFormEval`)**: evaluation `w ↦ (σ ∘ w) ⬝ᵥ (h *ᵥ w)`, membership in the fixed subfield `σ.eqLocusField (RingHom.id E)` when `σ` is involutive and `h` is `σ`-Hermitian, congruence covariance, and diagonal polarization bridges when `σ ≠ RingHom.id E`.
3. **Rank-one Hermitian matrices and Gram matrices (`Matrix.rankOneHermitian`, `Matrix.hermitianGram`)**: trace duality `(rankOneHermitian σ u * A).trace = (σ ∘ u) ⬝ᵥ (A *ᵥ u)`, congruence invariance, rank determination, and decomposition of Gram matrices into sums of rank-one `σ`-Hermitian matrices.
4. **Characteristic-free Gram and disjoint-span difference ranks (`Matrix.hermitianGram_sub_eq_fromCols_mul`, `Matrix.rank_hermitianGram_of_rank_eq_card`, `Matrix.rank_hermitianGram_sub`, `Matrix.rank_hermitianGram_sub_eq_two_mul`)**: block-diagonal factorization `hermitianGram σ M₁ - hermitianGram σ M₂ = [M₁ M₂] * block(I, -I) * [M₁ M₂]ᴴ[σ]` and exact rank `|r₁| + |r₂|` (in particular `2 * |r|`) whenever `M₁, M₂` have full column rank and disjoint column spaces, valid in every characteristic including characteristic `2`.
5. **Canonical congruence diagonalization over finite fields (`Matrix.canonicalHermitianProj`, `Matrix.exists_sigmaCongruence_eq_canonicalHermitianProj`)**: combining orthogonal diagonalization (`LinearMap.IsSymm.exists_isOrthoᵢ_finBasis_of_ne_id`) with finite-field norm surjectivity over `σ.eqLocusField (RingHom.id E)` to bring every `σ`-Hermitian matrix with `σ` involutive and `σ ≠ RingHom.id E` to `diag(I_k, 0_{n-k})` (`k = h.rank`) by unit congruence, together with nontrivial `Fin 2` witnesses over `GaloisField 2 2`.

**Main declarations**

- `Matrix.sigmaConjTranspose`: `σ`-conjugate transpose `(A.map σ)ᵀ`.
- `Matrix.IsSigmaHermitian`: predicate `A.sigmaConjTranspose σ = A`.
- `Matrix.hermitianAddSubgroup`, `Matrix.hermitianSubmodule`: additive subgroup and `σ.eqLocusField (RingHom.id E)`-submodule of `σ`-Hermitian matrices.
- `Matrix.sigmaCongruence`, `Matrix.IsSigmaHermitian.sigmaCongruence`, `Matrix.rank_sigmaCongruence_of_isUnit`: `σ`-congruence `Pᴴ[σ] * h * P`, permanence of `σ`-Hermiticity, and rank preservation under unit congruence.
- `Matrix.hermitianFormEval`, `Matrix.hermitianFormEval_mem_eqLocusField`, `Matrix.hermitianFormEval_sigmaCongruence`: quadratic form evaluation, fixed-subfield membership, and congruence covariance.
- `Matrix.rankOneHermitian`, `Matrix.trace_rankOneHermitian_mul`, `Matrix.hermitianGram`, `Matrix.hermitianGram_eq_sum_rankOneHermitian`: rank-one `σ`-Hermitian matrices, trace duality, and Gram matrices.
- `Matrix.hermitianGram_sub_eq_fromCols_mul`, `Matrix.rank_hermitianGram_of_rank_eq_card`, `Matrix.rank_hermitianGram_sub`, `Matrix.rank_hermitianGram_sub_eq_two_mul`: characteristic-free Gram and disjoint-span Gram-difference rank theorems.
- `Matrix.canonicalHermitianProj`, `Matrix.exists_sigmaCongruence_eq_canonicalHermitianProj`: canonical diagonal projector `diag(I_k, 0_{n-k})` and finite-field congruence diagonalization.
- `Matrix.exists_isSigmaHermitian_fin_two_galoisField_two_two`, `Matrix.exists_not_isSigmaHermitian_fin_two`: characteristic-`2` positive and negative witnesses.

**Sources**: [Wan 1996](https://doi.org/10.1142/3080), *Geometry of Matrices*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Skewly-Linked Neutral Subspaces and the Four-Block Witt Splitting

`PaperLib.LinearAlgebra.SesquilinearForm.SkewlyLinked` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/SkewlyLinked.lean) · 26 public theorems · 3 definitions · 978 lines

Skewly-linked pairs of totally isotropic (neutral) subspaces for sesquilinear maps, biorthogonal bases and dimension equality over $\mathbb{C}$, radical complement nondegeneracy, and the Gohberg--Lancaster--Rodman four-block Witt splitting of a finite-dimensional nondegenerate complex Hermitian space relative to an arbitrary subspace. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Submodule.IsSkewlyLinked`: predicate expressing that two submodules $U, W \le M_0$ are totally isotropic for a $(\sigma, \sigma')$-sesquilinear map $B$ and that $B|_{U \times W}$ is left- and right-separating.
- `PaperLib.Submodule.IsSkewlyLinked.biorthogonalBasis`: unique $\mathbb{C}$-basis of $W$ biorthogonal to a given finite $\mathbb{C}$-basis of $U$ when $U, W$ are skewly linked.

**Main results**

- `PaperLib.Submodule.isSkewlyLinked_iff`, `PaperLib.Submodule.isSkewlyLinked_iff_inf_orthogonalBilin_eq_bot`: characterizations of skewly-linked submodules, including via trivial intersections $U \sqcap W^\perp = \bot = W \sqcap U^\perp$ under reflexivity.
- `PaperLib.Submodule.IsSkewlyLinked.inf_eq_bot`, `PaperLib.Submodule.IsSkewlyLinked.disjoint`, `PaperLib.Submodule.IsSkewlyLinked.nondegenerate_domRestrict_sup`: disjointness and nondegeneracy on $U \sqcup W$ under reflexivity.
- `PaperLib.Submodule.IsSkewlyLinked.finrank_eq`, `PaperLib.Submodule.IsSkewlyLinked.existsUnique_biorthogonal_basis`: complex dimension equality $\mathrm{finrank}_{\mathbb{C}}\, U = \mathrm{finrank}_{\mathbb{C}}\, W$ and unique biorthogonal basis $B(b_{U, i}, b_{W, j}) = \delta_{i j}$.
- `PaperLib.Submodule.isSkewlyLinked_span_singleton_iff`: line criterion for complex lines `ℂ ∙ u` and `ℂ ∙ w`.
- `PaperLib.LinearMap.IsRefl.nondegenerate_domRestrict_of_inf_orthogonalBilin_compl`: radical complement $M_1$ of $M := N \sqcap N^\perp$ in $N$ satisfies $M_1 \le M^\perp$ and has nondegenerate restriction.
- `PaperLib.LinearMap.IsSymm.exists_isSkewlyLinked_le_orthogonalBilin`, `PaperLib.LinearMap.IsSymm.four_subspace_witt_splitting`, `PaperLib.LinearMap.IsSymm.exists_four_block_witt_basis`: Gram half-correction construction of a skewly-linked partner $M_2 \le M_1^\perp$ to $M$, four-summand Witt decomposition $V = M \oplus M_1 \oplus M_2 \oplus M_3$, and adapted four-block Gram matrix representation.
- `PaperLib.LinearMap.exists_disjoint_isTotallyIsotropic_not_isSkewlyLinked_fin_four`: orthogonal-isotropic sharpness counterexample on `Fin 4 → ℂ`.

**Sources**: [Bognár 1974](https://doi.org/10.1007/978-3-642-65567-8), *Indefinite Inner Product Spaces*; [Gohberg, Lancaster & Rodman 2005](https://doi.org/10.1007/b137517), *Indefinite Linear Algebra and Applications*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Solèr's Characterization of Classical Hilbert Spaces Among Orthomodular Spaces

`PaperLib.LinearAlgebra.SesquilinearForm.SolerOrthomodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/SolerOrthomodular.lean) · 2 public theorems · 5 definitions · 938 lines

Completes the proof of Solèr's theorem characterizing infinite-dimensional classical Hilbert spaces over `ℝ`, `ℂ`, and `ℍ[ℝ]` (`StarAlgebra.RealDivKind`) among orthomodular spaces `(K, H, h)` over an associative division `*`-ring `K` admitting an infinite sequence of nonzero pairwise orthogonal vectors of equal self-pairing.

**Main results**

- `PaperLib.OrthomodularSpace.exists_realDivKind_starRingEquiv`: Frobenius `*`-ring classification `k.Carrier ≃⋆+* K` for `k ∈ {ℝ, ℂ, ℍ[ℝ]}`.
- `PaperLib.OrthomodularSpace.exists_hilbertForm_iso_of_equalLength`: full Solèr Hilbert-space isomorphism `lp (fun _ : ι ↦ k.Carrier) 2 ≃+ H` intertwining `h` with `±φ ∘ hilbertForm k ι`.

**Sources**: [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of Hilbert spaces by orthomodular spaces*; [Prestel 1995](https://doi.org/10.1007/bf02567991), *On Solèr's characterization of Hilbert spaces*; [Holland 1995](https://doi.org/10.1090/s0273-0979-1995-00593-8), *Orthomodularity in infinite dimensions; a theorem of M. Solèr*


### Archimedean Completeness and Centrality of Self-Adjoint Scalars

`PaperLib.LinearAlgebra.SesquilinearForm.SolerRealCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/SolerRealCenter.lean) · 1 public theorems · 6 definitions · 1,199 lines

Shows that in any orthomodular space `(K, H, h)` over a division `*`-ring `K` admitting an `h`-orthonormal sequence `e : ℕ → H`, the self-adjoint scalars `{s : K | star s = s}` are central in `K` and isomorphic as a ring to `ℝ`, with positive cone `{s | star s = s} ∩ P` equal to `ℝ≥0` and two-term positivity `star a * a + star b * b = 0 → a = 0 ∧ b = 0`.

**Main results**

- `PaperLib.OrthomodularSpace.exists_central_real_starAlg`: unique central `ι : ℝ →+* K` with image `{s : K | star s = s}`, positivity `0 ≤ r ↔ ι r ∈ P`, and two-term positivity.

**Sources**: [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of Hilbert spaces by orthomodular spaces*; [Prestel 1995](https://doi.org/10.1007/bf02567991), *On Solèr's characterization of Hilbert spaces*; [Holland 1995](https://doi.org/10.1090/s0273-0979-1995-00593-8), *Orthomodularity in infinite dimensions; a theorem of M. Solèr*


### Swap Isometry, Unilateral Shift, and Orthomodular Riesz–Fischer Theorem

`PaperLib.LinearAlgebra.SesquilinearForm.SolerRieszFischer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/SolerRieszFischer.lean) · 4 public theorems · 8 definitions · 1,051 lines

Develops the infinite orthogonal reflection, unilateral shift, represented positive cone, and Riesz–Fischer machinery for orthonormal sequences in orthomodular spaces `(K, H, h)` over an associative division `*`-ring `K`.

**Main definitions**

- `PaperLib.OrthomodularSpace.swapIsometry`: right `K`-linear `h`-isometry between `{x_n}⊥⊥` and `{y_n}⊥⊥` for mutually orthogonal sequences with equal diagonal self-pairings (`2 ≠ 0`).

**Main results**

- `PaperLib.OrthomodularSpace.unilateralShift_const_pairing_eq_zero`: `CharZero K`, positive-cone laws on `P = {h z z | z ∈ {e_n}⊥⊥}`, and unilateral shift obstruction `h (e n) q = c → c = 0`.
- `PaperLib.OrthomodularSpace.exists_rieszFischer_of_cone_bounded`: orthomodular Riesz–Fischer theorem and `16`-bound for cone-bounded commuting self-adjoint sequences.
- `PaperLib.OrthomodularSpace.rieszFischer_tail_bound`: `16 * δ ^ 2` cone bound on finite-rank remainders of Riesz–Fischer reconstructions.
- `PaperLib.OrthomodularSpace.gram_schmidt_cone_bound`: orthomodular cone Cauchy–Schwarz bound `(r ^ 2 : ℚ) - star (h u₁ u₂) * h u₁ u₂ ∈ P` for `u₁, u₂ ∈ {e_n}⊥⊥` bounded in `P` by `r > 0`.

**Sources**: [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of Hilbert spaces by orthomodular spaces*; [Prestel 1995](https://doi.org/10.1007/bf02567991), *On Solèr's characterization of Hilbert spaces*; [Holland 1995](https://doi.org/10.1090/s0273-0979-1995-00593-8), *Orthomodularity in infinite dimensions; a theorem of M. Solèr*


### Characteristic-Free Hermitian Witt's Extension Theorem and Unitary Transvections

`PaperLib.LinearAlgebra.SesquilinearForm.WittExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SesquilinearForm/WittExtension.lean) · 69 public theorems · 11 definitions · 1,347 lines

Sesquilinear isometric equivalences and isometry groups, characteristic-free Hermitian Witt cancellation and extension for involutive $\sigma \neq \mathrm{id}_K$ (including char $2$), unitary transvections $\tau_{v, a}(x) = x + a B(v, x) v$, and $\mathbb{F}_4$ $3$-transpositions. Characteristic-free orthogonal line splitting (`LinearMap.isCompl_span_singleton_orthogonalBilin`) and orthogonal diagonalization (`LinearMap.IsSymm.exists_isOrthoᵢ_finBasis_of_ne_id`) live in `PaperLib.LinearAlgebra.SesquilinearForm.EpsilonHermitian`, and `Submodule.IsTotallyIsotropic` lives in `PaperLib.LinearAlgebra.SesquilinearForm.IndefiniteHermitian`.

**Main declarations**

- `LinearMap.SesqIsometryEquiv`, `LinearMap.sesqProd`, `LinearMap.sesqIsometryGroup`, `LinearMap.specialSesqIsometryGroup`: bundled isometric equivalences, orthogonal sums, and groups.
- `RingHom.exists_add_map_eq_one_of_involutive`, `RingHom.exists_add_map_eq_of_map_eq`, `RingHom.exists_ne_zero_add_map_eq_zero`, `RingEquiv.involutive_coe_of_symm_eq`, `RingEquiv.coe_ne_id_iff`: characteristic-free trace surjectivity and trace-zero scalars.
- `LinearMap.sesqReflection`, `LinearMap.unitaryTransvection`, `LinearMap.unitaryTransvection_mem_sesqIsometryGroup`, `LinearMap.unitaryTransvection_mem_specialSesqIsometryGroup`, `LinearMap.mul_unitaryTransvection_inv`, `LinearMap.unitaryTransvection_smul_left`: Hermitian pseudo-reflections and unitary transvections.
- `LinearMap.finrank_add_finrank_orthogonalBilin`, `LinearMap.IsSymm.exists_sesqIsometryGroup_apply_eq_of_apply_self_ne_zero`, `LinearMap.IsSymm.exists_sesqIsometryGroup_apply_eq`, `LinearMap.IsSymm.exists_sesqIsometryGroup_extend`, `LinearMap.IsSymm.exists_sesqIsometryEquiv_extend_self`, `LinearMap.IsSymm.exists_sesqIsometryEquiv_extend`, `LinearMap.IsSymm.nonempty_sesqIsometryEquiv_orthogonalBilin`, `LinearMap.IsSymm.nonempty_sesqIsometryEquiv_of_sesqProd`: involutive orthogonal complement dimension law, Hermitian Witt cancellation, and extension. (Line splitting `LinearMap.isCompl_span_singleton_orthogonalBilin` and orthogonal diagonalization `LinearMap.IsSymm.exists_isOrthoᵢ_finBasis_of_ne_id` reside in `PaperLib.LinearAlgebra.SesquilinearForm.EpsilonHermitian`.)
- `LinearMap.stdHermitianFormF4`, `LinearMap.orderOf_unitaryTransvection_stdHermitianFormF4`, `LinearMap.unitaryTransvection_stdHermitianFormF4_eq_iff`, `LinearMap.commutator_unitaryTransvection_stdHermitianFormF4_eq_one_iff`, `LinearMap.orderOf_unitaryTransvection_stdHermitianFormF4_mul_pos_and_le_three`, `LinearMap.exists_char_two_sharpness_witness`: $\mathbb{F}_4$ $3$-transposition geometry and witnesses.

**Sources**: [Witt 1937](https://doi.org/10.1515/crll.1937.176.31), *Theorie der quadratischen Formen in beliebigen Körpern.*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*


