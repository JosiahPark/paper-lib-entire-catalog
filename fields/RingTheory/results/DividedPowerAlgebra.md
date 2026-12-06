# Divided Power Algebra

Area `PaperLib.RingTheory.DividedPowerAlgebra` of DeepMind's PaperLib: 7 modules, 298 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basis` | 38 | Monomial Bases, Projectivity, Colimits, Flatness, and Symmetric-Power Duality |
| `Contraction` | 54 | Macaulay Contraction Action and Inverse Systems |
| `DividedPowers` | 42 | Canonical Divided Powers, Universal Morphisms, Quotients, and Base Extensions |
| `Filtration` | 44 | Coplethysm, Plethysm, Divided Power Filtration, and Roby Algebras |
| `HopfAlgebra` | 61 | Bialgebra and Hopf Algebra Structures on Divided Power Algebras |
| `MacaulayDuality` | 24 | Macaulay Inverse System Correspondence and Artinian Gorenstein Duality |
| `Prod` | 35 | Direct Sums and the Exponential Isomorphism for Divided Power Algebras |

### Monomial Bases, Projectivity, Colimits, Flatness, and Symmetric-Power Duality

`PaperLib.RingTheory.DividedPowerAlgebra.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/Basis.lean) · 38 public theorems · 22 definitions · 993 lines

Divided power monomial bases on free modules, rank formulas, projectivity, commutation with nonempty directed colimits, Govorov–Lazard flatness and faithful flatness, and characteristic-free duality between symmetric powers and homogeneous divided powers.

**Main declarations**

- `DividedPowerAlgebra.dpMonomial`, `DividedPowerAlgebra.homogeneousBasis`, `DividedPowerAlgebra.basis`, `DividedPowerAlgebra.instFree`, `DividedPowerAlgebra.finrank_homogeneousSubmodule`, `DividedPowerAlgebra.instProjectiveHomogeneousSubmodule`, `DividedPowerAlgebra.instProjective`
- `DividedPowerAlgebra.directLimitAlgEquiv`, `DividedPowerAlgebra.directLimitLinearEquiv`, `DividedPowerAlgebra.homogeneousDirectLimitLinearEquiv`, `DividedPowerAlgebra.directLimitRingEquiv`
- `DividedPowerAlgebra.instFlatHomogeneousSubmodule`, `DividedPowerAlgebra.instFlat`, `DividedPowerAlgebra.instFaithfullyFlat`, `DividedPowerAlgebra.flat_tfae`, `DividedPowerAlgebra.faithfullyFlat_and_not_free_int_rat`, `DividedPowerAlgebra.not_flat_int_quot_two`
- `DividedPowerAlgebra.dualPairing`, `DividedPowerAlgebra.toSymmetricPowerDual`, `DividedPowerAlgebra.dualPairing_dualBasis_homogeneousBasis`, `DividedPowerAlgebra.symmetricPowerDualEquiv`, `DividedPowerAlgebra.dualEquivSymmetricPower`

**Literature-linked results**

- *theorem, exact match* — Proves stars-and-bars rank formulas for homogeneous divided powers and perfect duality Γ_R^n(M*) ≃ₗ (Sym^n M)* on finite free modules. (4 declarations; Roby 1963; Eisenbud 1995)

**Sources**: Berthelot & Ogus 1978, *Notes on Crystalline Cohomology*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Macaulay Contraction Action and Inverse Systems

`PaperLib.RingTheory.DividedPowerAlgebra.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/Contraction.lean) · 54 public theorems · 7 definitions · 694 lines

Characteristic-free Macaulay contraction of multivariate polynomials on `DividedPowerAlgebra R M`, contraction calculus (monomial formula, degree shift, Waring evaluation, functoriality, linear substitution), Macaulay inverse systems and annihilator ideals, and characteristic bridges.

**Main declarations**

- `DividedPowerAlgebra.contractDeriv`, `DividedPowerAlgebra.contractDerivLinear`, `DividedPowerAlgebra.contractDeriv_commute`, `DividedPowerAlgebra.mvContract`: contraction action.
- `DividedPowerAlgebra.contractDeriv_coord_dpMonomial`, `DividedPowerAlgebra.mvContract_monomial_dpMonomial`, `DividedPowerAlgebra.mvContract_mem_homogeneousSubmodule`, `DividedPowerAlgebra.mvContract_eq_zero_of_lt`, `DividedPowerAlgebra.mvContract_dp_of_isHomogeneous`, `DividedPowerAlgebra.map_mvContract`, `DividedPowerAlgebra.mvContract_linearSubst`: calculus.
- `DividedPowerAlgebra.inverseSystem`, `DividedPowerAlgebra.annihilatorIdeal`, `DividedPowerAlgebra.formAnnihilator`, `DividedPowerAlgebra.homogeneousFormAnnihilator`: inverse systems and annihilator ideals.
- `DividedPowerAlgebra.toDividedPowerBialgHom_ι_pow`, `DividedPowerAlgebra.toDividedPowerBialgHom_prod_ι_pow`, `DividedPowerAlgebra.toDividedPowerBialgHom_fintype_prod_ι_pow`, `DividedPowerAlgebra.mvContract_zmod_two_witness`: characteristic bridges.

