# Quantum Algebra

Area `PaperLib.Logic.QuantumAlgebra` of DeepMind's PaperLib: 20 modules, 1,422 public theorems, 382 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BCHAlgebra` | 42 | BCH-Algebras, BCK-Algebra Embeddings, and First-Order Quasivariety Semantics |
| `BCKAlgebra` | 76 | BCK Algebras and Quantum B-Algebras |
| `BEAlgebra` | 118 | BE Algebras and Involutive BE Algebras |
| `BEIdeal` | 19 | Transitivity and Ideals in BE Algebras |
| `ImplicationBridge` | 8 | Bridges Between Implication Algebras, Quasi-Implication Algebras, and Orthomodular Lattices |
| `ImplicativeOrtholattice` | 112 | Implicative Ortholattices, Orthomodular Lattices, and Boolean Algebras |
| `LAlgebra` | 82 | L-Algebras, KL-Algebras, CKL-Algebras, Hilbert Algebras, and Glivenko Algebras |
| `LAlgebraIdeal` | 119 | Ideals, Quotients, Distributivity, and Prime Spectrum of L-Algebras |
| `LAlgebraSemidirect` | 103 | Operations and Semidirect Products of L-Algebras |
| `MBEAlgebra` | 42 | m-BE Algebras, Orthomodular Algebras, and De Morgan Duality |
| `QuantumMV` | 64 | Giuntini's Quantum-MV Algebras and Orthomodular Lattices |
| `QuantumMVAlgebra` | 142 | Supplement Algebras, Left/Right MV-Algebras, and Quantum-MV Algebras |
| `QuantumWajsberg` | 48 | Quantum-Wajsberg Algebras |
| `QuasiImplication` | 50 | Quasi-Implication Algebras and Orthomodular Lattices |
| `SelfSimilarClosure` | 63 | Self-Similar L-Algebras and the Self-Similar Closure |
| `SoftLattice` | 93 | Softlattices, Widelattices, Orthosoftlattices, Orthowidelattices, and Modular Ortholattices |
| `SubtractiveBCK` | 79 | Subtractive BCK Algebras, Subalgebras, Ideals, and Quotients |
| `SubtractiveBCKSequences` | 69 | Top-Element Adjunction, Alternating BCK-Sequences, Prolongation, and Varieties $\mathbf{V}_n$ |
| `WajsbergEquivalence` | 41 | Wajsberg Equivalences with Join-Commutative BE/BCK/QW and MV Algebras |
| `WeakWajsberg` | 52 | Pre-Wajsberg, Implicative-Orthomodular, and Meta-Wajsberg Algebras |

### BCH-Algebras, BCK-Algebra Embeddings, and First-Order Quasivariety Semantics

`PaperLib.Logic.QuantumAlgebra.BCHAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/BCHAlgebra.lean) · 42 public theorems · 28 definitions · 670 lines

This module formalizes Hu–Li BCH-algebras `(X, *, 0)` of type `(2, 0)` satisfying self-annihilation `bchMul x x = 0` (`B1`), antisymmetry `bchMul x y = 0 → bchMul y x = 0 → x = y` (`B2`), and right commutativity `bchMul (bchMul x y) z = bchMul (bchMul x z) y` (`B3`), together with their fundamental algebraic identities, additive-group subtraction structures, canonical bridge and characterization inside `BCKAlgebra`, a four-element proper (non-BCI) BCH-algebra witness, and a universal-algebraic equivalence with models of the standard BCH quasivariety over the type-`(2, 0)` first-order language `FirstOrder.Language.bch`.

**Main declarations**

- `BCHAlgebra`: typeclass of BCH-algebras `(X, *, 0)` with extensionality `BCHAlgebra.ext`.
- `BCHAlgebra.zero_bchMul_zero`, `BCHAlgebra.bchMul_bchMul_self`, `BCHAlgebra.bchMul_bchMul_bchMul_self`, `BCHAlgebra.zero_bchMul_bchMul_bchMul`, `BCHAlgebra.bchMul_zero`, `BCHAlgebra.bchMul_bchMul_self_bchMul`: fundamental algebraic identities of BCH-algebras.
- `BCHAlgebra.instPUnit`, `BCHAlgebra.instProd`, `BCHAlgebra.instPi`, `BCHAlgebra.ofAddCommGroup`: canonical unit, product, indexed power, and additive-group subtraction BCH-algebra structures.
- `BCHAlgebra.IsBCK`, `BCHAlgebra.IsBCI`, `BCKAlgebra.toBCHAlgebra`, `BCHAlgebra.toBCKAlgebraOfIsBCIOfIsBCK`, `BCHAlgebra.equivBCKAlgebra`: exact embedding and bijective characterization of `BCKAlgebra` among BCH-algebras satisfying `IsBCI` and `IsBCK`.
- `BCHAlgebra.FourElemProperBCH`: explicit four-element proper BCH-algebra satisfying `IsBCK` while violating `IsBCI`.
- `FirstOrder.BchFunc`, `FirstOrder.Language.bch`, `FirstOrder.Language.bchTermZero`, `FirstOrder.Language.bchTermMul`, `FirstOrder.Language.bchB1Eq`, `FirstOrder.Language.bchB3Eq`, `FirstOrder.Language.bchB2Quasi`, `FirstOrder.Language.bchQuasivariety`, `BCHAlgebra.toBchStructure`, `BCHAlgebra.equivBchQuasivariety`: first-order signature and quasivariety representation of BCH-algebras.

**Literature-linked results**

- *theorem, exact match* — Equational and quasi-equational BCH-algebra axioms, cancellation identities, and additive-group subtraction instances. (8 declarations; Iorgulescu 2008)
- *theorem, exact match* — Characterization of BCK-algebras among BCH-algebras via IsBCI and IsBCK and four-element proper BCH counterexample. (8 declarations; Iséki & Tanaka 1978; Iorgulescu 2008)
- *theorem, close match* — Equivalence between BCH-algebras and first-order models of the standard BCH quasivariety. (6 declarations; Blok & Pigozzi 1989)

**Sources**: Iorgulescu 2008, *Algebras of logic as BCK algebras*; [Iséki & Tanaka 1978](https://openalex.org/W2338454682), *An introduction to the theory of BCK-algebra*; [Imai & Iséki 1966](https://doi.org/10.3792/pja/1195522169), *On axiom systems of propositional calculi, XIV*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*


### BCK Algebras and Quantum B-Algebras

`PaperLib.Logic.QuantumAlgebra.BCKAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/BCKAlgebra.lean) · 76 public theorems · 19 definitions · 973 lines

