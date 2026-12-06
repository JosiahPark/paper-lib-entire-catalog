# Seifert Matrix

Area `PaperLib.KnotTheory.SeifertMatrix` of DeepMind's PaperLib: 8 modules, 535 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderConwaySymmetry/SeifertAlexanderConway` | 99 | Seifert Matrix S-Equivalence, Alexander–Conway Symmetry, and Genus Bounds |
| `ArfInvariant` | 52 | The Modulo-`2` Quadratic Enhancement, Gauss Sum, and Seifert Arf Invariant |
| `ConwayCoeff` | 64 | Reduced Conway Polynomial, Casson–Conway Invariant, and Levine's Realization Theorem |
| `FittingIdeal` | 55 | The Seifert Alexander Module and Higher Alexander Fitting Ideals |
| `IntersectionForm` | 90 | The Alternating Seifert Intersection Form, Symplectic Normal Form, and Knot Determinant |
| `Nonsingular` | 75 | Nonsingular Seifert Matrices, Tube-Compression Reduction, and Algebraic Monodromy |
| `Robertello` | 24 | The Levine–Robertello Arf Invariant Formula, Modulo-`8` Determinant Criterion, and Concordance |
| `TwoBridge` | 76 | Even Continued Fractions, Plumbed Seifert Matrices, and Signatures of Two-Bridge Knots |

### Seifert Matrix S-Equivalence, Alexander–Conway Symmetry, and Genus Bounds

`PaperLib.KnotTheory.SeifertMatrix.AlexanderConwaySymmetry.SeifertAlexanderConway` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/AlexanderConwaySymmetry/SeifertAlexanderConway.lean) · 99 public theorems · 4 definitions · 1,129 lines

Flags: 1 formalization caveat

This module develops a paper-independent API for Seifert matrix invariants of knots within `KnotTheory.BraidSeifertHomfly`, extending the canonical invariants `TauCeti.KnotTheory.alexander`, `Matrix.conwayPolynomial`, `Matrix.signature`, and `TauCeti.KnotTheory.tristramLevineSignature`, all proved under standard Lean axioms.

**Main definitions**

- `KnotTheory.BraidSeifertHomfly.seifertAlexanderPoly`: the normalized symmetric Alexander Laurent polynomial $\Delta_V(t) = t^{-\lfloor n/2 \rfloor} \det(t V - V^{\mathsf{T}})$.
- `KnotTheory.BraidSeifertHomfly.seifertKnotDet`: the knot determinant $|\Delta_V(-1)| = |\det(V + V^{\mathsf{T}})|$.
- `KnotTheory.BraidSeifertHomfly.IsIntegralKnotSeifert`: the knot Seifert matrix condition $\det(V - V^{\mathsf{T}}) = 1$.
- `KnotTheory.BraidSeifertHomfly.laurentSpan`: the degree span $\max(\mathrm{supp}\, p) - \min(\mathrm{supp}\, p)$ of a Laurent polynomial.

**Main theorems**

- `KnotTheory.BraidSeifertHomfly.seifertMatrix_sEquivalence_invariance`: simultaneous invariance of `seifertAlexanderPoly`, `Matrix.conwayPolynomial`, `seifertKnotDet`, `Matrix.signature`, `TauCeti.KnotTheory.tristramLevineSignature`, and `IsIntegralKnotSeifert` under $S$-equivalence, together with elementary congruence, `Fin`-enlargement, and mirror theorems.
- `KnotTheory.BraidSeifertHomfly.alexanderPoly_palindromic_evalOne_eq_one`: palindromic symmetry $\Delta_V(t^{-1}) = \Delta_V(t)$ and normalization $\Delta_V(1) = 1$, plus the odd positive determinant corollary `alexanderPoly_evalNegOne_odd_knotDet`.
- Connected-sum block-diagonal multiplicativity of `seifertAlexanderPoly`, `Matrix.conwayPolynomial`, `seifertKnotDet`, and additivity of real and Tristram–Levine signatures.
- `KnotTheory.BraidSeifertHomfly.laurentSpan_seifertAlexanderPoly_le`, `KnotTheory.BraidSeifertHomfly.seifertGenus_lower_bound`, and `KnotTheory.BraidSeifertHomfly.natDegree_conwayPolynomial_le`: Seifert genus lower bounds proved directly from the Leibniz expansion of the determinant.
- Explicit computations and sharpness witnesses for the unknot, trefoil, figure-eight knot, their connected sum, and non-equivalence separations.

**Literature-linked results**

