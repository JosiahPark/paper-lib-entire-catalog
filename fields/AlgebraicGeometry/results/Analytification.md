# Analytification

Area `PaperLib.AlgebraicGeometry.Analytification` of DeepMind's PaperLib: 15 modules, 497 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 27 | Affine Coordinate Characterization and Analytification of Affine Space |
| `Basic` | 61 | Topological Analytification of Schemes |
| `CartanReduction` | 4 | Reduction of Cartan's Theorem A to First Cohomology Vanishing |
| `ComplexAnalyticSpace` | 37 | Complex Analytification of Schemes, Oka Coherence of `ℂⁿ`, and Grauert's Direct Image Theorem |
| `FormalEvalStabilizerInterop/FormalStabilizerBridge` | 47 | Convergent Weierstrass Formal Group Evaluation and Height-Two Morava Stabilizer Bridge |
| `HolomorphicQuotients` | 50 | Holomorphic Lie Group Actions and Analytic Hilbert Quotients |
| `HolomorphicRigidity` | 24 | Affine Comparison Compatibility and Compact Holomorphic Rigidity |
| `HolomorphicSpace` | 42 | Complex Manifolds as Locally Ringed Spaces and Sheaf Cohomology Comparison |
| `Morphism` | 37 | Analytification of Closed Immersions, Fiber Products, and Separatedness |
| `NonarchimedeanCurve/AnalyticMaps` | 52 | Non-Archimedean Analytic Maps, $K$-Hyperbolicity, and Irreducibility of Analytic Images |
| `NonarchimedeanCurve/EntireSeries` | 33 | Non-Archimedean Entire Power Series, Picard Theory, and Lacunary Independence |
| `Projective` | 15 | Compactness and Hausdorffness of Analytifications of Projective Schemes |
| `ProjectiveSpace` | 28 | Analytification of Projective Space and Polydisc Compactness |
| `Proper` | 5 | Topological Properness of Analytifications of Proper Morphisms |
| `SteinSpaces` | 35 | Stein Complex Analytic Spaces and Cartan's Theorems A and B |

### Affine Coordinate Characterization and Analytification of Affine Space

`PaperLib.AlgebraicGeometry.Analytification.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/Affine.lean) · 27 public theorems · 4 definitions · 564 lines

For an affine scheme `X` over `Spec K`, global section evaluation identifies `X.Analytification K` bijectively with `K`-algebra homomorphisms `Γ(X, ⊤) →ₐ[K] K`. Over a `T₁` topological field `K` with continuous ring operations and continuous nonzero inversion, the analytic topology on `X.Analytification K` coincides with the initial topology induced by global section evaluation into `Γ(X, ⊤) → K`, yielding a topological embedding onto `Hom_{K-Alg}(Γ(X, ⊤), K)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Analytification.evalTopAlgHomEquiv`: equivalence `X.Analytification K ≃ (Γ(X, ⊤) →ₐ[K] K)` for an affine `K`-scheme `X`.
- `AlgebraicGeometry.Scheme.Analytification.range_evalTop_of_isAffine`: for an affine `K`-scheme `X`, the image of `evalTop` in `Γ(X, ⊤) → K` equals the set of `K`-algebra homomorphisms `Γ(X, ⊤) →ₐ[K] K`.
- `AlgebraicGeometry.Scheme.Analytification.range_evalTop_eq_setOf_ringHom_of_isAffine`: intrinsic ring-homomorphism characterization of the image of `evalTop` for affine `X`.
- `AlgebraicGeometry.Scheme.Analytification.evalTop_injective_of_isAffine`: global section evaluation separates points on affine `K`-schemes.
- `AlgebraicGeometry.Scheme.Analytification.analyticTopology_eq_induced_of_isAffine`: on an affine scheme, the analytic topology equals the topology induced from `Γ(X, ⊤) → K`.
- `AlgebraicGeometry.Scheme.Analytification.isEmbedding_evalTop_of_isAffine`: topological embedding of `X.Analytification K` into `Γ(X, ⊤) → K` for affine `X`.
- `AlgebraicGeometry.Spec.analytificationEquivAlgHom`: equivalence `(Spec A).Analytification K ≃ (A →ₐ[K] K)` for a `K`-algebra `A`.
- `AlgebraicGeometry.Spec.range_analytificationEquivAlgHom`: character image characterization in `A → K` for `Spec A`.
- `AlgebraicGeometry.Spec.isEmbedding_analytificationEquivAlgHom`: topological embedding of `(Spec A).Analytification K` into `A → K`.
- `AlgebraicGeometry.Spec.analyticTopology_eq_induced`: character-induced topology characterization on `(Spec A).Analytification K`.
- `AlgebraicGeometry.AffineSpace.analytificationEquiv`: algebraic bijection `(𝔸(n; Spec K)).Analytification K ≃ (n → K)`.
- `AlgebraicGeometry.AffineSpace.instNontrivialAnalytification`: nontriviality of `(𝔸(n; Spec K)).Analytification K` over a nontrivial commutative ring `K` and nonempty `n`.
- `AlgebraicGeometry.AffineSpace.analytificationHomeomorph`: canonical homeomorphism `(𝔸(n; Spec K)).Analytification K ≃ₜ (n → K)`.
- `AlgebraicGeometry.AffineSpace.not_compactSpace_analytification`: non-compactness of `(𝔸(n; Spec K)).Analytification K` for nonempty `n` over a noncompact topological field `K`.
- `AlgebraicGeometry.nontrivial_analytification_affineLine_complex`: non-vacuity witness showing `(𝔸(Fin 1; Spec ℂ)).Analytification ℂ` is nontrivial.
- `AlgebraicGeometry.not_compactSpace_analytification_affineLine_complex`: witness showing `(𝔸(Fin 1; Spec ℂ)).Analytification ℂ` is noncompact.
- `AlgebraicGeometry.range_evalTop_affineLine_complex_witness`: witness showing the image of global section evaluation on `𝔸(Fin 1; Spec ℂ)` is nontrivial and equals `ℂ`-algebra characters.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Topological Analytification of Schemes

`PaperLib.AlgebraicGeometry.Analytification.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/Basic.lean) · 61 public theorems · 13 definitions · 739 lines

For a commutative ring `K` and a scheme `X` over `Spec K`, this module defines the space `X.Analytification K` of `K`-valued points (sections `Spec K ⟶ X` of the structure morphism `X ↘ Spec K`) and equips it with the local-section evaluation topology when `K` is a topological ring.

**Main declarations**