This module formalizes BCK algebras (via Grzaślewicz's minimal axiomatization), bounded BCK algebras, Iorgulescu's characterization of BCK algebras among BE algebras, Walendziak's theorem on join-commutative BE algebras (`BEAlgebra.IsSupComm`), self-distributive BE algebras (`BEAlgebra.IsSelfDistributive`) and their involutive commutativity laws, Rump–Yang quantum B-algebras (`QuantumBAlgebra`) and integral quantum B-algebras (`IntegralQuantumBAlgebra`), the equivalence between BCK algebras and commutative integral quantum B-algebras, and concrete positive and negative finite benchmark models (`Bool` and the three-element Gödel chain `ThreeElemGodelBCK`).

**Main declarations**

- `BCKAlgebra`, `BoundedBCKAlgebra`: BCK algebras $(X, \to, 1)$ axiomatized by prefixing, left unit, right top absorption, and implication antisymmetry, together with bounded BCK algebras carrying a bottom element $0$.
- `BCKAlgebra.bckImp_self`, `BCKAlgebra.toPartialOrder`, `BCKAlgebra.bckImp_anti_left`, `BCKAlgebra.le_bckImp`, `BCKAlgebra.bckImp_bckImp_self`, `BCKAlgebra.le_bckImp_bckImp`, `BCKAlgebra.bckImp_left_comm`, `BCKAlgebra.bckImp_mono_right`, `BCKAlgebra.bckImp_bckImp_bckImp`, `BCKAlgebra.le_bckImp_comm`, `BCKAlgebra.toBEAlgebra`: fundamental calculus of BCK algebras and their canonical BE algebra structure.
- `BEAlgebra.toBCKAlgebra`, `BCKAlgebra.equivBEAlgebraSubtype`: Iorgulescu's characterization of BCK algebras as BE algebras satisfying prefixing and order antisymmetry.
- `BEAlgebra.IsSupComm`, `BEAlgebra.IsSelfDistributive`, `BEAlgebra.toBCKAlgebraOfIsSupComm`, `BoundedBEAlgebra.toInvolutiveBEAlgebraOfIsSupComm`, `InvolutiveBEAlgebra.cup_comm_of_isSelfDistributive`, `InvolutiveBEAlgebra.cap_comm_of_isSelfDistributive`, `InvolutiveBEAlgebra.isSupComm_of_isSelfDistributive`: join commutativity, self-distributivity, Walendziak's theorem, involutivity of bounded join-commutative BE algebras, and commutativity of derived lattice-like operations in self-distributive involutive BE algebras.
- `QuantumBAlgebra`, `QuantumBAlgebra.IsUnitElem`, `QuantumBAlgebra.IsUnital`, `QuantumBAlgebra.unit_unique`, `QuantumBAlgebra.IsCommutative`, `IntegralQuantumBAlgebra`: Rump–Yang quantum B-algebras with two residuated implications, uniqueness of units, and integral quantum B-algebras.
- `BCKAlgebra.toIntegralQuantumBAlgebra`, `BCKAlgebra.isCommutative_toIntegralQuantumBAlgebra`, `IntegralQuantumBAlgebra.toBCKAlgebraOfIsCommutative`, `BCKAlgebra.equivCommIntegralQuantumBAlgebra`: equivalence between BCK algebras and commutative integral quantum B-algebras on the same carrier.
- `Bool.instBCKAlgebra`, `Bool.instBoundedBCKAlgebra`, `Bool.instIntegralQuantumBAlgebra`, `Bool.isSupComm`, `Bool.isSelfDistributive`, `ThreeElemGodelBCK`, `not_isSupComm_threeElemGodelBCK`: concrete positive and negative benchmark models.

**Literature-linked results**

- *theorem, exact match* — Implicational BCK algebras, induced partial order, exchange/prefixing calculus, and bounded top/bottom laws. (10 declarations; Imai & Iséki 1966; Iséki & Tanaka 1978)
- *theorem, exact match* — Characterization of BCK algebras inside BE algebras and Walendziak's theorem that join-commutative BE algebras are BCK algebras. (9 declarations; Iorgulescu 2008; Walendziak 2009)
- *theorem, exact match* — Rump–Yang two-implication quantum B-algebras and equivalence between BCK algebras and commutative integral quantum B-algebras. (6 declarations; Rump 2013)

**Sources**: [Imai & Iséki 1966](https://doi.org/10.3792/pja/1195522169), *On axiom systems of propositional calculi, XIV*; [Iséki & Tanaka 1978](https://openalex.org/W2338454682), *An introduction to the theory of BCK-algebra*; Iorgulescu 2008, *Algebras of logic as BCK algebras*; [Walendziak 2009](https://doi.org/10.32219/isms.69.2_281), *On commutative BE-algebras*; [Rump 2013](https://doi.org/10.2478/s11533-013-0302-0), *Quantum B-algebras*


### BE Algebras and Involutive BE Algebras

`PaperLib.Logic.QuantumAlgebra.BEAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/BEAlgebra.lean) · 118 public theorems · 15 definitions · 929 lines

This module formalizes BE algebras, bounded BE algebras, and involutive BE algebras together with their derived lattice-like operations $\Cup$, $\Cap$, $\odot$, $\oplus$, the relation $\le_Q$, definitional equivalence with involutive left-m-BE algebras, and their fundamental arithmetic identities.

**Main declarations**

- `BEAlgebra`, `BEAlgebra.cup`: BE algebras $(X, \to, 1)$ with preorder $x \le y \iff x \to y = 1$ and derived join $x \Cup y := (x \to y) \to y$.
- `BoundedBEAlgebra`, `BoundedBEAlgebra.bCompl`: bounded BE algebras with bottom element $0$ and complementation $x^* := x \to 0$.
- `InvolutiveBEAlgebra`, `InvolutiveBEAlgebra.cap`, `InvolutiveBEAlgebra.odot`, `InvolutiveBEAlgebra.oplus`, `InvolutiveBEAlgebra.leQ`, `InvolutiveBEAlgebra.odotPow`: involutive BE algebras ($x^{**} = x$) and their derived operations and relation.
- `InvolutiveBEAlgebra.equivInvolutiveLeftMBEAlgebra`: definitional equivalence ($\Phi$ and $\Psi$) between involutive BE algebras and involutive left-m-BE algebras.
- `BEAlgebra.imp_imp_self`, `BEAlgebra.le_cup`, `BoundedBEAlgebra.imp_bCompl_comm`, `BoundedBEAlgebra.le_bCompl_bCompl`, `InvolutiveBEAlgebra.bCompl_imp_comm`, `InvolutiveBEAlgebra.bCompl_imp_bCompl`, `InvolutiveBEAlgebra.bCompl_imp_imp`, `InvolutiveBEAlgebra.imp_imp_eq_bCompl_imp_bCompl_imp`, `InvolutiveBEAlgebra.bCompl_imp_self_eq`: basic identities for BE, bounded BE, and involutive BE algebras.
- `InvolutiveBEAlgebra.leQ_imp_cap_comm_and_cup`, `InvolutiveBEAlgebra.leQ_refl`, `InvolutiveBEAlgebra.leQ_antisymm`, `InvolutiveBEAlgebra.cap_eq_bCompl_cup_bCompl`, `InvolutiveBEAlgebra.cup_eq_bCompl_cap_bCompl`, `InvolutiveBEAlgebra.le_of_leQ`, `InvolutiveBEAlgebra.zero_leQ`, `InvolutiveBEAlgebra.leQ_one`, `InvolutiveBEAlgebra.zero_cap`, `InvolutiveBEAlgebra.cap_zero`, `InvolutiveBEAlgebra.one_cap`, `InvolutiveBEAlgebra.cap_one`, `InvolutiveBEAlgebra.cap_imp`, `InvolutiveBEAlgebra.imp_cup`, `InvolutiveBEAlgebra.cap_le_left`, `InvolutiveBEAlgebra.cap_le_right`, `InvolutiveBEAlgebra.le_cup_left`, `InvolutiveBEAlgebra.le_cup_right`, `InvolutiveBEAlgebra.cap_cap_right`, `InvolutiveBEAlgebra.cap_cap_left`: order and lattice-like identities in involutive BE algebras.
- `InvolutiveBEAlgebra.eq_of_leQ_of_imp_eq`, `InvolutiveBEAlgebra.imp_imp_imp_bCompl`, `InvolutiveBEAlgebra.imp_odot_cup`, `InvolutiveBEAlgebra.cap_imp_left`, `InvolutiveBEAlgebra.imp_odot_eq_of_leQ`, `InvolutiveBEAlgebra.imp_odot_bCompl`, `InvolutiveBEAlgebra.cup_cap_self`, `InvolutiveBEAlgebra.cap_cup_self`: further identities and absorption laws in involutive BE algebras.
- `Bool.instInvolutiveBEAlgebra`, `NonQWInvolutiveBE`: nontrivial finite models.

**Literature-linked results**

- *theorem, exact match* — Kim–Kim BE algebras, derived join cup, and bounded BE algebras with complementation. (10 declarations; Kim & Kim 2007)
- *theorem, exact match* — Involutive BE algebras, derived multiplicative/lattice-like operations, quantum relation leQ, and equivalence with involutive left-m-BE algebras. (12 declarations; Iorgulescu 2008)

**Sources**: [Kim & Kim 2007](https://openalex.org/W263046251), *On BE-algebras*; Iorgulescu 2008, *Algebras of logic as BCK algebras*


### Transitivity and Ideals in BE Algebras

`PaperLib.Logic.QuantumAlgebra.BEIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/BEIdeal.lean) · 19 public theorems · 2 definitions · 218 lines

This module formalizes transitive BE algebras (`BEAlgebra.IsTransitive`), Ahn and So's theorem that every self-distributive BE algebra is transitive, the fact that every BCK algebra is transitive, and the theory of ideals (`BEAlgebra.IsIdeal`) in BE algebras together with the characterization of ideals via top-element membership and right-implication modus ponens.

**Main declarations**

- `BEAlgebra.IsTransitive`: transitivity property $y \to z \le (x \to y) \to (x \to z)$ in a BE algebra.
- `BEAlgebra.IsTransitive.imp_le_imp_imp`, `BEAlgebra.IsTransitive.imp_imp_le_imp_imp`: order and implication inequalities in transitive BE algebras.
- `BEAlgebra.IsSelfDistributive.isTransitive`: every self-distributive BE algebra is transitive.
- `BCKAlgebra.isTransitive`: every BCK algebra is transitive.
- `BEAlgebra.IsIdeal`, `BEAlgebra.isIdeal_iff`: ideals $I \subseteq X$ of a BE algebra and their equivalence with $1 \in I$ and closedness under $x \to (y \to z) \in I \land y \in I \implies x \to z \in I$.
- `BEAlgebra.IsIdeal.nonempty`, `BEAlgebra.IsIdeal.one_mem`, `BEAlgebra.IsIdeal.imp_mem`, `BEAlgebra.IsIdeal.mem_of_imp_imp_mem`, `BEAlgebra.IsIdeal.mem_of_imp_mem`, `BEAlgebra.IsIdeal.mem_of_le`, `BEAlgebra.IsIdeal.cup_mem_left`, `BEAlgebra.isIdeal_univ`, `BEAlgebra.isIdeal_iInter`: closure and lattice properties of ideals in BE algebras.
- `Bool.isTransitive`, `Bool.isIdeal_singleton_true`: concrete verification on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Transitive BE algebras and Ahn–So theorem that every self-distributive (and every BCK) algebra is transitive. (5 declarations; Ahn & So 2008)
- *theorem, exact match* — Ahn–So ideals in BE algebras, characterization via top membership and nested detachment, and closure under intersection. (10 declarations; Ahn & So 2008; Kim & Kim 2007)

**Sources**: [Ahn & So 2008](https://doi.org/10.32219/isms.68.2_279), *On ideals and upper sets in BE-algebras*; [Kim & Kim 2007](https://openalex.org/W263046251), *On BE-algebras*


### Bridges Between Implication Algebras, Quasi-Implication Algebras, and Orthomodular Lattices

`PaperLib.Logic.QuantumAlgebra.ImplicationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/ImplicationBridge.lean) · 8 public theorems · 3 definitions · 378 lines

This module establishes two classical bridges in orthomodular quantum logic:

1. **Boolean implication algebras to quasi-implication algebras** (Hardegree 1981): every Abbott `ImplicationAlgebra` satisfies `(QI1)`–`(QI3)` and therefore yields a `QuasiImplicationAlgebra` sharing the implication operation (`ImplicationAlgebra.toQuasiImplicationAlgebra`). For any `BooleanAlgebra`, this induced structure agrees with the Sasaki-hook structure on `BooleanAlgebra.toComplOrthomodularLattice`.
2. **Kalmbach's characterizations of orthomodular lattices** (Kalmbach 1983): on any `Ortholattice L`, Husimi's orthomodular law `x ≤ y → y = x ⊔ (y ⊓ xᶜ)` is equivalent to:
- cancellation `x ≤ y → xᶜ ⊓ y = ⊥ → x = y`,
- either universal absorption identity `(∀ x y, x ⊔ y = x ⊔ (xᶜ ⊓ (x ⊔ y))) ∨ (∀ x y, x ⊓ y = x ⊓ (xᶜ ⊔ (x ⊓ y)))` (together with sharp failure of the pointwise disjunction on `BenzeneO6`), and
- non-existence of an injective ortholattice homomorphism from `BenzeneO6` (equivalently, no `Subortholattice L` isomorphic via `≃ₒ` to `BenzeneO6`).

**Main declarations**

- `ImplicationAlgebra.toQuasiImplicationAlgebra`, `ImplicationAlgebra.toQuasiImplicationAlgebra_qImp`, `BooleanAlgebra.toImplicationAlgebra_toQuasiImplicationAlgebra_eq`: Hardegree's embedding of Boolean implication algebras into quasi-implication algebras and Boolean agreement.
- `Ortholattice.orthomodular_iff_inf_compl_eq_bot_eq`, `Ortholattice.orthomodular_iff_sup_eq_and_inf_eq`, `Ortholattice.orthomodular_iff_sup_or_inf_eq`, `Ortholattice.orthomodular_iff_not_exists_injective_benzeneO6`, `Ortholattice.orthomodular_iff_not_exists_subortholattice_benzeneO6`: Kalmbach's characterizations of orthomodular lattices.
- `BenzeneO6.pointwise_kalmbach_disj_holds`: sharp non-orthomodular pointwise witness on `BenzeneO6`.

**Literature-linked results**

- *theorem, close match* — Embedding of Abbott implication algebras into quasi-implication algebras agreeing with the Sasaki hook on Boolean algebras. (3 declarations; Abbott 1967; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Characterizations of orthomodular lattices via cancellation, universal absorption, forbidden benzene hexagon O_6, and pointwise sharpness witness. (6 declarations; Beran 1985; Dvurečenskij & Pulmannová 2000)

**Sources**: [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices: Algebraic Approach*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Abbott 1967](https://openalex.org/W3027962536), *Semi-boolean algebra*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Implicative Ortholattices, Orthomodular Lattices, and Boolean Algebras

`PaperLib.Logic.QuantumAlgebra.ImplicativeOrtholattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/ImplicativeOrtholattice.lean) · 112 public theorems · 28 definitions · 1,168 lines

This module develops implicative BE algebras, implicative ortholattices, implicative orthomodular lattices, implicative Boolean algebras, and complete implicative ortholattices inside the implicational framework of involutive BE algebras, together with term-equivalences with `Ortholattice`, `ComplOrthomodularLattice`, `BooleanAlgebra`, and `CompleteOrtholattice`, subalgebras, isomorphisms, and separating witnesses. All proofs use only standard Lean axioms.

**Main declarations**

- `QuantumAlgebra.leL`: lattice order $x \le_L y \iff x = (x \to y^*)^*$ on involutive BE algebras.
- `QuantumAlgebra.ImplicativeBEAlgebra`, `QuantumAlgebra.ImplicativeOrtholattice`: implicative BE algebras and implicative ortholattices, with `leLPartialOrder` and `equivOrtholattice`.
- `QuantumAlgebra.ImplicativeOrthomodularLattice`, `equivComplOrthomodularLattice`: implicative orthomodular lattices and their term-equivalence with `ComplOrthomodularLattice`.
- `QuantumAlgebra.ImplicativeBooleanAlgebra`, `equivBooleanAlgebra`: implicative Boolean algebras, the divisibility law, and term-equivalence with `BooleanAlgebra`.
- `QuantumAlgebra.CompleteImplicativeOrtholattice`, `QuantumAlgebra.CompleteImplicativeOrthomodularLattice`: complete implicative ortholattices and conversions with `CompleteOrtholattice`.
- `QuantumAlgebra.ImplicativeSubalgebra`, `QuantumAlgebra.ImplicativeOrtholatticeEquiv`: subalgebras (including Boolean subalgebras) and isomorphisms of implicative ortholattices.
- `QuantumAlgebra.Bool.instImplicativeBooleanAlgebra`, `QuantumAlgebra.benzeneO6ImplicativeOrtholattice`, `QuantumAlgebra.not_cap_imp_self_benzeneO6`: concrete models and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Implicative BE algebras, lattice order leL, implicative ortholattices, and term-equivalence with ortholattices. (6 declarations; Iorgulescu 2008; Beran 1985)
- *theorem, exact match* — Term-equivalences with orthomodular lattices, Boolean algebras, and complete ortholattices, plus BenzeneO6 separation witness. (11 declarations; Iorgulescu 2008; Dvurečenskij & Pulmannová 2000)

**Sources**: Iorgulescu 2008, *Algebras of logic as BCK algebras*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices: Algebraic Approach*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*


### L-Algebras, KL-Algebras, CKL-Algebras, Hilbert Algebras, and Glivenko Algebras

`PaperLib.Logic.QuantumAlgebra.LAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/LAlgebra.lean) · 82 public theorems · 29 definitions · 885 lines

This module introduces Rump's hierarchy of L-algebras (`QuantumAlgebra.LAlgebra`) together with KL-algebras (`KLAlgebra`), CKL-algebras (`CKLAlgebra`), Hilbert algebras (`HilbertAlgebra`), bounded L-algebras (`BoundedLAlgebra`), and Glivenko algebras (`GlivenkoAlgebra`), along with homomorphisms (`LAlgebra.Hom`), isomorphisms (`LAlgebra.Equiv`), subalgebras (`LAlgebra.Subalgebra`), invariant and prime elements, definitional bridges to `BCKAlgebra` and self-distributive `BEAlgebra`s, and canonical models on `Bool` and Boolean algebras.

**Main declarations**

- `QuantumAlgebra.LAlgebra`, `QuantumAlgebra.KLAlgebra`, `QuantumAlgebra.CKLAlgebra`, `QuantumAlgebra.HilbertAlgebra`, `QuantumAlgebra.BoundedLAlgebra`, `QuantumAlgebra.GlivenkoAlgebra`: core algebraic hierarchy.
- `QuantumAlgebra.LAlgebra.toPartialOrder`, `QuantumAlgebra.LAlgebra.leftMul`, `QuantumAlgebra.LAlgebra.IsInvariantElem`, `QuantumAlgebra.LAlgebra.IsPrimeElem`: induced partial order, left multiplication maps $\sigma_x$, invariant elements, and prime elements.
- `QuantumAlgebra.CKLAlgebra.toBCKAlgebra`, `QuantumAlgebra.BCKAlgebra.toCKLAlgebra`, `QuantumAlgebra.CKLAlgebra.equivBCKAlgebra`, `QuantumAlgebra.HilbertAlgebra.isSelfDistributive`: bridges with `BCKAlgebra` and self-distributive `BEAlgebra`s.
- `QuantumAlgebra.LAlgebra.Hom`, `QuantumAlgebra.LAlgebra.Equiv`, `QuantumAlgebra.LAlgebra.Subalgebra`: morphisms, isomorphisms, and subalgebras across the L-algebra hierarchy.
- `QuantumAlgebra.Bool.instHilbertAlgebra`, `QuantumAlgebra.Bool.instGlivenkoAlgebra`, `QuantumAlgebra.BooleanAsLAlgebra`: concrete finite and Boolean models.

**Literature-linked results**

- *theorem, exact match* — Rump's L-, KL-, CKL-, Hilbert, bounded L-, and Glivenko algebra hierarchy and equivalence between CKL-algebras and cycloid BCK-algebras. (14 declarations; Rump 2008)

**Sources**: [Rump 2008](https://doi.org/10.1016/j.jalgebra.2008.05.033), *L-algebras, self-similarity, and l-groups*; [Iséki & Tanaka 1978](https://openalex.org/W2338454682), *An introduction to the theory of BCK-algebra*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Ideals, Quotients, Distributivity, and Prime Spectrum of L-Algebras

`PaperLib.Logic.QuantumAlgebra.LAlgebraIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/LAlgebraIdeal.lean) · 119 public theorems · 22 definitions · 1,281 lines

