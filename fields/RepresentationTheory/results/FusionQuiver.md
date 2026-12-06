# Fusion Quiver

Area `PaperLib.RepresentationTheory.FusionQuiver` of DeepMind's PaperLib: 27 modules, 956 public theorems, 474 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BosonizationWitness` | 10 | Sign, Exterior, and Sweedler Bosonization Witnesses for Yetter–Drinfeld Modules |
| `BoundQuiverArtin` | 22 | Admissible Bound Quivers, Artin-Algebra Package, and Auslander–Reiten Sequences |
| `CartanCalculus` | 20 | Tamarkin–Tsygan Cartan Calculus on Hochschild and Cyclic Homology |
| `CartanLieAction` | 62 | Chain and Homology Lie Actions of Derivations on Hochschild and Cyclic Complexes |
| `CleftBiGalois` | 22 | Cleft Comodule Algebras, Doi–Takeuchi Classification, and Schauenburg Bi-Galois Objects |
| `CocycleGauge` | 48 | Hopf $2$-Cocycle Cohomology and Slice Calculus |
| `CyclicCartan` | 83 | Negative, Periodic, and Bicomplex Cyclic Homology and Exact Sequences |
| `DeligneProduct` | 14 | Künneth Grothendieck Ring, Kronecker $S$-Matrix, and Modular Witnesses for Deligne Products |
| `DrinfeldTwist` | 15 | Dual Drinfeld Twists and Semisimple–Cosemisimple / Larson–Radford Theory |
| `FusionModularTensor` | 56 | Categorical $T$-Matrices, Gauss Sums, and Modular $(S, T)$-Relations |
| `HighestWeightTilting` | 81 | Highest-Weight Categories, Finite Filtrations, and Characteristic Tilting Objects |
| `HochschildCap` | 19 | Hochschild Cap Contraction and Cohomology–Homology Cap Pairing |
| `HochschildCochains` | 62 | Algebra Hochschild Cochains, Brace Operations, and Pre-Lie Homotopy |
| `HochschildGerstenhaber` | 16 | Gerstenhaber Algebra Structure on Algebra Hochschild Cohomology |
| `HochschildTwoBrace` | 9 | Gerstenhaber–Voronov `2`-Brace Coboundary, Cup Leibniz Rule, and Cup-Circle Law |
| `MultitensorCenterAdjunction` | 8 | Drinfeld Center Induction Adjunction for Multitensor Categories |
| `OstrikModule` | 34 | Indecomposable Module Categories and Ostrik's Reconstruction Theorem |
| `QuiverHallExtensions` | 18 | Nontrivial $A_2$ Arrow Extensions and Simple Product Formulas in Hall Algebras |
| `QuiverHallSerre` | 6 | Quantum Serre Relations for $A_2$ Quivers in Euler-Twisted Hall Algebras |
| `QuiverHallStability` | 72 | Quiver Ringel–Hall Algebras and Elementary Simple Relations |
| `QuiverKingStability` | 26 | Abelian Subcategories of King Semistable and Polystable Quiver Representations |
| `QuiverRootTheory` | 36 | Quiver Weyl Groups, Coxeter Positivity, Kac Root Dichotomy, and Gabriel's Bijection |
| `TwistedDouble` | 79 | Dijkgraaf--Pasquier--Roche Twisted Quantum Double Representations |
| `TwistedDoubleCenter` | 1 | Drinfeld Center Equivalence, Abelianness, and Rigidity for $D^\omega(G)$ |
| `TwistedDoubleRecovery` | 4 | Untwisted Recovery and $\mathbb{Z}/2\mathbb{Z}$ Witness for $D^\omega(G)$ |
| `YetterDrinfeldBosonization` | 75 | Group-Algebra Yetter–Drinfeld Bridge, Braided Hopf Algebras, and Radford–Majid Bosonization |
| `YetterDrinfeldCategory` | 58 | General Hopf Yetter–Drinfeld Modules, Braided Monoidal Category, and Nichols Bridge |

### Sign, Exterior, and Sweedler Bosonization Witnesses for Yetter–Drinfeld Modules

`PaperLib.RepresentationTheory.FusionQuiver.BosonizationWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/BosonizationWitness.lean) · 10 public theorems · 6 definitions · 405 lines

This module constructs non-degenerate witnesses for the Yetter–Drinfeld and Radford–Majid bosonization API of `PaperLib.RepresentationTheory.FusionQuiver.YetterDrinfeldBosonization`, under standard Lean axioms:

- the rank-$1$ sign Yetter–Drinfeld module `HopfAlgebra.SignYD` over $R[\mathbb{Z}/2\mathbb{Z}]$;
- the exterior braided Hopf algebra `DualNumber R` in ${}^{R[\mathbb{Z}/2\mathbb{Z}]}_{R[\mathbb{Z}/2\mathbb{Z}]}\mathcal{YD}$;
- the explicit bialgebra isomorphism realizing Sweedler's $4$-dimensional Hopf algebra as $R[\varepsilon] \# R[\mathbb{Z}/2\mathbb{Z}] \simeq H_4(R)$;
- a negative witness showing that $H_4(\mathbb{Z})$ with left multiplication and regular left coaction fails the left-left Yetter–Drinfeld compatibility law.

**Main declarations**

- `HopfAlgebra.SignYD`, `HopfAlgebra.SignYD.sgnAlgHom`, `HopfAlgebra.SignYD.instLeftYetterDrinfeldModule`, `HopfAlgebra.SignYD.ydBraiding_tmul`.
- `HopfAlgebra.ExteriorYD.instCoalgebra`, `HopfAlgebra.ExteriorYD.instLeftComodule`, `HopfAlgebra.ExteriorYD.instLeftYetterDrinfeldModule`, `HopfAlgebra.ExteriorYD.instBraidedBialgebraInYD`, `HopfAlgebra.ExteriorYD.instBraidedHopfAlgebraInYD`.
- `HopfAlgebra.exteriorBosonizationSweedlerEquiv`, `HopfAlgebra.exists_not_leftYetterDrinfeldModule`.

**Literature-linked results**

- *theorem, close match* — Braided Hopf algebra structure on `DualNumber R` in `^{R[ℤ/2ℤ]}_{R[ℤ/2ℤ]}𝒴𝒟`, bosonization equivalence with `H_4(R)`, and counterexample witness failing left-left Yetter–Drinfeld compatibility. (27 declarations; Majid 1994; Radford 1985; Yetter 1990; Montgomery 1993)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Majid 1994](https://doi.org/10.1006/jabr.1994.1011), *Cross Products by Braided Groups and Bosonization*; [Radford 1985](https://doi.org/10.1016/0021-8693(85)90124-3), *The structure of Hopf algebras with a projection*; [Yetter 1990](https://doi.org/10.1017/s0305004100069139), *Quantum groups and representations of monoidal categories*


### Admissible Bound Quivers, Artin-Algebra Package, and Auslander–Reiten Sequences

`PaperLib.RepresentationTheory.FusionQuiver.BoundQuiverArtin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/BoundQuiverArtin.lean) · 22 public theorems · 19 definitions · 878 lines

This module develops finite-dimensional bound-quiver representation theory over a field `k`:

1. **Finite-dimensional bound representations:** `FdBoundQuiverRep k Q I` and its `k`-linear equivalence `fdBoundQuiverRepEquivFGModuleCat` with `FGModuleCat (pathAlgebra k Q ⧸ I)`.
2. **Artin-algebra package and Auslander–Reiten sequences:** finite dimensionality, basicness, Artinian/Noetherian structure, nilpotent Jacobson radical, radical layer equivalences `J / J^2 ≃ₗ[k] R_Q / R_Q^2 ≃ₗ[k] R_Q / (R_Q^2 + I)`, corner arrow-count formulas `finrank (e_b (J/J^2) e_a) = Nat.card (a ⟶ b)`, and Auslander–Reiten existence `exists_isAlmostSplit_fdBoundQuiverRep` for non-projective indecomposables.
3. **One-loop witness:** the truncated quotient `k Q_oneLoop / R^2 ≃ₐ[k] DualNumber k` and its explicit 1-dimensional non-projective indecomposable simple representation ending an almost split sequence.

**Public declarations** (extracted from source; the module docstring lists none)

`isFdBoundQuiverRep`, `isFdBoundQuiverRep_def`, `isFdBoundQuiverRep_iff`, `FdBoundQuiverRep`, `fdBoundToBound`, `isFinDim_iff_module_finite_boundQuiver`, `fdBoundQuiverRepEquivFGModuleCat`, `fdBoundQuiverRepEquivFGModuleCat_inverse_obj_obj`, `quotVertexIdempotent`, `quotVertexIdempotent_def`, `quotVertexIdempotent_eq_mk`, `quotVertexIdempotent_ne_zero`, `completeOrthogonalIdempotents_quotVertexIdempotent`, `pow_jacobson_quotient_eq_bot`, `isNilpotent_jacobson_quotient`, `isArtinianRing_boundQuiverQuotient`, `isNoetherianRing_boundQuiverQuotient`, `arrowIdealModSq`, `arrowIdealModSqSup`, `arrowIdealModSqSupEquiv`, `gradeOneEquivArrowIdealModSq`, `boundQuiverRadicalLayerEquivArrowIdealModSq`, `finrank_arrowIdealModSq_eq_card_arrows`, `finrank_arrowIdealModSqSup_eq_card_arrows`, `radicalLayerCorner`, `finrank_radicalLayerCorner_eq_card_hom`, `exists_isAlmostSplit_fdBoundQuiverRep`, `boundQuiver_artinAlgebra_package`, `oneLoopAdmissibleIdeal`, `isAdmissibleIdeal_oneLoopAdmissibleIdeal`, `oneLoopQuotSqEquivDualNumber`, `oneLoopSimpleFdBoundRep`, `oneLoopSimpleFdBoundRep_dimVector`, `indecomposable_oneLoopSimpleFdBoundRep`, `exists_isAlmostSplit_oneLoopSimpleFdBoundRep`, `not_projective_oneLoopSimpleFdBoundRep`

