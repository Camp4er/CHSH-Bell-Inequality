# CHSH Bell Inequality Violation

[![Qiskit](https://img.shields.io/badge/Qiskit-Aer%20Simulator-6929C4)](https://www.ibm.com/quantum/qiskit)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A Qiskit implementation and empirical (simulated) violation of the **CHSH
Bell inequality** — direct evidence that entangled quantum correlations
cannot be reproduced by any classical, local hidden-variable theory.

## Why this matters

Entanglement is often described loosely as "spooky correlation," but the
CHSH inequality is what makes that claim *rigorous*. Any theory in which:

- qubits carry pre-determined outcomes (**realism**), and
- Alice's measurement choice can't instantaneously affect Bob's outcome (**locality**)

...must satisfy:

```
S = E(a,b) - E(a,b') + E(a',b) + E(a',b')      with |S| <= 2
```

Quantum mechanics predicts this bound can be **violated**, up to the
Tsirelson bound of `2√2 ≈ 2.828`. Measuring `|S| > 2` is proof — not just
an analogy — that entangled qubits do not behave classically.

## Result

Running the experiment on Qiskit's Aer simulator with the optimal angle
settings (`a=0°, a'=90°, b=45°, b'=135°`):

```
E(a=0°,  b=45°)    = +0.7041
E(a=0°,  b'=135°)  = -0.7095
E(a'=90°, b=45°)   = +0.7134
E(a'=90°, b'=135°) = +0.6899
------------------------------------------------------------
S = +2.8169

Classical / local hidden-variable bound:  |S| <= 2
Quantum mechanical (Tsirelson) bound:      |S| <= 2*sqrt(2) ~= 2.8284

RESULT: |S| = 2.8169 > 2  ->  Bell inequality VIOLATED
```

The measured value sits right at the quantum-mechanical maximum,
confirming the simulator (and the circuit) is behaving exactly as theory
predicts for an ideal (noiseless) entangled pair.

## How it works

1. **Prepare entanglement:** build the Bell state `|Φ+⟩ = (|00⟩ + |11⟩)/√2`
   using `H` + `CX`.
2. **Choose a measurement basis:** each party's chosen angle is implemented
   as an `RY` rotation applied before measuring in the computational basis —
   physically equivalent to measuring spin along that angle on the Bloch sphere.
3. **Compute correlations:** for each of the 4 angle-pair combinations, run
   4096 shots and compute `E(a,b) = P(agree) - P(disagree)`.
4. **Combine into S** and compare against the classical bound of 2.

## Getting Started

```bash
pip install qiskit qiskit-aer
python chsh_bell_inequality.py
```

## Repository Structure

```
.
├── chsh_bell_inequality.py   # Circuit construction + CHSH computation
└── README.md
```