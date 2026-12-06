# Vector Bundle

Area `PaperLib.Topology.VectorBundle` of DeepMind's PaperLib: 12 modules, 580 public theorems, 225 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedBundle` | 47 | Point-Indexed Associated Finite-Rank Vector Bundles, Equivariant Pullbacks, and Real Restriction |
| `ComplexDensity` | 26 | Complex $s$-Densities and Half-Densities on Real Vector Spaces |
| `Eigenbundle` | 76 | Linear Involution Trace Formulas and Locally Constant Eigenbundles |
| `EquatorialClutching` | 22 | Equatorial Clutching on Spheres and the Quaternionic Hopf Bundle |
| `Equivariant` | 86 | Equivariant Fiber Families and Equivariant Topological Bundle Actions |
| `EulerThom` | 25 | Odd-Rank Euler Torsion, Relative Thom–Euler Restrictions, and Even-Sphere Euler Numbers |
| `IdempotentEnd` | 58 | Idempotent Bundle Endomorphisms and Whitney Sum Splittings |
| `InvolutionSubbundle` | 39 | Topological Eigenbundles of Continuous Banach-Space Involutions |
| `ParsevalFrame` | 59 | Parseval Frame Fields, Classifying Maps, Shortening, and Existence |
| `SectionModule` | 74 | Continuous Global Section Modules and the Serre–Swan Projectivity Theorem |
| `SphereEuler` | 5 | Cross-Model-Fiber Euler Class Invariance and Sphere Tangent Euler Number |
| `SpinMetricReduction` | 63 | Oriented Frame Double Cover, Polar Reduction, and Topological-Metric Spin Equivalence |

### Point-Indexed Associated Finite-Rank Vector Bundles, Equivariant Pullbacks, and Real Restriction

`PaperLib.Topology.VectorBundle.AssociatedBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/AssociatedBundle.lean) · 47 public theorems · 36 definitions · 1,113 lines

This module bridges quotient-covering associated vector bundles (`IsQuotientCoveringMap`) to the symmetric monoidal preadditive category `TauCeti.FiniteRankBundleCore 𝕜 B` of point-indexed finite-rank vector-bundle cores, and develops the categorical, equivariant, and real-restriction constructions needed across algebraic topology and configuration-space bundle theory:

1. **Point-indexed associated finite-rank bundles (`IsQuotientCoveringMap`)**:
- `IsQuotientCoveringMap.associatedFiniteRankBundle`: presents $E \times_G \mathbb{K}^n \to B$ as an object of `TauCeti.FiniteRankBundleCore 𝕜 B` of rank $n$, whose chart at $b \in B$ is indexed by `Function.surjInv hp.surjective b`, together with the total-space homeomorphism `IsQuotientCoveringMap.associatedFiniteRankBundleHomeomorph`.
- Functoriality under $G$-intertwining operators (`associatedFiniteRankBundleMap`, `associatedFiniteRankBundleIso`), trivial-representation isomorphism `associatedFiniteRankBundleOneIso`, block-diagonal direct-sum representation `Bundle.repDirectSum` and Whitney-sum isomorphism `associatedFiniteRankBundleWhitneyIso`, Kronecker representation `Bundle.repTensor` and tensor isomorphism `associatedFiniteRankBundleTensorIso`, and character line bundles `characterFiniteRankBundle`.
2. **Equivariant covering pullback** (`IsQuotientCoveringMap.associatedFiniteRankBundlePullbackIso`):
- Given quotient coverings $p_1 : E_1 \to B_1$ (group $G_1$) and $p_2 : E_2 \to B_2$ (group $G_2$), a group homomorphism $\varphi : G_1 \to G_2$, and continuous maps $f_E : E_1 \to E_2$, $f_B : B_1 \to B_2$ with $p_2 \circ f_E = f_B \circ p_1$ and $f_E(g \cdot y) = \varphi(g) \cdot f_E(y)$, constructs the natural bundle isomorphism $f_B^*(E_2 \times_{G_2} \mathbb{K}^n) \cong E_1 \times_{G_1} \varphi^*\mathbb{K}^n$.
3. **Real projective tautological line bundle** (`TauCeti.RealProjectiveSpace.tautologicalLineCore`):
- Defines $\gamma_n^1$ on $\mathbb{R}\mathrm{P}^n$ via `isQuotientCoveringMap_mk n` and the sign character $\mathbb{Z}^\times \to \mathbb{R}^\times$, constructs the equatorial inclusions `RealProjectiveSpace.inclLe` ($m \le n$), proves the pullback isomorphism `tautologicalLineCorePullbackInclLeIso` ($\mathrm{incl}_{m,n}^* \gamma_n^1 \cong \gamma_m^1$), and proves tensor-square triviality $\gamma_n^1 \otimes \gamma_n^1 \cong \underline{\mathbb{R}}$.
4. **Iterated & external sums/tensors, bundle inverses, and real restriction**:
- `FiniteRankBundleCore.iteratedWhitneySum`, `externalWhitneySum`, `externalTensor`, `AdmitsInverseOfRank`, and real restriction `restrictReal : FiniteRankBundleCore ℂ B → FiniteRankBundleCore ℝ B` (doubling rank from $n$ to $n + n$), together with complexification `Bundle.complexifyRep` and the splitting isomorphism `(hp.associatedFiniteRankBundle (Bundle.complexifyRep ρ)).restrictReal ≅ whitneySum (hp.associatedFiniteRankBundle ρ) (hp.associatedFiniteRankBundle ρ)`.

**Main declarations**

- `IsQuotientCoveringMap.associatedFiniteRankBundle`
- `IsQuotientCoveringMap.associatedFiniteRankBundleHomeomorph`
- `IsQuotientCoveringMap.associatedFiniteRankBundleMap`
- `IsQuotientCoveringMap.associatedFiniteRankBundleIso`
- `IsQuotientCoveringMap.associatedFiniteRankBundleOneIso`
- `Bundle.repDirectSum`, `IsQuotientCoveringMap.associatedFiniteRankBundleWhitneyIso`
- `Bundle.repTensor`, `IsQuotientCoveringMap.associatedFiniteRankBundleTensorIso`
- `Bundle.characterRep`, `IsQuotientCoveringMap.characterFiniteRankBundle`
- `IsQuotientCoveringMap.associatedFiniteRankBundlePullbackIso`
- `TauCeti.RealProjectiveSpace.tautologicalLineCore`
- `TauCeti.RealProjectiveSpace.inclLe`
- `TauCeti.RealProjectiveSpace.tautologicalLineCorePullbackInclLeIso`
- `TauCeti.RealProjectiveSpace.tautologicalLineCoreTensorSelfIso`
- `TauCeti.FiniteRankBundleCore.iteratedWhitneySum`
- `TauCeti.FiniteRankBundleCore.externalWhitneySum`
- `TauCeti.FiniteRankBundleCore.externalTensor`
- `TauCeti.FiniteRankBundleCore.AdmitsInverseOfRank`
- `TauCeti.FiniteRankBundleCore.restrictReal`
- `Bundle.complexifyRep`
- `IsQuotientCoveringMap.associatedFiniteRankBundleComplexifyRestrictRealIso`

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Complex $s$-Densities and Half-Densities on Real Vector Spaces

`PaperLib.Topology.VectorBundle.ComplexDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/ComplexDensity.lean) · 26 public theorems · 21 definitions · 653 lines