- `AlgebraicGeometry.Scheme.Analytification`: `K`-points of `X` over `Spec K`.
- `AlgebraicGeometry.Scheme.Analytification.evalSection`: evaluation of a local section `s ∈ Γ(X, U)` at `p : X.Analytification K` satisfying `⊤ ≤ p.hom ⁻¹ᵁ U`.
- `AlgebraicGeometry.Scheme.Analytification.evalTop`: evaluation of global sections `Γ(X, ⊤) →+* K`.
- `AlgebraicGeometry.Scheme.Analytification.evalTopAlgHom`: global section evaluation bundled as a `K`-algebra homomorphism `Γ(X, ⊤) →ₐ[K] K`.
- `AlgebraicGeometry.Scheme.Analytification.globalSectionsAlgebra`: canonical `K`-algebra structure on `Γ(X, ⊤)` induced by `X ↘ Spec K`.
- `AlgebraicGeometry.Scheme.Analytification.basicSet`: subbasic sets cut out by local section evaluation into subsets of `K`.
- `AlgebraicGeometry.Scheme.Analytification.instUniqueAnalytificationSelf`: uniqueness of the `K`-point of `Spec K` over itself.
- `AlgebraicGeometry.Scheme.Analytification.instTopologicalSpaceAnalytification`: the analytic (fine) topology on `X.Analytification K`.
- `AlgebraicGeometry.Scheme.Analytification.toScheme`: comparison map `X.Analytification K → X` evaluating at the closed point of `Spec K` over a field `K`.
- `AlgebraicGeometry.Scheme.Analytification.toClosedPointsEquiv`: bijection `X.Analytification K ≃ closedPoints X` over an algebraically closed field for locally of finite type `K`-schemes.
- `AlgebraicGeometry.Scheme.Hom.analytificationMap`: functorial action of a `Spec K`-morphism `f : X ⟶ Y` on analytifications.
- `AlgebraicGeometry.Scheme.Hom.analytificationContinuousMap`: `analytificationMap` bundled as a continuous map.
- `AlgebraicGeometry.Scheme.Iso.analytificationHomeomorph`: homeomorphism of analytifications induced by an isomorphism over `Spec K`.
- `AlgebraicGeometry.Scheme.Hom.isOpenEmbedding_analytificationMap`: open immersions over `Spec K` induce open embeddings on analytifications.
- `AlgebraicGeometry.compactSpace_analytification_spec_complex`: compactness witness for `(Spec ℂ).Analytification ℂ`.
- `AlgebraicGeometry.nontrivial_analytification_spec_prod_complex`: non-vacuity witness showing `(Spec (ℂ × ℂ)).Analytification ℂ` is nontrivial.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Reduction of Cartan's Theorem A to First Cohomology Vanishing

`PaperLib.AlgebraicGeometry.Analytification.CartanReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/CartanReduction.lean) · 4 public theorems · 3 definitions · 867 lines

This module proves, under standard Lean axioms, that on any `T1Space` complex analytic space `X`, vanishing of `H¹(X, 𝒢)` for all coherent `𝒪_X`-modules `𝒢` implies global stalk generation for every coherent `𝒪_X`-module `ℱ` (Cartan's Theorem A).

**Main declarations**

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.instModuleStalk`: the canonical `𝒪_{X,x}`-module structure on the stalk `ℱ_x` of an `𝒪_X`-module `ℱ`.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.maximalIdealSubmodule`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.maximalIdealSheaf`: the maximal-ideal submodule `𝔪_x ℱ ⊆ ℱ` of sections whose germ at `x` lies in `𝔪_x • ℱ_x`.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isCoherent_maximalIdealSheaf`: coherence of `𝔪_x ℱ` for any coherent `𝒪_X`-module `ℱ` on a `T1Space` complex analytic space `X`.
- `exists_free_surjective_moduleStalkMap_of_subsingleton_h1` (in namespace `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace`): deduction of Cartan's Theorem A from vanishing of `H¹` for coherent `𝒪_X`-modules.

**Sources**: [Grauert & Remmert 2004](https://doi.org/10.1007/978-3-642-18921-0), *Theory of Stein Spaces*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*


### Complex Analytification of Schemes, Oka Coherence of `ℂⁿ`, and Grauert's Direct Image Theorem

`PaperLib.AlgebraicGeometry.Analytification.ComplexAnalyticSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/ComplexAnalyticSpace.lean) · 37 public theorems · 15 definitions · 1,495 lines

Flags: **2 megatheorems** (stated, not proved) · 13 results depend on megatheorems · 3 formalization caveats

This module builds the universal complex-analytic theory of `ComplexAnalyticSpace`:

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.IsUniversalAnalytification` and `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.IsAnalyticSpaceAnalytification`, bridging to `SerreGAGA`'s `PaperLib.AlgebraicGeometry.IsComplexAnalytification`, with canonical uniqueness up to unique isomorphism, functoriality `analytifyHom`, topological comparison and properness compatibility, Hausdorffness for separated schemes, compactness for projective schemes, and the coherent-sheaf analytification functor under standard Lean axioms.
- Unconditional affine base cases (`Spec ℂ`, `Spec (ℂ[x₁, …, xₙ])`, affine space `𝔸ⁿ_ℂ`, and finitely presented affine schemes `Spec (ℂ[x₁, …, xₙ] / I)`), Grothendieck's properness theorem on `ℂ`-points (`PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isProperMap_analytificationMap_of_isProper`, proved via Chow's lemma in `PaperLib.AlgebraicGeometry.Analytification.Proper`), and the isomorphism base case and non-properness sharpness counterexamples (`ℂ^{an} → pt`) for Grauert's direct image theorem under standard Lean axioms.
- Grothendieck's complex analytification theorem (`PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.grothendieck_complex_analytification`) and Grauert's proper direct image theorem (`PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.grauert_direct_image_coherence`), together with `@[megatheorem_corollary]` consequences including the canonical `analytifyScheme` functor, properness of `analytifySchemeMap`, and Oka coherence of `ℂⁿ` and all open domains `U ⊆ ℂⁿ`.

**Megatheorems (literature results taken as axioms)**

- `grothendieck_complex_analytification` — Grothendieck's Complex Analytification Theorem (existence and universal property): every scheme `X` locally of finite type over `ℂ` admits a canonical complex a [Serre 1956; Grothendieck & Raynaud 1971]
- `grauert_direct_image_coherence` — Grauert's Direct Image Theorem: for any proper holomorphic map `f : X ⟶ Y` between Hausdorff complex analytic spaces and any coherent `𝒪_X`-module `ℱ`, every hi [Grauert 1960; Grauert & Remmert 1984]

**Main definitions**

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.IsUniversalAnalytification`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.IsAnalyticSpaceAnalytification`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.uniqueIso`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.analytifyHom`: universal analytification predicates, canonical isomorphism, and functorial morphism lifts.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.specComplexAnalytic`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.analytifyScheme`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.analytifySchemeι`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.analytifySchemeMap`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.affineLineToPoint`: canonical analytification representatives and test morphisms.

