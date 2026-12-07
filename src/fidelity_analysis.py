import numpy as np

from qiskit.quantum_info import state_fidelity
from src.teleportation import create_state, teleport

#measure of the coincidence of quantum states (fidelity):
def calculate_fidelity(original_state, received_state):
    return float(state_fidelity(original_state, received_state))

#calculation of the average fidelity
#define 6 quantum states:
def get_test_states():
    angles = {
        "|0>": (0, 0),
        "|1>": (np.pi, 0),
        "|+>": (np.pi / 2, 0),
        "|->": (np.pi / 2, np.pi),
        "|+i>": (np.pi / 2, np.pi / 2),
        "|-i>": (np.pi / 2, -np.pi / 2)}

    states = {}

    for name, (theta, phi) in angles.items():
        states[name] = create_state(theta, phi)

    return states

#arithmetic mean for the teleportation of 6 states:
def average_fidelity(states, noise=None):
    values = []
    for state in states.values():
        received_state = teleport(state, noise)
        fidelity = calculate_fidelity(
            state, received_state)
        values.append(fidelity)

    return float(np.mean(values))
