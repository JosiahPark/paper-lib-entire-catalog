# Temperley Lieb

Area `PaperLib.Algebra.TemperleyLieb` of DeepMind's PaperLib: 15 modules, 784 public theorems, 231 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | Base Change, Structural Symmetries, and the Two-Strand Temperley–Lieb Algebra |
| `BurauBlock` | 53 | Elementary Two-by-Two Unreduced Burau Block, Rank-One Defect, and Two-Strand Braid Representation |
| `CellModule` | 64 | Cell Modules of the Temperley–Lieb Algebra |
| `CornerIdempotent` | 26 | Catalan Dimension Bound and Boundary Corner Idempotents of Temperley–Lieb Algebras |
| `DiagramBasis` | 60 | Catalan Diagram Basis and All-Strand Planar Brauer Isomorphism for Temperley–Lieb Algebras |
| `JonesWenzlExpansion` | 92 | Reduced Monomials, One-Defect Representations, and Single-Interval Jones–Wenzl Coefficients |
| `KauffmanPair` | 85 | Temperley--Lieb Generator Pairs and Kauffman Braid Representations |
| `MatrixModel` | 103 | Temperley--Lieb Matrix Models, Three-Strand Wedderburn Structure, and Jones--Burau Conjugacy |
| `QuantumPermutationPlanar` | 11 | Quantum Permutation Coactions and Spin Planar Algebra Duality |
| `Semisimple` | 22 | Semisimplicity, Wedderburn–Artin Splitting, and Corner Localization of Temperley–Lieb Algebras |
| `SpinPlanarAlgebra` | 62 | Disc-Ordered Tangle Pairings, Fuss–Catalan Diagrams, and Tensor/Spin Planar Algebras |
| `SpinPlanarIntertwiner` | 7 | Spin Cap-Contractions, Choi Composition, and Haar Moment Positivity |
| `SpinPlanarProjection` | 19 | Frobenius Conditional Expectations and Spin Planar Projections |
| `SpinPlanarReconstruction` | 3 | GNS Haar Reconstruction for Spin Planar Subalgebras |
| `TypeB` | 90 | Type-$B$ Temperley--Lieb Algebras and Their Type-$D$ Subalgebras |

### Base Change, Structural Symmetries, and the Two-Strand Temperley–Lieb Algebra

`PaperLib.Algebra.TemperleyLieb.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/Basic.lean) · 87 public theorems · 13 definitions · 940 lines

This module develops functorial ring change and universal scalar extension for the `n`-strand Temperley–Lieb algebra `TauCeti.TemperleyLieb R δ n`, its three canonical involutive structural symmetries (word reversal, horizontal strand reflection, and loop-sign duality) together with their invariance on the Jones–Wenzl projections `TauCeti.TemperleyLieb.jonesWenzl`, and the complete module, matrix-representation, and commutativity structure of the two-strand algebra `TauCeti.TemperleyLieb R δ 2`.

**Main declarations**

- `TauCeti.qInt_three`, `TauCeti.qInt_neg_left`, `TauCeti.isUnit_qInt_neg_left_iff`: third Chebyshev quantum integer `[3]_δ = δ ^ 2 - 1` and loop-sign parity `[n]_{-δ} = (-1)^(n+1) [n]_δ`.
- `TauCeti.TemperleyLieb.ringHom_ext`, `TauCeti.TemperleyLieb.mapRingHom`, `TauCeti.TemperleyLieb.congrLoop`, `TauCeti.TemperleyLieb.mapRingEquiv`, `TauCeti.TemperleyLieb.mapRingHom_jonesWenzl`: functorial ring change and Jones–Wenzl transport.
- `TauCeti.TemperleyLieb.baseChangeAlgHom`, `TauCeti.TemperleyLieb.tensorBaseChange`: scalar extension along `Algebra R S` and universal `S`-algebra isomorphism `S ⊗[R] TemperleyLieb R δ n ≃ₐ[S] TemperleyLieb S (algebraMap R S δ) n`.
- `TauCeti.TemperleyLieb.reverseOp`, `TauCeti.TemperleyLieb.reverseOpEquiv`, `TauCeti.TemperleyLieb.reverse`, `TauCeti.TemperleyLieb.reverseLinearEquiv`, `TauCeti.TemperleyLieb.reverse_jonesWenzl`: word-reversal anti-involution and unconditional Jones–Wenzl invariance.
- `TauCeti.TemperleyLieb.strandReflect`, `TauCeti.TemperleyLieb.strandReflect_jonesWenzl`: horizontal strand-reflection automorphism and Jones–Wenzl invariance.
- `TauCeti.TemperleyLieb.loopSignEquiv`, `TauCeti.TemperleyLieb.loopSignEquiv_jonesWenzl`: loop-sign duality `TemperleyLieb R (-δ) n ≃ₐ[R] TemperleyLieb R δ n` and unconditional Jones–Wenzl preservation.
- `TauCeti.TemperleyLieb.eq_aug_smul_one_add_twoStrandRep_smul_e`, `TauCeti.TemperleyLieb.twoStrandRep_injective`, `TauCeti.TemperleyLieb.twoStrandLinearEquiv`, `TauCeti.TemperleyLieb.twoStrandBasis`, `TauCeti.TemperleyLieb.finrank_twoStrand`, `TauCeti.TemperleyLieb.rank_twoStrand`, `TauCeti.TemperleyLieb.mul_comm_of_le_two`: faithful two-strand matrix representation, free rank-`2` basis `(1, e δ 0)`, and commutativity for `n ≤ 2`.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Temperley & Lieb 1971](https://doi.org/10.1098/rspa.1971.0067), *Relations between the 'percolation' and 'colouring' problem and other graph-theoretical problems associated with regular planar lattices: some exact results for the 'percolation' problem*


### Elementary Two-by-Two Unreduced Burau Block, Rank-One Defect, and Two-Strand Braid Representation

`PaperLib.Algebra.TemperleyLieb.BurauBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/BurauBlock.lean) · 53 public theorems · 6 definitions · 483 lines

This module develops the elementary `2 × 2` unreduced Burau block `KnotTheory.burauTwoBlock`, its rank-one Temperley–Lieb defect `KnotTheory.burauTwoDefect`, its formal inverse block `KnotTheory.burauTwoBlockInv`, and the resulting `2`-strand Temperley–Lieb and Artin braid representations:

