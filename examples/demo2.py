import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.vdrb import VirtualizedDualRailBit
from src.visualize import visualize_dual_rail


def main():
    print("=== Virtualized Dual-Rail Bit Sequence Demo ===")
    bit_sequence = input("Enter a sequence of bits (e.g., 0101): ").strip()

    results = []  # Store results for summary

    for idx, bit_char in enumerate(bit_sequence):
        if bit_char not in ("0", "1"):
            print(f"Skipping invalid character '{bit_char}' at position {idx+1}")
            continue

        bit_value = int(bit_char)
        vdrb = VirtualizedDualRailBit(bit_value)

        print(f"\n--- Processing Bit {idx+1}: {bit_value} ---")
        initial = vdrb.representation()
        print("Initial:", initial)

        flipped = vdrb.apply_not()
        after_not = flipped.representation()
        print("After NOT:", after_not)

        fanout_result = vdrb.fanout()
        print("Fanout:", fanout_result)

        func = lambda x: x ^ 1
        processed = vdrb.process_function(func)
        print("Processed (f(x) = x XOR 1):", processed)

        # Save results for summary
        results.append({
            "Bit #": idx + 1,
            "Input": bit_value,
            "Initial": initial,
            "After NOT": after_not,
            "Fanout": fanout_result,
            "Processed XOR": processed
        })

        # Announce visualization
        print("Close visualization to visualise next bit...")
        visualize_dual_rail(bit_value)

    # Final Summary
    print("\n=== Final Summary ===")
    print(f"{'Bit #':<6} {'Input':<6} {'Initial':<12} {'After NOT':<12} {'Fanout':<20} {'Processed XOR':<15}")
    print("-" * 75)
    for r in results:
        print(f"{r['Bit #']:<6} {r['Input']:<6} {str(r['Initial']):<12} {str(r['After NOT']):<12} {str(r['Fanout']):<20} {str(r['Processed XOR']):<15}")


if __name__ == "__main__":
    main()
