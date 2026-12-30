# A Collision-Free Free-Fall Three-Body Periodic Orbit with Certified Reduced Linear Stability

**Xiuzhi Yang · December 2026**

For Newtonian masses \((1,3/4,1/2)\), the H2 orbit is an **exact collision-free periodic trajectory** with all three bodies simultaneously at rest at two instants. Its four nontrivial Floquet multipliers at fixed energy and zero angular momentum are distinct and on the unit circle after symmetry reduction. This is reduced **linear** stability, not nonlinear Lyapunov or KAM stability. We certify an orbit and its spectrum, not a least period or a theorem for all masses.

- [English paper](paper.pdf) · [LaTeX source](paper.tex)
- [Detailed proof in Chinese](proof-details-zh.md) · [Certificate figure](certificate-summary.png)
- [Reproduction guide](REPRODUCE.md) · [Source, interval records and machine-readable certificate](h2-reproducibility.zip)

The numerical H2 orbit, including the numerical stability observation, is due to Ivan Hristov and was published as numerical data in [Steve Trettel's archive](https://github.com/stevejtrettel/choreographies/blob/4232fd434bc9cea2e062cbb233e37c54b5c82385/slop/prototypes/floquet/ivan-342.json). The contribution here is the interval certification. The paper has not been peer reviewed.

**AI assistance.** ChatGPT was used to assist the derivations.

## Lean verification checkpoint — 24 December 2026

[Source and reproduction instructions](lean-work-in-progress/checkpoints/2026-12-24/README.md). This is an explicitly incomplete intermediate formalization; it does not certify the complete theorem. The original manuscript and numerical materials are unchanged.

## Lean checkpoint — 28 December 2026

[Stage 6 source-only checkpoint](lean-work-in-progress/checkpoints/2026-12-28-stage-6/README.md): sixteen complete local shooting segments, with the seventeenth still incomplete. This is an intermediate formalization, not a formal certificate for the entire theorem. Earlier manuscript and numerical materials are unchanged.

## Lean checkpoint — 30 December 2026

[Stage 7 verified-source checkpoint](./lean-work-in-progress/checkpoints/2026-12-30-stage-7/README.md): 24 of 150 local shooting segments are complete; original segment 25 is partially certified through 192/672 geometry rows and 12,288/43,008 scalar gates. A separate 64-row raw coefficient audit is auxiliary only. The full formal orbit and stability theorem remains unfinished; this source increment does not contain every dependency.

## Lean checkpoint — 31 December 2026

[Stage 8 verified-source checkpoint](./lean-work-in-progress/checkpoints/2026-12-31-stage-8/README.md): 24 of 150 local shooting segments complete; original segment 25 now 296/672 source, geometry and length rows and 18,944/43,008 scalar gates. The 20 verified new Lean modules are archived with exact source hashes and historical verification provenance. This is a partial formalization, not a completed formal proof of the periodic orbit or reduced linear stability. The original manuscript and earlier materials remain unchanged.