**Literature-linked results**

- *theorem, exact match* — Artinian/Noetherian structure and nilpotent Jacobson radical of admissible bound-quiver quotients, corner arrow-count formula `finrank(e_b (J/J²) e_a) = #(a ⟶ b)`, and existence of almost split sequences. (37 declarations; Assem, Simson & Skowroński 2006; Auslander, Reiten & Smalø 1995; Auslander & Reiten 1975)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Auslander & Reiten 1975](https://doi.org/10.1080/00927877508822046), *Representation theory of Artin algebras. III. Almost split sequences*


### Tamarkin–Tsygan Cartan Calculus on Hochschild and Cyclic Homology

`PaperLib.RepresentationTheory.FusionQuiver.CartanCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/CartanCalculus.lean) · 20 public theorems · 5 definitions · 751 lines

For a commutative ring `R` and associative unital `R`-algebra `A`, this module builds on the chain- and homology-level Lie derivatives of `PaperLib.RepresentationTheory.FusionQuiver.CartanLieAction` and the cap contraction of `PaperLib.RepresentationTheory.FusionQuiver.HochschildCap` to prove:

- the Tamarkin–Tsygan Cartan commutator identity `[L_D, ι_f] = ι_{[D̃, f]_G}` on chains (`chainLieDeriv_capContraction_sub`) and Hochschild homology (`homologyCap_lieDeriv_sub`), together with the degree-`0` identity `ι_{D̃} ∘ B_0 = L_D`;
- the inner contraction homotopy `chainInnerContraction z n : C_n(A) →ₗ[R] C_{n+1}(A)` showing that every inner derivation `ad_z` acts trivially on `HH_n(A)` and `HC_n(A)`;
- characteristic-free `R[X]` witnesses over any `[CommRing R] [Nontrivial R]` for `HH_0`, `HH_1` (via Kähler trace), `HC^{bic}_0`, `HC^-_1`, and `[L_{d/dX}, ι_X]([1]) = [1] ≠ 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`chainLieDeriv_capContraction_sub`, `homologyCap_lieDeriv_sub`, `capContraction_one_connesChainB_zero`, `chainInnerContraction`, `chainInnerContraction_def`, `chainInnerContraction_tprod`, `hochschildBoundary_chainInnerContraction_zero`, `hochschildBoundary_chainInnerContraction_add`, `chainInnerContraction_mem_cyclicRelSubmodule`, `cyclicChainInnerContraction`, `cyclicChainInnerContraction_mk`, `hochschildHomologyLieDeriv_innerDerivation_eq_zero`, `cyclicHomologyLieDeriv_innerDerivation_eq_zero`, `polynomialChainZeroEquiv`, `polynomialChainZeroEquiv_tprod`, `polynomialKaehlerTrace`, `polynomialKaehlerTrace_tprod`, `polynomialKaehlerTrace_hochschildBoundary_one`, `polynomialHomologyOneKaehlerTrace`, `polynomialHomologyOneKaehlerTrace_mk`, `hochschildHomologyLieDeriv_polynomialDerivative_zero_ne_zero`, `hochschildHomologyLieDeriv_polynomialDerivative_one_ne_zero`, `bicomplexCyclicHomologyLieDeriv_polynomialDerivative_zero_ne_zero`, `negativeCyclicHomologyLieDeriv_polynomialDerivative_one_ne_zero`, `cartanCommutator_polynomial_ne_zero`

**Literature-linked results**

- *theorem, close match* — Tamarkin–Tsygan Cartan commutator identity `[L_D, ι_f] = ι_{[D̃, f]_G}`, degree-0 identity `ι_{D̃} ∘ B_0 = L_D`, triviality of inner derivations on `HH_n(A)` and `HC_n(A)`, and polynomial witnesses. (20 declarations; Tamarkin & Tsygan 2000; Goodwillie 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*; [Tamarkin & Tsygan 2000](https://doi.org/10.48550/arxiv.math/0002116), *Noncommutative differential calculus, homotopy BV algebras and formality conjectures*


### Chain and Homology Lie Actions of Derivations on Hochschild and Cyclic Complexes

`PaperLib.RepresentationTheory.FusionQuiver.CartanLieAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/CartanLieAction.lean) · 62 public theorems · 20 definitions · 996 lines

For a commutative ring `R` and an associative unital `R`-algebra `A`, this module constructs the chain-level Lie derivative `chainLieDeriv R A D n : C_n(A) →ₗ[R] C_n(A)` of a derivation `D ∈ Der_R(A, A)` (`TauCeti.derivationLieAlgebra R A`) dual to the cochain Lie derivative of `PaperLib.RingTheory.CyclicCohomology.LieDerivative`, proves that it defines a Lie algebra homomorphism `chainLieDerivLieHom : Der_R(A, A) →ₗ⁅R⁆ End_R(C_n(A))` commuting with `t_n`, `N_n`, `d_i`, `b_n`, `b'_n`, `s_n`, and `B_n`, and induces `Der_R(A, A)`-actions on `HH_n(A)`, `HC_n(A)`, `HH^{\mathbb{Z}}_m(A)`, `HC^-_m(A)`, `HP_m(A)`, and `HC^{bic}_m(A)` compatible with `hochschildHomologyIntEquiv`, Connes' maps `I`, `B`, `u^-`, and Hood–Jones' maps `u`, `π`, `∂`, and `2`-periodicity under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`chainSlotMap`, `chainSlotMap_def`, `chainSlotMap_tprod`, `chainLieDeriv`, `chainLieDeriv_def`, `chainLieDeriv_eq_sum_chainSlotMap`, `chainLieDeriv_tprod`, `chainLieDeriv_zero`, `chainLieDeriv_add`, `chainLieDeriv_smul`, `chainLieDeriv_lie`, `chainLieDerivLieHom`, `coe_chainLieDerivLieHom`, `chainLieDeriv_cyclicChainOperator`, `chainLieDeriv_cyclicChainOperator_pow`, `chainLieDeriv_cyclicChainNorm`, `chainLieDeriv_hochschildChainFace`, `chainLieDeriv_hochschildBoundary`, `chainLieDeriv_barBoundary`, `chainLieDeriv_barChainContraction`, `chainLieDeriv_connesChainB`, `chainLieDeriv_mem_hochschildCycles`, `hochschildHomologyLieDeriv`, `hochschildHomologyLieDeriv_mk`, `hochschildHomologyLieDerivLieHom`, `coe_hochschildHomologyLieDerivLieHom`, `chainLieDeriv_mem_cyclicRelSubmodule`, `cyclicChainLieDeriv`, `cyclicChainLieDeriv_mk`, `cyclicChainLieDeriv_cyclicBoundary`, `cyclicChainLieDeriv_mem_cyclicCycles`, `cyclicHomologyLieDeriv`, `cyclicHomologyLieDeriv_mk`, `cyclicHomologyLieDerivLieHom`, `coe_cyclicHomologyLieDerivLieHom`, `toCyclic_hochschildHomologyLieDeriv`, `connesB_cyclicHomologyLieDeriv`, `chainLieDerivInt`, `chainLieDerivInt_ofNat`, `chainLieDerivInt_negSucc` …

**Literature-linked results**

- *theorem, close match* — Lie-homomorphism property of `chainLieDeriv` and compatibility with cyclic operators, Connes' boundary `B`, Connes' negative exact sequence, and the Hood–Jones maps and 2-periodicity. (62 declarations; Loday 1998; Goodwillie 1985; Hood & Jones 1987)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*; [Hood & Jones 1987](https://doi.org/10.1007/bf00539623), *Some algebraic properties of cyclic homology groups*


### Cleft Comodule Algebras, Doi–Takeuchi Classification, and Schauenburg Bi-Galois Objects

`PaperLib.RepresentationTheory.FusionQuiver.CleftBiGalois` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/CleftBiGalois.lean) · 22 public theorems · 15 definitions · 1,480 lines

Over commutative rings, this module develops one-sided crossed-product deformations `CleftDeform σ`, normalized cleaving maps `TauCeti.ComoduleAlgebra.CleavingMap`, the Doi–Takeuchi measuring cocycle `measuringCocycle` and cleft classification `cleftEquiv`, and Schauenburg's bi-Galois theorem `HopfAlgebra.CleftDeform.isBiGaloisObject` under standard Lean axioms.

**Main declarations**

- `HopfAlgebra.CleftDeform`, `TauCeti.ComoduleAlgebra.CleavingMap`, `TauCeti.ComoduleAlgebra.CleavingMap.measuringCocycle`, `TauCeti.ComoduleAlgebra.CleavingMap.cleftEquiv`, `HopfAlgebra.CleftDeform.isBiGaloisObject`, `TauCeti.ComoduleAlgebra.CleavingMap.isRightHopfGaloisObject`.

**Literature-linked results**

- *theorem, exact match* — Doi–Takeuchi characterization of cleft comodule algebras and Schauenburg's theorem that `CleftDeform σ` forms an `(L(σ), H)`-bi-Galois object. (32 declarations; Doi & Takeuchi 1986; Schauenburg 1996; Montgomery 1993)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Doi & Takeuchi 1986](https://doi.org/10.1080/00927878608823337), *Cleft comodule algebras for a bialgebra*; [Schauenburg 1996](https://doi.org/10.1080/00927879608825788), *Hopf bigalois extensions*


### Hopf $2$-Cocycle Cohomology and Slice Calculus

`PaperLib.RepresentationTheory.FusionQuiver.CocycleGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/CocycleGauge.lean) · 48 public theorems · 13 definitions · 715 lines

Over commutative semirings and rings, this module develops convolution-slice operators (`HopfAlgebra.lSlice`, `HopfAlgebra.rSlice`), normalized convolution-invertible $1$-cochains (`HopfAlgebra.NormalizedOneCochain`), cohomologous Hopf $2$-cocycles (`HopfAlgebra.TwoCocycle.Cohomologous`), and the gauge bialgebra isomorphism `HopfAlgebra.TwoCocycle.gaugeBialgEquiv` under standard Lean axioms.

**Main declarations**

- `HopfAlgebra.lSlice`, `HopfAlgebra.rSlice`, `HopfAlgebra.sum_coassoc`, `HopfAlgebra.sum_coassoc₄`.
- `HopfAlgebra.NormalizedOneCochain`, `HopfAlgebra.NormalizedOneCochain.mulCoalgHom`, `HopfAlgebra.TwoCocycle.CohomologousVia`, `HopfAlgebra.TwoCocycle.Cohomologous`, `HopfAlgebra.TwoCocycle.gaugeMap`, `HopfAlgebra.TwoCocycle.gaugeCoalgHom`, `HopfAlgebra.TwoCocycle.gaugeBialgEquiv`.

**Literature-linked results**

- *theorem, exact match* — Coassociativity slice calculus, equivalence relation of Hopf 2-cocycle cohomology, and bialgebra isomorphism between gauge-equivalent cocycle deformations. (48 declarations; Doi & Takeuchi 1986; Majid 1995; Montgomery 1993)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Doi & Takeuchi 1986](https://doi.org/10.1080/00927878608823337), *Cleft comodule algebras for a bialgebra*


### Negative, Periodic, and Bicomplex Cyclic Homology and Exact Sequences

`PaperLib.RepresentationTheory.FusionQuiver.CyclicCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/CyclicCartan.lean) · 83 public theorems · 59 definitions · 1,331 lines

Flags: 4 formalization caveats

For a commutative ring `R` and associative unital `R`-algebra `A`, this module extends the Hochschild mixed chain complex `(C_*(A), b, B)` of `PaperLib.RingTheory.CyclicCohomology.HochschildHomology` to integer degrees (zero in negative degrees) and constructs:

- negative, periodic (`2`-periodic `HP_{n+2}(A) ≃ₗ[R] HP_n(A)`), and positive `(b, B)` cyclic complexes `(CC^-_*, d^-)`, `(CC^{per}_*, d^{per})`, `(CC^+_*, d^+)` and their homologies `HC^-_*`, `HP_*`, `HC^{bic}_*`;
- Connes' negative exact sequence (`HC^-_{n+2} → HC^-_n → HH_n → HC^-_{n+1}`) and the Hood–Jones short and long exact sequences (`HC^-_{n+2} → HP_n → HC^{bic}_n → HC^-_{n+1}`).

**Public declarations** (extracted from source; the module docstring lists none)

`gradedCast`, `gradedCast_refl`, `gradedCast_trans`, `gradedCycles`, `mem_gradedCycles_iff`, `gradedBoundaries`, `mem_gradedBoundaries_iff`, `gradedHomology`, `mk`, `mk_surjective`, `mk_eq_zero_iff`, `mk_add`, `mk_sub`, `mk_smul`, `desc`, `desc_mk`, `cast`, `cast_refl`, `cast_mk`, `liftMap`, `liftMap_mk`, `hochschildChainsCast`, `hochschildChainsCast_refl`, `hochschildChainsCast_trans`, `hochschildChainsCast_tprod`, `hochschildChainsInt`, `hochschildIntCast`, `hochschildChainsInt_eq_zero_of_neg`, `hochschildBoundaryInt`, `hochschildBoundaryInt_zero`, `hochschildBoundaryInt_negSucc`, `hochschildBoundaryInt_ofNat_succ`, `connesChainBInt`, `connesChainBInt_negSucc`, `connesChainBInt_ofNat`, `hochschildBoundaryInt_apply_self`, `hochschildBoundaryInt_comp_self`, `connesChainBInt_apply_self`, `connesChainBInt_comp_self`, `connesChainBInt_hochschildBoundaryInt_add` …

**Literature-linked results**

- *theorem, exact match* — 2-periodicity `HP_{n+2}(A) ≃ₗ[R] HP_n(A)`, Connes' negative cyclic exact sequence, and the Hood–Jones exact sequence relating `HC^-_*`, `HP_*`, and `HC^{bic}_*`. (85 declarations; Connes 1985; Hood & Jones 1987; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*; [Hood & Jones 1987](https://doi.org/10.1007/bf00539623), *Some algebraic properties of cyclic homology groups*


### Künneth Grothendieck Ring, Kronecker $S$-Matrix, and Modular Witnesses for Deligne Products

`PaperLib.RepresentationTheory.FusionQuiver.DeligneProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/DeligneProduct.lean) · 14 public theorems · 4 definitions · 337 lines

Extends the canonical categorical Deligne tensor product `CategoryTheory.DeligneProd` from `PaperLib.CategoryTheory.FusionCategory.DeligneProduct` with:

- Künneth $\mathbb{Z}$-linear, additive, and ring equivalences on split Grothendieck groups and rings `TauCeti.SplitK0`: `CategoryTheory.deligneSplitK0BasisEquiv`, `CategoryTheory.deligneSplitK0BasisEquiv_simpleBasis`, `CategoryTheory.deligneSplitK0LinearEquiv`, `CategoryTheory.deligneSplitK0AddEquiv`, `CategoryTheory.deligneSplitK0BasisEquiv_of`, `CategoryTheory.deligneSplitK0AddEquiv_of`, and `CategoryTheory.deligneSplitK0RingEquiv`;
- the matrix-level Kronecker factorization `CategoryTheory.reindex_categoricalSMatrix_deligneProd` of `CategoryTheory.categoricalSMatrix` along `CategoryTheory.deligneSimpleClassesEquiv`;
- the modularity convenience theorem `CategoryTheory.isModularCategory_deligneProd`; and
- concrete non-degenerate intended-domain fusion and modular witnesses `CategoryTheory.deligneProd_pointedSemion_zmodThree_witness` and `CategoryTheory.exists_isModularCategory_deligneProd`,

**Public declarations** (extracted from source; the module docstring lists none)

`deligneSplitK0BasisEquiv`, `deligneSplitK0BasisEquiv_simpleBasis`, `deligneSplitK0LinearEquiv`, `deligneSplitK0LinearEquiv_def`, `deligneSplitK0LinearEquiv_symm_apply`, `deligneSplitK0AddEquiv`, `deligneSplitK0AddEquiv_def`, `deligneSplitK0BasisEquiv_of`, `deligneSplitK0LinearEquiv_of`, `deligneSplitK0AddEquiv_of`, `deligneSplitK0RingEquiv`, `deligneSplitK0RingEquiv_toAddEquiv`, `deligneSplitK0RingEquiv_of`, `deligneSplitK0RingEquiv_symm_tmul`, `reindex_categoricalSMatrix_deligneProd`, `isModularCategory_deligneProd`, `deligneProd_pointedSemion_zmodThree_witness`, `exists_isModularCategory_deligneProd`

**Literature-linked results**

- *theorem, exact match* — Kronecker tensor factorization of the categorical `S`-matrix on `𝒞 boxtimes 𝒟`, closure of modular categories under Deligne product, and semion `boxtimes` pointed `ℤ/3ℤ` witnesses. (14 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Etingof, Nikshych & Ostrik 2005; Bakalov & Kirillov 2000)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*


### Dual Drinfeld Twists and Semisimple–Cosemisimple / Larson–Radford Theory

`PaperLib.RepresentationTheory.FusionQuiver.DrinfeldTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/DrinfeldTwist.lean) · 15 public theorems · 18 definitions · 1,355 lines

Over commutative rings and fields, this module constructs dual Drinfeld comultiplication twists `HopfAlgebra.DrinfeldTwist` and `HopfAlgebra.DrinfeldTwistDeform` with their monoidal equivalence of module categories `HopfAlgebra.DrinfeldTwist.modEquivalence`, together with semisimple–cosemisimple duality `HopfAlgebra.isSemisimpleRing_convolutionDual_iff`, the Larson–Radford involutive antipode criterion, and the Sweedler four-dimensional sharpness theorem under standard Lean axioms.

**Main declarations**

- `HopfAlgebra.DrinfeldTwist`, `HopfAlgebra.DrinfeldTwist.twistUnit`, `HopfAlgebra.DrinfeldTwistDeform`, `HopfAlgebra.DrinfeldTwist.modEquivalence`.
- `HopfAlgebra.isSemisimpleRing_convolutionDual_iff`, `HopfAlgebra.counit_mul_cointegral_one_eq_trace_antipode_sq`, `HopfAlgebra.semisimple_and_unimodular_of_antipode_sq_eq_id`, `HopfAlgebra.SweedlerFour.antipode_pow_four_and_not_semisimple`.

**Literature-linked results**

- *theorem, exact match* — Hopf algebra axioms for `DrinfeldTwistDeform` and monoidal equivalence of module categories across a Drinfeld twist. (16 declarations; Drinfeld 1990; Kassel 1995)
- *theorem, exact match* — Equivalence between cosemisimplicity of `H` and semisimplicity of `H^*`, Larson–Radford trace formula for `S²`, semisimplicity/unimodularity when `S² = id` and `dim H ∈ k^×`, and `H_4` order-4 sharpness. (4 declarations; Larson & Radford 1988; Montgomery 1993)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Drinfeld 1990](https://zbmath.org/?q=an:0718.16033), *Quasi-Hopf algebras*; [Larson & Radford 1988](https://doi.org/10.1016/0021-8693(88)90107-x), *Finite dimensional cosemisimple Hopf algebras in characteristic 0 are semisimple*


### Categorical $T$-Matrices, Gauss Sums, and Modular $(S, T)$-Relations

`PaperLib.RepresentationTheory.FusionQuiver.FusionModularTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/FusionModularTensor.lean) · 56 public theorems · 10 definitions · 699 lines

Flags: 1 formalization caveat

Develops categorical twist scalars, $T$-matrices, and Gauss sums on ribbon and balanced spherical categories, modular $(S, T, C)$-relations and Gauss-sum norm identities on `ModularFusionRing`, concrete self-dual and chiral witnesses (`semion`, `fibonacci`, `chiralZ3`), and transfer across `IsModularRealization` under standard Lean axioms.

**Main declarations**

- **Categorical $T$-matrix and Gauss sums**: `CategoryTheory.categoricalTwistScalar`, `CategoryTheory.categoricalTwistScalar_def`, `CategoryTheory.categoricalTwistScalar_smul_id`, `CategoryTheory.categoricalTwistScalar_ne_zero`, `CategoryTheory.categoricalTwistScalar_inv`, `CategoryTheory.categoricalTMatrix`, `CategoryTheory.categoricalTMatrix_def`, `CategoryTheory.categoricalTMatrix_apply`, `CategoryTheory.categoricalGaussSumPos`, `CategoryTheory.categoricalGaussSumPos_def`, `CategoryTheory.categoricalGaussSumNeg`, `CategoryTheory.categoricalGaussSumNeg_def`.
- **Modular $(S, T, C)$-relations and Gauss sums on `ModularFusionRing`**: `CategoryTheory.ModularFusionRing.tMatrix`, `CategoryTheory.ModularFusionRing.tMatrixInv`, `CategoryTheory.ModularFusionRing.chargeConjMatrix`, `CategoryTheory.ModularFusionRing.gaussSumPos`, `CategoryTheory.ModularFusionRing.gaussSumNeg`, `CategoryTheory.ModularFusionRing.centralCharge`, `CategoryTheory.ModularFusionRing.sMatrix_sq`, `CategoryTheory.ModularFusionRing.sMatrix_mul_chargeConjMatrix`, `CategoryTheory.ModularFusionRing.chargeConjMatrix_mul_sMatrix`, `CategoryTheory.ModularFusionRing.fusion_dual_left_swap`, `CategoryTheory.ModularFusionRing.sMatrix_mul_tMatrix_mul_sMatrix`, `CategoryTheory.ModularFusionRing.sMatrix_mul_tMatrixInv_mul_sMatrix`, `CategoryTheory.ModularFusionRing.sMatrix_mul_tMatrix_pow_three`, `CategoryTheory.ModularFusionRing.sMatrix_mul_tMatrixInv_pow_three`, `CategoryTheory.ModularFusionRing.conj_sMatrix_mul_tMatrix_pow_three`, `CategoryTheory.ModularFusionRing.sMatrix_mul_tMatrix_pow_three_of_selfDual`, `CategoryTheory.ModularFusionRing.gaussSumPos_mul_gaussSumNeg`, `CategoryTheory.ModularFusionRing.norm_gaussSumPos`, `CategoryTheory.ModularFusionRing.norm_gaussSumNeg`, `CategoryTheory.ModularFusionRing.norm_centralCharge`, `CategoryTheory.ModularFusionRing.gaussSumPos_rev`, `CategoryTheory.ModularFusionRing.gaussSumNeg_rev`, `CategoryTheory.ModularFusionRing.gaussSumPos_deligneProd`, `CategoryTheory.ModularFusionRing.gaussSumNeg_deligneProd`, `CategoryTheory.ModularFusionRing.centralCharge_deligneProd`.
- **Witnesses and realization transfer**: `CategoryTheory.ModularFusionRing.semion_sMatrix_mul_tMatrix_pow_three`, `CategoryTheory.ModularFusionRing.fibonacci_sMatrix_mul_tMatrix_pow_three`, `CategoryTheory.ModularFusionRing.chiralZ3_sMatrix_mul_tMatrix_pow_three_ne`, `CategoryTheory.IsModularRealization.categoricalTwistScalar_eq`, `CategoryTheory.IsModularRealization.reindex_categoricalTMatrix`, `CategoryTheory.IsModularRealization.categoricalGaussSumPos_eq`, `CategoryTheory.IsModularRealization.categoricalGaussSumNeg_eq`, `CategoryTheory.IsModularRealization.categoricalGaussSum_mul`.

**Literature-linked results**

- *theorem, exact match* — Projective modular group identities `S² = D · C` and `(ST)³ = τ^+ · S²`, Gauss-sum norm `τ^+ τ^- = D` (`|ξ| = 1`), Deligne-product multiplicativity, and Semion, Fibonacci, and chiral `ℤ/3ℤ` witnesses. (56 declarations; Bakalov & Kirillov 2000; Turaev 2010; Etingof, Gelaki, Nikshych & Ostrik 2015; Etingof, Nikshych & Ostrik 2005)

**Sources**: [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Turaev 2010](https://doi.org/10.1515/9783110221848), *Quantum Invariants of Knots and 3-Manifolds*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*


### Highest-Weight Categories, Finite Filtrations, and Characteristic Tilting Objects

`PaperLib.RepresentationTheory.FusionQuiver.HighestWeightTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/HighestWeightTilting.lean) · 81 public theorems · 17 definitions · 1,175 lines

