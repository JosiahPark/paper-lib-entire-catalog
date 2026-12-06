# Leibniz Cohomology

Area `PaperLib.Topology.LeibnizCohomology` of DeepMind's PaperLib: 9 modules, 330 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChevalleyComparison/CartanTransgression` | 30 | Cuvier–Loday–Pirashvili Cartan `3`-Cocycle Transgression and `so₃(R)` Non-Injectivity |
| `ChevalleyComparison/LowDegree` | 64 | Chevalley–Eilenberg Subcomplex, Lie-zation Comparison, and Low-Degree Comparison |
| `CochainComplex/Basic` | 31 | Loday–Pirashvili Cochains, Coboundary, Insertion, and Cartan Calculus |
| `CochainComplex/Cohomology` | 26 | Square-Zero Law, Leibniz Cohomology `HL^n(L; M)`, and Low-Degree Bridges |
| `CochainComplex/Functoriality` | 22 | Contravariant Functoriality and Pirashvili's Antisymmetric Degree-Shift Isomorphism |
| `CourantDorfman/Defs` | 59 | Courant–Dorfman Carrier, Symmetric Pairing, `2`-Form Graphs, and `B`-Field Shears |
| `CourantDorfman/Dirac` | 26 | Courant–Dorfman Bracket, Left Leibniz Structure, Dirac Subalgebras, and `2`-Form Graphs |
| `CourantDorfman/SeveraTwist` | 16 | Ševera `3`-Cocycle Twists, `B`-Field Gauge Classification, and Smooth Lie Algebroid Realizations |
| `DeRhamBridge` | 56 | Lodder's De Rham-to-Leibniz Cochain Realization on Smooth Manifolds |

### Cuvier–Loday–Pirashvili Cartan `3`-Cocycle Transgression and `so₃(R)` Non-Injectivity

`PaperLib.Topology.LeibnizCohomology.ChevalleyComparison.CartanTransgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/ChevalleyComparison/CartanTransgression.lean) · 30 public theorems · 11 definitions · 399 lines

This module proves Cuvier–Loday–Pirashvili transgression of Cartan `3`-cocycles and exhibits explicit non-injectivity of the degree-`3` comparison homomorphism `κ^3` on the cross-product Lie algebra `so₃(R)` over any nontrivial commutative ring `R`:

1. **Cartan `3`-cocycle transgression**: for any symmetric `ad`-invariant bilinear form `β` on `G` (`LieAlgebra.IsAdInvariantSymBilinear`), the Leibniz coboundary of `β` equals the alternating Cartan `3`-form `LieAlgebra.cartanThreeForm β hβ`, whose Chevalley–Eilenberg class `LieAlgebra.cartanClass β hβ` lies in `ker κ^3`.
2. **Three-dimensional cross-product Lie algebra `CrossProduct3 R` and non-injectivity of `κ^3`**: on `LieAlgebra.CrossProduct3 R` with standard dot product `LieAlgebra.CrossProduct3.dotProduct`, `δ^2_{\mathrm{CE}} = 0` and, over any nontrivial `R`, the Cartan class is nonzero in `H^3_{\mathrm{CE}}` while mapping to `0` in `HL^3`, so `κ^3` is not injective.

**Main declarations**

- `LieAlgebra.IsAdInvariantSymBilinear`, `LieAlgebra.cochainOfBilinear`, `LieAlgebra.coboundary_two_cochainOfBilinear_apply`, `LieAlgebra.cartanThreeForm`, `LieAlgebra.cartanClass`, `LieAlgebra.chevalleyToLeibnizCohomology_three_cartanClass_eq_zero`: Cartan `3`-cocycle transgression.
- `LieAlgebra.CrossProduct3`, `LieAlgebra.CrossProduct3.dotProduct`, `LieAlgebra.CrossProduct3.chevalleyCoboundary_two_eq_zero`, `LieAlgebra.CrossProduct3.cartanDotClass_ne_zero`, `LieAlgebra.CrossProduct3.not_injective_chevalleyToLeibnizCohomology_three`, `LieAlgebra.CrossProduct3.not_injective_chevalleyToLeibnizCohomology_three_trivialMod`: cross-product Lie algebra and degree-`3` non-injectivity witness.

**Literature-linked results**

- *theorem, exact match* — Nonvanishing of the Cartan 3-class in H³(so₃(R); R), its vanishing in HL³(so₃(R); R), and non-injectivity of the degree-3 comparison map. (3 declarations; Cuvier 1994; Loday & Pirashvili 1993; Fialowski, Magnin & Mandal 2013)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cuvier 1994](https://doi.org/10.24033/asens.1687), *Algèbres de Leibnitz : définitions, propriétés*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Pirashvili 1994](https://doi.org/10.5802/aif.1403), *On Leibniz homology*; [Fialowski, Magnin & Mandal 2013](https://doi.org/10.1016/j.jalgebra.2013.02.024), *About Leibniz cohomology and deformations of Lie algebras*


### Chevalley–Eilenberg Subcomplex, Lie-zation Comparison, and Low-Degree Comparison

`PaperLib.Topology.LeibnizCohomology.ChevalleyComparison.LowDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/ChevalleyComparison/LowDegree.lean) · 64 public theorems · 27 definitions · 1,073 lines

