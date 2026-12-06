# Special Linear Two

Area `PaperLib.GroupTheory.SpecialLinearTwo` of DeepMind's PaperLib: 24 modules, 306 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineTriple` | 30 | Twisted Hermitian Representation, Affine Subgroups, and Singerman's Theorem |
| `Automorphisms` | 17 | Automorphisms of `SL(2, k)` and `PSL(2, k)` |
| `BeauvilleConjugacy` | 3 | Icosahedral Conjugacy and Beauville's Subgroup Conjugacy Theorem in $\mathrm{PGL}_2(K)$ |
| `BorelSubgroups` | 7 | Borel Subgroup Structure, `PGL(2, k)` Order, and Uniform `p`-Elements in `PSL(2, k)` |
| `Burnside` | 11 | Projective-Line Burnside Counting and Finite Subfield Preliminaries |
| `CharTwoSubgroups` | 36 | Characteristic-Two Isomorphisms, `2`-Subgroups, and Serre's Subgroup Criteria for `PSL(2, k)` |
| `Dickson` | 2 | Dickson–Larsen–Pink Dichotomy for Proper Subgroups of `SL(2, k)` |
| `DihedralSubgroups` | 9 | Dihedral Group Embeddings, Index-`2` Recognition, and Cayley's Odd-Index-`2` Lemma |
| `Klein` | 8 | Klein's Classification of Finite Simple Subgroups of `PGL(2, ℂ)` and Real Non-Embeddings |
| `KleinFourCount` | 8 | Klein-Four Subgroups of `PSL(2, k)` and Subgroups of `A_4` |
| `MacbeathTriples` | 75 | Macbeath Triples in `SL(2, R)` |
| `ParabolicSubfield` | 4 | Parabolic Geometry and Subfield Reconstruction in `SL(2, k)` |
| `PlatonicSubgroups` | 5 | Platonic Subgroup Recognition (`A_4`, `S_4`, `A_5`) |
| `Polyhedral` | 3 | Klein–Faber–Beauville Classification of Finite Subgroups of $\mathrm{PSL}_2(K)$ and |
| `PolyhedralConjugacy` | 13 | Standard Klein Four-Subgroup Normalizer and Real Obstruction in $\mathrm{PGL}_2(K)$ |
| `PolynomialInterpolation` | 7 | Bivariate Schwartz–Zippel Vanishing and Subfield Lagrange Interpolation |
| `RepresentationBound` | 2 | Jordan–Schur Representation Dimension Lower Bounds for `SL(2, k)` and `PSL(2, k)` |
| `SemisimpleSubgroups` | 3 | Semisimple Element Orders and Dihedral Point-Stabilizer Subgroups in `PSL(2, k)` |
| `SmallestIndex` | 12 | Smallest-Index Subgroup Bounds for Nonabelian Simple Groups, `A₇`, and `PSL(2, F_p)` |
| `SubfieldSubgroups` | 1 | Uniform Parabolic Subfield Recognition (`PSL(2, p ^ m)` and `PGL(2, p ^ m)`) |
| `SubgroupConjugacy` | 8 | Conjugacy and Normalizers of Cyclic, Dihedral, Tetrahedral, and Octahedral |
| `Subgroups` | 33 | Normal Subgroups, Ribet's Lemma, Unipotent Structure, and Non-Split Cartan Torus of `SL(2, k)` |
| `SuzukiSubgroups` | 3 | Dickson–Suzuki Subgroup Classification of `PSL(2, k)` |
| `TetrahedralCount` | 6 | Counting Tetrahedral (`A_4`) and Order-`3` Subgroups and Incidences in `PSL(2, k)` |

### Twisted Hermitian Representation, Affine Subgroups, and Singerman's Theorem

`PaperLib.GroupTheory.SpecialLinearTwo.AffineTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/AffineTriple.lean) · 30 public theorems · 13 definitions · 1,445 lines

This module develops Macbeath's geometric characterization of singular triples in `SL(2, F)` and Singerman's reflexivity theorem for `PSL(2, F)` over finite fields `F` of arbitrary characteristic (including characteristic `2`): twisted Hermitian representation `twistedHermitianSL F E ≃* SL(2, F)`, affine subgroups (`upperBorelPSL` and `nonSplitCartanPSL`), Macbeath's affine-triple equivalence, Singerman's theorem, and concrete witnesses.

**Main declarations**

- `Matrix.SpecialLinearGroup.twistedHermitianSL`, `Matrix.SpecialLinearGroup.closure_twistedHermitianGen_eq`, `Matrix.SpecialLinearGroup.twistedHermitianConjGL`, `Matrix.SpecialLinearGroup.conjGL_map_mem_twistedHermitianSL`, `Matrix.SpecialLinearGroup.twistedHermitianSLMulEquivOf`, `Matrix.SpecialLinearGroup.twistedHermitianSLMulEquiv`, `Matrix.SpecialLinearGroup.nonempty_twistedHermitianSL_mulEquiv`.
- `Matrix.ProjectiveSpecialLinearGroup.upperBorelPSL`, `Matrix.SpecialLinearGroup.nonSplitCartanHermitianSL`, `Matrix.ProjectiveSpecialLinearGroup.nonSplitCartanPSL`, `Matrix.ProjectiveSpecialLinearGroup.isConj_nonSplitCartanPSL`, `Matrix.ProjectiveSpecialLinearGroup.IsAffineSubgroupIn`, `Matrix.ProjectiveSpecialLinearGroup.IsAffineSubgroup`, `Matrix.ProjectiveSpecialLinearGroup.isAffineSubgroup_iff_isAffineSubgroupIn`.
- `Matrix.ProjectiveSpecialLinearGroup.isAffineSubgroupIn_iff_exists_fixedPoint`, `Matrix.SpecialLinearGroup.exists_root_monic_deg_two_of_isQuadraticExtension`, `Matrix.SpecialLinearGroup.SL2Triple.isSingular_iff_exists_common_fixedPoint`, `Matrix.SpecialLinearGroup.SL2Triple.isSingular_iff_isAffineSubgroupIn`, `Matrix.SpecialLinearGroup.SL2Triple.isSingular_iff_isAffineSubgroup`.
- `Matrix.ProjectiveSpecialLinearGroup.not_isAffineSubgroup_top`, `Matrix.ProjectiveSpecialLinearGroup.exists_mulAut_closure_inv_pair_of_not_isAffine`, `Matrix.ProjectiveSpecialLinearGroup.exists_mulAut_inv_pair`.

**Literature-linked results**

- *theorem, exact match* — Proves the twisted Hermitian representation and Macbeath's Theorem 2 characterizing singular triples via affine projective subgroups. (30 declarations; Macbeath 1969)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Macbeath 1969](https://doi.org/10.1090/pspum/012/0262379), *Generators of the linear fractional groups*; [Singerman 1974](https://doi.org/10.1007/bf01344543), *Symmetries of Riemann surfaces with large automorphism group*


### Automorphisms of `SL(2, k)` and `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.Automorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Automorphisms.lean) · 17 public theorems · 7 definitions · 914 lines

This module establishes Steinberg's classification of automorphisms of `SL(2, k)` and `PSL(2, k)` over a finite field `k` of odd characteristic: every group automorphism is the composition of conjugation by a matrix in `GL(2, k)` and entrywise application of a field automorphism of `k` (which for a finite field is a power of the Frobenius endomorphism). Moreover, every automorphism of `PSL(2, k)` lifts to such an automorphism of `SL(2, k)`.

**Main declarations**

- `Matrix.SpecialLinearGroup.conjGL`: conjugation of `SL(2, R)` by an element of `GL(2, R)` as a group automorphism.
- `Matrix.ProjectiveSpecialLinearGroup.conjGL`, `Matrix.ProjectiveSpecialLinearGroup.mapEquiv`: the induced automorphisms on `PSL(2, R)`.
- `FiniteField.exists_forall_apply_eq_pow_char`: every ring automorphism of a finite field `k` is a power of the prime Frobenius map `x ↦ x ^ (ringChar k) ^ i`.
- `Matrix.ProjectiveSpecialLinearGroup.exists_conjGL_comp_mapEquiv_of_mulEquiv`: Steinberg's automorphism theorem for `PSL(2, k)` over a finite field `k` of odd characteristic.
- `Matrix.SpecialLinearGroup.exists_conjGL_comp_mapEquiv_of_mulEquiv`: Steinberg's automorphism theorem for `SL(2, k)` over a finite field `k` of odd characteristic.
- `Matrix.ProjectiveSpecialLinearGroup.exists_lift_of_mulEquiv`: every automorphism of `PSL(2, k)` lifts to an automorphism of `SL(2, k)` of the form `conjGL P ∘ mapEquiv σ`.