This module develops the ideal theory of L-algebras (`QuantumAlgebra.LAlgebra`):

- Ideals (`LAlgebra.Ideal`) satisfying detachment and absorption axioms `(I1)`–`(I4)`, minimal characterizations in KL-algebras (`Ideal.ofKL`) and CKL-algebras (`Ideal.ofCKL`), preimages (`Ideal.comap`), and kernels (`Ideal.ker`).
- Complete lattice structure on `LAlgebra.Ideal X`, ideal generation (`Ideal.span`, `Ideal.spanSingleton`), and the explicit iterated-`lMul` characterization of principal ideals in CKL-algebras (`Ideal.mem_span_singleton`).
- Ideal congruence `Ideal.EquivMod`, quotient L-algebras (`LAlgebra.Quotient`), the First Isomorphism Theorem (`Quotient.kerEquiv`), and the lattice correspondence theorem (`Quotient.idealOrderIso`).
- Rump–Vendramin's join formula (`Ideal.mem_sup_iff_exists_equiv`) and distributivity of the ideal lattice (`Ideal.instDistribLattice`), together with the Heyting implication `Ideal.lImp` giving `Ideal X` the structure of a Hilbert algebra (`Ideal.instHilbertAlgebra`).
- Prime ideals (`Ideal.IsPrime`), equivalence with `LAlgebra.IsPrimeElem` and meet-primeness, the Zariski-type prime spectrum (`LAlgebra.PrimeSpectrum`), simple L-algebras (`LAlgebra.IsSimple`), and concrete simple and non-simple witnesses.

