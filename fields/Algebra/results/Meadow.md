# Meadow

Area `PaperLib.Algebra.Meadow` of DeepMind's PaperLib: 3 modules, 361 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 178 | Pre-Meadows, Common Meadows, Ring Fibers, and Transition Maps |
| `Ideal` | 92 | Restricted Kernels, Pre-Meadow Ideals, and Fiberwise Quotients |
| `Lattice` | 91 | Directed Ring Systems, Unit-Locus Common Meadows, and Ring-Ideal Meadows |

### Pre-Meadows, Common Meadows, Ring Fibers, and Transition Maps

`PaperLib.Algebra.Meadow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Meadow/Basic.lean) · 178 public theorems · 32 definitions · 1,461 lines

Foundational algebraic theory of pre-meadows, pre-meadows with absorbent element `abf`, common meadows, bounded meet-semilattices of zero-multiples, commutative ring fibers, functorial transition ring homomorphisms, pre-meadow homomorphisms and equivalences, and sub-pre-meadows.

**Main declarations**

- `PreMeadow`, `PreMeadow.IsPreMeadowWithA`, `PreMeadow.ofCommRing`
- `PreMeadowWithA`, `PreMeadowWithA.abf`, `PreMeadowWithA.IsCommonMeadow`
- `CommonMeadow`, `PUnit.instCommonMeadow`
- `PreMeadow.ZeroMul`, `PreMeadow.zeroMulOf`, `PreMeadow.Fiber`, `PreMeadow.fiberOf`, `PreMeadow.fiberSigmaEquiv`, `PreMeadow.transitionMap`
- `PreMeadowHom`, `PreMeadow.ZeroMul.map`, `PreMeadow.Fiber.map`
- `PreMeadowEquiv`, `PreMeadow.ZeroMul.orderIso`, `PreMeadow.Fiber.ringEquiv`
- `SubPreMeadow`, `SubPreMeadow.subtypeHom`, `SubPreMeadow.preMeadowWithA`

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bergstra, Hirshfeld & Tucker 2008](https://doi.org/10.1016/j.tcs.2008.12.015), *Meadows and the equational specification of division*; [Bergstra & Ponse 2015](https://doi.org/10.1007/978-3-319-15545-6_6), *Division by Zero in Common Meadows*; [Bergstra & Tucker 2022](https://doi.org/10.1093/comjnl/bxac026), *On The Axioms Of Common Meadows: Fracterm Calculus, Flattening And Incompleteness*


### Restricted Kernels, Pre-Meadow Ideals, and Fiberwise Quotients

`PaperLib.Algebra.Meadow.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Meadow/Ideal.lean) · 92 public theorems · 13 definitions · 951 lines

Theory of restricted kernels of pre-meadow homomorphisms, proper ideals of pre-meadows with an absorbent element `abf`, fiberwise quotient congruences, universal quotient pre-meadows `P / I`, and the first isomorphism theorem for pre-meadows with `abf`.

**Main declarations**

- `PreMeadowHom.rkerSet`, `PreMeadowHom.eq_iff_zero_mul_eq_and_sub_mem_rkerSet`
- `PreMeadow.Ideal`, `PreMeadow.Ideal.fiberIdeal`, `PreMeadow.Ideal.ofFiberIdeals`
- `PreMeadow.Ideal.comap`, `PreMeadowHom.rker`
- `PreMeadow.Ideal.setoid`, `PreMeadow.Ideal.Quotient`, `PreMeadow.Ideal.mkQ`
- `PreMeadow.Ideal.zeroMulOrderIso`, `PreMeadow.Ideal.fiberRingEquiv`
- `PreMeadow.Ideal.lift`, `PreMeadowHom.quotientRkerEquiv`

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Dias & Dinis 2024](https://doi.org/10.1080/00927872.2024.2362932), *Strolling through common meadows*; [Bergstra & Ponse 2015](https://doi.org/10.1007/978-3-319-15545-6_6), *Division by Zero in Common Meadows*; [Bergstra, Hirshfeld & Tucker 2008](https://doi.org/10.1016/j.tcs.2008.12.015), *Meadows and the equational specification of division*


### Directed Ring Systems, Unit-Locus Common Meadows, and Ring-Ideal Meadows

`PaperLib.Algebra.Meadow.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Meadow/Lattice.lean) · 91 public theorems · 22 definitions · 1,116 lines

Mutual reconstruction between pre-meadows with absorbent element `abf` and contravariant directed systems of unital commutative rings over bounded meet-semilattices, the Dias–Dinis unit-locus characterization of common meadows together with its field-fiber and finite total-order corollaries, and the opposite-ideal-lattice meadow `RingIdealMeadow R` of a commutative ring `R`.

**Main declarations**

- `DirectedRingLattice`, `DirectedRingLattice.Meadow`, `DirectedRingLattice.sigmaEquiv`
- `DirectedRingLattice.zeroMulOrderIso`, `DirectedRingLattice.fiberRingEquiv`
- `PreMeadow.fiberLattice`, `PreMeadow.meadowEquiv`
- `PreMeadow.unitZeros`, `PreMeadow.isGreatest_unitZeros_zeroMulOf_inv`
- `CommonMeadow.ofGreatestUnitZeros`, `PreMeadowWithA.isCommonMeadow_iff_forall_exists_isGreatest_unitZeros`
- `DirectedRingLattice.unitIndices`, `DirectedRingLattice.isCommonMeadow_iff`, `DirectedRingLattice.commonMeadowOfGreatest`, `DirectedRingLattice.inv_mk_eq`
- `CommonMeadow.ofIsFieldFiber`, `PreMeadowWithA.isCommonMeadow_of_isField_fiber`, `DirectedRingLattice.commonMeadowOfFields`
- `CommonMeadow.ofFiniteIsTotal`, `PreMeadowWithA.isCommonMeadow_of_finite_isTotal`
- `DirectedRingLattice.ofRingIdeals`, `RingIdealMeadow`, `RingIdealMeadow.isUnit_mk_inf_iff`, `RingIdealMeadow.isCommonMeadow_of_isArtinianRing`, `RingIdealMeadow.isCommonMeadow_of_booleanRing`, `RingIdealMeadow.not_isCommonMeadow_int`

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Dias & Dinis 2024](https://doi.org/10.1080/00927872.2024.2362932), *Strolling through common meadows*; [Bergstra & Ponse 2015](https://doi.org/10.1007/978-3-319-15545-6_6), *Division by Zero in Common Meadows*; [Bergstra & Tucker 2022](https://doi.org/10.1093/comjnl/bxac026), *On The Axioms Of Common Meadows: Fracterm Calculus, Flattening And Incompleteness*


