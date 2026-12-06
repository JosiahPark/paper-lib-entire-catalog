# Langlands

Area `PaperLib.NumberTheory.Langlands` of DeepMind's PaperLib: 9 modules, 298 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CasselmanShalikaWhittaker/CasselmanShalikaFormula` | 37 | Casselman–Shalika Whittaker–Satake Formula and $\mathrm{GL}_2$ Chebyshev Specialization |
| `CasselmanShalikaWhittaker/MacdonaldSphericalHecke` | 64 | Macdonald Spherical Functions, Unramified Hecke Operators, and Whittaker Models |
| `GLnTamagawaSatakeInterop/SphericalHeckeBridge` | 48 | $\mathrm{GL}_n$ Double-Coset Hecke Rings and Spherical Hecke Algebras |
| `LanglandsTrace/MirabolicMellin` | 23 | Liouville Strip Boundedness, Left-Translation Stabilizers, and Shifted Meromorphic Products |
| `NewformConductorInterop/AtkinLehnerNewform` | 50 | Atkin–Lehner Splitting, Strong Multiplicity One, Analytic Conductors, and Rational Hilbert |
| `SatakeIsomorphismGLn/SatakeGL2Invariance` | 22 | Explicit $\mathrm{GL}_2(F)$ Satake Orbital Count and $S_2$ Weyl Invariance |
| `SatakeIsomorphismGLn/SatakeTamagawaEuler` | 19 | Spherical Satake Isomorphism for $\mathrm{GL}_n(F)$ and Tamagawa's Unramified Euler Factor |
| `SatakeIsomorphismGLn/SatakeWeylInvariance` | 3 | Weyl-Group Invariance of the Orbital Satake Transform for $\mathrm{GL}_n(F)$ |
| `SatakeIsomorphismGLn/SphericalHeckeIwahori` | 32 | Unramified Spherical Hecke Algebra of $\mathrm{GL}_n(F)$, Iwahori Subgroup, and Orbital Satake Map |

### Casselman–Shalika Whittaker–Satake Formula and $\mathrm{GL}_2$ Chebyshev Specialization

`PaperLib.NumberTheory.Langlands.CasselmanShalikaWhittaker.CasselmanShalikaFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/CasselmanShalikaWhittaker/CasselmanShalikaFormula.lean) · 37 public theorems · 11 definitions · 1,394 lines

Flags: 2 formalization caveats

This module establishes the Casselman–Shalika unramified Whittaker–Satake formula for $\mathrm{GL}_n$ over non-Archimedean local fields and general commutative rings, proved under standard Lean axioms.

**Main declarations**

- `schurLaurent`, `schurLaurent_eq_laurentSchurEval`, `csPositiveRootFactor_mul_satakeEval_sphericalSchurOp`, `glSatakeChar_fundamentalHecke_eq_satakeEval`: shifted Schur Laurent polynomials, dual-Pieri Laurent Schur bridge, and spherical Hecke Satake eigenvalue compatibility.
- `csPositiveRootLaurent`, `demazureLusztigOp_csPositiveRootLaurent_iff`, `csPositiveRootLaurent_demazureLusztig_perm_invariant`, `csPositiveRootFactor_demazureLusztig_intertwiner`: Casselman–Shalika positive-root factor Laurent intertwiner and $S_n$-invariance converse.
- `casselmanShalikaWeylSum`, `casselmanShalikaWeylSum_gindikinKarpelevich_den`, `casselmanShalikaWeylSum_eq_csPositiveRootFactor_mul_schurLaurent`: Casselman–Shalika Weyl sum over $S_n$ with Gindikin–Karpelevich denominators and `csPositiveRootFactor * schurLaurent`.
- `IsUnramifiedWhittakerEigenfun`, `unramifiedWhittakerEigenfun_dualPieri`, `unramifiedWhittakerEigenfun_eq_schurLaurent`, `whittakerOfFunctional_isUnramifiedWhittakerEigenfun`, `existsUnique_unramifiedWhittakerEigenfun`: genuine Hecke-algebra eigenfunction problem on `rightKInvariantSubmodule F n` and dual-Pieri uniqueness.
- `casselmanShalikaWhittaker`, `casselmanShalikaWhittaker_gl2_eq_jacquet`, `casselmanShalika_glnWhittaker_schurFormula`: canonical unramified Whittaker eigenfunction $W_z$ on $\mathrm{GL}_n(F)$, identification with the $\mathrm{GL}_2$ Jacquet integral, and the main Casselman–Shalika Whittaker–Satake theorem.
- `diagramSchurPoly_two_row_eval_chebyshevS`, `diagramSchurPoly_two_row_eval_chebyshevU`, `padicConductorOneAddChar`, `gl2CasselmanShalika_chebyshev_witness`: $\mathrm{GL}_2$ Chebyshev specialization and concrete conductor-1 witness over $\mathbb{Q}_p$.

**Literature-linked results**

- *theorem, exact match* — Shifted Schur Laurent polynomials, Casselman-Shalika root denominator and Weyl sum, unramified Whittaker eigenfunction predicate, Whittaker function, and conductor-one p-adic additive character. (6 declarations; Casselman & Shalika 1980; Gross 1998; Macdonald 1995; Bump 1997)
- *theorem, exact match* — Demazure-Lusztig intertwiners, uniqueness of unramified Whittaker eigenfunctions, general GL_n Casselman-Shalika Schur formula, and GL_2 Chebyshev specialization. (6 declarations; Casselman & Shalika 1980; Casselman 1980; Gross 1998; Macdonald 1995)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*; [Casselman 1980](https://openalex.org/W274049302), *The unramified principal series of p-adic groups. I. The spherical function*; [Jacquet & Langlands 1970](https://doi.org/10.1007/bfb0058988), *Automorphic Forms on GL(2)*


### Macdonald Spherical Functions, Unramified Hecke Operators, and Whittaker Models

`PaperLib.NumberTheory.Langlands.CasselmanShalikaWhittaker.MacdonaldSphericalHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/CasselmanShalikaWhittaker/MacdonaldSphericalHecke.lean) · 64 public theorems · 14 definitions · 1,402 lines

