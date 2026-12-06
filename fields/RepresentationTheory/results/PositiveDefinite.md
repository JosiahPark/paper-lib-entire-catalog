# Positive Definite

Area `PaperLib.RepresentationTheory.PositiveDefinite` of DeepMind's PaperLib: 10 modules, 594 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 50 | Krein's Inequality, Schur Product Theorem, and Positive-Type Domination |
| `Commutant` | 82 | Equivariant Representation Commutants and the GNS Radon–Nikodym Correspondence |
| `Defs` | 89 | Functions of Positive Type on Groups and Cyclic Unitary GNS Triples |
| `FactorRepresentation` | 55 | Equivariant Commutant Criteria and Factor Unitary Representations |
| `GroupAlgebraState` | 76 | Tracial States on the Complex Group $*$-Algebra and the Thoma Character Bridge |
| `InvariantCharacter` | 62 | Automorphism-Invariant Group Traces and Thoma Characters |
| `NormalRestriction` | 16 | Projective-Kernel Center Containment, Intertwined Pullbacks, and Normal-Subgroup Restriction |
| `ProductCharacter` | 27 | Character Factorization on Binary and Finite Indexed Direct Product Groups |
| `ProductTrace` | 54 | Tensor-Product Traces and Slice Factorization on Direct Product Groups |
| `TraceKernelQuotient` | 83 | Kernels, Projective Kernels, and Quotient Pullbacks of Group Traces |

### Krein's Inequality, Schur Product Theorem, and Positive-Type Domination

`PaperLib.RepresentationTheory.PositiveDefinite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/Basic.lean) · 50 public theorems · 4 definitions · 819 lines

This module develops Krein's increment inequality and multiplicative kernel rigidity for functions of positive type on groups, Bessel pairwise-orthogonal vanishing, the Hadamard–Schur pointwise product theorem and pointwise powers, convex-cone and subgroup-extension closure properties, the partial-order structure of positive-type domination $\psi \ll \varphi$, and concrete non-constant Dirac witnesses and normalized Hermitian counterexamples on $\mathbb{Z}$ and $\mathbb{Z}/3\mathbb{Z}$.

**Main declarations**

- `Group.IsPositiveType.krein_ineq`: Krein's inequality $\|\varphi(x) - \varphi(y)\|^2 \le 2\,\mathrm{Re}\,\varphi(1)(\mathrm{Re}\,\varphi(1) - \mathrm{Re}\,\varphi(x^{-1} y))$.
- `Group.IsPositiveType.eq_zero_of_pairwise_orthog`: Bessel pairwise-orthogonal vanishing for sequences along which $\varphi(x_m^{-1} x_n) = 0$ ($n \ne m$) and $\|\varphi(x_n)\| = \|\varphi(x_0)\|$.
- `Group.posTypeMatrix_mul`, `Group.IsPositiveType.mul`, `Group.IsPositiveType.pow`: Hadamard–Schur product theorem for pointwise products $\varphi_1 \cdot \varphi_2$ and pointwise powers $\varphi^k$.
- `Group.IsPositiveType.trivialExtension`, `Subgroup.isPositiveType_trivialExtension_iff`, `Group.IsPositiveType.diracIndicator`: positive definiteness of trivial extensions from subgroups and of the Dirac indicator.
- `Group.IsPositiveTypeDominated.antisymm`, `Group.IsPositiveTypeDominated.re_one_eq_iff`: partial-order antisymmetry and identity-equality rigidity of positive-type domination.
- `Group.altSignZMod3`, `Group.not_isPositiveType_altSignZMod3`: normalized Hermitian bounded counterexample on $\mathrm{Multiplicative}(\mathbb{Z}/3\mathbb{Z})$ failing positive definiteness.

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*


### Equivariant Representation Commutants and the GNS Radon–Nikodym Correspondence

`PaperLib.RepresentationTheory.PositiveDefinite.Commutant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/Commutant.lean) · 82 public theorems · 14 definitions · 896 lines

This module develops formal orbit linear combination maps, diagonal vector matrix coefficients, representation commutants $\pi(\Gamma)'$, bicommutants $\pi(\Gamma)''$, and von Neumann centers $Z(\pi(\Gamma)'') = \pi(\Gamma)'' \cap \pi(\Gamma)'$ for continuous complex representations, along with intertwining unitary equivalences, automorphism-twisted triples, equivariant unitaries $U_g$, equivariant commutants $\mathcal{M}_\varphi'$, commutant matrix coefficients $\psi_A$, and the Loewner-interval Gelfand–Naimark–Segal (GNS) Radon–Nikodym bijection for cyclic unitary group GNS triples.

