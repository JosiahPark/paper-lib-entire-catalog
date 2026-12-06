# Noncomm Symmetric Function

Area `PaperLib.Combinatorics.NoncommSymmetricFunction` of DeepMind's PaperLib: 21 modules, 1,004 public theorems, 264 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 93 | Noncommutative Symmetric Functions (`NSym`): Basic Definitions and Forgetful Homomorphism |
| `DescentSet` | 22 | Descent Sets and Block Decompositions of Composition Coarsenings |
| `Duality` | 48 | Duality Between `NSym` and `QSym` and the Dual Immaculate Basis |
| `Eulerian` | 77 | The Eulerian Flag Algebra and Peak Quasisymmetric Duality |
| `HopfAlgebra` | 72 | Hopf Algebra Structures on `NSym` and `QSymSeries`, Duality, and Skewing Action |
| `Immaculate` | 45 | Immaculate Noncommutative Symmetric Functions and Skew Immaculate Functions |
| `ImmaculateTableau` | 39 | Semistandard Immaculate Tableaux, Immaculate Kostka Numbers, and Right Pieri Rule |
| `PowerSum` | 31 | Power-Sum Generators of the First Kind ($\Psi_\alpha$) and Forgetful Map to `SymmetricFunction` |
| `PowerSumBasis` | 37 | Power-Sum Basis ($\Psi_\alpha$), Free Presentation, and Triangular Generators in `NSym` |
| `QSymAlgebra` | 91 | The Algebra of Quasisymmetric Functions (`QSymAlgebra`) and Power Series Realization |
| `QSymAntipode` | 15 | Ribbon Conjugation and Explicit Antipode Formulas on `QSymAlgebra` |
| `QSymBialgebra` | 15 | Deconcatenation Coalgebra and Commutative Bialgebra Structure on `QSymAlgebra` |
| `QSymDendriform` | 61 | Dendriform Operations and Restricted Products on `QSymAlgebra` |
| `QSymFundamental` | 13 | Fundamental Quasisymmetric Functions, $P$-Partition Realization, and Shuffle Multiplication |
| `QSymHopf` | 16 | Connected Weight Filtration, Fundamental Coproduct, and `HopfAlgebra` Structure on `QSymAlgebra` |
| `QuasiPowerSum` | 56 | Quasisymmetric Power-Sum Bases and Symmetric Power-Sum Refinement |
| `QuasiSchur` | 58 | Composition Tableaux and Quasisymmetric Schur Functions |
| `QuasisymmetricSeries` | 61 | Power-Series Realization of Quasisymmetric Functions and the Fundamental Basis |
| `Ribbon` | 43 | Ribbon Schur Basis, Sequence Coarsening, and Allowable Flat Coarsenings in `NSym` |
| `RunTheorem` | 63 | Gessel's Run Theorem and Exponential Specialization in `NSym` |
| `SymEmbedding` | 48 | Symmetric Function Embedding in `QSym` and Newton–Hall Power-Sum Expansions |

### Noncommutative Symmetric Functions (`NSym`): Basic Definitions and Forgetful Homomorphism

`PaperLib.Combinatorics.NoncommSymmetricFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/Basic.lean) · 93 public theorems · 14 definitions · 715 lines

Flags: 2 formalization caveats

Foundational ring of noncommutative symmetric functions `NSym R` over any semiring $R$, modeled canonically as `MonoidAlgebra R (FreeMonoid ℕ+)`.

**Main declarations**

- `NSym`: the ring of noncommutative symmetric functions `MonoidAlgebra R (FreeMonoid ℕ+)`.
- Strong compositions and flattening: `NSym.compWeight`, `NSym.compsOfWeight`, `NSym.mem_compsOfWeight_iff`, `NSym.compsOfWeight_zero`, `NSym.compsOfWeight_succ`, `NSym.card_compsOfWeight`, `NSym.flattenIntList`, `NSym.flattenIntSeq`, `NSym.compWeight_flattenIntList`, `NSym.compWeight_flattenIntSeq`.
- Complete homogeneous basis and generators: `NSym.HBasis`, `NSym.HBasis_nil`, `NSym.HBasis_mul`, `NSym.HBasis_prod`, `NSym.coeffH`, `NSym.coeffH_HBasis`, `NSym.ext_coeffH`, `NSym.eq_sum_coeffH_smul_HBasis`, `NSym.basisH`, `NSym.HGen`, `NSym.HList`, `NSym.HSeq`, `NSym.HList_eq_HBasis_flattenIntList`, `NSym.HSeq_eq_HBasis_flattenIntSeq`, `NSym.coeffH_HSeq`.
- Universal property, base change, and forgetful homomorphism: `NSym.map`, `NSym.lift`, `NSym.forgetToMvPoly`, `NSym.forgetToMvPoly_HBasis`, `NSym.forgetToMvPoly_HGen`, `NSym.forgetToMvPoly_HSeq`, `NSym.forgetToMvPoly_isSymmetric`, `NSym.map_forgetToMvPoly`.
- Non-degeneracy witnesses: `NSym.HBasis_one_two_ne_two_one`, `NSym.not_commute_HGen_one_two`, `NSym.forgetToMvPoly_HBasis_one_two_eq_two_one`, `NSym.not_injective_forgetToMvPoly`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*


### Descent Sets and Block Decompositions of Composition Coarsenings

`PaperLib.Combinatorics.NoncommSymmetricFunction.DescentSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/DescentSet.lean) · 22 public theorems · 7 definitions · 626 lines

Descent sets of strong compositions $\alpha \in \mathrm{List}\,\mathbb{N}_+$, the descent-set characterization of the coarsening partial order `NSym.Coarsens`, explicit block-decomposition equivalences `NSym.coarsenBlocksEquiv`, and the Ballantine–Daugherty–Hicks–Mason–Niese (BDHMN) block-length and last-part products `NSym.coarsenBlockLengthsProd` and `NSym.coarsenLastPartsProd`.

**Main declarations**