- *theorem, exact match* — Palindromic symmetry Δ_V(t⁻¹) = Δ_V(t), normalization Δ_V(1) = 1, and oddness of the knot determinant for integral knot Seifert matrices. (2 declarations; Seifert 1935)
- *theorem, exact match* — Seifert's degree-span lower bound on Seifert genus: span(Δ_V) ≤ 2g for a 2g × 2g Seifert matrix. (2 declarations; Seifert 1935)
- *theorem, close match* — Unified S-equivalence invariance of Alexander polynomial, Conway polynomial, knot determinant, Murasugi signature, Tristram–Levine signatures, and the knot Seifert matrix condition. (3 declarations; Trotter 1962)
- *theorem, exact match* — S-equivalence invariance, connected-sum additivity, and mirror-negation of the Murasugi signature σ(V + Vᵀ). (3 declarations; Murasugi 1965)
- *theorem, exact match* — Congruence invariance and block-sum additivity of Tristram–Levine signatures. (2 declarations; Tristram 1969; Levine 1969)
- *theorem, exact match* — Congruence invariance, connected-sum multiplicativity, and genus degree bound for the Conway polynomial of a Seifert matrix. (3 declarations; Conway 1970; Kauffman 1981)

**Sources**: [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Trotter 1962](https://doi.org/10.2307/1970369), *Homology of Group Systems with Applications to Knot Theory*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Kauffman 1981](https://doi.org/10.1016/0040-9383(81)90017-3), *The Conway polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### The Modulo-`2` Quadratic Enhancement, Gauss Sum, and Seifert Arf Invariant

`PaperLib.KnotTheory.SeifertMatrix.ArfInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/ArfInvariant.lean) · 52 public theorems · 4 definitions · 661 lines

Flags: 1 formalization caveat

Reducing an integer square matrix `V : Matrix ι ι ℤ` modulo `2` turns the integer bilinear form `(x, y) ↦ xᵀ V y` into a quadratic enhancement `seifertModTwoQuad V` of the modulo-`2` skew-symmetric intersection pairing `seifertModTwoBilin V` on `ι → ZMod 2`. When `(V - Vᵀ).det` is odd, this modulo-`2` alternating space is nondegenerate and admits a symplectic basis, in which the Arf Gauss sum `seifertArfGaussSum V` evaluates to `(-1) ^ (∑ r, q_V(e_r) * q_V(f_r)) * 2 ^ g` and its strict negativity extracts the classical basis-independent Arf invariant `seifertArfInvariant V : ZMod 2`.

**Main declarations**

- `TauCeti.KnotTheory.seifertModTwoQuad`, `TauCeti.KnotTheory.seifertModTwoBilin`, `TauCeti.KnotTheory.seifertModTwoQuad_intCast`, `TauCeti.KnotTheory.seifertModTwoQuad_add`, `TauCeti.KnotTheory.isAlt_seifertModTwoBilin`: the modulo-`2` Seifert quadratic form and its alternating polar bilinear form.
- `TauCeti.KnotTheory.seifertArfGaussSum`, `TauCeti.KnotTheory.seifertArfInvariant`, `TauCeti.KnotTheory.sum_plane_arf_gauss`, `TauCeti.KnotTheory.seifertArfGaussSum_eq_of_toMatrix_eq_J`, `TauCeti.KnotTheory.seifertArfInvariant_eq_sum_symplecticBasis`, `TauCeti.KnotTheory.nondegenerate_seifertModTwoBilin_iff`, `TauCeti.KnotTheory.exists_symplecticBasis_seifertModTwoBilin`, `TauCeti.KnotTheory.seifertArfGaussSum_eq`: the Arf Gauss sum, Arf invariant, and symplectic basis evaluation.
- `TauCeti.KnotTheory.seifertArfGaussSum_fromBlocks_symm`, `TauCeti.KnotTheory.seifertArfInvariant_fromBlocks_symm`, `TauCeti.KnotTheory.seifertArfInvariant_fromBlocks_zero`, `TauCeti.KnotTheory.seifertArfGaussSum_enlargeColumn`, `TauCeti.KnotTheory.seifertArfInvariant_enlargeColumn`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.seifertArfInvariant_eq`: block-sum identities, unconditional enlargement formulas, and S-equivalence invariance.

**Literature-linked results**

- *theorem, exact match* — Basis-independent symplectic evaluation Arf(q_V) = ∑_r q_V(e_r) q_V(f_r) of the Arf invariant in any symplectic basis. (1 declaration; Arf 1941)
- *theorem, exact match* — Gauss-sum characterization ∑_{x ∈ F_2^{2g}} (-1)^{q(x)} = (-1)^{Arf(q)} 2^g of the Arf invariant over F_2. (2 declarations; Browder 1972)
- *theorem, exact match* — Quadratic polarization law, connected-sum additivity, and S-equivalence invariance of the knot Arf invariant. (3 declarations; Robertello 1965)

**Sources**: [Arf 1941](https://doi.org/10.1515/crll.1941.183.148), *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2. (Teil I.)*; [Browder 1972](https://doi.org/10.1007/978-3-642-50020-6), *Surgery on Simply-Connected Manifolds*; [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Reduced Conway Polynomial, Casson–Conway Invariant, and Levine's Realization Theorem

`PaperLib.KnotTheory.SeifertMatrix.ConwayCoeff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/ConwayCoeff.lean) · 64 public theorems · 7 definitions · 958 lines

Flags: 1 formalization caveat

This module develops the reduced Conway polynomial `Matrix.reducedConwayPolynomial`, the second Conway (Casson–Conway) coefficient `TauCeti.KnotTheory.cassonConwayCoeff`, division-free Laurent derivative formulas at `T = 1` and modulo-`16` determinant congruences at `T = -1`, and Levine's explicit `2g × 2g` block-tridiagonal realization theorem characterizing all Conway and Alexander polynomials of even-size knot Seifert matrices over arbitrary commutative rings.

**Main declarations**

- `Matrix.reducedConwayPolynomial`, `Matrix.comp_X_sq_reducedConwayPolynomial`, `Matrix.eval₂_C_T_sub_two_reducedConwayPolynomial`, `Matrix.conwayPolynomial_fromBlocks_zero`, `Matrix.coeff_zero_conwayPolynomial`, `Matrix.conwayPolynomial_enlargeColumn`: reduced Conway polynomial in `Z = X²`, block multiplicativity, constant-term determinant formula, and elementary enlargement invariance.
- `TauCeti.KnotTheory.cassonConwayCoeff`, `TauCeti.KnotTheory.cassonConwayCoeff_fromBlocks_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.cassonConwayCoeff_eq`, `TauCeti.KnotTheory.conwayPolynomial_stevedoreSeifertMatrix`: the Casson–Conway invariant `c₂`, S-equivalence invariance, connected-sum additivity, and concrete genus-one values on the trefoil (`1`), figure-eight (`-1`), and stevedore (`-2`).
- `TauCeti.KnotTheory.eval₂_one_derivative_alexander`, `TauCeti.KnotTheory.eval₂_one_derivative_derivative_alexander`, `TauCeti.KnotTheory.sixteen_dvd_eval₂_neg_one_alexander_sub`, `TauCeti.KnotTheory.eval₂_neg_one_alexander_modEq_sixteen`: Laurent derivative formulas at `T = 1` and modulo-`16` determinant congruences at `T = -1`.
- `TauCeti.KnotTheory.levineSeifertMatrix`, `TauCeti.KnotTheory.levineRealizationMatrix`, `TauCeti.KnotTheory.conwayPolynomial_levineSeifertMatrix`, `TauCeti.KnotTheory.exists_conwayPolynomial_eq_iff`, `TauCeti.KnotTheory.exists_alexander_eq_iff`: Levine's realization matrices and complete `iff` characterizations over any commutative ring.

**Literature-linked results**

- *theorem, exact match* — Substitution identity ∇̃_V(X²) = ∇_V(X) for even-size Seifert matrices and block-diagonal multiplicativity of the Conway polynomial. (2 declarations; Conway 1970; Kauffman 1981)
- *theorem, exact match* — S-equivalence invariance, connected-sum additivity, and modulo-16 evaluation congruence at T = -1 for the Casson–Conway coefficient c_2(V). (3 declarations; Kauffman 1981)
- *theorem, exact match* — Seifert–Levine realization theorem characterizing all Conway and symmetric Alexander polynomials with constant term / evaluation 1. (2 declarations; Levine 1966; Seifert 1935)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Kauffman 1981](https://doi.org/10.1016/0040-9383(81)90017-3), *The Conway polynomial*; [Levine 1966](https://doi.org/10.2307/1970459), *Polynomial Invariants of Knots of Codimension Two*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### The Seifert Alexander Module and Higher Alexander Fitting Ideals

`PaperLib.KnotTheory.SeifertMatrix.FittingIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/FittingIdeal.lean) · 55 public theorems · 19 definitions · 956 lines

Given a square matrix `V` indexed by a finite type `ι` over a commutative ring `R`, its Alexander presentation matrix `alexanderMatrix V = T • V - Vᵀ` over `Λ = R[T;T⁻¹]` presents the finitely generated `Λ`-module `SeifertAlexanderModule V = (ι → R[T;T⁻¹]) ⧸ LinearMap.range (alexanderMatrix V).mulVecLin`, whose Fitting ideals `alexanderFittingIdeal V k` form the sequence of higher Alexander (elementary) ideals `E_k(V) ⊆ R[T;T⁻¹]`. This module establishes their determinantal, Künneth, duality, enlargement, and `S`-equivalence invariance properties, and exhibits genus-two knot Seifert matrices separating `E₁` and `SEquivalent` from `alexander` and `conwayPolynomial`, all proved under standard Lean axioms.

**Main definitions**

- `TauCeti.KnotTheory.SeifertAlexanderModule`: cokernel of `alexanderMatrix V` over `R[T;T⁻¹]`.
- `TauCeti.KnotTheory.alexanderFittingIdeal`: the `k`-th Alexander Fitting ideal `E_k(V)`.
- `TauCeti.KnotTheory.seifertAlexanderModuleSubmatrixEquiv`, `TauCeti.KnotTheory.seifertAlexanderModuleCongrEquiv`, `TauCeti.KnotTheory.seifertAlexanderModuleNegEquiv`, `TauCeti.KnotTheory.seifertAlexanderModuleFromBlocksEquiv`, `TauCeti.KnotTheory.seifertAlexanderModuleEnlargeColumnEquiv`, `TauCeti.KnotTheory.seifertAlexanderModuleEnlargeRowEquiv`: `R[T;T⁻¹]`-linear equivalences under reindexing, invertible congruence, negation, block sum, and elementary enlargements.
- `TauCeti.KnotTheory.trefoilSumSeifertMatrix`, `TauCeti.KnotTheory.trefoilSumFinMatrix`, `TauCeti.KnotTheory.cyclicTrefoilSquareMatrix`: explicit genus-two Seifert matrices for `3₁ # 3₁` and Levine's cyclic module realization.

**Main results**

- `TauCeti.KnotTheory.alexanderFittingIdeal_eq_span_det_submatrix`: characterization of `E_k(V)` by `(|ι| - k) × (|ι| - k)` minors of `alexanderMatrix V`.
- `TauCeti.KnotTheory.exists_isUnit_det_mul_alexanderMatrix_enlargeColumn_mul`, `TauCeti.KnotTheory.exists_isUnit_det_mul_alexanderMatrix_enlargeRow_mul`: Smith block reductions `L * A_{Ṽ} * R' = A_V ⊕ I₂` of elementary enlargements over `R[T;T⁻¹]`.
- `TauCeti.KnotTheory.alexanderFittingIdeal_fromBlocks_zero`: Künneth formula for `E_k(V ⊕ W)`.
- `TauCeti.KnotTheory.map_invert_alexanderFittingIdeal`, `TauCeti.KnotTheory.alexanderFittingIdeal_transpose`, `TauCeti.KnotTheory.alexanderFittingIdeal_neg`: Laurent inversion, transpose, and negation symmetries for all `k : ℕ`.
- `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.nonempty_seifertAlexanderModule_linearEquiv`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.alexanderFittingIdeal_eq`: `S`-equivalence invariance of Seifert Alexander modules and all higher Fitting ideals.
- `TauCeti.KnotTheory.not_sEquivalent_trefoilSum_cyclicTrefoil`: genus-two separation of `E₁` and `SEquivalent` from `alexander` and `conwayPolynomial`.

**Literature-linked results**

- *theorem, exact match* — Minor-determinant spanning characterization of the k-th Alexander Fitting ideal E_k(V). (1 declaration; Fitting 1936)
- *theorem, exact match* — Identification of the zeroth elementary ideal with ⟨Δ_V⟩ and Künneth convolution formula under block sums. (2 declarations; Crowell & Fox 1977)
- *theorem, exact match* — S-equivalence invariance of the Seifert Alexander module up to ℤ[T, T⁻¹]-linear isomorphism and of all higher Alexander Fitting ideals. (2 declarations; Trotter 1962)
- *theorem, close match* — Laurent involution symmetry E_k(V)(T⁻¹) = E_k(V)(T) of Alexander Fitting ideals and genus-two witness separating E_1 and S-equivalence from Δ and ∇. (2 declarations; Levine 1977)

**Sources**: [Fitting 1936](https://openalex.org/W2297449762), *Die Determinantenideale eines Moduls.*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Trotter 1962](https://doi.org/10.2307/1970369), *Homology of Group Systems with Applications to Knot Theory*; [Levine 1977](https://doi.org/10.1090/s0002-9947-1977-0461518-0), *Knot Modules. I*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### The Alternating Seifert Intersection Form, Symplectic Normal Form, and Knot Determinant

`PaperLib.KnotTheory.SeifertMatrix.IntersectionForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/IntersectionForm.lean) · 90 public theorems · 7 definitions · 940 lines