**Main declarations**

- `ContRepresentation.orbitLinearCombination`, `ContRepresentation.diagMatrixCoeff`: formal $\mathbb{C}$-linear orbit map $(\Gamma \to_0 \mathbb{C}) \to_{\mathbb{C}} E$ and discrete diagonal matrix coefficient $\gamma \mapsto \langle v, \pi(\gamma) v \rangle_{\mathbb{C}}$.
- `ContRepresentation.commutant`, `ContRepresentation.bicommutant`, `ContRepresentation.vonNeumannCenter`: representation commutant $\pi(\Gamma)'$, bicommutant $\pi(\Gamma)''$, and von Neumann center $Z(\pi(\Gamma)'') = \pi(\Gamma)'' \cap \pi(\Gamma)'$.
- `Group.GNSTriple.intertwiningEquiv`, `Group.GNSTriple.twist`, `Group.GNSTriple.equivariantUnitary`, `Group.GNSTriple.equivariantUnitaryCLM`, `Group.GNSTriple.equivariantCommutant`: canonical GNS intertwiners, $g$-twisted triples, equivariant unitaries $U_g$, and the equivariant commutant $\mathcal{M}_\varphi'$.
- `Group.GNSTriple.commutantMatrixCoeff`, `Group.GNSTriple.radonNikodymIntertwiner`, `Group.GNSTriple.radonNikodymOp`, `Group.GNSTriple.commutantIntervalEquivDominated`, `Group.GNSTriple.existsUnique_commutant_of_dominated`: commutant matrix coefficients, the contracting intertwiner into `TauCeti`'s Kolmogorov GNS space, $A_\psi = J_\psi^\dagger J_\psi$, and the bijection between $\{A \in \pi(\Gamma)' \mid 0 \le A \le 1\}$ and dominated functions.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*


### Functions of Positive Type on Groups and Cyclic Unitary GNS Triples

`PaperLib.RepresentationTheory.PositiveDefinite.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/Defs.lean) · 89 public theorems · 12 definitions · 966 lines

This module develops complex-valued functions of positive type (positive-definite functions) on arbitrary groups, the positive-type domination relation $\psi \ll \varphi$, Toeplitz–Gram matrices, automorphism invariance, trivial extensions from subgroups, the Dirac indicator function, Hermitian symmetry and the Cauchy–Schwarz supremum bound, the Toeplitz–Gram `Matrix.PosSemidef` characterizations, and cyclic unitary group Gelfand–Naimark–Segal (GNS) triples bridged directly to `TauCeti`'s Kolmogorov GNS representation.

**Main declarations**

- `Group.IsPositiveType`: predicate that $\varphi : \Gamma \to \mathbb{C}$ has real nonnegative finite Hermitian quadratic forms $\sum_{i,j} c_i \overline{c_j}\,\varphi(g_j^{-1} g_i)$.
- `Group.IsPositiveTypeDominated`: positive-type domination $\psi \ll \varphi$, defined by `Group.IsPositiveType (φ - ψ)`.
- `Group.posTypeMatrix`: the Toeplitz–Gram matrix $M(\varphi, g)_{i,j} = \varphi(g_i^{-1} g_j)$.
- `Group.diracIndicator`: the Dirac indicator function $\delta_1 : G \to \alpha$ at $1 \in G$.
- `Group.IsAutInvariant`: invariance $\varphi(g \cdot \gamma) = \varphi(\gamma)$ under an action by group automorphisms.
- `Subgroup.trivialExtension`: extension by zero $\widetilde{\psi} : \Gamma \to \mathbb{C}$ of a function $\psi : H \to \mathbb{C}$ on a subgroup $H \le \Gamma$.
- `Group.IsPositiveType.map_inv_eq_star`, `Group.IsPositiveType.norm_le_re_one`: Hermitian symmetry $\varphi(\gamma^{-1}) = \overline{\varphi(\gamma)}$ and Cauchy–Schwarz supremum bound $\|\varphi(\gamma)\| \le \mathrm{Re}\,\varphi(1)$.
- `Group.isPositiveType_iff_posSemidef`, `Group.isPositiveType_iff_posSemidef_inv_mul`, `Group.isPositiveType_iff_exists_isUnitary`: Toeplitz–Gram `Matrix.PosSemidef` and unitary matrix coefficient characterizations.
- `Group.GNSTriple`, `Group.IsPositiveType.gnsSpace`, `Group.IsPositiveType.gnsTriple`, `Group.nonempty_gnsTriple_iff`: cyclic unitary group GNS triples and canonical existence on `TauCeti`'s Kolmogorov GNS Hilbert space.

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Equivariant Commutant Criteria and Factor Unitary Representations

`PaperLib.RepresentationTheory.PositiveDefinite.FactorRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/FactorRepresentation.lean) · 55 public theorems · 6 definitions · 896 lines

