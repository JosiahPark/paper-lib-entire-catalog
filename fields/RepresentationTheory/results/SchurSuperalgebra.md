# Schur Superalgebra

Area `PaperLib.RepresentationTheory.SchurSuperalgebra` of DeepMind's PaperLib: 7 modules, 399 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HookWeight` | 61 | Hook Weights, Berezinian and Odd-Root Shifts, and Weight-Space Truncation |
| `KoszulConvolution` | 64 | Signed Coordinate Monomials, Koszul Super-Comultiplication, and Convolution Schur Superalgebras |
| `SchurSergeevDuality` | 20 | Super Schur--Weyl (Schur--Sergeev) Duality for Schur Superalgebras |
| `SemistandardBasis` | 78 | Semistandard Straightening Bases and Brini's Bimodule Decomposition |
| `SuperCoalgebra` | 81 | Odd-Square-Free Orbits, Degree-r Supercoalgebra Modules, and Parity Gradings |
| `SuperInversion` | 45 | Odd Super-Inversions and the Symmetric Group One-Cocycle |
| `TensorRepresentation` | 50 | Tensor-Space Representation of the Schur Superalgebra |

### Hook Weights, Berezinian and Odd-Root Shifts, and Weight-Space Truncation

`PaperLib.RepresentationTheory.SchurSuperalgebra.HookWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/HookWeight.lean) · 61 public theorems · 12 definitions · 870 lines

This module develops the combinatorial and module-theoretic infrastructure for partition sequences, $(m \mid n)$-hook weights, rectangle containment, Berezinian and odd-root shifts on the finite-rank weight lattice $\mathrm{Fin}\,(m + n) \to \mathbb{Z}$ of $\mathrm{GL}(m \mid n)$, and general weight-space truncation over arbitrary semirings, all proved under standard Lean axioms:

- Partition sequences (`PaperLib.SchurSuperalgebra.IsPartitionSeq`), $(m \mid n)$-hook weights (`PaperLib.SchurSuperalgebra.IsHookWeight`), rectangle containment (`PaperLib.SchurSuperalgebra.ContainsRectangle`), and rectangle $(m \mid n)$-hook weights (`PaperLib.SchurSuperalgebra.IsRectangleHookWeight`), with monotonicity, zero-row, and sub-one characterizations.
- Polynomial weights (`PaperLib.SchurSuperalgebra.IsPolynomialWeight`), decidability on finite weight lattices, the Berezinian character weight (`PaperLib.SchurSuperalgebra.berezinianWeight`) and shift (`PaperLib.SchurSuperalgebra.berezinianShift`), and the odd-root sum weight $2\rho_1 = (n^m \mid (-m)^n)$ (`PaperLib.SchurSuperalgebra.oddRootSumWeight`) and shift (`PaperLib.SchurSuperalgebra.oddRootShift`), together with coordinate-sum identities, additive $\mathbb{Z}$-action laws, and polynomiality criteria under rectangle containment.
- Weight-space truncation submodules (`PaperLib.SchurSuperalgebra.weightTruncationSubmodule`), polynomial truncation (`PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule`), shifted weight families (`PaperLib.SchurSuperalgebra.shiftWeights`), lattice-independence iff characterizations (`PaperLib.SchurSuperalgebra.weightTruncationSubmodule_eq_top_iff`), lower-bound exhaustiveness (`PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule_eq_top_of_lowerBound`), and character-shift covariance for Berezinian and odd-root twists.

**Main definitions**

- `PaperLib.SchurSuperalgebra.IsPartitionSeq`, `PaperLib.SchurSuperalgebra.IsHookWeight`, `PaperLib.SchurSuperalgebra.ContainsRectangle`, `PaperLib.SchurSuperalgebra.IsRectangleHookWeight`: partition sequences, $(m \mid n)$-hook weights, rectangle containment, and rectangle $(m \mid n)$-hook weights on $\mathbb{N} \to \mathbb{N}$.
- `PaperLib.SchurSuperalgebra.IsPolynomialWeight`, `PaperLib.SchurSuperalgebra.berezinianWeight`, `PaperLib.SchurSuperalgebra.berezinianShift`, `PaperLib.SchurSuperalgebra.oddRootSumWeight`, `PaperLib.SchurSuperalgebra.oddRootShift`: polynomiality on $\iota \to \mathbb{Z}$, Berezinian weight and shift, and odd-root sum weight and shift on $\mathrm{Fin}\,(m + n) \to \mathbb{Z}$.
- `PaperLib.SchurSuperalgebra.weightTruncationSubmodule`, `PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule`, `PaperLib.SchurSuperalgebra.shiftWeights`: $P$-weight truncation, polynomial truncation, and character-shifted weight families over a semiring $R$.

**Main results**

- `PaperLib.SchurSuperalgebra.containsRectangle_iff_sub_one`, `PaperLib.SchurSuperalgebra.isRectangleHookWeight_zero_left`, `PaperLib.SchurSuperalgebra.isRectangleHookWeight_iff_sub_one`: antitone and boundary characterizations of rectangle containment and rectangle hook weights.
- `PaperLib.SchurSuperalgebra.sum_berezinianWeight`, `PaperLib.SchurSuperalgebra.berezinianShift_eq_add_smul`, `PaperLib.SchurSuperalgebra.isPolynomialWeight_berezinianShift_neg_of_containsRectangle`: super-trace sum $m - n$, additive action, and rectangle-bounded Berezinian shift polynomiality.
- `PaperLib.SchurSuperalgebra.sum_oddRootSumWeight`, `PaperLib.SchurSuperalgebra.oddRootShift_eq_add_smul`, `PaperLib.SchurSuperalgebra.isPolynomialWeight_oddRootShift_neg_one_of_containsRectangle`: zero sum of $2\rho_1$, additive action, and rectangle-bounded inverse odd-root shift polynomiality.
- `PaperLib.SchurSuperalgebra.weightTruncationSubmodule_eq_top_iff`, `PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule_eq_top_of_lowerBound`, `PaperLib.SchurSuperalgebra.weightTruncationSubmodule_shiftWeights`, `PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule_shiftWeights_berezinian`, `PaperLib.SchurSuperalgebra.polynomialTruncationSubmodule_shiftWeights_oddRoot`: exhaustiveness characterizations, polynomial lower-bound criterion, and shift covariance.

**Sources**: [Berele & Regev 1987](https://doi.org/10.1016/0001-8708(87)90007-7), *Hook Young diagrams with applications to combinatorics and to representations of Lie superalgebras*; [Donkin 2001](https://doi.org/10.1112/plms/83.3.647), *Symmetric and Exterior Powers, Linear Source Modules and Representations of Schur Superalgebras*; [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Martin 1993](https://doi.org/10.1017/cbo9780511470899), *Schur Algebras and Representation Theory*


### Signed Coordinate Monomials, Koszul Super-Comultiplication, and Convolution Schur Superalgebras

`PaperLib.RepresentationTheory.SchurSuperalgebra.KoszulConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/KoszulConvolution.lean) · 64 public theorems · 13 definitions · 953 lines

