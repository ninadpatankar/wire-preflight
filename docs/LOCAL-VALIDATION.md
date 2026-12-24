# Validation record

## Current audited engineering checkpoint

Main source revision [168471f9](https://github.com/ninadpatankar/wire-preflight/commit/168471f98f1b956202d3bd84fe024956515a82ae), checked December 24, 2026:

- [Hosted main matrix](https://github.com/ninadpatankar/wire-preflight/actions/runs/51624121487): CPython 3.10.22 and 3.12.16, both completed successfully; 26/26 unit tests, seven mapped gates (R01–R07) and 150 synthetic rounding cases each.
- [Hosted QA matrix](https://github.com/ninadpatankar/wire-preflight/actions/runs/51623787248) ran the same exact source commit and passed the same checks.
- Both isolated environments installed the lockfile-verified build wheels, built twice with identical bytes, performed `pip check`, and exercised the installed CLI outside the source tree. The four matrix jobs reported the same own-wheel SHA-256 `dfc7511e95a67f65cb84eb8a7442cf2a6a195f2e9b661aead41015b7311bde23`, with nine expected entries, the MIT license and zero runtime distribution dependencies.
- All fixtures and calculations are fictional. The tool never verifies current regulatory classification, bank identity, transaction eligibility or settlement. The maximum status is REVIEW_REQUIRED, not payment authorization. Results are not financial advice.

This evidence concerns the exact above revision and tested environments only. Documentation-only changes may alter the built wheel metadata and hash; verify them with a fresh CI run. No package-registry or production deployment is claimed. Complete environment-wide license/compliance review remains outside this evidence; see [third-party scope](../provenance/THIRD-PARTY-NOTICES.md).

## Historical local review

Earlier source revision `3c8cb0ecd68b58e9ed85968b513d307f65d8a157` passed 22/22 unit tests and a separate 2,000-case deterministic rational arithmetic oracle. The original PRD, evaluator snapshot and QA handoff record initial development conditions, not the latest release decision; initial pending checkpoints have been superseded within the documented scope, but current purpose-code interpretation is intentionally not provided.

## Reproduce

```sh
python -m pip install .
python -m unittest discover -s tests -v
python evals/run.py
wire-preflight --help
```

The same-environment locked wheel replay is implemented in the versioned GitHub Actions workflow. Reproducibility in the tested environments does not imply signed provenance, universal platform compatibility or security certification.
