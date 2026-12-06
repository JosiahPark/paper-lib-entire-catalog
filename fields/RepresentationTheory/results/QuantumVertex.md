# Quantum Vertex

Area `PaperLib.RepresentationTheory.QuantumVertex` of DeepMind's PaperLib: 7 modules, 380 public theorems, 169 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BRSTNilpotency` | 10 | Nilpotency of the Quantum BRST Differential |
| `C2Algebra` | 55 | Zhu's $C_2$-Algebra, Poisson Structure, Lisse VOAs, and $C_2$-Filtration |
| `GhostBRST` | 33 | Quantum BRST Complex, Mode Algebra, and Differential |
| `GhostFock` | 60 | Charged Free Fermions ($bc$-Ghost Fock Space) and Ghost Virasoro Algebra |
| `QuantizedEnveloping` | 87 | Hopf Structure, Lusztig Integral Forms, Highest-Weight Modules, and Compact $\mathrm{SU}_q(2)$ |
| `VertexOperatorAlgebras` | 70 | Grading-Restricted Vertex Operator Algebras, Vertex Superalgebras, and Canonical Constructions |
| `YangianKZ` | 65 | Yangian $R$-Matrices, Knizhnik--Zamolodchikov Flatness, and Quantum KZ Compatibility |

### Nilpotency of the Quantum BRST Differential

`PaperLib.RepresentationTheory.QuantumVertex.BRSTNilpotency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/BRSTNilpotency.lean) · 10 public theorems · 4 definitions · 1,194 lines

Establishes the square-zero property $Q^2 = 0$ for the quantum BRST differential `brstDifferential` on `BRSTSpace M d K` attached to a finite-dimensional nilpotent Lie algebra `N`, a smooth loop-algebra representation `M`, and a Lie-algebra character `χ : N →ₗ[K] K` vanishing on `[N, N]`, proved unconditionally under standard Lean axioms:

1. **Pure-ghost cubic nilpotency**: commutation of `dGhGhost ^ 2` with ghost and antighost modes (`comm_dGhGhost_sq_c`, `comm_dGhGhost_sq_b`) via the Jacobi identity and nilpotent adjoint trace vanishing, yielding `dGhGhost_sq_eq_zero` and `dGh_sq_eq_zero`.
2. **Matter-ghost and character-shift anticommutators**: `dMat_sq_add_anticomm_dGh_eq_zero`, `dChi_sq_eq_zero`, `dMat_anticomm_dChi_eq_zero`, and `dGh_anticomm_dChi_eq_zero`.
3. **Total BRST nilpotency**: `brstDifferential_sq_eq_zero` and `brstDifferential_comp_eq_zero`.

**Public declarations** (extracted from source; the module docstring lists none)

`comm_dGhGhost_sq_c`, `comm_dGhGhost_sq_b`, `dGhGhost_sq_eq_zero`, `dGh_sq_eq_zero`, `dMat_sq_add_anticomm_dGh_eq_zero`, `dChi_sq_eq_zero`, `dMat_anticomm_dChi_eq_zero`, `dGh_anticomm_dChi_eq_zero`, `brstDifferential_sq_eq_zero`, `brstDifferential_comp_eq_zero`

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Feigin & Frenkel 1990](https://doi.org/10.1016/0370-2693(90)91310-8), *Quantization of the Drinfeld-Sokolov reduction*; [Kac, Roan & Wakimoto 2003](https://doi.org/10.1007/s00220-003-0926-1), *Quantum Reduction for Affine Superalgebras*


### Zhu's $C_2$-Algebra, Poisson Structure, Lisse VOAs, and $C_2$-Filtration

`PaperLib.RepresentationTheory.QuantumVertex.C2Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/C2Algebra.lean) · 55 public theorems · 14 definitions · 954 lines

Develops Zhu's $C_2$-algebra theory for grading-restricted vertex operator algebras `VertexOperatorAlgebra K V` over fields of characteristic zero, proved unconditionally under standard Lean axioms:

