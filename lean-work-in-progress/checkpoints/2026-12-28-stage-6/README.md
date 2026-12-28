# H2 three-body orbit: incremental Lean checkpoint 6

## Checked scope — 28 December 2026

The target is existence and reduced linear stability of the specific collision-free Newtonian H2 free-fall orbit with masses (1, 3/4, 1/2), originally identified numerically by Ivan Hristov. This is neither a nonlinear stability/KAM theorem nor a statement for all masses.

**Sixteen of the 150 original shooting segments are complete local Lean certificates** (zero-based Seg0–Seg15). The sixteenth segment now has the actual high-precision centre trajectory, endpoint and matching certificates. The seventeenth segment (Seg16) remains incomplete: its actual wide integration macro has verified geometry, scalar, residual, strict distance and trajectory gates, and a second short wide macro has a checked joined terminal. The high-precision N192/B320 centre first macro has checked all 672 geometry gates and 43,008 scalar inequalities, 640 strict margin and 640 residual gates, 640 box gates, all ten initial and output-loss gates, the 512 local magnitude gates, and 186 of 192 original distance gates. The remaining six adaptive distance checks and actual centre terminal theorem, second centre macro and complete matching have not been certified.

The remaining shooting segments, global existence root, full periodic orbit reconstruction and reduced Floquet spectral conclusion remain open in Lean. Sixteen of 150 is a count of complete local shooting certificates, not a percentage of the full proof. The original manuscript and earlier snapshots remain unchanged.

## Source-only restoration and independent replay

This snapshot contains 1,245 new checked source modules, for 8,806 cumulative distinct source names. All volumes contain only Lean source, including necessary exact integer/rational certificate literals. Per-member hashes and ZIP SHA-256 values are recorded in source-manifest.json. The local-module dependencies are present in the previous source set or this delta; no previous source module is revised. New modules were checked in batches at trust level 0 with Lean 4.19.0, with mathematical endpoints relying only on ordinary foundational axioms (propext, Classical.choice, Quot.sound) or subsets. No custom mathematical axioms, unverified candidate sources, compiled cache objects or private logs are included.

Restore checkpoint 5 at commit 96dad60d71969e1a049089928b4c69b67bd19965 using its restore-and-replay instructions. Extract each new ZIP's Lean sources into the same restored source directory, verifying SHA-256 archive and member hashes. Compile the modules in increment_order.txt in order using Lean 4.19.0 and Mathlib commit c44e0c8ee63ca166450922a373c7409c5d26b00b with the previous checkpoint's environment and --trust=0. Exact-integer certificates can require substantial memory and storage. A fresh end-to-end replay of the cumulative union has not been performed.

AI-assisted formalization, not independently peer reviewed. The current work is an incomplete formalization checkpoint, not a formal proof of the global theorem.

- `H2-Lean-source-delta-01.zip` (75 modules, 1798695 bytes): SHA-256 `b3afd1ba63b0829b0064cdec62adb8be4283d5fa21004a238c6db37974d6c903`
- `H2-Lean-source-delta-02.zip` (11 modules, 1662373 bytes): SHA-256 `78a1c1915c4c472c8af6d81855e0b61b53c8f2ee914a01aed4392c766c4c9e45`
- `H2-Lean-source-delta-03.zip` (12 modules, 1781976 bytes): SHA-256 `c21a562178088612a6286dd5b0d4e4175cf4ce52826fc618e1f89fbc5dfb38b8`
- `H2-Lean-source-delta-04.zip` (21 modules, 1788052 bytes): SHA-256 `c2a901d90a72ff690623acf4bf8c8530acf2ef2e2a1f86d9d6adf19f91be9815`
- `H2-Lean-source-delta-05.zip` (32 modules, 1797696 bytes): SHA-256 `6ef807e14cc5f3e054259dc27969c3ce5221633859b7bea679510610beff890b`
- `H2-Lean-source-delta-06.zip` (31 modules, 1785603 bytes): SHA-256 `9efdd383e80d7ae301ab591701144166e1ca06b8e38b49e6525f62b561055425`
- `H2-Lean-source-delta-07.zip` (32 modules, 1758074 bytes): SHA-256 `8bc2816a93feef26f234367f4dd7a75f3d08f60ff3d2bb4fc3bce7d8b0a7aae1`
- `H2-Lean-source-delta-08.zip` (38 modules, 1798558 bytes): SHA-256 `f35385d185a10fbd7aadc16efbdcfc6403f0a677a312c29ebf46c693f2a88768`
- `H2-Lean-source-delta-09.zip` (36 modules, 1773335 bytes): SHA-256 `bbcf78e134f1637b8154146def5c4362e3bfeab3ef956ea10a6f2d149a44c1a2`
- `H2-Lean-source-delta-10.zip` (43 modules, 1774700 bytes): SHA-256 `1d631e1be7034913000c5372482ad181563622e80cb4ff4c7c7eecd86c7a91e9`
- `H2-Lean-source-delta-11.zip` (53 modules, 1791697 bytes): SHA-256 `9b0c349ca4902855d0dd5dc7daa6b0fc45e15072fc985743fc99f46b0e40db05`
- `H2-Lean-source-delta-12.zip` (861 modules, 1904680 bytes): SHA-256 `1e985020253a83d60f17b2d233d992d976b3bc8ab85f466194f782ae3ccbe19d`