This module develops the unramified spherical Hecke algebra evaluation, Macdonald's spherical function formula, and the foundational unramified Whittaker model for $\mathrm{GL}_n$ over non-Archimedean local fields and general commutative rings, proved under standard Lean axioms.

**Main declarations**

- `laurentEval`, `satakeEval`, `sphericalSchurOp`, `sphericalDoubleCoset`, `iwahoriSphericalHecke_satakeSchur_eigenvalue`: Satake evaluation, Bernstein–Schur spherical operators, double-coset Hecke operators, and minuscule column partitions `(1^r)`.
- `borelHalfWeight`, `glBorelModularChar_diagUnit_zpow`, `macdonaldSphericalFunction`, `macdonaldSphericalFunction_hallLittlewood_eq`, `localFieldSphericalAvg`, `macdonaldSphericalFunction_localField`: canonical torus/compact bridges, Macdonald's spherical Hecke/Hall–Littlewood formula, Weyl symmetrization, and $K_0$-orbit averaging.
- `IsConductorOneAddChar`, `IsUnramifiedWhittakerFun`, `unramifiedWhittaker_eq_zero_of_not_antitone`, `unipotent_diagGL_mul_compact_eq_imp`, `genericUnipotentChar_eq_of_diagGL_mul_eq`, `unipotentCompactWhittaker`, `gindikinKarpelevichFactor`, `demazureLusztigOp_satakeEval_intertwiner`, `csPositiveRootFactor`: Whittaker vanishing, non-vacuity, Gindikin–Karpelevich factors, and Demazure–Lusztig symmetry.

**Literature-linked results**

- *theorem, exact match* — Satake and Laurent evaluation maps, Bernstein-Schur and double-coset Hecke operators, Macdonald spherical function, Whittaker function models, and Gindikin-Karpelevich factors. (14 declarations; Macdonald 1995; Casselman 1980; Casselman & Shalika 1980; Satake 1963)
- *theorem, exact match* — Satake eigenvalues of minuscule spherical operators, Macdonald's Hall-Littlewood spherical function formula, Gindikin-Karpelevich comparison, and Demazure-Lusztig intertwining. (7 declarations; Macdonald 1995; Casselman 1980; Satake 1963; Gross 1998)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Casselman 1980](https://openalex.org/W274049302), *The unramified principal series of p-adic groups. I. The spherical function*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*


