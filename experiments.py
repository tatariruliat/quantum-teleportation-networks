from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from src.noise_models import (
    depolarizing_noise,
    phase_damping,
    amplitude_damping)
from src.fidelity_analysis import (
    get_test_states,
    average_fidelity,
    calculate_fidelity)
from src.teleportation import teleport


RESULTS_DIR = Path(__file__).resolve().parent / "results"

#comparison of results with a mathematical formula:
def plot_depolarizing_noise(states, noise_levels):
    values = []
    for p in noise_levels:
        noise = depolarizing_noise(p)
        values.append(average_fidelity(states, noise))

    theoretical = 1 - noise_levels / 2

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(noise_levels, values,label="Simulation",linewidth=2)
    ax.plot(noise_levels, theoretical,"--",label="Theoretical prediction")
    ax.axhline(2 / 3,linestyle=":",color="gray",label="Classical limit")
    ax.set_xlabel("Noise parameter")
    ax.set_ylabel("Average fidelity")
    ax.set_title("Teleportation under depolarizing noise")
    ax.set_ylim(0.45, 1.05)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "fidelity_vs_noise.png",dpi=200)

#comparison of 3 different quantum channels
def compare_noise_models(states, noise_levels):
    models = {
        "Depolarizing": depolarizing_noise,
        "Phase damping": phase_damping,
        "Amplitude damping": amplitude_damping}
    fig, ax = plt.subplots(figsize=(8, 5))

    for name, model in models.items():
        values = []

        for p in noise_levels:
            noise = model(p)
            values.append(average_fidelity(states, noise))

        ax.plot(noise_levels, values, label=name)

    ax.axhline(2 / 3,linestyle=":",color="gray",label="Classical limit" )
    ax.set_xlabel("Noise parameter")
    ax.set_ylabel("Average fidelity")
    ax.set_title("Comparison of quantum noise models")
    ax.set_ylim(0.45, 1.05)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(
        RESULTS_DIR / "noise_comparison.png",
        dpi=200)

#investigates the sensitivity of 6 input states to phase decoherence:
def compare_input_states(states, noise_levels):
    fig, ax = plt.subplots(figsize=(8, 5))
    for name, state in states.items():
        values = []
        for p in noise_levels:
            received = teleport(state, phase_damping(p))
            fidelity = calculate_fidelity(state, received)
            values.append(fidelity)
        ax.plot(noise_levels, values, label=name)
    ax.set_xlabel("Phase damping parameter")
    ax.set_ylabel("Fidelity")
    ax.set_title("Sensitivity of different input states")
    ax.set_ylim(0.45, 1.05)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(
        RESULTS_DIR / "state_comparison.png",
        dpi=200)

#launch of all experiments:
def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    states = get_test_states()
    noise_levels = np.linspace(0, 1, 51)
    print("Running quantum teleportation experiments...")
    plot_depolarizing_noise(states, noise_levels)
    compare_noise_models(states, noise_levels)
    compare_input_states(states, noise_levels)
    print("Experiments completed.")
    print(f"Results saved to: {RESULTS_DIR}")

    plt.show()

if __name__ == "__main__":
    main()