- **Descent sets**: `NSym.descentSet`, `NSym.descentSet_def`, `NSym.descentSet_nil`, `NSym.descentSet_singleton`, `NSym.mem_descentSet_iff`, `NSym.lt_compWeight_of_mem_descentSet`, `NSym.pos_of_mem_descentSet`, `NSym.descentSet_replicate_one`, `NSym.descentSet_two_cons_replicate_one`.
- **Coarsening via descents**: `NSym.coarsens_iff_descentSet`, `NSym.instDecidableCoarsens`, `NSym.coarsens_replicate_one`, `NSym.coarsens_two_cons_replicate_one_iff`.
- **Coarsening blocks and BDHMN products**: `NSym.coarsenBlocksEquiv`, `NSym.coarsenBlocksEquiv_apply`, `NSym.coarsenBlockLengthsProd`, `NSym.coarsenBlockLengthsProd_eq_zero_of_not_coarsens`, `NSym.coarsenBlockLengthsProd_pos_of_coarsens`, `NSym.coarsenBlockLengthsProd_self`, `NSym.coarsenBlockLengthsProd_of_flatten`, `NSym.coarsenLastPartsProd`, `NSym.coarsenLastPartsProd_eq_zero_of_not_coarsens`, `NSym.coarsenLastPartsProd_pos_of_coarsens`, `NSym.coarsenLastPartsProd_self`, `NSym.coarsenLastPartsProd_of_flatten`, `NSym.coarsenLastPartsProd_replicate_one`, `NSym.coarsenLastPartsProd_two_cons_replicate_one`.

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Solomon 1976](https://doi.org/10.1016/0021-8693(76)90182-4), *A Mackey formula in the group ring of a Coxeter group*


### Duality Between `NSym` and `QSym` and the Dual Immaculate Basis

`PaperLib.Combinatorics.NoncommSymmetricFunction.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/Duality.lean) · 48 public theorems · 10 definitions · 658 lines

This module develops the graded dual quasisymmetric space `QSym R` over any semiring $R$, its canonical bilinear pairing $\langle \cdot, \cdot \rangle : \mathrm{NSym}(R) \times \mathrm{QSym}(R) \to R$ dualizing the complete homogeneous basis $\{H_\alpha\}$ and the monomial basis $\{M_\alpha\}$, the general coordinate-extraction principle for dual families, and the explicit construction of the dual immaculate basis $\{\mathfrak{S}^*_\alpha\}$ over every commutative ring $R$ by inverting the lexicographically unitriangular immaculate transition matrix on each finite weight block `NSym.compsOfWeight n`.

**Main declarations**

- **Quasisymmetric dual space `QSym R` and monomial basis**: `NSym.QSym`, `NSym.monomialQSym`, `NSym.monomialQSym_def`, `NSym.monomialQSym_injective`, `NSym.monomialQSym_inj`, `NSym.monomialQSym_ne_zero`, `NSym.coeffM`, `NSym.coeffM_def`, `NSym.coeffM_monomialQSym`, `NSym.ext_coeffM`, `NSym.basisM`, `NSym.basisM_apply`, `NSym.basisM_repr_apply`, `NSym.eq_sum_coeffM_smul_monomialQSym`, `NSym.linearIndependent_monomialQSym`, `NSym.span_monomialQSym`.
- **Canonical pairing $\langle \cdot, \cdot \rangle : \mathrm{NSym}(R) \times \mathrm{QSym}(R) \to R$**: `NSym.nsymQSymPairing`, `NSym.nsymQSymPairing_def`, `NSym.nsymQSymPairing_HBasis_monomialQSym`, `NSym.nsymQSymPairing_apply_monomialQSym`, `NSym.nsymQSymPairing_HBasis_apply`, `NSym.ext_pairing_left`, `NSym.ext_pairing_right`.
- **Dual families and coordinate extraction**: `NSym.IsDualQSymFamily`, `NSym.isDualQSymFamily_iff`, `NSym.isDualQSymFamily_HBasis_monomialQSym`, `NSym.linearIndependent_left_of_isDualQSymFamily`, `NSym.linearIndependent_right_of_isDualQSymFamily`, `NSym.coeff_in_dualFamily_eq_pairing`, `NSym.coeff_in_dualFamily_eq_coeffH`.
- **Immaculate transition matrix, dual immaculate basis $\mathfrak{S}^*_\alpha$, and canonical monomial expansion**: `NSym.immaculateTransitionMatrix`, `NSym.immaculateTransitionMatrix_apply`, `NSym.isUpperTriangular_immaculateTransitionMatrix`, `NSym.det_immaculateTransitionMatrix`, `NSym.dualImmaculate`, `NSym.dualImmaculate_def`, `NSym.coeffM_dualImmaculate_eq_zero_of_weight_ne`, `NSym.nsymQSymPairing_immaculateComp_dualImmaculate`, `NSym.isDualQSymFamily_immaculateComp_dualImmaculate`, `NSym.monomialQSym_eq_sum_compsOfWeight_dualImmaculate`, `NSym.immaculateComp_eq_sum_compsOfWeight_HBasis`, `NSym.HBasis_eq_sum_compsOfWeight_immaculateComp`, `NSym.linearIndependent_immaculateComp`, `NSym.span_immaculateComp`, `NSym.basisImmaculate`, `NSym.linearIndependent_dualImmaculate`, `NSym.span_dualImmaculate`, `NSym.basisDualImmaculate`.
- **Concrete `[Nontrivial]` witnesses**: `NSym.immaculateComp_one_one`, `NSym.immaculateComp_two`, `NSym.monomialQSym_one_one_eq`, `NSym.monomialQSym_two_eq`, `NSym.dualImmaculate_one_one_eq`, `NSym.dualImmaculate_two_eq`, `NSym.dualImmaculate_two_ne_monomialQSym_two`, `NSym.not_isDualQSymFamily_immaculateComp_monomialQSym`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Berg, Bergeron, Saliola et al. 2013](https://doi.org/10.4153/cjm-2013-013-0), *A Lift of the Schur and Hall–Littlewood Bases to Non-commutative Symmetric Functions*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*


### The Eulerian Flag Algebra and Peak Quasisymmetric Duality

`PaperLib.Combinatorics.NoncommSymmetricFunction.Eulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/Eulerian.lean) · 77 public theorems · 30 definitions · 1,366 lines

Billera–Liu's Eulerian flag algebra `EulerianAlg R = NSym R / ⟨χ₂, χ₄, …⟩` over any commutative ring $R$, associative and commutative universal properties, the odd-generator presentation and vanishing of all positive Euler forms when $2 \in R^\times$, Gessel's fundamental basis, and graded duality with Stembridge's peak submodule `peakSubmodule R n`.

**Main declarations**