This module constructs the canonical symmetric Leibniz bimodule of a Lie module, the full-degree Chevalley–Eilenberg subcomplex inside the Loday–Pirashvili Leibniz cochain complex over an arbitrary commutative ring `R` (without invertibility assumptions on `2`), `LieModule`-indexed entry points, the universal Lie-zation comparison homomorphism, the low-degree comparison theorem (`κ^0 ≃`, `κ^1 ≃`, `κ^2` injective and non-surjective), and the trivial Lie module wrapper `LieModule.TrivialMod`:

1. **Symmetric Leibniz bimodule of a Lie module**: every Lie `G`-module `M` carries the canonical symmetric Leibniz bimodule structure `LeibnizBimodule.ofLieModule R G M` (`lact x m = ⁅x, m⁆`, `ract m x = -⁅x, m⁆`), agreeing with `LeibnizBimodule.trivial R G M` when `M` is a trivial Lie module.
2. **Characteristic-free alternating stability and Chevalley–Eilenberg subcomplex**: using Cartan calculus on multilinear cochains, we prove stability of `AlternatingMap R G M (Fin n)` under `LeibnizBimodule.coboundary` for any symmetric Leibniz bimodule `B` over `G` (`LeibnizBimodule.coboundary_toMultilinearMap_eq_zero_of_eq`), and construct `LeibnizBimodule.chevalleyCoboundary`, cocycles, coboundaries, concrete cohomology `LeibnizBimodule.chevalleyCohomology`, categorical `ModuleCat R` cochain complex and chain map `LeibnizBimodule.chevalleyToLeibnizCochainChainMap`, and the Loday–Pirashvili comparison homomorphism `LeibnizBimodule.chevalleyToLeibnizCohomology`.
3. **`LieModule` entry points and universal Lie-zation comparison**: `LieModule.chevalleyCoboundary`, `LieModule.chevalleyCocycles`, `LieModule.chevalleyCoboundaries`, `LieModule.chevalleyCohomology`, `LieModule.chevalleyCochainComplex`, `LieModule.chevalleyToLeibnizChainMap`, `LieModule.chevalleyToLeibnizCohomology`, and `LeftLeibnizAlgebra.liezationChevalleyToLeibnizCohomology`.
4. **Low-degree comparison theorem**: for any symmetric Leibniz bimodule `B` over `G` (and any Lie `G`-module `M`), the comparison maps in degrees `0` and `1` are `R`-linear isomorphisms, the degree-`2` comparison map is unconditionally injective, and over any nontrivial commutative ring `R` the abelian Lie algebra `R` with trivial coefficients `R` has `H^2_{\mathrm{CE}}(R; R) = 0` while `κ^2` is not surjective.
5. **Trivial Lie module wrapper**: `LieModule.TrivialMod G M` equips any `R`-module `M` with the trivial Lie `G`-module structure.

**Main definitions**

- `LeibnizBimodule.ofLieModule`: canonical symmetric Leibniz bimodule of a Lie module.
- `LeibnizBimodule.chevalleyCoboundary`, `LeibnizBimodule.chevalleyCocycles`, `LeibnizBimodule.chevalleyCoboundaries`, `LeibnizBimodule.chevalleyCohomology`, `LeibnizBimodule.mkChevalleyCohomology`, `LeibnizBimodule.chevalleyCochainComplex`, `LeibnizBimodule.chevalleyToLeibnizCochainChainMap`, `LeibnizBimodule.chevalleyToLeibnizCohomology`: Chevalley–Eilenberg subcomplex and comparison homomorphism for a symmetric Leibniz bimodule.
- `LieModule.chevalleyCoboundary`, `LieModule.chevalleyCocycles`, `LieModule.chevalleyCoboundaries`, `LieModule.chevalleyCohomology`, `LieModule.chevalleyCochainComplex`, `LieModule.chevalleyToLeibnizChainMap`, `LieModule.chevalleyToLeibnizCohomology`, `LeftLeibnizAlgebra.liezationChevalleyToLeibnizCohomology`: `LieModule`-indexed entry points and universal Lie-zation comparison homomorphism.
- `LeibnizBimodule.altZeroEquivMultilinear`, `LeibnizBimodule.altOneEquivMultilinear`, `LeibnizBimodule.chevalleyToLeibnizCohomologyZeroEquiv`, `LeibnizBimodule.chevalleyToLeibnizCohomologyOneEquiv`, `LieModule.chevalleyToLeibnizCohomologyZeroEquiv`, `LieModule.chevalleyToLeibnizCohomologyOneEquiv`: low-degree cochain and cohomology equivalences.
- `LieModule.TrivialMod`: trivial Lie module wrapper.

