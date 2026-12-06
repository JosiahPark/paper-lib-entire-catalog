# Cohomology

Area `PaperLib.GroupTheory.Cohomology` of DeepMind's PaperLib: 7 modules, 298 public theorems, 160 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EndsL2Positivity` | 8 | Positivity of the First $L^2$-Betti Number and Multi-Ended Finite-Index Rigidity |
| `FactorSetSchreierInterop/SchreierFactorSetAbelianExtensionBridge` | 75 | Interoperability Bridge between Factor Sets, Schreier Extensions, and Surjective Quotients |
| `FirstL2Betti` | 39 | The First $L^2$-Betti Number and Finite-Index Rigidity |
| `KoszulSign` | 36 | Koszul Signs and Graded Tensor-Slot Operators |
| `SchurExtension/CrossedHomExtensions` | 56 | Low-Degree Group Cohomology, Schreier Extension Classification, and Abelian Schur–Zassenhaus |
| `SerreTensor` | 1 | Serre's Tensor Induction for Bounded Projective Resolutions |
| `WellsCompatibleLiftInterop/GroupExtensionWellsExactSequenceBridge` | 83 | Wells Exact Sequence and Compatible Lifts Bridge for Group Extensions |

### Positivity of the First $L^2$-Betti Number and Multi-Ended Finite-Index Rigidity

`PaperLib.GroupTheory.Cohomology.EndsL2Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/EndsL2Positivity.lean) · 8 public theorems · 3 definitions · 691 lines

This module combines Kesten's spectral gap for groups containing a non-abelian free subgroup with the proper-cut $1$-cocycle construction of Bekka and Valette to prove under standard Lean axioms that every group $G$ with at least three ends ($3 \le e(G, \{1\})$) has strictly positive first $L^2$-Betti number $\beta_1^{(2)}(G) > 0$, and is therefore finite-index rigid.

**Main definitions**

- `PaperLib.GroupTheory.Cohomology.cutCocycle`: the $1$-cocycle $c_B(g)(x) = \mathbf{1}_{g B}(x) - \mathbf{1}_B(x) \in \ell^2(G, \mathbb{R})$ attached to an almost-invariant cut $A \subseteq G$ via $B := A^{-1}$.

**Main results**

- `PaperLib.GroupTheory.Cohomology.spectralGap_freeGroupFinTwo`: Kesten's spectral gap $\|f\|_2^2 \le 4 (\|\lambda_{x_0} f - f\|_2^2 + \|\lambda_{x_1} f - f\|_2^2)$ on $\ell^2(F_2, \mathbb{R})$.
- `PaperLib.GroupTheory.Cohomology.spectralGap_of_freeGroupFinTwo_injective`: lifting the spectral gap to any group admitting an injective homomorphism $F_2 \hookrightarrow G$.
- `PaperLib.GroupTheory.Cohomology.spectralGap_of_gen`: spectral gap with respect to any finite generating family of a group containing $F_2$.
- `PaperLib.GroupTheory.Cohomology.isOneCocycle_cutCocycle`: $c_B$ is a $1$-cocycle.
- `PaperLib.GroupTheory.Cohomology.firstL2Betti_pos_of_spectralGap_and_cut`: positivity of $\beta_1^{(2)}(G)$ from a proper almost-invariant cut and a spectral gap.
- `PaperLib.GroupTheory.Cohomology.firstL2Betti_pos_of_three_le_pairEndCount`: every finitely generated group with $3 \le e(G, \{1\})$ satisfies $\beta_1^{(2)}(G) > 0$.
- `PaperLib.GroupTheory.Cohomology.isFiniteIndexRigid_of_fg_three_le_pairEndCount`: every group with $3 \le e(G, \{1\})$ is finite-index rigid.

**Sources**: [Kesten 1959](https://doi.org/10.7146/math.scand.a-10568), *Full Banach Mean Values on Countable groups*


### Interoperability Bridge between Factor Sets, Schreier Extensions, and Surjective Quotients

`PaperLib.GroupTheory.Cohomology.FactorSetSchreierInterop.SchreierFactorSetAbelianExtensionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/FactorSetSchreierInterop/SchreierFactorSetAbelianExtensionBridge.lean) · 75 public theorems · 33 definitions · 1,391 lines

