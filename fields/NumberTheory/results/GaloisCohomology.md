# Galois Cohomology

Area `PaperLib.NumberTheory.GaloisCohomology` of DeepMind's PaperLib: 10 modules, 459 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArchimedeanSignature` | 56 | Archimedean Involution Cohomology and Signature Euler Factors |
| `Basic` | 39 | Short Exact Sequences, Inflation–Restriction, Shapiro Coinduction, and Cyclic/Maschke Reductions |
| `BrauerTorsionSequence` | 45 | Global Brauer $n$-Torsion Reciprocity and $S$-Brauer Cardinality |
| `CharacterExactness` | 49 | Pontryagin Character Exactness, Annihilator Duality, and Nine-Term Cardinality Calculus |
| `Defs` | 52 | Low-Degree Galois Cohomology Invariants, Tate Local Duality, and Euler–Poincaré Classes |
| `DirectSum` | 50 | Isomorphism Invariance and Direct-Sum Decompositions in Galois Cohomology |
| `KummerSelmerCard` | 47 | Dirichlet $S$-Unit Power Indices and Unramified Kummer Cohomology Cardinality |
| `LocalField` | 28 | Local Galois Cohomology and Pro-$p$ Euler--Poincaré Bridges |
| `LocalTateBridge` | 48 | Pontryagin Local Tate Duality and the `p`-adic Euler--Poincaré Bridge |
| `TangentDimension` | 45 | Local Smooth Tangent Dimensions and Global Euler–Poincaré Specializations |

### Archimedean Involution Cohomology and Signature Euler Factors

`PaperLib.NumberTheory.GaloisCohomology.ArchimedeanSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/ArchimedeanSignature.lean) · 56 public theorems · 11 definitions · 825 lines

This module formalizes the local Tate cohomology of additive involutions modeling real-place Galois groups `Gal(ℂ/ℝ) ≃ ℤ/2ℤ`, proves that the real-place Herbrand quotient of any finite abelian module equals `1`, and establishes the archimedean signature cancellation and `𝔽_p`-defect formulas governing Tate's global Euler–Poincaré characteristic over an algebraic number field `F`.

**Main declarations**

- `GaloisCohomology.ArchimedeanSignature.IsInvolution`, `GaloisCohomology.ArchimedeanSignature.involutionFixed`, `GaloisCohomology.ArchimedeanSignature.normHom`, `GaloisCohomology.ArchimedeanSignature.diffHom`, `GaloisCohomology.ArchimedeanSignature.tateH0`, `GaloisCohomology.ArchimedeanSignature.tateH1`: additive involutions, fixed subgroups, norm and difference endomorphisms, and the two-periodic Tate cohomology quotients.
- `GaloisCohomology.ArchimedeanSignature.natCard_tateH0_eq_natCard_tateH1`, `GaloisCohomology.ArchimedeanSignature.natCard_tateH0_eq_one_of_odd`, `GaloisCohomology.ArchimedeanSignature.natCard_tateH1_eq_one_of_odd`, `GaloisCohomology.ArchimedeanSignature.natCard_involutionFixed_neg_zmod`: Herbrand quotient `= 1` for finite modules, odd-order vanishing, and explicit `gcd(n, 2)` evaluation for conjugation on `ZMod n`.
- `GaloisCohomology.ArchimedeanSignature.IsArchimedeanAction`, `GaloisCohomology.ArchimedeanSignature.archimedeanFixedProd`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio`, `GaloisCohomology.ArchimedeanSignature.archimedeanFixedProd_eq_realProd_mul`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_eq_realProd_div`: global archimedean fixed-point product, rational Euler–Poincaré factor, and cancellation of the `nrComplexPlaces F` factors against `Module.finrank ℚ F = nrRealPlaces F + 2 * nrComplexPlaces F`.
- `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_of_nrRealPlaces_eq_zero`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_refl`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_refl_eq_one_iff`, `GaloisCohomology.ArchimedeanSignature.muNArchimedeanAction`, `GaloisCohomology.ArchimedeanSignature.archimedeanFixedProd_muN`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_muN`: specializations to totally imaginary fields, trivial actions, and `μ_n`-conjugation actions.
- `GaloisCohomology.ArchimedeanSignature.finrank_archimedean_defect_eq`: additive `𝔽_p`-dimension signature defect formula over `ZMod p`.
- `nrRealPlaces_rat`, `nrComplexPlaces_rat`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_rat_refl_zmod3`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_rat_muN_three`, `GaloisCohomology.ArchimedeanSignature.tateArchimedeanEulerRatio_rat_muN_three_ne_refl`: signature of `ℚ` (`r₁ = 1, r₂ = 0`) and sharpness counterexample separating `μ₃`-conjugation (`1 / 3`) from the trivial action (`1`) on `ZMod 3`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Short Exact Sequences, Inflation–Restriction, Shapiro Coinduction, and Cyclic/Maschke Reductions