This module develops the linear-algebraic theory of complex $s$-densities $\Omega^s(V)$ ($s \in \mathbb{C}$, including half-densities at $s = 1/2$ and complex $1$-densities at $s = 1$) on $m$-tuples of a real vector space $V$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Carrier and algebraic operations**: functions $\varphi : (\mathrm{Fin}\, m \to V) \to \mathbb{C}$ vanishing on $\mathbb{R}$-linearly dependent $m$-tuples and transforming under every real-linear automorphism $e : V \simeq_{\mathbb{R}} V$ by $\varphi(e \circ v) = |\det e|^s \, \varphi(v)$, equipped with pointwise addition, scalar multiplication, multiplication, conjugation, modulus, positivity, and embedding from `TauCeti.Density V m`.
2. **Basis trivialization and dimension**: evaluation at any basis $b$ of $V$ identifies `Bundle.ComplexDensity V m s` $\mathbb{C}$-linearly with $\mathbb{C}$, so $\dim_{\mathbb{C}} \Omega^s_m(V) = 1$.
3. **Basis-independent canonical isomorphisms**: canonical trivialization at $s = 0$, tensor product multiplication isomorphism $\Omega^s(V) \otimes_{\mathbb{C}} \Omega^t(V) \simeq \Omega^{s+t}(V)$, dual-order pairing $\Omega^{-s}(V) \simeq \Omega^s(V)^*$, dual-space identification $\Omega^s(V^*) \simeq \Omega^{-s}(V)$, and direct-sum multiplicativity.

**Main definitions**

- `Bundle.ComplexDensity`, `Bundle.ComplexDensity.HalfDensity`: complex $s$-densities and half-densities on `m`-tuples of a real vector space `V`.
- `Bundle.ComplexDensity.mul`, `Bundle.ComplexDensity.mulBilin`, `Bundle.ComplexDensity.conj`, `Bundle.ComplexDensity.normDensity`, `Bundle.ComplexDensity.IsPositive`, `Bundle.ComplexDensity.ofRealDensity`: algebraic, involutive, positivity, and real-density embedding operations.
- `Module.Basis.complexDensity`, `Module.Basis.complexDensityEquiv`: basis construction and $\mathbb{C}$-linear trivialization of `Bundle.ComplexDensity V m s`.
- `Bundle.ComplexDensity.zeroOrderEquiv`, `Bundle.ComplexDensity.mulTensorHom`, `Bundle.ComplexDensity.mulTensorEquiv`, `Bundle.ComplexDensity.negOrderDualEquiv`, `Bundle.ComplexDensity.dualSpaceEquiv`, `Bundle.ComplexDensity.prodEquiv`: canonical basis-independent and direct-sum linear isomorphisms.

**Main results**

- `Bundle.ComplexDensity.apply_eq_zero_of_not_linearIndependent`, `Bundle.ComplexDensity.comp_equiv_apply`, `Bundle.ComplexDensity.isPositive_normDensity`: vanishing on dependent tuples, $\mathrm{GL}(V)$-equivariance, and positivity of the modulus.
- `Module.Basis.complexDensity_ext`, `Module.Basis.finrank_complexDensity`: determination by a single basis and $\mathbb{C}$-dimension $1$.
- `Bundle.ComplexDensity.zero_order_apply_basis_eq`, `Bundle.ComplexDensity.zeroOrderEquiv_apply_basis`: basis independence of the order-$0$ evaluation isomorphism.

