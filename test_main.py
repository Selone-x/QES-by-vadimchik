import subprocess
import sys
import unittest
from pathlib import Path


class SolverTests(unittest.TestCase):
    def test_equations(self):
        cases = (
            ("1\n-3\n2\n", "Discriminant: 1\nTwo real roots: 1 and 2"),
            ("1\n-2\n1\n", "Discriminant: 0\nOne real root: 1"),
            ("1\n0\n1\n", "Discriminant: -4\nNo real roots."),
            ("0\n2\n1\n", "Not a quadratic equation: a is zero."),
            ("1\n-0.2\n0.01\n", "Discriminant: 0.00\nOne real root: 0.1"),
        )
        for coefficients, output in cases:
            with self.subTest(coefficients=coefficients):
                result = subprocess.run(
                    [sys.executable, Path(__file__).with_name("main.py")],
                    input=coefficients,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(result.stdout, f"a: b: c: {output}\n")
