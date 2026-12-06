# Cellular

Area `PaperLib.Algebra.Cellular` of DeepMind's PaperLib: 13 modules, 302 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Dihedral` | 12 | Orthogonal Central Gluing, Obstructions, and Cellularity of Dihedral Group Algebras |
| `DihedralField` | 8 | Field Cellularity Equivalence for Finite Dihedral Group Algebras |
| `DihedralMixed` | 1 | Converse Splitting Criterion and Mixed Modular Cellularity of Dihedral Group Algebras |
| `DihedralOddPrime` | 4 | Odd Prime-Power Modular Cellularity of Dihedral Group Algebras |
| `DihedralPrimePower` | 2 | Prime-Power Modular Cellularity of Dihedral Group Algebras |
| `DihedralTower` | 11 | Chebyshev Traces, Reduced Cyclic Quotients, and Quadratic `2 × 2` Cellular Towers |
| `Graded` | 75 | Graded Cellular Algebras, Idempotent Truncations, and Quasi-Heredity |
| `Semisimple` | 9 | Wedderburn Radical Dimension Counts and Semisimplicity for Cellular Algebras |
| `SimpleClassification` | 46 | Cellular Base Change, Simple Module Classification, and Semisimplicity |
| `SimpleModule` | 9 | Simple Modules and Absolute Irreducibility for Weakened Cellular Algebras |
| `Stratified` | 43 | Existential Cellularity and Cellularly Stratified Algebras |
| `WeakBasis` | 51 | Weakened Cellular Bases, Bilinear Scalars, and Symmetrization |
| `WeakCellModule` | 31 | Cell Modules, Tensor Layer Spans, Radical Ranks, and Characteristic-Two Examples |

### Orthogonal Central Gluing, Obstructions, and Cellularity of Dihedral Group Algebras

`PaperLib.Algebra.Cellular.Dihedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/Dihedral.lean) · 12 public theorems · 11 definitions · 1,465 lines

Orthogonal central idempotent gluing and central involution splitting for `CellularAlgebra.IsCellularWith` and `CellularAlgebra.IsCellularAlgebra`, the division-algebra dimension obstruction to cellularity over non-splitting fields, twisted `2 × 2` matrix cellularity, unconditional integral cellular bases for `D₂` and `D₄`, and cellularity of finite dihedral group algebras `R[D_{2n}]` (`DihedralGroup n` for all `n ≥ 1`) over cyclotomic and complex coefficient rings.

**Main declarations**

- `IsIdempotentElem.cornerAntiInvolution`: restriction of an algebra anti-involution to the corner algebra `he.Corner` of an anti-involution-fixed idempotent.
- `TauCeti.CellularBasis.pi`, `TauCeti.CellularBasis.prod`: finite-product and binary-product Graham--Lehrer cellular bases over disjoint-sum cell preorders.
- `CellularAlgebra.orthogonalCentralCornerEquiv`, `CellularAlgebra.IsCellularWith.of_orthogonal_central_idempotents`, `CellularAlgebra.IsCellularWith.of_central_orthogonal_pair`, `CellularAlgebra.IsCellularWith.of_central_involution`: gluing `IsCellularWith` along central anti-involution-fixed orthogonal idempotents and central involutions `(1 ± z) / 2`.
- `CellularAlgebra.IsCellularAlgebra.finrank_eq_one_of_divisionRing`, `CellularAlgebra.not_isCellularAlgebra_real_complex`: every finite-dimensional cellular division algebra over a field `K` has `K`-dimension `1`; in particular `ℂ` is not cellular over `ℝ`.
- `Matrix.offDiagSwapAntiInvolution`, `Matrix.offDiagSwapCellularBasis`: explicit `2 × 2` cellular basis on `Matrix (Fin 2) (Fin 2) R` for the conjugated-transpose anti-involution `X ↦ (Xᵀ).submatrix (swap 0 1) (swap 0 1)`.
- `DihedralGroup.cellularBasisOne`, `DihedralGroup.cellularBasisTwo`: unconditional integral Graham--Lehrer cellular bases of `MonoidAlgebra R (DihedralGroup 1)` and `MonoidAlgebra R (DihedralGroup 2)` over any commutative ring `R`.
- `DihedralGroup.isCellularWith_of_fourierRoot`, `DihedralGroup.isCellularWith_of_isPrimitiveRoot`, `DihedralGroup.isCellularAlgebra_of_isPrimitiveRoot`, `DihedralGroup.isCellularWith_complex`, `DihedralGroup.isCellularAlgebra_complex`: cellularity of `MonoidAlgebra R (DihedralGroup n)` with respect to group inversion for all `n ≥ 1`.

**Literature-linked results**

- *theorem, close match* — Proves cellular gluing along orthogonal central idempotents, the division-algebra dimension-1 obstruction (showing C is not cellular over R), and cellularity of dihedral group algebras over cyclotomic and complex rings. (7 declarations; Graham & Lehrer 1996; König & Xi 1999; Wilcox 2007)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*; [Wilcox 2007](https://doi.org/10.1016/j.jalgebra.2006.10.016), *Cellularity of diagram algebras as twisted semigroup algebras*


### Field Cellularity Equivalence for Finite Dihedral Group Algebras

`PaperLib.Algebra.Cellular.DihedralField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/DihedralField.lean) · 8 public theorems · 0 definitions · 690 lines

