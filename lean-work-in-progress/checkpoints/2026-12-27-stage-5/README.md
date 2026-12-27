# H₂ three-body orbit: incremental Lean checkpoint 5

## Checked scope — 27 December 2026

The target is existence and reduced linear stability of the specific collision-free Newtonian H₂ free-fall orbit with masses (1, 3/4, 1/2), originally identified numerically by Ivan Hristov. This is neither a KAM theorem nor a statement for arbitrary masses.

**Fifteen of the 150 original shooting segments are complete local Lean certificates** (zero-based Seg0–Seg14). Relative to checkpoint 4, the thirteenth, fourteenth and fifteenth segments now have checked actual local flows, strictly positive collision distances, endpoint boxes, parameter derivatives and high-precision centre matching. The conservative matching target (10^{-39}) is an auxiliary verification-stage bound, not a change to the original mathematical claim.

The sixteenth segment (Seg15) is incomplete. It has one 100-dimensional wide integration macro, with step 1, 64 subdivisions and a terminal time in cell 58. The wide macro has checked 3,248 geometry gates, 207,872 scalar inequalities, 479 necessary magnitude inputs across four coarse regions, physical initial and error bounds, residuals, collision-distance inequalities and actual flow/endpoint. The 10-dimensional high-precision centre at Taylor order 192 and precision 320 has checked its 672 geometry gates, 43,008 scalar inequalities, 128 necessary magnitude inputs, combined scalar/magnitude theorems, initial and box gates, residual-loss bound and the first 120 of 640 physical margin inequalities. Remaining physical margins, residuals, strict collision distances, actual centre path/endpoint, original-time extraction and matching are not completed. Raw numerical candidates are not counted or included as checked modules.

The remaining shooting segments, global existence root, full periodic orbit reconstruction and reduced Floquet spectral conclusion remain open. Fifteen of 150 is a count of complete local shooting certificates, not a percentage of the full proof. The original manuscript is unchanged.

## Source-only restoration and independent replay

This incremental snapshot contains 2,233 checked source files, comprising 2,232 newly named modules and one explicit revised historical module (`InternalEndpointBoxes`). The previous hash and new hash of this revision are recorded in the source manifest; the prior checkpoint remains unchanged. The cumulative source set contains 7,561 distinct modules. All 42 ZIPs contain Lean source only, including exact integer/rational certificate literals. No compiled objects, logs, private metadata or unverified candidate source files are included. Per-member hashes, ZIP SHA-256 and Git blob identifiers are recorded in `source-manifest.json`. The source files were checked in batches; all new local-module imports are present in the previous source set or this delta. A fresh end-to-end replay of the entire cumulative union has not been performed.

Restore checkpoint 4 at commit `b4a261745d21feda9281b217b4de14c7c02f90ca`, then restore this delta:

    python3 restore_and_replay.py restore --previous ../2026-12-26-stage-4/restored --output restored

The script checks all 5,329 previous source hashes, each ZIP and every new source member before restoration. Use a separate output directory; the original previous restored source files are preserved.

Prepare Lean 4.19.0 and Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b` with Lake. From that Lean project:

    lake env python3 /path/to/checkpoint/restore_and_replay.py replay --output /path/to/checkpoint/restored

This compiles in import dependency order using one Lean process. Exact-integer certificates can require substantial memory and storage. Checked mathematical entry points use only ordinary Lean foundational axioms (propext, Classical.choice, Quot.sound); no custom mathematical axioms, sorry/admit or native_decide are used in the included new source modules. This is a work-in-progress formalization snapshot, not a complete formal proof, independent replication or peer-reviewed result.
