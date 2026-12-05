# Error and correction ledger

## PROFILE-ERR.001 · Incorrect action version annotation

- Date/type: 2026-12-06 · factual implementation error, caught before publication.
- Evidence: GitHub's tags API maps `7d95e7d4cdc028dd1e1cbd957d65f35efb12ae39` to `v0.9.3`; the initial workflow comment incorrectly said `0.10.0`.
- Impact: misleading maintenance annotation; the pinned executable revision was unchanged.
- Cause: the version label was supplied before checking the exact tag-to-SHA mapping.
- Correction: changed the comment to `v0.9.3` and checked it against the upstream tags API.
- Prevention: record version labels only from the verified tag mapping, or leave the label out.
- Status: resolved; corrected before the initial commit.

## PROFILE-ERR.002 · Animation check used the wrong SVG mechanism

- Date/type: 2026-12-06 · unsupported implementation assumption and execution error.
- Evidence: [first workflow run](https://github.com/HUKAIR/HUKAIR/actions/runs/47548179718) generated the SVGs successfully, then failed because the checker expected `@keyframes`. Upstream `src/create-3d-contrib.ts` uses SMIL `animateTransform` and `animate` elements.
- Impact: the first run published no chart; the proposed CSS reduced-motion override would not stop SMIL.
- Cause: the checker and accessibility override were written before inspecting the actual animation implementation.
- Correction: check the SVG animation elements; generate separate static variants and select them with the README's reduced-motion media queries.
- Prevention: bind animation checks and accessibility behavior to the actual rendered format, then run the real producer before claiming completion.
- Status: resolved. [Replacement run](https://github.com/HUKAIR/HUKAIR/actions/runs/47548392154) passed in GitHub Actions and published all four variants. Local readback confirmed 436 SMIL elements in each animated SVG and zero in each static SVG.
