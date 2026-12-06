# Matrix Factorization

Area `PaperLib.RingTheory.MatrixFactorization` of DeepMind's PaperLib: 13 modules, 454 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 26 | Homotopy Annihilator Ideals and Contractibility Criteria for Matrix Factorizations |
| `EquivariantOrbifold` | 55 | Equivariant Matrix Factorizations, Toric Crepant Resolutions, and Orbifold Equivalences |
| `Koszul/Basic` | 17 | Iterated Koszul Matrix Factorizations |
| `Koszul/Connection` | 17 | Module Connections Along Derivations and Covariant Commutators |
| `Koszul/Derivation` | 11 | Polishchuk--Vaintrob--Dyckerhoff Derivation and Tjurina Annihilation |
| `Koszul/Supertrace` | 19 | Projective Supertrace and Non-Zerodivisor Rank Equality for Matrix Factorizations |
| `RankParity` | 91 | Matrix Factorization Rank Parity and Backelin Chain Bridge |
| `Rescale` | 55 | Unit Rescaling Equivalences and Factored-Potential Matrix Factorizations |
| `Singularity/EisenbudBuchweitz` | 19 | Eisenbud–Buchweitz Triangulated Equivalence for Matrix Factorizations |
| `Singularity/Orlov` | 28 | Orlov's Singularity Equivalence and Eisenbud's Maximal Cohen–Macaulay Characterization |
| `Singularity/Vanishing` | 14 | Smooth-Hypersurface Vanishing and Singular Separation for Matrix Factorizations |
| `SquareMatrix/Basic` | 51 | Square-Matrix Factorizations, Adjugate Factorizations, and Determinant Divisibility |
| `SquareMatrix/Presentation` | 51 | Finite-Free Matrix Factorizations from Square Matrices, Fitting Ideals, and Contractibility |

### Homotopy Annihilator Ideals and Contractibility Criteria for Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Basic.lean) · 26 public theorems · 1 definitions · 348 lines

This module provides the shared chapter foundation for Layer 3 matrix factorizations over a commutative ring `S`, developing the homotopy annihilator ideal `homotopyAnnihilator X` of a finite-projective matrix factorization `X : MatrixFactorization S w`, its permanence properties under homotopy equivalence, parity shift, duality, biproducts, and tensor products, shared contractibility transport lemmas, and the exact rank-one formula `(a, b)` together with the coprimality contractibility criteria.

**Main declarations**