**Literature-linked results**

- *theorem, close match* — Proves the degree-lowering contraction formula on divided powers, commutativity and associativity of polynomial contraction, and homogeneity of form annihilators. (5 declarations; Iarrobino & Kanev 1999; Eisenbud 1995)

**Sources**: [Iarrobino & Kanev 1999](https://doi.org/10.1007/bfb0093426), *Power Sums, Gorenstein Algebras, and Determinantal Loci*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Canonical Divided Powers, Universal Morphisms, Quotients, and Base Extensions

`PaperLib.RingTheory.DividedPowerAlgebra.DividedPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/DividedPowers.lean) · 42 public theorems · 17 definitions · 994 lines

For a commutative semiring or commutative ring `R` and an `R`-module `M`, this module develops the divided-power structure of `DividedPowerAlgebra R M`: right-exactness (`kerIdeal`, `quotientEquiv`), the universal Bell power identity (`dp_pow_eq_factorial_mul_uniformBell`, `freeIntDividedPowers`), canonical divided powers on `augmentationIdeal R M` with universal lifting and functoriality (`dividedPowers`, `dividedPowers_isDPMorphism_lift`, `dpMorphism`, `dpAlgHomEquiv`, `isDPMorphism_map`), and extension of base divided powers to `extendedIdeal I M` (`extendedDividedPowers`).

**Main declarations**

- `DividedPowerAlgebra.kerIdeal`, `DividedPowerAlgebra.quotientEquiv`, `DividedPowerAlgebra.ker_map_eq_kerIdeal`, `DividedPowerAlgebra.quotientSubmoduleEquiv`.
- `DividedPowerAlgebra.dp_pow_eq_factorial_mul_uniformBell`, `DividedPowerAlgebra.freeIntDividedPowers`, `DividedPowerAlgebra.dividedPowers`, `DividedPowerAlgebra.dpMorphism`, `DividedPowerAlgebra.dpAlgHomEquiv`, `DividedPowerAlgebra.isDPMorphism_map`, `DividedPowerAlgebra.extendedIdeal`, `DividedPowerAlgebra.extendedDividedPowers`.

**Literature-linked results**

- *theorem, exact match* — Proves kernel characterization for surjective module maps and uniqueness of canonical and base-extended divided power structures on Γ_R(M). (3 declarations; Roby 1965; Berthelot & Ogus 1978)

**Sources**: Berthelot & Ogus 1978, *Notes on Crystalline Cohomology*; Roby 1965, *Les Algèbres à Puissances Divisées*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Coplethysm, Plethysm, Divided Power Filtration, and Roby Algebras

`PaperLib.RingTheory.DividedPowerAlgebra.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/Filtration.lean) · 44 public theorems · 14 definitions · 1,027 lines

Over commutative semirings and commutative rings `R`, we establish universal `coplethysm` and `plethysm`, the decreasing divided power filtration `dpFiltration` on `DividedPowerAlgebra R M` with its graded pieces `dpFiltrationGradedPieceEquiv`, divided-power degree rules (`dpow_mem_homogeneousSubmodule`, `dpow_mem_dpFiltration`, `isSubDPIdeal_dpFiltration`), rational augmentation-power equality, and `ZMod 2` separation, together with ring, commutativity (`homogeneousMul_comm`), functoriality (`map`, `mapEquiv`), and base-change (`baseChangeEquiv`) enhancements of `RobyAlgebra`.

**Main declarations**

