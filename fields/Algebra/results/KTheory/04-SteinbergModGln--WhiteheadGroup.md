# K Theory — SteinbergModGln – WhiteheadGroup

Area `PaperLib.Algebra.KTheory` of DeepMind's PaperLib: 296 modules, 7,904 public theorems, 3,953 definitions. This file is part 4 of 4 (18 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SteinbergModGln` | 47 | The Tits Building of Proper Subspaces and the Steinberg Module of General Linear Groups |
| `SteinbergSymbol` | 76 | Universal Steinberg Symbols and Finite-Field Vanishing |
| `SteinbergWeyl` | 51 | Weyl Monomial Elements and Diagonal Torus Lifts in Stable Steinberg Groups |
| `SuslinLinearStability` | 55 | Linear Homology Stability, Unimodular Frame Complexes, and Unstable-to-Stable `K₂` |
| `SuslinRigidityMod` | 84 | Suslin Torsion Rigidity and Truncated Etale-Motivic Comparison with Finite Coefficients |
| `TameSymbol` | 118 | The Tame Discrete Valuation Symbol and Steinberg Compatibility |
| `VasersteinStability/ParabolicCoset` | 31 | Hopf Central-Extension Transgression and Steinberg Parabolic Coset Calculus |
| `VasersteinStability/SurjectiveK2Stability` | 10 | Vaserstein `sr ≤ 2` Surjective `K₂` Stability and Elementary `H₂` Transgression |
| `VoronoiTorsion/ArithmeticHomology` | 1 | Equivariant Bar–Voronoï Resolution and Arithmetic Group Homology Bounds |
| `VoronoiTorsion/CongruenceThreeFree` | 17 | Minkowski Torsion-Freeness and Finite Index of Level-3 Principal Congruence Subgroups |
| `VoronoiTorsion/HadamardChainTorsion` | 6 | Gabber–Soulé Chain-Step Hadamard Torsion and Finite-Group Coinvariant Bounds |
| `VoronoiTorsion/HermitianGeodesic` | 12 | Hermitian Geodesic Convexity, Chain-Homotopy Acyclicity, and Harmonic Vanishing |
| `VoronoiTorsion/RyshkovConeSpace` | 44 | Conjugate-Invariant Hermitian Cones, Ryshkov Polyhedra, and Voronoï Dual Stars |
| `VoronoiTorsion/VoronoiStarNerve` | 14 | Arithmetic `GL_N(𝓞 F)` Action, Chain-Orbit Bounds, and Voronoï Star Nerve Acyclicity |
| `WallSurgeryGroup` | 6 | Arf Invariant on $L_2(\mathbb{Z})$ and Even-Signature Isomorphism on $L_0(\mathbb{Z})$ |
| `WhiteheadGroup/Basic` | 23 | Trivial Units and Whitehead Groups `Wh(G)` |
| `WhiteheadGroup/Splitting` | 33 | Canonical Splitting of `K₁(ℤ[G])`, Vanishing of `Wh({1})`, and Inner Invariance |
| `WhiteheadGroup/TruncatedAugmentation` | 20 | Truncated Augmentation Quotients `ℤ[A] / I(A)²` and Their Units |

### The Tits Building of Proper Subspaces and the Steinberg Module of General Linear Groups

`PaperLib.Algebra.KTheory.SteinbergModGln` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/SteinbergModGln.lean) · 47 public theorems · 46 definitions · 1,468 lines

Simplicial homology of $T_N(F)$, the Steinberg module $\mathrm{St}_N(F)$, Solomon's dimension formula, and Borel-Serre duality balance (Borel-Serre 1973, Brown 1982, Solomon 1969).

**Public declarations** (extracted from source; the module docstring lists none)

