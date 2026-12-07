import numpy as np
from qiskit.quantum_info import Kraus

#chek the noise intenity value:
def check_probability(p):
    if not 0 <= p <= 1:
        raise ValueError("Noise parameter must be between 0 and 1")

#create matematical models of quantum channels:
def depolarizing_noise(p):
    check_probability(p)

    identity = np.eye(2)
    x = np.array([[0, 1], [1, 0]])#Pauli matrices:
    y = np.array([[0, -1j], [1j, 0]])
    z = np.array([[1, 0], [0, -1]])

    operators = [
        np.sqrt(1 - 3 * p / 4) * identity,
        np.sqrt(p / 4) * x,
        np.sqrt(p / 4) * y,
        np.sqrt(p / 4) * z]

    return Kraus(operators)

#Kraus operators:
def phase_damping(p):
    check_probability(p)
    k0 = np.array([
        [1, 0],
        [0, np.sqrt(1 - p)]])
    k1 = np.array([
        [0, 0],
        [0, np.sqrt(p)]])

    return Kraus([k0, k1])

def amplitude_damping(p):
    check_probability(p)
    k0 = np.array([
        [1, 0],
        [0, np.sqrt(1 - p)]])
    k1 = np.array([
        [0, np.sqrt(p)],
        [0, 0]])

    return Kraus([k0, k1])


