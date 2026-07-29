from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import numpy as np


SHOTS = 4096
simulator = AerSimulator()


def bell_pair_measurement_circuit(angle_a_deg, angle_b_deg):
   
    qc = QuantumCircuit(2, 2)

    # Step 1: Create the Bell pair |Phi+> = (|00> + |11>)/sqrt(2)
    qc.h(0)
    qc.cx(0, 1)

    # Step 2: Rotate into the measurement basis for each party's chosen angle.
    # For a spin-1/2 qubit, measuring along angle theta on the Bloch sphere (in the X-Z plane) is equivalent to applying RY(-theta) then measuring in the computational (Z) basis.
    qc.ry(-np.radians(angle_a_deg), 0)
    qc.ry(-np.radians(angle_b_deg), 1)

    # Step 3: Measure
    qc.measure(0, 0)
    qc.measure(1, 1)

    return qc


def correlation(angle_a_deg, angle_b_deg, shots=SHOTS):
    
    qc = bell_pair_measurement_circuit(angle_a_deg, angle_b_deg)
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=shots).result()
    counts = result.get_counts()

    agree = counts.get("00", 0) + counts.get("11", 0)
    disagree = counts.get("01", 0) + counts.get("10", 0)

    return (agree - disagree) / shots


def run_chsh_experiment():
    # These angles are the standard optimal choice that maximizes |S|
    # for spin-1/2 qubits, where E(a,b) = cos(a-b) for the |Phi+> Bell state
    a, a_prime = 0, 90
    b, b_prime = 45, 135

    e_ab = correlation(a, b)
    e_ab_prime = correlation(a, b_prime)
    e_a_prime_b = correlation(a_prime, b)
    e_a_prime_b_prime = correlation(a_prime, b_prime)

    S = e_ab - e_ab_prime + e_a_prime_b + e_a_prime_b_prime

    print("=" * 60)
    print("CHSH BELL INEQUALITY EXPERIMENT")
    print("=" * 60)
    print(f"E(a={a}°,  b={b}°)   = {e_ab:+.4f}")
    print(f"E(a={a}°,  b'={b_prime}°) = {e_ab_prime:+.4f}")
    print(f"E(a'={a_prime}°, b={b}°)   = {e_a_prime_b:+.4f}")
    print(f"E(a'={a_prime}°, b'={b_prime}°) = {e_a_prime_b_prime:+.4f}")
    print("-" * 60)
    print(f"S = E(a,b) - E(a,b') + E(a',b) + E(a',b') = {S:+.4f}")
    print()
    print(f"Classical / local hidden-variable bound:  |S| <= 2")
    print(f"Quantum mechanical (Tsirelson) bound:      |S| <= 2*sqrt(2) ~= {2*np.sqrt(2):.4f}")
    print()
    if abs(S) > 2:
        print(f"RESULT: |S| = {abs(S):.4f} > 2  ->  Bell inequality VIOLATED.")
        print("This confirms the correlations cannot be explained by any")
        print("local hidden-variable (classical) theory.")
    else:
        print(f"RESULT: |S| = {abs(S):.4f} <= 2  ->  No violation observed")
        print("(unexpected for an ideal simulator — check angle conventions).")


if __name__ == "__main__":
    run_chsh_experiment()