- **Euler forms**: `length_le_of_coarsens`, `compWeight_eq_of_coarsens`, `RBasis_eq_neg_one_pow_smul_sum_coarsenings`, `ncEulerForm`, `ncEulerForm_two`, `ncEulerForm_three`.
- **Eulerian algebra**: `EulerianRel`, `EulerianAlg`, `mkEulerianAlgHom`, `liftEulerianAlgHom`, `eulerianGen`, `eulerianFlagF`, `eulerianFlagH`, `sum_antidiagonal_odd_eq_zero_of_comm`, `liftEulerianComm`.
- **Odd-generator presentation**: `sum_antidiagonal_eq_zero_of_even_of_isUnit_two`, `mkEulerianAlgHom_ncEulerForm_eq_zero`, `eulerianGen_mem_adjoin_odd`, `adjoin_eulerianGen_odd_eq_top`, `eulerianOddFreeEquiv`.
- **Fundamental basis & peak duality**: `weightSubmodule`, `weightProj`, `qsymWeightSubmodule`, `fundamentalQSym`, `basisFundamental`, `nsymWeightDualEquiv`, `IsOddComp`, `oddCompsOfWeight`, `card_oddCompsOfWeight_pos`, `eulerianWeightSubmodule`, `eulerianOddCoord`, `eulerianWeightBasis`, `peakSubmodule`, `eulerianPeakPairing`, `oddPeakQSym`, `peakBasis`, `eulerianPeakDualEquiv`.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Billera & Liu 2000](https://doi.org/10.1023/a:1008703300280), *Noncommutative Enumeration in Graded Posets*; [Stembridge 1997](https://doi.org/10.1090/s0002-9947-97-01804-7), *Enriched P-Partitions*; [Petersen 2006](https://doi.org/10.1016/j.aim.2006.05.016), *Enriched P-partitions and peak algebras*


### Hopf Algebra Structures on `NSym` and `QSymSeries`, Duality, and Skewing Action

`PaperLib.Combinatorics.NoncommSymmetricFunction.HopfAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/HopfAlgebra.lean) · 72 public theorems · 15 definitions · 1,438 lines

This module equips `NSym R` and `NSym.QSymSeries R` with dual graded bialgebra structures over any commutative semiring $R$ and graded Hopf algebra structures over any commutative ring $R$, establishes the pairing `NSym.nsymQSymSeriesPairing` dualizing $\{H_\alpha\}$ to $\{M_\alpha\}$ and $\{R_\alpha\}$ to $\{F_\alpha\}$, proves Takeuchi's antipode formulas on $\{M_\alpha\}$ and $\{H_\beta\}$, and constructs the skewing action `NSym.perpSeriesOp` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`comulNSym`, `comulNSym_def`, `comulNSym_HBasis_singleton`, `comulNSym_HGen_nat`, `comulNSym_HGen`, `comulNSym_HBasis`, `comulNSym_RBasis`, `counitNSym`, `counitNSym_def`, `counitNSym_HBasis`, `counitNSym_HGen`, `counitNSym_one`, `counitNSym_RBasis`, `comul_NSym_def`, `comul_NSym_apply`, `counit_NSym_def`, `counit_NSym_apply`, `antipodeNSym`, `antipodeNSym_def`, `antipodeNSym_RBasis`, `antipodeNSym_one`, `antipodeNSym_mul`, `antipode_NSym_def`, `antipode_NSym_apply`, `antipode_NSym_RBasis`, `antipode_NSym_HGen_eq_sum`, `canonMonomial`, `canonMonomial_def`, `parikhComp_canonMonomial`, `nsymQSymSeriesPairing`, `nsymQSymSeriesPairing_def`, `nsymQSymSeriesPairing_apply`, `coeff_eq_nsymQSymSeriesPairing_HBasis`, `nsymQSymSeriesPairing_HBasis_apply`, `nsymQSymSeriesPairing_HBasis_qsymMonomial`, `nsymQSymSeriesPairing_apply_qsymMonomial`, `nsymQSymSeriesPairing_HBasis_fundamentalQSymSeries`, `nsymQSymSeriesPairing_RBasis_fundamentalQSymSeries`, `ext_pairing_series_left`, `ext_pairing_series_right` …

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*


### Immaculate Noncommutative Symmetric Functions and Skew Immaculate Functions

`PaperLib.Combinatorics.NoncommSymmetricFunction.Immaculate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/Immaculate.lean) · 45 public theorems · 10 definitions · 925 lines

This module develops the noncommutative Bernstein creation operators, the immaculate functions $\mathfrak{S}_\mu \in \mathrm{NSym}(R)$ (introduced by Berg–Bergeron–Saliola–Serrano–Zabrocki), their noncommutative Jacobi–Trudi determinantal theorem, lexicographic unitriangularity in the complete homogeneous basis, and skew immaculate functions $\mathfrak{S}_{\mu/\nu}$ together with their column-straightening identities and forgetful projection to classical skew Schur polynomials.

**Main declarations**

- **Perp operators $F_{1^i}^\perp$**: `NSym.perpElem`, `NSym.perpElem_zero`, `NSym.perpElem_one`, `NSym.perpElem_HGen_mul`, `NSym.perpElem_HBasis`, `NSym.perpElem_eq_zero_of_maxLength_lt`, `NSym.perpElem_ncDet_shiftCol`.
- **Noncommutative Bernstein creation operators $\mathbb{B}_m$**: `NSym.maxSupportLength`, `NSym.bernsteinOp`, `NSym.bernsteinOp_def`, `NSym.bernsteinOp_apply_eq_sum`, `NSym.bernsteinOp_one`, `NSym.bernsteinOp_ncDet_immaculateMatrix`.
- **Immaculate functions and noncommutative Jacobi–Trudi theorem**: `NSym.immaculateList`, `NSym.immaculate`, `NSym.immaculateComp`, `NSym.immaculateMatrix`, `NSym.immaculate_eq_ncDet_immaculateMatrix`, `NSym.immaculateComp_eq_ncDet`, `NSym.coeffH_immaculateComp_eq_zero_of_weight_ne`, `NSym.coeffH_immaculateComp_eq_zero_of_lt_lex`, `NSym.coeffH_immaculateComp_self`.
- **Skew immaculate functions, straightening, and forgetful projection**: `NSym.skewImmaculateMatrix`, `NSym.skewImmaculate`, `NSym.skewImmaculate_zero_right`, `NSym.map_skewImmaculate`, `NSym.skewImmaculate_add_const`, `NSym.skewImmaculate_perm_nu`, `NSym.skewImmaculate_straighten_swap`, `NSym.skewImmaculate_eq_zero_of_step_one`, `NSym.forgetToMvPoly_skewImmaculate_eq_skewSchurPoly`, `NSym.forgetToMvPoly_immaculate_eq_diagramSchurPoly`.
- **Concrete `[Nontrivial]` witnesses**: `NSym.immaculate_two_one`, `NSym.immaculate_fin_two_swap_ne`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Berg, Bergeron, Saliola et al. 2013](https://doi.org/10.4153/cjm-2013-013-0), *A Lift of the Schur and Hall–Littlewood Bases to Non-commutative Symmetric Functions*


### Semistandard Immaculate Tableaux, Immaculate Kostka Numbers, and Right Pieri Rule

`PaperLib.Combinatorics.NoncommSymmetricFunction.ImmaculateTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/ImmaculateTableau.lean) · 39 public theorems · 19 definitions · 980 lines

This module develops semistandard immaculate tableaux, immaculate Kostka numbers $K_{\alpha,\beta}$, the right Pieri rule for immaculate noncommutative symmetric functions, and the monomial expansion of the dual immaculate quasisymmetric basis, following Berg, Bergeron, Saliola, Serrano, and Zabrocki, *A lift of the Schur and Hall–Littlewood bases to non-commutative symmetric functions*, Canadian Journal of Mathematics 66 (2014), 525–565, under standard Lean axioms.

**Main declarations**

- `NSym.immaculateDiagram`, `NSym.mem_immaculateDiagram_iff`, `NSym.card_immaculateDiagram`, `NSym.immaculateDiagram_injective`, `NSym.immaculateDiagram_eq_compDiagram`, `NSym.compOfComposition`: composition diagrams and bridge to `Composition.compDiagram`.
- `NSym.ImmaculateTableau`, `NSym.ofStandardImmaculateTableau`, `NSym.ofStandardImmaculateTableau_injective`, `NSym.topLeft_le_apply`, `NSym.topLeft_lt_of_row_pos`, `NSym.consEquiv`, `NSym.mapTableauStrictMono`: semistandard immaculate tableaux and structural equivalences.
- `NSym.tableauWeight`, `NSym.sum_tableauWeight`, `NSym.HasContent`, `NSym.immaculateKostka`, `NSym.immaculateKostka_eq_zero_of_weight_ne`, `NSym.immaculateKostka_eq_zero_of_lt_lex`, `NSym.immaculateKostka_self`: tableau weights, contents, and immaculate Kostka unitriangularity.
- `NSym.bernsteinOp_mul_HGen`, `NSym.bernsteinOp_mul_HGen_eq_sum`, `NSym.pieriShapes`, `NSym.immaculateComp_mul_HBasis_singleton`, `NSym.immaculateKostka_append_singleton`, `NSym.HBasis_eq_sum_immaculateKostka_immaculateComp`, `NSym.coeffM_dualImmaculate_eq_immaculateKostka`, `NSym.dualImmaculate_eq_sum_immaculateKostka_monomialQSym`: right Pieri rule and dual immaculate monomial expansion.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Berg, Bergeron, Saliola et al. 2013](https://doi.org/10.4153/cjm-2013-013-0), *A Lift of the Schur and Hall–Littlewood Bases to Non-commutative Symmetric Functions*


### Power-Sum Generators of the First Kind ($\Psi_\alpha$) and Forgetful Map to `SymmetricFunction`

`PaperLib.Combinatorics.NoncommSymmetricFunction.PowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/PowerSum.lean) · 31 public theorems · 6 definitions · 557 lines