**Main results**

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isAnalyticSpaceAnalytification_specComplex`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isUniversalAnalytification_specMvPolynomial`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isUniversalAnalytification_affineSpace`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isUniversalAnalytification_specQuotient`: unconditional affine base cases under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.grothendieck_complex_analytification`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isProperMap_analytificationMap_of_isProper`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isAnalyticSpaceAnalytification_analytifyScheme`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isProperMap_analytifySchemeMap_of_isProper`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isOkaCoherent_ofManifold_fin`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isOkaCoherent_openDomain`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.isOkaCoherent_holomorphic_opens`: Grothendieck's analytification and properness theorems and Oka coherence on `ℂⁿ` and open domains.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.grauert_direct_image_coherence`, `isCoherent_higherDirectImage_of_isIso`, `not_isProperMap_affineLine_to_point`, `not_isCoherent_higherDirectImage_affineLine_to_point`: Grauert's direct image theorem with its isomorphism base case and non-properness sharpness.

**Literature-linked results**

- *theorem, close match* — Axiomatizes Grothendieck's complex analytification theorem (SGA 1, Exp. XII, Thm. 1.1 & Sec. 1.3; Serre 1956, Secs. 1-2) asserting that every scheme locally of finite type over Spec C admits an analytic-space analytification. (1 declaration; Serre 1956; Grothendieck & Raynaud 1971)
- *theorem, close match* — Proves Grothendieck's properness theorem for complex analytification (SGA 1, Exp. XII, Prop. 3.2) unconditionally under standard Lean axioms via Chow's lemma: every proper morphism between schemes locally of finite type over Spec C induces a topologically proper continuous map on complex points. (1 declaration; Grothendieck & Raynaud 1971)
- *theorem, close match* — Axiomatizes Grauert's direct image theorem stating that for any proper holomorphic morphism f : X -> Y between Hausdorff complex analytic spaces and any coherent O_X-module F, all higher direct images R^q f_* F are coherent O_Y-modules. (1 declaration; Grauert 1960; Grauert & Remmert 1984)
- *theorem, close match* — Proves uniqueness and functoriality of universal analytification, Hausdorffness for separated schemes, compactness for projective schemes, unconditional affine base cases, Oka coherence transfer to open domains, isomorphism base case, and sharpness of properness in Grauert's direct image theorem. (9 declarations; Serre 1956; Grothendieck & Raynaud 1971; Oka 1950)

**Sources**: [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Grauert 1960](https://doi.org/10.1007/bf02684746), *Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Oka 1950](https://doi.org/10.24033/bsmf.1408), *Sur les fonctions analytiques de plusieurs variables. VII. Sur quelques notions arithmétiques*


### Convergent Weierstrass Formal Group Evaluation and Height-Two Morava Stabilizer Bridge

`PaperLib.AlgebraicGeometry.Analytification.FormalEvalStabilizerInterop.FormalStabilizerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/FormalEvalStabilizerInterop/FormalStabilizerBridge.lean) · 47 public theorems · 4 definitions · 996 lines

This module bridges convergent evaluations of the formal group law of a Weierstrass curve over a complete Hausdorff linearly topologized commutative ring with the topologically nilpotent point functor of formal groups and the height-two Morava stabilizer algebra.

**Main Results**

- `formalAddEval_comm_assoc_unit`: bundles commutativity, associativity, two-sided identity, two-sided inverse, and closure under `PowerSeries.HasEval` for `WeierstrassCurve.formalAddEval`.
- `formalSlopeEval_secant_compat`, `formalThirdRootEval_line_and_add_compat`, and `formalWEval_formalUEval_unit_compat`: secant-line, third-root, and `w`/`u` unit relations on convergent parameters.
- `formalInverseDenomEval_unit_of_mem_adicIdeal` and `formalInverseDenomEval_unit_on_maxIdeal`: adic-ideal and local-ring maximal-ideal unit criteria for `formalInverseDenomEval` and `formalUEval`, together with ideal congruence modulo `I` and `IsLocalRing.maximalIdeal O`.
- `topNilpotentPoint_val_add_eq_formalAddEval`, `topNilpotentPoint_val_neg_eq_formalInverseEval`, `formalGroupPointEquivIdealPointSubgroup`, and `formalGroupPoints_topnilpotent_addGroup`: exact evaluation identification and canonical `AddEquiv` between `WeierstrassCurve.FormalGroupPoint` and `(W.formalGroup).idealPointSubgroup`, plus filtration compatibility.
- `heightTwoStabilizer_sigmaNorm_mult`, `sigmaNormUnitsHom`, `heightTwoStabilizerRdetUnitsHom`, `heightTwoStabilizer_isUnit_of_mem_maximalIdeal`, and `heightTwoStabilizer_isUnit_of_formalInverseDenomEval_on_maxIdeal`: multiplicativity of `sigmaNorm`, reduced determinant `rdet`, and Cartier matrix determinant, unit-group homomorphisms, and the local-ring bridge from Weierstrass formal inverse denominators to units of the height-two Morava stabilizer algebra.
- Concrete witnesses over Witt vectors `W(𝔽_{p^2})`, the swap involution on `ℤ × ℤ`, and a Weierstrass curve over `ZMod 4` with maximal nilpotent adic ideal `(2)`.
- All proofs depend only on standard Lean axioms.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; [Lubin & Tate 1966](https://doi.org/10.24033/bsmf.1633), *Formal moduli for one-parameter formal Lie groups*


### Holomorphic Lie Group Actions and Analytic Hilbert Quotients

`PaperLib.AlgebraicGeometry.Analytification.HolomorphicQuotients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/HolomorphicQuotients.lean) · 50 public theorems · 23 definitions · 1,344 lines

