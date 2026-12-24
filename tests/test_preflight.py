import copy
import json
import random
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from wirepreflight.core import InputError, evaluate, load_input, model_scenario

ROOT = Path(__file__).resolve().parents[1]

def fixture(name="synthetic-review"):
    return json.loads((ROOT / "examples" / f"{name}.json").read_text())

class PreflightTests(unittest.TestCase):
    def test_review_never_approved(self):
        report = evaluate(fixture())
        self.assertEqual(report["status"], "REVIEW_REQUIRED")
        self.assertEqual(report["blockers"], [])
        self.assertEqual(report["scenarios"][0]["modeled_total_debit_usd"], "3150.00")
        self.assertEqual(report["scenarios"][0]["modeled_net_inr"], "250000.00")

    def test_code_mismatch_and_missing_dropdown(self):
        report = evaluate(fixture("blocked"))
        self.assertEqual(report["status"], "HOLD")
        self.assertTrue(any("differ" in v for v in report["blockers"]))
        self.assertTrue(any("absent" in v for v in report["blockers"]))
        self.assertEqual(len(report["missing_confirmations"]), 6)
        self.assertIn("rbi.org.in", report["purpose"]["source"]["url"])

    def test_current_authority_not_claimed(self):
        obj = fixture()
        obj["checks"]["current_purpose_code_confirmed"] = False
        obj.update(expected_code="P0003", selected_code="P0003", sender_options=["P0003"])
        report = evaluate(obj)
        self.assertEqual(report["status"], "HOLD")
        self.assertIn("historical", report["purpose"]["source"]["scope"].lower())
        self.assertNotIn("expected_reference", report["purpose"])
        self.assertTrue(report["purpose"]["expected_in_historical_reference"])

    def test_oversized_json_integer_cli(self):
        p = subprocess.run([sys.executable, "-m", "wirepreflight", "-"],
                           input='{"target_inr":' + '9' * 5000 + '}', cwd=ROOT,
                           text=True, capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("Traceback", p.stderr)
        self.assertNotIn("9"*50, p.stderr)
        self.assertEqual(p.stdout, "")

    def test_code_unverified(self):
        obj = fixture()
        obj.update(expected_code="P9999", selected_code="P9999", sender_options=["P9999"])
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_missing_code(self):
        obj = fixture()
        obj["expected_code"] = None
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_options_unknown(self):
        obj = fixture()
        obj["sender_options"] = None
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_incomplete_operator_attestation(self):
        obj = fixture()
        obj["checks"]["receiver_route_confirmed"] = False
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_unknown_sensitive_field_not_printed(self):
        obj = fixture()
        obj["bank_creds"] = "sensitive-test-marker"
        with self.assertRaises(InputError) as exc:
            evaluate(obj)
        self.assertNotIn("sensitive-test-marker", str(exc.exception))
        self.assertNotIn("bank_creds", str(exc.exception))

    def test_bad_check_type(self):
        obj = fixture()
        obj["checks"]["receiver_route_confirmed"] = "true"
        with self.assertRaises(InputError):
            evaluate(obj)

    def test_scenario_not_bank_quoted(self):
        obj = fixture()
        obj["scenarios"][0]["quoted_by_bank"] = False
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_no_scenarios(self):
        obj = fixture()
        obj["scenarios"] = []
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_no_base_scenario(self):
        obj = fixture()
        obj["scenarios"][0]["name"] = "stress"
        self.assertEqual(evaluate(obj)["status"], "HOLD")

    def test_exact_target_overshoot(self):
        obj = fixture()
        obj["target_inr"] = "250000.01"
        report = evaluate(obj)
        self.assertEqual(report["status"], "HOLD")
        self.assertEqual(report["scenarios"][0]["modeled_over_target_inr"], "0.79")

    def test_separate_and_deductible_fees(self):
        obj = fixture()
        s = obj["scenarios"][0]
        s.update(fee_separate_usd="25.00", fee_deducted_usd="15.00", fee_deducted_inr="80.00")
        report = evaluate(obj)
        row = report["scenarios"][0]
        self.assertEqual(row["modeled_wire_principal_usd"], "3141.00")
        self.assertEqual(row["modeled_total_debit_usd"], "3166.00")
        self.assertEqual(row["modeled_net_inr"], "250000.00")

    def test_randomized_minimal_principal(self):
        randomizer = random.Random(5549)
        base = fixture()["scenarios"][0]
        for _ in range(150):
            target = Decimal(randomizer.randint(1, 10**8)) / 100
            row = copy.deepcopy(base)
            row["inr_per_usd"] = str(Decimal(randomizer.randint(1, 50000))/1000)
            row["fee_deducted_usd"] = str(Decimal(randomizer.randint(0, 1000))/100)
            row["fee_deducted_inr"] = str(Decimal(randomizer.randint(0, 1000))/100)
            result = model_scenario(target, row)
            self.assertGreaterEqual(Decimal(result["modeled_net_inr"]), target)
            self.assertLess(Decimal(result["modeled_previous_cent_net_inr"]), target)

    def test_money_not_floats_or_exponents(self):
        for amount in (12.25, "1e3", "1.123", "-1", "NaN", "0", "1234567890123"):
            obj = fixture()
            obj["target_inr"] = amount
            with self.subTest(amount=amount), self.assertRaises(InputError):
                evaluate(obj)

    def test_reject_outflow_code(self):
        obj = fixture()
        obj["selected_code"] = "S0006"
        with self.assertRaises(InputError):
            evaluate(obj)

    def test_nonfinite_and_duplicate_keys(self):
        for raw in (b'{"x":NaN}', b'{"x":1,"x":2}', b'{' + b' '*65536):
            with self.subTest(raw=raw[:20]), self.assertRaises(InputError):
                load_input(raw)

    def test_malformed_scenario_label(self):
        obj = fixture()
        obj["scenarios"][0]["name"] = []
        with self.assertRaises(InputError):
            evaluate(obj)

    def test_no_duplicate_scenario_names(self):
        obj = fixture()
        obj["scenarios"].append(copy.deepcopy(obj["scenarios"][0]))
        with self.assertRaises(InputError):
            evaluate(obj)

    def test_cli_exit_codes_and_output(self):
        for name, code in (("blocked", 1), ("synthetic-review", 0)):
            p = subprocess.run([sys.executable, "-m", "wirepreflight", f"examples/{name}.json"],
                               cwd=ROOT, text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            json.loads(p.stdout)
        p = subprocess.run([sys.executable, "-m", "wirepreflight", "-"], input='{"secret":"redact-me"}',
                           cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("redact-me", p.stderr)
        self.assertEqual(p.stdout, "")

if __name__ == "__main__":
    unittest.main()
