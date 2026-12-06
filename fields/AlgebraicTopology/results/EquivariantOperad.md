# Equivariant Operad

Area `PaperLib.AlgebraicTopology.EquivariantOperad` of DeepMind's PaperLib: 7 modules, 254 public theorems, 112 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 53 | Topological $G$-Operads, $N_\infty$-Operads, and the Homotopy Category of $N_\infty$-Operads |
| `FreeTransferOperad` | 18 | Combinatorial Free Transfer-Order $N_\infty$-Operads |
| `FullFaithful` | 9 | Full Faithfulness of the Homotopy Transfer-Order Functor |
| `HomotopyEquivalence` | 24 | Equivalence Between the Homotopy Category of $N_\infty$-Operads and Subgroup Transfer Orders |
| `LinearIsometries` | 62 | Equivariant Linear Isometries Operads |
| `StepFunction` | 25 | Step-Function Topological Envelopes of Discrete $G$-Operads |
| `TransferOrder` | 63 | Equivariant Subgroup Transfer Orders and the Transfer Functor from $N_\infty$-Operads |

### Topological $G$-Operads, $N_\infty$-Operads, and the Homotopy Category of $N_\infty$-Operads

`PaperLib.AlgebraicTopology.EquivariantOperad.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/Defs.lean) · 53 public theorems · 27 definitions · 819 lines

This module develops coordinate-free topological symmetric $G$-operads `TopGOperad G` for an arbitrary group `G`, their category of continuous $G$-equivariant operad morphisms, induced left $(G \times \Sigma_I)$-actions on each $I$-ary operation space, the category `NInftyOperad G` of $N_\infty$-operads, levelwise $\Gamma$-fixed-point weak equivalences `weakEquivalences G` satisfying multiplicativity and the two-out-of-three property, the localized homotopy category `HoNInftyOperad G`, and Hadamard binary products in both `TopGOperad G` and `NInftyOperad G`.

**Main declarations**

- `CategoryTheory.TopGOperad`, `CategoryTheory.TopGOperad.instMulActionProdPermOp`, `CategoryTheory.TopGOperad.instContinuousConstSMulProdPermOp`: coordinate-free topological symmetric $G$-operads and continuous left $(G \times \Sigma_I)$-actions `(g, σ) • θ := g • O.reindex σ⁻¹ θ`.
- `CategoryTheory.TopGOperad.Hom`, `CategoryTheory.TopGOperad.instCategory`, `CategoryTheory.TopGOperad.isoMk`, `CategoryTheory.TopGOperad.forgetToTopOperad`: continuous $G$-equivariant operad morphisms, category structure, isomorphism constructor, and faithful forgetful functor to `TopOperad`.
- `CategoryTheory.TopGOperad.hadamard`, `CategoryTheory.TopGOperad.hadamardFst`, `CategoryTheory.TopGOperad.hadamardSnd`, `CategoryTheory.TopGOperad.hadamardLift`, `CategoryTheory.TopGOperad.hadamardDiag`, `CategoryTheory.TopGOperad.hadamardIsLimit`: Hadamard binary products and diagonal morphisms in `TopGOperad G`.
- `CategoryTheory.NInftyOperad`, `CategoryTheory.NInftyOperad.instCategory`, `CategoryTheory.NInftyOperad.fixedPointsMap`, `CategoryTheory.NInftyOperad.IsWeakEquivalence`, `CategoryTheory.NInftyOperad.weakEquivalences`, `CategoryTheory.HoNInftyOperad`, `CategoryTheory.hoFunctor`: $N_\infty$-operads, $\Gamma$-fixed-point weak equivalences with `IsMultiplicative`, `HasTwoOutOfThreeProperty`, `RespectsIso`, and `IsStableUnderRetracts`, and the homotopy category localization `HoNInftyOperad G`.
- `CategoryTheory.NInftyOperad.hadamard`, `CategoryTheory.NInftyOperad.hadamardFst`, `CategoryTheory.NInftyOperad.hadamardSnd`, `CategoryTheory.NInftyOperad.hadamardLift`, `CategoryTheory.NInftyOperad.hadamardDiag`, `CategoryTheory.NInftyOperad.isWeakEquivalence_hadamardDiag`, `CategoryTheory.NInftyOperad.isWeakEquivalence_hadamardFst`, `CategoryTheory.NInftyOperad.isWeakEquivalence_hadamardSnd`: Hadamard products in `NInftyOperad G`, weak equivalence of the diagonal `hadamardDiag O`, and weak equivalence of the projections `hadamardFst` and `hadamardSnd` for subsingleton `G`.

**Literature-linked results**

- *theorem, exact match* — 2-out-of-3 property of levelwise fixed-point weak equivalences of N_∞-operads, localization to Ho(NInftyOperad G), and closure of N_∞-operads under Hadamard products with weak-equivalence projections when O ≤ O'. (4 declarations; Bonventre & Pereira 2021; Gutiérrez & White 2018; Rubin 2021)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Bonventre & Pereira 2021](https://doi.org/10.1016/j.aim.2020.107502), *Genuine equivariant operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*


### Combinatorial Free Transfer-Order $N_\infty$-Operads

`PaperLib.AlgebraicTopology.EquivariantOperad.FreeTransferOperad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/FreeTransferOperad.lean) · 18 public theorems · 20 definitions · 1,159 lines

