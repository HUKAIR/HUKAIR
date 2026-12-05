# Error and correction ledger

## PROFILE-ERR.001 · Incorrect action version annotation

- Date/type: 2026-12-06 · factual implementation error, caught before publication.
- Evidence: GitHub's tags API maps `7d95e7d4cdc028dd1e1cbd957d65f35efb12ae39` to `v0.9.3`; the initial workflow comment incorrectly said `0.10.0`.
- Impact: misleading maintenance annotation; the pinned executable revision was unchanged.
- Cause: the version label was supplied before checking the exact tag-to-SHA mapping.
- Correction: changed the comment to `v0.9.3` and checked it against the upstream tags API.
- Prevention: record version labels only from the verified tag mapping, or leave the label out.
- Status: resolved; corrected before the initial commit.