This module introduces complex Lie group bridges (`ℂˣ` and `GL (Fin n) ℂ`), holomorphic actions of complex Lie groups on complex analytic spaces, invariant opens, invariant sections and the invariant pushforward sheaf `(π_* 𝒪_X)^G`, analytic Hilbert quotients together with their categorical universal property, and two non-degenerate witnesses (the free product quotient `ℂˣ ↷ ℂˣ × ℂ → ℂ` and the non-free orbit-closure collapse `ℂˣ ↷ ℂ → Spec(ℂ)^{an}`), all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.lieGroup_units_complex`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.lieGroup_generalLinearGroup_complex`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.lieGroupInvHom`: canonical complex Lie group bridges.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.HolomorphicGroupAction`, `HolomorphicGroupAction.actIso`, `HolomorphicGroupAction.ofManifoldAction`: holomorphic actions of complex Lie groups on complex analytic spaces and their manifold constructor.
- `HolomorphicGroupAction.IsInvariantOpen`, `HolomorphicGroupAction.actOnSection`, `HolomorphicGroupAction.invariantSubring`, `HolomorphicGroupAction.invariantSubalgebra`, `HolomorphicGroupAction.IsInvariantHom`, `HolomorphicGroupAction.invariantPullback`, `HolomorphicGroupAction.invariantPushforwardSheaf`, `HolomorphicGroupAction.toInvariantPushforward`: invariant sections and the invariant pushforward sheaf `(π_* 𝒪_X)^G`.
- `HolomorphicGroupAction.IsAnalyticHilbertQuotient`, `HolomorphicGroupAction.IsAnalyticHilbertQuotient.isIso_toInvariantPushforward`, `HolomorphicGroupAction.IsAnalyticHilbertQuotient.existsUnique_desc`: analytic Hilbert quotients and their universal property for `G`-invariant holomorphic morphisms into Hausdorff targets.
- `unitsProdAction`, `unitsProdProj`, `isAnalyticHilbertQuotient_unitsProdProj`, `unitsScalingAction`, `scalingToPoint`, `isAnalyticHilbertQuotient_scalingToPoint`, `orbit_closure_collapse_unitsScaling`: free and non-free analytic Hilbert quotient witnesses.

**Sources**: [Akhiezer 1995](https://doi.org/10.1007/978-3-322-80267-5), *Lie Group Actions in Complex Analysis*; [Grauert & Remmert 2004](https://doi.org/10.1007/978-3-642-18921-0), *Theory of Stein Spaces*; [Heinzner 1991](https://doi.org/10.1007/bf01446594), *Geometric invariant theory on Stein spaces*; [Snow 1982](https://doi.org/10.1007/bf01456830), *Reductive group actions on Stein spaces*


### Affine Comparison Compatibility and Compact Holomorphic Rigidity

`PaperLib.AlgebraicGeometry.Analytification.HolomorphicRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/HolomorphicRigidity.lean) · 24 public theorems · 3 definitions · 510 lines

This module establishes compatibility between the topological analytification of affine space and the locally ringed space analytification comparison morphism on $\mathbb{C}^n$, followed by compact holomorphic rigidity on connected compact boundaryless complex manifolds.

**Main declarations**

- `AlgebraicGeometry.AffineSpace.instIsOverSpecIsoHom`, `AlgebraicGeometry.AffineSpace.instIsOverSpecIsoInv`: `AffineSpace.SpecIso` is an isomorphism over `Spec K`.
- `AlgebraicGeometry.Spec.mvPolynomialAnalytificationEquiv`: canonical bijection `(Spec (.of (MvPolynomial n K))).Analytification K ≃ (n → K)`.
- `AlgebraicGeometry.Spec.mvPolynomialAnalytificationHomeomorph`: canonical homeomorphism `(Spec (.of (MvPolynomial n K))).Analytification K ≃ₜ (n → K)`.
- `AlgebraicGeometry.Spec.mvPolynomialAnalytificationHomeomorph_eq_specIso`: compatibility of `Spec.mvPolynomialAnalytificationHomeomorph` with `AffineSpace.SpecIso` and `AffineSpace.analytificationHomeomorph`.
- `AlgebraicGeometry.Spec.asIdeal_toScheme_analytificationEquivAlgHom_symm`: over a field `K`, `toScheme` sends `Spec.analytificationEquivAlgHom.symm φ` to `RingHom.ker φ.toRingHom`.
- `AlgebraicGeometry.complexAffineSpaceComparison_base_asIdeal`: `(complexAffineSpaceComparison n)` sends `z : Fin n → ℂ` to the prime point with ideal `RingHom.ker (MvPolynomial.eval z)`.
- `AlgebraicGeometry.complexAffineSpaceComparison_base_eq_toScheme`, `AlgebraicGeometry.complexAffineSpaceComparison_base_eq_specIso_toScheme`, `AlgebraicGeometry.specIso_inv_complexAffineSpaceComparison_base_eq_toScheme`: compatibility of `(complexAffineSpaceComparison n).base` with `Scheme.Analytification.toScheme`.
- `AlgebraicGeometry.eq_const_of_mdifferentiable_of_compactSpace`: every holomorphic map `f : M → ℂ` on a connected compact boundaryless complex manifold is constant.
- `AlgebraicGeometry.exists_holomorphicConstSectionHom_eq`: every global holomorphic section on a connected compact boundaryless complex manifold is constant.
- `AlgebraicGeometry.bijective_holomorphicConstSectionHom`, `AlgebraicGeometry.instIsIsoHolomorphicConstSectionHom`: `holomorphicConstSectionHom E M` is bijective and an isomorphism in `CommRingCat`.
- `AlgebraicGeometry.holomorphicGlobalSectionsRingEquiv`: explicit ring isomorphism `ℂ ≃+* (holomorphicLocallyRingedSpace E M).presheaf.obj (op ⊤)`.
- `AlgebraicGeometry.projectiveLine_rigidity_witness`, `AlgebraicGeometry.noncompact_holomorphic_nonconstant_witness`, `AlgebraicGeometry.disconnected_compact_holomorphic_nonconstant_witness`: non-vacuity and sharpness witnesses for compact holomorphic rigidity.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Complex Manifolds as Locally Ringed Spaces and Sheaf Cohomology Comparison

`PaperLib.AlgebraicGeometry.Analytification.HolomorphicSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/HolomorphicSpace.lean) · 42 public theorems · 20 definitions · 1,016 lines

This module equips boundaryless complex manifolds with their canonical structure of locally ringed spaces over $\mathrm{Spec}\,\mathbb{C}$, establishes full faithfulness of the resulting embedding from complex manifolds with holomorphic maps into $\mathbb{C}$-locally ringed spaces, proves the universal property of complex affine space $\mathbb{C}^n$ relative to $\mathrm{Spec}\,\mathbb{C}[T_1, \dots, T_n]$ together with the factorization criterion along ideal quotients via analytic zero loci, and constructs module pullback and the sheaf cohomology comparison homomorphism along any morphism from a locally ringed space to a scheme.

**Main declarations**