**Sources**: [Guillemin & Sternberg 1977](https://doi.org/10.1090/surv/014), *Geometric Asymptotics*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Linear Involution Trace Formulas and Locally Constant Eigenbundles

`PaperLib.Topology.VectorBundle.Eigenbundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/Eigenbundle.lean) · 76 public theorems · 4 definitions · 840 lines

Whenever `2` is invertible in a commutative ring `R`, a linear involution `τ : Module.End R M` (`τ ^ 2 = 1`) splits `M` into `τ.eigenspace 1` and `τ.eigenspace (-1)` via `Module.End.evenProj τ` and `Module.End.oddProj τ`. This module establishes rank additivity and trace-difference formulas for linear involutions (together with a sharpness witness on `ℚ × ℚ` for linear-independence rank without rank-nullity), local constancy equivalence and characteristic-zero trace recovery for eigenbundle dimensions, global constancy over preconnected and irreducible spaces and subsets, specialization to `Γ`-equivariant fiber families over fixed-point loci `B^τ`, and a disconnected sign-jump witness on `Bool`.

**Main declarations**

- `Module.End.involutionEigenspaceProdEquiv`, `Module.End.conj_involutionEigenspaceProdEquiv`: `R`-linear splitting `M ≃ₗ[R] ↥(τ.eigenspace 1) × ↥(τ.eigenspace (-1))` conjugating `τ` to `id × (-id)`.
- `Module.End.rank_eigenspace_one_add_neg_one`, `Module.End.finrank_eigenspace_one_add_neg_one`, `Module.End.trace_eq_finrank_eigenspace_one_sub_neg_one_of_free`, `Module.End.trace_eq_finrank_eigenspace_one_sub_neg_one`, `Module.End.prodRatFlipInvolution`, `Module.End.ratProdFlipInvolution`: rank additivity, trace-difference formulas, non-domain cardinal-rank sharpness witness, and active field witness on `ℚ × ℚ`.
- `Bundle.isLocallyConstant_finrank_eigenspace_one_iff_neg_one`, `Bundle.isLocallyConstant_trace`, `Bundle.isLocallyConstant_finrank_eigenspace_one_of_trace`, `Bundle.isLocallyConstant_finrank_eigenspace_neg_one_of_trace`: local constancy equivalence and characteristic-zero recovery of `±1`-eigenspace ranks from total rank and trace.
- `Bundle.finrank_eigenspace_neg_one_eq_on_isPreconnected`, `Bundle.trace_eq_on_isPreconnected`, `Bundle.IsEquivariantFiberFamily.finrank_eigenspace_one_fiberEnd_eq_on_fixedPoints`, `Bundle.IsEquivariantFiberFamily.finrank_eigenspace_neg_one_fiberEnd_eq_on_fixedPoints`, `Bundle.IsEquivariantFiberFamily.trace_fiberEnd_eq_on_fixedPoints`, `Bundle.boolSignInvolution`: constancy on preconnected sets and fixed-point loci, contrasted with disconnected sign jumps on `Bool`.

**Sources**: [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Equatorial Clutching on Spheres and the Quaternionic Hopf Bundle

`PaperLib.Topology.VectorBundle.EquatorialClutching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/EquatorialClutching.lean) · 22 public theorems · 13 definitions · 436 lines

This module develops the two-hemisphere equatorial clutching construction for topological real vector bundles over spheres $S^n \subset \mathbb{R}^{n+1}$ and constructs the nontrivial quaternionic Hopf clutching bundle on $S^4$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Open Hemisphere Cover**: the north-pole and south-pole complement charts `sphereHemisphereOpen n false` ($x_0 < 1$) and `sphereHemisphereOpen n true` ($-1 < x_0$), together with openness, the canonical chart selector `sphereHemisphereIndex`, and the union identity $U_{\mathrm{false}} \cup U_{\mathrm{true}} = S^n$.
2. **Equatorial Clutching Data**: the bundled clutching structure `SphereClutching n F` of mutually inverse continuous linear maps on $U_{\mathrm{false}} \cap U_{\mathrm{true}}$, its `Bool`-indexed cocycle `SphereClutching.coordChange`, the induced `VectorBundleCore` (`SphereClutching.toVectorBundleCore`), and operations `SphereClutching.trivial`, `SphereClutching.symm`, and `SphereClutching.whitneySum`.
3. **Quaternionic Hopf Bundle on $S^4$**: left Hamilton multiplication `quatLeftCLM` on `EuclideanSpace ℝ (Fin 4)` via `quatUnitI`, `quatUnitJ`, `quatUnitK`, conjugate-multiplication identities, the equatorial norm identity on $S^4$, and the nontrivial clutching `quatHopfClutching` witnessing `Nontrivial (SphereClutching 4 (EuclideanSpace ℝ (Fin 4)))`.

**Main definitions**

- `PaperLib.Topology.VectorBundle.sphereHemisphereOpen`, `PaperLib.Topology.VectorBundle.sphereHemisphereIndex`: two-chart open hemisphere cover of $S^n$ and canonical chart selector.
- `PaperLib.Topology.VectorBundle.SphereClutching`, `PaperLib.Topology.VectorBundle.SphereClutching.coordChange`, `PaperLib.Topology.VectorBundle.SphereClutching.toVectorBundleCore`: equatorial clutching data over $S^n$ and the induced `VectorBundleCore`.
- `PaperLib.Topology.VectorBundle.SphereClutching.trivial`, `PaperLib.Topology.VectorBundle.SphereClutching.symm`, `PaperLib.Topology.VectorBundle.SphereClutching.whitneySum`: trivial, opposite, and Whitney sum equatorial clutchings.
- `PaperLib.Topology.VectorBundle.quatUnitI`, `PaperLib.Topology.VectorBundle.quatUnitJ`, `PaperLib.Topology.VectorBundle.quatUnitK`, `PaperLib.Topology.VectorBundle.quatLeftCLM`, `PaperLib.Topology.VectorBundle.quatHopfClutching`: Hamilton unit operators, left quaternion multiplication, and the quaternionic Hopf clutching on $S^4$.

