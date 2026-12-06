# Torus Knot

Area `PaperLib.KnotTheory.TorusKnot` of DeepMind's PaperLib: 6 modules, 182 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderGroupFormula/AlexanderSignatureMilnor` | 45 | Torus Knot Groups, Alexander Polynomials, and Brieskorn–Litherland Signatures |
| `Group` | 14 | $(p, q)$-Torus Knot Groups, Seifert Center, and Non-Bi-Orderability |
| `RossoJonesAdamsCabling/BidiagDiagonalization` | 31 | Bidiagonal Seifert Matrix Diagonalization and Torus Knot Alexander Polynomials |
| `RossoJonesAdamsCabling/ColoredSignatureJump` | 21 | Torus Knot Tristram–Levine Signature Jumps and Rosso–Jones Adams Cabling |
| `SchreierGroupMilnorFib/TorusKnotMonodromy` | 27 | Torus-Knot Amalgamated Free Products, Schreier Classification, and Milnor Monodromy |
| `TorusKnotSemigroupAlex/TorusSemigroupAlexander` | 44 | Torus-Knot Groups, Numerical Semigroup Alexander Polynomials, and Braid-Seifert Genus |

### Torus Knot Groups, Alexander Polynomials, and Brieskorn–Litherland Signatures

`PaperLib.KnotTheory.TorusKnot.AlexanderGroupFormula.AlexanderSignatureMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/AlexanderGroupFormula/AlexanderSignatureMilnor.lean) · 45 public theorems · 29 definitions · 1,402 lines

Flags: 2 formalization caveats

Symmetry and group classification of $(p, q)$ torus knots, closed-form Alexander polynomial and genus formula, and Brieskorn–Litherland Tristram–Levine signature/jump formulas yielding a $\mathbb{Z}$-linearly independent family of $(2, p)$ torus knots in Levine's concordance group.

**Public declarations** (extracted from source; the module docstring lists none)

`torusKnotSwapDiffeomorph`, `torusKnot_symm_diffeomorph`, `torusKnot_reverse`, `torusKnot_mirror`, `torusKnot_rightHandedTrefoil`, `torusKnotGroupSymm`, `torusKnotGroupSymm_x`, `torusKnotGroupSymm_y`, `torusKnotGroupSymm_symm`, `torusKnotGroupPresentation`, `torusKnotGroupPresentation_rel`, `torusKnotGroupPresentation_val_zero`, `torusKnotGroupPresentation_val_one`, `isFinitelyPresented_torusKnotGroup`, `torusKnotGroupAbelianizationEquiv`, `torusKnotGroupAbelianizationEquiv_of_x`, `torusKnotGroupAbelianizationEquiv_of_y`, `torusKnotGroupQuotCenterEquiv`, `center_coprodI_eq_bot`, `center_torusKnotGroup_eq_zpowers`, `centerTorusKnotGroupEquivInt`, `PSL2R`, `torusKnotGroupToPSL2R`, `torusKnotGroupToPSL2R_center_le_ker`, `torusKnotGroupToPSL2R_nonabelian`, `isConj_of_isOfFinOrder_coprodI`, `torusKnotGroup_iso_iff_pair_eq`, `torusKnotAlexanderPoly`, `torusKnotAlexanderPoly_def`, `torusKnotAlexanderPoly_mul_eq`, `torusKnotAlexanderPoly_comm`, `torusKnotAlexanderPoly_monic`, `torusKnotAlexanderPoly_natDegree`, `torusKnotAlexanderPoly_eval_one`, `torusKnotAlexanderPoly_eval_zero`, `torusKnotAlexanderPoly_reverse`, `even_pred_mul_pred_of_coprime`, `torusKnotSymmetricAlexanderPoly`, `torusKnotSymmetricAlexanderPoly_def`, `invert_torusKnotSymmetricAlexanderPoly` …

**Literature-linked results**

- *theorem, exact match* — Schreier's theorem: the torus knot group ⟨x, y | x^p = y^q⟩ (p, q ≥ 2) has infinite cyclic center ⟨x^p⟩ and is classified up to isomorphism by the unordered pair {p, q}. (2 declarations; Schreier 1924)
- *theorem, exact match* — Rational identity (X^p - 1)(X^q - 1) Δ_{T(p,q)}(X) = (X^{pq} - 1)(X - 1) and Seifert genus formula g(T(p, q)) = (p - 1)(q - 1)/2. (2 declarations; Seifert 1935; Burde & Zieschang 2003)
- *theorem, exact match* — Brieskorn–Litherland Tristram–Levine signature and jump formulas for (p, q) torus knots, yielding a ℤ-linearly independent family of (2, p) torus knots in Levine's concordance group. (3 declarations; Brieskorn 1966; Litherland 1979; Levine 1969)

**Sources**: [Schreier 1924](https://doi.org/10.1007/bf02954621), *Über die Gruppen A^a B^b = 1*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Brieskorn 1966](https://doi.org/10.1007/bf01403388), *Beispiele zur Differentialtopologie von Singularitäten*; [Litherland 1979](https://doi.org/10.1007/bfb0063191), *Signatures of iterated torus knots*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### $(p, q)$-Torus Knot Groups, Seifert Center, and Non-Bi-Orderability

`PaperLib.KnotTheory.TorusKnot.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/Group.lean) · 14 public theorems · 8 definitions · 208 lines

