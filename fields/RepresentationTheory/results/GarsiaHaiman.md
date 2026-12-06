# Garsia Haiman

Area `PaperLib.RepresentationTheory.GarsiaHaiman` of DeepMind's PaperLib: 4 modules, 182 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 103 | Garsia–Haiman Modules, Bivariate Determinants, and Harmonic Duality |
| `FactorialTheorem` | 17 | Haiman's $n!$ Theorem and Representation Structure of Garsia–Haiman Modules |
| `FrobeniusPillar` | 10 | Haiman's Bigraded Frobenius-Series Theorem, Macdonald Positivity, and Single-Corner Intersection |
| `FrobeniusSeries` | 52 | Bigraded Frobenius Series, Transformed Macdonald Polynomials, and the Bergeron–Garsia Conjecture |

### Garsia–Haiman Modules, Bivariate Determinants, and Harmonic Duality

`PaperLib.RepresentationTheory.GarsiaHaiman.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GarsiaHaiman/Defs.lean) · 103 public theorems · 24 definitions · 1,483 lines

This module develops the foundational algebra and representation theory of Garsia–Haiman modules and bivariate harmonic derivative spaces over `ℚ` under standard Lean axioms:

1. **Bivariate diagonal actions, differential operators, and bidegrees (`MvPolynomial`)**: diagonal $\mathfrak{S}_n$-action `MvPolynomial.bivarDiagRename`, constant-coefficient differential operator homomorphism `MvPolynomial.diffOpAlgHom` with degree/bidegree bounds and renaming equivariance, and bivariate weights/degrees `MvPolynomial.bivarWeight`, `MvPolynomial.bidegX`, `MvPolynomial.bidegY`.
2. **General biexponent and Young-diagram Garsia–Haiman modules (`MvPolynomial`, `YoungDiagram`)**: `MvPolynomial.biexponentDelta`, `MvPolynomial.biexponentIdeal`, `MvPolynomial.biexponentHarmonic` (nonvanishing, sign alternation, cell-ordering invariance, bidegree homogeneity, finite dimensionality) and Young-diagram specializations `YoungDiagram.garsiaHaimanCellEquiv`, `YoungDiagram.garsiaHaimanBidegX`, `YoungDiagram.garsiaHaimanBidegY`, `YoungDiagram.garsiaHaimanDelta`, `YoungDiagram.garsiaHaimanIdeal`, `YoungDiagram.GarsiaHaimanModule`, `YoungDiagram.garsiaHaimanHarmonic`, `YoungDiagram.garsiaHaimanModuleHarmonicEquiv`, `YoungDiagram.garsiaHaimanRep`, `YoungDiagram.garsiaHaimanBidegree`, and `YoungDiagram.garsiaHaimanBidegreeRep`.
3. **Base cases and sharpness of the Young-diagram hypothesis (`YoungDiagram`)**: `YoungDiagram.finrank_garsiaHaimanModule_bot`, `YoungDiagram.finrank_garsiaHaimanModule_of_card_eq_one`, and the $4$-dimensional non-lower-set counterexample `YoungDiagram.finrank_biexponentHarmonic_nonLowerSet_ne_factorial`.

**Main declarations**

- `MvPolynomial.bivarDiagRename`, `MvPolynomial.diffOpAlgHom`, `MvPolynomial.bivarWeight`, `MvPolynomial.bidegX`, `MvPolynomial.bidegY`, `MvPolynomial.biexponentDelta`, `MvPolynomial.biexponentIdeal`, `MvPolynomial.biexponentHarmonic`
- `YoungDiagram.garsiaHaimanCellEquiv`, `YoungDiagram.garsiaHaimanBidegX`, `YoungDiagram.garsiaHaimanBidegY`, `YoungDiagram.garsiaHaimanDelta`, `YoungDiagram.garsiaHaimanIdeal`, `YoungDiagram.GarsiaHaimanModule`, `YoungDiagram.garsiaHaimanHarmonic`, `YoungDiagram.garsiaHaimanModuleHarmonicEquiv`, `YoungDiagram.garsiaHaimanRep`, `YoungDiagram.garsiaHaimanBidegree`, `YoungDiagram.garsiaHaimanBidegreeRep`
- `YoungDiagram.finrank_garsiaHaimanModule_bot`, `YoungDiagram.finrank_garsiaHaimanModule_of_card_eq_one`, `YoungDiagram.finrank_biexponentHarmonic_nonLowerSet_ne_factorial`

**Literature-linked results**

- *theorem, exact match* — Nonvanishing and sign-alternation of `Δ_μ`, apolar linear isomorphism between `ℋ_μ` and the harmonic derivative space, internal `(deg_X, deg_Y)` bigraded `S_{|μ|}`-decomposition bounded by `(b(μ), b(μ'))`, base cases `|μ| ≤ 1`, and non-lower-set counterexample. (107 declarations; Garsia & Haiman 1993; Haiman 2001; Haglund 2007)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The 𝑞,𝑡-Catalan Numbers and the Space of Diagonal Harmonics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Garsia & Haiman 1993](https://doi.org/10.1073/pnas.90.8.3607), *A graded representation model for Macdonald's polynomials.*; [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3), *Hilbert schemes, polygraphs and the Macdonald positivity conjecture*


### Haiman's $n!$ Theorem and Representation Structure of Garsia–Haiman Modules

`PaperLib.RepresentationTheory.GarsiaHaiman.FactorialTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GarsiaHaiman/FactorialTheorem.lean) · 17 public theorems · 4 definitions · 365 lines

Flags: 11 results depend on megatheorems

This module derives Haiman's $n!$ theorem (`YoungDiagram.garsiaHaimanModule_equiv_leftRegular`) on the Garsia–Haiman module $\mathcal{H}_\mu = \mathbb{Q}[X, Y] / \mathfrak{I}_\mu$ as a `@[megatheorem_corollary]` of Haiman's bigraded Frobenius-series theorem (`PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH`) and establishes both structural results under standard Lean axioms and `@[megatheorem_corollary]` consequences:

1. **Finite-group regular invariants and intertwining symmetry under standard Lean axioms (`Representation`)**:
- `Representation.finrank_monoidAlgebra`, `Representation.finrank_invariants_leftRegular`, and `Representation.finrank_intertwiningMap_symm` (building on `Representation.char_leftRegular` and `Representation.char_directSum`).
2. **Semisimplicity, bigraded representation decomposition, base cases ($n \le 1$), and representation-level sharpness under standard Lean axioms (`YoungDiagram`)**:
- Maschke semisimplicity `YoungDiagram.instIsSemisimpleRepresentationGarsiaHaimanRep` and `YoungDiagram.instIsSemisimpleRepresentationGarsiaHaimanBidegreeRep`.
- Bigraded $\mathfrak{S}_{|\mu|}$-representation isomorphism `YoungDiagram.directSumGarsiaHaimanBidegreeRepEquiv` and graded character decomposition `YoungDiagram.garsiaHaimanRep_character_eq_sum_bidegree`.
- Base-case proofs of Haiman's regular-representation isomorphism under standard Lean axioms for `⊥` (`YoungDiagram.garsiaHaimanModule_equiv_leftRegular_bot`) and for every single-cell Young diagram (`YoungDiagram.garsiaHaimanModule_equiv_leftRegular_of_card_eq_one`), together with the non-lower-set negative witness `YoungDiagram.isEmpty_linearEquiv_biexponentHarmonic_nonLowerSet` refuting isomorphism with `ℚ[Equiv.Perm (Fin 2)]` for `![(0, 0), (2, 0)]`.
3. **Haiman's $n!$ theorem and `@[megatheorem_corollary]` suite (`YoungDiagram`)**:
- `YoungDiagram.garsiaHaimanModule_equiv_leftRegular` (`@[megatheorem_corollary]`; Haiman 2001, Theorem 2.1): for every Young diagram `μ`, `μ.garsiaHaimanRep` is isomorphic to the left regular representation `Representation.leftRegular ℚ (Equiv.Perm (Fin μ.card))`, proved by combining `YoungDiagram.garsiaHaimanRep_character_eq_sum_bidegree`, `PaperLib.YoungDiagram.sum_garsiaHaimanBidegreeRep_character_eq_regular`, and character determination over `ℚ` (`Representation.nonempty_equiv_of_character_eq`).
- `@[megatheorem_corollary]` consequences: `YoungDiagram.garsiaHaimanLeftRegularEquiv`, `YoungDiagram.finrank_garsiaHaimanModule`, `YoungDiagram.finrank_garsiaHaimanHarmonic`, `YoungDiagram.sum_finrank_garsiaHaimanBidegree`, `YoungDiagram.garsiaHaimanRep_character`, `YoungDiagram.sum_garsiaHaimanBidegreeRep_character`, `YoungDiagram.finrank_invariants_garsiaHaimanRep`, `YoungDiagram.garsiaHaimanIntertwiningEquiv`, `YoungDiagram.finrank_garsiaHaimanRep_intertwiningMap`, and `YoungDiagram.finrank_intertwiningMap_garsiaHaimanRep`.

**Main declarations**

- `Representation.finrank_monoidAlgebra`, `Representation.finrank_invariants_leftRegular`, `Representation.finrank_intertwiningMap_symm`
- `YoungDiagram.directSumGarsiaHaimanBidegreeRepEquiv`, `YoungDiagram.garsiaHaimanRep_character_eq_sum_bidegree`, `YoungDiagram.garsiaHaimanModule_equiv_leftRegular_bot`, `YoungDiagram.garsiaHaimanModule_equiv_leftRegular_of_card_eq_one`, `YoungDiagram.isEmpty_linearEquiv_biexponentHarmonic_nonLowerSet`
- `YoungDiagram.garsiaHaimanModule_equiv_leftRegular`, `YoungDiagram.finrank_garsiaHaimanModule`, `YoungDiagram.finrank_garsiaHaimanHarmonic`, `YoungDiagram.garsiaHaimanRep_character`, `YoungDiagram.finrank_intertwiningMap_garsiaHaimanRep`

**Literature-linked results**

- *theorem, exact match* — Haiman's `n!` theorem (2001, Theorem 2.1), proved as a `@[megatheorem_corollary]` from Haiman's bigraded Frobenius-series megatheorem by `(t, q) = (1, 1)` specialization and character determination over `ℚ`. (1 declaration; Haiman 2001)
- *theorem, close match* — Maschke semisimplicity, base cases `|μ| ≤ 1`, and `@[megatheorem_corollary]` consequences `dim_ℚ ℋ_μ = |μ|!`, regular character values, 1-dimensional `S_{|μ|}`-invariants, and Specht multiplicity formulas. (18 declarations; Haiman 2001; Garsia & Haiman 1993; Sagan 2001)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The 𝑞,𝑡-Catalan Numbers and the Space of Diagonal Harmonics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3), *Hilbert schemes, polygraphs and the Macdonald positivity conjecture*; [Garsia & Haiman 1993](https://doi.org/10.1073/pnas.90.8.3607), *A graded representation model for Macdonald's polynomials.*


### Haiman's Bigraded Frobenius-Series Theorem, Macdonald Positivity, and Single-Corner Intersection

`PaperLib.RepresentationTheory.GarsiaHaiman.FrobeniusPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GarsiaHaiman/FrobeniusPillar.lean) · 10 public theorems · 0 definitions · 350 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module states Haiman's bigraded Frobenius-series and Macdonald positivity theorem (`PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH`) as a single consolidated `megatheorem` pillar and deduces from it:

- Haiman's conditional Frobenius-series reduction (`PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH_of_finrank`),
- bigraded Macdonald Schur-positivity and alphabet symmetry of Haglund's transformed Macdonald polynomials,
- the `(t, q) = (1, 1)` regular-character specialization (`PaperLib.YoungDiagram.sum_garsiaHaimanBidegreeRep_character_eq_regular`), and
- the single-corner ($k = 1$) specialization of the Bergeron–Garsia $\frac{n!}{k}$ conjecture.

**Megatheorems (literature results taken as axioms)**

- `garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH` — Haiman's bigraded Frobenius-series and Macdonald positivity theorem [Haiman 2001; Haiman 1999; Haglund, Haiman & Loehr 2005]

**Main results**

- `PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH_of_card_le_one`, `PaperLib.YoungDiagram.isSymmetric_aeval_garsiaHaimanFrobeniusEval`: base-case ($n \le 1$) equality and specialized alphabet symmetry under standard Lean axioms.
- `PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH`: Haiman's bigraded Frobenius-series and Macdonald positivity `megatheorem` (Haiman 2001, Theorem 2.1 & Corollary 2.2; Haiman 1999, Theorem 3.3; Haglund–Haiman–Loehr 2005, Theorem 2.2).
- `PaperLib.YoungDiagram.garsiaHaimanFrobeniusSeries_eq_transformedMacdonaldH_of_finrank`, `PaperLib.YoungDiagram.garsiaHaimanFrobeniusEval_eq_transformedMacdonaldEval`: conditional reduction and finite-alphabet equality $\mathrm{Frob}_{\mathcal{H}_\mu}(Z; t, q) = \widetilde{H}_\mu(Z; t, q)$.
- `PaperLib.YoungDiagram.transformedMacdonaldEval_eq_sum_schurPoly`: Schur-positivity of $\widetilde{H}_\mu(z_0, \dots, z_{d-1}; t, q)$ with transformed $(q, t)$-Kostka polynomials in `MvPolynomial (Fin 2) ℕ`.
- `PaperLib.YoungDiagram.rename_sumCongr_transformedMacdonaldEval`, `PaperLib.YoungDiagram.isSymmetric_aeval_transformedMacdonaldEval`: full $\mathfrak{S}_d$-symmetry of Haglund's combinatorial transformed Macdonald polynomials.
- `PaperLib.YoungDiagram.sum_garsiaHaimanBidegreeRep_character_eq_regular`: summed bigraded character equals the regular character of $\mathfrak{S}_{|\mu|}$.
- `PaperLib.YoungDiagram.finrank_garsiaHaimanHarmonic_erase_of_isCorner`, `PaperLib.YoungDiagram.bergeronGarsiaConjecture_one`: the $k = 1$ specialization of `YoungDiagram.BergeronGarsiaConjecture`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a consolidated PaperLib megatheorem: Haiman's bigraded Frobenius-series and Macdonald positivity theorem (Haiman 2001, Theorem 2.1 & Corollary 2.2; Haiman 1999, Theorem 3.3) combined with the Haglund–Haiman–Loehr combinatorial formula (2005, Theorem 2.2), asserting `Frob_{ℋ_μ}(Z; t, q) = H̃_μ(Z; t, q)` for every Young diagram `μ`. (1 declaration; Haiman 2001; Haiman 1999; Haglund, Haiman & Loehr 2005)
- *theorem, exact match* — Base cases (`|μ| ≤ 1`), conditional Frobenius reduction, Macdonald Schur-positivity `K̃_{λ, μ}(t, q) ∈ ℕ[t, q]`, `Z`-symmetry of `H̃_μ`, `(t, q) = (1, 1)` regular-character specialization, and the `k = 1` case of the Bergeron–Garsia conjecture. (10 declarations; Haiman 2001; Haiman 1999; Haglund, Haiman & Loehr 2005; Bergeron & Garsia 1999)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The 𝑞,𝑡-Catalan Numbers and the Space of Diagonal Harmonics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3), *Hilbert schemes, polygraphs and the Macdonald positivity conjecture*; [Haiman 1999](https://zbmath.org/?q=an:0952.05074), *Macdonald polynomials and geometry*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*; [Bergeron & Garsia 1999](https://doi.org/10.1090/crmp/022/01), *Science fiction and Macdonald’s polynomials*


### Bigraded Frobenius Series, Transformed Macdonald Polynomials, and the Bergeron–Garsia Conjecture

`PaperLib.RepresentationTheory.GarsiaHaiman.FrobeniusSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GarsiaHaiman/FrobeniusSeries.lean) · 52 public theorems · 13 definitions · 929 lines

Flags: states conjecture(s)

This module develops under standard Lean axioms the symmetric-function and combinatorial side of the Garsia–Haiman theory of bivariate orbit harmonics:

1. **Bigraded Frobenius series of $\mathcal{H}_\mu$ (`YoungDiagram`)**:
- `YoungDiagram.garsiaHaimanBidegreeFrobenius`: the degree-$|\mu|$ homogeneous symmetric function $\mathrm{ch}((\mathcal{H}_\mu)_{i, j} \otimes_{\mathbb{Q}} \mathbb{C})$ in `TauCeti.stableSymmetricSubmodule ℂ μ.card`, its vanishing past `(b(μ), b(μ'))`, its finite-alphabet power-sum cycle-type projection, and its Schur coordinates as complex Specht intertwining dimensions.
- `YoungDiagram.garsiaHaimanKostkaPoly`, `YoungDiagram.garsiaHaimanFrobeniusEval`, and `YoungDiagram.garsiaHaimanFrobeniusSeries`: the $(t, q)$-generating bigraded Frobenius series $\mathrm{Frob}_{\mathcal{H}_\mu}(Z; t, q)$ evaluated in any $d$-variable alphabet, its explicit cycle-type and Schur expansions, its $Z$-variable permutation symmetry, and its alphabet-truncation compatibility under setting $z_d \mapsto 0$.
2. **Haglund's combinatorial transformed Macdonald series (`YoungDiagram`)**:
- `YoungDiagram.haglundDes`, `YoungDiagram.haglundMaj`, `YoungDiagram.haglundAttackInvPairs`, and `YoungDiagram.haglundInv`: diagram-filling descents, major index, attacking inversion pairs, and reduced inversion statistic built directly on `YoungDiagram.legLength` and `YoungDiagram.armLength`.
- `YoungDiagram.sum_armLength_le_card_haglundAttackInvPairs`: lower-set proof of the nonnegativity bound $\sum_{u \in \mathrm{Des}(\sigma)} \mathrm{arm}_\mu(u) \le |\mathrm{Inv}(\sigma)|$.
- `YoungDiagram.transformedMacdonaldEval` and `YoungDiagram.transformedMacdonaldH`: Haglund's combinatorial transformed Macdonald series $\widetilde{H}_\mu(Z; t, q)$, alphabet-truncation stability under $z_d \mapsto 0$, and base-case proofs of $\mathrm{Frob}_{\mathcal{H}_\mu} = \widetilde{H}_\mu$ for $\mu = \bot$ ($n = 0$) and for every single-cell Young diagram ($n = 1$).
3. **The open Bergeron–Garsia $\frac{n!}{k}$ harmonic intersection conjecture (`YoungDiagram`)**:
- `MvPolynomial.bivarCastEquiv` and `YoungDiagram.garsiaHaimanHarmonicOfCard`: canonical variable-index transport identifying $D_\mu$ inside `MvPolynomial (Fin n ⊕ Fin n) ℚ` whenever `μ.card = n`, preserving dimension and coinciding with `μ.garsiaHaimanHarmonic` for `rfl`.
- `YoungDiagram.dvd_factorial_of_embedding_corners`: whenever a Young diagram of size $n + 1$ admits $k \ge 1$ distinct removable corners, $k \mid n!$.
- `YoungDiagram.BergeronGarsiaConjecture`: canonical `Prop` formulation of the open Bergeron–Garsia $\frac{n!}{k}$ conjecture (Bergeron–Garsia 1999), together with unfolding and exact-division equivalence lemmas.

**Main declarations**

- `YoungDiagram.garsiaHaimanBidegreeFrobenius`, `YoungDiagram.garsiaHaimanKostkaPoly`, `YoungDiagram.garsiaHaimanFrobeniusEval`, `YoungDiagram.garsiaHaimanFrobeniusSeries`
- `YoungDiagram.haglundDes`, `YoungDiagram.haglundMaj`, `YoungDiagram.haglundAttackInvPairs`, `YoungDiagram.haglundInv`, `YoungDiagram.sum_armLength_le_card_haglundAttackInvPairs`, `YoungDiagram.transformedMacdonaldEval`, `YoungDiagram.transformedMacdonaldH`
- `YoungDiagram.garsiaHaimanFrobeniusSeries_bot`, `YoungDiagram.garsiaHaimanFrobeniusSeries_of_card_eq_one`
- `MvPolynomial.bivarCastEquiv`, `YoungDiagram.garsiaHaimanHarmonicOfCard`, `YoungDiagram.dvd_factorial_of_embedding_corners`, `YoungDiagram.BergeronGarsiaConjecture`

**Literature-linked results**

- *conjecture, exact match* — Open Bergeron–Garsia `n! / k` Conjecture (1999): for every Young diagram `λ` of size `n + 1` and `k ≥ 1` distinct removable corners of `λ`, the intersection of the `k` corner-erased Garsia–Haiman harmonic spaces has dimension `n! / k`. (1 declaration; Bergeron & Garsia 1999)
- *theorem, close match* — Power-sum and Schur expansions of `Frob_{ℋ_μ}`, alphabet stability, order-invariance of Haglund's `(maj, inv)` statistics, corner divisibility `k ∣ n!` (`#|corners(λ)| ≤ n` for `|λ| = n + 1`), and exact-division reformulation of `BergeronGarsiaConjecture`. (52 declarations; Garsia & Haiman 1993; Haglund, Haiman & Loehr 2005; Haglund 2007; Bergeron & Garsia 1999)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The 𝑞,𝑡-Catalan Numbers and the Space of Diagonal Harmonics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Bergeron & Garsia 1999](https://doi.org/10.1090/crmp/022/01), *Science fiction and Macdonald’s polynomials*; [Garsia & Haiman 1993](https://doi.org/10.1073/pnas.90.8.3607), *A graded representation model for Macdonald's polynomials.*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


