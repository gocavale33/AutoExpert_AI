import unittest

from engine.inference_engine import forward_chain
from knowledge_base.rules import RULES


class TestInferenceEngine(unittest.TestCase):

    def test_all_20_rules_individually(self):
        for rule in RULES:
            with self.subTest(rule=rule["id"]):
                result = forward_chain(rule["conditions"])

                self.assertIn(rule["id"], result["fired_rules"])
                self.assertIn(rule["conclusion"], result["facts"])

    def test_empty_facts(self):
        result = forward_chain([])

        self.assertEqual(result["fired_rules"], [])
        self.assertEqual(result["trace"], [])

    def test_r01_battery_problem(self):
        result = forward_chain([
            "engine_does_not_start",
            "lights_are_dim"
        ])

        self.assertIn("R01", result["fired_rules"])
        self.assertIn("battery_problem", result["facts"])

    def test_multiple_diagnoses(self):
        result = forward_chain([
            "engine_does_not_start",
            "lights_are_dim",
            "fuel_gauge_empty"
        ])

        self.assertIn("R01", result["fired_rules"])
        self.assertIn("R03", result["fired_rules"])
        self.assertIn("battery_problem", result["facts"])
        self.assertIn("fuel_shortage", result["facts"])

    def test_no_matching_rule(self):
        result = forward_chain(["unknown_symptom"])

        self.assertEqual(result["fired_rules"], [])
        self.assertEqual(result["trace"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