Flags: 1 formalization caveat

Presentation of the $(p, q)$-torus knot group $G_{p,q} = \langle x, y \mid x^p = y^q \rangle$ ($p, q \in \mathbb{N}$), centrality of the Seifert fiber element $x^p = y^q$, permutation representation into $\mathrm{Perm}((\mathbb{Z}/p\mathbb{Z}) \times (\mathbb{Z}/q\mathbb{Z}))$, noncommutativity $x y \neq y x$ for $p, q \ge 2$, and non-bi-orderability of $G_{p,q}$.

**Main definitions**

- `PaperLib.KnotTheory.TorusKnotGroup`, `PaperLib.KnotTheory.TorusKnotGroup.x`, `PaperLib.KnotTheory.TorusKnotGroup.y`, `PaperLib.KnotTheory.TorusKnotGroup.lift`, `PaperLib.KnotTheory.TorusKnotGroup.permRep`.

**Main results**

- `PaperLib.KnotTheory.TorusKnotGroup.x_pow_eq_y_pow`, `PaperLib.KnotTheory.TorusKnotGroup.instNontrivial`, `PaperLib.KnotTheory.TorusKnotGroup.x_pow_mem_center`, `PaperLib.KnotTheory.TorusKnotGroup.y_pow_mem_center`, `PaperLib.KnotTheory.TorusKnotGroup.x_mul_y_ne_y_mul_x`, `PaperLib.KnotTheory.TorusKnotGroup.not_mulRightMono_of_mulLeftMono`, `PaperLib.KnotTheory.TorusKnotGroup.not_isBiOrderable`.

**Literature-linked results**