1. **Grading-lift and weight-induction infrastructure**: `weightDecomp`, `weightDecomp_of_mem`, `weightLift`, `weightLift_def`, `weightLift_of_mem`, `weight_induction`, and `weight_induction₂`.
2. **Zhu's $C_2$-algebra $R_V = V / C_2(V)$ and Poisson structure**: stability of $C_2(V)$ under modes $n \le -2$, $T$, $L_0$, $(-1)$-mode associativity and commutativity modulo $C_2(V)$, $0$-mode skew-symmetry and Leibniz law modulo $C_2(V)$, the commutative $K$-algebra `C2Algebra A` with quotient map `c2Mk`, Poisson bracket `c2Bracket`, $L_0$-derivation `c2L0`, associated variety `associatedVariety`, and reduced $C_2$-algebra `reducedC2Algebra`.
3. **Lisse ($C_2$-cofinite) and quasi-lisse VOAs and $C_2$-filtration**: `IsLisse`, `IsQuasiLisse`, Artinian and Krull-dimension-zero theorems, nilpotency of nonzero-weight classes and $[\omega]$, singleton `associatedVariety` and field `reducedC2Algebra` for lisse CFT-type VOAs, and Zhu's $C_2$-filtration `c2Filtration` with Hausdorffness for CFT-type VOAs.
4. **Non-degenerate witnesses and conformal-class non-vanishing**: `zeroDerivationVOA` (with CFT-type, lisse, and vanishing-filtration proofs), `IsCFTType.conformalVec_not_mem_c2Submodule` and `IsCFTType.c2L0_ne_zero` (`A.centralCharge ≠ 0`), and `ratHeisenbergVOA_one_c2L0_ne_zero`.

**Public declarations** (extracted from source; the module docstring lists none)

`weightDecomp`, `weightDecomp_of_mem`, `weightLift`, `weightLift_of_mem`, `weight_induction`, `weight_induction₂`, `ncoeff_neg_succ_two_mem_c2Submodule`, `ncoeff_mem_c2Submodule_of_le_neg_two`, `translation_mem_c2Submodule`, `L_zero_mem_c2Submodule`, `ncoeff_neg_one_comm_sub_mem_c2Submodule`, `ncoeff_neg_one_mem_c2Submodule_right`, `ncoeff_neg_one_mem_c2Submodule_left`, `ncoeff_neg_one_assoc_sub_mem_c2Submodule`, `ncoeff_zero_mem_c2Submodule_right`, `ncoeff_zero_add_swap_mem_c2Submodule`, `ncoeff_zero_self_mem_c2Submodule`, `ncoeff_zero_mem_c2Submodule_left`, `C2Algebra`, `c2Mk`, `c2Mk_eq_zero_iff`, `c2Mk_surjective`, `c2Mk_eq_iff`, `c2Mk_translation`, `c2MulAux`, `c2Mk_ncoeff_neg_one`, `c2Mk_vacuum`, `c2Bracket`, `c2Bracket_mk_mk`, `c2Bracket_self`, `c2Bracket_skew`, `c2Bracket_jacobi`, `c2Bracket_leibniz`, `c2L0`, `c2L0_mk`, `associatedVariety`, `reducedC2Algebra`, `IsLisse`, `isLisse_iff`, `isLisse_iff_moduleFinite` …

**Sources**: [Zhu 1996](https://doi.org/10.1090/s0894-0347-96-00182-8), *Modular invariance of characters of vertex operator algebras*; [Arakawa 2010](https://doi.org/10.1007/s00209-010-0812-4), *A remark on the C₂-cofiniteness condition on vertex algebras*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


### Quantum BRST Complex, Mode Algebra, and Differential

`PaperLib.RepresentationTheory.QuantumVertex.GhostBRST` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/GhostBRST.lean) · 33 public theorems · 12 definitions · 579 lines

Formalization of the quantum BRST complex `BRSTSpace M d K := M ⊗[K] GhostFock d K` for a smooth module `M` over the loop algebra of a finite-dimensional nilpotent Lie algebra `N` equipped with a character `χ : N →ₗ[K] K` vanishing on `[N, N]`, under standard Lean axioms:

1. **BRST complex & ghost-number grading**: `BRSTSpace`, `brstGrading`, `tmul_mem_brstGrading`, `isInternal_brstGrading`, and `brstGhostNumberOp`.
2. **BRST mode operators**: `bMode`, `cMode` (CAR on `BRSTSpace`), and matter modes `mMode` commuting with ghosts and satisfying loop-algebra Lie brackets (`lie_mMode`).
3. **BRST differential & ghost-number shift**: `dMat`, `ghostCubicTerm`, `dGhGhost`, `dGh`, `dChi`, `brstDifferential`, finite-sum evaluation formulas (`dMat_apply_eq_sum`, `dGhGhost_apply_eq_sum`), and homogeneity of degree `+1` (`brstDifferential_mem_brstGrading`).