1. **Elementary `2 × 2` unreduced Burau block, defect, and formal inverse**: explicit `2 × 2` matrices `burauTwoBlock t` (`[[1 - t, t], [1, 0]]`), `burauTwoDefect t = 1 - burauTwoBlock t` (`[[t, -t], [-1, 1]]`), and `burauTwoBlockInv tInv` (`[[0, 1], [tInv, 1 - tInv]]`) over any ring, with complete `@[simp, grind =]` entry evaluation APIs, identification with `TauCeti.KnotTheory.burauMatrix` and outer product `Matrix.vecMulVec` on `n = 2` strands, and entrywise ring-homomorphism naturality.
2. **Invariant vectors, trace, determinant, and Hecke / Temperley–Lieb quadratic relations**: non-identity over nontrivial rings (`burauTwoBlock_ne_one`), invariant column vector `(1, 1)` and constant column vectors, invariant geometric row covector `(1, t)`, trace formulas `trace (burauTwoBlock t) = 1 - t` and `trace (burauTwoDefect t) = 1 + t`, determinant formulas `det (burauTwoBlock t) = -t` and `det (burauTwoDefect t) = 0`, quadratic Hecke / Cayley–Hamilton identities `burauTwoBlock t ^ 2 = (1 - t) • burauTwoBlock t + t • 1` and `(burauTwoBlock t - 1) * (burauTwoBlock t + t • 1) = 0`, single-generator Temperley–Lieb scaling `burauTwoDefect t ^ 2 = (1 + t) • burauTwoDefect t`, and the induced `2`-strand `R`-algebra homomorphism `burauDefectTwoStrandRep t : TemperleyLieb R (1 + t) 2 →ₐ[R] Matrix (Fin 2) (Fin 2) R`.
3. **Explicit two-sided inverse, invertibility, and `2`-strand Burau representation**: two-sided inverse laws `burauTwoBlock t * burauTwoBlockInv tInv = 1` and `burauTwoBlockInv tInv * burauTwoBlock t = 1` whenever `t * tInv = 1`, sharp unit equivalence `IsUnit (burauTwoBlock t) ↔ IsUnit t`, general linear group lift `burauTwoBlockGL t`, nonsingular matrix inverse `(burauTwoBlock (t : R))⁻¹ = burauTwoBlockInv ((t⁻¹ : Rˣ) : R)`, unique `2`-strand braid representation `burauTwoRep t : BraidGroup 2 →* Matrix.GeneralLinearGroup (Fin 2) R` agreeing with `burau 2 t`, and concrete positive and negative unit witnesses over `ℤ`.

**Main declarations**

- `KnotTheory.burauTwoBlock`: elementary `2 × 2` unreduced Burau matrix `[[1 - t, t], [1, 0]]`.
- `KnotTheory.burauTwoDefect`: rank-one Temperley–Lieb defect `1 - burauTwoBlock t`.
- `KnotTheory.burauTwoBlockInv`: formal inverse `2 × 2` matrix `[[0, 1], [tInv, 1 - tInv]]`.
- `KnotTheory.burauMatrix_two_zero`, `KnotTheory.burauMatrix_two`, `KnotTheory.burauTwoDefect_eq_vecMulVec`: identification with `burauMatrix` and rank-one outer product on `2` strands.
- `KnotTheory.burauTwoBlock_mul_self`, `KnotTheory.burauTwoBlock_sq`, `KnotTheory.burauTwoBlock_hecke`: quadratic Hecke / Cayley–Hamilton identities.
- `KnotTheory.burauTwoDefect_mul_self`, `KnotTheory.burauTwoDefect_sq`, `KnotTheory.burauDefectTwoStrandRep`: Temperley–Lieb quadratic scaling of `burauTwoDefect t` and induced `2`-strand Temperley–Lieb representation at loop parameter `1 + t`.
- `KnotTheory.burauTwoBlock_mul_burauTwoBlockInv`, `KnotTheory.burauTwoBlockInv_mul_burauTwoBlock`, `KnotTheory.isUnit_burauTwoBlock_iff`, `KnotTheory.inv_burauTwoBlock`: explicit two-sided inverse, unit characterization, and nonsingular inverse formula.
- `KnotTheory.burauTwoBlockGL`, `KnotTheory.burauTwoRep`, `KnotTheory.burauTwoRep_unique`, `KnotTheory.burauTwoRep_eq_burau`: general linear group lift and unique `2`-strand braid representation matching `burau 2 t`.
- `KnotTheory.isUnit_burauTwoBlock_one_int`, `KnotTheory.not_isUnit_burauTwoBlock_two_int`: non-vacuity unit witnesses over `ℤ`.

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Burau 1935](https://doi.org/10.1007/bf02940722), *Über Zopfgruppen und gleichsinnig verdrillte Verkettungen*


### Cell Modules of the Temperley–Lieb Algebra

`PaperLib.Algebra.TemperleyLieb.CellModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/CellModule.lean) · 64 public theorems · 14 definitions · 1,474 lines

Constructs the canonical cell modules `TemperleyLiebRep.CellModule R δ n k` of `TauCeti.TemperleyLieb R δ n` over any commutative semiring `R`, indexed by `HalfDiagram n k`.

**Main declarations**

- `TemperleyLiebRep.isEmpty_halfDiagram_of_lt`, `TemperleyLiebRep.isEmpty_halfDiagram_of_odd`, `TemperleyLiebRep.trivialHalfDiagram`, `TemperleyLiebRep.exists_eq_succ_of_lt`: half-diagram emptiness, `k = n` uniqueness, and innermost arc existence.
- `TemperleyLiebRep.capHalfDiagram`: capping surgery at adjacent sites `(i, i + 1)`.
- `TemperleyLiebRep.cellGenMatrix`, `TemperleyLiebRep.cellRep`, `TemperleyLiebRep.cellRep_self`: generator matrices, Temperley–Lieb relations, algebra homomorphism, and `k = n` augmentation.
- `TemperleyLiebRep.CellModule`, `TemperleyLiebRep.cellModuleEquiv`, `TemperleyLiebRep.cellBasis`, `TemperleyLiebRep.finrank_cellModule`: cell module, standard basis, and dimension `halfCount n k`.
- `TemperleyLiebRep.cellRep_jonesWenzl_eq_zero`: vanishing of `jonesWenzl δ n` for `k < n`.
- `TemperleyLiebRep.IsLastPaired`, `TemperleyLiebRep.lastPairedEquiv`, `TemperleyLiebRep.lastPairedSubmodule`, `TemperleyLiebRep.lastPairedIncl`, `TemperleyLiebRep.exists_mem_twoSidedIdeal_e_last_smul_eq`: last-pair subspace, intertwining, and deterministic shift-right generation.

**Sources**: [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Ridout & Saint-Aubin 2014](https://doi.org/10.4310/atmp.2014.v18.n5.a1), *Standard modules, induction and the structure of the Temperley-Lieb algebra*


### Catalan Dimension Bound and Boundary Corner Idempotents of Temperley–Lieb Algebras

`PaperLib.Algebra.TemperleyLieb.CornerIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/CornerIdempotent.lean) · 26 public theorems · 11 definitions · 761 lines