**Main declarations**

- `QuantumAlgebra.LAlgebra.Ideal`, `QuantumAlgebra.LAlgebra.Ideal.ofKL`, `QuantumAlgebra.LAlgebra.Ideal.ofCKL`, `QuantumAlgebra.LAlgebra.Ideal.comap`, `QuantumAlgebra.LAlgebra.Ideal.ker`.
- `QuantumAlgebra.LAlgebra.Ideal.span`, `QuantumAlgebra.LAlgebra.Ideal.spanSingleton`, `QuantumAlgebra.LAlgebra.Ideal.instCompleteLattice`, `QuantumAlgebra.LAlgebra.Ideal.mem_span_singleton`.
- `QuantumAlgebra.LAlgebra.Ideal.EquivMod`, `QuantumAlgebra.LAlgebra.Quotient`, `QuantumAlgebra.LAlgebra.Quotient.mkHom`, `QuantumAlgebra.LAlgebra.Quotient.lift`, `QuantumAlgebra.LAlgebra.Quotient.kerEquiv`, `QuantumAlgebra.LAlgebra.Quotient.idealOrderIso`.
- `QuantumAlgebra.LAlgebra.Ideal.mem_sup_iff_exists_equiv`, `QuantumAlgebra.LAlgebra.Ideal.instDistribLattice`, `QuantumAlgebra.LAlgebra.Ideal.lImp`, `QuantumAlgebra.LAlgebra.Ideal.instHilbertAlgebra`.
- `QuantumAlgebra.LAlgebra.Ideal.IsPrime`, `QuantumAlgebra.LAlgebra.PrimeSpectrum`, `QuantumAlgebra.LAlgebra.IsSimple`, `QuantumAlgebra.Bool.isSimple`, `QuantumAlgebra.BooleanAsLAlgebra.not_isSimple_fin2_bool`.

**Literature-linked results**

- *theorem, exact match* — Ideals of L-algebras, quotient L-algebras, First Isomorphism Theorem, and lattice correspondence theorem. (13 declarations; Rump 2008)
- *theorem, close match* — Ideal join characterization, residuated frame/Hilbert structure on ideals, prime spectrum T_0 topology, and simple L-algebra witnesses. (15 declarations; Rump 2008; Davey & Priestley 2002)

**Sources**: [Rump 2008](https://doi.org/10.1016/j.jalgebra.2008.05.033), *L-algebras, self-similarity, and l-groups*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Operations and Semidirect Products of L-Algebras

`PaperLib.Logic.QuantumAlgebra.LAlgebraSemidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/LAlgebraSemidirect.lean) · 103 public theorems · 31 definitions · 1,125 lines

This module formalizes Rump's theory of L-algebra operations and semidirect products across the L-, KL-, CKL-, and Hilbert-algebra hierarchy, together with Rump's characterization of KL semidirect products, symmetric subalgebras and symmetric semidirect products for CKL- and Hilbert-algebra operations, the canonical self-operation on a Hilbert algebra, and concrete finite Boolean models.

**Main declarations**

- `QuantumAlgebra.LAlgebra.Operation`: L-algebra operations $\rho : Y \to \mathrm{End}(X)$ satisfying $\rho_1 = \mathrm{id}_X$ and $\rho_{u \cdot v} \circ \rho_u = \rho_{v \cdot u} \circ \rho_v$, together with `Operation.triv` and `Operation.compHom`.
- `QuantumAlgebra.LAlgebra.Prod`, `QuantumAlgebra.LAlgebra.Semidirect`, `QuantumAlgebra.LAlgebra.Semidirect.equivProd`: direct products and semidirect products $X \rtimes_\rho Y$ of L-algebras, canonical homomorphisms `inlHom`, `inrHom`, `sndHom`, and the equivalence with `LAlgebra.Prod` for the trivial operation.
- `QuantumAlgebra.LAlgebra.Semidirect.isKL_iff`, `QuantumAlgebra.KLAlgebra.Operation`, `QuantumAlgebra.KLAlgebra.Semidirect.instKLAlgebra`: Rump's characterization of when a semidirect product is a KL-algebra (`x ≤ ρ u x` for all `x, u`).
- `QuantumAlgebra.CKLAlgebra.Operation`, `QuantumAlgebra.CKLAlgebra.Operation.apply_apply`, `QuantumAlgebra.CKLAlgebra.symSubalgebra`, `QuantumAlgebra.CKLAlgebra.SymSemidirect`: CKL operations, idempotence $\rho_u(\rho_u(x)) = \rho_u(x)$, and the symmetric semidirect CKL subalgebra $\{ (x, u) \mid \rho_u(x) = x \}$.
- `QuantumAlgebra.HilbertAlgebra.Operation`, `QuantumAlgebra.HilbertAlgebra.selfOperation`, `QuantumAlgebra.HilbertAlgebra.SymSemidirect`: Hilbert operations, the self-operation $u \mapsto (x \mapsto u \cdot x)$, and the Hilbert algebra structure on the symmetric semidirect product.
- Concrete models on `Bool` and `BooleanAsLAlgebra (Fin 2 → Bool)` verifying non-triviality and sharpness across the hierarchy.

**Literature-linked results**

- *theorem, exact match* — L-algebra actions, semidirect products X |x_rho Y, and Rump's necessary and sufficient condition for KL semidirect products. (10 declarations; Rump 2008)
- *theorem, exact match* — CKL and Hilbert operations, idempotence, symmetric semidirect subalgebras, self-operations, and separation witnesses. (10 declarations; Rump 2008)

**Sources**: [Rump 2008](https://doi.org/10.1016/j.jalgebra.2008.05.033), *L-algebras, self-similarity, and l-groups*


### m-BE Algebras, Orthomodular Algebras, and De Morgan Duality

`PaperLib.Logic.QuantumAlgebra.MBEAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/MBEAlgebra.lean) · 42 public theorems · 15 definitions · 626 lines

This module develops Iorgulescu's multiplicative BE algebras (`LeftMBEAlgebra`, `RightMBEAlgebra`), their involutive refinements (`InvolutiveLeftMBEAlgebra`, `InvolutiveRightMBEAlgebra`), and left- and right-orthomodular algebras (`LeftOrthomodularAlgebra`, `OrthomodularAlgebra`, `RightOrthomodularAlgebra`), together with the canonical De Morgan duality equivalences exchanging left- and right-handed structures and concrete nontrivial instances on `Bool`.

**Main declarations**

- `LeftMBEAlgebra`, `LeftMBEAlgebra.mOplus`: left-m-BE algebras $(X, \odot, ^*, 1)$ with $0 := 1^*$ and derived disjunction $x \oplus y := (x^* \odot y^*)^*$.
- `InvolutiveLeftMBEAlgebra`, `LeftOrthomodularAlgebra`, `OrthomodularAlgebra`: involutive left-m-BE algebras and left-orthomodular (orthomodular) algebras satisfying $(x \odot y) \oplus ((x \odot y)^* \odot x) = x$.
- `RightMBEAlgebra`, `RightMBEAlgebra.rOdot`, `InvolutiveRightMBEAlgebra`, `RightOrthomodularAlgebra`: dual right-m-BE algebras $(X, \oplus, ^*, 0)$ with $1 := 0^*$, derived conjunction $x \odot y := (x^* \oplus y^*)^*$, and right-orthomodular algebras.
- `InvolutiveLeftMBEAlgebra.equivInvolutiveRightMBEAlgebra`, `LeftOrthomodularAlgebra.equivRightOrthomodularAlgebra`: bundled De Morgan equivalences between left- and right-handed involutive m-BE and orthomodular algebra structures on `X`.
- `Bool.instLeftMBEAlgebra`, `Bool.instInvolutiveLeftMBEAlgebra`, `Bool.instLeftOrthomodularAlgebra`, `Bool.instRightMBEAlgebra`, `Bool.instInvolutiveRightMBEAlgebra`, `Bool.instRightOrthomodularAlgebra`: canonical nontrivial two-element Boolean instances.

**Literature-linked results**

- *theorem, exact match* — Left- and right-handed m-BE, involutive m-BE, and orthomodular algebras with canonical De Morgan duality equivalences. (11 declarations; Iorgulescu 2008)

**Sources**: Iorgulescu 2008, *Algebras of logic as BCK algebras*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices: Algebraic Approach*


### Giuntini's Quantum-MV Algebras and Orthomodular Lattices