**Public declarations** (extracted from source; the module docstring lists none)

`BRSTSpace`, `brstGrading`, `brstGhostNumberOp`, `brstGhostNumberOp_tmul`, `tmul_mem_brstGrading`, `isInternal_brstGrading`, `brstGhostNumberOp_apply_of_mem`, `bMode`, `bMode_tmul`, `cMode`, `cMode_tmul`, `bMode_anticomm`, `cMode_anticomm`, `bMode_cMode_anticomm`, `cMode_bMode_anticomm`, `mMode`, `mMode_tmul`, `mMode_comm_bMode`, `mMode_comm_cMode`, `lie_mMode`, `exists_mMode_cMode_bound`, `dMat`, `dMat_apply`, `dMat_apply_eq_sum`, `ghostCubicTerm`, `ghostCubicTerm_eq_zero_of_bound`, `dGhGhost`, `dGhGhost_apply_eq_sum`, `dGh`, `dGh_tmul`, `dGh_apply`, `dChi`, `dChi_tmul`, `brstDifferential`, `brstDifferential_mem_brstGrading`

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Feigin & Frenkel 1990](https://doi.org/10.1016/0370-2693(90)91310-8), *Quantization of the Drinfeld-Sokolov reduction*; [Kac, Roan & Wakimoto 2003](https://doi.org/10.1007/s00220-003-0926-1), *Quantum Reduction for Affine Superalgebras*


### Charged Free Fermions ($bc$-Ghost Fock Space) and Ghost Virasoro Algebra

`PaperLib.RepresentationTheory.QuantumVertex.GhostFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/GhostFock.lean) · 60 public theorems · 21 definitions · 889 lines

Formalization of the charged free-fermion ($bc$-ghost) Fock space `GhostFock d K` over a commutative ring `K` and its canonical integer ghost-number grading, Jordan--Wigner mode operators, canonical anticommutation relations (CAR), ghost Virasoro / current fields, and homogeneous ghost-number projections under standard Lean axioms:

1. **Ghost Fock space & $\mathbb{Z}$-grading**: `GhostFock d K`, `ghostVacuum`, integer ghost-number degree `ghostDeg`, internal direct-sum grading `ghostNumber` (`isInternal_ghostNumber`), and the ghost-number operator `ghostNumberOp`.
2. **Jordan--Wigner operators & CAR**: `ghostKey`, Jordan--Wigner sign `ghostSign`, fermionic creation/annihilation operators `ghostCreateOp`/`ghostAnnihilOp`, ghost modes `bGhostMode` and `cGhostMode` satisfying the full $bc$-CAR algebra, mode-vanishing bound `ghostBound`, and ghost-number shifts.
3. **Ghost fields, Virasoro algebra & projections**: super-local fields `bGhostField` and `cGhostField`, normal-ordered bilinear modes `ghostBilinMode`, ghost conformal vector `ghostConformalVec`, Virasoro modes `ghostVirasoroMode`, ghost current `ghostCurrentMode`, vacuum and central-charge $c_{\mathrm{gh}} = -2d$ relations (`ghostVirasoroMode_centralCharge`), and homogeneous ghost projections `ghostProj`.

**Public declarations** (extracted from source; the module docstring lists none)

`GhostFock`, `ghostVacuum`, `ghostVacuum_ne_zero`, `ghostDeg`, `ghostDeg_empty`, `ghostNumber`, `mem_ghostNumber_iff`, `single_mem_ghostNumber`, `ghostVacuum_mem_ghostNumber_zero`, `isInternal_ghostNumber`, `ghostNumberOp`, `ghostNumberOp_single`, `ghostNumberOp_apply_of_mem`, `ghostKey`, `ghostSign`, `ghostSign_sq`, `ghostCreateOp`, `ghostAnnihilOp`, `ghostCreateOp_single`, `ghostAnnihilOp_single`, `bGhostMode`, `cGhostMode`, `bGhostMode_anticomm`, `cGhostMode_anticomm`, `bGhostMode_cGhostMode_anticomm`, `cGhostMode_bGhostMode_anticomm`, `cGhostMode_mul_neg`, `bGhostMode_mul_neg`, `c_mul_b_eq`, `ghostBound`, `ghostMode_zero_of_bound`, `ghostMode_vac_zero`, `ghostBound_annihil_le`, `ghostBound_mode_le`, `cGhostMode_cGhostMode_eq_zero_of_bound`, `bGhostMode_mem_ghostNumber`, `cGhostMode_mem_ghostNumber`, `lie_ghostNumberOp_bGhostMode`, `lie_ghostNumberOp_cGhostMode`, `bGhostField` …

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


### Hopf Structure, Lusztig Integral Forms, Highest-Weight Modules, and Compact $\mathrm{SU}_q(2)$

`PaperLib.RepresentationTheory.QuantumVertex.QuantizedEnveloping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/QuantizedEnveloping.lean) · 87 public theorems · 53 definitions · 1,323 lines