**Main results**

- `LeibnizBimodule.isSymmetric_ofLieModule`, `LeibnizBimodule.ofLieModule_eq_trivial`: symmetry and triviality compatibility of `LeibnizBimodule.ofLieModule`.
- `LeibnizBimodule.coboundary_toMultilinearMap_eq_zero_of_eq`: characteristic-free stability of alternating cochains under the Leibniz coboundary.
- `LeibnizBimodule.chevalleyCoboundary_comp_chevalleyCoboundary`, `LeibnizBimodule.chevalleyCoboundaries_le_chevalleyCocycles`, `LieModule.chevalleyCoboundary_comp_chevalleyCoboundary`: square-zero laws `d^2 = 0`.
- `LeibnizBimodule.chevalleyToLeibnizCohomology_two_injective`, `LeibnizBimodule.subsingleton_chevalleyCohomology_two_trivial`, `LeibnizBimodule.not_surjective_chevalleyToLeibnizCohomology_two_trivial`, `LieModule.chevalleyToLeibnizCohomology_two_injective`, `LieModule.subsingleton_chevalleyCohomology_two_ring`, `LieModule.not_surjective_chevalleyToLeibnizCohomology_two_ring`: degree-`2` injectivity and strict non-surjectivity over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Square-zero law d² = 0 for the Chevalley–Eilenberg coboundary and induced cohomology comparison homomorphism. (3 declarations; Chevalley & Eilenberg 1948; Loday & Pirashvili 1993)
- *theorem, exact match* — Injectivity and strict non-surjectivity of the degree-2 Chevalley–Eilenberg to Leibniz cohomology comparison map. (3 declarations; Loday & Pirashvili 1993; Pirashvili 1994; Fialowski, Magnin & Mandal 2013)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Chevalley & Eilenberg 1948](https://doi.org/10.1090/s0002-9947-1948-0024908-8), *Cohomology theory of Lie groups and Lie algebras*; [Pirashvili 1994](https://doi.org/10.5802/aif.1403), *On Leibniz homology*; [Fialowski, Magnin & Mandal 2013](https://doi.org/10.1016/j.jalgebra.2013.02.024), *About Leibniz cohomology and deformations of Lie algebras*


### Loday–Pirashvili Cochains, Coboundary, Insertion, and Cartan Calculus

`PaperLib.Topology.LeibnizCohomology.CochainComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CochainComplex/Basic.lean) · 31 public theorems · 3 definitions · 572 lines

This module constructs the multilinear cochain operators and Cartan calculus for Loday and Pirashvili's full-degree Leibniz cochain complex of a left Leibniz `R`-algebra `L` with coefficients in a Leibniz bimodule `M` over an arbitrary commutative ring `R`:

1. **Multilinear Leibniz cochains, coboundary, left insertion, and coadjoint Lie derivative**: on `MultilinearMap R (fun _ : Fin n ↦ L) M`, we construct the Loday–Pirashvili coboundary `LeibnizBimodule.coboundary`, the symmetric-bimodule expansion `LeibnizBimodule.coboundary_apply_of_isSymmetric`, low-degree explicit formulas in degrees `0`, `1`, `2`, `3`, left insertion `LeibnizBimodule.leibnizInterior`, and the coadjoint Lie derivative `LeibnizBimodule.coadjointLieDeriv`.
2. **Cartan calculus**: we establish the Lie–insertion commutator `LeibnizBimodule.coadjointLieDeriv_leibnizInterior`, the coadjoint representation commutator `LeibnizBimodule.coadjointLieDeriv_commutator`, Cartan's magic homotopy formula `LeibnizBimodule.leibnizInterior_coboundary_add_coboundary_leibnizInterior`, degree-zero identities, coboundary equivariance `LeibnizBimodule.coadjointLieDeriv_coboundary`, and the double-insertion expansion `LeibnizBimodule.leibnizInterior_leibnizInterior_coboundary`.

**Main declarations**

- `LeibnizBimodule.coboundary`, `LeibnizBimodule.coboundary_apply`, `LeibnizBimodule.coboundary_apply_of_isSymmetric`: full-degree Loday–Pirashvili coboundary.
- `LeibnizBimodule.leibnizInterior`, `LeibnizBimodule.coadjointLieDeriv`: left insertion (interior product) and coadjoint Lie derivative on multilinear cochains.
- `LeibnizBimodule.coadjointLieDeriv_leibnizInterior`, `LeibnizBimodule.coadjointLieDeriv_commutator`, `LeibnizBimodule.leibnizInterior_coboundary_add_coboundary_leibnizInterior`, `LeibnizBimodule.coadjointLieDeriv_coboundary`, `LeibnizBimodule.leibnizInterior_leibnizInterior_coboundary`: Cartan calculus identities.

**Literature-linked results**

- *theorem, exact match* — Cartan's magic formula ι_x d + d ι_x = L_x and commutation [L_x, d] = 0 for the Loday–Pirashvili cochain complex. (3 declarations; Loday & Pirashvili 1993; Loday 1993)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Loday 1993](https://doi.org/10.5169/seals-60428), *Une version non commutative des algèbres de Lie: les algèbres de Leibniz*


### Square-Zero Law, Leibniz Cohomology `HL^n(L; M)`, and Low-Degree Bridges

`PaperLib.Topology.LeibnizCohomology.CochainComplex.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CochainComplex/Cohomology.lean) · 26 public theorems · 15 definitions · 432 lines