Given a square matrix `V : Matrix ι ι R` over a commutative ring `R`, its skew-symmetrization `seifertIntersection V = V - Vᵀ` represents the homological intersection pairing on a Seifert surface. When the boundary is a single connected knot component, Poincaré–Lefschetz duality and Cayley's Pfaffian identity normalize this alternating pairing to determinant `1`, singling out *knot Seifert matrices* (`IsKnotSeifertMatrix V`).

**Main declarations**

- `TauCeti.KnotTheory.seifertIntersection`, `TauCeti.KnotTheory.isAlternating_seifertIntersection`, `TauCeti.KnotTheory.det_seifertIntersection_eq_zero_of_odd`, `TauCeti.KnotTheory.isSquare_det_seifertIntersection_of_even`, `TauCeti.KnotTheory.det_seifertIntersection_nonneg`, `TauCeti.KnotTheory.isUnit_det_seifertIntersection_iff`, `TauCeti.KnotTheory.det_seifertIntersection_enlargeColumn`, `TauCeti.KnotTheory.det_seifertIntersection_enlargeRow`: alternating intersection matrix `V - Vᵀ` and its determinant properties.
- `TauCeti.KnotTheory.IsKnotSeifertMatrix`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.even_card`, `TauCeti.KnotTheory.isKnotSeifertMatrix_int_iff_isUnit`, `TauCeti.KnotTheory.IntegralSquareMatrix.IsKnotSeifertMatrix`: knot Seifert matrix predicate `det(V - Vᵀ) = 1`, closure rules, and `[Nontrivial R]` witnesses.
- `LinearMap.BilinForm.IsAlt.exists_basis_toMatrix_eq_J_of_isPerfPair`, `LinearMap.BilinForm.IsAlt.exists_basis_toMatrix_eq_J_int`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.exists_congr_seifertIntersection_eq_J`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.exists_congr_seifertIntersection_eq_J_of_equiv`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.exists_congr_seifertIntersection_eq_symplecticBlockDiag`, `IsKnotSeifertMatrix.exists_congr_seifertIntersection_eq_symplecticBlockDiag_of_equiv`: Frobenius–Darboux symplectic normal form over PIDs and `ℤ`.
- `TauCeti.KnotTheory.knotDeterminant`, `TauCeti.KnotTheory.knotDeterminant_eq_natAbs_det_add_transpose`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.det_seifertIntersection_eq`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.isKnotSeifertMatrix_iff`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.knotDeterminant_eq`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.odd_knotDeterminant`, `TauCeti.KnotTheory.IsKnotSeifertMatrix.knotDeterminant_pos`: knot determinant `|Δ_V(-1)|`, `S`-equivalence invariance, oddness, positivity, and genus-one evaluations.