`PaperLib.Logic.QuantumAlgebra.QuantumMV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/QuantumMV.lean) · 64 public theorems · 10 definitions · 735 lines

This module formalizes Giuntini's quantum-MV (QMV) algebras (`QuantumMVAlgebra`), proves their definitional equivalence with Ciungu's quantum-Wajsberg algebras (`QuantumMVAlgebra.equivQuantumWajsbergAlgebra`), and establishes the Dvurečenskij–Pulmannová characterization connecting orthomodular lattices and quantum-MV algebras, together with Boolean, Hilbert-subspace, and six-element benzene ortholattice witnesses.

**Main declarations**

- `QuantumMVAlgebra`, `QuantumMVAlgebra.qmvMul`, `QuantumMVAlgebra.qmvCap`, `QuantumMVAlgebra.qmvCup`, `QuantumMVAlgebra.ext`: Giuntini's quantum-MV algebras and derived operations.
- `QuantumMVAlgebra.toQuantumWajsbergAlgebra`, `QuantumWajsbergAlgebra.toQuantumMVAlgebra`, `QuantumMVAlgebra.equivQuantumWajsbergAlgebra`: definitional equivalence between quantum-MV algebras and quantum-Wajsberg algebras.
- `ComplOrthomodularLattice.toQuantumMVAlgebra`, `ComplOrthomodularLattice.toQuantumMVAlgebra_qmvCap`, `ComplOrthomodularLattice.toQuantumMVAlgebra_qmvCap_comm_iff_distrib`, `ComplOrthomodularLattice.ofQuantumMVAlgebra`, `Ortholattice.exists_quantumMVAlgebra_iff_orthomodular`: the Dvurečenskij–Pulmannová theorem.
- `Bool.instQuantumMVAlgebra`, `ClosedSubmodule.instQuantumMVAlgebra`, `ClosedSubmodule.exists_qmvCap_ne_euclideanFin2`, `BenzeneO6.not_exists_quantumMVAlgebra`: concrete models and hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Giuntini's quantum-MV algebras and derived lattice-like and multiplicative quantum operations. (7 declarations; Giuntini 1996)
- *theorem, exact match* — Definitional equivalence between Giuntini quantum-MV algebras and Ciungu quantum-Wajsberg algebras. (4 declarations; Ciungu 2014; Giuntini 1996)
- *theorem, exact match* — Dvurečenskij–Pulmannová correspondence between orthomodular lattices and QMV algebras plus Hilbert-space and BenzeneO6 sharpness witnesses. (7 declarations; Dvurečenskij & Pulmannová 2000)

**Sources**: [Giuntini 1996](https://doi.org/10.1007/bf00372773), *Quantum MV algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*


### Supplement Algebras, Left/Right MV-Algebras, and Quantum-MV Algebras

`PaperLib.Logic.QuantumAlgebra.QuantumMVAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/QuantumMVAlgebra.lean) · 142 public theorems · 33 definitions · 1,365 lines

This module formalizes Gudder's supplement algebras (`SupplementAlgebra`), right- and left-MV algebras (`RightMVAlgebra`, `LeftMVAlgebra`), and Giuntini's right- and left-quantum-MV algebras (`RightQuantumMVAlgebra`, `LeftQuantumMVAlgebra`), establishing their definitional equivalences with involutive m-BE algebras, Chang's MV-algebras, and quantum-Wajsberg algebras, together with the canonical quantum-MV and quantum-Wajsberg algebras induced by any orthomodular lattice and an infinite Hilbert-space separation witness on `ClosedSubmodule ℝ (EuclideanSpace ℝ (Fin 2))` failing both MV-commutativity and BE join-commutativity.

**Main declarations**

- `SupplementAlgebra`, `SupplementAlgebra.sOdot`, `SupplementAlgebra.sCap`, `SupplementAlgebra.sCup`, `SupplementAlgebra.leS`, `SupplementAlgebra.equivInvolutiveRightMBEAlgebra`: Gudder's supplement algebras (S-algebras), their derived operations and De Morgan identities, and equivalence with involutive right-m-BE algebras.
- `InvolutiveLeftMBEAlgebra.mCap`, `InvolutiveLeftMBEAlgebra.mCup`, `InvolutiveLeftMBEAlgebra.leMM`, `InvolutiveLeftMBEAlgebra.leM`: derived lattice-like operations and relations on involutive left-m-BE algebras, with `@[simp]` bridges across `InvolutiveBEAlgebra` and `SupplementAlgebra`.
- `RightMVAlgebra`, `RightMVAlgebra.toMVAlgebra`, `MVAlgebra.toRightMVAlgebra`, `RightMVAlgebra.equivMVAlgebra`, `LeftMVAlgebra`, `LeftMVAlgebra.toRightMVAlgebra`, `RightMVAlgebra.toLeftMVAlgebra`, `LeftMVAlgebra.equivRightMVAlgebra`, `LeftMVAlgebra.equivMVAlgebra`: right- and left-MV algebras and their equivalences and `@[simp]` operation bridges with Chang's `MVAlgebra`.
- `RightQuantumMVAlgebra`, `LeftQuantumMVAlgebra`, `LeftQuantumMVAlgebra.equivRightQuantumMVAlgebra`, `QuantumWajsbergAlgebra.equivLeftQuantumMVAlgebra`, `LeftMVAlgebra.toLeftQuantumMVAlgebra`, `RightMVAlgebra.toRightQuantumMVAlgebra`: right- and left-quantum-MV algebras, their De Morgan and implicative equivalences, and embeddings of MV algebras into quantum-MV algebras.
- `ComplOrthomodularLattice.toLeftQuantumMVAlgebra`, `ComplOrthomodularLattice.toRightQuantumMVAlgebra`, `ComplOrthomodularLattice.toQuantumWajsbergAlgebra`, `ComplOrthomodularLattice.mCap_comm_iff_inf_sup_eq`, `ClosedSubmodule.instInfiniteEuclideanFin2`, `ClosedSubmodule.not_mCap_comm_closedSubmodule_euclideanFin2`, `ClosedSubmodule.exists_non_leftMVAlgebra_euclideanFin2`, `ClosedSubmodule.not_isSupComm_closedSubmodule_euclideanFin2`, `ClosedSubmodule.exists_infinite_quantumMV_and_quantumWajsberg_not_mv`: canonical quantum-MV and quantum-Wajsberg structures on orthomodular lattices (with `@[simp]` operation formulas) and an infinite Hilbert-space witness on closed subspaces of $\mathbb{R}^2$.
- `Bool.instSupplementAlgebra`, `Bool.instRightMVAlgebra`, `Bool.instLeftMVAlgebra`, `Bool.instRightQuantumMVAlgebra`, `Bool.instLeftQuantumMVAlgebra`: canonical two-element Boolean instances.

**Literature-linked results**

- *theorem, exact match* — Supplement algebras (S-algebras), derived Sasaki-type operations, and equivalence with involutive right-m-BE algebras. (10 declarations; Dvurečenskij & Pulmannová 2000; Iorgulescu 2008)
- *theorem, exact match* — Left- and right-MV algebras characterized by Łukasiewicz join symmetry and bundled equivalence with Chang MV-algebras. (7 declarations; Chang 1958; Ciungu 2014)
- *theorem, exact match* — Left/right QMV-algebras, orthomodular QMV/QW structures, and infinite closed-subspace witness separating QMV/QW from MV. (13 declarations; Giuntini 1996; Dvurečenskij & Pulmannová 2000)

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Giuntini 1996](https://doi.org/10.1007/bf00372773), *Quantum MV algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*; Iorgulescu 2008, *Algebras of logic as BCK algebras*


### Quantum-Wajsberg Algebras

`PaperLib.Logic.QuantumAlgebra.QuantumWajsberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/QuantumWajsberg.lean) · 48 public theorems · 5 definitions · 442 lines

This module formalizes quantum-Wajsberg (QW) algebras over involutive BE algebras, the characterization of `(QW)` by `(QW1)` and `(QW2)`, and the complete suite of arithmetic, order, and residuation properties of quantum-Wajsberg algebras, together with nontrivial witnesses and counterexamples.

**Main declarations**

- `InvolutiveBEAlgebra.SatisfiesQW1`, `InvolutiveBEAlgebra.SatisfiesQW2`: the two axioms equivalent to `(QW)`.
- `QuantumWajsbergAlgebra`: involutive BE algebras satisfying $x \to ((x \Cap y) \Cap (z \Cap x)) = (x \to y) \Cap (x \to z)$.
- `QuantumWajsbergAlgebra.ofQW1QW2`, `InvolutiveBEAlgebra.qw_iff_satisfiesQW1_and_satisfiesQW2`: equivalence between `(QW)` and `(QW1) ∧ (QW2)`.
- `QuantumWajsbergAlgebra.imp_cap_right`, `QuantumWajsbergAlgebra.imp_imp_cap`, `QuantumWajsbergAlgebra.leQ_bCompl_imp`, `QuantumWajsbergAlgebra.leQ_imp`, `QuantumWajsbergAlgebra.imp_eq_zero_iff`, `QuantumWajsbergAlgebra.bCompl_imp_cap_left`, `QuantumWajsbergAlgebra.cap_cap_self`, `QuantumWajsbergAlgebra.cup_cup_self`, `QuantumWajsbergAlgebra.cup_cap_left`, `QuantumWajsbergAlgebra.cap_cup_left`, `QuantumWajsbergAlgebra.cap_leQ_right`, `QuantumWajsbergAlgebra.right_leQ_cup`, `QuantumWajsbergAlgebra.cup_imp_left`, `QuantumWajsbergAlgebra.cup_imp_right`, `QuantumWajsbergAlgebra.le_iff_cap_eq`: basic identities of quantum-Wajsberg algebras.
- `QuantumWajsbergAlgebra.cup_eq_left_of_leQ`, `QuantumWajsbergAlgebra.bCompl_leQ_bCompl`, `QuantumWajsbergAlgebra.imp_leQ_imp_of_leQ_left`, `QuantumWajsbergAlgebra.imp_leQ_imp_of_leQ_right`, `QuantumWajsbergAlgebra.cap_leQ_cap_right`, `QuantumWajsbergAlgebra.cup_leQ_cup_right`: monotonicity with respect to `≤_Q`.
- `QuantumWajsbergAlgebra.cap_cap_cap`, `QuantumWajsbergAlgebra.leQ_trans`, `QuantumWajsbergAlgebra.leQPartialOrder`, `QuantumWajsbergAlgebra.cup_leQ_bCompl_imp`, `QuantumWajsbergAlgebra.bCompl_bCompl_imp_imp`, `QuantumWajsbergAlgebra.bCompl_imp_imp_bCompl`, `QuantumWajsbergAlgebra.imp_imp_swap`, `QuantumWajsbergAlgebra.imp_cup_imp`, `QuantumWajsbergAlgebra.cap_imp_cap`: partial order `≤_Q` and order identities.
- `QuantumWajsbergAlgebra.imp_imp_eq_odot_imp`, `QuantumWajsbergAlgebra.odot_le_of_leQ_imp`, `QuantumWajsbergAlgebra.le_imp_of_odot_le`, `QuantumWajsbergAlgebra.imp_odot_le`, `QuantumWajsbergAlgebra.odot_leQ_odot_right`, `QuantumWajsbergAlgebra.imp_odot_eq_of_leQ`, `QuantumWajsbergAlgebra.imp_odot_bCompl`: multiplication and residuation-like properties.
- `Bool.instQuantumWajsbergAlgebra`, `NonQWInvolutiveBE.not_satisfiesQW1`, `NonQWInvolutiveBE.not_satisfiesQW2`: nontrivial witness and sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Ciungu's quantum-Wajsberg algebras, equivalence of (QW) with (QW1)+(QW2), order properties, and counterexample failing QW. (13 declarations; Ciungu 2014)

**Sources**: [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*; Iorgulescu 2008, *Algebras of logic as BCK algebras*


### Quasi-Implication Algebras and Orthomodular Lattices

`PaperLib.Logic.QuantumAlgebra.QuasiImplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/QuasiImplication.lean) · 50 public theorems · 12 definitions · 761 lines