This module develops the forgetful algebra homomorphism from `NSym R` to `TauCeti.SymmetricFunction R` and the noncommutative power-sum generators of the first kind:

1. **Partition of a composition and forgetful morphism (`NSym.partitionOfComp`, `NSym.forgetToSym`)**: Defining $\chi : \mathrm{NSym}(R) \to \Lambda_R$ sending $H_n \mapsto h_n$ and $H_\alpha \mapsto h_{\mathrm{sort}(\alpha)}$, compatibility `NSym.specialization_forgetToSym` with `NSym.forgetToMvPoly`, surjectivity over commutative rings, and non-injectivity witnesses.
2. **Power-sum generators of the first kind (`NSym.hookComp`, `NSym.PsiGen`, `NSym.PsiBasis`)**: Defining $\Psi_n := \sum_{i = 0}^{n - 1} (-1)^i R_{(1^i, n - i)}$ and $\Psi_\alpha := \Psi_{\alpha_1} \cdots \Psi_{\alpha_r}$, proving the universal commutative-ring telescoping Newton identity $n H_n = \sum_{i = 0}^{n - 1} H_i \Psi_{n - i}$ (`NSym.natCast_mul_HBasis_singleton_eq_sum`), and deducing $\chi(\Psi_n) = p_n$ and $\chi(\Psi_\alpha) = p_{\mathrm{sort}(\alpha)}$ over any commutative ring $R$.

**Main declarations**