- `AlgebraicGeometry.holomorphicLocallyRingedSpace`: a charted space over a complex normed space `E` viewed as a locally ringed space via smooth (hence holomorphic) `ℂ`-valued functions.
- `AlgebraicGeometry.holomorphicToSpecComplex`: the canonical structure morphism `holomorphicLocallyRingedSpace E M ⟶ (Spec (.of ℂ)).toLocallyRingedSpace`.
- `AlgebraicGeometry.complexAffineSpaceComparison`: the comparison morphism from `ℂⁿ` as a complex locally ringed space to `(Spec (.of (MvPolynomial (Fin n) ℂ))).toLocallyRingedSpace`.
- `AlgebraicGeometry.holomorphicLocallyRingedSpaceHomEquiv`: the equivalence between morphisms of complex locally ringed spaces over `Spec ℂ` and holomorphic maps `M → N`.
- `AlgebraicGeometry.complexAffineSpaceUniversalEquiv`: the universal property of `ℂⁿ` among charted spaces over `ℂ` mapping to `Spec ℂ[X₁, …, Xₙ]` over `Spec ℂ`.
- `AlgebraicGeometry.analyticZeroLocus`: the analytic zero locus in `ℂⁿ` of an ideal of `MvPolynomial (Fin n) ℂ`, characterizing factorization through `Spec (R ⧸ I)`.
- `AlgebraicGeometry.modulePullback`: pullback of `𝒪_X`-modules on a scheme `X` along a morphism `ι : Z ⟶ X.toLocallyRingedSpace` in `LocallyRingedSpace`.
- `AlgebraicGeometry.LocallyRingedSpace.Hom.cohomologyComparison`: the additive comparison map from Zariski sheaf cohomology `H^q(X, M)` to sheaf cohomology `H^q(Z, ι^* M)` on `Z`, compatible with module morphisms, global sections in degree `0`, and connecting homomorphisms.
- `AlgebraicGeometry.analyticZeroLocus_nontrivial_witness`, `AlgebraicGeometry.holomorphicLocallyRingedSpaceHomEquiv_nontrivial_witness`, `AlgebraicGeometry.cohomologyComparison_nontrivial_witness`: non-vacuity and non-tautology witnesses for analytic zero loci, full faithfulness, and cohomology comparison.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Analytification of Closed Immersions, Fiber Products, and Separatedness

`PaperLib.AlgebraicGeometry.Analytification.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/Morphism.lean) · 37 public theorems · 8 definitions · 993 lines

Over a `T₁` topological field `K` with continuous ring operations and continuous nonzero inversion, we prove that closed immersions over `Spec K` induce closed embeddings on analytifications, fiber products over `Spec K` commute with analytification up to canonical homeomorphism, separated `Spec K`-schemes have Hausdorff (`T₂`) analytifications, and the affine line with doubled origin `doubledOriginLine K` is locally of finite type, non-separated, and has non-Hausdorff analytification over any nontrivially normed field `K`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.range_analytificationMap_of_isClosedImmersion`: characterizes the image of `i.analytificationMap` for a closed immersion `i` over `Spec K` as the preimage of `Set.range i` under `toScheme`.
- `AlgebraicGeometry.Scheme.Hom.isClosedEmbedding_analytificationMap`: closed immersions over `Spec K` induce closed topological embeddings on analytifications.
- `AlgebraicGeometry.Scheme.instOverPullback`: canonical `Scheme.Over` structure on a fiber product `Limits.pullback f g`.
- `AlgebraicGeometry.Scheme.Analytification.pullbackEquiv`, `AlgebraicGeometry.Scheme.Analytification.pullbackHomeomorph`: canonical bijection and homeomorphism between `(Limits.pullback f g).Analytification K` and the fiber product of `X.Analytification K` and `Y.Analytification K` over `S.Analytification K`.
- `AlgebraicGeometry.Scheme.Analytification.prodOverEquiv`, `AlgebraicGeometry.Scheme.Analytification.prodOverHomeomorph`: canonical bijection and homeomorphism between `(Limits.pullback (X ↘ Spec K) (Y ↘ Spec K)).Analytification K` and `X.Analytification K × Y.Analytification K`.
- `AlgebraicGeometry.Scheme.Hom.isClosed_diagonal_fiber_of_isSeparated`: separated morphisms over `Spec K` have closed relative diagonal on analytifications.
- `AlgebraicGeometry.Scheme.Analytification.instT2SpaceOfIsSeparated`: separated `Spec K`-schemes have Hausdorff (`T₂`) analytifications.
- `AlgebraicGeometry.doubledOriginLine`, `AlgebraicGeometry.instLocallyOfFiniteTypeDoubledOriginLine`, `AlgebraicGeometry.not_isSeparated_doubledOriginLine`, `AlgebraicGeometry.not_t2Space_analytification_doubledOriginLine`: the doubled-origin affine line over `Spec K` is locally of finite type, non-separated, and has non-Hausdorff analytification over any nontrivially normed field `K`.
- `AlgebraicGeometry.t2Space_analytification_affineLine_complex`, `AlgebraicGeometry.not_t2Space_analytification_doubledOriginLine_complex`, `AlgebraicGeometry.nontrivial_analytification_doubledOriginLine_complex`: complex Hausdorffness, non-Hausdorffness, and non-vacuity witnesses.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Non-Archimedean Analytic Maps, $K$-Hyperbolicity, and Irreducibility of Analytic Images

`PaperLib.AlgebraicGeometry.Analytification.NonarchimedeanCurve.AnalyticMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/NonarchimedeanCurve/AnalyticMaps.lean) · 52 public theorems · 5 definitions · 996 lines

For a field `K` and `N : ℕ`, this module first constructs canonical homogeneous coordinate point evaluation `projHomogPoint K N v hv : (projectiveSpace K N).Analytification K` for any tuple `v : Fin (N + 1) → K` with `∃ i, v i ≠ 0`, proves chart independence and projective scaling invariance, and establishes the Zariski vanishing and nonvanishing criteria for homogeneous polynomials `Q ∈ K[X₀, …, Xₙ]`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.projHomogPoint`: homogeneous coordinate point `[v₀ : … : vₙ]` in `(projectiveSpace K N).Analytification K`.
- `PaperLib.AlgebraicGeometry.projectiveSpacePolyBasicOpen`, `PaperLib.AlgebraicGeometry.projectiveSpaceZeroLocus`: Zariski basic open `D₊(Q)` and zero locus `V₊(s)` on `projectiveSpace K N`.
- `PaperLib.AlgebraicGeometry.IsAnalyticMap`, `PaperLib.AlgebraicGeometry.IsKHyperbolic`: non-archimedean analytic maps `K → U.Analytification K` and `K`-hyperbolicity.

**Main results**