This module bridges `TauCeti.FactorSet` and `TauCeti.GroupExtension.Of.Surjective` with the inhomogeneous low-degree group cohomology and `AbelianExtension` framework of `PaperLib.GroupTheory.Cohomology.SchurExtension.CrossedHomExtensions`, all under standard Lean axioms.

**Main definitions and results**

- **Section 1 (Factor-set extensions, `Extension.equivProd`, and Schreier classification)**: transport API for `TauCeti.FactorSet.Extension.equivProd`, `factorSetExtEquivAbelianExtension`, universe-polymorphic `FactorSetCohomologous`, `factorSetCohomologous_iff_nonempty_equiv`, `factorSetQuotEquivAbelianExtensionQuot`, and in `Type` the bridge `factorSetQuotEquivAbelianExtensionClasses` compatible with `TauCeti.FactorSet.cohomologyClassEquiv` and `secondCohomologyEquivAbelianExtensions`.
- **Section 2 (Trivial factor sets, semidirect splittings, and `CrossedHom` rescalings)**: `trivialFactorSetGroupExtensionEquiv`, `trivialFactorSet_iff_semidirectSplit`, `trivialFactorSet_tfae`, `sectionChange_factorSet_div`, `sectionChange_coboundary_crossedHom`, `twistSectionByCrossedHom`, and `groupExtensionAutEquivCrossedHom` (with inner `A`-conjugation corresponding to `principalCrossedHom a⁻¹`).
- **Section 3 (Coefficient functoriality & `CrossedHom` pushforward)**: `factorSet_map_id`, `factorSet_map_comp`, `factorSet_map_trivial`, `factorSet_map_cohomologous`, `mapExtensionPushforwardSplitting`, `crossedHomMap`, and `mapFirstCohomology`.
- **Section 4 (Pullback extensions & restriction compatibility)**: `pullbackGroupExtension`, `pullbackAbelianExtension`, `resFactorSetPullbackExtensionEquiv`, `pullbackSection`, `factorSet_pullbackSection_eq_resFactorSet`, `resFactorSet_map_compat`, `pullbackAbelianExtensionClass`, `secondCohomologyEquiv_resSecondCohomology`, and `pullbackAut_corresponds_crossedHomRes`.
- **Section 5 (`GroupExtension.ofSurjective` & `GroupExtension.ofMulEquivKer` reconstruction)**: `ofSurjectiveFactorSetReconstruction`, `ofSurjectiveAbelianExtension`, `ofSurjectiveKerFactorSetReconstruction`, and `ofMulEquivKer_splits_iff_factorSet_coboundary`.
- **Section 6 (Concrete non-vacuity and sharpness witnesses)**: direct product reconstruction for `ℤ/2ℤ × ℤ/3ℤ →* ℤ/3ℤ`, nontrivial crossed-homomorphism section twisting for the dihedral inversion action `zmod2InversionAction` on `ℤ/3ℤ`, and the non-split central extension `1 → ℤ/2ℤ → ℤ/4ℤ → ℤ/2ℤ → 1` whose restriction to `⊥ ≤ ℤ/2ℤ` splits.

**Literature-linked results**

- *theorem, exact match* — Cohomologous normalized 2-cocycles, equivalence of abelian extensions, crossed-homomorphism automorphism group of an extension, pullbacks, and factor-set reconstruction from surjective homomorphisms. (10 declarations; Brown 1982; Weibel 1994)
- *theorem, exact match* — Compatibility of factor-set cohomology classes with pullback restriction and characterization of split extensions by coboundary factor sets. (5 declarations; Brown 1982; Weibel 1994)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### The First $L^2$-Betti Number and Finite-Index Rigidity