This module develops finite $\mathcal{P}$-filtrations in abelian categories, the Cline--Parshall--Scott highest-weight category formalism with standard and costandard objects, Ringel's standard--costandard $\mathrm{Ext}$-orthogonality and finite homological dimension bounds on finite weight posets, the bridge to Bongartz--Miyashita tilting and cotilting objects, and a concrete non-semisimple witness on pointwise finite-dimensional representations of the oriented $A_2$ quiver over an arbitrary field. All results are proved under standard Lean axioms.

**Main declarations**

- `CategoryTheory.ObjectProperty.hasFiltrationOfLength`, `hasFiltration`: finite filtration hulls, closure properties, exact-functor preservation, double-filtration $\mathrm{Ext}$- and $\mathrm{Hom}$-vanishing, and homological dimension transfer.
- `CategoryTheory.Abelian.HighestWeightCategory`: Cline--Parshall--Scott highest-weight structure, $\mathcal{F}(\Delta)$, $\mathcal{F}(\nabla)$, $\mathcal{F}(\Delta) \cap \mathcal{F}(\nabla)$, $\mathrm{Ext}$-orthogonality, maximal-weight identifications, finite-poset dimension bounds, and the bridge to `IsTiltingObject` and `IsCotiltingObject`.
- `CategoryTheory.Abelian.kroneckerA2HighestWeightCategory`, `exists_ext_ne_zero_finDimKroneckerA2`, `isTiltingObject_finDimA2CharTilting`, `not_projective_finDimA2CharTilting`: non-semisimple $A_2$ witness with non-projective characteristic $1$-tilting object $P_1 \oplus S_1$.