- `PaperLib.AlgebraicGeometry.projHomogPoint_eq_chartEmbedding`, `PaperLib.AlgebraicGeometry.projHomogPoint_insertNth_one`, `PaperLib.AlgebraicGeometry.projHomogPoint_eq_iff`, `PaperLib.AlgebraicGeometry.projHomogPoint_smul`, `PaperLib.AlgebraicGeometry.projHomogPoint_congr`: chart independence, chart normalization, scalar equivalence, and congruence for `projHomogPoint`.
- `PaperLib.AlgebraicGeometry.toScheme_projHomogPoint_mem_projectiveSpaceBasicOpen_iff`, `PaperLib.AlgebraicGeometry.toScheme_projHomogPoint_mem_polyBasicOpen_iff`, `PaperLib.AlgebraicGeometry.toScheme_projHomogPoint_mem_zeroLocus_singleton_iff`, `PaperLib.AlgebraicGeometry.toScheme_projHomogPoint_mem_isClosed_iff`: Zariski basic-open, zero-locus, and closed-subset criteria for `projHomogPoint`.
- `PaperLib.AlgebraicGeometry.isAnalyticMap_const`, `PaperLib.AlgebraicGeometry.isAnalyticMap_comp_iff`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.comp`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.comp_affineLinear`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_lift_of_isOpenImmersion`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_lift_of_isClosedImmersion`: permanence and open/closed subscheme lifting for non-archimedean analytic maps.
- `PaperLib.AlgebraicGeometry.isKHyperbolic_iff_analytificationMap_const`, `PaperLib.AlgebraicGeometry.IsKHyperbolic.of_comp`, `PaperLib.AlgebraicGeometry.isKHyperbolic_iso_comp_iff`: characterization of `K`-hyperbolicity for monomorphisms/immersions and inheritance along monomorphisms and isomorphisms over `Spec K`.
- `PaperLib.AlgebraicGeometry.uncountable_of_completeSpace`: uncountability of complete nontrivially normed fields via Baire category.
- `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_forall_toScheme_mem_of_countable_isClosed`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_forall_toScheme_mem_of_isClosed`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_forall_toScheme_mem_closeds`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_forall_toScheme_mem_of_subset_iUnion_isClosed`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.isIrreducible_range_toScheme`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.isIrreducible_closure_range_toScheme`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.exists_mem_irreducibleComponents_subset_closure_range`, `PaperLib.AlgebraicGeometry.IsAnalyticMap.nontrivial_closure_range_toScheme_of_ne`: irreducibility and component containment of Zariski analytic images.
- `PaperLib.AlgebraicGeometry.isKHyperbolic_spec_hom`, `PaperLib.AlgebraicGeometry.not_isKHyperbolic_projectiveSpace_succ`, `PaperLib.AlgebraicGeometry.not_isKHyperbolic_projectiveLine_padic_prime`, `PaperLib.AlgebraicGeometry.not_isKHyperbolic_projectiveLine_padic`, `PaperLib.AlgebraicGeometry.not_isKHyperbolic_projectiveLineChart`, `PaperLib.AlgebraicGeometry.isKHyperbolic_puncturedProjectiveLine`, `PaperLib.AlgebraicGeometry.isKHyperbolic_puncturedProjectiveLine_padicComplex_prime`, `PaperLib.AlgebraicGeometry.isKHyperbolic_puncturedProjectiveLine_padicComplex`: positive and negative `K`-hyperbolicity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves projective chart independence, lifting of non-Archimedean analytic maps to open and closed subschemes, Baire uncountability of complete nontrivially normed fields, and irreducibility of Zariski closures of analytic images. (52 declarations; Cherry 1994; Cherry & Ye 1997; Berkovich 2012)

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Cherry 1994](https://doi.org/10.1007/bf01450493), *Non-Archimedean analytic curves in Abelian varieties*; [Cherry & Ye 1997](https://doi.org/10.1090/s0002-9947-97-01874-6), *Non-Archimedean Nevanlinna theory in several variables and the non-Archimedean Nevanlinna inverse problem*


### Non-Archimedean Entire Power Series, Picard Theory, and Lacunary Independence

`PaperLib.AlgebraicGeometry.Analytification.NonarchimedeanCurve.EntireSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/NonarchimedeanCurve/EntireSeries.lean) · 33 public theorems · 4 definitions · 1,399 lines

This module develops zero-set factorization, Gauss-norm derivative estimates, positive characteristic Frobenius root extraction, and super-lacunary algebraic independence for entire formal power series (`PowerSeries.IsEntire`) over ultrametric normed fields:

**Main declarations**

- `PaperLib.PowerSeries.IsEntire.instAlgebraSubring`, `PaperLib.PowerSeries.IsEntire.evalAtAlgHom`, `PaperLib.PowerSeries.IsEntire.evalFunAlgHom`, `PaperLib.PowerSeries.IsEntire.evalFunAlgHom_injective`
- `PaperLib.PowerSeries.IsEntire.exists_eq_C_of_forall_evalAt_ne_zero`, `PaperLib.PowerSeries.IsEntire.eq_C_constantCoeff_of_forall_evalAt_ne_zero`
- `PaperLib.PowerSeries.IsEntire.exists_eq_C_mul_of_order_taylor_eq`, `PaperLib.PowerSeries.IsEntire.exists_isEntire_order_taylor_eq`, `PaperLib.PowerSeries.IsEntire.exists_isEntire_mul_of_order_taylor_le`, `PaperLib.PowerSeries.IsEntire.exists_mul_forall_exists_evalAt_ne_zero_of_finite`, `PaperLib.PowerSeries.IsEntire.exists_mul_forall_exists_evalAt_ne_zero`
- `PaperLib.PowerSeries.gaussNorm_derivative_le`, `PaperLib.PowerSeries.IsEntire.gaussNorm_derivative_le`, `PaperLib.PowerSeries.IsEntire.derivative_and_gaussNorm_le`, `PaperLib.PowerSeries.IsEntire.eq_zero_of_eventually_gaussNorm_le_div`
- `PaperLib.PowerSeries.coeff_pow_char_of_not_dvd`, `PaperLib.PowerSeries.coeff_pow_char_pow_of_not_dvd`, `PaperLib.PowerSeries.exists_not_exists_eq_pow_char_pow_of_ne_C`, `PaperLib.PowerSeries.IsEntire.exists_pow_char_eq_of_derivative_mul_sub_eq_zero`, `PaperLib.PowerSeries.exists_not_exists_tuple_eq_pow_char_pow_of_ne_C_mul`, `PaperLib.PowerSeries.exists_not_exists_tuple_eq_pow_char_pow_of_evalAt_mul_ne`, `PaperLib.PowerSeries.not_exists_frobenius_tower_of_evalAt_mul_ne`
- `PaperLib.PowerSeries.IsEntire.lacunarySeries`, `PaperLib.PowerSeries.IsEntire.isEntire_lacunarySeries`, `PaperLib.PowerSeries.IsEntire.algebraicIndependent_lacunarySeries_subring`, `PaperLib.PowerSeries.IsEntire.algebraicIndependent_evalAt_lacunarySeries`, `PaperLib.PowerSeries.IsEntire.exists_algebraicIndependent`
- `PaperLib.PowerSeries.isEntire_C_one_padicTwo_and_forall_evalAt_ne_zero`, `PaperLib.PowerSeries.not_exists_eq_pow_two_pow_X_zmodTwo`

**Literature-linked results**

- *theorem, close match* — Proves the non-Archimedean little Picard theorem on the affine line, Weierstrass prescribed-zero factorization, Gauss-norm derivative estimates, positive-characteristic Frobenius root extraction, and algebraic independence of super-lacunary entire series. (33 declarations; Robert 2000; Cherry & Ye 1997; Cherry 1994)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Cherry & Ye 1997](https://doi.org/10.1090/s0002-9947-97-01874-6), *Non-Archimedean Nevanlinna theory in several variables and the non-Archimedean Nevanlinna inverse problem*; [Cherry 1994](https://doi.org/10.1007/bf01450493), *Non-Archimedean analytic curves in Abelian varieties*


### Compactness and Hausdorffness of Analytifications of Projective Schemes

`PaperLib.AlgebraicGeometry.Analytification.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/Projective.lean) · 15 public theorems · 4 definitions · 427 lines