Complete characterization of cellularity of finite dihedral group algebras `MonoidAlgebra K (DihedralGroup n)` (`n ≥ 1`) over an arbitrary field `K` (of characteristic `0`, odd prime `p`, or `2`) with respect to both existential cellularity (`CellularAlgebra.IsCellularAlgebra`) and canonical group-inversion cellularity (`CellularAlgebra.IsCellularWith` for `PaperLib.MonoidAlgebra.invOpEquiv K (DihedralGroup n)`).

**Main declarations**

- `CellularAlgebra.IsCellularAlgebra.minpoly_splits_of_central`: for any finite-dimensional cellular `K`-algebra `B` over a field `K` and any central element `z : B`, `(minpoly K z).Splits`.
- `DihedralGroup.isCellularAlgebra_iff_minpoly_splits`, `DihedralGroup.isCellularWith_iff_minpoly_splits`, `DihedralGroup.isCellularAlgebra_iff_isCellularWith`, `DihedralGroup.isCellularAlgebra_tfae`: full TFAE equivalence across all fields `K` and all `n ≥ 1` between existential cellularity, group-inversion cellularity, and linear splitting of `minpoly K (dihedralTrace K n)`.
- `DihedralGroup.isCellularWith_real`, `DihedralGroup.isCellularAlgebra_real`: unconditional cellularity of `MonoidAlgebra ℝ (DihedralGroup n)` for every `n ≥ 1`.
- `DihedralGroup.not_isCellularAlgebra_rat_five`: separating negative witness showing `MonoidAlgebra ℚ (DihedralGroup 5)` is not cellular over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves central elements of a cellular algebra have split minimal polynomials, shows K[D_{2n}] is cellular iff the minimal polynomial of r + r^{-1} splits (equivalently cellular under group inversion), verifies R[D_{2n}], and rules out Q[D_{10}]. (7 declarations; Graham & Lehrer 1996; König & Xi 1999; Guo & Xi 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*


### Converse Splitting Criterion and Mixed Modular Cellularity of Dihedral Group Algebras

`PaperLib.Algebra.Cellular.DihedralMixed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/DihedralMixed.lean) · 1 public theorems · 1 definitions · 1,467 lines

Converse cellularity theorem for finite dihedral group algebras `MonoidAlgebra K (DihedralGroup n)` (`n ≥ 1`) over an arbitrary field `K` (of characteristic `0`, odd prime `p`, or `2`): whenever the minimal polynomial over `K` of the canonical central trace element `dihedralTrace K n = single (r 1) 1 + single (r (-1)) 1` splits into linear factors in `K[X]`, `MonoidAlgebra K (DihedralGroup n)` is cellular with respect to group inversion `PaperLib.MonoidAlgebra.invOpEquiv K (DihedralGroup n)`.

**Main declarations**

- `DihedralGroup.isCellularWith_of_minpoly_splits`: splitting of `minpoly K (dihedralTrace K n)` implies `IsCellularWith K (PaperLib.MonoidAlgebra.invOpEquiv K (DihedralGroup n))`.

**Literature-linked results**

- *theorem, exact match* — Proves that whenever the minimal polynomial of the canonical central trace element r + r^{-1} splits into linear factors over K, K[D_{2n}] is cellular with respect to group inversion. (1 declaration; Graham & Lehrer 1996; König & Xi 1999; Guo & Xi 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*


### Odd Prime-Power Modular Cellularity of Dihedral Group Algebras

`PaperLib.Algebra.Cellular.DihedralOddPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/DihedralOddPrime.lean) · 4 public theorems · 5 definitions · 979 lines