`IsProperSubspace`, `isProperSubspace_iff`, `properSubspace_finrank_bounds`, `isProperSubspace_of_finrank_bounds`, `IsTitsSimplex`, `isTitsSimplex_iff`, `TitsSimplex`, `titsSimplex_ext`, `titsSimplex_dimension_bounds`, `titsSimplex_isEmpty_of_lt`, `titsSimplex_chamber_finrank_eq`, `projAugmentation`, `projAugmentation_single`, `steinbergModTwo`, `mem_steinbergModTwo_iff`, `originCuspTwo`, `infinityCuspTwo`, `originCuspTwo_ne_infinityCuspTwo`, `steinbergModTwo_augmentation_exact`, `modularSymbolTwo`, `modularSymbolTwo_cocycle_laws`, `steinbergModTwo_eq_span_modularSymbols`, `glTwoProjAct`, `glTwoChainHom`, `glTwoChainHom_equivariance`, `faceTitsSimplex`, `faceTitsSimplex_comp_succAbove`, `simplexBoundaryChain`, `titsBoundary`, `titsBoundary_single_one`, `titsAugmentation`, `titsAugmentation_single`, `titsAugmentation_comp_titsBoundary`, `titsBoundary_comp_titsBoundary`, `steinbergCycles`, `steinbergMod`, `steinbergMod_torsionFree`, `mkZeroTitsSimplex`, `mkOneTitsSimplex`, `titsBoundary_mkOneTitsSimplex` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Tits Building of Proper Subspaces and the Steinberg Module of General Linear Groups. (47 declarations; van der Kallen 1980; Matsumoto 1969)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [van der Kallen 1980](https://doi.org/10.1007/bf01390018), *Homology stability for linear groups*; [Matsumoto 1969](https://doi.org/10.24033/asens.1174), *Sur les sous-groupes arithmétiques des groupes semi-simples déployés*


### Universal Steinberg Symbols and Finite-Field Vanishing

`PaperLib.Algebra.KTheory.SteinbergSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/SteinbergSymbol.lean) · 76 public theorems · 13 definitions · 1,026 lines

Over a field `F`, a **Steinberg symbol** into a multiplicative commutative group `A` is a bimultiplicative pairing `s : Fˣ → Fˣ → A` satisfying `s a (1 - a) = 1` whenever `(1 : F) - a ≠ 0` (J. Milnor, *Introduction to Algebraic K-Theory*, Annals of Mathematics Studies 72, Princeton University Press, 1971, Section 9, and J. Tate, *Invent. Math.* 36 (1976), 257–274).

**Main declarations**

- `Algebra.KTheory.IsSteinbergSymbol`, `Algebra.KTheory.isSteinbergSymbol_iff`, `Algebra.KTheory.IsSteinbergSymbol.trivial`, `Algebra.KTheory.IsSteinbergSymbol.mul`, `Algebra.KTheory.IsSteinbergSymbol.inv`, `Algebra.KTheory.IsSteinbergSymbol.comp_hom`, `Algebra.KTheory.IsSteinbergSymbol.pullback`, `Algebra.KTheory.IsSteinbergSymbol.map_neg_self`, `Algebra.KTheory.IsSteinbergSymbol.mul_symm`, `Algebra.KTheory.IsSteinbergSymbol.symm`, `Algebra.KTheory.IsSteinbergSymbol.map_self_eq_neg_one`, `Algebra.KTheory.IsSteinbergSymbol.map_self_sq`, `Algebra.KTheory.IsSteinbergSymbol.of_add_eq_mul`.
- `Algebra.KTheory.steinbergRelSubgroup`, `Algebra.KTheory.SteinbergSymbolGroup`, `Algebra.KTheory.steinbergSym`, `Algebra.KTheory.isSteinbergSymbol_steinbergSym`, `Algebra.KTheory.SteinbergSymbolGroup.closure_range_steinbergSym`, `Algebra.KTheory.SteinbergSymbolGroup.hom_ext`, `Algebra.KTheory.SteinbergSymbolGroup.lift`, `Algebra.KTheory.SteinbergSymbolGroup.liftEquiv`, `Algebra.KTheory.SteinbergSymbolGroup.map`, `Algebra.KTheory.SteinbergSymbolGroup.equivOfRingEquiv`.
- `Algebra.KTheory.IsSteinbergSymbol.eq_one_of_finite`, `Algebra.KTheory.steinbergSym_eq_one_of_finite`, `Algebra.KTheory.SteinbergSymbolGroup.instSubsingletonOfFinite`.
- `Algebra.KTheory.isSteinbergSymbol_hilbertSymbol_real`, `Algebra.KTheory.steinbergSym_neg_one_real_ne_one`, `Algebra.KTheory.orderOf_steinbergSym_neg_one_real`, `Algebra.KTheory.steinbergSym_neg_one_rat_ne_one`, `Algebra.KTheory.orderOf_steinbergSym_neg_one_rat`, `Algebra.KTheory.instNontrivialSteinbergSymbolGroupReal`, `Algebra.KTheory.instNontrivialSteinbergSymbolGroupRat`, `Algebra.KTheory.dyadicParityPairing`, `Algebra.KTheory.not_isSteinbergSymbol_dyadicParityPairing`.

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Weyl Monomial Elements and Diagonal Torus Lifts in Stable Steinberg Groups

`PaperLib.Algebra.KTheory.SteinbergWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/SteinbergWeyl.lean) · 51 public theorems · 9 definitions · 1,351 lines

Building on `PaperLib.Algebra.KTheory.SteinbergGroup.MilnorK2`, this module constructs the Steinberg Weyl elements `w_{ij}(u)` and Steinberg diagonal torus lifts `h_{ij}(u)` inside the stable Steinberg group `PaperLib.Algebra.KTheory.SteinbergGroup R` over an arbitrary associative unital ring `R`, determines their explicit monomial and diagonal matrix images under `SteinbergGroup.toStableGL R`, establishes the complete root-conjugation calculus of Milnor (*Introduction to Algebraic K-Theory*, §9, Lemma 9.2), proves opposite-index symmetry, torus telescoping, the fundamental torus commutator formula over commutative rings, and the finite-rank monomial decomposition `W_m = T_m · s(S_m)`, and demonstrates by an explicit counterexample over `M₂(ℤ)` that commutativity of `R` is strictly necessary for the torus multiplicative defect to land in `K₂(R) = ker(toStableGL R)`.

**Main declarations**

