import numpy as np
import pytest

from src.teleportation import create_state, teleport
from src.fidelity_analysis import calculate_fidelity


@pytest.mark.parametrize(
    "theta, phi",
    [
        (0, 0),
        (np.pi, 0),
        (np.pi / 2, 0),
        (np.pi / 2, np.pi),
        (np.pi / 2, np.pi / 2),
        (np.pi / 2, -np.pi / 2),#along the three main axes of the Bloch sphere
        (np.pi / 3, np.pi / 4)#arbitrary superposition
    ]
)
def test_ideal_teleportation(theta, phi):
    original_state = create_state(theta, phi)
    received_state = teleport(original_state)

    fidelity = calculate_fidelity(
        original_state,
        received_state
    )

    assert np.isclose(
        fidelity, 1.0, atol=1e-9, rtol=0
    )
