"""Run acceptance metrics as JSON. No network, no writes."""
import io
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

MAPPING = {
    "R01": ["test_code_mismatch_and_missing_dropdown", "test_code_unverified", "test_missing_code", "test_options_unknown"],
    "R02": ["test_code_mismatch_and_missing_dropdown", "test_current_authority_not_claimed"],
    "R03": ["test_review_never_approved", "test_incomplete_operator_attestation", "test_scenario_not_bank_quoted"],
    "R04": ["test_separate_and_deductible_fees", "test_randomized_minimal_principal"],
    "R05": ["test_exact_target_overshoot", "test_randomized_minimal_principal"],
    "R06": ["test_unknown_sensitive_field_not_printed", "test_bad_check_type", "test_money_not_floats_or_exponents", "test_nonfinite_and_duplicate_keys", "test_reject_outflow_code", "test_malformed_scenario_label", "test_oversized_json_integer_cli"],
    "R07": ["test_cli_exit_codes_and_output"],
}

class Recorder(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.passed = set()

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.add(test.id().split(".")[-1])

def main():
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT / "tests"))
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, resultclass=Recorder).run(suite)
    mapped = {key: {"passed": all(t in result.passed for t in tests), "tests": tests}
              for key, tests in MAPPING.items()}
    report = {
        "scope": "local offline synthetic evals; independent review not performed by this evaluator",
        "tests_run": result.testsRun,
        "passed": len(result.passed),
        "failed": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "rounding_property_cases": 150 if "test_randomized_minimal_principal" in result.passed else None,
        "acceptance": mapped,
        "manual_review_pending": ["R02 current source interpretation", "R06 threat model", "R08 independent release review"],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if result.wasSuccessful() and all(v["passed"] for v in mapped.values()) and not result.skipped else 1

if __name__ == "__main__":
    raise SystemExit(main())