**Literature-linked results**

- *theorem, exact match* — Symplectic basis / Frobenius–Darboux normal form for unimodular alternating bilinear forms on finitely generated free modules over PIDs and ℤ. (3 declarations; Lang 2002)
- *theorem, exact match* — Equivalence det(V - Vᵀ) = 1 ↔ Δ_V(1) = 1, Pfaffian squareness of det(V - Vᵀ), oddness of the knot determinant, and S-equivalence invariance. (4 declarations; Seifert 1935)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Nonsingular Seifert Matrices, Tube-Compression Reduction, and Algebraic Monodromy

`PaperLib.KnotTheory.SeifertMatrix.Nonsingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/Nonsingular.lean) · 75 public theorems · 7 definitions · 955 lines

Flags: 3 formalization caveats

This module develops nonsingular and unimodular Seifert matrices, minimal `S`-equivalence size and algebraic genus on `IntegralSquareMatrix`, algebraic and rational Seifert monodromy operators, Trotter's primitive isotropic tube-compression reduction for singular matrices with unimodular intersection form, and Trotter's determinant invariance, monodromy characteristic polynomial, and algebraic fiberedness theorems.

**Main declarations**

- `TauCeti.KnotTheory.IsNonsingularSeifertMatrix`, `TauCeti.KnotTheory.IsUnimodularSeifertMatrix`: nonsingularity (`V.det ≠ 0`) and unimodularity (`IsUnit V.det`) of square matrices, with closure laws, enlargement singularity (`det_enlargeColumn_eq_zero`, `det_enlargeRow_eq_zero`), and witnesses on `trefoilSeifertMatrix`, `figureEightSeifertMatrix`, and `stevedoreSeifertMatrix`.
- `TauCeti.KnotTheory.IntegralSquareMatrix.minSEquivSize`, `TauCeti.KnotTheory.IntegralSquareMatrix.algebraicGenus`: minimal matrix size and algebraic genus within an `S`-equivalence class on `IntegralSquareMatrix`.
- `TauCeti.KnotTheory.seifertMonodromy`, `TauCeti.KnotTheory.rationalSeifertMonodromy`: algebraic Seifert monodromy `V⁻¹ * Vᵀ` over commutative rings and rational Seifert monodromy over `ℚ`.
- `TauCeti.KnotTheory.exists_congr_col_last_eq_zero_row_last_eq_single`, `TauCeti.KnotTheory.exists_sEquivalent_fin_of_det_eq_zero`, `TauCeti.KnotTheory.exists_sEquivalent_smaller_of_det_eq_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.isNonsingularSeifertMatrix_of_sEquivalent_minSEquivSize`, `TauCeti.KnotTheory.exists_sEquivalent_isNonsingularSeifertMatrix`, `TauCeti.KnotTheory.degenerateNonKnotMatrix`: primitive isotropic basis extension, Trotter's tube-compression reduction, existence of nonsingular minimal-size representatives, and sharpness when `V - Vᵀ` is not unimodular.
- `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.size_eq_of_isNonsingularSeifertMatrix`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.det_eq_of_isNonsingularSeifertMatrix`, `TauCeti.KnotTheory.IntegralSquareMatrix.minSEquivSize_eq_natDegree_conwayPolynomial`, `TauCeti.KnotTheory.IsUnimodularSeifertMatrix.toLaurent_charpoly_seifertMonodromy`, `TauCeti.KnotTheory.IsUnimodularSeifertMatrix.coeff_charpoly_seifertMonodromy_sub`, `TauCeti.KnotTheory.IntegralSquareMatrix.SEquivalent.charpoly_rationalSeifertMonodromy_eq`, `TauCeti.KnotTheory.exists_sEquivalent_isUnimodularSeifertMatrix_iff`: sign-exact determinant and size invariance for nonsingular representatives, Conway-degree formula for minimal size and algebraic genus, monodromy characteristic polynomial and reciprocity, rational monodromy invariance, and the Conway leading-coefficient criterion for unimodular `S`-equivalence.