This module builds the square-zero Loday–Pirashvili cochain complex and Leibniz cohomology `R`-modules `HL^n(L; M)` on top of the Cartan calculus in `PaperLib.Topology.LeibnizCohomology.CochainComplex.Basic`:

1. **Square-zero coboundary, cocycles, coboundaries, and concrete cohomology**: we prove `LeibnizBimodule.coboundary_comp_coboundary = 0` in all degrees by Cartan induction, define cocycles `LeibnizBimodule.cocycles`, coboundaries `LeibnizBimodule.coboundaries`, concrete cohomology `LeibnizBimodule.cohomology`, and quotient projection `LeibnizBimodule.mkCohomology`.
2. **Categorical `ModuleCat R` cochain complex**: we bundle the complex as `LeibnizBimodule.cochainComplex` in `CochainComplex (ModuleCat R) ℕ` and establish the canonical linear equivalence `LeibnizBimodule.cohomologyEquivModuleCatHomology`.
3. **Low-degree bridges and nontriviality witness**: we construct currying equivalences in degrees `0`, `1`, `2`, `3`, identify concrete cohomology in degrees `0`, `1`, `2` with `HL0`, `HL1`, `HL2` (`LeibnizBimodule.cohomologyZeroEquivHL0`, `LeibnizBimodule.cohomologyOneEquivHL1`, `LeibnizBimodule.cohomologyTwoEquivHL2`), and exhibit a nontrivial degree-`2` cohomology witness over any nontrivial commutative ring.

**Main declarations**

- `LeibnizBimodule.coboundary_comp_coboundary`, `LeibnizBimodule.cocycles`, `LeibnizBimodule.coboundaries`, `LeibnizBimodule.cohomology`, `LeibnizBimodule.mkCohomology`, `LeibnizBimodule.cochainComplex`, `LeibnizBimodule.cohomologyEquivModuleCatHomology`: square-zero law, concrete Leibniz cohomology, and categorical `ModuleCat` cohomology equivalence.
- `LeibnizBimodule.cohomologyZeroEquivHL0`, `LeibnizBimodule.cohomologyOneEquivHL1`, `LeibnizBimodule.cohomologyTwoEquivHL2`, `LeibnizBimodule.nontrivial_cohomology_two_trivial`: low-degree cohomology identifications and nontriviality witness.

**Literature-linked results**

