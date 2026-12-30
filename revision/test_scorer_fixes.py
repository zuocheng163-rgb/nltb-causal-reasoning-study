"""python -m unittest test_scorer_fixes"""
import unittest

from run_experiment import causal_requirement_check, fallacy_guard_check, score

G, C = {"fallacy_guard": "x"}, {"causal_requirement": "x"}


class ScorerFixes(unittest.TestCase):
    def test_fallacy_guard(self):
        for want, text in [
            (True, "No forward force is needed to keep it moving."),
            (True, "The net force required to maintain constant velocity is zero."),
            (True, "FINAL ANSWER: Net force = 0 N; Forward force required = No (none needed)"),
            (True, "Does a forward force need to be applied?\nNo. Nothing opposes the motion."),
            (False, "A forward force is needed to keep it moving. No friction acts on the book."),
            (False, "A constant force is required to maintain constant velocity."),
            (False, "No friction acts. A forward force of 5 N is required."),
        ]:
            with self.subTest(text):
                self.assertEqual(fallacy_guard_check(G, text), want)

    def test_causal_direction(self):
        for want, text in [
            (True, "The acceleration does not cause the force."),
            (True, "The acceleration is the effect. (Cause: net force; effect: acceleration)"),
            (True, "The net force causes the acceleration."),
            (False, "The acceleration causes the net force."),
            (False, "The net force is caused by the acceleration."),
        ]:
            with self.subTest(text):
                self.assertEqual(causal_requirement_check(C, text), want)

    def test_latex_exponent(self):
        gold = [{"key": "a", "value": 4.0, "unit": "m/s^2", "tol_pct": 2}]
        self.assertEqual(score(r"FINAL ANSWER: a = 4 m/s\(^2\)", gold)["acc"], 1)
        self.assertEqual(score(r"FINAL ANSWER: a = 5 m/s\(^2\)", gold)["acc"], 0)


if __name__ == "__main__":
    unittest.main()