**Literature-linked results**

- *theorem, exact match* — Proves Steinberg's classification of automorphisms of SL(2, k) and PSL(2, k) over finite fields of odd characteristic and lifting from PSL(2, k) to SL(2, k). (17 declarations; Steinberg 1960; Huppert 1967)

**Sources**: [Steinberg 2016](https://doi.org/10.1090/ulect/066), *Lectures on Chevalley Groups*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Steinberg 1960](https://doi.org/10.4153/cjm-1960-054-6), *Automorphisms of Finite Linear Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Icosahedral Conjugacy and Beauville's Subgroup Conjugacy Theorem in $\mathrm{PGL}_2(K)$

`PaperLib.GroupTheory.SpecialLinearTwo.BeauvilleConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/BeauvilleConjugacy.lean) · 3 public theorems · 6 definitions · 586 lines

Over an algebraically closed field $K$, any two subgroups of $\mathrm{PGL}_2(K)$ isomorphic to the icosahedral group $A_5$ (`alternatingGroup (Fin 5)`) are conjugate whenever $(5 : K) \ne 0$. Combining this with the Klein–Faber–Beauville classification (`Polyhedral`) and the cyclic, dihedral, tetrahedral ($A_4$), and octahedral ($S_4$) conjugacy theorems (`SubgroupConjugacy`) yields Beauville's theorem (Beauville, 2010, Proposition 4.1): any two isomorphic finite subgroups $G_1, G_2 \le \mathrm{PGL}_2(K)$ whose order is coprime to $\mathrm{char}(K)$ are conjugate in $\mathrm{PGL}_2(K)$.

**Main declarations**

- `Matrix.ProjGenLinGroup.exists_conj_of_mulEquiv_alternating_five`: conjugacy of icosahedral ($A_5$) subgroups of `PGL(2, K)` when `(5 : K) ≠ 0`.
- `Matrix.ProjGenLinGroup.exists_conj_of_coprime_finite_mulEquiv`, `Matrix.ProjGenLinGroup.exists_conj_of_charZero_finite_mulEquiv`: Beauville's conjugacy theorem for all finite coprime-order (and characteristic-zero) subgroups of `PGL(2, K)`.

**Literature-linked results**

- *theorem, exact match* — Proves icosahedral (A₅) conjugacy and Beauville's conjugacy theorem (2010, Proposition 4.1) for finite coprime-order subgroups of PGL(2, K). (3 declarations; Beauville 2010; Faber 2023)

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Beauville 2010](https://doi.org/10.1090/conm/522/10289), *Finite subgroups of PGL2(K)*; [Faber 2023](https://doi.org/10.1007/s44007-023-00051-4), *Finite p-Irregular Subgroups of PGL2(k)*


### Borel Subgroup Structure, `PGL(2, k)` Order, and Uniform `p`-Elements in `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.BorelSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/BorelSubgroups.lean) · 7 public theorems · 2 definitions · 427 lines

This module establishes the characteristic-uniform Borel and `p`-element foundations for `PSL(2, k)` and `PGL(2, k)` over finite fields `k` of arbitrary prime characteristic `p` (both `p = 2` and odd `p`):

1. **Order and field-homomorphism injectivity for `PGL(2, k)`**: `Nat.card PGL(2, k) = Nat.card k * (Nat.card k ^ 2 - 1)` for finite fields `k`, and `Matrix.ProjGenLinGroup.map (n := Fin 2) f` is injective for any field homomorphism `f`.
2. **Borel subgroup structure of `PSL(2, k)`**: the point stabilizer `K = MulAction.stabilizer PSL(2, k) ∞` has order `p ^ s * (p ^ s - 1) / d` (`d = Nat.gcd 2 (p - 1)`), with a normal elementary abelian Sylow `p`-subgroup `Q` of exponent `p` and cyclic quotient `K ⧸ Q` of order `(p ^ s - 1) / d`.
3. **Uniform prime-characteristic `p`-element geometry**: over a finite field `k` of prime characteristic `p`, every nontrivial element `g ∈ PSL(2, k)` with `g ^ p = 1` fixes a unique point of `OnePoint k` (and is a nonzero upper translation if it fixes `∞`), every `p`-subgroup conjugates into `upperUnipotent k`, and over `AlgebraicClosure k` a nontrivial element of `PSL(2, k)` fixes `1` point if `g ^ p = 1` and `2` points otherwise.

**Main declarations**

- `Matrix.ProjGenLinGroup.natCard_fin_two`, `Matrix.ProjGenLinGroup.map_injective_of_field`.
- `Matrix.ProjectiveSpecialLinearGroup.borel_structure`.
- `Matrix.ProjectiveSpecialLinearGroup.exists_upperRightHom_of_pow_char_eq_one`, `Matrix.ProjectiveSpecialLinearGroup.existsUnique_fixedPoint_of_pow_char_eq_one`, `Matrix.ProjectiveSpecialLinearGroup.exists_conj_le_upperUnipotent_of_isPGroup_anyChar`, `Matrix.ProjectiveSpecialLinearGroup.natCard_fixedBy_algClosure_of_charP`.

**Literature-linked results**

- *theorem, close match* — Proves characteristic-uniform order formulas for PGL(2, k), Borel subgroup structure, and unipotent p-subgroup conjugacy in PSL(2, k). (7 declarations; Suzuki 1982; Dickson 1901)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*


### Projective-Line Burnside Counting and Finite Subfield Preliminaries

`PaperLib.GroupTheory.SpecialLinearTwo.Burnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Burnside.lean) · 11 public theorems · 1 definitions · 776 lines

This module provides reusable projective-line fixed-point counting, a generalized Burnside orbit formula allowing parabolic elements with a single fixed point, the coprime-order index-`≤ 2` / order-`≤ 60` dichotomy, the Diophantine classification for parabolic Burnside actions, and the fixed-point subfield `{ x ∈ k | x ^ (p ^ m) = x }`.

**Main declarations**

- `Matrix.SpecialLinearGroup.projectiveMap_injective_of_field`: injectivity of `TauCeti.SpecialLinear.projectiveMap 2 f` for any ring homomorphism between fields.
- `Matrix.SpecialLinearGroup.natCard_fixedBy_eq_one_or_two_algClosed`: over an algebraically closed field of characteristic `≠ 2`, every nontrivial element of `PSL(2, K)` fixes `1` point of `OnePoint K` if parabolic and `2` points otherwise.
- `Matrix.SpecialLinearGroup.burnside_generalized_orbit_formula`: generalized Burnside identity `2 - (2 + |S_par|) / |G| = ∑ ω, (1 - 1 / |Stab(ω)|)` for actions with `1` or `2` fixed points.
- `Matrix.SpecialLinearGroup.exists_stab_index_le_two_or_card_le_sixty_of_fixedBy_two`: when every nontrivial element fixes exactly `2` points, either `|G| ≤ 60` or some point has stabilizer index `≤ 2`.
- `Matrix.SpecialLinearGroup.diophantine_parabolic_burnside`: solves the parabolic Burnside Diophantine equation `n_p * d * Q = s * (n_p * (Q - 2) + 2)`.
- `Matrix.SpecialLinearGroup.dvd_of_half_pow_sub_one_dvd`: divisibility `m ∣ n` from `d ∣ p ^ m - 1`, `p ^ m - 1 ≤ 2 * d`, and `d ∣ p ^ n - 1` for `p ≥ 3`.
- `Matrix.SpecialLinearGroup.subfieldFixedByPow`: the subfield `{ x ∈ k | x ^ (p ^ m) = x }` and its exact cardinality `p ^ m` when `m ∣ n`.

**Literature-linked results**

- *theorem, close match* — Proves projective-line fixed-point counts, the generalized Burnside orbit formula, and the parabolic Burnside Diophantine classification. (11 declarations; Dickson 1901; Suzuki 1982; Huppert 1967)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Characteristic-Two Isomorphisms, `2`-Subgroups, and Serre's Subgroup Criteria for `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.CharTwoSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/CharTwoSubgroups.lean) · 36 public theorems · 5 definitions · 984 lines

This module develops the characteristic-two structural theory of `SL(2, k)`, `PSL(2, k)`, and `PGL(2, k)`, together with the dihedral order-`3` bound and Serre's `S_4 / A_4 / A_5` criteria:

1. **Dihedral order-`3` bound**: Every `DihedralGroup n` (`n : ℕ`, including `n = 0`) and its subgroups contain at most `2` elements of order `3`.
2. **Isomorphisms and order**: Over `[Field k] [CharP k 2]`, `Subgroup.center SL(2, k) = ⊥`, `SL(2, k) ≃* PSL(2, k)`, and `SL(2, k)` is simple for `|k| ≥ 4`. When `[Finite k]`, `PSL(2, k) ≃* PGL(2, k)`, `|PSL(2, k)| = |k| (|k|² - 1)`, and `PSL(2, 𝔽₂) ≃* S_3`.
3. **Involutions, fixed points, and `2`-subgroups**: Trace-zero characterization of involutions, elementary abelian `2`-subgroups, centralizer and odd-order criteria, conjugacy of `2`-subgroups into `upperUnipotent k` (`[Finite k]`), and `1`- vs `2`-point fixed sets over `[IsAlgClosed K]`.
4. **Serre's `S_4 / A_4 / A_5` criteria**: No `S_4` subgroup in `PSL(2, k)`; `PSL(2, 𝔽₄) ≃* A_5`; and `A_4` (or `A_5`) embeds iff `∃ x : k, x ^ 2 + x = 1`, via `subfieldOfSqAddEqOne`.

**Main declarations**

- `DihedralGroup`: `natCard_orderOf_eq_three_le_two`, `natCard_orderOf_eq_three_le_two_of_injective`, `natCard_orderOf_eq_three_le_two_of_subgroup_mulEquiv`.
- `Matrix.SpecialLinearGroup`: `center_eq_bot_of_charTwo`, `equivPSL2OfCharTwo`, `isSimpleGroup_of_four_le_natCard_charTwo`, `sq_eq_one_iff_trace_eq_zero_of_charTwo`, `subfieldOfSqAddEqOne`, `natCard_subfieldOfSqAddEqOne`.
- `Matrix.ProjectiveSpecialLinearGroup`: `equivPGL2OfCharTwo`, `natCard_fin_two_of_charTwo`, `mulEquiv_perm_fin_three_of_natCard_eq_two`, `mk_sq_eq_one_iff_trace_eq_zero_of_charTwo`, `orderOf_mk_eq_two_iff_trace_eq_zero_of_charTwo`, `upperRightHom_sq_eq_one_of_charTwo`, `sq_eq_one_of_pow_two_pow_eq_one_charTwo`, `orderOf_eq_two_of_pow_two_pow_eq_one_charTwo`, `isMulCommutative_of_isPGroup_two_charTwo`, `sq_eq_one_of_commute_of_sq_eq_one_charTwo`, `odd_orderOf_of_sq_ne_one_charTwo`, `exists_eq_upperRightHom_of_sq_eq_one_smul_infty`, `existsUnique_smul_eq_self_of_sq_eq_one_charTwo`, `exists_conj_upperRightHom_of_sq_eq_one_charTwo`, `exists_conj_le_upperUnipotent_of_isPGroup_charTwo`, `exists_conj_eq_upperUnipotent_of_natCard_charTwo`, `smul_infty_eq_infty_of_conj_mem_upperUnipotent`, `natCard_fixedBy_charTwo_algClosed`, `not_exists_subgroup_mulEquiv_perm_fin_four_of_charTwo`, `mulEquiv_alternating_fin_five_of_natCard_eq_four`, `exists_subgroup_mulEquiv_alternating_fin_four_iff_of_charTwo`, `exists_subgroup_mulEquiv_alternating_fin_five_iff_sq_add_eq_one_of_charTwo`, `exists_subgroup_mulEquiv_alternating_fin_five_iff_of_charTwo`.

**Literature-linked results**

- *theorem, close match* — Proves dihedral order-3 bounds, simplicity, involution trace criteria, and 2-subgroup conjugacy for PSL(2, k) in characteristic 2. (28 declarations; Suzuki 1982; Huppert 1967)
- *theorem, exact match* — Proves Serre's characteristic-2 criteria for S₄, A₄, and A₅ subgroups of PSL(2, k). (8 declarations; Serre 1971; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Serre 1971](https://doi.org/10.1007/bf01405086), *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*


### Dickson–Larsen–Pink Dichotomy for Proper Subgroups of `SL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.Dickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Dickson.lean) · 2 public theorems · 1 definitions · 1,057 lines

This module establishes the bounded-index Dickson / Larsen–Pink dichotomy for proper subgroups of `SL(2, k)` over a finite field `k` of odd characteristic: every proper subgroup `H < SL(2, k)` contains a subgroup `H' ≤ H` of index `[H : H'] ≤ 60` such that either:

1. `H'` is conjugate in `SL(2, AlgebraicClosure k)` to a subgroup of the upper-triangular Borel subgroup `TauCeti.SL2Borel (AlgebraicClosure k)`; or
2. `H'` is conjugate in `GL(2, k)` (and hence also in `SL(2, AlgebraicClosure k)`) to a subgroup of `SL(2, k₀)` for a proper subfield `k₀ < k`.

**Main declarations**

- `Matrix.SpecialLinearGroup.exists_subgroup_index_le_sixty_borel_or_subfield`: sharp Dickson index-`≤ 60` dichotomy for proper subgroups `H < SL(2, k)` over finite fields `k` of odd characteristic (`SL(2, AlgebraicClosure k)` conjugation for the Borel alternative and `GL(2, k)` conjugation for the proper-subfield alternative).
- `Matrix.SpecialLinearGroup.exists_subgroup_index_le_sixty_conj_sl2_algClosure`: uniform version with conjugation inside `SL(2, AlgebraicClosure k)` in both alternatives.

**Literature-linked results**