Constructive `CellularBasis` and canonical group-inversion cellularity `CellularAlgebra.IsCellularWith` for finite dihedral group algebras `MonoidAlgebra K (DihedralGroup (p ^ a))` over fields `K` of odd prime characteristic `p` (`a > 0`), together with shared cellular-subalgebra closure and generator-adjoin lemmas for modular dihedral cellularity proofs.

**Main declarations**

- `DihedralGroup.cellularMulSubalgebra`, `DihedralGroup.mem_cellularMulSubalgebra_of_forall`: subalgebra of elements respecting the cellular filtration and left row action at a given cell `μ`.
- `DihedralGroup.adjoin_sr_r_eq_top`: generation of `MonoidAlgebra K (DihedralGroup d)` by `sr 0` and `r 1`.
- `DihedralGroup.isCellularWith_of_oddPrimePower`: `IsCellularWith` for `MonoidAlgebra K (DihedralGroup (p ^ a))` when `CharP K p`, `p` odd prime, `a > 0`.

**Literature-linked results**

- *theorem, close match* — Proves generator reduction for cellular multiplication and establishes canonical group-inversion cellularity of K[D_{2 p^a}] in odd prime characteristic p. (4 declarations; Graham & Lehrer 1996; König & Xi 1999; Guo & Xi 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*


### Prime-Power Modular Cellularity of Dihedral Group Algebras

`PaperLib.Algebra.Cellular.DihedralPrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/DihedralPrimePower.lean) · 2 public theorems · 4 definitions · 978 lines

Constructive `CellularBasis` and canonical group-inversion cellularity `CellularAlgebra.IsCellularWith` for finite dihedral group algebras `MonoidAlgebra K (DihedralGroup (2 ^ a))` over fields `K` of characteristic `2`, together with the unified prime-power cellularity theorem for arbitrary prime powers `p ^ a` in characteristic `p`.

**Main declarations**

- `DihedralGroup.isCellularWith_of_twoPower`: `IsCellularWith` for `MonoidAlgebra K (DihedralGroup (2 ^ a))` when `CharP K 2`.
- `DihedralGroup.isCellularWith_of_primePower`: unified prime-power cellularity theorem for `MonoidAlgebra K (DihedralGroup (p ^ a))` over any field `K` of prime characteristic `p` and any exponent `a : ℕ`.

**Literature-linked results**

- *theorem, close match* — Proves canonical group-inversion cellularity of K[D_{2^{a+1}}] in characteristic 2 and the unified prime-power theorem for K[D_{2 p^a}] in characteristic p. (2 declarations; Graham & Lehrer 1996; König & Xi 1999; Guo & Xi 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*


### Chebyshev Traces, Reduced Cyclic Quotients, and Quadratic `2 × 2` Cellular Towers

`PaperLib.Algebra.Cellular.DihedralTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/DihedralTower.lean) · 11 public theorems · 2 definitions · 896 lines

Reusable polynomial-splitting, Chinese-remainder, and `2 × 2` nilpotent cellular-tower infrastructure supporting the converse splitting theorem for finite dihedral group algebras over arbitrary fields.

**Main declarations**