`PaperLib.NumberTheory.GaloisCohomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/Basic.lean) · 39 public theorems · 1 definitions · 838 lines

This module develops homological dévissage tools for low-degree group cohomology invariants, Tate local duality, and local and global Euler–Poincaré characteristic classes on canonical Mathlib representations `A : Rep k G`:

1. **Short exact sequences and $2$-out-of-$3$ closure**: finite-dimensionality of subobjects and quotients, vector-space dimension additivity, nine-term long-exact-sequence additivity of `GaloisCohomology.localEulerPoincareChar` when $H^2(G, X_2) \to H^2(G, X_3)$ is surjective (in particular when $H^3(G, X_1) = 0$), and full $2$-out-of-$3$ closure of `GaloisCohomology.SatisfiesLocalEulerPoincare`.
2. **Inflation–restriction in degree $1$**: finite-dimensionality of inflated cohomology and the exact-sequence dimension identity $\dim_k H^1(G / S, A^S) + \dim_k \mathrm{im}(\mathrm{res}) = \dim_k H^1(G, A)$.
3. **Frobenius reciprocity and Shapiro coinduction**: evaluation isomorphism $(\mathrm{Coind}_S^G A)^G \simeq_k A^S$, finite-index dimension scaling $\dim_k \mathrm{Coind}_S^G A = [G : S] \cdot \dim_k A$ via `TauCeti.Rep.coindSubtypeEquivPi`, Shapiro invariance of `GaloisCohomology.localEulerPoincareChar`, equivalence of `GaloisCohomology.SatisfiesTateLocalDuality`, and index-scaling equivalence of `GaloisCohomology.SatisfiesLocalEulerPoincare`.
4. **Finite-cyclic Herbrand cancellation and Maschke vanishing**: finite-dimensionality and odd/even positive cohomology dimension equality for finite cyclic groups, positive cohomology vanishing for finite groups of order invertible in $k$ via `groupCohomology.subsingleton_of_isUnit_natCard`, exactness of invariants via `TauCeti.Rep.shortExact_map_invariantsFunctor` and of archimedean defects, and extension closure of `GaloisCohomology.SatisfiesGlobalEulerPoincare`.

**Main declarations**

- `GaloisCohomology.finiteDimensional_X₁_of_shortExact`, `GaloisCohomology.finiteDimensional_X₃_of_shortExact`, `GaloisCohomology.finrank_rep_shortExact`, `GaloisCohomology.localEulerPoincareChar_shortExact_of_epi`, `GaloisCohomology.localEulerPoincareChar_shortExact_of_isZero_three`, `GaloisCohomology.satisfiesLocalEulerPoincare_shortExact_X₂`, `GaloisCohomology.satisfiesLocalEulerPoincare_shortExact_X₁`, `GaloisCohomology.satisfiesLocalEulerPoincare_shortExact_X₃`: short-exact finite-dimensionality, additivity, and $2$-out-of-$3$ closure for `SatisfiesLocalEulerPoincare`.
- `GaloisCohomology.finiteDimensional_groupCohomology_quotientToInvariants_one`, `GaloisCohomology.finrank_inf_add_finrank_range_res_eq`: degree-$1$ inflation–restriction finite-dimensionality and dimension formula.
- `GaloisCohomology.coindInvariantsLinearEquiv`, `GaloisCohomology.finiteDimensional_coind_iff`, `GaloisCohomology.finrank_coind`, `GaloisCohomology.localEulerPoincareChar_coind`, `GaloisCohomology.satisfiesTateLocalDuality_coind_iff`, `GaloisCohomology.satisfiesLocalEulerPoincare_coind_iff`: Frobenius reciprocity on invariants and Shapiro coinduction formulas.
- `GaloisCohomology.finiteDimensional_groupCohomology_of_finiteCyclic`, `GaloisCohomology.finrank_groupCohomology_odd_eq_even_of_finiteCyclic`, `GaloisCohomology.localEulerPoincareChar_eq_finrank_h0_of_finiteCyclic`: finite-cyclic Herbrand dimension cancellation.
- `GaloisCohomology.isZero_groupCohomology_succ_of_isUnit_natCard`, `GaloisCohomology.isZero_groupCohomology_succ_of_neZero_card`, `GaloisCohomology.finrank_invariants_shortExact_of_neZero_card`, `GaloisCohomology.signedArchimedeanDefect_shortExact_of_neZero_card`, `GaloisCohomology.archimedeanDefect_shortExact_of_neZero_card`, `GaloisCohomology.satisfiesGlobalEulerPoincare_shortExact_X₂_of_neZero_card`: Maschke coprime cohomology vanishing, archimedean defect additivity, and global Euler–Poincaré extension closure.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Global Brauer $n$-Torsion Reciprocity and $S$-Brauer Cardinality

`PaperLib.NumberTheory.GaloisCohomology.BrauerTorsionSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/BrauerTorsionSequence.lean) · 45 public theorems · 16 definitions · 1,099 lines

For an algebraic number field `F` and a nonzero natural number `n`, passing to `n`-torsion in the Albert--Brauer--Hasse--Noether exact sequence yields the degree-two global Poitou--Tate exact sequence for `μₙ` once the `n`-torsion of `AddCircle (1 : ℚ)` is identified with the Pontryagin character module `CharacterModule (ZMod n)`. Restricting further to global Brauer classes whose local invariants vanish at all finite places outside a finite set `S` produces a finite short exact sequence whenever `S` is nonempty, giving the exact closed-form cardinality of the `S`-supported `n`-torsion Brauer group `sBrauerTorsion F S n`.

**Main declarations**

