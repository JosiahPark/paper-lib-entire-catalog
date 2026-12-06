# Braid

Area `PaperLib.RepresentationTheory.Braid` of DeepMind's PaperLib: 8 modules, 313 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Gassner` | 92 | Fox–Magnus–Gassner Cocycles and the Colored Pure Braid Representation |
| `InfinitesimalBraid` | 44 | Kohno--Drinfeld Infinitesimal Braid Relations and Irregular KZ Flat Connections |
| `KrammerBurauSquare/LinearEquiv` | 18 | Divided-Power Symmetric Basis and Characteristic-Free Linear Equivalence |
| `KrammerBurauSquare/RowPairing` | 17 | Row-Pairing Evaluation for the Divided-Power Symmetric Square Action |
| `LawrenceKrammer/Defs` | 43 | Strand Pairs and Elementary Lawrence–Krammer–Bigelow Operators |
| `LawrenceKrammer/Representation` | 25 | Braid Relations, Cubic Factorization, and the Lawrence–Krammer–Bigelow Representation |
| `LawrenceKrammer/Specialization` | 10 | Strand-Inclusion Stability, Permutation Specialization, and Nontriviality Witnesses |
| `SquierForm` | 64 | Squier's Sesquilinear Pairing and Formanek's Irreducibility Criterion for Reduced Burau Modules |

### Fox–Magnus–Gassner Cocycles and the Colored Pure Braid Representation

`PaperLib.RepresentationTheory.Braid.Gassner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/Gassner.lean) · 92 public theorems · 18 definitions · 989 lines

This module constructs the multivariable colored Gassner crossed `1`-cocycle on `TauCeti.BraidGroup` and its restriction to `TauCeti.BraidGroup.pureSubgroup` via transposed Fox–Magnus Jacobians of `TauCeti.BraidGroup.artinRep`, establishing the diagonal Burau gauge equivalence, strand stabilization, two-strand pure full-twist nontriviality, and the reduced Gassner hyperplane.

**Main declarations**

- `TauCeti.BraidGroup.coloredSpecGroupHom`, `TauCeti.BraidGroup.coloredSpecRingHom`, `TauCeti.BraidGroup.coloredSpecGroupHom_artinRep`, `TauCeti.BraidGroup.coloredSpecRingHom_mapDomain_artinRep`: colored strand specialization and equivariance along `artinRep` and `permHom`.
- `TauCeti.BraidGroup.magnusMatrix`, `TauCeti.BraidGroup.gassnerCocycle`, `TauCeti.BraidGroup.gassnerCocycle_mul`, `TauCeti.BraidGroup.gassnerCocycleGL`, `TauCeti.BraidGroup.gassnerRep`, `TauCeti.BraidGroup.gassnerModuleRep`: Fox–Magnus matrix, Gassner crossed `1`-cocycle, `GL` lift, and pure-braid representations.
- `TauCeti.BraidGroup.gassnerGenMatrix`, `TauCeti.BraidGroup.gassnerGenInvMatrix`, `TauCeti.BraidGroup.gassnerCocycle_sigma`, `TauCeti.BraidGroup.det_gassnerGenMatrix`, `TauCeti.BraidGroup.gassnerCovector`, `TauCeti.BraidGroup.gassnerMonodromyVec`: elementary crossing matrices, determinant `-s (strand i)`, and dual equivariant vectors.
- `TauCeti.BraidGroup.uniformGassnerHom`, `TauCeti.BraidGroup.burauDiagGauge`, `TauCeti.BraidGroup.burauDiagGauge_inv_mul_uniformGassnerHom_mul`, `TauCeti.BraidGroup.submatrix_gassnerCocycle_castSuccHom`, `TauCeti.BraidGroup.pureSigmaSqTwo`, `TauCeti.BraidGroup.reducedGassnerSpace`, `TauCeti.BraidGroup.reducedGassnerSubrep`, `TauCeti.BraidGroup.reducedGassnerSpaceEquiv`: uniform Burau gauge, strand stabilization, two-strand pure full twist, and reduced Gassner module.

**Literature-linked results**

- *theorem, exact match* — Defines the multivariable Magnus matrix, crossed 1-cocycle, colored pure braid Gassner representation, and reduced Gassner invariant subspace. (7 declarations; Gassner 1961; Birman 1975)
- *theorem, exact match* — Proves the Fox-derivative identity for the Magnus matrix, the cocycle law, the Burau gauge specialization, reduced-subspace invariance, and nontriviality on two strands. (6 declarations; Gassner 1961; Kassel & Turaev 2008)

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Gassner 1961](https://doi.org/10.1007/bf02992772), *On braid groups*


### Kohno--Drinfeld Infinitesimal Braid Relations and Irregular KZ Flat Connections

`PaperLib.RepresentationTheory.Braid.InfinitesimalBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/InfinitesimalBraid.lean) · 44 public theorems · 6 definitions · 691 lines