- `Algebra.KTheory.steinbergWeyl`, `Algebra.KTheory.steinbergTorus`: Weyl monomial elements `w_{ij}(u)` and diagonal torus lifts `h_{ij}(u)` in `PaperLib.Algebra.KTheory.SteinbergGroup R` (`[Ring R]`), with inversion `steinbergWeyl_inv`, unit normalization `steinbergTorus_one`, and functoriality `map_steinbergWeyl`, `map_steinbergTorus`.
- `Algebra.KTheory.weylGL`, `Algebra.KTheory.torusDiag`, `Algebra.KTheory.toStableGL_steinbergWeyl_of_lt`, `Algebra.KTheory.toStableGL_steinbergTorus_of_lt`: finite-size monomial and diagonal matrix representatives in `GL (Fin M) R` and compatibility with `SteinbergGroup.toStableGL R`.
- `Algebra.KTheory.steinbergWeyl_conj_gen_disjoint`, `Algebra.KTheory.steinbergWeyl_conj_gen_right_left`, `Algebra.KTheory.steinbergWeyl_conj_gen_left_left`, `Algebra.KTheory.steinbergWeyl_conj_gen_right_right`, `Algebra.KTheory.steinbergWeyl_conj_gen_left_right`, `Algebra.KTheory.steinbergWeyl_conj_gen_same`, `Algebra.KTheory.steinbergWeyl_conj_gen_opp`: full root-conjugation action of `w_{ij}(u)` on elementary Steinberg generators `x_{kl}(r)`.
- `Algebra.KTheory.steinbergWeyl_eq_opp`, `Algebra.KTheory.steinbergWeyl_conj_steinbergWeyl_same`, `Algebra.KTheory.steinbergTorus_symm`, `Algebra.KTheory.steinbergTorus_mul_steinbergTorus_adj`, `Algebra.KTheory.commutatorElement_steinbergTorus_zero_one_zero_two`: opposite-index identities, torus root-conjugation and telescoping, and the fundamental commutator identity `⁅h_{01}(u), h_{02}(v)⁆ = h_{01}(u) * h_{01}(v) * (h_{01}(u * v))⁻¹`.
- `Algebra.KTheory.torusSubgroup`, `Algebra.KTheory.monomialSubgroup`, `Algebra.KTheory.monomialSubgroup_le_normalizer_torusSubgroup`, `Algebra.KTheory.weylLift`, `Algebra.KTheory.IsMonomialFor`: finite-rank torus and monomial subgroups of `St(R)`, normalization of `T_m` by `W_m`, canonical permutation lift `S_m → St(R)`, and monomial coset/root-action invariant `IsMonomialFor`.
- `Algebra.KTheory.exists_steinbergWeyl_torus_rat_witness`, `Algebra.KTheory.exists_noncomm_steinbergTorus_defect_not_mem_ker`: concrete non-vacuity witnesses over `ℚ` and sharpness of ring commutativity over `M₂(ℤ)`.

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Matsumoto 1969](https://doi.org/10.24033/asens.1174), *Sur les sous-groupes arithmétiques des groupes semi-simples déployés*


### Linear Homology Stability, Unimodular Frame Complexes, and Unstable-to-Stable `K₂`

`PaperLib.Algebra.KTheory.SuslinLinearStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/SuslinLinearStability.lean) · 55 public theorems · 59 definitions · 1,448 lines

Classical low-degree linear homology stability, unimodular partial-frame complexes, infinite-field center-dilation coinvariant annihilation, unstable `K₂` stabilization, Dedekind `S`-integer functoriality, and Steinberg's Schur-multiplier identification `H₂(E(R), ℤ) ≃+ K₂(R)` under standard Lean axioms (Milnor 1971, van der Kallen 1980, Suslin 1982 and 1984).

**Public declarations** (extracted from source; the module docstring lists none)

`glStabilize`, `glStabilize_injective`, `det_glStabilize`, `glStabilizeIter`, `glStabilizeIter_props`, `slStabilize`, `toGL_slStabilize`, `slStabilize_injective`, `slStabilizeIter`, `slStabilizeIter_injective`, `detUnitSection`, `det_detUnitSection`, `glStabilize_detUnitSection`, `slConjByUnit`, `toGL_slConjByUnit`, `glSemidirectEquiv`, `glSemidirectEquiv_apply`, `slElementarySubgroup`, `mem_slElementarySubgroup_iff_toGL`, `commutator_slTransvection`, `commutator_slElementarySubgroup_eq_self`, `isPerfect_slElementarySubgroup`, `unstableToGL`, `unstableToGL_gen`, `stabilizeGL_unstableToGL`, `unstableToSL`, `range_unstableToSL`, `IsUnimodularFrame`, `UnimodularFrame`, `stdUnimodularFrame`, `ratShearedTwoFrame`, `gaussianIntUnimodularTwoFrame`, `intBezoutOneFrame`, `isUnimodularFrame_std`, `isUnimodularFrame_intBezoutOne`, `frameActGL`, `IsUnimodularFrame.actGL`, `unimodularFrameActGL`, `val_unimodularFrameActGL`, `unimodularFrameFace` …

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [van der Kallen 1980](https://doi.org/10.1007/bf01390018), *Homology stability for linear groups*; [Suslin 1984](https://doi.org/10.1016/0022-4049(84)90043-4), *Homology of GL_n, characteristic classes and Milnor K-theory*


### Suslin Torsion Rigidity and Truncated Etale-Motivic Comparison with Finite Coefficients

`PaperLib.Algebra.KTheory.SuslinRigidityMod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/SuslinRigidityMod.lean) · 84 public theorems · 21 definitions · 1,404 lines

Concrete algebraic, Galois-cohomological, and homological theory of Suslin torsion rigidity and truncated etale-motivic comparison over fields and $\ell$-inverted rings of integers of number fields with finite cyclic and odd prime-power coefficients:

- Polynomial homotopy invariance $\mu_m(R) \simeq \mu_m(R[X])$ over domains and integral descent $\mu_m(\mathcal{O}_F) \simeq \mu_m(\mathcal{O}_F[1/\ell]) \simeq \mu_m(F)$ over number fields.
- Suslin rigidity $\mu_m(F) \simeq \mu_m(E)$ and $m$-power quotient vanishing over separably closed extensions with $m \in F^\times$, plus rank-$n$ ($n \ge 2$) $\mathrm{GL}_n$ splitting.
- Modular cyclotomic characters $\chi_{\mathrm{cyc}, m}^i$, odd-weight vanishing over $\mathbb{Q}$ at odd prime powers $\ell^r$, Hilbert 90, $\ell$-unit Kummer classes, and Steinberg vanishing.
- Canonical truncation $\tau_{\le i}$ in the Beilinson-Lichtenbaum range ($p \le i$), closed ground realizations, and four sharpness theorems.

**Public declarations** (extracted from source; the module docstring lists none)