### $\mathrm{GL}_n$ Double-Coset Hecke Rings and Spherical Hecke Algebras

`PaperLib.NumberTheory.Langlands.GLnTamagawaSatakeInterop.SphericalHeckeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/GLnTamagawaSatakeInterop/SphericalHeckeBridge.lean) · 48 public theorems · 1 definitions · 803 lines

Under standard Lean axioms, this module establishes an interoperability bridge linking the integral double-coset Hecke ring of $\mathrm{GL}_n(\mathbb{Q})$ relative to $\mathrm{SL}_n(\mathbb{Z})$, the classical level-one Hecke operators $T_n$ on modular forms of weight $k$, and the local spherical Hecke convolution algebra $\mathcal{H}(G(F), K_G)$ of an unramified group scheme over the ring of integers of a nonarchimedean local field $F$.

**Main definitions**

- `IsGelfandAntiInvolution`: Gelfand anti-involution predicate on `LocalPoints F G` for the hyperspecial Haar measure and bi-$K_G$-invariant functions.

**Main results**

- `glnDoubleCoset_uniqueElementaryDivisor`: Smith normal form uniqueness of the canonical diagonal elementary-divisor representative for every $\mathrm{SL}_n(\mathbb{Z})$ double coset in $\mathrm{GL}_n^+(\mathbb{Q}) \cap M_n(\mathbb{Z})$, together with determinant, upper-triangular right-coset distinctness, explicit upper-triangular cardinality, coprime diagonal multiplicativity, and $p$-local polynomial presentation bridges.
- `glnHeckeRing_commutative_transpose`: commutativity of the $\mathrm{GL}_n$ Hecke ring over any commutative semiring via Gelfand's transpose anti-involution, together with double-coset transpose invariance and integral specialization.
- `gl2HeckeCoset_levelOneHeckeT_compat`: $\mathrm{GL}_2$ specialization expressing `TauCeti.heckeSlashLevelOne` via upper-triangular and diagonal scale representatives over `Nat.divisorsAntidiagonal`, prime-index splitting into $p$ upper-triangular terms plus the diagonal scale term, and coprime multiplicativity of `TauCeti.heckeTLevelOne` via $q$-expansion injectivity.
- `sphericalHeckeConv_comm_assoc`: Gelfand anti-involution criterion and combined commutativity and associativity for `AutomorphicForm.sphericalHeckeConv` and `AutomorphicForm.SphericalHeckeAlgebra`, with unconditional specialization to cocommutative group schemes and concrete positive and negative non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Gelfand anti-involution predicate ensuring measure-preserving transpose symmetry on local points. (1 declaration; Shimura 1971; Satake 1963; Bump 1997)
- *theorem, exact match* — Elementary divisor classification, commutativity of the integral GL_n Hecke ring, compatibility with classical modular Hecke operators, and Gelfand anti-involution commutativity. (7 declarations; Shimura 1971; Satake 1963; Bump 1997; Diamond & Shurman 2005)

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; Diamond & Shurman 2005, *A First Course in Modular Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*


### Liouville Strip Boundedness, Left-Translation Stabilizers, and Shifted Meromorphic Products

`PaperLib.NumberTheory.Langlands.LanglandsTrace.MirabolicMellin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/LanglandsTrace/MirabolicMellin.lean) · 23 public theorems · 2 definitions · 409 lines

This module develops three standalone foundations in complex analysis and group theory:

- **Three-region Liouville boundedness, constancy, and vanishing**: `PaperLib.NumberTheory.Langlands.isBounded_range_of_strip_and_halfPlane_bounded` deduces boundedness of the range of `f : ℂ → E` over all of `ℂ` from norm bounds on a left half-plane `{s : ℂ | s.re ≤ a₀}`, a right half-plane `{s : ℂ | b₀ ≤ s.re}`, and the bridging vertical strip `{s : ℂ | a₀ ≤ s.re ∧ s.re ≤ b₀}`. Combining this with Liouville's theorem yields constancy (`PaperLib.NumberTheory.Langlands.exists_const_forall_eq_of_entire_strip_and_halfPlane_bounded`), limit identification along `x → +∞` in `ℝ` (`PaperLib.NumberTheory.Langlands.eq_const_of_entire_strip_and_halfPlane_bounded`), and vanishing (`PaperLib.NumberTheory.Langlands.eq_zero_of_entire_strip_and_halfPlane_bounded`).
- **Left-translation stabilizer subgroups and subgroup-closure invariance**: `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup` constructs the subgroup `{h : G | ∀ g : G, U (h * g) = U g}` for `U : G → α`, identifies it with `MulAction.stabilizer G U` under the left-regular action (`PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_eq_stabilizer`), characterizes subgroup containment (`PaperLib.NumberTheory.Langlands.closure_le_leftInvariantSubgroup_iff` and `PaperLib.NumberTheory.Langlands.closure_union_le_leftInvariantSubgroup`), and establishes functoriality under postcomposition and evaluation on constant and identity maps.
- **Meromorphic orders and pole obstructions for finite shifted products**: `PaperLib.NumberTheory.Langlands.shiftedProduct` defines `G s * ∏ j : ι, f j (s + c j)` over a finite index type `ι`. `PaperLib.NumberTheory.Langlands.meromorphicOrderAt_shiftedProduct` computes its meromorphic order at any `s₀ : ℂ`, isolating negative-order pole obstructions to analyticity and entireness (`PaperLib.NumberTheory.Langlands.meromorphicOrderAt_shiftedProduct_sub`, `PaperLib.NumberTheory.Langlands.not_analyticAt_shiftedProduct_of_order_neg`, `PaperLib.NumberTheory.Langlands.not_differentiable_shiftedProduct_of_order_neg`), minimal-real-part variants, and index-cardinality collapse (`PaperLib.NumberTheory.Langlands.card_eq_one_of_forall_min_re_entire_shiftedProduct`).

**Main definitions**

- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup`
- `PaperLib.NumberTheory.Langlands.shiftedProduct`

**Main results**

- `PaperLib.NumberTheory.Langlands.isBounded_range_of_strip_and_halfPlane_bounded`
- `PaperLib.NumberTheory.Langlands.exists_const_forall_eq_of_entire_strip_and_halfPlane_bounded`
- `PaperLib.NumberTheory.Langlands.eq_const_of_entire_strip_and_halfPlane_bounded`
- `PaperLib.NumberTheory.Langlands.eq_zero_of_entire_strip_and_halfPlane_bounded`
- `PaperLib.NumberTheory.Langlands.mem_leftInvariantSubgroup_iff`
- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_eq_stabilizer`
- `PaperLib.NumberTheory.Langlands.subset_leftInvariantSubgroup_iff`
- `PaperLib.NumberTheory.Langlands.closure_le_leftInvariantSubgroup_iff`
- `PaperLib.NumberTheory.Langlands.closure_union_le_leftInvariantSubgroup`
- `PaperLib.NumberTheory.Langlands.leftInvariant_of_mem_of_le_closure_union`
- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_le_comp`
- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_comp_of_injective`
- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_const`
- `PaperLib.NumberTheory.Langlands.leftInvariantSubgroup_id`
- `PaperLib.NumberTheory.Langlands.shiftedProduct_apply`
- `PaperLib.NumberTheory.Langlands.meromorphicOrderAt_shiftedProduct`
- `PaperLib.NumberTheory.Langlands.meromorphicOrderAt_shiftedProduct_sub`
- `PaperLib.NumberTheory.Langlands.not_analyticAt_shiftedProduct_of_order_neg`
- `PaperLib.NumberTheory.Langlands.not_differentiable_shiftedProduct_of_order_neg`
- `PaperLib.NumberTheory.Langlands.meromorphicOrderAt_shiftedProduct_of_min_re`
- `PaperLib.NumberTheory.Langlands.not_analyticAt_shiftedProduct_of_min_re`
- `PaperLib.NumberTheory.Langlands.not_differentiable_shiftedProduct_of_min_re`
- `PaperLib.NumberTheory.Langlands.card_eq_one_of_forall_min_re_entire_shiftedProduct`

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Atkin–Lehner Splitting, Strong Multiplicity One, Analytic Conductors, and Rational Hilbert

`PaperLib.NumberTheory.Langlands.NewformConductorInterop.AtkinLehnerNewform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/NewformConductorInterop/AtkinLehnerNewform.lean) · 50 public theorems · 1 definitions · 947 lines

Newforms

**Main declarations**

