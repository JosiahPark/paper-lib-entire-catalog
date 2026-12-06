# Blueprint

Area `PaperLib.Algebra.Blueprint` of DeepMind's PaperLib: 8 modules, 406 public theorems, 210 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 77 | Ordered Blueprints, Quotients, Algebraic Hulls, and Blueprint Algebras |
| `F1pm` | 45 | $\mathbb{F}_1^\pm$-Algebras and Idempotent Quotients |
| `Module` | 85 | Ordered Blue Modules, Coproducts, Products, and Quotients |
| `MonomialBlueprint` | 22 | Monomial Ordered Blueprints of Rings and Idempotent Semirings |
| `OrderedMonoid` | 61 | Multiplicative Preorders, Pointed $M$-Sets, and Tensor Products of $M$-Sets |
| `OrderedSemiring` | 36 | Additive and Multiplicative Preorders on Semirings |
| `PointedMonoidAlgebra` | 37 | Pointed-Monoid Semiring Algebra |
| `TensorProduct` | 43 | Tensor Products, Tensor Powers, and Tensor Algebras of Ordered Blue Modules |

### Ordered Blueprints, Quotients, Algebraic Hulls, and Blueprint Algebras

`PaperLib.Algebra.Blueprint.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/Defs.lean) · 77 public theorems · 43 definitions · 1,074 lines

This module defines the core objects and morphisms of Lorscheid's theory of ordered blueprints:

1. **Ordered blueprints (`OrderedBlueprint`, `OrderedBlueprint.IsComm`)**: triples $(B^\bullet, B^+, \le)$ consisting of an ordered semiring `B.Plus` (commutative when `[B.IsComm]`, allowing non-commutative tensor and exterior algebras) and an absorbing multiplicative submonoid `B.bullet` that additively generates `B.Plus`.
2. **Morphisms and equivalences (`OrderedBlueprint.Hom`, `OrderedBlueprint.Equiv`)**: order-preserving semiring morphisms sending `B.bullet` into `C.bullet`, together with bundled isomorphisms.
3. **Quotients and algebraic hulls (`OrderedBlueprint.quot`, `OrderedBlueprint.quotGen`, `OrderedBlueprint.hull`)**: quotients by semiring preorders, generated quotients $B \sslash \langle H \rangle$, and the algebraic hull $B^{\mathrm{hull}}$ whose induced partial order is discrete (`=`), with universal properties `OrderedBlueprint.lift`, `OrderedBlueprint.quotGenLift`, and `OrderedBlueprint.hullLiftRingHom`.
4. **Pointed-monoid blueprints (`OrderedBlueprint.ofMonoid`, `OrderedBlueprint.ofMonoidQuot`)**: discrete ordered blueprints $(D, \widetilde{D}, =)$ and presented blueprints $D \sslash \langle H \rangle$ attached to a pointed monoid `D`.
5. **Blueprint algebras (`BlueprintAlgebra`, `BlueprintAlgHom`, `BlueprintAlgEquiv`)**: (possibly non-commutative) $B$-algebras over a commutative ordered blueprint `B`.

**Main declarations**

- `Blueprint.OrderedBlueprint`, `Blueprint.OrderedBlueprint.IsComm`
- `Blueprint.OrderedBlueprint.Hom`, `Blueprint.OrderedBlueprint.Equiv`
- `Blueprint.OrderedBlueprint.quot`, `Blueprint.OrderedBlueprint.quotGen`, `Blueprint.OrderedBlueprint.hull`, `Blueprint.OrderedBlueprint.hullLiftRingHom`
- `Blueprint.OrderedBlueprint.ofMonoid`, `Blueprint.OrderedBlueprint.ofMonoidQuot`
- `Blueprint.BlueprintAlgebra`, `Blueprint.BlueprintAlgHom`, `Blueprint.BlueprintAlgEquiv`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Głazek 2002](https://doi.org/10.1007/978-94-015-9964-1), *A Guide to the Literature on Semirings and their Applications in Mathematics and Information Sciences*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Manes & Benson 1985](https://doi.org/10.1007/bf02572645), *The inverse semigroup of a sum-ordered semiring*


### $\mathbb{F}_1^\pm$-Algebras and Idempotent Quotients

`PaperLib.Algebra.Blueprint.F1pm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/F1pm.lean) · 45 public theorems · 25 definitions · 996 lines