- **Rational circle `n`-torsion, character duality, and local Brauer cardinalities**: `addCircleTorsionEquivZMod`, `addCircleTorsionEquivCharZMod`, `zmodEquivCharZMod`, `natCard_characterModule_zmod`, `finiteBrTorsionEquivZMod`, `natCard_torsionBy_br_adicCompletion`, `subsingleton_br_of_isComplex`, `natCard_torsionBy_br_of_isComplex`, `natCard_torsionBy_br_of_isReal`, `natCard_pi_infiniteBrTorsion`.
- **Global `n`-torsion Poitou--Tate degree-two exact sequence**: `globalBrTorsion`, `LocalBrTorsion`, `localBrTorsionIncl`, `brTorsionLoc`, `brTorsionSumToCharZMod`, `brTorsionLoc_injective`, `exact_brTorsionLoc_sum`, `brTorsionSumToCharZMod_surjective`.
- **`S`-supported `n`-torsion Brauer exact sequence and closed-form cardinality**: `sBrauerTorsion`, `sBrauerLoc`, `sBrauerSum`, `sBrauerLoc_injective`, `exact_sBrauerLoc_sBrauerSum`, `sBrauerSum_surjective_of_nonempty`, `natCard_sBrauerTorsion_mul`, `natCard_sBrauerTorsion`, `nonempty_primes_dividing_of_two_le`, `natCard_sBrauerTorsion_of_primes_dividing`.
- **Two-place Brauer witnesses and sharpness counterexamples**: `exists_distinct_finitePlaces`, `exists_twoPlaceBrauer`, `twoPlaceBrauerWitness`, `twoPlaceBrauerWitness_ne_zero`, `nontrivial_globalBrTorsion_two`, `partial_sum_ne_zero_of_punctured`, `not_surjective_sBrauerSum_empty_three`.
- Source outline: Following J. S. Milne (2006), *Arithmetic Duality Theorems*, 2nd ed., BookSurge, Ch. I, §4--§5, and J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Grundlehren 323, Springer, Ch. VIII, §1, §3, and §6.
- `\label{def:brauer-torsion-circle-char}`: `addCircleTorsionEquivZMod`, `addCircleTorsionEquivCharZMod`, `zmodEquivCharZMod`, `natCard_characterModule_zmod`.
- `\label{prop:brauer-torsion-local-card}`: `finiteBrTorsionEquivZMod`, `natCard_torsionBy_br_adicCompletion`, `subsingleton_br_of_isComplex`, `natCard_torsionBy_br_of_isComplex`, `natCard_torsionBy_br_of_isReal`, `natCard_pi_infiniteBrTorsion`.
- `\label{def:brauer-torsion-global-maps}`: `globalBrTorsion`, `LocalBrTorsion`, `localBrTorsionIncl`, `brTorsionLoc`, `brTorsionSumToCharZMod`.
- `\label{thm:brauer-torsion-global-exact}`: `brTorsionLoc_injective`, `exact_brTorsionLoc_sum`, `brTorsionSumToCharZMod_surjective`.
- `\label{def:brauer-torsion-s-supported}`: `sBrauerTorsion`, `sBrauerLoc`, `sBrauerSum`.
- `\label{thm:brauer-torsion-s-exact-card}`: `sBrauerLoc_injective`, `exact_sBrauerLoc_sBrauerSum`, `sBrauerSum_surjective_of_nonempty`, `natCard_sBrauerTorsion_mul`, `natCard_sBrauerTorsion`.
- `\label{prop:brauer-torsion-primes-dividing}`: `nonempty_primes_dividing_of_two_le`, `natCard_sBrauerTorsion_of_primes_dividing`.
- `\label{prop:brauer-torsion-witness-sharpness}`: `exists_twoPlaceBrauer`, `twoPlaceBrauerWitness`, `twoPlaceBrauerWitness_ne_zero`, `exists_distinct_finitePlaces`, `nontrivial_globalBrTorsion_two`, `partial_sum_ne_zero_of_punctured`, `not_surjective_sBrauerSum_empty_three`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Pontryagin Character Exactness, Annihilator Duality, and Nine-Term Cardinality Calculus

`PaperLib.NumberTheory.GaloisCohomology.CharacterExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/CharacterExactness.lean) · 49 public theorems · 15 definitions · 881 lines

This module develops contravariant Pontryagin character duality with values in `ℚ ⧸ ℤ` (`AddCircle (1 : ℚ)`) on discrete abelian groups (`CharacterModule M`) inside `namespace GaloisCohomology.CharacterExactness`, building on `TauCeti.Algebra.Module.CharacterModule` and `TauCeti.GroupTheory.Index.Exact`.

**Main declarations**

- `GaloisCohomology.CharacterExactness.dualHom`, `injective_iff_dual_surjective`, `surjective_iff_dual_injective`, `bijective_iff_dual_bijective`, `exact_iff_dual_exact`, `linearMap_exact_iff_dual_exact`: contravariant character duality and unconditional faithful exactness on discrete abelian groups and `R`-modules.
- `GaloisCohomology.CharacterExactness.bidualAddEquiv`, `orthogonalSubgroup`, `quotientDualAddEquiv`, `subgroupDualAddEquiv`, `comap_eval_orthogonal_orthogonal`, `orthogonal_orthogonal_eq_map_eval`, `natCard_mul_natCard_orthogonal`, `kerDualAddEquiv`: finite Pontryagin biduality, orthogonal annihilators, and kernel-cokernel duality.
- `GaloisCohomology.CharacterExactness.NineTermExact`, `nineTermExact_iff_dual`, `nineTerm_natCard_alternating`, `natCard_quotient_nsmul_eq_natCard_torsion`: nine-term exactness reversal, alternating cardinality identity, and finite `n`-cotorsion order.
- `GaloisCohomology.CharacterExactness.intDualAddEquiv`, `not_surjective_eval_int`, `nineTermExact_zmod_two_six_three`, `nineTermExact_zmod_three_six_two`: sharpness on `ℤ` and concrete non-vacuity witnesses on `ZMod 2`, `ZMod 3`, and `ZMod 6`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Low-Degree Galois Cohomology Invariants, Tate Local Duality, and Euler–Poincaré Classes

`PaperLib.NumberTheory.GaloisCohomology.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/Defs.lean) · 52 public theorems · 13 definitions · 920 lines

