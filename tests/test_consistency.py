import unittest

from engine.consistency import check_consistency


class TestConsistencyEngine(unittest.TestCase):

    def test_valid_information(self):
        facts = [
            "engine_does_not_start",
            "lights_are_dim"
        ]

        result = check_consistency(facts)

        self.assertTrue(result["is_consistent"])
        self.assertEqual(result["conflicts"], [])

    def test_engine_running_and_not_starting(self):
        facts = [
            "engine_running",
            "engine_does_not_start"
        ]

        result = check_consistency(facts)

        self.assertFalse(result["is_consistent"])
        self.assertEqual(len(result["conflicts"]), 1)

    def test_engine_running_and_not_cranking(self):
        facts = [
            "engine_running",
            "engine_does_not_crank"
        ]

        result = check_consistency(facts)

        self.assertFalse(result["is_consistent"])
        self.assertEqual(len(result["conflicts"]), 1)

    def test_multiple_contradictions(self):
        facts = [
            "engine_running",
            "engine_does_not_start",
            "engine_does_not_crank"
        ]

        result = check_consistency(facts)

        self.assertFalse(result["is_consistent"])
        self.assertEqual(len(result["conflicts"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
