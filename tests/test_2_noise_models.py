import numpy as np
import pytest

from src.noise_models import (depolarizing_noise, phase_damping, amplitude_damping)

from src.fidelity_analysis import (
    get_test_states,
    average_fidelity
)

MODELS = [
    depolarizing_noise,
    phase_damping,
    amplitude_damping]


@pytest.mark.parametrize("model", MODELS)
def test_zero_noise(model):
    states = get_test_states()

    fidelity = average_fidelity(states, model(0))

    assert np.isclose(fidelity, 1.0)


@pytest.mark.parametrize("p", [0, 0.2, 0.5, 0.8, 1])
def test_depolarizing_theory(p):
    states = get_test_states()

    simulated = average_fidelity(
        states, depolarizing_noise(p))

    theoretical = 1 - p / 2

    assert np.isclose(
        simulated, theoretical, atol=1e-9, rtol=0)


@pytest.mark.parametrize("model", MODELS)
def test_invalid_probability(model):
    with pytest.raises(ValueError):
        model(-0.1)

    with pytest.raises(ValueError):
        model(1.1)


@pytest.mark.parametrize("model", MODELS)
def test_valid_quantum_channel(model):
    assert model(0.5).is_cptp()



@pytest.mark.parametrize("p", [0, 0.25, 0.5, 0.75, 1])
def test_phase_damping_theory(p):
    states = get_test_states()

    simulated = average_fidelity(
        states, phase_damping(p)
    )

    expected = (2 + np.sqrt(1 - p)) / 3

    assert np.isclose(
        simulated, expected, atol=1e-9, rtol=0
    )


@pytest.mark.parametrize("p", [0, 0.25, 0.5, 0.75, 1])
def test_amplitude_damping_theory(p):
    states = get_test_states()

    simulated = average_fidelity(
        states, amplitude_damping(p)
    )

    expected = (4 - p + 2 * np.sqrt(1 - p)) / 6

    assert np.isclose(
        simulated, expected, atol=1e-9, rtol=0
    )