Over a proper nontrivially normed field `K` (such as `ℂ`, `ℝ`, or a nonarchimedean local field), this module proves that the analytification `X.Analytification K` of any projective `K`-scheme `X` (`Scheme.IsProjectiveOver K (X := X)`) is compact and Hausdorff (`T₂`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Analytification.instIsEmptyOfIsEmpty`: emptiness of `X.Analytification K` for an empty `K`-scheme `X` over a nontrivial commutative ring `K`.
- `AlgebraicGeometry.instIsEmptyProjSymmetricAlgebraOfSubsingleton`: emptiness of `Proj (Sym_R M)` for a subsingleton `R`-module `M`.
- `AlgebraicGeometry.instCompactSpaceProjSymmetricAlgebraAnalytification`: compactness of `(Proj (Sym_K M)).Analytification K` for a finite `K`-module `M` over a proper nontrivially normed field `K`.
- `AlgebraicGeometry.Scheme.Analytification.instCompactSpaceOfIsProjectiveOver`: compactness of `X.Analytification K` for any projective `K`-scheme `X` over a proper nontrivially normed field `K`.
- `AlgebraicGeometry.Scheme.Analytification.t2Space_of_isProjectiveOver`: Hausdorffness of `X.Analytification K` for any projective `K`-scheme `X` over a `T₁` topological field `K` with continuous ring operations and continuous nonzero inversion.
- `AlgebraicGeometry.Scheme.Analytification.compactSpace_and_t2Space_of_isProjectiveOver`: combined compactness and Hausdorffness of `X.Analytification K` for projective `K`-schemes over proper nontrivially normed fields.
- `AlgebraicGeometry.projQuotientGradingι`: canonical closed immersion `Proj I.quotientGrading ⟶ projectiveSpace K n` over `Spec K`.
- `AlgebraicGeometry.instIsClosedImmersionProjQuotientGradingι`: `projQuotientGradingι I` is a closed immersion.
- `AlgebraicGeometry.instIsOverProjQuotientGradingι`: `projQuotientGradingι I` is a morphism over `Spec K`.
- `AlgebraicGeometry.projQuotientGradingι_preimage_projectiveSpaceBasicOpen`: preimage of the `i`-th standard affine open `projectiveSpaceBasicOpen K n i` along `projQuotientGradingι I`.
- `AlgebraicGeometry.instIsProjectiveOverProjQuotientGrading`: projectivity of `Proj I.quotientGrading` over any commutative ring `K`.
- `AlgebraicGeometry.isClosedEmbedding_analytificationMap_projQuotientGradingι`: closed topological embedding induced by `projQuotientGradingι I` on analytifications.
- `AlgebraicGeometry.instCompactSpaceProjQuotientGradingAnalytification`: compactness of `(Proj I.quotientGrading).Analytification K` over a proper nontrivially normed field `K`.
- `AlgebraicGeometry.t2Space_projQuotientGradingAnalytification`: Hausdorffness of `(Proj I.quotientGrading).Analytification K` over a `T₁` topological field `K` with continuous ring operations and continuous nonzero inversion.
- `AlgebraicGeometry.projConicIdeal`: homogeneous ideal `(Z₁ Z₀ - Z₂²)` of the standard plane conic in `ℙ²_K`.
- `AlgebraicGeometry.nontrivial_analytification_conic_complex`, `AlgebraicGeometry.compactSpace_and_t2Space_analytification_conic_complex`, `AlgebraicGeometry.not_isProjectiveOver_affineLine_complex`: complex conic compactness/Hausdorff witnesses and non-projectivity of the complex affine line.
- `AlgebraicGeometry.nontrivial_analytification_conic_real`, `AlgebraicGeometry.compactSpace_and_t2Space_analytification_conic_real`, `AlgebraicGeometry.not_isProjectiveOver_affineLine_real`: real conic compactness/Hausdorff witnesses and non-projectivity of the real affine line.
- `AlgebraicGeometry.nontrivial_analytification_projSymmetricAlgebra_real`, `AlgebraicGeometry.compactSpace_and_t2Space_projSymmetricAlgebra_real`, `AlgebraicGeometry.isEmpty_analytification_projSymmetricAlgebra_punit_complex`: real and empty complex `Proj (Sym_K M)` witnesses.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Analytification of Projective Space and Polydisc Compactness

`PaperLib.AlgebraicGeometry.Analytification.ProjectiveSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/ProjectiveSpace.lean) · 28 public theorems · 18 definitions · 969 lines

For a commutative ring `K` and `n : ℕ`, this module defines projective `n`-space `projectiveSpace K n` as `Proj (K[Z₀, …, Zₙ] ⧸ ⊥)` over `Spec K`, constructs the `n + 1` standard affine charts `projectiveSpaceBasicOpen K n i` (`D₊(Zᵢ)`) with dehomogenization isomorphisms onto `Spec K[Y₀, …, Yₙ₋₁]`, and identifies `Proj (Sym_K M) ≅ projectiveSpace K n` over `Spec K` for any `K`-module `M` equipped with a `(Fin (n + 1))`-indexed basis.

**Main declarations**

