# Quantum Password Generator

Generates passwords using real quantum measurements instead of
a pseudo-random formula. Each character comes from measuring a
qubit in superposition — the randomness is physical, not
calculated from a seed.

## Install

pip install qiskit qiskit-aer

## Usage

python quantum_password.py          # 16 characters
python quantum_password.py 24       # custom length

## A bug I found and fixed

The first version mapped quantum bits onto the alphabet with a
plain modulo, which introduced a bias: some characters appeared
almost twice as often as others. I measured it, then fixed it
with rejection sampling. Full write-up:
 https://rayan-quantum.hashnode.dev/titre-fixing-a-bias-in-my-quantum-password-generator

## Limitation

Uses a simulator, not real quantum hardware.
