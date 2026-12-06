# Megatheorems in PaperLib/RingTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **6** in `PaperLib/RingTheory`, with **44** tagged corollaries across 6 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Difference Ring

- **van der Put--Singer Picard--Vessiot Existence Criterion** — `exists_differencePicardVessiotRingFor_of_no_proper_gauge` in [`PaperLib.RingTheory.DifferenceRing.PicardVessiot`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/PicardVessiot.lean). Sources: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118)

## Laurent Series

- **Christol's analytic-element regularity for regular-singular intertwining systems** — `mem_of_eulerDeriv_eq_mul_sub_mul` in [`PaperLib.RingTheory.LaurentSeries.ChristolTransfer`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LaurentSeries/ChristolTransfer.lean). Sources: [Christol 1986](https://doi.org/10.2140/pjm.1986.125.1); [Kedlaya 2010](https://doi.org/10.1017/cbo9780511750922)

## Matrix Factorization

- **Baranovsky–Pecharich / Kawamata / Orlov / Ionov Crepant Toric Orbifold Equivalence** — `baranovskyPecharich_ionov_crepant_orbifold_equivalence` in [`PaperLib.RingTheory.MatrixFactorization.EquivariantOrbifold`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixFactorization/EquivariantOrbifold.lean). Sources: [Kawamata 2003](https://arxiv.org/abs/math/0311139); [Baranovsky & Pecharich 2010](https://arxiv.org/abs/0907.3717); [Orlov 2011](https://arxiv.org/abs/1101.4051); [Ionov 2022](https://arxiv.org/abs/2202.12135)

## Morita

- **Rickard–Keller Derived Invariance of Algebraic Hochschild Cohomology** — `rickard_derivedInvariant_hochschildBimoduleCohomology` in [`PaperLib.RingTheory.Morita.HochschildInvariance`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/HochschildInvariance.lean). Sources: [Rickard 1991](https://doi.org/10.1112/jlms/s2-43.1.37); [Keller 1994](https://doi.org/10.24033/asens.1689); [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4)

## Multivariate Polynomial

- **Effective Nullstellensatz Exponent Bound** — `kollarJelonek_pow_mem_ideal_of_totalDegree_le` in [`PaperLib.RingTheory.MvPolynomial.Nullstellensatz.EffectivePillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPolynomial/Nullstellensatz/EffectivePillar.lean). Sources: [Kollár 1988](https://doi.org/10.1090/s0894-0347-1988-0944576-7)

## Power Series

- **Chudnovsky–Chudnovsky order-one Grothendieck–Katz theorem** — `chudnovsky_order_one` in [`PaperLib.RingTheory.PowerSeries.GrothendieckKatz`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PowerSeries/GrothendieckKatz.lean). Sources: [Chudnovsky & Chudnovsky 1985](https://doi.org/10.1007/bfb0074601); [Katz 1972](https://doi.org/10.1007/bf01389714)