`polyConstRootsHom`, `polyEvalRootsHom`, `polyEvalRootsHom_polyConstRootsHom`, `polyEvalRootsHom_comp_polyConstRootsHom`, `polyConstRootsHom_injective`, `polyEvalRootsHom_surjective`, `exists_polyConstRootsHom_eq`, `polyConstRootsHom_bijective`, `polyRootsEquiv`, `polyRootsEquiv_apply`, `polyRootsEquiv_bijective`, `polyEvalRootsHom_polyRootsEquiv`, `polyConstRootsHom_polyEvalRootsHom`, `polyEvalRootsHom_bijective`, `polyEvalRootsHom_eq_of_isDomain`, `polyEvalRootsHom_zero_eq_one`, `primeAwayUnit`, `isUnit_primePow_away`, `awayToFieldHom`, `awayToFieldHom_algebraMap`, `unitsMap_awayToFieldHom_primeAwayUnit`, `awayToFieldHom_injective`, `awayAlgebraMap_injective`, `exists_ringOfIntegers_root_of_field_root`, `restrictRoots_ringOfIntegers_bijective`, `restrictRoots_int_to_away_bijective`, `intRootsEquivAway`, `intRootsEquivAway_bijective`, `restrictRoots_away_to_field_bijective`, `awayRootsEquivField`, `awayRootsEquivField_bijective`, `awayRootsEquivField_intRootsEquivAway`, `awayRootsEquivField_primePow_bijective`, `suslinRootsMap`, `suslinRootsMap_injective`, `suslinRootsMap_comp`, `natCard_rootsOfUnity_of_isSepClosed`, `suslinRootsMap_bijective`, `suslinRootsEquiv`, `suslinRootsEquiv_apply` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Suslin Torsion Rigidity and Truncated Etale-Motivic Comparison with Finite Coefficients. (84 declarations; Voevodsky 2011; Weibel 2009)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Voevodsky 2011](https://doi.org/10.4007/annals.2011.174.1.11), *On motivic cohomology with Z/l-coefficients*; [Weibel 2009](https://doi.org/10.1112/jtopol/jtp013), *The norm residue isomorphism theorem*


### The Tame Discrete Valuation Symbol and Steinberg Compatibility

`PaperLib.Algebra.KTheory.TameSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/TameSymbol.lean) · 118 public theorems · 14 definitions · 1,162 lines

For a field `F` equipped with a multiplicative `ℤ`-valuation `v : Valuation F ℤᵐ⁰`, the **tame symbol** sends `a, b : Fˣ` to the residue class in `(IsLocalRing.ResidueField v.valuationSubring)ˣ` of the valuation-zero unit `(-1) ^ (v.ord a * v.ord b) * a ^ v.ord b * b ^ (-v.ord a)`.

**Main declarations**

- `Algebra.KTheory.valuationResidueUnit`, `Algebra.KTheory.tameUnit`, `Algebra.KTheory.ord_tameUnit`: residue units of valuation-zero elements and the signed tame unit.
- `Algebra.KTheory.valuationTameSymbol`, `Algebra.KTheory.valuationTameSymbolHomLeft`, `Algebra.KTheory.valuationTameSymbolHomRight`: the tame symbol and its partial homomorphisms.
- `Algebra.KTheory.valuationTameSymbol_neg_self`, `Algebra.KTheory.valuationTameSymbol_symm`, `Algebra.KTheory.valuationTameSymbol_surjective_of_ord_eq_one`, `Algebra.KTheory.valuationTameSymbol_one_sub`: Steinberg identity, skew-symmetry, uniformizer surjectivity, and Milnor's Lemma 11.4 (`∂_v(a, 1 - a) = 1`).
- `Algebra.KTheory.placeTameSymbol`, `Algebra.KTheory.normPlaceTameSymbol`, `Algebra.KTheory.normPlaceTameSymbol_of_ord_left_eq_zero`, `Algebra.KTheory.normPlaceTameSymbol_of_ord_right_eq_zero`, `Algebra.KTheory.normPlaceTameSymbol_eq_div_of_ord_eq_zero_or`, `Algebra.KTheory.support_placeTameSymbol_subset`: curve-place tame symbols, norm-residue bridges, and finiteness of place support.
- `Algebra.KTheory.padicValuationZ`, `Algebra.KTheory.padicResidueFieldRingEquiv`, `Algebra.KTheory.padicTameSymbol`, `Algebra.KTheory.padicTameSymbol_surjective`, `Algebra.KTheory.finite_primes_padicTameSymbol_ne_one`, `Algebra.KTheory.unsignedTameSymbol_not_steinberg`: the `p`-adic tame symbol onto `(ZMod p)ˣ` (Milnor, Theorem 11.6) and the `p = 3` unsigned counterexample.

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Bass & Tate 1973](https://zbmath.org/?q=an%3A0293.12031), *The Milnor ring of a global field*


### Hopf Central-Extension Transgression and Steinberg Parabolic Coset Calculus

`PaperLib.Algebra.KTheory.VasersteinStability.ParabolicCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VasersteinStability/ParabolicCoset.lean) · 31 public theorems · 3 definitions · 1,222 lines

Develops under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) two reusable components for unstable algebraic `K₂` stability:

1. **Hopf Central-Extension Transgression (`hopfTransgression`, `surjective_hopf_transgression`)**: canonical transgression `H₂(G, ℤ) →+ Additive φ.ker` for any central extension `1 → φ.ker → E →* G → 1`, proved surjective whenever `commutator E = ⊤` (or whenever `φ.ker` lies in a perfect subgroup of `E`) and natural across extension lifts.
2. **Steinberg Lower-Parabolic Coset Invariants (`lastBasisVec_eq_single`, `rawParabolicCoset`, `rawParabolicCoset_zero_zero`, `goodParabolicCoset`, `goodParabolicCoset_def`, `goodParabolicCoset_one`)**: establishes `S_n` conjugation formulas on `upperColHom` and `lowerRowHom`, proves `(lowerIndexSubgroup n R ⊔ lowerRowSubgroup n R) ⊓ ker(toStableGL R) ≤ lowerIndexSubgroup n R`, establishes disjoint-support transvection commutation, and constructs the well-defined `S_n`-equivariant coset map `goodParabolicCoset` on unimodular `n`-columns over rings with `Ring.HasStableRange 2 R` (`3 ≤ n`).

**Public declarations** (extracted from source; the module docstring lists none)

`mutualCommutator_eq_bot_of_ker_le_center`, `hopfTransgression`, `hopfTransgression_def`, `surjective_hopf_transgression_of_le_commutator`, `surjective_hopf_transgression`, `surjective_hopf_transgression_of_perfect_sub`, `hopfTransgression_naturality`, `isUnimodular_pi_iff_dot`, `range_ofUnstable_eq_lowerIndex`, `exists_elemGL_of_mem_lowerIndex`, `exists_lowerIndex_of_elemGL`, `upperCol_mem_lowerSucc`, `lowerRow_mem_lowerSucc`, `upperColHom_single`, `lowerRowHom_single`, `coe_list_prod_transvec`, `conj_upperCol_eq`, `conj_lowerRow_eq`, `sup_lowerIndex_lowerRow_inf_ker_le`, `vecMulVec_mul_zero`, `upperCol_mul_lowerRow_of_disjoint`, `rawParabolicCoset`, `smul_lower_rawParabolicCoset`, `lastBasisVec_eq_single`, `rawParabolicCoset_eq_of_dotProduct`, `rawParabolicCoset_zero_zero`, `goodParabolicCoset`, `goodParabolicCoset_def`, `goodParabolicCoset_one`, `rawParabolicCoset_eq_good`, `goodParabolicCoset_congr`, `smul_lower_goodParabolicCoset`, `smul_upperCol_disjoint_goodParabolicCoset`, `ground_vaserstein_parabolic`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Vaserstein `sr ≤ 2` Surjective `K₂` Stability and Elementary `H₂` Transgression