- `TauCeti.MatrixFactorization.homotopyAnnihilator`, `TauCeti.MatrixFactorization.homotopyAnnihilator_def`, `TauCeti.MatrixFactorization.mem_homotopyAnnihilator_iff`, `TauCeti.MatrixFactorization.homotopyAnnihilator_eq_ker_quotientFunctor`, `TauCeti.MatrixFactorization.mem_homotopyAnnihilator_iff_quotientFunctor_map_eq_zero`: homotopy annihilator ideal and kernel characterization.
- `TauCeti.MatrixFactorization.potential_mem_homotopyAnnihilator`, `TauCeti.MatrixFactorization.homotopyAnnihilator_eq_top_iff_id_mem_nullHomotopic`, `TauCeti.MatrixFactorization.homotopyAnnihilator_eq_top_iff_isZero`, `TauCeti.MatrixFactorization.homotopyAnnihilator_eq_of_homotopyIso`, `TauCeti.MatrixFactorization.homotopyAnnihilator_parityShift`, `TauCeti.MatrixFactorization.homotopyAnnihilator_dual`, `TauCeti.MatrixFactorization.homotopyAnnihilator_biprod`, `TauCeti.MatrixFactorization.homotopyAnnihilator_sup_le_tensorObj`, `TauCeti.MatrixFactorization.homotopyAnnihilator_disk`: ideal invariance and permanence laws.
- `TauCeti.MatrixFactorization.id_mem_nullHomotopic_iff_of_iso`, `TauCeti.MatrixFactorization.id_mem_nullHomotopic_of_iso`, `TauCeti.MatrixFactorization.id_parityShift_mem_nullHomotopic_iff`, `TauCeti.MatrixFactorization.id_mem_nullHomotopic_of_parityShift`: contractibility transport across isomorphisms and parity shift.
- `TauCeti.MatrixFactorization.homotopyAnnihilator_rankOne`, `TauCeti.MatrixFactorization.id_rankOne_mem_nullHomotopic_iff`, `TauCeti.MatrixFactorization.id_rankOne_mem_nullHomotopic_iff_isCoprime`: exact `(a, b)` formula and rank-one contractibility criteria, with witnesses on `ℤ`.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Dyckerhoff 2011](https://arxiv.org/abs/0904.4713), *Compact generators in categories of matrix factorizations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Buchweitz 2021](https://doi.org/10.1090/surv/262), *Maximal Cohen–Macaulay Modules and Tate Cohomology*


### Equivariant Matrix Factorizations, Toric Crepant Resolutions, and Orbifold Equivalences

`PaperLib.RingTheory.MatrixFactorization.EquivariantOrbifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/EquivariantOrbifold.lean) · 55 public theorems · 25 definitions · 1,384 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems · 1 formalization caveat

Semilinear group-equivariant finite-projective matrix factorizations, projective crepant toric resolutions of diagonal abelian quotient singularities $\mathbb{C}^n / G$ with $G \subset \mathrm{SL}_n(\mathbb{C})$, canonical chart pullbacks of $G$-invariant potentials, the two-chart $A_1$ crepant toric fan, and the Baranovsky–Pecharich / Kawamata / Orlov / Ionov crepant orbifold Landau–Ginzburg equivalence, together with unconditional base-case and sharpness witnesses under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `baranovskyPecharich_ionov_crepant_orbifold_equivalence` — Baranovsky–Pecharich / Kawamata / Orlov / Ionov Crepant Toric Orbifold Equivalence [Kawamata 2003; Baranovsky & Pecharich 2010; Orlov 2011; Ionov 2022]

**Main declarations**

- `EquivariantMatrixFactorization`, `EquivariantMatrixFactorization.Hom`, `equivariantNullHomotopic`, `EquivariantMatrixFactorization.HomotopyCategory`, `trivialGroupEquiv`, `trivialGroupHomotopyEquiv`, `trivialGroupKaroubiEquiv`, `diagRescaleAction`.
- `invMonomialLattice`, `dualRayLattice`, `CrepantToricFan`, `CrepantToricFan.chartPullback`, `mem_invMonomialLattice_of_mem_support_invariant`, `chartPullback_add`, `chartPullback_smul`, `chartPullback_C`, `chartPullback_monomial`, `chartPullback_mul_of_invariant`, `chartPullback_pow_of_invariant`.
- `a1SignAction`, `a1SignAction_injective`, `a1SignAction_det_eq_one`, `a1CrepantToricFan`, and closed-form pullback lemmas on chart `0` and chart `1`.
- `baranovskyPecharich_ionov_crepant_orbifold_equivalence`, `crepant_orbifold_equivalence_a1`.
- `trivialCrepantToricFan`, `trivialGroup_crepant_orbifold_equivalence`, `nonSLFinOneAction`, `isEmpty_crepantToricFan_nonSL_fin_one`, `not_nonempty_equivalence_karoubi_smooth_vs_quadric`.

**Sources**: [Baranovsky & Pecharich 2010](https://arxiv.org/abs/0907.3717), *On equivalences of derived and singular categories*; [Ionov 2022](https://arxiv.org/abs/2202.12135), *McKay correspondence and orbifold equivalence*; [Kawamata 2003](https://arxiv.org/abs/math/0311139), *Log Crepant Birational Maps and Derived Categories*; [Orlov 2011](https://arxiv.org/abs/1101.4051), *Matrix factorizations for nonaffine LG-models*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Buchweitz 2021](https://doi.org/10.1090/surv/262), *Maximal Cohen–Macaulay Modules and Tate Cohomology*


### Iterated Koszul Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Koszul.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Koszul/Basic.lean) · 17 public theorems · 3 definitions · 216 lines

This module constructs iterated Koszul matrix factorizations `koszulFactorization a b` of dot-product potentials `koszulPotential a b = ∑ i : Fin n, a i * b i` over a commutative ring `S`, and proves coordinate-ideal annihilation and unimodular contractibility in `HMF(S, koszulPotential a b)`.

**Main declarations**

- `MatrixFactorization.koszulBase`, `MatrixFactorization.koszulBase_X₀`, `MatrixFactorization.koszulBase_X₁`, `MatrixFactorization.koszulBase_d₀`, `MatrixFactorization.koszulBase_d₁`, `MatrixFactorization.homotopyAnnihilator_koszulBase`, `MatrixFactorization.not_id_koszulBase_mem_nullHomotopic`: the `n = 0` Koszul base factorization of potential `0`, its zero homotopy annihilator, and non-contractibility over any nontrivial ring.
- `MatrixFactorization.koszulPotential`, `MatrixFactorization.koszulPotential_zero`, `MatrixFactorization.koszulPotential_succ`, `MatrixFactorization.koszulPotential_eq_sum`: recursive Koszul dot-product potential and explicit sum formula.
- `MatrixFactorization.koszulFactorization`, `MatrixFactorization.koszulFactorization_zero`, `MatrixFactorization.koszulFactorization_succ`: iterated Koszul matrix factorization `K_n(a; b)`.
- `MatrixFactorization.apply_left_mem_homotopyAnnihilator_koszulFactorization`, `MatrixFactorization.apply_right_mem_homotopyAnnihilator_koszulFactorization`, `MatrixFactorization.span_range_le_homotopyAnnihilator_koszulFactorization`: annihilation by all Koszul coordinates.
- `MatrixFactorization.id_koszulFactorization_mem_nullHomotopic_of_span_eq_top`, `MatrixFactorization.isZero_koszulFactorization_of_span_eq_top`, `MatrixFactorization.id_koszulFactorization_two_three_int_mem_nullHomotopic`: unimodular contractibility, vanishing in `HMF`, and a concrete unimodular witness on `ℤ`.

**Sources**: [Dyckerhoff 2011](https://arxiv.org/abs/0904.4713), *Compact generators in categories of matrix factorizations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Module Connections Along Derivations and Covariant Commutators

`PaperLib.RingTheory.MatrixFactorization.Koszul.Connection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Koszul/Connection.lean) · 17 public theorems · 2 definitions · 231 lines