This module establishes the Catalan ballot count for standard reduced monomials, the dimension upper bound `Module.finrank K (TemperleyLieb K δ n) ≤ catalan n`, two-sided ideal generation by the last generator `e δ (Fin.last m)`, and surjective algebra homomorphisms from `TemperleyLieb R δ m` onto the boundary corner algebras `pLast * TemperleyLieb R δ (m + 2) * pLast` and `pZero * TemperleyLieb R δ (m + 2) * pZero`.

**Main declarations**

- `TemperleyLiebRep.BoundedIntervalList`, `TemperleyLiebRep.card_boundedIntervalList`, `TemperleyLiebRep.reducedMonomialEquivBounded`, `TemperleyLiebRep.card_reducedMonomial`, `TemperleyLiebRep.finrank_temperleyLieb_le_catalan`: Catalan ballot counting of standard reduced monomials and the upper bound `Module.finrank K (TemperleyLieb K δ n) ≤ catalan n`.
- `TemperleyLiebRep.pLast`, `TemperleyLiebRep.pZero`, `TemperleyLiebRep.isIdempotentElem_pLast`, `TemperleyLiebRep.isIdempotentElem_pZero`, `TemperleyLiebRep.e_mem_twoSidedIdeal_e_last`, `TemperleyLiebRep.sub_aug_mem_twoSidedIdeal_e_last`, `TemperleyLiebRep.sub_jonesWenzl_mem_twoSidedIdeal_e_last`, `TemperleyLiebRep.strandInclTwo`, `TemperleyLiebRep.cornerHomLast`, `TemperleyLiebRep.cornerHomLast_surjective`, `TemperleyLiebRep.cornerHomZero`, `TemperleyLiebRep.cornerHomZero_surjective`: boundary idempotents, two-sided ideal generation by the last generator, and surjective corner algebra homomorphisms.

**Sources**: [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Westbury 1995](https://doi.org/10.1007/bf02572380), *The representation theory of the Temperley-Lieb algebras*


### Catalan Diagram Basis and All-Strand Planar Brauer Isomorphism for Temperley–Lieb Algebras

`PaperLib.Algebra.TemperleyLieb.DiagramBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/DiagramBasis.lean) · 60 public theorems · 13 definitions · 1,454 lines

This module establishes the fundamental all-strand structure theorem for the Temperley–Lieb algebra `TauCeti.TemperleyLieb R δ n`: over every commutative ring `R` and for every loop parameter `δ : R` and strand count `n : ℕ`, the canonical homomorphism `PaperLib.BrauerAlgebra.temperleyLiebToPlanar` is an `R`-algebra isomorphism onto `PaperLib.BrauerAlgebra.planarSubalgebra R δ n`, and `TemperleyLieb R δ n` is a finitely generated free `R`-module of Catalan rank `catalan n` with canonical diagram, cap-form planar-matching, and standard reduced-monomial bases.

**Main declarations**

- `TemperleyLieb.insertArc`, `TemperleyLieb.contract_insertArc`, `TemperleyLieb.insertArc_contract`, `TemperleyLieb.insertArc_eq_iff`, `TemperleyLieb.exists_val_eq_succ_of_le`: adjacent-arc insertion inverse to `contract` and pigeonhole existence of an innermost consecutive arc in `{0, …, n + 1}` on `2n + 2` points.
- `TemperleyLieb.singleRightCup`, `TemperleyLieb.singleRightCup_succ_mul_e`, `TemperleyLieb.singleRightCupDiagram`: single right-cup generator words `e_{n-1} ⋯ e_a` (`1` at `a = n`) and their planar Brauer diagrams.
- `TemperleyLieb.strandIncl_of_mul_singleRightCup`, `TemperleyLieb.middleLoopCount_addStrand_singleRightCupDiagram`, `TemperleyLieb.composeDiagram_addStrand_singleRightCupDiagram`, `TemperleyLieb.temperleyLiebToPlanar_surjective`: loop-free right multiplication by `singleRightCup` in `BrauerAlgebra` realizing `insertArc` on planar matchings, and surjectivity of `temperleyLiebToPlanar` over any commutative semiring.
- `TemperleyLieb.card_reducedMonomial_eq_catalan`: `Fintype.card (TauCeti.TemperleyLieb.ReducedMonomial m) = catalan (m + 1)` via half-diagram ballot counts `halfCount (s + 1 + r) (s + 1 - r)`.
- `TemperleyLieb.temperleyLiebToPlanar_bijective`, `TemperleyLieb.temperleyLiebAlgEquivPlanar`, `TemperleyLieb.temperleyLiebToBrauer_injective`: all-strand planar Brauer isomorphism and faithfulness of `temperleyLiebToBrauer` over every commutative ring.
- `TemperleyLieb.diagramBasis`, `TemperleyLieb.diagramCoeff`, `TemperleyLieb.capformBasis`, `TemperleyLieb.capformCoeff`, `TemperleyLieb.strandIncl_capformBasis_mul_singleRightCup`, `TemperleyLieb.reducedMonomialBasis`, `TemperleyLieb.finrank_eq_catalan`, `TemperleyLieb.e_ne_zero`: canonical planar-diagram, cap-form, and reduced-monomial bases, Catalan rank formula, and non-vanishing of all generators `e δ i`.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*


### Reduced Monomials, One-Defect Representations, and Single-Interval Jones–Wenzl Coefficients

`PaperLib.Algebra.TemperleyLieb.JonesWenzlExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/JonesWenzlExpansion.lean) · 92 public theorems · 22 definitions · 1,347 lines

Flags: 1 formalization caveat

