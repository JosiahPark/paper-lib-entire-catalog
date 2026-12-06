# Iwasawa Tate Twist Fitting

Area `PaperLib.NumberTheory.IwasawaTateTwistFitting` of DeepMind's PaperLib: 8 modules, 265 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraStructure` | 29 | Iwasawa Algebra Structure, Completed Group Algebra Coordinates, and Weierstrass Decomposition |
| `CoinvariantDiscrepancy` | 14 | Coinvariant–Fitting Discrepancy, Pseudo-Null Boundary Ratios, and $p$-adic Witnesses |
| `CoinvariantEuler` | 11 | Twisted Coinvariants, Invariants, Herbrand Ratios, and Level-`n` Euler Quotients |
| `FittingCharacteristic` | 34 | Fitting Ideals, Projective Dimension, Characteristic Ideals, and DVR Cardinality |
| `IwasawaTwistFitting` | 27 | Unified Iwasawa Algebra Structure, Fitting Ideals, and Tate-Twist Coinvariants |
| `PseudoNullFree` | 41 | Maximal Pseudo-Null Submodules, Syzygy Freeness, and Fitting Exactness |
| `SpecializationFitting` | 38 | Fitting Ideal Specialization under Tate Twists |
| `TateTwistAction` | 71 | Principal-Unit Tate-Twist Automorphisms and Module Invariants over `O⟦X⟧` |

### Iwasawa Algebra Structure, Completed Group Algebra Coordinates, and Weierstrass Decomposition

`PaperLib.NumberTheory.IwasawaTateTwistFitting.AlgebraStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/AlgebraStructure.lean) · 29 public theorems · 4 definitions · 612 lines

Let $p$ be a prime and let $\mathcal{O}$ be a local ring complete for its maximal ideal $\mathfrak{m}_{\mathcal{O}}$ with $p \in \mathfrak{m}_{\mathcal{O}}$ (in particular, a complete discrete valuation ring of mixed characteristic $(0, p)$ with uniformizer $\varpi$ and finite residue field $k$). This module assembles and extends the structural foundations of the Iwasawa algebra $\Lambda = \mathcal{O}\llbracket X \rrbracket$:

1. **Completed group algebra coordinates**:
- For any commutative compact totally disconnected procyclic pro-$p$ group $\Gamma$ with topological generator $\gamma \in \Gamma$ of infinite order, `NumberTheory.IwasawaTateTwistFitting.procyclicCompletedGroupAlgebraEquiv` constructs the canonical $\mathcal{O}$-algebra isomorphism $\mathcal{O}\llbracket X \rrbracket \simeq_{\mathcal{O}} \mathcal{O}\llbracket \Gamma \rrbracket$ sending $1 + X \mapsto [\gamma]$ (`X ↦ [\gamma] - 1`).
- Over $\mathbb{Z}_p$ endowed with the product topology on $\mathbb{Z}_p\llbracket X \rrbracket$ and the inverse-limit topology on $\mathbb{Z}_p\llbracket \Gamma \rrbracket$, `NumberTheory.IwasawaTateTwistFitting.continuousCompletedCoordinateEquiv` upgrades this to a bundled topological $\mathbb{Z}_p$-algebra equivalence $\mathbb{Z}_p\llbracket X \rrbracket \simeq_{A[\mathbb{Z}_p]} \mathbb{Z}_p\llbracket \Gamma \rrbracket$, and `NumberTheory.IwasawaTateTwistFitting.continuousCompletedCoordinateRingEquiv` provides the underlying `ContinuousRingEquiv` (`≃ₜ+*`).
2. **Distinguished polynomials and Serre–Iwasawa structure theory**:
- Explicit coefficient criterion for distinguished polynomials over a discrete valuation ring (`NumberTheory.IwasawaTateTwistFitting.isDistinguishedAt_maximalIdeal_iff_dvr`, `NumberTheory.IwasawaTateTwistFitting.dvd_coeff_of_isDistinguishedAt_dvr`), building directly on Mathlib and TauCeti Weierstrass division/preparation and two-dimensional regular local UFD foundations.
- Explicit torsion elementary decomposition with free rank $r = 0$ (`NumberTheory.IwasawaTateTwistFitting.structure_isPseudoIsomorphism_elementary_torsion`), finiteness characterization of pseudo-null modules and pseudo-isomorphisms when $\mathcal{O} / \mathfrak{m}_{\mathcal{O}}$ is finite (`NumberTheory.IwasawaTateTwistFitting.isPseudoNull_iff_finite_powerSeries`, `NumberTheory.IwasawaTateTwistFitting.isPseudoIsomorphism_iff_finite_powerSeries`), and short-exact-sequence invariant multiplicativity/additivity (`NumberTheory.IwasawaTateTwistFitting.invariants_exact_powerSeries`).
3. **Concrete `[Nontrivial]` witness over $\mathbb{Z}_p\llbracket X \rrbracket$**:
- `NumberTheory.IwasawaTateTwistFitting.padicInt_iwasawaAlgebra_structure_witness`, exhibiting the topological coordinate `ℤ_[p]⟦X⟧ ≃A[ℤ_[p]] completedGroupAlgebra ℤ_[p] (Multiplicative ℤ_[p])`, the Weierstrass factorization $p(X^2 + p)$ with $\mu = 1$ and $\lambda = 2$ (both for the power series and for the quotient module), and the height-one primes $(p)$ and $(X^2 + p)$.

**Public declarations** (extracted from source; the module docstring lists none)

`procyclicCompletedGroupAlgebraEquiv`, `procyclicCompletedGroupAlgebraEquiv_def`, `procyclicCompletedGroupAlgebraEquiv_one_add_X`, `procyclicCompletedGroupAlgebraEquiv_X`, `procyclicCompletedGroupAlgebraEquiv_symm_of`, `continuousCompletedCoordinateEquiv`, `toAlgEquiv_continuousCompletedCoordinateEquiv`, `continuousCompletedCoordinateEquiv_X`, `continuousCompletedCoordinateEquiv_one_add_X`, `continuousCompletedCoordinateEquiv_symm_of`, `continuousCompletedCoordinateEquiv_binomialSeries`, `continuousCompletedCoordinateRingEquiv`, `toRingEquiv_continuousCompletedCoordinateRingEquiv`, `continuousCompletedCoordinateRingEquiv_apply`, `continuousCompletedCoordinateRingEquiv_symm_apply`, `continuousCompletedCoordinateRingEquiv_X`, `continuousCompletedCoordinateRingEquiv_one_add_X`, `continuousCompletedCoordinateRingEquiv_symm_of`, `continuousPadicIwasawaEquiv`, `continuousPadicIwasawaEquiv_def`, `continuousPadicIwasawaEquiv_X`, `continuousPadicIwasawaEquiv_one_add_X`, `continuousPadicIwasawaEquiv_symm_of`, `continuousPadicIwasawaEquiv_binomialSeries`, `not_isOfFinOrder_ofAdd_one_padicInt`, `procyclicCompletedGroupAlgebraEquiv_eq_continuousPadicIwasawaEquiv`, `isDistinguishedAt_maximalIdeal_iff_dvr`, `dvd_coeff_of_isDistinguishedAt_dvr`, `structure_isPseudoIsomorphism_elementary_torsion`, `isPseudoNull_iff_finite_powerSeries`, `isPseudoIsomorphism_iff_finite_powerSeries`, `invariants_exact_powerSeries`, `padicInt_iwasawaAlgebra_structure_witness`

**Literature-linked results**

- *theorem, exact match* — bicontinuous O-algebra equivalence sending the procyclic generator to 1 + X, augmentation-ideal identification with (X), and finite-level group-ring quotient compatibility. (29 declarations; Washington 1997; Iwasawa 1973; Lang 1990)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Iwasawa 1973](https://doi.org/10.2307/1970784), *On Z l -Extensions of Algebraic Number Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*


### Coinvariant–Fitting Discrepancy, Pseudo-Null Boundary Ratios, and $p$-adic Witnesses

`PaperLib.NumberTheory.IwasawaTateTwistFitting.CoinvariantDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/CoinvariantDiscrepancy.lean) · 14 public theorems · 0 definitions · 982 lines