This module develops `D`-connections on modules along an `R`-derivation `D : Derivation R S S`, establishes their existence on projective `S`-modules, and constructs the `S`-linear covariant commutator of `S`-linear maps together with its scalar-identity and Leibniz composition laws and non-vacuity witnesses on `ℤ[X]`.

**Main declarations**

- `Derivation.IsConnection`, `Derivation.isConnection_def`, `Derivation.isConnection_iff`: `D`-connections on an `S`-module along an `R`-derivation `D : Derivation R S S`.
- `Derivation.isConnection_toLinearMap`, `Derivation.isConnection_zero_self_iff`, `Derivation.exists_isConnection_of_projective`: canonical connection on `S`, characterization of the zero connection, and existence of `D`-connections on projective `S`-modules.
- `Derivation.covariantCommutator`, `Derivation.covariantCommutator_def`, `Derivation.covariantCommutator_apply`, `Derivation.covariantCommutator_zero`, `Derivation.covariantCommutator_add`, `Derivation.covariantCommutator_neg`, `Derivation.covariantCommutator_sub`, `Derivation.covariantCommutator_smul`, `Derivation.covariantCommutator_id`, `Derivation.covariantCommutator_smul_id`, `Derivation.covariantCommutator_comp`: covariant commutator of `S`-linear maps and its algebraic calculus.
- `Derivation.isConnection_derivative_int`, `Derivation.not_isConnection_zero_derivative_int`: positive and negative witnesses on `ℤ[X]`.

