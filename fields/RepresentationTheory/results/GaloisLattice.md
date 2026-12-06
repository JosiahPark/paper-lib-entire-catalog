# Galois Lattice

Area `PaperLib.RepresentationTheory.GaloisLattice` of DeepMind's PaperLib: 7 modules, 319 public theorems, 121 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Category` | 51 | Categorical Closure, Splitting Criteria, and Weil Restriction of Galois Lattices |
| `Flasque` | 91 | Flasque and Coflasque Lattices, Endo–Miyata Resolutions, and Voskresenskiĭ Similarity |
| `KleinFour` | 26 | Lyndon's Relation Lattice over the Klein Four-Group |
| `OrderTwo` | 12 | Order-Two Permutation Rigidity and the Integral Sign Lattice |
| `Permutation` | 105 | Permutation, Invertible, Augmentation, and Chevalley Norm-Quotient Lattices |
| `PontryaginDuality` | 18 | Contragredient Pontryagin Duality for Tate and Group Cohomology |
| `SylowDescent` | 16 | Contragredient Induction Duality, Mackey Stability, Sylow Descent, and Endo–Miyata Covers |

### Categorical Closure, Splitting Criteria, and Weil Restriction of Galois Lattices

`PaperLib.RepresentationTheory.GaloisLattice.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/Category.lean) · 51 public theorems · 39 definitions · 1,029 lines

Categorical closure, saturated subrepresentations and torsion-free quotients, splitting criteria, base change, Weil restriction, and quadratic non-split separation witnesses for integral Galois lattices (`galoisLatticeProperty` and `GaloisLatticeCat`) over an arbitrary field `k`.

**Main declarations**

- `TauCeti.galoisLatticeProperty_iff_isOpen_ker`: open-kernel characterization of Galois lattices.
- `TauCeti.GaloisLatticeCat.trivial`, `TauCeti.GaloisLatticeCat.IsSplit`, `TauCeti.GaloisLatticeCat.ofMulAction`: trivial, split, and permutation Galois lattices.
- `TauCeti.GaloisLatticeCat.prod`, `TauCeti.GaloisLatticeCat.tensor`, `TauCeti.GaloisLatticeCat.linHom`, `TauCeti.GaloisLatticeCat.dualTensorHomIso`: direct sums, tensor products, internal homomorphisms, rank formulas, and contragredient contraction.
- `Subrepresentation.IsSaturated`, `TauCeti.GaloisLatticeCat.subrepresentation`, `TauCeti.GaloisLatticeCat.quotient`, `TauCeti.galoisLatticeProperty_quotient_iff_isSaturated`: saturated subrepresentations, quotient Galois lattices, `ℤ`-splitting, and rank additivity.
- `TauCeti.GaloisLatticeCat.resOfContinuous`, `TauCeti.GaloisLatticeCat.baseChange`, `TauCeti.GaloisLatticeCat.isSplit_resOfContinuous_separableActionField`: base change along continuous Galois maps and finite Galois trivialization over `separableActionField M`.
- `TauCeti.GaloisLatticeCat.weilRestrictionCoind`, `TauCeti.GaloisLatticeCat.weilRestrictionInd`, `TauCeti.GaloisLatticeCat.weilRestrictionIndCoindIso`, `TauCeti.GaloisLatticeCat.weilRestrictionExtension`: Weil restriction along open subgroups and finite separable extensions.
- `TauCeti.GaloisLatticeCat.quadImagLattice`, `TauCeti.GaloisLatticeCat.not_isSplit_quadImagLattice`, `TauCeti.GaloisLatticeCat.isSplit_baseChange_quadImagLattice`: rank-`1` quadratic Galois lattice over `ℚ` attached to `X ^ 2 + 1`, non-split over `ℚ` and split over `ℚ⟮i⟯`.

**Literature-linked results**

- *theorem, close match* — Open-kernel characterization of Galois lattices, equivalence between quotient torsion-freeness and saturation, finite Galois splitting over `separableActionField`, `Ind ≅ Coind` for open subgroups, and rank formula `rk(Res_{L/k} N) = [L : k] rk(N)`. (58 declarations; Voskresenskiĭ 2011; Colliot-Thélène & Sansuc 1977)

**Sources**: [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*


### Flasque and Coflasque Lattices, Endo–Miyata Resolutions, and Voskresenskiĭ Similarity

`PaperLib.RepresentationTheory.GaloisLattice.Flasque` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/Flasque.lean) · 91 public theorems · 11 definitions · 1,138 lines

Flasque, coflasque, cohomologically trivial, and stably permutation integral `G`-lattices (`Rep ℤ G`), contragredient exchange, Nakayama–Rim projectivity, Mackey closure, Sylow detection, equivariant splitting, Endo–Miyata resolutions, Schanuel uniqueness, Voskresenskiĭ invariance, order-two Reiner rigidity, and Lyndon's Klein-four separation.

**Main declarations**

- `Rep.IsFlasqueLattice`, `Rep.IsCoflasqueLattice`, `Rep.IsCohomologicallyTrivialLattice`, `Rep.IsFlasqueResolution`, `Rep.IsCoflasqueResolution`, `Rep.IsPermutationSimilar`, `Rep.IsStablyPermutationLattice`, `Rep.isCohomologicallyTrivialLattice_iff_projective`, `Rep.isFlasqueLattice_iff_sylow`, `Rep.isCoflasqueLattice_iff_sylow`.
- `Rep.exists_section_of_isCoflasque_of_isInvertible`, `Rep.exists_retraction_of_isInvertible_of_isFlasque`, `Rep.IsIntegralLattice.exists_coflasqueResolution`, `Rep.IsIntegralLattice.exists_flasqueResolution`, `Rep.schanuel_flasque`, `Rep.schanuel_coflasque`, `Rep.isPermutationSimilar_flasqueResolution_of_isPermutationSimilar`, `Rep.isInvertibleLattice_iff_isCoflasque_and_exists_flasqueResolution`, `Rep.isInvertibleLattice_iff_isFlasque_and_exists_coflasqueResolution`.
- `Rep.isPermutationLattice_tfae_of_card_two`, `Rep.lyndonKleinFourLattice_isCoflasqueLattice`, `Rep.not_isFlasqueLattice_lyndonKleinFourLattice`, `Rep.exists_flasqueResolution_chevalleyNormQuotient_kleinFour`, `Rep.exists_nontrivial_coflasque_not_flasque`, `Rep.exists_nontrivial_flasque_not_coflasque`.

**Literature-linked results**

- *theorem, exact match* — Nakayama–Rim equivalence of cohomological triviality and `ℤ[G]`-projectivity, Sylow detection, existence and Schanuel uniqueness of Endo–Miyata flasque/coflasque resolutions, Voskresenskiĭ similarity invariance, and Klein-four separation. (91 declarations; Colliot-Thélène & Sansuc 1977; Endo & Miyata 1973; Endo & Miyata 1974; Voskresenskiĭ 2011)

**Sources**: [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*; [Endo & Miyata 1973](https://doi.org/10.2969/jmsj/02530397), *Quasi-permutation modules over finite groups*; [Endo & Miyata 1974](https://doi.org/10.2969/jmsj/02640698), *Quasi-permutation modules over finite groups, II*


### Lyndon's Relation Lattice over the Klein Four-Group

`PaperLib.RepresentationTheory.GaloisLattice.KleinFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/KleinFour.lean) · 26 public theorems · 12 definitions · 643 lines