- `NSym.partitionOfComp`, `NSym.forgetToSym`, `NSym.forgetToSym_HBasis`, `NSym.specialization_forgetToSym`, `NSym.not_injective_forgetToSym`, `NSym.forgetToSym_surjective`
- `NSym.hookComp`, `NSym.PsiGen`, `NSym.PsiBasis`, `NSym.map_PsiGen`, `NSym.map_PsiBasis`
- `NSym.natCast_mul_HBasis_singleton_eq_sum`, `NSym.PsiGen_eq_natCast_mul_HBasis_sub`, `NSym.forgetToSym_PsiGen`, `NSym.forgetToSym_PsiBasis`, `NSym.forgetToMvPoly_PsiGen`, `NSym.forgetToMvPoly_PsiBasis`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*; [Solomon 1976](https://doi.org/10.1016/0021-8693(76)90182-4), *A Mackey formula in the group ring of a Coxeter group*


### Power-Sum Basis ($\Psi_\alpha$), Free Presentation, and Triangular Generators in `NSym`

`PaperLib.Combinatorics.NoncommSymmetricFunction.PowerSumBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/PowerSumBasis.lean) · 37 public theorems · 12 definitions · 739 lines

Over any commutative $\mathbb{Q}$-algebra $R$, this module constructs the $\Psi$-basis of `NSym R`, proves free noncommutative generation, and characterizes triangular homogeneous generating families:

1. **The $\Psi$-basis and free presentation (`NSym.psiAlgHom`, `NSym.psiAlgEquiv`, `NSym.basisPsi`, `NSym.coeffPsi`, `NSym.freeAlgebraEquivH`, `NSym.freeAlgebraEquivPsi`)**: Constructing the algebra automorphism `NSym R ≃ₐ[R] NSym R` sending $H_n \mapsto \Psi_n$, deriving the $R$-module basis $\{\Psi_\alpha\}_{\alpha \in \mathrm{Comp}}$ with coordinates `NSym.coeffPsi`, and establishing `FreeAlgebra R ℕ+ ≃ₐ[R] NSym R` via $\iota(n) \mapsto \Psi_n$.
2. **Weight homogeneity and triangular homogeneous generators (`NSym.IsHomogeneous`, `NSym.coeffPsi_singleton_eq_stablePsumBasis_repr`, `NSym.triangularGenAlgEquiv`)**: Proving that for any weight-$n$ homogeneous element $f \in \mathrm{NSym}(R)$, $[\Psi_{[n]}](f) = [p_{(n)}](\chi(f))$, and that any sequence $(x_n)_{n \in \mathbb{N}_+}$ of weight-$n$ homogeneous elements with unit $\Psi_{[n]}$-coefficients freely generates `NSym R` (`NSym.freeAlgebra_lift_injective_of_triangularGen`, `NSym.adjoin_range_of_triangularGen`).
3. **Integral sharpness (`NSym.HBasis_two_notMem_adjoin_PsiGen_int`)**: Witnessing $H_{[2]} \notin \mathbb{Z}\langle \Psi_1, \Psi_2, \dots \rangle$.

**Main declarations**

- `NSym.psiAlgHom`, `NSym.psiAlgEquiv`, `NSym.basisPsi`, `NSym.coeffPsi`, `NSym.ext_coeffPsi`, `NSym.eq_sum_coeffPsi_smul_PsiBasis`, `NSym.linearIndependent_PsiBasis`, `NSym.span_PsiBasis`, `NSym.freeAlgebraEquivH`, `NSym.freeAlgebraEquivPsi`
- `NSym.IsHomogeneous`, `NSym.isHomogeneous_HBasis`, `NSym.isHomogeneous_RBasis`, `NSym.isHomogeneous_PsiGen`, `NSym.isHomogeneous_PsiBasis`, `NSym.compWeight_eq_of_coeffPsi_ne_zero`, `NSym.eq_sum_compsOfWeight_coeffPsi_smul_PsiBasis`, `NSym.coeffPsi_singleton_eq_stablePsumBasis_repr`
- `NSym.triangularGenAlgEquiv`, `NSym.freeAlgebra_lift_injective_of_triangularGen`, `NSym.adjoin_range_of_triangularGen`, `NSym.HBasis_two_notMem_adjoin_PsiGen_int`

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*


### The Algebra of Quasisymmetric Functions (`QSymAlgebra`) and Power Series Realization

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymAlgebra.lean) · 91 public theorems · 19 definitions · 1,044 lines

This module equips the quasisymmetric space `NSym.QSym R` with its commutative $R$-algebra structure via a canonical carrier wrapper `NSym.QSymAlgebra R`, its injective $R$-algebra embedding into multivariate formal power series `MvPowerSeries ℕ+ R`, the bridge characterization of `PaperLib.MvPowerSeries.IsQuasisymmetric` via extracted compositions, the canonical $R$-algebra isomorphism onto `PaperLib.MvPowerSeries.quasisymmetricSubalgebra R`, the fundamental basis expansion of monomials, and weight-grading compatibility.

**Main declarations**

- **Carrier & linear bases**: `NSym.QSymAlgebra`, `NSym.toQSymEquiv`, `NSym.ofQSym`, `NSym.monomialQSymAlg`, `NSym.coeffMAlg`, `NSym.basisMAlg`, `NSym.fundamentalQSymAlg`, `NSym.basisFundamentalAlg`, `NSym.qsymAlgWeightSubmodule`, `NSym.nsymQSymAlgPairing`.
- **Exponent extraction & quasisymmetric power series**: `NSym.compOfExponent`, `NSym.stdExponent`, `NSym.monDegree`, `NSym.monDegree_eq_degree`, `NSym.compOfExponent_embDomain`, `NSym.isQuasisymmetric_iff_compOfExponent`, `NSym.isQuasisymmetric_iff_strictMono`, `NSym.qsymToMvPowerSeries`, `NSym.qsymToMvPowerSeries_injective`, `NSym.isQuasisymmetric_qsymToMvPowerSeries`, `NSym.hasBoundedDegree_qsymToMvPowerSeries`, `NSym.mem_range_qsymToMvPowerSeries_iff`.
- **Algebra structure, grading & fundamental expansion**: `NSym.QSymAlgebra.instCommSemiring`, `NSym.QSymAlgebra.instCommRing`, `NSym.QSymAlgebra.instAlgebra`, `NSym.qsymToMvPowerSeriesAlgHom`, `NSym.range_qsymToMvPowerSeriesAlgHom`, `NSym.qsymToMvPowerSeriesEquiv`, `NSym.counitAlgHom`, `NSym.mul_mem_qsymAlgWeightSubmodule`, `NSym.coeffMAlg_monomialQSymAlg_mul`, `NSym.coeffH_RBasis`, `NSym.monomialQSymAlg_eq_sum_coarsenings_fundamentalQSymAlg`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*


### Ribbon Conjugation and Explicit Antipode Formulas on `QSymAlgebra`

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymAntipode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymAntipode.lean) · 15 public theorems · 4 definitions · 702 lines

This module defines the complement composition (`NSym.complementComp`) and ribbon-conjugate involution (`NSym.conjugateComp`) on strong compositions, computes their boundary descent sets, establishes exponent-cons and coarsening-cons lemmas (`NSym.compOfExponent_single_add`, `NSym.compOfExponent_eq_cons_erase`, `NSym.coarsens_add_head`, `NSym.coarsens_sub_head`), and proves Takeuchi's explicit antipode formulas on the monomial basis (`NSym.antipode_monomialQSymAlg`) and Gessel's fundamental basis (`NSym.antipode_fundamentalQSymAlg`), together with involutivity of the antipode (`NSym.antipode_antipode`).

**Main declarations**

- **Complement & ribbon-conjugate compositions**: `NSym.complementComp`, `NSym.conjugateComp`, `NSym.conjugateComp_def`, `NSym.complementComp_nil`, `NSym.conjugateComp_nil`, `NSym.compWeight_complementComp`, `NSym.compWeight_conjugateComp`, `NSym.desPositions_complementComp`, `NSym.desPositions_conjugateComp`, `NSym.conjugateComp_conjugateComp`.
- **Exponent & coarsening splitting helpers**: `NSym.compOfExponent_single_add`, `NSym.compOfExponent_eq_cons_erase`, `NSym.coarsens_add_head`, `NSym.coarsens_sub_head`.
- **Explicit antipode formulas**: `NSym.antipode_monomialQSymAlg`, `NSym.antipode_fundamentalQSymAlg`, `NSym.antipode_antipode`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Deconcatenation Coalgebra and Commutative Bialgebra Structure on `QSymAlgebra`

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymBialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymBialgebra.lean) · 15 public theorems · 6 definitions · 650 lines

This module equips `NSym.QSymAlgebra R` with its deconcatenation coproduct $\Delta$ and constant-term counit $\varepsilon$ over any commutative semiring $R$, together with the monomial tensor coordinate functionals `NSym.coeffMTensor`, coassociativity, left and right counitality, unitality, multiplicativity, and the canonical `CoalgebraStruct`, `Coalgebra`, and `Bialgebra` instances.

**Main declarations**

- **Deconcatenation coproduct & tensor coordinates**: `NSym.qsymComul`, `NSym.qsymComul_def`, `NSym.qsymComul_monomialQSymAlg`, `NSym.qsymComul_one`, `NSym.coeffMTensor`, `NSym.coeffMTensor_def`, `NSym.coeffMTensor_tmul`, `NSym.coeffMTensor_eq_repr`, `NSym.ext_coeffMTensor`, `NSym.coeffMTensor_qsymComul`, `NSym.tensorProduct_repr_qsymComul`.
- **Coalgebra and bialgebra laws**: `NSym.qsymComul_coassoc`, `NSym.rTensor_counitAlgHom_comp_qsymComul`, `NSym.lTensor_counitAlgHom_comp_qsymComul`, `NSym.qsymComul_mul`.
- **Instances & interface lemmas**: `NSym.instCoalgebraStruct`, `NSym.instCoalgebra`, `NSym.instBialgebra`, `NSym.comul_apply`, `NSym.counit_apply`.

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*


### Dendriform Operations and Restricted Products on `QSymAlgebra`

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymDendriform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymDendriform.lean) · 61 public theorems · 15 definitions · 945 lines

Flags: 2 formalization caveats

This module defines the four restricted multiplication operations (`NSym.mvpsPrec`, `NSym.mvpsSuccEq`, `NSym.mvpsBelgthor`, `NSym.mvpsTvimadur`) on multivariate formal power series `MvPowerSeries ℕ+ R` via the minimal and maximal supported variable indices (`NSym.minSupp`, `NSym.maxSupp`), proves Loday's dendriform identities, unital laws, and associativity of the restricted concatenation products, shows that all four operations preserve `PaperLib.MvPowerSeries.IsQuasisymmetric` (and `PaperLib.MvPowerSeries.HasBoundedDegree`), and lifts them to `NSym.QSymAlgebra R` (`NSym.qsymPrec`, `NSym.qsymSuccEq`, `NSym.qsymBelgthor`, `NSym.qsymTvimadur`), constructing the canonical dendriform algebra structure `NSym.qsymDendriformAlgebra` under standard Lean axioms.

**Main declarations**

- **Support extrema & power-series operations**: `NSym.minSupp`, `NSym.maxSupp`, `NSym.mvpsPrec`, `NSym.mvpsSuccEq`, `NSym.mvpsBelgthor`, `NSym.mvpsTvimadur`, dendriform, unital, and associativity laws on `MvPowerSeries ℕ+ R`.
- **QSym closure & dendriform algebra**: `NSym.isQuasisymmetric_mvpsPrec`, `NSym.hasBoundedDegree_mvpsPrec`, `NSym.isQuasisymmetric_mvpsSuccEq`, `NSym.hasBoundedDegree_mvpsSuccEq`, `NSym.isQuasisymmetric_mvpsBelgthor`, `NSym.hasBoundedDegree_mvpsBelgthor`, `NSym.isQuasisymmetric_mvpsTvimadur`, `NSym.hasBoundedDegree_mvpsTvimadur`, `NSym.qsymPrec`, `NSym.qsymSuccEq`, `NSym.qsymBelgthor`, `NSym.qsymTvimadur`, `NSym.isDendriformPair_qsym`, `NSym.qsymDendriformAlgebra`, `NSym.qsymDendriformAlgebra_totalMul`, and unital/associativity laws on `NSym.QSymAlgebra R`.

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*


### Fundamental Quasisymmetric Functions, $P$-Partition Realization, and Shuffle Multiplication

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymFundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymFundamental.lean) · 13 public theorems · 5 definitions · 734 lines

This module develops the descent composition of a labeled finite chain, the boundary-set characterization of composition coarsening (`NSym.coarsens_iff_desPositions`), the chain $P$-partition realization `NSym.gf_plainZ_fin_eq_fundamental` of Gessel's fundamental basis `NSym.fundamentalQSymAlg`, and the shuffle multiplication formula `NSym.fundamentalQSymAlg_mul_eq_sum_shuffles`.

**Main declarations**

- **Descent compositions & coarsening boundaries**: `NSym.ascRunStep`, `NSym.descentCompOfList`, `NSym.descentComp`, `NSym.desPositions`, `NSym.coarsens_iff_desPositions`, `NSym.mem_desPositions_descentComp_iff`.
- **Chain $P$-partition realization & shuffle product**: `NSym.gf_plainZ_fin_eq_fundamental`, `NSym.fundamentalQSymAlg_mul_eq_sum_shuffles`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Stembridge 1997](https://doi.org/10.1090/s0002-9947-97-01804-7), *Enriched P-Partitions*


### Connected Weight Filtration, Fundamental Coproduct, and `HopfAlgebra` Structure on `QSymAlgebra`

`PaperLib.Combinatorics.NoncommSymmetricFunction.QSymHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QSymHopf.lean) · 16 public theorems · 3 definitions · 487 lines

