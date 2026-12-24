"""Bounded, deterministic validation and scenario modeling."""
import json
import re
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext

CENT = Decimal("0.01")
# Historical identifiers only. No live / current classification is asserted.
REFERENCE_CODES = frozenset({"P0003", "P0006", "P0007", "P0008", "P0009", "P0010"})
SOURCE = {
    "publisher": "Reserve Bank of India",
    "title": "Balance of Payments Manual for India, Attachment IV (2010)",
    "url": "https://rbi.org.in/SCRIPTS/PublicationsView.aspx?id=13013",
    "read_date": "2026-12-23",
    "scope": "Historical partial receipt-code identifiers only; current classifications unverified",
    "revision_notice": "https://rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=7026",
    "supplementary_ibu_reference": "https://ifsca.gov.in/Document/Legal/ifsca-circular-on-reporting-by-ibus-for-external-statistics-under-feters-sept-19-202219092022091311.pdf#page=14",
    "supplementary_scope": "IFSCA September 19, 2022 Annex II; IFSC Banking Unit statistical reporting only; not a retail route mapping",
    "revision_attachment_status": "Linked revised 2012 attachment inaccessible (human verification page); no classifications retained",
}
CHECKS = (
    "beneficiary_independently_confirmed",
    "current_purpose_code_confirmed",
    "sender_route_confirmed",
    "receiver_route_confirmed",
    "supporting_documents_confirmed",
    "tracking_reference_process_confirmed",
)
TOP = {"corridor", "expected_code", "selected_code", "sender_options",
       "target_inr", "scenarios", "checks"}
SCENARIO = {"name", "inr_per_usd", "fee_separate_usd", "fee_deducted_usd",
            "fee_deducted_inr", "quoted_by_bank"}

class InputError(ValueError):
    """Input error; user-supplied values must never be printed."""

def _keys(obj, allowed, label):
    if not isinstance(obj, dict):
        raise InputError(f"{label}: expected object")
    if set(obj) - allowed:
        raise InputError(f"{label}: unsupported field(s); do not include bank or identity details")

def _code(value, label):
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(r"P[0-9]{4}", value):
        raise InputError(f"{label}: expected P followed by four digits or null")
    return value

def _amount(value, label, places=2, positive=False):
    # Require fixed-point strings, no floats, exponent forms, or oversized values.
    if not isinstance(value, str) or not re.fullmatch(
        rf"(0|[1-9][0-9]{{0,11}})(\.[0-9]{{1,{places}}})?", value
    ):
        raise InputError(f"{label}: expected nonnegative fixed-point decimal string")
    n = Decimal(value)
    if positive and n <= 0:
        raise InputError(f"{label}: must be positive")
    return n

def _boolean(value, label):
    if type(value) is not bool:
        raise InputError(f"{label}: expected true or false")
    return value

def _unique_pairs(items):
    result = {}
    for key, val in items:
        if key in result:
            raise InputError("Duplicate JSON key")
        result[key] = val
    return result

def load_input(data):
    if len(data) > 64 * 1024:
        raise InputError("Input exceeds 64 KiB")
    def bad_constant(_):
        raise InputError("Non-finite JSON constants are not permitted")
    def bad_number(_):
        raise InputError("JSON numeric literals are not supported; use decimal strings")
    try:
        return json.loads(data, object_pairs_hook=_unique_pairs, parse_constant=bad_constant,
                          parse_int=bad_number, parse_float=bad_number)
    except (json.JSONDecodeError, UnicodeDecodeError, RecursionError):
        raise InputError("Invalid JSON") from None

def _money(n):
    return format(n.quantize(CENT), "f")

