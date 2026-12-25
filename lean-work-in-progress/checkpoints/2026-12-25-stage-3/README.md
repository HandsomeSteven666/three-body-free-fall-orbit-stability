# H₂ three-body orbit: incremental Lean checkpoint 3

This project concerns the collision-free H₂ free-fall orbit for the specified Newtonian masses (1, 3/4, 1/2), originally identified numerically by Ivan Hristov. Its mathematical target is existence and reduced linear stability of this specific periodic orbit, not a KAM theorem or a result for arbitrary masses.

## Verified scope and outstanding work

Nine of the 150 original shooting segments have reached checked local flow, endpoint, parameter-derivative and high-precision matching bounds (zero-based identifiers through Seg8). This incremental source snapshot extends the previous checkpoint from the ninth segment's partial first wide macro to its actual full terminal and matching theorems. The tenth segment (Seg9) has checked both 100-dimensional wide macros, including its second macro's original h=3/2, 96-cell flow and actual endpoint; the latter uses exact dyadic refinement of a sufficient lower-bound check on diagnostic quantities without changing the underlying ODE, tube error or strict collision-distance threshold. Its full 755 adaptive leaf intervals have checked bounds; complete coverage and the flow semantics are proved in Lean. Its first 10-dimensional high-precision centre has a checked complete path and endpoint. The second high-precision centre has checked all 672 geometry nodes, 64,512 strict scalar inequalities, 128 necessary magnitude bounds, the initial box and full 960 strict margin and 960 residual inequalities, and the corresponding summaries.

The second centre's refined collision check and path/endpoint are **not included as passing results**. The tenth segment's final time/parameter derivative/endpoint/matching assembly is also unfinished. Neither the global shooting root, reconstructed period nor the reduced Floquet spectral conclusion has been established by this checkpoint. The additional local 1e-39 matching target is a verification-stage bound; it does not change the original mathematical claim. Nine of 150 is a count of local shooting segment certificates, not a measure of global theorem completion.

This checkpoint adds 1,562 actually checked Lean source modules to the 1,885-source previous checkpoint; earlier stages were not all independently recompiled together here. Source modules were checked in batches, and exact restoration of all new ZIP members was verified. A full clean replay of the union of 3,447 source modules has not been performed. The original preprint and reproducibility materials are unchanged; no full formal proof, peer review or independent replication is claimed.

## Restoration and independent source replay

The ten new ZIPs contain only exact Lean source files, not compiled caches. Every member and volume is recorded by SHA-256 in source-manifest.json. There are no overwrites of previous sources. This incremental snapshot requires the previous public checkpoint at commit 9896fe04aa586595f2fd8fa5506a13c642db2d05:

    ../2026-12-24-stage-2/

First restore and verify the previous source set using its own script and the foundation ZIP it specifies. For example, from the previous checkpoint directory:

    python3 restore_and_replay.py restore --baseline ../2026-12-24/H2-Lean-stage-foundations-2026-12-24.zip --output restored

From this new checkpoint directory:

    python3 restore_and_replay.py restore --previous ../2026-12-24-stage-2/restored --output restored

The script verifies the previous 1,885 exact source hashes before merging the 1,562 new source members. It also checks all ZIP and individual source hashes. The selected numerical certificates are encoded in the Lean source; no unpublished source data are required for the included modules.

For independent replay, prepare Lean 4.19.0 and Mathlib at commit c44e0c8ee63ca166450922a373c7409c5d26b00b with its pinned dependencies through Lake, then run from that Lean project:

    lake env python3 /path/to/checkpoint/restore_and_replay.py replay --output /path/to/checkpoint/restored

The script compiles sources in import dependency order using a single Lean process. Large embedded exact integer certificates need sufficient memory and disk space. All included mathematical stages were checked with Lean 4.19.0. The checked theorem entry points use only the ordinary Lean mathematical axioms (propext, Classical.choice, Quot.sound); no custom mathematical axioms, sorry/admit or native_decide are used in the supplied new source modules.

This is a source-stage work-in-progress checkpoint. It is not a claim of formal verification of the complete original H₂ theorem.