Algebraic and analytic theory of the Kohno--Drinfeld infinitesimal braid relations and irregular Knizhnik--Zamolodchikov (KZ) flat connections over arbitrary rings, fields, and normed algebras, together with the canonical rank-one Coulomb-gas / Gaudin matrix family and sharpness witnesses on `Matrix (Fin 3) (Fin 3) ℚ`.

**Main declarations**

- `InfinitesimalBraid.IsInfinitesimalBraid`, `InfinitesimalBraid.isInfinitesimalBraid_iff`: Kohno--Drinfeld infinitesimal braid relations, symmetric three-term variants, and closure rules.
- `InfinitesimalBraid.IsIrregularKZ`, `InfinitesimalBraid.isIrregularKZ_iff`, `InfinitesimalBraid.IsIrregularKZ.of_zero_irregular`: irregular KZ compatibility relations.
- `InfinitesimalBraid.arnold_identity`: Arnold's three-term partial-fraction identity over a field.
- `InfinitesimalBraid.irregularKZConnection`, `InfinitesimalBraid.commute_irregularKZConnection`: the irregular KZ connection `M_i(z) = A₀ i + ∑_{j ≠ i} (z i - z j)⁻¹ • Ω i j` and algebraic flatness `[M_i(z), M_j(z)] = 0` on injective tuples.
- `InfinitesimalBraid.hasDerivAt_irregularKZConnection_update`, `InfinitesimalBraid.deriv_irregularKZConnection_update_symm`, `InfinitesimalBraid.zeroCurvature_irregularKZConnection`: coordinate derivatives, cross-derivative symmetry, and full analytic zero curvature `∂_{z_j} M_i - ∂_{z_i} M_j + [M_i, M_j] = 0`.
- `InfinitesimalBraid.coulombGasDiag`, `InfinitesimalBraid.coulombGasOmega`, `InfinitesimalBraid.isIrregularKZ_coulombGas`, `InfinitesimalBraid.commute_irregularKZConnection_coulombGas`, `InfinitesimalBraid.zeroCurvature_irregularKZConnection_coulombGas`: canonical rank-one Coulomb-gas / Gaudin realization and its flatness.
- `InfinitesimalBraid.exists_isIrregularKZ_nontrivial`, `InfinitesimalBraid.exists_not_isInfinitesimalBraid`, `InfinitesimalBraid.exists_not_isIrregularKZ_of_isInfinitesimalBraid`: nontriviality and sharpness witnesses on `Matrix (Fin 3) (Fin 3) ℚ`.

**Literature-linked results**

- *theorem, exact match* — Defines the Kohno-Drinfeld infinitesimal braid relations, irregular KZ flatness conditions, and Gaudin/Coulomb-gas connection matrices. (5 declarations; Kohno 1987; Drinfeld 1989; Etingof, Frenkel & Kirillov 1998)
- *theorem, exact match* — Proves the Gaudin/Coulomb-gas commutator relations and zero-curvature condition for the irregular KZ connection. (7 declarations; Kohno 1987; Drinfeld 1989)