Building on `PaperLib.NumberTheory.IwasawaTateTwistFitting.CoinvariantEuler` and `PaperLib.NumberTheory.IwasawaTateTwistFitting.SpecializationFitting` (using standard Lean axioms only), this module proves the exact discrepancy formulas relating coinvariant cardinalities, specialized Fitting ideals, and pseudo-null boundary invariants:

1. **Exact Fitting–coinvariant discrepancy at $\Gamma$**:
- `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_coinvariant_tateTwist_eq`: Cornut–Vatsal specialization $\mathrm{Fitt}_0^{\mathcal{O}}(M(j)_\Gamma) = \mathrm{ev}_{u,j}(\mathrm{Fitt}_0^\Lambda(M_{\mathrm{pn}})) \cdot \mathrm{ev}_{u,j}(\mathrm{char}_\Lambda(M))$;
- `NumberTheory.IwasawaTateTwistFitting.length_torsionBy_X_tateTwist_eq`: exact $\mathcal{O}$-length identification of $M(j)^\Gamma$ with $\mathcal{O} / \mathrm{ev}_{u,j}(\mathrm{Fitt}_0^\Lambda(M_{\mathrm{pn}}))$;
- `NumberTheory.IwasawaTateTwistFitting.natCard_torsionBy_X_tateTwist_eq`, `natCard_quotSMulTop_tateTwist_eq_natCard_quotient_fittingIdeal`, `NumberTheory.IwasawaTateTwistFitting.natCard_quotSMulTop_tateTwist_eq_mul_natCard_quotient`, and `NumberTheory.IwasawaTateTwistFitting.padicInt_natCard_quotSMulTop_tateTwist_eq_mul_inv_norm`.
2. **Level-$n$ ($\Gamma_n$, $\omega_{p,n}$) pseudo-null-free vanishing and boundary ratio**:
- `NumberTheory.IwasawaTateTwistFitting.torsionBy_omegaSeries_tateTwist_eq_bot_of_pseudoNullFree` and `natCard_quotSMulTop_tateTwist_level_eq_of_pseudoNullFree`; - `torsionBy_omegaSeries_tateTwist_pseudoNullSubmodule_equiv`, `NumberTheory.IwasawaTateTwistFitting.natCard_quotSMulTop_tateTwist_level_eq_boundary_mul`, and `padicInt_natCard_quotSMulTop_tateTwist_level_eq_boundary_mul`.
3. **Concrete $p$-adic discrepancy and finite-level witnesses**:
- `NumberTheory.IwasawaTateTwistFitting.padicInt_one_add_p_infinite_order`: $u = 1 + p \in \mathbb{Z}_p^\times$ has infinite order for every prime $p$;
- `NumberTheory.IwasawaTateTwistFitting.padicInt_coinvariantDiscrepancy_witness`: $M = \Lambda / (X - (u^2 - 1)) \times \Lambda / (p, X)$ with $u = 1 + p$, checking exact finiteness iff $j \ne -2$, exact jump by $p$ in $\#M(j)_\Gamma$ vs. $|u^{j+2} - 1|_p^{-1}$, exact equality with $\#(\mathbb{Z}_p / \mathrm{Fitt}_0^{\mathbb{Z}_p}(M(j)_\Gamma))$, and cancellation of $\mathbb{Z}/p\mathbb{Z}$ in the Herbrand ratio;
- `NumberTheory.IwasawaTateTwistFitting.padicInt_level_coinvariant_witness`: explicit level-$n$ computation on $\Lambda / (p) \times \Lambda / (p, X)$.

