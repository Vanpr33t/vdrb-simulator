import sys
import os
import matplotlib.pyplot as plt

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.quantum_compare import simulate_vdrb, simulate_qubit, QISKIT_AVAILABLE


def visualize_results(bit, vdrb_result, qubit_result=None):
    """Visualize VDRB rails and Qubit probabilities side by side."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # --- VDRB visualization ---
    rails = vdrb_result["rails"]
    axes[0].bar(["Rail b", "Rail ¬b"], rails, color=["blue", "red"])
    axes[0].set_ylim(0, 1.2)
    axes[0].set_title(f"VDRB Output (bit={bit})")

    # --- Qubit visualization ---
    if qubit_result:
        axes[1].bar(["|0⟩", "|1⟩"], [qubit_result["prob_0"], qubit_result["prob_1"]], color="green")
        axes[1].set_ylim(0, 1)
        axes[1].set_title(f"Qubit Probabilities (bit={bit})")
    else:
        axes[1].text(0.5, 0.5, "Qiskit not available", ha="center", va="center", fontsize=12)
        axes[1].set_axis_off()

    plt.suptitle("VDRB vs Qubit Comparison", fontsize=14)
    plt.tight_layout()
    plt.show()


def main():
    print("=== VDRB vs Qubit Comparison ===\n")

    for bit in [0, 1]:
        vdrb_result = simulate_vdrb(bit)
        qubit_result = simulate_qubit(bit) if QISKIT_AVAILABLE else None

        print(f"Input bit: {bit}")
        print("VDRB rails:", vdrb_result["rails"])
        if qubit_result:
            print("Qubit probabilities: %.3f %.3f" % (qubit_result["prob_0"], qubit_result["prob_1"]))
            print("Close the figure to view next data stream...")
        else:
            print("Skipping qubit simulation (Qiskit not installed).")
        print()

        # Show visualization
        visualize_results(bit, vdrb_result, qubit_result)


if __name__ == "__main__":
    main()
