# Reproducing the H2 certificate

Unzip h2-reproducibility.zip. Run the following from the directory containing
verify-recorded.py and round3_h2_regularization/. Use 64-bit Linux, Python
3.12, GCC, and the following pinned numerical libraries.

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install python-flint==0.9.0 sympy==1.14.0
    sha256sum -c SHA256SUMS

## 1. Replay the recorded interval data

    python round3_h2_regularization/model/audit_generated_graph.py
    python verify-recorded.py round3_h2_regularization replay-recorded

The replay verifies available frozen sources, all 301 interval record hashes,
their inputs and continuous time coverage, then recomputes the shooting and
spectral gates. The original compiled backend, and its runtime library, are
not included or executed; recorded runtime hashes are retained as provenance.
This replay does not generate new ODE enclosures.

## 2. Regenerate every interval enclosure

Start from a fresh extracted copy. Build the backend and create a new
certificate directory. The frozen records are not part of the new calculation.

    python round3_h2_regularization/arb_backend_dot/build_portable.py
    python round3_h2_regularization/regularized_shooting.py init h2_reproduced
    python round3_h2_regularization/regularized_shooting.py run h2_reproduced 0 150
    python round3_h2_regularization/regularized_shooting.py spectrum-first h2_reproduced
    python round3_h2_regularization/regularized_shooting.py assemble h2_reproduced --precision 512

To parallelize, replace the "run" line with independent contiguous segments
such as 0 50, 50 100 and 100 150 after initialization. Wait for all segments
and "spectrum-first" to finish before assembly. Use a new copy for the
original-record replay after rebuilding, since the frozen manifest is
intentionally not overwritten with a new runtime identity. The decisive
result is a final PASS with the collisionless full-brake and reduced linear
stability fields both true, not merely a locally successful run.

The source archive retains the applicable backend license and notices.
Third-party numerical data are cited by a pinned link; no external
reference-source cache is distributed.

## Publication replay

A separate Linux run rebuilt the backend, regenerated all 301 local records,
and obtained PASS again at 512 bits. The local interval results agree exactly
with the original records after leaving out environment identities and timing.
The root, linear, spectral, distance, initial-coordinate and period records of
the two final certificates agree exactly. The published archive retains the
original frozen provenance.