**Literature-linked results**

- *theorem, exact match* — Trotter's tube-compression reduction: every singular integral Seifert matrix with unimodular intersection form is S-equivalent to a strictly smaller, and hence nonsingular, Seifert matrix. (2 declarations; Trotter 1962; Trotter 1973)
- *theorem, exact match* — Trotter's invariance theorems for nonsingular S-equivalent Seifert matrices: invariance of minimal size, signed determinant, rational monodromy characteristic polynomial, and algebraic fiberedness characterization. (5 declarations; Trotter 1973)

**Sources**: [Trotter 1962](https://doi.org/10.2307/1970369), *Homology of Group Systems with Applications to Knot Theory*; [Trotter 1973](https://doi.org/10.1007/bf01394094), *On S-equivalence of Seifert matrices*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### The Levine–Robertello Arf Invariant Formula, Modulo-`8` Determinant Criterion, and Concordance

`PaperLib.KnotTheory.SeifertMatrix.Robertello` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/Robertello.lean) · 24 public theorems · 3 definitions · 861 lines

This module establishes the quadratic Laurent basis over the Conway subring, the Levine–Robertello determinant and Conway-coefficient formulas for `seifertArfInvariant`, vanishing on metabolic and algebraically slice knot Seifert matrices, invariance under algebraic concordance, and concrete genus-one concordance witnesses (`3₁`, `4₁`, `6₁`, and `V_{4₁} ⊕ V_{4₁}`), building on `PaperLib.KnotTheory.SeifertMatrix.ArfInvariant`, `PaperLib.KnotTheory.SeifertMatrix.ConwayCoeff`, and `PaperLib.KnotTheory.SeifertMatrix.IntersectionForm`:

1. **Free quadratic basis of Laurent polynomials over the Conway subring**: over any commutative ring `R`, `{1, T}` is linearly independent and spanning over `R[T + T⁻¹]`, giving a unique representation `f(T + T⁻¹) + g(T + T⁻¹) * T = h` for every `h ∈ R[T;T⁻¹]` and the exact divisibility criterion `p(T + T⁻¹) ∈ ⟨(T + T⁻¹) ^ k⟩ ↔ ∀ i < k, p.coeff i = 0`.
2. **Levine–Robertello determinant and Conway-coefficient theorem**: for every integral knot Seifert matrix `V` (`(V - Vᵀ).det = 1`), the modulo-`8` Alexander congruences `Δ_V(-1) ≡ 1 ± 4 * Arf(V) [ZMOD 8]`, characterizations of `Arf(V) = 0, 1` via `Δ_V(-1)` and `knotDeterminant V ≡ ±1, ±3 [ZMOD 8]`, and `seifertArfInvariant V = (cassonConwayCoeff V : ZMod 2) = (V.conwayPolynomial.coeff 2 : ZMod 2)`.
3. **Slice vanishing, concordance invariance, and genus-one witnesses**: vanishing on metabolic and algebraically slice knot Seifert matrices, invariance under algebraic concordance, values on `3₁`, `4₁`, and `6₁`, and the amphicheiral order-`2` witness `V_{4₁} ⊕ V_{4₁}`.