**Main results**

- `PaperLib.Topology.VectorBundle.isOpen_sphereHemisphereOpen`, `PaperLib.Topology.VectorBundle.mem_sphereHemisphereOpen_index`, `PaperLib.Topology.VectorBundle.sphereHemisphereOpen_union`: openness and covering properties of the hemisphere cover of $S^n$.
- `PaperLib.Topology.VectorBundle.SphereClutching.toVectorBundleCore_baseSet`, `PaperLib.Topology.VectorBundle.SphereClutching.toVectorBundleCore_localTriv_baseSet`, `PaperLib.Topology.VectorBundle.SphereClutching.toVectorBundleCore_coordChange`: chart and transition characterizations for `SphereClutching.toVectorBundleCore`.
- `PaperLib.Topology.VectorBundle.quatLeftCLM_conj_left`, `PaperLib.Topology.VectorBundle.quatLeftCLM_conj_right`, `PaperLib.Topology.VectorBundle.sum_last_four_sq_sphere4`, `PaperLib.Topology.VectorBundle.one_sub_sq_ne_zero_of_mem_sphereHemisphereOpen_inter`: quaternionic norm-conjugation identities and equatorial nonvanishing on $S^4$.
- `PaperLib.Topology.VectorBundle.quatHopfClutching_ne_trivial`, `PaperLib.Topology.VectorBundle.instNontrivialSphereClutchingFour`: nontriviality of the quaternionic Hopf clutching and of `SphereClutching 4 (EuclideanSpace ℝ (Fin 4))`.

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Equivariant Fiber Families and Equivariant Topological Bundle Actions

`PaperLib.Topology.VectorBundle.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/Equivariant.lean) · 86 public theorems · 15 definitions · 984 lines

This module develops two complementary layers of $\Gamma$-equivariant vector-bundle theory:

1. **Equivariant submodule fiber families**: Given a group $\Gamma$ acting on a base type $B$ and distributively on an ambient $R$-module $H$, a family $V : B \to \mathrm{Submodule}_R(H)$ is $\Gamma$-equivariant (`Bundle.IsEquivariantFiberFamily`) if $\gamma \cdot V_x \subseteq V_{\gamma \cdot x}$ for all $\gamma \in \Gamma$ and $x \in B$. We establish complete lattice closure ($\bot$, $\top$, binary and indexed intersections and sums) and equivariant pullback, induced stabilizer actions, exact submodule transport $\gamma \cdot V_x = V_{\gamma \cdot x}$, functorial $R$-linear fiber equivalences (`fiberEquiv`), orbit invariance of cardinal and finite ranks, restricted stabilizer endomorphisms (`fiberEnd`), and $\Gamma$-conjugation invariance of traces and generalized $\mu$-eigenspaces, together with positive and negative witnesses on $\mathbb{Q} \times \mathbb{Q}$ under $\mathrm{GL}_2(\mathbb{Q})$.
2. **Equivariant topological bundle actions**: For a family of topological $\mathbb{K}$-modules $E : B \to \mathrm{Type}^*$ with model fiber $F$, `Bundle.EquivariantBundleAction` bundles fiberwise continuous $\mathbb{K}$-linear equivalences $E_x \simeq_L E_{\gamma \cdot x}$ inducing continuous group-action maps on `Bundle.TotalSpace F E`. We construct total-space homeomorphisms (`totalSpaceHomeomorph`), the left $\Gamma$-action on the total space (`toMulActionTotalSpace`), stabilizer automorphisms (`stabilizerCLE`), the translated action on global sections (`smulSection`) preserving section continuity, the $\mathbb{K}$-submodule of $\Gamma$-equivariant sections (`IsEquivariantSection`, `equivariantSectionSubmodule`) closed under $\Gamma$-invariant scalar functions, and the canonical diagonal action on `Bundle.Trivial B F` (`trivial`) with nontrivial positive and negative continuous section witnesses on $\mathbb{R} \times \mathbb{R}$.

**Main declarations**

- `Bundle.IsEquivariantFiberFamily`, `Bundle.isEquivariantFiberFamily_bot`, `Bundle.isEquivariantFiberFamily_top`, `Bundle.smul_conj_eq`
- `Bundle.IsEquivariantFiberFamily.inf`, `Bundle.IsEquivariantFiberFamily.sup`, `Bundle.IsEquivariantFiberFamily.iInf`, `Bundle.IsEquivariantFiberFamily.iSup`, `Bundle.IsEquivariantFiberFamily.comp_mulActionHom`
- `Bundle.IsEquivariantFiberFamily.stabilizerDistribMulAction`, `Bundle.IsEquivariantFiberFamily.stabilizerSMulCommClass`, `Bundle.IsEquivariantFiberFamily.map_toLinearMap_eq`, `Bundle.IsEquivariantFiberFamily.fiberEquiv`, `Bundle.IsEquivariantFiberFamily.rank_fiber_eq_of_orbit`, `Bundle.IsEquivariantFiberFamily.finrank_fiber_eq_of_orbit`
- `Bundle.IsEquivariantFiberFamily.fiberEnd`, `Bundle.IsEquivariantFiberFamily.fiberEquiv_conj_fiberEnd`, `Bundle.IsEquivariantFiberFamily.trace_fiberEnd_conj`, `Bundle.IsEquivariantFiberFamily.genEigenspaceFiberEndConjEquiv`, `Bundle.IsEquivariantFiberFamily.eigenspaceFiberEndConjEquiv`, `Bundle.IsEquivariantFiberFamily.rank_genEigenspace_fiberEnd_conj`, `Bundle.IsEquivariantFiberFamily.finrank_genEigenspace_fiberEnd_conj`, `Bundle.IsEquivariantFiberFamily.rank_eigenspace_fiberEnd_conj`, `Bundle.IsEquivariantFiberFamily.finrank_eigenspace_fiberEnd_conj`
- `Bundle.isEquivariantFiberFamily_span_singleton`, `Bundle.isEquivariantFiberFamily_span_singleton_rat_prod`, `Bundle.not_isEquivariantFiberFamily_const_ker_snd_rat_prod`
- `Bundle.EquivariantBundleAction`, `Bundle.EquivariantBundleAction.totalSpaceHomeomorph`, `Bundle.EquivariantBundleAction.toMulActionTotalSpace`, `Bundle.EquivariantBundleAction.stabilizerCLE`, `Bundle.EquivariantBundleAction.smulSection`, `Bundle.EquivariantBundleAction.IsEquivariantSection`, `Bundle.EquivariantBundleAction.equivariantSectionSubmodule`, `Bundle.EquivariantBundleAction.trivial`

**Sources**: [Segal 1968](https://doi.org/10.1007/bf02684593), *Equivariant K-theory*; [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Odd-Rank Euler Torsion, Relative Thom–Euler Restrictions, and Even-Sphere Euler Numbers

`PaperLib.Topology.VectorBundle.EulerThom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/EulerThom.lean) · 25 public theorems · 4 definitions · 1,118 lines

