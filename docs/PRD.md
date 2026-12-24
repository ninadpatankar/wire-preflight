# Product requirements: Wire Preflight v0.1

Historical intake specification for the initial MVP, not a current test or release report. The source and hosted QA checkpoint has subsequently been independently reviewed within the synthetic scope; see [validation record](LOCAL-VALIDATION.md). Any later feature must be planned and independently reviewed before release.

## User problem
Cross-border remittance forms expose purpose codes, bank-specific menus, opaque fee deductions and FX rates. A receiver may require a code unavailable in the sender UI. A user can accidentally choose an unrelated category or assume the amount sent equals the amount received. The product should expose these blockers before a human initiates a payment, not route money.

## Target users
Individuals preparing to discuss USD–INR remittances with their institutions. This narrow prototype deliberately does not classify investments or serve as legal/compliance advice. Synthetic offline scenarios are the expected demonstration use.

## MVP requirements and acceptance criteria
| ID | Requirement | Acceptance gate |
|---|---|---|
| R01 | Distinguish sender-selected and receiver-expected codes | Any mismatch, unknown code or absent sender option yields HOLD |
| R02 | Document reference provenance | RBI historical reference URL, read date and revised circular; omit unverified current classifications; no invented retail bank mapping |
| R03 | Track independent confirmation prerequisites | Missing or false attestations (including current purpose confirmation) yield HOLD; fully attested fixtures still REVIEW_REQUIRED |
| R04 | Accurate arithmetic with fee separation | Fixed-point decimal; all deterministic fixture values correct; property test 150 bounded scenarios, no rounding failures |
| R05 | Exact net target | Calculation returns minimum source cent meeting target and exposes overshoot; base overshoot blocks |
| R06 | Privacy and validation | No account/identity fields, no external calls; unknown fields, invalid types, excessive input, duplicate keys, malformed codes rejected; errors omit supplied values |
| R07 | CLI operability | Real subprocess tests: blocked exit 1, review exit 0, invalid exit 2; parse valid JSON |
| R08 | Quality and release controls | README, MIT license for original material, reproducible evaluator, CI workflow; PM/QA independently review evidence before release |

## Non-goals / hard exclusions
Payment execution, connecting to real bank accounts, transaction-specific code recommendations, beneficiary verification, regulatory interpretation, live rates, current lane availability, bank credentials, guarantees of arrival or exact amount. No real user transaction data may be added to the repository.

## Metrics and release gate
- All mapped executable acceptance checks pass (100%; failure is release blocking).
- 150/150 deterministic generated rounding scenarios meet target minimally.
- 0 network dependencies or network calls; no sensitive data in public fixtures.
- Independent code, threat model, financial semantics and source review completed; any critical/high findings resolved.
- Real runtime: Python CLI and unittest. Mock inputs: fictional fees, rate, institution attestations. The initial PRD assumed local CI only; subsequent hosted evidence is recorded separately. No bank API or UI tested.

## Roadmap
Versioned official rule packs, more corridors, uncertainty range sensitivity, human-centric accessible UI. Every expansion requires source verification and separate acceptance/eval cases.