This module constructs Rubin's combinatorial free $N_\infty$-operad model realizing every conjugation-closed $G$-subgroup transfer order `R : SubgroupTransferOrder G` for a finite group `G : Type u` (`NInftyOperad.ofTransferOrder R`), establishing essential surjectivity of `hoNInftyToTransferOrder G : HoNInftyOperad G ⥤ SubgroupTransferOrder G`.

**Main declarations**

- `CategoryTheory.Operad.SyntaxTreeIso`, `CategoryTheory.Operad.SyntaxTreeIso.leafEquiv`, `CategoryTheory.Operad.treeIsoCon`, `CategoryTheory.Operad.corollaPermCon_le_treeIsoCon`, `CategoryTheory.isFreeSymmetric_discrete_freeOperad`: vertex-permutation classification of equality in `freeOperad S` and preservation of $\Sigma$-freeness.
- `CategoryTheory.NInftyOperad.transferSpecies`, `CategoryTheory.NInftyOperad.discreteFreeTransferOperad`, `CategoryTheory.NInftyOperad.ofTransferOrder`: combinatorial transfer species, discrete free $G$-operad, and step-function $N_\infty$-operad realizing `R`.
- `CategoryTheory.NInftyOperad.toSubgroupTransferOrder_ofTransferOrder_rel`, `CategoryTheory.NInftyOperad.toSubgroupTransferOrder_ofTransferOrder`, `CategoryTheory.essSurj_hoNInftyToTransferOrder`: exact transfer-order computation and essential surjectivity of `hoNInftyToTransferOrder G` for `[Finite G]`.

**Literature-linked results**

- *theorem, exact match* — Rubin's realization theorem: every subgroup transfer system T on a finite (or arbitrary) group G is the associated transfer system of a combinatorial N_∞-operad, proving essential surjectivity of Ho(NInftyOperad G) → SubgroupTransferOrder G. (4 declarations; Rubin 2021; Gutiérrez & White 2018; Bonventre & Pereira 2021)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Bonventre & Pereira 2021](https://doi.org/10.1016/j.aim.2020.107502), *Genuine equivariant operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*


### Full Faithfulness of the Homotopy Transfer-Order Functor