- **Section 1 (Atkin–Lehner splitting)**: `cuspFormsOldOf_mono`, `cuspFormsOldOf_le_cuspFormsOld`, `cuspFormsNew_le_peterssonOrthogonal_cuspFormsOldOf`, `cuspForms_old_new_orthogonal_disjoint`, `cuspFormsOld_eq_bot_at_level_one`, `cuspFormsNew_eq_top_at_level_one`, `newform_not_mem_cuspFormsOld`, `newform_petersson_orthogonal_of_ne`, `cuspFormsNew_finrank_eq_card_newforms`, `cuspFormsOldMultiples_antitone_dvd`, `newform_exists_coeff_ne_zero_not_dvd`.
- **Section 2 (Eigenforms and coefficient fields)**: `eigenform_strongMultiplicityOne_awayFromLevel`, `eigenform_eigenvalues_eq_of_agree_awayFromLevel`, `newform_strongMultiplicityOne_awayFromLevel`, `newform_level_eq_of_agree_awayFromLevel`, `newform_eigenvalue_eq_qExpansion_coeff`, `eigenform_exists_underlying_newform`, `newform_multiplicityOne_eq_smul`, `classicalNewform_coeffField_integrality`, `classicalNewform_exists_int_coeff_of_coeffField_eq_bot`, `classicalNewform_exists_int_eigenvalue_of_coeffField_eq_bot`.
- **Section 3 (Analytic conductor and rank)**: `archimedeanConductorFactor`, `archimedeanConductorFactor_def`, `archimedeanConductorFactor_ge_nine`, `archimedeanConductorFactor_pos`, `archimedeanConductorFactor_of_nonneg_real`, `archimedeanConductorFactor_one`, `archimedeanConductorFactor_zero`, `analyticConductorAt_eq_primeFactors_mul`, `analyticConductor_mul_primeFactors_pos`, `analyticConductorAt_mul_level`, `analyticConductor_ratio_eq_level_ratio`, `analyticConductor_mono_level`, `analyticConductor_weight_two`, `analyticConductor_eq_of_agree_awayFromLevel`, `analyticRank_eq_of_agree_awayFromLevel`.
- **Section 4 (Rational Hilbert newform and level-lowering bridge)**: `ratHeightOne_absNorm_prime`, `ratIdeal_span_absNorm`, `ratHeightOne_dvd_span_iff`, `ratHeightOne_pow_dvd_span_iff`, `classicalNewform_coeffField_eq_bot_of_rationalHilbert`, `classicalNewform_eq_of_matches_rationalHilbert`, `classicalNewform_rationalHilbert_compat`, `classicalNewform_residualModular_norm_dvd`, `classicalNewform_residualModular_int_dvd`, `ratElliptic_levelLowering_absNorm_mul`, `ratElliptic_levelLowering_coprime`, `ratElliptic_levelLoweringFactor_squarefree`, `ratElliptic_levelLowering_analyticConductor_mul`, `levelOne_old_new_hilbert_vanishing`, `ofJ0_rat_levelLowering_witness`.

**Literature-linked results**

