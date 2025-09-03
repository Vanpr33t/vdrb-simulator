import unittest
import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.vdrb import VirtualizedDualRailBit


class TestVirtualizedDualRailBit(unittest.TestCase):

    def test_initialization(self):
        bit0 = VirtualizedDualRailBit(0)
        self.assertEqual(bit0.representation(), (0, 1))

        bit1 = VirtualizedDualRailBit(1)
        self.assertEqual(bit1.representation(), (1, 0))

    def test_not_operation(self):
        bit = VirtualizedDualRailBit(0)
        flipped = bit.apply_not()
        self.assertEqual(flipped.representation(), (1, 0))

        bit = VirtualizedDualRailBit(1)
        flipped = bit.apply_not()
        self.assertEqual(flipped.representation(), (0, 1))

    def test_fanout(self):
        bit = VirtualizedDualRailBit(1)
        fanout = bit.fanout()
        self.assertEqual(fanout, ((1, 0), (1, 0)))

        bit = VirtualizedDualRailBit(0)
        fanout = bit.fanout()
        self.assertEqual(fanout, ((0, 1), (0, 1)))

    def test_process_function(self):
        func = lambda x: x ^ 1  # simple NOT/XOR-1

        bit = VirtualizedDualRailBit(0)
        processed = bit.process_function(func)
        self.assertEqual(processed, (1, 0))

        bit = VirtualizedDualRailBit(1)
        processed = bit.process_function(func)
        self.assertEqual(processed, (0, 1))


if __name__ == "__main__":
    unittest.main()