- *theorem, exact match* — Bundled cochain differential compatibility and nontriviality of HL² with trivial coefficients. (2 declarations; Loday & Pirashvili 1993)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Loday 1993](https://doi.org/10.5169/seals-60428), *Une version non commutative des algèbres de Lie: les algèbres de Leibniz*


### Contravariant Functoriality and Pirashvili's Antisymmetric Degree-Shift Isomorphism

`PaperLib.Topology.LeibnizCohomology.CochainComplex.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CochainComplex/Functoriality.lean) · 22 public theorems · 8 definitions · 434 lines

This module develops contravariant pullback along left Leibniz algebra homomorphisms and Pirashvili's degree-shift theorem for antisymmetric Leibniz bimodules:

1. **Contravariant pullback**: for a left Leibniz homomorphism `φ : LeibnizHom R L₁ L₂`, we define the pullback bimodule `LeibnizBimodule.comap`, the degree-`n` cochain pullback `LeibnizBimodule.cochainPullback`, commutation with the Loday–Pirashvili coboundary (`LeibnizBimodule.coboundary_cochainPullback`), and contravariant functoriality on Leibniz cohomology (`LeibnizBimodule.cohomologyPullback`, `LeibnizBimodule.cohomologyPullback_id`, `LeibnizBimodule.cohomologyPullback_comp`).
2. **Pirashvili's antisymmetric degree-shift isomorphism**: for any antisymmetric Leibniz bimodule `B`, we equip `L →ₗ[R] M` with the symmetric Leibniz bimodule structure `LeibnizBimodule.antisymShiftBimodule`, prove right-currying compatibility with coboundaries (`LeibnizBimodule.cochainCurryRightEquiv_coboundary_of_isAntisymmetric`), identify `HL^0(L; M) ≃ₗ[R] M`, prove `HL^{n+1}(L; M) ≃ₗ[R] HL^n(L; L →ₗ[R] M)` in all degrees `n ≥ 0` (`LeibnizBimodule.cohomologySuccEquivAntisymShift`), and instantiate the reduction on the canonical antisymmetric sub-bimodule `B.symKerBimodule`.

**Main declarations**

- `LeibnizBimodule.comap`, `LeibnizBimodule.cochainPullback`, `LeibnizBimodule.cohomologyPullback`: contravariant functoriality along `LeibnizHom`.
- `LeibnizBimodule.antisymShiftBimodule`, `LeibnizBimodule.cochainCurryRightEquiv`, `LeibnizBimodule.cohomologyZeroEquivOfIsAntisymmetric`, `LeibnizBimodule.cohomologySuccEquivAntisymShift`, `LeibnizBimodule.symKerCohomologySuccEquivAntisymShift`: Pirashvili's antisymmetric degree shift.

**Literature-linked results**

- *theorem, exact match* — Chain-map naturality of pullback and Pirashvili's cochain shift identity for antisymmetric bimodules. (4 declarations; Pirashvili 1994; Loday & Pirashvili 1993)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Pirashvili 1994](https://doi.org/10.5802/aif.1403), *On Leibniz homology*


### Courant–Dorfman Carrier, Symmetric Pairing, `2`-Form Graphs, and `B`-Field Shears

`PaperLib.Topology.LeibnizCohomology.CourantDorfman.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CourantDorfman/Defs.lean) · 59 public theorems · 14 definitions · 503 lines

This module defines the algebraic carrier and linear-algebraic structures underlying Courant–Dorfman algebras over an arbitrary commutative ring `R`:

1. **Dorfman carrier and symmetric pairing**: on `DorfmanAlgebra R G A := G × (G →ₗ[R] A)`, we provide constructors, projections, module structure, and the symmetric `A`-valued pairing `DorfmanAlgebra.pairing`.
2. **Strongly isotropic submodules and Dirac carrier**: we define `DorfmanAlgebra.IsStronglyIsotropic`, prove characteristic-free vanishing of `DorfmanAlgebra.pairing` on strongly isotropic submodules, and introduce the type synonym `DorfmanAlgebra.DiracSubalgebra`.
3. **Interior contractions, `2`-form graphs, and `B`-field shears**: we construct `DorfmanAlgebra.twoFormInterior`, `DorfmanAlgebra.graphEmbedding`, the strongly isotropic `2`-form graph `DorfmanAlgebra.twoFormGraph`, double contraction `DorfmanAlgebra.threeCochainInterior`, and the pairing-preserving `B`-field shear automorphism `DorfmanAlgebra.bFieldShear`.

**Main declarations**

- `DorfmanAlgebra`, `DorfmanAlgebra.mk`, `DorfmanAlgebra.fst`, `DorfmanAlgebra.snd`, `DorfmanAlgebra.pairing`, `DorfmanAlgebra.pairing_symm`: Dorfman carrier and symmetric pairing.
- `DorfmanAlgebra.IsStronglyIsotropic`, `DorfmanAlgebra.DiracSubalgebra`: strong isotropy and Dirac subalgebra carrier.
- `DorfmanAlgebra.twoFormInterior`, `DorfmanAlgebra.graphEmbedding`, `DorfmanAlgebra.twoFormGraph`, `DorfmanAlgebra.isStronglyIsotropic_twoFormGraph`, `DorfmanAlgebra.threeCochainInterior`, `DorfmanAlgebra.bFieldShear`, `DorfmanAlgebra.pairing_bFieldShear`: interior contractions, `2`-form graphs, and pairing-preserving `B`-field shears.

**Literature-linked results**