- `DividedPowerAlgebra.coplethysm`, `DividedPowerAlgebra.plethysm`, `DividedPowerAlgebra.plethysm_dp`, `DividedPowerAlgebra.plethysm_coplethysm_dp`, `DividedPowerAlgebra.baseChangeHomogeneousEquiv_toPolynomialLaw_plethysm_comp_gamma_toFun`, `DividedPowerAlgebra.eq_plethysm_of_baseChange`, `DividedPowerAlgebra.mapHomogeneousSubmodule_comp_plethysm`
- `DividedPowerAlgebra.dpFiltration`, `DividedPowerAlgebra.dpFiltrationGradedPieceEquiv`, `DividedPowerAlgebra.dpow_mem_homogeneousSubmodule`, `DividedPowerAlgebra.dpow_mem_dpFiltration`, `DividedPowerAlgebra.isSubDPIdeal_dpFiltration`, `DividedPowerAlgebra.dpFiltration_eq_augmentationIdeal_pow`, `DividedPowerAlgebra.augmentationIdeal_sq_lt_dpFiltration_two_zmod_two`
- `DividedPowerAlgebra.homogeneousMul_comm`, `DividedPowerAlgebra.RobyAlgebra.instRing`, `DividedPowerAlgebra.RobyAlgebra.instCommSemiring`, `DividedPowerAlgebra.RobyAlgebra.instCommRing`, `DividedPowerAlgebra.RobyAlgebra.map`, `DividedPowerAlgebra.RobyAlgebra.mapEquiv`, `DividedPowerAlgebra.RobyAlgebra.baseChangeEquiv`

**Literature-linked results**

- *theorem, close match* — Establishes universal coplethysm identities, multiplicative filtration properties of dpFiltration, and base-change compatibility for Roby algebras. (4 declarations; Roby 1963; Berthelot & Ogus 1978)

**Sources**: Berthelot & Ogus 1978, *Notes on Crystalline Cohomology*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; Roby 1965, *Les Algèbres à Puissances Divisées*


### Bialgebra and Hopf Algebra Structures on Divided Power Algebras

`PaperLib.RingTheory.DividedPowerAlgebra.HopfAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/HopfAlgebra.lean) · 61 public theorems · 13 definitions · 963 lines

Combining the module diagonal `m ↦ (m, m)` with the exponential isomorphism `DividedPowerAlgebra.prodEquiv` endows `DividedPowerAlgebra R M` with a commutative, cocommutative `R`-bialgebra structure over any commutative semiring `R`, and with an involutive `R`-Hopf algebra structure over any commutative ring `R`:

1. **Cocommutative bialgebra structure**: `DividedPowerAlgebra.comulAlgHom R M` sends `dp R n m` to `∑ p ∈ Finset.antidiagonal n, dp R p.1 m ⊗ₜ[R] dp R p.2 m`, `augmentation R M` furnishes the counit, `instBialgebra` and `instIsCocomm` make `DividedPowerAlgebra R M` a cocommutative `R`-bialgebra, `1` is group-like, every degree-one generator `embed R M m` is primitive (`isPrimitiveElem_embed`), and `convMul_apply_dp` expands convolution products of `R`-algebra homomorphisms.
2. **Hopf algebra structure**: over `[CommRing R] [AddCommGroup M] [Module R M]`, `DividedPowerAlgebra.antipodeAlgHom R M := map R (-LinearMap.id)` satisfies `antipodeAlgHom R M (dp R n m) = dp R n (-m) = (-1 : R) ^ n • dp R n m`, makes `DividedPowerAlgebra R M` an `R`-Hopf algebra (`instHopfAlgebra`), and upgrades to an involutive `R`-bialgebra equivalence `antipodeBialgEquiv`.
3. **Bialgebra functoriality, binary products, and scalar extension**: `mapBialgHom`, `mapBialgEquiv`, `prodBialgEquiv`, and `baseChangeBialgEquiv` upgrade functorial maps, binary products, and Roby's base-change isomorphism `S ⊗[R] Γ_R(M) ≃ₐ[S] Γ_S(S ⊗[R] M)` to bialgebra morphisms and equivalences without flatness or freeness hypotheses.
4. **Symmetric bialgebra comparison and coordinate divided-power coalgebra**: `SymmetricAlgebra.toDividedPowerBialgHom` upgrades the comparison `Sym_R(M) → Γ_R(M)` to a bialgebra homomorphism (`SymmetricAlgebra.equivDividedPowerBialgEquiv` over `ℚ`-algebras), `DividedPowerAlgebra.rankOneCoalgEquiv` identifies `DividedPowerAlgebra R R ≃ₗc[R] Coalgebra.DividedPower R`, and `DividedPowerAlgebra.rankOneConvDualAlgEquiv` identifies `TauCeti.ConvolutionDual R (DividedPowerAlgebra R R) ≃ₐ[R] PowerSeries R`. Over `ℤ`, `dp ℤ 1 (1 : ℤ)` is primitive and nonzero while `dp ℤ 2 (1 : ℤ)` is not primitive.

**Main declarations**

- `DividedPowerAlgebra.comulAlgHom`, `DividedPowerAlgebra.instBialgebra`, `DividedPowerAlgebra.instIsCocomm`, `DividedPowerAlgebra.isPrimitiveElem_embed`, `DividedPowerAlgebra.isGroupLikeElem_one`, `DividedPowerAlgebra.convMul_apply_dp`.
- `DividedPowerAlgebra.antipodeAlgHom`, `DividedPowerAlgebra.instHopfAlgebra`, `DividedPowerAlgebra.antipode_dp`, `DividedPowerAlgebra.antipode_antipode`, `DividedPowerAlgebra.antipodeBialgEquiv`.
- `DividedPowerAlgebra.mapBialgHom`, `DividedPowerAlgebra.mapBialgEquiv`, `DividedPowerAlgebra.prodBialgEquiv`, `DividedPowerAlgebra.baseChangeBialgEquiv`.
- `SymmetricAlgebra.toDividedPowerBialgHom`, `SymmetricAlgebra.equivDividedPowerBialgEquiv`, `DividedPowerAlgebra.rankOneCoalgEquiv`, `DividedPowerAlgebra.rankOneConvDualAlgEquiv`, `DividedPowerAlgebra.not_isPrimitiveElem_dp_two_one_int`.

**Literature-linked results**

- *theorem, exact match* — Proves Vandermonde-type comultiplication Δ(x^{[n]}) = ∑_{i+j=n} x^{[i]} ⊗ x^{[j]}, primitivity of module embeddings, sign-alternating antipode action, and rational bialgebra equivalence with Sym_R(M). (4 declarations; André 1971; Eisenbud 1995)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [André 1971](https://doi.org/10.1016/0021-8693(71)90126-8), *Hopf algebras with divided powers*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Macaulay Inverse System Correspondence and Artinian Gorenstein Duality

`PaperLib.RingTheory.DividedPowerAlgebra.MacaulayDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/MacaulayDuality.lean) · 24 public theorems · 8 definitions · 896 lines