This module develops weight-cut prefix and suffix splitting (`NSym.compTakeWeight`, `NSym.compDropWeight`) on strong compositions, establishes the coproduct formula on Gessel's fundamental basis (`NSym.qsymComul_fundamentalQSymAlg`) and labeled chains (`NSym.qsymComul_fundamentalQSymAlg_descentCompOfList`), constructs the ascending cumulative weight filtration `NSym.qsymAlgFiltration`, proves that it is a connected `ℕ`-filtration on `NSym.QSymAlgebra R` over any commutative ring $R$, equips `NSym.QSymAlgebra R` with its canonical `HopfAlgebra` structure (`NSym.instHopfAlgebra`), and provides a non-cocommutativity witness.

**Main declarations**

- **Weight-cut splitting & fundamental coproduct**: `NSym.compTakeWeight`, `NSym.compDropWeight`, `NSym.compWeight_compTakeWeight`, `NSym.compWeight_compDropWeight`, `NSym.qsymComul_fundamentalQSymAlg`, `NSym.qsymComul_fundamentalQSymAlg_descentCompOfList`.
- **Boundary helper API**: `NSym.pos_lt_of_mem_desPositions`, `NSym.desPositions_append_nonempty`, `NSym.eq_of_compWeight_eq_of_desPositions_eq`.
- **Connected weight filtration & Hopf algebra**: `NSym.qsymAlgFiltration`, `NSym.qsymAlgFiltration_def`, `NSym.mem_qsymAlgFiltration_iff`, `NSym.instIsConnectedFiltrationQSymAlg`, `NSym.instHopfAlgebra`, `NSym.antipode_one`, `NSym.counit_antipode`, `NSym.qsymComul_monomialQSymAlg_one_two_not_comm`.

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Quasisymmetric Power-Sum Bases and Symmetric Power-Sum Refinement

`PaperLib.Combinatorics.NoncommSymmetricFunction.QuasiPowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QuasiPowerSum.lean) · 56 public theorems · 13 definitions · 1,086 lines

Type 1 and Type 2 quasisymmetric power-sum bases $\{\Psi_\alpha\}$ and $\{\Phi_\alpha\}$ of `NSym.QSym R` over any commutative $\mathbb{Q}$-algebra $R$ (Ballantine–Daugherty–Hicks–Mason–Niese), the power-sum refinement theorem for `NSym.symWeightToQSym` / `NSym.symToQSym`, symmetric power-sum coordinate extraction via `NSym.coeffQSymPsi` and `NSym.coeffQSymPhi`, and concrete weight-2 and weight-3 separation witnesses.

**Main declarations**

- **Power-sum transition matrices and bases**: `NSym.coarsenOrderKey`, `NSym.psiTransitionMatrix`, `NSym.phiTransitionMatrix`, `NSym.qsymPsi`, `NSym.basisQSymPsi`, `NSym.coeffQSymPsi`, `NSym.qsymPhi`, `NSym.basisQSymPhi`, `NSym.coeffQSymPhi`.
- **Refinement and coordinate extraction**: `NSym.symWeightToQSym_stableMsymm_eq_sum_qsymPsi`, `NSym.symWeightToQSym_stableMsymm_eq_sum_qsymPhi`, `NSym.symWeightToQSym_stablePsumPart_eq_sum_qsymPsi`, `NSym.symWeightToQSym_stablePsumPart_eq_sum_qsymPhi`, `NSym.coeffQSymPsi_symWeightToQSym`, `NSym.coeffQSymPhi_symWeightToQSym`, `NSym.coeffQSymPsi_symToQSym`, `NSym.coeffQSymPhi_symToQSym`.
- **Weight-2 and weight-3 witnesses**: `NSym.qsymPsi_two`, `NSym.qsymPhi_two`, `NSym.qsymPsi_one_one`, `NSym.qsymPhi_one_one`, `NSym.qsymPsi_two_one`, `NSym.qsymPhi_two_one`, `NSym.qsymPsi_two_one_ne_qsymPhi_two_one`, `NSym.qsymPsi_two_one_add_one_two_eq_qsymPhi`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


### Composition Tableaux and Quasisymmetric Schur Functions

`PaperLib.Combinatorics.NoncommSymmetricFunction.QuasiSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QuasiSchur.lean) · 58 public theorems · 13 definitions · 1,240 lines

Flags: 1 formalization caveat

