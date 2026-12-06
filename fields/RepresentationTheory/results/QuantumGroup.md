# Quantum Group

Area `PaperLib.RepresentationTheory.QuantumGroup` of DeepMind's PaperLib: 6 modules, 385 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BraidedRMatrixYangBaxter/QuasitriangularYangBaxter` | 59 | Quasitriangular Bialgebras, Yang--Baxter Operators, Braid Reps, and Sweedler $H_4$ |
| `CrystalClebschGordan` | 65 | Rank-One Kashiwara Normal Crystals, Tensor Clebsch–Gordan Decomposition, and Crystal Commutor |
| `LusztigBraid` | 79 | Lusztig's Rank-One Braid Automorphism, Ladder Reflection, and Quasi-$R$-Matrix |
| `Quasitriangular` | 57 | Quasitriangular Bialgebras, Universal $R$-Matrices, and Braided Module Categories |
| `Ribbon` | 76 | Drinfeld Elements, Ribbon Hopf Algebras, and Ribbon Categories of Finite-Dimensional Modules |
| `UniversalRMatrix` | 49 | Universal $R$-Matrix Braiding and Ribbon Twist Eigenvalues on Positive Ladder Modules |

### Quasitriangular Bialgebras, Yang--Baxter Operators, Braid Reps, and Sweedler $H_4$

`PaperLib.RepresentationTheory.QuantumGroup.BraidedRMatrixYangBaxter.QuasitriangularYangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/BraidedRMatrixYangBaxter/QuasitriangularYangBaxter.lean) · 59 public theorems · 27 definitions · 1,401 lines

Universal $R$-matrices on bialgebras and Hopf algebras, the quantum and braided Yang--Baxter equations, induced Artin braid group representations on tensor powers, the Drinfeld element and antipode bijectivity, and the complete one-parameter family of triangular universal $R$-matrices on Sweedler's four-dimensional Hopf algebra $H_4$, verified under standard Lean axioms.

**Main declarations**

- `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.op`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.IsTriangular`, and counit normalizations.
- `PaperLib.QuasitriangularYangBaxter.quasitriangular_implies_quantumYangBaxter`, `PaperLib.QuasitriangularYangBaxter.IsBraidedYangBaxterOp`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.braidingEquiv`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.isBraidedYangBaxterOp_braidingEquiv`.
- `PaperLib.QuasitriangularYangBaxter.adjacentBraidAut`, `PaperLib.QuasitriangularYangBaxter.braidGroupRep`, `PaperLib.QuasitriangularYangBaxter.yangBaxter_induces_braidGroupRep`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.braidGroupRep`.
- `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.drinfeldElem`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.drinfeldUnit`, `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.antipode_antipode_eq_drinfeldUnit_conj` and `PaperLib.QuasitriangularYangBaxter.QuasitriangularRMatrix.antipode_bijective`.
- `PaperLib.QuasitriangularYangBaxter.sweedlerRMatrixFamily`, `PaperLib.QuasitriangularYangBaxter.drinfeldElem_sweedlerRMatrixFamily`, `PaperLib.QuasitriangularYangBaxter.sweedlerBraidRep`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Drinfel'd 1988](https://doi.org/10.1007/bf01247086), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Rank-One Kashiwara Normal Crystals, Tensor Clebsch–Gordan Decomposition, and Crystal Commutor