Over a commutative ring $R$ and a linearly ordered index type $\alpha$ equipped with a parity indicator $\mathrm{isOdd} : \alpha \to \mathrm{Bool}$, each odd-square-free $\Sigma_r$-orbit carries a canonical lexicographic orientation sign in $\{\pm 1\} \subseteq \mathbb{Z}$. This module develops:

- Stable sorting permutations (`SchurSuperalgebra.sortPerm`), orientation signs (`SchurSuperalgebra.normalOrderSign`), signed coordinate monomials (`SchurSuperalgebra.chi`), signed $\Sigma_r$-equivariance, counit evaluation, parity homogeneity, and `SchurSuperalgebra.SuperCoalgebra.linearMap_ext_chi`.
- Koszul braiding exponents (`SchurSuperalgebra.koszulComulCount`) and signs (`SchurSuperalgebra.koszulComulSign`), matrix super-comultiplication `SchurSuperalgebra.superCoalgebraComul`, the `Coalgebra` structure on `SchurSuperalgebra.SuperCoalgebra`, and convolution product and unit formulas (`SchurSuperalgebra.schurMul_chi`, `SchurSuperalgebra.schurOne_chi`).
- Graded comultiplication and convolution (`SchurSuperalgebra.comul_mem_parity_tensor`, `SchurSuperalgebra.one_mem_schurParitySubmodule_zero`, `SchurSuperalgebra.mul_mem_schurParitySubmodule`).
- Comodule-dual left and right actions (`SchurSuperalgebra.superLeftAct`, `SchurSuperalgebra.superRightAct`), the unital $R$-algebra homomorphism `SchurSuperalgebra.superLeftActAlgHom` realized via `TauCeti.Comodule.convolutionAction`, bimodule commutativity, symmetrizer span stability, even Schur equivariance (`SchurSuperalgebra.isSchurEquivariantFamily_chi_false`), and a $-1$ Koszul sign witness (`SchurSuperalgebra.exists_koszulComulSign_eq_neg_one`).