**Public declarations** (extracted from source; the module docstring lists none)

`fittingIdeal_zero_coinvariant_tateTwist_eq`, `length_torsionBy_X_tateTwist_eq`, `natCard_torsionBy_X_tateTwist_eq`, `natCard_quotSMulTop_tateTwist_eq_natCard_quotient_fittingIdeal`, `natCard_quotSMulTop_tateTwist_eq_mul_natCard_quotient`, `padicInt_natCard_quotSMulTop_tateTwist_eq_mul_inv_norm`, `torsionBy_omegaSeries_tateTwist_eq_bot_of_pseudoNullFree`, `natCard_quotSMulTop_tateTwist_level_eq_of_pseudoNullFree`, `torsionBy_omegaSeries_tateTwist_pseudoNullSubmodule_equiv`, `natCard_quotSMulTop_tateTwist_level_eq_boundary_mul`, `padicInt_natCard_quotSMulTop_tateTwist_level_eq_boundary_mul`, `padicInt_one_add_p_infinite_order`, `padicInt_coinvariantDiscrepancy_witness`, `padicInt_level_coinvariant_witness`

**Literature-linked results**

- *theorem, close match* — Exact sequence relating coinvariants and invariants under 1 + X - u, Herbrand quotient length formulas over discrete valuation rings, and discrepancy bounds from maximal pseudo-null submodules. (14 declarations; Kurihara 2003; Cornut & Vatsal 2007; Iwasawa 1973)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornut & Vatsal 2007](https://doi.org/10.1017/cbo9780511721267.005), *Nontriviality of Rankin-Selberg L-functions and CM points*; [Iwasawa 1973](https://doi.org/10.2307/1970784), *On Z l -Extensions of Algebraic Number Fields*


### Twisted Coinvariants, Invariants, Herbrand Ratios, and Level-`n` Euler Quotients

`PaperLib.NumberTheory.IwasawaTateTwistFitting.CoinvariantEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/CoinvariantEuler.lean) · 11 public theorems · 8 definitions · 1,224 lines

Building on `PaperLib.NumberTheory.IwasawaTateTwistFitting.TateTwistAction` and `PaperLib.NumberTheory.IwasawaTateTwistFitting.FittingCharacteristic` (using standard Lean axioms only), this module proves finiteness, exact length and cardinality formulas, rational Herbrand ratios, and finite-level (`Γ_n`, `ω_{p,n}`) twisted Euler-quotient theorems for Tate twists `NumberTheory.IwasawaTateTwistFitting.TateTwist O u hu j M`:

1. **Greenberg's Lemma (`private`)**: self-contained length and finiteness identities at $X = 0$.
2. **Twisted coinvariants, invariants, and rational Herbrand ratios**: `NumberTheory.IwasawaTateTwistFitting.quotSMulTopXTateTwistEquiv`, `NumberTheory.IwasawaTateTwistFitting.torsionByXTateTwistEquiv`, `NumberTheory.IwasawaTateTwistFitting.finite_coinvariant_and_invariant_tateTwist`, `NumberTheory.IwasawaTateTwistFitting.eulerChar_length_enat_tateTwist_eq`, `NumberTheory.IwasawaTateTwistFitting.eulerChar_length_tateTwist_eq`, `NumberTheory.IwasawaTateTwistFitting.natCard_quotSMulTop_tateTwist_eq`, `NumberTheory.IwasawaTateTwistFitting.natCard_quotSMulTop_tateTwist_eq_of_pseudoNullFree`, `NumberTheory.IwasawaTateTwistFitting.herbrandRatio_tateTwist_eq`, `NumberTheory.IwasawaTateTwistFitting.padicInt_herbrandRatio_tateTwist_eq`, and `NumberTheory.IwasawaTateTwistFitting.cofinite_finite_coinvariant_tateTwist`.
3. **Level-`n` (`Γ_n`, `ω_{p,n}`) twisted Euler-quotient theorems**: `NumberTheory.IwasawaTateTwistFitting.finite_coinvariant_and_invariant_tateTwist_level_iff` and `natCard_quotSMulTop_tateTwist_level_div_natCard_torsionBy_eq`.
4. **Witness**: `NumberTheory.IwasawaTateTwistFitting.padicInt_tateTwist_euler_witness` over $\mathbb{Z}_p\llbracket X \rrbracket$.

**Public declarations** (extracted from source; the module docstring lists none)

`quotSMulTopXTateTwistEquiv`, `torsionByXTateTwistEquiv`, `finite_coinvariant_and_invariant_tateTwist`, `eulerChar_length_enat_tateTwist_eq`, `eulerChar_length_tateTwist_eq`, `natCard_quotSMulTop_tateTwist_eq`, `natCard_quotSMulTop_tateTwist_eq_of_pseudoNullFree`, `cofinite_finite_coinvariant_tateTwist`, `herbrandRatio_tateTwist_eq`, `padicInt_herbrandRatio_tateTwist_eq`, `finite_coinvariant_and_invariant_tateTwist_level_iff`, `natCard_quotSMulTop_tateTwist_level_div_natCard_torsionBy_eq`, `padicInt_tateTwist_euler_witness`

**Literature-linked results**

- *theorem, close match* — Simultaneous finiteness of twisted coinvariants and invariants, exact DVR length/cardinality Euler characteristic formula from specialized characteristic ideals, and exact coinvariant order when PseudoNullFree. (11 declarations; Neukirch, Schmidt & Wingberg 2008; Kurihara 2003; Cornut & Vatsal 2007)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornut & Vatsal 2007](https://doi.org/10.1017/cbo9780511721267.005), *Nontriviality of Rankin-Selberg L-functions and CM points*


### Fitting Ideals, Projective Dimension, Characteristic Ideals, and DVR Cardinality

`PaperLib.NumberTheory.IwasawaTateTwistFitting.FittingCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/FittingCharacteristic.lean) · 34 public theorems · 0 definitions · 1,063 lines