This module establishes the equivariant Gelfand–Naimark–Segal (GNS) Radon–Nikodym bijection for automorphism-invariant functions of positive type, characterizes extremal automorphism-invariant characters $\varphi \in \mathrm{Char}(\Gamma, G)$ by scalarity of $\mathcal{M}_\varphi'$ (deducing unimodularity on $G$-fixed central elements), and develops the tracial vector state, right-translation commutant operators, Tomita modular conjugation $J_\varphi$, the von Neumann center identity $\mathcal{M}_\varphi' = Z(\pi(\Gamma)'')$, the factor representation criterion for Thoma group characters $\varphi \in \mathrm{Char}(\Gamma)$, and factor and non-factor unitary representation witnesses on arbitrary nontrivial groups.

**Main declarations**

- `ContRepresentation.IsFactor`: predicate that $Z(\pi(\Gamma)'')$ consists solely of complex scalar multiples of the identity operator.
- `Group.GNSTriple.mem_equivariantCommutant_iff_isAutInvariant`, `Group.GNSTriple.equivariantCommutantIntervalEquivDominated`, `Group.GNSTriple.existsUnique_equivariantCommutant_of_dominated`: $G$-invariance criterion for $\mathcal{M}_\varphi'$ and the equivariant Loewner-interval Radon–Nikodym bijection.
- `Group.GNSTriple.isInvariantCharacter_iff_equivariantCommutant_eq_range`, `Group.IsInvariantCharacter.norm_eq_one_of_mem_center`, `Group.IsGroupCharacter.norm_eq_one_of_mem_center`: scalarity criterion for $\mathrm{Char}(\Gamma, G)$ and unimodularity on central elements.
- `Group.GNSTriple.rightTranslation`, `Group.GNSTriple.modularConjugation`, `Group.GNSTriple.innerPositiveLinearMap_ξ_adjoint_comp_self_eq_zero_iff`, `Group.GNSTriple.equivariantCommutant_eq_vonNeumannCenter`, `Group.GNSTriple.isGroupCharacter_iff_isFactor`: right translations, modular conjugation $J_\varphi$, faithfulness on $\pi(\Gamma)''$, center identity, and factor criterion.
- `Group.midpointGroupTrace`, `ContRepresentation.exists_isUnitary_isFactor`, `ContRepresentation.exists_isUnitary_not_isFactor`: midpoint group trace and existence of factor and non-factor unitary representations on nontrivial groups.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


### Tracial States on the Complex Group $*$-Algebra and the Thoma Character Bridge

