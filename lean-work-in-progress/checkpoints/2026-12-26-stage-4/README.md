# H₂ three-body orbit: incremental Lean checkpoint 4

This project concerns existence and reduced linear stability of the collision-free H₂ free-fall orbit for the specified Newtonian masses (1, 3/4, 1/2), originally identified numerically by Ivan Hristov. It is not a KAM theorem or a result for arbitrary masses.

## Checked scope — 26 December 2026

Twelve of the 150 original shooting segments have reached checked local-flow, endpoint, parameter-derivative and high-precision matching certificates (zero-based segment identifiers Seg0 through Seg11). This checkpoint extends the preceding nine-complete-segment checkpoint by the remaining actual tenth-segment centre refinement and terminal combination, and complete eleventh- and twelfth-segment local shooting certificates. The additional local matching target of 10^-39 is a conservative verification-stage bound; it does not alter the original mathematical claim. In each completed segment, both 100-dimensional wide macros and both 10-dimensional high-precision centres have been checked with the corresponding terminal, parameter and centre-matching theorems. The explicit source root names are in source-manifest.json.

The thirteenth segment (Seg12) is **not complete**. Its initial box and original time/parameter bounds, nine coefficient declarations, all 3,248 packed-row predicates, all 3,248 strict geometry and length gates, range summaries and exact packed-input identity have passed Lean. The first geometry group was proved by four 24-node subranges and an exact finite-range join, not a reduced mathematical criterion. The first three scalar-error table declarations have compiled; the 207,872 scalar inequalities, remaining input and magnitude checks and physical-flow and collision-free endpoint certificates still require verification. No unverified numeric candidate is counted as a checked result.

The remaining shooting segments, global existence root, reconstructed full periodic orbit and reduced Floquet spectral conclusion have **not** been established. Twelve of 150 counts complete local shooting certificates; it is not a percentage of the full theorem.

This incremental snapshot adds 1,882 actual checked source modules to the previous 3,447-source checkpoint. These files were kernel-checked in batches, including the original exact integer proof data encoded as Lean source. Exact restoration hashes have been verified for all new ZIP members. A single fresh clean replay of the complete union of 5,329 source modules has not been performed. No full formal proof, independent replication or peer review is claimed.

## Restoration and independent replay

The fifteen source-only ZIPs contain exact Lean source, not compiled caches. source-manifest.json records every ZIP and source member by SHA-256, the previous checkpoint identity, and the checked theorem roots. The cumulative source dependencies are pinned to Lean 4.19.0 and Mathlib commit c44e0c8ee63ca166450922a373c7409c5d26b00b. No previous source is overwritten by this delta.

Restore the previous public checkpoint at commit 8f181783eabddcd7a4a8b08b94c9a752c325c6db, in the sibling directory:

    ../2026-12-25-stage-3/

Follow its README to first restore the previous cumulative source set. Then, from this checkpoint:

    python3 restore_and_replay.py restore --previous ../2026-12-25-stage-3/restored --output restored

The script verifies the previous 3,447 exact source hashes, all new ZIP hashes, and all 1,882 new source-member hashes before replay. Included numerical certificate data are encoded in the source; no unpublished inputs are required for the included modules.

Prepare Lean 4.19.0 and the pinned Mathlib repository and dependencies using Lake. From that Lean project, run:

    lake env python3 /path/to/checkpoint/restore_and_replay.py replay --output /path/to/checkpoint/restored

This compiles in import dependency order, using one Lean process. Large exact-integer certificates require sufficient storage and memory. Checked mathematical entry points use only the ordinary Lean foundational axioms (propext, Classical.choice, Quot.sound); no custom mathematical axioms, sorry/admit or native_decide are used in the new source modules. The earlier preprint and reproducibility materials remain unchanged.

This is an incremental work-in-progress formalization checkpoint, not certification of the entire H₂ theorem.