- *theorem, exact match* — Archimedean gamma-shift factor entering the analytic conductor of classical weight-k newforms. (1 declaration; Iwaniec 1997; Diamond & Shurman 2005; Diamond & Shurman 2005)
- *theorem, exact match* — Atkin-Lehner old/new Petersson orthogonal splitting, strong multiplicity one, coefficient integrality, analytic conductor factorization, and Ribet-Jarvis level lowering. (8 declarations; Li 1975; Jacquet, Piatetski-Shapiro & Shalika 1981; Jacquet & Shalika 1981; Moreno 1985)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; Diamond & Shurman 2005, *A First Course in Modular Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Koblitz 1993](https://doi.org/10.1007/978-1-4612-0909-6), *Introduction to Elliptic Curves and Modular Forms*; [Li 1975](https://doi.org/10.1007/bf01344466), *Newforms and functional equations*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374050), *On Euler Products and the Classification of Automorphic Forms II*; [Moreno 1985](https://doi.org/10.2307/2374461), *Analytic Proof of the Strong Multiplicity One Theorem*; [Ribet 1990](https://doi.org/10.1007/bf01231195), *On modular representations of Gal(Q-bar/Q) arising from modular forms*; …


### Explicit $\mathrm{GL}_2(F)$ Satake Orbital Count and $S_2$ Weyl Invariance

`PaperLib.NumberTheory.Langlands.SatakeIsomorphismGLn.SatakeGL2Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/SatakeIsomorphismGLn/SatakeGL2Invariance.lean) · 22 public theorems · 5 definitions · 953 lines

Over a nonarchimedean local field `F`, we establish explicit `S_2`-invariance of the modular-character-twisted unipotent orbital-integral Satake transform `satakeOrbitalMap F 2`, together with the adjacent-root quotient decomposition `upperUnitriangularQuotEquiv` of `U_{m+1}(F) / U_{m+1}(𝒪[F])` and valuation/determinant identities used to propagate Weyl invariance to `GL_n(F)`.

**Main declarations**

- `adjEntryHom`, `mem_ker_adjEntryHom_iff`: the `(i, i + 1)` superdiagonal homomorphism `U_{m+1}(F) →* Multiplicative F` and its kernel.
- `adjRootElem`, `adjRootElem_apply_adj`, `adjRootElem_zero`, `adjRootElem_add`, `adjRootElem_inv`, `adjRootElem_mem_integral`: adjacent root transvection elements in `U_{m+1}(F)`.
- `upperUnitriangularQuotEquiv`, `upperUnitriangularQuotEquiv_apply`, `upperUnitriangularQuotEquiv_symm_apply`: product decomposition of `U_{m+1}(F) / U_{m+1}(𝒪[F])` into `(F / 𝒪[F]) × (ker / ker ∩ U_{m+1}(𝒪[F]))`.
- `normalizedValuation_det_mem_integral`, `toAdd_normalizedValuation_uniformizer_zpow`, `uniformizer_zpow_mem_integer_iff`, `det_cartanDiag`, `det_upperUnitriangular`: determinant and uniformizer valuation helpers.
- `unip2QuotEquiv`, `unip2QuotEquiv_apply`, `unip2QuotEquiv_symm_apply`, `unip2QuotEquiv_apply_symm_apply`, `diag2`, `diag2_def`, `det_diag2`, `gl2_sum_satake_coeff`: explicit `GL_2(F)` unipotent quotient, Cartan elements, and closed-form evaluation of the fixed-determinant-valuation Satake orbital sum.
- `satakeOrbitalMap_gl2_mem_wInvariant`: explicit `S_2`-invariance of `satakeOrbitalMap F 2`.

**Literature-linked results**

- *theorem, exact match* — Adjacent superdiagonal root subgroup homomorphisms, unitriangular quotient equivalences, and diagonal torus elements for GL_2. (5 declarations; Satake 1963; Gross 1998; Bump 1997)
- *theorem, exact match* — Root-subgroup quotient decompositions, explicit GL_2 unipotent Satake orbital sum evaluation, and S_2 Weyl invariance. (4 declarations; Satake 1963; Gross 1998; Ngô 2010)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*; [Ngô 2010](https://doi.org/10.1007/s10240-010-0026-7), *Le lemme fondamental pour les algèbres de Lie*


### Spherical Satake Isomorphism for $\mathrm{GL}_n(F)$ and Tamagawa's Unramified Euler Factor

`PaperLib.NumberTheory.Langlands.SatakeIsomorphismGLn.SatakeTamagawaEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/SatakeIsomorphismGLn/SatakeTamagawaEuler.lean) · 19 public theorems · 13 definitions · 1,176 lines

Over a nonarchimedean local field `F`, we construct the canonical spherical Satake isomorphism `PaperLib.NumberTheory.Langlands.satakeTransformWeylInvariantLaurentIso` identifying `SphericalHeckeGLn F n ℂ` with `HeckeCosetModule.wInvariantSubalgebra`, evaluate `satakeOrbitalMap` explicitly on Tamagawa's degree-`k` integral Hecke operator `tamagawaHeckeOp F n π k`, prove Tamagawa's rational generating series and unramified degree-`n` Euler factor identities against `HeckeCosetModule.satakeParameterInvLPoly`, and verify concrete `ℚ_[2]` non-vacuity examples for `n = 2`.

**Main definitions**