- *theorem, exact match* — Centrality of the Seifert fiber element x^p = y^q and noncommutativity of G_{p,q} for p, q >= 2. (3 declarations; Burde & Zieschang 2003)
- *theorem, exact match* — Non-bi-orderability of the (p, q)-torus knot group G_{p,q} for p, q >= 2. (2 declarations; Clay & Rolfsen 2016)
- *theorem, close match* — Non-bi-orderability of torus knot groups among fibred knot groups. (1 declaration; Perron & Rolfsen 2003)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Perron & Rolfsen 2003](https://doi.org/10.1017/s0305004103006674), *On orderability of fibred knot groups*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Bidiagonal Seifert Matrix Diagonalization and Torus Knot Alexander Polynomials

`PaperLib.KnotTheory.TorusKnot.RossoJonesAdamsCabling.BidiagDiagonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/RossoJonesAdamsCabling/BidiagDiagonalization.lean) · 31 public theorems · 7 definitions · 1,135 lines

This module develops the cyclotomic Alexander polynomial, exact Seifert genus, numerical-semigroup alternating coefficient formula, unimodular Kronecker Seifert matrix, and explicit trigonometric diagonalization of the Tristram--Levine form for coprime $(p, q)$ torus knots, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.CrowellBlochRossoJones.torusAlexanderPoly`: product of cyclotomic polynomials $\Phi_d(X)$ over divisors $d \mid pq$ dividing neither $p$ nor $q$.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.torusGenus`: Seifert genus $\lfloor (p - 1)(q - 1) / 2 \rfloor$.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.torusAlexanderLaurent`: Conway-normalized Laurent Alexander polynomial $T^{-g(p,q)} \Delta_{p,q}(T)$ in $\mathbb{Z}[T, T^{-1}]$.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.bidiagMat`: lower bidiagonal $r \times r$ Seifert block with $-1$ on the diagonal and $+1$ on the subdiagonal.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.torusSeifertMatrix`: standard $(p - 1)(q - 1) \times (p - 1)(q - 1)$ Kronecker Seifert matrix $-(B_{p-1} \otimes B_{q-1})$.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.bidiagEigenvectorMatrix`: explicit $(m - 1) \times (m - 1)$ complex trigonometric matrix $P_m$ diagonalizing $B_{m-1}$ and $B_{m-1}^{\mathsf{T}}$.

**Main results**

- `PaperLib.KnotTheory.CrowellBlochRossoJones.two_mul_torusGenus`, `PaperLib.KnotTheory.CrowellBlochRossoJones.torusAlexanderPoly_mul_X_pow_sub_one`, `PaperLib.KnotTheory.CrowellBlochRossoJones.torusAlexanderPoly_monic`, `PaperLib.KnotTheory.CrowellBlochRossoJones.natDegree_torusAlexanderPoly`, `PaperLib.KnotTheory.CrowellBlochRossoJones.natDegree_torusAlexanderPoly_eq_two_mul_torusGenus`, `PaperLib.KnotTheory.CrowellBlochRossoJones.eval_one_torusAlexanderPoly`, `PaperLib.KnotTheory.CrowellBlochRossoJones.invert_torusAlexanderLaurent`: cyclotomic quotient identity, monicity, degree, normalization at $1$, and palindromy.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.coeff_torusAlexanderPoly_semigroup`, `PaperLib.KnotTheory.CrowellBlochRossoJones.coeff_torusAlexanderPoly_mem`: numerical-semigroup $\langle p, q\rangle$ alternating $\pm 1$ coefficient formula and $\{-1, 0, 1\}$ bound.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.det_bidiagMat`, `PaperLib.KnotTheory.CrowellBlochRossoJones.det_torusSeifertMatrix`: determinants of $B_r$ and unimodularity $\det V_{p,q} = 1$.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.sin_rootAngle_pos`, `PaperLib.KnotTheory.CrowellBlochRossoJones.bidiagMat_transpose_mulVec_bidiagEigenvectorMatrix`, `conjTranspose_mul_bidiagMat_mul_bidiagEigenvectorMatrix`, `PaperLib.KnotTheory.CrowellBlochRossoJones.det_bidiagEigenvectorMatrix_ne_zero`, `PaperLib.KnotTheory.CrowellBlochRossoJones.det_kronecker_bidiagEigenvectorMatrix_ne_zero`, and `conjTranspose_kronecker_mul_tristramLevineForm_torusSeifertMatrix` (in `PaperLib.KnotTheory.CrowellBlochRossoJones`): trigonometric generalized-eigenvector identity, block diagonalization, nonsingularity, and Kronecker diagonalization of the Tristram--Levine Hermitian form.
- `PaperLib.KnotTheory.CrowellBlochRossoJones.alexander_torusSeifertMatrix`, `PaperLib.KnotTheory.CrowellBlochRossoJones.det_sub_transpose_torusSeifertMatrix`, `PaperLib.KnotTheory.CrowellBlochRossoJones.torusKnot_cyclotomicAlexander_genusExact`: Seifert-matrix Alexander polynomial identification, $\det(V_{p,q} - V_{p,q}^{\mathsf{T}}) = 1$, and smooth torus-knot embedding coordinate-swap symmetry.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*


### Torus Knot Tristram–Levine Signature Jumps and Rosso–Jones Adams Cabling

`PaperLib.KnotTheory.TorusKnot.RossoJonesAdamsCabling.ColoredSignatureJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/RossoJonesAdamsCabling/ColoredSignatureJump.lean) · 21 public theorems · 7 definitions · 1,276 lines

Flags: 1 formalization caveat

Building on the bidiagonal Seifert matrix diagonalization in `PaperLib.KnotTheory.TorusKnot.RossoJonesAdamsCabling.BidiagDiagonalization`, this module formalizes three classical packages of invariants for $(p, q)$ torus knots under standard Lean axioms:

1. **Brieskorn–Hirzebruch–Gordon–Litherland signature, nullity, and jump classification**: `tristramLevineSignature_torusSeifertMatrix_exp`, `signature_torusSeifertMatrix_eq_lattice_count`, `tristramLevineNullity_torusSeifertMatrix_at_root`, `tristramLevineNullity_torusSeifertMatrix_of_ne`, `tristramLevineJump_torusSeifertMatrix_at_root`, and `torusKnot_litherlandBrieskorn_signatureSum`.
2. **Rosso–Jones Adams-operator cabling and Jones polynomial formula**: `adamsLaurent`, `laurentPreLambdaRing`, `laurentIsAdamsLambdaRing`, `sl2Char`, `adamsLaurent_sl2Char_chebyshev_S`, `torusJonesLaurent`, and `rossoJones_chebyshevAdams_torusJonesFormula`.
3. **Concrete $(3, 5)$ verification**: private verification of the genus, Alexander polynomial, signature, Seifert unimodularity, and $2$-colored Jones polynomial for the $(3, 5)$ torus knot.

**Public declarations** (extracted from source; the module docstring lists none)

`tristramLevineSignature_torusSeifertMatrix_exp`, `tristramLevineNullity_torusSeifertMatrix_at_root`, `tristramLevineNullity_torusSeifertMatrix_of_ne`, `signature_torusSeifertMatrix_eq_lattice_count`, `tristramLevineJump_torusSeifertMatrix_at_root`, `torusKnot_litherlandBrieskorn_signatureSum`, `adamsLaurent`, `adamsLaurent_def`, `adamsLaurent_T`, `adamsLaurent_C`, `adamsLaurent_one`, `adamsLaurent_comp`, `laurentPreLambdaRing`, `adamsOp_laurentPreLambdaRing`, `laurentIsAdamsLambdaRing`, `sl2Char`, `sl2Char_def`, `sl2Char_X`, `sl2Char_C`, `sl2Char_chebyshev_S`, `adamsLaurent_sl2Char_chebyshev_S`, `torusJonesLaurent`, `one_sub_T_two_mul_torusJonesLaurent`, `torusJonesLaurent_comm`, `rossoJones_chebyshevAdams_torusJonesFormula`

**Literature-linked results**

- *theorem, exact match* — Brieskorn–Hirzebruch–Gordon–Litherland trigonometric signature formula, lattice-point excess count at ω = -1, nullity, and jump classification for (p, q) torus knots. (5 declarations; Brieskorn 1966; Hirzebruch & Mayer 1968; Litherland 1979; Gordon, Litherland & Murasugi 1981)
- *theorem, exact match* — Rosso–Jones Adams-operator cabling formula expressing colored Jones invariants of (p, r) torus knots via Adams operations on sl_2 characters. (2 declarations; Rosso & Jones 1993; Morton 1995)
- *theorem, exact match* — Jones's closed-form formula (1 - t²) V_{T(p, r)}(t) = t^g (1 - t^{p+1} - t^{r+1} + t^{p+r}) for the Jones polynomial of a torus knot. (1 declaration; Jones 1987)

**Sources**: [Brieskorn 1966](https://doi.org/10.1007/bf01403388), *Beispiele zur Differentialtopologie von Singularitäten*; [Hirzebruch & Mayer 1968](https://doi.org/10.1007/bfb0074355), *O(n)-Mannigfaltigkeiten, exotische Sphären und Singularitäten*; [Litherland 1979](https://doi.org/10.1007/bfb0063191), *Signatures of iterated torus knots*; [Gordon, Litherland & Murasugi 1981](https://doi.org/10.4153/cjm-1981-032-3), *Signatures of Covering Links*; [Rosso & Jones 1993](https://doi.org/10.1142/s0218216593000064), *On the invariants of torus knots derived from quantum groups*; [Morton 1995](https://doi.org/10.1017/s0305004100072959), *The coloured Jones function and Alexander polynomial for torus knots*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Torus-Knot Amalgamated Free Products, Schreier Classification, and Milnor Monodromy

`PaperLib.KnotTheory.TorusKnot.SchreierGroupMilnorFib.TorusKnotMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/SchreierGroupMilnorFib/TorusKnotMonodromy.lean) · 27 public theorems · 28 definitions · 1,412 lines