**Sources**: [Polishchuk & Vaintrob 2012](https://arxiv.org/abs/1002.2116), *Chern characters and Hirzebruch–Riemann–Roch formula for matrix factorizations*; [Dyckerhoff 2011](https://arxiv.org/abs/0904.4713), *Compact generators in categories of matrix factorizations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Polishchuk--Vaintrob--Dyckerhoff Derivation and Tjurina Annihilation

`PaperLib.RingTheory.MatrixFactorization.Koszul.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Koszul/Derivation.lean) · 11 public theorems · 0 definitions · 186 lines

This module proves that for any `R`-derivation `D : Derivation R S S` and any finite-projective matrix factorization `X : MatrixFactorization S w`, the derivative `D w` belongs to `homotopyAnnihilator X`. Specializing to partial derivatives over a multivariate polynomial ring `MvPolynomial σ R`, it shows that the Tjurina ideal generated by `w` and all `∂w/∂X_i` is contained in `homotopyAnnihilator X`, and hence that `HMF(MvPolynomial σ R, w)` vanishes whenever the Tjurina ideal equals `⊤`.

**Main declarations**

- `TauCeti.MatrixFactorization.derivation_potential_mem_homotopyAnnihilator`, `TauCeti.MatrixFactorization.derivation_potential_smul_id_mem_nullHomotopic`: Polishchuk--Vaintrob--Dyckerhoff derivation annihilation for finite-projective matrix factorizations.
- `TauCeti.MatrixFactorization.pderiv_mem_homotopyAnnihilator`, `TauCeti.MatrixFactorization.tjurinaIdeal_le_homotopyAnnihilator`: partial-derivative and Tjurina ideal annihilation over `MvPolynomial σ R`.
- `TauCeti.MatrixFactorization.id_mem_nullHomotopic_of_tjurinaIdeal_eq_top`, `TauCeti.MatrixFactorization.isZero_homotopyCategory_of_tjurinaIdeal_eq_top`: contractibility and vanishing of `HMF(MvPolynomial σ R, w)` when the Tjurina ideal equals `⊤`.
- `TauCeti.MatrixFactorization.tjurinaIdeal_X_eq_top`, `TauCeti.MatrixFactorization.id_mem_nullHomotopic_X`: contractibility of matrix factorizations of a coordinate variable `MvPolynomial.X i`.
- `TauCeti.MatrixFactorization.tjurinaIdeal_X_zero_int_eq_top`, `TauCeti.MatrixFactorization.id_mem_nullHomotopic_X_zero_int`, `TauCeti.MatrixFactorization.not_id_rankOne_X_zero_sq_int_mem_nullHomotopic`: concrete smooth and singular examples over `MvPolynomial (Fin 1) ℤ`.

**Sources**: [Polishchuk & Vaintrob 2012](https://arxiv.org/abs/1002.2116), *Chern characters and Hirzebruch–Riemann–Roch formula for matrix factorizations*; [Dyckerhoff 2011](https://arxiv.org/abs/0904.4713), *Compact generators in categories of matrix factorizations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Projective Supertrace and Non-Zerodivisor Rank Equality for Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Koszul.Supertrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Koszul/Supertrace.lean) · 19 public theorems · 6 definitions · 432 lines

This module develops the projective supertrace on even cochains and closed endomorphisms of finite-projective matrix factorizations over a commutative ring `S`, proves its vanishing on odd boundaries and null-homotopic endomorphisms together with descent to the homotopy category `HMF(S, w)`, establishes parity-shift negation and biproduct additivity, derives trace and characteristic-free free-rank equality via localization away from a non-zerodivisor `w`, and exhibits sharpness at `w = 0` via `koszulBase S`.

**Main definitions**

- `PaperLib.MatrixFactorization.cochainSupertrace`: even-cochain supertrace `str_X(f₀, f₁) = tr_{X₀}(f₀) - tr_{X₁}(f₁)` on degree-zero cochains.
- `PaperLib.MatrixFactorization.supertrace`: projective supertrace `(X ⟶ X) →ₗ[S] S` on closed even endomorphisms.
- `PaperLib.MatrixFactorization.HomotopyCategory.supertrace`: descent of `supertrace` to `End_{HMF(S, w)}(X)`.
- `PaperLib.MatrixFactorization.localizationAwayX₀EquivX₁`: explicit `Localization.Away w`-linear isomorphism `S[w⁻¹] ⊗_S X₀ ≃ₗ[S[w⁻¹]] S[w⁻¹] ⊗_S X₁`.
- `PaperLib.MatrixFactorization.koszulBaseX₀EquivFinOne`, `PaperLib.MatrixFactorization.koszulBaseX₁EquivFinZero`: canonical free-module identifications `(koszulBase S).obj.X₀ ≃ₗ[S] (Fin 1 → S)` and `(koszulBase S).obj.X₁ ≃ₗ[S] (Fin 0 → S)`.

**Main results**

- `PaperLib.MatrixFactorization.cochainSupertrace_oddDifferential_eq_zero`, `PaperLib.MatrixFactorization.supertrace_eq_zero_of_mem_nullHomotopic`: vanishing of the projective supertrace on odd boundaries and null-homotopic endomorphisms.
- `PaperLib.MatrixFactorization.HomotopyCategory.supertrace_quotientFunctor_map`: agreement of `HomotopyCategory.supertrace` with `supertrace` on quotient images.
- `PaperLib.MatrixFactorization.supertrace_parityShift`, `PaperLib.MatrixFactorization.supertrace_biprod_map`: parity-shift negation and direct-sum additivity.
- `PaperLib.MatrixFactorization.projectiveTrace_id_X₀_eq_X₁`, `PaperLib.MatrixFactorization.supertrace_id_eq_zero`, `PaperLib.MatrixFactorization.card_eq_of_free_components`: non-zerodivisor identity-trace equality, supertrace vanishing on `𝟙 X`, and characteristic-free equal free rank.
- `PaperLib.MatrixFactorization.supertrace_id_koszulBase`, `PaperLib.MatrixFactorization.supertrace_id_koszulBase_ne_zero`: sharpness at `w = 0` via `koszulBase S`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Matrix Factorization Rank Parity and Backelin Chain Bridge

`PaperLib.RingTheory.MatrixFactorization.RankParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/RankParity.lean) · 91 public theorems · 8 definitions · 1,168 lines

This module develops graded-rank invariants (`freeRankPair`, `totalRank`, and `eulerRankDiff`, defined via `Module.finrank` for arbitrary matrix factorizations) over commutative rings, together with monomial matrix factorizations arising from Backelin chains in multivariate polynomial rings.

**Main declarations**