`PaperLib.RepresentationTheory.QuantumGroup.CrystalClebschGordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/CrystalClebschGordan.lean) · 65 public theorems · 11 definitions · 948 lines

This file develops the rank-one ($A_1$) normal crystal $\mathcal{B}(m)$ over the pinned simply connected root datum `TauCeti.DynkinType.typeASimplyConnectedRootDatum 1` with base `TauCeti.DynkinType.typeASimplyConnectedBase 1`, proves its connectedness, extremal-element uniqueness, and self-duality, constructs the explicit piecewise-linear crystal Clebsch–Gordan strict isomorphism $\bigoplus_{j = 0}^{\min(m, n)} \mathcal{B}(m + n - 2 j) \xrightarrow{\;\sim\;} \mathcal{B}(m) \otimes \mathcal{B}(n)$ and the involutive Henriques–Kamnitzer crystal commutor $\sigma_{m, n}$, contrasts $\sigma_{m, n}$ against the naive Cartesian flip, and bridges the crystal formal character `TauCeti.NormalCrystal.formalCharacter` to the quantum formal character `TauCeti.UqSl2.formalCharacter` of the positive ladder module `TauCeti.UqSl2.LadderModule q m 1`.

**Main declarations**

- `PaperLib.DynkinType.rankOneSimpleRoot`: the unique simple root index in `(TauCeti.DynkinType.typeASimplyConnectedBase 1).support`.
- `PaperLib.DynkinType.instUniqueTypeASimplyConnectedBaseSupportOne`: `Unique` instance on `(TauCeti.DynkinType.typeASimplyConnectedBase 1).support`.
- `PaperLib.NormalCrystal.rankOneStd`: the standard highest-weight normal crystal $\mathcal{B}(m)$ on `Fin (m + 1)`.
- `PaperLib.NormalCrystal.rankOneStdDualIso`: explicit self-duality strict crystal isomorphism $\xi_m : \mathcal{B}(m)^\vee \xrightarrow{\sim} \mathcal{B}(m)$ via `Fin.revPerm`.
- `PaperLib.NormalCrystal.rankOneClebschGordanEquiv`: explicit piecewise-linear Clebsch–Gordan equivalence $\Phi_{m, n}$ with inverse $\Psi_{m, n}$.
- `PaperLib.NormalCrystal.rankOneClebschGordanIso`: strict crystal isomorphism from the direct sum $\bigoplus_{j = 0}^{\min(m, n)} \mathcal{B}(m + n - 2 j)$ onto $\mathcal{B}(m) \otimes \mathcal{B}(n)$.
- `PaperLib.NormalCrystal.tensorRankOneStdComponentEquiv`: canonical bijection between `Fin (min m n + 1)` and the connected components of $\mathcal{B}(m) \otimes \mathcal{B}(n)$.
- `PaperLib.NormalCrystal.rankOneCommutor`: the Henriques–Kamnitzer crystal commutor $\sigma_{m, n} : \mathcal{B}(m) \otimes \mathcal{B}(n) \xrightarrow{\sim} \mathcal{B}(n) \otimes \mathcal{B}(m)$.
- `PaperLib.UqSl2.rankOneWeightEval`: multiplicative weight specialization ring homomorphism $\mathrm{ev}_q : \mathbb{Z}[X] \to \mathbb{Z}[\mathbb{C}]$ sending $e^\lambda \mapsto [q^{\lambda(0)}]$.
- `PaperLib.UqSl2.rankOneWeightEval_formalCharacter_rankOneStd`: character specialization bridge $\mathrm{ev}_q(\mathrm{ch}(\mathcal{B}(m))) = \mathrm{ch}(L_m^+)$.

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1991](https://doi.org/10.1215/s0012-7094-91-06321-0), *On crystal bases of the Q-analogue of universal enveloping algebras*; [Kashiwara 1993](https://doi.org/10.1215/s0012-7094-93-06920-7), *Global crystal bases of quantum groups*


### Lusztig's Rank-One Braid Automorphism, Ladder Reflection, and Quasi-$R$-Matrix

`PaperLib.RepresentationTheory.QuantumGroup.LusztigBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/LusztigBraid.lean) · 79 public theorems · 13 definitions · 1,098 lines

Flags: 2 formalization caveats

For $q \in \mathbb{C}^\times$, this module constructs Lusztig's $\mathbb{C}$-algebra braid automorphism $T_q : U_q(\mathfrak{sl}_2) \xrightarrow{\sim} U_q(\mathfrak{sl}_2)$ (`PaperLib.UqSl2.lusztigBraid`), the ladder Weyl reflection $T_{m, \varepsilon} : L_m^\varepsilon \xrightarrow{\sim} L_m^\varepsilon$ (`PaperLib.UqSl2.LadderModule.lusztigBraidEquiv`), and the truncated quasi-$R$-matrix $\Theta_{m, n}^{\varepsilon, \delta}$ with inverse $\overline{\Theta}_{m, n}^{\varepsilon, \delta}$ (`PaperLib.UqSl2.quasiRMatrix`, `PaperLib.UqSl2.quasiRMatrixInv`, `PaperLib.UqSl2.quasiRMatrixEquiv`).

**Main declarations**