**Sources**: [Etingof, Frenkel & Kirillov 1998](https://doi.org/10.1090/surv/058), *Lectures on Representation Theory and Knizhnik-Zamolodchikov Equations*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Kohno 1987](https://doi.org/10.5802/aif.1114), *Monodromy representations of braid groups and Yang-Baxter equations*; [Drinfeld 1989](https://doi.org/10.1007/978-3-642-84000-5_1), *Quasi-Hopf Algebras and Knizhnik-Zamolodchikov Equations*


### Divided-Power Symmetric Basis and Characteristic-Free Linear Equivalence

`PaperLib.RepresentationTheory.Braid.KrammerBurauSquare.LinearEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/KrammerBurauSquare/LinearEquiv.lean) · 18 public theorems · 8 definitions · 642 lines

This module constructs the divided-power symmetric-square basis `TauCeti.BraidGroup.dividedSymBasisTensor`, the explicit `R`-linear forward map `TauCeti.BraidGroup.krammerToSymmetricTensors` from `StrandPair n → R` into `TauCeti.symmetricTensors R (Fin (n - 1) → R)`, the pure-tensor coordinate functionals `TauCeti.BraidGroup.tensorCoordLinearMap` and `TauCeti.BraidGroup.tensorCoordNat`, and the explicit characteristic-free inverse `TauCeti.BraidGroup.symmetricTensorsToKrammer` via four-term rectangle telescoping, yielding `TauCeti.BraidGroup.krammerSymmetricTensorsLinearEquiv` over every commutative ring `R`.

**Main declarations**

- `TauCeti.BraidGroup.dividedSymBasisVal`, `TauCeti.BraidGroup.dividedSymBasisTensor`: the standard divided-power symmetric-square basis elements `f_a ⊗ₜ f_a` (`a = b`) and `f_a ⊗ₜ f_b + f_b ⊗ₜ f_a` (`a ≠ b`) in `TauCeti.symmetricTensors R (Fin m → R)`.
- `TauCeti.BraidGroup.krammerToSymmetricTensorsVec`, `TauCeti.BraidGroup.krammerToSymmetricTensors`: explicit `R`-linear map `Φ_{n, q}` sending `v_{j, k}` (`0 ≤ j < k < n`) to `∑_{j ≤ a < k} q^{-a} (f_a ⊗ f_a) + ∑_{j ≤ a < b < k} q^{-b} (f_a ⊗ f_b + f_b ⊗ f_a)`.
- `TauCeti.BraidGroup.tensorCoordLinearMap`, `TauCeti.BraidGroup.tensorCoordNat`, `TauCeti.BraidGroup.tensorCoordLinearMap_comm`, `TauCeti.BraidGroup.tensor_eq_of_forall_coord`, `TauCeti.BraidGroup.tensorCoord_coe_krammerToSymmetricTensorsVec`: pure-tensor coordinate extraction, symmetry, extensionality, and basis evaluation.
- `TauCeti.BraidGroup.symmetricTensorsToKrammer`, `TauCeti.BraidGroup.krammerSymmetricTensorsLinearEquiv`: explicit characteristic-free `R`-linear inverse via second-order rectangle telescoping and the resulting `R`-linear equivalence.

**Literature-linked results**

- *theorem, exact match* — Defines the divided-power symmetric-square basis and characteristic-free linear equivalence with the Krammer module. (5 declarations; Krammer 2000; Krammer 2002; Kassel & Turaev 2008)
- *theorem, exact match* — Proves mutual inverseness and characteristic-free linear isomorphism between the Krammer module and symmetric square tensors. (4 declarations; Krammer 2000; Krammer 2002)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Krammer 2000](https://doi.org/10.1007/s002220000088), *The braid group B4 is linear*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid Groups are Linear*


### Row-Pairing Evaluation for the Divided-Power Symmetric Square Action

`PaperLib.RepresentationTheory.Braid.KrammerBurauSquare.RowPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/KrammerBurauSquare/RowPairing.lean) · 17 public theorems · 2 definitions · 631 lines

This module establishes the coordinate-level action of the elementary braid generator `sigma i` in `(reducedBurauColRep n q).symmetricTensorsSubrep` on the basis images `krammerToSymmetricTensorsVec q p`, decomposing the rank-one perturbation through the linear row-pairing vector `rowPairVec` and quadratic diagonal pairing `rowPairDiag`, and evaluating both across all seven relative-position cases of a strand pair `p` against `{strand i, strandSucc i}`.

**Main declarations**