`PaperLib.Algebra.KTheory.VasersteinStability.SurjectiveK2Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VasersteinStability/SurjectiveK2Stability.lean) · 10 public theorems · 3 definitions · 1,283 lines

Completes under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) Vaserstein's surjective `K₂` stability theorem for commutative rings of Bass stable range at most `2` (hence all Dedekind domains and number-field rings of integers `𝓞 F₀`) and constructs the canonical surjective Hopf transgression from `H₂(E_N(R), ℤ)` onto `Additive (AlgebraicK2 R)`:

1. **Vaserstein Shift Invariance and Equivariant Parabolic Action (`lowerIndex_succ_inf_ker_le`, `surjective_unstableK2_of_hasStableRange_two`, `surjective_unstableK2_ringOfIntegers`)**: extends `goodParabolicCoset` to an `S_{n+1}`-equivariant coset invariant on all unimodular `(n + 1)`-columns for `3 ≤ n` under `[Ring.HasStableRange 2 R]`, proves `lowerIndexSubgroup (n + 1) R ⊓ ker(toStableGL R) ≤ lowerIndexSubgroup n R`, and deduces `Function.Surjective (AlgebraicKTheory.stabilizeUnstableK2 N R)` for every `3 ≤ N`.
2. **Unstable Elementary Central Extension and Surjective `H₂` Transgression (`lowerIndexToSLElementary`, `lowerIndexToSLElementary_central_perfect`, `elementaryK2Transgression`, `surjective_elementaryK2Transgression`, `surjective_elementaryK2Transgression_ringOfIntegers`, `exists_surjective_slElementary_ringOfIntegers`, `exists_surjective_subgroupH2_to_algebraicK2`, `exists_surjective_slH2_to_algebraicK2_of_eq_top`)**: exhibits `1 → AlgebraicK2 R → lowerIndexSubgroup N R → slElementarySubgroup N R → 1` (`3 ≤ N`, `[Ring.HasStableRange 2 R]`) as a central extension with perfect total group and applies `surjective_hopf_transgression` to obtain a surjective homomorphism `H₂(slElementarySubgroup N R, ℤ) →+ Additive (PaperLib.Algebra.KTheory.AlgebraicK2 R)` (and onto `Additive (PaperLib.Algebra.KTheory.AlgebraicK2 R)` from `H₂(SL_N(R), ℤ)` whenever `slElementarySubgroup N R = ⊤`, in particular over Euclidean domains such as `ℤ` and `𝓞 ℚ`).

**Public declarations** (extracted from source; the module docstring lists none)

`lowerIndex_succ_inf_ker_le`, `surjective_unstableK2_of_hasStableRange_two`, `surjective_unstableK2_ringOfIntegers`, `lowerIndexToSLElementary`, `lowerIndexToSLElementary_central_perfect`, `elementaryK2Transgression`, `surjective_elementaryK2Transgression`, `surjective_elementaryK2Transgression_ringOfIntegers`, `exists_surjective_slElementary_ringOfIntegers`, `exists_surjective_subgroupH2_to_algebraicK2`, `exists_surjective_slH2_to_algebraicK2_of_eq_top`, `ground_vaserstein_k2_stability`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Equivariant Bar–Voronoï Resolution and Arithmetic Group Homology Bounds

`PaperLib.Algebra.KTheory.VoronoiTorsion.ArithmeticHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/ArithmeticHomology.lean) · 1 public theorems · 12 definitions · 1,043 lines

Constructs an equivariant Bar–Voronoï projective `ℤ[GL_N(𝓞 F₀)]`-resolution of `ℤ` and establishes unconditional finite generation, torsion finiteness, and explicit single-exponential discriminant bounds on the integral group homology `ArithHomology F₀ N q` of `GL_N(𝓞 F₀)` for every number field `F₀`, rank `1 ≤ N`, and degree `q ≤ N`:

1. **Free `ℤ[GL_N(𝓞 F₀)]` Bar–Voronoï Resolution**: combines the homogeneous bar complex of the finite level-`3` quotient `GL_N(𝓞 F₀) ⧸ congThreeKer F₀ N` with strict chains in `VoronoiFace F₀ N`, using level-`3` stabilizer triviality (`free_cong_face`) for freeness and Voronoï nerve acyclicity (`poset_quasi_iso`) for quasi-isomorphism to `ℤ`.
2. **Arithmetic Homology Finite Generation, Torsion, and Betti Bounds (`arithHomology_fg_and_torsion_le`)**: proves `AddGroup.FG (ArithHomology F₀ N q)`, `Finite (addTorsionSubgroup (ArithHomology F₀ N q))`, and explicit single-exponential discriminant bounds on torsion log-cardinality and rational Betti rank.

**Main results**

- `PaperLib.Algebra.KTheory.VoronoiTorsion.ArithmeticHomology.arithHomology_fg_and_torsion_le`: finite generation, torsion finiteness, and single-exponential discriminant bounds for `H_q(GL_N(𝓞 F₀), ℤ)` when `1 ≤ N` and `q ≤ N`.

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Minkowski Torsion-Freeness and Finite Index of Level-3 Principal Congruence Subgroups