Self-contained homological and arithmetic comparison (using standard Lean axioms) between $\mathrm{Fitt}_0^A(M)$, $\mathrm{pd}_A(M)$, $\mathrm{char}_A(M)$, and finite-length cardinality over discrete valuation rings:

1. **Torsion detection, height-one localization, and universal containment** (building on Fitting ideal functoriality from `TauCeti.RingTheory.FittingIdeal` and `PaperLib.NumberTheory.IwasawaTateTwistFitting.PseudoNullFree`): `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_ne_bot_iff_isTorsion`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_eq_bot_iff_not_isTorsion`, `NumberTheory.IwasawaTateTwistFitting.map_charIdeal_localization_atPrime`, `NumberTheory.IwasawaTateTwistFitting.map_fittingIdeal_zero_localization_atPrime`, `map_fittingIdeal_zero_eq_map_charIdeal_localization_atPrime`, `fittingIdeal_zero_localizedModule_atPrime_eq_map_charIdeal`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_le_charIdeal`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_le_span_singleton_iff_charIdeal_le`, and `isTorsion_and_fittingIdeal_zero_eq_charIdeal_of_square_free_resolution`.
2. **Projective dimension $\le 1$ and `NumberTheory.IwasawaTateTwistFitting.PseudoNullFree`**: `hasProjectiveDimensionLE_one_of_short_projective_resolution`, `NumberTheory.IwasawaTateTwistFitting.hasProjectiveDimensionLE_one_of_short_free_resolution`, `NumberTheory.IwasawaTateTwistFitting.hasProjectiveDimensionLE_one_of_pseudoNullFree`, `NumberTheory.IwasawaTateTwistFitting.pseudoNullFree_of_hasProjectiveDimensionLE_one`, `NumberTheory.IwasawaTateTwistFitting.hasProjectiveDimensionLE_one_iff_pseudoNullFree`, `NumberTheory.IwasawaTateTwistFitting.projectiveDimension_eq_two_of_not_pseudoNullFree`, and `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_eq_charIdeal_tfae`.
3. **Cornut–Vatsal factorization and $\mathcal{O}\llbracket X \rrbracket$ specialization**: `fittingIdeal_zero_eq_fittingIdeal_maxPseudoNull_mul_charIdeal` (via `NumberTheory.IwasawaTateTwistFitting.pseudoNullSubmodule`), `NumberTheory.IwasawaTateTwistFitting.exists_maximalIdeal_pow_mul_charIdeal_le_fittingIdeal`, `NumberTheory.IwasawaTateTwistFitting.cornutVatsal_factorization`, `NumberTheory.IwasawaTateTwistFitting.fittZero_eq_charIdeal_powerSeries_iff`, `fittingIdeal_zero_eq_charIdeal_iff_pseudoNullFree_powerSeries`, `hasProjectiveDimensionLE_one_iff_pseudoNullFree_powerSeries`, and `hasProjectiveDimensionLE_one_and_fitt_eq_char_of_no_nontrivial_finite_submodule`.
4. **Exact DVR length and cardinality formula via $\mathrm{Fitt}_0$**: `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_dvr_eq_pow_maximalIdeal`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_dvr_eq_span_pow`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_dvr_ne_bot`, `NumberTheory.IwasawaTateTwistFitting.length_quotient_fittingIdeal_zero_dvr`, `NumberTheory.IwasawaTateTwistFitting.length_ne_top_iff_finite_and_isTorsion_dvr`, `NumberTheory.IwasawaTateTwistFitting.finite_of_isTorsion_of_dvr`, `NumberTheory.IwasawaTateTwistFitting.natCard_eq_natCard_residueField_pow_length_dvr`, and `NumberTheory.IwasawaTateTwistFitting.natCard_quotient_fittingIdeal_zero_dvr`.
5. **Concrete `[Nontrivial]` witnesses over $\mathbb{Z}_p\llbracket X \rrbracket$ and $\mathbb{Z}_p$**: `NumberTheory.IwasawaTateTwistFitting.padicPowerSeries_eisenstein_fittingCharacteristic_witness`, `NumberTheory.IwasawaTateTwistFitting.padicPowerSeries_pseudoNull_fittingCharacteristic_witness`, and `NumberTheory.IwasawaTateTwistFitting.padicInt_dvr_fitting_cardinality_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`fittingIdeal_zero_eq_bot_iff_not_isTorsion`, `fittingIdeal_zero_ne_bot_iff_isTorsion`, `map_charIdeal_localization_atPrime`, `map_fittingIdeal_zero_localization_atPrime`, `map_fittingIdeal_zero_eq_map_charIdeal_localization_atPrime`, `fittingIdeal_zero_localizedModule_atPrime_eq_map_charIdeal`, `fittingIdeal_zero_le_charIdeal`, `fittingIdeal_zero_le_span_singleton_iff_charIdeal_le`, `isTorsion_and_fittingIdeal_zero_eq_charIdeal_of_square_free_resolution`, `hasProjectiveDimensionLE_one_of_short_projective_resolution`, `hasProjectiveDimensionLE_one_of_short_free_resolution`, `hasProjectiveDimensionLE_one_of_pseudoNullFree`, `pseudoNullFree_of_hasProjectiveDimensionLE_one`, `hasProjectiveDimensionLE_one_iff_pseudoNullFree`, `projectiveDimension_eq_two_of_not_pseudoNullFree`, `fittingIdeal_zero_eq_fittingIdeal_maxPseudoNull_mul_charIdeal`, `exists_maximalIdeal_pow_mul_charIdeal_le_fittingIdeal`, `fittingIdeal_zero_eq_charIdeal_tfae`, `cornutVatsal_factorization`, `fittZero_eq_charIdeal_powerSeries_iff`, `fittingIdeal_zero_eq_charIdeal_iff_pseudoNullFree_powerSeries`, `hasProjectiveDimensionLE_one_iff_pseudoNullFree_powerSeries`, `hasProjectiveDimensionLE_one_and_fitt_eq_char_of_no_nontrivial_finite_submodule`, `fittingIdeal_zero_dvr_eq_pow_maximalIdeal`, `fittingIdeal_zero_dvr_eq_span_pow`, `fittingIdeal_zero_dvr_ne_bot`, `length_quotient_fittingIdeal_zero_dvr`, `length_ne_top_iff_finite_and_isTorsion_dvr`, `finite_of_isTorsion_of_dvr`, `natCard_eq_natCard_residueField_pow_length_dvr`, `natCard_quotient_fittingIdeal_zero_dvr`, `padicPowerSeries_eisenstein_fittingCharacteristic_witness`, `padicPowerSeries_pseudoNull_fittingCharacteristic_witness`, `padicInt_dvr_fitting_cardinality_witness`