This module defines low-degree homological invariants, exact-sequence $1$-cocycle rank-nullity identities, Tate local duality, archimedean defects, and local and global Euler–Poincaré characteristic classes on canonical Mathlib group representations `A : Rep k G` and their group cohomology spaces `groupCohomology A i` ($i = 0, 1, 2$). All three `Prop`-valued mixin classes (`GaloisCohomology.SatisfiesTateLocalDuality`, `GaloisCohomology.SatisfiesLocalEulerPoincare`, and `GaloisCohomology.SatisfiesGlobalEulerPoincare`) carry explicit `FiniteDimensional` guards so that infinite-dimensional spaces (where `Module.finrank` defaults to `0`) cannot vacuously satisfy dimension identities.

**Main declarations**

- `GaloisCohomology.localEulerPoincareChar`, `GaloisCohomology.expectedLocalH1Dim`, `GaloisCohomology.cocycleOneFormula`: integer Euler–Poincaré and $1$-cocycle dimension invariants of `A : Rep k G`.
- `GaloisCohomology.finiteDimensional_groupCohomology_one_of_cocycles₁`, `GaloisCohomology.finiteDimensional_coboundaries₁_of_cocycles₁`, `GaloisCohomology.finiteDimensional_groupCohomology_zero_of_finiteDimensional`, `GaloisCohomology.finiteDimensional_coboundaries₁_of_finiteDimensional_V`, `GaloisCohomology.finrank_groupCohomology_zero_eq_finrank_invariants`, `GaloisCohomology.finrank_coboundaries₁_add_finrank_groupCohomology_zero`, `GaloisCohomology.finrank_groupCohomology_one_add_finrank_coboundaries₁`, `GaloisCohomology.finrank_cocycles₁_add_finrank_groupCohomology_zero`, `GaloisCohomology.natCast_finrank_cocycles₁_eq_cocycleOneFormula`: low-degree finite-dimensionality and rank-nullity identities for $0 \to H^0(G, A) \to A \to Z^1(G, A) \to H^1(G, A) \to 0$.
- `GaloisCohomology.SatisfiesTateLocalDuality`, `GaloisCohomology.SatisfiesLocalEulerPoincare`: finite-dimensionality-guarded `Prop` mixin classes for Tate local duality and Tate's local Euler–Poincaré characteristic formula.
- `GaloisCohomology.signedArchimedeanDefect`, `GaloisCohomology.archimedeanDefect`, `GaloisCohomology.natCast_archimedeanDefect`, `GaloisCohomology.SatisfiesGlobalEulerPoincare`: archimedean local invariant defects along a decomposition homomorphism `f : Gv →* G` and the finite-dimensionality-guarded global Euler–Poincaré characteristic mixin class.
- `GaloisCohomology.exists_nontrivial_satisfiesTateLocalDuality`, `GaloisCohomology.exists_nontrivial_not_satisfiesTateLocalDuality`, `GaloisCohomology.exists_nontrivial_satisfiesLocalEulerPoincare`, `GaloisCohomology.exists_nontrivial_not_satisfiesLocalEulerPoincare`, `GaloisCohomology.exists_nontrivial_satisfiesGlobalEulerPoincare`, `GaloisCohomology.exists_nontrivial_not_satisfiesGlobalEulerPoincare`: nontrivial positive and negative finite-group representation witnesses over finite prime fields.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Milne 1987](https://openalex.org/W3144374870), *Arithmetic Duality Theorems*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*


### Isomorphism Invariance and Direct-Sum Decompositions in Galois Cohomology

`PaperLib.NumberTheory.GaloisCohomology.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/DirectSum.lean) · 50 public theorems · 6 definitions · 772 lines

This module establishes equivariant isomorphism invariance and binary direct-sum decompositions for low-degree group cohomology invariants, Tate local duality, archimedean defects, and local and global Euler–Poincaré characteristic classes on `Rep k G`:

1. **Isomorphism equivalences and product decompositions over commutative rings**: over any commutative ring `k`, any isomorphism `e : A ≅ B` in `Rep k G` induces $k$-linear equivalences on inhomogeneous $1$-cocycles and $1$-coboundaries (`GaloisCohomology.cocycles₁LinearEquivOfIso`, `GaloisCohomology.coboundaries₁LinearEquivOfIso`, complementing Mathlib's functorial isomorphisms on $G$-invariants, pulled-back invariants, and degree-$n$ group cohomology via `Rep.invariantsFunctor`, `Rep.resFunctor`, and `groupCohomology.functor`). For Mathlib's concrete binary biproduct `(Rep.binaryBicone A B).pt` on $A \times B$ equipped with the diagonal $G$-action `A.ρ.prod B.ρ`, coordinatewise projection and inclusion define canonical $k$-linear product equivalences on $G$-invariants (`GaloisCohomology.invariantsProdLinearEquiv`), $f$-pulled-back invariants (`GaloisCohomology.compInvariantsProdLinearEquiv`), $1$-cocycles (`GaloisCohomology.cocycles₁ProdLinearEquiv`), and $1$-coboundaries (`GaloisCohomology.coboundaries₁ProdLinearEquiv`), alongside `TauCeti`'s degree-$n$ group cohomology biproduct equivalence `CategoryTheory.Limits.BinaryBicone.IsBilimit.groupCohomologyProdEquiv` applied to `Rep.binaryBiconeIsBilimit A B`.
2. **Isomorphism invariance over fields**: over any field `k`, any isomorphism `e : A ≅ B` in `Rep k G` preserves all five low-degree Euler–Poincaré and archimedean invariants and preserves `GaloisCohomology.SatisfiesTateLocalDuality`, `GaloisCohomology.SatisfiesLocalEulerPoincare`, and `GaloisCohomology.SatisfiesGlobalEulerPoincare`.
3. **Finite-dimensionality, dimension additivity, and direct-sum closure**: over any field `k`, each associated space on `(Rep.binaryBicone A B).pt` is finite-dimensional over $k$ if and only if its summands for $A$ and $B$ are both finite-dimensional over $k$, all constituent dimensions and all five homological invariants decompose additively on `(Rep.binaryBicone A B).pt`, and all three `FiniteDimensional`-guarded homological classes are closed under `(Rep.binaryBicone A B).pt`.

**Main declarations**

- `GaloisCohomology.cocycles₁LinearEquivOfIso`, `GaloisCohomology.coboundaries₁LinearEquivOfIso`: $k$-linear equivalences on $Z^1(G, -)$ and $B^1(G, -)$ induced by an isomorphism in `Rep k G` over any commutative ring `k`.
- `GaloisCohomology.invariantsProdLinearEquiv`, `GaloisCohomology.compInvariantsProdLinearEquiv`, `GaloisCohomology.cocycles₁ProdLinearEquiv`, `GaloisCohomology.coboundaries₁ProdLinearEquiv`: canonical $k$-linear product equivalences on `(Rep.binaryBicone A B).pt` for invariants, pulled-back invariants, $1$-cocycles, and $1$-coboundaries over any commutative ring `k`.
- `GaloisCohomology.localEulerPoincareChar_congr`, `GaloisCohomology.expectedLocalH1Dim_congr`, `GaloisCohomology.cocycleOneFormula_congr`, `GaloisCohomology.signedArchimedeanDefect_congr`, `GaloisCohomology.archimedeanDefect_congr`, `GaloisCohomology.satisfiesTateLocalDuality_congr`, `GaloisCohomology.satisfiesLocalEulerPoincare_congr`, `GaloisCohomology.satisfiesGlobalEulerPoincare_congr`: isomorphism invariance of all low-degree invariants and Euler–Poincaré / Tate duality classes.
- `GaloisCohomology.finiteDimensional_binaryBicone_V_iff`, `GaloisCohomology.finiteDimensional_groupCohomology_binaryBicone_iff`, `GaloisCohomology.localEulerPoincareChar_binaryBicone`, `GaloisCohomology.expectedLocalH1Dim_binaryBicone`, `GaloisCohomology.cocycleOneFormula_binaryBicone`, `GaloisCohomology.signedArchimedeanDefect_binaryBicone`, `GaloisCohomology.archimedeanDefect_binaryBicone`, `GaloisCohomology.satisfiesTateLocalDuality_binaryBicone`, `GaloisCohomology.satisfiesLocalEulerPoincare_binaryBicone`, `GaloisCohomology.satisfiesGlobalEulerPoincare_binaryBicone`: direct-sum finite-dimensionality characterizations, invariant additivity, and class closure on `(Rep.binaryBicone A B).pt`.

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Dirichlet $S$-Unit Power Indices and Unramified Kummer Cohomology Cardinality

`PaperLib.NumberTheory.GaloisCohomology.KummerSelmerCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/KummerSelmerCard.lean) · 47 public theorems · 6 definitions · 848 lines