- `PaperLib.NumberTheory.Langlands.satakeTransformWeylInvariantLaurentIso`: canonical `ℂ`-algebra isomorphism `SphericalHeckeGLn F n ℂ ≃ₐ[ℂ] wInvariantSubalgebra`.
- `PaperLib.NumberTheory.Langlands.stdBasisCoweight`: standard basis coweights `e_i` in `Multiplicative (Fin n → ℤ)`.
- `PaperLib.NumberTheory.Langlands.tamagawaDominantFinset`: finite set of nonnegative dominant coweights of degree `k` for `GL_n`.
- `PaperLib.NumberTheory.Langlands.tamagawaHeckeOp`: Tamagawa's degree-`k` integral Hecke operator `T_{n,k} ∈ SphericalHeckeGLn F n ℂ`.
- `PaperLib.NumberTheory.Langlands.twistSatakeParam`: determinant-modulus twist of a `GL_n(F)` Satake parameter.

**Main results**

- `PaperLib.NumberTheory.Langlands.coe_satakeTransformWeylInvariantLaurentIso_apply`, `PaperLib.NumberTheory.Langlands.coe_satakeTransformWeylInvariantLaurentIso_symm_apply`, `PaperLib.NumberTheory.Langlands.satakeTransformWeylInvariantLaurentIso_one`, `PaperLib.NumberTheory.Langlands.satakeTransformWeylInvariantLaurentIso_mul`: evaluation, inversion, unitality, and multiplicativity of the spherical Satake isomorphism.
- `PaperLib.NumberTheory.Langlands.toAdd_stdBasisCoweight`, `PaperLib.NumberTheory.Langlands.stdBasisCoweight_smul`, `PaperLib.NumberTheory.Langlands.smul_stdBasisCoweight`, `PaperLib.NumberTheory.Langlands.prod_stdBasisCoweight_zpow`: coordinate, Weyl-equivariance, and basis decomposition identities for `stdBasisCoweight`.
- `PaperLib.NumberTheory.Langlands.mem_tamagawaDominantFinset_iff`, `PaperLib.NumberTheory.Langlands.nonneg_of_mem_tamagawaDominantFinset`, `PaperLib.NumberTheory.Langlands.sum_toAdd_of_mem_tamagawaDominantFinset`, `PaperLib.NumberTheory.Langlands.tamagawaDominantFinset_zero`, `PaperLib.NumberTheory.Langlands.tamagawaHeckeOp_def`, `PaperLib.NumberTheory.Langlands.tamagawaHeckeOp_zero`: API for `tamagawaDominantFinset` and `tamagawaHeckeOp`.
- `PaperLib.NumberTheory.Langlands.satakeOrbitalMap_tamagawaHeckeOp_coeff`: Tamagawa's orbital Satake coefficient formula for `satakeOrbitalMap F n (tamagawaHeckeOp F n π k)`.
- `PaperLib.NumberTheory.Langlands.satakeParameterInvLPoly_twistSatakeParam_mk`, `PaperLib.NumberTheory.Langlands.satakeParameter_unramifiedEulerFactor`, `PaperLib.NumberTheory.Langlands.satakeParameter_unramifiedEulerFactor_unnormalized`, `PaperLib.NumberTheory.Langlands.satakeParameter_unramifiedEulerFactor_char_unnormalized`: Tamagawa's rational generating series and unramified Euler factor identities in `PowerSeries ℂ`.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*


### Weyl-Group Invariance of the Orbital Satake Transform for $\mathrm{GL}_n(F)$

