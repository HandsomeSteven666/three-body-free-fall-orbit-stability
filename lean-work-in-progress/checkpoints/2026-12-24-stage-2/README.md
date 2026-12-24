# H₂ three-body orbit: incremental Lean verification checkpoint

This source checkpoint concerns the specified Newtonian masses (1, 3/4, 1/2) and the collision-free H₂ free-fall orbit originally identified numerically by Ivan Hristov. The mathematical target is existence of the specified periodic orbit and reduced linear stability, not a KAM theorem or a general statement for arbitrary masses.

## Verified scope and remaining work

Eight of the 150 original shooting segments have reached the stage of checked local flow, end-point, parameter-derivative and high-precision matching bounds in the continuing formalization. This incremental source snapshot includes the verified dependency closure of the seventh and eighth segment terminal/matching theorems (zero-based identifiers Seg6 and Seg7), the ninth segment's first wide macro (Seg8Macro1) through all 3,248 geometry gates and 207,872 scalar gates, and its checked magnitude blocks 00, 01 and three sub-blocks of 02. The latter macro is **not complete**: remaining necessary magnitude bounds, initial/physical conditions, residual propagation, collision-distance bounds, and endpoint assembly remain to be checked.

Also included are the checked integer-Horner distance-bound theorem and representative actual comparisons, as well as the fixed-budget conditional Krawczyk theorem, a representative fixed-block numerical calculation, and a general matrix-ball multiplication bound. These do not establish the complete inverse norm bound, the full 150-segment Jacobian enclosure or centre defect bound. The global shooting root, period reconstruction and reduced Floquet spectral conclusion remain unfinished. The earlier six segment computations were not all repeated or included in this incremental snapshot. A full clean replay of all 1,885 modules together has not been performed; individual verified source modules and dependencies were checked in batches.

No claim of a full formal proof, peer review or independent replication is made. The original preprint and its reproducibility archive are unchanged.

## Source restoration

The exact Lean sources are represented by the 14 delta ZIP files and 274 byte-identical members from the public foundation ZIP at commit `c267d64f959791c4493a16f645b26e7e8d6e03c9`:

`../2026-12-24/H2-Lean-stage-foundations-2026-12-24.zip`

The full public baseline ZIP SHA-256 and Git blob SHA-1 are recorded in `source-manifest.json`. The manifest identifies every source member by SHA-256, the source archive that contains it, all delta archive checksums and the theorem entry points. All 1,885 source members have been tested for exact byte reconstruction from these archives. No compiled objects are included.

Run from this directory:

```sh
python3 restore_and_replay.py restore --baseline ../2026-12-24/H2-Lean-stage-foundations-2026-12-24.zip --output restored
```

To independently recompile, prepare a Lean project with Lean 4.19.0 and Mathlib pinned to `c44e0c8ee63ca166450922a373c7409c5d26b00b`, fetching its matching dependencies via Lake. With Lean and that project's library paths available, run the replay command using `lake env python3` from the prepared project:

```sh
lake env python3 /path/to/restore_and_replay.py replay --output /path/to/restored
```

The replay script verifies all source hashes and compiles in import dependency order, with a single Lean process at a time. Several large embedded exact integer certificates require sufficient disk and memory. The source archive does not require any external unpublished certificate files; the selected numerical proof data are encoded in the Lean sources. This is a reproducible source-stage package, not an assertion that the full original theorem has been checked.

The checked stages were developed using Lean 4.19.0. The intended trusted axioms are the usual Lean mathematical axioms (propext, Classical.choice, Quot.sound); no custom mathematical axioms, sorry/admit or native_decide are used in these source files. The supplied source includes explicit axiom checks at relevant theorem entry points.