This module develops three foundational results on Euler classes, Thom classes, and local section indices of oriented real vector bundles:

1. **Odd-rank Euler-class torsion vanishing**: any oriented rank-`(2 * m + 1)` real vector bundle has vanishing Euler class whenever `H^{2m+1}(B; ULift ℤ)` has no nontrivial `2`-torsion, and in particular over every path-connected `(2 * m + 1)`-dimensional integral Poincaré duality space.
2. **Relative Thom–Euler restrictions and Poincaré duality**: for a continuous section `s` nonzero outside `S` and any `A ⊆ Sᶜ`, `TauCeti.VectorBundleOrientation.thomRestriction` pulls back the Thom class to `H^{n+1}(B, A; ℤ)`, recovers `o.eulerClass hF` in absolute cohomology, agrees with local section indices on isolating meridional neighborhoods, and evaluates on the relative fundamental class of a compact oriented `(n + 1)`-manifold with finite zero locus as `∑ z, o.sectionIndex hF oM hs z`.
3. **Even-sphere Euler numbers and complement non-invariance**: for every positive even-dimensional sphere `S^{n+1}` (`Odd n`), the height gradient `x ↦ e₀ - ⟪x, e₀⟫ x` has index `+1` at `±e₀` in stereographic coordinates, giving tangent Euler number `+2` (outward) and `±2` (arbitrary), and likewise for `(ℝ ∙ x)ᗮ`. Over `S²`, `(ℝ ∙ e₀)ᗮ` and `(ℝ ∙ x)ᗮ` have Euler classes `0` vs `≠ 0`.

**Main declarations**

- **Odd-rank torsion**: `TauCeti.VectorBundleOrientation.eulerClass_eq_zero_of_no_two_torsion`, `eulerClass_eq_zero_of_isPoincareDualitySpace`, `eulerClass_sphere_odd_eq_zero`.
- **Relative Thom–Euler**: `TauCeti.VectorBundleOrientation.thomRestriction`, `thomRestriction_def`, `thomRestriction_comp_singularCohomologyπ`, `thomRestriction_mono`, `thomRestriction_empty`, `singularKronecker_thomPullback_localOrientationAlong`, `singularKronecker_thomRestriction_localOrientationAlong`, `singularKronecker_thomRestriction_homologyπ_fundamentalClass`, `singularKronecker_thomRestriction_fundamentalClassOn`.
- **Even-sphere Euler numbers & complement witnesses**: `TauCeti.finrank_sphereComplementModel`, `TauCeti.evalFundamentalClass_eulerClass_tangent_sphere_of_odd`, `TauCeti.evalFundamentalClass_eulerClass_tangent_sphere_eq_two_or_neg_two`, `TauCeti.eulerClass_tangent_sphere_ne_zero`, `TauCeti.sphereRadialInclusion`, `TauCeti.sphereRadialInclusion_apply`, `TauCeti.continuous_sphereRadialInclusion`, `TauCeti.injective_sphereRadialInclusion`, `TauCeti.range_bundleComplementProjection_sphereRadialInclusion`, `TauCeti.evalFundamentalClass_eulerClass_sphereRadialComplement_eq_two_or_neg_two`, `TauCeti.sphereFirstCoordInclusion`, `TauCeti.sphereFirstCoordInclusion_def`, `TauCeti.sphereFirstCoordInclusion_apply`, `TauCeti.continuous_sphereFirstCoordInclusion`, `TauCeti.injective_sphereFirstCoordInclusion`, `TauCeti.exists_two_rankOne_complement_different_eulerClass`.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Idempotent Bundle Endomorphisms and Whitney Sum Splittings