**Literature-linked results**

- *theorem, exact match* — Exact factorization Fitt_0(M) = Fitt_0(M_pn) * char(M) for torsion Iwasawa modules of projective dimension &lt;= 1 on M / M_pn, and DVR length identity length(O / Fitt_0(N)) = length(N). (34 declarations; Kurihara 2003; Cornut & Vatsal 2007; Northcott 1976)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornut & Vatsal 2007](https://doi.org/10.1017/cbo9780511721267.005), *Nontriviality of Rankin-Selberg L-functions and CM points*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*


### Unified Iwasawa Algebra Structure, Fitting Ideals, and Tate-Twist Coinvariants

`PaperLib.NumberTheory.IwasawaTateTwistFitting.IwasawaTwistFitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/IwasawaTwistFitting.lean) · 27 public theorems · 5 definitions · 766 lines

Primary unifying entry module for `PaperLib/NumberTheory/IwasawaTateTwistFitting/`. Building on `AlgebraStructure`, `PseudoNullFree`, `FittingCharacteristic`, `TateTwistAction`, `SpecializationFitting`, `CoinvariantEuler`, and `CoinvariantDiscrepancy` (under standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound` only), this module provides:

1. **Algebra-equivalence scalar pullback (`AlgEquivPullback`)**: functorial pullback of a module `M` along any `O`-algebra equivalence `φ : A ≃ₐ[O] B` (in particular `procyclicCompletedGroupAlgebraEquiv : O⟦X⟧ ≃ₐ[O] completedGroupAlgebra O Γ`), with full `@[ext]` / `@[simp, grind =]` API, diamond-free base `O`-tower over `O⟦X⟧`, and exact transport of `Module.Finite`, `Module.IsTorsion`, `IsPseudoNull`, `PseudoNullFree`, `fittingIdeal`, and `charIdeal`.
2. **End-to-end synthesis theorems**:
- `iwasawaModule_procyclic_twist_fitting_synthesis` and `iwasawaModule_procyclic_fitting_specialization`, uniting the completed group-algebra coordinate `O⟦X⟧ ≃ₐ[O] O⟦Γ⟧`, Serre–Iwasawa torsion decomposition, Cornut–Vatsal factorization, cofinite finiteness of twisted invariants/coinvariants, Herbrand ratio, and Fitting specialization;
- `iwasawaModule_no_finite_submodule_twist_synthesis` and `iwasawaModule_no_finite_submodule_fitting_specialization`, linking the absence of nontrivial finite submodules to `pd_Λ ≤ 1`, `Fitt_0^Λ = char_Λ`, trivial invariants `M(j)^Γ = 0`, and exact coinvariant cardinality and Fitting specialization;
- `iwasawaModule_level_twist_fitting_euler_synthesis`, uniting level-`n` (`Γ_n`, `ω_{p,n}`) Fitting specialization, finiteness criteria, pseudo-null boundary ratios, and pseudo-null-free collapse.
3. **Master `[Nontrivial]` witness (`padicInt_iwasawaModuleTwistFitting_master_witness`)**: simultaneously verifying the topological coordinate `ℤ_[p]⟦X⟧ ≃A[ℤ_[p]] ℤ_[p]⟦ℤ_[p]⟧`, the projective-dimension separation `Λ / (p, X)` (`pd = 2`) vs. `Λ / (X^2 + p)` (`pd ≤ 1`), and the explicit coinvariant discrepancy on `Λ / (X - (u^2 - 1)) × Λ / (p, X)` (`u = 1 + p`).