`PaperLib.AlgebraicTopology.EquivariantOperad.FullFaithful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/FullFaithful.lean) · 9 public theorems · 5 definitions · 602 lines

This module proves unconditionally under standard Lean axioms that for every group `G : Type u` (without any finiteness assumption on `G`), the homotopy-category functor `hoNInftyToTransferOrder G : HoNInftyOperad G ⥤ SubgroupTransferOrder G` is **full** and **faithful** (Blumberg–Hill 2015, Theorem 4.19).

**Main declarations**

- `CategoryTheory.NInftyOperad.isWeakEquivalence_hadamardFst_of_le`: whenever `O₁.toSubgroupTransferOrder ≤ O₂.toSubgroupTransferOrder`, the first Hadamard projection `hadamardFst O₁ O₂ : O₁.hadamard O₂ ⟶ O₁` is a weak equivalence of $N_\infty$-operads.
- `CategoryTheory.NInftyOperad.hoFunctor_map_eq`: any two parallel morphisms `f₁, f₂ : O₁ ⟶ O₂` in `NInftyOperad G` have equal images `(hoFunctor G).map f₁ = (hoFunctor G).map f₂` in `HoNInftyOperad G`.
- `CategoryTheory.hoNInftyCanonicalHom`: canonical morphism `(hoFunctor G).obj O₁ ⟶ (hoFunctor G).obj O₂` whenever `O₁.toSubgroupTransferOrder ≤ O₂.toSubgroupTransferOrder`.
- `CategoryTheory.faithful_hoNInftyToTransferOrder`, `CategoryTheory.full_hoNInftyToTransferOrder`: `Faithful` and `Full` theorems for `hoNInftyToTransferOrder G : HoNInftyOperad G ⥤ SubgroupTransferOrder G`.

**Literature-linked results**

- *theorem, exact match* — Fullness and faithfulness of the transfer-system functor Ho(NInftyOperad G) ⥤ SubgroupTransferOrder G: Ho(NInftyOperad G) is a thin (posetal) category with a morphism γ(O_1) → γ(O_2) iff T(O_1) ≤ T(O_2). (4 declarations; Rubin 2021; Gutiérrez & White 2018; Bonventre & Pereira 2021)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Bonventre & Pereira 2021](https://doi.org/10.1016/j.aim.2020.107502), *Genuine equivariant operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*


### Equivalence Between the Homotopy Category of $N_\infty$-Operads and Subgroup Transfer Orders

`PaperLib.AlgebraicTopology.EquivariantOperad.HomotopyEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/HomotopyEquivalence.lean) · 24 public theorems · 3 definitions · 524 lines

This module establishes unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) the Blumberg–Hill–Gutiérrez–White–Bonventre–Pereira–Rubin equivalence `HoNInftyOperad G ≌ SubgroupTransferOrder G` for every finite group `G`, together with:

1. **Axiom-independence witnesses** via `TopGOperad.ofTrivialAction`: `TopOperad.comm` satisfies `empty_or_contractible_fixedPoints` and `nonempty_fixedPoints_group` while failing `IsFreeSymmetric`; `TopOperad.idOperad` satisfies `IsFreeSymmetric` and `empty_or_contractible_fixedPoints` while failing `nonempty_fixedPoints_group` in arity `0` (`PEmpty`); and `TopOperad.discrete Operad.assoc` satisfies `IsFreeSymmetric` and `nonempty_fixedPoints_group` while failing `empty_or_contractible_fixedPoints` in arity `2` (`Fin 2`).
2. **Subsingleton base case**: for any subsingleton group `G`, the canonical functor `hoNInftyToTransferOrder G : HoNInftyOperad G ⥤ SubgroupTransferOrder G` is unconditionally an equivalence of categories, proved via Hadamard products and weak equivalences of Hadamard projections.
3. **Nontriviality and `[Finite G]` sharpness**: for `G = Multiplicative (ZMod 2)`, `SubgroupTransferOrder G` is nontrivial (`⊥ ≠ ⊤`), `trivialLinearIsometries G` and `linearIsometries G` have distinct transfer orders and are non-isomorphic in `HoNInftyOperad G`, and for the infinite group `Multiplicative ℤ` the functor `hoNInftyToTransferOrder` fails to be essentially surjective (and hence fails to be an equivalence).

**Main declarations**

