# Wreath Product

Area `PaperLib.GroupTheory.WreathProduct` of DeepMind's PaperLib: 7 modules, 339 public theorems, 108 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 43 | Permutation Wreath Products, Free Actions, and Base Commutator Structure |
| `Kaloujnine` | 16 | Kaloujnine's Lower Central Series and Nilpotency Class Theorem |
| `KaloujnineKrasner/IteratedSylowResidual` | 41 | Kaloujnine–Krasner Extensions, Iterated Sylow Centers, and Gruenberg Residual Finiteness |
| `KaloujnineKrasner/SemidirectWreathEmbedding` | 84 | Permutational Wreath Products, Kaloujnine–Krasner Embedding, and Sylow $p$-Subgroups |
| `KaloujnineKrasnerLamplighter/KaloujnineKrasnerGrowth` | 51 | Wreath Products, Kaloujnine–Krasner Embeddings, Baumslag's Criterion, and Lamplighter Growth |
| `PermWreathActionInterop/MonomialRegularDistinguishingWreathBridge` | 75 | Interoperability Bridge for Permutation, Monomial, Regular, and Distinguishing Wreath Products |
| `SylowSymmetric` | 29 | Iterated Cyclic Wreath Products, Sylow Subgroups of Symmetric Groups, and Sylow Index Coprimality |

### Permutation Wreath Products, Free Actions, and Base Commutator Structure

`PaperLib.GroupTheory.WreathProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/Basic.lean) · 43 public theorems · 9 definitions · 801 lines

This module develops free-action infrastructure around Mathlib's `IsCancelSMul` and the disjoint-orbit-copy carrier `PaperLib.MulAction.OrbitCopy`, structural decompositions of the permutation wreath product `TauCeti.PermutationWreathProduct D Q X := (X → D) ⋊[mulAutArrow] Q`, subdirect powers of the regular wreath product `TauCeti.PermutationWreathProduct D Q Q`, and two fundamental structural theorems when `D` is nonabelian simple and `Q` acts freely on `X`: triviality of the center without finiteness hypotheses on `X`, and generation/containment of the base group `PaperLib.PermutationWreathProduct.baseSubgroup` inside `[M, baseSubgroup]` for every normal subgroup `M` projecting nontrivially onto `Q`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.MulAction.OrbitCopy`, `PaperLib.MulAction.OrbitCopy.equivProd`, `PaperLib.MulAction.OrbitCopy.instIsCancelSMul`, `PaperLib.MulAction.OrbitCopy.instMulAction`: the `ι`-indexed disjoint union of left-regular copies of `G`, carrying a canonical free `G`-action.
- `PaperLib.PermutationWreathProduct.baseSubgroup`, `PaperLib.PermutationWreathProduct.baseMulEquiv`: the normal base subgroup `ker(rightHom)` and its canonical isomorphism to `X → D`.
- `PaperLib.PermutationWreathProduct.diagHom`, `PaperLib.PermutationWreathProduct.singleHom`: diagonal and single-coordinate base embeddings.
- `PaperLib.PermutationWreathProduct.comapRightHomMulEquiv`: identification of `TauCeti.PermutationWreathProduct D H X` with the preimage of `H : Subgroup Q` under `rightHom`.
- `PaperLib.PermutationWreathProduct.subdirectPowerSubgroup`, `PaperLib.PermutationWreathProduct.subdirectPowerMulEquivOfElem`: subdirect powers of regular wreath products with equal quotient projections, identified with `TauCeti.PermutationWreathProduct D Q (PaperLib.MulAction.OrbitCopy ι Q)`.

**Main results**

