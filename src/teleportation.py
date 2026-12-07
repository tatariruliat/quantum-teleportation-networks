import numpy as np

from qiskit import QuantumCircuit
from qiskit.quantum_info import (
    Statevector,
    DensityMatrix,
    partial_trace)

#initial state:
def create_state(theta, phi):
    alpha = np.cos(theta / 2)
    beta = np.exp(1j * phi) * np.sin(theta / 2)

    return Statevector([alpha, beta])

#create of an entangled pair:
def prepare_entangled_pair(state):
    circuit = QuantumCircuit(3)
    circuit.prepare_state(state.data, 0)
    circuit.h(1)
    circuit.cx(1, 2)

    return circuit

def teleportation_operations():
    circuit = QuantumCircuit(3)

    #Alice's operations:
    circuit.cx(0, 1)
    circuit.h(0)
    circuit.barrier()

    #Bob's corrections:
    circuit.cx(1, 2)
    circuit.cz(0, 2)

    return circuit

def create_teleportation_circuit(state):
    circuit = prepare_entangled_pair(state)
    circuit.barrier()
    circuit.compose(
        teleportation_operations(),
        inplace=True)

    return circuit

def teleport(state, noise=None):
    preparation = prepare_entangled_pair(state)

    system_state = DensityMatrix.from_instruction(
        preparation)

    #noise during entanglement distribution:
    if noise is not None:
        system_state = system_state.evolve(
            noise, qargs=[2])

    #complete the teleportation protocol:
    final_state = system_state.evolve(
        teleportation_operations())

    #attaining the state of Bob:
    return partial_trace(final_state, [0, 1])