- `CategoryTheory.TopGOperad.ofTrivialAction`: equips any topological symmetric operad `O : TopOperad.{u}` with the trivial continuous `G`-action.
- `CategoryTheory.NInftyOperad.not_isFreeSymmetric_ofTrivialAction_comm`, `CategoryTheory.NInftyOperad.not_nonempty_fixedPoints_group_ofTrivialAction_idOperad`, `CategoryTheory.NInftyOperad.not_empty_or_contractible_ofTrivialAction_discrete_assoc`: axiomatic independence witnesses under standard Lean axioms showing none of the three $N_\infty$-operad axioms is implied by the other two.
- `CategoryTheory.hoNInftyToTransferOrder_isEquivalence_of_subsingleton`: unconditional proof in standard Lean axioms that `hoNInftyToTransferOrder G` is an equivalence when `[Subsingleton G]`.
- `CategoryTheory.nontrivial_subgroupTransferOrder_zmod_two`, `CategoryTheory.hoNInftyToTransferOrder_obj_trivial_ne_linear`, `CategoryTheory.not_nonempty_iso_hoFunctor_trivial_linearIsometries`, `CategoryTheory.not_isEquivalence_hoNInftyToTransferOrder_int`: concrete nontriviality of `HoNInftyOperad (Multiplicative (ZMod 2))` and sharpness of `[Finite G]`.
- `CategoryTheory.hoNInftyToTransferOrder_isEquivalence`, together with its direct consequences `CategoryTheory.nonempty_equivalence_hoNInftyOperad_subgroupTransferOrder`, `CategoryTheory.hoNInftyOperad_essentiallySurjective`, `CategoryTheory.hoNInftyOperad_nonempty_hom_iff`, `CategoryTheory.hoNInftyOperad_hom_subsingleton`, and `CategoryTheory.hoNInftyOperad_nonempty_iso_iff`: unconditional canonical equivalence `HoNInftyOperad G ≌ SubgroupTransferOrder G` for every finite group `G` under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Equivalence of categories Ho(NInftyOperad G) ≌ SubgroupTransferOrder G classifying N_∞-operads up to weak equivalence by transfer systems for finite groups G, together with failure of equivalence for infinite groups such as G = ℤ. (4 declarations; Rubin 2021; Gutiérrez & White 2018; Bonventre & Pereira 2021; Balchin, Barnes & Roitzheim 2021)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Bonventre & Pereira 2021](https://doi.org/10.1016/j.aim.2020.107502), *Genuine equivariant operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*


### Equivariant Linear Isometries Operads

`PaperLib.AlgebraicTopology.EquivariantOperad.LinearIsometries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/LinearIsometries.lean) · 62 public theorems · 29 definitions · 1,494 lines

This module constructs the finite-support linear isometries topological symmetric operad `LinearIsometriesOperad.topOperad α` on the pre-Hilbert space `H := (ℕ × α) →₀ ℝ` equipped with the genuine `Finset`-inner-product metric `dist u v := Real.sqrt (innerSum (u - v) (u - v))` (verified via Cauchy–Schwarz on `Finset`), its equivariant enrichment `LinearIsometriesOperad.topGOperad G α` for any `G`-action on `α`, explicit `ℕ`-coordinate shift homotopies `shiftRightHomotopy` (`U_t : id ≃ shiftRight`) and `oddShiftHomotopy` (`V_t : id ≃ oddShift`), which are eventually constant at both `t = 0` and `t = 1` on finitely supported vectors and commute with `G` and `Γ`, the trigonometric contraction `cos(πt/2) (oddShift ∘ f) + sin(πt/2) (evenShift ∘ f₀)` establishing contractibility of every nonempty `Γ`-fixed-point space `(Op α I)^Γ`, and the two canonical `N_∞`-operads:

- `CategoryTheory.NInftyOperad.linearIsometries G` (`α = G` with left translation), a complete `N_∞`-operad whose nonempty fixed-point spaces are precisely all graph subgroups `Γ ∩ ({1} × Σ_I) = {1}` (constructed via an explicit `H`-equivariant embedding `I × ℕ × G ↪ ℕ × G`);
- `CategoryTheory.NInftyOperad.trivialLinearIsometries G` (`α = PUnit.{u + 1}` with trivial `G`-action), a minimal `E_∞` `N_∞`-operad whose nonempty fixed-point spaces are precisely the subgroups `Γ ≤ G × {1}`.

**Main declarations**

- `CategoryTheory.LinearIsometriesOperad.innerSum`, `CategoryTheory.LinearIsometriesOperad.finsuppMetricSpace`, `CategoryTheory.LinearIsometriesOperad.instMetricSpaceNatProdFinsuppReal`: finite-support inner product, Cauchy–Schwarz inequality, and genuine `MetricSpace` on `(ℕ × α) →₀ ℝ`.
- `CategoryTheory.LinearIsometriesOperad.Op`, `CategoryTheory.LinearIsometriesOperad.topOperad`, `CategoryTheory.LinearIsometriesOperad.isFreeSymmetric_topOperad`, `CategoryTheory.LinearIsometriesOperad.topGOperad`: the linear isometries topological symmetric and `G`-equivariant operads, jointly continuous composition, and `Σ`-freeness for `[Nonempty α]`.
- `CategoryTheory.LinearIsometriesOperad.shiftRightHomotopy`, `CategoryTheory.LinearIsometriesOperad.oddShiftHomotopy`, `CategoryTheory.LinearIsometriesOperad.contractibleSpace_fixedPoints_of_nonempty`, `CategoryTheory.LinearIsometriesOperad.instContractibleSpaceOp`: `ℕ`-shift homotopies and contractibility of `Op α I` and of every nonempty fixed-point space `(Op α I)^Γ`.
- `CategoryTheory.NInftyOperad.linearIsometries`, `CategoryTheory.NInftyOperad.trivialLinearIsometries`, `CategoryTheory.NInftyOperad.nonempty_fixedPoints_linearIsometries_iff`, `CategoryTheory.NInftyOperad.nonempty_fixedPoints_trivialLinearIsometries_iff`, `CategoryTheory.NInftyOperad.not_isWeakEquivalence_trivial_to_linearIsometries`: the complete and trivial linear isometries `N_∞`-operads with their exact transfer-subgroup characterizations and separation witness.

**Literature-linked results**

- *theorem, exact match* — Contractibility of nonempty Γ-fixed-point spaces of L(U) making L(U) an N_∞-operad, completeness of L(U_G) on the regular G-universe for finite groups, triviality of L(ℝ^∞) with trivial G-action, and non-equivalence of naive and genuine E_∞ G-operads for nontrivial finite groups. (4 declarations; Rubin 2020; May, Cole, Comezana et al. 1996; Gutiérrez & White 2018)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Rubin 2020](https://doi.org/10.1017/s001708952000021x), *Detecting Steiner and linear isometries operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*


### Step-Function Topological Envelopes of Discrete $G$-Operads

`PaperLib.AlgebraicTopology.EquivariantOperad.StepFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/StepFunction.lean) · 25 public theorems · 12 definitions · 702 lines