- `PaperLib.IsCancelSMul.compHom`: pulling back a free action along an injective monoid homomorphism preserves `IsCancelSMul`.
- `PaperLib.MulAction.OrbitCopy.natCard_eq`: cardinality identity `Nat.card (OrbitCopy ι G) = Nat.card ι * Nat.card G`.
- `PaperLib.PermutationWreathProduct.diagHom_injective`, `PaperLib.PermutationWreathProduct.commute_diagHom_inr`, `PaperLib.PermutationWreathProduct.singleHom_injective`, `PaperLib.PermutationWreathProduct.inr_conj_singleHom`, `PaperLib.PermutationWreathProduct.commute_singleHom_of_ne`, `PaperLib.PermutationWreathProduct.iSup_range_singleHom`: injectivity, conjugation by `SemidirectProduct.inr`, commutation of disjoint coordinates, and generation of `baseSubgroup` for finite `X`.
- `PaperLib.PermutationWreathProduct.right_eq_iff_quotient_mk_baseSubgroup_eq`: equality of top `Q`-coordinates characterizes equality in the quotient modulo `baseSubgroup`.
- `PaperLib.PermutationWreathProduct.center_eq_bot`: triviality of the center when `D` is nonabelian simple, `X` is nonempty, and `Q` acts freely on `X`.
- `PaperLib.PermutationWreathProduct.range_singleHom_le_commutator_of_normal`, `PaperLib.PermutationWreathProduct.commutator_baseSubgroup_eq_of_normal_of_map_rightHom_ne_bot`, `PaperLib.PermutationWreathProduct.baseSubgroup_le_of_normal_of_map_rightHom_ne_bot`: commutator generation and containment of the base group in normal subgroups projecting nontrivially onto `Q`.
- `PaperLib.PermutationWreathProduct.center_ne_bot_of_trivial_action`, `PaperLib.PermutationWreathProduct.commutator_baseSubgroup_ne_of_trivial_action`: general trivial-action obstructions showing nontrivial center and failure of base commutator recovery.

**Literature-linked results**

- *theorem, exact match* — Proves conjugation permutation of coordinate factors by Q, triviality of Z(D wr_X Q) when Q acts faithfully without fixed points, and Peter Neumann's normal-subgroup theorem showing non-base normal subgroups contain [B, B] (and B when D is nonabelian simple). (5 declarations; Neumann 1964; Meldrum 1995; Robinson 1996; Dixon & Mortimer 1996)