- `DihedralGroup.dihedralTrace`: the central inversion-invariant trace element `single (r 1) 1 + single (r (-1)) 1` in `MonoidAlgebra K (DihedralGroup n)`.
- `DihedralGroup.dihedralTrace_mul_comm`, `DihedralGroup.unop_invOpEquiv_dihedralTrace`, `DihedralGroup.chebyshevTracePoly`, `DihedralGroup.aeval_chebyshevTracePoly`, `DihedralGroup.minpoly_aeval_splits`: centrality, inversion invariance, Chebyshev trace polynomials, and polynomial minimal-polynomial splitting preservation.
- `DihedralGroup.isCellularWith_of_nilpotent_twoByTwo_tower`: cellularity of an algebra `B` of dimension `≤ 4 d` generated over a central nilpotent element `w` (`w ^ d = 0`, `w ^ (d - 1) ≠ 0`) by a `2 × 2` rank-one Gram family `c s t`.
- `DihedralGroup.isCellularWith_of_charTwo_quadratic_tower`, `DihedralGroup.isCellularWith_of_charNeTwo_quadratic_tower`: specialization of the `2 × 2` nilpotent tower to non-degenerate dihedral quadratic corner algebras in characteristic `2` (`λ ≠ 0`) and characteristic `≠ 2` (`λ ^ 2 - 4 ≠ 0`).
- `DihedralGroup.zmod_crt_bijective`, `DihedralGroup.mul_ne_zero_of_crt_rotations`: coprime Chinese-remainder rotation bijection and nonvanishing product lemma.

**Literature-linked results**

- *theorem, close match* — Proves centrality and inversion invariance of dihedralTrace, Chebyshev evaluation and splitting transport, Chinese-remainder decomposition, and cellularity of nilpotent/quadratic 2x2 matrix towers. (8 declarations; Graham & Lehrer 1996; König & Xi 1999; Guo & Xi 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Guo & Xi 2009](https://doi.org/10.1016/j.jpaa.2008.05.004), *Cellularity of twisted semigroup algebras*


### Graded Cellular Algebras, Idempotent Truncations, and Quasi-Heredity

`PaperLib.Algebra.Cellular.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/Graded.lean) · 75 public theorems · 21 definitions · 1,206 lines

Closed cell filtrations, cell-column projections, König--Xi idempotent truncations, Hu--Mathas internally graded cellular bases and graded cell modules, and the Graham--Lehrer quasi-heredity criterion on top of `TauCeti.CellularBasis`.

**Main declarations**

- `TauCeti.CellularBasis.upperSpan`, `TauCeti.CellularBasis.cellColProj`, `TauCeti.CellularBasis.eq_zero_of_mul_basis_eq_zero`, `TauCeti.CellularBasis.eq_zero_of_basis_mul_eq_zero`, `TauCeti.CellularBasis.weightIdempotent_eq_zero_iff`, `TauCeti.CellularBasis.cornerBasis`, `TauCeti.CellularBasis.idempotentTrunc`, `TauCeti.CellularBasis.IsQuasiHereditary`, `TauCeti.CellularBasis.isQuasiHereditary_tfae`, `TauCeti.CellularBasis.isQuasiHereditary_field_tfae`.
- `TauCeti.GradedCellularBasis`, `TauCeti.GradedCellularBasis.basis_repr_proj_apply`, `TauCeti.GradedCellularBasis.gradeBasis`, `TauCeti.GradedCellularBasis.isHomogeneous_lowerSpan`, `TauCeti.GradedCellularBasis.isHomogeneous_upperSpan`, `TauCeti.GradedCellularBasis.adapted_mem_grading_zero`, `TauCeti.GradedCellularBasis.idempotentTrunc`, `TauCeti.GradedCellularBasis.cellModuleGrading`, `TauCeti.GradedCellularBasis.cellModuleDecomposition`, `TauCeti.GradedCellularBasis.cellModuleGradedSMul`, `TauCeti.GradedCellularBasis.gramMatrix_eq_zero_of_deg_add_ne_zero`, `TauCeti.GradedCellularBasis.cellForm_eq_zero_of_mem_grading`, `TauCeti.GradedCellularBasis.isHomogeneous_cellRadical`, `TauCeti.GradedCellularBasis.ofTrivialGrading`, `TauCeti.GradedCellularBasis.matrix`, `TauCeti.GradedCellularBasis.dualNumber`.

**Literature-linked results**

- *theorem, close match* — Proves stability of cellular bases under idempotent truncation, the Graham-Lehrer equivalence for quasi-heredity, homogeneity of cell ideals, and degree-orthogonality of the graded cell bilinear form. (8 declarations; Hu & Mathas 2010; Cline, Parshall & Scott 1988; König & Xi 1999; Graham & Lehrer 1996)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Hu & Mathas 2010](https://doi.org/10.1016/j.aim.2010.03.002), *Graded cellular bases for the cyclotomic Khovanov–Lauda–Rouquier algebras of type A*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Cline, Parshall & Scott 1988](https://doi.org/10.1515/crll.1988.391.85), *Finite dimensional algebras and highest weight categories.*


### Wedderburn Radical Dimension Counts and Semisimplicity for Cellular Algebras

`PaperLib.Algebra.Cellular.Semisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/Semisimple.lean) · 9 public theorems · 1 definitions · 721 lines