This module develops standard reduced Temperley–Lieb monomials on `m` generators (`m + 1` strands), proves that they span `TauCeti.TemperleyLieb R δ (m + 1)` over any commutative semiring `R`, constructs the `m`-dimensional one-defect matrix representation `TauCeti.TemperleyLieb.oneDefectRep`, and proves unconditionally the closed quantum-integer formula and characteristic-`0` Frenkel–Khovanov rational specialization for the single-interval coefficients `c(U_{1, k})` (`1 ≤ k ≤ m`) in every reduced-monomial expansion of `TauCeti.TemperleyLieb.jonesWenzl δ (m + 1)`.

**Main declarations**

- `TauCeti.TemperleyLieb.intervalU`, `TauCeti.TemperleyLieb.tlGenSeq`, `TauCeti.TemperleyLieb.tlInterval`: ascending interval products in monoids and `TemperleyLieb R δ (m + 1)`.
- `TauCeti.TemperleyLieb.ReducedMonomial`: finite type of standard reduced Temperley–Lieb monomials `U_{r_1, s_1} ⋯ U_{r_p, s_p}` (`1 ≤ r_j ≤ s_j ≤ m`, `r_1 > ⋯ > r_p`, `s_1 > ⋯ > s_p`), with `eval`, `toTL`, `aug_toTL`, and prefix/last/penultimate interval factorizations.
- `TauCeti.TemperleyLieb.exists_smul_toTL_eq_list_prod`, `TauCeti.TemperleyLieb.span_range_toTL`, `TauCeti.TemperleyLieb.exists_eq_sum_toTL`, `TauCeti.TemperleyLieb.jonesWenzlCoeff`: word-length reduction, module spanning of `TemperleyLieb R δ (m + 1)`, and canonical expansion of `jonesWenzl δ (m + 1)`.
- `TauCeti.TemperleyLieb.oneDefectWeight`, `TauCeti.TemperleyLieb.oneDefectGen`, `TauCeti.TemperleyLieb.oneDefectRep`, `TauCeti.TemperleyLieb.oneDefectRep_jonesWenzl`: rank-one `m`-dimensional representation of `TemperleyLieb R δ (m + 1)` and annihilation of `jonesWenzl δ (m + 1)`.
- `TauCeti.TemperleyLieb.coeff_singleInterval_one_of_jonesWenzl_eq_sum`, `TauCeti.TemperleyLieb.coeff_singleInterval_one_two_mul_of_jonesWenzl_eq_sum`, `TauCeti.TemperleyLieb.coeff_singleInterval_one_two_mul_ne_zero`: exact formula `(-1) ^ k * [m + 1 - k]_δ * [m + 1]_δ⁻¹` for `c(U_{1, k})` and non-zero specialization `(-ε) ^ k * (m + 1 - k) / (m + 1)` at `δ = 2 * ε` (`ε * ε = 1`) in characteristic `0`.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Frenkel & Khovanov 1997](https://doi.org/10.1215/s0012-7094-97-08715-9), *Canonical bases in tensor products and graphical calculus for U_q(sl_2)*


### Temperley--Lieb Generator Pairs and Kauffman Braid Representations

`PaperLib.Algebra.TemperleyLieb.KauffmanPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/KauffmanPair.lean) · 85 public theorems · 12 definitions · 839 lines

This module formalizes the Artin braid relation on arbitrary multiplicative types, adjacent Temperley--Lieb cup-cap generator pairs `(e₁, e₂)` in arbitrary algebras, their universal three-strand classification via `TauCeti.TemperleyLieb R δ 3`, and Kauffman's invertible crossing elements, Hecke and skein relations, symmetric triple-product formula, and induced three-strand braid group representations factoring through the universal Jones representation.

**Main declarations**

- `TauCeti.SatisfiesArtinBraid`: the Artin braid relation `a * b * a = b * a * b` on any `[Mul M]`, with symmetry, reflexivity, multiplicative functoriality, unit reflection, group inversion, and bridge `TauCeti.BraidGroup.satisfiesArtinBraid_sigma`.
- `TauCeti.IsTemperleyLiebPair`: predicate that `(e₁, e₂)` in a semiring `A` with `SMul R A` satisfies `e₁ ^ 2 = δ • e₁`, `e₂ ^ 2 = δ • e₂`, `e₁ * e₂ * e₁ = e₁`, and `e₂ * e₁ * e₂ = e₂`, together with symmetry, loop-sign negation, and algebra homomorphism transport.
- `TauCeti.TemperleyLieb.isTemperleyLiebPair_e`, `TauCeti.TemperleyLieb.liftThree`, `TauCeti.TemperleyLieb.liftThreeEquiv`: canonical generator pairs in `TemperleyLieb R δ n` and universal bijection `(TemperleyLieb R δ 3 →ₐ[R] A) ≃ {p : A × A // IsTemperleyLiebPair δ p.1 p.2}`.
- `TauCeti.kauffmanLoopParam`, `TauCeti.kauffmanBraid`, `TauCeti.kauffmanBraidInv`, `TauCeti.kauffmanBraidUnit`: Kauffman loop parameter `-(q ^ 2 + qInv ^ 2)`, crossing element `q • 1 + qInv • e`, formal inverse `qInv • 1 + q • e`, linear skein identity, quadratic Hecke relation, and bundled unit in `Aˣ`.
- `TauCeti.IsTemperleyLiebPair.kauffmanBraid_triple_mul`, `TauCeti.IsTemperleyLiebPair.kauffmanBraidRep`, `TauCeti.IsTemperleyLiebPair.kauffmanBraidMonoidHom`, `TauCeti.IsTemperleyLiebPair.kauffmanBraidRep_eq_comp_jones`: symmetric triple-product formulas, induced three-strand Artin braid group representations `BraidGroup 3 →* Aˣ` and `BraidGroup 3 →* A`, and universal factorization through `TauCeti.TemperleyLieb.jones 3`.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Temperley--Lieb Matrix Models, Three-Strand Wedderburn Structure, and Jones--Burau Conjugacy

`PaperLib.Algebra.TemperleyLieb.MatrixModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/MatrixModel.lean) · 103 public theorems · 16 definitions · 960 lines

This module constructs the standard `2 × 2` matrix realization of adjacent Temperley--Lieb generator pairs, establishes Catalan `5`-monomial spanning and the Artin--Wedderburn structure theorem for `TauCeti.TemperleyLieb R δ 3`, and proves the `3`-strand Jones--Burau conjugacy theorem.

**Main declarations**

- `TauCeti.TemperleyLieb.stdMatrixLeft`, `TauCeti.TemperleyLieb.stdMatrixRight`, `TauCeti.TemperleyLieb.stdMatrixSwap`: standard `2 × 2` Temperley--Lieb matrices and swap.
- `TauCeti.TemperleyLieb.isTemperleyLiebPair_stdMatrix`, `TauCeti.TemperleyLieb.threeStrandRep`: `2 × 2` Temperley--Lieb pair and `3`-strand representation proving noncommutativity.
- `TauCeti.TemperleyLieb.catalanMonomialsThree`, `TauCeti.TemperleyLieb.span_catalanMonomialsThree`: five Catalan monomials `{1, e δ 0, e δ 1, e δ 0 * e δ 1, e δ 1 * e δ 0}` spanning `TL_3`.
- `TauCeti.TemperleyLieb.wedderburnHomThree`, `TauCeti.TemperleyLieb.wedderburnInvThree`, `TauCeti.TemperleyLieb.wedderburnAlgEquivThree`: Artin--Wedderburn homomorphism, four-way unit characterization (`wedderburnHomThree_bijective_tfae`), explicit inverse, and Jones--Wenzl image.
- `TauCeti.TemperleyLieb.jonesBurauGauge`, `TauCeti.TemperleyLieb.threeStrandUnitsHom`, `TauCeti.TemperleyLieb.jones_three_conj_eq_reducedBurauCol`: diagonal gauge conjugating `3`-strand Jones onto `q ^ e(b)` times reduced `3`-strand Burau at `t = q⁻⁴`.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Quantum Permutation Coactions and Spin Planar Algebra Duality

`PaperLib.Algebra.TemperleyLieb.QuantumPermutationPlanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/QuantumPermutationPlanar.lean) · 11 public theorems · 7 definitions · 1,043 lines

T. Banica's Tannakian correspondence between quantum permutation groups (Wang magic unitaries) and planar $*$-subalgebras of V. F. R. Jones's spin planar algebra $\mathcal{S}_N$:

1. **Tensor-power coactions and Frobenius shift invariance**:
- Tensor-power coaction `spinCoaction` and fixed-point subspaces `spinCoactionFixedSubmodule`.
- Complete closure `spinCoactionPlanarSubalgebra` under units, box juxtaposition, `spinStar`, cyclic rotation (proved algebraically via the magic-unitary Frobenius shift identity over any unital `StarRing` $\mathbb{C}$-algebra), extensions, and contractions.
2. **Converse criterion, classical permutation groups, $2$-box symmetry, and reconstruction**:
- Converse magic-unitary criterion `isMagicUnitary_iff_spinUnit_and_diagContract` from $2$-box unit invariance and $L_{2,1}(E_1)$ intertwining.
- Classical subgroup realization `classicalPermMagicUnitary` and `spinCoactionFixedSubmodule_classicalPermMagicUnitary`.
- $2$-box Frobenius commutation `spin2Box_mem_spinCoactionFixedSubmodule_iff`, generated subalgebra `spinPlanarGeneratedBy2Box`, universal property `spinPlanarGeneratedBy2Box_le_iff`, and Banica's Tannakian reconstruction theorem `banica_spinPlanarSubalgebra_realization`.

**Main declarations**

- `PlanarAlgebra.magicWord`, `PlanarAlgebra.spinCoaction`, `PlanarAlgebra.spinCoactionFixedSubmodule`, `PlanarAlgebra.spinCoactionPlanarSubalgebra`
- `PlanarAlgebra.isMagicUnitary_iff_spinUnit_and_diagContract`
- `PlanarAlgebra.classicalPermMagicUnitary`, `PlanarAlgebra.isMagicUnitary_classicalPermMagicUnitary`, `PlanarAlgebra.spinCoactionFixedSubmodule_classicalPermMagicUnitary`
- `PlanarAlgebra.spin2Box`, `PlanarAlgebra.spin2Box_mem_spinCoactionFixedSubmodule_iff`, `PlanarAlgebra.spinPlanarGeneratedBy2Box`, `PlanarAlgebra.spinPlanarGeneratedBy2Box_le_iff`
- `PlanarAlgebra.banica_spinPlanarSubalgebra_realization`

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem; Banica's Tannakian reconstruction theorem realizing every spin planar *-subalgebra of S_N as the fixed-point planar algebra of a magic unitary quantum permutation coaction (Banica 1999, 2005; Woronowicz 1988). (1 declaration; Banica 2005)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Banica 2005](https://doi.org/10.1016/j.jfa.2004.11.002), *Quantum automorphism groups of homogeneous graphs*; [Wang 1998](https://doi.org/10.1007/s002200050385), *Quantum Symmetry Groups of Finite Spaces*; [Banica 1999](https://doi.org/10.1007/s002080050315), *Symmetries of a generic coaction*


### Semisimplicity, Wedderburn–Artin Splitting, and Corner Localization of Temperley–Lieb Algebras

`PaperLib.Algebra.TemperleyLieb.Semisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/Semisimple.lean) · 22 public theorems · 18 definitions · 1,469 lines

This module establishes the Wedderburn–Artin splitting into matrix algebras over cell modules, exact Catalan dimension, semisimplicity, boundary corner algebra isomorphisms, and multiplicity-preserving corner localization for the Temperley–Lieb algebra `TauCeti.TemperleyLieb K δ n` over a field `K` whenever the quantum integers `[1]_δ, …, [n]_δ` are nonzero.

**Main declarations**

- `TemperleyLiebRep.AdmissibleDefects`, `TemperleyLiebRep.isSimpleModule_cellModule`, `TemperleyLiebRep.finrank_end_cellModule_eq_one`, `TemperleyLiebRep.eq_of_nonempty_linearEquiv_cellModule`, `TemperleyLiebRep.wedderburnHom`, `TemperleyLiebRep.wedderburnHom_surjective`, `TemperleyLiebRep.wedderburnEquiv`, `TemperleyLiebRep.finrank_temperleyLieb_eq_catalan`, `TemperleyLiebRep.isSemisimpleRing_temperleyLieb`: simplicity and Schur's lemma for cell modules, Wedderburn–Artin isomorphism, exact Catalan dimension, and semisimplicity.
- `TemperleyLiebRep.cornerEquivLast`, `TemperleyLiebRep.cornerEquivZero`: boundary corner algebra isomorphisms `TemperleyLieb K δ m ≃ₐ[K] e * TemperleyLieb K δ (m + 2) * e`.
- `TemperleyLiebRep.localizedLastSubmodule`, `TemperleyLiebRep.LocalizedLast`, `TemperleyLiebRep.localizedLastMap`, `TemperleyLiebRep.localizedLastCellModuleEquiv`, `TemperleyLiebRep.finrank_eq_sum_finrank_hom_cellModule_mul`, `TemperleyLiebRep.homCellModuleEquivLocalizedLast`, `TemperleyLiebRep.finrank_hom_cellModule_eq_localizedLast`: abstract corner localization functor, total module dimension decomposition, and multiplicity stability.

**Sources**: [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Westbury 1995](https://doi.org/10.1007/bf02572380), *The representation theory of the Temperley-Lieb algebras*


### Disc-Ordered Tangle Pairings, Fuss–Catalan Diagrams, and Tensor/Spin Planar Algebras

`PaperLib.Algebra.TemperleyLieb.SpinPlanarAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/SpinPlanarAlgebra.lean) · 62 public theorems · 36 definitions · 1,487 lines

