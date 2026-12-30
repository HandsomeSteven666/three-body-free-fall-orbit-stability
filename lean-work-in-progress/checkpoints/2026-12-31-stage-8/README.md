# H2 orbit — partial Lean checkpoint 8 (31 December 2026)

## Verified scope and stopping point

This source-only increment concerns the original H2 orbit and the fixed Newtonian masses (1, 3/4, 1/2). It advances the common original center proof of segment 25; it does not advance the count of completed local shooting segments.

| Gate | Previous checkpoint (P192) | Current checkpoint (P296) |
| --- | ---: | ---: |
| Complete local shooting segments | 24/150 | 24/150 |
| Segment 25 certified source, geometry and length rows | 192/672 | 296/672 |
| Segment 25 certified scalar gates | 12,288/43,008 | 18,944/43,008 |

Thus 104 additional original rows and 6,656 corresponding scalar gates have been integrated in the actual common prefix. Groups 12–17 are complete in this prefix; the first eight of sixteen rows in group 18 are integrated. The last verified proof is `Seg25CenterP296AppendJoint2206.lean`. The earlier 64-row auxiliary raw arithmetic audit is not added again to these counts.

The source validity lemmas use the original packed coefficients, and the successive actual appended geometry and scalar proofs transfer the previously verified prefix. This checkpoint contains neither the remaining segment-25 rows nor the full formal orbit or final reduced Floquet stability theorem. Reduced linear stability is not nonlinear or KAM stability. The original paper and its numerical certificate remain unchanged.

## Source and provenance

The archive includes 20 original verified Lean modules, together with a source manifest. The manifest includes bytewise SHA-256 digests of the actual sources, historical corresponding object and kernel-report hashes, and imports. The historical checks ran with Lean 4.19.0 and `--trust=0`. Their reported dependencies are from `propext`, `Classical.choice`, and `Quot.sound` only. During the archival pass, the recovered immutable archives were checked bytewise and by ZIP CRC, their source, historical object, and kernel report digests were compared with their respective records, and the published sources were checked for missing-proof placeholders. No new kernel run was performed during this archival pass.

One explicitly unsuccessful early P240 selector candidate is excluded. No binary build cache, failed candidate, private working log, or environment-specific generator script is published. The source manifest provides the historical original raw/model digests for identification; those raw files are not included in this increment. Consequently, this is a partial verified-source handoff, not a standalone reproduction of the complete original numerical-to-formal certificate.

## Reassembly and inspection

Fetch the numbered archive parts and the checksum manifest in this directory, then:

```sh
cat source-checkpoint.zip.part* > source-checkpoint.zip
sha256sum -c SHA256SUMS
unzip -t source-checkpoint.zip
unzip source-checkpoint.zip
```

The archive contains `sources/` and `source-manifest.json`; the manifest is also available separately. To replay these modules, use the project's original Lean 4.19.0 environment with the earlier certified dependencies (including `Seg25CenterP192JointCompact2187` and `SignedPairJet`) on the import path. These two earlier modules are not newly bundled here. Compile in import order, with `lean --trust=0 -j1 -s65536 -o Module.olean Module.lean`, putting the compiled source folder on `LEAN_PATH` together with the original dependency paths. Consult the manifest's import list; all dependencies with names introduced in this increment are included. Earlier [stage 7](../2026-12-30-stage-7/README.md) materials remain available, with their own stated dependency limitations.

This records the preserved intermediate stopping point of the formalization.