**Literature-linked results**

- *theorem, exact match* — Standard–costandard `Ext`-orthogonality, finite projective/injective dimension bounds on finite weight posets, Ringel's bridge from `ℱ(Δ) ∩ ℱ(∇)` to tilting/cotilting objects, and non-semisimple `A₂` witness. (91 declarations; Cline, Parshall & Scott 1988; Ringel 1991)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Cline, Parshall & Scott 1988](https://doi.org/10.1515/crll.1988.391.85), *Finite dimensional algebras and highest weight categories.*; [Ringel 1991](https://doi.org/10.1007/bf02571521), *The category of modules with good filtrations over a quasi-hereditary algebra has almost split sequences*


### Hochschild Cap Contraction and Cohomology–Homology Cap Pairing

`PaperLib.RepresentationTheory.FusionQuiver.HochschildCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/HochschildCap.lean) · 19 public theorems · 7 definitions · 898 lines

Flags: 1 formalization caveat

For a commutative ring `R` and an associative unital `R`-algebra `A`, this module constructs the chain-level Hochschild cap contraction `ι_f : C_n(A) →ₗ[R] C_{n-p}(A)` (`Hochschild.capContraction`) pairing algebra cochains `f ∈ C^p(A, A)` with Hochschild chains `a_0 ⊗ ⋯ ⊗ a_n ↦ (a_0 * f(a_1, ..., a_p)) ⊗ a_{p+1} ⊗ ⋯ ⊗ a_n` (`0` when `n < p`), proves the cup-product action law `ι_f(ι_g(x)) = ι_{g ⌣ f}(x)`, unit law `ι_1 = id`, and coboundary identity `ι_{δ f}(x) = ι_f(b x) - (-1)^p b(ι_f x)`, and descends `ι` to the cohomology–homology cap pairing `homologyCap : HH_n(A) →ₗ[R] HH^p(A, A) →ₗ[R] HH_{n-p}(A)` under standard Lean axioms.

**Main declarations**

- `Hochschild.capContraction`, `Hochschild.capContraction_of_lt`, `Hochschild.capContraction_tprod`, `Hochschild.capContraction_zero`, `Hochschild.capContraction_one`, `Hochschild.capContraction_cast`, `Hochschild.capContraction_hochschildCup`, `Hochschild.capContraction_algebraHochschildCoboundary`, `Hochschild.capContraction_hochschildBoundary`, `Hochschild.capContraction_mem_hochschildCycles`.
- `Hochschild.hochschildChainsCast_boundary`, `Hochschild.hochschildChainsCast_mem_hochschildCycles`, `Hochschild.hochschildHomologyCast`, `Hochschild.homologyCap`, `Hochschild.homologyCap_mk`, `Hochschild.homologyCap_of_lt`, `Hochschild.homologyCap_cupUnit`, `Hochschild.homologyCap_cup`, `Hochschild.homologyCap_cast_right`.

**Literature-linked results**

- *theorem, exact match* — Cup-product module action law `ι_f(ι_g(x)) = ι_{g ⌣ f}(x)`, unit law `ι_1 = id`, boundary/coboundary compatibility `ι_{δf} = ι_f ∘ b - (-1)^p b ∘ ι_f`, and descent to homology. (19 declarations; Loday 1998; Tamarkin & Tsygan 2000; Gerstenhaber 1963)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Tamarkin & Tsygan 2000](https://doi.org/10.48550/arxiv.math/0002116), *Noncommutative differential calculus, homotopy BV algebras and formality conjectures*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Algebra Hochschild Cochains, Brace Operations, and Pre-Lie Homotopy

`PaperLib.RepresentationTheory.FusionQuiver.HochschildCochains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/HochschildCochains.lean) · 62 public theorems · 18 definitions · 1,175 lines