- `TauCeti.BraidGroup.rowPairVec`, `TauCeti.BraidGroup.rowPairDiag`: linear and quadratic contractions of the `i`-th reduced Burau column row `reducedBurauColRow (q : R) i` against the pure-tensor coordinates of `krammerToSymmetricTensorsVec q p`.
- `TauCeti.BraidGroup.tensorCoord_subrep_sigma_krammerVec`: explicit `(r, s)` coordinate formula for `(reducedBurauColRep n q).symmetricTensorsSubrep.toRepresentation (sigma i)` applied to `krammerToSymmetricTensorsVec q p` in terms of `rowPairVec` and `rowPairDiag`.
- `TauCeti.BraidGroup.rowPairVec_of_disjoint`, `TauCeti.BraidGroup.rowPairDiag_of_disjoint`, `TauCeti.BraidGroup.rowPairVec_adjPair`, `TauCeti.BraidGroup.rowPairDiag_adjPair`, `TauCeti.BraidGroup.rowPairVec_of_straddle`, `TauCeti.BraidGroup.rowPairDiag_of_straddle`, `TauCeti.BraidGroup.rowPairVec_of_lt_eq_strand`, `TauCeti.BraidGroup.rowPairDiag_of_lt_eq_strand`, `TauCeti.BraidGroup.rowPairVec_of_lt_eq_strandSucc`, `TauCeti.BraidGroup.rowPairDiag_of_lt_eq_strandSucc`, `TauCeti.BraidGroup.rowPairVec_of_eq_strand_lt`, `TauCeti.BraidGroup.rowPairDiag_of_eq_strand_lt`, `TauCeti.BraidGroup.rowPairVec_of_eq_strandSucc_lt`, `TauCeti.BraidGroup.rowPairDiag_of_eq_strandSucc_lt`: closed-form evaluations of `rowPairVec` and `rowPairDiag` across all seven strand-pair positions.

**Literature-linked results**

- *theorem, exact match* — Defines the row-pairing vectors and diagonal basis expressions for elementary Artin generator actions on symmetric-square tensors. (2 declarations; Krammer 2000; Lawrence 1990)
- *theorem, exact match* — Proves the disjoint, adjacent, straddling, and shared-endpoint row-pairing coordinate laws for the Krammer-Burau square correspondence. (5 declarations; Krammer 2000; Krammer 2002)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Krammer 2000](https://doi.org/10.1007/s002220000088), *The braid group B4 is linear*; [Lawrence 1990](https://doi.org/10.1007/bf02097660), *Homological representations of the Hecke algebra*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid Groups are Linear*


### Strand Pairs and Elementary Lawrence–Krammer–Bigelow Operators

`PaperLib.RepresentationTheory.Braid.LawrenceKrammer.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/LawrenceKrammer/Defs.lean) · 43 public theorems · 10 definitions · 435 lines

This module defines the strictly ordered strand pairs `TauCeti.BraidGroup.StrandPair n` of cardinality `Nat.choose n 2` together with their natural embeddings, reversal involution, and permutation action, and constructs the seven-case elementary Lawrence–Krammer–Bigelow (LKB) basis operators `TauCeti.BraidGroup.krammerVec` and matrices `TauCeti.BraidGroup.krammerMatrix` over arbitrary commutative rings.

**Main declarations**

- `TauCeti.BraidGroup.StrandPair`, `TauCeti.BraidGroup.adjPair`, `TauCeti.BraidGroup.StrandPair.castSucc`, `TauCeti.BraidGroup.StrandPair.succ`, `TauCeti.BraidGroup.StrandPair.rev`, `TauCeti.BraidGroup.StrandPair.permAct`, `TauCeti.BraidGroup.strandPairEquivPowersetCardTwo`, `TauCeti.BraidGroup.card_strandPair`: strictly ordered strand pairs, strand-inclusion/shift maps, reversal involution, permutation action, and cardinality `Nat.choose n 2`.
- `TauCeti.BraidGroup.krammerVec`, `TauCeti.BraidGroup.krammerMatrix`, `TauCeti.BraidGroup.krammerMatrix_mulVec_single`: the seven-case elementary LKB operators and matrices over arbitrary commutative rings.

**Literature-linked results**

- *theorem, exact match* — Defines strictly ordered strand pairs and the Lawrence-Krammer-Bigelow generator vectors and matrices. (5 declarations; Lawrence 1990; Krammer 2000; Bigelow 2000)
- *theorem, exact match* — Proves strand-pair cardinality binomial formulas and explicit matrix-vector actions across all crossing configurations. (5 declarations; Krammer 2002; Bigelow 2000)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Lawrence 1990](https://doi.org/10.1007/bf02097660), *Homological representations of the Hecke algebra*; [Krammer 2000](https://doi.org/10.1007/s002220000088), *The braid group B4 is linear*; [Bigelow 2000](https://doi.org/10.1090/s0894-0347-00-00361-1), *Braid groups are linear*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid Groups are Linear*


### Braid Relations, Cubic Factorization, and the Lawrence–Krammer–Bigelow Representation

`PaperLib.RepresentationTheory.Braid.LawrenceKrammer.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/LawrenceKrammer/Representation.lean) · 25 public theorems · 4 definitions · 697 lines