- `AlgebraicGeometry.projectiveSpace`: projective `n`-space over `Spec K`.
- `AlgebraicGeometry.projSymmetricAlgebraIsoProjectiveSpace`: isomorphism `Proj (Sym_K M) ≅ projectiveSpace K n` over `Spec K` induced by a `Fin (n + 1)`-basis of `M`.
- `AlgebraicGeometry.projectiveSpaceBasicOpen`: the `i`-th standard affine open `D₊(Zᵢ)`.
- `AlgebraicGeometry.projectiveSpaceChartι`: open immersion of the `i`-th standard affine chart.
- `AlgebraicGeometry.projectiveSpaceChartIsoSpec`: dehomogenization isomorphism onto `Spec (MvPolynomial (Fin n) K)` over `Spec K`.
- `AlgebraicGeometry.projectiveSpaceChartAnalytificationHomeomorph`: homeomorphism from the `i`-th chart analytification onto `Fin n → K`.
- `AlgebraicGeometry.projectiveSpaceChartEmbedding`: the `i`-th standard chart embedding `(Fin n → K) → (projectiveSpace K n).Analytification K`.
- `AlgebraicGeometry.iUnion_range_projectiveSpaceChartEmbedding`: the `n + 1` chart images cover `(projectiveSpace K n).Analytification K` over a field `K`.
- `AlgebraicGeometry.projectiveSpaceChartEmbedding_eq_iff`: homogeneous-ratio overlap criterion for equality of chart points over a field `K`.
- `AlgebraicGeometry.complexProjectiveSpaceAnalytificationHomeomorph`: canonical homeomorphism `(projectiveSpace ℂ n).Analytification ℂ ≃ₜ TauCeti.ComplexProjectiveSpace n`.
- `AlgebraicGeometry.projectiveSpace_covered_by_unitPolydiscs`: unit polydisc cover of `(projectiveSpace K n).Analytification K` over a nontrivially normed field `K`.
- `AlgebraicGeometry.instCompactSpaceProjectiveSpaceAnalytification`: compactness of `(projectiveSpace K n).Analytification K` over a proper nontrivially normed field `K`.
- `AlgebraicGeometry.subsingleton_analytification_projectiveSpace_zero_complex`: witness that `(projectiveSpace ℂ 0).Analytification ℂ` is a subsingleton.
- `AlgebraicGeometry.nontrivial_analytification_projectiveLine_complex`: witness that `(projectiveSpace ℂ 1).Analytification ℂ` is nontrivial.
- `AlgebraicGeometry.compactSpace_analytification_projectiveLine_complex`: witness that `(projectiveSpace ℂ 1).Analytification ℂ` is compact.
- `AlgebraicGeometry.t2Space_analytification_projectiveLine_complex`: witness that `(projectiveSpace ℂ 1).Analytification ℂ` is Hausdorff.
- `AlgebraicGeometry.pathConnectedSpace_analytification_projectiveLine_complex`: witness that `(projectiveSpace ℂ 1).Analytification ℂ` is path-connected.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Huybrechts 2004](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Serre 1956](https://doi.org/10.5802/aif.59), *Géométrie algébrique et géométrie analytique*


### Topological Properness of Analytifications of Proper Morphisms

`PaperLib.AlgebraicGeometry.Analytification.Proper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/Proper.lean) · 5 public theorems · 4 definitions · 767 lines

Over an algebraically closed proper nontrivially normed field `K` (in particular `K = ℂ`), this module proves Grothendieck's properness theorem for analytification (SGA 1, Exposé XII, Proposition 3.2) unconditionally under standard Lean axioms: every proper morphism `f : X ⟶ Y` between schemes locally of finite type over `Spec K` induces a topologically proper continuous map `f.analytificationMap : X.Analytification K → Y.Analytification K`.

**Main results**

- `PaperLib.AlgebraicGeometry.isProperMap_analytificationMap_projectiveSpace`: properness of the analytification of `projectiveSpace R n ↘ Spec R` over a proper nontrivially normed field `K`.
- `PaperLib.AlgebraicGeometry.isProperMap_analytificationMap_projQuotientGrading`: properness of the analytification of `Proj I.quotientGrading ↘ Spec R` for every homogeneous ideal `I`.
- `PaperLib.AlgebraicGeometry.surjective_analytificationMap_of_surjective`: surjective morphisms between schemes locally of finite type over an algebraically closed field `K` induce surjective maps on `K`-point analytifications.
- `PaperLib.AlgebraicGeometry.isProperMap_analytificationMap_of_isProper`: Grothendieck's properness theorem for analytification (SGA 1, Exposé XII, Proposition 3.2) under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.compactSpace_analytification_of_isProper`: compactness and Hausdorffness of `X.Analytification K` for every proper scheme `X` over `Spec K`.

**Literature-linked results**

- *theorem, close match* — Proves Grothendieck's properness theorem for analytification (SGA 1, Exp. XII, Prop. 3.2) unconditionally under standard Lean axioms, together with relative projective properness, surjectivity on closed K-points, and compactness/Hausdorffness of proper K-scheme analytifications. (5 declarations; Grothendieck & Raynaud 1971)

**Sources**: [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Stein Complex Analytic Spaces and Cartan's Theorems A and B

`PaperLib.AlgebraicGeometry.Analytification.SteinSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Analytification/SteinSpaces.lean) · 35 public theorems · 17 definitions · 1,491 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module develops the theory of Stein complex analytic spaces on `ComplexAnalyticSpace`, proves unconditional base cases, one-dimensional Oka coherence, and projective sharpness witnesses under standard Lean axioms, and states Cartan's Theorems A and B together with their cohomological consequences.

**Megatheorems (literature results taken as axioms)**

- `cartan_theorem_b` — Cartan's Theorem B [Grauert & Remmert 2004; Gunning & Rossi 2009]

**Main declarations**

- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.holomorphicHull`, `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.IsSteinSpace`: holomorphic hull, Stein complex analytic spaces, bridges to `AlgebraicGeometry.IsSteinManifold`, closure under closed analytic subspaces, local model examples, and compactness / Hartogs obstructions.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.cartan_theorem_a_subsingleton`, `cartan_theorem_b_subsingleton`, `isOkaCoherent_holomorphic_complex`, `isOkaCoherent_projectiveLine`, `not_cartan_a_projectiveLine_pointIdeal`: unconditional subsingleton base cases and `ℂℙ¹` sharpness under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.ComplexAnalyticSpace.cartan_theorem_a`, `cartan_theorem_b`, `surjective_globalSections_of_shortExact_of_isSteinSpace`, `surjective_subspace_globalSections_of_isSteinSpace`: Cartan's Theorems A and B and global-section exactness on Stein spaces.

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Fischer 1976](https://doi.org/10.1007/bfb0080338), *Complex Analytic Geometry*; [Grauert & Remmert 2004](https://doi.org/10.1007/978-3-642-18921-0), *Theory of Stein Spaces*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Oka 1950](https://doi.org/10.24033/bsmf.1408), *Sur les fonctions analytiques de plusieurs variables. VII. Sur quelques notions arithmétiques*