Explicit construction and cohomological analysis of Lyndon's rank-`5` relation lattice over the Klein four-group `V_4 = C_2 × C_2`, separating coflasque lattices from flasque, invertible, and permutation lattices.

**Main declarations**

- `BiquadraticKleinFour`, `biquadraticKleinFourGen`, `closure_range_biquadraticKleinFourGen`: multiplicative Klein four-group `V₄` and its two-element generating tuple `(s₁, s₂)`.
- `Rep.lyndonKleinFourLattice`, `Rep.lyndonKleinFourFreeTerm`, `Rep.lyndonKleinFourFreeTermIsoOfMulAction`, `Rep.exists_finite_mulAction_iso_lyndonKleinFourFreeTerm`, `Rep.lyndonKleinFourSES`, `Rep.lyndonKleinFourSES_shortExact`: Lyndon's relation lattice `R` and short exact sequence `0 → R → ℤ[V₄]² → I_{V₄} → 0`.
- `Rep.finrank_lyndonKleinFourLattice`, `Rep.finrank_dual_lyndonKleinFourLattice`: `ℤ`-rank `5` of `R` and of its contragredient dual `R.dual`.
- `Rep.isZero_tateCohomology_one_res_lyndonKleinFourLattice`, `Rep.isZero_groupCohomology_one_res_lyndonKleinFourLattice`: subgroup `H¹`-vanishing (coflasque property) of `R`.
- `Rep.lyndonCommutatorSyzygy`, `Rep.lyndonParityFunctional`, `Rep.lyndonCommutatorSyzygy_mem_ker_norm`, `Rep.lyndonCommutatorSyzygy_notMem_coinvariantsKer`, `Rep.nontrivial_tateCohomology_negOne_lyndonKleinFourLattice`, `Rep.not_isZero_tateCohomology_negOne_lyndonKleinFourLattice`, `Rep.exists_coflasque_and_not_flasque_kleinFour`: commutator syzygy witness and non-vanishing of `Ĥ⁻¹(V₄, R)`.