**Main declarations**

- `SchurSuperalgebra.sortPerm`, `SchurSuperalgebra.normalOrderSign`, `SchurSuperalgebra.chi`: lexicographic sorting permutation, orientation sign $\eta(i, j)$, and signed coordinate monomials.
- `SchurSuperalgebra.koszulComulCount`, `SchurSuperalgebra.koszulComulSign`: Koszul braiding exponent $\kappa(i, k, j)$ and sign $\zeta(i, k, j) = (-1)^{\kappa(i, k, j)}$.
- `SchurSuperalgebra.superCoalgebraComulOnOrbit`, `SchurSuperalgebra.superCoalgebraComul`, `SchurSuperalgebra.instCoalgebraStructSuperCoalgebra`, `SchurSuperalgebra.instCoalgebraSuperCoalgebra`: Koszul-signed matrix super-comultiplication and coassociative counital $R$-coalgebra structure on $A(\alpha, r)_R$.
- `SchurSuperalgebra.schurMul_chi`, `SchurSuperalgebra.schurOne_chi`, `SchurSuperalgebra.comul_mem_parity_tensor`, `SchurSuperalgebra.one_mem_schurParitySubmodule_zero`, `SchurSuperalgebra.mul_mem_schurParitySubmodule`: convolution formulas and $\mathbb{Z}/2\mathbb{Z}$-graded coalgebra and convolution algebra compatibility.
- `SchurSuperalgebra.superLeftAct`, `SchurSuperalgebra.superLeftActAlgHom`, `SchurSuperalgebra.superRightAct`, `SchurSuperalgebra.superLeftAct_comp_superRightAct`, `SchurSuperalgebra.isSchurEquivariantFamily_chi_false`: comodule-dual left and right actions, bundled left action algebra homomorphism, bimodule commutativity, span stability, and even specialization.