- `PaperLib.RingTheory.MatrixFactorization.moduleFree_dual_of_free_finite`, `PaperLib.RingTheory.MatrixFactorization.finrank_dual_eq_of_free_finite`.
- `PaperLib.RingTheory.MatrixFactorization.freeRankPair`, `PaperLib.RingTheory.MatrixFactorization.totalRank`, `PaperLib.RingTheory.MatrixFactorization.eulerRankDiff`.
- `PaperLib.RingTheory.MatrixFactorization.matFact_dual_preserves_freeRankPair`, `PaperLib.RingTheory.MatrixFactorization.matFact_tensorObj_gradedRank_formula`, `PaperLib.RingTheory.MatrixFactorization.matFact_finrank_X₀_eq_X₁_of_ne_zero`.
- `PaperLib.RingTheory.MatrixFactorization.chainMonomial_factorization_eq`, `PaperLib.RingTheory.MatrixFactorization.backelinChainMonomialFactorization`, `PaperLib.RingTheory.MatrixFactorization.backelinChainOfNonStdPair`, `PaperLib.RingTheory.MatrixFactorization.backelinChainTensorPair`.
- `PaperLib.RingTheory.MatrixFactorization.quadraticSum_rankTwo_freeRankPair`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*


### Unit Rescaling Equivalences and Factored-Potential Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Rescale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Rescale.lean) · 55 public theorems · 16 definitions · 794 lines

Two reusable Layer 3 additions to `TauCeti.MatrixFactorization` over a commutative ring `S`:

- **Potential transport and unit-rescaling equivalences**: `castEquiv` along `w = w'`, and for any unit `u : Sˣ`, the additive `S`-linear `rescaleFunctor u : MF(S, w) ⥤ MF(S, u • w)` sending `(X₀, X₁, d₀, d₁)` to `(X₀, X₁, u • d₀, d₁)`, with null-homotopy preservation/reflection, `parityShift` commutation (`rescaleFunctorCompParityShiftIso`), equivalence `rescaleEquiv u` satisfying `rescaleEquiv_one` and `rescaleEquiv_mul`, homotopy-category descent `HomotopyCategory.rescaleEquiv u` commuting with `[1]`, and `homotopyAnnihilator` invariance.
- **Factored-potential and nodal rank-one factorizations**: for `a b : S`, `rankOneSwap`, `rankOneSwapIsoParityShift`, `HomotopyCategory.rankOneSwapIsoShiftOne`, and the shift-invariant direct sum `rankOneSum a b = rankOne a b rfl ⊞ rankOneSwap a b` with annihilator `(a, b)`. Over `MvPolynomial (Fin 2) k` for any nontrivial commutative ring `k` (in particular any field), both `rankOne (X 0) (X 1) rfl` and `rankOne (X 0) (X 1) rfl ⊞ rankOneSwap (X 0) (X 1)` are non-contractible and nonzero in `HMF(k[X₀, X₁], X₀ X₁)`, while `rankOne (X 0) 1 rfl` vanishes.

**Main declarations**

- `castFunctor`, `castEquiv`, `rescaleFunctor`, `rescaleFunctor_additive`, `rescaleFunctor_linear`, `rescaleFunctor_map_mem_nullHomotopic_iff`, `comap_rescaleFunctor_nullHomotopic`, `rescaleFunctorCompParityShiftIso`, `rescaleEquiv`, `rescaleEquiv_one`, `rescaleEquiv_mul`, `HomotopyCategory.rescaleFunctor`, `HomotopyCategory.rescaleEquiv`, `HomotopyCategory.rescaleFunctorCompShiftOneIso`, `homotopyAnnihilator_rescaleFunctor_obj`, `id_rescaleFunctor_obj_mem_nullHomotopic_iff`, `HomotopyCategory.isZero_rescaleFunctor_obj_iff`.
- `biprodIso`, `homotopyAnnihilator_limits_biprod`, `rankOneSwap`, `rankOneSwapIsoParityShift`, `HomotopyCategory.rankOneSwapIsoShiftOne`, `rankOneSum`, `parityShiftRankOneSumIso`, `homotopyAnnihilator_rankOneSum`, `id_rankOneSum_mem_nullHomotopic_iff_isCoprime`.
- `homotopyAnnihilator_rankOne_mvPolynomial_X_zero_X_one`, `not_id_rankOne_mvPolynomial_X_zero_X_one_mem_nullHomotopic`, `HomotopyCategory.not_isZero_rankOne_mvPolynomial_X_zero_X_one`, `not_id_rankOneSum_mvPolynomial_X_zero_X_one_mem_nullHomotopic`, `HomotopyCategory.not_isZero_rankOneSum_mvPolynomial_X_zero_X_one`, `id_rankOne_mvPolynomial_X_zero_one_mem_nullHomotopic`, `HomotopyCategory.isZero_rankOne_mvPolynomial_X_zero_one`.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Eisenbud–Buchweitz Triangulated Equivalence for Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Singularity.EisenbudBuchweitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Singularity/EisenbudBuchweitz.lean) · 19 public theorems · 7 definitions · 369 lines

