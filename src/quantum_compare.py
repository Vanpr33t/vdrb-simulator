import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.vdrb import VirtualizedDualRailBit

# Try importing Qiskit modules
try:
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator
    QISKIT_AVAILABLE = True
except ImportError:
    QISKIT_AVAILABLE = False


def simulate_vdrb(bit_value: int):
    """Simulate Virtualized Dual-Rail Bit (VDRB)."""
    vdrb = VirtualizedDualRailBit(bit_value)
    return {"rails": vdrb.representation()}


def simulate_qubit(bit: int):
    """Simulate a qubit with Hadamard applied to input bit using Qiskit."""
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator

    qc = QuantumCircuit(1, 1)   # 1 qubit, 1 classical bit
    if bit == 1:
        qc.x(0)  # prepare |1>

    qc.h(0)       # apply Hadamard
    qc.measure(0, 0)

    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    result = simulator.run(compiled_circuit, shots=1000).result()
    counts = result.get_counts()

    prob_0 = counts.get("0", 0) / 1000
    prob_1 = counts.get("1", 0) / 1000

    return {"prob_0": prob_0, "prob_1": prob_1, "counts": counts}


def compare(bit_value: int):
    """Compare VDRB and qubit results for the same bit."""
    vdrb_result = simulate_vdrb(bit_value)

    if QISKIT_AVAILABLE:
        qubit_result = simulate_qubit(bit_value)
    else:
        qubit_result = None

    return {"vdrb": vdrb_result, "qubit": qubit_result}


def main():
    print("=== VDRB vs Qubit Comparison ===\n")

    for bit in [0, 1]:
        print(f"Input bit: {bit}")
        vdrb_result = simulate_vdrb(bit)
        print("VDRB rails:", vdrb_result["rails"])

        if QISKIT_AVAILABLE:
            qubit_result = simulate_qubit(bit)
            print("Qubit probabilities:", qubit_result["prob_0"], qubit_result["prob_1"])
            print("Qubit counts:", qubit_result["counts"])
        else:
            print("Skipping qubit simulation (Qiskit not installed).")

        print()


if __name__ == "__main__":
    main()