Flags: 1 formalization caveat

For any commutative ring `R` and associative unital `R`-algebra `A`, this module develops the cochain operations on `C^p(A, A) = MultilinearMap R (Fin p → A) A` compatible with `PaperLib.HochschildCohomology.BimoduleCohomology R A A` from `PaperLib.RingTheory.Homological.HochschildCohomology.BimoduleCohomology`: the associative unital cochain cup product, Gerstenhaber's slot-wise brace insertion `∘_i`, pre-Lie circle product `∘`, `2`-brace `x{y, z}`, Gerstenhaber and Koszul-normalized cochain brackets, the graded right pre-Lie identity, the graded Jacobi identity, and the brace homotopy and differential compatibility identities under standard Lean axioms.

**Main declarations**

- `Hochschild.algebraHochschildCochains`, `Hochschild.algebraHochschildCast`, `Hochschild.algebraHochschildCoboundary`, `Hochschild.bimoduleCohomologyCast`, `Hochschild.algebraHochschildCochainsZeroEquiv`.
- `Hochschild.hochschildCup`, `Hochschild.hochschildCupLinear`, `Hochschild.hochschildCupUnit`, `Hochschild.hochschildCup_assoc`, `Hochschild.hochschildCup_one_left`, `Hochschild.hochschildCup_one_right`.
- `Hochschild.hochschildBraceTuple`, `Hochschild.hochschildBraceSlice`, `Hochschild.hochschildBraceAt`, `Hochschild.hochschildBraceAtLinear`, `Hochschild.hochschildCircle`, `Hochschild.hochschildCircleLinear`, `Hochschild.hochschildTwoBrace`, `Hochschild.hochschildGerstenhaberBracket`, `Hochschild.koszulGerstenhaberBracket`, `Hochschild.hochschildMul`.
- `Hochschild.hochschildCircle_assoc_sub_eq_twoBrace_add`, `Hochschild.hochschildCircle_preLie`, `Hochschild.hochschildGerstenhaberBracket_jacobi`, `Hochschild.koszulGerstenhaberBracket_jacobi`, `Hochschild.algebraHochschildCoboundary_eq_circle_mul`, `Hochschild.algebraHochschildCoboundary_hochschildCircle`.

**Literature-linked results**

- *theorem, exact match* — Associativity of cochain cup product, right graded pre-Lie identity via symmetric `2`-brace cancellation, graded Jacobi identity on cochains, and differential `δ = -[-, μ]` identities. (62 declarations; Gerstenhaber 1963; Gerstenhaber & Voronov 1995)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Gerstenhaber & Voronov 1995](https://doi.org/10.1155/s1073792895000110), *Homotopy G-algebras and moduli space operad*


### Gerstenhaber Algebra Structure on Algebra Hochschild Cohomology

`PaperLib.RepresentationTheory.FusionQuiver.HochschildGerstenhaber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/HochschildGerstenhaber.lean) · 16 public theorems · 10 definitions · 1,409 lines

For any commutative ring `R` and associative unital `R`-algebra `A`, this module descends the cochain cup product and Koszul-normalized Gerstenhaber bracket from `PaperLib.RepresentationTheory.FusionQuiver.HochschildCochains` and `PaperLib.RepresentationTheory.FusionQuiver.HochschildTwoBrace` to algebraic Hochschild cohomology `PaperLib.HochschildCohomology.BimoduleCohomology R A A p`, constructs the `ℤ`-graded cohomology algebra `HH^*(A, A) = ⨁_{n : ℤ} HH^n(A, A)`, establishes its Koszul graded-commutative Gerstenhaber algebra structure (`TauCeti.IsGradedCommutative`, `TauCeti.IsGerstenhaberAlgebra`), and provides non-degenerate polynomial and matrix witnesses under standard Lean axioms.

**Main declarations**

- `Hochschild.hochschildCup_mem_cocycles`, `Hochschild.koszulGerstenhaberBracket_mem_cocycles`.
- `Hochschild.algebraHochschildCupUnit`, `Hochschild.algebraHochschildCup`, `Hochschild.algebraHochschildCup_assoc`, `Hochschild.algebraHochschildCup_one_left`, `Hochschild.algebraHochschildCup_one_right`, `Hochschild.algebraHochschildCup_comm_koszul`.
- `Hochschild.algebraHochschildKoszulBracket`, `Hochschild.algebraHochschildKoszulBracket_skew`, `Hochschild.algebraHochschildKoszulBracket_jacobi`, `Hochschild.algebraHochschildKoszulBracket_cup_right`, `Hochschild.algebraHochschildKoszulBracket_derivation_center`.
- `Hochschild.intAlgebraHochschildCohomology`, `Hochschild.gradedHochschildCohomology`, `Hochschild.gradedHochschildCohomologyGrading`, `Hochschild.gradedHochschildGerstenhaberBracket`, `Hochschild.instGradedAlgebraGradedHochschildCohomology`, `Hochschild.instIsGradedCommutativeGradedHochschildCohomology`, `Hochschild.instIsGerstenhaberAlgebraGradedHochschildCohomology`.
- Concrete witnesses: `Hochschild.gradedHochschildGerstenhaberBracket_polynomial_ne_zero`, `Hochschild.innerDerivation_matrix_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Gerstenhaber's theorem establishing Koszul graded commutativity of cup product, shifted graded Lie bracket axioms, graded Poisson/Leibniz derivation law on `HH^*(A, A)`, and polynomial/matrix witnesses. (27 declarations; Gerstenhaber 1963)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Gerstenhaber–Voronov `2`-Brace Coboundary, Cup Leibniz Rule, and Cup-Circle Law

`PaperLib.RepresentationTheory.FusionQuiver.HochschildTwoBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/HochschildTwoBrace.lean) · 9 public theorems · 2 definitions · 1,191 lines

For any commutative ring `R` and associative unital `R`-algebra `A`, this module proves Gerstenhaber–Voronov's `2`-brace coboundary homotopy identity on Hochschild cochains `C^p(A, A)` (`p ≥ 2`), deduces that the multiplication `2`-cochain `μ` is a Hochschild `2`-cocycle and that the cochain cup product satisfies the differential graded Leibniz rule `δ(f ⌣ g) = (δ f) ⌣ g + (-1)^p • (f ⌣ (δ g))`, and proves the right cup-circle derivation identity `(y ⌣ z) ∘ x = (y ∘ x) ⌣ z + (-1)^{q(p-1)} • y ⌣ (z ∘ x)` under standard Lean axioms.

**Main declarations**

- `Hochschild.zero_hochschildTwoBrace`, `Hochschild.hochschildTwoBrace_zero_mid`, `Hochschild.hochschildTwoBrace_zero_right`.
- `Hochschild.algebraHochschildCoboundary_hochschildGerstenhaberBracket`, `Hochschild.algebraHochschildCoboundary_koszulGerstenhaberBracket`.
- `Hochschild.algebraHochschildCoboundary_hochschildTwoBrace`
- `Hochschild.algebraHochschildCoboundary_hochschildMul`
- `Hochschild.algebraHochschildCoboundary_hochschildCup`
- `Hochschild.hochschildCup_circle_right`

**Literature-linked results**

- *theorem, exact match* — Gerstenhaber–Voronov `2`-brace coboundary identity, differential graded Leibniz rule for cochain cup product and Gerstenhaber bracket, `δ(μ) = 0`, and right cup-circle derivation law. (9 declarations; Gerstenhaber & Voronov 1995; Gerstenhaber 1963)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gerstenhaber & Voronov 1995](https://doi.org/10.1155/s1073792895000110), *Homotopy G-algebras and moduli space operad*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Drinfeld Center Induction Adjunction for Multitensor Categories

`PaperLib.RepresentationTheory.FusionQuiver.MultitensorCenterAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/MultitensorCenterAdjunction.lean) · 8 public theorems · 4 definitions · 403 lines

For any finite semisimple rigid `k`-linear multitensor category `C` over an algebraically closed field `k` with finitely many simple isomorphism classes (without assuming simplicity of the monoidal unit `𝟙_ C`), this module constructs the explicit dual-basis counit components `CategoryTheory.Center.forgetInductionCounitComp` and biproduct counit `CategoryTheory.Center.forgetInductionCounit` of the right adjunction `CategoryTheory.Center.forgetInductionAdjunction k C : Center.forget C ⊣ Center.induction k C` from `TauCeti.CategoryTheory.Monoidal.Center.Induction.Adjunction`.

**Main declarations**

- `CategoryTheory.Center.forgetInductionCounitComp`, `CategoryTheory.Center.forgetInductionCounitApp`, `CategoryTheory.Center.ι_forgetInductionCounitApp`, `CategoryTheory.Center.forgetInductionCounit`, `CategoryTheory.Center.forgetInductionCounit_app`: explicit dual-basis simple-summand and biproduct counit of `Center.forget C ⊣ Center.induction k C` without assuming `[Simple (𝟙_ C)]`.
- `CategoryTheory.Center.forgetInductionAdjunction_ι_counit_app`, `CategoryTheory.Center.forgetInductionAdjunction_counit_app_eq`, `CategoryTheory.Center.forgetInductionAdjunction_counit_eq`: identification of the counit of `CategoryTheory.Center.forgetInductionAdjunction` with the dual-basis biproduct counit.
- `CategoryTheory.Center.forgetInductionCounitComp_eq_zero_of_ne`, `CategoryTheory.Center.forgetInductionAdjunction_counit_app_eq_of_simple`: collapse of the multitensor counit to the tensor-unit summand in the fusion case `[Simple (𝟙_ C)]`.
- `CategoryTheory.Center.exists_nonSimpleUnit_multitensor_forgetInductionAdjunction`: concrete multitensor witness on `FGModuleCat.{0} ℂ × FGModuleCat.{0} ℂ` with non-simple monoidal unit.