**Public declarations** (extracted from source; the module docstring lists none)

`AlgEquivPullback`, `AlgEquivPullback.ringHom`, `AlgEquivPullback.symmRingHom`, `AlgEquivPullback.ringHom_apply`, `AlgEquivPullback.symmRingHom_apply`, `ofPullback_zero`, `ofPullback_add`, `ofPullback_neg`, `toPullback`, `toPullback_def`, `ofPullback_toPullback`, `toPullback_ofPullback`, `toPullback_symm_apply`, `smul_toPullback`, `ofPullback_smul`, `base_smul_toPullback`, `ofPullback_base_smul`, `ofPullbackSemilinearEquiv`, `ofPullbackSemilinearEquiv_apply`, `ofPullbackSemilinearEquiv_symm_apply`, `moduleFinite_algEquivPullback_iff`, `isTorsion_algEquivPullback_iff`, `isPseudoNull_algEquivPullback_iff`, `pseudoNullFree_algEquivPullback_iff`, `fittingIdeal_algEquivPullback`, `charIdeal_algEquivPullback`, `iwasawaModule_procyclic_twist_fitting_synthesis`, `iwasawaModule_procyclic_fitting_specialization`, `iwasawaModule_no_finite_submodule_twist_synthesis`, `iwasawaModule_no_finite_submodule_fitting_specialization`, `iwasawaModule_level_twist_fitting_euler_synthesis`, `padicInt_iwasawaModuleTwistFitting_master_witness`

**Literature-linked results**

- *theorem, close match* — End-to-end transport of Fitting ideals, characteristic ideals, and maximal pseudo-null submodules across Tate-twist automorphisms and procyclic Iwasawa coordinates. (39 declarations; Kurihara 2003; Cornut & Vatsal 2007; Greither 2004)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornut & Vatsal 2007](https://doi.org/10.1017/cbo9780511721267.005), *Nontriviality of Rankin-Selberg L-functions and CM points*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Greither 2004](https://doi.org/10.1007/s00209-003-0610-3), *Computing Fitting ideals of Iwasawa modules*


### Maximal Pseudo-Null Submodules, Syzygy Freeness, and Fitting Exactness

`PaperLib.NumberTheory.IwasawaTateTwistFitting.PseudoNullFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/PseudoNullFree.lean) · 41 public theorems · 2 definitions · 849 lines

Self-contained foundations for Iwasawa modules over commutative and regular local rings of Krull dimension at most two (standard Lean axioms; built directly over `Mathlib` and `TauCeti` without importing pre-`v4.36.0` `PaperLib.RingTheory` modules that do not compile on current toolchain):

1. `NumberTheory.IwasawaTateTwistFitting.pseudoNullSubmodule`, `NumberTheory.IwasawaTateTwistFitting.PseudoNullFree`, functoriality, permanence, associated primes, pseudo-isomorphism kernels, and local dimension-two finiteness (including $\mathcal{O}\llbracket X \rrbracket$).
2. Syzygy freeness and short/square finite free resolutions in regular local dimension $\le 2$.
3. Fitting ideal quotient base change, semilinear transport, right-exact supermultiplicativity, square-presentation multiplicativity, and finite product/direct-sum multiplicativity.
4. Separation witness over $\mathbb{Z}_p\llbracket X \rrbracket$.

**Public declarations** (extracted from source; the module docstring lists none)

`pseudoNullSubmodule`, `PseudoNullFree`, `pseudoNullSubmodule_def`, `le_pseudoNullSubmodule_of_isPseudoNull`, `pseudoNullSubmodule_of_subsingleton`, `pseudoNullFree_iff`, `pseudoNullSubmodule_eq_bot_iff`, `pseudoNullSubmodule_eq_bot`, `subsingleton_of_isPseudoNull_of_pseudoNullFree`, `map_pseudoNullSubmodule_le`, `map_pseudoNullSubmodule_linearEquiv`, `pseudoNullFree_iff_of_linearEquiv`, `pseudoNullSubmodule_prod`, `isPseudoNull_sup`, `pseudoNullSubmodule_le_torsion`, `mem_pseudoNullSubmodule_iff_annihilator`, `isPseudoNull_pseudoNullSubmodule`, `isPseudoNull_submodule_iff_le_pseudoNullSubmodule`, `isPseudoNull_iff_pseudoNullSubmodule_eq_top`, `isPseudoIsomorphism_mkQ_pseudoNullSubmodule`, `pseudoNullFree_of_injective`, `pseudoNullFree_of_exact`, `pseudoNullFree_iff_forall_associatedPrimes_height_le_one`, `pseudoNullFree_quotient_of_height_le_one`, `pseudoNullFree_quotient_span_prime_pow`, `isPseudoIsomorphism_injective_of_pseudoNullFree`, `isPseudoIsomorphism_ker_eq_pseudoNullSubmodule`, `pseudoNullFree_iff_forall_submodule_finite_eq_bot`, `finite_pseudoNullSubmodule`, `pseudoNullFree_iff_forall_submodule_finite_eq_bot_powerSeries`, `free_ker_of_pseudoNullFree`, `exists_short_free_resolution_of_pseudoNullFree`, `pseudoNullFree_of_short_free_resolution`, `exists_square_free_resolution_of_isTorsion_of_pseudoNullFree`, `isTorsion_and_pseudoNullFree_iff_exists_square_free_resolution`, `fittingIdeal_quotient_smul_top_eq_map`, `fittingIdeal_eq_map_of_semilinearEquiv`, `fittingIdeal_eq_comap_of_semilinearEquiv`, `fittingIdeal_mul_le_of_rightExact`, `fittingIdeal_zero_eq_mul_of_exact_square` …

**Literature-linked results**

- *theorem, exact match* — Closure of pseudo-null submodules under finite sums and quotients in Noetherian Iwasawa modules, pseudo-nullity of M_pn, and PseudoNullFree property of M / M_pn. (48 declarations; Neukirch, Schmidt & Wingberg 2008; Kurihara 2003; Cornacchia & Greither 1998)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornacchia & Greither 1998](https://doi.org/10.1006/jnth.1998.2300), *Fitting Ideals of Class Groups of Real Fields with Prime Power Conductor*


### Fitting Ideal Specialization under Tate Twists

`PaperLib.NumberTheory.IwasawaTateTwistFitting.SpecializationFitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/SpecializationFitting.lean) · 38 public theorems · 12 definitions · 823 lines