Kronecker duality between homogeneous polynomials and divided powers, Macaulay's inverse system Galois correspondence for homogeneous ideals and contraction-stable graded submodules, and Artinian Gorenstein duality for homogeneous form annihilators (Iarrobino–Kanev, Appendix A).

**Main declarations**

- `DividedPowerAlgebra.homogeneousContractPairing`, `DividedPowerAlgebra.homogeneousContractDualEquiv`, `DividedPowerAlgebra.inverseSystemHomogeneousDualEquiv`, `DividedPowerAlgebra.finrank_quotientPiece_eq_finrank_inverseSystem`, `DividedPowerAlgebra.annihilatorIdeal_inverseSystem`, `DividedPowerAlgebra.inverseSystem_annihilatorIdeal`, `DividedPowerAlgebra.finiteDimensional_quotient_iff`: Kronecker and Macaulay correspondence.
- `DividedPowerAlgebra.quotientPieceFormAnnihilatorEquiv`, `DividedPowerAlgebra.finrank_quotientPiece_formAnnihilator_eq_span`, `DividedPowerAlgebra.quotientPieceFormAnnihilatorTopEquiv`, `DividedPowerAlgebra.formAnnihilatorPairingEquiv`, `DividedPowerAlgebra.finrank_quotientPiece_formAnnihilator_symm`, `DividedPowerAlgebra.socle_quotient_formAnnihilator`, `DividedPowerAlgebra.isGorensteinArtin_quotient_formAnnihilator`, `DividedPowerAlgebra.exists_eq_formAnnihilator_of_finrank_socle_eq_one`, `DividedPowerAlgebra.formAnnihilator_eq_iff_exists_units_smul`: Artinian Gorenstein duality.

**Literature-linked results**

- *theorem, exact match* — Proves Macaulay's double-annihilator bijection between homogeneous ideals and contraction-stable submodules and Macaulay's characterization of Artinian Gorenstein quotients via single divided-power forms. (5 declarations; Iarrobino & Kanev 1999; Eisenbud 1995)