Concrete disc-ordered (concatenated) tangle pairings, diagrammatic Temperley–Lieb and Bisch–Jones bicolor Fuss–Catalan planar diagram families, and V. F. R. Jones's tensor planar algebra $\mathcal{T}_N$ and spin planar algebra $\mathcal{S}_N$ under standard Lean axioms:

1. **Disc-ordered tangle pairings and bicolor Fuss–Catalan diagrams**:
- Clockwise box boundary ports `Fin (2 * k)`, disc-ordered concatenated tangle pairings `OrderedTanglePairing` (linearly concatenated boundary ports `Fin (2 * (ins.sum + out))` with internal loop counts, fixing a cut ordering without annular cyclic offsets, nested input discs, or region shading), and vertical/rainbow pairings `vertIdPairing` / `OrderedTanglePairing.vertId` / `vertIdPairingFC`.
- Clockwise $\circ \bullet \bullet \circ$ coloring `fcColor` on `Fin (4 * n)`, monochromatic noncrossing pairings `IsFussCatalanDiagram` / `fussCatalanFinset`, vertical-identity closure, and exact small-degree Fuss–Catalan counts `1, 1, 3` (`n = 0, 1, 2`).
2. **Tensor planar algebra $\mathcal{T}_N$ and spin planar algebra $\mathcal{S}_N$**:
- Tensor box spaces `TensorBox N k`, Kronecker tangle compatibility `tangleKronecker`, forward boundary concatenation `appendPortAssign`, and multilinear `1`-input concatenated tangle evaluation `tensorTangleEval` (including port-reversal evaluation `tensorTangleEval_vertId`).
- Clockwise duplicated spin boundary assignments `spinPortAssign` and $2 \times k$ clockwise port matrices `spinPortMatrix`, spin box spaces `SpinBox N k`, weighted tangle evaluation `spinTangleEval` (with explicit `loopWeight : ℂ` since `OrderedTanglePairing` carries no checkerboard shading), box multiplication `spinMul`, antilinear involution `spinStar` (`spinStar_spinStar`, `spinStar_zero`, `spinStar_add`, `spinStar_smul`), cyclic rotations `spinRotate`, tensor juxtaposition `spinBoxProduct`, extensions/contractions `spinSumExtend`, `spinDupExtend`, `spinSumContract`, `spinDiagContract`, right inclusions `spinIncl`, right conditional expectations `spinExpect`, Jones elements `spinJonesElem`, rescaled Temperley–Lieb projections `spinTLProj1` (`spinTLProj1_eq_inv_smul_spinIncl_spinJonesElem`) and `spinTLProj2` satisfying $e_1 e_2 e_1 = N^{-1} e_1$ and $e_2 e_1 e_2 = N^{-1} e_2$, the inductive generating tangle grammar `ElemSpinTangle`, and planar $*$-subalgebras `SpinPlanarSubalgebra`.

