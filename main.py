import numpy as np

from src.teleportation import (
    create_state,
    create_teleportation_circuit,
    teleport)
from src.fidelity_analysis import calculate_fidelity


def main():
    theta = np.pi / 3
    phi = np.pi / 4

    original_state = create_state(theta, phi)
    received_state = teleport(original_state)

    fidelity = calculate_fidelity(
        original_state,
        received_state)

    print("Quantum teleportation simulation")
    print("-" * 40)
    print("Original state:")
    print(np.round(original_state.data, 4))
    print("\nReceived density matrix:")
    print(np.round(received_state.data, 4))
    print(f"\nTeleportation fidelity: {fidelity:.6f}")

    circuit = create_teleportation_circuit(original_state)

    print("\nQuantum circuit:")
    print(circuit.draw(output="text"))


if __name__ == "__main__":
    main()