`PaperLib.NumberTheory.Langlands.SatakeIsomorphismGLn.SatakeWeylInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/SatakeIsomorphismGLn/SatakeWeylInvariance.lean) · 3 public theorems · 9 definitions · 1,061 lines

Over a nonarchimedean local field `F`, we prove that the image of the modular-character-twisted unipotent orbital-integral Satake transform `satakeOrbitalMap F n` on `SphericalHeckeGLn F n ℂ` is invariant under the symmetric group `Equiv.Perm (Fin n)` acting on coweights `Multiplicative (Fin n → ℤ)`.

**Main declarations**

- `satakeOrbitalMap_mem_wInvariantSubalgebra`: the image of `satakeOrbitalMap F n` lies in `HeckeCosetModule.wInvariantSubalgebra (Equiv.Perm (Fin n)) ℂ (Multiplicative (Fin n → ℤ))`.
- `satakeOrbitalMap_coeff_perm`: pointwise coefficient invariance under `Equiv.Perm (Fin n)`.

**Literature-linked results**

- *theorem, exact match* — Full symmetric-group Weyl invariance of the modular-character-twisted orbital Satake transform on GL_n(F) and p-adic concrete witness. (3 declarations; Satake 1963; Gross 1998; Ngô 2010)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*; [Ngô 2010](https://doi.org/10.1007/s10240-010-0026-7), *Le lemme fondamental pour les algèbres de Lie*


### Unramified Spherical Hecke Algebra of $\mathrm{GL}_n(F)$, Iwahori Subgroup, and Orbital Satake Map

`PaperLib.NumberTheory.Langlands.SatakeIsomorphismGLn.SphericalHeckeIwahori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Langlands/SatakeIsomorphismGLn/SphericalHeckeIwahori.lean) · 32 public theorems · 10 definitions · 896 lines

Over a nonarchimedean local field `F`, we define the unramified spherical Hecke algebra `SphericalHeckeGLn F n R`, construct the standard Iwahori subgroup `iwahoriSubgroup F n` and prove its openness, compactness, finite index, and flag-stabilizer property inside `GL_n(𝒪[F])`, establish commutativity of `SphericalHeckeGLn`, and construct the modular-character-twisted unipotent orbital-integral Satake transform `satakeOrbitalMap` together with its unipotent orbital count formula using standard Lean axioms.

**Main declarations**

- `SphericalHeckeGLn`
- `residueReductionHom`, `residueReductionHom_apply`, `residueReductionHom_apply_entry`, `iwahoriSubgroup`, `iwahoriSubgroup_le_integralSubgroup`, `mem_iwahoriSubgroup_iff`, `mem_iwahoriSubgroup_iff_valuation`, `isOpen_iwahoriSubgroup`, `iwahoriOpenSubgroup`, `iwahoriOpenSubgroup_coe`, `mem_iwahoriOpenSubgroup_iff`, `isCompact_iwahoriSubgroup`, `instIsHeckeTripleIwahoriSubgroup`, `iwahoriSubgroup_eq_stabilizer_residueFlag`, `iwahoriSubgroup_finiteIndex_in_integralSubgroup`, `iwahoriSubgroup_strict_lt_integralSubgroup`
- `sphericalHeckeGLn_mul_comm`, `sphericalHeckeGLn_complex_mul_comm`, `sphericalHeckeGLn_doubleCoset_iwahoriBasis`
- `sqrtResCardUnit`, `coe_sqrtResCardUnit`, `re_coe_sqrtResCardUnit_pos`, `sqrtResCardUnit_sq`, `modularHalfCharOf`, `modularHalfCharOf_apply`, `modularHalfChar`, `modularHalfChar_apply`, `modularHalfChar_sq`
- `satakeOrbitalMap`, `satakeOrbitalMap_upperTriangular_dominant`
- `upperUnitriangularIntegral`, `mem_upperUnitriangularIntegral_iff`, `exists_cartanDiag_mul_upperUnitriangular_rep`, `cartanDiag_mul_upperUnitriangular_mk_eq_iff`, `unipotentCoset_finite`, `unipotentOrbitalCount`, `satakeOrbitalMap_coeff_eq_unipotentOrbitalSum`
- `exists_iwahoriSubgroup_strict_lt_witness`, `modularHalfChar_nontrivial_witness`: concrete non-vacuity witnesses over `ℚ_[2]`.

**Literature-linked results**

- *theorem, exact match* — Unramified spherical Hecke algebra of GL_n(F), residue reduction, Iwahori subgroup, modular half-character, unipotent orbital counts, and orbital Satake map. (10 declarations; Iwahori & Matsumoto 1965; Satake 1963; Gross 1998; Bump 1997)
- *theorem, exact match* — Openness, compactness, finite index, and flag-stabilizer property of the Iwahori subgroup, commutativity of the spherical Hecke algebra, and orbital Satake count formula. (7 declarations; Iwahori & Matsumoto 1965; Satake 1963; Gross 1998; Bump 1997)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Gross 1998](https://doi.org/10.1017/cbo9780511662010.006), *On the Satake isomorphism*