This module proves that the elementary Lawrence–Krammer–Bigelow (LKB) matrices `TauCeti.BraidGroup.krammerMatrix` satisfy the distant-commutation and Artin braid relations and the universal cubic factorization `(K_i - I)(K_i + q I)(K_i - t q^2 I) = 0` over an arbitrary commutative ring, derives their explicit polynomial inverse for unit parameters `q, t : Rˣ`, and constructs the resulting `GL` and module representations `TauCeti.BraidGroup.krammerRep` and `TauCeti.BraidGroup.krammerModuleRep`.

**Main declarations**

- `TauCeti.BraidGroup.strandPair_rel_cases`: exhaustive case decomposition of a strictly ordered strand pair `(j, k)` relative to `{strand i, strandSucc i}`.
- `TauCeti.BraidGroup.krammerMatrix_mul_comm`, `TauCeti.BraidGroup.krammerMatrix_braid`: distant-commutation and Artin braid relations for `krammerMatrix` over arbitrary commutative rings.
- `TauCeti.BraidGroup.krammerMatrix_cubic`, `TauCeti.BraidGroup.krammerMatrix_pow_three`: universal cubic factorization `(K_i - I)(K_i + q I)(K_i - t q^2 I) = 0` and its expanded polynomial identity.
- `TauCeti.BraidGroup.krammerInvMatrix`, `TauCeti.BraidGroup.krammerMatrix_mul_krammerInvMatrix`, `TauCeti.BraidGroup.krammerInvMatrix_mul_krammerMatrix`, `TauCeti.BraidGroup.inv_krammerMatrix`, `TauCeti.BraidGroup.krammerGL`: explicit polynomial unit inverse and elementary `GL (StrandPair n) R` operators.
- `TauCeti.BraidGroup.krammerRep`, `TauCeti.BraidGroup.eq_krammerRep_of_sigma`, `TauCeti.BraidGroup.krammerModuleRep`: universal `GL` and module representations of `TauCeti.BraidGroup n`.

**Literature-linked results**

- *theorem, exact match* — Defines the inverse Krammer matrices, GL-valued braid generators, and the Lawrence-Krammer-Bigelow braid group representation. (4 declarations; Krammer 2002; Bigelow 2000; Lawrence 1990)
- *theorem, exact match* — Proves invertibility and far-commutativity / braid relations yielding the Lawrence-Krammer-Bigelow homomorphism. (5 declarations; Krammer 2002; Bigelow 2000)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid Groups are Linear*; [Bigelow 2000](https://doi.org/10.1090/s0894-0347-00-00361-1), *Braid groups are linear*; [Lawrence 1990](https://doi.org/10.1007/bf02097660), *Homological representations of the Hecke algebra*


### Strand-Inclusion Stability, Permutation Specialization, and Nontriviality Witnesses

`PaperLib.RepresentationTheory.Braid.LawrenceKrammer.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/LawrenceKrammer/Specialization.lean) · 10 public theorems · 1 definitions · 321 lines

This module establishes strand-inclusion equivariance and principal-submatrix stability of the Lawrence–Krammer–Bigelow (LKB) representation `TauCeti.BraidGroup.krammerRep` under `TauCeti.BraidGroup.castSuccHom`, proves that the specialization at `(q, t) = (1, 1)` recovers the permutation representation on `TauCeti.BraidGroup.StrandPair n`, and records concrete `[Nontrivial]` separation witnesses over `ℚ`.

**Main declarations**

- `BraidGroup.strandPairCastSuccLinearMap`, `BraidGroup.strandPairCastSuccLinearMap_injective`: injective `R`-linear pushforward along `StrandPair.castSucc`.
- `BraidGroup.krammerModuleRep_castSuccHom_comp`, `BraidGroup.submatrix_krammerRep_castSuccHom`: strand-inclusion equivariance and principal-submatrix stability under `castSuccHom n`.
- `BraidGroup.krammerRep_one_one_mulVec_single`, `BraidGroup.col_krammerRep_one_one`, `BraidGroup.krammerRep_one_one_apply`: permutation specialization of `krammerRep n 1 1` via `StrandPair.permAct (permHom n b)`.
- `BraidGroup.krammerRep_three_rat_sigma_zero_ne_one`, `BraidGroup.krammerRep_three_rat_sigma_zero_sq_ne_one`: concrete `[Nontrivial]` generator and pure-braid separation witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Defines the linear inclusion map on strand-pair free modules induced by adding an idle strand. (1 declaration; Krammer 2002; Kassel & Turaev 2008)
- *theorem, exact match* — Proves strand-inclusion equivariance, the (q, t) = (1, 1) symmetric-square specialization, and concrete nontriviality on B_3. (5 declarations; Krammer 2002; Bigelow 2000)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid Groups are Linear*; [Bigelow 2000](https://doi.org/10.1090/s0894-0347-00-00361-1), *Braid groups are linear*


### Squier's Sesquilinear Pairing and Formanek's Irreducibility Criterion for Reduced Burau Modules

`PaperLib.RepresentationTheory.Braid.SquierForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Braid/SquierForm.lean) · 64 public theorems · 8 definitions · 928 lines