**Main declarations**

- `LaurentPolynomial.eval₂_T_add_T_inv_add_mul_T_eq_zero_iff`, `LaurentPolynomial.existsUnique_eval₂_T_add_T_inv_add_mul_T`, `LaurentPolynomial.eval₂_T_add_T_inv_mem_span_pow_iff`, `LaurentPolynomial.eval₂_T_add_T_inv_mem_span_cube_iff`: free rank-`2` representation of `R[T;T⁻¹]` over `R[T + T⁻¹]` and ideal-membership criteria for `(T + T⁻¹) ^ k`.
- `TauCeti.KnotTheory.eval₂_neg_one_alexander_modEq_eight_arf`, `TauCeti.KnotTheory.seifertArfInvariant_eq_zero_iff_modEq_eight`, `TauCeti.KnotTheory.seifertArfInvariant_eq_one_iff_modEq_eight`, `TauCeti.KnotTheory.seifertArfInvariant_eq_zero_iff_knotDeterminant_modEq_eight`, `TauCeti.KnotTheory.seifertArfInvariant_eq_one_iff_knotDeterminant_modEq_eight`, `TauCeti.KnotTheory.seifertArfInvariant_eq_cassonConwayCoeff`, `TauCeti.KnotTheory.seifertArfInvariant_eq_coeff_two_conwayPolynomial`: the Levine–Robertello modulo-`8` determinant, knot-determinant, and Casson–Conway formulas.
- `TauCeti.KnotTheory.IsMetabolicSeifertMatrix.seifertArfInvariant_eq_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.IsAlgebraicallySlice.seifertArfInvariant_eq_zero`, `TauCeti.KnotTheory.IntegralSquareMatrix.AlgebraicallyConcordant.seifertArfInvariant_eq`, `TauCeti.KnotTheory.isAlgebraicallySlice_orthogonalSum_figureEightSeifertMatrix`: slice obstruction, algebraic concordance invariance, and genus-one witnesses.

**Literature-linked results**

- *theorem, exact match* — Levine–Robertello modulo-8 criterion: Δ_V(-1) ≡ 1 + 4 Arf(V) (mod 8), equivalently Arf(V) = 0 iff |Δ_V(-1)| ≡ ±1 (mod 8) and Arf(V) = 1 iff |Δ_V(-1)| ≡ ±3 (mod 8). (4 declarations; Robertello 1965; Levine 1966)
- *theorem, exact match* — Identification of the knot Arf invariant with the modulo-2 reduction of the second Conway (Casson–Conway) coefficient c_2(V). (2 declarations; Kauffman 1981; Robertello 1965)
- *theorem, exact match* — Vanishing of the Arf invariant on metabolic and algebraically slice Seifert matrices and invariance under algebraic concordance. (3 declarations; Robertello 1965)
- *theorem, exact match* — Order-2 algebraic concordance witness: the figure-eight knot is not algebraically slice (Arf = 1), whereas 4_1 # 4_1 is algebraically slice. (1 declaration; Fox & Milnor 1966; Levine 1969)

