# Megatheorems in PaperLib/Algebra

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **14** in `PaperLib/Algebra`, with **114** tagged corollaries across 10 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## K Theory

- **Ara–Brustenga–Cortiñas Exact Sequence for Leavitt Path Algebras (`K₁` and `K₂`)** — `ara_brustenga_cortinas_exact_seq_k1_k2` in [`PaperLib.Algebra.KTheory.LeavittPathAlgebra.ExactSequence`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/LeavittPathAlgebra/ExactSequence.lean). Sources: [Ara, Brustenga & Cortiñas 2009](https://arxiv.org/abs/0903.0056); [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1)
- **Bass–Milnor–Serre Theorem** — `bass_milnor_serre` in [`PaperLib.Algebra.KTheory.RelativeSpecial.BassMilnorSerre`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KTheory/RelativeSpecial/BassMilnorSerre.lean). Sources: [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586); [Milnor 1972](https://doi.org/10.1515/9781400881796)

## Lie

- **Gorelik--Kac / Kac--Wakimoto Integrable Character Formula for $\widehat{A}(1,1)$ (`M = 1`)** — `kac_wakimoto_a11_admissible_character` in [`PaperLib.Algebra.Lie.AffineA11.AffineA11Characters`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/AffineA11/AffineA11Characters.lean). Sources: [Kac & Wakimoto 2014](https://doi.org/10.1007/s00031-014-9263-z); [Kac & Wakimoto 2001](https://doi.org/10.1007/s002200000315); [Kac & Wakimoto 1988](https://doi.org/10.1073/pnas.85.14.4956)
- **Kac--Roan--Wakimoto / Arakawa Minimal Quantum Hamiltonian Reduction Pillar** — `kac_roan_wakimoto_minimal_qhr` in [`PaperLib.Algebra.Lie.AffineA11.MinimalQHR`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Lie/AffineA11/MinimalQHR.lean). Sources: [Kac, Roan & Wakimoto 2003](https://doi.org/10.1007/s00220-003-0926-1); [Kac & Wakimoto 2004](https://doi.org/10.1016/j.aim.2003.12.005); [Arakawa 2005](https://doi.org/10.1215/s0012-7094-05-13032-0); [Kac & Wakimoto 2008](https://doi.org/10.1007/s00031-008-9028-7)

## Non Associative

- **Grishkov--Rasskazova--Shestakov Theorem** — `grishkov_rasskazova_shestakov_even_isSolvable` in [`PaperLib.Algebra.NonAssociative.BinaryLie.StructureTheorems`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/BinaryLie/StructureTheorems.lean). Sources: [Grishkov, Rasskazova & Shestakov 2024](https://doi.org/10.1016/j.jalgebra.2023.07.030)
- **Grishkov--Filippov Classification of Simple Binary Lie Algebras** — `grishkov_filippov_simple_purelyEven` in [`PaperLib.Algebra.NonAssociative.BinaryLie.StructureTheorems`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/BinaryLie/StructureTheorems.lean). Sources: [Grishkov 1981](https://doi.org/10.1070/im1981v017n02abeh001334); [Filippov 1976](https://doi.org/10.1007/bf01877239)
- **Smirnov's Structure and Classification Theorem for Semisimple Structurable Algebras** — `smirnov_semisimple_classification` in [`PaperLib.Algebra.NonAssociative.Structurable.Classification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssociative/Structurable/Classification.lean). Sources: [Smirnov 1990](https://doi.org/10.1007/bf02215286); [Allison 1978](https://doi.org/10.1007/bf01351677)

## Polynomial

- **Braun's Theorem (1984)** — `IsPI.isNilpotent_jacobson_of_finiteType` in [`PaperLib.Algebra.Polynomial.PolynomialIdentity.BraunAmitsur`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/PolynomialIdentity/BraunAmitsur.lean). Sources: [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2); [Amitsur 1957](https://doi.org/10.1090/s0002-9939-1957-0087644-9)

## Quantum Group

- **Drinfeld's Yangian comultiplication theorem (Drinfeld, 1985, Thm** — `drinfeld_yangian_comul` in [`PaperLib.Algebra.QuantumGroup.Yangian.Coproduct`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Coproduct.lean). Sources: [Drinfeld 1990](https://doi.org/10.1142/9789812798336_0013); [Drinfeld 1987](https://openalex.org/W1507828290); [Guay, Nakajima & Wendlandt 2018](https://doi.org/10.1016/j.aim.2018.09.013)
- **Levendorskii's Poincaré–Birkhoff–Witt theorem (S** — `levendorskii_pbw` in [`PaperLib.Algebra.QuantumGroup.Yangian.Pbw`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantumGroup/Yangian/Pbw.lean). Sources: [Levendorskii 1993](https://doi.org/10.1007/bf00739587); [Molev 2007](https://doi.org/10.1090/surv/143)

## Vertex

- **Dong--Mason--Schellekens weight-one decomposition theorem** — `dong_mason_schellekens_weightOne` in [`PaperLib.Algebra.Vertex.HolomorphicC24.LatticeVOA`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Vertex/HolomorphicC24/LatticeVOA.lean). Sources: [Dong & Mason 2004](https://doi.org/10.1155/s1073792804140968); [Schellekens 1993](https://doi.org/10.1007/bf02099044)
- **Derived weight-one uniqueness theorem for strongly regular holomorphic $c = 24$ VOAs** — `elms_weightOne_derived_uniqueness` in [`PaperLib.Algebra.Vertex.HolomorphicC24.LatticeVOA`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Vertex/HolomorphicC24/LatticeVOA.lean). Sources: [van Ekeren, Lam, Möller & Shimakura 2021](https://doi.org/10.1016/j.aim.2021.107567); [Betsumiya, Lam & Shimakura 2023](https://doi.org/10.1007/s00220-022-04585-6); [Dong & Mason 2004](https://doi.org/10.2140/pjm.2004.213.253); [Dong & Mason 2004](https://doi.org/10.1155/s1073792804140968); [Lam & Shimakura 2020](https://doi.org/10.1007/s00031-020-09570-8)
- **Cyclic orbifolds of $V_\Lambda$ and $W$-element Leech realization** — `ems_leech_cyclic_orbifold` in [`PaperLib.Algebra.Vertex.HolomorphicC24.LatticeVOA`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Vertex/HolomorphicC24/LatticeVOA.lean). Sources: [van Ekeren, Möller & Scheithauer 2020](https://doi.org/10.1515/crelle-2017-0046); [Dong 1993](https://doi.org/10.1006/jabr.1993.1217); [Lam & Shimakura 2019](https://doi.org/10.1090/tran/7887); [van Ekeren, Lam, Möller & Shimakura 2021](https://doi.org/10.1016/j.aim.2021.107567); [Chigira, Lam & Miyamoto 2022](https://doi.org/10.1016/j.jalgebra.2021.11.006)
- **Intermediate Niemeier lattice and reverse orbifold of a $W$-element** — `clm_wElement_intermediate_niemeier` in [`PaperLib.Algebra.Vertex.HolomorphicC24.OrbifoldPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Vertex/HolomorphicC24/OrbifoldPillar.lean). Sources: [Chigira, Lam & Miyamoto 2022](https://doi.org/10.1016/j.jalgebra.2021.11.006)