- *theorem, exact match* — Proves the bounded-index (≤ 60) Dickson–Larsen–Pink Borel-or-subfield dichotomy for proper subgroups of SL(2, k) in odd characteristic. (2 declarations; Dickson 1901; Larsen & Pink 2011; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*; [Larsen & Pink 2011](https://doi.org/10.1090/s0894-0347-2011-00695-4), *Finite subgroups of algebraic groups*


### Dihedral Group Embeddings, Index-`2` Recognition, and Cayley's Odd-Index-`2` Lemma

`PaperLib.GroupTheory.SpecialLinearTwo.DihedralSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/DihedralSubgroups.lean) · 9 public theorems · 2 definitions · 271 lines

This module provides reusable finite group-theoretic tools centered on dihedral groups and index-`2` subgroups:

1. **Dihedral embeddings and index-`2` recognition**: divisibility embeddings $\mathrm{DihedralGroup}(m) \hookrightarrow \mathrm{DihedralGroup}(n)$ for $m \mid n$, embeddings of finite cyclic groups of order dividing $n$ and groups of order $2$ into $\mathrm{DihedralGroup}(n)$, and recognition of $\mathrm{DihedralGroup}(\lvert C \rvert)$ from an index-$2$ cyclic subgroup $C \le G$ inverted by an outer involution.
2. **Cayley's odd-index-`2` normal subgroup lemma**: every finite group of order $2m$ with $m$ odd admits a normal subgroup of index $2$ and cardinality $m$ via the sign of the left regular permutation representation at an element of order $2$.

**Main declarations**

- `DihedralGroup.embedOfDvd`, `DihedralGroup.embedOfDvd_def`, `DihedralGroup.embedOfDvd_r`, `DihedralGroup.embedOfDvd_sr`, `DihedralGroup.embedOfDvd_injective`.
- `DihedralGroup.exists_subgroup_mulEquiv_of_isCyclic_dvd`, `DihedralGroup.exists_subgroup_mulEquiv_of_card_eq_two`, `DihedralGroup.exists_subgroup_mulEquiv_of_mulEquiv_dvd`, `DihedralGroup.mulEquiv_of_index_two_isCyclic`.
- `Subgroup.exists_normal_index_two_of_natCard_eq_two_mul_odd`.

**Literature-linked results**

- *theorem, close match* — Proves subgroup embeddings into dihedral groups, index-2 dihedral recognition, and Cayley's odd-index-2 normal subgroup lemma. (9 declarations; Robinson 1996; Suzuki 1982)

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*


### Klein's Classification of Finite Simple Subgroups of `PGL(2, ℂ)` and Real Non-Embeddings

`PaperLib.GroupTheory.SpecialLinearTwo.Klein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Klein.lean) · 8 public theorems · 4 definitions · 995 lines

This module establishes Felix Klein's classification of finite non-abelian simple subgroups of `PGL(2, ℂ)` together with the corresponding real non-embedding obstructions and cyclic/dihedral embeddings:

1. **Cyclic embeddings (`PGL(2, k)` and `PGL(2, ℂ)`)**: every primitive `m`-th root of unity `ζ` (`0 < m`) in a field `k` yields an injective homomorphism `Multiplicative (ZMod m) →* PGL(2, k)`, and in particular every finite cyclic group embeds into `PGL(2, ℂ)`.
2. **Real non-embeddings**: neither the Klein four-group `Multiplicative (ZMod 2) × Multiplicative (ZMod 2)` embeds into `PSL(2, ℝ)` (proved via the explicit quadratic positivity identity `-(b*q)*(2*a*p + b*r + c*q) + b^2*(p^2 + q*r + 1) + q^2*(a^2 + b*c + 1) = (b^2 + q^2) + (a*q - b*p)^2`), nor `alternatingGroup (Fin 5)` embeds into `PGL(2, ℝ)` (as every homomorphism `A₅ →* PGL(2, ℝ)` lands in `signDet.ker = PSL(2, ℝ)`).
3. **Sharpness witnesses**: `Multiplicative (ZMod 2)` embeds into `PSL(2, ℝ)` and `Equiv.Perm (Fin 3)` (`S₃`) embeds into `PGL(2, ℝ)`.
4. **Klein's theorem**: every finite non-abelian simple subgroup of `PGL(2, ℂ)` (and every finite non-abelian simple group embedding into `PGL(2, ℂ)`) is isomorphic to `alternatingGroup (Fin 5)`.

**Main declarations**

- `Matrix.ProjectiveLinearGroup.exists_injective_zmod_monoidHom_of_isPrimitiveRoot`, `Matrix.ProjectiveLinearGroup.exists_injective_zmod_monoidHom_complex`: cyclic embeddings into `PGL(2, k)` and `PGL(2, ℂ)`.
- `Matrix.ProjectiveSpecialLinearGroup.isEmpty_kleinFour_monoidHom_real`: non-embedding of the Klein four-group into `PSL(2, ℝ)`.
- `Matrix.ProjectiveLinearGroup.isEmpty_alternatingGroup_fin_five_monoidHom_real`: non-embedding of `alternatingGroup (Fin 5)` into `PGL(2, ℝ)`.
- `Matrix.ProjectiveSpecialLinearGroup.exists_injective_zmod_two_monoidHom_real`, `Matrix.ProjectiveLinearGroup.exists_injective_perm_fin_three_monoidHom_real`: sharpness witnesses embedding `C₂` into `PSL(2, ℝ)` and `S₃` into `PGL(2, ℝ)`.
- `Matrix.ProjectiveLinearGroup.exists_mulEquiv_alternatingGroup_fin_five_of_isSimpleGroup`, `Matrix.ProjectiveLinearGroup.nonempty_mulEquiv_alternatingGroup_fin_five_of_subgroup`: Klein's theorem on finite non-abelian simple subgroups of `PGL(2, ℂ)`.

**Literature-linked results**

- *theorem, exact match* — Proves cyclic embeddings into PGL(2, k), real non-embedding obstructions for V₄ and A₅, and Klein's classification of finite non-abelian simple subgroups of PGL(2, ℂ). (8 declarations; Klein 2003; Beauville 2010)

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Beauville 2010](https://doi.org/10.1090/conm/522/10289), *Finite subgroups of PGL2(K)*


### Klein-Four Subgroups of `PSL(2, k)` and Subgroups of `A_4`

`PaperLib.GroupTheory.SpecialLinearTwo.KleinFourCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/KleinFourCount.lean) · 8 public theorems · 8 definitions · 1,077 lines

This module establishes the foundational Klein-four and alternating-group subgroup results used to count Klein-four (`V_4 ≅ D_4`) and tetrahedral (`A_4`) subgroups of $\mathrm{PSL}(2, k)$ over a finite field $k$ of odd characteristic:

1. **Klein-four generation**: any two distinct commuting involutions in a group generate a subgroup isomorphic to `DihedralGroup 2` with explicit four-element carrier `{1, x, y, x * y}`.
2. **Subgroups of `A_4`**: every group isomorphic to `alternatingGroup (Fin 4)` has a unique subgroup of cardinality `4` (which is normal and isomorphic to `DihedralGroup 2`) and exactly `4` subgroups of cardinality `3`.
3. **Involutions and anticommutation in `PSL(2, k)`**: over a field `k` of odd characteristic, an element `[A] ∈ PSL(2, k)` has order `2` if and only if `A` has trace `0`, and two trace-zero matrices `A, B ∈ SL(2, k)` anticommute if and only if `[A] ≠ [B]` and `[A]` commutes with `[B]`.
4. **Klein-four subgroup count**: over any finite field `k` of odd characteristic and cardinality $q = \lvert k \rvert$, $\mathrm{PSL}(2, k)$ contains exactly $q(q^2 - 1)/24$ subgroups isomorphic to `DihedralGroup 2`.

**Main declarations**

- `FiniteField.exists_sq_add_mul_sq`.
- `Subgroup.natCard_orderOf_three_eq_two_mul`.
- `Subgroup.kleinFour_of_commuting_involutions`.
- `Subgroup.existsUnique_kleinFour_of_mulEquiv_alternating_fin_four`.
- `Subgroup.natCard_order_three_subgroups_of_mulEquiv_alternating_fin_four`.
- `Matrix.ProjectiveSpecialLinearGroup.orderOf_mk_eq_two_iff_trace_eq_zero`.
- `Matrix.ProjectiveSpecialLinearGroup.anticommute_iff_ne_and_commute`.
- `Matrix.ProjectiveSpecialLinearGroup.natCard_kleinFour_subgroups`.

**Literature-linked results**

- *theorem, exact match* — Proves exact counting of Klein-four subgroups in PSL(2, q) (odd q) and subgroup counts inside A₄. (8 declarations; Cameron, Maimani, Omidi & Tayfeh-Rezaie 2006; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Cameron, Maimani, Omidi & Tayfeh-Rezaie 2006](https://doi.org/10.1016/j.disc.2005.06.041), *3-Designs from PSL(2,q)*


### Macbeath Triples in `SL(2, R)`

`PaperLib.GroupTheory.SpecialLinearTwo.MacbeathTriples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/MacbeathTriples.lean) · 75 public theorems · 24 definitions · 1,203 lines

This module develops Macbeath's theory of triples `(X, Y, Z)` in `SL(2, R)` satisfying `X * Y * Z = 1` with prescribed traces `(a, b, c)`, singularity via the Fricke discriminant and Macbeath's ternary quadratic form, nonemptiness over every finite field, and `GL(2, F)`- and `SL(2, F)`-conjugacy classification in the nonsingular regime.

**Main declarations**

- `Matrix.SpecialLinearGroup.SL2Triple`, `Matrix.SpecialLinearGroup.SL2Triple.map`, `Matrix.SpecialLinearGroup.SL2Triple.invTriple`, `Matrix.SpecialLinearGroup.traceTripleSet`: triples `(X, Y, Z)` in `SL(2, R)` with `X * Y * Z = 1`, conjugation actions of `GL(2, R)` and `SL(2, R)`, and the trace fiber `traceTripleSet R a b c`.
- `Matrix.SpecialLinearGroup.frickeDisc`, `Matrix.SpecialLinearGroup.macbeathQuadForm`, `Matrix.SpecialLinearGroup.macbeathPolar`, `Matrix.SpecialLinearGroup.IsSingularMacbeathForm`, `Matrix.SpecialLinearGroup.isSingularMacbeathForm_iff_frickeDisc_eq_zero`, `Matrix.SpecialLinearGroup.SL2Triple.IsSingular`: equivalence between singularity of Macbeath's quadratic form and vanishing of `a ^ 2 + b ^ 2 + c ^ 2 - a * b * c - 4` over arbitrary fields.
- `Matrix.SpecialLinearGroup.nonempty_traceTripleSet`: nonemptiness of `traceTripleSet F a b c` for every finite field `F` of arbitrary characteristic.
- `Matrix.SpecialLinearGroup.SL2Triple.traceGramMatrix`, `Matrix.SpecialLinearGroup.det_traceGramMatrix`, `Matrix.SpecialLinearGroup.SL2Triple.linearIndependent_basisFamily`, `Matrix.SpecialLinearGroup.SL2Triple.basis`: the trace Gram determinant `-(frickeDisc a b c) ^ 2` and the `F`-basis `{1, X, Y, X * Y}` of `Matrix (Fin 2) (Fin 2) F` for nonsingular triples.
- `Matrix.SpecialLinearGroup.exists_gl2_conj_of_mem_traceTripleSet`, `Matrix.SpecialLinearGroup.stabilizer_gl2_sl2Triple`, `Matrix.SpecialLinearGroup.exists_sl2_algClosure_conj_of_mem_traceTripleSet`, `Matrix.SpecialLinearGroup.natCard_orbit_traceTripleSet_of_two_ne_zero`, `Matrix.SpecialLinearGroup.natCard_orbit_traceTripleSet_of_char_two`: transitivity of `GL(2, F)` via Skolem–Noether, `SL(2, AlgebraicClosure F)`-conjugacy, and exact `SL(2, F)`-orbit counts.