**Sources**: [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*; [Levine 1966](https://doi.org/10.2307/1970459), *Polynomial Invariants of Knots of Codimension Two*; [Kauffman 1981](https://doi.org/10.1016/0040-9383(81)90017-3), *The Conway polynomial*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Even Continued Fractions, Plumbed Seifert Matrices, and Signatures of Two-Bridge Knots

`PaperLib.KnotTheory.SeifertMatrix.TwoBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/SeifertMatrix/TwoBridge.lean) · 76 public theorems · 19 definitions · 1,490 lines

Flags: 1 formalization caveat

A two-bridge (rational) knot admits a Seifert surface obtained by linearly plumbing an even number `2g` of twisted bands encoded by a nonzero integer list `b = [b_0, …, b_{2g-1}]` with `b_0 > 0`. This module develops the combinatorial, matrix-algebraic, and number-theoretic theory linking even continued fractions, plumbed Seifert matrices, Sylvester signatures, knot determinants, crossing numbers, and Schubert normal form parameters, entirely under standard Lean axioms.

**Main declarations**

- `KnotTheory.TwoBridge.IsNonzeroEvenCF`, `KnotTheory.TwoBridge.IsPosHeadEvenCF`, `KnotTheory.TwoBridge.PosHeadEvenCF`, `KnotTheory.TwoBridge.evenCFSignature`, `KnotTheory.TwoBridge.evenCFSameSignAdj`, `KnotTheory.TwoBridge.evenCFCrossing`, `KnotTheory.TwoBridge.odd_evenCFCrossing_iff_getLast_pos`, `KnotTheory.TwoBridge.even_evenCFCrossing_iff_getLast_neg`.
- `KnotTheory.TwoBridge.evenCFRev`, `KnotTheory.TwoBridge.isPosHeadEvenCF_evenCFRev`, `KnotTheory.TwoBridge.evenCFRev_evenCFRev`, `KnotTheory.TwoBridge.evenCFCrossing_evenCFRev`, `KnotTheory.TwoBridge.evenCFSignature_evenCFRev_of_odd`, `KnotTheory.TwoBridge.evenCFSignature_evenCFRev_of_even`, `KnotTheory.TwoBridge.evenCFSignature_eq_zero_of_evenCFRev_eq_of_even`.
- `KnotTheory.TwoBridge.evenCFSeifertMatrix`, `KnotTheory.TwoBridge.symTridiag`, `KnotTheory.TwoBridge.evenCFSeifertMatrix_sub_transpose`, `KnotTheory.TwoBridge.isKnotSeifertMatrix_evenCFSeifertMatrix`, `KnotTheory.TwoBridge.evenCFSeifertMatrix_add_transpose`, `KnotTheory.TwoBridge.signature_symTridiag`, `KnotTheory.TwoBridge.signature_evenCFSeifertMatrix`.
- `KnotTheory.TwoBridge.evenCFContinuant`, `KnotTheory.TwoBridge.det_symTridiag_eq_evenCFContinuant`, `KnotTheory.TwoBridge.knotDeterminant_evenCFSeifertMatrix`, `KnotTheory.TwoBridge.cfCrossingSum`, `KnotTheory.TwoBridge.SchubertParam`, `KnotTheory.TwoBridge.evenCFToSchubert`, `KnotTheory.TwoBridge.schubertToEvenCF`, `KnotTheory.TwoBridge.evenCFToSchubertEquiv`, `KnotTheory.TwoBridge.cfCrossingSum_evenCFToSchubert`.
- Benchmark verifications for `3₁`, `4₁`, `6₁`, `6₂` (and its mirror), and `6₃`.

**Literature-linked results**

- *theorem, exact match* — Unimodularity of V - Vᵀ and continuant knot determinant formula for plumbed two-bridge Seifert matrices. (2 declarations; Conway 1970; Burde & Zieschang 2003)
- *theorem, exact match* — Combinatorial signature theorem for plumbed two-bridge Seifert matrices from even continued-fraction signs and crossing-number identity. (2 declarations; Murasugi 1970; Gordon & Litherland 1978)

**Sources**: [Schubert 1956](https://doi.org/10.1007/bf01473875), *Knoten mit zwei Brücken*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Murasugi 1970](https://doi.org/10.1016/0040-9383(70)90018-2), *On the signature of links*; [Gordon & Litherland 1978](https://doi.org/10.1007/bf01609479), *On the signature of a link*; [Hatcher & Thurston 1985](https://doi.org/10.1007/bf01388971), *Incompressible surfaces in 2-bridge knot complements*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*