Let $\mathcal{O}$ be a local ring complete for its maximal ideal $\mathfrak{m}_{\mathcal{O}}$ and let $u \in \mathcal{O}^\times$ be a principal unit ($u - 1 \in \mathfrak{m}_{\mathcal{O}}$). Working over $\Lambda = \mathcal{O}\llbracket X \rrbracket$ using standard Lean axioms only, this module develops the specialization theory of Fitting ideals under Tate twists:

1. **Twisted specialization homomorphisms (`NumberTheory.IwasawaTateTwistFitting.evalTwistAlgHom`, `NumberTheory.IwasawaTateTwistFitting.evalTwistHom`)**: Evaluation at $X = u^{-j} - 1$ (equivalently $1 + X \mapsto u^{-j}$), defined as the composition `PowerSeries.constantCoeff ∘ σ_{-j}`, with kernel `(1 + X - u^{-j})` and compatibility with continuous power-series evaluation `PowerSeries.aeval`.
2. **Tate-twist transformation of Fitting ideals and `NumberTheory.IwasawaTateTwistFitting.pseudoNullSubmodule`**: `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_tateTwist`, `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_tateTwist_eq_comap`, `NumberTheory.IwasawaTateTwistFitting.mem_pseudoNullSubmodule_tateTwist_iff`, and `NumberTheory.IwasawaTateTwistFitting.fittingIdeal_zero_pseudoNullSubmodule_tateTwist`, showing $\mathrm{Fitt}_k^{\Lambda}(M(j)) = \sigma_{-j}(\mathrm{Fitt}_k^{\Lambda}(M))$ and $\mathrm{Fitt}_k^{\Lambda}(M(j)_{\mathrm{pn}}) = \sigma_{-j}(\mathrm{Fitt}_k^{\Lambda}(M_{\mathrm{pn}}))$.
3. **Specialization to coinvariants and finite-level group algebras**: `NumberTheory.IwasawaTateTwistFitting.specializationFitting_X_eq`, `NumberTheory.IwasawaTateTwistFitting.specializationFitting_eq`, `NumberTheory.IwasawaTateTwistFitting.specializationFitting_quotient_span_eq`, and `NumberTheory.IwasawaTateTwistFitting.specializationFitting_level_eq`, identifying $\mathrm{Fitt}_k^{\mathcal{O}}(M(j)_\Gamma)$ with the specialization of $\mathrm{Fitt}_k^{\Lambda}(M)$ at $X = u^{-j} - 1$, as well as general quotients $M(j) / g M(j)$ and finite-level quotients along `TauCeti.Iwasawa.levelEquiv`.
4. **Concrete `[Nontrivial]` Eisenstein twisted specialization witness over $\mathbb{Z}_p\llbracket X \rrbracket$**: `padicInt_eisenstein_tateTwist_specializationFitting_witness` on $M = \mathbb{Z}_p\llbracket X \rrbracket / (X^2 + p)$ with $u = 1 + p \in \mathbb{Z}_p^\times$.

**Public declarations** (extracted from source; the module docstring lists none)

`augEquiv`, `augEquiv_mk`, `augEquiv_symm_apply`, `evalTwistAlgHom`, `evalTwistHom`, `evalTwistAlgHom_apply`, `toRingHom_evalTwistAlgHom`, `evalTwistHom_def`, `evalTwistHom_apply`, `evalTwistHom_X`, `evalTwistAlgHom_X`, `evalTwistHom_one_add_X`, `evalTwistAlgHom_one_add_X`, `evalTwistHom_C`, `evalTwistAlgHom_C`, `evalTwistHom_coe_poly`, `evalTwistAlgHom_coe_poly`, `evalTwistHom_zero`, `evalTwistAlgHom_zero`, `evalTwistHom_zero_apply`, `evalTwistHom_surjective`, `ker_evalTwistHom`, `ker_evalTwistHom_eq_span_X_sub`, `evalTwistHom_eq_zero_iff`, `evalTwistHom_eq_aeval`, `evalTwistAlgHom_eq_aeval`, `fittingIdeal_tateTwist`, `fittingIdeal_tateTwist_eq_comap`, `fittingIdeal_zero_tateTwist`, `mem_pseudoNullSubmodule_tateTwist_iff`, `pseudoNullSubmoduleSemilinearEquiv`, `pseudoNullSubmoduleTateTwistEquiv`, `fittingIdeal_pseudoNullSubmodule_tateTwist`, `fittingIdeal_zero_pseudoNullSubmodule_tateTwist`, `moduleFinite_quotSMulTop_X`, `specializationFitting_X_eq`, `specializationFitting_eq`, `specializationFitting_quotient_span_eq`, `specializationFitting_omegaSeries_eq`, `levelQuotEquiv` …