For any algebraic number field `F` with ring of integers `𝓞 F`, any finite set `S : Finset (HeightOneSpectrum (𝓞 F))` of height-one primes, and any nonzero natural number `n`, this module establishes the unconditional `$n$-th power index` of the `$S$-unit` group `((S : Set (HeightOneSpectrum (𝓞 F))).unit F)` without assuming `HasEnoughRootsOfUnity F n`, deduces the exact cardinality of the number-field Selmer group `F(S, n)` and of the unramified Kummer cohomology subgroup `H¹_{ur ∉ S}(G_F, μₙ)` when `S` contains all places dividing `n`, and evaluates these invariants explicitly over `ℚ` to exhibit strict growth under prime enlargement.

**Main declarations**

- `GaloisCohomology.KummerSelmer.one_le_card_infinitePlace`, `GaloisCohomology.KummerSelmer.one_le_card_add_card_infinitePlace`: unconditional positivity of infinite places and total `$S$-places` for any number field.
- `GaloisCohomology.KummerSelmer.kerPowSUnitsMulEquivRootsOfUnity`, `GaloisCohomology.KummerSelmer.sUnitsRootsOfUnityMulEquiv`, `GaloisCohomology.KummerSelmer.finrank_sUnits_eq`: explicit `$S$-unit` torsion isomorphisms and free `ℤ`-rank `S.card + Fintype.card (InfinitePlace F) - 1`.
- `GaloisCohomology.KummerSelmer.index_pow_sUnits_numberField`, `GaloisCohomology.KummerSelmer.natCard_sUnits_quotient_pow_numberField`, `GaloisCohomology.KummerSelmer.relIndex_pow_sUnits_numberField`: unconditional `$n$-th` power index of the `$S$-units`.
- `GaloisCohomology.KummerSelmer.finite_sClassGroup`, `GaloisCohomology.KummerSelmer.natCard_sClassGroup_quotient_pow_eq_ker`, `GaloisCohomology.KummerSelmer.natCard_selmerGroup_numberField`: `$S$-class` group finiteness, cokernel-kernel cardinality identity, and exact Selmer group order.
- `GaloisCohomology.KummerSelmer.unramifiedOutsideKummerAddEquiv`, `GaloisCohomology.KummerSelmer.unramifiedOutsideKummerCohomology_eq_of_embeddings`, `GaloisCohomology.KummerSelmer.natCard_unramifiedOutsideKummerCohomology`: explicit Kummer-Selmer cohomology isomorphism, embedding invariance, and exact order of `H¹_{ur ∉ S}(G_F, μₙ)`.
- `GaloisCohomology.KummerSelmer.subsingleton_classGroup_rat`, `GaloisCohomology.KummerSelmer.natCard_classGroup_rat`, `GaloisCohomology.KummerSelmer.natCard_selmerGroup_rat_two`, `GaloisCohomology.KummerSelmer.natCard_selmerGroup_rat_empty_two`, `GaloisCohomology.KummerSelmer.natCard_selmerGroup_rat_singleton_two`, `GaloisCohomology.KummerSelmer.natCard_selmerGroup_rat_empty_lt_singleton`, `GaloisCohomology.KummerSelmer.ratPrimeTwo`, `GaloisCohomology.KummerSelmer.ratPrimeThree`, `GaloisCohomology.KummerSelmer.natCard_unramifiedOutsideKummerCohomology_rat_primeTwo_two`, `GaloisCohomology.KummerSelmer.natCard_unramifiedOutsideKummerCohomology_rat_pair_two`: rational evaluations and strict prime-enlargement growth.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Local Galois Cohomology and Pro-$p$ Euler--Poincaré Bridges