`PaperLib.Topology.VectorBundle.IdempotentEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/IdempotentEnd.lean) · 58 public theorems · 6 definitions · 812 lines

Direct-summand decompositions of topological vector bundles $E \to B$ correspond to continuous idempotent sections $P \in \Gamma(B, \mathrm{Hom}(E, E))$ satisfying $P_x^2 = P_x$ on every fiber $E_x$. This module develops the fiberwise algebraic and topological splitting of an idempotent continuous linear endomorphism, local coordinate expressions in preferred bundle trivializations, Kato-intertwiner local equivalence of ranges and kernels over Banach model fibers, local and global constancy of finite and cardinal ranks without finite-dimensionality hypotheses, continuous local subbundle frames over preconnected bases in finite rank, the global total-space Whitney sum homeomorphism $\mathrm{im}(P) \oplus \ker(P) \simeq E$ without completeness or finite-rank assumptions, and concrete witnesses on the trivial rank-$2$ real bundle over $\mathbb{R}$.

**Main declarations**

- `IsIdempotentElem.ker_eq_range_one_sub`, `IsIdempotentElem.range_eq_ker_one_sub`: kernel/range duality $\ker(p) = \mathrm{im}(1 - p)$ and $\mathrm{im}(p) = \ker(1 - p)$ for an idempotent continuous linear endomorphism $p \in \mathcal{L}(M, M)$.
- `ContinuousLinearMap.idempotentRangeKerEquiv`: explicit continuous $R$-linear equivalence $(\mathrm{im}(p) \times \ker(p)) \simeq_L M$ sending $(u, v)$ to $u + v$ with inverse $w \mapsto (p(w), w - p(w))$ for an idempotent $p \in \mathcal{L}(M, M)$.
- `ContinuousLinearMap.isIdempotentElem_inCoordinates_iff`, `ContinuousLinearMap.inCoordinates_one_sub`, `ContinuousLinearMap.rangeInCoordinatesEquiv`: invariance of idempotence, complementary idempotents, and range continuous linear equivalences under `ContinuousLinearMap.inCoordinates`.
- `Bundle.continuous_hom_bundle_id`, `Bundle.continuous_hom_bundle_one_sub`: continuity of the identity section and complementary section $x \mapsto 1 - P_x$ in $\mathrm{Hom}(E, E)$.
- `Bundle.eventually_nonempty_continuousLinearEquiv_range`, `Bundle.eventually_nonempty_continuousLinearEquiv_ker`, `Bundle.isLocallyConstant_finrank_range`, `Bundle.isLocallyConstant_finrank_ker`, `Bundle.isLocallyConstant_rank_range`, `Bundle.isLocallyConstant_rank_ker`: local continuous linear equivalence of ranges and kernels and local constancy of finite and cardinal ranks for a continuous idempotent endomorphism over a Banach model fiber.
- `Bundle.hasLocalSubbundleFrames_range_of_isIdempotentElem`, `Bundle.hasLocalSubbundleFrames_ker_of_isIdempotentElem`: continuous local subbundle frames for $\mathrm{im}(P)$ and $\ker(P)$ over a preconnected base when $\mathbb{K}$ is complete and $F$ is finite-dimensional.
- `Bundle.idempotentSubbundleProdHomeomorph`: total-space Whitney sum homeomorphism $\mathrm{im}(P) \oplus \ker(P) \simeq E$ covering $\mathrm{id}_B$ with explicit inverse $(x, w) \mapsto (x, (P_x(w), w - P_x(w)))$.
- `Bundle.movingKerIdempotentEnd`, `Bundle.scalingNonIdempotentEnd`, `Bundle.rankJumpIdempotentEnd`: concrete moving-kernel idempotent, non-idempotent scaling, and discontinuous rank-jumping idempotent families on `Bundle.Trivial ℝ (ℝ × ℝ)`.

**Sources**: [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Swan 1962](https://doi.org/10.1090/s0002-9947-1962-0143225-6), *Vector Bundles and Projective Modules*


### Topological Eigenbundles of Continuous Banach-Space Involutions

`PaperLib.Topology.VectorBundle.InvolutionSubbundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/InvolutionSubbundle.lean) · 39 public theorems · 8 definitions · 451 lines

Given a continuous family `T : B → F →L[𝕜] F` of bounded linear involutions (`T x * T x = 1`) on a Banach space `F` over a nontrivially normed field `𝕜` in which `2` is invertible, the even and odd spectral projections `evenProjCLM T x = ⅟2 • (1 + T x)` and `oddProjCLM T x = ⅟2 • (1 - T x)` are continuous families of bounded idempotents with ranges equal to the `+1`- and `-1`-eigenspaces of `T x`. Without any finite-dimensionality assumption on `F`, Kato's intertwining operators furnish local continuous linear equivalences between nearby eigenspaces, automatic local constancy of their finite dimensions, topological fiber and vector bundle structures on `(evenProjCLM T x).range` and `(oddProjCLM T x).range` (unconditionally over any preconnected base `B`), and a total-space Whitney sum homeomorphism `evenOddEigenHomeomorph` onto `B × F`.

**Main declarations**