**Sources**: [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Neumann 1964](https://doi.org/10.1007/bf01109904), *On the structure of standard wreath products of groups*


### Kaloujnine's Lower Central Series and Nilpotency Class Theorem

`PaperLib.GroupTheory.WreathProduct.Kaloujnine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/Kaloujnine.lean) · 16 public theorems · 8 definitions · 921 lines

This module formalizes Kaloujnine's theorem determining the nilpotency class and lower central series termination bound of the iterated cyclic permutation wreath products $W_{p, r}$ and of arbitrary Sylow $p$-subgroups of symmetric groups $\mathrm{Sym}(\alpha)$ on sets of prime-power cardinality $|\alpha| = p^r$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.PermutationWreathProduct.kaloujnineCommutator`: iterated commutator sequence in `TauCeti.PermutationWreathProduct D (Multiplicative (ZMod p)) (ZMod p)` starting at `SemidirectProduct.inl (Pi.mulSingle 0 d)` and taking successive commutators with the canonical generator of the cyclic top group.

**Main results**

- `PaperLib.Subgroup.lowerCentralSeries_le_of_le_lowerCentralSeries`: scaling bound `K.lowerCentralSeries r ≤ H.lowerCentralSeries ((r + 1) * m - 1)` when `1 ≤ m` and `K ≤ H.lowerCentralSeries (m - 1)`.
- `PaperLib.PermutationWreathProduct.exists_pCentral_filtration_wreath`: inductive lifting of a normal `p`-central filtration of length `c ≥ 1` on `D` to one of length `p * c` on `TauCeti.PermutationWreathProduct D (Multiplicative (ZMod p)) (ZMod p)`.
- `PaperLib.PermutationWreathProduct.lowerCentralSeries_iteratedCyclicWreath_eq_bot`, `PaperLib.PermutationWreathProduct.instIsNilpotentIteratedCyclicWreath`: vanishing of the `p ^ (r - 1)`-th lower central series term of `iteratedCyclicWreath p r` (`1 ≤ r`) and unconditional nilpotency for all `r : ℕ`.
- `PaperLib.PermutationWreathProduct.kaloujnineCommutator_mem_and_eval`, `PaperLib.PermutationWreathProduct.map_evalZero_comap_inl_lowerCentralSeries_eq_top`, `PaperLib.PermutationWreathProduct.lowerCentralSeries_wreath_ne_bot`: support, surjective `0`-coordinate evaluation on `inl⁻¹(γ_{p - 1}(W))`, and nonvanishing of `γ_{p * c - 1}(W)` from `γ_{c - 1}(D) ≠ ⊥`.
- `PaperLib.PermutationWreathProduct.lowerCentralSeries_pred_iteratedCyclicWreath_ne_bot`, `PaperLib.PermutationWreathProduct.nilpotencyClass_iteratedCyclicWreath`: exact lower bound `γ_{p ^ (r - 1) - 1}(W_{p, r}) ≠ ⊥` and Kaloujnine's formula `Group.nilpotencyClass (iteratedCyclicWreath p r) = p ^ (r - 1)` for `1 ≤ r`.
- `PaperLib.PermutationWreathProduct.nonempty_mulEquiv_iteratedCyclicWreath_of_sylow_perm`, `PaperLib.PermutationWreathProduct.lowerCentralSeries_sylow_perm_pow_eq_bot`, `PaperLib.PermutationWreathProduct.nilpotencyClass_sylow_perm_pow`: isomorphism with `W_{p, r}` and exact nilpotency class `p ^ (r - 1)` for any Sylow `p`-subgroup of `Equiv.Perm α` when `Nat.card α = p ^ r`.
- `PaperLib.PermutationWreathProduct.nilpotencyClass_iteratedCyclicWreath_two_two`, `PaperLib.PermutationWreathProduct.nilpotencyClass_iteratedCyclicWreath_three_two`, `PaperLib.PermutationWreathProduct.nilpotencyClass_iteratedCyclicWreath_zero`: concrete positive witnesses (`cl(W_{2, 2}) = 2`, `cl(W_{3, 2}) = 3`) and sharpness of `1 ≤ r` at `r = 0`.

**Literature-linked results**

- *theorem, exact match* — Proves Kaloujnine's theorem: the iterated cyclic wreath product W(p, m) = C_p wr ... wr C_p (and hence every Sylow p-subgroup of Sym(Fin (p^m))) is nilpotent of exact nilpotency class p^(m - 1). (6 declarations; Kaloujnine 1948; Meldrum 1995; Robinson 1996)

**Sources**: [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Kaloujnine 1948](https://doi.org/10.24033/asens.961), *La structure des p-groupes de Sylow des groupes symétriques finis*


### Kaloujnine–Krasner Extensions, Iterated Sylow Centers, and Gruenberg Residual Finiteness

`PaperLib.GroupTheory.WreathProduct.KaloujnineKrasner.IteratedSylowResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/KaloujnineKrasner/IteratedSylowResidual.lean) · 41 public theorems · 9 definitions · 1,186 lines

This module develops three structural pillars of wreath-product group theory on top of the canonical carriers in `PaperLib.GroupTheory.WreathProduct.KaloujnineKrasner.SemidirectWreathEmbedding`, `PaperLib.GroupTheory.WreathProduct.SylowSymmetric`, `PaperLib.GroupTheory.WreathProduct.Kaloujnine`, and `PaperLib.GroupTheory.Geometric.WreathProduct.Basic`:

1. **Universal Kaloujnine–Krasner embedding, normalized sections, and transversal change**: Every group extension `S : GroupExtension A E H` embeds into `TauCeti.PermutationWreathProduct A H H` (`WreathProd A H H`) via `kaloujnineKrasnerOfSection`, admits a normalized section `σ₀ 1 = 1` recovering `a` at base coordinate `1`, satisfies the base-conjugation law `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasner_transversal_conj` under change of transversal, specializes to normal subgroups `N ⊴ E`, and embeds into `StandardRestrictedWreathProduct A H` whenever `H` is finite.
2. **Exact center and Kaloujnine Sylow `p`-subgroup isomorphism**: Every Sylow `p`-subgroup `P : Sylow p (Equiv.Perm α)` with `Nat.card α = p ^ n` is isomorphic to `PaperLib.PermutationWreathProduct.iteratedCyclicWreath p n` of order `p ^ ((p ^ n - 1) / (p - 1))` and nilpotency class `p ^ (n - 1)` (`1 ≤ n`), and for all `1 ≤ n` the center of `iteratedCyclicWreath p n` (and hence of `P`) is cyclic of order `p`.
3. **Gruenberg's residual finiteness criterion (1957)**: Every finite-index restricted wreath product `RestrictedWreathProduct A Γ I` (`[Finite I]`) is residually finite whenever `A` and `Γ` are residually finite; for arbitrary groups `A` and `H`, `StandardRestrictedWreathProduct A H` is residually finite if and only if `A` and `H` are residually finite and either `H` is finite or `A` is abelian, illustrated on `(ℤ/2ℤ) ≀ ℤ`, `Sym(3) ≀ ℤ`, `Sym(3) ≀ (ℤ/2ℤ)`, `ℚ ≀ (ℤ/2ℤ)`, and `(ℤ/2ℤ) ≀ ℚ`.

**Main definitions**

- `PaperLib.GroupTheory.WreathProduct.normalizedSection`: section modified at `1 : H` so that `normalizedSection S σ 1 = 1`.
- `PaperLib.GroupTheory.WreathProduct.transversalChangeBase`: base comparison function `h ↦ S.inl⁻¹ ((σ₁ h)⁻¹ * σ₂ h)` between two sections `σ₁, σ₂ : S.Section`.
- `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasnerRestrictedOfSection`: Kaloujnine–Krasner embedding into `StandardRestrictedWreathProduct A H` when `[Finite H]`.
- `PaperLib.GroupTheory.WreathProduct.iteratedCyclicWreathOneMulEquiv`, `PaperLib.GroupTheory.WreathProduct.centerIteratedCyclicWreathOneMulEquiv`: canonical identifications of `iteratedCyclicWreath p 1` and its center with `Multiplicative (ZMod p)`.

**Main results**

- `PaperLib.GroupTheory.WreathProduct.exists_normalizedSection`, `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasnerOfSection_inl_left`, `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasnerOfSection_normalized_inl_left_one`: existence of normalized sections and kernel-coordinate recovery at `1`.
- `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasner_transversal_conj`, `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasner_transversal_conj_left`, `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasner_extensionEmbeds_inWreath`, `PaperLib.GroupTheory.WreathProduct.kaloujnineKrasner_normalSubgroup_embeds`: base-conjugation under transversal change and universal Kaloujnine–Krasner extension and normal-subgroup embeddings.
- `PaperLib.GroupTheory.WreathProduct.mem_center_permWreath_zmod_iff`, `PaperLib.GroupTheory.WreathProduct.nonempty_center_iteratedCyclicWreath_mulEquiv`, `PaperLib.GroupTheory.WreathProduct.card_center_iteratedCyclicWreath`, `PaperLib.GroupTheory.WreathProduct.isCyclic_center_iteratedCyclicWreath`, `PaperLib.GroupTheory.WreathProduct.card_center_iteratedCyclicWreath_zero`: exact cyclic center of order `p` for `iteratedCyclicWreath p n` (`1 ≤ n`) and triviality at `n = 0`.
- `PaperLib.GroupTheory.WreathProduct.iteratedWreathZp_isSylowP_ofSymmetricPpow`, `PaperLib.GroupTheory.WreathProduct.sylowWreath_p_pow_spec`: Kaloujnine isomorphism, order, nilpotency class, and center order for Sylow `p`-subgroups of `Equiv.Perm α` with `|α| = p ^ n`.
- `PaperLib.GroupTheory.WreathProduct.permWreathProduct_residuallyFinite_of_finite`, `PaperLib.GroupTheory.WreathProduct.restrictedWreathProduct_residuallyFinite_of_finite`, `PaperLib.GroupTheory.WreathProduct.not_residuallyFinite_standardWreath_of_infinite_nonabelian`, `PaperLib.GroupTheory.WreathProduct.standardRestrictedWreathProduct_residuallyFinite_of_comm`, `PaperLib.GroupTheory.WreathProduct.lamplighterWreath_residualFiniteness_crit`: Gruenberg's 1957 residual finiteness criterion for restricted wreath products.
- `PaperLib.GroupTheory.WreathProduct.lamplighter_residuallyFinite`, `PaperLib.GroupTheory.WreathProduct.not_residuallyFinite_permFinThree_wreath_int`, `PaperLib.GroupTheory.WreathProduct.residuallyFinite_permFinThree_wreath_zmodTwo`, `PaperLib.GroupTheory.WreathProduct.not_residuallyFinite_rat_wreath_zmodTwo`, `PaperLib.GroupTheory.WreathProduct.not_residuallyFinite_zmodTwo_wreath_rat`: positive lamplighter theorem and hypothesis-sharpness counterexamples.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Gorenstein 2007, *Finite Groups*


### Permutational Wreath Products, Kaloujnine–Krasner Embedding, and Sylow $p$-Subgroups

`PaperLib.GroupTheory.WreathProduct.KaloujnineKrasner.SemidirectWreathEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/KaloujnineKrasner/SemidirectWreathEmbedding.lean) · 84 public theorems · 30 definitions · 1,107 lines

This module develops unrestricted and finitely supported (restricted) permutational wreath products, imprimitive actions and wreath-product associativity along $X \times Y$, the universal Kaloujnine–Krasner embedding of any group extension into a wreath product, and Kaloujnine's explicit Sylow $p$-subgroup embedding of iterated cyclic wreath products into $\mathrm{Perm}(p^k)$.

**Main definitions and results**

- **Unrestricted and restricted permutational wreath products**:
- `WreathProd`: unrestricted permutational wreath product `(X → H) ⋊ G` (`TauCeti.PermutationWreathProduct`).
- `wreathProdInl`, `wreathProdInr`, `wreathProdRightHom`, `wreathProdExtension`, `wreathProdMapBase`, `wreathProdCongrIndex`, `regularWreathProdMulEquiv`, and `wreathProd_card`.
- `FinSuppBase`, `restrictedShiftAction`, `RestrictedWreathProd`, `restrictedToWreathProd`, `restrictedWreathProdEquiv`, `restrictedWreathProd_card`, and the infinite-index strictness witness `not_surjective_restrictedToWreathProd_int_zmod_two`.
- **Imprimitive action and associativity along `X × Y`**:
- `imprimitiveMulAction`, `imprimitivePermHom`, and `imprimitivePermHom_injective`.
- `wreathProdAssoc` equating `WreathProd (WreathProd H G X) K Y` with `WreathProd H (WreathProd G K Y) (X × Y)`.
- **Kaloujnine–Krasner universal embedding theorem**:
- `kaloujnineKrasnerOfSection` and `kaloujnineKrasner_extension_embedding`.
- Normal-subgroup specialization `kaloujnineKrasnerSubgroup` and non-split witness for `0 → ℤ/2ℤ → ℤ/4ℤ → ℤ/2ℤ → 0`.
- **Iterated cyclic wreath product and Sylow $p$-subgroups**:
- `IteratedCpWreath`, `iteratedCpWreathToPerm`, `iteratedCpWreathToPerm_injective`, `iteratedCpWreath_card`, `iteratedCpWreathSylow`, `iteratedCpWreath_isSylow`, and the `p = 2, k = 2` witness in `Equiv.Perm (Fin 4)`.

**Sources**: [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Neumann 1964](https://doi.org/10.1007/bf01109904), *On the structure of standard wreath products of groups*; [Kaloujnine 1948](https://doi.org/10.24033/asens.961), *La structure des p-groupes de Sylow des groupes symétriques finis*


### Wreath Products, Kaloujnine–Krasner Embeddings, Baumslag's Criterion, and Lamplighter Growth

`PaperLib.GroupTheory.WreathProduct.KaloujnineKrasnerLamplighter.KaloujnineKrasnerGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/KaloujnineKrasnerLamplighter/KaloujnineKrasnerGrowth.lean) · 51 public theorems · 21 definitions · 1,405 lines

Formalization under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of: (1) restricted and unrestricted permutational wreath products (`restrictedWreathGroup`, `unrestrictedWreathGroup`, `standardRestrictedWreathGroup`) and `restrictedToUnrestrictedHom`; (2) Kaloujnine–Krasner universal extension embeddings, infinite-quotient non-factorization, and iterated cyclic Sylow $p$-subgroups of $\mathrm{Sym}(\mathrm{Fin}(p^k))$ (class $p^{k - 1}$); (3) exact derived length of solvable wreath products; (4) Baumslag's (1959) nilpotency criterion with sharpness witnesses; and (5) presentation, non-finite presentability, exponential growth, metabelianity, non-polycyclicity, and torsion of $(\mathbb{Z}/2\mathbb{Z}) \wr \mathbb{Z}$.

**Public declarations** (extracted from source; the module docstring lists none)

`restrictedWreathGroup`, `unrestrictedWreathGroup`, `standardRestrictedWreathGroup`, `restrictedWreathGroup_mul_left_apply`, `restrictedWreathGroup_mul_right`, `restrictedWreathGroup_inv_left_apply`, `restrictedWreathGroup_inv_right`, `unrestrictedWreathGroup_mul_left`, `unrestrictedWreathGroup_mul_right`, `unrestrictedWreathGroup_inv_left`, `unrestrictedWreathGroup_inv_right`, `restrictedToUnrestrictedHom`, `restrictedToUnrestrictedHom_left`, `restrictedToUnrestrictedHom_right`, `restrictedToUnrestrictedHom_injective`, `restrictedEquivUnrestricted`, `restrictedEquivUnrestricted_left`, `restrictedEquivUnrestricted_right`, `restrictedEquivUnrestricted_symm_left`, `restrictedEquivUnrestricted_symm_right`, `restrictedEquivUnrestricted_toMonoidHom`, `restrictedToUnrestrictedHom_bijective_of_finite`, `not_surjective_restrictedToUnrestrictedHom`, `kaloujnineKrasner_universalExtension_embedding`, `kaloujnineKrasner_normalSubgroup_embedding`, `kaloujnineKrasner_regularWreath_embedding`, `not_factor_kaloujnineKrasnerSubgroup_restricted`, `sylow_perm_pow_nonempty_mulEquiv_iteratedCpWreath`, `iteratedCpWreath_card_eq`, `sylow_perm_pow_card_eq`, `iteratedCpWreath_isNilpotent`, `iteratedCpWreath_nilpotencyClass`, `sylow_perm_pow_nilpotencyClass`, `unrestrictedWreathGroup_isSolvable`, `unrestrictedWreathGroup_derivedLength_le`, `restrictedWreathGroup_isSolvable`, `restrictedWreathGroup_derivedLength_le`, `standardRestrictedWreathGroup_derivedLength_add_one`, `unrestrictedWreathGroup_derivedLength_add_one`, `center_standardRestrictedWreathGroup_eq_bot_of_infinite` …

**Sources**: [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*; [Mann 2011](https://doi.org/10.1017/cbo9781139095129), *How Groups Grow*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Vershik & Kaimanovich 1983](https://doi.org/10.1214/aop/1176993497), *Random Walks on Discrete Groups: Boundary and Entropy*; [Parry 1992](https://doi.org/10.1090/s0002-9947-1992-1062874-3), *Growth Series of Some Wreath Products*; [Baumslag 1959](https://doi.org/10.1017/s0305004100033934), *Wreath products and p-groups*; [Baumslag 1961](https://doi.org/10.1007/bf01211007), *Wreath products and finitely presented groups*; [Kaloujnine 1948](https://doi.org/10.24033/asens.961), *La structure des p-groupes de Sylow des groupes symétriques finis*; [Hall 1954](https://doi.org/10.1112/plms/s3-4.1.419), *Finiteness conditions for soluble groups*


### Interoperability Bridge for Permutation, Monomial, Regular, and Distinguishing Wreath Products

`PaperLib.GroupTheory.WreathProduct.PermWreathActionInterop.MonomialRegularDistinguishingWreathBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/PermWreathActionInterop/MonomialRegularDistinguishingWreathBridge.lean) · 75 public theorems · 19 definitions · 1,370 lines

This module builds a verified interoperability bridge under standard Lean axioms between:

- `PaperLib.MulAction.wreathSubgroup` and `TauCeti.PermSubgroupWreathProduct`, `TauCeti.WreathProduct`, `TauCeti.PermutationWreathProduct`, and Mathlib's `RegularWreathProduct` (`D ≀ᵣ Q`), together with cardinality transport and imprimitive/product permutation action transports;
- `Subgroup.monomialHom` and `Subgroup.monomialFinHom` into `PaperLib.MulAction.wreathSubgroup`, with injectivity, range cardinality, and Lagrange divisibility;
- the **Kaloujnine–Krasner universal embedding theorem** for arbitrary (possibly infinite) group extensions `S : GroupExtension N E Q` into `N ≀ᵣ Q`, `TauCeti.PermutationWreathProduct N Q Q`, and `PaperLib.MulAction.wreathSubgroup N (MulAction.toPermHom Q Q).range`, together with finite divisibility and nontrivial non-abelian and non-split witnesses;
- the **Chan binomial distinguishing-number theorem** for imprimitive wreath products `imprimitiveWreathPerm H P ≤ Equiv.Perm (ι × Λ)`, sharpness when `H = ⊤`, the base lower bound, and the concrete `D(S₂ ≀ S₂) = 3` witness on `Fin 2 × Fin 2`.

**Main declarations**

- `GroupTheory.PermWreathWellsInterop.wreathSubgroupEquivPermSubgroupWreath`: canonical isomorphism `PaperLib.MulAction.wreathSubgroup G P ≃* TauCeti.PermSubgroupWreathProduct G ι P`.
- `GroupTheory.PermWreathWellsInterop.regularWreathProductEquivWreathSubgroup`: canonical isomorphism `(D ≀ᵣ Q) ≃* PaperLib.MulAction.wreathSubgroup D (MulAction.toPermHom Q Q).range`.
- `GroupTheory.PermWreathWellsInterop.imprimitiveWreathSubgroupToPerm`, `GroupTheory.PermWreathWellsInterop.imprimitiveWreathPerm`, `GroupTheory.PermWreathWellsInterop.productWreathSubgroupToPerm`: imprimitive and product permutation representations of `PaperLib.MulAction.wreathSubgroup`.
- `GroupTheory.PermWreathWellsInterop.monomialFinHom_injective_card`: injectivity, range cardinality, and Lagrange divisibility for `Subgroup.monomialFinHom`.
- `GroupTheory.PermWreathWellsInterop.kaloujnineKrasnerHom` and `GroupTheory.PermWreathWellsInterop.kaloujnineKrasner_extension_embedding`: explicit Kaloujnine–Krasner embedding `E →* (N ≀ᵣ Q)` for any `GroupExtension N E Q`.
- `GroupTheory.PermWreathWellsInterop.distinguishingNumber_wreathProduct_bound`, `GroupTheory.PermWreathWellsInterop.distinguishingNumber_imprimitiveWreathPerm_top_le_iff`, `GroupTheory.PermWreathWellsInterop.distinguishingNumber_le_imprimitiveWreathPerm`: Chan's binomial bound, `H = ⊤` sharpness, and base lower bound for `imprimitiveWreathPerm H P`.

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Cameron 1999](https://doi.org/10.1017/cbo9780511623677), *Permutation Groups*; [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*; [Chan 2006](https://doi.org/10.1007/s10801-006-0006-7), *The distinguishing number of the direct product and wreath product action*; [Albertson & Collins 1996](https://doi.org/10.37236/1242), *Symmetry Breaking in Graphs*


### Iterated Cyclic Wreath Products, Sylow Subgroups of Symmetric Groups, and Sylow Index Coprimality

`PaperLib.GroupTheory.WreathProduct.SylowSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/SylowSymmetric.lean) · 29 public theorems · 12 definitions · 694 lines

This module constructs the iterated cyclic permutation wreath products $W_{p, r}$ on top of `TauCeti.PermutationWreathProduct`, proves their geometric-series cardinality formulas and faithful imprimitive permutation embeddings into $\mathrm{Perm}(\mathrm{Fin}(p^r))$, constructs the explicit block-product Sylow $\ell$-subgroups $\prod_{r \ge 0} W_{\ell, r}^{a_r} \le \mathfrak{S}_d$ along the base-$\ell$ digit expansion $d = \sum_{r \ge 0} a_r \ell^r$, and establishes coprimality and integral Bézout combinations for the indices $[G : P_\ell]$ of Sylow $\ell$-subgroups of any nontrivial finite group $G$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.PermutationWreathProduct.iteratedCyclicWreath`, `PaperLib.PermutationWreathProduct.instGroupIteratedCyclicWreath`, `PaperLib.PermutationWreathProduct.instDecidableEqIteratedCyclicWreath`, `PaperLib.PermutationWreathProduct.instFintypeIteratedCyclicWreath`: the iterated cyclic permutation wreath product $W_{p, r}$ with $W_{p, 0} = \mathrm{PUnit}$ and $W_{p, r + 1} = W_{p, r} \wr_{\mathbb{Z}/p\mathbb{Z}} \mathrm{Multiplicative}(\mathbb{Z}/p\mathbb{Z})$.
- `PaperLib.PermutationWreathProduct.imprimitivePermHom`, `PaperLib.PermutationWreathProduct.zmodProdFinPowEquiv`, `PaperLib.PermutationWreathProduct.iteratedCyclicWreathToPerm`: single-step and iterated imprimitive permutation representations into $\mathrm{Perm}(\mathrm{Fin}(p^r))$.
- `PaperLib.PermutationWreathProduct.SylowWreathCarrier`, `PaperLib.PermutationWreathProduct.digitsBlockEquiv`, `PaperLib.PermutationWreathProduct.sylowWreathSigmaHom`, `PaperLib.PermutationWreathProduct.sylowWreathToPerm`, `PaperLib.PermutationWreathProduct.sylowWreathSubgroup`, `PaperLib.PermutationWreathProduct.sylowWreathMulEquiv`, `PaperLib.PermutationWreathProduct.sylowWreath`: explicit block-product Sylow $\ell$-subgroups of $\mathrm{Perm}(\mathrm{Fin}\,d)$ and their isomorphism to $\prod_r W_{\ell, r}^{a_r}$.

**Main results**

- `PaperLib.PermutationWreathProduct.card_iteratedCyclicWreath_geom_sum`, `PaperLib.PermutationWreathProduct.card_iteratedCyclicWreath`: geometric-series cardinality formula $|W_{p, r}| = p^{\sum_{k < r} p^k} = p^{(p^r - 1)/(p - 1)}$.
- `PaperLib.PermutationWreathProduct.imprimitivePermHom_injective`, `PaperLib.PermutationWreathProduct.iteratedCyclicWreathToPerm_injective`: faithfulness of the imprimitive permutation embeddings.
- `PaperLib.PermutationWreathProduct.sub_one_mul_padicValNat_factorial_eq`, `PaperLib.PermutationWreathProduct.sum_digits_mul_geom_eq_padicValNat_factorial`: Legendre's base-$\ell$ digit-sum and geometric-series formulas for $v_\ell(d!)$.
- `PaperLib.PermutationWreathProduct.sylowWreathToPerm_injective`, `PaperLib.PermutationWreathProduct.card_sylowWreathSubgroup`, `PaperLib.PermutationWreathProduct.isSylow_sylowWreathSubgroup`: faithfulness, cardinality, and Sylow property of `PaperLib.PermutationWreathProduct.sylowWreathSubgroup`.
- `PaperLib.Finset.exists_int_linear_comb_gcd`, `PaperLib.PermutationWreathProduct.sylow_index_eq_card_div_pow_factorization`, `PaperLib.PermutationWreathProduct.gcd_sylow_index_eq_one`, `PaperLib.PermutationWreathProduct.exists_int_linear_comb_sylow_index`: coprimality $\gcd_{\ell \mid |G|} [G : P_\ell] = 1$ and integral Bézout combinations $\sum_{\ell \mid |G|} b_\ell [G : P_\ell] = 1$ for any nontrivial finite group $G$.

**Literature-linked results**

- *theorem, exact match* — Proves |W(p, m)| = p^((p^m - 1)/(p - 1)), Legendre's identity (p - 1) v_p(n!) = n - s_p(n), Kaloujnine's theorem that prod_k W(p, k)^(a_k) embeds as a Sylow p-subgroup of S_n, and global gcd = 1 of all Sylow indices in any nontrivial finite group. (6 declarations; Kaloujnine 1948; Dixon & Mortimer 1996; Robinson 1996; Gorenstein 2007)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Kaloujnine 1948](https://doi.org/10.24033/asens.961), *La structure des p-groupes de Sylow des groupes symétriques finis*; [Meldrum 1995](https://openalex.org/W659048256), *Wreath Products of Groups and Semigroups*