**Sources**: [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Donkin 2001](https://doi.org/10.1112/plms/83.3.647), *Symmetric and Exterior Powers, Linear Source Modules and Representations of Schur Superalgebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Green 1980](https://doi.org/10.1007/bfb0092296), *Polynomial Representations of GL_n*


### Super Schur--Weyl (Schur--Sergeev) Duality for Schur Superalgebras

`PaperLib.RepresentationTheory.SchurSuperalgebra.SchurSergeevDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/SchurSergeevDuality.lean) · 20 public theorems · 5 definitions · 798 lines

For a finite linearly ordered index type $\alpha$ with parity predicate $\mathrm{isOdd} : \alpha \to \mathrm{Bool}$, a commutative ring $R$, and a degree $r \in \mathbb{N}$, this module develops the signed right action of the symmetric group $\Sigma_r$ on the tensor power supermodule $V^{\otimes r} = \bigotimes_R^r (R^\alpha)$ and proves both halves of super Schur--Weyl (Schur--Sergeev) duality (Brundan--Kujawa, *J. Algebraic Combin.* **18** (2003), Theorem 5.2 and Remark 5.8(iii)):

- The signed permutation operator $\pi_r(w) \in \mathrm{End}_R(V^{\otimes r})$ acting on basis vectors by $\pi_r(w)(v_i) = \gamma(\epsilon_i, w)\, v_{i \circ w}$ (`SchurSuperalgebra.permOp`), its opposite-multiplicative law $\pi_r(w_1 w_2) = \pi_r(w_2) \circ \pi_r(w_1)$ (`SchurSuperalgebra.permOp_mul`), the induced anti-homomorphism from the group algebra $R[\Sigma_r]^{\mathrm{op}}$ (`SchurSuperalgebra.symGroupRep`), and its image subalgebra `SchurSuperalgebra.symGroupImage`.
- Parity preservation: every $\pi_r(w)$ lies in `SchurSuperalgebra.evenEndSubalgebra`.
- Commutation of the Schur superalgebra action `SchurSuperalgebra.tensorRep` with the symmetric group action `SchurSuperalgebra.permOp` (`SchurSuperalgebra.tensorRep_commute_permOp`).
- **First centralizer theorem** (`SchurSuperalgebra.schurEquivSymGroupCentralizer`): over any commutative ring $R$ with `Invertible (2 : R)`, $\rho_r$ induces an $R$-algebra isomorphism $$S(\alpha, r)_R \xrightarrow{\;\sim\;} \mathrm{End}_{R[\Sigma_r]}(V^{\otimes r}) = Z_{\mathrm{End}_R(V^{\otimes r})}(\pi_r(R[\Sigma_r]^{\mathrm{op}})).$$
- **Second centralizer theorem** (`SchurSuperalgebra.symGroupEquivSchurCentralizer`): when $r \le \lvert \alpha \rvert$, $\pi_r$ induces an $R$-algebra isomorphism $$R[\Sigma_r]^{\mathrm{op}} \xrightarrow{\;\sim\;} \mathrm{End}_{S(\alpha, r)_R}(V^{\otimes r}) = Z_{\mathrm{End}_R(V^{\otimes r})}(\rho_r(S(\alpha, r)_R))$$ over any commutative ring $R$ (valid unconditionally on $R$, with injectivity and surjectivity proved directly via an injective multiindex $\mathbf{i}_0 : \mathrm{Fin}\, r \hookrightarrow \alpha$ and the basis elements $\xi_{\mathbf{i}_0 \circ w, \mathbf{i}_0}$).

**Main declarations**

- `SchurSuperalgebra.permOp`, `SchurSuperalgebra.permOp_one`, `SchurSuperalgebra.permOp_mul`, `SchurSuperalgebra.permOp_mem_evenEndSubalgebra`: signed symmetric-group operators on $V^{\otimes r}$.
- `SchurSuperalgebra.symGroupRep`, `SchurSuperalgebra.symGroupImage`: opposite-algebra representation of $R[\Sigma_r]^{\mathrm{op}}$ on $V^{\otimes r}$ and its image subalgebra.
- `SchurSuperalgebra.tensorRep_commute_permOp`, `SchurSuperalgebra.tensorRep_mem_centralizer`: commutation of $S(\alpha, r)_R$ and $\Sigma_r$ in $\mathrm{End}_R(V^{\otimes r})$.
- `SchurSuperalgebra.schurEquivSymGroupCentralizer`: $R$-algebra isomorphism $S(\alpha, r)_R \simeq_R \mathrm{End}_{R[\Sigma_r]}(V^{\otimes r})$ (assuming `Invertible (2 : R)`).
- `SchurSuperalgebra.symGroupRep_injective_of_card_le`, `SchurSuperalgebra.symGroupEquivSchurCentralizer`: injectivity of $\pi_r$ and $R$-algebra isomorphism $R[\Sigma_r]^{\mathrm{op}} \simeq_R \mathrm{End}_{S(\alpha, r)_R}(V^{\otimes r})$ when $r \le \lvert \alpha \rvert$.

**Sources**: [Sergeev 1985](https://doi.org/10.1070/sm1985v051n02abeh002867), *The tensor algebra of the identity representation as a module over the Lie superalgebras GL(n, m) and Q(n)*; [Berele & Regev 1987](https://doi.org/10.1016/0001-8708(87)90007-7), *Hook Young diagrams with applications to combinatorics and to representations of Lie superalgebras*; [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*


### Semistandard Straightening Bases and Brini's Bimodule Decomposition

`PaperLib.RepresentationTheory.SchurSuperalgebra.SemistandardBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/SemistandardBasis.lean) · 78 public theorems · 23 definitions · 943 lines

This module develops symmetrizer row, column, and two-sided bimodule spans for doubly indexed families in modules over commutative semirings, Schur-equivariant operator families, the ungraded place-tensor matrix module with standard matrix-unit actions, semistandard straightening bases, uniform straightening, and Brini's equivariant bimodule tensor product decomposition.

**Main declarations**