- `PaperLib.UqSl2.lusztigBraidHom`, `PaperLib.UqSl2.lusztigBraidInvHom`, `PaperLib.UqSl2.lusztigBraid`: braid automorphism $T_q$, inverse $T'_q$, Casimir invariance (`PaperLib.UqSl2.lusztigBraid_casimir`, `PaperLib.UqSl2.lusztigBraid_symm_casimir`), and PBW non-triviality (`PaperLib.UqSl2.lusztigBraid_e_ne_e`, `PaperLib.UqSl2.lusztigBraid_ne_refl`).
- `PaperLib.UqSl2.LadderModule.lusztigBraidMap`, `PaperLib.UqSl2.LadderModule.lusztigBraidInvMap`, `PaperLib.UqSl2.LadderModule.lusztigBraidEquiv`, `PaperLib.UqSl2.LadderModule.tensorLusztigBraidMap`: ladder reflection $T_{m, \varepsilon}$, semilinear intertwining (`PaperLib.UqSl2.LadderModule.lusztigBraidMap_smul`, `PaperLib.UqSl2.LadderModule.lusztigBraidInvMap_smul`, `PaperLib.UqSl2.LadderModule.lusztigBraidEquiv_symm_smul`), square identity (`PaperLib.UqSl2.LadderModule.lusztigBraidMap_lusztigBraidMap_vec`), and weight reversal (`PaperLib.UqSl2.LadderModule.map_lusztigBraidMap_weightSpace`).
- `PaperLib.UqSl2.tensorPairEnd`, `PaperLib.UqSl2.quasiRCoeff`, `PaperLib.UqSl2.quasiRInvCoeff`, `PaperLib.UqSl2.quasiRMatrix`, `PaperLib.UqSl2.quasiRMatrixInv`, `PaperLib.UqSl2.quasiRMatrixEquiv`: factorwise tensor operators, truncated quasi-$R$-matrix, cutoff independence (`PaperLib.UqSl2.quasiRMatrix_eq_sum_range_of_le`, `PaperLib.UqSl2.quasiRMatrixInv_eq_sum_range_of_le`), generic invertibility (`PaperLib.UqSl2.quasiRMatrix_comp_quasiRMatrixInv`, `PaperLib.UqSl2.quasiRMatrixInv_comp_quasiRMatrix`), generator commutations (`PaperLib.UqSl2.e_comm_quasiRMatrix`, `PaperLib.UqSl2.f_comm_quasiRMatrix`, `PaperLib.UqSl2.k_comm_quasiRMatrix`, `PaperLib.UqSl2.kInv_comm_quasiRMatrix`), and coproduct braid intertwining (`PaperLib.UqSl2.tensorLusztigBraidMap_comp_quasiRMatrix_smul`).

**Sources**: [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Quasitriangular Bialgebras, Universal $R$-Matrices, and Braided Module Categories

`PaperLib.RepresentationTheory.QuantumGroup.Quasitriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/Quasitriangular.lean) · 57 public theorems · 20 definitions · 1,048 lines

Quasitriangular and triangular bialgebras, universal $R$-matrices, counit normalizations, the quantum Yang--Baxter equation, opposite quasitriangular structures, Sweedler's four-dimensional triangular Hopf realization, antipode identities, and braided and symmetric monoidal categories of modules over a quasitriangular bialgebra.

**Main declarations**

- `PaperLib.Bialgebra.leg12`, `PaperLib.Bialgebra.leg23`, `PaperLib.Bialgebra.leg13`, `PaperLib.Bialgebra.IsQuasitriangular`, `PaperLib.Bialgebra.IsTriangular`, `PaperLib.Bialgebra.monodromyUnit`, `PaperLib.Bialgebra.quasitriangularOp`, `PaperLib.Bialgebra.IsQuasitriangular.yang_baxter`, `PaperLib.HopfAlgebra.SweedlerFour.rMatrixUnit`, `PaperLib.HopfAlgebra.map_antipode_id_rMatrix`, `PaperLib.BialgebraModule.quasitriangularBraiding`, `PaperLib.HopfModuleCat.braidedCategoryOfQuasitriangular`, `PaperLib.FiniteHopfModuleCat.braidedCategoryOfQuasitriangular`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Drinfel'd 1988](https://doi.org/10.1007/bf01247086), *Quantum groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Drinfeld Elements, Ribbon Hopf Algebras, and Ribbon Categories of Finite-Dimensional Modules

`PaperLib.RepresentationTheory.QuantumGroup.Ribbon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/Ribbon.lean) · 76 public theorems · 19 definitions · 1,095 lines

Drinfeld elements of quasitriangular Hopf algebras, inner conjugation of $S^2$, coproduct and centrality of the Drinfeld element, ribbon elements, charmed group-like pivots, Klein-four ribbon realization, and balanced/ribbon/pivotal/spherical categories of finite-dimensional modules.

**Main declarations**

