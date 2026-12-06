# Reidemeister

Area `PaperLib.GroupTheory.Reidemeister` of DeepMind's PaperLib: 3 modules, 109 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 47 | Reidemeister Numbers, Property $R_\infty$, and $R_\infty$-Nilpotency Degree |
| `FreeAbelian` | 49 | Reidemeister Numbers on Finitely Generated Free Abelian Groups |
| `Spectrum` | 13 | Reidemeister Spectra and Burnside's Counting Formula |

### Reidemeister Numbers, Property $R_\infty$, and $R_\infty$-Nilpotency Degree

`PaperLib.GroupTheory.Reidemeister.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Reidemeister/Basic.lean) · 47 public theorems · 7 definitions · 875 lines

For a group endomorphism `F : G →* G`, `MonoidHom.TwistedConjClasses F` (defined in `PaperLib.GroupTheory.FixedSubgroup.Lang`) is the pointed quotient set `G / ~_F` of `F`-twisted conjugacy classes under the action `g x ↦ g * x * (F g)⁻¹`. Its extended cardinality `ENat.card (MonoidHom.TwistedConjClasses F) : ℕ∞` is the **Reidemeister number** `MonoidHom.reidemeisterNumber F`. A group `G` satisfies **Property $R_\infty$** (`Group.HasPropertyRInfty G`) if every automorphism `φ : MulAut G` has infinite Reidemeister number `reidemeisterNumber φ.toMonoidHom = ⊤`, and its **$R_\infty$-nilpotency degree** (`Group.rInftyNilpotencyDegree G`) is the infimum in `ℕ∞` of all `c ≥ 1` such that the nilpotent quotient `G ⧸ (⊤ : Subgroup G).lowerCentralSeries c` (corresponding in Mathlib's 0-based lower central series to `G / γ_{c+1}(G)`) satisfies Property $R_\infty$.

**Main declarations**

- `MonoidHom.reidemeisterNumber`, `MonoidHom.reidemeisterNumber_def`, `MonoidHom.reidemeisterNumber_pos`, `MonoidHom.reidemeisterNumber_eq_top_iff`, `MonoidHom.reidemeisterNumber_lt_top_iff`, `MonoidHom.reidemeisterNumber_eq_one_iff`, `MonoidHom.reidemeisterNumber_eq_one_iff_surjective_commutatorMap`, `MonoidHom.reidemeisterNumber_le_card`, `MonoidHom.reidemeisterNumber_lt_top_of_finite`: Reidemeister number of a group endomorphism and basic positivity, finiteness, and triviality characterizations.
- `MulEquiv.twistedConjClassesEquiv`, `MulEquiv.reidemeisterNumber_eq`, `MulEquiv.reidemeisterNumber_mulAut_congr`: isomorphism invariance of twisted conjugacy classes and Reidemeister numbers along intertwining group isomorphisms.
- `QuotientGroup.reidemeisterNumber_descendEnd_le`, `QuotientGroup.reidemeisterNumber_eq_top_of_descendEnd`: Gonçalves–Wong quotient descent inequality `R(F̄) ≤ R(F)` along an `F`-invariant normal subgroup.
- `QuotientGroup.reidemeisterNumber_le_card_mul_descendEnd`, `QuotientGroup.reidemeisterNumber_eq_top_iff_descendEnd_of_finite`: normal-kernel upper bound `R(F) ≤ ENat.card N * R(F̄)` and infinite-Reidemeister equivalence when `N` is finite.
- `Group.HasPropertyRInfty`, `Group.hasPropertyRInfty_def`, `Group.hasPropertyRInfty_iff`, `MulEquiv.hasPropertyRInfty_iff`, `Group.not_hasPropertyRInfty_of_finite`, `Group.hasPropertyRInfty_of_quotient_characteristic`: Property $R_\infty$, isomorphism invariance, failure for finite groups, and ascent from characteristic quotients.
- `Group.rInftyNilpotencyDegree`, `Group.rInftyNilpotencyDegree_def`, `Group.rInftyNilpotencyDegree_eq_top_iff`, `Group.rInftyNilpotencyDegree_lt_top_iff`, `Group.le_rInftyNilpotencyDegree_iff`, `Group.rInftyNilpotencyDegree_le_natCast`, `Group.exists_eq_rInftyNilpotencyDegree_of_lt_top`, `Group.hasPropertyRInfty_of_rInftyNilpotencyDegree_lt_top`, `Group.rInftyNilpotencyDegree_eq_top_of_not_hasPropertyRInfty`, `Group.hasPropertyRInfty_lowerCentralSeries_quotient_mono`, `MulEquiv.rInftyNilpotencyDegree_eq`: $R_\infty$-nilpotency degree, extremal and realization characterizations, isomorphism invariance, and ascent to `G` and higher nilpotent quotients.
- `Multiplicative.reidemeisterNumber_inv_zmod_three_witness`, `Multiplicative.reidemeisterNumber_inv_int`, `Multiplicative.not_hasPropertyRInfty_int`, `Multiplicative.rInftyNilpotencyDegree_int_eq_top`, `DihedralGroup.hasPropertyRInfty_zero`, `DihedralGroup.not_hasPropertyRInfty_of_ne_zero`: nontrivial finite and infinite group witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Reidemeister.Basic` covering reidemeister numbers of group endomorphisms via twisted conjugacy classes, quotient descent, Property R_infinity, and R_infinity-nilpotency degree. (47 declarations; Jiang 1983; Fel'shtyn 2000; Fel'shtyn & Hill 1994; Fel'shtyn, Hill & Wong 1995)

**Sources**: [Jiang 1983](https://doi.org/10.1090/conm/014), *Lectures on Nielsen Fixed Point Theory*; [Fel'shtyn 2000](https://doi.org/10.1090/memo/0699), *Dynamical zeta functions, Nielsen theory and Reidemeister torsion*; [Fel'shtyn & Hill 1994](https://doi.org/10.1007/bf00961408), *The Reidemeister zeta function with applications to Nielsen theory and a connection with Reidemeister torsion*; [Fel'shtyn, Hill & Wong 1995](https://doi.org/10.1016/0166-8641(94)00011-8), *Reidemeister numbers of equivariant maps*; [Fel'shtyn & Troitsky 2007](https://doi.org/10.1007/978-3-8348-0352-8_6), *A twisted Burnside theorem for countable groups and Reidemeister numbers*; [Gonçalves & Wong 2003](https://doi.org/10.1112/s0024609302001832), *Twisted conjugacy classes in exponential growth groups*; [Gonçalves & Wong 2009](https://doi.org/10.1515/crelle.2009.058), *Twisted conjugacy classes in nilpotent groups*


### Reidemeister Numbers on Finitely Generated Free Abelian Groups

`PaperLib.GroupTheory.Reidemeister.FreeAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Reidemeister/FreeAbelian.lean) · 49 public theorems · 5 definitions · 749 lines

For a finitely generated free abelian group `Multiplicative (Fin r → ℤ)`, every group automorphism corresponds canonically via the standard basis to an invertible integer matrix in `GL (Fin r) ℤ`, and for any integer matrix `M : Matrix (Fin r) (Fin r) ℤ` acting via `AddMonoidHom.toMultiplicative M.mulVecLin.toAddMonoidHom`, `M`-twisted conjugacy identifies the pointed set `MonoidHom.TwistedConjClasses` with the cokernel quotient `(Fin r → ℤ) ⧸ (LinearMap.range (1 - M).mulVecLin).toAddSubgroup`.

**Main declarations**

- `Multiplicative.mulAutFinIntEquivGL`, `Multiplicative.mulAutFinIntEquivGL_def`, `Multiplicative.mulAutFinIntEquivGL_mulVec`, `Multiplicative.mulAutFinIntEquivGL_symm_apply`, `Multiplicative.toAdd_mulAutFinIntEquivGL_symm_apply`, `Multiplicative.mulAutFinIntEquivGL_col`, `Multiplicative.mulAutFinIntEquivGL_apply_entry`, `Multiplicative.toMonoidHom_mulAutFinIntEquivGL_symm`: group isomorphism `MulAut (Multiplicative (Fin r → ℤ)) ≃* GL (Fin r) ℤ` and matrix-action / column compatibility lemmas.
- `Multiplicative.twistedConj_matrix_fin_int_eq`, `Multiplicative.twistedConj_fin_int_eq`, `Multiplicative.isTwistedConj_matrix_fin_int_iff`, `Multiplicative.isTwistedConj_fin_int_iff`, `Multiplicative.twistedConjClassesMatrixEquivQuotientRange`, `Multiplicative.twistedConjClassesEquivQuotientRange`, `Multiplicative.reidemeisterNumber_matrix_fin_int_eq_card_quotient`, `Multiplicative.reidemeisterNumber_fin_int_eq_card_quotient`, `Multiplicative.reidemeisterNumber_mulAut_fin_int_eq_card_quotient`: identification of `M`-twisted conjugacy classes on `Multiplicative (Fin r → ℤ)` with the cokernel `(Fin r → ℤ) ⧸ (LinearMap.range (1 - M).mulVecLin).toAddSubgroup` and of `R(M)` with its extended cardinality.
- `Matrix.natCard_quotient_range_mulVecLin_int`, `Matrix.finite_quotient_range_mulVecLin_int`, `Matrix.finite_quotient_range_mulVecLin_int_iff`, `Matrix.infinite_quotient_range_mulVecLin_iff_det_eq_zero`, `Matrix.det_one_sub_eq_zero_iff`, `Matrix.natAbs_det_one_sub`, `Matrix.hasEigenvalue_toLin'_iff`, `Matrix.hasEigenvalue_toLin'_one_iff`, `Matrix.det_sub_one_eq_zero_iff_exists_mulVec_eq`, `Matrix.det_sub_one_eq_zero_iff_hasEigenvalue_one`: cokernel index `|det A|` for integer matrices, finiteness/infiniteness dichotomy, and determinant/eigenvalue-`1` characterizations.
- `Multiplicative.reidemeisterNumber_matrix_fin_int_eq_natAbs_det`, `Multiplicative.reidemeisterNumber_gl_fin_int_eq_natAbs_det`, `Multiplicative.reidemeisterNumber_fin_int_eq_natAbs_det`, `Multiplicative.reidemeisterNumber_matrix_fin_int_tfae`, `Multiplicative.reidemeisterNumber_fin_int_tfae`: exact Reidemeister number formula `|(M - 1).det|` when `(M - 1).det ≠ 0` and five-way `TFAE` characterization of `R(φ) = ⊤`.
- `Multiplicative.reidemeisterNumber_neg_one_fin_int`, `Multiplicative.reidemeisterNumber_inv_fin_int`, `Multiplicative.not_hasPropertyRInfty_fin_int`, `Multiplicative.rInftyNilpotencyDegree_fin_int_eq_top`: `R(-1) = 2 ^ r` and failure of Property $R_\infty$ for `Multiplicative (Fin r → ℤ)`.
- `Multiplicative.shearFinTwo`, `Multiplicative.shearFinTwo_def`, `Multiplicative.coe_shearFinTwo`, `Multiplicative.hasEigenvalue_one_shearFinTwo`, `Multiplicative.reidemeisterNumber_shearFinTwo`, `Multiplicative.reidemeisterNumber_shear_fin_two_witness`, `Multiplicative.reidemeisterNumber_neg_one_fin_two_witness`: concrete `r = 2` witnesses (shear matrix with eigenvalue `1` and `R = ⊤`; negation `-1` with `R = 4`).

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Reidemeister.FreeAbelian` covering reidemeister numbers on finitely generated free abelian groups Z^r via GL_r(Z), cokernel quotients, the determinant formula |det(M - I)|, and failure of Property R_infinity. (49 declarations; Jiang 1983; Fel'shtyn 2000; Fel'shtyn & Hill 1994; Gonçalves & Wong 2009)

**Sources**: [Jiang 1983](https://doi.org/10.1090/conm/014), *Lectures on Nielsen Fixed Point Theory*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Fel'shtyn 2000](https://doi.org/10.1090/memo/0699), *Dynamical zeta functions, Nielsen theory and Reidemeister torsion*; [Fel'shtyn & Hill 1994](https://doi.org/10.1007/bf00961408), *The Reidemeister zeta function with applications to Nielsen theory and a connection with Reidemeister torsion*; [Gonçalves & Wong 2009](https://doi.org/10.1515/crelle.2009.058), *Twisted conjugacy classes in nilpotent groups*


### Reidemeister Spectra and Burnside's Counting Formula

`PaperLib.GroupTheory.Reidemeister.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Reidemeister/Spectrum.lean) · 13 public theorems · 5 definitions · 344 lines

For a group $G$, the *Reidemeister spectrum* $\mathrm{Spec}_R(G) = \{R(\varphi) \mid \varphi \in \mathrm{Aut}(G)\} \subseteq \mathbb{N}_0 \cup \{\infty\}$ collects the Reidemeister numbers of all automorphisms of $G$. Building on `PaperLib.GroupTheory.Reidemeister.Basic`, this module establishes:

1. **Identity and finite-group Reidemeister numbers**: identification of $R(\mathrm{id}_G)$ with the cardinality of `ConjClasses G` (and with $|G|$ when $G$ is abelian), natural-number cardinality formula for finite groups, and the infinite witness $R(\mathrm{id}_{\mathbb{Z}}) = \infty$.
2. **Burnside's formula for Reidemeister numbers of finite groups**: applying Burnside's lemma to the left twisted-conjugation action $g \circ x = g x F(g)^{-1}$ yields $|G| \cdot R(F) = \sum_{g \in G} |\{x \in G \mid g x F(g)^{-1} = x\}| = \sum_{g \in G} |\{x \in G \mid F(g) = x^{-1} g x\}|$, together with the exact division formula in `ℕ` and `ℕ∞`.
3. **Reidemeister spectrum API and Property $R_\infty$**: `Group.reidemeisterSpectrum`, isomorphism invariance `Group.reidemeisterSpectrum_congr`, membership of the number of ordinary conjugacy classes `Group.conjClasses_mem_reidemeisterSpectrum`, characterization `Group.hasPropertyRInfty_iff_reidemeisterSpectrum_eq_singleton`, and the concrete finite spectrum witness $\mathrm{Spec}_R(C_3) = \{1, 3\}$.

**Main declarations**

- `MonoidHom.reidemeisterNumber_eq_natCard`, `MonoidHom.reidemeisterNumber_id`, `MonoidHom.reidemeisterNumber_id_commGroup`, `MonoidHom.reidemeisterNumber_id_multiplicative_int`
- `MonoidHom.natCard_twistedConjClasses_mul_card`, `MonoidHom.natCard_twistedConjClasses_mul_card_conj`, `MonoidHom.reidemeisterNumber_eq_sum_div`
- `Group.reidemeisterSpectrum`, `Group.reidemeisterSpectrum_def`, `Group.mem_reidemeisterSpectrum_iff`, `Group.reidemeisterSpectrum_congr`, `Group.conjClasses_mem_reidemeisterSpectrum`, `Group.hasPropertyRInfty_iff_reidemeisterSpectrum_eq_singleton`, `Group.reidemeisterSpectrum_multiplicative_zmod_three`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Reidemeister.Spectrum` covering reidemeister spectra of groups, identity and finite-group Reidemeister numbers, Burnside's twisted-conjugation counting formula, and characterization of Property R_infinity. (13 declarations; Fel'shtyn & Troitsky 2007; Fel'shtyn 2000; Senden 2023; Senden 2025)

**Sources**: [Jiang 1983](https://doi.org/10.1090/conm/014), *Lectures on Nielsen Fixed Point Theory*; [Fel'shtyn & Troitsky 2007](https://doi.org/10.1007/978-3-8348-0352-8_6), *A twisted Burnside theorem for countable groups and Reidemeister numbers*; [Fel'shtyn 2000](https://doi.org/10.1090/memo/0699), *Dynamical zeta functions, Nielsen theory and Reidemeister torsion*; [Senden 2023](https://doi.org/10.1515/jgth-2022-0159), *The Reidemeister spectrum of direct products of nilpotent groups*; [Senden 2025](https://arxiv.org/abs/2502.16651), *The product formula for Reidemeister numbers on nilpotent groups*


