# H₂ three-body problem: Lean verification stage (foundations)

This archive is a work-in-progress formalization snapshot accompanying the study of the specified Newtonian free-fall periodic orbit with masses `(1, 3/4, 1/2)` and reduced linear stability. Author of the underlying research manuscript: Xiuzhi Yang. AI-assisted derivation and formalization. No peer-review claim is made.

**Scope and status (2026-12-24):** This archive contains the selected mathematical construction and certificate-checking foundations that were individually accepted by Lean 4.19.0 in the working environment. It is not a formal proof of the complete H₂ orbit, its global existence, or its linear stability. The separate numerical certificate replay has so far completed five of the 150 original local shooting segments (wide-flow enclosures, parameter derivatives, precise central residuals and matching to the same flow). The first wide macrostep of the sixth segment has also been accepted, covering regularized time [0,1]. The remaining sixth-segment macrostep and central residual, other original segments, global matching/root certificate, reconstruction and full monodromy/spectral bound remain outstanding. These large concrete local numerical certificates and their build chain are **not included** in this minimal archive. The project has not yet completed a full clean-room replay of all 150 segments.

Included targets:
- `ActualNewtonForceOrbit` and `PhysicalTimeOrbit`: reconstruction of physical Newtonian/Hamiltonian dynamics from a solution satisfying the stated regularized-clock and geometry hypotheses.
- `CanonicalStrictEllipticity`, `AdaptedStrictEllipticity`, `BrakeTraceSquare`: conditional algebraic/stability criteria, not an assertion that the global return matrix satisfies their hypotheses.
- `FiniteSchurInverse`, `FiniteSchurNorm`, `Schur3IntervalInverse`, `KrawczykRowCertificate`: rigorous multiple-shooting inverse and interval defect-bound tools, not the accepted global shooting root.
- `ScaleBudgetGeometry`, `RoundedDagBox`: exact rational interval and packed-polynomial certificate soundness.

The `Lean/` directory contains the complete local source-import closure of these selected targets (not the concrete 150-segment certificates). The manifest pins SHA-256 for each source in dependency order. `AXIOM-SUMMARIES.tsv` records available observed kernel axiom reports; only the standard Lean axioms propext, Classical.choice and Quot.sound are reported where such reports exist. No custom axioms, admitted proofs, or native-decide proof calls are included. Individual compilation succeeded in the research environment; the packaged standalone replay has not itself been cold-replayed.

## Replay the selected foundations

Install elan/Lean 4.19.0 and Python 3. From the extracted archive directory:

```sh
lake update
lake exe cache get
lake env python3 replay.py
```

The Lake dependency is pinned to the Mathlib commit used for the original verification. A sufficiently large disk and memory are necessary to build/replay the dependency closure. The replay checks all source hashes before compiling and verifies the selected modules in dependency order. Passing this replay validates this foundational snapshot only, not the outstanding full orbit proof.

## Source archive

[Download source ZIP](H2-Lean-stage-foundations-2026-12-24.zip). Extract into a fresh directory before reproduction. SHA-256: `e14c780a6b0d28946662e8b347dd4305a224934f0b00008582016d37dd11c567`.