This module develops $\mathbb{F}_1^\pm$, $\mathbb{F}_1^\pm$-algebras, and idempotent quotients of ordered blueprints:

1. **The ordered blueprint $\mathbb{F}_1^\pm$ (`F1pmElem`, `f1pm`, `F1pmPair`, `f1pmPairEquiv`)**: the blueprint $(\{0, 1, \epsilon\}, \mathbb{N} \oplus \mathbb{N}\epsilon, \langle 0 \le 1 + \epsilon \rangle)$ with $\epsilon^2 = 1$, together with the explicit order-preserving semiring isomorphism `f1pmPairEquiv : f1pm.Plus ≃+* F1pmPair`, separation `1 ≠ ε`, `1 + ε ∉ f1pm.bullet`, and `f1pmBulletEquiv : F1pmElem ≃* f1pm.bullet`.
2. **$\mathbb{F}_1^\pm$-algebras (`F1pmAlgebra`)**: ordered blueprints equipped with a distinguished element `ε ∈ B.bullet` satisfying `ε * ε = 1` and `0 ≤ 1 + ε` (equivalently, blueprint morphisms `f1pm → B` via `f1pmHomEquiv`), closed under quotients, algebraic hulls, and $B$-algebras (`f1pmAlgebraOfAlgebra`).
3. **Idempotent ordered blueprints (`OrderedBlueprint.idem`)**: the quotient $C^{\mathrm{idem}} = C \sslash \langle 1 \equiv 1 + 1 \rangle$, its universal semiring lift `OrderedBlueprint.idemLiftRingHom` into idempotent semirings, and the induced $B^{\mathrm{idem}, +}$-algebra structure `BlueprintAlgebra.instAlgebraIdem` on quotients of $B$-algebras.

**Main declarations**