`PaperLib.Algebra.KTheory.VoronoiTorsion.CongruenceThreeFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/CongruenceThreeFree.lean) · 17 public theorems · 5 definitions · 801 lines

Develops under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) Minkowski's torsion-freeness theorem, finite-index bounds for principal congruence subgroups $\Gamma_N(\mathcal{O}_F, m) \le \mathrm{SL}_N(\mathcal{O}_F)$, and explicit single-exponential discriminant estimates over algebraic number fields:

1. **Unimodular Rows, Principal Congruence Subgroups, and Matrix Deviation**: `IsUnimodularVec`, `prinCongSubgroup`, `matrixDeviation`, `matrixDeviation_mul`, and `mem_prinCongSubgroup_iff_dvd_deviation`.
2. **Minkowski $3$-Adic Valuation Ascension and Torsion-Freeness**: `forall_three_pow_dvd_matrixDeviation` and `prinCongSubgroup_three_torsion_free`.
3. **$\mathbb{Z}$-Basis Quotient Equivalence, Finite Index, and Discriminant Bounds**: `ringOfIntegersModSpanEquiv`, `prinCongSubgroup_index_le_pow`, `half_le_log_two_discr`, `three_pow_le_exp_discr`, and `discr_pow_le_exp_discr`, together with sharpness witnesses in levels $m = 1$ and $m = 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUnimodularVec`, `isUnimodularVec_iff`, `isUnimodularVec_single_one`, `prinCongSubgroup`, `mem_prinCongSubgroup_iff`, `matrixDeviation`, `matrixDeviation_mul`, `mem_prinCongSubgroup_iff_dvd_deviation`, `forall_three_pow_dvd_matrixDeviation`, `prinCongSubgroup_three_torsion_free`, `ringOfIntegersModSpanEquiv`, `ringOfIntegersModSpanEquiv_mk_apply`, `ringOfIntegersModSpanEquiv_symm_apply`, `prinCongSubgroup_index_le_pow`, `half_le_log_two_discr`, `log_two_discr_nonneg`, `three_pow_le_exp_discr`, `discr_pow_le_exp_discr`, `companionOrderThreeSL2`, `companionOrderThreeSL2_order_three`, `companionOrderThreeSL2_trace_and_sq`, `level_two_torsion_and_rat_index`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Gabber–Soulé Chain-Step Hadamard Torsion and Finite-Group Coinvariant Bounds

`PaperLib.Algebra.KTheory.VoronoiTorsion.HadamardChainTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/HadamardChainTorsion.lean) · 6 public theorems · 9 definitions · 897 lines

Establishes under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) quantitative torsion and rational Betti rank bounds for bounded integral chain steps and finite-group coinvariants:

1. **Bounded Integral Chain Steps and Coinvariant Quotients**: `IntChainStep`, `chainHomology`, `coinvSubgroup`, and `coinvGroup`.
2. **Gabber–Soulé $\ell^1$ Hadamard–Leibniz Torsion and Rank Bound (`hadamard_torsion_and_rank_le`)**: proves finiteness of `addTorsionSubgroup (chainHomology S)`, rational rank `≤ b`, and `Real.log |chainHomology(S)_tor| ≤ b * Real.log S.colCap`.
3. **Finite-Group Coinvariant Torsion and Pure-Torsion Hurewicz Bounds (`coinvariant_torsion_and_rank_le`, `torsion_hom_finite_card`, `coinv_log_le_exp_discr`)**: proves `|(M_Q)_tor| ≤ T * |Q| ^ R`, Lagrange bounds for homomorphisms out of pure-torsion groups, and single-exponential discriminant absorption for congruence coinvariants.

**Public declarations** (extracted from source; the module docstring lists none)

`IntChainStep`, `chainHomology`, `coinvSubgroup`, `coinvGroup`, `smul_sub_mem_coinvSubgroup`, `hadamard_torsion_and_rank_le`, `coinvariant_torsion_and_rank_le`, `coinv_log_le_exp_discr`, `torsion_hom_finite_card`, `ground_hadamard_chain_coinv`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Hermitian Geodesic Convexity, Chain-Homotopy Acyclicity, and Harmonic Vanishing

`PaperLib.Algebra.KTheory.VoronoiTorsion.HermitianGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/HermitianGeodesic.lean) · 12 public theorems · 6 definitions · 520 lines

Following G. Voronoï (*J. Reine Angew. Math.* **133** (1908), 97–178), A. Ash (*Math. Ann.* **225** (1977), 69–76, §2), H. Garland (*Ann. of Math.* (2) **97** (1973), 375–423), and C. Soulé (*J. Reine Angew. Math.* **517** (1999), 199–209, §1.2), this module develops under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) the convex geometry of positive-definite Hermitian forms and chain-step acyclicity/harmonic finiteness:

1. **Positive-Definite Hermitian Cones and Interior Minimal-Set Intersection**: `hermQuad`, `PosHerm`, `hermMins`, `hermQuad_linComb`, `posHerm_linComb`, `hermMins_segment`, and `convex_hermMins`.
2. **Bounded Integral Chain Steps, Contracting Homotopies, and Garland Harmonic Vanishing**: `BoundedChainStep`, `stepHomology`, `cycle_eq_bdryIn`, `homology_subsingleton`, and `torsion_finite_stepHomology`.

**Public declarations** (extracted from source; the module docstring lists none)

`hermQuad`, `hermQuad_zero`, `PosHerm`, `posHerm_iff`, `hermMins`, `mem_hermMins`, `BoundedChainStep`, `stepHomology`, `unitChainStep`, `hermQuad_linComb`, `isHermitian_linComb`, `posHerm_linComb`, `hermMins_segment`, `cycle_eq_bdryIn`, `homology_subsingleton`, `convex_hermMins`, `torsion_finite_stepHomology`, `ground_hermitian_acyclic`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Conjugate-Invariant Hermitian Cones, Ryshkov Polyhedra, and Voronoï Dual Stars