For a commutative Noetherian ring $S$ of finite global dimension (and unconditionally for a regular local ring $S$) and a non-zerodivisor $w \in \mathrm{nonZeroDivisors}(S)$, this module establishes essential surjectivity of the reduced cokernel functor `quotientGorensteinProjectiveCokernel hw` from finite-projective matrix factorizations $\mathrm{MF}(S, w)$ to finitely generated Gorenstein-projective $S/(w)$-modules, and deduces the Eisenbud–Buchweitz triangulated equivalence $\mathrm{HMF}(S, w) \xrightarrow{\sim} \underline{\mathrm{Gproj}}(S/(w))$ via `HomotopyCategory.quotientGorensteinProjectiveStableCokernel hw`.

**Main declarations**

- `TauCeti.MatrixFactorization.quotientGorensteinProjective_isFrobenius`: Frobenius exact-category witness on `GorensteinProjectiveModuleCat (S ⧸ Ideal.span {w})`.
- `TauCeti.MatrixFactorization.exists_quotientGorensteinProjectiveCokernel_iso_of_projDimLE`, `quotientGorensteinProjectiveCokernel_essSurj_of_projDimLE`, `exists_quotientGorensteinProjectiveCokernel_iso_of_globalDim_le`, `quotientGorensteinProjectiveCokernel_essSurj_of_globalDimension_le`: essential surjectivity before stabilization under an ambient projective-dimension or global-dimension bound.
- `TauCeti.MatrixFactorization.HomotopyCategory.eisenbudBuchweitzEquivalence`, `eisenbudBuchweitzEquivalence_isTriangulated`, `eisenbudBuchweitzEquivalenceOfGlobalDimensionLE`, `eisenbudBuchweitzEquivalenceOfGlobalDimLE_isTriangulated`: Eisenbud–Buchweitz triangulated equivalences under finite ambient global dimension.
- `TauCeti.MatrixFactorization.exists_quotientGorensteinProjectiveCokernel_iso_of_isRegLocal`, `quotientGorensteinProjectiveCokernel_essSurj_of_isRegularLocalRing`, `HomotopyCategory.eisenbudBuchweitzEquivalenceOfIsRegularLocalRing`, `HomotopyCategory.eisenbudBuchweitzEquivalenceOfIsRegLocal_isTriang`: unconditional regular local specializations.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Buchweitz 2021](https://doi.org/10.1090/surv/262), *Maximal Cohen–Macaulay Modules and Tate Cohomology*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Orlov's Singularity Equivalence and Eisenbud's Maximal Cohen–Macaulay Characterization

`PaperLib.RingTheory.MatrixFactorization.Singularity.Orlov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Singularity/Orlov.lean) · 28 public theorems · 12 definitions · 556 lines

For a left Noetherian ring $A$, this module identifies the Frobenius stable categories of `GorensteinProjectiveModuleCat A` and `GorensteinProjective (FGModuleCat A)` via a triangulated equivalence (`TauCeti.GorensteinProjectiveModuleCat.fgStableEquivalence`) and transports Chen's fully faithful functor and Buchweitz's equivalence to `ModuleCat.SingularityCategory A`.

**Main declarations**

- `TauCeti.GorensteinProjectiveModuleCat.fgEquivalence`, `fgStableEquivalence`, `fgStableEquivalence_isTriangulated`, `toSingularityCategory`, `fullyFaithfulToSingularityCategory`, `singularityEquivalence`: exact-category comparison and Chen–Buchweitz equivalence on `GorensteinProjectiveModuleCat`.
- `TauCeti.MatrixFactorization.HomotopyCategory.toSingularityCategory`, `fullyFaithfulToSingularityCategory`, `orlovSingularityEquivalence`, `orlovSingularityEquivalenceOfGlobalDimensionLE`, `orlovSingularityEquivalenceOfIsRegularLocalRing`: Orlov's singularity functor and equivalences.
- `TauCeti.MatrixFactorization.isLocalRing_quotient_span_singleton_of_not_isUnit`, `isIwanagaGorenstein_self_of_isRegularLocalRing`, `isIwanagaGorenstein_quotient_span_singleton_of_isRegularLocalRing`: local and Iwanaga–Gorenstein hypersurface criteria for regular local rings.
- `TauCeti.MatrixFactorization.isMaximalCohenMacaulay_cokernelFunctor_obj_baseChangeFunctor_obj`, `isMaximalCohenMacaulay_quotientGorensteinProjectiveCokernel_obj`, `isMaximalCohenMacaulay_iff_exists_quotientCokernel_iso`: Eisenbud's maximal Cohen–Macaulay characterization over regular local rings.

**Sources**: [Orlov 2003](https://arxiv.org/abs/math/0302304), *Triangulated categories of singularities and D-branes in Landau-Ginzburg models*; [Orlov 2009](https://arxiv.org/abs/math/0503632), *Derived Categories of Coherent Sheaves and Triangulated Categories of Singularities*; [Buchweitz 2021](https://doi.org/10.1090/surv/262), *Maximal Cohen–Macaulay Modules and Tate Cohomology*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Smooth-Hypersurface Vanishing and Singular Separation for Matrix Factorizations

`PaperLib.RingTheory.MatrixFactorization.Singularity.Vanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/Singularity/Vanishing.lean) · 14 public theorems · 0 definitions · 274 lines

