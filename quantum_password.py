# quantum_password.py
# Generates passwords from quantum measurements.
# Usage: python quantum_password.py [length]

import sys
import string
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

ALPHABET = string.ascii_letters + string.digits + "!@#$%&*"

def quantum_bits(n):
    qc = QuantumCircuit(n, n)
    qc.h(range(n))
    qc.measure(range(n), range(n))
    counts = AerSimulator().run(qc, shots=1).result().get_counts()
    return list(counts.keys())[0]

def quantum_index(alphabet_size, bits=7):
    while True:
        value = int(quantum_bits(bits), 2)
        if value < alphabet_size:
            return value

def quantum_password(length=16):
    return "".join(
        ALPHABET[quantum_index(len(ALPHABET))]
        for _ in range(length)
    )

if __name__ == "__main__":
    length = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    print(quantum_password(length))