`PaperLib.RepresentationTheory.PositiveDefinite.GroupAlgebraState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/GroupAlgebraState.lean) · 76 public theorems · 11 definitions · 799 lines

This module develops the canonical $\mathbb{C}$-linear isomorphism between complex-valued functions $\Gamma \to \mathbb{C}$ on a group $\Gamma$ and linear functionals on the complex group algebra $\mathbb{C}[\Gamma] = \mathrm{MonoidAlgebra}\,\mathbb{C}\,\Gamma$, the conjugate-linear anti-multiplicative group $*$-involution on $\mathbb{C}[\Gamma]$, positive linear functionals, algebraic states, and tracial states on $\mathbb{C}[\Gamma]$, their complex-order positivity, Hermitian symmetry, and Cauchy–Schwarz bounds, and the canonical convex and extreme-point bijections identifying tracial states and extremal tracial states on $\mathbb{C}[\Gamma]$ with group traces $\mathrm{Tr}(\Gamma)$ and Thoma characters $\mathrm{Char}(\Gamma)$.

**Main declarations**

- `MonoidAlgebra.groupLinear`, `MonoidAlgebra.groupRestrict`, `MonoidAlgebra.groupLinearEquiv`: canonical $\mathbb{C}$-linear extension $\widetilde{\varphi}$, basis restriction $\tau \mapsto (\gamma \mapsto \tau(\delta_\gamma))$, and $\mathbb{C}$-linear isomorphism between $\Gamma \to \mathbb{C}$ and $\mathbb{C}[\Gamma] \to_{\ell}[\mathbb{C}] \mathbb{C}$.
- `MonoidAlgebra.groupStar`, `MonoidAlgebra.groupStarRing`, `MonoidAlgebra.groupStarModule`: conjugate-linear anti-multiplicative $*$-involution $(\sum_\gamma c_\gamma \delta_\gamma)^* = \sum_\gamma \overline{c_\gamma}\,\delta_{\gamma^{-1}}$ making $\mathbb{C}[\Gamma]$ a $*$-algebra over $\mathbb{C}$ (scoped to `MonoidAlgebra`).
- `MonoidAlgebra.IsPositiveFunctional`, `MonoidAlgebra.IsState`, `MonoidAlgebra.IsTracialState`, `MonoidAlgebra.tracialStateSet`: positive functionals, normalized states, and tracial states on $\mathbb{C}[\Gamma]$.
- `MonoidAlgebra.isPositiveFunctional_iff_nonneg`, `MonoidAlgebra.IsPositiveFunctional.map_star_mul_symm`, `MonoidAlgebra.IsPositiveFunctional.norm_map_star_mul_sq_le`: complex-order positivity characterization, Hermitian symmetry $\tau(a^* b) = \overline{\tau(b^* a)}$, and the Cauchy–Schwarz inequality $\|\tau(a^* b)\|^2 \le \mathrm{Re}\,\tau(a^* a)\,\mathrm{Re}\,\tau(b^* b)$ bridged from `TauCeti.Analysis.StarAlgebra.CauchySchwarz`.
- `MonoidAlgebra.isPositiveFunctional_groupLinear_iff`, `MonoidAlgebra.isState_groupLinear_iff`, `MonoidAlgebra.isTracialState_groupLinear_iff`, `MonoidAlgebra.convex_tracialStateSet`, `MonoidAlgebra.tracialStateEquiv`, `MonoidAlgebra.extremalTracialStateEquiv`: bridges to `Group.IsPositiveType`, `Group.IsGroupTrace`, and `Group.IsGroupCharacter`, convexity of $\mathrm{TS}(\mathbb{C}[\Gamma])$, and canonical bijections with $\mathrm{Tr}(\Gamma)$ and $\mathrm{Char}(\Gamma)$.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


### Automorphism-Invariant Group Traces and Thoma Characters

`PaperLib.RepresentationTheory.PositiveDefinite.InvariantCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/InvariantCharacter.lean) · 62 public theorems · 9 definitions · 724 lines

This module develops automorphism-invariant traces $\mathrm{Tr}(\Gamma, G)$ and extreme-point characters $\mathrm{Char}(\Gamma, G)$ for a group $G$ acting on $\Gamma$ by group automorphisms, as well as conjugation-invariant group traces $\mathrm{Tr}(\Gamma)$ and Thoma characters $\mathrm{Char}(\Gamma)$, together with their convexity, orbit-orthogonality vanishing, and domination-proportionality characterizations, the canonical Dirac trace, quadratic $\pm 1$-valued group characters, and concrete non-constant witnesses on the non-abelian symmetric group $S_3 = \mathrm{Equiv.Perm}(\mathrm{Fin}\,3)$.

**Main declarations**