For a commutative ring $S$ and potential $w \in S$, this module establishes the contractibility and homotopy-category vanishing dichotomy for finite-projective matrix factorizations $\mathrm{MF}(S, w)$ and their homotopy category $\mathrm{HMF}(S, w)$:

- **Unit potential vanishing**: if $w \in S^\times$, every $X \in \mathrm{MF}(S, w)$ is contractible and every object of $\mathrm{HMF}(S, w)$ is zero.
- **Smooth / finite-global-dimension hypersurface vanishing**: if $w \in \mathrm{nonZeroDivisors}(S)$ and $S / (w)$ has uniformly bounded projective dimension or finite global dimension (in particular, when $S / (w)$ is a regular local ring, without any regularity or Noetherian assumption on $S$), every $X \in \mathrm{MF}(S, w)$ is contractible and every object of $\mathrm{HMF}(S, w)$ is zero.
- **Discrete valuation ring separation witness**: over $\mathbb{Z}_{(2)}$, every matrix factorization at the uniformizer $w = 2$ vanishes in $\mathrm{HMF}(\mathbb{Z}_{(2)}, 2)$, whereas the rank-one factorization $M(2, 2)$ at the singular potential $w = 4$ is non-contractible and nonzero in $\mathrm{HMF}(\mathbb{Z}_{(2)}, 4)$.

**Main declarations**

- `TauCeti.MatrixFactorization.id_mem_nullHomotopic_of_isUnit`, `HomotopyCategory.isZero_of_isUnit`: unit potential vanishing.
- `TauCeti.MatrixFactorization.id_mem_nullHomotopic_of_hasProjectiveDimensionLE_quotient`, `HomotopyCategory.isZero_of_hasProjectiveDimensionLE_quotient`, `id_mem_nullHomotopic_of_globalDimension_quotient_le`, `HomotopyCategory.isZero_of_globalDimension_quotient_le`, `id_mem_nullHomotopic_of_isRegularLocalRing_quotient`, `HomotopyCategory.isZero_of_isRegularLocalRing_quotient`: hypersurface vanishing under finite quotient global dimension and regular local quotient specializations.
- `TauCeti.MatrixFactorization.isRegularLocalRing_localization_atPrime_span_two_int`, `isRegularLocalRing_quotient_two_loc_atPrime_span_two_int`, `id_mem_nullHomotopic_two_localization_atPrime_span_two_int`, `HomotopyCategory.isZero_two_localization_atPrime_span_two_int`, `not_id_rankOne_two_mem_nullHomotopic_loc_atPrime_span_two_int`, `HomotopyCategory.not_isZero_rankOne_two_loc_atPrime_span_two_int`: smooth vanishing versus singular non-vanishing on $\mathbb{Z}_{(2)}$ at $w = 2$ and $w = 4$.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Orlov 2003](https://arxiv.org/abs/math/0302304), *Triangulated categories of singularities and D-branes in Landau-Ginzburg models*; [Buchweitz 2021](https://doi.org/10.1090/surv/262), *Maximal Cohen–Macaulay Modules and Tate Cohomology*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Square-Matrix Factorizations, Adjugate Factorizations, and Determinant Divisibility

`PaperLib.RingTheory.MatrixFactorization.SquareMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/SquareMatrix/Basic.lean) · 51 public theorems · 5 definitions · 443 lines

This module defines square-matrix factorizations `(A, B)` of a potential `w : S` via the predicate `Matrix.IsFactorization w A B` (`A * B = w • 1 ∧ B * A = w • 1`) over a semiring `S`, develops its structural closure operations, proves Eisenbud's one-sided non-zerodivisor criterion together with its zerodivisor counterexample, and establishes determinant multiplicativity, universal Cramer--adjugate factorizations, prime/UFD determinant classifications, and the rank-two quadric cone matrix factorization.

**Main declarations**

- `Matrix.IsFactorization`: predicate `A * B = w • 1 ∧ B * A = w • 1` over `[Semiring S]`, with `Matrix.isFactorization_one_left`, `Matrix.isFactorization_one_right`, `Matrix.IsFactorization.symm`, `Matrix.isFactorization_comm`, `Matrix.IsFactorization.map`, `Matrix.IsFactorization.reindex`, `Matrix.IsFactorization.fromBlocks_zero`, `Matrix.IsFactorization.neg`, `Matrix.IsFactorization.neg_left`, `Matrix.IsFactorization.neg_right`, `Matrix.IsFactorization.transpose`, `Matrix.IsFactorization.transpose_symm`, and `Matrix.IsFactorization.conj_units`.
- `Matrix.isFactorization_iff_mul_eq_smul_one`, `Matrix.isFactorization_iff_mul_eq_smul_one_comm`, `Matrix.exists_mul_eq_zero_smul_one_and_not_isFactorization`.
- `Matrix.IsFactorization.det_mul_det`, `Matrix.IsFactorization.det_left_dvd_pow`, `Matrix.IsFactorization.det_right_dvd_pow`, `Matrix.IsFactorization.det_left_mem_nonZeroDivisors`, `Matrix.IsFactorization.det_right_mem_nonZeroDivisors`, `Matrix.IsFactorization.mulVecLin_left_injective`, `Matrix.IsFactorization.mulVecLin_right_injective`, `Matrix.isFactorization_adjugate`, `Matrix.isFactorization_adjugate_symm`, `Matrix.IsFactorization.exists_det_eq_unit_mul_pow_of_prime`, `Matrix.IsFactorization.exists_det_eq_unit_mul_pow_of_irreducible`.
- `Matrix.quadricMatrixA`, `Matrix.quadricMatrixB`, `Matrix.isFactorization_quadricMatrix`, `Matrix.det_quadricMatrixA`, `Matrix.det_quadricMatrixB`, `Matrix.not_isUnit_det_quadricMatrixA`, `Matrix.not_isUnit_det_quadricMatrixB`.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


### Finite-Free Matrix Factorizations from Square Matrices, Fitting Ideals, and Contractibility

`PaperLib.RingTheory.MatrixFactorization.SquareMatrix.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/SquareMatrix/Presentation.lean) · 51 public theorems · 8 definitions · 540 lines