This module constructs the space `StepFun S` of right-continuous (half-open interval) step functions `[0, 1) → S` with finitely many breakpoints on any type `S : Type u`, equips `StepFun S` with the $L^1$ disagreement-measure metric `dist f g := volume.real {t ∈ [0, 1) | f t ≠ g t}`, proves continuity of postcomposition `StepFun.map`, finite tupling `StepFun.ofPi`, and pairing `StepFun.ofPair`, and establishes `ContractibleSpace (StepFun Y)` whenever `Nonempty Y` via the interval-truncation homotopy `H(r, f)(t) = if t < r then y₀ else f(t)`.

**Main declarations**

- `CategoryTheory.StepFun`, `CategoryTheory.StepFun.instMetricSpace`, `CategoryTheory.StepFun.map`, `CategoryTheory.StepFun.ofPair`, `CategoryTheory.StepFun.ofPi`, `CategoryTheory.StepFun.contractibleSpace`: step functions on `[0, 1)`, $L^1$ metric space structure, functorial operations, and contractibility when nonempty.
- `CategoryTheory.TopGOperad.ofDiscreteOperad`, `CategoryTheory.TopGOperad.stepFun`, `CategoryTheory.TopGOperad.stepFunFixedPointsHomeomorph`, `CategoryTheory.TopGOperad.nonempty_fixedPoints_stepFun_iff`: discrete $G$-operad constructor, step-function topological $G$-operad envelope, and homeomorphic $\Gamma$-fixed-point reduction.
- `CategoryTheory.NInftyOperad.ofStepFun`, `CategoryTheory.NInftyOperad.nonempty_fixedPoints_ofStepFun_iff`: $N_\infty$-operad realization preserving nonempty $\Gamma$-fixed points.

**Literature-linked results**

- *theorem, close match* — Contractibility of StepFun(A) for nonempty A and preservation of fixed-point nonemptiness under the Hadamard product O × StepFun(G × Σ_n), realizing any Σ-free G-operad's admissible sets as an N_∞-operad. (3 declarations; Rubin 2021; Gutiérrez & White 2018)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*