def model_scenario(target, row):
    _keys(row, SCENARIO, "scenario")
    if set(row) != SCENARIO:
        raise InputError("Scenario requires every fee, rate, label and quote flag")
    name = row["name"]
    if not isinstance(name, str) or name not in {"base", "optimistic", "conservative", "stress"}:
        raise InputError("Scenario name must be base, optimistic, conservative, or stress")
    r = _amount(row["inr_per_usd"], "FX rate", 8, True)
    separate = _amount(row["fee_separate_usd"], "separate USD fee")
    deductible = _amount(row["fee_deducted_usd"], "deducted USD fee")
    receive = _amount(row["fee_deducted_inr"], "deducted INR fee")
    quoted = _boolean(row["quoted_by_bank"], "quote flag")
    with localcontext() as ctx:
        ctx.prec = 60
        # Ceiling to smallest source cent meeting the target under this model.
        principal = ((target + receive) / r + deductible).quantize(CENT, rounding=ROUND_CEILING)
        gross = ((principal - deductible) * r).quantize(CENT, rounding=ROUND_FLOOR)
        net = gross - receive
        previous_net = ((principal - CENT - deductible) * r).quantize(CENT, rounding=ROUND_FLOOR) - receive
        # Invariant checks explicitly raise even when Python optimizations are enabled.
        if net < target or previous_net >= target:
            raise ArithmeticError("Scenario rounding invariant failed")
        return {
            "name": name,
            "rate_inr_per_usd": format(r, "f"),
            "modeled_wire_principal_usd": _money(principal),
            "modeled_total_debit_usd": _money(principal + separate),
            "modeled_net_inr": _money(net),
            "modeled_previous_cent_net_inr": _money(previous_net),
            "modeled_over_target_inr": _money(net - target),
            "exact_match_under_model": net == target,
            "bank_quote_attested_by_operator": quoted,
        }

def evaluate(obj):
    _keys(obj, TOP, "input")
    if obj.get("corridor") != "USD-INR":
        raise InputError("Only illustrative USD-INR corridor supported")
    expected = _code(obj.get("expected_code"), "receiver code")
    selected = _code(obj.get("selected_code"), "sender code")
    options = obj.get("sender_options")
    if options is not None:
        if not isinstance(options, list) or len(options) > 200:
            raise InputError("Sender options must be a list of receipt codes or null")
        options = [_code(v, "sender option") for v in options]
        if None in options or len(set(options)) != len(options):
            raise InputError("Sender options must be unique non-null codes")
    blockers = []
    if expected is None:
        blockers.append("Ask the receiving institution to confirm the exact purpose code in writing.")
    elif expected not in REFERENCE_CODES:
        blockers.append("Expected code is outside the historical partial reference; verify against current official documentation.")
    if selected is None:
        blockers.append("No sender code selected; do not guess or use an unrelated code.")
    elif selected not in REFERENCE_CODES:
        blockers.append("Sender code is outside the historical partial reference; confirm its meaning and route.")
    if expected is not None and selected is not None and expected != selected:
        blockers.append("Sender code and receiver-expected code differ; obtain a bank-confirmed resolution.")
    if options is None:
        blockers.append("Record the exact sender dropdown options; this tool cannot verify bank availability.")
    else:
        if expected is not None and expected not in options:
            blockers.append("Receiver-expected code absent from supplied sender options. Ask the sender bank for a supported route.")
        if selected is not None and selected not in options:
            blockers.append("Selected code absent from supplied sender options.")
    checks = obj.get("checks", {})
    _keys(checks, set(CHECKS), "checks")
    missing = []
    for key in CHECKS:
        if key not in checks or not _boolean(checks[key], key):
            missing.append(key)
    if missing:
        blockers.append("Independent confirmations or required evidence are missing.")
    target = _amount(obj.get("target_inr"), "target INR", positive=True)
    rows = obj.get("scenarios", [])
    if not isinstance(rows, list) or len(rows) > 4:
        raise InputError("Scenarios must be a list of at most four objects")
    results = [model_scenario(target, s) for s in rows]
    if len({r["name"] for r in results}) != len(results):
        raise InputError("Scenario names must be unique")
    # A modeled amount is never a wire instruction.
    if not results:
        blockers.append("No complete fee/FX scenarios supplied.")
    elif not any(r["name"] == "base" for r in results):
        blockers.append("Base scenario missing.")
    if results and not all(r["bank_quote_attested_by_operator"] for r in results):
        blockers.append("FX and/or fee inputs are estimates, not entirely bank-quoted.")
    base = next((r for r in results if r["name"] == "base"), None)
    if base and not base["exact_match_under_model"]:
        blockers.append("Base model overshoots exact net target; request a fixed-recipient-amount quote.")
    return {
        "status": "HOLD" if blockers else "REVIEW_REQUIRED",
        "scope": "Offline preflight only; no identity, account, eligibility, bank mapping, fees, or settlement verified",
        "target_inr": _money(target),
        "purpose": {"expected_code": expected, "selected_code": selected,
                    "expected_in_historical_reference": expected in REFERENCE_CODES,
                    "selected_in_historical_reference": selected in REFERENCE_CODES,
                    "source": SOURCE},
        "missing_confirmations": missing,
        "blockers": blockers,
        "scenarios": results,
        "next_step": "Use the questions with your institutions; never initiate a transfer based on this output.",
    }