**Literature-linked results**

- *theorem, exact match* — Proves nonemptiness of prescribed-trace triple sets over every finite field and GL(2, F)/SL(2, F)-conjugacy of nonsingular triples (Macbeath, 1969). (75 declarations; Macbeath 1969)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Macbeath 1969](https://doi.org/10.1090/pspum/012/0262379), *Generators of the linear fractional groups*


### Parabolic Geometry and Subfield Reconstruction in `SL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.ParabolicSubfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/ParabolicSubfield.lean) · 4 public theorems · 2 definitions · 1,084 lines

This module provides the parabolic Sylow-`p` geometry used in the Dickson / Larsen–Pink classification of proper subgroups of `SL(2, k)` over a finite field `k` of odd characteristic `p`:

1. Conjugating a nontrivial element into `upperUnipotent k` identifies it as parabolic with fixed point `σ • ∞`.
2. Every parabolic element of `PSL(2, k)` has order `p`.
3. Any upper-triangular element fixing `∞` that commutes with a nontrivial upper translation lies in `upperUnipotent k`.
4. **Parabolic subfield reconstruction**: if `H < SL(2, k)` has projective image `Hbar ≤ PSL(2, k)` of order `(Q + 1) * d * Q` with `Q = p ^ m`, `d ∈ {(Q - 1) / 2, Q - 1}`, two distinct Sylow `p`-subgroups fixing `x₁ ≠ x₂` in the same `Hbar`-orbit, and `|Stab_{Hbar}(x₁)| = d * Q`, then some subgroup `H' ≤ H` of index at most `60` (in fact at most `2`) is conjugate in `GL(2, k)` into `SL(2, k₀)` for a proper subfield `k₀ < k` of cardinality `Q`.

**Main declarations**

- `Matrix.SpecialLinearGroup.conj_upperUnipotent_fixedPoint_eq`: parabolicity and fixed-point identification for elements conjugate into `upperUnipotent k`.
- `Matrix.SpecialLinearGroup.orderOf_parabolic_eq_char`: every parabolic element `g ∈ PSL(2, k)` satisfies `g ^ p = 1` in characteristic `p`.
- `Matrix.SpecialLinearGroup.mem_upperUnipotent_of_smul_infty_and_sq_eq_one`: criterion for an element fixing `∞` and centralizing a nonzero translation to lie in `upperUnipotent k`.
- `Matrix.SpecialLinearGroup.exists_subfield_conj_of_parabolic_params`: subfield reconstruction from the parabolic Burnside parameters.

**Literature-linked results**

- *theorem, close match* — Proves parabolic Sylow p-subgroup conjugacy and subfield reconstruction lemmas for SL(2, k). (4 declarations; Dickson 1901; Larsen & Pink 2011; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*; [Larsen & Pink 2011](https://doi.org/10.1090/s0894-0347-2011-00695-4), *Finite subgroups of algebraic groups*


### Platonic Subgroup Recognition (`A_4`, `S_4`, `A_5`)

`PaperLib.GroupTheory.SpecialLinearTwo.PlatonicSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/PlatonicSubgroups.lean) · 5 public theorems · 1 definitions · 591 lines

This module develops pure finite group-theoretic recognition theorems for the three non-abelian Platonic rotation groups $A_4$, $S_4$, and $A_5$:

1. **Index-`2` recognition in `S_4` and `S_5`**: every subgroup of `Equiv.Perm (Fin 4)` of order `12` is isomorphic to `alternatingGroup (Fin 4)`, and every subgroup of `Equiv.Perm (Fin 5)` of order `60` is isomorphic to `alternatingGroup (Fin 5)`.
2. **Tetrahedral recognition (`A_4`)**: a finite group of cardinality `12` admitting an orbit of cardinality `4` in which every nontrivial element fixes at most `2` points is isomorphic to `alternatingGroup (Fin 4)`.
3. **Octahedral recognition (`S_4`)**: a finite group of cardinality `24` with `4` Sylow `3`-subgroups and no central involutions is isomorphic to `Equiv.Perm (Fin 4)`.
4. **Icosahedral recognition (`A_5`)**: a finite group of cardinality `60` whose nontrivial elements all have prime order `2`, `3`, or `5` is isomorphic to `alternatingGroup (Fin 5)`.

**Main declarations**

- `Subgroup.mulEquiv_alternating_fin_four_of_card_twelve`.
- `Subgroup.mulEquiv_alternating_fin_five_of_card_sixty`.
- `Equiv.Perm.mulEquiv_alternating_fin_four_of_card_twelve_orbit_four`.
- `Equiv.Perm.mulEquiv_perm_fin_four_of_card_twenty_four_sylow_three`.
- `Equiv.Perm.mulEquiv_alternating_fin_five_of_card_sixty_prime_orders`.

**Literature-linked results**

- *theorem, close match* — Proves abstract finite-group recognition criteria for the Platonic rotation groups A₄, S₄, and A₅. (5 declarations; Suzuki 1982; Huppert 1967)

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Klein–Faber–Beauville Classification of Finite Subgroups of $\mathrm{PSL}_2(K)$ and

`PaperLib.GroupTheory.SpecialLinearTwo.Polyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Polyhedral.lean) · 3 public theorems · 1 definitions · 1,470 lines

$\mathrm{PGL}_2(K)$

**Main declarations**

- `Matrix.ProjectiveSpecialLinearGroup.coprime_finite_subgroup_classification`: Klein–Faber–Beauville classification of finite coprime-order subgroups of `PSL(2, K)` over an algebraically closed field `K`.
- `Matrix.ProjGenLinGroup.coprime_finite_subgroup_classification`, `Matrix.ProjGenLinGroup.charZero_finite_subgroup_classification`: Klein–Faber–Beauville classification of finite coprime-order (and characteristic-zero) subgroups of `PGL(2, K)` over an algebraically closed field `K`.

**Literature-linked results**

- *theorem, exact match* — Proves the Klein–Faber–Beauville classification of coprime-order and characteristic-zero finite subgroups of PSL(2, K) and PGL(2, K). (3 declarations; Beauville 2010; Faber 2023; Klein 2003)

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Beauville 2010](https://doi.org/10.1090/conm/522/10289), *Finite subgroups of PGL2(K)*; [Faber 2023](https://doi.org/10.1007/s44007-023-00051-4), *Finite p-Irregular Subgroups of PGL2(k)*


### Standard Klein Four-Subgroup Normalizer and Real Obstruction in $\mathrm{PGL}_2(K)$

`PaperLib.GroupTheory.SpecialLinearTwo.PolyhedralConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/PolyhedralConjugacy.lean) · 13 public theorems · 5 definitions · 1,390 lines

When $\mathrm{char}(K) \ne 2$, the standard Klein four-subgroup `stdKleinFour K` of $\mathrm{PGL}_2(K)$ is self-centralizing and, over an algebraically closed field $K$, has normalizer of order $24$ isomorphic to $S_4$ (`Equiv.Perm (Fin 4)`). Over any strictly ordered field (in particular $\mathbb{R}$), by contrast, $\mathrm{PGL}_2(K)$ contains no subgroup isomorphic to $A_4$ or $S_4$, whereas $\mathrm{PGL}_2(\mathbb{C})$ realizes both.

**Main declarations**

- `Matrix.ProjGenLinGroup.stdKleinFour`, `Matrix.ProjGenLinGroup.stdKleinFour_def`, `Matrix.ProjGenLinGroup.mem_stdKleinFour_iff`, `Matrix.ProjGenLinGroup.card_stdKleinFour`, `Matrix.ProjGenLinGroup.isKleinFour_stdKleinFour`, `Matrix.ProjGenLinGroup.stdKleinFour_mulEquiv_dihedralGroup_two`: the standard Klein four-subgroup of `PGL(2, K)` generated by the projective classes of `diag(-1, 1)` and `antidiag(1, 1)`.
- `Matrix.ProjGenLinGroup.centralizer_stdKleinFour`, `Matrix.ProjGenLinGroup.card_normalizer_stdKleinFour`, `Matrix.ProjGenLinGroup.normalizer_stdKleinFour_mulEquiv_perm_four`: centralizer and octahedral ($S_4$) normalizer of `stdKleinFour K` when `(2 : K) ≠ 0`.
- `Matrix.ProjGenLinGroup.not_exists_ordered_subgroup_mulEquiv_alternating_four`, `Matrix.ProjGenLinGroup.not_exists_subgroup_real_mulEquiv_alternating_four`, `Matrix.ProjGenLinGroup.not_exists_subgroup_real_mulEquiv_perm_four`, `Matrix.ProjGenLinGroup.exists_subgroup_complex_mulEquiv_alternating_four`, `Matrix.ProjGenLinGroup.exists_subgroup_complex_mulEquiv_perm_four`: obstruction over strictly ordered fields (`ℝ`) versus concrete realization over `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves self-centralization and S₄ normalizer structure of stdKleinFour K, real non-embedding obstructions for A₄ and S₄, and complex embeddings. (13 declarations; Beauville 2010; Faber 2023)

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Beauville 2010](https://doi.org/10.1090/conm/522/10289), *Finite subgroups of PGL2(K)*; [Faber 2023](https://doi.org/10.1007/s44007-023-00051-4), *Finite p-Irregular Subgroups of PGL2(k)*


### Bivariate Schwartz–Zippel Vanishing and Subfield Lagrange Interpolation

`PaperLib.GroupTheory.SpecialLinearTwo.PolynomialInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/PolynomialInterpolation.lean) · 7 public theorems · 2 definitions · 421 lines

Over an arbitrary field $L$, this module develops two quantitative polynomial rigidity criteria on finite grids $S \times S \subseteq L \times L$:

1. **Bivariate Schwartz–Zippel vanishing**: a nonzero bivariate polynomial $F \in L[X_0, X_1]$ of total degree at most $D$ has at most $D \lvert S \rvert$ zeros in $S \times S$; in particular, strictly more than $D \lvert S \rvert$ zeros (or proportion $\eta > 0$ with $\lvert S \rvert > D / \eta$) forces $F = 0$.
2. **Univariate and bivariate subfield Lagrange interpolation**: if $k_0 \le L$ is a subfield containing $S$, then a univariate polynomial $f \in L[X]$ of degree at most $D < \lvert S \rvert$ taking values in $k_0$ on $S$ has all coefficients in $k_0$. For a bivariate polynomial $F \in L[X_0, X_1]$ of total degree at most $D$, if strictly more than $2 D \lvert S \rvert$ pairs in $S \times S$ satisfy $F(x, y) \in k_0$ (in particular, a proportion $\eta > 0$ when $\lvert S \rvert > 2 D / \eta$), then all coefficients of $F$ lie in $k_0$.

**Main declarations**

- `MvPolynomial.card_filter_eval_eq_zero_le_totalDegree_mul`: bivariate Schwartz–Zippel counting bound on any finite grid `S ×ˢ S` over a field `L`.
- `MvPolynomial.eq_zero_of_totalDegree_mul_lt_card_filter_eval_eq_zero`: strict counting threshold forcing `F = 0`.
- `MvPolynomial.eq_zero_of_proportion_eval_eq_zero`: real-proportion form of bivariate Schwartz–Zippel vanishing.
- `Polynomial.coeff_mem_subfield_of_eval_mem`: univariate Lagrange interpolation criterion for coefficients to lie in a subfield `k₀`.
- `Polynomial.coeff_mem_subfield_of_natDegree_lt_card`: `natDegree` form of univariate subfield Lagrange interpolation.
- `MvPolynomial.coeff_mem_subfield_of_two_mul_totalDegree_mul_lt_card`: bivariate subfield interpolation criterion under the sharp counting threshold `2 * D * S.card < Good.card`.
- `MvPolynomial.coeff_mem_subfield_of_proportion_eval_mem`: real-proportion form of bivariate subfield Lagrange interpolation.

**Literature-linked results**

- *theorem, exact match* — Proves bivariate Schwartz–Zippel vanishing bounds and quantitative subfield Lagrange interpolation on finite grids. (7 declarations; Schwartz 1980; Zippel 1979; Lidl & Niederreiter 1996)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*; [Zippel 1979](https://doi.org/10.1007/3-540-09519-5_73), *Probabilistic algorithms for sparse polynomials*


### Jordan–Schur Representation Dimension Lower Bounds for `SL(2, k)` and `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.RepresentationBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/RepresentationBound.lean) · 2 public theorems · 0 definitions · 400 lines

For a finite field $k$ of odd characteristic and an algebraically closed field $E$ of characteristic $0$ (in particular $E = \mathbb{C}$), every nontrivial finite-dimensional $E$-representation of $\mathrm{SL}(2, k)$ or $\mathrm{PSL}(2, k)$ has dimension at least $(\lvert k \rvert - 1) / 2$.

**Main declarations**

- `Matrix.SpecialLinearGroup.finrank_ge_of_nontrivial_representation`: Jordan–Schur lower bound `(Fintype.card k - 1) / 2 ≤ Module.finrank E V` for `SL(2, k)`.
- `Matrix.ProjectiveSpecialLinearGroup.finrank_ge_of_nontrivial_representation`: Jordan–Schur lower bound `(Fintype.card k - 1) / 2 ≤ Module.finrank E V` for `PSL(2, k)`.

**Literature-linked results**

- *theorem, exact match* — Proves the Jordan–Schur / Landazuri–Seitz lower bound (|k| - 1)/2 for nontrivial characteristic-0 representations of SL(2, k) and PSL(2, k). (2 declarations; Landazuri & Seitz 1974; Huppert 1967)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Landazuri & Seitz 1974](https://doi.org/10.1016/0021-8693(74)90150-1), *On the minimal degrees of projective representations of the finite Chevalley groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Semisimple Element Orders and Dihedral Point-Stabilizer Subgroups in `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.SemisimpleSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/SemisimpleSubgroups.lean) · 3 public theorems · 2 definitions · 793 lines

This module establishes the semisimple element-order dichotomy and point-stabilizer subgroup structure for $\mathrm{PSL}(2, k)$ over finite fields $k$ of arbitrary prime characteristic $p$ (both $p = 2$ and odd $p$):

1. **Semisimple element orders**: over a finite field $k$ with $\lvert k \rvert = p^s$ and $d = \gcd(2, p - 1)$, every element $g \in \mathrm{PSL}(2, k)$ with $p \nmid \mathrm{ord}(g)$ has order dividing $(p^s - 1)/d$ or $(p^s + 1)/d$.
2. **Cyclicity of $p'$-stabilizers on $\mathbb{P}^1(\overline{k})$**: over a field $k$ of prime characteristic $p$, every subgroup $C \le \mathrm{PSL}(2, k)$ with $p \nmid \lvert C \rvert$ fixing a point of $\mathbb{P}^1(\overline{k})$ is cyclic.
3. **Dihedral embedding of index-$\le 2$ overgroups**: over a finite field $k$ of cardinality $p^s$ and characteristic $p$, every subgroup $H \le \mathrm{PSL}(2, k)$ admitting a subgroup $C \le H$ of index at most $2$ with $p \nmid \lvert C \rvert$ fixing a point of $\mathbb{P}^1(\overline{k})$ embeds into $\mathrm{DihedralGroup}((p^s - 1)/d)$ or $\mathrm{DihedralGroup}((p^s + 1)/d)$.

**Main declarations**

- `Matrix.ProjectiveSpecialLinearGroup.orderOf_dvd_card_sub_one_div_or_add_one_div_of_not_dvd`.
- `Matrix.ProjectiveSpecialLinearGroup.isCyclic_of_fix_onePoint_algClosure_of_not_dvd`.
- `Matrix.ProjectiveSpecialLinearGroup.exists_dihedral_of_stab_index_le_two_algClosure`.

**Literature-linked results**

- *theorem, close match* — Proves the p'-element order dichotomy ((q ± 1)/d), cyclic point stabilizers, and dihedral index-2 stabilizer subgroups in PSL(2, k). (3 declarations; Dickson 1901; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*


### Smallest-Index Subgroup Bounds for Nonabelian Simple Groups, `A₇`, and `PSL(2, F_p)`

`PaperLib.GroupTheory.SpecialLinearTwo.SmallestIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/SmallestIndex.lean) · 12 public theorems · 5 definitions · 997 lines

This module establishes minimal-index subgroup bounds and odd-prime element existence for finite nonabelian simple groups, the degree-7 alternating group `alternatingGroup (Fin 7)`, and the projective special linear groups `PSL(2, ZMod p)`:

1. **General finite nonabelian simple groups**: every proper subgroup `H < ⊤` of a finite nonabelian simple group `G` has index `2 < H.index`, and `G` contains an element of odd prime order `p ≥ 3`.
2. **`alternatingGroup (Fin 7)`**: every proper subgroup `H ≠ ⊤` of `alternatingGroup (Fin 7)` satisfies `7 ≤ H.index` (as `2520 ∤ 6!`), while `finRotate 7` lies in `alternatingGroup (Fin 7)` and generates a cyclic subgroup of order `7`.
3. **Galois's smallest-index theorem for `PSL(2, ZMod p)`**:
- For every prime `p`, `upperUnipotent (ZMod p)` has cardinality `p` and is cyclic, and `PSL(2, ZMod p)` is non-commutative.
- For every prime `p ≥ 5`, every proper subgroup `H ≠ ⊤` of `PSL(2, ZMod p)` satisfies `p ≤ H.index`.
- For every prime `p > 11`, every proper subgroup `H ≠ ⊤` of `PSL(2, ZMod p)` satisfies `p + 1 ≤ H.index`.
- Sharpness at `p = 5`: `PSL(2, ZMod 5)` contains an explicit tetrahedral subgroup `A₄` of order `12` and index `5`.

**Main declarations**

- `Group.IsSimpleGroup.two_lt_index_of_ne_top`, `Group.IsSimpleGroup.two_lt_index_of_lt_top`: no proper subgroup of index `≤ 2` in a finite nonabelian simple group.
- `Group.exists_element_odd_prime_order_of_isNonabelianSimple`: existence of an element of odd prime order `p ≥ 3` in any finite nonabelian simple group.
- `Equiv.Perm.seven_le_index_of_ne_top_alternatingGroup_seven`: `7 ≤ H.index` for every proper subgroup `H < alternatingGroup (Fin 7)`.
- `Equiv.Perm.finRotate_seven_mem_alternatingGroup`, `Equiv.Perm.orderOf_finRotate_seven`, `Equiv.Perm.natCard_zpowers_finRotate_seven`: `finRotate 7 ∈ alternatingGroup (Fin 7)` generates a subgroup of order `7`.
- `Matrix.ProjectiveSpecialLinearGroup.natCard_upperUnipotent_zmod`: `upperUnipotent (ZMod p)` has cardinality `p` and is cyclic.
- `Matrix.ProjectiveSpecialLinearGroup.not_isMulCommutative_zmod`: `PSL(2, ZMod p)` is non-commutative for every prime `p`.
- `Matrix.ProjectiveSpecialLinearGroup.le_index_of_ne_top_zmod`: `p ≤ H.index` for every proper subgroup `H < PSL(2, ZMod p)` when `p ≥ 5` is prime.
- `Matrix.ProjectiveSpecialLinearGroup.succ_le_index_of_ne_top_zmod`: `p + 1 ≤ H.index` for every proper subgroup `H < PSL(2, ZMod p)` when `p > 11` is prime.
- `Matrix.ProjectiveSpecialLinearGroup.exists_subgroup_index_five_zmod_five`: sharpness witness for `p = 5` (`PSL(2, ZMod 5)` has a subgroup of index `5`).

**Literature-linked results**

- *theorem, exact match* — Proves minimal proper subgroup index bounds for finite non-abelian simple groups, A₇, and Galois's smallest-index theorem for PSL(2, 𝔽_p). (12 declarations; Cooperstein 1978; Huppert 1967; Suzuki 1982)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Cooperstein 1978](https://doi.org/10.1007/bf02761072), *Minimal degree for a permutation representation of a classical group*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Uniform Parabolic Subfield Recognition (`PSL(2, p ^ m)` and `PGL(2, p ^ m)`)

`PaperLib.GroupTheory.SpecialLinearTwo.SubfieldSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/SubfieldSubgroups.lean) · 1 public theorems · 5 definitions · 1,095 lines