This module develops composition tableaux, quasisymmetric Kostka numbers, and the quasisymmetric Schur functions introduced by Haglund, Luoto, Mason, and van Willigenburg (*J. Combin. Theory Ser. A* 118 (2011), 463–490) inside the graded dual space `NSym.QSym R` over arbitrary semirings and commutative rings, culminating in upper unitriangularity relative to descending part-sort lexicographic order and the basis `NSym.basisQuasiSchur`.

**Main declarations**

- **Diagram bounds and zero-padded fillings**: `NSym.maxPart`, `NSym.maxPart_def`, `NSym.maxPart_nil`, `NSym.maxPart_cons`, `NSym.mem_le_maxPart`, `NSym.getElem_le_maxPart`, `NSym.CompCell`, `NSym.card_compCell`, `NSym.paddedEntry`, `NSym.paddedEntry_def`, `NSym.paddedEntry_of_lt`, `NSym.paddedEntry_of_length_le`, `NSym.paddedEntry_of_part_le`, `NSym.paddedEntry_of_maxPart_le`, `NSym.paddedEntry_zero_of_not_lt`, `NSym.paddedEntry_ne_zero_iff`, `NSym.paddedEntry_pos_iff`.
- **Composition tableaux and column injectivity**: `NSym.CompTableau`, `NSym.CompTableau.compWeight_eq`, `NSym.CompTableau.col_injective`.
- **Quasisymmetric Kostka numbers and quasi-Schur functions**: `NSym.quasiKostka`, `NSym.quasiKostka_eq_zero_of_compWeight_ne`, `NSym.quasiKostka_nil_nil`, `NSym.quasiSchur`, `NSym.coeffM_quasiSchur`, `NSym.coeffM_quasiSchur_eq_zero_of_weight_ne`, `NSym.quasiSchur_mem_qsymWeightSubmodule`, `NSym.quasiSchur_nil`.
- **Dominance, rigidity, upper unitriangularity, and quasi-Schur basis**: `NSym.sortDescList`, `NSym.CompSortLexGt`, `NSym.compSortKey`, `NSym.CompTableau.sum_take_sortDescList_le`, `NSym.CompTableau.sortDescList_le_lex`, `NSym.CompTableau.eq_of_perm`, `NSym.quasiKostka_self`, `NSym.quasiKostka_eq_zero_of_perm_ne`, `NSym.quasiKostka_eq_zero_of_compSortLexGt`, `NSym.quasiSchurTransitionMatrix`, `NSym.blockTriangular_quasiSchurTransitionMatrix`, `NSym.det_quasiSchurTransitionMatrix`, `NSym.monomialQSym_eq_sum_quasiSchur`, `NSym.linearIndependent_quasiSchur`, `NSym.span_quasiSchur`, `NSym.basisQuasiSchur`.
- **Hook and column evaluations and explicit examples**: `NSym.quasiKostka_replicate_one`, `NSym.quasiSchur_replicate_one`, `NSym.quasiKostka_two_cons_replicate_one`, `NSym.quasiSchur_two_cons_replicate_one`, `NSym.quasiKostka_two_one_one_one_one`, `NSym.quasiSchur_two_one_ne_monomialQSym`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*


### Power-Series Realization of Quasisymmetric Functions and the Fundamental Basis

`PaperLib.Combinatorics.NoncommSymmetricFunction.QuasisymmetricSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/QuasisymmetricSeries.lean) · 61 public theorems · 21 definitions · 1,191 lines

This module constructs the formal power-series realization `NSym.QSymSeries R` of quasisymmetric functions inside `MvPowerSeries ℕ+ R` over any commutative semiring $R$, bridges it via `NSym.qsymEquivSeries` to `NSym.QSym R`, embeds bounded-degree symmetric power series `NSym.symSeriesSubalgebra R` strictly inside `NSym.qsymSeriesSubalgebra R`, and develops Gessel's fundamental basis $\{F_\alpha\}$ together with partial-sum sets, the reversal-complement involution $\omega$, product-topology chain expansions, and Möbius inversion under standard Lean axioms.

**Main declarations**

- `NSym.monomialDeg`, `NSym.parikhComp`, `NSym.parikhComp_eq_iff`, `NSym.parikhComp_eq_iff_exists_orderIso`.
- `NSym.bddPowerSeriesSubalgebra`, `NSym.IsQuasisymmetricSeries`, `NSym.qsymSeriesSubalgebra`, `NSym.QSymSeries`, `NSym.qsymMonomial`, `NSym.hasSum_qsymMonomial`, `NSym.qsymEquivSeries`, `NSym.basisQSymMonomial`, `NSym.symSeriesSubalgebra`, `NSym.completeHomogQSym`, `NSym.hasSum_completeHomogQSym`, `NSym.elemSymmQSym`, `NSym.qsymMonomial_one_two_notMem_symSeriesSubalgebra`.
- `NSym.compPartialSums`, `NSym.compsOfWeightEquivPowerset`, `NSym.compPartialSums_coarsens_iff`, `NSym.compOmega`, `NSym.fundamentalQSymSeries`, `NSym.hasSum_fundamentalQSymSeries`, `NSym.qsymMonomial_eq_sum_fundamentalQSymSeries`, `NSym.basisQSymFundamental`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Ehrenborg 1996](https://doi.org/10.1006/aima.1996.0026), *On Posets and Hopf Algebras*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*


### Ribbon Schur Basis, Sequence Coarsening, and Allowable Flat Coarsenings in `NSym`

`PaperLib.Combinatorics.NoncommSymmetricFunction.Ribbon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/Ribbon.lean) · 43 public theorems · 24 definitions · 916 lines

Flags: 1 formalization caveat

Near-concatenation $\alpha \odot \beta$, sequence/composition coarsening $\Theta(\alpha, S)$, refinement partial order, ribbon Schur basis $\{R_\alpha\}$ of `NSym R` over any commutative ring $R$ (Möbius inversion with $\{H_\alpha\}$, product $R_\alpha R_\beta = R_{\alpha\cdot\beta} + R_{\alpha\odot\beta}$, basis `NSym.basisR`), integer ribbons `NSym.RList`/`NSym.RSeq`, and allowable flat coarsening subsets.

**Main declarations**