- *theorem, exact match* — Isotropy of skew-symmetric 2-form graphs and preservation of the symmetric pairing under B-field gauge shears. (2 declarations; Courant 1990; Liu, Weinstein & Xu 1997)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Courant 1990](https://doi.org/10.1090/s0002-9947-1990-0998124-1), *Dirac Manifolds*; [Liu, Weinstein & Xu 1997](https://doi.org/10.4310/jdg/1214459842), *Manin triples for Lie bialgebroids*; [Ševera 2017](https://doi.org/10.48550/arxiv.1707.00265), *Letters to Alan Weinstein about Courant algebroids*


### Courant–Dorfman Bracket, Left Leibniz Structure, Dirac Subalgebras, and `2`-Form Graphs

`PaperLib.Topology.LeibnizCohomology.CourantDorfman.Dirac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CourantDorfman/Dirac.lean) · 26 public theorems · 9 definitions · 503 lines

This module equips `DorfmanAlgebra R G A` with its differential operators and Courant–Dorfman bracket, establishes the unconditional left Leibniz algebra structure and Dirac subalgebra theory, characterizes closed presymplectic `2`-form graphs, and constructs a non-Lie polynomial derivation witness:

1. **Differential operators and Dorfman bracket**: `DorfmanAlgebra.extDerivZero`, `DorfmanAlgebra.formLieDeriv`, `DorfmanAlgebra.interiorExtDerivOne`, and the Courant–Dorfman `Bracket` instance.
2. **Left Leibniz algebra structure, anchor projection, and Courant defect**: `DorfmanAlgebra.instLeftLeibnizRing`, `DorfmanAlgebra.instLeftLeibnizAlgebra`, `DorfmanAlgebra.anchorHom`, `DorfmanAlgebra.lie_self_eq`, `DorfmanAlgebra.lie_add_swap_eq`, and `DorfmanAlgebra.extDerivZero_lie`.
3. **Dirac subalgebras and presymplectic `2`-form graphs**: `DorfmanAlgebra.IsDorfmanInvolutive`, induced `LieRing` and `LieAlgebra R` instances on `DorfmanAlgebra.DiracSubalgebra`, curvature formula `DorfmanAlgebra.twoFormGraph_lie_eq`, and the closure characterization `DorfmanAlgebra.isDorfmanInvolutive_twoFormGraph_iff`.
4. **Non-Lie polynomial derivation witness**: `DorfmanAlgebra.polynomialWitness`, `DorfmanAlgebra.exists_lie_self_ne_zero_polynomial`, `DorfmanAlgebra.leibnizKernel_ne_bot_polynomial`, and `DorfmanAlgebra.exists_stronglyIsotropic_and_dorfmanInvolutive_separation`.

**Main declarations**

- `DorfmanAlgebra.extDerivZero`, `DorfmanAlgebra.formLieDeriv`, `DorfmanAlgebra.interiorExtDerivOne`, `DorfmanAlgebra.instBracket`: differential operators and Dorfman bracket.
- `DorfmanAlgebra.instLeftLeibnizRing`, `DorfmanAlgebra.instLeftLeibnizAlgebra`, `DorfmanAlgebra.anchorHom`, `DorfmanAlgebra.lie_self_eq`, `DorfmanAlgebra.lie_add_swap_eq`, `DorfmanAlgebra.extDerivZero_lie`: left Leibniz algebra structure and Courant defect formulas.
- `DorfmanAlgebra.IsDorfmanInvolutive`, `DorfmanAlgebra.DiracSubalgebra.toLieRing`, `DorfmanAlgebra.DiracSubalgebra.toLieAlgebra`, `DorfmanAlgebra.twoFormGraph_lie_eq`, `DorfmanAlgebra.isDorfmanInvolutive_twoFormGraph_iff`: Dirac subalgebras and presymplectic graphs.
- `DorfmanAlgebra.polynomialWitness`, `DorfmanAlgebra.exists_lie_self_ne_zero_polynomial`, `DorfmanAlgebra.leibnizKernel_ne_bot_polynomial`: non-Lie polynomial derivation witness.

**Literature-linked results**

- *theorem, exact match* — Skew-symmetrization defect identity [u, v] + [v, u] = d⟨u, v⟩, skew-symmetry on isotropic subalgebras, and Courant's theorem that the graph of a 2-form ω is involutive iff dω = 0. (4 declarations; Courant 1990; Liu, Weinstein & Xu 1997)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Courant 1990](https://doi.org/10.1090/s0002-9947-1990-0998124-1), *Dirac Manifolds*; [Liu, Weinstein & Xu 1997](https://doi.org/10.4310/jdg/1214459842), *Manin triples for Lie bialgebroids*; [Loday 1993](https://doi.org/10.5169/seals-60428), *Une version non commutative des algèbres de Lie: les algèbres de Leibniz*


### Ševera `3`-Cocycle Twists, `B`-Field Gauge Classification, and Smooth Lie Algebroid Realizations

`PaperLib.Topology.LeibnizCohomology.CourantDorfman.SeveraTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/CourantDorfman/SeveraTwist.lean) · 16 public theorems · 7 definitions · 502 lines