This module establishes the characteristic-uniform subfield recognition theorem for subgroups of `PSL(2, k)` over a finite field `k` of cardinality `p ^ s` and arbitrary prime characteristic `p` (both `p = 2` and odd `p`):

**Main declarations**

- `Matrix.ProjectiveSpecialLinearGroup.exists_subfield_psl_or_pgl_of_parabolic_params`.

**Literature-linked results**

- *theorem, exact match* — Proves characteristic-uniform parabolic subfield recognition for PSL(2, p^m) and PGL(2, p^m) subgroups of PSL(2, k). (1 declaration; Dickson 1901; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*


### Conjugacy and Normalizers of Cyclic, Dihedral, Tetrahedral, and Octahedral

`PaperLib.GroupTheory.SpecialLinearTwo.SubgroupConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/SubgroupConjugacy.lean) · 8 public theorems · 6 definitions · 1,241 lines

Subgroups of $\mathrm{PGL}_2(K)$

**Main declarations**

- `Matrix.ProjGenLinGroup.exists_conj_of_isCyclic_card_eq`: conjugacy of finite coprime-order cyclic subgroups of equal cardinality in `PGL(2, K)`.
- `Matrix.ProjGenLinGroup.exists_conj_stdKleinFour_of_isKleinFour`, `Matrix.ProjGenLinGroup.exists_conj_of_mulEquiv_dihedralGroup`: conjugacy of Klein four-subgroups and coprime-order dihedral subgroups in `PGL(2, K)`.
- `Matrix.ProjGenLinGroup.exists_conj_of_mulEquiv_perm_four`, `Matrix.ProjGenLinGroup.normalizer_eq_self_of_mulEquiv_perm_four`: conjugacy and self-normalizer property of octahedral ($S_4$) subgroups of `PGL(2, K)`.
- `Matrix.ProjGenLinGroup.exists_conj_of_mulEquiv_alternating_four`, `Matrix.ProjGenLinGroup.normalizer_mulEquiv_perm_four_of_mulEquiv_alternating_four`, `Matrix.ProjGenLinGroup.eq_normalizer_of_le_of_mulEquiv_perm_four`: conjugacy, $S_4$ normalizer, and unique $S_4$ overgroup of tetrahedral ($A_4$) subgroups.

**Literature-linked results**

- *theorem, exact match* — Proves conjugacy and normalizer theorems for coprime-order cyclic, dihedral, V₄, A₄, and S₄ subgroups of PGL(2, K). (8 declarations; Beauville 2010; Faber 2023)

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Beauville 2010](https://doi.org/10.1090/conm/522/10289), *Finite subgroups of PGL2(K)*; [Faber 2023](https://doi.org/10.1007/s44007-023-00051-4), *Finite p-Irregular Subgroups of PGL2(k)*


### Normal Subgroups, Ribet's Lemma, Unipotent Structure, and Non-Split Cartan Torus of `SL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.Subgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/Subgroups.lean) · 33 public theorems · 6 definitions · 945 lines