**Literature-linked results**

- *theorem, exact match* — Commutation of 0-th Fitting ideals with Tate-twist augmentation evaluations and invariance of maximal pseudo-null submodules under twist automorphisms. (42 declarations; Northcott 1976; Kurihara 2003; Cornut & Vatsal 2007)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*; [Cornut & Vatsal 2007](https://doi.org/10.1017/cbo9780511721267.005), *Nontriviality of Rankin-Selberg L-functions and CM points*


### Principal-Unit Tate-Twist Automorphisms and Module Invariants over `O⟦X⟧`

`PaperLib.NumberTheory.IwasawaTateTwistFitting.TateTwistAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTateTwistFitting/TateTwistAction.lean) · 71 public theorems · 14 definitions · 1,111 lines

Let $\mathcal{O}$ be a local ring complete for its maximal ideal $\mathfrak{m}_{\mathcal{O}}$ and $u \in \mathcal{O}^\times$ a principal unit ($u - 1 \in \mathfrak{m}_{\mathcal{O}}$). Working over $\Lambda = \mathcal{O}\llbracket X \rrbracket$ using standard Lean axioms only:

1. **Tate-twist automorphisms**: `NumberTheory.IwasawaTateTwistFitting.tateTwistAlgHom` and `NumberTheory.IwasawaTateTwistFitting.tateTwistAlgEquiv O u hu j : O⟦X⟧ ≃ₐ[O] O⟦X⟧` ($1 + X \mapsto u^j(1 + X)$), rigidity `NumberTheory.IwasawaTateTwistFitting.tateTwist_algHom_ext`, trivial residue action, `constantCoeff` evaluation compatibility, and invariance of `muInvariant` and `lambdaInvariant`.
2. **Tate-twist modules**: `NumberTheory.IwasawaTateTwistFitting.TateTwist O u hu j M`, functoriality `NumberTheory.IwasawaTateTwistFitting.TateTwist.map`, semilinear and linear equivalences, invariance of finite generation, torsion, pseudo-nullity, and `NumberTheory.IwasawaTateTwistFitting.PseudoNullFree`, plus `charIdeal_tateTwist`, `muInvariant_tateTwist`, `tateTwistCharPoly`, `charPoly_tateTwist`, and `lambdaInvariant_tateTwist`.
3. **Witness**: `NumberTheory.IwasawaTateTwistFitting.padicInt_tateTwistAction_witness` for $u = 1 + p \in \mathbb{Z}_p^\times$ and $M = \mathbb{Z}_p\llbracket X \rrbracket / (X^2 + p)$.

**Public declarations** (extracted from source; the module docstring lists none)

`tateTwistSubstParam`, `tateTwistSubstParam_def`, `constantCoeff_tateTwistSubstParam`, `tateTwistSubstParam_one`, `one_add_tateTwistSubstParam`, `tateTwistSubstParam_mem_maximalIdeal`, `principalUnit_zpow_sub_one_mem_maximalIdeal`, `tateTwist_algHom_ext`, `tateTwistAlgHom`, `tateTwistAlgHom_X`, `tateTwistAlgHom_one_add_X`, `tateTwistAlgHom_C`, `tateTwistAlgHom_coe_poly`, `tateTwistAlgHom_one`, `tateTwistAlgHom_comp`, `tateTwistAlgEquiv`, `toAlgHom_tateTwistAlgEquiv`, `tateTwistAlgEquiv_X`, `tateTwistAlgEquiv_one_add_X`, `tateTwistAlgEquiv_one_add_X_pow`, `tateTwistAlgEquiv_C`, `tateTwistAlgEquiv_coe_poly`, `tateTwistAlgEquiv_zero`, `tateTwistAlgEquiv_zero_apply`, `tateTwistAlgEquiv_add`, `tateTwistAlgEquiv_symm`, `tateTwistAlgEquiv_symm_apply`, `tateTwistAlgEquiv_mem_nonZeroDivisors`, `tateTwistAlgEquiv_mem_maximalIdeal_iff`, `map_residue_tateTwistAlgEquiv`, `constantCoeff_tateTwistAlgEquiv_coe_poly`, `tateTwistAlgEquiv_omegaSeries`, `tateTwistAlgEquiv_X_eq_mul_sub`, `tateTwistAlgEquiv_one_add_X_sub_C_zpow`, `constantCoeff_tateTwistAlgEquiv_eq_aeval`, `muInvariant_tateTwistAlgEquiv`, `lambdaInvariant_tateTwistAlgEquiv`, `TateTwist`, `ofTateTwist_zero`, `ofTateTwist_add` …

**Literature-linked results**

- *theorem, exact match* — Group law tw_(u*v) = tw_u o tw_v of Tate-twist algebra automorphisms, compatibility of Fitting and characteristic ideals with Tate twists, and coinvariant identification M(j)_Gamma = M_(X - (u^j - 1)). (83 declarations; Washington 1997; Rubin 2000; Kurihara 2003)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Kurihara 2003](https://doi.org/10.1515/crll.2003.068), *Iwasawa theory and Fitting ideals*


