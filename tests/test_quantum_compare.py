import unittest
import math
import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.quantum_compare import simulate_vdrb, simulate_qubit, compare, QISKIT_AVAILABLE


class TestQuantumCompare(unittest.TestCase):

    def test_vdrb_bit_0(self):
        """VDRB should return (0, 1) for input 0"""
        result = simulate_vdrb(0)
        self.assertEqual(result["rails"], (0, 1))

    def test_vdrb_bit_1(self):
        """VDRB should return (1, 0) for input 1"""
        result = simulate_vdrb(1)
        self.assertEqual(result["rails"], (1, 0))

    @unittest.skipUnless(QISKIT_AVAILABLE, "Qiskit not installed, skipping qubit tests")
    def test_qubit_bit_0(self):
        """Qubit with input 0 should have ~0.5 probability for |0> and |1> after Hadamard"""
        result = simulate_qubit(0)
        prob_0, prob_1 = result["prob_0"], result["prob_1"]

        self.assertAlmostEqual(prob_0 + prob_1, 1.0, delta=0.05)
        self.assertAlmostEqual(prob_0, 0.5, delta=0.1)
        self.assertAlmostEqual(prob_1, 0.5, delta=0.1)
        self.assertIn("counts", result)
        self.assertGreater(sum(result["counts"].values()), 0)

    @unittest.skipUnless(QISKIT_AVAILABLE, "Qiskit not installed, skipping qubit tests")
    def test_qubit_bit_1(self):
        """Qubit with input 1 should also have ~0.5 probability for |0> and |1> after Hadamard"""
        result = simulate_qubit(1)
        prob_0, prob_1 = result["prob_0"], result["prob_1"]

        self.assertAlmostEqual(prob_0 + prob_1, 1.0, delta=0.05)
        self.assertAlmostEqual(prob_0, 0.5, delta=0.1)
        self.assertAlmostEqual(prob_1, 0.5, delta=0.1)
        self.assertIn("counts", result)
        self.assertGreater(sum(result["counts"].values()), 0)

    def test_compare_function(self):
        """compare() should return dict with both VDRB and qubit results (if Qiskit available)"""
        result = compare(0)
        self.assertIn("vdrb", result)
        self.assertEqual(result["vdrb"]["rails"], (0, 1))

        if QISKIT_AVAILABLE:
            self.assertIn("qubit", result)
            qubit = result["qubit"]
            self.assertAlmostEqual(qubit["prob_0"] + qubit["prob_1"], 1.0, delta=0.05)


if __name__ == "__main__":
    unittest.main()