- `SchurSuperalgebra.leftRowSpan`, `SchurSuperalgebra.rightColSpan`, `SchurSuperalgebra.bimoduleSpan`: full row, column, and two-sided $R$-submodule spans of a doubly indexed family $T : \iota \to \iota \to A$, with `_def`, `mem_*`, and `@[simp]` `*_le_iff` characterizations.
- `SchurSuperalgebra.ssRowSpan`, `SchurSuperalgebra.ssColSpan`, `SchurSuperalgebra.ssBimoduleSpan`: semistandard row, column, and two-sided $R$-submodule spans restricted to $SS \subseteq \iota$, with `_def`, `mem_*`, and `@[simp]` `*_le_iff` characterizations.
- `SchurSuperalgebra.IsSchurEquivariantFamily`, `SchurSuperalgebra.IsSemistandardBasis`, `SchurSuperalgebra.HasUniformStraightening`: predicates for Schur-equivariance under left and right linear operator families, semistandard straightening bases, and uniform row and column straightening, together with non-vacuity, non-tautology, and joint satisfiability witnesses over $\mathbb{Z}$.
- `SchurSuperalgebra.MatrixCoalgebra`, `SchurSuperalgebra.stdChi`, `SchurSuperalgebra.stdCoeff`, `SchurSuperalgebra.stdLeftAct`, `SchurSuperalgebra.stdRightAct`, `SchurSuperalgebra.isSchurEquivariantFamily_stdChi`: ungraded place-tensor matrix module on $(\mathrm{Fin}\, r \to \alpha)^2$ and Schur-equivariance of its standard basis family.
- `SchurSuperalgebra.ssRowBasis`, `SchurSuperalgebra.ssColBasis`, `SchurSuperalgebra.ssBimoduleBasis`, `SchurSuperalgebra.bimoduleBasis`, `SchurSuperalgebra.ssRowEquiv`, `SchurSuperalgebra.ssColEquiv`, `SchurSuperalgebra.bimoduleTensorDecomposition`, `SchurSuperalgebra.eq_ssRowEquiv_of_apply`, `SchurSuperalgebra.eq_ssColEquiv_of_apply`, `SchurSuperalgebra.eq_bimoduleTensorDecomposition_of_tmul`: canonical $R$-module bases, row and column change-of-slice linear equivalences, Brini's tensor product decomposition $D_{R, SS}(T, l) \otimes_R D_{R, SS}^\circ(T, l) \simeq_R A_R(T)$, uniqueness characterizations on basis elements, and two-sided equivariance under uniform straightening.