Hardegree (1981) introduced quasi-implication algebras as the implicational fragment of orthomodular quantum logic, axiomatizing the Sasaki hook $x \to_S y = x^\perp \sqcup (x \sqcap y)$ purely by three equational identities:

- `(QI1)` $(x \cdot y) \cdot x = x$,
- `(QI2)` $(x \cdot y) \cdot (x \cdot z) = (y \cdot x) \cdot (y \cdot z)$,
- `(QI3)` $((x \cdot y) \cdot (y \cdot x)) \cdot x = ((y \cdot x) \cdot (x \cdot y)) \cdot y$.

**Main declarations**

- `QuasiImplicationAlgebra`, `QuasiImplicationAlgebra.ext`: typeclass of Hardegree quasi-implication algebras and extensionality.
- `QuasiImplicationAlgebra.qImp_self_qImp`, `QuasiImplicationAlgebra.qImp_self_eq_qImp_qImp`, `QuasiImplicationAlgebra.qImp_self_eq`, `QuasiImplicationAlgebra.qImp_qImp_eq_qImp_qImp`, `QuasiImplicationAlgebra.topElem`, `QuasiImplicationAlgebra.qLe`, `QuasiImplicationAlgebra.toPartialOrder`, `QuasiImplicationAlgebra.qImp_qImp_eq_self_of_qImp_eq_self`: elementary identities, constant top element, and induced partial order.
- `BoundedQuasiImplicationAlgebra`, `BoundedQuasiImplicationAlgebra.ext`, `BoundedQuasiImplicationAlgebra.one_qImp`, `BoundedQuasiImplicationAlgebra.qImp_one`, `BoundedQuasiImplicationAlgebra.qImp_zero_qImp_zero`, `BoundedQuasiImplicationAlgebra.qCompl`, `BoundedQuasiImplicationAlgebra.qSup`, `BoundedQuasiImplicationAlgebra.qInf`, `BoundedQuasiImplicationAlgebra.toComplOrthomodularLattice`, `BoundedQuasiImplicationAlgebra.inf_eq_qImp_qImp_zero`: bounded quasi-implication algebras and their induced orthomodular lattice structure.
- `ComplOrthomodularLattice.toQuasiImplicationAlgebra`, `ComplOrthomodularLattice.toBoundedQuasiImplicationAlgebra`, `ComplOrthomodularLattice.sasakiHook_sasakiHook_compl_compl`, `ComplOrthomodularLattice.toBoundedQuasiImplicationAlgebra_toComplOrthomodularLattice`, `BoundedQuasiImplicationAlgebra.toComplOrthomodularLattice_toBoundedQuasiImplicationAlgebra`: Sasaki-hook quasi-implication structure on orthomodular lattices and exact round-trip theorems.
- `BooleanAlgebra.toBoundedQuasiImplicationAlgebra`, `Bool.instBoundedQuasiImplicationAlgebra`, `ModularM.instBoundedQuasiImplicationAlgebraSum`, `ModularM.not_qImp_exchange_of_nontrivial`: Boolean and non-Boolean orthomodular witnesses.

**Literature-linked results**

- *theorem, exact match* — Quasi-implication algebras, induced constant top/partial order, and cryptomorphism between bounded quasi-implication algebras and orthomodular lattices. (13 declarations; Dvurečenskij & Pulmannová 2000; Beran 1985)

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices: Algebraic Approach*


### Self-Similar L-Algebras and the Self-Similar Closure

`PaperLib.Logic.QuantumAlgebra.SelfSimilarClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/SelfSimilarClosure.lean) · 63 public theorems · 26 definitions · 1,390 lines

This module develops Rump's theory of self-similar L-algebras and the self-similar closure $S(X)$ of an arbitrary L-algebra $X$, including the canonical monoid structure on any self-similar L-algebra, the free monoid extension of left multiplication, Rump's congruence, the universal property of $S(X)$, preservation of the KL axiom, uniqueness of the self-similar closure up to isomorphism, and concrete witnesses on `Unit` and `Bool`.

**Main declarations**

- `QuantumAlgebra.LAlgebra.IsSelfSimilar`: self-similar L-algebras, where left multiplication by each $x \in X$ maps $\downarrow x = \{y \in X \mid y \le x\}$ bijectively onto $X$.
- `QuantumAlgebra.LAlgebra.IsSelfSimilar.subsingleton_of_finite`, `QuantumAlgebra.BoundedLAlgebra.subsingleton_of_isSelfSimilar`: finiteness and boundedness obstructions to nontrivial self-similar L-algebras.
- `QuantumAlgebra.LAlgebra.selfSimilarMonoid`: canonical `Monoid` structure on any self-similar L-algebra sharing `1` definitionally, with $a * b$ defined as the unique $w \le b$ satisfying $b \cdot w = a$, together with `mul_le_right`, `lMul_mul_self`, `mul_eq_iff`, `lMul_mul_assoc`, `lMul_right_mul`, and `IsSelfSimilar.hom_map_mul`.
- `QuantumAlgebra.LAlgebra.wordOf`, `QuantumAlgebra.LAlgebra.wordMul`, `QuantumAlgebra.LAlgebra.rumpRel`, `QuantumAlgebra.LAlgebra.rumpCon`: Rump's extension of $L$-multiplication to the free monoid $M(X)$ on $X \setminus \{1\}$ and the congruence $a \approx b \iff \forall c, d,\ (c \cdot a) \cdot d = (c \cdot b) \cdot d$.
- `QuantumAlgebra.LAlgebra.SelfSimilarClosure`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.isSelfSimilar`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.ofHom`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.ofHom_injective`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.instKLAlgebra`: the self-similar closure $S(X) = M(X) / {\approx}$, its canonical L-algebra and monoid instances, injectivity of the embedding $X \hookrightarrow S(X)$, and preservation of KL-algebras.
- `QuantumAlgebra.LAlgebra.SelfSimilarClosure.lift`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.lift_unique`, `QuantumAlgebra.LAlgebra.IsSelfSimilarClosure`, `QuantumAlgebra.LAlgebra.IsSelfSimilarClosure.equiv`, `QuantumAlgebra.LAlgebra.IsSelfSimilarClosure.mulEquiv`: universal property and uniqueness of the self-similar closure up to L-algebra and monoid isomorphism.
- `QuantumAlgebra.Unit.instHilbertAlgebra`, `QuantumAlgebra.Unit.isSelfSimilar`, `QuantumAlgebra.Bool.not_isSelfSimilar`, `QuantumAlgebra.LAlgebra.SelfSimilarClosure.boolMulEquiv`: concrete witnesses showing `Unit` is self-similar while `Bool` is not, and identifying `SelfSimilarClosure Bool` with `Multiplicative ℕ`.

**Literature-linked results**