Over an arbitrary field $K$ (not assumed algebraically closed) and a finite partial order $(\Lambda, \le)$, every active simple radical quotient $L(\mu)$ ($\varphi_\mu \neq 0$) of an `Algebra.WeakCellularBasis` on $A$ has endomorphism algebra $K$. Consequently, the semisimple quotient $A / J(A)$ splits over $K$ as a finite product of full matrix algebras over $K$ indexed bijectively by $\Lambda_0 = \{\mu \in \Lambda : \varphi_\mu \neq 0\}$.

**Main declarations**

- `Algebra.WeakCellularBasis.finrank_quotient_jacobson_eq_sum_sq_finrank_simpleQuotient`
- `Algebra.WeakCellularBasis.finrank_jacobson_eq_finrank_sub_sum_sq`
- `Algebra.WeakCellularBasis.cellRadical_eq_bot_iff_isUnit_det_gramMatrix`
- `Algebra.WeakCellularBasis.isSemisimpleRing_tfae`
- `Algebra.WeakCellularBasis.isSemisimpleRing_iff_forall_cellRadical_eq_bot`
- `Algebra.WeakCellularBasis.isSemisimpleRing_iff_forall_isUnit_det_gramMatrix`
- `Algebra.WeakCellularBasis.isSemisimpleRing_matrix`
- `Algebra.WeakCellularBasis.finrank_jacobson_trivSqZeroCharTwo`
- `Algebra.WeakCellularBasis.not_isSemisimpleRing_trivSqZeroCharTwo`

**Literature-linked results**

- *theorem, close match* — Proves the Wedderburn sum-of-squares dimension formula for A/J(A), Jacobson radical dimension count, equivalence of zero cell radicals with unit Gram determinants, and the semisimplicity TFAE theorem for weak cellular bases. (7 declarations; Graham & Lehrer 1996; Goodman 2009; Mathas 1999)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Goodman 2009](https://doi.org/10.1016/j.jalgebra.2008.05.017), *Cellularity of cyclotomic Birman–Wenzl–Murakami algebras*


### Cellular Base Change, Simple Module Classification, and Semisimplicity

`PaperLib.Algebra.Cellular.SimpleClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/SimpleClassification.lean) · 46 public theorems · 7 definitions · 975 lines

Scalar extension of cellular bases and cell modules along commutative algebra homomorphisms, faithful center intersection, Graham--Lehrer absolute simplicity (`Module.IsSchurSplit`) without algebraic closure, the Graham--Lehrer classification of simple modules over an arbitrary field for finite cell posets, and the four-way Graham--Lehrer semisimplicity criterion on top of `TauCeti.CellularBasis`.

**Main declarations**

- `TauCeti.CellularBasis.baseChange`, `TauCeti.CellularBasis.cellRep_baseChange_tmul`, `TauCeti.CellularBasis.gramMatrix_baseChange`, `TauCeti.CellularBasis.cellModuleBaseChangeEquiv`, `TauCeti.CellularBasis.includeRight_injective_of_algebraMap_injective`, `TauCeti.CellularBasis.tmul_one_mem_center_iff`: scalar extension and center intersection.
- `TauCeti.CellularBasis.SimpleQuotient`, `TauCeti.CellularBasis.isSchurSplit_quotient_cellRadical`, `TauCeti.CellularBasis.isSchurSplit_quotient_cellRadical_iff`: canonical radical quotients and Graham--Lehrer absolute simplicity.
- `TauCeti.CellularBasis.nonempty_quotient_cellRadical_linearEquiv_iff`, `TauCeti.CellularBasis.existsUnique_cellForm_ne_zero_and_nonempty_linearEquiv_of_isSimpleModule`, `TauCeti.CellularBasis.isSchurSplit_of_finite`, `TauCeti.CellularBasis.simpleModuleIsoClassEquiv`, `TauCeti.CellularBasis.natCard_simpleModuleIsoClass_eq`: Graham--Lehrer simple-module classification, algebra Schur splitting, and bijection with `Ring.SimpleModuleIsoClass`.
- `TauCeti.CellularBasis.finrank_eq_sum_sq_finrank_quotient_cellRadical_of_isSemisimpleRing`, `TauCeti.CellularBasis.isSemisimpleRing_tfae`, `TauCeti.CellularBasis.cellRadical_eq_bot_of_isSemisimpleRing`, `TauCeti.CellularBasis.cellForm_ne_zero_of_isSemisimpleRing`, `TauCeti.CellularBasis.isSimpleModule_cellModule_of_isSemisimpleRing`, `TauCeti.CellularBasis.isSchurSplit_cellModule_of_isSemisimpleRing`, `TauCeti.CellularBasis.nonempty_cellModule_linearEquiv_iff_of_isSemisimpleRing`, `TauCeti.CellularBasis.existsUnique_nonempty_cellModule_linearEquiv_of_isSemisimpleRing`: Graham--Lehrer semisimplicity criterion and separating benchmarks.

**Literature-linked results**

- *theorem, close match* — Proves Gram-matrix compatibility under base change, absolute simplicity of active quotients, the Graham-Lehrer simple-module classification and cardinality formula, and semisimplicity criteria. (7 declarations; Graham & Lehrer 1996; Mathas 1999; Mazorchuk & Stroppel 2008)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Mazorchuk & Stroppel 2008](https://doi.org/10.1016/j.aim.2008.06.019), *Categorification of (induced) cell modules and the rough structure of generalised Verma modules*


### Simple Modules and Absolute Irreducibility for Weakened Cellular Algebras

`PaperLib.Algebra.Cellular.SimpleModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/SimpleModule.lean) · 9 public theorems · 1 definitions · 399 lines