**Main declarations**

- `PaperLib.PlanarAlgebra.OrderedTanglePairing`, `PaperLib.PlanarAlgebra.OrderedTanglePairing.vertId`, `PaperLib.PlanarAlgebra.OrderedTanglePairing.vertId_parts`, `PaperLib.PlanarAlgebra.OrderedTanglePairing.vertId_loops`, `PaperLib.PlanarAlgebra.vertIdPairing`, `PaperLib.PlanarAlgebra.fcColor`, `PaperLib.PlanarAlgebra.IsFussCatalanDiagram`, `PaperLib.PlanarAlgebra.fussCatalanFinset`, `PaperLib.PlanarAlgebra.vertIdPairingFC`, `PaperLib.PlanarAlgebra.card_ncPairingFinset_two_mul`, `PaperLib.PlanarAlgebra.vertIdPairing_mem_ncPairingFinset`, `PaperLib.PlanarAlgebra.vertIdPairingFC_mem_fussCatalanFinset`, `PaperLib.PlanarAlgebra.card_fussCatalanFinset_zero`, `PaperLib.PlanarAlgebra.card_fussCatalanFinset_one`, `PaperLib.PlanarAlgebra.card_fussCatalanFinset_two`
- `PaperLib.PlanarAlgebra.TensorBox`, `PaperLib.PlanarAlgebra.tangleKronecker`, `PaperLib.PlanarAlgebra.appendPortAssign`, `PaperLib.PlanarAlgebra.tensorTangleEval`, `PaperLib.PlanarAlgebra.tensorTangleEval_vertId`
- `PaperLib.PlanarAlgebra.SpinBox`, `PaperLib.PlanarAlgebra.spinPortAssign`, `PaperLib.PlanarAlgebra.spinPortMatrix`, `PaperLib.PlanarAlgebra.spinPortMatrix_swap_rows`, `PaperLib.PlanarAlgebra.spinTangleEval`, `PaperLib.PlanarAlgebra.spinTangleEval_vertId`, `PaperLib.PlanarAlgebra.spinUnit`, `PaperLib.PlanarAlgebra.spinMul`, `PaperLib.PlanarAlgebra.spinStar`, `PaperLib.PlanarAlgebra.spinStar_spinStar`, `PaperLib.PlanarAlgebra.spinStar_zero`, `PaperLib.PlanarAlgebra.spinStar_add`, `PaperLib.PlanarAlgebra.spinStar_smul`, `PaperLib.PlanarAlgebra.spinRotate`, `PaperLib.PlanarAlgebra.spinBoxProduct`, `PaperLib.PlanarAlgebra.spinSumExtend`, `PaperLib.PlanarAlgebra.spinDupExtend`, `PaperLib.PlanarAlgebra.spinSumContract`, `PaperLib.PlanarAlgebra.spinDiagContract`, `PaperLib.PlanarAlgebra.spinIncl`, `PaperLib.PlanarAlgebra.spinExpect`, `PaperLib.PlanarAlgebra.spinJonesElem`, `PaperLib.PlanarAlgebra.spinTLProj1`, `PaperLib.PlanarAlgebra.spinTLProj1_eq_inv_smul_spinIncl_spinJonesElem`, `PaperLib.PlanarAlgebra.spinTLProj2`, `PaperLib.PlanarAlgebra.spinTLProj_temperleyLieb_three`, `PaperLib.PlanarAlgebra.ElemSpinTangle`, `PaperLib.PlanarAlgebra.ElemSpinTangle.eval`, `PaperLib.PlanarAlgebra.ElemSpinTangle.eval_comp`, `PaperLib.PlanarAlgebra.SpinPlanarSubalgebra`