- *theorem, exact match* — Self-similar L-algebras, triviality for finite and bounded algebras, and canonical monoid structure. (8 declarations; Rump 2008)
- *theorem, exact match* — Free monoid extension, Rump's congruence, universal property and uniqueness of the self-similar closure S(X), and S(Bool). (12 declarations; Rump 2008)

**Sources**: [Rump 2008](https://doi.org/10.1016/j.jalgebra.2008.05.033), *L-algebras, self-similarity, and l-groups*


### Softlattices, Widelattices, Orthosoftlattices, Orthowidelattices, and Modular Ortholattices

`PaperLib.Logic.QuantumAlgebra.SoftLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/SoftLattice.lean) · 93 public theorems · 25 definitions · 1,409 lines

This module develops Iorgulescu's algebraic relaxations of lattices and ortholattices—softlattices (`Softlattice`), bounded and orthosoftlattices (`BoundedSoftlattice`, `Orthosoftlattice`), widelattices (`Widelattice`), bounded and orthowidelattices (`BoundedWidelattice`, `Orthowidelattice`), and their orthomodular refinements (`OrthomodularSoftlattice`, `OrthomodularWidelattice`)—together with algebraic lattice/ortholattice constructors, modular ortholattices (`ModularOrtholattice`), and modular algebras (`ModularAlgebra`).

**Main declarations**

- `Lattice.ofAlgebraic`, `Lattice.top_inf_eq_self_iff_top_sup_eq_top`, `Lattice.bot_sup_eq_self_iff_bot_inf_eq_bot`, `BoundedOrder.ofAlgebraic`, `Ortholattice.ofOneDeMorgan`, `Ortholattice.inf_sup_sup_self_iff`, `Ortholattice.ext`, `ComplOrthomodularLattice.ofOM`, `ComplOrthomodularLattice.ext`, `IsModularLattice.iff_wmod`, `IsModularLattice.iff_vmod`: algebraic constructors, extensionality lemmas, and equivalences for lattices, ortholattices, and modular lattices.
- `Softlattice`, `BoundedSoftlattice`, `Orthosoftlattice`, `OrthomodularSoftlattice`: softlattice hierarchy and `@[ext]` lemmas.
- `Widelattice`, `BoundedWidelattice`, `Orthowidelattice`, `OrthomodularWidelattice`: widelattice hierarchy and `@[ext]` lemmas.
- `ModularOrtholattice`, `ModularAlgebra`: modular ortholattices and modular algebras over involutive left-m-BE algebras.
- `Orthosoftlattice.equivInvolutiveLeftMBE`, `Orthowidelattice.equivInvolutiveLeftMBE`, `OrthomodularSoftlattice.equivOrthomodularAlgebra`, `OrthomodularWidelattice.equivOrthomodularAlgebra`, `ModularAlgebra.equivModularOrtholattice`: canonical `Equiv`s across signatures.
- `Bool.instModularOrtholattice`, `Bool.instModularAlgebra`, `Fin.not_nonempty_ortholattice_three`: canonical witnesses and counterexamples.

**Literature-linked results**

- *theorem, exact match* — Equational lattice/ortholattice constructors, modular laws (Wmod)/(Vmod), Padmanabhan–Rudeanu theorem, and Fin 3 counterexample. (10 declarations; Padmanabhan & Rudeanu 2008; Grätzer 2011)
- *theorem, close match* — Non-absorptive softlattices, non-idempotent widelattices, modular algebras, and equivalences with m-BE and orthomodular algebras. (14 declarations; Iorgulescu 2008)

**Sources**: Iorgulescu 2008, *Algebras of logic as BCK algebras*; Padmanabhan & Rudeanu 2008, *Axioms for lattices and Boolean algebras*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices: Algebraic Approach*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Subtractive BCK Algebras, Subalgebras, Ideals, and Quotients

`PaperLib.Logic.QuantumAlgebra.SubtractiveBCK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/SubtractiveBCK.lean) · 79 public theorems · 30 definitions · 1,207 lines

This module formalizes BCK algebras in the subtractive $(X, \cdot, 0)$ convention of Imai and Iséki, where $x \le y \iff x \cdot y = 0$ and $0$ is the least element, together with their order-dual equivalence with implicational BCK algebras (`BCKAlgebra` on `Xᵒᵈ`), the derived meet operation $x \wedge y := y \cdot (y \cdot x)$, commutative BCK algebras, homomorphisms (`BCKHom`), subalgebras (`BCKSubalgebra`), ideals (`BCKIdeal`) and their Iséki–Tanaka elementwise generation characterization, ideal congruences and quotient BCK algebras (`BCKIdeal.Quotient`), direct products, poset-with-bottom BCK algebras, and Dudek's strict pseudo-commutator descent lemma.

**Main declarations**

- `SubtractiveBCKAlgebra`: BCK algebras $(X, \cdot, 0)$ satisfying (BCK1)–(BCK5) and $x \le y \iff x \cdot y = 0$.
- `SubtractiveBCKAlgebra.bckSub_self`, `SubtractiveBCKAlgebra.le_refl`, `SubtractiveBCKAlgebra.le_trans`, `SubtractiveBCKAlgebra.le_antisymm`, `SubtractiveBCKAlgebra.zero_le`, `SubtractiveBCKAlgebra.bckSub_zero`, `SubtractiveBCKAlgebra.bckSub_le_self`, `SubtractiveBCKAlgebra.bckSub_bckSub_le`, `SubtractiveBCKAlgebra.bckSub_left_comm`, `SubtractiveBCKAlgebra.bckSub_anti_left`, `SubtractiveBCKAlgebra.bckSub_mono_right`, `SubtractiveBCKAlgebra.bckSub_bckSub_bckSub`, `SubtractiveBCKAlgebra.bckSub_le_iff_bckSub_le`, `SubtractiveBCKAlgebra.toPartialOrder`, `SubtractiveBCKAlgebra.toOrderBot`: fundamental arithmetic and order calculus.
- `SubtractiveBCKAlgebra.toOrderDualBCKAlgebra`, `BCKAlgebra.toOrderDualSubtractiveBCKAlgebra`, `SubtractiveBCKAlgebra.equivOrderDualBCKAlgebra`, `BCKAlgebra.equivOrderDualSubtractiveBCKAlgebra`: order-dual equivalences between subtractive and implicational BCK algebras.
- `SubtractiveBCKAlgebra.bckMeet`, `SubtractiveBCKAlgebra.IsCommutative`, `SubtractiveBCKAlgebra.isCommutative_iff_forall_isGLB`: derived meet operation and characterization of commutative BCK algebras via greatest lower bounds.
- `BCKHom`: homomorphisms of subtractive BCK algebras.
- `BCKSubalgebra`: subalgebras of subtractive BCK algebras, their complete lattice structure, and generated subalgebras `BCKSubalgebra.closure`.
- `BCKIdeal`, `BCKIdeal.mem_closure_iff`, `BCKIdeal.Quotient`, `BCKIdeal.Quotient.lift`: ideals, the Iséki–Tanaka folded-subtraction generation characterization, ideal congruences, and the universal property of quotient BCK algebras.
- `Prod.instSubtractiveBCKAlgebra`, `Pi.instSubtractiveBCKAlgebra`, `OrderBot.toSubtractiveBCKAlgebra`: product BCK algebras and poset-with-least-element BCK algebras.
- `SubtractiveBCKAlgebra.bckSub_bckMeet_lt_of_ne_zero`: Dudek's strict descent inequality $(x \wedge y) \cdot (y \wedge x) < x$ for $x \ne 0$.

**Literature-linked results**

- *theorem, exact match* — Subtractive Imai–Iséki BCK algebras, order-dual equivalence with implicational BCK algebras, GLB meet characterization of commutativity. (8 declarations; Imai & Iséki 1966; Iséki & Tanaka 1978)
- *theorem, exact match* — BCK homomorphisms, subalgebras, Iséki–Tanaka ideal closure formula, ideal quotients, and poset-with-bottom BCK algebras. (8 declarations; Iséki & Tanaka 1978; Iorgulescu 2008)