Over an arbitrary field $K$ and partially ordered cell set $(\Lambda, \le)$, the simple left modules of an associative $K$-algebra $A$ admitting an `Algebra.WeakCellularBasis` are classified completely and irredundantly by the active cell locus $\Lambda_0 = \{\mu \in \Lambda : \varphi_\mu \neq 0\}$, and every simple module is absolutely irreducible over $K$.

**Main declarations**

- `Algebra.WeakCellularBasis.cellRadical_eq_bot_of_isMax`
- `Algebra.WeakCellularBasis.endAlgEquivSelf`, `Algebra.WeakCellularBasis.endAlgEquivSelf_symm_apply`, `Algebra.WeakCellularBasis.finrank_end_simpleQuotient_eq_one`
- `Algebra.WeakCellularBasis.exists_linearEquiv_simpleQuotient`
- `Algebra.WeakCellularBasis.smul_eq_zero_of_not_le`, `Algebra.WeakCellularBasis.smul_simpleQuotient_eq_zero_of_not_le`, `Algebra.WeakCellularBasis.exists_basis_smul_simpleQuotient_ne_zero`
- `Algebra.WeakCellularBasis.eq_of_nonempty_linearEquiv_simpleQuotient`
- `Algebra.WeakCellularBasis.existsUnique_linearEquiv_simpleQuotient`

**Literature-linked results**

- *theorem, close match* — Proves vanishing of maximal-cell radicals, endomorphism dimension 1 (absolute irreducibility), annihilation by non-dominating cells, and existence and uniqueness of the active cell parameterizing each simple left module. (6 declarations; Graham & Lehrer 1996; Goodman 2009)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Goodman 2009](https://doi.org/10.1016/j.jalgebra.2008.05.017), *Cellularity of cyclotomic Birman–Wenzl–Murakami algebras*


### Existential Cellularity and Cellularly Stratified Algebras

`PaperLib.Algebra.Cellular.Stratified` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/Stratified.lean) · 43 public theorems · 15 definitions · 1,324 lines

Existential cellularity predicates `CellularAlgebra.IsCellularAlgebra` and `CellularAlgebra.IsCellularWith`, cellular-basis transport and reindexing infrastructure, and König--Xi / Hartmann--Henke--Koenig--Paget cellularly stratified algebras (`CellularAlgebra.CellularStratification`, `CellularAlgebra.IsCellularlyStratified`) with iterated cellular inflation and single-stratum, matrix-product, and two-strand Brauer benchmark instantiations.