`PaperLib.Algebra.KTheory.VoronoiTorsion.RyshkovConeSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/RyshkovConeSpace.lean) · 44 public theorems · 17 definitions · 1,418 lines

Develops under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) the real Euclidean geometry of conjugate-invariant archimedean Hermitian forms over a number field `F` (`hermSubspace`, `fromHerm`, `rankOneHerm`), openness and contractibility of `archCone F N`, closedness and sublevel boundedness of the Ryshkov polyhedron `ryshkovSet F N`, Carathéodory closure of `finCone`, geodesic midpoint minimal-vector intersection (`ryshkov_midpoint`), Farkas cone membership (`cone_of_face`), and the poset `VoronoiFace F N` of open contractible dual stars `voronoiStar F S`.

**Public declarations** (extracted from source; the module docstring lists none)

`embFinEquiv`, `toAmb`, `fromAmb`, `hermSubspace`, `fromHerm`, `fromHerm_inj`, `fromHerm_add`, `fromHerm_smul`, `fromHerm_sum`, `fromHerm_herm`, `exists_herm_family`, `finrank_herm_le`, `rankOneHerm`, `rankOne_eval`, `inner_eq_trace`, `inner_rankOne`, `stdHerm`, `archCone`, `ryshkovSet`, `stdHerm_eval`, `std_mem_cone`, `std_mem_ryshkov`, `archCone_open`, `metric_combo`, `archCone_convex`, `inner_cone_pos`, `ryshkovSet_closed`, `cone_margin_pos`, `ryshkov_sublevel_bdd`, `finCone`, `finCone_mono`, `finCone_convex`, `cone_linIndep`, `finCone_closed`, `ryshkov_midpoint`, `ryshkov_fold_mid`, `ryshkovArgmin`, `faceSet`, `mem_faceSet`, `cone_mem_argmin` …

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Arithmetic `GL_N(𝓞 F)` Action, Chain-Orbit Bounds, and Voronoï Star Nerve Acyclicity

`PaperLib.Algebra.KTheory.VoronoiTorsion.VoronoiStarNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/VoronoiTorsion/VoronoiStarNerve.lean) · 14 public theorems · 17 definitions · 1,492 lines

Establishes under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`, `0` megatheorems) the equivariant and homological nerve properties of the Voronoï face poset `VoronoiFace F N`:

1. **Greatest Voronoï Faces and Arithmetic `GL_N(𝓞 F)` Action**: greatest-face star closure `exists_top_face`, dual-primal Hermitian congruence, full-rank lattice frames `face_has_frame`, level-`3` freeness `free_cong_face`, Carathéodory face bases `exists_face_basis`, and strict chain orbit bounds `face_orbit_bound`.
2. **Čech–Singular Nerve Bicomplex (`poset_quasi_iso`)**: small-simplex incidence bicomplex proving quasi-isomorphism of the augmented Voronoï face poset chain complex `posetAug F N` over `ℤ`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_top_face`, `vecImg`, `mem_vecImg`, `smul_strictMono`, `face_has_frame`, `free_cong_face`, `exists_face_basis`, `face_orbit_bound`, `alt_double_sum`, `voronoiFace`, `voronoiBoundary`, `voronoiBoundary_single`, `voronoiBoundary_comp_voronoiBoundary`, `augment_comp_voronoiBoundary`, `posetCpx`, `posetCpx_d`, `posetAug`, `poset_quasi_iso`, `rat_nerve_producers`