**Sources**: [Imai & Iséki 1966](https://doi.org/10.3792/pja/1195522169), *On axiom systems of propositional calculi, XIV*; [Iséki & Tanaka 1978](https://openalex.org/W2338454682), *An introduction to the theory of BCK-algebra*; Iorgulescu 2008, *Algebras of logic as BCK algebras*


### Top-Element Adjunction, Alternating BCK-Sequences, Prolongation, and Varieties $\mathbf{V}_n$

`PaperLib.Logic.QuantumAlgebra.SubtractiveBCKSequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/SubtractiveBCKSequences.lean) · 69 public theorems · 20 definitions · 848 lines

This module extends `PaperLib.Logic.QuantumAlgebra.SubtractiveBCK` with:

- Imai--Iséki axiom constructor (`SubtractiveBCKAlgebra.ofImaiIseki`) and order lemmas (`bckSub_eq_zero_of_le`, `le_of_bckSub_eq_zero`),
- bundled BCK-algebra isomorphisms (`BCKEquiv`) with `EquivLike`, `@[ext]`, and order/maximal element preservation (`BCKEquiv.map_le_iff`, `BCKEquiv.isMax_iff`),
- top-element adjunction $X \cup \{\top\}$ (`SubtractiveBCKAlgebra.WithTop`) and $k$-fold iterated top extensions (`WithTop.iterate`, `WithTop.iterateHom`, `WithTop.card_iterate`),
- Traczyk's iterated and coupled alternating BCK-sequences (`SubtractiveBCKAlgebra.bckSeq`, `SubtractiveBCKAlgebra.bckSeqX`, `SubtractiveBCKAlgebra.bckSeqY`), antitonicity and stabilization (`bckSeq_antitone`, `bckSeq_eq_of_eq_succ`), and the universal four-term alternating chains (`bckSeqX_four_chain`, `bckSeqY_four_chain`),
- prolongation predicates (`CanProlongStep4`, `CanProlong`), Traczyk's varieties $\mathbf{V}_n$ (`IsNCommutative`, `IsStrictlyNCommutative`), Dudek's positive prolongation theorems for commutative and linearly ordered subtractive BCK-algebras (`canProlong_of_isCommutative`, `canProlong_of_linearOrder`), homomorphism/isomorphism invariance (`BCKHom.map_bckSeq`, `BCKHom.not_canProlongStep4_of_injective`, `BCKEquiv.isNCommutative_iff`), and a canonical nontrivial commutative linearly ordered witness on `Bool`.

**Main declarations**

- `SubtractiveBCKAlgebra.ofImaiIseki`: constructor from Imai--Iséki's five axioms.
- `BCKEquiv`: bundled isomorphism of subtractive BCK-algebras.
- `SubtractiveBCKAlgebra.WithTop`, `SubtractiveBCKAlgebra.WithTop.iterate`, `SubtractiveBCKAlgebra.WithTop.iterateHom`, `SubtractiveBCKAlgebra.WithTop.card_iterate`: top-element adjunction and finite cardinality law.
- `SubtractiveBCKAlgebra.bckSeq`, `SubtractiveBCKAlgebra.bckSeqX`, `SubtractiveBCKAlgebra.bckSeqY`, `SubtractiveBCKAlgebra.bckSeqX_four_chain`, `SubtractiveBCKAlgebra.bckSeqY_four_chain`: iterated and coupled BCK-sequences and universal four-term chains.
- `SubtractiveBCKAlgebra.CanProlongStep4`, `SubtractiveBCKAlgebra.CanProlong`, `SubtractiveBCKAlgebra.IsNCommutative`, `SubtractiveBCKAlgebra.IsStrictlyNCommutative`, `SubtractiveBCKAlgebra.canProlong_of_isCommutative`, `SubtractiveBCKAlgebra.canProlong_of_linearOrder`: prolongation predicates, varieties $\mathbf{V}_n$, and Dudek's prolongation criteria.

**Literature-linked results**

- *theorem, exact match* — Imai–Iséki presentation, bundled BCK isomorphisms, and k-fold top-element adjunction. (5 declarations; Iséki & Tanaka 1978; Iorgulescu 2008)
- *theorem, close match* — Alternating BCK sequences, stabilization, prolongation predicates, varieties V_n, and prolongation for commutative/linear BCK algebras. (11 declarations; Iorgulescu 2008; Blok & Van Alten 2002)

**Sources**: [Iséki & Tanaka 1978](https://openalex.org/W2338454682), *An introduction to the theory of BCK-algebra*; Iorgulescu 2008, *Algebras of logic as BCK algebras*; [Blok & Van Alten 2002](https://doi.org/10.1007/s000120200000), *The finite embeddability property for residuated lattices, pocrims and BCK-algebras*


### Wajsberg Equivalences with Join-Commutative BE/BCK/QW and MV Algebras

`PaperLib.Logic.QuantumAlgebra.WajsbergEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/WajsbergEquivalence.lean) · 41 public theorems · 12 definitions · 422 lines

This module establishes the structural passages and bundled definitional equivalences connecting Mordchaj Wajsberg's implication-negation algebras (`WajsbergAlgebra`) with join-commutative bounded and involutive BE algebras, join-commutative bounded BCK algebras, self-distributive involutive BE algebras, Chang's `MVAlgebra`, left- and right-MV algebras (`LeftMVAlgebra`, `RightMVAlgebra`), and join-commutative quantum-Wajsberg algebras (`QuantumWajsbergAlgebra`), together with the canonical embedding `WajsbergAlgebra.toQuantumWajsbergAlgebra` and the Hilbert-space non-Wajsberg corollary on `ClosedSubmodule ℝ (EuclideanSpace ℝ (Fin 2))`.

**Main declarations**

- `BoundedBEAlgebra.toWajsbergAlgebraOfIsSupComm`, `InvolutiveBEAlgebra.toWajsbergAlgebraOfIsSelfDistributive`: Wajsberg algebra structures induced by join-commutative bounded BE algebras and by self-distributive involutive BE algebras.
- `WajsbergAlgebra.toBoundedBCKAlgebra`, `WajsbergAlgebra.toInvolutiveBEAlgebra`, `WajsbergAlgebra.isSupComm_toInvolutiveBEAlgebra`: canonical bounded BCK and join-commutative involutive BE algebra structures induced by a Wajsberg algebra.
- `WajsbergAlgebra.equivSupCommInvolutiveBEAlgebra`, `WajsbergAlgebra.equivSupCommBoundedBEAlgebra`, `WajsbergAlgebra.equivSupCommBoundedBCKAlgebra`: bundled definitional equivalences between Wajsberg algebras and join-commutative involutive BE, bounded BE, and bounded BCK algebras on a carrier `X`.
- `WajsbergAlgebra.equivMVAlgebra`, `WajsbergAlgebra.equivLeftMVAlgebra`, `WajsbergAlgebra.equivRightMVAlgebra`: bundled definitional equivalences between Wajsberg algebras and Chang, left-, and right-MV algebras on `X`.
- `WajsbergAlgebra.toQuantumWajsbergAlgebra`, `WajsbergAlgebra.equivSupCommQuantumWajsbergAlgebra`: canonical quantum-Wajsberg structure on any Wajsberg algebra and bundled equivalence with join-commutative quantum-Wajsberg algebras on `X`.
- `ClosedSubmodule.not_exists_wajsbergAlgebra_euclideanFin2`: concrete separation showing that the infinite orthomodular quantum-Wajsberg algebra `ClosedSubmodule ℝ (EuclideanSpace ℝ (Fin 2))` does not arise from any Wajsberg algebra.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Wajsberg algebras with join-commutative bounded/involutive BE, bounded BCK, and quantum-Wajsberg algebras. (9 declarations; Ciungu 2014; Martínez 1990)
- *theorem, exact match* — Equivalence between Wajsberg algebras and MV/left-MV/right-MV algebras and Hilbert-space non-Wajsberg witness. (4 declarations; Chang 1958; Mundici 1986; Dvurečenskij & Pulmannová 2000)

**Sources**: [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1986](https://openalex.org/W2340110558), *MV-algebras are categorically equivalent to bounded commutative BCK-algebras*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*


### Pre-Wajsberg, Implicative-Orthomodular, and Meta-Wajsberg Algebras

`PaperLib.Logic.QuantumAlgebra.WeakWajsberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/QuantumAlgebra/WeakWajsberg.lean) · 52 public theorems · 17 definitions · 708 lines

This module extends the theory of involutive BE algebras and quantum-Wajsberg algebras (`QuantumWajsberg`) with the three principal generalizations introduced by Ciungu: pre-Wajsberg algebras (`PreWajsbergAlgebra`, satisfying `(QW₁)`), implicative-orthomodular algebras (`ImplicativeOrthomodularAlgebra`, satisfying `(QW₂)`), and meta-Wajsberg algebras (`MetaWajsbergAlgebra`, satisfying `(QW₃)`).

**Main declarations**

- `InvolutiveBEAlgebra.bCompl_imp_bCompl_imp_self`, `InvolutiveBEAlgebra.bCompl_cap_cap`, `InvolutiveBEAlgebra.bCompl_cap_imp_bCompl_imp`: further identities in involutive BE algebras.
- `InvolutiveBEAlgebra.IsMetaWajsberg`, `InvolutiveBEAlgebra.IsIOM`, `InvolutiveBEAlgebra.IsIOM'`, `InvolutiveBEAlgebra.IsIOM''`: axiom predicates on involutive BE algebras.
- `PreWajsbergAlgebra`, `ImplicativeOrthomodularAlgebra`, `MetaWajsbergAlgebra`: bundled typeclasses for `(QW₁)`, `(QW₂)`, and `(QW₃)` algebras with `@[ext]` lemmas.
- `InvolutiveBEAlgebra.isIOM_tfae`, `InvolutiveBEAlgebra.satisfiesQW2_iff_isIOM`, `InvolutiveBEAlgebra.satisfiesQW1_of_isMetaWajsberg_of_satisfiesQW2`, `QuantumWajsbergAlgebra.ofMetaWajsbergOfQW2`, `QuantumWajsbergAlgebra.ofMetaWajsbergOfIOM`, `InvolutiveBEAlgebra.qw_tfae_weak`: structural characterizations and class intersections.
- `Bool.instPreWajsbergAlgebra`, `Bool.instImplicativeOrthomodularAlgebra`, `Bool.instMetaWajsbergAlgebra`, `IOMNotPreW`, `MetaWNotPreW`: canonical two-element Boolean witnesses and finite separation models.

**Literature-linked results**

- *theorem, exact match* — Ciungu's weak quantum-Wajsberg hierarchy: preW, IOM, metaW algebras, QW = preW ∩ IOM = metaW ∩ IOM, and finite separations. (19 declarations; Ciungu 2014)

**Sources**: [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*