`PaperLib.NumberTheory.GaloisCohomology.LocalField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/LocalField.lean) · 28 public theorems · 2 definitions · 462 lines

This module defines the continuous three-term Euler--Poincaré characteristic and expected degree-one dimension invariants on topological group representations `TopRep k G`, and bridges them to `TauCeti`'s continuous Galois cohomology of $p$-adic local fields and topologically finitely generated profinite pro-$p$ groups:

1. **Continuous Euler--Poincaré invariants**: `GaloisCohomology.contLocalEulerPoincareChar` and `GaloisCohomology.expectedContLocalH1Dim`, with evaluation lemmas, algebraic bridge `GaloisCohomology.expectedContLocalH1Dim_sub_natCast_finrank_one`, and isomorphism invariance along `e : A ≅ B` in `TopRep k G`.
2. **$p$-adic local field continuous Galois cohomology**: finiteness in degrees `i ≤ 2`, Tate's additive local Euler--Poincaré formula for finite smooth discrete $\mathbb{F}_p$-representations, the `H² = 0` specialization, and explicit `H¹` and Euler--Poincaré evaluations for trivial $\mathbb{F}_p$-coefficients across presence or absence of primitive $p$-th roots of unity.
3. **Profinite pro-$p$ open-subgroup scaling**: finite-dimensionality of `Hⁱ(G, 𝔽_p)` and `Hⁱ(U, 𝔽_p)`, two-term reductions when `cd_p G ≤ 1`, and index multiplicativity of `contLocalEulerPoincareChar` on open subgroups under `cd_p G ≤ 2` (with finite `H²(G, 𝔽_p)`) and unconditionally under `cd_p G ≤ 1`.

**Main declarations**

- `GaloisCohomology.contLocalEulerPoincareChar`: continuous three-term alternating dimension sum in $\mathbb{Z}$.
- `GaloisCohomology.expectedContLocalH1Dim`: expected local degree-one cohomology dimension in $\mathbb{Z}$.
- `GaloisCohomology.expectedContLocalH1Dim_sub_natCast_finrank_one`: algebraic identity linking `expectedContLocalH1Dim`, $\dim_k H^1_{\mathrm{cont}}(G, A)$, and `contLocalEulerPoincareChar`.
- `GaloisCohomology.contLocalEulerPoincareChar_congr`, `GaloisCohomology.expectedContLocalH1Dim_congr`: invariance along `TopRep` isomorphisms.
- `GaloisCohomology.finiteDimensional_continuousCohomology_galRep_fp`: finite-dimensionality of `H^i(G_F, A)` for `i ≤ 2` over a nonarchimedean local field `F` in which `p ≠ 0`.
- `GaloisCohomology.natCast_finrank_continuousCohomology_one_galRep_fp`, `GaloisCohomology.contLocalEulerPoincareChar_galRep_fp`, `GaloisCohomology.finrank_continuousCohomology_one_galRep_fp_of_subsingleton_two`: Tate's local Euler--Poincaré dimension formulas over a finite compatible extension of `ℚ_[p]`.
- `GaloisCohomology.expectedContLocalH1Dim_trivialFp_localField`, `GaloisCohomology.expectedContLocalH1Dim_trivialFp_localField_of_not_mu`, `GaloisCohomology.expectedContLocalH1Dim_trivialFp_localField_of_isPrimitiveRoot`, `GaloisCohomology.natCast_finrank_cohomFp_one_eq_expectedContLocalH1Dim`, `GaloisCohomology.natCast_finrank_cohomFp_one_eq_expectedContLocalH1Dim_of_not_mu`, `GaloisCohomology.natCast_finrank_cohomFp_one_eq_of_isPrimitiveRoot`, `GaloisCohomology.contLocalEulerPoincareChar_trivialFp_localField`, `GaloisCohomology.contLocalEulerPoincareChar_trivialFp_padic`: trivial $\mathbb{F}_p$-coefficient `H¹` and Euler--Poincaré evaluations over $p$-adic local fields.
- `GaloisCohomology.finiteDimensional_cohomFp_of_le_one`, `GaloisCohomology.finiteDimensional_cohomFp_openSubgroup_of_le_one`, `GaloisCohomology.finiteDimensional_cohomFp_of_le_two`, `GaloisCohomology.finiteDimensional_cohomFp_openSubgroup_of_le_two`, `GaloisCohomology.subsingleton_cohomFp_two_openSubgroup_of_cd_le_one`, `GaloisCohomology.contLocalEulerPoincareChar_trivialFp_eq_twoTerm_of_cd_le_one`, `GaloisCohomology.contLocalEulerPoincareChar_openSubgroup_eq_twoTerm_of_cd_le_one`, `GaloisCohomology.contLocalEulerPoincareChar_trivialFp_openSubgroup`, `GaloisCohomology.contLocalEulerPoincareChar_trivialFp_openSubgroup_of_cd_le_one`: finite-dimensionality, two-term reductions, and open-subgroup multiplicativity of `contLocalEulerPoincareChar` for topologically finitely generated pro-$p$ groups.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Milne 1987](https://openalex.org/W3144374870), *Arithmetic Duality Theorems*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Pontryagin Local Tate Duality and the `p`-adic Euler--Poincaré Bridge

`PaperLib.NumberTheory.GaloisCohomology.LocalTateBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/LocalTateBridge.lean) · 48 public theorems · 18 definitions · 933 lines