This module establishes three foundational results for torus knots $T_{p,q}$:

1. `torusKnotGroup_amalgamCenter_infiniteCyclic`: `PaperLib.KnotTheory.TorusKnotGroup p q` is isomorphic to `Monoid.PushoutI (torusKnotAmalgamSpan p q)`, has center `Subgroup.zpowers (x^p)` isomorphic to `Multiplicative ℤ` for $p, q \ge 2$, and center quotient `Multiplicative (ZMod p) ∗ Multiplicative (ZMod q)`.
2. `schreierTheorem_torusKnot_pQClassification`: every finite-order element of `G ∗ H` is conjugate into `G` or `H`, yielding Schreier's classification of `TorusKnotGroup p q` for coprime $p, q \ge 2$.
3. `milnorMonodromy_torusKnot_cyclotomicFactor`: the Sebastiani–Thom first homology $H_1(F_{p,q}; \mathbb{Z}) \cong \widetilde{H}_0(\mu_p) \otimes_{\mathbb{Z}} \widetilde{H}_0(\mu_q)$ with monodromy `torusKnotMilnorMonodromy p q` has rank $(p - 1)(q - 1)$, cyclotomic characteristic polynomial $\prod_{d \mid pq,\, d \nmid p,\, d \nmid q} \Phi_d(X)$, and matches the Conway polynomial on $(2, q)$ torus knots.