This module characterizes trilinear twists of the Courant–Dorfman bracket via Loday–Pirashvili `3`-cocycles, proves Ševera's degree-`3` Chevalley–Eilenberg cohomology classification of `B`-field gauge equivalences, and instantiates the Dorfman construction on smooth real Lie algebroids:

1. **Leibniz `3`-cocycle twists and Ševera `B`-field gauge classification**: for any trilinear Leibniz `3`-cochain `η`, we define `DorfmanAlgebra.twistedBracket η`, prove that it satisfies the left Leibniz identity on all triples if and only if `(LeibnizBimodule.ofLieModule R G A).coboundary 3 η = 0`, equip cocycle twists `DorfmanAlgebra.TwistedDorfmanAlgebra η` with `LeftLeibnizRing` and `LeftLeibnizAlgebra R`, prove the exact intertwining criterion `η₁ - η₂ = δ² B`, bundle `DorfmanAlgebra.bFieldShearLeibnizEquiv`, and establish Ševera's degree-`3` Chevalley–Eilenberg cohomology classification of `B`-field gauge equivalence classes (`DorfmanAlgebra.exists_bFieldShear_twistedBracket_iff_mkChevalleyCohomology_eq`).
2. **Smooth Lie algebroid and tangent Dorfman realizations**: for any smooth real Lie algebroid `A` (`TauCeti.LieAlgebroid`) over a Hausdorff finite-dimensional manifold `M` with smooth underlying vector bundle, we define `LieAlgebroid.DorfmanSectionAlgebra` with its canonical `LeftLeibnizAlgebra ℝ` structure and surjective anchor `LieAlgebroid.dorfmanAnchorHom`, and prove that the tangent Dorfman algebra over `ℝ` has a nonzero diagonal bracket (`LieAlgebroid.exists_tangent_dorfman_lie_self_ne_zero`).

**Main declarations**

- `DorfmanAlgebra.twistedBracket`, `DorfmanAlgebra.twistedBracket_leibniz_iff`, `DorfmanAlgebra.TwistedDorfmanAlgebra`, `DorfmanAlgebra.bFieldShear_twistedBracket_iff`, `DorfmanAlgebra.bFieldShearLeibnizEquiv`, `DorfmanAlgebra.exists_bFieldShear_twistedBracket_iff_mkChevalleyCohomology_eq`: `3`-cocycle twists and Ševera `B`-field gauge classification.
- `LieAlgebroid.DorfmanSectionAlgebra`, `LieAlgebroid.dorfmanAnchorHom`, `LieAlgebroid.dorfmanAnchorHom_surjective`, `LieAlgebroid.exists_tangent_dorfman_lie_self_ne_zero`: smooth Lie algebroid and tangent Dorfman algebras.

**Literature-linked results**

- *theorem, exact match* — Characterization of twisted Dorfman brackets satisfying the Leibniz identity via closed 3-forms and Ševera's H³ classification up to B-field gauge transformations. (3 declarations; Ševera 2017)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Ševera 2017](https://doi.org/10.48550/arxiv.1707.00265), *Letters to Alan Weinstein about Courant algebroids*; [Liu, Weinstein & Xu 1997](https://doi.org/10.4310/jdg/1214459842), *Manin triples for Lie bialgebroids*


### Lodder's De Rham-to-Leibniz Cochain Realization on Smooth Manifolds

