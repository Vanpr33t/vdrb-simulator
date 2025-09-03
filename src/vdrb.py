"""
Virtualized Dual-Rail Bit (VDRB) Implementation

Author: Vanpreet Singh Sandhu
Description:
    A Virtualized Dual-Rail Bit (VDRB) carries both a bit (b) and its complement (¬b).
    This is a pedagogical analogy to quantum superposition, though entirely classical.
"""

class VirtualizedDualRailBit:
    def __init__(self, value: int):
        """
        Initialize a VDRB with a classical bit (0 or 1).

        Args:
            value (int): Must be 0 or 1.
        """
        if value not in (0, 1):
            raise ValueError("VDRB value must be 0 or 1.")
        self.value = value
        self.rails = (value, 1 - value)

    def __repr__(self):
        return f"VDRB{self.rails}"

    def representation(self):
        """
        Return the (b, ¬b) rails as a tuple.
        """
        return self.rails

    def as_tuple(self):
        """
        Alias for representation(), for compatibility.
        """
        return self.representation()

    def apply_not(self):
        """
        Simulates a NOT gate by flipping the bit.
        """
        new_val = 1 - self.value
        return VirtualizedDualRailBit(new_val)

    def fanout(self):
        """
        Simulate duplicating the rails to two destinations.
        (Allowed in classical systems, unlike in quantum.)
        """
        return (self.rails, self.rails)

    def process_function(self, func):
        """
        Apply a function f(x) to both rails.

        Args:
            func: A function that takes a single integer (0 or 1).

        Returns:
            A tuple (f(b), f(¬b))
        """
        return (func(self.rails[0]), func(self.rails[1]))