**Main declarations**

- `TauCeti.CellularBasis.pruneEmpty`, `TauCeti.CellularBasis.reindex`, `TauCeti.CellularBasis.mapAlgEquiv`, `TauCeti.CellularBasis.ofSubsingleton`: empty-cell pruning, strict-order-preserving reindexing, algebra-equivalence transport, and subsingleton cellular bases.
- `CellularAlgebra.IsCellularAlgebra`, `CellularAlgebra.IsCellularWith`, `AlgEquiv.isCellularAlgebra_iff`: existential cellularity predicates in Lean with standard axioms and invariance under `R`-algebra equivalences.
- `CellularAlgebra.CellularStratification`, `CellularAlgebra.CellularStratification.lowerStratumSpan`, `CellularAlgebra.CellularStratification.stratumSpanLe`, `CellularAlgebra.CellularStratification.stratumSpanLe_eq_lowerStratumSpan_sup_ideal`, `CellularAlgebra.CellularStratification.toCellularBasis`, `CellularAlgebra.IsCellularlyStratified`: cellular stratifications, `*`-stable two-sided stratification ideals and idempotent generation, and König--Xi iterated cellular inflation.
- `TauCeti.CellularBasis.toCellularStratification`, `CellularAlgebra.CellularStratification.piMatrix`, `TauCeti.BrauerAlgebra.cellularStratificationTwo`: single-stratum, finite matrix-product, and non-split two-strand Brauer instantiations of `CellularStratification`.

**Literature-linked results**

- *theorem, close match* — Proves two-sided ideal filtration properties of cellular stratifications and deduces cellularity of every cellularly stratified algebra by iterated inflation. (7 declarations; Hartmann, Henke, Koenig & Paget 2010; König & Xi 1999; Koenig & Xi 2012)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Hartmann, Henke, Koenig & Paget 2010](https://doi.org/10.1007/s00208-009-0458-x), *Cohomological stratification of diagram algebras*; [König & Xi 1999](https://doi.org/10.1112/s0024610799008212), *Cellular Algebras: Inflations and Morita Equivalences*; [Koenig & Xi 2012](https://doi.org/10.1016/j.aim.2011.08.010), *Affine cellular algebras*


### Weakened Cellular Bases, Bilinear Scalars, and Symmetrization

`PaperLib.Algebra.Cellular.WeakBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/WeakBasis.lean) · 51 public theorems · 9 definitions · 828 lines

Goodman (*Cellularity of cyclotomic Birman–Wenzl–Murakami algebras*, J. Algebra 321 (2009)) observed that Graham and Lehrer's anti-involution axiom $(C_{s,t}^\mu)^* = C_{t,s}^\mu$ may be weakened to the congruence $i(C_{s,t}^\mu) \equiv C_{t,s}^\mu \pmod{A(< \mu)}$ provided $i$ is an involutive $R$-algebra anti-automorphism ($i^2 = \mathrm{id}_A$). Every strict Graham–Lehrer `TauCeti.CellularBasis` defines an `Algebra.WeakCellularBasis`, and whenever $2 \in R^\times$ over a well-founded partial order $\Lambda$, symmetrizing via $C'_{s,t}{}^\mu = 2^{-1}(C_{s,t}^\mu + i(C_{t,s}^\mu))$ recovers a strict `TauCeti.CellularBasis` sharing the same open cell ideals, cell representations, and Gram matrices.

**Main declarations**

- `Algebra.WeakCellularBasis`, `Algebra.WeakCellularBasis.ext`
- `Algebra.WeakCellularBasis.lowerSpan`, `Algebra.WeakCellularBasis.upperSpan`
- `Algebra.WeakCellularBasis.mul_mem_lowerSpan`, `Algebra.WeakCellularBasis.mem_lowerSpan_mul`, `Algebra.WeakCellularBasis.unop_antiInvolution_mem_lowerSpan`
- `Algebra.WeakCellularBasis.mul_mem_upperSpan`, `Algebra.WeakCellularBasis.mem_upperSpan_mul`, `Algebra.WeakCellularBasis.unop_antiInvolution_mem_upperSpan`
- `Algebra.WeakCellularBasis.cellRep`, `Algebra.WeakCellularBasis.gramMatrix`, `Algebra.WeakCellularBasis.isSymm_gramMatrix`, `Algebra.WeakCellularBasis.cellRep_transpose_mul_gramMatrix`, `Algebra.WeakCellularBasis.det_gramMatrix_reindex_self`
- `Algebra.WeakCellularBasis.bilinearScalar`, `Algebra.WeakCellularBasis.basis_mul_mul_basis_sub_mem`
- `Algebra.WeakCellularBasis.ofCellularBasis`, `Algebra.WeakCellularBasis.toCellularBasis`

**Literature-linked results**

- *theorem, close match* — Proves two-sided ideal closure of weak cell spans, symmetry of the cell Gram matrix, the bilinear scalar product identity modulo lower cells, and equivalence with strict cellular bases via symmetrization. (8 declarations; Goodman 2009; Graham & Lehrer 1996)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Goodman 2009](https://doi.org/10.1016/j.jalgebra.2008.05.017), *Cellularity of cyclotomic Birman–Wenzl–Murakami algebras*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*


### Cell Modules, Tensor Layer Spans, Radical Ranks, and Characteristic-Two Examples

`PaperLib.Algebra.Cellular.WeakCellModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Cellular/WeakCellModule.lean) · 31 public theorems · 21 definitions · 721 lines