**Literature-linked results**

- *theorem, close match* — Agreement of the dual-basis biproduct counit with the Drinfeld-center right-adjoint counit, collapse to a single summand when `𝟙_ C` is simple, and `Vec_ℂ × Vec_ℂ` multitensor witness. (8 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Etingof, Nikshych & Ostrik 2005; Müger 2003)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*; [Müger 2003](https://doi.org/10.1016/s0022-4049(02)00248-7), *From subfactors to categories and topology II: The quantum double of tensor categories and subfactors*


### Indecomposable Module Categories and Ostrik's Reconstruction Theorem

`PaperLib.RepresentationTheory.FusionQuiver.OstrikModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/OstrikModule.lean) · 34 public theorems · 12 definitions · 1,222 lines

This module develops indecomposability criteria for semisimple module categories over fusion categories and proves **Ostrik's Reconstruction Theorem** unconditionally in arbitrary characteristic on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers:

1. **Indecomposable right module categories (`IsIndecomposableRightModuleCategory`)**: equivalence with simple-object connectedness (`isIndecomposableRightModuleCategory_iff_simples`), equivalence invariance (`IsIndecomposableRightModuleCategory.iff_of_equivalence`), and the orthogonal module decomposition characterization (`isIndecomposableRightModuleCategory_iff_not_hasOrthogonalRightModuleDecomp`).
2. **Unconditional Ostrik reconstruction**: explicit left-dual inverse `ostrikFreeComparisonAppInv` to `ostrikFreeComparisonApp`, the free comparison natural isomorphism `ostrikFreeComparisonNatIso`, split-epimorphism and faithfulness properties of the counit and internal Hom, finite-colimit preservation for finite semisimple abelian module categories, fullness (`ostrikComparison_full`), faithfulness (`ostrikComparison_faithful`), essential surjectivity (`ostrikComparison_essSurj`), and the bundled equivalence `ostrikEquiv : M ≌ Mod C (internalEndMon adj).X`.
3. **Connectedness, conditional separability, and witnesses**: `isConnectedMonObj_internalEndMon_iff`, `isConnectedMonObj_internalEndMon_iff_simple`, `isSeparableMonObj_internalEndMon_of_isSplitEpi`, `isSeparableMonObj_internalEndMon_of_isFiniteSemisimple_bimod`, canonical indecomposability instances (`instIsIndecomposableRightModuleCategoryFGModuleCat`, `instIsIndecomposableRightModuleCategoryFDRep`), and non-degenerate witnesses on both the self-action of `FGModuleCat.{0} ℚ` and the multi-simple category `FDRep.{0, 0} ℚ (Multiplicative (ZMod 2))`.

**Main declarations**

- `CategoryTheory.MonoidalCategory.MonoidalRightAction.IsIndecomposableRightModuleCategory`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.HasOrthogonalRightModuleDecomp`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.ostrikFreeComparisonNatIso`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.isEquivalence_ostrikComparison`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.ostrikEquiv`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.isConnectedMonObj_internalEndMon_iff`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.` `isSeparableMonObj_internalEndMon_of_isFiniteSemisimple_bimod`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.ostrikEquivFgModuleCatRat`
- `CategoryTheory.MonoidalCategory.MonoidalRightAction.ostrikEquivFdRepRatZModTwo`

**Literature-linked results**

- *theorem, exact match* — Ostrik's Reconstruction Theorem for finite semisimple module categories over fusion categories in arbitrary characteristic, connectedness of `End(m)` for simple `m`, and `Rep_ℚ(ℤ/2ℤ)` witnesses. (38 declarations; Ostrik 2003; Etingof, Gelaki, Nikshych & Ostrik 2015; Etingof, Nikshych & Ostrik 2005)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*


### Nontrivial $A_2$ Arrow Extensions and Simple Product Formulas in Hall Algebras

`PaperLib.RepresentationTheory.FusionQuiver.QuiverHallExtensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/QuiverHallExtensions.lean) · 18 public theorems · 12 definitions · 539 lines

Develops the nontrivial $A_2$ extension representation `HallAlgebra.a2Ext`, its isomorphism class `HallAlgebra.a2ExtIsoClass`, the product formulas `HallAlgebra.twistedHallBasis_simple_mul_unique` and `HallAlgebra.twistedHallBasis_simple_mul_of_isEmpty`, and the direct-sum classes `HallAlgebra.a2BiprodLeftZeroClass`, `HallAlgebra.a2BiprodLeftOneClass`, `HallAlgebra.a2BiprodRightZeroClass`, and `HallAlgebra.a2BiprodRightOneClass`.

**Public declarations** (extracted from source; the module docstring lists none)

`isFinDim_arrowExtension`, `exists_arrowExtension_of_quiverHallCount_pos`, `a2ArrowCoeff`, `a2ArrowCoeff_apply`, `a2Ext`, `a2Ext_def`, `isFinDim_a2Ext`, `a2ExtIsoClass`, `a2ExtIsoClass_def`, `dimVec_simpleBiprodIsoClass`, `dimVec_a2ExtIsoClass`, `a2ExtIsoClass_ne_simpleBiprodIsoClass`, `quiverHallCount_simple_of_unique`, `twistedHallBasis_simple_mul_unique`, `twistedHallBasis_simple_mul_of_isEmpty`, `a2BiprodLeftZeroClass`, `a2BiprodLeftZeroClass_def`, `a2BiprodLeftOneClass`, `a2BiprodLeftOneClass_def`, `a2BiprodRightZeroClass`, `a2BiprodRightZeroClass_def`, `a2BiprodRightOneClass`, `a2BiprodRightOneClass_def`, `a2BiprodLeftOneClass_ne_a2BiprodLeftZeroClass`, `a2BiprodRightOneClass_ne_a2BiprodRightZeroClass`

**Literature-linked results**

- *theorem, close match* — Euler-twisted Hall product formulas for adjacent simple representations `[S_i] * [S_j] = v [E_{ij}] + v⁻¹ [S_i ⊕ S_j]` along a unique arrow and commutativity when no arrow exists. (18 declarations; Ringel 1990; Green 1995)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Ringel 1990](https://doi.org/10.1007/bf01231516), *Hall algebras and quantum groups*; [Green 1995](https://doi.org/10.1007/bf01241133), *Hall algebras, hereditary algebras and quantum groups*


### Quantum Serre Relations for $A_2$ Quivers in Euler-Twisted Hall Algebras

`PaperLib.RepresentationTheory.FusionQuiver.QuiverHallSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/QuiverHallSerre.lean) · 6 public theorems · 16 definitions · 1,417 lines

Establishes the general $A_2$ quantum Serre difference identities (`HallAlgebra.twistedHallBasis_a2_serre_left_diff` and `HallAlgebra.twistedHallBasis_a2_serre_right_diff`) together with their vanishing at `(v : R)^2 = Nat.card k` (`HallAlgebra.twistedHallBasis_a2_serre_left` and `HallAlgebra.twistedHallBasis_a2_serre_right`), and a non-degenerate witness on `TauCeti.Quiver.Kronecker Unit` over `GaloisField 2 2` and `ℚ` (`HallAlgebra.twistedHallBasis_a2_serre_kronecker_vanish` and `HallAlgebra.twistedHallBasis_a2_serre_kronecker_ne_zero`).

**Public declarations** (extracted from source; the module docstring lists none)

`twistedHallBasis_a2_serre_left_diff`, `twistedHallBasis_a2_serre_left`, `twistedHallBasis_a2_serre_right_diff`, `twistedHallBasis_a2_serre_right`, `twistedHallBasis_a2_serre_kronecker_vanish`, `twistedHallBasis_a2_serre_kronecker_ne_zero`

**Literature-linked results**

- *theorem, exact match* — Ringel's `A₂` quantum Serre identities in the Euler-twisted Hall algebra vanishing at `v² = |k|` (with `𝔽₄` witness) and nonvanishing away from `v² = |k|`. (6 declarations; Ringel 1990; Green 1995)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Ringel 1990](https://doi.org/10.1007/bf01231516), *Hall algebras and quantum groups*; [Green 1995](https://doi.org/10.1007/bf01241133), *Hall algebras, hereditary algebras and quantum groups*


### Quiver Ringel–Hall Algebras and Elementary Simple Relations