**Sources**: [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Green 1980](https://doi.org/10.1007/bfb0092296), *Polynomial Representations of GL_n*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*


### Odd-Square-Free Orbits, Degree-r Supercoalgebra Modules, and Parity Gradings

`PaperLib.RepresentationTheory.SchurSuperalgebra.SuperCoalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/SuperCoalgebra.lean) · 81 public theorems · 24 definitions · 985 lines

This module develops the $\Sigma_r$-orbit combinatorics of odd-square-free bimultiindices over an arbitrary index type $\alpha$ equipped with a parity predicate $\mathrm{isOdd} : \alpha \to \mathrm{Bool}$, constructs the underlying free $R$-module of the degree-$r$ matrix supercoalgebra $A(\alpha, r)_R$ and its convolution dual Schur superalgebra $S(\alpha, r)_R$ over a commutative semiring $R$, defines the Kronecker counit $\epsilon : A(\alpha, r)_R \to R$ and the canonical $R$-linear equivalence $(\mathcal{O}_{\mathrm{osf}}(\alpha, r) \to R) \simeq_R S(\alpha, r)_R$, and establishes the $\mathbb{Z}/2\mathbb{Z}$-parity grading and internal direct-sum decomposition $A(\alpha, r)_R = A(\alpha, r)_{R, 0} \oplus A(\alpha, r)_{R, 1}$.

**Main declarations**

- `SchurSuperalgebra.BimultiindexEquiv`, `SchurSuperalgebra.bimultiindexSetoid`, `SchurSuperalgebra.BimultiindexOrbit`, `SchurSuperalgebra.bimultiindexOrbitMk`: diagonal $\Sigma_r$-equivalence relation and orbit quotient $(\mathrm{Fin}\, r \to \alpha)^2 / \Sigma_r$.
- `SchurSuperalgebra.pairIsOdd`, `SchurSuperalgebra.IsOddSquareFree`, `SchurSuperalgebra.IsOddSquareFreeOrbit`, `SchurSuperalgebra.OddSquareFreeOrbit`, `SchurSuperalgebra.oddSquareFreeOrbitMk`: coordinate-pair parity and odd-square-free bimultiindices and $\Sigma_r$-orbits.
- `SchurSuperalgebra.SuperCoalgebra`, `SchurSuperalgebra.SuperCoalgebra.equivFinsupp`, `SchurSuperalgebra.SuperCoalgebra.basis`, `SchurSuperalgebra.SuperCoalgebra.liftOrbit`: the free $R$-module $A(\alpha, r)_R$ on odd-square-free $\Sigma_r$-orbits over a commutative semiring $R$, its canonical orbit basis, `Module.Free` instance, and universal linear extension map.
- `SchurSuperalgebra.barChi`, `SchurSuperalgebra.superCoalgebraCounitOnOrbit`, `SchurSuperalgebra.superCoalgebraCounit`: normal-ordered basis monomials $\bar{\chi}_{i,j}$ and the $R$-linear Kronecker counit $\epsilon : A(\alpha, r)_R \to R$.
- `SchurSuperalgebra`, `SchurSuperalgebra.schurOfOrbitFn`, `SchurSuperalgebra.schurOrbitFnEquiv`: the degree-$r$ Schur superalgebra $S(\alpha, r)_R$ via `TauCeti.ConvolutionDual` and the $R$-linear isomorphism $(\mathcal{O}_{\mathrm{osf}}(\alpha, r) \to R) \simeq_R S(\alpha, r)_R$.
- `SchurSuperalgebra.elemParity`, `SchurSuperalgebra.bimultiindexParity`, `SchurSuperalgebra.orbitParity`, `SchurSuperalgebra.superCoalgebraParitySubmodule`, `SchurSuperalgebra.schurParitySubmodule`: $\mathbb{Z}/2\mathbb{Z}$-parity functions and homogeneous parity submodules of $A(\alpha, r)_R$ and $S(\alpha, r)_R$.
- `SchurSuperalgebra.isInternal_superCoalgebraParitySubmodule`, `SchurSuperalgebra.iSup_superCoalgebraParitySubmodule_eq_top`, `SchurSuperalgebra.disjoint_superCoalgebraParitySubmodule`, `SchurSuperalgebra.counit_eq_zero_of_mem_odd`: internal direct-sum decomposition $A(\alpha, r)_R = A(\alpha, r)_{R, 0} \oplus A(\alpha, r)_{R, 1}$ and odd-component vanishing of the counit.
- `SchurSuperalgebra.exists_bimultiindexEquiv`, `SchurSuperalgebra.exists_not_bimultiindexEquiv`, `SchurSuperalgebra.exists_isOddSquareFree`, `SchurSuperalgebra.exists_not_isOddSquareFree`, `SchurSuperalgebra.exists_isOddSquareFreeOrbit`, `SchurSuperalgebra.exists_not_isOddSquareFreeOrbit`: domain-authentic nontrivial witnesses.

**Sources**: [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Donkin 2001](https://doi.org/10.1112/plms/83.3.647), *Symmetric and Exterior Powers, Linear Source Modules and Representations of Schur Superalgebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Martin 1993](https://doi.org/10.1017/cbo9780511470899), *Schur Algebras and Representation Theory*


### Odd Super-Inversions and the Symmetric Group One-Cocycle

`PaperLib.RepresentationTheory.SchurSuperalgebra.SuperInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/SuperInversion.lean) · 45 public theorems · 8 definitions · 566 lines

For a degree $r \in \mathbb{N}$, a type $\alpha$ equipped with a parity indicator $\mathrm{isOdd} : \alpha \to \mathrm{Bool}$, and a multiindex $j : \mathrm{Fin}\, r \to \alpha$, permuting an $r$-fold super-tensor product along $\pi \in \Sigma_r$ introduces a Koszul sign $-1$ for each strictly upper-triangular index pair $(a, b)$ ($a < b$) such that $\pi(b) < \pi(a)$ and both $j(\pi(a))$ and $j(\pi(b))$ have odd parity. This module develops:

- Strictly upper-triangular index pairs (`SchurSuperalgebra.upperTriPairs`), the ordered pair map (`SchurSuperalgebra.upperTriBij`) and bundled equivalence (`SchurSuperalgebra.upperTriEquiv`) induced by a permutation $\pi \in \Sigma_r$, boundary-degree vanishing for $r \le 1$, and product reindexing invariance (`SchurSuperalgebra.prod_upperTriPairs_comp`).
- Pairwise odd super-inversion bits (`SchurSuperalgebra.superInvPairBit`), the odd super-inversion set (`SchurSuperalgebra.superInvSet`), count (`SchurSuperalgebra.superInvCount`), and sign (`SchurSuperalgebra.superInvSign`), satisfying the multiplicative $1$-cocycle identity `SchurSuperalgebra.superInvSign_mul` and inverse symmetry `SchurSuperalgebra.superInvSign_comp_symm`.
- Permutations supported on even positions (`SchurSuperalgebra.IsSupportedOnEven`), triviality of their odd super-inversion count and sign, transposition signs and counts for equal even entries (`SchurSuperalgebra.superInvSign_swap_of_eq_of_isEven`) and equal odd entries (`SchurSuperalgebra.superInvSet_swap_of_eq_of_isOdd`, `SchurSuperalgebra.superInvCount_swap_of_eq_of_isOdd`, `SchurSuperalgebra.superInvSign_swap_of_eq_of_isOdd`), extreme purely even and purely odd parity specializations (`SchurSuperalgebra.superInvSign_false`, `SchurSuperalgebra.superInvSign_true`), and nontrivial separation witnesses.

**Main declarations**

- `SchurSuperalgebra.upperTriPairs`, `SchurSuperalgebra.upperTriBij`, `SchurSuperalgebra.upperTriEquiv`, `SchurSuperalgebra.prod_upperTriPairs_comp`: strictly upper-triangular pairs in `Fin r × Fin r` and their permutation-induced bijection.
- `SchurSuperalgebra.superInvPairBit`, `SchurSuperalgebra.superInvSet`, `SchurSuperalgebra.superInvCount`, `SchurSuperalgebra.superInvSign`: odd super-inversion indicator, finite set, cardinality, and $\{\pm 1\}$-valued sign.
- `SchurSuperalgebra.superInvSign_mul`, `SchurSuperalgebra.superInvSign_comp_symm`: the $1$-cocycle law $\varepsilon(j, \sigma \tau) = \varepsilon(j, \sigma) \varepsilon(j \circ \sigma, \tau)$ and inverse symmetry $\varepsilon(j \circ \sigma, \sigma^{-1}) = \varepsilon(j, \sigma)$.
- `SchurSuperalgebra.IsSupportedOnEven`, `SchurSuperalgebra.superInvCount_of_isSupportedOnEven`, `SchurSuperalgebra.superInvSign_of_isSupportedOnEven`: permutations moving only even positions and vanishing of their odd super-inversions.
- `SchurSuperalgebra.superInvSign_swap_of_eq_of_isEven`, `SchurSuperalgebra.superInvSet_swap_of_eq_of_isOdd`, `SchurSuperalgebra.superInvCount_swap_of_eq_of_isOdd`, `SchurSuperalgebra.superInvSign_swap_of_eq_of_isOdd`: transposition signs $+1$ and $-1$ (and odd inversion count $2\lvert M \rvert + 1$) on repeated even and repeated odd entries.
- `SchurSuperalgebra.superInvSet_false`, `SchurSuperalgebra.superInvCount_false`, `SchurSuperalgebra.superInvSign_false`, `SchurSuperalgebra.superInvSet_true`, `SchurSuperalgebra.superInvSign_true`, `SchurSuperalgebra.upperTriPairs_eq_empty_of_le_one`, `SchurSuperalgebra.superInvSign_eq_one_of_le_one`: purely even, purely odd, and $r \le 1$ specializations.