- `Group.IsInvariantTrace`, `Group.invariantTraceSet`: $G$-invariant normalized positive-type functions on $\Gamma$ and their set $\mathrm{Tr}(\Gamma, G)$.
- `Group.IsInvariantCharacter`, `Group.invariantCharacterSet`, `Group.convex_invariantTraceSet`, `Group.isInvariantCharacter_iff_dominated_proportional`: $\mathbb{R}$-extreme points $\mathrm{Char}(\Gamma, G)$ of $\mathrm{Tr}(\Gamma, G)$, convexity of $\mathrm{Tr}(\Gamma, G)$, and the domination-proportionality characterization.
- `Group.IsGroupTrace`, `Group.groupTraceSet`, `Group.IsGroupCharacter`, `Group.groupCharacterSet`: conjugation-invariant group traces $\mathrm{Tr}(\Gamma)$ and Thoma characters $\mathrm{Char}(\Gamma)$.
- `Group.IsInvariantTrace.diracIndicator`, `Group.isGroupTrace_diracIndicator`, `Group.isInvariantCharacter_intUnitsHom`, `Group.isGroupCharacter_intUnitsHom`, `Group.permSignChar`: canonical Dirac traces, $\pm 1$-valued Thoma characters, and the alternating sign character on $\mathrm{Equiv.Perm}(\mathrm{Fin}\,3)$.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*; [Thoma 1964](https://doi.org/10.1007/bf01114877), *Die unzerlegbaren, positiv-definiten Klassenfunktionen der abzählbar unendlichen, symmetrischen Gruppe*


### Projective-Kernel Center Containment, Intertwined Pullbacks, and Normal-Subgroup Restriction

`PaperLib.RepresentationTheory.PositiveDefinite.NormalRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/NormalRestriction.lean) · 16 public theorems · 0 definitions · 472 lines

This module deduces projective-kernel containment of $G$-fixed central elements for extremal automorphism-invariant characters and $Z(\Gamma) \le P_\varphi$ for Thoma group characters, proves that conjugation-fixed vectors in any cyclic unitary group GNS triple of a Thoma character lie in $\mathbb{C}\xi$, establishes invariance and extremality of character pullbacks along group homomorphisms intertwined with automorphism actions, and derives normal-subgroup restriction $\psi|_N \in \mathrm{Char}(N, \mathrm{ConjAct}\,\Gamma)$ and binary product coordinate-marginal character theorems.

**Main declarations**

- `Group.IsInvariantCharacter.mem_posTypeProjKernel_of_mem_center`, `Group.IsGroupCharacter.center_le_posTypeProjKernel`: $G$-fixed central elements lie in the projective kernel $P_\varphi$ of $\varphi \in \mathrm{Char}(\Gamma, G)$, and $Z(\Gamma) \le P_\varphi$ for every $\varphi \in \mathrm{Char}(\Gamma)$.
- `Group.GNSTriple.exists_smul_ξ_of_equivariantUnitary_fixed`: in any cyclic unitary group GNS triple $T = (\pi, \xi)$ of $\psi \in \mathrm{Char}(\Gamma)$, every vector fixed by all conjugation unitaries $U_g$ ($g \in \mathrm{ConjAct}\,\Gamma$) is a scalar multiple of $\xi$.
- `Group.IsGroupTrace.comp_monoidHom_of_intertwined`, `Group.IsGroupCharacter.comp_monoidHom_of_intertwined`, `Group.comp_monoidHom_mem_invariantCharacterSet_of_intertwined`: pulling back a group trace or Thoma character along a group homomorphism $f : \Lambda \to^* \Gamma$ intertwined with an automorphism action $G \curvearrowright \Lambda$ yields an invariant trace or character in $\mathrm{Char}(\Lambda, G)$.
- `Group.IsGroupTrace.restrict_normal`, `Group.IsGroupCharacter.restrict_normal`, `Group.restrict_normal_mem_invariantCharacterSet`: restricting a group trace or Thoma character $\psi \in \mathrm{Char}(\Gamma)$ to a normal subgroup $N \trianglelefteq \Gamma$ yields an extremal $\mathrm{ConjAct}\,\Gamma$-invariant character on $N$.
- `Group.IsGroupCharacter.fst_marginal`, `Group.IsGroupCharacter.snd_marginal`: coordinate marginal Thoma characters on binary direct product groups $\Gamma_1 \times \Gamma_2$.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


### Character Factorization on Binary and Finite Indexed Direct Product Groups

`PaperLib.RepresentationTheory.PositiveDefinite.ProductCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/ProductCharacter.lean) · 27 public theorems · 6 definitions · 457 lines