`PaperLib.RepresentationTheory.FusionQuiver.QuiverHallStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/QuiverHallStability.lean) · 72 public theorems · 27 definitions · 1,201 lines

Develops finitary and Euler-twisted Ringel–Hall algebras on canonical `Mathlib`, `TauCeti`, and `PaperLib` quiver-representation carriers under standard Lean axioms:

1. Finitary Ringel–Hall algebra (`HallAlgebra.FinDimQuiverIsoClass`, `HallAlgebra.quiverHallCount`, `HallAlgebra.quiverRingelHallAlgebra`, `HallAlgebra.QuiverBridgelandAlg`, `HallAlgebra.QuiverRingelAlg`, and `HallAlgebra.quiverBridgelandToRingelAlgEquiv`).
2. Euler-twisted Ringel–Hall algebra (`HallAlgebra.QuiverTwistedHallAlg`), simple commutativity (`HallAlgebra.quiverHallBasis_simple_mul_comm`, `HallAlgebra.twistedHallBasis_simple_mul_comm`), and simple square relations (`HallAlgebra.quiverHallBasis_simple_mul_sq`, `HallAlgebra.twistedHallBasis_simple_mul_sq`).

**Public declarations** (extracted from source; the module docstring lists none)

`FinDimQuiverIsoClass`, `repOf`, `repOf_def`, `repOf_isFinDim`, `isoClassOf`, `isoClassOf_def`, `isoClassOf_eq_iff`, `isoClassOf_repOf`, `nonempty_repOf_isoClassOf_iso`, `eq_isoClassOf_iff`, `zeroClass`, `zeroClass_def`, `isZero_repOf_zeroClass`, `dimVec`, `dimVec_def`, `dimVec_apply`, `dimVec_isoClassOf`, `dimVec_zeroClass`, `eq_zeroClass_iff_dimVec_eq_zero`, `quiverHom_finite`, `quiverIso_finite`, `quiverSubrep_finite`, `homArrow_finite`, `quiverAutCard`, `quiverAutCard_def`, `quiverAutCard_eq_natCard`, `quiverAutCard_pos`, `quiverAutCard_zeroClass`, `quiverHallCount`, `quiverHallCount_def`, `quiverHallCount_eq_natCard`, `dimVec_eq_add_of_quiverHallCount_ne_zero`, `quiverHallCount_zero_left`, `quiverHallCount_zero_right`, `quiverHallCount_finite_support`, `quiverHallCoeff`, `quiverHallCoeff_apply`, `quiverHallCoeff_zero_left`, `quiverHallCoeff_zero_right`, `quiverHallCount_assoc` …

**Literature-linked results**

- *theorem, exact match* — Finiteness of Hall structure constants over finite fields, associativity of untwisted and Euler-twisted Ringel–Hall multiplication (via Green's theorem), and elementary simple-representation relations. (73 declarations; Ringel 1990; Green 1995; Bridgeland 2013)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Ringel 1990](https://doi.org/10.1007/bf01231516), *Hall algebras and quantum groups*; [Green 1995](https://doi.org/10.1007/bf01241133), *Hall algebras, hereditary algebras and quantum groups*; [Bridgeland 2013](https://doi.org/10.4007/annals.2013.177.2.9), *Quantum groups via Hall algebras of complexes*


### Abelian Subcategories of King Semistable and Polystable Quiver Representations

`PaperLib.RepresentationTheory.FusionQuiver.QuiverKingStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/QuiverKingStability.lean) · 26 public theorems · 7 definitions · 720 lines

This module develops the abelian wide full subcategory `Quiver.KingSemistableRep k Q θ` of pointwise finite-dimensional King `θ`-semistable quiver representations (including the zero representation), characterizes its simple objects as King `θ`-stable representations and its finite-biproduct semisimple objects as King `θ`-polystable representations, and constructs non-degenerate separating witnesses over `ℚ` on the Kronecker quiver.

**Main declarations**

- `Quiver.IsKingSemistableZero`, `Quiver.kingSemistableObjProp`, `Quiver.KingSemistableRep`: finite-dimensional King `θ`-semistable representations (including the zero representation) and their abelian wide full subcategory in `TauCeti.QuiverRep k Q`.
- `Quiver.simple_iff_isKingStable`, `Quiver.KingSemistableRep.isBrick_of_simple`, `Quiver.KingSemistableRep.isIso_of_ne_zero`: characterization of simple objects as King `θ`-stable representations and Schur's lemma in `KingSemistableRep k Q θ`.
- `Quiver.IsKingPolystable`, `Quiver.isKingPolystable_iff_semisimple`: characterization of King `θ`-polystable representations as finite biproducts of simple objects in `KingSemistableRep k Q θ`.
- `Quiver.exists_kingSemistableRep_rat_witness`: non-degenerate witness over `ℚ` exhibiting a nonzero simple object and a non-simple polystable object in `KingSemistableRep`.

**Literature-linked results**

- *theorem, exact match* — King's theorem that `θ`-semistable quiver representations form a wide abelian full subcategory whose simple objects are `θ`-stable bricks and whose semisimple objects are `θ`-polystable. (35 declarations; King 1994)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [King 1994](https://doi.org/10.1093/qmath/45.4.515), *MODULI OF REPRESENTATIONS OF FINITE DIMENSIONAL ALGEBRAS*


### Quiver Weyl Groups, Coxeter Positivity, Kac Root Dichotomy, and Gabriel's Bijection

`PaperLib.RepresentationTheory.FusionQuiver.QuiverRootTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/QuiverRootTheory.lean) · 36 public theorems · 14 definitions · 855 lines

Flags: 1 formalization caveat

This module develops root-theoretic and representation-theoretic foundations for finite loop-free quivers `Q`:

1. **Weyl group, Coxeter positivity, and Kac root dichotomy:** `dimVecSupport`, `HasConnectedSupport`, `quiverCoxeterMatrix`, `fundamentalSet`, `quiverWeylGroup`, invariance of `titsPolarForm` and `titsForm`, Coxeter positivity `f ≤ w f` on the anti-dominant chamber, the dichotomy between `positiveRealRoots` and `positiveImaginaryRoots` (partitioned into `isotropicRoots` and `anisotropicRoots`), and the equivalence `positiveImaginaryRoots Q = ∅ ↔ ∀ v ≥ 0, v ≠ 0 → 0 < titsForm Q v`.
2. **Gabriel's bijection:** identification of `positiveRealRoots Q` for positive definite `titsForm Q` and Gabriel's bijection `gabrielEquivPositiveRealRoots`.
3. **Kronecker witness:** the isotropic minimal imaginary root `δ = (1, 1)` on the 2-Kronecker quiver `1 ⇉ 2` and the `k`-indexed pairwise non-isomorphic brick family `kroneckerFamilyRep`.

**Public declarations** (extracted from source; the module docstring lists none)

`dimVecSupport`, `mem_dimVecSupport_iff`, `HasConnectedSupport`, `hasConnectedSupport_def`, `quiverCoxeterMatrix`, `quiverCoxeterMatrix_off_diagonal`, `fundamentalSet`, `mem_fundamentalSet_iff`, `titsForm_nonpos_of_mem_fundamentalSet`, `quiverWeylGroup`, `positiveRealRoots`, `positiveImaginaryRoots`, `isotropicRoots`, `anisotropicRoots`, `vertexReflection_mem_quiverWeylGroup`, `titsPolarForm_quiverWeylGroup`, `titsForm_quiverWeylGroup`, `mem_positiveRealRoots_iff`, `mem_positiveImaginaryRoots_iff`, `mem_isotropicRoots_iff`, `mem_anisotropicRoots_iff`, `isLiftable_quiverCoxeterMatrix`, `le_apply_of_mem_quiverWeylGroup`, `titsForm_eq_one_of_mem_positiveRealRoots`, `ne_zero_of_mem_positiveRealRoots`, `nonneg_and_ne_zero_of_mem_positiveImaginaryRoots`, `titsForm_nonpos_of_mem_positiveImaginaryRoots`, `disjoint_positiveRealRoots_positiveImaginaryRoots`, `isotropicRoots_union_anisotropicRoots`, `disjoint_isotropicRoots_anisotropicRoots`, `positiveImaginaryRoots_eq_empty_iff`, `vertexReflectionList_mem_quiverWeylGroup`, `positiveRealRoots_eq_of_titsForm_posDef`, `gabrielEquivPositiveRealRoots`, `coe_gabrielEquivPositiveRealRoots_apply`, `isoClassDimVector_gabrielEquivPositiveRealRoots_symm_apply`, `dimVector_mem_positiveRealRoots_iff_exists_indecomposable`, `nonempty_iso_iff_dimVector_eq_of_posDef`, `kroneckerMinimalImaginaryRoot`, `titsForm_kroneckerMinimalImaginaryRoot` …

**Literature-linked results**

- *theorem, exact match* — Weyl invariance of the Tits form, Kac dichotomy between positive real and imaginary roots, emptiness of imaginary roots iff `titsForm` is positive definite, Gabriel's theorem, and 1-parameter Kronecker bricks. (36 declarations; Kac 1980; Gabriel 1972; Bernstein, Gelfand & Ponomarev 1973)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kac 1980](https://doi.org/10.1007/bf01403155), *Infinite root systems, representations of graphs and invariant theory*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Bernstein, Gelfand & Ponomarev 1973](https://doi.org/10.1070/rm1973v028n02abeh001526), *Coxeter functors and Gabriel's theorem*


### Dijkgraaf--Pasquier--Roche Twisted Quantum Double Representations

`PaperLib.RepresentationTheory.FusionQuiver.TwistedDouble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/TwistedDouble.lean) · 79 public theorems · 31 definitions · 1,477 lines

For a field `k`, a finite group `G`, and a normalized 3-cocycle `ω : NormalizedThreeCocycle G k` governing the associator of `PointedGradedVec k G ω` (`Vec_G^ω`), this module develops the transgressed 2-cochain `θ_g(x, y)`, the comultiplication 2-cochain `γ_x(a, b)`, and the braided $k$-linear monoidal category `TwistedDoubleRep k G ω` of finite-dimensional representations of the Dijkgraaf--Pasquier--Roche twisted quantum double $D^\omega(G)$ under standard Lean axioms.

**Main declarations**

- `CategoryTheory.MonoidalCategory.NormalizedThreeCocycle.transgressedTwoCochain`, `transgressedTwoCochain_twisted_cocycle`, `centralizerTwoCochain`, `isNormalizedTwoCocycle_centralizerTwoCocycle`, `isFactorSet_centralizerTwoCocycle`, `comulTwoCochain`: the transgressed 2-cochain $\theta_g(x, y)$, the twisted conjugation 2-cocycle law, the centralizer cocycle $\theta_g|_{C_G(g)^2} \in Z^2(C_G(g), k^\times)$, and the comultiplication 2-cochain $\gamma_x(a, b)$.
- `CategoryTheory.MonoidalCategory.TwistedDoubleRep`: finite-dimensional representations of $D^\omega(G)$ with `Category`, `Preadditive`, `Linear k`, `FiniteDimensional` morphism spaces, `MonoidalCategory`, `MonoidalPreadditive`, `MonoidalLinear k`, and `BraidedCategory` matching the Drinfeld center braiding of `PointedGradedVec k G ω`.