Extending `DrinfeldJimbo.QuantizedEnveloping`, this module establishes quantum Serre commutation identities, the unconditional Hopf algebra structure on $U_q(D)$, rank-one Hopf intertwining with `TauCeti.UqSl2` (`q ≠ 0`), Lusztig divided powers and $\mathbb{Z}$-form for generic $q$, type-1 integrable modules and Verma quotients, compact $\mathcal{O}(\mathrm{SU}_q(2))$ with spin-$\tfrac{1}{2}$ Haar orthogonality, and non-degenerate witnesses in types $A_2$, $B_2$, and $\mathrm{SU}_q(2)$.

**Main declarations**

- Quantum Serre identities: `quantumSerreTerm_add_right`, `quantumSerreTerm_smul`, `quantumSerreTerm_op`, `quantumSerreTerm_add_left_eq_left`, `quantumSerreTerm_add_left_eq_right`, `quantumSerreTerm_mul_left`.
- Hopf algebra & rank-1 map: `adjoin_range_generator`, `instNontrivial`, `comul`, `instBialgebra`, `antipodeOp`, `instHopfAlgebra`, `antipode`, `uqSl2AlgEquiv_{counit,comul,antipode}`.
- Lusztig $\mathbb{Z}$-form: `quantumFactorial_qRoot_ne_zero`, `qRoot_pow_sub_inv_ne_zero`, `eDivPow`, `fDivPow`, `cartanBinomial`, `lusztigSubalgebra`, `chevalley_mem_lusztigSubalgebra`.
- Highest-weight modules: `IsHighestWeightVector`, `weightSpace`, `IsTypeOneModule`, `IsIntegrableModule`, `VermaModule`, `IntegrableQuotient`, `vermaLift`, `integrableLift`.
- Compact $\mathrm{SU}_q(2)$ & witnesses: `QuantumSU2`, `QuantumSU2.instStar{Ring,Coalgebra}`, `QuantumSU2.haar_star_mul_fundMatrix`, `sl3Datum`, `sl3FundRep`, `so5Datum`, `sl3FundRep_highestWeight_typeOne_integrable`, `sl3_two_rat_eDivPow_mem_and_ne_zero`, `quantumSU2_two_a_mul_b_ne_b_mul_a`.