For an `Algebra.WeakCellularBasis` of an associative $R$-algebra $A$ over a preorder $\Lambda$, each cell $\mu \in \Lambda$ carries a free left cell module $W(\mu)$, an opposite right cell module $i(W(\mu))$, a symmetric contravariant bilinear form $\varphi_\mu$, and an $A$-invariant cell radical $\mathrm{rad}(\varphi_\mu) \subseteq W(\mu)$.

**Main declarations**

- `Algebra.WeakCellularBasis.CellModule`, `Algebra.WeakCellularBasis.cellModuleEquiv`, `Algebra.WeakCellularBasis.cellBasis`
- `Algebra.WeakCellularBasis.OpCellModule`, `Algebra.WeakCellularBasis.opCellModuleEquiv`, `Algebra.WeakCellularBasis.opCellBasis`
- `Algebra.WeakCellularBasis.cellLayerSpan`, `Algebra.WeakCellularBasis.cellLayerBasis`, `Algebra.WeakCellularBasis.cellLayerEquivTensor`
- `Algebra.WeakCellularBasis.cellForm`, `Algebra.WeakCellularBasis.isSymm_cellForm`, `Algebra.WeakCellularBasis.cellForm_smul`, `Algebra.WeakCellularBasis.basis_smul`
- `Algebra.WeakCellularBasis.cellRadical`, `Algebra.WeakCellularBasis.SimpleQuotient`, `Algebra.WeakCellularBasis.simpleQuotientEquivRestrictScalars`
- `Algebra.WeakCellularBasis.isCoatom_cellRadical`, `Algebra.WeakCellularBasis.isSimpleModule_simpleQuotient_iff`, `Algebra.WeakCellularBasis.cellRadical_eq_jacobson`, `Algebra.WeakCellularBasis.finrank_cellRadical_add_finrank_simpleQuotient`, `Algebra.WeakCellularBasis.finrank_simpleQuotient_eq_rank_gramMatrix`
- `Algebra.WeakCellularBasis.trivSqZeroCharTwo`, `Algebra.WeakCellularBasis.trivSqZeroCharTwo_antiInvolution_ne`, `Algebra.WeakCellularBasis.trivSqZeroCharTwo_gramMatrix`

**Literature-linked results**

- *theorem, close match* — Proves symmetry of the cell form, maximality of proper cell radicals, simplicity of active quotients, the Gram-matrix rank formula dim L(mu) = rank(G_mu), and a characteristic-2 strictly weak example. (8 declarations; Goodman 2009; Graham & Lehrer 1996)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Goodman 2009](https://doi.org/10.1016/j.jalgebra.2008.05.017), *Cellularity of cyclotomic Birman–Wenzl–Murakami algebras*; [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; [Mazorchuk & Stroppel 2008](https://doi.org/10.1016/j.aim.2008.06.019), *Categorification of (induced) cell modules and the rough structure of generalised Verma modules*


