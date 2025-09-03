import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.vdrb import VirtualizedDualRailBit
from src.visualize import visualize_dual_rail


def main():
    print("=== Virtualized Dual-Rail Bit Demo ===")

    # Get user input
    while True:
        try:
            user_input = int(input("Enter a bit (0 or 1): "))
            if user_input not in (0, 1):
                raise ValueError
            break
        except ValueError:
            print("Invalid input. Please enter 0 or 1.")

    # Initialize with user input
    bit = VirtualizedDualRailBit(user_input)
    print("Initial:", bit.representation())

    # Apply NOT
    flipped = bit.apply_not()
    print("After NOT:", flipped.representation())

    # Fanout
    fanout_result = bit.fanout()
    print("Fanout:", fanout_result)

    # Apply a simple function f(x) = x XOR 1
    func = lambda x: x ^ 1
    processed = bit.process_function(func)
    print("Processed (f(x) = x XOR 1):", processed)

    # Visualize rails
    visualize_dual_rail(user_input)


if __name__ == "__main__":
    main()