**Sources**: [Iarrobino & Kanev 1999](https://doi.org/10.1007/bfb0093426), *Power Sums, Gorenstein Algebras, and Determinantal Loci*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Direct Sums and the Exponential Isomorphism for Divided Power Algebras

`PaperLib.RingTheory.DividedPowerAlgebra.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DividedPowerAlgebra/Prod.lean) · 35 public theorems · 16 definitions · 964 lines

Over an arbitrary commutative semiring `R`, Roby's binomial addition relation `dp R n (x + y) = ∑ p ∈ Finset.antidiagonal n, dp R p.1 x * dp R p.2 y` turns module addition into Cauchy multiplication of divided power series. Consequently, the universal divided power algebra functor `M ↦ DividedPowerAlgebra R M` carries finite direct sums of `R`-modules to tensor products of commutative `R`-algebras without any negation, freeness, flatness, or characteristic assumptions:

1. **Subsingleton modules**: when `Subsingleton M`, `DividedPowerAlgebra.subsingletonEquiv R M` identifies `DividedPowerAlgebra R M ≃ₐ[R] R` via `augmentation R M` and `Algebra.ofId R _`, and every positive homogeneous piece `homogeneousSubmodule d` (`d ≠ 0`) vanishes.
2. **Binary products (exponential isomorphism)**: `DividedPowerAlgebra.prodEquiv R M N` establishes the canonical `R`-algebra isomorphism `DividedPowerAlgebra R (M × N) ≃ₐ[R] DividedPowerAlgebra R M ⊗[R] DividedPowerAlgebra R N` sending `dp R n (x, y)` to `∑ p ∈ Finset.antidiagonal n, dp R p.1 x ⊗ₜ[R] dp R p.2 y`, with inverse `Algebra.TensorProduct.productMap (map R (inl R M N)) (map R (inr R M N))`, naturality, uniqueness, augmentation compatibility, and symmetry under `LinearEquiv.prodComm`.
3. **Homogeneous Künneth decomposition**: for each degree `d : ℕ`, `DividedPowerAlgebra.homogeneousProdEquiv R M N d` assembles the homogeneous multiplication maps `homogeneousProdMul R M N a b` along `Finset.antidiagonal d` into an `R`-linear equivalence `(⨁ p : Finset.antidiagonal d, Γ_R^{p.1.1}(M) ⊗[R] Γ_R^{p.1.2}(N)) ≃ₗ[R] Γ_R^d(M × N)`.
4. **Coproduct universal property on finite direct sums and products**: for a finite family `M : ι → Type*` (`[Fintype ι]`), `DividedPowerAlgebra.directSumAlgHomEquiv` and `DividedPowerAlgebra.piAlgHomEquiv` identify `R`-algebra homomorphisms out of `DividedPowerAlgebra R (⨁ i, M i)` (respectively `DividedPowerAlgebra R (∀ i, M i)`) into any commutative `R`-algebra `A` with indexed families `∀ i, DividedPowerAlgebra R (M i) →ₐ[R] A`.

**Main declarations**

- `DividedPowerAlgebra.subsingletonEquiv`, `DividedPowerAlgebra.homogeneousSubmodule_eq_bot_of_ne_zero`, `DividedPowerAlgebra.subsingleton_homogeneousSubmodule_of_ne_zero`.
- `DividedPowerAlgebra.prodEquiv`, `DividedPowerAlgebra.prodEquiv_dp`, `DividedPowerAlgebra.prodEquiv_dp_inl`, `DividedPowerAlgebra.prodEquiv_dp_inr`, `DividedPowerAlgebra.prodEquiv_embed`, `DividedPowerAlgebra.prodEquiv_symm_tmul`, `DividedPowerAlgebra.prodEquiv_symm_includeLeft`, `DividedPowerAlgebra.prodEquiv_symm_includeRight`, `DividedPowerAlgebra.eq_prodEquiv_of_apply_dp`, `DividedPowerAlgebra.prodEquiv_map_prodMap`, `DividedPowerAlgebra.augmentation_prodEquiv`, `DividedPowerAlgebra.comm_prodEquiv`.
- `DividedPowerAlgebra.homogeneousProdEquiv`, `DividedPowerAlgebra.homogeneousProdEquiv_lof_tmul`, `DividedPowerAlgebra.homogeneousProdEquiv_symm_dp`.
- `DividedPowerAlgebra.piAlgHomEquiv`, `DividedPowerAlgebra.directSumAlgHomEquiv`, `DividedPowerAlgebra.prodEquiv_int_dp_two_one_one`, `DividedPowerAlgebra.prodEquiv_int_dp_two_one_one_ne_add`.

**Literature-linked results**

- *theorem, exact match* — Proves binomial antidiagonal expansion under the exponential isomorphism and universal coproduct evaluation on direct-sum divided powers. (3 declarations; Roby 1963; Berthelot & Ogus 1978)

**Sources**: Berthelot & Ogus 1978, *Notes on Crystalline Cohomology*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