- `PaperLib.HopfAlgebra.Quasitriangular.drinfeldElem`, `PaperLib.HopfAlgebra.Quasitriangular.drinfeldInvElem`, `PaperLib.HopfAlgebra.Quasitriangular.drinfeldUnit`, `PaperLib.HopfAlgebra.Quasitriangular.antipodeDrinfeldUnit`, `PaperLib.HopfAlgebra.Quasitriangular.IsRibbonElem`, `PaperLib.HopfAlgebra.Quasitriangular.ribbonPivotUnit`, `PaperLib.HopfAlgebra.Quasitriangular.rMatrixKleinUnit`, `PaperLib.HopfAlgebra.Quasitriangular.ribbonKleinUnit`, `PaperLib.FiniteHopfModuleCat.rigidCategoryOfQuasitriangular`, `PaperLib.FiniteHopfModuleCat.ribbonTwistIso`, `PaperLib.FiniteHopfModuleCat.ribbonTwistNatIso`, `PaperLib.FiniteHopfModuleCat.balancedCategoryOfRibbon`, `PaperLib.FiniteHopfModuleCat.pivotalCategoryOfRibbon`, `PaperLib.FiniteHopfModuleCat.ribbonCategoryOfRibbon`, `PaperLib.FiniteHopfModuleCat.sphericalCategoryOfRibbon`.

**Sources**: [Reshetikhin & Turaev 1990](https://doi.org/10.1007/bf02096491), *Ribbon graphs and their invariants derived from quantum groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Radford 1993](https://doi.org/10.1006/jabr.1993.1102), *Minimal Quasitriangular Hopf Algebras*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Drinfel'd 1988](https://doi.org/10.1007/bf01247086), *Quantum groups*


### Universal $R$-Matrix Braiding and Ribbon Twist Eigenvalues on Positive Ladder Modules

`PaperLib.RepresentationTheory.QuantumGroup.UniversalRMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/QuantumGroup/UniversalRMatrix.lean) · 49 public theorems · 12 definitions · 1,090 lines

Flags: 1 formalization caveat

For $q, s \in \mathbb{C}$ with $q \neq 0$ and $s^2 = q$, this module defines the Cartan weight-pairing operator $D_{m, n}(s)$, the truncated universal $R$-matrix $\mathcal{R}_{m, n}(s)$, the quantum braiding $U_q(\mathfrak{sl}_2)$-isomorphism $c_{m, n}(s)$, and the quantum ribbon twist $\theta_m(s) = s^{m(m + 2)} \mathrm{id}_{L_m^+}$ on type-one ladder modules $L_m^+ = L_m^1$.

**Main declarations**

- `PaperLib.UqSl2.cartanWeightPairing`, `PaperLib.UqSl2.universalRMatrixEnd`, `PaperLib.UqSl2.ladderBraidingLinearMap`, `PaperLib.UqSl2.ladderBraidingInvLinearMap`, `PaperLib.UqSl2.ladderBraiding`, `PaperLib.UqSl2.ladderRibbonTwist`, `PaperLib.UqSl2.ladderRibbonTwistEquiv`: operators, $U_q(\mathfrak{sl}_2)$-braiding, and twist.
- `PaperLib.UqSl2.ladderBraiding_yangBaxter`, `PaperLib.UqSl2.ladderBraiding_yangBaxter_right`: triple-tensor Yang--Baxter braid relation across `BialgebraModule.assoc`.
- `PaperLib.UqSl2.clebschGordanCoeff_self`, `PaperLib.UqSl2.clebschGordanBraidEigenvalue`, `PaperLib.UqSl2.ladderBraiding_clebschGordanInclusion_vec`, `PaperLib.UqSl2.ladderBraiding_comp_clebschGordanInclusion_diag`, `PaperLib.UqSl2.ladderBraiding_monodromy_inclusion`, `PaperLib.UqSl2.ladderRibbonTwist_balancing_inclusion`, `PaperLib.UqSl2.ladderRibbonTwist_balancing_sum`: Clebsch--Gordan eigenvalues and balancing.
- `PaperLib.UqSl2.fundamentalCheckRMatrix`, `PaperLib.UqSl2.fundamentalCheckRMatrix_hecke`, `PaperLib.UqSl2.fundamentalCheckRMatrix_ne_q_smul`, `PaperLib.UqSl2.fundamentalCheckRMatrix_ne_neg_inv_q_smul`: fundamental $4 \times 4$ Jimbo--Drinfeld $R$-matrix and Iwahori--Hecke quadratic relation.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Chari & Pressley 1994](https://openalex.org/W1666120112), *A Guide to Quantum Groups*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*