**Literature-linked results**

- *theorem, close match* — Free `ℤ`-rank 5 of `lyndonKleinFourLattice`, vanishing of `H¹(H, R)` for every subgroup `H ≤ V₄` (coflasqueness), and nonvanishing of `Ĥ⁻¹(V₄, R)` (failure of flasqueness and invertibility). (29 declarations; Colliot-Thélène & Sansuc 1977; Endo & Miyata 1973; Voskresenskiĭ 2011)

**Sources**: [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*; [Endo & Miyata 1973](https://doi.org/10.2969/jmsj/02530397), *Quasi-permutation modules over finite groups*


### Order-Two Permutation Rigidity and the Integral Sign Lattice

`PaperLib.RepresentationTheory.GaloisLattice.OrderTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/OrderTwo.lean) · 12 public theorems · 4 definitions · 583 lines

Reiner's order-two permutation decomposition for finite free integral representations of groups of cardinality `2` and the rank-`1` non-acyclic sign lattice over `Multiplicative (ZMod 2)`.

**Main declarations**

- `Rep.exists_finite_mulAction_iso_of_card_two`: Reiner's order-two permutation decomposition under `ker M.ρ.norm ≤ Representation.Coinvariants.ker M.ρ`.
- `Rep.exists_finite_mulAction_iso_of_card_two_of_isZero_negOne`: cohomological form of Reiner's theorem under `IsZero (tateCohomology M (-1))`.
- `Rep.isZero_tateCohomology_negOne_iff_isZero_groupCohomology_one_of_card_two`: equivalence of `IsZero (tateCohomology M (-1))` and `IsZero (groupCohomology M 1)` for `Nat.card G = 2`.
- `Rep.nonempty_mulAction_iso_tfae_of_card_two`: four-way equivalence (`List.TFAE`) between permutation isomorphism, `Ĥ⁻¹ = 0`, `H¹ = 0`, and `ker norm ≤ Coinvariants.ker` over order-`2` groups.
- `Rep.orderTwoSignCharacter`, `Rep.orderTwoSignLattice`: rank-`1` sign lattice over `Multiplicative (ZMod 2)`.
- `Rep.tateCohomologyNegOneOrderTwoSignEquiv`, `Rep.groupCohomologyOneOrderTwoSignEquiv`, `Rep.not_isZero_tateCohomology_negOne_orderTwoSign`, `Rep.not_isZero_groupCohomology_one_orderTwoSign`: computation `Ĥ⁻¹ ≃ₗ[ℤ] ZMod 2` and `H¹ ≃ₗ[ℤ] ZMod 2` and non-vanishing on `Rep.orderTwoSignLattice`.

**Literature-linked results**

- *theorem, exact match* — Reiner's order-2 classification consequence: for `|G| = 2`, a finite free `ℤ[G]`-lattice is a permutation lattice iff `Ĥ⁻¹(G, M) = 0` iff `H¹(G, M) = 0` iff `ker(norm) ≤ ker(coinvariants)`. (12 declarations; Reiner 1957; Voskresenskiĭ 2011)

**Sources**: [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Reiner 1957](https://doi.org/10.1090/s0002-9939-1957-0083493-6), *Integral Representations of Cyclic Groups of Prime Order*


### Permutation, Invertible, Augmentation, and Chevalley Norm-Quotient Lattices

`PaperLib.RepresentationTheory.GaloisLattice.Permutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/Permutation.lean) · 105 public theorems · 31 definitions · 1,100 lines

Integral, permutation, invertible, augmentation, and Chevalley norm-quotient lattices on `Rep ℤ G`.

**Main declarations**

- `Rep.IsIntegralLattice`, `Rep.IsPermutationLattice`, `Rep.IsInvertibleLattice`, `Rep.isInvertibleLattice_iff_exists_biprod_isPermutationLattice`, `Rep.BalancedQuotient`, `Rep.indOfMulActionIso`, `Rep.ofMulActionSelfDualIso`, `Rep.shortExact_dual`
- `TauCeti.TateCohomology.H0LinearEquivPiQuotientStabilizerRes`, `TauCeti.TateCohomology.isZero_tateCohomology_one_res_ofMulAction`, `Rep.IsInvertibleLattice.isZero_tateCohomology_negOne_res`, `Rep.IsInvertibleLattice.isZero_tateCohomology_one_res`, `Rep.IsInvertibleLattice.isZero_groupCohomology_one_res`
- `Rep.chevalleyNormQuotient`, `Rep.chevalleyNormSES`, `Rep.chevalleyNormQuotientIsoAugmentationIdealDual`, `TauCeti.TateCohomology.chevalleyNormQuotientδIso`, `TauCeti.TateCohomology.groupCohomologyOneChevalleyNormQuotientLinearEquivZModCard`, `Rep.not_isInvertibleLattice_augmentationIdeal`, `Rep.not_isInvertibleLattice_chevalleyNormQuotient`

**Literature-linked results**

- *theorem, exact match* — Closure under direct sums, tensor products, restriction, induction, and contragredient duality, `J_G ≅ I_G^∨`, subgroup vanishing of `Ĥ⁻¹` and `H¹` for invertible lattices, and `H¹(G, J_G) ≅ ℤ/|G|ℤ`. (109 declarations; Colliot-Thélène & Sansuc 1977; Voskresenskiĭ 2011; Brown 1976)

**Sources**: [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Serre 1968, *Corps locaux*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*


### Contragredient Pontryagin Duality for Tate and Group Cohomology

`PaperLib.RepresentationTheory.GaloisLattice.PontryaginDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/PontryaginDuality.lean) · 18 public theorems · 16 definitions · 607 lines

For a finite group `G` and a `ℤ`-projective integral representation `M : Rep ℤ G` (in particular, any integral `G`-lattice), applying the internal hom functor `Rep.ihom M` to the short exact sequence `0 → ℤ → ℚ → AddCircle (1 : ℚ) → 0` of trivial `G`-modules produces a short exact sequence `0 → M.dual → Hom_ℤ(M, ℚ) → Hom_ℤ(M, ℚ/ℤ) → 0` whose middle term has vanishing Tate cohomology in all integer degrees. Combining the resulting Tate connecting isomorphism with the low-degree norm-quotient and norm-kernel descriptions identifies `H¹(G, M.dual)` (and `Ĥ¹(G, M.dual)`) with the Pontryagin character module `CharacterModule (tateCohomology M (-1))` (and equivalently with `tateCohomology M (-1) →ₗ[ℤ] AddCircle (1 : ℚ)`), together with subgroup restrictions along `H ≤ G`, finiteness, cardinality equality, vanishing equivalences, and explicit separation witnesses on `Multiplicative (ZMod 2)`.

**Main declarations**

- `CharacterModule.intLinearEquivLinearMap`: `ℤ`-linear equivalence between `CharacterModule A` and `A →ₗ[ℤ] AddCircle (1 : ℚ)`.
- `Rep.ihomTrivialSelfIso`, `Rep.resDualIso`: canonical isomorphisms `(Rep.ihom M).obj (Rep.trivial R G R) ≅ M.dual` and `Rep.res f M.dual ≅ (Rep.res f M).dual`.
- `TauCeti.TateCohomology.isZero_tateCohomology_ihom_trivial_rat`, `TauCeti.TateCohomology.tateCohomologyIhomAddCircleZeroIsoDualOne`: vanishing of `Ĥⁿ(G, Hom_ℤ(M, ℚ))` in all degrees and connecting isomorphism `Ĥ⁰(G, Hom_ℤ(M, ℚ/ℤ)) ≅ Ĥ¹(G, M.dual)`.
- `TauCeti.TateCohomology.mem_invariants_linHom_trivial_iff`, `TauCeti.TateCohomology.norm_linHom_trivial_apply`, `TauCeti.TateCohomology.mem_range_norm_linHom_trivial_addCircle_iff`: explicit descriptions of invariants and norm image on `Hom_ℤ(M, ℚ/ℤ)` via Baer extension into `AddCircle (1 : ℚ)`.
- `TauCeti.TateCohomology.tateCohomologyIhomAddCircleZeroLinearEquivCharacterModule`, `TauCeti.TateCohomology.tateCohomologyOneDualLinearEquivCharacterModule`, `TauCeti.TateCohomology.groupCohomologyOneDualLinearEquivCharacterModule`, `TauCeti.TateCohomology.groupCohomologyOneDualLinearEquivLinearMap`: contragredient Pontryagin duality equivalences over `G`.
- `TauCeti.TateCohomology.groupCohomologyOneResDualLinearEquivCharacterModule`, `TauCeti.TateCohomology.groupCohomologyOneResDualLinearEquivLinearMap`, `TauCeti.TateCohomology.finite_groupCohomology_one_res_dual`, `TauCeti.TateCohomology.natCard_groupCohomology_one_res_dual_eq`, `TauCeti.TateCohomology.isZero_groupCohomology_one_res_dual_iff`, `TauCeti.TateCohomology.isZero_tateCohomology_negOne_res_dual_iff`: subgroup restriction Pontryagin duality, finiteness, order equality, and reflexive contragredient vanishing exchange.
- `TauCeti.TateCohomology.natCard_groupCohomology_one_dual_orderTwoSignLattice`, `TauCeti.TateCohomology.exists_nontrivial_and_isZero_pontryaginDuality_zmod2`: `[Nontrivial]` separation witnesses comparing `Rep.orderTwoSignLattice` (`Nat.card = 2` on both sides) and the trivial representation (both sides zero) of `Multiplicative (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Acyclicity of `Hom_ℤ(M, ℚ)` in all Tate degrees, connecting isomorphism from `0 → M^∨ → Hom(M, ℚ) → Hom(M, ℚ/ℤ) → 0`, finiteness and cardinality equality `|H¹(H, M^∨)| = |Ĥ⁻¹(H, M)|`, and dual flasque/coflasque vanishing. (21 declarations; Colliot-Thélène & Sansuc 1977; Brown 1976)

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Serre 1968, *Corps locaux*; [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*


### Contragredient Induction Duality, Mackey Stability, Sylow Descent, and Endo–Miyata Covers

`PaperLib.RepresentationTheory.GaloisLattice.SylowDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisLattice/SylowDescent.lean) · 16 public theorems · 8 definitions · 874 lines

For finite groups `G`, this module establishes the structural descent and resolution-building pillars underlying flasque and coflasque integral `G`-lattices:

1. **Contragredient duality of subgroup induction** (`Rep.indDualIsoCoindDual` and `Rep.indDualIsoIndDual`): `(Rep.ind H.subtype N).dual ≅ Rep.coind H.subtype N.dual`, and `≅ Rep.ind H.subtype N.dual` when `[H.FiniteIndex]`.
2. **Mackey stability of subgroup-universal cohomological vanishing**:
- In positive group-cohomology degrees (`m + 1`, in particular degree `1`), vanishing of `H^{m+1}(L, N)` for all `L ≤ H` implies vanishing of `H^{m+1}(K, Ind_H^G N)` and `H^{m+1}(K, Coind_H^G N)` for all `K ≤ G` via `Rep.mackeyDecomposition` and Shapiro's lemma.
- Dually, via contragredient Pontryagin duality and `Rep.indDualIsoCoindDual`, for any finitely generated `ℤ`-projective `H`-representation `N : Rep ℤ H`, vanishing of `Ĥ⁻¹(L, N)` for all `L ≤ H` implies vanishing of `Ĥ⁻¹(K, Ind_H^G N)` and `Ĥ⁻¹(K, Coind_H^G N)` for all `K ≤ G`.
3. **Sylow subgroup-family detection**: subgroup-universal vanishing of `H^{m+1}(H, M)` (for all `H ≤ G`) or of `Ĥⁿ(H, M)` in any integer Tate degree `n : ℤ` holds if and only if for every prime `p ∣ Nat.card G` there exists a Sylow `p`-subgroup `S : Sylow p G` on whose subgroups `Q` the restricted cohomology vanishes.
4. **Equivariant splitting over permutation modules and Endo–Miyata's universal coflasque cover**:
- Any short exact sequence `0 → C → E → R[X] → 0` in `Rep R G` with `H¹(H, C) = 0` for all `H ≤ G` admits a `G`-equivariant section `s : R[X] ⟶ E` (`s ≫ π = 𝟙 _`).
- Every finitely generated integral representation `M : Rep ℤ G` admits a surjective permutation cover `0 → C → ℤ[X] → M → 0` with `X` finite and `C` finite free over `ℤ` satisfying `H¹(K, C) = 0` for every subgroup `K ≤ G`.

**Main declarations**

- `Rep.indDualIsoCoindDual`, `Rep.indDualIsoIndDual`, `Rep.directSumIsoPi`: contragredient dual of subgroup induction and finite direct-sum/product comparison in `Rep`.
- `TauCeti.groupCohomology.isZero_res_ind_of_forall_isZero_res`, `TauCeti.groupCohomology.isZero_res_coind_of_forall_isZero_res`: Mackey stability of subgroup-universal `groupCohomology` vanishing under `Rep.ind` and `Rep.coind`.
- `TauCeti.TateCohomology.isZero_negOne_res_coind_of_forall_isZero_res`, `TauCeti.TateCohomology.isZero_negOne_res_ind_of_forall_isZero_res`: contragredient Mackey stability of subgroup-universal `Ĥ⁻¹` vanishing under `Rep.coind` and `Rep.ind`.
- `TauCeti.groupCohomology.forall_isZero_res_iff_sylow`, `TauCeti.TateCohomology.isZero_of_isZero_sylow`, `TauCeti.TateCohomology.forall_isZero_res_iff_sylow`: Sylow detection of subgroup-universal cohomological vanishing in positive group cohomology and in all integer Tate degrees.
- `TauCeti.groupCohomology.isZero_groupCohomology_one_ofMulAction`, `TauCeti.groupCohomology.exists_section_of_shortExact_ofMulAction`, `TauCeti.groupCohomology.exists_coflasque_cover`, `TauCeti.groupCohomology.exists_nontrivial_sylowDescent_and_coflasque_cover_zmod2`: vanishing of `H¹(G, ℤ[X])`, equivariant splitting of extensions by permutation lattices, Endo–Miyata's universal coflasque cover, and an explicit example on `Multiplicative (ZMod 2)` comparing the trivial and sign lattices.

**Literature-linked results**

- *theorem, exact match* — Mackey stability of subgroup-universal vanishing of `H^{m+1}` and `Ĥ⁻¹` under `Ind`/`Coind`, Sylow subgroup detection of universal cohomological vanishing, splitting of permutation extensions by coflasque modules, and Endo–Miyata coflasque covers. (16 declarations; Brown 1976; Endo & Miyata 1973; Colliot-Thélène & Sansuc 1977)

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Voskresenskiĭ 2011](https://doi.org/10.1090/mmono/179), *Algebraic Groups and Their Birational Invariants*; [Endo & Miyata 1973](https://doi.org/10.2969/jmsj/02530397), *Quasi-permutation modules over finite groups*; [Colliot-Thélène & Sansuc 1977](https://doi.org/10.24033/asens.1325), *La $R$-équivalence sur les tores*


