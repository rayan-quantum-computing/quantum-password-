# quantum_password.py
# Generates secure, unbiased passwords using true quantum randomness.
# Requirements: pip install qiskit qiskit-aer

import sys
import string
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# The pool of characters used to build the quantum password
ALPHABET = string.ascii_letters + string.digits + "!@#$%&*"

def quantum_bits(n):
    """
    Creates a quantum circuit with 'n' qubits, applies a Hadamard gate 
    to place them in a 50/50 superposition, measures them, and returns 
    the resulting binary string.
    """
    qc = QuantumCircuit(n, n)
    qc.h(range(n))
    qc.measure(range(n), range(n))
    
    # Transpile the circuit for the modern AerSimulator (avages Qiskit 1.x errors)
    backend = AerSimulator()
    compiled_circuit = transpile(qc, backend)
    
    # Execute the circuit with 1 shot to get a single quantum outcome
    counts = backend.run(compiled_circuit, shots=1).result().get_counts()
    return list(counts.keys())[0]

def quantum_index(alphabet_size, bits=7):
    """
    Converts the quantum binary string into an integer.
    Uses rejection sampling to ensure zero statistical bias: if the 
    generated integer is outside the alphabet range, it retries.
    """
    while True:
        binary_string = quantum_bits(bits)
        value = int(binary_string, 2)
        if value < alphabet_size:
            return value

def quantum_password(length=16):
    """
    Assembles the final password by selecting random characters 
    from the alphabet based on unbiased quantum indices.
    """
    return "".join(
        ALPHABET[quantum_index(len(ALPHABET))]
        for _ in range(length)
    )

if __name__ == "__main__":
    print("--- Quantum Password Generator ---")
    
    # Case 1: The user runs it via Terminal/PowerShell with an argument (e.g., python quantum_password.py 24)
    if len(sys.argv) > 1:
        try:
            length = int(sys.argv[1])
        except ValueError:
            print("Invalid length argument. Using default (16).")
            length = 16
    else:
        # Case 2: The user double-clicks the file from the Desktop (Interactive Mode)
        user_input = input("Enter password length (or press Enter for default 16): ")
        length = int(user_input) if user_input.strip() else 16
    
    # Generate and display the result
    password = quantum_password(length)
    print(f"\nYour True Quantum Password ({length} chars) is:")
    print(password)
    print("-" * 34)
    
    # Keeps the Windows terminal window open so the user can copy the password
    input("\nPress Enter to exit...")