This module completes the classification of extremal Thoma group characters on binary direct products $\Gamma_1 \times \Gamma_2$ and finite indexed direct products $\prod_{i \in \iota} \Gamma_i$, establishing that every Thoma character factors uniquely as the tensor product of its coordinate marginal characters, constructing the canonical product equivalences $\mathrm{Char}(\Gamma_1) \times \mathrm{Char}(\Gamma_2) \simeq \mathrm{Char}(\Gamma_1 \times \Gamma_2)$ and $(\forall i : \iota,\; \mathrm{Char}(\Gamma_i)) \simeq \mathrm{Char}(\prod_{i \in \iota} \Gamma_i)$, and deducing the corresponding factorization characterizations along surjective homomorphisms out of direct products.

**Main declarations**

- `Group.eq_prodPosType_of_isGroupCharacter`, `Group.isGroupCharacter_prod_iff`, `Group.isGroupCharacter_prod_iff_exists`: complete marginal tensor-product characterization of $\mathrm{Char}(\Gamma_1 \times \Gamma_2)$.
- `Group.groupCharacterSetProdEquiv`, `Group.isGroupCharacter_of_surjective_prod_iff`: canonical equivalence $\mathrm{Char}(\Gamma_1) \times \mathrm{Char}(\Gamma_2) \simeq \mathrm{Char}(\Gamma_1 \times \Gamma_2)$ and surjective homomorphism pullback factorization.
- `Group.piPosType`, `Group.piMarginal`, `Group.isPositiveType_piPosType`, `Group.isGroupTrace_piPosType`, `Group.isGroupCharacter_piMarginal`: finite indexed tensor-product functions $\Phi(g) = \prod_{i \in \iota} \varphi_i(g_i)$ and coordinate marginals.
- `Group.isGroupCharacter_piPosType`, `Group.eq_piPosType_of_isGroupCharacter`, `Group.isGroupCharacter_pi_iff`, `Group.groupCharacterSetPiEquiv`, `Group.isGroupCharacter_of_surjective_pi_iff`: complete Thoma character factorization and canonical equivalence on finite indexed direct product groups $\prod_{i \in \iota} \Gamma_i$.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Dixmier 1977](https://doi.org/10.1016/s0924-6509(09)x7009-1), *C*-Algebras*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


### Tensor-Product Traces and Slice Factorization on Direct Product Groups

`PaperLib.RepresentationTheory.PositiveDefinite.ProductTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/ProductTrace.lean) · 54 public theorems · 3 definitions · 629 lines

This module develops componentwise automorphism actions on binary direct products, bridges inner conjugation on $\Gamma_1 \times \Gamma_2$ with $\mathrm{ConjAct}\,\Gamma_1 \times \mathrm{ConjAct}\,\Gamma_2$, defines tensor-product functions $\varphi_1 \otimes \varphi_2$ (`Group.prodPosType`) and shifted slices $S_{\psi, \gamma_2, z}$ (`Group.prodSlice`), and proves tensor-product positivity and invariance, marginal restrictions, projective-kernel marginal factorization, positivity and invariance of unit-circle shifted slices, general slice factorization under an extremal marginal, and the extremality equivalence $\varphi_1 \otimes \varphi_2 \in \mathrm{Char}(\Gamma_1 \times \Gamma_2, G_1 \times G_2) \iff \varphi_1 \in \mathrm{Char}(\Gamma_1, G_1) \wedge \varphi_2 \in \mathrm{Char}(\Gamma_2, G_2)$.

**Main declarations**

- `Group.prodMulDistribMulAction`, `Group.isAutInvariant_conjAct_prod_iff`, `Group.isGroupTrace_prod_iff_isInvariantTrace`, `Group.isGroupCharacter_prod_iff_isInvariantCharacter`: scoped componentwise product action (`Group.ProdAction`) and bridges to `ConjAct (Γ₁ × Γ₂)`.
- `Group.prodPosType`, `Group.prodSlice`, `Group.prodSlice_polarization`: tensor-product functions, shifted slices $S_{\psi, \gamma_2, z}$, and the four-phase polarization identity.
- `Group.IsPositiveType.prodPosType`, `Group.IsInvariantTrace.prodPosType`, `Group.IsInvariantTrace.fst_marginal`, `Group.IsInvariantTrace.snd_marginal`, `Group.map_prod_eq_mul_of_mem_posTypeProjKernel_fst`, `Group.map_prod_eq_mul_of_mem_posTypeProjKernel_snd`: tensor-product positivity, trace marginals, and projective-kernel marginal factorization.
- `Group.IsPositiveType.prodSlice`, `Group.eq_fst_marginal_mul_of_dominated`, `Group.eq_snd_marginal_mul_of_dominated`, `Group.isInvariantCharacter_prodPosType_iff`, `Group.isGroupCharacter_prodPosType_iff`: unit-circle slice positivity, general marginal-character slice factorization, and tensor-product character extremality.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


### Kernels, Projective Kernels, and Quotient Pullbacks of Group Traces

`PaperLib.RepresentationTheory.PositiveDefinite.TraceKernelQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PositiveDefinite/TraceKernelQuotient.lean) · 83 public theorems · 15 definitions · 988 lines