- `Blueprint.F1pmElem`, `Blueprint.f1pm`, `Blueprint.f1pmEps`, `Blueprint.F1pmPair`, `Blueprint.f1pmPairEquiv`, `Blueprint.one_ne_f1pmEps`, `Blueprint.one_add_f1pmEps_notMem_bullet`, `Blueprint.f1pmBulletEquiv`
- `Blueprint.F1pmAlgebra`, `Blueprint.f1pmAlgebraOfAlgebra`, `Blueprint.f1pmHomEquiv`
- `Blueprint.OrderedBlueprint.idem`, `Blueprint.OrderedBlueprint.idemMk`, `Blueprint.OrderedBlueprint.idemLiftRingHom`, `Blueprint.BlueprintAlgebra.instAlgebraHull`, `Blueprint.BlueprintAlgebra.instAlgebraIdem`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Głazek 2002](https://doi.org/10.1007/978-94-015-9964-1), *A Guide to the Literature on Semirings and their Applications in Mathematics and Information Sciences*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2014](https://doi.org/10.1016/j.jnt.2014.04.006), *Blueprints — towards absolute arithmetic?*; [Lorscheid 2018](https://doi.org/10.1365/s13291-018-0177-x), *𝔽₁ for Everyone*; [Lorscheid 2022](https://doi.org/10.1216/rmj.2022.52.189), *Tropical geometry over the tropical hyperfield*


### Ordered Blue Modules, Coproducts, Products, and Quotients

`PaperLib.Algebra.Blueprint.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/Module.lean) · 85 public theorems · 46 definitions · 1,405 lines

This module develops Lorscheid's theory of ordered blue modules over an ordered blueprint `B`:

1. **Ordered blue modules (`BlueprintModule`)**: triples $(M^\bullet, M^+, \le)$ consisting of an ordered $B^+$-module `M.Plus` (with monotonicity `(b₁, m₁) ≤ (b₂, m₂) → b₁ • m₁ ≤ b₂ • m₂`) and a pointed $B^\bullet$-subset `M.bullet` additively generating `M.Plus`.
2. **Morphisms and equivalences (`BlueprintModule.Hom`, `BlueprintModule.Equiv`)**: order-preserving $B^+$-linear maps carrying `M.bullet` into `N.bullet`, together with bundled isomorphisms.
3. **Module preorders, quotients, and algebraic hull (`ModulePreorder`, `modulePreorderGen`, `modulePreorderGen_iff_reflTransGen`, `BlueprintModule.quot`, `BlueprintModule.quotGen`, `BlueprintModule.hull`)**: additive $B$-preorders compatible with monotone scalar multiplication, their two-sided step-chain characterization, quotient modules $M /\!/\!/ \mathfrak{r}$, generated quotients $M /\!/\!/ \langle L \rangle$, and the discrete algebraic hull $M^{\mathrm{hull}}$ with universal lift `BlueprintModule.hullLiftLinearMap`.
4. **Canonical constructions (`OrderedBlueprint.toModule`, `BlueprintAlgebra.toModule`, `BlueprintModule.pi`, `BlueprintModule.sigma`)**: free modules $B^n$, finite products $\prod_{i \in I} M_i$, and direct-sum coproducts $\bigoplus_{i \in I} M_i$ together with the `PointedWedge` isomorphism `BlueprintModule.sigmaBulletEquiv` identifying $(\bigoplus_i M_i)^\bullet$ with $\bigvee_i M_i^\bullet$.

**Main declarations**

- `Blueprint.BlueprintModule`, `Blueprint.BlueprintModule.Hom`, `Blueprint.BlueprintModule.Equiv`
- `Blueprint.ModulePreorder`, `Blueprint.modulePreorderGen`, `Blueprint.modulePreorderGen_iff_reflTransGen`
- `Blueprint.BlueprintModule.quot`, `Blueprint.BlueprintModule.quotGen`, `Blueprint.BlueprintModule.hull`, `Blueprint.BlueprintModule.hullLiftLinearMap`
- `Blueprint.OrderedBlueprint.toModule`, `Blueprint.BlueprintAlgebra.toModule`, `Blueprint.BlueprintModule.pi`, `Blueprint.BlueprintModule.sigma`, `Blueprint.BlueprintModule.sigmaBulletEquiv`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2018](https://doi.org/10.1017/fms.2018.17), *The Geometry of Blueprints Part II: Tits–Weyl Models of Algebraic Groups*; [Lorscheid 2016](https://doi.org/10.4171/157-1/4), *A blueprinted view on 𝔽₁-geometry*; [López Peña & Lorscheid 2012](https://doi.org/10.1016/j.crma.2012.05.001), *Projective geometry for blueprints*


### Monomial Ordered Blueprints of Rings and Idempotent Semirings

`PaperLib.Algebra.Blueprint.MonomialBlueprint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/MonomialBlueprint.lean) · 22 public theorems · 20 definitions · 990 lines

This module constructs Lorscheid's monomial ordered blueprints associated to rings and idempotent commutative semirings:

1. **Monomial ordered blueprints of rings (`ringMon`, `ringMonHullEquiv`)**: $R^{\mathrm{mon}} = R^\bullet \sslash \langle 1 \cdot b \le \sum 1 \cdot a_i \mid b = \sum a_i \rangle$, its $\mathbb{F}_1^\pm$-algebra structure ($\epsilon = -1$), injectivity of `ringMonMk`, multiplicative equivalence `ringMonBulletEquiv : R ≃* (ringMon R).bullet`, the ring isomorphism `ringMonHullEquiv : (ringMon R).hull.Plus ≃+* R`, and the exact sum criterion `zero_le_sum_ringMon_iff`.
2. **Monomial ordered blueprints of idempotent semirings (`idempSemiringMon`, `idempSemiringMonIdemEquiv`)**: $S^{\mathrm{mon}} = S^\bullet \sslash \Omega_S$, its $\mathbb{F}_1^\pm$-algebra structure ($\epsilon = 1$), the downward-closed three-valued bend preorder proving injectivity of `idempSemiringMonMk` and `zero_le_sum_idempSemiringMon_iff`, multiplicative equivalence `idempSemiringMonBulletEquiv : S ≃* (idempSemiringMon S).bullet`, and the semiring isomorphism `idempSemiringMonIdemEquiv : (idempSemiringMon S).idem.Plus ≃+* S`.

**Main declarations**

- `Blueprint.ringMon`, `Blueprint.ringMonMk`, `Blueprint.ringMonEval`, `Blueprint.ringMonBulletEquiv`, `Blueprint.ringMonHullEquiv`, `Blueprint.zero_le_sum_ringMon_iff`
- `Blueprint.idempRel`, `Blueprint.idempSemiringMon`, `Blueprint.idempSemiringMonMk`, `Blueprint.idempEval`, `Blueprint.idempSemiringMonBulletEquiv`, `Blueprint.idempSemiringMonIdemEquiv`, `Blueprint.zero_le_sum_idempSemiringMon_iff`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2022](https://doi.org/10.1216/rmj.2022.52.189), *Tropical geometry over the tropical hyperfield*; [Lorscheid 2022](https://doi.org/10.1090/tran/8870), *A unifying approach to tropicalization*; [Lorscheid 2014](https://doi.org/10.1016/j.jnt.2014.04.006), *Blueprints — towards absolute arithmetic?*


### Multiplicative Preorders, Pointed $M$-Sets, and Tensor Products of $M$-Sets

`PaperLib.Algebra.Blueprint.OrderedMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/OrderedMonoid.lean) · 61 public theorems · 24 definitions · 993 lines

This module develops the monoid and $M$-set constructions underlying ordered blueprints:

1. **Multiplicative preorders and ordered quotients** (`MonoidPreorder`): two-sided multiplicative preorders on a magma or monoid `M`, their complete lattice and inductive closure `monoidPreorderGen`, the induced congruence `equivCon`, the ordered quotient monoid `MonoidPreorder.Quotient`, and the universal property for `OrderMonoidHom`.
2. **Coproducts of pointed sets and pointed $M$-sets** (`PointedWedge`): the wedge sum $\bigvee_{i \in I} X_i$ identifying all basepoints `0`, with canonical `MulActionWithZero` and universal property `PointedWedge.lift` / `PointedWedge.liftActionEquiv`.
3. **Tensor products of $M$-sets** (`MonoidTensor`, `MonoidBilHom`): quotients of `X₁ × X₂` by `(m • x₁, x₂) ~ (x₁, m • x₂)`, inherited `MulActionWithZero` over pointed commutative monoids, and the bijection `MonoidTensor.liftEquiv` between $M$-bilinear maps and $M$-equivariant maps.

**Main declarations**

- `Blueprint.MonoidPreorder`, `Blueprint.monoidPreorderGen`, `Blueprint.MonoidPreorder.equivCon`, `Blueprint.MonoidPreorder.Quotient`, `Blueprint.MonoidPreorder.quotMk`, `Blueprint.MonoidPreorder.lift`, `Blueprint.MonoidPreorder.liftEquiv`
- `Blueprint.PointedWedge`, `Blueprint.PointedWedge.mk`, `Blueprint.PointedWedge.lift`, `Blueprint.PointedWedge.liftAction`, `Blueprint.PointedWedge.liftActionEquiv`
- `Blueprint.MonoidBilHom`, `Blueprint.MonoidTensor`, `Blueprint.MonoidTensor.tmul`, `Blueprint.MonoidTensor.lift`, `Blueprint.MonoidTensor.liftEquiv`

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2018](https://doi.org/10.1017/fms.2018.17), *The Geometry of Blueprints Part II: Tits–Weyl Models of Algebraic Groups*; [Lorscheid 2016](https://doi.org/10.4171/157-1/4), *A blueprinted view on 𝔽₁-geometry*


### Additive and Multiplicative Preorders on Semirings

`PaperLib.Algebra.Blueprint.OrderedSemiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/OrderedSemiring.lean) · 36 public theorems · 12 definitions · 634 lines