**Public declarations** (extracted from source; the module docstring lists none)

`torusKnotAmalgamSpan`, `torusKnotAmalgamSpan_false`, `torusKnotAmalgamSpan_true`, `torusKnotAmalgamSpan_injective`, `torusKnotGroupPushoutEquiv`, `torusKnotGroupPushoutEquiv_x`, `torusKnotGroupPushoutEquiv_y`, `torusKnotGroupPushoutEquiv_x_pow`, `torusKnotGroupPushoutEquiv_symm_base`, `torusKnotGroupSwapEquiv`, `torusKnotGroupSwapEquiv_x`, `torusKnotGroupSwapEquiv_y`, `torusKnotAmalgam_center_eq_range_base`, `torusKnotGroup_center_eq_zpowers`, `torusKnotGroupCenterEquiv`, `torusKnotGroupCenterQuotientEquiv`, `torusKnotGroup_amalgamCenter_infiniteCyclic`, `freeProd_isOfFinOrder_isConj_inl_or_inr`, `freeProd_zmod_orderOf_dvd`, `freeProd_zmod_orderOf_inl_one`, `freeProd_zmod_orderOf_inr_one`, `schreierTheorem_torusKnot_pQClassification`, `TorusKnotReducedRootsHomology`, `torusKnotReducedRootsCoordEquiv`, `torusKnotCyclicShiftHomology`, `torusKnotCyclicShiftHomology_apply`, `torusKnotCyclicShiftHomology_symm_apply`, `TorusKnotMilnorFiberH1`, `torusKnotMilnorMonodromy`, `torusKnotMilnorMonodromy_tmul`, `torusKnotReducedRootsHomology_finrank`, `torusKnotMilnorFiberH1_finrank`, `torusKnotMilnorMonodromy_charpoly_rational_identity`, `torusKnotMilnorMonodromy_charpoly_eq_prod_cyclotomic`, `torusKnotMilnorMonodromy_two_charpoly_eq_alternating_sum`, `torusKnotMilnorMonodromy_two_conway_bridge`, `milnorMonodromy_torusKnot_cyclotomicFactor`

**Literature-linked results**

- *theorem, exact match* — Infinite cyclic center, free-product torsion conjugacy, and Schreier's classification of torus knot groups. (3 declarations; Schreier 1924)
- *theorem, exact match* — Milnor number rank (p - 1)(q - 1) of H_1(F_{p,q}; ℤ) and cyclotomic factorization of the monodromy characteristic polynomial. (3 declarations; Milnor 1969; Sebastiani & Thom 1971)