**Sources**: [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*


### Grading-Restricted Vertex Operator Algebras, Vertex Superalgebras, and Canonical Constructions

`PaperLib.RepresentationTheory.QuantumVertex.VertexOperatorAlgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/VertexOperatorAlgebras.lean) · 70 public theorems · 40 definitions · 1,491 lines

Structure theory and canonical constructions of grading-restricted VOAs (`VertexOperatorAlgebra`), formal vertex superalgebra extensions (`order_one_superCommutator`, `evenFormalVertexAxioms`, `ofInvolution`, and non-trivial `ExteriorAlgebra` witnesses), Heisenberg and Segal--Sugawara affine VOAs ($V^k(\mathfrak{g})$, $L_k(\mathfrak{g})$), Neveu--Schwarz free fermions (`FreeFermion.FermionFock`, CAR, order-$1$ super-locality, $c = d / 2$), `LatticeVOASpace`, and `ofHolomorphicC24`, proved unconditionally under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`VertexOperatorAlgebra`, `ext`, `ext_of_nontrivial`, `L`, `L_apply`, `L_neg_one`, `L_zero_vacuum`, `L_zero_apply_of_mem`, `mem_weight_iff`, `vacuum_mem_weight_zero`, `conformalVec_mem_weight_two`, `translation_mem_weight`, `ncoeff_mem_weight`, `L_mem_weight`, `lie_L`, `borcherds_identity`, `skew_symmetry`, `IsCFTType`, `isCFTType_iff`, `IsCFTType.weight_zero_eq_span_vacuum`, `IsGradedVertexIdeal`, `isGradedVertexIdeal_iff`, `isGradedVertexIdeal_of_isVertexIdeal`, `quotient`, `quotient_weight`, `quotient_centralCharge`, `IsCFTType.inf_weight_zero_eq_bot`, `maximalProperGradedIdeal`, `isGradedVertexIdeal_maximalProperGradedIdeal`, `le_maximalProperGradedIdeal`, `simpleQuotient`, `isCFTType_simpleQuotient`, `isSimple_simpleQuotient`, `IsSuperLocalOfOrder.order_one_superCommutator`, `IsSuperLocalOfOrder.order_one_anticommutator`, `evenFormalVertexAxioms`, `coe_ncoeff_evenFormalVertexAxioms`, `coe_evenFormalVertexAxioms_vacuum`, `coe_evenFormalVertexAxioms_translation`, `ofInvolution` …

**Sources**: [Borcherds 1986](https://doi.org/10.1073/pnas.83.10.3068), *Vertex algebras, Kac-Moody algebras, and the Monster*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Lepowsky & Li 2004](https://doi.org/10.1007/978-0-8176-8186-9), *Introduction to Vertex Operator Algebras and Their Representations*


### Yangian $R$-Matrices, Knizhnik--Zamolodchikov Flatness, and Quantum KZ Compatibility

`PaperLib.RepresentationTheory.QuantumVertex.YangianKZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumVertex/YangianKZ.lean) · 65 public theorems · 25 definitions · 1,248 lines

Flags: 3 formalization caveats

This module formalizes spectral-parameter Yang--Baxter equations, Yang's polynomial and rational $R$-matrices on arbitrary modules, Jimbo's trigonometric $R$-matrix, the matrix RTT bridge to $Y(\mathfrak{gl}_2)$, permutation and Lie-algebra split-Casimir realizations of `InfinitesimalBraid.IsInfinitesimalBraid`, the ordinary Knizhnik--Zamolodchikov (KZ) connection as the $A_0 = 0$ specialization of `InfinitesimalBraid.irregularKZConnection` with algebraic and analytic zero-curvature on injective tuples, Frenkel--Reshetikhin $q$-KZ discrete flatness, elliptic dynamical $q$-KZ compatibility from the dynamical Yang--Baxter equation, and Drinfeld associator axioms. All results are proved unconditionally under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`swapEnd`, `swapEnd_def`, `swapEnd_tmul`, `swapEnd_sq`, `legEnd12`, `legEnd12_tmul`, `legEnd12_swap_tmul`, `legEnd23`, `legEnd23_tmul`, `legEnd23_swap_tmul`, `legEnd13`, `legEnd13_def`, `legEnd13_swap_tmul`, `swapEnd_braid`, `IsAdditiveYBE`, `isAdditiveYBE_iff`, `yangRPoly`, `yangRPoly_def`, `yangRPoly_tmul`, `yangRPoly_unitarity`, `yangRPoly_satisfies_YBE`, `IsMultiplicativeYBE`, `isMultiplicativeYBE_iff`, `yangRMatrix`, `yangRMatrix_def`, `yangRMatrix_tmul`, `yangRMatrix_eq_smul_yangRPoly`, `yangRMatrix_unitarity`, `yangRMatrix_satisfies_YBE`, `jimboRMatrix`, `jimboRMatrix_def`, `jimboRMatrix_apply`, `jimboRMatrix_one`, `jimboRMatrix_satisfies_YBE`, `gl2T1`, `gl2T2`, `gl2Flip`, `gl2T1_apply`, `gl2T2_apply`, `gl2Flip_apply` …

**Sources**: [Etingof, Frenkel & Kirillov 1998](https://doi.org/10.1090/surv/058), *Lectures on Representation Theory and Knizhnik-Zamolodchikov Equations*; [Molev 2007](https://doi.org/10.1090/surv/143), *Yangians and Classical Lie Algebras*; [Frenkel & Reshetikhin 1992](https://doi.org/10.1007/bf02099206), *Quantum affine algebras and holonomic difference equations*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