On `n` strands (`m = n - 1`), assembling the Burau-column row pairings `reducedBurauColRow t j` as columns defines Craig C. Squier's tridiagonal pairing matrix `squierMatrix m t` (`H_m(t)`), whose radical `squierRadical m t` equals the `BraidGroup n`-fixed subspace and whose determinant is the cyclotomic sum `∑ k ∈ Finset.range (m + 1), t ^ k` over any commutative ring `R` without unit assumptions on `t`. Over any field `K` at `t : Kˣ`, every `BraidGroup n`-invariant subspace either equals `⊤` or lies in `squierRadical (n - 1) (t : K)`, yielding Edward Formanek's sharp irreducibility criterion in both the Burau-column and tail-coordinate models.

**Main declarations**

- `TauCeti.KnotTheory.squierMatrix`, `TauCeti.KnotTheory.squierRadical`, `TauCeti.KnotTheory.hermitianSquierMatrix`: Squier's tridiagonal matrix, its radical submodule, and its unitary-square-root Hermitian rescaling `s⁻¹ • squierMatrix m (s ^ 2)`.
- `TauCeti.KnotTheory.transpose_squierMatrix`, `TauCeti.KnotTheory.reducedBurauCol_transpose_mul_squierMatrix_mul`, `TauCeti.KnotTheory.isHermitian_hermitianSquierMatrix`, `TauCeti.KnotTheory.reducedBurauCol_conjTranspose_mul_hermitianSquierMatrix_mul`: reciprocal transpose symmetry, Squier's sesquilinear identity, and star-ring Hermitian unitarity.
- `TauCeti.KnotTheory.det_squierMatrix_succ_succ`, `TauCeti.KnotTheory.det_squierMatrix`, `TauCeti.KnotTheory.isUnit_squierMatrix_iff`: two-step recurrence, exact cyclotomic determinant, and invertibility criterion over arbitrary commutative rings.
- `TauCeti.KnotTheory.reducedBurauColRep`, `TauCeti.KnotTheory.reducedBurauColEquiv`, `TauCeti.KnotTheory.squierAdjointVec`, `TauCeti.KnotTheory.squierRadicalSubrep`, `TauCeti.KnotTheory.isSimpleModule_reducedBurauColRep_iff`, `TauCeti.KnotTheory.isSimpleModule_reducedBurau_iff`: module representation, tail-coordinate equivalence, universal adjoint vector, invariant subspace dichotomy, and sharp irreducibility.

**Literature-linked results**

- *theorem, exact match* — Defines Squier's sesquilinear pairing, its invariant radical, and the reduced Burau column representation. (6 declarations; Squier 1984; Formanek 1996; Burau 1935)
- *theorem, exact match* — Proves Formanek's irreducibility dichotomy for reduced Burau representations (irreducible iff 1 + t + ... + t^(n-1) != 0) via Squier's form. (5 declarations; Squier 1984; Formanek 1996)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Birman 1975](https://doi.org/10.1515/9781400881420), *Braids, Links, and Mapping Class Groups*; [Squier 1984](https://doi.org/10.1090/s0002-9939-1984-0727232-8), *The Burau Representation is Unitary*; [Formanek 1996](https://doi.org/10.1112/plms/s3-73.2.279), *Braid Group Representations of Low Degree*; [Burau 1935](https://doi.org/10.1007/bf02940722), *Über Zopfgruppen und gleichsinnig verdrillte Verkettungen*