**Sources**: [Schreier 1924](https://doi.org/10.1007/bf02954621), *Über die Gruppen A^a B^b = 1*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces. (AM-61)*; [Sebastiani & Thom 1971](https://doi.org/10.1007/bf01390095), *Un résultat sur la monodromie*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Torus-Knot Groups, Numerical Semigroup Alexander Polynomials, and Braid-Seifert Genus

`PaperLib.KnotTheory.TorusKnot.TorusKnotSemigroupAlex.TorusSemigroupAlexander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusKnot/TorusKnotSemigroupAlex/TorusSemigroupAlexander.lean) · 44 public theorems · 9 definitions · 1,231 lines

For coprime positive integers `p, q ≥ 1`, this module develops the algebraic, semigroup-theoretic, and braid-theoretic invariants of the `(p, q)` torus knot under standard Lean axioms:

1. **Torus-knot group**: `x ^ p = y ^ q` generates the center of `TorusKnotGroup p q` (`p, q ≥ 2`), with quotient `(ℤ / pℤ) ∗ (ℤ / qℤ)` and Schreier classification `TorusKnotGroup p₁ q₁ ≃* TorusKnotGroup p₂ q₂ ↔ {p₁, q₁} = {p₂, q₂}`.
2. **Numerical semigroup and Alexander polynomial**: `S = ⟨p, q⟩` satisfies Sylvester's gap pairing, has conductor `(p - 1) * (q - 1)`, and satisfies `Δ_{p,q}(X) = 1 - (1 - X) Φ_S(X)`, matching the reduced Burau determinant of `(σ₀ ⋯ σ_{p-2})^q` and its Seifert-matrix Conway polynomial.
3. **Genus equality**: `S.numericalGenus`, `algebraicGenus`, and `braidSeifertGenus` all equal `(p - 1) * (q - 1) / 2`, bridged with `TauCeti.torusKnot` and `TauCeti.rightHandedTrefoil`.

**Main definitions**

- `PaperLib.KnotTheory.TorusKnot.torusKnotQuotientEquivCoprod`: isomorphism `TorusKnotGroup p q ⧸ Subgroup.zpowers (x ^ p) ≃* (ℤ / pℤ) ∗ (ℤ / qℤ)`.
- `PaperLib.KnotTheory.TorusKnot.zpowersXPowEquivInt`: isomorphism between the central fiber subgroup `⟨x ^ p⟩` and `Multiplicative ℤ` for `p, q ≥ 1`.
- `PaperLib.KnotTheory.TorusKnot.torusBraid`, `PaperLib.KnotTheory.TorusKnot.torusBraidWord`, `PaperLib.KnotTheory.TorusKnot.torusBraidMarkov`: the `p`-strand single-twist torus braid `σ₀ ⋯ σ_{p-2}`, its `q`-fold positive braid word, and its Markov closure.
- `PaperLib.KnotTheory.TorusKnot.torusBurauMatrix`: the `m × m` companion matrix representing the reduced Burau action of `torusBraid (m + 1)`.

**Main results**

- `PaperLib.KnotTheory.TorusKnot.center_torusKnotGroup`, `PaperLib.KnotTheory.TorusKnot.orderOf_x_pow_eq_zero`, `PaperLib.KnotTheory.TorusKnot.nonempty_torusKnotGroup_mulEquiv_iff`, `PaperLib.KnotTheory.TorusKnot.torusKnotGroup_centerQuotient_classification`: center, infinite order of `x ^ p`, and Schreier classification of torus-knot groups.
- `PaperLib.KnotTheory.TorusKnot.mem_closure_pair_iff_not_mem_frobenius_sub`, `PaperLib.KnotTheory.TorusKnot.numericalConductor_closure_pair`, `PaperLib.KnotTheory.TorusKnot.numericalGenus_closure_pair`: Sylvester pairing, conductor, and genus of `⟨p, q⟩`.
- `PaperLib.KnotTheory.TorusKnot.torusKnotAlexanderPoly_eq_one_sub_mul_gapPolynomial`, `PaperLib.KnotTheory.TorusKnot.coeff_torusKnotAlexanderPoly_mem`, `PaperLib.KnotTheory.TorusKnot.one_sub_X_mul_hilbertSeries_eq_torusKnotAlexanderPoly`: semigroup-gap formula, `{-1, 0, 1}` coefficient bound, and Hilbert-series identity.
- `PaperLib.KnotTheory.TorusKnot.det_reducedBurauCol_torusBraid_pow_sub_one`, `PaperLib.KnotTheory.TorusKnot.normalizedBurauAlexander_torusBraidMarkov`, `PaperLib.KnotTheory.TorusKnot.natDegree_conwayPolynomial_torusBraidMarkov`, `PaperLib.KnotTheory.TorusKnot.torusKnot_alexanderCyclotomic_quotient_eq`: reduced Burau determinant and Conway/Alexander identification.
- `PaperLib.KnotTheory.TorusKnot.algebraicGenus_torusBraidMarkov`, `PaperLib.KnotTheory.TorusKnot.braidSeifertGenus_torusBraidMarkov`, `PaperLib.KnotTheory.TorusKnot.torusKnot_numericalSemigroup_frobeniusGenus`: equality of semigroup genus, algebraic genus, and braid-Seifert genus.

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


