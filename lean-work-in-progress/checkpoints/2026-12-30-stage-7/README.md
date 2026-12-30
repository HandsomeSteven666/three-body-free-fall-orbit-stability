# H2 orbit — partial Lean checkpoint 7 (30 December 2026)

## Verified scope
The H2 calculation concerns the fixed Newtonian masses (1, 3/4, 1/2) and the specific collision-free free-fall orbit described in the paper.

The first **24 of 150** local shooting segments have been certified in the ongoing Lean formalization. The segment-24 certified wide and center trajectory and joint derivative/terminal matching constitute a completed local segment, not proof of the full periodic orbit or final reduced stability theorem.

Segment 25 is incomplete. Its common actual center proof covers 192/672 source/geometry rows and 12,288/43,008 scalar gates. Earlier initial/matching and 640 margin/box gates are verified on this prefix. The full original P256 selector/geometry gate and full segment-25 trajectory are not completed. The proposed distance checks are not counted by this checkpoint.

The 64 additional raw coefficient norm and high-bit-zero theorems (the 16 independent RawAudit modules, rows 192–255) passed separately in Lean's kernel, depending on propext only. They are **auxiliary raw arithmetic**, not integrated source/geometry/scalar/trajectory proofs. They must not be counted as advancing the original prefix beyond P192 or the whole-segment count beyond 24.

## Source-only increment
This snapshot contains **82 verified-source entries**: 63 actual P128/P192-related modules, 16 separately checked raw audit modules, and three available actual whole-flow endpoint sources for segments 22–24. It is a compact intermediate handoff rather than all earlier generated source data or a self-contained replay bundle. No build objects, private logs, or unverified candidates are included. The manifest records source, historical object and kernel-log hashes for integrity. Checks used Lean 4.19.0 and `--trust=0`.

### Reassemble and examine
Download the numbered binary parts in this directory and run:
```sh
cat source-checkpoint.zip.part* > source-checkpoint.zip
sha256sum -c SHA256SUMS
unzip -t source-checkpoint.zip
unzip source-checkpoint.zip
```

The extracted `source-manifest.json` records included Lean sources and their hashes. Replaying the original segment-25 prefix requires earlier verified dependencies and coefficient certificates from the preceding project; the whole dependency closure is not bundled here. Each standalone RawAudit file can be checked independently with `lean --trust=0` using Lean 4.19.0. They share a helper name so they should be checked separately, not imported together without a justified namespace change.

The original paper, numerical claim and prior materials are unmodified. The complete formal periodic-orbit and reduced spectral-stability proof remains unfinished.