**Sources**: [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Bisch & Jones 1997](https://doi.org/10.1007/s002220050137), *Algebras associated to intermediate subfactors*; [Banica 2005](https://doi.org/10.1016/j.jfa.2004.11.002), *Quantum automorphism groups of homogeneous graphs*


### Spin Cap-Contractions, Choi Composition, and Haar Moment Positivity

`PaperLib.Algebra.TemperleyLieb.SpinPlanarIntertwiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/SpinPlanarIntertwiner.lean) · 7 public theorems · 12 definitions · 1,177 lines

Planar Frobenius-reciprocity cap-contractions, flat identity boxes, Choi composition, right-box product intertwining, and truncated Haar moment positivity for spin planar subalgebras `Q : SpinPlanarSubalgebra N`:

1. **Cyclic shifts and middle cap-contractions (`spinCapContract`, `iterMidCap`)**:
- Arbitrary cyclic index shifts via powers of `ElemSpinTangle.rotate`, elementary cap-contraction `spinCapContract`, interior cap-contraction, and iterated middle contraction `iterMidCap`.
2. **Flat units, Choi composition, and box-product intertwining (`spinFlatUnit`, `spinChoiComp`)**:
- Flat `2k`-box units `spinFlatUnit N k ∈ Q.space (k + k)`, Choi composition closure `spinChoiComp_mem`, right-box product intertwining `spinProj_boxProduct_right`, and the fixed-point Haar moment identity `sum_spinHaarKernel_append_of_mem`.
3. **Choi–Haar moment positivity (`re_sum_spinHaarKernel_append_nonneg`)**:
- Realization of degree-bounded planar intertwiners as a finite-dimensional matrix $*$-subalgebra and nonnegativity of the truncated Haar square pairing via `re_quad_matCondExpect_conjTranspose_mul_self_nonneg`.

**Main declarations**

- `PlanarAlgebra.spinCapContract`, `PlanarAlgebra.eval_spinCapContract_apply`
- `PlanarAlgebra.iterMidCap`, `PlanarAlgebra.iterMidCap_mem`
- `PlanarAlgebra.spinFlatUnit`, `PlanarAlgebra.spinFlatUnit_mem`
- `PlanarAlgebra.spinChoiComp`, `PlanarAlgebra.spinChoiComp_mem`
- `PlanarAlgebra.spinProj_boxProduct_right`, `PlanarAlgebra.sum_spinHaarKernel_append_of_mem`
- `PlanarAlgebra.re_sum_spinHaarKernel_append_nonneg`

**Sources**: [Banica 1999](https://doi.org/10.1007/s002080050315), *Symmetries of a generic coaction*; [Jones & Penneys 2011](https://doi.org/10.4171/qt/23), *The embedding theorem for finite depth subfactor planar algebras*


### Frobenius Conditional Expectations and Spin Planar Projections

`PaperLib.Algebra.TemperleyLieb.SpinPlanarProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/SpinPlanarProjection.lean) · 19 public theorems · 12 definitions · 966 lines

Finite-dimensional Hilbert–Schmidt conditional expectation positivity on matrix $*$-subalgebras and orthogonal projections onto spin planar subalgebras `Q : SpinPlanarSubalgebra N`:

1. **Frobenius conditional expectations (`matCondExpect`)**:
- Orthogonal projection onto any unital $*$-subalgebra $S \subseteq M_I(\mathbb{C})$ under the Hilbert–Schmidt inner product $\langle A, B \rangle = \mathrm{Tr}(A^* B)$, spectral-projection positivity $\mathrm{Re}\,\langle v, E_S(X^* X) v \rangle \ge 0$, and block-matrix lifting `blockStarSubalgebra`.
2. **Spin orthogonal projections and planar Haar moment kernels (`spinProj`, `spinHaarKernel`)**:
- Degreewise orthogonal projections $P_k : \mathcal{S}_N(k) \to \mathcal{S}_N(k)$ onto $Q_k$, formal-adjoint tangle intertwining `spinProj_comp_of_adjoint_pair`, cyclic rotation invariance, and row/column sum and orthogonality-idempotence identities for $H_k(j, i) = (P_k \delta_i)(j)$.

**Main declarations**

- `PlanarAlgebra.matCondExpect`, `PlanarAlgebra.matCondExpect_mem`, `PlanarAlgebra.eq_matCondExpect_of_mem_of_ortho`, `PlanarAlgebra.trace_conjTranspose_mul_matCondExpect`, `PlanarAlgebra.isHermitian_matCondExpect_conjTranspose_mul_self`, `PlanarAlgebra.re_quad_matCondExpect_conjTranspose_mul_self_nonneg`
- `PlanarAlgebra.blockStarSubalgebra`, `PlanarAlgebra.matCondExpect_blockStarSubalgebra_apply`
- `PlanarAlgebra.spinDelta`, `PlanarAlgebra.spinDelta_apply`, `PlanarAlgebra.spinProj`, `PlanarAlgebra.spinProj_mem`, `PlanarAlgebra.spinProj_eq_self_iff`, `PlanarAlgebra.sum_star_spinProj_mul`, `PlanarAlgebra.spinProj_comp_of_adjoint_pair`
- `PlanarAlgebra.spinHaarKernel`, `PlanarAlgebra.spinHaarKernel_def`, `PlanarAlgebra.spinHaarKernel_of_eq_zero`, `PlanarAlgebra.star_spinHaarKernel`, `PlanarAlgebra.spinHaarKernel_rotate`, `PlanarAlgebra.sum_spinHaarKernel_snoc_right`, `PlanarAlgebra.sum_spinHaarKernel_snoc_left`, `PlanarAlgebra.spinHaarKernel_snoc_snoc_right`, `PlanarAlgebra.spinHaarKernel_snoc_snoc_left`