This module bridges local Galois cohomology with `ZMod n` coefficients (`TauCeti.ClassFieldTheory`) to Pontryagin character modules `CharacterModule H = (H →+ AddCircle (1 : ℚ))` and global finite-place Euler--Poincaré product formulas required by global arithmetic duality theorems:

- `range_toRatAddCircle`, `zmodHomAddEquivCharacterModule`, `zmodModuleHomAddEquivCharacterModule`: for `n ≠ 0` and any abelian group `H` killed by `n`, `(H →+ ZMod n) ≃+ CharacterModule H`.
- `localTateCharPairing`, `localTateCharAddEquiv`, `localTateCharFlipAddEquiv`, `localTateCharMixedAddEquiv`, `localTateCharMixedFlipAddEquiv`, and `natCard_continuousCohomology_tateDual`: Pontryagin local Tate duality in degrees `i + j = 2`.
- `localEulerPoincareRatio`, `localEulerPoincareRatio_eq`, `localEulerPoincareRatio_eq_one_of_coprime`, `prod_local_padic_factors_eq_inv_pow`, and `prod_localEulerPoincareRatio_eq_inv_natCard_pow`.
- `padicTrivialRep`, `padicTrivialPontryaginEquiv`, `padicMuNPontryaginEquiv`, and sharpness `localEulerPoincareRatio_padicTrivialRep_self_ne_one` contrasted with `localEulerPoincareRatio_padicTrivialRep_of_prime_ne`.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_range_toRatAddCircle_iff`, `range_toRatAddCircle`, `zmodHomToCharacterModule`, `zmodHomToCharacterModule_apply`, `zmodHomToCharacterModule_injective`, `zmodHomToCharacterModule_bijective`, `zmodHomAddEquivCharacterModule`, `zmodHomAddEquivCharacterModule_apply`, `zmodHomAddEquivCharacterModule_symm_toRatAddCircle`, `zmodModuleHomAddEquivCharacterModule`, `zmodModuleHomAddEquivCharacterModule_apply`, `natCard_characterModule_of_nsmul_eq_zero`, `natCard_characterModule_zmodModule`, `exists_characterModule_apply_ne_zero`, `zmodSelfCharacterEquiv`, `zmodProdCharacterEquiv`, `natCard_characterModule_zmod_producers`, `localTateCharPairing`, `localTateCharPairing_apply`, `localTateCharPairing_tateDualMap`, `localTateCharPairing_h2MuEquivZMod_eq_invMap`, `localTateZModAddEquiv`, `localTateZModFlipAddEquiv`, `localTateCharAddEquiv`, `localTateCharAddEquiv_apply`, `localTateCharFlipAddEquiv`, `localTateCharFlipAddEquiv_apply`, `localTateCharPairing_eq_zero_left`, `localTateCharPairing_eq_zero_right`, `natCard_continuousCohomology_tateDual`, `natCard_continuousCohomology_one_tateDual`, `isUnit_natCast_of_finitePadicExtension`, `localTateCharMixedAddEquiv`, `localTateCharMixedAddEquiv_apply`, `localTateCharMixedFlipAddEquiv`, `localTateCharMixedFlipAddEquiv_apply`, `localTateCharPairing_eq_zero_left_mixed`, `localTateCharPairing_eq_zero_right_mixed`, `natCard_continuousCohomology_tateDual_mixed`, `localEulerPoincareRatio` …

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Local Smooth Tangent Dimensions and Global Euler–Poincaré Specializations

`PaperLib.NumberTheory.GaloisCohomology.TangentDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaloisCohomology/TangentDimension.lean) · 45 public theorems · 4 definitions · 664 lines