- `Bundle.evenProjCLM`, `Bundle.oddProjCLM`, `Bundle.evenOddEigenHomeomorph`: continuous even and odd spectral projections on `F` and the total-space Whitney sum homeomorphism onto `B × F`.
- `ContinuousLinearMap.isLocallyConstant_nonempty_continuousLinearEquiv_range`, `ContinuousLinearMap.nonempty_continuousLinearEquiv_range_of_preconnected`: local constancy and preconnected global existence of range continuous linear equivalences for continuous idempotent families on Banach spaces.
- `Bundle.isLocallyConstant_finrank_evenProjCLM_range`, `Bundle.isLocallyConstant_finrank_oddProjCLM_range`: automatic local constancy of `±1`-eigenspace finite dimensions without finite-dimensionality of `F`.
- `Bundle.evenEigenFiberBundle`, `Bundle.evenEigenVectorBundle`, `Bundle.oddEigenFiberBundle`, `Bundle.oddEigenVectorBundle`, `Bundle.evenEigenFiberBundleOfPreconnected`, `Bundle.evenEigenVectorBundleOfPreconnected`, `Bundle.oddEigenFiberBundleOfPreconnected`, `Bundle.oddEigenVectorBundleOfPreconnected`: topological fiber and vector bundle structures on the `+1`- and `-1`-eigenbundles.
- `Bundle.shearInvolutionCLM`, `Bundle.evenEigenVectorBundle_shearInvolutionCLM`: non-constant moving shear-reflection family on `ℝ × ℝ` with moving rank-one `+1`-eigenbundle `ℝ ∙ (x, 1)`.

**Sources**: [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Parseval Frame Fields, Classifying Maps, Shortening, and Existence

`PaperLib.Topology.VectorBundle.ParsevalFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/ParsevalFrame.lean) · 59 public theorems · 22 definitions · 1,421 lines

Continuous finite frame fields, Parseval frame fields, equal-norm Parseval frame fields, and shortenings on real Riemannian vector bundles `E → B`, classifying maps into `finiteOrientedGrassmannian`, the shortening classifying-map equivalence, unit-complement-section shortening, unconditional existence for `n ≥ d + k` over compact `k`-dimensional bases, and `[Nontrivial]` witnesses over `Circle`.

**Main declarations**

- `Bundle.IsFrameField`, `Bundle.IsParsevalFrameField`, `Bundle.IsEqualNormParsevalFrameField`, `Bundle.IsShortenableParsevalFrameField`
- `Bundle.parsevalAnalysisCLM`, `Bundle.parsevalComplementProjection`, `Bundle.parsevalClassifyingMap`, `Bundle.parsevalPullbackEquiv`, `Bundle.tautologicalParsevalFrame`, `Bundle.parsevalClassifyingMap_mem_orientedEqualNormLocus_iff`, `Bundle.exists_equalNormParsevalFrameField_of_homotopic`
- `Bundle.isShortenableParsevalFrameField_iff_exists_homotopic_ambientStabilization`
- `Bundle.isShortenableParsevalFrameField_of_hasNowhereVanishingSection`, `Topology.hasCoveringDimLE_of_chartedSpace`, `Bundle.exists_parsevalFrameField_of_le`

**Sources**: [Casazza & Kutyniok 2012](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Continuous Global Section Modules and the Serre–Swan Projectivity Theorem

`PaperLib.Topology.VectorBundle.SectionModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/SectionModule.lean) · 74 public theorems · 21 definitions · 1,023 lines

This module develops the $C(B, \mathbb{K})$-module $\Gamma(B, E)$ of continuous global sections (`Bundle.ContSection`) of a topological vector bundle $E \to B$, its functoriality under total-space-continuous fiberwise linear maps and finite-rank coordinate bundle morphisms, canonical identifications for trivial bundles and Whitney sums, and Swan's projectivity and finite generation theorem over compact normal bases.

**Main declarations**

- `Bundle.ContSection`, `Bundle.ContSection.evalLinearMap`
- `Bundle.ContSection.mapLinearMap`, `Bundle.ContSection.mapOfHomSection`, `Bundle.ContSection.congrLinearEquiv`, `Bundle.ContSection.congrOfFiniteDimensional`, `Bundle.ContSection.congrOfBijective`, `Bundle.ContSection.pointIndexedCoreLinearEquiv`
- `Bundle.ContSection.mapCoordinateHom`, `Bundle.ContSection.mapCoreHom`, `Bundle.ContSection.mapCoreIso`, `Bundle.ContSection.trivialLinearEquiv`, `Bundle.ContSection.trivialFinLinearEquiv`, `Bundle.ContSection.trivialCoreLinearEquiv`, `Bundle.ContSection.prodLinearEquiv`, `Bundle.ContSection.whitneySumCoreLinearEquiv`
- `Bundle.ContSection.coreOfModelEquiv`, `Bundle.ContSection.coreOfModelEquivLinearEquiv`, `Bundle.ContSection.exists_compl_core_equiv_free`, `Bundle.ContSection.exists_compl_equiv_free`, `Bundle.ContSection.exists_split_free`, `Bundle.ContSection.instModuleProjective`, `Bundle.ContSection.instModuleFinite`
- `Bundle.ContSection.unitInterval_trivial_witness`, `Bundle.ContSection.indicatorTrivialSection`, `Bundle.ContSection.not_continuous_totalSpaceMk_indicatorTrivialSection`