**Sources**: [Banica 1999](https://doi.org/10.1007/s002080050315), *Symmetries of a generic coaction*; [Jones & Penneys 2011](https://doi.org/10.4171/qt/23), *The embedding theorem for finite depth subfactor planar algebras*


### GNS Haar Reconstruction for Spin Planar Subalgebras

`PaperLib.Algebra.TemperleyLieb.SpinPlanarReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/SpinPlanarReconstruction.lean) · 3 public theorems · 14 definitions · 1,329 lines

Self-contained Tannakian reconstruction of a magic unitary over $\mathcal{B}(\ell^2(\mathbb{N}))$ from any spin planar subalgebra `Q : SpinPlanarSubalgebra N`:

1. **Planar Haar functional on noncommutative $*$-polynomials**:
- Word evaluation `spinWordHaar` via `spinHaarKernel Q`, reversal conjugate-symmetry, cyclic traciality, and linear extension to `TauCeti.StarPolynomial ℂ (Fin N × Fin N)` as a normalized positive functional `spinHaarFunctional Q`.
2. **Bounded GNS magic unitary and exact fixed-point recovery**:
- Uniform operator-norm bound `1` on generators, GNS magic unitary `spinGNSMagic Q` on `(spinHaarFunctional Q).HilbertGNS`, and exact fixed-point identification with `Q.space k`.
3. **Separable Hilbert-sum amplification onto $\ell^2(\mathbb{N})$**:
- Separability of the GNS Hilbert space, countable Hilbert direct-sum amplification via `lp.ampliation ℕ 2`, unitary transport to `lp (fun _ : ℕ ↦ ℂ) 2`, and the realization theorem `exists_magicUnitary_l2_fixedSpace_eq`.

**Main declarations**

- `PlanarAlgebra.spinHaarKernel_rev`
- `PlanarAlgebra.isMagicUnitary_map_of_starAlgHom`
- `PlanarAlgebra.exists_magicUnitary_l2_fixedSpace_eq`

**Sources**: [Banica 1999](https://doi.org/10.1007/s002080050315), *Symmetries of a generic coaction*; [Jones & Penneys 2011](https://doi.org/10.4171/qt/23), *The embedding theorem for finite depth subfactor planar algebras*


### Type-$B$ Temperley--Lieb Algebras and Their Type-$D$ Subalgebras

`PaperLib.Algebra.TemperleyLieb.TypeB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TemperleyLieb/TypeB.lean) · 90 public theorems · 25 definitions · 973 lines

Let $R$ be a commutative semiring, $\delta \in R$, and $n \in \mathbb{N}$. The **type-$B$ Temperley--Lieb algebra** `TypeBTemperleyLieb R δ n` is the associative unital $R$-algebra generated by the boundary pole involution $s_0$ and the $n - 1$ cup-cap generators $\{u_i\}_{i \in \mathrm{Fin}(n - 1)}$, subject to the usual type-$A$ Temperley--Lieb relations on $\{u_i\}$ together with the boundary relations $$s_0^2 = 1, \qquad u_0 s_0 u_0 = 0, \qquad s_0 u_i = u_i s_0 \quad (i \ge 1).$$

**Main declarations**

- `TypeBTemperleyLieb.Gen`, `TypeBTemperleyLieb.Rel`, `TypeBTemperleyLieb`: presentation of the type-$B$ Temperley--Lieb algebra as a quotient of `FreeAlgebra R (TypeBTemperleyLieb.Gen n)`.
- `TypeBTemperleyLieb.mkAlgHom`, `TypeBTemperleyLieb.s0`, `TypeBTemperleyLieb.u`, `TypeBTemperleyLieb.unitS0`, `TypeBTemperleyLieb.lift`, `TypeBTemperleyLieb.hom_ext`, `TypeBTemperleyLieb.adjoin_range`, `TypeBTemperleyLieb.induction`: generators, relations, universal property, and structural induction.
- `TypeBTemperleyLieb.fromTemperleyLieb`, `TypeBTemperleyLieb.augPos`, `TypeBTemperleyLieb.augNeg`, `TypeBTemperleyLieb.algebraMap_injective`, `TypeBTemperleyLieb.s0_ne_one`, `TypeBTemperleyLieb.s0_ne_neg_one`: type-$A$ embedding, boundary augmentations, and non-degeneracy of the base ring and boundary generator.
- `TypeBTemperleyLieb.mapRingHom`, `TypeBTemperleyLieb.signFlipAlgEquiv`, `TypeBTemperleyLieb.loopSignEquiv`, `TypeBTemperleyLieb.reverseOp`, `TypeBTemperleyLieb.reverse`, `TypeBTemperleyLieb.strandIncl`: functorial ring change, sign-flip and loop-sign dualities, word-reversal anti-involution, and strand-tower inclusion.
- `TypeBTemperleyLieb.uZero`, `TypeBTemperleyLieb.typeDSubalgebra`, `TypeBTemperleyLieb.signFlipAlgEquiv_mem_typeDSubalgebra`, `TypeBTemperleyLieb.threeStrandRep`, `TypeBTemperleyLieb.uZero_mul_u_one_ne_comm`: type-$D$ generator and subalgebra relations, sign-flip invariance, and concrete $3$-strand matrix separation witnesses over $\mathbb{Z}$.

**Sources**: [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Goodman, de la Harpe & Jones 1989](https://doi.org/10.1007/978-1-4613-9641-3), *Coxeter Graphs and Towers of Algebras*; [tom Dieck 1994](https://doi.org/10.1515/crll.1994.451.71), *Symmetrische Brücken und Knotentheorie zu den Dynkin-Diagrammen vom Typ B*; [Green 1998](https://doi.org/10.1142/s0218216598000103), *Generalized Temperley–Lieb algebras and decorated tangles*