This module constructs finite-free matrix factorizations `ofMatrix h : MatrixFactorization S w` on `FGModuleCat.of S (ι → S)` from square-matrix factorizations `Matrix.IsFactorization w A B`, together with intertwining morphisms and isomorphisms (`ofMatrixHom`, `ofMatrixIso`, `ofMatrixConjIso`), parity-shift symmetry (`parityShiftOfMatrixIso`), universal Cramer--adjugate factorizations and zeroth Fitting ideal formulas (`adjugateFactorization`, `fittingIdeal_cokernelFunctor_ofMatrix_zero`, `fittingIdeal_cokernelFunctor_adjugateFactorization_zero`), unit-determinant contractibility (`ofMatrixIsoDiskOfIsUnitDetLeft`, `id_ofMatrix_mem_nullHomotopic_of_isUnit_det_or`, `isZero_quotientFunctor_obj_ofMatrix_of_isUnit_det_or`), rank-one triviality for irreducible potentials (`id_rankOne_mem_nullHomotopic_of_irreducible`, `isZero_quotientFunctor_obj_rankOne_of_irreducible`), and the non-contractible rank-two quadric cone factorization (`quadricFactorization`).

**Main declarations**

- `TauCeti.MatrixFactorization.ofMatrix`, `TauCeti.MatrixFactorization.ofMatrixHom`, `TauCeti.MatrixFactorization.ofMatrixIso`, `TauCeti.MatrixFactorization.ofMatrixConjIso`, `TauCeti.MatrixFactorization.parityShiftOfMatrixIso`.
- `TauCeti.MatrixFactorization.adjugateFactorization`, `TauCeti.MatrixFactorization.fittingIdeal_cokernelFunctor_ofMatrix_zero`, `TauCeti.MatrixFactorization.fittingIdeal_cokernelFunctor_adjugateFactorization_zero`.
- `TauCeti.MatrixFactorization.ofMatrixIsoDiskOfIsUnitDetLeft`, `TauCeti.MatrixFactorization.id_ofMatrix_mem_nullHomotopic_of_isUnit_det_left`, `TauCeti.MatrixFactorization.id_ofMatrix_mem_nullHomotopic_of_isUnit_det_right`, `TauCeti.MatrixFactorization.id_ofMatrix_mem_nullHomotopic_of_isUnit_det_or`, `TauCeti.MatrixFactorization.isZero_quotientFunctor_obj_ofMatrix_of_isUnit_det_left`, `TauCeti.MatrixFactorization.isZero_quotientFunctor_obj_ofMatrix_of_isUnit_det_right`, `TauCeti.MatrixFactorization.isZero_quotientFunctor_obj_ofMatrix_of_isUnit_det_or`.
- `TauCeti.MatrixFactorization.id_rankOne_mem_nullHomotopic_of_irreducible`, `TauCeti.MatrixFactorization.isZero_quotientFunctor_obj_rankOne_of_irreducible`, `TauCeti.MatrixFactorization.quadricFactorization`, `TauCeti.MatrixFactorization.not_id_quadricFactorization_mem_nullHomotopic`, `TauCeti.MatrixFactorization.not_isZero_quotientFunctor_obj_quadricFactorization`.

**Sources**: [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*