**Sources**: [Swan 1962](https://doi.org/10.1090/s0002-9947-1962-0143225-6), *Vector Bundles and Projective Modules*; [Karoubi 1978](https://doi.org/10.1007/978-3-540-79890-3), *K-Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Cross-Model-Fiber Euler Class Invariance and Sphere Tangent Euler Number

`PaperLib.Topology.VectorBundle.SphereEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/SphereEuler.lean) · 5 public theorems · 1 definitions · 629 lines

1. **Cross-model-fiber Euler class invariance**:

- Proves `VectorBundleOrientation.singularCohomologyMap_thomPairMapOfFiberwise_id_of_finrank_eq`, `eulerClass_eq_of_fiberwise_of_finrank_eq`, `eulerClass_eq_neg_of_fiberwise_of_finrank_eq`, and `comapEquiv` (`comapEquiv_apply`), comparing Thom and Euler classes across oriented real vector bundles whose model fibers have equal finite dimension without requiring definitional model-fiber equality.
2. **Euler number of `TS^{m+1}`**:
- Computes `⟨e(TS^{m+1}), [S^{m+1}]⟩ = 1 + (-1)^(m+1)` for every smooth manifold orientation of `S^{m+1}` via the Poincaré–Hopf index sum of the round-metric gradient of a sphere height function (`evalFundamentalClass_eulerClass_sphere_tangent`).

**Main declarations**

- `TauCeti.VectorBundleOrientation.singularCohomologyMap_thomPairMapOfFiberwise_id_of_finrank_eq`
- `TauCeti.VectorBundleOrientation.eulerClass_eq_of_fiberwise_of_finrank_eq`
- `TauCeti.VectorBundleOrientation.eulerClass_eq_neg_of_fiberwise_of_finrank_eq`
- `TauCeti.VectorBundleOrientation.comapEquiv`
- `TauCeti.evalFundamentalClass_eulerClass_sphere_tangent`

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Oriented Frame Double Cover, Polar Reduction, and Topological-Metric Spin Equivalence

`PaperLib.Topology.VectorBundle.SpinMetricReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/VectorBundle/SpinMetricReduction.lean) · 63 public theorems · 74 definitions · 1,437 lines

This module develops the topological and metric theory of Spin structures on oriented real vector bundles under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): the central extension `Spin(m) → SO(m)`, the polar decomposition of `GL_+(E)` and metric-change equivalence of Spin structures, the Čech `w₂` obstruction class and `H¹(U; ℤ/2)` torsor action on Spin cocycle lifts, and explicit 2D/4D chiral spinor models.

**Main definitions**

- `PaperLib.Topology.VectorBundle.SpinMetricReduction.spinNegOne`: the central sign element `-1 ∈ Spin(m)`.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.PositiveGL`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.PosSymmOp`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.polarDecompHomeomorph`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.SpinGL`: polar decomposition `GL_+(E) ≃ₜ SO(E) × Sym^+(E)` and double cover `SpinGL m → GL_+(ℝ^m)`.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.MetricBundleFiber`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.transportSpinStructure`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.metricChangeSpinStructureEquiv`: Bourguignon–Gauduchon isometric transport of Spin structures across continuous Riemannian metrics.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.TopologicalCechH2`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.w2Class`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.SpinLiftClass`: topological Čech `H²`, second Stiefel–Whitney obstruction `w₂`, and `H¹(U; ℤ/2)`-torsor on Spin cocycle lifts.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.chiralClifford2`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.spinTwoChiralRep`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.chiralClifford4`, `PaperLib.Topology.VectorBundle.SpinMetricReduction.spinFourChiralRep`: explicit chiral spinor models in dimensions 2 and 4.

**Main results**

- `PaperLib.Topology.VectorBundle.SpinMetricReduction.spinToSO_doubleCover_kernelSign_exact`: exactness and centrality of `1 → ℤ/2 → Spin(m) → SO(m) → 1`.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.polarDecomp_metricSpinReduction_equiv`: homeomorphic polar decomposition, contractibility of `Sym^+(ℝ^m)`, and metric-change bijection on Spin structures.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.spinStructureCocycle_w2Obstruction_h1Torsor`: vanishing of `[w₂]` characterizes Spin cocycle lifts and `H¹(U; ℤ/2)` acts freely and transitively on lift classes.
- `PaperLib.Topology.VectorBundle.SpinMetricReduction.dimTwoFourSpinor_chiralQuaternionic_model`: Clifford identities and `Spin(2)`/`Spin(4)` equivariance for 2D/4D chiral spinors.

**Literature-linked results**

- *theorem, close match* — Exactness of the central `ℤ/2` extension `Spin(m) → SO(m)`, homeomorphic polar decomposition retraction, and canonical equivalence of Spin structures across Riemannian metric changes. (36 declarations; Lawson & Michelsohn 1989; Bourguignon & Gauduchon 1992)
- *theorem, exact match* — Vanishing of `w₂` as necessary and sufficient condition for Spin cocycle lifts, free transitive `H¹(U; ℤ/2)` torsor classification, and `Spin(2)`/`Spin(4) ≅ SU(2) × SU(2)` chiral spinor intertwining. (29 declarations; Lawson & Michelsohn 1989; Friedrich 2000)

**Sources**: [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Friedrich 2000](https://doi.org/10.1090/gsm/025), *Dirac Operators in Riemannian Geometry*; [Bourguignon & Gauduchon 1992](https://doi.org/10.1007/bf02099184), *Spineurs, opérateurs de dirac et variations de métriques*