This module develops two-sided additive and multiplicative preorders on semirings (`SemiringPreorder`), used to define ordered semiring quotients of ordered blueprints and algebras over them:

1. **Semiring preorders and complete lattice (`SemiringPreorder`, `semiringPreorderGen`)**: reflexive, transitive relations compatible with addition and left/right multiplication on a (not necessarily commutative) semiring `S`, their complete lattice, inductive closure `semiringPreorderGen`, pullback `SemiringPreorder.comap`, and two-sided step-chain characterization `semiringPreorderGen_iff_reflTransGen`.
2. **Ordered quotient semirings (`SemiringPreorder.Quotient`)**: the ring congruence `equivCon` (`r a b ∧ r b a`), the ordered semiring quotient `r.Quotient` (equipped with `Semiring`, `CommSemiring`, `Ring`, `CommRing`, `PartialOrder`, `IsOrderedAddMonoid`, `MulLeftMono`, `MulRightMono`, and `Algebra` instances), canonical quotient map `quotMk : S →+* r.Quotient`, and universal bijection `liftEquiv` into `OrderRingHom` (`→+*o`).

**Main declarations**

- `Blueprint.SemiringPreorder`, `Blueprint.semiringPreorderGen`, `Blueprint.semiringPreorderGen_iff_reflTransGen`
- `Blueprint.SemiringPreorder.equivCon`, `Blueprint.SemiringPreorder.Quotient`, `Blueprint.SemiringPreorder.quotMk`, `Blueprint.SemiringPreorder.lift`, `Blueprint.SemiringPreorder.liftEquiv`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Głazek 2002](https://doi.org/10.1007/978-94-015-9964-1), *A Guide to the Literature on Semirings and their Applications in Mathematics and Information Sciences*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Manes & Benson 1985](https://doi.org/10.1007/bf02572645), *The inverse semigroup of a sum-ordered semiring*; [Lorscheid 2022](https://doi.org/10.1090/tran/8870), *A unifying approach to tropicalization*


### Pointed-Monoid Semiring Algebra

`PaperLib.Algebra.Blueprint.PointedMonoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/PointedMonoidAlgebra.lean) · 37 public theorems · 9 definitions · 618 lines

This module constructs the pointed-monoid semiring algebra $\widetilde{D} \cong \mathbb{N}[D] / \langle 0 \equiv 1 \cdot 0_D \rangle$ of a pointed monoid `D`, represented directly via finitely supported $\mathbb{N}$-valued functions on nonzero elements `{d : D // d ≠ 0}`, together with:

1. Semiring structure (`PointedMonoidAlgebra.instSemiring` for `[MonoidWithZero D]`, `PointedMonoidAlgebra.instCommSemiring` for `[CommMonoidWithZero D]`).
2. Canonical embedding `PointedMonoidAlgebra.of : D →*₀ PointedMonoidAlgebra D` and coefficient API `PointedMonoidAlgebra.coeff`.
3. Universal equivalence `(D →*₀ S) ≃ (PointedMonoidAlgebra D →+* S)` (`PointedMonoidAlgebra.lift`, `PointedMonoidAlgebra.liftEquiv`).
4. Canonical isomorphism `(zeroCollapseCon D).Quotient ≃+* PointedMonoidAlgebra D` (`PointedMonoidAlgebra.monoidAlgebraQuotEquiv`) identifying `PointedMonoidAlgebra D` with $\mathbb{N}[D] / \langle 0 \equiv 1 \cdot 0_D \rangle$.

**Main declarations**

- `Blueprint.PointedMonoidAlgebra`, `Blueprint.PointedMonoidAlgebra.of`, `Blueprint.PointedMonoidAlgebra.coeff`, `Blueprint.PointedMonoidAlgebra.lift`, `Blueprint.PointedMonoidAlgebra.liftEquiv`, `Blueprint.PointedMonoidAlgebra.zeroCollapseCon`, `Blueprint.PointedMonoidAlgebra.monoidAlgebraQuotEquiv`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2014](https://doi.org/10.1016/j.jnt.2014.04.006), *Blueprints — towards absolute arithmetic?*; [Lorscheid 2018](https://doi.org/10.1365/s13291-018-0177-x), *𝔽₁ for Everyone*


### Tensor Products, Tensor Powers, and Tensor Algebras of Ordered Blue Modules

`PaperLib.Algebra.Blueprint.TensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Blueprint/TensorProduct.lean) · 43 public theorems · 31 definitions · 1,230 lines

This module develops Lorscheid's tensor constructions for ordered blue modules over a commutative ordered blueprint `B`:

1. **$B$-bilinear maps (`BlueprintBilHom`)**: $B^+$-bilinear maps $M_1^+ \times M_2^+ \to N^+$ that restrict to ordered blue module morphisms in each argument on bullet elements (and consequently are jointly monotone everywhere).
2. **Tensor product of $B$-modules (`BlueprintTensor`)**: the ordered quotient of $M_1^+ \otimes_{B^+} M_2^+$ equipped with the image of $M_1^\bullet \otimes_{B^\bullet} M_2^\bullet$ and the $B$-preorder generated by $x_1 \otimes y_1 \le x_2 \otimes y_2$ for $x_1 \le x_2$ and $y_1 \le y_2$, together with the universal bijection `BlueprintTensor.liftEquiv` from $\mathrm{Bil}_B(M_1 \times M_2, N)$ to $\mathrm{Hom}_B(M_1 \otimes_B M_2, N)$.
3. **Tensor powers and tensor blueprint algebra (`tensorPow`, `tensorBlueprint`)**: the $n$-fold tensor powers $M^{\otimes n}$ (with $M^{\otimes 0} = B$), the non-commutative tensor $B$-algebra $TM$ with universal property `tensorBlueprint.liftEquiv`, and the order-preserving algebra isomorphism `tensorBlueprintFreeEquiv` identifying $T(B^n)^+$ with `MonoidAlgebra B.Plus (FreeMonoid (Fin n))` under the coefficientwise partial order.

**Main declarations**

- `Blueprint.BlueprintBilHom`, `Blueprint.BlueprintTensor`, `Blueprint.BlueprintTensor.tmul`, `Blueprint.BlueprintTensor.lift`, `Blueprint.BlueprintTensor.liftEquiv`, `Blueprint.BlueprintTensor.map`
- `Blueprint.tensorPow`, `Blueprint.tensorBlueprint`, `Blueprint.tensorBlueprint.ιHom`, `Blueprint.tensorBlueprint.lift`, `Blueprint.tensorBlueprint.liftEquiv`
- `Blueprint.freeModule`, `Blueprint.tensorBlueprintFreeEquiv`, `Blueprint.tensorBlueprintFreeEquiv_le_iff`

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Lorscheid 2011](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints*; [Lorscheid 2018](https://doi.org/10.1017/fms.2018.17), *The Geometry of Blueprints Part II: Tits–Weyl Models of Algebraic Groups*; [Lorscheid 2016](https://doi.org/10.4171/157-1/4), *A blueprinted view on 𝔽₁-geometry*; [López Peña & Lorscheid 2012](https://doi.org/10.1016/j.crma.2012.05.001), *Projective geometry for blueprints*