`PaperLib.GroupTheory.Cohomology.FirstL2Betti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/FirstL2Betti.lean) · 39 public theorems · 27 definitions · 1,498 lines

Elementary Hilbert-space theory of the first $L^2$-Betti number `firstL2Betti` of a finitely generated discrete group via reduced $1$-cohomology with coefficients in `lp (fun _ : G ↦ ℝ) 2`, under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Cohomology.leftReg`, `PaperLib.GroupTheory.Cohomology.rightReg`, `PaperLib.GroupTheory.Cohomology.rightRegPi`, `PaperLib.GroupTheory.Cohomology.basisVec`: left/right regular representations on $\ell^2(G, \mathbb{R})$ and $\ell^2(G)^I$ and basis vectors.
- `PaperLib.GroupTheory.Cohomology.vonNeumannDim`: von Neumann dimension of closed subspaces.
- `PaperLib.GroupTheory.Cohomology.IsOneCocycle`, `PaperLib.GroupTheory.Cohomology.coboundaryMap`, `PaperLib.GroupTheory.Cohomology.cocycleSubmodule`, `PaperLib.GroupTheory.Cohomology.coboundarySubmodule`, `PaperLib.GroupTheory.Cohomology.harmonicSubmodule`: $1$-cocycles, coboundaries, and harmonics.
- `PaperLib.GroupTheory.Cohomology.firstL2BettiOfGen`, `PaperLib.GroupTheory.Cohomology.firstL2Betti`: first $L^2$-Betti number.

**Main results**

- `PaperLib.GroupTheory.Cohomology.sum_norm_sq_eq_adjoint`, `PaperLib.GroupTheory.Cohomology.vonNeumannDim_eq_of_equivariant`: equivariant trace identity and polar-decomposition invariance of von Neumann dimension.
- `PaperLib.GroupTheory.Cohomology.firstL2BettiOfGen_eq`, `PaperLib.GroupTheory.Cohomology.firstL2Betti_eq_of_gen`, `PaperLib.GroupTheory.Cohomology.firstL2Betti_mulEquiv`, `PaperLib.GroupTheory.Cohomology.firstL2Betti_nonneg`, `PaperLib.GroupTheory.Cohomology.firstL2Betti_pos_iff`, `PaperLib.GroupTheory.Cohomology.firstL2Betti_subgroup`, `PaperLib.GroupTheory.Cohomology.isFiniteIndexRigid_of_firstL2Betti_pos`: invariance, positivity, finite-index multiplicativity via Eckmann--Shapiro, and finite-index rigidity.