**Literature-linked results**

- *theorem, exact match* — Twisted 2-cocycle and quasi-coassociativity identities for `(θ, γ)` and `k`-linear braided monoidal category structure on finite-dimensional representations of `D^ω(G)`. (93 declarations; Dijkgraaf, Pasquier & Roche 1990; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Dijkgraaf, Pasquier & Roche 1990](https://openalex.org/W7061519286), *Quasihopf Algebras, Group Cohomology and Orbifold Models*


### Drinfeld Center Equivalence, Abelianness, and Rigidity for $D^\omega(G)$

`PaperLib.RepresentationTheory.FusionQuiver.TwistedDoubleCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/TwistedDoubleCenter.lean) · 1 public theorems · 36 definitions · 1,450 lines

Establishes the braided $k$-linear strong monoidal equivalence between the Dijkgraaf--Pasquier-- Roche twisted quantum double representation category `TwistedDoubleRep k G ω` and the Drinfeld center `Center (PointedGradedVec k G ω)` of the pointed fusion category `Vec_G^ω`, and transfers abelian and rigid monoidal structures across the equivalence (dropping `[DecidableEq G]`) under standard Lean axioms.

**Main declarations**

- `CategoryTheory.MonoidalCategory.TwistedDoubleRep.toCenter`, `CategoryTheory.MonoidalCategory.TwistedDoubleRep.fromCenter`, `CategoryTheory.MonoidalCategory.twistedDoubleEquivCenter`: the braided $k$-linear strong monoidal equivalence `TwistedDoubleRep k G ω ≌ Center (PointedGradedVec k G ω)` with `Functor.Additive`, `Functor.Linear k`, `Functor.Monoidal`, and `Functor.Braided`.
- `CategoryTheory.MonoidalCategory.TwistedDoubleRep.instHasFiniteLimits`, `CategoryTheory.MonoidalCategory.TwistedDoubleRep.instHasFiniteBiproducts`, `CategoryTheory.MonoidalCategory.TwistedDoubleRep.instAbelian`, `CategoryTheory.MonoidalCategory.TwistedDoubleRep.instRigidCategory`: abelian and rigid monoidal category structures on `TwistedDoubleRep k G ω` without `[DecidableEq G]`.

**Literature-linked results**

- *theorem, exact match* — Braided monoidal equivalence `Rep(D^ω(G)) ≌ 𝒵(Vec_G^ω)` and transfer of abelian and rigid monoidal structures to `TwistedDoubleRep k G ω`. (9 declarations; Dijkgraaf, Pasquier & Roche 1990; Etingof, Gelaki, Nikshych & Ostrik 2015; Müger 2003)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Dijkgraaf, Pasquier & Roche 1990](https://openalex.org/W7061519286), *Quasihopf Algebras, Group Cohomology and Orbifold Models*; [Müger 2003](https://doi.org/10.1016/s0022-4049(02)00248-7), *From subfactors to categories and topology II: The quantum double of tensor categories and subfactors*


### Untwisted Recovery and $\mathbb{Z}/2\mathbb{Z}$ Witness for $D^\omega(G)$

`PaperLib.RepresentationTheory.FusionQuiver.TwistedDoubleRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/TwistedDoubleRecovery.lean) · 4 public theorems · 23 definitions · 714 lines

Recovers `FDRep.DrinfeldDoubleRep k G` from `TwistedDoubleRep k G (NormalizedThreeCocycle.trivial G k)` at `ω = 1` via a braided $k$-linear strong monoidal equivalence, and builds a 2-dim witness over `Multiplicative (ZMod 2)` with `zmodTwoTwistedOmega`.

**Main declarations**

- `CategoryTheory.MonoidalCategory.TwistedDoubleRep.toDrinfeldDouble`, `fromDrinfeldDouble`, `CategoryTheory.MonoidalCategory.twistedDoubleTrivialEquivDrinfeldDouble`: braided equivalence.
- `CategoryTheory.MonoidalCategory.NormalizedThreeCocycle.zmodTwoTwistedOmega_transgressed_self`, `CategoryTheory.MonoidalCategory.TwistedDoubleRep.zmodTwoTwistedRep`, `zmodTwoTwistedWitness`, `zmodTwoTwistedWitness_rat`: 2-dimensional witness over char `≠ 2` and `ℚ`.

**Literature-linked results**

- *theorem, close match* — Recovery of untwisted `D(G)` representations at trivial 3-cocycle and existence of a 2-dimensional `D^ω(ℤ/2ℤ)` representation with `ρ(g)² = -id`. (8 declarations; Dijkgraaf, Pasquier & Roche 1990; Kassel 1995; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Dijkgraaf, Pasquier & Roche 1990](https://openalex.org/W7061519286), *Quasihopf Algebras, Group Cohomology and Orbifold Models*


### Group-Algebra Yetter–Drinfeld Bridge, Braided Hopf Algebras, and Radford–Majid Bosonization

`PaperLib.RepresentationTheory.FusionQuiver.YetterDrinfeldBosonization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/YetterDrinfeldBosonization.lean) · 75 public theorems · 40 definitions · 1,373 lines

This module bridges general left-left Yetter–Drinfeld modules over a group algebra `MonoidAlgebra K G` to `NicholsAlgebra.YetterDrinfeldModule K G V`, defines braided bialgebras and braided Hopf algebras internal to ${}^H_H\mathcal{YD}$, constructs the Radford–Majid bosonization $B \# H$ as a bialgebra and Hopf algebra for any general (possibly noncommutative) Hopf algebra $H$, establishes the split bialgebra morphisms $H \hookrightarrow B \# H \twoheadrightarrow H$ (concrete witnesses and Sweedler's $H_4(R) \simeq R[\varepsilon] \# R[\mathbb{Z}/2\mathbb{Z}]$ live in `PaperLib.RepresentationTheory.FusionQuiver.BosonizationWitness`).

**Main declarations**

- `HopfAlgebra.leftComoduleOfRightMonoidAlgebra`, `HopfAlgebra.monoidAlgebra_antipode_bijective`, `HopfAlgebra.leftYetterDrinfeldModule_monoidAlgebra_iff`, `HopfAlgebra.ydBraidingEquiv_monoidAlgebra_eq_ydBraid`.
- `HopfAlgebra.braidedTensorMul`, `HopfAlgebra.BraidedBialgebraInYD`, `HopfAlgebra.BraidedHopfAlgebraInYD`.
- `HopfAlgebra.Bosonization`, `HopfAlgebra.Bosonization.instCoalgebra`, `HopfAlgebra.Bosonization.instBialgebra`, `HopfAlgebra.Bosonization.instHopfAlgebra`, `HopfAlgebra.Bosonization.includeRightBialgHom`, `HopfAlgebra.Bosonization.projRightBialgHom`, `HopfAlgebra.Bosonization.includeLeftAlgHom`, `HopfAlgebra.Bosonization.counitRetract`.

**Literature-linked results**

- *theorem, exact match* — Algebra, coalgebra, bialgebra, and Hopf algebra axioms for the bosonization `B # H`, split bialgebra retraction `H ↪ B # H ↠ H`, and equivalence with group-graded Yetter–Drinfeld modules over `K[G]`. (96 declarations; Radford 1985; Majid 1994; Yetter 1990)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Radford 1985](https://doi.org/10.1016/0021-8693(85)90124-3), *The structure of Hopf algebras with a projection*; [Majid 1994](https://doi.org/10.1006/jabr.1994.1011), *Cross Products by Braided Groups and Bosonization*; [Yetter 1990](https://doi.org/10.1017/s0305004100069139), *Quantum groups and representations of monoidal categories*


### General Hopf Yetter–Drinfeld Modules, Braided Monoidal Category, and Nichols Bridge

`PaperLib.RepresentationTheory.FusionQuiver.YetterDrinfeldCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/FusionQuiver/YetterDrinfeldCategory.lean) · 58 public theorems · 29 definitions · 1,436 lines

Over a commutative semiring or ring $R$ and an $R$-bialgebra or $R$-Hopf algebra $H$, this module formalizes left-left Yetter–Drinfeld modules ${}^H_H\mathcal{YD}$, their braided monoidal category (when the antipode of $H$ is bijective), the invertible Yang–Baxter braiding, and the bridge to Woronowicz braided Nichols algebras, all under standard Lean axioms.

**Main declarations**

- `HopfAlgebra.LeftYetterDrinfeldModule`, `HopfAlgebra.LeftYetterDrinfeldHom`, `HopfAlgebra.YetterDrinfeldCat`, `HopfAlgebra.YetterDrinfeldCat.instMonoidalCategory`, `HopfAlgebra.YetterDrinfeldCat.braidedCategory`.
- `HopfAlgebra.ydBraiding`, `HopfAlgebra.ydBraiding_yangBaxter`, `HopfAlgebra.ydBraidingInv`, `HopfAlgebra.ydBraidingEquiv`, `HopfAlgebra.LeftYetterDrinfeldModule.toBraidedVectorSpace`, `HopfAlgebra.HopfYDNicholsAlgebra`.

**Literature-linked results**

- *theorem, exact match* — Monoidal and braided category structure on `^H_H𝒴𝒟` when the antipode of `H` is bijective, hexagon and Yang–Baxter equations for `ydBraiding`, and braided functoriality. (64 declarations; Yetter 1990; Majid 1995; Kassel 1995)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Yetter 1990](https://doi.org/10.1017/s0305004100069139), *Quantum groups and representations of monoidal categories*