This module develops the subgroup, circle-character, automorphism-invariance, and normality structure of the kernel $K_\varphi = \{\gamma \in \Gamma \mid \varphi(\gamma) = 1\}$ and projective kernel $P_\varphi = \{\gamma \in \Gamma \mid \|\varphi(\gamma)\| = 1\}$ of a normalized function $\varphi : \Gamma \to \mathbb{C}$ of positive type, together with the canonical descent and pullback bijections for automorphism-invariant traces $\mathrm{Tr}(\Gamma, G)$, extreme-point characters $\mathrm{Char}(\Gamma, G)$, conjugation-invariant group traces $\mathrm{Tr}(\Gamma)$, and Thoma characters $\mathrm{Char}(\Gamma)$ along normal quotients, surjective group homomorphisms, and equivariant group isomorphisms, as well as concrete kernel witnesses for the Dirac indicator and the alternating sign character on $S_3 = \mathrm{Equiv.Perm}(\mathrm{Fin}\,3)$.

**Main declarations**

- `Group.posTypeKernel`, `Group.posTypeProjKernel`, `Group.posTypeProjKernelCircleHom`: kernel subgroup $K_\varphi$, projective kernel subgroup $P_\varphi$, and the unit-circle character $\varphi|_{P_\varphi} : P_\varphi \to^* \mathbb{S}^1$.
- `Group.IsInvariantTrace.mul_inv_mem_posTypeKernel`, `Group.IsGroupTrace.normal_posTypeKernel`, `Group.IsGroupTrace.normal_posTypeProjKernel`: $G$-invariance and normality of $K_\varphi$ and $P_\varphi$.
- `Group.isGroupTrace_comp_iff`, `Group.isGroupCharacter_comp_iff`, `Group.comp_monoidHom_mem_groupTraceSet`, `Group.restrict_mem_groupTraceSet`: surjective pullback equivalences, homomorphism pullback of traces, and subgroup restriction of group traces.
- `Group.groupTraceSetEquivOfMulEquiv`, `Group.groupCharacterSetEquivOfMulEquiv`, `Group.invariantTraceSetEquivOfEquivariantMulEquiv`, `Group.invariantCharacterSetEquivOfEquivariantMulEquiv`: canonical pullback bijections induced by group isomorphisms and $G$-equivariant group isomorphisms.
- `Group.quotientMulDistribMulAction`, `Group.descendQuotient`, `Group.quotientInvariantTraceEquiv`, `Group.quotientInvariantCharacterEquiv`, `Group.quotientGroupTraceEquiv`, `Group.quotientGroupCharacterEquiv`, `Group.quotientGroupTraceKernelEquiv`, `Group.quotientGroupCharacterKernelEquiv`: induced quotient $G$-action and canonical normal-quotient pullback bijections in elementwise and kernel-inclusion forms.
- `Group.posTypeKernel_diracIndicator_eq_bot`, `Group.posTypeProjKernel_diracIndicator_eq_bot`, `Group.posTypeProjKernel_permSignChar_eq_top`, `Group.bot_lt_posTypeKernel_permSignChar`, `Group.posTypeKernel_permSignChar_lt_posTypeProjKernel`: Dirac trace kernels and strict separation $\bot < K_\varepsilon < P_\varepsilon = \top$ for the alternating sign character on $S_3$.

**Sources**: [Bekka & de la Harpe 2020](https://doi.org/10.1090/surv/250), *Unitary Representations of Groups, Duals, and Characters*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Thoma 1964](https://doi.org/10.1007/bf01109907), *Über positiv-definite Klassenfunktionen abzählbarer Gruppen*