**Sources**: [Lück 2002](https://doi.org/10.1007/978-3-662-04687-6), *L2-Invariants: Theory and Applications to Geometry and K-Theory*


### Koszul Signs and Graded Tensor-Slot Operators

`PaperLib.GroupTheory.Cohomology.KoszulSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/KoszulSign.lean) · 36 public theorems · 7 definitions · 737 lines

This module defines the Koszul permutation sign `PaperLib.GroupTheory.Cohomology.koszulSign` on degree tuples, together with graded slot operators `slotOp`, signed slot operators `signSlotOp`, pure tensor embeddings `pureTensor`, and sequential prefix compositions `compOps` on finitely supported functions `(Fin m → α) →₀ R`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Cohomology.koszulSign`: Koszul sign of a permutation `π : Perm (Fin m)` acting on a degree vector `d : Fin m → ℕ`.
- `PaperLib.GroupTheory.Cohomology.totalDeg`: total degree of a tuple `σ : Fin m → α`.
- `PaperLib.GroupTheory.Cohomology.slotOp`: unsigned `R`-linear slot operator on `(Fin m → α) →₀ R`.
- `PaperLib.GroupTheory.Cohomology.prefixSign`, `PaperLib.GroupTheory.Cohomology.signSlotOp`: Koszul-signed slot operator incorporating `(-1) ^ (∑ a < k, deg (σ a))`.
- `PaperLib.GroupTheory.Cohomology.pureTensor`: external tensor product of `m` elements of `α →₀ R` into `(Fin m → α) →₀ R`.
- `PaperLib.GroupTheory.Cohomology.compOps`: prefix composition of slot operators on slots `< k`.

**Main results**

- `PaperLib.GroupTheory.Cohomology.koszulSign_sq`, `PaperLib.GroupTheory.Cohomology.koszulSign_mul`, `PaperLib.GroupTheory.Cohomology.koszulSign_update_sub_one`: cocycle and boundary identities for the Koszul sign.
- `PaperLib.GroupTheory.Cohomology.signSlotOp_comp_self`, `PaperLib.GroupTheory.Cohomology.signSlotOp_anticomm`, `PaperLib.GroupTheory.Cohomology.compOps_comm_signSlotOp`: graded commutation and anticommutation identities for tensor-complex differentials and homotopies.

**Literature-linked results**

- *theorem, exact match* — Cocycle, boundary, anticommutation, and pure-tensor identities for Koszul-signed operators. (36 declarations; Serre 1971; Brown 1982)

**Sources**: [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


### Low-Degree Group Cohomology, Schreier Extension Classification, and Abelian Schur–Zassenhaus

`PaperLib.GroupTheory.Cohomology.SchurExtension.CrossedHomExtensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/SchurExtension/CrossedHomExtensions.lean) · 56 public theorems · 42 definitions · 1,370 lines

This module develops inhomogeneous low-degree group cohomology for a group `G` acting on an abelian group `A` (`CommGroup A` with `MulDistribMulAction G A`), relates `H¹(G, A)` and `H²(G, A)` to complement conjugacy and group extensions, establishes restriction, finite-index corestriction, cocycle averaging, and finite-group annihilation, and deduces the abelian-kernel Schur–Zassenhaus theorem under standard Lean axioms.

**Main definitions and results**

- `CrossedHom`, `principalCrossedHom`, `principalCrossedHomSubgroup`, `FirstCohomology`: inhomogeneous `1`-cocycles modulo principal crossed homomorphisms, with `CommGroup` structure, `firstCohomologyEquivH1`, `firstCohomologyAddEquivH1`, and `firstCohomologyMulEquivMonoidHomOfTrivial`.
- `crossedHomEquivSplitting`, `isConj_iff_div_mem_principal`, `firstCohomology_bijects_complementConjClasses`: bijection between `FirstCohomology G A` and `A`-conjugacy classes of splittings of `A ⋊ G`.
- `FactorSetTwoCocycle`, `SecondCohomology`, `AbelianExtension`, `AbelianExtensionClasses`, `secondCohomology_bijects_abelianExtensions`, `secondCohomology_bijects_abelianExtensions_zero_iff_splitting`: Schreier's bijection between `H²(G, A)` and equivalence classes of abelian extensions inducing the given action.
- `resFirstCohomology`, `coresFirstCohomology`, `coresFirstCohomology_comp_resFirstCohomology`, `resFactorSet`, `resSecondCohomology`, `card_pow_firstCohomology_eq_one`, `card_nsmul_secondCohomology_eq_zero`: restriction, transfer, and annihilation by `|G|` and `|A|`.
- `firstCohomology_subsingleton_of_coprime`, `secondCohomology_subsingleton_of_coprime`, `schurZassenhaus_abelianKernel_splits`: vanishing in the coprime regime and existence/conjugacy of splittings for extensions with finite abelian kernel of coprime order, plus concrete coprime and non-coprime sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Crossed homomorphisms, principal derivations, H¹(G, A) complement-conjugacy bijection, H²(G, A) Schreier extension bijection, restriction, and finite-index corestriction. (12 declarations; Brown 1982; Rotman 1995)
- *theorem, exact match* — Annihilation of H¹ and H² by |G| and |A|, coprime cohomology vanishing, and existence and A-conjugacy of complements in the abelian-kernel Schur–Zassenhaus theorem. (6 declarations; Brown 1982; Rotman 1995; Robinson 1996)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Serre's Tensor Induction for Bounded Projective Resolutions

`PaperLib.GroupTheory.Cohomology.SerreTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/SerreTensor.lean) · 1 public theorems · 19 definitions · 1,497 lines

This module proves Serre's multiplicative tensor-induction theorem for finite-index subgroups of torsion-free groups: if `E` is a torsion-free group (`IsMulTorsionFree E`), `G ≤ E` is a subgroup of finite index, `R` is a commutative ring, and `TrivMod R G` admits a bounded projective `R[G]`-resolution of length `bound`, then `TrivMod R E` admits a bounded projective `R[E]`-resolution of length `G.index * bound`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.GroupTheory.Cohomology.exists_bounded_proj_res`: Serre's tensor-induction theorem constructing a bounded projective `R[E]`-resolution of `TrivMod R E` of length `G.index * bound`.

**Literature-linked results**

- *theorem, exact match* — Serre tensor induction preserves existence of bounded projective resolutions of the trivial module up to index scaling. (1 declaration; Serre 1971; Brown 1982)

**Sources**: [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


### Wells Exact Sequence and Compatible Lifts Bridge for Group Extensions

`PaperLib.GroupTheory.Cohomology.WellsCompatibleLiftInterop.GroupExtensionWellsExactSequenceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Cohomology/WellsCompatibleLiftInterop/GroupExtensionWellsExactSequenceBridge.lean) · 83 public theorems · 29 definitions · 1,345 lines

This module constructs the general Wells derivation kernel $Z^1(G, Z(N))$ for an arbitrary group extension $1 \to N \xrightarrow{i} E \xrightarrow{p} G \to 1$ without assuming centrality of $S$ or commutativity of $N$, bridges it to compatible lifts of a quotient action $\rho : A \to* \mathrm{Aut}(G)$, specializes to central extensions and character twists, establishes torsor structure on fibers and conjugation equivariance, proves functoriality under equivalences of extensions and splitting for trivial-action semidirect and direct products, and provides concrete central and non-central witnesses.

**Main declarations**

- `GroupTheory.PermWreathWellsInterop.centerConjAct`: canonical outer conjugation action of $G$ on the center $Z(N) = \mathrm{Subgroup.center}\, N$.
- `GroupTheory.PermWreathWellsInterop.extensionDerivationSubgroup`: the subgroup $Z^1(G, Z(N))$ of $1$-cocycles for `centerConjAct`.
- `GroupTheory.PermWreathWellsInterop.derivationTwist`: homomorphism sending a $1$-cocycle to an automorphism of $E$ fixing $N$ and inducing the identity on $G$.
- `GroupTheory.PermWreathWellsInterop.wellsDerivationToCompatibleLifts`, `GroupTheory.PermWreathWellsInterop.wellsKernelEquiv`, `GroupTheory.PermWreathWellsInterop.wellsExactSequence_derivation_kernel`, `GroupTheory.PermWreathWellsInterop.wellsCompatibleLiftsExtension`: exactness of $1 \to Z^1(G, Z(N)) \to \mathrm{compatibleLifts}(S, \rho) \to A$.
- `GroupTheory.PermWreathWellsInterop.centralExtensionDerivationEquivHom`, `GroupTheory.PermWreathWellsInterop.centralExtension_compatibleLifts_kernel`: central extension bridge to `GroupExtension.compatibleLiftsCharacterTwist` and `GroupExtension.compatibleLiftsKernelEquiv`.
- `GroupTheory.PermWreathWellsInterop.derivationTwist_torsor_on_compatibleLifts`, `GroupTheory.PermWreathWellsInterop.characterTwist_torsor_on_compatibleLifts`, `GroupTheory.PermWreathWellsInterop.compatibleLiftsFiberEquivDerivation`, `GroupTheory.PermWreathWellsInterop.compatibleLiftsFiberEquivHom`, `GroupTheory.PermWreathWellsInterop.derivationTwist_conj_compatibleLifts`: torsor structure on fibers and conjugation equivariance.
- `GroupTheory.PermWreathWellsInterop.compatibleLiftsEquivOfExtensionEquiv`, `GroupTheory.PermWreathWellsInterop.prodCompatibleLiftsSplitting`, `GroupTheory.PermWreathWellsInterop.semidirectOneCompatibleLiftsSection`, `GroupTheory.PermWreathWellsInterop.semidirectOne_compatibleLifts_split`: equivalence functoriality and splittings for direct and trivial-action semidirect products.

**Literature-linked results**

- *theorem, exact match* — Outer conjugation action on Z(N), derivation kernel Z¹(G, Z(N)), Wells derivation-twist automorphisms, and compatible-lift exact-sequence structures. (8 declarations; Wells 1971; Robinson 1981)
- *theorem, exact match* — Exactness and central specialization of the Wells kernel on compatible automorphism lifts, together with an explicit non-homomorphism derivation witness on D₈. (4 declarations; Wells 1971; Robinson 1981)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Wells 1971](https://doi.org/10.1090/s0002-9947-1971-0272898-8), *Automorphisms of Group Extensions*; [Robinson 1981](https://doi.org/10.1016/0021-8693(81)90296-9), *Automorphisms of group extensions and differentials in the Lyndon-Hochschild-Serre spectral sequence*