- **Coarsening & refinement**: `nearConcat`, `nearConcatInt`, `coarsenList`, `coarsenComp`, `coarsenComp_injective`, `coarsenSeq`, `coarsenSeq_swap_adj`, `Coarsens`, `coarsenings`, `coarsens_refl`, `coarsens_antisymm`, `coarsens_trans`.
- **Ribbon basis**: `RBasis`, `RBasis_eq_sum_coarsenings`, `HBasis_eq_sum_RBasis`, `HBasis_eq_sum_coarsenings_RBasis`, `RBasis_mul`, `linearIndependent_RBasis`, `span_RBasis`, `basisR`, `RBasis_injective`, `RList`, `RSeq`.
- **Allowable flat coarsenings & witnesses**: `IsAllowableFlatCoarsening`, `allowableFlatCoarsenings`, `coarsenToComp`, `existsUnique_allowableFlatCoarsening`, `HSeq_eq_sum_allowableFlatCoarsening_RList`, `RBasis_one_two_eq_HBasis_sub`, `RBasis_one_two_ne_HBasis_one_two`, `RBasis_one_mul_two`, `allowableFlatCoarsening_witness_5_0_3`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Solomon 1976](https://doi.org/10.1016/0021-8693(76)90182-4), *A Mackey formula in the group ring of a Coxeter group*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*


### Gessel's Run Theorem and Exponential Specialization in `NSym`

`PaperLib.Combinatorics.NoncommSymmetricFunction.RunTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/RunTheorem.lean) · 63 public theorems · 13 definitions · 1,466 lines

Maximal non-decreasing runs and run compositions of words and permutations, the ribbon run counts $\beta(L)$, the canonical embedding of `NSym R` into `TauCeti.WordSeries ℕ+ R`, Gessel's Run Theorem for completed noncommutative symmetric functions, and the exponential specialization $\Phi : \mathrm{NSym}(F) \to_F F\llbracket X \rrbracket$ yielding the power-series Run Theorem.

**Main declarations**

- **Runs and run compositions of words**: `NSym.nondecreasingRuns`, `NSym.nondecreasingRuns_eq_iff`, `NSym.nondecreasingRuns_append_of_gt`, `NSym.nondecreasingRuns_append_of_le`, `NSym.runCompositionList`, `NSym.runCompositionList_append`, `NSym.runComposition`, `NSym.compWeight_runComposition`, `NSym.runComposition_mul`.
- **Permutation run compositions and $\beta(L)$**: `NSym.permWord`, `NSym.permRunComp`, `NSym.betaCount`, `NSym.betaCount_pos`, `NSym.sum_coarsenings_betaCount`.
- **Word-series embedding**: `NSym.toWordSeries`, `NSym.coeff_toWordSeries_HBasis`, `NSym.toWordSeries_RBasis`, `NSym.toWordSeries_injective`.
- **Completed series and Gessel's Run Theorem**: `NSym.completedHSeries`, `NSym.coeff_completedHSeries_eq_trunc`, `NSym.completedRSeries`, `NSym.coeff_completedRSeries_eq_trunc`, `NSym.completedHSeries_mul_completedRSeries_eq_one`, `NSym.completedRSeries_mul_completedHSeries_eq_one`.
- **Exponential specialization and Power-Series Run Theorem**: `NSym.expLift`, `NSym.expLift_HBasis`, `NSym.expLift_RBasis`, `NSym.egf_mul_egf_betaCount_eq_one`, `NSym.coeff_invOfUnit_egf_eq_sum_betaCount`.
- **Witnesses**: `NSym.runComposition_witness`, `NSym.exists_betaCount_pos`, `NSym.runTheorem_witness_egf`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Zhuang 2016](https://doi.org/10.1016/j.jcta.2016.04.002), *Counting permutations by runs*


### Symmetric Function Embedding in `QSym` and Newton–Hall Power-Sum Expansions

`PaperLib.Combinatorics.NoncommSymmetricFunction.SymEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NoncommSymmetricFunction/SymEmbedding.lean) · 48 public theorems · 5 definitions · 1,276 lines

This module constructs the canonical $R$-linear embedding of symmetric functions into quasisymmetric functions, `NSym.symToQSym : TauCeti.SymmetricFunction R →ₗ[R] NSym.QSym R`, characterized by invariance of `NSym.coeffM` under permutations of strong compositions, together with composition sorting `NSym.sortComp`, centralizer sizes `NSym.zComp`, Newton's complete/power-sum identity via the involution `TauCeti.SymmetricFunction.omega`, cyclic-rotation counting identities on permutation fibers of strong compositions, and the explicit composition-refinement expansions of `TauCeti.stablePsum` and `TauCeti.stableHallInner R n (TauCeti.stablePsumPartBases R λ) (TauCeti.stableMsymm R μ)`.

**Main declarations**

- **Composition sorting and centralizer size**: `NSym.sortComp`, `NSym.sortComp_parts`, `NSym.sortComp_nil`, `NSym.sortComp_singleton`, `NSym.compWeight_replicate`, `NSym.compWeight_replicate_one`, `NSym.sortComp_replicate_one_parts`, `NSym.sortComp_replicate_one`, `NSym.compWeight_two_cons_replicate_one`, `NSym.sortComp_two_cons_replicate_one_parts`, `NSym.sortComp_two_cons_replicate_one`, `NSym.length_eq_card_parts_sortComp`, `NSym.sortComp_parts_eq_iff_perm`, `NSym.zComp`, `NSym.zComp_def`, `NSym.zComp_pos`, `NSym.zComp_dvd_factorial`, `NSym.zComp_eq_of_perm`, `NSym.zComp_replicate_one`, `NSym.zComp_replicate_two`.
- **Canonical embedding `Sym → QSym`**: `NSym.partitionToComp`, `NSym.partitionToComp_def`, `NSym.sortComp_partitionToComp_parts`, `NSym.compWeight_partitionToComp`, `NSym.partitionToComp_mem_compsOfWeight`, `NSym.symWeightToQSym`, `NSym.symWeightToQSym_stableMsymm`, `NSym.coeffM_symWeightToQSym_stableMsymm`, `NSym.coeffM_symWeightToQSym_eq_zero_of_weight_ne`, `NSym.symWeightToQSym_mem_qsymWeightSubmodule`, `NSym.coeffM_symWeightToQSym_partitionToComp`, `NSym.symWeightToQSym_injective`, `NSym.coeffM_symWeightToQSym_eq_of_perm`, `NSym.mem_range_symWeightToQSym_iff`, `NSym.symToQSym`, `NSym.symToQSym_of`, `NSym.symWeightToQSym_eq_symToQSym_of`, `NSym.symWeightToQSym_mem_range_symToQSym`, `NSym.coeffM_symToQSym_eq_degree`, `NSym.symToQSym_injective`, `NSym.coeffM_symToQSym_eq_of_perm`, `NSym.mem_range_symToQSym_iff`.
- **Newton identity, cyclic rotations, and power-sum Hall pairing**: `NSym.natCast_smul_of_stableHsymm_eq_sum`, `NSym.sum_head_filter_perm`, `NSym.sum_getLast_filter_perm`, `NSym.of_stablePsum_eq_sum_compsOfWeight_stableHsymm_getLast`, `NSym.of_stablePsum_eq_sum_compsOfWeight_stableHsymm`, `NSym.stableHallInner_stablePsumPart_stableMsymm_getLast`, `NSym.stableHallInner_stablePsumPart_stableMsymm`, `NSym.stableHallInner_stablePsumPart_stableMsymm_sortComp`.
- **Non-triviality witnesses**: `NSym.monomialQSym_two_one_notMem_range_symToQSym`, `NSym.symWeightToQSym_stableMsymm_singletonSecondRow_one`, `NSym.monomialQSym_two_one_add_one_two_mem_range_symToQSym`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Hazewinkel 2003](https://doi.org/10.1023/a:1022323609001), *Symmetric Functions, Noncommutative Symmetric Functions, and Quasisymmetric Functions*; [Aguiar, Bergeron & Sottile 2006](https://doi.org/10.1112/s0010437x0500165x), *Combinatorial Hopf algebras and generalized Dehn–Sommerville relations*