**Sources**: [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and etale K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Arf Invariant on $L_2(\mathbb{Z})$ and Even-Signature Isomorphism on $L_0(\mathbb{Z})$

`PaperLib.Algebra.KTheory.WallSurgeryGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/WallSurgeryGroup.lean) · 6 public theorems · 34 definitions · 1,491 lines

Following C. T. C. Wall (*Surgery on Compact Manifolds*, 1970; 2nd ed., AMS, 1999, Theorem 5.4), C. Arf (*J. Reine Angew. Math.* 183 (1941), 148–167), and J. Milnor & D. Husemoller (*Symmetric Bilinear Forms*, Springer, 1973, Chapter II, Theorems 5.1 & 5.3), this module proves:

1. **Arf invariant and $L_2^h(\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$**: `arfPlaneF2`, `arfPlaneInt`, `arfInvariant`, `l0SkewF2EquivZMod2`, and `l2IntEquivZMod2`.
2. **Even unimodular signature divisibility by $8$, $E_8$, and $L_0^h(\mathbb{Z}) \cong \mathbb{Z}$**: `evenUnimodular_signature_dvd_eight`, `e8QuadraticSpace`, `l0IntEquivInt`, and `l2AndL0IntEquiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`arfPlaneF2`, `arfPlaneInt`, `arfInvariant`, `arfInvariant_arfPlaneF2`, `addEquivZMod2OfGen`, `l0SkewF2EquivZMod2`, `l0_skew_f2_equiv_zmod2`, `modTwoQuadraticSpace`, `modTwoWallHom`, `l2IntEquivZMod2`, `l2_int_equiv_zmod2`, `evenUnimodular_signature_dvd_eight`, `toIntLattice`, `e8QuadraticSpace`, `divEightSigHom`, `l0IntEquivInt`, `l0_int_equiv_int`, `l2AndL0IntEquiv`, `l2_and_l0_int_equiv`

**Literature-linked results**

- *theorem, exact match* — Arf isomorphism over F_2 and for L_2(Z), divisibility of even unimodular lattice signatures by 8, and L_0(Z) ~= Z. (5 declarations; Wall 1999; Arf 1941; Milnor & Husemoller 1973)

**Sources**: [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*; [Arf 1941](https://doi.org/10.1515/crll.1941.183.148), *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2 (Teil I)*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


### Trivial Units and Whitehead Groups `Wh(G)`

`PaperLib.Algebra.KTheory.WhiteheadGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/WhiteheadGroup/Basic.lean) · 23 public theorems · 6 definitions · 369 lines

For a group `G` with integral group ring `ℤ[G] = MonoidAlgebra ℤ G`, every signed group element `±g` (`ε ∈ ℤˣ`, `g ∈ G`) defines a monomial unit in `(ℤ[G])ˣ`. Stabilizing `1 × 1` monomial units into the commutative group `K₁(ℤ[G])` factors through `ℤˣ × Gᵃᵇ`, defining the trivial-unit homomorphism `TauCeti.trivialUnitsHom G` whose cokernel is the **Whitehead group** `TauCeti.WhiteheadGroup G`.

**Main declarations**

- `TauCeti.trivialUnitsHom`: the trivial-unit homomorphism `ℤˣ × Gᵃᵇ →* K₁(ℤ[G])`.
- `TauCeti.WhiteheadGroup`: the Whitehead group `Wh(G) = K₁(ℤ[G]) / im(Φ_G)`.
- `TauCeti.WhiteheadGroup.mk`, `TauCeti.WhiteheadGroup.lift`: canonical quotient projection and universal lifting property of `Wh(G)`.
- `TauCeti.WhiteheadGroup.reducedK1QuotientEquiv`: presentation of `Wh(G)` as a quotient of `K̃₁(ℤ[G])`.
- `TauCeti.WhiteheadGroup.map`: covariant functoriality of `Wh(G)` along group homomorphisms.

**Literature-linked results**

- *theorem, exact match* — Vanishing of trivial units in Wh(G), compatibility with reduced K1, and functoriality identities. (4 declarations; Milnor 1966; Oliver 1988; Weibel 2013)

**Sources**: [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Whitehead 1950](https://doi.org/10.2307/2372133), *Simple Homotopy Types*; [Oliver 1988](https://doi.org/10.1017/cbo9780511600654), *Whitehead Groups of Finite Groups*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Canonical Splitting of `K₁(ℤ[G])`, Vanishing of `Wh({1})`, and Inner Invariance

`PaperLib.Algebra.KTheory.WhiteheadGroup.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/WhiteheadGroup/Splitting.lean) · 33 public theorems · 5 definitions · 540 lines

Using the stabilized determinant over the truncated augmentation quotient `Q_{Gᵃᵇ} = ℤ[Gᵃᵇ] / I(Gᵃᵇ)²` and its unit-group isomorphism `(Q_{Gᵃᵇ})ˣ ≃* ℤˣ × Gᵃᵇ`, this module constructs a natural retraction `Ψ_G : K₁(ℤ[G]) →* ℤˣ × Gᵃᵇ` of the trivial-unit homomorphism `Φ_G = TauCeti.trivialUnitsHom G`. Consequently `Φ_G` is split injective and `K₁(ℤ[G])` decomposes canonically and naturally as `(ℤˣ × Gᵃᵇ) × Wh(G)`.

**Main declarations**

- `TauCeti.truncAbelianizationHom`: the canonical ring homomorphism `ℤ[G] →+* ℤ[Gᵃᵇ] / I(Gᵃᵇ)²`.
- `TauCeti.k1GroupRingRetraction`: the natural retraction `Ψ_G : K₁(ℤ[G]) →* ℤˣ × Gᵃᵇ` of `trivialUnitsHom G`.
- `TauCeti.trivialUnitsHom_injective`: injectivity of `trivialUnitsHom G` for every group `G`.
- `TauCeti.WhiteheadGroup.sectionHom`, `TauCeti.AlgebraicK1.groupRingSplittingEquiv`, `TauCeti.WhiteheadGroup.kerRetractionEquiv`: canonical section `σ_Wh : Wh(G) →* K₁(ℤ[G])`, canonical natural splitting `K₁(ℤ[G]) ≃* (ℤˣ × Gᵃᵇ) × Wh(G)`, and kernel identification `ker(Ψ_G) ≃* Wh(G)`.
- `TauCeti.instSubsingletonWhiteheadGroup`, `TauCeti.AlgebraicK1.map_mapDomainRingHom_conj`, `TauCeti.WhiteheadGroup.map_conj`: vanishing of `Wh({1})` and triviality of inner automorphisms on `K₁(ℤ[G])` and `Wh(G)`.
- `TauCeti.WhiteheadGroup.nontrivial_zmod_five`: nontriviality witness for `Wh(Multiplicative (ZMod 5))` via the Higman--Bass unit `-1 + g + g⁻¹` modulo `31`.

**Literature-linked results**

- *theorem, exact match* — Naturality of the K1(Z[G]) splitting, triviality of inner automorphisms on Wh(G), and Higman's nontriviality theorem Wh(Z/5Z) != 1. (4 declarations; Milnor 1966; Higman 1940; Oliver 1988)

**Sources**: [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Oliver 1988](https://doi.org/10.1017/cbo9780511600654), *Whitehead Groups of Finite Groups*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*


### Truncated Augmentation Quotients `ℤ[A] / I(A)²` and Their Units

`PaperLib.Algebra.KTheory.WhiteheadGroup.TruncatedAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/WhiteheadGroup/TruncatedAugmentation.lean) · 20 public theorems · 12 definitions · 569 lines

For any commutative group `A` with integral augmentation ideal `I(A) = ker(ε_A : ℤ[A] → ℤ)`, this module studies the truncated augmentation quotient `Q_A = ℤ[A] / I(A)²`. It constructs a canonical ring isomorphism `Q_A ≃+* TrivSqZeroExt ℤ (Additive A)`, deduces the additive isomorphism `A ≃+ I(A) / I(A)²`, characterizes units in `Q_A`, establishes the group isomorphism `(Q_A)ˣ ≃* ℤˣ × A`, and proves functoriality and naturality along homomorphisms of commutative groups.

**Main declarations**

- `TauCeti.TruncatedAugQuotient.instModuleIntOppositeAdditive`, `TauCeti.TruncatedAugQuotient.instIsCentralScalarIntAdditive`: scoped symmetric `ℤ`-module structure on `Additive A` for `TrivSqZeroExt ℤ (Additive A)`.
- `TauCeti.augIdealInt`, `TauCeti.TruncatedAugQuotient`: integral augmentation ideal `I(A)` and truncated augmentation quotient `Q_A = ℤ[A] / I(A)²`.
- `TauCeti.truncatedAugQuotientRingEquiv`, `TauCeti.augIdealModSqEquiv`: canonical ring isomorphism `Q_A ≃+* TrivSqZeroExt ℤ (Additive A)` and additive isomorphism `A ≃+ I(A) / I(A)²`.
- `TauCeti.isUnit_truncatedAugQuotient_iff`, `TauCeti.truncatedAugUnitsEquiv`: unit criterion in `Q_A` and canonical unit-group isomorphism `(Q_A)ˣ ≃* ℤˣ × A`.
- `TauCeti.truncatedAugQuotientMap`: functoriality of `Q_A` and naturality of the ring and unit isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Unit characterization in Z[A]/I(A)^2, action on monomial units, and naturality of the ring and unit-group equivalences. (4 declarations; Oliver 1988; Weibel 2013)

**Sources**: [Oliver 1988](https://doi.org/10.1017/cbo9780511600654), *Whitehead Groups of Finite Groups*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*


