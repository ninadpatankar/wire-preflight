# Wire Preflight

> **Project status:** early, AI-assisted, human-directed offline prototype. Independent review accepted the narrow synthetic scope. The audited revision passed 26 unit tests, seven mapped acceptance gates and 150 deterministic rounding cases in each of two hosted Python environments. The earlier arithmetic oracle checked 2,000 synthetic cases. [Hosted CI evidence and limits](docs/LOCAL-VALIDATION.md). No package-registry distribution, production deployment, or real banking integration is claimed.

**Catch payment-purpose mismatches and fee assumptions before a human talks to a bank.** A dependency-free, privacy-first command-line checker for a narrow illustrative USD → INR remittance scenario. It never connects to a bank or payment network, holds credentials, verifies beneficiary identities, or executes a payment.

## Quick start

Python 3.10 or later. The source CLI uses only the standard library; Python 3.10 and 3.12 are the hosted test matrix. From the repository root:

    python -m wirepreflight examples/blocked.json
    python -m wirepreflight examples/synthetic-review.json
    python -m unittest discover -s tests -v

The first example deliberately returns exit code **1**, because the receiving institution's expected code is missing from the supplied sender dropdown; the chosen code mismatches it. The only safe output is HOLD. The second is entirely fictional and returns **REVIEW_REQUIRED** (exit 0): all local checks were attested, not independently verified. Malformed input returns exit 2. For stdin, run `python -m wirepreflight -`.

To install into an isolated environment from this source tree (the build may require downloading the pinned setuptools wheel):

    python -m venv .venv
    # Activate .venv using your platform’s instructions.
    python -m pip install .
    wire-preflight --help

Only use fictional fixtures for examples. There is no PyPI publication; do not install an unrelated package with a similar name.

## What it does

1. Separates the code expected by the receiving institution from the exact code options supplied by the sending institution. An absent or mismatched code is a blocker, not a reason to pick the nearest one. Historical identifiers are cited, but the tool deliberately contains no current classification labels.
2. Tracks operator attestations for separately confirming the beneficiary, current purpose code, route at both banks, supporting documents, and the post-payment reference process. Missing/false checks block.
3. Models several *user-supplied* rates and fee assumptions using bounded fixed-point Decimal arithmetic, never binary floats. It calculates the smallest possible source amount in USD cents whose modeled credit meets or exceeds the target, and shows if the target would be exceeded.
4. Emits deterministic machine-readable JSON suitable for review and CI, with no account numbers, names, identity documents or credentials in the schema.

## Input contract

| Field | Type | Meaning |
|---|---|---|
| corridor | literal USD-INR | Supported illustrative corridor only |
| expected_code | P followed by 4 digits, or null | Receiver-confirmed purpose, not inferred by this application |
| selected_code | same, or null | Actual selection in the sender interface |
| sender_options | distinct code list, or null | Actual visible options |
| target_inr | decimal string | Desired net receipt, not the wire principal |
| checks | object | Each independent confirmation is true only when separately checked |
| scenarios | list, max 4 | Named base, optimistic, conservative or stress assumptions |

Each scenario must provide `inr_per_usd` (INR per USD, maximum 8 fractional places), `fee_separate_usd` (charged in addition to principal), `fee_deducted_usd` (deducted before currency conversion), `fee_deducted_inr` (deducted after conversion), and a boolean `quoted_by_bank` (operator attestation, not live verification). All money fields must be nonnegative decimal strings with at most two decimal places; target and rate must be positive. Unknown fields, duplicate JSON keys and all JSON number literals (including nonfinite numbers and oversized integers) are rejected. See the synthetic fixtures.

### Example arithmetic

For the fictional amount ₹250,000, a hypothetical rate of ₹80/USD and a separately charged $25 fee:

- Wire principal: $3,125.00.
- Total modeled debit: $3,150.00.
- Modeled net: ₹250,000.00.

These are not a current FX quote or actual bank fees. With a stress rate ₹79.40/USD and extra hypothetical deductions, the second scenario produces a different debit and can overshoot the target.

Formula (model assumptions only):

    principal = ceil_to_USD_cent((target_INR + INR_deducted_fee) / rate + USD_deducted_fee)
    total_debit = principal + USD_separate_fee
    net_credit = floor_to_INR_paisa((principal - USD_deducted_fee) * rate) - INR_deducted_fee

For a required exact INR amount, a rounded source principal may not yield that amount. Ask about a fixed-recipient-amount quote and fees rather than rounding or overpaying automatically. Real fees can be unexpected, FX may move, settlement timing can differ, and institution-specific rounding may differ from this conservative model.

## Evidence and limitations

- Historical identifiers only are drawn from the [RBI Balance of Payments Manual, Attachment IV (2010)](https://rbi.org.in/SCRIPTS/PublicationsView.aspx?id=13013), reviewed Dec 23, 2026. The [February 29, 2012 revised FETERS circular](https://rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=7026) identifies an updated classification effective April 2012; the linked revised attachment could not be retrieved because of human verification. The withdrawn 52220/52221 annexures are excluded. No code meanings are bundled pending current authoritative verification. Confirm the current purpose and route with your institutions: historical membership does not establish current validity.
- The [IFSCA September 19, 2022 circular and Annex II](https://ifsca.gov.in/Document/Legal/ifsca-circular-on-reporting-by-ibus-for-external-statistics-under-feters-sept-19-202219092022091311.pdf#page=14) provides supplemental evidence for IFSC Banking Unit statistical reporting only. It does not establish applicability to a retail wire route or replace the unavailable revised RBI annexure.
- The [J.P. Morgan 2026 Global Wires Formatting Guide, India section](https://www.jpmorgan.com/content/dam/jpm/cib/complex/content/treasury-services/global-payments-guide/global-wires-payments-formatting-requirements-guide.pdf#page=36) describes cross-border INR formatting and additional investor/declaration information for certain FDI codes. This is institution guidance for relevant wire services, **not evidence that any retail dropdown accepts a given code**. Check with both institutions.
- No specific transaction classification, instrument eligibility, legal/compliance advice, bank verification, fee assurance, or transferable payment instruction is provided. No output is approval to send money. The tool cannot verify the user's attestations. Its maximum status is REVIEW_REQUIRED.

## Privacy / threat model

All data remains local; no networking, logging service, credential store, telemetry, or bank API. The output contains supplied amounts and purpose codes, which may still be sensitive; keep it private. No recipient names, account numbers, SWIFT/BIC codes, identity documents or banking credentials are needed. Use synthetic fixtures for demos and tests. Input validation limits data size and refuses unknown fields rather than accidentally logging private account fields; errors display no field values. Operators remain responsible for safe storage of their own inputs and output.

## Scope roadmap

- Versioned, cited, independently reviewed rule packs for additional corridors.
- Fee range sensitivity and bank-confirmed fixed-credit quote comparison.
- Local UI accessible to nontechnical users.
- Structured export of non-sensitive questions, never bank automation.

MIT-licensed original project code, with AI assistance disclosed. External sources are linked references; no affiliation or endorsement implied. See [third-party build and runtime scope](provenance/THIRD-PARTY-NOTICES.md). Wire Preflight is a descriptive project title, not presented as a registered mark or bank product.