**Sources**: [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*


### Tensor-Space Representation of the Schur Superalgebra

`PaperLib.RepresentationTheory.SchurSuperalgebra.TensorRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SchurSuperalgebra/TensorRepresentation.lean) · 50 public theorems · 14 definitions · 960 lines

For a finite linearly ordered index type $\alpha$ with parity predicate $\mathrm{isOdd} : \alpha \to \mathrm{Bool}$, a commutative ring $R$, and a degree $r \in \mathbb{N}$, this module constructs the natural $r$-fold tensor power supermodule $V^{\otimes r} = \bigotimes_R^r (R^\alpha)$ and the faithful tensor-space representation $\rho_r : S(\alpha, r)_R \to \mathrm{End}_R(V^{\otimes r})$ of the degree-$r$ Schur superalgebra (Brundan--Kujawa, *J. Algebraic Combin.* **18** (2003), Lemma 5.1):

- Koszul bilinear sign $\alpha(\epsilon, \delta) = \prod_{a < b} (-1)^{\epsilon_b \delta_a}$ (`SchurSuperalgebra.alphaSign`), its permutation cocycle identity (`SchurSuperalgebra.alphaSign_comp_perm`), and its identification with `SchurSuperalgebra.koszulComulSign` (`SchurSuperalgebra.alphaSign_eq_koszulComulSign`).
- Orbit orientation sign $\sigma(i, j; k, l)$ (`SchurSuperalgebra.orbitSign`) and the Brundan--Kujawa basis elements $\xi_{i, j} \in S(\alpha, r)_R$ (`SchurSuperalgebra.xi`), their orbit basis (`SchurSuperalgebra.xiOrbitBasis`), parity homogeneity, and multiplication structure constants (`SchurSuperalgebra.xi_mul_xi`).
- The tensor power supermodule `SchurSuperalgebra.TensorSpace`, canonical tensor basis `SchurSuperalgebra.tensorBasis`, $\mathbb{Z}/2\mathbb{Z}$-parity grading `SchurSuperalgebra.tensorParitySubmodule`, even endomorphism subalgebra `SchurSuperalgebra.evenEndSubalgebra`, and signed tensor matrix units `SchurSuperalgebra.tensorMatrixUnit` with multiplication law `SchurSuperalgebra.tensorMatrixUnit_mul`.
- The faithful unital $R$-algebra representation `SchurSuperalgebra.tensorRep : SchurSuperalgebra R isOdd r →ₐ[R] Module.End R (TensorSpace R α r)` with explicit matrix-unit expansion (`SchurSuperalgebra.tensorRep_xi`), basis action (`SchurSuperalgebra.tensorRep_xi_apply_basis`), and injectivity (`SchurSuperalgebra.tensorRep_injective`).

**Main declarations**

- `SchurSuperalgebra.alphaSign`, `SchurSuperalgebra.alphaSign_comp_perm`, `SchurSuperalgebra.alphaSign_eq_koszulComulSign`: Koszul upper-triangular sign $\alpha(\epsilon, \delta)$ and its cocycle relation with `SchurSuperalgebra.superInvSign`.
- `SchurSuperalgebra.orbitSign`, `SchurSuperalgebra.xi`, `SchurSuperalgebra.xiMulCoeff`, `SchurSuperalgebra.xi_mul_xi`: orbit sign $\sigma(i, j; k, l)$, dual basis elements $\xi_{i, j}$, and Schur superalgebra multiplication structure constants.
- `SchurSuperalgebra.TensorSpace`, `SchurSuperalgebra.tensorBasis`, `SchurSuperalgebra.tupleParity`, `SchurSuperalgebra.tensorParitySubmodule`, `SchurSuperalgebra.evenEndSubalgebra`: tensor power supermodule and parity grading.
- `SchurSuperalgebra.tensorMatrixUnit`, `SchurSuperalgebra.tensorMatrixUnit_mul`: signed tensor matrix units $e_{i, j}$ and their product formula.
- `SchurSuperalgebra.tensorRep`, `SchurSuperalgebra.tensorRep_xi`, `SchurSuperalgebra.tensorRep_xi_apply_basis`, `SchurSuperalgebra.tensorRep_injective`: faithful tensor-space representation of the Schur superalgebra.

**Sources**: [Brundan & Kujawa 2003](https://doi.org/10.1023/a:1025113308552), *A New Proof of the Mullineux Conjecture*; [Donkin 2001](https://doi.org/10.1112/plms/83.3.647), *Symmetric and Exterior Powers, Linear Source Modules and Representations of Schur Superalgebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*