`PaperLib.Topology.LeibnizCohomology.DeRhamBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LeibnizCohomology/DeRhamBridge.lean) · 56 public theorems · 17 definitions · 1,103 lines

This module formalizes Palais and Lodder's realization of the de Rham complex of a smooth real manifold inside the Chevalley–Eilenberg and Loday–Pirashvili Leibniz cochain complexes of the Lie algebra of smooth vector fields with coefficients in smooth real-valued functions:

1. **Vector-field evaluation of smooth differential forms**: on any smooth real manifold `M` modelled on a finite-dimensional real normed space `E` (possibly with boundary or corners), evaluating a smooth real `k`-form `φ : SmoothForm I M ℝ k` on `k` smooth vector fields `X : Fin k → (LieAlgebroid.tangent I M).Sections` defines a smooth real function `SmoothForm.evalSections I φ X : C^∞⟮I, M; ℝ⟯`. Bundling across `X` and `φ` produces the Chevalley–Eilenberg evaluation homomorphism `SmoothForm.toChevalleyCochain I k` and the multilinear Leibniz evaluation homomorphism `SmoothForm.toLeibnizCochain I k`.
2. **Palais–Lodder exterior-to-Leibniz cochain theorem**: when `M` is Hausdorff (`[T2Space M]`), so smooth functions `C^∞⟮I, M; ℝ⟯` form a Lie module and symmetric Leibniz bimodule over `(LieAlgebroid.tangent I M).Sections` via directional differentiation, the evaluation maps intertwine the manifold exterior derivative `mextDerivₗ` with the Chevalley–Eilenberg and Loday–Pirashvili coboundaries in every degree `k ≥ 0` (`SmoothForm.toChevalleyCochain_mextDerivₗ`, `SmoothForm.toLeibnizCochain_mextDerivₗ`). Assembling all degrees yields `ModuleCat ℝ` cochain-complex morphisms `SmoothForm.deRhamToChevalleyChainMap` and `SmoothForm.deRhamToLeibnizChainMap`, together with the Lodder cohomology homomorphisms `DeRhamCohomology.toChevalleyCohomology` and `DeRhamCohomology.toLeibnizCohomology` satisfying `toLeibnizCohomology = κ^k ∘ toChevalleyCohomology`.
3. **Degree-zero de Rham-to-Leibniz isomorphism**: in degree `0`, `SmoothForm.toLeibnizCochainZeroEquiv` identifies smooth `0`-forms with degree-`0` multilinear Leibniz cochains, global smooth vector-bundle section extension shows that a `0`-form is closed if and only if its Leibniz cochain is a `0`-cocycle, and the induced degree-`0` Lodder map lifts to an explicit `ℝ`-linear isomorphism `DeRhamCohomology.toLeibnizCohomologyZeroEquiv` (and `DeRhamCohomology.toChevalleyCohomologyZeroEquiv`).
4. **Non-vanishing topological class of the circle time form**: on the compact circle `AddCircle p` (`0 < p`), evaluating the closed angular time `1`-form `AddCircle.timeForm p` on the unit smooth vector field `AddCircle.unitTangentSection p` gives the constant function `1`. By Rolle's theorem along the periodic universal cover `ℝ → AddCircle p`, `toLeibnizCochain 𝓘(ℝ) 1 (timeForm p)` is not a Leibniz `1`-coboundary; consequently, its Lodder image in `HL^1(Γ(T(AddCircle p)); C^∞(AddCircle p))` is nonzero, the degree-`1` Lodder homomorphism on `AddCircle p` is nonzero, and the first Leibniz cohomology space of vector fields on `AddCircle p` is nontrivial.

**Main declarations**

- `SmoothForm.evalSections`, `SmoothForm.toChevalleyCochain`, `SmoothForm.toLeibnizCochain`: smooth evaluation of differential `k`-forms on smooth vector fields and bundled Chevalley–Eilenberg / Leibniz cochain homomorphisms.
- `SmoothForm.toChevalleyCochain_mextDerivₗ`, `SmoothForm.toLeibnizCochain_mextDerivₗ`: Palais–Lodder cochain compatibility in all degrees `k ≥ 0`.
- `SmoothForm.deRhamToChevalleyChainMap`, `SmoothForm.deRhamToLeibnizChainMap`, `SmoothForm.deRhamToLeibnizChainMap_eq_comp`: categorical cochain-complex morphisms and their comparison factorization.
- `DeRhamCohomology.toChevalleyCohomology`, `DeRhamCohomology.toLeibnizCohomology`, `DeRhamCohomology.toLeibnizCohomology_eq_comp`: Lodder cohomology homomorphisms from de Rham cohomology to Chevalley–Eilenberg and Leibniz cohomology.
- `SmoothForm.toFunctionsZeroEquiv`, `SmoothForm.toLeibnizCochainZeroEquiv`, `SmoothForm.mem_closedForms_zero_iff_toLeibnizCochain_mem_cocycles`, `DeRhamCohomology.toLeibnizCohomologyZeroEquiv`, `DeRhamCohomology.toChevalleyCohomologyZeroEquiv`: degree-`0` cochain and cohomology isomorphisms.
- `AddCircle.unitTangentSection`, `AddCircle.timeFormClosed`, `AddCircle.timeFormDeRhamClass`, `AddCircle.toLeibnizCochain_timeForm_notMem_coboundaries`, `AddCircle.toLeibnizCohomology_timeFormDeRhamClass_ne_zero`, `AddCircle.toLeibnizCohomology_one_ne_zero`, `AddCircle.nontrivial_tangentLeibnizCohomology_one`: non-vanishing of the circle time class in degree-`1` Leibniz cohomology.

**Literature-linked results**

- *theorem, exact match* — Nonvanishing of the fundamental 1-form [dθ] ∈ H¹_dR(S¹) under the Palais–Lodder maps into H¹(Vect(S¹); C^∞(S¹)) and HL¹(Vect(S¹); C^∞(S¹)). (3 declarations; Lodder 1998; Palais 1954)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Lodder 1998](https://doi.org/10.5802/aif.1611), *Leibniz cohomology for differentiable manifolds*; [Palais 1954](https://doi.org/10.1090/s0002-9939-1954-0065996-0), *A Definition of the Exterior Derivative in Terms of Lie Derivatives*


