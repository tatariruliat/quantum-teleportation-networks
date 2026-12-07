
# Quantum Teleportation in Noisy Quantum Networks

**Project Objective:** To study quantum teleportation and investigate the effects of quantum channel noise on the fidelity of quantum state transfer.

## Research Question

How do different quantum noise models affect the fidelity of quantum teleportation?

## Problem Statement

One of the main challenges in quantum communication is preserving quantum states during information transfer. In practical quantum networks, interactions with the environment can degrade shared entanglement, making it more difficult to recover the original quantum state at the receiving end.

Understanding how different noise mechanisms affect teleportation fidelity is important for the development of reliable quantum communication systems.

The purpose of this study is to examine these effects through numerical simulation and determine under which noise conditions the teleportation protocol can still exceed the classical fidelity benchmark.

## Implementation Method

The teleportation protocol was modeled using Qiskit. In this simulation, noise is introduced into Bob's qubit during the entanglement distribution stage (Alice and Bob are the conventional names for the sender and the recipient, respectively, in quantum communication).

The model consists of 3 qubits:

- q0: the input quantum state
- q1: Alice's part of the entangled pair
- q2: Bob's part of the entangled pair

Density matrices are used to describe the quantum system under noisy conditions, while quantum channels are represented through Kraus operators.

The simulation uses the deferred measurement principle to simplify the implementation of the teleportation protocol.

## Quantum Noise Models

The study considers 3 quantum noise models:

| Noise model | Physical effect |
| --- | --- |
| Depolarizing noise | Gradual loss of information about the original quantum state |
| Phase damping (dephasing) | Loss of phase coherence between the components of a quantum state |
| Amplitude damping | Energy relaxation from the excited state toward the ground state |

The effects of these noise mechanisms can be visualized through the deformation of the Bloch sphere.

<p align="center">
  <img src="notebooks/fig_1.PNG" width="90%" alt="Effects of quantum noise on the Bloch sphere">
</p>

**FIG. 1.** Effects of depolarizing noise, dephasing and amplitude damping on the Bloch sphere. (extracted from Fig. 2, DOI:https://doi.org/10.1103/fb28-wlv2 )

Each noise model is evaluated at 51 parameter values ranging from 0 to 1.

Average teleportation fidelity is calculated using 6 quantum states corresponding to the principal axes of the Bloch sphere.

## Numerical Experiments

### Experiment 1. Depolarizing Noise

The first experiment examines how the depolarizing noise parameter affects average teleportation fidelity.

The simulation results are compared with the analytical prediction to check the accuracy of the numerical model.

The theoretical relationship is given by:

$$
F_{\mathrm{avg}} = 1 - \frac{p}{2}
$$

where $p$ is the depolarizing noise parameter.

The classical fidelity limit of 2/3 is reached at approximately p = 0.667.

![Depolarizing noise](results/fidelity_vs_noise.png)

### Experiment 2. Comparison of Noise Models

The next step was to compare the behavior of the 3 quantum noise channels over the parameter range from 0 to 1.

Average teleportation fidelity is used to evaluate how each noise mechanism affects quantum state transfer.

![Noise comparison](results/noise_comparison.png)

The comparison is limited to the selected mathematical models. Equal values of p do not necessarily correspond to equal physical noise strengths.

### Experiment 3. Input State Sensitivity

Unlike the previous experiment, which focused on average fidelity, this part of the study examines the effect of phase damping on individual quantum states.

The same 6 input states are used to compare how computational basis states and superposition states respond to the gradual loss of quantum coherence.

![Input state comparison](results/state_comparison.png)

## Analytical Predictions

| Noise model | Average teleportation fidelity |
| --- | --- |
| Depolarizing noise | $1-p/2$ |
| Phase damping | $(2+\sqrt{1-p})/3$ |
| Amplitude damping | $(4-p+2\sqrt{1-p})/6$ |

## Main Findings

- In the absence of noise, teleportation fidelity reaches 1.
- Depolarizing noise produces a linear decrease in fidelity.
- Phase damping leaves computational basis states unchanged but reduces the fidelity of superposition states by weakening their phase coherence.
- The noise parameter at which teleportation reaches the classical fidelity limit depends on the selected noise model.
- The quality of shared entanglement affects the fidelity of quantum state transfer.

## Project Structure

- `src/` - teleportation protocol, quantum noise models and fidelity calculations.
- `tests/` - automated verification of the numerical model.
- `notebooks/` - experimental methodology, numerical results and discussion.
- `results/` - figures generated during the experiments.
- `images/` - theoretical illustrations of quantum noise models.
- `main.py` - demonstration of ideal quantum teleportation.
- `experiments.py` - execution of the numerical experiments.
- `requirements.txt` - Python dependencies required to run the project.
- `README.md` - project description, methodology and results.

## Installation

Python 3.12 was used during development.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows (Command Prompt):

```bash
.venv\Scripts\activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Run the ideal teleportation simulation:

```bash
python main.py
```

Run the numerical experiments:

```bash
python experiments.py
```

Run the automated tests:

```bash
python -m pytest tests/ -v
```

## Research Notebook

The experimental methodology, figures and discussion of the results are available in the Jupyter Notebook.

[Experiments and Results](notebooks/experiments.ipynb)

To run the notebook locally:

```bash
python -m notebook
```

## Model Limitations

Noise is introduced only during the entanglement distribution stage. Quantum gates, local operations and classical communication are assumed to be error-free.

The current implementation does not account for physical transmission distance, photon loss or communication delays.

## Thank you for your attention