### Equivariant Subgroup Transfer Orders and the Transfer Functor from $N_\infty$-Operads

`PaperLib.AlgebraicTopology.EquivariantOperad.TransferOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EquivariantOperad/TransferOrder.lean) · 63 public theorems · 16 definitions · 1,318 lines

This module defines $G$-equivariant subgroup transfer orders `CategoryTheory.SubgroupTransferOrder G` (transfer orders on the subgroup lattice `Subgroup G` closed under `G`-conjugation), constructs their bounded complete lattice structure and their order isomorphism with `Order.TransferOrder (Subgroup G)` when `G` is commutative (or Dedekind), constructs coset-graph subgroups `cosetGraphSubgroup K H` and their finite-index realizations `cosetGraphSubgroupEquiv`, proves that `NInftyOperad.toSubgroupTransferOrder` defines a $G$-transfer order functor `toSubgroupTransferOrderFunctor G : NInftyOperad G ⥤ SubgroupTransferOrder G` inverting weak equivalences and lifting to `hoNInftyToTransferOrder G : HoNInftyOperad G ⥤ SubgroupTransferOrder G`, and computes `toSubgroupTransferOrder` on `linearIsometries G`, `trivialLinearIsometries G`, and subsingleton groups.

**Main declarations**

- `CategoryTheory.SubgroupTransferOrder`: $G$-transfer orders on `Subgroup G` with complete API (`rel`, `mkOfInf`, `ext_rel`, `le_of_rel`, `rel_refl`, `rel_trans`, `inf_closed`, `conj_closed`).
- `CategoryTheory.SubgroupTransferOrder.instPartialOrder`, `CategoryTheory.SubgroupTransferOrder.instCompleteLattice`: partial order, bounded order (`⊥` = equality, `⊤` = `≤`), and complete lattice structure on `SubgroupTransferOrder G`.
- `CategoryTheory.SubgroupTransferOrder.dedekindOrderIso`, `CategoryTheory.SubgroupTransferOrder.commGroupOrderIso`, `CategoryTheory.SubgroupTransferOrder.instUniqueOfSubsingleton`: identifications with `Order.TransferOrder (Subgroup G)` for Dedekind and commutative groups, and uniqueness for subsingleton groups.
- `CategoryTheory.cosetGraphSubgroup`, `CategoryTheory.cosetGraphSubgroupEquiv`, `CategoryTheory.nonempty_fixedPoints_cosetGraph_iff_fin`: coset-graph subgroups for `H ⧸ K.subgroupOf H` and finite-index equivalence via `O.toTopGOperad.reindexHomeomorph`.
- `CategoryTheory.NInftyOperad.toSubgroupTransferOrder`, `CategoryTheory.toSubgroupTransferOrderFunctor`, `CategoryTheory.isInvertedBy_toSubgroupTransferOrderFunctor`, `CategoryTheory.hoNInftyToTransferOrder`: the transfer order of an $N_\infty$-operad, functoriality, invariance under weak equivalences, and factorization through `HoNInftyOperad G`.
- `CategoryTheory.NInftyOperad.toSubgroupTransferOrder_linearIsometries_rel`, `CategoryTheory.NInftyOperad.toSubgroupTransferOrder_linearIsometries`, `CategoryTheory.NInftyOperad.toSubgroupTransferOrder_trivialLinearIsometries`: exact evaluations on the complete and trivial linear isometries operads.

**Literature-linked results**

- *theorem, exact match* — Invariance of the associated transfer system T(O) under weak equivalences of N_∞-operads, descent to Ho(NInftyOperad G) ⥤ SubgroupTransferOrder G, and computation T(L(U_G)) = ⊤ (for finite G) versus T(L(ℝ^∞)) = ⊥. (4 declarations; Rubin 2021; Bonventre & Pereira 2021; Gutiérrez & White 2018; Rubin 2020)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Bonventre & Pereira 2021](https://doi.org/10.1016/j.aim.2020.107502), *Genuine equivariant operads*; [Gutiérrez & White 2018](https://doi.org/10.2140/agt.2018.18.2919), *Encoding equivariant commutativity via operads*; [Rubin 2020](https://doi.org/10.1017/s001708952000021x), *Detecting Steiner and linear isometries operads*