This module establishes closed-form low-degree cohomology and $1$-cocycle dimension formulas for $k$-linear group representations `A : Rep k G` satisfying the Tate local duality, local Euler–Poincaré, and global Euler–Poincaré conditions from `PaperLib.NumberTheory.GaloisCohomology.Defs`, together with their local and global adjoint specializations:

1. **Local smooth $1$-cocycle dimensions**: solving the local Euler–Poincaré relation for $\dim_k H^1(G, A)$ (`GaloisCohomology.natCast_finrank_groupCohomology_one_eq`), cancelling $\dim_k H^0(G, A)$ in $z^1(G, A) - \dim_k H^2(G, A) = (\dim_k A)(1 + d_v)$ (`GaloisCohomology.cocycleOneFormula_sub_h2_eq`), vanishing of $H^2(G, A)$ when $(A_{\mathrm{dual}})^G = 0$, and the unobstructed $1$-cocycle dimension formula $\dim_k Z^1(G, A) = (\dim_k A)(1 + d_v)$ (`GaloisCohomology.finrank_cocycles₁_eq_of_dual_invariants_eq_zero`, `GaloisCohomology.finrank_cocycles₁_eq_of_dual_invariants_eq_bot`).
2. **Local full and traceless adjoint specializations**: `GaloisCohomology.localAdjointZ1Dim` and `GaloisCohomology.localTracelessAdjointZ1Dim`, the determinant splitting identity `GaloisCohomology.localTracelessAdjointZ1Dim_add_one_add_eq`, truncation-free $\mathbb{Z}$-cast expansion `GaloisCohomology.natCast_localTracelessAdjointZ1Dim`, and $1$-cocycle dimension specializations for $\dim_k A = n^2$ and $\dim_k A = n^2 - 1$ ($n \ge 1$).
3. **Global Euler–Poincaré differences and polarized/Hilbert specializations**: vanishing-$H^0$ difference formulas (`GaloisCohomology.h1_sub_h2_eq_of_h0_eq_zero`, `GaloisCohomology.h1_sub_h2_eq_signedArchimedeanDefect_of_h0_eq_zero`, `GaloisCohomology.h1_sub_h2_eq_archimedeanDefect_of_h0_eq_zero`), consecutive binomial and triangular sum identities (`Nat.choose_two_add_mul_succ_div_two`, `Nat.choose_two_add_choose_succ_two`, `Int.two_mul_mul_sub_one_ediv_two`, `Int.mul_sub_one_ediv_two_add_mul_add_one_ediv_two`), and the global Euler–Poincaré difference invariants `GaloisCohomology.polarizedAdjointEulerPoincareDiff` and `GaloisCohomology.hilbertAdjointEulerPoincareDiff` with their representation specializations.

**Main declarations**

- `GaloisCohomology.natCast_finrank_groupCohomology_one_eq`, `GaloisCohomology.cocycleOneFormula_sub_h2_eq`, `GaloisCohomology.finrank_groupCohomology_two_eq_zero_of_dual_invariants_eq_zero`, `GaloisCohomology.subsingleton_groupCohomology_two_of_dual_invariants_eq_bot`, `GaloisCohomology.isZero_groupCohomology_two_of_dual_invariants_eq_bot`, `GaloisCohomology.natCast_finrank_cocycles₁_eq_of_dual_invariants_eq_zero`, `GaloisCohomology.finrank_cocycles₁_eq_of_dual_invariants_eq_bot`: local smooth $1$-cocycle dimension formulas.
- `GaloisCohomology.localAdjointZ1Dim`, `GaloisCohomology.localTracelessAdjointZ1Dim`, `GaloisCohomology.localTracelessAdjointZ1Dim_add_one_add_eq`, `GaloisCohomology.natCast_localTracelessAdjointZ1Dim`, `GaloisCohomology.finrank_cocycles₁_eq_localAdjointZ1Dim`, `GaloisCohomology.finrank_cocycles₁_eq_localTracelessAdjointZ1Dim`, `GaloisCohomology.natCast_finrank_cocycles₁_eq_localTracelessAdjointZ1Dim_int`: full and traceless adjoint local $1$-cocycle dimensions and specializations.
- `GaloisCohomology.h1_sub_h2_eq_of_h0_eq_zero`, `GaloisCohomology.h1_sub_h2_eq_signedArchimedeanDefect_of_h0_eq_zero`, `GaloisCohomology.h1_sub_h2_eq_archimedeanDefect_of_h0_eq_zero`: global Euler–Poincaré differences when $H^0(G, A) = 0$.
- `Nat.choose_two_add_choose_succ_two`, `Int.mul_sub_one_ediv_two_add_mul_add_one_ediv_two`: consecutive binomial and halved-product sum identities in $\mathbb{N}$ and $\mathbb{Z}$ extending `Nat.choose_two_add_mul_succ_div_two` and `Int.two_mul_mul_sub_one_ediv_two`.
- `GaloisCohomology.polarizedAdjointEulerPoincareDiff`, `GaloisCohomology.hilbertAdjointEulerPoincareDiff`, `GaloisCohomology.h1_sub_h2_eq_polarizedAdjointEulerPoincareDiff`, `GaloisCohomology.h1_sub_h2_eq_hilbertAdjointEulerPoincareDiff`: polarized and Hilbert modular adjoint global Euler–Poincaré differences and specializations.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Milne 1987](https://openalex.org/W3144374870), *Arithmetic Duality Theorems*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Wiles 1995](https://doi.org/10.2307/2118559), *Modular Elliptic Curves and Fermat's Last Theorem*