This module develops foundational subgroup structure of $\mathrm{SL}(2, k)$ and $\mathrm{PSL}(2, k)$ over fields $k$, together with Ribet's lemma for finite products of perfect groups:

1. **Normal subgroup trichotomy and non-simplicity**: over any field $k$ containing a nonzero element whose square is not $1$ (in particular any infinite field or any finite field with $\lvert k \rvert \ge 4$), every normal subgroup of $\mathrm{SL}(2, k)$ is $\{1\}$, $Z(\mathrm{SL}(2, k)) = \{\pm I\}$, or $\mathrm{SL}(2, k)$. In odd characteristic, $\mathrm{SL}(2, k)$ is never simple and is not isomorphic to $\mathrm{PSL}(2, k')$ when $\lvert k' \rvert \ge 4$.
2. **Ribet's lemma**: if $G_1, \dots, G_n$ are perfect groups and $H \le \prod_i G_i$ projects surjectively onto every pair $G_i \times G_j$ ($i \ne j$) and every single factor $G_i$, then $H = \prod_i G_i$.
3. **Cardinality, unipotent subgroups, and Sylow $p$-subgroups**: exact order $\lvert \mathrm{SL}(2, k) \rvert = q(q^2 - 1)$ and $\lvert \mathrm{PSL}(2, k) \rvert = q(q^2 - 1) / 2$ (odd characteristic), upper and lower unipotent subgroups, and classification of finite $p$-subgroups and Sylow $p$-subgroups of $\mathrm{PSL}(2, k)$ via fixed points on $\mathbb{P}^1(k)$.
4. **Non-split Cartan sharpness witness**: for every prime $p \equiv 3 \pmod{4}$, the norm-one torus $\mathrm{SO}_2(\mathbb{F}_p) \le \mathrm{SL}(2, \mathbb{F}_p)$ has order $p + 1$, $\mathbb{F}_p$ has no proper subfields, and every subgroup of $\mathrm{SO}_2(\mathbb{F}_p)$ conjugate in $\mathrm{GL}(2, \mathbb{F}_p)$ to upper-triangular matrices has order at most $2$ (hence index at least $(p + 1) / 2 \to \infty$), proving that Dickson's bounded-index Borel alternative genuinely requires passing to an extension field such as $\overline{k}$.

**Main declarations**

- `Matrix.SpecialLinearGroup.eq_bot_or_eq_center_or_eq_top_of_normal`, `Matrix.SpecialLinearGroup.eq_bot_or_eq_center_or_eq_top_of_four_le_natCard`, `Matrix.SpecialLinearGroup.eq_bot_or_eq_center_or_eq_top_of_five_le_card`, `Matrix.SpecialLinearGroup.commutator_eq_top_of_five_le_card`, `Matrix.SpecialLinearGroup.not_isSimpleGroup_of_two_ne_zero`, `Matrix.SpecialLinearGroup.isEmpty_mulEquiv_psl2`.
- `Subgroup.eq_top_of_surjective_pair_of_commutator_eq_top`, `Subgroup.eq_top_of_surjective_pair_of_commutator_eq_top_of_nontrivial`.
- `Matrix.SpecialLinearGroup.natCard_fin_two`, `Matrix.SpecialLinearGroup.upperUnipotent`, `Matrix.SpecialLinearGroup.lowerUnipotent`, `Matrix.ProjectiveSpecialLinearGroup.natCard_fin_two_of_two_ne_zero`, `Matrix.ProjectiveSpecialLinearGroup.upperUnipotent`, `Matrix.ProjectiveSpecialLinearGroup.lowerUnipotent`, `Matrix.ProjectiveSpecialLinearGroup.isParabolic_of_pow_char_pow_eq_one`, `Matrix.ProjectiveSpecialLinearGroup.exists_conj_le_upperUnipotent_of_isPGroup`, `Matrix.ProjectiveSpecialLinearGroup.exists_conj_eq_upperUnipotent_of_natCard`.
- `Matrix.SpecialLinearGroup.nonSplitCartanZMod`, `Matrix.SpecialLinearGroup.natCard_nonSplitCartanZMod`, `Matrix.SpecialLinearGroup.natCard_le_two_of_conj_borel_nonSplitCartanZMod`, `Matrix.SpecialLinearGroup.exists_proper_subgroup_no_bounded_index_conj_borel_over_base_field`.

**Literature-linked results**

- *theorem, exact match* — Proves the normal subgroup trichotomy, non-simplicity of SL(2, k), unipotent conjugacy, and non-split Cartan torus bounds. (31 declarations; Suzuki 1982; Huppert 1967; Dickson 1901)
- *theorem, exact match* — Proves Ribet's lemma for surjective subdirect products of perfect groups. (2 declarations; Ribet 1976)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*; [Ribet 1976](https://doi.org/10.2307/2373815), *Galois Action on Division Points of Abelian Varieties with Real Multiplications*


### Dickson–Suzuki Subgroup Classification of `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.SuzukiSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/SuzukiSubgroups.lean) · 3 public theorems · 0 definitions · 1,462 lines

This module proves the complete Dickson–Suzuki classification of all subgroups of `PSL(2, k)` over any finite field `k` of cardinality `q = p ^ s` and arbitrary prime characteristic `p` (both `p = 2` and odd `p`):

1. **Coprime-order classification (`p ∤ |H|`)**: every subgroup `H ≤ PSL(2, k)` of order coprime to `p` either embeds into `DihedralGroup ((q - 1) / d)` or `DihedralGroup ((q + 1) / d)` (`d = Nat.gcd 2 (p - 1)`), or is isomorphic to `A_4`, `S_4`, or `A_5`.
2. **Dickson–Suzuki theorem (`subgroup_classification`)**: every subgroup `H ≤ PSL(2, k)` falls into one of four classes:
- a subgroup of `DihedralGroup ((p ^ s - 1) / d)` or `DihedralGroup ((p ^ s + 1) / d)`;
- a subgroup of a Borel point stabilizer `K ≤ PSL(2, k)` of order `p ^ s * (p ^ s - 1) / d` with normal elementary abelian Sylow `p`-subgroup `Q` of exponent `p` and cyclic quotient `K ⧸ Q` of order `(p ^ s - 1) / d`;
- an exceptional Platonic group isomorphic to `A_4`, `S_4`, or `A_5`;
- a subfield group isomorphic to `PSL(2, k₀)` or (when `2 < p` and `r ≠ s`) `PGL(2, k₀)` for a subfield `k₀ ≤ k` of cardinality `p ^ r` with `0 < r` and `r ∣ s`.
3. **Small-field sharpness check**: `PSL(2, k) ≃* alternatingGroup (Fin 4)` whenever `Nat.card k = 3` and `CharP k 3`.

**Main declarations**

- `Matrix.ProjectiveSpecialLinearGroup.dihedral_or_platonic_of_not_dvd`.
- `Matrix.ProjectiveSpecialLinearGroup.subgroup_classification`.
- `Matrix.ProjectiveSpecialLinearGroup.mulEquiv_alternating_fin_four_of_natCard_eq_three`.

**Literature-linked results**

- *theorem, exact match* — Proves the complete Dickson–Suzuki classification of all subgroups of PSL(2, k) over finite fields of arbitrary characteristic. (3 declarations; Suzuki 1982; Dickson 1901; Huppert 1967)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Dickson 1901](https://doi.org/10.5962/bhl.title.22174), *Linear groups with an exposition of the Galois field theory*


### Counting Tetrahedral (`A_4`) and Order-`3` Subgroups and Incidences in `PSL(2, k)`

`PaperLib.GroupTheory.SpecialLinearTwo.TetrahedralCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SpecialLinearTwo/TetrahedralCount.lean) · 6 public theorems · 3 definitions · 1,171 lines

This module establishes exact counting and incidence theorems for tetrahedral (`A_4`) and order-`3` subgroups of $\mathrm{PSL}(2, k)$ over a finite field $k$ of odd characteristic (Cameron--Maimani--Omidi--Tayfeh-Rezaie, 2006), building on the Klein-four subgroup count in `PaperLib.GroupTheory.SpecialLinearTwo.KleinFourCount`:

1. **Hurwitz quaternion bijection and tetrahedral (`A_4`) subgroup count**: every $V_4$-subgroup of $\mathrm{PSL}(2, k)$ is contained in a unique $A_4$-subgroup (constructed explicitly via the Hurwitz element $\tfrac{1}{2}(I + A + B + AB) \in \mathrm{SL}(2, k)$), and conversely every $A_4$-subgroup has a unique $V_4$-subgroup. Consequently $\mathrm{PSL}(2, k)$ contains exactly $q(q^2 - 1)/24$ subgroups isomorphic to $A_4$ for every odd prime power $q$.
2. **Order-`3` subgroups of `A_4`**: every subgroup $A \le \mathrm{PSL}(2, k)$ isomorphic to $A_4$ contains exactly $4$ subgroups of cardinality $3$.
3. **Order-`3` conjugacy, count, and `C_3 ≤ A_4` incidences**: when $3 \mid q + 1$, all subgroups of $\mathrm{PSL}(2, k)$ of cardinality $3$ are conjugate in $\mathrm{PSL}(2, k)$, their exact number is $q(q - 1)/2$, and every order-$3$ subgroup lies in exactly $(q + 1)/3$ subgroups isomorphic to $A_4$.
4. **Concrete witness over `ZMod 5`**: $\mathrm{PSL}(2, \mathbb{F}_5)$ contains $5$ subgroups isomorphic to $A_4$ and $10$ subgroups of order $3$, and each order-$3$ subgroup lies in exactly $2$ subgroups isomorphic to $A_4$.

**Main declarations**

- `Matrix.ProjectiveSpecialLinearGroup.natCard_alternating_fin_four_subgroups`.
- `Matrix.ProjectiveSpecialLinearGroup.natCard_order_three_subgroups_of_alternating_fin_four`.
- `Matrix.ProjectiveSpecialLinearGroup.exists_conj_eq_of_natCard_eq_three`.
- `Matrix.ProjectiveSpecialLinearGroup.natCard_order_three_subgroups_of_three_dvd_add_one`.
- `Matrix.ProjectiveSpecialLinearGroup.natCard_alternating_fin_four_containing_order_three`.
- `Matrix.ProjectiveSpecialLinearGroup.tetrahedralCount_zmod_five`.

**Literature-linked results**

- *theorem, exact match* — Proves exact counting and incidence formulas for A₄ and order-3 subgroups of PSL(2, q) in odd characteristic (Cameron–Maimani–Omidi–Tayfeh-Rezaie, 2006). (6 declarations; Cameron, Maimani, Omidi & Tayfeh-Rezaie 2006; Suzuki 1982)

**Sources**: [Suzuki 1982](https://doi.org/10.1007/978-3-642-61804-8), *Group Theory I*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Cameron, Maimani, Omidi & Tayfeh-Rezaie 2006](https://doi.org/10.1016/j.disc.2005.06.041), *3-Designs from PSL(2,q)*


